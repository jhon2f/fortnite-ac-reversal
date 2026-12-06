# Devirtualized pseudocode — chain driver_140414b6d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140414b6d` |
| seed | `0x6180ec0d8dbe45fe` |
| insns_emulated | `2016` |
| expected_insns | `1872` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1784 |
| raw mem_writes | 1987 |
| stmts after lifting | 3771 |
| constant-only writes before fold | 2441 |
| constant-only writes after fold  | 2441 |
| byte-stores coalesced | 206 |
| stmts killed by DCE | 1641 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001fee10
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = zext<?>(v6888)
    t2 = zext<?>(v6891)
    t3 = (v6899 >> 0x1d)
    t4 = concat(0x0, ((v6917 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v6925)
    t6 = (v6934 << 0x1d)
    t7 = (v6892 | v6936)
    t8 = (v6950 >> 0x3a)
    t9 = concat(0x0, ((v6964 == 1) ? 0x1 : 0x0))
   t10 = concat(0x0, (((v6917 == 1) ? 0x1 : 0x0) & ((v6964 == 1) ? 0x1 : 0x0)))
   t11 = concat(0x0, ((((v6917 == 1) ? 0x1 : 0x0) & ((v6964 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6952)))
   t12 = (v6983 & v6943)
   t13 = zext<?>(v6993)
   t14 = (v6994 << 0x3a)
   t15 = (v6985 | v6996)
   t16 = (v7053 - v7003)
   t17 = (v7718 - v7711)
   t18 = (v7728 + v7720)
   t19 = (v7759 - v7738)
   t20 = (v7775 + v7767)
   t21 = (v7738 + v7711)
   t22 = (v7793 + v7785)
   t23 = (v7811 * v3378)
   t24 = (v7824 ^ v7822)
   t25 = (v7828 * v7822)
   t26 = (v7839 >> 0x3c)
   t27 = (v7848 >> 0x20)
   t28 = (v7850 >> (zext<64>(extract<7:0>(v7841)) & 0x3f))
   t29 = (v7803 + v7805)
   t30 = (v7857 ^ v7835)
   t31 = (v7883 * v7822)
   t32 = (v7896 ^ v7894)
   t33 = (v7898 * v7894)
   t34 = (v7909 >> 0x3c)
   t35 = (v7918 >> 0x20)
   t36 = (v7920 >> (zext<64>(extract<7:0>(v7911)) & 0x3f))
   t37 = (v7927 ^ v7905)
   t38 = (v7934 * v7894)
   t39 = (v7941 ^ v7890)
   t40 = (v7952 ^ v7945)
   t41 = (v7963 ^ v7961)
   t42 = (v7978 * v7961)
   t43 = (v7989 >> 0x3c)
   t44 = (v7998 >> 0x20)
   t45 = (v8000 >> (zext<64>(extract<7:0>(v7991)) & 0x3f))
   t46 = (v8007 ^ v7985)
   t47 = (v8014 * v7961)
   t48 = (v8021 ^ v7890)
   t49 = (v8043 ^ v8025)
   t50 = (v8045 | v7954)
   t51 = concat(0x0, ((v8064 == 1) ? 0x1 : 0x0))
   t52 = (v8070 ^ v8068)
   t53 = (v8072 * v8068)
   t54 = (v8083 >> 0x3c)
   t55 = (v8092 >> 0x20)
   t56 = (v8094 >> (zext<64>(extract<7:0>(v8085)) & 0x3f))
   t57 = (v8101 ^ v8079)
   t58 = (v8108 * v8068)
   t59 = (v8115 ^ v7890)
   t60 = concat(0x0, ((v8134 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v8140)
   t62 = (v8932 ^ v8930)
   t63 = (v8934 * v8930)
   t64 = (v8945 >> 0x3c)
   t65 = (v8954 >> 0x20)
   t66 = (v8956 >> (zext<64>(extract<7:0>(v8947)) & 0x3f))
   t67 = (v8963 ^ v8941)
   t68 = (v8970 * v8930)
   t69 = (v8977 ^ v7890)
   t70 = (v9068 + v9021)
   t71 = (v9070 * v9078)
   t72 = (v9084 - v9080)
   t73 = (v9094 + v9086)
   t74 = (v9104 + v9080)
   t75 = (v9211 - v9108)
   t76 = (v9174 - v9108)
   t77 = (v9225 - v9221)
   t78 = (v9245 ^ v9241)
   t79 = (v9247 * v9241)
   t80 = (v9258 >> 0x3c)
   t81 = (v9267 >> 0x20)
   t82 = (v9269 >> (zext<64>(extract<7:0>(v9260)) & 0x3f))
   t83 = (v9283 + v9233)
   t84 = (v9276 ^ v9254)
   t85 = (v9295 * v9241)
   t86 = (v9308 ^ v9306)
   t87 = (v9310 * v9306)
   t88 = (v9321 >> 0x3c)
   t89 = (v9330 >> 0x20)
   t90 = (v9332 >> (zext<64>(extract<7:0>(v9323)) & 0x3f))
   t91 = (v9339 ^ v9317)
   t92 = (v9346 * v9306)
   t93 = (v9363 + v9359)
   t94 = (v9365 * v9078)
   t95 = (v9359 - v9384)
   t96 = (v9302 ^ v9353)
   t97 = concat(0x0, ((v9503 == 0) ? 0x1 : 0x0))
   t98 = concat(0x0, ((v9503 == 1) ? 0x1 : 0x0))
   t99 = (v9525 ^ v9523)
  t100 = (v9527 * v9523)
  t101 = (v9538 >> 0x3c)
  t102 = (v9547 >> 0x20)
  t103 = (v9549 >> (zext<64>(extract<7:0>(v9540)) & 0x3f))
  t104 = (v9556 ^ v9534)
  t105 = (v9563 * v9523)
  t106 = (v9570 ^ v9353)
  t107 = concat(0x0, ((v9603 == 0) ? 0x1 : 0x0))
  t108 = concat(0x0, ((v9603 == 1) ? 0x1 : 0x0))
  t109 = (v9631 ^ v9629)
  t110 = (v9633 * v9629)
  t111 = (v9644 >> 0x3c)
  t112 = (v9653 >> 0x20)
  t113 = (v9655 >> (zext<64>(extract<7:0>(v9646)) & 0x3f))
  t114 = (v9662 ^ v9640)
  t115 = (v9669 * v9629)
  t116 = zext<?>(v9680)
  t117 = concat(extract<63:8>(v9681), (((v9503 == 1) ? 0x1 : 0x0) & ((v9603 == 1) ? 0x1 : 0x0)))
  t118 = concat(0x0, (0x1 & (((v9503 == 1) ? 0x1 : 0x0) & ((v9603 == 1) ? 0x1 : 0x0))))
  t119 = (v9676 ^ v9353)
  t120 = concat(0x0, ((v9728 == 0) ? 0x1 : 0x0))
  t121 = concat(0x0, ((v9728 == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v9741)
  t123 = (v9753 ^ v9751)
  t124 = (v9755 * v9751)
  t125 = (v9766 >> 0x3c)
  t126 = (v9775 >> 0x20)
  t127 = (v9777 >> (zext<64>(extract<7:0>(v9768)) & 0x3f))
  t128 = (v9784 ^ v9762)
  t129 = (v9791 * v9751)
  t130 = (v9798 ^ v9353)
  t131 = (v9820 - v9108)
  t132 = (v9822 - v9221)
  t133 = (v9857 + v9849)
  t134 = zext<?>(v9868)
  t135 = zext<?>(v9871)
  t136 = (v9859 * v9872)
  t137 = (v9894 + v9108)
  t138 = (v9907 + v9890)
  t139 = (v9959 - v9909)
  t140 = (v10327 - v9108)
  t141 = (v10329 - v9221)
  t142 = (v10345 - v9890)
  t143 = (v10353 - v10138)
  t144 = (v10369 + v10361)
  t145 = (v9108 + v3287)
  t146 = (v10379 + v9894)
  t147 = (v10387 + v9890)
  t148 = (v10395 + v10138)
  t149 = (v10411 + v10403)
  t150 = (v10467 * v10469)
  t151 = (v10477 * v10475)
  t152 = (v10485 * v10479)
  t153 = (v10491 * v10479)
  t154 = (v10459 + v10481)
  t155 = (v10471 + v10510)
  t156 = (v10487 - v10510)
  t157 = (v10498 - v10536)
  t158 = (v10481 - v10536)
  t159 = (v10569 + v10552)
  t160 = (v10585 * v9872)
  t161 = (v10577 - v10587)
  t162 = (v10599 + v10591)
  t163 = (v10544 - v10587)
  t164 = (v10609 + v10587)
  t165 = (v10617 - v10633)
  t166 = (v10625 + v10633)
  t167 = zext<?>(v10665)
  t168 = zext<?>(v10677)
  t169 = zext<?>(v10680)
  t170 = zext<?>(v10688)
  t171 = zext<?>(v10712)
  t172 = concat(extract<63:8>(v10657), 0x1)
  t173 = zext<?>(v10805)
  t174 = zext<?>(v10813)
  t175 = (v10821 * v10814)
  t176 = (v10829 * v10827)
  t177 = extract<127:64>((zext<?>(v10829) * 0x7dde7f704d28c36c))
  t178 = (v10832 + v10823)
  t179 = (v10831 + v10844)
  t180 = ((v10854 + v10836) + zext<?>(v10848))
  t181 = (v10938 * v10940)
  t182 = (v10940 + v10930)
  t183 = (v10958 | v8141)
  t184 = (v10965 * v10946)
  t185 = (v10942 + v10930)
  t186 = (v10976 - v10972)
  t187 = (v10946 - v10972)
  t188 = (v11033 * v11035)
  t189 = (v10930 + v11041)
  t190 = (v11043 - v10972)
  t191 = (v11045 - v11037)
  t192 = (v10972 + v11014)
  t193 = (v11004 - v11037)
  t194 = (v11077 + v11037)
  t195 = (v11085 - v11103)
  t196 = (v11093 + v11103)
  t197 = (v11148 * v10814)
  t198 = (v11156 * v11154)
  t199 = extract<127:64>((zext<?>(v11156) * 0xdd1f80fe07ea2cee))
  t200 = (v11159 + v11150)
  t201 = (v11158 + v11171)
  t202 = ((v11181 + v11163) + zext<?>(v11175))
  t203 = (v11267 * v11265)
  t204 = (v11269 + v7826)
  t205 = (v11261 * v11281)
  t206 = (v11287 * v11041)
  t207 = (v11259 * v11265)
  t208 = (v11289 + v11283)
  t209 = (v11293 + v11283)
  t210 = (v11346 | v11035)
  t211 = (v11329 * v11348)
  t212 = (v11355 + v11321)
  t213 = (v11378 * v10814)
  t214 = (v11386 * v11384)
  t215 = extract<127:64>((zext<?>(v11386) * 0xa82bbccee157ae8))
  t216 = (v11389 + v11380)
  t217 = (v11393 + v11403)
  t218 = ((v11413 + v11395) + zext<?>(v11407))
  t219 = (v11348 | v10954)
  t220 = zext<?>(v11565)
  t221 = concat(extract<63:8>(v11566), (((v9603 == 0) ? 0x1 : 0x0) | v9736))
  t222 = zext<?>(v11586)
  t223 = concat(extract<63:8>(v11587), ((v9503 == 0) ? 0x1 : 0x0))
  t224 = concat(extract<63:8>(v11587), (((v9503 == 0) ? 0x1 : 0x0) | (((v9603 == 0) ? 0x1 : 0x0) | v9736)))
  t225 = concat(extract<63:8>(v11587), ((((v9503 == 0) ? 0x1 : 0x0) | (((v9603 == 0) ? 0x1 : 0x0) | v9736)) & 0xf0))
  t226 = zext<?>(v11611)
  t227 = zext<?>(v11614)
  t228 = (v11615 | v11339)
  t229 = (v11629 * v11622)
  t230 = (v11635 + v11631)
  t231 = (v11637 * v3458)
  t232 = zext<?>(v11671)
  t233 = zext<?>(v11681)
  t234 = zext<?>(v11684)
  t235 = zext<?>(v11692)
  t236 = (v11745 | v11711)
  t237 = (v11766 * v11759)
  t238 = (v11774 * v11772)
  t239 = extract<127:64>((zext<?>(v11774) * 0x2fce144b41380c50))
  t240 = (v11777 + v11768)
  t241 = (v11776 + v11789)
  t242 = ((v11799 + v11781) + zext<?>(v11793))
  t243 = (v11870 * v11872)
  t244 = (v11874 + v11878)
  t245 = (v11894 + v11890)
  t246 = (v11866 + v11896)
  t247 = (v11912 - v11896)
  t248 = (v11922 | v11510)
  t249 = (v11914 * v11933)
  t250 = (v11944 * v11872)
  t251 = (v11946 + v11878)
  t252 = (v11958 - v11890)
  t253 = (v11950 - v11890)
  t254 = (v11904 + v11940)
  t255 = (v11960 - v11940)
  t256 = (v11968 - v11940)
  t257 = (v11976 + v12000)
  t258 = (v11992 - v12000)
  t259 = (v12045 * v11759)
  t260 = (v12053 * v12051)
  t261 = extract<127:64>((zext<?>(v12053) * 0xd30d53e1b5ad46e4))
  t262 = (v12056 + v12047)
  t263 = (v12055 + v12068)
  t264 = ((v12078 + v12060) + zext<?>(v12072))
  t265 = (v12143 + v9021)
  t266 = (v12145 * v12153)
  t267 = (v12159 - v12155)
  t268 = (v12169 + v12161)
  t269 = (v12179 + v12155)
  t270 = (v12193 - v12185)
  t271 = (v12185 + v12203)
  t272 = (v12209 - v12207)
  t273 = (v12219 + v12211)
  t274 = (v12233 - v12185)
  t275 = (v12235 - v12203)
  t276 = (v12259 + v12251)
  t277 = (v12269 - v12185)
  t278 = (v12271 - v12203)
  t279 = (v12261 * v11035)
  t280 = (v12293 - v12287)
  t281 = (v12309 + v12301)
  t282 = (v12207 + v3287)
  t283 = (v12327 + v12287)
  t284 = (v12343 + v12335)
  t285 = (v12378 * v12153)
  t286 = (v12384 * v12153)
  t287 = (v12390 + v12386)
  t288 = (v12386 - v12400)
  t289 = (v12412 + v12404)
  t290 = (v12404 - v12422)
  t291 = (v12434 + v12426)
  t292 = (v12456 + v12448)
  t293 = (v12458 * v12291)
  t294 = (v12448 - v12466)
  t295 = (v12478 + v12470)
  t296 = (v12470 - v12488)
  t297 = (v12500 + v12492)
  t298 = (v12380 + v3419)
  t299 = (v12514 + v12400)
  t300 = (v12522 + v12422)
  t301 = (v12538 + v12466)
  t302 = (v12546 + v12488)
  t303 = (v12562 + v10425)
  t304 = (v12578 + v12570)
  t305 = (v12672 * v12887)
  t306 = (v12893 >> 0x20)
  t307 = (v12902 >> 0x3c)
  t308 = (v12895 >> (zext<64>(extract<7:0>(v12904)) & 0x3f))
  t309 = (v12911 ^ v12889)
  t310 = (v12920 * v12887)
  t311 = (v12927 ^ v12883)
  t312 = (v12938 * v12931)
  t313 = (v12944 ^ v12940)
  t314 = concat(extract<63:8>(v12946), 0x0)
  t315 = concat(extract<63:8>(v12946), 0x8)
  t316 = extract<63:56>(v2048)
  t317 = extract<55:48>(v2048)
  t318 = extract<47:40>(v2048)
  t319 = extract<39:32>(v2048)
  t320 = extract<31:24>(v2048)
  t321 = extract<23:16>(v2048)
  t322 = extract<15:8>(v2048)
  t323 = extract<63:56>(v2050)
  t324 = extract<55:48>(v2050)
  t325 = extract<47:40>(v2050)
  t326 = extract<39:32>(v2050)
  t327 = extract<31:24>(v2050)
  t328 = extract<23:16>(v2050)
  t329 = extract<15:8>(v2050)
  t330 = extract<63:56>(v2054)
  t331 = extract<55:48>(v2054)
  t332 = extract<47:40>(v2054)
  t333 = extract<39:32>(v2054)
  t334 = extract<31:24>(v2054)
  t335 = extract<23:16>(v2054)
  t336 = extract<15:8>(v2054)
  t337 = extract<63:56>(v2058)
  t338 = extract<55:48>(v2058)
  t339 = extract<47:40>(v2058)
  t340 = extract<39:32>(v2058)
  t341 = extract<31:24>(v2058)
  t342 = extract<23:16>(v2058)
  t343 = extract<15:8>(v2058)
  t344 = extract<63:56>(v2056)
  t345 = extract<55:48>(v2056)
  t346 = extract<47:40>(v2056)
  t347 = extract<39:32>(v2056)
  t348 = extract<31:24>(v2056)
  t349 = extract<23:16>(v2056)
  t350 = extract<15:8>(v2056)
  t351 = extract<63:56>(v2051)
  t352 = extract<55:48>(v2051)
  t353 = extract<47:40>(v2051)
  t354 = extract<39:32>(v2051)
  t355 = extract<31:24>(v2051)
  t356 = extract<23:16>(v2051)
  t357 = extract<15:8>(v2051)
  t358 = extract<63:56>(v2053)
  t359 = extract<55:48>(v2053)
  t360 = extract<47:40>(v2053)
  t361 = extract<39:32>(v2053)
  t362 = extract<31:24>(v2053)
  t363 = extract<23:16>(v2053)
  t364 = extract<15:8>(v2053)
  t365 = extract<63:56>(v2055)
  t366 = extract<55:48>(v2055)
  t367 = extract<47:40>(v2055)
  t368 = extract<39:32>(v2055)
  t369 = extract<31:24>(v2055)
  t370 = extract<23:16>(v2055)
  t371 = extract<15:8>(v2055)
  t372 = extract<63:56>(v2057)
  t373 = extract<55:48>(v2057)
  t374 = extract<47:40>(v2057)
  t375 = extract<39:32>(v2057)
  t376 = extract<31:24>(v2057)
  t377 = extract<23:16>(v2057)
  t378 = extract<15:8>(v2057)
  t379 = extract<63:56>(v2403)
  t380 = extract<55:48>(v2403)
  t381 = extract<47:40>(v2403)
  t382 = extract<39:32>(v2403)
  t383 = extract<31:24>(v2403)
  t384 = extract<23:16>(v2403)
  t385 = extract<15:8>(v2403)
  t386 = extract<63:56>(v2059)
  t387 = extract<55:48>(v2059)
  t388 = extract<47:40>(v2059)
  t389 = extract<39:32>(v2059)
  t390 = extract<31:24>(v2059)
  t391 = extract<23:16>(v2059)
  t392 = extract<15:8>(v2059)
  t393 = extract<63:56>(v2049)
  t394 = extract<55:48>(v2049)
  t395 = extract<47:40>(v2049)
  t396 = extract<39:32>(v2049)
  t397 = extract<31:24>(v2049)
  t398 = extract<23:16>(v2049)
  t399 = extract<15:8>(v2049)
  t400 = extract<63:56>(v3300)
  t401 = extract<55:48>(v3300)
  t402 = extract<47:40>(v3300)
  t403 = extract<39:32>(v3300)
  t404 = extract<31:24>(v3300)
  t405 = extract<23:16>(v3300)
  t406 = extract<15:8>(v3300)
  t407 = extract<63:56>(v3339)
  t408 = extract<55:48>(v3339)
  t409 = extract<47:40>(v3339)
  t410 = extract<39:32>(v3339)
  t411 = extract<31:24>(v3339)
  t412 = extract<23:16>(v3339)
  t413 = extract<15:8>(v3339)
  t414 = extract<63:56>(v3378)
  t415 = extract<55:48>(v3378)
  t416 = extract<47:40>(v3378)
  t417 = extract<39:32>(v3378)
  t418 = extract<31:24>(v3378)
  t419 = extract<23:16>(v3378)
  t420 = extract<15:8>(v3378)
  t421 = extract<63:56>(v3432)
  t422 = extract<55:48>(v3432)
  t423 = extract<47:40>(v3432)
  t424 = extract<39:32>(v3432)
  t425 = extract<31:24>(v3432)
  t426 = extract<23:16>(v3432)
  t427 = extract<15:8>(v3432)
  t428 = extract<63:56>(v3445)
  t429 = extract<55:48>(v3445)
  t430 = extract<47:40>(v3445)
  t431 = extract<39:32>(v3445)
  t432 = extract<31:24>(v3445)
  t433 = extract<23:16>(v3445)
  t434 = extract<15:8>(v3445)
  t435 = extract<63:56>(v3458)
  t436 = extract<55:48>(v3458)
  t437 = extract<47:40>(v3458)
  t438 = extract<39:32>(v3458)
  t439 = extract<31:24>(v3458)
  t440 = extract<23:16>(v3458)
  t441 = extract<15:8>(v3458)
  t442 = extract<63:56>(v3497)
  t443 = extract<55:48>(v3497)
  t444 = extract<47:40>(v3497)
  t445 = extract<39:32>(v3497)
  t446 = extract<31:24>(v3497)
  t447 = extract<23:16>(v3497)
  t448 = extract<15:8>(v3497)
  t449 = extract<31:0>((v6886 + v6884))
  t450 = (v6888 & 0x1fffffff)
  t451 = (v6891 - 0x1120)
  t452 = (extract<31:0>(v6901) + extract<31:0>(v6923))
  t453 = (v6925 & 0x1fffffff)
  t454 = ((((v6917 == 1) ? 0x1 : 0x0) & ((v6964 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6952))
  t455 = zext<?>(v6992)
  t456 = extract<63:56>(v7864)
  t457 = extract<55:48>(v7864)
  t458 = extract<47:40>(v7864)
  t459 = extract<39:32>(v7864)
  t460 = extract<31:24>(v7864)
  t461 = extract<23:16>(v7864)
  t462 = extract<15:8>(v7864)
  t463 = extract<63:56>(v7826)
  t464 = extract<55:48>(v7826)
  t465 = extract<47:40>(v7826)
  t466 = extract<39:32>(v7826)
  t467 = extract<31:24>(v7826)
  t468 = extract<23:16>(v7826)
  t469 = extract<15:8>(v7826)
  t470 = extract<63:56>(v7890)
  t471 = extract<55:48>(v7890)
  t472 = extract<47:40>(v7890)
  t473 = extract<39:32>(v7890)
  t474 = extract<31:24>(v7890)
  t475 = extract<23:16>(v7890)
  t476 = extract<15:8>(v7890)
  t477 = (v8119 - v8126)
  t478 = (extract<31:0>(v8138) & extract<31:0>(v8066))
  t479 = extract<63:56>(v8141)
  t480 = extract<55:48>(v8141)
  t481 = extract<47:40>(v8141)
  t482 = extract<39:32>(v8141)
  t483 = extract<31:24>(v8140)
  t484 = extract<23:16>(v8140)
  t485 = extract<15:8>(v8140)
  t486 = extract<63:56>(v9021)
  t487 = extract<55:48>(v9021)
  t488 = extract<47:40>(v9021)
  t489 = extract<39:32>(v9021)
  t490 = extract<31:24>(v9021)
  t491 = extract<23:16>(v9021)
  t492 = extract<15:8>(v9021)
  t493 = extract<63:56>(v9365)
  t494 = extract<55:48>(v9365)
  t495 = extract<47:40>(v9365)
  t496 = extract<39:32>(v9365)
  t497 = extract<31:24>(v9365)
  t498 = extract<23:16>(v9365)
  t499 = extract<15:8>(v9365)
  t500 = extract<63:56>(v9384)
  t501 = extract<55:48>(v9384)
  t502 = extract<47:40>(v9384)
  t503 = extract<39:32>(v9384)
  t504 = extract<31:24>(v9384)
  t505 = extract<23:16>(v9384)
  t506 = extract<15:8>(v9384)
  t507 = extract<63:56>(v9399)
  t508 = extract<55:48>(v9399)
  t509 = extract<47:40>(v9399)
  t510 = extract<39:32>(v9399)
  t511 = extract<31:24>(v9399)
  t512 = extract<23:16>(v9399)
  t513 = extract<15:8>(v9399)
  t514 = extract<63:56>(v9418)
  t515 = extract<55:48>(v9418)
  t516 = extract<47:40>(v9418)
  t517 = extract<39:32>(v9418)
  t518 = extract<31:24>(v9418)
  t519 = extract<23:16>(v9418)
  t520 = extract<15:8>(v9418)
  t521 = (v9474 - v9481)
  t522 = extract<31:0>(v9505)
  t523 = ((v9503 == 1) ? 0x1 : 0x0)
  t524 = extract<31:0>(v9514)
  t525 = (v9574 - v9581)
  t526 = extract<31:0>(v9605)
  t527 = (v9699 - v9706)
  t528 = extract<31:0>(v9730)
  t529 = extract<31:0>(v9739)
  t530 = ((v9728 == 1) ? 0x1 : 0x0)
  t531 = extract<63:56>(v9802)
  t532 = extract<55:48>(v9802)
  t533 = extract<47:40>(v9802)
  t534 = extract<39:32>(v9802)
  t535 = extract<31:24>(v9802)
  t536 = extract<23:16>(v9802)
  t537 = extract<15:8>(v9802)
  t538 = (0x1 & (((v9503 == 1) ? 0x1 : 0x0) & ((v9603 == 1) ? 0x1 : 0x0)))
  t539 = zext<?>(v9867)
  t540 = (v9868 & v9741)
  t541 = extract<63:56>(v9872)
  t542 = extract<55:48>(v9872)
  t543 = extract<47:40>(v9872)
  t544 = extract<39:32>(v9872)
  t545 = extract<31:24>(v9871)
  t546 = extract<23:16>(v9871)
  t547 = extract<15:8>(v9871)
  t548 = extract<63:56>(v9894)
  t549 = extract<55:48>(v9894)
  t550 = extract<47:40>(v9894)
  t551 = extract<39:32>(v9894)
  t552 = extract<31:24>(v9894)
  t553 = extract<23:16>(v9894)
  t554 = extract<15:8>(v9894)
  t555 = extract<63:56>(v10195)
  t556 = extract<55:48>(v10195)
  t557 = extract<47:40>(v10195)
  t558 = extract<39:32>(v10195)
  t559 = extract<31:24>(v10195)
  t560 = extract<23:16>(v10195)
  t561 = extract<15:8>(v10195)
  t562 = extract<63:56>(v10425)
  t563 = extract<55:48>(v10425)
  t564 = extract<47:40>(v10425)
  t565 = extract<39:32>(v10425)
  t566 = extract<31:24>(v10425)
  t567 = extract<23:16>(v10425)
  t568 = extract<15:8>(v10425)
  t569 = (v10677 | extract<31:0>(v9605))
  t570 = (v10680 | v10665)
  t571 = (v10688 & 0xf0)
  t572 = extract<63:56>(v10433)
  t573 = extract<55:48>(v10433)
  t574 = extract<47:40>(v10433)
  t575 = extract<39:32>(v10433)
  t576 = extract<31:24>(v10433)
  t577 = extract<23:16>(v10433)
  t578 = extract<15:8>(v10433)
  t579 = extract<63:56>(v10657)
  t580 = extract<55:48>(v10657)
  t581 = extract<47:40>(v10657)
  t582 = extract<39:32>(v10657)
  t583 = extract<31:24>(v10657)
  t584 = extract<23:16>(v10657)
  t585 = extract<15:8>(v10657)
  t586 = (v10712 & 0x1)
  t587 = (v10805 | 0x1)
  t588 = extract<63:56>(v11140)
  t589 = extract<55:48>(v11140)
  t590 = extract<47:40>(v11140)
  t591 = extract<39:32>(v11140)
  t592 = extract<31:24>(v11140)
  t593 = extract<23:16>(v11140)
  t594 = extract<15:8>(v11140)
  t595 = extract<63:56>(v11359)
  t596 = extract<55:48>(v11359)
  t597 = extract<47:40>(v11359)
  t598 = extract<39:32>(v11359)
  t599 = extract<31:24>(v11359)
  t600 = extract<23:16>(v11359)
  t601 = extract<15:8>(v11359)
  t602 = ((((v9503 == 0) ? 0x1 : 0x0) | (((v9603 == 0) ? 0x1 : 0x0) | v9736)) & 0xf0)
  t603 = zext<?>(v11610)
  t604 = (v11611 & 0x1)
  t605 = extract<63:56>(v11645)
  t606 = extract<55:48>(v11645)
  t607 = extract<47:40>(v11645)
  t608 = extract<39:32>(v11645)
  t609 = extract<31:24>(v11645)
  t610 = extract<23:16>(v11645)
  t611 = extract<15:8>(v11645)
  t612 = (extract<31:0>(v11669) & extract<31:0>(v9514))
  t613 = (v11681 & 0x1)
  t614 = (v11671 & v11684)
  t615 = extract<63:56>(v12026)
  t616 = extract<55:48>(v12026)
  t617 = extract<47:40>(v12026)
  t618 = extract<39:32>(v12026)
  t619 = extract<31:24>(v12026)
  t620 = extract<23:16>(v12026)
  t621 = extract<15:8>(v12026)
  t622 = extract<63:56>(v12359)
  t623 = extract<55:48>(v12359)
  t624 = extract<47:40>(v12359)
  t625 = extract<39:32>(v12359)
  t626 = extract<31:24>(v12359)
  t627 = extract<23:16>(v12359)
  t628 = extract<15:8>(v12359)
  t629 = extract<63:56>(v12652)
  t630 = extract<55:48>(v12652)
  t631 = extract<47:40>(v12652)
  t632 = extract<39:32>(v12652)
  t633 = extract<31:24>(v12652)
  t634 = extract<23:16>(v12652)
  t635 = extract<15:8>(v12652)
  t636 = extract<63:56>(v12628)
  t637 = extract<55:48>(v12628)
  t638 = extract<47:40>(v12628)
  t639 = extract<39:32>(v12628)
  t640 = extract<31:24>(v12628)
  t641 = extract<23:16>(v12628)
  t642 = extract<15:8>(v12628)
  t643 = extract<63:56>(v12650)
  t644 = extract<55:48>(v12650)
  t645 = extract<47:40>(v12650)
  t646 = extract<39:32>(v12650)
  t647 = extract<31:24>(v12650)
  t648 = extract<23:16>(v12650)
  t649 = extract<15:8>(v12650)
  t650 = extract<63:56>(v12636)
  t651 = extract<55:48>(v12636)
  t652 = extract<47:40>(v12636)
  t653 = extract<39:32>(v12636)
  t654 = extract<31:24>(v12636)
  t655 = extract<23:16>(v12636)
  t656 = extract<15:8>(v12636)
  t657 = extract<63:56>(v12668)
  t658 = extract<55:48>(v12668)
  t659 = extract<47:40>(v12668)
  t660 = extract<39:32>(v12668)
  t661 = extract<31:24>(v12668)
  t662 = extract<23:16>(v12668)
  t663 = extract<15:8>(v12668)
  t664 = extract<63:56>(v12666)
  t665 = extract<55:48>(v12666)
  t666 = extract<47:40>(v12666)
  t667 = extract<39:32>(v12666)
  t668 = extract<31:24>(v12666)
  t669 = extract<23:16>(v12666)
  t670 = extract<15:8>(v12666)
  t671 = (v12946 - 0x40)
  t672 = (v12946 - 0x320)
  t673 = extract<63:56>(v12885)
  t674 = extract<55:48>(v12885)
  t675 = extract<47:40>(v12885)
  t676 = extract<39:32>(v12885)
  t677 = extract<31:24>(v12885)
  t678 = extract<23:16>(v12885)
  t679 = extract<15:8>(v12885)
  t680 = extract<63:56>(v12946)
  t681 = extract<55:48>(v12946)
  t682 = extract<47:40>(v12946)
  t683 = extract<39:32>(v12946)
  t684 = extract<31:24>(v12946)
  t685 = extract<23:16>(v12946)
  t686 = extract<15:8>(v12946)
  t687 = extract<63:56>(v12883)
  t688 = extract<55:48>(v12883)
  t689 = extract<47:40>(v12883)
  t690 = extract<39:32>(v12883)
  t691 = extract<31:24>(v12883)
  t692 = extract<23:16>(v12883)
  t693 = extract<15:8>(v12883)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427b468d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14135230a: mov rbp, rsp
    rbp = v2770;

    // 0x141352314: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141352323: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141352351: mov rdi, rcx
    rdi = v2826;

    // 0x141352354: mov rbx, rcx
    rbx = v2826;

    // 0x141352357: xor rdi, rsi
    rdi = v2828;

    // 0x14135235e: mov rcx, rdi
    rcx = v2841;

    // 0x141352365: mov r8, rdi
    r8 = v2841;

    // 0x141352372: mov r11, r8
    r11 = v2870;

    // 0x14135237f: mov r8, rbx
    r8 = v2832;

    // 0x141352382: xor r8, rdi
    r8 = v2879;

    // 0x141352389: mov rcx, r8
    rcx = v2890;

    // 0x141352390: mov r9, r8
    r9 = v2890;

    // 0x1413523d2: mov r8, rbx
    r8 = v2832;

    // 0x1413523d5: xor r8, rsi
    r8 = v2970;

    // 0x1413523dc: mov rcx, r8
    rcx = v2992;

    // 0x1413523e3: mov r9, r8
    r9 = v2992;

    // 0x14135241a: or rcx, rdi
    rcx = v2950;

    // 0x14135242b: mov r8, rbx
    r8 = v2832;

    // 0x14135242e: xor r8, rdi
    r8 = v3095;

    // 0x141352435: mov rcx, r8
    rcx = v3106;

    // 0x14135243c: mov r9, r8
    r9 = v3106;

    // 0x141352480: imul rcx, rdi
    rcx = v3196;

    // 0x1413524bd: imul rdx, r8
    rdx = v3257;

    // 0x1413524c1: mov rbx, r8
    rbx = v3245;

    // 0x1413524c7: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1413524d2: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1413524f6: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14135251a: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141352547: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14135254f: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14135255e: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14135256d: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14135257c: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1413525a9: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141352605: imul rdx, rdi
    rdx = v3570;

    // 0x141352612: imul rcx, r8
    rcx = v3584;

    // 0x141352645: imul rdx, rdi
    rdx = v3635;

    // 0x141352649: mov r11, rdi
    r11 = v3189;

    // 0x141352655: imul rcx, rbx
    rcx = v3651;

    // 0x141352687: imul rdx, r11
    rdx = v3702;

    // 0x141352694: imul rcx, rbx
    rcx = v3716;

    // 0x1413526ca: imul rax, r11
    rax = v3778;

    // 0x1413526d7: imul rdx, rbx
    rdx = v3792;

    // 0x1413526fc: imul r15, r11
    r15 = v3839;

    // 0x141352709: imul rdx, rbx
    rdx = v3853;

    // 0x141352735: imul rdx, r11
    rdx = v3919;

    // 0x141352748: imul rcx, rbx
    rcx = v3941;

    // 0x14135279a: imul rdx, r11
    rdx = v4048;

    // 0x1413527b9: imul rcx, rbx
    rcx = v4084;

    // 0x1413527e9: imul rdx, r11
    rdx = v4183;

    // 0x1413527f9: imul rcx, rbx
    rcx = v4197;

    // 0x141352804: mov rcx, rdi
    rcx = v3681;

    // 0x141352811: mov rdi, r8
    rdi = v3614;

    // 0x141352814: mov r9, rcx
    r9 = v4244;

    // 0x141352904: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3614;

    // 0x14135290b: mov r12, qword ptr [rbp - 0x30]
    r12 = v4244;

    // 0x14135295e: mov r9, qword ptr [rbp - 0x50]
    r9 = v3873;

    // 0x14135299e: mov r8, qword ptr [rbp - 0x78]
    r8 = v3969;

    // 0x1413529a2: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3999;

    // 0x1413529d4: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4134;

    // 0x141352a02: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4225;

    // 0x141352a13: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2805;

    // 0x141352a27: mov r10, qword ptr [rbp - 0x10]
    r10 = v3901;

    // 0x141352a2f: mov r9, qword ptr [rbp - 0x60]
    r9 = v3641;

    // 0x141352a33: imul rdx, r9
    rdx = v5011;

    // 0x141352a37: mov r11, qword ptr [rbp - 0x40]
    r11 = v3925;

    // 0x141352a41: mov r8, qword ptr [rbp - 0x58]
    r8 = v3417;

    // 0x141352a4b: mov r14, qword ptr [rbp - 0x90]
    r14 = v3277;

    // 0x141352a52: imul rcx, r14
    rcx = v5029;

    // 0x141352a88: imul rdx, r9
    rdx = v5103;

    // 0x141352a8c: mov rdi, r11
    rdi = v5019;

    // 0x141352a98: mov r11, r8
    r11 = v5037;

    // 0x141352a9e: imul rcx, r14
    rcx = v5119;

    // 0x141352ad0: imul rcx, r9
    rcx = v5180;

    // 0x141352ae0: imul rax, r14
    rax = v5194;

    // 0x141352ae9: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3746;

    // 0x141352b1b: mov r12, rdx
    r12 = v5232;

    // 0x141352bd4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3901;

    // 0x141352bdb: imul rdx, qword ptr [rbp - 0x60]
    rdx = v5607;

    // 0x141352bee: imul rcx, qword ptr [rbp - 0x90]
    rcx = v5627;

    // 0x141352bfd: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4509;

    // 0x141352c04: mov r9, qword ptr [rbp - 0x18]
    r9 = v3538;

    // 0x141352c0f: mov r10, rcx
    r10 = v5674;

    // 0x141352ce7: mov rax, qword ptr [rbp - 0x38]
    rax = v4509;

    // 0x141352cf2: mov rax, qword ptr [rbp - 0x18]
    rax = v3538;

    // 0x141352dcb: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5655;

    // 0x141352ddc: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2805;

    // 0x141352df0: mov r11, qword ptr [rbp - 0x10]
    r11 = v3901;

    // 0x141352df8: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3641;

    // 0x141352dfc: imul rdx, rdi
    rdx = v6392;

    // 0x141352e00: mov r10, qword ptr [rbp - 0x40]
    r10 = v3925;

    // 0x141352e0a: mov r9, qword ptr [rbp - 0x58]
    r9 = v3417;

    // 0x141352e14: mov r8, qword ptr [rbp - 0x90]
    r8 = v3277;

    // 0x141352e1b: imul rcx, r8
    rcx = v6410;

    // 0x141352e51: imul rdx, rdi
    rdx = v6473;

    // 0x141352e5e: imul rcx, r8
    rcx = v6487;

    // 0x141352e68: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4761;

    // 0x141352e94: mov r12, rdi
    r12 = v6525;

    // 0x141352f47: mov r10, qword ptr [rbp - 0x88]
    r10 = v3432;

    // 0x141352f4e: lea eax, [r10 + rdx]
    rax = t1;

    // 0x141352f52: and eax, 0x1fffffff
    rax = t2;

    // 0x141352f57: mov rsi, r10
    rsi = v6886;

    // 0x141352f5a: shr rsi, 0x1d
    rsi = t3;

    // 0x141352f62: setb cl
    rcx = t4;

    // 0x141352f65: add esi, ecx
    rsi = t5;

    // 0x141352f67: mov rdx, rsi
    rdx = v6926;

    // 0x141352f6a: shl rdx, 0x1d
    rdx = t6;

    // 0x141352f6e: or rax, rdx
    rax = t7;

    // 0x141352f71: mov rdx, r10
    rdx = v6886;

    // 0x141352f74: shr rdx, 0x3a
    rdx = t8;

    // 0x141352f7e: sete bl
    rbx = t9;

    // 0x141352f81: and cl, bl
    rcx = t10;

    // 0x141352f83: add cl, dl
    rcx = t11;

    // 0x141352f8f: and rdx, rax
    rdx = t12;

    // 0x141352f92: movzx eax, cl
    rax = t13;

    // 0x141352f95: shl rax, 0x3a
    rax = t14;

    // 0x141352f99: or rdx, rax
    rdx = t15;

    // 0x141352fa9: mov r14, qword ptr [rbp - 0x20]
    r14 = v2805;

    // 0x141352fc5: mov rcx, rsi
    rcx = v7051;

    // 0x141352fc8: sub rcx, rdx
    rcx = t16;

    // 0x141352fce: imul rcx, rax
    rcx = v7055;

    // 0x141352fe4: mov r13, qword ptr [rbp - 0x58]
    r13 = v3417;

    // 0x141352fe8: mov rcx, r13
    rcx = v7080;

    // 0x141352ffe: mov rdi, rax
    rdi = v7102;

    // 0x14135300e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3901;

    // 0x141353012: mov rcx, rdx
    rcx = v7121;

    // 0x141353035: mov r9, rdx
    r9 = v7152;

    // 0x141353042: mov rax, r8
    rax = v7069;

    // 0x14135304c: mov rcx, r8
    rcx = v7173;

    // 0x141353053: mov rdx, r8
    rdx = v7173;

    // 0x14135307b: mov r8, rax
    r8 = v7164;

    // 0x14135307e: mov r9, rax
    r9 = v7164;

    // 0x141353088: mov rcx, r8
    rcx = v7236;

    // 0x14135308f: mov rax, r8
    rax = v7236;

    // 0x1413530a0: imul rdi, r15
    rdi = v7110;

    // 0x1413530ab: imul rbx, qword ptr [rbp - 0x60]
    rbx = v7135;

    // 0x1413530b3: mov rdi, rax
    rdi = v7272;

    // 0x1413530e2: mov rax, r9
    rax = v7227;

    // 0x1413530ec: mov rsi, r9
    rsi = v7227;

    // 0x1413530f6: mov rcx, rsi
    rcx = v7366;

    // 0x1413530fd: mov r8, rsi
    r8 = v7366;

    // 0x141353131: mov r9, rcx
    r9 = v7451;

    // 0x141353145: mov rsi, rax
    rsi = v7344;

    // 0x14135314f: mov rcx, rsi
    rcx = v7477;

    // 0x141353156: mov r8, rsi
    r8 = v7477;

    // 0x1413531ac: add rax, r11
    rax = v7587;

    // 0x1413531af: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3277;

    // 0x1413531b6: imul rax, rsi
    rax = v7619;

    // 0x1413531e0: mov r12, qword ptr [rbp - 0x40]
    r12 = v7029;

    // 0x1413531e4: imul rdx, r12
    rdx = v7660;

    // 0x1413531ff: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3432;

    // 0x141353206: sub rdi, rcx
    rdi = t17;

    // 0x141353213: add rdx, rdi
    rdx = t18;

    // 0x141353216: imul rdx, rsi
    rdx = v7730;

    // 0x141353231: sub rsi, rdx
    rsi = t19;

    // 0x14135323e: add rax, rsi
    rax = t20;

    // 0x141353241: add rdx, rcx
    rdx = t21;

    // 0x14135324e: add rcx, rdx
    rcx = t22;

    // 0x141353251: mov r8, rcx
    r8 = v7795;

    // 0x141353254: imul rax, r12
    rax = v7777;

    // 0x141353265: imul rcx, qword ptr [rbp - 0x120]
    rcx = t23;

    // 0x141353277: mov rsi, rcx
    rsi = v7818;

    // 0x14135327a: mov rdi, rcx
    rdi = v7818;

    // 0x14135327d: xor rsi, rdx
    rsi = t24;

    // 0x141353280: imul rsi, rdx
    rsi = t25;

    // 0x141353284: mov rcx, rsi
    rcx = v7835;

    // 0x141353287: shr rcx, 0x3c
    rcx = t26;

    // 0x14135328b: mov r9, rsi
    r9 = v7835;

    // 0x14135328e: shr r9, 0x20
    r9 = t27;

    // 0x141353292: shr r9, cl
    r9 = t28;

    // 0x141353295: add r8, rax
    r8 = t29;

    // 0x14135329f: xor r9, rsi
    r9 = t30;

    // 0x1413532a2: imul r9, rdx
    r9 = t31;

    // 0x1413532b0: mov rdx, rdi
    rdx = v7826;

    // 0x1413532b3: xor rdx, rax
    rdx = t32;

    // 0x1413532b6: imul rdx, rax
    rdx = t33;

    // 0x1413532ba: mov rcx, rdx
    rcx = v7905;

    // 0x1413532bd: shr rcx, 0x3c
    rcx = t34;

    // 0x1413532c1: mov rsi, rdx
    rsi = v7905;

    // 0x1413532c4: shr rsi, 0x20
    rsi = t35;

    // 0x1413532c8: shr rsi, cl
    rsi = t36;

    // 0x1413532cb: xor rsi, rdx
    rsi = t37;

    // 0x1413532ce: imul rsi, rax
    rsi = t38;

    // 0x1413532d2: xor rsi, r9
    rsi = t39;

    // 0x1413532df: xor rdx, rsi
    rdx = t40;

    // 0x1413532ec: mov rsi, rdi
    rsi = v7826;

    // 0x1413532ef: mov r8, rdi
    r8 = v7826;

    // 0x1413532f6: xor rsi, rax
    rsi = t41;

    // 0x1413532f9: imul rsi, rax
    rsi = t42;

    // 0x1413532fd: mov rcx, rsi
    rcx = v7985;

    // 0x141353300: shr rcx, 0x3c
    rcx = t43;

    // 0x141353304: mov rdi, rsi
    rdi = v7985;

    // 0x141353307: shr rdi, 0x20
    rdi = t44;

    // 0x14135330b: shr rdi, cl
    rdi = t45;

    // 0x14135330e: xor rdi, rsi
    rdi = t46;

    // 0x141353311: imul rdi, rax
    rdi = t47;

    // 0x141353315: xor rdi, r9
    rdi = t48;

    // 0x141353329: xor rcx, rdi
    rcx = t49;

    // 0x14135332e: or rcx, rdx
    rcx = t50;

    // 0x141353331: sete al
    rax = t51;

    // 0x14135333e: mov rsi, r8
    rsi = v7965;

    // 0x141353341: xor rsi, rdx
    rsi = t52;

    // 0x141353344: imul rsi, rdx
    rsi = t53;

    // 0x141353348: mov rcx, rsi
    rcx = v8079;

    // 0x14135334b: shr rcx, 0x3c
    rcx = t54;

    // 0x14135334f: mov rdi, rsi
    rdi = v8079;

    // 0x141353352: shr rdi, 0x20
    rdi = t55;

    // 0x141353356: shr rdi, cl
    rdi = t56;

    // 0x141353359: xor rdi, rsi
    rdi = t57;

    // 0x14135335c: imul rdi, rdx
    rdi = t58;

    // 0x141353360: xor rdi, r9
    rdi = t59;

    // 0x141353375: sete cl
    rcx = t60;

    // 0x141353378: and ecx, eax
    rcx = t61;

    // 0x141353381: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3614;

    // 0x141353385: mov r10, rcx
    r10 = v8159;

    // 0x141353388: mov rax, qword ptr [rbp - 0x18]
    rax = v3538;

    // 0x14135338c: add r10, rax
    r10 = v8163;

    // 0x141353395: mov rdx, rcx
    rdx = v8173;

    // 0x141353398: mov r12, r10
    r12 = v8165;

    // 0x14135339b: sub r12, rax
    r12 = v8184;

    // 0x14135339e: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4244;

    // 0x1413533a6: mov r14, rcx
    r14 = v8196;

    // 0x1413533a9: sub r14, rax
    r14 = v8198;

    // 0x1413533b1: add rax, rax
    rax = v8210;

    // 0x1413533b4: mov rsi, r14
    rsi = v8200;

    // 0x1413533b7: sub rsi, rax
    rsi = v8225;

    // 0x1413533ba: mov r11, rsi
    r11 = v8227;

    // 0x1413533c8: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4761;

    // 0x1413533cc: mov rax, rbx
    rax = v8250;

    // 0x1413533cf: add rax, rdi
    rax = v8194;

    // 0x1413533d2: mov r8, qword ptr [rbp - 0x50]
    r8 = v5071;

    // 0x1413533d6: add rax, r8
    rax = v8262;

    // 0x1413533d9: mov r9, qword ptr [rbp - 0x80]
    r9 = v3746;

    // 0x1413533e1: add rax, rdx
    rax = v8264;

    // 0x1413533e4: sub rdi, rsi
    rdi = v8194;

    // 0x1413533e7: add rdx, r8
    rdx = v8262;

    // 0x1413533ea: add rdx, rdi
    rdx = v8292;

    // 0x1413533f3: add rdi, rdi
    rdi = v8310;

    // 0x1413533f6: sub rcx, rsi
    rcx = v8196;

    // 0x1413533f9: add rcx, r8
    rcx = v8262;

    // 0x141353400: sub rcx, rdi
    rcx = v8333;

    // 0x14135340a: add rcx, rcx
    rcx = v8371;

    // 0x14135340d: sub rdx, rdi
    rdx = v8300;

    // 0x141353410: mov r11, rdx
    r11 = v8386;

    // 0x141353413: sub rdx, rcx
    rdx = v8386;

    // 0x141353416: mov r9, rdx
    r9 = v8396;

    // 0x14135341b: sub rax, rsi
    rax = v8276;

    // 0x14135341e: sub rax, rdi
    rax = v8413;

    // 0x141353421: sub rax, rcx
    rax = v8421;

    // 0x141353424: add rdx, rdx
    rdx = v8406;

    // 0x141353427: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4509;

    // 0x14135342b: mov rsi, rcx
    rsi = v8445;

    // 0x14135342e: add rsi, rax
    rsi = v8429;

    // 0x141353431: sub rsi, rdx
    rsi = v8449;

    // 0x141353434: mov rbx, rax
    rbx = v8429;

    // 0x141353437: sub rax, rdx
    rax = v8429;

    // 0x14135343a: mov r13, rax
    r13 = v8467;

    // 0x14135343f: add rax, rax
    rax = v8477;

    // 0x141353442: mov rdi, rsi
    rdi = v8457;

    // 0x141353445: sub rsi, rax
    rsi = v8457;

    // 0x14135345c: mov r15, r8
    r15 = v8521;

    // 0x141353477: mov rax, r9
    rax = v8404;

    // 0x1413534ef: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8607;

    // 0x14135351d: or r9, r8
    r9 = v8818;

    // 0x141353520: mov r13, r9
    r13 = v8904;

    // 0x141353531: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7276;

    // 0x141353546: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7826;

    // 0x14135354a: xor rdx, rax
    rdx = t62;

    // 0x14135354d: imul rdx, rax
    rdx = t63;

    // 0x141353551: mov rcx, rdx
    rcx = v8941;

    // 0x141353554: shr rcx, 0x3c
    rcx = t64;

    // 0x141353558: mov rsi, rdx
    rsi = v8941;

    // 0x14135355b: shr rsi, 0x20
    rsi = t65;

    // 0x14135355f: shr rsi, cl
    rsi = t66;

    // 0x141353562: xor rsi, rdx
    rsi = t67;

    // 0x141353565: imul rsi, rax
    rsi = t68;

    // 0x141353573: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2832;

    // 0x14135357a: xor rdx, rax
    rdx = v8981;

    // 0x141353581: mov rcx, rdx
    rcx = v8992;

    // 0x141353588: mov rdi, rdx
    rdi = v8992;

    // 0x141353592: xor rsi, qword ptr [rbp - 0xb8]
    rsi = t69;

    // 0x1413535bc: add rcx, rsi
    rcx = t70;

    // 0x1413535bf: mov r11, qword ptr [rbp - 0x88]
    r11 = v8141;

    // 0x1413535c6: imul rcx, r11
    rcx = t71;

    // 0x1413535ca: mov rdx, rdi
    rdx = v9050;

    // 0x1413535cd: sub rdx, rcx
    rdx = t72;

    // 0x1413535da: add rdi, rdx
    rdi = t73;

    // 0x1413535dd: imul rdi, qword ptr [rbp - 0x60]
    rdi = v9096;

    // 0x1413535e2: add rdi, rcx
    rdi = t74;

    // 0x1413535ef: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v7227;

    // 0x1413535fd: mov rcx, rsi
    rcx = v9127;

    // 0x141353604: mov rax, rsi
    rax = v9127;

    // 0x14135361c: mov rdx, rax
    rdx = v9167;

    // 0x141353626: mov r8, qword ptr [rbp - 0x20]
    r8 = v2805;

    // 0x14135362d: mov r15, qword ptr [rbp - 0x90]
    r15 = v3277;

    // 0x141353645: sub r14, rdi
    r14 = t75;

    // 0x141353648: imul r14, rax
    r14 = v9213;

    // 0x14135364c: sub rdx, rdi
    rdx = t76;

    // 0x14135364f: sub rdx, r14
    rdx = t77;

    // 0x14135365c: mov r10, qword ptr [rbp - 0x100]
    r10 = v3445;

    // 0x141353663: mov r9, r10
    r9 = v9243;

    // 0x141353666: xor r9, rax
    r9 = t78;

    // 0x141353669: imul r9, rax
    r9 = t79;

    // 0x14135366d: mov rcx, r9
    rcx = v9254;

    // 0x141353670: shr rcx, 0x3c
    rcx = t80;

    // 0x141353674: mov rsi, r9
    rsi = v9254;

    // 0x141353677: shr rsi, 0x20
    rsi = t81;

    // 0x14135367b: shr rsi, cl
    rsi = t82;

    // 0x141353688: add rcx, rdx
    rcx = t83;

    // 0x14135368b: mov rbx, rcx
    rbx = v9285;

    // 0x14135368e: xor rsi, r9
    rsi = t84;

    // 0x141353691: imul rsi, rax
    rsi = t85;

    // 0x14135369f: mov r9, r10
    r9 = v9243;

    // 0x1413536a2: xor r9, rax
    r9 = t86;

    // 0x1413536a5: imul r9, rax
    r9 = t87;

    // 0x1413536a9: mov rcx, r9
    rcx = v9317;

    // 0x1413536ac: shr rcx, 0x3c
    rcx = t88;

    // 0x1413536b0: mov rdx, r9
    rdx = v9317;

    // 0x1413536b3: shr rdx, 0x20
    rdx = t89;

    // 0x1413536b7: shr rdx, cl
    rdx = t90;

    // 0x1413536ba: xor rdx, r9
    rdx = t91;

    // 0x1413536bd: imul rdx, rax
    rdx = t92;

    // 0x1413536cf: mov rax, qword ptr [rbp - 0x130]
    rax = v3497;

    // 0x1413536d6: add rax, rcx
    rax = t93;

    // 0x1413536e0: imul rax, r11
    rax = t94;

    // 0x1413536eb: sub rcx, rax
    rcx = t95;

    // 0x1413536f5: add r12, rcx
    r12 = v9399;

    // 0x141353707: mov rax, qword ptr [rbp - 0x10]
    rax = v7597;

    // 0x141353716: xor rsi, rdx
    rsi = t96;

    // 0x14135372b: setne r8b
    r8 = t97;

    // 0x141353733: sete al
    rax = t98;

    // 0x141353746: mov r8, r10
    r8 = v9243;

    // 0x141353749: xor r8, rsi
    r8 = t99;

    // 0x14135374c: imul r8, rsi
    r8 = t100;

    // 0x141353750: mov rcx, r8
    rcx = v9534;

    // 0x141353753: shr rcx, 0x3c
    rcx = t101;

    // 0x141353757: mov r9, r8
    r9 = v9534;

    // 0x14135375a: shr r9, 0x20
    r9 = t102;

    // 0x14135375e: shr r9, cl
    r9 = t103;

    // 0x141353761: xor r9, r8
    r9 = t104;

    // 0x141353764: imul r9, rsi
    r9 = t105;

    // 0x141353768: xor r9, rdx
    r9 = t106;

    // 0x14135377d: setne r8b
    r8 = t107;

    // 0x141353785: sete sil
    rsi = t108;

    // 0x141353789: mov r11, rsi
    r11 = v9614;

    // 0x14135379d: mov r8, r10
    r8 = v9243;

    // 0x1413537a0: xor r8, rsi
    r8 = t109;

    // 0x1413537a3: imul r8, rsi
    r8 = t110;

    // 0x1413537a7: mov rcx, r8
    rcx = v9640;

    // 0x1413537aa: shr rcx, 0x3c
    rcx = t111;

    // 0x1413537ae: mov r9, r8
    r9 = v9640;

    // 0x1413537b1: shr r9, 0x20
    r9 = t112;

    // 0x1413537b5: shr r9, cl
    r9 = t113;

    // 0x1413537b8: xor r9, r8
    r9 = t114;

    // 0x1413537bb: imul r9, rsi
    r9 = t115;

    // 0x1413537bf: mov ecx, eax
    rcx = t116;

    // 0x1413537c1: and cl, r11b
    rcx = t117;

    // 0x1413537c7: and sil, cl
    rsi = t118;

    // 0x1413537ca: xor r9, rdx
    r9 = t119;

    // 0x1413537df: setne r8b
    r8 = t120;

    // 0x1413537e7: sete al
    rax = t121;

    // 0x1413537ea: mov r11d, eax
    r11 = t122;

    // 0x1413537fd: mov rax, r10
    rax = v9243;

    // 0x141353800: xor rax, r9
    rax = t123;

    // 0x141353803: imul rax, r9
    rax = t124;

    // 0x141353807: mov rcx, rax
    rcx = v9762;

    // 0x14135380a: shr rcx, 0x3c
    rcx = t125;

    // 0x14135380e: mov r8, rax
    r8 = v9762;

    // 0x141353811: shr r8, 0x20
    r8 = t126;

    // 0x141353815: shr r8, cl
    r8 = t127;

    // 0x141353818: xor r8, rax
    r8 = t128;

    // 0x14135381b: imul r8, r9
    r8 = t129;

    // 0x14135381f: xor r8, rdx
    r8 = t130;

    // 0x141353829: mov rcx, r8
    rcx = v9802;

    // 0x14135382c: sub rcx, rdi
    rcx = t131;

    // 0x14135382f: sub rcx, r14
    rcx = t132;

    // 0x141353839: sub rcx, rbx
    rcx = v9830;

    // 0x141353846: add r13, rcx
    r13 = t133;

    // 0x141353849: movzx eax, sil
    rax = t134;

    // 0x14135384d: and eax, r11d
    rax = t135;

    // 0x141353854: imul r13, rax
    r13 = t136;

    // 0x141353858: lea rax, [r14 + rbx]
    rax = v9221;

    // 0x141353863: lea rsi, [rax + rdi]
    rsi = t137;

    // 0x141353867: add rsi, r13
    rsi = t138;

    // 0x141353874: mov rdx, qword ptr [rbp - 0x118]
    rdx = v2792;

    // 0x14135387b: mov r11, rdx
    r11 = v9919;

    // 0x14135387e: xor r11, r10
    r11 = v9917;

    // 0x141353885: mov rcx, r11
    rcx = v9930;

    // 0x14135388c: mov r12, r11
    r12 = v9930;

    // 0x1413538a0: sub rbx, rsi
    rbx = t139;

    // 0x1413538b4: mov r10, rdx
    r10 = v9919;

    // 0x1413538b7: xor r10, rsi
    r10 = v9980;

    // 0x1413538be: mov rcx, r10
    rcx = v9991;

    // 0x1413538c5: mov r11, r10
    r11 = v9991;

    // 0x1413538f0: mov rax, rdx
    rax = v9919;

    // 0x1413538f3: xor rax, r10
    rax = v10047;

    // 0x1413538fa: mov rcx, rax
    rcx = v10058;

    // 0x141353901: mov r11, rax
    r11 = v10058;

    // 0x141353908: shr r11, cl
    r11 = v10073;

    // 0x141353922: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2805;

    // 0x141353926: mov r15, qword ptr [rbp - 0x40]
    r15 = v7029;

    // 0x141353934: imul rbx, rcx
    rbx = v9961;

    // 0x141353949: mov r10, rdx
    r10 = v9919;

    // 0x14135394c: xor r10, rax
    r10 = v10151;

    // 0x141353953: mov rcx, r10
    rcx = v10162;

    // 0x14135395a: mov r11, r10
    r11 = v10162;

    // 0x14135396e: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7690;

    // 0x141353975: mov r9, qword ptr [rbp - 0xa8]
    r9 = v7864;

    // 0x1413539a8: mov r8, rcx
    r8 = v10249;

    // 0x1413539b5: mov r11, rdx
    r11 = v9919;

    // 0x1413539b8: xor r11, rax
    r11 = v10258;

    // 0x1413539bf: mov rcx, r11
    rcx = v10269;

    // 0x1413539c6: mov rdx, r11
    rdx = v10269;

    // 0x1413539e1: mov rax, rdx
    rax = v10309;

    // 0x1413539e4: sub rax, rdi
    rax = t140;

    // 0x1413539e7: sub rax, r14
    rax = t141;

    // 0x1413539ea: sub rax, qword ptr [rbp - 0x148]
    rax = v10337;

    // 0x1413539f1: sub rax, r13
    rax = t142;

    // 0x1413539f4: sub rax, rbx
    rax = t143;

    // 0x141353a01: add rcx, rax
    rcx = t144;

    // 0x141353a04: add rdi, qword ptr [rbp - 0x128]
    rdi = t145;

    // 0x141353a0b: add rdi, qword ptr [rbp - 0x150]
    rdi = t146;

    // 0x141353a12: add rdi, r13
    rdi = t147;

    // 0x141353a15: add rdi, rbx
    rdi = t148;

    // 0x141353a22: add rax, rdi
    rax = t149;

    // 0x141353a29: add rax, rcx
    rax = v10413;

    // 0x141353a2c: mov rbx, rax
    rbx = v10425;

    // 0x141353a40: mov r12, qword ptr [rbp - 0x20]
    r12 = v2805;

    // 0x141353a5e: mov rax, qword ptr [rbp - 0x108]
    rax = v3300;

    // 0x141353a65: imul rdx, rax
    rdx = t150;

    // 0x141353a73: mov r9, rax
    r9 = v10469;

    // 0x141353a76: mov r10, rax
    r10 = v10469;

    // 0x141353a79: imul r9, rcx
    r9 = t151;

    // 0x141353a87: imul rax, r10
    rax = t152;

    // 0x141353a8e: imul rcx, r10
    rcx = t153;

    // 0x141353a92: add rdi, r9
    rdi = t154;

    // 0x141353a95: imul rdi, qword ptr [rbp - 0x28]
    rdi = v10502;

    // 0x141353a9a: add rdx, rdi
    rdx = t155;

    // 0x141353a9d: sub rax, rdi
    rax = t156;

    // 0x141353aa0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9452;

    // 0x141353aa8: add rdi, rax
    rdi = v10510;

    // 0x141353aab: sub rcx, rdi
    rcx = t157;

    // 0x141353aae: sub r9, rdi
    r9 = t158;

    // 0x141353ac2: add rdi, r9
    rdi = t159;

    // 0x141353ac5: mov r9, rcx
    r9 = v10544;

    // 0x141353ac8: imul r9, qword ptr [rbp - 0x50]
    r9 = t160;

    // 0x141353acd: sub rdi, r9
    rdi = t161;

    // 0x141353ada: add r11, rdi
    r11 = t162;

    // 0x141353add: add rax, rdx
    rax = v10514;

    // 0x141353ae0: sub rcx, r9
    rcx = t163;

    // 0x141353ae3: add rax, r9
    rax = t164;

    // 0x141353ae6: imul r11, qword ptr [rbp - 0x18]
    r11 = v10601;

    // 0x141353aeb: sub rcx, r11
    rcx = t165;

    // 0x141353aee: add rax, r11
    rax = t166;

    // 0x141353af5: add rax, rcx
    rax = v10645;

    // 0x141353af8: mov edx, dword ptr [rbp - 0x80]
    rdx = t167;

    // 0x141353aff: or edx, r14d
    rdx = t167;

    // 0x141353b02: mov ecx, dword ptr [rbp - 0x30]
    rcx = t168;

    // 0x141353b05: or ecx, dword ptr [rbp - 0x38]
    rcx = t169;

    // 0x141353b08: or ecx, edx
    rcx = t170;

    // 0x141353b14: and ecx, edx
    rcx = t171;

    // 0x141353b16: mov rdi, qword ptr [rbp - 0x168]
    rdi = v7542;

    // 0x141353b24: mov rdx, r15
    rdx = v10116;

    // 0x141353b38: mov r13, qword ptr [rbp - 0x170]
    r13 = v2673;

    // 0x141353b47: setne al
    rax = t172;

    // 0x141353b4a: or al, r14b
    rax = t172;

    // 0x141353b56: and ecx, eax
    rcx = t173;

    // 0x141353b58: or ecx, edx
    rcx = t174;

    // 0x141353b64: imul rdi, rcx
    rdi = t175;

    // 0x141353b72: mov rax, rcx
    rax = v10814;

    // 0x141353b75: mul rdx
    rax = t176;
    rdx = t177;

    // 0x141353b78: add rdx, rdi
    rdx = t178;

    // 0x141353b85: add rax, rdi
    rax = t179;

    // 0x141353b92: adc rdi, rdx
    rdi = t180;

    // 0x141353b95: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3326;

    // 0x141353ba0: mov r9, qword ptr [rbp - 0x180]
    r9 = v3313;

    // 0x141353bae: add rdx, r9
    rdx = v10872;

    // 0x141353bb1: add rdx, rdi
    rdx = v10866;

    // 0x141353be0: mov rax, qword ptr [rbp - 0x188]
    rax = v3339;

    // 0x141353be7: imul r9, rax
    r9 = t181;

    // 0x141353beb: add rax, r12
    rax = t182;

    // 0x141353bee: mov rbx, qword ptr [rbp - 0x28]
    rbx = v9193;

    // 0x141353bf2: mov rdi, rbx
    rdi = v10954;

    // 0x141353bf9: or rdi, qword ptr [rbp - 0x88]
    rdi = t183;

    // 0x141353c00: imul rdi, rax
    rdi = t184;

    // 0x141353c04: add r9, r12
    r9 = t185;

    // 0x141353c07: sub r9, rdi
    r9 = t186;

    // 0x141353c0e: sub rax, rdi
    rax = t187;

    // 0x141353c11: sub rax, r9
    rax = v10996;

    // 0x141353c25: mov rdx, rax
    rdx = v11004;

    // 0x141353c28: mov r15, qword ptr [rbp - 0x50]
    r15 = v9872;

    // 0x141353c2c: imul rdx, r15
    rdx = t188;

    // 0x141353c30: mov r14, qword ptr [rbp - 0x120]
    r14 = v3378;

    // 0x141353c37: lea r11, [r12 + r14]
    r11 = t189;

    // 0x141353c3b: sub r11, rdi
    r11 = t190;

    // 0x141353c3e: sub r11, rdx
    r11 = t191;

    // 0x141353c41: sub r11, r9
    r11 = v11053;

    // 0x141353c44: add rdi, rsi
    rdi = t192;

    // 0x141353c47: add rdi, r9
    rdi = v11069;

    // 0x141353c4a: sub rax, rdx
    rax = t193;

    // 0x141353c4d: add rdi, rdx
    rdi = t194;

    // 0x141353c50: mov r10, qword ptr [rbp - 0x18]
    r10 = v10125;

    // 0x141353c54: imul r11, r10
    r11 = v11061;

    // 0x141353c58: sub rax, r11
    rax = t195;

    // 0x141353c5b: add rdi, r11
    rdi = t196;

    // 0x141353c5e: mov rsi, r8
    rsi = v10256;

    // 0x141353c6c: add rdi, rax
    rdi = v11115;

    // 0x141353c79: imul r9, rcx
    r9 = t197;

    // 0x141353c87: mov rax, rcx
    rax = v10814;

    // 0x141353c8a: mul rdx
    rax = t198;
    rdx = t199;

    // 0x141353c8d: add rdx, r9
    rdx = t200;

    // 0x141353c9a: add rax, r9
    rax = t201;

    // 0x141353ca7: adc r9, rdx
    r9 = t202;

    // 0x141353cae: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3365;

    // 0x141353cb9: mov rdi, qword ptr [rbp - 0x198]
    rdi = v3352;

    // 0x141353cc7: add rdx, rdi
    rdx = v11210;

    // 0x141353cca: add rdx, r9
    rdx = v11204;

    // 0x141353cd5: mov rdx, rbx
    rdx = v10954;

    // 0x141353cd8: mov r11, r14
    r11 = v11041;

    // 0x141353cdb: imul rdx, r14
    rdx = v11041;

    // 0x141353ce9: mov rax, rdx
    rax = v11261;

    // 0x141353cec: imul rax, rdi
    rax = t203;

    // 0x141353cf0: add rax, qword ptr [rbp - 0x78]
    rax = t204;

    // 0x141353cfe: imul rdx, r9
    rdx = t205;

    // 0x141353d0c: imul r9, r14
    r9 = t206;

    // 0x141353d10: imul r11, rdi
    r11 = t207;

    // 0x141353d14: add r9, rdx
    r9 = t208;

    // 0x141353d17: add r11, rdx
    r11 = t209;

    // 0x141353d1a: mov rdx, r11
    rdx = v11305;

    // 0x141353d1d: mov r8, qword ptr [rbp - 0x10]
    r8 = v9452;

    // 0x141353d25: add rax, r9
    rax = v11273;

    // 0x141353d28: sub rdx, r9
    rdx = v11313;

    // 0x141353d2b: mov rdi, rsi
    rdi = v11123;

    // 0x141353d2e: or rdi, r10
    rdi = v11101;

    // 0x141353d31: mov r9, rdi
    r9 = v11339;

    // 0x141353d34: or r9, r15
    r9 = t210;

    // 0x141353d37: imul rdx, r9
    rdx = t211;

    // 0x141353d3b: add rdx, rax
    rdx = t212;

    // 0x141353d4f: imul r11, rcx
    r11 = t213;

    // 0x141353d5d: mov rax, rcx
    rax = v10814;

    // 0x141353d60: mul rdx
    rax = t214;
    rdx = t215;

    // 0x141353d63: mov rcx, rax
    rcx = v11388;

    // 0x141353d66: add rdx, r11
    rdx = t216;

    // 0x141353d73: add rcx, rax
    rcx = t217;

    // 0x141353d80: adc r11, rdx
    r11 = t218;

    // 0x141353d83: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3404;

    // 0x141353d8e: mov rax, rcx
    rax = v11405;

    // 0x141353d94: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v3391;

    // 0x141353d9f: add rdx, r14
    rdx = v11438;

    // 0x141353da2: add rdx, r11
    rdx = v11425;

    // 0x141353dbd: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2792;

    // 0x141353dc8: add rax, r12
    rax = v10930;

    // 0x141353dcb: add r12, rcx
    r12 = v10930;

    // 0x141353dce: mov r11, qword ptr [rbp - 0x60]
    r11 = v3641;

    // 0x141353dd2: imul rax, r11
    rax = v11488;

    // 0x141353dd6: mov r14, rbx
    r14 = v10954;

    // 0x141353dd9: or r9, rbx
    r9 = t219;

    // 0x141353ddc: or r9, r8
    r9 = v11512;

    // 0x141353dea: add rax, r12
    rax = v11534;

    // 0x141353df4: mov edx, dword ptr [rbp - 0x38]
    rdx = t220;

    // 0x141353df7: or dl, byte ptr [rbp - 0x30]
    rdx = t221;

    // 0x141353e03: mov ecx, dword ptr [rbp - 0x80]
    rcx = t222;

    // 0x141353e06: or cl, al
    rcx = t223;

    // 0x141353e08: or cl, dl
    rcx = t224;

    // 0x141353e0a: and cl, sil
    rcx = t225;

    // 0x141353e0d: movzx eax, cl
    rax = t226;

    // 0x141353e10: and eax, dword ptr [rbp - 0x108]
    rax = t227;

    // 0x141353e16: or rax, rdi
    rax = t228;

    // 0x141353e23: imul rcx, rax
    rcx = t229;

    // 0x141353e31: add rax, rcx
    rax = t230;

    // 0x141353e34: imul rax, qword ptr [rbp - 0x1b0]
    rax = t231;

    // 0x141353e43: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v3066;

    // 0x141353e4a: or rcx, qword ptr [rbp - 0x1b8]
    rcx = v3172;

    // 0x141353e51: mov rax, qword ptr [rbp - 0x160]
    rax = v9614;

    // 0x141353e58: and eax, dword ptr [rbp - 0x110]
    rax = t232;

    // 0x141353e5e: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3277;

    // 0x141353e65: mov esi, dword ptr [rbp - 0x10c]
    rsi = t233;

    // 0x141353e6b: and esi, edx
    rsi = t234;

    // 0x141353e6d: and eax, esi
    rax = t235;

    // 0x141353e6f: mov rsi, rax
    rsi = v11693;

    // 0x141353e72: mov rax, qword ptr [rbp - 0x1d8]
    rax = v2957;

    // 0x141353e79: or rax, rcx
    rax = v11662;

    // 0x141353e7c: or rax, rsi
    rax = v11700;

    // 0x141353e87: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7451;

    // 0x141353e93: mov rbx, qword ptr [rbp - 0x40]
    rbx = v10738;

    // 0x141353e9a: or rbx, rax
    rbx = t236;

    // 0x141353e9d: or rbx, rdx
    rbx = v11752;

    // 0x141353eaa: imul rcx, rbx
    rcx = t237;

    // 0x141353eb8: mov rax, rbx
    rax = v11759;

    // 0x141353ebb: mul rdx
    rax = t238;
    rdx = t239;

    // 0x141353ebe: add rdx, rcx
    rdx = t240;

    // 0x141353ecb: add rax, rcx
    rax = t241;

    // 0x141353ed8: adc rcx, rdx
    rcx = t242;

    // 0x141353edb: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v3484;

    // 0x141353ee6: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v3471;

    // 0x141353ef4: add rdx, rdi
    rdx = v11817;

    // 0x141353ef7: add rdx, rcx
    rdx = v11811;

    // 0x141353f24: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3497;

    // 0x141353f2b: imul rcx, rdi
    rcx = t243;

    // 0x141353f2f: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v9399;

    // 0x141353f36: add rcx, rsi
    rcx = t244;

    // 0x141353f39: mov r9, r11
    r9 = v11504;

    // 0x141353f3c: imul rcx, r11
    rcx = v11880;

    // 0x141353f40: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v9384;

    // 0x141353f47: add rdx, rcx
    rdx = t245;

    // 0x141353f4a: add rax, rdx
    rax = t246;

    // 0x141353f4d: mov r11, qword ptr [rbp - 0xd0]
    r11 = v9365;

    // 0x141353f54: sub r11, rdx
    r11 = t247;

    // 0x141353f57: mov rdx, r15
    rdx = v11035;

    // 0x141353f5a: or rdx, r14
    rdx = t248;

    // 0x141353f5d: mov r12, r8
    r12 = v11315;

    // 0x141353f60: or rdx, r8
    rdx = v11924;

    // 0x141353f63: imul r11, rdx
    r11 = t249;

    // 0x141353f71: imul rdx, rdi
    rdx = t250;

    // 0x141353f75: add rdx, rsi
    rdx = t251;

    // 0x141353f78: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v9418;

    // 0x141353f7f: sub rdi, rcx
    rdi = t252;

    // 0x141353f82: sub rdx, rcx
    rdx = t253;

    // 0x141353f85: add rax, r11
    rax = t254;

    // 0x141353f88: sub rdi, r11
    rdi = t255;

    // 0x141353f8b: sub rdx, r11
    rdx = t256;

    // 0x141353f8e: imul rdi, qword ptr [rbp - 0x18]
    rdi = v11984;

    // 0x141353f93: add rax, rdi
    rax = t257;

    // 0x141353f96: sub rdx, rdi
    rdx = t258;

    // 0x141353f99: mov r8, qword ptr [rbp - 0x158]
    r8 = v10256;

    // 0x141353fa4: add rdx, rax
    rdx = v12004;

    // 0x141353fb8: imul rcx, rbx
    rcx = t259;

    // 0x141353fc6: mov rax, rbx
    rax = v11759;

    // 0x141353fc9: mul rdx
    rax = t260;
    rdx = t261;

    // 0x141353fcc: add rdx, rcx
    rdx = t262;

    // 0x141353fd9: add rax, rcx
    rax = t263;

    // 0x141353fe6: adc rcx, rdx
    rcx = t264;

    // 0x141353fe9: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v3523;

    // 0x141353ff4: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v3510;

    // 0x141354002: add rdx, rdi
    rdx = v12096;

    // 0x141354005: add rdx, rcx
    rdx = v12090;

    // 0x141354020: add rax, qword ptr [rbp - 0xf0]
    rax = t265;

    // 0x141354027: mov rbx, qword ptr [rbp - 0x88]
    rbx = v8141;

    // 0x14135402e: imul rax, rbx
    rax = t266;

    // 0x141354032: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9050;

    // 0x141354036: sub rcx, rax
    rcx = t267;

    // 0x141354043: add rdx, rcx
    rdx = t268;

    // 0x141354046: imul rdx, r9
    rdx = v12171;

    // 0x14135404a: mov r11, r9
    r11 = v11888;

    // 0x14135404d: add rdx, rax
    rdx = t269;

    // 0x14135405a: sub rdi, rdx
    rdi = t270;

    // 0x14135405d: imul rdi, r14
    rdi = v12195;

    // 0x141354061: lea rax, [rdx + rdi]
    rax = t271;

    // 0x141354065: mov r9, qword ptr [rbp - 0xf8]
    r9 = v9167;

    // 0x14135406c: sub r9, rax
    r9 = t272;

    // 0x141354079: add rcx, r9
    rcx = t273;

    // 0x141354080: mov rsi, qword ptr [rbp - 0x100]
    rsi = v9802;

    // 0x141354087: sub rsi, rdx
    rsi = t274;

    // 0x14135408a: sub rsi, rdi
    rsi = t275;

    // 0x14135408d: sub rsi, rcx
    rsi = v12243;

    // 0x14135409a: add r9, rsi
    r9 = t276;

    // 0x14135409d: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v10309;

    // 0x1413540a4: sub rsi, rdx
    rsi = t277;

    // 0x1413540a7: sub rsi, rdi
    rsi = t278;

    // 0x1413540aa: imul r9, r15
    r9 = t279;

    // 0x1413540ae: mov r10, r15
    r10 = v11035;

    // 0x1413540b1: sub rsi, rcx
    rsi = v12279;

    // 0x1413540b4: sub rsi, r9
    rsi = t280;

    // 0x1413540c1: add rdx, rsi
    rdx = t281;

    // 0x1413540c4: add rax, qword ptr [rbp - 0x128]
    rax = t282;

    // 0x1413540cb: add rax, rcx
    rax = v12319;

    // 0x1413540ce: add rax, r9
    rax = t283;

    // 0x1413540db: add rcx, rax
    rcx = t284;

    // 0x1413540de: mov r15, r8
    r15 = v12020;

    // 0x1413540e5: add rcx, rdx
    rcx = v12345;

    // 0x1413540f9: imul rax, rbx
    rax = t285;

    // 0x141354107: imul rdx, rbx
    rdx = t286;

    // 0x141354115: add rcx, rdx
    rcx = t287;

    // 0x141354118: imul rcx, r11
    rcx = v12392;

    // 0x14135411c: sub rdx, rcx
    rdx = t288;

    // 0x141354129: add rsi, rdx
    rsi = t289;

    // 0x14135412c: imul rsi, r14
    rsi = v12414;

    // 0x141354130: sub rdx, rsi
    rdx = t290;

    // 0x14135413d: add rdi, rdx
    rdi = t291;

    // 0x141354144: sub rdx, rdi
    rdx = v12426;

    // 0x141354151: add r8, rdx
    r8 = t292;

    // 0x141354154: imul r8, r10
    r8 = t293;

    // 0x141354158: sub rdx, r8
    rdx = t294;

    // 0x141354165: add r9, rdx
    r9 = t295;

    // 0x141354168: imul r9, qword ptr [rbp - 0x18]
    r9 = v12480;

    // 0x14135416d: sub rdx, r9
    rdx = t296;

    // 0x14135417a: add r11, rdx
    r11 = t297;

    // 0x141354181: add rax, qword ptr [rbp - 0x138]
    rax = t298;

    // 0x141354188: add rax, rcx
    rax = t299;

    // 0x14135418b: add rax, rsi
    rax = t300;

    // 0x14135418e: add rax, rdi
    rax = v12530;

    // 0x141354191: add rax, r8
    rax = t301;

    // 0x141354194: add rax, r9
    rax = t302;

    // 0x141354197: add rax, r11
    rax = v12554;

    // 0x14135419a: add rax, qword ptr [rbp - 0xb0]
    rax = t303;

    // 0x1413541ab: add rcx, rax
    rcx = t304;

    // 0x1413541ae: mov r12, r13
    r12 = v10763;

    // 0x1413541b8: pop rbp
    rbp = v2057;

    // 0x140484253: mov rsp, r12
    rsp = v12588;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10657;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11140;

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
    rsi = v11359;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11546;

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
    rdi = v11645;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12026;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v12622;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v12672;

    // 0x14001ac30: mov rdi, rcx
    rdi = v12616;

    // 0x14001ac3d: imul rdx, rax
    rdx = t305;

    // 0x14001ac41: mov r15, rdx
    r15 = v12889;

    // 0x14001ac44: shr r15, 0x20
    r15 = t306;

    // 0x14001ac48: mov rcx, rdx
    rcx = v12889;

    // 0x14001ac4b: shr rcx, 0x3c
    rcx = t307;

    // 0x14001ac4f: shr r15, cl
    r15 = t308;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = t309;

    // 0x14001ac5f: imul r15, rax
    r15 = t310;

    // 0x14001ac63: xor r15, rbx
    r15 = t311;

    // 0x14001ac70: imul rax, r15
    rax = t312;

    // 0x14001ac7e: xor r8, rax
    r8 = t313;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v12960;

    // 0x14027c200: mov rax, rcx
    rax = v12962;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t314;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t315;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t316;
    *(uint8_t*)0x7fff001fee4e = t317;
    *(uint8_t*)0x7fff001fee4d = t318;
    *(uint8_t*)0x7fff001fee4c = t319;
    *(uint8_t*)0x7fff001fee4b = t320;
    *(uint8_t*)0x7fff001fee4a = t321;
    *(uint8_t*)0x7fff001fee49 = t322;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t323;
    *(uint8_t*)0x7fff001fee76 = t324;
    *(uint8_t*)0x7fff001fee75 = t325;
    *(uint8_t*)0x7fff001fee74 = t326;
    *(uint8_t*)0x7fff001fee73 = t327;
    *(uint8_t*)0x7fff001fee72 = t328;
    *(uint8_t*)0x7fff001fee71 = t329;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t330;
    *(uint8_t*)0x7fff001fee96 = t331;
    *(uint8_t*)0x7fff001fee95 = t332;
    *(uint8_t*)0x7fff001fee94 = t333;
    *(uint8_t*)0x7fff001fee93 = t334;
    *(uint8_t*)0x7fff001fee92 = t335;
    *(uint8_t*)0x7fff001fee91 = t336;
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
    *(uint8_t*)0x7fff001feecf = t337;
    *(uint8_t*)0x7fff001feece = t338;
    *(uint8_t*)0x7fff001feecd = t339;
    *(uint8_t*)0x7fff001feecc = t340;
    *(uint8_t*)0x7fff001feecb = t341;
    *(uint8_t*)0x7fff001feeca = t342;
    *(uint8_t*)0x7fff001feec9 = t343;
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
    *(uint8_t*)0x7fff001fee27 = t344;
    *(uint8_t*)0x7fff001fee26 = t345;
    *(uint8_t*)0x7fff001fee25 = t346;
    *(uint8_t*)0x7fff001fee24 = t347;
    *(uint8_t*)0x7fff001fee23 = t348;
    *(uint8_t*)0x7fff001fee22 = t349;
    *(uint8_t*)0x7fff001fee21 = t350;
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
    *(uint8_t*)0x7fff001fef2f = t351;
    *(uint8_t*)0x7fff001fef2e = t352;
    *(uint8_t*)0x7fff001fef2d = t353;
    *(uint8_t*)0x7fff001fef2c = t354;
    *(uint8_t*)0x7fff001fef2b = t355;
    *(uint8_t*)0x7fff001fef2a = t356;
    *(uint8_t*)0x7fff001fef29 = t357;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t358;
    *(uint8_t*)0x7fff001fef3e = t359;
    *(uint8_t*)0x7fff001fef3d = t360;
    *(uint8_t*)0x7fff001fef3c = t361;
    *(uint8_t*)0x7fff001fef3b = t362;
    *(uint8_t*)0x7fff001fef3a = t363;
    *(uint8_t*)0x7fff001fef39 = t364;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t365;
    *(uint8_t*)0x7fff001fef46 = t366;
    *(uint8_t*)0x7fff001fef45 = t367;
    *(uint8_t*)0x7fff001fef44 = t368;
    *(uint8_t*)0x7fff001fef43 = t369;
    *(uint8_t*)0x7fff001fef42 = t370;
    *(uint8_t*)0x7fff001fef41 = t371;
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
    *(uint8_t*)0x7fff001fef67 = t372;
    *(uint8_t*)0x7fff001fef66 = t373;
    *(uint8_t*)0x7fff001fef65 = t374;
    *(uint8_t*)0x7fff001fef64 = t375;
    *(uint8_t*)0x7fff001fef63 = t376;
    *(uint8_t*)0x7fff001fef62 = t377;
    *(uint8_t*)0x7fff001fef61 = t378;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t379;
    *(uint8_t*)0x7fff001fef96 = t380;
    *(uint8_t*)0x7fff001fef95 = t381;
    *(uint8_t*)0x7fff001fef94 = t382;
    *(uint8_t*)0x7fff001fef93 = t383;
    *(uint8_t*)0x7fff001fef92 = t384;
    *(uint8_t*)0x7fff001fef91 = t385;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t386;
    *(uint8_t*)0x7fff001fef9e = t387;
    *(uint8_t*)0x7fff001fef9d = t388;
    *(uint8_t*)0x7fff001fef9c = t389;
    *(uint8_t*)0x7fff001fef9b = t390;
    *(uint8_t*)0x7fff001fef9a = t391;
    *(uint8_t*)0x7fff001fef99 = t392;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t393;
    *(uint8_t*)0x7fff001fefb6 = t394;
    *(uint8_t*)0x7fff001fefb5 = t395;
    *(uint8_t*)0x7fff001fefb4 = t396;
    *(uint8_t*)0x7fff001fefb3 = t397;
    *(uint8_t*)0x7fff001fefb2 = t398;
    *(uint8_t*)0x7fff001fefb1 = t399;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140414b84: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427b469e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427b46af: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141352309: push rbp
    *(uint8_t*)0x7fff001fee37 = t372;
    *(uint8_t*)0x7fff001fee36 = t373;
    *(uint8_t*)0x7fff001fee35 = t374;
    *(uint8_t*)0x7fff001fee34 = t375;
    *(uint8_t*)0x7fff001fee33 = t376;
    *(uint8_t*)0x7fff001fee32 = t377;
    *(uint8_t*)0x7fff001fee31 = t378;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14135231c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x1413523ba: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v2957;

    // 0x1413523cb: mov qword ptr [rbp - 0xf0], rbx
    *(uint64_t*)0x7fff001fed40 = v2832;

    // 0x1413523f7: mov qword ptr [rbp - 0xf8], r11
    *(uint64_t*)0x7fff001fed38 = v2919;

    // 0x141352411: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3066;

    // 0x14135245c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14135246a: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3172;

    // 0x141352490: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x62e9909e043e36a3;

    // 0x141352496: mov dword ptr [rbp - 0x64], ebx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x1413524a6: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x62e9909e043e36a4;

    // 0x1413524cb: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xfe;
    *(uint8_t*)0x7fff001fed0e = 0x4f;
    *(uint8_t*)0x7fff001fed0d = 0xdc;
    *(uint8_t*)0x7fff001fed0c = 0x10;
    *(uint8_t*)0x7fff001fed0b = 0x92;
    *(uint8_t*)0x7fff001fed0a = 0xc4;
    *(uint8_t*)0x7fff001fed09 = 0xb7;
    *(uint64_t*)0x7fff001fed08 = v3287;

    // 0x1413524d7: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t400;
    *(uint8_t*)0x7fff001fed2e = t401;
    *(uint8_t*)0x7fff001fed2d = t402;
    *(uint8_t*)0x7fff001fed2c = t403;
    *(uint8_t*)0x7fff001fed2b = t404;
    *(uint8_t*)0x7fff001fed2a = t405;
    *(uint8_t*)0x7fff001fed29 = t406;
    *(uint64_t*)0x7fff001fed28 = v3300;

    // 0x1413524e3: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3313;

    // 0x1413524ef: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3326;

    // 0x1413524fb: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t407;
    *(uint8_t*)0x7fff001fecae = t408;
    *(uint8_t*)0x7fff001fecad = t409;
    *(uint8_t*)0x7fff001fecac = t410;
    *(uint8_t*)0x7fff001fecab = t411;
    *(uint8_t*)0x7fff001fecaa = t412;
    *(uint8_t*)0x7fff001feca9 = t413;
    *(uint64_t*)0x7fff001feca8 = v3339;

    // 0x141352507: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3352;

    // 0x141352513: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3365;

    // 0x141352522: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t414;
    *(uint8_t*)0x7fff001fed16 = t415;
    *(uint8_t*)0x7fff001fed15 = t416;
    *(uint8_t*)0x7fff001fed14 = t417;
    *(uint8_t*)0x7fff001fed13 = t418;
    *(uint8_t*)0x7fff001fed12 = t419;
    *(uint8_t*)0x7fff001fed11 = t420;
    *(uint64_t*)0x7fff001fed10 = v3378;

    // 0x141352531: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3391;

    // 0x141352540: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3404;

    // 0x141352557: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v3419;

    // 0x141352566: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t421;
    *(uint8_t*)0x7fff001fedae = t422;
    *(uint8_t*)0x7fff001fedad = t423;
    *(uint8_t*)0x7fff001fedac = t424;
    *(uint8_t*)0x7fff001fedab = t425;
    *(uint8_t*)0x7fff001fedaa = t426;
    *(uint8_t*)0x7fff001feda9 = t427;
    *(uint64_t*)0x7fff001feda8 = v3432;

    // 0x141352575: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t428;
    *(uint8_t*)0x7fff001fed36 = t429;
    *(uint8_t*)0x7fff001fed35 = t430;
    *(uint8_t*)0x7fff001fed34 = t431;
    *(uint8_t*)0x7fff001fed33 = t432;
    *(uint8_t*)0x7fff001fed32 = t433;
    *(uint8_t*)0x7fff001fed31 = t434;
    *(uint64_t*)0x7fff001fed30 = v3445;

    // 0x141352584: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t435;
    *(uint8_t*)0x7fff001fec86 = t436;
    *(uint8_t*)0x7fff001fec85 = t437;
    *(uint8_t*)0x7fff001fec84 = t438;
    *(uint8_t*)0x7fff001fec83 = t439;
    *(uint8_t*)0x7fff001fec82 = t440;
    *(uint8_t*)0x7fff001fec81 = t441;
    *(uint64_t*)0x7fff001fec80 = v3458;

    // 0x141352593: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3471;

    // 0x1413525a2: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3484;

    // 0x1413525b1: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t442;
    *(uint8_t*)0x7fff001fed06 = t443;
    *(uint8_t*)0x7fff001fed05 = t444;
    *(uint8_t*)0x7fff001fed04 = t445;
    *(uint8_t*)0x7fff001fed03 = t446;
    *(uint8_t*)0x7fff001fed02 = t447;
    *(uint8_t*)0x7fff001fed01 = t448;
    *(uint64_t*)0x7fff001fed00 = v3497;

    // 0x1413525c0: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3510;

    // 0x1413525cf: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3523;

    // 0x1413525e3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3538;

    // 0x1413526a8: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3746;

    // 0x141352710: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3873;

    // 0x14135274f: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v3969;

    // 0x14135276d: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3999;

    // 0x14135278e: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3901;

    // 0x141352796: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3641;

    // 0x14135279e: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3925;

    // 0x1413527a8: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint64_t*)0x7fff001fedd8 = v3417;

    // 0x1413527b2: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3277;

    // 0x1413527c0: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0xc;
    *(uint8_t*)0x7fff001fed9e = 0x94;
    *(uint8_t*)0x7fff001fed9d = 0x16;
    *(uint8_t*)0x7fff001fed9c = 0xbc;
    *(uint64_t*)0x7fff001fed98 = v4134;

    // 0x1413527d4: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x141352800: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0xf2;
    *(uint8_t*)0x7fff001fedee = 0xc4;
    *(uint8_t*)0x7fff001feded = 0x1;
    *(uint8_t*)0x7fff001fedec = 0x98;
    *(uint64_t*)0x7fff001fede8 = v4225;

    // 0x141352817: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4244;

    // 0x141352832: mov dword ptr [rbp - 0xe8], edx
    *(uint32_t*)0x7fff001fed48 = 0x16341d72;

    // 0x14135283f: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3614;

    // 0x14135287d: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x141352894: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413528a9: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413528bc: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4509;

    // 0x1413528c9: mov dword ptr [rbp - 0xe0], eax
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1413528cf: cmp r15w, si
    *(bytes<0>*)<sym> = 0x26c2;

    // 0x1413528e9: cmp bx, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141352928: cmp r8w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141352932: test r9d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14135294d: cmp r10w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141352966: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4761;

    // 0x14135296e: test edi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14135298d: cmp r15w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413529a9: mov qword ptr [rdi + r8], r9
    *(uint8_t*)0x7fff001fecf7 = 0x14;
    *(uint8_t*)0x7fff001fecf6 = 0x3d;
    *(uint8_t*)0x7fff001fecf5 = 0x84;
    *(uint8_t*)0x7fff001fecf4 = 0xac;
    *(uint64_t*)0x7fff001fecf0 = v4853;

    // 0x1413529b1: test esi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413529c2: cmp r13w, r10w
    *(bytes<0>*)<sym> = 0x3b2e;

    // 0x141352a66: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5071;

    // 0x141352b30: cmp di, r14w
    *(bytes<0>*)<sym> = 0xd93e;

    // 0x141352b39: cmp r10w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141352b66: cmp r11w, r14w
    *(bytes<0>*)<sym> = 0xc4d2;

    // 0x141352b71: test r9d, 0x3fff
    *(bytes<0>*)<sym> = 0x3b2e;

    // 0x141352b82: cmp r15w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141352b8e: test ebx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141352bf9: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v5655;

    // 0x141352c64: cmp di, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141352c6d: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141352ca0: mov dword ptr [rbp - 0xa0], ecx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x141352cad: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141352cc6: cmp r13w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141352d1d: cmp r9w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141352d28: test r10d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141352d3c: test r12d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141352d4e: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141352d5d: cmp si, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141352d6a: test r15d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141352d88: cmp word ptr [rbp - 0x48], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141352d95: test edx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141352eab: cmp bx, r14w
    *(bytes<0>*)<sym> = 0xdfd7;

    // 0x141352eb5: cmp r10w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141352edf: cmp r11w, r14w
    *(bytes<0>*)<sym> = 0xca97;

    // 0x141352eea: test r9d, 0x3fff
    *(bytes<0>*)<sym> = 0x3569;

    // 0x141352efb: cmp ax, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141352f09: test r8d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141352f3f: mov dword ptr [rcx + rsi], edx
    *(uint8_t*)0x7fff001fecf3 = 0x7d;
    *(uint8_t*)0x7fff001fecf2 = 0x5a;
    *(uint8_t*)0x7fff001fecf1 = 0x60;
    *(uint32_t*)0x7fff001fecf0 = 0x7d5a6029;

    // 0x141352f4e: lea eax, [r10 + rdx]
    *(bytes<0>*)<sym> = t449;

    // 0x141352f52: and eax, 0x1fffffff
    *(bytes<0>*)<sym> = t450;

    // 0x141352f60: cmp eax, edx
    *(bytes<0>*)<sym> = t451;

    // 0x141352f65: add esi, ecx
    *(bytes<0>*)<sym> = t452;

    // 0x141352f78: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t453;

    // 0x141352f92: movzx eax, cl
    *(bytes<0>*)<sym> = t454;
    *(bytes<0>*)<sym> = t455;

    // 0x141352fad: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc505402461d2148;

    // 0x141352fba: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v7029;

    // 0x1413530a4: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v7276;

    // 0x1413530c5: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x45;
    *(uint8_t*)0x7fff001fed4e = 0x6a;
    *(uint8_t*)0x7fff001fed4d = 0x51;
    *(uint8_t*)0x7fff001fed4c = 0x35;
    *(uint8_t*)0x7fff001fed4b = 0x33;
    *(uint8_t*)0x7fff001fed4a = 0xbb;
    *(uint8_t*)0x7fff001fed49 = 0x31;
    *(uint64_t*)0x7fff001fed48 = v7313;

    // 0x1413530d2: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1413530e5: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v7227;

    // 0x141353111: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v7302;

    // 0x141353127: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x67;
    *(uint8_t*)0x7fff001fed56 = 0x26;
    *(uint8_t*)0x7fff001fed55 = 0x5e;
    *(uint8_t*)0x7fff001fed54 = 0xa2;
    *(uint8_t*)0x7fff001fed53 = 0x92;
    *(uint8_t*)0x7fff001fed52 = 0x3a;
    *(uint8_t*)0x7fff001fed51 = 0x65;
    *(uint64_t*)0x7fff001fed50 = v7433;

    // 0x141353134: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7451;

    // 0x14135317f: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x70;
    *(uint8_t*)0x7fff001fecce = 0x43;
    *(uint8_t*)0x7fff001feccd = 0xba;
    *(uint8_t*)0x7fff001feccc = 0xbe;
    *(uint8_t*)0x7fff001feccb = 0x4b;
    *(uint8_t*)0x7fff001fecca = 0xa1;
    *(uint8_t*)0x7fff001fecc9 = 0x96;
    *(uint64_t*)0x7fff001fecc8 = v7542;

    // 0x141353189: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1413531a4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7597;

    // 0x1413531eb: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v7690;

    // 0x141353298: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t456;
    *(uint8_t*)0x7fff001fed8e = t457;
    *(uint8_t*)0x7fff001fed8d = t458;
    *(uint8_t*)0x7fff001fed8c = t459;
    *(uint8_t*)0x7fff001fed8b = t460;
    *(uint8_t*)0x7fff001fed8a = t461;
    *(uint8_t*)0x7fff001fed89 = t462;
    *(uint64_t*)0x7fff001fed88 = v7864;

    // 0x1413532f2: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t463;
    *(uint8_t*)0x7fff001fedbe = t464;
    *(uint8_t*)0x7fff001fedbd = t465;
    *(uint8_t*)0x7fff001fedbc = t466;
    *(uint8_t*)0x7fff001fedbb = t467;
    *(uint8_t*)0x7fff001fedba = t468;
    *(uint8_t*)0x7fff001fedb9 = t469;
    *(uint64_t*)0x7fff001fedb8 = v7826;

    // 0x141353318: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t470;
    *(uint8_t*)0x7fff001fed7e = t471;
    *(uint8_t*)0x7fff001fed7d = t472;
    *(uint8_t*)0x7fff001fed7c = t473;
    *(uint8_t*)0x7fff001fed7b = t474;
    *(uint8_t*)0x7fff001fed7a = t475;
    *(uint8_t*)0x7fff001fed79 = t476;
    *(uint64_t*)0x7fff001fed78 = v7890;

    // 0x14135336d: cmp rdi, rcx
    *(bytes<0>*)<sym> = t477;

    // 0x141353378: and ecx, eax
    *(bytes<0>*)<sym> = t478;

    // 0x14135337a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t479;
    *(uint8_t*)0x7fff001fedae = t480;
    *(uint8_t*)0x7fff001fedad = t481;
    *(uint8_t*)0x7fff001fedac = t482;
    *(uint8_t*)0x7fff001fedab = t483;
    *(uint8_t*)0x7fff001fedaa = t484;
    *(uint8_t*)0x7fff001feda9 = t485;
    *(uint64_t*)0x7fff001feda8 = v8141;

    // 0x1413533bd: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v8227;

    // 0x1413533fc: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8333;

    // 0x141353403: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8352;

    // 0x14135346c: and qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = 0xfecba6c2;

    // 0x14135347d: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v8582;

    // 0x141353487: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8607;

    // 0x141353496: cmp qword ptr [rbp - 0x18], r10
    *(bytes<0>*)<sym> = v3538;

    // 0x1413534a0: cmp r12, r14
    *(bytes<0>*)<sym> = v8186;

    // 0x1413534a9: cmp r12, r10
    *(bytes<0>*)<sym> = v8186;

    // 0x1413534b2: cmp qword ptr [rbp - 0xc0], r14
    *(bytes<0>*)<sym> = v8227;

    // 0x1413534c0: cmp qword ptr [rbp - 0x80], r11
    *(bytes<0>*)<sym> = 0xffffffff0134593e;

    // 0x1413534cb: cmp rax, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413534d5: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413534de: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413534e8: cmp rdi, qword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413534f3: cmp rcx, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413534fc: cmp r15, r8
    *(bytes<0>*)<sym> = 0x1e5970804;

    // 0x141353502: cmp rdi, qword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141353509: cmp rcx, qword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141353510: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xf3efc42a;

    // 0x141353523: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0xd;
    *(uint8_t*)0x7fff001fed72 = 0x24;
    *(uint8_t*)0x7fff001fed71 = 0x62;
    *(uint64_t*)0x7fff001fed70 = v8904;

    // 0x141353599: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t486;
    *(uint8_t*)0x7fff001fed46 = t487;
    *(uint8_t*)0x7fff001fed45 = t488;
    *(uint8_t*)0x7fff001fed44 = t489;
    *(uint8_t*)0x7fff001fed43 = t490;
    *(uint8_t*)0x7fff001fed42 = t491;
    *(uint8_t*)0x7fff001fed41 = t492;
    *(uint64_t*)0x7fff001fed40 = v9021;

    // 0x1413535ae: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0xaf;
    *(uint8_t*)0x7fff001fedc6 = 0xd1;
    *(uint8_t*)0x7fff001fedc5 = 0x67;
    *(uint8_t*)0x7fff001fedc4 = 0xb7;
    *(uint8_t*)0x7fff001fedc3 = 0xff;
    *(uint8_t*)0x7fff001fedc2 = 0xaa;
    *(uint8_t*)0x7fff001fedc1 = 0x6e;
    *(uint64_t*)0x7fff001fedc0 = v9050;

    // 0x14135361f: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x54;
    *(uint8_t*)0x7fff001fed3e = 0x7e;
    *(uint8_t*)0x7fff001fed3d = 0xa0;
    *(uint8_t*)0x7fff001fed3c = 0xd5;
    *(uint8_t*)0x7fff001fed3b = 0x5e;
    *(uint8_t*)0x7fff001fed3a = 0x6e;
    *(uint8_t*)0x7fff001fed39 = 0xbf;
    *(uint64_t*)0x7fff001fed38 = v9167;

    // 0x141353637: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9193;

    // 0x1413536d9: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t493;
    *(uint8_t*)0x7fff001fed66 = t494;
    *(uint8_t*)0x7fff001fed65 = t495;
    *(uint8_t*)0x7fff001fed64 = t496;
    *(uint8_t*)0x7fff001fed63 = t497;
    *(uint8_t*)0x7fff001fed62 = t498;
    *(uint8_t*)0x7fff001fed61 = t499;
    *(uint64_t*)0x7fff001fed60 = v9365;

    // 0x1413536e4: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t500;
    *(uint8_t*)0x7fff001fed6e = t501;
    *(uint8_t*)0x7fff001fed6d = t502;
    *(uint8_t*)0x7fff001fed6c = t503;
    *(uint8_t*)0x7fff001fed6b = t504;
    *(uint8_t*)0x7fff001fed6a = t505;
    *(uint8_t*)0x7fff001fed69 = t506;
    *(uint64_t*)0x7fff001fed68 = v9384;

    // 0x1413536ee: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t507;
    *(uint8_t*)0x7fff001fed7e = t508;
    *(uint8_t*)0x7fff001fed7d = t509;
    *(uint8_t*)0x7fff001fed7c = t510;
    *(uint8_t*)0x7fff001fed7b = t511;
    *(uint8_t*)0x7fff001fed7a = t512;
    *(uint8_t*)0x7fff001fed79 = t513;
    *(uint64_t*)0x7fff001fed78 = v9399;

    // 0x1413536f8: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = t514;
    *(uint8_t*)0x7fff001fed5e = t515;
    *(uint8_t*)0x7fff001fed5d = t516;
    *(uint8_t*)0x7fff001fed5c = t517;
    *(uint8_t*)0x7fff001fed5b = t518;
    *(uint8_t*)0x7fff001fed5a = t519;
    *(uint8_t*)0x7fff001fed59 = t520;
    *(uint64_t*)0x7fff001fed58 = v9418;

    // 0x14135370e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9452;

    // 0x141353728: cmp rsi, rcx
    *(bytes<0>*)<sym> = t521;

    // 0x14135372f: mov dword ptr [rbp - 0x80], r8d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = t522;

    // 0x141353736: mov dword ptr [rbp - 0x110], eax
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint8_t*)0x7fff001fed20 = t523;
    *(uint32_t*)0x7fff001fed20 = t524;

    // 0x14135377a: cmp r9, rcx
    *(bytes<0>*)<sym> = t525;

    // 0x141353781: mov dword ptr [rbp - 0x38], r8d
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = t526;

    // 0x14135378c: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v9614;

    // 0x1413537bf: mov ecx, eax
    *(bytes<0>*)<sym> = t524;

    // 0x1413537dc: cmp r9, rcx
    *(bytes<0>*)<sym> = t527;

    // 0x1413537e3: mov dword ptr [rbp - 0x30], r8d
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = t528;

    // 0x1413537ea: mov r11d, eax
    *(bytes<0>*)<sym> = t529;

    // 0x1413537ed: mov dword ptr [rbp - 0x10c], eax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = t530;
    *(uint32_t*)0x7fff001fed24 = t529;

    // 0x141353822: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t531;
    *(uint8_t*)0x7fff001fed36 = t532;
    *(uint8_t*)0x7fff001fed35 = t533;
    *(uint8_t*)0x7fff001fed34 = t534;
    *(uint8_t*)0x7fff001fed33 = t535;
    *(uint8_t*)0x7fff001fed32 = t536;
    *(uint8_t*)0x7fff001fed31 = t537;
    *(uint64_t*)0x7fff001fed30 = v9802;

    // 0x141353832: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v9470;

    // 0x141353849: movzx eax, sil
    *(bytes<0>*)<sym> = t538;
    *(bytes<0>*)<sym> = t539;

    // 0x14135384d: and eax, r11d
    *(bytes<0>*)<sym> = t540;

    // 0x141353850: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t541;
    *(uint8_t*)0x7fff001fede6 = t542;
    *(uint8_t*)0x7fff001fede5 = t543;
    *(uint8_t*)0x7fff001fede4 = t544;
    *(uint8_t*)0x7fff001fede3 = t545;
    *(uint8_t*)0x7fff001fede2 = t546;
    *(uint8_t*)0x7fff001fede1 = t547;
    *(uint64_t*)0x7fff001fede0 = v9872;

    // 0x14135385c: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t548;
    *(uint8_t*)0x7fff001fece6 = t549;
    *(uint8_t*)0x7fff001fece5 = t550;
    *(uint8_t*)0x7fff001fece4 = t551;
    *(uint8_t*)0x7fff001fece3 = t552;
    *(uint8_t*)0x7fff001fece2 = t553;
    *(uint8_t*)0x7fff001fece1 = t554;
    *(uint64_t*)0x7fff001fece0 = v9894;

    // 0x141353930: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10125;

    // 0x14135397c: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001ff00f = t555;
    *(uint8_t*)0x7fff001ff00e = t556;
    *(uint8_t*)0x7fff001ff00d = t557;
    *(uint8_t*)0x7fff001ff00c = t558;
    *(uint8_t*)0x7fff001ff00b = t559;
    *(uint8_t*)0x7fff001ff00a = t560;
    *(uint8_t*)0x7fff001ff009 = t561;
    *(uint64_t*)0x7fff001ff008 = v10195;

    // 0x141353997: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb1ec63fae375d218;

    // 0x1413539da: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0xe6;
    *(uint8_t*)0x7fff001fed8e = 0xb1;
    *(uint8_t*)0x7fff001fed8d = 0xd5;
    *(uint8_t*)0x7fff001fed8c = 0xbc;
    *(uint8_t*)0x7fff001fed8b = 0xa8;
    *(uint8_t*)0x7fff001fed8a = 0x15;
    *(uint8_t*)0x7fff001fed89 = 0x5d;
    *(uint64_t*)0x7fff001fed88 = v10309;

    // 0x141353a2f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t562;
    *(uint8_t*)0x7fff001fed86 = t563;
    *(uint8_t*)0x7fff001fed85 = t564;
    *(uint8_t*)0x7fff001fed84 = t565;
    *(uint8_t*)0x7fff001fed83 = t566;
    *(uint8_t*)0x7fff001fed82 = t567;
    *(uint8_t*)0x7fff001fed81 = t568;
    *(uint64_t*)0x7fff001fed80 = v10425;

    // 0x141353af8: mov edx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t522;

    // 0x141353b02: mov ecx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t528;

    // 0x141353b05: or ecx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t569;

    // 0x141353b08: or ecx, edx
    *(bytes<0>*)<sym> = t570;

    // 0x141353b0e: mov dword ptr [rbp - 0x58], edx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0xf0;

    // 0x141353b14: and ecx, edx
    *(bytes<0>*)<sym> = t571;

    // 0x141353b2d: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10738;

    // 0x141353b3f: mov qword ptr [r13], rbx
    *(uint8_t*)0x7fff001fee47 = t572;
    *(uint8_t*)0x7fff001fee46 = t573;
    *(uint8_t*)0x7fff001fee45 = t574;
    *(uint8_t*)0x7fff001fee44 = t575;
    *(uint8_t*)0x7fff001fee43 = t576;
    *(uint8_t*)0x7fff001fee42 = t577;
    *(uint8_t*)0x7fff001fee41 = t578;
    *(uint64_t*)0x7fff001fee40 = v10433;

    // 0x141353b43: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t579;
    *(uint8_t*)0x7fff001fee4e = t580;
    *(uint8_t*)0x7fff001fee4d = t581;
    *(uint8_t*)0x7fff001fee4c = t582;
    *(uint8_t*)0x7fff001fee4b = t583;
    *(uint8_t*)0x7fff001fee4a = t584;
    *(uint8_t*)0x7fff001fee49 = t585;
    *(uint64_t*)0x7fff001fee48 = v10657;

    // 0x141353b50: mov dword ptr [rbp - 0x108], eax
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x1;

    // 0x141353b56: and ecx, eax
    *(bytes<0>*)<sym> = t586;

    // 0x141353b58: or ecx, edx
    *(bytes<0>*)<sym> = t587;

    // 0x141353bb4: mov qword ptr [r13 + 0x28], rdx
    *(uint64_t*)0x7fff001fee68 = v10889;

    // 0x141353bb8: mov qword ptr [r13 + 0x20], rax
    *(uint64_t*)0x7fff001fee60 = v10876;

    // 0x141353c21: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v11014;

    // 0x141353c61: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v10256;

    // 0x141353caa: mov qword ptr [r13 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t588;
    *(uint8_t*)0x7fff001fee76 = t589;
    *(uint8_t*)0x7fff001fee75 = t590;
    *(uint8_t*)0x7fff001fee74 = t591;
    *(uint8_t*)0x7fff001fee73 = t592;
    *(uint8_t*)0x7fff001fee72 = t593;
    *(uint8_t*)0x7fff001fee71 = t594;
    *(uint64_t*)0x7fff001fee70 = v11140;

    // 0x141353ccd: mov qword ptr [r13 + 0x40], rdx
    *(uint64_t*)0x7fff001fee80 = v11227;

    // 0x141353cd1: mov qword ptr [r13 + 0x38], rax
    *(uint64_t*)0x7fff001fee78 = v11214;

    // 0x141353d3e: mov qword ptr [r13 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t595;
    *(uint8_t*)0x7fff001feece = t596;
    *(uint8_t*)0x7fff001feecd = t597;
    *(uint8_t*)0x7fff001feecc = t598;
    *(uint8_t*)0x7fff001feecb = t599;
    *(uint8_t*)0x7fff001feeca = t600;
    *(uint8_t*)0x7fff001feec9 = t601;
    *(uint64_t*)0x7fff001feec8 = v11359;

    // 0x141353da5: mov qword ptr [r13 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v11450;

    // 0x141353dac: mov qword ptr [r13 + 0x98], rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint64_t*)0x7fff001feed8 = v11431;

    // 0x141353ded: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11546;

    // 0x141353df4: mov edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t526;

    // 0x141353e03: mov ecx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t522;

    // 0x141353e0d: movzx eax, cl
    *(bytes<0>*)<sym> = t602;
    *(bytes<0>*)<sym> = t603;

    // 0x141353e10: and eax, dword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = t604;

    // 0x141353e3c: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t605;
    *(uint8_t*)0x7fff001fef9e = t606;
    *(uint8_t*)0x7fff001fef9d = t607;
    *(uint8_t*)0x7fff001fef9c = t608;
    *(uint8_t*)0x7fff001fef9b = t609;
    *(uint8_t*)0x7fff001fef9a = t610;
    *(uint8_t*)0x7fff001fef99 = t611;
    *(uint64_t*)0x7fff001fef98 = v11645;

    // 0x141353e58: and eax, dword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = t612;

    // 0x141353e65: mov esi, dword ptr [rbp - 0x10c]
    *(bytes<0>*)<sym> = t529;

    // 0x141353e6b: and esi, edx
    *(bytes<0>*)<sym> = t613;

    // 0x141353e6d: and eax, esi
    *(bytes<0>*)<sym> = t614;

    // 0x141353efa: mov qword ptr [r13 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v11834;

    // 0x141353f01: mov qword ptr [r13 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v11821;

    // 0x141353fa7: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t615;
    *(uint8_t*)0x7fff001fefb6 = t616;
    *(uint8_t*)0x7fff001fefb5 = t617;
    *(uint8_t*)0x7fff001fefb4 = t618;
    *(uint8_t*)0x7fff001fefb3 = t619;
    *(uint8_t*)0x7fff001fefb2 = t620;
    *(uint8_t*)0x7fff001fefb1 = t621;
    *(uint64_t*)0x7fff001fefb0 = v12026;

    // 0x141354008: mov qword ptr [r13 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v12113;

    // 0x14135400f: mov qword ptr [r13 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v12100;

    // 0x1413540e8: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t622;
    *(uint8_t*)0x7fff001fefde = t623;
    *(uint8_t*)0x7fff001fefdd = t624;
    *(uint8_t*)0x7fff001fefdc = t625;
    *(uint8_t*)0x7fff001fefdb = t626;
    *(uint8_t*)0x7fff001fefda = t627;
    *(uint8_t*)0x7fff001fefd9 = t628;
    *(uint64_t*)0x7fff001fefd8 = v12359;

    // 0x140484256: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x42;
    *(uint64_t*)0x7fff001fee38 = 0x14048425b;

    // 0x140484263: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x42;
    *(uint64_t*)0x7fff001feff8 = 0x140484267;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t629;
    *(uint8_t*)0x7fff001feff6 = t630;
    *(uint8_t*)0x7fff001feff5 = t631;
    *(uint8_t*)0x7fff001feff4 = t632;
    *(uint8_t*)0x7fff001feff3 = t633;
    *(uint8_t*)0x7fff001feff2 = t634;
    *(uint8_t*)0x7fff001feff1 = t635;
    *(uint64_t*)0x7fff001feff0 = v12652;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t636;
    *(uint8_t*)0x7fff001fefee = t637;
    *(uint8_t*)0x7fff001fefed = t638;
    *(uint8_t*)0x7fff001fefec = t639;
    *(uint8_t*)0x7fff001fefeb = t640;
    *(uint8_t*)0x7fff001fefea = t641;
    *(uint8_t*)0x7fff001fefe9 = t642;
    *(uint64_t*)0x7fff001fefe8 = v12628;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t643;
    *(uint8_t*)0x7fff001fefe6 = t644;
    *(uint8_t*)0x7fff001fefe5 = t645;
    *(uint8_t*)0x7fff001fefe4 = t646;
    *(uint8_t*)0x7fff001fefe3 = t647;
    *(uint8_t*)0x7fff001fefe2 = t648;
    *(uint8_t*)0x7fff001fefe1 = t649;
    *(uint64_t*)0x7fff001fefe0 = v12650;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v12626;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t650;
    *(uint8_t*)0x7fff001fefd6 = t651;
    *(uint8_t*)0x7fff001fefd5 = t652;
    *(uint8_t*)0x7fff001fefd4 = t653;
    *(uint8_t*)0x7fff001fefd3 = t654;
    *(uint8_t*)0x7fff001fefd2 = t655;
    *(uint8_t*)0x7fff001fefd1 = t656;
    *(uint64_t*)0x7fff001fefd0 = v12636;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t657;
    *(uint8_t*)0x7fff001fefce = t658;
    *(uint8_t*)0x7fff001fefcd = t659;
    *(uint8_t*)0x7fff001fefcc = t660;
    *(uint8_t*)0x7fff001fefcb = t661;
    *(uint8_t*)0x7fff001fefca = t662;
    *(uint8_t*)0x7fff001fefc9 = t663;
    *(uint64_t*)0x7fff001fefc8 = v12668;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t664;
    *(uint8_t*)0x7fff001fefc6 = t665;
    *(uint8_t*)0x7fff001fefc5 = t666;
    *(uint8_t*)0x7fff001fefc4 = t667;
    *(uint8_t*)0x7fff001fefc3 = t668;
    *(uint8_t*)0x7fff001fefc2 = t669;
    *(uint8_t*)0x7fff001fefc1 = t670;
    *(uint64_t*)0x7fff001fefc0 = v12666;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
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

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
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

    // 0x14001ac8e: call 0x14027c200
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xac;
    *(uint64_t*)0x7fff001fee98 = 0x14001ac93;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t671;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t672;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = t673;
    *(uint8_t*)0x7fff001fee96 = t674;
    *(uint8_t*)0x7fff001fee95 = t675;
    *(uint8_t*)0x7fff001fee94 = t676;
    *(uint8_t*)0x7fff001fee93 = t677;
    *(uint8_t*)0x7fff001fee92 = t678;
    *(uint8_t*)0x7fff001fee91 = t679;
    *(uint64_t*)0x7fff001fee90 = v12885;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x27;
    *(uint8_t*)0x7fff001fee89 = 0xc3;
    *(uint64_t*)0x7fff001fee88 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee87 = 0x1;
    *(uint8_t*)0x7fff001fee86 = 0x1;
    *(uint8_t*)0x7fff001fee85 = 0x1;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0x1;
    *(uint8_t*)0x7fff001fee81 = 0x1;
    *(uint64_t*)0x7fff001fee80 = v12987;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = t680;
    *(uint8_t*)0x7fff001fee7e = t681;
    *(uint8_t*)0x7fff001fee7d = t682;
    *(uint8_t*)0x7fff001fee7c = t683;
    *(uint8_t*)0x7fff001fee7b = t684;
    *(uint8_t*)0x7fff001fee7a = t685;
    *(uint8_t*)0x7fff001fee79 = t686;
    *(uint64_t*)0x7fff001fee78 = v12946;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v12989;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v12962;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v12983;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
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

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee27 = t687;
    *(uint8_t*)0x7fff001fee26 = t688;
    *(uint8_t*)0x7fff001fee25 = t689;
    *(uint8_t*)0x7fff001fee24 = t690;
    *(uint8_t*)0x7fff001fee23 = t691;
    *(uint8_t*)0x7fff001fee22 = t692;
    *(uint8_t*)0x7fff001fee21 = t693;
    *(uint64_t*)0x7fff001fee20 = v12883;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint32_t*)0x7fff001fee10 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0x8;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint32_t*)0x7fff001fee18 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint32_t*)0x7fff001fee1c = 0xbfebfbff;
```
