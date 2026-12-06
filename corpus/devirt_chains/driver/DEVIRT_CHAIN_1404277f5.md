# Devirtualized pseudocode — chain driver_1404277f5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404277f5` |
| seed | `0x444e9e121e599586` |
| insns_emulated | `3748` |
| expected_insns | `1035` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xacb141101a6bce0c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1023 |
| raw mem_writes | 6555 |
| stmts after lifting | 2486 |
| constant-only writes before fold | 1124 |
| constant-only writes after fold  | 1124 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 640 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0xb8bf5c6d055c350d
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0xacb141101a6bce0e
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2844)
    t2 = (v3280 - v2941)
    t3 = (v3282 + v3273)
    t4 = (v3311 + v3303)
    t5 = zext<?>(v3330)
    t6 = (v3371 * v3331)
    t7 = (v3387 - v3373)
    t8 = (v3403 + v3373)
    t9 = (v3413 + v3421)
   t10 = (v3463 * v3377)
   t11 = (v3471 + v3446)
   t12 = (v3379 - v3486)
   t13 = (v3494 + v3461)
   t14 = (v3603 * v3377)
   t15 = (v3611 + v3576)
   t16 = (v3634 - v3615)
   t17 = (v3651 - v3615)
   t18 = (v3668 - v3615)
   t19 = (v3615 + v3583)
   t20 = (v3583 - v3486)
   t21 = (v3691 - v3411)
   t22 = (v3699 + v3625)
   t23 = (v3707 - v3535)
   t24 = (v3723 + v3715)
   t25 = (v3502 - v3535)
   t26 = (v3486 + v3411)
   t27 = (v3741 + v3535)
   t28 = (v3815 + v3641)
   t29 = (v3658 - v3825)
   t30 = (v3837 + v3829)
   t31 = (v3675 - v3825)
   t32 = (v3878 + v3870)
   t33 = (v3683 + v3825)
   t34 = (v4016 - v4008)
   t35 = (v4034 + v4026)
   t36 = (v4072 ^ v4068)
   t37 = (v4074 * v4068)
   t38 = (v4085 >> 0x3c)
   t39 = (v4094 >> 0x20)
   t40 = (v4096 >> (zext<64>(extract<7:0>(v4087)) & 0x3f))
   t41 = (v4103 ^ v4081)
   t42 = (v4129 * v4068)
   t43 = (v4142 ^ v4140)
   t44 = (v4144 * v4140)
   t45 = (v4155 >> 0x3c)
   t46 = (v4164 >> 0x20)
   t47 = (v4166 >> (zext<64>(extract<7:0>(v4157)) & 0x3f))
   t48 = (v4173 ^ v4151)
   t49 = (v4180 * v4140)
   t50 = (v4217 * v4213)
   t51 = (v4223 + v4219)
   t52 = (v4219 - v4246)
   t53 = (v4187 ^ v4136)
   t54 = (v4287 + v4261)
   t55 = (v4289 + v4280)
   t56 = (v4309 ^ v4307)
   t57 = (v4311 * v4307)
   t58 = (v4322 >> 0x3c)
   t59 = (v4331 >> 0x20)
   t60 = (v4333 >> (zext<64>(extract<7:0>(v4324)) & 0x3f))
   t61 = (v4340 ^ v4318)
   t62 = (v4347 * v4307)
   t63 = (v4354 ^ v4136)
   t64 = (v4365 ^ v4358)
   t65 = (v4376 ^ v4374)
   t66 = (v4378 * v4374)
   t67 = (v4389 >> 0x3c)
   t68 = (v4398 >> 0x20)
   t69 = (v4400 >> (zext<64>(extract<7:0>(v4391)) & 0x3f))
   t70 = (v4407 ^ v4385)
   t71 = (v4414 * v4374)
   t72 = (v4421 ^ v4136)
   t73 = (v4432 ^ v4425)
   t74 = (v4445 * v4215)
   t75 = (v4434 | v4367)
   t76 = concat(extract<63:8>(v4215), ((v4456 == 1) ? 0x1 : 0x0))
   t77 = (v4462 ^ v4460)
   t78 = (v4464 * v4460)
   t79 = (v4475 >> 0x3c)
   t80 = (v4484 >> 0x20)
   t81 = (v4486 >> (zext<64>(extract<7:0>(v4477)) & 0x3f))
   t82 = concat(extract<63:8>(v4215), (((v4456 == 1) ? 0x1 : 0x0) & 0x1))
   t83 = (v4493 ^ v4471)
   t84 = (v4524 * v4460)
   t85 = (v4531 ^ v4136)
   t86 = concat(0x0, ((v4550 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v4557)
   t88 = zext<?>(v4560)
   t89 = (v4305 * v4568)
   t90 = (v4868 - v4842)
   t91 = (v4878 + v4870)
   t92 = (v4888 + v4994)
   t93 = (v5035 + v5027)
   t94 = (v5110 + v5062)
   t95 = (v5466 + v4888)
   t96 = (v5505 + v5497)
   t97 = (v4447 + v2792)
   t98 = (v5515 + v4246)
   t99 = (v5523 + v4842)
  t100 = (v5555 + v5547)
  t101 = (v5595 >> 0xa)
  t102 = (v5640 - v5597)
  t103 = (v5650 * v5652)
  t104 = (v5597 + v5654)
  t105 = (v5666 - v5658)
  t106 = (v5654 + v5678)
  t107 = (v5642 - v5682)
  t108 = (v5698 * v5702)
  t109 = (v5708 - v5658)
  t110 = (v5710 - v5678)
  t111 = (v5718 - v5704)
  t112 = (v5658 + v5678)
  t113 = (v5740 + v5742)
  t114 = (v5700 - v5742)
  t115 = (v5760 - v5658)
  t116 = (v5762 - v5678)
  t117 = (v5770 - v5704)
  t118 = (v5861 - v5863)
  t119 = (v5873 * v5652)
  t120 = (v5881 - v5863)
  t121 = (v5863 + v5875)
  t122 = (v5883 - v5875)
  t123 = (v5865 - v5875)
  t124 = (v5891 + v5915)
  t125 = (v5907 - v5915)
  t126 = (v5927 * v5951)
  t127 = (v5960 + v5919)
  t128 = zext<?>(v5985)
  t129 = zext<?>(v5988)
  t130 = (v5996 >> 0x1f)
  t131 = zext<?>(v6007)
  t132 = zext<?>(v6010)
  t133 = zext<?>(v6018)
  t134 = zext<?>(v6021)
  t135 = concat(0x0, ((v6042 == 0) ? 0x1 : 0x0))
  t136 = concat(0x0, (((~(v6055) & ~(v6059)) == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v6063)
  t138 = zext<?>(v6072)
  t139 = zext<?>(v6077)
  t140 = zext<?>(v6085)
  t141 = zext<?>(v6094)
  t142 = zext<?>(v6103)
  t143 = (v6095 << 0x1f)
  t144 = zext<?>(v6118)
  t145 = (v6119 | v6111)
  t146 = concat(0x1ff, ((v6135 == 1) ? 0x1 : 0x0))
  t147 = concat(extract<63:8>(v6064), ((v6148 == 1) ? 0x1 : 0x0))
  t148 = concat(0x0, (((v6042 == 0) ? 0x1 : 0x0) & ((v6148 == 1) ? 0x1 : 0x0)))
  t149 = concat(0x0, ((((v6042 == 0) ? 0x1 : 0x0) & ((v6148 == 1) ? 0x1 : 0x0)) | ((v6135 == 1) ? 0x1 : 0x0)))
  t150 = zext<?>(v6166)
  t151 = zext<?>(v6175)
  t152 = concat(extract<63:8>(v6176), ((v6189 == 1) ? 0x1 : 0x0))
  t153 = concat(0x0, ((((~(v6055) & ~(v6059)) == 1) ? 0x1 : 0x0) & ((v6189 == 1) ? 0x1 : 0x0)))
  t154 = concat(extract<63:8>(v6176), (((~(v6202) & ~(v6206)) == 1) ? 0x1 : 0x0))
  t155 = concat(extract<63:8>(v6176), ((((~(v6202) & ~(v6206)) == 1) ? 0x1 : 0x0) | ((((~(v6055) & ~(v6059)) == 1) ? 0x1 : 0x0) & ((v6189 == 1) ? 0x1 : 0x0))))
  t156 = (v6217 & v6126)
  t157 = concat(0x0, (((((v6042 == 0) ? 0x1 : 0x0) & ((v6148 == 1) ? 0x1 : 0x0)) | ((v6135 == 1) ? 0x1 : 0x0)) - ((((~(v6202) & ~(v6206)) == 1) ? 0x1 : 0x0) | ((((~(v6055) & ~(v6059)) == 1) ? 0x1 : 0x0) & ((v6189 == 1) ? 0x1 : 0x0)))))
  t158 = zext<?>(v6235)
  t159 = (v6236 << 0x3e)
  t160 = (v6219 | v6238)
  t161 = (v6252 - v6245)
  t162 = (v6262 * v5879)
  t163 = (v6270 - v6245)
  t164 = (v6245 + v6264)
  t165 = (v6272 - v6264)
  t166 = (v6254 - v6264)
  t167 = (v6280 + v6306)
  t168 = (v6296 - v6306)
  t169 = (v6318 * v5951)
  t170 = (v6326 + v6310)
  t171 = (v6515 * v6268)
  t172 = concat(extract<63:8>(v6521), (extract<7:0>(v3330) ^ 0x1))
  t173 = zext<?>(v6531)
  t174 = (v6532 | v6304)
  t175 = (v6534 | v5958)
  t176 = (v6555 * v6268)
  t177 = (v6563 * v6561)
  t178 = (v6565 + v6517)
  t179 = (v6557 * v6513)
  t180 = (v6581 * v6268)
  t181 = (v6268 * v6561)
  t182 = (v6583 + v6577)
  t183 = (v6587 + v6577)
  t184 = (v6721 * v6711)
  t185 = (v6695 + v6723)
  t186 = (v6713 - v6723)
  t187 = (v6711 - v6723)
  t188 = (v6796 - v6787)
  t189 = (v6806 + v6798)
  t190 = (v6816 | v6304)
  t191 = (v6841 | v5958)
  t192 = (v6848 * v6808)
  t193 = (v6861 + v6855)
  t194 = (v6890 * v6892)
  t195 = (v6548 * v6892)
  t196 = (v6904 * v6902)
  t197 = (v6906 + v6894)
  t198 = (v6898 * v6888)
  t199 = (v6922 * v6892)
  t200 = (v6892 * v6902)
  t201 = (v6924 + v6918)
  t202 = (v6928 + v6918)
  t203 = (v7082 - v7084)
  t204 = (v7094 * v5879)
  t205 = (v7084 + v7096)
  t206 = (v7108 - v7100)
  t207 = (v7096 + v7129)
  t208 = (v7086 - v7144)
  t209 = (v7152 * v5958)
  t210 = (v7100 + v7129)
  t211 = (v7186 + v7171)
  t212 = zext<?>(v7211)
  t213 = zext<?>(v7214)
  t214 = zext<?>(v7222)
  t215 = zext<?>(v7225)
  t216 = zext<?>(v7233)
  t217 = zext<?>(v7242)
  t218 = zext<?>(v7245)
  t219 = zext<?>(v7253)
  t220 = zext<?>(v7262)
  t221 = zext<?>(v7265)
  t222 = zext<?>(v7274)
  t223 = (v7282 >> 0x16)
  t224 = zext<?>(v7291)
  t225 = zext<?>(v7294)
  t226 = (v7302 >> 0x15)
  t227 = zext<?>(v7311)
  t228 = concat(0x0, (((~(v7328) & ~(v7332)) == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v7344)
  t230 = zext<?>(v7355)
  t231 = zext<?>(v7364)
  t232 = (v7365 << 0x16)
  t233 = (v7275 | v7375)
  t234 = zext<?>(v7389)
  t235 = zext<?>(v7397)
  t236 = (v7405 >> 0x2c)
  t237 = (v7209 >> 0x2b)
  t238 = zext<?>(v7421)
  t239 = concat(0x0, (((~(v7438) & ~(v7442)) == 1) ? 0x1 : 0x0))
  t240 = zext<?>(v7463)
  t241 = zext<?>(v7472)
  t242 = concat(0x0, ((v7493 == 1) ? 0x1 : 0x0))
  t243 = zext<?>(v7497)
  t244 = zext<?>(v7505)
  t245 = zext<?>(v7513)
  t246 = zext<?>(v7670)
  t247 = zext<?>(v7679)
  t248 = (v7688 & v7382)
  t249 = (v7690 - v7100)
  t250 = zext<?>(v7705)
  t251 = (v7706 << 0x2c)
  t252 = (v7697 + v7714)
  t253 = (v7721 - v7129)
  t254 = (v7729 - v7737)
  t255 = (v7747 - v7737)
  t256 = (v7886 * v7894)
  t257 = (v7894 * v7900)
  t258 = (v7906 + v7902)
  t259 = (v7902 - v7916)
  t260 = (v7928 + v7920)
  t261 = (v7930 * v4561)
  t262 = (v7920 - v7938)
  t263 = (v7950 + v7942)
  t264 = (v7972 + v7964)
  t265 = (v7994 + v7986)
  t266 = (v8018 + v8016)
  t267 = (v8032 + v3411)
  t268 = (v8034 + v7916)
  t269 = (v8042 + v7938)
  t270 = (v8090 + v8082)
  t271 = (v8092 + v7531)
  t272 = (v8166 << 0x2)
  t273 = (v8322 | v8136)
  t274 = (v8338 * v8336)
  t275 = (v8344 >> 0x20)
  t276 = (v8353 >> 0x3c)
  t277 = (v8346 >> (zext<64>(extract<7:0>(v8355)) & 0x3f))
  t278 = (v8362 ^ v8340)
  t279 = (v8369 * v8336)
  t280 = (v8376 ^ v8329)
  t281 = zext<?>(v8389)
  t282 = zext<?>(v8404)
  t283 = zext<?>(v8416)
  t284 = zext<?>(v8431)
  t285 = zext<?>(v8475)
  t286 = (v8491 * v8380)
  t287 = (v8329 ^ v8497)
  t288 = (v8499 ^ v8493)
  t289 = (v8513 * v8380)
  t290 = (v8519 - v8515)
  t291 = extract<63:56>(v2048)
  t292 = extract<55:48>(v2048)
  t293 = extract<47:40>(v2048)
  t294 = extract<39:32>(v2048)
  t295 = extract<31:24>(v2048)
  t296 = extract<23:16>(v2048)
  t297 = extract<15:8>(v2048)
  t298 = extract<63:56>(v2050)
  t299 = extract<55:48>(v2050)
  t300 = extract<47:40>(v2050)
  t301 = extract<39:32>(v2050)
  t302 = extract<31:24>(v2050)
  t303 = extract<23:16>(v2050)
  t304 = extract<15:8>(v2050)
  t305 = extract<63:56>(v2054)
  t306 = extract<55:48>(v2054)
  t307 = extract<47:40>(v2054)
  t308 = extract<39:32>(v2054)
  t309 = extract<31:24>(v2054)
  t310 = extract<23:16>(v2054)
  t311 = extract<15:8>(v2054)
  t312 = extract<63:56>(v2058)
  t313 = extract<55:48>(v2058)
  t314 = extract<47:40>(v2058)
  t315 = extract<39:32>(v2058)
  t316 = extract<31:24>(v2058)
  t317 = extract<23:16>(v2058)
  t318 = extract<15:8>(v2058)
  t319 = extract<63:56>(v2056)
  t320 = extract<55:48>(v2056)
  t321 = extract<47:40>(v2056)
  t322 = extract<39:32>(v2056)
  t323 = extract<31:24>(v2056)
  t324 = extract<23:16>(v2056)
  t325 = extract<15:8>(v2056)
  t326 = extract<63:56>(v2051)
  t327 = extract<55:48>(v2051)
  t328 = extract<47:40>(v2051)
  t329 = extract<39:32>(v2051)
  t330 = extract<31:24>(v2051)
  t331 = extract<23:16>(v2051)
  t332 = extract<15:8>(v2051)
  t333 = extract<63:56>(v2053)
  t334 = extract<55:48>(v2053)
  t335 = extract<47:40>(v2053)
  t336 = extract<39:32>(v2053)
  t337 = extract<31:24>(v2053)
  t338 = extract<23:16>(v2053)
  t339 = extract<15:8>(v2053)
  t340 = extract<63:56>(v2055)
  t341 = extract<55:48>(v2055)
  t342 = extract<47:40>(v2055)
  t343 = extract<39:32>(v2055)
  t344 = extract<31:24>(v2055)
  t345 = extract<23:16>(v2055)
  t346 = extract<15:8>(v2055)
  t347 = extract<63:56>(v2057)
  t348 = extract<55:48>(v2057)
  t349 = extract<47:40>(v2057)
  t350 = extract<39:32>(v2057)
  t351 = extract<31:24>(v2057)
  t352 = extract<23:16>(v2057)
  t353 = extract<15:8>(v2057)
  t354 = extract<63:56>(v2403)
  t355 = extract<55:48>(v2403)
  t356 = extract<47:40>(v2403)
  t357 = extract<39:32>(v2403)
  t358 = extract<31:24>(v2403)
  t359 = extract<23:16>(v2403)
  t360 = extract<15:8>(v2403)
  t361 = extract<63:56>(v2059)
  t362 = extract<55:48>(v2059)
  t363 = extract<47:40>(v2059)
  t364 = extract<39:32>(v2059)
  t365 = extract<31:24>(v2059)
  t366 = extract<23:16>(v2059)
  t367 = extract<15:8>(v2059)
  t368 = extract<63:56>(v2049)
  t369 = extract<55:48>(v2049)
  t370 = extract<47:40>(v2049)
  t371 = extract<39:32>(v2049)
  t372 = extract<31:24>(v2049)
  t373 = extract<23:16>(v2049)
  t374 = extract<15:8>(v2049)
  t375 = extract<63:56>(v2805)
  t376 = extract<55:48>(v2805)
  t377 = extract<47:40>(v2805)
  t378 = extract<39:32>(v2805)
  t379 = extract<31:24>(v2805)
  t380 = extract<23:16>(v2805)
  t381 = extract<15:8>(v2805)
  t382 = extract<63:56>(v2818)
  t383 = extract<55:48>(v2818)
  t384 = extract<47:40>(v2818)
  t385 = extract<39:32>(v2818)
  t386 = extract<31:24>(v2818)
  t387 = extract<23:16>(v2818)
  t388 = extract<15:8>(v2818)
  t389 = extract<31:0>(v2054)
  t390 = extract<63:56>(v2951)
  t391 = extract<55:48>(v2951)
  t392 = extract<47:40>(v2951)
  t393 = extract<39:32>(v2951)
  t394 = extract<31:24>(v2951)
  t395 = extract<23:16>(v2951)
  t396 = extract<15:8>(v2951)
  t397 = extract<63:56>(v2977)
  t398 = extract<55:48>(v2977)
  t399 = extract<47:40>(v2977)
  t400 = extract<39:32>(v2977)
  t401 = extract<31:24>(v2977)
  t402 = extract<23:16>(v2977)
  t403 = extract<15:8>(v2977)
  t404 = extract<63:56>(v2990)
  t405 = extract<55:48>(v2990)
  t406 = extract<47:40>(v2990)
  t407 = extract<39:32>(v2990)
  t408 = extract<31:24>(v2990)
  t409 = extract<23:16>(v2990)
  t410 = extract<15:8>(v2990)
  t411 = extract<63:56>(v3003)
  t412 = extract<55:48>(v3003)
  t413 = extract<47:40>(v3003)
  t414 = extract<39:32>(v3003)
  t415 = extract<31:24>(v3003)
  t416 = extract<23:16>(v3003)
  t417 = extract<15:8>(v3003)
  t418 = extract<63:56>(v3029)
  t419 = extract<55:48>(v3029)
  t420 = extract<47:40>(v3029)
  t421 = extract<39:32>(v3029)
  t422 = extract<31:24>(v3029)
  t423 = extract<23:16>(v3029)
  t424 = extract<15:8>(v3029)
  t425 = extract<63:56>(v3042)
  t426 = extract<55:48>(v3042)
  t427 = extract<47:40>(v3042)
  t428 = extract<39:32>(v3042)
  t429 = extract<31:24>(v3042)
  t430 = extract<23:16>(v3042)
  t431 = extract<15:8>(v3042)
  t432 = extract<63:56>(v3081)
  t433 = extract<55:48>(v3081)
  t434 = extract<47:40>(v3081)
  t435 = extract<39:32>(v3081)
  t436 = extract<31:24>(v3081)
  t437 = extract<23:16>(v3081)
  t438 = extract<15:8>(v3081)
  t439 = extract<63:56>(v2941)
  t440 = extract<55:48>(v2941)
  t441 = extract<47:40>(v2941)
  t442 = extract<39:32>(v2941)
  t443 = extract<31:24>(v2941)
  t444 = extract<23:16>(v2941)
  t445 = extract<15:8>(v2941)
  t446 = (v2844 >> 0x1f)
  t447 = extract<63:56>(v3425)
  t448 = extract<55:48>(v3425)
  t449 = extract<47:40>(v3425)
  t450 = extract<39:32>(v3425)
  t451 = extract<31:24>(v3425)
  t452 = extract<23:16>(v3425)
  t453 = extract<15:8>(v3425)
  t454 = extract<63:56>(v3377)
  t455 = extract<55:48>(v3377)
  t456 = extract<47:40>(v3377)
  t457 = extract<39:32>(v3377)
  t458 = extract<31:24>(v3330)
  t459 = extract<23:16>(v3330)
  t460 = extract<15:8>(v3330)
  t461 = extract<63:56>(v3514)
  t462 = extract<55:48>(v3514)
  t463 = extract<47:40>(v3514)
  t464 = extract<39:32>(v3514)
  t465 = extract<31:24>(v3514)
  t466 = extract<23:16>(v3514)
  t467 = extract<15:8>(v3514)
  t468 = extract<63:56>(v3796)
  t469 = extract<55:48>(v3796)
  t470 = extract<47:40>(v3796)
  t471 = extract<39:32>(v3796)
  t472 = extract<31:24>(v3796)
  t473 = extract<23:16>(v3796)
  t474 = extract<15:8>(v3796)
  t475 = extract<63:56>(v3908)
  t476 = extract<55:48>(v3908)
  t477 = extract<47:40>(v3908)
  t478 = extract<39:32>(v3908)
  t479 = extract<31:24>(v3908)
  t480 = extract<23:16>(v3908)
  t481 = extract<15:8>(v3908)
  t482 = extract<63:56>(v4246)
  t483 = extract<55:48>(v4246)
  t484 = extract<47:40>(v4246)
  t485 = extract<39:32>(v4246)
  t486 = extract<31:24>(v4246)
  t487 = extract<23:16>(v4246)
  t488 = extract<15:8>(v4246)
  t489 = extract<63:56>(v4261)
  t490 = extract<55:48>(v4261)
  t491 = extract<47:40>(v4261)
  t492 = extract<39:32>(v4261)
  t493 = extract<31:24>(v4261)
  t494 = extract<23:16>(v4261)
  t495 = extract<15:8>(v4261)
  t496 = extract<63:56>(v4502)
  t497 = extract<55:48>(v4502)
  t498 = extract<47:40>(v4502)
  t499 = extract<39:32>(v4502)
  t500 = extract<31:24>(v4502)
  t501 = extract<23:16>(v4502)
  t502 = extract<15:8>(v4502)
  t503 = (v4535 - v4542)
  t504 = (((v4456 == 1) ? 0x1 : 0x0) & 0x1)
  t505 = zext<?>(v4556)
  t506 = (extract<31:0>(v4554) & v4557)
  t507 = extract<63:56>(v4561)
  t508 = extract<55:48>(v4561)
  t509 = extract<47:40>(v4561)
  t510 = extract<39:32>(v4561)
  t511 = extract<31:24>(v4560)
  t512 = extract<23:16>(v4560)
  t513 = extract<15:8>(v4560)
  t514 = extract<63:56>(v4842)
  t515 = extract<55:48>(v4842)
  t516 = extract<47:40>(v4842)
  t517 = extract<39:32>(v4842)
  t518 = extract<31:24>(v4842)
  t519 = extract<23:16>(v4842)
  t520 = extract<15:8>(v4842)
  t521 = extract<63:56>(v4888)
  t522 = extract<55:48>(v4888)
  t523 = extract<47:40>(v4888)
  t524 = extract<39:32>(v4888)
  t525 = extract<31:24>(v4888)
  t526 = extract<23:16>(v4888)
  t527 = extract<15:8>(v4888)
  t528 = extract<63:56>(v5442)
  t529 = extract<55:48>(v5442)
  t530 = extract<47:40>(v5442)
  t531 = extract<39:32>(v5442)
  t532 = extract<31:24>(v5442)
  t533 = extract<23:16>(v5442)
  t534 = extract<15:8>(v5442)
  t535 = extract<63:56>(v5621)
  t536 = extract<55:48>(v5621)
  t537 = extract<47:40>(v5621)
  t538 = extract<39:32>(v5621)
  t539 = extract<31:24>(v5621)
  t540 = extract<23:16>(v5621)
  t541 = extract<15:8>(v5621)
  t542 = extract<63:56>(v5842)
  t543 = extract<55:48>(v5842)
  t544 = extract<47:40>(v5842)
  t545 = extract<39:32>(v5842)
  t546 = extract<31:24>(v5842)
  t547 = extract<23:16>(v5842)
  t548 = extract<15:8>(v5842)
  t549 = extract<63:56>(v5964)
  t550 = extract<55:48>(v5964)
  t551 = extract<47:40>(v5964)
  t552 = extract<39:32>(v5964)
  t553 = extract<31:24>(v5964)
  t554 = extract<23:16>(v5964)
  t555 = extract<15:8>(v5964)
  t556 = extract<31:0>(v5387)
  t557 = (v5985 & 0x7fffffff)
  t558 = extract<31:0>(v5998)
  t559 = (v6007 | 0x1ffff)
  t560 = extract<31:0>((0xffffffffffffffff + v5387))
  t561 = (v6018 & 0x7fffffff)
  t562 = (v6021 - 0x7fffffff)
  t563 = (v5988 - v6021)
  t564 = (extract<31:0>(v5998) + extract<31:0>(v6044))
  t565 = extract<31:0>((v6064 + v6005))
  t566 = (v6072 & 0x7fffffff)
  t567 = (v6072 - v6010)
  t568 = (v6085 - extract<31:0>(v6061))
  t569 = (0x7fffffff & v6094)
  t570 = (extract<31:0>(v5387) & 0x7fffffff)
  t571 = (v6077 - 0x1ffff)
  t572 = (v6063 & 0x7fffffff)
  t573 = (v6010 + extract<31:0>(v6061))
  t574 = -(v6166)
  t575 = (v6175 & 0x7ffe0001)
  t576 = (v6103 - v6077)
  t577 = (((((v6042 == 0) ? 0x1 : 0x0) & ((v6148 == 1) ? 0x1 : 0x0)) | ((v6135 == 1) ? 0x1 : 0x0)) - ((((~(v6202) & ~(v6206)) == 1) ? 0x1 : 0x0) | ((((~(v6055) & ~(v6059)) == 1) ? 0x1 : 0x0) & ((v6189 == 1) ? 0x1 : 0x0))))
  t578 = zext<?>(v6234)
  t579 = extract<63:56>(v6330)
  t580 = extract<55:48>(v6330)
  t581 = extract<47:40>(v6330)
  t582 = extract<39:32>(v6330)
  t583 = extract<31:24>(v6330)
  t584 = extract<23:16>(v6330)
  t585 = extract<15:8>(v6330)
  t586 = (extract<7:0>(v3330) ^ 0x1)
  t587 = zext<?>(v6530)
  t588 = extract<63:56>(v6637)
  t589 = extract<55:48>(v6637)
  t590 = extract<47:40>(v6637)
  t591 = extract<39:32>(v6637)
  t592 = extract<31:24>(v6637)
  t593 = extract<23:16>(v6637)
  t594 = extract<15:8>(v6637)
  t595 = extract<63:56>(v6869)
  t596 = extract<55:48>(v6869)
  t597 = extract<47:40>(v6869)
  t598 = extract<39:32>(v6869)
  t599 = extract<31:24>(v6869)
  t600 = extract<23:16>(v6869)
  t601 = extract<15:8>(v6869)
  t602 = extract<63:56>(v6972)
  t603 = extract<55:48>(v6972)
  t604 = extract<47:40>(v6972)
  t605 = extract<39:32>(v6972)
  t606 = extract<31:24>(v6972)
  t607 = extract<23:16>(v6972)
  t608 = extract<15:8>(v6972)
  t609 = extract<63:56>(v7100)
  t610 = extract<55:48>(v7100)
  t611 = extract<47:40>(v7100)
  t612 = extract<39:32>(v7100)
  t613 = extract<31:24>(v7100)
  t614 = extract<23:16>(v7100)
  t615 = extract<15:8>(v7100)
  t616 = extract<63:56>(v7129)
  t617 = extract<55:48>(v7129)
  t618 = extract<47:40>(v7129)
  t619 = extract<39:32>(v7129)
  t620 = extract<31:24>(v7129)
  t621 = extract<23:16>(v7129)
  t622 = extract<15:8>(v7129)
  t623 = extract<63:56>(v7152)
  t624 = extract<55:48>(v7152)
  t625 = extract<47:40>(v7152)
  t626 = extract<39:32>(v7152)
  t627 = extract<31:24>(v7152)
  t628 = extract<23:16>(v7152)
  t629 = extract<15:8>(v7152)
  t630 = extract<63:56>(v7171)
  t631 = extract<55:48>(v7171)
  t632 = extract<47:40>(v7171)
  t633 = extract<39:32>(v7171)
  t634 = extract<31:24>(v7171)
  t635 = extract<23:16>(v7171)
  t636 = extract<15:8>(v7171)
  t637 = extract<63:56>(v7188)
  t638 = extract<55:48>(v7188)
  t639 = extract<47:40>(v7188)
  t640 = extract<39:32>(v7188)
  t641 = extract<31:24>(v7188)
  t642 = extract<23:16>(v7188)
  t643 = extract<15:8>(v7188)
  t644 = extract<31:0>(v7209)
  t645 = (v7211 & 0x3fffff)
  t646 = (v7222 & 0x14fdc2)
  t647 = (v7225 + v7225)
  t648 = extract<31:0>((0x34fdc2 + v7209))
  t649 = (v7242 & 0x3fffff)
  t650 = -(v7233)
  t651 = extract<31:0>((v7209 + v7254))
  t652 = (v7262 + 0x34fdc2)
  t653 = (v7265 & 0x3fffff)
  t654 = extract<31:0>(v7284)
  t655 = (v7291 & 0x3fffff)
  t656 = (extract<31:0>(v7304) & 0x1e2913)
  t657 = (v7274 - v7245)
  t658 = (v7245 - v7214)
  t659 = ((extract<31:0>(v7284) + 0xf1489) + zext<?>(v7338))
  t660 = (v7344 - v7311)
  t661 = (v7355 - extract<31:0>(v7334))
  t662 = (v7364 & 0x3fffff)
  t663 = (v7344 & 0x3fffff)
  t664 = (extract<31:0>(v7414) & 0xc542a)
  t665 = (v7389 - v7397)
  t666 = (v7311 + extract<31:0>(v7334))
  t667 = -(v7463)
  t668 = (v7472 & 0x3fffff)
  t669 = (extract<31:0>(v7495) & extract<31:0>(v7334))
  t670 = (v7497 | extract<31:0>(v7444))
  t671 = (v7505 | v7421)
  t672 = (v7397 - v7294)
  t673 = extract<63:56>(v7531)
  t674 = extract<55:48>(v7531)
  t675 = extract<47:40>(v7531)
  t676 = extract<39:32>(v7531)
  t677 = extract<31:24>(v7531)
  t678 = extract<23:16>(v7531)
  t679 = extract<15:8>(v7531)
  t680 = extract<63:56>(v7544)
  t681 = extract<55:48>(v7544)
  t682 = extract<47:40>(v7544)
  t683 = extract<39:32>(v7544)
  t684 = extract<31:24>(v7544)
  t685 = extract<23:16>(v7544)
  t686 = extract<15:8>(v7544)
  t687 = extract<63:56>(v7557)
  t688 = extract<55:48>(v7557)
  t689 = extract<47:40>(v7557)
  t690 = extract<39:32>(v7557)
  t691 = extract<31:24>(v7557)
  t692 = extract<23:16>(v7557)
  t693 = extract<15:8>(v7557)
  t694 = extract<63:56>(v7570)
  t695 = extract<55:48>(v7570)
  t696 = extract<47:40>(v7570)
  t697 = extract<39:32>(v7570)
  t698 = extract<31:24>(v7570)
  t699 = extract<23:16>(v7570)
  t700 = extract<15:8>(v7570)
  t701 = extract<63:56>(v7596)
  t702 = extract<55:48>(v7596)
  t703 = extract<47:40>(v7596)
  t704 = extract<39:32>(v7596)
  t705 = extract<31:24>(v7596)
  t706 = extract<23:16>(v7596)
  t707 = extract<15:8>(v7596)
  t708 = extract<63:56>(v6777)
  t709 = extract<55:48>(v6777)
  t710 = extract<47:40>(v6777)
  t711 = extract<39:32>(v6777)
  t712 = extract<31:24>(v6777)
  t713 = extract<23:16>(v6777)
  t714 = extract<15:8>(v6777)
  t715 = extract<63:56>(v7620)
  t716 = extract<55:48>(v7620)
  t717 = extract<47:40>(v7620)
  t718 = extract<39:32>(v7620)
  t719 = extract<31:24>(v7620)
  t720 = extract<23:16>(v7620)
  t721 = extract<15:8>(v7620)
  t722 = extract<63:56>(v7633)
  t723 = extract<55:48>(v7633)
  t724 = extract<47:40>(v7633)
  t725 = extract<39:32>(v7633)
  t726 = extract<31:24>(v7633)
  t727 = extract<23:16>(v7633)
  t728 = extract<15:8>(v7633)
  t729 = (extract<31:0>(v7407) + zext<?>(v7523))
  t730 = (v7670 - v7513)
  t731 = (v7679 + 0xe2a15)
  t732 = extract<63:56>(v7796)
  t733 = extract<55:48>(v7796)
  t734 = extract<47:40>(v7796)
  t735 = extract<39:32>(v7796)
  t736 = extract<31:24>(v7796)
  t737 = extract<23:16>(v7796)
  t738 = extract<15:8>(v7796)
  t739 = extract<63:56>(v8172)
  t740 = extract<55:48>(v8172)
  t741 = extract<47:40>(v8172)
  t742 = extract<39:32>(v8172)
  t743 = extract<31:24>(v8172)
  t744 = extract<23:16>(v8172)
  t745 = extract<15:8>(v8172)
  t746 = extract<63:56>(v8148)
  t747 = extract<55:48>(v8148)
  t748 = extract<47:40>(v8148)
  t749 = extract<39:32>(v8148)
  t750 = extract<31:24>(v8148)
  t751 = extract<23:16>(v8148)
  t752 = extract<15:8>(v8148)
  t753 = extract<63:56>(v8170)
  t754 = extract<55:48>(v8170)
  t755 = extract<47:40>(v8170)
  t756 = extract<39:32>(v8170)
  t757 = extract<31:24>(v8170)
  t758 = extract<23:16>(v8170)
  t759 = extract<15:8>(v8170)
  t760 = extract<63:56>(v8156)
  t761 = extract<55:48>(v8156)
  t762 = extract<47:40>(v8156)
  t763 = extract<39:32>(v8156)
  t764 = extract<31:24>(v8156)
  t765 = extract<23:16>(v8156)
  t766 = extract<15:8>(v8156)
  t767 = extract<63:56>(v8188)
  t768 = extract<55:48>(v8188)
  t769 = extract<47:40>(v8188)
  t770 = extract<39:32>(v8188)
  t771 = extract<31:24>(v8188)
  t772 = extract<23:16>(v8188)
  t773 = extract<15:8>(v8188)
  t774 = extract<63:56>(v8178)
  t775 = extract<55:48>(v8178)
  t776 = extract<47:40>(v8178)
  t777 = extract<39:32>(v8178)
  t778 = extract<31:24>(v8178)
  t779 = extract<23:16>(v8178)
  t780 = extract<15:8>(v8178)
  t781 = extract<63:56>(v8186)
  t782 = extract<55:48>(v8186)
  t783 = extract<47:40>(v8186)
  t784 = extract<39:32>(v8186)
  t785 = extract<31:24>(v8186)
  t786 = extract<23:16>(v8186)
  t787 = extract<15:8>(v8186)
  t788 = (extract<31:0>(v8380) * 0x3f7e)
  t789 = extract<15:0>(v8389)
  t790 = zext<?>(v8403)
  t791 = (v8404 - 0x9f12)
  t792 = (extract<31:0>(v8380) * 0xffffeb8d)
  t793 = extract<15:0>(v8416)
  t794 = zext<?>(v8430)
  t795 = (v8431 - 0xe37d)
  t796 = zext<?>(v8474)
  t797 = (v8475 - 0xe37d)
  t798 = extract<7:0>(v8515)
  t799 = (0x2 * extract<7:0>(v8515))
  t800 = (0x3 * extract<7:0>(v8515))
  t801 = (0x4 * extract<7:0>(v8515))
  t802 = (0x5 * extract<7:0>(v8515))
  t803 = (0x6 * extract<7:0>(v8515))
  t804 = (0x7 * extract<7:0>(v8515))
  t805 = (0x8 * extract<7:0>(v8515))
  t806 = (0x9 * extract<7:0>(v8515))
  t807 = (0xa * extract<7:0>(v8515))
  t808 = (0xb * extract<7:0>(v8515))
  t809 = (0xc * extract<7:0>(v8515))
  t810 = (0xd * extract<7:0>(v8515))
  t811 = (0xe * extract<7:0>(v8515))
  t812 = (0xf * extract<7:0>(v8515))
  t813 = (0x10 * extract<7:0>(v8515))
  t814 = (0x11 * extract<7:0>(v8515))
  t815 = (0x12 * extract<7:0>(v8515))
  t816 = (0x13 * extract<7:0>(v8515))
  t817 = (0x14 * extract<7:0>(v8515))
  t818 = (0x15 * extract<7:0>(v8515))
  t819 = (0x16 * extract<7:0>(v8515))
  t820 = (0x17 * extract<7:0>(v8515))
  t821 = (0x18 * extract<7:0>(v8515))
  t822 = (0x19 * extract<7:0>(v8515))
  t823 = (0x1a * extract<7:0>(v8515))
  t824 = (0x1b * extract<7:0>(v8515))
  t825 = (0x1c * extract<7:0>(v8515))
  t826 = (0x1d * extract<7:0>(v8515))
  t827 = (0x1e * extract<7:0>(v8515))
  t828 = (0x1f * extract<7:0>(v8515))
  t829 = (0x20 * extract<7:0>(v8515))
  t830 = (0x21 * extract<7:0>(v8515))
  t831 = (0x22 * extract<7:0>(v8515))
  t832 = (0x23 * extract<7:0>(v8515))
  t833 = (0x24 * extract<7:0>(v8515))
  t834 = (0x25 * extract<7:0>(v8515))
  t835 = (0x26 * extract<7:0>(v8515))
  t836 = (0x27 * extract<7:0>(v8515))
  t837 = (0x28 * extract<7:0>(v8515))
  t838 = (0x29 * extract<7:0>(v8515))
  t839 = (0x2a * extract<7:0>(v8515))
  t840 = (0x2b * extract<7:0>(v8515))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141c1fc5a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e4d8f0: mov rbp, rsp
    rbp = v2770;

    // 0x141e4d8fa: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141e4d905: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141e4d90e: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141e4d923: mov r9d, dword ptr [r12 + 0x50]
    r9 = t1;

    // 0x141e4d928: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141e4d942: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141e4d95e: mov rsi, r8
    rsi = v2868;

    // 0x141e4d961: mov r14, r8
    r14 = v2868;

    // 0x141e4d998: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x141e4d9a4: mov r15, rcx
    r15 = v2866;

    // 0x141e4d9a7: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x141e4d9af: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141e4d9be: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141e4d9ca: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x141e4d9d9: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141e4d9e8: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x141e4da03: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x141e4da0f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141e4da39: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141e4da6c: mov r8, rsi
    r8 = v3131;

    // 0x141e4da6f: mov rdx, rax
    rdx = v2879;

    // 0x141e4da72: mov rcx, r14
    rcx = v2883;

    // 0x141e4da8c: imul rsi, r8
    rsi = v3168;

    // 0x141e4da90: mov r14, r8
    r14 = v3133;

    // 0x141e4dab3: mov rdx, r11
    rdx = v3107;

    // 0x141e4dac0: mov r11, r15
    r11 = v2947;

    // 0x141e4dac7: add rdx, r8
    rdx = v3227;

    // 0x141e4dadb: mov rsi, r10
    rsi = v2949;

    // 0x141e4dade: sub rsi, rbx
    rsi = t2;

    // 0x141e4dae1: mov r15, rbx
    r15 = v2941;

    // 0x141e4daeb: add rsi, rdx
    rsi = t3;

    // 0x141e4daf8: add rcx, rsi
    rcx = t4;

    // 0x141e4db08: shr r9d, 0x1f
    r9 = t5;

    // 0x141e4db1a: mov r13, rsi
    r13 = v3338;

    // 0x141e4db31: imul r8, r9
    r8 = t6;

    // 0x141e4db35: mov r12, r9
    r12 = v3331;

    // 0x141e4db3e: sub rdx, r8
    rdx = t7;

    // 0x141e4db44: mov r9, r10
    r9 = v2949;

    // 0x141e4db47: add rbx, r8
    rbx = t8;

    // 0x141e4db4a: imul rdx, r14
    rdx = v3395;

    // 0x141e4db4e: add rbx, rdx
    rbx = t9;

    // 0x141e4db72: imul r13, r12
    r13 = t10;

    // 0x141e4db7a: add r13, rdx
    r13 = t11;

    // 0x141e4db7d: sub rax, r13
    rax = t12;

    // 0x141e4db80: add rax, r8
    rax = t13;

    // 0x141e4db87: add rcx, r15
    rcx = v3290;

    // 0x141e4db8e: mov rdx, rax
    rdx = v3502;

    // 0x141e4db91: imul rdx, r14
    rdx = v3533;

    // 0x141e4db95: mov r11, r14
    r11 = v3180;

    // 0x141e4dbca: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2883;

    // 0x141e4dbe1: imul rbx, r12
    rbx = t14;

    // 0x141e4dbe5: add rbx, r8
    rbx = t15;

    // 0x141e4dc02: sub rsi, rbx
    rsi = t16;

    // 0x141e4dc12: sub r8, rbx
    r8 = t17;

    // 0x141e4dc22: sub r15, rbx
    r15 = t18;

    // 0x141e4dc25: add rbx, rcx
    rbx = t19;

    // 0x141e4dc28: sub rcx, r13
    rcx = t20;

    // 0x141e4dc2b: sub rcx, r9
    rcx = t21;

    // 0x141e4dc2e: add rcx, r10
    rcx = t22;

    // 0x141e4dc31: sub rcx, rdx
    rcx = t23;

    // 0x141e4dc3e: add r10, rcx
    r10 = t24;

    // 0x141e4dc41: sub rax, rdx
    rax = t25;

    // 0x141e4dc44: add r13, r9
    r13 = t26;

    // 0x141e4dc4e: add r13, rdx
    r13 = t27;

    // 0x141e4dc51: mov r12, r14
    r12 = v3572;

    // 0x141e4dc58: sub rax, r10
    rax = v3733;

    // 0x141e4dc5b: add r13, r10
    r13 = v3760;

    // 0x141e4dc5e: mov r14, qword ptr [rbp - 0x30]
    r14 = v2947;

    // 0x141e4dc66: add r13, rax
    r13 = v3782;

    // 0x141e4dc7a: add rax, rsi
    rax = t28;

    // 0x141e4dc7d: imul rax, r11
    rax = v3817;

    // 0x141e4dc81: sub r8, rax
    r8 = t29;

    // 0x141e4dc8e: add rcx, r8
    rcx = t30;

    // 0x141e4dc99: sub r15, rax
    r15 = t31;

    // 0x141e4dc9c: sub r15, rcx
    r15 = v3862;

    // 0x141e4dca9: add rdx, r15
    rdx = t32;

    // 0x141e4dcac: add rbx, rax
    rbx = t33;

    // 0x141e4dcaf: add rbx, rcx
    rbx = v3888;

    // 0x141e4dcb6: add rbx, rdx
    rbx = v3896;

    // 0x141e4dcea: imul rax, r11
    rax = v3955;

    // 0x141e4dcee: mov r15, r11
    r15 = v3539;

    // 0x141e4dd18: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3029;

    // 0x141e4dd1c: sub rcx, rax
    rcx = t34;

    // 0x141e4dd1f: sub rcx, rsi
    rcx = v4018;

    // 0x141e4dd2c: add r10, rcx
    r10 = t35;

    // 0x141e4dd2f: add rax, rsi
    rax = v4008;

    // 0x141e4dd3f: mov rax, rcx
    rax = v4054;

    // 0x141e4dd50: mov r9, qword ptr [rbp - 0x50]
    r9 = v3042;

    // 0x141e4dd54: mov r8, r9
    r8 = v4070;

    // 0x141e4dd57: xor r8, rsi
    r8 = t36;

    // 0x141e4dd5a: imul r8, rsi
    r8 = t37;

    // 0x141e4dd5e: mov rcx, r8
    rcx = v4081;

    // 0x141e4dd61: shr rcx, 0x3c
    rcx = t38;

    // 0x141e4dd65: mov rdx, r8
    rdx = v4081;

    // 0x141e4dd68: shr rdx, 0x20
    rdx = t39;

    // 0x141e4dd6c: shr rdx, cl
    rdx = t40;

    // 0x141e4dd6f: add rax, r10
    rax = v4062;

    // 0x141e4dd79: xor rdx, r8
    rdx = t41;

    // 0x141e4dd7c: imul rdx, rsi
    rdx = t42;

    // 0x141e4dd8a: mov rsi, r9
    rsi = v4070;

    // 0x141e4dd8d: xor rsi, rax
    rsi = t43;

    // 0x141e4dd90: imul rsi, rax
    rsi = t44;

    // 0x141e4dd94: mov rcx, rsi
    rcx = v4151;

    // 0x141e4dd97: shr rcx, 0x3c
    rcx = t45;

    // 0x141e4dd9b: mov r8, rsi
    r8 = v4151;

    // 0x141e4dd9e: shr r8, 0x20
    r8 = t46;

    // 0x141e4dda2: shr r8, cl
    r8 = t47;

    // 0x141e4dda5: xor r8, rsi
    r8 = t48;

    // 0x141e4dda8: imul r8, rax
    r8 = t49;

    // 0x141e4ddb2: mov r12, rdi
    r12 = v2847;

    // 0x141e4ddc3: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3377;

    // 0x141e4ddc7: mov rdi, rbx
    rdi = v4215;

    // 0x141e4ddca: imul rdi, rax
    rdi = t50;

    // 0x141e4ddd8: add rsi, rdi
    rsi = t51;

    // 0x141e4dde2: imul rsi, rax
    rsi = v4225;

    // 0x141e4dded: sub rdi, rsi
    rdi = t52;

    // 0x141e4ddf4: xor r8, rdx
    r8 = t53;

    // 0x141e4de01: add rax, rdi
    rax = t54;

    // 0x141e4de04: add rax, r8
    rax = t55;

    // 0x141e4de07: mov r10, rax
    r10 = v4297;

    // 0x141e4de14: mov rsi, r9
    rsi = v4070;

    // 0x141e4de17: xor rsi, rax
    rsi = t56;

    // 0x141e4de1a: imul rsi, rax
    rsi = t57;

    // 0x141e4de1e: mov rcx, rsi
    rcx = v4318;

    // 0x141e4de21: shr rcx, 0x3c
    rcx = t58;

    // 0x141e4de25: mov r8, rsi
    r8 = v4318;

    // 0x141e4de28: shr r8, 0x20
    r8 = t59;

    // 0x141e4de2c: shr r8, cl
    r8 = t60;

    // 0x141e4de2f: xor r8, rsi
    r8 = t61;

    // 0x141e4de32: imul r8, rax
    r8 = t62;

    // 0x141e4de36: xor r8, rdx
    r8 = t63;

    // 0x141e4de43: xor rax, r8
    rax = t64;

    // 0x141e4de50: mov r8, r9
    r8 = v4070;

    // 0x141e4de53: xor r8, rsi
    r8 = t65;

    // 0x141e4de56: imul r8, rsi
    r8 = t66;

    // 0x141e4de5a: mov rcx, r8
    rcx = v4385;

    // 0x141e4de5d: shr rcx, 0x3c
    rcx = t67;

    // 0x141e4de61: mov r14, r8
    r14 = v4385;

    // 0x141e4de64: shr r14, 0x20
    r14 = t68;

    // 0x141e4de68: shr r14, cl
    r14 = t69;

    // 0x141e4de6b: xor r14, r8
    r14 = t70;

    // 0x141e4de6e: imul r14, rsi
    r14 = t71;

    // 0x141e4de72: xor r14, rdx
    r14 = t72;

    // 0x141e4de7f: xor rcx, r14
    rcx = t73;

    // 0x141e4de96: imul r13, rbx
    r13 = t74;

    // 0x141e4de9a: or rcx, rax
    rcx = t75;

    // 0x141e4de9d: sete bl
    rbx = t76;

    // 0x141e4deaa: mov rax, r9
    rax = v4070;

    // 0x141e4dead: xor rax, rsi
    rax = t77;

    // 0x141e4deb0: imul rax, rsi
    rax = t78;

    // 0x141e4deb4: mov rcx, rax
    rcx = v4471;

    // 0x141e4deb7: shr rcx, 0x3c
    rcx = t79;

    // 0x141e4debb: mov r14, rax
    r14 = v4471;

    // 0x141e4debe: shr r14, 0x20
    r14 = t80;

    // 0x141e4dec2: shr r14, cl
    r14 = t81;

    // 0x141e4decf: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3514;

    // 0x141e4ded3: mov r8, qword ptr [rbp - 0x48]
    r8 = v3252;

    // 0x141e4dedb: and bl, r15b
    rbx = t82;

    // 0x141e4dede: xor r14, rax
    r14 = t83;

    // 0x141e4dee1: imul r14, rsi
    r14 = t84;

    // 0x141e4dee5: xor r14, rdx
    r14 = t85;

    // 0x141e4defa: sete cl
    rcx = t86;

    // 0x141e4defd: movzx eax, bl
    rax = t87;

    // 0x141e4df00: and ecx, eax
    rcx = t88;

    // 0x141e4df02: mov r8, rcx
    r8 = v4561;

    // 0x141e4df16: mov r15, qword ptr [rbp - 0x60]
    r15 = v2831;

    // 0x141e4df1a: mov rsi, r15
    rsi = v4583;

    // 0x141e4df24: mov rcx, rsi
    rcx = v4594;

    // 0x141e4df2b: mov rax, rsi
    rax = v4594;

    // 0x141e4df42: mov r11, r15
    r11 = v4583;

    // 0x141e4df4c: mov rcx, r11
    rcx = v4641;

    // 0x141e4df53: mov rsi, r11
    rsi = v4641;

    // 0x141e4df75: mov rdi, r15
    rdi = v4583;

    // 0x141e4df7f: mov rcx, rdi
    rcx = v4703;

    // 0x141e4df86: mov r11, rdi
    r11 = v4703;

    // 0x141e4dfc1: mov rdi, r15
    rdi = v4583;

    // 0x141e4dfcb: mov rcx, rdi
    rcx = v4786;

    // 0x141e4dfd2: mov r11, rdi
    r11 = v4786;

    // 0x141e4dff3: imul r10, r8
    r10 = t89;

    // 0x141e4dffe: mov r9, qword ptr [rbp - 0x18]
    r9 = v3768;

    // 0x141e4e008: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4261;

    // 0x141e4e00c: sub rsi, r10
    rsi = t90;

    // 0x141e4e019: add r11, rsi
    r11 = t91;

    // 0x141e4e01c: mov r10, rsi
    r10 = v4870;

    // 0x141e4e033: mov rdi, rsi
    rdi = v4921;

    // 0x141e4e040: mov rsi, r15
    rsi = v4583;

    // 0x141e4e04a: mov rcx, rsi
    rcx = v4936;

    // 0x141e4e051: mov r8, rsi
    r8 = v4936;

    // 0x141e4e073: mov rbx, r10
    rbx = v4888;

    // 0x141e4e07a: lea rax, [r10 + r8]
    rax = t92;

    // 0x141e4e07e: sub rax, r11
    rax = v5025;

    // 0x141e4e08b: add r9, rax
    r9 = t93;

    // 0x141e4e09d: sub rbx, rax
    rbx = v5012;

    // 0x141e4e0aa: mov rax, r15
    rax = v4583;

    // 0x141e4e0b4: mov rcx, rax
    rcx = v5081;

    // 0x141e4e0bb: mov rdx, rax
    rdx = v5081;

    // 0x141e4e0cf: add rdi, rbx
    rdi = t94;

    // 0x141e4e0e3: mov r14, r15
    r14 = v4583;

    // 0x141e4e0ed: mov rcx, r14
    rcx = v5142;

    // 0x141e4e0f4: mov rbx, r14
    rbx = v5142;

    // 0x141e4e112: mov rax, r15
    rax = v4583;

    // 0x141e4e11c: mov rcx, rax
    rcx = v5200;

    // 0x141e4e123: mov r14, rax
    r14 = v5200;

    // 0x141e4e15e: mov rsi, r15
    rsi = v4583;

    // 0x141e4e168: mov rcx, rsi
    rcx = v5283;

    // 0x141e4e16f: mov r14, rsi
    r14 = v5283;

    // 0x141e4e176: shr r14, cl
    r14 = v5298;

    // 0x141e4e190: mov r12, qword ptr [rbp - 0x30]
    r12 = v2947;

    // 0x141e4e197: mov r8, qword ptr [rbp - 0x40]
    r8 = v2847;

    // 0x141e4e1b9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3425;

    // 0x141e4e1bd: mov rbx, qword ptr [rax + rcx]
    rbx = v4502;

    // 0x141e4e1dd: mov rcx, r15
    rcx = v5407;

    // 0x141e4e1e4: mov r14, r15
    r14 = v5407;

    // 0x141e4e1e7: mov rsi, r15
    rsi = v5407;

    // 0x141e4e1fb: mov r15, qword ptr [rbp - 0xe8]
    r15 = v3796;

    // 0x141e4e202: mov r15, qword ptr [rcx + r15]
    r15 = v4502;

    // 0x141e4e214: add r14, qword ptr [rbp - 0x10]
    r14 = t95;

    // 0x141e4e218: sub r14, r11
    r14 = v5473;

    // 0x141e4e21b: sub r14, r9
    r14 = v5481;

    // 0x141e4e21e: sub r14, rdi
    r14 = v5489;

    // 0x141e4e22b: add rsi, r14
    rsi = t96;

    // 0x141e4e22e: add r13, qword ptr [rbp - 0xc8]
    r13 = t97;

    // 0x141e4e235: add r13, qword ptr [rbp - 0xe0]
    r13 = t98;

    // 0x141e4e23c: add r13, qword ptr [rbp - 0xd8]
    r13 = t99;

    // 0x141e4e243: add r13, qword ptr [rbp - 0xd0]
    r13 = v5531;

    // 0x141e4e24a: add r13, rdi
    r13 = v5539;

    // 0x141e4e257: add rax, r13
    rax = t100;

    // 0x141e4e25a: mov rdx, rax
    rdx = v5557;

    // 0x141e4e263: mov rdi, rax
    rdi = v5569;

    // 0x141e4e26f: mov rax, rbx
    rax = v5387;

    // 0x141e4e272: shr rax, cl
    rax = t101;

    // 0x141e4e279: mov r12, rdi
    r12 = v5576;

    // 0x141e4e280: add rdx, rsi
    rdx = v5565;

    // 0x141e4e287: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2805;

    // 0x141e4e28b: sub rdi, rax
    rdi = t102;

    // 0x141e4e28e: mov rdx, rdi
    rdx = v5642;

    // 0x141e4e291: mov r9, qword ptr [rbp - 0x80]
    r9 = v3377;

    // 0x141e4e295: imul rdx, r9
    rdx = t103;

    // 0x141e4e299: add rax, rdx
    rax = t104;

    // 0x141e4e29c: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2941;

    // 0x141e4e2a3: sub rcx, rax
    rcx = t105;

    // 0x141e4e2a6: mov r10, qword ptr [rbp - 0x28]
    r10 = v4233;

    // 0x141e4e2aa: imul rcx, r10
    rcx = v5668;

    // 0x141e4e2ae: add rdx, rcx
    rdx = t106;

    // 0x141e4e2b1: sub rdi, rdx
    rdi = t107;

    // 0x141e4e2b4: mov rsi, rdi
    rsi = v5690;

    // 0x141e4e2b7: mov r14, rdi
    r14 = v5690;

    // 0x141e4e2ba: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4561;

    // 0x141e4e2c1: imul rsi, r11
    rsi = t108;

    // 0x141e4e2c5: mov rdi, r15
    rdi = v5442;

    // 0x141e4e2c8: sub rdi, rax
    rdi = t109;

    // 0x141e4e2cb: sub rdi, rcx
    rdi = t110;

    // 0x141e4e2ce: sub rdi, rsi
    rdi = t111;

    // 0x141e4e2d1: mov r13, qword ptr [rbp - 0x48]
    r13 = v4890;

    // 0x141e4e2d9: lea rdx, [rax + rcx]
    rdx = t112;

    // 0x141e4e2dd: lea r8, [rsi + rdi]
    r8 = v5704;

    // 0x141e4e2e1: add rdx, r8
    rdx = t113;

    // 0x141e4e2e4: sub r14, r8
    r14 = t114;

    // 0x141e4e2e7: mov r8, qword ptr [rbp - 0x88]
    r8 = v2922;

    // 0x141e4e2ee: sub r8, rax
    r8 = t115;

    // 0x141e4e2f1: sub r8, rcx
    r8 = t116;

    // 0x141e4e2f4: sub r8, rsi
    r8 = t117;

    // 0x141e4e2f7: sub r8, rdi
    r8 = v5778;

    // 0x141e4e2fa: mov r15, qword ptr [rbp - 0x38]
    r15 = v4965;

    // 0x141e4e302: add rdx, r14
    rdx = v5744;

    // 0x141e4e305: sub r8, r14
    r8 = v5786;

    // 0x141e4e308: mov rax, r12
    rax = v5608;

    // 0x141e4e30b: or rax, qword ptr [rbp - 0x18]
    rax = v5352;

    // 0x141e4e313: mov rdi, rax
    rdi = v5818;

    // 0x141e4e31a: add r8, rdx
    r8 = v5800;

    // 0x141e4e324: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2818;

    // 0x141e4e32b: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2977;

    // 0x141e4e332: sub rsi, rcx
    rsi = t118;

    // 0x141e4e335: mov rax, rsi
    rax = v5865;

    // 0x141e4e338: imul rax, r9
    rax = t119;

    // 0x141e4e33c: mov r12, r9
    r12 = v5652;

    // 0x141e4e33f: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2990;

    // 0x141e4e346: sub rdx, rcx
    rdx = t120;

    // 0x141e4e349: add rcx, rax
    rcx = t121;

    // 0x141e4e34c: sub rdx, rax
    rdx = t122;

    // 0x141e4e34f: sub rsi, rax
    rsi = t123;

    // 0x141e4e352: imul rdx, r10
    rdx = v5899;

    // 0x141e4e356: add rcx, rdx
    rcx = t124;

    // 0x141e4e359: sub rsi, rdx
    rsi = t125;

    // 0x141e4e35c: or r15, r13
    r15 = v5734;

    // 0x141e4e35f: mov rdx, r15
    rdx = v5935;

    // 0x141e4e362: or rdx, rdi
    rdx = v5829;

    // 0x141e4e365: or rdx, r11
    rdx = v5702;

    // 0x141e4e368: mov r13, r11
    r13 = v5702;

    // 0x141e4e36b: imul rsi, rdx
    rsi = t126;

    // 0x141e4e36f: add rsi, rcx
    rsi = t127;

    // 0x141e4e37f: mov r11d, ebx
    r11 = t128;

    // 0x141e4e382: and r11d, r8d
    r11 = t129;

    // 0x141e4e385: mov r9, rbx
    r9 = v5387;

    // 0x141e4e388: shr r9, 0x1f
    r9 = t130;

    // 0x141e4e392: mov eax, r9d
    rax = t131;

    // 0x141e4e395: or eax, r10d
    rax = t132;

    // 0x141e4e398: lea r14d, [rbx - 1]
    r14 = t133;

    // 0x141e4e39c: and r14d, r8d
    r14 = t134;

    // 0x141e4e3a4: setne sil
    rsi = t135;

    // 0x141e4e3ad: seta cl
    rcx = t136;

    // 0x141e4e3b0: add r9d, esi
    r9 = t137;

    // 0x141e4e3b3: lea r14d, [r9 + r10]
    r14 = t138;

    // 0x141e4e3b7: mov r11d, r14d
    r11 = t138;

    // 0x141e4e3ba: and r11d, r8d
    r11 = t139;

    // 0x141e4e3bd: sub r14d, eax
    r14 = t140;

    // 0x141e4e3c0: sub r14d, ecx
    r14 = t141;

    // 0x141e4e3c3: and r8d, r14d
    r8 = t142;

    // 0x141e4e3c6: shl r14, 0x1f
    r14 = t143;

    // 0x141e4e3ca: and ebx, 0x7fffffff
    rbx = t144;

    // 0x141e4e3d0: or rbx, r14
    rbx = t145;

    // 0x141e4e3d6: setb r10b
    r10 = t146;

    // 0x141e4e3e1: sete r9b
    r9 = t147;

    // 0x141e4e3e5: and sil, r9b
    rsi = t148;

    // 0x141e4e3e8: or sil, r10b
    rsi = t149;

    // 0x141e4e3eb: add eax, ecx
    rax = t150;

    // 0x141e4e3ed: neg eax
    rax = t151;

    // 0x141e4e3f4: sete al
    rax = t152;

    // 0x141e4e3f7: and cl, al
    rcx = t153;

    // 0x141e4e3fc: seta al
    rax = t154;

    // 0x141e4e3ff: or al, cl
    rax = t155;

    // 0x141e4e40b: and rcx, rbx
    rcx = t156;

    // 0x141e4e40e: sub sil, al
    rsi = t157;

    // 0x141e4e411: movzx eax, sil
    rax = t158;

    // 0x141e4e415: shl rax, 0x3e
    rax = t159;

    // 0x141e4e419: or rcx, rax
    rcx = t160;

    // 0x141e4e41c: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2951;

    // 0x141e4e423: sub r8, rcx
    r8 = t161;

    // 0x141e4e426: mov rax, r8
    rax = v6254;

    // 0x141e4e429: imul rax, r12
    rax = t162;

    // 0x141e4e42d: mov r10, qword ptr [rbp - 0x98]
    r10 = v3003;

    // 0x141e4e434: mov rsi, r10
    rsi = v6268;

    // 0x141e4e437: sub rsi, rcx
    rsi = t163;

    // 0x141e4e43a: add rcx, rax
    rcx = t164;

    // 0x141e4e43d: sub rsi, rax
    rsi = t165;

    // 0x141e4e440: sub r8, rax
    r8 = t166;

    // 0x141e4e443: mov r14, qword ptr [rbp - 0x28]
    r14 = v4233;

    // 0x141e4e447: imul rsi, r14
    rsi = v6288;

    // 0x141e4e44b: add rcx, rsi
    rcx = t167;

    // 0x141e4e44e: sub r8, rsi
    r8 = t168;

    // 0x141e4e451: imul r8, rdx
    r8 = t169;

    // 0x141e4e455: add r8, rcx
    r8 = t170;

    // 0x141e4e469: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2847;

    // 0x141e4e470: mov rax, qword ptr [rbp - 0x70]
    rax = v2964;

    // 0x141e4e491: or rax, qword ptr [rbp - 0x38]
    rax = v6393;

    // 0x141e4e495: imul rax, rdx
    rax = v6372;

    // 0x141e4e4a9: mov r11, qword ptr [rbp - 0x18]
    r11 = v5352;

    // 0x141e4e4c1: sub rdx, rcx
    rdx = v6444;

    // 0x141e4e4d1: add rcx, rax
    rcx = v6411;

    // 0x141e4e4e1: mov r9, qword ptr [rbp - 0x10]
    r9 = v5576;

    // 0x141e4e4e9: add rax, rsi
    rax = v6490;

    // 0x141e4e4fe: imul rsi, r10
    rsi = t171;

    // 0x141e4e502: mov eax, r12d
    rax = t5;

    // 0x141e4e505: xor al, 1
    rax = t172;

    // 0x141e4e507: movzx edx, al
    rdx = t173;

    // 0x141e4e50a: or rdx, r14
    rdx = t174;

    // 0x141e4e50d: or rdx, r13
    rdx = t175;

    // 0x141e4e510: or rdx, r15
    rdx = v6541;

    // 0x141e4e513: mov r8, rdx
    r8 = v6548;

    // 0x141e4e516: imul r8, r10
    r8 = t176;

    // 0x141e4e524: mov rax, r8
    rax = v6557;

    // 0x141e4e527: imul rax, rdi
    rax = t177;

    // 0x141e4e52b: add rax, rsi
    rax = t178;

    // 0x141e4e52e: imul r8, rcx
    r8 = t179;

    // 0x141e4e53c: imul rcx, r10
    rcx = t180;

    // 0x141e4e540: imul r10, rdi
    r10 = t181;

    // 0x141e4e544: add rcx, r8
    rcx = t182;

    // 0x141e4e547: add r10, r8
    r10 = t183;

    // 0x141e4e54e: mov rdi, r11
    rdi = v6429;

    // 0x141e4e551: add rax, rcx
    rax = v6569;

    // 0x141e4e554: mov rsi, r10
    rsi = v6599;

    // 0x141e4e557: sub rsi, rcx
    rsi = v6621;

    // 0x141e4e55a: mov r10, r9
    r10 = v6488;

    // 0x141e4e561: add rsi, rax
    rsi = v6613;

    // 0x141e4e571: mov r8, qword ptr [rbp - 0x78]
    r8 = v3016;

    // 0x141e4e575: mov rcx, r8
    rcx = v6673;

    // 0x141e4e582: or rsi, rcx
    rsi = v6684;

    // 0x141e4e5af: lea r9, [rcx + r8]
    r9 = v6701;

    // 0x141e4e5b3: add rsi, rcx
    rsi = v6701;

    // 0x141e4e5b6: mov rcx, rdx
    rcx = v6548;

    // 0x141e4e5b9: imul rcx, r9
    rcx = t184;

    // 0x141e4e5bd: add rax, rcx
    rax = t185;

    // 0x141e4e5c0: sub rsi, rcx
    rsi = t186;

    // 0x141e4e5c3: sub r9, rcx
    r9 = t187;

    // 0x141e4e5ca: add rax, rsi
    rax = v6727;

    // 0x141e4e5cd: sub r9, rsi
    r9 = v6743;

    // 0x141e4e5d0: mov r8, r10
    r8 = v6631;

    // 0x141e4e5d7: add r9, rax
    r9 = v6755;

    // 0x141e4e5e7: mov r10, qword ptr [rbp - 0x58]
    r10 = v3029;

    // 0x141e4e5eb: mov rcx, r10
    rcx = v6794;

    // 0x141e4e5ee: sub rcx, rax
    rcx = t188;

    // 0x141e4e5fb: add rsi, rcx
    rsi = t189;

    // 0x141e4e5fe: mov rcx, r12
    rcx = v5879;

    // 0x141e4e601: or rcx, r14
    rcx = t190;

    // 0x141e4e604: or rcx, r11
    rcx = v6818;

    // 0x141e4e607: or rcx, r8
    rcx = v6825;

    // 0x141e4e60a: mov r11, r8
    r11 = v6771;

    // 0x141e4e60d: or rcx, r15
    rcx = v6832;

    // 0x141e4e610: or rcx, r13
    rcx = t191;

    // 0x141e4e613: imul rcx, rsi
    rcx = t192;

    // 0x141e4e624: add rsi, rcx
    rsi = t193;

    // 0x141e4e639: mov r8, qword ptr [rbp - 0x50]
    r8 = v3042;

    // 0x141e4e63d: imul rsi, r8
    rsi = t194;

    // 0x141e4e641: imul rdx, r8
    rdx = t195;

    // 0x141e4e64f: mov rax, rdx
    rax = v6898;

    // 0x141e4e652: imul rax, r15
    rax = t196;

    // 0x141e4e656: add rax, rsi
    rax = t197;

    // 0x141e4e659: imul rdx, rcx
    rdx = t198;

    // 0x141e4e667: imul rcx, r8
    rcx = t199;

    // 0x141e4e66b: imul r8, r15
    r8 = t200;

    // 0x141e4e66f: add rcx, rdx
    rcx = t201;

    // 0x141e4e672: add r8, rdx
    r8 = t202;

    // 0x141e4e679: add rax, rcx
    rax = v6910;

    // 0x141e4e67c: sub r8, rcx
    r8 = v6940;

    // 0x141e4e683: add r8, rax
    r8 = v6952;

    // 0x141e4e697: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3068;

    // 0x141e4e69e: sub rax, rsi
    rax = v6993;

    // 0x141e4e6ab: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3055;

    // 0x141e4e6b2: sbb rcx, rdx
    rcx = v7010;

    // 0x141e4e6cf: mov rax, rbx
    rax = v6351;

    // 0x141e4e6e3: add r8, rsi
    r8 = v7000;

    // 0x141e4e6e9: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3081;

    // 0x141e4e6f0: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5442;

    // 0x141e4e6f4: sub rcx, rsi
    rcx = t203;

    // 0x141e4e6f7: mov rax, rcx
    rax = v7086;

    // 0x141e4e6fa: imul rax, r12
    rax = t204;

    // 0x141e4e6fe: add rsi, rax
    rsi = t205;

    // 0x141e4e701: mov rdx, r10
    rdx = v6794;

    // 0x141e4e704: sub rdx, rsi
    rdx = t206;

    // 0x141e4e70b: imul rdx, r14
    rdx = v7110;

    // 0x141e4e713: add rax, rdx
    rax = t207;

    // 0x141e4e716: sub rcx, rax
    rcx = t208;

    // 0x141e4e720: imul rcx, r13
    rcx = t209;

    // 0x141e4e728: lea rax, [rsi + rdx]
    rax = t210;

    // 0x141e4e72c: add rax, rcx
    rax = t211;

    // 0x141e4e738: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2941;

    // 0x141e4e73f: mov eax, edx
    rax = t212;

    // 0x141e4e741: and eax, esi
    rax = t213;

    // 0x141e4e743: mov ecx, edx
    rcx = t214;

    // 0x141e4e745: and ecx, 0x14fdc2
    rcx = t215;

    // 0x141e4e74b: add ecx, ecx
    rcx = t216;

    // 0x141e4e74d: lea r12d, [rdx + 0x34fdc2]
    r12 = t217;

    // 0x141e4e754: and r12d, esi
    r12 = t218;

    // 0x141e4e757: neg ecx
    rcx = t219;

    // 0x141e4e759: lea ebx, [rdx + rcx]
    rbx = t220;

    // 0x141e4e75c: add ebx, 0x34fdc2
    rbx = t221;

    // 0x141e4e762: and ebx, esi
    rbx = t222;

    // 0x141e4e764: mov r15, rdx
    r15 = v7209;

    // 0x141e4e767: shr r15, 0x16
    r15 = t223;

    // 0x141e4e76b: mov r13d, r15d
    r13 = t224;

    // 0x141e4e76e: and r13d, esi
    r13 = t225;

    // 0x141e4e771: mov rcx, rdx
    rcx = v7209;

    // 0x141e4e774: shr rcx, 0x15
    rcx = t226;

    // 0x141e4e778: and ecx, 0x1e2913
    rcx = t227;

    // 0x141e4e783: seta dil
    rdi = t228;

    // 0x141e4e78a: adc r15d, 0xf1489
    r15 = t229;

    // 0x141e4e791: mov eax, r15d
    rax = t229;

    // 0x141e4e794: sub eax, ecx
    rax = t230;

    // 0x141e4e796: sub eax, edi
    rax = t231;

    // 0x141e4e798: mov r12d, eax
    r12 = t231;

    // 0x141e4e79b: shl rax, 0x16
    rax = t232;

    // 0x141e4e79f: or rbx, rax
    rbx = t233;

    // 0x141e4e7a2: and r12d, esi
    r12 = t234;

    // 0x141e4e7a5: and r15d, esi
    r15 = t235;

    // 0x141e4e7a8: mov rax, rdx
    rax = v7209;

    // 0x141e4e7ab: shr rax, 0x2c
    rax = t236;

    // 0x141e4e7af: shr rdx, 0x2b
    rdx = t237;

    // 0x141e4e7b3: and edx, 0xc542a
    rdx = t238;

    // 0x141e4e7be: seta sil
    rsi = t239;

    // 0x141e4e7cc: mov r14, qword ptr [rbp - 0x110]
    r14 = v3908;

    // 0x141e4e7d3: mov r10, qword ptr [rbp - 0x108]
    r10 = v4110;

    // 0x141e4e7de: add ecx, edi
    rcx = t240;

    // 0x141e4e7e0: neg ecx
    rcx = t241;

    // 0x141e4e7eb: sete r12b
    r12 = t242;

    // 0x141e4e7ef: and r12d, edi
    r12 = t243;

    // 0x141e4e7f2: or r12d, esi
    r12 = t244;

    // 0x141e4e7f5: or r12d, edx
    r12 = t245;

    // 0x141e4e7fb: mov rcx, qword ptr [rbp - 0x130]
    rcx = v2673;

    // 0x141e4e802: mov r14, qword ptr [rbp - 0x60]
    r14 = v5621;

    // 0x141e4e809: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5842;

    // 0x141e4e814: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5964;

    // 0x141e4e81f: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6330;

    // 0x141e4e82d: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6494;

    // 0x141e4e838: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6637;

    // 0x141e4e84d: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6869;

    // 0x141e4e858: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6972;

    // 0x141e4e871: mov r11, rcx
    r11 = v7529;

    // 0x141e4e874: adc eax, 0
    rax = t246;

    // 0x141e4e877: sub eax, r12d
    rax = t247;

    // 0x141e4e884: and rcx, rbx
    rcx = t248;

    // 0x141e4e887: sub rcx, qword ptr [rbp - 0x20]
    rcx = t249;

    // 0x141e4e88b: add eax, 0xe2a15
    rax = t250;

    // 0x141e4e890: shl rax, 0x2c
    rax = t251;

    // 0x141e4e894: add rcx, rax
    rcx = t252;

    // 0x141e4e897: sub rcx, qword ptr [rbp - 0x58]
    rcx = t253;

    // 0x141e4e89b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7171;

    // 0x141e4e89f: sub rcx, rdx
    rcx = t254;

    // 0x141e4e8a2: mov rax, qword ptr [rbp - 0xa8]
    rax = v7152;

    // 0x141e4e8a9: sub rax, rdx
    rax = t255;

    // 0x141e4e8ac: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4890;

    // 0x141e4e8b4: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7188;

    // 0x141e4e8b8: add rdx, rcx
    rdx = v7763;

    // 0x141e4e8bb: sub rax, rcx
    rax = v7749;

    // 0x141e4e8be: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4965;

    // 0x141e4e8c2: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5818;

    // 0x141e4e8c6: or rcx, rdi
    rcx = v7781;

    // 0x141e4e8cd: add rax, rdx
    rax = v7765;

    // 0x141e4e8f6: sub rcx, rax
    rcx = v7829;

    // 0x141e4e8f9: add rax, qword ptr [rbp - 0xc8]
    rax = v2792;

    // 0x141e4e90d: mov r9, qword ptr [rbp - 0x18]
    r9 = v5352;

    // 0x141e4e915: add rdx, rcx
    rdx = v7849;

    // 0x141e4e931: mov r8, qword ptr [rbp - 0x80]
    r8 = v3377;

    // 0x141e4e935: imul r10, r8
    r10 = t256;

    // 0x141e4e943: imul r8, rax
    r8 = t257;

    // 0x141e4e951: add rax, r8
    rax = t258;

    // 0x141e4e954: imul rax, qword ptr [rbp - 0x28]
    rax = v7908;

    // 0x141e4e959: sub r8, rax
    r8 = t259;

    // 0x141e4e966: add rcx, r8
    rcx = t260;

    // 0x141e4e969: imul rcx, qword ptr [rbp - 0xb8]
    rcx = t261;

    // 0x141e4e971: sub r8, rcx
    r8 = t262;

    // 0x141e4e97e: add rdx, r8
    rdx = t263;

    // 0x141e4e985: sub r8, rdx
    r8 = v7942;

    // 0x141e4e992: add rsi, r8
    rsi = t264;

    // 0x141e4e999: sub r8, rsi
    r8 = v7964;

    // 0x141e4e9a6: add rdi, r8
    rdi = t265;

    // 0x141e4e9ad: sub r8, rdi
    r8 = v7986;

    // 0x141e4e9b0: mov r9, r8
    r9 = v8008;

    // 0x141e4e9bd: add r8, r9
    r8 = t266;

    // 0x141e4e9c5: mov r9, r10
    r9 = v7896;

    // 0x141e4e9c8: add r9, qword ptr [rbp - 0x118]
    r9 = t267;

    // 0x141e4e9cf: add r9, rax
    r9 = t268;

    // 0x141e4e9d2: add r9, rcx
    r9 = t269;

    // 0x141e4e9d5: add r9, rdx
    r9 = v8050;

    // 0x141e4e9d8: add r9, rsi
    r9 = v8058;

    // 0x141e4e9db: add r9, rdi
    r9 = v8066;

    // 0x141e4e9de: add r9, r8
    r9 = v8074;

    // 0x141e4e9eb: add rax, r9
    rax = t270;

    // 0x141e4e9ee: add rax, r14
    rax = t271;

    // 0x141e4e9f1: mov r12, r11
    r12 = v7668;

    // 0x141e4e9fb: pop rbp
    rbp = v2057;

    // 0x14045762d: mov rsp, r12
    rsp = v8108;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7544;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7557;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    r9 = v7570;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7583;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7596;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6777;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7620;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7633;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7796;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140146684: mov rsi, r8
    rsi = v8142;

    // 0x140146687: mov rdi, rdx
    rdi = v8192;

    // 0x14014668a: shl r9, 2
    r9 = t272;

    // 0x14014668e: or r9, rcx
    r9 = t273;

    // 0x14014669b: mov rdx, r9
    rdx = v8329;

    // 0x14014669e: imul rdx, rax
    rdx = t274;

    // 0x1401466a2: mov r15, rdx
    r15 = v8340;

    // 0x1401466a5: shr r15, 0x20
    r15 = t275;

    // 0x1401466a9: mov rcx, rdx
    rcx = v8340;

    // 0x1401466ac: shr rcx, 0x3c
    rcx = t276;

    // 0x1401466b0: shr r15, cl
    r15 = t277;

    // 0x1401466b3: xor r15, rdx
    r15 = t278;

    // 0x1401466b6: imul r15, rax
    r15 = t279;

    // 0x1401466ba: xor r15, r9
    r15 = t280;

    // 0x1401466bd: movzx ebx, word ptr [rdi + 0x3e]
    rbx = 0x0;

    // 0x1401466c1: imul ebp, r15d, 0x3f7e
    rbp = t281;

    // 0x1401466c8: mov eax, ebp
    rax = t281;

    // 0x1401466ca: xor eax, ebx
    rax = t281;

    // 0x1401466cc: movzx eax, ax
    rax = t282;

    // 0x14014673f: imul ebp, r15d, 0xffffeb8d
    rbp = t283;

    // 0x140146746: mov eax, ebp
    rax = t283;

    // 0x140146748: xor eax, ebx
    rax = t283;

    // 0x14014674a: movzx eax, ax
    rax = t284;

    // 0x140146779: mov r12, rax
    r12 = v8443;

    // 0x14014677c: mov ecx, ebp
    rcx = t283;

    // 0x14014677e: xor ecx, eax
    rcx = t283;

    // 0x140146780: movzx eax, cx
    rax = t285;

    // 0x140146783: mov r13, rsi
    r13 = v8318;

    // 0x140146791: lea r14, [rbx + r12]
    r14 = 0x0;

    // 0x14014679f: imul rax, r15
    rax = t286;

    // 0x1401467ad: xor r9, rcx
    r9 = t287;

    // 0x1401467b0: xor r9, rax
    r9 = t288;

    // 0x1401467bd: imul rax, r15
    rax = t289;

    // 0x1401467c8: sub r10, rax
    r10 = t290;

    // 0x1401467cb: mov rcx, rsi
    rcx = v8318;

    // 0x1401467ce: mov rdx, r9
    rdx = v8506;

    // 0x1401467d1: mov r8, r14
    r8 = v8489;

    // 0x1401467d4: call r10
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t291;
    *(uint8_t*)0x7fff001fee4e = t292;
    *(uint8_t*)0x7fff001fee4d = t293;
    *(uint8_t*)0x7fff001fee4c = t294;
    *(uint8_t*)0x7fff001fee4b = t295;
    *(uint8_t*)0x7fff001fee4a = t296;
    *(uint8_t*)0x7fff001fee49 = t297;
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
    *(uint8_t*)0x7fff001fee77 = t298;
    *(uint8_t*)0x7fff001fee76 = t299;
    *(uint8_t*)0x7fff001fee75 = t300;
    *(uint8_t*)0x7fff001fee74 = t301;
    *(uint8_t*)0x7fff001fee73 = t302;
    *(uint8_t*)0x7fff001fee72 = t303;
    *(uint8_t*)0x7fff001fee71 = t304;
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
    *(uint8_t*)0x7fff001fee97 = t305;
    *(uint8_t*)0x7fff001fee96 = t306;
    *(uint8_t*)0x7fff001fee95 = t307;
    *(uint8_t*)0x7fff001fee94 = t308;
    *(uint8_t*)0x7fff001fee93 = t309;
    *(uint8_t*)0x7fff001fee92 = t310;
    *(uint8_t*)0x7fff001fee91 = t311;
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
    *(uint8_t*)0x7fff001feecf = t312;
    *(uint8_t*)0x7fff001feece = t313;
    *(uint8_t*)0x7fff001feecd = t314;
    *(uint8_t*)0x7fff001feecc = t315;
    *(uint8_t*)0x7fff001feecb = t316;
    *(uint8_t*)0x7fff001feeca = t317;
    *(uint8_t*)0x7fff001feec9 = t318;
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
    *(uint8_t*)0x7fff001fee27 = t319;
    *(uint8_t*)0x7fff001fee26 = t320;
    *(uint8_t*)0x7fff001fee25 = t321;
    *(uint8_t*)0x7fff001fee24 = t322;
    *(uint8_t*)0x7fff001fee23 = t323;
    *(uint8_t*)0x7fff001fee22 = t324;
    *(uint8_t*)0x7fff001fee21 = t325;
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
    *(uint8_t*)0x7fff001fef2f = t326;
    *(uint8_t*)0x7fff001fef2e = t327;
    *(uint8_t*)0x7fff001fef2d = t328;
    *(uint8_t*)0x7fff001fef2c = t329;
    *(uint8_t*)0x7fff001fef2b = t330;
    *(uint8_t*)0x7fff001fef2a = t331;
    *(uint8_t*)0x7fff001fef29 = t332;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t333;
    *(uint8_t*)0x7fff001fef3e = t334;
    *(uint8_t*)0x7fff001fef3d = t335;
    *(uint8_t*)0x7fff001fef3c = t336;
    *(uint8_t*)0x7fff001fef3b = t337;
    *(uint8_t*)0x7fff001fef3a = t338;
    *(uint8_t*)0x7fff001fef39 = t339;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t340;
    *(uint8_t*)0x7fff001fef46 = t341;
    *(uint8_t*)0x7fff001fef45 = t342;
    *(uint8_t*)0x7fff001fef44 = t343;
    *(uint8_t*)0x7fff001fef43 = t344;
    *(uint8_t*)0x7fff001fef42 = t345;
    *(uint8_t*)0x7fff001fef41 = t346;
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
    *(uint8_t*)0x7fff001fef67 = t347;
    *(uint8_t*)0x7fff001fef66 = t348;
    *(uint8_t*)0x7fff001fef65 = t349;
    *(uint8_t*)0x7fff001fef64 = t350;
    *(uint8_t*)0x7fff001fef63 = t351;
    *(uint8_t*)0x7fff001fef62 = t352;
    *(uint8_t*)0x7fff001fef61 = t353;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t354;
    *(uint8_t*)0x7fff001fef96 = t355;
    *(uint8_t*)0x7fff001fef95 = t356;
    *(uint8_t*)0x7fff001fef94 = t357;
    *(uint8_t*)0x7fff001fef93 = t358;
    *(uint8_t*)0x7fff001fef92 = t359;
    *(uint8_t*)0x7fff001fef91 = t360;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t361;
    *(uint8_t*)0x7fff001fef9e = t362;
    *(uint8_t*)0x7fff001fef9d = t363;
    *(uint8_t*)0x7fff001fef9c = t364;
    *(uint8_t*)0x7fff001fef9b = t365;
    *(uint8_t*)0x7fff001fef9a = t366;
    *(uint8_t*)0x7fff001fef99 = t367;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t368;
    *(uint8_t*)0x7fff001fefb6 = t369;
    *(uint8_t*)0x7fff001fefb5 = t370;
    *(uint8_t*)0x7fff001fefb4 = t371;
    *(uint8_t*)0x7fff001fefb3 = t372;
    *(uint8_t*)0x7fff001fefb2 = t373;
    *(uint8_t*)0x7fff001fefb1 = t374;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14042780c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141c1fc6b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141c1fc7c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141e4d8ef: push rbp
    *(uint8_t*)0x7fff001fee37 = t347;
    *(uint8_t*)0x7fff001fee36 = t348;
    *(uint8_t*)0x7fff001fee35 = t349;
    *(uint8_t*)0x7fff001fee34 = t350;
    *(uint8_t*)0x7fff001fee33 = t351;
    *(uint8_t*)0x7fff001fee32 = t352;
    *(uint8_t*)0x7fff001fee31 = t353;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e4d8fe: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xf5;
    *(uint8_t*)0x7fff001fed6e = 0xcf;
    *(uint8_t*)0x7fff001fed6d = 0x1e;
    *(uint8_t*)0x7fff001fed6c = 0x4f;
    *(uint8_t*)0x7fff001fed6b = 0x23;
    *(uint8_t*)0x7fff001fed6a = 0xf2;
    *(uint8_t*)0x7fff001fed69 = 0x5a;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x141e4d90a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t375;
    *(uint8_t*)0x7fff001fedce = t376;
    *(uint8_t*)0x7fff001fedcd = t377;
    *(uint8_t*)0x7fff001fedcc = t378;
    *(uint8_t*)0x7fff001fedcb = t379;
    *(uint8_t*)0x7fff001fedca = t380;
    *(uint8_t*)0x7fff001fedc9 = t381;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x141e4d913: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t382;
    *(uint8_t*)0x7fff001feda6 = t383;
    *(uint8_t*)0x7fff001feda5 = t384;
    *(uint8_t*)0x7fff001feda4 = t385;
    *(uint8_t*)0x7fff001feda3 = t386;
    *(uint8_t*)0x7fff001feda2 = t387;
    *(uint8_t*)0x7fff001feda1 = t388;
    *(uint64_t*)0x7fff001feda0 = v2818;

    // 0x141e4d91f: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2831;

    // 0x141e4d923: mov r9d, dword ptr [r12 + 0x50]
    *(bytes<0>*)<sym> = t389;

    // 0x141e4d93c: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xbd4058e2747b461c;

    // 0x141e4d991: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v2922;

    // 0x141e4d9b7: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t390;
    *(uint8_t*)0x7fff001fed96 = t391;
    *(uint8_t*)0x7fff001fed95 = t392;
    *(uint8_t*)0x7fff001fed94 = t393;
    *(uint8_t*)0x7fff001fed93 = t394;
    *(uint8_t*)0x7fff001fed92 = t395;
    *(uint8_t*)0x7fff001fed91 = t396;
    *(uint64_t*)0x7fff001fed90 = v2951;

    // 0x141e4d9c6: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v2964;

    // 0x141e4d9d2: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t397;
    *(uint8_t*)0x7fff001fed3e = t398;
    *(uint8_t*)0x7fff001fed3d = t399;
    *(uint8_t*)0x7fff001fed3c = t400;
    *(uint8_t*)0x7fff001fed3b = t401;
    *(uint8_t*)0x7fff001fed3a = t402;
    *(uint8_t*)0x7fff001fed39 = t403;
    *(uint64_t*)0x7fff001fed38 = v2977;

    // 0x141e4d9e1: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t404;
    *(uint8_t*)0x7fff001fed36 = t405;
    *(uint8_t*)0x7fff001fed35 = t406;
    *(uint8_t*)0x7fff001fed34 = t407;
    *(uint8_t*)0x7fff001fed33 = t408;
    *(uint8_t*)0x7fff001fed32 = t409;
    *(uint8_t*)0x7fff001fed31 = t410;
    *(uint64_t*)0x7fff001fed30 = v2990;

    // 0x141e4d9f0: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t411;
    *(uint8_t*)0x7fff001fed9e = t412;
    *(uint8_t*)0x7fff001fed9d = t413;
    *(uint8_t*)0x7fff001fed9c = t414;
    *(uint8_t*)0x7fff001fed9b = t415;
    *(uint8_t*)0x7fff001fed9a = t416;
    *(uint8_t*)0x7fff001fed99 = t417;
    *(uint64_t*)0x7fff001fed98 = v3003;

    // 0x141e4d9ff: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3016;

    // 0x141e4da0b: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t418;
    *(uint8_t*)0x7fff001fedde = t419;
    *(uint8_t*)0x7fff001feddd = t420;
    *(uint8_t*)0x7fff001feddc = t421;
    *(uint8_t*)0x7fff001feddb = t422;
    *(uint8_t*)0x7fff001fedda = t423;
    *(uint8_t*)0x7fff001fedd9 = t424;
    *(uint64_t*)0x7fff001fedd8 = v3029;

    // 0x141e4da17: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t425;
    *(uint8_t*)0x7fff001fede6 = t426;
    *(uint8_t*)0x7fff001fede5 = t427;
    *(uint8_t*)0x7fff001fede4 = t428;
    *(uint8_t*)0x7fff001fede3 = t429;
    *(uint8_t*)0x7fff001fede2 = t430;
    *(uint8_t*)0x7fff001fede1 = t431;
    *(uint64_t*)0x7fff001fede0 = v3042;

    // 0x141e4da23: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3055;

    // 0x141e4da32: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3068;

    // 0x141e4da41: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t432;
    *(uint8_t*)0x7fff001fed8e = t433;
    *(uint8_t*)0x7fff001fed8d = t434;
    *(uint8_t*)0x7fff001fed8c = t435;
    *(uint8_t*)0x7fff001fed8b = t436;
    *(uint8_t*)0x7fff001fed8a = t437;
    *(uint8_t*)0x7fff001fed89 = t438;
    *(uint64_t*)0x7fff001fed88 = v3081;

    // 0x141e4da48: mov qword ptr [rdx + rax], r8
    *(uint64_t*)0x7fff001fecf0 = v2922;

    // 0x141e4da65: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xe81f26b6f2d6d8c;

    // 0x141e4da75: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2883;

    // 0x141e4dac3: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v2947;

    // 0x141e4daca: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3252;

    // 0x141e4dae4: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t439;
    *(uint8_t*)0x7fff001fed76 = t440;
    *(uint8_t*)0x7fff001fed75 = t441;
    *(uint8_t*)0x7fff001fed74 = t442;
    *(uint8_t*)0x7fff001fed73 = t443;
    *(uint8_t*)0x7fff001fed72 = t444;
    *(uint8_t*)0x7fff001fed71 = t445;
    *(uint64_t*)0x7fff001fed70 = v2941;

    // 0x141e4db08: shr r9d, 0x1f
    *(bytes<0>*)<sym> = t446;

    // 0x141e4db13: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x141e4db51: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t447;
    *(uint8_t*)0x7fff001fee16 = t448;
    *(uint8_t*)0x7fff001fee15 = t449;
    *(uint8_t*)0x7fff001fee14 = t450;
    *(uint8_t*)0x7fff001fee13 = t451;
    *(uint8_t*)0x7fff001fee12 = t452;
    *(uint8_t*)0x7fff001fee11 = t453;
    *(uint64_t*)0x7fff001fee10 = v3425;

    // 0x141e4db76: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t454;
    *(uint8_t*)0x7fff001fedb6 = t455;
    *(uint8_t*)0x7fff001fedb5 = t456;
    *(uint8_t*)0x7fff001fedb4 = t457;
    *(uint8_t*)0x7fff001fedb3 = t458;
    *(uint8_t*)0x7fff001fedb2 = t459;
    *(uint8_t*)0x7fff001fedb1 = t460;
    *(uint64_t*)0x7fff001fedb0 = v3377;

    // 0x141e4db8a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t461;
    *(uint8_t*)0x7fff001fedfe = t462;
    *(uint8_t*)0x7fff001fedfd = t463;
    *(uint8_t*)0x7fff001fedfc = t464;
    *(uint8_t*)0x7fff001fedfb = t465;
    *(uint8_t*)0x7fff001fedfa = t466;
    *(uint8_t*)0x7fff001fedf9 = t467;
    *(uint64_t*)0x7fff001fedf8 = v3514;

    // 0x141e4dba2: cmp rdi, r8
    *(bytes<0>*)<sym> = 0xf5df2f95365964cd;

    // 0x141e4dba5: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141e4dbb6: cmp rdi, r8
    *(bytes<0>*)<sym> = 0xf5df2f95365964ce;

    // 0x141e4dc47: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v3411;

    // 0x141e4dc69: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t468;
    *(uint8_t*)0x7fff001fed4e = t469;
    *(uint8_t*)0x7fff001fed4d = t470;
    *(uint8_t*)0x7fff001fed4c = t471;
    *(uint8_t*)0x7fff001fed4b = t472;
    *(uint8_t*)0x7fff001fed4a = t473;
    *(uint8_t*)0x7fff001fed49 = t474;
    *(uint64_t*)0x7fff001fed48 = v3796;

    // 0x141e4dc95: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v3768;

    // 0x141e4dcb9: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t475;
    *(uint8_t*)0x7fff001fed26 = t476;
    *(uint8_t*)0x7fff001fed25 = t477;
    *(uint8_t*)0x7fff001fed24 = t478;
    *(uint8_t*)0x7fff001fed23 = t479;
    *(uint8_t*)0x7fff001fed22 = t480;
    *(uint8_t*)0x7fff001fed21 = t481;
    *(uint64_t*)0x7fff001fed20 = v3908;

    // 0x141e4dd72: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0x66;
    *(uint64_t*)0x7fff001fed28 = v4110;

    // 0x141e4ddb5: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2847;

    // 0x141e4ddde: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4233;

    // 0x141e4dde6: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t482;
    *(uint8_t*)0x7fff001fed56 = t483;
    *(uint8_t*)0x7fff001fed55 = t484;
    *(uint8_t*)0x7fff001fed54 = t485;
    *(uint8_t*)0x7fff001fed53 = t486;
    *(uint8_t*)0x7fff001fed52 = t487;
    *(uint8_t*)0x7fff001fed51 = t488;
    *(uint64_t*)0x7fff001fed50 = v4246;

    // 0x141e4ddf0: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t489;
    *(uint8_t*)0x7fff001fee26 = t490;
    *(uint8_t*)0x7fff001fee25 = t491;
    *(uint8_t*)0x7fff001fee24 = t492;
    *(uint8_t*)0x7fff001fee23 = t493;
    *(uint8_t*)0x7fff001fee22 = t494;
    *(uint8_t*)0x7fff001fee21 = t495;
    *(uint64_t*)0x7fff001fee20 = v4261;

    // 0x141e4ded7: mov qword ptr [rcx + r8], rdi
    *(uint8_t*)0x7fff001fecf7 = t496;
    *(uint8_t*)0x7fff001fecf6 = t497;
    *(uint8_t*)0x7fff001fecf5 = t498;
    *(uint8_t*)0x7fff001fecf4 = t499;
    *(uint8_t*)0x7fff001fecf3 = t500;
    *(uint8_t*)0x7fff001fecf2 = t501;
    *(uint8_t*)0x7fff001fecf1 = t502;
    *(uint64_t*)0x7fff001fecf0 = v4502;

    // 0x141e4def2: cmp r14, rax
    *(bytes<0>*)<sym> = t503;

    // 0x141e4defd: movzx eax, bl
    *(bytes<0>*)<sym> = t504;
    *(bytes<0>*)<sym> = t505;

    // 0x141e4df00: and ecx, eax
    *(bytes<0>*)<sym> = t506;

    // 0x141e4df05: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t507;
    *(uint8_t*)0x7fff001fed7e = t508;
    *(uint8_t*)0x7fff001fed7d = t509;
    *(uint8_t*)0x7fff001fed7c = t510;
    *(uint8_t*)0x7fff001fed7b = t511;
    *(uint8_t*)0x7fff001fed7a = t512;
    *(uint8_t*)0x7fff001fed79 = t513;
    *(uint64_t*)0x7fff001fed78 = v4561;

    // 0x141e4dff7: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t514;
    *(uint8_t*)0x7fff001fed5e = t515;
    *(uint8_t*)0x7fff001fed5d = t516;
    *(uint8_t*)0x7fff001fed5c = t517;
    *(uint8_t*)0x7fff001fed5b = t518;
    *(uint8_t*)0x7fff001fed5a = t519;
    *(uint8_t*)0x7fff001fed59 = t520;
    *(uint64_t*)0x7fff001fed58 = v4842;

    // 0x141e4e022: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4890;

    // 0x141e4e05e: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4965;

    // 0x141e4e06c: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x50;
    *(uint8_t*)0x7fff001fed46 = 0x83;
    *(uint8_t*)0x7fff001fed45 = 0x64;
    *(uint8_t*)0x7fff001fed44 = 0xfd;
    *(uint8_t*)0x7fff001fed43 = 0x15;
    *(uint8_t*)0x7fff001fed42 = 0x89;
    *(uint8_t*)0x7fff001fed41 = 0x32;
    *(uint64_t*)0x7fff001fed40 = v4994;

    // 0x141e4e076: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t521;
    *(uint8_t*)0x7fff001fee26 = t522;
    *(uint8_t*)0x7fff001fee25 = t523;
    *(uint8_t*)0x7fff001fee24 = t524;
    *(uint8_t*)0x7fff001fee23 = t525;
    *(uint8_t*)0x7fff001fee22 = t526;
    *(uint8_t*)0x7fff001fee21 = t527;
    *(uint64_t*)0x7fff001fee20 = v4888;

    // 0x141e4e096: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5049;

    // 0x141e4e1a1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5352;

    // 0x141e4e1c5: mov dword ptr [rbp - 0xac], r10d
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x141e4e206: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t528;
    *(uint8_t*)0x7fff001fee16 = t529;
    *(uint8_t*)0x7fff001fee15 = t530;
    *(uint8_t*)0x7fff001fee14 = t531;
    *(uint8_t*)0x7fff001fee13 = t532;
    *(uint8_t*)0x7fff001fee12 = t533;
    *(uint8_t*)0x7fff001fee11 = t534;
    *(uint64_t*)0x7fff001fee10 = v5442;

    // 0x141e4e27c: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5576;

    // 0x141e4e283: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t535;
    *(uint8_t*)0x7fff001fedd6 = t536;
    *(uint8_t*)0x7fff001fedd5 = t537;
    *(uint8_t*)0x7fff001fedd4 = t538;
    *(uint8_t*)0x7fff001fedd3 = t539;
    *(uint8_t*)0x7fff001fedd2 = t540;
    *(uint8_t*)0x7fff001fedd1 = t541;
    *(uint64_t*)0x7fff001fedd0 = v5621;

    // 0x141e4e316: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5818;

    // 0x141e4e31d: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t542;
    *(uint8_t*)0x7fff001fedae = t543;
    *(uint8_t*)0x7fff001fedad = t544;
    *(uint8_t*)0x7fff001fedac = t545;
    *(uint8_t*)0x7fff001fedab = t546;
    *(uint8_t*)0x7fff001fedaa = t547;
    *(uint8_t*)0x7fff001feda9 = t548;
    *(uint64_t*)0x7fff001feda8 = v5842;

    // 0x141e4e372: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t549;
    *(uint8_t*)0x7fff001feda6 = t550;
    *(uint8_t*)0x7fff001feda5 = t551;
    *(uint8_t*)0x7fff001feda4 = t552;
    *(uint8_t*)0x7fff001feda3 = t553;
    *(uint8_t*)0x7fff001feda2 = t554;
    *(uint8_t*)0x7fff001feda1 = t555;
    *(uint64_t*)0x7fff001feda0 = v5964;

    // 0x141e4e37f: mov r11d, ebx
    *(bytes<0>*)<sym> = t556;

    // 0x141e4e382: and r11d, r8d
    *(bytes<0>*)<sym> = t557;

    // 0x141e4e392: mov eax, r9d
    *(bytes<0>*)<sym> = t558;

    // 0x141e4e395: or eax, r10d
    *(bytes<0>*)<sym> = t559;

    // 0x141e4e398: lea r14d, [rbx - 1]
    *(bytes<0>*)<sym> = t560;

    // 0x141e4e39c: and r14d, r8d
    *(bytes<0>*)<sym> = t561;

    // 0x141e4e3a1: cmp r14d, r8d
    *(bytes<0>*)<sym> = t562;

    // 0x141e4e3aa: cmp r11d, r14d
    *(bytes<0>*)<sym> = t563;

    // 0x141e4e3b0: add r9d, esi
    *(bytes<0>*)<sym> = t564;

    // 0x141e4e3b3: lea r14d, [r9 + r10]
    *(bytes<0>*)<sym> = t565;

    // 0x141e4e3ba: and r11d, r8d
    *(bytes<0>*)<sym> = t566;

    // 0x141e4e3bd: sub r14d, eax
    *(bytes<0>*)<sym> = t567;

    // 0x141e4e3c0: sub r14d, ecx
    *(bytes<0>*)<sym> = t568;

    // 0x141e4e3c3: and r8d, r14d
    *(bytes<0>*)<sym> = t569;

    // 0x141e4e3ca: and ebx, 0x7fffffff
    *(bytes<0>*)<sym> = t570;

    // 0x141e4e3d3: cmp r11d, r10d
    *(bytes<0>*)<sym> = t571;

    // 0x141e4e3da: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t572;

    // 0x141e4e3eb: add eax, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x141e4e3ed: neg eax
    *(bytes<0>*)<sym> = t574;

    // 0x141e4e3ef: test eax, 0x7ffe0001
    *(bytes<0>*)<sym> = t575;

    // 0x141e4e3f9: cmp r8d, r11d
    *(bytes<0>*)<sym> = t576;

    // 0x141e4e411: movzx eax, sil
    *(bytes<0>*)<sym> = t577;
    *(bytes<0>*)<sym> = t578;

    // 0x141e4e458: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t579;
    *(uint8_t*)0x7fff001fed96 = t580;
    *(uint8_t*)0x7fff001fed95 = t581;
    *(uint8_t*)0x7fff001fed94 = t582;
    *(uint8_t*)0x7fff001fed93 = t583;
    *(uint8_t*)0x7fff001fed92 = t584;
    *(uint8_t*)0x7fff001fed91 = t585;
    *(uint64_t*)0x7fff001fed90 = v6330;

    // 0x141e4e4ec: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6494;

    // 0x141e4e507: movzx edx, al
    *(bytes<0>*)<sym> = t586;
    *(bytes<0>*)<sym> = t587;

    // 0x141e4e564: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t588;
    *(uint8_t*)0x7fff001fed9e = t589;
    *(uint8_t*)0x7fff001fed9d = t590;
    *(uint8_t*)0x7fff001fed9c = t591;
    *(uint8_t*)0x7fff001fed9b = t592;
    *(uint8_t*)0x7fff001fed9a = t593;
    *(uint8_t*)0x7fff001fed99 = t594;
    *(uint64_t*)0x7fff001fed98 = v6637;

    // 0x141e4e627: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t595;
    *(uint8_t*)0x7fff001fedbe = t596;
    *(uint8_t*)0x7fff001fedbd = t597;
    *(uint8_t*)0x7fff001fedbc = t598;
    *(uint8_t*)0x7fff001fedbb = t599;
    *(uint8_t*)0x7fff001fedba = t600;
    *(uint8_t*)0x7fff001fedb9 = t601;
    *(uint64_t*)0x7fff001fedb8 = v6869;

    // 0x141e4e686: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t602;
    *(uint8_t*)0x7fff001fede6 = t603;
    *(uint8_t*)0x7fff001fede5 = t604;
    *(uint8_t*)0x7fff001fede4 = t605;
    *(uint8_t*)0x7fff001fede3 = t606;
    *(uint8_t*)0x7fff001fede2 = t607;
    *(uint8_t*)0x7fff001fede1 = t608;
    *(uint64_t*)0x7fff001fede0 = v6972;

    // 0x141e4e707: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t609;
    *(uint8_t*)0x7fff001fee16 = t610;
    *(uint8_t*)0x7fff001fee15 = t611;
    *(uint8_t*)0x7fff001fee14 = t612;
    *(uint8_t*)0x7fff001fee13 = t613;
    *(uint8_t*)0x7fff001fee12 = t614;
    *(uint8_t*)0x7fff001fee11 = t615;
    *(uint64_t*)0x7fff001fee10 = v7100;

    // 0x141e4e70f: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t616;
    *(uint8_t*)0x7fff001fedde = t617;
    *(uint8_t*)0x7fff001feddd = t618;
    *(uint8_t*)0x7fff001feddc = t619;
    *(uint8_t*)0x7fff001feddb = t620;
    *(uint8_t*)0x7fff001fedda = t621;
    *(uint8_t*)0x7fff001fedd9 = t622;
    *(uint64_t*)0x7fff001fedd8 = v7129;

    // 0x141e4e719: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t623;
    *(uint8_t*)0x7fff001fed8e = t624;
    *(uint8_t*)0x7fff001fed8d = t625;
    *(uint8_t*)0x7fff001fed8c = t626;
    *(uint8_t*)0x7fff001fed8b = t627;
    *(uint8_t*)0x7fff001fed8a = t628;
    *(uint8_t*)0x7fff001fed89 = t629;
    *(uint64_t*)0x7fff001fed88 = v7152;

    // 0x141e4e724: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t630;
    *(uint8_t*)0x7fff001fedf6 = t631;
    *(uint8_t*)0x7fff001fedf5 = t632;
    *(uint8_t*)0x7fff001fedf4 = t633;
    *(uint8_t*)0x7fff001fedf3 = t634;
    *(uint8_t*)0x7fff001fedf2 = t635;
    *(uint8_t*)0x7fff001fedf1 = t636;
    *(uint64_t*)0x7fff001fedf0 = v7171;

    // 0x141e4e72f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t637;
    *(uint8_t*)0x7fff001fee06 = t638;
    *(uint8_t*)0x7fff001fee05 = t639;
    *(uint8_t*)0x7fff001fee04 = t640;
    *(uint8_t*)0x7fff001fee03 = t641;
    *(uint8_t*)0x7fff001fee02 = t642;
    *(uint8_t*)0x7fff001fee01 = t643;
    *(uint64_t*)0x7fff001fee00 = v7188;

    // 0x141e4e73f: mov eax, edx
    *(bytes<0>*)<sym> = t644;

    // 0x141e4e741: and eax, esi
    *(bytes<0>*)<sym> = t645;

    // 0x141e4e743: mov ecx, edx
    *(bytes<0>*)<sym> = t644;

    // 0x141e4e745: and ecx, 0x14fdc2
    *(bytes<0>*)<sym> = t646;

    // 0x141e4e74b: add ecx, ecx
    *(bytes<0>*)<sym> = t647;

    // 0x141e4e74d: lea r12d, [rdx + 0x34fdc2]
    *(bytes<0>*)<sym> = t648;

    // 0x141e4e754: and r12d, esi
    *(bytes<0>*)<sym> = t649;

    // 0x141e4e757: neg ecx
    *(bytes<0>*)<sym> = t650;

    // 0x141e4e759: lea ebx, [rdx + rcx]
    *(bytes<0>*)<sym> = t651;

    // 0x141e4e75c: add ebx, 0x34fdc2
    *(bytes<0>*)<sym> = t652;

    // 0x141e4e762: and ebx, esi
    *(bytes<0>*)<sym> = t653;

    // 0x141e4e76b: mov r13d, r15d
    *(bytes<0>*)<sym> = t654;

    // 0x141e4e76e: and r13d, esi
    *(bytes<0>*)<sym> = t655;

    // 0x141e4e778: and ecx, 0x1e2913
    *(bytes<0>*)<sym> = t656;

    // 0x141e4e780: cmp ebx, r12d
    *(bytes<0>*)<sym> = t657;

    // 0x141e4e787: cmp r12d, eax
    *(bytes<0>*)<sym> = t658;

    // 0x141e4e78a: adc r15d, 0xf1489
    *(bytes<0>*)<sym> = t659;

    // 0x141e4e794: sub eax, ecx
    *(bytes<0>*)<sym> = t660;

    // 0x141e4e796: sub eax, edi
    *(bytes<0>*)<sym> = t661;

    // 0x141e4e7a2: and r12d, esi
    *(bytes<0>*)<sym> = t662;

    // 0x141e4e7a5: and r15d, esi
    *(bytes<0>*)<sym> = t663;

    // 0x141e4e7b3: and edx, 0xc542a
    *(bytes<0>*)<sym> = t664;

    // 0x141e4e7bb: cmp r12d, r15d
    *(bytes<0>*)<sym> = t665;

    // 0x141e4e7da: mov qword ptr [r12 + r14], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0x66;
    *(uint64_t*)0x7fff001ff008 = v7450;

    // 0x141e4e7de: add ecx, edi
    *(bytes<0>*)<sym> = t666;

    // 0x141e4e7e0: neg ecx
    *(bytes<0>*)<sym> = t667;

    // 0x141e4e7e5: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = t668;

    // 0x141e4e7ef: and r12d, edi
    *(bytes<0>*)<sym> = t669;

    // 0x141e4e7f2: or r12d, esi
    *(bytes<0>*)<sym> = t670;

    // 0x141e4e7f5: or r12d, edx
    *(bytes<0>*)<sym> = t671;

    // 0x141e4e7f8: cmp r15d, r13d
    *(bytes<0>*)<sym> = t672;

    // 0x141e4e806: mov qword ptr [rcx], r14
    *(uint8_t*)0x7fff001fee47 = t673;
    *(uint8_t*)0x7fff001fee46 = t674;
    *(uint8_t*)0x7fff001fee45 = t675;
    *(uint8_t*)0x7fff001fee44 = t676;
    *(uint8_t*)0x7fff001fee43 = t677;
    *(uint8_t*)0x7fff001fee42 = t678;
    *(uint8_t*)0x7fff001fee41 = t679;
    *(uint64_t*)0x7fff001fee40 = v7531;

    // 0x141e4e810: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t680;
    *(uint8_t*)0x7fff001fee4e = t681;
    *(uint8_t*)0x7fff001fee4d = t682;
    *(uint8_t*)0x7fff001fee4c = t683;
    *(uint8_t*)0x7fff001fee4b = t684;
    *(uint8_t*)0x7fff001fee4a = t685;
    *(uint8_t*)0x7fff001fee49 = t686;
    *(uint64_t*)0x7fff001fee48 = v7544;

    // 0x141e4e81b: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t687;
    *(uint8_t*)0x7fff001fee76 = t688;
    *(uint8_t*)0x7fff001fee75 = t689;
    *(uint8_t*)0x7fff001fee74 = t690;
    *(uint8_t*)0x7fff001fee73 = t691;
    *(uint8_t*)0x7fff001fee72 = t692;
    *(uint8_t*)0x7fff001fee71 = t693;
    *(uint64_t*)0x7fff001fee70 = v7557;

    // 0x141e4e826: mov qword ptr [rcx + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t694;
    *(uint8_t*)0x7fff001fef2e = t695;
    *(uint8_t*)0x7fff001fef2d = t696;
    *(uint8_t*)0x7fff001fef2c = t697;
    *(uint8_t*)0x7fff001fef2b = t698;
    *(uint8_t*)0x7fff001fef2a = t699;
    *(uint8_t*)0x7fff001fef29 = t700;
    *(uint64_t*)0x7fff001fef28 = v7570;

    // 0x141e4e831: mov qword ptr [rcx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7583;

    // 0x141e4e83f: mov qword ptr [rcx + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t701;
    *(uint8_t*)0x7fff001fef66 = t702;
    *(uint8_t*)0x7fff001fef65 = t703;
    *(uint8_t*)0x7fff001fef64 = t704;
    *(uint8_t*)0x7fff001fef63 = t705;
    *(uint8_t*)0x7fff001fef62 = t706;
    *(uint8_t*)0x7fff001fef61 = t707;
    *(uint64_t*)0x7fff001fef60 = v7596;

    // 0x141e4e846: mov qword ptr [rcx + 0x128], r9
    *(uint8_t*)0x7fff001fef6f = t708;
    *(uint8_t*)0x7fff001fef6e = t709;
    *(uint8_t*)0x7fff001fef6d = t710;
    *(uint8_t*)0x7fff001fef6c = t711;
    *(uint8_t*)0x7fff001fef6b = t712;
    *(uint8_t*)0x7fff001fef6a = t713;
    *(uint8_t*)0x7fff001fef69 = t714;
    *(uint64_t*)0x7fff001fef68 = v6777;

    // 0x141e4e851: mov qword ptr [rcx + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t715;
    *(uint8_t*)0x7fff001fef96 = t716;
    *(uint8_t*)0x7fff001fef95 = t717;
    *(uint8_t*)0x7fff001fef94 = t718;
    *(uint8_t*)0x7fff001fef93 = t719;
    *(uint8_t*)0x7fff001fef92 = t720;
    *(uint8_t*)0x7fff001fef91 = t721;
    *(uint64_t*)0x7fff001fef90 = v7620;

    // 0x141e4e85c: mov qword ptr [rcx + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t722;
    *(uint8_t*)0x7fff001fef9e = t723;
    *(uint8_t*)0x7fff001fef9d = t724;
    *(uint8_t*)0x7fff001fef9c = t725;
    *(uint8_t*)0x7fff001fef9b = t726;
    *(uint8_t*)0x7fff001fef9a = t727;
    *(uint8_t*)0x7fff001fef99 = t728;
    *(uint64_t*)0x7fff001fef98 = v7633;

    // 0x141e4e863: mov qword ptr [rcx + 0x160], r8
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7066;

    // 0x141e4e86a: mov qword ptr [rcx + 0x168], r11
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7074;

    // 0x141e4e874: adc eax, 0
    *(bytes<0>*)<sym> = t729;

    // 0x141e4e877: sub eax, r12d
    *(bytes<0>*)<sym> = t730;

    // 0x141e4e88b: add eax, 0xe2a15
    *(bytes<0>*)<sym> = t731;

    // 0x141e4e8d0: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t732;
    *(uint8_t*)0x7fff001fefb6 = t733;
    *(uint8_t*)0x7fff001fefb5 = t734;
    *(uint8_t*)0x7fff001fefb4 = t735;
    *(uint8_t*)0x7fff001fefb3 = t736;
    *(uint8_t*)0x7fff001fefb2 = t737;
    *(uint8_t*)0x7fff001fefb1 = t738;
    *(uint64_t*)0x7fff001fefb0 = v7796;

    // 0x141e4e918: mov qword ptr [r11 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7863;

    // 0x140457630: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x76;
    *(uint64_t*)0x7fff001fee38 = 0x140457635;

    // 0x14045763d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x76;
    *(uint64_t*)0x7fff001feff8 = 0x140457641;

    // 0x140146674: push r15
    *(uint8_t*)0x7fff001feff7 = t739;
    *(uint8_t*)0x7fff001feff6 = t740;
    *(uint8_t*)0x7fff001feff5 = t741;
    *(uint8_t*)0x7fff001feff4 = t742;
    *(uint8_t*)0x7fff001feff3 = t743;
    *(uint8_t*)0x7fff001feff2 = t744;
    *(uint8_t*)0x7fff001feff1 = t745;
    *(uint64_t*)0x7fff001feff0 = v8172;

    // 0x140146676: push r14
    *(uint8_t*)0x7fff001fefef = t746;
    *(uint8_t*)0x7fff001fefee = t747;
    *(uint8_t*)0x7fff001fefed = t748;
    *(uint8_t*)0x7fff001fefec = t749;
    *(uint8_t*)0x7fff001fefeb = t750;
    *(uint8_t*)0x7fff001fefea = t751;
    *(uint8_t*)0x7fff001fefe9 = t752;
    *(uint64_t*)0x7fff001fefe8 = v8148;

    // 0x140146678: push r13
    *(uint8_t*)0x7fff001fefe7 = t753;
    *(uint8_t*)0x7fff001fefe6 = t754;
    *(uint8_t*)0x7fff001fefe5 = t755;
    *(uint8_t*)0x7fff001fefe4 = t756;
    *(uint8_t*)0x7fff001fefe3 = t757;
    *(uint8_t*)0x7fff001fefe2 = t758;
    *(uint8_t*)0x7fff001fefe1 = t759;
    *(uint64_t*)0x7fff001fefe0 = v8170;

    // 0x14014667a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8146;

    // 0x14014667c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t760;
    *(uint8_t*)0x7fff001fefd6 = t761;
    *(uint8_t*)0x7fff001fefd5 = t762;
    *(uint8_t*)0x7fff001fefd4 = t763;
    *(uint8_t*)0x7fff001fefd3 = t764;
    *(uint8_t*)0x7fff001fefd2 = t765;
    *(uint8_t*)0x7fff001fefd1 = t766;
    *(uint64_t*)0x7fff001fefd0 = v8156;

    // 0x14014667d: push rdi
    *(uint8_t*)0x7fff001fefcf = t767;
    *(uint8_t*)0x7fff001fefce = t768;
    *(uint8_t*)0x7fff001fefcd = t769;
    *(uint8_t*)0x7fff001fefcc = t770;
    *(uint8_t*)0x7fff001fefcb = t771;
    *(uint8_t*)0x7fff001fefca = t772;
    *(uint8_t*)0x7fff001fefc9 = t773;
    *(uint64_t*)0x7fff001fefc8 = v8188;

    // 0x14014667e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t774;
    *(uint8_t*)0x7fff001fefc6 = t775;
    *(uint8_t*)0x7fff001fefc5 = t776;
    *(uint8_t*)0x7fff001fefc4 = t777;
    *(uint8_t*)0x7fff001fefc3 = t778;
    *(uint8_t*)0x7fff001fefc2 = t779;
    *(uint8_t*)0x7fff001fefc1 = t780;
    *(uint64_t*)0x7fff001fefc0 = v8178;

    // 0x14014667f: push rbx
    *(uint8_t*)0x7fff001fefbf = t781;
    *(uint8_t*)0x7fff001fefbe = t782;
    *(uint8_t*)0x7fff001fefbd = t783;
    *(uint8_t*)0x7fff001fefbc = t784;
    *(uint8_t*)0x7fff001fefbb = t785;
    *(uint8_t*)0x7fff001fefba = t786;
    *(uint8_t*)0x7fff001fefb9 = t787;
    *(uint64_t*)0x7fff001fefb8 = v8186;

    // 0x1401466c1: imul ebp, r15d, 0x3f7e
    *(bytes<0>*)<sym> = t788;

    // 0x1401466cc: movzx eax, ax
    *(bytes<0>*)<sym> = t789;
    *(bytes<0>*)<sym> = t790;

    // 0x1401466cf: cmp eax, 0x9f12
    *(bytes<0>*)<sym> = t791;

    // 0x14014673f: imul ebp, r15d, 0xffffeb8d
    *(bytes<0>*)<sym> = t792;

    // 0x14014674a: movzx eax, ax
    *(bytes<0>*)<sym> = t793;
    *(bytes<0>*)<sym> = t794;

    // 0x14014674d: cmp eax, 0xe37d
    *(bytes<0>*)<sym> = t795;

    // 0x140146760: cmp eax, 0xfffe
    *(bytes<0>*)<sym> = 0xffff0002;

    // 0x140146767: cmp eax, 0xffff
    *(bytes<0>*)<sym> = 0xffff0001;

    // 0x140146780: movzx eax, cx
    *(bytes<0>*)<sym> = t793;
    *(bytes<0>*)<sym> = t796;

    // 0x140146786: cmp eax, 0xe37d
    *(bytes<0>*)<sym> = t797;

    // 0x1401467d4: call r10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x14;
    *(uint8_t*)0x7fff001fef89 = 0x67;
    *(uint64_t*)0x7fff001fef88 = 0x1401467d7;

    // 0xacb141101a6bb9d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0xacb141101a6bb9d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0xacb141101a6bb9d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0xacb141101a6bb9da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0xacb141101a6bb9dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0xacb141101a6bb9de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0xacb141101a6bb9e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0xacb141101a6bb9e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0xacb141101a6bb9e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0xacb141101a6bb9e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0xacb141101a6bb9e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0xacb141101a6bb9ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0xacb141101a6bb9ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0xacb141101a6bb9ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0xacb141101a6bb9f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0xacb141101a6bb9f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0xacb141101a6bb9f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0xacb141101a6bb9f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0xacb141101a6bb9f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0xacb141101a6bb9fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0xacb141101a6bb9fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0xacb141101a6bb9fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0xacb141101a6bba00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0xacb141101a6bba02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0xacb141101a6bba04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0xacb141101a6bba06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0xacb141101a6bba08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0xacb141101a6bba0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0xacb141101a6bba0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0xacb141101a6bba0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0xacb141101a6bba10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0xacb141101a6bba12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0xacb141101a6bba14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0xacb141101a6bba16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0xacb141101a6bba18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0xacb141101a6bba1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0xacb141101a6bba1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0xacb141101a6bba1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0xacb141101a6bba20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0xacb141101a6bba22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0xacb141101a6bba24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0xacb141101a6bba26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0xacb141101a6bba28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;
```
