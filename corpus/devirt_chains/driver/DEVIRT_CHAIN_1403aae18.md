# Devirtualized pseudocode — chain driver_1403aae18

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403aae18` |
| seed | `0xa4e6b4e98dc18414` |
| insns_emulated | `4000` |
| expected_insns | `2397` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf9cd9a34dcb2dd16` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2209 |
| raw mem_writes | 4908 |
| stmts after lifting | 4115 |
| constant-only writes before fold | 2862 |
| constant-only writes after fold  | 2862 |
| byte-stores coalesced | 193 |
| stmts killed by DCE | 2004 |
| CSE duplicate RHS avoided | 49 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.33 |

## Final register state (meta.final_regs)

```
   rax = 0xf9cd9a34dcb2d10c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xf9cd9a34dcb2dd18
```

## CSE common sub-expressions

```
    t1 = (v10876 ^ v10872)
    t2 = (v10878 * v10872)
    t3 = (v10889 >> 0x3c)
    t4 = (v10898 >> 0x20)
    t5 = (v10900 >> (zext<64>(extract<7:0>(v10891)) & 0x3f))
    t6 = (v10916 ^ v10914)
    t7 = (v10920 * v10914)
    t8 = (v10931 >> 0x3c)
    t9 = (v10940 >> 0x20)
   t10 = (v10942 >> (zext<64>(extract<7:0>(v10933)) & 0x3f))
   t11 = (v10907 ^ v10885)
   t12 = (v10956 * v10872)
   t13 = (v10949 ^ v10927)
   t14 = (v10967 * v10914)
   t15 = (v10963 ^ v10974)
   t16 = (v10985 ^ v10978)
   t17 = (v10996 ^ v10994)
   t18 = (v10998 * v10994)
   t19 = (v11009 >> 0x3c)
   t20 = (v11018 >> 0x20)
   t21 = (v11020 >> (zext<64>(extract<7:0>(v11011)) & 0x3f))
   t22 = (v11027 ^ v11005)
   t23 = (v11034 * v10994)
   t24 = (v11041 ^ v10974)
   t25 = (v11052 ^ v11045)
   t26 = (v11063 ^ v11061)
   t27 = (v11067 * v11061)
   t28 = (v11078 >> 0x3c)
   t29 = (v11087 >> 0x20)
   t30 = (v11089 >> (zext<64>(extract<7:0>(v11080)) & 0x3f))
   t31 = (v11054 | v10987)
   t32 = (v11096 ^ v11074)
   t33 = (v11110 * v11061)
   t34 = (v11117 ^ v10974)
   t35 = (v11128 ^ v11121)
   t36 = (v11130 | v11103)
   t37 = concat(0x0, ((v11175 == 1) ? 0x1 : 0x0))
   t38 = (v11183 ^ v11181)
   t39 = (v11185 * v11181)
   t40 = (v11196 >> 0x3c)
   t41 = (v11205 >> 0x20)
   t42 = (v11207 >> (zext<64>(extract<7:0>(v11198)) & 0x3f))
   t43 = zext<?>(v11238)
   t44 = (v11214 ^ v11192)
   t45 = (v11246 * v11181)
   t46 = (v11253 ^ v10974)
   t47 = (v11275 - v10327)
   t48 = (v11301 - v10842)
   t49 = (v11309 - v11159)
   t50 = (v11325 + v11317)
   t51 = (v11327 * v11239)
   t52 = (v11381 + v11400)
   t53 = (v11423 - v11425)
   t54 = (v11441 * v11425)
   t55 = (v11425 + v11437)
   t56 = (v11443 - v11437)
   t57 = (v11455 * v11239)
   t58 = (v11463 + v11447)
   t59 = (v11486 * v11488)
   t60 = (v11490 * v11239)
   t61 = (v11494 + v11488)
   t62 = (v11796 * v11856)
   t63 = (v11890 * v11856)
   t64 = (v11926 * v11856)
   t65 = (v11988 * v11856)
   t66 = (v12052 - v12070)
   t67 = (v12060 - v12070)
   t68 = (v12074 + v12098)
   t69 = (v12090 - v12098)
   t70 = (v12110 * v12118)
   t71 = (v12120 + v12102)
   t72 = (v12297 * v12299)
   t73 = (v12299 - v12273)
   t74 = (v12305 - v12293)
   t75 = (v12301 - v12273)
   t76 = (v12321 - v12293)
   t77 = (v12329 - v12345)
   t78 = (v12349 * v12118)
   t79 = (v12357 + v12365)
   t80 = (v12615 + v12613)
   t81 = (v12617 + v12609)
   t82 = (v12609 - v12627)
   t83 = (v12633 + v12637)
   t84 = (v12619 - v12627)
   t85 = (v12793 + v12637)
   t86 = (v12827 + v12819)
   t87 = (v12837 * v3020)
   t88 = (v12839 + v12637)
   t89 = (v12857 - v12853)
   t90 = (v12887 - v12853)
   t91 = (v12895 - v12875)
   t92 = (v12903 + v12911)
   t93 = (v12627 + v12780)
   t94 = (v12937 + v12853)
   t95 = (v12945 + v12875)
   t96 = (v12961 + v12953)
   t97 = (v12913 * v12971)
   t98 = (v12963 + v12973)
   t99 = (v13016 * v13005)
  t100 = (v13024 + v13014)
  t101 = (v13038 * v13040)
  t102 = (v13042 * v12971)
  t103 = (v13046 + v13040)
  t104 = (v13411 * v13471)
  t105 = (v13473 + v13449)
  t106 = (v13477 - v13459)
  t107 = (v13507 * v13471)
  t108 = (v13509 + v13449)
  t109 = (v13513 - v13459)
  t110 = (v13543 * v13471)
  t111 = (v13545 + v13449)
  t112 = (v13549 - v13459)
  t113 = (v13605 * v13471)
  t114 = (v13471 + v13449)
  t115 = (v13607 + v13449)
  t116 = (v13611 - v13459)
  t117 = (v13619 - v13459)
  t118 = (v13589 + v13691)
  t119 = (v13675 - v13691)
  t120 = (v13683 - v13691)
  t121 = (v13695 + v13719)
  t122 = (v13711 - v13719)
  t123 = (v13731 * v11239)
  t124 = (v13739 + v13723)
  t125 = (v14264 * v14266)
  t126 = (v14266 - v14217)
  t127 = (v14268 + v14870)
  t128 = (v14272 + v14870)
  t129 = (v14908 - v14213)
  t130 = (v14954 - v14962)
  t131 = (v14964 + v14972)
  t132 = (v14994 - v14962)
  t133 = (v15002 - v14982)
  t134 = (v15010 + v14972)
  t135 = (v15064 + v14982)
  t136 = (v15080 + v15072)
  t137 = (v15018 * v15090)
  t138 = (v15082 + v15092)
  t139 = (v11257 - v14461)
  t140 = (v15137 - v14727)
  t141 = (v15155 + v15153)
  t142 = (v15157 * v15090)
  t143 = (v15207 + v15215)
  t144 = (v15280 * v15090)
  t145 = (v15332 + v15288)
  t146 = (v15348 + v15340)
  t147 = (v15350 + v11404)
  t148 = extract<63:56>(v2048)
  t149 = extract<55:48>(v2048)
  t150 = extract<47:40>(v2048)
  t151 = extract<39:32>(v2048)
  t152 = extract<31:24>(v2048)
  t153 = extract<23:16>(v2048)
  t154 = extract<15:8>(v2048)
  t155 = extract<63:56>(v2050)
  t156 = extract<55:48>(v2050)
  t157 = extract<47:40>(v2050)
  t158 = extract<39:32>(v2050)
  t159 = extract<31:24>(v2050)
  t160 = extract<23:16>(v2050)
  t161 = extract<15:8>(v2050)
  t162 = extract<63:56>(v2054)
  t163 = extract<55:48>(v2054)
  t164 = extract<47:40>(v2054)
  t165 = extract<39:32>(v2054)
  t166 = extract<31:24>(v2054)
  t167 = extract<23:16>(v2054)
  t168 = extract<15:8>(v2054)
  t169 = extract<63:56>(v2058)
  t170 = extract<55:48>(v2058)
  t171 = extract<47:40>(v2058)
  t172 = extract<39:32>(v2058)
  t173 = extract<31:24>(v2058)
  t174 = extract<23:16>(v2058)
  t175 = extract<15:8>(v2058)
  t176 = extract<63:56>(v2056)
  t177 = extract<55:48>(v2056)
  t178 = extract<47:40>(v2056)
  t179 = extract<39:32>(v2056)
  t180 = extract<31:24>(v2056)
  t181 = extract<23:16>(v2056)
  t182 = extract<15:8>(v2056)
  t183 = extract<63:56>(v2051)
  t184 = extract<55:48>(v2051)
  t185 = extract<47:40>(v2051)
  t186 = extract<39:32>(v2051)
  t187 = extract<31:24>(v2051)
  t188 = extract<23:16>(v2051)
  t189 = extract<15:8>(v2051)
  t190 = extract<63:56>(v2053)
  t191 = extract<55:48>(v2053)
  t192 = extract<47:40>(v2053)
  t193 = extract<39:32>(v2053)
  t194 = extract<31:24>(v2053)
  t195 = extract<23:16>(v2053)
  t196 = extract<15:8>(v2053)
  t197 = extract<63:56>(v2055)
  t198 = extract<55:48>(v2055)
  t199 = extract<47:40>(v2055)
  t200 = extract<39:32>(v2055)
  t201 = extract<31:24>(v2055)
  t202 = extract<23:16>(v2055)
  t203 = extract<15:8>(v2055)
  t204 = extract<63:56>(v2057)
  t205 = extract<55:48>(v2057)
  t206 = extract<47:40>(v2057)
  t207 = extract<39:32>(v2057)
  t208 = extract<31:24>(v2057)
  t209 = extract<23:16>(v2057)
  t210 = extract<15:8>(v2057)
  t211 = extract<63:56>(v2403)
  t212 = extract<55:48>(v2403)
  t213 = extract<47:40>(v2403)
  t214 = extract<39:32>(v2403)
  t215 = extract<31:24>(v2403)
  t216 = extract<23:16>(v2403)
  t217 = extract<15:8>(v2403)
  t218 = extract<63:56>(v2059)
  t219 = extract<55:48>(v2059)
  t220 = extract<47:40>(v2059)
  t221 = extract<39:32>(v2059)
  t222 = extract<31:24>(v2059)
  t223 = extract<23:16>(v2059)
  t224 = extract<15:8>(v2059)
  t225 = extract<63:56>(v2049)
  t226 = extract<55:48>(v2049)
  t227 = extract<47:40>(v2049)
  t228 = extract<39:32>(v2049)
  t229 = extract<31:24>(v2049)
  t230 = extract<23:16>(v2049)
  t231 = extract<15:8>(v2049)
  t232 = extract<63:56>(v2955)
  t233 = extract<55:48>(v2955)
  t234 = extract<47:40>(v2955)
  t235 = extract<39:32>(v2955)
  t236 = extract<31:24>(v2955)
  t237 = extract<23:16>(v2955)
  t238 = extract<15:8>(v2955)
  t239 = extract<63:56>(v2968)
  t240 = extract<55:48>(v2968)
  t241 = extract<47:40>(v2968)
  t242 = extract<39:32>(v2968)
  t243 = extract<31:24>(v2968)
  t244 = extract<23:16>(v2968)
  t245 = extract<15:8>(v2968)
  t246 = extract<63:56>(v2981)
  t247 = extract<55:48>(v2981)
  t248 = extract<47:40>(v2981)
  t249 = extract<39:32>(v2981)
  t250 = extract<31:24>(v2981)
  t251 = extract<23:16>(v2981)
  t252 = extract<15:8>(v2981)
  t253 = extract<63:56>(v2994)
  t254 = extract<55:48>(v2994)
  t255 = extract<47:40>(v2994)
  t256 = extract<39:32>(v2994)
  t257 = extract<31:24>(v2994)
  t258 = extract<23:16>(v2994)
  t259 = extract<15:8>(v2994)
  t260 = extract<63:56>(v3020)
  t261 = extract<55:48>(v3020)
  t262 = extract<47:40>(v3020)
  t263 = extract<39:32>(v3020)
  t264 = extract<31:24>(v3020)
  t265 = extract<23:16>(v3020)
  t266 = extract<15:8>(v3020)
  t267 = extract<63:56>(v3046)
  t268 = extract<55:48>(v3046)
  t269 = extract<47:40>(v3046)
  t270 = extract<39:32>(v3046)
  t271 = extract<31:24>(v3046)
  t272 = extract<23:16>(v3046)
  t273 = extract<15:8>(v3046)
  t274 = extract<63:56>(v3072)
  t275 = extract<55:48>(v3072)
  t276 = extract<47:40>(v3072)
  t277 = extract<39:32>(v3072)
  t278 = extract<31:24>(v3072)
  t279 = extract<23:16>(v3072)
  t280 = extract<15:8>(v3072)
  t281 = extract<63:56>(v3098)
  t282 = extract<55:48>(v3098)
  t283 = extract<47:40>(v3098)
  t284 = extract<39:32>(v3098)
  t285 = extract<31:24>(v3098)
  t286 = extract<23:16>(v3098)
  t287 = extract<15:8>(v3098)
  t288 = (extract<31:0>(v11179) & 0x1)
  t289 = extract<63:56>(v11257)
  t290 = extract<55:48>(v11257)
  t291 = extract<47:40>(v11257)
  t292 = extract<39:32>(v11257)
  t293 = extract<31:24>(v11257)
  t294 = extract<23:16>(v11257)
  t295 = extract<15:8>(v11257)
  t296 = extract<63:56>(v11239)
  t297 = extract<55:48>(v11239)
  t298 = extract<47:40>(v11239)
  t299 = extract<39:32>(v11239)
  t300 = extract<31:24>(v11238)
  t301 = extract<23:16>(v11238)
  t302 = extract<15:8>(v11238)
  t303 = extract<63:56>(v11404)
  t304 = extract<55:48>(v11404)
  t305 = extract<47:40>(v11404)
  t306 = extract<39:32>(v11404)
  t307 = extract<31:24>(v11404)
  t308 = extract<23:16>(v11404)
  t309 = extract<15:8>(v11404)
  t310 = extract<63:56>(v11467)
  t311 = extract<55:48>(v11467)
  t312 = extract<47:40>(v11467)
  t313 = extract<39:32>(v11467)
  t314 = extract<31:24>(v11467)
  t315 = extract<23:16>(v11467)
  t316 = extract<15:8>(v11467)
  t317 = extract<63:56>(v11498)
  t318 = extract<55:48>(v11498)
  t319 = extract<47:40>(v11498)
  t320 = extract<39:32>(v11498)
  t321 = extract<31:24>(v11498)
  t322 = extract<23:16>(v11498)
  t323 = extract<15:8>(v11498)
  t324 = extract<63:56>(v13083)
  t325 = extract<55:48>(v13083)
  t326 = extract<47:40>(v13083)
  t327 = extract<39:32>(v13083)
  t328 = extract<31:24>(v13083)
  t329 = extract<23:16>(v13083)
  t330 = extract<15:8>(v13083)
  t331 = extract<63:56>(v13096)
  t332 = extract<55:48>(v13096)
  t333 = extract<47:40>(v13096)
  t334 = extract<39:32>(v13096)
  t335 = extract<31:24>(v13096)
  t336 = extract<23:16>(v13096)
  t337 = extract<15:8>(v13096)
  t338 = extract<63:56>(v13109)
  t339 = extract<55:48>(v13109)
  t340 = extract<47:40>(v13109)
  t341 = extract<39:32>(v13109)
  t342 = extract<31:24>(v13109)
  t343 = extract<23:16>(v13109)
  t344 = extract<15:8>(v13109)
  t345 = extract<63:56>(v12124)
  t346 = extract<55:48>(v12124)
  t347 = extract<47:40>(v12124)
  t348 = extract<39:32>(v12124)
  t349 = extract<31:24>(v12124)
  t350 = extract<23:16>(v12124)
  t351 = extract<15:8>(v12124)
  t352 = extract<63:56>(v12369)
  t353 = extract<55:48>(v12369)
  t354 = extract<47:40>(v12369)
  t355 = extract<39:32>(v12369)
  t356 = extract<31:24>(v12369)
  t357 = extract<23:16>(v12369)
  t358 = extract<15:8>(v12369)
  t359 = extract<63:56>(v12977)
  t360 = extract<55:48>(v12977)
  t361 = extract<47:40>(v12977)
  t362 = extract<39:32>(v12977)
  t363 = extract<31:24>(v12977)
  t364 = extract<23:16>(v12977)
  t365 = extract<15:8>(v12977)
  t366 = extract<63:56>(v13036)
  t367 = extract<55:48>(v13036)
  t368 = extract<47:40>(v13036)
  t369 = extract<39:32>(v13036)
  t370 = extract<31:24>(v13036)
  t371 = extract<23:16>(v13036)
  t372 = extract<15:8>(v13036)
  t373 = extract<63:56>(v13050)
  t374 = extract<55:48>(v13050)
  t375 = extract<47:40>(v13050)
  t376 = extract<39:32>(v13050)
  t377 = extract<31:24>(v13050)
  t378 = extract<23:16>(v13050)
  t379 = extract<15:8>(v13050)
  t380 = extract<63:56>(v13743)
  t381 = extract<55:48>(v13743)
  t382 = extract<47:40>(v13743)
  t383 = extract<39:32>(v13743)
  t384 = extract<31:24>(v13743)
  t385 = extract<23:16>(v13743)
  t386 = extract<15:8>(v13743)
  t387 = extract<63:56>((v11257 - v14461))
  t388 = extract<55:48>((v11257 - v14461))
  t389 = extract<47:40>((v11257 - v14461))
  t390 = extract<39:32>((v11257 - v14461))
  t391 = extract<31:24>((v11257 - v14461))
  t392 = extract<23:16>((v11257 - v14461))
  t393 = extract<15:8>((v11257 - v14461))
  t394 = extract<63:56>(v15096)
  t395 = extract<55:48>(v15096)
  t396 = extract<47:40>(v15096)
  t397 = extract<39:32>(v15096)
  t398 = extract<31:24>(v15096)
  t399 = extract<23:16>(v15096)
  t400 = extract<15:8>(v15096)
  t401 = extract<63:56>(v15219)
  t402 = extract<55:48>(v15219)
  t403 = extract<47:40>(v15219)
  t404 = extract<39:32>(v15219)
  t405 = extract<31:24>(v15219)
  t406 = extract<23:16>(v15219)
  t407 = extract<15:8>(v15219)
  t408 = extract<7:0>(v15426)
  t409 = (0x2 * extract<7:0>(v15426))
  t410 = (0x3 * extract<7:0>(v15426))
  t411 = (0x4 * extract<7:0>(v15426))
  t412 = (0x5 * extract<7:0>(v15426))
  t413 = (0x6 * extract<7:0>(v15426))
  t414 = (0x7 * extract<7:0>(v15426))
  t415 = (0x8 * extract<7:0>(v15426))
  t416 = (0x9 * extract<7:0>(v15426))
  t417 = (0xa * extract<7:0>(v15426))
  t418 = (0xb * extract<7:0>(v15426))
  t419 = (0xc * extract<7:0>(v15426))
  t420 = (0xd * extract<7:0>(v15426))
  t421 = (0xe * extract<7:0>(v15426))
  t422 = (0xf * extract<7:0>(v15426))
  t423 = (0x10 * extract<7:0>(v15426))
  t424 = (0x11 * extract<7:0>(v15426))
  t425 = (0x12 * extract<7:0>(v15426))
  t426 = (0x13 * extract<7:0>(v15426))
  t427 = (0x14 * extract<7:0>(v15426))
  t428 = (0x15 * extract<7:0>(v15426))
  t429 = (0x16 * extract<7:0>(v15426))
  t430 = (0x17 * extract<7:0>(v15426))
  t431 = (0x18 * extract<7:0>(v15426))
  t432 = (0x19 * extract<7:0>(v15426))
  t433 = (0x1a * extract<7:0>(v15426))
  t434 = (0x1b * extract<7:0>(v15426))
  t435 = (0x1c * extract<7:0>(v15426))
  t436 = (0x1d * extract<7:0>(v15426))
  t437 = (0x1e * extract<7:0>(v15426))
  t438 = (0x1f * extract<7:0>(v15426))
  t439 = (0x20 * extract<7:0>(v15426))
  t440 = (0x21 * extract<7:0>(v15426))
  t441 = (0x22 * extract<7:0>(v15426))
  t442 = (0x23 * extract<7:0>(v15426))
  t443 = (0x24 * extract<7:0>(v15426))
  t444 = (0x25 * extract<7:0>(v15426))
  t445 = (0x26 * extract<7:0>(v15426))
  t446 = (0x27 * extract<7:0>(v15426))
  t447 = (0x28 * extract<7:0>(v15426))
  t448 = (0x29 * extract<7:0>(v15426))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14023756f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14160349c: mov rbp, rsp
    rbp = v2770;

    // 0x1416034a6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1416034b1: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x1416034b9: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1416034ce: mov r8, rax
    r8 = v2811;

    // 0x141603505: mov rcx, r13
    rcx = v2866;

    // 0x14160351f: mov rax, rcx
    rax = v2886;

    // 0x141603522: imul rax, rdx
    rax = v2905;

    // 0x141603526: mov rsi, rdx
    rsi = v2862;

    // 0x14160353d: mov rdx, rcx
    rdx = v2934;

    // 0x141603547: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141603553: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14160355f: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14160356b: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14160357a: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141603589: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141603598: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1416035a7: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1416035c5: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1416035e3: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141603600: mov rdi, rax
    rdi = v3111;

    // 0x141603603: mov r11, rax
    r11 = v3111;

    // 0x141603606: xor rdi, rdx
    rdi = v3113;

    // 0x14160360d: mov rcx, rdi
    rcx = v3126;

    // 0x141603614: mov rax, rdi
    rax = v3126;

    // 0x141603628: mov r9, r11
    r9 = v3117;

    // 0x14160362b: mov r14, r11
    r14 = v3117;

    // 0x14160362e: xor r9, r8
    r9 = v3155;

    // 0x141603635: mov rcx, r9
    rcx = v3168;

    // 0x14160363c: mov r11, r9
    r11 = v3168;

    // 0x14160366e: mov r9, r14
    r9 = v3159;

    // 0x141603678: mov rdx, r14
    rdx = v3159;

    // 0x14160367b: xor rdx, rax
    rdx = v3235;

    // 0x141603682: mov rcx, rdx
    rcx = v3259;

    // 0x141603689: mov r8, rdx
    r8 = v3259;

    // 0x1416036c6: mov r14, rbx
    r14 = v2805;

    // 0x1416036ed: or rcx, rdi
    rcx = v3228;

    // 0x1416036fd: mov r8, r9
    r8 = v3237;

    // 0x141603700: xor r8, rdi
    r8 = v3425;

    // 0x141603707: mov rcx, r8
    rcx = v3436;

    // 0x14160370e: mov r9, r8
    r9 = v3436;

    // 0x141603739: mov rdi, r13
    rdi = v2866;

    // 0x141603742: mov r8, rdi
    r8 = v3514;

    // 0x141603763: mov rax, rcx
    rax = v3497;

    // 0x141603766: mov r15, rcx
    r15 = v3497;

    // 0x141603770: imul rax, rdx
    rax = v3390;

    // 0x141603774: mov rcx, r8
    rcx = v3522;

    // 0x14160377a: imul rcx, rsi
    rcx = v3585;

    // 0x1416037be: mov r11, rdx
    r11 = v3605;

    // 0x1416037df: mov r10, r11
    r10 = v3672;

    // 0x1416037e2: xor r10, r9
    r10 = v3711;

    // 0x1416037e9: mov rcx, r10
    rcx = v3722;

    // 0x1416037f0: mov rdi, r10
    rdi = v3722;

    // 0x14160380b: mov r10, r11
    r10 = v3672;

    // 0x14160380e: mov r14, r11
    r14 = v3672;

    // 0x141603811: xor r10, r9
    r10 = v3762;

    // 0x141603818: mov rcx, r10
    rcx = v3775;

    // 0x14160381f: mov r11, r10
    r11 = v3775;

    // 0x14160384a: mov rbx, r14
    rbx = v3766;

    // 0x141603854: xor rbx, r11
    rbx = v3831;

    // 0x14160385b: mov rcx, rbx
    rcx = v3853;

    // 0x141603862: mov r10, rbx
    r10 = v3853;

    // 0x141603880: mov rbx, r14
    rbx = v3766;

    // 0x141603883: xor rbx, r11
    rbx = v3900;

    // 0x14160388a: mov rcx, rbx
    rcx = v3911;

    // 0x141603891: mov r14, rbx
    r14 = v3911;

    // 0x1416038ab: mov r9, rcx
    r9 = v3949;

    // 0x1416038f5: mov rax, qword ptr [rbp - 0x20]
    rax = v3361;

    // 0x141603906: or rcx, r15
    rcx = v3566;

    // 0x14160390d: imul rax, rcx
    rax = v4068;

    // 0x14160391b: imul r8, qword ptr [rbp - 0x28]
    r8 = v4119;

    // 0x141603957: mov r9, rdx
    r9 = v4168;

    // 0x141603964: mov r8, rcx
    r8 = v4244;

    // 0x141603986: mov rax, rsi
    rax = v4235;

    // 0x141603acd: mov rax, qword ptr [rbp - 0xc8]
    rax = v4168;

    // 0x141603adb: mov rax, qword ptr [rbp - 0xd8]
    rax = v4235;

    // 0x141603ae7: mov rax, qword ptr [rbp - 0xd0]
    rax = v4244;

    // 0x141603b90: mov rax, qword ptr [rbp - 8]
    rax = v4775;

    // 0x141603c24: mov rbx, qword ptr [rbp - 8]
    rbx = v4775;

    // 0x141603cb2: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5131;

    // 0x141603cbf: mov rdx, rcx
    rdx = v5590;

    // 0x141603d4b: mov r11, qword ptr [rbp - 0x10]
    r11 = v5400;

    // 0x141603def: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5400;

    // 0x141603e14: mov r12, qword ptr [rbp - 8]
    r12 = v5590;

    // 0x141603e35: mov rdi, r12
    rdi = v6164;

    // 0x141603f40: mov r14, qword ptr [rbp - 8]
    r14 = v6210;

    // 0x141603f6b: mov r11, qword ptr [rbp - 0x68]
    r11 = v6030;

    // 0x141603fe7: mov r15, rdi
    r15 = v6916;

    // 0x141604054: mov rax, qword ptr [rbp - 0xa0]
    rax = v3159;

    // 0x14160405b: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3766;

    // 0x14160406e: mov rcx, rax
    rcx = v7142;

    // 0x141604071: mov rdi, rax
    rdi = v7142;

    // 0x141604086: mov r8, qword ptr [rbp - 0x130]
    r8 = v3674;

    // 0x141604097: or r11, rdx
    r11 = v7199;

    // 0x14160409c: mov rdx, rdi
    rdx = v7159;

    // 0x1416040cf: or r11, rsi
    r11 = v7284;

    // 0x1416040dc: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3059;

    // 0x1416040e7: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3033;

    // 0x1416040ee: mov r9, rdx
    r9 = v7315;

    // 0x1416040f5: mov rcx, r13
    rcx = v7311;

    // 0x14160410f: add rsi, rdx
    rsi = v7315;

    // 0x141604112: mov rdx, rsi
    rdx = v7350;

    // 0x14160412a: mov r10, rsi
    r10 = v7350;

    // 0x14160412d: xor r10, r8
    r10 = v7383;

    // 0x141604134: mov rcx, r10
    rcx = v7394;

    // 0x14160413b: mov rdi, r10
    rdi = v7394;

    // 0x141604158: mov r8, rsi
    r8 = v7350;

    // 0x14160415b: xor r8, rdx
    r8 = v7441;

    // 0x141604162: mov rcx, r8
    rcx = v7452;

    // 0x141604169: mov r10, r8
    r10 = v7452;

    // 0x141604194: mov r10, rsi
    r10 = v7350;

    // 0x141604197: xor r10, rdx
    r10 = v7508;

    // 0x14160419e: mov rcx, r10
    rcx = v7519;

    // 0x1416041a5: mov r14, r10
    r14 = v7519;

    // 0x1416041d0: xor rsi, rdx
    rsi = v7575;

    // 0x1416041d7: mov rcx, rsi
    rcx = v7584;

    // 0x1416041de: mov r14, rsi
    r14 = v7584;

    // 0x1416041e8: or r10, r8
    r10 = v7501;

    // 0x141604209: sub rdx, r11
    rdx = v7647;

    // 0x14160420c: imul rdx, qword ptr [rbp - 0x50]
    rdx = v7649;

    // 0x14160421c: sub r14, r11
    r14 = v7672;

    // 0x141604222: imul r14, qword ptr [rbp - 0x28]
    r14 = v7682;

    // 0x141604227: or rcx, r10
    rcx = v7613;

    // 0x141604243: mov rsi, r12
    rsi = v7144;

    // 0x141604282: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4147;

    // 0x141604336: mov r13, qword ptr [rbp - 0x90]
    r13 = v7854;

    // 0x14160436e: mov r10, qword ptr [rbp - 8]
    r10 = v7657;

    // 0x141604372: lea r10, [r10 + r11]
    r10 = v8269;

    // 0x1416043b2: mov r13, qword ptr [rbp - 0x10]
    r13 = v7311;

    // 0x1416043ca: mov r9, rax
    r9 = v8379;

    // 0x1416043de: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4147;

    // 0x141604421: mov r12, r13
    r12 = v8381;

    // 0x141604463: mov rsi, r12
    rsi = v8512;

    // 0x14160446b: mov r12, r9
    r12 = v8395;

    // 0x1416044f3: mov rax, qword ptr [rbp - 0x38]
    rax = v4147;

    // 0x141604504: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3390;

    // 0x14160450b: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4097;

    // 0x14160450f: imul rdi, rbx
    rdi = v8876;

    // 0x141604513: mov r9, qword ptr [rbp - 0x120]
    r9 = v3514;

    // 0x141604524: mov r8, qword ptr [rbp - 0x28]
    r8 = v2862;

    // 0x141604528: imul r9, r8
    r9 = v8886;

    // 0x14160457a: mov r10, qword ptr [rbp - 0x20]
    r10 = v3361;

    // 0x14160458f: imul r10, rbx
    r10 = v9059;

    // 0x141604593: mov r9, qword ptr [rbp - 0x88]
    r9 = v2886;

    // 0x1416045b2: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2805;

    // 0x1416045d0: mov rbx, rax
    rbx = v9120;

    // 0x1416045d3: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3033;

    // 0x1416045da: mov rcx, r11
    rcx = v9130;

    // 0x1416045eb: mov rax, rcx
    rax = v9134;

    // 0x1416045f1: mov rdi, rax
    rdi = v9145;

    // 0x1416045fc: imul r9, r8
    r9 = v9073;

    // 0x14160460a: mov rax, r11
    rax = v9130;

    // 0x14160461d: imul rbx, r8
    rbx = v9128;

    // 0x141604628: add rax, rdi
    rax = v9150;

    // 0x141604637: lea rcx, [rax + rdi]
    rcx = v9217;

    // 0x14160463e: add rdi, rdi
    rdi = v9221;

    // 0x141604641: mov r8, rcx
    r8 = v9219;

    // 0x141604644: sub rcx, rdi
    rcx = v9219;

    // 0x141604647: mov rdi, rax
    rdi = v9201;

    // 0x141604653: mov rdi, rax
    rdi = v9201;

    // 0x14160469a: mov rsi, r10
    rsi = v9338;

    // 0x1416046a4: mov rcx, rsi
    rcx = v9400;

    // 0x1416046ab: mov rax, rsi
    rax = v9400;

    // 0x1416046c2: mov rdi, r10
    rdi = v9338;

    // 0x1416046cc: mov rcx, rdi
    rcx = v9447;

    // 0x1416046d3: mov r8, rdi
    r8 = v9447;

    // 0x1416046e8: mov r9, r8
    r9 = v9487;

    // 0x1416046f5: mov rsi, r10
    rsi = v9338;

    // 0x1416046ff: mov rcx, rsi
    rcx = v9504;

    // 0x141604706: mov rdi, rsi
    rdi = v9504;

    // 0x141604731: mov rdi, r10
    rdi = v9338;

    // 0x141604742: mov rcx, rdi
    rcx = v9582;

    // 0x141604749: mov r8, rdi
    r8 = v9582;

    // 0x141604781: mov r11, rdx
    r11 = v9658;

    // 0x14160479a: mov rdi, r10
    rdi = v9338;

    // 0x1416047a4: mov rcx, rdi
    rcx = v9706;

    // 0x1416047ab: mov r9, rdi
    r9 = v9706;

    // 0x1416047dd: mov r8, rax
    r8 = v9777;

    // 0x1416047ee: mov r13, qword ptr [rbp - 0x10]
    r13 = v7311;

    // 0x1416047f2: mov rax, r13
    rax = v9799;

    // 0x1416047f5: xor rax, rsi
    rax = v9797;

    // 0x1416047fc: mov rcx, rax
    rcx = v9810;

    // 0x141604803: mov rdx, rax
    rdx = v9810;

    // 0x14160481a: mov r9, r13
    r9 = v9799;

    // 0x14160481d: xor r9, rdi
    r9 = v9846;

    // 0x141604824: mov rcx, r9
    rcx = v9857;

    // 0x14160482b: mov rax, r9
    rax = v9857;

    // 0x14160484d: mov rdi, r13
    rdi = v9799;

    // 0x141604850: xor rdi, rsi
    rdi = v9908;

    // 0x141604857: mov rcx, rdi
    rcx = v9919;

    // 0x14160485e: mov r9, rdi
    r9 = v9919;

    // 0x141604865: shr r9, cl
    r9 = v9934;

    // 0x141604875: mov r10, rcx
    r10 = v9950;

    // 0x1416048a3: or rcx, r10
    rcx = v9957;

    // 0x1416048b3: mov rdi, r13
    rdi = v9799;

    // 0x1416048b6: xor rdi, rsi
    rdi = v10028;

    // 0x1416048bd: mov rcx, rdi
    rcx = v10039;

    // 0x1416048c4: mov r9, rdi
    r9 = v10039;

    // 0x1416048f1: mov r8, rcx
    r8 = v10113;

    // 0x1416048fe: mov rdi, r13
    rdi = v9799;

    // 0x141604901: xor rdi, rsi
    rdi = v10117;

    // 0x141604908: mov rcx, rdi
    rcx = v10128;

    // 0x14160490f: mov r9, rdi
    r9 = v10128;

    // 0x141604931: mov rax, r9
    rax = v10186;

    // 0x141604934: mov r9, r11
    r9 = v10008;

    // 0x14160493e: sub rax, r11
    rax = v10204;

    // 0x14160494b: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3159;

    // 0x141604952: mov rsi, r11
    rsi = v10229;

    // 0x141604955: xor rsi, rdx
    rsi = v10227;

    // 0x14160495c: mov rcx, rsi
    rcx = v10240;

    // 0x141604963: mov rdi, rsi
    rdi = v10240;

    // 0x141604985: mov rax, rdi
    rax = v10290;

    // 0x14160498f: mov rcx, r10
    rcx = v10271;

    // 0x141604992: imul rcx, r8
    rcx = v10310;

    // 0x14160499a: lea rdx, [r9 + rcx]
    rdx = v10312;

    // 0x1416049a5: mov r14, rdx
    r14 = v10327;

    // 0x1416049ab: mov r13, r14
    r13 = v10342;

    // 0x1416049ae: mov r8, qword ptr [rbp - 0x78]
    r8 = v4084;

    // 0x1416049b9: sub rax, r13
    rax = v10358;

    // 0x1416049d3: mov rdi, r11
    rdi = v10229;

    // 0x1416049d6: xor r11, r9
    r11 = v10384;

    // 0x1416049dd: mov rcx, r11
    rcx = v10395;

    // 0x1416049e4: mov rdx, r11
    rdx = v10395;

    // 0x1416049f8: mov r12, rdi
    r12 = v10386;

    // 0x1416049fb: xor r12, rsi
    r12 = v10424;

    // 0x141604a02: mov rcx, r12
    rcx = v10435;

    // 0x141604a09: mov rax, r12
    rax = v10435;

    // 0x141604a31: mov r12, rcx
    r12 = v10495;

    // 0x141604a42: mov rsi, rdi
    rsi = v10386;

    // 0x141604a45: mov r9, rdi
    r9 = v10386;

    // 0x141604a48: xor rsi, rdx
    rsi = v10515;

    // 0x141604a4f: mov rcx, rsi
    rcx = v10528;

    // 0x141604a56: mov rdi, rsi
    rdi = v10528;

    // 0x141604a5d: shr rdi, cl
    rdi = v10543;

    // 0x141604a7e: mov r11, r8
    r11 = v10352;

    // 0x141604a81: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3497;

    // 0x141604a8f: mov rbx, r15
    rbx = v10376;

    // 0x141604a98: mov rcx, rsi
    rcx = v10577;

    // 0x141604aab: mov rdi, r9
    rdi = v10519;

    // 0x141604aae: xor rdi, rsi
    rdi = v10643;

    // 0x141604ab5: mov rcx, rdi
    rcx = v10654;

    // 0x141604abc: mov r12, rdi
    r12 = v10654;

    // 0x141604ae8: mov rcx, qword ptr [rbp - 0x50]
    rcx = v10157;

    // 0x141604af5: sub r14, r13
    r14 = v10342;

    // 0x141604af8: sub r14, rbx
    r14 = v10764;

    // 0x141604afb: mov rax, qword ptr [rbp - 0x48]
    rax = v10312;

    // 0x141604aff: add rax, r13
    rax = v10780;

    // 0x141604b09: sub r10, rbx
    r10 = v10801;

    // 0x141604b1b: sub r15, rax
    r15 = v10376;

    // 0x141604b1e: imul r15, r8
    r15 = v10834;

    // 0x141604b22: sub r14, r10
    r14 = v10772;

    // 0x141604b3f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2981;

    // 0x141604b46: mov rax, rdx
    rax = v10874;

    // 0x141604b49: xor rax, r9
    rax = t1;

    // 0x141604b4c: imul rax, r9
    rax = t2;

    // 0x141604b50: mov rcx, rax
    rcx = v10885;

    // 0x141604b53: shr rcx, 0x3c
    rcx = t3;

    // 0x141604b57: mov rdi, rax
    rdi = v10885;

    // 0x141604b5a: shr rdi, 0x20
    rdi = t4;

    // 0x141604b5e: shr rdi, cl
    rdi = t5;

    // 0x141604b6b: mov r14, rdx
    r14 = v10874;

    // 0x141604b6e: mov r8, rdx
    r8 = v10874;

    // 0x141604b71: xor r14, rsi
    r14 = t6;

    // 0x141604b74: imul r14, rsi
    r14 = t7;

    // 0x141604b78: mov rcx, r14
    rcx = v10927;

    // 0x141604b7b: shr rcx, 0x3c
    rcx = t8;

    // 0x141604b7f: mov rdx, r14
    rdx = v10927;

    // 0x141604b82: shr rdx, 0x20
    rdx = t9;

    // 0x141604b86: shr rdx, cl
    rdx = t10;

    // 0x141604b89: xor rdi, rax
    rdi = t11;

    // 0x141604b8c: imul rdi, r9
    rdi = t12;

    // 0x141604b90: xor rdx, r14
    rdx = t13;

    // 0x141604b93: imul rdx, rsi
    rdx = t14;

    // 0x141604b97: xor rdi, rdx
    rdi = t15;

    // 0x141604ba4: xor rax, rdi
    rax = t16;

    // 0x141604bb1: mov rdi, r8
    rdi = v10918;

    // 0x141604bb4: xor rdi, rsi
    rdi = t17;

    // 0x141604bb7: imul rdi, rsi
    rdi = t18;

    // 0x141604bbb: mov rcx, rdi
    rcx = v11005;

    // 0x141604bbe: shr rcx, 0x3c
    rcx = t19;

    // 0x141604bc2: mov r9, rdi
    r9 = v11005;

    // 0x141604bc5: shr r9, 0x20
    r9 = t20;

    // 0x141604bc9: shr r9, cl
    r9 = t21;

    // 0x141604bcc: xor r9, rdi
    r9 = t22;

    // 0x141604bcf: imul r9, rsi
    r9 = t23;

    // 0x141604bd3: xor r9, rdx
    r9 = t24;

    // 0x141604be0: xor rdi, r9
    rdi = t25;

    // 0x141604bed: mov r9, r8
    r9 = v10918;

    // 0x141604bf0: mov r12, r8
    r12 = v10918;

    // 0x141604bf3: xor r9, rsi
    r9 = t26;

    // 0x141604bf6: imul r9, rsi
    r9 = t27;

    // 0x141604bfa: mov rcx, r9
    rcx = v11074;

    // 0x141604bfd: shr rcx, 0x3c
    rcx = t28;

    // 0x141604c01: mov r14, r9
    r14 = v11074;

    // 0x141604c04: shr r14, 0x20
    r14 = t29;

    // 0x141604c08: shr r14, cl
    r14 = t30;

    // 0x141604c0b: or rdi, rax
    rdi = t31;

    // 0x141604c0e: xor r14, r9
    r14 = t32;

    // 0x141604c11: imul r14, rsi
    r14 = t33;

    // 0x141604c15: xor r14, rdx
    r14 = t34;

    // 0x141604c22: xor rax, r14
    rax = t35;

    // 0x141604c25: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2807;

    // 0x141604c29: mov r8, qword ptr [rbp - 0x28]
    r8 = v2862;

    // 0x141604c34: imul r11, rcx
    r11 = v10864;

    // 0x141604c3a: or rax, rdi
    rax = t36;

    // 0x141604c3d: sete cl
    rcx = t37;

    // 0x141604c40: mov rdi, rcx
    rdi = v11177;

    // 0x141604c4d: mov rsi, r12
    rsi = v11065;

    // 0x141604c50: xor rsi, rax
    rsi = t38;

    // 0x141604c53: imul rsi, rax
    rsi = t39;

    // 0x141604c57: mov rcx, rsi
    rcx = v11192;

    // 0x141604c5a: shr rcx, 0x3c
    rcx = t40;

    // 0x141604c5e: mov r14, rsi
    r14 = v11192;

    // 0x141604c61: shr r14, 0x20
    r14 = t41;

    // 0x141604c65: shr r14, cl
    r14 = t42;

    // 0x141604c68: mov rcx, qword ptr [rbp - 0x80]
    rcx = v9371;

    // 0x141604c73: mov r12, qword ptr [rbp - 0x88]
    r12 = v9186;

    // 0x141604c7e: and edi, r8d
    rdi = t43;

    // 0x141604c81: xor r14, rsi
    r14 = t44;

    // 0x141604c84: imul r14, rax
    r14 = t45;

    // 0x141604c88: xor r14, rdx
    r14 = t46;

    // 0x141604c92: mov rax, r14
    rax = v11257;

    // 0x141604c95: sub rax, qword ptr [rbp - 0x1a0]
    rax = t47;

    // 0x141604c9c: sub rax, r13
    rax = v11277;

    // 0x141604c9f: sub rax, rbx
    rax = v11285;

    // 0x141604ca2: sub rax, r10
    rax = v11293;

    // 0x141604ca5: sub rax, r15
    rax = t48;

    // 0x141604ca8: sub rax, r11
    rax = t49;

    // 0x141604cb5: add rcx, rax
    rcx = t50;

    // 0x141604cb8: mov rax, qword ptr [rbp - 0x198]
    rax = v10008;

    // 0x141604cbf: add rax, qword ptr [rbp - 0x188]
    rax = v2792;

    // 0x141604cca: add rax, qword ptr [rbp - 0x190]
    rax = v11345;

    // 0x141604cd7: mov rdx, rax
    rdx = v11369;

    // 0x141604ceb: imul rcx, rdi
    rcx = t51;

    // 0x141604cef: add rax, rcx
    rax = t52;

    // 0x141604cf6: mov rax, qword ptr [rbp - 0xe8]
    rax = v3046;

    // 0x141604cfd: mov rcx, qword ptr [rbp - 0x140]
    rcx = v2955;

    // 0x141604d04: sub rax, rcx
    rax = t53;

    // 0x141604d07: mov r12, qword ptr [rbp - 0x38]
    r12 = v11141;

    // 0x141604d0b: imul rax, r12
    rax = v11427;

    // 0x141604d19: imul rdx, rcx
    rdx = t54;

    // 0x141604d1d: add rcx, rax
    rcx = t55;

    // 0x141604d20: sub rdx, rax
    rdx = t56;

    // 0x141604d23: imul rdx, rdi
    rdx = t57;

    // 0x141604d27: add rdx, rcx
    rdx = t58;

    // 0x141604d3b: mov rax, qword ptr [rbp - 0x148]
    rax = v2968;

    // 0x141604d42: imul rcx, rax
    rcx = t59;

    // 0x141604d46: imul rcx, rdi
    rcx = t60;

    // 0x141604d4a: add rcx, rax
    rcx = t61;

    // 0x141604d54: mov r14, qword ptr [rbp - 0xd8]
    r14 = v4235;

    // 0x141604d6d: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v4290;

    // 0x141604d77: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4168;

    // 0x141604d85: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4244;

    // 0x141604da3: mov r11, rdx
    r11 = v11550;

    // 0x141604daf: mov rdx, rdi
    rdx = v11629;

    // 0x141604db6: or r8, rdx
    r8 = v11639;

    // 0x141604de3: mov rdi, r8
    rdi = v11646;

    // 0x141604df7: or rdi, rdx
    rdi = v11768;

    // 0x141604e16: mov rdx, rdi
    rdx = v11775;

    // 0x141604e3a: add rcx, rdi
    rcx = v11798;

    // 0x141604e4b: add rsi, rdi
    rsi = v11822;

    // 0x141604e4e: add r10, rdi
    r10 = v11822;

    // 0x141604e51: mov r13, qword ptr [rbp - 0x50]
    r13 = v10157;

    // 0x141604e59: add rcx, rsi
    rcx = v11844;

    // 0x141604e5c: mov r14, qword ptr [rbp - 0x98]
    r14 = v2981;

    // 0x141604e63: imul rax, r14
    rax = t62;

    // 0x141604e67: add rax, r10
    rax = v11858;

    // 0x141604e6a: sub rax, rsi
    rax = v11862;

    // 0x141604e72: add rcx, rax
    rcx = v11878;

    // 0x141604e7f: imul r11, r14
    r11 = t63;

    // 0x141604e83: add r11, r10
    r11 = v11892;

    // 0x141604e86: sub r11, rsi
    r11 = v11896;

    // 0x141604e89: sub r11, rax
    r11 = v11904;

    // 0x141604e8c: mov rbx, r11
    rbx = v11912;

    // 0x141604e9e: imul rdx, r14
    rdx = t64;

    // 0x141604ea2: add rdx, r10
    rdx = v11928;

    // 0x141604ea5: sub rdx, rsi
    rdx = v11932;

    // 0x141604ea8: sub rdx, rax
    rdx = v11940;

    // 0x141604eab: sub rdx, rbx
    rdx = v11948;

    // 0x141604eae: mov r15, qword ptr [rbp - 0x20]
    r15 = v10746;

    // 0x141604eba: add rcx, rdi
    rcx = v11970;

    // 0x141604ebd: sub r11, rdi
    r11 = v11912;

    // 0x141604eca: imul r8, r14
    r8 = t65;

    // 0x141604ece: lea rdi, [r10 + r14]
    rdi = v11856;

    // 0x141604ed2: add r8, r10
    r8 = v11990;

    // 0x141604ed5: sub rdi, rsi
    rdi = v11994;

    // 0x141604ed8: sub r8, rsi
    r8 = v11996;

    // 0x141604edb: sub rdi, rax
    rdi = v12004;

    // 0x141604ede: sub r8, rax
    r8 = v12012;

    // 0x141604ee1: sub rdi, rbx
    rdi = v12020;

    // 0x141604ee4: sub r8, rbx
    r8 = v12028;

    // 0x141604ee7: sub rdi, rdx
    rdi = v12036;

    // 0x141604eea: sub r8, rdx
    r8 = v12044;

    // 0x141604eed: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3497;

    // 0x141604ef4: imul r11, rbx
    r11 = v11980;

    // 0x141604ef8: add rcx, r11
    rcx = v12070;

    // 0x141604efb: sub rdi, r11
    rdi = t66;

    // 0x141604efe: sub r8, r11
    r8 = t67;

    // 0x141604f01: imul rdi, r12
    rdi = v12082;

    // 0x141604f05: add rcx, rdi
    rcx = t68;

    // 0x141604f08: sub r8, rdi
    r8 = t69;

    // 0x141604f0b: mov r9, qword ptr [rbp - 0x28]
    r9 = v11239;

    // 0x141604f0f: imul r8, r9
    r8 = t70;

    // 0x141604f13: add r8, rcx
    r8 = t71;

    // 0x141604f24: mov r11, qword ptr [rbp - 0x110]
    r11 = v9338;

    // 0x141604f3d: mov rax, qword ptr [rbp - 0x108]
    rax = v9755;

    // 0x141604f4c: mov rax, qword ptr [rbp - 0x1a8]
    rax = v10095;

    // 0x141604f53: or rax, qword ptr [rbp - 0xf8]
    rax = v9950;

    // 0x141604f5c: or rax, qword ptr [rbp - 0x100]
    rax = v9990;

    // 0x141604f6e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4084;

    // 0x141604f72: mov r10, rdx
    r10 = v12213;

    // 0x141604f75: or r10, r13
    r10 = v11842;

    // 0x141604f89: mov rcx, rbx
    rcx = v12068;

    // 0x141604f8c: mov r14, qword ptr [rbp - 8]
    r14 = v10601;

    // 0x141604f90: or rcx, r14
    rcx = v12253;

    // 0x141604f93: or rcx, r15
    rcx = v12257;

    // 0x141604f96: mov rsi, r11
    rsi = v12141;

    // 0x141604f99: add rax, r11
    rax = v12141;

    // 0x141604f9c: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3159;

    // 0x141604fa3: mov rdi, r11
    rdi = v12281;

    // 0x141604fa9: imul rdi, rcx
    rdi = v12285;

    // 0x141604fb7: mov rdx, qword ptr [rbp - 0x150]
    rdx = v2994;

    // 0x141604fbe: imul rcx, rdx
    rcx = t72;

    // 0x141604fc2: sub rdx, rax
    rdx = t73;

    // 0x141604fc5: sub rdx, rdi
    rdx = t74;

    // 0x141604fc8: sub rcx, rax
    rcx = t75;

    // 0x141604fcb: sub rcx, rdi
    rcx = t76;

    // 0x141604fd1: imul rdx, r12
    rdx = v12313;

    // 0x141604fd5: sub rcx, rdx
    rcx = t77;

    // 0x141604fd8: add rdi, rdx
    rdi = v12345;

    // 0x141604fdb: imul rcx, r9
    rcx = t78;

    // 0x141604fdf: add rdi, rcx
    rdi = t79;

    // 0x141604fec: mov rax, rsi
    rax = v12271;

    // 0x141604fef: mov r9, rsi
    r9 = v12271;

    // 0x141604ff9: mov rcx, rax
    rcx = v12390;

    // 0x141605000: mov rsi, rax
    rsi = v12390;

    // 0x14160501e: mov rcx, r9
    rcx = v12435;

    // 0x141605025: mov r12, r9
    r12 = v12435;

    // 0x141605036: mov r9, r11
    r9 = v12281;

    // 0x141605039: xor r11, rdx
    r11 = v12377;

    // 0x141605040: mov rcx, r11
    rcx = v12484;

    // 0x141605047: mov rbx, r11
    rbx = v12484;

    // 0x14160505f: mov rdx, r9
    rdx = v12475;

    // 0x141605062: xor rdx, rax
    rdx = v12426;

    // 0x141605069: mov rcx, rdx
    rcx = v12544;

    // 0x141605070: mov r11, rdx
    r11 = v12544;

    // 0x1416050ac: mov rax, qword ptr [rbp - 0xe0]
    rax = v3020;

    // 0x1416050b3: lea r15, [rax + rcx]
    r15 = t80;

    // 0x1416050b7: add r15, rsi
    r15 = t81;

    // 0x1416050ba: imul r10, r15
    r10 = v12619;

    // 0x1416050cc: sub rsi, r10
    rsi = t82;

    // 0x1416050cf: add r11, rsi
    r11 = t83;

    // 0x1416050e0: mov r13, r9
    r13 = v12475;

    // 0x1416050e3: xor r13, rbx
    r13 = v12657;

    // 0x1416050ea: mov rcx, r13
    rcx = v12668;

    // 0x1416050f1: mov rax, r13
    rax = v12668;

    // 0x1416050fb: sub r15, r10
    r15 = t84;

    // 0x1416050fe: sub r15, r11
    r15 = v12697;

    // 0x141605112: xor r9, r13
    r9 = v12724;

    // 0x141605119: mov rcx, r9
    rcx = v12733;

    // 0x141605120: mov r14, r9
    r14 = v12733;

    // 0x141605149: mov rcx, r15
    rcx = v12705;

    // 0x141605151: add rax, rsi
    rax = t85;

    // 0x141605154: sub rax, r11
    rax = v12803;

    // 0x141605157: sub rax, rcx
    rax = v12811;

    // 0x141605164: add rdx, rax
    rdx = t86;

    // 0x141605171: imul rax, qword ptr [rbp - 0xe0]
    rax = t87;

    // 0x141605179: add rax, rsi
    rax = t88;

    // 0x14160517c: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3497;

    // 0x141605183: imul rdx, r9
    rdx = v12829;

    // 0x141605187: sub r15, rcx
    r15 = v12705;

    // 0x14160518a: sub r15, rdx
    r15 = t89;

    // 0x14160518d: mov r13, qword ptr [rbp - 0x38]
    r13 = v11141;

    // 0x141605191: imul r15, r13
    r15 = v12865;

    // 0x141605195: sub rax, r11
    rax = v12843;

    // 0x141605198: sub rax, rcx
    rax = v12879;

    // 0x14160519b: sub rax, rdx
    rax = t90;

    // 0x14160519e: sub rax, r15
    rax = t91;

    // 0x1416051ab: add rax, rsi
    rax = t92;

    // 0x1416051ae: add r10, r12
    r10 = t93;

    // 0x1416051b1: add r10, r11
    r10 = v12921;

    // 0x1416051b4: add r10, rcx
    r10 = v12929;

    // 0x1416051b7: add r10, rdx
    r10 = t94;

    // 0x1416051ba: add r10, r15
    r10 = t95;

    // 0x1416051c7: add rdx, r10
    rdx = t96;

    // 0x1416051ca: mov rbx, qword ptr [rbp - 0x28]
    rbx = v11239;

    // 0x1416051ce: imul rax, rbx
    rax = t97;

    // 0x1416051d2: add rdx, rax
    rdx = t98;

    // 0x1416051d5: mov rax, qword ptr [rbp - 0x40]
    rax = v2807;

    // 0x1416051e7: or rax, rbx
    rax = v12971;

    // 0x1416051ea: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3033;

    // 0x1416051f1: mov rsi, qword ptr [rbp - 0x80]
    rsi = v9371;

    // 0x1416051f8: imul rcx, rax
    rcx = t99;

    // 0x1416051fc: add rcx, rsi
    rcx = t100;

    // 0x1416051ff: mov r10, rcx
    r10 = v13028;

    // 0x14160520c: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3046;

    // 0x141605213: imul rax, rcx
    rax = t101;

    // 0x141605217: imul rax, rbx
    rax = t102;

    // 0x14160521b: add rax, rcx
    rax = t103;

    // 0x14160521e: mov rsi, qword ptr [rbp - 0x60]
    rsi = v10710;

    // 0x14160522c: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2673;

    // 0x141605233: mov r11, qword ptr [rbp - 0x48]
    r11 = v11404;

    // 0x14160523a: mov r11, qword ptr [rbp - 0x140]
    r11 = v11467;

    // 0x141605245: mov r11, qword ptr [rbp - 0x148]
    r11 = v11498;

    // 0x141605270: mov r8, rsi
    r8 = v13081;

    // 0x141605283: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v4035;

    // 0x1416052a0: mov r15, qword ptr [rbp - 0x30]
    r15 = v9777;

    // 0x1416052a7: mov r12, qword ptr [rbp - 8]
    r12 = v10601;

    // 0x1416052b3: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3059;

    // 0x1416052eb: mov rsi, rdx
    rsi = v13271;

    // 0x1416052fc: add rdi, rcx
    rdi = v13285;

    // 0x1416052ff: add rdx, rcx
    rdx = v13285;

    // 0x141605302: add rax, qword ptr [rbp - 0x10]
    rax = v7311;

    // 0x14160530a: add rax, rdi
    rax = v13334;

    // 0x14160530d: sub rdx, rdi
    rdx = v13318;

    // 0x141605314: add rdx, rax
    rdx = v13338;

    // 0x14160531e: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7854;

    // 0x14160534e: mov rdi, rax
    rdi = v13388;

    // 0x141605351: mov r8, rax
    r8 = v13388;

    // 0x141605374: add rax, r8
    rax = v13413;

    // 0x141605385: add rcx, r8
    rcx = v13397;

    // 0x141605388: add rsi, r8
    rsi = v13403;

    // 0x14160538b: mov rbx, qword ptr [rbp - 0x50]
    rbx = v10157;

    // 0x14160538f: imul rcx, rbx
    rcx = v13441;

    // 0x141605396: mov r11, qword ptr [rbp - 0x160]
    r11 = v3072;

    // 0x14160539d: imul rdx, r11
    rdx = t104;

    // 0x1416053a1: add rdx, rsi
    rdx = t105;

    // 0x1416053a4: sub rdx, rcx
    rdx = t106;

    // 0x1416053a7: mov r13, qword ptr [rbp - 0x78]
    r13 = v4084;

    // 0x1416053af: add rax, rdx
    rax = v13463;

    // 0x1416053bc: imul r8, r11
    r8 = t107;

    // 0x1416053c0: add r8, rsi
    r8 = t108;

    // 0x1416053c3: sub r8, rcx
    r8 = t109;

    // 0x1416053c6: sub r8, rdx
    r8 = v13521;

    // 0x1416053c9: mov r10, r8
    r10 = v13529;

    // 0x1416053da: imul r9, r11
    r9 = t110;

    // 0x1416053de: add r9, rsi
    r9 = t111;

    // 0x1416053e1: sub r9, rcx
    r9 = t112;

    // 0x1416053e4: sub r9, rdx
    r9 = v13557;

    // 0x1416053e7: sub r9, r10
    r9 = v13565;

    // 0x1416053ea: mov r12, qword ptr [rbp - 0x20]
    r12 = v10746;

    // 0x1416053f6: add rax, rdi
    rax = v13499;

    // 0x1416053f9: sub r8, rdi
    r8 = v13529;

    // 0x141605406: imul rdi, r11
    rdi = t113;

    // 0x14160540a: add r11, rsi
    r11 = t114;

    // 0x14160540d: add rdi, rsi
    rdi = t115;

    // 0x141605410: sub r11, rcx
    r11 = t116;

    // 0x141605413: sub rdi, rcx
    rdi = t117;

    // 0x141605416: sub r11, rdx
    r11 = v13627;

    // 0x141605419: sub rdi, rdx
    rdi = v13635;

    // 0x14160541c: sub r11, r10
    r11 = v13643;

    // 0x14160541f: sub rdi, r10
    rdi = v13651;

    // 0x141605422: sub r11, r9
    r11 = v13659;

    // 0x141605425: sub rdi, r9
    rdi = v13667;

    // 0x141605428: imul r8, qword ptr [rbp - 0xb0]
    r8 = v13597;

    // 0x141605430: add rax, r8
    rax = t118;

    // 0x141605433: sub r11, r8
    r11 = t119;

    // 0x141605436: sub rdi, r8
    rdi = t120;

    // 0x141605439: imul r11, qword ptr [rbp - 0x38]
    r11 = v13703;

    // 0x14160543e: add rax, r11
    rax = t121;

    // 0x141605441: sub rdi, r11
    rdi = t122;

    // 0x141605444: imul rdi, qword ptr [rbp - 0x28]
    rdi = t123;

    // 0x141605449: add rdi, rax
    rdi = t124;

    // 0x14160544c: mov rax, qword ptr [rbp - 0xf0]
    rax = v2673;

    // 0x141605464: mov rcx, qword ptr [rbp - 0x128]
    rcx = v9022;

    // 0x14160546f: mov rax, qword ptr [rbp - 0x180]
    rax = v3085;

    // 0x141605476: lea rdx, [rsi + rax]
    rdx = v13768;

    // 0x14160547a: mov rax, rdx
    rax = v13774;

    // 0x14160548f: sub rdi, rax
    rdi = v13784;

    // 0x141605492: imul rdi, rbx
    rdi = v13788;

    // 0x141605496: add rdi, rax
    rdi = v13796;

    // 0x141605499: mov r8, rdi
    r8 = v13800;

    // 0x1416054aa: mov r9, rcx
    r9 = v13812;

    // 0x1416054ad: mov rax, qword ptr [rbp - 0xc0]
    rax = v3766;

    // 0x1416054de: add r9, rdi
    r9 = v13841;

    // 0x1416054e4: sub rdx, rdi
    rdx = v13888;

    // 0x1416054e7: mov r11, rdi
    r11 = v13876;

    // 0x1416054f1: mov rdi, rdx
    rdi = v13896;

    // 0x1416054f4: mov r13, qword ptr [rbp - 8]
    r13 = v10601;

    // 0x141605509: sub rcx, r11
    rcx = v13944;

    // 0x14160550c: sub rcx, rdi
    rcx = v13952;

    // 0x14160551e: add r9, rax
    r9 = v13880;

    // 0x141605528: sub rdx, rax
    rdx = v13896;

    // 0x141605540: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7311;

    // 0x141605544: mov rax, rsi
    rax = v14032;

    // 0x141605557: mov r9, qword ptr [rbp - 0x130]
    r9 = v8395;

    // 0x141605562: lea rcx, [r11 + r8]
    rcx = v14025;

    // 0x14160556d: mov r12, r11
    r12 = v14056;

    // 0x14160558b: mov rdx, r15
    rdx = v13239;

    // 0x1416055a0: sub rax, rdx
    rax = v14099;

    // 0x1416055d9: mov rdi, r12
    rdi = v14073;

    // 0x1416055fb: add rcx, rax
    rcx = v14134;

    // 0x14160560c: mov rcx, r10
    rcx = v14124;

    // 0x14160560f: imul rcx, rbx
    rcx = v14211;

    // 0x141605613: lea r12, [rdx + rcx]
    r12 = v14213;

    // 0x141605617: mov rdx, rcx
    rdx = v14213;

    // 0x141605624: add rax, rdi
    rax = v14207;

    // 0x141605637: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3098;

    // 0x14160563e: imul rsi, rdi
    rsi = t125;

    // 0x141605642: sub rdi, r12
    rdi = t126;

    // 0x141605648: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4084;

    // 0x141605657: sub r11, r12
    r11 = v14256;

    // 0x141605665: lea r8, [rdx + r12]
    r8 = v14219;

    // 0x141605670: sub r10, r11
    r10 = v14341;

    // 0x14160567c: sub rax, r12
    rax = v14248;

    // 0x14160567f: sub rax, r11
    rax = v14372;

    // 0x141605682: sub rax, r10
    rax = v14380;

    // 0x1416056a7: mov r8, qword ptr [rbp - 0x30]
    r8 = v9777;

    // 0x1416056af: mov rax, qword ptr [rbp - 0x120]
    rax = v10186;

    // 0x1416056b6: sub rax, r9
    rax = v14433;

    // 0x1416056c6: mov r12, r11
    r12 = v14445;

    // 0x1416056c9: imul r12, rbx
    r12 = v14453;

    // 0x1416056cd: mov r13, rbx
    r13 = v13457;

    // 0x1416056d0: lea rdx, [r9 + r12]
    rdx = v14455;

    // 0x1416056d4: mov rax, qword ptr [rbp - 0x118]
    rax = v10290;

    // 0x1416056ec: sub rax, rdx
    rax = v14465;

    // 0x14160571b: lea r8, [rax + r15]
    r8 = v14537;

    // 0x14160571f: imul r8, r13
    r8 = v14539;

    // 0x141605726: mov r14, rax
    r14 = v14545;

    // 0x141605731: mov rcx, rbx
    rcx = v14523;

    // 0x141605734: mov r13, qword ptr [rbp - 8]
    r13 = v10601;

    // 0x14160573c: sub rax, r14
    rax = v14545;

    // 0x141605755: add r12, rdx
    r12 = v14455;

    // 0x14160575f: mov r12, rcx
    r12 = v14574;

    // 0x141605769: sub r11, rcx
    r11 = v14624;

    // 0x14160576c: mov r13, qword ptr [rbp - 0x20]
    r13 = v10746;

    // 0x141605774: sub rax, r10
    rax = v14578;

    // 0x141605782: mov r10, qword ptr [rbp - 0x30]
    r10 = v9777;

    // 0x141605786: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3497;

    // 0x14160578d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v14398;

    // 0x141605791: imul rcx, r13
    rcx = v14694;

    // 0x141605799: sub rbx, r12
    rbx = v14523;

    // 0x14160579c: sub rbx, r11
    rbx = v14711;

    // 0x14160579f: imul rbx, r13
    rbx = v14719;

    // 0x1416057ab: sub rax, r15
    rax = v14659;

    // 0x1416057b1: imul r14, r13
    r14 = v14754;

    // 0x1416057b5: mov r12, qword ptr [rbp - 0x38]
    r12 = v11141;

    // 0x1416057b9: or r13, r12
    r13 = v14692;

    // 0x1416057bc: mov rcx, qword ptr [rbp - 0x98]
    rcx = v14004;

    // 0x1416057c3: imul rcx, r13
    rcx = v14775;

    // 0x1416057e4: sub r13, qword ptr [rbp - 0xa0]
    r13 = v14795;

    // 0x1416057eb: sub r13, qword ptr [rbp - 0xe0]
    r13 = v14803;

    // 0x1416057f2: sub r13, qword ptr [rbp - 0xe8]
    r13 = v14811;

    // 0x1416057f9: mov rdx, qword ptr [rbp - 0x160]
    rdx = v13985;

    // 0x14160580b: add r13, rdx
    r13 = v14829;

    // 0x14160580e: mov r15, qword ptr [rbp - 0xf0]
    r15 = v2673;

    // 0x14160581c: mov r15, qword ptr [rbp - 0xc8]
    r15 = v14143;

    // 0x141605823: add rsi, r15
    rsi = t127;

    // 0x141605826: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v14160;

    // 0x14160582d: add rdi, r15
    rdi = t128;

    // 0x141605830: add rdi, rcx
    rdi = v14882;

    // 0x141605833: add rsi, rcx
    rsi = v14872;

    // 0x141605836: mov r10, qword ptr [rbp - 0xd0]
    r10 = v14093;

    // 0x14160583d: sub rsi, r10
    rsi = v14898;

    // 0x141605840: sub rsi, qword ptr [rbp - 0xb8]
    rsi = t129;

    // 0x141605847: mov rcx, qword ptr [rbp - 0x168]
    rcx = v14290;

    // 0x14160584e: sub rdi, rcx
    rdi = v14890;

    // 0x141605851: sub rsi, rcx
    rsi = v14916;

    // 0x141605854: mov rcx, qword ptr [rbp - 0x90]
    rcx = v14313;

    // 0x14160585b: sub rdi, rcx
    rdi = v14926;

    // 0x14160585e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v14357;

    // 0x141605862: sub rdi, rdx
    rdi = v14944;

    // 0x141605865: mov r15, qword ptr [rbp - 0x40]
    r15 = v14696;

    // 0x141605869: sub rdi, r15
    rdi = t130;

    // 0x141605876: add rdi, r13
    rdi = t131;

    // 0x141605879: imul rdi, r12
    rdi = v14974;

    // 0x14160587d: sub rsi, rcx
    rsi = v14934;

    // 0x141605880: sub rsi, rdx
    rsi = v14986;

    // 0x141605883: sub rsi, r15
    rsi = t132;

    // 0x141605886: sub rsi, rdi
    rsi = t133;

    // 0x141605889: add rsi, r13
    rsi = t134;

    // 0x14160589e: add r12, r10
    r12 = v15028;

    // 0x1416058a5: add r12, rcx
    r12 = v15040;

    // 0x1416058a8: add r12, rdx
    r12 = v15048;

    // 0x1416058ae: add r12, rdi
    r12 = t135;

    // 0x1416058bb: add rdi, r12
    rdi = t136;

    // 0x1416058be: mov r12, qword ptr [rbp - 0x28]
    r12 = v11239;

    // 0x1416058c2: imul rsi, r12
    rsi = t137;

    // 0x1416058c6: add rdi, rsi
    rdi = t138;

    // 0x1416058c9: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2673;

    // 0x1416058d7: mov rdx, qword ptr [rbp - 0x88]
    rdx = t139;

    // 0x1416058de: sub rdx, qword ptr [rbp - 0x158]
    rdx = v15117;

    // 0x1416058e5: mov rsi, qword ptr [rbp - 0x150]
    rsi = v14574;

    // 0x1416058ec: sub rdx, rsi
    rdx = v15119;

    // 0x1416058ef: sub rdx, r11
    rdx = v15129;

    // 0x1416058f2: sub rdx, rbx
    rdx = t140;

    // 0x1416058f5: mov rdi, rdx
    rdi = v15145;

    // 0x141605902: add rdx, rdi
    rdx = t141;

    // 0x141605905: add r9, qword ptr [rbp - 0x188]
    r9 = v2792;

    // 0x141605910: add r9, rsi
    r9 = v15173;

    // 0x141605913: add r9, r11
    r9 = v15181;

    // 0x141605926: imul rdx, r12
    rdx = t142;

    // 0x14160592a: add rdi, rdx
    rdi = t143;

    // 0x141605934: mov rdi, qword ptr [rbp - 0x30]
    rdi = v14731;

    // 0x141605938: add rdi, qword ptr [rbp - 0x1c8]
    rdi = v3007;

    // 0x14160594f: imul rdx, qword ptr [rbp - 0x38]
    rdx = v15258;

    // 0x141605964: imul rsi, r12
    rsi = t144;

    // 0x14160596b: add r8, qword ptr [rbp - 0x78]
    r8 = v15292;

    // 0x14160596f: add r8, qword ptr [rbp - 8]
    r8 = v15300;

    // 0x141605973: add r8, qword ptr [rbp - 0x20]
    r8 = v15308;

    // 0x14160597d: add r8, rsi
    r8 = t145;

    // 0x14160598a: add rax, r8
    rax = t146;

    // 0x14160598d: add rax, qword ptr [rbp - 0x48]
    rax = t147;

    // 0x141605991: mov r12, rcx
    r12 = v15104;

    // 0x14160599b: pop rbp
    rbp = v2057;

    // 0x14046e53c: mov rsp, r12
    rsp = v15366;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13096;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13109;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12124;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12369;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12977;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13036;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13050;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v13358;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v13743;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v14849;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v15096;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046e54c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t148;
    *(uint8_t*)0x7fff001fee4e = t149;
    *(uint8_t*)0x7fff001fee4d = t150;
    *(uint8_t*)0x7fff001fee4c = t151;
    *(uint8_t*)0x7fff001fee4b = t152;
    *(uint8_t*)0x7fff001fee4a = t153;
    *(uint8_t*)0x7fff001fee49 = t154;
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
    *(uint8_t*)0x7fff001fee77 = t155;
    *(uint8_t*)0x7fff001fee76 = t156;
    *(uint8_t*)0x7fff001fee75 = t157;
    *(uint8_t*)0x7fff001fee74 = t158;
    *(uint8_t*)0x7fff001fee73 = t159;
    *(uint8_t*)0x7fff001fee72 = t160;
    *(uint8_t*)0x7fff001fee71 = t161;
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
    *(uint8_t*)0x7fff001fee97 = t162;
    *(uint8_t*)0x7fff001fee96 = t163;
    *(uint8_t*)0x7fff001fee95 = t164;
    *(uint8_t*)0x7fff001fee94 = t165;
    *(uint8_t*)0x7fff001fee93 = t166;
    *(uint8_t*)0x7fff001fee92 = t167;
    *(uint8_t*)0x7fff001fee91 = t168;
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
    *(uint8_t*)0x7fff001feecf = t169;
    *(uint8_t*)0x7fff001feece = t170;
    *(uint8_t*)0x7fff001feecd = t171;
    *(uint8_t*)0x7fff001feecc = t172;
    *(uint8_t*)0x7fff001feecb = t173;
    *(uint8_t*)0x7fff001feeca = t174;
    *(uint8_t*)0x7fff001feec9 = t175;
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
    *(uint8_t*)0x7fff001fee27 = t176;
    *(uint8_t*)0x7fff001fee26 = t177;
    *(uint8_t*)0x7fff001fee25 = t178;
    *(uint8_t*)0x7fff001fee24 = t179;
    *(uint8_t*)0x7fff001fee23 = t180;
    *(uint8_t*)0x7fff001fee22 = t181;
    *(uint8_t*)0x7fff001fee21 = t182;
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
    *(uint8_t*)0x7fff001fef2f = t183;
    *(uint8_t*)0x7fff001fef2e = t184;
    *(uint8_t*)0x7fff001fef2d = t185;
    *(uint8_t*)0x7fff001fef2c = t186;
    *(uint8_t*)0x7fff001fef2b = t187;
    *(uint8_t*)0x7fff001fef2a = t188;
    *(uint8_t*)0x7fff001fef29 = t189;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t190;
    *(uint8_t*)0x7fff001fef3e = t191;
    *(uint8_t*)0x7fff001fef3d = t192;
    *(uint8_t*)0x7fff001fef3c = t193;
    *(uint8_t*)0x7fff001fef3b = t194;
    *(uint8_t*)0x7fff001fef3a = t195;
    *(uint8_t*)0x7fff001fef39 = t196;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t197;
    *(uint8_t*)0x7fff001fef46 = t198;
    *(uint8_t*)0x7fff001fef45 = t199;
    *(uint8_t*)0x7fff001fef44 = t200;
    *(uint8_t*)0x7fff001fef43 = t201;
    *(uint8_t*)0x7fff001fef42 = t202;
    *(uint8_t*)0x7fff001fef41 = t203;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t204;
    *(uint8_t*)0x7fff001fef66 = t205;
    *(uint8_t*)0x7fff001fef65 = t206;
    *(uint8_t*)0x7fff001fef64 = t207;
    *(uint8_t*)0x7fff001fef63 = t208;
    *(uint8_t*)0x7fff001fef62 = t209;
    *(uint8_t*)0x7fff001fef61 = t210;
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
    *(uint8_t*)0x7fff001fef97 = t211;
    *(uint8_t*)0x7fff001fef96 = t212;
    *(uint8_t*)0x7fff001fef95 = t213;
    *(uint8_t*)0x7fff001fef94 = t214;
    *(uint8_t*)0x7fff001fef93 = t215;
    *(uint8_t*)0x7fff001fef92 = t216;
    *(uint8_t*)0x7fff001fef91 = t217;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t218;
    *(uint8_t*)0x7fff001fef9e = t219;
    *(uint8_t*)0x7fff001fef9d = t220;
    *(uint8_t*)0x7fff001fef9c = t221;
    *(uint8_t*)0x7fff001fef9b = t222;
    *(uint8_t*)0x7fff001fef9a = t223;
    *(uint8_t*)0x7fff001fef99 = t224;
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
    *(uint8_t*)0x7fff001fefb7 = t225;
    *(uint8_t*)0x7fff001fefb6 = t226;
    *(uint8_t*)0x7fff001fefb5 = t227;
    *(uint8_t*)0x7fff001fefb4 = t228;
    *(uint8_t*)0x7fff001fefb3 = t229;
    *(uint8_t*)0x7fff001fefb2 = t230;
    *(uint8_t*)0x7fff001fefb1 = t231;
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

    // 0x1403aae2f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140237580: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140237591: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14160349b: push rbp
    *(uint8_t*)0x7fff001fee37 = t204;
    *(uint8_t*)0x7fff001fee36 = t205;
    *(uint8_t*)0x7fff001fee35 = t206;
    *(uint8_t*)0x7fff001fee34 = t207;
    *(uint8_t*)0x7fff001fee33 = t208;
    *(uint8_t*)0x7fff001fee32 = t209;
    *(uint8_t*)0x7fff001fee31 = t210;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416034aa: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x61;
    *(uint8_t*)0x7fff001fecae = 0x65;
    *(uint8_t*)0x7fff001fecad = 0x68;
    *(uint8_t*)0x7fff001fecac = 0xa1;
    *(uint8_t*)0x7fff001fecab = 0xf9;
    *(uint8_t*)0x7fff001fecaa = 0x33;
    *(uint8_t*)0x7fff001feca9 = 0x7f;
    *(uint64_t*)0x7fff001feca8 = v2792;

    // 0x1416034d1: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2811;

    // 0x1416034df: cmp r10, rax
    *(bytes<0>*)<sym> = 0x19508ce957c4a7fb;

    // 0x1416034f5: cmp r10, rax
    *(bytes<0>*)<sym> = 0x19508ce957c4a7fc;

    // 0x141603518: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v2886;

    // 0x141603529: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2862;

    // 0x141603540: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v2934;

    // 0x14160354c: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t232;
    *(uint8_t*)0x7fff001fecf6 = t233;
    *(uint8_t*)0x7fff001fecf5 = t234;
    *(uint8_t*)0x7fff001fecf4 = t235;
    *(uint8_t*)0x7fff001fecf3 = t236;
    *(uint8_t*)0x7fff001fecf2 = t237;
    *(uint8_t*)0x7fff001fecf1 = t238;
    *(uint64_t*)0x7fff001fecf0 = v2955;

    // 0x141603558: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t239;
    *(uint8_t*)0x7fff001fecee = t240;
    *(uint8_t*)0x7fff001feced = t241;
    *(uint8_t*)0x7fff001fecec = t242;
    *(uint8_t*)0x7fff001feceb = t243;
    *(uint8_t*)0x7fff001fecea = t244;
    *(uint8_t*)0x7fff001fece9 = t245;
    *(uint64_t*)0x7fff001fece8 = v2968;

    // 0x141603564: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t246;
    *(uint8_t*)0x7fff001fed9e = t247;
    *(uint8_t*)0x7fff001fed9d = t248;
    *(uint8_t*)0x7fff001fed9c = t249;
    *(uint8_t*)0x7fff001fed9b = t250;
    *(uint8_t*)0x7fff001fed9a = t251;
    *(uint8_t*)0x7fff001fed99 = t252;
    *(uint64_t*)0x7fff001fed98 = v2981;

    // 0x141603573: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t253;
    *(uint8_t*)0x7fff001fece6 = t254;
    *(uint8_t*)0x7fff001fece5 = t255;
    *(uint8_t*)0x7fff001fece4 = t256;
    *(uint8_t*)0x7fff001fece3 = t257;
    *(uint8_t*)0x7fff001fece2 = t258;
    *(uint8_t*)0x7fff001fece1 = t259;
    *(uint64_t*)0x7fff001fece0 = v2994;

    // 0x141603582: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x1;
    *(uint8_t*)0x7fff001fec6b = 0x40;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x3d;
    *(uint64_t*)0x7fff001fec68 = v3007;

    // 0x141603591: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t260;
    *(uint8_t*)0x7fff001fed56 = t261;
    *(uint8_t*)0x7fff001fed55 = t262;
    *(uint8_t*)0x7fff001fed54 = t263;
    *(uint8_t*)0x7fff001fed53 = t264;
    *(uint8_t*)0x7fff001fed52 = t265;
    *(uint8_t*)0x7fff001fed51 = t266;
    *(uint64_t*)0x7fff001fed50 = v3020;

    // 0x1416035a0: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3033;

    // 0x1416035af: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t267;
    *(uint8_t*)0x7fff001fed4e = t268;
    *(uint8_t*)0x7fff001fed4d = t269;
    *(uint8_t*)0x7fff001fed4c = t270;
    *(uint8_t*)0x7fff001fed4b = t271;
    *(uint8_t*)0x7fff001fed4a = t272;
    *(uint8_t*)0x7fff001fed49 = t273;
    *(uint64_t*)0x7fff001fed48 = v3046;

    // 0x1416035be: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3059;

    // 0x1416035cd: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t274;
    *(uint8_t*)0x7fff001fecd6 = t275;
    *(uint8_t*)0x7fff001fecd5 = t276;
    *(uint8_t*)0x7fff001fecd4 = t277;
    *(uint8_t*)0x7fff001fecd3 = t278;
    *(uint8_t*)0x7fff001fecd2 = t279;
    *(uint8_t*)0x7fff001fecd1 = t280;
    *(uint64_t*)0x7fff001fecd0 = v3072;

    // 0x1416035dc: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3085;

    // 0x1416035eb: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t281;
    *(uint8_t*)0x7fff001fecce = t282;
    *(uint8_t*)0x7fff001feccd = t283;
    *(uint8_t*)0x7fff001feccc = t284;
    *(uint8_t*)0x7fff001feccb = t285;
    *(uint8_t*)0x7fff001fecca = t286;
    *(uint8_t*)0x7fff001fecc9 = t287;
    *(uint64_t*)0x7fff001fecc8 = v3098;

    // 0x141603671: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v3159;

    // 0x14160369d: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3215;

    // 0x1416036bb: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x1416036c9: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x1416036d0: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3361;

    // 0x1416036e4: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v3390;

    // 0x14160372c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141603745: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v3514;

    // 0x14160375c: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v3545;

    // 0x141603769: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3497;

    // 0x1416037a7: mov dword ptr [rbp - 0x90], edi
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1416037b7: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xff007fff;

    // 0x1416037c4: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v3674;

    // 0x1416037d0: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x1;

    // 0x14160384d: mov qword ptr [rbp - 0xc0], r14
    *(uint64_t*)0x7fff001fed70 = v3766;

    // 0x1416038ae: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0xd6;
    *(uint8_t*)0x7fff001fec7e = 0xfd;
    *(uint8_t*)0x7fff001fec7d = 0xdf;
    *(uint8_t*)0x7fff001fec7c = 0x36;
    *(uint8_t*)0x7fff001fec7b = 0x69;
    *(uint8_t*)0x7fff001fec7a = 0xee;
    *(uint8_t*)0x7fff001fec79 = 0xdd;
    *(uint64_t*)0x7fff001fec78 = v3949;

    // 0x1416038cc: mov dword ptr [rbp - 0x178], ecx
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x1;
    *(uint32_t*)0x7fff001fecb8 = 0x1;

    // 0x1416038e4: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4035;

    // 0x141603902: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4084;

    // 0x141603909: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4097;

    // 0x141603923: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4147;

    // 0x141603942: cmp al, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x14160395a: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v4168;

    // 0x141603967: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4244;

    // 0x141603970: mov dword ptr [rbp - 0x174], edi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint32_t*)0x7fff001fecbc = 0x0;

    // 0x141603978: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4290;

    // 0x141603989: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v4235;

    // 0x14160399e: mov dword ptr [rbp - 0x108], r9d
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x1416039bf: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416039cc: cmp cx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141603a11: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x141603a31: mov dword ptr [rbp - 0xf8], r13d
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x141603a3b: mov dword ptr [rbp - 0x100], r11d
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x141603a6a: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x141603aa8: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4775;

    // 0x141603ab1: mov dword ptr [rbp - 0x110], ecx
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x141603ab9: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141603ac0: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141603af3: cmp word ptr [rbp - 0x10], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141603b09: test r13d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141603b21: cmp word ptr [rbp - 0x100], r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141603b3b: test r10d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141603b87: cmp si, word ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x1b0d;

    // 0x141603bb1: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v5131;

    // 0x141603bd5: cmp si, bx
    *(bytes<0>*)<sym> = 0xe000;

    // 0x141603bec: cmp r11w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141603c03: cmp di, r13w
    *(bytes<0>*)<sym> = 0x1713;

    // 0x141603c0b: cmp r14w, r10w
    *(bytes<0>*)<sym> = 0xd86;

    // 0x141603c57: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v5400;

    // 0x141603c7a: cmp di, bx
    *(bytes<0>*)<sym> = 0x993d;

    // 0x141603c83: test eax, 0x7fff
    *(bytes<0>*)<sym> = 0x66c3;

    // 0x141603c90: test r10d, 0x7fff
    *(bytes<0>*)<sym> = 0x73fa;

    // 0x141603c9d: cmp r12w, bx
    *(bytes<0>*)<sym> = 0xf3fa;

    // 0x141603cc2: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5590;

    // 0x141603d3a: cmp r11w, bx
    *(bytes<0>*)<sym> = 0xe38c;

    // 0x141603d44: cmp si, bx
    *(bytes<0>*)<sym> = 0xcff8;

    // 0x141603d71: mov dword ptr [rbp - 0x18], r15d
    *(uint32_t*)0x7fff001fee18 = 0x71d0;

    // 0x141603d8d: cmp ax, r14w
    *(bytes<0>*)<sym> = 0x2000;

    // 0x141603dbb: cmp si, dx
    *(bytes<0>*)<sym> = 0x10e0;

    // 0x141603dc2: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v6030;

    // 0x141603dc9: cmp ax, dx
    *(bytes<0>*)<sym> = 0x31c0;

    // 0x141603ddf: cmp r11w, r15w
    *(bytes<0>*)<sym> = 0xffed;

    // 0x141603de7: cmp r11w, cx
    *(bytes<0>*)<sym> = 0x3000;

    // 0x141603e10: cmp cx, word ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141603e2b: cmp r11w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141603e3b: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v6210;

    // 0x141603ed8: mov dword ptr [rbp - 0x58], ebx
    *(uint32_t*)0x7fff001fedd8 = 0x4bd9;

    // 0x141603f09: mov dword ptr [rbp - 0x60], esi
    *(uint32_t*)0x7fff001fedd0 = 0x4c59;

    // 0x141603f1d: mov dword ptr [rbp - 0x10], edx
    *(uint32_t*)0x7fff001fee20 = 0x16c;

    // 0x141603f26: mov dword ptr [rbp - 0x70], edx
    *(uint32_t*)0x7fff001fedc0 = 0x10a;

    // 0x141603f2b: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0xff88e000;

    // 0x141603f31: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0xffecc000;

    // 0x141603f63: cmp r11w, r13w
    *(bytes<0>*)<sym> = 0x45f6;

    // 0x141603f72: test edi, 0x7fff
    *(bytes<0>*)<sym> = 0x3a0a;

    // 0x141603f82: cmp cx, r13w
    *(bytes<0>*)<sym> = 0x1fff;

    // 0x141603f8f: test r12d, 0x7fff
    *(bytes<0>*)<sym> = 0x1fff;

    // 0x141603fd0: cmp r8w, word ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0xec3;

    // 0x141603ff4: cmp dx, cx
    *(bytes<0>*)<sym> = 0xfd8b;

    // 0x14160403d: cmp cx, ax
    *(bytes<0>*)<sym> = 0x6000;

    // 0x14160407a: cmp dword ptr [rbp - 0x90], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416040a5: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416040ae: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141604211: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v7657;

    // 0x141604265: cmp dl, bl
    *(bytes<0>*)<sym> = 0xfd;

    // 0x14160426a: cmp bl, sil
    *(bytes<0>*)<sym> = 0x3;

    // 0x1416042c0: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v7854;

    // 0x1416042e8: cmp al, r8b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1416042f3: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141604314: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v7311;

    // 0x141604352: cmp r15b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14160435f: cmp dl, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14160436b: cmp r12b, bl
    *(bytes<0>*)<sym> = 0xfd;

    // 0x14160437f: test dil, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x14160442f: mov dword ptr [rbp - 8], esi
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x14160443f: cmp cx, r14w
    *(bytes<0>*)<sym> = 0xd46d;

    // 0x141604449: cmp ax, r14w
    *(bytes<0>*)<sym> = 0xfeda;

    // 0x14160446e: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8395;

    // 0x14160449d: cmp word ptr [rbp - 8], r14w
    *(bytes<0>*)<sym> = 0x9ff6;

    // 0x1416044a9: test r8d, 0x7fff
    *(bytes<0>*)<sym> = 0x600a;

    // 0x1416044ba: cmp r15w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416044c7: test edi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141604548: cmp dx, cx
    *(bytes<0>*)<sym> = 0x1;

    // 0x14160455d: cmp r13w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14160456f: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x70;
    *(uint8_t*)0x7fff001fed0a = 0x5;
    *(uint8_t*)0x7fff001fed09 = 0x2b;
    *(uint64_t*)0x7fff001fed08 = v9022;

    // 0x141604576: mov dword ptr [r9 + rdi], r10d
    *(uint8_t*)0x7fff001fecc3 = 0x70;
    *(uint8_t*)0x7fff001fecc2 = 0x5;
    *(uint8_t*)0x7fff001fecc1 = 0x2b;
    *(uint8_t*)0x7fff001fecc0 = 0x6d;
    *(uint32_t*)0x7fff001fecc0 = 0x70052b6d;

    // 0x141604621: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v9186;

    // 0x14160466a: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141604673: cmp r8, rdi
    *(bytes<0>*)<sym> = v9278;

    // 0x14160468c: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v9371;

    // 0x141604734: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x70;
    *(uint8_t*)0x7fff001fed22 = 0x5;
    *(uint8_t*)0x7fff001fed21 = 0x2b;
    *(uint64_t*)0x7fff001fed20 = v9338;

    // 0x14160476d: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0xa2;
    *(uint8_t*)0x7fff001fecfe = 0xbb;
    *(uint8_t*)0x7fff001fecfd = 0x97;
    *(uint8_t*)0x7fff001fecfc = 0x6e;
    *(uint8_t*)0x7fff001fecfb = 0x9c;
    *(uint8_t*)0x7fff001fecfa = 0x70;
    *(uint8_t*)0x7fff001fecf9 = 0xf0;
    *(uint64_t*)0x7fff001fecf8 = v9638;

    // 0x141604789: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xf3;
    *(uint8_t*)0x7fff001fedde = 0xe3;
    *(uint8_t*)0x7fff001feddd = 0xf3;
    *(uint8_t*)0x7fff001feddc = 0xd5;
    *(uint8_t*)0x7fff001feddb = 0xde;
    *(uint8_t*)0x7fff001fedda = 0xea;
    *(uint8_t*)0x7fff001fedd9 = 0xfb;
    *(uint64_t*)0x7fff001fedd8 = v9675;

    // 0x1416047cc: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x34;
    *(uint8_t*)0x7fff001fed2e = 0x79;
    *(uint8_t*)0x7fff001fed2d = 0xc2;
    *(uint8_t*)0x7fff001fed2c = 0xb2;
    *(uint8_t*)0x7fff001fed2b = 0x5b;
    *(uint8_t*)0x7fff001fed2a = 0x21;
    *(uint8_t*)0x7fff001fed29 = 0xb7;
    *(uint64_t*)0x7fff001fed28 = v9755;

    // 0x1416047e0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9777;

    // 0x141604878: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9950;

    // 0x141604896: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9990;

    // 0x1416048e7: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v10095;

    // 0x14160491c: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v10157;

    // 0x14160492a: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x15;
    *(uint8_t*)0x7fff001fed16 = 0x48;
    *(uint8_t*)0x7fff001fed15 = 0x7b;
    *(uint8_t*)0x7fff001fed14 = 0x74;
    *(uint8_t*)0x7fff001fed13 = 0x9;
    *(uint8_t*)0x7fff001fed12 = 0xf1;
    *(uint8_t*)0x7fff001fed11 = 0x29;
    *(uint64_t*)0x7fff001fed10 = v10186;

    // 0x141604937: mov qword ptr [rbp - 0x198], r11
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v10008;

    // 0x141604988: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0xb2;
    *(uint8_t*)0x7fff001fed1e = 0xe3;
    *(uint8_t*)0x7fff001fed1d = 0x69;
    *(uint8_t*)0x7fff001fed1c = 0x84;
    *(uint8_t*)0x7fff001fed1b = 0x81;
    *(uint8_t*)0x7fff001fed1a = 0x39;
    *(uint8_t*)0x7fff001fed19 = 0x43;
    *(uint64_t*)0x7fff001fed18 = v10290;

    // 0x141604996: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v10312;

    // 0x14160499e: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0xfc;
    *(uint8_t*)0x7fff001fec96 = 0x8f;
    *(uint8_t*)0x7fff001fec95 = 0xcd;
    *(uint8_t*)0x7fff001fec94 = 0x63;
    *(uint8_t*)0x7fff001fec93 = 0x1f;
    *(uint8_t*)0x7fff001fec92 = 0xe;
    *(uint8_t*)0x7fff001fec91 = 0xf8;
    *(uint64_t*)0x7fff001fec90 = v10327;

    // 0x141604a34: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xf0;
    *(uint8_t*)0x7fff001fedce = 0x88;
    *(uint8_t*)0x7fff001fedcd = 0xcc;
    *(uint8_t*)0x7fff001fedcc = 0xdc;
    *(uint8_t*)0x7fff001fedcb = 0x88;
    *(uint8_t*)0x7fff001fedca = 0xfc;
    *(uint8_t*)0x7fff001fedc9 = 0x3;
    *(uint64_t*)0x7fff001fedc8 = v10495;

    // 0x141604a77: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x27;
    *(uint8_t*)0x7fff001fedc6 = 0xd5;
    *(uint8_t*)0x7fff001fedc5 = 0xa0;
    *(uint8_t*)0x7fff001fedc4 = 0x3b;
    *(uint8_t*)0x7fff001fedc3 = 0x17;
    *(uint8_t*)0x7fff001fedc2 = 0x1d;
    *(uint8_t*)0x7fff001fedc1 = 0x56;
    *(uint64_t*)0x7fff001fedc0 = v10577;

    // 0x141604a8b: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v10601;

    // 0x141604adf: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xd4;
    *(uint8_t*)0x7fff001fedd6 = 0x5;
    *(uint8_t*)0x7fff001fedd5 = 0x1e;
    *(uint8_t*)0x7fff001fedd4 = 0x98;
    *(uint8_t*)0x7fff001fedd3 = 0x24;
    *(uint8_t*)0x7fff001fedd2 = 0x9d;
    *(uint8_t*)0x7fff001fedd1 = 0x1f;
    *(uint64_t*)0x7fff001fedd0 = v10710;

    // 0x141604af1: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10746;

    // 0x141604b02: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v10782;

    // 0x141604b14: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v10821;

    // 0x141604c30: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11141;

    // 0x141604c7a: mov qword ptr [r12 + r9], rcx
    *(uint8_t*)0x7fff001ff00f = 0xf9;
    *(uint8_t*)0x7fff001ff00e = 0xcd;
    *(uint8_t*)0x7fff001ff00d = 0x9a;
    *(uint8_t*)0x7fff001ff00c = 0x34;
    *(uint8_t*)0x7fff001ff00b = 0xdc;
    *(uint8_t*)0x7fff001ff00a = 0xb2;
    *(uint8_t*)0x7fff001ff009 = 0xd1;
    *(uint64_t*)0x7fff001ff008 = v11221;

    // 0x141604c7e: and edi, r8d
    *(bytes<0>*)<sym> = t288;

    // 0x141604c8b: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t289;
    *(uint8_t*)0x7fff001fedae = t290;
    *(uint8_t*)0x7fff001fedad = t291;
    *(uint8_t*)0x7fff001fedac = t292;
    *(uint8_t*)0x7fff001fedab = t293;
    *(uint8_t*)0x7fff001fedaa = t294;
    *(uint8_t*)0x7fff001feda9 = t295;
    *(uint64_t*)0x7fff001feda8 = v11257;

    // 0x141604ce7: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t296;
    *(uint8_t*)0x7fff001fee0e = t297;
    *(uint8_t*)0x7fff001fee0d = t298;
    *(uint8_t*)0x7fff001fee0c = t299;
    *(uint8_t*)0x7fff001fee0b = t300;
    *(uint8_t*)0x7fff001fee0a = t301;
    *(uint8_t*)0x7fff001fee09 = t302;
    *(uint64_t*)0x7fff001fee08 = v11239;

    // 0x141604cf2: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t303;
    *(uint8_t*)0x7fff001fedee = t304;
    *(uint8_t*)0x7fff001feded = t305;
    *(uint8_t*)0x7fff001fedec = t306;
    *(uint8_t*)0x7fff001fedeb = t307;
    *(uint8_t*)0x7fff001fedea = t308;
    *(uint8_t*)0x7fff001fede9 = t309;
    *(uint64_t*)0x7fff001fede8 = v11404;

    // 0x141604d2a: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t310;
    *(uint8_t*)0x7fff001fecf6 = t311;
    *(uint8_t*)0x7fff001fecf5 = t312;
    *(uint8_t*)0x7fff001fecf4 = t313;
    *(uint8_t*)0x7fff001fecf3 = t314;
    *(uint8_t*)0x7fff001fecf2 = t315;
    *(uint8_t*)0x7fff001fecf1 = t316;
    *(uint64_t*)0x7fff001fecf0 = v11467;

    // 0x141604d4d: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t317;
    *(uint8_t*)0x7fff001fecee = t318;
    *(uint8_t*)0x7fff001feced = t319;
    *(uint8_t*)0x7fff001fecec = t320;
    *(uint8_t*)0x7fff001feceb = t321;
    *(uint8_t*)0x7fff001fecea = t322;
    *(uint8_t*)0x7fff001fece9 = t323;
    *(uint64_t*)0x7fff001fece8 = v11498;

    // 0x141604d92: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141604d99: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141604dbb: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141604dcf: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141604f68: mov dword ptr [rbp - 0x98], edx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x141605237: mov qword ptr [rsi], r11
    *(uint8_t*)0x7fff001fee47 = t324;
    *(uint8_t*)0x7fff001fee46 = t325;
    *(uint8_t*)0x7fff001fee45 = t326;
    *(uint8_t*)0x7fff001fee44 = t327;
    *(uint8_t*)0x7fff001fee43 = t328;
    *(uint8_t*)0x7fff001fee42 = t329;
    *(uint8_t*)0x7fff001fee41 = t330;
    *(uint64_t*)0x7fff001fee40 = v13083;

    // 0x141605241: mov qword ptr [rsi + 8], r11
    *(uint8_t*)0x7fff001fee4f = t331;
    *(uint8_t*)0x7fff001fee4e = t332;
    *(uint8_t*)0x7fff001fee4d = t333;
    *(uint8_t*)0x7fff001fee4c = t334;
    *(uint8_t*)0x7fff001fee4b = t335;
    *(uint8_t*)0x7fff001fee4a = t336;
    *(uint8_t*)0x7fff001fee49 = t337;
    *(uint64_t*)0x7fff001fee48 = v13096;

    // 0x14160524c: mov qword ptr [rsi + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t338;
    *(uint8_t*)0x7fff001fee76 = t339;
    *(uint8_t*)0x7fff001fee75 = t340;
    *(uint8_t*)0x7fff001fee74 = t341;
    *(uint8_t*)0x7fff001fee73 = t342;
    *(uint8_t*)0x7fff001fee72 = t343;
    *(uint8_t*)0x7fff001fee71 = t344;
    *(uint64_t*)0x7fff001fee70 = v13109;

    // 0x141605250: mov qword ptr [rsi + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t345;
    *(uint8_t*)0x7fff001fee96 = t346;
    *(uint8_t*)0x7fff001fee95 = t347;
    *(uint8_t*)0x7fff001fee94 = t348;
    *(uint8_t*)0x7fff001fee93 = t349;
    *(uint8_t*)0x7fff001fee92 = t350;
    *(uint8_t*)0x7fff001fee91 = t351;
    *(uint64_t*)0x7fff001fee90 = v12124;

    // 0x141605254: mov qword ptr [rsi + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t352;
    *(uint8_t*)0x7fff001feece = t353;
    *(uint8_t*)0x7fff001feecd = t354;
    *(uint8_t*)0x7fff001feecc = t355;
    *(uint8_t*)0x7fff001feecb = t356;
    *(uint8_t*)0x7fff001feeca = t357;
    *(uint8_t*)0x7fff001feec9 = t358;
    *(uint64_t*)0x7fff001feec8 = v12369;

    // 0x14160525b: mov qword ptr [rsi + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t359;
    *(uint8_t*)0x7fff001fef2e = t360;
    *(uint8_t*)0x7fff001fef2d = t361;
    *(uint8_t*)0x7fff001fef2c = t362;
    *(uint8_t*)0x7fff001fef2b = t363;
    *(uint8_t*)0x7fff001fef2a = t364;
    *(uint8_t*)0x7fff001fef29 = t365;
    *(uint64_t*)0x7fff001fef28 = v12977;

    // 0x141605262: mov qword ptr [rsi + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t366;
    *(uint8_t*)0x7fff001fef36 = t367;
    *(uint8_t*)0x7fff001fef35 = t368;
    *(uint8_t*)0x7fff001fef34 = t369;
    *(uint8_t*)0x7fff001fef33 = t370;
    *(uint8_t*)0x7fff001fef32 = t371;
    *(uint8_t*)0x7fff001fef31 = t372;
    *(uint64_t*)0x7fff001fef30 = v13036;

    // 0x141605269: mov qword ptr [rsi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t373;
    *(uint8_t*)0x7fff001fef46 = t374;
    *(uint8_t*)0x7fff001fef45 = t375;
    *(uint8_t*)0x7fff001fef44 = t376;
    *(uint8_t*)0x7fff001fef43 = t377;
    *(uint8_t*)0x7fff001fef42 = t378;
    *(uint8_t*)0x7fff001fef41 = t379;
    *(uint64_t*)0x7fff001fef40 = v13050;

    // 0x141605278: cmp qword ptr [rbp - 0x1b8], 0
    *(bytes<0>*)<sym> = v3949;

    // 0x141605317: mov qword ptr [r8 + 0x108], rdx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v13358;

    // 0x141605453: mov qword ptr [rax + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t380;
    *(uint8_t*)0x7fff001fef66 = t381;
    *(uint8_t*)0x7fff001fef65 = t382;
    *(uint8_t*)0x7fff001fef64 = t383;
    *(uint8_t*)0x7fff001fef63 = t384;
    *(uint8_t*)0x7fff001fef62 = t385;
    *(uint8_t*)0x7fff001fef61 = t386;
    *(uint64_t*)0x7fff001fef60 = v13743;

    // 0x1416054c6: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0xe0;
    *(uint8_t*)0x7fff001fee1e = 0x3b;
    *(uint8_t*)0x7fff001fee1d = 0xda;
    *(uint8_t*)0x7fff001fee1c = 0x43;
    *(uint8_t*)0x7fff001fee1b = 0xad;
    *(uint8_t*)0x7fff001fee1a = 0x13;
    *(uint8_t*)0x7fff001fee19 = 0xdb;
    *(uint64_t*)0x7fff001fee18 = v13808;

    // 0x1416054d0: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x1d;
    *(uint8_t*)0x7fff001fed8e = 0xa5;
    *(uint8_t*)0x7fff001fed8d = 0x29;
    *(uint8_t*)0x7fff001fed8c = 0x3c;
    *(uint8_t*)0x7fff001fed8b = 0x3b;
    *(uint8_t*)0x7fff001fed8a = 0x2e;
    *(uint8_t*)0x7fff001fed89 = 0xd3;
    *(uint64_t*)0x7fff001fed88 = v13768;

    // 0x1416054ea: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v13876;

    // 0x1416054fc: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v13921;

    // 0x141605513: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v13968;

    // 0x141605521: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0xc2;
    *(uint8_t*)0x7fff001fecd6 = 0x96;
    *(uint8_t*)0x7fff001fecd5 = 0xb1;
    *(uint8_t*)0x7fff001fecd4 = 0x7;
    *(uint8_t*)0x7fff001fecd3 = 0x71;
    *(uint8_t*)0x7fff001fecd2 = 0xe5;
    *(uint8_t*)0x7fff001fecd1 = 0x7;
    *(uint64_t*)0x7fff001fecd0 = v13985;

    // 0x14160552b: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x3d;
    *(uint8_t*)0x7fff001fed9e = 0x69;
    *(uint8_t*)0x7fff001fed9d = 0x4e;
    *(uint8_t*)0x7fff001fed9c = 0xf8;
    *(uint8_t*)0x7fff001fed9b = 0x8e;
    *(uint8_t*)0x7fff001fed9a = 0x1a;
    *(uint8_t*)0x7fff001fed99 = 0xf8;
    *(uint64_t*)0x7fff001fed98 = v14004;

    // 0x141605566: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x62;
    *(uint8_t*)0x7fff001fed5e = 0xca;
    *(uint8_t*)0x7fff001fed5d = 0x97;
    *(uint8_t*)0x7fff001fed5c = 0xd6;
    *(uint8_t*)0x7fff001fed5b = 0x8e;
    *(uint8_t*)0x7fff001fed5a = 0x72;
    *(uint8_t*)0x7fff001fed59 = 0x3b;
    *(uint64_t*)0x7fff001fed58 = v14060;

    // 0x1416055a3: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v14093;

    // 0x1416055d2: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x49;
    *(uint8_t*)0x7fff001fed6e = 0xd9;
    *(uint8_t*)0x7fff001fed6d = 0xb2;
    *(uint8_t*)0x7fff001fed6c = 0x60;
    *(uint8_t*)0x7fff001fed6b = 0x11;
    *(uint8_t*)0x7fff001fed6a = 0x84;
    *(uint8_t*)0x7fff001fed69 = 0x73;
    *(uint64_t*)0x7fff001fed68 = v14143;

    // 0x1416055e0: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v14160;

    // 0x14160561a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xcd;
    *(uint8_t*)0x7fff001fed7e = 0x4d;
    *(uint8_t*)0x7fff001fed7d = 0x47;
    *(uint8_t*)0x7fff001fed7c = 0x5f;
    *(uint8_t*)0x7fff001fed7b = 0xce;
    *(uint8_t*)0x7fff001fed7a = 0x9b;
    *(uint8_t*)0x7fff001fed79 = 0xb6;
    *(uint64_t*)0x7fff001fed78 = v14213;

    // 0x141605650: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v14290;

    // 0x14160565e: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v14313;

    // 0x141605669: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0xcd;
    *(uint8_t*)0x7fff001fee26 = 0x4d;
    *(uint8_t*)0x7fff001fee25 = 0x47;
    *(uint8_t*)0x7fff001fee24 = 0x5f;
    *(uint8_t*)0x7fff001fee23 = 0xce;
    *(uint8_t*)0x7fff001fee22 = 0x9b;
    *(uint8_t*)0x7fff001fee21 = 0xb6;
    *(uint64_t*)0x7fff001fee20 = v14328;

    // 0x141605678: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v14357;

    // 0x141605692: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v14398;

    // 0x1416056de: sub qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t387;
    *(uint8_t*)0x7fff001fedae = t388;
    *(uint8_t*)0x7fff001fedad = t389;
    *(uint8_t*)0x7fff001fedac = t390;
    *(uint8_t*)0x7fff001fedab = t391;
    *(uint8_t*)0x7fff001fedaa = t392;
    *(uint8_t*)0x7fff001feda9 = t393;
    *(uint64_t*)0x7fff001feda8 = t139;

    // 0x1416056ef: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v14498;

    // 0x14160572d: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v14555;

    // 0x141605751: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v14590;

    // 0x141605758: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0xff;
    *(uint8_t*)0x7fff001fede6 = 0x65;
    *(uint8_t*)0x7fff001fede5 = 0x63;
    *(uint8_t*)0x7fff001fede4 = 0xc7;
    *(uint8_t*)0x7fff001fede3 = 0xae;
    *(uint8_t*)0x7fff001fede2 = 0x3c;
    *(uint8_t*)0x7fff001fede1 = 0x98;
    *(uint64_t*)0x7fff001fede0 = v14605;

    // 0x141605762: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v14574;

    // 0x14160577e: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14675;

    // 0x141605795: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xcc;
    *(uint8_t*)0x7fff001fedf6 = 0x2d;
    *(uint8_t*)0x7fff001fedf5 = 0x30;
    *(uint8_t*)0x7fff001fedf4 = 0xe6;
    *(uint8_t*)0x7fff001fedf3 = 0x60;
    *(uint8_t*)0x7fff001fedf2 = 0xc5;
    *(uint8_t*)0x7fff001fedf1 = 0xc3;
    *(uint64_t*)0x7fff001fedf0 = v14696;

    // 0x1416057a7: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v14731;

    // 0x141605815: mov qword ptr [r15 + 0x128], r13
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v14849;

    // 0x1416058d0: mov qword ptr [rcx + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t394;
    *(uint8_t*)0x7fff001fef96 = t395;
    *(uint8_t*)0x7fff001fef95 = t396;
    *(uint8_t*)0x7fff001fef94 = t397;
    *(uint8_t*)0x7fff001fef93 = t398;
    *(uint8_t*)0x7fff001fef92 = t399;
    *(uint8_t*)0x7fff001fef91 = t400;
    *(uint64_t*)0x7fff001fef90 = v15096;

    // 0x14160592d: mov qword ptr [rcx + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t401;
    *(uint8_t*)0x7fff001fefde = t402;
    *(uint8_t*)0x7fff001fefdd = t403;
    *(uint8_t*)0x7fff001fefdc = t404;
    *(uint8_t*)0x7fff001fefdb = t405;
    *(uint8_t*)0x7fff001fefda = t406;
    *(uint8_t*)0x7fff001fefd9 = t407;
    *(uint64_t*)0x7fff001fefd8 = v15219;

    // 0x14046e53f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xe5;
    *(uint64_t*)0x7fff001fee38 = 0x14046e544;

    // 0x14046e54c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xe5;
    *(uint64_t*)0x7fff001feff8 = 0x14046e550;

    // 0xf9cd9a34dcb2d10c: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t408;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t408;

    // 0xf9cd9a34dcb2d10e: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t409;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t409;

    // 0xf9cd9a34dcb2d110: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t410;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t410;

    // 0xf9cd9a34dcb2d112: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t411;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t411;

    // 0xf9cd9a34dcb2d114: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t412;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t412;

    // 0xf9cd9a34dcb2d116: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t413;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t413;

    // 0xf9cd9a34dcb2d118: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t414;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t414;

    // 0xf9cd9a34dcb2d11a: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t415;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t415;

    // 0xf9cd9a34dcb2d11c: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t416;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t416;

    // 0xf9cd9a34dcb2d11e: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t417;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t417;

    // 0xf9cd9a34dcb2d120: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t418;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t418;

    // 0xf9cd9a34dcb2d122: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t419;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t419;

    // 0xf9cd9a34dcb2d124: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t420;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t420;

    // 0xf9cd9a34dcb2d126: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t421;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t421;

    // 0xf9cd9a34dcb2d128: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t422;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t422;

    // 0xf9cd9a34dcb2d12a: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t423;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t423;

    // 0xf9cd9a34dcb2d12c: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t424;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t424;

    // 0xf9cd9a34dcb2d12e: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t425;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t425;

    // 0xf9cd9a34dcb2d130: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t426;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t426;

    // 0xf9cd9a34dcb2d132: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t427;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t427;

    // 0xf9cd9a34dcb2d134: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t428;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t428;

    // 0xf9cd9a34dcb2d136: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t429;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t429;

    // 0xf9cd9a34dcb2d138: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t430;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t430;

    // 0xf9cd9a34dcb2d13a: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t431;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t431;

    // 0xf9cd9a34dcb2d13c: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t432;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t432;

    // 0xf9cd9a34dcb2d13e: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t433;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t433;

    // 0xf9cd9a34dcb2d140: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t434;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t434;

    // 0xf9cd9a34dcb2d142: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t435;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t435;

    // 0xf9cd9a34dcb2d144: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t436;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t436;

    // 0xf9cd9a34dcb2d146: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t437;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t437;

    // 0xf9cd9a34dcb2d148: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t438;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t438;

    // 0xf9cd9a34dcb2d14a: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t439;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t439;

    // 0xf9cd9a34dcb2d14c: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t440;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t440;

    // 0xf9cd9a34dcb2d14e: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t441;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t441;

    // 0xf9cd9a34dcb2d150: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t442;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t442;

    // 0xf9cd9a34dcb2d152: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t443;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t443;

    // 0xf9cd9a34dcb2d154: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t444;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t444;

    // 0xf9cd9a34dcb2d156: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t445;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t445;

    // 0xf9cd9a34dcb2d158: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t446;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t446;

    // 0xf9cd9a34dcb2d15a: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t447;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t447;

    // 0xf9cd9a34dcb2d15c: add byte ptr [rax], al
    *(uint8_t*)0xf9cd9a34dcb2d10c = t448;
    *(uint8_t*)0xf9cd9a34dcb2d10c = t448;
```
