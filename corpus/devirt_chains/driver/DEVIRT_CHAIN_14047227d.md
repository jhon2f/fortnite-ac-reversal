# Devirtualized pseudocode — chain driver_14047227d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047227d` |
| seed | `0x8324cd407507080b` |
| insns_emulated | `4000` |
| expected_insns | `2068` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x54315af6d0202bd4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1952 |
| raw mem_writes | 5546 |
| stmts after lifting | 7498 |
| constant-only writes before fold | 5801 |
| constant-only writes after fold  | 5801 |
| byte-stores coalesced | 182 |
| stmts killed by DCE | 5119 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xb55e31ce8515b975
   rdx = 0x0
   r12 = 0x468e2db9874090e8
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x54315af6d0202bd6
```

## CSE common sub-expressions

```
    t1 = (v2909 * v2885)
    t2 = (v2932 * v2917)
    t3 = (v2934 + v2057)
    t4 = (v3405 >> 0x27)
    t5 = (v3428 & v3426)
    t6 = zext<?>(v3498)
    t7 = (v3511 >> 0x15)
    t8 = zext<?>(v3547)
    t9 = zext<?>(v3555)
   t10 = (v3563 >> 0x16)
   t11 = zext<?>(v3590)
   t12 = concat(0x0, (((~(v3619) & ~(v3623)) == 1) ? 0x1 : 0x0))
   t13 = zext<?>(v3644)
   t14 = zext<?>(v3655)
   t15 = zext<?>(v3681)
   t16 = (v3671 << 0x16)
   t17 = (v3689 | v3556)
   t18 = (v3726 >> 0x2b)
   t19 = (v3749 >> 0x2c)
   t20 = concat(0x0, (((~(v3767) & ~(v3771)) == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v3775)
   t22 = concat(0x0, ((v3790 == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v3794)
   t24 = zext<?>(v3802)
   t25 = zext<?>(v3881)
   t26 = zext<?>(v3890)
   t27 = (v3907 & v3696)
   t28 = (v3899 << 0x2c)
   t29 = (v3909 | v3916)
   t30 = (v3954 - v3071)
   t31 = (v3956 + v3947)
   t32 = (v3972 - v3071)
   t33 = (v4005 + v3997)
   t34 = (v5865 - v5867)
   t35 = -(v5867)
   t36 = zext<?>(v5963)
   t37 = zext<?>(v5966)
   t38 = zext<?>(v5974)
   t39 = zext<?>(v5985)
   t40 = zext<?>(v5990)
   t41 = zext<?>(v5998)
   t42 = zext<?>(v6007)
   t43 = zext<?>(v6010)
   t44 = zext<?>(v6019)
   t45 = (v6027 >> 0x17)
   t46 = zext<?>(v6038)
   t47 = concat(0x0, ((v6055 == 1) ? 0x1 : 0x0))
   t48 = concat(0x0, (((~(v6072) & ~(v6076)) == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v6080)
   t50 = zext<?>(v6091)
   t51 = zext<?>(v6096)
   t52 = zext<?>(v6104)
   t53 = zext<?>(v6113)
   t54 = zext<?>(v6122)
   t55 = (v6114 << 0x17)
   t56 = (v6020 | v6130)
   t57 = (v6144 >> 0x2e)
   t58 = (v6153 >> 0x2d)
   t59 = zext<?>(v6162)
   t60 = concat(0x0, ((v6179 == 1) ? 0x1 : 0x0))
   t61 = concat(0x0, ((v6199 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v6203)
   t63 = zext<?>(v6211)
   t64 = concat(0x0, (((~(v6228) & ~(v6232)) == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v6238)
   t66 = zext<?>(v6247)
   t67 = concat(0x0, ((v6270 == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v6274)
   t69 = zext<?>(v6282)
   t70 = zext<?>(v6290)
   t71 = zext<?>(v6299)
   t72 = zext<?>(v6308)
   t73 = (v6317 & v6137)
   t74 = zext<?>(v6326)
   t75 = (v6327 << 0x2e)
   t76 = (v6319 | v6335)
   t77 = (v6349 * v6342)
   t78 = (v6355 * v6342)
   t79 = (v6357 + v3058)
   t80 = (v5961 - v6452)
   t81 = (v6467 + v6459)
   t82 = -(v6564)
   t83 = (v6574 + v6564)
   t84 = (v6606 - v6599)
   t85 = (v6616 + v6608)
   t86 = (v6648 * v2917)
   t87 = (v6681 - v6670)
   t88 = (v6683 + v6691)
   t89 = (v6679 & 0xffffffffffffff00)
   t90 = (v6743 - v6670)
   t91 = (v6751 + v6691)
   t92 = (v6836 - v6829)
   t93 = (v6846 + v6838)
   t94 = (v6882 & v6878)
   t95 = (v6884 + v6884)
   t96 = (v6878 + v6880)
   t97 = (v6899 - v6891)
   t98 = (v6919 & v6921)
   t99 = (v6907 & v6921)
  t100 = (v6909 & v6921)
  t101 = (v6944 >> 0x27)
  t102 = (v6880 >> 0x26)
  t103 = zext<?>(v6960)
  t104 = concat(0x0, (((~(v6979) & ~(v6983)) == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v6987)
  t106 = zext<?>(v7110)
  t107 = zext<?>(v7119)
  t108 = zext<?>(v7128)
  t109 = (v7129 << 0x27)
  t110 = (v7137 | v6937)
  t111 = concat(extract<63:8>(v6937), 0xc8)
  t112 = concat(extract<63:8>(v6937), 0xc9)
  t113 = (v7176 - v7144)
  t114 = (v7186 + v7144)
  t115 = zext<?>(v7492)
  t116 = zext<?>(v7495)
  t117 = zext<?>(v7498)
  t118 = zext<?>(v7506)
  t119 = zext<?>(v7514)
  t120 = zext<?>(v7517)
  t121 = zext<?>(v7526)
  t122 = (v7534 >> 0x16)
  t123 = zext<?>(v7556)
  t124 = zext<?>(v7559)
  t125 = zext<?>(v7614)
  t126 = zext<?>(v7625)
  t127 = concat(0x0, ((v7642 == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v7650)
  t129 = (v7659 << 0x16)
  t130 = (v7527 | v7661)
  t131 = (v7675 >> 0x2c)
  t132 = zext<?>(v7691)
  t133 = concat(0x0, ((v7761 == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v7765)
  t135 = zext<?>(v7773)
  t136 = (v7782 << 0x2c)
  t137 = (v7668 & v7797)
  t138 = (v7799 | v7790)
  t139 = (v8052 ^ v8050)
  t140 = (v8056 * v8050)
  t141 = (v8067 >> 0x3c)
  t142 = (v8076 >> 0x20)
  t143 = (v8078 >> (zext<64>(extract<7:0>(v8069)) & 0x3f))
  t144 = (v8085 ^ v8063)
  t145 = (v8102 * v8050)
  t146 = (v8115 ^ v8113)
  t147 = (v8117 * v8113)
  t148 = (v8128 >> 0x3c)
  t149 = (v8137 >> 0x20)
  t150 = (v8139 >> (zext<64>(extract<7:0>(v8130)) & 0x3f))
  t151 = (v8146 ^ v8124)
  t152 = (v8153 * v8113)
  t153 = (v8109 ^ v8160)
  t154 = (v8171 ^ v8164)
  t155 = (v8193 ^ v8191)
  t156 = (v8206 * v8191)
  t157 = (v8217 >> 0x3c)
  t158 = (v8226 >> 0x20)
  t159 = (v8228 >> (zext<64>(extract<7:0>(v8219)) & 0x3f))
  t160 = (v8235 ^ v8213)
  t161 = (v8242 * v8191)
  t162 = (v8249 ^ v8160)
  t163 = (v8271 ^ v8253)
  t164 = (v8293 - v7806)
  t165 = (v8320 * v8333)
  t166 = (v8335 + v2050)
  t167 = (v8280 | v8173)
  t168 = concat(0x0, ((v8379 == 1) ? 0x1 : 0x0))
  t169 = (v8398 ^ v8383)
  t170 = (v8400 * v8383)
  t171 = (v8411 >> 0x3c)
  t172 = (v8420 >> 0x20)
  t173 = (v8422 >> (zext<64>(extract<7:0>(v8413)) & 0x3f))
  t174 = (v8429 ^ v8407)
  t175 = (v8436 * v8383)
  t176 = (v8443 ^ v8160)
  t177 = (v8454 ^ v8447)
  t178 = concat(0x0, ((v8461 == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v8478)
  t180 = (v8094 * v8479)
  t181 = (v8526 + v8486)
  t182 = (v8689 * v8490)
  t183 = (v8737 + v8745)
  t184 = (v8788 ^ v8786)
  t185 = (v8790 * v8786)
  t186 = (v8801 >> 0x3c)
  t187 = (v8810 >> 0x20)
  t188 = (v8812 >> (zext<64>(extract<7:0>(v8803)) & 0x3f))
  t189 = (v8819 ^ v8797)
  t190 = (v8837 ^ v8835)
  t191 = (v8839 * v8835)
  t192 = (v8850 >> 0x3c)
  t193 = (v8859 >> 0x20)
  t194 = (v8861 >> (zext<64>(extract<7:0>(v8852)) & 0x3f))
  t195 = (v8833 * v8786)
  t196 = (v8868 ^ v8846)
  t197 = (v8879 * v8835)
  t198 = (v8886 ^ v8875)
  t199 = (v8899 ^ v8897)
  t200 = (v8912 * v8897)
  t201 = (v8923 >> 0x3c)
  t202 = (v8932 >> 0x20)
  t203 = (v8934 >> (zext<64>(extract<7:0>(v8925)) & 0x3f))
  t204 = (v8948 ^ v8890)
  t205 = (v8941 ^ v8919)
  t206 = (v8957 * v8897)
  t207 = (v8964 ^ v8875)
  t208 = (v8988 ^ v8981)
  t209 = (v8990 | v8950)
  t210 = concat(0x0, ((v9034 == 1) ? 0x1 : 0x0))
  t211 = (v8784 ^ v9038)
  t212 = (v9040 * v9038)
  t213 = (v9051 >> 0x3c)
  t214 = (v9060 >> 0x20)
  t215 = (v9062 >> (zext<64>(extract<7:0>(v9053)) & 0x3f))
  t216 = (v9069 ^ v9047)
  t217 = (v9076 * v9038)
  t218 = (v9083 ^ v8968)
  t219 = concat(0x0, ((v9102 == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v9239)
  t221 = (v8776 * v9240)
  t222 = (v9262 + v9258)
  t223 = (v9286 + v9278)
  t224 = (v9841 ^ v9837)
  t225 = (v9843 * v9837)
  t226 = (v9854 >> 0x3c)
  t227 = (v9863 >> 0x20)
  t228 = (v9865 >> (zext<64>(extract<7:0>(v9856)) & 0x3f))
  t229 = (v9872 ^ v9850)
  t230 = (v9888 ^ v9886)
  t231 = (v9890 * v9886)
  t232 = (v9901 >> 0x3c)
  t233 = (v9910 >> 0x20)
  t234 = (v9912 >> (zext<64>(extract<7:0>(v9903)) & 0x3f))
  t235 = (v9879 * v9837)
  t236 = (v9919 ^ v9897)
  t237 = (v9930 * v9886)
  t238 = (v9926 ^ v9937)
  t239 = (v9950 ^ v9948)
  t240 = (v9952 * v9948)
  t241 = (v9963 >> 0x3c)
  t242 = (v9972 >> 0x20)
  t243 = (v9974 >> (zext<64>(extract<7:0>(v9965)) & 0x3f))
  t244 = (v9988 ^ v9941)
  t245 = (v9981 ^ v9959)
  t246 = (v10010 * v9948)
  t247 = (v10017 ^ v9937)
  t248 = (v10028 ^ v10021)
  t249 = (v10052 ^ v10050)
  t250 = (v10054 * v10050)
  t251 = (v10065 >> 0x3c)
  t252 = (v10074 >> 0x20)
  t253 = (v10076 >> (zext<64>(extract<7:0>(v10067)) & 0x3f))
  t254 = (v10083 ^ v10061)
  t255 = (v10090 * v10050)
  t256 = (v10097 ^ v9937)
  t257 = (v10108 ^ v10101)
  t258 = (v10170 | v9997)
  t259 = (v10172 | v10117)
  t260 = concat(0x0, ((v10191 == 1) ? 0x1 : 0x0))
  t261 = (v10199 ^ v10197)
  t262 = (v10201 * v10197)
  t263 = (v10212 >> 0x3c)
  t264 = (v10221 >> 0x20)
  t265 = (v10223 >> (zext<64>(extract<7:0>(v10214)) & 0x3f))
  t266 = (v10230 ^ v10208)
  t267 = (v10254 * v10197)
  t268 = (v10261 ^ v9937)
  t269 = (v10301 + v10293)
  t270 = (v10351 ^ v10349)
  t271 = (v10353 * v10349)
  t272 = (v10364 >> 0x3c)
  t273 = (v10373 >> 0x20)
  t274 = (v10375 >> (zext<64>(extract<7:0>(v10366)) & 0x3f))
  t275 = (v10382 ^ v10360)
  t276 = (v10389 * v10349)
  t277 = (v10396 ^ v8160)
  t278 = (v10429 ^ v10427)
  t279 = (v10431 * v10427)
  t280 = (v10442 >> 0x3c)
  t281 = (v10451 >> 0x20)
  t282 = (v10455 >> (zext<64>(extract<7:0>(v10444)) & 0x3f))
  t283 = (v10469 + v10419)
  t284 = (v10462 ^ v10453)
  t285 = (v10479 * v10427)
  t286 = (v10486 ^ v8875)
  t287 = (v10578 + v10570)
  t288 = (v12019 * v12021)
  t289 = (v12076 * v12058)
  t290 = (v12149 | v10030)
  t291 = (v12151 | v9990)
  t292 = concat(extract<63:8>(v12168), ((v12173 == 0) ? 0x1 : 0x0))
  t293 = (v12177 | v8273)
  t294 = concat(extract<63:8>(v12168), (((v12173 == 0) ? 0x1 : 0x0) | 0x1))
  t295 = (v12179 | v8173)
  t296 = concat(extract<63:8>(v12195), ((v12200 == 0) ? 0x1 : 0x0))
  t297 = concat(extract<63:8>(v12195), (((v12200 == 0) ? 0x1 : 0x0) | 0x1))
  t298 = zext<?>(v12212)
  t299 = zext<?>(v12216)
  t300 = zext<?>(v12219)
  t301 = (v12227 * v12160)
  t302 = (v12792 * v12794)
  t303 = (v12834 * v12794)
  t304 = (v12881 ^ v12877)
  t305 = (v12883 * v12877)
  t306 = (v12894 >> 0x3c)
  t307 = (v12903 >> 0x20)
  t308 = (v12905 >> (zext<64>(extract<7:0>(v12896)) & 0x3f))
  t309 = (v12912 ^ v12890)
  t310 = (v12919 * v12877)
  t311 = (v12932 ^ v12930)
  t312 = (v12934 * v12930)
  t313 = (v12945 >> 0x3c)
  t314 = (v12941 >> 0x20)
  t315 = (v12956 >> (zext<64>(extract<7:0>(v12949)) & 0x3f))
  t316 = (v12963 ^ v12947)
  t317 = (v12970 * v12930)
  t318 = (v12977 ^ v12926)
  t319 = (v12988 ^ v12981)
  t320 = (v13017 + v12990)
  t321 = (v13309 + v10265)
  t322 = (v13335 + v13327)
  t323 = (v13764 * v13762)
  t324 = (v13770 >> 0x20)
  t325 = (v13779 >> 0x3c)
  t326 = (v13772 >> (zext<64>(extract<7:0>(v13781)) & 0x3f))
  t327 = (v13788 ^ v13766)
  t328 = (v13797 * v13762)
  t329 = (v13804 ^ v13758)
  t330 = (v13829 * v13808)
  t331 = -(v13831)
  t332 = (v13847 * v13808)
  t333 = (v13853 ^ v13758)
  t334 = (v13855 ^ v13849)
  t335 = (v13869 * v13808)
  t336 = (v13875 - v13871)
  t337 = extract<63:56>(v2048)
  t338 = extract<55:48>(v2048)
  t339 = extract<47:40>(v2048)
  t340 = extract<39:32>(v2048)
  t341 = extract<31:24>(v2048)
  t342 = extract<23:16>(v2048)
  t343 = extract<15:8>(v2048)
  t344 = extract<63:56>(v2050)
  t345 = extract<55:48>(v2050)
  t346 = extract<47:40>(v2050)
  t347 = extract<39:32>(v2050)
  t348 = extract<31:24>(v2050)
  t349 = extract<23:16>(v2050)
  t350 = extract<15:8>(v2050)
  t351 = extract<63:56>(v2054)
  t352 = extract<55:48>(v2054)
  t353 = extract<47:40>(v2054)
  t354 = extract<39:32>(v2054)
  t355 = extract<31:24>(v2054)
  t356 = extract<23:16>(v2054)
  t357 = extract<15:8>(v2054)
  t358 = extract<63:56>(v2058)
  t359 = extract<55:48>(v2058)
  t360 = extract<47:40>(v2058)
  t361 = extract<39:32>(v2058)
  t362 = extract<31:24>(v2058)
  t363 = extract<23:16>(v2058)
  t364 = extract<15:8>(v2058)
  t365 = extract<63:56>(v2056)
  t366 = extract<55:48>(v2056)
  t367 = extract<47:40>(v2056)
  t368 = extract<39:32>(v2056)
  t369 = extract<31:24>(v2056)
  t370 = extract<23:16>(v2056)
  t371 = extract<15:8>(v2056)
  t372 = extract<63:56>(v2051)
  t373 = extract<55:48>(v2051)
  t374 = extract<47:40>(v2051)
  t375 = extract<39:32>(v2051)
  t376 = extract<31:24>(v2051)
  t377 = extract<23:16>(v2051)
  t378 = extract<15:8>(v2051)
  t379 = extract<63:56>(v2053)
  t380 = extract<55:48>(v2053)
  t381 = extract<47:40>(v2053)
  t382 = extract<39:32>(v2053)
  t383 = extract<31:24>(v2053)
  t384 = extract<23:16>(v2053)
  t385 = extract<15:8>(v2053)
  t386 = extract<63:56>(v2055)
  t387 = extract<55:48>(v2055)
  t388 = extract<47:40>(v2055)
  t389 = extract<39:32>(v2055)
  t390 = extract<31:24>(v2055)
  t391 = extract<23:16>(v2055)
  t392 = extract<15:8>(v2055)
  t393 = extract<63:56>(v2057)
  t394 = extract<55:48>(v2057)
  t395 = extract<47:40>(v2057)
  t396 = extract<39:32>(v2057)
  t397 = extract<31:24>(v2057)
  t398 = extract<23:16>(v2057)
  t399 = extract<15:8>(v2057)
  t400 = extract<63:56>(v2403)
  t401 = extract<55:48>(v2403)
  t402 = extract<47:40>(v2403)
  t403 = extract<39:32>(v2403)
  t404 = extract<31:24>(v2403)
  t405 = extract<23:16>(v2403)
  t406 = extract<15:8>(v2403)
  t407 = extract<63:56>(v2059)
  t408 = extract<55:48>(v2059)
  t409 = extract<47:40>(v2059)
  t410 = extract<39:32>(v2059)
  t411 = extract<31:24>(v2059)
  t412 = extract<23:16>(v2059)
  t413 = extract<15:8>(v2059)
  t414 = extract<63:56>(v2049)
  t415 = extract<55:48>(v2049)
  t416 = extract<47:40>(v2049)
  t417 = extract<39:32>(v2049)
  t418 = extract<31:24>(v2049)
  t419 = extract<23:16>(v2049)
  t420 = extract<15:8>(v2049)
  t421 = extract<63:56>(v2885)
  t422 = extract<55:48>(v2885)
  t423 = extract<47:40>(v2885)
  t424 = extract<39:32>(v2885)
  t425 = extract<31:24>(v2885)
  t426 = extract<23:16>(v2885)
  t427 = extract<15:8>(v2885)
  t428 = extract<63:56>(v2917)
  t429 = extract<55:48>(v2917)
  t430 = extract<47:40>(v2917)
  t431 = extract<39:32>(v2917)
  t432 = extract<31:24>(v2917)
  t433 = extract<23:16>(v2917)
  t434 = extract<15:8>(v2917)
  t435 = extract<63:56>(v2938)
  t436 = extract<55:48>(v2938)
  t437 = extract<47:40>(v2938)
  t438 = extract<39:32>(v2938)
  t439 = extract<31:24>(v2938)
  t440 = extract<23:16>(v2938)
  t441 = extract<15:8>(v2938)
  t442 = extract<63:56>(v3045)
  t443 = extract<55:48>(v3045)
  t444 = extract<47:40>(v3045)
  t445 = extract<39:32>(v3045)
  t446 = extract<31:24>(v3045)
  t447 = extract<23:16>(v3045)
  t448 = extract<15:8>(v3045)
  t449 = extract<63:56>(v3075)
  t450 = extract<55:48>(v3075)
  t451 = extract<47:40>(v3075)
  t452 = extract<39:32>(v3075)
  t453 = extract<31:24>(v3075)
  t454 = extract<23:16>(v3075)
  t455 = extract<15:8>(v3075)
  t456 = extract<63:56>(v3088)
  t457 = extract<55:48>(v3088)
  t458 = extract<47:40>(v3088)
  t459 = extract<39:32>(v3088)
  t460 = extract<31:24>(v3088)
  t461 = extract<23:16>(v3088)
  t462 = extract<15:8>(v3088)
  t463 = extract<63:56>(v3114)
  t464 = extract<55:48>(v3114)
  t465 = extract<47:40>(v3114)
  t466 = extract<39:32>(v3114)
  t467 = extract<31:24>(v3114)
  t468 = extract<23:16>(v3114)
  t469 = extract<15:8>(v3114)
  t470 = extract<63:56>(v3101)
  t471 = extract<55:48>(v3101)
  t472 = extract<47:40>(v3101)
  t473 = extract<39:32>(v3101)
  t474 = extract<31:24>(v3101)
  t475 = extract<23:16>(v3101)
  t476 = extract<15:8>(v3101)
  t477 = extract<31:0>(v3071)
  t478 = (v3498 & 0x3fffff)
  t479 = extract<31:0>(v3565)
  t480 = extract<63:56>(v3565)
  t481 = extract<55:48>(v3565)
  t482 = extract<47:40>(v3565)
  t483 = extract<39:32>(v3565)
  t484 = extract<31:24>(v3565)
  t485 = extract<23:16>(v3565)
  t486 = extract<15:8>(v3565)
  t487 = -(v3547)
  t488 = (v3590 + extract<31:0>(v3625))
  t489 = (v3644 & 0x3fffff)
  t490 = -(v3655)
  t491 = extract<31:0>((v3625 + v3565))
  t492 = (v3775 & 0x3fffff)
  t493 = (extract<31:0>(v3792) & extract<31:0>(v3625))
  t494 = (v3794 | extract<31:0>(v3773))
  t495 = extract<31:0>(v3751)
  t496 = (v3881 + v3802)
  t497 = extract<63:56>(v3923)
  t498 = extract<55:48>(v3923)
  t499 = extract<47:40>(v3923)
  t500 = extract<39:32>(v3923)
  t501 = extract<31:24>(v3923)
  t502 = extract<23:16>(v3923)
  t503 = extract<15:8>(v3923)
  t504 = extract<63:56>(v3071)
  t505 = extract<55:48>(v3071)
  t506 = extract<47:40>(v3071)
  t507 = extract<39:32>(v3071)
  t508 = extract<31:24>(v3071)
  t509 = extract<23:16>(v3071)
  t510 = extract<15:8>(v3071)
  t511 = extract<63:56>(v4027)
  t512 = extract<55:48>(v4027)
  t513 = extract<47:40>(v4027)
  t514 = extract<39:32>(v4027)
  t515 = extract<31:24>(v4027)
  t516 = extract<23:16>(v4027)
  t517 = extract<15:8>(v4027)
  t518 = extract<63:56>(v5942)
  t519 = extract<55:48>(v5942)
  t520 = extract<47:40>(v5942)
  t521 = extract<39:32>(v5942)
  t522 = extract<31:24>(v5942)
  t523 = extract<23:16>(v5942)
  t524 = extract<15:8>(v5942)
  t525 = extract<31:0>(v5961)
  t526 = (v5963 & 0x90e8)
  t527 = (v5966 + v5966)
  t528 = extract<31:0>((v5983 + v5961))
  t529 = (v5985 & 0x7fffff)
  t530 = -(v5974)
  t531 = extract<31:0>((v5999 + v5961))
  t532 = (v6007 + 0x4090e8)
  t533 = (v6010 & 0x7fffff)
  t534 = (extract<31:0>(v6036) & 0x36e61d)
  t535 = (v5990 - 0x4090e8)
  t536 = (v6019 - v5990)
  t537 = (extract<31:0>(v6029) + extract<31:0>(v6061))
  t538 = extract<31:0>((v6081 + v6089))
  t539 = (v6091 & 0x7fffff)
  t540 = (v6091 - v6038)
  t541 = (v6104 - extract<31:0>(v6078))
  t542 = (0x7fffff & v6113)
  t543 = (extract<31:0>(v6155) & 0x23471)
  t544 = (v6096 - 0x5b730e)
  t545 = (v6080 & 0x7fffff)
  t546 = (extract<31:0>(v6201) & extract<31:0>(v6061))
  t547 = (v6203 | extract<31:0>(v6185))
  t548 = (v6122 - v6096)
  t549 = (v6038 + extract<31:0>(v6078))
  t550 = -(v6238)
  t551 = (v6247 & 0x7fffff)
  t552 = (extract<31:0>(v6272) & extract<31:0>(v6078))
  t553 = (v6274 | extract<31:0>(v6234))
  t554 = (v6282 + v6162)
  t555 = (v6211 + extract<31:0>(v6146))
  t556 = (v6299 - v6290)
  t557 = (v6308 + 0x11a38)
  t558 = extract<63:56>(v6578)
  t559 = extract<55:48>(v6578)
  t560 = extract<47:40>(v6578)
  t561 = extract<39:32>(v6578)
  t562 = extract<31:24>(v6578)
  t563 = extract<23:16>(v6578)
  t564 = extract<15:8>(v6578)
  t565 = (extract<31:0>(v6953) & 0xe9a9e2)
  t566 = (v6937 - v6930)
  t567 = (extract<31:0>(v6985) | v6960)
  t568 = (v6930 - v6923)
  t569 = extract<63:56>(v7016)
  t570 = extract<55:48>(v7016)
  t571 = extract<47:40>(v7016)
  t572 = extract<39:32>(v7016)
  t573 = extract<31:24>(v7016)
  t574 = extract<23:16>(v7016)
  t575 = extract<15:8>(v7016)
  t576 = extract<63:56>(v6440)
  t577 = extract<55:48>(v6440)
  t578 = extract<47:40>(v6440)
  t579 = extract<39:32>(v6440)
  t580 = extract<31:24>(v6440)
  t581 = extract<23:16>(v6440)
  t582 = extract<15:8>(v6440)
  t583 = extract<63:56>(v7053)
  t584 = extract<55:48>(v7053)
  t585 = extract<47:40>(v7053)
  t586 = extract<39:32>(v7053)
  t587 = extract<31:24>(v7053)
  t588 = extract<23:16>(v7053)
  t589 = extract<15:8>(v7053)
  t590 = extract<63:56>(v6660)
  t591 = extract<55:48>(v6660)
  t592 = extract<47:40>(v6660)
  t593 = extract<39:32>(v6660)
  t594 = extract<31:24>(v6660)
  t595 = extract<23:16>(v6660)
  t596 = extract<15:8>(v6660)
  t597 = (extract<31:0>(v6946) + zext<?>(v6997))
  t598 = (v7110 - v6987)
  t599 = (v7119 + 0x174d4f1)
  t600 = extract<63:56>(v7190)
  t601 = extract<55:48>(v7190)
  t602 = extract<47:40>(v7190)
  t603 = extract<39:32>(v7190)
  t604 = extract<31:24>(v7190)
  t605 = extract<23:16>(v7190)
  t606 = extract<15:8>(v7190)
  t607 = extract<63:56>(v7442)
  t608 = extract<55:48>(v7442)
  t609 = extract<47:40>(v7442)
  t610 = extract<39:32>(v7442)
  t611 = extract<31:24>(v7442)
  t612 = extract<23:16>(v7442)
  t613 = extract<15:8>(v7442)
  t614 = extract<31:0>(v7469)
  t615 = (v7495 & 0x3fffff)
  t616 = (v7492 & 0x3fffff)
  t617 = (v7514 + 0x8)
  t618 = (v7517 & 0x3fffff)
  t619 = extract<63:56>(v7469)
  t620 = extract<55:48>(v7469)
  t621 = extract<47:40>(v7469)
  t622 = extract<39:32>(v7469)
  t623 = extract<31:24>(v7469)
  t624 = extract<23:16>(v7469)
  t625 = extract<15:8>(v7469)
  t626 = extract<31:0>(v7549)
  t627 = (v7556 & 0x3fffff)
  t628 = (v7614 & 0x3fffff)
  t629 = (v7526 - 0x8)
  t630 = (v7614 + extract<31:0>(v7648))
  t631 = extract<31:0>(v7677)
  t632 = (v7650 & 0x3fffff)
  t633 = (extract<31:0>(v7763) & extract<31:0>(v7648))
  t634 = (v7765 + v7691)
  t635 = extract<63:56>(v7806)
  t636 = extract<55:48>(v7806)
  t637 = extract<47:40>(v7806)
  t638 = extract<39:32>(v7806)
  t639 = extract<31:24>(v7806)
  t640 = extract<23:16>(v7806)
  t641 = extract<15:8>(v7806)
  t642 = extract<63:56>(v8029)
  t643 = extract<55:48>(v8029)
  t644 = extract<47:40>(v8029)
  t645 = extract<39:32>(v8029)
  t646 = extract<31:24>(v8029)
  t647 = extract<23:16>(v8029)
  t648 = extract<15:8>(v8029)
  t649 = extract<63:56>(v8173)
  t650 = extract<55:48>(v8173)
  t651 = extract<47:40>(v8173)
  t652 = extract<39:32>(v8173)
  t653 = extract<31:24>(v8173)
  t654 = extract<23:16>(v8173)
  t655 = extract<15:8>(v8173)
  t656 = extract<63:56>(v8054)
  t657 = extract<55:48>(v8054)
  t658 = extract<47:40>(v8054)
  t659 = extract<39:32>(v8054)
  t660 = extract<31:24>(v8054)
  t661 = extract<23:16>(v8054)
  t662 = extract<15:8>(v8054)
  t663 = extract<63:56>(v8160)
  t664 = extract<55:48>(v8160)
  t665 = extract<47:40>(v8160)
  t666 = extract<39:32>(v8160)
  t667 = extract<31:24>(v8160)
  t668 = extract<23:16>(v8160)
  t669 = extract<15:8>(v8160)
  t670 = extract<63:56>(v8273)
  t671 = extract<55:48>(v8273)
  t672 = extract<47:40>(v8273)
  t673 = extract<39:32>(v8273)
  t674 = extract<31:24>(v8273)
  t675 = extract<23:16>(v8273)
  t676 = extract<15:8>(v8273)
  t677 = extract<63:56>(v8320)
  t678 = extract<55:48>(v8320)
  t679 = extract<47:40>(v8320)
  t680 = extract<39:32>(v8320)
  t681 = extract<31:24>(v8320)
  t682 = extract<23:16>(v8320)
  t683 = extract<15:8>(v8320)
  t684 = extract<63:56>(v8339)
  t685 = extract<55:48>(v8339)
  t686 = extract<47:40>(v8339)
  t687 = extract<39:32>(v8339)
  t688 = extract<31:24>(v8339)
  t689 = extract<23:16>(v8339)
  t690 = extract<15:8>(v8339)
  t691 = extract<63:56>(v8456)
  t692 = extract<55:48>(v8456)
  t693 = extract<47:40>(v8456)
  t694 = extract<39:32>(v8456)
  t695 = extract<31:24>(v8456)
  t696 = extract<23:16>(v8456)
  t697 = extract<15:8>(v8456)
  t698 = (extract<31:0>(v8476) & extract<31:0>(v8381))
  t699 = extract<63:56>(v8479)
  t700 = extract<55:48>(v8479)
  t701 = extract<47:40>(v8479)
  t702 = extract<39:32>(v8479)
  t703 = extract<31:24>(v8478)
  t704 = extract<23:16>(v8478)
  t705 = extract<15:8>(v8478)
  t706 = extract<63:56>(v8784)
  t707 = extract<55:48>(v8784)
  t708 = extract<47:40>(v8784)
  t709 = extract<39:32>(v8784)
  t710 = extract<31:24>(v8784)
  t711 = extract<23:16>(v8784)
  t712 = extract<15:8>(v8784)
  t713 = extract<63:56>(v8875)
  t714 = extract<55:48>(v8875)
  t715 = extract<47:40>(v8875)
  t716 = extract<39:32>(v8875)
  t717 = extract<31:24>(v8875)
  t718 = extract<23:16>(v8875)
  t719 = extract<15:8>(v8875)
  t720 = (v9087 - v9094)
  t721 = extract<63:56>(v9119)
  t722 = extract<55:48>(v9119)
  t723 = extract<47:40>(v9119)
  t724 = extract<39:32>(v9119)
  t725 = extract<31:24>(v9119)
  t726 = extract<23:16>(v9119)
  t727 = extract<15:8>(v9119)
  t728 = extract<63:56>(v9145)
  t729 = extract<55:48>(v9145)
  t730 = extract<47:40>(v9145)
  t731 = extract<39:32>(v9145)
  t732 = extract<31:24>(v9145)
  t733 = extract<23:16>(v9145)
  t734 = extract<15:8>(v9145)
  t735 = extract<63:56>(v9158)
  t736 = extract<55:48>(v9158)
  t737 = extract<47:40>(v9158)
  t738 = extract<39:32>(v9158)
  t739 = extract<31:24>(v9158)
  t740 = extract<23:16>(v9158)
  t741 = extract<15:8>(v9158)
  t742 = extract<63:56>(v9184)
  t743 = extract<55:48>(v9184)
  t744 = extract<47:40>(v9184)
  t745 = extract<39:32>(v9184)
  t746 = extract<31:24>(v9184)
  t747 = extract<23:16>(v9184)
  t748 = extract<15:8>(v9184)
  t749 = (extract<31:0>(v9237) & extract<31:0>(v9036))
  t750 = extract<63:56>(v9240)
  t751 = extract<55:48>(v9240)
  t752 = extract<47:40>(v9240)
  t753 = extract<39:32>(v9240)
  t754 = extract<31:24>(v9239)
  t755 = extract<23:16>(v9239)
  t756 = extract<15:8>(v9239)
  t757 = extract<63:56>(v9990)
  t758 = extract<55:48>(v9990)
  t759 = extract<47:40>(v9990)
  t760 = extract<39:32>(v9990)
  t761 = extract<31:24>(v9990)
  t762 = extract<23:16>(v9990)
  t763 = extract<15:8>(v9990)
  t764 = extract<63:56>(v10030)
  t765 = extract<55:48>(v10030)
  t766 = extract<47:40>(v10030)
  t767 = extract<39:32>(v10030)
  t768 = extract<31:24>(v10030)
  t769 = extract<23:16>(v10030)
  t770 = extract<15:8>(v10030)
  t771 = extract<63:56>(v10110)
  t772 = extract<55:48>(v10110)
  t773 = extract<47:40>(v10110)
  t774 = extract<39:32>(v10110)
  t775 = extract<31:24>(v10110)
  t776 = extract<23:16>(v10110)
  t777 = extract<15:8>(v10110)
  t778 = extract<63:56>(v10241)
  t779 = extract<55:48>(v10241)
  t780 = extract<47:40>(v10241)
  t781 = extract<39:32>(v10241)
  t782 = extract<31:24>(v10241)
  t783 = extract<23:16>(v10241)
  t784 = extract<15:8>(v10241)
  t785 = extract<63:56>(v10265)
  t786 = extract<55:48>(v10265)
  t787 = extract<47:40>(v10265)
  t788 = extract<39:32>(v10265)
  t789 = extract<31:24>(v10265)
  t790 = extract<23:16>(v10265)
  t791 = extract<15:8>(v10265)
  t792 = extract<63:56>(v10490)
  t793 = extract<55:48>(v10490)
  t794 = extract<47:40>(v10490)
  t795 = extract<39:32>(v10490)
  t796 = extract<31:24>(v10490)
  t797 = extract<23:16>(v10490)
  t798 = extract<15:8>(v10490)
  t799 = extract<63:56>(v11112)
  t800 = extract<55:48>(v11112)
  t801 = extract<47:40>(v11112)
  t802 = extract<39:32>(v11112)
  t803 = extract<31:24>(v11112)
  t804 = extract<23:16>(v11112)
  t805 = extract<15:8>(v11112)
  t806 = extract<63:56>(v12033)
  t807 = extract<55:48>(v12033)
  t808 = extract<47:40>(v12033)
  t809 = extract<39:32>(v12033)
  t810 = extract<31:24>(v12033)
  t811 = extract<23:16>(v12033)
  t812 = extract<15:8>(v12033)
  t813 = (((v12173 == 0) ? 0x1 : 0x0) | 0x1)
  t814 = zext<?>(v12211)
  t815 = (((v12200 == 0) ? 0x1 : 0x0) | 0x1)
  t816 = zext<?>(v12215)
  t817 = (v12216 & v12212)
  t818 = extract<63:56>(v12554)
  t819 = extract<55:48>(v12554)
  t820 = extract<47:40>(v12554)
  t821 = extract<39:32>(v12554)
  t822 = extract<31:24>(v12554)
  t823 = extract<23:16>(v12554)
  t824 = extract<15:8>(v12554)
  t825 = extract<63:56>(v12141)
  t826 = extract<55:48>(v12141)
  t827 = extract<47:40>(v12141)
  t828 = extract<39:32>(v12141)
  t829 = extract<31:24>(v12141)
  t830 = extract<23:16>(v12141)
  t831 = extract<15:8>(v12141)
  t832 = extract<63:56>(v12263)
  t833 = extract<55:48>(v12263)
  t834 = extract<47:40>(v12263)
  t835 = extract<39:32>(v12263)
  t836 = extract<31:24>(v12263)
  t837 = extract<23:16>(v12263)
  t838 = extract<15:8>(v12263)
  t839 = extract<63:56>(v12858)
  t840 = extract<55:48>(v12858)
  t841 = extract<47:40>(v12858)
  t842 = extract<39:32>(v12858)
  t843 = extract<31:24>(v12858)
  t844 = extract<23:16>(v12858)
  t845 = extract<15:8>(v12858)
  t846 = extract<63:56>(v13636)
  t847 = extract<55:48>(v13636)
  t848 = extract<47:40>(v13636)
  t849 = extract<39:32>(v13636)
  t850 = extract<31:24>(v13636)
  t851 = extract<23:16>(v13636)
  t852 = extract<15:8>(v13636)
  t853 = extract<63:56>(v13644)
  t854 = extract<55:48>(v13644)
  t855 = extract<47:40>(v13644)
  t856 = extract<39:32>(v13644)
  t857 = extract<31:24>(v13644)
  t858 = extract<23:16>(v13644)
  t859 = extract<15:8>(v13644)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140075a77: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14143dedb: mov rbp, rsp
    rbp = v2770;

    // 0x14143dee5: mov r9, r12
    r9 = v2673;

    // 0x14143dee8: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14143def0: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14143deff: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14143df2a: mov r11, rdx
    r11 = v2842;

    // 0x14143df41: mov rsi, rax
    rsi = v2794;

    // 0x14143df57: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x14143df7d: imul r8, r10
    r8 = t1;

    // 0x14143df92: imul rsi, r8
    rsi = t2;

    // 0x14143df96: add rsi, qword ptr [r12 + 0x120]
    rsi = t3;

    // 0x14143dfcd: mov rbx, r11
    rbx = v2844;

    // 0x14143dfee: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x14143dff6: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x14143e00b: mov r12, qword ptr [r12 + 0x88]
    r12 = v2058;

    // 0x14143e013: mov r11, qword ptr [r9 + 0xf0]
    r11 = v2406;

    // 0x14143e01a: mov r8, qword ptr [r9 + 0x100]
    r8 = v2055;

    // 0x14143e028: mov r8, qword ptr [r9 + 0x150]
    r8 = v2403;

    // 0x14143e036: mov r10, qword ptr [r9 + 0x158]
    r10 = v2059;

    // 0x14143e044: mov r8, qword ptr [r9 + 0x170]
    r8 = v2049;

    // 0x14143e0af: mov r8, rdx
    r8 = v3240;

    // 0x14143e0b6: add rsi, rdi
    rsi = v3015;

    // 0x14143e0ea: sub rcx, rdx
    rcx = v3303;

    // 0x14143e0fd: add rsi, rdx
    rsi = v3329;

    // 0x14143e104: add rsi, rdi
    rsi = v3337;

    // 0x14143e10b: mov rdx, r11
    rdx = v3073;

    // 0x14143e112: mov rax, r11
    rax = v3073;

    // 0x14143e124: mov rcx, r10
    rcx = v3101;

    // 0x14143e127: shr rcx, 0x27
    rcx = t4;

    // 0x14143e12f: add rcx, rax
    rcx = v3401;

    // 0x14143e13c: mov rax, r10
    rax = v3101;

    // 0x14143e13f: and rax, rsi
    rax = t5;

    // 0x14143e148: mov rdi, rcx
    rdi = v3418;

    // 0x14143e153: add rcx, rax
    rcx = v3444;

    // 0x14143e15f: lea r9d, [rcx + r12]
    r9 = t6;

    // 0x14143e163: mov r11d, r9d
    r11 = t6;

    // 0x14143e166: sub r9d, eax
    r9 = t6;

    // 0x14143e169: mov rax, r12
    rax = v3071;

    // 0x14143e16c: shr rax, 0x15
    rax = t7;

    // 0x14143e170: mov rsi, rcx
    rsi = v3465;

    // 0x14143e185: and r11d, r15d
    r11 = t8;

    // 0x14143e188: and r9d, r15d
    r9 = t9;

    // 0x14143e18b: mov rbx, r12
    rbx = v3071;

    // 0x14143e18e: shr rbx, 0x16
    rbx = t10;

    // 0x14143e192: mov rax, rcx
    rax = v3465;

    // 0x14143e19f: add eax, ebx
    rax = t11;

    // 0x14143e1ae: seta r10b
    r10 = t12;

    // 0x14143e1bc: add eax, r10d
    rax = t13;

    // 0x14143e1bf: mov r11d, eax
    r11 = t13;

    // 0x14143e1c2: and r11d, r15d
    r11 = t14;

    // 0x14143e1c5: sub eax, esi
    rax = t13;

    // 0x14143e1c7: sub eax, r8d
    rax = t13;

    // 0x14143e1ca: mov r14d, eax
    r14 = t13;

    // 0x14143e1cd: and r14d, r15d
    r14 = t15;

    // 0x14143e1d0: shl rax, 0x16
    rax = t16;

    // 0x14143e1d4: or rax, r9
    rax = t17;

    // 0x14143e1da: mov r9, rcx
    r9 = v3465;

    // 0x14143e1e4: mov rdi, r12
    rdi = v3071;

    // 0x14143e1e7: shr rdi, 0x2b
    rdi = t18;

    // 0x14143e1f1: mov rdi, r12
    rdi = v3071;

    // 0x14143e1f4: shr rdi, 0x2c
    rdi = t19;

    // 0x14143e1fd: seta dl
    rdx = t20;

    // 0x14143e200: lea r13d, [r10 + rbx]
    r13 = t21;

    // 0x14143e20e: sete r15b
    r15 = t22;

    // 0x14143e212: and r15d, r10d
    r15 = t23;

    // 0x14143e215: or r15d, edx
    r15 = t24;

    // 0x14143e23b: add r9d, edi
    r9 = t25;

    // 0x14143e23e: add r9d, r15d
    r9 = t26;

    // 0x14143e241: sub r9d, r10d
    r9 = t26;

    // 0x14143e24e: and rcx, rax
    rcx = t27;

    // 0x14143e251: shl r9, 0x2c
    r9 = t28;

    // 0x14143e255: or rcx, r9
    rcx = t29;

    // 0x14143e258: mov rdx, rcx
    rdx = v3923;

    // 0x14143e26c: mov r13, qword ptr [rbp - 0x58]
    r13 = v2809;

    // 0x14143e273: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2796;

    // 0x14143e27a: sub rcx, r12
    rcx = t30;

    // 0x14143e27d: add rcx, rax
    rcx = t31;

    // 0x14143e280: mov rax, rdx
    rax = v3930;

    // 0x14143e283: sub rax, r12
    rax = t32;

    // 0x14143e28f: sub rcx, rax
    rcx = v3964;

    // 0x14143e29c: add r8, rcx
    r8 = t33;

    // 0x14143e29f: add rax, r12
    rax = v3071;

    // 0x14143e2a7: add r8, rax
    r8 = v4015;

    // 0x14143e2b4: mov r10, qword ptr [rbp - 0x38]
    r10 = v3073;

    // 0x14143e2b8: mov rdi, r10
    rdi = v4037;

    // 0x14143e2bb: xor rdi, rax
    rdi = v4035;

    // 0x14143e2c2: mov rcx, rdi
    rcx = v4048;

    // 0x14143e2c9: mov rdx, rdi
    rdx = v4048;

    // 0x14143e2dd: mov r9, r10
    r9 = v4037;

    // 0x14143e2e0: mov r15, r10
    r15 = v4037;

    // 0x14143e2e3: xor r9, rsi
    r9 = v4077;

    // 0x14143e2ea: mov rcx, r9
    rcx = v4090;

    // 0x14143e2f1: mov r10, r9
    r10 = v4090;

    // 0x14143e313: mov rdi, r15
    rdi = v4081;

    // 0x14143e316: xor rdi, rsi
    rdi = v4141;

    // 0x14143e31d: mov rcx, rdi
    rcx = v4152;

    // 0x14143e324: mov rax, rdi
    rax = v4152;

    // 0x14143e342: mov rdi, r15
    rdi = v4081;

    // 0x14143e345: xor rdi, rsi
    rdi = v4199;

    // 0x14143e34c: mov rcx, rdi
    rcx = v4210;

    // 0x14143e353: mov r9, rdi
    r9 = v4210;

    // 0x14143e3ab: mov r9, r15
    r9 = v4081;

    // 0x14143e3ae: xor r9, rsi
    r9 = v4319;

    // 0x14143e3b5: mov rcx, r9
    rcx = v4330;

    // 0x14143e3bc: mov r10, r9
    r10 = v4330;

    // 0x14143e3e2: mov r11, rdx
    r11 = v4394;

    // 0x14143e3ef: mov r10, qword ptr [rbp - 0x20]
    r10 = v3058;

    // 0x14143e3f3: mov rsi, r10
    rsi = v4400;

    // 0x14143e3fd: mov rcx, rsi
    rcx = v4411;

    // 0x14143e404: mov r9, rsi
    r9 = v4411;

    // 0x14143e40b: shr r9, cl
    r9 = v4426;

    // 0x14143e411: mov r14, r11
    r14 = v4440;

    // 0x14143e429: mov rdi, r10
    rdi = v4400;

    // 0x14143e42c: mov r11, r10
    r11 = v4400;

    // 0x14143e436: mov rcx, rdi
    rcx = v4484;

    // 0x14143e43d: mov rdx, rdi
    rdx = v4484;

    // 0x14143e46f: mov rcx, r10
    rcx = v4549;

    // 0x14143e476: mov r9, r10
    r9 = v4549;

    // 0x14143e494: mov r10, r11
    r10 = v4475;

    // 0x14143e497: mov rbx, r11
    rbx = v4475;

    // 0x14143e4a1: mov rcx, r10
    rcx = v4609;

    // 0x14143e4a8: mov r11, r10
    r11 = v4609;

    // 0x14143e4eb: mov r12, r13
    r12 = v3945;

    // 0x14143e4ee: mov r10, qword ptr [rbp - 0x30]
    r10 = v3155;

    // 0x14143e503: sub rdi, rax
    rdi = v4722;

    // 0x14143e518: mov r10, rcx
    r10 = v4747;

    // 0x14143e529: mov r9, rbx
    r9 = v4600;

    // 0x14143e533: mov rcx, r9
    rcx = v4778;

    // 0x14143e53a: mov r11, r9
    r11 = v4778;

    // 0x14143e555: add rdi, rax
    rdi = v4681;

    // 0x14143e558: mov rcx, r11
    rcx = v4818;

    // 0x14143e55b: sub rcx, rdi
    rcx = v4844;

    // 0x14143e575: mov rsi, r15
    rsi = v4081;

    // 0x14143e578: xor rsi, rdx
    rsi = v4864;

    // 0x14143e57f: mov rcx, rsi
    rcx = v4875;

    // 0x14143e586: mov r9, rsi
    r9 = v4875;

    // 0x14143e594: add rbx, rdi
    rbx = v4836;

    // 0x14143e5a8: mov rdi, r15
    rdi = v4081;

    // 0x14143e5ab: xor rdi, rsi
    rdi = v4927;

    // 0x14143e5b2: mov rcx, rdi
    rcx = v4938;

    // 0x14143e5b9: mov rdx, rdi
    rdx = v4938;

    // 0x14143e5d7: mov rdi, r15
    rdi = v4081;

    // 0x14143e5da: mov r14, r15
    r14 = v4081;

    // 0x14143e5dd: xor rdi, rsi
    rdi = v4985;

    // 0x14143e5e4: mov rcx, rdi
    rcx = v4998;

    // 0x14143e5eb: mov r11, rdi
    r11 = v4998;

    // 0x14143e602: mov r13, rcx
    r13 = v5029;

    // 0x14143e62d: mov r15, r12
    r15 = v4700;

    // 0x14143e630: mov r10, qword ptr [rbp - 0x10]
    r10 = v3240;

    // 0x14143e641: sub rdx, rbx
    rdx = v5100;

    // 0x14143e64f: mov rcx, r13
    rcx = v5036;

    // 0x14143e663: mov r11, r14
    r11 = v4989;

    // 0x14143e666: mov r13, r14
    r13 = v4989;

    // 0x14143e669: xor r11, rsi
    r11 = v5138;

    // 0x14143e670: mov rcx, r11
    rcx = v5151;

    // 0x14143e677: mov r14, r11
    r14 = v5151;

    // 0x14143e68b: mov r12, qword ptr [rbp - 0x28]
    r12 = v3349;

    // 0x14143e6c3: mov r10, rsi
    r10 = v5246;

    // 0x14143e6d0: mov r8, r13
    r8 = v5142;

    // 0x14143e6d3: xor r8, rsi
    r8 = v5255;

    // 0x14143e6da: mov rcx, r8
    rcx = v5266;

    // 0x14143e6e1: mov rdi, r8
    rdi = v5266;

    // 0x14143e6f5: mov r12, rbx
    r12 = v4908;

    // 0x14143e6f8: sub rdi, rbx
    rdi = v5306;

    // 0x14143e6fb: sub rdi, rdx
    rdi = v5315;

    // 0x14143e70c: mov rax, qword ptr [rbp - 0x20]
    rax = v3058;

    // 0x14143e710: mov r9, rax
    r9 = v5344;

    // 0x14143e71a: mov rcx, r9
    rcx = v5355;

    // 0x14143e721: mov r13, r9
    r13 = v5355;

    // 0x14143e749: mov r9, rax
    r9 = v5344;

    // 0x14143e753: mov rcx, r9
    rcx = v5416;

    // 0x14143e75a: mov rdi, r9
    rdi = v5416;

    // 0x14143e778: mov r9, rax
    r9 = v5344;

    // 0x14143e782: mov rcx, r9
    rcx = v5474;

    // 0x14143e789: mov r11, r9
    r11 = v5474;

    // 0x14143e7c4: mov r8, rax
    r8 = v5344;

    // 0x14143e7ce: mov rcx, r8
    rcx = v5557;

    // 0x14143e7d5: mov r9, r8
    r9 = v5557;

    // 0x14143e7f6: mov r11, r10
    r11 = v5253;

    // 0x14143e801: mov r10, qword ptr [rbp - 0x18]
    r10 = v2844;

    // 0x14143e80f: add rdi, r12
    rdi = v5313;

    // 0x14143e812: mov rdx, r12
    rdx = v5313;

    // 0x14143e81f: sub r9, rdi
    r9 = v5653;

    // 0x14143e82a: mov r15, r8
    r15 = v5663;

    // 0x14143e83b: mov r12, r8
    r12 = v5696;

    // 0x14143e84f: mov rcx, rax
    rcx = v5709;

    // 0x14143e856: mov r14, rax
    r14 = v5709;

    // 0x14143e86d: sub r14, rdx
    r14 = v5756;

    // 0x14143e870: sub r14, qword ptr [rbp - 0x40]
    r14 = v5763;

    // 0x14143e874: sub r14, rsi
    r14 = v5771;

    // 0x14143e877: sub r14, r9
    r14 = v5779;

    // 0x14143e887: add rdi, qword ptr [rbp - 0x80]
    rdi = v3032;

    // 0x14143e88b: add rdi, r9
    rdi = v5805;

    // 0x14143e8a3: add rcx, rax
    rcx = v5823;

    // 0x14143e8aa: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2885;

    // 0x14143e8ae: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3045;

    // 0x14143e8b5: sub rcx, rdx
    rcx = t34;

    // 0x14143e8b8: mov rax, r11
    rax = v5613;

    // 0x14143e8bb: mov r11, qword ptr [rbp - 0x60]
    r11 = v5110;

    // 0x14143e8bf: or rax, r11
    rax = v5879;

    // 0x14143e8c6: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3140;

    // 0x14143e8ca: sub rcx, rdx
    rcx = t35;

    // 0x14143e8cd: sub rcx, rax
    rcx = v5894;

    // 0x14143e8d4: add rcx, rax
    rcx = v5888;

    // 0x14143e8d7: add rdx, rcx
    rdx = v5867;

    // 0x14143e8e1: add rcx, rdx
    rcx = v5922;

    // 0x14143e8e8: mov r13, qword ptr [rbp - 0x70]
    r13 = v3071;

    // 0x14143e8ec: mov eax, r13d
    rax = t36;

    // 0x14143e8ef: and eax, 0x90e8
    rax = t37;

    // 0x14143e8f4: add eax, eax
    rax = t38;

    // 0x14143e8fb: lea ebx, [rdx + r13]
    rbx = t39;

    // 0x14143e904: and ebx, ecx
    rbx = t40;

    // 0x14143e906: neg eax
    rax = t41;

    // 0x14143e908: lea r8d, [rax + r13]
    r8 = t42;

    // 0x14143e90c: add r8d, 0x4090e8
    r8 = t43;

    // 0x14143e913: and r8d, ecx
    r8 = t44;

    // 0x14143e916: mov rdi, r13
    rdi = v5961;

    // 0x14143e919: shr rdi, 0x17
    rdi = t45;

    // 0x14143e91d: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3565;

    // 0x14143e924: and r10d, 0x36e61d
    r10 = t46;

    // 0x14143e92f: setb sil
    rsi = t47;

    // 0x14143e938: seta dl
    rdx = t48;

    // 0x14143e93b: add edi, esi
    rdi = t49;

    // 0x14143e943: lea ebx, [rdi + r9]
    rbx = t50;

    // 0x14143e947: mov eax, ebx
    rax = t50;

    // 0x14143e949: and eax, ecx
    rax = t51;

    // 0x14143e94b: sub ebx, r10d
    rbx = t52;

    // 0x14143e94e: sub ebx, edx
    rbx = t53;

    // 0x14143e950: and ecx, ebx
    rcx = t54;

    // 0x14143e952: shl rbx, 0x17
    rbx = t55;

    // 0x14143e956: or r8, rbx
    r8 = t56;

    // 0x14143e959: mov r14, r13
    r14 = v5961;

    // 0x14143e95c: shr r14, 0x2e
    r14 = t57;

    // 0x14143e960: mov r15, r13
    r15 = v5961;

    // 0x14143e963: shr r15, 0x2d
    r15 = t58;

    // 0x14143e967: and r15d, 0x23471
    r15 = t59;

    // 0x14143e973: setb bl
    rbx = t60;

    // 0x14143e97f: sete r9b
    r9 = t61;

    // 0x14143e983: and r9d, esi
    r9 = t62;

    // 0x14143e986: or r9d, ebx
    r9 = t63;

    // 0x14143e98d: seta sil
    rsi = t64;

    // 0x14143e991: mov rax, r10
    rax = v6039;

    // 0x14143e994: add eax, edx
    rax = t65;

    // 0x14143e996: neg eax
    rax = t66;

    // 0x14143e998: mov rcx, rax
    rcx = v6248;

    // 0x14143e9a3: sete al
    rax = t67;

    // 0x14143e9a6: and eax, edx
    rax = t68;

    // 0x14143e9a8: or eax, esi
    rax = t69;

    // 0x14143e9aa: add eax, r15d
    rax = t70;

    // 0x14143e9ad: add r9d, r14d
    r9 = t71;

    // 0x14143e9b0: sub r9d, eax
    r9 = t72;

    // 0x14143e9bd: and rax, r8
    rax = t73;

    // 0x14143e9c0: add r9d, 0x11a38
    r9 = t74;

    // 0x14143e9c7: shl r9, 0x2e
    r9 = t75;

    // 0x14143e9cb: or rax, r9
    rax = t76;

    // 0x14143e9d8: imul rdx, rax
    rdx = t77;

    // 0x14143e9e6: imul r9, rax
    r9 = t78;

    // 0x14143e9ea: add r9, qword ptr [rbp - 0x20]
    r9 = t79;

    // 0x14143e9ee: mov rax, qword ptr [rbp - 0x78]
    rax = v4704;

    // 0x14143e9f2: or rax, r11
    rax = v5879;

    // 0x14143e9f5: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5738;

    // 0x14143e9f9: or rsi, qword ptr [rbp - 0x10]
    rsi = v5663;

    // 0x14143e9fd: mov rcx, rax
    rcx = v6371;

    // 0x14143ea00: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4440;

    // 0x14143ea04: or rcx, rbx
    rcx = v6389;

    // 0x14143ea07: mov r12, qword ptr [rbp - 0x28]
    r12 = v5253;

    // 0x14143ea0b: or rcx, r12
    rcx = v6398;

    // 0x14143ea0e: or rcx, rsi
    rcx = v6380;

    // 0x14143ea11: mov r11, rsi
    r11 = v6380;

    // 0x14143ea18: mov r15, qword ptr [rbp - 0x30]
    r15 = v4747;

    // 0x14143ea1c: or rcx, r15
    rcx = v6427;

    // 0x14143ea23: add r9, rdx
    r9 = v6351;

    // 0x14143ea30: mov r10, qword ptr [rbp - 0x58]
    r10 = v2809;

    // 0x14143ea37: sub r13, rdx
    r13 = t80;

    // 0x14143ea44: add r8, r13
    r8 = t81;

    // 0x14143ea58: add rsi, r8
    rsi = v6479;

    // 0x14143ea5f: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5222;

    // 0x14143ea8b: or rdx, r11
    rdx = v6553;

    // 0x14143ea8e: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3073;

    // 0x14143ea92: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3923;

    // 0x14143ea99: sub rsi, rdi
    rsi = t82;

    // 0x14143ea9c: imul rsi, rdx
    rsi = v6566;

    // 0x14143eaa0: add rsi, rdi
    rsi = t83;

    // 0x14143eab4: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3075;

    // 0x14143eabb: sub rsi, rdx
    rsi = t84;

    // 0x14143eac8: add r8, rsi
    r8 = t85;

    // 0x14143eadc: add r11, r8
    r11 = v6628;

    // 0x14143eae9: imul rdx, qword ptr [rbp - 0xf8]
    rdx = t86;

    // 0x14143eaf1: mov r13, qword ptr [rbp - 0xf0]
    r13 = v2938;

    // 0x14143eafc: add r13, rdx
    r13 = v6650;

    // 0x14143eb0c: mov r8, r10
    r8 = v6450;

    // 0x14143eb0f: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3088;

    // 0x14143eb16: mov r14, rsi
    r14 = v6679;

    // 0x14143eb19: sub r14, rdx
    r14 = t87;

    // 0x14143eb26: add r14, rdi
    r14 = t88;

    // 0x14143eb29: mov r10, r15
    r10 = v6427;

    // 0x14143eb2c: or r10, rbx
    r10 = v6389;

    // 0x14143eb2f: or rax, r12
    rax = v6398;

    // 0x14143eb32: or rax, r10
    rax = v6703;

    // 0x14143eb39: and rsi, 0xffffffffffffff00
    rsi = t89;

    // 0x14143eb40: sub rsi, rax
    rsi = v6728;

    // 0x14143eb43: add rsi, qword ptr [rbp - 0xe8]
    rsi = v6735;

    // 0x14143eb4a: sub rsi, rdx
    rsi = t90;

    // 0x14143eb4d: add rsi, rdi
    rsi = t91;

    // 0x14143eb55: sub r14, rsi
    r14 = v6693;

    // 0x14143eb58: sub r14, rax
    r14 = v6771;

    // 0x14143eb5b: add rax, rdx
    rax = v6670;

    // 0x14143eb5e: add rax, rsi
    rax = v6787;

    // 0x14143eb6e: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5738;

    // 0x14143eb76: add rdi, r14
    rdi = v6815;

    // 0x14143eb86: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3101;

    // 0x14143eb8d: sub rdx, rax
    rdx = t92;

    // 0x14143eb9a: add r14, rdx
    r14 = t93;

    // 0x14143ebae: add rsi, r14
    rsi = v6862;

    // 0x14143ebbb: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3071;

    // 0x14143ebbf: mov r14, rcx
    r14 = v6880;

    // 0x14143ebc2: and r14, rax
    r14 = t94;

    // 0x14143ebc5: add r14, r14
    r14 = t95;

    // 0x14143ebc8: add rax, rcx
    rax = t96;

    // 0x14143ebcb: mov r15, rax
    r15 = v6899;

    // 0x14143ebce: sub rax, r14
    rax = t97;

    // 0x14143ebd1: mov r12, qword ptr [rbp - 0x100]
    r12 = v2792;

    // 0x14143ebd8: mov rdx, rcx
    rdx = v6880;

    // 0x14143ebe5: and rdx, r8
    rdx = t98;

    // 0x14143ebe8: and r15, r8
    r15 = t99;

    // 0x14143ebeb: and rax, r8
    rax = t100;

    // 0x14143ebee: mov r14, rcx
    r14 = v6880;

    // 0x14143ebf1: shr r14, 0x27
    r14 = t101;

    // 0x14143ebf5: shr rcx, 0x26
    rcx = t102;

    // 0x14143ebf9: and ecx, 0xe9a9e2
    rcx = t103;

    // 0x14143ebff: mov r8, rcx
    r8 = v6961;

    // 0x14143ec07: seta cl
    rcx = t104;

    // 0x14143ec0a: or ecx, r8d
    rcx = t105;

    // 0x14143ec10: mov r8, qword ptr [rbp - 0x40]
    r8 = v5846;

    // 0x14143ec18: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5942;

    // 0x14143ec26: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6491;

    // 0x14143ec32: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6578;

    // 0x14143ec5e: adc r14d, 0
    r14 = t106;

    // 0x14143ec62: sub r14d, ecx
    r14 = t107;

    // 0x14143ec65: add r14d, 0x174d4f1
    r14 = t108;

    // 0x14143ec6c: shl r14, 0x27
    r14 = t109;

    // 0x14143ec70: or r14, rax
    r14 = t110;

    // 0x14143ec73: mov al, byte ptr [rbp - 1]
    rax = t111;

    // 0x14143ec76: or al, byte ptr [rbp - 3]
    rax = t112;

    // 0x14143ec7f: or rax, rbx
    rax = v7162;

    // 0x14143ec82: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3114;

    // 0x14143ec89: sub rcx, r14
    rcx = t113;

    // 0x14143ec8c: imul rcx, rax
    rcx = v7178;

    // 0x14143ec90: add rcx, r14
    rcx = t114;

    // 0x14143ecbb: sub rcx, rax
    rcx = v7223;

    // 0x14143ecbe: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4704;

    // 0x14143ecc6: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4818;

    // 0x14143eccd: sub rdx, rax
    rdx = v7239;

    // 0x14143ecd0: sub rdx, rcx
    rdx = v7241;

    // 0x14143ecd3: mov rdi, rdx
    rdi = v7249;

    // 0x14143ece8: add rax, qword ptr [rbp - 0x80]
    rax = v3032;

    // 0x14143ecec: add rax, rcx
    rax = v7273;

    // 0x14143ecfc: add rcx, rdx
    rcx = v7291;

    // 0x14143ed07: or r10, rsi
    r10 = v7233;

    // 0x14143ed37: add rcx, rdx
    rcx = v7345;

    // 0x14143ed3f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6380;

    // 0x14143ed43: or rdi, qword ptr [rbp - 0x28]
    rdi = v5253;

    // 0x14143ed47: sub rdx, rcx
    rdx = v7341;

    // 0x14143ed4a: mov rsi, rdx
    rsi = v7368;

    // 0x14143ed57: add rdx, rsi
    rdx = v7378;

    // 0x14143ed5e: add rax, qword ptr [rbp - 0x88]
    rax = v2796;

    // 0x14143ed65: add rax, rcx
    rax = v7392;

    // 0x14143ed68: add rax, rdx
    rax = v7400;

    // 0x14143ed82: pop rbp
    rbp = v2057;

    // 0x14133fef1: mov rbp, rsp
    rbp = v7447;

    // 0x14133fefb: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14133ff00: mov r11, qword ptr [r12 + 0x150]
    r11 = v6819;

    // 0x14133ff22: lea edx, [r9 + rcx]
    rdx = t115;

    // 0x14133ff26: mov r8d, ecx
    r8 = t116;

    // 0x14133ff29: and r8d, edi
    r8 = t117;

    // 0x14133ff2c: and edx, edi
    rdx = t118;

    // 0x14133ff2e: lea r13d, [r9 + rcx]
    r13 = t119;

    // 0x14133ff32: add r13d, 8
    r13 = t120;

    // 0x14133ff36: and r13d, edi
    r13 = t121;

    // 0x14133ff39: mov rax, rcx
    rax = v7469;

    // 0x14133ff3c: mov r14, rcx
    r14 = v7469;

    // 0x14133ff46: shr rax, 0x16
    rax = t122;

    // 0x14133ff4a: mov ebx, eax
    rbx = t123;

    // 0x14133ff4c: and ebx, edi
    rbx = t124;

    // 0x14133ff4e: mov rsi, r9
    rsi = v7477;

    // 0x14133ff51: mov r10, r9
    r10 = v7477;

    // 0x14133ff69: add eax, esi
    rax = t125;

    // 0x14133ff6b: mov r8d, eax
    r8 = t125;

    // 0x14133ff6e: and r8d, edi
    r8 = t126;

    // 0x14133ff77: setb dl
    rdx = t127;

    // 0x14133ff7a: add eax, edx
    rax = t128;

    // 0x14133ff7c: mov r9, rax
    r9 = v7651;

    // 0x14133ff7f: shl r9, 0x16
    r9 = t129;

    // 0x14133ff83: or r13, r9
    r13 = t130;

    // 0x14133ff86: mov r9, r14
    r9 = v7536;

    // 0x14133ff89: shr r9, 0x2c
    r9 = t131;

    // 0x14133ff91: add r10d, r9d
    r10 = t132;

    // 0x14133ffa6: mov r15, qword ptr [r12 + 0x198]
    r15 = v7299;

    // 0x14133ffbd: sete cl
    rcx = t133;

    // 0x14133ffc0: and ecx, edx
    rcx = t134;

    // 0x14133ffc2: add ecx, r10d
    rcx = t135;

    // 0x14133ffc5: add ecx, ebx
    rcx = t135;

    // 0x14133ffc7: shl rcx, 0x2c
    rcx = t136;

    // 0x14133ffd5: and r13, rax
    r13 = t137;

    // 0x14133ffd8: or r13, rcx
    r13 = t138;

    // 0x141340002: mov rdx, rcx
    rdx = v7855;

    // 0x141340009: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x14134002c: mov rax, rcx
    rax = v7883;

    // 0x141340046: add rsi, rcx
    rsi = v7926;

    // 0x141340067: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141340091: mov rax, rcx
    rax = v7964;

    // 0x141340098: mov rcx, qword ptr [r12 + 0x120]
    rcx = v6660;

    // 0x1413400a7: add rax, rcx
    rax = v8029;

    // 0x1413400b4: mov r14, rax
    r14 = v8042;

    // 0x1413400b7: mov r13, rax
    r13 = v8042;

    // 0x1413400ba: xor r14, r11
    r14 = t139;

    // 0x1413400bd: imul r14, r11
    r14 = t140;

    // 0x1413400c1: mov rcx, r14
    rcx = v8063;

    // 0x1413400c4: shr rcx, 0x3c
    rcx = t141;

    // 0x1413400c8: mov rax, r14
    rax = v8063;

    // 0x1413400cb: shr rax, 0x20
    rax = t142;

    // 0x1413400cf: shr rax, cl
    rax = t143;

    // 0x1413400df: xor rax, r14
    rax = t144;

    // 0x1413400e2: imul rax, r11
    rax = t145;

    // 0x1413400f0: mov r11, r13
    r11 = v8054;

    // 0x1413400f3: xor r11, r9
    r11 = t146;

    // 0x1413400f6: imul r11, r9
    r11 = t147;

    // 0x1413400fa: mov rcx, r11
    rcx = v8124;

    // 0x1413400fd: shr rcx, 0x3c
    rcx = t148;

    // 0x141340101: mov rdi, r11
    rdi = v8124;

    // 0x141340104: shr rdi, 0x20
    rdi = t149;

    // 0x141340108: shr rdi, cl
    rdi = t150;

    // 0x14134010b: xor rdi, r11
    rdi = t151;

    // 0x14134010e: imul rdi, r9
    rdi = t152;

    // 0x141340112: xor rax, rdi
    rax = t153;

    // 0x14134011f: xor rdx, rax
    rdx = t154;

    // 0x141340133: mov r9, r13
    r9 = v8054;

    // 0x14134013d: xor r9, rax
    r9 = t155;

    // 0x141340140: imul r9, rax
    r9 = t156;

    // 0x141340144: mov rcx, r9
    rcx = v8213;

    // 0x141340147: shr rcx, 0x3c
    rcx = t157;

    // 0x14134014b: mov r11, r9
    r11 = v8213;

    // 0x14134014e: shr r11, 0x20
    r11 = t158;

    // 0x141340152: shr r11, cl
    r11 = t159;

    // 0x141340155: xor r11, r9
    r11 = t160;

    // 0x141340158: imul r11, rax
    r11 = t161;

    // 0x14134015c: xor r11, rdi
    r11 = t162;

    // 0x14134016d: xor rax, r11
    rax = t163;

    // 0x141340170: mov rcx, rax
    rcx = v8273;

    // 0x141340181: sub rax, qword ptr [rbp - 0x18]
    rax = t164;

    // 0x141340185: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7855;

    // 0x141340191: mov rax, qword ptr [r12 + 0x48]
    rax = v6440;

    // 0x1413401a7: imul rax, r9
    rax = t165;

    // 0x1413401ab: add rax, qword ptr [r12 + 0x30]
    rax = t166;

    // 0x1413401c7: or rcx, rdx
    rcx = t167;

    // 0x1413401ca: sete r9b
    r9 = t168;

    // 0x1413401d8: mov rax, r12
    rax = v6917;

    // 0x1413401e2: mov r12, r13
    r12 = v8054;

    // 0x1413401e5: xor r12, r11
    r12 = t169;

    // 0x1413401e8: imul r12, r11
    r12 = t170;

    // 0x1413401ec: mov rcx, r12
    rcx = v8407;

    // 0x1413401ef: shr rcx, 0x3c
    rcx = t171;

    // 0x1413401f3: mov r13, r12
    r13 = v8407;

    // 0x1413401f6: shr r13, 0x20
    r13 = t172;

    // 0x1413401fa: shr r13, cl
    r13 = t173;

    // 0x1413401fd: xor r13, r12
    r13 = t174;

    // 0x141340200: imul r13, r11
    r13 = t175;

    // 0x141340204: xor r13, rdi
    r13 = t176;

    // 0x141340211: xor rcx, r13
    rcx = t177;

    // 0x141340220: sete cl
    rcx = t178;

    // 0x141340223: and ecx, r9d
    rcx = t179;

    // 0x141340226: imul r8, rcx
    r8 = t180;

    // 0x14134022a: mov rdi, rcx
    rdi = v8479;

    // 0x14134024c: add r9, r8
    r9 = t181;

    // 0x14134026e: sub rcx, r9
    rcx = v8576;

    // 0x141340274: add r14, r9
    r14 = v8592;

    // 0x14134027b: add r14, rcx
    r14 = v8600;

    // 0x14134028b: mov rdx, rbx
    rdx = v7870;

    // 0x1413402e2: mov rcx, r10
    rcx = v8717;

    // 0x1413402f5: imul rdx, rdi
    rdx = t182;

    // 0x1413402f9: add r13, rdx
    r13 = t183;

    // 0x141340319: mov rax, qword ptr [rax + 0xf0]
    rax = v7053;

    // 0x14134032a: mov r10, rax
    r10 = v8784;

    // 0x14134032d: xor r10, r8
    r10 = t184;

    // 0x141340330: imul r10, r8
    r10 = t185;

    // 0x141340334: mov rcx, r10
    rcx = v8797;

    // 0x141340337: shr rcx, 0x3c
    rcx = t186;

    // 0x14134033b: mov r11, r10
    r11 = v8797;

    // 0x14134033e: shr r11, 0x20
    r11 = t187;

    // 0x141340342: shr r11, cl
    r11 = t188;

    // 0x141340345: xor r11, r10
    r11 = t189;

    // 0x141340348: mov rbx, r11
    rbx = v8826;

    // 0x141340355: mov r11, rax
    r11 = v8784;

    // 0x141340358: xor r11, r12
    r11 = t190;

    // 0x14134035b: imul r11, r12
    r11 = t191;

    // 0x14134035f: mov rcx, r11
    rcx = v8846;

    // 0x141340362: shr rcx, 0x3c
    rcx = t192;

    // 0x141340366: mov r10, r11
    r10 = v8846;

    // 0x141340369: shr r10, 0x20
    r10 = t193;

    // 0x14134036d: shr r10, cl
    r10 = t194;

    // 0x141340370: imul rbx, r8
    rbx = t195;

    // 0x141340374: xor r10, r11
    r10 = t196;

    // 0x141340377: imul r10, r12
    r10 = t197;

    // 0x14134037b: xor r10, rbx
    r10 = t198;

    // 0x141340388: mov r11, rax
    r11 = v8784;

    // 0x14134038f: xor r11, r8
    r11 = t199;

    // 0x141340392: imul r11, r8
    r11 = t200;

    // 0x141340396: mov rcx, r11
    rcx = v8919;

    // 0x141340399: shr rcx, 0x3c
    rcx = t201;

    // 0x14134039d: mov r12, r11
    r12 = v8919;

    // 0x1413403a0: shr r12, 0x20
    r12 = t202;

    // 0x1413403a4: shr r12, cl
    r12 = t203;

    // 0x1413403b1: xor rcx, r10
    rcx = t204;

    // 0x1413403b4: xor r12, r11
    r12 = t205;

    // 0x1413403b7: imul r12, r8
    r12 = t206;

    // 0x1413403bb: mov rdi, rbx
    rdi = v8875;

    // 0x1413403c2: xor r12, rbx
    r12 = t207;

    // 0x1413403cf: xor r8, r12
    r8 = t208;

    // 0x1413403d2: mov r10, qword ptr [rbp - 0x10]
    r10 = v8651;

    // 0x1413403d6: mov r15, qword ptr [rbp - 0x78]
    r15 = v8563;

    // 0x1413403e2: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7855;

    // 0x1413403ed: or r8, rcx
    r8 = t209;

    // 0x1413403f0: sete r10b
    r10 = t210;

    // 0x1413403fe: xor rax, r8
    rax = t211;

    // 0x141340401: imul rax, r8
    rax = t212;

    // 0x141340405: mov rcx, rax
    rcx = v9047;

    // 0x141340408: shr rcx, 0x3c
    rcx = t213;

    // 0x14134040c: mov r12, rax
    r12 = v9047;

    // 0x14134040f: shr r12, 0x20
    r12 = t214;

    // 0x141340413: shr r12, cl
    r12 = t215;

    // 0x141340416: xor r12, rax
    r12 = t216;

    // 0x141340419: imul r12, r8
    r12 = t217;

    // 0x14134041d: xor r12, rdi
    r12 = t218;

    // 0x14134042d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6917;

    // 0x141340434: mov r8, qword ptr [rcx]
    r8 = v7003;

    // 0x14134043b: mov rdi, qword ptr [rcx + 8]
    rdi = v7016;

    // 0x141340443: mov rdi, qword ptr [rcx + 0x88]
    rdi = v7040;

    // 0x141340451: mov rdi, qword ptr [rcx + 0xe8]
    rdi = v2051;

    // 0x14134045f: mov rdi, qword ptr [rcx + 0xf8]
    rdi = v2053;

    // 0x14134046d: mov rdi, qword ptr [rcx + 0x100]
    rdi = v6640;

    // 0x14134047b: mov r11, qword ptr [rcx + 0x170]
    r11 = v7190;

    // 0x141340489: mov rax, qword ptr [rbp - 0x18]
    rax = v7806;

    // 0x14134048d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8305;

    // 0x1413404a6: mov rax, qword ptr [rbp - 0x30]
    rax = v7934;

    // 0x1413404c5: sete al
    rax = t219;

    // 0x1413404c8: and eax, r10d
    rax = t220;

    // 0x1413404cf: imul rdx, rax
    rdx = t221;

    // 0x1413404d6: add r9, rdx
    r9 = t222;

    // 0x1413404d9: sub r9, r13
    r9 = v9270;

    // 0x1413404e6: add rax, r9
    rax = t223;

    // 0x1413404ed: add rsi, r13
    rsi = v9296;

    // 0x1413404f0: mov r8, r15
    r8 = v8999;

    // 0x1413404f7: add rsi, rax
    rsi = v9304;

    // 0x141340508: mov r15, qword ptr [rbp - 0xa0]
    r15 = v7731;

    // 0x141340543: sub rcx, rdx
    rcx = v9388;

    // 0x14134055a: add rax, rdx
    rax = v9414;

    // 0x14134056e: add rcx, rdi
    rcx = v9432;

    // 0x141340582: mov rsi, r11
    rsi = v9233;

    // 0x141340585: mov rdx, r11
    rdx = v9233;

    // 0x141340588: xor rdx, rax
    rdx = v9463;

    // 0x14134058f: mov rcx, rdx
    rcx = v9476;

    // 0x141340596: mov rdi, rdx
    rdi = v9476;

    // 0x1413405ad: mov r10, r11
    r10 = v9233;

    // 0x1413405b0: xor r10, r9
    r10 = v9512;

    // 0x1413405b7: mov rcx, r10
    rcx = v9523;

    // 0x1413405be: mov rdx, r10
    rdx = v9523;

    // 0x1413405e0: mov r10, r11
    r10 = v9233;

    // 0x1413405e3: xor r10, r9
    r10 = v9574;

    // 0x1413405ea: mov rcx, r10
    rcx = v9585;

    // 0x1413405f1: mov r11, r10
    r11 = v9585;

    // 0x141340629: mov r10, rsi
    r10 = v9465;

    // 0x141340630: xor r10, rdi
    r10 = v9651;

    // 0x141340637: mov rcx, r10
    rcx = v9673;

    // 0x14134063e: mov r11, r10
    r11 = v9673;

    // 0x141340645: shr r11, cl
    r11 = v9688;

    // 0x141340672: mov r10, rsi
    r10 = v9465;

    // 0x141340675: xor r10, r9
    r10 = v9745;

    // 0x14134067c: mov rcx, r10
    rcx = v9756;

    // 0x141340683: mov r11, r10
    r11 = v9756;

    // 0x1413406ae: mov rsi, rcx
    rsi = v9817;

    // 0x1413406bf: mov r14, qword ptr [rbp - 0xb0]
    r14 = v7469;

    // 0x1413406c6: mov rdx, r14
    rdx = v9839;

    // 0x1413406c9: xor rdx, r9
    rdx = t224;

    // 0x1413406cc: imul rdx, r9
    rdx = t225;

    // 0x1413406d0: mov rcx, rdx
    rcx = v9850;

    // 0x1413406d3: shr rcx, 0x3c
    rcx = t226;

    // 0x1413406d7: mov rdi, rdx
    rdi = v9850;

    // 0x1413406da: shr rdi, 0x20
    rdi = t227;

    // 0x1413406de: shr rdi, cl
    rdi = t228;

    // 0x1413406e1: xor rdi, rdx
    rdi = t229;

    // 0x1413406ee: mov r11, r14
    r11 = v9839;

    // 0x1413406f1: xor r11, r10
    r11 = t230;

    // 0x1413406f4: imul r11, r10
    r11 = t231;

    // 0x1413406f8: mov rcx, r11
    rcx = v9897;

    // 0x1413406fb: shr rcx, 0x3c
    rcx = t232;

    // 0x1413406ff: mov rdx, r11
    rdx = v9897;

    // 0x141340702: shr rdx, 0x20
    rdx = t233;

    // 0x141340706: shr rdx, cl
    rdx = t234;

    // 0x141340709: imul rdi, r9
    rdi = t235;

    // 0x14134070d: xor rdx, r11
    rdx = t236;

    // 0x141340710: imul rdx, r10
    rdx = t237;

    // 0x141340714: xor rdi, rdx
    rdi = t238;

    // 0x141340721: mov r10, r14
    r10 = v9839;

    // 0x141340724: xor r10, r9
    r10 = t239;

    // 0x141340727: imul r10, r9
    r10 = t240;

    // 0x14134072b: mov rcx, r10
    rcx = v9959;

    // 0x14134072e: shr rcx, 0x3c
    rcx = t241;

    // 0x141340732: mov r11, r10
    r11 = v9959;

    // 0x141340735: shr r11, 0x20
    r11 = t242;

    // 0x141340739: shr r11, cl
    r11 = t243;

    // 0x141340746: xor rcx, rdi
    rcx = t244;

    // 0x141340749: mov r13, rcx
    r13 = v9990;

    // 0x141340753: xor r11, r10
    r11 = t245;

    // 0x141340756: imul r11, r9
    r11 = t246;

    // 0x14134075a: xor r11, rdx
    r11 = t247;

    // 0x141340767: xor rcx, r11
    rcx = t248;

    // 0x14134076a: mov r11, rcx
    r11 = v10030;

    // 0x14134077e: mov r9, r14
    r9 = v9839;

    // 0x141340781: xor r9, rdi
    r9 = t249;

    // 0x141340784: imul r9, rdi
    r9 = t250;

    // 0x141340788: mov rcx, r9
    rcx = v10061;

    // 0x14134078b: shr rcx, 0x3c
    rcx = t251;

    // 0x14134078f: mov r10, r9
    r10 = v10061;

    // 0x141340792: shr r10, 0x20
    r10 = t252;

    // 0x141340796: shr r10, cl
    r10 = t253;

    // 0x141340799: xor r10, r9
    r10 = t254;

    // 0x14134079c: imul r10, rdi
    r10 = t255;

    // 0x1413407a0: xor r10, rdx
    r10 = t256;

    // 0x1413407ad: xor rcx, r10
    rcx = t257;

    // 0x1413407b0: mov r10, rcx
    r10 = v10110;

    // 0x1413407c1: mov r12, rbx
    r12 = v9016;

    // 0x1413407d5: sub rdi, rax
    rdi = v10156;

    // 0x1413407dc: mov rcx, r11
    rcx = v10037;

    // 0x1413407df: or rcx, r13
    rcx = t258;

    // 0x1413407e5: or rcx, r10
    rcx = t259;

    // 0x1413407e8: sete r9b
    r9 = t260;

    // 0x1413407ec: mov r13, r9
    r13 = v10193;

    // 0x1413407f9: mov r10, r14
    r10 = v9839;

    // 0x1413407fc: xor r10, r9
    r10 = t261;

    // 0x1413407ff: imul r10, r9
    r10 = t262;

    // 0x141340803: mov rcx, r10
    rcx = v10208;

    // 0x141340806: shr rcx, 0x3c
    rcx = t263;

    // 0x14134080a: mov r11, r10
    r11 = v10208;

    // 0x14134080d: shr r11, 0x20
    r11 = t264;

    // 0x141340811: shr r11, cl
    r11 = t265;

    // 0x14134081b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v9001;

    // 0x14134081f: mov r14, qword ptr [rbp - 0x80]
    r14 = v8784;

    // 0x141340827: xor r11, r10
    r11 = t266;

    // 0x14134082a: imul r11, r9
    r11 = t267;

    // 0x14134082e: xor r11, rdx
    r11 = t268;

    // 0x141340838: add rdi, rax
    rdi = v10130;

    // 0x14134083b: mov rcx, r11
    rcx = v10265;

    // 0x14134083e: sub rcx, rdi
    rcx = v10291;

    // 0x14134084b: add rax, rcx
    rax = t269;

    // 0x141340855: mov r11, qword ptr [rbp - 0x48]
    r11 = v8479;

    // 0x14134086a: mov r9, qword ptr [rbp - 0xb8]
    r9 = v8054;

    // 0x141340871: xor r9, rdx
    r9 = t270;

    // 0x141340874: imul r9, rdx
    r9 = t271;

    // 0x141340878: mov rcx, r9
    rcx = v10360;

    // 0x14134087b: shr rcx, 0x3c
    rcx = t272;

    // 0x14134087f: mov r10, r9
    r10 = v10360;

    // 0x141340882: shr r10, 0x20
    r10 = t273;

    // 0x141340886: shr r10, cl
    r10 = t274;

    // 0x141340889: xor r10, r9
    r10 = t275;

    // 0x14134088c: imul r10, rdx
    r10 = t276;

    // 0x141340890: xor r10, qword ptr [rbp - 0x60]
    r10 = t277;

    // 0x141340898: add rax, rdi
    rax = v10283;

    // 0x14134089b: sub r10, rax
    r10 = v10400;

    // 0x1413408a8: mov rdx, r14
    rdx = v10241;

    // 0x1413408ab: xor rdx, rdi
    rdx = t278;

    // 0x1413408ae: imul rdx, rdi
    rdx = t279;

    // 0x1413408b2: mov rcx, rdx
    rcx = v10438;

    // 0x1413408b5: shr rcx, 0x3c
    rcx = t280;

    // 0x1413408b9: mov r9, rdx
    r9 = v10438;

    // 0x1413408bc: mov rsi, rdx
    rsi = v10438;

    // 0x1413408bf: shr r9, 0x20
    r9 = t281;

    // 0x1413408c3: shr r9, cl
    r9 = t282;

    // 0x1413408d0: add rdx, r10
    rdx = t283;

    // 0x1413408d3: xor r9, rsi
    r9 = t284;

    // 0x1413408d6: imul r9, rdi
    r9 = t285;

    // 0x1413408da: xor r9, qword ptr [rbp - 0x50]
    r9 = t286;

    // 0x1413408ec: mov r13, r15
    r13 = v9339;

    // 0x1413408fd: sub rdi, r14
    rdi = v10525;

    // 0x14134090b: mov rcx, r9
    rcx = v10490;

    // 0x14134090e: sub rcx, rax
    rcx = v10552;

    // 0x141340911: sub rcx, rdx
    rcx = v10554;

    // 0x141340914: sub rcx, rdi
    rcx = v10562;

    // 0x141340921: add r11, rcx
    r11 = t287;

    // 0x14134092e: mov r12, qword ptr [rbp - 0xc8]
    r12 = v9132;

    // 0x141340935: mov r9, r12
    r9 = v10590;

    // 0x14134093f: mov rcx, r9
    rcx = v10601;

    // 0x141340946: mov r15, r9
    r15 = v10601;

    // 0x14134095d: mov rbx, r12
    rbx = v10590;

    // 0x141340967: mov rcx, rbx
    rcx = v10648;

    // 0x14134096e: mov r9, rbx
    r9 = v10648;

    // 0x141340990: mov r10, r12
    r10 = v10590;

    // 0x14134099a: mov rcx, r10
    rcx = v10710;

    // 0x1413409a1: mov rbx, r10
    rbx = v10710;

    // 0x1413409dc: mov r10, r12
    r10 = v10590;

    // 0x1413409e6: mov rcx, r10
    rcx = v10793;

    // 0x1413409ed: mov rbx, r10
    rbx = v10793;

    // 0x141340a0e: mov r9, qword ptr [rbp - 0x30]
    r9 = v9240;

    // 0x141340a2b: mov r10, rcx
    r10 = v10884;

    // 0x141340a3c: mov r9, r12
    r9 = v10590;

    // 0x141340a46: mov rcx, r9
    rcx = v10915;

    // 0x141340a4d: mov rbx, r9
    rbx = v10915;

    // 0x141340a65: mov rcx, rbx
    rcx = v10955;

    // 0x141340a68: sub rcx, rax
    rcx = v10973;

    // 0x141340a6b: sub rcx, rdx
    rcx = v10975;

    // 0x141340a6e: sub rcx, rdi
    rcx = v10983;

    // 0x141340a71: sub rcx, r11
    rcx = v10991;

    // 0x141340a81: add r14, qword ptr [rbp - 0x68]
    r14 = v9106;

    // 0x141340a85: add r14, rdi
    r14 = v11017;

    // 0x141340a88: add r14, r11
    r14 = v11025;

    // 0x141340aa5: mov r11, qword ptr [rbp - 0x18]
    r11 = v9218;

    // 0x141340ab4: add r14, rax
    r14 = v11083;

    // 0x141340abb: mov rax, qword ptr [rbp - 0x20]
    rax = v9119;

    // 0x141340abf: sub rax, r11
    rax = v11110;

    // 0x141340ac6: mov r15, qword ptr [rbp - 0x58]
    r15 = v9817;

    // 0x141340aca: or r15, qword ptr [rbp - 0x28]
    r15 = v10138;

    // 0x141340ad5: or r15, qword ptr [rbp - 0x10]
    r15 = v10311;

    // 0x141340add: add r11, r15
    r11 = v11158;

    // 0x141340ae5: mov r13, qword ptr [rbp - 0x40]
    r13 = v9465;

    // 0x141340b0b: mov r14, r13
    r14 = v11172;

    // 0x141340b12: mov rdx, r13
    rdx = v11172;

    // 0x141340b52: mov rcx, r13
    rcx = v11172;

    // 0x141340bb3: sub rax, r11
    rax = v11466;

    // 0x141340be9: mov rdx, r12
    rdx = v10590;

    // 0x141340bf6: mov rdi, r12
    rdi = v10590;

    // 0x141340c2d: mov rsi, r12
    rsi = v10590;

    // 0x141340c34: mov r9, r12
    r9 = v10590;

    // 0x141340c69: mov r14, qword ptr [rbp - 0x70]
    r14 = v9318;

    // 0x141340c6d: mov r8, qword ptr [rbp - 0xe8]
    r8 = v9444;

    // 0x141340ca1: mov rdi, qword ptr [rbp - 0x20]
    rdi = v11112;

    // 0x141340ca5: sub rdi, r15
    rdi = v11875;

    // 0x141340ca8: sub rdx, r11
    rdx = v11868;

    // 0x141340caf: sub rdx, rax
    rdx = v11885;

    // 0x141340cb2: sub rdi, rax
    rdi = v11877;

    // 0x141340cb5: mov rsi, qword ptr [rbp - 0x50]
    rsi = v10535;

    // 0x141340cbd: add rcx, rdx
    rcx = v11913;

    // 0x141340cc0: sub rdi, rdx
    rdi = v11903;

    // 0x141340cc3: mov rax, qword ptr [rbp - 0x30]
    rax = v10851;

    // 0x141340cc7: or rax, qword ptr [rbp - 0x60]
    rax = v10884;

    // 0x141340cd3: add rdi, rcx
    rdi = v11917;

    // 0x141340cda: or rax, rsi
    rax = v11911;

    // 0x141340cdd: mov r9, qword ptr [rbp - 0x28]
    r9 = v10138;

    // 0x141340ce1: mov r15, r9
    r15 = v11983;

    // 0x141340ce4: mov r8, qword ptr [rbp - 0x10]
    r8 = v10311;

    // 0x141340ce8: or r15, r8
    r15 = v11987;

    // 0x141340ceb: or r15, rax
    r15 = v11976;

    // 0x141340cee: mov rdi, qword ptr [rbp - 0x48]
    rdi = v10331;

    // 0x141340cf2: or r15, rdi
    r15 = v12003;

    // 0x141340cf5: or r15, qword ptr [rbp - 0x58]
    r15 = v9817;

    // 0x141340d03: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8320;

    // 0x141340d0a: imul rcx, rsi
    rcx = t288;

    // 0x141340d0e: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8339;

    // 0x141340d19: add rdx, rcx
    rdx = v12023;

    // 0x141340d23: mov rdx, r9
    rdx = v11983;

    // 0x141340d2a: mov r9, rsi
    r9 = v12021;

    // 0x141340d3b: add rsi, rcx
    rsi = v12023;

    // 0x141340d4b: imul rcx, r9
    rcx = t289;

    // 0x141340d5d: add r11, rcx
    r11 = v12083;

    // 0x141340d60: or rdi, r8
    rdi = v11987;

    // 0x141340d67: or rdi, rax
    rdi = v11976;

    // 0x141340d75: add r11, rsi
    r11 = v12066;

    // 0x141340d78: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v10110;

    // 0x141340d7f: or rcx, qword ptr [rbp - 0xd8]
    rcx = t290;

    // 0x141340d86: mov rsi, qword ptr [rbp - 0x40]
    rsi = v9465;

    // 0x141340d8a: sub r12, rsi
    r12 = v10590;

    // 0x141340d8d: or rcx, qword ptr [rbp - 0xe0]
    rcx = t291;

    // 0x141340d94: setne cl
    rcx = t292;

    // 0x141340d97: mov rdx, qword ptr [rbp - 0x120]
    rdx = v8456;

    // 0x141340d9e: or rdx, qword ptr [rbp - 0x128]
    rdx = t293;

    // 0x141340da8: or cl, bl
    rcx = t294;

    // 0x141340daa: or rdx, qword ptr [rbp - 0x130]
    rdx = t295;

    // 0x141340db1: setne dl
    rdx = t296;

    // 0x141340db4: or dl, bl
    rdx = t297;

    // 0x141340db6: movzx ecx, cl
    rcx = t298;

    // 0x141340db9: movzx r13d, dl
    r13 = t299;

    // 0x141340dbd: and r13d, ecx
    r13 = t300;

    // 0x141340dc0: or r13, rax
    r13 = v12220;

    // 0x141340dc3: imul r13, r12
    r13 = t301;

    // 0x141340dc7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9218;

    // 0x141340dcd: mov r12, qword ptr [rbp - 0xf8]
    r12 = v9171;

    // 0x141340de1: add r13, rsi
    r13 = v12234;

    // 0x141340df9: mov r14, rcx
    r14 = v12238;

    // 0x141340e00: mov rax, r12
    rax = v12242;

    // 0x141340e37: or r8, rbx
    r8 = v12408;

    // 0x141340e6f: mov r10, qword ptr [rbp - 0xa8]
    r10 = v6917;

    // 0x141340e76: mov rdx, qword ptr [rbp - 0x38]
    rdx = v11091;

    // 0x141340e7d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11957;

    // 0x141340e85: mov rdx, qword ptr [rbp - 0x90]
    rdx = v12033;

    // 0x141340eb2: mov rcx, qword ptr [rbp - 0x18]
    rcx = v12429;

    // 0x141340ecf: or r8, rcx
    r8 = v12680;

    // 0x141340ed2: mov rax, qword ptr [rbp - 0x108]
    rax = v9145;

    // 0x141340ed9: sub rax, r8
    rax = v12694;

    // 0x141340ee0: add rax, r8
    rax = v12687;

    // 0x141340eea: mov rax, qword ptr [rbp - 0x118]
    rax = v9158;

    // 0x141340ef1: mov rcx, qword ptr [rbp - 0x110]
    rcx = v9201;

    // 0x141340ef8: sub rax, rcx
    rax = v12727;

    // 0x141340eff: add rax, rcx
    rax = v12729;

    // 0x141340f13: mov r9, qword ptr [rbp - 0x140]
    r9 = v7471;

    // 0x141340f28: add r8, rax
    r8 = v12770;

    // 0x141340f47: mov rsi, qword ptr [rbp - 0x148]
    rsi = v8029;

    // 0x141340f4e: imul rax, rsi
    rax = t302;

    // 0x141340f52: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10138;

    // 0x141340f7e: add rdx, rax
    rdx = v12796;

    // 0x141340f8b: imul rax, rsi
    rax = t303;

    // 0x141340f9d: add rsi, rax
    rsi = v12836;

    // 0x141340fa8: add rsi, rdx
    rsi = v12826;

    // 0x141340fbc: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v8054;

    // 0x141340fc3: mov rdx, rdi
    rdx = v12879;

    // 0x141340fc6: xor rdx, rax
    rdx = t304;

    // 0x141340fc9: imul rdx, rax
    rdx = t305;

    // 0x141340fcd: mov rcx, rdx
    rcx = v12890;

    // 0x141340fd0: shr rcx, 0x3c
    rcx = t306;

    // 0x141340fd4: mov rsi, rdx
    rsi = v12890;

    // 0x141340fd7: shr rsi, 0x20
    rsi = t307;

    // 0x141340fdb: shr rsi, cl
    rsi = t308;

    // 0x141340fde: xor rsi, rdx
    rsi = t309;

    // 0x141340fe1: imul rsi, rax
    rsi = t310;

    // 0x141340fef: mov rdx, rdi
    rdx = v12879;

    // 0x141340ff2: xor rdx, rax
    rdx = t311;

    // 0x141340ff5: imul rdx, rax
    rdx = t312;

    // 0x141340ff9: mov rcx, rdx
    rcx = v12941;

    // 0x141340ffc: mov rdi, rdx
    rdi = v12941;

    // 0x141340fff: shr rcx, 0x3c
    rcx = t313;

    // 0x141341003: shr rdx, 0x20
    rdx = t314;

    // 0x141341007: shr rdx, cl
    rdx = t315;

    // 0x14134100a: xor rdx, rdi
    rdx = t316;

    // 0x14134100d: imul rdx, rax
    rdx = t317;

    // 0x141341011: xor rdx, rsi
    rdx = t318;

    // 0x14134101e: xor rax, rdx
    rax = t319;

    // 0x14134102f: mov rdi, r9
    rdi = v12764;

    // 0x141341036: sub rdx, r8
    rdx = v13003;

    // 0x141341043: add rsi, rdx
    rsi = v13015;

    // 0x141341046: add rsi, rax
    rsi = t320;

    // 0x141341057: mov r9, qword ptr [rbp - 0xa0]
    r9 = v7731;

    // 0x141341061: add rax, rdi
    rax = v13041;

    // 0x141341064: mov rdi, qword ptr [rbp - 0x150]
    rdi = v7477;

    // 0x14134106b: add rdi, r8
    rdi = v12802;

    // 0x14134106e: sub rax, r8
    rax = v13048;

    // 0x141341071: mov r12, qword ptr [rbp - 0x58]
    r12 = v12101;

    // 0x141341079: sub rax, rsi
    rax = v13066;

    // 0x141341089: add rdi, rsi
    rdi = v13076;

    // 0x14134108c: sub rdx, rsi
    rdx = v13007;

    // 0x14134108f: mov rbx, qword ptr [rbp - 0x50]
    rbx = v10535;

    // 0x141341097: add rdi, rcx
    rdi = v13116;

    // 0x14134109a: sub rdx, rcx
    rdx = v13106;

    // 0x14134109d: mov r15, qword ptr [rbp - 0x70]
    r15 = v11935;

    // 0x1413410a5: add rdx, rdi
    rdx = v13120;

    // 0x1413410af: mov rsi, qword ptr [rbp - 0x40]
    rsi = v9465;

    // 0x1413410b3: mov rdi, qword ptr [rbp - 0x138]
    rdi = v9184;

    // 0x1413410ba: sub rdi, rsi
    rdi = v13163;

    // 0x1413410bd: mov rax, qword ptr [rbp - 0xf0]
    rax = v11133;

    // 0x1413410c8: add rsi, rax
    rsi = v13175;

    // 0x1413410cb: mov r8, rax
    r8 = v13175;

    // 0x1413410ce: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7469;

    // 0x1413410d5: sub rdx, rsi
    rdx = v13189;

    // 0x1413410e9: sub rax, rsi
    rax = v13205;

    // 0x1413410ec: sub rax, rdx
    rax = v13212;

    // 0x1413410fc: add rsi, rdx
    rsi = v13199;

    // 0x1413410ff: add rdx, r8
    rdx = v13187;

    // 0x141341102: mov rax, rdi
    rax = v13165;

    // 0x141341105: sub rax, rdx
    rax = v13254;

    // 0x14134110c: mov rdi, rbx
    rdi = v13114;

    // 0x14134110f: add rsi, rcx
    rsi = v13264;

    // 0x141341112: sub rax, rcx
    rax = v13256;

    // 0x141341119: add rax, rsi
    rax = v13270;

    // 0x14134112d: add rax, qword ptr [rbp - 0x100]
    rax = t321;

    // 0x141341134: mov r15, qword ptr [rbp - 0x10]
    r15 = v10311;

    // 0x14134113c: mov rdx, qword ptr [rbp - 0x80]
    rdx = v10490;

    // 0x141341140: sub rdx, rax
    rdx = v13325;

    // 0x14134114d: add rcx, rdx
    rcx = t322;

    // 0x141341150: mov r9, qword ptr [rbp - 0x30]
    r9 = v10851;

    // 0x141341158: mov rdx, qword ptr [rbp - 0x78]
    rdx = v10955;

    // 0x14134115c: sub rdx, rax
    rdx = v13351;

    // 0x14134115f: sub rdx, rcx
    rdx = v13353;

    // 0x141341162: mov rsi, rdx
    rsi = v13361;

    // 0x141341172: add rax, qword ptr [rbp - 0x68]
    rax = v9106;

    // 0x141341176: add rax, rcx
    rax = v13381;

    // 0x141341186: mov rbx, qword ptr [rbp - 0x60]
    rbx = v10884;

    // 0x14134118e: add rcx, rdx
    rcx = v13399;

    // 0x1413411a2: mov r8, r11
    r8 = v12812;

    // 0x1413411a5: lea rax, [r11 + rdx]
    rax = v13432;

    // 0x1413411ad: sub r8, rax
    r8 = v13434;

    // 0x1413411ba: add rcx, r8
    rcx = v13450;

    // 0x1413411c2: sub r8, rcx
    r8 = v13442;

    // 0x1413411cf: add rsi, r8
    rsi = v13472;

    // 0x1413411d6: sub r8, rsi
    r8 = v13464;

    // 0x1413411e3: add rdi, r8
    rdi = v13494;

    // 0x1413411ea: sub r8, rdi
    r8 = v13486;

    // 0x1413411ed: add r8, rdx
    r8 = v13432;

    // 0x1413411f4: mov rdx, r14
    rdx = v12808;

    // 0x1413411f7: add rdx, qword ptr [rbp - 0xc0]
    rdx = v7870;

    // 0x1413411fe: add rdx, rax
    rdx = v13530;

    // 0x141341201: add rdx, rcx
    rdx = v13538;

    // 0x141341204: add rdx, rsi
    rdx = v13546;

    // 0x141341207: add rdx, rdi
    rdx = v13554;

    // 0x14134120a: add rdx, r8
    rdx = v13562;

    // 0x14134121e: mov r12, r10
    r12 = v12526;

    // 0x141341228: pop rbp
    rbp = v7442;

    // 0x140489058: mov rsp, r12
    rsp = v13596;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12541;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12554;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12141;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12263;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12708;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7053;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12743;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6640;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12858;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13142;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6870;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13290;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13630;

    // 0x14014ff7b: mov rax, rcx
    rax = v13624;

    // 0x14014ff88: mov r10, rsi
    r10 = v13758;

    // 0x14014ff8b: imul r10, r8
    r10 = t323;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13766;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t324;

    // 0x14014ff96: mov rcx, r10
    rcx = v13766;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t325;

    // 0x14014ff9d: shr rbx, cl
    rbx = t326;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13680;

    // 0x14014ffa3: xor rbx, r10
    rbx = t327;

    // 0x14014ffa6: imul rbx, r8
    rbx = t328;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t329;

    // 0x14014ffb1: or rax, r9
    rax = v13654;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t330;

    // 0x14014ffc9: neg rcx
    rcx = t331;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t332;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t333;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t334;

    // 0x14014fff8: imul rdx, rbx
    rdx = t335;

    // 0x140150003: sub r9, rdx
    r9 = t336;

    // 0x140150006: mov rdx, rax
    rdx = v13822;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t337;
    *(uint8_t*)0x7fff001fee4e = t338;
    *(uint8_t*)0x7fff001fee4d = t339;
    *(uint8_t*)0x7fff001fee4c = t340;
    *(uint8_t*)0x7fff001fee4b = t341;
    *(uint8_t*)0x7fff001fee4a = t342;
    *(uint8_t*)0x7fff001fee49 = t343;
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
    *(uint8_t*)0x7fff001fee77 = t344;
    *(uint8_t*)0x7fff001fee76 = t345;
    *(uint8_t*)0x7fff001fee75 = t346;
    *(uint8_t*)0x7fff001fee74 = t347;
    *(uint8_t*)0x7fff001fee73 = t348;
    *(uint8_t*)0x7fff001fee72 = t349;
    *(uint8_t*)0x7fff001fee71 = t350;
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
    *(uint8_t*)0x7fff001fee97 = t351;
    *(uint8_t*)0x7fff001fee96 = t352;
    *(uint8_t*)0x7fff001fee95 = t353;
    *(uint8_t*)0x7fff001fee94 = t354;
    *(uint8_t*)0x7fff001fee93 = t355;
    *(uint8_t*)0x7fff001fee92 = t356;
    *(uint8_t*)0x7fff001fee91 = t357;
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
    *(uint8_t*)0x7fff001feecf = t358;
    *(uint8_t*)0x7fff001feece = t359;
    *(uint8_t*)0x7fff001feecd = t360;
    *(uint8_t*)0x7fff001feecc = t361;
    *(uint8_t*)0x7fff001feecb = t362;
    *(uint8_t*)0x7fff001feeca = t363;
    *(uint8_t*)0x7fff001feec9 = t364;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t365;
    *(uint8_t*)0x7fff001fee26 = t366;
    *(uint8_t*)0x7fff001fee25 = t367;
    *(uint8_t*)0x7fff001fee24 = t368;
    *(uint8_t*)0x7fff001fee23 = t369;
    *(uint8_t*)0x7fff001fee22 = t370;
    *(uint8_t*)0x7fff001fee21 = t371;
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
    *(uint8_t*)0x7fff001fef2f = t372;
    *(uint8_t*)0x7fff001fef2e = t373;
    *(uint8_t*)0x7fff001fef2d = t374;
    *(uint8_t*)0x7fff001fef2c = t375;
    *(uint8_t*)0x7fff001fef2b = t376;
    *(uint8_t*)0x7fff001fef2a = t377;
    *(uint8_t*)0x7fff001fef29 = t378;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t379;
    *(uint8_t*)0x7fff001fef3e = t380;
    *(uint8_t*)0x7fff001fef3d = t381;
    *(uint8_t*)0x7fff001fef3c = t382;
    *(uint8_t*)0x7fff001fef3b = t383;
    *(uint8_t*)0x7fff001fef3a = t384;
    *(uint8_t*)0x7fff001fef39 = t385;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t386;
    *(uint8_t*)0x7fff001fef46 = t387;
    *(uint8_t*)0x7fff001fef45 = t388;
    *(uint8_t*)0x7fff001fef44 = t389;
    *(uint8_t*)0x7fff001fef43 = t390;
    *(uint8_t*)0x7fff001fef42 = t391;
    *(uint8_t*)0x7fff001fef41 = t392;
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
    *(uint8_t*)0x7fff001fef67 = t393;
    *(uint8_t*)0x7fff001fef66 = t394;
    *(uint8_t*)0x7fff001fef65 = t395;
    *(uint8_t*)0x7fff001fef64 = t396;
    *(uint8_t*)0x7fff001fef63 = t397;
    *(uint8_t*)0x7fff001fef62 = t398;
    *(uint8_t*)0x7fff001fef61 = t399;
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
    *(uint8_t*)0x7fff001fef97 = t400;
    *(uint8_t*)0x7fff001fef96 = t401;
    *(uint8_t*)0x7fff001fef95 = t402;
    *(uint8_t*)0x7fff001fef94 = t403;
    *(uint8_t*)0x7fff001fef93 = t404;
    *(uint8_t*)0x7fff001fef92 = t405;
    *(uint8_t*)0x7fff001fef91 = t406;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t407;
    *(uint8_t*)0x7fff001fef9e = t408;
    *(uint8_t*)0x7fff001fef9d = t409;
    *(uint8_t*)0x7fff001fef9c = t410;
    *(uint8_t*)0x7fff001fef9b = t411;
    *(uint8_t*)0x7fff001fef9a = t412;
    *(uint8_t*)0x7fff001fef99 = t413;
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
    *(uint8_t*)0x7fff001fefb7 = t414;
    *(uint8_t*)0x7fff001fefb6 = t415;
    *(uint8_t*)0x7fff001fefb5 = t416;
    *(uint8_t*)0x7fff001fefb4 = t417;
    *(uint8_t*)0x7fff001fefb3 = t418;
    *(uint8_t*)0x7fff001fefb2 = t419;
    *(uint8_t*)0x7fff001fefb1 = t420;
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

    // 0x140472294: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140075a88: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140075a99: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14143deda: push rbp
    *(uint8_t*)0x7fff001fee37 = t393;
    *(uint8_t*)0x7fff001fee36 = t394;
    *(uint8_t*)0x7fff001fee35 = t395;
    *(uint8_t*)0x7fff001fee34 = t396;
    *(uint8_t*)0x7fff001fee33 = t397;
    *(uint8_t*)0x7fff001fee32 = t398;
    *(uint8_t*)0x7fff001fee31 = t399;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14143def8: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v2796;

    // 0x14143df11: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4b877a1d40735ac5;

    // 0x14143df14: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14143df24: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4b877a1d40735ac6;

    // 0x14143df5f: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t421;
    *(uint8_t*)0x7fff001fedee = t422;
    *(uint8_t*)0x7fff001feded = t423;
    *(uint8_t*)0x7fff001fedec = t424;
    *(uint8_t*)0x7fff001fedeb = t425;
    *(uint8_t*)0x7fff001fedea = t426;
    *(uint8_t*)0x7fff001fede9 = t427;
    *(uint64_t*)0x7fff001fede8 = v2885;

    // 0x14143df81: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t428;
    *(uint8_t*)0x7fff001fed3e = t429;
    *(uint8_t*)0x7fff001fed3d = t430;
    *(uint8_t*)0x7fff001fed3c = t431;
    *(uint8_t*)0x7fff001fed3b = t432;
    *(uint8_t*)0x7fff001fed3a = t433;
    *(uint8_t*)0x7fff001fed39 = t434;
    *(uint64_t*)0x7fff001fed38 = v2917;

    // 0x14143df9e: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t435;
    *(uint8_t*)0x7fff001fed46 = t436;
    *(uint8_t*)0x7fff001fed45 = t437;
    *(uint8_t*)0x7fff001fed44 = t438;
    *(uint8_t*)0x7fff001fed43 = t439;
    *(uint8_t*)0x7fff001fed42 = t440;
    *(uint8_t*)0x7fff001fed41 = t441;
    *(uint64_t*)0x7fff001fed40 = v2938;

    // 0x14143dfd0: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2844;

    // 0x14143dfeb: cmp r15, r8
    *(bytes<0>*)<sym> = 0xa26b385242f6ded6;

    // 0x14143dff2: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v3032;

    // 0x14143dffb: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t442;
    *(uint8_t*)0x7fff001fed6e = t443;
    *(uint8_t*)0x7fff001fed6d = t444;
    *(uint8_t*)0x7fff001fed6c = t445;
    *(uint8_t*)0x7fff001fed6b = t446;
    *(uint8_t*)0x7fff001fed6a = t447;
    *(uint8_t*)0x7fff001fed69 = t448;
    *(uint64_t*)0x7fff001fed68 = v3045;

    // 0x14143e007: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3058;

    // 0x14143e021: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t449;
    *(uint8_t*)0x7fff001fed5e = t450;
    *(uint8_t*)0x7fff001fed5d = t451;
    *(uint8_t*)0x7fff001fed5c = t452;
    *(uint8_t*)0x7fff001fed5b = t453;
    *(uint8_t*)0x7fff001fed5a = t454;
    *(uint8_t*)0x7fff001fed59 = t455;
    *(uint64_t*)0x7fff001fed58 = v3075;

    // 0x14143e02f: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t456;
    *(uint8_t*)0x7fff001fed56 = t457;
    *(uint8_t*)0x7fff001fed55 = t458;
    *(uint8_t*)0x7fff001fed54 = t459;
    *(uint8_t*)0x7fff001fed53 = t460;
    *(uint8_t*)0x7fff001fed52 = t461;
    *(uint8_t*)0x7fff001fed51 = t462;
    *(uint64_t*)0x7fff001fed50 = v3088;

    // 0x14143e03d: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x14143e04b: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t463;
    *(uint8_t*)0x7fff001fed2e = t464;
    *(uint8_t*)0x7fff001fed2d = t465;
    *(uint8_t*)0x7fff001fed2c = t466;
    *(uint8_t*)0x7fff001fed2b = t467;
    *(uint8_t*)0x7fff001fed2a = t468;
    *(uint8_t*)0x7fff001fed29 = t469;
    *(uint64_t*)0x7fff001fed28 = v3114;

    // 0x14143e056: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v3127;

    // 0x14143e061: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3140;

    // 0x14143e06d: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3155;

    // 0x14143e092: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6bbe4ce70491aa37;

    // 0x14143e095: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14143e0a5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6bbe4ce70491aa38;

    // 0x14143e0a8: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v2809;

    // 0x14143e0b2: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3240;

    // 0x14143e107: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3349;

    // 0x14143e10e: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3073;

    // 0x14143e119: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t470;
    *(uint8_t*)0x7fff001fed66 = t471;
    *(uint8_t*)0x7fff001fed65 = t472;
    *(uint8_t*)0x7fff001fed64 = t473;
    *(uint8_t*)0x7fff001fed63 = t474;
    *(uint8_t*)0x7fff001fed62 = t475;
    *(uint8_t*)0x7fff001fed61 = t476;
    *(uint64_t*)0x7fff001fed60 = v3101;

    // 0x14143e15f: lea r9d, [rcx + r12]
    *(bytes<0>*)<sym> = t477;

    // 0x14143e185: and r11d, r15d
    *(bytes<0>*)<sym> = t478;

    // 0x14143e188: and r9d, r15d
    *(bytes<0>*)<sym> = t478;

    // 0x14143e19f: add eax, ebx
    *(bytes<0>*)<sym> = t479;

    // 0x14143e1a1: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t480;
    *(uint8_t*)0x7fff001fed86 = t481;
    *(uint8_t*)0x7fff001fed85 = t482;
    *(uint8_t*)0x7fff001fed84 = t483;
    *(uint8_t*)0x7fff001fed83 = t484;
    *(uint8_t*)0x7fff001fed82 = t485;
    *(uint8_t*)0x7fff001fed81 = t486;
    *(uint64_t*)0x7fff001fed80 = v3565;

    // 0x14143e1ab: cmp r8d, r11d
    *(bytes<0>*)<sym> = t487;

    // 0x14143e1b5: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14143e1bc: add eax, r10d
    *(bytes<0>*)<sym> = t488;

    // 0x14143e1c2: and r11d, r15d
    *(bytes<0>*)<sym> = t489;

    // 0x14143e1cd: and r14d, r15d
    *(bytes<0>*)<sym> = t489;

    // 0x14143e1fa: cmp r13d, r11d
    *(bytes<0>*)<sym> = t490;

    // 0x14143e200: lea r13d, [r10 + rbx]
    *(bytes<0>*)<sym> = t491;

    // 0x14143e207: test r13d, 0x3fffff
    *(bytes<0>*)<sym> = t492;

    // 0x14143e212: and r15d, r10d
    *(bytes<0>*)<sym> = t493;

    // 0x14143e215: or r15d, edx
    *(bytes<0>*)<sym> = t494;

    // 0x14143e21a: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14143e228: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14143e23b: add r9d, edi
    *(bytes<0>*)<sym> = t495;

    // 0x14143e23e: add r9d, r15d
    *(bytes<0>*)<sym> = t496;

    // 0x14143e25b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t497;
    *(uint8_t*)0x7fff001fed7e = t498;
    *(uint8_t*)0x7fff001fed7d = t499;
    *(uint8_t*)0x7fff001fed7c = t500;
    *(uint8_t*)0x7fff001fed7b = t501;
    *(uint8_t*)0x7fff001fed7a = t502;
    *(uint8_t*)0x7fff001fed79 = t503;
    *(uint64_t*)0x7fff001fed78 = v3923;

    // 0x14143e286: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t504;
    *(uint8_t*)0x7fff001fedc6 = t505;
    *(uint8_t*)0x7fff001fedc5 = t506;
    *(uint8_t*)0x7fff001fedc4 = t507;
    *(uint8_t*)0x7fff001fedc3 = t508;
    *(uint8_t*)0x7fff001fedc2 = t509;
    *(uint8_t*)0x7fff001fedc1 = t510;
    *(uint64_t*)0x7fff001fedc0 = v3071;

    // 0x14143e384: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v4275;

    // 0x14143e3dc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x58e284bb56a751f0;

    // 0x14143e414: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v4440;

    // 0x14143e4f5: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v4704;

    // 0x14143e51b: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4747;

    // 0x14143e54e: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v4818;

    // 0x14143e605: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v5029;

    // 0x14143e623: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v5069;

    // 0x14143e647: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v5110;

    // 0x14143e68f: mov qword ptr [rcx + r12], r8
    *(uint8_t*)0x7fff001ff03f = t511;
    *(uint8_t*)0x7fff001ff03e = t512;
    *(uint8_t*)0x7fff001ff03d = t513;
    *(uint8_t*)0x7fff001ff03c = t514;
    *(uint8_t*)0x7fff001ff03b = t515;
    *(uint8_t*)0x7fff001ff03a = t516;
    *(uint8_t*)0x7fff001ff039 = t517;
    *(uint64_t*)0x7fff001ff038 = v4027;

    // 0x14143e6ad: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v5222;

    // 0x14143e6fe: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5123;

    // 0x14143e7f9: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v5253;

    // 0x14143e82d: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5663;

    // 0x14143e89b: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v5738;

    // 0x14143e8a6: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5846;

    // 0x14143e8e4: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t518;
    *(uint8_t*)0x7fff001fede6 = t519;
    *(uint8_t*)0x7fff001fede5 = t520;
    *(uint8_t*)0x7fff001fede4 = t521;
    *(uint8_t*)0x7fff001fede3 = t522;
    *(uint8_t*)0x7fff001fede2 = t523;
    *(uint8_t*)0x7fff001fede1 = t524;
    *(uint64_t*)0x7fff001fede0 = v5942;

    // 0x14143e8ec: mov eax, r13d
    *(bytes<0>*)<sym> = t525;

    // 0x14143e8ef: and eax, 0x90e8
    *(bytes<0>*)<sym> = t526;

    // 0x14143e8f4: add eax, eax
    *(bytes<0>*)<sym> = t527;

    // 0x14143e8fb: lea ebx, [rdx + r13]
    *(bytes<0>*)<sym> = t528;

    // 0x14143e904: and ebx, ecx
    *(bytes<0>*)<sym> = t529;

    // 0x14143e906: neg eax
    *(bytes<0>*)<sym> = t530;

    // 0x14143e908: lea r8d, [rax + r13]
    *(bytes<0>*)<sym> = t531;

    // 0x14143e90c: add r8d, 0x4090e8
    *(bytes<0>*)<sym> = t532;

    // 0x14143e913: and r8d, ecx
    *(bytes<0>*)<sym> = t533;

    // 0x14143e924: and r10d, 0x36e61d
    *(bytes<0>*)<sym> = t534;

    // 0x14143e92d: cmp ebx, edx
    *(bytes<0>*)<sym> = t535;

    // 0x14143e935: cmp r8d, ebx
    *(bytes<0>*)<sym> = t536;

    // 0x14143e93b: add edi, esi
    *(bytes<0>*)<sym> = t537;

    // 0x14143e943: lea ebx, [rdi + r9]
    *(bytes<0>*)<sym> = t538;

    // 0x14143e949: and eax, ecx
    *(bytes<0>*)<sym> = t539;

    // 0x14143e94b: sub ebx, r10d
    *(bytes<0>*)<sym> = t540;

    // 0x14143e94e: sub ebx, edx
    *(bytes<0>*)<sym> = t541;

    // 0x14143e950: and ecx, ebx
    *(bytes<0>*)<sym> = t542;

    // 0x14143e967: and r15d, 0x23471
    *(bytes<0>*)<sym> = t543;

    // 0x14143e970: cmp eax, r9d
    *(bytes<0>*)<sym> = t544;

    // 0x14143e979: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t545;

    // 0x14143e983: and r9d, esi
    *(bytes<0>*)<sym> = t546;

    // 0x14143e986: or r9d, ebx
    *(bytes<0>*)<sym> = t547;

    // 0x14143e98b: cmp ecx, eax
    *(bytes<0>*)<sym> = t548;

    // 0x14143e994: add eax, edx
    *(bytes<0>*)<sym> = t549;

    // 0x14143e996: neg eax
    *(bytes<0>*)<sym> = t550;

    // 0x14143e99d: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t551;

    // 0x14143e9a6: and eax, edx
    *(bytes<0>*)<sym> = t552;

    // 0x14143e9a8: or eax, esi
    *(bytes<0>*)<sym> = t553;

    // 0x14143e9aa: add eax, r15d
    *(bytes<0>*)<sym> = t554;

    // 0x14143e9ad: add r9d, r14d
    *(bytes<0>*)<sym> = t555;

    // 0x14143e9b0: sub r9d, eax
    *(bytes<0>*)<sym> = t556;

    // 0x14143e9c0: add r9d, 0x11a38
    *(bytes<0>*)<sym> = t557;

    // 0x14143ea14: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6380;

    // 0x14143ea5b: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v6491;

    // 0x14143eaa3: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t558;
    *(uint8_t*)0x7fff001fedfe = t559;
    *(uint8_t*)0x7fff001fedfd = t560;
    *(uint8_t*)0x7fff001fedfc = t561;
    *(uint8_t*)0x7fff001fedfb = t562;
    *(uint8_t*)0x7fff001fedfa = t563;
    *(uint8_t*)0x7fff001fedf9 = t564;
    *(uint64_t*)0x7fff001fedf8 = v6578;

    // 0x14143ebf9: and ecx, 0xe9a9e2
    *(bytes<0>*)<sym> = t565;

    // 0x14143ec04: cmp rax, r15
    *(bytes<0>*)<sym> = t566;

    // 0x14143ec0a: or ecx, r8d
    *(bytes<0>*)<sym> = t567;

    // 0x14143ec0d: cmp r15, rdx
    *(bytes<0>*)<sym> = t568;

    // 0x14143ec14: mov qword ptr [r12], r8
    *(uint64_t*)0x7fff001fee40 = v7003;

    // 0x14143ec1c: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t569;
    *(uint8_t*)0x7fff001fee4e = t570;
    *(uint8_t*)0x7fff001fee4d = t571;
    *(uint8_t*)0x7fff001fee4c = t572;
    *(uint8_t*)0x7fff001fee4b = t573;
    *(uint8_t*)0x7fff001fee4a = t574;
    *(uint8_t*)0x7fff001fee49 = t575;
    *(uint64_t*)0x7fff001fee48 = v7016;

    // 0x14143ec21: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t576;
    *(uint8_t*)0x7fff001fee8e = t577;
    *(uint8_t*)0x7fff001fee8d = t578;
    *(uint8_t*)0x7fff001fee8c = t579;
    *(uint8_t*)0x7fff001fee8b = t580;
    *(uint8_t*)0x7fff001fee8a = t581;
    *(uint8_t*)0x7fff001fee89 = t582;
    *(uint64_t*)0x7fff001fee88 = v6440;

    // 0x14143ec2a: mov qword ptr [r12 + 0x88], rdx
    *(uint64_t*)0x7fff001feec8 = v7040;

    // 0x14143ec36: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t583;
    *(uint8_t*)0x7fff001fef36 = t584;
    *(uint8_t*)0x7fff001fef35 = t585;
    *(uint8_t*)0x7fff001fef34 = t586;
    *(uint8_t*)0x7fff001fef33 = t587;
    *(uint8_t*)0x7fff001fef32 = t588;
    *(uint8_t*)0x7fff001fef31 = t589;
    *(uint64_t*)0x7fff001fef30 = v7053;

    // 0x14143ec3e: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0xff;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0xff;
    *(uint8_t*)0x7fff001fef42 = 0xff;
    *(uint8_t*)0x7fff001fef41 = 0xff;
    *(uint64_t*)0x7fff001fef40 = v6640;

    // 0x14143ec46: mov qword ptr [r12 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t590;
    *(uint8_t*)0x7fff001fef66 = t591;
    *(uint8_t*)0x7fff001fef65 = t592;
    *(uint8_t*)0x7fff001fef64 = t593;
    *(uint8_t*)0x7fff001fef63 = t594;
    *(uint8_t*)0x7fff001fef62 = t595;
    *(uint8_t*)0x7fff001fef61 = t596;
    *(uint64_t*)0x7fff001fef60 = v6660;

    // 0x14143ec4e: mov qword ptr [r12 + 0x150], rdi
    *(uint64_t*)0x7fff001fef90 = v6819;

    // 0x14143ec56: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = 0x4c;
    *(uint8_t*)0x7fff001fef9e = 0xe0;
    *(uint8_t*)0x7fff001fef9d = 0xd5;
    *(uint8_t*)0x7fff001fef9c = 0x46;
    *(uint8_t*)0x7fff001fef9b = 0x6;
    *(uint8_t*)0x7fff001fef9a = 0x25;
    *(uint8_t*)0x7fff001fef99 = 0xce;
    *(uint64_t*)0x7fff001fef98 = v6870;

    // 0x14143ec5e: adc r14d, 0
    *(bytes<0>*)<sym> = t597;

    // 0x14143ec62: sub r14d, ecx
    *(bytes<0>*)<sym> = t598;

    // 0x14143ec65: add r14d, 0x174d4f1
    *(bytes<0>*)<sym> = t599;

    // 0x14143ec93: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t600;
    *(uint8_t*)0x7fff001fefb6 = t601;
    *(uint8_t*)0x7fff001fefb5 = t602;
    *(uint8_t*)0x7fff001fefb4 = t603;
    *(uint8_t*)0x7fff001fefb3 = t604;
    *(uint8_t*)0x7fff001fefb2 = t605;
    *(uint8_t*)0x7fff001fefb1 = t606;
    *(uint64_t*)0x7fff001fefb0 = v7190;

    // 0x14143ecff: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7299;

    // 0x14133fef0: push rbp
    *(uint8_t*)0x7fff001fee37 = t607;
    *(uint8_t*)0x7fff001fee36 = t608;
    *(uint8_t*)0x7fff001fee35 = t609;
    *(uint8_t*)0x7fff001fee34 = t610;
    *(uint8_t*)0x7fff001fee33 = t611;
    *(uint8_t*)0x7fff001fee32 = t612;
    *(uint8_t*)0x7fff001fee31 = t613;
    *(uint64_t*)0x7fff001fee30 = v7442;

    // 0x14133ff1b: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v7471;

    // 0x14133ff22: lea edx, [r9 + rcx]
    *(bytes<0>*)<sym> = t614;

    // 0x14133ff26: mov r8d, ecx
    *(bytes<0>*)<sym> = t614;

    // 0x14133ff29: and r8d, edi
    *(bytes<0>*)<sym> = t615;

    // 0x14133ff2c: and edx, edi
    *(bytes<0>*)<sym> = t616;

    // 0x14133ff2e: lea r13d, [r9 + rcx]
    *(bytes<0>*)<sym> = t614;

    // 0x14133ff32: add r13d, 8
    *(bytes<0>*)<sym> = t617;

    // 0x14133ff36: and r13d, edi
    *(bytes<0>*)<sym> = t618;

    // 0x14133ff3f: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t619;
    *(uint8_t*)0x7fff001fed86 = t620;
    *(uint8_t*)0x7fff001fed85 = t621;
    *(uint8_t*)0x7fff001fed84 = t622;
    *(uint8_t*)0x7fff001fed83 = t623;
    *(uint8_t*)0x7fff001fed82 = t624;
    *(uint8_t*)0x7fff001fed81 = t625;
    *(uint64_t*)0x7fff001fed80 = v7469;

    // 0x14133ff4a: mov ebx, eax
    *(bytes<0>*)<sym> = t626;

    // 0x14133ff4c: and ebx, edi
    *(bytes<0>*)<sym> = t627;

    // 0x14133ff54: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v7477;

    // 0x14133ff61: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14133ff69: add eax, esi
    *(bytes<0>*)<sym> = t626;

    // 0x14133ff6e: and r8d, edi
    *(bytes<0>*)<sym> = t628;

    // 0x14133ff73: cmp r13d, 8
    *(bytes<0>*)<sym> = t629;

    // 0x14133ff7a: add eax, edx
    *(bytes<0>*)<sym> = t630;

    // 0x14133ff91: add r10d, r9d
    *(bytes<0>*)<sym> = t631;

    // 0x14133ff97: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14133ffa0: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14133ffb8: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t632;

    // 0x14133ffc0: and ecx, edx
    *(bytes<0>*)<sym> = t633;

    // 0x14133ffc2: add ecx, r10d
    *(bytes<0>*)<sym> = t634;

    // 0x14133ffdb: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t635;
    *(uint8_t*)0x7fff001fee1e = t636;
    *(uint8_t*)0x7fff001fee1d = t637;
    *(uint8_t*)0x7fff001fee1c = t638;
    *(uint8_t*)0x7fff001fee1b = t639;
    *(uint8_t*)0x7fff001fee1a = t640;
    *(uint8_t*)0x7fff001fee19 = t641;
    *(uint64_t*)0x7fff001fee18 = v7806;

    // 0x14133ffe9: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfd90cc6fa6069825;

    // 0x14133ffec: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14133fffc: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfd90cc6fa6069826;

    // 0x141340005: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7855;

    // 0x141340028: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7883;

    // 0x141340049: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v7934;

    // 0x14134006f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7972;

    // 0x14134007d: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v7987;

    // 0x1413400a0: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t642;
    *(uint8_t*)0x7fff001fecee = t643;
    *(uint8_t*)0x7fff001feced = t644;
    *(uint8_t*)0x7fff001fecec = t645;
    *(uint8_t*)0x7fff001feceb = t646;
    *(uint8_t*)0x7fff001fecea = t647;
    *(uint8_t*)0x7fff001fece9 = t648;
    *(uint64_t*)0x7fff001fece8 = v8029;

    // 0x141340122: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t649;
    *(uint8_t*)0x7fff001fed06 = t650;
    *(uint8_t*)0x7fff001fed05 = t651;
    *(uint8_t*)0x7fff001fed04 = t652;
    *(uint8_t*)0x7fff001fed03 = t653;
    *(uint8_t*)0x7fff001fed02 = t654;
    *(uint8_t*)0x7fff001fed01 = t655;
    *(uint64_t*)0x7fff001fed00 = v8173;

    // 0x141340136: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t656;
    *(uint8_t*)0x7fff001fed7e = t657;
    *(uint8_t*)0x7fff001fed7d = t658;
    *(uint8_t*)0x7fff001fed7c = t659;
    *(uint8_t*)0x7fff001fed7b = t660;
    *(uint8_t*)0x7fff001fed7a = t661;
    *(uint8_t*)0x7fff001fed79 = t662;
    *(uint64_t*)0x7fff001fed78 = v8054;

    // 0x14134015f: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t663;
    *(uint8_t*)0x7fff001fedd6 = t664;
    *(uint8_t*)0x7fff001fedd5 = t665;
    *(uint8_t*)0x7fff001fedd4 = t666;
    *(uint8_t*)0x7fff001fedd3 = t667;
    *(uint8_t*)0x7fff001fedd2 = t668;
    *(uint8_t*)0x7fff001fedd1 = t669;
    *(uint64_t*)0x7fff001fedd0 = v8160;

    // 0x141340173: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t670;
    *(uint8_t*)0x7fff001fed0e = t671;
    *(uint8_t*)0x7fff001fed0d = t672;
    *(uint8_t*)0x7fff001fed0c = t673;
    *(uint8_t*)0x7fff001fed0b = t674;
    *(uint8_t*)0x7fff001fed0a = t675;
    *(uint8_t*)0x7fff001fed09 = t676;
    *(uint64_t*)0x7fff001fed08 = v8273;

    // 0x14134018d: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v8305;

    // 0x141340196: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t677;
    *(uint8_t*)0x7fff001fedae = t678;
    *(uint8_t*)0x7fff001fedad = t679;
    *(uint8_t*)0x7fff001fedac = t680;
    *(uint8_t*)0x7fff001fedab = t681;
    *(uint8_t*)0x7fff001fedaa = t682;
    *(uint8_t*)0x7fff001feda9 = t683;
    *(uint64_t*)0x7fff001feda8 = v8320;

    // 0x1413401b0: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t684;
    *(uint8_t*)0x7fff001feda6 = t685;
    *(uint8_t*)0x7fff001feda5 = t686;
    *(uint8_t*)0x7fff001feda4 = t687;
    *(uint8_t*)0x7fff001feda3 = t688;
    *(uint8_t*)0x7fff001feda2 = t689;
    *(uint8_t*)0x7fff001feda1 = t690;
    *(uint64_t*)0x7fff001feda0 = v8339;

    // 0x1413401db: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v6917;

    // 0x141340214: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t691;
    *(uint8_t*)0x7fff001fed16 = t692;
    *(uint8_t*)0x7fff001fed15 = t693;
    *(uint8_t*)0x7fff001fed14 = t694;
    *(uint8_t*)0x7fff001fed13 = t695;
    *(uint8_t*)0x7fff001fed12 = t696;
    *(uint8_t*)0x7fff001fed11 = t697;
    *(uint64_t*)0x7fff001fed10 = v8456;

    // 0x141340223: and ecx, r9d
    *(bytes<0>*)<sym> = t698;

    // 0x14134022d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t699;
    *(uint8_t*)0x7fff001fedee = t700;
    *(uint8_t*)0x7fff001feded = t701;
    *(uint8_t*)0x7fff001fedec = t702;
    *(uint8_t*)0x7fff001fedeb = t703;
    *(uint8_t*)0x7fff001fedea = t704;
    *(uint8_t*)0x7fff001fede9 = t705;
    *(uint64_t*)0x7fff001fede8 = v8479;

    // 0x141340242: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v7870;

    // 0x14134025f: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xe5074bfde458069c;

    // 0x141340266: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v8563;

    // 0x1413402a8: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8651;

    // 0x1413402d7: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0xa2;
    *(uint8_t*)0x7fff001fed96 = 0x29;
    *(uint8_t*)0x7fff001fed95 = 0xce;
    *(uint8_t*)0x7fff001fed94 = 0xdf;
    *(uint8_t*)0x7fff001fed93 = 0xcd;
    *(uint8_t*)0x7fff001fed92 = 0x2;
    *(uint8_t*)0x7fff001fed91 = 0x67;
    *(uint64_t*)0x7fff001fed90 = v7731;

    // 0x14134038b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t706;
    *(uint8_t*)0x7fff001fedb6 = t707;
    *(uint8_t*)0x7fff001fedb5 = t708;
    *(uint8_t*)0x7fff001fedb4 = t709;
    *(uint8_t*)0x7fff001fedb3 = t710;
    *(uint8_t*)0x7fff001fedb2 = t711;
    *(uint8_t*)0x7fff001fedb1 = t712;
    *(uint64_t*)0x7fff001fedb0 = v8784;

    // 0x1413403be: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t713;
    *(uint8_t*)0x7fff001fede6 = t714;
    *(uint8_t*)0x7fff001fede5 = t715;
    *(uint8_t*)0x7fff001fede4 = t716;
    *(uint8_t*)0x7fff001fede3 = t717;
    *(uint8_t*)0x7fff001fede2 = t718;
    *(uint8_t*)0x7fff001fede1 = t719;
    *(uint64_t*)0x7fff001fede0 = v8875;

    // 0x1413403de: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v9001;

    // 0x14134042a: cmp r12, rcx
    *(bytes<0>*)<sym> = t720;

    // 0x141340437: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0xd2;
    *(uint8_t*)0x7fff001fedce = 0xd8;
    *(uint8_t*)0x7fff001fedcd = 0xdf;
    *(uint8_t*)0x7fff001fedcc = 0x4c;
    *(uint8_t*)0x7fff001fedcb = 0x43;
    *(uint8_t*)0x7fff001fedca = 0x9b;
    *(uint8_t*)0x7fff001fedc9 = 0xa4;
    *(uint64_t*)0x7fff001fedc8 = v9106;

    // 0x14134043f: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t721;
    *(uint8_t*)0x7fff001fee16 = t722;
    *(uint8_t*)0x7fff001fee15 = t723;
    *(uint8_t*)0x7fff001fee14 = t724;
    *(uint8_t*)0x7fff001fee13 = t725;
    *(uint8_t*)0x7fff001fee12 = t726;
    *(uint8_t*)0x7fff001fee11 = t727;
    *(uint64_t*)0x7fff001fee10 = v9119;

    // 0x14134044a: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0xb4;
    *(uint8_t*)0x7fff001fed6e = 0x73;
    *(uint8_t*)0x7fff001fed6d = 0xee;
    *(uint8_t*)0x7fff001fed6c = 0x7a;
    *(uint8_t*)0x7fff001fed6b = 0xc7;
    *(uint8_t*)0x7fff001fed6a = 0xc8;
    *(uint8_t*)0x7fff001fed69 = 0xba;
    *(uint64_t*)0x7fff001fed68 = v9132;

    // 0x141340458: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t728;
    *(uint8_t*)0x7fff001fed2e = t729;
    *(uint8_t*)0x7fff001fed2d = t730;
    *(uint8_t*)0x7fff001fed2c = t731;
    *(uint8_t*)0x7fff001fed2b = t732;
    *(uint8_t*)0x7fff001fed2a = t733;
    *(uint8_t*)0x7fff001fed29 = t734;
    *(uint64_t*)0x7fff001fed28 = v9145;

    // 0x141340466: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t735;
    *(uint8_t*)0x7fff001fed1e = t736;
    *(uint8_t*)0x7fff001fed1d = t737;
    *(uint8_t*)0x7fff001fed1c = t738;
    *(uint8_t*)0x7fff001fed1b = t739;
    *(uint8_t*)0x7fff001fed1a = t740;
    *(uint8_t*)0x7fff001fed19 = t741;
    *(uint64_t*)0x7fff001fed18 = v9158;

    // 0x141340474: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0xff;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0xff;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v9171;

    // 0x141340482: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t742;
    *(uint8_t*)0x7fff001fecfe = t743;
    *(uint8_t*)0x7fff001fecfd = t744;
    *(uint8_t*)0x7fff001fecfc = t745;
    *(uint8_t*)0x7fff001fecfb = t746;
    *(uint8_t*)0x7fff001fecfa = t747;
    *(uint8_t*)0x7fff001fecf9 = t748;
    *(uint64_t*)0x7fff001fecf8 = v9184;

    // 0x141340495: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9201;

    // 0x1413404ae: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v9218;

    // 0x1413404c8: and eax, r10d
    *(bytes<0>*)<sym> = t749;

    // 0x1413404cb: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t750;
    *(uint8_t*)0x7fff001fee06 = t751;
    *(uint8_t*)0x7fff001fee05 = t752;
    *(uint8_t*)0x7fff001fee04 = t753;
    *(uint8_t*)0x7fff001fee03 = t754;
    *(uint8_t*)0x7fff001fee02 = t755;
    *(uint8_t*)0x7fff001fee01 = t756;
    *(uint64_t*)0x7fff001fee00 = v9240;

    // 0x1413404fa: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v9318;

    // 0x141340571: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x14;
    *(uint8_t*)0x7fff001fed49 = 0xff;
    *(uint64_t*)0x7fff001fed48 = v9444;

    // 0x14134062c: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9465;

    // 0x1413406a1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3dcdac6f352688d3;

    // 0x1413406b1: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v9817;

    // 0x14134074c: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t757;
    *(uint8_t*)0x7fff001fed56 = t758;
    *(uint8_t*)0x7fff001fed55 = t759;
    *(uint8_t*)0x7fff001fed54 = t760;
    *(uint8_t*)0x7fff001fed53 = t761;
    *(uint8_t*)0x7fff001fed52 = t762;
    *(uint8_t*)0x7fff001fed51 = t763;
    *(uint64_t*)0x7fff001fed50 = v9990;

    // 0x14134076d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t764;
    *(uint8_t*)0x7fff001fed5e = t765;
    *(uint8_t*)0x7fff001fed5d = t766;
    *(uint8_t*)0x7fff001fed5c = t767;
    *(uint8_t*)0x7fff001fed5b = t768;
    *(uint8_t*)0x7fff001fed5a = t769;
    *(uint8_t*)0x7fff001fed59 = t770;
    *(uint64_t*)0x7fff001fed58 = v10030;

    // 0x1413407b3: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t771;
    *(uint8_t*)0x7fff001fed66 = t772;
    *(uint8_t*)0x7fff001fed65 = t773;
    *(uint8_t*)0x7fff001fed64 = t774;
    *(uint8_t*)0x7fff001fed63 = t775;
    *(uint8_t*)0x7fff001fed62 = t776;
    *(uint8_t*)0x7fff001fed61 = t777;
    *(uint64_t*)0x7fff001fed60 = v10110;

    // 0x1413407c7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10138;

    // 0x141340823: mov qword ptr [rbx + rcx], r14
    *(uint8_t*)0x7fff001fed9f = t778;
    *(uint8_t*)0x7fff001fed9e = t779;
    *(uint8_t*)0x7fff001fed9d = t780;
    *(uint8_t*)0x7fff001fed9c = t781;
    *(uint8_t*)0x7fff001fed9b = t782;
    *(uint8_t*)0x7fff001fed9a = t783;
    *(uint8_t*)0x7fff001fed99 = t784;
    *(uint64_t*)0x7fff001fed98 = v10241;

    // 0x141340831: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t785;
    *(uint8_t*)0x7fff001fed36 = t786;
    *(uint8_t*)0x7fff001fed35 = t787;
    *(uint8_t*)0x7fff001fed34 = t788;
    *(uint8_t*)0x7fff001fed33 = t789;
    *(uint8_t*)0x7fff001fed32 = t790;
    *(uint8_t*)0x7fff001fed31 = t791;
    *(uint64_t*)0x7fff001fed30 = v10265;

    // 0x141340851: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10311;

    // 0x14134085c: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10331;

    // 0x1413408de: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t792;
    *(uint8_t*)0x7fff001fedb6 = t793;
    *(uint8_t*)0x7fff001fedb5 = t794;
    *(uint8_t*)0x7fff001fedb4 = t795;
    *(uint8_t*)0x7fff001fedb3 = t796;
    *(uint8_t*)0x7fff001fedb2 = t797;
    *(uint8_t*)0x7fff001fedb1 = t798;
    *(uint64_t*)0x7fff001fedb0 = v10490;

    // 0x141340903: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10535;

    // 0x141340a15: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10851;

    // 0x141340a2e: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10884;

    // 0x141340a61: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x62;
    *(uint8_t*)0x7fff001fedbe = 0x77;
    *(uint8_t*)0x7fff001fedbd = 0x93;
    *(uint8_t*)0x7fff001fedbc = 0x73;
    *(uint8_t*)0x7fff001fedbb = 0xbf;
    *(uint8_t*)0x7fff001fedba = 0x83;
    *(uint8_t*)0x7fff001fedb9 = 0x2f;
    *(uint64_t*)0x7fff001fedb8 = v10955;

    // 0x141340ab7: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0xe6;
    *(uint8_t*)0x7fff001fedfe = 0x1e;
    *(uint8_t*)0x7fff001fedfd = 0x96;
    *(uint8_t*)0x7fff001fedfc = 0x31;
    *(uint8_t*)0x7fff001fedfb = 0x66;
    *(uint8_t*)0x7fff001fedfa = 0x69;
    *(uint8_t*)0x7fff001fedf9 = 0x63;
    *(uint64_t*)0x7fff001fedf8 = v11091;

    // 0x141340ac2: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t799;
    *(uint8_t*)0x7fff001fee16 = t800;
    *(uint8_t*)0x7fff001fee15 = t801;
    *(uint8_t*)0x7fff001fee14 = t802;
    *(uint8_t*)0x7fff001fee13 = t803;
    *(uint8_t*)0x7fff001fee12 = t804;
    *(uint8_t*)0x7fff001fee11 = t805;
    *(uint64_t*)0x7fff001fee10 = v11112;

    // 0x141340ace: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v11133;

    // 0x141340b21: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141340b29: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141340b61: test r14d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141340b6f: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141340b7d: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141340b89: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141340c06: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x6ed000;

    // 0x141340c0d: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0xff48dc60;

    // 0x141340c4a: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0xafebf1;

    // 0x141340c59: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xafebf1;

    // 0x141340c74: mov qword ptr [rbx + r14], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11793;

    // 0x141340c7e: cmp edx, r13d
    *(bytes<0>*)<sym> = 0xff290f38;

    // 0x141340ccb: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11935;

    // 0x141340cd6: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11957;

    // 0x141340d1c: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t806;
    *(uint8_t*)0x7fff001feda6 = t807;
    *(uint8_t*)0x7fff001feda5 = t808;
    *(uint8_t*)0x7fff001feda4 = t809;
    *(uint8_t*)0x7fff001feda3 = t810;
    *(uint8_t*)0x7fff001feda2 = t811;
    *(uint8_t*)0x7fff001feda1 = t812;
    *(uint64_t*)0x7fff001feda0 = v12033;

    // 0x141340d63: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12101;

    // 0x141340d6a: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12119;

    // 0x141340db6: movzx ecx, cl
    *(bytes<0>*)<sym> = t813;
    *(bytes<0>*)<sym> = t814;

    // 0x141340db9: movzx r13d, dl
    *(bytes<0>*)<sym> = t815;
    *(bytes<0>*)<sym> = t816;

    // 0x141340dbd: and r13d, ecx
    *(bytes<0>*)<sym> = t817;

    // 0x141340e16: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141340e1e: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x141340e42: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12429;

    // 0x141340e4d: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141340e59: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141340e6c: cmp r10d, edx
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x141340e7a: mov qword ptr [r10], rdx
    *(uint8_t*)0x7fff001fee47 = 0xe6;
    *(uint8_t*)0x7fff001fee46 = 0x1e;
    *(uint8_t*)0x7fff001fee45 = 0x96;
    *(uint8_t*)0x7fff001fee44 = 0x31;
    *(uint8_t*)0x7fff001fee43 = 0x66;
    *(uint8_t*)0x7fff001fee42 = 0x69;
    *(uint8_t*)0x7fff001fee41 = 0x63;
    *(uint64_t*)0x7fff001fee40 = v12528;

    // 0x141340e81: mov qword ptr [r10 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v12541;

    // 0x141340e8c: mov qword ptr [r10 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t818;
    *(uint8_t*)0x7fff001fee76 = t819;
    *(uint8_t*)0x7fff001fee75 = t820;
    *(uint8_t*)0x7fff001fee74 = t821;
    *(uint8_t*)0x7fff001fee73 = t822;
    *(uint8_t*)0x7fff001fee72 = t823;
    *(uint8_t*)0x7fff001fee71 = t824;
    *(uint64_t*)0x7fff001fee70 = v12554;

    // 0x141340e90: mov qword ptr [r10 + 0x48], r11
    *(uint8_t*)0x7fff001fee8f = t825;
    *(uint8_t*)0x7fff001fee8e = t826;
    *(uint8_t*)0x7fff001fee8d = t827;
    *(uint8_t*)0x7fff001fee8c = t828;
    *(uint8_t*)0x7fff001fee8b = t829;
    *(uint8_t*)0x7fff001fee8a = t830;
    *(uint8_t*)0x7fff001fee89 = t831;
    *(uint64_t*)0x7fff001fee88 = v12141;

    // 0x141340e94: mov qword ptr [r10 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t832;
    *(uint8_t*)0x7fff001feece = t833;
    *(uint8_t*)0x7fff001feecd = t834;
    *(uint8_t*)0x7fff001feecc = t835;
    *(uint8_t*)0x7fff001feecb = t836;
    *(uint8_t*)0x7fff001feeca = t837;
    *(uint8_t*)0x7fff001feec9 = t838;
    *(uint64_t*)0x7fff001feec8 = v12263;

    // 0x141340ea4: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x1;

    // 0x141340ee3: mov qword ptr [r10 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v12708;

    // 0x141340f02: mov qword ptr [r10 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v12743;

    // 0x141340fab: mov qword ptr [r10 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t839;
    *(uint8_t*)0x7fff001fef66 = t840;
    *(uint8_t*)0x7fff001fef65 = t841;
    *(uint8_t*)0x7fff001fef64 = t842;
    *(uint8_t*)0x7fff001fef63 = t843;
    *(uint8_t*)0x7fff001fef62 = t844;
    *(uint8_t*)0x7fff001fef61 = t845;
    *(uint64_t*)0x7fff001fef60 = v12858;

    // 0x1413410a8: mov qword ptr [r10 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v13142;

    // 0x14134111c: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13290;

    // 0x141341191: mov qword ptr [r10 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v13413;

    // 0x14048905b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x90;
    *(uint64_t*)0x7fff001fee38 = 0x140489060;

    // 0x140489068: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x90;
    *(uint64_t*)0x7fff001feff8 = 0x14048906c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t846;
    *(uint8_t*)0x7fff001feff6 = t847;
    *(uint8_t*)0x7fff001feff5 = t848;
    *(uint8_t*)0x7fff001feff4 = t849;
    *(uint8_t*)0x7fff001feff3 = t850;
    *(uint8_t*)0x7fff001feff2 = t851;
    *(uint8_t*)0x7fff001feff1 = t852;
    *(uint64_t*)0x7fff001feff0 = v13636;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t853;
    *(uint8_t*)0x7fff001fefee = t854;
    *(uint8_t*)0x7fff001fefed = t855;
    *(uint8_t*)0x7fff001fefec = t856;
    *(uint8_t*)0x7fff001fefeb = t857;
    *(uint8_t*)0x7fff001fefea = t858;
    *(uint8_t*)0x7fff001fefe9 = t859;
    *(uint64_t*)0x7fff001fefe8 = v13644;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = 0x4c;
    *(uint8_t*)0x7fff001fefe6 = 0xe0;
    *(uint8_t*)0x7fff001fefe5 = 0xd5;
    *(uint8_t*)0x7fff001fefe4 = 0x46;
    *(uint8_t*)0x7fff001fefe3 = 0x6;
    *(uint8_t*)0x7fff001fefe2 = 0x25;
    *(uint8_t*)0x7fff001fefe1 = 0xce;
    *(uint64_t*)0x7fff001fefe0 = v13676;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v13674;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x54315af6d0202bd4: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
