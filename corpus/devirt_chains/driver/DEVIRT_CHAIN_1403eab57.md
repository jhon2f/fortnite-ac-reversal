# Devirtualized pseudocode — chain driver_1403eab57

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403eab57` |
| seed | `0x3dbd1f45e2a9ed9` |
| insns_emulated | `3715` |
| expected_insns | `1171` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x152abe79db8fc1e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1112 |
| raw mem_writes | 6198 |
| stmts after lifting | 2430 |
| constant-only writes before fold | 1230 |
| constant-only writes after fold  | 1230 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 609 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0x152abe79db8e8ba
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x152abe79db8fc20
```

## CSE common sub-expressions

```
    t1 = (v2818 * v2792)
    t2 = (v2901 * v2792)
    t3 = (v2903 + v2782)
    t4 = (v2907 + 0xfffffffffffffe70)
    t5 = (v2915 - v2811)
    t6 = (v2931 + v2923)
    t7 = (v2811 + v2824)
    t8 = (v2945 + v2941)
    t9 = (v3553 + v3853)
   t10 = zext<?>(v4022)
   t11 = zext<?>(v4025)
   t12 = zext<?>(v4033)
   t13 = (0x69ca2d07 + v3471)
   t14 = (v4042 - v4034)
   t15 = (v4094 & v4092)
   t16 = (v4044 & v4092)
   t17 = (v4110 >> 0x23)
   t18 = (v4009 >> 0x22)
   t19 = zext<?>(v4126)
   t20 = (v4046 & v4092)
   t21 = concat(0x0, (((~(v4150) & ~(v4154)) == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v4158)
   t23 = zext<?>(v4174)
   t24 = zext<?>(v4183)
   t25 = zext<?>(v4192)
   t26 = (v4193 << 0x23)
   t27 = (v4201 | v4134)
   t28 = (v4365 & v4363)
   t29 = (0x28 + v4350)
   t30 = (v4374 & v4363)
   t31 = (v4350 >> 0x2a)
   t32 = zext<?>(v4398)
   t33 = (v4399 << 0x2a)
   t34 = (v4407 | v4376)
   t35 = (v4421 - v4414)
   t36 = (v4437 - v4414)
   t37 = (v4480 & v4363)
   t38 = (0x28 + v4467)
   t39 = (v4489 & v4363)
   t40 = (v4467 >> 0x2a)
   t41 = zext<?>(v4513)
   t42 = (v4514 << 0x2a)
   t43 = (v4522 | v4491)
   t44 = (v4536 - v4529)
   t45 = (v4552 - v4529)
   t46 = (v5818 ^ v5814)
   t47 = (v5820 * v5814)
   t48 = (v5831 >> 0x3c)
   t49 = (v5840 >> 0x20)
   t50 = (v5842 >> (zext<64>(extract<7:0>(v5833)) & 0x3f))
   t51 = (v5849 ^ v5827)
   t52 = (v5864 * v5814)
   t53 = (v5877 ^ v5875)
   t54 = (v5879 * v5875)
   t55 = (v5890 >> 0x3c)
   t56 = (v5899 >> 0x20)
   t57 = (v5901 >> (zext<64>(extract<7:0>(v5892)) & 0x3f))
   t58 = (v5908 ^ v5886)
   t59 = (v5915 * v5875)
   t60 = (v5871 ^ v5922)
   t61 = (v5933 ^ v5926)
   t62 = (v5944 ^ v5942)
   t63 = (v5948 * v5942)
   t64 = (v5959 >> 0x3c)
   t65 = (v5968 >> 0x20)
   t66 = (v5970 >> (zext<64>(extract<7:0>(v5961)) & 0x3f))
   t67 = (v5977 ^ v5955)
   t68 = (v5984 * v5942)
   t69 = (v5991 ^ v5922)
   t70 = (v6002 ^ v5995)
   t71 = (v6004 | v5935)
   t72 = concat(extract<63:8>(v6047), ((v6052 == 1) ? 0x1 : 0x0))
   t73 = (v6058 ^ v6056)
   t74 = (v6060 * v6056)
   t75 = (v6071 >> 0x3c)
   t76 = (v6080 >> 0x20)
   t77 = (v6082 >> (zext<64>(extract<7:0>(v6073)) & 0x3f))
   t78 = (v6089 ^ v6067)
   t79 = (v6096 * v6056)
   t80 = concat(extract<63:8>(v6047), (((v6052 == 1) ? 0x1 : 0x0) & 0x1))
   t81 = (v6103 ^ v5922)
   t82 = concat(0x0, ((v6129 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v6151)
   t84 = zext<?>(v6154)
   t85 = (v6177 ^ v6175)
   t86 = (v6181 * v6175)
   t87 = (v6192 >> 0x3c)
   t88 = (v6201 >> 0x20)
   t89 = (v6203 >> (zext<64>(extract<7:0>(v6194)) & 0x3f))
   t90 = (v6210 ^ v6188)
   t91 = (v6217 * v6175)
   t92 = (v6224 ^ v5922)
   t93 = (v6228 - v5856)
   t94 = (v6235 - v6043)
   t95 = (v6251 + v6243)
   t96 = (v6253 * v6162)
   t97 = (v6043 + v6270)
   t98 = (v6276 + v6278)
   t99 = (v6278 + v5856)
  t100 = (v6309 - v6301)
  t101 = (v6331 - v6323)
  t102 = (v6420 - v6270)
  t103 = (v6436 + v6452)
  t104 = (v6444 - v6452)
  t105 = (v6472 + v6464)
  t106 = (v6516 * v3488)
  t107 = (v6564 + v2820)
  t108 = (v6664 & v6666)
  t109 = (v6656 + v6568)
  t110 = (v6675 & v6666)
  t111 = (v6568 >> 0x23)
  t112 = zext<?>(v6732)
  t113 = (v6733 << 0x23)
  t114 = (v6758 | v6677)
  t115 = (v6765 >>a 0x11)
  t116 = (v6772 - v6779)
  t117 = (v6781 + v6789)
  t118 = (v6179 >> 0x4)
  t119 = (v6789 - v6799)
  t120 = (v6837 - v6779)
  t121 = (v6847 * v6779)
  t122 = (v6799 + v6779)
  t123 = (v6822 + v6839)
  t124 = (v6829 - v6871)
  t125 = (v6839 + v6883)
  t126 = (v6885 - v6871)
  t127 = (v6853 + v6871)
  t128 = (v6849 + v6875)
  t129 = (v6875 * v6917)
  t130 = (v6909 - v6919)
  t131 = (v6893 - v6919)
  t132 = (v6901 + v6919)
  t133 = (v6969 + v6961)
  t134 = (v6971 + v6981)
  t135 = (v7006 - v7004)
  t136 = (v7031 - v7004)
  t137 = (v7033 - v7016)
  t138 = (v7049 + v7016)
  t139 = (v7061 * v7004)
  t140 = (v7004 + v7053)
  t141 = (v7063 - v7053)
  t142 = -(v7053)
  t143 = (v7091 * v6917)
  t144 = (v7067 + v7093)
  t145 = (v7075 - v7093)
  t146 = (v7083 - v7093)
  t147 = (v7141 + v7125)
  t148 = (v7173 - v7175)
  t149 = (v7177 - v7166)
  t150 = (v7193 + v7185)
  t151 = (v7271 | v6917)
  t152 = (v7280 * v7195)
  t153 = (v7342 | v7344)
  t154 = (v7340 + v7344)
  t155 = (v7353 - v7346)
  t156 = (v7287 + v7301)
  t157 = (v7373 - v7375)
  t158 = (v7392 | v7278)
  t159 = (v7377 * v7399)
  t160 = (v7406 + v7375)
  t161 = (v7429 & v7431)
  t162 = (v7355 & v7431)
  t163 = (v7344 >> 0x2a)
  t164 = (v7340 >> 0x2a)
  t165 = zext<?>(v7461)
  t166 = zext<?>(v7464)
  t167 = zext<?>(v7480)
  t168 = (v7357 & v7431)
  t169 = zext<?>(v7506)
  t170 = (v7507 << 0x2a)
  t171 = (v7515 | v7489)
  t172 = (v7529 - v7522)
  t173 = (v7531 * v7399)
  t174 = (v7539 + v7522)
  t175 = -(v7591)
  t176 = (v7603 * v7595)
  t177 = (v7623 + v5242)
  t178 = (v7615 - v7605)
  t179 = (v7631 - v7605)
  t180 = (v7647 + v7605)
  t181 = (v7691 + v7699)
  t182 = (v7711 - v7713)
  t183 = (v7715 * v7399)
  t184 = (v7723 + v7713)
  t185 = (v7737 ^ v7735)
  t186 = (v7739 * v7735)
  t187 = (v7750 >> 0x3c)
  t188 = (v7759 >> 0x20)
  t189 = (v7761 >> (zext<64>(extract<7:0>(v7752)) & 0x3f))
  t190 = (v7768 ^ v7746)
  t191 = (v7784 ^ v7782)
  t192 = (v7786 * v7782)
  t193 = (v7797 >> 0x3c)
  t194 = (v7806 >> 0x20)
  t195 = (v7808 >> (zext<64>(extract<7:0>(v7799)) & 0x3f))
  t196 = (v7775 * v7735)
  t197 = (v7815 ^ v7793)
  t198 = (v7826 * v7782)
  t199 = (v7833 ^ v7822)
  t200 = (v7846 ^ v7844)
  t201 = (v7848 * v7844)
  t202 = (v7859 >> 0x3c)
  t203 = (v7868 >> 0x20)
  t204 = (v7870 >> (zext<64>(extract<7:0>(v7861)) & 0x3f))
  t205 = (v7884 ^ v7837)
  t206 = (v7877 ^ v7855)
  t207 = (v7893 * v7844)
  t208 = (v7900 ^ v7822)
  t209 = (v7911 ^ v7904)
  t210 = (v7913 | v7886)
  t211 = (v7929 ^ v7927)
  t212 = (v7931 * v7927)
  t213 = (v7942 >> 0x3c)
  t214 = (v7951 >> 0x20)
  t215 = (v7953 >> (zext<64>(extract<7:0>(v7944)) & 0x3f))
  t216 = (v7960 ^ v7938)
  t217 = (v7967 * v7927)
  t218 = (v7974 ^ v7822)
  t219 = (v7985 ^ v7978)
  t220 = (v7994 + v7375)
  t221 = (v7987 | v7920)
  t222 = concat(extract<63:8>(v8004), ((v8009 == 0) ? 0x1 : 0x0))
  t223 = -(v8013)
  t224 = (v8015 & v7496)
  t225 = (v8030 - v7375)
  t226 = (v8032 & v7496)
  t227 = (v8047 >> 0x2a)
  t228 = zext<?>(v8066)
  t229 = zext<?>(v8196)
  t230 = zext<?>(v8205)
  t231 = zext<?>(v8214)
  t232 = zext<?>(v8222)
  t233 = (v8230 >> 0x3f)
  t234 = zext<?>(v8239)
  t235 = concat(extract<63:8>(v8240), (extract<7:0>(v8232) & extract<7:0>(v8222)))
  t236 = concat(extract<63:8>(v8240), ((extract<7:0>(v8232) & extract<7:0>(v8222)) ^ extract<7:0>(v8222)))
  t237 = concat(extract<63:8>(v8240), (((extract<7:0>(v8232) & extract<7:0>(v8222)) ^ extract<7:0>(v8222)) ^ 0x1))
  t238 = concat(extract<63:8>(v8240), ((((extract<7:0>(v8232) & extract<7:0>(v8222)) ^ extract<7:0>(v8222)) ^ 0x1) & ((v8009 == 0) ? 0x1 : 0x0)))
  t239 = concat(extract<63:8>(v8232), (extract<7:0>(v8232) & ((((extract<7:0>(v8232) & extract<7:0>(v8222)) ^ extract<7:0>(v8222)) ^ 0x1) & ((v8009 == 0) ? 0x1 : 0x0))))
  t240 = concat(extract<63:8>(v8232), ((extract<7:0>(v8232) & ((((extract<7:0>(v8232) & extract<7:0>(v8222)) ^ extract<7:0>(v8222)) ^ 0x1) & ((v8009 == 0) ? 0x1 : 0x0))) ^ ((((extract<7:0>(v8232) & extract<7:0>(v8222)) ^ extract<7:0>(v8222)) ^ 0x1) & ((v8009 == 0) ? 0x1 : 0x0))))
  t241 = zext<?>(v8285)
  t242 = (v8286 * v7996)
  t243 = (v8292 - v8288)
  t244 = (v8294 * v7399)
  t245 = (v8288 + v3833)
  t246 = (v8316 + v8308)
  t247 = (v8318 + v8306)
  t248 = (v8347 - v8345)
  t249 = (v8361 - v8345)
  t250 = (v8363 - v8357)
  t251 = (v8381 + v8357)
  t252 = (v8395 * v8345)
  t253 = (v8345 + v8385)
  t254 = (v8397 - v8385)
  t255 = -(v8393)
  t256 = (v8425 * v8427)
  t257 = (v8401 + v8429)
  t258 = (v8409 - v8429)
  t259 = (v8417 - v8429)
  t260 = (v8479 + v8463)
  t261 = (v8673 * v8427)
  t262 = (v8663 - v8681)
  t263 = (v8693 + v8685)
  t264 = (v8715 + v8707)
  t265 = (v8707 - v8725)
  t266 = (v8757 + v8681)
  t267 = (v8773 + v8725)
  t268 = (v8797 + v8789)
  t269 = (v8799 + v8087)
  t270 = extract<63:56>(v2048)
  t271 = extract<55:48>(v2048)
  t272 = extract<47:40>(v2048)
  t273 = extract<39:32>(v2048)
  t274 = extract<31:24>(v2048)
  t275 = extract<23:16>(v2048)
  t276 = extract<15:8>(v2048)
  t277 = extract<63:56>(v2050)
  t278 = extract<55:48>(v2050)
  t279 = extract<47:40>(v2050)
  t280 = extract<39:32>(v2050)
  t281 = extract<31:24>(v2050)
  t282 = extract<23:16>(v2050)
  t283 = extract<15:8>(v2050)
  t284 = extract<63:56>(v2054)
  t285 = extract<55:48>(v2054)
  t286 = extract<47:40>(v2054)
  t287 = extract<39:32>(v2054)
  t288 = extract<31:24>(v2054)
  t289 = extract<23:16>(v2054)
  t290 = extract<15:8>(v2054)
  t291 = extract<63:56>(v2058)
  t292 = extract<55:48>(v2058)
  t293 = extract<47:40>(v2058)
  t294 = extract<39:32>(v2058)
  t295 = extract<31:24>(v2058)
  t296 = extract<23:16>(v2058)
  t297 = extract<15:8>(v2058)
  t298 = extract<63:56>(v2056)
  t299 = extract<55:48>(v2056)
  t300 = extract<47:40>(v2056)
  t301 = extract<39:32>(v2056)
  t302 = extract<31:24>(v2056)
  t303 = extract<23:16>(v2056)
  t304 = extract<15:8>(v2056)
  t305 = extract<63:56>(v2051)
  t306 = extract<55:48>(v2051)
  t307 = extract<47:40>(v2051)
  t308 = extract<39:32>(v2051)
  t309 = extract<31:24>(v2051)
  t310 = extract<23:16>(v2051)
  t311 = extract<15:8>(v2051)
  t312 = extract<63:56>(v2053)
  t313 = extract<55:48>(v2053)
  t314 = extract<47:40>(v2053)
  t315 = extract<39:32>(v2053)
  t316 = extract<31:24>(v2053)
  t317 = extract<23:16>(v2053)
  t318 = extract<15:8>(v2053)
  t319 = extract<63:56>(v2055)
  t320 = extract<55:48>(v2055)
  t321 = extract<47:40>(v2055)
  t322 = extract<39:32>(v2055)
  t323 = extract<31:24>(v2055)
  t324 = extract<23:16>(v2055)
  t325 = extract<15:8>(v2055)
  t326 = extract<63:56>(v2057)
  t327 = extract<55:48>(v2057)
  t328 = extract<47:40>(v2057)
  t329 = extract<39:32>(v2057)
  t330 = extract<31:24>(v2057)
  t331 = extract<23:16>(v2057)
  t332 = extract<15:8>(v2057)
  t333 = extract<63:56>(v2403)
  t334 = extract<55:48>(v2403)
  t335 = extract<47:40>(v2403)
  t336 = extract<39:32>(v2403)
  t337 = extract<31:24>(v2403)
  t338 = extract<23:16>(v2403)
  t339 = extract<15:8>(v2403)
  t340 = extract<63:56>(v2059)
  t341 = extract<55:48>(v2059)
  t342 = extract<47:40>(v2059)
  t343 = extract<39:32>(v2059)
  t344 = extract<31:24>(v2059)
  t345 = extract<23:16>(v2059)
  t346 = extract<15:8>(v2059)
  t347 = extract<63:56>(v2049)
  t348 = extract<55:48>(v2049)
  t349 = extract<47:40>(v2049)
  t350 = extract<39:32>(v2049)
  t351 = extract<31:24>(v2049)
  t352 = extract<23:16>(v2049)
  t353 = extract<15:8>(v2049)
  t354 = extract<63:56>(v2792)
  t355 = extract<55:48>(v2792)
  t356 = extract<47:40>(v2792)
  t357 = extract<39:32>(v2792)
  t358 = extract<31:24>(v2792)
  t359 = extract<23:16>(v2792)
  t360 = extract<15:8>(v2792)
  t361 = extract<63:56>(v2820)
  t362 = extract<55:48>(v2820)
  t363 = extract<47:40>(v2820)
  t364 = extract<39:32>(v2820)
  t365 = extract<31:24>(v2820)
  t366 = extract<23:16>(v2820)
  t367 = extract<15:8>(v2820)
  t368 = extract<63:56>(v3445)
  t369 = extract<55:48>(v3445)
  t370 = extract<47:40>(v3445)
  t371 = extract<39:32>(v3445)
  t372 = extract<31:24>(v3445)
  t373 = extract<23:16>(v3445)
  t374 = extract<15:8>(v3445)
  t375 = extract<63:56>(v3458)
  t376 = extract<55:48>(v3458)
  t377 = extract<47:40>(v3458)
  t378 = extract<39:32>(v3458)
  t379 = extract<31:24>(v3458)
  t380 = extract<23:16>(v3458)
  t381 = extract<15:8>(v3458)
  t382 = extract<63:56>(v3488)
  t383 = extract<55:48>(v3488)
  t384 = extract<47:40>(v3488)
  t385 = extract<39:32>(v3488)
  t386 = extract<31:24>(v3488)
  t387 = extract<23:16>(v3488)
  t388 = extract<15:8>(v3488)
  t389 = extract<63:56>(v3501)
  t390 = extract<55:48>(v3501)
  t391 = extract<47:40>(v3501)
  t392 = extract<39:32>(v3501)
  t393 = extract<31:24>(v3501)
  t394 = extract<23:16>(v3501)
  t395 = extract<15:8>(v3501)
  t396 = extract<63:56>(v3514)
  t397 = extract<55:48>(v3514)
  t398 = extract<47:40>(v3514)
  t399 = extract<39:32>(v3514)
  t400 = extract<31:24>(v3514)
  t401 = extract<23:16>(v3514)
  t402 = extract<15:8>(v3514)
  t403 = extract<63:56>(v3527)
  t404 = extract<55:48>(v3527)
  t405 = extract<47:40>(v3527)
  t406 = extract<39:32>(v3527)
  t407 = extract<31:24>(v3527)
  t408 = extract<23:16>(v3527)
  t409 = extract<15:8>(v3527)
  t410 = extract<63:56>(v3540)
  t411 = extract<55:48>(v3540)
  t412 = extract<47:40>(v3540)
  t413 = extract<39:32>(v3540)
  t414 = extract<31:24>(v3540)
  t415 = extract<23:16>(v3540)
  t416 = extract<15:8>(v3540)
  t417 = extract<63:56>(v3872)
  t418 = extract<55:48>(v3872)
  t419 = extract<47:40>(v3872)
  t420 = extract<39:32>(v3872)
  t421 = extract<31:24>(v3872)
  t422 = extract<23:16>(v3872)
  t423 = extract<15:8>(v3872)
  t424 = extract<63:56>(v3471)
  t425 = extract<55:48>(v3471)
  t426 = extract<47:40>(v3471)
  t427 = extract<39:32>(v3471)
  t428 = extract<31:24>(v3471)
  t429 = extract<23:16>(v3471)
  t430 = extract<15:8>(v3471)
  t431 = extract<31:0>(v4009)
  t432 = (v4022 & 0x69ca2d07)
  t433 = (v4025 + v4025)
  t434 = (extract<31:0>(v4119) & 0x19645bdc)
  t435 = (v4134 - v4103)
  t436 = (extract<31:0>(v4156) | v4126)
  t437 = (v4103 - v4096)
  t438 = (extract<31:0>(v4112) + zext<?>(v4168))
  t439 = (v4174 - v4158)
  t440 = (v4183 + 0x1cb22dee)
  t441 = extract<63:56>(v4208)
  t442 = extract<55:48>(v4208)
  t443 = extract<47:40>(v4208)
  t444 = extract<39:32>(v4208)
  t445 = extract<31:24>(v4208)
  t446 = extract<23:16>(v4208)
  t447 = extract<15:8>(v4208)
  t448 = extract<63:56>(v4350)
  t449 = extract<55:48>(v4350)
  t450 = extract<47:40>(v4350)
  t451 = extract<39:32>(v4350)
  t452 = extract<31:24>(v4350)
  t453 = extract<23:16>(v4350)
  t454 = extract<15:8>(v4350)
  t455 = (v4376 - v4367)
  t456 = (extract<31:0>(v4383) + zext<?>(v4392))
  t457 = extract<63:56>(v4467)
  t458 = extract<55:48>(v4467)
  t459 = extract<47:40>(v4467)
  t460 = extract<39:32>(v4467)
  t461 = extract<31:24>(v4467)
  t462 = extract<23:16>(v4467)
  t463 = extract<15:8>(v4467)
  t464 = (v4491 - v4482)
  t465 = (extract<31:0>(v4498) + zext<?>(v4507))
  t466 = extract<63:56>(v4582)
  t467 = extract<55:48>(v4582)
  t468 = extract<47:40>(v4582)
  t469 = extract<39:32>(v4582)
  t470 = extract<31:24>(v4582)
  t471 = extract<23:16>(v4582)
  t472 = extract<15:8>(v4582)
  t473 = extract<63:56>(v4686)
  t474 = extract<55:48>(v4686)
  t475 = extract<47:40>(v4686)
  t476 = extract<39:32>(v4686)
  t477 = extract<31:24>(v4686)
  t478 = extract<23:16>(v4686)
  t479 = extract<15:8>(v4686)
  t480 = (v6114 - v6121)
  t481 = extract<63:56>(v6133)
  t482 = extract<55:48>(v6133)
  t483 = extract<47:40>(v6133)
  t484 = extract<39:32>(v6133)
  t485 = extract<31:24>(v6133)
  t486 = extract<23:16>(v6133)
  t487 = extract<15:8>(v6133)
  t488 = (((v6052 == 1) ? 0x1 : 0x0) & 0x1)
  t489 = zext<?>(v6150)
  t490 = (extract<31:0>(v6148) & v6151)
  t491 = extract<63:56>(v6155)
  t492 = extract<55:48>(v6155)
  t493 = extract<47:40>(v6155)
  t494 = extract<39:32>(v6155)
  t495 = extract<31:24>(v6154)
  t496 = extract<23:16>(v6154)
  t497 = extract<15:8>(v6154)
  t498 = extract<63:56>(v6486)
  t499 = extract<55:48>(v6486)
  t500 = extract<47:40>(v6486)
  t501 = extract<39:32>(v6486)
  t502 = extract<31:24>(v6486)
  t503 = extract<23:16>(v6486)
  t504 = extract<15:8>(v6486)
  t505 = (v6677 - v6668)
  t506 = (extract<31:0>(v6710) + zext<?>(v6726))
  t507 = extract<63:56>(v6985)
  t508 = extract<55:48>(v6985)
  t509 = extract<47:40>(v6985)
  t510 = extract<39:32>(v6985)
  t511 = extract<31:24>(v6985)
  t512 = extract<23:16>(v6985)
  t513 = extract<15:8>(v6985)
  t514 = extract<63:56>(v7145)
  t515 = extract<55:48>(v7145)
  t516 = extract<47:40>(v7145)
  t517 = extract<39:32>(v7145)
  t518 = extract<31:24>(v7145)
  t519 = extract<23:16>(v7145)
  t520 = extract<15:8>(v7145)
  t521 = extract<63:56>(v7410)
  t522 = extract<55:48>(v7410)
  t523 = extract<47:40>(v7410)
  t524 = extract<39:32>(v7410)
  t525 = extract<31:24>(v7410)
  t526 = extract<23:16>(v7410)
  t527 = extract<15:8>(v7410)
  t528 = extract<31:0>(v7454)
  t529 = (v7461 | extract<31:0>(v7447))
  t530 = (v7440 - v7433)
  t531 = ((extract<31:0>(v7454) + extract<31:0>(v7447)) + zext<?>(v7474))
  t532 = (v7440 - v7489)
  t533 = (v7480 - (v7464 + zext<?>(v7500)))
  t534 = (v8023 - 0x1)
  t535 = (extract<31:0>(v8051) - (0xffffffff + zext<?>(v8060)))
  t536 = (v8040 - v8075)
  t537 = extract<63:56>(v8087)
  t538 = extract<55:48>(v8087)
  t539 = extract<47:40>(v8087)
  t540 = extract<39:32>(v8087)
  t541 = extract<31:24>(v8087)
  t542 = extract<23:16>(v8087)
  t543 = extract<15:8>(v8087)
  t544 = extract<63:56>(v8100)
  t545 = extract<55:48>(v8100)
  t546 = extract<47:40>(v8100)
  t547 = extract<39:32>(v8100)
  t548 = extract<31:24>(v8100)
  t549 = extract<23:16>(v8100)
  t550 = extract<15:8>(v8100)
  t551 = extract<63:56>(v8113)
  t552 = extract<55:48>(v8113)
  t553 = extract<47:40>(v8113)
  t554 = extract<39:32>(v8113)
  t555 = extract<31:24>(v8113)
  t556 = extract<23:16>(v8113)
  t557 = extract<15:8>(v8113)
  t558 = extract<63:56>(v7365)
  t559 = extract<55:48>(v7365)
  t560 = extract<47:40>(v7365)
  t561 = extract<39:32>(v7365)
  t562 = extract<31:24>(v7365)
  t563 = extract<23:16>(v7365)
  t564 = extract<15:8>(v7365)
  t565 = extract<63:56>(v8150)
  t566 = extract<55:48>(v8150)
  t567 = extract<47:40>(v8150)
  t568 = extract<39:32>(v8150)
  t569 = extract<31:24>(v8150)
  t570 = extract<23:16>(v8150)
  t571 = extract<15:8>(v8150)
  t572 = extract<63:56>(v7551)
  t573 = extract<55:48>(v7551)
  t574 = extract<47:40>(v7551)
  t575 = extract<39:32>(v7551)
  t576 = extract<31:24>(v7551)
  t577 = extract<23:16>(v7551)
  t578 = extract<15:8>(v7551)
  t579 = extract<63:56>(v7703)
  t580 = extract<55:48>(v7703)
  t581 = extract<47:40>(v7703)
  t582 = extract<39:32>(v7703)
  t583 = extract<31:24>(v7703)
  t584 = extract<23:16>(v7703)
  t585 = extract<15:8>(v7703)
  t586 = extract<63:56>(v7727)
  t587 = extract<55:48>(v7727)
  t588 = extract<47:40>(v7727)
  t589 = extract<39:32>(v7727)
  t590 = extract<31:24>(v7727)
  t591 = extract<23:16>(v7727)
  t592 = extract<15:8>(v7727)
  t593 = (v8066 - zext<?>(v8079))
  t594 = -(v8196)
  t595 = (v8205 >> 0x15)
  t596 = (v8214 & 0x1)
  t597 = extract<31:0>(v8232)
  t598 = ((extract<7:0>(v8232) & ((((extract<7:0>(v8232) & extract<7:0>(v8222)) ^ extract<7:0>(v8222)) ^ 0x1) & ((v8009 == 0) ? 0x1 : 0x0))) ^ ((((extract<7:0>(v8232) & extract<7:0>(v8222)) ^ extract<7:0>(v8222)) ^ 0x1) & ((v8009 == 0) ? 0x1 : 0x0)))
  t599 = zext<?>(v8284)
  t600 = extract<63:56>(v8326)
  t601 = extract<55:48>(v8326)
  t602 = extract<47:40>(v8326)
  t603 = extract<39:32>(v8326)
  t604 = extract<31:24>(v8326)
  t605 = extract<23:16>(v8326)
  t606 = extract<15:8>(v8326)
  t607 = extract<63:56>(v8483)
  t608 = extract<55:48>(v8483)
  t609 = extract<47:40>(v8483)
  t610 = extract<39:32>(v8483)
  t611 = extract<31:24>(v8483)
  t612 = extract<23:16>(v8483)
  t613 = extract<15:8>(v8483)
  t614 = extract<7:0>(v8873)
  t615 = (0x2 * extract<7:0>(v8873))
  t616 = (0x3 * extract<7:0>(v8873))
  t617 = (0x4 * extract<7:0>(v8873))
  t618 = (0x5 * extract<7:0>(v8873))
  t619 = (0x6 * extract<7:0>(v8873))
  t620 = (0x7 * extract<7:0>(v8873))
  t621 = (0x8 * extract<7:0>(v8873))
  t622 = (0x9 * extract<7:0>(v8873))
  t623 = (0xa * extract<7:0>(v8873))
  t624 = (0xb * extract<7:0>(v8873))
  t625 = (0xc * extract<7:0>(v8873))
  t626 = (0xd * extract<7:0>(v8873))
  t627 = (0xe * extract<7:0>(v8873))
  t628 = (0xf * extract<7:0>(v8873))
  t629 = (0x10 * extract<7:0>(v8873))
  t630 = (0x11 * extract<7:0>(v8873))
  t631 = (0x12 * extract<7:0>(v8873))
  t632 = (0x13 * extract<7:0>(v8873))
  t633 = (0x14 * extract<7:0>(v8873))
  t634 = (0x15 * extract<7:0>(v8873))
  t635 = (0x16 * extract<7:0>(v8873))
  t636 = (0x17 * extract<7:0>(v8873))
  t637 = (0x18 * extract<7:0>(v8873))
  t638 = (0x19 * extract<7:0>(v8873))
  t639 = (0x1a * extract<7:0>(v8873))
  t640 = (0x1b * extract<7:0>(v8873))
  t641 = (0x1c * extract<7:0>(v8873))
  t642 = (0x1d * extract<7:0>(v8873))
  t643 = (0x1e * extract<7:0>(v8873))
  t644 = (0x1f * extract<7:0>(v8873))
  t645 = (0x20 * extract<7:0>(v8873))
  t646 = (0x21 * extract<7:0>(v8873))
  t647 = (0x22 * extract<7:0>(v8873))
  t648 = (0x23 * extract<7:0>(v8873))
  t649 = (0x24 * extract<7:0>(v8873))
  t650 = (0x25 * extract<7:0>(v8873))
  t651 = (0x26 * extract<7:0>(v8873))
  t652 = (0x27 * extract<7:0>(v8873))
  t653 = (0x28 * extract<7:0>(v8873))
  t654 = (0x29 * extract<7:0>(v8873))
  t655 = (0x2a * extract<7:0>(v8873))
  t656 = (0x2b * extract<7:0>(v8873))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14114172f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e30bef: mov rbp, rsp
    rbp = v2770;

    // 0x141e30bf9: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x141e30c02: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x141e30c0a: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141e30c29: imul rcx, rsi
    rcx = t1;

    // 0x141e30c2d: mov rdi, rcx
    rdi = v2820;

    // 0x141e30c46: mov r10, rdx
    r10 = v2854;

    // 0x141e30c62: mov r8, rdx
    r8 = v2886;

    // 0x141e30c73: imul rcx, rsi
    rcx = t2;

    // 0x141e30c77: add rcx, rbp
    rcx = t3;

    // 0x141e30c7a: add rcx, -0x190
    rcx = t4;

    // 0x141e30c81: sub rcx, rax
    rcx = t5;

    // 0x141e30c8e: add rdx, rcx
    rdx = t6;

    // 0x141e30c91: imul rdx, r8
    rdx = v2933;

    // 0x141e30c95: add rax, rdi
    rax = t7;

    // 0x141e30c98: add rax, rdx
    rax = t8;

    // 0x141e30c9b: mov rdi, r9
    rdi = v2805;

    // 0x141e30ca3: mov r13, rcx
    r13 = v2965;

    // 0x141e30cbc: mov rbx, rdx
    rbx = v3002;

    // 0x141e30cc9: mov rsi, r9
    rsi = v2805;

    // 0x141e30ccc: xor rsi, rdx
    rsi = v3006;

    // 0x141e30cd3: mov rcx, rsi
    rcx = v3017;

    // 0x141e30cda: mov r11, rsi
    r11 = v3017;

    // 0x141e30cee: mov r8, r9
    r8 = v2805;

    // 0x141e30cf1: mov r14, r9
    r14 = v2805;

    // 0x141e30cf4: xor r8, rdi
    r8 = v3046;

    // 0x141e30cfb: mov rcx, r8
    rcx = v3059;

    // 0x141e30d02: mov r9, r8
    r9 = v3059;

    // 0x141e30d34: mov rdi, r14
    rdi = v3050;

    // 0x141e30d3b: xor rdi, rdx
    rdi = v3126;

    // 0x141e30d42: mov rcx, rdi
    rcx = v3148;

    // 0x141e30d49: mov r8, rdi
    r8 = v3148;

    // 0x141e30d6e: mov r9, rbx
    r9 = v3004;

    // 0x141e30d8b: mov rdi, r14
    rdi = v3050;

    // 0x141e30d8e: xor rdi, rsi
    rdi = v3246;

    // 0x141e30d95: mov rcx, rdi
    rcx = v3257;

    // 0x141e30d9c: mov r8, rdi
    r8 = v3257;

    // 0x141e30ddf: or rsi, rcx
    rsi = v3345;

    // 0x141e30df2: or rcx, r10
    rcx = v3385;

    // 0x141e30df5: or rcx, rsi
    rcx = v3387;

    // 0x141e30e02: imul rdx, rcx
    rdx = v3401;

    // 0x141e30e20: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141e30e2b: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141e30e34: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141e30e40: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x141e30e48: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141e30e50: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141e30e5c: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141e30e68: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141e30e77: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141e30e86: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141e30e95: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141e30ea4: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x141e30ed5: mov r13, r11
    r13 = v3473;

    // 0x141e30ef5: mov r8, rsi
    r8 = v3568;

    // 0x141e30ef8: mov rax, rsi
    rax = v3568;

    // 0x141e30efb: xor r8, rdi
    r8 = v3609;

    // 0x141e30f02: mov rcx, r8
    rcx = v3622;

    // 0x141e30f09: mov rsi, r8
    rsi = v3622;

    // 0x141e30f20: mov r9, rax
    r9 = v3613;

    // 0x141e30f23: xor r9, r8
    r9 = v3658;

    // 0x141e30f2a: mov rcx, r9
    rcx = v3669;

    // 0x141e30f31: mov r14, r9
    r14 = v3669;

    // 0x141e30f53: mov r8, rax
    r8 = v3613;

    // 0x141e30f5a: xor r8, rdi
    r8 = v3720;

    // 0x141e30f61: mov rcx, r8
    rcx = v3742;

    // 0x141e30f68: mov r9, r8
    r9 = v3742;

    // 0x141e30f7f: mov r12, rcx
    r12 = v3773;

    // 0x141e30fcf: add r10, rsi
    r10 = t9;

    // 0x141e30fdb: mov rcx, rdi
    rcx = v3813;

    // 0x141e30fde: or rcx, r12
    rcx = v3780;

    // 0x141e30fef: xor rax, rdi
    rax = v3909;

    // 0x141e30ff6: mov rcx, rax
    rcx = v3918;

    // 0x141e30ffd: mov r9, rax
    r9 = v3918;

    // 0x141e3102f: mov rdi, rcx
    rdi = v3989;

    // 0x141e31036: mov r10, rbx
    r10 = v3471;

    // 0x141e3103d: mov ecx, r10d
    rcx = t10;

    // 0x141e31040: and ecx, 0x69ca2d07
    rcx = t11;

    // 0x141e31046: add ecx, ecx
    rcx = t12;

    // 0x141e31048: lea rsi, [rbx + 0x69ca2d07]
    rsi = t13;

    // 0x141e3104f: mov r8, rsi
    r8 = v4042;

    // 0x141e31052: sub rsi, rcx
    rsi = t14;

    // 0x141e31055: imul rdx, rdi
    rdx = v3601;

    // 0x141e31060: mov rdi, rcx
    rdi = v4058;

    // 0x141e31073: imul rdi, qword ptr [rbp - 0x10]
    rdi = v4072;

    // 0x141e31082: mov r9, r10
    r9 = v4009;

    // 0x141e31085: and r9, rbx
    r9 = t15;

    // 0x141e31088: and r8, rbx
    r8 = t16;

    // 0x141e3108b: mov r12, r10
    r12 = v4009;

    // 0x141e3108e: shr r12, 0x23
    r12 = t17;

    // 0x141e31092: shr r10, 0x22
    r10 = t18;

    // 0x141e31096: and r10d, 0x19645bdc
    r10 = t19;

    // 0x141e3109d: and rsi, rbx
    rsi = t20;

    // 0x141e310a5: seta bl
    rbx = t21;

    // 0x141e310a8: or ebx, r10d
    rbx = t22;

    // 0x141e310ae: adc r12d, 0
    r12 = t23;

    // 0x141e310b2: sub r12d, ebx
    r12 = t24;

    // 0x141e310b5: add r12d, 0x1cb22dee
    r12 = t25;

    // 0x141e310bc: shl r12, 0x23
    r12 = t26;

    // 0x141e310c0: or r12, rsi
    r12 = t27;

    // 0x141e310db: mov rbx, rax
    rbx = v4062;

    // 0x141e310de: mov rdx, rax
    rdx = v4062;

    // 0x141e310fc: mov rax, qword ptr [rbp - 0x18]
    rax = v2965;

    // 0x141e3110a: sub r8, rsi
    r8 = v4295;

    // 0x141e31110: add rdi, rsi
    rdi = v4311;

    // 0x141e31113: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2854;

    // 0x141e3111a: or rsi, qword ptr [rbp - 8]
    rsi = v3004;

    // 0x141e3111e: imul r8, rsi
    r8 = v4303;

    // 0x141e3112f: mov r9, qword ptr [r8 + rdi]
    r9 = v4208;

    // 0x141e31144: mov rdi, r9
    rdi = v4350;

    // 0x141e31147: and rdi, r10
    rdi = t28;

    // 0x141e3114a: lea r8, [r9 + 0x28]
    r8 = t29;

    // 0x141e3114e: and r8, r10
    r8 = t30;

    // 0x141e31151: shr r9, 0x2a
    r9 = t31;

    // 0x141e31158: adc r9d, 0
    r9 = t32;

    // 0x141e3115c: shl r9, 0x2a
    r9 = t33;

    // 0x141e31160: or r9, r8
    r9 = t34;

    // 0x141e31163: mov rdi, rbx
    rdi = v4246;

    // 0x141e31166: mov r12, rbx
    r12 = v4246;

    // 0x141e31169: sub rdi, r9
    rdi = t35;

    // 0x141e31170: mov r8, rcx
    r8 = v4058;

    // 0x141e31173: sub r8, r9
    r8 = t36;

    // 0x141e31176: add r9, rdi
    r9 = v4414;

    // 0x141e31179: sub r8, rdi
    r8 = v4439;

    // 0x141e3117c: imul r8, rsi
    r8 = v4455;

    // 0x141e31180: mov r9, qword ptr [r8 + r9]
    r9 = v4208;

    // 0x141e3118b: mov rdi, r9
    rdi = v4467;

    // 0x141e3118e: and rdi, r10
    rdi = t37;

    // 0x141e31191: lea r8, [r9 + 0x28]
    r8 = t38;

    // 0x141e31195: and r8, r10
    r8 = t39;

    // 0x141e31198: shr r9, 0x2a
    r9 = t40;

    // 0x141e3119f: adc r9d, 0
    r9 = t41;

    // 0x141e311a3: shl r9, 0x2a
    r9 = t42;

    // 0x141e311a7: or r9, r8
    r9 = t43;

    // 0x141e311aa: mov rdi, rbx
    rdi = v4246;

    // 0x141e311ad: sub rdi, r9
    rdi = t44;

    // 0x141e311b4: mov rbx, rax
    rbx = v4281;

    // 0x141e311b7: mov r8, rcx
    r8 = v4058;

    // 0x141e311ba: sub r8, r9
    r8 = t45;

    // 0x141e311bd: add r9, rdi
    r9 = v4529;

    // 0x141e311c0: sub r8, rdi
    r8 = v4554;

    // 0x141e311c3: imul r8, rsi
    r8 = v4570;

    // 0x141e311c7: mov rdi, qword ptr [r8 + r9]
    rdi = v4208;

    // 0x141e311df: mov rdi, r12
    rdi = v4423;

    // 0x141e311e2: mov r11, qword ptr [rbp - 0x60]
    r11 = v3475;

    // 0x141e31204: sub r9, r10
    r9 = v4640;

    // 0x141e3120a: add r8, r10
    r8 = v4656;

    // 0x141e3120d: imul r9, rsi
    r9 = v4648;

    // 0x141e3121e: mov rax, qword ptr [r9 + r8]
    rax = v4208;

    // 0x141e3124a: sub r8, rdi
    r8 = v4726;

    // 0x141e3124d: imul r8, rsi
    r8 = v4738;

    // 0x141e31254: add r12, rdi
    r12 = v4750;

    // 0x141e3129b: add rsi, rdi
    rsi = v4832;

    // 0x141e3129e: imul rcx, qword ptr [rbp - 0x20]
    rcx = v4793;

    // 0x141e312d0: mov r10, qword ptr [rbp - 0x10]
    r10 = v2886;

    // 0x141e312d4: imul rdx, r10
    rdx = v4862;

    // 0x141e31323: mov r13, qword ptr [rbp - 0x50]
    r13 = v3050;

    // 0x141e31327: mov rsi, r13
    rsi = v4995;

    // 0x141e31338: mov rax, rsi
    rax = v4999;

    // 0x141e3133e: mov r11, rax
    r11 = v5010;

    // 0x141e31346: mov rax, r13
    rax = v4995;

    // 0x141e31370: mov rbx, qword ptr [rbp - 8]
    rbx = v3004;

    // 0x141e31374: imul rcx, rbx
    rcx = v4940;

    // 0x141e3137f: imul r9, r10
    r9 = v4987;

    // 0x141e31383: mov r15, r10
    r15 = v4905;

    // 0x141e31386: add rax, r11
    rax = v5015;

    // 0x141e31398: add r8, r8
    r8 = v5113;

    // 0x141e313a5: lea rsi, [rax + r13]
    rsi = v5128;

    // 0x141e313a9: mov rcx, rsi
    rcx = v5130;

    // 0x141e313ac: sub rsi, r8
    rsi = v5130;

    // 0x141e313b2: mov r8, rax
    r8 = v5095;

    // 0x141e313fe: mov rax, r8
    rax = v5242;

    // 0x141e31411: imul rcx, rbx
    rcx = v5288;

    // 0x141e31436: mov r9, qword ptr [rbp - 0x28]
    r9 = v3613;

    // 0x141e3143a: mov rdx, r9
    rdx = v5331;

    // 0x141e3143d: xor rdx, rax
    rdx = v5329;

    // 0x141e31444: mov rcx, rdx
    rcx = v5342;

    // 0x141e3144b: mov rsi, rdx
    rsi = v5342;

    // 0x141e31476: mov r8, r9
    r8 = v5331;

    // 0x141e31479: mov r11, r9
    r11 = v5331;

    // 0x141e3147c: xor r8, rdi
    r8 = v5399;

    // 0x141e31483: mov rcx, r8
    rcx = v5412;

    // 0x141e3148a: mov rsi, r8
    rsi = v5412;

    // 0x141e3149e: mov r14, r11
    r14 = v5403;

    // 0x141e314a1: xor r14, r9
    r14 = v5441;

    // 0x141e314a8: mov rcx, r14
    rcx = v5452;

    // 0x141e314af: mov rax, r14
    rax = v5452;

    // 0x141e314e1: mov r8, r11
    r8 = v5403;

    // 0x141e314e4: xor r8, rsi
    r8 = v5519;

    // 0x141e314eb: mov rcx, r8
    rcx = v5530;

    // 0x141e314f2: mov r9, r8
    r9 = v5530;

    // 0x141e31513: imul rdx, qword ptr [rbp - 0x20]
    rdx = v5391;

    // 0x141e31532: mov r8, r11
    r8 = v5403;

    // 0x141e31535: mov r10, r11
    r10 = v5403;

    // 0x141e31538: xor r8, rdi
    r8 = v5617;

    // 0x141e3153f: mov rcx, r8
    rcx = v5630;

    // 0x141e31546: mov r9, r8
    r9 = v5630;

    // 0x141e31578: mov r9, rcx
    r9 = v5701;

    // 0x141e31589: mov rdi, r11
    rdi = v5403;

    // 0x141e3158c: xor rdi, rsi
    rdi = v5721;

    // 0x141e31593: mov rcx, rdi
    rcx = v5732;

    // 0x141e3159a: mov r8, rdi
    r8 = v5732;

    // 0x141e315b5: mov rax, r8
    rax = v5772;

    // 0x141e315d6: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4686;

    // 0x141e315da: mov rdi, rbx
    rdi = v5816;

    // 0x141e315dd: xor rdi, rsi
    rdi = t46;

    // 0x141e315e0: imul rdi, rsi
    rdi = t47;

    // 0x141e315e4: mov rcx, rdi
    rcx = v5827;

    // 0x141e315e7: shr rcx, 0x3c
    rcx = t48;

    // 0x141e315eb: mov rax, rdi
    rax = v5827;

    // 0x141e315ee: shr rax, 0x20
    rax = t49;

    // 0x141e315f2: shr rax, cl
    rax = t50;

    // 0x141e315f5: add r8, rdx
    r8 = v5586;

    // 0x141e315f8: xor rax, rdi
    rax = t51;

    // 0x141e315fb: imul rax, rsi
    rax = t52;

    // 0x141e31609: mov rdi, rbx
    rdi = v5816;

    // 0x141e3160c: xor rdi, rdx
    rdi = t53;

    // 0x141e3160f: imul rdi, rdx
    rdi = t54;

    // 0x141e31613: mov rcx, rdi
    rcx = v5886;

    // 0x141e31616: shr rcx, 0x3c
    rcx = t55;

    // 0x141e3161a: mov rsi, rdi
    rsi = v5886;

    // 0x141e3161d: shr rsi, 0x20
    rsi = t56;

    // 0x141e31621: shr rsi, cl
    rsi = t57;

    // 0x141e31624: xor rsi, rdi
    rsi = t58;

    // 0x141e31627: imul rsi, rdx
    rsi = t59;

    // 0x141e3162b: xor rax, rsi
    rax = t60;

    // 0x141e31638: xor rdi, rax
    rdi = t61;

    // 0x141e31645: mov rdx, rbx
    rdx = v5816;

    // 0x141e31648: mov r11, rbx
    r11 = v5816;

    // 0x141e3164b: xor rdx, rax
    rdx = t62;

    // 0x141e3164e: imul rdx, rax
    rdx = t63;

    // 0x141e31652: mov rcx, rdx
    rcx = v5955;

    // 0x141e31655: shr rcx, 0x3c
    rcx = t64;

    // 0x141e31659: mov r9, rdx
    r9 = v5955;

    // 0x141e3165c: shr r9, 0x20
    r9 = t65;

    // 0x141e31660: shr r9, cl
    r9 = t66;

    // 0x141e31663: xor r9, rdx
    r9 = t67;

    // 0x141e31666: imul r9, rax
    r9 = t68;

    // 0x141e3166a: xor r9, rsi
    r9 = t69;

    // 0x141e31677: xor rax, r9
    rax = t70;

    // 0x141e3167a: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2807;

    // 0x141e31697: imul rdx, rcx
    rdx = v6035;

    // 0x141e3169b: or rax, rdi
    rax = t71;

    // 0x141e3169e: sete al
    rax = t72;

    // 0x141e316ab: mov r9, r11
    r9 = v5946;

    // 0x141e316ae: xor r9, rdi
    r9 = t73;

    // 0x141e316b1: imul r9, rdi
    r9 = t74;

    // 0x141e316b5: mov rcx, r9
    rcx = v6067;

    // 0x141e316b8: shr rcx, 0x3c
    rcx = t75;

    // 0x141e316bc: mov r14, r9
    r14 = v6067;

    // 0x141e316bf: shr r14, 0x20
    r14 = t76;

    // 0x141e316c3: shr r14, cl
    r14 = t77;

    // 0x141e316c6: xor r14, r9
    r14 = t78;

    // 0x141e316c9: imul r14, rdi
    r14 = t79;

    // 0x141e316cd: and al, r15b
    rax = t80;

    // 0x141e316d0: xor r14, rsi
    r14 = t81;

    // 0x141e316ea: mov rcx, qword ptr [rcx + r12]
    rcx = v4208;

    // 0x141e316fa: sete cl
    rcx = t82;

    // 0x141e316fd: movzx eax, al
    rax = t83;

    // 0x141e31700: and ecx, eax
    rcx = t84;

    // 0x141e31702: mov r12, rcx
    r12 = v6155;

    // 0x141e31713: mov rdi, r11
    rdi = v5946;

    // 0x141e31716: mov r14, r11
    r14 = v5946;

    // 0x141e31719: xor rdi, rax
    rdi = t85;

    // 0x141e3171c: imul rdi, rax
    rdi = t86;

    // 0x141e31720: mov rcx, rdi
    rcx = v6188;

    // 0x141e31723: shr rcx, 0x3c
    rcx = t87;

    // 0x141e31727: mov r11, rdi
    r11 = v6188;

    // 0x141e3172a: shr r11, 0x20
    r11 = t88;

    // 0x141e3172e: shr r11, cl
    r11 = t89;

    // 0x141e31731: xor r11, rdi
    r11 = t90;

    // 0x141e31734: imul r11, rax
    r11 = t91;

    // 0x141e31738: xor r11, rsi
    r11 = t92;

    // 0x141e3173b: sub r11, r8
    r11 = t93;

    // 0x141e3173e: sub r11, rdx
    r11 = t94;

    // 0x141e3174b: add r9, r11
    r9 = t95;

    // 0x141e3174e: mov rsi, r15
    rsi = v5093;

    // 0x141e31755: imul r9, r12
    r9 = t96;

    // 0x141e31759: mov rax, qword ptr [rbp - 0xa0]
    rax = v3432;

    // 0x141e31764: lea rcx, [rdx + r9]
    rcx = t97;

    // 0x141e31768: add rdi, rcx
    rdi = t98;

    // 0x141e31773: add rcx, r8
    rcx = t99;

    // 0x141e31780: sub rax, rcx
    rax = t100;

    // 0x141e31787: add rcx, rax
    rcx = v6301;

    // 0x141e31794: sub r13, rcx
    r13 = t101;

    // 0x141e317a1: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3050;

    // 0x141e317a5: xor rsi, r11
    rsi = v6341;

    // 0x141e317ac: mov rcx, rsi
    rcx = v6352;

    // 0x141e317b3: mov r15, rsi
    r15 = v6352;

    // 0x141e317cc: mov rcx, r15
    rcx = v6392;

    // 0x141e317d5: sub rcx, r9
    rcx = t102;

    // 0x141e317d8: add rdi, rax
    rdi = v6280;

    // 0x141e317db: sub rcx, rax
    rcx = v6428;

    // 0x141e317de: imul r13, qword ptr [rbp - 0xa8]
    r13 = v6333;

    // 0x141e317e6: add rdi, r13
    rdi = t103;

    // 0x141e317e9: sub rcx, r13
    rcx = t104;

    // 0x141e317f6: add rax, rcx
    rax = t105;

    // 0x141e31801: add rax, rdi
    rax = v6456;

    // 0x141e3182c: mov rdi, r10
    rdi = v5621;

    // 0x141e3182f: xor rdi, rsi
    rdi = v6524;

    // 0x141e31836: mov rcx, rdi
    rcx = v6535;

    // 0x141e3183d: mov rax, rdi
    rax = v6535;

    // 0x141e31847: imul rdx, qword ptr [rbp - 0x80]
    rdx = t106;

    // 0x141e3184c: add rdx, qword ptr [rbp - 0x40]
    rdx = t107;

    // 0x141e31861: mov rdi, r10
    rdi = v5621;

    // 0x141e31864: xor rdi, rsi
    rdi = v6587;

    // 0x141e3186b: mov rcx, rdi
    rcx = v6598;

    // 0x141e3186e: mov r8, rdi
    r8 = v6598;

    // 0x141e318a0: mov rsi, rdx
    rsi = v6568;

    // 0x141e318ad: and rsi, rcx
    rsi = t108;

    // 0x141e318b0: lea rdi, [rax + rdx]
    rdi = t109;

    // 0x141e318b4: and rdi, rcx
    rdi = t110;

    // 0x141e318b7: mov r15, qword ptr [rbp - 0x20]
    r15 = v3989;

    // 0x141e318bb: or r15, qword ptr [rbp - 0x78]
    r15 = v6684;

    // 0x141e318c7: shr rdx, 0x23
    rdx = t111;

    // 0x141e318d2: adc eax, edx
    rax = t112;

    // 0x141e318d4: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4911;

    // 0x141e318db: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5074;

    // 0x141e318e2: mov r9, qword ptr [rbp - 0xc8]
    r9 = v5310;

    // 0x141e318ed: shl rax, 0x23
    rax = t113;

    // 0x141e318f1: or rax, rdi
    rax = t114;

    // 0x141e318f4: sar rax, cl
    rax = t115;

    // 0x141e318f7: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2792;

    // 0x141e318fb: sub rax, rsi
    rax = t116;

    // 0x141e31908: add rax, rdx
    rax = t117;

    // 0x141e3190b: imul rax, r15
    rax = v6791;

    // 0x141e31911: mov r12, rbx
    r12 = v6011;

    // 0x141e3191a: shr r14, cl
    r14 = t118;

    // 0x141e3191d: sub rdx, rax
    rdx = t119;

    // 0x141e31920: mov rcx, rdx
    rcx = v6829;

    // 0x141e31923: sub rcx, rsi
    rcx = t120;

    // 0x141e31930: imul r8, rsi
    r8 = t121;

    // 0x141e31934: add rax, rsi
    rax = t122;

    // 0x141e31937: add r14, rcx
    r14 = t123;

    // 0x141e3193a: mov rbx, qword ptr [rbp - 8]
    rbx = v6015;

    // 0x141e3193e: imul r14, rbx
    r14 = v6861;

    // 0x141e31942: sub rdx, r14
    rdx = t124;

    // 0x141e31945: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3458;

    // 0x141e3194c: add rcx, rsi
    rcx = t125;

    // 0x141e3194f: sub rcx, r14
    rcx = t126;

    // 0x141e31952: add rax, r14
    rax = t127;

    // 0x141e31955: add r8, rdx
    r8 = t128;

    // 0x141e31958: mov r14, qword ptr [rbp - 0x68]
    r14 = v6155;

    // 0x141e3195c: imul rdx, r14
    rdx = t129;

    // 0x141e31960: sub r8, rdx
    r8 = t130;

    // 0x141e31963: sub rcx, rdx
    rcx = t131;

    // 0x141e31966: add rax, rdx
    rax = t132;

    // 0x141e31969: mov r10, qword ptr [rbp - 0x10]
    r10 = v6288;

    // 0x141e31971: sub rcx, r8
    rcx = v6931;

    // 0x141e31974: add rax, r8
    rax = v6939;

    // 0x141e31981: add rdx, rax
    rdx = t133;

    // 0x141e31984: mov r13, qword ptr [rbp - 0x88]
    r13 = v3358;

    // 0x141e3198b: imul rcx, r13
    rcx = v6953;

    // 0x141e3198f: add rdx, rcx
    rdx = t134;

    // 0x141e31996: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3445;

    // 0x141e3199a: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4208;

    // 0x141e319a1: sub rdx, rcx
    rdx = t135;

    // 0x141e319a4: imul rdx, r15
    rdx = v7008;

    // 0x141e319ac: mov r9, qword ptr [rbp - 0x148]
    r9 = v3514;

    // 0x141e319b3: sub r9, rcx
    r9 = t136;

    // 0x141e319b6: sub r9, rdx
    r9 = t137;

    // 0x141e319b9: imul r9, rbx
    r9 = v7041;

    // 0x141e319bd: add r9, rdx
    r9 = t138;

    // 0x141e319ca: imul rax, rcx
    rax = t139;

    // 0x141e319ce: add rcx, r9
    rcx = t140;

    // 0x141e319d1: sub rax, r9
    rax = t141;

    // 0x141e319d4: neg r9
    r9 = t142;

    // 0x141e319d7: mov rdx, r9
    rdx = v7083;

    // 0x141e319da: imul rdx, r14
    rdx = t143;

    // 0x141e319de: add rcx, rdx
    rcx = t144;

    // 0x141e319e1: sub rax, rdx
    rax = t145;

    // 0x141e319e4: sub r9, rdx
    r9 = t146;

    // 0x141e319eb: add rcx, rax
    rcx = v7097;

    // 0x141e319ee: sub r9, rax
    r9 = v7113;

    // 0x141e319f1: imul r9, r13
    r9 = v7133;

    // 0x141e319f5: add r9, rcx
    r9 = t147;

    // 0x141e31a09: mov rax, rsi
    rax = v6883;

    // 0x141e31a0c: mov r8, qword ptr [rbp - 0x108]
    r8 = v3473;

    // 0x141e31a13: sub rax, r8
    rax = t148;

    // 0x141e31a16: sub rax, rcx
    rax = t149;

    // 0x141e31a23: add rdx, rax
    rdx = t150;

    // 0x141e31a28: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5679;

    // 0x141e31a39: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3967;

    // 0x141e31a40: or rdi, qword ptr [rbp - 0x128]
    rdi = v3773;

    // 0x141e31a49: or rdi, qword ptr [rbp - 0x130]
    rdi = v3813;

    // 0x141e31a56: mov rax, r10
    rax = v6947;

    // 0x141e31a59: or rax, rbx
    rax = v6869;

    // 0x141e31a5c: or rax, r13
    rax = v7255;

    // 0x141e31a5f: mov r9, r13
    r9 = v6979;

    // 0x141e31a62: or rax, rsi
    rax = v7262;

    // 0x141e31a65: mov r13, r14
    r13 = v6917;

    // 0x141e31a68: or rax, r14
    rax = t151;

    // 0x141e31a6b: imul rax, rdx
    rax = t152;

    // 0x141e31a83: mov rcx, r12
    rcx = v6805;

    // 0x141e31a90: or r11, qword ptr [rbp - 0x90]
    r11 = v2854;

    // 0x141e31a97: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4686;

    // 0x141e31a9b: mov rsi, rbx
    rsi = v7340;

    // 0x141e31a9e: mov r12, qword ptr [rbp - 0x150]
    r12 = v3501;

    // 0x141e31aa5: or rsi, r12
    rsi = t153;

    // 0x141e31aa8: lea rcx, [rbx + r12]
    rcx = t154;

    // 0x141e31aac: mov rdi, rcx
    rdi = v7353;

    // 0x141e31aaf: sub rcx, rsi
    rcx = t155;

    // 0x141e31ab2: add rax, rdx
    rax = t156;

    // 0x141e31ab5: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3471;

    // 0x141e31ab9: mov r14, qword ptr [rbp - 0x110]
    r14 = v4582;

    // 0x141e31ac0: sub rsi, r14
    rsi = t157;

    // 0x141e31ac3: or r11, r10
    r11 = v6947;

    // 0x141e31ac6: or r11, r9
    r11 = v7269;

    // 0x141e31ac9: or r11, r13
    r11 = t158;

    // 0x141e31acc: imul rsi, r11
    rsi = t159;

    // 0x141e31ad0: add rsi, r14
    rsi = t160;

    // 0x141e31ad7: mov rsi, rbx
    rsi = v7340;

    // 0x141e31ae4: and rsi, rdx
    rsi = t161;

    // 0x141e31ae7: and rdi, rdx
    rdi = t162;

    // 0x141e31aea: shr r12, 0x2a
    r12 = t163;

    // 0x141e31aee: shr rbx, 0x2a
    rbx = t164;

    // 0x141e31af2: mov r8d, ebx
    r8 = t165;

    // 0x141e31af5: or r8d, r12d
    r8 = t166;

    // 0x141e31afb: adc ebx, r12d
    rbx = t167;

    // 0x141e31afe: and rcx, rdx
    rcx = t168;

    // 0x141e31b01: mov r12, rdx
    r12 = v7431;

    // 0x141e31b07: sbb ebx, r8d
    rbx = t169;

    // 0x141e31b0a: shl rbx, 0x2a
    rbx = t170;

    // 0x141e31b0e: or rbx, rcx
    rbx = t171;

    // 0x141e31b11: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3488;

    // 0x141e31b15: sub rcx, rbx
    rcx = t172;

    // 0x141e31b18: imul rcx, r11
    rcx = t173;

    // 0x141e31b1c: add rcx, rbx
    rcx = t174;

    // 0x141e31b1f: mov rdx, rcx
    rdx = v7543;

    // 0x141e31b22: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3050;

    // 0x141e31b46: mov r8, rcx
    r8 = v7567;

    // 0x141e31b49: sub r8, rbx
    r8 = v7571;

    // 0x141e31b4c: mov r15, rbx
    r15 = v7553;

    // 0x141e31b4f: add r8, qword ptr [rbp - 0x118]
    r8 = v4467;

    // 0x141e31b56: imul r8, qword ptr [rbp - 8]
    r8 = v7583;

    // 0x141e31b5b: sub rcx, r8
    rcx = t175;

    // 0x141e31b5e: mov rsi, r13
    rsi = v7278;

    // 0x141e31b61: imul rsi, rcx
    rsi = t176;

    // 0x141e31b73: add rbx, rcx
    rbx = v7595;

    // 0x141e31b76: sub rcx, r15
    rcx = v7595;

    // 0x141e31b79: add rcx, qword ptr [rbp - 0xc0]
    rcx = t177;

    // 0x141e31b80: add rdi, r15
    rdi = v7581;

    // 0x141e31b83: add rdi, r8
    rdi = v7591;

    // 0x141e31b86: sub rbx, rsi
    rbx = t178;

    // 0x141e31b89: sub rcx, rsi
    rcx = t179;

    // 0x141e31b8c: add rdi, rsi
    rdi = t180;

    // 0x141e31b93: sub rcx, rbx
    rcx = v7663;

    // 0x141e31b96: add rdi, rbx
    rdi = v7671;

    // 0x141e31b99: imul rcx, r9
    rcx = v7683;

    // 0x141e31b9d: add rdi, rcx
    rdi = t181;

    // 0x141e31ba0: mov r13, qword ptr [rbp - 0x158]
    r13 = v3527;

    // 0x141e31ba7: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4350;

    // 0x141e31bae: sub r13, rcx
    r13 = t182;

    // 0x141e31bb1: imul r13, r11
    r13 = t183;

    // 0x141e31bb5: add r13, rcx
    r13 = t184;

    // 0x141e31bc2: mov rsi, r14
    rsi = v7375;

    // 0x141e31bc5: xor rsi, r10
    rsi = t185;

    // 0x141e31bc8: imul rsi, r10
    rsi = t186;

    // 0x141e31bcc: mov rcx, rsi
    rcx = v7746;

    // 0x141e31bcf: shr rcx, 0x3c
    rcx = t187;

    // 0x141e31bd3: mov r8, rsi
    r8 = v7746;

    // 0x141e31bd6: shr r8, 0x20
    r8 = t188;

    // 0x141e31bda: shr r8, cl
    r8 = t189;

    // 0x141e31bdd: xor r8, rsi
    r8 = t190;

    // 0x141e31bea: mov r15, r14
    r15 = v7375;

    // 0x141e31bed: xor r15, rsi
    r15 = t191;

    // 0x141e31bf0: imul r15, rsi
    r15 = t192;

    // 0x141e31bf4: mov rcx, r15
    rcx = v7793;

    // 0x141e31bf7: shr rcx, 0x3c
    rcx = t193;

    // 0x141e31bfb: mov rbx, r15
    rbx = v7793;

    // 0x141e31bfe: shr rbx, 0x20
    rbx = t194;

    // 0x141e31c02: shr rbx, cl
    rbx = t195;

    // 0x141e31c05: imul r8, r10
    r8 = t196;

    // 0x141e31c09: xor rbx, r15
    rbx = t197;

    // 0x141e31c0c: imul rbx, rsi
    rbx = t198;

    // 0x141e31c10: xor rbx, r8
    rbx = t199;

    // 0x141e31c1d: mov r10, r14
    r10 = v7375;

    // 0x141e31c20: xor r10, rsi
    r10 = t200;

    // 0x141e31c23: imul r10, rsi
    r10 = t201;

    // 0x141e31c27: mov rcx, r10
    rcx = v7855;

    // 0x141e31c2a: shr rcx, 0x3c
    rcx = t202;

    // 0x141e31c2e: mov r15, r10
    r15 = v7855;

    // 0x141e31c31: shr r15, 0x20
    r15 = t203;

    // 0x141e31c35: shr r15, cl
    r15 = t204;

    // 0x141e31c42: xor rcx, rbx
    rcx = t205;

    // 0x141e31c45: xor r15, r10
    r15 = t206;

    // 0x141e31c48: imul r15, rsi
    r15 = t207;

    // 0x141e31c4c: xor r15, r8
    r15 = t208;

    // 0x141e31c59: xor r10, r15
    r10 = t209;

    // 0x141e31c5c: or r10, rcx
    r10 = t210;

    // 0x141e31c69: mov rbx, r14
    rbx = v7375;

    // 0x141e31c6c: xor rbx, rsi
    rbx = t211;

    // 0x141e31c6f: imul rbx, rsi
    rbx = t212;

    // 0x141e31c73: mov rcx, rbx
    rcx = v7938;

    // 0x141e31c76: shr rcx, 0x3c
    rcx = t213;

    // 0x141e31c7a: mov r15, rbx
    r15 = v7938;

    // 0x141e31c7d: shr r15, 0x20
    r15 = t214;

    // 0x141e31c81: shr r15, cl
    r15 = t215;

    // 0x141e31c84: xor r15, rbx
    r15 = t216;

    // 0x141e31c87: imul r15, rsi
    r15 = t217;

    // 0x141e31c8b: xor r15, r8
    r15 = t218;

    // 0x141e31c98: xor rcx, r15
    rcx = t219;

    // 0x141e31c9b: mov rbx, qword ptr [rbp - 0x160]
    rbx = v3853;

    // 0x141e31ca2: add rbx, r14
    rbx = t220;

    // 0x141e31ca5: or rcx, r10
    rcx = t221;

    // 0x141e31ca8: setne cl
    rcx = t222;

    // 0x141e31cab: mov rsi, r14
    rsi = v7375;

    // 0x141e31cae: neg rsi
    rsi = t223;

    // 0x141e31cb1: and rsi, r12
    rsi = t224;

    // 0x141e31cba: sub r10, r14
    r10 = t225;

    // 0x141e31cbd: and r10, r12
    r10 = t226;

    // 0x141e31cc0: mov r8, r14
    r8 = v7375;

    // 0x141e31cc3: mov r15, r14
    r15 = v7375;

    // 0x141e31cc6: shr r8, 0x2a
    r8 = t227;

    // 0x141e31cce: sbb r8d, -1
    r8 = t228;

    // 0x141e31cda: mov r12, qword ptr [rbp - 0x178]
    r12 = v2673;

    // 0x141e31ce1: mov r14, qword ptr [rbp - 0x30]
    r14 = v6486;

    // 0x141e31ce9: mov r9, qword ptr [rbp - 0x48]
    r9 = v6985;

    // 0x141e31cf2: mov r9, qword ptr [rbp - 0x40]
    r9 = v7145;

    // 0x141e31cfb: mov r9, qword ptr [rbp - 0x180]
    r9 = v3417;

    // 0x141e31d0c: mov rax, qword ptr [rbp - 0x58]
    rax = v7410;

    // 0x141e31d30: sbb r8d, 0
    r8 = t229;

    // 0x141e31d34: neg r8d
    r8 = t230;

    // 0x141e31d37: shr r8d, 0x15
    r8 = t231;

    // 0x141e31d3b: and r8d, 1
    r8 = t232;

    // 0x141e31d3f: mov rsi, r15
    rsi = v8049;

    // 0x141e31d42: shr rsi, 0x3f
    rsi = t233;

    // 0x141e31d46: mov eax, esi
    rax = t234;

    // 0x141e31d48: and al, r8b
    rax = t235;

    // 0x141e31d4b: xor al, r8b
    rax = t236;

    // 0x141e31d4e: xor al, 1
    rax = t237;

    // 0x141e31d50: and al, cl
    rax = t238;

    // 0x141e31d52: and sil, al
    rsi = t239;

    // 0x141e31d55: xor sil, al
    rsi = t240;

    // 0x141e31d58: movzx eax, sil
    rax = t241;

    // 0x141e31d5c: imul rax, rbx
    rax = t242;

    // 0x141e31d60: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3872;

    // 0x141e31d67: sub rcx, rax
    rcx = t243;

    // 0x141e31d6a: imul rcx, r11
    rcx = t244;

    // 0x141e31d6e: mov rsi, rcx
    rsi = v8302;

    // 0x141e31d71: add rax, qword ptr [rbp - 0x170]
    rax = t245;

    // 0x141e31d82: add rcx, rax
    rcx = t246;

    // 0x141e31d85: add rcx, rsi
    rcx = t247;

    // 0x141e31d90: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3540;

    // 0x141e31d97: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7301;

    // 0x141e31d9b: sub rdx, rcx
    rdx = t248;

    // 0x141e31d9e: imul rdx, qword ptr [rbp - 0x28]
    rdx = v8349;

    // 0x141e31da3: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v6133;

    // 0x141e31daa: sub rsi, rcx
    rsi = t249;

    // 0x141e31dad: sub rsi, rdx
    rsi = t250;

    // 0x141e31db0: mov r8, qword ptr [rbp - 8]
    r8 = v6015;

    // 0x141e31db4: imul rsi, r8
    rsi = v8371;

    // 0x141e31db8: add rsi, rdx
    rsi = t251;

    // 0x141e31dbb: mov rdx, rsi
    rdx = v8385;

    // 0x141e31dc8: imul rax, rcx
    rax = t252;

    // 0x141e31dcc: add rcx, rsi
    rcx = t253;

    // 0x141e31dcf: sub rax, rsi
    rax = t254;

    // 0x141e31dd2: neg rdx
    rdx = t255;

    // 0x141e31dd5: mov rsi, rdx
    rsi = v8417;

    // 0x141e31dd8: mov r11, qword ptr [rbp - 0x68]
    r11 = v6155;

    // 0x141e31ddc: imul rsi, r11
    rsi = t256;

    // 0x141e31de0: add rcx, rsi
    rcx = t257;

    // 0x141e31de3: sub rax, rsi
    rax = t258;

    // 0x141e31de6: sub rdx, rsi
    rdx = t259;

    // 0x141e31de9: mov r9, qword ptr [rbp - 0x10]
    r9 = v6288;

    // 0x141e31df1: add rcx, rax
    rcx = v8433;

    // 0x141e31df4: sub rdx, rax
    rdx = v8449;

    // 0x141e31df7: imul rdx, qword ptr [rbp - 0x88]
    rdx = v8471;

    // 0x141e31dff: add rdx, rcx
    rdx = t260;

    // 0x141e31e1b: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5701;

    // 0x141e31e2d: sub rcx, rax
    rcx = v8518;

    // 0x141e31e34: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6392;

    // 0x141e31e38: sub rdx, rax
    rdx = v8532;

    // 0x141e31e3b: sub rdx, rcx
    rdx = v8534;

    // 0x141e31e3e: mov rdi, rdx
    rdi = v8542;

    // 0x141e31e4e: add rax, qword ptr [rbp - 0xa0]
    rax = v3432;

    // 0x141e31e55: add rax, rcx
    rax = v8562;

    // 0x141e31e65: mov r10, qword ptr [rbp - 0x98]
    r10 = v3327;

    // 0x141e31e70: add rcx, rdx
    rcx = v8580;

    // 0x141e31e85: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3989;

    // 0x141e31e89: imul rax, rdx
    rax = v8613;

    // 0x141e31e97: imul rcx, rdx
    rcx = v8621;

    // 0x141e31eac: sub rcx, rdx
    rcx = v8623;

    // 0x141e31ebc: imul rsi, r8
    rsi = v8651;

    // 0x141e31ed0: imul rdi, r11
    rdi = t261;

    // 0x141e31ed4: sub rcx, rdi
    rcx = t262;

    // 0x141e31ee1: add r8, rcx
    r8 = t263;

    // 0x141e31ee8: sub rcx, r8
    rcx = v8685;

    // 0x141e31ef5: add r9, rcx
    r9 = t264;

    // 0x141e31ef8: imul r9, qword ptr [rbp - 0xa8]
    r9 = v8717;

    // 0x141e31f00: sub rcx, r9
    rcx = t265;

    // 0x141e31f0b: add rax, rdx
    rax = v8741;

    // 0x141e31f11: add rax, rdi
    rax = t266;

    // 0x141e31f14: add rax, r8
    rax = v8765;

    // 0x141e31f17: add rax, r9
    rax = t267;

    // 0x141e31f1a: add rax, rcx
    rax = v8781;

    // 0x141e31f27: add rcx, rax
    rcx = t268;

    // 0x141e31f2a: add rcx, r14
    rcx = t269;

    // 0x141e31f34: pop rbp
    rbp = v2057;

    // 0x140418c97: mov rsp, r12
    rsp = v8085;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8100;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8113;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8126;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7365;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8150;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7551;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7703;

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
    rbx = v7727;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8326;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8483;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140418ca7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t270;
    *(uint8_t*)0x7fff001fee4e = t271;
    *(uint8_t*)0x7fff001fee4d = t272;
    *(uint8_t*)0x7fff001fee4c = t273;
    *(uint8_t*)0x7fff001fee4b = t274;
    *(uint8_t*)0x7fff001fee4a = t275;
    *(uint8_t*)0x7fff001fee49 = t276;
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
    *(uint8_t*)0x7fff001fee77 = t277;
    *(uint8_t*)0x7fff001fee76 = t278;
    *(uint8_t*)0x7fff001fee75 = t279;
    *(uint8_t*)0x7fff001fee74 = t280;
    *(uint8_t*)0x7fff001fee73 = t281;
    *(uint8_t*)0x7fff001fee72 = t282;
    *(uint8_t*)0x7fff001fee71 = t283;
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
    *(uint8_t*)0x7fff001fee97 = t284;
    *(uint8_t*)0x7fff001fee96 = t285;
    *(uint8_t*)0x7fff001fee95 = t286;
    *(uint8_t*)0x7fff001fee94 = t287;
    *(uint8_t*)0x7fff001fee93 = t288;
    *(uint8_t*)0x7fff001fee92 = t289;
    *(uint8_t*)0x7fff001fee91 = t290;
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
    *(uint8_t*)0x7fff001feecf = t291;
    *(uint8_t*)0x7fff001feece = t292;
    *(uint8_t*)0x7fff001feecd = t293;
    *(uint8_t*)0x7fff001feecc = t294;
    *(uint8_t*)0x7fff001feecb = t295;
    *(uint8_t*)0x7fff001feeca = t296;
    *(uint8_t*)0x7fff001feec9 = t297;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t298;
    *(uint8_t*)0x7fff001fee26 = t299;
    *(uint8_t*)0x7fff001fee25 = t300;
    *(uint8_t*)0x7fff001fee24 = t301;
    *(uint8_t*)0x7fff001fee23 = t302;
    *(uint8_t*)0x7fff001fee22 = t303;
    *(uint8_t*)0x7fff001fee21 = t304;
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
    *(uint8_t*)0x7fff001fef2f = t305;
    *(uint8_t*)0x7fff001fef2e = t306;
    *(uint8_t*)0x7fff001fef2d = t307;
    *(uint8_t*)0x7fff001fef2c = t308;
    *(uint8_t*)0x7fff001fef2b = t309;
    *(uint8_t*)0x7fff001fef2a = t310;
    *(uint8_t*)0x7fff001fef29 = t311;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t312;
    *(uint8_t*)0x7fff001fef3e = t313;
    *(uint8_t*)0x7fff001fef3d = t314;
    *(uint8_t*)0x7fff001fef3c = t315;
    *(uint8_t*)0x7fff001fef3b = t316;
    *(uint8_t*)0x7fff001fef3a = t317;
    *(uint8_t*)0x7fff001fef39 = t318;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t319;
    *(uint8_t*)0x7fff001fef46 = t320;
    *(uint8_t*)0x7fff001fef45 = t321;
    *(uint8_t*)0x7fff001fef44 = t322;
    *(uint8_t*)0x7fff001fef43 = t323;
    *(uint8_t*)0x7fff001fef42 = t324;
    *(uint8_t*)0x7fff001fef41 = t325;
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
    *(uint8_t*)0x7fff001fef67 = t326;
    *(uint8_t*)0x7fff001fef66 = t327;
    *(uint8_t*)0x7fff001fef65 = t328;
    *(uint8_t*)0x7fff001fef64 = t329;
    *(uint8_t*)0x7fff001fef63 = t330;
    *(uint8_t*)0x7fff001fef62 = t331;
    *(uint8_t*)0x7fff001fef61 = t332;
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
    *(uint8_t*)0x7fff001fef97 = t333;
    *(uint8_t*)0x7fff001fef96 = t334;
    *(uint8_t*)0x7fff001fef95 = t335;
    *(uint8_t*)0x7fff001fef94 = t336;
    *(uint8_t*)0x7fff001fef93 = t337;
    *(uint8_t*)0x7fff001fef92 = t338;
    *(uint8_t*)0x7fff001fef91 = t339;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t340;
    *(uint8_t*)0x7fff001fef9e = t341;
    *(uint8_t*)0x7fff001fef9d = t342;
    *(uint8_t*)0x7fff001fef9c = t343;
    *(uint8_t*)0x7fff001fef9b = t344;
    *(uint8_t*)0x7fff001fef9a = t345;
    *(uint8_t*)0x7fff001fef99 = t346;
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
    *(uint8_t*)0x7fff001fefb7 = t347;
    *(uint8_t*)0x7fff001fefb6 = t348;
    *(uint8_t*)0x7fff001fefb5 = t349;
    *(uint8_t*)0x7fff001fefb4 = t350;
    *(uint8_t*)0x7fff001fefb3 = t351;
    *(uint8_t*)0x7fff001fefb2 = t352;
    *(uint8_t*)0x7fff001fefb1 = t353;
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

    // 0x1403eab6e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141141740: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141141751: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141e30bee: push rbp
    *(uint8_t*)0x7fff001fee37 = t326;
    *(uint8_t*)0x7fff001fee36 = t327;
    *(uint8_t*)0x7fff001fee35 = t328;
    *(uint8_t*)0x7fff001fee34 = t329;
    *(uint8_t*)0x7fff001fee33 = t330;
    *(uint8_t*)0x7fff001fee32 = t331;
    *(uint8_t*)0x7fff001fee31 = t332;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e30bfe: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t354;
    *(uint8_t*)0x7fff001fedee = t355;
    *(uint8_t*)0x7fff001feded = t356;
    *(uint8_t*)0x7fff001fedec = t357;
    *(uint8_t*)0x7fff001fedeb = t358;
    *(uint8_t*)0x7fff001fedea = t359;
    *(uint8_t*)0x7fff001fede9 = t360;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x141e30c30: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t361;
    *(uint8_t*)0x7fff001fedf6 = t362;
    *(uint8_t*)0x7fff001fedf5 = t363;
    *(uint8_t*)0x7fff001fedf4 = t364;
    *(uint8_t*)0x7fff001fedf3 = t365;
    *(uint8_t*)0x7fff001fedf2 = t366;
    *(uint8_t*)0x7fff001fedf1 = t367;
    *(uint64_t*)0x7fff001fedf0 = v2820;

    // 0x141e30c40: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5fb6ff3e4de230e7;

    // 0x141e30c49: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2854;

    // 0x141e30c5c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5fb6ff3e4de230e8;

    // 0x141e30c65: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2886;

    // 0x141e30ca6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2965;

    // 0x141e30cb6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x661620424461abe;

    // 0x141e30d37: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3050;

    // 0x141e30d5a: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3095;

    // 0x141e30d71: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v3004;

    // 0x141e30dbd: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xbfeeca63568eca0e;

    // 0x141e30dce: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3327;

    // 0x141e30dd8: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3345;

    // 0x141e30de2: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3358;

    // 0x141e30e19: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x60;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x4;
    *(uint64_t*)0x7fff001fecb0 = v3417;

    // 0x141e30e24: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xa3;
    *(uint8_t*)0x7fff001fed96 = 0x98;
    *(uint8_t*)0x7fff001fed95 = 0xc4;
    *(uint8_t*)0x7fff001fed94 = 0x83;
    *(uint8_t*)0x7fff001fed93 = 0x83;
    *(uint8_t*)0x7fff001fed92 = 0x9f;
    *(uint8_t*)0x7fff001fed91 = 0xb8;
    *(uint64_t*)0x7fff001fed90 = v3432;

    // 0x141e30e30: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t368;
    *(uint8_t*)0x7fff001fedfe = t369;
    *(uint8_t*)0x7fff001fedfd = t370;
    *(uint8_t*)0x7fff001fedfc = t371;
    *(uint8_t*)0x7fff001fedfb = t372;
    *(uint8_t*)0x7fff001fedfa = t373;
    *(uint8_t*)0x7fff001fedf9 = t374;
    *(uint64_t*)0x7fff001fedf8 = v3445;

    // 0x141e30e39: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t375;
    *(uint8_t*)0x7fff001fecf6 = t376;
    *(uint8_t*)0x7fff001fecf5 = t377;
    *(uint8_t*)0x7fff001fecf4 = t378;
    *(uint8_t*)0x7fff001fecf3 = t379;
    *(uint8_t*)0x7fff001fecf2 = t380;
    *(uint8_t*)0x7fff001fecf1 = t381;
    *(uint64_t*)0x7fff001fecf0 = v3458;

    // 0x141e30e58: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v3475;

    // 0x141e30e64: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t382;
    *(uint8_t*)0x7fff001fedb6 = t383;
    *(uint8_t*)0x7fff001fedb5 = t384;
    *(uint8_t*)0x7fff001fedb4 = t385;
    *(uint8_t*)0x7fff001fedb3 = t386;
    *(uint8_t*)0x7fff001fedb2 = t387;
    *(uint8_t*)0x7fff001fedb1 = t388;
    *(uint64_t*)0x7fff001fedb0 = v3488;

    // 0x141e30e70: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t389;
    *(uint8_t*)0x7fff001fece6 = t390;
    *(uint8_t*)0x7fff001fece5 = t391;
    *(uint8_t*)0x7fff001fece4 = t392;
    *(uint8_t*)0x7fff001fece3 = t393;
    *(uint8_t*)0x7fff001fece2 = t394;
    *(uint8_t*)0x7fff001fece1 = t395;
    *(uint64_t*)0x7fff001fece0 = v3501;

    // 0x141e30e7f: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t396;
    *(uint8_t*)0x7fff001fecee = t397;
    *(uint8_t*)0x7fff001feced = t398;
    *(uint8_t*)0x7fff001fecec = t399;
    *(uint8_t*)0x7fff001feceb = t400;
    *(uint8_t*)0x7fff001fecea = t401;
    *(uint8_t*)0x7fff001fece9 = t402;
    *(uint64_t*)0x7fff001fece8 = v3514;

    // 0x141e30e8e: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t403;
    *(uint8_t*)0x7fff001fecde = t404;
    *(uint8_t*)0x7fff001fecdd = t405;
    *(uint8_t*)0x7fff001fecdc = t406;
    *(uint8_t*)0x7fff001fecdb = t407;
    *(uint8_t*)0x7fff001fecda = t408;
    *(uint8_t*)0x7fff001fecd9 = t409;
    *(uint64_t*)0x7fff001fecd8 = v3527;

    // 0x141e30e9d: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t410;
    *(uint8_t*)0x7fff001fecae = t411;
    *(uint8_t*)0x7fff001fecad = t412;
    *(uint8_t*)0x7fff001fecac = t413;
    *(uint8_t*)0x7fff001fecab = t414;
    *(uint8_t*)0x7fff001fecaa = t415;
    *(uint8_t*)0x7fff001feca9 = t416;
    *(uint64_t*)0x7fff001feca8 = v3540;

    // 0x141e30eb6: mov qword ptr [rbp - 0x178], r12
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xee;
    *(uint64_t*)0x7fff001fecb8 = v2673;

    // 0x141e30f56: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3613;

    // 0x141e30f82: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3773;

    // 0x141e30fa0: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3813;

    // 0x141e30fb4: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x4;
    *(uint8_t*)0x7fff001fecc6 = 0x1b;
    *(uint8_t*)0x7fff001fecc5 = 0x10;
    *(uint8_t*)0x7fff001fecc4 = 0x8d;
    *(uint8_t*)0x7fff001fecc3 = 0xca;
    *(uint8_t*)0x7fff001fecc2 = 0x3;
    *(uint8_t*)0x7fff001fecc1 = 0x35;
    *(uint64_t*)0x7fff001fecc0 = v3833;

    // 0x141e30fc8: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x45;
    *(uint8_t*)0x7fff001fecd6 = 0xf2;
    *(uint8_t*)0x7fff001fecd5 = 0x15;
    *(uint8_t*)0x7fff001fecd4 = 0x88;
    *(uint8_t*)0x7fff001fecd3 = 0x7e;
    *(uint8_t*)0x7fff001fecd2 = 0xb3;
    *(uint8_t*)0x7fff001fecd1 = 0x21;
    *(uint64_t*)0x7fff001fecd0 = v3853;

    // 0x141e30fd2: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = t417;
    *(uint8_t*)0x7fff001fecce = t418;
    *(uint8_t*)0x7fff001feccd = t419;
    *(uint8_t*)0x7fff001feccc = t420;
    *(uint8_t*)0x7fff001feccb = t421;
    *(uint8_t*)0x7fff001fecca = t422;
    *(uint8_t*)0x7fff001fecc9 = t423;
    *(uint64_t*)0x7fff001fecc8 = v3872;

    // 0x141e3101e: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3967;

    // 0x141e31032: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3989;

    // 0x141e31039: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t424;
    *(uint8_t*)0x7fff001fedde = t425;
    *(uint8_t*)0x7fff001feddd = t426;
    *(uint8_t*)0x7fff001feddc = t427;
    *(uint8_t*)0x7fff001feddb = t428;
    *(uint8_t*)0x7fff001fedda = t429;
    *(uint8_t*)0x7fff001fedd9 = t430;
    *(uint64_t*)0x7fff001fedd8 = v3471;

    // 0x141e3103d: mov ecx, r10d
    *(bytes<0>*)<sym> = t431;

    // 0x141e31040: and ecx, 0x69ca2d07
    *(bytes<0>*)<sym> = t432;

    // 0x141e31046: add ecx, ecx
    *(bytes<0>*)<sym> = t433;

    // 0x141e31096: and r10d, 0x19645bdc
    *(bytes<0>*)<sym> = t434;

    // 0x141e310a2: cmp rsi, r8
    *(bytes<0>*)<sym> = t435;

    // 0x141e310a8: or ebx, r10d
    *(bytes<0>*)<sym> = t436;

    // 0x141e310ab: cmp r8, r9
    *(bytes<0>*)<sym> = t437;

    // 0x141e310ae: adc r12d, 0
    *(bytes<0>*)<sym> = t438;

    // 0x141e310b2: sub r12d, ebx
    *(bytes<0>*)<sym> = t439;

    // 0x141e310b5: add r12d, 0x1cb22dee
    *(bytes<0>*)<sym> = t440;

    // 0x141e310c3: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = t441;
    *(uint8_t*)0x7fff001fed36 = t442;
    *(uint8_t*)0x7fff001fed35 = t443;
    *(uint8_t*)0x7fff001fed34 = t444;
    *(uint8_t*)0x7fff001fed33 = t445;
    *(uint8_t*)0x7fff001fed32 = t446;
    *(uint8_t*)0x7fff001fed31 = t447;
    *(uint64_t*)0x7fff001fed30 = v4208;

    // 0x141e310ca: mov qword ptr [rdi + rdx], r12
    *(uint8_t*)0x7fff001feca7 = t441;
    *(uint8_t*)0x7fff001feca6 = t442;
    *(uint8_t*)0x7fff001feca5 = t443;
    *(uint8_t*)0x7fff001feca4 = t444;
    *(uint8_t*)0x7fff001feca3 = t445;
    *(uint8_t*)0x7fff001feca2 = t446;
    *(uint8_t*)0x7fff001feca1 = t447;
    *(uint64_t*)0x7fff001feca0 = v4208;

    // 0x141e310e1: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v3473;

    // 0x141e31133: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t448;
    *(uint8_t*)0x7fff001fecfe = t449;
    *(uint8_t*)0x7fff001fecfd = t450;
    *(uint8_t*)0x7fff001fecfc = t451;
    *(uint8_t*)0x7fff001fecfb = t452;
    *(uint8_t*)0x7fff001fecfa = t453;
    *(uint8_t*)0x7fff001fecf9 = t454;
    *(uint64_t*)0x7fff001fecf8 = v4350;

    // 0x141e31155: cmp r8, rdi
    *(bytes<0>*)<sym> = t455;

    // 0x141e31158: adc r9d, 0
    *(bytes<0>*)<sym> = t456;

    // 0x141e31184: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t457;
    *(uint8_t*)0x7fff001fed1e = t458;
    *(uint8_t*)0x7fff001fed1d = t459;
    *(uint8_t*)0x7fff001fed1c = t460;
    *(uint8_t*)0x7fff001fed1b = t461;
    *(uint8_t*)0x7fff001fed1a = t462;
    *(uint8_t*)0x7fff001fed19 = t463;
    *(uint64_t*)0x7fff001fed18 = v4467;

    // 0x141e3119c: cmp r8, rdi
    *(bytes<0>*)<sym> = t464;

    // 0x141e3119f: adc r9d, 0
    *(bytes<0>*)<sym> = t465;

    // 0x141e311cb: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t466;
    *(uint8_t*)0x7fff001fed26 = t467;
    *(uint8_t*)0x7fff001fed25 = t468;
    *(uint8_t*)0x7fff001fed24 = t469;
    *(uint8_t*)0x7fff001fed23 = t470;
    *(uint8_t*)0x7fff001fed22 = t471;
    *(uint8_t*)0x7fff001fed21 = t472;
    *(uint64_t*)0x7fff001fed20 = v4582;

    // 0x141e31222: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t473;
    *(uint8_t*)0x7fff001fedc6 = t474;
    *(uint8_t*)0x7fff001fedc5 = t475;
    *(uint8_t*)0x7fff001fedc4 = t476;
    *(uint8_t*)0x7fff001fedc3 = t477;
    *(uint8_t*)0x7fff001fedc2 = t478;
    *(uint8_t*)0x7fff001fedc1 = t479;
    *(uint64_t*)0x7fff001fedc0 = v4686;

    // 0x141e312db: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xc6;
    *(uint8_t*)0x7fff001fed4e = 0x12;
    *(uint8_t*)0x7fff001fed4d = 0x4d;
    *(uint8_t*)0x7fff001fed4c = 0x97;
    *(uint8_t*)0x7fff001fed4b = 0x7d;
    *(uint8_t*)0x7fff001fed4a = 0x6d;
    *(uint8_t*)0x7fff001fed49 = 0x11;
    *(uint64_t*)0x7fff001fed48 = v4911;

    // 0x141e312fc: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0xf6;
    *(uint8_t*)0x7fff001fed7e = 0xfb;
    *(uint8_t*)0x7fff001fed7d = 0x30;
    *(uint8_t*)0x7fff001fed7c = 0x96;
    *(uint8_t*)0x7fff001fed7b = 0xbc;
    *(uint8_t*)0x7fff001fed7a = 0xc;
    *(uint8_t*)0x7fff001fed79 = 0x7b;
    *(uint64_t*)0x7fff001fed78 = v2807;

    // 0x141e31378: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x39;
    *(uint8_t*)0x7fff001fed56 = 0xee;
    *(uint8_t*)0x7fff001fed55 = 0x32;
    *(uint8_t*)0x7fff001fed54 = 0x67;
    *(uint8_t*)0x7fff001fed53 = 0x82;
    *(uint8_t*)0x7fff001fed52 = 0xb2;
    *(uint8_t*)0x7fff001fed51 = 0xde;
    *(uint64_t*)0x7fff001fed50 = v5074;

    // 0x141e313d2: cmp rcx, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e313dc: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e313f0: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x1;
    *(uint8_t*)0x7fff001fed76 = 0x52;
    *(uint8_t*)0x7fff001fed75 = 0xab;
    *(uint8_t*)0x7fff001fed74 = 0xe7;
    *(uint8_t*)0x7fff001fed73 = 0x9d;
    *(uint8_t*)0x7fff001fed72 = 0xb8;
    *(uint8_t*)0x7fff001fed71 = 0xe8;
    *(uint64_t*)0x7fff001fed70 = v5242;

    // 0x141e31425: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x1;
    *(uint8_t*)0x7fff001fed6e = 0x52;
    *(uint8_t*)0x7fff001fed6d = 0xab;
    *(uint8_t*)0x7fff001fed6c = 0xe7;
    *(uint8_t*)0x7fff001fed6b = 0x9d;
    *(uint8_t*)0x7fff001fed6a = 0xb8;
    *(uint8_t*)0x7fff001fed69 = 0xe8;
    *(uint64_t*)0x7fff001fed68 = v5310;

    // 0x141e3151d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xfe;
    *(uint8_t*)0x7fff001fed5e = 0xe5;
    *(uint8_t*)0x7fff001fed5d = 0xbe;
    *(uint8_t*)0x7fff001fed5c = 0xdf;
    *(uint8_t*)0x7fff001fed5b = 0xbd;
    *(uint8_t*)0x7fff001fed5a = 0x7e;
    *(uint8_t*)0x7fff001fed59 = 0xbd;
    *(uint64_t*)0x7fff001fed58 = v5597;

    // 0x141e31567: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xf0;
    *(uint8_t*)0x7fff001fed66 = 0xd9;
    *(uint8_t*)0x7fff001fed65 = 0x9a;
    *(uint8_t*)0x7fff001fed64 = 0x71;
    *(uint8_t*)0x7fff001fed63 = 0x8c;
    *(uint8_t*)0x7fff001fed62 = 0xc4;
    *(uint8_t*)0x7fff001fed61 = 0xa8;
    *(uint64_t*)0x7fff001fed60 = v5679;

    // 0x141e3157b: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5701;

    // 0x141e315ae: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x2a;
    *(uint8_t*)0x7fff001fed3e = 0x58;
    *(uint8_t*)0x7fff001fed3d = 0x75;
    *(uint8_t*)0x7fff001fed3c = 0xcc;
    *(uint8_t*)0x7fff001fed3b = 0x20;
    *(uint8_t*)0x7fff001fed3a = 0x55;
    *(uint8_t*)0x7fff001fed39 = 0x4c;
    *(uint64_t*)0x7fff001fed38 = v5772;

    // 0x141e31686: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6015;

    // 0x141e316dd: cmp r14, rcx
    *(bytes<0>*)<sym> = t480;

    // 0x141e316ee: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t481;
    *(uint8_t*)0x7fff001fed46 = t482;
    *(uint8_t*)0x7fff001fed45 = t483;
    *(uint8_t*)0x7fff001fed44 = t484;
    *(uint8_t*)0x7fff001fed43 = t485;
    *(uint8_t*)0x7fff001fed42 = t486;
    *(uint8_t*)0x7fff001fed41 = t487;
    *(uint64_t*)0x7fff001fed40 = v6133;

    // 0x141e316fd: movzx eax, al
    *(bytes<0>*)<sym> = t488;
    *(bytes<0>*)<sym> = t489;

    // 0x141e31700: and ecx, eax
    *(bytes<0>*)<sym> = t490;

    // 0x141e31705: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t491;
    *(uint8_t*)0x7fff001fedce = t492;
    *(uint8_t*)0x7fff001fedcd = t493;
    *(uint8_t*)0x7fff001fedcc = t494;
    *(uint8_t*)0x7fff001fedcb = t495;
    *(uint8_t*)0x7fff001fedca = t496;
    *(uint8_t*)0x7fff001fedc9 = t497;
    *(uint64_t*)0x7fff001fedc8 = v6155;

    // 0x141e3176f: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6288;

    // 0x141e317c8: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x88;
    *(uint8_t*)0x7fff001fee1e = 0x34;
    *(uint8_t*)0x7fff001fee1d = 0xec;
    *(uint8_t*)0x7fff001fee1c = 0x9e;
    *(uint8_t*)0x7fff001fee1b = 0xba;
    *(uint8_t*)0x7fff001fee1a = 0x9c;
    *(uint8_t*)0x7fff001fee19 = 0x81;
    *(uint64_t*)0x7fff001fee18 = v6392;

    // 0x141e31804: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t498;
    *(uint8_t*)0x7fff001fee06 = t499;
    *(uint8_t*)0x7fff001fee05 = t500;
    *(uint8_t*)0x7fff001fee04 = t501;
    *(uint8_t*)0x7fff001fee03 = t502;
    *(uint8_t*)0x7fff001fee02 = t503;
    *(uint8_t*)0x7fff001fee01 = t504;
    *(uint64_t*)0x7fff001fee00 = v6486;

    // 0x141e318cf: cmp rdi, rsi
    *(bytes<0>*)<sym> = t505;

    // 0x141e318d2: adc eax, edx
    *(bytes<0>*)<sym> = t506;

    // 0x141e318e9: mov qword ptr [rsi + rdx], r9
    *(uint8_t*)0x7fff001ff00f = 0x1;
    *(uint8_t*)0x7fff001ff00e = 0x52;
    *(uint8_t*)0x7fff001ff00d = 0xab;
    *(uint8_t*)0x7fff001ff00c = 0xe7;
    *(uint8_t*)0x7fff001ff00b = 0x9d;
    *(uint8_t*)0x7fff001ff00a = 0xb8;
    *(uint8_t*)0x7fff001ff009 = 0xe8;
    *(uint64_t*)0x7fff001ff008 = v6745;

    // 0x141e31992: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t507;
    *(uint8_t*)0x7fff001fedee = t508;
    *(uint8_t*)0x7fff001feded = t509;
    *(uint8_t*)0x7fff001fedec = t510;
    *(uint8_t*)0x7fff001fedeb = t511;
    *(uint8_t*)0x7fff001fedea = t512;
    *(uint8_t*)0x7fff001fede9 = t513;
    *(uint64_t*)0x7fff001fede8 = v6985;

    // 0x141e319a8: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6686;

    // 0x141e319f8: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t514;
    *(uint8_t*)0x7fff001fedf6 = t515;
    *(uint8_t*)0x7fff001fedf5 = t516;
    *(uint8_t*)0x7fff001fedf4 = t517;
    *(uint8_t*)0x7fff001fedf3 = t518;
    *(uint8_t*)0x7fff001fedf2 = t519;
    *(uint8_t*)0x7fff001fedf1 = t520;
    *(uint64_t*)0x7fff001fedf0 = v7145;

    // 0x141e31a7f: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0xd6;
    *(uint8_t*)0x7fff001fedfe = 0x66;
    *(uint8_t*)0x7fff001fedfd = 0x89;
    *(uint8_t*)0x7fff001fedfc = 0xc5;
    *(uint8_t*)0x7fff001fedfb = 0x19;
    *(uint8_t*)0x7fff001fedfa = 0x8e;
    *(uint8_t*)0x7fff001fedf9 = 0xe7;
    *(uint64_t*)0x7fff001fedf8 = v7301;

    // 0x141e31ad3: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t521;
    *(uint8_t*)0x7fff001fedde = t522;
    *(uint8_t*)0x7fff001feddd = t523;
    *(uint8_t*)0x7fff001feddc = t524;
    *(uint8_t*)0x7fff001feddb = t525;
    *(uint8_t*)0x7fff001fedda = t526;
    *(uint8_t*)0x7fff001fedd9 = t527;
    *(uint64_t*)0x7fff001fedd8 = v7410;

    // 0x141e31af2: mov r8d, ebx
    *(bytes<0>*)<sym> = t528;

    // 0x141e31af5: or r8d, r12d
    *(bytes<0>*)<sym> = t529;

    // 0x141e31af8: cmp rdi, rsi
    *(bytes<0>*)<sym> = t530;

    // 0x141e31afb: adc ebx, r12d
    *(bytes<0>*)<sym> = t531;

    // 0x141e31b04: cmp rdi, rcx
    *(bytes<0>*)<sym> = t532;

    // 0x141e31b07: sbb ebx, r8d
    *(bytes<0>*)<sym> = t533;

    // 0x141e31cca: cmp rsi, 1
    *(bytes<0>*)<sym> = t534;

    // 0x141e31cce: sbb r8d, -1
    *(bytes<0>*)<sym> = t535;

    // 0x141e31cd7: cmp r10, rsi
    *(bytes<0>*)<sym> = t536;

    // 0x141e31ce5: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t537;
    *(uint8_t*)0x7fff001fee46 = t538;
    *(uint8_t*)0x7fff001fee45 = t539;
    *(uint8_t*)0x7fff001fee44 = t540;
    *(uint8_t*)0x7fff001fee43 = t541;
    *(uint8_t*)0x7fff001fee42 = t542;
    *(uint8_t*)0x7fff001fee41 = t543;
    *(uint64_t*)0x7fff001fee40 = v8087;

    // 0x141e31ced: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t544;
    *(uint8_t*)0x7fff001fee4e = t545;
    *(uint8_t*)0x7fff001fee4d = t546;
    *(uint8_t*)0x7fff001fee4c = t547;
    *(uint8_t*)0x7fff001fee4b = t548;
    *(uint8_t*)0x7fff001fee4a = t549;
    *(uint8_t*)0x7fff001fee49 = t550;
    *(uint64_t*)0x7fff001fee48 = v8100;

    // 0x141e31cf6: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t551;
    *(uint8_t*)0x7fff001fee76 = t552;
    *(uint8_t*)0x7fff001fee75 = t553;
    *(uint8_t*)0x7fff001fee74 = t554;
    *(uint8_t*)0x7fff001fee73 = t555;
    *(uint8_t*)0x7fff001fee72 = t556;
    *(uint8_t*)0x7fff001fee71 = t557;
    *(uint64_t*)0x7fff001fee70 = v8113;

    // 0x141e31d02: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8126;

    // 0x141e31d07: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t558;
    *(uint8_t*)0x7fff001fee96 = t559;
    *(uint8_t*)0x7fff001fee95 = t560;
    *(uint8_t*)0x7fff001fee94 = t561;
    *(uint8_t*)0x7fff001fee93 = t562;
    *(uint8_t*)0x7fff001fee92 = t563;
    *(uint8_t*)0x7fff001fee91 = t564;
    *(uint64_t*)0x7fff001fee90 = v7365;

    // 0x141e31d10: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t565;
    *(uint8_t*)0x7fff001feece = t566;
    *(uint8_t*)0x7fff001feecd = t567;
    *(uint8_t*)0x7fff001feecc = t568;
    *(uint8_t*)0x7fff001feecb = t569;
    *(uint8_t*)0x7fff001feeca = t570;
    *(uint8_t*)0x7fff001feec9 = t571;
    *(uint64_t*)0x7fff001feec8 = v8150;

    // 0x141e31d18: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t572;
    *(uint8_t*)0x7fff001fef2e = t573;
    *(uint8_t*)0x7fff001fef2d = t574;
    *(uint8_t*)0x7fff001fef2c = t575;
    *(uint8_t*)0x7fff001fef2b = t576;
    *(uint8_t*)0x7fff001fef2a = t577;
    *(uint8_t*)0x7fff001fef29 = t578;
    *(uint64_t*)0x7fff001fef28 = v7551;

    // 0x141e31d20: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t579;
    *(uint8_t*)0x7fff001fef36 = t580;
    *(uint8_t*)0x7fff001fef35 = t581;
    *(uint8_t*)0x7fff001fef34 = t582;
    *(uint8_t*)0x7fff001fef33 = t583;
    *(uint8_t*)0x7fff001fef32 = t584;
    *(uint8_t*)0x7fff001fef31 = t585;
    *(uint64_t*)0x7fff001fef30 = v7703;

    // 0x141e31d28: mov qword ptr [r12 + 0x150], r13
    *(uint8_t*)0x7fff001fef97 = t586;
    *(uint8_t*)0x7fff001fef96 = t587;
    *(uint8_t*)0x7fff001fef95 = t588;
    *(uint8_t*)0x7fff001fef94 = t589;
    *(uint8_t*)0x7fff001fef93 = t590;
    *(uint8_t*)0x7fff001fef92 = t591;
    *(uint8_t*)0x7fff001fef91 = t592;
    *(uint64_t*)0x7fff001fef90 = v7727;

    // 0x141e31d30: sbb r8d, 0
    *(bytes<0>*)<sym> = t593;

    // 0x141e31d34: neg r8d
    *(bytes<0>*)<sym> = t594;

    // 0x141e31d37: shr r8d, 0x15
    *(bytes<0>*)<sym> = t595;

    // 0x141e31d3b: and r8d, 1
    *(bytes<0>*)<sym> = t596;

    // 0x141e31d46: mov eax, esi
    *(bytes<0>*)<sym> = t597;

    // 0x141e31d58: movzx eax, sil
    *(bytes<0>*)<sym> = t598;
    *(bytes<0>*)<sym> = t599;

    // 0x141e31d88: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t600;
    *(uint8_t*)0x7fff001fef9e = t601;
    *(uint8_t*)0x7fff001fef9d = t602;
    *(uint8_t*)0x7fff001fef9c = t603;
    *(uint8_t*)0x7fff001fef9b = t604;
    *(uint8_t*)0x7fff001fef9a = t605;
    *(uint8_t*)0x7fff001fef99 = t606;
    *(uint64_t*)0x7fff001fef98 = v8326;

    // 0x141e31e02: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t607;
    *(uint8_t*)0x7fff001fefb6 = t608;
    *(uint8_t*)0x7fff001fefb5 = t609;
    *(uint8_t*)0x7fff001fefb4 = t610;
    *(uint8_t*)0x7fff001fefb3 = t611;
    *(uint8_t*)0x7fff001fefb2 = t612;
    *(uint8_t*)0x7fff001fefb1 = t613;
    *(uint64_t*)0x7fff001fefb0 = v8483;

    // 0x141e31e73: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x2c;
    *(uint8_t*)0x7fff001fefde = 0x95;
    *(uint8_t*)0x7fff001fefdd = 0x6;
    *(uint8_t*)0x7fff001fefdc = 0x49;
    *(uint8_t*)0x7fff001fefdb = 0x53;
    *(uint8_t*)0x7fff001fefda = 0xfd;
    *(uint8_t*)0x7fff001fefd9 = 0x72;
    *(uint64_t*)0x7fff001fefd8 = v8594;

    // 0x140418c9a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x8c;
    *(uint64_t*)0x7fff001fee38 = 0x140418c9f;

    // 0x140418ca7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x8c;
    *(uint64_t*)0x7fff001feff8 = 0x140418cab;

    // 0x152abe79db8e8ba: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t614;
    *(uint8_t*)0x152abe79db8e8ba = t614;

    // 0x152abe79db8e8bc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t615;
    *(uint8_t*)0x152abe79db8e8ba = t615;

    // 0x152abe79db8e8be: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t616;
    *(uint8_t*)0x152abe79db8e8ba = t616;

    // 0x152abe79db8e8c0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t617;
    *(uint8_t*)0x152abe79db8e8ba = t617;

    // 0x152abe79db8e8c2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t618;
    *(uint8_t*)0x152abe79db8e8ba = t618;

    // 0x152abe79db8e8c4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t619;
    *(uint8_t*)0x152abe79db8e8ba = t619;

    // 0x152abe79db8e8c6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t620;
    *(uint8_t*)0x152abe79db8e8ba = t620;

    // 0x152abe79db8e8c8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t621;
    *(uint8_t*)0x152abe79db8e8ba = t621;

    // 0x152abe79db8e8ca: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t622;
    *(uint8_t*)0x152abe79db8e8ba = t622;

    // 0x152abe79db8e8cc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t623;
    *(uint8_t*)0x152abe79db8e8ba = t623;

    // 0x152abe79db8e8ce: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t624;
    *(uint8_t*)0x152abe79db8e8ba = t624;

    // 0x152abe79db8e8d0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t625;
    *(uint8_t*)0x152abe79db8e8ba = t625;

    // 0x152abe79db8e8d2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t626;
    *(uint8_t*)0x152abe79db8e8ba = t626;

    // 0x152abe79db8e8d4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t627;
    *(uint8_t*)0x152abe79db8e8ba = t627;

    // 0x152abe79db8e8d6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t628;
    *(uint8_t*)0x152abe79db8e8ba = t628;

    // 0x152abe79db8e8d8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t629;
    *(uint8_t*)0x152abe79db8e8ba = t629;

    // 0x152abe79db8e8da: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t630;
    *(uint8_t*)0x152abe79db8e8ba = t630;

    // 0x152abe79db8e8dc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t631;
    *(uint8_t*)0x152abe79db8e8ba = t631;

    // 0x152abe79db8e8de: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t632;
    *(uint8_t*)0x152abe79db8e8ba = t632;

    // 0x152abe79db8e8e0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t633;
    *(uint8_t*)0x152abe79db8e8ba = t633;

    // 0x152abe79db8e8e2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t634;
    *(uint8_t*)0x152abe79db8e8ba = t634;

    // 0x152abe79db8e8e4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t635;
    *(uint8_t*)0x152abe79db8e8ba = t635;

    // 0x152abe79db8e8e6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t636;
    *(uint8_t*)0x152abe79db8e8ba = t636;

    // 0x152abe79db8e8e8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t637;
    *(uint8_t*)0x152abe79db8e8ba = t637;

    // 0x152abe79db8e8ea: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t638;
    *(uint8_t*)0x152abe79db8e8ba = t638;

    // 0x152abe79db8e8ec: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t639;
    *(uint8_t*)0x152abe79db8e8ba = t639;

    // 0x152abe79db8e8ee: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t640;
    *(uint8_t*)0x152abe79db8e8ba = t640;

    // 0x152abe79db8e8f0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t641;
    *(uint8_t*)0x152abe79db8e8ba = t641;

    // 0x152abe79db8e8f2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t642;
    *(uint8_t*)0x152abe79db8e8ba = t642;

    // 0x152abe79db8e8f4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t643;
    *(uint8_t*)0x152abe79db8e8ba = t643;

    // 0x152abe79db8e8f6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t644;
    *(uint8_t*)0x152abe79db8e8ba = t644;

    // 0x152abe79db8e8f8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t645;
    *(uint8_t*)0x152abe79db8e8ba = t645;

    // 0x152abe79db8e8fa: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t646;
    *(uint8_t*)0x152abe79db8e8ba = t646;

    // 0x152abe79db8e8fc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t647;
    *(uint8_t*)0x152abe79db8e8ba = t647;

    // 0x152abe79db8e8fe: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t648;
    *(uint8_t*)0x152abe79db8e8ba = t648;

    // 0x152abe79db8e900: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t649;
    *(uint8_t*)0x152abe79db8e8ba = t649;

    // 0x152abe79db8e902: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t650;
    *(uint8_t*)0x152abe79db8e8ba = t650;

    // 0x152abe79db8e904: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t651;
    *(uint8_t*)0x152abe79db8e8ba = t651;

    // 0x152abe79db8e906: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t652;
    *(uint8_t*)0x152abe79db8e8ba = t652;

    // 0x152abe79db8e908: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t653;
    *(uint8_t*)0x152abe79db8e8ba = t653;

    // 0x152abe79db8e90a: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t654;
    *(uint8_t*)0x152abe79db8e8ba = t654;

    // 0x152abe79db8e90c: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t655;
    *(uint8_t*)0x152abe79db8e8ba = t655;

    // 0x152abe79db8e90e: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t656;
    *(uint8_t*)0x152abe79db8e8ba = t656;
```
