# Devirtualized pseudocode — chain driver_14045c8da

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045c8da` |
| seed | `0x49f36313948a934e` |
| insns_emulated | `4000` |
| expected_insns | `1288` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x540a93c084095f0c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1218 |
| raw mem_writes | 6657 |
| stmts after lifting | 2725 |
| constant-only writes before fold | 1542 |
| constant-only writes after fold  | 1542 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 855 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x540a93c084094a9a
   rcx = 0x86bfd8adfb17d631
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x540a93c084095f0e
```

## CSE common sub-expressions

```
    t1 = (v2925 & v2912)
    t2 = (v2927 + v2927)
    t3 = (v2792 + v2912)
    t4 = (v2942 - v2934)
    t5 = (v2944 & v2954)
    t6 = (v2963 >> 0x2a)
    t7 = (v2972 >> 0x29)
    t8 = zext<?>(v2981)
    t9 = (v2946 & v2954)
   t10 = concat(0x0, (((~(v3005) & ~(v3009)) == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v3013)
   t12 = zext<?>(v3029)
   t13 = zext<?>(v3038)
   t14 = zext<?>(v3047)
   t15 = (v3048 << 0x2a)
   t16 = (v3056 | v2989)
   t17 = (v4832 >> 0x28)
   t18 = (v4830 + v4841)
   t19 = (v4843 & v4851)
   t20 = zext<?>(v4868)
   t21 = (v4869 << 0x28)
   t22 = (v4853 - v4428)
   t23 = (v4884 + v4877)
   t24 = (v4892 - v4826)
   t25 = (v4914 + v4910)
   t26 = (v4976 - v4910)
   t27 = (v4992 + v4984)
   t28 = (v6548 ^ v6544)
   t29 = (v6550 * v6544)
   t30 = (v6561 >> 0x3c)
   t31 = (v6570 >> 0x20)
   t32 = (v6572 >> (zext<64>(extract<7:0>(v6563)) & 0x3f))
   t33 = (v6579 ^ v6557)
   t34 = (v6596 * v6544)
   t35 = (v6609 ^ v6607)
   t36 = (v6611 * v6607)
   t37 = (v6622 >> 0x3c)
   t38 = (v6631 >> 0x20)
   t39 = (v6633 >> (zext<64>(extract<7:0>(v6624)) & 0x3f))
   t40 = (v6640 ^ v6618)
   t41 = (v6647 * v6607)
   t42 = (v6603 ^ v6654)
   t43 = (v6753 ^ v6751)
   t44 = (v6755 * v6751)
   t45 = (v6766 >> 0x3c)
   t46 = (v6775 >> 0x20)
   t47 = (v6777 >> (zext<64>(extract<7:0>(v6768)) & 0x3f))
   t48 = (v6784 ^ v6762)
   t49 = (v6791 * v6751)
   t50 = (v6798 ^ v6654)
   t51 = concat(0x0, ((v6817 == 1) ? 0x1 : 0x0))
   t52 = (v6827 ^ v6825)
   t53 = (v6829 * v6825)
   t54 = (v6840 >> 0x3c)
   t55 = (v6849 >> 0x20)
   t56 = (v6851 >> (zext<64>(extract<7:0>(v6842)) & 0x3f))
   t57 = (v6858 ^ v6836)
   t58 = (v6865 * v6825)
   t59 = (v6872 ^ v6654)
   t60 = concat(0x0, ((v6891 == 1) ? 0x1 : 0x0))
   t61 = (v6901 ^ v6899)
   t62 = (v6903 * v6899)
   t63 = (v6914 >> 0x3c)
   t64 = (v6923 >> 0x20)
   t65 = (v6925 >> (zext<64>(extract<7:0>(v6916)) & 0x3f))
   t66 = (v6932 ^ v6910)
   t67 = (v6939 * v6899)
   t68 = (v6946 ^ v6654)
   t69 = (v6968 - v6411)
   t70 = (v6970 - v6524)
   t71 = (v6978 - v6678)
   t72 = (v6986 - v6726)
   t73 = (v7002 + v6994)
   t74 = concat(0x0, (((v6817 == 1) ? 0x1 : 0x0) & ((v6745 == 1) ? 0x1 : 0x0)))
   t75 = concat(0x0, ((((v6817 == 1) ? 0x1 : 0x0) & ((v6745 == 1) ? 0x1 : 0x0)) & ((v6891 == 1) ? 0x1 : 0x0)))
   t76 = zext<?>(v7053)
   t77 = zext<?>(v7056)
   t78 = (v7004 * v7057)
   t79 = (v7030 + v7064)
   t80 = (v7098 & v7100)
   t81 = (v7102 + v7102)
   t82 = (v7117 + v7100)
   t83 = (v7119 - v7109)
   t84 = (v7137 * v7139)
   t85 = (v7141 - v7145)
   t86 = (v7179 & v7181)
   t87 = (v7127 & v7181)
   t88 = (v7197 >> 0x28)
   t89 = (v7100 >> 0x27)
   t90 = zext<?>(v7213)
   t91 = zext<?>(v7229)
   t92 = (v7129 & v7181)
   t93 = zext<?>(v7253)
   t94 = zext<?>(v7262)
   t95 = (v7263 << 0x28)
   t96 = (v7175 + v7145)
   t97 = (v7238 - v7278)
   t98 = (v7286 + v7271)
   t99 = (v7302 + v7278)
  t100 = (v7431 - v7306)
  t101 = (v7057 | v6713)
  t102 = (v7732 - v7306)
  t103 = (v7756 - v7764)
  t104 = (v7764 + v7306)
  t105 = (v7766 * v7456)
  t106 = (v7774 + v7782)
  t107 = (v7838 - v7840)
  t108 = (v7842 * v7456)
  t109 = (v7850 + v7840)
  t110 = concat(extract<63:8>(v7794), 0x1)
  t111 = concat(extract<63:8>(v7896), 0x0)
  t112 = (v7456 | v7960)
  t113 = (v7971 | v7978)
  t114 = (v7987 * v7980)
  t115 = (v7989 + v7875)
  t116 = (v8012 - v8014)
  t117 = (v8016 * v7980)
  t118 = (v8024 + v8014)
  t119 = (v8047 - v8049)
  t120 = (v8051 * v7980)
  t121 = (v8059 + v8049)
  t122 = (v8084 * v7980)
  t123 = (v8088 + v4459)
  t124 = concat(extract<63:8>(v8092), ((v6891 == 1) ? 0x1 : 0x0))
  t125 = concat(extract<63:8>(v8092), (((v6891 == 1) ? 0x1 : 0x0) & ((v6745 == 1) ? 0x1 : 0x0)))
  t126 = concat(extract<63:8>(v8092), ((((v6891 == 1) ? 0x1 : 0x0) & ((v6745 == 1) ? 0x1 : 0x0)) & ((v6817 == 1) ? 0x1 : 0x0)))
  t127 = zext<?>(v8154)
  t128 = zext<?>(v8159)
  t129 = zext<?>(v8185)
  t130 = zext<?>(v8214)
  t131 = (v8129 * v8215)
  t132 = (v8215 * v8117)
  t133 = extract<127:64>((zext<?>(v8215) * 0x81542a962de7b31c))
  t134 = (v8227 + v8222)
  t135 = (v8226 + v8113)
  t136 = (v8231 + zext<?>(v8241))
  t137 = (v8374 - v8404)
  t138 = (v8414 * v8422)
  t139 = (v8424 + v8404)
  t140 = (v8447 * v3226)
  t141 = (v8471 - v8478)
  t142 = (v8488 + v8480)
  t143 = (v8465 + v8498)
  t144 = -(v8502)
  t145 = (v8526 - v8478)
  t146 = (v8533 - v8498)
  t147 = (v8541 - v8518)
  t148 = (v8557 + v8549)
  t149 = (v8498 + v8478)
  t150 = (v8567 + v8518)
  t151 = (v8559 * v8422)
  t152 = (v8575 + v8583)
  t153 = (v8606 - v8608)
  t154 = (v8610 * v7980)
  t155 = (v8618 + v8608)
  t156 = (v8698 * v3369)
  t157 = (v8700 - v8704)
  t158 = (v8762 - v8756)
  t159 = (v8778 * v8786)
  t160 = (v8788 + v8770)
  t161 = (v8811 - v8813)
  t162 = (v8815 * v7980)
  t163 = (v8823 + v8813)
  t164 = (v8846 - v8848)
  t165 = (v8850 * v7980)
  t166 = (v8858 + v8848)
  t167 = (v8881 - v8883)
  t168 = (v8885 * v7980)
  t169 = (v8893 + v8883)
  t170 = (v8714 + v8704)
  t171 = -(v8916)
  t172 = (v8938 - v8916)
  t173 = (v8940 - v8934)
  t174 = (v8924 - v8934)
  t175 = (v8960 - v8956)
  t176 = (v8968 * v8786)
  t177 = (v8934 + v8916)
  t178 = (v8980 + v8956)
  t179 = (v8988 + v8976)
  t180 = (v9047 - v9035)
  t181 = (v9049 - v9057)
  t182 = (v9071 + v9063)
  t183 = (v9073 * v9107)
  t184 = (v9099 + v9109)
  t185 = (v9299 * v9107)
  t186 = (v9343 + v9307)
  t187 = (v9351 + v7079)
  t188 = (v9367 + v9359)
  t189 = zext<?>(v9433)
  t190 = (v9546 * v9544)
  t191 = (v9552 >> 0x20)
  t192 = (v9561 >> 0x3c)
  t193 = (v9554 >> (zext<64>(extract<7:0>(v9563)) & 0x3f))
  t194 = (v9570 ^ v9548)
  t195 = (v9579 * v9544)
  t196 = (v9586 ^ v9462)
  t197 = (v9542 << 0x1a)
  t198 = (v9597 | v9436)
  t199 = (v9624 * v9590)
  t200 = (v9630 ^ v9462)
  t201 = (v9632 ^ v9626)
  t202 = (v9590 * v9577)
  t203 = (v9650 - v9646)
  t204 = extract<63:56>(v2048)
  t205 = extract<55:48>(v2048)
  t206 = extract<47:40>(v2048)
  t207 = extract<39:32>(v2048)
  t208 = extract<31:24>(v2048)
  t209 = extract<23:16>(v2048)
  t210 = extract<15:8>(v2048)
  t211 = extract<63:56>(v2050)
  t212 = extract<55:48>(v2050)
  t213 = extract<47:40>(v2050)
  t214 = extract<39:32>(v2050)
  t215 = extract<31:24>(v2050)
  t216 = extract<23:16>(v2050)
  t217 = extract<15:8>(v2050)
  t218 = extract<63:56>(v2054)
  t219 = extract<55:48>(v2054)
  t220 = extract<47:40>(v2054)
  t221 = extract<39:32>(v2054)
  t222 = extract<31:24>(v2054)
  t223 = extract<23:16>(v2054)
  t224 = extract<15:8>(v2054)
  t225 = extract<63:56>(v2058)
  t226 = extract<55:48>(v2058)
  t227 = extract<47:40>(v2058)
  t228 = extract<39:32>(v2058)
  t229 = extract<31:24>(v2058)
  t230 = extract<23:16>(v2058)
  t231 = extract<15:8>(v2058)
  t232 = extract<63:56>(v2056)
  t233 = extract<55:48>(v2056)
  t234 = extract<47:40>(v2056)
  t235 = extract<39:32>(v2056)
  t236 = extract<31:24>(v2056)
  t237 = extract<23:16>(v2056)
  t238 = extract<15:8>(v2056)
  t239 = extract<63:56>(v2051)
  t240 = extract<55:48>(v2051)
  t241 = extract<47:40>(v2051)
  t242 = extract<39:32>(v2051)
  t243 = extract<31:24>(v2051)
  t244 = extract<23:16>(v2051)
  t245 = extract<15:8>(v2051)
  t246 = extract<63:56>(v2053)
  t247 = extract<55:48>(v2053)
  t248 = extract<47:40>(v2053)
  t249 = extract<39:32>(v2053)
  t250 = extract<31:24>(v2053)
  t251 = extract<23:16>(v2053)
  t252 = extract<15:8>(v2053)
  t253 = extract<63:56>(v2055)
  t254 = extract<55:48>(v2055)
  t255 = extract<47:40>(v2055)
  t256 = extract<39:32>(v2055)
  t257 = extract<31:24>(v2055)
  t258 = extract<23:16>(v2055)
  t259 = extract<15:8>(v2055)
  t260 = extract<63:56>(v2057)
  t261 = extract<55:48>(v2057)
  t262 = extract<47:40>(v2057)
  t263 = extract<39:32>(v2057)
  t264 = extract<31:24>(v2057)
  t265 = extract<23:16>(v2057)
  t266 = extract<15:8>(v2057)
  t267 = extract<63:56>(v2403)
  t268 = extract<55:48>(v2403)
  t269 = extract<47:40>(v2403)
  t270 = extract<39:32>(v2403)
  t271 = extract<31:24>(v2403)
  t272 = extract<23:16>(v2403)
  t273 = extract<15:8>(v2403)
  t274 = extract<63:56>(v2059)
  t275 = extract<55:48>(v2059)
  t276 = extract<47:40>(v2059)
  t277 = extract<39:32>(v2059)
  t278 = extract<31:24>(v2059)
  t279 = extract<23:16>(v2059)
  t280 = extract<15:8>(v2059)
  t281 = extract<63:56>(v2049)
  t282 = extract<55:48>(v2049)
  t283 = extract<47:40>(v2049)
  t284 = extract<39:32>(v2049)
  t285 = extract<31:24>(v2049)
  t286 = extract<23:16>(v2049)
  t287 = extract<15:8>(v2049)
  t288 = extract<63:56>(v2792)
  t289 = extract<55:48>(v2792)
  t290 = extract<47:40>(v2792)
  t291 = extract<39:32>(v2792)
  t292 = extract<31:24>(v2792)
  t293 = extract<23:16>(v2792)
  t294 = extract<15:8>(v2792)
  t295 = (extract<31:0>(v2974) & 0x261f5e)
  t296 = (v2989 - v2956)
  t297 = (extract<31:0>(v3011) | v2981)
  t298 = (v2956 - v2912)
  t299 = (extract<31:0>(v2965) + zext<?>(v3023))
  t300 = (v3029 - v3013)
  t301 = (v3038 + 0x330faf)
  t302 = extract<63:56>(v3063)
  t303 = extract<55:48>(v3063)
  t304 = extract<47:40>(v3063)
  t305 = extract<39:32>(v3063)
  t306 = extract<31:24>(v3063)
  t307 = extract<23:16>(v3063)
  t308 = extract<15:8>(v3063)
  t309 = extract<63:56>(v3187)
  t310 = extract<55:48>(v3187)
  t311 = extract<47:40>(v3187)
  t312 = extract<39:32>(v3187)
  t313 = extract<31:24>(v3187)
  t314 = extract<23:16>(v3187)
  t315 = extract<15:8>(v3187)
  t316 = extract<63:56>(v3200)
  t317 = extract<55:48>(v3200)
  t318 = extract<47:40>(v3200)
  t319 = extract<39:32>(v3200)
  t320 = extract<31:24>(v3200)
  t321 = extract<23:16>(v3200)
  t322 = extract<15:8>(v3200)
  t323 = extract<63:56>(v3226)
  t324 = extract<55:48>(v3226)
  t325 = extract<47:40>(v3226)
  t326 = extract<39:32>(v3226)
  t327 = extract<31:24>(v3226)
  t328 = extract<23:16>(v3226)
  t329 = extract<15:8>(v3226)
  t330 = extract<63:56>(v3278)
  t331 = extract<55:48>(v3278)
  t332 = extract<47:40>(v3278)
  t333 = extract<39:32>(v3278)
  t334 = extract<31:24>(v3278)
  t335 = extract<23:16>(v3278)
  t336 = extract<15:8>(v3278)
  t337 = extract<63:56>(v3304)
  t338 = extract<55:48>(v3304)
  t339 = extract<47:40>(v3304)
  t340 = extract<39:32>(v3304)
  t341 = extract<31:24>(v3304)
  t342 = extract<23:16>(v3304)
  t343 = extract<15:8>(v3304)
  t344 = extract<63:56>(v3317)
  t345 = extract<55:48>(v3317)
  t346 = extract<47:40>(v3317)
  t347 = extract<39:32>(v3317)
  t348 = extract<31:24>(v3317)
  t349 = extract<23:16>(v3317)
  t350 = extract<15:8>(v3317)
  t351 = extract<63:56>(v3330)
  t352 = extract<55:48>(v3330)
  t353 = extract<47:40>(v3330)
  t354 = extract<39:32>(v3330)
  t355 = extract<31:24>(v3330)
  t356 = extract<23:16>(v3330)
  t357 = extract<15:8>(v3330)
  t358 = extract<63:56>(v3343)
  t359 = extract<55:48>(v3343)
  t360 = extract<47:40>(v3343)
  t361 = extract<39:32>(v3343)
  t362 = extract<31:24>(v3343)
  t363 = extract<23:16>(v3343)
  t364 = extract<15:8>(v3343)
  t365 = extract<63:56>(v3356)
  t366 = extract<55:48>(v3356)
  t367 = extract<47:40>(v3356)
  t368 = extract<39:32>(v3356)
  t369 = extract<31:24>(v3356)
  t370 = extract<23:16>(v3356)
  t371 = extract<15:8>(v3356)
  t372 = extract<63:56>(v3369)
  t373 = extract<55:48>(v3369)
  t374 = extract<47:40>(v3369)
  t375 = extract<39:32>(v3369)
  t376 = extract<31:24>(v3369)
  t377 = extract<23:16>(v3369)
  t378 = extract<15:8>(v3369)
  t379 = extract<63:56>(v3070)
  t380 = extract<55:48>(v3070)
  t381 = extract<47:40>(v3070)
  t382 = extract<39:32>(v3070)
  t383 = extract<31:24>(v3070)
  t384 = extract<23:16>(v3070)
  t385 = extract<15:8>(v3070)
  t386 = (v4853 - v4841)
  t387 = (extract<31:0>(v4834) + zext<?>(v4862))
  t388 = (v6730 - v6737)
  t389 = ((v6745 == 1) ? 0x1 : 0x0)
  t390 = (v6802 - v6809)
  t391 = ((v6817 == 1) ? 0x1 : 0x0)
  t392 = (v6876 - v6883)
  t393 = ((v6891 == 1) ? 0x1 : 0x0)
  t394 = extract<63:56>(v6950)
  t395 = extract<55:48>(v6950)
  t396 = extract<47:40>(v6950)
  t397 = extract<39:32>(v6950)
  t398 = extract<31:24>(v6950)
  t399 = extract<23:16>(v6950)
  t400 = extract<15:8>(v6950)
  t401 = ((((v6817 == 1) ? 0x1 : 0x0) & ((v6745 == 1) ? 0x1 : 0x0)) & ((v6891 == 1) ? 0x1 : 0x0))
  t402 = zext<?>(v7052)
  t403 = (v7053 & 0x1)
  t404 = extract<63:56>(v7057)
  t405 = extract<55:48>(v7057)
  t406 = extract<47:40>(v7057)
  t407 = extract<39:32>(v7057)
  t408 = extract<31:24>(v7056)
  t409 = extract<23:16>(v7056)
  t410 = extract<15:8>(v7056)
  t411 = extract<63:56>(v7079)
  t412 = extract<55:48>(v7079)
  t413 = extract<47:40>(v7079)
  t414 = extract<39:32>(v7079)
  t415 = extract<31:24>(v7079)
  t416 = extract<23:16>(v7079)
  t417 = extract<15:8>(v7079)
  t418 = (extract<31:0>(v7206) & 0x3d763d)
  t419 = (v7190 - v7183)
  t420 = (extract<31:0>(v7199) + zext<?>(v7223))
  t421 = (v7190 - v7238)
  t422 = (v7229 - (v7213 + zext<?>(v7247)))
  t423 = (v7253 + 0xff9ebb1e)
  t424 = extract<63:56>(v7441)
  t425 = extract<55:48>(v7441)
  t426 = extract<47:40>(v7441)
  t427 = extract<39:32>(v7441)
  t428 = extract<31:24>(v7441)
  t429 = extract<23:16>(v7441)
  t430 = extract<15:8>(v7441)
  t431 = extract<63:56>(v7456)
  t432 = extract<55:48>(v7456)
  t433 = extract<47:40>(v7456)
  t434 = extract<39:32>(v7456)
  t435 = extract<31:24>(v7456)
  t436 = extract<23:16>(v7456)
  t437 = extract<15:8>(v7456)
  t438 = extract<63:56>(v7896)
  t439 = extract<55:48>(v7896)
  t440 = extract<47:40>(v7896)
  t441 = extract<39:32>(v7896)
  t442 = extract<31:24>(v7896)
  t443 = extract<23:16>(v7896)
  t444 = extract<15:8>(v7896)
  t445 = extract<63:56>(v7794)
  t446 = extract<55:48>(v7794)
  t447 = extract<47:40>(v7794)
  t448 = extract<39:32>(v7794)
  t449 = extract<31:24>(v7794)
  t450 = extract<23:16>(v7794)
  t451 = extract<15:8>(v7794)
  t452 = extract<63:56>(v7865)
  t453 = extract<55:48>(v7865)
  t454 = extract<47:40>(v7865)
  t455 = extract<39:32>(v7865)
  t456 = extract<31:24>(v7865)
  t457 = extract<23:16>(v7865)
  t458 = extract<15:8>(v7865)
  t459 = extract<63:56>(v7993)
  t460 = extract<55:48>(v7993)
  t461 = extract<47:40>(v7993)
  t462 = extract<39:32>(v7993)
  t463 = extract<31:24>(v7993)
  t464 = extract<23:16>(v7993)
  t465 = extract<15:8>(v7993)
  t466 = extract<63:56>(v8028)
  t467 = extract<55:48>(v8028)
  t468 = extract<47:40>(v8028)
  t469 = extract<39:32>(v8028)
  t470 = extract<31:24>(v8028)
  t471 = extract<23:16>(v8028)
  t472 = extract<15:8>(v8028)
  t473 = extract<63:56>(v8063)
  t474 = extract<55:48>(v8063)
  t475 = extract<47:40>(v8063)
  t476 = extract<39:32>(v8063)
  t477 = extract<31:24>(v8063)
  t478 = extract<23:16>(v8063)
  t479 = extract<15:8>(v8063)
  t480 = extract<63:56>(v8092)
  t481 = extract<55:48>(v8092)
  t482 = extract<47:40>(v8092)
  t483 = extract<39:32>(v8092)
  t484 = extract<31:24>(v8092)
  t485 = extract<23:16>(v8092)
  t486 = extract<15:8>(v8092)
  t487 = ((((v6891 == 1) ? 0x1 : 0x0) & ((v6745 == 1) ? 0x1 : 0x0)) & ((v6817 == 1) ? 0x1 : 0x0))
  t488 = zext<?>(v8153)
  t489 = (v8154 & 0x1)
  t490 = (v8159 | 0x1)
  t491 = (v8185 | 0x1)
  t492 = extract<63:56>(v8247)
  t493 = extract<55:48>(v8247)
  t494 = extract<47:40>(v8247)
  t495 = extract<39:32>(v8247)
  t496 = extract<31:24>(v8247)
  t497 = extract<23:16>(v8247)
  t498 = extract<15:8>(v8247)
  t499 = extract<63:56>(v8239)
  t500 = extract<55:48>(v8239)
  t501 = extract<47:40>(v8239)
  t502 = extract<39:32>(v8239)
  t503 = extract<31:24>(v8239)
  t504 = extract<23:16>(v8239)
  t505 = extract<15:8>(v8239)
  t506 = extract<63:56>(v8428)
  t507 = extract<55:48>(v8428)
  t508 = extract<47:40>(v8428)
  t509 = extract<39:32>(v8428)
  t510 = extract<31:24>(v8428)
  t511 = extract<23:16>(v8428)
  t512 = extract<15:8>(v8428)
  t513 = extract<63:56>(v8587)
  t514 = extract<55:48>(v8587)
  t515 = extract<47:40>(v8587)
  t516 = extract<39:32>(v8587)
  t517 = extract<31:24>(v8587)
  t518 = extract<23:16>(v8587)
  t519 = extract<15:8>(v8587)
  t520 = extract<63:56>(v8622)
  t521 = extract<55:48>(v8622)
  t522 = extract<47:40>(v8622)
  t523 = extract<39:32>(v8622)
  t524 = extract<31:24>(v8622)
  t525 = extract<23:16>(v8622)
  t526 = extract<15:8>(v8622)
  t527 = extract<63:56>(v8792)
  t528 = extract<55:48>(v8792)
  t529 = extract<47:40>(v8792)
  t530 = extract<39:32>(v8792)
  t531 = extract<31:24>(v8792)
  t532 = extract<23:16>(v8792)
  t533 = extract<15:8>(v8792)
  t534 = extract<63:56>(v8827)
  t535 = extract<55:48>(v8827)
  t536 = extract<47:40>(v8827)
  t537 = extract<39:32>(v8827)
  t538 = extract<31:24>(v8827)
  t539 = extract<23:16>(v8827)
  t540 = extract<15:8>(v8827)
  t541 = extract<63:56>(v8862)
  t542 = extract<55:48>(v8862)
  t543 = extract<47:40>(v8862)
  t544 = extract<39:32>(v8862)
  t545 = extract<31:24>(v8862)
  t546 = extract<23:16>(v8862)
  t547 = extract<15:8>(v8862)
  t548 = extract<63:56>(v8897)
  t549 = extract<55:48>(v8897)
  t550 = extract<47:40>(v8897)
  t551 = extract<39:32>(v8897)
  t552 = extract<31:24>(v8897)
  t553 = extract<23:16>(v8897)
  t554 = extract<15:8>(v8897)
  t555 = extract<63:56>(v8996)
  t556 = extract<55:48>(v8996)
  t557 = extract<47:40>(v8996)
  t558 = extract<39:32>(v8996)
  t559 = extract<31:24>(v8996)
  t560 = extract<23:16>(v8996)
  t561 = extract<15:8>(v8996)
  t562 = extract<63:56>(v9113)
  t563 = extract<55:48>(v9113)
  t564 = extract<47:40>(v9113)
  t565 = extract<39:32>(v9113)
  t566 = extract<31:24>(v9113)
  t567 = extract<23:16>(v9113)
  t568 = extract<15:8>(v9113)
  t569 = concat(v8256, v8257, v8258, v8259, v8260, v8261, v8262, v8263, v8267, v8268, v8269, v8270, v8271, v8272, v8273, v8274)
  t570 = extract<63:56>(v9417)
  t571 = extract<55:48>(v9417)
  t572 = extract<47:40>(v9417)
  t573 = extract<39:32>(v9417)
  t574 = extract<31:24>(v9417)
  t575 = extract<23:16>(v9417)
  t576 = extract<15:8>(v9417)
  t577 = extract<63:56>(v9425)
  t578 = extract<55:48>(v9425)
  t579 = extract<47:40>(v9425)
  t580 = extract<39:32>(v9425)
  t581 = extract<31:24>(v9425)
  t582 = extract<23:16>(v9425)
  t583 = extract<15:8>(v9425)
  t584 = extract<63:56>(v9458)
  t585 = extract<55:48>(v9458)
  t586 = extract<47:40>(v9458)
  t587 = extract<39:32>(v9458)
  t588 = extract<31:24>(v9458)
  t589 = extract<23:16>(v9458)
  t590 = extract<15:8>(v9458)
  t591 = extract<63:56>(v9456)
  t592 = extract<55:48>(v9456)
  t593 = extract<47:40>(v9456)
  t594 = extract<39:32>(v9456)
  t595 = extract<31:24>(v9456)
  t596 = extract<23:16>(v9456)
  t597 = extract<15:8>(v9456)
  t598 = extract<63:56>(v9604)
  t599 = extract<55:48>(v9604)
  t600 = extract<47:40>(v9604)
  t601 = extract<39:32>(v9604)
  t602 = extract<31:24>(v9604)
  t603 = extract<23:16>(v9604)
  t604 = extract<15:8>(v9604)
  t605 = extract<7:0>(v9652)
  t606 = (0x2 * extract<7:0>(v9652))
  t607 = (0x3 * extract<7:0>(v9652))
  t608 = (0x4 * extract<7:0>(v9652))
  t609 = (0x5 * extract<7:0>(v9652))
  t610 = (0x6 * extract<7:0>(v9652))
  t611 = (0x7 * extract<7:0>(v9652))
  t612 = (0x8 * extract<7:0>(v9652))
  t613 = (0x9 * extract<7:0>(v9652))
  t614 = (0xa * extract<7:0>(v9652))
  t615 = (0xb * extract<7:0>(v9652))
  t616 = (0xc * extract<7:0>(v9652))
  t617 = (0xd * extract<7:0>(v9652))
  t618 = (0xe * extract<7:0>(v9652))
  t619 = (0xf * extract<7:0>(v9652))
  t620 = (0x10 * extract<7:0>(v9652))
  t621 = (0x11 * extract<7:0>(v9652))
  t622 = (0x12 * extract<7:0>(v9652))
  t623 = (0x13 * extract<7:0>(v9652))
  t624 = (0x14 * extract<7:0>(v9652))
  t625 = (0x15 * extract<7:0>(v9652))
  t626 = (0x16 * extract<7:0>(v9652))
  t627 = (0x17 * extract<7:0>(v9652))
  t628 = (0x18 * extract<7:0>(v9652))
  t629 = (0x19 * extract<7:0>(v9652))
  t630 = (0x1a * extract<7:0>(v9652))
  t631 = (0x1b * extract<7:0>(v9652))
  t632 = (0x1c * extract<7:0>(v9652))
  t633 = (0x1d * extract<7:0>(v9652))
  t634 = (0x1e * extract<7:0>(v9652))
  t635 = (0x1f * extract<7:0>(v9652))
  t636 = (0x20 * extract<7:0>(v9652))
  t637 = (0x21 * extract<7:0>(v9652))
  t638 = (0x22 * extract<7:0>(v9652))
  t639 = (0x23 * extract<7:0>(v9652))
  t640 = (0x24 * extract<7:0>(v9652))
  t641 = (0x25 * extract<7:0>(v9652))
  t642 = (0x26 * extract<7:0>(v9652))
  t643 = (0x27 * extract<7:0>(v9652))
  t644 = (0x28 * extract<7:0>(v9652))
  t645 = (0x29 * extract<7:0>(v9652))
  t646 = (0x2a * extract<7:0>(v9652))
  t647 = (0x2b * extract<7:0>(v9652))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14008f9db: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14229ceed: mov rbp, rsp
    rbp = v2770;

    // 0x14229cef7: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x14229ceff: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14229cf3f: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14229cf4e: mov rax, r13
    rax = v2864;

    // 0x14229cf61: imul rcx, rdx
    rcx = v2884;

    // 0x14229cf7c: mov rsi, r11
    rsi = v2792;

    // 0x14229cf7f: and rsi, rcx
    rsi = t1;

    // 0x14229cf82: add rsi, rsi
    rsi = t2;

    // 0x14229cf85: lea rax, [r11 + rcx]
    rax = t3;

    // 0x14229cf89: mov rdi, rax
    rdi = v2942;

    // 0x14229cf8c: sub rax, rsi
    rax = t4;

    // 0x14229cf99: and rdi, r10
    rdi = t5;

    // 0x14229cf9c: mov r9, r11
    r9 = v2792;

    // 0x14229cf9f: shr r9, 0x2a
    r9 = t6;

    // 0x14229cfa3: mov rsi, r11
    rsi = v2792;

    // 0x14229cfa6: shr rsi, 0x29
    rsi = t7;

    // 0x14229cfaa: and esi, 0x261f5e
    rsi = t8;

    // 0x14229cfb0: and rax, r10
    rax = t9;

    // 0x14229cfb8: seta bl
    rbx = t10;

    // 0x14229cfbb: or ebx, esi
    rbx = t11;

    // 0x14229cfc0: adc r9d, 0
    r9 = t12;

    // 0x14229cfc4: sub r9d, ebx
    r9 = t13;

    // 0x14229cfc7: add r9d, 0x330faf
    r9 = t14;

    // 0x14229cfce: shl r9, 0x2a
    r9 = t15;

    // 0x14229cfd2: or r9, rax
    r9 = t16;

    // 0x14229cfd5: mov rdi, r9
    rdi = v3063;

    // 0x14229d012: mov r9, r10
    r9 = v3094;

    // 0x14229d031: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x14229d039: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x14229d042: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x14229d05a: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x14229d063: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14229d090: mov rbx, qword ptr [r12 + 0xe8]
    rbx = v2051;

    // 0x14229d09f: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x14229d0ab: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v2053;

    // 0x14229d0ba: mov rbx, qword ptr [r12 + 0x100]
    rbx = v2055;

    // 0x14229d0c9: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2057;

    // 0x14229d0d8: mov rbx, qword ptr [r12 + 0x150]
    rbx = v2403;

    // 0x14229d0e7: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x14229d0f6: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2049;

    // 0x14229d11f: mov rcx, r10
    rcx = v3094;

    // 0x14229d12a: mov r8, rcx
    r8 = v3420;

    // 0x14229d14a: mov r14, rcx
    r14 = v3458;

    // 0x14229d164: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2847;

    // 0x14229d168: imul r14, rbx
    r14 = v3504;

    // 0x14229d178: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2794;

    // 0x14229d18f: imul rcx, rdi
    rcx = v3547;

    // 0x14229d1d7: imul rdx, rbx
    rdx = v3630;

    // 0x14229d1de: mov r15, r10
    r15 = v3094;

    // 0x14229d243: mov rdx, rsi
    rdx = v3783;

    // 0x14229d24d: imul rdx, r14
    rdx = v3787;

    // 0x14229d256: mov rdx, r15
    rdx = v3660;

    // 0x14229d290: mov r15, r11
    r15 = v3758;

    // 0x14229d296: mov r11, rsi
    r11 = v3783;

    // 0x14229d29c: imul r11, r14
    r11 = v3904;

    // 0x14229d2a7: mov rsi, rdx
    rsi = v3803;

    // 0x14229d2e7: imul r15, r14
    r15 = v4015;

    // 0x14229d2f3: mov rdx, rsi
    rdx = v3918;

    // 0x14229d304: mov r10, r9
    r10 = v3129;

    // 0x14229d30e: mov r12, rax
    r12 = v4057;

    // 0x14229d325: mov r9, r8
    r9 = v3437;

    // 0x14229d346: imul rsi, r14
    rsi = v4141;

    // 0x14229d354: mov r8, rdx
    r8 = v4031;

    // 0x14229d36e: mov r12, rdx
    r12 = v4196;

    // 0x14229d3a4: imul rax, r14
    rax = v4265;

    // 0x14229d3d7: mov rdx, qword ptr [r11 + rdi]
    rdx = v3652;

    // 0x14229d3e2: mov rdx, qword ptr [r15 + r13]
    rdx = v3652;

    // 0x14229d3ed: mov rdx, qword ptr [rsi + rbx]
    rdx = v3652;

    // 0x14229d3f8: mov rax, qword ptr [rax + rcx]
    rax = v3652;

    // 0x14229d403: mov r15, r9
    r15 = v4112;

    // 0x14229d426: mov rax, r11
    rax = v4428;

    // 0x14229d42c: imul rax, r14
    rax = v4432;

    // 0x14229d430: mov rax, qword ptr [rax + r12]
    rax = v3652;

    // 0x14229d440: mov rdi, r8
    rdi = v4157;

    // 0x14229d455: mov r9, qword ptr [rbp - 0x40]
    r9 = v4059;

    // 0x14229d45d: mov rsi, rcx
    rsi = v4491;

    // 0x14229d475: mov r8, r15
    r8 = v4391;

    // 0x14229d485: mov rcx, r11
    rcx = v4428;

    // 0x14229d48b: imul rcx, r14
    rcx = v4560;

    // 0x14229d48f: mov rax, qword ptr [rcx + rax]
    rax = v3652;

    // 0x14229d4b6: mov rsi, rcx
    rsi = v4624;

    // 0x14229d4db: mov rcx, r11
    rcx = v4428;

    // 0x14229d4e1: imul rcx, r14
    rcx = v4691;

    // 0x14229d4e5: mov rax, qword ptr [rcx + rax]
    rax = v3652;

    // 0x14229d501: mov rsi, r9
    rsi = v4489;

    // 0x14229d506: mov rax, rsi
    rax = v4746;

    // 0x14229d52e: imul rdx, qword ptr [rbp - 0x20]
    rdx = v4818;

    // 0x14229d533: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3226;

    // 0x14229d537: mov rax, rcx
    rax = v4830;

    // 0x14229d53a: shr rax, 0x28
    rax = t17;

    // 0x14229d543: add rcx, rsi
    rcx = t18;

    // 0x14229d550: and rcx, rdi
    rcx = t19;

    // 0x14229d556: adc eax, 0
    rax = t20;

    // 0x14229d559: shl rax, 0x28
    rax = t21;

    // 0x14229d55d: sub rcx, r11
    rcx = t22;

    // 0x14229d560: add rcx, rax
    rcx = t23;

    // 0x14229d563: sub rcx, rdx
    rcx = t24;

    // 0x14229d566: mov r13, qword ptr [rbp - 0x88]
    r13 = v3537;

    // 0x14229d56d: imul rcx, r13
    rcx = v4900;

    // 0x14229d575: add rsi, rcx
    rsi = t25;

    // 0x14229d585: mov r12, qword ptr [rbp - 0x38]
    r12 = v2794;

    // 0x14229d590: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2860;

    // 0x14229d597: mov rax, r8
    rax = v4945;

    // 0x14229d59d: mov r14, r11
    r14 = v4428;

    // 0x14229d5b3: sub rdi, rcx
    rdi = t26;

    // 0x14229d5c0: add rcx, rdi
    rcx = t27;

    // 0x14229d5c3: imul rcx, r15
    rcx = v4994;

    // 0x14229d5ef: mov r10, rcx
    r10 = v5006;

    // 0x14229d5f2: mov r11, rcx
    r11 = v5006;

    // 0x14229d5f5: xor r10, r9
    r10 = v5035;

    // 0x14229d5fc: mov rcx, r10
    rcx = v5048;

    // 0x14229d603: mov rdi, r10
    rdi = v5048;

    // 0x14229d62b: mov r9, r11
    r9 = v5039;

    // 0x14229d62e: xor r9, rsi
    r9 = v5098;

    // 0x14229d635: mov rcx, r9
    rcx = v5109;

    // 0x14229d63c: mov r10, r9
    r10 = v5109;

    // 0x14229d667: mov r10, r11
    r10 = v5039;

    // 0x14229d66a: mov rbx, r11
    rbx = v5039;

    // 0x14229d674: xor r10, r9
    r10 = v5165;

    // 0x14229d67b: mov rcx, r10
    rcx = v5189;

    // 0x14229d682: mov r11, r10
    r11 = v5189;

    // 0x14229d6a6: or rcx, rsi
    rcx = v5158;

    // 0x14229d6be: mov r9, rbx
    r9 = v5169;

    // 0x14229d6c1: xor r9, rsi
    r9 = v5270;

    // 0x14229d6c8: mov rcx, r9
    rcx = v5281;

    // 0x14229d6cf: mov r10, r9
    r10 = v5281;

    // 0x14229d712: imul r8, rdx
    r8 = v5079;

    // 0x14229d729: imul rcx, r13
    rcx = v5396;

    // 0x14229d747: mov rbx, rax
    rbx = v5454;

    // 0x14229d788: mov r9, rcx
    r9 = v5510;

    // 0x14229d795: mov r14, qword ptr [rbp - 0x48]
    r14 = v3291;

    // 0x14229d799: mov rsi, r14
    rsi = v5522;

    // 0x14229d79c: xor rsi, rax
    rsi = v5520;

    // 0x14229d7a3: mov rcx, rsi
    rcx = v5533;

    // 0x14229d7aa: mov r8, rsi
    r8 = v5533;

    // 0x14229d7b8: imul rdx, r15
    rdx = v5492;

    // 0x14229d7cd: mov r11, r8
    r11 = v5603;

    // 0x14229d7da: mov rsi, r14
    rsi = v5522;

    // 0x14229d7dd: xor rsi, rax
    rsi = v5609;

    // 0x14229d7e4: mov rcx, rsi
    rcx = v5620;

    // 0x14229d7eb: mov rdx, rsi
    rdx = v5620;

    // 0x14229d7ff: mov r9, r14
    r9 = v5522;

    // 0x14229d802: xor r9, r8
    r9 = v5649;

    // 0x14229d809: mov rcx, r9
    rcx = v5660;

    // 0x14229d810: mov r10, r9
    r10 = v5660;

    // 0x14229d842: mov rsi, r14
    rsi = v5522;

    // 0x14229d845: xor rsi, rax
    rsi = v5727;

    // 0x14229d84c: mov rcx, rsi
    rcx = v5738;

    // 0x14229d853: mov r9, rsi
    r9 = v5738;

    // 0x14229d874: imul rbx, r15
    rbx = v5462;

    // 0x14229d8a6: mov r9, r14
    r9 = v5522;

    // 0x14229d8a9: xor r9, r8
    r9 = v5853;

    // 0x14229d8b0: mov rcx, r9
    rcx = v5864;

    // 0x14229d8b7: mov r10, r9
    r10 = v5864;

    // 0x14229d8e2: mov rbx, rcx
    rbx = v5925;

    // 0x14229d8f6: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4352;

    // 0x14229d8fd: mov r8, r11
    r8 = v5947;

    // 0x14229d907: mov rcx, r8
    rcx = v5958;

    // 0x14229d90e: mov rdx, r8
    rdx = v5958;

    // 0x14229d925: mov r10, r11
    r10 = v5947;

    // 0x14229d92f: mov rcx, r10
    rcx = v6005;

    // 0x14229d936: mov r8, r10
    r8 = v6005;

    // 0x14229d958: mov r9, r11
    r9 = v5947;

    // 0x14229d962: mov rcx, r9
    rcx = v6067;

    // 0x14229d969: mov r10, r9
    r10 = v6067;

    // 0x14229d99b: mov r15, qword ptr [rbp - 0x20]
    r15 = v2847;

    // 0x14229d9af: sub r8, rax
    r8 = v6147;

    // 0x14229d9ba: imul r8, r9
    r8 = v6149;

    // 0x14229d9d5: mov r9, r11
    r9 = v5947;

    // 0x14229d9df: mov rcx, r9
    rcx = v6205;

    // 0x14229d9e6: mov r10, r9
    r10 = v6205;

    // 0x14229da16: mov r10, rcx
    r10 = v6286;

    // 0x14229da23: mov r9, r11
    r9 = v5947;

    // 0x14229da2d: mov rcx, r9
    rcx = v6301;

    // 0x14229da34: mov r11, r9
    r11 = v6301;

    // 0x14229da59: add r8, rax
    r8 = v6170;

    // 0x14229da5c: mov rax, r11
    rax = v6361;

    // 0x14229da73: add rsi, r8
    rsi = v6379;

    // 0x14229da80: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5039;

    // 0x14229da87: xor rdx, rax
    rdx = v6419;

    // 0x14229da8e: mov rcx, rdx
    rcx = v6430;

    // 0x14229da95: mov r8, rdx
    r8 = v6430;

    // 0x14229daa9: mov rdi, r8
    rdi = v6470;

    // 0x14229dab3: mov r11, r13
    r11 = v4908;

    // 0x14229dad3: imul rax, rcx
    rax = v6503;

    // 0x14229dae7: mov r13, qword ptr [rbp - 0x28]
    r13 = v3226;

    // 0x14229daeb: mov r10, r13
    r10 = v6546;

    // 0x14229daee: xor r10, r9
    r10 = t28;

    // 0x14229daf1: imul r10, r9
    r10 = t29;

    // 0x14229daf5: mov rcx, r10
    rcx = v6557;

    // 0x14229daf8: shr rcx, 0x3c
    rcx = t30;

    // 0x14229dafc: mov rdx, r10
    rdx = v6557;

    // 0x14229daff: shr rdx, 0x20
    rdx = t31;

    // 0x14229db03: shr rdx, cl
    rdx = t32;

    // 0x14229db13: xor rdx, r10
    rdx = t33;

    // 0x14229db16: imul rdx, r9
    rdx = t34;

    // 0x14229db24: mov r9, r13
    r9 = v6546;

    // 0x14229db27: xor r9, rdi
    r9 = t35;

    // 0x14229db2a: imul r9, rdi
    r9 = t36;

    // 0x14229db2e: mov rcx, r9
    rcx = v6618;

    // 0x14229db31: shr rcx, 0x3c
    rcx = t37;

    // 0x14229db35: mov r15, r9
    r15 = v6618;

    // 0x14229db38: shr r15, 0x20
    r15 = t38;

    // 0x14229db3c: shr r15, cl
    r15 = t39;

    // 0x14229db3f: xor r15, r9
    r15 = t40;

    // 0x14229db42: imul r15, rdi
    r15 = t41;

    // 0x14229db46: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5374;

    // 0x14229db51: imul r8, rcx
    r8 = v6588;

    // 0x14229db58: mov r12, qword ptr [rbp - 0x80]
    r12 = v4943;

    // 0x14229db7d: imul r10, rcx
    r10 = v6705;

    // 0x14229db81: xor rdx, r15
    rdx = t42;

    // 0x14229db9f: mov r9, r13
    r9 = v6546;

    // 0x14229dba2: xor r9, rdx
    r9 = t43;

    // 0x14229dba5: imul r9, rdx
    r9 = t44;

    // 0x14229dba9: mov rcx, r9
    rcx = v6762;

    // 0x14229dbac: shr rcx, 0x3c
    rcx = t45;

    // 0x14229dbb0: mov r11, r9
    r11 = v6762;

    // 0x14229dbb3: shr r11, 0x20
    r11 = t46;

    // 0x14229dbb7: shr r11, cl
    r11 = t47;

    // 0x14229dbba: xor r11, r9
    r11 = t48;

    // 0x14229dbbd: imul r11, rdx
    r11 = t49;

    // 0x14229dbc1: xor r11, r15
    r11 = t50;

    // 0x14229dbd1: sete r14b
    r14 = t51;

    // 0x14229dbe3: mov r9, r13
    r9 = v6546;

    // 0x14229dbe6: xor r9, rdx
    r9 = t52;

    // 0x14229dbe9: imul r9, rdx
    r9 = t53;

    // 0x14229dbed: mov rcx, r9
    rcx = v6836;

    // 0x14229dbf0: shr rcx, 0x3c
    rcx = t54;

    // 0x14229dbf4: mov r11, r9
    r11 = v6836;

    // 0x14229dbf7: shr r11, 0x20
    r11 = t55;

    // 0x14229dbfb: shr r11, cl
    r11 = t56;

    // 0x14229dbfe: xor r11, r9
    r11 = t57;

    // 0x14229dc01: imul r11, rdx
    r11 = t58;

    // 0x14229dc05: xor r11, r15
    r11 = t59;

    // 0x14229dc15: sete bl
    rbx = t60;

    // 0x14229dc25: mov r9, r13
    r9 = v6546;

    // 0x14229dc28: xor r9, rdx
    r9 = t61;

    // 0x14229dc2b: imul r9, rdx
    r9 = t62;

    // 0x14229dc2f: mov rcx, r9
    rcx = v6910;

    // 0x14229dc32: shr rcx, 0x3c
    rcx = t63;

    // 0x14229dc36: mov r11, r9
    r11 = v6910;

    // 0x14229dc39: shr r11, 0x20
    r11 = t64;

    // 0x14229dc3d: shr r11, cl
    r11 = t65;

    // 0x14229dc40: xor r11, r9
    r11 = t66;

    // 0x14229dc43: imul r11, rdx
    r11 = t67;

    // 0x14229dc47: xor r11, r15
    r11 = t68;

    // 0x14229dc51: mov rcx, r11
    rcx = v6950;

    // 0x14229dc54: sub rcx, rsi
    rcx = t69;

    // 0x14229dc57: sub rcx, rax
    rcx = t70;

    // 0x14229dc5a: sub rcx, r8
    rcx = t71;

    // 0x14229dc5d: sub rcx, r10
    rcx = t72;

    // 0x14229dc6a: add rax, rcx
    rax = t73;

    // 0x14229dc81: and r14b, byte ptr [rbp - 1]
    r14 = t74;

    // 0x14229dc85: and r14b, bl
    r14 = t75;

    // 0x14229dc88: movzx r13d, r14b
    r13 = t76;

    // 0x14229dc8c: and r13d, r12d
    r13 = t77;

    // 0x14229dc8f: imul rax, r13
    rax = t78;

    // 0x14229dc9a: add rdx, rax
    rdx = t79;

    // 0x14229dcae: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2792;

    // 0x14229dcb5: and rax, r8
    rax = t80;

    // 0x14229dcb8: add rax, rax
    rax = t81;

    // 0x14229dcc5: add rdx, r8
    rdx = t82;

    // 0x14229dcc8: mov rcx, rdx
    rcx = v7119;

    // 0x14229dccb: sub rdx, rax
    rdx = t83;

    // 0x14229dcd8: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3187;

    // 0x14229dcdc: imul rax, rbx
    rax = t84;

    // 0x14229dce0: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3330;

    // 0x14229dce7: sub rax, r9
    rax = t85;

    // 0x14229dcea: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6157;

    // 0x14229dcee: or rsi, qword ptr [rbp - 0x20]
    rsi = v7155;

    // 0x14229dcf6: imul rax, rsi
    rax = v7147;

    // 0x14229dcfa: mov rsi, r8
    rsi = v7100;

    // 0x14229dd07: and rsi, r11
    rsi = t86;

    // 0x14229dd0a: and rcx, r11
    rcx = t87;

    // 0x14229dd0d: mov rdi, r8
    rdi = v7100;

    // 0x14229dd10: shr rdi, 0x28
    rdi = t88;

    // 0x14229dd14: shr r8, 0x27
    r8 = t89;

    // 0x14229dd18: and r8d, 0x3d763d
    r8 = t90;

    // 0x14229dd22: adc edi, 0
    rdi = t91;

    // 0x14229dd25: and rdx, r11
    rdx = t92;

    // 0x14229dd2b: sbb edi, r8d
    rdi = t93;

    // 0x14229dd2e: add edi, 0xff9ebb1e
    rdi = t94;

    // 0x14229dd34: shl rdi, 0x28
    rdi = t95;

    // 0x14229dd38: add rax, r9
    rax = t96;

    // 0x14229dd3b: sub rdx, rax
    rdx = t97;

    // 0x14229dd3e: add rdx, rdi
    rdx = t98;

    // 0x14229dd41: imul rdx, qword ptr [rbp - 0x90]
    rdx = v7294;

    // 0x14229dd49: add rdx, rax
    rdx = t99;

    // 0x14229dd51: mov r12, qword ptr [rbp - 0x48]
    r12 = v3291;

    // 0x14229dd55: mov rdi, r12
    rdi = v7316;

    // 0x14229dd5b: mov rcx, r12
    rcx = v7316;

    // 0x14229dd6c: mov r8, rsi
    r8 = v7343;

    // 0x14229dd81: add r8, rax
    r8 = v7356;

    // 0x14229dd8b: mov r10, r9
    r10 = v7379;

    // 0x14229dd92: add r10, r8
    r10 = v7371;

    // 0x14229dd9f: mov rax, r10
    rax = v7392;

    // 0x14229dda5: add rax, rax
    rax = v7404;

    // 0x14229dda8: lea r15, [r10 + r11]
    r15 = v7400;

    // 0x14229ddac: mov r11, r15
    r11 = v7419;

    // 0x14229ddaf: sub r15, rax
    r15 = v7419;

    // 0x14229ddb2: mov rax, rbx
    rax = v7139;

    // 0x14229ddb5: sub rax, rdx
    rax = t100;

    // 0x14229ddb8: imul rax, qword ptr [rbp - 0x10]
    rax = v7433;

    // 0x14229ddc1: or r13, qword ptr [rbp - 0xa8]
    r13 = t101;

    // 0x14229ddc8: mov rax, qword ptr [rbp - 0x38]
    rax = v2794;

    // 0x14229de26: mov rsi, rax
    rsi = v7491;

    // 0x14229de78: mov rax, qword ptr [rbp - 0x120]
    rax = v5425;

    // 0x14229de7f: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5577;

    // 0x14229de86: mov rdi, qword ptr [rbp - 0x108]
    rdi = v5794;

    // 0x14229de91: sub rsi, rdx
    rsi = t102;

    // 0x14229de94: mov rax, qword ptr [rbp - 0x30]
    rax = v7441;

    // 0x14229de98: sub rsi, rax
    rsi = t103;

    // 0x14229de9b: add rax, rdx
    rax = t104;

    // 0x14229de9e: imul rsi, r13
    rsi = t105;

    // 0x14229dea2: add rax, rsi
    rax = t106;

    // 0x14229dea5: mov rcx, rax
    rcx = v7786;

    // 0x14229deb2: mov r15, qword ptr [rbp - 0x38]
    r15 = v2794;

    // 0x14229dec3: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2860;

    // 0x14229ded4: mov rax, rdx
    rax = v7819;

    // 0x14229ded7: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3200;

    // 0x14229dede: sub rax, rdx
    rax = t107;

    // 0x14229dee1: imul rax, r13
    rax = t108;

    // 0x14229dee9: add rax, rdx
    rax = t109;

    // 0x14229deec: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3213;

    // 0x14229def3: mov rdi, qword ptr [rbp - 0x148]
    rdi = v4444;

    // 0x14229defd: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v6268;

    // 0x14229df0b: mov r11, qword ptr [rbp - 0x158]
    r11 = v2673;

    // 0x14229df12: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7079;

    // 0x14229df29: setne cl
    rcx = t110;

    // 0x14229df2c: mov dl, byte ptr [rbp - 2]
    rdx = t111;

    // 0x14229df2f: or cl, dl
    rcx = t110;

    // 0x14229df35: mov rbx, qword ptr [rbp - 0x90]
    rbx = v6511;

    // 0x14229df3c: or r13, rbx
    r13 = t112;

    // 0x14229df42: or r13, rcx
    r13 = v7962;

    // 0x14229df45: mov r12, qword ptr [rbp - 0x10]
    r12 = v6660;

    // 0x14229df49: or r13, r12
    r13 = t113;

    // 0x14229df4c: mov rax, rsi
    rax = v7877;

    // 0x14229df4f: imul rax, r13
    rax = t114;

    // 0x14229df53: add rax, rdi
    rax = t115;

    // 0x14229df5a: mov rax, qword ptr [rbp - 0x28]
    rax = v3226;

    // 0x14229df5e: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4703;

    // 0x14229df65: sub rax, rdx
    rax = t116;

    // 0x14229df68: imul rax, r13
    rax = t117;

    // 0x14229df6c: add rax, rdx
    rax = t118;

    // 0x14229df73: mov rax, qword ptr [rbp - 0xd0]
    rax = v2792;

    // 0x14229df7a: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4378;

    // 0x14229df81: sub rax, rdx
    rax = t119;

    // 0x14229df84: imul rax, r13
    rax = t120;

    // 0x14229df88: add rax, rdx
    rax = t121;

    // 0x14229dfa0: imul rax, r13
    rax = t122;

    // 0x14229dfa4: add rax, qword ptr [rbp - 0x140]
    rax = t123;

    // 0x14229dfbc: mov r9, qword ptr [rbp - 0x178]
    r9 = v3265;

    // 0x14229dfcb: mov r8, qword ptr [rbp - 0x180]
    r8 = v3252;

    // 0x14229dfd5: mov al, byte ptr [rbp - 3]
    rax = t124;

    // 0x14229dfd8: and al, byte ptr [rbp - 1]
    rax = t125;

    // 0x14229dfdb: and al, byte ptr [rbp - 4]
    rax = t126;

    // 0x14229dfde: movzx eax, al
    rax = t127;

    // 0x14229dfe1: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4943;

    // 0x14229dfe5: and eax, edx
    rax = t128;

    // 0x14229dfe7: mov r14, qword ptr [rbp - 0x88]
    r14 = v3537;

    // 0x14229dff7: or eax, edx
    rax = t129;

    // 0x14229e001: or eax, ecx
    rax = t129;

    // 0x14229e003: or eax, r14d
    rax = t130;

    // 0x14229e006: imul r8, rax
    r8 = t131;

    // 0x14229e00a: mul r9
    rax = t132;
    rdx = t133;

    // 0x14229e00d: add rdx, r8
    rdx = t134;

    // 0x14229e010: add rax, rsi
    rax = t135;

    // 0x14229e013: adc rdx, rdi
    rdx = t136;

    // 0x14229e02e: add r10, r10
    r10 = v8279;

    // 0x14229e031: sub rcx, r10
    rcx = v8277;

    // 0x14229e039: add rax, rcx
    rax = v8302;

    // 0x14229e049: mov rdx, rcx
    rdx = v8314;

    // 0x14229e053: mov rsi, rax
    rsi = v8304;

    // 0x14229e07e: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3278;

    // 0x14229e085: sub rax, rdx
    rax = t137;

    // 0x14229e088: add rax, rcx
    rax = v8406;

    // 0x14229e08b: mov r14, qword ptr [rbp - 0x78]
    r14 = v7456;

    // 0x14229e08f: imul rax, r14
    rax = t138;

    // 0x14229e093: add rax, rdx
    rax = t139;

    // 0x14229e0a7: imul rax, qword ptr [rbp - 0x28]
    rax = t140;

    // 0x14229e0ac: mov r10, qword ptr [rbp - 0x48]
    r10 = v3291;

    // 0x14229e0b0: sub rax, r10
    rax = v8449;

    // 0x14229e0b3: mov r8, qword ptr [rbp - 0x18]
    r8 = v7157;

    // 0x14229e0b7: imul rax, r8
    rax = v8455;

    // 0x14229e0c8: lea rdx, [r10 + rax]
    rdx = v8465;

    // 0x14229e0cc: sub rsi, rdx
    rsi = t141;

    // 0x14229e0d9: add rcx, rsi
    rcx = t142;

    // 0x14229e0dc: imul rcx, rbx
    rcx = v8490;

    // 0x14229e0e0: add rax, rcx
    rax = t143;

    // 0x14229e0e3: neg rax
    rax = t144;

    // 0x14229e0e6: imul rax, r12
    rax = v8510;

    // 0x14229e0ea: mov r9, r12
    r9 = v7978;

    // 0x14229e0fa: sub rsi, rdx
    rsi = t145;

    // 0x14229e0fd: sub rsi, rcx
    rsi = t146;

    // 0x14229e100: sub rsi, rax
    rsi = t147;

    // 0x14229e10d: add rdi, rsi
    rdi = t148;

    // 0x14229e110: add rcx, rdx
    rcx = t149;

    // 0x14229e113: add rcx, rax
    rcx = t150;

    // 0x14229e116: imul rdi, r14
    rdi = t151;

    // 0x14229e11a: add rcx, rdi
    rcx = t152;

    // 0x14229e124: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3304;

    // 0x14229e12b: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4572;

    // 0x14229e132: sub rax, rcx
    rax = t153;

    // 0x14229e135: imul rax, r13
    rax = t154;

    // 0x14229e139: add rax, rcx
    rax = t155;

    // 0x14229e143: mov rax, qword ptr [rbp - 0xa0]
    rax = v5039;

    // 0x14229e14a: mov rcx, rax
    rcx = v8641;

    // 0x14229e14d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5809;

    // 0x14229e151: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3174;

    // 0x14229e16f: mov r12, qword ptr [rbp - 0x1b0]
    r12 = v3317;

    // 0x14229e176: sub r12, rdi
    r12 = v8688;

    // 0x14229e183: imul rax, qword ptr [rbp - 0xd8]
    rax = t156;

    // 0x14229e18b: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v3063;

    // 0x14229e192: sub rax, r14
    rax = t157;

    // 0x14229e195: imul rax, r8
    rax = v8706;

    // 0x14229e199: imul rsi, r8
    rsi = v8678;

    // 0x14229e1b9: add r10, r15
    r10 = v8728;

    // 0x14229e1bc: imul r10, r8
    r10 = v8730;

    // 0x14229e1c6: imul r8, r12
    r8 = v8690;

    // 0x14229e1ca: mov r12, qword ptr [rbp - 0x30]
    r12 = v7819;

    // 0x14229e1ce: sub r12, rdi
    r12 = v8760;

    // 0x14229e1d1: add rdi, r8
    rdi = v8756;

    // 0x14229e1d4: sub r12, r8
    r12 = t158;

    // 0x14229e1d7: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7456;

    // 0x14229e1db: imul r12, rdx
    r12 = t159;

    // 0x14229e1df: add r12, rdi
    r12 = t160;

    // 0x14229e1e9: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3330;

    // 0x14229e1f0: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4352;

    // 0x14229e1f7: sub rdi, r8
    rdi = t161;

    // 0x14229e1fa: imul rdi, r13
    rdi = t162;

    // 0x14229e1fe: add rdi, r8
    rdi = t163;

    // 0x14229e208: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v3343;

    // 0x14229e20f: mov r8, qword ptr [rbp - 0x188]
    r8 = v4339;

    // 0x14229e216: sub rdi, r8
    rdi = t164;

    // 0x14229e219: imul rdi, r13
    rdi = t165;

    // 0x14229e21d: add rdi, r8
    rdi = t166;

    // 0x14229e227: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v3356;

    // 0x14229e22e: mov r8, qword ptr [rbp - 0x190]
    r8 = v4365;

    // 0x14229e235: sub rdi, r8
    rdi = t167;

    // 0x14229e238: imul rdi, r13
    rdi = t168;

    // 0x14229e23c: add rdi, r8
    rdi = t169;

    // 0x14229e246: add rax, r14
    rax = t170;

    // 0x14229e249: sub rcx, rax
    rcx = t171;

    // 0x14229e24c: mov rdi, rcx
    rdi = v8924;

    // 0x14229e24f: imul rdi, rbx
    rdi = v8932;

    // 0x14229e253: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3369;

    // 0x14229e25a: sub r8, rax
    r8 = t172;

    // 0x14229e25d: sub r8, rdi
    r8 = t173;

    // 0x14229e260: imul r8, r9
    r8 = v8948;

    // 0x14229e264: sub rcx, rdi
    rcx = t174;

    // 0x14229e267: sub rcx, r8
    rcx = t175;

    // 0x14229e26a: imul rcx, rdx
    rcx = t176;

    // 0x14229e26e: add rdi, rax
    rdi = t177;

    // 0x14229e271: add rdi, r8
    rdi = t178;

    // 0x14229e274: add rdi, rcx
    rdi = t179;

    // 0x14229e27e: mov rax, qword ptr [rbp - 0x40]
    rax = v5809;

    // 0x14229e285: mov rdi, qword ptr [rbp - 0x128]
    rdi = v6470;

    // 0x14229e28f: mov rcx, rax
    rcx = v9017;

    // 0x14229e29f: mov r8, qword ptr [rbp - 0x110]
    r8 = v6950;

    // 0x14229e2a6: sub r8, rcx
    r8 = t180;

    // 0x14229e2a9: imul rax, r9
    rax = v9039;

    // 0x14229e2ad: mov rdi, r9
    rdi = v8522;

    // 0x14229e2b0: sub r8, rax
    r8 = t181;

    // 0x14229e2bd: add rcx, r8
    rcx = t182;

    // 0x14229e2d4: mov rdx, qword ptr [rbp - 0x100]
    rdx = v7057;

    // 0x14229e2db: imul rcx, rdx
    rcx = t183;

    // 0x14229e2df: add rax, rcx
    rax = t184;

    // 0x14229e321: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3239;

    // 0x14229e328: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3174;

    // 0x14229e33c: add rcx, rax
    rcx = v9190;

    // 0x14229e356: imul rax, rbx
    rax = v9227;

    // 0x14229e36a: imul rcx, rdi
    rcx = v9249;

    // 0x14229e37e: imul rsi, qword ptr [rbp - 0xa8]
    rsi = v9271;

    // 0x14229e390: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5925;

    // 0x14229e3a1: imul r15, rdx
    r15 = t185;

    // 0x14229e3a5: add r8, r9
    r8 = v9176;

    // 0x14229e3b4: add r8, r15
    r8 = t186;

    // 0x14229e3b7: add r8, qword ptr [rbp - 0x98]
    r8 = t187;

    // 0x14229e3c8: add rax, r8
    rax = t188;

    // 0x14229e3cb: mov r12, r11
    r12 = v7894;

    // 0x14229e3d5: pop rbp
    rbp = v2057;

    // 0x1403fddbb: mov rsp, r12
    rsp = v9377;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7794;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7865;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7993;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8028;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8063;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = t189;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8428;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8587;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8622;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8792;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8827;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8862;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8897;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8996;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000b5b3: mov rsi, r8
    rsi = v9411;

    // 0x14000b5b6: mov rax, rcx
    rax = v9405;

    // 0x14000b5b9: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000b5c3: mov r10, rdx
    r10 = v9462;

    // 0x14000b5c6: imul r10, r8
    r10 = t190;

    // 0x14000b5ca: mov rbx, r10
    rbx = v9548;

    // 0x14000b5cd: shr rbx, 0x20
    rbx = t191;

    // 0x14000b5d1: mov rcx, r10
    rcx = v9548;

    // 0x14000b5d4: shr rcx, 0x3c
    rcx = t192;

    // 0x14000b5d8: shr rbx, cl
    rbx = t193;

    // 0x14000b5e5: xor rbx, r10
    rbx = t194;

    // 0x14000b5e8: imul rbx, r8
    rbx = t195;

    // 0x14000b5ec: xor rbx, rdx
    rbx = t196;

    // 0x14000b5ef: shl rax, 0x1a
    rax = t197;

    // 0x14000b5f3: or rax, r9
    rax = t198;

    // 0x14000b5f9: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000b60c: imul rax, rbx
    rax = t199;

    // 0x14000b61a: xor rdi, rdx
    rdi = t200;

    // 0x14000b61d: xor rdi, rax
    rdi = t201;

    // 0x14000b620: imul rbx, rcx
    rbx = t202;

    // 0x14000b62b: sub rax, rbx
    rax = t203;

    // 0x14000b62e: mov rcx, rdi
    rcx = v9639;

    // 0x14000b631: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t204;
    *(uint8_t*)0x7fff001fee4e = t205;
    *(uint8_t*)0x7fff001fee4d = t206;
    *(uint8_t*)0x7fff001fee4c = t207;
    *(uint8_t*)0x7fff001fee4b = t208;
    *(uint8_t*)0x7fff001fee4a = t209;
    *(uint8_t*)0x7fff001fee49 = t210;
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
    *(uint8_t*)0x7fff001fee77 = t211;
    *(uint8_t*)0x7fff001fee76 = t212;
    *(uint8_t*)0x7fff001fee75 = t213;
    *(uint8_t*)0x7fff001fee74 = t214;
    *(uint8_t*)0x7fff001fee73 = t215;
    *(uint8_t*)0x7fff001fee72 = t216;
    *(uint8_t*)0x7fff001fee71 = t217;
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
    *(uint8_t*)0x7fff001fee97 = t218;
    *(uint8_t*)0x7fff001fee96 = t219;
    *(uint8_t*)0x7fff001fee95 = t220;
    *(uint8_t*)0x7fff001fee94 = t221;
    *(uint8_t*)0x7fff001fee93 = t222;
    *(uint8_t*)0x7fff001fee92 = t223;
    *(uint8_t*)0x7fff001fee91 = t224;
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
    *(uint8_t*)0x7fff001feecf = t225;
    *(uint8_t*)0x7fff001feece = t226;
    *(uint8_t*)0x7fff001feecd = t227;
    *(uint8_t*)0x7fff001feecc = t228;
    *(uint8_t*)0x7fff001feecb = t229;
    *(uint8_t*)0x7fff001feeca = t230;
    *(uint8_t*)0x7fff001feec9 = t231;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t232;
    *(uint8_t*)0x7fff001fee26 = t233;
    *(uint8_t*)0x7fff001fee25 = t234;
    *(uint8_t*)0x7fff001fee24 = t235;
    *(uint8_t*)0x7fff001fee23 = t236;
    *(uint8_t*)0x7fff001fee22 = t237;
    *(uint8_t*)0x7fff001fee21 = t238;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t239;
    *(uint8_t*)0x7fff001fef2e = t240;
    *(uint8_t*)0x7fff001fef2d = t241;
    *(uint8_t*)0x7fff001fef2c = t242;
    *(uint8_t*)0x7fff001fef2b = t243;
    *(uint8_t*)0x7fff001fef2a = t244;
    *(uint8_t*)0x7fff001fef29 = t245;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t246;
    *(uint8_t*)0x7fff001fef3e = t247;
    *(uint8_t*)0x7fff001fef3d = t248;
    *(uint8_t*)0x7fff001fef3c = t249;
    *(uint8_t*)0x7fff001fef3b = t250;
    *(uint8_t*)0x7fff001fef3a = t251;
    *(uint8_t*)0x7fff001fef39 = t252;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t253;
    *(uint8_t*)0x7fff001fef46 = t254;
    *(uint8_t*)0x7fff001fef45 = t255;
    *(uint8_t*)0x7fff001fef44 = t256;
    *(uint8_t*)0x7fff001fef43 = t257;
    *(uint8_t*)0x7fff001fef42 = t258;
    *(uint8_t*)0x7fff001fef41 = t259;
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
    *(uint8_t*)0x7fff001fef67 = t260;
    *(uint8_t*)0x7fff001fef66 = t261;
    *(uint8_t*)0x7fff001fef65 = t262;
    *(uint8_t*)0x7fff001fef64 = t263;
    *(uint8_t*)0x7fff001fef63 = t264;
    *(uint8_t*)0x7fff001fef62 = t265;
    *(uint8_t*)0x7fff001fef61 = t266;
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
    *(uint8_t*)0x7fff001fef97 = t267;
    *(uint8_t*)0x7fff001fef96 = t268;
    *(uint8_t*)0x7fff001fef95 = t269;
    *(uint8_t*)0x7fff001fef94 = t270;
    *(uint8_t*)0x7fff001fef93 = t271;
    *(uint8_t*)0x7fff001fef92 = t272;
    *(uint8_t*)0x7fff001fef91 = t273;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t274;
    *(uint8_t*)0x7fff001fef9e = t275;
    *(uint8_t*)0x7fff001fef9d = t276;
    *(uint8_t*)0x7fff001fef9c = t277;
    *(uint8_t*)0x7fff001fef9b = t278;
    *(uint8_t*)0x7fff001fef9a = t279;
    *(uint8_t*)0x7fff001fef99 = t280;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t281;
    *(uint8_t*)0x7fff001fefb6 = t282;
    *(uint8_t*)0x7fff001fefb5 = t283;
    *(uint8_t*)0x7fff001fefb4 = t284;
    *(uint8_t*)0x7fff001fefb3 = t285;
    *(uint8_t*)0x7fff001fefb2 = t286;
    *(uint8_t*)0x7fff001fefb1 = t287;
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

    // 0x14045c8f1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14008f9ec: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14008f9fd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14229ceec: push rbp
    *(uint8_t*)0x7fff001fee37 = t260;
    *(uint8_t*)0x7fff001fee36 = t261;
    *(uint8_t*)0x7fff001fee35 = t262;
    *(uint8_t*)0x7fff001fee34 = t263;
    *(uint8_t*)0x7fff001fee33 = t264;
    *(uint8_t*)0x7fff001fee32 = t265;
    *(uint8_t*)0x7fff001fee31 = t266;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14229cf1e: cmp r14, rax
    *(bytes<0>*)<sym> = 0x7eb9b2d84902737d;

    // 0x14229cf21: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14229cf31: cmp r14, rax
    *(bytes<0>*)<sym> = 0x7eb9b2d84902737e;

    // 0x14229cf34: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0xfb;
    *(uint8_t*)0x7fff001fedfe = 0xb0;
    *(uint8_t*)0x7fff001fedfd = 0x23;
    *(uint8_t*)0x7fff001fedfc = 0x8d;
    *(uint8_t*)0x7fff001fedfb = 0xed;
    *(uint8_t*)0x7fff001fedfa = 0xdb;
    *(uint8_t*)0x7fff001fedf9 = 0x5f;
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x14229cf3b: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2847;

    // 0x14229cf75: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t288;
    *(uint8_t*)0x7fff001fed66 = t289;
    *(uint8_t*)0x7fff001fed65 = t290;
    *(uint8_t*)0x7fff001fed64 = t291;
    *(uint8_t*)0x7fff001fed63 = t292;
    *(uint8_t*)0x7fff001fed62 = t293;
    *(uint8_t*)0x7fff001fed61 = t294;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x14229cfaa: and esi, 0x261f5e
    *(bytes<0>*)<sym> = t295;

    // 0x14229cfb5: cmp rax, rdi
    *(bytes<0>*)<sym> = t296;

    // 0x14229cfbb: or ebx, esi
    *(bytes<0>*)<sym> = t297;

    // 0x14229cfbd: cmp rdi, rcx
    *(bytes<0>*)<sym> = t298;

    // 0x14229cfc0: adc r9d, 0
    *(bytes<0>*)<sym> = t299;

    // 0x14229cfc4: sub r9d, ebx
    *(bytes<0>*)<sym> = t300;

    // 0x14229cfc7: add r9d, 0x330faf
    *(bytes<0>*)<sym> = t301;

    // 0x14229cfd8: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = t302;
    *(uint8_t*)0x7fff001fec8e = t303;
    *(uint8_t*)0x7fff001fec8d = t304;
    *(uint8_t*)0x7fff001fec8c = t305;
    *(uint8_t*)0x7fff001fec8b = t306;
    *(uint8_t*)0x7fff001fec8a = t307;
    *(uint8_t*)0x7fff001fec89 = t308;
    *(uint64_t*)0x7fff001fec88 = v3063;

    // 0x14229d006: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0xdaa5000;

    // 0x14229d020: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x1489cb4d;

    // 0x14229d029: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x118;

    // 0x14229d035: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x31;
    *(uint8_t*)0x7fff001fede6 = 0x62;
    *(uint8_t*)0x7fff001fede5 = 0xae;
    *(uint8_t*)0x7fff001fede4 = 0xef;
    *(uint8_t*)0x7fff001fede3 = 0x1b;
    *(uint8_t*)0x7fff001fede2 = 0xed;
    *(uint8_t*)0x7fff001fede1 = 0x61;
    *(uint64_t*)0x7fff001fede0 = v3174;

    // 0x14229d03e: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t309;
    *(uint8_t*)0x7fff001fee06 = t310;
    *(uint8_t*)0x7fff001fee05 = t311;
    *(uint8_t*)0x7fff001fee04 = t312;
    *(uint8_t*)0x7fff001fee03 = t313;
    *(uint8_t*)0x7fff001fee02 = t314;
    *(uint8_t*)0x7fff001fee01 = t315;
    *(uint64_t*)0x7fff001fee00 = v3187;

    // 0x14229d047: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t316;
    *(uint8_t*)0x7fff001fecce = t317;
    *(uint8_t*)0x7fff001feccd = t318;
    *(uint8_t*)0x7fff001feccc = t319;
    *(uint8_t*)0x7fff001feccb = t320;
    *(uint8_t*)0x7fff001fecca = t321;
    *(uint8_t*)0x7fff001fecc9 = t322;
    *(uint64_t*)0x7fff001fecc8 = v3200;

    // 0x14229d053: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x60;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x4;
    *(uint64_t*)0x7fff001fecc0 = v3213;

    // 0x14229d05f: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t323;
    *(uint8_t*)0x7fff001fee0e = t324;
    *(uint8_t*)0x7fff001fee0d = t325;
    *(uint8_t*)0x7fff001fee0c = t326;
    *(uint8_t*)0x7fff001fee0b = t327;
    *(uint8_t*)0x7fff001fee0a = t328;
    *(uint8_t*)0x7fff001fee09 = t329;
    *(uint64_t*)0x7fff001fee08 = v3226;

    // 0x14229d06b: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3239;

    // 0x14229d07a: mov qword ptr [rbp - 0x180], rbx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3252;

    // 0x14229d089: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3265;

    // 0x14229d098: mov qword ptr [rbp - 0x198], rbx
    *(uint8_t*)0x7fff001fec9f = t330;
    *(uint8_t*)0x7fff001fec9e = t331;
    *(uint8_t*)0x7fff001fec9d = t332;
    *(uint8_t*)0x7fff001fec9c = t333;
    *(uint8_t*)0x7fff001fec9b = t334;
    *(uint8_t*)0x7fff001fec9a = t335;
    *(uint8_t*)0x7fff001fec99 = t336;
    *(uint64_t*)0x7fff001fec98 = v3278;

    // 0x14229d0a7: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3291;

    // 0x14229d0b3: mov qword ptr [rbp - 0x1a0], rbx
    *(uint8_t*)0x7fff001fec97 = t337;
    *(uint8_t*)0x7fff001fec96 = t338;
    *(uint8_t*)0x7fff001fec95 = t339;
    *(uint8_t*)0x7fff001fec94 = t340;
    *(uint8_t*)0x7fff001fec93 = t341;
    *(uint8_t*)0x7fff001fec92 = t342;
    *(uint8_t*)0x7fff001fec91 = t343;
    *(uint64_t*)0x7fff001fec90 = v3304;

    // 0x14229d0c2: mov qword ptr [rbp - 0x1b0], rbx
    *(uint8_t*)0x7fff001fec87 = t344;
    *(uint8_t*)0x7fff001fec86 = t345;
    *(uint8_t*)0x7fff001fec85 = t346;
    *(uint8_t*)0x7fff001fec84 = t347;
    *(uint8_t*)0x7fff001fec83 = t348;
    *(uint8_t*)0x7fff001fec82 = t349;
    *(uint8_t*)0x7fff001fec81 = t350;
    *(uint64_t*)0x7fff001fec80 = v3317;

    // 0x14229d0d1: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t351;
    *(uint8_t*)0x7fff001fed6e = t352;
    *(uint8_t*)0x7fff001fed6d = t353;
    *(uint8_t*)0x7fff001fed6c = t354;
    *(uint8_t*)0x7fff001fed6b = t355;
    *(uint8_t*)0x7fff001fed6a = t356;
    *(uint8_t*)0x7fff001fed69 = t357;
    *(uint64_t*)0x7fff001fed68 = v3330;

    // 0x14229d0e0: mov qword ptr [rbp - 0x1b8], rbx
    *(uint8_t*)0x7fff001fec7f = t358;
    *(uint8_t*)0x7fff001fec7e = t359;
    *(uint8_t*)0x7fff001fec7d = t360;
    *(uint8_t*)0x7fff001fec7c = t361;
    *(uint8_t*)0x7fff001fec7b = t362;
    *(uint8_t*)0x7fff001fec7a = t363;
    *(uint8_t*)0x7fff001fec79 = t364;
    *(uint64_t*)0x7fff001fec78 = v3343;

    // 0x14229d0ef: mov qword ptr [rbp - 0x1c0], rbx
    *(uint8_t*)0x7fff001fec77 = t365;
    *(uint8_t*)0x7fff001fec76 = t366;
    *(uint8_t*)0x7fff001fec75 = t367;
    *(uint8_t*)0x7fff001fec74 = t368;
    *(uint8_t*)0x7fff001fec73 = t369;
    *(uint8_t*)0x7fff001fec72 = t370;
    *(uint8_t*)0x7fff001fec71 = t371;
    *(uint64_t*)0x7fff001fec70 = v3356;

    // 0x14229d0fe: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t372;
    *(uint8_t*)0x7fff001fed5e = t373;
    *(uint8_t*)0x7fff001fed5d = t374;
    *(uint8_t*)0x7fff001fed5c = t375;
    *(uint8_t*)0x7fff001fed5b = t376;
    *(uint8_t*)0x7fff001fed5a = t377;
    *(uint8_t*)0x7fff001fed59 = t378;
    *(uint64_t*)0x7fff001fed58 = v3369;

    // 0x14229d10f: mov qword ptr [rbx + r8], rdi
    *(uint8_t*)0x7fff001fedc7 = t379;
    *(uint8_t*)0x7fff001fedc6 = t380;
    *(uint8_t*)0x7fff001fedc5 = t381;
    *(uint8_t*)0x7fff001fedc4 = t382;
    *(uint8_t*)0x7fff001fedc3 = t383;
    *(uint8_t*)0x7fff001fedc2 = t384;
    *(uint8_t*)0x7fff001fedc1 = t385;
    *(uint64_t*)0x7fff001fedc0 = v3070;

    // 0x14229d126: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14229d14d: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v2860;

    // 0x14229d17c: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x62eedf0f3aca076a;

    // 0x14229d193: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3537;

    // 0x14229d1f3: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x120;

    // 0x14229d20b: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14229d21e: mov qword ptr [rbx + r11], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x7e;
    *(uint8_t*)0x7fff001fedc6 = 0xab;
    *(uint8_t*)0x7fff001fedc5 = 0xd5;
    *(uint8_t*)0x7fff001fedc4 = 0x69;
    *(uint8_t*)0x7fff001fedc3 = 0xd2;
    *(uint8_t*)0x7fff001fedc2 = 0x18;
    *(uint8_t*)0x7fff001fedc1 = 0x4c;
    *(uint64_t*)0x7fff001fedc0 = v3652;

    // 0x14229d267: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x138;

    // 0x14229d27e: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14229d2b2: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0x140;

    // 0x14229d2cc: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14229d2fb: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xdaa5000;

    // 0x14229d307: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x14229d318: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1489cb4d;

    // 0x14229d360: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0xdaa5000;

    // 0x14229d366: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4059;

    // 0x14229d378: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1489cb4d;

    // 0x14229d3b7: cmp r12d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x158;

    // 0x14229d3d3: cmp r10d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14229d3db: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x7e;
    *(uint8_t*)0x7fff001fecae = 0xab;
    *(uint8_t*)0x7fff001fecad = 0xd5;
    *(uint8_t*)0x7fff001fecac = 0x69;
    *(uint8_t*)0x7fff001fecab = 0xd2;
    *(uint8_t*)0x7fff001fecaa = 0x18;
    *(uint8_t*)0x7fff001feca9 = 0x4c;
    *(uint64_t*)0x7fff001feca8 = v4339;

    // 0x14229d3e6: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x7e;
    *(uint8_t*)0x7fff001fed86 = 0xab;
    *(uint8_t*)0x7fff001fed85 = 0xd5;
    *(uint8_t*)0x7fff001fed84 = 0x69;
    *(uint8_t*)0x7fff001fed83 = 0xd2;
    *(uint8_t*)0x7fff001fed82 = 0x18;
    *(uint8_t*)0x7fff001fed81 = 0x4c;
    *(uint64_t*)0x7fff001fed80 = v4352;

    // 0x14229d3f1: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x7e;
    *(uint8_t*)0x7fff001feca6 = 0xab;
    *(uint8_t*)0x7fff001feca5 = 0xd5;
    *(uint8_t*)0x7fff001feca4 = 0x69;
    *(uint8_t*)0x7fff001feca3 = 0xd2;
    *(uint8_t*)0x7fff001feca2 = 0x18;
    *(uint8_t*)0x7fff001feca1 = 0x4c;
    *(uint64_t*)0x7fff001feca0 = v4365;

    // 0x14229d3fc: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x7e;
    *(uint8_t*)0x7fff001fece6 = 0xab;
    *(uint8_t*)0x7fff001fece5 = 0xd5;
    *(uint8_t*)0x7fff001fece4 = 0x69;
    *(uint8_t*)0x7fff001fece3 = 0xd2;
    *(uint8_t*)0x7fff001fece2 = 0x18;
    *(uint8_t*)0x7fff001fece1 = 0x4c;
    *(uint64_t*)0x7fff001fece0 = v4378;

    // 0x14229d434: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x7e;
    *(uint8_t*)0x7fff001fecee = 0xab;
    *(uint8_t*)0x7fff001feced = 0xd5;
    *(uint8_t*)0x7fff001fecec = 0x69;
    *(uint8_t*)0x7fff001feceb = 0xd2;
    *(uint8_t*)0x7fff001fecea = 0x18;
    *(uint8_t*)0x7fff001fece9 = 0x4c;
    *(uint64_t*)0x7fff001fece8 = v4444;

    // 0x14229d450: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xdaa5000;

    // 0x14229d467: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1489cb4d;

    // 0x14229d493: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x7e;
    *(uint8_t*)0x7fff001fecd6 = 0xab;
    *(uint8_t*)0x7fff001fecd5 = 0xd5;
    *(uint8_t*)0x7fff001fecd4 = 0x69;
    *(uint8_t*)0x7fff001fecd3 = 0xd2;
    *(uint8_t*)0x7fff001fecd2 = 0x18;
    *(uint8_t*)0x7fff001fecd1 = 0x4c;
    *(uint64_t*)0x7fff001fecd0 = v4572;

    // 0x14229d4a2: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x1a;
    *(uint8_t*)0x7fff001fecf6 = 0x91;
    *(uint8_t*)0x7fff001fecf5 = 0x39;
    *(uint8_t*)0x7fff001fecf4 = 0x69;
    *(uint8_t*)0x7fff001fecf3 = 0xad;
    *(uint8_t*)0x7fff001fecf2 = 0xaa;
    *(uint8_t*)0x7fff001fecf1 = 0x50;
    *(uint64_t*)0x7fff001fecf0 = v4459;

    // 0x14229d4ad: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xdaa5000;

    // 0x14229d4c0: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1489cb4d;

    // 0x14229d4e9: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x7e;
    *(uint8_t*)0x7fff001fecfe = 0xab;
    *(uint8_t*)0x7fff001fecfd = 0xd5;
    *(uint8_t*)0x7fff001fecfc = 0x69;
    *(uint8_t*)0x7fff001fecfb = 0xd2;
    *(uint8_t*)0x7fff001fecfa = 0x18;
    *(uint8_t*)0x7fff001fecf9 = 0x4c;
    *(uint64_t*)0x7fff001fecf8 = v4703;

    // 0x14229d4fc: cmp edx, eax
    *(bytes<0>*)<sym> = 0xdaa5000;

    // 0x14229d510: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1489cb4d;

    // 0x14229d553: cmp rcx, rsi
    *(bytes<0>*)<sym> = t386;

    // 0x14229d556: adc eax, 0
    *(bytes<0>*)<sym> = t387;

    // 0x14229d589: cmp r12, rax
    *(bytes<0>*)<sym> = 0x44da4563124af668;

    // 0x14229d66d: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5039;

    // 0x14229d6b0: mov dword ptr [rbp - 0x58], r9d
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = 0x1;
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x14229d6ef: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14229d6f6: mov dword ptr [rbp - 0x54], esi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint32_t*)0x7fff001feddc = 0x1;

    // 0x14229d70e: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5374;

    // 0x14229d730: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xec;
    *(uint64_t*)0x7fff001fed10 = v5425;

    // 0x14229d7b4: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4943;

    // 0x14229d7bf: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0xb5;
    *(uint64_t*)0x7fff001fed18 = v5577;

    // 0x14229d878: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3;
    *(uint64_t*)0x7fff001fed28 = v5794;

    // 0x14229d882: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x2d;
    *(uint8_t*)0x7fff001fedf6 = 0x27;
    *(uint8_t*)0x7fff001fedf5 = 0x9d;
    *(uint8_t*)0x7fff001fedf4 = 0x38;
    *(uint8_t*)0x7fff001fedf3 = 0x90;
    *(uint8_t*)0x7fff001fedf2 = 0x2e;
    *(uint8_t*)0x7fff001fedf1 = 0x4e;
    *(uint64_t*)0x7fff001fedf0 = v5809;

    // 0x14229d8d5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xad7fb050cf9e9bb8;

    // 0x14229d8e5: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5925;

    // 0x14229d9b6: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v6157;

    // 0x14229d9c1: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0xfe;
    *(uint8_t*)0x7fff001fed3e = 0x7f;
    *(uint8_t*)0x7fff001fed3d = 0xf7;
    *(uint8_t*)0x7fff001fed3c = 0xfe;
    *(uint8_t*)0x7fff001fed3b = 0xef;
    *(uint8_t*)0x7fff001fed3a = 0xfb;
    *(uint8_t*)0x7fff001fed39 = 0xaf;
    *(uint64_t*)0x7fff001fed38 = v6174;

    // 0x14229da0c: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x66;
    *(uint8_t*)0x7fff001fed46 = 0x7d;
    *(uint8_t*)0x7fff001fed45 = 0x88;
    *(uint8_t*)0x7fff001fed44 = 0x54;
    *(uint8_t*)0x7fff001fed43 = 0x5;
    *(uint8_t*)0x7fff001fed42 = 0xee;
    *(uint8_t*)0x7fff001fed41 = 0xb8;
    *(uint64_t*)0x7fff001fed40 = v6268;

    // 0x14229da44: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6332;

    // 0x14229da52: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x58;
    *(uint8_t*)0x7fff001fed06 = 0x49;
    *(uint8_t*)0x7fff001fed05 = 0x53;
    *(uint8_t*)0x7fff001fed04 = 0x35;
    *(uint8_t*)0x7fff001fed03 = 0xbb;
    *(uint8_t*)0x7fff001fed02 = 0xb;
    *(uint8_t*)0x7fff001fed01 = 0xc3;
    *(uint64_t*)0x7fff001fed00 = v6361;

    // 0x14229daac: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x54;
    *(uint8_t*)0x7fff001fed0e = 0xdc;
    *(uint8_t*)0x7fff001fed0d = 0xe9;
    *(uint8_t*)0x7fff001fed0c = 0xee;
    *(uint8_t*)0x7fff001fed0b = 0xe3;
    *(uint8_t*)0x7fff001fed0a = 0x16;
    *(uint8_t*)0x7fff001fed09 = 0xfd;
    *(uint64_t*)0x7fff001fed08 = v6470;

    // 0x14229dacc: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6511;

    // 0x14229db4d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6660;

    // 0x14229db76: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6713;

    // 0x14229db8e: cmp rdx, rcx
    *(bytes<0>*)<sym> = t388;

    // 0x14229db91: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t389;
    *(uint8_t*)0x7fff001fee2f = t389;

    // 0x14229dbce: cmp r11, rcx
    *(bytes<0>*)<sym> = t390;

    // 0x14229dbd5: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = t391;
    *(uint8_t*)0x7fff001fee2c = t391;

    // 0x14229dc12: cmp r11, rcx
    *(bytes<0>*)<sym> = t392;

    // 0x14229dc18: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t393;
    *(uint8_t*)0x7fff001fee2d = t393;

    // 0x14229dc4a: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t394;
    *(uint8_t*)0x7fff001fed26 = t395;
    *(uint8_t*)0x7fff001fed25 = t396;
    *(uint8_t*)0x7fff001fed24 = t397;
    *(uint8_t*)0x7fff001fed23 = t398;
    *(uint8_t*)0x7fff001fed22 = t399;
    *(uint8_t*)0x7fff001fed21 = t400;
    *(uint64_t*)0x7fff001fed20 = v6950;

    // 0x14229dc88: movzx r13d, r14b
    *(bytes<0>*)<sym> = t401;
    *(bytes<0>*)<sym> = t402;

    // 0x14229dc8c: and r13d, r12d
    *(bytes<0>*)<sym> = t403;

    // 0x14229dc93: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = t404;
    *(uint8_t*)0x7fff001fed36 = t405;
    *(uint8_t*)0x7fff001fed35 = t406;
    *(uint8_t*)0x7fff001fed34 = t407;
    *(uint8_t*)0x7fff001fed33 = t408;
    *(uint8_t*)0x7fff001fed32 = t409;
    *(uint8_t*)0x7fff001fed31 = t410;
    *(uint64_t*)0x7fff001fed30 = v7057;

    // 0x14229dc9d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t411;
    *(uint8_t*)0x7fff001fed9e = t412;
    *(uint8_t*)0x7fff001fed9d = t413;
    *(uint8_t*)0x7fff001fed9c = t414;
    *(uint8_t*)0x7fff001fed9b = t415;
    *(uint8_t*)0x7fff001fed9a = t416;
    *(uint8_t*)0x7fff001fed99 = t417;
    *(uint64_t*)0x7fff001fed98 = v7079;

    // 0x14229dcf2: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7157;

    // 0x14229dd18: and r8d, 0x3d763d
    *(bytes<0>*)<sym> = t418;

    // 0x14229dd1f: cmp rcx, rsi
    *(bytes<0>*)<sym> = t419;

    // 0x14229dd22: adc edi, 0
    *(bytes<0>*)<sym> = t420;

    // 0x14229dd28: cmp rcx, rdx
    *(bytes<0>*)<sym> = t421;

    // 0x14229dd2b: sbb edi, r8d
    *(bytes<0>*)<sym> = t422;

    // 0x14229dd2e: add edi, 0xff9ebb1e
    *(bytes<0>*)<sym> = t423;

    // 0x14229dd7a: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7356;

    // 0x14229ddbd: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t424;
    *(uint8_t*)0x7fff001fee06 = t425;
    *(uint8_t*)0x7fff001fee05 = t426;
    *(uint8_t*)0x7fff001fee04 = t427;
    *(uint8_t*)0x7fff001fee03 = t428;
    *(uint8_t*)0x7fff001fee02 = t429;
    *(uint8_t*)0x7fff001fee01 = t430;
    *(uint64_t*)0x7fff001fee00 = v7441;

    // 0x14229ddf7: cmp r15, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x14229de2f: cmp qword ptr [rbp - 0xe8], r8
    *(bytes<0>*)<sym> = v7356;

    // 0x14229de3a: cmp rax, r8
    *(bytes<0>*)<sym> = v7491;

    // 0x14229de5f: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14229de8d: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xb5;
    *(uint64_t*)0x7fff001ff008 = v7741;

    // 0x14229ded0: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xf0;
    *(uint64_t*)0x7fff001fee00 = v7819;

    // 0x14229dee5: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t431;
    *(uint8_t*)0x7fff001fedbe = t432;
    *(uint8_t*)0x7fff001fedbd = t433;
    *(uint8_t*)0x7fff001fedbc = t434;
    *(uint8_t*)0x7fff001fedbb = t435;
    *(uint8_t*)0x7fff001fedba = t436;
    *(uint8_t*)0x7fff001fedb9 = t437;
    *(uint64_t*)0x7fff001fedb8 = v7456;

    // 0x14229df19: mov qword ptr [r11], rdx
    *(uint8_t*)0x7fff001fee47 = t438;
    *(uint8_t*)0x7fff001fee46 = t439;
    *(uint8_t*)0x7fff001fee45 = t440;
    *(uint8_t*)0x7fff001fee44 = t441;
    *(uint8_t*)0x7fff001fee43 = t442;
    *(uint8_t*)0x7fff001fee42 = t443;
    *(uint8_t*)0x7fff001fee41 = t444;
    *(uint64_t*)0x7fff001fee40 = v7896;

    // 0x14229df1c: mov qword ptr [r11 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t445;
    *(uint8_t*)0x7fff001fee4e = t446;
    *(uint8_t*)0x7fff001fee4d = t447;
    *(uint8_t*)0x7fff001fee4c = t448;
    *(uint8_t*)0x7fff001fee4b = t449;
    *(uint8_t*)0x7fff001fee4a = t450;
    *(uint8_t*)0x7fff001fee49 = t451;
    *(uint64_t*)0x7fff001fee48 = v7794;

    // 0x14229df20: mov qword ptr [r11 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t452;
    *(uint8_t*)0x7fff001fee76 = t453;
    *(uint8_t*)0x7fff001fee75 = t454;
    *(uint8_t*)0x7fff001fee74 = t455;
    *(uint8_t*)0x7fff001fee73 = t456;
    *(uint8_t*)0x7fff001fee72 = t457;
    *(uint8_t*)0x7fff001fee71 = t458;
    *(uint64_t*)0x7fff001fee70 = v7865;

    // 0x14229df56: mov qword ptr [r11 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t459;
    *(uint8_t*)0x7fff001fee8e = t460;
    *(uint8_t*)0x7fff001fee8d = t461;
    *(uint8_t*)0x7fff001fee8c = t462;
    *(uint8_t*)0x7fff001fee8b = t463;
    *(uint8_t*)0x7fff001fee8a = t464;
    *(uint8_t*)0x7fff001fee89 = t465;
    *(uint64_t*)0x7fff001fee88 = v7993;

    // 0x14229df6f: mov qword ptr [r11 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t466;
    *(uint8_t*)0x7fff001fee96 = t467;
    *(uint8_t*)0x7fff001fee95 = t468;
    *(uint8_t*)0x7fff001fee94 = t469;
    *(uint8_t*)0x7fff001fee93 = t470;
    *(uint8_t*)0x7fff001fee92 = t471;
    *(uint8_t*)0x7fff001fee91 = t472;
    *(uint64_t*)0x7fff001fee90 = v8028;

    // 0x14229df8b: mov qword ptr [r11 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t473;
    *(uint8_t*)0x7fff001feece = t474;
    *(uint8_t*)0x7fff001feecd = t475;
    *(uint8_t*)0x7fff001feecc = t476;
    *(uint8_t*)0x7fff001feecb = t477;
    *(uint8_t*)0x7fff001feeca = t478;
    *(uint8_t*)0x7fff001feec9 = t479;
    *(uint64_t*)0x7fff001feec8 = v8063;

    // 0x14229dfab: mov qword ptr [r11 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t480;
    *(uint8_t*)0x7fff001feeee = t481;
    *(uint8_t*)0x7fff001feeed = t482;
    *(uint8_t*)0x7fff001feeec = t483;
    *(uint8_t*)0x7fff001feeeb = t484;
    *(uint8_t*)0x7fff001feeea = t485;
    *(uint8_t*)0x7fff001feee9 = t486;
    *(uint64_t*)0x7fff001feee8 = v8092;

    // 0x14229dfde: movzx eax, al
    *(bytes<0>*)<sym> = t487;
    *(bytes<0>*)<sym> = t488;

    // 0x14229dfe5: and eax, edx
    *(bytes<0>*)<sym> = t489;

    // 0x14229dff7: or eax, edx
    *(bytes<0>*)<sym> = t490;

    // 0x14229e003: or eax, r14d
    *(bytes<0>*)<sym> = t491;

    // 0x14229e016: mov qword ptr [r11 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = t492;
    *(uint8_t*)0x7fff001fef26 = t493;
    *(uint8_t*)0x7fff001fef25 = t494;
    *(uint8_t*)0x7fff001fef24 = t495;
    *(uint8_t*)0x7fff001fef23 = t496;
    *(uint8_t*)0x7fff001fef22 = t497;
    *(uint8_t*)0x7fff001fef21 = t498;
    *(uint64_t*)0x7fff001fef20 = v8247;

    // 0x14229e01d: mov qword ptr [r11 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = t499;
    *(uint8_t*)0x7fff001fef1e = t500;
    *(uint8_t*)0x7fff001fef1d = t501;
    *(uint8_t*)0x7fff001fef1c = t502;
    *(uint8_t*)0x7fff001fef1b = t503;
    *(uint8_t*)0x7fff001fef1a = t504;
    *(uint8_t*)0x7fff001fef19 = t505;
    *(uint64_t*)0x7fff001fef18 = v8239;

    // 0x14229e06b: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0xfffffffffc000001;

    // 0x14229e074: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x97ffffff;

    // 0x14229e096: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t506;
    *(uint8_t*)0x7fff001fef2e = t507;
    *(uint8_t*)0x7fff001fef2d = t508;
    *(uint8_t*)0x7fff001fef2c = t509;
    *(uint8_t*)0x7fff001fef2b = t510;
    *(uint8_t*)0x7fff001fef2a = t511;
    *(uint8_t*)0x7fff001fef29 = t512;
    *(uint64_t*)0x7fff001fef28 = v8428;

    // 0x14229e11d: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t513;
    *(uint8_t*)0x7fff001fef36 = t514;
    *(uint8_t*)0x7fff001fef35 = t515;
    *(uint8_t*)0x7fff001fef34 = t516;
    *(uint8_t*)0x7fff001fef33 = t517;
    *(uint8_t*)0x7fff001fef32 = t518;
    *(uint8_t*)0x7fff001fef31 = t519;
    *(uint64_t*)0x7fff001fef30 = v8587;

    // 0x14229e13c: mov qword ptr [r11 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t520;
    *(uint8_t*)0x7fff001fef3e = t521;
    *(uint8_t*)0x7fff001fef3d = t522;
    *(uint8_t*)0x7fff001fef3c = t523;
    *(uint8_t*)0x7fff001fef3b = t524;
    *(uint8_t*)0x7fff001fef3a = t525;
    *(uint8_t*)0x7fff001fef39 = t526;
    *(uint64_t*)0x7fff001fef38 = v8622;

    // 0x14229e158: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x5e;
    *(uint8_t*)0x7fff001fee0e = 0x8a;
    *(uint8_t*)0x7fff001fee0d = 0x4c;
    *(uint8_t*)0x7fff001fee0c = 0x27;
    *(uint8_t*)0x7fff001fee0b = 0xac;
    *(uint8_t*)0x7fff001fee0a = 0x1b;
    *(uint8_t*)0x7fff001fee09 = 0xaf;
    *(uint64_t*)0x7fff001fee08 = v8649;

    // 0x14229e1e2: mov qword ptr [r11 + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t527;
    *(uint8_t*)0x7fff001fef46 = t528;
    *(uint8_t*)0x7fff001fef45 = t529;
    *(uint8_t*)0x7fff001fef44 = t530;
    *(uint8_t*)0x7fff001fef43 = t531;
    *(uint8_t*)0x7fff001fef42 = t532;
    *(uint8_t*)0x7fff001fef41 = t533;
    *(uint64_t*)0x7fff001fef40 = v8792;

    // 0x14229e201: mov qword ptr [r11 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t534;
    *(uint8_t*)0x7fff001fef66 = t535;
    *(uint8_t*)0x7fff001fef65 = t536;
    *(uint8_t*)0x7fff001fef64 = t537;
    *(uint8_t*)0x7fff001fef63 = t538;
    *(uint8_t*)0x7fff001fef62 = t539;
    *(uint8_t*)0x7fff001fef61 = t540;
    *(uint64_t*)0x7fff001fef60 = v8827;

    // 0x14229e220: mov qword ptr [r11 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t541;
    *(uint8_t*)0x7fff001fef96 = t542;
    *(uint8_t*)0x7fff001fef95 = t543;
    *(uint8_t*)0x7fff001fef94 = t544;
    *(uint8_t*)0x7fff001fef93 = t545;
    *(uint8_t*)0x7fff001fef92 = t546;
    *(uint8_t*)0x7fff001fef91 = t547;
    *(uint64_t*)0x7fff001fef90 = v8862;

    // 0x14229e23f: mov qword ptr [r11 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t548;
    *(uint8_t*)0x7fff001fef9e = t549;
    *(uint8_t*)0x7fff001fef9d = t550;
    *(uint8_t*)0x7fff001fef9c = t551;
    *(uint8_t*)0x7fff001fef9b = t552;
    *(uint8_t*)0x7fff001fef9a = t553;
    *(uint8_t*)0x7fff001fef99 = t554;
    *(uint64_t*)0x7fff001fef98 = v8897;

    // 0x14229e277: mov qword ptr [r11 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t555;
    *(uint8_t*)0x7fff001fefb6 = t556;
    *(uint8_t*)0x7fff001fefb5 = t557;
    *(uint8_t*)0x7fff001fefb4 = t558;
    *(uint8_t*)0x7fff001fefb3 = t559;
    *(uint8_t*)0x7fff001fefb2 = t560;
    *(uint8_t*)0x7fff001fefb1 = t561;
    *(uint64_t*)0x7fff001fefb0 = v8996;

    // 0x14229e2e2: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t562;
    *(uint8_t*)0x7fff001fefde = t563;
    *(uint8_t*)0x7fff001fefdd = t564;
    *(uint8_t*)0x7fff001fefdc = t565;
    *(uint8_t*)0x7fff001fefdb = t566;
    *(uint8_t*)0x7fff001fefda = t567;
    *(uint8_t*)0x7fff001fefd9 = t568;
    *(uint64_t*)0x7fff001fefd8 = v9113;

    // 0x14229e304: mov qword ptr [r11 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9143;

    // 0x14229e33f: mov qword ptr [r11 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v9198;

    // 0x1403fddbe: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xdd;
    *(uint64_t*)0x7fff001fee38 = 0x1403fddc3;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    *(bytes<0>*)<sym> = t569;

    // 0x1403fddcb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xdd;
    *(uint64_t*)0x7fff001feff8 = 0x1403fddcf;

    // 0x14000b5aa: push r14
    *(uint8_t*)0x7fff001feff7 = t570;
    *(uint8_t*)0x7fff001feff6 = t571;
    *(uint8_t*)0x7fff001feff5 = t572;
    *(uint8_t*)0x7fff001feff4 = t573;
    *(uint8_t*)0x7fff001feff3 = t574;
    *(uint8_t*)0x7fff001feff2 = t575;
    *(uint8_t*)0x7fff001feff1 = t576;
    *(uint64_t*)0x7fff001feff0 = v9417;

    // 0x14000b5ac: push rsi
    *(uint8_t*)0x7fff001fefef = t577;
    *(uint8_t*)0x7fff001fefee = t578;
    *(uint8_t*)0x7fff001fefed = t579;
    *(uint8_t*)0x7fff001fefec = t580;
    *(uint8_t*)0x7fff001fefeb = t581;
    *(uint8_t*)0x7fff001fefea = t582;
    *(uint8_t*)0x7fff001fefe9 = t583;
    *(uint64_t*)0x7fff001fefe8 = v9425;

    // 0x14000b5ad: push rdi
    *(uint8_t*)0x7fff001fefe7 = t584;
    *(uint8_t*)0x7fff001fefe6 = t585;
    *(uint8_t*)0x7fff001fefe5 = t586;
    *(uint8_t*)0x7fff001fefe4 = t587;
    *(uint8_t*)0x7fff001fefe3 = t588;
    *(uint8_t*)0x7fff001fefe2 = t589;
    *(uint8_t*)0x7fff001fefe1 = t590;
    *(uint64_t*)0x7fff001fefe0 = v9458;

    // 0x14000b5ae: push rbx
    *(uint8_t*)0x7fff001fefdf = t591;
    *(uint8_t*)0x7fff001fefde = t592;
    *(uint8_t*)0x7fff001fefdd = t593;
    *(uint8_t*)0x7fff001fefdc = t594;
    *(uint8_t*)0x7fff001fefdb = t595;
    *(uint8_t*)0x7fff001fefda = t596;
    *(uint8_t*)0x7fff001fefd9 = t597;
    *(uint64_t*)0x7fff001fefd8 = v9456;

    // 0x14000b5f6: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001ff087 = t598;
    *(uint8_t*)0x7fff001ff086 = t599;
    *(uint8_t*)0x7fff001ff085 = t600;
    *(uint8_t*)0x7fff001ff084 = t601;
    *(uint8_t*)0x7fff001ff083 = t602;
    *(uint8_t*)0x7fff001ff082 = t603;
    *(uint8_t*)0x7fff001ff081 = t604;
    *(uint64_t*)0x7fff001ff080 = v9604;

    // 0x14000b631: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xb6;
    *(uint64_t*)0x7fff001fefa8 = 0x14000b633;

    // 0x540a93c084094a9a: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t605;
    *(uint8_t*)0x540a93c084094a9a = t605;

    // 0x540a93c084094a9c: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t606;
    *(uint8_t*)0x540a93c084094a9a = t606;

    // 0x540a93c084094a9e: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t607;
    *(uint8_t*)0x540a93c084094a9a = t607;

    // 0x540a93c084094aa0: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t608;
    *(uint8_t*)0x540a93c084094a9a = t608;

    // 0x540a93c084094aa2: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t609;
    *(uint8_t*)0x540a93c084094a9a = t609;

    // 0x540a93c084094aa4: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t610;
    *(uint8_t*)0x540a93c084094a9a = t610;

    // 0x540a93c084094aa6: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t611;
    *(uint8_t*)0x540a93c084094a9a = t611;

    // 0x540a93c084094aa8: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t612;
    *(uint8_t*)0x540a93c084094a9a = t612;

    // 0x540a93c084094aaa: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t613;
    *(uint8_t*)0x540a93c084094a9a = t613;

    // 0x540a93c084094aac: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t614;
    *(uint8_t*)0x540a93c084094a9a = t614;

    // 0x540a93c084094aae: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t615;
    *(uint8_t*)0x540a93c084094a9a = t615;

    // 0x540a93c084094ab0: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t616;
    *(uint8_t*)0x540a93c084094a9a = t616;

    // 0x540a93c084094ab2: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t617;
    *(uint8_t*)0x540a93c084094a9a = t617;

    // 0x540a93c084094ab4: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t618;
    *(uint8_t*)0x540a93c084094a9a = t618;

    // 0x540a93c084094ab6: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t619;
    *(uint8_t*)0x540a93c084094a9a = t619;

    // 0x540a93c084094ab8: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t620;
    *(uint8_t*)0x540a93c084094a9a = t620;

    // 0x540a93c084094aba: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t621;
    *(uint8_t*)0x540a93c084094a9a = t621;

    // 0x540a93c084094abc: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t622;
    *(uint8_t*)0x540a93c084094a9a = t622;

    // 0x540a93c084094abe: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t623;
    *(uint8_t*)0x540a93c084094a9a = t623;

    // 0x540a93c084094ac0: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t624;
    *(uint8_t*)0x540a93c084094a9a = t624;

    // 0x540a93c084094ac2: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t625;
    *(uint8_t*)0x540a93c084094a9a = t625;

    // 0x540a93c084094ac4: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t626;
    *(uint8_t*)0x540a93c084094a9a = t626;

    // 0x540a93c084094ac6: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t627;
    *(uint8_t*)0x540a93c084094a9a = t627;

    // 0x540a93c084094ac8: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t628;
    *(uint8_t*)0x540a93c084094a9a = t628;

    // 0x540a93c084094aca: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t629;
    *(uint8_t*)0x540a93c084094a9a = t629;

    // 0x540a93c084094acc: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t630;
    *(uint8_t*)0x540a93c084094a9a = t630;

    // 0x540a93c084094ace: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t631;
    *(uint8_t*)0x540a93c084094a9a = t631;

    // 0x540a93c084094ad0: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t632;
    *(uint8_t*)0x540a93c084094a9a = t632;

    // 0x540a93c084094ad2: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t633;
    *(uint8_t*)0x540a93c084094a9a = t633;

    // 0x540a93c084094ad4: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t634;
    *(uint8_t*)0x540a93c084094a9a = t634;

    // 0x540a93c084094ad6: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t635;
    *(uint8_t*)0x540a93c084094a9a = t635;

    // 0x540a93c084094ad8: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t636;
    *(uint8_t*)0x540a93c084094a9a = t636;

    // 0x540a93c084094ada: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t637;
    *(uint8_t*)0x540a93c084094a9a = t637;

    // 0x540a93c084094adc: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t638;
    *(uint8_t*)0x540a93c084094a9a = t638;

    // 0x540a93c084094ade: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t639;
    *(uint8_t*)0x540a93c084094a9a = t639;

    // 0x540a93c084094ae0: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t640;
    *(uint8_t*)0x540a93c084094a9a = t640;

    // 0x540a93c084094ae2: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t641;
    *(uint8_t*)0x540a93c084094a9a = t641;

    // 0x540a93c084094ae4: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t642;
    *(uint8_t*)0x540a93c084094a9a = t642;

    // 0x540a93c084094ae6: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t643;
    *(uint8_t*)0x540a93c084094a9a = t643;

    // 0x540a93c084094ae8: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t644;
    *(uint8_t*)0x540a93c084094a9a = t644;

    // 0x540a93c084094aea: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t645;
    *(uint8_t*)0x540a93c084094a9a = t645;

    // 0x540a93c084094aec: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t646;
    *(uint8_t*)0x540a93c084094a9a = t646;

    // 0x540a93c084094aee: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t647;
    *(uint8_t*)0x540a93c084094a9a = t647;
```
