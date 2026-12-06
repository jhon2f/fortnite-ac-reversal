# Devirtualized pseudocode — chain bdll_18039f095

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039f095` |
| seed | `0x73506b46282cb048` |
| insns_emulated | `1691` |
| expected_insns | `1630` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803d637d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1472 |
| raw mem_writes | 2028 |
| stmts after lifting | 3500 |
| constant-only writes before fold | 2146 |
| constant-only writes after fold  | 2146 |
| byte-stores coalesced | 212 |
| stmts killed by DCE | 1399 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff170
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3846 ^ v3842)
    t2 = (v3848 * v3842)
    t3 = (v3859 >> 0x3c)
    t4 = (v3868 >> 0x20)
    t5 = (v3870 >> (zext<64>(extract<7:0>(v3861)) & 0x3f))
    t6 = (v3877 ^ v3855)
    t7 = (v3895 * v3842)
    t8 = (v3908 ^ v3906)
    t9 = (v3910 * v3906)
   t10 = (v3921 >> 0x3c)
   t11 = (v3930 >> 0x20)
   t12 = (v3932 >> (zext<64>(extract<7:0>(v3923)) & 0x3f))
   t13 = (v3939 ^ v3917)
   t14 = (v3946 * v3906)
   t15 = (v3953 ^ v3902)
   t16 = (v3966 ^ v3964)
   t17 = (v3968 * v3964)
   t18 = (v3979 >> 0x3c)
   t19 = (v3988 >> 0x20)
   t20 = (v3990 >> (zext<64>(extract<7:0>(v3981)) & 0x3f))
   t21 = (v4004 ^ v3957)
   t22 = (v3997 ^ v3975)
   t23 = (v4013 * v3964)
   t24 = (v4020 ^ v3902)
   t25 = (v4031 ^ v4024)
   t26 = (v4033 | v4006)
   t27 = (v4049 ^ v4047)
   t28 = (v4051 * v4047)
   t29 = (v4062 >> 0x3c)
   t30 = (v4071 >> 0x20)
   t31 = (v4073 >> (zext<64>(extract<7:0>(v4064)) & 0x3f))
   t32 = (v4080 ^ v4058)
   t33 = (v4087 * v4047)
   t34 = (v4094 ^ v3902)
   t35 = (v4105 ^ v4098)
   t36 = (v4107 | v4040)
   t37 = concat(0x0, ((v4157 == 1) ? 0x1 : 0x0))
   t38 = (v4244 ^ v4242)
   t39 = (v4246 * v4242)
   t40 = (v4257 >> 0x3c)
   t41 = (v4266 >> 0x20)
   t42 = (v4268 >> (zext<64>(extract<7:0>(v4259)) & 0x3f))
   t43 = (v4275 ^ v4253)
   t44 = (v4282 * v4242)
   t45 = (v4289 ^ v3902)
   t46 = (v4316 + v4308)
   t47 = (v4772 & 0xffffffffffffff00)
   t48 = (v4768 | v4774)
   t49 = (v4788 * v4781)
   t50 = zext<?>(v4964)
   t51 = -(v4965)
   t52 = zext<?>(v5295)
   t53 = zext<?>(v5626)
   t54 = zext<?>(v5687)
   t55 = zext<?>(v5748)
   t56 = zext<?>(v5779)
   t57 = zext<?>(v5900)
   t58 = concat(v5307, v5308, v5309, v5310, v5311, v5312, v5313, v5314)
   t59 = (v7180 & v7176)
   t60 = (0x998 + v7178)
   t61 = (v7189 & v7176)
   t62 = (v7178 >> 0x27)
   t63 = zext<?>(v7213)
   t64 = (v7214 << 0x27)
   t65 = (v7222 | v7191)
   t66 = (v7251 ^ v7247)
   t67 = (v7253 * v7247)
   t68 = (v7264 >> 0x3c)
   t69 = (v7273 >> 0x20)
   t70 = (v7275 >> (zext<64>(extract<7:0>(v7266)) & 0x3f))
   t71 = (v7291 ^ v7289)
   t72 = (v7293 * v7289)
   t73 = (v7304 >> 0x3c)
   t74 = (v7313 >> 0x20)
   t75 = (v7315 >> (zext<64>(extract<7:0>(v7306)) & 0x3f))
   t76 = (v7282 ^ v7260)
   t77 = (v7329 * v7247)
   t78 = (v7322 ^ v7300)
   t79 = (v7340 * v7289)
   t80 = (v7355 ^ v7353)
   t81 = (v7357 * v7353)
   t82 = (v7368 >> 0x3c)
   t83 = (v7377 >> 0x20)
   t84 = (v7379 >> (zext<64>(extract<7:0>(v7370)) & 0x3f))
   t85 = (v7386 ^ v7364)
   t86 = (v7393 * v7353)
   t87 = (v7400 ^ v7336)
   t88 = (v7413 ^ v7411)
   t89 = (v7417 * v7411)
   t90 = (v7428 >> 0x3c)
   t91 = (v7437 >> 0x20)
   t92 = (v7439 >> (zext<64>(extract<7:0>(v7430)) & 0x3f))
   t93 = (v7453 ^ v7404)
   t94 = (v7446 ^ v7424)
   t95 = (v7462 * v7411)
   t96 = (v7469 ^ v7336)
   t97 = (v7480 ^ v7473)
   t98 = (v7351 ^ v7336)
   t99 = (v7544 + v7526)
  t100 = (v7482 | v7455)
  t101 = concat(0x0, ((v7566 == 1) ? 0x1 : 0x0))
  t102 = (v7628 ^ v7626)
  t103 = (v7630 * v7626)
  t104 = (v7641 >> 0x3c)
  t105 = (v7650 >> 0x20)
  t106 = (v7652 >> (zext<64>(extract<7:0>(v7643)) & 0x3f))
  t107 = (v7659 ^ v7637)
  t108 = (v7679 * v7626)
  t109 = (v7686 ^ v7336)
  t110 = concat(0x0, ((v7712 == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v7775)
  t112 = (v7546 * v7783)
  t113 = (v8077 - v8049)
  t114 = (v8087 + v8049)
  t115 = (v8182 - v8189)
  t116 = (v8205 + v8197)
  t117 = (v8427 - v8219)
  t118 = (v8620 - v8219)
  t119 = (v8627 - v8450)
  t120 = (v8647 ^ v8643)
  t121 = (v8649 * v8643)
  t122 = (v8660 >> 0x3c)
  t123 = (v8669 >> 0x20)
  t124 = (v8671 >> (zext<64>(extract<7:0>(v8662)) & 0x3f))
  t125 = (v8685 + v8635)
  t126 = (v8678 ^ v8656)
  t127 = (v8695 * v8643)
  t128 = (v8708 ^ v8706)
  t129 = (v8710 * v8706)
  t130 = (v8721 >> 0x3c)
  t131 = (v8730 >> 0x20)
  t132 = (v8732 >> (zext<64>(extract<7:0>(v8723)) & 0x3f))
  t133 = (v8739 ^ v8717)
  t134 = (v8746 * v8706)
  t135 = (v8753 ^ v8702)
  t136 = (v8764 ^ v8757)
  t137 = (v8775 ^ v8773)
  t138 = (v8777 * v8773)
  t139 = (v8788 >> 0x3c)
  t140 = (v8797 >> 0x20)
  t141 = (v8799 >> (zext<64>(extract<7:0>(v8790)) & 0x3f))
  t142 = (v8806 ^ v8784)
  t143 = (v8813 * v8773)
  t144 = (v8820 ^ v8702)
  t145 = (v8833 ^ v8831)
  t146 = (v8835 * v8831)
  t147 = (v8846 >> 0x3c)
  t148 = (v8855 >> 0x20)
  t149 = (v8857 >> (zext<64>(extract<7:0>(v8848)) & 0x3f))
  t150 = (v8871 ^ v8824)
  t151 = (v8873 | v8766)
  t152 = (v8864 ^ v8842)
  t153 = (v8887 * v8831)
  t154 = (v8894 ^ v8702)
  t155 = (v8905 ^ v8898)
  t156 = (v8929 + v8219)
  t157 = (v8939 - v8931)
  t158 = (v8907 | v8880)
  t159 = concat(0x0, ((v8978 == 1) ? 0x1 : 0x0))
  t160 = (v8984 ^ v8982)
  t161 = (v8986 * v8982)
  t162 = (v8997 >> 0x3c)
  t163 = (v9006 >> 0x20)
  t164 = (v9008 >> (zext<64>(extract<7:0>(v8999)) & 0x3f))
  t165 = (v9015 ^ v8993)
  t166 = (v9046 * v8982)
  t167 = (v9053 ^ v8702)
  t168 = (v9075 - v8219)
  t169 = (v9077 - v8450)
  t170 = (v9109 + v9101)
  t171 = (v8931 + v6127)
  t172 = (v9171 - v9164)
  t173 = (v9181 + v9173)
  t174 = -(v9206)
  t175 = (v9265 | v9272)
  t176 = (v9208 * v9274)
  t177 = (v9292 + v9206)
  t178 = concat(extract<63:8>(v9296), 0x0)
  t179 = concat(extract<63:8>(v8993), 0x1)
  t180 = concat(extract<63:8>(v8993), 0x0)
  t181 = (v9388 * v9390)
  t182 = (v9392 - v9206)
  t183 = (v9396 * v9272)
  t184 = (v9404 + v9206)
  t185 = (v9438 & v9436)
  t186 = (v9440 + v9440)
  t187 = (v9390 + v9436)
  t188 = (v9455 - v9447)
  t189 = (v9457 & v9467)
  t190 = (v9459 & v9467)
  t191 = (v9363 + v9369)
  t192 = (v9493 * v9491)
  t193 = (v9495 - v9408)
  t194 = (v9520 - v9408)
  t195 = (v9522 - v9507)
  t196 = (v9542 >> 0x27)
  t197 = (v9551 >> 0x26)
  t198 = zext<?>(v9560)
  t199 = concat(0x0, (((~(v9577) & ~(v9581)) == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v9585)
  t201 = (0xffffffffffffda33 + (v9601 + v9152))
  t202 = zext<?>(v9642)
  t203 = zext<?>(v9662)
  t204 = zext<?>(v9671)
  t205 = (v9672 << 0x27)
  t206 = (v9680 | v9476)
  t207 = (v9687 * v9491)
  t208 = (v9694 - v9408)
  t209 = (v9700 - v9507)
  t210 = (v9696 - v9408)
  t211 = (v9716 - v9507)
  t212 = (v9507 + v9408)
  t213 = (v9708 - v9538)
  t214 = (v9724 - v9538)
  t215 = (v9732 + v9538)
  t216 = (v9836 * v9832)
  t217 = (v9824 + v9842)
  t218 = (v9842 * v9832)
  t219 = (v9850 * v9834)
  t220 = (v9852 + v9824)
  t221 = (v9856 * v7776)
  t222 = (v9838 + v9824)
  t223 = (v9868 - v9864)
  t224 = (v9846 + v9824)
  t225 = (v9824 + v9834)
  t226 = (v9892 - v9864)
  t227 = (v9844 - v9864)
  t228 = (v9884 - v9864)
  t229 = (v9864 + v9815)
  t230 = (v9894 - v9930)
  t231 = (v9902 - v9930)
  t232 = (v9918 - v9930)
  t233 = (v9920 + v9930)
  t234 = (v9942 - v9977)
  t235 = (v9989 - v9977)
  t236 = (v9958 + v9977)
  t237 = (v10027 + v10019)
  t238 = -(v10064)
  t239 = (v10084 - v10064)
  t240 = (v10064 + v10078)
  t241 = (v10086 - v10078)
  t242 = zext<?>(v10197)
  t243 = (v10200 * v10198)
  t244 = (v10307 * v9274)
  t245 = (v10637 * v7776)
  t246 = (v10643 + v10639)
  t247 = (v10670 * v10672)
  t248 = (v10682 * v10678)
  t249 = (v10684 + v10674)
  t250 = (v10696 * v10678)
  t251 = (v10704 * v10672)
  t252 = (v10706 + v10698)
  t253 = (v10672 * v10702)
  t254 = (v10726 + v10722)
  t255 = (v10740 + v10722)
  t256 = (v10728 + v10698)
  t257 = (v10744 + v10698)
  t258 = (v10688 + v10718)
  t259 = (v10752 - v10718)
  t260 = (v10760 - v10718)
  t261 = (v10814 + v10806)
  t262 = (v11068 + v11066)
  t263 = (v11078 - v11070)
  t264 = (v11092 + v11070)
  t265 = (v11094 + v11088)
  t266 = (v11121 + v9057)
  t267 = (v11168 * v7776)
  t268 = (v10639 - v11174)
  t269 = (v11184 + v11176)
  t270 = (v11206 + v11198)
  t271 = (v11198 - v11216)
  t272 = (v11228 + v11220)
  t273 = (v11242 + v11250)
  t274 = (v11170 + v6261)
  t275 = (v11264 + v11174)
  t276 = (v11280 + v11216)
  t277 = (v11312 + v11304)
  t278 = (v11314 + v9603)
  t279 = extract<63:56>(v2059)
  t280 = extract<55:48>(v2059)
  t281 = extract<47:40>(v2059)
  t282 = extract<39:32>(v2059)
  t283 = extract<31:24>(v2059)
  t284 = extract<23:16>(v2059)
  t285 = extract<15:8>(v2059)
  t286 = extract<63:56>(v2050)
  t287 = extract<55:48>(v2050)
  t288 = extract<47:40>(v2050)
  t289 = extract<39:32>(v2050)
  t290 = extract<31:24>(v2050)
  t291 = extract<23:16>(v2050)
  t292 = extract<15:8>(v2050)
  t293 = extract<63:56>(v2056)
  t294 = extract<55:48>(v2056)
  t295 = extract<47:40>(v2056)
  t296 = extract<39:32>(v2056)
  t297 = extract<31:24>(v2056)
  t298 = extract<23:16>(v2056)
  t299 = extract<15:8>(v2056)
  t300 = extract<63:56>(v2048)
  t301 = extract<55:48>(v2048)
  t302 = extract<47:40>(v2048)
  t303 = extract<39:32>(v2048)
  t304 = extract<31:24>(v2048)
  t305 = extract<23:16>(v2048)
  t306 = extract<15:8>(v2048)
  t307 = extract<63:56>(v2049)
  t308 = extract<55:48>(v2049)
  t309 = extract<47:40>(v2049)
  t310 = extract<39:32>(v2049)
  t311 = extract<31:24>(v2049)
  t312 = extract<23:16>(v2049)
  t313 = extract<15:8>(v2049)
  t314 = extract<63:56>(v2055)
  t315 = extract<55:48>(v2055)
  t316 = extract<47:40>(v2055)
  t317 = extract<39:32>(v2055)
  t318 = extract<31:24>(v2055)
  t319 = extract<23:16>(v2055)
  t320 = extract<15:8>(v2055)
  t321 = extract<63:56>(v2054)
  t322 = extract<55:48>(v2054)
  t323 = extract<47:40>(v2054)
  t324 = extract<39:32>(v2054)
  t325 = extract<31:24>(v2054)
  t326 = extract<23:16>(v2054)
  t327 = extract<15:8>(v2054)
  t328 = extract<63:56>(v2051)
  t329 = extract<55:48>(v2051)
  t330 = extract<47:40>(v2051)
  t331 = extract<39:32>(v2051)
  t332 = extract<31:24>(v2051)
  t333 = extract<23:16>(v2051)
  t334 = extract<15:8>(v2051)
  t335 = extract<63:56>(v2247)
  t336 = extract<55:48>(v2247)
  t337 = extract<47:40>(v2247)
  t338 = extract<39:32>(v2247)
  t339 = extract<31:24>(v2247)
  t340 = extract<23:16>(v2247)
  t341 = extract<15:8>(v2247)
  t342 = extract<63:56>(v2058)
  t343 = extract<55:48>(v2058)
  t344 = extract<47:40>(v2058)
  t345 = extract<39:32>(v2058)
  t346 = extract<31:24>(v2058)
  t347 = extract<23:16>(v2058)
  t348 = extract<15:8>(v2058)
  t349 = extract<63:56>(v2053)
  t350 = extract<55:48>(v2053)
  t351 = extract<47:40>(v2053)
  t352 = extract<39:32>(v2053)
  t353 = extract<31:24>(v2053)
  t354 = extract<23:16>(v2053)
  t355 = extract<15:8>(v2053)
  t356 = extract<63:56>(v2057)
  t357 = extract<55:48>(v2057)
  t358 = extract<47:40>(v2057)
  t359 = extract<39:32>(v2057)
  t360 = extract<31:24>(v2057)
  t361 = extract<23:16>(v2057)
  t362 = extract<15:8>(v2057)
  t363 = extract<63:56>(v2805)
  t364 = extract<55:48>(v2805)
  t365 = extract<47:40>(v2805)
  t366 = extract<39:32>(v2805)
  t367 = extract<31:24>(v2805)
  t368 = extract<23:16>(v2805)
  t369 = extract<15:8>(v2805)
  t370 = extract<63:56>(v2831)
  t371 = extract<55:48>(v2831)
  t372 = extract<47:40>(v2831)
  t373 = extract<39:32>(v2831)
  t374 = extract<31:24>(v2831)
  t375 = extract<23:16>(v2831)
  t376 = extract<15:8>(v2831)
  t377 = extract<63:56>(v2846)
  t378 = extract<55:48>(v2846)
  t379 = extract<47:40>(v2846)
  t380 = extract<39:32>(v2846)
  t381 = extract<31:24>(v2846)
  t382 = extract<23:16>(v2846)
  t383 = extract<15:8>(v2846)
  t384 = extract<63:56>(v2971)
  t385 = extract<55:48>(v2971)
  t386 = extract<47:40>(v2971)
  t387 = extract<39:32>(v2971)
  t388 = extract<31:24>(v2971)
  t389 = extract<23:16>(v2971)
  t390 = extract<15:8>(v2971)
  t391 = extract<63:56>(v2984)
  t392 = extract<55:48>(v2984)
  t393 = extract<47:40>(v2984)
  t394 = extract<39:32>(v2984)
  t395 = extract<31:24>(v2984)
  t396 = extract<23:16>(v2984)
  t397 = extract<15:8>(v2984)
  t398 = extract<63:56>(v3010)
  t399 = extract<55:48>(v3010)
  t400 = extract<47:40>(v3010)
  t401 = extract<39:32>(v3010)
  t402 = extract<31:24>(v3010)
  t403 = extract<23:16>(v3010)
  t404 = extract<15:8>(v3010)
  t405 = extract<31:0>(v4810)
  t406 = extract<63:56>(v4979)
  t407 = extract<55:48>(v4979)
  t408 = extract<47:40>(v4979)
  t409 = extract<39:32>(v4979)
  t410 = extract<31:24>(v4810)
  t411 = extract<23:16>(v4810)
  t412 = extract<15:8>(v4810)
  t413 = concat(v5023, v5024, v5025, v5026, v5027, v5028, v5029, v5030, v4988, v4989, v4990, v4991, v4992, v4993, v4994, v4995)
  t414 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t415 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t416 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v2305, v2306, v2307, v2308, v2309, v2310, v2311, v2312)
  t417 = concat(v2294, v2295, v2296, v2297, v2298, v2299, v2300, v2301, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t418 = concat(v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t419 = extract<63:56>(v5205)
  t420 = extract<55:48>(v5205)
  t421 = extract<47:40>(v5205)
  t422 = extract<39:32>(v5205)
  t423 = extract<31:24>(v5205)
  t424 = extract<23:16>(v5205)
  t425 = extract<15:8>(v5205)
  t426 = extract<63:56>(v6153)
  t427 = extract<55:48>(v6153)
  t428 = extract<47:40>(v6153)
  t429 = extract<39:32>(v6153)
  t430 = extract<31:24>(v6153)
  t431 = extract<23:16>(v6153)
  t432 = extract<15:8>(v6153)
  t433 = extract<63:56>(v6294)
  t434 = extract<55:48>(v6294)
  t435 = extract<47:40>(v6294)
  t436 = extract<39:32>(v6294)
  t437 = extract<31:24>(v6294)
  t438 = extract<23:16>(v6294)
  t439 = extract<15:8>(v6294)
  t440 = extract<63:56>(v6307)
  t441 = extract<55:48>(v6307)
  t442 = extract<47:40>(v6307)
  t443 = extract<39:32>(v6307)
  t444 = extract<31:24>(v6307)
  t445 = extract<23:16>(v6307)
  t446 = extract<15:8>(v6307)
  t447 = extract<63:56>(v6320)
  t448 = extract<55:48>(v6320)
  t449 = extract<47:40>(v6320)
  t450 = extract<39:32>(v6320)
  t451 = extract<31:24>(v6320)
  t452 = extract<23:16>(v6320)
  t453 = extract<15:8>(v6320)
  t454 = extract<63:56>(v6346)
  t455 = extract<55:48>(v6346)
  t456 = extract<47:40>(v6346)
  t457 = extract<39:32>(v6346)
  t458 = extract<31:24>(v6346)
  t459 = extract<23:16>(v6346)
  t460 = extract<15:8>(v6346)
  t461 = extract<63:56>(v6441)
  t462 = extract<55:48>(v6441)
  t463 = extract<47:40>(v6441)
  t464 = extract<39:32>(v6441)
  t465 = extract<31:24>(v6441)
  t466 = extract<23:16>(v6441)
  t467 = extract<15:8>(v6441)
  t468 = (v7191 - v7182)
  t469 = (extract<31:0>(v7198) + zext<?>(v7207))
  t470 = extract<63:56>(v7229)
  t471 = extract<55:48>(v7229)
  t472 = extract<47:40>(v7229)
  t473 = extract<39:32>(v7229)
  t474 = extract<31:24>(v7229)
  t475 = extract<23:16>(v7229)
  t476 = extract<15:8>(v7229)
  t477 = extract<63:56>(v7526)
  t478 = extract<55:48>(v7526)
  t479 = extract<47:40>(v7526)
  t480 = extract<39:32>(v7526)
  t481 = extract<31:24>(v7526)
  t482 = extract<23:16>(v7526)
  t483 = extract<15:8>(v7526)
  t484 = (v7690 - v7697)
  t485 = (extract<31:0>(v7716) & extract<31:0>(v7624))
  t486 = extract<63:56>(v7776)
  t487 = extract<55:48>(v7776)
  t488 = extract<47:40>(v7776)
  t489 = extract<39:32>(v7776)
  t490 = extract<31:24>(v7775)
  t491 = extract<23:16>(v7775)
  t492 = extract<15:8>(v7775)
  t493 = extract<63:56>(v9057)
  t494 = extract<55:48>(v9057)
  t495 = extract<47:40>(v9057)
  t496 = extract<39:32>(v9057)
  t497 = extract<31:24>(v9057)
  t498 = extract<23:16>(v9057)
  t499 = extract<15:8>(v9057)
  t500 = extract<63:56>(v9274)
  t501 = extract<55:48>(v9274)
  t502 = extract<47:40>(v9274)
  t503 = extract<39:32>(v9274)
  t504 = extract<31:24>(v9274)
  t505 = extract<23:16>(v9274)
  t506 = extract<15:8>(v9274)
  t507 = extract<63:56>(v9296)
  t508 = extract<55:48>(v9296)
  t509 = extract<47:40>(v9296)
  t510 = extract<39:32>(v9296)
  t511 = extract<31:24>(v9296)
  t512 = extract<23:16>(v9296)
  t513 = extract<15:8>(v9296)
  t514 = (extract<31:0>(v9553) & 0x1d27c)
  t515 = (v9476 - v9469)
  t516 = (extract<31:0>(v9583) | v9560)
  t517 = (v9469 - v9436)
  t518 = extract<63:56>(v9603)
  t519 = extract<55:48>(v9603)
  t520 = extract<47:40>(v9603)
  t521 = extract<39:32>(v9603)
  t522 = extract<31:24>(v9603)
  t523 = extract<23:16>(v9603)
  t524 = extract<15:8>(v9603)
  t525 = extract<63:56>(v9629)
  t526 = extract<55:48>(v9629)
  t527 = extract<47:40>(v9629)
  t528 = extract<39:32>(v9629)
  t529 = extract<31:24>(v9629)
  t530 = extract<23:16>(v9629)
  t531 = extract<15:8>(v9629)
  t532 = (extract<31:0>(v9544) + zext<?>(v9595))
  t533 = extract<63:56>(v9483)
  t534 = extract<55:48>(v9483)
  t535 = extract<47:40>(v9483)
  t536 = extract<39:32>(v9483)
  t537 = extract<31:24>(v9483)
  t538 = extract<23:16>(v9483)
  t539 = extract<15:8>(v9483)
  t540 = (v9642 - v9585)
  t541 = (v9662 + 0xe93e)
  t542 = extract<63:56>(v9792)
  t543 = extract<55:48>(v9792)
  t544 = extract<47:40>(v9792)
  t545 = extract<39:32>(v9792)
  t546 = extract<31:24>(v9792)
  t547 = extract<23:16>(v9792)
  t548 = extract<15:8>(v9792)
  t549 = extract<63:56>(v10043)
  t550 = extract<55:48>(v10043)
  t551 = extract<47:40>(v10043)
  t552 = extract<39:32>(v10043)
  t553 = extract<31:24>(v10043)
  t554 = extract<23:16>(v10043)
  t555 = extract<15:8>(v10043)
  t556 = extract<63:56>(v10116)
  t557 = extract<55:48>(v10116)
  t558 = extract<47:40>(v10116)
  t559 = extract<39:32>(v10116)
  t560 = extract<31:24>(v10116)
  t561 = extract<23:16>(v10116)
  t562 = extract<15:8>(v10116)
  t563 = extract<31:0>(v6153)
  t564 = extract<63:56>(v10325)
  t565 = extract<55:48>(v10325)
  t566 = extract<47:40>(v10325)
  t567 = extract<39:32>(v10325)
  t568 = extract<31:24>(v10325)
  t569 = extract<23:16>(v10325)
  t570 = extract<15:8>(v10325)
  t571 = extract<63:56>(v10653)
  t572 = extract<55:48>(v10653)
  t573 = extract<47:40>(v10653)
  t574 = extract<39:32>(v10653)
  t575 = extract<31:24>(v10653)
  t576 = extract<23:16>(v10653)
  t577 = extract<15:8>(v10653)
  t578 = extract<63:56>(v10828)
  t579 = extract<55:48>(v10828)
  t580 = extract<47:40>(v10828)
  t581 = extract<39:32>(v10828)
  t582 = extract<31:24>(v10828)
  t583 = extract<23:16>(v10828)
  t584 = extract<15:8>(v10828)
  t585 = extract<63:56>(v11102)
  t586 = extract<55:48>(v11102)
  t587 = extract<47:40>(v11102)
  t588 = extract<39:32>(v11102)
  t589 = extract<31:24>(v11102)
  t590 = extract<23:16>(v11102)
  t591 = extract<15:8>(v11102)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180dd7e4b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1812aa294: mov rbp, rsp
    rbp = v2770;

    // 0x1812aa29e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1812aa2a6: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1812aa2af: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1812aa2bb: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1812aa2c7: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1812aa2cf: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1812aa2db: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1812aa30e: mov rsi, rax
    rsi = v2891;

    // 0x1812aa328: add rdx, rdi
    rdx = v2923;

    // 0x1812aa351: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x1812aa35d: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x1812aa36c: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1812aa378: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x1812aa3a2: mov rsi, rax
    rsi = v2891;

    // 0x1812aa3bc: add rdx, rdi
    rdx = v3069;

    // 0x1812aa3da: mov rdx, rax
    rdx = v2891;

    // 0x1812aa3f4: add rdi, rsi
    rdi = v3122;

    // 0x1812aa408: mov rdx, rax
    rdx = v2891;

    // 0x1812aa422: add r13, rsi
    r13 = v3182;

    // 0x1812aa432: mov rdx, rax
    rdx = v2891;

    // 0x1812aa44c: add rdi, rsi
    rdi = v3231;

    // 0x1812aa460: mov rdx, rax
    rdx = v2891;

    // 0x1812aa47a: add rdi, rsi
    rdi = v3291;

    // 0x1812aa48e: mov rdx, rax
    rdx = v2891;

    // 0x1812aa4a8: add r14, rsi
    r14 = v3351;

    // 0x1812aa4bc: mov rdx, rax
    rdx = v2891;

    // 0x1812aa4d6: add r10, rsi
    r10 = v3411;

    // 0x1812aa4fd: add rsi, rdx
    rsi = v3454;

    // 0x1812aa50e: mov rsi, r11
    rsi = v3087;

    // 0x1812aa511: xor rsi, rdx
    rsi = v3485;

    // 0x1812aa518: mov rcx, rsi
    rcx = v3496;

    // 0x1812aa51f: mov rax, rsi
    rax = v3496;

    // 0x1812aa533: mov r9, r11
    r9 = v3087;

    // 0x1812aa536: xor r9, rdi
    r9 = v3525;

    // 0x1812aa53d: mov rcx, r9
    rcx = v3536;

    // 0x1812aa544: mov rbx, r9
    rbx = v3536;

    // 0x1812aa576: mov rdi, r11
    rdi = v3087;

    // 0x1812aa579: xor rdi, rsi
    rdi = v3604;

    // 0x1812aa580: mov rcx, rdi
    rcx = v3615;

    // 0x1812aa587: mov r9, rdi
    r9 = v3615;

    // 0x1812aa5b2: mov r9, r11
    r9 = v3087;

    // 0x1812aa5b9: xor r9, rdi
    r9 = v3671;

    // 0x1812aa5c0: mov rcx, r9
    rcx = v3693;

    // 0x1812aa5c7: mov rbx, r9
    rbx = v3693;

    // 0x1812aa5fa: mov rdi, r11
    rdi = v3087;

    // 0x1812aa5fd: xor rdi, rsi
    rdi = v3765;

    // 0x1812aa604: mov rcx, rdi
    rcx = v3776;

    // 0x1812aa60b: mov r9, rdi
    r9 = v3776;

    // 0x1812aa63c: mov r8, qword ptr [rbp - 0x20]
    r8 = v2805;

    // 0x1812aa640: mov r9, r8
    r9 = v3844;

    // 0x1812aa643: xor r9, rax
    r9 = t1;

    // 0x1812aa646: imul r9, rax
    r9 = t2;

    // 0x1812aa64a: mov rcx, r9
    rcx = v3855;

    // 0x1812aa64d: shr rcx, 0x3c
    rcx = t3;

    // 0x1812aa651: mov rsi, r9
    rsi = v3855;

    // 0x1812aa654: shr rsi, 0x20
    rsi = t4;

    // 0x1812aa658: shr rsi, cl
    rsi = t5;

    // 0x1812aa661: xor rsi, r9
    rsi = t6;

    // 0x1812aa664: imul rsi, rax
    rsi = t7;

    // 0x1812aa672: mov r9, r8
    r9 = v3844;

    // 0x1812aa675: xor r9, rdx
    r9 = t8;

    // 0x1812aa678: imul r9, rdx
    r9 = t9;

    // 0x1812aa67c: mov rcx, r9
    rcx = v3917;

    // 0x1812aa67f: shr rcx, 0x3c
    rcx = t10;

    // 0x1812aa683: mov rax, r9
    rax = v3917;

    // 0x1812aa686: shr rax, 0x20
    rax = t11;

    // 0x1812aa68a: shr rax, cl
    rax = t12;

    // 0x1812aa68d: xor rax, r9
    rax = t13;

    // 0x1812aa690: imul rax, rdx
    rax = t14;

    // 0x1812aa694: xor rax, rsi
    rax = t15;

    // 0x1812aa6a1: mov r9, r8
    r9 = v3844;

    // 0x1812aa6a4: xor r9, rdx
    r9 = t16;

    // 0x1812aa6a7: imul r9, rdx
    r9 = t17;

    // 0x1812aa6ab: mov rcx, r9
    rcx = v3975;

    // 0x1812aa6ae: shr rcx, 0x3c
    rcx = t18;

    // 0x1812aa6b2: mov rbx, r9
    rbx = v3975;

    // 0x1812aa6b5: shr rbx, 0x20
    rbx = t19;

    // 0x1812aa6b9: shr rbx, cl
    rbx = t20;

    // 0x1812aa6c6: xor rcx, rax
    rcx = t21;

    // 0x1812aa6c9: xor rbx, r9
    rbx = t22;

    // 0x1812aa6cc: imul rbx, rdx
    rbx = t23;

    // 0x1812aa6d0: xor rbx, rsi
    rbx = t24;

    // 0x1812aa6dd: xor rdx, rbx
    rdx = t25;

    // 0x1812aa6e0: or rdx, rcx
    rdx = t26;

    // 0x1812aa6ed: mov r9, r8
    r9 = v3844;

    // 0x1812aa6f0: xor r9, rax
    r9 = t27;

    // 0x1812aa6f3: imul r9, rax
    r9 = t28;

    // 0x1812aa6f7: mov rcx, r9
    rcx = v4058;

    // 0x1812aa6fa: shr rcx, 0x3c
    rcx = t29;

    // 0x1812aa6fe: mov rbx, r9
    rbx = v4058;

    // 0x1812aa701: shr rbx, 0x20
    rbx = t30;

    // 0x1812aa705: shr rbx, cl
    rbx = t31;

    // 0x1812aa708: xor rbx, r9
    rbx = t32;

    // 0x1812aa70b: imul rbx, rax
    rbx = t33;

    // 0x1812aa70f: xor rbx, rsi
    rbx = t34;

    // 0x1812aa71c: xor rcx, rbx
    rcx = t35;

    // 0x1812aa71f: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2859;

    // 0x1812aa730: sub rax, rdi
    rax = v4123;

    // 0x1812aa740: or rcx, rdx
    rcx = t36;

    // 0x1812aa74d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3130;

    // 0x1812aa771: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3239;

    // 0x1812aa787: mov rdx, qword ptr [rbp - 8]
    rdx = v3299;

    // 0x1812aa7b3: sete r11b
    r11 = t37;

    // 0x1812aa7c4: mov r10, r8
    r10 = v3844;

    // 0x1812aa7c7: xor r10, rdx
    r10 = t38;

    // 0x1812aa7ca: imul r10, rdx
    r10 = t39;

    // 0x1812aa7ce: mov rcx, r10
    rcx = v4253;

    // 0x1812aa7d1: shr rcx, 0x3c
    rcx = t40;

    // 0x1812aa7d5: mov r15, r10
    r15 = v4253;

    // 0x1812aa7d8: shr r15, 0x20
    r15 = t41;

    // 0x1812aa7dc: shr r15, cl
    r15 = t42;

    // 0x1812aa7df: xor r15, r10
    r15 = t43;

    // 0x1812aa7e2: imul r15, rdx
    r15 = t44;

    // 0x1812aa7e6: xor r15, rsi
    r15 = t45;

    // 0x1812aa7e9: sub r15, rdi
    r15 = v4293;

    // 0x1812aa7ec: sub r15, rax
    r15 = v4300;

    // 0x1812aa7f9: add rcx, r15
    rcx = t46;

    // 0x1812aa7fc: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2792;

    // 0x1812aa800: add rdx, rdi
    rdx = v4326;

    // 0x1812aa807: add rax, rdx
    rax = v4328;

    // 0x1812aa81b: add rdx, rcx
    rdx = v4357;

    // 0x1812aa822: sub r8, r13
    r8 = v3844;

    // 0x1812aa825: mov r10, r11
    r10 = v4235;

    // 0x1812aa828: or r10, rbx
    r10 = v4116;

    // 0x1812aa82f: add r8, r13
    r8 = v4178;

    // 0x1812aa836: mov r9, qword ptr [rbp - 0x68]
    r9 = v2831;

    // 0x1812aa83a: sub r9, r14
    r9 = v4428;

    // 0x1812aa841: mov r15, qword ptr [rbp - 0x60]
    r15 = v2997;

    // 0x1812aa852: mov r13, rdx
    r13 = v4444;

    // 0x1812aa855: xor r13, rdi
    r13 = v4446;

    // 0x1812aa85c: mov rcx, r13
    rcx = v4457;

    // 0x1812aa863: mov rax, r13
    rax = v4457;

    // 0x1812aa86d: add r9, r14
    r9 = v4231;

    // 0x1812aa881: mov r8, rdx
    r8 = v4444;

    // 0x1812aa884: xor r8, rdi
    r8 = v4505;

    // 0x1812aa88b: mov rcx, r8
    rcx = v4516;

    // 0x1812aa892: mov r13, r8
    r13 = v4516;

    // 0x1812aa8bd: mov rsi, rdx
    rsi = v4444;

    // 0x1812aa8c0: xor rsi, rdi
    rsi = v4572;

    // 0x1812aa8c7: mov rcx, rsi
    rcx = v4583;

    // 0x1812aa8ce: mov r13, rsi
    r13 = v4583;

    // 0x1812aa8f9: xor rdx, rsi
    rdx = v4639;

    // 0x1812aa900: mov rcx, rdx
    rcx = v4648;

    // 0x1812aa907: mov r13, rdx
    r13 = v4648;

    // 0x1812aa911: or rdi, r8
    rdi = v4565;

    // 0x1812aa92d: or rax, rdi
    rax = v4677;

    // 0x1812aa93a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3466;

    // 0x1812aa942: mov r14, qword ptr [rbp - 0x38]
    r14 = v4369;

    // 0x1812aa94a: mov rax, qword ptr [rbp - 0x20]
    rax = v4409;

    // 0x1812aa95e: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2846;

    // 0x1812aa962: mov rax, rsi
    rax = v4770;

    // 0x1812aa965: and rax, 0xffffffffffffff00
    rax = t47;

    // 0x1812aa96b: or rdx, rax
    rdx = t48;

    // 0x1812aa978: imul rax, rdx
    rax = t49;

    // 0x1812aa97c: mov r8, qword ptr [rbp - 0x50]
    r8 = v3087;

    // 0x1812aa980: sub rax, r8
    rax = v4790;

    // 0x1812aa987: mov rdx, rsi
    rdx = v4770;

    // 0x1812aa98a: mov rdi, rsi
    rdi = v4770;

    // 0x1812aa98d: sub rdx, r8
    rdx = v4808;

    // 0x1812aa990: sub rdx, rax
    rdx = v4812;

    // 0x1812aa997: add rdx, rax
    rdx = v4804;

    // 0x1812aa99a: add rdx, r8
    rdx = v4794;

    // 0x1812aa9a5: mov rax, qword ptr [rbp - 0x70]
    rax = v2958;

    // 0x1812aa9a9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4201;

    // 0x1812aa9ad: sub rax, rdx
    rax = v4859;

    // 0x1812aa9b4: add rax, rdx
    rax = v4861;

    // 0x1812aa9bf: mov rax, qword ptr [rbp - 0x78]
    rax = v2971;

    // 0x1812aa9c3: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4184;

    // 0x1812aa9c7: sub rax, rdx
    rax = v4894;

    // 0x1812aa9ce: add rax, rdx
    rax = v4896;

    // 0x1812aa9d9: mov rax, qword ptr [rbp - 0x88]
    rax = v2984;

    // 0x1812aa9e0: mov rdx, qword ptr [rbp - 8]
    rdx = v4216;

    // 0x1812aa9e4: sub rax, rdx
    rax = v4929;

    // 0x1812aa9eb: add rax, rdx
    rax = v4931;

    // 0x1812aa9f6: mov eax, edi
    rax = t50;

    // 0x1812aa9f8: sub r15, rax
    r15 = t51;

    // 0x1812aa9ff: add r15, rax
    r15 = v4965;

    // 0x1812aaa0a: mov rax, qword ptr [rbp - 0x90]
    rax = v3010;

    // 0x1812aaa11: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4163;

    // 0x1812aaa15: sub rax, rdx
    rax = v4998;

    // 0x1812aaa1c: add rax, rdx
    rax = v5000;

    // 0x1812aaa27: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2792;

    // 0x1812aaa2b: sub rdx, rcx
    rdx = v5033;

    // 0x1812aaa3f: add rax, rcx
    rax = v4729;

    // 0x1812aaa77: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2818;

    // 0x1812aaab3: add rcx, rbx
    rcx = v5149;

    // 0x1812aaaba: add rax, rdx
    rax = v5108;

    // 0x1812aaabd: add rax, rcx
    rax = v5163;

    // 0x1812aaad7: pop rbp
    rbp = v2057;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v5087;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v5118;

    // 0x180390c4e: mov rsp, r12
    rsp = v2673;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t52;
    zmm0 = t53;
    zmm0 = t54;
    zmm0 = t55;
    zmm0 = t56;
    zmm0 = t57;

    // 0x180390c85: mov r12, rsp
    r12 = v6013;

    // 0x1810fc739: mov rbp, rsp
    rbp = v6105;

    // 0x1810fc743: mov rax, qword ptr [r12]
    rax = v6045;

    // 0x1810fc757: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1810fc76b: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v6066;

    // 0x1810fc7a8: mov r9, rsi
    r9 = v6212;

    // 0x1810fc7b6: mov rcx, rdx
    rcx = v6227;

    // 0x1810fc7b9: mov r15, rdx
    r15 = v6227;

    // 0x1810fc7bf: mov rdx, rcx
    rdx = v6233;

    // 0x1810fc7de: imul rsi, r9
    rsi = v6253;

    // 0x1810fc7e8: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1810fc7f1: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1810fc7fd: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v2055;

    // 0x1810fc81b: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1810fc85f: mov rsi, qword ptr [r12 + 0x170]
    rsi = t58;

    // 0x1810fc896: mov rax, qword ptr [rsi + rax]
    rax = v2050;

    // 0x1810fc8b8: mov r9, rdi
    r9 = v6168;

    // 0x1810fc8c3: mov rax, rcx
    rax = v6233;

    // 0x1810fc8df: imul rdi, rax
    rdi = v6493;

    // 0x1810fc921: mov r11, r13
    r11 = v6166;

    // 0x1810fc9bb: mov rdi, r15
    rdi = v6231;

    // 0x1810fc9db: mov r10, rsi
    r10 = v6787;

    // 0x1810fca60: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6261;

    // 0x1810fca7a: mov rdi, rdx
    rdi = v6937;

    // 0x1810fcacf: imul rdx, rax
    rdx = v7042;

    // 0x1810fcafd: add rsi, rcx
    rsi = v7097;

    // 0x1810fcb24: mov rbx, r8
    rbx = v6586;

    // 0x1810fcb31: mov r13, qword ptr [rbp - 0x80]
    r13 = v6307;

    // 0x1810fcb35: mov rax, r13
    rax = v7178;

    // 0x1810fcb38: and rax, rdx
    rax = t59;

    // 0x1810fcb3b: lea rcx, [r13 + 0x998]
    rcx = t60;

    // 0x1810fcb42: and rcx, rdx
    rcx = t61;

    // 0x1810fcb45: shr r13, 0x27
    r13 = t62;

    // 0x1810fcb4c: adc r13d, 0
    r13 = t63;

    // 0x1810fcb50: shl r13, 0x27
    r13 = t64;

    // 0x1810fcb54: or r13, rcx
    r13 = t65;

    // 0x1810fcb68: mov r8, qword ptr [rbp - 0x40]
    r8 = v6441;

    // 0x1810fcb6c: mov rsi, r8
    rsi = v7249;

    // 0x1810fcb6f: xor rsi, r10
    rsi = t66;

    // 0x1810fcb72: imul rsi, r10
    rsi = t67;

    // 0x1810fcb76: mov rcx, rsi
    rcx = v7260;

    // 0x1810fcb79: shr rcx, 0x3c
    rcx = t68;

    // 0x1810fcb7d: mov rdi, rsi
    rdi = v7260;

    // 0x1810fcb80: shr rdi, 0x20
    rdi = t69;

    // 0x1810fcb84: shr rdi, cl
    rdi = t70;

    // 0x1810fcb91: mov rdx, r8
    rdx = v7249;

    // 0x1810fcb94: xor rdx, r9
    rdx = t71;

    // 0x1810fcb97: imul rdx, r9
    rdx = t72;

    // 0x1810fcb9b: mov rcx, rdx
    rcx = v7300;

    // 0x1810fcb9e: shr rcx, 0x3c
    rcx = t73;

    // 0x1810fcba2: mov rax, rdx
    rax = v7300;

    // 0x1810fcba5: shr rax, 0x20
    rax = t74;

    // 0x1810fcba9: shr rax, cl
    rax = t75;

    // 0x1810fcbac: xor rdi, rsi
    rdi = t76;

    // 0x1810fcbaf: imul rdi, r10
    rdi = t77;

    // 0x1810fcbb3: xor rax, rdx
    rax = t78;

    // 0x1810fcbb6: imul rax, r9
    rax = t79;

    // 0x1810fcbba: mov r9, rax
    r9 = v7347;

    // 0x1810fcbc7: mov rsi, r8
    rsi = v7249;

    // 0x1810fcbca: xor rsi, rax
    rsi = t80;

    // 0x1810fcbcd: imul rsi, rax
    rsi = t81;

    // 0x1810fcbd1: mov rcx, rsi
    rcx = v7364;

    // 0x1810fcbd4: shr rcx, 0x3c
    rcx = t82;

    // 0x1810fcbd8: mov rdx, rsi
    rdx = v7364;

    // 0x1810fcbdb: shr rdx, 0x20
    rdx = t83;

    // 0x1810fcbdf: shr rdx, cl
    rdx = t84;

    // 0x1810fcbe2: xor rdx, rsi
    rdx = t85;

    // 0x1810fcbe5: imul rdx, rax
    rdx = t86;

    // 0x1810fcbe9: xor rdx, rdi
    rdx = t87;

    // 0x1810fcbf6: mov rsi, r8
    rsi = v7249;

    // 0x1810fcbf9: mov r10, r8
    r10 = v7249;

    // 0x1810fcbfc: xor rsi, rax
    rsi = t88;

    // 0x1810fcbff: imul rsi, rax
    rsi = t89;

    // 0x1810fcc03: mov rcx, rsi
    rcx = v7424;

    // 0x1810fcc06: shr rcx, 0x3c
    rcx = t90;

    // 0x1810fcc0a: mov r8, rsi
    r8 = v7424;

    // 0x1810fcc0d: shr r8, 0x20
    r8 = t91;

    // 0x1810fcc11: shr r8, cl
    r8 = t92;

    // 0x1810fcc1e: xor rcx, rdx
    rcx = t93;

    // 0x1810fcc21: xor r8, rsi
    r8 = t94;

    // 0x1810fcc24: imul r8, rax
    r8 = t95;

    // 0x1810fcc28: xor r8, rdi
    r8 = t96;

    // 0x1810fcc35: xor rax, r8
    rax = t97;

    // 0x1810fcc38: mov rsi, r13
    rsi = v7229;

    // 0x1810fcc3b: mov r8, qword ptr [rbp - 0x88]
    r8 = v6413;

    // 0x1810fcc42: sub rsi, r8
    rsi = v7489;

    // 0x1810fcc45: mov r13, rbx
    r13 = v7174;

    // 0x1810fcc4c: add rsi, r8
    rsi = v7491;

    // 0x1810fcc53: xor r9, rdi
    r9 = t98;

    // 0x1810fcc67: add rbx, r9
    rbx = t99;

    // 0x1810fcc6c: or rax, rcx
    rax = t100;

    // 0x1810fcc6f: mov rax, qword ptr [rbp - 0xa0]
    rax = v6374;

    // 0x1810fcc7d: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7128;

    // 0x1810fcc85: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6140;

    // 0x1810fcc91: mov rax, qword ptr [rbp - 0x98]
    rax = v6359;

    // 0x1810fcc9c: mov r14, rcx
    r14 = v7570;

    // 0x1810fcc9f: sete dl
    rdx = t101;

    // 0x1810fccac: mov r8, r10
    r8 = v7415;

    // 0x1810fccaf: xor r8, rax
    r8 = t102;

    // 0x1810fccb2: imul r8, rax
    r8 = t103;

    // 0x1810fccb6: mov rcx, r8
    rcx = v7637;

    // 0x1810fccb9: shr rcx, 0x3c
    rcx = t104;

    // 0x1810fccbd: mov r9, r8
    r9 = v7637;

    // 0x1810fccc0: shr r9, 0x20
    r9 = t105;

    // 0x1810fccc4: shr r9, cl
    r9 = t106;

    // 0x1810fccc7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6889;

    // 0x1810fcccf: xor r9, r8
    r9 = t107;

    // 0x1810fccd2: imul r9, rax
    r9 = t108;

    // 0x1810fccd6: xor r9, rdi
    r9 = t109;

    // 0x1810fcce8: sete cl
    rcx = t110;

    // 0x1810fcceb: mov r10, rcx
    r10 = v7714;

    // 0x1810fccf8: mov r9, rsi
    r9 = v7585;

    // 0x1810fccfb: mov r8, rsi
    r8 = v7585;

    // 0x1810fccfe: xor r8, rax
    r8 = v7718;

    // 0x1810fcd05: mov rcx, r8
    rcx = v7731;

    // 0x1810fcd0c: mov rdi, r8
    rdi = v7731;

    // 0x1810fcd16: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6993;

    // 0x1810fcd1d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7159;

    // 0x1810fcd25: and r10d, edx
    r10 = t111;

    // 0x1810fcd28: mov r11, r10
    r11 = v7776;

    // 0x1810fcd40: mov r8, r9
    r8 = v7720;

    // 0x1810fcd43: mov r10, r9
    r10 = v7720;

    // 0x1810fcd46: xor r8, rdx
    r8 = v7807;

    // 0x1810fcd4d: mov rcx, r8
    rcx = v7820;

    // 0x1810fcd54: mov rax, r8
    rax = v7820;

    // 0x1810fcd72: xor r9, r8
    r9 = v7867;

    // 0x1810fcd79: mov rcx, r9
    rcx = v7876;

    // 0x1810fcd80: mov rdx, r9
    rdx = v7876;

    // 0x1810fcd97: mov rsi, rcx
    rsi = v7907;

    // 0x1810fcdb2: mov r8, r10
    r8 = v7811;

    // 0x1810fcdb5: mov r15, r10
    r15 = v7811;

    // 0x1810fcdb8: xor r8, rdi
    r8 = v7945;

    // 0x1810fcdbf: mov rcx, r8
    rcx = v7958;

    // 0x1810fcdc6: mov r10, r8
    r10 = v7958;

    // 0x1810fcddd: mov r9, rcx
    r9 = v7989;

    // 0x1810fcdfb: mov r8, rcx
    r8 = v8029;

    // 0x1810fce02: imul rbx, r11
    rbx = t112;

    // 0x1810fce06: mov r14, qword ptr [rbp - 0x48]
    r14 = v6473;

    // 0x1810fce0d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6212;

    // 0x1810fce21: sub rdx, rbx
    rdx = t113;

    // 0x1810fce24: imul rdx, rcx
    rdx = v8079;

    // 0x1810fce28: mov rcx, r9
    rcx = v7996;

    // 0x1810fce3b: mov rsi, rcx
    rsi = v8111;

    // 0x1810fce4c: mov r8, r15
    r8 = v7949;

    // 0x1810fce4f: xor r8, rdi
    r8 = v8131;

    // 0x1810fce56: mov rcx, r8
    rcx = v8142;

    // 0x1810fce5d: mov r10, r8
    r10 = v8142;

    // 0x1810fce71: add rdx, rbx
    rdx = t114;

    // 0x1810fce74: sub r10, rdx
    r10 = t115;

    // 0x1810fce81: add r9, r10
    r9 = t116;

    // 0x1810fce88: add r9, rdx
    r9 = v8189;

    // 0x1810fce95: mov rax, qword ptr [rbp - 0x90]
    rax = v6387;

    // 0x1810fce9c: mov rdi, rax
    rdi = v8229;

    // 0x1810fce9f: xor rdi, rsi
    rdi = v8227;

    // 0x1810fcea6: mov rcx, rdi
    rcx = v8240;

    // 0x1810fcead: mov rdx, rdi
    rdx = v8240;

    // 0x1810fcec1: mov r10, rax
    r10 = v8229;

    // 0x1810fcec4: mov r11, rax
    r11 = v8229;

    // 0x1810fcec7: xor r10, r8
    r10 = v8269;

    // 0x1810fcece: mov rcx, r10
    rcx = v8282;

    // 0x1810fced5: mov rax, r10
    rax = v8282;

    // 0x1810fcf07: mov rdi, r11
    rdi = v8273;

    // 0x1810fcf0a: xor rdi, rdx
    rdi = v8349;

    // 0x1810fcf11: mov rcx, rdi
    rcx = v8360;

    // 0x1810fcf18: mov r8, rdi
    r8 = v8360;

    // 0x1810fcf4b: sub r12, r9
    r12 = t117;

    // 0x1810fcf58: imul r12, rdi
    r12 = v8429;

    // 0x1810fcf6d: mov r8, r11
    r8 = v8273;

    // 0x1810fcf70: xor r8, rsi
    r8 = v8463;

    // 0x1810fcf77: mov rcx, r8
    rcx = v8474;

    // 0x1810fcf7e: mov r10, r8
    r10 = v8474;

    // 0x1810fcfa8: mov rdx, rsi
    rdx = v8545;

    // 0x1810fcfb5: mov r10, r11
    r10 = v8273;

    // 0x1810fcfb8: xor r10, r8
    r10 = v8549;

    // 0x1810fcfbf: mov rcx, r10
    rcx = v8560;

    // 0x1810fcfc6: mov rsi, r10
    rsi = v8560;

    // 0x1810fcfe4: sub rsi, r9
    rsi = t118;

    // 0x1810fcfe7: sub rsi, r12
    rsi = t119;

    // 0x1810fcff4: mov r15, qword ptr [rbp - 0x78]
    r15 = v6294;

    // 0x1810fcff8: mov r10, r15
    r10 = v8645;

    // 0x1810fcffb: xor r10, rdi
    r10 = t120;

    // 0x1810fcffe: imul r10, rdi
    r10 = t121;

    // 0x1810fd002: mov rcx, r10
    rcx = v8656;

    // 0x1810fd005: shr rcx, 0x3c
    rcx = t122;

    // 0x1810fd009: mov rax, r10
    rax = v8656;

    // 0x1810fd00c: shr rax, 0x20
    rax = t123;

    // 0x1810fd010: shr rax, cl
    rax = t124;

    // 0x1810fd01d: add r8, rsi
    r8 = t125;

    // 0x1810fd020: xor rax, r10
    rax = t126;

    // 0x1810fd023: imul rax, rdi
    rax = t127;

    // 0x1810fd031: mov rdi, r15
    rdi = v8645;

    // 0x1810fd034: xor rdi, rsi
    rdi = t128;

    // 0x1810fd037: imul rdi, rsi
    rdi = t129;

    // 0x1810fd03b: mov rcx, rdi
    rcx = v8717;

    // 0x1810fd03e: shr rcx, 0x3c
    rcx = t130;

    // 0x1810fd042: mov r10, rdi
    r10 = v8717;

    // 0x1810fd045: shr r10, 0x20
    r10 = t131;

    // 0x1810fd049: shr r10, cl
    r10 = t132;

    // 0x1810fd04c: xor r10, rdi
    r10 = t133;

    // 0x1810fd04f: imul r10, rsi
    r10 = t134;

    // 0x1810fd053: xor r10, rax
    r10 = t135;

    // 0x1810fd060: xor rsi, r10
    rsi = t136;

    // 0x1810fd06d: mov r11, r15
    r11 = v8645;

    // 0x1810fd070: xor r11, r10
    r11 = t137;

    // 0x1810fd073: imul r11, r10
    r11 = t138;

    // 0x1810fd077: mov rcx, r11
    rcx = v8784;

    // 0x1810fd07a: shr rcx, 0x3c
    rcx = t139;

    // 0x1810fd07e: mov rdi, r11
    rdi = v8784;

    // 0x1810fd081: shr rdi, 0x20
    rdi = t140;

    // 0x1810fd085: shr rdi, cl
    rdi = t141;

    // 0x1810fd088: xor rdi, r11
    rdi = t142;

    // 0x1810fd08b: imul rdi, r10
    rdi = t143;

    // 0x1810fd08f: xor rdi, rax
    rdi = t144;

    // 0x1810fd09c: mov r11, r15
    r11 = v8645;

    // 0x1810fd09f: xor r11, r10
    r11 = t145;

    // 0x1810fd0a2: imul r11, r10
    r11 = t146;

    // 0x1810fd0a6: mov rcx, r11
    rcx = v8842;

    // 0x1810fd0a9: shr rcx, 0x3c
    rcx = t147;

    // 0x1810fd0ad: mov rbx, r11
    rbx = v8842;

    // 0x1810fd0b0: shr rbx, 0x20
    rbx = t148;

    // 0x1810fd0b4: shr rbx, cl
    rbx = t149;

    // 0x1810fd0c1: xor rcx, rdi
    rcx = t150;

    // 0x1810fd0c4: or rcx, rsi
    rcx = t151;

    // 0x1810fd0c7: xor rbx, r11
    rbx = t152;

    // 0x1810fd0ca: imul rbx, r10
    rbx = t153;

    // 0x1810fd0ce: xor rbx, rax
    rbx = t154;

    // 0x1810fd0db: xor rsi, rbx
    rsi = t155;

    // 0x1810fd0e2: mov rdi, r13
    rdi = v7501;

    // 0x1810fd0ea: lea r14, [r12 + r8]
    r14 = v8450;

    // 0x1810fd0ee: add r14, r9
    r14 = t156;

    // 0x1810fd0fb: sub r10, r14
    r10 = t157;

    // 0x1810fd10b: or rsi, rcx
    rsi = t158;

    // 0x1810fd10e: sete dl
    rdx = t159;

    // 0x1810fd11b: mov rbx, r15
    rbx = v8645;

    // 0x1810fd11e: xor rbx, rsi
    rbx = t160;

    // 0x1810fd121: imul rbx, rsi
    rbx = t161;

    // 0x1810fd125: mov rcx, rbx
    rcx = v8993;

    // 0x1810fd128: shr rcx, 0x3c
    rcx = t162;

    // 0x1810fd12c: mov r11, rbx
    r11 = v8993;

    // 0x1810fd12f: shr r11, 0x20
    r11 = t163;

    // 0x1810fd133: shr r11, cl
    r11 = t164;

    // 0x1810fd140: mov r13, qword ptr [rbp - 0x30]
    r13 = v7109;

    // 0x1810fd144: mov r15, qword ptr [rbp - 0x68]
    r15 = v7507;

    // 0x1810fd14e: xor r11, rbx
    r11 = t165;

    // 0x1810fd151: imul r11, rsi
    r11 = t166;

    // 0x1810fd155: xor r11, rax
    r11 = t167;

    // 0x1810fd15c: mov rax, r11
    rax = v9057;

    // 0x1810fd15f: sub rax, r9
    rax = t168;

    // 0x1810fd162: sub rax, r12
    rax = t169;

    // 0x1810fd165: sub rax, r8
    rax = v9085;

    // 0x1810fd168: sub rax, r10
    rax = v9093;

    // 0x1810fd175: add rcx, rax
    rcx = t170;

    // 0x1810fd178: add r14, qword ptr [rbp - 0xc0]
    r14 = t171;

    // 0x1810fd17f: add r14, r10
    r14 = v9119;

    // 0x1810fd182: mov r9, rdx
    r9 = v9039;

    // 0x1810fd18d: add r14, rcx
    r14 = v9127;

    // 0x1810fd19a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6473;

    // 0x1810fd1a1: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6153;

    // 0x1810fd1a8: sub rdx, rax
    rdx = t172;

    // 0x1810fd1b5: add rcx, rdx
    rcx = t173;

    // 0x1810fd1b8: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8029;

    // 0x1810fd1c4: mov r8, qword ptr [rbp - 0x10]
    r8 = v6140;

    // 0x1810fd1c8: mov r10, qword ptr [rbp - 0x40]
    r10 = v6441;

    // 0x1810fd1cc: sub r8, r10
    r8 = t174;

    // 0x1810fd1cf: mov rsi, r9
    rsi = v9135;

    // 0x1810fd1d2: or rsi, qword ptr [rbp - 0x28]
    rsi = v8949;

    // 0x1810fd1da: mov r15, qword ptr [rbp - 0xc8]
    r15 = v8437;

    // 0x1810fd1e1: or rsi, r15
    rsi = v9236;

    // 0x1810fd1e4: mov r13, qword ptr [rbp - 0x38]
    r13 = v8059;

    // 0x1810fd1e8: mov r11, r13
    r11 = v9245;

    // 0x1810fd1eb: or r11, qword ptr [rbp - 0x20]
    r11 = v9247;

    // 0x1810fd1ef: mov r9, qword ptr [rbp - 8]
    r9 = v8591;

    // 0x1810fd1f3: or r11, r9
    r11 = v9249;

    // 0x1810fd1f9: mov r12, qword ptr [rbp - 0x18]
    r12 = v7776;

    // 0x1810fd1fd: or r11, r12
    r11 = t175;

    // 0x1810fd204: imul r8, r11
    r8 = t176;

    // 0x1810fd208: add r8, r10
    r8 = t177;

    // 0x1810fd20f: mov r8b, byte ptr [rbp - 0x70]
    r8 = t178;

    // 0x1810fd21a: setne bl
    rbx = t179;

    // 0x1810fd21d: or bl, r8b
    rbx = t179;

    // 0x1810fd220: and bl, dl
    rbx = t180;

    // 0x1810fd226: or r8, r9
    r8 = v9256;

    // 0x1810fd229: or r8, rsi
    r8 = v9238;

    // 0x1810fd22c: imul r8, rcx
    r8 = v9183;

    // 0x1810fd24b: mov r11, qword ptr [rbp - 0x78]
    r11 = v6294;

    // 0x1810fd24f: imul rdx, r11
    rdx = t181;

    // 0x1810fd253: sub rdx, r10
    rdx = t182;

    // 0x1810fd256: imul rdx, r12
    rdx = t183;

    // 0x1810fd25a: add rdx, r10
    rdx = t184;

    // 0x1810fd25d: mov rbx, r9
    rbx = v9256;

    // 0x1810fd260: or rbx, r15
    rbx = v9236;

    // 0x1810fd271: mov r9, r11
    r9 = v9390;

    // 0x1810fd274: and r9, r10
    r9 = t185;

    // 0x1810fd277: add r9, r9
    r9 = t186;

    // 0x1810fd27a: lea rcx, [r11 + r10]
    rcx = t187;

    // 0x1810fd27e: mov rsi, rcx
    rsi = v9455;

    // 0x1810fd281: sub rcx, r9
    rcx = t188;

    // 0x1810fd28e: and rsi, rax
    rsi = t189;

    // 0x1810fd291: and rcx, rax
    rcx = t190;

    // 0x1810fd294: add r8, rdi
    r8 = t191;

    // 0x1810fd2a1: mov r9, r11
    r9 = v9390;

    // 0x1810fd2a4: imul r9, rdi
    r9 = t192;

    // 0x1810fd2a8: sub r9, rdx
    r9 = t193;

    // 0x1810fd2ab: imul r9, r13
    r9 = v9499;

    // 0x1810fd2af: mov r13, rbx
    r13 = v9418;

    // 0x1810fd2b2: or r13, qword ptr [rbp - 0x20]
    r13 = v9511;

    // 0x1810fd2b6: mov r15, r11
    r15 = v9390;

    // 0x1810fd2b9: sub r15, rdx
    r15 = t194;

    // 0x1810fd2bc: sub r15, r9
    r15 = t195;

    // 0x1810fd2bf: imul r15, r13
    r15 = v9530;

    // 0x1810fd2c3: mov rbx, r11
    rbx = v9390;

    // 0x1810fd2c6: shr rbx, 0x27
    rbx = t196;

    // 0x1810fd2ca: mov r12, r11
    r12 = v9390;

    // 0x1810fd2cd: shr r12, 0x26
    r12 = t197;

    // 0x1810fd2d1: and r12d, 0x1d27c
    r12 = t198;

    // 0x1810fd2dd: seta al
    rax = t199;

    // 0x1810fd2e0: or eax, r12d
    rax = t200;

    // 0x1810fd2f0: lea rsi, [rsi + r14 - 0x25cd]
    rsi = t201;

    // 0x1810fd2fc: mov r14, qword ptr [rbp - 0xd8]
    r14 = v6022;

    // 0x1810fd306: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9296;

    // 0x1810fd30e: adc ebx, 0
    rbx = t202;

    // 0x1810fd315: sub ebx, eax
    rbx = t203;

    // 0x1810fd317: add ebx, 0xe93e
    rbx = t204;

    // 0x1810fd31d: shl rbx, 0x27
    rbx = t205;

    // 0x1810fd321: or rbx, rcx
    rbx = t206;

    // 0x1810fd324: mov rcx, rbx
    rcx = v9687;

    // 0x1810fd327: imul rbx, rdi
    rbx = t207;

    // 0x1810fd32b: sub rcx, rdx
    rcx = t208;

    // 0x1810fd32e: sub rcx, r9
    rcx = t209;

    // 0x1810fd331: sub rbx, rdx
    rbx = t210;

    // 0x1810fd334: sub rbx, r9
    rbx = t211;

    // 0x1810fd337: add r9, rdx
    r9 = t212;

    // 0x1810fd33a: sub rcx, r15
    rcx = t213;

    // 0x1810fd33d: sub rbx, r15
    rbx = t214;

    // 0x1810fd340: add r9, r15
    r9 = t215;

    // 0x1810fd343: mov r11, qword ptr [rbp - 0x28]
    r11 = v8949;

    // 0x1810fd34b: sub rbx, rcx
    rbx = v9748;

    // 0x1810fd34e: add r9, rcx
    r9 = v9756;

    // 0x1810fd351: mov r15, qword ptr [rbp - 0x30]
    r15 = v9039;

    // 0x1810fd359: add r9, rbx
    r9 = v9778;

    // 0x1810fd36a: mov r12, qword ptr [rbp - 0x48]
    r12 = v6473;

    // 0x1810fd388: mov r10, qword ptr [rbp - 0x80]
    r10 = v6307;

    // 0x1810fd38c: mov rcx, r10
    rcx = v9834;

    // 0x1810fd38f: imul rcx, rsi
    rcx = t216;

    // 0x1810fd393: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v7229;

    // 0x1810fd39a: lea rdx, [r8 + rbx]
    rdx = t217;

    // 0x1810fd39e: imul rbx, rsi
    rbx = t218;

    // 0x1810fd3ac: imul r9, r10
    r9 = t219;

    // 0x1810fd3b0: add r9, r8
    r9 = t220;

    // 0x1810fd3b3: imul r9, qword ptr [rbp - 0x18]
    r9 = t221;

    // 0x1810fd3b8: add rcx, r8
    rcx = t222;

    // 0x1810fd3bb: sub rcx, r9
    rcx = t223;

    // 0x1810fd3be: add rbx, r8
    rbx = t224;

    // 0x1810fd3c1: lea rsi, [r8 + r10]
    rsi = t225;

    // 0x1810fd3c5: sub rsi, r9
    rsi = t226;

    // 0x1810fd3c8: sub rdx, r9
    rdx = t227;

    // 0x1810fd3cb: sub rbx, r9
    rbx = t228;

    // 0x1810fd3ce: mov r8, rbx
    r8 = v9910;

    // 0x1810fd3d1: add r9, rax
    r9 = t229;

    // 0x1810fd3d4: mov rbx, qword ptr [rbp - 0x38]
    rbx = v8059;

    // 0x1810fd3d8: imul rcx, rbx
    rcx = v9876;

    // 0x1810fd3dc: sub rsi, rcx
    rsi = t230;

    // 0x1810fd3df: sub rdx, rcx
    rdx = t231;

    // 0x1810fd3e2: sub r8, rcx
    r8 = t232;

    // 0x1810fd3e5: add r9, rcx
    r9 = t233;

    // 0x1810fd3ec: imul rsi, r13
    rsi = v9934;

    // 0x1810fd3f0: sub rdx, rsi
    rdx = t234;

    // 0x1810fd3f3: mov rcx, r8
    rcx = v9950;

    // 0x1810fd3f6: sub rcx, rsi
    rcx = t235;

    // 0x1810fd3f9: add r9, rsi
    r9 = t236;

    // 0x1810fd400: sub rcx, rdx
    rcx = v9991;

    // 0x1810fd403: add r9, rdx
    r9 = v9999;

    // 0x1810fd410: add rax, r9
    rax = t237;

    // 0x1810fd413: mov r9, r15
    r9 = v9786;

    // 0x1810fd41a: add rax, rcx
    rax = v10029;

    // 0x1810fd41d: mov r10, r14
    r10 = v9616;

    // 0x1810fd427: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6320;

    // 0x1810fd42e: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v6426;

    // 0x1810fd435: sub rdx, rcx
    rdx = t238;

    // 0x1810fd438: mov r15, qword ptr [rbp - 8]
    r15 = v9418;

    // 0x1810fd43c: imul rdx, r15
    rdx = v10068;

    // 0x1810fd440: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v6346;

    // 0x1810fd447: mov rax, rdi
    rax = v10082;

    // 0x1810fd44a: sub rax, rcx
    rax = t239;

    // 0x1810fd44d: add rcx, rdx
    rcx = t240;

    // 0x1810fd450: sub rax, rdx
    rax = t241;

    // 0x1810fd453: mov r14, qword ptr [rbp - 0x50]
    r14 = v9218;

    // 0x1810fd45b: add rax, rcx
    rax = v10094;

    // 0x1810fd46f: mov r8, qword ptr [rbp - 0xe8]
    r8 = v6333;

    // 0x1810fd47a: mov rdx, rbx
    rdx = v9928;

    // 0x1810fd48f: add rax, rcx
    rax = v10139;

    // 0x1810fd4b6: add rcx, rsi
    rcx = v10165;

    // 0x1810fd4b9: add r8, rsi
    r8 = v10165;

    // 0x1810fd4bc: mov edx, dword ptr [rbp - 0xa8]
    rdx = t242;

    // 0x1810fd4cc: imul rsi, rdx
    rsi = t243;

    // 0x1810fd4d0: add rdx, r8
    rdx = v10198;

    // 0x1810fd4d3: add rsi, r8
    rsi = v10202;

    // 0x1810fd4da: add rax, rcx
    rax = v10222;

    // 0x1810fd4dd: sub rdx, rcx
    rdx = v10206;

    // 0x1810fd4e0: sub rsi, rcx
    rsi = v10214;

    // 0x1810fd4e7: add rax, rdx
    rax = v10250;

    // 0x1810fd4ea: sub rsi, rdx
    rsi = v10242;

    // 0x1810fd4f1: mov r13, r9
    r13 = v10037;

    // 0x1810fd4f4: add rsi, rax
    rsi = v10254;

    // 0x1810fd508: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6387;

    // 0x1810fd50f: mov rax, rcx
    rax = v10297;

    // 0x1810fd516: mov rdx, rdi
    rdx = v10082;

    // 0x1810fd519: add rdx, rax
    rdx = v10305;

    // 0x1810fd51c: imul rdx, qword ptr [rbp - 0x58]
    rdx = t244;

    // 0x1810fd52f: add rdx, r8
    rdx = v10315;

    // 0x1810fd539: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6307;

    // 0x1810fd53d: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6359;

    // 0x1810fd544: sub rdx, rsi
    rdx = v10344;

    // 0x1810fd54b: add rdx, rsi
    rdx = v10346;

    // 0x1810fd555: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6374;

    // 0x1810fd55c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6294;

    // 0x1810fd560: sub rsi, rdx
    rsi = v10381;

    // 0x1810fd567: add rsi, rdx
    rsi = v10379;

    // 0x1810fd571: xor rdx, rcx
    rdx = v10379;

    // 0x1810fd589: add rcx, rax
    rcx = v10301;

    // 0x1810fd590: sub rax, rcx
    rax = v10301;

    // 0x1810fd593: add rdx, rax
    rdx = v10450;

    // 0x1810fd59b: add rcx, rdx
    rcx = v10466;

    // 0x1810fd59e: add r8, rcx
    r8 = v10470;

    // 0x1810fd5a1: sub r9, rcx
    r9 = v10428;

    // 0x1810fd5a4: sub rax, rdx
    rax = v10450;

    // 0x1810fd5ab: add r8, r9
    r8 = v10502;

    // 0x1810fd5ae: sub rax, r9
    rax = v10494;

    // 0x1810fd5cb: add rdx, rax
    rdx = v10533;

    // 0x1810fd5d2: add r8, rdx
    r8 = v10549;

    // 0x1810fd5d5: sub rax, rdx
    rax = v10514;

    // 0x1810fd5e2: add rcx, rax
    rcx = v10569;

    // 0x1810fd5e9: add rcx, r8
    rcx = v10553;

    // 0x1810fd5f3: mov r12, r10
    r12 = v10051;

    // 0x1810fd600: mov r11, qword ptr [rbp - 0x88]
    r11 = v6413;

    // 0x1810fd615: add r9, r11
    r9 = v10612;

    // 0x1810fd618: imul r9, rbx
    r9 = v10614;

    // 0x1810fd61c: mov r15, r13
    r15 = v10274;

    // 0x1810fd61f: mov r8, r13
    r8 = v10274;

    // 0x1810fd622: or r15, rbx
    r15 = v9928;

    // 0x1810fd62f: imul r14, qword ptr [rbp - 0x18]
    r14 = t245;

    // 0x1810fd63e: add rax, r14
    rax = t246;

    // 0x1810fd641: imul rax, rbx
    rax = v10645;

    // 0x1810fd649: mov rcx, rbx
    rcx = v9928;

    // 0x1810fd656: mov r13, qword ptr [rbp - 0x110]
    r13 = v6400;

    // 0x1810fd65d: imul rsi, r13
    rsi = t247;

    // 0x1810fd661: imul rcx, r13
    rcx = v10672;

    // 0x1810fd66f: imul r10, rcx
    r10 = t248;

    // 0x1810fd673: add r10, rsi
    r10 = t249;

    // 0x1810fd680: imul rsi, rcx
    rsi = t250;

    // 0x1810fd692: imul rbx, r13
    rbx = t251;

    // 0x1810fd696: add rbx, rsi
    rbx = t252;

    // 0x1810fd699: imul rbx, qword ptr [rbp - 0x60]
    rbx = v10710;

    // 0x1810fd69e: imul r13, rcx
    r13 = t253;

    // 0x1810fd6a2: mov rax, qword ptr [rbp - 0xb0]
    rax = v6993;

    // 0x1810fd6a9: add rax, r13
    rax = t254;

    // 0x1810fd6b6: mov rdi, qword ptr [rbp - 0x108]
    rdi = v6166;

    // 0x1810fd6c1: add rcx, r13
    rcx = t255;

    // 0x1810fd6c4: add rax, rsi
    rax = t256;

    // 0x1810fd6c7: add rcx, rsi
    rcx = t257;

    // 0x1810fd6ca: add r10, rbx
    r10 = t258;

    // 0x1810fd6cd: sub rax, rbx
    rax = t259;

    // 0x1810fd6d0: sub rcx, rbx
    rcx = t260;

    // 0x1810fd6d3: mov rbx, qword ptr [rbp - 0x28]
    rbx = v8949;

    // 0x1810fd6db: add r10, rax
    r10 = v10768;

    // 0x1810fd6de: sub rcx, rax
    rcx = v10784;

    // 0x1810fd6eb: add rsi, rcx
    rsi = t261;

    // 0x1810fd6f2: add rsi, r10
    rsi = v10798;

    // 0x1810fd6f5: mov r8, r12
    r8 = v10602;

    // 0x1810fd70a: mov rax, qword ptr [rbp - 0x88]
    rax = v6413;

    // 0x1810fd71f: mov rax, qword ptr [rbp - 0x70]
    rax = v9369;

    // 0x1810fd726: mov r13, qword ptr [rbp - 0x20]
    r13 = v8111;

    // 0x1810fd72e: add r9, rax
    r9 = v10622;

    // 0x1810fd731: add rcx, r9
    rcx = v10892;

    // 0x1810fd745: mov r12, qword ptr [rbp - 8]
    r12 = v9418;

    // 0x1810fd749: imul rdx, r12
    rdx = v10908;

    // 0x1810fd753: sub rsi, rax
    rsi = v10939;

    // 0x1810fd777: sub rsi, rax
    rsi = v10979;

    // 0x1810fd784: add rcx, r9
    rcx = v11011;

    // 0x1810fd787: sub rsi, r9
    rsi = v11003;

    // 0x1810fd797: mov rdi, qword ptr [rbp - 0x30]
    rdi = v9039;

    // 0x1810fd79f: add rdx, rcx
    rdx = v11015;

    // 0x1810fd7a9: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v6127;

    // 0x1810fd7b0: mov rax, qword ptr [rbp - 0x100]
    rax = v7526;

    // 0x1810fd7b7: add rax, rsi
    rax = t262;

    // 0x1810fd7c4: sub rcx, rax
    rcx = t263;

    // 0x1810fd7c7: imul r15, rcx
    r15 = v11080;

    // 0x1810fd7d5: add rcx, rax
    rcx = t264;

    // 0x1810fd7d8: add rcx, r15
    rcx = t265;

    // 0x1810fd7ec: add rcx, qword ptr [rbp - 0x68]
    rcx = t266;

    // 0x1810fd801: mov rax, rdi
    rax = v11041;

    // 0x1810fd804: add rdx, rcx
    rdx = v11133;

    // 0x1810fd80e: mov rdi, r8
    rdi = v10836;

    // 0x1810fd81b: imul rcx, qword ptr [rbp - 0x18]
    rcx = t267;

    // 0x1810fd820: mov r11, qword ptr [rbp - 0x10]
    r11 = v10653;

    // 0x1810fd824: sub r14, r11
    r14 = t268;

    // 0x1810fd831: add rdx, r14
    rdx = t269;

    // 0x1810fd838: sub r14, rdx
    r14 = v11176;

    // 0x1810fd845: add rsi, r14
    rsi = t270;

    // 0x1810fd848: imul rsi, r12
    rsi = v11208;

    // 0x1810fd84c: sub r14, rsi
    r14 = t271;

    // 0x1810fd859: add r8, r14
    r8 = t272;

    // 0x1810fd860: sub r14, r8
    r14 = v11220;

    // 0x1810fd86d: add r14, r9
    r14 = t273;

    // 0x1810fd874: add rcx, qword ptr [rbp - 0xb8]
    rcx = t274;

    // 0x1810fd87b: add rcx, r11
    rcx = t275;

    // 0x1810fd87e: add rcx, rdx
    rcx = v11272;

    // 0x1810fd881: add rcx, rsi
    rcx = t276;

    // 0x1810fd884: add rcx, r8
    rcx = v11288;

    // 0x1810fd887: add rcx, r14
    rcx = v11296;

    // 0x1810fd894: add rax, rcx
    rax = t277;

    // 0x1810fd897: add rax, qword ptr [rbp - 0x40]
    rax = t278;

    // 0x1810fd89b: mov r12, rdi
    r12 = v11166;

    // 0x1810fd8a5: pop rbp
    rbp = v5205;

    // 0x1803d636d: mov rsp, r12
    rsp = v11330;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9629;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9483;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9792;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10043;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10116;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10276;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10325;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10360;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x0;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10395;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v10583;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10828;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v11047;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803d637d: ret
    rsp = 0x7fff001ff170;

    // 0x18039f09d: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xf0;
    *(uint64_t*)0x7fff001fee38 = 0x18039f0a2;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t279;
    *(uint8_t*)0x7fff001fee4e = t280;
    *(uint8_t*)0x7fff001fee4d = t281;
    *(uint8_t*)0x7fff001fee4c = t282;
    *(uint8_t*)0x7fff001fee4b = t283;
    *(uint8_t*)0x7fff001fee4a = t284;
    *(uint8_t*)0x7fff001fee49 = t285;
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
    *(uint8_t*)0x7fff001fee7f = t286;
    *(uint8_t*)0x7fff001fee7e = t287;
    *(uint8_t*)0x7fff001fee7d = t288;
    *(uint8_t*)0x7fff001fee7c = t289;
    *(uint8_t*)0x7fff001fee7b = t290;
    *(uint8_t*)0x7fff001fee7a = t291;
    *(uint8_t*)0x7fff001fee79 = t292;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t293;
    *(uint8_t*)0x7fff001fee26 = t294;
    *(uint8_t*)0x7fff001fee25 = t295;
    *(uint8_t*)0x7fff001fee24 = t296;
    *(uint8_t*)0x7fff001fee23 = t297;
    *(uint8_t*)0x7fff001fee22 = t298;
    *(uint8_t*)0x7fff001fee21 = t299;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t300;
    *(uint8_t*)0x7fff001feebe = t301;
    *(uint8_t*)0x7fff001feebd = t302;
    *(uint8_t*)0x7fff001feebc = t303;
    *(uint8_t*)0x7fff001feebb = t304;
    *(uint8_t*)0x7fff001feeba = t305;
    *(uint8_t*)0x7fff001feeb9 = t306;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t307;
    *(uint8_t*)0x7fff001feec6 = t308;
    *(uint8_t*)0x7fff001feec5 = t309;
    *(uint8_t*)0x7fff001feec4 = t310;
    *(uint8_t*)0x7fff001feec3 = t311;
    *(uint8_t*)0x7fff001feec2 = t312;
    *(uint8_t*)0x7fff001feec1 = t313;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t314;
    *(uint8_t*)0x7fff001feee6 = t315;
    *(uint8_t*)0x7fff001feee5 = t316;
    *(uint8_t*)0x7fff001feee4 = t317;
    *(uint8_t*)0x7fff001feee3 = t318;
    *(uint8_t*)0x7fff001feee2 = t319;
    *(uint8_t*)0x7fff001feee1 = t320;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t321;
    *(uint8_t*)0x7fff001feefe = t322;
    *(uint8_t*)0x7fff001feefd = t323;
    *(uint8_t*)0x7fff001feefc = t324;
    *(uint8_t*)0x7fff001feefb = t325;
    *(uint8_t*)0x7fff001feefa = t326;
    *(uint8_t*)0x7fff001feef9 = t327;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t328;
    *(uint8_t*)0x7fff001fef0e = t329;
    *(uint8_t*)0x7fff001fef0d = t330;
    *(uint8_t*)0x7fff001fef0c = t331;
    *(uint8_t*)0x7fff001fef0b = t332;
    *(uint8_t*)0x7fff001fef0a = t333;
    *(uint8_t*)0x7fff001fef09 = t334;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t335;
    *(uint8_t*)0x7fff001fef36 = t336;
    *(uint8_t*)0x7fff001fef35 = t337;
    *(uint8_t*)0x7fff001fef34 = t338;
    *(uint8_t*)0x7fff001fef33 = t339;
    *(uint8_t*)0x7fff001fef32 = t340;
    *(uint8_t*)0x7fff001fef31 = t341;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t342;
    *(uint8_t*)0x7fff001fef66 = t343;
    *(uint8_t*)0x7fff001fef65 = t344;
    *(uint8_t*)0x7fff001fef64 = t345;
    *(uint8_t*)0x7fff001fef63 = t346;
    *(uint8_t*)0x7fff001fef62 = t347;
    *(uint8_t*)0x7fff001fef61 = t348;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t349;
    *(uint8_t*)0x7fff001fef7e = t350;
    *(uint8_t*)0x7fff001fef7d = t351;
    *(uint8_t*)0x7fff001fef7c = t352;
    *(uint8_t*)0x7fff001fef7b = t353;
    *(uint8_t*)0x7fff001fef7a = t354;
    *(uint8_t*)0x7fff001fef79 = t355;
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
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t356;
    *(uint8_t*)0x7fff001fefbe = t357;
    *(uint8_t*)0x7fff001fefbd = t358;
    *(uint8_t*)0x7fff001fefbc = t359;
    *(uint8_t*)0x7fff001fefbb = t360;
    *(uint8_t*)0x7fff001fefba = t361;
    *(uint8_t*)0x7fff001fefb9 = t362;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x18039f0ac: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180dd7e5c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180dd7e6d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1812aa293: push rbp
    *(uint8_t*)0x7fff001fee37 = t356;
    *(uint8_t*)0x7fff001fee36 = t357;
    *(uint8_t*)0x7fff001fee35 = t358;
    *(uint8_t*)0x7fff001fee34 = t359;
    *(uint8_t*)0x7fff001fee33 = t360;
    *(uint8_t*)0x7fff001fee32 = t361;
    *(uint8_t*)0x7fff001fee31 = t362;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1812aa2a2: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x8d;
    *(uint8_t*)0x7fff001fee06 = 0x1b;
    *(uint8_t*)0x7fff001fee05 = 0x8f;
    *(uint8_t*)0x7fff001fee04 = 0x72;
    *(uint8_t*)0x7fff001fee03 = 0x98;
    *(uint8_t*)0x7fff001fee02 = 0x84;
    *(uint8_t*)0x7fff001fee01 = 0xba;
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x1812aa2ab: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t363;
    *(uint8_t*)0x7fff001fee16 = t364;
    *(uint8_t*)0x7fff001fee15 = t365;
    *(uint8_t*)0x7fff001fee14 = t366;
    *(uint8_t*)0x7fff001fee13 = t367;
    *(uint8_t*)0x7fff001fee12 = t368;
    *(uint8_t*)0x7fff001fee11 = t369;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x1812aa2b4: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x7f;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0xb6;
    *(uint64_t*)0x7fff001fed98 = v2818;

    // 0x1812aa2c3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t370;
    *(uint8_t*)0x7fff001fedce = t371;
    *(uint8_t*)0x7fff001fedcd = t372;
    *(uint8_t*)0x7fff001fedcc = t373;
    *(uint8_t*)0x7fff001fedcb = t374;
    *(uint8_t*)0x7fff001fedca = t375;
    *(uint8_t*)0x7fff001fedc9 = t376;
    *(uint64_t*)0x7fff001fedc8 = v2831;

    // 0x1812aa2d7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t377;
    *(uint8_t*)0x7fff001fedb6 = t378;
    *(uint8_t*)0x7fff001fedb5 = t379;
    *(uint8_t*)0x7fff001fedb4 = t380;
    *(uint8_t*)0x7fff001fedb3 = t381;
    *(uint8_t*)0x7fff001fedb2 = t382;
    *(uint8_t*)0x7fff001fedb1 = t383;
    *(uint64_t*)0x7fff001fedb0 = v2846;

    // 0x1812aa2fd: cmp r8, rax
    *(bytes<0>*)<sym> = 0x94024210d4a5fcb6;

    // 0x1812aa34d: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v2958;

    // 0x1812aa359: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t384;
    *(uint8_t*)0x7fff001fedbe = t385;
    *(uint8_t*)0x7fff001fedbd = t386;
    *(uint8_t*)0x7fff001fedbc = t387;
    *(uint8_t*)0x7fff001fedbb = t388;
    *(uint8_t*)0x7fff001fedba = t389;
    *(uint8_t*)0x7fff001fedb9 = t390;
    *(uint64_t*)0x7fff001fedb8 = v2971;

    // 0x1812aa365: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t391;
    *(uint8_t*)0x7fff001fedae = t392;
    *(uint8_t*)0x7fff001fedad = t393;
    *(uint8_t*)0x7fff001fedac = t394;
    *(uint8_t*)0x7fff001fedab = t395;
    *(uint8_t*)0x7fff001fedaa = t396;
    *(uint8_t*)0x7fff001feda9 = t397;
    *(uint64_t*)0x7fff001feda8 = v2984;

    // 0x1812aa374: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2997;

    // 0x1812aa380: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t398;
    *(uint8_t*)0x7fff001feda6 = t399;
    *(uint8_t*)0x7fff001feda5 = t400;
    *(uint8_t*)0x7fff001feda4 = t401;
    *(uint8_t*)0x7fff001feda3 = t402;
    *(uint8_t*)0x7fff001feda2 = t403;
    *(uint8_t*)0x7fff001feda1 = t404;
    *(uint64_t*)0x7fff001feda0 = v3010;

    // 0x1812aa391: mov qword ptr [rsi + rdx], rdi
    *(uint64_t*)0x7fff001ff0c8 = v2950;

    // 0x1812aa3f7: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3130;

    // 0x1812aa44f: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3239;

    // 0x1812aa47d: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v3299;

    // 0x1812aa4b8: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x57;
    *(uint8_t*)0x7fff001fee0e = 0xdd;
    *(uint8_t*)0x7fff001fee0d = 0xa3;
    *(uint8_t*)0x7fff001fee0c = 0xfc;
    *(uint8_t*)0x7fff001fee0b = 0x30;
    *(uint8_t*)0x7fff001fee0a = 0x72;
    *(uint8_t*)0x7fff001fee09 = 0x7b;
    *(uint64_t*)0x7fff001fee08 = v2859;

    // 0x1812aa500: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x38;
    *(uint8_t*)0x7fff001fedde = 0xc4;
    *(uint8_t*)0x7fff001feddd = 0x99;
    *(uint8_t*)0x7fff001feddc = 0x10;
    *(uint8_t*)0x7fff001feddb = 0xac;
    *(uint8_t*)0x7fff001fedda = 0xda;
    *(uint8_t*)0x7fff001fedd9 = 0x49;
    *(uint64_t*)0x7fff001fedd8 = v3466;

    // 0x1812aa5b5: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3087;

    // 0x1812aa62b: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa050db719b92b2dc;

    // 0x1812aa755: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4163;

    // 0x1812aa779: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4184;

    // 0x1812aa78f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4201;

    // 0x1812aa7a1: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4216;

    // 0x1812aa803: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x8d;
    *(uint8_t*)0x7fff001fee26 = 0x1b;
    *(uint8_t*)0x7fff001fee25 = 0x8f;
    *(uint8_t*)0x7fff001fee24 = 0x72;
    *(uint8_t*)0x7fff001fee23 = 0x98;
    *(uint8_t*)0x7fff001fee22 = 0x84;
    *(uint8_t*)0x7fff001fee21 = 0xba;
    *(uint64_t*)0x7fff001fee20 = v4328;

    // 0x1812aa81e: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x11;
    *(uint8_t*)0x7fff001fedfe = 0xf3;
    *(uint8_t*)0x7fff001fedfd = 0xd7;
    *(uint8_t*)0x7fff001fedfc = 0xe0;
    *(uint8_t*)0x7fff001fedfb = 0xc1;
    *(uint8_t*)0x7fff001fedfa = 0x56;
    *(uint8_t*)0x7fff001fedf9 = 0xcc;
    *(uint64_t*)0x7fff001fedf8 = v4369;

    // 0x1812aa832: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4409;

    // 0x1812aa946: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0x11;
    *(uint8_t*)0x7fff001fee46 = 0xf3;
    *(uint8_t*)0x7fff001fee45 = 0xd7;
    *(uint8_t*)0x7fff001fee44 = 0xe0;
    *(uint8_t*)0x7fff001fee43 = 0xc1;
    *(uint8_t*)0x7fff001fee42 = 0x56;
    *(uint8_t*)0x7fff001fee41 = 0xcc;
    *(uint64_t*)0x7fff001fee40 = v4731;

    // 0x1812aa94e: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v4744;

    // 0x1812aa953: mov qword ptr [r12 + 0xb8], r9
    *(uint64_t*)0x7fff001feef8 = v4486;

    // 0x1812aa99d: mov qword ptr [r12 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v4840;

    // 0x1812aa9b7: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v4875;

    // 0x1812aa9d1: mov qword ptr [r12 + 0x120], rax
    *(uint64_t*)0x7fff001fef60 = v4910;

    // 0x1812aa9ee: mov qword ptr [r12 + 0x138], rax
    *(uint64_t*)0x7fff001fef78 = v4945;

    // 0x1812aa9f6: mov eax, edi
    *(bytes<0>*)<sym> = t405;

    // 0x1812aaa02: mov qword ptr [r12 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t406;
    *(uint8_t*)0x7fff001fefb6 = t407;
    *(uint8_t*)0x7fff001fefb5 = t408;
    *(uint8_t*)0x7fff001fefb4 = t409;
    *(uint8_t*)0x7fff001fefb3 = t410;
    *(uint8_t*)0x7fff001fefb2 = t411;
    *(uint8_t*)0x7fff001fefb1 = t412;
    *(uint64_t*)0x7fff001fefb0 = v4979;

    // 0x1812aaa1f: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v5014;

    // 0x1812aaa42: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5057;

    // 0x1812aaa65: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v5087;

    // 0x1812aaa85: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v5118;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v5209;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint128_t*)0x7fff001ff138 = 0x0;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint8_t*)0x7fff001ff130 = 0x0;
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint128_t*)0x7fff001ff128 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t413;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff127 = v5023;
    *(uint8_t*)0x7fff001ff126 = v5024;
    *(uint8_t*)0x7fff001ff125 = v5025;
    *(uint8_t*)0x7fff001ff124 = v5026;
    *(uint8_t*)0x7fff001ff123 = v5027;
    *(uint8_t*)0x7fff001ff122 = v5028;
    *(uint8_t*)0x7fff001ff121 = v5029;
    *(uint8_t*)0x7fff001ff11f = v4988;
    *(uint8_t*)0x7fff001ff11e = v4989;
    *(uint8_t*)0x7fff001ff11d = v4990;
    *(uint8_t*)0x7fff001ff11c = v4991;
    *(uint8_t*)0x7fff001ff11b = v4992;
    *(uint8_t*)0x7fff001ff11a = v4993;
    *(uint8_t*)0x7fff001ff119 = v4994;
    *(uint128_t*)0x7fff001ff118 = v5295;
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
    *(uint128_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint8_t*)0x7fff001ff0c0 = 0x0;
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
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
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t414;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff077 = v2415;
    *(uint8_t*)0x7fff001ff076 = v2416;
    *(uint8_t*)0x7fff001ff075 = v2417;
    *(uint8_t*)0x7fff001ff074 = v2418;
    *(uint8_t*)0x7fff001ff073 = v2419;
    *(uint8_t*)0x7fff001ff072 = v2420;
    *(uint8_t*)0x7fff001ff071 = v2421;
    *(uint8_t*)0x7fff001ff06f = v2401;
    *(uint8_t*)0x7fff001ff06e = v2402;
    *(uint8_t*)0x7fff001ff06d = v2403;
    *(uint8_t*)0x7fff001ff06c = v2404;
    *(uint8_t*)0x7fff001ff06b = v2405;
    *(uint8_t*)0x7fff001ff06a = v2406;
    *(uint8_t*)0x7fff001ff069 = v2407;
    *(uint128_t*)0x7fff001ff068 = v5626;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t415;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff057 = v2365;
    *(uint8_t*)0x7fff001ff056 = v2366;
    *(uint8_t*)0x7fff001ff055 = v2367;
    *(uint8_t*)0x7fff001ff054 = v2368;
    *(uint8_t*)0x7fff001ff053 = v2369;
    *(uint8_t*)0x7fff001ff052 = v2370;
    *(uint8_t*)0x7fff001ff051 = v2371;
    *(uint8_t*)0x7fff001ff050 = v2372;
    *(uint8_t*)0x7fff001ff04f = v2346;
    *(uint8_t*)0x7fff001ff04e = v2347;
    *(uint8_t*)0x7fff001ff04d = v2348;
    *(uint8_t*)0x7fff001ff04c = v2349;
    *(uint8_t*)0x7fff001ff04b = v2350;
    *(uint8_t*)0x7fff001ff04a = v2351;
    *(uint8_t*)0x7fff001ff049 = v2352;
    *(uint128_t*)0x7fff001ff048 = v5687;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t416;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v2316;
    *(uint8_t*)0x7fff001ff036 = v2317;
    *(uint8_t*)0x7fff001ff035 = v2318;
    *(uint8_t*)0x7fff001ff034 = v2319;
    *(uint8_t*)0x7fff001ff033 = v2320;
    *(uint8_t*)0x7fff001ff032 = v2321;
    *(uint8_t*)0x7fff001ff031 = v2322;
    *(uint8_t*)0x7fff001ff030 = v2323;
    *(uint8_t*)0x7fff001ff02f = v2305;
    *(uint8_t*)0x7fff001ff02e = v2306;
    *(uint8_t*)0x7fff001ff02d = v2307;
    *(uint8_t*)0x7fff001ff02c = v2308;
    *(uint8_t*)0x7fff001ff02b = v2309;
    *(uint8_t*)0x7fff001ff02a = v2310;
    *(uint8_t*)0x7fff001ff029 = v2311;
    *(uint128_t*)0x7fff001ff028 = v5748;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t417;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v2294;
    *(uint8_t*)0x7fff001ff026 = v2295;
    *(uint8_t*)0x7fff001ff025 = v2296;
    *(uint8_t*)0x7fff001ff024 = v2297;
    *(uint8_t*)0x7fff001ff023 = v2298;
    *(uint8_t*)0x7fff001ff022 = v2299;
    *(uint8_t*)0x7fff001ff021 = v2300;
    *(uint8_t*)0x7fff001ff01f = v2275;
    *(uint8_t*)0x7fff001ff01e = v2276;
    *(uint8_t*)0x7fff001ff01d = v2277;
    *(uint8_t*)0x7fff001ff01c = v2278;
    *(uint8_t*)0x7fff001ff01b = v2279;
    *(uint8_t*)0x7fff001ff01a = v2280;
    *(uint8_t*)0x7fff001ff019 = v2281;
    *(uint128_t*)0x7fff001ff018 = v5779;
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
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x7f;
    *(uint8_t*)0x7fff001feffa = 0xff;
    *(uint8_t*)0x7fff001feff9 = 0xb6;
    *(uint128_t*)0x7fff001feff8 = 0x17fffb669;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t418;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2165;
    *(uint8_t*)0x7fff001fefe6 = v2166;
    *(uint8_t*)0x7fff001fefe5 = v2167;
    *(uint8_t*)0x7fff001fefe4 = v2168;
    *(uint8_t*)0x7fff001fefe3 = v2169;
    *(uint8_t*)0x7fff001fefe2 = v2170;
    *(uint8_t*)0x7fff001fefe1 = v2171;
    *(uint8_t*)0x7fff001fefdf = v2146;
    *(uint8_t*)0x7fff001fefde = v2147;
    *(uint8_t*)0x7fff001fefdd = v2148;
    *(uint8_t*)0x7fff001fefdc = v2149;
    *(uint8_t*)0x7fff001fefdb = v2150;
    *(uint8_t*)0x7fff001fefda = v2151;
    *(uint8_t*)0x7fff001fefd9 = v2152;
    *(uint128_t*)0x7fff001fefd8 = v5900;
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x2;
    *(uint128_t*)0x7fff001fefa8 = 0x11f3d7e0c156cc2f;

    // 0x18114ab25: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fefa8 = v6045;

    // 0x18114ab36: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff148 = v6066;

    // 0x1810fc738: push rbp
    *(uint8_t*)0x7fff001fef97 = t419;
    *(uint8_t*)0x7fff001fef96 = t420;
    *(uint8_t*)0x7fff001fef95 = t421;
    *(uint8_t*)0x7fff001fef94 = t422;
    *(uint8_t*)0x7fff001fef93 = t423;
    *(uint8_t*)0x7fff001fef92 = t424;
    *(uint8_t*)0x7fff001fef91 = t425;
    *(uint64_t*)0x7fff001fef90 = v5205;

    // 0x1810fc747: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001feed7 = 0x16;
    *(uint8_t*)0x7fff001feed6 = 0xdf;
    *(uint8_t*)0x7fff001feed5 = 0x6b;
    *(uint8_t*)0x7fff001feed4 = 0x9b;
    *(uint8_t*)0x7fff001feed3 = 0x97;
    *(uint8_t*)0x7fff001feed2 = 0x2f;
    *(uint8_t*)0x7fff001feed1 = 0xa8;
    *(uint64_t*)0x7fff001feed0 = v6127;

    // 0x1810fc753: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fef80 = v6140;

    // 0x1810fc75c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t426;
    *(uint8_t*)0x7fff001feeee = t427;
    *(uint8_t*)0x7fff001feeed = t428;
    *(uint8_t*)0x7fff001feeec = t429;
    *(uint8_t*)0x7fff001feeeb = t430;
    *(uint8_t*)0x7fff001feeea = t431;
    *(uint8_t*)0x7fff001feee9 = t432;
    *(uint64_t*)0x7fff001feee8 = v6153;

    // 0x1810fc78a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x2f33a467bada747d;

    // 0x1810fc7a1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x2f33a467bada747e;

    // 0x1810fc7ab: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fef70 = v6212;

    // 0x1810fc7d7: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x7f;
    *(uint8_t*)0x7fff001feeda = 0xff;
    *(uint8_t*)0x7fff001feed9 = 0xb6;
    *(uint64_t*)0x7fff001feed8 = v6261;

    // 0x1810fc7ed: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fef1f = t433;
    *(uint8_t*)0x7fff001fef1e = t434;
    *(uint8_t*)0x7fff001fef1d = t435;
    *(uint8_t*)0x7fff001fef1c = t436;
    *(uint8_t*)0x7fff001fef1b = t437;
    *(uint8_t*)0x7fff001fef1a = t438;
    *(uint8_t*)0x7fff001fef19 = t439;
    *(uint64_t*)0x7fff001fef18 = v6294;

    // 0x1810fc7f9: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fef17 = t440;
    *(uint8_t*)0x7fff001fef16 = t441;
    *(uint8_t*)0x7fff001fef15 = t442;
    *(uint8_t*)0x7fff001fef14 = t443;
    *(uint8_t*)0x7fff001fef13 = t444;
    *(uint8_t*)0x7fff001fef12 = t445;
    *(uint8_t*)0x7fff001fef11 = t446;
    *(uint64_t*)0x7fff001fef10 = v6307;

    // 0x1810fc805: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001feeb7 = t447;
    *(uint8_t*)0x7fff001feeb6 = t448;
    *(uint8_t*)0x7fff001feeb5 = t449;
    *(uint8_t*)0x7fff001feeb4 = t450;
    *(uint8_t*)0x7fff001feeb3 = t451;
    *(uint8_t*)0x7fff001feeb2 = t452;
    *(uint8_t*)0x7fff001feeb1 = t453;
    *(uint64_t*)0x7fff001feeb0 = v6320;

    // 0x1810fc814: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v6333;

    // 0x1810fc823: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fee9f = t454;
    *(uint8_t*)0x7fff001fee9e = t455;
    *(uint8_t*)0x7fff001fee9d = t456;
    *(uint8_t*)0x7fff001fee9c = t457;
    *(uint8_t*)0x7fff001fee9b = t458;
    *(uint8_t*)0x7fff001fee9a = t459;
    *(uint8_t*)0x7fff001fee99 = t460;
    *(uint64_t*)0x7fff001fee98 = v6346;

    // 0x1810fc832: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v6359;

    // 0x1810fc849: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v6374;

    // 0x1810fc858: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint64_t*)0x7fff001fef00 = v6387;

    // 0x1810fc867: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fee87 = v5307;
    *(uint8_t*)0x7fff001fee86 = v5308;
    *(uint8_t*)0x7fff001fee85 = v5309;
    *(uint8_t*)0x7fff001fee84 = v5310;
    *(uint8_t*)0x7fff001fee83 = v5311;
    *(uint8_t*)0x7fff001fee82 = v5312;
    *(uint8_t*)0x7fff001fee81 = v5313;
    *(uint64_t*)0x7fff001fee80 = v6400;

    // 0x1810fc876: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v6413;

    // 0x1810fc885: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v6426;

    // 0x1810fc89a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fef57 = t461;
    *(uint8_t*)0x7fff001fef56 = t462;
    *(uint8_t*)0x7fff001fef55 = t463;
    *(uint8_t*)0x7fff001fef54 = t464;
    *(uint8_t*)0x7fff001fef53 = t465;
    *(uint8_t*)0x7fff001fef52 = t466;
    *(uint8_t*)0x7fff001fef51 = t467;
    *(uint64_t*)0x7fff001fef50 = v6441;

    // 0x1810fc8b5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1b4456c994d99cd2;

    // 0x1810fc902: mov dword ptr [r8 + rsi], edi
    *(uint32_t*)0x7fff001fee78 = 0x32a1413e;

    // 0x1810fc910: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xef;
    *(uint64_t*)0x7fff001feeb8 = v6022;

    // 0x1810fc91a: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xb66bb63b8ea84982;

    // 0x1810fc948: mov qword ptr [rdi + r15], rbx
    *(uint8_t*)0x7fff001fee7f = t447;
    *(uint8_t*)0x7fff001fee7e = t448;
    *(uint8_t*)0x7fff001fee7d = t449;
    *(uint8_t*)0x7fff001fee7c = t450;
    *(uint8_t*)0x7fff001fee7b = t451;
    *(uint8_t*)0x7fff001fee7a = t452;
    *(uint8_t*)0x7fff001fee79 = t453;
    *(uint64_t*)0x7fff001fee78 = v6320;

    // 0x1810fc96d: mov qword ptr [rdi + r15], r10
    *(uint64_t*)0x7fff001fee78 = v6333;

    // 0x1810fc992: mov qword ptr [rdi + r15], r14
    *(uint64_t*)0x7fff001fee78 = v6387;

    // 0x1810fc9b7: mov qword ptr [rdi + r15], rdx
    *(uint64_t*)0x7fff001fee78 = v6372;

    // 0x1810fca4f: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fef78 = v6889;

    // 0x1810fca9a: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x7f;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x1f;
    *(uint8_t*)0x7fff001fee89 = 0xf0;
    *(uint64_t*)0x7fff001fee88 = v6166;

    // 0x1810fcaa7: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001feee7 = 0xd0;
    *(uint8_t*)0x7fff001feee6 = 0x43;
    *(uint8_t*)0x7fff001feee5 = 0x5a;
    *(uint8_t*)0x7fff001feee4 = 0xc4;
    *(uint8_t*)0x7fff001feee3 = 0xf9;
    *(uint8_t*)0x7fff001feee2 = 0xad;
    *(uint8_t*)0x7fff001feee1 = 0x6f;
    *(uint64_t*)0x7fff001feee0 = v6993;

    // 0x1810fcab8: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fef4f = 0x53;
    *(uint8_t*)0x7fff001fef4e = 0xb8;
    *(uint8_t*)0x7fff001fef4d = 0x76;
    *(uint8_t*)0x7fff001fef4c = 0x7b;
    *(uint8_t*)0x7fff001fef4b = 0x38;
    *(uint8_t*)0x7fff001fef4a = 0x65;
    *(uint8_t*)0x7fff001fef49 = 0xd8;
    *(uint64_t*)0x7fff001fef48 = v6473;

    // 0x1810fcb00: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fef60 = v7109;

    // 0x1810fcb08: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fef58 = v7128;

    // 0x1810fcb20: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fef68 = v7159;

    // 0x1810fcb49: cmp rcx, rax
    *(bytes<0>*)<sym> = t468;

    // 0x1810fcb4c: adc r13d, 0
    *(bytes<0>*)<sym> = t469;

    // 0x1810fcb57: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001feec7 = t470;
    *(uint8_t*)0x7fff001feec6 = t471;
    *(uint8_t*)0x7fff001feec5 = t472;
    *(uint8_t*)0x7fff001feec4 = t473;
    *(uint8_t*)0x7fff001feec3 = t474;
    *(uint8_t*)0x7fff001feec2 = t475;
    *(uint8_t*)0x7fff001feec1 = t476;
    *(uint64_t*)0x7fff001feec0 = v7229;

    // 0x1810fcc4f: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fef28 = v7507;

    // 0x1810fcc56: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fee97 = t477;
    *(uint8_t*)0x7fff001fee96 = t478;
    *(uint8_t*)0x7fff001fee95 = t479;
    *(uint8_t*)0x7fff001fee94 = t480;
    *(uint8_t*)0x7fff001fee93 = t481;
    *(uint8_t*)0x7fff001fee92 = t482;
    *(uint8_t*)0x7fff001fee91 = t483;
    *(uint64_t*)0x7fff001fee90 = v7526;

    // 0x1810fcc81: mov qword ptr [rsi + rcx], rax
    *(uint64_t*)0x7fff001fee78 = v7568;

    // 0x1810fcc89: mov qword ptr [r12 + rcx], rsi
    *(uint64_t*)0x7fff001fee78 = v7585;

    // 0x1810fcc8d: mov qword ptr [r15 + rcx], r8
    *(uint64_t*)0x7fff001fee78 = v7491;

    // 0x1810fcc98: mov qword ptr [r14 + rcx], rax
    *(uint64_t*)0x7fff001fee78 = v7609;

    // 0x1810fcccb: mov qword ptr [r11 + r14], rcx
    *(uint64_t*)0x7fff001fee78 = v7666;

    // 0x1810fcce5: cmp r9, rax
    *(bytes<0>*)<sym> = t484;

    // 0x1810fcd21: mov qword ptr [rsi + r14], rcx
    *(uint64_t*)0x7fff001fee78 = v7760;

    // 0x1810fcd25: and r10d, edx
    *(bytes<0>*)<sym> = t485;

    // 0x1810fcd2b: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fef7f = t486;
    *(uint8_t*)0x7fff001fef7e = t487;
    *(uint8_t*)0x7fff001fef7d = t488;
    *(uint8_t*)0x7fff001fef7c = t489;
    *(uint8_t*)0x7fff001fef7b = t490;
    *(uint8_t*)0x7fff001fef7a = t491;
    *(uint8_t*)0x7fff001fef79 = t492;
    *(uint64_t*)0x7fff001fef78 = v7776;

    // 0x1810fcd9a: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fef38 = v7907;

    // 0x1810fcde0: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fef30 = v7989;

    // 0x1810fcdfe: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fef40 = v8029;

    // 0x1810fce13: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v8059;

    // 0x1810fce3e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v8111;

    // 0x1810fcf51: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8437;

    // 0x1810fcfa1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4baf5f64053802a9;

    // 0x1810fcfd6: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fef88 = v8591;

    // 0x1810fd101: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8949;

    // 0x1810fd148: mov qword ptr [rcx + r13], r15
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v9026;

    // 0x1810fd158: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fef2f = t493;
    *(uint8_t*)0x7fff001fef2e = t494;
    *(uint8_t*)0x7fff001fef2d = t495;
    *(uint8_t*)0x7fff001fef2c = t496;
    *(uint8_t*)0x7fff001fef2b = t497;
    *(uint8_t*)0x7fff001fef2a = t498;
    *(uint8_t*)0x7fff001fef29 = t499;
    *(uint64_t*)0x7fff001fef28 = v9057;

    // 0x1810fd185: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v9039;

    // 0x1810fd1d6: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v9218;

    // 0x1810fd200: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001fef3f = t500;
    *(uint8_t*)0x7fff001fef3e = t501;
    *(uint8_t*)0x7fff001fef3d = t502;
    *(uint8_t*)0x7fff001fef3c = t503;
    *(uint8_t*)0x7fff001fef3b = t504;
    *(uint8_t*)0x7fff001fef3a = t505;
    *(uint8_t*)0x7fff001fef39 = t506;
    *(uint64_t*)0x7fff001fef38 = v9274;

    // 0x1810fd20b: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fef87 = t507;
    *(uint8_t*)0x7fff001fef86 = t508;
    *(uint8_t*)0x7fff001fef85 = t509;
    *(uint8_t*)0x7fff001fef84 = t510;
    *(uint8_t*)0x7fff001fef83 = t511;
    *(uint8_t*)0x7fff001fef82 = t512;
    *(uint8_t*)0x7fff001fef81 = t513;
    *(uint64_t*)0x7fff001fef80 = v9296;

    // 0x1810fd23d: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fef27 = 0xe3;
    *(uint8_t*)0x7fff001fef26 = 0x77;
    *(uint8_t*)0x7fff001fef25 = 0x2e;
    *(uint8_t*)0x7fff001fef24 = 0xc3;
    *(uint8_t*)0x7fff001fef23 = 0x12;
    *(uint8_t*)0x7fff001fef22 = 0xa0;
    *(uint8_t*)0x7fff001fef21 = 0xbf;
    *(uint64_t*)0x7fff001fef20 = v9369;

    // 0x1810fd263: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v9418;

    // 0x1810fd2d1: and r12d, 0x1d27c
    *(bytes<0>*)<sym> = t514;

    // 0x1810fd2da: cmp rcx, rsi
    *(bytes<0>*)<sym> = t515;

    // 0x1810fd2e0: or eax, r12d
    *(bytes<0>*)<sym> = t516;

    // 0x1810fd2e3: cmp rsi, r10
    *(bytes<0>*)<sym> = t517;

    // 0x1810fd2f8: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fef57 = t518;
    *(uint8_t*)0x7fff001fef56 = t519;
    *(uint8_t*)0x7fff001fef55 = t520;
    *(uint8_t*)0x7fff001fef54 = t521;
    *(uint8_t*)0x7fff001fef53 = t522;
    *(uint8_t*)0x7fff001fef52 = t523;
    *(uint8_t*)0x7fff001fef51 = t524;
    *(uint64_t*)0x7fff001fef50 = v9603;

    // 0x1810fd303: mov qword ptr [r14], rsi
    *(uint8_t*)0x7fff001fefaf = t518;
    *(uint8_t*)0x7fff001fefae = t519;
    *(uint8_t*)0x7fff001fefad = t520;
    *(uint8_t*)0x7fff001fefac = t521;
    *(uint8_t*)0x7fff001fefab = t522;
    *(uint8_t*)0x7fff001fefaa = t523;
    *(uint8_t*)0x7fff001fefa9 = t524;
    *(uint64_t*)0x7fff001fefa8 = v9603;

    // 0x1810fd30a: mov qword ptr [r14 + 8], rsi
    *(uint8_t*)0x7fff001fefb7 = t525;
    *(uint8_t*)0x7fff001fefb6 = t526;
    *(uint8_t*)0x7fff001fefb5 = t527;
    *(uint8_t*)0x7fff001fefb4 = t528;
    *(uint8_t*)0x7fff001fefb3 = t529;
    *(uint8_t*)0x7fff001fefb2 = t530;
    *(uint8_t*)0x7fff001fefb1 = t531;
    *(uint64_t*)0x7fff001fefb0 = v9629;

    // 0x1810fd30e: adc ebx, 0
    *(bytes<0>*)<sym> = t532;

    // 0x1810fd311: mov qword ptr [r14 + 0x38], r8
    *(uint8_t*)0x7fff001fefe7 = t533;
    *(uint8_t*)0x7fff001fefe6 = t534;
    *(uint8_t*)0x7fff001fefe5 = t535;
    *(uint8_t*)0x7fff001fefe4 = t536;
    *(uint8_t*)0x7fff001fefe3 = t537;
    *(uint8_t*)0x7fff001fefe2 = t538;
    *(uint8_t*)0x7fff001fefe1 = t539;
    *(uint64_t*)0x7fff001fefe0 = v9483;

    // 0x1810fd315: sub ebx, eax
    *(bytes<0>*)<sym> = t540;

    // 0x1810fd317: add ebx, 0xe93e
    *(bytes<0>*)<sym> = t541;

    // 0x1810fd35c: mov qword ptr [r14 + 0x78], r9
    *(uint8_t*)0x7fff001ff027 = t542;
    *(uint8_t*)0x7fff001ff026 = t543;
    *(uint8_t*)0x7fff001ff025 = t544;
    *(uint8_t*)0x7fff001ff024 = t545;
    *(uint8_t*)0x7fff001ff023 = t546;
    *(uint8_t*)0x7fff001ff022 = t547;
    *(uint8_t*)0x7fff001ff021 = t548;
    *(uint64_t*)0x7fff001ff020 = v9792;

    // 0x1810fd3e8: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9513;

    // 0x1810fd420: mov qword ptr [r14 + 0x80], rax
    *(uint8_t*)0x7fff001ff02f = t549;
    *(uint8_t*)0x7fff001ff02e = t550;
    *(uint8_t*)0x7fff001ff02d = t551;
    *(uint8_t*)0x7fff001ff02c = t552;
    *(uint8_t*)0x7fff001ff02b = t553;
    *(uint8_t*)0x7fff001ff02a = t554;
    *(uint8_t*)0x7fff001ff029 = t555;
    *(uint64_t*)0x7fff001ff028 = v10043;

    // 0x1810fd45e: mov qword ptr [r10 + 0xa0], rax
    *(uint8_t*)0x7fff001ff04f = t556;
    *(uint8_t*)0x7fff001ff04e = t557;
    *(uint8_t*)0x7fff001ff04d = t558;
    *(uint8_t*)0x7fff001ff04c = t559;
    *(uint8_t*)0x7fff001ff04b = t560;
    *(uint8_t*)0x7fff001ff04a = t561;
    *(uint8_t*)0x7fff001ff049 = t562;
    *(uint64_t*)0x7fff001ff048 = v10116;

    // 0x1810fd4bc: mov edx, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t563;

    // 0x1810fd4f7: mov qword ptr [r10 + 0xb8], rsi
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint64_t*)0x7fff001ff060 = v10276;

    // 0x1810fd532: mov qword ptr [r10 + 0xc8], rdx
    *(uint8_t*)0x7fff001ff077 = t564;
    *(uint8_t*)0x7fff001ff076 = t565;
    *(uint8_t*)0x7fff001ff075 = t566;
    *(uint8_t*)0x7fff001ff074 = t567;
    *(uint8_t*)0x7fff001ff073 = t568;
    *(uint8_t*)0x7fff001ff072 = t569;
    *(uint8_t*)0x7fff001ff071 = t570;
    *(uint64_t*)0x7fff001ff070 = v10325;

    // 0x1810fd54e: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint64_t*)0x7fff001ff098 = v10360;

    // 0x1810fd56a: mov qword ptr [r10 + 0x120], rsi
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint64_t*)0x7fff001ff0c8 = v10395;

    // 0x1810fd5ec: mov qword ptr [r10 + 0x138], rcx
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint64_t*)0x7fff001ff0e0 = v10583;

    // 0x1810fd645: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fef87 = t571;
    *(uint8_t*)0x7fff001fef86 = t572;
    *(uint8_t*)0x7fff001fef85 = t573;
    *(uint8_t*)0x7fff001fef84 = t574;
    *(uint8_t*)0x7fff001fef83 = t575;
    *(uint8_t*)0x7fff001fef82 = t576;
    *(uint8_t*)0x7fff001fef81 = t577;
    *(uint64_t*)0x7fff001fef80 = v10653;

    // 0x1810fd6f8: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001ff11f = t578;
    *(uint8_t*)0x7fff001ff11e = t579;
    *(uint8_t*)0x7fff001ff11d = t580;
    *(uint8_t*)0x7fff001ff11c = t581;
    *(uint8_t*)0x7fff001ff11b = t582;
    *(uint8_t*)0x7fff001ff11a = t583;
    *(uint8_t*)0x7fff001ff119 = t584;
    *(uint64_t*)0x7fff001ff118 = v10828;

    // 0x1810fd7a2: mov qword ptr [r8 + 0x178], rdx
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint64_t*)0x7fff001ff120 = v11047;

    // 0x1810fd7db: mov qword ptr [r8 + 0x198], rcx
    *(uint8_t*)0x7fff001ff147 = t585;
    *(uint8_t*)0x7fff001ff146 = t586;
    *(uint8_t*)0x7fff001ff145 = t587;
    *(uint8_t*)0x7fff001ff144 = t588;
    *(uint8_t*)0x7fff001ff143 = t589;
    *(uint8_t*)0x7fff001ff142 = t590;
    *(uint8_t*)0x7fff001ff141 = t591;
    *(uint64_t*)0x7fff001ff140 = v11102;

    // 0x1810fd807: mov qword ptr [r8 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff14f = 0x16;
    *(uint8_t*)0x7fff001ff14e = 0x9e;
    *(uint8_t*)0x7fff001ff14d = 0xed;
    *(uint8_t*)0x7fff001ff14c = 0x76;
    *(uint8_t*)0x7fff001ff14b = 0x4a;
    *(uint8_t*)0x7fff001ff14a = 0x2c;
    *(uint8_t*)0x7fff001ff149 = 0x89;
    *(uint64_t*)0x7fff001ff148 = v11147;

    // 0x1803d6370: call 0x180390039
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x1;
    *(uint8_t*)0x7fff001fefa3 = 0x80;
    *(uint8_t*)0x7fff001fefa2 = 0x3d;
    *(uint8_t*)0x7fff001fefa1 = 0x63;
    *(uint64_t*)0x7fff001fefa0 = 0x1803d6375;
```
