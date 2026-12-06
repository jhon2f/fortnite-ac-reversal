# Devirtualized pseudocode — chain bdll_1803ca2e4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ca2e4` |
| seed | `0x72104d329d758294` |
| insns_emulated | `1389` |
| expected_insns | `1147` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1255 |
| raw mem_writes | 1380 |
| stmts after lifting | 2635 |
| constant-only writes before fold | 1415 |
| constant-only writes after fold  | 1415 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 931 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x4
   r13 = 0x0
   rsp = 0x7fff001feee0
   rip = 0x18000fc0a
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
   t81 = (v6570 + v6562)
   t82 = (v6348 + v2792)
   t83 = (v6596 + v6588)
   t84 = -(v6677)
   t85 = (v6691 >> 0xe)
   t86 = (v6693 - v6677)
   t87 = (v6765 ^ v6761)
   t88 = (v6767 * v6761)
   t89 = (v6778 >> 0x3c)
   t90 = (v6787 >> 0x20)
   t91 = (v6789 >> (zext<64>(extract<7:0>(v6780)) & 0x3f))
   t92 = (v6763 ^ v6803)
   t93 = (v6805 * v6803)
   t94 = (v6816 >> 0x3c)
   t95 = (v6825 >> 0x20)
   t96 = (v6827 >> (zext<64>(extract<7:0>(v6818)) & 0x3f))
   t97 = (v6796 ^ v6774)
   t98 = (v6841 * v6761)
   t99 = (v6834 ^ v6812)
  t100 = (v6852 * v6803)
  t101 = (v6859 ^ v6848)
  t102 = (v6870 ^ v6863)
  t103 = (v6879 - v6872)
  t104 = (v6889 + v6881)
  t105 = (v6906 | v5123)
  t106 = concat(0x0, ((v6913 == 0) ? 0x1 : 0x0))
  t107 = (v6924 * v6891)
  t108 = (v6872 + v6926)
  t109 = (v6932 - v6939)
  t110 = (v6995 + v6947)
  t111 = (v6939 + v7074)
  t112 = (v7080 - v7087)
  t113 = (v7097 + v7089)
  t114 = (v7109 - v6939)
  t115 = (v7116 - v7074)
  t116 = (v7128 - v7124)
  t117 = (v7144 + v7136)
  t118 = (v7074 + v6926)
  t119 = (v6891 - v7154)
  t120 = (v7162 - v7124)
  t121 = (v7124 + v7087)
  t122 = (v7206 + v7198)
  t123 = (v7228 - v2981)
  t124 = (v7304 ^ v6863)
  t125 = (v7313 - v7306)
  t126 = (v7323 + v7315)
  t127 = (v7344 * v7325)
  t128 = (v7306 + v7346)
  t129 = (v7363 - v7372)
  t130 = (v7399 + v7380)
  t131 = (v7372 + v7411)
  t132 = (v7428 - v7435)
  t133 = (v7456 + v7448)
  t134 = (v6917 * v7479)
  t135 = -(v7498)
  t136 = (v7530 + v7524)
  t137 = (v7524 + v7498)
  t138 = (v7574 + v3050)
  t139 = (v7643 - v7589)
  t140 = (v7676 * v7684)
  t141 = (v7690 + v7686)
  t142 = (v7756 - v7754)
  t143 = (v7758 + v7766)
  t144 = zext<?>(v7832)
  t145 = (v7833 | v7825)
  t146 = (v7840 * v7230)
  t147 = (v7853 - v7851)
  t148 = (v7855 - v7847)
  t149 = (v7851 + v7877)
  t150 = -(v7877)
  t151 = (v7930 - v7372)
  t152 = (v7937 - v7945)
  t153 = (v7947 - v7813)
  t154 = (v7963 + v7955)
  t155 = (v7945 + v7346)
  t156 = (v7981 - v7973)
  t157 = (v7983 - v7813)
  t158 = (v7813 + v7435)
  t159 = (v8029 + v8021)
  t160 = -(v7754)
  t161 = (v8064 - v7817)
  t162 = (v8084 - v7754)
  t163 = (v8086 - v7817)
  t164 = (v8116 - v7551)
  t165 = (v8126 + v7817)
  t166 = (v8118 - v7817)
  t167 = (v8201 - v7821)
  t168 = (v8247 * v8249)
  t169 = (v8249 + v8255)
  t170 = (v8255 - v8271)
  t171 = (v8307 + v8299)
  t172 = (v8404 - v8406)
  t173 = (v8408 + v6518)
  t174 = (v8432 + v8424)
  t175 = (v8450 + v8442)
  t176 = (v8532 + v8524)
  t177 = (v8251 + v8483)
  t178 = (v8554 + v8271)
  t179 = (v8570 + v6621)
  t180 = (v8588 + v8578)
  t181 = zext<?>(v8814)
  t182 = (v8821 * v8819)
  t183 = (v8827 >> 0x20)
  t184 = (v8836 >> 0x3c)
  t185 = (v8829 >> (zext<64>(extract<7:0>(v8838)) & 0x3f))
  t186 = (v8845 ^ v8823)
  t187 = (v8854 * v8819)
  t188 = (v8861 ^ v8648)
  t189 = (v8879 * v8865)
  t190 = (v8885 ^ v8881)
  t191 = (v8894 * v8865)
  t192 = (v8900 ^ v8896)
  t193 = (v8909 * v8865)
  t194 = (v8915 ^ v8911)
  t195 = (v8924 * v8865)
  t196 = zext<?>(v8937)
  t197 = (v8887 ^ v8938)
  t198 = (v8940 * v8902)
  t199 = (v8959 ^ v8951)
  t200 = zext<?>(v8977)
  t201 = (v8947 ^ v8978)
  t202 = (v8980 * v8902)
  t203 = (v8951 + v8917)
  t204 = (v8999 ^ v8991)
  t205 = zext<?>(v9017)
  t206 = (v8987 ^ v9018)
  t207 = (v9020 * v8902)
  t208 = (v8991 + v8917)
  t209 = (v9039 ^ v9031)
  t210 = zext<?>(v9057)
  t211 = (v9027 ^ v9058)
  t212 = (v9060 * v8902)
  t213 = (v9031 + v8917)
  t214 = (v9079 ^ v9071)
  t215 = (v8926 ^ v8852)
  t216 = zext<?>(v9113)
  t217 = (v9156 * v8865)
  t218 = (v9162 ^ v8648)
  t219 = (v9175 ^ v9158)
  t220 = (v9189 * v8865)
  t221 = (v9195 ^ v9191)
  t222 = (v9204 * v8865)
  t223 = (v9210 - v9206)
  t224 = (v9318 * v9316)
  t225 = (v9324 >> 0x20)
  t226 = (v9333 >> 0x3c)
  t227 = (v9326 >> (zext<64>(extract<7:0>(v9335)) & 0x3f))
  t228 = (v9342 ^ v9320)
  t229 = (v9349 * v9316)
  t230 = (v9356 ^ v9314)
  t231 = (v9367 * v9360)
  t232 = -(v9369)
  t233 = (v9385 * v9360)
  t234 = -(v9387)
  t235 = (v9403 * v9360)
  t236 = -(v9405)
  t237 = (v9421 * v9360)
  t238 = -(v9423)
  t239 = (v9439 * v9360)
  t240 = (v9445 ^ v9314)
  t241 = (v9447 ^ v9441)
  t242 = (v9461 * v9360)
  t243 = (v9467 - v9463)
  t244 = (v9531 * v9529)
  t245 = (v9537 >> 0x20)
  t246 = (v9546 >> 0x3c)
  t247 = (v9539 >> (zext<64>(extract<7:0>(v9548)) & 0x3f))
  t248 = (v9555 ^ v9533)
  t249 = (v9562 * v9529)
  t250 = (v9569 ^ v9454)
  t251 = (v9580 * v9573)
  t252 = (v9586 ^ v9582)
  t253 = (v9595 * v9573)
  t254 = (v9601 ^ v9597)
  t255 = (v9610 * v9573)
  t256 = (v9616 ^ v9612)
  t257 = extract<63:56>(v2059)
  t258 = extract<55:48>(v2059)
  t259 = extract<47:40>(v2059)
  t260 = extract<39:32>(v2059)
  t261 = extract<31:24>(v2059)
  t262 = extract<23:16>(v2059)
  t263 = extract<15:8>(v2059)
  t264 = extract<63:56>(v2050)
  t265 = extract<55:48>(v2050)
  t266 = extract<47:40>(v2050)
  t267 = extract<39:32>(v2050)
  t268 = extract<31:24>(v2050)
  t269 = extract<23:16>(v2050)
  t270 = extract<15:8>(v2050)
  t271 = extract<63:56>(v2056)
  t272 = extract<55:48>(v2056)
  t273 = extract<47:40>(v2056)
  t274 = extract<39:32>(v2056)
  t275 = extract<31:24>(v2056)
  t276 = extract<23:16>(v2056)
  t277 = extract<15:8>(v2056)
  t278 = extract<63:56>(v2048)
  t279 = extract<55:48>(v2048)
  t280 = extract<47:40>(v2048)
  t281 = extract<39:32>(v2048)
  t282 = extract<31:24>(v2048)
  t283 = extract<23:16>(v2048)
  t284 = extract<15:8>(v2048)
  t285 = extract<63:56>(v2049)
  t286 = extract<55:48>(v2049)
  t287 = extract<47:40>(v2049)
  t288 = extract<39:32>(v2049)
  t289 = extract<31:24>(v2049)
  t290 = extract<23:16>(v2049)
  t291 = extract<15:8>(v2049)
  t292 = extract<63:56>(v2055)
  t293 = extract<55:48>(v2055)
  t294 = extract<47:40>(v2055)
  t295 = extract<39:32>(v2055)
  t296 = extract<31:24>(v2055)
  t297 = extract<23:16>(v2055)
  t298 = extract<15:8>(v2055)
  t299 = extract<63:56>(v2054)
  t300 = extract<55:48>(v2054)
  t301 = extract<47:40>(v2054)
  t302 = extract<39:32>(v2054)
  t303 = extract<31:24>(v2054)
  t304 = extract<23:16>(v2054)
  t305 = extract<15:8>(v2054)
  t306 = extract<63:56>(v2051)
  t307 = extract<55:48>(v2051)
  t308 = extract<47:40>(v2051)
  t309 = extract<39:32>(v2051)
  t310 = extract<31:24>(v2051)
  t311 = extract<23:16>(v2051)
  t312 = extract<15:8>(v2051)
  t313 = extract<63:56>(v2247)
  t314 = extract<55:48>(v2247)
  t315 = extract<47:40>(v2247)
  t316 = extract<39:32>(v2247)
  t317 = extract<31:24>(v2247)
  t318 = extract<23:16>(v2247)
  t319 = extract<15:8>(v2247)
  t320 = extract<63:56>(v2058)
  t321 = extract<55:48>(v2058)
  t322 = extract<47:40>(v2058)
  t323 = extract<39:32>(v2058)
  t324 = extract<31:24>(v2058)
  t325 = extract<23:16>(v2058)
  t326 = extract<15:8>(v2058)
  t327 = extract<63:56>(v2053)
  t328 = extract<55:48>(v2053)
  t329 = extract<47:40>(v2053)
  t330 = extract<39:32>(v2053)
  t331 = extract<31:24>(v2053)
  t332 = extract<23:16>(v2053)
  t333 = extract<15:8>(v2053)
  t334 = extract<63:56>(v2057)
  t335 = extract<55:48>(v2057)
  t336 = extract<47:40>(v2057)
  t337 = extract<39:32>(v2057)
  t338 = extract<31:24>(v2057)
  t339 = extract<23:16>(v2057)
  t340 = extract<15:8>(v2057)
  t341 = extract<63:56>(v2805)
  t342 = extract<55:48>(v2805)
  t343 = extract<47:40>(v2805)
  t344 = extract<39:32>(v2805)
  t345 = extract<31:24>(v2805)
  t346 = extract<23:16>(v2805)
  t347 = extract<15:8>(v2805)
  t348 = extract<63:56>(v2818)
  t349 = extract<55:48>(v2818)
  t350 = extract<47:40>(v2818)
  t351 = extract<39:32>(v2818)
  t352 = extract<31:24>(v2818)
  t353 = extract<23:16>(v2818)
  t354 = extract<15:8>(v2818)
  t355 = extract<63:56>(v2981)
  t356 = extract<55:48>(v2981)
  t357 = extract<47:40>(v2981)
  t358 = extract<39:32>(v2981)
  t359 = extract<31:24>(v2981)
  t360 = extract<23:16>(v2981)
  t361 = extract<15:8>(v2981)
  t362 = extract<63:56>(v2998)
  t363 = extract<55:48>(v2998)
  t364 = extract<47:40>(v2998)
  t365 = extract<39:32>(v2998)
  t366 = extract<31:24>(v2998)
  t367 = extract<23:16>(v2998)
  t368 = extract<15:8>(v2998)
  t369 = extract<63:56>(v3011)
  t370 = extract<55:48>(v3011)
  t371 = extract<47:40>(v3011)
  t372 = extract<39:32>(v3011)
  t373 = extract<31:24>(v3011)
  t374 = extract<23:16>(v3011)
  t375 = extract<15:8>(v3011)
  t376 = extract<63:56>(v3024)
  t377 = extract<55:48>(v3024)
  t378 = extract<47:40>(v3024)
  t379 = extract<39:32>(v3024)
  t380 = extract<31:24>(v3024)
  t381 = extract<23:16>(v3024)
  t382 = extract<15:8>(v3024)
  t383 = extract<63:56>(v3037)
  t384 = extract<55:48>(v3037)
  t385 = extract<47:40>(v3037)
  t386 = extract<39:32>(v3037)
  t387 = extract<31:24>(v3037)
  t388 = extract<23:16>(v3037)
  t389 = extract<15:8>(v3037)
  t390 = extract<63:56>(v3050)
  t391 = extract<55:48>(v3050)
  t392 = extract<47:40>(v3050)
  t393 = extract<39:32>(v3050)
  t394 = extract<31:24>(v3050)
  t395 = extract<23:16>(v3050)
  t396 = extract<15:8>(v3050)
  t397 = extract<31:0>((0x8 + v3708))
  t398 = (v3710 & 0xfffffff)
  t399 = (v3715 - 0x8)
  t400 = (extract<31:0>(v3727) + extract<31:0>(v3749))
  t401 = (v3751 & 0xfffffff)
  t402 = ((((v3743 == 1) ? 0x1 : 0x0) & ((v3790 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3778))
  t403 = zext<?>(v3809)
  t404 = extract<63:56>(v4836)
  t405 = extract<55:48>(v4836)
  t406 = extract<47:40>(v4836)
  t407 = extract<39:32>(v4836)
  t408 = extract<31:24>(v4836)
  t409 = extract<23:16>(v4836)
  t410 = extract<15:8>(v4836)
  t411 = extract<63:56>(v5123)
  t412 = extract<55:48>(v5123)
  t413 = extract<47:40>(v5123)
  t414 = extract<39:32>(v5123)
  t415 = extract<31:24>(v5123)
  t416 = extract<23:16>(v5123)
  t417 = extract<15:8>(v5123)
  t418 = extract<63:56>(v5203)
  t419 = extract<55:48>(v5203)
  t420 = extract<47:40>(v5203)
  t421 = extract<39:32>(v5203)
  t422 = extract<31:24>(v5203)
  t423 = extract<23:16>(v5203)
  t424 = extract<15:8>(v5203)
  t425 = (extract<31:0>(v5223) & extract<31:0>(v5141))
  t426 = extract<63:56>(v5226)
  t427 = extract<55:48>(v5226)
  t428 = extract<47:40>(v5226)
  t429 = extract<39:32>(v5226)
  t430 = extract<31:24>(v5225)
  t431 = extract<23:16>(v5225)
  t432 = extract<15:8>(v5225)
  t433 = extract<63:56>(v6621)
  t434 = extract<55:48>(v6621)
  t435 = extract<47:40>(v6621)
  t436 = extract<39:32>(v6621)
  t437 = extract<31:24>(v6621)
  t438 = extract<23:16>(v6621)
  t439 = extract<15:8>(v6621)
  t440 = extract<63:56>(v6693)
  t441 = extract<55:48>(v6693)
  t442 = extract<47:40>(v6693)
  t443 = extract<39:32>(v6693)
  t444 = extract<31:24>(v6693)
  t445 = extract<23:16>(v6693)
  t446 = extract<15:8>(v6693)
  t447 = extract<63:56>(v7230)
  t448 = extract<55:48>(v7230)
  t449 = extract<47:40>(v7230)
  t450 = extract<39:32>(v7230)
  t451 = extract<31:24>(v7230)
  t452 = extract<23:16>(v7230)
  t453 = extract<15:8>(v7230)
  t454 = extract<63:56>(v7267)
  t455 = extract<55:48>(v7267)
  t456 = extract<47:40>(v7267)
  t457 = extract<39:32>(v7267)
  t458 = extract<31:24>(v7267)
  t459 = extract<23:16>(v7267)
  t460 = extract<15:8>(v7267)
  t461 = extract<63:56>(v6753)
  t462 = extract<55:48>(v6753)
  t463 = extract<47:40>(v6753)
  t464 = extract<39:32>(v6753)
  t465 = extract<31:24>(v6753)
  t466 = extract<23:16>(v6753)
  t467 = extract<15:8>(v6753)
  t468 = extract<63:56>(v7220)
  t469 = extract<55:48>(v7220)
  t470 = extract<47:40>(v7220)
  t471 = extract<39:32>(v7220)
  t472 = extract<31:24>(v7220)
  t473 = extract<23:16>(v7220)
  t474 = extract<15:8>(v7220)
  t475 = extract<63:56>(v7325)
  t476 = extract<55:48>(v7325)
  t477 = extract<47:40>(v7325)
  t478 = extract<39:32>(v7325)
  t479 = extract<31:24>(v7325)
  t480 = extract<23:16>(v7325)
  t481 = extract<15:8>(v7325)
  t482 = extract<63:56>(v7346)
  t483 = extract<55:48>(v7346)
  t484 = extract<47:40>(v7346)
  t485 = extract<39:32>(v7346)
  t486 = extract<31:24>(v7346)
  t487 = extract<23:16>(v7346)
  t488 = extract<15:8>(v7346)
  t489 = extract<63:56>(v7372)
  t490 = extract<55:48>(v7372)
  t491 = extract<47:40>(v7372)
  t492 = extract<39:32>(v7372)
  t493 = extract<31:24>(v7372)
  t494 = extract<23:16>(v7372)
  t495 = extract<15:8>(v7372)
  t496 = extract<63:56>(v7411)
  t497 = extract<55:48>(v7411)
  t498 = extract<47:40>(v7411)
  t499 = extract<39:32>(v7411)
  t500 = extract<31:24>(v7411)
  t501 = extract<23:16>(v7411)
  t502 = extract<15:8>(v7411)
  t503 = extract<63:56>(v7435)
  t504 = extract<55:48>(v7435)
  t505 = extract<47:40>(v7435)
  t506 = extract<39:32>(v7435)
  t507 = extract<31:24>(v7435)
  t508 = extract<23:16>(v7435)
  t509 = extract<15:8>(v7435)
  t510 = extract<63:56>(v7479)
  t511 = extract<55:48>(v7479)
  t512 = extract<47:40>(v7479)
  t513 = extract<39:32>(v7479)
  t514 = extract<31:24>(v7479)
  t515 = extract<23:16>(v7479)
  t516 = extract<15:8>(v7479)
  t517 = extract<63:56>(v7532)
  t518 = extract<55:48>(v7532)
  t519 = extract<47:40>(v7532)
  t520 = extract<39:32>(v7532)
  t521 = extract<31:24>(v7532)
  t522 = extract<23:16>(v7532)
  t523 = extract<15:8>(v7532)
  t524 = extract<63:56>(v7551)
  t525 = extract<55:48>(v7551)
  t526 = extract<47:40>(v7551)
  t527 = extract<39:32>(v7551)
  t528 = extract<31:24>(v7551)
  t529 = extract<23:16>(v7551)
  t530 = extract<15:8>(v7551)
  t531 = extract<63:56>(v7581)
  t532 = extract<55:48>(v7581)
  t533 = extract<47:40>(v7581)
  t534 = extract<39:32>(v7581)
  t535 = extract<31:24>(v7581)
  t536 = extract<23:16>(v7581)
  t537 = extract<15:8>(v7581)
  t538 = extract<63:56>(v7624)
  t539 = extract<55:48>(v7624)
  t540 = extract<47:40>(v7624)
  t541 = extract<39:32>(v7624)
  t542 = extract<31:24>(v7624)
  t543 = extract<23:16>(v7624)
  t544 = extract<15:8>(v7624)
  t545 = (0x1 & v5225)
  t546 = extract<63:56>(v7907)
  t547 = extract<55:48>(v7907)
  t548 = extract<47:40>(v7907)
  t549 = extract<39:32>(v7907)
  t550 = extract<31:24>(v7907)
  t551 = extract<23:16>(v7907)
  t552 = extract<15:8>(v7907)
  t553 = extract<63:56>(v8043)
  t554 = extract<55:48>(v8043)
  t555 = extract<47:40>(v8043)
  t556 = extract<39:32>(v8043)
  t557 = extract<31:24>(v8043)
  t558 = extract<23:16>(v8043)
  t559 = extract<15:8>(v8043)
  t560 = extract<63:56>(v8180)
  t561 = extract<55:48>(v8180)
  t562 = extract<47:40>(v8180)
  t563 = extract<39:32>(v8180)
  t564 = extract<31:24>(v8180)
  t565 = extract<23:16>(v8180)
  t566 = extract<15:8>(v8180)
  t567 = extract<63:56>(v8464)
  t568 = extract<55:48>(v8464)
  t569 = extract<47:40>(v8464)
  t570 = extract<39:32>(v8464)
  t571 = extract<31:24>(v8464)
  t572 = extract<23:16>(v8464)
  t573 = extract<15:8>(v8464)
  t574 = extract<63:56>(v8654)
  t575 = extract<55:48>(v8654)
  t576 = extract<47:40>(v8654)
  t577 = extract<39:32>(v8654)
  t578 = extract<31:24>(v8654)
  t579 = extract<23:16>(v8654)
  t580 = extract<15:8>(v8654)
  t581 = extract<63:56>(v8658)
  t582 = extract<55:48>(v8658)
  t583 = extract<47:40>(v8658)
  t584 = extract<39:32>(v8658)
  t585 = extract<31:24>(v8658)
  t586 = extract<23:16>(v8658)
  t587 = extract<15:8>(v8658)
  t588 = extract<63:56>(v8678)
  t589 = extract<55:48>(v8678)
  t590 = extract<47:40>(v8678)
  t591 = extract<39:32>(v8678)
  t592 = extract<31:24>(v8678)
  t593 = extract<23:16>(v8678)
  t594 = extract<15:8>(v8678)
  t595 = extract<63:56>(v8674)
  t596 = extract<55:48>(v8674)
  t597 = extract<47:40>(v8674)
  t598 = extract<39:32>(v8674)
  t599 = extract<31:24>(v8674)
  t600 = extract<23:16>(v8674)
  t601 = extract<15:8>(v8674)
  t602 = extract<63:56>(v8632)
  t603 = extract<55:48>(v8632)
  t604 = extract<47:40>(v8632)
  t605 = extract<39:32>(v8632)
  t606 = extract<31:24>(v8632)
  t607 = extract<23:16>(v8632)
  t608 = extract<15:8>(v8632)
  t609 = extract<63:56>(v8688)
  t610 = extract<55:48>(v8688)
  t611 = extract<47:40>(v8688)
  t612 = extract<39:32>(v8688)
  t613 = extract<31:24>(v8688)
  t614 = extract<23:16>(v8688)
  t615 = extract<15:8>(v8688)
  t616 = extract<31:0>(v8638)
  t617 = extract<31:24>(v8638)
  t618 = extract<23:16>(v8638)
  t619 = extract<15:8>(v8638)
  t620 = extract<7:0>(v8638)
  t621 = zext<?>(v8876)
  t622 = (v8961 - v8852)
  t623 = zext<?>(v8875)
  t624 = (v9001 - v8852)
  t625 = zext<?>(v8874)
  t626 = (v9041 - v8852)
  t627 = zext<?>(v8873)
  t628 = (v9081 - v8852)
  t629 = extract<31:0>(v9106)
  t630 = extract<31:24>(v8660)
  t631 = extract<23:16>(v8660)
  t632 = extract<15:8>(v8660)
  t633 = extract<7:0>(v8660)
  t634 = extract<31:0>(v8660)
  t635 = extract<63:56>(v8648)
  t636 = extract<55:48>(v8648)
  t637 = extract<47:40>(v8648)
  t638 = extract<39:32>(v8648)
  t639 = extract<31:24>(v8648)
  t640 = extract<23:16>(v8648)
  t641 = extract<15:8>(v8648)
  t642 = extract<63:56>(v9067)
  t643 = extract<55:48>(v9067)
  t644 = extract<47:40>(v9067)
  t645 = extract<39:32>(v9067)
  t646 = extract<31:24>(v9067)
  t647 = extract<23:16>(v9067)
  t648 = extract<15:8>(v9067)
  t649 = extract<63:56>(v9106)
  t650 = extract<55:48>(v9106)
  t651 = extract<47:40>(v9106)
  t652 = extract<39:32>(v9106)
  t653 = extract<31:24>(v9106)
  t654 = extract<23:16>(v9106)
  t655 = extract<15:8>(v9106)
  t656 = extract<63:56>(v8865)
  t657 = extract<55:48>(v8865)
  t658 = extract<47:40>(v8865)
  t659 = extract<39:32>(v8865)
  t660 = extract<31:24>(v8865)
  t661 = extract<23:16>(v8865)
  t662 = extract<15:8>(v8865)
  t663 = extract<63:56>(v8917)
  t664 = extract<55:48>(v8917)
  t665 = extract<47:40>(v8917)
  t666 = extract<39:32>(v8917)
  t667 = extract<31:24>(v8917)
  t668 = extract<23:16>(v8917)
  t669 = extract<15:8>(v8917)
  t670 = extract<63:56>(v8817)
  t671 = extract<55:48>(v8817)
  t672 = extract<47:40>(v8817)
  t673 = extract<39:32>(v8817)
  t674 = extract<31:24>(v8817)
  t675 = extract<23:16>(v8817)
  t676 = extract<15:8>(v8817)
  t677 = extract<63:56>(v9312)
  t678 = extract<55:48>(v9312)
  t679 = extract<47:40>(v9312)
  t680 = extract<39:32>(v9312)
  t681 = extract<31:24>(v9312)
  t682 = extract<23:16>(v9312)
  t683 = extract<15:8>(v9312)
  t684 = extract<63:56>(v9314)
  t685 = extract<55:48>(v9314)
  t686 = extract<47:40>(v9314)
  t687 = extract<39:32>(v9314)
  t688 = extract<31:24>(v9314)
  t689 = extract<23:16>(v9314)
  t690 = extract<15:8>(v9314)
  t691 = (v9603 & v9588)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180893bd2: mov rax, qword ptr [r12]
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
    r14 = v6317;

    // 0x180e52787: add rbx, rdi
    rbx = t76;

    // 0x180e52794: sub r8, rbx
    r8 = t77;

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
    rcx = v6554;

    // 0x180e5283e: add rax, rcx
    rax = t81;

    // 0x180e52841: add rbx, qword ptr [rbp - 0xe8]
    rbx = t82;

    // 0x180e52848: add rbx, r8
    rbx = v6580;

    // 0x180e52855: add rcx, rbx
    rcx = t83;

    // 0x180e52863: add rcx, rax
    rcx = v6598;

    // 0x180e52873: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3646;

    // 0x180e5287e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2805;

    // 0x180e52882: sub rdx, rsi
    rdx = t84;

    // 0x180e5288a: mov rax, rsi
    rax = v6677;

    // 0x180e5288d: shr rax, cl
    rax = t85;

    // 0x180e52897: sub rax, rsi
    rax = t86;

    // 0x180e5289a: sub rax, rdx
    rax = v6711;

    // 0x180e528a2: add rax, rdx
    rax = v6687;

    // 0x180e528a5: lea rcx, [rax + rsi]
    rcx = v6677;

    // 0x180e528b0: add rax, rcx
    rax = v6739;

    // 0x180e528bd: mov r10, qword ptr [rbp - 0x18]
    r10 = v3050;

    // 0x180e528c1: mov r8, r10
    r8 = v6763;

    // 0x180e528c4: xor r8, rdx
    r8 = t87;

    // 0x180e528c7: imul r8, rdx
    r8 = t88;

    // 0x180e528cb: mov rcx, r8
    rcx = v6774;

    // 0x180e528ce: shr rcx, 0x3c
    rcx = t89;

    // 0x180e528d2: mov rdi, r8
    rdi = v6774;

    // 0x180e528d5: shr rdi, 0x20
    rdi = t90;

    // 0x180e528d9: shr rdi, cl
    rdi = t91;

    // 0x180e528e6: xor r10, r9
    r10 = t92;

    // 0x180e528e9: imul r10, r9
    r10 = t93;

    // 0x180e528ed: mov rcx, r10
    rcx = v6812;

    // 0x180e528f0: shr rcx, 0x3c
    rcx = t94;

    // 0x180e528f4: mov rsi, r10
    rsi = v6812;

    // 0x180e528f7: shr rsi, 0x20
    rsi = t95;

    // 0x180e528fb: shr rsi, cl
    rsi = t96;

    // 0x180e528fe: xor rdi, r8
    rdi = t97;

    // 0x180e52901: imul rdi, rdx
    rdi = t98;

    // 0x180e52905: xor rsi, r10
    rsi = t99;

    // 0x180e52908: imul rsi, r9
    rsi = t100;

    // 0x180e5290c: xor rsi, rdi
    rsi = t101;

    // 0x180e52919: xor r8, rsi
    r8 = t102;

    // 0x180e5291c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2818;

    // 0x180e52923: sub rcx, r8
    rcx = t103;

    // 0x180e52930: add rdi, rcx
    rdi = t104;

    // 0x180e52935: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5203;

    // 0x180e52939: or rcx, qword ptr [rbp - 0x68]
    rcx = t105;

    // 0x180e5293d: setne bl
    rbx = t106;

    // 0x180e52940: or rbx, qword ptr [rbp - 0x48]
    rbx = v6915;

    // 0x180e52944: mov r9, rbx
    r9 = v6917;

    // 0x180e52947: imul r9, rdi
    r9 = t107;

    // 0x180e52958: add r8, r9
    r8 = t108;

    // 0x180e5295b: sub rdx, r8
    rdx = t109;

    // 0x180e52968: mov r12, r15
    r12 = v4347;

    // 0x180e5296b: xor r12, r14
    r12 = v6955;

    // 0x180e52972: mov rcx, r12
    rcx = v6966;

    // 0x180e52979: mov r11, r12
    r11 = v6966;

    // 0x180e5298d: add r10, rdx
    r10 = t110;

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
    r11 = t111;

    // 0x180e529df: sub r14, r11
    r14 = t112;

    // 0x180e529ec: add rcx, r14
    rcx = t113;

    // 0x180e529fc: sub r14, r8
    r14 = t114;

    // 0x180e529ff: imul rcx, qword ptr [rbp - 0xc8]
    rcx = v7099;

    // 0x180e52a07: sub r14, r10
    r14 = t115;

    // 0x180e52a0a: sub r14, rcx
    r14 = t116;

    // 0x180e52a17: add r8, r14
    r8 = t117;

    // 0x180e52a1a: add r10, r9
    r10 = t118;

    // 0x180e52a1d: sub rdi, r10
    rdi = t119;

    // 0x180e52a20: sub rdi, rcx
    rdi = t120;

    // 0x180e52a23: add rcx, r11
    rcx = t121;

    // 0x180e52a2b: sub rdi, r8
    rdi = v7170;

    // 0x180e52a2e: add rcx, r8
    rcx = v7178;

    // 0x180e52a3b: add r8, rcx
    r8 = t122;

    // 0x180e52a46: add r8, rdi
    r8 = v7208;

    // 0x180e52a49: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2805;

    // 0x180e52a4d: sub rcx, qword ptr [rbp - 0xe0]
    rcx = t123;

    // 0x180e52a5b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5526;

    // 0x180e52a63: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2673;

    // 0x180e52a6a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6621;

    // 0x180e52a87: xor rdi, rsi
    rdi = t124;

    // 0x180e52a8a: mov rax, qword ptr [rbp - 0x90]
    rax = v2998;

    // 0x180e52a91: sub rax, rdi
    rax = t125;

    // 0x180e52a9e: add rcx, rax
    rcx = t126;

    // 0x180e52aa8: mov rsi, rbx
    rsi = v6917;

    // 0x180e52aab: imul rsi, rcx
    rsi = t127;

    // 0x180e52ac3: mov r8, r13
    r8 = v6286;

    // 0x180e52ac6: add rdi, rsi
    rdi = t128;

    // 0x180e52ac9: sub rax, rdi
    rax = t129;

    // 0x180e52ada: add rsi, rax
    rsi = t130;

    // 0x180e52add: mov rcx, r15
    rcx = v7072;

    // 0x180e52ae0: imul rsi, r15
    rsi = v7401;

    // 0x180e52af5: lea r9, [rdi + rsi]
    r9 = t131;

    // 0x180e52afd: sub rax, r9
    rax = t132;

    // 0x180e52b0a: add r15, rax
    r15 = t133;

    // 0x180e52b20: mov rax, qword ptr [rbp - 0xb0]
    rax = v3011;

    // 0x180e52b27: sub rax, rsi
    rax = v7477;

    // 0x180e52b31: imul rbx, rax
    rbx = t134;

    // 0x180e52b35: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4697;

    // 0x180e52b39: sub rdx, rsi
    rdx = v7502;

    // 0x180e52b3c: mov rax, rdx
    rax = v7504;

    // 0x180e52b3f: mov rdi, rdx
    rdi = v7504;

    // 0x180e52b42: sub rax, rbx
    rax = t135;

    // 0x180e52b45: imul rax, rcx
    rax = v7516;

    // 0x180e52b49: mov r14, rcx
    r14 = v7409;

    // 0x180e52b4c: lea rcx, [rbx + rsi]
    rcx = v7498;

    // 0x180e52b50: add rcx, rax
    rcx = t136;

    // 0x180e52b57: add rax, rbx
    rax = t137;

    // 0x180e52b5a: mov r9, rax
    r9 = v7551;

    // 0x180e52b71: add rax, qword ptr [rbp - 0x18]
    rax = t138;

    // 0x180e52b75: mov rdx, rax
    rdx = v7581;

    // 0x180e52b7f: mov rax, qword ptr [rbp - 0x80]
    rax = v5619;

    // 0x180e52b97: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3024;

    // 0x180e52b9e: sub rcx, rsi
    rcx = v7622;

    // 0x180e52bb2: sub r12, rdx
    r12 = t139;

    // 0x180e52bb5: mov rax, qword ptr [rbp - 0x48]
    rax = v5548;

    // 0x180e52bd6: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5226;

    // 0x180e52bda: imul rbx, rdx
    rbx = t140;

    // 0x180e52be8: add r8, rbx
    r8 = t141;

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
    r8 = t142;

    // 0x180e52c1f: add r8, rax
    r8 = t143;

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
    r11 = t144;

    // 0x180e52c48: or r11, r10
    r11 = t145;

    // 0x180e52c4b: imul r11, qword ptr [rbp - 0x20]
    r11 = t146;

    // 0x180e52c50: mov rax, qword ptr [rbp - 0xe0]
    rax = v2981;

    // 0x180e52c57: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3037;

    // 0x180e52c5e: sub rcx, rax
    rcx = t147;

    // 0x180e52c61: sub rcx, r11
    rcx = t148;

    // 0x180e52c64: mov rdi, qword ptr [rbp - 8]
    rdi = v6330;

    // 0x180e52c6c: add rcx, r11
    rcx = v7847;

    // 0x180e52c6f: add rax, rcx
    rax = t149;

    // 0x180e52c72: neg rcx
    rcx = t150;

    // 0x180e52c75: mov r11, qword ptr [rbp - 0xc0]
    r11 = v6467;

    // 0x180e52c80: add rcx, rax
    rcx = v7885;

    // 0x180e52c83: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2673;

    // 0x180e52c9f: sub rax, qword ptr [rbp - 0x60]
    rax = t151;

    // 0x180e52ca3: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7411;

    // 0x180e52ca7: sub rax, rsi
    rax = t152;

    // 0x180e52caa: sub rax, r15
    rax = t153;

    // 0x180e52cb7: add rdx, rax
    rdx = t154;

    // 0x180e52cba: add rsi, qword ptr [rbp - 0x88]
    rsi = t155;

    // 0x180e52cc1: mov rax, qword ptr [rbp - 0x90]
    rax = v7325;

    // 0x180e52cc8: sub rax, rsi
    rax = t156;

    // 0x180e52ccb: sub rax, r15
    rax = t157;

    // 0x180e52cce: add r15, qword ptr [rbp - 0x70]
    r15 = t158;

    // 0x180e52cd6: sub rax, rdx
    rax = v7991;

    // 0x180e52cd9: mov rsi, rax
    rsi = v8011;

    // 0x180e52cdc: add r15, rdx
    r15 = v7999;

    // 0x180e52ce9: add rax, r15
    rax = t159;

    // 0x180e52cf0: add rax, rsi
    rax = v8031;

    // 0x180e52cfa: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6659;

    // 0x180e52cfe: sub rcx, r14
    rcx = t160;

    // 0x180e52d01: sub rcx, r8
    rcx = t161;

    // 0x180e52d09: mov rax, qword ptr [rbp - 0x118]
    rax = v6693;

    // 0x180e52d10: sub rax, r14
    rax = t162;

    // 0x180e52d13: sub rax, r8
    rax = t163;

    // 0x180e52d16: sub rax, rcx
    rax = v8094;

    // 0x180e52d1e: mov rdi, rax
    rdi = v8110;

    // 0x180e52d21: mov rax, qword ptr [rbp - 0xb0]
    rax = v7479;

    // 0x180e52d28: sub rax, qword ptr [rbp - 0x100]
    rax = t164;

    // 0x180e52d2f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7532;

    // 0x180e52d33: add rdx, r8
    rdx = t165;

    // 0x180e52d36: sub rax, r8
    rax = t166;

    // 0x180e52d39: add rdx, rcx
    rdx = v8128;

    // 0x180e52d3c: sub rax, rcx
    rax = v8136;

    // 0x180e52d3f: add rdx, rdi
    rdx = v8144;

    // 0x180e52d42: sub rax, rdi
    rax = v8152;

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
    rax = t167;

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
    rcx = t168;

    // 0x180e52d95: sub rbx, qword ptr [rbp - 0x18]
    rbx = v7686;

    // 0x180e52d99: add r8, rbx
    r8 = t169;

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
    rbx = t170;

    // 0x180e52dc2: add rax, rbx
    rax = t171;

    // 0x180e52dc9: or rdx, r11
    rdx = v7901;

    // 0x180e52dd0: add r9, rsi
    r9 = v8211;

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
    rdx = t172;

    // 0x180e52e0f: add rdx, qword ptr [rbp - 0x78]
    rdx = t173;

    // 0x180e52e13: sub rdx, r12
    rdx = v8416;

    // 0x180e52e20: add rdi, rdx
    rdi = t174;

    // 0x180e52e23: add r12, rsi
    r12 = v8406;

    // 0x180e52e30: add rdx, r12
    rdx = t175;

    // 0x180e52e37: add rdx, rdi
    rdx = v8452;

    // 0x180e52e41: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2831;

    // 0x180e52e48: mov rdi, r9
    rdi = v8402;

    // 0x180e52e5b: add rdx, qword ptr [rbp - 0x80]
    rdx = v8497;

    // 0x180e52e66: sub rbx, rax
    rbx = v8299;

    // 0x180e52e73: add rdx, rbx
    rdx = t176;

    // 0x180e52e7a: add rcx, rsi
    rcx = t177;

    // 0x180e52e7d: add rcx, qword ptr [rbp - 0x18]
    rcx = v8546;

    // 0x180e52e81: add rcx, r8
    rcx = t178;

    // 0x180e52e84: add rcx, rax
    rcx = v8562;

    // 0x180e52e87: add rcx, qword ptr [rbp - 0x10]
    rcx = t179;

    // 0x180e52e95: add rax, rdx
    rax = v8586;

    // 0x180e52e98: add rax, rcx
    rax = t180;

    // 0x180e52e9b: mov r12, r13
    r12 = v8340;

    // 0x180e52ea5: pop rbp
    rbp = v2057;

    // 0x1803ad584: mov rsp, r12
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

    // 0x180097f90: mov ebp, r8d
    rbp = t181;

    // 0x180097f93: mov rbx, rcx
    rbx = v8646;

    // 0x180097fa0: mov r8, rdx
    r8 = v8648;

    // 0x180097fa3: imul r8, r10
    r8 = t182;

    // 0x180097fa7: mov rsi, r8
    rsi = v8823;

    // 0x180097faa: shr rsi, 0x20
    rsi = t183;

    // 0x180097fae: mov rcx, r8
    rcx = v8823;

    // 0x180097fb1: shr rcx, 0x3c
    rcx = t184;

    // 0x180097fb5: shr rsi, cl
    rsi = t185;

    // 0x180097fc2: xor rsi, r8
    rsi = t186;

    // 0x180097fc5: imul rsi, r10
    rsi = t187;

    // 0x180097fc9: xor rsi, rdx
    rsi = t188;

    // 0x180097fda: imul rcx, rsi
    rcx = t189;

    // 0x180097fe8: xor r14, rcx
    r14 = t190;

    // 0x180097ff5: imul r8, rsi
    r8 = t191;

    // 0x180098003: xor rcx, r8
    rcx = t192;

    // 0x180098010: imul r8, rsi
    r8 = t193;

    // 0x18009801e: xor rdi, r8
    rdi = t194;

    // 0x18009802b: imul r12, rsi
    r12 = t195;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    r8 = t196;

    // 0x180098038: xor r14, r8
    r14 = t197;

    // 0x18009803b: imul r14, rcx
    r14 = t198;

    // 0x18009803f: add r10, rdi
    r10 = v8917;

    // 0x180098042: mov r8, r12
    r8 = v8926;

    // 0x180098045: xor r8, r10
    r8 = t199;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    r8 = t200;

    // 0x180098038: xor r14, r8
    r14 = t201;

    // 0x18009803b: imul r14, rcx
    r14 = t202;

    // 0x18009803f: add r10, rdi
    r10 = t203;

    // 0x180098042: mov r8, r12
    r8 = v8926;

    // 0x180098045: xor r8, r10
    r8 = t204;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    r8 = t205;

    // 0x180098038: xor r14, r8
    r14 = t206;

    // 0x18009803b: imul r14, rcx
    r14 = t207;

    // 0x18009803f: add r10, rdi
    r10 = t208;

    // 0x180098042: mov r8, r12
    r8 = v8926;

    // 0x180098045: xor r8, r10
    r8 = t209;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    r8 = t210;

    // 0x180098038: xor r14, r8
    r14 = t211;

    // 0x18009803b: imul r14, rcx
    r14 = t212;

    // 0x18009803f: add r10, rdi
    r10 = t213;

    // 0x180098042: mov r8, r12
    r8 = v8926;

    // 0x180098045: xor r8, r10
    r8 = t214;

    // 0x180098054: xor r12, rax
    r12 = t215;

    // 0x180098057: mov ecx, r12d
    rcx = t216;

    // 0x18009805d: mov r13, qword ptr [rbx + 8]
    r13 = 0x0;

    // 0x1800980a8: imul rax, rsi
    rax = t217;

    // 0x1800980bb: xor rcx, rdx
    rcx = t218;

    // 0x1800980be: xor rcx, rax
    rcx = t219;

    // 0x1800980cb: imul rax, rsi
    rax = t220;

    // 0x1800980d9: xor rdx, rax
    rdx = t221;

    // 0x1800980e6: imul rax, rsi
    rax = t222;

    // 0x1800980f1: sub r8, rax
    r8 = t223;

    // 0x180185a9d: mov rsi, rdx
    rsi = v9197;

    // 0x180185aa0: mov rbx, rcx
    rbx = v9182;

    // 0x180185aad: mov rdx, rcx
    rdx = v9182;

    // 0x180185ab0: imul rdx, rax
    rdx = t224;

    // 0x180185ab4: mov r15, rdx
    r15 = v9320;

    // 0x180185ab7: shr r15, 0x20
    r15 = t225;

    // 0x180185abb: mov rcx, rdx
    rcx = v9320;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t226;

    // 0x180185ac2: shr r15, cl
    r15 = t227;

    // 0x180185ac5: xor r15, rdx
    r15 = t228;

    // 0x180185ac8: imul r15, rax
    r15 = t229;

    // 0x180185acc: xor r15, rbx
    r15 = t230;

    // 0x180185ad9: imul rax, r15
    rax = t231;

    // 0x180185ae4: neg rax
    rax = t232;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t233;

    // 0x180185b00: neg rax
    rax = t234;

    // 0x180185b11: imul rax, r15
    rax = t235;

    // 0x180185b1c: neg rax
    rax = t236;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t237;

    // 0x180185b38: neg rax
    rax = t238;

    // 0x180185b49: imul rax, r15
    rax = t239;

    // 0x180185b57: xor r8, rbx
    r8 = t240;

    // 0x180185b5a: xor r8, rax
    r8 = t241;

    // 0x180185b67: imul rax, r15
    rax = t242;

    // 0x180185b72: sub r9, rax
    r9 = t243;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001feee0;

    // 0x18000fb79: mov r11, rdx
    r11 = v9437;

    // 0x18000fb7c: mov r9, rcx
    r9 = v9401;

    // 0x18000fb89: mov rdx, r8
    rdx = v9454;

    // 0x18000fb8c: imul rdx, rax
    rdx = t244;

    // 0x18000fb90: mov r10, rdx
    r10 = v9533;

    // 0x18000fb93: shr r10, 0x20
    r10 = t245;

    // 0x18000fb97: mov rcx, rdx
    rcx = v9533;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t246;

    // 0x18000fb9e: shr r10, cl
    r10 = t247;

    // 0x18000fba1: xor r10, rdx
    r10 = t248;

    // 0x18000fba4: imul r10, rax
    r10 = t249;

    // 0x18000fba8: xor r10, r8
    r10 = t250;

    // 0x18000fbb5: imul rax, r10
    rax = t251;

    // 0x18000fbc3: xor rcx, rax
    rcx = t252;

    // 0x18000fbd0: imul rax, r10
    rax = t253;

    // 0x18000fbde: xor r8, rax
    r8 = t254;

    // 0x18000fbeb: imul rax, r10
    rax = t255;

    // 0x18000fbf9: xor rsi, rax
    rsi = t256;

    // 0x18000fbfc: mov r10, rcx
    r10 = v9588;

    // 0x18000fc04: mov rax, r10
    rax = v9625;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t257;
    *(uint8_t*)0x7fff001fee4e = t258;
    *(uint8_t*)0x7fff001fee4d = t259;
    *(uint8_t*)0x7fff001fee4c = t260;
    *(uint8_t*)0x7fff001fee4b = t261;
    *(uint8_t*)0x7fff001fee4a = t262;
    *(uint8_t*)0x7fff001fee49 = t263;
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
    *(uint8_t*)0x7fff001fee7f = t264;
    *(uint8_t*)0x7fff001fee7e = t265;
    *(uint8_t*)0x7fff001fee7d = t266;
    *(uint8_t*)0x7fff001fee7c = t267;
    *(uint8_t*)0x7fff001fee7b = t268;
    *(uint8_t*)0x7fff001fee7a = t269;
    *(uint8_t*)0x7fff001fee79 = t270;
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
    *(uint8_t*)0x7fff001fee27 = t271;
    *(uint8_t*)0x7fff001fee26 = t272;
    *(uint8_t*)0x7fff001fee25 = t273;
    *(uint8_t*)0x7fff001fee24 = t274;
    *(uint8_t*)0x7fff001fee23 = t275;
    *(uint8_t*)0x7fff001fee22 = t276;
    *(uint8_t*)0x7fff001fee21 = t277;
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
    *(uint8_t*)0x7fff001feebf = t278;
    *(uint8_t*)0x7fff001feebe = t279;
    *(uint8_t*)0x7fff001feebd = t280;
    *(uint8_t*)0x7fff001feebc = t281;
    *(uint8_t*)0x7fff001feebb = t282;
    *(uint8_t*)0x7fff001feeba = t283;
    *(uint8_t*)0x7fff001feeb9 = t284;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t285;
    *(uint8_t*)0x7fff001feec6 = t286;
    *(uint8_t*)0x7fff001feec5 = t287;
    *(uint8_t*)0x7fff001feec4 = t288;
    *(uint8_t*)0x7fff001feec3 = t289;
    *(uint8_t*)0x7fff001feec2 = t290;
    *(uint8_t*)0x7fff001feec1 = t291;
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
    *(uint8_t*)0x7fff001feee7 = t292;
    *(uint8_t*)0x7fff001feee6 = t293;
    *(uint8_t*)0x7fff001feee5 = t294;
    *(uint8_t*)0x7fff001feee4 = t295;
    *(uint8_t*)0x7fff001feee3 = t296;
    *(uint8_t*)0x7fff001feee2 = t297;
    *(uint8_t*)0x7fff001feee1 = t298;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t299;
    *(uint8_t*)0x7fff001feefe = t300;
    *(uint8_t*)0x7fff001feefd = t301;
    *(uint8_t*)0x7fff001feefc = t302;
    *(uint8_t*)0x7fff001feefb = t303;
    *(uint8_t*)0x7fff001feefa = t304;
    *(uint8_t*)0x7fff001feef9 = t305;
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
    *(uint8_t*)0x7fff001fef0f = t306;
    *(uint8_t*)0x7fff001fef0e = t307;
    *(uint8_t*)0x7fff001fef0d = t308;
    *(uint8_t*)0x7fff001fef0c = t309;
    *(uint8_t*)0x7fff001fef0b = t310;
    *(uint8_t*)0x7fff001fef0a = t311;
    *(uint8_t*)0x7fff001fef09 = t312;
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
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t313;
    *(uint8_t*)0x7fff001fef36 = t314;
    *(uint8_t*)0x7fff001fef35 = t315;
    *(uint8_t*)0x7fff001fef34 = t316;
    *(uint8_t*)0x7fff001fef33 = t317;
    *(uint8_t*)0x7fff001fef32 = t318;
    *(uint8_t*)0x7fff001fef31 = t319;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t320;
    *(uint8_t*)0x7fff001fef66 = t321;
    *(uint8_t*)0x7fff001fef65 = t322;
    *(uint8_t*)0x7fff001fef64 = t323;
    *(uint8_t*)0x7fff001fef63 = t324;
    *(uint8_t*)0x7fff001fef62 = t325;
    *(uint8_t*)0x7fff001fef61 = t326;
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
    *(uint8_t*)0x7fff001fef7f = t327;
    *(uint8_t*)0x7fff001fef7e = t328;
    *(uint8_t*)0x7fff001fef7d = t329;
    *(uint8_t*)0x7fff001fef7c = t330;
    *(uint8_t*)0x7fff001fef7b = t331;
    *(uint8_t*)0x7fff001fef7a = t332;
    *(uint8_t*)0x7fff001fef79 = t333;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t334;
    *(uint8_t*)0x7fff001fefbe = t335;
    *(uint8_t*)0x7fff001fefbd = t336;
    *(uint8_t*)0x7fff001fefbc = t337;
    *(uint8_t*)0x7fff001fefbb = t338;
    *(uint8_t*)0x7fff001fefba = t339;
    *(uint8_t*)0x7fff001fefb9 = t340;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ca2fb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180893be3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180893bf4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e51c67: push rbp
    *(uint8_t*)0x7fff001fee37 = t334;
    *(uint8_t*)0x7fff001fee36 = t335;
    *(uint8_t*)0x7fff001fee35 = t336;
    *(uint8_t*)0x7fff001fee34 = t337;
    *(uint8_t*)0x7fff001fee33 = t338;
    *(uint8_t*)0x7fff001fee32 = t339;
    *(uint8_t*)0x7fff001fee31 = t340;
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
    *(uint8_t*)0x7fff001fee17 = t341;
    *(uint8_t*)0x7fff001fee16 = t342;
    *(uint8_t*)0x7fff001fee15 = t343;
    *(uint8_t*)0x7fff001fee14 = t344;
    *(uint8_t*)0x7fff001fee13 = t345;
    *(uint8_t*)0x7fff001fee12 = t346;
    *(uint8_t*)0x7fff001fee11 = t347;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x180e51c8b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t348;
    *(uint8_t*)0x7fff001fedae = t349;
    *(uint8_t*)0x7fff001fedad = t350;
    *(uint8_t*)0x7fff001fedac = t351;
    *(uint8_t*)0x7fff001fedab = t352;
    *(uint8_t*)0x7fff001fedaa = t353;
    *(uint8_t*)0x7fff001feda9 = t354;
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
    *(bytes<0>*)<sym> = 0xae569d14a1ed7eaa;

    // 0x180e51cc3: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2865;

    // 0x180e51cd4: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2884;

    // 0x180e51d24: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t355;
    *(uint8_t*)0x7fff001fed56 = t356;
    *(uint8_t*)0x7fff001fed55 = t357;
    *(uint8_t*)0x7fff001fed54 = t358;
    *(uint8_t*)0x7fff001fed53 = t359;
    *(uint8_t*)0x7fff001fed52 = t360;
    *(uint8_t*)0x7fff001fed51 = t361;
    *(uint64_t*)0x7fff001fed50 = v2981;

    // 0x180e51d37: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t362;
    *(uint8_t*)0x7fff001feda6 = t363;
    *(uint8_t*)0x7fff001feda5 = t364;
    *(uint8_t*)0x7fff001feda4 = t365;
    *(uint8_t*)0x7fff001feda3 = t366;
    *(uint8_t*)0x7fff001feda2 = t367;
    *(uint8_t*)0x7fff001feda1 = t368;
    *(uint64_t*)0x7fff001feda0 = v2998;

    // 0x180e51d46: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t369;
    *(uint8_t*)0x7fff001fed86 = t370;
    *(uint8_t*)0x7fff001fed85 = t371;
    *(uint8_t*)0x7fff001fed84 = t372;
    *(uint8_t*)0x7fff001fed83 = t373;
    *(uint8_t*)0x7fff001fed82 = t374;
    *(uint8_t*)0x7fff001fed81 = t375;
    *(uint64_t*)0x7fff001fed80 = v3011;

    // 0x180e51d55: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t376;
    *(uint8_t*)0x7fff001fed7e = t377;
    *(uint8_t*)0x7fff001fed7d = t378;
    *(uint8_t*)0x7fff001fed7c = t379;
    *(uint8_t*)0x7fff001fed7b = t380;
    *(uint8_t*)0x7fff001fed7a = t381;
    *(uint8_t*)0x7fff001fed79 = t382;
    *(uint64_t*)0x7fff001fed78 = v3024;

    // 0x180e51d64: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t383;
    *(uint8_t*)0x7fff001fed5e = t384;
    *(uint8_t*)0x7fff001fed5d = t385;
    *(uint8_t*)0x7fff001fed5c = t386;
    *(uint8_t*)0x7fff001fed5b = t387;
    *(uint8_t*)0x7fff001fed5a = t388;
    *(uint8_t*)0x7fff001fed59 = t389;
    *(uint64_t*)0x7fff001fed58 = v3037;

    // 0x180e51d73: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t390;
    *(uint8_t*)0x7fff001fee1e = t391;
    *(uint8_t*)0x7fff001fee1d = t392;
    *(uint8_t*)0x7fff001fee1c = t393;
    *(uint8_t*)0x7fff001fee1b = t394;
    *(uint8_t*)0x7fff001fee1a = t395;
    *(uint8_t*)0x7fff001fee19 = t396;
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
    *(uint8_t*)0x7fff001fed9f = 0x7e;
    *(uint8_t*)0x7fff001fed9e = 0x69;
    *(uint8_t*)0x7fff001fed9d = 0x85;
    *(uint8_t*)0x7fff001fed9c = 0x80;
    *(uint8_t*)0x7fff001fed9b = 0x24;
    *(uint8_t*)0x7fff001fed9a = 0xb8;
    *(uint8_t*)0x7fff001fed99 = 0x4f;
    *(uint64_t*)0x7fff001fed98 = v2846;

    // 0x180e51f0f: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x15b793a408093fcd;

    // 0x180e51f22: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x15b793a408093fce;

    // 0x180e51f53: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3646;

    // 0x180e51f5e: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3615;

    // 0x180e51f7e: lea r11d, [rcx + 8]
    *(bytes<0>*)<sym> = t397;

    // 0x180e51f87: and r11d, ebx
    *(bytes<0>*)<sym> = t398;

    // 0x180e51f96: cmp r11d, 8
    *(bytes<0>*)<sym> = t399;

    // 0x180e51f9d: add eax, ecx
    *(bytes<0>*)<sym> = t400;

    // 0x180e51fb0: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t401;

    // 0x180e51fbc: movzx eax, cl
    *(bytes<0>*)<sym> = t402;
    *(bytes<0>*)<sym> = t403;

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
    *(uint8_t*)0x7fff001fed3f = t404;
    *(uint8_t*)0x7fff001fed3e = t405;
    *(uint8_t*)0x7fff001fed3d = t406;
    *(uint8_t*)0x7fff001fed3c = t407;
    *(uint8_t*)0x7fff001fed3b = t408;
    *(uint8_t*)0x7fff001fed3a = t409;
    *(uint8_t*)0x7fff001fed39 = t410;
    *(uint64_t*)0x7fff001fed38 = v4836;

    // 0x180e52386: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t411;
    *(uint8_t*)0x7fff001fedce = t412;
    *(uint8_t*)0x7fff001fedcd = t413;
    *(uint8_t*)0x7fff001fedcc = t414;
    *(uint8_t*)0x7fff001fedcb = t415;
    *(uint8_t*)0x7fff001fedca = t416;
    *(uint8_t*)0x7fff001fedc9 = t417;
    *(uint64_t*)0x7fff001fedc8 = v5123;

    // 0x180e523ca: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t418;
    *(uint8_t*)0x7fff001fedde = t419;
    *(uint8_t*)0x7fff001feddd = t420;
    *(uint8_t*)0x7fff001feddc = t421;
    *(uint8_t*)0x7fff001feddb = t422;
    *(uint8_t*)0x7fff001fedda = t423;
    *(uint8_t*)0x7fff001fedd9 = t424;
    *(uint64_t*)0x7fff001fedd8 = v5203;

    // 0x180e523d6: and eax, edi
    *(bytes<0>*)<sym> = t425;

    // 0x180e523db: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t426;
    *(uint8_t*)0x7fff001fee0e = t427;
    *(uint8_t*)0x7fff001fee0d = t428;
    *(uint8_t*)0x7fff001fee0c = t429;
    *(uint8_t*)0x7fff001fee0b = t430;
    *(uint8_t*)0x7fff001fee0a = t431;
    *(uint8_t*)0x7fff001fee09 = t432;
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
    *(uint8_t*)0x7fff001fee27 = t433;
    *(uint8_t*)0x7fff001fee26 = t434;
    *(uint8_t*)0x7fff001fee25 = t435;
    *(uint8_t*)0x7fff001fee24 = t436;
    *(uint8_t*)0x7fff001fee23 = t437;
    *(uint8_t*)0x7fff001fee22 = t438;
    *(uint8_t*)0x7fff001fee21 = t439;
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
    *(uint8_t*)0x7fff001fed1f = t440;
    *(uint8_t*)0x7fff001fed1e = t441;
    *(uint8_t*)0x7fff001fed1d = t442;
    *(uint8_t*)0x7fff001fed1c = t443;
    *(uint8_t*)0x7fff001fed1b = t444;
    *(uint8_t*)0x7fff001fed1a = t445;
    *(uint8_t*)0x7fff001fed19 = t446;
    *(uint64_t*)0x7fff001fed18 = v6693;

    // 0x180e52a54: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t447;
    *(uint8_t*)0x7fff001fee16 = t448;
    *(uint8_t*)0x7fff001fee15 = t449;
    *(uint8_t*)0x7fff001fee14 = t450;
    *(uint8_t*)0x7fff001fee13 = t451;
    *(uint8_t*)0x7fff001fee12 = t452;
    *(uint8_t*)0x7fff001fee11 = t453;
    *(uint64_t*)0x7fff001fee10 = v7230;

    // 0x180e52a6e: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = t454;
    *(uint8_t*)0x7fff001fee46 = t455;
    *(uint8_t*)0x7fff001fee45 = t456;
    *(uint8_t*)0x7fff001fee44 = t457;
    *(uint8_t*)0x7fff001fee43 = t458;
    *(uint8_t*)0x7fff001fee42 = t459;
    *(uint8_t*)0x7fff001fee41 = t460;
    *(uint64_t*)0x7fff001fee40 = v7267;

    // 0x180e52a71: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t461;
    *(uint8_t*)0x7fff001fee4e = t462;
    *(uint8_t*)0x7fff001fee4d = t463;
    *(uint8_t*)0x7fff001fee4c = t464;
    *(uint8_t*)0x7fff001fee4b = t465;
    *(uint8_t*)0x7fff001fee4a = t466;
    *(uint8_t*)0x7fff001fee49 = t467;
    *(uint64_t*)0x7fff001fee48 = v6753;

    // 0x180e52a75: mov qword ptr [rcx + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t468;
    *(uint8_t*)0x7fff001fee7e = t469;
    *(uint8_t*)0x7fff001fee7d = t470;
    *(uint8_t*)0x7fff001fee7c = t471;
    *(uint8_t*)0x7fff001fee7b = t472;
    *(uint8_t*)0x7fff001fee7a = t473;
    *(uint8_t*)0x7fff001fee79 = t474;
    *(uint64_t*)0x7fff001fee78 = v7220;

    // 0x180e52aa1: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t475;
    *(uint8_t*)0x7fff001feda6 = t476;
    *(uint8_t*)0x7fff001feda5 = t477;
    *(uint8_t*)0x7fff001feda4 = t478;
    *(uint8_t*)0x7fff001feda3 = t479;
    *(uint8_t*)0x7fff001feda2 = t480;
    *(uint8_t*)0x7fff001feda1 = t481;
    *(uint64_t*)0x7fff001feda0 = v7325;

    // 0x180e52aaf: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t482;
    *(uint8_t*)0x7fff001fedae = t483;
    *(uint8_t*)0x7fff001fedad = t484;
    *(uint8_t*)0x7fff001fedac = t485;
    *(uint8_t*)0x7fff001fedab = t486;
    *(uint8_t*)0x7fff001fedaa = t487;
    *(uint8_t*)0x7fff001feda9 = t488;
    *(uint64_t*)0x7fff001feda8 = v7346;

    // 0x180e52acc: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t489;
    *(uint8_t*)0x7fff001fedd6 = t490;
    *(uint8_t*)0x7fff001fedd5 = t491;
    *(uint8_t*)0x7fff001fedd4 = t492;
    *(uint8_t*)0x7fff001fedd3 = t493;
    *(uint8_t*)0x7fff001fedd2 = t494;
    *(uint8_t*)0x7fff001fedd1 = t495;
    *(uint64_t*)0x7fff001fedd0 = v7372;

    // 0x180e52ae4: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t496;
    *(uint8_t*)0x7fff001fedce = t497;
    *(uint8_t*)0x7fff001fedcd = t498;
    *(uint8_t*)0x7fff001fedcc = t499;
    *(uint8_t*)0x7fff001fedcb = t500;
    *(uint8_t*)0x7fff001fedca = t501;
    *(uint8_t*)0x7fff001fedc9 = t502;
    *(uint64_t*)0x7fff001fedc8 = v7411;

    // 0x180e52af9: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t503;
    *(uint8_t*)0x7fff001fedc6 = t504;
    *(uint8_t*)0x7fff001fedc5 = t505;
    *(uint8_t*)0x7fff001fedc4 = t506;
    *(uint8_t*)0x7fff001fedc3 = t507;
    *(uint8_t*)0x7fff001fedc2 = t508;
    *(uint8_t*)0x7fff001fedc1 = t509;
    *(uint64_t*)0x7fff001fedc0 = v7435;

    // 0x180e52b2a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t510;
    *(uint8_t*)0x7fff001fed86 = t511;
    *(uint8_t*)0x7fff001fed85 = t512;
    *(uint8_t*)0x7fff001fed84 = t513;
    *(uint8_t*)0x7fff001fed83 = t514;
    *(uint8_t*)0x7fff001fed82 = t515;
    *(uint8_t*)0x7fff001fed81 = t516;
    *(uint64_t*)0x7fff001fed80 = v7479;

    // 0x180e52b53: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t517;
    *(uint8_t*)0x7fff001fedde = t518;
    *(uint8_t*)0x7fff001feddd = t519;
    *(uint8_t*)0x7fff001feddc = t520;
    *(uint8_t*)0x7fff001feddb = t521;
    *(uint8_t*)0x7fff001fedda = t522;
    *(uint8_t*)0x7fff001fedd9 = t523;
    *(uint64_t*)0x7fff001fedd8 = v7532;

    // 0x180e52b5d: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t524;
    *(uint8_t*)0x7fff001fed36 = t525;
    *(uint8_t*)0x7fff001fed35 = t526;
    *(uint8_t*)0x7fff001fed34 = t527;
    *(uint8_t*)0x7fff001fed33 = t528;
    *(uint8_t*)0x7fff001fed32 = t529;
    *(uint8_t*)0x7fff001fed31 = t530;
    *(uint64_t*)0x7fff001fed30 = v7551;

    // 0x180e52b78: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t531;
    *(uint8_t*)0x7fff001fed2e = t532;
    *(uint8_t*)0x7fff001fed2d = t533;
    *(uint8_t*)0x7fff001fed2c = t534;
    *(uint8_t*)0x7fff001fed2b = t535;
    *(uint8_t*)0x7fff001fed2a = t536;
    *(uint8_t*)0x7fff001fed29 = t537;
    *(uint64_t*)0x7fff001fed28 = v7581;

    // 0x180e52ba1: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t538;
    *(uint8_t*)0x7fff001fed7e = t539;
    *(uint8_t*)0x7fff001fed7d = t540;
    *(uint8_t*)0x7fff001fed7c = t541;
    *(uint8_t*)0x7fff001fed7b = t542;
    *(uint8_t*)0x7fff001fed7a = t543;
    *(uint8_t*)0x7fff001fed79 = t544;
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
    *(bytes<0>*)<sym> = t545;

    // 0x180e52c8a: mov qword ptr [r9 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t546;
    *(uint8_t*)0x7fff001feebe = t547;
    *(uint8_t*)0x7fff001feebd = t548;
    *(uint8_t*)0x7fff001feebc = t549;
    *(uint8_t*)0x7fff001feebb = t550;
    *(uint8_t*)0x7fff001feeba = t551;
    *(uint8_t*)0x7fff001feeb9 = t552;
    *(uint64_t*)0x7fff001feeb8 = v7907;

    // 0x180e52cf3: mov qword ptr [r9 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t553;
    *(uint8_t*)0x7fff001feec6 = t554;
    *(uint8_t*)0x7fff001feec5 = t555;
    *(uint8_t*)0x7fff001feec4 = t556;
    *(uint8_t*)0x7fff001feec3 = t557;
    *(uint8_t*)0x7fff001feec2 = t558;
    *(uint8_t*)0x7fff001feec1 = t559;
    *(uint64_t*)0x7fff001feec0 = v8043;

    // 0x180e52d4c: mov qword ptr [r9 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t560;
    *(uint8_t*)0x7fff001fef0e = t561;
    *(uint8_t*)0x7fff001fef0d = t562;
    *(uint8_t*)0x7fff001fef0c = t563;
    *(uint8_t*)0x7fff001fef0b = t564;
    *(uint8_t*)0x7fff001fef0a = t565;
    *(uint8_t*)0x7fff001fef09 = t566;
    *(uint64_t*)0x7fff001fef08 = v8180;

    // 0x180e52dda: mov qword ptr [r13 + 0xf0], r9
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
    *(uint8_t*)0x7fff001fefdf = t567;
    *(uint8_t*)0x7fff001fefde = t568;
    *(uint8_t*)0x7fff001fefdd = t569;
    *(uint8_t*)0x7fff001fefdc = t570;
    *(uint8_t*)0x7fff001fefdb = t571;
    *(uint8_t*)0x7fff001fefda = t572;
    *(uint8_t*)0x7fff001fefd9 = t573;
    *(uint64_t*)0x7fff001fefd8 = v8464;

    // 0x180e52e5f: mov qword ptr [r13 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8505;

    // 0x1803ad587: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xd5;
    *(uint64_t*)0x7fff001fee38 = 0x1803ad58c;

    // 0x1803ad594: call 0x180097f80
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xd5;
    *(uint64_t*)0x7fff001feff8 = 0x1803ad599;

    // 0x180097f80: push r15
    *(uint8_t*)0x7fff001feff7 = t574;
    *(uint8_t*)0x7fff001feff6 = t575;
    *(uint8_t*)0x7fff001feff5 = t576;
    *(uint8_t*)0x7fff001feff4 = t577;
    *(uint8_t*)0x7fff001feff3 = t578;
    *(uint8_t*)0x7fff001feff2 = t579;
    *(uint8_t*)0x7fff001feff1 = t580;
    *(uint64_t*)0x7fff001feff0 = v8654;

    // 0x180097f82: push r14
    *(uint8_t*)0x7fff001fefef = t581;
    *(uint8_t*)0x7fff001fefee = t582;
    *(uint8_t*)0x7fff001fefed = t583;
    *(uint8_t*)0x7fff001fefec = t584;
    *(uint8_t*)0x7fff001fefeb = t585;
    *(uint8_t*)0x7fff001fefea = t586;
    *(uint8_t*)0x7fff001fefe9 = t587;
    *(uint64_t*)0x7fff001fefe8 = v8658;

    // 0x180097f84: push r13
    *(uint8_t*)0x7fff001fefe7 = t588;
    *(uint8_t*)0x7fff001fefe6 = t589;
    *(uint8_t*)0x7fff001fefe5 = t590;
    *(uint8_t*)0x7fff001fefe4 = t591;
    *(uint8_t*)0x7fff001fefe3 = t592;
    *(uint8_t*)0x7fff001fefe2 = t593;
    *(uint8_t*)0x7fff001fefe1 = t594;
    *(uint64_t*)0x7fff001fefe0 = v8678;

    // 0x180097f86: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8668;

    // 0x180097f88: push rsi
    *(uint8_t*)0x7fff001fefd7 = t595;
    *(uint8_t*)0x7fff001fefd6 = t596;
    *(uint8_t*)0x7fff001fefd5 = t597;
    *(uint8_t*)0x7fff001fefd4 = t598;
    *(uint8_t*)0x7fff001fefd3 = t599;
    *(uint8_t*)0x7fff001fefd2 = t600;
    *(uint8_t*)0x7fff001fefd1 = t601;
    *(uint64_t*)0x7fff001fefd0 = v8674;

    // 0x180097f89: push rdi
    *(uint8_t*)0x7fff001fefcf = t602;
    *(uint8_t*)0x7fff001fefce = t603;
    *(uint8_t*)0x7fff001fefcd = t604;
    *(uint8_t*)0x7fff001fefcc = t605;
    *(uint8_t*)0x7fff001fefcb = t606;
    *(uint8_t*)0x7fff001fefca = t607;
    *(uint8_t*)0x7fff001fefc9 = t608;
    *(uint64_t*)0x7fff001fefc8 = v8632;

    // 0x180097f8a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t609;
    *(uint8_t*)0x7fff001fefc6 = t610;
    *(uint8_t*)0x7fff001fefc5 = t611;
    *(uint8_t*)0x7fff001fefc4 = t612;
    *(uint8_t*)0x7fff001fefc3 = t613;
    *(uint8_t*)0x7fff001fefc2 = t614;
    *(uint8_t*)0x7fff001fefc1 = t615;
    *(uint64_t*)0x7fff001fefc0 = v8688;

    // 0x180097f8b: push rbx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v8666;

    // 0x180097f90: mov ebp, r8d
    *(bytes<0>*)<sym> = t616;

    // 0x180097fcc: mov dword ptr [rsp + 0x2c], ebp
    *(uint8_t*)0x7fff001fef8f = t617;
    *(uint8_t*)0x7fff001fef8e = t618;
    *(uint8_t*)0x7fff001fef8d = t619;
    *(uint8_t*)0x7fff001fef8c = t620;
    *(uint32_t*)0x7fff001fef8c = v8814;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    *(bytes<0>*)<sym> = t621;

    // 0x180098048: cmp r8, rax
    *(bytes<0>*)<sym> = t622;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    *(bytes<0>*)<sym> = t623;

    // 0x180098048: cmp r8, rax
    *(bytes<0>*)<sym> = t624;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    *(bytes<0>*)<sym> = t625;

    // 0x180098048: cmp r8, rax
    *(bytes<0>*)<sym> = t626;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    *(bytes<0>*)<sym> = t627;

    // 0x180098048: cmp r8, rax
    *(bytes<0>*)<sym> = t628;

    // 0x180098057: mov ecx, r12d
    *(bytes<0>*)<sym> = t629;

    // 0x18009806a: cmp r15, r13
    *(bytes<0>*)<sym> = v9127;

    // 0x180098094: mov dword ptr [rsp + 0x28], r9d
    *(uint8_t*)0x7fff001fef8b = t630;
    *(uint8_t*)0x7fff001fef8a = t631;
    *(uint8_t*)0x7fff001fef89 = t632;
    *(uint8_t*)0x7fff001fef88 = t633;
    *(uint32_t*)0x7fff001fef88 = t634;

    // 0x180098099: mov qword ptr [rsp + 0x38], r13
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v9123;

    // 0x1800980b6: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef97 = t635;
    *(uint8_t*)0x7fff001fef96 = t636;
    *(uint8_t*)0x7fff001fef95 = t637;
    *(uint8_t*)0x7fff001fef94 = t638;
    *(uint8_t*)0x7fff001fef93 = t639;
    *(uint8_t*)0x7fff001fef92 = t640;
    *(uint8_t*)0x7fff001fef91 = t641;
    *(uint64_t*)0x7fff001fef90 = v8648;

    // 0x1800980f4: call r8
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x80;
    *(uint8_t*)0x7fff001fef5a = 0x9;
    *(uint8_t*)0x7fff001fef59 = 0x80;
    *(uint64_t*)0x7fff001fef58 = 0x1800980f7;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v9127;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fef4f = t642;
    *(uint8_t*)0x7fff001fef4e = t643;
    *(uint8_t*)0x7fff001fef4d = t644;
    *(uint8_t*)0x7fff001fef4c = t645;
    *(uint8_t*)0x7fff001fef4b = t646;
    *(uint8_t*)0x7fff001fef4a = t647;
    *(uint8_t*)0x7fff001fef49 = t648;
    *(uint64_t*)0x7fff001fef48 = v9067;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fef47 = t649;
    *(uint8_t*)0x7fff001fef46 = t650;
    *(uint8_t*)0x7fff001fef45 = t651;
    *(uint8_t*)0x7fff001fef44 = t652;
    *(uint8_t*)0x7fff001fef43 = t653;
    *(uint8_t*)0x7fff001fef42 = t654;
    *(uint8_t*)0x7fff001fef41 = t655;
    *(uint64_t*)0x7fff001fef40 = v9106;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fef3f = t656;
    *(uint8_t*)0x7fff001fef3e = t657;
    *(uint8_t*)0x7fff001fef3d = t658;
    *(uint8_t*)0x7fff001fef3c = t659;
    *(uint8_t*)0x7fff001fef3b = t660;
    *(uint8_t*)0x7fff001fef3a = t661;
    *(uint8_t*)0x7fff001fef39 = t662;
    *(uint64_t*)0x7fff001fef38 = v8865;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fef37 = t663;
    *(uint8_t*)0x7fff001fef36 = t664;
    *(uint8_t*)0x7fff001fef35 = t665;
    *(uint8_t*)0x7fff001fef34 = t666;
    *(uint8_t*)0x7fff001fef33 = t667;
    *(uint8_t*)0x7fff001fef32 = t668;
    *(uint8_t*)0x7fff001fef31 = t669;
    *(uint64_t*)0x7fff001fef30 = v8917;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fef2f = t670;
    *(uint8_t*)0x7fff001fef2e = t671;
    *(uint8_t*)0x7fff001fef2d = t672;
    *(uint8_t*)0x7fff001fef2c = t673;
    *(uint8_t*)0x7fff001fef2b = t674;
    *(uint8_t*)0x7fff001fef2a = t675;
    *(uint8_t*)0x7fff001fef29 = t676;
    *(uint64_t*)0x7fff001fef28 = v8817;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x80;
    *(uint8_t*)0x7fff001feefa = 0x18;
    *(uint8_t*)0x7fff001feef9 = 0x5b;
    *(uint64_t*)0x7fff001feef8 = 0x180185b78;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feef7 = t677;
    *(uint8_t*)0x7fff001feef6 = t678;
    *(uint8_t*)0x7fff001feef5 = t679;
    *(uint8_t*)0x7fff001feef4 = t680;
    *(uint8_t*)0x7fff001feef3 = t681;
    *(uint8_t*)0x7fff001feef2 = t682;
    *(uint8_t*)0x7fff001feef1 = t683;
    *(uint64_t*)0x7fff001feef0 = v9312;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v9383;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001feee7 = t684;
    *(uint8_t*)0x7fff001feee6 = t685;
    *(uint8_t*)0x7fff001feee5 = t686;
    *(uint8_t*)0x7fff001feee4 = t687;
    *(uint8_t*)0x7fff001feee3 = t688;
    *(uint8_t*)0x7fff001feee2 = t689;
    *(uint8_t*)0x7fff001feee1 = t690;
    *(uint64_t*)0x7fff001feee0 = v9314;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t691;
```
