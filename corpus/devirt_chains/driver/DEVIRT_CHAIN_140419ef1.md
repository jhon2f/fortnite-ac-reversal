# Devirtualized pseudocode — chain driver_140419ef1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140419ef1` |
| seed | `0x1086bb3685738ecc` |
| insns_emulated | `4000` |
| expected_insns | `1608` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7017c0ab0ad76b4e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1500 |
| raw mem_writes | 6184 |
| stmts after lifting | 7684 |
| constant-only writes before fold | 6335 |
| constant-only writes after fold  | 6335 |
| byte-stores coalesced | 154 |
| stmts killed by DCE | 5606 |
| CSE duplicate RHS avoided | 49 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x7017c0ab0ad7591a
   rcx = 0x0
   rdx = 0x140312688
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x7017c0ab0ad76b50
```

## CSE common sub-expressions

```
    t1 = (v3552 - v3205)
    t2 = (v3587 - v3589)
    t3 = zext<?>(v3683)
    t4 = (v3688 ^ v3686)
    t5 = (v3690 * v3686)
    t6 = (v3701 >> 0x3c)
    t7 = (v3710 >> 0x20)
    t8 = (v3712 >> (zext<64>(extract<7:0>(v3703)) & 0x3f))
    t9 = (v3719 ^ v3697)
   t10 = (v3735 ^ v3733)
   t11 = (v3737 * v3733)
   t12 = (v3748 >> 0x3c)
   t13 = (v3757 >> 0x20)
   t14 = (v3759 >> (zext<64>(extract<7:0>(v3750)) & 0x3f))
   t15 = (v3726 * v3686)
   t16 = (v3766 ^ v3744)
   t17 = (v3777 * v3733)
   t18 = (v3773 ^ v3784)
   t19 = (v3799 ^ v3797)
   t20 = (v3812 * v3797)
   t21 = (v3823 >> 0x3c)
   t22 = (v3832 >> 0x20)
   t23 = (v3834 >> (zext<64>(extract<7:0>(v3825)) & 0x3f))
   t24 = (v3848 ^ v3788)
   t25 = (v3841 ^ v3819)
   t26 = (v3857 * v3797)
   t27 = (v3864 ^ v3795)
   t28 = (v3886 ^ v3868)
   t29 = (v3888 | v3850)
   t30 = concat(0x0, ((v3916 == 1) ? 0x1 : 0x0))
   t31 = (v3684 ^ v3920)
   t32 = (v3922 * v3920)
   t33 = (v3933 >> 0x3c)
   t34 = (v3953 >> 0x20)
   t35 = (v3955 >> (zext<64>(extract<7:0>(v3935)) & 0x3f))
   t36 = (v3962 ^ v3929)
   t37 = (v3969 * v3920)
   t38 = (v3976 ^ v3795)
   t39 = concat(0x0, ((v3995 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4001)
   t41 = (v3660 * v4002)
   t42 = (v4019 + v4027)
   t43 = (v4170 - v4172)
   t44 = (v4186 - v4172)
   t45 = (v4342 * v4002)
   t46 = (v4369 + v4377)
   t47 = (v4512 & v4510)
   t48 = (v4514 + v4514)
   t49 = (v4510 + v4290)
   t50 = (v4529 - v4521)
   t51 = (v4577 & v4564)
   t52 = (v4537 & v4564)
   t53 = (v4593 >> 0x25)
   t54 = (v4290 >> 0x24)
   t55 = zext<?>(v4609)
   t56 = (v4539 & v4564)
   t57 = concat(0x0, (((~(v4633) & ~(v4637)) == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v4641)
   t59 = zext<?>(v4657)
   t60 = zext<?>(v4666)
   t61 = zext<?>(v4675)
   t62 = (v4676 << 0x25)
   t63 = (v4617 - v4691)
   t64 = (v4693 + v4684)
   t65 = (v4715 - v4691)
   t66 = (v4738 + v4730)
   t67 = (v4804 * v4839)
   t68 = (v4831 + v4841)
   t69 = (v4949 * v4839)
   t70 = (v4976 + v4984)
   t71 = (v5150 & v5146)
   t72 = (v5188 >> 0x15)
   t73 = (v5190 & v5146)
   t74 = zext<?>(v5262)
   t75 = zext<?>(v5275)
   t76 = (v5461 >> 0x2a)
   t77 = zext<?>(v5470)
   t78 = zext<?>(v5508)
   t79 = zext<?>(v5533)
   t80 = (v5930 & v5932)
   t81 = (0x8 + v5928)
   t82 = (v5941 & v5932)
   t83 = (v5950 >> 0x25)
   t84 = zext<?>(v5967)
   t85 = (v5968 << 0x25)
   t86 = (v5976 | v5943)
   t87 = (v6051 - v5921)
   t88 = zext<?>(v6181)
   t89 = zext<?>(v6184)
   t90 = zext<?>(v6192)
   t91 = zext<?>(v6195)
   t92 = (v6203 >> 0x19)
   t93 = zext<?>(v6214)
   t94 = zext<?>(v6217)
   t95 = zext<?>(v6233)
   t96 = (v6234 << 0x19)
   t97 = (v6196 | v6244)
   t98 = zext<?>(v6258)
   t99 = (v6266 >> 0x32)
  t100 = concat(extract<63:16>(v6268), (extract<15:0>(v6268) + zext<?>(v6277)))
  t101 = zext<?>(v6292)
  t102 = (v6293 << 0x32)
  t103 = (v6251 & v6302)
  t104 = (v6304 - v6311)
  t105 = (v6321 + v6295)
  t106 = (v6742 ^ v6738)
  t107 = (v6744 * v6738)
  t108 = (v6755 >> 0x3c)
  t109 = (v6764 >> 0x20)
  t110 = (v6766 >> (zext<64>(extract<7:0>(v6757)) & 0x3f))
  t111 = (v6773 ^ v6751)
  t112 = (v6798 * v6738)
  t113 = (v6811 ^ v6809)
  t114 = (v6813 * v6809)
  t115 = (v6824 >> 0x3c)
  t116 = (v6833 >> 0x20)
  t117 = (v6835 >> (zext<64>(extract<7:0>(v6826)) & 0x3f))
  t118 = (v6842 ^ v6820)
  t119 = (v6849 * v6809)
  t120 = (v6856 ^ v6805)
  t121 = (v6871 ^ v6864)
  t122 = concat(0x0, ((v6885 == 1) ? 0x1 : 0x0))
  t123 = (v6904 ^ v6900)
  t124 = (v6906 * v6900)
  t125 = (v6917 >> 0x3c)
  t126 = (v6926 >> 0x20)
  t127 = (v6928 >> (zext<64>(extract<7:0>(v6919)) & 0x3f))
  t128 = (v6935 ^ v6913)
  t129 = (v6942 * v6900)
  t130 = (v6949 ^ v6805)
  t131 = (v6960 ^ v6953)
  t132 = (v6984 ^ v6982)
  t133 = (v6988 * v6982)
  t134 = (v6999 >> 0x3c)
  t135 = (v7008 >> 0x20)
  t136 = (v7010 >> (zext<64>(extract<7:0>(v7001)) & 0x3f))
  t137 = (v7017 ^ v6995)
  t138 = (v7024 * v6982)
  t139 = (v7031 ^ v6805)
  t140 = (v7042 ^ v7035)
  t141 = (v6880 | v6969)
  t142 = (v7062 | v7044)
  t143 = concat(0x0, ((v7081 == 0) ? 0x1 : 0x0))
  t144 = (v7129 ^ v7127)
  t145 = (v7131 * v7127)
  t146 = (v7142 >> 0x3c)
  t147 = (v7151 >> 0x20)
  t148 = (v7153 >> (zext<64>(extract<7:0>(v7144)) & 0x3f))
  t149 = (v7160 ^ v7138)
  t150 = (v7167 * v7127)
  t151 = (v7174 ^ v3795)
  t152 = (v7228 + v7220)
  t153 = (v7254 ^ v7250)
  t154 = (v7256 * v7250)
  t155 = (v7267 >> 0x3c)
  t156 = (v7276 >> 0x20)
  t157 = (v7278 >> (zext<64>(extract<7:0>(v7269)) & 0x3f))
  t158 = (v7294 ^ v7292)
  t159 = (v7296 * v7292)
  t160 = (v7307 >> 0x3c)
  t161 = (v7316 >> 0x20)
  t162 = (v7318 >> (zext<64>(extract<7:0>(v7309)) & 0x3f))
  t163 = (v7285 ^ v7263)
  t164 = (v7332 * v7250)
  t165 = (v7325 ^ v7303)
  t166 = (v7343 * v7292)
  t167 = (v7339 ^ v7350)
  t168 = (v7361 ^ v7354)
  t169 = (v7372 ^ v7370)
  t170 = (v7374 * v7370)
  t171 = (v7385 >> 0x3c)
  t172 = (v7394 >> 0x20)
  t173 = (v7396 >> (zext<64>(extract<7:0>(v7387)) & 0x3f))
  t174 = (v7403 ^ v7381)
  t175 = (v7410 * v7370)
  t176 = (v7417 ^ v7350)
  t177 = (v7428 ^ v7421)
  t178 = (v7439 ^ v7437)
  t179 = (v7443 * v7437)
  t180 = (v7454 >> 0x3c)
  t181 = (v7463 >> 0x20)
  t182 = (v7465 >> (zext<64>(extract<7:0>(v7456)) & 0x3f))
  t183 = (v7430 | v7363)
  t184 = (v7472 ^ v7450)
  t185 = (v7486 * v7437)
  t186 = (v7493 ^ v7350)
  t187 = (v7504 ^ v7497)
  t188 = (v7506 | v7479)
  t189 = concat(0x0, ((v7556 == 1) ? 0x1 : 0x0))
  t190 = (v7584 ^ v7582)
  t191 = (v7586 * v7582)
  t192 = (v7597 >> 0x3c)
  t193 = (v7606 >> 0x20)
  t194 = (v7608 >> (zext<64>(extract<7:0>(v7599)) & 0x3f))
  t195 = (v7615 ^ v7593)
  t196 = (v7622 * v7582)
  t197 = (v7629 ^ v7350)
  t198 = (v7669 + v7661)
  t199 = (v7681 ^ v7679)
  t200 = (v7683 * v7679)
  t201 = (v7694 >> 0x3c)
  t202 = (v7703 >> 0x20)
  t203 = (v7705 >> (zext<64>(extract<7:0>(v7696)) & 0x3f))
  t204 = (v7712 ^ v7690)
  t205 = (v7728 ^ v7726)
  t206 = (v7730 * v7726)
  t207 = (v7741 >> 0x3c)
  t208 = (v7750 >> 0x20)
  t209 = (v7752 >> (zext<64>(extract<7:0>(v7743)) & 0x3f))
  t210 = (v7719 * v7679)
  t211 = (v7759 ^ v7737)
  t212 = (v7770 * v7726)
  t213 = (v7766 ^ v7777)
  t214 = concat(extract<63:8>(v7737), ((v7857 == 1) ? 0x1 : 0x0))
  t215 = (v7867 ^ v7865)
  t216 = (v7869 * v7865)
  t217 = (v7880 >> 0x3c)
  t218 = (v7889 >> 0x20)
  t219 = (v7891 >> (zext<64>(extract<7:0>(v7882)) & 0x3f))
  t220 = (v7898 ^ v7876)
  t221 = (v7918 * v7865)
  t222 = (v7925 ^ v7777)
  t223 = concat(extract<63:8>(v7909), ((v7944 == 1) ? 0x1 : 0x0))
  t224 = (v7954 ^ v7952)
  t225 = (v7956 * v7952)
  t226 = (v7967 >> 0x3c)
  t227 = (v7976 >> 0x20)
  t228 = (v7978 >> (zext<64>(extract<7:0>(v7969)) & 0x3f))
  t229 = (v7985 ^ v7963)
  t230 = (v8009 * v7952)
  t231 = (v8016 ^ v7777)
  t232 = zext<?>(v8027)
  t233 = concat(extract<63:8>(v8028), (((v7944 == 1) ? 0x1 : 0x0) & ((v7857 == 1) ? 0x1 : 0x0)))
  t234 = concat(extract<63:8>(v7737), ((v8045 == 1) ? 0x1 : 0x0))
  t235 = concat(extract<63:8>(v8028), ((((v7944 == 1) ? 0x1 : 0x0) & ((v7857 == 1) ? 0x1 : 0x0)) & ((v8045 == 1) ? 0x1 : 0x0)))
  t236 = concat(extract<63:8>(v7737), 0x1)
  t237 = concat(extract<63:8>(v7963), 0x1)
  t238 = zext<?>(v8314)
  t239 = concat(extract<63:8>(v8315), 0x1)
  t240 = concat(extract<63:8>(v8315), (0x1 | ((((v7944 == 1) ? 0x1 : 0x0) & ((v7857 == 1) ? 0x1 : 0x0)) & ((v8045 == 1) ? 0x1 : 0x0))))
  t241 = zext<?>(v8493)
  t242 = (v8542 & v8538)
  t243 = (v8544 + v8544)
  t244 = (v8540 + v8538)
  t245 = (v8559 - v8551)
  t246 = (v8561 & v8571)
  t247 = (v8563 & v8571)
  t248 = (v8589 - v8587)
  t249 = (v8625 >> 0x29)
  t250 = (v8634 >> 0x28)
  t251 = zext<?>(v8643)
  t252 = concat(0x0, (((~(v8660) & ~(v8664)) == 1) ? 0x1 : 0x0))
  t253 = zext<?>(v8668)
  t254 = zext<?>(v8684)
  t255 = zext<?>(v8693)
  t256 = zext<?>(v8702)
  t257 = (v8703 << 0x29)
  t258 = (v8580 - v8720)
  t259 = (v8728 + v8711)
  t260 = (v8752 * v8540)
  t261 = (v8758 - v8736)
  t262 = (v8754 - v8736)
  t263 = (v9151 * v9153)
  t264 = (v9159 * v9153)
  t265 = (v9161 + v2844)
  t266 = (v9180 | v6962)
  t267 = concat(0x0, ((v9187 == 1) ? 0x1 : 0x0))
  t268 = zext<?>(v9193)
  t269 = (v9201 | v9194)
  t270 = (v9165 * v9222)
  t271 = (v9229 + v9155)
  t272 = (v9261 - v9254)
  t273 = (v9271 + v9263)
  t274 = (v9273 * v9222)
  t275 = (v9283 + v9291)
  t276 = (v9860 * v9862)
  t277 = (v9864 - v9868)
  t278 = (v10034 - v10027)
  t279 = (v10044 + v10036)
  t280 = (v10046 * v9222)
  t281 = (v10060 + v10054)
  t282 = (v10106 & 0xffffffffffffff00)
  t283 = (v10115 | v10108)
  t284 = (v10124 * v10117)
  t285 = (v10132 ^ v10130)
  t286 = (v10134 * v10130)
  t287 = (v10145 >> 0x3c)
  t288 = (v10154 >> 0x20)
  t289 = (v10156 >> (zext<64>(extract<7:0>(v10147)) & 0x3f))
  t290 = zext<?>(v10170)
  t291 = (v9862 ^ v10178)
  t292 = (v10180 * v10178)
  t293 = (v10191 >> 0x3c)
  t294 = (v10200 >> 0x20)
  t295 = (v10202 >> (zext<64>(extract<7:0>(v10193)) & 0x3f))
  t296 = zext<?>(v10216)
  t297 = zext<?>(v10221)
  t298 = zext<?>(v10229)
  t299 = zext<?>(v10234)
  t300 = concat(extract<63:8>(v10235), (extract<7:0>(v10234) ^ 0x37))
  t301 = concat(extract<63:8>(v10235), ((extract<7:0>(v10234) ^ 0x37) + 0x63))
  t302 = zext<?>(v10258)
  t303 = (v10259 | v10108)
  t304 = (v10268 * v10261)
  t305 = (v10126 - v10104)
  t306 = (v10270 - v10286)
  t307 = (v10316 * v10104)
  t308 = -(v10104)
  t309 = (v10359 + v10345)
  t310 = (v10421 + v10413)
  t311 = concat(extract<63:8>(v10435), ((v7857 == 1) ? 0x1 : 0x0))
  t312 = concat(extract<63:8>(v10435), (((v7857 == 1) ? 0x1 : 0x0) & ((v8045 == 1) ? 0x1 : 0x0)))
  t313 = concat(extract<63:8>(v10435), ((((v7857 == 1) ? 0x1 : 0x0) & ((v8045 == 1) ? 0x1 : 0x0)) & ((v7944 == 1) ? 0x1 : 0x0)))
  t314 = concat(extract<63:8>(v10413), 0x1)
  t315 = concat(extract<63:8>(v10413), (0x1 | ((((v7857 == 1) ? 0x1 : 0x0) & ((v8045 == 1) ? 0x1 : 0x0)) & ((v7944 == 1) ? 0x1 : 0x0))))
  t316 = zext<?>(v10494)
  t317 = (v10610 + v10618)
  t318 = (v10628 + v10610)
  t319 = (v10674 * v10618)
  t320 = (v10676 + v10610)
  t321 = (v10769 + v7178)
  t322 = (v10904 + v7633)
  t323 = extract<63:56>(v2048)
  t324 = extract<55:48>(v2048)
  t325 = extract<47:40>(v2048)
  t326 = extract<39:32>(v2048)
  t327 = extract<31:24>(v2048)
  t328 = extract<23:16>(v2048)
  t329 = extract<15:8>(v2048)
  t330 = extract<63:56>(v2050)
  t331 = extract<55:48>(v2050)
  t332 = extract<47:40>(v2050)
  t333 = extract<39:32>(v2050)
  t334 = extract<31:24>(v2050)
  t335 = extract<23:16>(v2050)
  t336 = extract<15:8>(v2050)
  t337 = extract<63:56>(v2054)
  t338 = extract<55:48>(v2054)
  t339 = extract<47:40>(v2054)
  t340 = extract<39:32>(v2054)
  t341 = extract<31:24>(v2054)
  t342 = extract<23:16>(v2054)
  t343 = extract<15:8>(v2054)
  t344 = extract<63:56>(v2058)
  t345 = extract<55:48>(v2058)
  t346 = extract<47:40>(v2058)
  t347 = extract<39:32>(v2058)
  t348 = extract<31:24>(v2058)
  t349 = extract<23:16>(v2058)
  t350 = extract<15:8>(v2058)
  t351 = extract<63:56>(v2056)
  t352 = extract<55:48>(v2056)
  t353 = extract<47:40>(v2056)
  t354 = extract<39:32>(v2056)
  t355 = extract<31:24>(v2056)
  t356 = extract<23:16>(v2056)
  t357 = extract<15:8>(v2056)
  t358 = extract<63:56>(v2051)
  t359 = extract<55:48>(v2051)
  t360 = extract<47:40>(v2051)
  t361 = extract<39:32>(v2051)
  t362 = extract<31:24>(v2051)
  t363 = extract<23:16>(v2051)
  t364 = extract<15:8>(v2051)
  t365 = extract<63:56>(v2053)
  t366 = extract<55:48>(v2053)
  t367 = extract<47:40>(v2053)
  t368 = extract<39:32>(v2053)
  t369 = extract<31:24>(v2053)
  t370 = extract<23:16>(v2053)
  t371 = extract<15:8>(v2053)
  t372 = extract<63:56>(v2055)
  t373 = extract<55:48>(v2055)
  t374 = extract<47:40>(v2055)
  t375 = extract<39:32>(v2055)
  t376 = extract<31:24>(v2055)
  t377 = extract<23:16>(v2055)
  t378 = extract<15:8>(v2055)
  t379 = extract<63:56>(v2057)
  t380 = extract<55:48>(v2057)
  t381 = extract<47:40>(v2057)
  t382 = extract<39:32>(v2057)
  t383 = extract<31:24>(v2057)
  t384 = extract<23:16>(v2057)
  t385 = extract<15:8>(v2057)
  t386 = extract<63:56>(v2403)
  t387 = extract<55:48>(v2403)
  t388 = extract<47:40>(v2403)
  t389 = extract<39:32>(v2403)
  t390 = extract<31:24>(v2403)
  t391 = extract<23:16>(v2403)
  t392 = extract<15:8>(v2403)
  t393 = extract<63:56>(v2059)
  t394 = extract<55:48>(v2059)
  t395 = extract<47:40>(v2059)
  t396 = extract<39:32>(v2059)
  t397 = extract<31:24>(v2059)
  t398 = extract<23:16>(v2059)
  t399 = extract<15:8>(v2059)
  t400 = extract<63:56>(v2049)
  t401 = extract<55:48>(v2049)
  t402 = extract<47:40>(v2049)
  t403 = extract<39:32>(v2049)
  t404 = extract<31:24>(v2049)
  t405 = extract<23:16>(v2049)
  t406 = extract<15:8>(v2049)
  t407 = extract<63:56>(v2805)
  t408 = extract<55:48>(v2805)
  t409 = extract<47:40>(v2805)
  t410 = extract<39:32>(v2805)
  t411 = extract<31:24>(v2805)
  t412 = extract<23:16>(v2805)
  t413 = extract<15:8>(v2805)
  t414 = extract<63:56>(v2818)
  t415 = extract<55:48>(v2818)
  t416 = extract<47:40>(v2818)
  t417 = extract<39:32>(v2818)
  t418 = extract<31:24>(v2818)
  t419 = extract<23:16>(v2818)
  t420 = extract<15:8>(v2818)
  t421 = extract<63:56>(v2844)
  t422 = extract<55:48>(v2844)
  t423 = extract<47:40>(v2844)
  t424 = extract<39:32>(v2844)
  t425 = extract<31:24>(v2844)
  t426 = extract<23:16>(v2844)
  t427 = extract<15:8>(v2844)
  t428 = extract<63:56>(v2928)
  t429 = extract<55:48>(v2928)
  t430 = extract<47:40>(v2928)
  t431 = extract<39:32>(v2928)
  t432 = extract<31:24>(v2928)
  t433 = extract<23:16>(v2928)
  t434 = extract<15:8>(v2928)
  t435 = extract<63:56>(v2973)
  t436 = extract<55:48>(v2973)
  t437 = extract<47:40>(v2973)
  t438 = extract<39:32>(v2973)
  t439 = extract<31:24>(v2973)
  t440 = extract<23:16>(v2973)
  t441 = extract<15:8>(v2973)
  t442 = extract<63:56>(v2986)
  t443 = extract<55:48>(v2986)
  t444 = extract<47:40>(v2986)
  t445 = extract<39:32>(v2986)
  t446 = extract<31:24>(v2986)
  t447 = extract<23:16>(v2986)
  t448 = extract<15:8>(v2986)
  t449 = extract<63:56>(v2999)
  t450 = extract<55:48>(v2999)
  t451 = extract<47:40>(v2999)
  t452 = extract<39:32>(v2999)
  t453 = extract<31:24>(v2999)
  t454 = extract<23:16>(v2999)
  t455 = extract<15:8>(v2999)
  t456 = extract<63:56>(v3012)
  t457 = extract<55:48>(v3012)
  t458 = extract<47:40>(v3012)
  t459 = extract<39:32>(v3012)
  t460 = extract<31:24>(v3012)
  t461 = extract<23:16>(v3012)
  t462 = extract<15:8>(v3012)
  t463 = extract<63:56>(v3053)
  t464 = extract<55:48>(v3053)
  t465 = extract<47:40>(v3053)
  t466 = extract<39:32>(v3053)
  t467 = extract<31:24>(v3053)
  t468 = extract<23:16>(v3053)
  t469 = extract<15:8>(v3053)
  t470 = extract<63:56>(v3328)
  t471 = extract<55:48>(v3328)
  t472 = extract<47:40>(v3328)
  t473 = extract<39:32>(v3328)
  t474 = extract<31:24>(v3328)
  t475 = extract<23:16>(v3328)
  t476 = extract<15:8>(v3328)
  t477 = extract<63:56>(v3025)
  t478 = extract<55:48>(v3025)
  t479 = extract<47:40>(v3025)
  t480 = extract<39:32>(v3025)
  t481 = extract<31:24>(v3025)
  t482 = extract<23:16>(v3025)
  t483 = extract<15:8>(v3025)
  t484 = extract<31:0>(v3025)
  t485 = extract<63:56>(v3684)
  t486 = extract<55:48>(v3684)
  t487 = extract<47:40>(v3684)
  t488 = extract<39:32>(v3684)
  t489 = extract<63:56>(v3795)
  t490 = extract<55:48>(v3795)
  t491 = extract<47:40>(v3795)
  t492 = extract<39:32>(v3795)
  t493 = extract<31:24>(v3795)
  t494 = extract<23:16>(v3795)
  t495 = extract<15:8>(v3795)
  t496 = (v3980 - v3987)
  t497 = (extract<31:0>(v3999) & extract<31:0>(v3918))
  t498 = extract<63:56>(v4002)
  t499 = extract<55:48>(v4002)
  t500 = extract<47:40>(v4002)
  t501 = extract<39:32>(v4002)
  t502 = extract<31:24>(v4001)
  t503 = extract<23:16>(v4001)
  t504 = extract<15:8>(v4001)
  t505 = extract<63:56>(v4216)
  t506 = extract<55:48>(v4216)
  t507 = extract<47:40>(v4216)
  t508 = extract<39:32>(v4216)
  t509 = extract<31:24>(v4216)
  t510 = extract<23:16>(v4216)
  t511 = extract<15:8>(v4216)
  t512 = extract<63:56>(v4290)
  t513 = extract<55:48>(v4290)
  t514 = extract<47:40>(v4290)
  t515 = extract<39:32>(v4290)
  t516 = extract<31:24>(v4290)
  t517 = extract<23:16>(v4290)
  t518 = extract<15:8>(v4290)
  t519 = (extract<31:0>(v4602) & 0x7aa9a3a)
  t520 = (v4617 - v4586)
  t521 = (extract<31:0>(v4639) | v4609)
  t522 = (v4586 - v4579)
  t523 = (extract<31:0>(v4595) + zext<?>(v4651))
  t524 = (v4657 - v4641)
  t525 = (v4666 + 0x3d54d1d)
  t526 = extract<63:56>(v4762)
  t527 = extract<55:48>(v4762)
  t528 = extract<47:40>(v4762)
  t529 = extract<39:32>(v4762)
  t530 = extract<31:24>(v4762)
  t531 = extract<23:16>(v4762)
  t532 = extract<15:8>(v4762)
  t533 = -(extract<31:0>(v5260))
  t534 = extract<31:0>(v5260)
  t535 = extract<31:24>(v5260)
  t536 = extract<23:16>(v5260)
  t537 = extract<15:8>(v5260)
  t538 = extract<7:0>(v5260)
  t539 = (0x1fffff & extract<31:0>(v5463))
  t540 = extract<31:0>(v5197)
  t541 = (extract<31:0>(v5463) >> 0x15)
  t542 = (v5943 - v5934)
  t543 = (extract<31:0>(v5952) + zext<?>(v5961))
  t544 = extract<63:56>(v5983)
  t545 = extract<55:48>(v5983)
  t546 = extract<47:40>(v5983)
  t547 = extract<39:32>(v5983)
  t548 = extract<31:24>(v5983)
  t549 = extract<23:16>(v5983)
  t550 = extract<15:8>(v5983)
  t551 = extract<31:0>(v6179)
  t552 = (v6181 & 0x1ffffff)
  t553 = extract<31:0>((0x138 + v6179))
  t554 = (v6192 & 0x1ffffff)
  t555 = extract<31:0>(v6207)
  t556 = (v6214 & 0x1ffffff)
  t557 = (v6195 - v6184)
  t558 = (extract<31:0>(v6207) + zext<?>(v6227))
  t559 = (v6233 & 0x1ffffff)
  t560 = (v6258 - v6217)
  t561 = (extract<15:0>(v6268) + zext<?>(v6277))
  t562 = zext<?>(v6291)
  t563 = extract<63:56>(v6686)
  t564 = extract<55:48>(v6686)
  t565 = extract<47:40>(v6686)
  t566 = extract<39:32>(v6686)
  t567 = extract<31:24>(v6686)
  t568 = extract<23:16>(v6686)
  t569 = extract<15:8>(v6686)
  t570 = extract<63:56>(v6962)
  t571 = extract<55:48>(v6962)
  t572 = extract<47:40>(v6962)
  t573 = extract<39:32>(v6962)
  t574 = extract<31:24>(v6962)
  t575 = extract<23:16>(v6962)
  t576 = extract<15:8>(v6962)
  t577 = extract<63:56>(v7044)
  t578 = extract<55:48>(v7044)
  t579 = extract<47:40>(v7044)
  t580 = extract<39:32>(v7044)
  t581 = extract<31:24>(v7044)
  t582 = extract<23:16>(v7044)
  t583 = extract<15:8>(v7044)
  t584 = extract<63:56>(v7178)
  t585 = extract<55:48>(v7178)
  t586 = extract<47:40>(v7178)
  t587 = extract<39:32>(v7178)
  t588 = extract<31:24>(v7178)
  t589 = extract<23:16>(v7178)
  t590 = extract<15:8>(v7178)
  t591 = extract<63:56>(v7633)
  t592 = extract<55:48>(v7633)
  t593 = extract<47:40>(v7633)
  t594 = extract<39:32>(v7633)
  t595 = extract<31:24>(v7633)
  t596 = extract<23:16>(v7633)
  t597 = extract<15:8>(v7633)
  t598 = (v7842 - v7849)
  t599 = (v7929 - v7936)
  t600 = extract<31:0>(v7946)
  t601 = (v8020 - v8037)
  t602 = ((v8045 == 1) ? 0x1 : 0x0)
  t603 = extract<31:0>(v8257)
  t604 = (0x1 | ((((v7944 == 1) ? 0x1 : 0x0) & ((v7857 == 1) ? 0x1 : 0x0)) & ((v8045 == 1) ? 0x1 : 0x0)))
  t605 = zext<?>(v8492)
  t606 = (extract<31:0>(v8636) & 0x9dfa0)
  t607 = (v8580 - v8573)
  t608 = (extract<31:0>(v8666) | v8643)
  t609 = (v8573 - v8538)
  t610 = (extract<31:0>(v8627) + zext<?>(v8678))
  t611 = (v8684 - v8668)
  t612 = (v8693 + 0x4efd0)
  t613 = (extract<31:0>(v9191) & extract<31:0>(v9189))
  t614 = extract<63:56>(v9222)
  t615 = extract<55:48>(v9222)
  t616 = extract<47:40>(v9222)
  t617 = extract<39:32>(v9222)
  t618 = extract<31:24>(v9222)
  t619 = extract<23:16>(v9222)
  t620 = extract<15:8>(v9222)
  t621 = extract<63:56>(v8848)
  t622 = extract<55:48>(v8848)
  t623 = extract<47:40>(v8848)
  t624 = extract<39:32>(v8848)
  t625 = extract<31:24>(v8848)
  t626 = extract<23:16>(v8848)
  t627 = extract<15:8>(v8848)
  t628 = extract<63:56>(v9244)
  t629 = extract<55:48>(v9244)
  t630 = extract<47:40>(v9244)
  t631 = extract<39:32>(v9244)
  t632 = extract<31:24>(v9244)
  t633 = extract<23:16>(v9244)
  t634 = extract<15:8>(v9244)
  t635 = extract<63:56>(v9295)
  t636 = extract<55:48>(v9295)
  t637 = extract<47:40>(v9295)
  t638 = extract<39:32>(v9295)
  t639 = extract<31:24>(v9295)
  t640 = extract<23:16>(v9295)
  t641 = extract<15:8>(v9295)
  t642 = extract<63:56>(v10068)
  t643 = extract<55:48>(v10068)
  t644 = extract<47:40>(v10068)
  t645 = extract<39:32>(v10068)
  t646 = extract<31:24>(v10068)
  t647 = extract<23:16>(v10068)
  t648 = extract<15:8>(v10068)
  t649 = (extract<31:0>(v10141) ^ extract<31:0>(v10163))
  t650 = (0x462d12a3 * v10170)
  t651 = (extract<31:0>(v10187) ^ extract<31:0>(v10209))
  t652 = (0x2c6aa8e9 * v10221)
  t653 = (v10229 ^ v10216)
  t654 = ((extract<7:0>(v10234) ^ 0x37) + 0x63)
  t655 = zext<?>(v10257)
  t656 = extract<63:56>(v10435)
  t657 = extract<55:48>(v10435)
  t658 = extract<47:40>(v10435)
  t659 = extract<39:32>(v10435)
  t660 = extract<31:24>(v10435)
  t661 = extract<23:16>(v10435)
  t662 = extract<15:8>(v10435)
  t663 = (0x1 | ((((v7857 == 1) ? 0x1 : 0x0) & ((v8045 == 1) ? 0x1 : 0x0)) & ((v7944 == 1) ? 0x1 : 0x0)))
  t664 = zext<?>(v10493)
  t665 = extract<63:56>(v10912)
  t666 = extract<55:48>(v10912)
  t667 = extract<47:40>(v10912)
  t668 = extract<39:32>(v10912)
  t669 = extract<31:24>(v10912)
  t670 = extract<23:16>(v10912)
  t671 = extract<15:8>(v10912)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14171fa32: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b6c4b3: mov rbp, rsp
    rbp = v2770;

    // 0x141b6c4bd: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141b6c4c8: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141b6c4d1: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141b6c4e3: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x141b6c4ec: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141b6c4fb: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141b6c53e: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x141b6c557: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141b6c566: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141b6c575: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x141b6c584: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x141b6c593: mov r15, qword ptr [r12 + 0x120]
    r15 = v2057;

    // 0x141b6c5a2: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141b6c5ae: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141b6c5d4: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141b6c5e3: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x141b6c65e: mov r11, qword ptr [rbp - 0x78]
    r11 = v2831;

    // 0x141b6c6d0: add rdi, r8
    rdi = v3066;

    // 0x141b6c6ff: mov rbx, r8
    rbx = v3377;

    // 0x141b6c725: mov rax, r14
    rax = v2891;

    // 0x141b6c728: mov r10, qword ptr [rbp - 0x90]
    r10 = v2857;

    // 0x141b6c75a: sub rax, rdi
    rax = v3487;

    // 0x141b6c76d: add rcx, rdi
    rcx = v3513;

    // 0x141b6c778: add rcx, r8
    rcx = v3521;

    // 0x141b6c77b: mov rax, r15
    rax = v2999;

    // 0x141b6c77e: sub rax, r11
    rax = t1;

    // 0x141b6c785: add rax, r11
    rax = v3205;

    // 0x141b6c796: mov rcx, r14
    rcx = v2891;

    // 0x141b6c799: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2844;

    // 0x141b6c79d: sub rcx, rdx
    rcx = t2;

    // 0x141b6c7b3: mov r14, rdi
    r14 = v3616;

    // 0x141b6c7e1: mov r9, rbx
    r9 = v3379;

    // 0x141b6c7e4: or r9, r14
    r9 = v3668;

    // 0x141b6c7e7: mov r10, r14
    r10 = v3618;

    // 0x141b6c7ea: imul rcx, r9
    rcx = v3591;

    // 0x141b6c7ee: mov edx, dword ptr [rcx + rdx]
    rdx = t3;

    // 0x141b6c7fb: mov r14, rdx
    r14 = v3684;

    // 0x141b6c7fe: xor r14, rbx
    r14 = t4;

    // 0x141b6c801: imul r14, rbx
    r14 = t5;

    // 0x141b6c805: mov rcx, r14
    rcx = v3697;

    // 0x141b6c808: shr rcx, 0x3c
    rcx = t6;

    // 0x141b6c80c: mov r8, r14
    r8 = v3697;

    // 0x141b6c80f: shr r8, 0x20
    r8 = t7;

    // 0x141b6c813: shr r8, cl
    r8 = t8;

    // 0x141b6c816: xor r8, r14
    r8 = t9;

    // 0x141b6c823: mov rax, rdx
    rax = v3684;

    // 0x141b6c826: xor rax, r14
    rax = t10;

    // 0x141b6c829: imul rax, r14
    rax = t11;

    // 0x141b6c82d: mov rcx, rax
    rcx = v3744;

    // 0x141b6c830: shr rcx, 0x3c
    rcx = t12;

    // 0x141b6c834: mov r15, rax
    r15 = v3744;

    // 0x141b6c837: shr r15, 0x20
    r15 = t13;

    // 0x141b6c83b: shr r15, cl
    r15 = t14;

    // 0x141b6c83e: imul r8, rbx
    r8 = t15;

    // 0x141b6c842: xor r15, rax
    r15 = t16;

    // 0x141b6c845: imul r15, r14
    r15 = t17;

    // 0x141b6c849: xor r8, r15
    r8 = t18;

    // 0x141b6c84c: mov rax, r15
    rax = v3784;

    // 0x141b6c859: mov r14, rdx
    r14 = v3684;

    // 0x141b6c863: xor r14, rbx
    r14 = t19;

    // 0x141b6c866: imul r14, rbx
    r14 = t20;

    // 0x141b6c86a: mov rcx, r14
    rcx = v3819;

    // 0x141b6c86d: shr rcx, 0x3c
    rcx = t21;

    // 0x141b6c871: mov r15, r14
    r15 = v3819;

    // 0x141b6c874: shr r15, 0x20
    r15 = t22;

    // 0x141b6c878: shr r15, cl
    r15 = t23;

    // 0x141b6c885: xor rcx, r8
    rcx = t24;

    // 0x141b6c888: xor r15, r14
    r15 = t25;

    // 0x141b6c88b: imul r15, rbx
    r15 = t26;

    // 0x141b6c88f: xor r15, rax
    r15 = t27;

    // 0x141b6c8a3: xor r14, r15
    r14 = t28;

    // 0x141b6c8b5: or r14, rcx
    r14 = t29;

    // 0x141b6c8b8: sete bl
    rbx = t30;

    // 0x141b6c8c5: xor rdx, r14
    rdx = t31;

    // 0x141b6c8c8: imul rdx, r14
    rdx = t32;

    // 0x141b6c8cc: mov rcx, rdx
    rcx = v3929;

    // 0x141b6c8cf: shr rcx, 0x3c
    rcx = t33;

    // 0x141b6c8da: mov r12, rdx
    r12 = v3929;

    // 0x141b6c8dd: shr r12, 0x20
    r12 = t34;

    // 0x141b6c8e1: shr r12, cl
    r12 = t35;

    // 0x141b6c8e4: xor r12, rdx
    r12 = t36;

    // 0x141b6c8e7: imul r12, r14
    r12 = t37;

    // 0x141b6c8eb: xor r12, rax
    r12 = t38;

    // 0x141b6c901: sete r11b
    r11 = t39;

    // 0x141b6c905: and r11d, ebx
    r11 = t40;

    // 0x141b6c918: imul rdi, r11
    rdi = t41;

    // 0x141b6c920: add rcx, rdi
    rcx = t42;

    // 0x141b6c923: mov r14, qword ptr [rbp - 0x38]
    r14 = v3409;

    // 0x141b6c92b: lea rax, [r8 + rcx]
    rax = v3897;

    // 0x141b6c92f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3437;

    // 0x141b6c933: mov rdi, rdx
    rdi = v4058;

    // 0x141b6c95e: sub rdi, rbx
    rdi = v4089;

    // 0x141b6c96e: mov r12, qword ptr [rbp - 0x90]
    r12 = v2857;

    // 0x141b6c978: add r8, rcx
    r8 = v4132;

    // 0x141b6c97b: add r8, rbx
    r8 = v4140;

    // 0x141b6c97e: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2889;

    // 0x141b6c986: add r8, rax
    r8 = v4148;

    // 0x141b6c989: mov rax, qword ptr [rbp - 0x48]
    rax = v2844;

    // 0x141b6c98d: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2973;

    // 0x141b6c994: sub rax, rdi
    rax = t43;

    // 0x141b6c99b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3012;

    // 0x141b6c99f: sub rsi, rdi
    rsi = t44;

    // 0x141b6c9a2: sub rsi, rax
    rsi = v4188;

    // 0x141b6c9a5: add rax, rdi
    rax = v4172;

    // 0x141b6c9ac: add rsi, rax
    rsi = v4204;

    // 0x141b6c9ca: mov rcx, rdx
    rcx = v4058;

    // 0x141b6c9cd: mov r8, rdx
    r8 = v4058;

    // 0x141b6c9e0: imul rdi, r9
    rdi = v4260;

    // 0x141b6c9f4: mov r15, qword ptr [rcx + rax]
    r15 = v3025;

    // 0x141b6ca16: mov r9, rcx
    r9 = v4311;

    // 0x141b6ca26: mov rax, qword ptr [rbp - 0x18]
    rax = v3631;

    // 0x141b6ca57: imul rsi, r11
    rsi = t45;

    // 0x141b6ca5b: add rax, rsi
    rax = t46;

    // 0x141b6ca62: lea rcx, [rdx + rax]
    rcx = v4352;

    // 0x141b6ca91: sub rsi, rdi
    rsi = v4433;

    // 0x141b6caa4: add rdx, rax
    rdx = v4463;

    // 0x141b6caa7: add rdx, rdi
    rdx = v4471;

    // 0x141b6caae: add rdx, rcx
    rdx = v4479;

    // 0x141b6cabf: mov rcx, r15
    rcx = v4290;

    // 0x141b6cac2: and rcx, rax
    rcx = t47;

    // 0x141b6cac5: add rcx, rcx
    rcx = t48;

    // 0x141b6cac8: add rax, r15
    rax = t49;

    // 0x141b6cacb: mov rsi, rax
    rsi = v4529;

    // 0x141b6cace: sub rax, rcx
    rax = t50;

    // 0x141b6cad9: mov r9, rbx
    r9 = v4156;

    // 0x141b6caed: mov rdi, r15
    rdi = v4290;

    // 0x141b6caf0: and rdi, rdx
    rdi = t51;

    // 0x141b6caf3: and rsi, rdx
    rsi = t52;

    // 0x141b6caf6: mov rcx, r15
    rcx = v4290;

    // 0x141b6caf9: shr rcx, 0x25
    rcx = t53;

    // 0x141b6cafd: shr r15, 0x24
    r15 = t54;

    // 0x141b6cb01: and r15d, 0x7aa9a3a
    r15 = t55;

    // 0x141b6cb08: and rax, rdx
    rax = t56;

    // 0x141b6cb10: seta bl
    rbx = t57;

    // 0x141b6cb13: or ebx, r15d
    rbx = t58;

    // 0x141b6cb19: adc ecx, 0
    rcx = t59;

    // 0x141b6cb1c: sub ecx, ebx
    rcx = t60;

    // 0x141b6cb1e: add ecx, 0x3d54d1d
    rcx = t61;

    // 0x141b6cb24: shl rcx, 0x25
    rcx = t62;

    // 0x141b6cb28: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2928;

    // 0x141b6cb2c: sub rax, rsi
    rax = t63;

    // 0x141b6cb2f: add rax, rcx
    rax = t64;

    // 0x141b6cb43: sub rcx, rsi
    rcx = t65;

    // 0x141b6cb46: sub rcx, rax
    rcx = v4722;

    // 0x141b6cb53: add rdx, rcx
    rdx = t66;

    // 0x141b6cb56: add rax, rsi
    rax = v4691;

    // 0x141b6cb5d: mov r10, r9
    r10 = v4562;

    // 0x141b6cb60: add rdx, rax
    rdx = v4748;

    // 0x141b6cb77: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3631;

    // 0x141b6cb7b: mov rcx, rdi
    rcx = v4790;

    // 0x141b6cbab: mov r15, qword ptr [rbp - 0x40]
    r15 = v4002;

    // 0x141b6cbaf: imul rsi, r15
    rsi = t67;

    // 0x141b6cbb3: add rcx, rsi
    rcx = t68;

    // 0x141b6cbba: mov rax, qword ptr [rbp - 0x10]
    rax = v3437;

    // 0x141b6cbc1: sub rax, rcx
    rax = v4859;

    // 0x141b6cbc4: mov rsi, rax
    rsi = v4867;

    // 0x141b6cbd7: add rdx, rcx
    rdx = v4887;

    // 0x141b6cbda: mov r8, qword ptr [rbp - 0x20]
    r8 = v3677;

    // 0x141b6cbe2: add rdx, rax
    rdx = v4895;

    // 0x141b6cbf9: mov rax, rdi
    rax = v4790;

    // 0x141b6cc29: imul rdx, r15
    rdx = t69;

    // 0x141b6cc2d: add rax, rdx
    rax = t70;

    // 0x141b6cc34: mov rbx, r14
    rbx = v4050;

    // 0x141b6cc48: lea rsi, [r9 + rax]
    rsi = v4959;

    // 0x141b6cc5c: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2947;

    // 0x141b6cc7d: sub rdx, rcx
    rdx = v5069;

    // 0x141b6cc90: add r9, rax
    r9 = v5099;

    // 0x141b6cc93: add r9, rcx
    r9 = v5107;

    // 0x141b6cc9a: add r9, rsi
    r9 = v5115;

    // 0x141b6cca9: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2986;

    // 0x141b6ccb0: mov r11, r12
    r11 = v5148;

    // 0x141b6ccb3: and r11, rax
    r11 = t71;

    // 0x141b6ccb6: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2960;

    // 0x141b6ccbd: mov r14, rcx
    r14 = v5159;

    // 0x141b6ccc3: mov r8, rcx
    r8 = v5159;

    // 0x141b6ccc6: mov rdi, rcx
    rdi = v5159;

    // 0x141b6ccd0: mov rdx, r12
    rdx = v5148;

    // 0x141b6ccd3: shr rdx, 0x15
    rdx = t72;

    // 0x141b6ccd7: and rdx, rax
    rdx = t73;

    // 0x141b6ccda: mov r13, r11
    r13 = v5152;

    // 0x141b6cce1: mov r9, r11
    r9 = v5152;

    // 0x141b6cce8: mov rcx, r9
    rcx = v5212;

    // 0x141b6ccef: mov r10, rdx
    r10 = v5197;

    // 0x141b6ccf6: mov rax, r10
    rax = v5227;

    // 0x141b6ccfd: add rax, r13
    rax = v5206;

    // 0x141b6cd00: mov r15, rax
    r15 = v5240;

    // 0x141b6cd03: add rax, rcx
    rax = v5218;

    // 0x141b6cd08: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2999;

    // 0x141b6cd0f: sub esi, ecx
    rsi = t74;

    // 0x141b6cd14: add esi, ecx
    rsi = t75;

    // 0x141b6cd74: mov rcx, rdi
    rcx = v5172;

    // 0x141b6cd77: mov r15, rdi
    r15 = v5172;

    // 0x141b6cd8b: mov rax, r12
    rax = v5148;

    // 0x141b6cd8e: shr rax, 0x2a
    rax = t76;

    // 0x141b6cd92: and ebx, eax
    rbx = t77;

    // 0x141b6cda1: mov rbx, rsi
    rbx = v5311;

    // 0x141b6cdab: mov edi, edx
    rdi = t78;

    // 0x141b6cdbd: shr eax, 0x15
    rax = t79;

    // 0x141b6cdc6: mov r15, qword ptr [rbp - 0xa8]
    r15 = v5293;

    // 0x141b6ce38: mov r9, qword ptr [rbp - 0x10]
    r9 = v5393;

    // 0x141b6ce9b: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2844;

    // 0x141b6ce9f: mov rax, rdx
    rax = v5928;

    // 0x141b6ceac: and rax, rdi
    rax = t80;

    // 0x141b6ceaf: lea rcx, [rdx + 8]
    rcx = t81;

    // 0x141b6ceb3: and rcx, rdi
    rcx = t82;

    // 0x141b6ceb6: mov rdi, rdx
    rdi = v5928;

    // 0x141b6ceb9: shr rdi, 0x25
    rdi = t83;

    // 0x141b6cec0: adc edi, 0
    rdi = t84;

    // 0x141b6cec3: shl rdi, 0x25
    rdi = t85;

    // 0x141b6cec7: or rdi, rcx
    rdi = t86;

    // 0x141b6cedb: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2870;

    // 0x141b6cef6: mov rdx, rsi
    rdx = v5921;

    // 0x141b6cf03: mov rax, rdi
    rax = v5983;

    // 0x141b6cf06: sub rax, rsi
    rax = t87;

    // 0x141b6cf10: mov r14, qword ptr [rbp - 0x38]
    r14 = v3409;

    // 0x141b6cf18: sub rdx, rax
    rdx = v6032;

    // 0x141b6cf1e: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4415;

    // 0x141b6cf2f: add rax, rsi
    rax = v5921;

    // 0x141b6cf32: mov r12, qword ptr [rbp - 0x20]
    r12 = v3677;

    // 0x141b6cf3a: add rax, rcx
    rax = v6112;

    // 0x141b6cf3d: sub rdi, rcx
    rdi = v6104;

    // 0x141b6cf4d: mov r10, qword ptr [rbp - 0x60]
    r10 = v2889;

    // 0x141b6cf55: add rcx, rax
    rcx = v6126;

    // 0x141b6cf64: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2818;

    // 0x141b6cf68: mov ecx, esi
    rcx = t88;

    // 0x141b6cf6a: and ecx, eax
    rcx = t89;

    // 0x141b6cf6c: lea r8d, [rsi + 0x138]
    r8 = t90;

    // 0x141b6cf73: and r8d, eax
    r8 = t91;

    // 0x141b6cf76: mov rdx, rsi
    rdx = v6179;

    // 0x141b6cf79: mov rdi, rsi
    rdi = v6179;

    // 0x141b6cf7c: shr rdx, 0x19
    rdx = t92;

    // 0x141b6cf80: mov esi, edx
    rsi = t93;

    // 0x141b6cf82: and esi, eax
    rsi = t94;

    // 0x141b6cf87: adc edx, 0
    rdx = t95;

    // 0x141b6cf8a: mov ecx, edx
    rcx = t95;

    // 0x141b6cf8c: shl rdx, 0x19
    rdx = t96;

    // 0x141b6cf90: or r8, rdx
    r8 = t97;

    // 0x141b6cf93: and ecx, eax
    rcx = t98;

    // 0x141b6cf95: mov rdx, rdi
    rdx = v6205;

    // 0x141b6cf98: shr rdx, 0x32
    rdx = t99;

    // 0x141b6cf9e: adc dx, 0
    rdx = t100;

    // 0x141b6cfa2: movzx edx, dx
    rdx = t101;

    // 0x141b6cfa5: shl rdx, 0x32
    rdx = t102;

    // 0x141b6cfb3: and r8, rax
    r8 = t103;

    // 0x141b6cfbd: sub r8, r15
    r8 = t104;

    // 0x141b6cfc0: mov rax, r8
    rax = v6313;

    // 0x141b6cfcd: mov r9, qword ptr [rbp - 0x88]
    r9 = v2960;

    // 0x141b6cfd4: mov r8, r9
    r8 = v6325;

    // 0x141b6cfd7: xor r8, rdi
    r8 = v6323;

    // 0x141b6cfde: mov rcx, r8
    rcx = v6336;

    // 0x141b6cfe5: mov rsi, r8
    rsi = v6336;

    // 0x141b6cfef: add rax, rdx
    rax = t105;

    // 0x141b6cff2: mov r13, rax
    r13 = v6365;

    // 0x141b6d006: mov r8, r9
    r8 = v6325;

    // 0x141b6d009: xor r8, rdi
    r8 = v6386;

    // 0x141b6d010: mov rcx, r8
    rcx = v6397;

    // 0x141b6d017: mov rdx, r8
    rdx = v6397;

    // 0x141b6d042: mov r8, r9
    r8 = v6325;

    // 0x141b6d045: xor r8, rdi
    r8 = v6454;

    // 0x141b6d04c: mov rcx, r8
    rcx = v6465;

    // 0x141b6d053: mov rsi, r8
    rsi = v6465;

    // 0x141b6d05a: shr rsi, cl
    rsi = v6480;

    // 0x141b6d071: mov r8, r9
    r8 = v6325;

    // 0x141b6d074: mov rax, r9
    rax = v6325;

    // 0x141b6d077: xor r8, rdi
    r8 = v6512;

    // 0x141b6d07e: mov rcx, r8
    rcx = v6525;

    // 0x141b6d085: mov r9, r8
    r9 = v6525;

    // 0x141b6d0c3: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4547;

    // 0x141b6d0da: mov r8, rax
    r8 = v6516;

    // 0x141b6d0dd: xor r8, rdi
    r8 = v6642;

    // 0x141b6d0e4: mov rcx, r8
    rcx = v6653;

    // 0x141b6d0eb: mov r9, r8
    r9 = v6653;

    // 0x141b6d0ff: mov rax, qword ptr [rbp - 0x30]
    rax = v4491;

    // 0x141b6d103: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4762;

    // 0x141b6d12a: mov r10, rdx
    r10 = v6734;

    // 0x141b6d137: mov r9, qword ptr [rbp - 0x110]
    r9 = v3684;

    // 0x141b6d13e: mov r8, r9
    r8 = v6740;

    // 0x141b6d141: xor r8, rdi
    r8 = t106;

    // 0x141b6d144: imul r8, rdi
    r8 = t107;

    // 0x141b6d148: mov rcx, r8
    rcx = v6751;

    // 0x141b6d14b: shr rcx, 0x3c
    rcx = t108;

    // 0x141b6d14f: mov rdx, r8
    rdx = v6751;

    // 0x141b6d152: shr rdx, 0x20
    rdx = t109;

    // 0x141b6d156: shr rdx, cl
    rdx = t110;

    // 0x141b6d160: xor rdx, r8
    rdx = t111;

    // 0x141b6d163: imul rdx, rdi
    rdx = t112;

    // 0x141b6d171: mov rdi, r9
    rdi = v6740;

    // 0x141b6d174: xor rdi, rsi
    rdi = t113;

    // 0x141b6d177: imul rdi, rsi
    rdi = t114;

    // 0x141b6d17b: mov rcx, rdi
    rcx = v6820;

    // 0x141b6d17e: shr rcx, 0x3c
    rcx = t115;

    // 0x141b6d182: mov r8, rdi
    r8 = v6820;

    // 0x141b6d185: shr r8, 0x20
    r8 = t116;

    // 0x141b6d189: shr r8, cl
    r8 = t117;

    // 0x141b6d18c: xor r8, rdi
    r8 = t118;

    // 0x141b6d18f: imul r8, rsi
    r8 = t119;

    // 0x141b6d197: xor r8, rdx
    r8 = t120;

    // 0x141b6d1a6: xor rsi, r8
    rsi = t121;

    // 0x141b6d1a9: sete al
    rax = t122;

    // 0x141b6d1bd: mov rax, r9
    rax = v6740;

    // 0x141b6d1c0: mov r8, r9
    r8 = v6740;

    // 0x141b6d1c3: xor r8, rdi
    r8 = t123;

    // 0x141b6d1c6: imul r8, rdi
    r8 = t124;

    // 0x141b6d1ca: mov rcx, r8
    rcx = v6913;

    // 0x141b6d1cd: shr rcx, 0x3c
    rcx = t125;

    // 0x141b6d1d1: mov r9, r8
    r9 = v6913;

    // 0x141b6d1d4: shr r9, 0x20
    r9 = t126;

    // 0x141b6d1d8: shr r9, cl
    r9 = t127;

    // 0x141b6d1db: xor r9, r8
    r9 = t128;

    // 0x141b6d1de: imul r9, rdi
    r9 = t129;

    // 0x141b6d1e2: xor r9, rdx
    r9 = t130;

    // 0x141b6d1ef: xor rcx, r9
    rcx = t131;

    // 0x141b6d1f2: mov r13, rcx
    r13 = v6962;

    // 0x141b6d206: mov r8, rax
    r8 = v6902;

    // 0x141b6d209: mov r10, rax
    r10 = v6902;

    // 0x141b6d20c: xor r8, rdi
    r8 = t132;

    // 0x141b6d20f: imul r8, rdi
    r8 = t133;

    // 0x141b6d213: mov rcx, r8
    rcx = v6995;

    // 0x141b6d216: shr rcx, 0x3c
    rcx = t134;

    // 0x141b6d21a: mov r9, r8
    r9 = v6995;

    // 0x141b6d21d: shr r9, 0x20
    r9 = t135;

    // 0x141b6d221: shr r9, cl
    r9 = t136;

    // 0x141b6d224: xor r9, r8
    r9 = t137;

    // 0x141b6d227: imul r9, rdi
    r9 = t138;

    // 0x141b6d22b: xor r9, rdx
    r9 = t139;

    // 0x141b6d238: xor rax, r9
    rax = t140;

    // 0x141b6d242: or rsi, r13
    rsi = t141;

    // 0x141b6d247: or rsi, rax
    rsi = t142;

    // 0x141b6d24a: setne cl
    rcx = t143;

    // 0x141b6d24d: mov rax, r14
    rax = v6072;

    // 0x141b6d252: mov rdi, rcx
    rdi = v7087;

    // 0x141b6d259: mov r8, qword ptr [rbp - 0x40]
    r8 = v4002;

    // 0x141b6d26e: mov rsi, r10
    rsi = v6986;

    // 0x141b6d271: xor rsi, rdx
    rsi = t144;

    // 0x141b6d274: imul rsi, rdx
    rsi = t145;

    // 0x141b6d278: mov rcx, rsi
    rcx = v7138;

    // 0x141b6d27b: shr rcx, 0x3c
    rcx = t146;

    // 0x141b6d27f: mov rax, rsi
    rax = v7138;

    // 0x141b6d282: shr rax, 0x20
    rax = t147;

    // 0x141b6d286: shr rax, cl
    rax = t148;

    // 0x141b6d289: xor rax, rsi
    rax = t149;

    // 0x141b6d28c: imul rax, rdx
    rax = t150;

    // 0x141b6d290: xor rax, qword ptr [rbp - 0xd8]
    rax = t151;

    // 0x141b6d2a8: sub rcx, r11
    rcx = v7196;

    // 0x141b6d2af: add rcx, r11
    rcx = v6860;

    // 0x141b6d2b2: mov rdx, rax
    rdx = v7178;

    // 0x141b6d2b5: sub rdx, rcx
    rdx = v7218;

    // 0x141b6d2c2: add rdi, rdx
    rdi = t152;

    // 0x141b6d2c9: add rdi, rcx
    rdi = v7210;

    // 0x141b6d2d6: mov r13, qword ptr [rbp - 0x58]
    r13 = v2805;

    // 0x141b6d2da: mov r9, r13
    r9 = v7252;

    // 0x141b6d2dd: xor r9, rsi
    r9 = t153;

    // 0x141b6d2e0: imul r9, rsi
    r9 = t154;

    // 0x141b6d2e4: mov rcx, r9
    rcx = v7263;

    // 0x141b6d2e7: shr rcx, 0x3c
    rcx = t155;

    // 0x141b6d2eb: mov r8, r9
    r8 = v7263;

    // 0x141b6d2ee: shr r8, 0x20
    r8 = t156;

    // 0x141b6d2f2: shr r8, cl
    r8 = t157;

    // 0x141b6d2ff: mov r11, r13
    r11 = v7252;

    // 0x141b6d302: xor r11, r10
    r11 = t158;

    // 0x141b6d305: imul r11, r10
    r11 = t159;

    // 0x141b6d309: mov rcx, r11
    rcx = v7303;

    // 0x141b6d30c: shr rcx, 0x3c
    rcx = t160;

    // 0x141b6d310: mov rdx, r11
    rdx = v7303;

    // 0x141b6d313: shr rdx, 0x20
    rdx = t161;

    // 0x141b6d317: shr rdx, cl
    rdx = t162;

    // 0x141b6d31a: xor r8, r9
    r8 = t163;

    // 0x141b6d31d: imul r8, rsi
    r8 = t164;

    // 0x141b6d321: xor rdx, r11
    rdx = t165;

    // 0x141b6d324: imul rdx, r10
    rdx = t166;

    // 0x141b6d328: xor r8, rdx
    r8 = t167;

    // 0x141b6d335: xor rsi, r8
    rsi = t168;

    // 0x141b6d342: mov r9, r13
    r9 = v7252;

    // 0x141b6d345: xor r9, r8
    r9 = t169;

    // 0x141b6d348: imul r9, r8
    r9 = t170;

    // 0x141b6d34c: mov rcx, r9
    rcx = v7381;

    // 0x141b6d34f: shr rcx, 0x3c
    rcx = t171;

    // 0x141b6d353: mov r10, r9
    r10 = v7381;

    // 0x141b6d356: shr r10, 0x20
    r10 = t172;

    // 0x141b6d35a: shr r10, cl
    r10 = t173;

    // 0x141b6d35d: xor r10, r9
    r10 = t174;

    // 0x141b6d360: imul r10, r8
    r10 = t175;

    // 0x141b6d364: xor r10, rdx
    r10 = t176;

    // 0x141b6d371: xor r8, r10
    r8 = t177;

    // 0x141b6d37e: mov r10, r13
    r10 = v7252;

    // 0x141b6d381: mov r14, r13
    r14 = v7252;

    // 0x141b6d384: xor r10, r9
    r10 = t178;

    // 0x141b6d387: imul r10, r9
    r10 = t179;

    // 0x141b6d38b: mov rcx, r10
    rcx = v7450;

    // 0x141b6d38e: shr rcx, 0x3c
    rcx = t180;

    // 0x141b6d392: mov r11, r10
    r11 = v7450;

    // 0x141b6d395: shr r11, 0x20
    r11 = t181;

    // 0x141b6d399: shr r11, cl
    r11 = t182;

    // 0x141b6d39c: or r8, rsi
    r8 = t183;

    // 0x141b6d39f: xor r11, r10
    r11 = t184;

    // 0x141b6d3a2: imul r11, r9
    r11 = t185;

    // 0x141b6d3a6: xor r11, rdx
    r11 = t186;

    // 0x141b6d3b3: xor rcx, r11
    rcx = t187;

    // 0x141b6d3b6: mov rax, rbx
    rax = v6003;

    // 0x141b6d3bb: mov r9, r12
    r9 = v6120;

    // 0x141b6d3cf: sub r13, rdi
    r13 = v7537;

    // 0x141b6d3d6: or rcx, r8
    rcx = t188;

    // 0x141b6d3de: sete cl
    rcx = t189;

    // 0x141b6d3e4: mov rsi, rcx
    rsi = v7562;

    // 0x141b6d3f5: mov r9, r14
    r9 = v7441;

    // 0x141b6d3f8: xor r9, r8
    r9 = t190;

    // 0x141b6d3fb: imul r9, r8
    r9 = t191;

    // 0x141b6d3ff: mov rcx, r9
    rcx = v7593;

    // 0x141b6d402: shr rcx, 0x3c
    rcx = t192;

    // 0x141b6d406: mov r10, r9
    r10 = v7593;

    // 0x141b6d409: shr r10, 0x20
    r10 = t193;

    // 0x141b6d40d: shr r10, cl
    r10 = t194;

    // 0x141b6d410: xor r10, r9
    r10 = t195;

    // 0x141b6d413: imul r10, r8
    r10 = t196;

    // 0x141b6d417: xor r10, rdx
    r10 = t197;

    // 0x141b6d421: mov rcx, r10
    rcx = v7633;

    // 0x141b6d424: sub rcx, rdi
    rcx = v7651;

    // 0x141b6d427: sub rcx, r13
    rcx = v7653;

    // 0x141b6d434: add r8, rcx
    r8 = t198;

    // 0x141b6d441: mov rdx, r14
    rdx = v7441;

    // 0x141b6d444: xor rdx, r10
    rdx = t199;

    // 0x141b6d447: imul rdx, r10
    rdx = t200;

    // 0x141b6d44b: mov rcx, rdx
    rcx = v7690;

    // 0x141b6d44e: shr rcx, 0x3c
    rcx = t201;

    // 0x141b6d452: mov r9, rdx
    r9 = v7690;

    // 0x141b6d455: shr r9, 0x20
    r9 = t202;

    // 0x141b6d459: shr r9, cl
    r9 = t203;

    // 0x141b6d45c: xor r9, rdx
    r9 = t204;

    // 0x141b6d469: mov rbx, r14
    rbx = v7441;

    // 0x141b6d46c: xor rbx, r11
    rbx = t205;

    // 0x141b6d46f: imul rbx, r11
    rbx = t206;

    // 0x141b6d473: mov rcx, rbx
    rcx = v7737;

    // 0x141b6d476: shr rcx, 0x3c
    rcx = t207;

    // 0x141b6d47a: mov rdx, rbx
    rdx = v7737;

    // 0x141b6d47d: shr rdx, 0x20
    rdx = t208;

    // 0x141b6d481: shr rdx, cl
    rdx = t209;

    // 0x141b6d484: imul r9, r10
    r9 = t210;

    // 0x141b6d488: xor rdx, rbx
    rdx = t211;

    // 0x141b6d48b: imul rdx, r11
    rdx = t212;

    // 0x141b6d493: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2889;

    // 0x141b6d49d: add rax, rdi
    rax = v7242;

    // 0x141b6d4ae: sub rsi, rax
    rsi = v7815;

    // 0x141b6d4bc: xor r9, rdx
    r9 = t213;

    // 0x141b6d4cc: sete bl
    rbx = t214;

    // 0x141b6d4df: mov r10, r14
    r10 = v7441;

    // 0x141b6d4e2: xor r10, r9
    r10 = t215;

    // 0x141b6d4e5: imul r10, r9
    r10 = t216;

    // 0x141b6d4e9: mov rcx, r10
    rcx = v7876;

    // 0x141b6d4ec: shr rcx, 0x3c
    rcx = t217;

    // 0x141b6d4f0: mov r11, r10
    r11 = v7876;

    // 0x141b6d4f3: shr r11, 0x20
    r11 = t218;

    // 0x141b6d4f7: shr r11, cl
    r11 = t219;

    // 0x141b6d504: mov rax, qword ptr [rbp - 0xc0]
    rax = v4909;

    // 0x141b6d50b: mov r12d, dword ptr [rbp - 0x24]
    r12 = t75;

    // 0x141b6d513: xor r11, r10
    r11 = t220;

    // 0x141b6d516: imul r11, r9
    r11 = t221;

    // 0x141b6d51a: xor r11, rdx
    r11 = t222;

    // 0x141b6d52a: sete r12b
    r12 = t223;

    // 0x141b6d53f: mov r10, r14
    r10 = v7441;

    // 0x141b6d542: xor r10, r9
    r10 = t224;

    // 0x141b6d545: imul r10, r9
    r10 = t225;

    // 0x141b6d549: mov rcx, r10
    rcx = v7963;

    // 0x141b6d54c: shr rcx, 0x3c
    rcx = t226;

    // 0x141b6d550: mov r11, r10
    r11 = v7963;

    // 0x141b6d553: shr r11, 0x20
    r11 = t227;

    // 0x141b6d557: shr r11, cl
    r11 = t228;

    // 0x141b6d564: mov rax, qword ptr [rbp - 0xb8]
    rax = v5127;

    // 0x141b6d56b: mov r14, qword ptr [rbp - 0xa0]
    r14 = v6158;

    // 0x141b6d576: xor r11, r10
    r11 = t229;

    // 0x141b6d579: imul r11, r9
    r11 = t230;

    // 0x141b6d57d: xor r11, rdx
    r11 = t231;

    // 0x141b6d580: mov edx, r12d
    rdx = t232;

    // 0x141b6d583: and dl, bl
    rdx = t233;

    // 0x141b6d592: mov rax, qword ptr [rbp - 0x98]
    rax = v6590;

    // 0x141b6d59d: sete bl
    rbx = t234;

    // 0x141b6d5ad: mov r11, r12
    r11 = v8049;

    // 0x141b6d5b0: xor r11, r9
    r11 = v8057;

    // 0x141b6d5b7: mov rcx, r11
    rcx = v8068;

    // 0x141b6d5be: mov rax, r11
    rax = v8068;

    // 0x141b6d5d5: mov r14, r12
    r14 = v8049;

    // 0x141b6d5d8: xor r14, r11
    r14 = v8104;

    // 0x141b6d5df: mov rcx, r14
    rcx = v8115;

    // 0x141b6d5e6: mov r15, r14
    r15 = v8115;

    // 0x141b6d5fb: and dl, bl
    rdx = t235;

    // 0x141b6d60d: sete bl
    rbx = t236;

    // 0x141b6d620: mov r11, r12
    r11 = v8049;

    // 0x141b6d623: xor r11, r9
    r11 = v8189;

    // 0x141b6d62a: mov rcx, r11
    rcx = v8200;

    // 0x141b6d631: mov r14, r11
    r14 = v8200;

    // 0x141b6d652: sete r10b
    r10 = t237;

    // 0x141b6d667: mov r11, r12
    r11 = v8049;

    // 0x141b6d66a: xor r11, r9
    r11 = v8263;

    // 0x141b6d671: mov rcx, r11
    rcx = v8274;

    // 0x141b6d678: mov r14, r11
    r14 = v8274;

    // 0x141b6d689: mov r9d, r10d
    r9 = t238;

    // 0x141b6d68c: and r9b, bl
    r9 = t239;

    // 0x141b6d69f: sete bl
    rbx = t236;

    // 0x141b6d6af: mov r14, r12
    r14 = v8049;

    // 0x141b6d6b2: xor r14, r11
    r14 = v8347;

    // 0x141b6d6b9: mov rcx, r14
    rcx = v8358;

    // 0x141b6d6c0: mov r10, r14
    r10 = v8358;

    // 0x141b6d6db: mov rax, r10
    rax = v8398;

    // 0x141b6d6de: sub rax, rdi
    rax = v8416;

    // 0x141b6d6e1: sub rax, r13
    rax = v8418;

    // 0x141b6d6e4: sub rax, r8
    rax = v8426;

    // 0x141b6d6e7: sub rax, rsi
    rax = v8434;

    // 0x141b6d6f7: mov r13, qword ptr [rbp - 0x20]
    r13 = v7796;

    // 0x141b6d6fb: add r13, qword ptr [rbp - 0x130]
    r13 = v2792;

    // 0x141b6d702: add r13, rsi
    r13 = v8462;

    // 0x141b6d705: and r9b, bl
    r9 = t239;

    // 0x141b6d708: or r9b, dl
    r9 = t240;

    // 0x141b6d70b: movzx eax, r9b
    rax = t241;

    // 0x141b6d716: mov r14, rax
    r14 = v8496;

    // 0x141b6d726: add r13, rcx
    r13 = v8511;

    // 0x141b6d737: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2805;

    // 0x141b6d73b: mov rdx, rsi
    rdx = v8540;

    // 0x141b6d73e: and rdx, rax
    rdx = t242;

    // 0x141b6d741: add rdx, rdx
    rdx = t243;

    // 0x141b6d744: lea r11, [rsi + rax]
    r11 = t244;

    // 0x141b6d748: mov rcx, r11
    rcx = v8559;

    // 0x141b6d74b: sub r11, rdx
    r11 = t245;

    // 0x141b6d758: and rcx, rdx
    rcx = t246;

    // 0x141b6d75b: and r11, rdx
    r11 = t247;

    // 0x141b6d75e: mov r8, qword ptr [rbp - 0x48]
    r8 = v2844;

    // 0x141b6d762: mov r10, qword ptr [rbp - 0xf0]
    r10 = v4290;

    // 0x141b6d769: sub r10, r8
    r10 = t248;

    // 0x141b6d76c: mov r13, qword ptr [rbp - 0x30]
    r13 = v7087;

    // 0x141b6d770: mov rdx, r13
    rdx = v8599;

    // 0x141b6d773: or rdx, qword ptr [rbp - 0x40]
    rdx = v7109;

    // 0x141b6d782: mov rdx, rsi
    rdx = v8540;

    // 0x141b6d785: shr rdx, 0x29
    rdx = t249;

    // 0x141b6d789: mov rdi, rsi
    rdi = v8540;

    // 0x141b6d78c: shr rdi, 0x28
    rdi = t250;

    // 0x141b6d790: and edi, 0x9dfa0
    rdi = t251;

    // 0x141b6d79b: seta bl
    rbx = t252;

    // 0x141b6d79e: or ebx, edi
    rbx = t253;

    // 0x141b6d7a3: adc edx, 0
    rdx = t254;

    // 0x141b6d7a6: sub edx, ebx
    rdx = t255;

    // 0x141b6d7a8: add edx, 0x4efd0
    rdx = t256;

    // 0x141b6d7ae: shl rdx, 0x29
    rdx = t257;

    // 0x141b6d7b2: mov rax, r10
    rax = v8621;

    // 0x141b6d7b5: add rax, r8
    rax = v8587;

    // 0x141b6d7b8: sub r11, rax
    r11 = t258;

    // 0x141b6d7bb: mov rdi, rax
    rdi = v8720;

    // 0x141b6d7be: add r11, rdx
    r11 = t259;

    // 0x141b6d7c1: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7519;

    // 0x141b6d7d3: imul rax, rsi
    rax = t260;

    // 0x141b6d7d7: mov rcx, rsi
    rcx = v8540;

    // 0x141b6d7da: sub rcx, rdi
    rcx = t261;

    // 0x141b6d7dd: sub rcx, r11
    rcx = v8760;

    // 0x141b6d7e0: sub rax, rdi
    rax = t262;

    // 0x141b6d7e3: sub rax, r11
    rax = v8776;

    // 0x141b6d7e6: add r11, rdi
    r11 = v8736;

    // 0x141b6d7e9: mov r9, qword ptr [rbp - 0x18]
    r9 = v7562;

    // 0x141b6d7ed: mov r8, r9
    r8 = v8800;

    // 0x141b6d7f0: mov r15, qword ptr [rbp - 0x10]
    r15 = v7825;

    // 0x141b6d7f4: or r8, r15
    r8 = v8804;

    // 0x141b6d7ff: sub rax, rcx
    rax = v8784;

    // 0x141b6d802: add r11, rcx
    r11 = v8792;

    // 0x141b6d809: add r11, rax
    r11 = v8836;

    // 0x141b6d81a: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3289;

    // 0x141b6d831: mov rax, qword ptr [rbp - 0xf8]
    rax = v3309;

    // 0x141b6d838: add rax, qword ptr [rbp - 0x68]
    rax = v2818;

    // 0x141b6d840: or r8, rbx
    r8 = v8746;

    // 0x141b6d843: mov rdx, r8
    rdx = v8899;

    // 0x141b6d846: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7109;

    // 0x141b6d84a: or rdx, rdi
    rdx = v8908;

    // 0x141b6d84d: or rdx, r14
    rdx = v8507;

    // 0x141b6d854: sub rax, rsi
    rax = v8887;

    // 0x141b6d86f: add rsi, rdx
    rsi = v8949;

    // 0x141b6d872: add rsi, rax
    rsi = v8943;

    // 0x141b6d89e: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2831;

    // 0x141b6d8ac: sub rax, rdx
    rax = v9023;

    // 0x141b6d8b3: add rax, rdx
    rax = v9019;

    // 0x141b6d8c4: add rcx, rax
    rcx = v9009;

    // 0x141b6d8c7: or r9, rbx
    r9 = v8746;

    // 0x141b6d8ce: sub r13, rax
    r13 = v9053;

    // 0x141b6d8d5: add rcx, r13
    rcx = v9057;

    // 0x141b6d8d8: add r13, rax
    r13 = v9043;

    // 0x141b6d8e2: mov rax, r14
    rax = v8507;

    // 0x141b6d8e5: or rax, r15
    rax = v8804;

    // 0x141b6d8ef: add r13, rcx
    r13 = v9095;

    // 0x141b6d8fc: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5983;

    // 0x141b6d903: imul rax, rcx
    rax = t263;

    // 0x141b6d911: imul r9, rcx
    r9 = t264;

    // 0x141b6d915: add r9, qword ptr [rbp - 0x48]
    r9 = t265;

    // 0x141b6d91b: mov rdx, qword ptr [rbp - 0x148]
    rdx = v7044;

    // 0x141b6d922: or rdx, qword ptr [rbp - 0x150]
    rdx = t266;

    // 0x141b6d929: sete cl
    rcx = t267;

    // 0x141b6d92c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6887;

    // 0x141b6d933: and edx, ecx
    rdx = t268;

    // 0x141b6d935: or r8, qword ptr [rbp - 0x100]
    r8 = v3377;

    // 0x141b6d93c: or r8, rdx
    r8 = t269;

    // 0x141b6d93f: or r8, rdi
    r8 = v9208;

    // 0x141b6d942: or r8, r14
    r8 = v9215;

    // 0x141b6d945: imul r9, r8
    r9 = t270;

    // 0x141b6d950: add r9, rax
    r9 = t271;

    // 0x141b6d961: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2928;

    // 0x141b6d965: sub rdx, rax
    rdx = t272;

    // 0x141b6d972: add rcx, rdx
    rcx = t273;

    // 0x141b6d982: imul rcx, r8
    rcx = t274;

    // 0x141b6d986: add r15, rcx
    r15 = t275;

    // 0x141b6d993: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2857;

    // 0x141b6d9b5: mov rbx, r12
    rbx = v8049;

    // 0x141b6d9b8: xor rbx, r10
    rbx = v9321;

    // 0x141b6d9bf: mov rcx, rbx
    rcx = v9332;

    // 0x141b6d9c6: mov rdx, rbx
    rdx = v9332;

    // 0x141b6d9dd: xor r12, rax
    r12 = v9368;

    // 0x141b6d9e4: mov rcx, r12
    rcx = v9377;

    // 0x141b6d9eb: mov rdi, r12
    rdi = v9377;

    // 0x141b6da26: add r14, rsi
    r14 = v9305;

    // 0x141b6da3e: mov rdx, rsi
    rdx = v9305;

    // 0x141b6da45: mov r10, rcx
    r10 = v9450;

    // 0x141b6da7a: mov r12, qword ptr [rbp - 0x158]
    r12 = v2673;

    // 0x141b6da81: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8519;

    // 0x141b6da8e: mov rsi, qword ptr [rbp - 0x140]
    rsi = v8976;

    // 0x141b6dad5: or rax, rsi
    rax = v9724;

    // 0x141b6dae9: mov r13, qword ptr [rbp - 0x138]
    r13 = v8507;

    // 0x141b6daf4: add rcx, r14
    rcx = v9462;

    // 0x141b6db09: mov r11, qword ptr [rbp - 0x80]
    r11 = v2870;

    // 0x141b6db24: mov r15, qword ptr [rbp - 0x30]
    r15 = v7087;

    // 0x141b6db2c: mov rax, qword ptr [rbp - 0x160]
    rax = v3328;

    // 0x141b6db33: sub rax, rcx
    rax = v9819;

    // 0x141b6db3b: add rcx, qword ptr [rbp - 0xf8]
    rcx = v8949;

    // 0x141b6db42: add rcx, rax
    rcx = v9829;

    // 0x141b6db57: mov r10, qword ptr [rbp - 0x110]
    r10 = v3684;

    // 0x141b6db5e: imul rax, r10
    rax = t276;

    // 0x141b6db62: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5921;

    // 0x141b6db69: sub rax, rdi
    rax = t277;

    // 0x141b6db70: add rdi, rax
    rdi = v9868;

    // 0x141b6db73: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6032;

    // 0x141b6db7a: sub rcx, rax
    rcx = v9890;

    // 0x141b6db7d: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2960;

    // 0x141b6db84: add rdx, rcx
    rdx = v9892;

    // 0x141b6db97: mov rcx, rdx
    rcx = v9902;

    // 0x141b6db9a: mov rsi, rdx
    rsi = v9902;

    // 0x141b6db9d: mov r14, qword ptr [rbp - 0x40]
    r14 = v7109;

    // 0x141b6dba5: sub rax, rcx
    rax = v9919;

    // 0x141b6dbb5: add rdi, rcx
    rdi = v9882;

    // 0x141b6dbb8: sub rsi, rcx
    rsi = v9929;

    // 0x141b6dbc0: add rdi, rdx
    rdi = v9955;

    // 0x141b6dbc3: mov rcx, rsi
    rcx = v9963;

    // 0x141b6dbc6: sub rcx, rdx
    rcx = v9983;

    // 0x141b6dbc9: mov rax, r13
    rax = v9759;

    // 0x141b6dbcc: or rax, qword ptr [rbp - 0x58]
    rax = v8806;

    // 0x141b6dbd4: add rcx, rdi
    rcx = v9975;

    // 0x141b6dbec: mov rdx, qword ptr [rbp - 0x128]
    rdx = v2973;

    // 0x141b6dbf3: sub rdx, rax
    rdx = t278;

    // 0x141b6dc00: add rcx, rdx
    rcx = t279;

    // 0x141b6dc03: imul rcx, qword ptr [rbp - 0x100]
    rcx = t280;

    // 0x141b6dc18: add rdx, rcx
    rdx = t281;

    // 0x141b6dc2a: mov rbx, qword ptr [rbp - 0x118]
    rbx = v2999;

    // 0x141b6dc31: mov rdx, rbx
    rdx = v10104;

    // 0x141b6dc34: and rdx, 0xffffffffffffff00
    rdx = t282;

    // 0x141b6dc3e: or rcx, rdx
    rcx = t283;

    // 0x141b6dc4b: imul rax, rcx
    rax = t284;

    // 0x141b6dc59: mov rdi, r10
    rdi = v9862;

    // 0x141b6dc5c: xor rdi, rsi
    rdi = t285;

    // 0x141b6dc5f: imul rdi, rsi
    rdi = t286;

    // 0x141b6dc63: mov rcx, rdi
    rcx = v10141;

    // 0x141b6dc66: shr rcx, 0x3c
    rcx = t287;

    // 0x141b6dc6a: mov r8, rdi
    r8 = v10141;

    // 0x141b6dc6d: shr r8, 0x20
    r8 = t288;

    // 0x141b6dc71: shr r8, cl
    r8 = t289;

    // 0x141b6dc74: xor edi, r8d
    rdi = t290;

    // 0x141b6dc81: xor r10, r8
    r10 = t291;

    // 0x141b6dc84: imul r10, r8
    r10 = t292;

    // 0x141b6dc88: mov rcx, r10
    rcx = v10187;

    // 0x141b6dc8b: shr rcx, 0x3c
    rcx = t293;

    // 0x141b6dc8f: mov r9, r10
    r9 = v10187;

    // 0x141b6dc92: shr r9, 0x20
    r9 = t294;

    // 0x141b6dc96: shr r9, cl
    r9 = t295;

    // 0x141b6dc99: imul esi, edi
    rsi = t296;

    // 0x141b6dc9c: xor r10d, r9d
    r10 = t297;

    // 0x141b6dc9f: imul r8d, r10d
    r8 = t298;

    // 0x141b6dca3: xor r8d, esi
    r8 = t299;

    // 0x141b6dca6: xor r8b, 0x37
    r8 = t300;

    // 0x141b6dcaa: add r8b, 0x63
    r8 = t301;

    // 0x141b6dcae: movzx esi, r8b
    rsi = t302;

    // 0x141b6dcb2: or rsi, rdx
    rsi = t303;

    // 0x141b6dcbf: imul rcx, rsi
    rcx = t304;

    // 0x141b6dcc3: sub rax, rbx
    rax = t305;

    // 0x141b6dcca: lea rdx, [rax + rbx]
    rdx = v10104;

    // 0x141b6dcce: sub rcx, rdx
    rcx = t306;

    // 0x141b6dcd5: add rdx, rcx
    rdx = v10286;

    // 0x141b6dcd8: add rcx, rax
    rcx = v10282;

    // 0x141b6dce5: imul rax, rbx
    rax = t307;

    // 0x141b6dce9: sub rax, rcx
    rax = v10318;

    // 0x141b6dd10: mov rsi, rcx
    rsi = v10349;

    // 0x141b6dd13: sub rcx, rbx
    rcx = t308;

    // 0x141b6dd16: add rcx, rdi
    rcx = t309;

    // 0x141b6dd19: add rdx, rax
    rdx = v10300;

    // 0x141b6dd1c: sub rsi, rax
    rsi = v10357;

    // 0x141b6dd1f: sub rcx, rax
    rcx = v10367;

    // 0x141b6dd22: mov r10, qword ptr [rbp - 0x10]
    r10 = v7825;

    // 0x141b6dd2a: add rdx, rsi
    rdx = v10375;

    // 0x141b6dd2d: sub rcx, rsi
    rcx = v10391;

    // 0x141b6dd3a: add rax, rcx
    rax = t310;

    // 0x141b6dd41: add rax, rdx
    rax = v10405;

    // 0x141b6dd4c: mov al, byte ptr [rbp - 0xb0]
    rax = t311;

    // 0x141b6dd52: and al, byte ptr [rbp - 0x24]
    rax = t312;

    // 0x141b6dd55: and al, byte ptr [rbp - 0xc0]
    rax = t313;

    // 0x141b6dd5b: mov cl, byte ptr [rbp - 1]
    rcx = t314;

    // 0x141b6dd5e: and cl, byte ptr [rbp - 0x98]
    rcx = t314;

    // 0x141b6dd64: and cl, byte ptr [rbp - 0xa0]
    rcx = t314;

    // 0x141b6dd6a: or cl, al
    rcx = t315;

    // 0x141b6dd6c: movzx ecx, cl
    rcx = t316;

    // 0x141b6dd72: mov r9, qword ptr [rbp - 0x168]
    r9 = v3027;

    // 0x141b6dd79: mov rax, r9
    rax = v10504;

    // 0x141b6dd9b: mov r8, qword ptr [rbp - 0x170]
    r8 = v3040;

    // 0x141b6ddaa: add rdi, rdx
    rdi = v10521;

    // 0x141b6ddad: add rdi, rsi
    rdi = v10514;

    // 0x141b6ddb0: add rax, r9
    rax = v10504;

    // 0x141b6ddd3: mov r11, qword ptr [rbp - 0x108]
    r11 = v2947;

    // 0x141b6ddea: mov r8, qword ptr [rbp - 0x178]
    r8 = v3053;

    // 0x141b6ddf1: lea rcx, [rdx + r8]
    rcx = t317;

    // 0x141b6ddf5: mov r9, qword ptr [rbp - 0xf0]
    r9 = v8603;

    // 0x141b6de00: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2844;

    // 0x141b6de04: add rsi, rdx
    rsi = t318;

    // 0x141b6de07: sub rsi, r9
    rsi = v10630;

    // 0x141b6de0a: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7519;

    // 0x141b6de12: sub rcx, r9
    rcx = v10620;

    // 0x141b6de15: sub rcx, rsi
    rcx = v10652;

    // 0x141b6de18: mov rdi, rsi
    rdi = v10648;

    // 0x141b6de2a: imul rsi, r8
    rsi = t319;

    // 0x141b6de2e: add rsi, rdx
    rsi = t320;

    // 0x141b6de31: sub rsi, r9
    rsi = v10680;

    // 0x141b6de34: add r9, rax
    r9 = v10600;

    // 0x141b6de37: sub rsi, rdi
    rsi = v10688;

    // 0x141b6de3a: add r9, rdi
    r9 = v10696;

    // 0x141b6de3d: sub rsi, rcx
    rsi = v10704;

    // 0x141b6de40: add r9, rcx
    r9 = v10712;

    // 0x141b6de54: add rax, rsi
    rax = v10738;

    // 0x141b6de69: add rax, qword ptr [rbp - 0xd8]
    rax = t321;

    // 0x141b6de74: mov rdi, qword ptr [rbp - 0x130]
    rdi = v2792;

    // 0x141b6de7b: lea rcx, [rdi + rax]
    rcx = v10783;

    // 0x141b6de8c: mov r9, qword ptr [rbp - 0x18]
    r9 = v7562;

    // 0x141b6de94: add rax, rdx
    rax = v10799;

    // 0x141b6dea1: sub rsi, rax
    rsi = v10811;

    // 0x141b6dea4: mov r8, qword ptr [rbp - 0xb8]
    r8 = v8398;

    // 0x141b6deab: sub r8, rax
    r8 = v10821;

    // 0x141b6deb2: sub r8, rsi
    r8 = v10823;

    // 0x141b6dec2: add rdx, rcx
    rdx = v10785;

    // 0x141b6dec5: add rdx, rsi
    rdx = v10853;

    // 0x141b6ded9: add rcx, rax
    rcx = v10871;

    // 0x141b6def1: add rax, qword ptr [rbp - 0xd0]
    rax = t322;

    // 0x141b6df0a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6780;

    // 0x141b6df2a: add rcx, rdx
    rcx = v10945;

    // 0x141b6df31: sub rdx, rcx
    rdx = v10941;

    // 0x141b6df3e: add rsi, rdx
    rsi = v10967;

    // 0x141b6df4c: sub rdx, rsi
    rdx = v10959;

    // 0x141b6df59: add rdi, rdx
    rdi = v10997;

    // 0x141b6df60: sub rdx, rdi
    rdx = v10989;

    // 0x141b6df6d: add r8, rdx
    r8 = v11019;

    // 0x141b6df74: sub rdx, r8
    rdx = v11011;

    // 0x141b6df81: add r9, rdx
    r9 = v11041;

    // 0x141b6df88: sub rdx, r9
    rdx = v11033;

    // 0x141b6df95: add r10, rdx
    r10 = v11063;

    // 0x141b6df9c: add rax, r11
    rax = v10598;

    // 0x141b6df9f: add rax, rcx
    rax = v11077;

    // 0x141b6dfa2: add rax, rsi
    rax = v11085;

    // 0x141b6dfa5: add rax, rdi
    rax = v11093;

    // 0x141b6dfa8: add rax, r8
    rax = v11101;

    // 0x141b6dfab: add rax, r9
    rax = v11109;

    // 0x141b6dfae: add rax, r10
    rax = v11117;

    // 0x141b6dfc9: pop rbp
    rbp = v2057;

    // 0x140399757: mov rsp, r12
    rsp = v9610;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8848;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9636;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9143;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9244;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9295;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9841;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10006;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10068;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10435;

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
    rdx = v10750;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140399767: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t323;
    *(uint8_t*)0x7fff001fee4e = t324;
    *(uint8_t*)0x7fff001fee4d = t325;
    *(uint8_t*)0x7fff001fee4c = t326;
    *(uint8_t*)0x7fff001fee4b = t327;
    *(uint8_t*)0x7fff001fee4a = t328;
    *(uint8_t*)0x7fff001fee49 = t329;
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
    *(uint8_t*)0x7fff001fee77 = t330;
    *(uint8_t*)0x7fff001fee76 = t331;
    *(uint8_t*)0x7fff001fee75 = t332;
    *(uint8_t*)0x7fff001fee74 = t333;
    *(uint8_t*)0x7fff001fee73 = t334;
    *(uint8_t*)0x7fff001fee72 = t335;
    *(uint8_t*)0x7fff001fee71 = t336;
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
    *(uint8_t*)0x7fff001fee97 = t337;
    *(uint8_t*)0x7fff001fee96 = t338;
    *(uint8_t*)0x7fff001fee95 = t339;
    *(uint8_t*)0x7fff001fee94 = t340;
    *(uint8_t*)0x7fff001fee93 = t341;
    *(uint8_t*)0x7fff001fee92 = t342;
    *(uint8_t*)0x7fff001fee91 = t343;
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
    *(uint8_t*)0x7fff001feecf = t344;
    *(uint8_t*)0x7fff001feece = t345;
    *(uint8_t*)0x7fff001feecd = t346;
    *(uint8_t*)0x7fff001feecc = t347;
    *(uint8_t*)0x7fff001feecb = t348;
    *(uint8_t*)0x7fff001feeca = t349;
    *(uint8_t*)0x7fff001feec9 = t350;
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
    *(uint8_t*)0x7fff001fee27 = t351;
    *(uint8_t*)0x7fff001fee26 = t352;
    *(uint8_t*)0x7fff001fee25 = t353;
    *(uint8_t*)0x7fff001fee24 = t354;
    *(uint8_t*)0x7fff001fee23 = t355;
    *(uint8_t*)0x7fff001fee22 = t356;
    *(uint8_t*)0x7fff001fee21 = t357;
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
    *(uint8_t*)0x7fff001fef2f = t358;
    *(uint8_t*)0x7fff001fef2e = t359;
    *(uint8_t*)0x7fff001fef2d = t360;
    *(uint8_t*)0x7fff001fef2c = t361;
    *(uint8_t*)0x7fff001fef2b = t362;
    *(uint8_t*)0x7fff001fef2a = t363;
    *(uint8_t*)0x7fff001fef29 = t364;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t365;
    *(uint8_t*)0x7fff001fef3e = t366;
    *(uint8_t*)0x7fff001fef3d = t367;
    *(uint8_t*)0x7fff001fef3c = t368;
    *(uint8_t*)0x7fff001fef3b = t369;
    *(uint8_t*)0x7fff001fef3a = t370;
    *(uint8_t*)0x7fff001fef39 = t371;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t372;
    *(uint8_t*)0x7fff001fef46 = t373;
    *(uint8_t*)0x7fff001fef45 = t374;
    *(uint8_t*)0x7fff001fef44 = t375;
    *(uint8_t*)0x7fff001fef43 = t376;
    *(uint8_t*)0x7fff001fef42 = t377;
    *(uint8_t*)0x7fff001fef41 = t378;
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
    *(uint8_t*)0x7fff001fef67 = t379;
    *(uint8_t*)0x7fff001fef66 = t380;
    *(uint8_t*)0x7fff001fef65 = t381;
    *(uint8_t*)0x7fff001fef64 = t382;
    *(uint8_t*)0x7fff001fef63 = t383;
    *(uint8_t*)0x7fff001fef62 = t384;
    *(uint8_t*)0x7fff001fef61 = t385;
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
    *(uint8_t*)0x7fff001fef97 = t386;
    *(uint8_t*)0x7fff001fef96 = t387;
    *(uint8_t*)0x7fff001fef95 = t388;
    *(uint8_t*)0x7fff001fef94 = t389;
    *(uint8_t*)0x7fff001fef93 = t390;
    *(uint8_t*)0x7fff001fef92 = t391;
    *(uint8_t*)0x7fff001fef91 = t392;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t393;
    *(uint8_t*)0x7fff001fef9e = t394;
    *(uint8_t*)0x7fff001fef9d = t395;
    *(uint8_t*)0x7fff001fef9c = t396;
    *(uint8_t*)0x7fff001fef9b = t397;
    *(uint8_t*)0x7fff001fef9a = t398;
    *(uint8_t*)0x7fff001fef99 = t399;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t400;
    *(uint8_t*)0x7fff001fefb6 = t401;
    *(uint8_t*)0x7fff001fefb5 = t402;
    *(uint8_t*)0x7fff001fefb4 = t403;
    *(uint8_t*)0x7fff001fefb3 = t404;
    *(uint8_t*)0x7fff001fefb2 = t405;
    *(uint8_t*)0x7fff001fefb1 = t406;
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

    // 0x140419f08: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14171fa43: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14171fa54: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b6c4b2: push rbp
    *(uint8_t*)0x7fff001fee37 = t379;
    *(uint8_t*)0x7fff001fee36 = t380;
    *(uint8_t*)0x7fff001fee35 = t381;
    *(uint8_t*)0x7fff001fee34 = t382;
    *(uint8_t*)0x7fff001fee33 = t383;
    *(uint8_t*)0x7fff001fee32 = t384;
    *(uint8_t*)0x7fff001fee31 = t385;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b6c4c1: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x1d;
    *(uint8_t*)0x7fff001fed06 = 0xee;
    *(uint8_t*)0x7fff001fed05 = 0x3d;
    *(uint8_t*)0x7fff001fed04 = 0xf8;
    *(uint8_t*)0x7fff001fed03 = 0x8a;
    *(uint8_t*)0x7fff001fed02 = 0xba;
    *(uint8_t*)0x7fff001fed01 = 0x81;
    *(uint64_t*)0x7fff001fed00 = v2792;

    // 0x141b6c4cd: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t407;
    *(uint8_t*)0x7fff001fedde = t408;
    *(uint8_t*)0x7fff001feddd = t409;
    *(uint8_t*)0x7fff001feddc = t410;
    *(uint8_t*)0x7fff001feddb = t411;
    *(uint8_t*)0x7fff001fedda = t412;
    *(uint8_t*)0x7fff001fedd9 = t413;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x141b6c4d6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t414;
    *(uint8_t*)0x7fff001fedce = t415;
    *(uint8_t*)0x7fff001fedcd = t416;
    *(uint8_t*)0x7fff001fedcc = t417;
    *(uint8_t*)0x7fff001fedcb = t418;
    *(uint8_t*)0x7fff001fedca = t419;
    *(uint8_t*)0x7fff001fedc9 = t420;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x141b6c4df: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v2831;

    // 0x141b6c4e8: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t421;
    *(uint8_t*)0x7fff001fedee = t422;
    *(uint8_t*)0x7fff001feded = t423;
    *(uint8_t*)0x7fff001fedec = t424;
    *(uint8_t*)0x7fff001fedeb = t425;
    *(uint8_t*)0x7fff001fedea = t426;
    *(uint8_t*)0x7fff001fede9 = t427;
    *(uint64_t*)0x7fff001fede8 = v2844;

    // 0x141b6c4f4: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v2857;

    // 0x141b6c510: cmp r13, rax
    *(bytes<0>*)<sym> = 0x41b4d04ce2d53b52;

    // 0x141b6c546: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t428;
    *(uint8_t*)0x7fff001fedc6 = t429;
    *(uint8_t*)0x7fff001fedc5 = t430;
    *(uint8_t*)0x7fff001fedc4 = t431;
    *(uint8_t*)0x7fff001fedc3 = t432;
    *(uint8_t*)0x7fff001fedc2 = t433;
    *(uint8_t*)0x7fff001fedc1 = t434;
    *(uint64_t*)0x7fff001fedc0 = v2928;

    // 0x141b6c55f: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v2947;

    // 0x141b6c56e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2960;

    // 0x141b6c57d: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t435;
    *(uint8_t*)0x7fff001fed0e = t436;
    *(uint8_t*)0x7fff001fed0d = t437;
    *(uint8_t*)0x7fff001fed0c = t438;
    *(uint8_t*)0x7fff001fed0b = t439;
    *(uint8_t*)0x7fff001fed0a = t440;
    *(uint8_t*)0x7fff001fed09 = t441;
    *(uint64_t*)0x7fff001fed08 = v2973;

    // 0x141b6c58c: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t442;
    *(uint8_t*)0x7fff001fed4e = t443;
    *(uint8_t*)0x7fff001fed4d = t444;
    *(uint8_t*)0x7fff001fed4c = t445;
    *(uint8_t*)0x7fff001fed4b = t446;
    *(uint8_t*)0x7fff001fed4a = t447;
    *(uint8_t*)0x7fff001fed49 = t448;
    *(uint64_t*)0x7fff001fed48 = v2986;

    // 0x141b6c59b: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = t449;
    *(uint8_t*)0x7fff001fed1e = t450;
    *(uint8_t*)0x7fff001fed1d = t451;
    *(uint8_t*)0x7fff001fed1c = t452;
    *(uint8_t*)0x7fff001fed1b = t453;
    *(uint8_t*)0x7fff001fed1a = t454;
    *(uint8_t*)0x7fff001fed19 = t455;
    *(uint64_t*)0x7fff001fed18 = v2999;

    // 0x141b6c5aa: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t456;
    *(uint8_t*)0x7fff001fee06 = t457;
    *(uint8_t*)0x7fff001fee05 = t458;
    *(uint8_t*)0x7fff001fee04 = t459;
    *(uint8_t*)0x7fff001fee03 = t460;
    *(uint8_t*)0x7fff001fee02 = t461;
    *(uint8_t*)0x7fff001fee01 = t462;
    *(uint64_t*)0x7fff001fee00 = v3012;

    // 0x141b6c5be: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3027;

    // 0x141b6c5cd: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3040;

    // 0x141b6c5dc: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t463;
    *(uint8_t*)0x7fff001fecbe = t464;
    *(uint8_t*)0x7fff001fecbd = t465;
    *(uint8_t*)0x7fff001fecbc = t466;
    *(uint8_t*)0x7fff001fecbb = t467;
    *(uint8_t*)0x7fff001fecba = t468;
    *(uint8_t*)0x7fff001fecb9 = t469;
    *(uint64_t*)0x7fff001fecb8 = v3053;

    // 0x141b6c5eb: mov qword ptr [rcx + r14], r8
    *(uint8_t*)0x7fff001feca7 = t442;
    *(uint8_t*)0x7fff001feca6 = t443;
    *(uint8_t*)0x7fff001feca5 = t444;
    *(uint8_t*)0x7fff001feca4 = t445;
    *(uint8_t*)0x7fff001feca3 = t446;
    *(uint8_t*)0x7fff001feca2 = t447;
    *(uint8_t*)0x7fff001feca1 = t448;
    *(uint64_t*)0x7fff001feca0 = v2986;

    // 0x141b6c610: mov qword ptr [rdx + r14], r11
    *(uint8_t*)0x7fff001feca7 = t421;
    *(uint8_t*)0x7fff001feca6 = t422;
    *(uint8_t*)0x7fff001feca5 = t423;
    *(uint8_t*)0x7fff001feca4 = t424;
    *(uint8_t*)0x7fff001feca3 = t425;
    *(uint8_t*)0x7fff001feca2 = t426;
    *(uint8_t*)0x7fff001feca1 = t427;
    *(uint64_t*)0x7fff001feca0 = v2844;

    // 0x141b6c624: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2893;

    // 0x141b6c639: mov qword ptr [rdx + r14], r10
    *(uint8_t*)0x7fff001feca7 = t435;
    *(uint8_t*)0x7fff001feca6 = t436;
    *(uint8_t*)0x7fff001feca5 = t437;
    *(uint8_t*)0x7fff001feca4 = t438;
    *(uint8_t*)0x7fff001feca3 = t439;
    *(uint8_t*)0x7fff001feca2 = t440;
    *(uint8_t*)0x7fff001feca1 = t441;
    *(uint64_t*)0x7fff001feca0 = v2973;

    // 0x141b6c662: mov qword ptr [rdx + r14], r11
    *(uint64_t*)0x7fff001feca0 = v3205;

    // 0x141b6c687: mov qword ptr [rdx + r14], rbx
    *(uint8_t*)0x7fff001feca7 = t428;
    *(uint8_t*)0x7fff001feca6 = t429;
    *(uint8_t*)0x7fff001feca5 = t430;
    *(uint8_t*)0x7fff001feca4 = t431;
    *(uint8_t*)0x7fff001feca3 = t432;
    *(uint8_t*)0x7fff001feca2 = t433;
    *(uint8_t*)0x7fff001feca1 = t434;
    *(uint64_t*)0x7fff001feca0 = v2928;

    // 0x141b6c6b5: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x54;
    *(uint8_t*)0x7fff001fed16 = 0x81;
    *(uint8_t*)0x7fff001fed15 = 0x79;
    *(uint8_t*)0x7fff001fed14 = 0xb8;
    *(uint8_t*)0x7fff001fed13 = 0x9e;
    *(uint8_t*)0x7fff001fed12 = 0x1c;
    *(uint8_t*)0x7fff001fed11 = 0xaa;
    *(uint64_t*)0x7fff001fed10 = v3289;

    // 0x141b6c6c9: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v3309;

    // 0x141b6c6d3: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t470;
    *(uint8_t*)0x7fff001fecd6 = t471;
    *(uint8_t*)0x7fff001fecd5 = t472;
    *(uint8_t*)0x7fff001fecd4 = t473;
    *(uint8_t*)0x7fff001fecd3 = t474;
    *(uint8_t*)0x7fff001fecd2 = t475;
    *(uint8_t*)0x7fff001fecd1 = t476;
    *(uint64_t*)0x7fff001fecd0 = v3328;

    // 0x141b6c6f8: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xf3ae73617958acf5;

    // 0x141b6c702: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v3377;

    // 0x141b6c716: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xf3ae73617958acf6;

    // 0x141b6c71d: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3409;

    // 0x141b6c721: mov qword ptr [rdx + r14], rax
    *(uint8_t*)0x7fff001feca7 = t477;
    *(uint8_t*)0x7fff001feca6 = t478;
    *(uint8_t*)0x7fff001feca5 = t479;
    *(uint8_t*)0x7fff001feca4 = t480;
    *(uint8_t*)0x7fff001feca3 = t481;
    *(uint8_t*)0x7fff001feca2 = t482;
    *(uint8_t*)0x7fff001feca1 = t483;
    *(uint64_t*)0x7fff001feca0 = v3025;

    // 0x141b6c732: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3437;

    // 0x141b6c770: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2889;

    // 0x141b6c792: mov qword ptr [rdi + rcx], rax
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x60;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x4;
    *(uint64_t*)0x7fff001ff038 = v3566;

    // 0x141b6c7ac: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb7c61637ca459a00;

    // 0x141b6c7cd: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3631;

    // 0x141b6c7ee: mov edx, dword ptr [rcx + rdx]
    *(bytes<0>*)<sym> = t484;

    // 0x141b6c85c: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t485;
    *(uint8_t*)0x7fff001fed26 = t486;
    *(uint8_t*)0x7fff001fed25 = t487;
    *(uint8_t*)0x7fff001fed24 = t488;
    *(uint8_t*)0x7fff001fed23 = t481;
    *(uint8_t*)0x7fff001fed22 = t482;
    *(uint8_t*)0x7fff001fed21 = t483;
    *(uint64_t*)0x7fff001fed20 = v3684;

    // 0x141b6c892: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t489;
    *(uint8_t*)0x7fff001fed5e = t490;
    *(uint8_t*)0x7fff001fed5d = t491;
    *(uint8_t*)0x7fff001fed5c = t492;
    *(uint8_t*)0x7fff001fed5b = t493;
    *(uint8_t*)0x7fff001fed5a = t494;
    *(uint8_t*)0x7fff001fed59 = t495;
    *(uint64_t*)0x7fff001fed58 = v3795;

    // 0x141b6c8d3: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x141b6c8f8: cmp r12, rcx
    *(bytes<0>*)<sym> = t496;

    // 0x141b6c905: and r11d, ebx
    *(bytes<0>*)<sym> = t497;

    // 0x141b6c91c: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t498;
    *(uint8_t*)0x7fff001fedf6 = t499;
    *(uint8_t*)0x7fff001fedf5 = t500;
    *(uint8_t*)0x7fff001fedf4 = t501;
    *(uint8_t*)0x7fff001fedf3 = t502;
    *(uint8_t*)0x7fff001fedf2 = t503;
    *(uint8_t*)0x7fff001fedf1 = t504;
    *(uint64_t*)0x7fff001fedf0 = v4002;

    // 0x141b6c956: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3677;

    // 0x141b6c9b9: mov qword ptr [rax + r8], rsi
    *(uint8_t*)0x7fff001ff037 = t505;
    *(uint8_t*)0x7fff001ff036 = t506;
    *(uint8_t*)0x7fff001ff035 = t507;
    *(uint8_t*)0x7fff001ff034 = t508;
    *(uint8_t*)0x7fff001ff033 = t509;
    *(uint8_t*)0x7fff001ff032 = t510;
    *(uint8_t*)0x7fff001ff031 = t511;
    *(uint64_t*)0x7fff001ff030 = v4216;

    // 0x141b6ca83: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0xb3;
    *(uint8_t*)0x7fff001fed86 = 0x14;
    *(uint8_t*)0x7fff001fed85 = 0xdf;
    *(uint8_t*)0x7fff001fed84 = 0xcc;
    *(uint8_t*)0x7fff001fed83 = 0x54;
    *(uint8_t*)0x7fff001fed82 = 0x99;
    *(uint8_t*)0x7fff001fed81 = 0x2e;
    *(uint64_t*)0x7fff001fed80 = v4415;

    // 0x141b6cab1: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4491;

    // 0x141b6cad5: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v4547;

    // 0x141b6cae6: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = t512;
    *(uint8_t*)0x7fff001fed46 = t513;
    *(uint8_t*)0x7fff001fed45 = t514;
    *(uint8_t*)0x7fff001fed44 = t515;
    *(uint8_t*)0x7fff001fed43 = t516;
    *(uint8_t*)0x7fff001fed42 = t517;
    *(uint8_t*)0x7fff001fed41 = t518;
    *(uint64_t*)0x7fff001fed40 = v4290;

    // 0x141b6cb01: and r15d, 0x7aa9a3a
    *(bytes<0>*)<sym> = t519;

    // 0x141b6cb0d: cmp rax, rsi
    *(bytes<0>*)<sym> = t520;

    // 0x141b6cb13: or ebx, r15d
    *(bytes<0>*)<sym> = t521;

    // 0x141b6cb16: cmp rsi, rdi
    *(bytes<0>*)<sym> = t522;

    // 0x141b6cb19: adc ecx, 0
    *(bytes<0>*)<sym> = t523;

    // 0x141b6cb1c: sub ecx, ebx
    *(bytes<0>*)<sym> = t524;

    // 0x141b6cb1e: add ecx, 0x3d54d1d
    *(bytes<0>*)<sym> = t525;

    // 0x141b6cb63: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t526;
    *(uint8_t*)0x7fff001fed66 = t527;
    *(uint8_t*)0x7fff001fed65 = t528;
    *(uint8_t*)0x7fff001fed64 = t529;
    *(uint8_t*)0x7fff001fed63 = t530;
    *(uint8_t*)0x7fff001fed62 = t531;
    *(uint8_t*)0x7fff001fed61 = t532;
    *(uint64_t*)0x7fff001fed60 = v4762;

    // 0x141b6cbe5: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xe8;
    *(uint8_t*)0x7fff001fed76 = 0x4e;
    *(uint8_t*)0x7fff001fed75 = 0x57;
    *(uint8_t*)0x7fff001fed74 = 0x5b;
    *(uint8_t*)0x7fff001fed73 = 0xf1;
    *(uint8_t*)0x7fff001fed72 = 0x3;
    *(uint8_t*)0x7fff001fed71 = 0x90;
    *(uint64_t*)0x7fff001fed70 = v4909;

    // 0x141b6cc44: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x3;
    *(uint8_t*)0x7fff001fedb6 = 0xa9;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x25;
    *(uint8_t*)0x7fff001fedb3 = 0x3d;
    *(uint8_t*)0x7fff001fedb2 = 0x60;
    *(uint8_t*)0x7fff001fedb1 = 0xe5;
    *(uint64_t*)0x7fff001fedb0 = v2870;

    // 0x141b6cc9d: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v5127;

    // 0x141b6cd0f: sub esi, ecx
    *(bytes<0>*)<sym> = t533;

    // 0x141b6cd14: add esi, ecx
    *(bytes<0>*)<sym> = t534;

    // 0x141b6cd16: mov dword ptr [rbp - 0x24], esi
    *(uint8_t*)0x7fff001fee0f = t535;
    *(uint8_t*)0x7fff001fee0e = t536;
    *(uint8_t*)0x7fff001fee0d = t537;
    *(uint8_t*)0x7fff001fee0c = t538;
    *(uint32_t*)0x7fff001fee0c = v5275;

    // 0x141b6cd26: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v5293;

    // 0x141b6cd55: mov dword ptr [rbp - 0x18], r15d
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x141b6cd5b: mov dword ptr [rbp - 0xc8], ebx
    *(uint32_t*)0x7fff001fed68 = 0x2d7591a;

    // 0x141b6cd63: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5393;

    // 0x141b6cd69: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b6cd6e: mov dword ptr [rbp - 0xe0], eax
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x141b6cd92: and ebx, eax
    *(bytes<0>*)<sym> = t539;

    // 0x141b6cdab: mov edi, edx
    *(bytes<0>*)<sym> = t540;

    // 0x141b6cdbd: shr eax, 0x15
    *(bytes<0>*)<sym> = t541;

    // 0x141b6cdcd: cmp r13, r15
    *(bytes<0>*)<sym> = v5206;

    // 0x141b6cdea: cmp rsi, r15
    *(bytes<0>*)<sym> = v5311;

    // 0x141b6ce1b: cmp ecx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x2d7591a;

    // 0x141b6ce5a: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b6ce67: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b6ce79: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x1f02ac2;

    // 0x141b6cebd: cmp rcx, rax
    *(bytes<0>*)<sym> = t542;

    // 0x141b6cec0: adc edi, 0
    *(bytes<0>*)<sym> = t543;

    // 0x141b6ceca: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t544;
    *(uint8_t*)0x7fff001fed6e = t545;
    *(uint8_t*)0x7fff001fed6d = t546;
    *(uint8_t*)0x7fff001fed6c = t547;
    *(uint8_t*)0x7fff001fed6b = t548;
    *(uint8_t*)0x7fff001fed6a = t549;
    *(uint8_t*)0x7fff001fed69 = t550;
    *(uint64_t*)0x7fff001fed68 = v5983;

    // 0x141b6cefc: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x8f;
    *(uint8_t*)0x7fff001fed4e = 0xe8;
    *(uint8_t*)0x7fff001fed4d = 0x3f;
    *(uint8_t*)0x7fff001fed4c = 0x54;
    *(uint8_t*)0x7fff001fed4b = 0xf5;
    *(uint8_t*)0x7fff001fed4a = 0x28;
    *(uint8_t*)0x7fff001fed49 = 0xa6;
    *(uint64_t*)0x7fff001fed48 = v6032;

    // 0x141b6cf09: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x70;
    *(uint8_t*)0x7fff001fed56 = 0x17;
    *(uint8_t*)0x7fff001fed55 = 0xc0;
    *(uint8_t*)0x7fff001fed54 = 0xab;
    *(uint8_t*)0x7fff001fed53 = 0xa;
    *(uint8_t*)0x7fff001fed52 = 0xd7;
    *(uint8_t*)0x7fff001fed51 = 0x59;
    *(uint64_t*)0x7fff001fed50 = v5921;

    // 0x141b6cf58: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x70;
    *(uint8_t*)0x7fff001fed96 = 0x17;
    *(uint8_t*)0x7fff001fed95 = 0xc0;
    *(uint8_t*)0x7fff001fed94 = 0xab;
    *(uint8_t*)0x7fff001fed93 = 0xa;
    *(uint8_t*)0x7fff001fed92 = 0xd7;
    *(uint8_t*)0x7fff001fed91 = 0x59;
    *(uint64_t*)0x7fff001fed90 = v6158;

    // 0x141b6cf68: mov ecx, esi
    *(bytes<0>*)<sym> = t551;

    // 0x141b6cf6a: and ecx, eax
    *(bytes<0>*)<sym> = t552;

    // 0x141b6cf6c: lea r8d, [rsi + 0x138]
    *(bytes<0>*)<sym> = t553;

    // 0x141b6cf73: and r8d, eax
    *(bytes<0>*)<sym> = t554;

    // 0x141b6cf80: mov esi, edx
    *(bytes<0>*)<sym> = t555;

    // 0x141b6cf82: and esi, eax
    *(bytes<0>*)<sym> = t556;

    // 0x141b6cf84: cmp r8d, ecx
    *(bytes<0>*)<sym> = t557;

    // 0x141b6cf87: adc edx, 0
    *(bytes<0>*)<sym> = t558;

    // 0x141b6cf93: and ecx, eax
    *(bytes<0>*)<sym> = t559;

    // 0x141b6cf9c: cmp ecx, esi
    *(bytes<0>*)<sym> = t560;

    // 0x141b6cfa2: movzx edx, dx
    *(bytes<0>*)<sym> = t561;
    *(bytes<0>*)<sym> = t562;

    // 0x141b6d0b7: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6590;

    // 0x141b6d0c7: movups xmmword ptr [rcx + r15], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0x0;

    // 0x141b6d10a: mov qword ptr [rcx + rax], r10
    *(uint8_t*)0x7fff001ff02f = t563;
    *(uint8_t*)0x7fff001ff02e = t564;
    *(uint8_t*)0x7fff001ff02d = t565;
    *(uint8_t*)0x7fff001ff02c = t566;
    *(uint8_t*)0x7fff001ff02b = t567;
    *(uint8_t*)0x7fff001ff02a = t568;
    *(uint8_t*)0x7fff001ff029 = t569;
    *(uint64_t*)0x7fff001ff028 = v6686;

    // 0x141b6d124: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2217f2d04597c11;

    // 0x141b6d15c: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6780;

    // 0x141b6d1ac: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6887;

    // 0x141b6d1f5: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t570;
    *(uint8_t*)0x7fff001fece6 = t571;
    *(uint8_t*)0x7fff001fece5 = t572;
    *(uint8_t*)0x7fff001fece4 = t573;
    *(uint8_t*)0x7fff001fece3 = t574;
    *(uint8_t*)0x7fff001fece2 = t575;
    *(uint8_t*)0x7fff001fece1 = t576;
    *(uint64_t*)0x7fff001fece0 = v6962;

    // 0x141b6d23b: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t577;
    *(uint8_t*)0x7fff001fecee = t578;
    *(uint8_t*)0x7fff001feced = t579;
    *(uint8_t*)0x7fff001fecec = t580;
    *(uint8_t*)0x7fff001feceb = t581;
    *(uint8_t*)0x7fff001fecea = t582;
    *(uint8_t*)0x7fff001fece9 = t583;
    *(uint64_t*)0x7fff001fece8 = v7044;

    // 0x141b6d255: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7087;

    // 0x141b6d260: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7109;

    // 0x141b6d297: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t584;
    *(uint8_t*)0x7fff001fed5e = t585;
    *(uint8_t*)0x7fff001fed5d = t586;
    *(uint8_t*)0x7fff001fed5c = t587;
    *(uint8_t*)0x7fff001fed5b = t588;
    *(uint8_t*)0x7fff001fed5a = t589;
    *(uint8_t*)0x7fff001fed59 = t590;
    *(uint64_t*)0x7fff001fed58 = v7178;

    // 0x141b6d3c1: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7519;

    // 0x141b6d3e7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7562;

    // 0x141b6d41a: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t591;
    *(uint8_t*)0x7fff001fed66 = t592;
    *(uint8_t*)0x7fff001fed65 = t593;
    *(uint8_t*)0x7fff001fed64 = t594;
    *(uint8_t*)0x7fff001fed63 = t595;
    *(uint8_t*)0x7fff001fed62 = t596;
    *(uint8_t*)0x7fff001fed61 = t597;
    *(uint64_t*)0x7fff001fed60 = v7633;

    // 0x141b6d4a0: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7796;

    // 0x141b6d4b4: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7825;

    // 0x141b6d4c9: cmp r9, rcx
    *(bytes<0>*)<sym> = t598;

    // 0x141b6d50f: mov dword ptr [rcx + rax], r12d
    *(uint8_t*)0x7fff001ff023 = t535;
    *(uint8_t*)0x7fff001ff022 = t536;
    *(uint8_t*)0x7fff001ff021 = t537;
    *(uint8_t*)0x7fff001ff020 = t538;
    *(uint32_t*)0x7fff001ff020 = v5275;

    // 0x141b6d527: cmp r11, rcx
    *(bytes<0>*)<sym> = t599;

    // 0x141b6d572: mov qword ptr [rcx + rax], r14
    *(uint8_t*)0x7fff001ff00f = 0x70;
    *(uint8_t*)0x7fff001ff00e = 0x17;
    *(uint8_t*)0x7fff001ff00d = 0xc0;
    *(uint8_t*)0x7fff001ff00c = 0xab;
    *(uint8_t*)0x7fff001ff00b = 0xa;
    *(uint8_t*)0x7fff001ff00a = 0xd7;
    *(uint8_t*)0x7fff001ff009 = 0x59;
    *(uint64_t*)0x7fff001ff008 = v7996;

    // 0x141b6d580: mov edx, r12d
    *(bytes<0>*)<sym> = t600;

    // 0x141b6d58f: cmp r11, rcx
    *(bytes<0>*)<sym> = t601;

    // 0x141b6d5a0: mov byte ptr [rbp - 0x24], bl
    *(uint8_t*)0x7fff001fee0c = t602;
    *(uint8_t*)0x7fff001fee0c = t602;

    // 0x141b6d60a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b6d64f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b6d689: mov r9d, r10d
    *(bytes<0>*)<sym> = t603;

    // 0x141b6d69c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b6d6a2: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141b6d6d4: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x11;
    *(uint8_t*)0x7fff001fed7e = 0x6e;
    *(uint8_t*)0x7fff001fed7d = 0x2d;
    *(uint8_t*)0x7fff001fed7c = 0x33;
    *(uint8_t*)0x7fff001fed7b = 0x89;
    *(uint8_t*)0x7fff001fed7a = 0x49;
    *(uint8_t*)0x7fff001fed79 = 0x6f;
    *(uint64_t*)0x7fff001fed78 = v8398;

    // 0x141b6d70b: movzx eax, r9b
    *(bytes<0>*)<sym> = t604;
    *(bytes<0>*)<sym> = t605;

    // 0x141b6d729: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0xd7;
    *(uint8_t*)0x7fff001fee16 = 0x7c;
    *(uint8_t*)0x7fff001fee15 = 0x74;
    *(uint8_t*)0x7fff001fee14 = 0x59;
    *(uint8_t*)0x7fff001fee13 = 0x89;
    *(uint8_t*)0x7fff001fee12 = 0x29;
    *(uint8_t*)0x7fff001fee11 = 0xbe;
    *(uint64_t*)0x7fff001fee10 = v8519;

    // 0x141b6d777: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8603;

    // 0x141b6d790: and edi, 0x9dfa0
    *(bytes<0>*)<sym> = t606;

    // 0x141b6d798: cmp r11, rcx
    *(bytes<0>*)<sym> = t607;

    // 0x141b6d79e: or ebx, edi
    *(bytes<0>*)<sym> = t608;

    // 0x141b6d7a0: cmp rcx, rax
    *(bytes<0>*)<sym> = t609;

    // 0x141b6d7a3: adc edx, 0
    *(bytes<0>*)<sym> = t610;

    // 0x141b6d7a6: sub edx, ebx
    *(bytes<0>*)<sym> = t611;

    // 0x141b6d7a8: add edx, 0x4efd0
    *(bytes<0>*)<sym> = t612;

    // 0x141b6d7fb: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8806;

    // 0x141b6d850: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8917;

    // 0x141b6d868: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8949;

    // 0x141b6d875: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v8976;

    // 0x141b6d8ca: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9065;

    // 0x141b6d8db: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8507;

    // 0x141b6d933: and edx, ecx
    *(bytes<0>*)<sym> = t613;

    // 0x141b6d949: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t614;
    *(uint8_t*)0x7fff001fed36 = t615;
    *(uint8_t*)0x7fff001fed35 = t616;
    *(uint8_t*)0x7fff001fed34 = t617;
    *(uint8_t*)0x7fff001fed33 = t618;
    *(uint8_t*)0x7fff001fed32 = t619;
    *(uint8_t*)0x7fff001fed31 = t620;
    *(uint64_t*)0x7fff001fed30 = v9222;

    // 0x141b6da03: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x17;
    *(uint8_t*)0x7fff001fedc6 = 0x41;
    *(uint8_t*)0x7fff001fedc5 = 0x21;
    *(uint8_t*)0x7fff001fedc4 = 0x8d;
    *(uint8_t*)0x7fff001fedc3 = 0x66;
    *(uint8_t*)0x7fff001fedc2 = 0x4e;
    *(uint8_t*)0x7fff001fedc1 = 0x34;
    *(uint64_t*)0x7fff001fedc0 = v9421;

    // 0x141b6da54: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x1e01000;

    // 0x141b6da78: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x1c0007f;

    // 0x141b6da85: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0xd7;
    *(uint8_t*)0x7fff001fee46 = 0x7c;
    *(uint8_t*)0x7fff001fee45 = 0x74;
    *(uint8_t*)0x7fff001fee44 = 0x59;
    *(uint8_t*)0x7fff001fee43 = 0x89;
    *(uint8_t*)0x7fff001fee42 = 0x29;
    *(uint8_t*)0x7fff001fee41 = 0xbe;
    *(uint64_t*)0x7fff001fee40 = v9612;

    // 0x141b6da89: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t621;
    *(uint8_t*)0x7fff001fee4e = t622;
    *(uint8_t*)0x7fff001fee4d = t623;
    *(uint8_t*)0x7fff001fee4c = t624;
    *(uint8_t*)0x7fff001fee4b = t625;
    *(uint8_t*)0x7fff001fee4a = t626;
    *(uint8_t*)0x7fff001fee49 = t627;
    *(uint64_t*)0x7fff001fee48 = v8848;

    // 0x141b6da95: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v9636;

    // 0x141b6da9a: mov qword ptr [r12 + 0x48], r13
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9143;

    // 0x141b6da9f: mov qword ptr [r12 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t628;
    *(uint8_t*)0x7fff001fee96 = t629;
    *(uint8_t*)0x7fff001fee95 = t630;
    *(uint8_t*)0x7fff001fee94 = t631;
    *(uint8_t*)0x7fff001fee93 = t632;
    *(uint8_t*)0x7fff001fee92 = t633;
    *(uint8_t*)0x7fff001fee91 = t634;
    *(uint64_t*)0x7fff001fee90 = v9244;

    // 0x141b6daa4: mov qword ptr [r12 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t635;
    *(uint8_t*)0x7fff001feece = t636;
    *(uint8_t*)0x7fff001feecd = t637;
    *(uint8_t*)0x7fff001feecc = t638;
    *(uint8_t*)0x7fff001feecb = t639;
    *(uint8_t*)0x7fff001feeca = t640;
    *(uint8_t*)0x7fff001feec9 = t641;
    *(uint64_t*)0x7fff001feec8 = v9295;

    // 0x141b6dab2: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x3fff81;

    // 0x141b6daf7: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9765;

    // 0x141b6db45: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v9841;

    // 0x141b6dbd7: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x70;
    *(uint8_t*)0x7fff001fef36 = 0x17;
    *(uint8_t*)0x7fff001fef35 = 0xc0;
    *(uint8_t*)0x7fff001fef34 = 0xab;
    *(uint8_t*)0x7fff001fef33 = 0xa;
    *(uint8_t*)0x7fff001fef32 = 0xd7;
    *(uint8_t*)0x7fff001fef31 = 0x59;
    *(uint64_t*)0x7fff001fef30 = v10006;

    // 0x141b6dc1b: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t642;
    *(uint8_t*)0x7fff001fef3e = t643;
    *(uint8_t*)0x7fff001fef3d = t644;
    *(uint8_t*)0x7fff001fef3c = t645;
    *(uint8_t*)0x7fff001fef3b = t646;
    *(uint8_t*)0x7fff001fef3a = t647;
    *(uint8_t*)0x7fff001fef39 = t648;
    *(uint64_t*)0x7fff001fef38 = v10068;

    // 0x141b6dc74: xor edi, r8d
    *(bytes<0>*)<sym> = t649;

    // 0x141b6dc99: imul esi, edi
    *(bytes<0>*)<sym> = t650;

    // 0x141b6dc9c: xor r10d, r9d
    *(bytes<0>*)<sym> = t651;

    // 0x141b6dc9f: imul r8d, r10d
    *(bytes<0>*)<sym> = t652;

    // 0x141b6dca3: xor r8d, esi
    *(bytes<0>*)<sym> = t653;

    // 0x141b6dcae: movzx esi, r8b
    *(bytes<0>*)<sym> = t654;
    *(bytes<0>*)<sym> = t655;

    // 0x141b6dd44: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t656;
    *(uint8_t*)0x7fff001fef66 = t657;
    *(uint8_t*)0x7fff001fef65 = t658;
    *(uint8_t*)0x7fff001fef64 = t659;
    *(uint8_t*)0x7fff001fef63 = t660;
    *(uint8_t*)0x7fff001fef62 = t661;
    *(uint8_t*)0x7fff001fef61 = t662;
    *(uint64_t*)0x7fff001fef60 = v10435;

    // 0x141b6dd6c: movzx ecx, cl
    *(bytes<0>*)<sym> = t663;
    *(bytes<0>*)<sym> = t664;

    // 0x141b6ddb6: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v10551;

    // 0x141b6ddbe: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v10559;

    // 0x141b6de57: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x1;
    *(uint8_t*)0x7fff001fefb3 = 0x40;
    *(uint8_t*)0x7fff001fefb2 = 0x31;
    *(uint8_t*)0x7fff001fefb1 = 0x26;
    *(uint64_t*)0x7fff001fefb0 = v10750;

    // 0x141b6dedc: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xea;
    *(uint8_t*)0x7fff001fefde = 0xa8;
    *(uint8_t*)0x7fff001fefdd = 0xe;
    *(uint8_t*)0x7fff001fefdc = 0x90;
    *(uint8_t*)0x7fff001fefdb = 0xb9;
    *(uint8_t*)0x7fff001fefda = 0xb6;
    *(uint8_t*)0x7fff001fefd9 = 0xdc;
    *(uint64_t*)0x7fff001fefd8 = v10883;

    // 0x141b6def8: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t665;
    *(uint8_t*)0x7fff001fefe6 = t666;
    *(uint8_t*)0x7fff001fefe5 = t667;
    *(uint8_t*)0x7fff001fefe4 = t668;
    *(uint8_t*)0x7fff001fefe3 = t669;
    *(uint8_t*)0x7fff001fefe2 = t670;
    *(uint8_t*)0x7fff001fefe1 = t671;
    *(uint64_t*)0x7fff001fefe0 = v10912;

    // 0x14039975a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x97;
    *(uint64_t*)0x7fff001fee38 = 0x14039975f;

    // 0x140399767: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x97;
    *(uint64_t*)0x7fff001feff8 = 0x14039976b;

    // 0x7017c0ab0ad76b4e: add byte ptr [rax], al
    *(uint8_t*)0x7017c0ab0ad7591a = 0xbe;
```
