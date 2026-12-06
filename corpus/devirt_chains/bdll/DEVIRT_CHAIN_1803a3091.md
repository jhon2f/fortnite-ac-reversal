# Devirtualized pseudocode — chain bdll_1803a3091

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a3091` |
| seed | `0xe1052a19913f40b9` |
| insns_emulated | `10000` |
| expected_insns | `1147` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x44ae` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1087 |
| raw mem_writes | 18753 |
| stmts after lifting | 19840 |
| constant-only writes before fold | 18845 |
| constant-only writes after fold  | 18845 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 18298 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.47 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x8e9688c2ab459e9e
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x44b0
```

## CSE common sub-expressions

```
    t1 = (v3676 - v3644)
    t2 = (v3678 - v3659)
    t3 = zext<?>(v3710)
    t4 = zext<?>(v3715)
    t5 = (v3723 >> 0x1c)
    t6 = concat(0x0, ((v3743 == 1) ? 0x1 : 0x0))
    t7 = zext<?>(v3751)
    t8 = (v3760 << 0x1c)
    t9 = (v3716 | v3762)
   t10 = (v3776 >> 0x38)
   t11 = concat(extract<63:8>(v3752), ((v3790 == 1) ? 0x1 : 0x0))
   t12 = concat(0x0, (((v3743 == 1) ? 0x1 : 0x0) & ((v3790 == 1) ? 0x1 : 0x0)))
   t13 = concat(0x0, ((((v3743 == 1) ? 0x1 : 0x0) & ((v3790 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3778)))
   t14 = zext<?>(v3810)
   t15 = (v3811 << 0x38)
   t16 = (v3769 & v3820)
   t17 = (v3822 - v3644)
   t18 = (v3829 + v3813)
   t19 = (v3845 + v3644)
   t20 = (v3870 - v3849)
   t21 = (v4809 & v2805)
   t22 = (v4863 ^ v4859)
   t23 = (v4865 * v4859)
   t24 = (v4876 >> 0x3c)
   t25 = (v4885 >> 0x20)
   t26 = (v4887 >> (zext<64>(extract<7:0>(v4878)) & 0x3f))
   t27 = (v4894 ^ v4872)
   t28 = (v4910 ^ v4908)
   t29 = (v4914 * v4908)
   t30 = (v4925 >> 0x3c)
   t31 = (v4934 >> 0x20)
   t32 = (v4936 >> (zext<64>(extract<7:0>(v4927)) & 0x3f))
   t33 = (v4901 * v4859)
   t34 = (v4943 ^ v4921)
   t35 = (v4954 * v4908)
   t36 = (v4961 ^ v4950)
   t37 = (v4974 ^ v4972)
   t38 = (v4976 * v4972)
   t39 = (v4987 >> 0x3c)
   t40 = (v4996 >> 0x20)
   t41 = (v4998 >> (zext<64>(extract<7:0>(v4989)) & 0x3f))
   t42 = (v5012 + v4965)
   t43 = (v5005 ^ v4983)
   t44 = (v5022 * v4972)
   t45 = (v5029 ^ v4950)
   t46 = (v5040 ^ v5033)
   t47 = (v5051 ^ v5049)
   t48 = (v5053 * v5049)
   t49 = (v5064 >> 0x3c)
   t50 = (v5073 >> 0x20)
   t51 = (v5075 >> (zext<64>(extract<7:0>(v5066)) & 0x3f))
   t52 = (v5082 ^ v5060)
   t53 = (v5089 * v5049)
   t54 = (v5096 ^ v4950)
   t55 = (v5107 ^ v5100)
   t56 = (v5109 | v5042)
   t57 = concat(0x0, ((v5128 == 1) ? 0x1 : 0x0))
   t58 = (v5145 ^ v5143)
   t59 = (v5147 * v5143)
   t60 = (v5158 >> 0x3c)
   t61 = (v5167 >> 0x20)
   t62 = (v5169 >> (zext<64>(extract<7:0>(v5160)) & 0x3f))
   t63 = (v5176 ^ v5154)
   t64 = (v5183 * v5143)
   t65 = (v5190 ^ v4950)
   t66 = (v5201 ^ v5194)
   t67 = concat(0x0, ((v5208 == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v5225)
   t69 = (v5014 * v5233)
   t70 = (v5637 - v5435)
   t71 = (v5647 + v5639)
   t72 = (v5749 - v5661)
   t73 = (v5661 + v5759)
   t74 = (v5720 - v5763)
   t75 = (v5815 + v5765)
   t76 = (v5763 + v6278)
   t77 = (v6356 - v6348)
   t78 = (v6536 - v5661)
   t79 = (v6538 - v5759)
   t80 = (v6546 - v6278)
   t81 = (v6554 - v6366)
   t82 = (v6570 + v6562)
   t83 = (v6348 + v2792)
   t84 = (v6580 + v6366)
   t85 = (v6596 + v6588)
   t86 = -(v6677)
   t87 = (v6691 >> 0x3a)
   t88 = (v6693 - v6677)
   t89 = (v6711 - v6687)
   t90 = (v6727 + v6687)
   t91 = (v6731 + v6677)
   t92 = -(v6731)
   t93 = (v6765 ^ v6761)
   t94 = (v6767 * v6761)
   t95 = (v6778 >> 0x3c)
   t96 = (v6787 >> 0x20)
   t97 = (v6789 >> (zext<64>(extract<7:0>(v6780)) & 0x3f))
   t98 = (v6763 ^ v6803)
   t99 = (v6805 * v6803)
  t100 = (v6816 >> 0x3c)
  t101 = (v6825 >> 0x20)
  t102 = (v6827 >> (zext<64>(extract<7:0>(v6818)) & 0x3f))
  t103 = (v6796 ^ v6774)
  t104 = (v6841 * v6761)
  t105 = (v6834 ^ v6812)
  t106 = (v6852 * v6803)
  t107 = (v6859 ^ v6848)
  t108 = (v6870 ^ v6863)
  t109 = (v6879 - v6872)
  t110 = (v6889 + v6881)
  t111 = (v6906 | v5123)
  t112 = concat(0x0, ((v6913 == 0) ? 0x1 : 0x0))
  t113 = (v6924 * v6891)
  t114 = (v6872 + v6926)
  t115 = (v6932 - v6939)
  t116 = (v6995 + v6947)
  t117 = (v6939 + v7074)
  t118 = (v7080 - v7087)
  t119 = (v7097 + v7089)
  t120 = (v7109 - v6939)
  t121 = (v7116 - v7074)
  t122 = (v7128 - v7124)
  t123 = (v7144 + v7136)
  t124 = (v7074 + v6926)
  t125 = (v6891 - v7154)
  t126 = (v7162 - v7124)
  t127 = (v7124 + v7087)
  t128 = (v7170 - v7186)
  t129 = (v7178 + v7186)
  t130 = (v7206 + v7198)
  t131 = (v7228 - v2981)
  t132 = (v7304 ^ v6863)
  t133 = (v7313 - v7306)
  t134 = (v7323 + v7315)
  t135 = (v7344 * v7325)
  t136 = (v7306 + v7346)
  t137 = (v7363 - v7372)
  t138 = (v7399 + v7380)
  t139 = (v7372 + v7411)
  t140 = (v7428 - v7435)
  t141 = (v7456 + v7448)
  t142 = (v6917 * v7479)
  t143 = -(v7498)
  t144 = (v7530 + v7524)
  t145 = (v7524 + v7498)
  t146 = (v7574 + v3050)
  t147 = (v7643 - v7589)
  t148 = (v7676 * v7684)
  t149 = (v7690 + v7686)
  t150 = (v7756 - v7754)
  t151 = (v7758 + v7766)
  t152 = zext<?>(v7832)
  t153 = (v7833 | v7825)
  t154 = (v7840 * v7230)
  t155 = (v7853 - v7851)
  t156 = (v7855 - v7847)
  t157 = (v7873 + v7847)
  t158 = (v7851 + v7877)
  t159 = -(v7877)
  t160 = (v7930 - v7372)
  t161 = (v7937 - v7945)
  t162 = (v7947 - v7813)
  t163 = (v7963 + v7955)
  t164 = (v7945 + v7346)
  t165 = (v7981 - v7973)
  t166 = (v7983 - v7813)
  t167 = (v7813 + v7435)
  t168 = (v7991 - v8007)
  t169 = (v7999 + v8007)
  t170 = (v8029 + v8021)
  t171 = -(v7754)
  t172 = (v8064 - v7817)
  t173 = (v8084 - v7754)
  t174 = (v8086 - v7817)
  t175 = (v8094 - v8080)
  t176 = (v8116 - v7551)
  t177 = (v8126 + v7817)
  t178 = (v8118 - v7817)
  t179 = (v8128 + v8080)
  t180 = (v8136 - v8080)
  t181 = (v8144 + v8114)
  t182 = (v8152 - v8114)
  t183 = (v8201 - v7821)
  t184 = (v8247 * v8249)
  t185 = (v8249 + v8255)
  t186 = (v8255 - v8271)
  t187 = (v8307 + v8299)
  t188 = (v8328 + v8211)
  t189 = (v8404 - v8406)
  t190 = (v8408 + v6518)
  t191 = (v8432 + v8424)
  t192 = (v8450 + v8442)
  t193 = (v8299 - v8317)
  t194 = (v8532 + v8524)
  t195 = (v8251 + v8483)
  t196 = (v8554 + v8271)
  t197 = (v8562 + v8317)
  t198 = (v8570 + v6621)
  t199 = (v8588 + v8578)
  t200 = extract<63:56>(v2059)
  t201 = extract<55:48>(v2059)
  t202 = extract<47:40>(v2059)
  t203 = extract<39:32>(v2059)
  t204 = extract<31:24>(v2059)
  t205 = extract<23:16>(v2059)
  t206 = extract<15:8>(v2059)
  t207 = extract<63:56>(v2050)
  t208 = extract<55:48>(v2050)
  t209 = extract<47:40>(v2050)
  t210 = extract<39:32>(v2050)
  t211 = extract<31:24>(v2050)
  t212 = extract<23:16>(v2050)
  t213 = extract<15:8>(v2050)
  t214 = extract<63:56>(v2056)
  t215 = extract<55:48>(v2056)
  t216 = extract<47:40>(v2056)
  t217 = extract<39:32>(v2056)
  t218 = extract<31:24>(v2056)
  t219 = extract<23:16>(v2056)
  t220 = extract<15:8>(v2056)
  t221 = extract<63:56>(v2048)
  t222 = extract<55:48>(v2048)
  t223 = extract<47:40>(v2048)
  t224 = extract<39:32>(v2048)
  t225 = extract<31:24>(v2048)
  t226 = extract<23:16>(v2048)
  t227 = extract<15:8>(v2048)
  t228 = extract<63:56>(v2049)
  t229 = extract<55:48>(v2049)
  t230 = extract<47:40>(v2049)
  t231 = extract<39:32>(v2049)
  t232 = extract<31:24>(v2049)
  t233 = extract<23:16>(v2049)
  t234 = extract<15:8>(v2049)
  t235 = extract<63:56>(v2055)
  t236 = extract<55:48>(v2055)
  t237 = extract<47:40>(v2055)
  t238 = extract<39:32>(v2055)
  t239 = extract<31:24>(v2055)
  t240 = extract<23:16>(v2055)
  t241 = extract<15:8>(v2055)
  t242 = extract<63:56>(v2054)
  t243 = extract<55:48>(v2054)
  t244 = extract<47:40>(v2054)
  t245 = extract<39:32>(v2054)
  t246 = extract<31:24>(v2054)
  t247 = extract<23:16>(v2054)
  t248 = extract<15:8>(v2054)
  t249 = extract<63:56>(v2051)
  t250 = extract<55:48>(v2051)
  t251 = extract<47:40>(v2051)
  t252 = extract<39:32>(v2051)
  t253 = extract<31:24>(v2051)
  t254 = extract<23:16>(v2051)
  t255 = extract<15:8>(v2051)
  t256 = extract<63:56>(v2247)
  t257 = extract<55:48>(v2247)
  t258 = extract<47:40>(v2247)
  t259 = extract<39:32>(v2247)
  t260 = extract<31:24>(v2247)
  t261 = extract<23:16>(v2247)
  t262 = extract<15:8>(v2247)
  t263 = extract<63:56>(v2058)
  t264 = extract<55:48>(v2058)
  t265 = extract<47:40>(v2058)
  t266 = extract<39:32>(v2058)
  t267 = extract<31:24>(v2058)
  t268 = extract<23:16>(v2058)
  t269 = extract<15:8>(v2058)
  t270 = extract<63:56>(v2053)
  t271 = extract<55:48>(v2053)
  t272 = extract<47:40>(v2053)
  t273 = extract<39:32>(v2053)
  t274 = extract<31:24>(v2053)
  t275 = extract<23:16>(v2053)
  t276 = extract<15:8>(v2053)
  t277 = extract<63:56>(v2057)
  t278 = extract<55:48>(v2057)
  t279 = extract<47:40>(v2057)
  t280 = extract<39:32>(v2057)
  t281 = extract<31:24>(v2057)
  t282 = extract<23:16>(v2057)
  t283 = extract<15:8>(v2057)
  t284 = extract<63:56>(v2805)
  t285 = extract<55:48>(v2805)
  t286 = extract<47:40>(v2805)
  t287 = extract<39:32>(v2805)
  t288 = extract<31:24>(v2805)
  t289 = extract<23:16>(v2805)
  t290 = extract<15:8>(v2805)
  t291 = extract<63:56>(v2818)
  t292 = extract<55:48>(v2818)
  t293 = extract<47:40>(v2818)
  t294 = extract<39:32>(v2818)
  t295 = extract<31:24>(v2818)
  t296 = extract<23:16>(v2818)
  t297 = extract<15:8>(v2818)
  t298 = extract<63:56>(v2981)
  t299 = extract<55:48>(v2981)
  t300 = extract<47:40>(v2981)
  t301 = extract<39:32>(v2981)
  t302 = extract<31:24>(v2981)
  t303 = extract<23:16>(v2981)
  t304 = extract<15:8>(v2981)
  t305 = extract<63:56>(v2998)
  t306 = extract<55:48>(v2998)
  t307 = extract<47:40>(v2998)
  t308 = extract<39:32>(v2998)
  t309 = extract<31:24>(v2998)
  t310 = extract<23:16>(v2998)
  t311 = extract<15:8>(v2998)
  t312 = extract<63:56>(v3011)
  t313 = extract<55:48>(v3011)
  t314 = extract<47:40>(v3011)
  t315 = extract<39:32>(v3011)
  t316 = extract<31:24>(v3011)
  t317 = extract<23:16>(v3011)
  t318 = extract<15:8>(v3011)
  t319 = extract<63:56>(v3024)
  t320 = extract<55:48>(v3024)
  t321 = extract<47:40>(v3024)
  t322 = extract<39:32>(v3024)
  t323 = extract<31:24>(v3024)
  t324 = extract<23:16>(v3024)
  t325 = extract<15:8>(v3024)
  t326 = extract<63:56>(v3037)
  t327 = extract<55:48>(v3037)
  t328 = extract<47:40>(v3037)
  t329 = extract<39:32>(v3037)
  t330 = extract<31:24>(v3037)
  t331 = extract<23:16>(v3037)
  t332 = extract<15:8>(v3037)
  t333 = extract<63:56>(v3050)
  t334 = extract<55:48>(v3050)
  t335 = extract<47:40>(v3050)
  t336 = extract<39:32>(v3050)
  t337 = extract<31:24>(v3050)
  t338 = extract<23:16>(v3050)
  t339 = extract<15:8>(v3050)
  t340 = extract<31:0>((0x8 + v3708))
  t341 = (v3710 & 0xfffffff)
  t342 = (v3715 - 0x8)
  t343 = (extract<31:0>(v3727) + extract<31:0>(v3749))
  t344 = (v3751 & 0xfffffff)
  t345 = ((((v3743 == 1) ? 0x1 : 0x0) & ((v3790 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3778))
  t346 = zext<?>(v3809)
  t347 = extract<63:56>(v4836)
  t348 = extract<55:48>(v4836)
  t349 = extract<47:40>(v4836)
  t350 = extract<39:32>(v4836)
  t351 = extract<31:24>(v4836)
  t352 = extract<23:16>(v4836)
  t353 = extract<15:8>(v4836)
  t354 = extract<63:56>(v5123)
  t355 = extract<55:48>(v5123)
  t356 = extract<47:40>(v5123)
  t357 = extract<39:32>(v5123)
  t358 = extract<31:24>(v5123)
  t359 = extract<23:16>(v5123)
  t360 = extract<15:8>(v5123)
  t361 = extract<63:56>(v5203)
  t362 = extract<55:48>(v5203)
  t363 = extract<47:40>(v5203)
  t364 = extract<39:32>(v5203)
  t365 = extract<31:24>(v5203)
  t366 = extract<23:16>(v5203)
  t367 = extract<15:8>(v5203)
  t368 = (extract<31:0>(v5223) & extract<31:0>(v5141))
  t369 = extract<63:56>(v5226)
  t370 = extract<55:48>(v5226)
  t371 = extract<47:40>(v5226)
  t372 = extract<39:32>(v5226)
  t373 = extract<31:24>(v5225)
  t374 = extract<23:16>(v5225)
  t375 = extract<15:8>(v5225)
  t376 = extract<63:56>(v6621)
  t377 = extract<55:48>(v6621)
  t378 = extract<47:40>(v6621)
  t379 = extract<39:32>(v6621)
  t380 = extract<31:24>(v6621)
  t381 = extract<23:16>(v6621)
  t382 = extract<15:8>(v6621)
  t383 = extract<63:56>(v6693)
  t384 = extract<55:48>(v6693)
  t385 = extract<47:40>(v6693)
  t386 = extract<39:32>(v6693)
  t387 = extract<31:24>(v6693)
  t388 = extract<23:16>(v6693)
  t389 = extract<15:8>(v6693)
  t390 = extract<63:56>(v7230)
  t391 = extract<55:48>(v7230)
  t392 = extract<47:40>(v7230)
  t393 = extract<39:32>(v7230)
  t394 = extract<31:24>(v7230)
  t395 = extract<23:16>(v7230)
  t396 = extract<15:8>(v7230)
  t397 = extract<63:56>(v7267)
  t398 = extract<55:48>(v7267)
  t399 = extract<47:40>(v7267)
  t400 = extract<39:32>(v7267)
  t401 = extract<31:24>(v7267)
  t402 = extract<23:16>(v7267)
  t403 = extract<15:8>(v7267)
  t404 = extract<63:56>(v6753)
  t405 = extract<55:48>(v6753)
  t406 = extract<47:40>(v6753)
  t407 = extract<39:32>(v6753)
  t408 = extract<31:24>(v6753)
  t409 = extract<23:16>(v6753)
  t410 = extract<15:8>(v6753)
  t411 = extract<63:56>(v7220)
  t412 = extract<55:48>(v7220)
  t413 = extract<47:40>(v7220)
  t414 = extract<39:32>(v7220)
  t415 = extract<31:24>(v7220)
  t416 = extract<23:16>(v7220)
  t417 = extract<15:8>(v7220)
  t418 = extract<63:56>(v7325)
  t419 = extract<55:48>(v7325)
  t420 = extract<47:40>(v7325)
  t421 = extract<39:32>(v7325)
  t422 = extract<31:24>(v7325)
  t423 = extract<23:16>(v7325)
  t424 = extract<15:8>(v7325)
  t425 = extract<63:56>(v7346)
  t426 = extract<55:48>(v7346)
  t427 = extract<47:40>(v7346)
  t428 = extract<39:32>(v7346)
  t429 = extract<31:24>(v7346)
  t430 = extract<23:16>(v7346)
  t431 = extract<15:8>(v7346)
  t432 = extract<63:56>(v7372)
  t433 = extract<55:48>(v7372)
  t434 = extract<47:40>(v7372)
  t435 = extract<39:32>(v7372)
  t436 = extract<31:24>(v7372)
  t437 = extract<23:16>(v7372)
  t438 = extract<15:8>(v7372)
  t439 = extract<63:56>(v7411)
  t440 = extract<55:48>(v7411)
  t441 = extract<47:40>(v7411)
  t442 = extract<39:32>(v7411)
  t443 = extract<31:24>(v7411)
  t444 = extract<23:16>(v7411)
  t445 = extract<15:8>(v7411)
  t446 = extract<63:56>(v7435)
  t447 = extract<55:48>(v7435)
  t448 = extract<47:40>(v7435)
  t449 = extract<39:32>(v7435)
  t450 = extract<31:24>(v7435)
  t451 = extract<23:16>(v7435)
  t452 = extract<15:8>(v7435)
  t453 = extract<63:56>(v7479)
  t454 = extract<55:48>(v7479)
  t455 = extract<47:40>(v7479)
  t456 = extract<39:32>(v7479)
  t457 = extract<31:24>(v7479)
  t458 = extract<23:16>(v7479)
  t459 = extract<15:8>(v7479)
  t460 = extract<63:56>(v7532)
  t461 = extract<55:48>(v7532)
  t462 = extract<47:40>(v7532)
  t463 = extract<39:32>(v7532)
  t464 = extract<31:24>(v7532)
  t465 = extract<23:16>(v7532)
  t466 = extract<15:8>(v7532)
  t467 = extract<63:56>(v7551)
  t468 = extract<55:48>(v7551)
  t469 = extract<47:40>(v7551)
  t470 = extract<39:32>(v7551)
  t471 = extract<31:24>(v7551)
  t472 = extract<23:16>(v7551)
  t473 = extract<15:8>(v7551)
  t474 = extract<63:56>(v7581)
  t475 = extract<55:48>(v7581)
  t476 = extract<47:40>(v7581)
  t477 = extract<39:32>(v7581)
  t478 = extract<31:24>(v7581)
  t479 = extract<23:16>(v7581)
  t480 = extract<15:8>(v7581)
  t481 = extract<63:56>(v7624)
  t482 = extract<55:48>(v7624)
  t483 = extract<47:40>(v7624)
  t484 = extract<39:32>(v7624)
  t485 = extract<31:24>(v7624)
  t486 = extract<23:16>(v7624)
  t487 = extract<15:8>(v7624)
  t488 = (0x1 & v5225)
  t489 = extract<63:56>(v7907)
  t490 = extract<55:48>(v7907)
  t491 = extract<47:40>(v7907)
  t492 = extract<39:32>(v7907)
  t493 = extract<31:24>(v7907)
  t494 = extract<23:16>(v7907)
  t495 = extract<15:8>(v7907)
  t496 = extract<63:56>(v8043)
  t497 = extract<55:48>(v8043)
  t498 = extract<47:40>(v8043)
  t499 = extract<39:32>(v8043)
  t500 = extract<31:24>(v8043)
  t501 = extract<23:16>(v8043)
  t502 = extract<15:8>(v8043)
  t503 = extract<63:56>(v8180)
  t504 = extract<55:48>(v8180)
  t505 = extract<47:40>(v8180)
  t506 = extract<39:32>(v8180)
  t507 = extract<31:24>(v8180)
  t508 = extract<23:16>(v8180)
  t509 = extract<15:8>(v8180)
  t510 = extract<63:56>(v8332)
  t511 = extract<55:48>(v8332)
  t512 = extract<47:40>(v8332)
  t513 = extract<39:32>(v8332)
  t514 = extract<31:24>(v8332)
  t515 = extract<23:16>(v8332)
  t516 = extract<15:8>(v8332)
  t517 = extract<63:56>(v8464)
  t518 = extract<55:48>(v8464)
  t519 = extract<47:40>(v8464)
  t520 = extract<39:32>(v8464)
  t521 = extract<31:24>(v8464)
  t522 = extract<23:16>(v8464)
  t523 = extract<15:8>(v8464)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1811ce462: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e51c68: mov rbp, rsp
    rbp = v2770;

    // 0x180e51c72: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180e51c7d: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180e51c86: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180e51c92: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180e51c9e: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180e51ca6: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x180e51cc0: mov r9, rdx
    r9 = v2865;

    // 0x180e51cce: mov rdx, rcx
    rdx = v2844;

    // 0x180e51d1f: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180e51d2b: imul rdx, r9
    rdx = v2922;

    // 0x180e51d2f: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180e51d3e: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180e51d4d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180e51d5c: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180e51d6b: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180e51d77: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180e51d8a: mov rcx, r9
    rcx = v3076;

    // 0x180e51d91: mov rdx, r9
    rdx = v3076;

    // 0x180e51daa: sub r10, r9
    r10 = v3106;

    // 0x180e51dc6: mov r11, r9
    r11 = v3076;

    // 0x180e51dde: mov r15, r9
    r15 = v3076;

    // 0x180e51de1: xor r15, rdx
    r15 = v3202;

    // 0x180e51de8: mov rcx, r15
    rcx = v3213;

    // 0x180e51def: mov r10, r15
    r10 = v3213;

    // 0x180e51e0a: mov r13, r9
    r13 = v3076;

    // 0x180e51e0d: xor r13, r12
    r13 = v3253;

    // 0x180e51e14: mov rcx, r13
    rcx = v3264;

    // 0x180e51e1b: mov r14, r13
    r14 = v3264;

    // 0x180e51e51: mov r15, r9
    r15 = v3076;

    // 0x180e51e54: xor r15, r10
    r15 = v3331;

    // 0x180e51e5b: mov rcx, r15
    rcx = v3353;

    // 0x180e51e62: mov r12, r15
    r12 = v3353;

    // 0x180e51e8d: mov r12, r9
    r12 = v3076;

    // 0x180e51e90: xor r12, r15
    r12 = v3409;

    // 0x180e51e97: mov rcx, r12
    rcx = v3420;

    // 0x180e51e9e: mov r13, r12
    r13 = v3420;

    // 0x180e51ecb: mov r9, qword ptr [rbp - 0x28]
    r9 = v2884;

    // 0x180e51eef: imul rsi, rax
    rsi = v2973;

    // 0x180e51ef6: mov r12, qword ptr [rbp - 0x10]
    r12 = v2865;

    // 0x180e51efa: imul rcx, r12
    rcx = v3557;

    // 0x180e51f28: mov r10, rdx
    r10 = v3613;

    // 0x180e51f57: imul rdx, r10
    rdx = v3636;

    // 0x180e51f5b: mov r9, r10
    r9 = v3615;

    // 0x180e51f62: mov rax, qword ptr [rbp - 0xd8]
    rax = v3037;

    // 0x180e51f69: sub rax, r14
    rax = t1;

    // 0x180e51f6c: sub rax, rdx
    rax = t2;

    // 0x180e51f72: imul rax, r12
    rax = v3686;

    // 0x180e51f7a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2805;

    // 0x180e51f7e: lea r11d, [rcx + 8]
    r11 = t3;

    // 0x180e51f87: and r11d, ebx
    r11 = t4;

    // 0x180e51f8a: mov rax, rcx
    rax = v3708;

    // 0x180e51f8d: mov rdi, rcx
    rdi = v3708;

    // 0x180e51f90: shr rax, 0x1c
    rax = t5;

    // 0x180e51f9a: setb cl
    rcx = t6;

    // 0x180e51f9d: add eax, ecx
    rax = t7;

    // 0x180e51f9f: mov rdx, rax
    rdx = v3752;

    // 0x180e51fa2: shl rdx, 0x1c
    rdx = t8;

    // 0x180e51fa6: or r11, rdx
    r11 = t9;

    // 0x180e51fa9: mov rdx, rdi
    rdx = v3725;

    // 0x180e51fac: shr rdx, 0x38
    rdx = t10;

    // 0x180e51fb5: sete al
    rax = t11;

    // 0x180e51fb8: and cl, al
    rcx = t12;

    // 0x180e51fba: add cl, dl
    rcx = t13;

    // 0x180e51fbc: movzx eax, cl
    rax = t14;

    // 0x180e51fbf: shl rax, 0x38
    rax = t15;

    // 0x180e51fcd: and r11, r10
    r11 = t16;

    // 0x180e51fd0: sub r11, r14
    r11 = t17;

    // 0x180e51fd3: add r11, rax
    r11 = t18;

    // 0x180e51fd6: imul r11, r9
    r11 = v3837;

    // 0x180e51fda: add r11, r14
    r11 = t19;

    // 0x180e51fdd: mov rdx, rsi
    rdx = v3706;

    // 0x180e51fe0: mov rax, rsi
    rax = v3706;

    // 0x180e51fed: mov rcx, rsi
    rcx = v3706;

    // 0x180e51ffe: sub r15, r11
    r15 = t20;

    // 0x180e52001: add r15, rcx
    r15 = v3909;

    // 0x180e52004: imul r15, r12
    r15 = v3917;

    // 0x180e52011: mov r12, rsi
    r12 = v3706;

    // 0x180e5202c: or rdi, rax
    rdi = v3940;

    // 0x180e52032: mov r14, rsi
    r14 = v3706;

    // 0x180e52056: or rdi, rax
    rdi = v4055;

    // 0x180e52072: mov rcx, rdx
    rcx = v4034;

    // 0x180e52075: mov r9, rdx
    r9 = v4034;

    // 0x180e520a5: or r15, rax
    r15 = v4196;

    // 0x180e520aa: mov rax, r9
    rax = v4115;

    // 0x180e520ee: or r15, rax
    r15 = v4340;

    // 0x180e520fb: mov rsi, r15
    rsi = v4347;

    // 0x180e520fe: xor rsi, rdx
    rsi = v4354;

    // 0x180e52105: mov rcx, rsi
    rcx = v4365;

    // 0x180e5210c: mov rax, rsi
    rax = v4365;

    // 0x180e52123: mov r10, r15
    r10 = v4347;

    // 0x180e52126: xor r10, rsi
    r10 = v4401;

    // 0x180e5212d: mov rcx, r10
    rcx = v4412;

    // 0x180e52134: mov r13, r10
    r13 = v4412;

    // 0x180e5216a: mov rdx, r15
    rdx = v4347;

    // 0x180e5216d: xor rdx, rax
    rdx = v4482;

    // 0x180e52174: mov rcx, rdx
    rcx = v4493;

    // 0x180e5217b: mov rsi, rdx
    rsi = v4493;

    // 0x180e521b0: mov rdx, r15
    rdx = v4347;

    // 0x180e521b3: xor rdx, rax
    rdx = v4566;

    // 0x180e521ba: mov rcx, rdx
    rcx = v4577;

    // 0x180e521c1: mov rsi, rdx
    rsi = v4577;

    // 0x180e521f2: imul rax, r11
    rax = v4071;

    // 0x180e521fd: mov rcx, r11
    rcx = v4658;

    // 0x180e5220a: mov r10, qword ptr [rbp - 0x10]
    r10 = v2865;

    // 0x180e52217: imul rcx, rax
    rcx = v4672;

    // 0x180e5222c: mov r12, qword ptr [rbp - 0x98]
    r12 = v2846;

    // 0x180e52247: mov r9, qword ptr [rbp - 0x50]
    r9 = v3646;

    // 0x180e5224b: mov rcx, r9
    rcx = v4739;

    // 0x180e52266: or r8, rcx
    r8 = v4777;

    // 0x180e52283: and rdx, qword ptr [rbp - 0x20]
    rdx = t21;

    // 0x180e52287: sub rdx, r8
    rdx = v4817;

    // 0x180e5228a: imul rdx, qword ptr [rbp - 8]
    rdx = v4824;

    // 0x180e5228f: add rdx, r8
    rdx = v4832;

    // 0x180e52292: imul rax, r10
    rax = v4731;

    // 0x180e522a4: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3050;

    // 0x180e522a8: mov rsi, rdi
    rsi = v4861;

    // 0x180e522ab: xor rsi, rdx
    rsi = t22;

    // 0x180e522ae: imul rsi, rdx
    rsi = t23;

    // 0x180e522b2: mov rcx, rsi
    rcx = v4872;

    // 0x180e522b5: shr rcx, 0x3c
    rcx = t24;

    // 0x180e522b9: mov rax, rsi
    rax = v4872;

    // 0x180e522bc: shr rax, 0x20
    rax = t25;

    // 0x180e522c0: shr rax, cl
    rax = t26;

    // 0x180e522c3: xor rax, rsi
    rax = t27;

    // 0x180e522d0: mov r8, rdi
    r8 = v4861;

    // 0x180e522d3: mov r9, rdi
    r9 = v4861;

    // 0x180e522d6: xor r8, rsi
    r8 = t28;

    // 0x180e522d9: imul r8, rsi
    r8 = t29;

    // 0x180e522dd: mov rcx, r8
    rcx = v4921;

    // 0x180e522e0: shr rcx, 0x3c
    rcx = t30;

    // 0x180e522e4: mov rdi, r8
    rdi = v4921;

    // 0x180e522e7: shr rdi, 0x20
    rdi = t31;

    // 0x180e522eb: shr rdi, cl
    rdi = t32;

    // 0x180e522ee: imul rax, rdx
    rax = t33;

    // 0x180e522f2: xor rdi, r8
    rdi = t34;

    // 0x180e522f5: imul rdi, rsi
    rdi = t35;

    // 0x180e522f9: xor rdi, rax
    rdi = t36;

    // 0x180e52306: mov r8, r9
    r8 = v4912;

    // 0x180e52309: xor r8, rsi
    r8 = t37;

    // 0x180e5230c: imul r8, rsi
    r8 = t38;

    // 0x180e52310: mov rcx, r8
    rcx = v4983;

    // 0x180e52313: shr rcx, 0x3c
    rcx = t39;

    // 0x180e52317: mov r10, r8
    r10 = v4983;

    // 0x180e5231a: shr r10, 0x20
    r10 = t40;

    // 0x180e5231e: shr r10, cl
    r10 = t41;

    // 0x180e5232b: add rdx, rdi
    rdx = t42;

    // 0x180e5232e: xor r10, r8
    r10 = t43;

    // 0x180e52331: imul r10, rsi
    r10 = t44;

    // 0x180e52335: xor r10, rax
    r10 = t45;

    // 0x180e52342: xor rsi, r10
    rsi = t46;

    // 0x180e5234f: mov r8, r9
    r8 = v4912;

    // 0x180e52352: xor r8, rdi
    r8 = t47;

    // 0x180e52355: imul r8, rdi
    r8 = t48;

    // 0x180e52359: mov rcx, r8
    rcx = v5060;

    // 0x180e5235c: shr rcx, 0x3c
    rcx = t49;

    // 0x180e52360: mov r10, r8
    r10 = v5060;

    // 0x180e52363: shr r10, 0x20
    r10 = t50;

    // 0x180e52367: shr r10, cl
    r10 = t51;

    // 0x180e5236a: xor r10, r8
    r10 = t52;

    // 0x180e5236d: imul r10, rdi
    r10 = t53;

    // 0x180e52371: xor r10, rax
    r10 = t54;

    // 0x180e5237e: xor rcx, r10
    rcx = t55;

    // 0x180e52383: or rcx, rsi
    rcx = t56;

    // 0x180e5238a: sete dil
    rdi = t57;

    // 0x180e52398: mov r8, r9
    r8 = v4912;

    // 0x180e5239b: xor r8, rsi
    r8 = t58;

    // 0x180e5239e: imul r8, rsi
    r8 = t59;

    // 0x180e523a2: mov rcx, r8
    rcx = v5154;

    // 0x180e523a5: shr rcx, 0x3c
    rcx = t60;

    // 0x180e523a9: mov r10, r8
    r10 = v5154;

    // 0x180e523ac: shr r10, 0x20
    r10 = t61;

    // 0x180e523b0: shr r10, cl
    r10 = t62;

    // 0x180e523b3: xor r10, r8
    r10 = t63;

    // 0x180e523b6: imul r10, rsi
    r10 = t64;

    // 0x180e523ba: xor r10, rax
    r10 = t65;

    // 0x180e523c7: xor rax, r10
    rax = t66;

    // 0x180e523d3: sete al
    rax = t67;

    // 0x180e523d6: and eax, edi
    rax = t68;

    // 0x180e523d8: mov rbx, rax
    rbx = v5226;

    // 0x180e523e9: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3063;

    // 0x180e523f0: mov rsi, r8
    rsi = v5248;

    // 0x180e523f3: xor rsi, rdi
    rsi = v5246;

    // 0x180e523fa: mov rcx, rsi
    rcx = v5259;

    // 0x180e52401: mov rax, rsi
    rax = v5259;

    // 0x180e52418: mov r10, r8
    r10 = v5248;

    // 0x180e5241b: mov r11, r8
    r11 = v5248;

    // 0x180e5241e: xor r10, rsi
    r10 = v5295;

    // 0x180e52425: mov rcx, r10
    rcx = v5308;

    // 0x180e5242c: mov r8, r10
    r8 = v5308;

    // 0x180e5244e: mov rdi, r11
    rdi = v5299;

    // 0x180e52451: xor rdi, rsi
    rdi = v5359;

    // 0x180e52458: mov rcx, rdi
    rcx = v5370;

    // 0x180e5245f: mov r10, rdi
    r10 = v5370;

    // 0x180e5248d: imul rdx, rbx
    rdx = t69;

    // 0x180e524a8: mov r8, r11
    r8 = v5299;

    // 0x180e524ab: xor r8, rsi
    r8 = v5466;

    // 0x180e524b2: mov rcx, r8
    rcx = v5477;

    // 0x180e524b9: mov r10, r8
    r10 = v5477;

    // 0x180e524e8: mov r8, rcx
    r8 = v5548;

    // 0x180e524f9: mov rdi, r11
    rdi = v5299;

    // 0x180e524fc: xor rdi, rsi
    rdi = v5568;

    // 0x180e52503: mov rcx, rdi
    rcx = v5579;

    // 0x180e5250a: mov r10, rdi
    r10 = v5579;

    // 0x180e52522: mov rcx, r10
    rcx = v5619;

    // 0x180e52525: sub rcx, rdx
    rcx = t70;

    // 0x180e52532: add rax, rcx
    rax = t71;

    // 0x180e52539: add rax, rdx
    rax = v5435;

    // 0x180e52546: mov rsi, r15
    rsi = v4347;

    // 0x180e52549: xor rsi, rdx
    rsi = v5669;

    // 0x180e52550: mov rcx, rsi
    rcx = v5680;

    // 0x180e52557: mov r8, rsi
    r8 = v5680;

    // 0x180e5255e: shr r8, cl
    r8 = v5695;

    // 0x180e5256e: mov r9, qword ptr [rbp - 0x40]
    r9 = v3615;

    // 0x180e52586: sub rdx, rax
    rdx = t72;

    // 0x180e52589: imul rdx, rcx
    rdx = v5751;

    // 0x180e5258d: lea rbx, [rax + rdx]
    rbx = t73;

    // 0x180e52591: sub r8, rbx
    r8 = t74;

    // 0x180e5259e: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4034;

    // 0x180e525a5: mov r10, r12
    r10 = v5775;

    // 0x180e525a8: xor r10, rsi
    r10 = v5773;

    // 0x180e525af: mov rcx, r10
    rcx = v5786;

    // 0x180e525b6: mov r11, r10
    r11 = v5786;

    // 0x180e525ca: add rdi, r8
    rdi = t75;

    // 0x180e525de: mov r10, r12
    r10 = v5775;

    // 0x180e525e1: mov r13, r12
    r13 = v5775;

    // 0x180e525e4: xor r10, rsi
    r10 = v5836;

    // 0x180e525eb: mov rcx, r10
    rcx = v5849;

    // 0x180e525f2: mov r8, r10
    r8 = v5849;

    // 0x180e5261d: xor r12, rsi
    r12 = v5905;

    // 0x180e52624: mov rcx, r12
    rcx = v5914;

    // 0x180e5262b: mov r11, r12
    r11 = v5914;

    // 0x180e52649: mov r12, r13
    r12 = v5840;

    // 0x180e5264c: xor r12, rsi
    r12 = v5961;

    // 0x180e52653: mov rcx, r12
    rcx = v5972;

    // 0x180e5265a: mov r13, r12
    r13 = v5972;

    // 0x180e5269c: mov r11, rcx
    r11 = v6062;

    // 0x180e526a9: mov r9, qword ptr [rbp - 0x78]
    r9 = v3076;

    // 0x180e526ad: mov r10, r9
    r10 = v6073;

    // 0x180e526b0: xor r10, rsi
    r10 = v6071;

    // 0x180e526b7: mov rcx, r10
    rcx = v6084;

    // 0x180e526be: mov r8, r10
    r8 = v6084;

    // 0x180e526cb: mov r12, r11
    r12 = v6113;

    // 0x180e526e6: mov r11, r9
    r11 = v6073;

    // 0x180e526e9: xor r11, r10
    r11 = v6144;

    // 0x180e526f0: mov rcx, r11
    rcx = v6155;

    // 0x180e526f7: mov rsi, r11
    rsi = v6155;

    // 0x180e52722: mov r11, r9
    r11 = v6073;

    // 0x180e52725: xor r11, r8
    r11 = v6211;

    // 0x180e5272c: mov rcx, r11
    rcx = v6222;

    // 0x180e52733: mov r14, r11
    r14 = v6222;

    // 0x180e52754: imul rdi, r12
    rdi = v5817;

    // 0x180e52758: mov r11, qword ptr [rbp - 0x10]
    r11 = v2865;

    // 0x180e5275f: mov r13, qword ptr [rbp - 0x98]
    r13 = v2846;

    // 0x180e52769: mov r14, qword ptr [rbp - 8]
    r14 = v3540;

    // 0x180e52780: or r14, r8
    r14 = v6304;

    // 0x180e52787: add rbx, rdi
    rbx = t76;

    // 0x180e52794: sub r8, rbx
    r8 = t77;

    // 0x180e52797: imul r8, r14
    r8 = v6358;

    // 0x180e527af: mov r14, r9
    r14 = v6073;

    // 0x180e527b2: xor r14, r11
    r14 = v6386;

    // 0x180e527b9: mov rcx, r14
    rcx = v6397;

    // 0x180e527c0: mov r12, r14
    r12 = v6397;

    // 0x180e527f2: mov r14, r11
    r14 = v6460;

    // 0x180e527ff: xor r9, r10
    r9 = v6469;

    // 0x180e52806: mov rcx, r9
    rcx = v6478;

    // 0x180e5280d: mov r11, r9
    r11 = v6478;

    // 0x180e52825: mov rcx, r11
    rcx = v6518;

    // 0x180e52828: sub rcx, rax
    rcx = t78;

    // 0x180e5282b: sub rcx, rdx
    rcx = t79;

    // 0x180e5282e: sub rcx, rdi
    rcx = t80;

    // 0x180e52831: sub rcx, r8
    rcx = t81;

    // 0x180e5283e: add rax, rcx
    rax = t82;

    // 0x180e52841: add rbx, qword ptr [rbp - 0xe8]
    rbx = t83;

    // 0x180e52848: add rbx, r8
    rbx = t84;

    // 0x180e52855: add rcx, rbx
    rcx = t85;

    // 0x180e52863: add rcx, rax
    rcx = v6598;

    // 0x180e52873: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3646;

    // 0x180e5287e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2805;

    // 0x180e52882: sub rdx, rsi
    rdx = t86;

    // 0x180e52885: imul rdx, qword ptr [rbp - 0x38]
    rdx = v6679;

    // 0x180e5288a: mov rax, rsi
    rax = v6677;

    // 0x180e5288d: shr rax, cl
    rax = t87;

    // 0x180e52897: sub rax, rsi
    rax = t88;

    // 0x180e5289a: sub rax, rdx
    rax = t89;

    // 0x180e5289d: imul rax, qword ptr [rbp - 0x40]
    rax = v6719;

    // 0x180e528a2: add rax, rdx
    rax = t90;

    // 0x180e528a5: lea rcx, [rax + rsi]
    rcx = t91;

    // 0x180e528a9: neg rax
    rax = t92;

    // 0x180e528b0: add rax, rcx
    rax = v6739;

    // 0x180e528bd: mov r10, qword ptr [rbp - 0x18]
    r10 = v3050;

    // 0x180e528c1: mov r8, r10
    r8 = v6763;

    // 0x180e528c4: xor r8, rdx
    r8 = t93;

    // 0x180e528c7: imul r8, rdx
    r8 = t94;

    // 0x180e528cb: mov rcx, r8
    rcx = v6774;

    // 0x180e528ce: shr rcx, 0x3c
    rcx = t95;

    // 0x180e528d2: mov rdi, r8
    rdi = v6774;

    // 0x180e528d5: shr rdi, 0x20
    rdi = t96;

    // 0x180e528d9: shr rdi, cl
    rdi = t97;

    // 0x180e528e6: xor r10, r9
    r10 = t98;

    // 0x180e528e9: imul r10, r9
    r10 = t99;

    // 0x180e528ed: mov rcx, r10
    rcx = v6812;

    // 0x180e528f0: shr rcx, 0x3c
    rcx = t100;

    // 0x180e528f4: mov rsi, r10
    rsi = v6812;

    // 0x180e528f7: shr rsi, 0x20
    rsi = t101;

    // 0x180e528fb: shr rsi, cl
    rsi = t102;

    // 0x180e528fe: xor rdi, r8
    rdi = t103;

    // 0x180e52901: imul rdi, rdx
    rdi = t104;

    // 0x180e52905: xor rsi, r10
    rsi = t105;

    // 0x180e52908: imul rsi, r9
    rsi = t106;

    // 0x180e5290c: xor rsi, rdi
    rsi = t107;

    // 0x180e52919: xor r8, rsi
    r8 = t108;

    // 0x180e5291c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2818;

    // 0x180e52923: sub rcx, r8
    rcx = t109;

    // 0x180e52930: add rdi, rcx
    rdi = t110;

    // 0x180e52935: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5203;

    // 0x180e52939: or rcx, qword ptr [rbp - 0x68]
    rcx = t111;

    // 0x180e5293d: setne bl
    rbx = t112;

    // 0x180e52940: or rbx, qword ptr [rbp - 0x48]
    rbx = v6915;

    // 0x180e52944: mov r9, rbx
    r9 = v6917;

    // 0x180e52947: imul r9, rdi
    r9 = t113;

    // 0x180e52958: add r8, r9
    r8 = t114;

    // 0x180e5295b: sub rdx, r8
    rdx = t115;

    // 0x180e52968: mov r12, r15
    r12 = v4347;

    // 0x180e5296b: xor r12, r14
    r12 = v6955;

    // 0x180e52972: mov rcx, r12
    rcx = v6966;

    // 0x180e52979: mov r11, r12
    r11 = v6966;

    // 0x180e5298d: add r10, rdx
    r10 = t116;

    // 0x180e529a1: xor r15, r14
    r15 = v7016;

    // 0x180e529a8: mov rcx, r15
    rcx = v7025;

    // 0x180e529af: mov rdx, r15
    rdx = v7025;

    // 0x180e529c3: mov r15, qword ptr [rbp - 0x110]
    r15 = v5731;

    // 0x180e529ca: imul r10, r15
    r10 = v6997;

    // 0x180e529db: lea r11, [r8 + r10]
    r11 = t117;

    // 0x180e529df: sub r14, r11
    r14 = t118;

    // 0x180e529ec: add rcx, r14
    rcx = t119;

    // 0x180e529fc: sub r14, r8
    r14 = t120;

    // 0x180e529ff: imul rcx, qword ptr [rbp - 0xc8]
    rcx = v7099;

    // 0x180e52a07: sub r14, r10
    r14 = t121;

    // 0x180e52a0a: sub r14, rcx
    r14 = t122;

    // 0x180e52a17: add r8, r14
    r8 = t123;

    // 0x180e52a1a: add r10, r9
    r10 = t124;

    // 0x180e52a1d: sub rdi, r10
    rdi = t125;

    // 0x180e52a20: sub rdi, rcx
    rdi = t126;

    // 0x180e52a23: add rcx, r11
    rcx = t127;

    // 0x180e52a26: imul r8, qword ptr [rbp - 8]
    r8 = v7146;

    // 0x180e52a2b: sub rdi, r8
    rdi = t128;

    // 0x180e52a2e: add rcx, r8
    rcx = t129;

    // 0x180e52a3b: add r8, rcx
    r8 = t130;

    // 0x180e52a46: add r8, rdi
    r8 = v7208;

    // 0x180e52a49: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2805;

    // 0x180e52a4d: sub rcx, qword ptr [rbp - 0xe0]
    rcx = t131;

    // 0x180e52a5b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5526;

    // 0x180e52a63: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2673;

    // 0x180e52a6a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6621;

    // 0x180e52a87: xor rdi, rsi
    rdi = t132;

    // 0x180e52a8a: mov rax, qword ptr [rbp - 0x90]
    rax = v2998;

    // 0x180e52a91: sub rax, rdi
    rax = t133;

    // 0x180e52a9e: add rcx, rax
    rcx = t134;

    // 0x180e52aa8: mov rsi, rbx
    rsi = v6917;

    // 0x180e52aab: imul rsi, rcx
    rsi = t135;

    // 0x180e52ac3: mov r8, r13
    r8 = v6286;

    // 0x180e52ac6: add rdi, rsi
    rdi = t136;

    // 0x180e52ac9: sub rax, rdi
    rax = t137;

    // 0x180e52ada: add rsi, rax
    rsi = t138;

    // 0x180e52add: mov rcx, r15
    rcx = v7072;

    // 0x180e52ae0: imul rsi, r15
    rsi = v7401;

    // 0x180e52af5: lea r9, [rdi + rsi]
    r9 = t139;

    // 0x180e52afd: sub rax, r9
    rax = t140;

    // 0x180e52b0a: add r15, rax
    r15 = t141;

    // 0x180e52b20: mov rax, qword ptr [rbp - 0xb0]
    rax = v3011;

    // 0x180e52b27: sub rax, rsi
    rax = v7477;

    // 0x180e52b31: imul rbx, rax
    rbx = t142;

    // 0x180e52b35: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4697;

    // 0x180e52b39: sub rdx, rsi
    rdx = v7502;

    // 0x180e52b3c: mov rax, rdx
    rax = v7504;

    // 0x180e52b3f: mov rdi, rdx
    rdi = v7504;

    // 0x180e52b42: sub rax, rbx
    rax = t143;

    // 0x180e52b45: imul rax, rcx
    rax = v7516;

    // 0x180e52b49: mov r14, rcx
    r14 = v7409;

    // 0x180e52b4c: lea rcx, [rbx + rsi]
    rcx = v7498;

    // 0x180e52b50: add rcx, rax
    rcx = t144;

    // 0x180e52b57: add rax, rbx
    rax = t145;

    // 0x180e52b5a: mov r9, rax
    r9 = v7551;

    // 0x180e52b71: add rax, qword ptr [rbp - 0x18]
    rax = t146;

    // 0x180e52b75: mov rdx, rax
    rdx = v7581;

    // 0x180e52b7f: mov rax, qword ptr [rbp - 0x80]
    rax = v5619;

    // 0x180e52b97: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3024;

    // 0x180e52b9e: sub rcx, rsi
    rcx = v7622;

    // 0x180e52bb2: sub r12, rdx
    r12 = t147;

    // 0x180e52bb5: mov rax, qword ptr [rbp - 0x48]
    rax = v5548;

    // 0x180e52bd6: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5226;

    // 0x180e52bda: imul rbx, rdx
    rbx = t148;

    // 0x180e52be8: add r8, rbx
    r8 = t149;

    // 0x180e52bf7: mov rcx, rdi
    rcx = v7514;

    // 0x180e52bfa: sub rcx, rax
    rcx = v7719;

    // 0x180e52bfd: mov rdi, r14
    rdi = v7528;

    // 0x180e52c04: add rcx, rax
    rcx = v7715;

    // 0x180e52c0b: lea r14, [r9 + rsi]
    r14 = v7559;

    // 0x180e52c0f: mov r8, r13
    r8 = v7468;

    // 0x180e52c12: sub r8, r14
    r8 = t150;

    // 0x180e52c1f: add r8, rax
    r8 = t151;

    // 0x180e52c22: add rsi, rcx
    rsi = v7735;

    // 0x180e52c29: sub r13, rsi
    r13 = v7468;

    // 0x180e52c2f: mov r10, qword ptr [rbp - 0xc8]
    r10 = v6113;

    // 0x180e52c36: imul r15, r10
    r15 = v7458;

    // 0x180e52c3a: imul r8, r10
    r8 = v7768;

    // 0x180e52c3e: imul r13, r10
    r13 = v7803;

    // 0x180e52c45: and r11d, edx
    r11 = t152;

    // 0x180e52c48: or r11, r10
    r11 = t153;

    // 0x180e52c4b: imul r11, qword ptr [rbp - 0x20]
    r11 = t154;

    // 0x180e52c50: mov rax, qword ptr [rbp - 0xe0]
    rax = v2981;

    // 0x180e52c57: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3037;

    // 0x180e52c5e: sub rcx, rax
    rcx = t155;

    // 0x180e52c61: sub rcx, r11
    rcx = t156;

    // 0x180e52c64: mov rdi, qword ptr [rbp - 8]
    rdi = v6330;

    // 0x180e52c68: imul rcx, rdi
    rcx = v7863;

    // 0x180e52c6c: add rcx, r11
    rcx = t157;

    // 0x180e52c6f: add rax, rcx
    rax = t158;

    // 0x180e52c72: neg rcx
    rcx = t159;

    // 0x180e52c75: mov r11, qword ptr [rbp - 0xc0]
    r11 = v6467;

    // 0x180e52c80: add rcx, rax
    rcx = v7885;

    // 0x180e52c83: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2673;

    // 0x180e52c9f: sub rax, qword ptr [rbp - 0x60]
    rax = t160;

    // 0x180e52ca3: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7411;

    // 0x180e52ca7: sub rax, rsi
    rax = t161;

    // 0x180e52caa: sub rax, r15
    rax = t162;

    // 0x180e52cb7: add rdx, rax
    rdx = t163;

    // 0x180e52cba: add rsi, qword ptr [rbp - 0x88]
    rsi = t164;

    // 0x180e52cc1: mov rax, qword ptr [rbp - 0x90]
    rax = v7325;

    // 0x180e52cc8: sub rax, rsi
    rax = t165;

    // 0x180e52ccb: sub rax, r15
    rax = t166;

    // 0x180e52cce: add r15, qword ptr [rbp - 0x70]
    r15 = t167;

    // 0x180e52cd2: imul rdx, rdi
    rdx = v7965;

    // 0x180e52cd6: sub rax, rdx
    rax = t168;

    // 0x180e52cd9: mov rsi, rax
    rsi = v8011;

    // 0x180e52cdc: add r15, rdx
    r15 = t169;

    // 0x180e52ce9: add rax, r15
    rax = t170;

    // 0x180e52cf0: add rax, rsi
    rax = v8031;

    // 0x180e52cfa: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6659;

    // 0x180e52cfe: sub rcx, r14
    rcx = t171;

    // 0x180e52d01: sub rcx, r8
    rcx = t172;

    // 0x180e52d04: imul rcx, qword ptr [rbp - 0x38]
    rcx = v8072;

    // 0x180e52d09: mov rax, qword ptr [rbp - 0x118]
    rax = v6693;

    // 0x180e52d10: sub rax, r14
    rax = t173;

    // 0x180e52d13: sub rax, r8
    rax = t174;

    // 0x180e52d16: sub rax, rcx
    rax = t175;

    // 0x180e52d19: imul rax, qword ptr [rbp - 0x40]
    rax = v8102;

    // 0x180e52d1e: mov rdi, rax
    rdi = v8110;

    // 0x180e52d21: mov rax, qword ptr [rbp - 0xb0]
    rax = v7479;

    // 0x180e52d28: sub rax, qword ptr [rbp - 0x100]
    rax = t176;

    // 0x180e52d2f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7532;

    // 0x180e52d33: add rdx, r8
    rdx = t177;

    // 0x180e52d36: sub rax, r8
    rax = t178;

    // 0x180e52d39: add rdx, rcx
    rdx = t179;

    // 0x180e52d3c: sub rax, rcx
    rax = t180;

    // 0x180e52d3f: add rdx, rdi
    rdx = t181;

    // 0x180e52d42: sub rax, rdi
    rax = t182;

    // 0x180e52d49: add rax, rdx
    rax = v8160;

    // 0x180e52d53: mov rax, qword ptr [rbp - 0xb8]
    rax = v7624;

    // 0x180e52d5a: sub rax, qword ptr [rbp - 0x30]
    rax = v8199;

    // 0x180e52d5e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7776;

    // 0x180e52d62: add rsi, r13
    rsi = v7821;

    // 0x180e52d65: sub rax, r13
    rax = t183;

    // 0x180e52d68: mov r9, rax
    r9 = v8219;

    // 0x180e52d6b: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3063;

    // 0x180e52d72: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3706;

    // 0x180e52d79: sub rcx, rdi
    rcx = v8231;

    // 0x180e52d80: mov r14, rcx
    r14 = v8241;

    // 0x180e52d83: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5226;

    // 0x180e52d91: imul rcx, r8
    rcx = t184;

    // 0x180e52d95: sub rbx, qword ptr [rbp - 0x18]
    rbx = v7686;

    // 0x180e52d99: add r8, rbx
    r8 = t185;

    // 0x180e52d9c: imul r8, r10
    r8 = v8263;

    // 0x180e52da0: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4034;

    // 0x180e52da7: sub r15, rdi
    r15 = v8275;

    // 0x180e52daa: sub r15, r14
    r15 = v8277;

    // 0x180e52dad: mov rdx, qword ptr [rbp - 8]
    rdx = v6330;

    // 0x180e52db5: sub rbx, r8
    rbx = t186;

    // 0x180e52dc2: add rax, rbx
    rax = t187;

    // 0x180e52dc5: imul rax, rdx
    rax = v8309;

    // 0x180e52dc9: or rdx, r11
    rdx = v8293;

    // 0x180e52dcc: imul r9, rdx
    r9 = v8227;

    // 0x180e52dd0: add r9, rsi
    r9 = t188;

    // 0x180e52dd3: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2673;

    // 0x180e52de1: mov rdx, r15
    rdx = v8295;

    // 0x180e52de4: add rdx, r14
    rdx = v8245;

    // 0x180e52de7: add rdi, rdx
    rdi = v8355;

    // 0x180e52df1: add rdx, rdi
    rdx = v8363;

    // 0x180e52dfb: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2792;

    // 0x180e52e02: mov rdx, r9
    rdx = v8402;

    // 0x180e52e05: mov rsi, qword ptr [rbp - 0x108]
    rsi = v7581;

    // 0x180e52e0c: sub rdx, rsi
    rdx = t189;

    // 0x180e52e0f: add rdx, qword ptr [rbp - 0x78]
    rdx = t190;

    // 0x180e52e13: sub rdx, r12
    rdx = v8416;

    // 0x180e52e20: add rdi, rdx
    rdi = t191;

    // 0x180e52e23: add r12, rsi
    r12 = v8406;

    // 0x180e52e30: add rdx, r12
    rdx = t192;

    // 0x180e52e37: add rdx, rdi
    rdx = v8452;

    // 0x180e52e41: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2831;

    // 0x180e52e48: mov rdi, r9
    rdi = v8402;

    // 0x180e52e5b: add rdx, qword ptr [rbp - 0x80]
    rdx = v8497;

    // 0x180e52e66: sub rbx, rax
    rbx = t193;

    // 0x180e52e73: add rdx, rbx
    rdx = t194;

    // 0x180e52e7a: add rcx, rsi
    rcx = t195;

    // 0x180e52e7d: add rcx, qword ptr [rbp - 0x18]
    rcx = v8546;

    // 0x180e52e81: add rcx, r8
    rcx = t196;

    // 0x180e52e84: add rcx, rax
    rcx = t197;

    // 0x180e52e87: add rcx, qword ptr [rbp - 0x10]
    rcx = t198;

    // 0x180e52e95: add rax, rdx
    rax = v8586;

    // 0x180e52e98: add rax, rcx
    rax = t199;

    // 0x180e52e9b: mov r12, r13
    r12 = v8340;

    // 0x180e52ea5: pop rbp
    rbp = v2057;

    // 0x1803a6bc4: mov rsp, r12
    rsp = v8604;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6753;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7220;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7907;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8043;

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
    r9 = v8180;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8332;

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
    rax = v8383;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803a6bd4: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t200;
    *(uint8_t*)0x7fff001fee4e = t201;
    *(uint8_t*)0x7fff001fee4d = t202;
    *(uint8_t*)0x7fff001fee4c = t203;
    *(uint8_t*)0x7fff001fee4b = t204;
    *(uint8_t*)0x7fff001fee4a = t205;
    *(uint8_t*)0x7fff001fee49 = t206;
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
    *(uint8_t*)0x7fff001fee7f = t207;
    *(uint8_t*)0x7fff001fee7e = t208;
    *(uint8_t*)0x7fff001fee7d = t209;
    *(uint8_t*)0x7fff001fee7c = t210;
    *(uint8_t*)0x7fff001fee7b = t211;
    *(uint8_t*)0x7fff001fee7a = t212;
    *(uint8_t*)0x7fff001fee79 = t213;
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
    *(uint8_t*)0x7fff001fee27 = t214;
    *(uint8_t*)0x7fff001fee26 = t215;
    *(uint8_t*)0x7fff001fee25 = t216;
    *(uint8_t*)0x7fff001fee24 = t217;
    *(uint8_t*)0x7fff001fee23 = t218;
    *(uint8_t*)0x7fff001fee22 = t219;
    *(uint8_t*)0x7fff001fee21 = t220;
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
    *(uint8_t*)0x7fff001feebf = t221;
    *(uint8_t*)0x7fff001feebe = t222;
    *(uint8_t*)0x7fff001feebd = t223;
    *(uint8_t*)0x7fff001feebc = t224;
    *(uint8_t*)0x7fff001feebb = t225;
    *(uint8_t*)0x7fff001feeba = t226;
    *(uint8_t*)0x7fff001feeb9 = t227;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t228;
    *(uint8_t*)0x7fff001feec6 = t229;
    *(uint8_t*)0x7fff001feec5 = t230;
    *(uint8_t*)0x7fff001feec4 = t231;
    *(uint8_t*)0x7fff001feec3 = t232;
    *(uint8_t*)0x7fff001feec2 = t233;
    *(uint8_t*)0x7fff001feec1 = t234;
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
    *(uint8_t*)0x7fff001feee7 = t235;
    *(uint8_t*)0x7fff001feee6 = t236;
    *(uint8_t*)0x7fff001feee5 = t237;
    *(uint8_t*)0x7fff001feee4 = t238;
    *(uint8_t*)0x7fff001feee3 = t239;
    *(uint8_t*)0x7fff001feee2 = t240;
    *(uint8_t*)0x7fff001feee1 = t241;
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
    *(uint8_t*)0x7fff001feeff = t242;
    *(uint8_t*)0x7fff001feefe = t243;
    *(uint8_t*)0x7fff001feefd = t244;
    *(uint8_t*)0x7fff001feefc = t245;
    *(uint8_t*)0x7fff001feefb = t246;
    *(uint8_t*)0x7fff001feefa = t247;
    *(uint8_t*)0x7fff001feef9 = t248;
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
    *(uint8_t*)0x7fff001fef0f = t249;
    *(uint8_t*)0x7fff001fef0e = t250;
    *(uint8_t*)0x7fff001fef0d = t251;
    *(uint8_t*)0x7fff001fef0c = t252;
    *(uint8_t*)0x7fff001fef0b = t253;
    *(uint8_t*)0x7fff001fef0a = t254;
    *(uint8_t*)0x7fff001fef09 = t255;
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
    *(uint8_t*)0x7fff001fef37 = t256;
    *(uint8_t*)0x7fff001fef36 = t257;
    *(uint8_t*)0x7fff001fef35 = t258;
    *(uint8_t*)0x7fff001fef34 = t259;
    *(uint8_t*)0x7fff001fef33 = t260;
    *(uint8_t*)0x7fff001fef32 = t261;
    *(uint8_t*)0x7fff001fef31 = t262;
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
    *(uint8_t*)0x7fff001fef67 = t263;
    *(uint8_t*)0x7fff001fef66 = t264;
    *(uint8_t*)0x7fff001fef65 = t265;
    *(uint8_t*)0x7fff001fef64 = t266;
    *(uint8_t*)0x7fff001fef63 = t267;
    *(uint8_t*)0x7fff001fef62 = t268;
    *(uint8_t*)0x7fff001fef61 = t269;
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
    *(uint8_t*)0x7fff001fef7f = t270;
    *(uint8_t*)0x7fff001fef7e = t271;
    *(uint8_t*)0x7fff001fef7d = t272;
    *(uint8_t*)0x7fff001fef7c = t273;
    *(uint8_t*)0x7fff001fef7b = t274;
    *(uint8_t*)0x7fff001fef7a = t275;
    *(uint8_t*)0x7fff001fef79 = t276;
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
    *(uint8_t*)0x7fff001fefbf = t277;
    *(uint8_t*)0x7fff001fefbe = t278;
    *(uint8_t*)0x7fff001fefbd = t279;
    *(uint8_t*)0x7fff001fefbc = t280;
    *(uint8_t*)0x7fff001fefbb = t281;
    *(uint8_t*)0x7fff001fefba = t282;
    *(uint8_t*)0x7fff001fefb9 = t283;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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

    // 0x1803a30a8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1811ce473: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1811ce484: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e51c67: push rbp
    *(uint8_t*)0x7fff001fee37 = t277;
    *(uint8_t*)0x7fff001fee36 = t278;
    *(uint8_t*)0x7fff001fee35 = t279;
    *(uint8_t*)0x7fff001fee34 = t280;
    *(uint8_t*)0x7fff001fee33 = t281;
    *(uint8_t*)0x7fff001fee32 = t282;
    *(uint8_t*)0x7fff001fee31 = t283;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e51c76: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x29;
    *(uint8_t*)0x7fff001fed4e = 0x67;
    *(uint8_t*)0x7fff001fed4d = 0xcb;
    *(uint8_t*)0x7fff001fed4c = 0x1d;
    *(uint8_t*)0x7fff001fed4b = 0x7a;
    *(uint8_t*)0x7fff001fed4a = 0xb2;
    *(uint8_t*)0x7fff001fed49 = 0x66;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x180e51c82: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t284;
    *(uint8_t*)0x7fff001fee16 = t285;
    *(uint8_t*)0x7fff001fee15 = t286;
    *(uint8_t*)0x7fff001fee14 = t287;
    *(uint8_t*)0x7fff001fee13 = t288;
    *(uint8_t*)0x7fff001fee12 = t289;
    *(uint8_t*)0x7fff001fee11 = t290;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x180e51c8b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t291;
    *(uint8_t*)0x7fff001fedae = t292;
    *(uint8_t*)0x7fff001fedad = t293;
    *(uint8_t*)0x7fff001fedac = t294;
    *(uint8_t*)0x7fff001fedab = t295;
    *(uint8_t*)0x7fff001fedaa = t296;
    *(uint8_t*)0x7fff001feda9 = t297;
    *(uint64_t*)0x7fff001feda8 = v2818;

    // 0x180e51c97: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v2831;

    // 0x180e51cba: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1783fd2f315585be;

    // 0x180e51cc3: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2865;

    // 0x180e51cd4: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2884;

    // 0x180e51d24: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t298;
    *(uint8_t*)0x7fff001fed56 = t299;
    *(uint8_t*)0x7fff001fed55 = t300;
    *(uint8_t*)0x7fff001fed54 = t301;
    *(uint8_t*)0x7fff001fed53 = t302;
    *(uint8_t*)0x7fff001fed52 = t303;
    *(uint8_t*)0x7fff001fed51 = t304;
    *(uint64_t*)0x7fff001fed50 = v2981;

    // 0x180e51d37: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t305;
    *(uint8_t*)0x7fff001feda6 = t306;
    *(uint8_t*)0x7fff001feda5 = t307;
    *(uint8_t*)0x7fff001feda4 = t308;
    *(uint8_t*)0x7fff001feda3 = t309;
    *(uint8_t*)0x7fff001feda2 = t310;
    *(uint8_t*)0x7fff001feda1 = t311;
    *(uint64_t*)0x7fff001feda0 = v2998;

    // 0x180e51d46: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t312;
    *(uint8_t*)0x7fff001fed86 = t313;
    *(uint8_t*)0x7fff001fed85 = t314;
    *(uint8_t*)0x7fff001fed84 = t315;
    *(uint8_t*)0x7fff001fed83 = t316;
    *(uint8_t*)0x7fff001fed82 = t317;
    *(uint8_t*)0x7fff001fed81 = t318;
    *(uint64_t*)0x7fff001fed80 = v3011;

    // 0x180e51d55: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t319;
    *(uint8_t*)0x7fff001fed7e = t320;
    *(uint8_t*)0x7fff001fed7d = t321;
    *(uint8_t*)0x7fff001fed7c = t322;
    *(uint8_t*)0x7fff001fed7b = t323;
    *(uint8_t*)0x7fff001fed7a = t324;
    *(uint8_t*)0x7fff001fed79 = t325;
    *(uint64_t*)0x7fff001fed78 = v3024;

    // 0x180e51d64: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t326;
    *(uint8_t*)0x7fff001fed5e = t327;
    *(uint8_t*)0x7fff001fed5d = t328;
    *(uint8_t*)0x7fff001fed5c = t329;
    *(uint8_t*)0x7fff001fed5b = t330;
    *(uint8_t*)0x7fff001fed5a = t331;
    *(uint8_t*)0x7fff001fed59 = t332;
    *(uint64_t*)0x7fff001fed58 = v3037;

    // 0x180e51d73: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t333;
    *(uint8_t*)0x7fff001fee1e = t334;
    *(uint8_t*)0x7fff001fee1d = t335;
    *(uint8_t*)0x7fff001fee1c = t336;
    *(uint8_t*)0x7fff001fee1b = t337;
    *(uint8_t*)0x7fff001fee1a = t338;
    *(uint8_t*)0x7fff001fee19 = t339;
    *(uint64_t*)0x7fff001fee18 = v3050;

    // 0x180e51d7f: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3063;

    // 0x180e51db0: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180e51db7: cmp r10, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e51df9: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x180e51e4d: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v3076;

    // 0x180e51eeb: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3540;

    // 0x180e51f08: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0xe7;
    *(uint8_t*)0x7fff001fed9e = 0x96;
    *(uint8_t*)0x7fff001fed9d = 0xe5;
    *(uint8_t*)0x7fff001fed9c = 0x9a;
    *(uint8_t*)0x7fff001fed9b = 0xb4;
    *(uint8_t*)0x7fff001fed9a = 0x20;
    *(uint8_t*)0x7fff001fed99 = 0x56;
    *(uint64_t*)0x7fff001fed98 = v2846;

    // 0x180e51f0f: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x7ee4f3be977146e1;

    // 0x180e51f22: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x7ee4f3be977146e2;

    // 0x180e51f53: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3646;

    // 0x180e51f5e: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3615;

    // 0x180e51f7e: lea r11d, [rcx + 8]
    *(bytes<0>*)<sym> = t340;

    // 0x180e51f87: and r11d, ebx
    *(bytes<0>*)<sym> = t341;

    // 0x180e51f96: cmp r11d, 8
    *(bytes<0>*)<sym> = t342;

    // 0x180e51f9d: add eax, ecx
    *(bytes<0>*)<sym> = t343;

    // 0x180e51fb0: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t344;

    // 0x180e51fbc: movzx eax, cl
    *(bytes<0>*)<sym> = t345;
    *(bytes<0>*)<sym> = t346;

    // 0x180e51ff4: cmp r15, rax
    *(bytes<0>*)<sym> = v3870;

    // 0x180e5201d: cmp edi, eax
    *(bytes<0>*)<sym> = 0x14;

    // 0x180e52035: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3706;

    // 0x180e52040: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e52078: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4034;

    // 0x180e52085: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e5208e: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e520b1: test r12d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e520c6: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e520cd: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e52159: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e5219c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e521df: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e521ea: mov dword ptr [rbp - 0x38], ecx
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x180e5221e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4697;

    // 0x180e52296: mov qword ptr [rax + r11], rdx
    *(uint8_t*)0x7fff001ff027 = t347;
    *(uint8_t*)0x7fff001ff026 = t348;
    *(uint8_t*)0x7fff001ff025 = t349;
    *(uint8_t*)0x7fff001ff024 = t350;
    *(uint8_t*)0x7fff001ff023 = t351;
    *(uint8_t*)0x7fff001ff022 = t352;
    *(uint8_t*)0x7fff001ff021 = t353;
    *(uint64_t*)0x7fff001ff020 = v4836;

    // 0x180e52386: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t354;
    *(uint8_t*)0x7fff001fedce = t355;
    *(uint8_t*)0x7fff001fedcd = t356;
    *(uint8_t*)0x7fff001fedcc = t357;
    *(uint8_t*)0x7fff001fedcb = t358;
    *(uint8_t*)0x7fff001fedca = t359;
    *(uint8_t*)0x7fff001fedc9 = t360;
    *(uint64_t*)0x7fff001fedc8 = v5123;

    // 0x180e523ca: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t361;
    *(uint8_t*)0x7fff001fedde = t362;
    *(uint8_t*)0x7fff001feddd = t363;
    *(uint8_t*)0x7fff001feddc = t364;
    *(uint8_t*)0x7fff001feddb = t365;
    *(uint8_t*)0x7fff001fedda = t366;
    *(uint8_t*)0x7fff001fedd9 = t367;
    *(uint64_t*)0x7fff001fedd8 = v5203;

    // 0x180e523d6: and eax, edi
    *(bytes<0>*)<sym> = t368;

    // 0x180e523db: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t369;
    *(uint8_t*)0x7fff001fee0e = t370;
    *(uint8_t*)0x7fff001fee0d = t371;
    *(uint8_t*)0x7fff001fee0c = t372;
    *(uint8_t*)0x7fff001fee0b = t373;
    *(uint8_t*)0x7fff001fee0a = t374;
    *(uint8_t*)0x7fff001fee09 = t375;
    *(uint64_t*)0x7fff001fee08 = v5226;

    // 0x180e52496: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v5446;

    // 0x180e524da: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5526;

    // 0x180e524eb: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5548;

    // 0x180e5251e: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v5619;

    // 0x180e52575: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5731;

    // 0x180e526ce: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6113;

    // 0x180e52774: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6304;

    // 0x180e5277c: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6317;

    // 0x180e52783: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6330;

    // 0x180e527de: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x59775286d7a4034a;

    // 0x180e52821: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x88;
    *(uint8_t*)0x7fff001fedbe = 0x2d;
    *(uint8_t*)0x7fff001fedbd = 0xca;
    *(uint8_t*)0x7fff001fedbc = 0x65;
    *(uint8_t*)0x7fff001fedbb = 0x41;
    *(uint8_t*)0x7fff001fedba = 0xa2;
    *(uint8_t*)0x7fff001fedb9 = 0xed;
    *(uint64_t*)0x7fff001fedb8 = v6518;

    // 0x180e52858: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6467;

    // 0x180e52866: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t376;
    *(uint8_t*)0x7fff001fee26 = t377;
    *(uint8_t*)0x7fff001fee25 = t378;
    *(uint8_t*)0x7fff001fee24 = t379;
    *(uint8_t*)0x7fff001fee23 = t380;
    *(uint8_t*)0x7fff001fee22 = t381;
    *(uint8_t*)0x7fff001fee21 = t382;
    *(uint64_t*)0x7fff001fee20 = v6621;

    // 0x180e5287a: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6659;

    // 0x180e52890: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t383;
    *(uint8_t*)0x7fff001fed1e = t384;
    *(uint8_t*)0x7fff001fed1d = t385;
    *(uint8_t*)0x7fff001fed1c = t386;
    *(uint8_t*)0x7fff001fed1b = t387;
    *(uint8_t*)0x7fff001fed1a = t388;
    *(uint8_t*)0x7fff001fed19 = t389;
    *(uint64_t*)0x7fff001fed18 = v6693;

    // 0x180e52a54: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t390;
    *(uint8_t*)0x7fff001fee16 = t391;
    *(uint8_t*)0x7fff001fee15 = t392;
    *(uint8_t*)0x7fff001fee14 = t393;
    *(uint8_t*)0x7fff001fee13 = t394;
    *(uint8_t*)0x7fff001fee12 = t395;
    *(uint8_t*)0x7fff001fee11 = t396;
    *(uint64_t*)0x7fff001fee10 = v7230;

    // 0x180e52a6e: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = t397;
    *(uint8_t*)0x7fff001fee46 = t398;
    *(uint8_t*)0x7fff001fee45 = t399;
    *(uint8_t*)0x7fff001fee44 = t400;
    *(uint8_t*)0x7fff001fee43 = t401;
    *(uint8_t*)0x7fff001fee42 = t402;
    *(uint8_t*)0x7fff001fee41 = t403;
    *(uint64_t*)0x7fff001fee40 = v7267;

    // 0x180e52a71: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t404;
    *(uint8_t*)0x7fff001fee4e = t405;
    *(uint8_t*)0x7fff001fee4d = t406;
    *(uint8_t*)0x7fff001fee4c = t407;
    *(uint8_t*)0x7fff001fee4b = t408;
    *(uint8_t*)0x7fff001fee4a = t409;
    *(uint8_t*)0x7fff001fee49 = t410;
    *(uint64_t*)0x7fff001fee48 = v6753;

    // 0x180e52a75: mov qword ptr [rcx + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t411;
    *(uint8_t*)0x7fff001fee7e = t412;
    *(uint8_t*)0x7fff001fee7d = t413;
    *(uint8_t*)0x7fff001fee7c = t414;
    *(uint8_t*)0x7fff001fee7b = t415;
    *(uint8_t*)0x7fff001fee7a = t416;
    *(uint8_t*)0x7fff001fee79 = t417;
    *(uint64_t*)0x7fff001fee78 = v7220;

    // 0x180e52aa1: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t418;
    *(uint8_t*)0x7fff001feda6 = t419;
    *(uint8_t*)0x7fff001feda5 = t420;
    *(uint8_t*)0x7fff001feda4 = t421;
    *(uint8_t*)0x7fff001feda3 = t422;
    *(uint8_t*)0x7fff001feda2 = t423;
    *(uint8_t*)0x7fff001feda1 = t424;
    *(uint64_t*)0x7fff001feda0 = v7325;

    // 0x180e52aaf: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t425;
    *(uint8_t*)0x7fff001fedae = t426;
    *(uint8_t*)0x7fff001fedad = t427;
    *(uint8_t*)0x7fff001fedac = t428;
    *(uint8_t*)0x7fff001fedab = t429;
    *(uint8_t*)0x7fff001fedaa = t430;
    *(uint8_t*)0x7fff001feda9 = t431;
    *(uint64_t*)0x7fff001feda8 = v7346;

    // 0x180e52acc: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t432;
    *(uint8_t*)0x7fff001fedd6 = t433;
    *(uint8_t*)0x7fff001fedd5 = t434;
    *(uint8_t*)0x7fff001fedd4 = t435;
    *(uint8_t*)0x7fff001fedd3 = t436;
    *(uint8_t*)0x7fff001fedd2 = t437;
    *(uint8_t*)0x7fff001fedd1 = t438;
    *(uint64_t*)0x7fff001fedd0 = v7372;

    // 0x180e52ae4: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t439;
    *(uint8_t*)0x7fff001fedce = t440;
    *(uint8_t*)0x7fff001fedcd = t441;
    *(uint8_t*)0x7fff001fedcc = t442;
    *(uint8_t*)0x7fff001fedcb = t443;
    *(uint8_t*)0x7fff001fedca = t444;
    *(uint8_t*)0x7fff001fedc9 = t445;
    *(uint64_t*)0x7fff001fedc8 = v7411;

    // 0x180e52af9: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t446;
    *(uint8_t*)0x7fff001fedc6 = t447;
    *(uint8_t*)0x7fff001fedc5 = t448;
    *(uint8_t*)0x7fff001fedc4 = t449;
    *(uint8_t*)0x7fff001fedc3 = t450;
    *(uint8_t*)0x7fff001fedc2 = t451;
    *(uint8_t*)0x7fff001fedc1 = t452;
    *(uint64_t*)0x7fff001fedc0 = v7435;

    // 0x180e52b2a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t453;
    *(uint8_t*)0x7fff001fed86 = t454;
    *(uint8_t*)0x7fff001fed85 = t455;
    *(uint8_t*)0x7fff001fed84 = t456;
    *(uint8_t*)0x7fff001fed83 = t457;
    *(uint8_t*)0x7fff001fed82 = t458;
    *(uint8_t*)0x7fff001fed81 = t459;
    *(uint64_t*)0x7fff001fed80 = v7479;

    // 0x180e52b53: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t460;
    *(uint8_t*)0x7fff001fedde = t461;
    *(uint8_t*)0x7fff001feddd = t462;
    *(uint8_t*)0x7fff001feddc = t463;
    *(uint8_t*)0x7fff001feddb = t464;
    *(uint8_t*)0x7fff001fedda = t465;
    *(uint8_t*)0x7fff001fedd9 = t466;
    *(uint64_t*)0x7fff001fedd8 = v7532;

    // 0x180e52b5d: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t467;
    *(uint8_t*)0x7fff001fed36 = t468;
    *(uint8_t*)0x7fff001fed35 = t469;
    *(uint8_t*)0x7fff001fed34 = t470;
    *(uint8_t*)0x7fff001fed33 = t471;
    *(uint8_t*)0x7fff001fed32 = t472;
    *(uint8_t*)0x7fff001fed31 = t473;
    *(uint64_t*)0x7fff001fed30 = v7551;

    // 0x180e52b78: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t474;
    *(uint8_t*)0x7fff001fed2e = t475;
    *(uint8_t*)0x7fff001fed2d = t476;
    *(uint8_t*)0x7fff001fed2c = t477;
    *(uint8_t*)0x7fff001fed2b = t478;
    *(uint8_t*)0x7fff001fed2a = t479;
    *(uint8_t*)0x7fff001fed29 = t480;
    *(uint64_t*)0x7fff001fed28 = v7581;

    // 0x180e52ba1: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t481;
    *(uint8_t*)0x7fff001fed7e = t482;
    *(uint8_t*)0x7fff001fed7d = t483;
    *(uint8_t*)0x7fff001fed7c = t484;
    *(uint8_t*)0x7fff001fed7b = t485;
    *(uint8_t*)0x7fff001fed7a = t486;
    *(uint8_t*)0x7fff001fed79 = t487;
    *(uint64_t*)0x7fff001fed78 = v7624;

    // 0x180e52bc1: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7659;

    // 0x180e52bef: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7700;

    // 0x180e52c07: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7735;

    // 0x180e52c25: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7776;

    // 0x180e52c45: and r11d, edx
    *(bytes<0>*)<sym> = t488;

    // 0x180e52c8a: mov qword ptr [r9 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t489;
    *(uint8_t*)0x7fff001feebe = t490;
    *(uint8_t*)0x7fff001feebd = t491;
    *(uint8_t*)0x7fff001feebc = t492;
    *(uint8_t*)0x7fff001feebb = t493;
    *(uint8_t*)0x7fff001feeba = t494;
    *(uint8_t*)0x7fff001feeb9 = t495;
    *(uint64_t*)0x7fff001feeb8 = v7907;

    // 0x180e52cf3: mov qword ptr [r9 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t496;
    *(uint8_t*)0x7fff001feec6 = t497;
    *(uint8_t*)0x7fff001feec5 = t498;
    *(uint8_t*)0x7fff001feec4 = t499;
    *(uint8_t*)0x7fff001feec3 = t500;
    *(uint8_t*)0x7fff001feec2 = t501;
    *(uint8_t*)0x7fff001feec1 = t502;
    *(uint64_t*)0x7fff001feec0 = v8043;

    // 0x180e52d4c: mov qword ptr [r9 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t503;
    *(uint8_t*)0x7fff001fef0e = t504;
    *(uint8_t*)0x7fff001fef0d = t505;
    *(uint8_t*)0x7fff001fef0c = t506;
    *(uint8_t*)0x7fff001fef0b = t507;
    *(uint8_t*)0x7fff001fef0a = t508;
    *(uint8_t*)0x7fff001fef09 = t509;
    *(uint64_t*)0x7fff001fef08 = v8180;

    // 0x180e52dda: mov qword ptr [r13 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t510;
    *(uint8_t*)0x7fff001fef36 = t511;
    *(uint8_t*)0x7fff001fef35 = t512;
    *(uint8_t*)0x7fff001fef34 = t513;
    *(uint8_t*)0x7fff001fef33 = t514;
    *(uint8_t*)0x7fff001fef32 = t515;
    *(uint8_t*)0x7fff001fef31 = t516;
    *(uint64_t*)0x7fff001fef30 = v8332;

    // 0x180e52df4: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8383;

    // 0x180e52e3a: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t517;
    *(uint8_t*)0x7fff001fefde = t518;
    *(uint8_t*)0x7fff001fefdd = t519;
    *(uint8_t*)0x7fff001fefdc = t520;
    *(uint8_t*)0x7fff001fefdb = t521;
    *(uint8_t*)0x7fff001fefda = t522;
    *(uint8_t*)0x7fff001fefd9 = t523;
    *(uint64_t*)0x7fff001fefd8 = v8464;

    // 0x180e52e5f: mov qword ptr [r13 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x80;
    *(uint8_t*)0x7fff001fefe2 = 0x40;
    *(uint8_t*)0x7fff001fefe1 = 0xb8;
    *(uint64_t*)0x7fff001fefe0 = v8505;

    // 0x1803a6bc7: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x6b;
    *(uint64_t*)0x7fff001fee38 = 0x1803a6bcc;

    // 0x1803a6bd4: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x6b;
    *(uint64_t*)0x7fff001feff8 = 0x1803a6bd6;

    // 0x44ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
