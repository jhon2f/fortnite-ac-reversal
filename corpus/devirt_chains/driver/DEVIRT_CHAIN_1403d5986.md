# Devirtualized pseudocode — chain driver_1403d5986

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d5986` |
| seed | `0x94d1f7e1b7a42b39` |
| insns_emulated | `4000` |
| expected_insns | `1653` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd257a2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1569 |
| raw mem_writes | 6025 |
| stmts after lifting | 3178 |
| constant-only writes before fold | 2042 |
| constant-only writes after fold  | 2042 |
| byte-stores coalesced | 155 |
| stmts killed by DCE | 1326 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.87 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd257a4
```

## CSE common sub-expressions

```
    t1 = (v2915 + v2907)
    t2 = (v2991 + v2936)
    t3 = (v4840 + v3129)
    t4 = (v4899 - v4891)
    t5 = (v4909 + v4901)
    t6 = (v4789 - v4891)
    t7 = (v4928 + v4921)
    t8 = (v4936 - v4944)
    t9 = (v4956 + v4948)
   t10 = (v4944 + v4891)
   t11 = (v4966 + v4974)
   t12 = (v6656 ^ v6652)
   t13 = (v6658 * v6652)
   t14 = (v6669 >> 0x3c)
   t15 = (v6693 >> 0x28)
   t16 = zext<?>(v6704)
   t17 = (v6697 >> (zext<64>(extract<7:0>(v6671)) & 0x3f))
   t18 = (v6707 ^ v6665)
   t19 = (v6714 * v6652)
   t20 = (v6727 ^ v6725)
   t21 = (v6731 * v6725)
   t22 = (v6742 >> 0x3c)
   t23 = (v6751 >> 0x28)
   t24 = zext<?>(v6762)
   t25 = (v6755 >> (zext<64>(extract<7:0>(v6744)) & 0x3f))
   t26 = (v6765 ^ v6738)
   t27 = (v6781 ^ v6779)
   t28 = (v6783 * v6779)
   t29 = (v6794 >> 0x3c)
   t30 = (v6803 >> 0x28)
   t31 = zext<?>(v6814)
   t32 = (v6807 >> (zext<64>(extract<7:0>(v6796)) & 0x3f))
   t33 = (v6772 * v6725)
   t34 = (v6817 ^ v6790)
   t35 = (v6828 * v6779)
   t36 = (v6835 ^ v6721)
   t37 = (v6848 ^ v6846)
   t38 = (v6850 * v6846)
   t39 = (v6861 >> 0x3c)
   t40 = (v6870 >> 0x28)
   t41 = zext<?>(v6881)
   t42 = (v6874 >> (zext<64>(extract<7:0>(v6863)) & 0x3f))
   t43 = (v6891 ^ v6839)
   t44 = (v6884 ^ v6857)
   t45 = (v6900 * v6846)
   t46 = (v6907 ^ v6721)
   t47 = (v6918 ^ v6911)
   t48 = (v6824 ^ v6721)
   t49 = (v6960 + v6942)
   t50 = (v6920 | v6893)
   t51 = concat(0x0, ((v6982 == 1) ? 0x1 : 0x0))
   t52 = (v6988 ^ v6986)
   t53 = (v6990 * v6986)
   t54 = (v7001 >> 0x3c)
   t55 = (v7010 >> 0x28)
   t56 = zext<?>(v7021)
   t57 = (v7014 >> (zext<64>(extract<7:0>(v7003)) & 0x3f))
   t58 = (v7024 ^ v6997)
   t59 = (v7044 * v6986)
   t60 = (v7051 ^ v6721)
   t61 = concat(0x0, ((v7070 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v7076)
   t63 = (v6962 * v7077)
   t64 = (v7514 - v7095)
   t65 = (v7540 + v7532)
   t66 = (v7977 - v7890)
   t67 = (v8332 - v7890)
   t68 = (v8334 - v8000)
   t69 = (v8350 + v8342)
   t70 = (v8459 - v7890)
   t71 = (v8461 - v8000)
   t72 = (v8488 + v8496)
   t73 = (v8510 + v7890)
   t74 = (v8533 - v8525)
   t75 = (v8967 - v7890)
   t76 = (v8974 - v8000)
   t77 = (v8998 - v8800)
   t78 = (v9014 + v9006)
   t79 = (v7890 + v3012)
   t80 = (v9024 + v8510)
   t81 = (v9040 + v8800)
   t82 = (v9056 + v9048)
   t83 = (v9211 - v9204)
   t84 = (v9315 - v9325)
   t85 = (v9377 - v9370)
   t86 = (v9379 + v9387)
   t87 = (v9416 - v9370)
   t88 = (v9424 + v9387)
   t89 = (v9389 - v9440)
   t90 = (v9460 + v9440)
   t91 = (v9476 + v9468)
   t92 = zext<?>(v9586)
   t93 = zext<?>(v9594)
   t94 = zext<?>(v9624)
   t95 = (v9657 >> 0x1e)
   t96 = zext<?>(v9666)
   t97 = zext<?>(v9669)
   t98 = concat(0x0, (((~(v9686) & ~(v9690)) == 1) ? 0x1 : 0x0))
   t99 = concat(0x0, (((~(v9703) & ~(v9707)) == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v9711)
  t101 = zext<?>(v9722)
  t102 = zext<?>(v9730)
  t103 = zext<?>(v9739)
  t104 = zext<?>(v9748)
  t105 = (v9740 << 0x1e)
  t106 = (v9584 >> 0x3c)
  t107 = concat(0x0, extract<7:0>(v9777))
  t108 = concat(extract<63:8>(v9756), (((~(v9795) & ~(v9799)) == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v9803)
  t110 = concat(extract<63:8>(v9804), ((v9817 == 1) ? 0x1 : 0x0))
  t111 = concat(0x0, ((((~(v9686) & ~(v9690)) == 1) ? 0x1 : 0x0) & ((v9817 == 1) ? 0x1 : 0x0)))
  t112 = concat(0x0, (((((~(v9686) & ~(v9690)) == 1) ? 0x1 : 0x0) & ((v9817 == 1) ? 0x1 : 0x0)) | (((~(v9795) & ~(v9799)) == 1) ? 0x1 : 0x0)))
  t113 = concat(extract<63:8>(v9723), (((~(v9837) & ~(v9841)) == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v9897)
  t115 = zext<?>(v9906)
  t116 = concat(extract<63:8>(v9871), ((v9920 == 1) ? 0x1 : 0x0))
  t117 = concat(0x0, (extract<7:0>(v9777) + (((((~(v9686) & ~(v9690)) == 1) ? 0x1 : 0x0) & ((v9817 == 1) ? 0x1 : 0x0)) | (((~(v9795) & ~(v9799)) == 1) ? 0x1 : 0x0))))
  t118 = concat(0x0, ((((~(v9703) & ~(v9707)) == 1) ? 0x1 : 0x0) & ((v9920 == 1) ? 0x1 : 0x0)))
  t119 = concat(0x0, (((((~(v9703) & ~(v9707)) == 1) ? 0x1 : 0x0) & ((v9920 == 1) ? 0x1 : 0x0)) | (((~(v9837) & ~(v9841)) == 1) ? 0x1 : 0x0)))
  t120 = concat(0x0, ((((((~(v9703) & ~(v9707)) == 1) ? 0x1 : 0x0) & ((v9920 == 1) ? 0x1 : 0x0)) | (((~(v9837) & ~(v9841)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9777)))
  t121 = concat(0x0, ((extract<7:0>(v9777) + (((((~(v9686) & ~(v9690)) == 1) ? 0x1 : 0x0) & ((v9817 == 1) ? 0x1 : 0x0)) | (((~(v9795) & ~(v9799)) == 1) ? 0x1 : 0x0))) - ((((((~(v9703) & ~(v9707)) == 1) ? 0x1 : 0x0) & ((v9920 == 1) ? 0x1 : 0x0)) | (((~(v9837) & ~(v9841)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9777))))
  t122 = (v9763 & v9970)
  t123 = zext<?>(v9980)
  t124 = (v9981 << 0x3c)
  t125 = (v9972 | v9983)
  t126 = (v10010 + v9990)
  t127 = (v10032 - v10026)
  t128 = (v10048 + v10026)
  t129 = (v10100 + v6942)
  t130 = (v10108 * v10116)
  t131 = (v10098 - v10118)
  t132 = (v10130 + v10122)
  t133 = (v10132 + v7514)
  t134 = (v10315 * v10202)
  t135 = (v10321 + v10317)
  t136 = (v10337 | v10202)
  t137 = (v10344 * v10307)
  t138 = (v10089 + v10351)
  t139 = (v10293 - v10355)
  t140 = (v10365 + v10357)
  t141 = (v10389 - v10351)
  t142 = (v10397 + v10305)
  t143 = (v10413 - v10351)
  t144 = (v10421 - v10439)
  t145 = (v10429 + v10439)
  t146 = (v10459 + v10451)
  t147 = (v10533 - v10535)
  t148 = (v10629 - v10645)
  t149 = concat(extract<63:8>(v10355), 0xe8)
  t150 = zext<?>(v10718)
  t151 = zext<?>(v10776)
  t152 = (v10824 * v10202)
  t153 = (v10840 - v10832)
  t154 = (v10858 + v10856)
  t155 = (v10882 + v10874)
  t156 = -(v10874)
  t157 = (v10925 - v10118)
  t158 = (v10935 + v10943)
  t159 = (v10118 + v10836)
  t160 = (v10969 + v10961)
  t161 = (v11002 * v10202)
  t162 = (v10317 - v10333)
  t163 = (v11016 + v11008)
  t164 = (v11050 + v11042)
  t165 = (v11042 - v11060)
  t166 = (v11072 + v11064)
  t167 = (v11004 + v3077)
  t168 = (v11086 + v10333)
  t169 = (v11110 + v11060)
  t170 = (v11134 + v11126)
  t171 = (v11136 + v9072)
  t172 = (v11318 * v11316)
  t173 = (v11324 >> 0x20)
  t174 = (v11333 >> 0x3c)
  t175 = (v11326 >> (zext<64>(extract<7:0>(v11335)) & 0x3f))
  t176 = (v11342 ^ v11320)
  t177 = (v11351 * v11316)
  t178 = (v11358 ^ v11312)
  t179 = (v11383 * v11362)
  t180 = -(v11385)
  t181 = (v11401 * v11362)
  t182 = (v11407 ^ v11312)
  t183 = (v11409 ^ v11403)
  t184 = (v11423 * v11362)
  t185 = (v11429 - v11425)
  t186 = extract<63:56>(v2048)
  t187 = extract<55:48>(v2048)
  t188 = extract<47:40>(v2048)
  t189 = extract<39:32>(v2048)
  t190 = extract<31:24>(v2048)
  t191 = extract<23:16>(v2048)
  t192 = extract<15:8>(v2048)
  t193 = extract<63:56>(v2050)
  t194 = extract<55:48>(v2050)
  t195 = extract<47:40>(v2050)
  t196 = extract<39:32>(v2050)
  t197 = extract<31:24>(v2050)
  t198 = extract<23:16>(v2050)
  t199 = extract<15:8>(v2050)
  t200 = extract<63:56>(v2054)
  t201 = extract<55:48>(v2054)
  t202 = extract<47:40>(v2054)
  t203 = extract<39:32>(v2054)
  t204 = extract<31:24>(v2054)
  t205 = extract<23:16>(v2054)
  t206 = extract<15:8>(v2054)
  t207 = extract<63:56>(v2058)
  t208 = extract<55:48>(v2058)
  t209 = extract<47:40>(v2058)
  t210 = extract<39:32>(v2058)
  t211 = extract<31:24>(v2058)
  t212 = extract<23:16>(v2058)
  t213 = extract<15:8>(v2058)
  t214 = extract<63:56>(v2056)
  t215 = extract<55:48>(v2056)
  t216 = extract<47:40>(v2056)
  t217 = extract<39:32>(v2056)
  t218 = extract<31:24>(v2056)
  t219 = extract<23:16>(v2056)
  t220 = extract<15:8>(v2056)
  t221 = extract<63:56>(v2051)
  t222 = extract<55:48>(v2051)
  t223 = extract<47:40>(v2051)
  t224 = extract<39:32>(v2051)
  t225 = extract<31:24>(v2051)
  t226 = extract<23:16>(v2051)
  t227 = extract<15:8>(v2051)
  t228 = extract<63:56>(v2053)
  t229 = extract<55:48>(v2053)
  t230 = extract<47:40>(v2053)
  t231 = extract<39:32>(v2053)
  t232 = extract<31:24>(v2053)
  t233 = extract<23:16>(v2053)
  t234 = extract<15:8>(v2053)
  t235 = extract<63:56>(v2055)
  t236 = extract<55:48>(v2055)
  t237 = extract<47:40>(v2055)
  t238 = extract<39:32>(v2055)
  t239 = extract<31:24>(v2055)
  t240 = extract<23:16>(v2055)
  t241 = extract<15:8>(v2055)
  t242 = extract<63:56>(v2057)
  t243 = extract<55:48>(v2057)
  t244 = extract<47:40>(v2057)
  t245 = extract<39:32>(v2057)
  t246 = extract<31:24>(v2057)
  t247 = extract<23:16>(v2057)
  t248 = extract<15:8>(v2057)
  t249 = extract<63:56>(v2403)
  t250 = extract<55:48>(v2403)
  t251 = extract<47:40>(v2403)
  t252 = extract<39:32>(v2403)
  t253 = extract<31:24>(v2403)
  t254 = extract<23:16>(v2403)
  t255 = extract<15:8>(v2403)
  t256 = extract<63:56>(v2059)
  t257 = extract<55:48>(v2059)
  t258 = extract<47:40>(v2059)
  t259 = extract<39:32>(v2059)
  t260 = extract<31:24>(v2059)
  t261 = extract<23:16>(v2059)
  t262 = extract<15:8>(v2059)
  t263 = extract<63:56>(v2049)
  t264 = extract<55:48>(v2049)
  t265 = extract<47:40>(v2049)
  t266 = extract<39:32>(v2049)
  t267 = extract<31:24>(v2049)
  t268 = extract<23:16>(v2049)
  t269 = extract<15:8>(v2049)
  t270 = extract<63:56>(v2917)
  t271 = extract<55:48>(v2917)
  t272 = extract<47:40>(v2917)
  t273 = extract<39:32>(v2917)
  t274 = extract<31:24>(v2917)
  t275 = extract<23:16>(v2917)
  t276 = extract<15:8>(v2917)
  t277 = extract<63:56>(v2993)
  t278 = extract<55:48>(v2993)
  t279 = extract<47:40>(v2993)
  t280 = extract<39:32>(v2993)
  t281 = extract<31:24>(v2993)
  t282 = extract<23:16>(v2993)
  t283 = extract<15:8>(v2993)
  t284 = extract<63:56>(v3025)
  t285 = extract<55:48>(v3025)
  t286 = extract<47:40>(v3025)
  t287 = extract<39:32>(v3025)
  t288 = extract<31:24>(v3025)
  t289 = extract<23:16>(v3025)
  t290 = extract<15:8>(v3025)
  t291 = extract<63:56>(v3038)
  t292 = extract<55:48>(v3038)
  t293 = extract<47:40>(v3038)
  t294 = extract<39:32>(v3038)
  t295 = extract<31:24>(v3038)
  t296 = extract<23:16>(v3038)
  t297 = extract<15:8>(v3038)
  t298 = extract<63:56>(v3064)
  t299 = extract<55:48>(v3064)
  t300 = extract<47:40>(v3064)
  t301 = extract<39:32>(v3064)
  t302 = extract<31:24>(v3064)
  t303 = extract<23:16>(v3064)
  t304 = extract<15:8>(v3064)
  t305 = extract<63:56>(v3103)
  t306 = extract<55:48>(v3103)
  t307 = extract<47:40>(v3103)
  t308 = extract<39:32>(v3103)
  t309 = extract<31:24>(v3103)
  t310 = extract<23:16>(v3103)
  t311 = extract<15:8>(v3103)
  t312 = extract<63:56>(v3116)
  t313 = extract<55:48>(v3116)
  t314 = extract<47:40>(v3116)
  t315 = extract<39:32>(v3116)
  t316 = extract<31:24>(v3116)
  t317 = extract<23:16>(v3116)
  t318 = extract<15:8>(v3116)
  t319 = extract<63:56>(v3129)
  t320 = extract<55:48>(v3129)
  t321 = extract<47:40>(v3129)
  t322 = extract<39:32>(v3129)
  t323 = extract<31:24>(v3129)
  t324 = extract<23:16>(v3129)
  t325 = extract<15:8>(v3129)
  t326 = extract<31:0>(v6671)
  t327 = extract<31:0>(v6744)
  t328 = extract<31:0>(v6796)
  t329 = extract<31:0>(v6863)
  t330 = extract<63:56>(v6942)
  t331 = extract<55:48>(v6942)
  t332 = extract<47:40>(v6942)
  t333 = extract<39:32>(v6942)
  t334 = extract<31:24>(v6942)
  t335 = extract<23:16>(v6942)
  t336 = extract<15:8>(v6942)
  t337 = extract<31:0>(v7003)
  t338 = (v7055 - v7062)
  t339 = (extract<31:0>(v7074) & extract<31:0>(v6984))
  t340 = extract<63:56>(v7077)
  t341 = extract<55:48>(v7077)
  t342 = extract<47:40>(v7077)
  t343 = extract<39:32>(v7077)
  t344 = extract<31:24>(v7076)
  t345 = extract<23:16>(v7076)
  t346 = extract<15:8>(v7076)
  t347 = extract<63:56>(v8000)
  t348 = extract<55:48>(v8000)
  t349 = extract<47:40>(v8000)
  t350 = extract<39:32>(v8000)
  t351 = extract<31:24>(v8000)
  t352 = extract<23:16>(v8000)
  t353 = extract<15:8>(v8000)
  t354 = extract<63:56>(v8510)
  t355 = extract<55:48>(v8510)
  t356 = extract<47:40>(v8510)
  t357 = extract<39:32>(v8510)
  t358 = extract<31:24>(v8510)
  t359 = extract<23:16>(v8510)
  t360 = extract<15:8>(v8510)
  t361 = extract<63:56>(v9072)
  t362 = extract<55:48>(v9072)
  t363 = extract<47:40>(v9072)
  t364 = extract<39:32>(v9072)
  t365 = extract<31:24>(v9072)
  t366 = extract<23:16>(v9072)
  t367 = extract<15:8>(v9072)
  t368 = extract<63:56>(v9501)
  t369 = extract<55:48>(v9501)
  t370 = extract<47:40>(v9501)
  t371 = extract<39:32>(v9501)
  t372 = extract<31:24>(v9501)
  t373 = extract<23:16>(v9501)
  t374 = extract<15:8>(v9501)
  t375 = extract<31:0>(v9584)
  t376 = (v9594 & 0x3fffffff)
  t377 = extract<31:0>(v9659)
  t378 = -(v9624)
  t379 = (v9666 + extract<31:0>(v9692))
  t380 = (v9711 & 0x3fffffff)
  t381 = (v9711 - v9669)
  t382 = (v9730 - extract<31:0>(v9709))
  t383 = (0x3fffffff & v9739)
  t384 = -(v9722)
  t385 = (extract<31:0>(v9659) + extract<31:0>(v9692))
  t386 = (v9803 & 0x3fffffff)
  t387 = (v9748 - v9722)
  t388 = extract<63:56>(v9845)
  t389 = extract<55:48>(v9845)
  t390 = extract<47:40>(v9845)
  t391 = extract<39:32>(v9845)
  t392 = extract<31:24>(v9845)
  t393 = extract<23:16>(v9845)
  t394 = extract<15:8>(v9845)
  t395 = extract<63:56>(v9871)
  t396 = extract<55:48>(v9871)
  t397 = extract<47:40>(v9871)
  t398 = extract<39:32>(v9871)
  t399 = extract<31:24>(v9871)
  t400 = extract<23:16>(v9871)
  t401 = extract<15:8>(v9871)
  t402 = (v9669 + extract<31:0>(v9709))
  t403 = -(v9897)
  t404 = (v9906 & 0x3fffffff)
  t405 = ((extract<7:0>(v9777) + (((((~(v9686) & ~(v9690)) == 1) ? 0x1 : 0x0) & ((v9817 == 1) ? 0x1 : 0x0)) | (((~(v9795) & ~(v9799)) == 1) ? 0x1 : 0x0))) - ((((((~(v9703) & ~(v9707)) == 1) ? 0x1 : 0x0) & ((v9920 == 1) ? 0x1 : 0x0)) | (((~(v9837) & ~(v9841)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9777)))
  t406 = zext<?>(v9979)
  t407 = extract<63:56>(v9990)
  t408 = extract<55:48>(v9990)
  t409 = extract<47:40>(v9990)
  t410 = extract<39:32>(v9990)
  t411 = extract<31:24>(v9990)
  t412 = extract<23:16>(v9990)
  t413 = extract<15:8>(v9990)
  t414 = extract<63:56>(v10068)
  t415 = extract<55:48>(v10068)
  t416 = extract<47:40>(v10068)
  t417 = extract<39:32>(v10068)
  t418 = extract<31:24>(v10068)
  t419 = extract<23:16>(v10068)
  t420 = extract<15:8>(v10068)
  t421 = extract<63:56>(v10475)
  t422 = extract<55:48>(v10475)
  t423 = extract<47:40>(v10475)
  t424 = extract<39:32>(v10475)
  t425 = extract<31:24>(v10475)
  t426 = extract<23:16>(v10475)
  t427 = extract<15:8>(v10475)
  t428 = extract<63:56>(v10549)
  t429 = extract<55:48>(v10549)
  t430 = extract<47:40>(v10549)
  t431 = extract<39:32>(v10549)
  t432 = extract<31:24>(v10549)
  t433 = extract<23:16>(v10549)
  t434 = extract<15:8>(v10549)
  t435 = extract<31:0>(v10716)
  t436 = extract<63:56>(v10906)
  t437 = extract<55:48>(v10906)
  t438 = extract<47:40>(v10906)
  t439 = extract<39:32>(v10906)
  t440 = extract<31:24>(v10906)
  t441 = extract<23:16>(v10906)
  t442 = extract<15:8>(v10906)
  t443 = extract<63:56>(v10983)
  t444 = extract<55:48>(v10983)
  t445 = extract<47:40>(v10983)
  t446 = extract<39:32>(v10983)
  t447 = extract<31:24>(v10983)
  t448 = extract<23:16>(v10983)
  t449 = extract<15:8>(v10983)
  t450 = extract<63:56>(v11190)
  t451 = extract<55:48>(v11190)
  t452 = extract<47:40>(v11190)
  t453 = extract<39:32>(v11190)
  t454 = extract<31:24>(v11190)
  t455 = extract<23:16>(v11190)
  t456 = extract<15:8>(v11190)
  t457 = extract<63:56>(v11198)
  t458 = extract<55:48>(v11198)
  t459 = extract<47:40>(v11198)
  t460 = extract<39:32>(v11198)
  t461 = extract<31:24>(v11198)
  t462 = extract<23:16>(v11198)
  t463 = extract<15:8>(v11198)
  t464 = extract<63:56>(v11228)
  t465 = extract<55:48>(v11228)
  t466 = extract<47:40>(v11228)
  t467 = extract<39:32>(v11228)
  t468 = extract<31:24>(v11228)
  t469 = extract<23:16>(v11228)
  t470 = extract<15:8>(v11228)
  t471 = extract<7:0>(v11376)
  t472 = (0x2 * extract<7:0>(v11376))
  t473 = (0x3 * extract<7:0>(v11376))
  t474 = (0x4 * extract<7:0>(v11376))
  t475 = (0x5 * extract<7:0>(v11376))
  t476 = (0x6 * extract<7:0>(v11376))
  t477 = (0x7 * extract<7:0>(v11376))
  t478 = (0x8 * extract<7:0>(v11376))
  t479 = (0x9 * extract<7:0>(v11376))
  t480 = (0xa * extract<7:0>(v11376))
  t481 = (0xb * extract<7:0>(v11376))
  t482 = (0xc * extract<7:0>(v11376))
  t483 = (0xd * extract<7:0>(v11376))
  t484 = (0xe * extract<7:0>(v11376))
  t485 = (0xf * extract<7:0>(v11376))
  t486 = (0x10 * extract<7:0>(v11376))
  t487 = (0x11 * extract<7:0>(v11376))
  t488 = (0x12 * extract<7:0>(v11376))
  t489 = (0x13 * extract<7:0>(v11376))
  t490 = (0x14 * extract<7:0>(v11376))
  t491 = (0x15 * extract<7:0>(v11376))
  t492 = (0x16 * extract<7:0>(v11376))
  t493 = (0x17 * extract<7:0>(v11376))
  t494 = (0x18 * extract<7:0>(v11376))
  t495 = (0x19 * extract<7:0>(v11376))
  t496 = (0x1a * extract<7:0>(v11376))
  t497 = (0x1b * extract<7:0>(v11376))
  t498 = (0x1c * extract<7:0>(v11376))
  t499 = (0x1d * extract<7:0>(v11376))
  t500 = (0x1e * extract<7:0>(v11376))
  t501 = (0x1f * extract<7:0>(v11376))
  t502 = (0x20 * extract<7:0>(v11376))
  t503 = (0x21 * extract<7:0>(v11376))
  t504 = (0x22 * extract<7:0>(v11376))
  t505 = (0x23 * extract<7:0>(v11376))
  t506 = (0x24 * extract<7:0>(v11376))
  t507 = (0x25 * extract<7:0>(v11376))
  t508 = (0x26 * extract<7:0>(v11376))
  t509 = (0x27 * extract<7:0>(v11376))
  t510 = (0x28 * extract<7:0>(v11376))
  t511 = (0x29 * extract<7:0>(v11376))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a8a8ae: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ea61d1: mov rbp, rsp
    rbp = v2770;

    // 0x141ea61db: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141ea61e7: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141ea621b: mov rax, rdx
    rax = v2792;

    // 0x141ea6231: mov r9, rax
    r9 = v2844;

    // 0x141ea6241: imul rax, r8
    rax = v2873;

    // 0x141ea6263: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141ea626b: add rdx, rcx
    rdx = t1;

    // 0x141ea6275: mov rsi, rcx
    rsi = v2907;

    // 0x141ea628c: mov r11, r10
    r11 = v2805;

    // 0x141ea6292: mov r10, r9
    r10 = v2869;

    // 0x141ea62a6: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141ea62ae: add rcx, rsi
    rcx = t2;

    // 0x141ea62b8: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141ea62c3: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141ea62cc: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141ea62e4: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141ea62ed: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141ea62fc: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141ea6308: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141ea6317: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141ea6326: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141ea6339: imul rdx, r8
    rdx = v2983;

    // 0x141ea6360: mov r9, rcx
    r9 = v3148;

    // 0x141ea6363: mov rdi, rcx
    rdi = v3148;

    // 0x141ea6389: mov rdx, rax
    rdx = v3256;

    // 0x141ea6390: or r13, rdx
    r13 = v3172;

    // 0x141ea63bf: add r13, rax
    r13 = v3334;

    // 0x141ea63cc: mov r12, r11
    r12 = v2958;

    // 0x141ea63e6: imul r13, r8
    r13 = v3342;

    // 0x141ea63ea: imul rcx, r8
    rcx = v3371;

    // 0x141ea63f7: mov rdx, rsi
    rdx = v3142;

    // 0x141ea641e: mov r14, rdx
    r14 = v3411;

    // 0x141ea64d7: mov r12, qword ptr [rbp - 0x18]
    r12 = v2869;

    // 0x141ea64eb: imul rcx, qword ptr [rbp - 0x28]
    rcx = v3801;

    // 0x141ea64f4: mov rax, r14
    rax = v3477;

    // 0x141ea6524: mov rdi, r14
    rdi = v3477;

    // 0x141ea652b: mov rcx, r14
    rcx = v3477;

    // 0x141ea652e: mov r10, r14
    r10 = v3477;

    // 0x141ea6576: mov rdx, r10
    rdx = v3899;

    // 0x141ea6580: mov r11, r10
    r11 = v3899;

    // 0x141ea6605: imul r9, qword ptr [rbp - 0x28]
    r9 = v4204;

    // 0x141ea6661: mov r12, qword ptr [rbp - 0x38]
    r12 = v3394;

    // 0x141ea6669: mov r15, r14
    r15 = v4212;

    // 0x141ea66af: mov r10, qword ptr [rbp - 0x60]
    r10 = v3809;

    // 0x141ea66e0: mov r10, qword ptr [rbp - 0x30]
    r10 = v3352;

    // 0x141ea66e7: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2869;

    // 0x141ea6718: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2838;

    // 0x141ea671c: imul rsi, rdi
    rsi = v4576;

    // 0x141ea673c: imul rdx, rdi
    rdx = v4603;

    // 0x141ea6747: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3148;

    // 0x141ea6761: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3205;

    // 0x141ea6772: or r13, rcx
    r13 = v4673;

    // 0x141ea677a: mov rax, qword ptr [rbp - 0x70]
    rax = v3274;

    // 0x141ea6797: add r13, rax
    r13 = v4764;

    // 0x141ea67a7: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3077;

    // 0x141ea67ae: mov rcx, rdx
    rcx = v4789;

    // 0x141ea67c4: imul r13, rdi
    r13 = v4772;

    // 0x141ea67c8: imul rsi, rdi
    rsi = v4811;

    // 0x141ea6806: add rax, qword ptr [rbp - 0x110]
    rax = t3;

    // 0x141ea680d: mov rcx, r15
    rcx = v4346;

    // 0x141ea6810: sub rcx, rax
    rcx = t4;

    // 0x141ea681d: add r9, rcx
    r9 = t5;

    // 0x141ea682d: sub rdx, rax
    rdx = t6;

    // 0x141ea6830: add rdx, rcx
    rdx = t7;

    // 0x141ea6833: imul r9, r8
    r9 = v4911;

    // 0x141ea6837: sub rdx, r9
    rdx = t8;

    // 0x141ea6844: add rcx, rdx
    rcx = t9;

    // 0x141ea6847: add r9, rax
    r9 = t10;

    // 0x141ea684a: imul rcx, rdi
    rcx = v4958;

    // 0x141ea684e: add r9, rcx
    r9 = t11;

    // 0x141ea685e: mov rdi, r10
    rdi = v4555;

    // 0x141ea6861: mov rcx, r15
    rcx = v4346;

    // 0x141ea6864: mov r15, qword ptr [rbp - 0x58]
    r15 = v2792;

    // 0x141ea688c: mov r10, qword ptr [rbp - 0x80]
    r10 = v3090;

    // 0x141ea6890: mov rbx, r10
    rbx = v5040;

    // 0x141ea6893: xor rbx, r11
    rbx = v5038;

    // 0x141ea689a: mov rdx, rbx
    rdx = v5051;

    // 0x141ea68a9: mov r8, rbx
    r8 = v5051;

    // 0x141ea68db: mov rax, r10
    rax = v5040;

    // 0x141ea68de: mov r11, r10
    r11 = v5040;

    // 0x141ea68e1: xor r11, rsi
    r11 = v5139;

    // 0x141ea68e8: mov rdx, r11
    rdx = v5152;

    // 0x141ea68ef: mov r10, r11
    r10 = v5152;

    // 0x141ea691d: mov r8, rax
    r8 = v5141;

    // 0x141ea6920: xor r8, rsi
    r8 = v5212;

    // 0x141ea6927: mov rdx, r8
    rdx = v5223;

    // 0x141ea692e: mov r11, r8
    r11 = v5223;

    // 0x141ea696d: imul r12, rdx
    r12 = v5030;

    // 0x141ea69b1: mov r15, rax
    r15 = v5141;

    // 0x141ea69b4: xor rax, r12
    rax = v5380;

    // 0x141ea69bb: mov r14, rax
    r14 = v5391;

    // 0x141ea69c2: mov rdx, rax
    rdx = v5391;

    // 0x141ea69d0: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4613;

    // 0x141ea69ff: mov rax, qword ptr [rbp - 0xe8]
    rax = v4652;

    // 0x141ea6a1d: mov rax, qword ptr [rbp - 0x20]
    rax = v4823;

    // 0x141ea6a2c: mov r10, r14
    r10 = v5428;

    // 0x141ea6a41: mov rax, qword ptr [rbp - 0x38]
    rax = v5109;

    // 0x141ea6a45: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5320;

    // 0x141ea6a5b: mov r9, rax
    r9 = v5544;

    // 0x141ea6a68: mov r14, qword ptr [rbp - 0x58]
    r14 = v2792;

    // 0x141ea6a88: mov r15, qword ptr [rbp - 0xd0]
    r15 = v5001;

    // 0x141ea6a92: sub rsi, rax
    rsi = v5591;

    // 0x141ea6a95: mov r12, qword ptr [rbp - 0xc8]
    r12 = v5307;

    // 0x141ea6a9c: imul rsi, r12
    rsi = v5599;

    // 0x141ea6aa0: add rax, rdx
    rax = v5565;

    // 0x141ea6aa7: mov rdi, rcx
    rdi = v5575;

    // 0x141ea6ab4: mov r11, qword ptr [rbp - 0x30]
    r11 = v3352;

    // 0x141ea6ad2: mov r8, r14
    r8 = v5555;

    // 0x141ea6ae6: sub rsi, rax
    rsi = v5681;

    // 0x141ea6ae9: imul rsi, r12
    rsi = v5689;

    // 0x141ea6aed: add rax, rcx
    rax = v5667;

    // 0x141ea6b2d: sub rsi, rax
    rsi = v5774;

    // 0x141ea6b30: imul rsi, r12
    rsi = v5782;

    // 0x141ea6b34: add rax, r14
    rax = v5760;

    // 0x141ea6b60: sub rsi, rdi
    rsi = v5838;

    // 0x141ea6b66: add rax, rdi
    rax = v5854;

    // 0x141ea6b69: imul rsi, r12
    rsi = v5846;

    // 0x141ea6ba3: sub rax, rsi
    rax = v5920;

    // 0x141ea6ba6: mov rdi, r8
    rdi = v5657;

    // 0x141ea6bac: add rdx, rsi
    rdx = v5938;

    // 0x141ea6baf: imul rax, r12
    rax = v5928;

    // 0x141ea6c06: sub rdx, rsi
    rdx = v6031;

    // 0x141ea6c0c: add rax, rsi
    rax = v6047;

    // 0x141ea6c0f: imul rdx, r12
    rdx = v6039;

    // 0x141ea6c42: mov rdx, r9
    rdx = v5551;

    // 0x141ea6c4c: sub rax, rcx
    rax = v6115;

    // 0x141ea6c52: add r13, rcx
    r13 = v6131;

    // 0x141ea6c55: imul rax, r12
    rax = v6123;

    // 0x141ea6c7e: mov rsi, rdx
    rsi = v6109;

    // 0x141ea6c84: sub rax, rcx
    rax = v6186;

    // 0x141ea6c8a: add r9, rcx
    r9 = v6202;

    // 0x141ea6c8d: imul rax, r12
    rax = v6194;

    // 0x141ea6ca5: mov rdx, r11
    rdx = v5636;

    // 0x141ea6ce7: sub rax, rcx
    rax = v6306;

    // 0x141ea6ced: add r8, rcx
    r8 = v6322;

    // 0x141ea6cf0: imul rax, r12
    rax = v6314;

    // 0x141ea6d23: mov r8, rsi
    r8 = v6184;

    // 0x141ea6d2a: sub rax, rcx
    rax = v6382;

    // 0x141ea6d2d: imul rax, r12
    rax = v6407;

    // 0x141ea6d34: add r11, rcx
    r11 = v6419;

    // 0x141ea6d5e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2869;

    // 0x141ea6d76: add rsi, rcx
    rsi = v6493;

    // 0x141ea6d89: imul rsi, qword ptr [rbp - 0x10]
    rsi = v6505;

    // 0x141ea6dbf: mov r8, rdx
    r8 = v6243;

    // 0x141ea6de6: mov r11, qword ptr [rbp - 0x28]
    r11 = v2838;

    // 0x141ea6dea: imul rsi, r11
    rsi = v6601;

    // 0x141ea6dff: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3064;

    // 0x141ea6e03: mov rbx, rdx
    rbx = v6654;

    // 0x141ea6e06: xor rbx, rdi
    rbx = t12;

    // 0x141ea6e09: imul rbx, rdi
    rbx = t13;

    // 0x141ea6e0d: mov rsi, rbx
    rsi = v6665;

    // 0x141ea6e10: shr rsi, 0x3c
    rsi = t14;

    // 0x141ea6e1c: mov rax, rbx
    rax = v6665;

    // 0x141ea6e22: shr rax, cl
    rax = t15;

    // 0x141ea6e25: mov ecx, esi
    rcx = t16;

    // 0x141ea6e27: shr rax, cl
    rax = t17;

    // 0x141ea6e2a: xor rax, rbx
    rax = t18;

    // 0x141ea6e2d: imul rax, rdi
    rax = t19;

    // 0x141ea6e3b: mov rbx, rdx
    rbx = v6654;

    // 0x141ea6e3e: mov r10, rdx
    r10 = v6654;

    // 0x141ea6e41: xor rbx, rdi
    rbx = t20;

    // 0x141ea6e44: imul rbx, rdi
    rbx = t21;

    // 0x141ea6e48: mov rsi, rbx
    rsi = v6738;

    // 0x141ea6e4b: shr rsi, 0x3c
    rsi = t22;

    // 0x141ea6e4f: mov rdx, rbx
    rdx = v6738;

    // 0x141ea6e55: shr rdx, cl
    rdx = t23;

    // 0x141ea6e58: mov ecx, esi
    rcx = t24;

    // 0x141ea6e5a: shr rdx, cl
    rdx = t25;

    // 0x141ea6e5d: xor rdx, rbx
    rdx = t26;

    // 0x141ea6e6a: mov r12, r10
    r12 = v6729;

    // 0x141ea6e6d: xor r12, r15
    r12 = t27;

    // 0x141ea6e70: imul r12, r15
    r12 = t28;

    // 0x141ea6e74: mov rsi, r12
    rsi = v6790;

    // 0x141ea6e77: shr rsi, 0x3c
    rsi = t29;

    // 0x141ea6e7b: mov rbx, r12
    rbx = v6790;

    // 0x141ea6e81: shr rbx, cl
    rbx = t30;

    // 0x141ea6e84: mov ecx, esi
    rcx = t31;

    // 0x141ea6e86: shr rbx, cl
    rbx = t32;

    // 0x141ea6e89: imul rdx, rdi
    rdx = t33;

    // 0x141ea6e8d: xor rbx, r12
    rbx = t34;

    // 0x141ea6e90: imul rbx, r15
    rbx = t35;

    // 0x141ea6e94: xor rbx, rax
    rbx = t36;

    // 0x141ea6ea1: mov r15, r10
    r15 = v6729;

    // 0x141ea6ea4: xor r15, rdi
    r15 = t37;

    // 0x141ea6ea7: imul r15, rdi
    r15 = t38;

    // 0x141ea6eab: mov rsi, r15
    rsi = v6857;

    // 0x141ea6eae: shr rsi, 0x3c
    rsi = t39;

    // 0x141ea6eb2: mov r12, r15
    r12 = v6857;

    // 0x141ea6eb8: shr r12, cl
    r12 = t40;

    // 0x141ea6ebb: mov ecx, esi
    rcx = t41;

    // 0x141ea6ebd: shr r12, cl
    r12 = t42;

    // 0x141ea6eca: xor rcx, rbx
    rcx = t43;

    // 0x141ea6ecd: xor r12, r15
    r12 = t44;

    // 0x141ea6ed0: imul r12, rdi
    r12 = t45;

    // 0x141ea6ed4: xor r12, rax
    r12 = t46;

    // 0x141ea6ee1: xor rsi, r12
    rsi = t47;

    // 0x141ea6ee4: imul r9, r11
    r9 = v6563;

    // 0x141ea6eef: xor rdx, rax
    rdx = t48;

    // 0x141ea6f00: add rbx, rdx
    rbx = t49;

    // 0x141ea6f05: or rsi, rcx
    rsi = t50;

    // 0x141ea6f08: sete dil
    rdi = t51;

    // 0x141ea6f16: mov rsi, r10
    rsi = v6729;

    // 0x141ea6f19: xor rsi, rdx
    rsi = t52;

    // 0x141ea6f1c: imul rsi, rdx
    rsi = t53;

    // 0x141ea6f20: mov r15, rsi
    r15 = v6997;

    // 0x141ea6f23: shr r15, 0x3c
    r15 = t54;

    // 0x141ea6f27: mov r12, rsi
    r12 = v6997;

    // 0x141ea6f2d: shr r12, cl
    r12 = t55;

    // 0x141ea6f30: mov ecx, r15d
    rcx = t56;

    // 0x141ea6f33: shr r12, cl
    r12 = t57;

    // 0x141ea6f44: xor r12, rsi
    r12 = t58;

    // 0x141ea6f47: imul r12, rdx
    r12 = t59;

    // 0x141ea6f4b: xor r12, rax
    r12 = t60;

    // 0x141ea6f60: sete al
    rax = t61;

    // 0x141ea6f63: and eax, edi
    rax = t62;

    // 0x141ea6f6c: imul rbx, rax
    rbx = t63;

    // 0x141ea6f75: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3090;

    // 0x141ea6f7f: mov r14, qword ptr [rbp - 0x70]
    r14 = v5512;

    // 0x141ea6f8d: mov r12, rdi
    r12 = v7101;

    // 0x141ea6f90: mov r9, rdi
    r9 = v7101;

    // 0x141ea6f9d: mov r15, r14
    r15 = v7114;

    // 0x141ea6fca: or rax, r12
    rax = v7236;

    // 0x141ea6fd0: mov rdx, r9
    rdx = v7143;

    // 0x141ea6fd7: mov r12, r14
    r12 = v7114;

    // 0x141ea7027: or rdx, rax
    rdx = v7369;

    // 0x141ea7034: mov rdi, rdx
    rdi = v7376;

    // 0x141ea7037: mov r11, rdx
    r11 = v7376;

    // 0x141ea703a: xor rdi, rax
    rdi = v7383;

    // 0x141ea7041: mov rsi, rdi
    rsi = v7396;

    // 0x141ea7048: mov r14, rdi
    r14 = v7396;

    // 0x141ea7060: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6222;

    // 0x141ea7067: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6262;

    // 0x141ea707c: mov r10, r11
    r10 = v7387;

    // 0x141ea707f: xor r10, rdx
    r10 = v7446;

    // 0x141ea7086: mov rsi, r10
    rsi = v7457;

    // 0x141ea708d: mov r9, r10
    r9 = v7457;

    // 0x141ea7098: shr r9, cl
    r9 = v7474;

    // 0x141ea709b: mov rcx, r14
    rcx = v7422;

    // 0x141ea70b6: sub rcx, rbx
    rcx = t64;

    // 0x141ea70c3: add r14, rcx
    r14 = t65;

    // 0x141ea70d0: mov rax, r11
    rax = v7387;

    // 0x141ea70d3: mov rdi, r11
    rdi = v7387;

    // 0x141ea70d6: xor rdi, rdx
    rdi = v7550;

    // 0x141ea70dd: mov rsi, rdi
    rsi = v7563;

    // 0x141ea70e4: mov r11, rdi
    r11 = v7563;

    // 0x141ea7113: mov rdi, rax
    rdi = v7552;

    // 0x141ea711d: xor rdi, rdx
    rdi = v7623;

    // 0x141ea7124: mov rsi, rdi
    rsi = v7645;

    // 0x141ea712b: mov r11, rdi
    r11 = v7645;

    // 0x141ea716a: mov r10, rax
    r10 = v7552;

    // 0x141ea716d: xor r10, rdx
    r10 = v7725;

    // 0x141ea7174: mov rsi, r10
    rsi = v7736;

    // 0x141ea717b: mov r11, r10
    r11 = v7736;

    // 0x141ea7193: mov rax, qword ptr [rbp - 0x38]
    rax = v5109;

    // 0x141ea7197: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v6342;

    // 0x141ea71c3: mov r8, rax
    r8 = v7818;

    // 0x141ea71d7: mov r15, qword ptr [rbp - 0x80]
    r15 = v3090;

    // 0x141ea71db: mov r9, r15
    r9 = v7840;

    // 0x141ea71de: xor r9, rdx
    r9 = v7838;

    // 0x141ea71e5: mov rsi, r9
    rsi = v7851;

    // 0x141ea71ec: mov rdi, r9
    rdi = v7851;

    // 0x141ea7200: add r14, rbx
    r14 = v7095;

    // 0x141ea7214: mov r10, r15
    r10 = v7840;

    // 0x141ea7217: xor r10, rdx
    r10 = v7909;

    // 0x141ea721e: mov rsi, r10
    rsi = v7920;

    // 0x141ea7225: mov r9, r10
    r9 = v7920;

    // 0x141ea723c: mov r11, qword ptr [rbp - 0x10]
    r11 = v4878;

    // 0x141ea7250: sub r13, r14
    r13 = t66;

    // 0x141ea725d: imul r13, rax
    r13 = v7979;

    // 0x141ea7280: mov rdi, r15
    rdi = v7840;

    // 0x141ea7283: xor rdi, rdx
    rdi = v8030;

    // 0x141ea728a: mov rsi, rdi
    rsi = v8041;

    // 0x141ea7291: mov r10, rdi
    r10 = v8041;

    // 0x141ea72ac: mov r8, qword ptr [rbp - 0xa0]
    r8 = v6435;

    // 0x141ea72e0: mov r8, r15
    r8 = v7840;

    // 0x141ea72e3: mov r11, r15
    r11 = v7840;

    // 0x141ea72e6: xor r8, rdi
    r8 = v8135;

    // 0x141ea72ed: mov rsi, r8
    rsi = v8148;

    // 0x141ea72f4: mov r10, r8
    r10 = v8148;

    // 0x141ea7304: mov rax, qword ptr [rbp - 0x18]
    rax = v6534;

    // 0x141ea7308: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6633;

    // 0x141ea730c: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6927;

    // 0x141ea7342: mov rdi, r11
    rdi = v8139;

    // 0x141ea7345: xor rdi, rdx
    rdi = v8239;

    // 0x141ea734c: mov rsi, rdi
    rsi = v8250;

    // 0x141ea7353: mov r8, rdi
    r8 = v8250;

    // 0x141ea735e: shr r8, cl
    r8 = v8267;

    // 0x141ea7363: mov r10, rax
    r10 = v8283;

    // 0x141ea737b: mov rcx, r8
    rcx = v8314;

    // 0x141ea737e: sub rcx, r14
    rcx = t67;

    // 0x141ea7381: sub rcx, r13
    rcx = t68;

    // 0x141ea738e: add r12, rcx
    r12 = t69;

    // 0x141ea739b: mov rbx, r11
    rbx = v8139;

    // 0x141ea739e: mov rdi, r11
    rdi = v8139;

    // 0x141ea73a1: xor rdi, rdx
    rdi = v8360;

    // 0x141ea73a8: mov rsi, rdi
    rsi = v8373;

    // 0x141ea73af: mov r8, rdi
    r8 = v8373;

    // 0x141ea73bd: mov rax, qword ptr [rbp - 0x20]
    rax = v6184;

    // 0x141ea73e1: mov r11, r8
    r11 = v8437;

    // 0x141ea73e4: sub r11, r14
    r11 = t70;

    // 0x141ea73ee: sub r11, r13
    r11 = t71;

    // 0x141ea73f1: sub r11, r12
    r11 = v8480;

    // 0x141ea73fe: add r11, rcx
    r11 = t72;

    // 0x141ea7405: lea rax, [r12 + r13]
    rax = v8000;

    // 0x141ea740d: lea rcx, [rax + r14]
    rcx = t73;

    // 0x141ea7411: add rcx, r11
    rcx = v8523;

    // 0x141ea741e: sub r9, rcx
    r9 = t74;

    // 0x141ea742b: mov r13, rbx
    r13 = v8362;

    // 0x141ea742e: mov r10, rbx
    r10 = v8362;

    // 0x141ea7431: xor r10, rdi
    r10 = v8543;

    // 0x141ea7438: mov rsi, r10
    rsi = v8556;

    // 0x141ea743f: mov r8, qword ptr [rbp - 0x30]
    r8 = v3352;

    // 0x141ea744c: mov rdx, r10
    rdx = v8556;

    // 0x141ea746a: mov r10, r13
    r10 = v8545;

    // 0x141ea746d: xor r10, rdi
    r10 = v8619;

    // 0x141ea7474: mov rsi, r10
    rsi = v8630;

    // 0x141ea747b: mov r15, r10
    r15 = v8630;

    // 0x141ea74a9: mov rsi, r13
    rsi = v8545;

    // 0x141ea74ac: xor rsi, rdx
    rsi = v8690;

    // 0x141ea74b3: mov rax, rsi
    rax = v8701;

    // 0x141ea74ba: mov r10, rsi
    r10 = v8701;

    // 0x141ea74de: mov rdx, r8
    rdx = v8569;

    // 0x141ea74ee: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2838;

    // 0x141ea74fb: imul r9, rcx
    r9 = v8535;

    // 0x141ea7510: mov rsi, r13
    rsi = v8545;

    // 0x141ea7513: xor rsi, r8
    rsi = v8813;

    // 0x141ea751a: mov rax, rsi
    rax = v8824;

    // 0x141ea7521: mov r10, rsi
    r10 = v8824;

    // 0x141ea754d: mov r8, rcx
    r8 = v8899;

    // 0x141ea755a: mov rdx, r13
    rdx = v8545;

    // 0x141ea755d: xor rdx, rax
    rdx = v8903;

    // 0x141ea7564: mov rsi, rdx
    rsi = v8914;

    // 0x141ea756b: mov r10, rdx
    r10 = v8914;

    // 0x141ea7589: sub r10, r14
    r10 = t75;

    // 0x141ea758c: sub r10, qword ptr [rbp - 0x130]
    r10 = t76;

    // 0x141ea7593: sub r10, r12
    r10 = v8982;

    // 0x141ea7596: sub r10, r11
    r10 = v8990;

    // 0x141ea7599: sub r10, r9
    r10 = t77;

    // 0x141ea75a6: add rax, r10
    rax = t78;

    // 0x141ea75a9: add r14, qword ptr [rbp - 0x120]
    r14 = t79;

    // 0x141ea75b0: add r14, qword ptr [rbp - 0x48]
    r14 = t80;

    // 0x141ea75b4: add r14, r11
    r14 = v9032;

    // 0x141ea75b7: add r14, r9
    r14 = t81;

    // 0x141ea75c4: add rcx, r14
    rcx = t82;

    // 0x141ea75cb: mov r14, r8
    r14 = v8949;

    // 0x141ea75ce: add rcx, rax
    rcx = v9058;

    // 0x141ea75de: mov rcx, r13
    rcx = v8545;

    // 0x141ea75ef: mov rsi, rcx
    rsi = v9126;

    // 0x141ea75f6: or rax, rsi
    rax = v9093;

    // 0x141ea761f: or rsi, rdi
    rsi = v9190;

    // 0x141ea7622: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3025;

    // 0x141ea7626: sub rdi, rsi
    rdi = t83;

    // 0x141ea763a: or rax, qword ptr [rbp - 0x18]
    rax = v8283;

    // 0x141ea763e: or rax, qword ptr [rbp - 0x20]
    rax = v8408;

    // 0x141ea7642: mov rdx, rax
    rdx = v9248;

    // 0x141ea7645: mov r11, qword ptr [rbp - 0x30]
    r11 = v3352;

    // 0x141ea7652: mov r10, qword ptr [rbp - 0xd8]
    r10 = v5495;

    // 0x141ea7659: mov rax, r10
    rax = v9276;

    // 0x141ea765f: mov rcx, rdx
    rcx = v9255;

    // 0x141ea7662: mov r9, rdx
    r9 = v9255;

    // 0x141ea766c: lea rdx, [rcx + rsi]
    rdx = v9204;

    // 0x141ea7670: sub rax, rcx
    rax = v9295;

    // 0x141ea7673: mov rsi, rdi
    rsi = v9213;

    // 0x141ea7676: sub rsi, rcx
    rsi = v9313;

    // 0x141ea7679: mov r8, qword ptr [rbp - 0x10]
    r8 = v8787;

    // 0x141ea767d: imul rax, r8
    rax = v9305;

    // 0x141ea7684: sub rsi, rax
    rsi = t84;

    // 0x141ea768b: add rsi, rdx
    rsi = v9329;

    // 0x141ea769f: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3038;

    // 0x141ea76a6: sub rsi, rax
    rsi = t85;

    // 0x141ea76b3: add rsi, rcx
    rsi = t86;

    // 0x141ea76b6: mov rdx, r9
    rdx = v9289;

    // 0x141ea76c1: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3064;

    // 0x141ea76c5: sub rdi, rdx
    rdi = v9414;

    // 0x141ea76c8: sub rdi, rax
    rdi = t87;

    // 0x141ea76cb: add rdi, rcx
    rdi = t88;

    // 0x141ea76ce: imul rdi, r8
    rdi = v9432;

    // 0x141ea76d2: sub rsi, rdi
    rsi = t89;

    // 0x141ea76d5: sub rsi, rdx
    rsi = v9444;

    // 0x141ea76d8: add rdx, rax
    rdx = v9370;

    // 0x141ea76db: add rdx, rdi
    rdx = t90;

    // 0x141ea76e8: add rax, rdx
    rax = t91;

    // 0x141ea76f3: add rax, rsi
    rax = v9478;

    // 0x141ea76ff: mov rax, qword ptr [rbp - 0x140]
    rax = v3051;

    // 0x141ea7706: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5480;

    // 0x141ea770d: sub rax, rcx
    rax = v9529;

    // 0x141ea7716: or rdx, r14
    rdx = v9070;

    // 0x141ea7721: add rax, rcx
    rax = v9531;

    // 0x141ea7724: mov r13, rax
    r13 = v9572;

    // 0x141ea772a: mov r12, qword ptr [rbp - 0xf0]
    r12 = v3116;

    // 0x141ea7731: or ecx, r12d
    rcx = t92;

    // 0x141ea7734: lea ebx, [r10 + r12]
    rbx = t93;

    // 0x141ea7738: mov eax, ebx
    rax = t93;

    // 0x141ea773c: mov rcx, r9
    rcx = v9289;

    // 0x141ea7751: and eax, esi
    rax = t94;

    // 0x141ea7755: mov rdi, r10
    rdi = v9276;

    // 0x141ea7762: mov r11, r12
    r11 = v9584;

    // 0x141ea7765: shr r11, 0x1e
    r11 = t95;

    // 0x141ea7769: lea r14d, [rdi + r11]
    r14 = t96;

    // 0x141ea776d: or edi, r11d
    rdi = t97;

    // 0x141ea7775: seta r8b
    r8 = t98;

    // 0x141ea777e: seta r9b
    r9 = t99;

    // 0x141ea7782: add r14d, r8d
    r14 = t100;

    // 0x141ea7785: mov eax, r14d
    rax = t100;

    // 0x141ea7788: and eax, esi
    rax = t101;

    // 0x141ea778a: sub r14d, edi
    r14 = t102;

    // 0x141ea778d: sub r14d, r9d
    r14 = t103;

    // 0x141ea7790: and esi, r14d
    rsi = t104;

    // 0x141ea7793: shl r14, 0x1e
    r14 = t105;

    // 0x141ea7797: or rbx, r14
    rbx = v9756;

    // 0x141ea779e: shr r12, 0x3c
    r12 = t106;

    // 0x141ea77a5: or dl, r12b
    rdx = t107;

    // 0x141ea77ab: seta r14b
    r14 = t108;

    // 0x141ea77af: add r11d, r8d
    r11 = t109;

    // 0x141ea77b9: sete r11b
    r11 = t110;

    // 0x141ea77bd: and r8b, r11b
    r8 = t111;

    // 0x141ea77c0: or r8b, r14b
    r8 = t112;

    // 0x141ea77c5: mov r11, qword ptr [rbp - 0x100]
    r11 = v2673;

    // 0x141ea77cc: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9072;

    // 0x141ea77d3: mov rsi, qword ptr [rbp - 0x50]
    rsi = v9349;

    // 0x141ea77db: mov rsi, qword ptr [rbp - 0x68]
    rsi = v9501;

    // 0x141ea77e7: seta al
    rax = t113;

    // 0x141ea77ea: add edi, r9d
    rdi = t114;

    // 0x141ea77ed: neg edi
    rdi = t115;

    // 0x141ea77f5: sete sil
    rsi = t116;

    // 0x141ea77f9: add r10b, r12b
    r10 = t107;

    // 0x141ea77fc: add r10b, r8b
    r10 = t117;

    // 0x141ea77ff: and r9b, sil
    r9 = t118;

    // 0x141ea7802: or r9b, al
    r9 = t119;

    // 0x141ea7805: add r9b, dl
    r9 = t120;

    // 0x141ea7808: sub r10b, r9b
    r10 = t121;

    // 0x141ea7815: and rbx, rax
    rbx = t122;

    // 0x141ea7818: movzx eax, r10b
    rax = t123;

    // 0x141ea781c: shl rax, 0x3c
    rax = t124;

    // 0x141ea7820: or rbx, rax
    rbx = t125;

    // 0x141ea7827: mov rax, qword ptr [rbp - 0x118]
    rax = v2907;

    // 0x141ea782e: sub rax, rcx
    rax = v10008;

    // 0x141ea7831: add rax, rbx
    rax = t126;

    // 0x141ea7834: imul rax, qword ptr [rbp - 0x10]
    rax = v10018;

    // 0x141ea7839: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v2917;

    // 0x141ea7840: sub rdx, rcx
    rdx = v10030;

    // 0x141ea7843: sub rdx, rax
    rdx = t127;

    // 0x141ea7846: add rcx, qword ptr [rbp - 0x78]
    rcx = v5632;

    // 0x141ea784a: add rcx, rax
    rcx = t128;

    // 0x141ea7852: add rcx, rdx
    rcx = v10056;

    // 0x141ea7874: mov rax, qword ptr [rbp - 0x88]
    rax = v3077;

    // 0x141ea787e: add rdi, qword ptr [rbp - 0x58]
    rdi = t129;

    // 0x141ea7882: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v7077;

    // 0x141ea7889: imul rdi, rbx
    rdi = t130;

    // 0x141ea788d: sub rax, rdi
    rax = t131;

    // 0x141ea789a: add r8, rax
    r8 = t132;

    // 0x141ea789d: add r8, qword ptr [rbp - 0xb8]
    r8 = t133;

    // 0x141ea78a4: mov r11, qword ptr [rbp - 0x98]
    r11 = v7818;

    // 0x141ea78b9: mov rax, qword ptr [rbp - 0x80]
    rax = v3090;

    // 0x141ea78bd: mov rdx, rax
    rdx = v10156;

    // 0x141ea78c0: xor rdx, r9
    rdx = v10154;

    // 0x141ea78c7: mov rsi, rdx
    rsi = v10167;

    // 0x141ea78ce: mov r14, rdx
    r14 = v10167;

    // 0x141ea78e0: or r11, rbx
    r11 = v10116;

    // 0x141ea78e3: mov r12, rax
    r12 = v10156;

    // 0x141ea78f0: xor rax, rbx
    rax = v10211;

    // 0x141ea78f7: mov rsi, rax
    rsi = v10220;

    // 0x141ea78fe: mov r13, rax
    r13 = v10220;

    // 0x141ea7952: imul r15, r11
    r15 = t134;

    // 0x141ea7960: add rsi, r15
    rsi = t135;

    // 0x141ea7963: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7987;

    // 0x141ea796a: imul rsi, rdx
    rsi = v10323;

    // 0x141ea796e: or rdx, qword ptr [rbp - 0x18]
    rdx = v10331;

    // 0x141ea7972: or rdx, r11
    rdx = t136;

    // 0x141ea7975: imul rdx, r12
    rdx = t137;

    // 0x141ea7979: lea r14, [r10 + rdx]
    r14 = t138;

    // 0x141ea797d: sub rax, r14
    rax = t139;

    // 0x141ea798a: add r13, rax
    r13 = t140;

    // 0x141ea7992: mov rax, qword ptr [rbp - 0x108]
    rax = v3148;

    // 0x141ea7999: sub rax, r13
    rax = v10379;

    // 0x141ea799f: sub rax, rdx
    rax = t141;

    // 0x141ea79a2: add rax, rcx
    rax = t142;

    // 0x141ea79a5: sub r12, r13
    r12 = v10307;

    // 0x141ea79a8: sub r12, rdx
    r12 = t143;

    // 0x141ea79ab: add r13, r14
    r13 = v10355;

    // 0x141ea79ae: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8787;

    // 0x141ea79b2: imul rax, rdx
    rax = v10405;

    // 0x141ea79b6: sub r12, rax
    r12 = t144;

    // 0x141ea79b9: add r13, rax
    r13 = t145;

    // 0x141ea79c6: add rax, r13
    rax = t146;

    // 0x141ea79c9: mov r13, qword ptr [rbp - 0x38]
    r13 = v9070;

    // 0x141ea79d1: add rax, r12
    rax = v10461;

    // 0x141ea79d4: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x141ea79e3: mov rax, qword ptr [rbp - 0x150]
    rax = v3103;

    // 0x141ea79ea: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3899;

    // 0x141ea79f1: sub rax, rcx
    rax = v10496;

    // 0x141ea79f4: mov r9, qword ptr [rbp - 0x40]
    r9 = v9550;

    // 0x141ea79fc: add rax, rcx
    rax = v10498;

    // 0x141ea7a07: mov rax, qword ptr [rbp - 0xf0]
    rax = v3116;

    // 0x141ea7a0e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9990;

    // 0x141ea7a12: sub rax, rcx
    rax = t147;

    // 0x141ea7a19: add rax, rcx
    rax = v10535;

    // 0x141ea7a24: mov rax, qword ptr [rbp - 0x110]
    rax = v3129;

    // 0x141ea7a2b: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5467;

    // 0x141ea7a32: sub rax, rcx
    rax = v10568;

    // 0x141ea7a39: add rax, rcx
    rax = v10570;

    // 0x141ea7a44: mov rax, qword ptr [rbp - 0x118]
    rax = v2907;

    // 0x141ea7a4b: add rax, qword ptr [rbp - 0x70]
    rax = v10603;

    // 0x141ea7a4f: mov rcx, qword ptr [rbp - 0x158]
    rcx = v2993;

    // 0x141ea7a56: mov r9, qword ptr [rbp - 0x48]
    r9 = v9289;

    // 0x141ea7a5e: sub rax, r9
    rax = v10605;

    // 0x141ea7a61: sub rcx, r9
    rcx = v10613;

    // 0x141ea7a64: add r9, qword ptr [rbp - 0x78]
    r9 = v5632;

    // 0x141ea7a68: imul rax, rdx
    rax = v10621;

    // 0x141ea7a6c: sub rcx, rax
    rcx = t148;

    // 0x141ea7a76: add r9, rcx
    r9 = v10665;

    // 0x141ea7a8b: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v7552;

    // 0x141ea7a92: mov r9, rbx
    r9 = v10690;

    // 0x141ea7a95: xor r9, rdx
    r9 = v10688;

    // 0x141ea7a9c: mov rax, r9
    rax = v10701;

    // 0x141ea7aa3: mov r10, r9
    r10 = v10701;

    // 0x141ea7aa6: mov r14b, byte ptr [rbp - 0xc0]
    r14 = t149;

    // 0x141ea7aad: mov ecx, r14d
    rcx = t150;

    // 0x141ea7ac9: mov rcx, rbx
    rcx = v10690;

    // 0x141ea7acc: xor rcx, rdx
    rcx = v10748;

    // 0x141ea7ad3: mov rax, rcx
    rax = v10759;

    // 0x141ea7ada: mov r9, rcx
    r9 = v10759;

    // 0x141ea7add: mov rbx, rcx
    rbx = v10759;

    // 0x141ea7ae0: mov ecx, r14d
    rcx = t151;

    // 0x141ea7b0f: imul rcx, r11
    rcx = t152;

    // 0x141ea7b13: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3012;

    // 0x141ea7b1a: mov rax, qword ptr [rbp - 0xa0]
    rax = v8314;

    // 0x141ea7b24: sub rax, rcx
    rax = t153;

    // 0x141ea7b27: mov r9, rax
    r9 = v10848;

    // 0x141ea7b34: add rax, r9
    rax = t154;

    // 0x141ea7b37: mov r10, qword ptr [rbp - 0x18]
    r10 = v8283;

    // 0x141ea7b3f: add rax, rcx
    rax = v10832;

    // 0x141ea7b4c: add rcx, rax
    rcx = t155;

    // 0x141ea7b4f: neg rax
    rax = t156;

    // 0x141ea7b52: mov r9, qword ptr [rbp - 0x20]
    r9 = v8408;

    // 0x141ea7b5a: add rcx, rax
    rcx = v10884;

    // 0x141ea7b65: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8437;

    // 0x141ea7b6c: sub rcx, rdi
    rcx = t157;

    // 0x141ea7b6f: sub rcx, r8
    rcx = v10927;

    // 0x141ea7b7c: add rcx, rax
    rcx = t158;

    // 0x141ea7b7f: add rdi, rdx
    rdi = t159;

    // 0x141ea7b82: add rdi, r8
    rdi = v10953;

    // 0x141ea7b8f: add rax, rdi
    rax = t160;

    // 0x141ea7b96: add rax, rcx
    rax = v10971;

    // 0x141ea7bab: imul rax, r11
    rax = t161;

    // 0x141ea7baf: sub r15, rsi
    r15 = t162;

    // 0x141ea7bbc: add rcx, r15
    rcx = t163;

    // 0x141ea7bc3: sub r15, rcx
    r15 = v11008;

    // 0x141ea7bca: sub r15, r9
    r15 = v11030;

    // 0x141ea7bd7: add rdx, r15
    rdx = t164;

    // 0x141ea7bda: imul rdx, qword ptr [rbp - 0x10]
    rdx = v11052;

    // 0x141ea7bdf: sub r15, rdx
    r15 = t165;

    // 0x141ea7bec: add rdi, r15
    rdi = t166;

    // 0x141ea7bf3: add rax, qword ptr [rbp - 0x88]
    rax = t167;

    // 0x141ea7bfa: add rax, rsi
    rax = t168;

    // 0x141ea7bfd: add rax, rcx
    rax = v11094;

    // 0x141ea7c00: add rax, r9
    rax = v11102;

    // 0x141ea7c03: add rax, rdx
    rax = t169;

    // 0x141ea7c06: add rax, rdi
    rax = v11118;

    // 0x141ea7c13: add rcx, rax
    rcx = t170;

    // 0x141ea7c16: add rcx, qword ptr [rbp - 0x28]
    rcx = t171;

    // 0x141ea7c21: pop rbp
    rbp = v2057;

    // 0x1403fbcf7: mov rsp, r12
    rsp = v10483;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9858;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9871;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9580;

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
    r9 = v10068;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10475;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10514;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10549;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10584;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10669;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11184;

    // 0x14014ff7b: mov rax, rcx
    rax = v11178;

    // 0x14014ff88: mov r10, rsi
    r10 = v11312;

    // 0x14014ff8b: imul r10, r8
    r10 = t172;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11320;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t173;

    // 0x14014ff96: mov rcx, r10
    rcx = v11320;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t174;

    // 0x14014ff9d: shr rbx, cl
    rbx = t175;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11234;

    // 0x14014ffa3: xor rbx, r10
    rbx = t176;

    // 0x14014ffa6: imul rbx, r8
    rbx = t177;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t178;

    // 0x14014ffb1: or rax, r9
    rax = v11208;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t179;

    // 0x14014ffc9: neg rcx
    rcx = t180;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t181;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t182;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t183;

    // 0x14014fff8: imul rdx, rbx
    rdx = t184;

    // 0x140150003: sub r9, rdx
    r9 = t185;

    // 0x140150006: mov rdx, rax
    rdx = v11376;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t186;
    *(uint8_t*)0x7fff001fee4e = t187;
    *(uint8_t*)0x7fff001fee4d = t188;
    *(uint8_t*)0x7fff001fee4c = t189;
    *(uint8_t*)0x7fff001fee4b = t190;
    *(uint8_t*)0x7fff001fee4a = t191;
    *(uint8_t*)0x7fff001fee49 = t192;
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
    *(uint8_t*)0x7fff001fee77 = t193;
    *(uint8_t*)0x7fff001fee76 = t194;
    *(uint8_t*)0x7fff001fee75 = t195;
    *(uint8_t*)0x7fff001fee74 = t196;
    *(uint8_t*)0x7fff001fee73 = t197;
    *(uint8_t*)0x7fff001fee72 = t198;
    *(uint8_t*)0x7fff001fee71 = t199;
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
    *(uint8_t*)0x7fff001fee97 = t200;
    *(uint8_t*)0x7fff001fee96 = t201;
    *(uint8_t*)0x7fff001fee95 = t202;
    *(uint8_t*)0x7fff001fee94 = t203;
    *(uint8_t*)0x7fff001fee93 = t204;
    *(uint8_t*)0x7fff001fee92 = t205;
    *(uint8_t*)0x7fff001fee91 = t206;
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
    *(uint8_t*)0x7fff001feecf = t207;
    *(uint8_t*)0x7fff001feece = t208;
    *(uint8_t*)0x7fff001feecd = t209;
    *(uint8_t*)0x7fff001feecc = t210;
    *(uint8_t*)0x7fff001feecb = t211;
    *(uint8_t*)0x7fff001feeca = t212;
    *(uint8_t*)0x7fff001feec9 = t213;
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
    *(uint8_t*)0x7fff001fee27 = t214;
    *(uint8_t*)0x7fff001fee26 = t215;
    *(uint8_t*)0x7fff001fee25 = t216;
    *(uint8_t*)0x7fff001fee24 = t217;
    *(uint8_t*)0x7fff001fee23 = t218;
    *(uint8_t*)0x7fff001fee22 = t219;
    *(uint8_t*)0x7fff001fee21 = t220;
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
    *(uint8_t*)0x7fff001fef2f = t221;
    *(uint8_t*)0x7fff001fef2e = t222;
    *(uint8_t*)0x7fff001fef2d = t223;
    *(uint8_t*)0x7fff001fef2c = t224;
    *(uint8_t*)0x7fff001fef2b = t225;
    *(uint8_t*)0x7fff001fef2a = t226;
    *(uint8_t*)0x7fff001fef29 = t227;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t228;
    *(uint8_t*)0x7fff001fef3e = t229;
    *(uint8_t*)0x7fff001fef3d = t230;
    *(uint8_t*)0x7fff001fef3c = t231;
    *(uint8_t*)0x7fff001fef3b = t232;
    *(uint8_t*)0x7fff001fef3a = t233;
    *(uint8_t*)0x7fff001fef39 = t234;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t235;
    *(uint8_t*)0x7fff001fef46 = t236;
    *(uint8_t*)0x7fff001fef45 = t237;
    *(uint8_t*)0x7fff001fef44 = t238;
    *(uint8_t*)0x7fff001fef43 = t239;
    *(uint8_t*)0x7fff001fef42 = t240;
    *(uint8_t*)0x7fff001fef41 = t241;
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
    *(uint8_t*)0x7fff001fef67 = t242;
    *(uint8_t*)0x7fff001fef66 = t243;
    *(uint8_t*)0x7fff001fef65 = t244;
    *(uint8_t*)0x7fff001fef64 = t245;
    *(uint8_t*)0x7fff001fef63 = t246;
    *(uint8_t*)0x7fff001fef62 = t247;
    *(uint8_t*)0x7fff001fef61 = t248;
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
    *(uint8_t*)0x7fff001fef97 = t249;
    *(uint8_t*)0x7fff001fef96 = t250;
    *(uint8_t*)0x7fff001fef95 = t251;
    *(uint8_t*)0x7fff001fef94 = t252;
    *(uint8_t*)0x7fff001fef93 = t253;
    *(uint8_t*)0x7fff001fef92 = t254;
    *(uint8_t*)0x7fff001fef91 = t255;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t256;
    *(uint8_t*)0x7fff001fef9e = t257;
    *(uint8_t*)0x7fff001fef9d = t258;
    *(uint8_t*)0x7fff001fef9c = t259;
    *(uint8_t*)0x7fff001fef9b = t260;
    *(uint8_t*)0x7fff001fef9a = t261;
    *(uint8_t*)0x7fff001fef99 = t262;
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
    *(uint8_t*)0x7fff001fefb7 = t263;
    *(uint8_t*)0x7fff001fefb6 = t264;
    *(uint8_t*)0x7fff001fefb5 = t265;
    *(uint8_t*)0x7fff001fefb4 = t266;
    *(uint8_t*)0x7fff001fefb3 = t267;
    *(uint8_t*)0x7fff001fefb2 = t268;
    *(uint8_t*)0x7fff001fefb1 = t269;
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

    // 0x1403d599d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a8a8bf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a8a8d0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ea61d0: push rbp
    *(uint8_t*)0x7fff001fee37 = t242;
    *(uint8_t*)0x7fff001fee36 = t243;
    *(uint8_t*)0x7fff001fee35 = t244;
    *(uint8_t*)0x7fff001fee34 = t245;
    *(uint8_t*)0x7fff001fee33 = t246;
    *(uint8_t*)0x7fff001fee32 = t247;
    *(uint8_t*)0x7fff001fee31 = t248;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ea61e3: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x141ea61f9: cmp r10, rax
    *(bytes<0>*)<sym> = 0x24731f399ce765cb;

    // 0x141ea61fc: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141ea620d: cmp r10, rax
    *(bytes<0>*)<sym> = 0x24731f399ce765cc;

    // 0x141ea6252: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v2887;

    // 0x141ea626e: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t270;
    *(uint8_t*)0x7fff001fed3e = t271;
    *(uint8_t*)0x7fff001fed3d = t272;
    *(uint8_t*)0x7fff001fed3c = t273;
    *(uint8_t*)0x7fff001fed3b = t274;
    *(uint8_t*)0x7fff001fed3a = t275;
    *(uint8_t*)0x7fff001fed39 = t276;
    *(uint64_t*)0x7fff001fed38 = v2917;

    // 0x141ea6278: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x86;
    *(uint8_t*)0x7fff001fed1e = 0x9;
    *(uint8_t*)0x7fff001fed1d = 0x30;
    *(uint8_t*)0x7fff001fed1c = 0x56;
    *(uint8_t*)0x7fff001fed1b = 0x8;
    *(uint8_t*)0x7fff001fed1a = 0xd6;
    *(uint8_t*)0x7fff001fed19 = 0x45;
    *(uint64_t*)0x7fff001fed18 = v2907;

    // 0x141ea6295: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2869;

    // 0x141ea62b1: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t277;
    *(uint8_t*)0x7fff001fecde = t278;
    *(uint8_t*)0x7fff001fecdd = t279;
    *(uint8_t*)0x7fff001fecdc = t280;
    *(uint8_t*)0x7fff001fecdb = t281;
    *(uint8_t*)0x7fff001fecda = t282;
    *(uint8_t*)0x7fff001fecd9 = t283;
    *(uint64_t*)0x7fff001fecd8 = v2993;

    // 0x141ea62bc: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x53;
    *(uint8_t*)0x7fff001fed16 = 0x1d;
    *(uint8_t*)0x7fff001fed15 = 0xfd;
    *(uint8_t*)0x7fff001fed14 = 0x18;
    *(uint8_t*)0x7fff001fed13 = 0x65;
    *(uint8_t*)0x7fff001fed12 = 0xf0;
    *(uint8_t*)0x7fff001fed11 = 0x62;
    *(uint64_t*)0x7fff001fed10 = v3012;

    // 0x141ea62c8: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t284;
    *(uint8_t*)0x7fff001fede6 = t285;
    *(uint8_t*)0x7fff001fede5 = t286;
    *(uint8_t*)0x7fff001fede4 = t287;
    *(uint8_t*)0x7fff001fede3 = t288;
    *(uint8_t*)0x7fff001fede2 = t289;
    *(uint8_t*)0x7fff001fede1 = t290;
    *(uint64_t*)0x7fff001fede0 = v3025;

    // 0x141ea62d1: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t291;
    *(uint8_t*)0x7fff001fecfe = t292;
    *(uint8_t*)0x7fff001fecfd = t293;
    *(uint8_t*)0x7fff001fecfc = t294;
    *(uint8_t*)0x7fff001fecfb = t295;
    *(uint8_t*)0x7fff001fecfa = t296;
    *(uint8_t*)0x7fff001fecf9 = t297;
    *(uint64_t*)0x7fff001fecf8 = v3038;

    // 0x141ea62dd: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v3051;

    // 0x141ea62e9: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t298;
    *(uint8_t*)0x7fff001fedce = t299;
    *(uint8_t*)0x7fff001fedcd = t300;
    *(uint8_t*)0x7fff001fedcc = t301;
    *(uint8_t*)0x7fff001fedcb = t302;
    *(uint8_t*)0x7fff001fedca = t303;
    *(uint8_t*)0x7fff001fedc9 = t304;
    *(uint64_t*)0x7fff001fedc8 = v3064;

    // 0x141ea62f5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3077;

    // 0x141ea6304: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3090;

    // 0x141ea6310: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t305;
    *(uint8_t*)0x7fff001fece6 = t306;
    *(uint8_t*)0x7fff001fece5 = t307;
    *(uint8_t*)0x7fff001fece4 = t308;
    *(uint8_t*)0x7fff001fece3 = t309;
    *(uint8_t*)0x7fff001fece2 = t310;
    *(uint8_t*)0x7fff001fece1 = t311;
    *(uint64_t*)0x7fff001fece0 = v3103;

    // 0x141ea631f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t312;
    *(uint8_t*)0x7fff001fed46 = t313;
    *(uint8_t*)0x7fff001fed45 = t314;
    *(uint8_t*)0x7fff001fed44 = t315;
    *(uint8_t*)0x7fff001fed43 = t316;
    *(uint8_t*)0x7fff001fed42 = t317;
    *(uint8_t*)0x7fff001fed41 = t318;
    *(uint64_t*)0x7fff001fed40 = v3116;

    // 0x141ea632e: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t319;
    *(uint8_t*)0x7fff001fed26 = t320;
    *(uint8_t*)0x7fff001fed25 = t321;
    *(uint8_t*)0x7fff001fed24 = t322;
    *(uint8_t*)0x7fff001fed23 = t323;
    *(uint8_t*)0x7fff001fed22 = t324;
    *(uint8_t*)0x7fff001fed21 = t325;
    *(uint64_t*)0x7fff001fed20 = v3129;

    // 0x141ea634a: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141ea6359: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x141ea6366: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3148;

    // 0x141ea6374: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3205;

    // 0x141ea637a: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x141ea637f: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ea6397: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3274;

    // 0x141ea639b: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ea63e2: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2838;

    // 0x141ea63ee: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3394;

    // 0x141ea642b: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ea6432: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ea646b: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0xd4;
    *(uint8_t*)0x7fff001fee06 = 0xf3;
    *(uint8_t*)0x7fff001fee05 = 0x6b;
    *(uint8_t*)0x7fff001fee04 = 0x87;
    *(uint8_t*)0x7fff001fee03 = 0x42;
    *(uint8_t*)0x7fff001fee02 = 0x5c;
    *(uint8_t*)0x7fff001fee01 = 0x24;
    *(uint64_t*)0x7fff001fee00 = v3352;

    // 0x141ea647d: test esi, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ea648a: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ea6498: test eax, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ea64a2: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ea64f0: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3;
    *(uint64_t*)0x7fff001fedd0 = v3809;

    // 0x141ea653d: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ea6546: cmp dx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ea6579: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3899;

    // 0x141ea658e: test edi, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ea659b: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ea65a5: cmp r9w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ea65b0: test ecx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ea665a: cmp bx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ea6665: mov dword ptr [r12 + r14], r15d
    *(uint8_t*)0x7fff001ff0bb = 0xf;
    *(uint8_t*)0x7fff001ff0ba = 0xa0;
    *(uint8_t*)0x7fff001ff0b9 = 0xd7;
    *(uint8_t*)0x7fff001ff0b8 = 0xf4;
    *(uint32_t*)0x7fff001ff0b8 = 0xfa0d7f4;

    // 0x141ea666c: cmp r10w, ax
    *(bytes<0>*)<sym> = 0xe3e;

    // 0x141ea66a8: cmp r10w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ea66b3: mov dword ptr [r10 + r15], r8d
    *(uint8_t*)0x7fff001ff0bf = 0x23;
    *(uint8_t*)0x7fff001ff0be = 0x60;
    *(uint8_t*)0x7fff001ff0bd = 0x7d;
    *(uint8_t*)0x7fff001ff0bc = 0x3a;
    *(uint32_t*)0x7fff001ff0bc = 0x23607d3a;

    // 0x141ea66bc: cmp di, si
    *(bytes<0>*)<sym> = 0x864;

    // 0x141ea6720: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v4613;

    // 0x141ea6736: mov dword ptr [rbp - 0xd8], ecx
    *(uint32_t*)0x7fff001fed58 = 0x8454caea;

    // 0x141ea6740: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v4652;

    // 0x141ea675d: cmp r13d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x400;

    // 0x141ea6768: mov dword ptr [r9 + r15], eax
    *(uint8_t*)0x7fff001ff0c3 = 0xda;
    *(uint8_t*)0x7fff001ff0c2 = 0x86;
    *(uint8_t*)0x7fff001ff0c1 = 0x4e;
    *(uint8_t*)0x7fff001ff0c0 = 0x3e;
    *(uint32_t*)0x7fff001ff0c0 = 0xda864e3e;

    // 0x141ea6777: cmp eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ea67cc: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4823;

    // 0x141ea67e7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x72e60ca9211e67e1;

    // 0x141ea67fb: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x72e60ca9211e67e2;

    // 0x141ea6802: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4878;

    // 0x141ea686b: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v5001;

    // 0x141ea68c6: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5109;

    // 0x141ea6949: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v5192;

    // 0x141ea6966: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v5307;

    // 0x141ea6971: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x7a;
    *(uint8_t*)0x7fff001fed76 = 0x21;
    *(uint8_t*)0x7fff001fed75 = 0x30;
    *(uint8_t*)0x7fff001fed74 = 0x86;
    *(uint8_t*)0x7fff001fed73 = 0x29;
    *(uint8_t*)0x7fff001fed72 = 0x3a;
    *(uint8_t*)0x7fff001fed71 = 0x42;
    *(uint64_t*)0x7fff001fed70 = v5320;

    // 0x141ea69e4: mov dword ptr [rcx + r14], edi
    *(uint8_t*)0x7fff001ff0c7 = 0x84;
    *(uint8_t*)0x7fff001ff0c6 = 0x54;
    *(uint8_t*)0x7fff001ff0c5 = 0xca;
    *(uint8_t*)0x7fff001ff0c4 = 0xea;
    *(uint32_t*)0x7fff001ff0c4 = 0x8454caea;

    // 0x141ea69fc: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x810637862a981727;

    // 0x141ea6a0a: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5467;

    // 0x141ea6a16: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5480;

    // 0x141ea6a25: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5495;

    // 0x141ea6a3d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5512;

    // 0x141ea6a4c: mov qword ptr [rcx + rax], r15
    *(uint64_t*)0x7fff001fed08 = v5382;

    // 0x141ea6aa3: mov qword ptr [rsi + rax], rcx
    *(uint64_t*)0x7fff001fed08 = v5575;

    // 0x141ea6af0: mov qword ptr [rsi + rax], rdi
    *(uint64_t*)0x7fff001fed08 = v5632;

    // 0x141ea6af4: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x79;
    *(uint8_t*)0x7fff001fedbe = 0xf6;
    *(uint8_t*)0x7fff001fedbd = 0xcf;
    *(uint8_t*)0x7fff001fedbc = 0xa9;
    *(uint8_t*)0x7fff001fedbb = 0xf7;
    *(uint8_t*)0x7fff001fedba = 0x29;
    *(uint8_t*)0x7fff001fedb9 = 0xba;
    *(uint64_t*)0x7fff001fedb8 = v5632;

    // 0x141ea6b37: mov qword ptr [rsi + rax], rdi
    *(uint64_t*)0x7fff001fed08 = v5632;

    // 0x141ea6b7a: mov qword ptr [rsi + rax], rdx
    *(uint64_t*)0x7fff001fed08 = v5565;

    // 0x141ea6bdd: mov qword ptr [rax + rdx], rsi
    *(uint64_t*)0x7fff001fed08 = v5985;

    // 0x141ea6c20: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fed08 = v5667;

    // 0x141ea6c94: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v6222;

    // 0x141ea6cbb: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v6262;

    // 0x141ea6cf7: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v6342;

    // 0x141ea6d26: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6184;

    // 0x141ea6d3a: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v6435;

    // 0x141ea6d91: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v6534;

    // 0x141ea6df1: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6633;

    // 0x141ea6e25: mov ecx, esi
    *(bytes<0>*)<sym> = t326;

    // 0x141ea6e58: mov ecx, esi
    *(bytes<0>*)<sym> = t327;

    // 0x141ea6e84: mov ecx, esi
    *(bytes<0>*)<sym> = t328;

    // 0x141ea6ebb: mov ecx, esi
    *(bytes<0>*)<sym> = t329;

    // 0x141ea6ee8: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x75;
    *(uint8_t*)0x7fff001feda6 = 0xfc;
    *(uint8_t*)0x7fff001feda5 = 0xef;
    *(uint8_t*)0x7fff001feda4 = 0x76;
    *(uint8_t*)0x7fff001feda3 = 0x13;
    *(uint8_t*)0x7fff001feda2 = 0x6;
    *(uint8_t*)0x7fff001feda1 = 0x3a;
    *(uint64_t*)0x7fff001feda0 = v6927;

    // 0x141ea6ef2: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t330;
    *(uint8_t*)0x7fff001fedde = t331;
    *(uint8_t*)0x7fff001feddd = t332;
    *(uint8_t*)0x7fff001feddc = t333;
    *(uint8_t*)0x7fff001feddb = t334;
    *(uint8_t*)0x7fff001fedda = t335;
    *(uint8_t*)0x7fff001fedd9 = t336;
    *(uint64_t*)0x7fff001fedd8 = v6942;

    // 0x141ea6f30: mov ecx, r15d
    *(bytes<0>*)<sym> = t337;

    // 0x141ea6f40: mov qword ptr [rcx + r13], r14
    *(uint64_t*)0x7fff001fed08 = v5760;

    // 0x141ea6f58: cmp r12, rax
    *(bytes<0>*)<sym> = t338;

    // 0x141ea6f63: and eax, edi
    *(bytes<0>*)<sym> = t339;

    // 0x141ea6f65: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t340;
    *(uint8_t*)0x7fff001fed66 = t341;
    *(uint8_t*)0x7fff001fed65 = t342;
    *(uint8_t*)0x7fff001fed64 = t343;
    *(uint8_t*)0x7fff001fed63 = t344;
    *(uint8_t*)0x7fff001fed62 = t345;
    *(uint8_t*)0x7fff001fed61 = t346;
    *(uint64_t*)0x7fff001fed60 = v7077;

    // 0x141ea6fa6: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ea6fb2: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ea6fde: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ea6ff3: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ea6ffa: test r13d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ea706e: mov qword ptr [rcx + rdx], rsi
    *(uint64_t*)0x7fff001fed08 = v7433;

    // 0x141ea70af: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x93;
    *(uint8_t*)0x7fff001fed7e = 0x9a;
    *(uint8_t*)0x7fff001fed7d = 0x3a;
    *(uint8_t*)0x7fff001fed7c = 0x9f;
    *(uint8_t*)0x7fff001fed7b = 0x29;
    *(uint8_t*)0x7fff001fed7a = 0x9f;
    *(uint8_t*)0x7fff001fed79 = 0xf;
    *(uint64_t*)0x7fff001fed78 = v7514;

    // 0x141ea7116: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7552;

    // 0x141ea719e: mov qword ptr [rcx + rsi], rax
    *(uint64_t*)0x7fff001fed08 = v7771;

    // 0x141ea71b6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7b8abc819dab4175;

    // 0x141ea71c6: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7818;

    // 0x141ea7256: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7987;

    // 0x141ea7270: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc9465db17ecb5620;

    // 0x141ea72b3: mov qword ptr [rcx + r8], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7840;

    // 0x141ea72d0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x48caf7c2c2115d46;

    // 0x141ea7313: mov qword ptr [rsi + rax], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8185;

    // 0x141ea732b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc1055567dd08c20;

    // 0x141ea7366: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8283;

    // 0x141ea7374: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0xc8;
    *(uint8_t*)0x7fff001fed96 = 0x19;
    *(uint8_t*)0x7fff001fed95 = 0x79;
    *(uint8_t*)0x7fff001fed94 = 0xe8;
    *(uint8_t*)0x7fff001fed93 = 0x9a;
    *(uint8_t*)0x7fff001fed92 = 0x69;
    *(uint8_t*)0x7fff001fed91 = 0xaf;
    *(uint64_t*)0x7fff001fed90 = v8314;

    // 0x141ea73c4: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8408;

    // 0x141ea73d6: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0xb0;
    *(uint8_t*)0x7fff001fed86 = 0x28;
    *(uint8_t*)0x7fff001fed85 = 0x7d;
    *(uint8_t*)0x7fff001fed84 = 0x20;
    *(uint8_t*)0x7fff001fed83 = 0x89;
    *(uint8_t*)0x7fff001fed82 = 0x97;
    *(uint8_t*)0x7fff001fed81 = 0xde;
    *(uint64_t*)0x7fff001fed80 = v8437;

    // 0x141ea73e7: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = t347;
    *(uint8_t*)0x7fff001fed06 = t348;
    *(uint8_t*)0x7fff001fed05 = t349;
    *(uint8_t*)0x7fff001fed04 = t350;
    *(uint8_t*)0x7fff001fed03 = t351;
    *(uint8_t*)0x7fff001fed02 = t352;
    *(uint8_t*)0x7fff001fed01 = t353;
    *(uint64_t*)0x7fff001fed00 = v8000;

    // 0x141ea7409: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t354;
    *(uint8_t*)0x7fff001fedee = t355;
    *(uint8_t*)0x7fff001feded = t356;
    *(uint8_t*)0x7fff001fedec = t357;
    *(uint8_t*)0x7fff001fedeb = t358;
    *(uint8_t*)0x7fff001fedea = t359;
    *(uint8_t*)0x7fff001fede9 = t360;
    *(uint64_t*)0x7fff001fede8 = v8510;

    // 0x141ea74f7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8787;

    // 0x141ea7547: cmp r10, rax
    *(bytes<0>*)<sym> = 0xaf6cd866a1fe52db;

    // 0x141ea75d1: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t361;
    *(uint8_t*)0x7fff001fee0e = t362;
    *(uint8_t*)0x7fff001fee0d = t363;
    *(uint8_t*)0x7fff001fee0c = t364;
    *(uint8_t*)0x7fff001fee0b = t365;
    *(uint8_t*)0x7fff001fee0a = t366;
    *(uint8_t*)0x7fff001fee09 = t367;
    *(uint64_t*)0x7fff001fee08 = v9072;

    // 0x141ea75e7: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ea75ff: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ea768e: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v9349;

    // 0x141ea76b9: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9289;

    // 0x141ea76eb: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9070;

    // 0x141ea76f6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t368;
    *(uint8_t*)0x7fff001fedce = t369;
    *(uint8_t*)0x7fff001fedcd = t370;
    *(uint8_t*)0x7fff001fedcc = t371;
    *(uint8_t*)0x7fff001fedcb = t372;
    *(uint8_t*)0x7fff001fedca = t373;
    *(uint8_t*)0x7fff001fedc9 = t374;
    *(uint64_t*)0x7fff001fedc8 = v9501;

    // 0x141ea7719: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9550;

    // 0x141ea7731: or ecx, r12d
    *(bytes<0>*)<sym> = t375;

    // 0x141ea7734: lea ebx, [r10 + r12]
    *(bytes<0>*)<sym> = t375;

    // 0x141ea7751: and eax, esi
    *(bytes<0>*)<sym> = t376;

    // 0x141ea7769: lea r14d, [rdi + r11]
    *(bytes<0>*)<sym> = t377;

    // 0x141ea776d: or edi, r11d
    *(bytes<0>*)<sym> = t377;

    // 0x141ea7773: cmp edx, eax
    *(bytes<0>*)<sym> = t378;

    // 0x141ea777c: cmp ebx, eax
    *(bytes<0>*)<sym> = t378;

    // 0x141ea7782: add r14d, r8d
    *(bytes<0>*)<sym> = t379;

    // 0x141ea7788: and eax, esi
    *(bytes<0>*)<sym> = t380;

    // 0x141ea778a: sub r14d, edi
    *(bytes<0>*)<sym> = t381;

    // 0x141ea778d: sub r14d, r9d
    *(bytes<0>*)<sym> = t382;

    // 0x141ea7790: and esi, r14d
    *(bytes<0>*)<sym> = t383;

    // 0x141ea77a8: cmp r15d, eax
    *(bytes<0>*)<sym> = t384;

    // 0x141ea77af: add r11d, r8d
    *(bytes<0>*)<sym> = t385;

    // 0x141ea77b2: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = t386;

    // 0x141ea77c3: cmp esi, eax
    *(bytes<0>*)<sym> = t387;

    // 0x141ea77d0: mov qword ptr [r11], rsi
    *(uint8_t*)0x7fff001fee47 = t388;
    *(uint8_t*)0x7fff001fee46 = t389;
    *(uint8_t*)0x7fff001fee45 = t390;
    *(uint8_t*)0x7fff001fee44 = t391;
    *(uint8_t*)0x7fff001fee43 = t392;
    *(uint8_t*)0x7fff001fee42 = t393;
    *(uint8_t*)0x7fff001fee41 = t394;
    *(uint64_t*)0x7fff001fee40 = v9845;

    // 0x141ea77d7: mov qword ptr [r11 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v9858;

    // 0x141ea77df: mov qword ptr [r11 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t395;
    *(uint8_t*)0x7fff001fee76 = t396;
    *(uint8_t*)0x7fff001fee75 = t397;
    *(uint8_t*)0x7fff001fee74 = t398;
    *(uint8_t*)0x7fff001fee73 = t399;
    *(uint8_t*)0x7fff001fee72 = t400;
    *(uint8_t*)0x7fff001fee71 = t401;
    *(uint64_t*)0x7fff001fee70 = v9871;

    // 0x141ea77e3: mov qword ptr [r11 + 0x48], r13
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v9580;

    // 0x141ea77ea: add edi, r9d
    *(bytes<0>*)<sym> = t402;

    // 0x141ea77ed: neg edi
    *(bytes<0>*)<sym> = t403;

    // 0x141ea77ef: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t404;

    // 0x141ea7818: movzx eax, r10b
    *(bytes<0>*)<sym> = t405;
    *(bytes<0>*)<sym> = t406;

    // 0x141ea7823: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t407;
    *(uint8_t*)0x7fff001fede6 = t408;
    *(uint8_t*)0x7fff001fede5 = t409;
    *(uint8_t*)0x7fff001fede4 = t410;
    *(uint8_t*)0x7fff001fede3 = t411;
    *(uint8_t*)0x7fff001fede2 = t412;
    *(uint8_t*)0x7fff001fede1 = t413;
    *(uint64_t*)0x7fff001fede0 = v9990;

    // 0x141ea7855: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t414;
    *(uint8_t*)0x7fff001fef2e = t415;
    *(uint8_t*)0x7fff001fef2d = t416;
    *(uint8_t*)0x7fff001fef2c = t417;
    *(uint8_t*)0x7fff001fef2b = t418;
    *(uint8_t*)0x7fff001fef2a = t419;
    *(uint8_t*)0x7fff001fef29 = t420;
    *(uint64_t*)0x7fff001fef28 = v10068;

    // 0x141ea79db: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t421;
    *(uint8_t*)0x7fff001fef36 = t422;
    *(uint8_t*)0x7fff001fef35 = t423;
    *(uint8_t*)0x7fff001fef34 = t424;
    *(uint8_t*)0x7fff001fef33 = t425;
    *(uint8_t*)0x7fff001fef32 = t426;
    *(uint8_t*)0x7fff001fef31 = t427;
    *(uint64_t*)0x7fff001fef30 = v10475;

    // 0x141ea79ff: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v10514;

    // 0x141ea7a1c: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t428;
    *(uint8_t*)0x7fff001fef96 = t429;
    *(uint8_t*)0x7fff001fef95 = t430;
    *(uint8_t*)0x7fff001fef94 = t431;
    *(uint8_t*)0x7fff001fef93 = t432;
    *(uint8_t*)0x7fff001fef92 = t433;
    *(uint8_t*)0x7fff001fef91 = t434;
    *(uint64_t*)0x7fff001fef90 = v10549;

    // 0x141ea7a3c: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v10584;

    // 0x141ea7a79: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10669;

    // 0x141ea7aad: mov ecx, r14d
    *(bytes<0>*)<sym> = t435;

    // 0x141ea7ae0: mov ecx, r14d
    *(bytes<0>*)<sym> = t435;

    // 0x141ea7b5d: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t436;
    *(uint8_t*)0x7fff001fefde = t437;
    *(uint8_t*)0x7fff001fefdd = t438;
    *(uint8_t*)0x7fff001fefdc = t439;
    *(uint8_t*)0x7fff001fefdb = t440;
    *(uint8_t*)0x7fff001fefda = t441;
    *(uint8_t*)0x7fff001fefd9 = t442;
    *(uint64_t*)0x7fff001fefd8 = v10906;

    // 0x141ea7b99: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t443;
    *(uint8_t*)0x7fff001fefe6 = t444;
    *(uint8_t*)0x7fff001fefe5 = t445;
    *(uint8_t*)0x7fff001fefe4 = t446;
    *(uint8_t*)0x7fff001fefe3 = t447;
    *(uint8_t*)0x7fff001fefe2 = t448;
    *(uint8_t*)0x7fff001fefe1 = t449;
    *(uint64_t*)0x7fff001fefe0 = v10983;

    // 0x1403fbcfa: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xbc;
    *(uint64_t*)0x7fff001fee38 = 0x1403fbcff;

    // 0x1403fbd07: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xbd;
    *(uint64_t*)0x7fff001feff8 = 0x1403fbd0b;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t450;
    *(uint8_t*)0x7fff001feff6 = t451;
    *(uint8_t*)0x7fff001feff5 = t452;
    *(uint8_t*)0x7fff001feff4 = t453;
    *(uint8_t*)0x7fff001feff3 = t454;
    *(uint8_t*)0x7fff001feff2 = t455;
    *(uint8_t*)0x7fff001feff1 = t456;
    *(uint64_t*)0x7fff001feff0 = v11190;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t457;
    *(uint8_t*)0x7fff001fefee = t458;
    *(uint8_t*)0x7fff001fefed = t459;
    *(uint8_t*)0x7fff001fefec = t460;
    *(uint8_t*)0x7fff001fefeb = t461;
    *(uint8_t*)0x7fff001fefea = t462;
    *(uint8_t*)0x7fff001fefe9 = t463;
    *(uint64_t*)0x7fff001fefe8 = v11198;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v11230;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t464;
    *(uint8_t*)0x7fff001fefde = t465;
    *(uint8_t*)0x7fff001fefdd = t466;
    *(uint8_t*)0x7fff001fefdc = t467;
    *(uint8_t*)0x7fff001fefdb = t468;
    *(uint8_t*)0x7fff001fefda = t469;
    *(uint8_t*)0x7fff001fefd9 = t470;
    *(uint64_t*)0x7fff001fefd8 = v11228;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;
```
