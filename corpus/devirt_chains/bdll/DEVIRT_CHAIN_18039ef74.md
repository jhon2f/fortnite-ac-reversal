# Devirtualized pseudocode — chain bdll_18039ef74

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039ef74` |
| seed | `0xc17edb39d6b3cb27` |
| insns_emulated | `10000` |
| expected_insns | `1515` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x41ce` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1418 |
| raw mem_writes | 18359 |
| stmts after lifting | 19777 |
| constant-only writes before fold | 18411 |
| constant-only writes after fold  | 18411 |
| byte-stores coalesced | 149 |
| stmts killed by DCE | 17804 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.54 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x41d0
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2792)
    t2 = (v2795 - v2848)
    t3 = (v2860 + v2850)
    t4 = (v2875 + v2867)
    t5 = (v2923 + v2850)
    t6 = (v2948 ^ v2946)
    t7 = (v2950 * v2946)
    t8 = (v2961 >> 0x3c)
    t9 = (v2970 >> 0x20)
   t10 = (v2972 >> (zext<64>(extract<7:0>(v2963)) & 0x3f))
   t11 = (v2986 + v2938)
   t12 = (v2979 ^ v2957)
   t13 = (v2996 * v2946)
   t14 = (v3009 ^ v3007)
   t15 = (v3011 * v3007)
   t16 = (v3022 >> 0x3c)
   t17 = (v3031 >> 0x20)
   t18 = (v3033 >> (zext<64>(extract<7:0>(v3024)) & 0x3f))
   t19 = (v3040 ^ v3018)
   t20 = (v3047 * v3007)
   t21 = (v3003 ^ v3054)
   t22 = (v3067 ^ v3065)
   t23 = (v3069 * v3065)
   t24 = (v3080 >> 0x3c)
   t25 = (v3089 >> 0x20)
   t26 = (v3091 >> (zext<64>(extract<7:0>(v3082)) & 0x3f))
   t27 = (v3105 ^ v3058)
   t28 = (v3098 ^ v3076)
   t29 = (v3114 * v3065)
   t30 = (v3125 ^ v3054)
   t31 = (v3136 ^ v3129)
   t32 = (v3138 | v3107)
   t33 = (v2793 ^ v3152)
   t34 = (v3154 * v3152)
   t35 = (v3165 >> 0x3c)
   t36 = (v3174 >> 0x20)
   t37 = (v3176 >> (zext<64>(extract<7:0>(v3167)) & 0x3f))
   t38 = (v3183 ^ v3161)
   t39 = (v3190 * v3152)
   t40 = (v3227 ^ v3054)
   t41 = (v3255 ^ v3248)
   t42 = (v3257 | v3145)
   t43 = concat(0x0, ((v3276 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v3311)
   t45 = zext<?>(v3320)
   t46 = zext<?>(v3329)
   t47 = (v3347 * v3345)
   t48 = (v3349 + v2057)
   t49 = (v4785 - v4783)
   t50 = (v4795 + v4787)
   t51 = (v4807 + v4862)
   t52 = -(v4883)
   t53 = concat(extract<63:8>(v4866), 0x1)
   t54 = (v4995 - v4987)
   t55 = (v5005 + v4997)
   t56 = (v5021 + v5015)
   t57 = (v5083 * v5085)
   t58 = (v5459 + v5442)
   t59 = (v5474 - v5466)
   t60 = (v5606 + v5466)
   t61 = (v5673 + v5476)
   t62 = (v5841 + v5476)
   t63 = (v6789 - v6259)
   t64 = (v6791 + v6780)
   t65 = (v6807 + v6799)
   t66 = (v6857 + v6849)
   t67 = (v6871 + v5419)
   t68 = (v6875 + 0xffffffffffffff10)
   t69 = (v6885 - v6877)
   t70 = (v6839 + v6887)
   t71 = (v6962 - v6877)
   t72 = (v6964 + v6955)
   t73 = (v6972 - v6905)
   t74 = (v6988 + v6980)
   t75 = (v6905 + v6877)
   t76 = (v7039 ^ v7035)
   t77 = (v7041 * v7035)
   t78 = (v7052 >> 0x3c)
   t79 = (v7061 >> 0x20)
   t80 = (v7063 >> (zext<64>(extract<7:0>(v7054)) & 0x3f))
   t81 = (v7070 ^ v7048)
   t82 = (v7091 * v7035)
   t83 = (v7104 ^ v7102)
   t84 = (v7108 * v7102)
   t85 = (v7119 >> 0x3c)
   t86 = (v7128 >> 0x20)
   t87 = (v7130 >> (zext<64>(extract<7:0>(v7121)) & 0x3f))
   t88 = (v7137 ^ v7115)
   t89 = (v7144 * v7102)
   t90 = (v7151 ^ v7098)
   t91 = (v7037 ^ v7162)
   t92 = (v7164 * v7162)
   t93 = (v7175 >> 0x3c)
   t94 = (v7184 >> 0x20)
   t95 = (v7186 >> (zext<64>(extract<7:0>(v7177)) & 0x3f))
   t96 = (v7200 + v7155)
   t97 = (v7193 ^ v7171)
   t98 = (v7210 * v7162)
   t99 = (v7217 ^ v7098)
  t100 = (v7230 ^ v7228)
  t101 = (v7232 * v7228)
  t102 = (v7243 >> 0x3c)
  t103 = (v7252 >> 0x20)
  t104 = (v7254 >> (zext<64>(extract<7:0>(v7245)) & 0x3f))
  t105 = (v7268 ^ v7221)
  t106 = (v7261 ^ v7239)
  t107 = (v7277 * v7228)
  t108 = (v7284 ^ v7098)
  t109 = (v7295 ^ v7288)
  t110 = (v7297 | v7270)
  t111 = concat(0x0, ((v7355 == 1) ? 0x1 : 0x0))
  t112 = (v7361 ^ v7359)
  t113 = (v7363 * v7359)
  t114 = (v7374 >> 0x3c)
  t115 = (v7383 >> 0x20)
  t116 = (v7385 >> (zext<64>(extract<7:0>(v7376)) & 0x3f))
  t117 = (v7392 ^ v7370)
  t118 = (v7399 * v7359)
  t119 = (v7406 ^ v7098)
  t120 = concat(0x0, ((v7432 == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v7436)
  t122 = (v7437 * v7202)
  t123 = (v7452 ^ v7448)
  t124 = (v7454 * v7448)
  t125 = (v7465 >> 0x3c)
  t126 = (v7474 >> 0x20)
  t127 = (v7476 >> (zext<64>(extract<7:0>(v7467)) & 0x3f))
  t128 = (v7492 ^ v7490)
  t129 = (v7494 * v7490)
  t130 = (v7505 >> 0x3c)
  t131 = (v7514 >> 0x20)
  t132 = (v7516 >> (zext<64>(extract<7:0>(v7507)) & 0x3f))
  t133 = (v7483 ^ v7461)
  t134 = (v7530 * v7448)
  t135 = (v7523 ^ v7501)
  t136 = (v7541 * v7490)
  t137 = (v7583 - v7444)
  t138 = (v7585 + 0x5d6e4)
  t139 = (v7548 ^ v7537)
  t140 = (v7612 ^ v7605)
  t141 = concat(0x0, ((v7626 == 1) ? 0x1 : 0x0))
  t142 = (v7639 ^ v7637)
  t143 = (v7641 * v7637)
  t144 = (v7652 >> 0x3c)
  t145 = (v7661 >> 0x20)
  t146 = (v7663 >> (zext<64>(extract<7:0>(v7654)) & 0x3f))
  t147 = (v7670 ^ v7648)
  t148 = (v7677 * v7637)
  t149 = (v7684 ^ v7537)
  t150 = (v7695 ^ v7688)
  t151 = concat(0x0, ((v7709 == 1) ? 0x1 : 0x0))
  t152 = (v7450 ^ v7724)
  t153 = (v7726 * v7724)
  t154 = (v7737 >> 0x3c)
  t155 = (v7746 >> 0x20)
  t156 = (v7748 >> (zext<64>(extract<7:0>(v7739)) & 0x3f))
  t157 = (v7704 | v7621)
  t158 = (v7755 ^ v7733)
  t159 = (v7769 * v7724)
  t160 = (v7776 ^ v7537)
  t161 = (v7787 ^ v7780)
  t162 = (v7789 | v7762)
  t163 = concat(0x0, ((v7805 == 0) ? 0x1 : 0x0))
  t164 = zext<?>(v7811)
  t165 = zext<?>(v7819)
  t166 = zext<?>(v7869)
  t167 = (v7908 + v7444)
  t168 = (v7910 + v7601)
  t169 = (v7901 - v7931)
  t170 = (v7951 ^ v7947)
  t171 = (v7953 * v7947)
  t172 = (v7964 >> 0x3c)
  t173 = (v7973 >> 0x20)
  t174 = (v7975 >> (zext<64>(extract<7:0>(v7966)) & 0x3f))
  t175 = (v7989 + v7939)
  t176 = (v7982 ^ v7960)
  t177 = (v7999 * v7947)
  t178 = (v8012 ^ v8010)
  t179 = (v8016 * v8010)
  t180 = (v8027 >> 0x3c)
  t181 = (v8036 >> 0x20)
  t182 = (v8038 >> (zext<64>(extract<7:0>(v8029)) & 0x3f))
  t183 = (v8045 ^ v8023)
  t184 = (v8052 * v8010)
  t185 = (v7991 * v7877)
  t186 = (v7931 + v8063)
  t187 = (v8099 - v8091)
  t188 = (v8059 ^ v8006)
  t189 = concat(0x0, ((v8159 == 0) ? 0x1 : 0x0))
  t190 = concat(extract<63:8>(v7877), ((v8159 == 1) ? 0x1 : 0x0))
  t191 = (v8182 ^ v8180)
  t192 = (v8186 * v8180)
  t193 = (v8197 >> 0x3c)
  t194 = (v8206 >> 0x20)
  t195 = (v8208 >> (zext<64>(extract<7:0>(v8199)) & 0x3f))
  t196 = (v8215 ^ v8193)
  t197 = (v8222 * v8180)
  t198 = (v8229 ^ v8006)
  t199 = concat(0x0, ((v8262 == 0) ? 0x1 : 0x0))
  t200 = concat(0x0, ((v8262 == 1) ? 0x1 : 0x0))
  t201 = (v8294 ^ v8292)
  t202 = (v8298 * v8292)
  t203 = (v8309 >> 0x3c)
  t204 = (v8318 >> 0x20)
  t205 = (v8320 >> (zext<64>(extract<7:0>(v8311)) & 0x3f))
  t206 = (v8327 ^ v8305)
  t207 = (v8334 * v8292)
  t208 = zext<?>(v8345)
  t209 = concat(extract<63:8>(v8346), (((v8159 == 1) ? 0x1 : 0x0) & ((v8262 == 1) ? 0x1 : 0x0)))
  t210 = concat(extract<63:8>(v8346), ((((v8159 == 1) ? 0x1 : 0x0) & ((v8262 == 1) ? 0x1 : 0x0)) & 0x1))
  t211 = (v8341 ^ v8006)
  t212 = concat(0x0, ((v8391 == 0) ? 0x1 : 0x0))
  t213 = concat(0x0, ((v8391 == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v8408)
  t215 = (v8420 ^ v8418)
  t216 = (v8422 * v8418)
  t217 = (v8433 >> 0x3c)
  t218 = (v8442 >> 0x20)
  t219 = (v8444 >> (zext<64>(extract<7:0>(v8435)) & 0x3f))
  t220 = (v8451 ^ v8429)
  t221 = (v8472 * v8418)
  t222 = (v8479 ^ v8006)
  t223 = (v8501 - v8091)
  t224 = (v8514 - v8522)
  t225 = (v8532 + v8524)
  t226 = zext<?>(v8543)
  t227 = zext<?>(v8546)
  t228 = (v8596 * v8554)
  t229 = (v8522 + v8598)
  t230 = (v8091 + v8615)
  t231 = (v8630 - v8628)
  t232 = concat(0x0, ((v7794 == 1) ? 0x1 : 0x0))
  t233 = concat(0x0, (((v7794 == 1) ? 0x1 : 0x0) & v7721))
  t234 = zext<?>(v8922)
  t235 = zext<?>(v8925)
  t236 = zext<?>(v9012)
  t237 = concat(extract<63:8>(v8967), 0x0)
  t238 = concat(extract<63:8>(v8967), 0x90)
  t239 = zext<?>(v9031)
  t240 = zext<?>(v9041)
  t241 = zext<?>(v9049)
  t242 = (v9153 - v8091)
  t243 = (v9155 - v8122)
  t244 = (v9163 - v8598)
  t245 = (v9171 - v8809)
  t246 = (v9187 + v9179)
  t247 = (v7601 + v7912)
  t248 = (v9197 + v8063)
  t249 = (v9205 + v8615)
  t250 = (v9213 + v8809)
  t251 = (v9229 + v9221)
  t252 = (v9284 - v9277)
  t253 = (v9294 + v9286)
  t254 = (v9325 | v9323)
  t255 = (v9334 | v9029)
  t256 = (v9363 | v9316)
  t257 = (v9296 * v9370)
  t258 = (v9306 + v9377)
  t259 = (v9419 * v9057)
  t260 = -(v9450)
  t261 = (v9466 - v9450)
  t262 = (v9468 + v9476)
  t263 = (v9478 - v9462)
  t264 = (v9486 * v7870)
  t265 = (v9494 + v9462)
  t266 = (v9450 + v9498)
  t267 = (v9516 | v9029)
  t268 = (v9518 | v9316)
  t269 = -(v9498)
  t270 = (v9532 * v9525)
  t271 = (v9540 + v9514)
  t272 = (v9586 * v9588)
  t273 = (v9588 + v9594)
  t274 = (v9590 + v9594)
  t275 = (v9579 * v9596)
  t276 = (v9604 - v9612)
  t277 = (v9616 * v9029)
  t278 = (v9596 - v9612)
  t279 = (v9630 - v9624)
  t280 = (v9612 + v9646)
  t281 = (v9648 + v9624)
  t282 = (v9656 + v9664)
  t283 = (v9687 | v8161)
  t284 = (v9696 | v9689)
  t285 = (v9698 | v9316)
  t286 = (v9714 * v9712)
  t287 = (v9720 + v9716)
  t288 = (v9722 * v9476)
  t289 = (v9370 * v5947)
  t290 = (v9745 + v9646)
  t291 = (v9781 * v9783)
  t292 = (v9789 * v9785)
  t293 = (v9795 * v9785)
  t294 = (v9791 + v9783)
  t295 = (v9809 * v9783)
  t296 = (v9815 * v9783)
  t297 = (v9811 + v9797)
  t298 = (v9817 + v9797)
  t299 = (v9801 + v9837)
  t300 = (v9829 - v9837)
  t301 = zext<?>(v9897)
  t302 = concat(extract<63:8>(v9898), (((v7626 == 1) ? 0x1 : 0x0) & ((v7794 == 1) ? 0x1 : 0x0)))
  t303 = zext<?>(v9908)
  t304 = zext<?>(v9913)
  t305 = zext<?>(v9921)
  t306 = concat(extract<63:8>(v9922), (((v8391 == 1) ? 0x1 : 0x0) & ((v8159 == 1) ? 0x1 : 0x0)))
  t307 = concat(extract<63:8>(v9922), ((((v8391 == 1) ? 0x1 : 0x0) & ((v8159 == 1) ? 0x1 : 0x0)) & 0x1))
  t308 = zext<?>(v9968)
  t309 = zext<?>(v9973)
  t310 = (v9988 | v9914)
  t311 = (v9995 | v9974)
  t312 = (v9889 * v10032)
  t313 = (v10032 * v9877)
  t314 = extract<127:64>((zext<?>(v10032) * 0x5a9f2bfe9765132c))
  t315 = (v10044 + v10039)
  t316 = (v10043 + v9873)
  t317 = (v10048 + zext<?>(v10058))
  t318 = (v10152 + v8483)
  t319 = (v10160 * v9628)
  t320 = (v10142 - v10168)
  t321 = (v10182 + v10180)
  t322 = (v10184 + v9146)
  t323 = (v10200 + v10168)
  t324 = (v10216 + v10208)
  t325 = (v10255 + v7912)
  t326 = (v10300 * v7870)
  t327 = (v10296 - v10308)
  t328 = (v10320 + v10312)
  t329 = (v10312 - v10330)
  t330 = (v10334 + v10342)
  t331 = (v10344 * v9628)
  t332 = (v10334 - v10346)
  t333 = (v10358 + v10350)
  t334 = (v10350 - v10368)
  t335 = (v10372 + v10342)
  t336 = (v10392 + v10308)
  t337 = (v10400 + v10330)
  t338 = (v10408 + v10346)
  t339 = (v10416 + v10368)
  t340 = (v10432 + v9256)
  t341 = (v10448 + v10440)
  t342 = zext<?>(v10542)
  t343 = extract<63:56>(v2059)
  t344 = extract<55:48>(v2059)
  t345 = extract<47:40>(v2059)
  t346 = extract<39:32>(v2059)
  t347 = extract<31:24>(v2059)
  t348 = extract<23:16>(v2059)
  t349 = extract<15:8>(v2059)
  t350 = extract<63:56>(v2050)
  t351 = extract<55:48>(v2050)
  t352 = extract<47:40>(v2050)
  t353 = extract<39:32>(v2050)
  t354 = extract<31:24>(v2050)
  t355 = extract<23:16>(v2050)
  t356 = extract<15:8>(v2050)
  t357 = extract<63:56>(v2056)
  t358 = extract<55:48>(v2056)
  t359 = extract<47:40>(v2056)
  t360 = extract<39:32>(v2056)
  t361 = extract<31:24>(v2056)
  t362 = extract<23:16>(v2056)
  t363 = extract<15:8>(v2056)
  t364 = extract<63:56>(v2048)
  t365 = extract<55:48>(v2048)
  t366 = extract<47:40>(v2048)
  t367 = extract<39:32>(v2048)
  t368 = extract<31:24>(v2048)
  t369 = extract<23:16>(v2048)
  t370 = extract<15:8>(v2048)
  t371 = extract<63:56>(v2049)
  t372 = extract<55:48>(v2049)
  t373 = extract<47:40>(v2049)
  t374 = extract<39:32>(v2049)
  t375 = extract<31:24>(v2049)
  t376 = extract<23:16>(v2049)
  t377 = extract<15:8>(v2049)
  t378 = extract<63:56>(v2055)
  t379 = extract<55:48>(v2055)
  t380 = extract<47:40>(v2055)
  t381 = extract<39:32>(v2055)
  t382 = extract<31:24>(v2055)
  t383 = extract<23:16>(v2055)
  t384 = extract<15:8>(v2055)
  t385 = extract<63:56>(v2054)
  t386 = extract<55:48>(v2054)
  t387 = extract<47:40>(v2054)
  t388 = extract<39:32>(v2054)
  t389 = extract<31:24>(v2054)
  t390 = extract<23:16>(v2054)
  t391 = extract<15:8>(v2054)
  t392 = extract<63:56>(v2051)
  t393 = extract<55:48>(v2051)
  t394 = extract<47:40>(v2051)
  t395 = extract<39:32>(v2051)
  t396 = extract<31:24>(v2051)
  t397 = extract<23:16>(v2051)
  t398 = extract<15:8>(v2051)
  t399 = extract<63:56>(v2247)
  t400 = extract<55:48>(v2247)
  t401 = extract<47:40>(v2247)
  t402 = extract<39:32>(v2247)
  t403 = extract<31:24>(v2247)
  t404 = extract<23:16>(v2247)
  t405 = extract<15:8>(v2247)
  t406 = extract<63:56>(v2058)
  t407 = extract<55:48>(v2058)
  t408 = extract<47:40>(v2058)
  t409 = extract<39:32>(v2058)
  t410 = extract<31:24>(v2058)
  t411 = extract<23:16>(v2058)
  t412 = extract<15:8>(v2058)
  t413 = extract<63:56>(v2053)
  t414 = extract<55:48>(v2053)
  t415 = extract<47:40>(v2053)
  t416 = extract<39:32>(v2053)
  t417 = extract<31:24>(v2053)
  t418 = extract<23:16>(v2053)
  t419 = extract<15:8>(v2053)
  t420 = extract<63:56>(v2057)
  t421 = extract<55:48>(v2057)
  t422 = extract<47:40>(v2057)
  t423 = extract<39:32>(v2057)
  t424 = extract<31:24>(v2057)
  t425 = extract<23:16>(v2057)
  t426 = extract<15:8>(v2057)
  t427 = zext<?>(v2471)
  t428 = (extract<31:0>(v3293) + 0xaae9b600)
  t429 = (v3311 + 0x55164a00)
  t430 = (v3320 * 0x9)
  t431 = extract<63:56>(v3330)
  t432 = extract<55:48>(v3330)
  t433 = extract<47:40>(v3330)
  t434 = extract<39:32>(v3330)
  t435 = extract<31:24>(v3329)
  t436 = extract<23:16>(v3329)
  t437 = extract<15:8>(v3329)
  t438 = extract<63:56>(v3364)
  t439 = extract<55:48>(v3364)
  t440 = extract<47:40>(v3364)
  t441 = extract<39:32>(v3364)
  t442 = extract<31:24>(v3364)
  t443 = extract<23:16>(v3364)
  t444 = extract<15:8>(v3364)
  t445 = extract<63:56>(v3383)
  t446 = extract<55:48>(v3383)
  t447 = extract<47:40>(v3383)
  t448 = extract<39:32>(v3383)
  t449 = extract<31:24>(v3383)
  t450 = extract<23:16>(v3383)
  t451 = extract<15:8>(v3383)
  t452 = extract<63:56>(v3409)
  t453 = extract<55:48>(v3409)
  t454 = extract<47:40>(v3409)
  t455 = extract<39:32>(v3409)
  t456 = extract<31:24>(v3409)
  t457 = extract<23:16>(v3409)
  t458 = extract<15:8>(v3409)
  t459 = extract<63:56>(v3422)
  t460 = extract<55:48>(v3422)
  t461 = extract<47:40>(v3422)
  t462 = extract<39:32>(v3422)
  t463 = extract<31:24>(v3422)
  t464 = extract<23:16>(v3422)
  t465 = extract<15:8>(v3422)
  t466 = extract<63:56>(v4866)
  t467 = extract<55:48>(v4866)
  t468 = extract<47:40>(v4866)
  t469 = extract<39:32>(v4866)
  t470 = extract<31:24>(v4866)
  t471 = extract<23:16>(v4866)
  t472 = extract<15:8>(v4866)
  t473 = extract<63:56>(v4959)
  t474 = extract<55:48>(v4959)
  t475 = extract<47:40>(v4959)
  t476 = extract<39:32>(v4959)
  t477 = extract<31:24>(v4959)
  t478 = extract<23:16>(v4959)
  t479 = extract<15:8>(v4959)
  t480 = extract<63:56>(v5029)
  t481 = extract<55:48>(v5029)
  t482 = extract<47:40>(v5029)
  t483 = extract<39:32>(v5029)
  t484 = extract<31:24>(v5029)
  t485 = extract<23:16>(v5029)
  t486 = extract<15:8>(v5029)
  t487 = extract<63:56>(v5172)
  t488 = extract<55:48>(v5172)
  t489 = extract<47:40>(v5172)
  t490 = extract<39:32>(v5172)
  t491 = extract<31:24>(v5172)
  t492 = extract<23:16>(v5172)
  t493 = extract<15:8>(v5172)
  t494 = extract<63:56>(v5402)
  t495 = extract<55:48>(v5402)
  t496 = extract<47:40>(v5402)
  t497 = extract<39:32>(v5402)
  t498 = extract<31:24>(v5402)
  t499 = extract<23:16>(v5402)
  t500 = extract<15:8>(v5402)
  t501 = extract<63:56>(v5442)
  t502 = extract<55:48>(v5442)
  t503 = extract<47:40>(v5442)
  t504 = extract<39:32>(v5442)
  t505 = extract<31:24>(v5442)
  t506 = extract<23:16>(v5442)
  t507 = extract<15:8>(v5442)
  t508 = extract<63:56>(v5608)
  t509 = extract<55:48>(v5608)
  t510 = extract<47:40>(v5608)
  t511 = extract<39:32>(v5608)
  t512 = extract<31:24>(v5608)
  t513 = extract<23:16>(v5608)
  t514 = extract<15:8>(v5608)
  t515 = extract<63:56>(v5476)
  t516 = extract<55:48>(v5476)
  t517 = extract<47:40>(v5476)
  t518 = extract<39:32>(v5476)
  t519 = extract<31:24>(v5476)
  t520 = extract<23:16>(v5476)
  t521 = extract<15:8>(v5476)
  t522 = extract<63:56>(v5711)
  t523 = extract<55:48>(v5711)
  t524 = extract<47:40>(v5711)
  t525 = extract<39:32>(v5711)
  t526 = extract<31:24>(v5711)
  t527 = extract<23:16>(v5711)
  t528 = extract<15:8>(v5711)
  t529 = extract<63:56>(v5724)
  t530 = extract<55:48>(v5724)
  t531 = extract<47:40>(v5724)
  t532 = extract<39:32>(v5724)
  t533 = extract<31:24>(v5724)
  t534 = extract<23:16>(v5724)
  t535 = extract<15:8>(v5724)
  t536 = extract<63:56>(v5750)
  t537 = extract<55:48>(v5750)
  t538 = extract<47:40>(v5750)
  t539 = extract<39:32>(v5750)
  t540 = extract<31:24>(v5750)
  t541 = extract<23:16>(v5750)
  t542 = extract<15:8>(v5750)
  t543 = extract<63:56>(v5763)
  t544 = extract<55:48>(v5763)
  t545 = extract<47:40>(v5763)
  t546 = extract<39:32>(v5763)
  t547 = extract<31:24>(v5763)
  t548 = extract<23:16>(v5763)
  t549 = extract<15:8>(v5763)
  t550 = extract<63:56>(v5776)
  t551 = extract<55:48>(v5776)
  t552 = extract<47:40>(v5776)
  t553 = extract<39:32>(v5776)
  t554 = extract<31:24>(v5776)
  t555 = extract<23:16>(v5776)
  t556 = extract<15:8>(v5776)
  t557 = extract<63:56>(v5802)
  t558 = extract<55:48>(v5802)
  t559 = extract<47:40>(v5802)
  t560 = extract<39:32>(v5802)
  t561 = extract<31:24>(v5802)
  t562 = extract<23:16>(v5802)
  t563 = extract<15:8>(v5802)
  t564 = extract<63:56>(v5947)
  t565 = extract<55:48>(v5947)
  t566 = extract<47:40>(v5947)
  t567 = extract<39:32>(v5947)
  t568 = extract<31:24>(v5947)
  t569 = extract<23:16>(v5947)
  t570 = extract<15:8>(v5947)
  t571 = (v7410 - v7417)
  t572 = (extract<31:0>(v7434) & extract<31:0>(v7357))
  t573 = extract<31:0>(v7628)
  t574 = ((v7794 == 1) ? 0x1 : 0x0)
  t575 = (extract<31:0>(v7809) & 0x1)
  t576 = (v7811 & 0x1)
  t577 = (v7819 & 0x1)
  t578 = extract<63:56>(v7870)
  t579 = extract<55:48>(v7870)
  t580 = extract<47:40>(v7870)
  t581 = extract<39:32>(v7870)
  t582 = extract<31:24>(v7869)
  t583 = extract<23:16>(v7869)
  t584 = extract<15:8>(v7869)
  t585 = extract<63:56>(v7912)
  t586 = extract<55:48>(v7912)
  t587 = extract<47:40>(v7912)
  t588 = extract<39:32>(v7912)
  t589 = extract<31:24>(v7912)
  t590 = extract<23:16>(v7912)
  t591 = extract<15:8>(v7912)
  t592 = extract<63:56>(v8063)
  t593 = extract<55:48>(v8063)
  t594 = extract<47:40>(v8063)
  t595 = extract<39:32>(v8063)
  t596 = extract<31:24>(v8063)
  t597 = extract<23:16>(v8063)
  t598 = extract<15:8>(v8063)
  t599 = extract<63:56>(v8122)
  t600 = extract<55:48>(v8122)
  t601 = extract<47:40>(v8122)
  t602 = extract<39:32>(v8122)
  t603 = extract<31:24>(v8122)
  t604 = extract<23:16>(v8122)
  t605 = extract<15:8>(v8122)
  t606 = (v8137 - v8144)
  t607 = ((v8159 == 1) ? 0x1 : 0x0)
  t608 = (v8233 - v8240)
  t609 = extract<31:0>(v8174)
  t610 = (v8362 - v8369)
  t611 = extract<31:0>(v8406)
  t612 = ((v8391 == 1) ? 0x1 : 0x0)
  t613 = extract<63:56>(v8483)
  t614 = extract<55:48>(v8483)
  t615 = extract<47:40>(v8483)
  t616 = extract<39:32>(v8483)
  t617 = extract<31:24>(v8483)
  t618 = extract<23:16>(v8483)
  t619 = extract<15:8>(v8483)
  t620 = extract<63:56>(v8091)
  t621 = extract<55:48>(v8091)
  t622 = extract<47:40>(v8091)
  t623 = extract<39:32>(v8091)
  t624 = extract<31:24>(v8091)
  t625 = extract<23:16>(v8091)
  t626 = extract<15:8>(v8091)
  t627 = ((((v8159 == 1) ? 0x1 : 0x0) & ((v8262 == 1) ? 0x1 : 0x0)) & 0x1)
  t628 = zext<?>(v8542)
  t629 = (v8543 & v8408)
  t630 = extract<63:56>(v8598)
  t631 = extract<55:48>(v8598)
  t632 = extract<47:40>(v8598)
  t633 = extract<39:32>(v8598)
  t634 = extract<31:24>(v8598)
  t635 = extract<23:16>(v8598)
  t636 = extract<15:8>(v8598)
  t637 = extract<63:56>(v8615)
  t638 = extract<55:48>(v8615)
  t639 = extract<47:40>(v8615)
  t640 = extract<39:32>(v8615)
  t641 = extract<31:24>(v8615)
  t642 = extract<23:16>(v8615)
  t643 = extract<15:8>(v8615)
  t644 = (((v7794 == 1) ? 0x1 : 0x0) & v7721)
  t645 = zext<?>(v8921)
  t646 = (v8922 & extract<31:0>(v7628))
  t647 = extract<63:56>(v8933)
  t648 = extract<55:48>(v8933)
  t649 = extract<47:40>(v8933)
  t650 = extract<39:32>(v8933)
  t651 = extract<31:24>(v8925)
  t652 = extract<23:16>(v8925)
  t653 = extract<15:8>(v8925)
  t654 = (0x90 & v8925)
  t655 = (v9012 | v8546)
  t656 = (0x90 & v9031)
  t657 = (v9041 & 0x1)
  t658 = extract<63:56>(v9256)
  t659 = extract<55:48>(v9256)
  t660 = extract<47:40>(v9256)
  t661 = extract<39:32>(v9256)
  t662 = extract<31:24>(v9256)
  t663 = extract<23:16>(v9256)
  t664 = extract<15:8>(v9256)
  t665 = extract<63:56>(v9381)
  t666 = extract<55:48>(v9381)
  t667 = extract<47:40>(v9381)
  t668 = extract<39:32>(v9381)
  t669 = extract<31:24>(v9381)
  t670 = extract<23:16>(v9381)
  t671 = extract<15:8>(v9381)
  t672 = extract<63:56>(v9431)
  t673 = extract<55:48>(v9431)
  t674 = extract<47:40>(v9431)
  t675 = extract<39:32>(v9431)
  t676 = extract<31:24>(v9431)
  t677 = extract<23:16>(v9431)
  t678 = extract<15:8>(v9431)
  t679 = extract<63:56>(v9544)
  t680 = extract<55:48>(v9544)
  t681 = extract<47:40>(v9544)
  t682 = extract<39:32>(v9544)
  t683 = extract<31:24>(v9544)
  t684 = extract<23:16>(v9544)
  t685 = extract<15:8>(v9544)
  t686 = extract<63:56>(v9668)
  t687 = extract<55:48>(v9668)
  t688 = extract<47:40>(v9668)
  t689 = extract<39:32>(v9668)
  t690 = extract<31:24>(v9668)
  t691 = extract<23:16>(v9668)
  t692 = extract<15:8>(v9668)
  t693 = extract<63:56>(v9730)
  t694 = extract<55:48>(v9730)
  t695 = extract<47:40>(v9730)
  t696 = extract<39:32>(v9730)
  t697 = extract<31:24>(v9730)
  t698 = extract<23:16>(v9730)
  t699 = extract<15:8>(v9730)
  t700 = extract<63:56>(v9749)
  t701 = extract<55:48>(v9749)
  t702 = extract<47:40>(v9749)
  t703 = extract<39:32>(v9749)
  t704 = extract<31:24>(v9749)
  t705 = extract<23:16>(v9749)
  t706 = extract<15:8>(v9749)
  t707 = (((v7626 == 1) ? 0x1 : 0x0) & ((v7794 == 1) ? 0x1 : 0x0))
  t708 = zext<?>(v9907)
  t709 = (extract<31:0>(v9911) & v9908)
  t710 = ((((v8391 == 1) ? 0x1 : 0x0) & ((v8159 == 1) ? 0x1 : 0x0)) & 0x1)
  t711 = zext<?>(v9967)
  t712 = (extract<31:0>(v9971) & v9968)
  t713 = extract<63:56>(v9863)
  t714 = extract<55:48>(v9863)
  t715 = extract<47:40>(v9863)
  t716 = extract<39:32>(v9863)
  t717 = extract<31:24>(v9863)
  t718 = extract<23:16>(v9863)
  t719 = extract<15:8>(v9863)
  t720 = extract<63:56>(v10056)
  t721 = extract<55:48>(v10056)
  t722 = extract<47:40>(v10056)
  t723 = extract<39:32>(v10056)
  t724 = extract<31:24>(v10056)
  t725 = extract<23:16>(v10056)
  t726 = extract<15:8>(v10056)
  t727 = extract<63:56>(v10064)
  t728 = extract<55:48>(v10064)
  t729 = extract<47:40>(v10064)
  t730 = extract<39:32>(v10064)
  t731 = extract<31:24>(v10064)
  t732 = extract<23:16>(v10064)
  t733 = extract<15:8>(v10064)
  t734 = extract<63:56>(v10232)
  t735 = extract<55:48>(v10232)
  t736 = extract<47:40>(v10232)
  t737 = extract<39:32>(v10232)
  t738 = extract<31:24>(v10232)
  t739 = extract<23:16>(v10232)
  t740 = extract<15:8>(v10232)
  t741 = extract<63:56>(v10263)
  t742 = extract<55:48>(v10263)
  t743 = extract<47:40>(v10263)
  t744 = extract<39:32>(v10263)
  t745 = extract<31:24>(v10263)
  t746 = extract<23:16>(v10263)
  t747 = extract<15:8>(v10263)
  t748 = concat(v10097, v10098, v10099, v10100, v10101, v10102, v10103, v10104, v10086, v10087, v10088, v10089, v10090, v10091, v10092, v10093)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c469b8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180bd3733: mov rbp, rsp
    rbp = v2770;

    // 0x180bd373d: movzx eax, byte ptr [r12 + 0xf0]
    rax = t1;

    // 0x180bd3746: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180bd374e: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180bd378b: sub rcx, r15
    rcx = t2;

    // 0x180bd379b: add rsi, rcx
    rsi = t3;

    // 0x180bd37a8: add rdx, rsi
    rdx = t4;

    // 0x180bd37c2: mov r13, rdi
    r13 = v2906;

    // 0x180bd37d6: add rsi, rcx
    rsi = t5;

    // 0x180bd37d9: sub rsi, rdx
    rsi = v2930;

    // 0x180bd37e6: mov r11, rax
    r11 = v2793;

    // 0x180bd37e9: xor r11, r10
    r11 = t6;

    // 0x180bd37ec: imul r11, r10
    r11 = t7;

    // 0x180bd37f0: mov rcx, r11
    rcx = v2957;

    // 0x180bd37f3: shr rcx, 0x3c
    rcx = t8;

    // 0x180bd37f7: mov r9, r11
    r9 = v2957;

    // 0x180bd37fa: shr r9, 0x20
    r9 = t9;

    // 0x180bd37fe: shr r9, cl
    r9 = t10;

    // 0x180bd380b: add rdi, rsi
    rdi = t11;

    // 0x180bd380e: xor r9, r11
    r9 = t12;

    // 0x180bd3811: imul r9, r10
    r9 = t13;

    // 0x180bd381f: mov r11, rax
    r11 = v2793;

    // 0x180bd3822: xor r11, r10
    r11 = t14;

    // 0x180bd3825: imul r11, r10
    r11 = t15;

    // 0x180bd3829: mov rcx, r11
    rcx = v3018;

    // 0x180bd382c: shr rcx, 0x3c
    rcx = t16;

    // 0x180bd3830: mov rsi, r11
    rsi = v3018;

    // 0x180bd3833: shr rsi, 0x20
    rsi = t17;

    // 0x180bd3837: shr rsi, cl
    rsi = t18;

    // 0x180bd383a: xor rsi, r11
    rsi = t19;

    // 0x180bd383d: imul rsi, r10
    rsi = t20;

    // 0x180bd3841: xor r9, rsi
    r9 = t21;

    // 0x180bd384e: mov r11, rax
    r11 = v2793;

    // 0x180bd3851: xor r11, r10
    r11 = t22;

    // 0x180bd3854: imul r11, r10
    r11 = t23;

    // 0x180bd3858: mov rcx, r11
    rcx = v3076;

    // 0x180bd385b: shr rcx, 0x3c
    rcx = t24;

    // 0x180bd385f: mov rbx, r11
    rbx = v3076;

    // 0x180bd3862: shr rbx, 0x20
    rbx = t25;

    // 0x180bd3866: shr rbx, cl
    rbx = t26;

    // 0x180bd3873: xor rcx, r9
    rcx = t27;

    // 0x180bd3876: xor rbx, r11
    rbx = t28;

    // 0x180bd387d: imul rbx, r10
    rbx = t29;

    // 0x180bd3881: xor rbx, rsi
    rbx = t30;

    // 0x180bd388e: xor r9, rbx
    r9 = t31;

    // 0x180bd3891: or r9, rcx
    r9 = t32;

    // 0x180bd389e: xor rax, r10
    rax = t33;

    // 0x180bd38a1: imul rax, r10
    rax = t34;

    // 0x180bd38a5: mov rcx, rax
    rcx = v3161;

    // 0x180bd38a8: shr rcx, 0x3c
    rcx = t35;

    // 0x180bd38ac: mov r11, rax
    r11 = v3161;

    // 0x180bd38af: shr r11, 0x20
    r11 = t36;

    // 0x180bd38b3: shr r11, cl
    r11 = t37;

    // 0x180bd38b6: xor r11, rax
    r11 = t38;

    // 0x180bd38c3: mov r13, r14
    r13 = v2797;

    // 0x180bd38d5: imul r11, r10
    r11 = t39;

    // 0x180bd38e6: xor r11, rsi
    r11 = t40;

    // 0x180bd38f3: xor rcx, r11
    rcx = t41;

    // 0x180bd38f8: or rcx, r9
    rcx = t42;

    // 0x180bd38fb: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180bd3903: lea rcx, [rdx + r15]
    rcx = v2848;

    // 0x180bd3907: sete sil
    rsi = t43;

    // 0x180bd3917: add esi, edx
    rsi = t44;

    // 0x180bd3919: add esi, 0x55164a00
    rsi = t45;

    // 0x180bd391f: imul esi, eax
    rsi = t46;

    // 0x180bd3933: mov rax, rsi
    rax = v3330;

    // 0x180bd3936: imul rax, rdx
    rax = t47;

    // 0x180bd393e: add rax, qword ptr [r12 + 0x178]
    rax = t48;

    // 0x180bd394d: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180bd3956: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180bd395f: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180bd3968: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180bd3977: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x180bd398d: mov rsi, r11
    rsi = v3435;

    // 0x180bd3990: xor rsi, rax
    rsi = v3439;

    // 0x180bd3997: mov rcx, rsi
    rcx = v3450;

    // 0x180bd399e: mov rdx, rsi
    rdx = v3450;

    // 0x180bd39b2: mov r9, r11
    r9 = v3435;

    // 0x180bd39b5: xor r9, rdi
    r9 = v3479;

    // 0x180bd39bc: mov rcx, r9
    rcx = v3490;

    // 0x180bd39c3: mov r10, r9
    r10 = v3490;

    // 0x180bd39f5: mov rdi, r11
    rdi = v3435;

    // 0x180bd39f8: xor rdi, rsi
    rdi = v3558;

    // 0x180bd39ff: mov rcx, rdi
    rcx = v3569;

    // 0x180bd3a06: mov r9, rdi
    r9 = v3569;

    // 0x180bd3a31: mov r9, r11
    r9 = v3435;

    // 0x180bd3a34: xor r9, rsi
    r9 = v3625;

    // 0x180bd3a3b: mov rcx, r9
    rcx = v3636;

    // 0x180bd3a42: mov r10, r9
    r10 = v3636;

    // 0x180bd3a63: mov rsi, r12
    rsi = v3437;

    // 0x180bd3a84: mov r9, r11
    r9 = v3435;

    // 0x180bd3a87: xor r9, rdi
    r9 = v3733;

    // 0x180bd3a8e: mov rcx, r9
    rcx = v3744;

    // 0x180bd3a95: mov r10, r9
    r10 = v3744;

    // 0x180bd3aca: mov r9, r11
    r9 = v3435;

    // 0x180bd3acd: mov rdx, r11
    rdx = v3435;

    // 0x180bd3ad0: xor rdx, rdi
    rdx = v3817;

    // 0x180bd3ad7: mov rcx, rdx
    rcx = v3830;

    // 0x180bd3ade: mov rsi, rdx
    rsi = v3830;

    // 0x180bd3af5: xor r11, r10
    r11 = v3866;

    // 0x180bd3afc: mov rcx, r11
    rcx = v3875;

    // 0x180bd3b03: mov rdx, r11
    rdx = v3875;

    // 0x180bd3b25: mov r10, r9
    r10 = v3819;

    // 0x180bd3b28: xor r10, rdi
    r10 = v3926;

    // 0x180bd3b2f: mov rcx, r10
    rcx = v3937;

    // 0x180bd3b36: mov r11, r10
    r11 = v3937;

    // 0x180bd3b4d: mov rbx, rcx
    rbx = v3968;

    // 0x180bd3b8b: sub rsi, rax
    rsi = v4061;

    // 0x180bd3b92: mov rcx, rbx
    rcx = v3975;

    // 0x180bd3ba5: mov r10, r9
    r10 = v3819;

    // 0x180bd3ba8: mov r14, r9
    r14 = v3819;

    // 0x180bd3baf: xor r10, rdi
    r10 = v4086;

    // 0x180bd3bb6: mov rcx, r10
    rcx = v4110;

    // 0x180bd3bbd: mov r11, r10
    r11 = v4110;

    // 0x180bd3bf4: mov r9, rdi
    r9 = v4190;

    // 0x180bd3c05: mov r8, r14
    r8 = v4090;

    // 0x180bd3c08: xor r8, rdi
    r8 = v4210;

    // 0x180bd3c0f: mov rcx, r8
    rcx = v4221;

    // 0x180bd3c16: mov r10, r8
    r10 = v4221;

    // 0x180bd3c2a: add rsi, rax
    rsi = v4026;

    // 0x180bd3c2d: mov rax, r10
    rax = v4261;

    // 0x180bd3c30: sub rax, rsi
    rax = v4276;

    // 0x180bd3c4a: mov r11, r12
    r11 = v3437;

    // 0x180bd3c4d: xor r11, r14
    r11 = v4296;

    // 0x180bd3c54: mov rcx, r11
    rcx = v4307;

    // 0x180bd3c5b: mov rdi, r11
    rdi = v4307;

    // 0x180bd3c6f: mov rax, r12
    rax = v3437;

    // 0x180bd3c72: xor rax, rbx
    rax = v4336;

    // 0x180bd3c79: mov rcx, rax
    rcx = v4347;

    // 0x180bd3c80: mov rdx, rax
    rdx = v4347;

    // 0x180bd3cb2: mov r11, r12
    r11 = v3437;

    // 0x180bd3cb5: xor r11, rdi
    r11 = v4414;

    // 0x180bd3cbc: mov rcx, r11
    rcx = v4425;

    // 0x180bd3cc3: mov rbx, r11
    rbx = v4425;

    // 0x180bd3ce8: mov r9, qword ptr [rbp - 0x40]
    r9 = v2906;

    // 0x180bd3d03: add rdi, r11
    rdi = v4506;

    // 0x180bd3d2c: mov r11, r12
    r11 = v3437;

    // 0x180bd3d2f: xor r11, rax
    r11 = v4557;

    // 0x180bd3d36: mov rcx, r11
    rcx = v4568;

    // 0x180bd3d3d: mov r14, r11
    r14 = v4568;

    // 0x180bd3d6f: mov rax, r12
    rax = v3437;

    // 0x180bd3d72: xor rax, r14
    rax = v4634;

    // 0x180bd3d79: mov rcx, rax
    rcx = v4645;

    // 0x180bd3d80: mov r9, rax
    r9 = v4645;

    // 0x180bd3d9a: mov rax, r9
    rax = v4694;

    // 0x180bd3d9d: sub rax, rsi
    rax = v4701;

    // 0x180bd3da0: sub rax, r8
    rax = v4703;

    // 0x180bd3da3: sub rax, rdi
    rax = v4711;

    // 0x180bd3db3: add rsi, qword ptr [rbp - 0x28]
    rsi = v3278;

    // 0x180bd3db7: add rsi, r8
    rsi = v4737;

    // 0x180bd3dba: add rsi, rdi
    rsi = v4745;

    // 0x180bd3dce: add r13, rdx
    r13 = v4763;

    // 0x180bd3dd1: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3208;

    // 0x180bd3dd5: mov rax, qword ptr [rbp - 0x68]
    rax = v3383;

    // 0x180bd3dd9: sub rax, rcx
    rax = t49;

    // 0x180bd3de6: add rdi, rax
    rdi = t50;

    // 0x180bd3df6: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2797;

    // 0x180bd3e04: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2816;

    // 0x180bd3e0b: or rsi, r8
    rsi = v4830;

    // 0x180bd3e0e: mov rdx, r11
    rdx = v4676;

    // 0x180bd3e11: or rdx, qword ptr [rbp - 0x10]
    rdx = v4524;

    // 0x180bd3e15: or rsi, qword ptr [rbp - 8]
    rsi = v4832;

    // 0x180bd3e19: or rsi, rdx
    rsi = v4848;

    // 0x180bd3e1c: imul rdi, rsi
    rdi = v4797;

    // 0x180bd3e20: add rax, rdi
    rax = t51;

    // 0x180bd3e23: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4166;

    // 0x180bd3e2b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3409;

    // 0x180bd3e2f: sub r12, rcx
    r12 = t52;

    // 0x180bd3e3d: mov r14, qword ptr [rbp - 0x60]
    r14 = v3702;

    // 0x180bd3e45: mov r14, qword ptr [rbp - 0x80]
    r14 = v2673;

    // 0x180bd3e50: setne al
    rax = t53;

    // 0x180bd3e5e: or r8, rdx
    r8 = v4841;

    // 0x180bd3e65: add r12, rcx
    r12 = v4883;

    // 0x180bd3e7d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3422;

    // 0x180bd3e84: sub rcx, rax
    rcx = t54;

    // 0x180bd3e91: add rbx, rcx
    rbx = t55;

    // 0x180bd3e94: imul rbx, rsi
    rbx = v5007;

    // 0x180bd3ea5: add rsi, rbx
    rsi = t56;

    // 0x180bd3eaf: mov rax, qword ptr [rbp - 0x58]
    rax = v3819;

    // 0x180bd3eb3: sub rdi, rax
    rdi = v4904;

    // 0x180bd3eba: add rdi, rax
    rdi = v5048;

    // 0x180bd3ed2: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3330;

    // 0x180bd3ed9: imul rax, rcx
    rax = t57;

    // 0x180bd3ef2: add rbx, rax
    rbx = v5087;

    // 0x180bd3ef5: mov rsi, r15
    rsi = v3810;

    // 0x180bd3f10: add r8, r15
    r8 = v5124;

    // 0x180bd3f13: mov rax, qword ptr [rbp - 0x18]
    rax = v4043;

    // 0x180bd3f1b: mov r12, qword ptr [rbp - 8]
    r12 = v4190;

    // 0x180bd3f1f: or rax, r12
    rax = v5140;

    // 0x180bd3f22: or rax, rdx
    rax = v4841;

    // 0x180bd3f29: add rcx, qword ptr [rbp - 0x98]
    rcx = v3364;

    // 0x180bd3f34: add rcx, rbx
    rcx = v5108;

    // 0x180bd3f4f: sub r9, rax
    r9 = v4694;

    // 0x180bd3f5f: add rax, qword ptr [rbp - 0x28]
    rax = v3278;

    // 0x180bd3f74: add rdi, rdx
    rdi = v5233;

    // 0x180bd3f7e: sub r15, r8
    r15 = v5120;

    // 0x180bd3f8b: add rax, r15
    rax = v5272;

    // 0x180bd3fa0: sub r15, rax
    r15 = v5264;

    // 0x180bd3fa3: add rdx, r15
    rdx = v5286;

    // 0x180bd3fab: sub r15, rdx
    r15 = v5292;

    // 0x180bd3fb8: add rdi, r15
    rdi = v5320;

    // 0x180bd3fbf: add rsi, qword ptr [rbp - 0x20]
    rsi = v3396;

    // 0x180bd3fc3: add rsi, r8
    rsi = v5334;

    // 0x180bd3fc6: add rsi, rax
    rsi = v5342;

    // 0x180bd3fc9: add rsi, rdx
    rsi = v5350;

    // 0x180bd3fcc: add rsi, rdi
    rsi = v5358;

    // 0x180bd3fdf: mov r12, r14
    r12 = v4906;

    // 0x180bd3fe9: pop rbp
    rbp = v2057;

    // 0x1806a63bf: mov rbp, rsp
    rbp = v5407;

    // 0x1806a63c9: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x1806a63d8: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1806a63e4: mov r13, qword ptr [r12 + 0x198]
    r13 = v5245;

    // 0x1806a63f9: add rax, rcx
    rax = t58;

    // 0x1806a6406: sub r8, rax
    r8 = t59;

    // 0x1806a6436: mov rdi, rsi
    rdi = v5531;

    // 0x1806a6479: add rcx, rax
    rcx = t60;

    // 0x1806a647c: mov rdx, rcx
    rdx = v5608;

    // 0x1806a64ad: or r11, rdi
    r11 = v5533;

    // 0x1806a64b7: add rax, r8
    rax = t61;

    // 0x1806a64c1: imul rax, r11
    rax = v5675;

    // 0x1806a64c5: mov rcx, qword ptr [r12]
    rcx = v4775;

    // 0x1806a64d0: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1806a64d9: mov rcx, qword ptr [r12 + 0x38]
    rcx = v4866;

    // 0x1806a64e5: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1806a64f1: mov rcx, qword ptr [r12 + 0x78]
    rcx = v4959;

    // 0x1806a64fd: mov rcx, qword ptr [r12 + 0x80]
    rcx = v5029;

    // 0x1806a650c: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1806a651b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v5062;

    // 0x1806a6527: mov rcx, qword ptr [r12 + 0x178]
    rcx = v5172;

    // 0x1806a6554: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x1806a656a: mov rdx, rdi
    rdx = v5843;

    // 0x1806a656d: xor rdx, rax
    rdx = v5845;

    // 0x1806a6574: mov rcx, rdx
    rcx = v5856;

    // 0x1806a657b: mov r9, rdx
    r9 = v5856;

    // 0x1806a6592: mov r15, rdi
    r15 = v5843;

    // 0x1806a6595: xor r15, r10
    r15 = v5892;

    // 0x1806a659c: mov rcx, r15
    rcx = v5903;

    // 0x1806a65a3: mov rdx, r15
    rdx = v5903;

    // 0x1806a65b8: add rsi, r8
    rsi = t62;

    // 0x1806a65f2: mov r10, rdi
    r10 = v5843;

    // 0x1806a65f5: xor r10, r9
    r10 = v6012;

    // 0x1806a65fc: mov rcx, r10
    rcx = v6034;

    // 0x1806a6603: mov r15, r10
    r15 = v6034;

    // 0x1806a6643: xor rdi, r9
    rdi = v6131;

    // 0x1806a664a: mov rcx, rdi
    rcx = v6140;

    // 0x1806a6651: mov r15, rdi
    r15 = v6140;

    // 0x1806a6658: shr r15, cl
    r15 = v6155;

    // 0x1806a6692: imul rbx, rax
    rbx = v5658;

    // 0x1806a669d: mov rcx, rdx
    rcx = v6255;

    // 0x1806a66aa: mov r9, rcx
    r9 = v6261;

    // 0x1806a66b3: imul r9, r11
    r9 = v6271;

    // 0x1806a66e0: imul r10, rax
    r10 = v6323;

    // 0x1806a66e4: mov rbx, rcx
    rbx = v6261;

    // 0x1806a66ed: imul rbx, r11
    rbx = v6331;

    // 0x1806a6712: imul r10, rax
    r10 = v6381;

    // 0x1806a6716: mov r9, rcx
    r9 = v6261;

    // 0x1806a671f: imul r9, r11
    r9 = v6395;

    // 0x1806a6744: imul r10, rax
    r10 = v6436;

    // 0x1806a6748: mov r9, rcx
    r9 = v6261;

    // 0x1806a6751: imul r9, r11
    r9 = v6450;

    // 0x1806a6790: imul r10, rax
    r10 = v6496;

    // 0x1806a6794: mov r9, rcx
    r9 = v6261;

    // 0x1806a679d: imul r9, r11
    r9 = v6529;

    // 0x1806a67dc: imul r10, rax
    r10 = v6579;

    // 0x1806a67e0: mov r9, rcx
    r9 = v6261;

    // 0x1806a67e9: imul r9, r11
    r9 = v6612;

    // 0x1806a67fe: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5737;

    // 0x1806a6818: imul r9, rax
    r9 = v6672;

    // 0x1806a681c: mov r10, rcx
    r10 = v6261;

    // 0x1806a6825: imul r10, r11
    r10 = v6686;

    // 0x1806a684c: imul rdi, rax
    rdi = v6727;

    // 0x1806a6853: imul rcx, r11
    rcx = v6739;

    // 0x1806a686c: mov r8, qword ptr [rbp - 0x38]
    r8 = v5442;

    // 0x1806a6870: mov rsi, r8
    rsi = v6787;

    // 0x1806a6873: sub rsi, r15
    rsi = t63;

    // 0x1806a6876: add rsi, rcx
    rsi = t64;

    // 0x1806a6883: add r9, rsi
    r9 = t65;

    // 0x1806a68a4: mov rdi, r15
    rdi = v6259;

    // 0x1806a68aa: imul r9, rax
    r9 = v6809;

    // 0x1806a68ae: add r9, rdi
    r9 = t66;

    // 0x1806a68b1: mov r14, qword ptr [rbp - 0x20]
    r14 = v5563;

    // 0x1806a68b5: imul r9, r14
    r9 = v6861;

    // 0x1806a68b9: lea rsi, [r9 + rbp]
    rsi = t67;

    // 0x1806a68bd: add rsi, -0xf0
    rsi = t68;

    // 0x1806a68c4: mov rdx, r8
    rdx = v6787;

    // 0x1806a68c7: sub rdx, rsi
    rdx = t69;

    // 0x1806a68ca: add rcx, rdx
    rcx = t70;

    // 0x1806a68cd: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5531;

    // 0x1806a68d1: imul rcx, rdx
    rcx = v6895;

    // 0x1806a690e: mov r10, qword ptr [rbp - 0xc8]
    r10 = v5429;

    // 0x1806a6915: sub r10, rsi
    r10 = t71;

    // 0x1806a6918: add r10, r9
    r10 = t72;

    // 0x1806a691b: sub r10, rcx
    r10 = t73;

    // 0x1806a6928: add r9, r10
    r9 = t74;

    // 0x1806a692b: add rcx, rsi
    rcx = t75;

    // 0x1806a692e: imul r9, r8
    r9 = v6990;

    // 0x1806a6936: mov rbx, rcx
    rbx = v7010;

    // 0x1806a6939: mov r11, rcx
    r11 = v7010;

    // 0x1806a6950: mov r10, qword ptr [rbp - 0xb0]
    r10 = v5750;

    // 0x1806a6957: mov r9, r10
    r9 = v7037;

    // 0x1806a695a: xor r9, r8
    r9 = t76;

    // 0x1806a695d: imul r9, r8
    r9 = t77;

    // 0x1806a6961: mov rcx, r9
    rcx = v7048;

    // 0x1806a6964: shr rcx, 0x3c
    rcx = t78;

    // 0x1806a6968: mov rsi, r9
    rsi = v7048;

    // 0x1806a696b: shr rsi, 0x20
    rsi = t79;

    // 0x1806a696f: shr rsi, cl
    rsi = t80;

    // 0x1806a6972: imul rbx, rax
    rbx = v7027;

    // 0x1806a6979: mov r15, rbx
    r15 = v7081;

    // 0x1806a697c: xor rsi, r9
    rsi = t81;

    // 0x1806a697f: imul rsi, r8
    rsi = t82;

    // 0x1806a698d: mov rdi, r10
    rdi = v7037;

    // 0x1806a6990: mov rbx, r10
    rbx = v7037;

    // 0x1806a6993: xor rdi, rax
    rdi = t83;

    // 0x1806a6996: imul rdi, rax
    rdi = t84;

    // 0x1806a699a: mov rcx, rdi
    rcx = v7115;

    // 0x1806a699d: shr rcx, 0x3c
    rcx = t85;

    // 0x1806a69a1: mov r8, rdi
    r8 = v7115;

    // 0x1806a69a4: shr r8, 0x20
    r8 = t86;

    // 0x1806a69a8: shr r8, cl
    r8 = t87;

    // 0x1806a69ab: xor r8, rdi
    r8 = t88;

    // 0x1806a69ae: imul r8, rax
    r8 = t89;

    // 0x1806a69b2: xor r8, rsi
    r8 = t90;

    // 0x1806a69bf: xor r10, r9
    r10 = t91;

    // 0x1806a69c2: imul r10, r9
    r10 = t92;

    // 0x1806a69c6: mov rcx, r10
    rcx = v7171;

    // 0x1806a69c9: shr rcx, 0x3c
    rcx = t93;

    // 0x1806a69cd: mov rdi, r10
    rdi = v7171;

    // 0x1806a69d0: shr rdi, 0x20
    rdi = t94;

    // 0x1806a69d4: shr rdi, cl
    rdi = t95;

    // 0x1806a69e1: add rax, r8
    rax = t96;

    // 0x1806a69e4: xor rdi, r10
    rdi = t97;

    // 0x1806a69e7: imul rdi, r9
    rdi = t98;

    // 0x1806a69eb: xor rdi, rsi
    rdi = t99;

    // 0x1806a69f8: mov r9, rbx
    r9 = v7106;

    // 0x1806a69fb: xor r9, r8
    r9 = t100;

    // 0x1806a69fe: imul r9, r8
    r9 = t101;

    // 0x1806a6a02: mov rcx, r9
    rcx = v7239;

    // 0x1806a6a05: shr rcx, 0x3c
    rcx = t102;

    // 0x1806a6a09: mov r10, r9
    r10 = v7239;

    // 0x1806a6a0c: shr r10, 0x20
    r10 = t103;

    // 0x1806a6a10: shr r10, cl
    r10 = t104;

    // 0x1806a6a1d: xor rcx, rdi
    rcx = t105;

    // 0x1806a6a20: xor r10, r9
    r10 = t106;

    // 0x1806a6a23: imul r10, r8
    r10 = t107;

    // 0x1806a6a27: xor r10, rsi
    r10 = t108;

    // 0x1806a6a34: xor r8, r10
    r8 = t109;

    // 0x1806a6a37: mov r10, r14
    r10 = v6869;

    // 0x1806a6a3a: imul r15, r14
    r15 = v7089;

    // 0x1806a6a55: or r8, rcx
    r8 = t110;

    // 0x1806a6a58: sete dil
    rdi = t111;

    // 0x1806a6a66: mov r9, rbx
    r9 = v7106;

    // 0x1806a6a69: xor r9, r8
    r9 = t112;

    // 0x1806a6a6c: imul r9, r8
    r9 = t113;

    // 0x1806a6a70: mov rcx, r9
    rcx = v7370;

    // 0x1806a6a73: shr rcx, 0x3c
    rcx = t114;

    // 0x1806a6a77: mov rbx, r9
    rbx = v7370;

    // 0x1806a6a7a: shr rbx, 0x20
    rbx = t115;

    // 0x1806a6a7e: shr rbx, cl
    rbx = t116;

    // 0x1806a6a81: xor rbx, r9
    rbx = t117;

    // 0x1806a6a84: imul rbx, r8
    rbx = t118;

    // 0x1806a6a88: xor rbx, rsi
    rbx = t119;

    // 0x1806a6a9b: sete r9b
    r9 = t120;

    // 0x1806a6a9f: and r9d, edi
    r9 = t121;

    // 0x1806a6aa2: imul r9, rax
    r9 = t122;

    // 0x1806a6ab0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5711;

    // 0x1806a6ab4: mov rdi, rdx
    rdi = v7450;

    // 0x1806a6ab7: xor rdi, rsi
    rdi = t123;

    // 0x1806a6aba: imul rdi, rsi
    rdi = t124;

    // 0x1806a6abe: mov rcx, rdi
    rcx = v7461;

    // 0x1806a6ac1: shr rcx, 0x3c
    rcx = t125;

    // 0x1806a6ac5: mov rax, rdi
    rax = v7461;

    // 0x1806a6ac8: shr rax, 0x20
    rax = t126;

    // 0x1806a6acc: shr rax, cl
    rax = t127;

    // 0x1806a6ad9: mov r11, rdx
    r11 = v7450;

    // 0x1806a6adc: xor r11, r8
    r11 = t128;

    // 0x1806a6adf: imul r11, r8
    r11 = t129;

    // 0x1806a6ae3: mov rcx, r11
    rcx = v7501;

    // 0x1806a6ae6: shr rcx, 0x3c
    rcx = t130;

    // 0x1806a6aea: mov rbx, r11
    rbx = v7501;

    // 0x1806a6aed: shr rbx, 0x20
    rbx = t131;

    // 0x1806a6af1: shr rbx, cl
    rbx = t132;

    // 0x1806a6af4: xor rax, rdi
    rax = t133;

    // 0x1806a6af7: imul rax, rsi
    rax = t134;

    // 0x1806a6afb: xor rbx, r11
    rbx = t135;

    // 0x1806a6afe: imul rbx, r8
    rbx = t136;

    // 0x1806a6b09: mov r12, qword ptr [rbp - 0x50]
    r12 = v5455;

    // 0x1806a6b21: sub r14, r9
    r14 = t137;

    // 0x1806a6b24: add r14, 0x5d6e4
    r14 = t138;

    // 0x1806a6b2b: imul r14, r12
    r14 = v7593;

    // 0x1806a6b2f: xor rbx, rax
    rbx = t139;

    // 0x1806a6b3e: xor rsi, rbx
    rsi = t140;

    // 0x1806a6b41: sete cl
    rcx = t141;

    // 0x1806a6b51: mov r13, rdx
    r13 = v7450;

    // 0x1806a6b54: xor r13, r11
    r13 = t142;

    // 0x1806a6b57: imul r13, r11
    r13 = t143;

    // 0x1806a6b5b: mov rcx, r13
    rcx = v7648;

    // 0x1806a6b5e: shr rcx, 0x3c
    rcx = t144;

    // 0x1806a6b62: mov rbx, r13
    rbx = v7648;

    // 0x1806a6b65: shr rbx, 0x20
    rbx = t145;

    // 0x1806a6b69: shr rbx, cl
    rbx = t146;

    // 0x1806a6b6c: xor rbx, r13
    rbx = t147;

    // 0x1806a6b6f: imul rbx, r11
    rbx = t148;

    // 0x1806a6b73: xor rbx, rax
    rbx = t149;

    // 0x1806a6b82: xor r11, rbx
    r11 = t150;

    // 0x1806a6b85: sete cl
    rcx = t151;

    // 0x1806a6b99: xor rdx, rbx
    rdx = t152;

    // 0x1806a6b9c: imul rdx, rbx
    rdx = t153;

    // 0x1806a6ba0: mov rcx, rdx
    rcx = v7733;

    // 0x1806a6ba3: shr rcx, 0x3c
    rcx = t154;

    // 0x1806a6ba7: mov r13, rdx
    r13 = v7733;

    // 0x1806a6baa: shr r13, 0x20
    r13 = t155;

    // 0x1806a6bae: shr r13, cl
    r13 = t156;

    // 0x1806a6bb1: or r11, rsi
    r11 = t157;

    // 0x1806a6bb4: xor r13, rdx
    r13 = t158;

    // 0x1806a6bb7: imul r13, rbx
    r13 = t159;

    // 0x1806a6bbb: xor r13, rax
    r13 = t160;

    // 0x1806a6bc8: xor rax, r13
    rax = t161;

    // 0x1806a6bcf: or rax, r11
    rax = t162;

    // 0x1806a6bd7: setne al
    rax = t163;

    // 0x1806a6bda: and eax, r10d
    rax = t164;

    // 0x1806a6bdd: and eax, dword ptr [rbp - 0x28]
    rax = t165;

    // 0x1806a6be0: mov rdi, rax
    rdi = v7820;

    // 0x1806a6bed: mov r11, qword ptr [rbp - 0xb8]
    r11 = v5843;

    // 0x1806a6bf4: xor r11, rsi
    r11 = v7829;

    // 0x1806a6bfb: mov rcx, r11
    rcx = v7840;

    // 0x1806a6c02: mov rax, r11
    rax = v7840;

    // 0x1806a6c0c: and edi, dword ptr [rbp - 0x40]
    rdi = t166;

    // 0x1806a6c0f: mov rbx, rdi
    rbx = v7870;

    // 0x1806a6c21: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5698;

    // 0x1806a6c28: mov r10, r9
    r10 = v7444;

    // 0x1806a6c2b: add rcx, r9
    rcx = t167;

    // 0x1806a6c32: add r10, r14
    r10 = t168;

    // 0x1806a6c35: sub rax, r10
    rax = t169;

    // 0x1806a6c42: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5776;

    // 0x1806a6c49: mov r11, rdi
    r11 = v7949;

    // 0x1806a6c4c: xor r11, rsi
    r11 = t170;

    // 0x1806a6c4f: imul r11, rsi
    r11 = t171;

    // 0x1806a6c53: mov rcx, r11
    rcx = v7960;

    // 0x1806a6c56: shr rcx, 0x3c
    rcx = t172;

    // 0x1806a6c5a: mov rdx, r11
    rdx = v7960;

    // 0x1806a6c5d: shr rdx, 0x20
    rdx = t173;

    // 0x1806a6c61: shr rdx, cl
    rdx = t174;

    // 0x1806a6c6e: add r8, rax
    r8 = t175;

    // 0x1806a6c71: xor rdx, r11
    rdx = t176;

    // 0x1806a6c74: imul rdx, rsi
    rdx = t177;

    // 0x1806a6c82: mov rsi, rdi
    rsi = v7949;

    // 0x1806a6c85: mov r13, rdi
    r13 = v7949;

    // 0x1806a6c88: xor rsi, rax
    rsi = t178;

    // 0x1806a6c8b: imul rsi, rax
    rsi = t179;

    // 0x1806a6c8f: mov rcx, rsi
    rcx = v8023;

    // 0x1806a6c92: shr rcx, 0x3c
    rcx = t180;

    // 0x1806a6c96: mov r11, rsi
    r11 = v8023;

    // 0x1806a6c99: shr r11, 0x20
    r11 = t181;

    // 0x1806a6c9d: shr r11, cl
    r11 = t182;

    // 0x1806a6ca0: xor r11, rsi
    r11 = t183;

    // 0x1806a6ca3: imul r11, rax
    r11 = t184;

    // 0x1806a6ca7: imul r8, rbx
    r8 = t185;

    // 0x1806a6cb2: mov r12, qword ptr [rbp - 0x50]
    r12 = v5455;

    // 0x1806a6cb9: mov r9, qword ptr [rbp - 0x58]
    r9 = v5531;

    // 0x1806a6cc0: add r10, r8
    r10 = t186;

    // 0x1806a6ccd: sub rcx, r10
    rcx = t187;

    // 0x1806a6cd7: imul rcx, rax
    rcx = v8101;

    // 0x1806a6cdf: xor r11, rdx
    r11 = t188;

    // 0x1806a6cf1: setne cl
    rcx = t189;

    // 0x1806a6cf8: sete bl
    rbx = t190;

    // 0x1806a6d08: mov rsi, r13
    rsi = v8014;

    // 0x1806a6d0b: mov rax, r13
    rax = v8014;

    // 0x1806a6d0e: xor rsi, rdi
    rsi = t191;

    // 0x1806a6d11: imul rsi, rdi
    rsi = t192;

    // 0x1806a6d15: mov rcx, rsi
    rcx = v8193;

    // 0x1806a6d18: shr rcx, 0x3c
    rcx = t193;

    // 0x1806a6d1c: mov r11, rsi
    r11 = v8193;

    // 0x1806a6d1f: shr r11, 0x20
    r11 = t194;

    // 0x1806a6d23: shr r11, cl
    r11 = t195;

    // 0x1806a6d26: xor r11, rsi
    r11 = t196;

    // 0x1806a6d29: imul r11, rdi
    r11 = t197;

    // 0x1806a6d2d: xor r11, rdx
    r11 = t198;

    // 0x1806a6d41: setne dil
    rdi = t199;

    // 0x1806a6d4c: sete cl
    rcx = t200;

    // 0x1806a6d4f: mov r13, rcx
    r13 = v8277;

    // 0x1806a6d63: mov rsi, rax
    rsi = v8184;

    // 0x1806a6d66: mov rdi, rax
    rdi = v8184;

    // 0x1806a6d69: xor rsi, r8
    rsi = t201;

    // 0x1806a6d6c: imul rsi, r8
    rsi = t202;

    // 0x1806a6d70: mov rcx, rsi
    rcx = v8305;

    // 0x1806a6d73: shr rcx, 0x3c
    rcx = t203;

    // 0x1806a6d77: mov r11, rsi
    r11 = v8305;

    // 0x1806a6d7a: shr r11, 0x20
    r11 = t204;

    // 0x1806a6d7e: shr r11, cl
    r11 = t205;

    // 0x1806a6d81: xor r11, rsi
    r11 = t206;

    // 0x1806a6d84: imul r11, r8
    r11 = t207;

    // 0x1806a6d88: mov eax, ebx
    rax = t208;

    // 0x1806a6d8a: and al, r13b
    rax = t209;

    // 0x1806a6d8d: and al, r9b
    rax = t210;

    // 0x1806a6d90: xor r11, rdx
    r11 = t211;

    // 0x1806a6da5: setne r8b
    r8 = t212;

    // 0x1806a6db0: sete sil
    rsi = t213;

    // 0x1806a6db4: mov ebx, esi
    rbx = t214;

    // 0x1806a6dc3: mov r13, rdi
    r13 = v8296;

    // 0x1806a6dc6: xor r13, rsi
    r13 = t215;

    // 0x1806a6dc9: imul r13, rsi
    r13 = t216;

    // 0x1806a6dcd: mov rcx, r13
    rcx = v8429;

    // 0x1806a6dd0: shr rcx, 0x3c
    rcx = t217;

    // 0x1806a6dd4: mov rdi, r13
    rdi = v8429;

    // 0x1806a6dd7: shr rdi, 0x20
    rdi = t218;

    // 0x1806a6ddb: shr rdi, cl
    rdi = t219;

    // 0x1806a6de8: mov r8, qword ptr [rbp - 0x48]
    r8 = v7328;

    // 0x1806a6df0: xor rdi, r13
    rdi = t220;

    // 0x1806a6df3: imul rdi, rsi
    rdi = t221;

    // 0x1806a6df7: xor rdi, rdx
    rdi = t222;

    // 0x1806a6dfe: mov rcx, rdi
    rcx = v8483;

    // 0x1806a6e08: sub rcx, r10
    rcx = t223;

    // 0x1806a6e0b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8122;

    // 0x1806a6e0f: sub rcx, rdi
    rcx = t224;

    // 0x1806a6e1c: add r9, rcx
    r9 = t225;

    // 0x1806a6e1f: movzx eax, al
    rax = t226;

    // 0x1806a6e22: and eax, ebx
    rax = t227;

    // 0x1806a6e24: mov r8, rax
    r8 = v8547;

    // 0x1806a6e31: mov rsi, r11
    rsi = v8470;

    // 0x1806a6e34: xor rsi, rdx
    rsi = v8556;

    // 0x1806a6e3b: mov rcx, rsi
    rcx = v8567;

    // 0x1806a6e42: mov rax, rsi
    rax = v8567;

    // 0x1806a6e4c: mov rcx, r9
    rcx = v8534;

    // 0x1806a6e4f: imul rcx, r8
    rcx = t228;

    // 0x1806a6e5a: mov r9, r8
    r9 = v8554;

    // 0x1806a6e5d: lea r8, [rdi + rcx]
    r8 = t229;

    // 0x1806a6e68: lea rcx, [r10 + r8]
    rcx = t230;

    // 0x1806a6e76: sub r8, rcx
    r8 = t231;

    // 0x1806a6e8a: mov r10, r11
    r10 = v8470;

    // 0x1806a6e8d: xor r10, rsi
    r10 = v8651;

    // 0x1806a6e94: mov rcx, r10
    rcx = v8662;

    // 0x1806a6e9b: mov rdi, r10
    rdi = v8662;

    // 0x1806a6ec6: mov r10, r11
    r10 = v8470;

    // 0x1806a6ec9: xor r10, rax
    r10 = v8718;

    // 0x1806a6ed0: mov rcx, r10
    rcx = v8729;

    // 0x1806a6ed7: mov r13, r10
    r13 = v8729;

    // 0x1806a6efb: mov r15, qword ptr [rbp - 0x90]
    r15 = v6940;

    // 0x1806a6f0c: imul r8, rcx
    r8 = v8632;

    // 0x1806a6f20: mov r10, r11
    r10 = v8470;

    // 0x1806a6f23: xor r10, rsi
    r10 = v8822;

    // 0x1806a6f2a: mov rcx, r10
    rcx = v8833;

    // 0x1806a6f31: mov r13, r10
    r13 = v8833;

    // 0x1806a6f62: mov r10, rcx
    r10 = v8903;

    // 0x1806a6f65: mov al, byte ptr [rbp - 1]
    rax = t232;

    // 0x1806a6f68: and al, byte ptr [rbp - 0xa8]
    rax = t233;

    // 0x1806a6f6e: movzx eax, al
    rax = t234;

    // 0x1806a6f71: and eax, dword ptr [rbp - 0x38]
    rax = t235;

    // 0x1806a6f74: or rax, qword ptr [rbp - 0xd0]
    rax = v8926;

    // 0x1806a6f82: or eax, dword ptr [rbp - 0x70]
    rax = t235;

    // 0x1806a6f85: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5997;

    // 0x1806a6f8c: or ecx, eax
    rcx = t235;

    // 0x1806a6f8e: mov rax, qword ptr [rbp - 0x150]
    rax = v5501;

    // 0x1806a6f99: mov rsi, r12
    rsi = v8078;

    // 0x1806a6fa9: and eax, ecx
    rax = t236;

    // 0x1806a6fab: mov cl, byte ptr [rbp - 3]
    rcx = t237;

    // 0x1806a6fae: or cl, r13b
    rcx = t238;

    // 0x1806a6fb1: mov r12, r9
    r12 = v8613;

    // 0x1806a6fb4: or eax, r12d
    rax = t239;

    // 0x1806a6fbb: and r13d, eax
    r13 = t240;

    // 0x1806a6fbe: and r13d, 1
    r13 = t241;

    // 0x1806a6fc2: or r13d, r10d
    r13 = t241;

    // 0x1806a6fc5: mov rax, qword ptr [rbp - 0x78]
    rax = v5789;

    // 0x1806a6fc9: sub rax, r11
    rax = v9064;

    // 0x1806a6fd0: add rax, r11
    rax = v8470;

    // 0x1806a6fe1: xor r11, rdx
    r11 = v9097;

    // 0x1806a6fe8: mov rcx, r11
    rcx = v9106;

    // 0x1806a6fef: mov r15, r11
    r15 = v9106;

    // 0x1806a7003: mov rax, r15
    rax = v9146;

    // 0x1806a7006: sub rax, qword ptr [rbp - 0x108]
    rax = t242;

    // 0x1806a700d: sub rax, qword ptr [rbp - 0x18]
    rax = t243;

    // 0x1806a7011: sub rax, qword ptr [rbp - 0x110]
    rax = t244;

    // 0x1806a7018: sub rax, r8
    rax = t245;

    // 0x1806a7025: add rdx, rax
    rdx = t246;

    // 0x1806a7028: add r14, qword ptr [rbp - 0x40]
    r14 = t247;

    // 0x1806a702c: add r14, qword ptr [rbp - 0x128]
    r14 = t248;

    // 0x1806a7033: add r14, qword ptr [rbp - 0x118]
    r14 = t249;

    // 0x1806a703a: add r14, r8
    r14 = t250;

    // 0x1806a7047: add rbx, r14
    rbx = t251;

    // 0x1806a704a: mov r8, r10
    r8 = v8910;

    // 0x1806a7058: add rbx, rdx
    rbx = v9231;

    // 0x1806a706c: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5724;

    // 0x1806a7073: sub rcx, rax
    rcx = t252;

    // 0x1806a7080: add rdi, rcx
    rdi = t253;

    // 0x1806a7090: mov rax, qword ptr [rbp - 0x10]
    rax = v8796;

    // 0x1806a7094: or r8, rax
    r8 = v9314;

    // 0x1806a7097: mov r10, qword ptr [rbp - 0x20]
    r10 = v8109;

    // 0x1806a709b: mov r11, qword ptr [rbp - 0x100]
    r11 = v8933;

    // 0x1806a70a2: or r11, r10
    r11 = t254;

    // 0x1806a70a5: mov rdx, r11
    rdx = v9327;

    // 0x1806a70a8: or rdx, r12
    rdx = t255;

    // 0x1806a70ab: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6116;

    // 0x1806a70af: or rdx, rcx
    rdx = v9336;

    // 0x1806a70b2: mov r14, qword ptr [rbp - 0x60]
    r14 = v5997;

    // 0x1806a70b6: or rdx, r14
    rdx = v9345;

    // 0x1806a70b9: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6218;

    // 0x1806a70bd: or rdx, rsi
    rdx = v9354;

    // 0x1806a70c0: or rdx, r8
    rdx = t256;

    // 0x1806a70c3: imul rdi, rdx
    rdi = t257;

    // 0x1806a70c7: add r9, rdi
    r9 = t258;

    // 0x1806a70ca: mov rax, qword ptr [rbp - 0xa0]
    rax = v5392;

    // 0x1806a70d8: mov r9, rax
    r9 = v9389;

    // 0x1806a70db: mov rax, qword ptr [rbp - 0xb0]
    rax = v5750;

    // 0x1806a70e2: mov rdi, qword ptr [rbp - 0x140]
    rdi = v7010;

    // 0x1806a70e9: sub rax, rdi
    rax = v9415;

    // 0x1806a70ec: imul rax, r13
    rax = t259;

    // 0x1806a70f0: add rax, rdi
    rax = v9427;

    // 0x1806a70f7: mov rax, qword ptr [rbp - 0x170]
    rax = v5763;

    // 0x1806a70fe: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5843;

    // 0x1806a7105: sub rdi, rax
    rdi = t260;

    // 0x1806a7108: imul rdi, qword ptr [rbp - 0x88]
    rdi = v9454;

    // 0x1806a7110: mov r13, qword ptr [rbp - 0x148]
    r13 = v6304;

    // 0x1806a7117: sub r13, rax
    r13 = t261;

    // 0x1806a711a: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v5429;

    // 0x1806a7121: add r13, rbx
    r13 = t262;

    // 0x1806a7124: sub r13, rdi
    r13 = t263;

    // 0x1806a7127: imul r13, qword ptr [rbp - 0x30]
    r13 = t264;

    // 0x1806a712c: add r13, rdi
    r13 = t265;

    // 0x1806a712f: add rax, r13
    rax = t266;

    // 0x1806a7132: mov rdi, rax
    rdi = v9506;

    // 0x1806a7135: mov rax, r10
    rax = v9323;

    // 0x1806a7138: or rax, r12
    rax = t267;

    // 0x1806a713b: or rax, r8
    rax = t268;

    // 0x1806a713e: neg r13
    r13 = t269;

    // 0x1806a7141: imul r13, rax
    r13 = t270;

    // 0x1806a7145: add r13, rdi
    r13 = t271;

    // 0x1806a714f: or r11, rcx
    r11 = v9327;

    // 0x1806a7152: mov rax, r14
    rax = v9352;

    // 0x1806a7155: or rax, rsi
    rax = v9361;

    // 0x1806a7158: or rax, r11
    rax = v9563;

    // 0x1806a7165: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5776;

    // 0x1806a716c: imul rsi, rdi
    rsi = t272;

    // 0x1806a7170: mov r14, qword ptr [rbp - 0x158]
    r14 = v5476;

    // 0x1806a7177: add rdi, r14
    rdi = t273;

    // 0x1806a717a: add rsi, r14
    rsi = t274;

    // 0x1806a717d: imul rax, rdi
    rax = t275;

    // 0x1806a7181: sub rsi, rax
    rsi = t276;

    // 0x1806a7184: imul rsi, r12
    rsi = t277;

    // 0x1806a7188: mov r13, r12
    r13 = v9029;

    // 0x1806a718b: sub rdi, rax
    rdi = t278;

    // 0x1806a718e: sub rdi, rsi
    rdi = t279;

    // 0x1806a7191: mov r14, qword ptr [rbp - 0x178]
    r14 = v5608;

    // 0x1806a7198: add rax, r14
    rax = t280;

    // 0x1806a719b: add rax, rsi
    rax = t281;

    // 0x1806a719e: imul rdi, r8
    rdi = v9638;

    // 0x1806a71a2: add rax, rdi
    rax = t282;

    // 0x1806a71ac: mov rcx, qword ptr [rbp - 0x120]
    rcx = v8393;

    // 0x1806a71b3: or rcx, qword ptr [rbp - 0x28]
    rcx = t283;

    // 0x1806a71b7: mov rax, qword ptr [rbp - 0x130]
    rax = v8264;

    // 0x1806a71be: or rax, rcx
    rax = t284;

    // 0x1806a71c1: or rax, r8
    rax = t285;

    // 0x1806a71c4: mov rcx, rax
    rcx = v9705;

    // 0x1806a71d1: imul rax, rcx
    rax = t286;

    // 0x1806a71df: add rsi, rax
    rsi = t287;

    // 0x1806a71e2: imul rsi, rbx
    rsi = t288;

    // 0x1806a71ed: imul rdx, qword ptr [rbp - 0x168]
    rdx = t289;

    // 0x1806a71f5: add rdx, r14
    rdx = t290;

    // 0x1806a71ff: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9078;

    // 0x1806a720a: mov rdx, r12
    rdx = v9029;

    // 0x1806a720d: mov r8, qword ptr [rbp - 0x180]
    r8 = v5802;

    // 0x1806a7214: imul rdx, r8
    rdx = t291;

    // 0x1806a7222: imul rax, rdx
    rax = t292;

    // 0x1806a7230: imul rdi, rdx
    rdi = t293;

    // 0x1806a7234: add rax, r8
    rax = t294;

    // 0x1806a7241: imul rdx, r8
    rdx = t295;

    // 0x1806a724f: imul rsi, r8
    rsi = t296;

    // 0x1806a7253: add rdx, rdi
    rdx = t297;

    // 0x1806a7256: add rsi, rdi
    rsi = t298;

    // 0x1806a7259: imul rdx, qword ptr [rbp - 0x10]
    rdx = v9821;

    // 0x1806a725e: add rax, rdx
    rax = t299;

    // 0x1806a7261: sub rsi, rdx
    rsi = t300;

    // 0x1806a7264: mov r9, qword ptr [rbp - 0xf8]
    r9 = v8910;

    // 0x1806a726f: add rsi, rax
    rsi = v9841;

    // 0x1806a727c: mov r14, qword ptr [rbp - 0x188]
    r14 = v5828;

    // 0x1806a728b: mov r8, qword ptr [rbp - 0x190]
    r8 = v5815;

    // 0x1806a7295: mov eax, dword ptr [rbp - 0x38]
    rax = t301;

    // 0x1806a7298: and al, byte ptr [rbp - 1]
    rax = t302;

    // 0x1806a729b: movzx eax, al
    rax = t303;

    // 0x1806a729e: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v7711;

    // 0x1806a72a5: and edi, eax
    rdi = t304;

    // 0x1806a72a7: mov ebx, dword ptr [rbp - 0x7c]
    rbx = t305;

    // 0x1806a72aa: and bl, byte ptr [rbp - 2]
    rbx = t306;

    // 0x1806a72ad: mov r10, qword ptr [rbp - 0x50]
    r10 = v5455;

    // 0x1806a72b7: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6940;

    // 0x1806a72c0: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5531;

    // 0x1806a72c6: and bl, dl
    rbx = t307;

    // 0x1806a72c8: movzx edx, bl
    rdx = t308;

    // 0x1806a72cb: mov rbx, qword ptr [rbp - 0x138]
    rbx = v8277;

    // 0x1806a72d2: and ebx, edx
    rbx = t309;

    // 0x1806a72d4: or rcx, qword ptr [rbp - 0xd0]
    rcx = v9944;

    // 0x1806a72de: or rcx, rdi
    rcx = t310;

    // 0x1806a72e1: or rcx, rbx
    rcx = t311;

    // 0x1806a72e4: or rcx, qword ptr [rbp - 0x60]
    rcx = v10002;

    // 0x1806a72e8: mov rax, qword ptr [rbp - 0x68]
    rax = v6218;

    // 0x1806a72ec: or rax, qword ptr [rbp - 0x70]
    rax = v6116;

    // 0x1806a72f0: or rax, rcx
    rax = v10009;

    // 0x1806a72f3: or rax, r9
    rax = v10025;

    // 0x1806a72f6: imul r8, rax
    r8 = t312;

    // 0x1806a72fa: mul r14
    rax = t313;
    rdx = t314;

    // 0x1806a72fd: add rdx, r8
    rdx = t315;

    // 0x1806a7300: add rax, r12
    rax = t316;

    // 0x1806a7303: adc rdx, r11
    rdx = t317;

    // 0x1806a7306: mov r12, qword ptr [rbp - 0xa0]
    r12 = v5392;

    // 0x1806a7332: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5698;

    // 0x1806a7349: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7565;

    // 0x1806a7350: imul rdx, rcx
    rdx = v10128;

    // 0x1806a7364: add rsi, qword ptr [rbp - 0x48]
    rsi = t318;

    // 0x1806a7368: imul rsi, r13
    rsi = t319;

    // 0x1806a736c: sub rdi, rsi
    rdi = t320;

    // 0x1806a736f: mov r8, rdi
    r8 = v10172;

    // 0x1806a737c: add rdi, r8
    rdi = t321;

    // 0x1806a737f: add rdi, r15
    rdi = t322;

    // 0x1806a7385: add rdx, rsi
    rdx = t323;

    // 0x1806a7392: add rax, rdx
    rax = t324;

    // 0x1806a7399: mov rbx, r9
    rbx = v9857;

    // 0x1806a739c: add rax, rdi
    rax = v10218;

    // 0x1806a73b1: mov r11, qword ptr [rbp - 0xc0]
    r11 = v5737;

    // 0x1806a73bb: add rax, qword ptr [rbp - 0x40]
    rax = t325;

    // 0x1806a73d1: mov rdx, rcx
    rdx = v10136;

    // 0x1806a73d4: imul rax, rcx
    rax = v10282;

    // 0x1806a73e2: imul rdx, rcx
    rdx = v10290;

    // 0x1806a73e6: mov rcx, rdx
    rcx = v10292;

    // 0x1806a73f6: imul rdx, qword ptr [rbp - 0x30]
    rdx = t326;

    // 0x1806a73fb: sub rcx, rdx
    rcx = t327;

    // 0x1806a7408: add rsi, rcx
    rsi = t328;

    // 0x1806a740b: imul rsi, qword ptr [rbp - 0x20]
    rsi = v10322;

    // 0x1806a7410: sub rcx, rsi
    rcx = t329;

    // 0x1806a741d: lea r8, [rcx + rdi]
    r8 = t330;

    // 0x1806a7421: imul r8, r13
    r8 = t331;

    // 0x1806a7425: sub rcx, r8
    rcx = t332;

    // 0x1806a7432: add r9, rcx
    r9 = t333;

    // 0x1806a7435: imul r9, qword ptr [rbp - 0x10]
    r9 = v10360;

    // 0x1806a743a: sub rcx, r9
    rcx = t334;

    // 0x1806a743d: add rcx, rdi
    rcx = t335;

    // 0x1806a7447: add rax, rdx
    rax = t336;

    // 0x1806a744a: add rax, rsi
    rax = t337;

    // 0x1806a744d: add rax, r8
    rax = t338;

    // 0x1806a7450: add rax, r9
    rax = t339;

    // 0x1806a7453: add rax, rcx
    rax = v10424;

    // 0x1806a7456: add rax, qword ptr [rbp - 0x18]
    rax = t340;

    // 0x1806a7464: add rcx, rax
    rcx = t341;

    // 0x1806a746e: pop rbp
    rbp = v5402;

    // 0x1803c9d90: mov rsp, r12
    rsp = v10072;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9381;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9431;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9544;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9668;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9749;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9768;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9863;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t342;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803c9da0: call qword ptr [rax + 0x10]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t343;
    *(uint8_t*)0x7fff001fee4e = t344;
    *(uint8_t*)0x7fff001fee4d = t345;
    *(uint8_t*)0x7fff001fee4c = t346;
    *(uint8_t*)0x7fff001fee4b = t347;
    *(uint8_t*)0x7fff001fee4a = t348;
    *(uint8_t*)0x7fff001fee49 = t349;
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
    *(uint8_t*)0x7fff001fee7f = t350;
    *(uint8_t*)0x7fff001fee7e = t351;
    *(uint8_t*)0x7fff001fee7d = t352;
    *(uint8_t*)0x7fff001fee7c = t353;
    *(uint8_t*)0x7fff001fee7b = t354;
    *(uint8_t*)0x7fff001fee7a = t355;
    *(uint8_t*)0x7fff001fee79 = t356;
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
    *(uint8_t*)0x7fff001fee27 = t357;
    *(uint8_t*)0x7fff001fee26 = t358;
    *(uint8_t*)0x7fff001fee25 = t359;
    *(uint8_t*)0x7fff001fee24 = t360;
    *(uint8_t*)0x7fff001fee23 = t361;
    *(uint8_t*)0x7fff001fee22 = t362;
    *(uint8_t*)0x7fff001fee21 = t363;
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
    *(uint8_t*)0x7fff001feebf = t364;
    *(uint8_t*)0x7fff001feebe = t365;
    *(uint8_t*)0x7fff001feebd = t366;
    *(uint8_t*)0x7fff001feebc = t367;
    *(uint8_t*)0x7fff001feebb = t368;
    *(uint8_t*)0x7fff001feeba = t369;
    *(uint8_t*)0x7fff001feeb9 = t370;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t371;
    *(uint8_t*)0x7fff001feec6 = t372;
    *(uint8_t*)0x7fff001feec5 = t373;
    *(uint8_t*)0x7fff001feec4 = t374;
    *(uint8_t*)0x7fff001feec3 = t375;
    *(uint8_t*)0x7fff001feec2 = t376;
    *(uint8_t*)0x7fff001feec1 = t377;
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
    *(uint8_t*)0x7fff001feee7 = t378;
    *(uint8_t*)0x7fff001feee6 = t379;
    *(uint8_t*)0x7fff001feee5 = t380;
    *(uint8_t*)0x7fff001feee4 = t381;
    *(uint8_t*)0x7fff001feee3 = t382;
    *(uint8_t*)0x7fff001feee2 = t383;
    *(uint8_t*)0x7fff001feee1 = t384;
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
    *(uint8_t*)0x7fff001feeff = t385;
    *(uint8_t*)0x7fff001feefe = t386;
    *(uint8_t*)0x7fff001feefd = t387;
    *(uint8_t*)0x7fff001feefc = t388;
    *(uint8_t*)0x7fff001feefb = t389;
    *(uint8_t*)0x7fff001feefa = t390;
    *(uint8_t*)0x7fff001feef9 = t391;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t392;
    *(uint8_t*)0x7fff001fef0e = t393;
    *(uint8_t*)0x7fff001fef0d = t394;
    *(uint8_t*)0x7fff001fef0c = t395;
    *(uint8_t*)0x7fff001fef0b = t396;
    *(uint8_t*)0x7fff001fef0a = t397;
    *(uint8_t*)0x7fff001fef09 = t398;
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
    *(uint8_t*)0x7fff001fef37 = t399;
    *(uint8_t*)0x7fff001fef36 = t400;
    *(uint8_t*)0x7fff001fef35 = t401;
    *(uint8_t*)0x7fff001fef34 = t402;
    *(uint8_t*)0x7fff001fef33 = t403;
    *(uint8_t*)0x7fff001fef32 = t404;
    *(uint8_t*)0x7fff001fef31 = t405;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t406;
    *(uint8_t*)0x7fff001fef66 = t407;
    *(uint8_t*)0x7fff001fef65 = t408;
    *(uint8_t*)0x7fff001fef64 = t409;
    *(uint8_t*)0x7fff001fef63 = t410;
    *(uint8_t*)0x7fff001fef62 = t411;
    *(uint8_t*)0x7fff001fef61 = t412;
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
    *(uint8_t*)0x7fff001fef7f = t413;
    *(uint8_t*)0x7fff001fef7e = t414;
    *(uint8_t*)0x7fff001fef7d = t415;
    *(uint8_t*)0x7fff001fef7c = t416;
    *(uint8_t*)0x7fff001fef7b = t417;
    *(uint8_t*)0x7fff001fef7a = t418;
    *(uint8_t*)0x7fff001fef79 = t419;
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
    *(uint8_t*)0x7fff001fefbf = t420;
    *(uint8_t*)0x7fff001fefbe = t421;
    *(uint8_t*)0x7fff001fefbd = t422;
    *(uint8_t*)0x7fff001fefbc = t423;
    *(uint8_t*)0x7fff001fefbb = t424;
    *(uint8_t*)0x7fff001fefba = t425;
    *(uint8_t*)0x7fff001fefb9 = t426;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x18039ef8b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c469c9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c469da: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180bd3732: push rbp
    *(uint8_t*)0x7fff001fee37 = t420;
    *(uint8_t*)0x7fff001fee36 = t421;
    *(uint8_t*)0x7fff001fee35 = t422;
    *(uint8_t*)0x7fff001fee34 = t423;
    *(uint8_t*)0x7fff001fee33 = t424;
    *(uint8_t*)0x7fff001fee32 = t425;
    *(uint8_t*)0x7fff001fee31 = t426;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180bd373d: movzx eax, byte ptr [r12 + 0xf0]
    *(bytes<0>*)<sym> = t427;

    // 0x180bd3762: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xffc0b2e430a1b55d;

    // 0x180bd3769: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v2816;

    // 0x180bd377d: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xffc0b2e430a1b55e;

    // 0x180bd37bb: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xb3edc05dbac09c26;

    // 0x180bd37c5: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2906;

    // 0x180bd38d1: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3208;

    // 0x180bd38ff: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3278;

    // 0x180bd3917: add esi, edx
    *(bytes<0>*)<sym> = t428;

    // 0x180bd3919: add esi, 0x55164a00
    *(bytes<0>*)<sym> = t429;

    // 0x180bd391f: imul esi, eax
    *(bytes<0>*)<sym> = t430;

    // 0x180bd3922: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t431;
    *(uint8_t*)0x7fff001fedae = t432;
    *(uint8_t*)0x7fff001fedad = t433;
    *(uint8_t*)0x7fff001fedac = t434;
    *(uint8_t*)0x7fff001fedab = t435;
    *(uint8_t*)0x7fff001fedaa = t436;
    *(uint8_t*)0x7fff001feda9 = t437;
    *(uint64_t*)0x7fff001feda8 = v3330;

    // 0x180bd393a: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x180bd3946: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t438;
    *(uint8_t*)0x7fff001fed9e = t439;
    *(uint8_t*)0x7fff001fed9d = t440;
    *(uint8_t*)0x7fff001fed9c = t441;
    *(uint8_t*)0x7fff001fed9b = t442;
    *(uint8_t*)0x7fff001fed9a = t443;
    *(uint8_t*)0x7fff001fed99 = t444;
    *(uint64_t*)0x7fff001fed98 = v3364;

    // 0x180bd3952: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t445;
    *(uint8_t*)0x7fff001fedce = t446;
    *(uint8_t*)0x7fff001fedcd = t447;
    *(uint8_t*)0x7fff001fedcc = t448;
    *(uint8_t*)0x7fff001fedcb = t449;
    *(uint8_t*)0x7fff001fedca = t450;
    *(uint8_t*)0x7fff001fedc9 = t451;
    *(uint64_t*)0x7fff001fedc8 = v3383;

    // 0x180bd395b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3396;

    // 0x180bd3964: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t452;
    *(uint8_t*)0x7fff001fedbe = t453;
    *(uint8_t*)0x7fff001fedbd = t454;
    *(uint8_t*)0x7fff001fedbc = t455;
    *(uint8_t*)0x7fff001fedbb = t456;
    *(uint8_t*)0x7fff001fedba = t457;
    *(uint8_t*)0x7fff001fedb9 = t458;
    *(uint64_t*)0x7fff001fedb8 = v3409;

    // 0x180bd3970: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t459;
    *(uint8_t*)0x7fff001feda6 = t460;
    *(uint8_t*)0x7fff001feda5 = t461;
    *(uint8_t*)0x7fff001feda4 = t462;
    *(uint8_t*)0x7fff001feda3 = t463;
    *(uint8_t*)0x7fff001feda2 = t464;
    *(uint8_t*)0x7fff001feda1 = t465;
    *(uint64_t*)0x7fff001feda0 = v3422;

    // 0x180bd3a6d: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3702;

    // 0x180bd3ab6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x442ce95761afb901;

    // 0x180bd3b50: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3968;

    // 0x180bd3b6b: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4008;

    // 0x180bd3b76: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v2797;

    // 0x180bd3b7d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4043;

    // 0x180bd3bab: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3819;

    // 0x180bd3be1: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4166;

    // 0x180bd3bf7: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4190;

    // 0x180bd3d11: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4524;

    // 0x180bd3d5e: cmp r14, rax
    *(bytes<0>*)<sym> = 0x34106b170dcbfcd5;

    // 0x180bd3e49: mov qword ptr [r14], r13
    *(uint64_t*)0x7fff001fee40 = v4775;

    // 0x180bd3e4c: mov qword ptr [r14 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t466;
    *(uint8_t*)0x7fff001fee7e = t467;
    *(uint8_t*)0x7fff001fee7d = t468;
    *(uint8_t*)0x7fff001fee7c = t469;
    *(uint8_t*)0x7fff001fee7b = t470;
    *(uint8_t*)0x7fff001fee7a = t471;
    *(uint8_t*)0x7fff001fee79 = t472;
    *(uint64_t*)0x7fff001fee78 = v4866;

    // 0x180bd3e68: mov qword ptr [r14 + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t473;
    *(uint8_t*)0x7fff001feebe = t474;
    *(uint8_t*)0x7fff001feebd = t475;
    *(uint8_t*)0x7fff001feebc = t476;
    *(uint8_t*)0x7fff001feebb = t477;
    *(uint8_t*)0x7fff001feeba = t478;
    *(uint8_t*)0x7fff001feeb9 = t479;
    *(uint64_t*)0x7fff001feeb8 = v4959;

    // 0x180bd3ea8: mov qword ptr [r14 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t480;
    *(uint8_t*)0x7fff001feec6 = t481;
    *(uint8_t*)0x7fff001feec5 = t482;
    *(uint8_t*)0x7fff001feec4 = t483;
    *(uint8_t*)0x7fff001feec3 = t484;
    *(uint8_t*)0x7fff001feec2 = t485;
    *(uint8_t*)0x7fff001feec1 = t486;
    *(uint64_t*)0x7fff001feec0 = v5029;

    // 0x180bd3ebd: mov qword ptr [r14 + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v5062;

    // 0x180bd3f37: mov qword ptr [r14 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t487;
    *(uint8_t*)0x7fff001fefbe = t488;
    *(uint8_t*)0x7fff001fefbd = t489;
    *(uint8_t*)0x7fff001fefbc = t490;
    *(uint8_t*)0x7fff001fefbb = t491;
    *(uint8_t*)0x7fff001fefba = t492;
    *(uint8_t*)0x7fff001fefb9 = t493;
    *(uint64_t*)0x7fff001fefb8 = v5172;

    // 0x180bd3f77: mov qword ptr [r14 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v5245;

    // 0x1806a63be: push rbp
    *(uint8_t*)0x7fff001fee37 = t494;
    *(uint8_t*)0x7fff001fee36 = t495;
    *(uint8_t*)0x7fff001fee35 = t496;
    *(uint8_t*)0x7fff001fee34 = t497;
    *(uint8_t*)0x7fff001fee33 = t498;
    *(uint8_t*)0x7fff001fee32 = t499;
    *(uint8_t*)0x7fff001fee31 = t500;
    *(uint64_t*)0x7fff001fee30 = v5402;

    // 0x1806a63d1: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v5429;

    // 0x1806a63e0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t501;
    *(uint8_t*)0x7fff001fedfe = t502;
    *(uint8_t*)0x7fff001fedfd = t503;
    *(uint8_t*)0x7fff001fedfc = t504;
    *(uint8_t*)0x7fff001fedfb = t505;
    *(uint8_t*)0x7fff001fedfa = t506;
    *(uint8_t*)0x7fff001fedf9 = t507;
    *(uint64_t*)0x7fff001fedf8 = v5442;

    // 0x1806a6415: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x938a6f67d550df71;

    // 0x1806a641c: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5501;

    // 0x1806a642f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x938a6f67d550df72;

    // 0x1806a6439: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5531;

    // 0x1806a6449: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb2cfb7a6af0887f6;

    // 0x1806a6450: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5563;

    // 0x1806a6461: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb2cfb7a6af0887f5;

    // 0x1806a6468: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5593;

    // 0x1806a647f: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t508;
    *(uint8_t*)0x7fff001fecbe = t509;
    *(uint8_t*)0x7fff001fecbd = t510;
    *(uint8_t*)0x7fff001fecbc = t511;
    *(uint8_t*)0x7fff001fecbb = t512;
    *(uint8_t*)0x7fff001fecba = t513;
    *(uint8_t*)0x7fff001fecb9 = t514;
    *(uint64_t*)0x7fff001fecb8 = v5608;

    // 0x1806a64ba: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t515;
    *(uint8_t*)0x7fff001fecde = t516;
    *(uint8_t*)0x7fff001fecdd = t517;
    *(uint8_t*)0x7fff001fecdc = t518;
    *(uint8_t*)0x7fff001fecdb = t519;
    *(uint8_t*)0x7fff001fecda = t520;
    *(uint8_t*)0x7fff001fecd9 = t521;
    *(uint64_t*)0x7fff001fecd8 = v5476;

    // 0x1806a64c9: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xf6;
    *(uint8_t*)0x7fff001fed5e = 0x2d;
    *(uint8_t*)0x7fff001fed5d = 0x21;
    *(uint8_t*)0x7fff001fed5c = 0xb4;
    *(uint8_t*)0x7fff001fed5b = 0xba;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xba;
    *(uint64_t*)0x7fff001fed58 = v5698;

    // 0x1806a64d5: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t522;
    *(uint8_t*)0x7fff001fee06 = t523;
    *(uint8_t*)0x7fff001fee05 = t524;
    *(uint8_t*)0x7fff001fee04 = t525;
    *(uint8_t*)0x7fff001fee03 = t526;
    *(uint8_t*)0x7fff001fee02 = t527;
    *(uint8_t*)0x7fff001fee01 = t528;
    *(uint64_t*)0x7fff001fee00 = v5711;

    // 0x1806a64de: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t529;
    *(uint8_t*)0x7fff001fecd6 = t530;
    *(uint8_t*)0x7fff001fecd5 = t531;
    *(uint8_t*)0x7fff001fecd4 = t532;
    *(uint8_t*)0x7fff001fecd3 = t533;
    *(uint8_t*)0x7fff001fecd2 = t534;
    *(uint8_t*)0x7fff001fecd1 = t535;
    *(uint64_t*)0x7fff001fecd0 = v5724;

    // 0x1806a64ea: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x7f;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xb6;
    *(uint64_t*)0x7fff001fed70 = v5737;

    // 0x1806a64f6: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t536;
    *(uint8_t*)0x7fff001fed86 = t537;
    *(uint8_t*)0x7fff001fed85 = t538;
    *(uint8_t*)0x7fff001fed84 = t539;
    *(uint8_t*)0x7fff001fed83 = t540;
    *(uint8_t*)0x7fff001fed82 = t541;
    *(uint8_t*)0x7fff001fed81 = t542;
    *(uint64_t*)0x7fff001fed80 = v5750;

    // 0x1806a6505: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t543;
    *(uint8_t*)0x7fff001fecc6 = t544;
    *(uint8_t*)0x7fff001fecc5 = t545;
    *(uint8_t*)0x7fff001fecc4 = t546;
    *(uint8_t*)0x7fff001fecc3 = t547;
    *(uint8_t*)0x7fff001fecc2 = t548;
    *(uint8_t*)0x7fff001fecc1 = t549;
    *(uint64_t*)0x7fff001fecc0 = v5763;

    // 0x1806a6514: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t550;
    *(uint8_t*)0x7fff001fed9e = t551;
    *(uint8_t*)0x7fff001fed9d = t552;
    *(uint8_t*)0x7fff001fed9c = t553;
    *(uint8_t*)0x7fff001fed9b = t554;
    *(uint8_t*)0x7fff001fed9a = t555;
    *(uint8_t*)0x7fff001fed99 = t556;
    *(uint64_t*)0x7fff001fed98 = v5776;

    // 0x1806a6523: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v5789;

    // 0x1806a652f: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t557;
    *(uint8_t*)0x7fff001fecb6 = t558;
    *(uint8_t*)0x7fff001fecb5 = t559;
    *(uint8_t*)0x7fff001fecb4 = t560;
    *(uint8_t*)0x7fff001fecb3 = t561;
    *(uint8_t*)0x7fff001fecb2 = t562;
    *(uint8_t*)0x7fff001fecb1 = t563;
    *(uint64_t*)0x7fff001fecb0 = v5802;

    // 0x1806a653e: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5815;

    // 0x1806a654d: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v5828;

    // 0x1806a65bb: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t564;
    *(uint8_t*)0x7fff001fecce = t565;
    *(uint8_t*)0x7fff001feccd = t566;
    *(uint8_t*)0x7fff001feccc = t567;
    *(uint8_t*)0x7fff001feccb = t568;
    *(uint8_t*)0x7fff001fecca = t569;
    *(uint8_t*)0x7fff001fecc9 = t570;
    *(uint64_t*)0x7fff001fecc8 = v5947;

    // 0x1806a65d3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806a65da: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5997;

    // 0x1806a65eb: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5843;

    // 0x1806a6617: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5943;

    // 0x1806a662a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806a6631: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6116;

    // 0x1806a665e: mov dword ptr [rbp - 0x40], r8d
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x1806a6678: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806a667e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6218;

    // 0x1806a668a: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x1806a66d5: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x92;
    *(uint8_t*)0x7fff001fecee = 0xa3;
    *(uint8_t*)0x7fff001feced = 0x34;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x69;
    *(uint8_t*)0x7fff001fecea = 0x79;
    *(uint8_t*)0x7fff001fece9 = 0xb;
    *(uint64_t*)0x7fff001fece8 = v6304;

    // 0x1806a66f1: mov qword ptr [rbx + r10], r9
    *(uint64_t*)0x7fff001fed40 = v6291;

    // 0x1806a6755: mov dword ptr [r9 + r10], ebx
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1806a67a1: mov qword ptr [r9 + r10], rbx
    *(uint64_t*)0x7fff001fed40 = v6515;

    // 0x1806a67ed: mov qword ptr [r9 + r10], rbx
    *(uint64_t*)0x7fff001fed40 = v6598;

    // 0x1806a685a: movdqu xmmword ptr [rcx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint8_t*)0x7fff001fed47 = 0xa5;
    *(uint8_t*)0x7fff001fed46 = 0x60;
    *(uint8_t*)0x7fff001fed45 = 0xd4;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x68;
    *(uint8_t*)0x7fff001fed42 = 0x9a;
    *(uint8_t*)0x7fff001fed41 = 0xec;
    *(uint128_t*)0x7fff001fed40 = 0xa560d401689aecd4;

    // 0x1806a6893: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0xe6;
    *(uint8_t*)0x7fff001fede6 = 0xc4;
    *(uint8_t*)0x7fff001fede5 = 0x8f;
    *(uint8_t*)0x7fff001fede4 = 0xdc;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0xaa;
    *(uint8_t*)0x7fff001fede1 = 0x6f;
    *(uint64_t*)0x7fff001fede0 = v5455;

    // 0x1806a68df: cmp r13, r9
    *(bytes<0>*)<sym> = 0x24126c84de75d25b;

    // 0x1806a68e2: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1806a68f3: cmp r13, r9
    *(bytes<0>*)<sym> = 0x24126c84de75d25c;

    // 0x1806a68fa: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6940;

    // 0x1806a693c: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v7010;

    // 0x1806a6a4f: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v7328;

    // 0x1806a6a98: cmp rbx, rcx
    *(bytes<0>*)<sym> = t571;

    // 0x1806a6a9f: and r9d, edi
    *(bytes<0>*)<sym> = t572;

    // 0x1806a6b02: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v5392;

    // 0x1806a6b10: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7565;

    // 0x1806a6b44: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = t573;

    // 0x1806a6b88: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7711;

    // 0x1806a6bcb: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t574;
    *(uint8_t*)0x7fff001fee2f = t574;

    // 0x1806a6bda: and eax, r10d
    *(bytes<0>*)<sym> = t575;

    // 0x1806a6bdd: and eax, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t576;

    // 0x1806a6c0c: and edi, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t577;

    // 0x1806a6c12: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t578;
    *(uint8_t*)0x7fff001fee06 = t579;
    *(uint8_t*)0x7fff001fee05 = t580;
    *(uint8_t*)0x7fff001fee04 = t581;
    *(uint8_t*)0x7fff001fee03 = t582;
    *(uint8_t*)0x7fff001fee02 = t583;
    *(uint8_t*)0x7fff001fee01 = t584;
    *(uint64_t*)0x7fff001fee00 = v7870;

    // 0x1806a6c2e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t585;
    *(uint8_t*)0x7fff001fedf6 = t586;
    *(uint8_t*)0x7fff001fedf5 = t587;
    *(uint8_t*)0x7fff001fedf4 = t588;
    *(uint8_t*)0x7fff001fedf3 = t589;
    *(uint8_t*)0x7fff001fedf2 = t590;
    *(uint8_t*)0x7fff001fedf1 = t591;
    *(uint64_t*)0x7fff001fedf0 = v7912;

    // 0x1806a6cab: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t592;
    *(uint8_t*)0x7fff001fed0e = t593;
    *(uint8_t*)0x7fff001fed0d = t594;
    *(uint8_t*)0x7fff001fed0c = t595;
    *(uint8_t*)0x7fff001fed0b = t596;
    *(uint8_t*)0x7fff001fed0a = t597;
    *(uint8_t*)0x7fff001fed09 = t598;
    *(uint64_t*)0x7fff001fed08 = v8063;

    // 0x1806a6cd3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8109;

    // 0x1806a6cdb: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t599;
    *(uint8_t*)0x7fff001fee1e = t600;
    *(uint8_t*)0x7fff001fee1d = t601;
    *(uint8_t*)0x7fff001fee1c = t602;
    *(uint8_t*)0x7fff001fee1b = t603;
    *(uint8_t*)0x7fff001fee1a = t604;
    *(uint8_t*)0x7fff001fee19 = t605;
    *(uint64_t*)0x7fff001fee18 = v8122;

    // 0x1806a6cee: cmp r11, rax
    *(bytes<0>*)<sym> = t606;

    // 0x1806a6cf4: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8161;

    // 0x1806a6cfb: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t607;
    *(uint8_t*)0x7fff001fee2e = t607;

    // 0x1806a6d3e: cmp r11, rsi
    *(bytes<0>*)<sym> = t608;

    // 0x1806a6d45: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8264;

    // 0x1806a6d52: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8277;

    // 0x1806a6d88: mov eax, ebx
    *(bytes<0>*)<sym> = t609;

    // 0x1806a6da2: cmp r11, rcx
    *(bytes<0>*)<sym> = t610;

    // 0x1806a6da9: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8393;

    // 0x1806a6db4: mov ebx, esi
    *(bytes<0>*)<sym> = t611;

    // 0x1806a6db6: mov dword ptr [rbp - 0x7c], esi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = t612;
    *(uint32_t*)0x7fff001fedb4 = t611;

    // 0x1806a6dfa: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t613;
    *(uint8_t*)0x7fff001fedee = t614;
    *(uint8_t*)0x7fff001feded = t615;
    *(uint8_t*)0x7fff001fedec = t616;
    *(uint8_t*)0x7fff001fedeb = t617;
    *(uint8_t*)0x7fff001fedea = t618;
    *(uint8_t*)0x7fff001fede9 = t619;
    *(uint64_t*)0x7fff001fede8 = v8483;

    // 0x1806a6e01: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t620;
    *(uint8_t*)0x7fff001fed2e = t621;
    *(uint8_t*)0x7fff001fed2d = t622;
    *(uint8_t*)0x7fff001fed2c = t623;
    *(uint8_t*)0x7fff001fed2b = t624;
    *(uint8_t*)0x7fff001fed2a = t625;
    *(uint8_t*)0x7fff001fed29 = t626;
    *(uint64_t*)0x7fff001fed28 = v8091;

    // 0x1806a6e1f: movzx eax, al
    *(bytes<0>*)<sym> = t627;
    *(bytes<0>*)<sym> = t628;

    // 0x1806a6e22: and eax, ebx
    *(bytes<0>*)<sym> = t629;

    // 0x1806a6e53: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t630;
    *(uint8_t*)0x7fff001fed26 = t631;
    *(uint8_t*)0x7fff001fed25 = t632;
    *(uint8_t*)0x7fff001fed24 = t633;
    *(uint8_t*)0x7fff001fed23 = t634;
    *(uint8_t*)0x7fff001fed22 = t635;
    *(uint8_t*)0x7fff001fed21 = t636;
    *(uint64_t*)0x7fff001fed20 = v8598;

    // 0x1806a6e61: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t637;
    *(uint8_t*)0x7fff001fed1e = t638;
    *(uint8_t*)0x7fff001fed1d = t639;
    *(uint8_t*)0x7fff001fed1c = t640;
    *(uint8_t*)0x7fff001fed1b = t641;
    *(uint8_t*)0x7fff001fed1a = t642;
    *(uint8_t*)0x7fff001fed19 = t643;
    *(uint64_t*)0x7fff001fed18 = v8615;

    // 0x1806a6f08: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8796;

    // 0x1806a6f52: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd92a1b673eaaef83;

    // 0x1806a6f6e: movzx eax, al
    *(bytes<0>*)<sym> = t644;
    *(bytes<0>*)<sym> = t645;

    // 0x1806a6f71: and eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t646;

    // 0x1806a6f7b: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t647;
    *(uint8_t*)0x7fff001fed36 = t648;
    *(uint8_t*)0x7fff001fed35 = t649;
    *(uint8_t*)0x7fff001fed34 = t650;
    *(uint8_t*)0x7fff001fed33 = t651;
    *(uint8_t*)0x7fff001fed32 = t652;
    *(uint8_t*)0x7fff001fed31 = t653;
    *(uint64_t*)0x7fff001fed30 = v8933;

    // 0x1806a6f95: or qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8161;

    // 0x1806a6fa9: and eax, ecx
    *(bytes<0>*)<sym> = t654;

    // 0x1806a6fb4: or eax, r12d
    *(bytes<0>*)<sym> = t655;

    // 0x1806a6fbb: and r13d, eax
    *(bytes<0>*)<sym> = t656;

    // 0x1806a6fbe: and r13d, 1
    *(bytes<0>*)<sym> = t657;

    // 0x1806a6fd3: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9078;

    // 0x1806a704d: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8910;

    // 0x1806a705b: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t658;
    *(uint8_t*)0x7fff001fee1e = t659;
    *(uint8_t*)0x7fff001fee1d = t660;
    *(uint8_t*)0x7fff001fee1c = t661;
    *(uint8_t*)0x7fff001fee1b = t662;
    *(uint8_t*)0x7fff001fee1a = t663;
    *(uint8_t*)0x7fff001fee19 = t664;
    *(uint64_t*)0x7fff001fee18 = v9256;

    // 0x1806a70d1: mov qword ptr [rax], rbx
    *(uint8_t*)0x7fff001fee47 = t658;
    *(uint8_t*)0x7fff001fee46 = t659;
    *(uint8_t*)0x7fff001fee45 = t660;
    *(uint8_t*)0x7fff001fee44 = t661;
    *(uint8_t*)0x7fff001fee43 = t662;
    *(uint8_t*)0x7fff001fee42 = t663;
    *(uint8_t*)0x7fff001fee41 = t664;
    *(uint64_t*)0x7fff001fee40 = v9256;

    // 0x1806a70d4: mov qword ptr [rax + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t665;
    *(uint8_t*)0x7fff001fee7e = t666;
    *(uint8_t*)0x7fff001fee7d = t667;
    *(uint8_t*)0x7fff001fee7c = t668;
    *(uint8_t*)0x7fff001fee7b = t669;
    *(uint8_t*)0x7fff001fee7a = t670;
    *(uint8_t*)0x7fff001fee79 = t671;
    *(uint64_t*)0x7fff001fee78 = v9381;

    // 0x1806a70f3: mov qword ptr [r9 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t672;
    *(uint8_t*)0x7fff001feebe = t673;
    *(uint8_t*)0x7fff001feebd = t674;
    *(uint8_t*)0x7fff001feebc = t675;
    *(uint8_t*)0x7fff001feebb = t676;
    *(uint8_t*)0x7fff001feeba = t677;
    *(uint8_t*)0x7fff001feeb9 = t678;
    *(uint64_t*)0x7fff001feeb8 = v9431;

    // 0x1806a7148: mov qword ptr [r9 + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t679;
    *(uint8_t*)0x7fff001feec6 = t680;
    *(uint8_t*)0x7fff001feec5 = t681;
    *(uint8_t*)0x7fff001feec4 = t682;
    *(uint8_t*)0x7fff001feec3 = t683;
    *(uint8_t*)0x7fff001feec2 = t684;
    *(uint8_t*)0x7fff001feec1 = t685;
    *(uint64_t*)0x7fff001feec0 = v9544;

    // 0x1806a71a5: mov qword ptr [r9 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t686;
    *(uint8_t*)0x7fff001feefe = t687;
    *(uint8_t*)0x7fff001feefd = t688;
    *(uint8_t*)0x7fff001feefc = t689;
    *(uint8_t*)0x7fff001feefb = t690;
    *(uint8_t*)0x7fff001feefa = t691;
    *(uint8_t*)0x7fff001feef9 = t692;
    *(uint64_t*)0x7fff001feef8 = v9668;

    // 0x1806a71e6: mov qword ptr [r9 + 0xc0], rsi
    *(uint8_t*)0x7fff001fef07 = t693;
    *(uint8_t*)0x7fff001fef06 = t694;
    *(uint8_t*)0x7fff001fef05 = t695;
    *(uint8_t*)0x7fff001fef04 = t696;
    *(uint8_t*)0x7fff001fef03 = t697;
    *(uint8_t*)0x7fff001fef02 = t698;
    *(uint8_t*)0x7fff001fef01 = t699;
    *(uint64_t*)0x7fff001fef00 = v9730;

    // 0x1806a71f8: mov qword ptr [r9 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t700;
    *(uint8_t*)0x7fff001fef0e = t701;
    *(uint8_t*)0x7fff001fef0d = t702;
    *(uint8_t*)0x7fff001fef0c = t703;
    *(uint8_t*)0x7fff001fef0b = t704;
    *(uint8_t*)0x7fff001fef0a = t705;
    *(uint8_t*)0x7fff001fef09 = t706;
    *(uint64_t*)0x7fff001fef08 = v9749;

    // 0x1806a7203: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9768;

    // 0x1806a7295: mov eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t573;

    // 0x1806a729b: movzx eax, al
    *(bytes<0>*)<sym> = t707;
    *(bytes<0>*)<sym> = t708;

    // 0x1806a72a5: and edi, eax
    *(bytes<0>*)<sym> = t709;

    // 0x1806a72a7: mov ebx, dword ptr [rbp - 0x7c]
    *(bytes<0>*)<sym> = t611;

    // 0x1806a72c8: movzx edx, bl
    *(bytes<0>*)<sym> = t710;
    *(bytes<0>*)<sym> = t711;

    // 0x1806a72d2: and ebx, edx
    *(bytes<0>*)<sym> = t712;

    // 0x1806a730d: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t713;
    *(uint8_t*)0x7fff001fefbe = t714;
    *(uint8_t*)0x7fff001fefbd = t715;
    *(uint8_t*)0x7fff001fefbc = t716;
    *(uint8_t*)0x7fff001fefbb = t717;
    *(uint8_t*)0x7fff001fefba = t718;
    *(uint8_t*)0x7fff001fefb9 = t719;
    *(uint64_t*)0x7fff001fefb8 = v9863;

    // 0x1806a7315: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t720;
    *(uint8_t*)0x7fff001fefc6 = t721;
    *(uint8_t*)0x7fff001fefc5 = t722;
    *(uint8_t*)0x7fff001fefc4 = t723;
    *(uint8_t*)0x7fff001fefc3 = t724;
    *(uint8_t*)0x7fff001fefc2 = t725;
    *(uint8_t*)0x7fff001fefc1 = t726;
    *(uint64_t*)0x7fff001fefc0 = v10056;

    // 0x1806a731d: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t727;
    *(uint8_t*)0x7fff001fefce = t728;
    *(uint8_t*)0x7fff001fefcd = t729;
    *(uint8_t*)0x7fff001fefcc = t730;
    *(uint8_t*)0x7fff001fefcb = t731;
    *(uint8_t*)0x7fff001fefca = t732;
    *(uint8_t*)0x7fff001fefc9 = t733;
    *(uint64_t*)0x7fff001fefc8 = v10064;

    // 0x1806a739f: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t734;
    *(uint8_t*)0x7fff001fefde = t735;
    *(uint8_t*)0x7fff001fefdd = t736;
    *(uint8_t*)0x7fff001fefdc = t737;
    *(uint8_t*)0x7fff001fefdb = t738;
    *(uint8_t*)0x7fff001fefda = t739;
    *(uint8_t*)0x7fff001fefd9 = t740;
    *(uint64_t*)0x7fff001fefd8 = v10232;

    // 0x1806a73bf: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t741;
    *(uint8_t*)0x7fff001fefe6 = t742;
    *(uint8_t*)0x7fff001fefe5 = t743;
    *(uint8_t*)0x7fff001fefe4 = t744;
    *(uint8_t*)0x7fff001fefe3 = t745;
    *(uint8_t*)0x7fff001fefe2 = t746;
    *(uint8_t*)0x7fff001fefe1 = t747;
    *(uint64_t*)0x7fff001fefe0 = v10263;

    // 0x1803c9d93: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x9d;
    *(uint64_t*)0x7fff001fee38 = 0x1803c9d98;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t748;

    // 0x1803c9da0: call qword ptr [rax + 0x10]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x9d;
    *(uint64_t*)0x7fff001feff8 = 0x1803c9da3;

    // 0x41ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
