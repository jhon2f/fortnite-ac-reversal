# Devirtualized pseudocode — chain driver_1403b5bdc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b5bdc` |
| seed | `0xf61e741984e57830` |
| insns_emulated | `3793` |
| expected_insns | `1315` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cd73` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1231 |
| raw mem_writes | 6227 |
| stmts after lifting | 2710 |
| constant-only writes before fold | 1453 |
| constant-only writes after fold  | 1453 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 862 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.86 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8cd75
```

## CSE common sub-expressions

```
    t1 = (v2944 - v2805)
    t2 = (v2946 - v2811)
    t3 = (v2973 + v2965)
    t4 = (v2811 + v2805)
    t5 = (v2996 + v2992)
    t6 = (v3145 + v2805)
    t7 = (v3182 - v3163)
    t8 = (v3203 + v3184)
    t9 = (v3224 + v3184)
   t10 = (v3265 + v2805)
   t11 = (v3267 + v3247)
   t12 = (v3275 - v3294)
   t13 = (v3931 - v3946)
   t14 = (v3948 + v3867)
   t15 = (v3946 - v3294)
   t16 = (v3981 + v3990)
   t17 = (v4017 + v4009)
   t18 = (v4033 - v3988)
   t19 = (v3933 + v4035)
   t20 = (v4058 - v4029)
   t21 = (v4076 + v3933)
   t22 = (v4078 - v4029)
   t23 = (v3988 + v4096)
   t24 = (v4029 + v4115)
   t25 = (v4086 - v4131)
   t26 = (v4123 + v4131)
   t27 = (v4035 - v4613)
   t28 = (v4620 + v4628)
   t29 = (v4793 + v3990)
   t30 = (v4808 + v4800)
   t31 = (v4630 - v4820)
   t32 = (v4860 - v4820)
   t33 = (v4862 - v4613)
   t34 = (v4878 - v4856)
   t35 = (v4886 + v4894)
   t36 = (v4613 + v2805)
   t37 = (v4912 + v4820)
   t38 = (v4920 + v4856)
   t39 = (v4928 + v4938)
   t40 = (v6003 ^ v5999)
   t41 = (v6005 * v5999)
   t42 = (v6016 >> 0x3c)
   t43 = (v6025 >> 0x28)
   t44 = zext<?>(v6036)
   t45 = (v6029 >> (zext<64>(extract<7:0>(v6018)) & 0x3f))
   t46 = (v6039 ^ v6012)
   t47 = (v6046 * v5999)
   t48 = (v6059 ^ v6057)
   t49 = (v6063 * v6057)
   t50 = (v6074 >> 0x3c)
   t51 = (v6083 >> 0x28)
   t52 = zext<?>(v6094)
   t53 = (v6087 >> (zext<64>(extract<7:0>(v6076)) & 0x3f))
   t54 = (v6097 ^ v6070)
   t55 = (v6104 * v6057)
   t56 = (v6111 ^ v6053)
   t57 = (v6122 ^ v6115)
   t58 = (v6131 ^ v6133)
   t59 = (v6135 * v6133)
   t60 = (v6146 >> 0x3c)
   t61 = (v6155 >> 0x28)
   t62 = zext<?>(v6166)
   t63 = (v6159 >> (zext<64>(extract<7:0>(v6148)) & 0x3f))
   t64 = (v6169 ^ v6142)
   t65 = (v6176 * v6133)
   t66 = (v6183 ^ v6053)
   t67 = (v6194 ^ v6187)
   t68 = (v6196 | v6124)
   t69 = concat(0x0, ((v6225 == 1) ? 0x1 : 0x0))
   t70 = (v6231 ^ v6229)
   t71 = (v6233 * v6229)
   t72 = (v6244 >> 0x3c)
   t73 = (v6253 >> 0x28)
   t74 = zext<?>(v6264)
   t75 = (v6257 >> (zext<64>(extract<7:0>(v6246)) & 0x3f))
   t76 = (v6267 ^ v6240)
   t77 = (v6291 * v6229)
   t78 = (v6298 ^ v6053)
   t79 = concat(0x0, ((v6324 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v6401)
   t81 = (v6205 * v6579)
   t82 = (v6623 - v6597)
   t83 = (v6633 + v6597)
   t84 = (v6850 - v6842)
   t85 = (v6864 ^ v6860)
   t86 = (v6866 * v6860)
   t87 = (v6877 >> 0x3c)
   t88 = (v6886 >> 0x34)
   t89 = zext<?>(v6899)
   t90 = (v6892 >> (zext<64>(extract<7:0>(v6879)) & 0x3f))
   t91 = (v6909 + v6852)
   t92 = (v6921 ^ v6919)
   t93 = (v6923 * v6919)
   t94 = (v6934 >> 0x3c)
   t95 = (v6943 >> 0x34)
   t96 = zext<?>(v6954)
   t97 = (v6947 >> (zext<64>(extract<7:0>(v6936)) & 0x3f))
   t98 = (v6902 ^ v6873)
   t99 = (v6964 * v6860)
  t100 = (v6957 ^ v6930)
  t101 = (v6975 * v6919)
  t102 = (v6982 ^ v6971)
  t103 = (v6995 ^ v6993)
  t104 = (v6997 * v6993)
  t105 = (v7008 >> 0x3c)
  t106 = (v7017 >> 0x34)
  t107 = zext<?>(v7028)
  t108 = (v7021 >> (zext<64>(extract<7:0>(v7010)) & 0x3f))
  t109 = (v7038 ^ v6986)
  t110 = (v7031 ^ v7004)
  t111 = (v7047 * v6993)
  t112 = (v7054 ^ v6971)
  t113 = (v7067 ^ v7065)
  t114 = (v7069 * v7065)
  t115 = (v7080 >> 0x3c)
  t116 = (v7089 >> 0x34)
  t117 = zext<?>(v7102)
  t118 = (v7095 >> (zext<64>(extract<7:0>(v7082)) & 0x3f))
  t119 = (v7112 ^ v7058)
  t120 = (v7114 | v7040)
  t121 = (v7105 ^ v7091)
  t122 = (v7128 * v7065)
  t123 = (v7135 ^ v6971)
  t124 = (v7146 ^ v7139)
  t125 = (v7148 | v7121)
  t126 = concat(0x0, ((v7164 == 0) ? 0x1 : 0x0))
  t127 = zext<?>(v7180)
  t128 = (v7285 - v7170)
  t129 = (v7298 * v7188)
  t130 = (v7278 - v7170)
  t131 = (v7310 - v7306)
  t132 = (v7337 + v7318)
  t133 = (v7351 ^ v7347)
  t134 = (v7353 * v7347)
  t135 = (v7364 >> 0x3c)
  t136 = (v7392 >> 0x20)
  t137 = zext<?>(v7403)
  t138 = (v7396 >> (zext<64>(extract<7:0>(v7366)) & 0x3f))
  t139 = (v7406 ^ v7360)
  t140 = (v6061 ^ v7420)
  t141 = (v7422 * v7420)
  t142 = (v7433 >> 0x3c)
  t143 = (v7442 >> 0x20)
  t144 = zext<?>(v7453)
  t145 = (v7446 >> (zext<64>(extract<7:0>(v7435)) & 0x3f))
  t146 = (v7413 * v7347)
  t147 = (v7456 ^ v7429)
  t148 = (v7467 * v7420)
  t149 = (v7474 ^ v7463)
  t150 = (v7487 ^ v7485)
  t151 = (v7489 * v7485)
  t152 = (v7500 >> 0x3c)
  t153 = (v7509 >> 0x20)
  t154 = zext<?>(v7520)
  t155 = (v7513 >> (zext<64>(extract<7:0>(v7502)) & 0x3f))
  t156 = (v7530 ^ v7478)
  t157 = (v7523 ^ v7496)
  t158 = (v7539 * v7485)
  t159 = (v7546 ^ v7463)
  t160 = (v7557 ^ v7550)
  t161 = (v7581 + v7170)
  t162 = (v7591 - v7583)
  t163 = (v7559 | v7532)
  t164 = concat(0xb28a48, ((v7623 == 1) ? 0x1 : 0x0))
  t165 = (v7631 ^ v7627)
  t166 = (v7633 * v7627)
  t167 = (v7644 >> 0x3c)
  t168 = (v7653 >> 0x20)
  t169 = zext<?>(v7664)
  t170 = (v7657 >> (zext<64>(extract<7:0>(v7646)) & 0x3f))
  t171 = concat(0xb28a48, (((v7623 == 1) ? 0x1 : 0x0) & 0x1))
  t172 = (v7667 ^ v7640)
  t173 = (v7698 * v7627)
  t174 = (v7705 ^ v7463)
  t175 = concat(0x0, ((v7731 == 1) ? 0x1 : 0x0))
  t176 = (v7737 ^ v7735)
  t177 = (v7739 * v7735)
  t178 = (v7750 >> 0x3c)
  t179 = (v7759 >> 0x20)
  t180 = zext<?>(v7770)
  t181 = (v7763 >> (zext<64>(extract<7:0>(v7752)) & 0x3f))
  t182 = zext<?>(v7781)
  t183 = zext<?>(v7784)
  t184 = (v7773 ^ v7746)
  t185 = (v7792 * v7735)
  t186 = (v7799 ^ v7463)
  t187 = (v7803 - v7170)
  t188 = (v7810 - v7306)
  t189 = (v7826 - v7614)
  t190 = (v7842 + v7834)
  t191 = (v7852 + v3601)
  t192 = (v7854 + v7614)
  t193 = (v7844 * v7785)
  t194 = (v7862 + v7874)
  t195 = (v7876 + v7870)
  t196 = (v7903 * v7905)
  t197 = (v7911 + v6426)
  t198 = (v7913 - v7907)
  t199 = (v7907 + v7931)
  t200 = (v7905 - v7944)
  t201 = (v7956 * v7937)
  t202 = (v7977 - v7984)
  t203 = (v7986 - v7907)
  t204 = (v7994 - v7946)
  t205 = (v8002 - v7958)
  t206 = (v8018 + v8010)
  t207 = (v8028 - v7907)
  t208 = (v8030 - v7946)
  t209 = (v8046 + v7944)
  t210 = (v8038 - v7958)
  t211 = (v7948 - v7958)
  t212 = (v8048 + v7958)
  t213 = (v8094 - v8112)
  t214 = (v8102 + v8112)
  t215 = (v8132 + v8124)
  t216 = (v8116 * v7785)
  t217 = (v8134 + v8153)
  t218 = (v8204 - v8202)
  t219 = (v8206 - v8195)
  t220 = (v8222 + v8214)
  t221 = (v8232 | v7929)
  t222 = (v8243 | v7937)
  t223 = (v8250 * v8224)
  t224 = (v8272 - v8261)
  t225 = (v8288 + v8280)
  t226 = (v8224 - v8261)
  t227 = (v8195 + v8202)
  t228 = (v8306 + v8261)
  t229 = (v8344 + v8336)
  t230 = (v8354 | v8110)
  t231 = (v8328 * v8356)
  t232 = (v8346 + v8363)
  t233 = (v8417 - v8419)
  t234 = (v8569 | v8356)
  t235 = (v8603 * v8605)
  t236 = (v8611 + v8607)
  t237 = (v8607 - v8623)
  t238 = (v8646 + v8638)
  t239 = (v8704 * v8473)
  t240 = (v8712 + v8690)
  t241 = (v8726 * v8605)
  t242 = (v8675 - v8716)
  t243 = (v8716 + v8673)
  t244 = -(v8716)
  t245 = (v8759 - v8673)
  t246 = (v8777 - v8779)
  t247 = (v8605 * v8781)
  t248 = -(v8789)
  t249 = (v8809 + v8789)
  t250 = (v8821 | v8356)
  t251 = (v8779 + v8813)
  t252 = (v8781 - v8813)
  t253 = (v8857 * v8849)
  t254 = (v8813 + v8859)
  t255 = -(v8874)
  t256 = (v8849 - v8859)
  t257 = (v8915 * v8356)
  t258 = (v8940 * v8931)
  t259 = (v8942 + v8479)
  t260 = (v8967 - v2805)
  t261 = (v8969 - v3247)
  t262 = (v8985 + v8977)
  t263 = (v8995 * v8987)
  t264 = (v8997 + v3275)
  t265 = (v8769 + v5819)
  t266 = (v9034 + v9060)
  t267 = (v9050 - v9060)
  t268 = (v9072 * v9080)
  t269 = (v9082 + v9064)
  t270 = (v8592 * v9109)
  t271 = (v9140 + v8859)
  t272 = (v8927 + v9150)
  t273 = (v9199 * v9217)
  t274 = (v9209 + v9219)
  t275 = (v9271 + v9263)
  t276 = (v9273 * v9217)
  t277 = (v9263 - v9281)
  t278 = (v9293 + v9285)
  t279 = (v9315 + v9307)
  t280 = (v9307 - v9325)
  t281 = (v9337 + v9329)
  t282 = (v9339 * v9080)
  t283 = (v9351 + v3653)
  t284 = (v9353 + v8623)
  t285 = (v9369 + v9281)
  t286 = (v9385 + v9325)
  t287 = (v9393 + v9347)
  t288 = (v9409 + v9401)
  t289 = (v9411 + v7884)
  t290 = extract<63:56>(v2048)
  t291 = extract<55:48>(v2048)
  t292 = extract<47:40>(v2048)
  t293 = extract<39:32>(v2048)
  t294 = extract<31:24>(v2048)
  t295 = extract<23:16>(v2048)
  t296 = extract<15:8>(v2048)
  t297 = extract<63:56>(v2050)
  t298 = extract<55:48>(v2050)
  t299 = extract<47:40>(v2050)
  t300 = extract<39:32>(v2050)
  t301 = extract<31:24>(v2050)
  t302 = extract<23:16>(v2050)
  t303 = extract<15:8>(v2050)
  t304 = extract<63:56>(v2054)
  t305 = extract<55:48>(v2054)
  t306 = extract<47:40>(v2054)
  t307 = extract<39:32>(v2054)
  t308 = extract<31:24>(v2054)
  t309 = extract<23:16>(v2054)
  t310 = extract<15:8>(v2054)
  t311 = extract<63:56>(v2058)
  t312 = extract<55:48>(v2058)
  t313 = extract<47:40>(v2058)
  t314 = extract<39:32>(v2058)
  t315 = extract<31:24>(v2058)
  t316 = extract<23:16>(v2058)
  t317 = extract<15:8>(v2058)
  t318 = extract<63:56>(v2056)
  t319 = extract<55:48>(v2056)
  t320 = extract<47:40>(v2056)
  t321 = extract<39:32>(v2056)
  t322 = extract<31:24>(v2056)
  t323 = extract<23:16>(v2056)
  t324 = extract<15:8>(v2056)
  t325 = extract<63:56>(v2051)
  t326 = extract<55:48>(v2051)
  t327 = extract<47:40>(v2051)
  t328 = extract<39:32>(v2051)
  t329 = extract<31:24>(v2051)
  t330 = extract<23:16>(v2051)
  t331 = extract<15:8>(v2051)
  t332 = extract<63:56>(v2053)
  t333 = extract<55:48>(v2053)
  t334 = extract<47:40>(v2053)
  t335 = extract<39:32>(v2053)
  t336 = extract<31:24>(v2053)
  t337 = extract<23:16>(v2053)
  t338 = extract<15:8>(v2053)
  t339 = extract<63:56>(v2055)
  t340 = extract<55:48>(v2055)
  t341 = extract<47:40>(v2055)
  t342 = extract<39:32>(v2055)
  t343 = extract<31:24>(v2055)
  t344 = extract<23:16>(v2055)
  t345 = extract<15:8>(v2055)
  t346 = extract<63:56>(v2057)
  t347 = extract<55:48>(v2057)
  t348 = extract<47:40>(v2057)
  t349 = extract<39:32>(v2057)
  t350 = extract<31:24>(v2057)
  t351 = extract<23:16>(v2057)
  t352 = extract<15:8>(v2057)
  t353 = extract<63:56>(v2403)
  t354 = extract<55:48>(v2403)
  t355 = extract<47:40>(v2403)
  t356 = extract<39:32>(v2403)
  t357 = extract<31:24>(v2403)
  t358 = extract<23:16>(v2403)
  t359 = extract<15:8>(v2403)
  t360 = extract<63:56>(v2059)
  t361 = extract<55:48>(v2059)
  t362 = extract<47:40>(v2059)
  t363 = extract<39:32>(v2059)
  t364 = extract<31:24>(v2059)
  t365 = extract<23:16>(v2059)
  t366 = extract<15:8>(v2059)
  t367 = extract<63:56>(v2049)
  t368 = extract<55:48>(v2049)
  t369 = extract<47:40>(v2049)
  t370 = extract<39:32>(v2049)
  t371 = extract<31:24>(v2049)
  t372 = extract<23:16>(v2049)
  t373 = extract<15:8>(v2049)
  t374 = extract<63:56>(v2946)
  t375 = extract<55:48>(v2946)
  t376 = extract<47:40>(v2946)
  t377 = extract<39:32>(v2946)
  t378 = extract<31:24>(v2946)
  t379 = extract<23:16>(v2946)
  t380 = extract<15:8>(v2946)
  t381 = extract<63:56>(v2805)
  t382 = extract<55:48>(v2805)
  t383 = extract<47:40>(v2805)
  t384 = extract<39:32>(v2805)
  t385 = extract<31:24>(v2805)
  t386 = extract<23:16>(v2805)
  t387 = extract<15:8>(v2805)
  t388 = extract<63:56>(v3163)
  t389 = extract<55:48>(v3163)
  t390 = extract<47:40>(v3163)
  t391 = extract<39:32>(v3163)
  t392 = extract<31:24>(v3163)
  t393 = extract<23:16>(v3163)
  t394 = extract<15:8>(v3163)
  t395 = extract<63:56>(v3184)
  t396 = extract<55:48>(v3184)
  t397 = extract<47:40>(v3184)
  t398 = extract<39:32>(v3184)
  t399 = extract<31:24>(v3184)
  t400 = extract<23:16>(v3184)
  t401 = extract<15:8>(v3184)
  t402 = extract<63:56>(v3205)
  t403 = extract<55:48>(v3205)
  t404 = extract<47:40>(v3205)
  t405 = extract<39:32>(v3205)
  t406 = extract<31:24>(v3205)
  t407 = extract<23:16>(v3205)
  t408 = extract<15:8>(v3205)
  t409 = extract<63:56>(v3226)
  t410 = extract<55:48>(v3226)
  t411 = extract<47:40>(v3226)
  t412 = extract<39:32>(v3226)
  t413 = extract<31:24>(v3226)
  t414 = extract<23:16>(v3226)
  t415 = extract<15:8>(v3226)
  t416 = extract<63:56>(v3275)
  t417 = extract<55:48>(v3275)
  t418 = extract<47:40>(v3275)
  t419 = extract<39:32>(v3275)
  t420 = extract<31:24>(v3275)
  t421 = extract<23:16>(v3275)
  t422 = extract<15:8>(v3275)
  t423 = extract<63:56>(v3614)
  t424 = extract<55:48>(v3614)
  t425 = extract<47:40>(v3614)
  t426 = extract<39:32>(v3614)
  t427 = extract<31:24>(v3614)
  t428 = extract<23:16>(v3614)
  t429 = extract<15:8>(v3614)
  t430 = extract<63:56>(v3627)
  t431 = extract<55:48>(v3627)
  t432 = extract<47:40>(v3627)
  t433 = extract<39:32>(v3627)
  t434 = extract<31:24>(v3627)
  t435 = extract<23:16>(v3627)
  t436 = extract<15:8>(v3627)
  t437 = extract<63:56>(v3666)
  t438 = extract<55:48>(v3666)
  t439 = extract<47:40>(v3666)
  t440 = extract<39:32>(v3666)
  t441 = extract<31:24>(v3666)
  t442 = extract<23:16>(v3666)
  t443 = extract<15:8>(v3666)
  t444 = extract<63:56>(v3692)
  t445 = extract<55:48>(v3692)
  t446 = extract<47:40>(v3692)
  t447 = extract<39:32>(v3692)
  t448 = extract<31:24>(v3692)
  t449 = extract<23:16>(v3692)
  t450 = extract<15:8>(v3692)
  t451 = extract<63:56>(v3705)
  t452 = extract<55:48>(v3705)
  t453 = extract<47:40>(v3705)
  t454 = extract<39:32>(v3705)
  t455 = extract<31:24>(v3705)
  t456 = extract<23:16>(v3705)
  t457 = extract<15:8>(v3705)
  t458 = extract<63:56>(v3718)
  t459 = extract<55:48>(v3718)
  t460 = extract<47:40>(v3718)
  t461 = extract<39:32>(v3718)
  t462 = extract<31:24>(v3718)
  t463 = extract<23:16>(v3718)
  t464 = extract<15:8>(v3718)
  t465 = extract<63:56>(v3990)
  t466 = extract<55:48>(v3990)
  t467 = extract<47:40>(v3990)
  t468 = extract<39:32>(v3990)
  t469 = extract<31:24>(v3990)
  t470 = extract<23:16>(v3990)
  t471 = extract<15:8>(v3990)
  t472 = extract<63:56>(v4942)
  t473 = extract<55:48>(v4942)
  t474 = extract<47:40>(v4942)
  t475 = extract<39:32>(v4942)
  t476 = extract<31:24>(v4942)
  t477 = extract<23:16>(v4942)
  t478 = extract<15:8>(v4942)
  t479 = extract<31:0>(v6018)
  t480 = extract<31:0>(v6076)
  t481 = extract<31:0>(v6148)
  t482 = extract<31:0>(v6246)
  t483 = (v6302 - v6309)
  t484 = (extract<31:0>(v6334) & extract<31:0>(v6227))
  t485 = extract<63:56>(v6402)
  t486 = extract<55:48>(v6402)
  t487 = extract<47:40>(v6402)
  t488 = extract<39:32>(v6402)
  t489 = extract<31:24>(v6401)
  t490 = extract<23:16>(v6401)
  t491 = extract<15:8>(v6401)
  t492 = extract<63:56>(v6579)
  t493 = extract<55:48>(v6579)
  t494 = extract<47:40>(v6579)
  t495 = extract<39:32>(v6579)
  t496 = extract<31:0>(v6879)
  t497 = extract<31:0>(v6936)
  t498 = extract<31:0>(v7010)
  t499 = extract<31:0>(v7082)
  t500 = (extract<31:0>(v7168) & 0x1)
  t501 = extract<63:56>(v7181)
  t502 = extract<55:48>(v7181)
  t503 = extract<47:40>(v7181)
  t504 = extract<39:32>(v7181)
  t505 = extract<31:24>(v7180)
  t506 = extract<23:16>(v7180)
  t507 = extract<15:8>(v7180)
  t508 = extract<63:56>(v7170)
  t509 = extract<55:48>(v7170)
  t510 = extract<47:40>(v7170)
  t511 = extract<39:32>(v7170)
  t512 = extract<31:24>(v7170)
  t513 = extract<23:16>(v7170)
  t514 = extract<15:8>(v7170)
  t515 = extract<63:56>(v7306)
  t516 = extract<55:48>(v7306)
  t517 = extract<47:40>(v7306)
  t518 = extract<39:32>(v7306)
  t519 = extract<31:24>(v7306)
  t520 = extract<23:16>(v7306)
  t521 = extract<15:8>(v7306)
  t522 = extract<31:0>(v7366)
  t523 = extract<31:0>(v7435)
  t524 = extract<31:0>(v7502)
  t525 = extract<31:0>(v7646)
  t526 = (v7709 - v7716)
  t527 = extract<31:0>(v7752)
  t528 = (((v7623 == 1) ? 0x1 : 0x0) & 0x1)
  t529 = zext<?>(v7780)
  t530 = (extract<31:0>(v7733) & v7781)
  t531 = extract<63:56>(v7884)
  t532 = extract<55:48>(v7884)
  t533 = extract<47:40>(v7884)
  t534 = extract<39:32>(v7884)
  t535 = extract<31:24>(v7884)
  t536 = extract<23:16>(v7884)
  t537 = extract<15:8>(v7884)
  t538 = extract<63:56>(v7937)
  t539 = extract<55:48>(v7937)
  t540 = extract<47:40>(v7937)
  t541 = extract<39:32>(v7937)
  t542 = extract<63:56>(v7785)
  t543 = extract<55:48>(v7785)
  t544 = extract<47:40>(v7785)
  t545 = extract<39:32>(v7785)
  t546 = extract<31:24>(v7784)
  t547 = extract<23:16>(v7784)
  t548 = extract<15:8>(v7784)
  t549 = extract<63:56>(v8157)
  t550 = extract<55:48>(v8157)
  t551 = extract<47:40>(v8157)
  t552 = extract<39:32>(v8157)
  t553 = extract<31:24>(v8157)
  t554 = extract<23:16>(v8157)
  t555 = extract<15:8>(v8157)
  t556 = extract<63:56>(v8367)
  t557 = extract<55:48>(v8367)
  t558 = extract<47:40>(v8367)
  t559 = extract<39:32>(v8367)
  t560 = extract<31:24>(v8367)
  t561 = extract<23:16>(v8367)
  t562 = extract<15:8>(v8367)
  t563 = extract<63:56>(v8498)
  t564 = extract<55:48>(v8498)
  t565 = extract<47:40>(v8498)
  t566 = extract<39:32>(v8498)
  t567 = extract<31:24>(v8498)
  t568 = extract<23:16>(v8498)
  t569 = extract<15:8>(v8498)
  t570 = extract<63:56>(v8623)
  t571 = extract<55:48>(v8623)
  t572 = extract<47:40>(v8623)
  t573 = extract<39:32>(v8623)
  t574 = extract<31:24>(v8623)
  t575 = extract<23:16>(v8623)
  t576 = extract<15:8>(v8623)
  t577 = extract<63:56>(v8734)
  t578 = extract<55:48>(v8734)
  t579 = extract<47:40>(v8734)
  t580 = extract<39:32>(v8734)
  t581 = extract<31:24>(v8734)
  t582 = extract<23:16>(v8734)
  t583 = extract<15:8>(v8734)
  t584 = extract<63:56>(v8830)
  t585 = extract<55:48>(v8830)
  t586 = extract<47:40>(v8830)
  t587 = extract<39:32>(v8830)
  t588 = extract<31:24>(v8830)
  t589 = extract<23:16>(v8830)
  t590 = extract<15:8>(v8830)
  t591 = extract<63:56>(v8859)
  t592 = extract<55:48>(v8859)
  t593 = extract<47:40>(v8859)
  t594 = extract<39:32>(v8859)
  t595 = extract<31:24>(v8859)
  t596 = extract<23:16>(v8859)
  t597 = extract<15:8>(v8859)
  t598 = extract<63:56>(v8946)
  t599 = extract<55:48>(v8946)
  t600 = extract<47:40>(v8946)
  t601 = extract<39:32>(v8946)
  t602 = extract<31:24>(v8946)
  t603 = extract<23:16>(v8946)
  t604 = extract<15:8>(v8946)
  t605 = extract<63:56>(v9001)
  t606 = extract<55:48>(v9001)
  t607 = extract<47:40>(v9001)
  t608 = extract<39:32>(v9001)
  t609 = extract<31:24>(v9001)
  t610 = extract<23:16>(v9001)
  t611 = extract<15:8>(v9001)
  t612 = extract<63:56>(v9086)
  t613 = extract<55:48>(v9086)
  t614 = extract<47:40>(v9086)
  t615 = extract<39:32>(v9086)
  t616 = extract<31:24>(v9086)
  t617 = extract<23:16>(v9086)
  t618 = extract<15:8>(v9086)
  t619 = extract<63:56>(v9121)
  t620 = extract<55:48>(v9121)
  t621 = extract<47:40>(v9121)
  t622 = extract<39:32>(v9121)
  t623 = extract<31:24>(v9121)
  t624 = extract<23:16>(v9121)
  t625 = extract<15:8>(v9121)
  t626 = extract<63:56>(v9158)
  t627 = extract<55:48>(v9158)
  t628 = extract<47:40>(v9158)
  t629 = extract<39:32>(v9158)
  t630 = extract<31:24>(v9158)
  t631 = extract<23:16>(v9158)
  t632 = extract<15:8>(v9158)
  t633 = extract<63:56>(v9223)
  t634 = extract<55:48>(v9223)
  t635 = extract<47:40>(v9223)
  t636 = extract<39:32>(v9223)
  t637 = extract<31:24>(v9223)
  t638 = extract<23:16>(v9223)
  t639 = extract<15:8>(v9223)
  t640 = extract<7:0>(v9487)
  t641 = (0x2 * extract<7:0>(v9487))
  t642 = (0x3 * extract<7:0>(v9487))
  t643 = (0x4 * extract<7:0>(v9487))
  t644 = (0x5 * extract<7:0>(v9487))
  t645 = (0x6 * extract<7:0>(v9487))
  t646 = (0x7 * extract<7:0>(v9487))
  t647 = (0x8 * extract<7:0>(v9487))
  t648 = (0x9 * extract<7:0>(v9487))
  t649 = (0xa * extract<7:0>(v9487))
  t650 = (0xb * extract<7:0>(v9487))
  t651 = (0xc * extract<7:0>(v9487))
  t652 = (0xd * extract<7:0>(v9487))
  t653 = (0xe * extract<7:0>(v9487))
  t654 = (0xf * extract<7:0>(v9487))
  t655 = (0x10 * extract<7:0>(v9487))
  t656 = (0x11 * extract<7:0>(v9487))
  t657 = (0x12 * extract<7:0>(v9487))
  t658 = (0x13 * extract<7:0>(v9487))
  t659 = (0x14 * extract<7:0>(v9487))
  t660 = (0x15 * extract<7:0>(v9487))
  t661 = (0x16 * extract<7:0>(v9487))
  t662 = (0x17 * extract<7:0>(v9487))
  t663 = (0x18 * extract<7:0>(v9487))
  t664 = (0x19 * extract<7:0>(v9487))
  t665 = (0x1a * extract<7:0>(v9487))
  t666 = (0x1b * extract<7:0>(v9487))
  t667 = (0x1c * extract<7:0>(v9487))
  t668 = (0x1d * extract<7:0>(v9487))
  t669 = (0x1e * extract<7:0>(v9487))
  t670 = (0x1f * extract<7:0>(v9487))
  t671 = (0x20 * extract<7:0>(v9487))
  t672 = (0x21 * extract<7:0>(v9487))
  t673 = (0x22 * extract<7:0>(v9487))
  t674 = (0x23 * extract<7:0>(v9487))
  t675 = (0x24 * extract<7:0>(v9487))
  t676 = (0x25 * extract<7:0>(v9487))
  t677 = (0x26 * extract<7:0>(v9487))
  t678 = (0x27 * extract<7:0>(v9487))
  t679 = (0x28 * extract<7:0>(v9487))
  t680 = (0x29 * extract<7:0>(v9487))
  t681 = (0x2a * extract<7:0>(v9487))
  t682 = (0x2b * extract<7:0>(v9487))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140edac42: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14278b6e8: mov rbp, rsp
    rbp = v2783;

    // 0x14278b6f2: mov r15, qword ptr [r12 + 0x120]
    r15 = v2057;

    // 0x14278b6fa: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x14278b737: mov rsi, rcx
    rsi = v2865;

    // 0x14278b76f: mov rdi, rcx
    rdi = v2929;

    // 0x14278b780: sub rcx, r15
    rcx = t1;

    // 0x14278b787: sub rcx, r14
    rcx = t2;

    // 0x14278b794: add rdx, rcx
    rdx = t3;

    // 0x14278b797: mov rcx, rdi
    rcx = v2931;

    // 0x14278b79a: or rcx, rsi
    rcx = v2867;

    // 0x14278b79d: imul rdx, rcx
    rdx = v2975;

    // 0x14278b7a1: add r14, r15
    r14 = t4;

    // 0x14278b7a4: add r14, rdx
    r14 = t5;

    // 0x14278b7b1: mov r9, r10
    r9 = v2910;

    // 0x14278b7bb: mov rdx, r9
    rdx = v3023;

    // 0x14278b7cd: mov r8, r9
    r8 = v3023;

    // 0x14278b7eb: mov r9, r10
    r9 = v2910;

    // 0x14278b7ee: mov rbx, r10
    rbx = v2910;

    // 0x14278b7f8: mov rdx, r9
    rdx = v3097;

    // 0x14278b7ff: mov r10, r9
    r10 = v3097;

    // 0x14278b80c: xor r10, r9
    r10 = v3097;

    // 0x14278b813: mov r9, r10
    r9 = v3137;

    // 0x14278b827: add rcx, r15
    rcx = t6;

    // 0x14278b83b: sub rdx, rcx
    rdx = t7;

    // 0x14278b845: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14278b84a: add rcx, rdx
    rcx = t8;

    // 0x14278b859: add rcx, rdx
    rcx = t9;

    // 0x14278b881: add rdi, r15
    rdi = t10;

    // 0x14278b884: add rdi, rcx
    rdi = t11;

    // 0x14278b895: sub rdi, r10
    rdi = t12;

    // 0x14278b89b: mov r15, r9
    r15 = v3141;

    // 0x14278b8c1: mov r11, rbx
    r11 = v3088;

    // 0x14278b8c4: mov rax, rbx
    rax = v3088;

    // 0x14278b8d5: mov rdx, r11
    rdx = v3366;

    // 0x14278b8dc: mov rbx, r11
    rbx = v3366;

    // 0x14278b930: mov rdx, rax
    rdx = v3486;

    // 0x14278b937: mov r11, rax
    r11 = v3486;

    // 0x14278b98a: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14278b995: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14278b9a1: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14278b9ad: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14278b9b9: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14278b9c8: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14278b9d7: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14278b9e3: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14278b9ef: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14278b9fe: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14278ba35: mov r8, rdx
    r8 = v3746;

    // 0x14278ba4d: sub rcx, rdi
    rcx = v3769;

    // 0x14278ba50: lea rdx, [rdi + r10]
    rdx = v3294;

    // 0x14278ba54: mov r15, qword ptr [rbp - 0x78]
    r15 = v2835;

    // 0x14278ba58: or r15, rbx
    r15 = v3599;

    // 0x14278ba5f: imul rcx, r15
    rcx = v3788;

    // 0x14278ba71: mov rdi, rsi
    rdi = v3733;

    // 0x14278ba74: mov rdx, rsi
    rdx = v3733;

    // 0x14278ba7e: mov r9, rdi
    r9 = v3835;

    // 0x14278ba95: mov r14, r13
    r14 = v2807;

    // 0x14278bab3: mov r8, rax
    r8 = v3878;

    // 0x14278babd: mov rcx, rdx
    rcx = v3910;

    // 0x14278bac0: mov rdi, rdx
    rdi = v3910;

    // 0x14278baca: mov rax, qword ptr [rbp - 0x80]
    rax = v2805;

    // 0x14278bace: sub rcx, rax
    rcx = t13;

    // 0x14278bad1: add rcx, rsi
    rcx = t14;

    // 0x14278bad8: add rcx, r9
    rcx = v3956;

    // 0x14278bae8: mov r9, rax
    r9 = v3946;

    // 0x14278baeb: sub rax, r10
    rax = t15;

    // 0x14278baf5: add rdx, rax
    rdx = t16;

    // 0x14278bb02: add rsi, rdx
    rsi = t17;

    // 0x14278bb05: mov rax, qword ptr [rbp - 0x28]
    rax = v2897;

    // 0x14278bb09: imul rcx, rax
    rcx = v3971;

    // 0x14278bb0d: mov r13, r10
    r13 = v3294;

    // 0x14278bb10: sub r13, r9
    r13 = t18;

    // 0x14278bb1b: lea rdx, [rdi + r13]
    rdx = t19;

    // 0x14278bb1f: sub rdx, rcx
    rdx = t20;

    // 0x14278bb22: add rdx, rsi
    rdx = v4060;

    // 0x14278bb25: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2946;

    // 0x14278bb29: add rsi, rdi
    rsi = t21;

    // 0x14278bb2c: sub rsi, rcx
    rsi = t22;

    // 0x14278bb40: add r9, rdi
    r9 = t23;

    // 0x14278bb43: add rcx, r9
    rcx = t24;

    // 0x14278bb46: imul rdx, qword ptr [rbp - 0x38]
    rdx = v4068;

    // 0x14278bb4b: sub rsi, rdx
    rsi = t25;

    // 0x14278bb4e: add rcx, rdx
    rcx = t26;

    // 0x14278bb51: imul rsi, rbx
    rsi = v4135;

    // 0x14278bb55: mov r9, qword ptr [rsi + rcx]
    r9 = v3754;

    // 0x14278bb6a: mov rdx, r9
    rdx = v4155;

    // 0x14278bb77: mov rcx, r9
    rcx = v4155;

    // 0x14278bb95: imul rdx, rax
    rdx = v4229;

    // 0x14278bba7: mov rdi, r14
    rdi = v3876;

    // 0x14278bbb1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3640;

    // 0x14278bbd3: mov r11, qword ptr [rbp - 0x10]
    r11 = v3769;

    // 0x14278bbd7: sub r11, rcx
    r11 = v4308;

    // 0x14278bbda: mov r14, rcx
    r14 = v4304;

    // 0x14278bbe7: mov rax, r8
    rax = v4241;

    // 0x14278bbf1: mov rsi, rax
    rsi = v4331;

    // 0x14278bc00: mov rdi, rax
    rdi = v4331;

    // 0x14278bc0d: imul r11, r15
    r11 = v4310;

    // 0x14278bc1f: mov r15, r8
    r15 = v4241;

    // 0x14278bc29: mov rsi, r15
    rsi = v4407;

    // 0x14278bc30: mov rdx, r15
    rdx = v4407;

    // 0x14278bc4e: mov r9, rdi
    r9 = v4458;

    // 0x14278bc5b: mov rdi, r8
    rdi = v4241;

    // 0x14278bc65: mov r11, r8
    r11 = v4241;

    // 0x14278bc6f: mov rsi, r11
    rsi = v4495;

    // 0x14278bc76: mov r15, r11
    r15 = v4495;

    // 0x14278bcb4: add r14, r10
    r14 = v3294;

    // 0x14278bccf: mov r12, qword ptr [rbp - 0x40]
    r12 = v3876;

    // 0x14278bcd6: sub r13, r8
    r13 = t27;

    // 0x14278bce3: add r13, rax
    r13 = t28;

    // 0x14278bcf8: mov r11, rdi
    r11 = v4473;

    // 0x14278bd02: mov rsi, r11
    rsi = v4665;

    // 0x14278bd09: mov r15, r11
    r15 = v4665;

    // 0x14278bd37: mov rax, rcx
    rax = v4730;

    // 0x14278bd3a: mov r14, rcx
    r14 = v4730;

    // 0x14278bd55: sub rdx, rax
    rdx = v4765;

    // 0x14278bd72: add rdx, qword ptr [rbp - 0x90]
    rdx = t29;

    // 0x14278bd83: add rsi, rdx
    rsi = t30;

    // 0x14278bd86: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2897;

    // 0x14278bd8a: imul rcx, rdi
    rcx = v4783;

    // 0x14278bd8e: mov r11, qword ptr [rbp - 0x58]
    r11 = v3571;

    // 0x14278bd96: sub r13, rcx
    r13 = t31;

    // 0x14278bd99: add r13, rsi
    r13 = v4830;

    // 0x14278bd9c: sub r13, rax
    r13 = v4838;

    // 0x14278bd9f: mov r15, qword ptr [rbp - 0x38]
    r15 = v2865;

    // 0x14278bda3: imul r13, r15
    r13 = v4846;

    // 0x14278bda7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2946;

    // 0x14278bdab: sub rdx, rcx
    rdx = t32;

    // 0x14278bdae: sub rdx, r8
    rdx = t33;

    // 0x14278bdb1: sub rdx, rax
    rdx = v4870;

    // 0x14278bdb4: sub rdx, r13
    rdx = t34;

    // 0x14278bdc1: add rdx, rsi
    rdx = t35;

    // 0x14278bdc4: add r8, qword ptr [rbp - 0x80]
    r8 = t36;

    // 0x14278bdc8: add r8, rax
    r8 = v4904;

    // 0x14278bdcb: add r8, rcx
    r8 = t37;

    // 0x14278bdce: add r8, r13
    r8 = t38;

    // 0x14278bdd1: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3599;

    // 0x14278bdd5: imul rdx, rbx
    rdx = v4896;

    // 0x14278bdd9: add r8, rdx
    r8 = t39;

    // 0x14278bde0: mov r9, qword ptr [rbp - 0x18]
    r9 = v3640;

    // 0x14278bdee: mov rax, r14
    rax = v4739;

    // 0x14278be02: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3878;

    // 0x14278be09: add rcx, rax
    rcx = v4994;

    // 0x14278be0f: mov r8, rcx
    r8 = v4996;

    // 0x14278be40: imul rcx, rdi
    rcx = v5016;

    // 0x14278be4b: add r10, rsi
    r10 = v5059;

    // 0x14278be5e: sub r10, rax
    r10 = v5067;

    // 0x14278be61: mov r8, r15
    r8 = v4854;

    // 0x14278be64: imul r10, r15
    r10 = v5092;

    // 0x14278be7b: mov r11, rsi
    r11 = v5124;

    // 0x14278be7e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4096;

    // 0x14278be85: add rdx, rax
    rdx = v5136;

    // 0x14278bebc: imul rdx, rdi
    rdx = v5207;

    // 0x14278bee5: mov r15, qword ptr [rbp - 0x70]
    r15 = v3679;

    // 0x14278bee9: mov rcx, r15
    rcx = v5256;

    // 0x14278beef: mov rax, r15
    rax = v5256;

    // 0x14278bef9: imul r11, rbx
    r11 = v5132;

    // 0x14278bf04: imul r12, r8
    r12 = v5246;

    // 0x14278bf0f: mov rdi, r10
    rdi = v5302;

    // 0x14278bf21: add rdi, rsi
    rdi = v5315;

    // 0x14278bf2b: mov r9, r13
    r9 = v5338;

    // 0x14278bf32: add r9, rdi
    r9 = v5330;

    // 0x14278bfa8: mov rcx, r8
    rcx = v5368;

    // 0x14278c05c: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3653;

    // 0x14278c06a: mov rcx, rdi
    rcx = v5819;

    // 0x14278c090: mov r8, rcx
    r8 = v5887;

    // 0x14278c093: imul rax, qword ptr [rbp - 0x48]
    rax = v5861;

    // 0x14278c0a2: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4241;

    // 0x14278c0b0: mov rsi, rcx
    rsi = v5912;

    // 0x14278c0b7: mov rdi, rcx
    rdi = v5912;

    // 0x14278c0ba: mov r9, rcx
    r9 = v5912;

    // 0x14278c0cc: shr rdi, cl
    rdi = v5933;

    // 0x14278c0e7: mov r9, rdi
    r9 = v5979;

    // 0x14278c0fb: mov r8, qword ptr [rbp - 0x50]
    r8 = v3627;

    // 0x14278c0ff: mov rdx, r8
    rdx = v6001;

    // 0x14278c102: xor rdx, rax
    rdx = t40;

    // 0x14278c105: imul rdx, rax
    rdx = t41;

    // 0x14278c109: mov rsi, rdx
    rsi = v6012;

    // 0x14278c10c: shr rsi, 0x3c
    rsi = t42;

    // 0x14278c110: mov rdi, rdx
    rdi = v6012;

    // 0x14278c116: shr rdi, cl
    rdi = t43;

    // 0x14278c119: mov ecx, esi
    rcx = t44;

    // 0x14278c11b: shr rdi, cl
    rdi = t45;

    // 0x14278c11e: xor rdi, rdx
    rdi = t46;

    // 0x14278c121: imul rdi, rax
    rdi = t47;

    // 0x14278c12f: mov rdx, r8
    rdx = v6001;

    // 0x14278c132: mov r13, r8
    r13 = v6001;

    // 0x14278c135: xor rdx, rax
    rdx = t48;

    // 0x14278c138: imul rdx, rax
    rdx = t49;

    // 0x14278c13c: mov rsi, rdx
    rsi = v6070;

    // 0x14278c13f: shr rsi, 0x3c
    rsi = t50;

    // 0x14278c143: mov r8, rdx
    r8 = v6070;

    // 0x14278c149: shr r8, cl
    r8 = t51;

    // 0x14278c14c: mov ecx, esi
    rcx = t52;

    // 0x14278c14e: shr r8, cl
    r8 = t53;

    // 0x14278c151: xor r8, rdx
    r8 = t54;

    // 0x14278c154: imul r8, rax
    r8 = t55;

    // 0x14278c158: xor r8, rdi
    r8 = t56;

    // 0x14278c165: xor rdx, r8
    rdx = t57;

    // 0x14278c168: mov rax, r13
    rax = v6061;

    // 0x14278c175: xor rax, r11
    rax = t58;

    // 0x14278c178: imul rax, r11
    rax = t59;

    // 0x14278c17c: mov rsi, rax
    rsi = v6142;

    // 0x14278c17f: shr rsi, 0x3c
    rsi = t60;

    // 0x14278c183: mov r8, rax
    r8 = v6142;

    // 0x14278c189: shr r8, cl
    r8 = t61;

    // 0x14278c18c: mov ecx, esi
    rcx = t62;

    // 0x14278c18e: shr r8, cl
    r8 = t63;

    // 0x14278c191: xor r8, rax
    r8 = t64;

    // 0x14278c194: imul r8, r11
    r8 = t65;

    // 0x14278c198: xor r8, rdi
    r8 = t66;

    // 0x14278c1a5: xor rcx, r8
    rcx = t67;

    // 0x14278c1b7: or rcx, rdx
    rcx = t68;

    // 0x14278c1ba: sete bl
    rbx = t69;

    // 0x14278c1c7: mov r8, r13
    r8 = v6061;

    // 0x14278c1ca: xor r8, rdx
    r8 = t70;

    // 0x14278c1cd: imul r8, rdx
    r8 = t71;

    // 0x14278c1d1: mov rsi, r8
    rsi = v6240;

    // 0x14278c1d4: shr rsi, 0x3c
    rsi = t72;

    // 0x14278c1d8: mov r9, r8
    r9 = v6240;

    // 0x14278c1de: shr r9, cl
    r9 = t73;

    // 0x14278c1e1: mov ecx, esi
    rcx = t74;

    // 0x14278c1e3: shr r9, cl
    r9 = t75;

    // 0x14278c1e6: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4155;

    // 0x14278c1ed: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4381;

    // 0x14278c1f1: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4579;

    // 0x14278c1fc: xor r9, r8
    r9 = t76;

    // 0x14278c1ff: imul r9, rdx
    r9 = t77;

    // 0x14278c203: xor r9, rdi
    r9 = t78;

    // 0x14278c21f: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4942;

    // 0x14278c223: mov rcx, qword ptr [rcx + rsi]
    rcx = v6274;

    // 0x14278c227: sete dl
    rdx = t79;

    // 0x14278c22a: mov r14, rdx
    r14 = v6332;

    // 0x14278c237: mov r10, rcx
    r10 = v6330;

    // 0x14278c23a: mov rdi, rcx
    rdi = v6330;

    // 0x14278c244: mov rsi, r10
    rsi = v6349;

    // 0x14278c24b: mov r11, qword ptr [rbp - 0x40]
    r11 = v3876;

    // 0x14278c258: mov r8, r10
    r8 = v6349;

    // 0x14278c265: and r14d, ebx
    r14 = t80;

    // 0x14278c268: mov r12, r14
    r12 = v6402;

    // 0x14278c27c: mov r15, rdi
    r15 = v6340;

    // 0x14278c27f: mov r14, rdi
    r14 = v6340;

    // 0x14278c289: mov rsi, r15
    rsi = v6435;

    // 0x14278c290: mov rdi, r15
    rdi = v6435;

    // 0x14278c2b8: mov r10, r14
    r10 = v6426;

    // 0x14278c2c2: mov rsi, r10
    rsi = v6508;

    // 0x14278c2c9: mov rbx, r10
    rbx = v6508;

    // 0x14278c2fa: mov r8, qword ptr [rbp - 0x68]
    r8 = v4730;

    // 0x14278c2fe: or r8, r12
    r8 = v6409;

    // 0x14278c305: imul rax, r8
    rax = t81;

    // 0x14278c30c: mov r11, qword ptr [rbp - 0x28]
    r11 = v2897;

    // 0x14278c324: sub r9, rax
    r9 = t82;

    // 0x14278c327: imul r9, r8
    r9 = v6625;

    // 0x14278c33b: mov r10, r14
    r10 = v6426;

    // 0x14278c349: mov rsi, r10
    rsi = v6668;

    // 0x14278c350: mov r15, r10
    r15 = v6668;

    // 0x14278c37d: mov r10, rsi
    r10 = v6743;

    // 0x14278c38a: mov rbx, r14
    rbx = v6426;

    // 0x14278c394: mov rsi, rbx
    rsi = v6758;

    // 0x14278c39b: mov r14, rbx
    r14 = v6758;

    // 0x14278c3af: mov r11, r10
    r11 = v6793;

    // 0x14278c3c7: add r9, rax
    r9 = t83;

    // 0x14278c3ca: mov rbx, r14
    rbx = v6824;

    // 0x14278c3cd: sub rbx, r9
    rbx = t84;

    // 0x14278c3da: mov r10, qword ptr [rbp - 0x60]
    r10 = v3692;

    // 0x14278c3de: mov rdi, r10
    rdi = v6862;

    // 0x14278c3e1: xor rdi, rsi
    rdi = t85;

    // 0x14278c3e4: imul rdi, rsi
    rdi = t86;

    // 0x14278c3e8: mov rdx, rdi
    rdx = v6873;

    // 0x14278c3eb: shr rdx, 0x3c
    rdx = t87;

    // 0x14278c3ef: mov rax, rdi
    rax = v6873;

    // 0x14278c3f9: shr rax, cl
    rax = t88;

    // 0x14278c3fc: mov ecx, edx
    rcx = t89;

    // 0x14278c3fe: shr rax, cl
    rax = t90;

    // 0x14278c40b: add r14, rbx
    r14 = t91;

    // 0x14278c418: mov r12, r10
    r12 = v6862;

    // 0x14278c41b: xor r12, r15
    r12 = t92;

    // 0x14278c41e: imul r12, r15
    r12 = t93;

    // 0x14278c422: mov rdx, r12
    rdx = v6930;

    // 0x14278c425: shr rdx, 0x3c
    rdx = t94;

    // 0x14278c429: mov rbx, r12
    rbx = v6930;

    // 0x14278c42f: shr rbx, cl
    rbx = t95;

    // 0x14278c432: mov ecx, edx
    rcx = t96;

    // 0x14278c434: shr rbx, cl
    rbx = t97;

    // 0x14278c437: xor rax, rdi
    rax = t98;

    // 0x14278c43a: imul rax, rsi
    rax = t99;

    // 0x14278c43e: xor rbx, r12
    rbx = t100;

    // 0x14278c441: imul rbx, r15
    rbx = t101;

    // 0x14278c445: xor rbx, rax
    rbx = t102;

    // 0x14278c452: mov r12, r10
    r12 = v6862;

    // 0x14278c455: xor r12, r15
    r12 = t103;

    // 0x14278c458: imul r12, r15
    r12 = t104;

    // 0x14278c45c: mov rdx, r12
    rdx = v7004;

    // 0x14278c45f: shr rdx, 0x3c
    rdx = t105;

    // 0x14278c463: mov rsi, r12
    rsi = v7004;

    // 0x14278c469: shr rsi, cl
    rsi = t106;

    // 0x14278c46c: mov ecx, edx
    rcx = t107;

    // 0x14278c46e: shr rsi, cl
    rsi = t108;

    // 0x14278c47b: xor rdi, rbx
    rdi = t109;

    // 0x14278c47e: xor rsi, r12
    rsi = t110;

    // 0x14278c481: imul rsi, r15
    rsi = t111;

    // 0x14278c485: xor rsi, rax
    rsi = t112;

    // 0x14278c492: mov rcx, r10
    rcx = v6862;

    // 0x14278c495: xor rcx, rbx
    rcx = t113;

    // 0x14278c498: imul rcx, rbx
    rcx = t114;

    // 0x14278c49c: mov rdx, rcx
    rdx = v7076;

    // 0x14278c49f: shr rdx, 0x3c
    rdx = t115;

    // 0x14278c4a3: mov r15, rcx
    r15 = v7076;

    // 0x14278c4a6: mov r10, rcx
    r10 = v7076;

    // 0x14278c4ac: shr r15, cl
    r15 = t116;

    // 0x14278c4af: mov ecx, edx
    rcx = t117;

    // 0x14278c4b1: shr r15, cl
    r15 = t118;

    // 0x14278c4be: xor rcx, rsi
    rcx = t119;

    // 0x14278c4c1: or rcx, rdi
    rcx = t120;

    // 0x14278c4c4: xor r15, r10
    r15 = t121;

    // 0x14278c4c7: imul r15, rbx
    r15 = t122;

    // 0x14278c4cb: xor r15, rax
    r15 = t123;

    // 0x14278c4d8: xor rax, r15
    rax = t124;

    // 0x14278c4df: or rax, rcx
    rax = t125;

    // 0x14278c4e7: setne cl
    rcx = t126;

    // 0x14278c4ea: add r14, r9
    r14 = v6842;

    // 0x14278c4ed: mov rax, qword ptr [rbp - 0x38]
    rax = v2865;

    // 0x14278c4f1: and ecx, eax
    rcx = t127;

    // 0x14278c4f3: mov r10, rcx
    r10 = v7181;

    // 0x14278c4fa: mov r9, qword ptr [rbp - 0x58]
    r9 = v3571;

    // 0x14278c50f: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3088;

    // 0x14278c51d: mov rdx, rcx
    rdx = v7232;

    // 0x14278c524: mov rsi, rcx
    rsi = v7232;

    // 0x14278c527: mov rdi, rcx
    rdi = v7232;

    // 0x14278c551: sub rax, r14
    rax = t128;

    // 0x14278c554: imul rax, r10
    rax = t129;

    // 0x14278c558: sub rsi, r14
    rsi = t130;

    // 0x14278c55b: sub rsi, rax
    rsi = t131;

    // 0x14278c56f: add r14, rsi
    r14 = t132;

    // 0x14278c57c: mov r10, r13
    r10 = v6061;

    // 0x14278c57f: mov r15, r13
    r15 = v6061;

    // 0x14278c582: xor r15, rdi
    r15 = t133;

    // 0x14278c585: imul r15, rdi
    r15 = t134;

    // 0x14278c589: mov rdx, r15
    rdx = v7360;

    // 0x14278c58c: shr rdx, 0x3c
    rdx = t135;

    // 0x14278c590: mov r8, qword ptr [rbp - 0x40]
    r8 = v3876;

    // 0x14278c59d: mov rsi, r15
    rsi = v7360;

    // 0x14278c5a2: shr rsi, cl
    rsi = t136;

    // 0x14278c5a5: mov ecx, edx
    rcx = t137;

    // 0x14278c5a7: shr rsi, cl
    rsi = t138;

    // 0x14278c5aa: xor rsi, r15
    rsi = t139;

    // 0x14278c5b7: xor r13, r12
    r13 = t140;

    // 0x14278c5ba: imul r13, r12
    r13 = t141;

    // 0x14278c5be: mov rdx, r13
    rdx = v7429;

    // 0x14278c5c1: shr rdx, 0x3c
    rdx = t142;

    // 0x14278c5c5: mov r15, r13
    r15 = v7429;

    // 0x14278c5ca: shr r15, cl
    r15 = t143;

    // 0x14278c5cd: mov ecx, edx
    rcx = t144;

    // 0x14278c5cf: shr r15, cl
    r15 = t145;

    // 0x14278c5d2: imul rsi, rdi
    rsi = t146;

    // 0x14278c5d6: xor r15, r13
    r15 = t147;

    // 0x14278c5d9: imul r15, r12
    r15 = t148;

    // 0x14278c5dd: xor r15, rsi
    r15 = t149;

    // 0x14278c5ea: mov r12, r10
    r12 = v7349;

    // 0x14278c5ed: xor r12, rdi
    r12 = t150;

    // 0x14278c5f0: imul r12, rdi
    r12 = t151;

    // 0x14278c5f4: mov rdx, r12
    rdx = v7496;

    // 0x14278c5f7: shr rdx, 0x3c
    rdx = t152;

    // 0x14278c5fb: mov r13, r12
    r13 = v7496;

    // 0x14278c600: shr r13, cl
    r13 = t153;

    // 0x14278c603: mov ecx, edx
    rcx = t154;

    // 0x14278c605: shr r13, cl
    r13 = t155;

    // 0x14278c612: xor rcx, r15
    rcx = t156;

    // 0x14278c615: xor r13, r12
    r13 = t157;

    // 0x14278c618: imul r13, rdi
    r13 = t158;

    // 0x14278c61c: xor r13, rsi
    r13 = t159;

    // 0x14278c629: xor rdx, r13
    rdx = t160;

    // 0x14278c633: mov r10, qword ptr [rbp - 0x48]
    r10 = v3599;

    // 0x14278c63a: lea r11, [rax + r14]
    r11 = v7306;

    // 0x14278c63e: add r11, qword ptr [rbp - 0x60]
    r11 = t161;

    // 0x14278c64c: sub rdi, r11
    rdi = t162;

    // 0x14278c657: imul rdi, rax
    rdi = v7593;

    // 0x14278c65b: or rdx, rcx
    rdx = t163;

    // 0x14278c65e: sete r12b
    r12 = t164;

    // 0x14278c66c: mov rax, qword ptr [rbp - 0x50]
    rax = v3627;

    // 0x14278c670: mov r13, rax
    r13 = v7629;

    // 0x14278c673: xor r13, r9
    r13 = t165;

    // 0x14278c676: imul r13, r9
    r13 = t166;

    // 0x14278c67a: mov r8, r13
    r8 = v7640;

    // 0x14278c67d: shr r8, 0x3c
    r8 = t167;

    // 0x14278c681: mov rdx, r13
    rdx = v7640;

    // 0x14278c686: shr rdx, cl
    rdx = t168;

    // 0x14278c689: mov ecx, r8d
    rcx = t169;

    // 0x14278c68c: shr rdx, cl
    rdx = t170;

    // 0x14278c68f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5160;

    // 0x14278c693: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5283;

    // 0x14278c69a: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5949;

    // 0x14278c6a5: and r12b, r10b
    r12 = t171;

    // 0x14278c6a8: xor rdx, r13
    rdx = t172;

    // 0x14278c6ab: imul rdx, r9
    rdx = t173;

    // 0x14278c6af: xor rdx, rsi
    rdx = t174;

    // 0x14278c6c2: sete r15b
    r15 = t175;

    // 0x14278c6d0: mov rdx, rax
    rdx = v7629;

    // 0x14278c6d3: xor rdx, r10
    rdx = t176;

    // 0x14278c6d6: imul rdx, r10
    rdx = t177;

    // 0x14278c6da: mov r8, rdx
    r8 = v7746;

    // 0x14278c6dd: shr r8, 0x3c
    r8 = t178;

    // 0x14278c6e1: mov r9, rdx
    r9 = v7746;

    // 0x14278c6e6: shr r9, cl
    r9 = t179;

    // 0x14278c6e9: mov ecx, r8d
    rcx = t180;

    // 0x14278c6ec: shr r9, cl
    r9 = t181;

    // 0x14278c6ef: movzx eax, r12b
    rax = t182;

    // 0x14278c6f3: and r15d, eax
    r15 = t183;

    // 0x14278c6f6: xor r9, rdx
    r9 = t184;

    // 0x14278c6f9: imul r9, r10
    r9 = t185;

    // 0x14278c6fd: xor r9, rsi
    r9 = t186;

    // 0x14278c700: sub r9, qword ptr [rbp - 0x60]
    r9 = t187;

    // 0x14278c704: sub r9, qword ptr [rbp - 0xc8]
    r9 = t188;

    // 0x14278c70b: sub r9, r14
    r9 = v7818;

    // 0x14278c70e: sub r9, rdi
    r9 = t189;

    // 0x14278c71b: add rcx, r9
    rcx = t190;

    // 0x14278c71e: mov r14, r11
    r14 = v7583;

    // 0x14278c721: add r14, qword ptr [rbp - 0xd8]
    r14 = t191;

    // 0x14278c728: add r14, rdi
    r14 = t192;

    // 0x14278c72b: imul rcx, r15
    rcx = t193;

    // 0x14278c739: add r14, rax
    r14 = t194;

    // 0x14278c73c: add r14, rcx
    r14 = t195;

    // 0x14278c743: mov r8, qword ptr [rbp - 0x20]
    r8 = v6579;

    // 0x14278c747: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3205;

    // 0x14278c74e: imul r8, rcx
    r8 = t196;

    // 0x14278c752: mov rax, qword ptr [rbp - 0x118]
    rax = v3184;

    // 0x14278c759: add rax, qword ptr [rbp - 0x10]
    rax = t197;

    // 0x14278c75d: sub rax, r8
    rax = t198;

    // 0x14278c760: mov rbx, qword ptr [rbp - 0x90]
    rbx = v6605;

    // 0x14278c767: imul rax, rbx
    rax = v7921;

    // 0x14278c76b: mov r12, qword ptr [rbp - 0x18]
    r12 = v6793;

    // 0x14278c76f: or r12, qword ptr [rbp - 0x28]
    r12 = v7181;

    // 0x14278c773: lea rsi, [r8 + rax]
    rsi = t199;

    // 0x14278c777: mov r10, rax
    r10 = v7931;

    // 0x14278c77a: sub rcx, rsi
    rcx = t200;

    // 0x14278c77d: mov rdx, rcx
    rdx = v7948;

    // 0x14278c780: imul rdx, r12
    rdx = t201;

    // 0x14278c792: mov r13, qword ptr [rbp - 0x40]
    r13 = v3876;

    // 0x14278c799: mov rax, qword ptr [rbp - 0x128]
    rax = v3163;

    // 0x14278c7a0: sub r9, rax
    r9 = t202;

    // 0x14278c7a3: sub r9, r8
    r9 = t203;

    // 0x14278c7a6: sub r9, r10
    r9 = t204;

    // 0x14278c7a9: sub r9, rdx
    r9 = t205;

    // 0x14278c7b6: add rdi, r9
    rdi = t206;

    // 0x14278c7b9: mov r9, qword ptr [rbp - 0x130]
    r9 = v3226;

    // 0x14278c7c0: sub r9, r8
    r9 = t207;

    // 0x14278c7c3: sub r9, r10
    r9 = t208;

    // 0x14278c7c6: mov r8, rax
    r8 = v7984;

    // 0x14278c7c9: add r8, rsi
    r8 = t209;

    // 0x14278c7cc: sub r9, rdx
    r9 = t210;

    // 0x14278c7cf: sub rcx, rdx
    rcx = t211;

    // 0x14278c7d2: add r8, rdx
    r8 = t212;

    // 0x14278c7d5: mov rax, qword ptr [rbp - 0x58]
    rax = v7203;

    // 0x14278c7dd: sub r9, rdi
    r9 = v8056;

    // 0x14278c7e0: sub rcx, rdi
    rcx = v8064;

    // 0x14278c7e3: add r8, rdi
    r8 = v8072;

    // 0x14278c7e6: mov r11, qword ptr [rbp - 0x38]
    r11 = v7601;

    // 0x14278c7ea: imul r9, r11
    r9 = v8086;

    // 0x14278c7ee: sub rcx, r9
    rcx = t213;

    // 0x14278c7f1: add r8, r9
    r8 = t214;

    // 0x14278c7fe: add rdx, r8
    rdx = t215;

    // 0x14278c808: imul rcx, r15
    rcx = t216;

    // 0x14278c80c: add rdx, rcx
    rdx = t217;

    // 0x14278c80f: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2673;

    // 0x14278c81d: mov r14, rcx
    r14 = v8165;

    // 0x14278c82a: mov r9, r13
    r9 = v7975;

    // 0x14278c830: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2805;

    // 0x14278c834: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3614;

    // 0x14278c83b: sub rsi, rcx
    rsi = t218;

    // 0x14278c83e: sub rsi, rdx
    rsi = t219;

    // 0x14278c84b: add rdi, rsi
    rdi = t220;

    // 0x14278c84e: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6402;

    // 0x14278c855: or rsi, rbx
    rsi = t221;

    // 0x14278c858: mov r13, rbx
    r13 = v7929;

    // 0x14278c85b: or rsi, qword ptr [rbp - 0x68]
    rsi = v8234;

    // 0x14278c85f: or rsi, r12
    rsi = t222;

    // 0x14278c862: imul rsi, rdi
    rsi = t223;

    // 0x14278c866: mov r10, rsi
    r10 = v8257;

    // 0x14278c879: sub rsi, r10
    rsi = t224;

    // 0x14278c886: add r8, rsi
    r8 = t225;

    // 0x14278c889: sub rdi, r10
    rdi = t226;

    // 0x14278c88c: add rdx, rcx
    rdx = t227;

    // 0x14278c88f: add rdx, r10
    rdx = t228;

    // 0x14278c896: mov r12, rax
    r12 = v8080;

    // 0x14278c899: sub rdi, r8
    rdi = v8298;

    // 0x14278c89c: add rdx, r8
    rdx = v8314;

    // 0x14278c8a9: add r8, rdx
    r8 = t229;

    // 0x14278c8ac: mov r10, r15
    r10 = v7785;

    // 0x14278c8af: or r10, r11
    r10 = t230;

    // 0x14278c8b2: imul rdi, r10
    rdi = t231;

    // 0x14278c8b6: add r8, rdi
    r8 = t232;

    // 0x14278c8c8: or rbx, qword ptr [rbp - 0x148]
    rbx = v2929;

    // 0x14278c8cf: mov rdi, rbx
    rdi = v8399;

    // 0x14278c8d2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6793;

    // 0x14278c8d6: or rdi, rdx
    rdi = v8408;

    // 0x14278c8d9: mov rax, qword ptr [rbp - 0x50]
    rax = v3627;

    // 0x14278c8dd: mov r9, qword ptr [rbp - 0x10]
    r9 = v6426;

    // 0x14278c8e1: sub rax, r9
    rax = t233;

    // 0x14278c8e8: mov rsi, rax
    rsi = v8421;

    // 0x14278c8eb: mov rax, qword ptr [rbp - 0x120]
    rax = v3746;

    // 0x14278c8f2: mov r8, rax
    r8 = v8435;

    // 0x14278c8f8: sub r8, rdi
    r8 = v8439;

    // 0x14278c8fb: mov rcx, rsi
    rcx = v8433;

    // 0x14278c8fe: sub rcx, rdi
    rcx = v8455;

    // 0x14278c901: add rdi, r9
    rdi = v8419;

    // 0x14278c904: mov r9, qword ptr [rbp - 0x28]
    r9 = v7181;

    // 0x14278c90c: add rdi, r8
    rdi = v8465;

    // 0x14278c913: sub rcx, r8
    rcx = v8457;

    // 0x14278c91a: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3554;

    // 0x14278c921: or rcx, qword ptr [rbp - 0x78]
    rcx = v8517;

    // 0x14278c92c: or rcx, qword ptr [rbp - 0x140]
    rcx = v8526;

    // 0x14278c952: or rbx, r9
    rbx = v8473;

    // 0x14278c955: or rbx, r10
    rbx = t234;

    // 0x14278c958: or rbx, r12
    rbx = v8576;

    // 0x14278c95b: mov r8, rdx
    r8 = v8408;

    // 0x14278c95e: or rbx, rdx
    rbx = v8583;

    // 0x14278c96f: mov r14, qword ptr [rbp - 0x20]
    r14 = v6579;

    // 0x14278c973: imul r11, r14
    r11 = t235;

    // 0x14278c981: add rcx, r11
    rcx = t236;

    // 0x14278c984: mov rsi, r13
    rsi = v8241;

    // 0x14278c987: imul rcx, r13
    rcx = v8613;

    // 0x14278c98f: sub r11, rcx
    r11 = t237;

    // 0x14278c99c: add rcx, r11
    rcx = t238;

    // 0x14278c9a7: mov r13, qword ptr [rbp - 0x70]
    r13 = v3679;

    // 0x14278c9ab: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4155;

    // 0x14278c9b5: or r8, rsi
    r8 = v8621;

    // 0x14278c9b8: imul r8, r13
    r8 = v8675;

    // 0x14278c9bc: mov rdx, rax
    rdx = v8435;

    // 0x14278c9c5: imul rdx, r9
    rdx = t239;

    // 0x14278c9c9: add rdx, r8
    rdx = t240;

    // 0x14278c9dd: imul rcx, r14
    rcx = t241;

    // 0x14278c9e5: sub r13, rdx
    r13 = t242;

    // 0x14278c9e8: lea r9, [rdx + rdi]
    r9 = t243;

    // 0x14278c9ec: neg rdx
    rdx = t244;

    // 0x14278c9ef: mov r12, rdx
    r12 = v8759;

    // 0x14278c9f2: sub rdx, rdi
    rdx = t245;

    // 0x14278c9f5: mov rax, qword ptr [rbp - 0x158]
    rax = v3718;

    // 0x14278c9fc: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6426;

    // 0x14278ca00: sub rax, rcx
    rax = t246;

    // 0x14278ca03: imul r14, rax
    r14 = t247;

    // 0x14278ca0a: sub rdi, r14
    rdi = t248;

    // 0x14278ca0d: imul rdi, rsi
    rdi = v8801;

    // 0x14278ca11: add rdi, r14
    rdi = t249;

    // 0x14278ca14: mov r8, qword ptr [rbp - 0xe0]
    r8 = v8533;

    // 0x14278ca1b: or r8, r10
    r8 = t250;

    // 0x14278ca1e: add rcx, rdi
    rcx = t251;

    // 0x14278ca25: sub rax, rdi
    rax = t252;

    // 0x14278ca28: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7937;

    // 0x14278ca2c: imul rcx, rax
    rcx = t253;

    // 0x14278ca34: add rdi, rcx
    rdi = t254;

    // 0x14278ca37: neg rdi
    rdi = t255;

    // 0x14278ca3a: mov r14, qword ptr [rbp - 0x58]
    r14 = v7203;

    // 0x14278ca49: sub rax, rcx
    rax = t256;

    // 0x14278ca4c: sub rax, rdi
    rax = v8907;

    // 0x14278ca4f: imul rax, r10
    rax = t257;

    // 0x14278ca53: mov rdi, rax
    rdi = v8923;

    // 0x14278ca56: mov rsi, r10
    rsi = v8356;

    // 0x14278ca59: or rsi, r14
    rsi = v8929;

    // 0x14278ca5c: mov r10, r14
    r10 = v8890;

    // 0x14278ca5f: mov rax, qword ptr [rbp - 0x50]
    rax = v8498;

    // 0x14278ca63: imul rax, rsi
    rax = t258;

    // 0x14278ca67: add rax, qword ptr [rbp - 0x40]
    rax = t259;

    // 0x14278ca6b: mov r14, qword ptr [rbp - 0xe8]
    r14 = v2673;

    // 0x14278ca79: mov rax, qword ptr [rbp - 0x160]
    rax = v3666;

    // 0x14278ca80: sub rax, qword ptr [rbp - 0x80]
    rax = t260;

    // 0x14278ca84: sub rax, qword ptr [rbp - 0x170]
    rax = t261;

    // 0x14278ca95: add rsi, rax
    rsi = t262;

    // 0x14278ca98: mov rcx, r8
    rcx = v8823;

    // 0x14278ca9b: imul rcx, rsi
    rcx = t263;

    // 0x14278ca9f: add rcx, qword ptr [rbp - 0x178]
    rcx = t264;

    // 0x14278caa6: mov r8, r14
    r8 = v8954;

    // 0x14278cab0: add rdx, qword ptr [rbp - 0xc0]
    rdx = t265;

    // 0x14278cabb: add r9, r12
    r9 = v8757;

    // 0x14278cabe: sub rdx, r12
    rdx = v9022;

    // 0x14278cac1: sub r13, r12
    r13 = v8749;

    // 0x14278cac4: mov r14, qword ptr [rbp - 0x38]
    r14 = v7601;

    // 0x14278cac8: imul rdx, r14
    rdx = v9042;

    // 0x14278cacc: add r9, rdx
    r9 = t266;

    // 0x14278cacf: sub r13, rdx
    r13 = t267;

    // 0x14278cad2: mov r12, qword ptr [rbp - 0xd0]
    r12 = v7785;

    // 0x14278cad9: imul r13, r12
    r13 = t268;

    // 0x14278cadd: add r13, r9
    r13 = t269;

    // 0x14278cae7: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3705;

    // 0x14278caee: mov rax, qword ptr [rbp - 0x150]
    rax = v3835;

    // 0x14278caf5: sub rcx, rax
    rcx = v9105;

    // 0x14278caf8: imul rbx, rcx
    rbx = t270;

    // 0x14278cafc: add rbx, rax
    rbx = v9117;

    // 0x14278cb06: mov rax, qword ptr [rbp - 0x10]
    rax = v8830;

    // 0x14278cb0a: add rax, qword ptr [rbp - 0x30]
    rax = t271;

    // 0x14278cb0e: add rax, qword ptr [rbp - 0x88]
    rax = v9142;

    // 0x14278cb15: add rdi, rax
    rdi = t272;

    // 0x14278cb29: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3601;

    // 0x14278cb33: sub rdx, r15
    rdx = v9179;

    // 0x14278cb4d: add rdx, r15
    rdx = v9207;

    // 0x14278cb50: mov rax, qword ptr [rbp - 0x28]
    rax = v7181;

    // 0x14278cb54: imul rsi, rax
    rsi = t273;

    // 0x14278cb58: add rdx, rsi
    rdx = t274;

    // 0x14278cb70: mov r9, qword ptr [rbp - 0x68]
    r9 = v8656;

    // 0x14278cb74: sub r11, r9
    r11 = v8638;

    // 0x14278cb81: add rcx, r11
    rcx = t275;

    // 0x14278cb84: imul rcx, rax
    rcx = t276;

    // 0x14278cb88: sub r11, rcx
    r11 = t277;

    // 0x14278cb95: add rdx, r11
    rdx = t278;

    // 0x14278cb9c: sub r11, rdx
    r11 = v9285;

    // 0x14278cba9: add rsi, r11
    rsi = t279;

    // 0x14278cbac: imul rsi, r14
    rsi = v9317;

    // 0x14278cbb0: sub r11, rsi
    r11 = t280;

    // 0x14278cbbd: add rdi, r11
    rdi = t281;

    // 0x14278cbc0: imul rdi, r12
    rdi = t282;

    // 0x14278cbc4: mov rax, qword ptr [rbp - 0x70]
    rax = v8734;

    // 0x14278cbc8: add rax, qword ptr [rbp - 0xf0]
    rax = t283;

    // 0x14278cbcf: add rax, qword ptr [rbp - 0x78]
    rax = t284;

    // 0x14278cbd3: add rax, r9
    rax = v9361;

    // 0x14278cbd6: add rax, rcx
    rax = t285;

    // 0x14278cbd9: add rax, rdx
    rax = v9377;

    // 0x14278cbdc: add rax, rsi
    rax = t286;

    // 0x14278cbdf: add rax, rdi
    rax = t287;

    // 0x14278cbec: add rcx, rax
    rcx = t288;

    // 0x14278cbef: add rcx, qword ptr [rbp - 0x48]
    rcx = t289;

    // 0x14278cbf3: mov r12, r8
    r12 = v9009;

    // 0x14278cbfd: pop rbp
    rbp = v2057;

    // 0x14040939d: mov rsp, r12
    rsp = v9427;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8157;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8367;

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
    rsi = v8946;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9001;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9086;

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
    rdi = v9121;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9158;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404093ad: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t290;
    *(uint8_t*)0x7fff001fee4e = t291;
    *(uint8_t*)0x7fff001fee4d = t292;
    *(uint8_t*)0x7fff001fee4c = t293;
    *(uint8_t*)0x7fff001fee4b = t294;
    *(uint8_t*)0x7fff001fee4a = t295;
    *(uint8_t*)0x7fff001fee49 = t296;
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
    *(uint8_t*)0x7fff001fee77 = t297;
    *(uint8_t*)0x7fff001fee76 = t298;
    *(uint8_t*)0x7fff001fee75 = t299;
    *(uint8_t*)0x7fff001fee74 = t300;
    *(uint8_t*)0x7fff001fee73 = t301;
    *(uint8_t*)0x7fff001fee72 = t302;
    *(uint8_t*)0x7fff001fee71 = t303;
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
    *(uint8_t*)0x7fff001fee97 = t304;
    *(uint8_t*)0x7fff001fee96 = t305;
    *(uint8_t*)0x7fff001fee95 = t306;
    *(uint8_t*)0x7fff001fee94 = t307;
    *(uint8_t*)0x7fff001fee93 = t308;
    *(uint8_t*)0x7fff001fee92 = t309;
    *(uint8_t*)0x7fff001fee91 = t310;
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
    *(uint8_t*)0x7fff001feecf = t311;
    *(uint8_t*)0x7fff001feece = t312;
    *(uint8_t*)0x7fff001feecd = t313;
    *(uint8_t*)0x7fff001feecc = t314;
    *(uint8_t*)0x7fff001feecb = t315;
    *(uint8_t*)0x7fff001feeca = t316;
    *(uint8_t*)0x7fff001feec9 = t317;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t318;
    *(uint8_t*)0x7fff001fee26 = t319;
    *(uint8_t*)0x7fff001fee25 = t320;
    *(uint8_t*)0x7fff001fee24 = t321;
    *(uint8_t*)0x7fff001fee23 = t322;
    *(uint8_t*)0x7fff001fee22 = t323;
    *(uint8_t*)0x7fff001fee21 = t324;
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
    *(uint8_t*)0x7fff001fef2f = t325;
    *(uint8_t*)0x7fff001fef2e = t326;
    *(uint8_t*)0x7fff001fef2d = t327;
    *(uint8_t*)0x7fff001fef2c = t328;
    *(uint8_t*)0x7fff001fef2b = t329;
    *(uint8_t*)0x7fff001fef2a = t330;
    *(uint8_t*)0x7fff001fef29 = t331;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t332;
    *(uint8_t*)0x7fff001fef3e = t333;
    *(uint8_t*)0x7fff001fef3d = t334;
    *(uint8_t*)0x7fff001fef3c = t335;
    *(uint8_t*)0x7fff001fef3b = t336;
    *(uint8_t*)0x7fff001fef3a = t337;
    *(uint8_t*)0x7fff001fef39 = t338;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t339;
    *(uint8_t*)0x7fff001fef46 = t340;
    *(uint8_t*)0x7fff001fef45 = t341;
    *(uint8_t*)0x7fff001fef44 = t342;
    *(uint8_t*)0x7fff001fef43 = t343;
    *(uint8_t*)0x7fff001fef42 = t344;
    *(uint8_t*)0x7fff001fef41 = t345;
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
    *(uint8_t*)0x7fff001fef67 = t346;
    *(uint8_t*)0x7fff001fef66 = t347;
    *(uint8_t*)0x7fff001fef65 = t348;
    *(uint8_t*)0x7fff001fef64 = t349;
    *(uint8_t*)0x7fff001fef63 = t350;
    *(uint8_t*)0x7fff001fef62 = t351;
    *(uint8_t*)0x7fff001fef61 = t352;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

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
    *(uint8_t*)0x7fff001fef97 = t353;
    *(uint8_t*)0x7fff001fef96 = t354;
    *(uint8_t*)0x7fff001fef95 = t355;
    *(uint8_t*)0x7fff001fef94 = t356;
    *(uint8_t*)0x7fff001fef93 = t357;
    *(uint8_t*)0x7fff001fef92 = t358;
    *(uint8_t*)0x7fff001fef91 = t359;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t360;
    *(uint8_t*)0x7fff001fef9e = t361;
    *(uint8_t*)0x7fff001fef9d = t362;
    *(uint8_t*)0x7fff001fef9c = t363;
    *(uint8_t*)0x7fff001fef9b = t364;
    *(uint8_t*)0x7fff001fef9a = t365;
    *(uint8_t*)0x7fff001fef99 = t366;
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
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t367;
    *(uint8_t*)0x7fff001fefb6 = t368;
    *(uint8_t*)0x7fff001fefb5 = t369;
    *(uint8_t*)0x7fff001fefb4 = t370;
    *(uint8_t*)0x7fff001fefb3 = t371;
    *(uint8_t*)0x7fff001fefb2 = t372;
    *(uint8_t*)0x7fff001fefb1 = t373;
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

    // 0x1403b5bf3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140edac53: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140edac61: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140edac76: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14278b6e7: push rbp
    *(uint8_t*)0x7fff001fee37 = t346;
    *(uint8_t*)0x7fff001fee36 = t347;
    *(uint8_t*)0x7fff001fee35 = t348;
    *(uint8_t*)0x7fff001fee34 = t349;
    *(uint8_t*)0x7fff001fee33 = t350;
    *(uint8_t*)0x7fff001fee32 = t351;
    *(uint8_t*)0x7fff001fee31 = t352;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14278b71b: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc3cddf3690973111;

    // 0x14278b721: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2835;

    // 0x14278b731: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc3cddf3690973112;

    // 0x14278b73a: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2865;

    // 0x14278b74a: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe2f72a06b98bc746;

    // 0x14278b750: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2897;

    // 0x14278b769: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe2f72a06b98bc745;

    // 0x14278b772: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v2929;

    // 0x14278b783: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t374;
    *(uint8_t*)0x7fff001fee16 = t375;
    *(uint8_t*)0x7fff001fee15 = t376;
    *(uint8_t*)0x7fff001fee14 = t377;
    *(uint8_t*)0x7fff001fee13 = t378;
    *(uint8_t*)0x7fff001fee12 = t379;
    *(uint8_t*)0x7fff001fee11 = t380;
    *(uint64_t*)0x7fff001fee10 = v2946;

    // 0x14278b823: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t381;
    *(uint8_t*)0x7fff001fedb6 = t382;
    *(uint8_t*)0x7fff001fedb5 = t383;
    *(uint8_t*)0x7fff001fedb4 = t384;
    *(uint8_t*)0x7fff001fedb3 = t385;
    *(uint8_t*)0x7fff001fedb2 = t386;
    *(uint8_t*)0x7fff001fedb1 = t387;
    *(uint64_t*)0x7fff001fedb0 = v2805;

    // 0x14278b82a: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t388;
    *(uint8_t*)0x7fff001fed0e = t389;
    *(uint8_t*)0x7fff001fed0d = t390;
    *(uint8_t*)0x7fff001fed0c = t391;
    *(uint8_t*)0x7fff001fed0b = t392;
    *(uint8_t*)0x7fff001fed0a = t393;
    *(uint8_t*)0x7fff001fed09 = t394;
    *(uint64_t*)0x7fff001fed08 = v3163;

    // 0x14278b83e: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t395;
    *(uint8_t*)0x7fff001fed1e = t396;
    *(uint8_t*)0x7fff001fed1d = t397;
    *(uint8_t*)0x7fff001fed1c = t398;
    *(uint8_t*)0x7fff001fed1b = t399;
    *(uint8_t*)0x7fff001fed1a = t400;
    *(uint8_t*)0x7fff001fed19 = t401;
    *(uint64_t*)0x7fff001fed18 = v3184;

    // 0x14278b84d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t402;
    *(uint8_t*)0x7fff001fed26 = t403;
    *(uint8_t*)0x7fff001fed25 = t404;
    *(uint8_t*)0x7fff001fed24 = t405;
    *(uint8_t*)0x7fff001fed23 = t406;
    *(uint8_t*)0x7fff001fed22 = t407;
    *(uint8_t*)0x7fff001fed21 = t408;
    *(uint64_t*)0x7fff001fed20 = v3205;

    // 0x14278b85c: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t409;
    *(uint8_t*)0x7fff001fed06 = t410;
    *(uint8_t*)0x7fff001fed05 = t411;
    *(uint8_t*)0x7fff001fed04 = t412;
    *(uint8_t*)0x7fff001fed03 = t413;
    *(uint8_t*)0x7fff001fed02 = t414;
    *(uint8_t*)0x7fff001fed01 = t415;
    *(uint64_t*)0x7fff001fed00 = v3226;

    // 0x14278b870: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x3f;
    *(uint8_t*)0x7fff001fecc6 = 0x25;
    *(uint8_t*)0x7fff001fecc5 = 0x39;
    *(uint8_t*)0x7fff001fecc4 = 0x7e;
    *(uint8_t*)0x7fff001fecc3 = 0x3b;
    *(uint8_t*)0x7fff001fecc2 = 0xce;
    *(uint8_t*)0x7fff001fecc1 = 0xf8;
    *(uint64_t*)0x7fff001fecc0 = v3247;

    // 0x14278b887: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t416;
    *(uint8_t*)0x7fff001fecbe = t417;
    *(uint8_t*)0x7fff001fecbd = t418;
    *(uint8_t*)0x7fff001fecbc = t419;
    *(uint8_t*)0x7fff001fecbb = t420;
    *(uint8_t*)0x7fff001fecba = t421;
    *(uint8_t*)0x7fff001fecb9 = t422;
    *(uint64_t*)0x7fff001fecb8 = v3275;

    // 0x14278b8b0: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3329;

    // 0x14278b8c7: mov qword ptr [rbp - 0xd0], rbx
    *(uint64_t*)0x7fff001fed60 = v3088;

    // 0x14278b8e1: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x74;

    // 0x14278b8f7: mov qword ptr [rbp - 0xc8], r15
    *(uint64_t*)0x7fff001fed68 = v3311;

    // 0x14278b910: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3448;

    // 0x14278b95a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xde1a040037a1f24f;

    // 0x14278b960: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v3554;

    // 0x14278b984: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x58f40a0364d0f678;

    // 0x14278b98e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x20;
    *(uint8_t*)0x7fff001fed5e = 0xbd;
    *(uint8_t*)0x7fff001fed5d = 0x3;
    *(uint8_t*)0x7fff001fed5c = 0x7e;
    *(uint8_t*)0x7fff001fed5b = 0xd9;
    *(uint8_t*)0x7fff001fed5a = 0x19;
    *(uint8_t*)0x7fff001fed59 = 0xf3;
    *(uint64_t*)0x7fff001fed58 = v3601;

    // 0x14278b99a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t423;
    *(uint8_t*)0x7fff001fed2e = t424;
    *(uint8_t*)0x7fff001fed2d = t425;
    *(uint8_t*)0x7fff001fed2c = t426;
    *(uint8_t*)0x7fff001fed2b = t427;
    *(uint8_t*)0x7fff001fed2a = t428;
    *(uint8_t*)0x7fff001fed29 = t429;
    *(uint64_t*)0x7fff001fed28 = v3614;

    // 0x14278b9a9: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t430;
    *(uint8_t*)0x7fff001fede6 = t431;
    *(uint8_t*)0x7fff001fede5 = t432;
    *(uint8_t*)0x7fff001fede4 = t433;
    *(uint8_t*)0x7fff001fede3 = t434;
    *(uint8_t*)0x7fff001fede2 = t435;
    *(uint8_t*)0x7fff001fede1 = t436;
    *(uint64_t*)0x7fff001fede0 = v3627;

    // 0x14278b9b5: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3640;

    // 0x14278b9c1: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v3653;

    // 0x14278b9d0: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t437;
    *(uint8_t*)0x7fff001fecd6 = t438;
    *(uint8_t*)0x7fff001fecd5 = t439;
    *(uint8_t*)0x7fff001fecd4 = t440;
    *(uint8_t*)0x7fff001fecd3 = t441;
    *(uint8_t*)0x7fff001fecd2 = t442;
    *(uint8_t*)0x7fff001fecd1 = t443;
    *(uint64_t*)0x7fff001fecd0 = v3666;

    // 0x14278b9df: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3679;

    // 0x14278b9eb: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t444;
    *(uint8_t*)0x7fff001fedd6 = t445;
    *(uint8_t*)0x7fff001fedd5 = t446;
    *(uint8_t*)0x7fff001fedd4 = t447;
    *(uint8_t*)0x7fff001fedd3 = t448;
    *(uint8_t*)0x7fff001fedd2 = t449;
    *(uint8_t*)0x7fff001fedd1 = t450;
    *(uint64_t*)0x7fff001fedd0 = v3692;

    // 0x14278b9f7: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t451;
    *(uint8_t*)0x7fff001fecce = t452;
    *(uint8_t*)0x7fff001feccd = t453;
    *(uint8_t*)0x7fff001feccc = t454;
    *(uint8_t*)0x7fff001feccb = t455;
    *(uint8_t*)0x7fff001fecca = t456;
    *(uint8_t*)0x7fff001fecc9 = t457;
    *(uint64_t*)0x7fff001fecc8 = v3705;

    // 0x14278ba06: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t458;
    *(uint8_t*)0x7fff001fecde = t459;
    *(uint8_t*)0x7fff001fecdd = t460;
    *(uint8_t*)0x7fff001fecdc = t461;
    *(uint8_t*)0x7fff001fecdb = t462;
    *(uint8_t*)0x7fff001fecda = t463;
    *(uint8_t*)0x7fff001fecd9 = t464;
    *(uint64_t*)0x7fff001fecd8 = v3718;

    // 0x14278ba38: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x9a;
    *(uint8_t*)0x7fff001fed16 = 0x7f;
    *(uint8_t*)0x7fff001fed15 = 0x18;
    *(uint8_t*)0x7fff001fed14 = 0xdc;
    *(uint8_t*)0x7fff001fed13 = 0x10;
    *(uint8_t*)0x7fff001fed12 = 0xb3;
    *(uint8_t*)0x7fff001fed11 = 0xac;
    *(uint64_t*)0x7fff001fed10 = v3746;

    // 0x14278ba49: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3769;

    // 0x14278ba5b: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3599;

    // 0x14278ba63: mov qword ptr [rcx + rdx], r8
    *(uint64_t*)0x7fff001fed38 = v3754;

    // 0x14278ba81: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3835;

    // 0x14278ba9f: cmp rsi, rdx
    *(bytes<0>*)<sym> = v3867;

    // 0x14278bab6: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3878;

    // 0x14278bac3: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3910;

    // 0x14278baee: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t465;
    *(uint8_t*)0x7fff001feda6 = t466;
    *(uint8_t*)0x7fff001feda5 = t467;
    *(uint8_t*)0x7fff001feda4 = t468;
    *(uint8_t*)0x7fff001feda3 = t469;
    *(uint8_t*)0x7fff001feda2 = t470;
    *(uint8_t*)0x7fff001feda1 = t471;
    *(uint64_t*)0x7fff001feda0 = v3990;

    // 0x14278bb13: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v3571;

    // 0x14278bb3c: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4096;

    // 0x14278bb59: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v4155;

    // 0x14278bb7e: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x78;

    // 0x14278bbaa: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3876;

    // 0x14278bbb8: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3;
    *(uint64_t*)0x7fff001fed30 = v4267;

    // 0x14278bc11: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4381;

    // 0x14278bc5e: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v4241;

    // 0x14278bc9d: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v4469;

    // 0x14278bcb7: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v4579;

    // 0x14278bcbe: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x14278bd2a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc8ab9b06b8515b0c;

    // 0x14278bd3d: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4730;

    // 0x14278bddc: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t472;
    *(uint8_t*)0x7fff001fee16 = t473;
    *(uint8_t*)0x7fff001fee15 = t474;
    *(uint8_t*)0x7fff001fee14 = t475;
    *(uint8_t*)0x7fff001fee13 = t476;
    *(uint8_t*)0x7fff001fee12 = t477;
    *(uint8_t*)0x7fff001fee11 = t478;
    *(uint64_t*)0x7fff001fee10 = v4942;

    // 0x14278be8e: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5160;

    // 0x14278befd: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3;
    *(uint64_t*)0x7fff001fed80 = v5283;

    // 0x14278bf1d: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5315;

    // 0x14278bf77: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14278bfb2: cmp qword ptr [rbp - 0x18], rdi
    *(bytes<0>*)<sym> = v5315;

    // 0x14278bfba: cmp r8, rdi
    *(bytes<0>*)<sym> = v5368;

    // 0x14278bfe0: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x3c8ba93;

    // 0x14278c015: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14278c026: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14278c032: cmp esi, eax
    *(bytes<0>*)<sym> = 0xfb9eb1;

    // 0x14278c055: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0xb4;
    *(uint8_t*)0x7fff001fed76 = 0x73;
    *(uint8_t*)0x7fff001fed75 = 0xee;
    *(uint8_t*)0x7fff001fed74 = 0x7a;
    *(uint8_t*)0x7fff001fed73 = 0xc7;
    *(uint8_t*)0x7fff001fed72 = 0xc8;
    *(uint8_t*)0x7fff001fed71 = 0xba;
    *(uint64_t*)0x7fff001fed70 = v5819;

    // 0x14278c0d2: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0xb4;
    *(uint8_t*)0x7fff001fed96 = 0x73;
    *(uint8_t*)0x7fff001fed95 = 0xee;
    *(uint8_t*)0x7fff001fed94 = 0x7a;
    *(uint8_t*)0x7fff001fed93 = 0xc7;
    *(uint8_t*)0x7fff001fed92 = 0xc8;
    *(uint8_t*)0x7fff001fed91 = 0xba;
    *(uint64_t*)0x7fff001fed90 = v5949;

    // 0x14278c0ea: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0xda;
    *(uint8_t*)0x7fff001fed7e = 0xf2;
    *(uint8_t*)0x7fff001fed7d = 0xb0;
    *(uint8_t*)0x7fff001fed7c = 0x31;
    *(uint8_t*)0x7fff001fed7b = 0x1f;
    *(uint8_t*)0x7fff001fed7a = 0x25;
    *(uint8_t*)0x7fff001fed79 = 0x97;
    *(uint64_t*)0x7fff001fed78 = v5979;

    // 0x14278c119: mov ecx, esi
    *(bytes<0>*)<sym> = t479;

    // 0x14278c14c: mov ecx, esi
    *(bytes<0>*)<sym> = t480;

    // 0x14278c18c: mov ecx, esi
    *(bytes<0>*)<sym> = t481;

    // 0x14278c1e1: mov ecx, esi
    *(bytes<0>*)<sym> = t482;

    // 0x14278c1f8: mov qword ptr [rsi + r10], rcx
    *(uint8_t*)0x7fff001fed3f = 0x9a;
    *(uint8_t*)0x7fff001fed3e = 0x7f;
    *(uint8_t*)0x7fff001fed3d = 0x18;
    *(uint8_t*)0x7fff001fed3c = 0xdc;
    *(uint8_t*)0x7fff001fed3b = 0x10;
    *(uint8_t*)0x7fff001fed3a = 0xb3;
    *(uint8_t*)0x7fff001fed39 = 0xac;
    *(uint64_t*)0x7fff001fed38 = v6274;

    // 0x14278c212: cmp r9, rcx
    *(bytes<0>*)<sym> = t483;

    // 0x14278c265: and r14d, ebx
    *(bytes<0>*)<sym> = t484;

    // 0x14278c26b: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t485;
    *(uint8_t*)0x7fff001fed9e = t486;
    *(uint8_t*)0x7fff001fed9d = t487;
    *(uint8_t*)0x7fff001fed9c = t488;
    *(uint8_t*)0x7fff001fed9b = t489;
    *(uint8_t*)0x7fff001fed9a = t490;
    *(uint8_t*)0x7fff001fed99 = t491;
    *(uint64_t*)0x7fff001fed98 = v6402;

    // 0x14278c301: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t492;
    *(uint8_t*)0x7fff001fee16 = t493;
    *(uint8_t*)0x7fff001fee15 = t494;
    *(uint8_t*)0x7fff001fee14 = t495;
    *(uint8_t*)0x7fff001fee13 = t489;
    *(uint8_t*)0x7fff001fee12 = t490;
    *(uint8_t*)0x7fff001fee11 = t491;
    *(uint64_t*)0x7fff001fee10 = v6579;

    // 0x14278c313: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6605;

    // 0x14278c33e: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v6426;

    // 0x14278c376: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4e412d6bbdd93fc8;

    // 0x14278c3b2: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6793;

    // 0x14278c3c0: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x34;
    *(uint8_t*)0x7fff001fed8e = 0x30;
    *(uint8_t*)0x7fff001fed8d = 0xd0;
    *(uint8_t*)0x7fff001fed8c = 0xc3;
    *(uint8_t*)0x7fff001fed8b = 0x5d;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xd7;
    *(uint64_t*)0x7fff001fed88 = v6824;

    // 0x14278c3fc: mov ecx, edx
    *(bytes<0>*)<sym> = t496;

    // 0x14278c432: mov ecx, edx
    *(bytes<0>*)<sym> = t497;

    // 0x14278c46c: mov ecx, edx
    *(bytes<0>*)<sym> = t498;

    // 0x14278c4af: mov ecx, edx
    *(bytes<0>*)<sym> = t499;

    // 0x14278c4f1: and ecx, eax
    *(bytes<0>*)<sym> = t500;

    // 0x14278c4f6: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t501;
    *(uint8_t*)0x7fff001fee0e = t502;
    *(uint8_t*)0x7fff001fee0d = t503;
    *(uint8_t*)0x7fff001fee0c = t504;
    *(uint8_t*)0x7fff001fee0b = t505;
    *(uint8_t*)0x7fff001fee0a = t506;
    *(uint8_t*)0x7fff001fee09 = t507;
    *(uint64_t*)0x7fff001fee08 = v7181;

    // 0x14278c501: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7203;

    // 0x14278c54d: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t508;
    *(uint8_t*)0x7fff001fedd6 = t509;
    *(uint8_t*)0x7fff001fedd5 = t510;
    *(uint8_t*)0x7fff001fedd4 = t511;
    *(uint8_t*)0x7fff001fedd3 = t512;
    *(uint8_t*)0x7fff001fedd2 = t513;
    *(uint8_t*)0x7fff001fedd1 = t514;
    *(uint64_t*)0x7fff001fedd0 = v7170;

    // 0x14278c55e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t515;
    *(uint8_t*)0x7fff001fed6e = t516;
    *(uint8_t*)0x7fff001fed6d = t517;
    *(uint8_t*)0x7fff001fed6c = t518;
    *(uint8_t*)0x7fff001fed6b = t519;
    *(uint8_t*)0x7fff001fed6a = t520;
    *(uint8_t*)0x7fff001fed69 = t521;
    *(uint64_t*)0x7fff001fed68 = v7306;

    // 0x14278c5a5: mov ecx, edx
    *(bytes<0>*)<sym> = t522;

    // 0x14278c5cd: mov ecx, edx
    *(bytes<0>*)<sym> = t523;

    // 0x14278c603: mov ecx, edx
    *(bytes<0>*)<sym> = t524;

    // 0x14278c653: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7601;

    // 0x14278c689: mov ecx, r8d
    *(bytes<0>*)<sym> = t525;

    // 0x14278c6a1: mov qword ptr [r8 + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v7678;

    // 0x14278c6bf: cmp rdx, rcx
    *(bytes<0>*)<sym> = t526;

    // 0x14278c6e9: mov ecx, r8d
    *(bytes<0>*)<sym> = t527;

    // 0x14278c6ef: movzx eax, r12b
    *(bytes<0>*)<sym> = t528;
    *(bytes<0>*)<sym> = t529;

    // 0x14278c6f3: and r15d, eax
    *(bytes<0>*)<sym> = t530;

    // 0x14278c73f: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t531;
    *(uint8_t*)0x7fff001fedee = t532;
    *(uint8_t*)0x7fff001feded = t533;
    *(uint8_t*)0x7fff001fedec = t534;
    *(uint8_t*)0x7fff001fedeb = t535;
    *(uint8_t*)0x7fff001fedea = t536;
    *(uint8_t*)0x7fff001fede9 = t537;
    *(uint64_t*)0x7fff001fede8 = v7884;

    // 0x14278c784: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t538;
    *(uint8_t*)0x7fff001fee06 = t539;
    *(uint8_t*)0x7fff001fee05 = t540;
    *(uint8_t*)0x7fff001fee04 = t541;
    *(uint8_t*)0x7fff001fee03 = t505;
    *(uint8_t*)0x7fff001fee02 = t506;
    *(uint8_t*)0x7fff001fee01 = t507;
    *(uint64_t*)0x7fff001fee00 = v7937;

    // 0x14278c801: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t542;
    *(uint8_t*)0x7fff001fed66 = t543;
    *(uint8_t*)0x7fff001fed65 = t544;
    *(uint8_t*)0x7fff001fed64 = t545;
    *(uint8_t*)0x7fff001fed63 = t546;
    *(uint8_t*)0x7fff001fed62 = t547;
    *(uint8_t*)0x7fff001fed61 = t548;
    *(uint64_t*)0x7fff001fed60 = v7785;

    // 0x14278c816: mov qword ptr [rcx], r14
    *(uint8_t*)0x7fff001fee47 = t531;
    *(uint8_t*)0x7fff001fee46 = t532;
    *(uint8_t*)0x7fff001fee45 = t533;
    *(uint8_t*)0x7fff001fee44 = t534;
    *(uint8_t*)0x7fff001fee43 = t535;
    *(uint8_t*)0x7fff001fee42 = t536;
    *(uint8_t*)0x7fff001fee41 = t537;
    *(uint64_t*)0x7fff001fee40 = v7884;

    // 0x14278c819: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t549;
    *(uint8_t*)0x7fff001fee4e = t550;
    *(uint8_t*)0x7fff001fee4d = t551;
    *(uint8_t*)0x7fff001fee4c = t552;
    *(uint8_t*)0x7fff001fee4b = t553;
    *(uint8_t*)0x7fff001fee4a = t554;
    *(uint8_t*)0x7fff001fee49 = t555;
    *(uint64_t*)0x7fff001fee48 = v8157;

    // 0x14278c8b9: mov qword ptr [r14 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t556;
    *(uint8_t*)0x7fff001fee76 = t557;
    *(uint8_t*)0x7fff001fee75 = t558;
    *(uint8_t*)0x7fff001fee74 = t559;
    *(uint8_t*)0x7fff001fee73 = t560;
    *(uint8_t*)0x7fff001fee72 = t561;
    *(uint8_t*)0x7fff001fee71 = t562;
    *(uint64_t*)0x7fff001fee70 = v8367;

    // 0x14278c90f: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x9a;
    *(uint8_t*)0x7fff001fedf6 = 0x7f;
    *(uint8_t*)0x7fff001fedf5 = 0x18;
    *(uint8_t*)0x7fff001fedf4 = 0xdc;
    *(uint8_t*)0x7fff001fedf3 = 0x10;
    *(uint8_t*)0x7fff001fedf2 = 0xb3;
    *(uint8_t*)0x7fff001fedf1 = 0xac;
    *(uint64_t*)0x7fff001fedf0 = v8479;

    // 0x14278c916: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t563;
    *(uint8_t*)0x7fff001fede6 = t564;
    *(uint8_t*)0x7fff001fede5 = t565;
    *(uint8_t*)0x7fff001fede4 = t566;
    *(uint8_t*)0x7fff001fede3 = t567;
    *(uint8_t*)0x7fff001fede2 = t568;
    *(uint8_t*)0x7fff001fede1 = t569;
    *(uint64_t*)0x7fff001fede0 = v8498;

    // 0x14278c933: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8533;

    // 0x14278c98b: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t570;
    *(uint8_t*)0x7fff001fedbe = t571;
    *(uint8_t*)0x7fff001fedbd = t572;
    *(uint8_t*)0x7fff001fedbc = t573;
    *(uint8_t*)0x7fff001fedbb = t574;
    *(uint8_t*)0x7fff001fedba = t575;
    *(uint8_t*)0x7fff001fedb9 = t576;
    *(uint64_t*)0x7fff001fedb8 = v8623;

    // 0x14278c9a3: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8656;

    // 0x14278c9e1: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t577;
    *(uint8_t*)0x7fff001fedc6 = t578;
    *(uint8_t*)0x7fff001fedc5 = t579;
    *(uint8_t*)0x7fff001fedc4 = t580;
    *(uint8_t*)0x7fff001fedc3 = t581;
    *(uint8_t*)0x7fff001fedc2 = t582;
    *(uint8_t*)0x7fff001fedc1 = t583;
    *(uint64_t*)0x7fff001fedc0 = v8734;

    // 0x14278ca21: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t584;
    *(uint8_t*)0x7fff001fee26 = t585;
    *(uint8_t*)0x7fff001fee25 = t586;
    *(uint8_t*)0x7fff001fee24 = t587;
    *(uint8_t*)0x7fff001fee23 = t588;
    *(uint8_t*)0x7fff001fee22 = t589;
    *(uint8_t*)0x7fff001fee21 = t590;
    *(uint64_t*)0x7fff001fee20 = v8830;

    // 0x14278ca30: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t591;
    *(uint8_t*)0x7fff001fee06 = t592;
    *(uint8_t*)0x7fff001fee05 = t593;
    *(uint8_t*)0x7fff001fee04 = t594;
    *(uint8_t*)0x7fff001fee03 = t595;
    *(uint8_t*)0x7fff001fee02 = t596;
    *(uint8_t*)0x7fff001fee01 = t597;
    *(uint64_t*)0x7fff001fee00 = v8859;

    // 0x14278ca42: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8892;

    // 0x14278ca72: mov qword ptr [r14 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t598;
    *(uint8_t*)0x7fff001feece = t599;
    *(uint8_t*)0x7fff001feecd = t600;
    *(uint8_t*)0x7fff001feecc = t601;
    *(uint8_t*)0x7fff001feecb = t602;
    *(uint8_t*)0x7fff001feeca = t603;
    *(uint8_t*)0x7fff001feec9 = t604;
    *(uint64_t*)0x7fff001feec8 = v8946;

    // 0x14278caa9: mov qword ptr [r14 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t605;
    *(uint8_t*)0x7fff001fef2e = t606;
    *(uint8_t*)0x7fff001fef2d = t607;
    *(uint8_t*)0x7fff001fef2c = t608;
    *(uint8_t*)0x7fff001fef2b = t609;
    *(uint8_t*)0x7fff001fef2a = t610;
    *(uint8_t*)0x7fff001fef29 = t611;
    *(uint64_t*)0x7fff001fef28 = v9001;

    // 0x14278cae0: mov qword ptr [r8 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t612;
    *(uint8_t*)0x7fff001fef36 = t613;
    *(uint8_t*)0x7fff001fef35 = t614;
    *(uint8_t*)0x7fff001fef34 = t615;
    *(uint8_t*)0x7fff001fef33 = t616;
    *(uint8_t*)0x7fff001fef32 = t617;
    *(uint8_t*)0x7fff001fef31 = t618;
    *(uint64_t*)0x7fff001fef30 = v9086;

    // 0x14278caff: mov qword ptr [r8 + 0x158], rbx
    *(uint8_t*)0x7fff001fef9f = t619;
    *(uint8_t*)0x7fff001fef9e = t620;
    *(uint8_t*)0x7fff001fef9d = t621;
    *(uint8_t*)0x7fff001fef9c = t622;
    *(uint8_t*)0x7fff001fef9b = t623;
    *(uint8_t*)0x7fff001fef9a = t624;
    *(uint8_t*)0x7fff001fef99 = t625;
    *(uint64_t*)0x7fff001fef98 = v9121;

    // 0x14278cb18: mov qword ptr [r8 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t626;
    *(uint8_t*)0x7fff001fefb6 = t627;
    *(uint8_t*)0x7fff001fefb5 = t628;
    *(uint8_t*)0x7fff001fefb4 = t629;
    *(uint8_t*)0x7fff001fefb3 = t630;
    *(uint8_t*)0x7fff001fefb2 = t631;
    *(uint8_t*)0x7fff001fefb1 = t632;
    *(uint64_t*)0x7fff001fefb0 = v9158;

    // 0x14278cb5b: mov qword ptr [r8 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t633;
    *(uint8_t*)0x7fff001fefde = t634;
    *(uint8_t*)0x7fff001fefdd = t635;
    *(uint8_t*)0x7fff001fefdc = t636;
    *(uint8_t*)0x7fff001fefdb = t637;
    *(uint8_t*)0x7fff001fefda = t638;
    *(uint8_t*)0x7fff001fefd9 = t639;
    *(uint64_t*)0x7fff001fefd8 = v9223;

    // 0x14278cb69: mov qword ptr [r8 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xc3;
    *(uint8_t*)0x7fff001fefe6 = 0x8;
    *(uint8_t*)0x7fff001fefe5 = 0x5a;
    *(uint8_t*)0x7fff001fefe4 = 0xb0;
    *(uint8_t*)0x7fff001fefe3 = 0xd7;
    *(uint8_t*)0x7fff001fefe2 = 0x53;
    *(uint8_t*)0x7fff001fefe1 = 0x47;
    *(uint64_t*)0x7fff001fefe0 = v9242;

    // 0x1404093a0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x93;
    *(uint64_t*)0x7fff001fee38 = 0x1404093a5;

    // 0x1404093ad: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x93;
    *(uint64_t*)0x7fff001feff8 = 0x1404093b1;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t640;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t640;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t641;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t641;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t642;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t642;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t643;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t643;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t644;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t644;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t645;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t645;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t646;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t646;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t647;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t647;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t648;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t648;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t649;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t649;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t650;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t650;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t651;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t651;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t652;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t652;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t653;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t653;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t654;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t654;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t655;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t655;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t656;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t656;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t657;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t657;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t658;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t658;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t659;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t659;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t660;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t660;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t661;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t661;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t662;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t662;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t663;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t663;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t664;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t664;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t665;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t665;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t666;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t666;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t667;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t667;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t668;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t668;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t669;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t669;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t670;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t670;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t671;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t671;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t672;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t672;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t673;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t673;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t674;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t674;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t675;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t675;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t676;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t676;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t677;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t677;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t678;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t678;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t679;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t679;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t680;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t680;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t681;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t681;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t682;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t682;
```
