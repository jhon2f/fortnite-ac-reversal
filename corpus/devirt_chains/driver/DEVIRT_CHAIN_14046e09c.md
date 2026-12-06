# Devirtualized pseudocode — chain driver_14046e09c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046e09c` |
| seed | `0xdd0f08e20d07be2e` |
| insns_emulated | `4000` |
| expected_insns | `1620` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8ccaf` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1517 |
| raw mem_writes | 6140 |
| stmts after lifting | 3101 |
| constant-only writes before fold | 1885 |
| constant-only writes after fold  | 1885 |
| byte-stores coalesced | 149 |
| stmts killed by DCE | 1156 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.13 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8ccb1
```

## CSE common sub-expressions

```
    t1 = (v2973 + v2403)
    t2 = (v3936 * v3169)
    t3 = zext<?>(v3942)
    t4 = zext<?>(v3945)
    t5 = zext<?>(v3953)
    t6 = zext<?>(v3956)
    t7 = (v3982 >> 0x17)
    t8 = zext<?>(v3991)
    t9 = zext<?>(v3994)
   t10 = concat(0x0, (((~(v4018) & ~(v4022)) == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v4026)
   t12 = (v4029 << 0x17)
   t13 = (v3957 | v4050)
   t14 = zext<?>(v4064)
   t15 = (v4081 >> 0x2e)
   t16 = zext<?>(v4090)
   t17 = concat(0x0, (((~(v4108) & ~(v4112)) == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, ((v4128 == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v4132)
   t20 = zext<?>(v4140)
   t21 = zext<?>(v4148)
   t22 = (v4149 << 0x2e)
   t23 = (v4057 & v4164)
   t24 = (v4166 | v4157)
   t25 = (v4204 - v4173)
   t26 = (v4252 - v4173)
   t27 = (v4173 + v4218)
   t28 = (v4259 - v4218)
   t29 = (v4206 - v4218)
   t30 = (v4267 + v4293)
   t31 = (v4283 - v4293)
   t32 = zext<?>(v4451)
   t33 = zext<?>(v4454)
   t34 = concat(0x0, (((~(v4493) & ~(v4497)) == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v4501)
   t36 = zext<?>(v4510)
   t37 = zext<?>(v4519)
   t38 = (v4511 << 0x17)
   t39 = (v4455 | v4527)
   t40 = zext<?>(v4550)
   t41 = concat(0x0, (((~(v4568) & ~(v4572)) == 1) ? 0x1 : 0x0))
   t42 = concat(0x0, ((v4588 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v4592)
   t44 = zext<?>(v4600)
   t45 = zext<?>(v4608)
   t46 = (v4609 << 0x2e)
   t47 = (v4534 & v4624)
   t48 = (v4626 | v4617)
   t49 = (v5086 - v4633)
   t50 = (v6863 * v3169)
   t51 = (v6871 ^ v6869)
   t52 = (v6873 * v6869)
   t53 = (v6884 >> 0x3c)
   t54 = (v6893 >> 0x20)
   t55 = (v6895 >> (zext<64>(extract<7:0>(v6886)) & 0x3f))
   t56 = (v6902 ^ v6880)
   t57 = (v6932 * v6869)
   t58 = (v6945 ^ v6943)
   t59 = (v6949 * v6943)
   t60 = (v6960 >> 0x3c)
   t61 = (v6969 >> 0x20)
   t62 = (v6971 >> (zext<64>(extract<7:0>(v6962)) & 0x3f))
   t63 = (v6987 ^ v6985)
   t64 = (v6989 * v6985)
   t65 = (v7000 >> 0x3c)
   t66 = (v7009 >> 0x20)
   t67 = (v7011 >> (zext<64>(extract<7:0>(v7002)) & 0x3f))
   t68 = (v6978 ^ v6956)
   t69 = (v7025 * v6943)
   t70 = (v7018 ^ v6996)
   t71 = (v7036 * v6985)
   t72 = (v7032 ^ v6939)
   t73 = (v7065 + v7047)
   t74 = (v7043 ^ v6939)
   t75 = (v7082 ^ v7075)
   t76 = concat(0x0, ((v7096 == 0) ? 0x1 : 0x0))
   t77 = (v7113 ^ v7111)
   t78 = (v7128 * v7111)
   t79 = (v7139 >> 0x3c)
   t80 = (v7148 >> 0x20)
   t81 = (v7150 >> (zext<64>(extract<7:0>(v7141)) & 0x3f))
   t82 = (v7157 ^ v7135)
   t83 = (v7164 * v7111)
   t84 = (v7171 ^ v6939)
   t85 = (v7182 ^ v7175)
   t86 = concat(0x0, ((v7196 == 0) ? 0x1 : 0x0))
   t87 = (v7115 ^ v7211)
   t88 = (v7213 * v7211)
   t89 = (v7224 >> 0x3c)
   t90 = (v7233 >> 0x20)
   t91 = (v7235 >> (zext<64>(extract<7:0>(v7226)) & 0x3f))
   t92 = (v7191 | v7091)
   t93 = (v7242 ^ v7220)
   t94 = (v7256 * v7211)
   t95 = (v7263 ^ v6939)
   t96 = (v7274 ^ v7267)
   t97 = concat(0x0, ((v7288 == 0) ? 0x1 : 0x0))
   t98 = (v7283 | v7249)
   t99 = concat(0x0, ((v7315 == 1) ? 0x1 : 0x0))
  t100 = (v7648 ^ v7644)
  t101 = (v7650 * v7644)
  t102 = (v7661 >> 0x3c)
  t103 = (v7670 >> 0x20)
  t104 = (v7672 >> (zext<64>(extract<7:0>(v7663)) & 0x3f))
  t105 = zext<?>(v7686)
  t106 = (v7679 ^ v7657)
  t107 = (v7705 * v7644)
  t108 = (v7718 ^ v7716)
  t109 = (v7720 * v7716)
  t110 = (v7731 >> 0x3c)
  t111 = (v7740 >> 0x20)
  t112 = (v7742 >> (zext<64>(extract<7:0>(v7733)) & 0x3f))
  t113 = (v7749 ^ v7727)
  t114 = (v7756 * v7716)
  t115 = (v7712 ^ v7763)
  t116 = (v7774 ^ v7767)
  t117 = (v7785 ^ v7783)
  t118 = (v7787 * v7783)
  t119 = (v7798 >> 0x3c)
  t120 = (v7807 >> 0x20)
  t121 = (v7809 >> (zext<64>(extract<7:0>(v7800)) & 0x3f))
  t122 = (v7816 ^ v7794)
  t123 = (v7823 * v7783)
  t124 = (v7830 ^ v7763)
  t125 = (v7843 ^ v7841)
  t126 = (v7847 * v7841)
  t127 = (v7858 >> 0x3c)
  t128 = (v7867 >> 0x20)
  t129 = (v7869 >> (zext<64>(extract<7:0>(v7860)) & 0x3f))
  t130 = (v7883 ^ v7834)
  t131 = (v7885 | v7776)
  t132 = (v7876 ^ v7854)
  t133 = (v7899 * v7841)
  t134 = (v7906 ^ v7763)
  t135 = (v7917 ^ v7910)
  t136 = (v7067 * v7687)
  t137 = (v7954 - v7926)
  t138 = (v7919 | v7892)
  t139 = concat(0x0, ((v7980 == 1) ? 0x1 : 0x0))
  t140 = (v7988 ^ v7986)
  t141 = (v7990 * v7986)
  t142 = (v8001 >> 0x3c)
  t143 = (v8010 >> 0x20)
  t144 = (v8012 >> (zext<64>(extract<7:0>(v8003)) & 0x3f))
  t145 = zext<?>(v8026)
  t146 = (v8019 ^ v7997)
  t147 = (v8045 * v7986)
  t148 = (v8052 ^ v7763)
  t149 = (v7964 + v7926)
  t150 = (v8082 - v8074)
  t151 = (v8092 + v8084)
  t152 = (v8094 * v8027)
  t153 = (v8102 + v8074)
  t154 = (v8314 - v8106)
  t155 = (v8526 - v8106)
  t156 = (v8533 - v8337)
  t157 = (v8549 + v8541)
  t158 = (v8665 + v8106)
  t159 = (v8686 - v8667)
  t160 = (v8667 + v3000)
  t161 = (v8696 + v8717)
  t162 = (v9019 - v8106)
  t163 = (v9021 - v8337)
  t164 = (v9037 - v8717)
  t165 = (v9053 + v9045)
  t166 = (v9076 ^ v9072)
  t167 = (v9078 * v9072)
  t168 = (v9089 >> 0x3c)
  t169 = (v9098 >> 0x20)
  t170 = (v9100 >> (zext<64>(extract<7:0>(v9091)) & 0x3f))
  t171 = (v9107 ^ v9085)
  t172 = (v9137 * v9072)
  t173 = (v9150 ^ v9148)
  t174 = (v9152 * v9148)
  t175 = (v9163 >> 0x3c)
  t176 = (v9172 >> 0x20)
  t177 = (v9174 >> (zext<64>(extract<7:0>(v9165)) & 0x3f))
  t178 = (v9181 ^ v9159)
  t179 = (v9188 * v9148)
  t180 = (v9195 ^ v9144)
  t181 = (v9206 ^ v9199)
  t182 = (v9208 + v9215)
  t183 = (v9225 * v9217)
  t184 = (v9227 - v9231)
  t185 = (v9241 + v9233)
  t186 = (v9243 * v7687)
  t187 = (v9255 | v7936)
  t188 = (v9231 + v9251)
  t189 = (v9360 - v9275)
  t190 = (v9362 * v9257)
  t191 = (v9353 - v9275)
  t192 = (v9374 - v9370)
  t193 = (v9390 - v9275)
  t194 = (v9392 - v9370)
  t195 = (v9251 + v9370)
  t196 = (v9370 + v9275)
  t197 = (v9400 - v9444)
  t198 = (v9408 + v9444)
  t199 = (v9416 + v9444)
  t200 = (v9456 + v9474)
  t201 = (v9464 + v9474)
  t202 = -(v9478)
  t203 = concat(extract<63:8>(v9517), 0x1)
  t204 = (v9751 - v9744)
  t205 = (v9777 + v9744)
  t206 = (v9897 & 0xffffffffffff0000)
  t207 = (v9906 | v9899)
  t208 = (v9915 - v9908)
  t209 = (v9925 + v9908)
  t210 = (v9950 * v9952)
  t211 = (v9984 | v7290)
  t212 = (v9986 | v9257)
  t213 = (v9993 | v7098)
  t214 = (v10007 * v9952)
  t215 = (v10020 * v10018)
  t216 = (v10022 + v9954)
  t217 = (v10034 * v9952)
  t218 = (v10036 + v4449)
  t219 = (v10014 * v9948)
  t220 = (v9952 * v10018)
  t221 = (v10040 + v10048)
  t222 = (v10052 + v10048)
  t223 = (v10026 + v10074)
  t224 = (v10064 - v10074)
  t225 = (v10124 + v10078)
  t226 = zext<?>(v10257)
  t227 = concat(extract<63:8>(v10258), (extract<7:0>(v9199) ^ 0x78))
  t228 = concat(extract<63:8>(v10258), ((extract<7:0>(v9199) ^ 0x78) + 0xd5))
  t229 = zext<?>(v10305)
  t230 = concat(extract<63:8>(v10306), (extract<7:0>(v9199) ^ 0x9c))
  t231 = concat(extract<63:8>(v10306), ((extract<7:0>(v9199) ^ 0x9c) + 0x35))
  t232 = zext<?>(v10339)
  t233 = concat(extract<63:8>(v10340), (extract<7:0>(v9199) ^ 0x2f))
  t234 = concat(extract<63:8>(v10340), ((extract<7:0>(v9199) ^ 0x2f) + 0x96))
  t235 = (v10373 ^ v9199)
  t236 = zext<?>(v10382)
  t237 = concat(extract<63:8>(v10383), (extract<7:0>(v9199) ^ 0x5))
  t238 = concat(extract<63:8>(v10383), ((extract<7:0>(v9199) ^ 0x5) + 0x1c))
  t239 = (v10446 * v10480)
  t240 = (v10456 - v10482)
  t241 = (v10464 - v10482)
  t242 = (v10494 - v10510)
  t243 = (v10502 + v10510)
  t244 = (v10522 + v10530)
  t245 = (v10553 - v3370)
  t246 = (v10555 - v9304)
  t247 = (v10573 + v10571)
  t248 = (v10583 + v9332)
  t249 = (v10608 + v3602)
  t250 = (v10631 * v10375)
  t251 = (v10637 * v10639)
  t252 = (v10645 + v10641)
  t253 = (v10647 + v10633)
  t254 = (v10655 * v10430)
  t255 = (v10667 - v10663)
  t256 = (v10663 + v10639)
  t257 = (v10480 * v10669)
  t258 = (v10677 + v10685)
  t259 = (v10224 - v10689)
  t260 = (v10705 + v10697)
  t261 = (v10669 - v10685)
  t262 = (v10719 - v10715)
  t263 = (v10715 + v10689)
  t264 = (v10747 + v10739)
  t265 = (v10749 + v10735)
  t266 = (v10862 - v10864)
  t267 = (v10874 + v10864)
  t268 = (v10981 + v7047)
  t269 = (v10983 * v10430)
  t270 = (v10995 - v10991)
  t271 = (v11005 + v10997)
  t272 = (v11007 * v11015)
  t273 = (v11021 - v10991)
  t274 = (v11023 - v11017)
  t275 = (v11041 + v11039)
  t276 = (v10991 + v3000)
  t277 = (v11051 + v11017)
  t278 = (v11067 + v11059)
  t279 = (v11102 * v10430)
  t280 = (v11108 * v10430)
  t281 = (v11114 + v11110)
  t282 = (v11110 - v11124)
  t283 = (v11136 + v11128)
  t284 = (v11138 * v11015)
  t285 = (v11128 - v11146)
  t286 = (v11158 + v11150)
  t287 = (v11150 - v11168)
  t288 = (v11180 + v11172)
  t289 = (v11202 + v11194)
  t290 = (v11194 - v11212)
  t291 = (v11224 + v11216)
  t292 = (v11104 + v3117)
  t293 = (v11238 + v11124)
  t294 = (v11246 + v11146)
  t295 = (v11254 + v11168)
  t296 = (v11270 + v11212)
  t297 = (v11294 + v11286)
  t298 = (v11296 + v9118)
  t299 = extract<63:56>(v2048)
  t300 = extract<55:48>(v2048)
  t301 = extract<47:40>(v2048)
  t302 = extract<39:32>(v2048)
  t303 = extract<31:24>(v2048)
  t304 = extract<23:16>(v2048)
  t305 = extract<15:8>(v2048)
  t306 = extract<63:56>(v2050)
  t307 = extract<55:48>(v2050)
  t308 = extract<47:40>(v2050)
  t309 = extract<39:32>(v2050)
  t310 = extract<31:24>(v2050)
  t311 = extract<23:16>(v2050)
  t312 = extract<15:8>(v2050)
  t313 = extract<63:56>(v2054)
  t314 = extract<55:48>(v2054)
  t315 = extract<47:40>(v2054)
  t316 = extract<39:32>(v2054)
  t317 = extract<31:24>(v2054)
  t318 = extract<23:16>(v2054)
  t319 = extract<15:8>(v2054)
  t320 = extract<63:56>(v2058)
  t321 = extract<55:48>(v2058)
  t322 = extract<47:40>(v2058)
  t323 = extract<39:32>(v2058)
  t324 = extract<31:24>(v2058)
  t325 = extract<23:16>(v2058)
  t326 = extract<15:8>(v2058)
  t327 = extract<63:56>(v2056)
  t328 = extract<55:48>(v2056)
  t329 = extract<47:40>(v2056)
  t330 = extract<39:32>(v2056)
  t331 = extract<31:24>(v2056)
  t332 = extract<23:16>(v2056)
  t333 = extract<15:8>(v2056)
  t334 = extract<63:56>(v2051)
  t335 = extract<55:48>(v2051)
  t336 = extract<47:40>(v2051)
  t337 = extract<39:32>(v2051)
  t338 = extract<31:24>(v2051)
  t339 = extract<23:16>(v2051)
  t340 = extract<15:8>(v2051)
  t341 = extract<63:56>(v2053)
  t342 = extract<55:48>(v2053)
  t343 = extract<47:40>(v2053)
  t344 = extract<39:32>(v2053)
  t345 = extract<31:24>(v2053)
  t346 = extract<23:16>(v2053)
  t347 = extract<15:8>(v2053)
  t348 = extract<63:56>(v2055)
  t349 = extract<55:48>(v2055)
  t350 = extract<47:40>(v2055)
  t351 = extract<39:32>(v2055)
  t352 = extract<31:24>(v2055)
  t353 = extract<23:16>(v2055)
  t354 = extract<15:8>(v2055)
  t355 = extract<63:56>(v2057)
  t356 = extract<55:48>(v2057)
  t357 = extract<47:40>(v2057)
  t358 = extract<39:32>(v2057)
  t359 = extract<31:24>(v2057)
  t360 = extract<23:16>(v2057)
  t361 = extract<15:8>(v2057)
  t362 = extract<63:56>(v2403)
  t363 = extract<55:48>(v2403)
  t364 = extract<47:40>(v2403)
  t365 = extract<39:32>(v2403)
  t366 = extract<31:24>(v2403)
  t367 = extract<23:16>(v2403)
  t368 = extract<15:8>(v2403)
  t369 = extract<63:56>(v2059)
  t370 = extract<55:48>(v2059)
  t371 = extract<47:40>(v2059)
  t372 = extract<39:32>(v2059)
  t373 = extract<31:24>(v2059)
  t374 = extract<23:16>(v2059)
  t375 = extract<15:8>(v2059)
  t376 = extract<63:56>(v2049)
  t377 = extract<55:48>(v2049)
  t378 = extract<47:40>(v2049)
  t379 = extract<39:32>(v2049)
  t380 = extract<31:24>(v2049)
  t381 = extract<23:16>(v2049)
  t382 = extract<15:8>(v2049)
  t383 = extract<63:56>(v2981)
  t384 = extract<55:48>(v2981)
  t385 = extract<47:40>(v2981)
  t386 = extract<39:32>(v2981)
  t387 = extract<31:24>(v2981)
  t388 = extract<23:16>(v2981)
  t389 = extract<15:8>(v2981)
  t390 = extract<63:56>(v3013)
  t391 = extract<55:48>(v3013)
  t392 = extract<47:40>(v3013)
  t393 = extract<39:32>(v3013)
  t394 = extract<31:24>(v3013)
  t395 = extract<23:16>(v3013)
  t396 = extract<15:8>(v3013)
  t397 = extract<63:56>(v3052)
  t398 = extract<55:48>(v3052)
  t399 = extract<47:40>(v3052)
  t400 = extract<39:32>(v3052)
  t401 = extract<31:24>(v3052)
  t402 = extract<23:16>(v3052)
  t403 = extract<15:8>(v3052)
  t404 = extract<63:56>(v3065)
  t405 = extract<55:48>(v3065)
  t406 = extract<47:40>(v3065)
  t407 = extract<39:32>(v3065)
  t408 = extract<31:24>(v3065)
  t409 = extract<23:16>(v3065)
  t410 = extract<15:8>(v3065)
  t411 = extract<63:56>(v3104)
  t412 = extract<55:48>(v3104)
  t413 = extract<47:40>(v3104)
  t414 = extract<39:32>(v3104)
  t415 = extract<31:24>(v3104)
  t416 = extract<23:16>(v3104)
  t417 = extract<15:8>(v3104)
  t418 = extract<63:56>(v3130)
  t419 = extract<55:48>(v3130)
  t420 = extract<47:40>(v3130)
  t421 = extract<39:32>(v3130)
  t422 = extract<31:24>(v3130)
  t423 = extract<23:16>(v3130)
  t424 = extract<15:8>(v3130)
  t425 = extract<63:56>(v3156)
  t426 = extract<55:48>(v3156)
  t427 = extract<47:40>(v3156)
  t428 = extract<39:32>(v3156)
  t429 = extract<31:24>(v3156)
  t430 = extract<23:16>(v3156)
  t431 = extract<15:8>(v3156)
  t432 = extract<63:56>(v3169)
  t433 = extract<55:48>(v3169)
  t434 = extract<47:40>(v3169)
  t435 = extract<39:32>(v3169)
  t436 = extract<31:24>(v3169)
  t437 = extract<23:16>(v3169)
  t438 = extract<15:8>(v3169)
  t439 = extract<63:56>(v3208)
  t440 = extract<55:48>(v3208)
  t441 = extract<47:40>(v3208)
  t442 = extract<39:32>(v3208)
  t443 = extract<31:24>(v3208)
  t444 = extract<23:16>(v3208)
  t445 = extract<15:8>(v3208)
  t446 = extract<31:0>(v3938)
  t447 = (v3942 & 0x7ffffc)
  t448 = extract<31:0>((v3923 + v3938))
  t449 = (v3953 & 0x7fffff)
  t450 = extract<31:0>(v3984)
  t451 = (v3991 & 0x7fffff)
  t452 = extract<31:24>(v3994)
  t453 = extract<23:16>(v3994)
  t454 = extract<15:8>(v3994)
  t455 = (0x3af6 - v3956)
  t456 = extract<31:0>((v4024 + v3984))
  t457 = (v4026 & 0x7fffff)
  t458 = extract<31:0>(v4083)
  t459 = -(v4064)
  t460 = (extract<31:0>(v4130) & extract<31:0>(v4024))
  t461 = (v4132 | extract<31:0>(v4114))
  t462 = (v4140 + v4090)
  t463 = extract<31:0>((v4449 + v3938))
  t464 = (v4451 & 0x7fffff)
  t465 = (v3945 - v4454)
  t466 = extract<31:0>(v4499)
  t467 = (extract<31:0>(v3984) + v4501)
  t468 = (0x7fffff & v4510)
  t469 = (v3994 - v4519)
  t470 = (v4501 & 0x7fffff)
  t471 = (extract<31:0>(v4590) & extract<31:0>(v4499))
  t472 = (v4592 | extract<31:0>(v4574))
  t473 = (v4600 + v4550)
  t474 = extract<63:56>(v4633)
  t475 = extract<55:48>(v4633)
  t476 = extract<47:40>(v4633)
  t477 = extract<39:32>(v4633)
  t478 = extract<31:24>(v4633)
  t479 = extract<23:16>(v4633)
  t480 = extract<15:8>(v4633)
  t481 = extract<63:56>(v5096)
  t482 = extract<55:48>(v5096)
  t483 = extract<47:40>(v5096)
  t484 = extract<39:32>(v5096)
  t485 = extract<31:24>(v5096)
  t486 = extract<23:16>(v5096)
  t487 = extract<15:8>(v5096)
  t488 = extract<63:56>(v7047)
  t489 = extract<55:48>(v7047)
  t490 = extract<47:40>(v7047)
  t491 = extract<39:32>(v7047)
  t492 = extract<31:24>(v7047)
  t493 = extract<23:16>(v7047)
  t494 = extract<15:8>(v7047)
  t495 = extract<63:56>(v6947)
  t496 = extract<55:48>(v6947)
  t497 = extract<47:40>(v6947)
  t498 = extract<39:32>(v6947)
  t499 = extract<31:24>(v6947)
  t500 = extract<23:16>(v6947)
  t501 = extract<15:8>(v6947)
  t502 = (extract<31:0>(v7319) & 0x1)
  t503 = extract<63:56>(v7687)
  t504 = extract<55:48>(v7687)
  t505 = extract<47:40>(v7687)
  t506 = extract<39:32>(v7687)
  t507 = extract<31:24>(v7686)
  t508 = extract<23:16>(v7686)
  t509 = extract<15:8>(v7686)
  t510 = (extract<31:0>(v7984) & 0x1)
  t511 = extract<63:56>(v8027)
  t512 = extract<55:48>(v8027)
  t513 = extract<47:40>(v8027)
  t514 = extract<39:32>(v8027)
  t515 = extract<31:24>(v8026)
  t516 = extract<23:16>(v8026)
  t517 = extract<15:8>(v8026)
  t518 = extract<63:56>(v8056)
  t519 = extract<55:48>(v8056)
  t520 = extract<47:40>(v8056)
  t521 = extract<39:32>(v8056)
  t522 = extract<31:24>(v8056)
  t523 = extract<23:16>(v8056)
  t524 = extract<15:8>(v8056)
  t525 = extract<63:56>(v9118)
  t526 = extract<55:48>(v9118)
  t527 = extract<47:40>(v9118)
  t528 = extract<39:32>(v9118)
  t529 = extract<31:24>(v9118)
  t530 = extract<23:16>(v9118)
  t531 = extract<15:8>(v9118)
  t532 = extract<63:56>(v9257)
  t533 = extract<55:48>(v9257)
  t534 = extract<47:40>(v9257)
  t535 = extract<39:32>(v9257)
  t536 = extract<31:24>(v9257)
  t537 = extract<23:16>(v9257)
  t538 = extract<15:8>(v9257)
  t539 = extract<63:56>(v9605)
  t540 = extract<55:48>(v9605)
  t541 = extract<47:40>(v9605)
  t542 = extract<39:32>(v9605)
  t543 = extract<31:24>(v9605)
  t544 = extract<23:16>(v9605)
  t545 = extract<15:8>(v9605)
  t546 = extract<63:56>(v9517)
  t547 = extract<55:48>(v9517)
  t548 = extract<47:40>(v9517)
  t549 = extract<39:32>(v9517)
  t550 = extract<31:24>(v9517)
  t551 = extract<23:16>(v9517)
  t552 = extract<15:8>(v9517)
  t553 = extract<63:56>(v9781)
  t554 = extract<55:48>(v9781)
  t555 = extract<47:40>(v9781)
  t556 = extract<39:32>(v9781)
  t557 = extract<31:24>(v9781)
  t558 = extract<23:16>(v9781)
  t559 = extract<15:8>(v9781)
  t560 = extract<63:56>(v9929)
  t561 = extract<55:48>(v9929)
  t562 = extract<47:40>(v9929)
  t563 = extract<39:32>(v9929)
  t564 = extract<31:24>(v9929)
  t565 = extract<23:16>(v9929)
  t566 = extract<15:8>(v9929)
  t567 = extract<63:56>(v10136)
  t568 = extract<55:48>(v10136)
  t569 = extract<47:40>(v10136)
  t570 = extract<39:32>(v10136)
  t571 = extract<31:24>(v10136)
  t572 = extract<23:16>(v10136)
  t573 = extract<15:8>(v10136)
  t574 = extract<31:0>(v9199)
  t575 = extract<63:56>(v10534)
  t576 = extract<55:48>(v10534)
  t577 = extract<47:40>(v10534)
  t578 = extract<39:32>(v10534)
  t579 = extract<31:24>(v10534)
  t580 = extract<23:16>(v10534)
  t581 = extract<15:8>(v10534)
  t582 = extract<63:56>(v10587)
  t583 = extract<55:48>(v10587)
  t584 = extract<47:40>(v10587)
  t585 = extract<39:32>(v10587)
  t586 = extract<31:24>(v10587)
  t587 = extract<23:16>(v10587)
  t588 = extract<15:8>(v10587)
  t589 = extract<63:56>(v10612)
  t590 = extract<55:48>(v10612)
  t591 = extract<47:40>(v10612)
  t592 = extract<39:32>(v10612)
  t593 = extract<31:24>(v10612)
  t594 = extract<23:16>(v10612)
  t595 = extract<15:8>(v10612)
  t596 = extract<63:56>(v10757)
  t597 = extract<55:48>(v10757)
  t598 = extract<47:40>(v10757)
  t599 = extract<39:32>(v10757)
  t600 = extract<31:24>(v10757)
  t601 = extract<23:16>(v10757)
  t602 = extract<15:8>(v10757)
  t603 = extract<63:56>(v10878)
  t604 = extract<55:48>(v10878)
  t605 = extract<47:40>(v10878)
  t606 = extract<39:32>(v10878)
  t607 = extract<31:24>(v10878)
  t608 = extract<23:16>(v10878)
  t609 = extract<15:8>(v10878)
  t610 = extract<63:56>(v11083)
  t611 = extract<55:48>(v11083)
  t612 = extract<47:40>(v11083)
  t613 = extract<39:32>(v11083)
  t614 = extract<31:24>(v11083)
  t615 = extract<23:16>(v11083)
  t616 = extract<15:8>(v11083)
  t617 = extract<7:0>(v11372)
  t618 = (0x2 * extract<7:0>(v11372))
  t619 = (0x3 * extract<7:0>(v11372))
  t620 = (0x4 * extract<7:0>(v11372))
  t621 = (0x5 * extract<7:0>(v11372))
  t622 = (0x6 * extract<7:0>(v11372))
  t623 = (0x7 * extract<7:0>(v11372))
  t624 = (0x8 * extract<7:0>(v11372))
  t625 = (0x9 * extract<7:0>(v11372))
  t626 = (0xa * extract<7:0>(v11372))
  t627 = (0xb * extract<7:0>(v11372))
  t628 = (0xc * extract<7:0>(v11372))
  t629 = (0xd * extract<7:0>(v11372))
  t630 = (0xe * extract<7:0>(v11372))
  t631 = (0xf * extract<7:0>(v11372))
  t632 = (0x10 * extract<7:0>(v11372))
  t633 = (0x11 * extract<7:0>(v11372))
  t634 = (0x12 * extract<7:0>(v11372))
  t635 = (0x13 * extract<7:0>(v11372))
  t636 = (0x14 * extract<7:0>(v11372))
  t637 = (0x15 * extract<7:0>(v11372))
  t638 = (0x16 * extract<7:0>(v11372))
  t639 = (0x17 * extract<7:0>(v11372))
  t640 = (0x18 * extract<7:0>(v11372))
  t641 = (0x19 * extract<7:0>(v11372))
  t642 = (0x1a * extract<7:0>(v11372))
  t643 = (0x1b * extract<7:0>(v11372))
  t644 = (0x1c * extract<7:0>(v11372))
  t645 = (0x1d * extract<7:0>(v11372))
  t646 = (0x1e * extract<7:0>(v11372))
  t647 = (0x1f * extract<7:0>(v11372))
  t648 = (0x20 * extract<7:0>(v11372))
  t649 = (0x21 * extract<7:0>(v11372))
  t650 = (0x22 * extract<7:0>(v11372))
  t651 = (0x23 * extract<7:0>(v11372))
  t652 = (0x24 * extract<7:0>(v11372))
  t653 = (0x25 * extract<7:0>(v11372))
  t654 = (0x26 * extract<7:0>(v11372))
  t655 = (0x27 * extract<7:0>(v11372))
  t656 = (0x28 * extract<7:0>(v11372))
  t657 = (0x29 * extract<7:0>(v11372))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141abc44e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14164e6ca: mov rbp, rsp
    rbp = v2770;

    // 0x14164e6e0: mov rdx, rax
    rdx = v2794;

    // 0x14164e6e3: mov r14, rax
    r14 = v2794;

    // 0x14164e6e9: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14164e739: mov rdi, rsi
    rdi = v2893;

    // 0x14164e73c: imul rdi, rdx
    rdi = v2800;

    // 0x14164e74d: mov r8, rdx
    r8 = v2800;

    // 0x14164e76d: imul r9, rsi
    r9 = v2922;

    // 0x14164e784: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x14164e78c: mov r10, r9
    r10 = v2961;

    // 0x14164e792: add r10, qword ptr [r12 + 0x150]
    r10 = t1;

    // 0x14164e7a1: mov r10, qword ptr [r12]
    r10 = v2710;

    // 0x14164e7ac: mov r10, qword ptr [r12 + 8]
    r10 = v2048;

    // 0x14164e7cd: mov r10, qword ptr [r12 + 0x30]
    r10 = v2050;

    // 0x14164e7d9: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x14164e7fd: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x14164e80c: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x14164e81b: mov r10, qword ptr [r12 + 0xe8]
    r10 = v2051;

    // 0x14164e82a: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x14164e836: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x14164e845: mov r15, qword ptr [r12 + 0x158]
    r15 = v2059;

    // 0x14164e872: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x14164e8c1: mov r10, rdx
    r10 = v2800;

    // 0x14164e8d4: imul r11, rsi
    r11 = v3274;

    // 0x14164e8fb: mov r10, rdx
    r10 = v2800;

    // 0x14164e90e: imul r11, rsi
    r11 = v3327;

    // 0x14164e935: mov rax, r14
    rax = v2798;

    // 0x14164e938: mov r14, rbx
    r14 = v2969;

    // 0x14164e93e: mov r11, rax
    r11 = v3372;

    // 0x14164e951: imul rbx, rsi
    rbx = v3392;

    // 0x14164e978: mov r11, rax
    r11 = v3372;

    // 0x14164e98b: imul rbx, rsi
    rbx = v3462;

    // 0x14164e9b2: mov r11, rax
    r11 = v3372;

    // 0x14164e9c5: imul rbx, rsi
    rbx = v3532;

    // 0x14164e9fd: imul r9, rsi
    r9 = v3621;

    // 0x14164ea37: imul r8, rsi
    r8 = v3693;

    // 0x14164ea8f: mov rsi, rax
    rsi = v3372;

    // 0x14164eaa2: mov rsi, rdx
    rsi = v3816;

    // 0x14164eaa5: imul rsi, r8
    rsi = v3824;

    // 0x14164ead2: imul r8, qword ptr [rbp - 0x18]
    r8 = v3857;

    // 0x14164eadd: imul rdx, qword ptr [rbp - 0x48]
    rdx = v3893;

    // 0x14164eb08: imul r8, r15
    r8 = t2;

    // 0x14164eb0c: mov ebx, r8d
    rbx = t3;

    // 0x14164eb0f: and ebx, 0x7ffffc
    rbx = t4;

    // 0x14164eb15: lea edi, [rdx + r8]
    rdi = t5;

    // 0x14164eb19: and edi, ecx
    rdi = t6;

    // 0x14164eb1b: mov r14, rdx
    r14 = v3923;

    // 0x14164eb28: mov rsi, r8
    rsi = v3938;

    // 0x14164eb2b: shr rsi, 0x17
    rsi = t7;

    // 0x14164eb2f: mov r10d, esi
    r10 = t8;

    // 0x14164eb32: and r10d, ecx
    r10 = t9;

    // 0x14164eb3f: seta r10b
    r10 = t10;

    // 0x14164eb43: lea r15d, [r10 + rsi]
    r15 = t11;

    // 0x14164eb47: add r14d, r15d
    r14 = t11;

    // 0x14164eb51: mov r12d, r14d
    r12 = t11;

    // 0x14164eb54: shl r14, 0x17
    r14 = t12;

    // 0x14164eb58: or rdi, r14
    rdi = t13;

    // 0x14164eb5b: and r12d, ecx
    r12 = t14;

    // 0x14164eb5e: mov r14, rdx
    r14 = v3923;

    // 0x14164eb65: mov r9, r8
    r9 = v3938;

    // 0x14164eb68: shr r9, 0x2e
    r9 = t15;

    // 0x14164eb6c: add r14d, r9d
    r14 = t16;

    // 0x14164eb75: seta r13b
    r13 = t17;

    // 0x14164eb83: sete r11b
    r11 = t18;

    // 0x14164eb87: and r11d, r10d
    r11 = t19;

    // 0x14164eb8a: or r11d, r13d
    r11 = t20;

    // 0x14164eb8d: add r11d, r14d
    r11 = t21;

    // 0x14164eb90: shl r11, 0x2e
    r11 = t22;

    // 0x14164eb9e: and rdi, r10
    rdi = t23;

    // 0x14164eba1: or rdi, r11
    rdi = t24;

    // 0x14164ebc9: sub r10, rdi
    r10 = t25;

    // 0x14164ebcc: mov r15, r10
    r15 = v4206;

    // 0x14164ebcf: mov r11, qword ptr [rbp - 0x10]
    r11 = v3784;

    // 0x14164ebd3: imul r15, r11
    r15 = v4214;

    // 0x14164ebe5: or rdx, r14
    rdx = v4197;

    // 0x14164ebe8: sub rdx, rdi
    rdx = t26;

    // 0x14164ebeb: add rdi, r15
    rdi = t27;

    // 0x14164ebee: sub rdx, r15
    rdx = t28;

    // 0x14164ebf1: sub r10, r15
    r10 = t29;

    // 0x14164ebf4: mov r13, qword ptr [rbp - 0x18]
    r13 = v2857;

    // 0x14164ebf8: imul rdx, r13
    rdx = v4275;

    // 0x14164ebfc: add rdi, rdx
    rdi = t30;

    // 0x14164ebff: sub r10, rdx
    r10 = t31;

    // 0x14164ec02: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2827;

    // 0x14164ec06: imul r10, rdx
    r10 = v4305;

    // 0x14164ec18: mov r14, qword ptr [rbp - 0x50]
    r14 = v2808;

    // 0x14164ec2f: mov rax, r10
    rax = v4342;

    // 0x14164ec32: imul rax, r11
    rax = v4350;

    // 0x14164ec60: imul r14, r13
    r14 = v4383;

    // 0x14164ec6a: imul r10, rdx
    r10 = v4419;

    // 0x14164ec7f: lea r12d, [rax + r8]
    r12 = t32;

    // 0x14164ec83: and r12d, ecx
    r12 = t33;

    // 0x14164ec86: mov rdi, rax
    rdi = v4449;

    // 0x14164ec89: mov rdx, rax
    rdx = v4449;

    // 0x14164ec9c: seta al
    rax = t34;

    // 0x14164ec9f: add edi, eax
    rdi = t35;

    // 0x14164eca1: add esi, edi
    rsi = t36;

    // 0x14164eca3: and ecx, esi
    rcx = t37;

    // 0x14164eca5: shl rsi, 0x17
    rsi = t38;

    // 0x14164eca9: or r12, rsi
    r12 = t39;

    // 0x14164ecac: mov rsi, rdx
    rsi = v4464;

    // 0x14164ecb3: add esi, r9d
    rsi = t40;

    // 0x14164ecbb: seta bl
    rbx = t41;

    // 0x14164ecc6: sete cl
    rcx = t42;

    // 0x14164ecc9: and ecx, eax
    rcx = t43;

    // 0x14164eccb: or ecx, ebx
    rcx = t44;

    // 0x14164eccd: add ecx, esi
    rcx = t45;

    // 0x14164eccf: shl rcx, 0x2e
    rcx = t46;

    // 0x14164ecdd: and r12, rax
    r12 = t47;

    // 0x14164ece0: or r12, rcx
    r12 = t48;

    // 0x14164ecfb: mov r11, rdi
    r11 = v4653;

    // 0x14164ed17: mov r10, rdi
    r10 = v4653;

    // 0x14164ed1e: mov r14, rdi
    r14 = v4653;

    // 0x14164ed73: mov r13, r15
    r13 = v4319;

    // 0x14164eda2: mov r9, rdi
    r9 = v4653;

    // 0x14164edbb: mov rcx, rdi
    rcx = v4653;

    // 0x14164eddf: sub rdx, r12
    rdx = t49;

    // 0x14164ede2: imul rdx, qword ptr [rbp - 0x10]
    rdx = v5088;

    // 0x14164ee1c: mov rdx, rdi
    rdx = v4653;

    // 0x14164ee1f: mov r8, rdi
    r8 = v4653;

    // 0x14164ee36: mov rsi, rdx
    rsi = v5185;

    // 0x14164ee67: mov rax, qword ptr [rbp - 0x50]
    rax = v2808;

    // 0x14164eeb3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4720;

    // 0x14164ef22: mov rax, qword ptr [rbp - 0x70]
    rax = v3370;

    // 0x14164ef3a: mov r12, qword ptr [rbp - 0x50]
    r12 = v2808;

    // 0x14164ef51: imul rdx, qword ptr [rbp - 0x10]
    rdx = v5679;

    // 0x14164ef86: mov rax, r8
    rax = v5648;

    // 0x14164ef8f: mov r14, qword ptr [rbp - 0x18]
    r14 = v2857;

    // 0x14164ef93: imul rsi, r14
    rsi = v5718;

    // 0x14164efae: mov r8, rax
    r8 = v5796;

    // 0x14164efb1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3143;

    // 0x14164efb5: mov rsi, rdi
    rsi = v5806;

    // 0x14164efc6: mov rax, rsi
    rax = v5810;

    // 0x14164efcc: mov rcx, rax
    rcx = v5821;

    // 0x14164efe1: mov r15, rdi
    r15 = v5806;

    // 0x14164eff9: imul r8, qword ptr [rbp - 0x48]
    r8 = v5804;

    // 0x14164f005: add rax, rcx
    rax = v5826;

    // 0x14164f037: mov rcx, rax
    rcx = v5896;

    // 0x14164f042: mov r8, rax
    r8 = v5896;

    // 0x14164f078: mov r10, rax
    r10 = v5896;

    // 0x14164f0ff: mov r12, r15
    r12 = v5849;

    // 0x14164f105: mov rbx, r12
    rbx = v6289;

    // 0x14164f116: mov rax, r8
    rax = v6314;

    // 0x14164f124: mov rdx, rdi
    rdx = v6327;

    // 0x14164f132: add rdx, r10
    rdx = v6340;

    // 0x14164f135: mov r9, rdx
    r9 = v6344;

    // 0x14164f138: add rdx, rax
    rdx = v6320;

    // 0x14164f13b: imul rcx, r14
    rcx = v6279;

    // 0x14164f1b1: mov r8, rcx
    r8 = v6386;

    // 0x14164f255: mov r8, rdx
    r8 = v6812;

    // 0x14164f262: mov rax, qword ptr [rbp - 0x28]
    rax = v6362;

    // 0x14164f277: imul rax, qword ptr [rbp - 0xb8]
    rax = t50;

    // 0x14164f289: mov r9, rax
    r9 = v6865;

    // 0x14164f28c: xor r9, rdi
    r9 = t51;

    // 0x14164f28f: imul r9, rdi
    r9 = t52;

    // 0x14164f293: mov rcx, r9
    rcx = v6880;

    // 0x14164f296: shr rcx, 0x3c
    rcx = t53;

    // 0x14164f29a: mov rdx, r9
    rdx = v6880;

    // 0x14164f29d: shr rdx, 0x20
    rdx = t54;

    // 0x14164f2a1: shr rdx, cl
    rdx = t55;

    // 0x14164f2a4: imul r8, qword ptr [rbp - 0x48]
    r8 = v6853;

    // 0x14164f2b0: xor rdx, r9
    rdx = t56;

    // 0x14164f2b3: imul rdx, rdi
    rdx = t57;

    // 0x14164f2c1: mov rdi, rax
    rdi = v6865;

    // 0x14164f2c4: mov r8, rax
    r8 = v6865;

    // 0x14164f2c7: xor rdi, rsi
    rdi = t58;

    // 0x14164f2ca: imul rdi, rsi
    rdi = t59;

    // 0x14164f2ce: mov rcx, rdi
    rcx = v6956;

    // 0x14164f2d1: shr rcx, 0x3c
    rcx = t60;

    // 0x14164f2d5: mov rax, rdi
    rax = v6956;

    // 0x14164f2d8: shr rax, 0x20
    rax = t61;

    // 0x14164f2dc: shr rax, cl
    rax = t62;

    // 0x14164f2e9: mov r10, r8
    r10 = v6947;

    // 0x14164f2ec: xor r10, r9
    r10 = t63;

    // 0x14164f2ef: imul r10, r9
    r10 = t64;

    // 0x14164f2f3: mov rcx, r10
    rcx = v6996;

    // 0x14164f2f6: shr rcx, 0x3c
    rcx = t65;

    // 0x14164f2fa: mov r11, r10
    r11 = v6996;

    // 0x14164f2fd: shr r11, 0x20
    r11 = t66;

    // 0x14164f301: shr r11, cl
    r11 = t67;

    // 0x14164f304: xor rax, rdi
    rax = t68;

    // 0x14164f307: imul rax, rsi
    rax = t69;

    // 0x14164f30b: xor r11, r10
    r11 = t70;

    // 0x14164f30e: imul r11, r9
    r11 = t71;

    // 0x14164f312: xor rax, rdx
    rax = t72;

    // 0x14164f326: add rsi, rax
    rsi = t73;

    // 0x14164f329: xor r11, rdx
    r11 = t74;

    // 0x14164f338: xor rdi, r11
    rdi = t75;

    // 0x14164f33b: setne al
    rax = t76;

    // 0x14164f34f: mov r10, r8
    r10 = v6947;

    // 0x14164f352: mov rbx, r8
    rbx = v6947;

    // 0x14164f359: xor r10, r9
    r10 = t77;

    // 0x14164f35c: imul r10, r9
    r10 = t78;

    // 0x14164f360: mov rcx, r10
    rcx = v7135;

    // 0x14164f363: shr rcx, 0x3c
    rcx = t79;

    // 0x14164f367: mov r11, r10
    r11 = v7135;

    // 0x14164f36a: shr r11, 0x20
    r11 = t80;

    // 0x14164f36e: shr r11, cl
    r11 = t81;

    // 0x14164f371: xor r11, r10
    r11 = t82;

    // 0x14164f374: imul r11, r9
    r11 = t83;

    // 0x14164f378: xor r11, rdx
    r11 = t84;

    // 0x14164f387: xor r10, r11
    r10 = t85;

    // 0x14164f38a: setne al
    rax = t86;

    // 0x14164f39e: xor rbx, r11
    rbx = t87;

    // 0x14164f3a1: imul rbx, r11
    rbx = t88;

    // 0x14164f3a5: mov rcx, rbx
    rcx = v7220;

    // 0x14164f3a8: shr rcx, 0x3c
    rcx = t89;

    // 0x14164f3ac: mov r14, rbx
    r14 = v7220;

    // 0x14164f3af: shr r14, 0x20
    r14 = t90;

    // 0x14164f3b3: shr r14, cl
    r14 = t91;

    // 0x14164f3b6: or r10, rdi
    r10 = t92;

    // 0x14164f3b9: xor r14, rbx
    r14 = t93;

    // 0x14164f3bc: imul r14, r11
    r14 = t94;

    // 0x14164f3c0: xor r14, rdx
    r14 = t95;

    // 0x14164f3cf: xor rcx, r14
    rcx = t96;

    // 0x14164f3d2: setne al
    rax = t97;

    // 0x14164f3de: or rcx, r10
    rcx = t98;

    // 0x14164f3e1: sete al
    rax = t99;

    // 0x14164f3e4: mov r8, rax
    r8 = v7317;

    // 0x14164f3f1: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4907;

    // 0x14164f3f8: mov r10, r13
    r10 = v7323;

    // 0x14164f402: mov rcx, r10
    rcx = v7334;

    // 0x14164f409: mov rdx, r10
    rdx = v7334;

    // 0x14164f413: mov rax, qword ptr [rbp - 0x38]
    rax = v4633;

    // 0x14164f417: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5096;

    // 0x14164f432: mov r10, r13
    r10 = v7323;

    // 0x14164f43c: mov rcx, r10
    rcx = v7398;

    // 0x14164f443: mov r11, r10
    r11 = v7398;

    // 0x14164f46e: mov rbx, r13
    rbx = v7323;

    // 0x14164f478: mov rcx, rbx
    rcx = v7465;

    // 0x14164f47f: mov r10, rbx
    r10 = v7465;

    // 0x14164f49d: mov rbx, r13
    rbx = v7323;

    // 0x14164f4a7: mov rcx, rbx
    rcx = v7523;

    // 0x14164f4ae: mov r14, rbx
    r14 = v7523;

    // 0x14164f4c8: mov rdi, rax
    rdi = v7561;

    // 0x14164f507: mov rax, qword ptr [rbp - 0xb0]
    rax = v3104;

    // 0x14164f50e: mov r11, rax
    r11 = v7646;

    // 0x14164f511: xor r11, rdi
    r11 = t100;

    // 0x14164f514: imul r11, rdi
    r11 = t101;

    // 0x14164f518: mov rcx, r11
    rcx = v7657;

    // 0x14164f51b: shr rcx, 0x3c
    rcx = t102;

    // 0x14164f51f: mov r10, r11
    r10 = v7657;

    // 0x14164f522: shr r10, 0x20
    r10 = t103;

    // 0x14164f526: shr r10, cl
    r10 = t104;

    // 0x14164f529: and r8d, edx
    r8 = t105;

    // 0x14164f530: xor r10, r11
    r10 = t106;

    // 0x14164f533: imul r10, rdi
    r10 = t107;

    // 0x14164f541: mov r11, rax
    r11 = v7646;

    // 0x14164f544: xor r11, rdi
    r11 = t108;

    // 0x14164f547: imul r11, rdi
    r11 = t109;

    // 0x14164f54b: mov rcx, r11
    rcx = v7727;

    // 0x14164f54e: shr rcx, 0x3c
    rcx = t110;

    // 0x14164f552: mov rdx, r11
    rdx = v7727;

    // 0x14164f555: shr rdx, 0x20
    rdx = t111;

    // 0x14164f559: shr rdx, cl
    rdx = t112;

    // 0x14164f55c: xor rdx, r11
    rdx = t113;

    // 0x14164f55f: imul rdx, rdi
    rdx = t114;

    // 0x14164f563: xor r10, rdx
    r10 = t115;

    // 0x14164f570: xor rdi, r10
    rdi = t116;

    // 0x14164f57d: mov rbx, rax
    rbx = v7646;

    // 0x14164f580: xor rbx, r11
    rbx = t117;

    // 0x14164f583: imul rbx, r11
    rbx = t118;

    // 0x14164f587: mov rcx, rbx
    rcx = v7794;

    // 0x14164f58a: shr rcx, 0x3c
    rcx = t119;

    // 0x14164f58e: mov r10, rbx
    r10 = v7794;

    // 0x14164f591: shr r10, 0x20
    r10 = t120;

    // 0x14164f595: shr r10, cl
    r10 = t121;

    // 0x14164f598: xor r10, rbx
    r10 = t122;

    // 0x14164f59b: imul r10, r11
    r10 = t123;

    // 0x14164f59f: xor r10, rdx
    r10 = t124;

    // 0x14164f5ac: mov rbx, rax
    rbx = v7646;

    // 0x14164f5af: mov r9, rax
    r9 = v7646;

    // 0x14164f5b2: xor rbx, r11
    rbx = t125;

    // 0x14164f5b5: imul rbx, r11
    rbx = t126;

    // 0x14164f5b9: mov rcx, rbx
    rcx = v7854;

    // 0x14164f5bc: shr rcx, 0x3c
    rcx = t127;

    // 0x14164f5c0: mov r14, rbx
    r14 = v7854;

    // 0x14164f5c3: shr r14, 0x20
    r14 = t128;

    // 0x14164f5c7: shr r14, cl
    r14 = t129;

    // 0x14164f5d4: xor rcx, r10
    rcx = t130;

    // 0x14164f5d7: or rcx, rdi
    rcx = t131;

    // 0x14164f5da: xor r14, rbx
    r14 = t132;

    // 0x14164f5dd: imul r14, r11
    r14 = t133;

    // 0x14164f5e1: xor r14, rdx
    r14 = t134;

    // 0x14164f5ee: xor r10, r14
    r10 = t135;

    // 0x14164f5f1: imul rsi, r8
    rsi = t136;

    // 0x14164f5f5: mov r15, qword ptr [rbp - 0x50]
    r15 = v2808;

    // 0x14164f5fc: mov rax, qword ptr [rbp - 0x10]
    rax = v3784;

    // 0x14164f611: sub rdi, rsi
    rdi = t137;

    // 0x14164f614: imul rdi, r8
    rdi = v7956;

    // 0x14164f61b: or r10, rcx
    r10 = t138;

    // 0x14164f61e: sete r8b
    r8 = t139;

    // 0x14164f622: mov rbx, r8
    rbx = v7982;

    // 0x14164f62f: mov r11, r9
    r11 = v7845;

    // 0x14164f632: xor r11, r10
    r11 = t140;

    // 0x14164f635: imul r11, r10
    r11 = t141;

    // 0x14164f639: mov rcx, r11
    rcx = v7997;

    // 0x14164f63c: shr rcx, 0x3c
    rcx = t142;

    // 0x14164f640: mov r8, r11
    r8 = v7997;

    // 0x14164f643: shr r8, 0x20
    r8 = t143;

    // 0x14164f647: shr r8, cl
    r8 = t144;

    // 0x14164f64a: and ebx, eax
    rbx = t145;

    // 0x14164f650: xor r8, r11
    r8 = t146;

    // 0x14164f653: imul r8, r10
    r8 = t147;

    // 0x14164f657: xor r8, rdx
    r8 = t148;

    // 0x14164f661: add rdi, rsi
    rdi = t149;

    // 0x14164f664: mov rcx, r8
    rcx = v8056;

    // 0x14164f667: sub rcx, rdi
    rcx = t150;

    // 0x14164f674: add r8, rcx
    r8 = t151;

    // 0x14164f677: imul r8, rbx
    r8 = t152;

    // 0x14164f67b: add r8, rdi
    r8 = t153;

    // 0x14164f688: mov r9, qword ptr [rbp - 0x40]
    r9 = v3143;

    // 0x14164f68c: mov rdx, r9
    rdx = v8116;

    // 0x14164f68f: xor rdx, r10
    rdx = v8114;

    // 0x14164f696: mov rcx, rdx
    rcx = v8127;

    // 0x14164f69d: mov rdi, rdx
    rdi = v8127;

    // 0x14164f6b4: mov rbx, r9
    rbx = v8116;

    // 0x14164f6b7: xor rbx, r11
    rbx = v8163;

    // 0x14164f6be: mov rcx, rbx
    rcx = v8174;

    // 0x14164f6c5: mov rdx, rbx
    rdx = v8174;

    // 0x14164f6e7: mov r11, r9
    r11 = v8116;

    // 0x14164f6ea: xor r11, r10
    r11 = v8225;

    // 0x14164f6f1: mov rcx, r11
    rcx = v8236;

    // 0x14164f6f8: mov r14, r11
    r14 = v8236;

    // 0x14164f729: mov rbx, r15
    rbx = v7930;

    // 0x14164f72c: mov rax, qword ptr [rbp - 0x18]
    rax = v2857;

    // 0x14164f73d: sub r14, r8
    r14 = t154;

    // 0x14164f748: imul r14, rsi
    r14 = v8316;

    // 0x14164f767: mov r11, r9
    r11 = v8116;

    // 0x14164f76a: xor r11, r10
    r11 = v8368;

    // 0x14164f771: mov rcx, r11
    rcx = v8379;

    // 0x14164f778: mov r15, r11
    r15 = v8379;

    // 0x14164f77f: shr r15, cl
    r15 = v8394;

    // 0x14164f7af: mov r11, r9
    r11 = v8116;

    // 0x14164f7b2: xor r11, r10
    r11 = v8455;

    // 0x14164f7b9: mov rcx, r11
    rcx = v8466;

    // 0x14164f7c0: mov r15, r11
    r15 = v8466;

    // 0x14164f7de: sub r15, r8
    r15 = t155;

    // 0x14164f7e1: sub r15, r14
    r15 = t156;

    // 0x14164f7ee: add rdx, r15
    rdx = t157;

    // 0x14164f7fb: mov r15, r9
    r15 = v8116;

    // 0x14164f7fe: xor r15, rdi
    r15 = v8559;

    // 0x14164f805: mov rcx, r15
    rcx = v8570;

    // 0x14164f80c: mov r11, r15
    r11 = v8570;

    // 0x14164f820: mov r13, r9
    r13 = v8116;

    // 0x14164f823: xor r13, r12
    r13 = v8599;

    // 0x14164f82a: mov rcx, r13
    rcx = v8610;

    // 0x14164f831: mov r10, r13
    r10 = v8610;

    // 0x14164f84d: lea r15, [r14 + rdx]
    r15 = v8337;

    // 0x14164f851: add r15, r8
    r15 = t158;

    // 0x14164f856: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2827;

    // 0x14164f867: sub r13, r15
    r13 = t159;

    // 0x14164f86a: add r15, qword ptr [rbp - 0xc8]
    r15 = t160;

    // 0x14164f878: imul r13, rax
    r13 = v8688;

    // 0x14164f87c: add r15, r13
    r15 = t161;

    // 0x14164f8a2: mov rax, r9
    rax = v8116;

    // 0x14164f8a5: xor rax, r11
    rax = v8766;

    // 0x14164f8ac: mov rcx, rax
    rcx = v8777;

    // 0x14164f8b3: mov r12, rax
    r12 = v8777;

    // 0x14164f8bd: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5767;

    // 0x14164f8c1: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5881;

    // 0x14164f8c8: mov rbx, qword ptr [rbp - 0x78]
    rbx = v6913;

    // 0x14164f8f9: mov r12, r9
    r12 = v8116;

    // 0x14164f8fc: xor r12, rax
    r12 = v8857;

    // 0x14164f903: mov rcx, r12
    rcx = v8868;

    // 0x14164f90a: mov r11, r12
    r11 = v8868;

    // 0x14164f91b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8753;

    // 0x14164f948: xor r9, rax
    r9 = v8952;

    // 0x14164f94f: mov rcx, r9
    rcx = v8961;

    // 0x14164f952: mov rsi, r9
    rsi = v8961;

    // 0x14164f96e: mov rax, r9
    rax = v9001;

    // 0x14164f971: sub rax, r8
    rax = t162;

    // 0x14164f974: sub rax, r14
    rax = t163;

    // 0x14164f977: sub rax, rdx
    rax = v9029;

    // 0x14164f97a: sub rax, r13
    rax = t164;

    // 0x14164f987: add rsi, rax
    rsi = t165;

    // 0x14164f99b: mov r10, qword ptr [rbp - 0x80]
    r10 = v6947;

    // 0x14164f99f: mov r8, r10
    r8 = v9074;

    // 0x14164f9a2: xor r8, rax
    r8 = t166;

    // 0x14164f9a5: imul r8, rax
    r8 = t167;

    // 0x14164f9a9: mov rcx, r8
    rcx = v9085;

    // 0x14164f9ac: shr rcx, 0x3c
    rcx = t168;

    // 0x14164f9b0: mov rdx, r8
    rdx = v9085;

    // 0x14164f9b3: shr rdx, 0x20
    rdx = t169;

    // 0x14164f9b7: shr rdx, cl
    rdx = t170;

    // 0x14164f9be: add rsi, r15
    rsi = v8721;

    // 0x14164f9c5: xor rdx, r8
    rdx = t171;

    // 0x14164f9c8: imul rdx, rax
    rdx = t172;

    // 0x14164f9d6: mov rsi, r10
    rsi = v9074;

    // 0x14164f9d9: xor rsi, rax
    rsi = t173;

    // 0x14164f9dc: imul rsi, rax
    rsi = t174;

    // 0x14164f9e0: mov rcx, rsi
    rcx = v9159;

    // 0x14164f9e3: shr rcx, 0x3c
    rcx = t175;

    // 0x14164f9e7: mov r13, rsi
    r13 = v9159;

    // 0x14164f9ea: shr r13, 0x20
    r13 = t176;

    // 0x14164f9ee: shr r13, cl
    r13 = t177;

    // 0x14164f9f1: xor r13, rsi
    r13 = t178;

    // 0x14164f9f4: imul r13, rax
    r13 = t179;

    // 0x14164f9f8: xor r13, rdx
    r13 = t180;

    // 0x14164fa05: xor rax, r13
    rax = t181;

    // 0x14164fa08: mov r8, qword ptr [rbp - 0x70]
    r8 = v3370;

    // 0x14164fa0c: add rax, r8
    rax = t182;

    // 0x14164fa19: imul rcx, rax
    rcx = t183;

    // 0x14164fa1d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3013;

    // 0x14164fa21: sub rcx, rsi
    rcx = t184;

    // 0x14164fa2e: add rdx, rcx
    rdx = t185;

    // 0x14164fa31: imul rdx, qword ptr [rbp - 0x28]
    rdx = t186;

    // 0x14164fa36: mov rax, qword ptr [rbp - 0x68]
    rax = v8027;

    // 0x14164fa3a: or rax, qword ptr [rbp - 0x38]
    rax = t187;

    // 0x14164fa42: add rsi, rdx
    rsi = t188;

    // 0x14164fa45: mov r14, qword ptr [rbp - 0x50]
    r14 = v2808;

    // 0x14164fa77: mov r8, r9
    r8 = v9332;

    // 0x14164fa7d: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3156;

    // 0x14164fa84: sub rcx, rsi
    rcx = t189;

    // 0x14164fa87: imul rcx, rax
    rcx = t190;

    // 0x14164fa8b: sub r8, rsi
    r8 = t191;

    // 0x14164fa8e: sub r8, rcx
    r8 = t192;

    // 0x14164fa91: mov rax, qword ptr [rbp - 0x98]
    rax = v3065;

    // 0x14164fa98: sub rax, rsi
    rax = t193;

    // 0x14164fa9b: sub rax, rcx
    rax = t194;

    // 0x14164fa9e: add rdx, rcx
    rdx = t195;

    // 0x14164faa1: add rcx, rsi
    rcx = t196;

    // 0x14164faa4: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8497;

    // 0x14164faa8: or rsi, qword ptr [rbp - 0x30]
    rsi = v8324;

    // 0x14164fab3: imul r8, rsi
    r8 = v9382;

    // 0x14164fab7: sub rax, r8
    rax = t197;

    // 0x14164faba: add rdx, r8
    rdx = t198;

    // 0x14164fabd: add rcx, r8
    rcx = t199;

    // 0x14164fac0: mov r10, qword ptr [rbp - 0x58]
    r10 = v8704;

    // 0x14164fac4: imul rax, r10
    rax = v9448;

    // 0x14164fac8: add rdx, rax
    rdx = t200;

    // 0x14164facb: add rcx, rax
    rcx = t201;

    // 0x14164face: neg rdx
    rdx = t202;

    // 0x14164fadc: add rcx, rdx
    rcx = v9486;

    // 0x14164fae9: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3039;

    // 0x14164faf0: sub rsi, r15
    rsi = v9529;

    // 0x14164faf8: mov r8, qword ptr [rbp - 0x158]
    r8 = v3026;

    // 0x14164faff: sbb r8, r12
    r8 = v9541;

    // 0x14164fb06: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2827;

    // 0x14164fb11: mov r9, rbx
    r9 = v8908;

    // 0x14164fb1f: mov rax, qword ptr [rbp - 0xe8]
    rax = v8435;

    // 0x14164fb2d: mov rbx, qword ptr [rbp - 0x148]
    rbx = v2673;

    // 0x14164fb34: mov rax, qword ptr [rbp - 0x40]
    rax = v9118;

    // 0x14164fb44: setne cl
    rcx = t203;

    // 0x14164fb4a: or cl, dl
    rcx = t203;

    // 0x14164fb53: or r9, rdi
    r9 = v9587;

    // 0x14164fb56: mov rcx, r8
    rcx = v9543;

    // 0x14164fb5d: mov rax, r9
    rax = v9660;

    // 0x14164fb63: or rdx, rcx
    rdx = v9669;

    // 0x14164fb66: add rax, r15
    rax = v9527;

    // 0x14164fb92: mov rax, qword ptr [rbp - 0x160]
    rax = v3052;

    // 0x14164fb99: sub rax, rcx
    rax = t204;

    // 0x14164fb9c: or r11, r10
    r11 = v9472;

    // 0x14164fb9f: mov r10, rdi
    r10 = v9658;

    // 0x14164fba2: or r10, r11
    r10 = v9761;

    // 0x14164fba5: imul rax, r10
    rax = v9753;

    // 0x14164fba9: add rax, rcx
    rax = t205;

    // 0x14164fbba: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3091;

    // 0x14164fbc1: sub rdx, rcx
    rdx = v9804;

    // 0x14164fbc9: mov rax, qword ptr [rbp - 0x170]
    rax = v3078;

    // 0x14164fbd0: sbb rax, rsi
    rax = v9816;

    // 0x14164fbdb: mov r15, rax
    r15 = v9837;

    // 0x14164fbde: mov rax, r9
    rax = v9660;

    // 0x14164fbe4: or rdx, r15
    rdx = v9841;

    // 0x14164fbe7: add rax, rcx
    rax = v9802;

    // 0x14164fbf5: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3104;

    // 0x14164fbfc: mov rax, rdx
    rax = v9895;

    // 0x14164fbff: and rax, 0xffffffffffff0000
    rax = t206;

    // 0x14164fc0c: or rcx, rax
    rcx = t207;

    // 0x14164fc0f: mov rax, rdx
    rax = v9895;

    // 0x14164fc12: sub rax, rcx
    rax = t208;

    // 0x14164fc15: imul rax, r10
    rax = v9917;

    // 0x14164fc19: add rax, rcx
    rax = t209;

    // 0x14164fc31: mov r15, qword ptr [rbp - 0x180]
    r15 = v3130;

    // 0x14164fc38: imul rcx, r15
    rcx = t210;

    // 0x14164fc49: mov rsi, qword ptr [rbp - 0x100]
    rsi = v7615;

    // 0x14164fc52: mov r8, qword ptr [rbp - 0x110]
    r8 = v7198;

    // 0x14164fc59: or r8, qword ptr [rbp - 0x108]
    r8 = t211;

    // 0x14164fc60: or r8, qword ptr [rbp - 0x20]
    r8 = t212;

    // 0x14164fc64: or r8, qword ptr [rbp - 0x118]
    r8 = t213;

    // 0x14164fc6b: or r8, rsi
    r8 = v10000;

    // 0x14164fc6e: imul r8, r15
    r8 = t214;

    // 0x14164fc7c: mov rdx, r8
    rdx = v10014;

    // 0x14164fc7f: imul rdx, rsi
    rdx = t215;

    // 0x14164fc83: add rdx, rcx
    rdx = t216;

    // 0x14164fc8a: imul rcx, r15
    rcx = t217;

    // 0x14164fc8e: add rcx, qword ptr [rbp - 0x140]
    rcx = t218;

    // 0x14164fc95: imul r8, rax
    r8 = t219;

    // 0x14164fc99: imul r15, rsi
    r15 = t220;

    // 0x14164fc9d: add rcx, r8
    rcx = t221;

    // 0x14164fca0: add r15, r8
    r15 = t222;

    // 0x14164fca3: mov rdi, qword ptr [rbp - 0x98]
    rdi = v9426;

    // 0x14164fcaa: imul rcx, rdi
    rcx = v10056;

    // 0x14164fcae: add rdx, rcx
    rdx = t223;

    // 0x14164fcb1: sub r15, rcx
    r15 = t224;

    // 0x14164fcbd: mov r8, qword ptr [rbp - 0x138]
    r8 = v5185;

    // 0x14164fcc9: mov rcx, r15
    rcx = v10086;

    // 0x14164fccc: imul rcx, r11
    rcx = v10122;

    // 0x14164fcd0: add rcx, rdx
    rcx = t225;

    // 0x14164fcd3: mov rsi, rcx
    rsi = v10128;

    // 0x14164fd18: mov ecx, r13d
    rcx = t226;

    // 0x14164fd1b: xor cl, 0x78
    rcx = t227;

    // 0x14164fd1e: add cl, 0xd5
    rcx = t228;

    // 0x14164fd2f: mov ecx, r13d
    rcx = t229;

    // 0x14164fd32: xor cl, 0x9c
    rcx = t230;

    // 0x14164fd35: add cl, 0x35
    rcx = t231;

    // 0x14164fd40: mov ecx, r13d
    rcx = t232;

    // 0x14164fd43: xor cl, 0x2f
    rcx = t233;

    // 0x14164fd46: add cl, 0x96
    rcx = t234;

    // 0x14164fd5c: xor r9, r13
    r9 = t235;

    // 0x14164fd5f: mov ecx, r13d
    rcx = t236;

    // 0x14164fd70: xor cl, 5
    rcx = t237;

    // 0x14164fd73: add cl, 0x1c
    rcx = t238;

    // 0x14164fd95: add rax, rcx
    rax = v10412;

    // 0x14164fd98: mov r13, qword ptr [rbp - 0x28]
    r13 = v7687;

    // 0x14164fda0: sub rcx, rax
    rcx = v10412;

    // 0x14164fda3: mov r8, qword ptr [rbp - 0x128]
    r8 = v6245;

    // 0x14164fdaa: add r8, rcx
    r8 = v10444;

    // 0x14164fdad: mov r15, qword ptr [rbp - 0x178]
    r15 = v3923;

    // 0x14164fdb4: add r15, rcx
    r15 = v10454;

    // 0x14164fdb7: add rcx, qword ptr [rbp - 0x130]
    rcx = v6812;

    // 0x14164fdbe: add rax, rsi
    rax = v10387;

    // 0x14164fdc1: mov r14, qword ptr [rbp - 0x20]
    r14 = v9257;

    // 0x14164fdc5: imul r8, r14
    r8 = t239;

    // 0x14164fdc9: sub r15, r8
    r15 = t240;

    // 0x14164fdcc: sub rcx, r8
    rcx = t241;

    // 0x14164fdcf: add rax, r8
    rax = v10482;

    // 0x14164fdd2: imul r15, rdi
    r15 = v10486;

    // 0x14164fdd6: sub rcx, r15
    rcx = t242;

    // 0x14164fdd9: add rax, r15
    rax = t243;

    // 0x14164fddc: imul rcx, r11
    rcx = v10514;

    // 0x14164fde0: add rax, rcx
    rax = t244;

    // 0x14164fdea: mov rax, qword ptr [rbp - 0xc0]
    rax = v3156;

    // 0x14164fdf1: sub rax, qword ptr [rbp - 0x70]
    rax = t245;

    // 0x14164fdf5: sub rax, qword ptr [rbp - 0x80]
    rax = t246;

    // 0x14164fdf9: mov rcx, rax
    rcx = v10563;

    // 0x14164fe06: add rax, rcx
    rax = t247;

    // 0x14164fe09: imul rax, r10
    rax = v10575;

    // 0x14164fe0d: add rax, qword ptr [rbp - 0x60]
    rax = t248;

    // 0x14164fe18: mov rax, qword ptr [rbp - 0x190]
    rax = v2981;

    // 0x14164fe1f: imul rax, r10
    rax = v10606;

    // 0x14164fe23: add rax, qword ptr [rbp - 0x188]
    rax = t249;

    // 0x14164fe3b: imul rax, r9
    rax = t250;

    // 0x14164fe49: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3169;

    // 0x14164fe50: imul rcx, r9
    rcx = t251;

    // 0x14164fe5e: add rsi, rcx
    rsi = t252;

    // 0x14164fe61: add rsi, rax
    rsi = t253;

    // 0x14164fe64: imul rsi, r13
    rsi = t254;

    // 0x14164fe72: sub rax, rsi
    rax = t255;

    // 0x14164fe75: add rsi, r9
    rsi = t256;

    // 0x14164fe78: imul r14, rax
    r14 = t257;

    // 0x14164fe7c: add rsi, r14
    rsi = t258;

    // 0x14164fe7f: sub rdx, rsi
    rdx = t259;

    // 0x14164fe8c: add rcx, rdx
    rcx = t260;

    // 0x14164fe8f: imul rcx, rdi
    rcx = v10707;

    // 0x14164fe93: sub rax, r14
    rax = t261;

    // 0x14164fe96: sub rax, rcx
    rax = t262;

    // 0x14164fe99: imul rax, r11
    rax = v10727;

    // 0x14164fe9d: add rcx, rsi
    rcx = t263;

    // 0x14164feaa: add rdx, rcx
    rdx = t264;

    // 0x14164fead: add rdx, rax
    rdx = t265;

    // 0x14164fec1: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3195;

    // 0x14164fec8: sub rdx, rcx
    rdx = v10780;

    // 0x14164fed0: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3182;

    // 0x14164fed7: sbb rax, rsi
    rax = v10792;

    // 0x14164feda: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9660;

    // 0x14164fee2: mov r9, rax
    r9 = v10804;

    // 0x14164fee5: mov rax, rdi
    rax = v10802;

    // 0x14164feeb: or rdx, r9
    rdx = v10808;

    // 0x14164feee: add rax, rcx
    rax = v10778;

    // 0x14164ff02: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3208;

    // 0x14164ff09: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4907;

    // 0x14164ff10: sub rax, rcx
    rax = t266;

    // 0x14164ff13: imul rax, r10
    rax = v10866;

    // 0x14164ff17: add rax, rcx
    rax = t267;

    // 0x14164ff2b: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v3234;

    // 0x14164ff32: sub rdx, rcx
    rdx = v10901;

    // 0x14164ff3a: mov rax, qword ptr [rbp - 0x1b8]
    rax = v3221;

    // 0x14164ff41: sbb rax, rsi
    rax = v10913;

    // 0x14164ff48: mov r8, rax
    r8 = v10923;

    // 0x14164ff4b: mov rax, rdi
    rax = v10802;

    // 0x14164ff51: or rdx, r8
    rdx = v10927;

    // 0x14164ff54: add rax, rcx
    rax = v10899;

    // 0x14164ff72: add rax, qword ptr [rbp - 0x90]
    rax = t268;

    // 0x14164ff79: imul rax, r13
    rax = t269;

    // 0x14164ff7d: mov rdx, qword ptr [rbp - 0x120]
    rdx = v8056;

    // 0x14164ff84: sub rdx, rax
    rdx = t270;

    // 0x14164ff91: add rcx, rdx
    rcx = t271;

    // 0x14164ff94: mov rdi, qword ptr [rbp - 0x68]
    rdi = v8027;

    // 0x14164ff98: imul rcx, rdi
    rcx = t272;

    // 0x14164ff9c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v9001;

    // 0x14164ffa0: sub rdx, rax
    rdx = t273;

    // 0x14164ffa3: sub rdx, rcx
    rdx = t274;

    // 0x14164ffa6: mov rsi, rdx
    rsi = v11031;

    // 0x14164ffb3: add rdx, rsi
    rdx = t275;

    // 0x14164ffb6: add rax, qword ptr [rbp - 0xc8]
    rax = t276;

    // 0x14164ffbd: add rax, rcx
    rax = t277;

    // 0x14164ffca: add rcx, rax
    rcx = t278;

    // 0x14164ffcd: mov r11, qword ptr [rbp - 0x88]
    r11 = v9065;

    // 0x14164ffd8: add rcx, rdx
    rcx = v11069;

    // 0x14164ffec: imul rax, r13
    rax = t279;

    // 0x14164fffa: imul rdx, r13
    rdx = t280;

    // 0x141650008: add rcx, rdx
    rcx = t281;

    // 0x14165000b: imul rcx, qword ptr [rbp - 0x38]
    rcx = v11116;

    // 0x141650010: sub rdx, rcx
    rdx = t282;

    // 0x14165001d: add rsi, rdx
    rsi = t283;

    // 0x141650020: imul rsi, rdi
    rsi = t284;

    // 0x141650024: sub rdx, rsi
    rdx = t285;

    // 0x141650031: add rdi, rdx
    rdi = t286;

    // 0x141650034: imul rdi, qword ptr [rbp - 0x30]
    rdi = v11160;

    // 0x141650039: sub rdx, rdi
    rdx = t287;

    // 0x141650046: add r8, rdx
    r8 = t288;

    // 0x14165004e: sub rdx, r8
    rdx = v11172;

    // 0x14165005b: add r9, rdx
    r9 = t289;

    // 0x14165005e: imul r9, qword ptr [rbp - 0x58]
    r9 = v11204;

    // 0x141650063: sub rdx, r9
    rdx = t290;

    // 0x141650070: add r10, rdx
    r10 = t291;

    // 0x141650077: add rax, qword ptr [rbp - 0xd0]
    rax = t292;

    // 0x14165007e: add rax, rcx
    rax = t293;

    // 0x141650081: add rax, rsi
    rax = t294;

    // 0x141650084: add rax, rdi
    rax = t295;

    // 0x141650087: add rax, r8
    rax = v11262;

    // 0x14165008a: add rax, r9
    rax = t296;

    // 0x14165008d: add rax, r10
    rax = v11278;

    // 0x14165009a: add rcx, rax
    rcx = t297;

    // 0x14165009d: add rcx, qword ptr [rbp - 0x40]
    rcx = t298;

    // 0x1416500a1: mov r12, rbx
    r12 = v9603;

    // 0x1416500ab: pop rbp
    rbp = v2057;

    // 0x14046c8e3: mov rsp, r12
    rsp = v11312;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9517;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9781;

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
    rsi = v9929;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10136;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10534;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10587;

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
    rbx = v10612;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10757;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10878;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046c8f3: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t299;
    *(uint8_t*)0x7fff001fee4e = t300;
    *(uint8_t*)0x7fff001fee4d = t301;
    *(uint8_t*)0x7fff001fee4c = t302;
    *(uint8_t*)0x7fff001fee4b = t303;
    *(uint8_t*)0x7fff001fee4a = t304;
    *(uint8_t*)0x7fff001fee49 = t305;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t306;
    *(uint8_t*)0x7fff001fee76 = t307;
    *(uint8_t*)0x7fff001fee75 = t308;
    *(uint8_t*)0x7fff001fee74 = t309;
    *(uint8_t*)0x7fff001fee73 = t310;
    *(uint8_t*)0x7fff001fee72 = t311;
    *(uint8_t*)0x7fff001fee71 = t312;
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
    *(uint8_t*)0x7fff001fee97 = t313;
    *(uint8_t*)0x7fff001fee96 = t314;
    *(uint8_t*)0x7fff001fee95 = t315;
    *(uint8_t*)0x7fff001fee94 = t316;
    *(uint8_t*)0x7fff001fee93 = t317;
    *(uint8_t*)0x7fff001fee92 = t318;
    *(uint8_t*)0x7fff001fee91 = t319;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t320;
    *(uint8_t*)0x7fff001feece = t321;
    *(uint8_t*)0x7fff001feecd = t322;
    *(uint8_t*)0x7fff001feecc = t323;
    *(uint8_t*)0x7fff001feecb = t324;
    *(uint8_t*)0x7fff001feeca = t325;
    *(uint8_t*)0x7fff001feec9 = t326;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t327;
    *(uint8_t*)0x7fff001fee26 = t328;
    *(uint8_t*)0x7fff001fee25 = t329;
    *(uint8_t*)0x7fff001fee24 = t330;
    *(uint8_t*)0x7fff001fee23 = t331;
    *(uint8_t*)0x7fff001fee22 = t332;
    *(uint8_t*)0x7fff001fee21 = t333;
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
    *(uint8_t*)0x7fff001fef2f = t334;
    *(uint8_t*)0x7fff001fef2e = t335;
    *(uint8_t*)0x7fff001fef2d = t336;
    *(uint8_t*)0x7fff001fef2c = t337;
    *(uint8_t*)0x7fff001fef2b = t338;
    *(uint8_t*)0x7fff001fef2a = t339;
    *(uint8_t*)0x7fff001fef29 = t340;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t341;
    *(uint8_t*)0x7fff001fef3e = t342;
    *(uint8_t*)0x7fff001fef3d = t343;
    *(uint8_t*)0x7fff001fef3c = t344;
    *(uint8_t*)0x7fff001fef3b = t345;
    *(uint8_t*)0x7fff001fef3a = t346;
    *(uint8_t*)0x7fff001fef39 = t347;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t348;
    *(uint8_t*)0x7fff001fef46 = t349;
    *(uint8_t*)0x7fff001fef45 = t350;
    *(uint8_t*)0x7fff001fef44 = t351;
    *(uint8_t*)0x7fff001fef43 = t352;
    *(uint8_t*)0x7fff001fef42 = t353;
    *(uint8_t*)0x7fff001fef41 = t354;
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
    *(uint8_t*)0x7fff001fef67 = t355;
    *(uint8_t*)0x7fff001fef66 = t356;
    *(uint8_t*)0x7fff001fef65 = t357;
    *(uint8_t*)0x7fff001fef64 = t358;
    *(uint8_t*)0x7fff001fef63 = t359;
    *(uint8_t*)0x7fff001fef62 = t360;
    *(uint8_t*)0x7fff001fef61 = t361;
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
    *(uint8_t*)0x7fff001fef97 = t362;
    *(uint8_t*)0x7fff001fef96 = t363;
    *(uint8_t*)0x7fff001fef95 = t364;
    *(uint8_t*)0x7fff001fef94 = t365;
    *(uint8_t*)0x7fff001fef93 = t366;
    *(uint8_t*)0x7fff001fef92 = t367;
    *(uint8_t*)0x7fff001fef91 = t368;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t369;
    *(uint8_t*)0x7fff001fef9e = t370;
    *(uint8_t*)0x7fff001fef9d = t371;
    *(uint8_t*)0x7fff001fef9c = t372;
    *(uint8_t*)0x7fff001fef9b = t373;
    *(uint8_t*)0x7fff001fef9a = t374;
    *(uint8_t*)0x7fff001fef99 = t375;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t376;
    *(uint8_t*)0x7fff001fefb6 = t377;
    *(uint8_t*)0x7fff001fefb5 = t378;
    *(uint8_t*)0x7fff001fefb4 = t379;
    *(uint8_t*)0x7fff001fefb3 = t380;
    *(uint8_t*)0x7fff001fefb2 = t381;
    *(uint8_t*)0x7fff001fefb1 = t382;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x14046e0b3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141abc45f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141abc470: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14164e6c9: push rbp
    *(uint8_t*)0x7fff001fee37 = t355;
    *(uint8_t*)0x7fff001fee36 = t356;
    *(uint8_t*)0x7fff001fee35 = t357;
    *(uint8_t*)0x7fff001fee34 = t358;
    *(uint8_t*)0x7fff001fee33 = t359;
    *(uint8_t*)0x7fff001fee32 = t360;
    *(uint8_t*)0x7fff001fee31 = t361;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14164e6fd: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1d16c0c126437562;

    // 0x14164e704: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2827;

    // 0x14164e715: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3724b1d56da3650a;

    // 0x14164e71c: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2857;

    // 0x14164e72a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3724b1d56da36509;

    // 0x14164e730: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14164e79a: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = t383;
    *(uint8_t*)0x7fff001feca6 = t384;
    *(uint8_t*)0x7fff001feca5 = t385;
    *(uint8_t*)0x7fff001feca4 = t386;
    *(uint8_t*)0x7fff001feca3 = t387;
    *(uint8_t*)0x7fff001feca2 = t388;
    *(uint8_t*)0x7fff001feca1 = t389;
    *(uint64_t*)0x7fff001feca0 = v2981;

    // 0x14164e7a5: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0xa;
    *(uint8_t*)0x7fff001fed6e = 0xd2;
    *(uint8_t*)0x7fff001fed6d = 0x8f;
    *(uint8_t*)0x7fff001fed6c = 0xdc;
    *(uint8_t*)0x7fff001fed6b = 0xc4;
    *(uint8_t*)0x7fff001fed6a = 0x68;
    *(uint8_t*)0x7fff001fed69 = 0x6b;
    *(uint64_t*)0x7fff001fed68 = v3000;

    // 0x14164e7b1: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t390;
    *(uint8_t*)0x7fff001fedd6 = t391;
    *(uint8_t*)0x7fff001fedd5 = t392;
    *(uint8_t*)0x7fff001fedd4 = t393;
    *(uint8_t*)0x7fff001fedd3 = t394;
    *(uint8_t*)0x7fff001fedd2 = t395;
    *(uint8_t*)0x7fff001fedd1 = t396;
    *(uint64_t*)0x7fff001fedd0 = v3013;

    // 0x14164e7ba: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3026;

    // 0x14164e7c6: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3039;

    // 0x14164e7d2: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t397;
    *(uint8_t*)0x7fff001fecd6 = t398;
    *(uint8_t*)0x7fff001fecd5 = t399;
    *(uint8_t*)0x7fff001fecd4 = t400;
    *(uint8_t*)0x7fff001fecd3 = t401;
    *(uint8_t*)0x7fff001fecd2 = t402;
    *(uint8_t*)0x7fff001fecd1 = t403;
    *(uint64_t*)0x7fff001fecd0 = v3052;

    // 0x14164e7de: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t404;
    *(uint8_t*)0x7fff001fed9e = t405;
    *(uint8_t*)0x7fff001fed9d = t406;
    *(uint8_t*)0x7fff001fed9c = t407;
    *(uint8_t*)0x7fff001fed9b = t408;
    *(uint8_t*)0x7fff001fed9a = t409;
    *(uint8_t*)0x7fff001fed99 = t410;
    *(uint64_t*)0x7fff001fed98 = v3065;

    // 0x14164e7ea: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3078;

    // 0x14164e7f6: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3091;

    // 0x14164e805: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t411;
    *(uint8_t*)0x7fff001fed86 = t412;
    *(uint8_t*)0x7fff001fed85 = t413;
    *(uint8_t*)0x7fff001fed84 = t414;
    *(uint8_t*)0x7fff001fed83 = t415;
    *(uint8_t*)0x7fff001fed82 = t416;
    *(uint8_t*)0x7fff001fed81 = t417;
    *(uint64_t*)0x7fff001fed80 = v3104;

    // 0x14164e814: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3117;

    // 0x14164e823: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = t418;
    *(uint8_t*)0x7fff001fecb6 = t419;
    *(uint8_t*)0x7fff001fecb5 = t420;
    *(uint8_t*)0x7fff001fecb4 = t421;
    *(uint8_t*)0x7fff001fecb3 = t422;
    *(uint8_t*)0x7fff001fecb2 = t423;
    *(uint8_t*)0x7fff001fecb1 = t424;
    *(uint64_t*)0x7fff001fecb0 = v3130;

    // 0x14164e832: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3143;

    // 0x14164e83e: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t425;
    *(uint8_t*)0x7fff001fed76 = t426;
    *(uint8_t*)0x7fff001fed75 = t427;
    *(uint8_t*)0x7fff001fed74 = t428;
    *(uint8_t*)0x7fff001fed73 = t429;
    *(uint8_t*)0x7fff001fed72 = t430;
    *(uint8_t*)0x7fff001fed71 = t431;
    *(uint64_t*)0x7fff001fed70 = v3156;

    // 0x14164e84d: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t432;
    *(uint8_t*)0x7fff001fed7e = t433;
    *(uint8_t*)0x7fff001fed7d = t434;
    *(uint8_t*)0x7fff001fed7c = t435;
    *(uint8_t*)0x7fff001fed7b = t436;
    *(uint8_t*)0x7fff001fed7a = t437;
    *(uint8_t*)0x7fff001fed79 = t438;
    *(uint64_t*)0x7fff001fed78 = v3169;

    // 0x14164e85c: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3182;

    // 0x14164e86b: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3195;

    // 0x14164e87a: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = t439;
    *(uint8_t*)0x7fff001fec8e = t440;
    *(uint8_t*)0x7fff001fec8d = t441;
    *(uint8_t*)0x7fff001fec8c = t442;
    *(uint8_t*)0x7fff001fec8b = t443;
    *(uint8_t*)0x7fff001fec8a = t444;
    *(uint8_t*)0x7fff001fec89 = t445;
    *(uint64_t*)0x7fff001fec88 = v3208;

    // 0x14164e889: mov qword ptr [rbp - 0x1b8], r10
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3221;

    // 0x14164e898: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3234;

    // 0x14164e9ec: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v3370;

    // 0x14164e9f3: mov qword ptr [rbp - 0x188], r10
    *(uint8_t*)0x7fff001fecaf = 0x1e;
    *(uint8_t*)0x7fff001fecae = 0x8c;
    *(uint8_t*)0x7fff001fecad = 0x36;
    *(uint8_t*)0x7fff001fecac = 0x22;
    *(uint8_t*)0x7fff001fecab = 0x2a;
    *(uint8_t*)0x7fff001fecaa = 0x80;
    *(uint8_t*)0x7fff001feca9 = 0xac;
    *(uint64_t*)0x7fff001feca8 = v3602;

    // 0x14164ea01: movdqu xmmword ptr [r9 + r10], xmm1
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x14164ea52: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x93;
    *(uint8_t*)0x7fff001fed96 = 0x51;
    *(uint8_t*)0x7fff001fed95 = 0x3a;
    *(uint8_t*)0x7fff001fed94 = 0xf6;
    *(uint32_t*)0x7fff001fed94 = 0x93513af6;

    // 0x14164ea72: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x4fa58a2ad56b7528;

    // 0x14164ea75: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0xb6;
    *(uint8_t*)0x7fff001fede6 = 0x16;
    *(uint8_t*)0x7fff001fede5 = 0x88;
    *(uint8_t*)0x7fff001fede4 = 0xed;
    *(uint8_t*)0x7fff001fede3 = 0x6c;
    *(uint8_t*)0x7fff001fede2 = 0xae;
    *(uint8_t*)0x7fff001fede1 = 0x78;
    *(uint64_t*)0x7fff001fede0 = v2808;

    // 0x14164ea7d: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3784;

    // 0x14164ea8b: mov word ptr [rdx + rdi], si
    *(uint16_t*)0x7fff001fed50 = 0x3af6;

    // 0x14164eb0c: mov ebx, r8d
    *(bytes<0>*)<sym> = t446;

    // 0x14164eb0f: and ebx, 0x7ffffc
    *(bytes<0>*)<sym> = t447;

    // 0x14164eb15: lea edi, [rdx + r8]
    *(bytes<0>*)<sym> = t448;

    // 0x14164eb19: and edi, ecx
    *(bytes<0>*)<sym> = t449;

    // 0x14164eb2f: mov r10d, esi
    *(bytes<0>*)<sym> = t450;

    // 0x14164eb32: and r10d, ecx
    *(bytes<0>*)<sym> = t451;

    // 0x14164eb35: mov dword ptr [rbp - 0x38], r10d
    *(uint8_t*)0x7fff001fedfb = t452;
    *(uint8_t*)0x7fff001fedfa = t453;
    *(uint8_t*)0x7fff001fedf9 = t454;
    *(uint32_t*)0x7fff001fedf8 = v3994;

    // 0x14164eb3c: cmp r9d, edi
    *(bytes<0>*)<sym> = t455;

    // 0x14164eb43: lea r15d, [r10 + rsi]
    *(bytes<0>*)<sym> = t456;

    // 0x14164eb4a: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x14164eb5b: and r12d, ecx
    *(bytes<0>*)<sym> = t457;

    // 0x14164eb6c: add r14d, r9d
    *(bytes<0>*)<sym> = t458;

    // 0x14164eb72: cmp r11d, r12d
    *(bytes<0>*)<sym> = t459;

    // 0x14164eb7c: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = t457;

    // 0x14164eb87: and r11d, r10d
    *(bytes<0>*)<sym> = t460;

    // 0x14164eb8a: or r11d, r13d
    *(bytes<0>*)<sym> = t461;

    // 0x14164eb8d: add r11d, r14d
    *(bytes<0>*)<sym> = t462;

    // 0x14164ebaa: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x3a;
    *(uint64_t*)0x7fff001fecb8 = v3923;

    // 0x14164ebdb: cmp r14, r13
    *(bytes<0>*)<sym> = 0x3af6;

    // 0x14164ec7f: lea r12d, [rax + r8]
    *(bytes<0>*)<sym> = t463;

    // 0x14164ec83: and r12d, ecx
    *(bytes<0>*)<sym> = t464;

    // 0x14164ec8c: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3a;
    *(uint64_t*)0x7fff001fecf0 = v4449;

    // 0x14164ec99: cmp ebx, r12d
    *(bytes<0>*)<sym> = t465;

    // 0x14164ec9f: add edi, eax
    *(bytes<0>*)<sym> = t466;

    // 0x14164eca1: add esi, edi
    *(bytes<0>*)<sym> = t467;

    // 0x14164eca3: and ecx, esi
    *(bytes<0>*)<sym> = t468;

    // 0x14164ecb3: add esi, r9d
    *(bytes<0>*)<sym> = t458;

    // 0x14164ecb8: cmp dword ptr [rbp - 0x38], ecx
    *(bytes<0>*)<sym> = t469;

    // 0x14164ecc0: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t470;

    // 0x14164ecc9: and ecx, eax
    *(bytes<0>*)<sym> = t471;

    // 0x14164eccb: or ecx, ebx
    *(bytes<0>*)<sym> = t472;

    // 0x14164eccd: add ecx, esi
    *(bytes<0>*)<sym> = t473;

    // 0x14164ece3: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t474;
    *(uint8_t*)0x7fff001fedfe = t475;
    *(uint8_t*)0x7fff001fedfd = t476;
    *(uint8_t*)0x7fff001fedfc = t477;
    *(uint8_t*)0x7fff001fedfb = t478;
    *(uint8_t*)0x7fff001fedfa = t479;
    *(uint8_t*)0x7fff001fedf9 = t480;
    *(uint64_t*)0x7fff001fedf8 = v4633;

    // 0x14164ed36: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v4729;

    // 0x14164ed58: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v4720;

    // 0x14164eda9: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v4988;

    // 0x14164ede7: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t481;
    *(uint8_t*)0x7fff001fedce = t482;
    *(uint8_t*)0x7fff001fedcd = t483;
    *(uint8_t*)0x7fff001fedcc = t484;
    *(uint8_t*)0x7fff001fedcb = t485;
    *(uint8_t*)0x7fff001fedca = t486;
    *(uint8_t*)0x7fff001fedc9 = t487;
    *(uint64_t*)0x7fff001fedc8 = v5096;

    // 0x14164edfa: mov dword ptr [rbp - 0x90], edx
    *(uint32_t*)0x7fff001feda0 = 0xaf6;

    // 0x14164ee0f: mov dword ptr [rbp - 0x58], esi
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x14164ee15: cmp ax, dx
    *(bytes<0>*)<sym> = 0xf50a;

    // 0x14164ee55: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5185;

    // 0x14164ee92: cmp r14w, word ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164eec0: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3a;
    *(uint64_t*)0x7fff001fed88 = v4907;

    // 0x14164eed6: cmp word ptr [rbp - 0x58], r12w
    *(bytes<0>*)<sym> = 0xfffd;

    // 0x14164eedf: test ebx, 0xfff
    *(bytes<0>*)<sym> = 0x3;

    // 0x14164eeee: cmp r9w, r12w
    *(bytes<0>*)<sym> = 0xffc;

    // 0x14164eef5: test eax, 0xfff
    *(bytes<0>*)<sym> = 0x4;

    // 0x14164ef1e: mov dword ptr [rbp - 0x30], r15d
    *(uint32_t*)0x7fff001fee00 = 0xfffffaf6;

    // 0x14164ef9a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5767;

    // 0x14164effe: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v5881;

    // 0x14164f053: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164f05a: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x163e27b;

    // 0x14164f092: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164f0a0: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164f0b1: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x1ae63a3;

    // 0x14164f13f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6362;

    // 0x14164f17e: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164f1ba: cmp r10, r9
    *(bytes<0>*)<sym> = v6340;

    // 0x14164f1c0: cmp rcx, r9
    *(bytes<0>*)<sym> = v6386;

    // 0x14164f1e3: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x47c8ba93;

    // 0x14164f20e: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164f21b: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164f224: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x68e7dcf5;

    // 0x14164f24e: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0xb4;
    *(uint8_t*)0x7fff001fed06 = 0x73;
    *(uint8_t*)0x7fff001fed05 = 0xee;
    *(uint8_t*)0x7fff001fed04 = 0x7a;
    *(uint8_t*)0x7fff001fed03 = 0xc7;
    *(uint8_t*)0x7fff001fed02 = 0xc8;
    *(uint8_t*)0x7fff001fed01 = 0xba;
    *(uint64_t*)0x7fff001fed00 = v6812;

    // 0x14164f258: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = 0xf;
    *(uint8_t*)0x7fff001fed0e = 0x7b;
    *(uint8_t*)0x7fff001fed0d = 0x5c;
    *(uint8_t*)0x7fff001fed0c = 0xc7;
    *(uint8_t*)0x7fff001fed0b = 0x47;
    *(uint8_t*)0x7fff001fed0a = 0x63;
    *(uint8_t*)0x7fff001fed09 = 0xe2;
    *(uint64_t*)0x7fff001fed08 = v6245;

    // 0x14164f2ac: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v6913;

    // 0x14164f315: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t488;
    *(uint8_t*)0x7fff001feda6 = t489;
    *(uint8_t*)0x7fff001feda5 = t490;
    *(uint8_t*)0x7fff001feda4 = t491;
    *(uint8_t*)0x7fff001feda3 = t492;
    *(uint8_t*)0x7fff001feda2 = t493;
    *(uint8_t*)0x7fff001feda1 = t494;
    *(uint64_t*)0x7fff001feda0 = v7047;

    // 0x14164f33e: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7098;

    // 0x14164f355: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t495;
    *(uint8_t*)0x7fff001fedb6 = t496;
    *(uint8_t*)0x7fff001fedb5 = t497;
    *(uint8_t*)0x7fff001fedb4 = t498;
    *(uint8_t*)0x7fff001fedb3 = t499;
    *(uint8_t*)0x7fff001fedb2 = t500;
    *(uint8_t*)0x7fff001fedb1 = t501;
    *(uint64_t*)0x7fff001fedb0 = v6947;

    // 0x14164f38d: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7198;

    // 0x14164f3d5: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7290;

    // 0x14164f41e: mov dword ptr [rcx + rax], ebx
    *(uint8_t*)0x7fff001fed53 = 0xff;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xfa;
    *(uint32_t*)0x7fff001fed50 = 0xfffffaf6;

    // 0x14164f4cb: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x6d;
    *(uint8_t*)0x7fff001fed3e = 0x52;
    *(uint8_t*)0x7fff001fed3d = 0xff;
    *(uint8_t*)0x7fff001fed3c = 0xfb;
    *(uint8_t*)0x7fff001fed3b = 0xff;
    *(uint8_t*)0x7fff001fed3a = 0xb7;
    *(uint8_t*)0x7fff001fed39 = 0x29;
    *(uint64_t*)0x7fff001fed38 = v7561;

    // 0x14164f4ee: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7615;

    // 0x14164f529: and r8d, edx
    *(bytes<0>*)<sym> = t502;

    // 0x14164f52c: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t503;
    *(uint8_t*)0x7fff001fee0e = t504;
    *(uint8_t*)0x7fff001fee0d = t505;
    *(uint8_t*)0x7fff001fee0c = t506;
    *(uint8_t*)0x7fff001fee0b = t507;
    *(uint8_t*)0x7fff001fee0a = t508;
    *(uint8_t*)0x7fff001fee09 = t509;
    *(uint64_t*)0x7fff001fee08 = v7687;

    // 0x14164f603: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7936;

    // 0x14164f64a: and ebx, eax
    *(bytes<0>*)<sym> = t510;

    // 0x14164f64c: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t511;
    *(uint8_t*)0x7fff001fedce = t512;
    *(uint8_t*)0x7fff001fedcd = t513;
    *(uint8_t*)0x7fff001fedcc = t514;
    *(uint8_t*)0x7fff001fedcb = t515;
    *(uint8_t*)0x7fff001fedca = t516;
    *(uint8_t*)0x7fff001fedc9 = t517;
    *(uint64_t*)0x7fff001fedc8 = v8027;

    // 0x14164f65a: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t518;
    *(uint8_t*)0x7fff001fed16 = t519;
    *(uint8_t*)0x7fff001fed15 = t520;
    *(uint8_t*)0x7fff001fed14 = t521;
    *(uint8_t*)0x7fff001fed13 = t522;
    *(uint8_t*)0x7fff001fed12 = t523;
    *(uint8_t*)0x7fff001fed11 = t524;
    *(uint64_t*)0x7fff001fed10 = v8056;

    // 0x14164f744: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8324;

    // 0x14164f74f: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x8f;
    *(uint8_t*)0x7fff001fed46 = 0xb5;
    *(uint8_t*)0x7fff001fed45 = 0xfc;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0xfc;
    *(uint8_t*)0x7fff001fed42 = 0xeb;
    *(uint8_t*)0x7fff001fed41 = 0x78;
    *(uint64_t*)0x7fff001fed40 = v8341;

    // 0x14164f79b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x2a;
    *(uint8_t*)0x7fff001fed4e = 0x50;
    *(uint8_t*)0x7fff001fed4d = 0x42;
    *(uint8_t*)0x7fff001fed4c = 0x7;
    *(uint8_t*)0x7fff001fed4b = 0xc3;
    *(uint8_t*)0x7fff001fed4a = 0x2;
    *(uint8_t*)0x7fff001fed49 = 0xeb;
    *(uint64_t*)0x7fff001fed48 = v8435;

    // 0x14164f7d0: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8497;

    // 0x14164f874: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8704;

    // 0x14164f88e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6b78e082ce6e2ac7;

    // 0x14164f894: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8753;

    // 0x14164f8cc: mov qword ptr [rdi + rcx], rbx
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v8810;

    // 0x14164f8e4: cmp r12, rax
    *(bytes<0>*)<sym> = 0x210fff772874f5a1;

    // 0x14164f8eb: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14164f937: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2e4888d182318989;

    // 0x14164f96a: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x2a;
    *(uint8_t*)0x7fff001fedbe = 0x63;
    *(uint8_t*)0x7fff001fedbd = 0x22;
    *(uint8_t*)0x7fff001fedbc = 0xc;
    *(uint8_t*)0x7fff001fedbb = 0xbd;
    *(uint8_t*)0x7fff001fedba = 0x96;
    *(uint8_t*)0x7fff001fedb9 = 0xab;
    *(uint64_t*)0x7fff001fedb8 = v9001;

    // 0x14164f9c1: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t525;
    *(uint8_t*)0x7fff001fedf6 = t526;
    *(uint8_t*)0x7fff001fedf5 = t527;
    *(uint8_t*)0x7fff001fedf4 = t528;
    *(uint8_t*)0x7fff001fedf3 = t529;
    *(uint8_t*)0x7fff001fedf2 = t530;
    *(uint8_t*)0x7fff001fedf1 = t531;
    *(uint64_t*)0x7fff001fedf0 = v9118;

    // 0x14164fa3e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t532;
    *(uint8_t*)0x7fff001fee16 = t533;
    *(uint8_t*)0x7fff001fee15 = t534;
    *(uint8_t*)0x7fff001fee14 = t535;
    *(uint8_t*)0x7fff001fee13 = t536;
    *(uint8_t*)0x7fff001fee12 = t537;
    *(uint8_t*)0x7fff001fee11 = t538;
    *(uint64_t*)0x7fff001fee10 = v9257;

    // 0x14164fa5f: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0xd4;
    *(uint8_t*)0x7fff001fedb6 = 0x89;
    *(uint8_t*)0x7fff001fedb5 = 0x73;
    *(uint8_t*)0x7fff001fedb4 = 0xcb;
    *(uint8_t*)0x7fff001fedb3 = 0x60;
    *(uint8_t*)0x7fff001fedb2 = 0x1e;
    *(uint8_t*)0x7fff001fedb1 = 0xe2;
    *(uint64_t*)0x7fff001fedb0 = v9304;

    // 0x14164fa73: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0xe1;
    *(uint8_t*)0x7fff001fedd6 = 0x6c;
    *(uint8_t*)0x7fff001fedd5 = 0xca;
    *(uint8_t*)0x7fff001fedd4 = 0x94;
    *(uint8_t*)0x7fff001fedd3 = 0x2a;
    *(uint8_t*)0x7fff001fedd2 = 0x80;
    *(uint8_t*)0x7fff001fedd1 = 0xae;
    *(uint64_t*)0x7fff001fedd0 = v9332;

    // 0x14164faac: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9426;

    // 0x14164fad5: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9065;

    // 0x14164fb38: mov qword ptr [rbx], rax
    *(uint8_t*)0x7fff001fee47 = t539;
    *(uint8_t*)0x7fff001fee46 = t540;
    *(uint8_t*)0x7fff001fee45 = t541;
    *(uint8_t*)0x7fff001fee44 = t542;
    *(uint8_t*)0x7fff001fee43 = t543;
    *(uint8_t*)0x7fff001fee42 = t544;
    *(uint8_t*)0x7fff001fee41 = t545;
    *(uint64_t*)0x7fff001fee40 = v9605;

    // 0x14164fb3b: mov qword ptr [rbx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t546;
    *(uint8_t*)0x7fff001fee4e = t547;
    *(uint8_t*)0x7fff001fee4d = t548;
    *(uint8_t*)0x7fff001fee4c = t549;
    *(uint8_t*)0x7fff001fee4b = t550;
    *(uint8_t*)0x7fff001fee4a = t551;
    *(uint8_t*)0x7fff001fee49 = t552;
    *(uint64_t*)0x7fff001fee48 = v9517;

    // 0x14164fb6c: mov qword ptr [rbx + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v9695;

    // 0x14164fb70: mov qword ptr [rbx + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9687;

    // 0x14164fbac: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t553;
    *(uint8_t*)0x7fff001fee76 = t554;
    *(uint8_t*)0x7fff001fee75 = t555;
    *(uint8_t*)0x7fff001fee74 = t556;
    *(uint8_t*)0x7fff001fee73 = t557;
    *(uint8_t*)0x7fff001fee72 = t558;
    *(uint8_t*)0x7fff001fee71 = t559;
    *(uint64_t*)0x7fff001fee70 = v9781;

    // 0x14164fbd3: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9660;

    // 0x14164fbed: mov qword ptr [rbx + 0x60], rdx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v9865;

    // 0x14164fbf1: mov qword ptr [rbx + 0x58], rax
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v9857;

    // 0x14164fc1c: mov qword ptr [rbx + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t560;
    *(uint8_t*)0x7fff001feece = t561;
    *(uint8_t*)0x7fff001feecd = t562;
    *(uint8_t*)0x7fff001feecc = t563;
    *(uint8_t*)0x7fff001feecb = t564;
    *(uint8_t*)0x7fff001feeca = t565;
    *(uint8_t*)0x7fff001feec9 = t566;
    *(uint64_t*)0x7fff001feec8 = v9929;

    // 0x14164fc3e: cmp qword ptr [rbp - 0xf8], 0
    *(bytes<0>*)<sym> = v7561;

    // 0x14164fcf5: mov qword ptr [rbx + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t567;
    *(uint8_t*)0x7fff001fef2e = t568;
    *(uint8_t*)0x7fff001fef2d = t569;
    *(uint8_t*)0x7fff001fef2c = t570;
    *(uint8_t*)0x7fff001fef2b = t571;
    *(uint8_t*)0x7fff001fef2a = t572;
    *(uint8_t*)0x7fff001fef29 = t573;
    *(uint64_t*)0x7fff001fef28 = v10136;

    // 0x14164fd18: mov ecx, r13d
    *(bytes<0>*)<sym> = t574;

    // 0x14164fd2f: mov ecx, r13d
    *(bytes<0>*)<sym> = t574;

    // 0x14164fd40: mov ecx, r13d
    *(bytes<0>*)<sym> = t574;

    // 0x14164fd5f: mov ecx, r13d
    *(bytes<0>*)<sym> = t574;

    // 0x14164fde3: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t575;
    *(uint8_t*)0x7fff001fef36 = t576;
    *(uint8_t*)0x7fff001fef35 = t577;
    *(uint8_t*)0x7fff001fef34 = t578;
    *(uint8_t*)0x7fff001fef33 = t579;
    *(uint8_t*)0x7fff001fef32 = t580;
    *(uint8_t*)0x7fff001fef31 = t581;
    *(uint64_t*)0x7fff001fef30 = v10534;

    // 0x14164fe11: mov qword ptr [rbx + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t582;
    *(uint8_t*)0x7fff001fef46 = t583;
    *(uint8_t*)0x7fff001fef45 = t584;
    *(uint8_t*)0x7fff001fef44 = t585;
    *(uint8_t*)0x7fff001fef43 = t586;
    *(uint8_t*)0x7fff001fef42 = t587;
    *(uint8_t*)0x7fff001fef41 = t588;
    *(uint64_t*)0x7fff001fef40 = v10587;

    // 0x14164fe2a: mov qword ptr [rbx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t589;
    *(uint8_t*)0x7fff001fef96 = t590;
    *(uint8_t*)0x7fff001fef95 = t591;
    *(uint8_t*)0x7fff001fef94 = t592;
    *(uint8_t*)0x7fff001fef93 = t593;
    *(uint8_t*)0x7fff001fef92 = t594;
    *(uint8_t*)0x7fff001fef91 = t595;
    *(uint64_t*)0x7fff001fef90 = v10612;

    // 0x14164feb0: mov qword ptr [rbx + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t596;
    *(uint8_t*)0x7fff001fef9e = t597;
    *(uint8_t*)0x7fff001fef9d = t598;
    *(uint8_t*)0x7fff001fef9c = t599;
    *(uint8_t*)0x7fff001fef9b = t600;
    *(uint8_t*)0x7fff001fef9a = t601;
    *(uint8_t*)0x7fff001fef99 = t602;
    *(uint64_t*)0x7fff001fef98 = v10757;

    // 0x14164fef4: mov qword ptr [rbx + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v10832;

    // 0x14164fefb: mov qword ptr [rbx + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v10824;

    // 0x14164ff1a: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t603;
    *(uint8_t*)0x7fff001fefb6 = t604;
    *(uint8_t*)0x7fff001fefb5 = t605;
    *(uint8_t*)0x7fff001fefb4 = t606;
    *(uint8_t*)0x7fff001fefb3 = t607;
    *(uint8_t*)0x7fff001fefb2 = t608;
    *(uint8_t*)0x7fff001fefb1 = t609;
    *(uint64_t*)0x7fff001fefb0 = v10878;

    // 0x14164ff5a: mov qword ptr [rbx + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v10951;

    // 0x14164ff61: mov qword ptr [rbx + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v10943;

    // 0x14164ffdb: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t610;
    *(uint8_t*)0x7fff001fefde = t611;
    *(uint8_t*)0x7fff001fefdd = t612;
    *(uint8_t*)0x7fff001fefdc = t613;
    *(uint8_t*)0x7fff001fefdb = t614;
    *(uint8_t*)0x7fff001fefda = t615;
    *(uint8_t*)0x7fff001fefd9 = t616;
    *(uint64_t*)0x7fff001fefd8 = v11083;

    // 0x14046c8e6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xc8;
    *(uint64_t*)0x7fff001fee38 = 0x14046c8eb;

    // 0x14046c8f3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xc8;
    *(uint64_t*)0x7fff001feff8 = 0x14046c8f7;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t617;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t617;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t618;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t618;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t619;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t619;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t620;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t620;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t621;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t621;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t622;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t622;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t623;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t623;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t624;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t624;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t625;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t625;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t626;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t626;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t627;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t627;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t628;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t628;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t629;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t629;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t630;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t630;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t631;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t631;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t632;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t632;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t633;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t633;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t634;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t634;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t635;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t635;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t636;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t636;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t637;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t637;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t638;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t638;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t639;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t639;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t640;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t640;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t641;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t641;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t642;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t642;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t643;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t643;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t644;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t644;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t645;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t645;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t646;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t646;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t647;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t647;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t648;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t648;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t649;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t649;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t650;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t650;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t651;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t651;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t652;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t652;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t653;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t653;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t654;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t654;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t655;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t655;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t656;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t656;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t657;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t657;
```
