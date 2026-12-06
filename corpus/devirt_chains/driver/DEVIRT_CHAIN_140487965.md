# Devirtualized pseudocode — chain driver_140487965

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140487965` |
| seed | `0x3e2ad5623cd110d5` |
| insns_emulated | `4000` |
| expected_insns | `6561` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141a21d64` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3412 |
| raw mem_writes | 3846 |
| stmts after lifting | 7258 |
| constant-only writes before fold | 4101 |
| constant-only writes after fold  | 4101 |
| byte-stores coalesced | 371 |
| stmts killed by DCE | 3110 |
| CSE duplicate RHS avoided | 175 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x2f3ae1
   rcx = 0x0
   rdx = 0x2f3ae1
   r12 = 0x0
   r13 = 0x1500
   rsp = 0x7fff001fea00
   rip = 0x141a21d68
```

## CSE common sub-expressions

```
    t1 = (v3555 + v2057)
    t2 = (v5160 ^ v5158)
    t3 = (v5162 * v5158)
    t4 = (v5173 >> 0x3c)
    t5 = (v5184 >> 0x20)
    t6 = (v5186 >> (zext<64>(extract<7:0>(v5175)) & 0x3f))
    t7 = (v5193 ^ v5169)
    t8 = (v5210 * v5158)
    t9 = (v5223 ^ v5221)
   t10 = (v5225 * v5221)
   t11 = (v5236 >> 0x3c)
   t12 = (v5245 >> 0x20)
   t13 = (v5247 >> (zext<64>(extract<7:0>(v5238)) & 0x3f))
   t14 = (v5254 ^ v5232)
   t15 = (v5261 * v5221)
   t16 = (v5268 ^ v5217)
   t17 = (v5279 ^ v5272)
   t18 = (v5290 ^ v5288)
   t19 = (v5292 * v5288)
   t20 = (v5303 >> 0x3c)
   t21 = (v5312 >> 0x20)
   t22 = (v5314 >> (zext<64>(extract<7:0>(v5305)) & 0x3f))
   t23 = (v5321 ^ v5299)
   t24 = (v5328 * v5288)
   t25 = (v5335 ^ v5217)
   t26 = (v5346 ^ v5339)
   t27 = (v5348 | v5281)
   t28 = concat(extract<63:8>(v5281), ((v5412 == 1) ? 0x1 : 0x0))
   t29 = (v5418 ^ v5416)
   t30 = (v5420 * v5416)
   t31 = (v5431 >> 0x3c)
   t32 = (v5440 >> 0x20)
   t33 = (v5442 >> (zext<64>(extract<7:0>(v5433)) & 0x3f))
   t34 = concat(extract<63:8>(v5281), 0x0)
   t35 = (v5449 ^ v5427)
   t36 = (v5463 * v5416)
   t37 = (v5470 ^ v5217)
   t38 = concat(0x0, ((v5496 == 1) ? 0x1 : 0x0))
   t39 = (v5156 ^ v5500)
   t40 = (v5502 * v5500)
   t41 = (v5513 >> 0x3c)
   t42 = (v5522 >> 0x20)
   t43 = (v5524 >> (zext<64>(extract<7:0>(v5515)) & 0x3f))
   t44 = (v5531 ^ v5509)
   t45 = (v5547 * v5500)
   t46 = (v5554 ^ v5217)
   t47 = (v5576 - v4699)
   t48 = (v5610 + v5602)
   t49 = (v5881 - v6079)
   t50 = (v6138 - v6079)
   t51 = (v6140 - v6134)
   t52 = (v6158 + v6156)
   t53 = (v6079 + v6134)
   t54 = (v6126 - v6134)
   t55 = (v5883 - v6222)
   t56 = (v6237 + v6229)
   t57 = concat(extract<63:8>(v6229), 0x1)
   t58 = concat(extract<63:8>(v6156), 0x36)
   t59 = concat(extract<63:8>(v6229), 0x37)
   t60 = (v6249 + v6306)
   t61 = concat(extract<63:8>(v6210), 0x1)
   t62 = (v6978 * v6980)
   t63 = (v7004 * v6980)
   t64 = (v7120 - v7118)
   t65 = (v7130 + v7118)
   t66 = (v6690 + v5558)
   t67 = (v7263 - v7227)
   t68 = (v7303 + v7295)
   t69 = (v7583 - v7581)
   t70 = (v7610 + v7598)
   t71 = (v7625 + v7617)
   t72 = (v7678 + v7598)
   t73 = (v7693 + v7685)
   t74 = (v7556 - v7585)
   t75 = (v7984 + v7963)
   t76 = (v7991 - v7956)
   t77 = (v8018 + v7999)
   t78 = (v8446 + v8448)
   t79 = (v8450 + v7956)
   t80 = (v8486 - v8448)
   t81 = (v8509 + v8488)
   t82 = (v9018 - v9020)
   t83 = (v8509 + v9022)
   t84 = (v8479 + v9020)
   t85 = (v9065 + v9073)
   t86 = (v13574 * v13576)
   t87 = (v13582 + v13578)
   t88 = (v13601 + v13584)
   t89 = (v13603 - v13594)
   t90 = (v13584 + v9022)
   t91 = (v13619 - v13594)
   t92 = (v13635 + v7558)
   t93 = (v13637 + v13594)
   t94 = (v13655 * v13576)
   t95 = (v13662 + v13645)
   t96 = (v14450 + v14458)
   t97 = (v14450 + v9022)
   t98 = (v14441 + v7558)
   t99 = (v14492 + v14500)
  t100 = (v14458 - v14794)
  t101 = (v14804 + v14796)
  t102 = (v14818 ^ v14814)
  t103 = (v14820 * v14814)
  t104 = (v14831 >> 0x3c)
  t105 = (v14840 >> 0x20)
  t106 = (v14842 >> (zext<64>(extract<7:0>(v14833)) & 0x3f))
  t107 = (v14849 ^ v14827)
  t108 = (v14865 ^ v14863)
  t109 = (v14867 * v14863)
  t110 = (v14878 >> 0x3c)
  t111 = (v14887 >> 0x20)
  t112 = (v14889 >> (zext<64>(extract<7:0>(v14880)) & 0x3f))
  t113 = (v14856 * v14814)
  t114 = (v14896 ^ v14874)
  t115 = (v14907 * v14863)
  t116 = (v14903 ^ v14914)
  t117 = (v14927 ^ v14925)
  t118 = (v14929 * v14925)
  t119 = (v14940 >> 0x3c)
  t120 = (v14949 >> 0x20)
  t121 = (v14951 >> (zext<64>(extract<7:0>(v14942)) & 0x3f))
  t122 = (v14965 ^ v14918)
  t123 = (v14958 ^ v14936)
  t124 = (v14974 * v14925)
  t125 = (v14981 ^ v14914)
  t126 = (v14992 ^ v14985)
  t127 = (v14994 | v14967)
  t128 = (v15010 ^ v15008)
  t129 = (v15014 * v15008)
  t130 = (v15025 >> 0x3c)
  t131 = (v15034 >> 0x20)
  t132 = (v15036 >> (zext<64>(extract<7:0>(v15027)) & 0x3f))
  t133 = (v15043 ^ v15021)
  t134 = (v15050 * v15008)
  t135 = (v15057 ^ v14914)
  t136 = (v15068 ^ v15061)
  t137 = concat(0x0, ((v15082 == 1) ? 0x1 : 0x0))
  t138 = (v15077 | v15001)
  t139 = concat(extract<63:8>(v15086), ((v15091 == 0) ? 0x1 : 0x0))
  t140 = zext<?>(v15103)
  t141 = (v15104 * v14806)
  t142 = (v15114 + v7963)
  t143 = (v15121 - v14794)
  t144 = (v15129 - v15106)
  t145 = (v15145 + v15137)
  t146 = (v15106 + v8458)
  t147 = (v15178 - v15180)
  t148 = (v15182 + v15171)
  t149 = (v15198 + v15190)
  t150 = concat(0x0, ((v15220 == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v15224)
  t152 = (v15200 * v15234)
  t153 = (v13645 - v15180)
  t154 = (v15249 * v15234)
  t155 = (v15271 - v15243)
  t156 = (v15243 + v15180)
  t157 = (v15247 + v15257)
  t158 = (v15263 - v15257)
  t159 = (v15320 ^ v15318)
  t160 = (v15322 * v15318)
  t161 = (v15333 >> 0x3c)
  t162 = (v15342 >> 0x20)
  t163 = (v15344 >> (zext<64>(extract<7:0>(v15335)) & 0x3f))
  t164 = (v15351 ^ v15329)
  t165 = (v15365 * v15318)
  t166 = (v15407 ^ v14914)
  t167 = (v15490 + v15411)
  t168 = (v15492 * v15241)
  t169 = zext<?>(v15727)
  t170 = zext<?>(v15775)
  t171 = (v15833 + v15500)
  t172 = (v15856 - v15524)
  t173 = (v15866 + v15858)
  t174 = (v15876 * v15783)
  t175 = (v16258 + v15524)
  t176 = (v15524 + v16063)
  t177 = (v16251 - v16279)
  t178 = (v16337 + v16287)
  t179 = (v16434 - v16426)
  t180 = (v16436 + 0xb006)
  t181 = (v16724 - v16426)
  t182 = (v16742 + v16734)
  t183 = (v16819 - v16811)
  t184 = (v17152 - v16426)
  t185 = (v17186 - v16906)
  t186 = (v17202 + v17194)
  t187 = (v17212 + v16260)
  t188 = (v17230 + v16906)
  t189 = (v17301 * v17293)
  t190 = -(v17307)
  t191 = (v17317 * v15776)
  t192 = (v17307 + v17325)
  t193 = (v17325 + v17303)
  t194 = (v17293 - v17337)
  t195 = -(v17374)
  t196 = (v17429 + v17402)
  t197 = -(v17500)
  t198 = (v17510 + v17500)
  t199 = -(v17537)
  t200 = (v17547 + v17537)
  t201 = (v17872 ^ v17868)
  t202 = (v17874 * v17868)
  t203 = (v17885 >> 0x3c)
  t204 = (v17894 >> 0x20)
  t205 = (v17896 >> (zext<64>(extract<7:0>(v17887)) & 0x3f))
  t206 = (v17929 ^ v17927)
  t207 = (v17931 * v17927)
  t208 = (v17942 >> 0x3c)
  t209 = (v17938 >> 0x20)
  t210 = (v17953 >> (zext<64>(extract<7:0>(v17946)) & 0x3f))
  t211 = (v17903 ^ v17881)
  t212 = (v17967 * v17868)
  t213 = (v17960 ^ v17944)
  t214 = (v17978 * v17927)
  t215 = zext<?>(v17989)
  t216 = zext<?>(v17992)
  t217 = (v17985 ^ v17974)
  t218 = concat(extract<63:8>(v18007), (extract<7:0>(v17992) ^ 0xbd))
  t219 = concat(extract<63:8>(v18007), ((extract<7:0>(v17992) ^ 0xbd) + 0x81))
  t220 = zext<?>(v18026)
  t221 = zext<?>(v18029)
  t222 = zext<?>(v18037)
  t223 = concat(0x0, ((extract<7:0>(v17992) ^ 0xbd) + 0x81))
  t224 = zext<?>(v18059)
  t225 = concat(extract<63:8>(v18060), 0x0)
  t226 = concat(extract<63:8>(v18062), (((extract<7:0>(v17992) ^ 0xbd) + 0x81) & 0x1f))
  t227 = zext<?>(v18088)
  t228 = concat(extract<63:8>(v18089), (((extract<7:0>(v17992) ^ 0xbd) + 0x81) >> 0x5))
  t229 = concat(0x0, (((extract<7:0>(v17992) ^ 0xbd) + 0x81) >> 0x5))
  t230 = concat(0x0, ((((extract<7:0>(v17992) ^ 0xbd) + 0x81) >> 0x5) + zext<?>(v18116)))
  t231 = (v18178 ^ v18000)
  t232 = (v18187 + v18180)
  t233 = (v18197 ^ v18000)
  t234 = (v18206 + v18199)
  t235 = concat(extract<63:8>(v18216), (extract<7:0>(v17992) ^ 0x2e))
  t236 = concat(extract<63:8>(v18216), ((extract<7:0>(v17992) ^ 0x2e) - 0x1))
  t237 = zext<?>(v18234)
  t238 = zext<?>(v18239)
  t239 = concat(extract<63:8>(v18235), (((extract<7:0>(v17992) ^ 0x2e) - 0x1) | ((extract<7:0>(v17992) ^ 0xbd) + 0x81)))
  t240 = concat(extract<63:8>(v18240), (extract<7:0>((v18235 + v18018)) - (((extract<7:0>(v17992) ^ 0x2e) - 0x1) | ((extract<7:0>(v17992) ^ 0xbd) + 0x81))))
  t241 = concat(extract<63:8>(v18259), (extract<7:0>(v17992) ^ 0x1e))
  t242 = concat(extract<63:8>(v18259), ((extract<7:0>(v17992) ^ 0x1e) - 0x1))
  t243 = zext<?>(v18276)
  t244 = zext<?>(v18281)
  t245 = zext<?>(v18326)
  t246 = zext<?>(v18341)
  t247 = zext<?>(v18369)
  t248 = zext<?>(v18399)
  t249 = zext<?>(v18404)
  t250 = zext<?>(v18419)
  t251 = zext<?>(v18424)
  t252 = zext<?>(v18441)
  t253 = zext<?>(v18471)
  t254 = zext<?>(v18474)
  t255 = zext<?>(v18482)
  t256 = zext<?>(v18485)
  t257 = concat(extract<63:8>(v18237), (((extract<7:0>(v17992) ^ 0x2e) - 0x1) & 0x1f))
  t258 = concat(extract<63:8>(v18249), (extract<7:0>((v18235 + v18018)) & 0x1f))
  t259 = concat(extract<63:8>(v18216), (((extract<7:0>(v17992) ^ 0x2e) - 0x1) >> 0x5))
  t260 = concat(extract<63:8>(v18216), ((((extract<7:0>(v17992) ^ 0x2e) - 0x1) >> 0x5) + zext<?>(v18523)))
  t261 = zext<?>(v18537)
  t262 = concat(extract<63:8>(v18538), (((((extract<7:0>(v17992) ^ 0x2e) - 0x1) >> 0x5) + zext<?>(v18523)) | (((extract<7:0>(v17992) ^ 0xbd) + 0x81) >> 0x5)))
  t263 = concat(extract<63:8>(v18216), ((((((extract<7:0>(v17992) ^ 0x2e) - 0x1) >> 0x5) + zext<?>(v18523)) + (((extract<7:0>(v17992) ^ 0xbd) + 0x81) >> 0x5)) + zext<?>(v18549)))
  t264 = concat(extract<63:8>(v18240), ((extract<7:0>((v18235 + v18018)) - (((extract<7:0>(v17992) ^ 0x2e) - 0x1) | ((extract<7:0>(v17992) ^ 0xbd) + 0x81))) & 0x1f))
  t265 = concat(extract<63:8>(v18216), (((((((extract<7:0>(v17992) ^ 0x2e) - 0x1) >> 0x5) + zext<?>(v18523)) + (((extract<7:0>(v17992) ^ 0xbd) + 0x81) >> 0x5)) + zext<?>(v18549)) - ((((((extract<7:0>(v17992) ^ 0x2e) - 0x1) >> 0x5) + zext<?>(v18523)) | (((extract<7:0>(v17992) ^ 0xbd) + 0x81) >> 0x5)) + zext<?>(v18572))))
  t266 = concat(extract<63:8>(v18216), ((((((((extract<7:0>(v17992) ^ 0x2e) - 0x1) >> 0x5) + zext<?>(v18523)) + (((extract<7:0>(v17992) ^ 0xbd) + 0x81) >> 0x5)) + zext<?>(v18549)) - ((((((extract<7:0>(v17992) ^ 0x2e) - 0x1) >> 0x5) + zext<?>(v18523)) | (((extract<7:0>(v17992) ^ 0xbd) + 0x81) >> 0x5)) + zext<?>(v18572))) << 0x5))
  t267 = concat(extract<63:8>(v18216), (((((((((extract<7:0>(v17992) ^ 0x2e) - 0x1) >> 0x5) + zext<?>(v18523)) + (((extract<7:0>(v17992) ^ 0xbd) + 0x81) >> 0x5)) + zext<?>(v18549)) - ((((((extract<7:0>(v17992) ^ 0x2e) - 0x1) >> 0x5) + zext<?>(v18523)) | (((extract<7:0>(v17992) ^ 0xbd) + 0x81) >> 0x5)) + zext<?>(v18572))) << 0x5) | ((extract<7:0>((v18235 + v18018)) - (((extract<7:0>(v17992) ^ 0x2e) - 0x1) | ((extract<7:0>(v17992) ^ 0xbd) + 0x81))) & 0x1f)))
  t268 = zext<?>(v18604)
  t269 = zext<?>(v19172)
  t270 = concat(extract<63:8>(v19259), (extract<7:0>(v17992) ^ 0xa0))
  t271 = concat(extract<63:8>(v19259), ((extract<7:0>(v17992) ^ 0xa0) + 0x8a))
  t272 = zext<?>(v19278)
  t273 = zext<?>(v19297)
  t274 = zext<?>(v19308)
  t275 = zext<?>(v19318)
  t276 = zext<?>(v19328)
  t277 = zext<?>(v19345)
  t278 = zext<?>(v19364)
  t279 = zext<?>(v19372)
  t280 = zext<?>(v19382)
  t281 = zext<?>(v19389)
  t282 = zext<?>(v19399)
  t283 = zext<?>(v19409)
  t284 = zext<?>(v19427)
  t285 = zext<?>(v19435)
  t286 = zext<?>(v19446)
  t287 = zext<?>(v19455)
  t288 = zext<?>(v19460)
  t289 = zext<?>(v19468)
  t290 = zext<?>(v19479)
  t291 = zext<?>(v19501)
  t292 = zext<?>(v19578)
  t293 = zext<?>(v19593)
  t294 = zext<?>(v19601)
  t295 = zext<?>(v19622)
  t296 = concat(extract<63:8>(v19639), (extract<7:0>(v17992) ^ 0xcc))
  t297 = concat(extract<63:8>(v19639), ((extract<7:0>(v17992) ^ 0xcc) + 0x22))
  t298 = zext<?>(v19660)
  t299 = zext<?>(v19719)
  t300 = concat(0x0, (((~(v19755) & ~(v19759)) == 1) ? 0x1 : 0x0))
  t301 = zext<?>(v19769)
  t302 = zext<?>(v19777)
  t303 = zext<?>(v19789)
  t304 = zext<?>(v19814)
  t305 = zext<?>(v19828)
  t306 = zext<?>(v19837)
  t307 = zext<?>(v19846)
  t308 = zext<?>(v19856)
  t309 = zext<?>(v19875)
  t310 = zext<?>(v19884)
  t311 = zext<?>(v19895)
  t312 = zext<?>(v19903)
  t313 = zext<?>(v19920)
  t314 = zext<?>(v19938)
  t315 = zext<?>(v19959)
  t316 = zext<?>(v19977)
  t317 = zext<?>(v19985)
  t318 = zext<?>(v19994)
  t319 = zext<?>(v20003)
  t320 = zext<?>(v20016)
  t321 = zext<?>(v20037)
  t322 = zext<?>(v20056)
  t323 = zext<?>(v20070)
  t324 = zext<?>(v20081)
  t325 = zext<?>(v20093)
  t326 = zext<?>(v20101)
  t327 = zext<?>(v20112)
  t328 = zext<?>(v20129)
  t329 = zext<?>(v20145)
  t330 = zext<?>(v20153)
  t331 = concat(0x0, (((~(v20173) & ~(v20177)) == 1) ? 0x1 : 0x0))
  t332 = zext<?>(v20181)
  t333 = concat(0x0, (((~(v20201) & ~(v20205)) == 1) ? 0x1 : 0x0))
  t334 = zext<?>(v20209)
  t335 = concat(0x0, (((~(v20229) & ~(v20233)) == 1) ? 0x1 : 0x0))
  t336 = zext<?>(v20244)
  t337 = zext<?>(v20257)
  t338 = concat(0x0, (((~(v20281) & ~(v20285)) == 1) ? 0x1 : 0x0))
  t339 = zext<?>(v20296)
  t340 = zext<?>(v20304)
  t341 = zext<?>(v20307)
  t342 = zext<?>(v20316)
  t343 = zext<?>(v20327)
  t344 = zext<?>(v20343)
  t345 = zext<?>(v20352)
  t346 = zext<?>(v20361)
  t347 = zext<?>(v20372)
  t348 = zext<?>(v20381)
  t349 = zext<?>(v20390)
  t350 = zext<?>(v20401)
  t351 = zext<?>(v20411)
  t352 = zext<?>(v20431)
  t353 = zext<?>(v20434)
  t354 = zext<?>(v20446)
  t355 = zext<?>(v20469)
  t356 = zext<?>(v20477)
  t357 = zext<?>(v20489)
  t358 = zext<?>(v20520)
  t359 = zext<?>(v20532)
  t360 = zext<?>(v20535)
  t361 = zext<?>(v20546)
  t362 = zext<?>(v20558)
  t363 = zext<?>(v20573)
  t364 = zext<?>(v20584)
  t365 = zext<?>(v20605)
  t366 = zext<?>(v20624)
  t367 = zext<?>(v20633)
  t368 = zext<?>(v20648)
  t369 = zext<?>(v20668)
  t370 = zext<?>(v20685)
  t371 = zext<?>(v20704)
  t372 = zext<?>(v20720)
  t373 = zext<?>(v20742)
  t374 = zext<?>(v20761)
  t375 = zext<?>(v20769)
  t376 = zext<?>(v20789)
  t377 = zext<?>(v20797)
  t378 = zext<?>(v20814)
  t379 = zext<?>(v20828)
  t380 = zext<?>(v20843)
  t381 = zext<?>(v20858)
  t382 = zext<?>(v20874)
  t383 = zext<?>(v20887)
  t384 = zext<?>(v20903)
  t385 = zext<?>(v20914)
  t386 = zext<?>(v20929)
  t387 = concat(0x0, (((~(v20947) & ~(v20951)) == 1) ? 0x1 : 0x0))
  t388 = zext<?>(v20968)
  t389 = zext<?>(v20982)
  t390 = zext<?>(v21001)
  t391 = zext<?>(v21017)
  t392 = zext<?>(v21028)
  t393 = zext<?>(v21049)
  t394 = zext<?>(v21061)
  t395 = concat(0x0, (((~(v21091) & ~(v21095)) == 1) ? 0x1 : 0x0))
  t396 = zext<?>(v21099)
  t397 = zext<?>(v21113)
  t398 = concat(0x0, ((v21134 == 1) ? 0x1 : 0x0))
  t399 = zext<?>(v21147)
  t400 = zext<?>(v21156)
  t401 = zext<?>(v21164)
  t402 = zext<?>(v21185)
  t403 = concat(0x0, (((~(v21202) & ~(v21206)) == 1) ? 0x1 : 0x0))
  t404 = (v21223 >> 0x18)
  t405 = zext<?>(v21595)
  t406 = concat(0x0, (((~(v21600) & ~(v21604)) == 1) ? 0x1 : 0x0))
  t407 = concat(0x0, (((~(v21626) & ~(v21630)) == 1) ? 0x1 : 0x0))
  t408 = zext<?>(v21643)
  t409 = zext<?>(v21684)
  t410 = zext<?>(v21703)
  t411 = zext<?>(v21722)
  t412 = zext<?>(v21738)
  t413 = zext<?>(v21752)
  t414 = zext<?>(v21771)
  t415 = concat(0x0, (((~(v21788) & ~(v21792)) == 1) ? 0x1 : 0x0))
  t416 = zext<?>(v21809)
  t417 = zext<?>(v21824)
  t418 = zext<?>(v21838)
  t419 = concat(0x0, (((~(v21855) & ~(v21859)) == 1) ? 0x1 : 0x0))
  t420 = zext<?>(v21863)
  t421 = zext<?>(v21868)
  t422 = concat(0x0, ((v21882 == 1) ? 0x1 : 0x0))
  t423 = zext<?>(v21895)
  t424 = concat(0x0, (((~(v21916) & ~(v21920)) == 1) ? 0x1 : 0x0))
  t425 = zext<?>(v21935)
  t426 = zext<?>(v21946)
  t427 = zext<?>(v21957)
  t428 = zext<?>(v21966)
  t429 = zext<?>(v21975)
  t430 = zext<?>(v21978)
  t431 = zext<?>(v21987)
  t432 = zext<?>(v21990)
  t433 = zext<?>(v22003)
  t434 = zext<?>(v22012)
  t435 = zext<?>(v22021)
  t436 = zext<?>(v22030)
  t437 = zext<?>(v22039)
  t438 = zext<?>(v22047)
  t439 = zext<?>(v22069)
  t440 = zext<?>(v22093)
  t441 = concat(0x0, (((~(v22117) & ~(v22121)) == 1) ? 0x1 : 0x0))
  t442 = concat(0x0, ((v22137 == 1) ? 0x1 : 0x0))
  t443 = zext<?>(v22141)
  t444 = zext<?>(v22151)
  t445 = zext<?>(v22156)
  t446 = zext<?>(v22165)
  t447 = zext<?>(v22178)
  t448 = zext<?>(v22187)
  t449 = zext<?>(v22196)
  t450 = zext<?>(v22207)
  t451 = zext<?>(v22223)
  t452 = zext<?>(v22232)
  t453 = zext<?>(v22252)
  t454 = zext<?>(v22261)
  t455 = zext<?>(v22270)
  t456 = zext<?>(v22286)
  t457 = zext<?>(v22306)
  t458 = zext<?>(v22315)
  t459 = zext<?>(v22324)
  t460 = zext<?>(v22335)
  t461 = zext<?>(v22344)
  t462 = zext<?>(v22355)
  t463 = zext<?>(v22363)
  t464 = zext<?>(v22366)
  t465 = zext<?>(v22369)
  t466 = zext<?>(v22377)
  t467 = zext<?>(v22380)
  t468 = zext<?>(v22388)
  t469 = zext<?>(v22396)
  t470 = zext<?>(v22407)
  t471 = zext<?>(v22429)
  t472 = zext<?>(v22441)
  t473 = zext<?>(v22449)
  t474 = zext<?>(v22470)
  t475 = concat(0x0, extract<7:0>(v22470))
  t476 = zext<?>(v22497)
  t477 = zext<?>(v22519)
  t478 = zext<?>(v22529)
  t479 = concat(extract<63:8>(v22142), (((~(v22548) & ~(v22552)) == 1) ? 0x1 : 0x0))
  t480 = zext<?>(v22556)
  t481 = concat(extract<63:8>(v22557), (((v21134 == 1) ? 0x1 : 0x0) & v19825))
  t482 = zext<?>(v22566)
  t483 = concat(extract<63:8>(v22567), ((((~(v21091) & ~(v21095)) == 1) ? 0x1 : 0x0) | (((v21134 == 1) ? 0x1 : 0x0) & v19825)))
  t484 = concat(extract<63:8>(v22557), ((v22581 == 1) ? 0x1 : 0x0))
  t485 = concat(extract<63:8>(v22557), (((v22581 == 1) ? 0x1 : 0x0) & ((((~(v21091) & ~(v21095)) == 1) ? 0x1 : 0x0) | (((v21134 == 1) ? 0x1 : 0x0) & v19825))))
  t486 = concat(extract<63:8>(v22557), ((((v22581 == 1) ? 0x1 : 0x0) & ((((~(v21091) & ~(v21095)) == 1) ? 0x1 : 0x0) | (((v21134 == 1) ? 0x1 : 0x0) & v19825))) | (((~(v22548) & ~(v22552)) == 1) ? 0x1 : 0x0)))
  t487 = concat(extract<63:8>(v22557), (((((v22581 == 1) ? 0x1 : 0x0) & ((((~(v21091) & ~(v21095)) == 1) ? 0x1 : 0x0) | (((v21134 == 1) ? 0x1 : 0x0) & v19825))) | (((~(v22548) & ~(v22552)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v22470)))
  t488 = zext<?>(v22607)
  t489 = concat(extract<63:8>(v22608), (((v21882 == 1) ? 0x1 : 0x0) & v20241))
  t490 = zext<?>(v22617)
  t491 = concat(extract<63:8>(v22618), ((((~(v21916) & ~(v21920)) == 1) ? 0x1 : 0x0) | (((v21882 == 1) ? 0x1 : 0x0) & v20241)))
  t492 = zext<?>(v22627)
  t493 = concat(extract<63:8>(v22608), ((v22641 == 1) ? 0x1 : 0x0))
  t494 = concat(extract<63:8>(v22608), (((v22641 == 1) ? 0x1 : 0x0) & ((((~(v21916) & ~(v21920)) == 1) ? 0x1 : 0x0) | (((v21882 == 1) ? 0x1 : 0x0) & v20241))))
  t495 = concat(extract<63:8>(v22544), (((~(v22656) & ~(v22660)) == 1) ? 0x1 : 0x0))
  t496 = concat(0x0, (((v22137 == 1) ? 0x1 : 0x0) & v20293))
  t497 = concat(0x0, ((((~(v22117) & ~(v22121)) == 1) ? 0x1 : 0x0) | (((v22137 == 1) ? 0x1 : 0x0) & v20293)))
  t498 = concat(extract<63:8>(v22544), ((((~(v22656) & ~(v22660)) == 1) ? 0x1 : 0x0) | (((v22641 == 1) ? 0x1 : 0x0) & ((((~(v21916) & ~(v21920)) == 1) ? 0x1 : 0x0) | (((v21882 == 1) ? 0x1 : 0x0) & v20241)))))
  t499 = concat(extract<63:8>(v22618), ((v22690 == 1) ? 0x1 : 0x0))
  t500 = concat(extract<63:8>(v22618), (((v22690 == 1) ? 0x1 : 0x0) & ((((~(v22117) & ~(v22121)) == 1) ? 0x1 : 0x0) | (((v22137 == 1) ? 0x1 : 0x0) & v20293))))
  t501 = concat(extract<63:8>(v22397), (((~(v22703) & ~(v22707)) == 1) ? 0x1 : 0x0))
  t502 = zext<?>(v22713)
  t503 = zext<?>(v22721)
  t504 = zext<?>(v22728)
  t505 = zext<?>(v22733)
  t506 = zext<?>(v22744)
  t507 = zext<?>(v22752)
  t508 = zext<?>(v22765)
  t509 = zext<?>(v22773)
  t510 = zext<?>(v22786)
  t511 = zext<?>(v22793)
  t512 = zext<?>(v22798)
  t513 = zext<?>(v22807)
  t514 = concat(extract<63:8>(v22397), ((((~(v22703) & ~(v22707)) == 1) ? 0x1 : 0x0) | (((v22690 == 1) ? 0x1 : 0x0) & ((((~(v22117) & ~(v22121)) == 1) ? 0x1 : 0x0) | (((v22137 == 1) ? 0x1 : 0x0) & v20293)))))
  t515 = zext<?>(v22829)
  t516 = concat(extract<63:16>(v22830), ((extract<15:0>(v22829) + extract<15:0>(v22807)) + zext<?>(v22839)))
  t517 = zext<?>(v22853)
  t518 = zext<?>(v22858)
  t519 = zext<?>(v22869)
  t520 = zext<?>(v22879)
  t521 = concat(extract<63:16>(v22870), ((extract<15:0>(v22869) + ((extract<15:0>(v22829) + extract<15:0>(v22807)) + zext<?>(v22839))) + zext<?>(v22889)))
  t522 = zext<?>(v22905)
  t523 = zext<?>(v22912)
  t524 = zext<?>(v22923)
  t525 = concat(0x0, (((~(v22940) & ~(v22944)) == 1) ? 0x1 : 0x0))
  t526 = zext<?>(v22950)
  t527 = zext<?>(v22953)
  t528 = concat(0x0, ((extract<15:0>(v22946) + ((extract<15:0>(v22869) + ((extract<15:0>(v22829) + extract<15:0>(v22807)) + zext<?>(v22839))) + zext<?>(v22889))) + zext<?>(v22963)))
  t529 = zext<?>(v22979)
  t530 = zext<?>(v22986)
  t531 = zext<?>(v22991)
  t532 = zext<?>(v23000)
  t533 = zext<?>(v23013)
  t534 = zext<?>(v23023)
  t535 = zext<?>(v23031)
  t536 = zext<?>(v23040)
  t537 = zext<?>(v23057)
  t538 = zext<?>(v23062)
  t539 = zext<?>(v23070)
  t540 = zext<?>(v23077)
  t541 = zext<?>(v23086)
  t542 = zext<?>(v23095)
  t543 = zext<?>(v23106)
  t544 = concat(0x0, (((~(v23125) & ~(v23129)) == 1) ? 0x1 : 0x0))
  t545 = zext<?>(v23135)
  t546 = zext<?>(v23150)
  t547 = concat(0x0, (((~(v23155) & ~(v23159)) == 1) ? 0x1 : 0x0))
  t548 = zext<?>(v23165)
  t549 = zext<?>(v23174)
  t550 = zext<?>(v23183)
  t551 = zext<?>(v23192)
  t552 = zext<?>(v23201)
  t553 = zext<?>(v23210)
  t554 = zext<?>(v23219)
  t555 = zext<?>(v23228)
  t556 = concat(0x0, (((~(v23245) & ~(v23249)) == 1) ? 0x1 : 0x0))
  t557 = zext<?>(v23253)
  t558 = concat(0x0, (((~(v23272) & ~(v23276)) == 1) ? 0x1 : 0x0))
  t559 = concat(0x0, (((~(v23289) & ~(v23293)) == 1) ? 0x1 : 0x0))
  t560 = concat(0x0, ((extract<15:0>(v23131) + extract<15:0>(v23040)) + zext<?>(v23299)))
  t561 = zext<?>(v23313)
  t562 = zext<?>(v23322)
  t563 = zext<?>(v23331)
  t564 = zext<?>(v23340)
  t565 = zext<?>(v23349)
  t566 = zext<?>(v23360)
  t567 = zext<?>(v23368)
  t568 = concat(extract<63:8>(v23361), (extract<7:0>(v23360) | extract<7:0>((v23058 + v23058))))
  t569 = zext<?>(v23378)
  t570 = zext<?>(v23386)
  t571 = concat(extract<63:8>(v23379), (extract<7:0>(v23378) | extract<7:0>((v23350 + v23350))))
  t572 = concat(extract<63:8>(v23379), ((extract<7:0>(v23378) | extract<7:0>((v23350 + v23350))) & (extract<7:0>(v23360) | extract<7:0>((v23058 + v23058)))))
  t573 = concat(extract<63:8>(v22544), (((((~(v22656) & ~(v22660)) == 1) ? 0x1 : 0x0) | (((v22641 == 1) ? 0x1 : 0x0) & ((((~(v21916) & ~(v21920)) == 1) ? 0x1 : 0x0) | (((v21882 == 1) ? 0x1 : 0x0) & v20241)))) + v23056))
  t574 = concat(extract<63:8>(v22544), ((((((~(v22656) & ~(v22660)) == 1) ? 0x1 : 0x0) | (((v22641 == 1) ? 0x1 : 0x0) & ((((~(v21916) & ~(v21920)) == 1) ? 0x1 : 0x0) | (((v21882 == 1) ? 0x1 : 0x0) & v20241)))) + v23056) + extract<7:0>(v23349)))
  t575 = concat(extract<63:8>(v23379), (((extract<7:0>(v23378) | extract<7:0>((v23350 + v23350))) & (extract<7:0>(v23360) | extract<7:0>((v23058 + v23058)))) + ((((~(v22703) & ~(v22707)) == 1) ? 0x1 : 0x0) | (((v22690 == 1) ? 0x1 : 0x0) & ((((~(v22117) & ~(v22121)) == 1) ? 0x1 : 0x0) | (((v22137 == 1) ? 0x1 : 0x0) & v20293))))))
  t576 = concat(extract<63:8>(v22544), (((((((~(v22656) & ~(v22660)) == 1) ? 0x1 : 0x0) | (((v22641 == 1) ? 0x1 : 0x0) & ((((~(v21916) & ~(v21920)) == 1) ? 0x1 : 0x0) | (((v21882 == 1) ? 0x1 : 0x0) & v20241)))) + v23056) + extract<7:0>(v23349)) - (((extract<7:0>(v23378) | extract<7:0>((v23350 + v23350))) & (extract<7:0>(v23360) | extract<7:0>((v23058 + v23058)))) + ((((~(v22703) & ~(v22707)) == 1) ? 0x1 : 0x0) | (((v22690 == 1) ? 0x1 : 0x0) & ((((~(v22117) & ~(v22121)) == 1) ? 0x1 : 0x0) | (((v22137 == 1) ? 0x1 : 0x0) & v20293)))))))
  t577 = zext<?>(v23436)
  t578 = zext<?>(v23450)
  t579 = zext<?>(v23462)
  t580 = zext<?>(v23470)
  t581 = concat(0x3fffff, ((extract<7:0>(v17992) ^ 0xcc) + 0x22))
  t582 = zext<?>(v23480)
  t583 = zext<?>(v23490)
  t584 = zext<?>(v23493)
  t585 = zext<?>(v23503)
  t586 = zext<?>(v23514)
  t587 = zext<?>(v23525)
  t588 = concat(extract<63:8>(v23546), (extract<7:0>(v17992) ^ 0x10))
  t589 = concat(extract<63:8>(v23546), ((extract<7:0>(v17992) ^ 0x10) + 0xd2))
  t590 = zext<?>(v23565)
  t591 = zext<?>(v23584)
  t592 = zext<?>(v23601)
  t593 = zext<?>(v23620)
  t594 = zext<?>(v23625)
  t595 = zext<?>(v23642)
  t596 = zext<?>(v23649)
  t597 = zext<?>(v23659)
  t598 = zext<?>(v23667)
  t599 = zext<?>(v23682)
  t600 = zext<?>(v23689)
  t601 = zext<?>(v23697)
  t602 = zext<?>(v23708)
  t603 = zext<?>(v23717)
  t604 = zext<?>(v23722)
  t605 = zext<?>(v23730)
  t606 = zext<?>(v23741)
  t607 = zext<?>(v23756)
  t608 = zext<?>(v23766)
  t609 = zext<?>(v23784)
  t610 = zext<?>(v23792)
  t611 = zext<?>(v23811)
  t612 = zext<?>(v23819)
  t613 = zext<?>(v23834)
  t614 = zext<?>(v23849)
  t615 = zext<?>(v23857)
  t616 = zext<?>(v23876)
  t617 = zext<?>(v23910)
  t618 = concat(0x0, (((~(v23904) & ~(v23908)) == 1) ? 0x1 : 0x0))
  t619 = zext<?>(v23922)
  t620 = zext<?>(v23933)
  t621 = zext<?>(v23946)
  t622 = zext<?>(v23954)
  t623 = zext<?>(v23966)
  t624 = zext<?>(v23993)
  t625 = zext<?>(v23998)
  t626 = zext<?>(v24007)
  t627 = zext<?>(v24016)
  t628 = zext<?>(v24024)
  t629 = zext<?>(v24042)
  t630 = zext<?>(v24050)
  t631 = zext<?>(v24059)
  t632 = zext<?>(v24070)
  t633 = zext<?>(v24085)
  t634 = zext<?>(v24093)
  t635 = zext<?>(v24101)
  t636 = zext<?>(v24116)
  t637 = zext<?>(v24128)
  t638 = zext<?>(v24143)
  t639 = zext<?>(v24152)
  t640 = concat(0x0, (((~(v24170) & ~(v24174)) == 1) ? 0x1 : 0x0))
  t641 = zext<?>(v24185)
  t642 = concat(0x0, (((~(v24205) & ~(v24209)) == 1) ? 0x1 : 0x0))
  t643 = zext<?>(v24213)
  t644 = extract<63:56>(v2048)
  t645 = extract<55:48>(v2048)
  t646 = extract<47:40>(v2048)
  t647 = extract<39:32>(v2048)
  t648 = extract<31:24>(v2048)
  t649 = extract<23:16>(v2048)
  t650 = extract<15:8>(v2048)
  t651 = extract<63:56>(v2050)
  t652 = extract<55:48>(v2050)
  t653 = extract<47:40>(v2050)
  t654 = extract<39:32>(v2050)
  t655 = extract<31:24>(v2050)
  t656 = extract<23:16>(v2050)
  t657 = extract<15:8>(v2050)
  t658 = extract<63:56>(v2054)
  t659 = extract<55:48>(v2054)
  t660 = extract<47:40>(v2054)
  t661 = extract<39:32>(v2054)
  t662 = extract<31:24>(v2054)
  t663 = extract<23:16>(v2054)
  t664 = extract<15:8>(v2054)
  t665 = extract<63:56>(v2058)
  t666 = extract<55:48>(v2058)
  t667 = extract<47:40>(v2058)
  t668 = extract<39:32>(v2058)
  t669 = extract<31:24>(v2058)
  t670 = extract<23:16>(v2058)
  t671 = extract<15:8>(v2058)
  t672 = extract<63:56>(v2056)
  t673 = extract<55:48>(v2056)
  t674 = extract<47:40>(v2056)
  t675 = extract<39:32>(v2056)
  t676 = extract<31:24>(v2056)
  t677 = extract<23:16>(v2056)
  t678 = extract<15:8>(v2056)
  t679 = extract<63:56>(v2051)
  t680 = extract<55:48>(v2051)
  t681 = extract<47:40>(v2051)
  t682 = extract<39:32>(v2051)
  t683 = extract<31:24>(v2051)
  t684 = extract<23:16>(v2051)
  t685 = extract<15:8>(v2051)
  t686 = extract<63:56>(v2053)
  t687 = extract<55:48>(v2053)
  t688 = extract<47:40>(v2053)
  t689 = extract<39:32>(v2053)
  t690 = extract<31:24>(v2053)
  t691 = extract<23:16>(v2053)
  t692 = extract<15:8>(v2053)
  t693 = extract<63:56>(v2055)
  t694 = extract<55:48>(v2055)
  t695 = extract<47:40>(v2055)
  t696 = extract<39:32>(v2055)
  t697 = extract<31:24>(v2055)
  t698 = extract<23:16>(v2055)
  t699 = extract<15:8>(v2055)
  t700 = extract<63:56>(v2057)
  t701 = extract<55:48>(v2057)
  t702 = extract<47:40>(v2057)
  t703 = extract<39:32>(v2057)
  t704 = extract<31:24>(v2057)
  t705 = extract<23:16>(v2057)
  t706 = extract<15:8>(v2057)
  t707 = extract<63:56>(v2403)
  t708 = extract<55:48>(v2403)
  t709 = extract<47:40>(v2403)
  t710 = extract<39:32>(v2403)
  t711 = extract<31:24>(v2403)
  t712 = extract<23:16>(v2403)
  t713 = extract<15:8>(v2403)
  t714 = extract<63:56>(v2059)
  t715 = extract<55:48>(v2059)
  t716 = extract<47:40>(v2059)
  t717 = extract<39:32>(v2059)
  t718 = extract<31:24>(v2059)
  t719 = extract<23:16>(v2059)
  t720 = extract<15:8>(v2059)
  t721 = extract<63:56>(v2049)
  t722 = extract<55:48>(v2049)
  t723 = extract<47:40>(v2049)
  t724 = extract<39:32>(v2049)
  t725 = extract<31:24>(v2049)
  t726 = extract<23:16>(v2049)
  t727 = extract<15:8>(v2049)
  t728 = extract<63:56>(v3562)
  t729 = extract<55:48>(v3562)
  t730 = extract<47:40>(v3562)
  t731 = extract<39:32>(v3562)
  t732 = extract<31:24>(v3562)
  t733 = extract<23:16>(v3562)
  t734 = extract<15:8>(v3562)
  t735 = (v5474 - v5481)
  t736 = extract<63:56>(v5558)
  t737 = extract<55:48>(v5558)
  t738 = extract<47:40>(v5558)
  t739 = extract<39:32>(v5558)
  t740 = extract<31:24>(v5558)
  t741 = extract<23:16>(v5558)
  t742 = extract<15:8>(v5558)
  t743 = extract<63:56>(v5885)
  t744 = extract<55:48>(v5885)
  t745 = extract<47:40>(v5885)
  t746 = extract<39:32>(v5885)
  t747 = extract<31:24>(v5885)
  t748 = extract<23:16>(v5885)
  t749 = extract<15:8>(v5885)
  t750 = extract<63:56>(v5911)
  t751 = extract<55:48>(v5911)
  t752 = extract<47:40>(v5911)
  t753 = extract<39:32>(v5911)
  t754 = extract<31:24>(v5911)
  t755 = extract<23:16>(v5911)
  t756 = extract<15:8>(v5911)
  t757 = extract<63:56>(v6210)
  t758 = extract<55:48>(v6210)
  t759 = extract<47:40>(v6210)
  t760 = extract<39:32>(v6210)
  t761 = extract<31:24>(v6210)
  t762 = extract<23:16>(v6210)
  t763 = extract<15:8>(v6210)
  t764 = extract<63:56>(v6310)
  t765 = extract<55:48>(v6310)
  t766 = extract<47:40>(v6310)
  t767 = extract<39:32>(v6310)
  t768 = extract<31:24>(v6310)
  t769 = extract<23:16>(v6310)
  t770 = extract<15:8>(v6310)
  t771 = extract<63:56>(v7028)
  t772 = extract<55:48>(v7028)
  t773 = extract<47:40>(v7028)
  t774 = extract<39:32>(v7028)
  t775 = extract<31:24>(v7028)
  t776 = extract<23:16>(v7028)
  t777 = extract<15:8>(v7028)
  t778 = extract<63:56>(v7134)
  t779 = extract<55:48>(v7134)
  t780 = extract<47:40>(v7134)
  t781 = extract<39:32>(v7134)
  t782 = extract<31:24>(v7134)
  t783 = extract<23:16>(v7134)
  t784 = extract<15:8>(v7134)
  t785 = extract<63:56>(v7529)
  t786 = extract<55:48>(v7529)
  t787 = extract<47:40>(v7529)
  t788 = extract<39:32>(v7529)
  t789 = extract<31:24>(v7529)
  t790 = extract<23:16>(v7529)
  t791 = extract<15:8>(v7529)
  t792 = extract<63:56>(v7558)
  t793 = extract<55:48>(v7558)
  t794 = extract<47:40>(v7558)
  t795 = extract<39:32>(v7558)
  t796 = extract<31:24>(v7558)
  t797 = extract<23:16>(v7558)
  t798 = extract<15:8>(v7558)
  t799 = extract<63:56>(v7627)
  t800 = extract<55:48>(v7627)
  t801 = extract<47:40>(v7627)
  t802 = extract<39:32>(v7627)
  t803 = extract<31:24>(v7627)
  t804 = extract<23:16>(v7627)
  t805 = extract<15:8>(v7627)
  t806 = extract<63:56>(v7695)
  t807 = extract<55:48>(v7695)
  t808 = extract<47:40>(v7695)
  t809 = extract<39:32>(v7695)
  t810 = extract<31:24>(v7695)
  t811 = extract<23:16>(v7695)
  t812 = extract<15:8>(v7695)
  t813 = extract<63:56>(v7963)
  t814 = extract<55:48>(v7963)
  t815 = extract<47:40>(v7963)
  t816 = extract<39:32>(v7963)
  t817 = extract<31:24>(v7963)
  t818 = extract<23:16>(v7963)
  t819 = extract<15:8>(v7963)
  t820 = extract<63:56>(v8458)
  t821 = extract<55:48>(v8458)
  t822 = extract<47:40>(v8458)
  t823 = extract<39:32>(v8458)
  t824 = extract<31:24>(v8458)
  t825 = extract<23:16>(v8458)
  t826 = extract<15:8>(v8458)
  t827 = extract<63:56>(v8488)
  t828 = extract<55:48>(v8488)
  t829 = extract<47:40>(v8488)
  t830 = extract<39:32>(v8488)
  t831 = extract<31:24>(v8488)
  t832 = extract<23:16>(v8488)
  t833 = extract<15:8>(v8488)
  t834 = extract<63:56>(v8640)
  t835 = extract<55:48>(v8640)
  t836 = extract<47:40>(v8640)
  t837 = extract<39:32>(v8640)
  t838 = extract<31:24>(v8640)
  t839 = extract<23:16>(v8640)
  t840 = extract<15:8>(v8640)
  t841 = extract<63:56>(v8666)
  t842 = extract<55:48>(v8666)
  t843 = extract<47:40>(v8666)
  t844 = extract<39:32>(v8666)
  t845 = extract<31:24>(v8666)
  t846 = extract<23:16>(v8666)
  t847 = extract<15:8>(v8666)
  t848 = extract<63:56>(v8679)
  t849 = extract<55:48>(v8679)
  t850 = extract<47:40>(v8679)
  t851 = extract<39:32>(v8679)
  t852 = extract<31:24>(v8679)
  t853 = extract<23:16>(v8679)
  t854 = extract<15:8>(v8679)
  t855 = extract<63:56>(v8731)
  t856 = extract<55:48>(v8731)
  t857 = extract<47:40>(v8731)
  t858 = extract<39:32>(v8731)
  t859 = extract<31:24>(v8731)
  t860 = extract<23:16>(v8731)
  t861 = extract<15:8>(v8731)
  t862 = extract<63:56>(v8744)
  t863 = extract<55:48>(v8744)
  t864 = extract<47:40>(v8744)
  t865 = extract<39:32>(v8744)
  t866 = extract<31:24>(v8744)
  t867 = extract<23:16>(v8744)
  t868 = extract<15:8>(v8744)
  t869 = extract<63:56>(v8757)
  t870 = extract<55:48>(v8757)
  t871 = extract<47:40>(v8757)
  t872 = extract<39:32>(v8757)
  t873 = extract<31:24>(v8757)
  t874 = extract<23:16>(v8757)
  t875 = extract<15:8>(v8757)
  t876 = extract<63:56>(v8783)
  t877 = extract<55:48>(v8783)
  t878 = extract<47:40>(v8783)
  t879 = extract<39:32>(v8783)
  t880 = extract<31:24>(v8783)
  t881 = extract<23:16>(v8783)
  t882 = extract<15:8>(v8783)
  t883 = extract<63:56>(v8796)
  t884 = extract<55:48>(v8796)
  t885 = extract<47:40>(v8796)
  t886 = extract<39:32>(v8796)
  t887 = extract<31:24>(v8796)
  t888 = extract<23:16>(v8796)
  t889 = extract<15:8>(v8796)
  t890 = extract<63:56>(v8809)
  t891 = extract<55:48>(v8809)
  t892 = extract<47:40>(v8809)
  t893 = extract<39:32>(v8809)
  t894 = extract<31:24>(v8809)
  t895 = extract<23:16>(v8809)
  t896 = extract<15:8>(v8809)
  t897 = extract<63:56>(v9022)
  t898 = extract<55:48>(v9022)
  t899 = extract<47:40>(v9022)
  t900 = extract<39:32>(v9022)
  t901 = extract<31:24>(v9022)
  t902 = extract<23:16>(v9022)
  t903 = extract<15:8>(v9022)
  t904 = extract<63:56>(v9077)
  t905 = extract<55:48>(v9077)
  t906 = extract<47:40>(v9077)
  t907 = extract<39:32>(v9077)
  t908 = extract<31:24>(v9077)
  t909 = extract<23:16>(v9077)
  t910 = extract<15:8>(v9077)
  t911 = extract<63:56>(v13662)
  t912 = extract<55:48>(v13662)
  t913 = extract<47:40>(v13662)
  t914 = extract<39:32>(v13662)
  t915 = extract<31:24>(v13662)
  t916 = extract<23:16>(v13662)
  t917 = extract<15:8>(v13662)
  t918 = ((v15091 == 0) ? 0x1 : 0x0)
  t919 = zext<?>(v15102)
  t920 = (extract<31:0>(v15084) & extract<31:0>(v15222))
  t921 = extract<63:56>(v15289)
  t922 = extract<55:48>(v15289)
  t923 = extract<47:40>(v15289)
  t924 = extract<39:32>(v15289)
  t925 = extract<31:24>(v15289)
  t926 = extract<23:16>(v15289)
  t927 = extract<15:8>(v15289)
  t928 = extract<63:56>(v15411)
  t929 = extract<55:48>(v15411)
  t930 = extract<47:40>(v15411)
  t931 = extract<39:32>(v15411)
  t932 = extract<31:24>(v15411)
  t933 = extract<23:16>(v15411)
  t934 = extract<15:8>(v15411)
  t935 = extract<63:56>(v15241)
  t936 = extract<55:48>(v15241)
  t937 = extract<47:40>(v15241)
  t938 = extract<39:32>(v15241)
  t939 = extract<31:24>(v15224)
  t940 = extract<23:16>(v15224)
  t941 = extract<15:8>(v15224)
  t942 = (0x1 & v15224)
  t943 = (0x1 & v15727)
  t944 = extract<63:56>(v15776)
  t945 = extract<55:48>(v15776)
  t946 = extract<47:40>(v15776)
  t947 = extract<39:32>(v15776)
  t948 = extract<31:24>(v15775)
  t949 = extract<23:16>(v15775)
  t950 = extract<15:8>(v15775)
  t951 = extract<63:56>(v15837)
  t952 = extract<55:48>(v15837)
  t953 = extract<47:40>(v15837)
  t954 = extract<39:32>(v15837)
  t955 = extract<31:24>(v15837)
  t956 = extract<23:16>(v15837)
  t957 = extract<15:8>(v15837)
  t958 = extract<63:56>(v16063)
  t959 = extract<55:48>(v16063)
  t960 = extract<47:40>(v16063)
  t961 = extract<39:32>(v16063)
  t962 = extract<31:24>(v16063)
  t963 = extract<23:16>(v16063)
  t964 = extract<15:8>(v16063)
  t965 = extract<63:56>(v16260)
  t966 = extract<55:48>(v16260)
  t967 = extract<47:40>(v16260)
  t968 = extract<39:32>(v16260)
  t969 = extract<31:24>(v16260)
  t970 = extract<23:16>(v16260)
  t971 = extract<15:8>(v16260)
  t972 = extract<63:56>(v17270)
  t973 = extract<55:48>(v17270)
  t974 = extract<47:40>(v17270)
  t975 = extract<39:32>(v17270)
  t976 = extract<31:24>(v17270)
  t977 = extract<23:16>(v17270)
  t978 = extract<15:8>(v17270)
  t979 = extract<63:56>(v17433)
  t980 = extract<55:48>(v17433)
  t981 = extract<47:40>(v17433)
  t982 = extract<39:32>(v17433)
  t983 = extract<31:24>(v17433)
  t984 = extract<23:16>(v17433)
  t985 = extract<15:8>(v17433)
  t986 = extract<63:56>(v17514)
  t987 = extract<55:48>(v17514)
  t988 = extract<47:40>(v17514)
  t989 = extract<39:32>(v17514)
  t990 = extract<31:24>(v17514)
  t991 = extract<23:16>(v17514)
  t992 = extract<15:8>(v17514)
  t993 = extract<63:56>(v17551)
  t994 = extract<55:48>(v17551)
  t995 = extract<47:40>(v17551)
  t996 = extract<39:32>(v17551)
  t997 = extract<31:24>(v17551)
  t998 = extract<23:16>(v17551)
  t999 = extract<15:8>(v17551)
  t1000 = extract<31:0>(v17974)
  t1001 = (v17989 ^ extract<31:0>(v17985))
  t1002 = extract<31:0>(v18000)
  t1003 = (v18026 ^ 0xffe375b1)
  t1004 = (v18029 + 0x246176)
  t1005 = extract<31:0>(v18018)
  t1006 = (((extract<7:0>(v17992) ^ 0xbd) + 0x81) & 0x1f)
  t1007 = extract<31:0>(v18225)
  t1008 = extract<31:0>((v18235 + v18018))
  t1009 = ((extract<7:0>(v17992) ^ 0x1e) - 0x1)
  t1010 = zext<?>(v18275)
  t1011 = (v18276 & 0x1f)
  t1012 = extract<31:24>(v18281)
  t1013 = extract<23:16>(v18281)
  t1014 = extract<15:8>(v18281)
  t1015 = extract<7:0>(v18281)
  t1016 = (0x7b893a55 << (zext<?>(v18275) & 0x1f))
  t1017 = extract<31:24>(v18326)
  t1018 = extract<23:16>(v18326)
  t1019 = extract<15:8>(v18326)
  t1020 = (v18326 & 0x1f)
  t1021 = extract<31:24>(v18341)
  t1022 = extract<23:16>(v18341)
  t1023 = extract<15:8>(v18341)
  t1024 = extract<63:56>(v18009)
  t1025 = extract<55:48>(v18009)
  t1026 = extract<47:40>(v18009)
  t1027 = extract<39:32>(v18009)
  t1028 = extract<31:24>(v17992)
  t1029 = extract<23:16>(v17992)
  t1030 = extract<15:8>(v17992)
  t1031 = (v17992 ^ 0xdd42ebfc)
  t1032 = extract<63:56>(v18370)
  t1033 = extract<55:48>(v18370)
  t1034 = extract<47:40>(v18370)
  t1035 = extract<39:32>(v18370)
  t1036 = extract<31:24>(v18369)
  t1037 = extract<23:16>(v18369)
  t1038 = extract<15:8>(v18369)
  t1039 = extract<63:56>(v18189)
  t1040 = extract<55:48>(v18189)
  t1041 = extract<47:40>(v18189)
  t1042 = extract<39:32>(v18189)
  t1043 = extract<31:24>(v18189)
  t1044 = extract<23:16>(v18189)
  t1045 = extract<15:8>(v18189)
  t1046 = extract<31:0>(v18189)
  t1047 = (v18399 & 0xfff000)
  t1048 = extract<31:24>(v18404)
  t1049 = extract<23:16>(v18404)
  t1050 = extract<15:8>(v18404)
  t1051 = extract<7:0>(v18404)
  t1052 = (v18419 & 0xfff)
  t1053 = extract<31:24>(v18424)
  t1054 = extract<23:16>(v18424)
  t1055 = extract<15:8>(v18424)
  t1056 = extract<7:0>(v18424)
  t1057 = (v17992 ^ 0xcc28cddd)
  t1058 = extract<63:56>(v18442)
  t1059 = extract<55:48>(v18442)
  t1060 = extract<47:40>(v18442)
  t1061 = extract<39:32>(v18442)
  t1062 = extract<31:24>(v18441)
  t1063 = extract<23:16>(v18441)
  t1064 = extract<15:8>(v18441)
  t1065 = extract<63:56>(v18208)
  t1066 = extract<55:48>(v18208)
  t1067 = extract<47:40>(v18208)
  t1068 = extract<39:32>(v18208)
  t1069 = extract<31:24>(v18208)
  t1070 = extract<23:16>(v18208)
  t1071 = extract<15:8>(v18208)
  t1072 = extract<31:0>(v18208)
  t1073 = (v18471 & 0xfff000)
  t1074 = (v18482 & 0xfff)
  t1075 = extract<31:24>(v18485)
  t1076 = extract<23:16>(v18485)
  t1077 = extract<15:8>(v18485)
  t1078 = (((extract<7:0>(v17992) ^ 0x2e) - 0x1) & 0x1f)
  t1079 = extract<31:0>(v18529)
  t1080 = ((extract<7:0>((v18235 + v18018)) & 0x1f) - (((extract<7:0>(v17992) ^ 0x2e) - 0x1) & 0x1f))
  t1081 = ((extract<7:0>((v18235 + v18018)) & 0x1f) - ((extract<7:0>((v18235 + v18018)) - (((extract<7:0>(v17992) ^ 0x2e) - 0x1) | ((extract<7:0>(v17992) ^ 0xbd) + 0x81))) & 0x1f))
  t1082 = extract<31:0>(v18593)
  t1083 = (v18474 >> 0xc)
  t1084 = extract<31:24>(v19172)
  t1085 = extract<23:16>(v19172)
  t1086 = extract<15:8>(v19172)
  t1087 = extract<7:0>(v19172)
  t1088 = (0x7b893a55 << (zext<32>(((extract<7:0>(v17992) ^ 0xa0) + 0x8a)) & 0x1f))
  t1089 = extract<31:24>(v19278)
  t1090 = extract<23:16>(v19278)
  t1091 = extract<15:8>(v19278)
  t1092 = (v18441 + 0x6e5efdaf)
  t1093 = (v19297 & 0x3ff)
  t1094 = (v19278 & 0x1f)
  t1095 = (v19297 & 0x1f)
  t1096 = extract<31:24>(v19328)
  t1097 = extract<23:16>(v19328)
  t1098 = extract<15:8>(v19328)
  t1099 = (v19328 * v19318)
  t1100 = extract<31:24>(v19345)
  t1101 = extract<23:16>(v19345)
  t1102 = extract<15:8>(v19345)
  t1103 = extract<31:24>(v19318)
  t1104 = extract<23:16>(v19318)
  t1105 = extract<15:8>(v19318)
  t1106 = (v19278 >> 0x5)
  t1107 = (v19364 & 0x1f)
  t1108 = (v19328 * v19372)
  t1109 = (v19382 << 0x5)
  t1110 = (v19308 >> 0x5)
  t1111 = (v19399 * v19318)
  t1112 = extract<63:56>(v19410)
  t1113 = extract<55:48>(v19410)
  t1114 = extract<47:40>(v19410)
  t1115 = extract<39:32>(v19410)
  t1116 = extract<31:24>(v19409)
  t1117 = extract<23:16>(v19409)
  t1118 = extract<15:8>(v19409)
  t1119 = (v19409 << 0x5)
  t1120 = (v19427 + v19345)
  t1121 = (v19435 + v19389)
  t1122 = extract<31:0>((v19447 + v19298))
  t1123 = (v19446 & v19297)
  t1124 = (v19460 + v19460)
  t1125 = (v19455 - v19468)
  t1126 = extract<63:56>(v19480)
  t1127 = extract<55:48>(v19480)
  t1128 = extract<47:40>(v19480)
  t1129 = extract<39:32>(v19480)
  t1130 = extract<31:24>(v19479)
  t1131 = extract<23:16>(v19479)
  t1132 = extract<15:8>(v19479)
  t1133 = extract<31:0>((0x6e5efdaf + v19293))
  t1134 = extract<31:24>((0x6e5efdaf + v19293))
  t1135 = extract<23:16>((0x6e5efdaf + v19293))
  t1136 = extract<15:8>((0x6e5efdaf + v19293))
  t1137 = (v19435 & 0x3ff)
  t1138 = extract<31:24>(v19578)
  t1139 = extract<23:16>(v19578)
  t1140 = extract<15:8>(v19578)
  t1141 = (v19455 & 0x3ff)
  t1142 = (v19446 & 0x3ff)
  t1143 = extract<63:56>(v19602)
  t1144 = extract<55:48>(v19602)
  t1145 = extract<47:40>(v19602)
  t1146 = extract<39:32>(v19602)
  t1147 = extract<31:24>(v19601)
  t1148 = extract<23:16>(v19601)
  t1149 = extract<15:8>(v19601)
  t1150 = (v19479 & 0x3ff)
  t1151 = extract<31:24>(v19622)
  t1152 = extract<23:16>(v19622)
  t1153 = extract<15:8>(v19622)
  t1154 = ((extract<7:0>(v17992) ^ 0xcc) + 0x22)
  t1155 = (v19501 >> 0xa)
  t1156 = extract<31:24>(v19660)
  t1157 = extract<23:16>(v19660)
  t1158 = extract<15:8>(v19660)
  t1159 = extract<7:0>(v19660)
  t1160 = extract<31:24>(v19399)
  t1161 = extract<23:16>(v19399)
  t1162 = extract<15:8>(v19399)
  t1163 = extract<7:0>(v19399)
  t1164 = (v19399 * v19372)
  t1165 = extract<63:56>(v19720)
  t1166 = extract<55:48>(v19720)
  t1167 = extract<47:40>(v19720)
  t1168 = extract<39:32>(v19720)
  t1169 = extract<31:24>(v19719)
  t1170 = extract<23:16>(v19719)
  t1171 = extract<15:8>(v19719)
  t1172 = extract<31:24>(v19372)
  t1173 = extract<23:16>(v19372)
  t1174 = extract<15:8>(v19372)
  t1175 = -(extract<15:0>(v19308))
  t1176 = (v19278 >> 0xa)
  t1177 = (v19769 & 0x1f)
  t1178 = (v19328 * v19777)
  t1179 = extract<63:56>(v19790)
  t1180 = extract<55:48>(v19790)
  t1181 = extract<47:40>(v19790)
  t1182 = extract<39:32>(v19790)
  t1183 = extract<31:24>(v19789)
  t1184 = extract<23:16>(v19789)
  t1185 = extract<15:8>(v19789)
  t1186 = extract<31:24>(v19777)
  t1187 = extract<23:16>(v19777)
  t1188 = extract<15:8>(v19777)
  t1189 = extract<31:0>((v19763 + v19790))
  t1190 = (v19814 + v19719)
  t1191 = (v19828 + v19660)
  t1192 = (v19382 >> 0x5)
  t1193 = (v19409 >> 0x5)
  t1194 = extract<63:56>(v19857)
  t1195 = extract<55:48>(v19857)
  t1196 = extract<47:40>(v19857)
  t1197 = extract<39:32>(v19857)
  t1198 = extract<31:24>(v19856)
  t1199 = extract<23:16>(v19856)
  t1200 = extract<15:8>(v19856)
  t1201 = (v19856 + v19846)
  t1202 = (v19837 + v19875)
  t1203 = (v19278 >> 0xf)
  t1204 = (v19895 & 0x1f)
  t1205 = extract<31:24>(v19903)
  t1206 = extract<23:16>(v19903)
  t1207 = extract<15:8>(v19903)
  t1208 = extract<7:0>(v19903)
  t1209 = (v19328 * v19903)
  t1210 = extract<63:56>(v19921)
  t1211 = extract<55:48>(v19921)
  t1212 = extract<47:40>(v19921)
  t1213 = extract<39:32>(v19921)
  t1214 = extract<31:24>(v19920)
  t1215 = extract<23:16>(v19920)
  t1216 = extract<15:8>(v19920)
  t1217 = (v19920 << 0x5)
  t1218 = extract<63:56>(v19939)
  t1219 = extract<55:48>(v19939)
  t1220 = extract<47:40>(v19939)
  t1221 = extract<39:32>(v19939)
  t1222 = extract<31:24>(v19938)
  t1223 = extract<23:16>(v19938)
  t1224 = extract<15:8>(v19938)
  t1225 = (v19399 * v19777)
  t1226 = extract<63:56>(v19960)
  t1227 = extract<55:48>(v19960)
  t1228 = extract<47:40>(v19960)
  t1229 = extract<39:32>(v19960)
  t1230 = extract<31:24>(v19959)
  t1231 = extract<23:16>(v19959)
  t1232 = extract<15:8>(v19959)
  t1233 = (v19959 << 0x5)
  t1234 = (v19884 + v19938)
  t1235 = (v19985 + v19977)
  t1236 = (v19660 + extract<31:0>(v19763))
  t1237 = (v20003 & 0x3ff)
  t1238 = extract<63:56>(v20017)
  t1239 = extract<55:48>(v20017)
  t1240 = extract<47:40>(v20017)
  t1241 = extract<39:32>(v20017)
  t1242 = extract<31:24>(v20016)
  t1243 = extract<23:16>(v20016)
  t1244 = extract<15:8>(v20016)
  t1245 = (v20003 & 0x1f)
  t1246 = extract<31:24>(v20037)
  t1247 = extract<23:16>(v20037)
  t1248 = extract<15:8>(v20037)
  t1249 = (v20037 * v19318)
  t1250 = extract<31:24>(v20056)
  t1251 = extract<23:16>(v20056)
  t1252 = extract<15:8>(v20056)
  t1253 = extract<7:0>(v20056)
  t1254 = (v19994 + v20056)
  t1255 = (v20037 * v19372)
  t1256 = extract<31:24>(v20081)
  t1257 = extract<23:16>(v20081)
  t1258 = extract<15:8>(v20081)
  t1259 = (v20081 << 0x5)
  t1260 = (v20070 + v20093)
  t1261 = (v20016 >> 0x5)
  t1262 = extract<31:24>(v20112)
  t1263 = extract<23:16>(v20112)
  t1264 = extract<15:8>(v20112)
  t1265 = extract<7:0>(v20112)
  t1266 = (v20112 * v19318)
  t1267 = extract<63:56>(v20130)
  t1268 = extract<55:48>(v20130)
  t1269 = extract<47:40>(v20130)
  t1270 = extract<39:32>(v20130)
  t1271 = extract<31:24>(v20129)
  t1272 = extract<23:16>(v20129)
  t1273 = extract<15:8>(v20129)
  t1274 = (v20129 << 0x5)
  t1275 = (v20101 + v20145)
  t1276 = (extract<15:0>(v19345) - extract<15:0>(v19578))
  t1277 = (v20153 + extract<31:0>(v20179))
  t1278 = (extract<15:0>(v19578) - extract<15:0>(v19601))
  t1279 = (v20181 + extract<31:0>(v20207))
  t1280 = (extract<15:0>(v19308) - extract<15:0>(v19593))
  t1281 = (((~(v20229) & ~(v20233)) == 1) ? 0x1 : 0x0)
  t1282 = extract<31:0>(v20235)
  t1283 = (v20209 + extract<31:0>(v20235))
  t1284 = (v20244 & 0x3ff)
  t1285 = extract<31:24>(v20257)
  t1286 = extract<23:16>(v20257)
  t1287 = extract<15:8>(v20257)
  t1288 = extract<7:0>(v20257)
  t1289 = (extract<15:0>(v19622) - extract<15:0>(v19593))
  t1290 = extract<31:0>(v20287)
  t1291 = (v19308 >> 0x9)
  t1292 = extract<31:0>((v20297 + (v20004 * 0x2)))
  t1293 = (v19846 + v19719)
  t1294 = (v20307 + v19856)
  t1295 = (v20145 + v20056)
  t1296 = extract<31:24>(v20327)
  t1297 = extract<23:16>(v20327)
  t1298 = extract<15:8>(v20327)
  t1299 = (v20327 + v20093)
  t1300 = (v19977 + v19789)
  t1301 = (v20316 + v20352)
  t1302 = (v20361 + v19938)
  t1303 = (v20372 + extract<31:0>(v20179))
  t1304 = (v20381 + extract<31:0>(v20207))
  t1305 = (v19601 >> 0x9)
  t1306 = (v20343 + v20390)
  t1307 = extract<63:56>(v20412)
  t1308 = extract<55:48>(v20412)
  t1309 = extract<47:40>(v20412)
  t1310 = extract<39:32>(v20412)
  t1311 = extract<31:24>(v20411)
  t1312 = extract<23:16>(v20411)
  t1313 = extract<15:8>(v20411)
  t1314 = extract<31:0>((v20402 + (v20412 * 0x2)))
  t1315 = (v20431 & v20304)
  t1316 = (v19501 >> 0x14)
  t1317 = extract<63:56>(v20447)
  t1318 = extract<55:48>(v20447)
  t1319 = extract<47:40>(v20447)
  t1320 = extract<39:32>(v20447)
  t1321 = extract<31:24>(v20446)
  t1322 = extract<23:16>(v20446)
  t1323 = extract<15:8>(v20446)
  t1324 = (v19278 >> 0x14)
  t1325 = (v20469 & 0x1f)
  t1326 = (v19328 * v20477)
  t1327 = extract<63:56>(v20490)
  t1328 = extract<55:48>(v20490)
  t1329 = extract<47:40>(v20490)
  t1330 = extract<39:32>(v20490)
  t1331 = extract<31:24>(v20489)
  t1332 = extract<23:16>(v20489)
  t1333 = extract<15:8>(v20489)
  t1334 = extract<31:24>(v20477)
  t1335 = extract<23:16>(v20477)
  t1336 = extract<15:8>(v20477)
  t1337 = extract<7:0>(v20477)
  t1338 = (v19399 * v19903)
  t1339 = extract<31:24>(v20520)
  t1340 = extract<23:16>(v20520)
  t1341 = extract<15:8>(v20520)
  t1342 = extract<7:0>(v20520)
  t1343 = extract<31:0>((v20490 + v20447))
  t1344 = (v20532 + v20520)
  t1345 = (v19399 * v20477)
  t1346 = extract<31:24>(v20546)
  t1347 = extract<23:16>(v20546)
  t1348 = extract<15:8>(v20546)
  t1349 = extract<7:0>(v20546)
  t1350 = (v20546 << 0x5)
  t1351 = extract<31:24>(v20558)
  t1352 = extract<23:16>(v20558)
  t1353 = extract<15:8>(v20558)
  t1354 = (v20535 + v20558)
  t1355 = (v19920 >> 0x5)
  t1356 = extract<63:56>(v20585)
  t1357 = extract<55:48>(v20585)
  t1358 = extract<47:40>(v20585)
  t1359 = extract<39:32>(v20585)
  t1360 = extract<31:24>(v20584)
  t1361 = extract<23:16>(v20584)
  t1362 = extract<15:8>(v20584)
  t1363 = (v19959 >> 0x5)
  t1364 = extract<63:56>(v20606)
  t1365 = extract<55:48>(v20606)
  t1366 = extract<47:40>(v20606)
  t1367 = extract<39:32>(v20606)
  t1368 = extract<31:24>(v20605)
  t1369 = extract<23:16>(v20605)
  t1370 = extract<15:8>(v20605)
  t1371 = (v20605 + v20584)
  t1372 = (v20573 + v20624)
  t1373 = (v20352 & 0x3ff)
  t1374 = extract<31:24>((v20327 & 0x3ff))
  t1375 = extract<23:16>((v20327 & 0x3ff))
  t1376 = extract<15:8>((v20327 & 0x3ff))
  t1377 = (v20327 & 0x3ff)
  t1378 = (v20343 & 0x3ff)
  t1379 = extract<31:24>(v20668)
  t1380 = extract<23:16>(v20668)
  t1381 = extract<15:8>(v20668)
  t1382 = extract<7:0>(v20668)
  t1383 = (v20411 & 0x3ff)
  t1384 = extract<63:56>(v20686)
  t1385 = extract<55:48>(v20686)
  t1386 = extract<47:40>(v20686)
  t1387 = extract<39:32>(v20686)
  t1388 = extract<31:24>(v20685)
  t1389 = extract<23:16>(v20685)
  t1390 = extract<15:8>(v20685)
  t1391 = (v20434 + extract<31:0>(v20287))
  t1392 = extract<31:24>(v20704)
  t1393 = extract<23:16>(v20704)
  t1394 = extract<15:8>(v20704)
  t1395 = extract<7:0>(v20704)
  t1396 = (v20244 - v20704)
  t1397 = extract<63:56>(v20721)
  t1398 = extract<55:48>(v20721)
  t1399 = extract<47:40>(v20721)
  t1400 = extract<39:32>(v20721)
  t1401 = extract<31:24>(v20720)
  t1402 = extract<23:16>(v20720)
  t1403 = extract<15:8>(v20720)
  t1404 = (v20720 & 0x3ff)
  t1405 = extract<31:24>(v20742)
  t1406 = extract<23:16>(v20742)
  t1407 = extract<15:8>(v20742)
  t1408 = (v20720 << 0xa)
  t1409 = (v20761 + v19622)
  t1410 = extract<63:56>(v20770)
  t1411 = extract<55:48>(v20770)
  t1412 = extract<47:40>(v20770)
  t1413 = extract<39:32>(v20770)
  t1414 = extract<31:24>(v20769)
  t1415 = extract<23:16>(v20769)
  t1416 = extract<15:8>(v20769)
  t1417 = (v19278 >> 0x19)
  t1418 = (v20789 & 0x1f)
  t1419 = extract<31:24>(v20797)
  t1420 = extract<23:16>(v20797)
  t1421 = extract<15:8>(v20797)
  t1422 = extract<7:0>(v20797)
  t1423 = (v19328 * v20797)
  t1424 = extract<31:24>(v20814)
  t1425 = extract<23:16>(v20814)
  t1426 = extract<15:8>(v20814)
  t1427 = extract<7:0>(v20814)
  t1428 = (v20814 << 0x5)
  t1429 = extract<31:24>(v20828)
  t1430 = extract<23:16>(v20828)
  t1431 = extract<15:8>(v20828)
  t1432 = extract<7:0>(v20828)
  t1433 = (v20633 + v20828)
  t1434 = (v20037 * v19777)
  t1435 = extract<63:56>(v20859)
  t1436 = extract<55:48>(v20859)
  t1437 = extract<47:40>(v20859)
  t1438 = extract<39:32>(v20859)
  t1439 = extract<31:24>(v20858)
  t1440 = extract<23:16>(v20858)
  t1441 = extract<15:8>(v20858)
  t1442 = (v20843 + v20858)
  t1443 = (v20112 * v19372)
  t1444 = extract<63:56>(v20888)
  t1445 = extract<55:48>(v20888)
  t1446 = extract<47:40>(v20888)
  t1447 = extract<39:32>(v20888)
  t1448 = extract<31:24>(v20887)
  t1449 = extract<23:16>(v20887)
  t1450 = extract<15:8>(v20887)
  t1451 = (v20874 + v20887)
  t1452 = (v20081 >> 0x5)
  t1453 = extract<31:24>(v20914)
  t1454 = extract<23:16>(v20914)
  t1455 = extract<15:8>(v20914)
  t1456 = (v20903 + v20914)
  t1457 = (extract<15:0>(v19789) - extract<15:0>(v20648))
  t1458 = (v20112 * v19777)
  t1459 = extract<31:24>(v20968)
  t1460 = extract<23:16>(v20968)
  t1461 = extract<15:8>(v20968)
  t1462 = extract<7:0>(v20968)
  t1463 = (v20968 << 0x5)
  t1464 = extract<63:56>(v20983)
  t1465 = extract<55:48>(v20983)
  t1466 = extract<47:40>(v20983)
  t1467 = extract<39:32>(v20983)
  t1468 = extract<31:24>(v20982)
  t1469 = extract<23:16>(v20982)
  t1470 = extract<15:8>(v20982)
  t1471 = (v20982 + extract<31:0>(v20953))
  t1472 = extract<31:24>(v21001)
  t1473 = extract<23:16>(v21001)
  t1474 = extract<15:8>(v21001)
  t1475 = extract<7:0>(v21001)
  t1476 = (v20929 + v21001)
  t1477 = (v20129 >> 0x5)
  t1478 = extract<63:56>(v21029)
  t1479 = extract<55:48>(v21029)
  t1480 = extract<47:40>(v21029)
  t1481 = extract<39:32>(v21029)
  t1482 = extract<31:24>(v21028)
  t1483 = extract<23:16>(v21028)
  t1484 = extract<15:8>(v21028)
  t1485 = (v20037 * v19903)
  t1486 = extract<31:24>(v21049)
  t1487 = extract<23:16>(v21049)
  t1488 = extract<15:8>(v21049)
  t1489 = extract<7:0>(v21049)
  t1490 = (v21049 << 0x5)
  t1491 = extract<63:56>(v21062)
  t1492 = extract<55:48>(v21062)
  t1493 = extract<47:40>(v21062)
  t1494 = extract<39:32>(v21062)
  t1495 = extract<31:24>(v21061)
  t1496 = extract<23:16>(v21061)
  t1497 = extract<15:8>(v21061)
  t1498 = -(extract<15:0>(v20016))
  t1499 = extract<31:0>(v21097)
  t1500 = (((~(v21091) & ~(v21095)) == 1) ? 0x1 : 0x0)
  t1501 = (v19660 + extract<31:0>(v21109))
  t1502 = (v21113 & 0x3ff)
  t1503 = ((v21134 == 1) ? 0x1 : 0x0)
  t1504 = extract<31:0>(v21136)
  t1505 = (v20352 + v19938)
  t1506 = (extract<31:0>(v21136) & extract<31:0>(v21109))
  t1507 = (v21156 | v21099)
  t1508 = extract<63:56>(v21165)
  t1509 = extract<55:48>(v21165)
  t1510 = extract<47:40>(v21165)
  t1511 = extract<39:32>(v21165)
  t1512 = extract<31:24>(v21164)
  t1513 = extract<23:16>(v21164)
  t1514 = extract<15:8>(v21164)
  t1515 = (v21147 & 0x3ff)
  t1516 = (extract<15:0>(v20648) - extract<15:0>(v21185))
  t1517 = extract<31:0>(v21208)
  t1518 = (extract<15:0>(v20056) - extract<15:0>(v21595))
  t1519 = extract<31:0>(v21606)
  t1520 = (extract<15:0>(v21595) - extract<15:0>(v20668))
  t1521 = extract<31:0>(v21632)
  t1522 = (v20446 + v21164)
  t1523 = extract<63:56>(v21644)
  t1524 = extract<55:48>(v21644)
  t1525 = extract<47:40>(v21644)
  t1526 = extract<39:32>(v21644)
  t1527 = extract<31:24>(v21643)
  t1528 = extract<23:16>(v21643)
  t1529 = extract<15:8>(v21643)
  t1530 = extract<63:56>(v21663)
  t1531 = extract<55:48>(v21663)
  t1532 = extract<47:40>(v21663)
  t1533 = extract<39:32>(v21663)
  t1534 = (v21643 & 0x3ff)
  t1535 = extract<31:24>(v21684)
  t1536 = extract<23:16>(v21684)
  t1537 = extract<15:8>(v21684)
  t1538 = extract<7:0>(v21684)
  t1539 = (v21643 & 0x1f)
  t1540 = extract<31:24>(v21703)
  t1541 = extract<23:16>(v21703)
  t1542 = extract<15:8>(v21703)
  t1543 = (v21703 * v19318)
  t1544 = extract<63:56>(v21723)
  t1545 = extract<55:48>(v21723)
  t1546 = extract<47:40>(v21723)
  t1547 = extract<39:32>(v21723)
  t1548 = extract<31:24>(v21722)
  t1549 = extract<23:16>(v21722)
  t1550 = extract<15:8>(v21722)
  t1551 = (v21703 * v19372)
  t1552 = extract<31:24>(v21738)
  t1553 = extract<23:16>(v21738)
  t1554 = extract<15:8>(v21738)
  t1555 = (v21738 << 0x5)
  t1556 = extract<63:56>(v21753)
  t1557 = extract<55:48>(v21753)
  t1558 = extract<47:40>(v21753)
  t1559 = extract<39:32>(v21753)
  t1560 = extract<31:24>(v21752)
  t1561 = extract<23:16>(v21752)
  t1562 = extract<15:8>(v21752)
  t1563 = (v20390 & 0x3ff)
  t1564 = (extract<15:0>(v21185) - extract<15:0>(v21771))
  t1565 = (v21684 >> 0x5)
  t1566 = extract<31:24>(v21809)
  t1567 = extract<23:16>(v21809)
  t1568 = extract<15:8>(v21809)
  t1569 = extract<7:0>(v21809)
  t1570 = (v21809 * v19318)
  t1571 = extract<31:24>(v21824)
  t1572 = extract<23:16>(v21824)
  t1573 = extract<15:8>(v21824)
  t1574 = (v21824 << 0x5)
  t1575 = (extract<15:0>(v20668) - extract<15:0>(v20685))
  t1576 = (v20411 + v21863)
  t1577 = (v21868 & 0x3ff)
  t1578 = extract<31:0>(v21886)
  t1579 = (extract<31:0>(v21886) & v21863)
  t1580 = (extract<15:0>(v20016) - extract<15:0>(v20257))
  t1581 = (((~(v21916) & ~(v21920)) == 1) ? 0x1 : 0x0)
  t1582 = extract<31:0>(v21922)
  t1583 = extract<31:0>((v21931 + v21933))
  t1584 = (v21935 + v21017)
  t1585 = (v21164 + extract<31:0>(v21208))
  t1586 = (v21957 + v21946)
  t1587 = (v21966 + v21975)
  t1588 = (v21978 + v21987)
  t1589 = (v21990 + v21722)
  t1590 = (v22003 + extract<31:0>(v21794))
  t1591 = (v22012 + v21752)
  t1592 = (v22021 + v21838)
  t1593 = (v21895 | extract<31:0>(v21922))
  t1594 = (v22030 + extract<31:0>(v21861))
  t1595 = (v22047 + v22039)
  t1596 = extract<63:56>(v22070)
  t1597 = extract<55:48>(v22070)
  t1598 = extract<47:40>(v22070)
  t1599 = extract<39:32>(v22070)
  t1600 = extract<31:24>(v22069)
  t1601 = extract<23:16>(v22069)
  t1602 = extract<15:8>(v22069)
  t1603 = (v22069 & 0x3ff)
  t1604 = extract<31:24>(v22093)
  t1605 = extract<23:16>(v22093)
  t1606 = extract<15:8>(v22093)
  t1607 = extract<7:0>(v22093)
  t1608 = (extract<15:0>(v20742) - extract<15:0>(v20257))
  t1609 = (v20704 & 0x3ff)
  t1610 = (v20016 >> 0x9)
  t1611 = extract<31:0>((v22142 + (v22149 * 0x2)))
  t1612 = (v20584 + v20520)
  t1613 = (v22156 + v20605)
  t1614 = (v20887 + v20858)
  t1615 = (v22178 + v20914)
  t1616 = (v22187 + v21001)
  t1617 = (v20558 + v20489)
  t1618 = extract<31:24>(v22207)
  t1619 = extract<23:16>(v22207)
  t1620 = extract<15:8>(v22207)
  t1621 = (v22165 + v22207)
  t1622 = (v22223 + v20828)
  t1623 = extract<63:56>(v22233)
  t1624 = extract<55:48>(v22233)
  t1625 = extract<47:40>(v22233)
  t1626 = extract<39:32>(v22233)
  t1627 = extract<31:24>(v22232)
  t1628 = extract<23:16>(v22232)
  t1629 = extract<15:8>(v22232)
  t1630 = (v21935 + v22232)
  t1631 = (v22252 + v22196)
  t1632 = (v21838 + v21722)
  t1633 = extract<31:24>(v22270)
  t1634 = extract<23:16>(v22270)
  t1635 = extract<15:8>(v22270)
  t1636 = (v22270 + v21752)
  t1637 = extract<63:56>(v22287)
  t1638 = extract<55:48>(v22287)
  t1639 = extract<47:40>(v22287)
  t1640 = extract<39:32>(v22287)
  t1641 = extract<31:24>(v22286)
  t1642 = extract<23:16>(v22286)
  t1643 = extract<15:8>(v22286)
  t1644 = (v22261 + extract<31:0>(v21208))
  t1645 = (v22306 + extract<31:0>(v21606))
  t1646 = (v22315 + v21987)
  t1647 = (extract<31:0>(v22333) + extract<31:0>(v22056))
  t1648 = (v22324 + v22335)
  t1649 = (v20685 >> 0x9)
  t1650 = extract<31:0>((v22345 + v22287))
  t1651 = extract<31:0>((v22356 + (v22364 * 0x2)))
  t1652 = (v22366 & v22151)
  t1653 = extract<31:0>(v22139)
  t1654 = (v22377 & extract<31:0>(v20287))
  t1655 = (v22380 | extract<31:0>(v22123))
  t1656 = (v22369 + v22388)
  t1657 = (v22069 - v22396)
  t1658 = extract<63:56>(v22408)
  t1659 = extract<55:48>(v22408)
  t1660 = extract<47:40>(v22408)
  t1661 = extract<39:32>(v22408)
  t1662 = extract<31:24>(v22407)
  t1663 = extract<23:16>(v22407)
  t1664 = extract<15:8>(v22407)
  t1665 = (v22407 << 0x14)
  t1666 = (v20769 & 0xfffff)
  t1667 = (v22441 | v22429)
  t1668 = extract<63:56>(v22450)
  t1669 = extract<55:48>(v22450)
  t1670 = extract<47:40>(v22450)
  t1671 = extract<39:32>(v22450)
  t1672 = extract<31:24>(v22449)
  t1673 = extract<23:16>(v22449)
  t1674 = extract<15:8>(v22449)
  t1675 = (v19501 >> 0x1e)
  t1676 = (v22207 & 0x3ff)
  t1677 = extract<31:24>((v22270 & 0x3ff))
  t1678 = extract<23:16>((v22270 & 0x3ff))
  t1679 = extract<15:8>((v22270 & 0x3ff))
  t1680 = (v22270 & 0x3ff)
  t1681 = (v22363 & 0x3ff)
  t1682 = (v22407 & 0x3ff)
  t1683 = extract<31:24>(v22529)
  t1684 = extract<23:16>(v22529)
  t1685 = extract<15:8>(v22529)
  t1686 = -(extract<15:0>(v21684))
  t1687 = (v22039 + v22363)
  t1688 = (v22627 & 0x3ff)
  t1689 = (extract<15:0>(v21684) - extract<15:0>(v22093))
  t1690 = (v22396 & 0x3ff)
  t1691 = (extract<15:0>(v22529) - extract<15:0>(v22093))
  t1692 = (v19278 >> 0x1e)
  t1693 = (v22713 * v19328)
  t1694 = (v20797 * v19399)
  t1695 = (v22728 + v22721)
  t1696 = (v20814 >> 0x5)
  t1697 = (v22744 + v22733)
  t1698 = (v20546 >> 0x5)
  t1699 = (v22765 + v22752)
  t1700 = (v20112 * v19903)
  t1701 = (v20477 * v20037)
  t1702 = (v22793 + v22773)
  t1703 = (v22798 + v22786)
  t1704 = (v20968 >> 0x5)
  t1705 = (extract<15:0>(v22497) - extract<15:0>(v20489))
  t1706 = extract<31:0>(v22845)
  t1707 = (v22207 + v20828)
  t1708 = (v21049 >> 0x5)
  t1709 = (v22858 & 0x3ff)
  t1710 = (extract<15:0>(v22879) - extract<15:0>(v22497))
  t1711 = extract<31:0>(v22897)
  t1712 = (v20982 + v20858)
  t1713 = (v22912 & 0x3ff)
  t1714 = (extract<15:0>(v20858) - extract<15:0>(v22923))
  t1715 = extract<31:0>((v22913 + v22948))
  t1716 = (v22950 & 0x3ff)
  t1717 = (extract<15:0>(v22953) - extract<15:0>(v22923))
  t1718 = (v21809 * v19372)
  t1719 = (v21703 * v19777)
  t1720 = (v22986 + v22979)
  t1721 = (v22991 + extract<31:0>(v22969))
  t1722 = (v21824 >> 0x5)
  t1723 = (v21738 >> 0x5)
  t1724 = (v23023 + v23013)
  t1725 = (v23031 + v23000)
  t1726 = extract<31:24>(v23040)
  t1727 = extract<23:16>(v23040)
  t1728 = extract<15:8>(v23040)
  t1729 = (((((v22581 == 1) ? 0x1 : 0x0) & ((((~(v21091) & ~(v21095)) == 1) ? 0x1 : 0x0) | (((v21134 == 1) ? 0x1 : 0x0) & v19825))) | (((~(v22548) & ~(v22552)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v22470))
  t1730 = zext<?>(v23056)
  t1731 = (v23057 & 0x3)
  t1732 = (v23062 * v19318)
  t1733 = (v22232 + concat(v20960, v20961, v20962, v20963))
  t1734 = (v23077 + extract<31:0>(v21208))
  t1735 = (v23086 + concat(v21801, v21802, v21803, v21804))
  t1736 = (v23095 & 0x3ff)
  t1737 = (extract<15:0>(v22879) - extract<15:0>(v23106))
  t1738 = (v22286 & 0x3ff)
  t1739 = (extract<15:0>(v23150) - extract<15:0>(v23135))
  t1740 = (v20914 + v20887)
  t1741 = (v23165 + v21028)
  t1742 = (v23174 + v22912)
  t1743 = (v23183 + v21061)
  t1744 = (v23192 + extract<31:0>(v21606))
  t1745 = (v23201 + extract<31:0>(v21632))
  t1746 = (v23210 + concat(v22063, v22064, v22065, v22066))
  t1747 = (v23219 & 0x3ff)
  t1748 = (extract<15:0>(v22953) - extract<15:0>(v23228))
  t1749 = (v22344 & 0x3ff)
  t1750 = (extract<15:0>(v23228) - extract<15:0>(v23253))
  t1751 = (extract<15:0>(v23135) - extract<15:0>(v22519))
  t1752 = (extract<15:0>(v23150) - extract<15:0>(v21722))
  t1753 = (extract<31:0>(v23305) + v23070)
  t1754 = (extract<31:0>(v23251) + extract<31:0>(v23161))
  t1755 = (v23322 + v23313)
  t1756 = (extract<31:0>(v23295) + extract<31:0>(v23278))
  t1757 = (v23340 + v23331)
  t1758 = (v21684 >> 0x9)
  t1759 = extract<31:0>((v23058 + v23058))
  t1760 = (v22519 >> 0x9)
  t1761 = extract<31:0>((v23350 + v23350))
  t1762 = (((((((~(v22656) & ~(v22660)) == 1) ? 0x1 : 0x0) | (((v22641 == 1) ? 0x1 : 0x0) & ((((~(v21916) & ~(v21920)) == 1) ? 0x1 : 0x0) | (((v21882 == 1) ? 0x1 : 0x0) & v20241)))) + v23056) + extract<7:0>(v23349)) - (((extract<7:0>(v23378) | extract<7:0>((v23350 + v23350))) & (extract<7:0>(v23360) | extract<7:0>((v23058 + v23058)))) + ((((~(v22703) & ~(v22707)) == 1) ? 0x1 : 0x0) | (((v22690 == 1) ? 0x1 : 0x0) & ((((~(v22117) & ~(v22121)) == 1) ? 0x1 : 0x0) | (((v22137 == 1) ? 0x1 : 0x0) & v20293))))))
  t1763 = zext<?>(v23435)
  t1764 = extract<63:56>(v23437)
  t1765 = extract<55:48>(v23437)
  t1766 = extract<47:40>(v23437)
  t1767 = extract<39:32>(v23437)
  t1768 = extract<31:24>(v23436)
  t1769 = extract<23:16>(v23436)
  t1770 = extract<15:8>(v23436)
  t1771 = (v23436 << 0x1e)
  t1772 = (v22449 & 0x3fffffff)
  t1773 = (v23462 | v23450)
  t1774 = (v23470 >> (zext<32>(((extract<7:0>(v17992) ^ 0xcc) + 0x22)) & 0x1f))
  t1775 = extract<31:0>((v23481 + v23488))
  t1776 = (v19479 & v23480)
  t1777 = (v23493 + v23493)
  t1778 = (v23490 - v23503)
  t1779 = (v23514 & 0x3ff)
  t1780 = extract<63:56>(v23526)
  t1781 = extract<55:48>(v23526)
  t1782 = extract<47:40>(v23526)
  t1783 = extract<39:32>(v23526)
  t1784 = extract<31:24>(v23525)
  t1785 = extract<23:16>(v23525)
  t1786 = extract<15:8>(v23525)
  t1787 = (0x7b893a55 << (zext<32>(((extract<7:0>(v17992) ^ 0x10) + 0xd2)) & 0x1f))
  t1788 = extract<31:24>(v23565)
  t1789 = extract<23:16>(v23565)
  t1790 = extract<15:8>(v23565)
  t1791 = (v23565 & 0x1f)
  t1792 = extract<31:24>(v23584)
  t1793 = extract<23:16>(v23584)
  t1794 = extract<15:8>(v23584)
  t1795 = (v23514 & 0x1f)
  t1796 = extract<31:24>(v23601)
  t1797 = extract<23:16>(v23601)
  t1798 = extract<15:8>(v23601)
  t1799 = (v23601 * v23584)
  t1800 = (v23525 >> 0x5)
  t1801 = extract<31:24>(v23625)
  t1802 = extract<23:16>(v23625)
  t1803 = extract<15:8>(v23625)
  t1804 = (v23625 * v23584)
  t1805 = (v23642 << 0x5)
  t1806 = (v23565 >> 0x5)
  t1807 = (v23659 & 0x1f)
  t1808 = extract<31:24>(v23667)
  t1809 = extract<23:16>(v23667)
  t1810 = extract<15:8>(v23667)
  t1811 = (v23601 * v23667)
  t1812 = (v23682 << 0x5)
  t1813 = (v23649 + v23620)
  t1814 = (v23697 + v23689)
  t1815 = extract<31:0>((v23709 + v23515))
  t1816 = (v23708 & v23514)
  t1817 = (v23722 + v23722)
  t1818 = (v23717 - v23730)
  t1819 = (v19622 >> 0x9)
  t1820 = extract<31:0>((v23757 + (v23764 * 0x2)))
  t1821 = extract<63:56>(v23501)
  t1822 = extract<55:48>(v23501)
  t1823 = extract<47:40>(v23501)
  t1824 = extract<39:32>(v23501)
  t1825 = extract<31:24>(v23480)
  t1826 = extract<23:16>(v23480)
  t1827 = extract<15:8>(v23480)
  t1828 = (v23480 >> 0x9)
  t1829 = (v23784 & v23766)
  t1830 = extract<31:24>(v23792)
  t1831 = extract<23:16>(v23792)
  t1832 = extract<15:8>(v23792)
  t1833 = (v23490 & 0x3ff)
  t1834 = (v23697 & 0x3ff)
  t1835 = extract<31:24>(v23819)
  t1836 = extract<23:16>(v23819)
  t1837 = extract<15:8>(v23819)
  t1838 = (v23717 & 0x3ff)
  t1839 = extract<31:24>(v23834)
  t1840 = extract<23:16>(v23834)
  t1841 = extract<15:8>(v23834)
  t1842 = (v23708 & 0x3ff)
  t1843 = (v23741 & 0x3ff)
  t1844 = extract<31:24>(v23857)
  t1845 = extract<23:16>(v23857)
  t1846 = extract<15:8>(v23857)
  t1847 = (v23480 >> 0xa)
  t1848 = extract<63:56>(v23877)
  t1849 = extract<55:48>(v23877)
  t1850 = extract<47:40>(v23877)
  t1851 = extract<39:32>(v23877)
  t1852 = extract<31:24>(v23876)
  t1853 = extract<23:16>(v23876)
  t1854 = extract<15:8>(v23876)
  t1855 = (extract<15:0>(v19622) - extract<15:0>(v23811))
  t1856 = extract<31:0>((v23877 + v23764))
  t1857 = (((~(v23904) & ~(v23908)) == 1) ? 0x1 : 0x0)
  t1858 = extract<31:0>(v23913)
  t1859 = (v23910 + extract<31:0>(v23913))
  t1860 = (v23922 - v23792)
  t1861 = (v23565 >> 0xa)
  t1862 = (v23946 & 0x1f)
  t1863 = (v23601 * v23954)
  t1864 = extract<63:56>(v23967)
  t1865 = extract<55:48>(v23967)
  t1866 = extract<47:40>(v23967)
  t1867 = extract<39:32>(v23967)
  t1868 = extract<31:24>(v23966)
  t1869 = extract<23:16>(v23966)
  t1870 = extract<15:8>(v23966)
  t1871 = extract<31:24>(v23954)
  t1872 = extract<23:16>(v23954)
  t1873 = extract<15:8>(v23954)
  t1874 = (v23625 * v23667)
  t1875 = (v23966 + v23933)
  t1876 = (v23998 + v23993)
  t1877 = (v23642 >> 0x5)
  t1878 = (v23625 * v23954)
  t1879 = extract<63:56>(v24025)
  t1880 = extract<55:48>(v24025)
  t1881 = extract<47:40>(v24025)
  t1882 = extract<39:32>(v24025)
  t1883 = extract<31:24>(v24024)
  t1884 = extract<23:16>(v24024)
  t1885 = extract<15:8>(v24024)
  t1886 = (v24024 << 0x5)
  t1887 = (v24007 + v24016)
  t1888 = (v24050 + v24042)
  t1889 = (v23922 & 0x3ff)
  t1890 = extract<31:24>(v24070)
  t1891 = extract<23:16>(v24070)
  t1892 = extract<15:8>(v24070)
  t1893 = (v23682 >> 0x5)
  t1894 = (v23565 >> 0xf)
  t1895 = (v24093 & 0x1f)
  t1896 = extract<31:24>(v24101)
  t1897 = extract<23:16>(v24101)
  t1898 = extract<15:8>(v24101)
  t1899 = extract<7:0>(v24101)
  t1900 = (v23601 * v24101)
  t1901 = extract<31:24>(v24116)
  t1902 = extract<23:16>(v24116)
  t1903 = extract<15:8>(v24116)
  t1904 = (v24116 << 0x5)
  t1905 = extract<31:24>(v24128)
  t1906 = extract<23:16>(v24128)
  t1907 = extract<15:8>(v24128)
  t1908 = (v24085 + v24128)
  t1909 = (v24059 + v24143)
  t1910 = (extract<15:0>(v23525) - extract<15:0>(v23811))
  t1911 = (((~(v24170) & ~(v24174)) == 1) ? 0x1 : 0x0)
  t1912 = extract<31:0>(v24176)
  t1913 = (v24152 - extract<31:0>(v24176))
  t1914 = (extract<15:0>(v23620) - extract<15:0>(v23819))
  t1915 = (v23933 - extract<31:0>(v24176))
  t1916 = extract<63:56>(v24214)
  t1917 = extract<55:48>(v24214)
  t1918 = extract<47:40>(v24214)
  t1919 = extract<39:32>(v24214)
  t1920 = extract<31:24>(v24213)
  t1921 = extract<23:16>(v24213)
  t1922 = extract<15:8>(v24213)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14000f8d9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f8fb72: mov rbp, rsp
    rbp = v2809;

    // 0x140f8fb7c: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140f8fb8b: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140f8fb93: mov r13, qword ptr [r12 + 0x1b0]
    r13 = v2770;

    // 0x140f8fbbf: mov rdi, rsi
    rdi = v2879;

    // 0x140f8fbff: mov rsi, rdx
    rsi = v2844;

    // 0x140f8fc17: mov rax, rsi
    rax = v2968;

    // 0x140f8fc1d: mov rdi, rax
    rdi = v2979;

    // 0x140f8fc32: mov rax, rcx
    rax = v2961;

    // 0x140f8fc38: add rax, rdi
    rax = v2984;

    // 0x140f8fc65: mov r8, rax
    r8 = v3007;

    // 0x140f8fc6c: mov rsi, rax
    rsi = v3007;

    // 0x140f8fcae: mov r9, rax
    r9 = v3007;

    // 0x140f8fcfc: mov rsi, qword ptr [r12 + 0x1a8]
    rsi = v2755;

    // 0x140f8fd1e: mov rdi, rax
    rdi = v3364;

    // 0x140f8fd2b: mov rdx, rsi
    rdx = v3336;

    // 0x140f8fd35: mov rcx, rdx
    rcx = v3384;

    // 0x140f8fd3c: mov r9, rdx
    r9 = v3384;

    // 0x140f8fd58: mov r11, r9
    r11 = v3445;

    // 0x140f8fd65: mov rdx, rsi
    rdx = v3336;

    // 0x140f8fd6f: mov rcx, rdx
    rcx = v3462;

    // 0x140f8fd76: mov r8, rdx
    r8 = v3462;

    // 0x140f8fd8a: mov r9, rsi
    r9 = v3336;

    // 0x140f8fd94: mov rcx, r9
    rcx = v3502;

    // 0x140f8fd9b: mov r10, r9
    r10 = v3502;

    // 0x140f8fdc0: add rax, qword ptr [r12 + 0x120]
    rax = t1;

    // 0x140f8fe05: mov r9, rsi
    r9 = v3336;

    // 0x140f8fe0f: mov rcx, r9
    rcx = v3652;

    // 0x140f8fe16: mov r10, r9
    r10 = v3652;

    // 0x140f8fe50: mov rcx, rsi
    rcx = v3733;

    // 0x140f8fe57: mov r10, rsi
    r10 = v3733;

    // 0x140f8fe99: mov r8, rsi
    r8 = v3819;

    // 0x140f8fe9c: xor r8, r10
    r8 = v3821;

    // 0x140f8fea3: mov rcx, r8
    rcx = v3832;

    // 0x140f8feaa: mov r9, r8
    r9 = v3832;

    // 0x140f8fec1: mov rbx, rsi
    rbx = v3819;

    // 0x140f8fec4: xor rbx, r11
    rbx = v3868;

    // 0x140f8fecb: mov rcx, rbx
    rcx = v3879;

    // 0x140f8fed2: mov r8, rbx
    r8 = v3879;

    // 0x140f8fef4: mov rbx, rsi
    rbx = v3819;

    // 0x140f8fef7: xor rbx, r11
    rbx = v3930;

    // 0x140f8fefe: mov rcx, rbx
    rcx = v3941;

    // 0x140f8ff05: mov r15, rbx
    r15 = v3941;

    // 0x140f8ff45: xor rsi, r11
    rsi = v4022;

    // 0x140f8ff4c: mov rcx, rsi
    rcx = v4031;

    // 0x140f8ff53: mov rbx, rsi
    rbx = v4031;

    // 0x140f8ffce: mov rsi, rax
    rsi = v4187;

    // 0x140f8ffd8: mov rcx, rsi
    rcx = v4200;

    // 0x140f8ffdf: mov rdi, rsi
    rdi = v4200;

    // 0x140f8fff6: mov r10, rax
    r10 = v4187;

    // 0x140f90000: mov rcx, r10
    rcx = v4247;

    // 0x140f90007: mov rsi, r10
    rsi = v4247;

    // 0x140f90029: mov r9, rax
    r9 = v4187;

    // 0x140f90033: mov rcx, r9
    rcx = v4309;

    // 0x140f9003a: mov r10, r9
    r10 = v4309;

    // 0x140f90075: mov r9, rax
    r9 = v4187;

    // 0x140f90086: mov rcx, r9
    rcx = v4403;

    // 0x140f9008d: mov r10, r9
    r10 = v4403;

    // 0x140f900c5: sub rdi, r14
    rdi = v4479;

    // 0x140f900c8: imul rdi, r9
    rdi = v4481;

    // 0x140f900dd: mov r9, rcx
    r9 = v4508;

    // 0x140f900f1: mov r8, rax
    r8 = v4187;

    // 0x140f900fb: mov rcx, r8
    rcx = v4539;

    // 0x140f90102: mov rax, r8
    rax = v4539;

    // 0x140f9011d: add rdi, r14
    rdi = v4489;

    // 0x140f90120: mov rcx, rax
    rcx = v4579;

    // 0x140f90159: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2742;

    // 0x140f9016b: mov r8, rax
    r8 = v4655;

    // 0x140f9016e: mov r10, rax
    r10 = v4655;

    // 0x140f90178: mov rcx, r8
    rcx = v4670;

    // 0x140f9017f: mov rdx, r8
    rdx = v4670;

    // 0x140f90189: add rbx, rdi
    rbx = v4597;

    // 0x140f9019d: mov rdi, rax
    rdi = v4655;

    // 0x140f901a7: mov rcx, rdi
    rcx = v4729;

    // 0x140f901ae: mov r8, rdi
    r8 = v4729;

    // 0x140f901cf: mov r11, rax
    r11 = v4778;

    // 0x140f901e3: mov rdi, r10
    rdi = v4661;

    // 0x140f901ed: mov rcx, rdi
    rcx = v4809;

    // 0x140f901f4: mov r8, rdi
    r8 = v4809;

    // 0x140f901fb: shr r8, cl
    r8 = v4824;

    // 0x140f90249: mov rcx, r11
    rcx = v4785;

    // 0x140f9025d: mov r15, r10
    r15 = v4661;

    // 0x140f9026b: mov rcx, r10
    rcx = v4969;

    // 0x140f90272: mov r11, r10
    r11 = v4969;

    // 0x140f902ab: mov rsi, rax
    rsi = v5049;

    // 0x140f902bc: mov r8, r15
    r8 = v4949;

    // 0x140f902c6: mov rcx, r8
    rcx = v5080;

    // 0x140f902cd: mov rax, r8
    rax = v5080;

    // 0x140f902e8: mov rdi, rax
    rdi = v5120;

    // 0x140f902ee: sub rdi, r9
    rdi = v5140;

    // 0x140f902f1: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140f90303: mov r11, rax
    r11 = v5156;

    // 0x140f90306: xor r11, r10
    r11 = t2;

    // 0x140f90309: imul r11, r10
    r11 = t3;

    // 0x140f9030d: mov rcx, r11
    rcx = v5169;

    // 0x140f90310: shr rcx, 0x3c
    rcx = t4;

    // 0x140f90314: mov r14, r12
    r14 = v2673;

    // 0x140f90317: mov r12, r11
    r12 = v5169;

    // 0x140f9031a: shr r12, 0x20
    r12 = t5;

    // 0x140f9031e: shr r12, cl
    r12 = t6;

    // 0x140f9032e: xor r12, r11
    r12 = t7;

    // 0x140f90331: imul r12, r10
    r12 = t8;

    // 0x140f9033f: mov r10, rax
    r10 = v5156;

    // 0x140f90342: xor r10, rdi
    r10 = t9;

    // 0x140f90345: imul r10, rdi
    r10 = t10;

    // 0x140f90349: mov rcx, r10
    rcx = v5232;

    // 0x140f9034c: shr rcx, 0x3c
    rcx = t11;

    // 0x140f90350: mov r15, r10
    r15 = v5232;

    // 0x140f90353: shr r15, 0x20
    r15 = t12;

    // 0x140f90357: shr r15, cl
    r15 = t13;

    // 0x140f9035a: xor r15, r10
    r15 = t14;

    // 0x140f9035d: imul r15, rdi
    r15 = t15;

    // 0x140f90361: xor r15, r12
    r15 = t16;

    // 0x140f9036e: xor r11, r15
    r11 = t17;

    // 0x140f9037b: mov r10, rax
    r10 = v5156;

    // 0x140f9037e: xor r10, rdi
    r10 = t18;

    // 0x140f90381: imul r10, rdi
    r10 = t19;

    // 0x140f90385: mov rcx, r10
    rcx = v5299;

    // 0x140f90388: shr rcx, 0x3c
    rcx = t20;

    // 0x140f9038c: mov r15, r10
    r15 = v5299;

    // 0x140f9038f: shr r15, 0x20
    r15 = t21;

    // 0x140f90393: shr r15, cl
    r15 = t22;

    // 0x140f90396: xor r15, r10
    r15 = t23;

    // 0x140f90399: imul r15, rdi
    r15 = t24;

    // 0x140f9039d: xor r15, r12
    r15 = t25;

    // 0x140f903aa: xor rcx, r15
    rcx = t26;

    // 0x140f903b4: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2879;

    // 0x140f903bf: add rdi, rbx
    rdi = v4699;

    // 0x140f903db: or rcx, r11
    rcx = t27;

    // 0x140f903de: sete r11b
    r11 = t28;

    // 0x140f903ec: mov rdx, rax
    rdx = v5156;

    // 0x140f903ef: xor rdx, r15
    rdx = t29;

    // 0x140f903f2: imul rdx, r15
    rdx = t30;

    // 0x140f903f6: mov rcx, rdx
    rcx = v5427;

    // 0x140f903f9: shr rcx, 0x3c
    rcx = t31;

    // 0x140f903fd: mov r13, rdx
    r13 = v5427;

    // 0x140f90400: shr r13, 0x20
    r13 = t32;

    // 0x140f90404: shr r13, cl
    r13 = t33;

    // 0x140f90407: and r11b, sil
    r11 = t34;

    // 0x140f9040a: xor r13, rdx
    r13 = t35;

    // 0x140f9040d: imul r13, r15
    r13 = t36;

    // 0x140f90411: xor r13, r12
    r13 = t37;

    // 0x140f90424: sete r15b
    r15 = t38;

    // 0x140f90432: xor rax, rdx
    rax = t39;

    // 0x140f90435: imul rax, rdx
    rax = t40;

    // 0x140f90439: mov rcx, rax
    rcx = v5509;

    // 0x140f9043c: shr rcx, 0x3c
    rcx = t41;

    // 0x140f90440: mov rsi, rax
    rsi = v5509;

    // 0x140f90443: shr rsi, 0x20
    rsi = t42;

    // 0x140f90447: shr rsi, cl
    rsi = t43;

    // 0x140f90451: xor rsi, rax
    rsi = t44;

    // 0x140f90454: imul rsi, rdx
    rsi = t45;

    // 0x140f90458: xor rsi, r12
    rsi = t46;

    // 0x140f90462: mov rax, rsi
    rax = v5558;

    // 0x140f90465: sub rax, rbx
    rax = t47;

    // 0x140f90468: sub rax, r9
    rax = v5578;

    // 0x140f9046b: sub rax, r8
    rax = v5586;

    // 0x140f9046e: sub rax, r10
    rax = v5594;

    // 0x140f9047b: add rcx, rax
    rcx = t48;

    // 0x140f9047e: mov rax, qword ptr [r14]
    rax = v2710;

    // 0x140f9048b: add rdi, r10
    rdi = v5633;

    // 0x140f9049f: add rax, rcx
    rax = v5651;

    // 0x140f904a2: mov rbx, rax
    rbx = v5663;

    // 0x140f904ac: mov r8, qword ptr [r14 + 0x198]
    r8 = v2729;

    // 0x140f904f0: mov r10, rcx
    r10 = v5795;

    // 0x140f904f7: or r10, rdi
    r10 = v5752;

    // 0x140f90517: mov rax, qword ptr [r14 + 8]
    rax = v2048;

    // 0x140f9051b: mov rcx, qword ptr [r14 + 0x30]
    rcx = v2050;

    // 0x140f9051f: mov r9, qword ptr [r14 + 0x50]
    r9 = v2054;

    // 0x140f9052a: mov r9, qword ptr [r14 + 0xc0]
    r9 = v2390;

    // 0x140f90538: mov r9, qword ptr [r14 + 0x170]
    r9 = v2049;

    // 0x140f9054d: mov r11, qword ptr [rbp - 0x38]
    r11 = v2931;

    // 0x140f90551: mov r14, qword ptr [rbp - 0x18]
    r14 = v3420;

    // 0x140f90585: mov r10, r13
    r10 = v5980;

    // 0x140f9058c: or rdi, r10
    rdi = v5990;

    // 0x140f905b3: btr rdi, 0x3f
    rdi = v6006;

    // 0x140f905b8: or rdi, rdx
    rdi = v6077;

    // 0x140f905bb: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4919;

    // 0x140f905bf: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4461;

    // 0x140f905c6: or rsi, r10
    rsi = v6088;

    // 0x140f905c9: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4508;

    // 0x140f905d0: or rsi, r12
    rsi = v6090;

    // 0x140f905d3: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5049;

    // 0x140f905d7: or rdx, rsi
    rdx = v6099;

    // 0x140f905da: mov r13, rsi
    r13 = v6099;

    // 0x140f905dd: mov r8, qword ptr [rbp - 0x100]
    r8 = v4132;

    // 0x140f905e4: or rdx, r8
    rdx = v6108;

    // 0x140f905e7: sub rax, rdi
    rax = t49;

    // 0x140f905ea: imul rdx, rax
    rdx = v6126;

    // 0x140f905ee: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3562;

    // 0x140f905f5: sub rsi, rdi
    rsi = t50;

    // 0x140f905f8: sub rsi, rdx
    rsi = t51;

    // 0x140f905fb: mov r9, rsi
    r9 = v6148;

    // 0x140f90608: add rsi, r9
    rsi = t52;

    // 0x140f9060b: add rdi, rdx
    rdi = t53;

    // 0x140f9060e: sub rax, rdx
    rax = t54;

    // 0x140f90611: mov r11, qword ptr [rbp - 0x80]
    r11 = v5390;

    // 0x140f90619: add rdi, rsi
    rdi = v6168;

    // 0x140f9061c: sub rax, rsi
    rax = v6176;

    // 0x140f90623: add rax, rdi
    rax = v6190;

    // 0x140f90630: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2846;

    // 0x140f9063a: sub rcx, rdx
    rcx = t55;

    // 0x140f90647: add rsi, rcx
    rsi = t56;

    // 0x140f90657: mov cl, byte ptr [rbp - 0x48]
    rcx = t57;

    // 0x140f9065a: mov r9b, byte ptr [rbp - 1]
    r9 = t58;

    // 0x140f9065e: or cl, r9b
    rcx = t59;

    // 0x140f9066e: or rcx, r15
    rcx = v6270;

    // 0x140f90675: imul rsi, rcx
    rsi = v6239;

    // 0x140f90679: add rdi, rsi
    rdi = t60;

    // 0x140f9067c: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5025;

    // 0x140f9068a: mov rcx, r15
    rcx = v5540;

    // 0x140f9068d: or rcx, r11
    rcx = v6184;

    // 0x140f90697: mov r15, qword ptr [rbp - 0x78]
    r15 = v5182;

    // 0x140f906a6: setne al
    rax = t61;

    // 0x140f906a9: or al, byte ptr [rbp - 2]
    rax = t61;

    // 0x140f906be: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3804;

    // 0x140f906d4: or rsi, rcx
    rsi = v6447;

    // 0x140f906e1: imul rcx, rsi
    rcx = v6461;

    // 0x140f906fc: mov rcx, r14
    rcx = v6220;

    // 0x140f90713: imul rax, qword ptr [rbp - 0x98]
    rax = v4187;

    // 0x140f90721: mov r11, qword ptr [rbp - 0x10]
    r11 = v5684;

    // 0x140f90725: mov rdx, r11
    rdx = v6527;

    // 0x140f90739: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4661;

    // 0x140f90744: mov rdi, r8
    rdi = v6117;

    // 0x140f9074b: add rcx, rdx
    rcx = v6531;

    // 0x140f90756: mov rax, qword ptr [rbp - 0x68]
    rax = v2844;

    // 0x140f90761: imul r13, rax
    r13 = v6596;

    // 0x140f9076d: sub r11, rax
    r11 = v6590;

    // 0x140f90770: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3420;

    // 0x140f90774: sub rcx, rax
    rcx = v6640;

    // 0x140f90777: mov r8, qword ptr [rbp - 0x90]
    r8 = v5620;

    // 0x140f9079d: sub r8, r15
    r8 = v6660;

    // 0x140f907ad: imul rsi, r10
    rsi = v6700;

    // 0x140f907b5: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4579;

    // 0x140f907cf: mov rdx, r12
    rdx = v6097;

    // 0x140f907da: or rdx, r10
    rdx = v6088;

    // 0x140f907f5: add rax, rsi
    rax = v6781;

    // 0x140f907f8: imul rax, rdx
    rax = v6783;

    // 0x140f907fc: mov r14, rax
    r14 = v6791;

    // 0x140f90806: or r9b, al
    r9 = t58;

    // 0x140f90811: mov r12, qword ptr [rbp - 0x58]
    r12 = v5049;

    // 0x140f90815: mov r9, r11
    r9 = v6632;

    // 0x140f90820: mov rax, rcx
    rax = v6642;

    // 0x140f90823: sub rax, r9
    rax = v6852;

    // 0x140f90826: mov r9, qword ptr [rbp - 0x80]
    r9 = v5390;

    // 0x140f90850: mov r10, qword ptr [rbp - 0x60]
    r10 = v4919;

    // 0x140f90858: sub rsi, r13
    rsi = v6885;

    // 0x140f90862: sub rsi, r11
    rsi = v6909;

    // 0x140f90872: mov rax, r9
    rax = v6862;

    // 0x140f90879: or rax, r10
    rax = v6903;

    // 0x140f9087c: or rax, r12
    rax = v6833;

    // 0x140f90883: or rax, r12
    rax = v6967;

    // 0x140f90895: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5885;

    // 0x140f9089c: imul rdx, r9
    rdx = t62;

    // 0x140f908b2: add rcx, rdx
    rcx = v6982;

    // 0x140f908bf: imul rdx, r9
    rdx = t63;

    // 0x140f908c7: add rax, rdx
    rax = v7006;

    // 0x140f908ca: mov r12, qword ptr [rbp - 0x88]
    r12 = v5540;

    // 0x140f908d5: add rax, rcx
    rax = v6996;

    // 0x140f908d8: mov r9, qword ptr [rbp - 0x78]
    r9 = v5182;

    // 0x140f908e0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6837;

    // 0x140f908e4: add rcx, qword ptr [rbp - 0x30]
    rcx = v6615;

    // 0x140f908e8: mov rax, qword ptr [rbp - 0x68]
    rax = v6596;

    // 0x140f908f3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6864;

    // 0x140f908f7: sub rax, rdx
    rax = v7061;

    // 0x140f908fa: add rcx, rdx
    rcx = v7077;

    // 0x140f90901: add rcx, rax
    rcx = v7095;

    // 0x140f9090b: mov rax, qword ptr [rbp - 0x98]
    rax = v4187;

    // 0x140f90912: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5911;

    // 0x140f90919: sub rcx, rax
    rcx = t64;

    // 0x140f9091c: imul rcx, qword ptr [rbp - 0x48]
    rcx = v7122;

    // 0x140f90921: add rcx, rax
    rcx = t65;

    // 0x140f9092b: mov r12, r9
    r12 = v7036;

    // 0x140f9092e: mov r9, qword ptr [rbp - 0x20]
    r9 = v6708;

    // 0x140f90932: add r15, r9
    r15 = v7155;

    // 0x140f90935: mov rax, qword ptr [rbp - 0x38]
    rax = v6490;

    // 0x140f9093f: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6753;

    // 0x140f90943: sub rax, rdx
    rax = v7175;

    // 0x140f90946: mov rcx, rax
    rcx = v7185;

    // 0x140f9095a: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5120;

    // 0x140f90967: mov r10, r9
    r10 = v7155;

    // 0x140f9096a: sub rcx, rdx
    rcx = v7219;

    // 0x140f9096d: mov r9, rdx
    r9 = v7183;

    // 0x140f90970: sub rcx, rax
    rcx = v7229;

    // 0x140f90973: mov rdx, rcx
    rdx = v7239;

    // 0x140f90988: add r8, qword ptr [rbp - 0xf8]
    r8 = t66;

    // 0x140f9098f: sub r8, r10
    r8 = t67;

    // 0x140f90992: sub r8, r9
    r8 = v7271;

    // 0x140f90995: sub r8, rax
    r8 = v7279;

    // 0x140f90998: sub r8, rcx
    r8 = v7287;

    // 0x140f909a5: add rdx, r8
    rdx = t68;

    // 0x140f909b2: add rbx, r9
    rbx = v7321;

    // 0x140f909b5: add rbx, rax
    rbx = v7329;

    // 0x140f909b8: add rbx, rcx
    rbx = v7337;

    // 0x140f909c8: mov r8, qword ptr [rbp - 0x88]
    r8 = v5540;

    // 0x140f909d3: add rax, rdx
    rax = v7355;

    // 0x140f909de: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5620;

    // 0x140f909e5: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5898;

    // 0x140f90a04: add rax, rcx
    rax = v7402;

    // 0x140f90a0f: sub rsi, r14
    rsi = v6929;

    // 0x140f90a23: add rdi, rdx
    rdi = v7390;

    // 0x140f90a2a: add rdi, r13
    rdi = v7463;

    // 0x140f90a2d: add rdi, r11
    rdi = v7471;

    // 0x140f90a30: add rdi, r14
    rdi = v7479;

    // 0x140f90a33: add rdi, rax
    rdi = v7487;

    // 0x140f90a51: pop rbp
    rbp = v2057;

    // 0x141a1ee0f: mov rbp, rsp
    rbp = v7534;

    // 0x141a1ee12: sub rsp, 0x430
    rsp = 0x7fff001fea00;

    // 0x141a1ee19: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141a1ee21: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x141a1ee29: mov rdx, qword ptr [r12 + 0x198]
    rdx = v7369;

    // 0x141a1ee4c: mov rax, rdi
    rax = v7558;

    // 0x141a1ee4f: mov r9, rdi
    r9 = v7558;

    // 0x141a1ee56: sub rax, rcx
    rax = t69;

    // 0x141a1ee59: mov rdi, rcx
    rdi = v7581;

    // 0x141a1ee69: add rcx, rax
    rcx = t70;

    // 0x141a1ee76: add r8, rcx
    r8 = t71;

    // 0x141a1eeae: add rcx, rax
    rcx = t72;

    // 0x141a1eebb: add rax, rcx
    rax = t73;

    // 0x141a1eec5: mov rcx, rsi
    rcx = v7556;

    // 0x141a1ef2a: mov rbx, rdi
    rbx = v7819;

    // 0x141a1efa7: sub rsi, r9
    rsi = t74;

    // 0x141a1efbe: add rax, rsi
    rax = t75;

    // 0x141a1efc1: sub rax, r11
    rax = t76;

    // 0x141a1efd5: add r15, rax
    r15 = t77;

    // 0x141a1efd8: mov rax, qword ptr [r12 + 0xf0]
    rax = v7099;

    // 0x141a1f002: mov r14, rdx
    r14 = v8047;

    // 0x141a1f005: xor r14, rdi
    r14 = v8049;

    // 0x141a1f00c: mov rcx, r14
    rcx = v8060;

    // 0x141a1f013: mov r13, r14
    r13 = v8060;

    // 0x141a1f02e: mov r12, rdx
    r12 = v8047;

    // 0x141a1f031: xor r12, rsi
    r12 = v8089;

    // 0x141a1f038: mov rcx, r12
    rcx = v8111;

    // 0x141a1f03f: mov rax, r12
    rax = v8111;

    // 0x141a1f071: mov r14, rdx
    r14 = v8047;

    // 0x141a1f074: xor r14, rdi
    r14 = v8178;

    // 0x141a1f07b: mov rcx, r14
    rcx = v8189;

    // 0x141a1f082: mov r12, r14
    r12 = v8189;

    // 0x141a1f0b0: xor rdx, rsi
    rdx = v8252;

    // 0x141a1f0b7: mov rcx, rdx
    rcx = v8261;

    // 0x141a1f0be: mov rdi, rdx
    rdi = v8261;

    // 0x141a1f0df: mov rsi, r10
    rsi = v7579;

    // 0x141a1f0e9: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v7627;

    // 0x141a1f0f0: imul r9, r10
    r9 = v8330;

    // 0x141a1f0f4: mov r10, qword ptr [rbp - 0x198]
    r10 = v7695;

    // 0x141a1f0fb: imul r10, rsi
    r10 = v8336;

    // 0x141a1f0ff: mov rdx, qword ptr [rbp - 8]
    rdx = v7743;

    // 0x141a1f103: imul rdx, rsi
    rdx = v8342;

    // 0x141a1f10b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7781;

    // 0x141a1f10f: imul rcx, rsi
    rcx = v8359;

    // 0x141a1f117: imul rbx, rsi
    rbx = v7827;

    // 0x141a1f122: mov rdx, qword ptr [rbp - 0x108]
    rdx = v7848;

    // 0x141a1f129: imul rdx, rsi
    rdx = v8391;

    // 0x141a1f134: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7886;

    // 0x141a1f138: imul rcx, rsi
    rcx = v8408;

    // 0x141a1f140: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7924;

    // 0x141a1f144: imul rcx, rsi
    rcx = v8425;

    // 0x141a1f14c: imul r15, rsi
    r15 = v8020;

    // 0x141a1f15a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7558;

    // 0x141a1f15e: add rdx, rcx
    rdx = t78;

    // 0x141a1f161: add rdx, r11
    rdx = t79;

    // 0x141a1f183: sub r14, rcx
    r14 = t80;

    // 0x141a1f1df: mov rax, qword ptr [rbp - 0x2f8]
    rax = v7153;

    // 0x141a1f1e6: mov rdx, qword ptr [rax]
    rdx = v5671;

    // 0x141a1f1f0: mov rdx, qword ptr [rax + 0x30]
    rdx = v6310;

    // 0x141a1f1fb: mov rdx, qword ptr [rax + 0x48]
    rdx = v6508;

    // 0x141a1f206: mov rdx, qword ptr [rax + 0x50]
    rdx = v7028;

    // 0x141a1f211: mov rdx, qword ptr [rax + 0x88]
    rdx = v2058;

    // 0x141a1f21c: mov rdx, qword ptr [rax + 0xc0]
    rdx = v2390;

    // 0x141a1f246: mov rdx, qword ptr [rax + 0xe8]
    rdx = v2051;

    // 0x141a1f254: mov rdx, qword ptr [rax + 0xf8]
    rdx = v2053;

    // 0x141a1f262: mov rdx, qword ptr [rax + 0x100]
    rdx = v2055;

    // 0x141a1f27e: mov rdx, qword ptr [rax + 0x150]
    rdx = v2403;

    // 0x141a1f28c: mov rdx, qword ptr [rax + 0x158]
    rdx = v2059;

    // 0x141a1f29a: mov rax, qword ptr [rax + 0x170]
    rax = v7134;

    // 0x141a1f2af: mov rax, qword ptr [rbp - 0x1a8]
    rax = v7657;

    // 0x141a1f2d4: movdqu xmm0, xmmword ptr [r10 + rdi]
    zmm0 = 0x0;

    // 0x141a1f31c: lea rax, [rcx + r14]
    rax = t81;

    // 0x141a1f324: mov rdx, rdi
    rdx = v8822;

    // 0x141a1f327: mov rsi, rdi
    rsi = v8822;

    // 0x141a1f32a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7558;

    // 0x141a1f32e: sub rsi, rdi
    rsi = t82;

    // 0x141a1f338: add rcx, rsi
    rcx = t83;

    // 0x141a1f33b: sub rcx, rax
    rcx = v9041;

    // 0x141a1f33e: add r11, rdi
    r11 = t84;

    // 0x141a1f341: add r11, rax
    r11 = v9057;

    // 0x141a1f344: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v9049;

    // 0x141a1f34c: add r11, rcx
    r11 = t85;

    // 0x141a1f356: mov rax, qword ptr [rbp - 8]
    rax = v8344;

    // 0x141a1f365: mov rax, qword ptr [rbp - 0x18]
    rax = v8361;

    // 0x141a1f374: mov rax, qword ptr [rbp - 0x100]
    rax = v8376;

    // 0x141a1f386: mov rax, qword ptr [rbp - 0x108]
    rax = v8393;

    // 0x141a1f398: mov rax, qword ptr [rbp - 0x38]
    rax = v8410;

    // 0x141a1f3a7: mov rax, qword ptr [rbp - 0x20]
    rax = v8427;

    // 0x141a1f3b6: mov rax, qword ptr [rbp - 0x1a0]
    rax = v8458;

    // 0x141a1f3f2: mov r14, rsi
    r14 = v9229;

    // 0x141a1f41b: mov r10, rdx
    r10 = v9203;

    // 0x141a1f423: mov r8, rcx
    r8 = v9316;

    // 0x141a1f439: mov r11, r10
    r11 = v9314;

    // 0x141a1f495: mov r10, r9
    r10 = v9495;

    // 0x141a1f4b4: mov r13, r9
    r13 = v9544;

    // 0x141a1f5ca: mov r9, rcx
    r9 = v9957;

    // 0x141a1f5fb: mov rax, r9
    rax = v10034;

    // 0x141a1f6d3: mov rdi, qword ptr [rbp - 0x2c0]
    rdi = v9314;

    // 0x141a1f6e5: mov r8, qword ptr [rbp - 0x348]
    r8 = v9255;

    // 0x141a1f79a: mov rax, qword ptr [rbp - 8]
    rax = v10069;

    // 0x141a1f7a4: mov r9, rax
    r9 = v10663;

    // 0x141a1f7f3: mov rax, qword ptr [rbp - 0x18]
    rax = v10268;

    // 0x141a1f804: mov rdx, rax
    rdx = v10781;

    // 0x141a1f84e: mov rcx, qword ptr [rbp - 0x188]
    rcx = v10197;

    // 0x141a1f860: mov r13, rax
    r13 = v10924;

    // 0x141a1f8d0: mov r11, qword ptr [rbp - 0x20]
    r11 = v10096;

    // 0x141a1f8f1: mov r15, r13
    r15 = v11065;

    // 0x141a1f93b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10781;

    // 0x141a1f95b: mov rdi, qword ptr [rbp - 0x48]
    rdi = v10224;

    // 0x141a1f95f: mov rcx, qword ptr [rbp - 8]
    rcx = v10663;

    // 0x141a1f9e2: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v10126;

    // 0x141a1f9e9: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10096;

    // 0x141a1fa16: mov rdi, r15
    rdi = v11194;

    // 0x141a1fadd: mov rbx, qword ptr [rbp - 0x90]
    rbx = v11688;

    // 0x141a1fb45: mov r13, qword ptr [rbp - 0x60]
    r13 = v11719;

    // 0x141a1fb76: mov r10, rbx
    r10 = v11929;

    // 0x141a1fb93: mov r14, qword ptr [rbp - 0x18]
    r14 = v11933;

    // 0x141a1fda9: mov r9, qword ptr [rbp - 0x18]
    r9 = v12268;

    // 0x141a1fe9c: mov r10, qword ptr [rbp - 8]
    r10 = v12748;

    // 0x141a1ff30: mov rsi, qword ptr [rbp - 0x340]
    rsi = v8809;

    // 0x141a1ff37: imul rax, rsi
    rax = t86;

    // 0x141a1ff45: add rcx, rax
    rcx = t87;

    // 0x141a1ff59: mov rdx, qword ptr [rbp - 0x198]
    rdx = v8488;

    // 0x141a1ff60: add rdx, rcx
    rdx = t88;

    // 0x141a1ff63: sub rdx, rax
    rdx = t89;

    // 0x141a1ff66: add rcx, qword ptr [rbp - 0x190]
    rcx = t90;

    // 0x141a1ff6d: sub rcx, rax
    rcx = t91;

    // 0x141a1ff7a: add r13, qword ptr [rbp - 0x30]
    r13 = t92;

    // 0x141a1ff7e: add r13, rax
    r13 = t93;

    // 0x141a1ff8e: imul rax, rsi
    rax = t94;

    // 0x141a1ff96: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v8997;

    // 0x141a1ffa1: sub rcx, rdx
    rcx = v13627;

    // 0x141a1ffa4: add rax, r13
    rax = t95;

    // 0x141a1ffa7: add rdx, rax
    rdx = v13691;

    // 0x141a1ffaa: mov r15, qword ptr [rbp - 0xb0]
    r15 = v7579;

    // 0x141a1ffb1: imul rcx, r15
    rcx = v13683;

    // 0x141a1ffb5: mov rdi, qword ptr [rbp - 0x108]
    rdi = v9188;

    // 0x141a1ffc7: mov rax, qword ptr [rbp - 0x2e8]
    rax = v8043;

    // 0x141a1ffd4: mov r8, rdi
    r8 = v13713;

    // 0x141a1ffd7: mov r10, rdi
    r10 = v13713;

    // 0x141a1ffec: mov r14, rax
    r14 = v13726;

    // 0x141a20005: or rsi, r8
    rsi = v13805;

    // 0x141a2000b: mov r8, r10
    r8 = v13739;

    // 0x141a20022: mov r12, qword ptr [rbp - 0xf8]
    r12 = v9077;

    // 0x141a20029: mov rbx, qword ptr [rbp - 8]
    rbx = v13556;

    // 0x141a2005a: or rsi, rcx
    rsi = v13905;

    // 0x141a20064: sub rax, rsi
    rax = v13928;

    // 0x141a20072: sub rdx, rsi
    rdx = v13942;

    // 0x141a20075: add rsi, rax
    rsi = v13938;

    // 0x141a20078: sub rdx, rax
    rdx = v13944;

    // 0x141a20083: mov rdi, rbx
    rdi = v13854;

    // 0x141a20091: mov r10, rdi
    r10 = v13972;

    // 0x141a200a0: imul rdx, r15
    rdx = v13960;

    // 0x141a200b1: mov r14, r9
    r14 = v13863;

    // 0x141a201b4: mov rdi, qword ptr [rbp - 0x198]
    rdi = v8488;

    // 0x141a201bb: lea rdx, [rax + rdi]
    rdx = t96;

    // 0x141a201bf: add rax, qword ptr [rbp - 0x190]
    rax = t97;

    // 0x141a201c6: mov r12, qword ptr [rbp - 0x1a8]
    r12 = v8997;

    // 0x141a201d1: sub rax, rdx
    rax = v14462;

    // 0x141a201d4: add rcx, qword ptr [rbp - 0x30]
    rcx = t98;

    // 0x141a201d8: add rcx, rdx
    rcx = v14484;

    // 0x141a201db: imul rax, r15
    rax = v14476;

    // 0x141a201df: add rcx, rax
    rcx = t99;

    // 0x141a20205: mov r11, rsi
    r11 = v14514;

    // 0x141a20234: mov r14, r8
    r14 = v14608;

    // 0x141a202a9: mov r11, qword ptr [rbp - 0x1e8]
    r11 = v7956;

    // 0x141a202b0: sub rdi, r11
    rdi = t100;

    // 0x141a202bd: add rsi, rdi
    rsi = t101;

    // 0x141a202ca: mov r10, qword ptr [rbp - 0x18]
    r10 = v13662;

    // 0x141a202ce: mov rdx, r10
    rdx = v14816;

    // 0x141a202d1: xor rdx, rdi
    rdx = t102;

    // 0x141a202d4: imul rdx, rdi
    rdx = t103;

    // 0x141a202d8: mov rcx, rdx
    rcx = v14827;

    // 0x141a202db: shr rcx, 0x3c
    rcx = t104;

    // 0x141a202df: mov rax, rdx
    rax = v14827;

    // 0x141a202e2: shr rax, 0x20
    rax = t105;

    // 0x141a202e6: shr rax, cl
    rax = t106;

    // 0x141a202e9: xor rax, rdx
    rax = t107;

    // 0x141a202f6: mov r9, r10
    r9 = v14816;

    // 0x141a202f9: xor r9, r8
    r9 = t108;

    // 0x141a202fc: imul r9, r8
    r9 = t109;

    // 0x141a20300: mov rcx, r9
    rcx = v14874;

    // 0x141a20303: shr rcx, 0x3c
    rcx = t110;

    // 0x141a20307: mov rdx, r9
    rdx = v14874;

    // 0x141a2030a: shr rdx, 0x20
    rdx = t111;

    // 0x141a2030e: shr rdx, cl
    rdx = t112;

    // 0x141a20311: imul rax, rdi
    rax = t113;

    // 0x141a20315: xor rdx, r9
    rdx = t114;

    // 0x141a20318: imul rdx, r8
    rdx = t115;

    // 0x141a2031c: xor rax, rdx
    rax = t116;

    // 0x141a20329: mov r8, r10
    r8 = v14816;

    // 0x141a2032c: xor r8, rdi
    r8 = t117;

    // 0x141a2032f: imul r8, rdi
    r8 = t118;

    // 0x141a20333: mov rcx, r8
    rcx = v14936;

    // 0x141a20336: shr rcx, 0x3c
    rcx = t119;

    // 0x141a2033a: mov r9, r8
    r9 = v14936;

    // 0x141a2033d: shr r9, 0x20
    r9 = t120;

    // 0x141a20341: shr r9, cl
    r9 = t121;

    // 0x141a2034e: xor rcx, rax
    rcx = t122;

    // 0x141a20351: xor r9, r8
    r9 = t123;

    // 0x141a20354: imul r9, rdi
    r9 = t124;

    // 0x141a20358: xor r9, rdx
    r9 = t125;

    // 0x141a20365: xor rdi, r9
    rdi = t126;

    // 0x141a20368: or rdi, rcx
    rdi = t127;

    // 0x141a20375: mov r8, r10
    r8 = v14816;

    // 0x141a20378: mov rbx, r10
    rbx = v14816;

    // 0x141a2037b: xor r8, rax
    r8 = t128;

    // 0x141a2037e: imul r8, rax
    r8 = t129;

    // 0x141a20382: mov rcx, r8
    rcx = v15021;

    // 0x141a20385: shr rcx, 0x3c
    rcx = t130;

    // 0x141a20389: mov r9, r8
    r9 = v15021;

    // 0x141a2038c: shr r9, 0x20
    r9 = t131;

    // 0x141a20390: shr r9, cl
    r9 = t132;

    // 0x141a20393: xor r9, r8
    r9 = t133;

    // 0x141a20396: imul r9, rax
    r9 = t134;

    // 0x141a2039a: xor r9, rdx
    r9 = t135;

    // 0x141a203aa: xor rax, r9
    rax = t136;

    // 0x141a203ad: sete r10b
    r10 = t137;

    // 0x141a203b1: or rax, rdi
    rax = t138;

    // 0x141a203b4: setne al
    rax = t139;

    // 0x141a203b7: or al, r12b
    rax = t139;

    // 0x141a203ba: movzx eax, al
    rax = t140;

    // 0x141a203bd: imul rax, rsi
    rax = t141;

    // 0x141a203cb: mov r8, qword ptr [rbp - 0x158]
    r8 = v7560;

    // 0x141a203d5: add rcx, qword ptr [rbp - 0x280]
    rcx = t142;

    // 0x141a203dc: sub rcx, r11
    rcx = t143;

    // 0x141a203df: sub rcx, rax
    rcx = t144;

    // 0x141a203ec: add rsi, rcx
    rsi = t145;

    // 0x141a203ef: add rax, qword ptr [rbp - 0x1a0]
    rax = t146;

    // 0x141a203f6: imul rsi, r15
    rsi = v15147;

    // 0x141a2040b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7558;

    // 0x141a20416: sub rcx, r8
    rcx = t147;

    // 0x141a20419: add rcx, rax
    rcx = t148;

    // 0x141a20426: add rsi, rcx
    rsi = t149;

    // 0x141a2042e: sete al
    rax = t150;

    // 0x141a20431: and r10d, eax
    r10 = t151;

    // 0x141a20434: mov rax, r12
    rax = v14470;

    // 0x141a20437: or rax, r10
    rax = v15225;

    // 0x141a2043a: mov r12, r10
    r12 = v15225;

    // 0x141a2043d: imul rsi, rax
    rsi = t152;

    // 0x141a20441: mov rcx, r8
    rcx = v15180;

    // 0x141a20444: sub r13, r8
    r13 = t153;

    // 0x141a20447: imul r13, rax
    r13 = t154;

    // 0x141a20455: mov r14, rax
    r14 = v15263;

    // 0x141a20458: sub r14, rsi
    r14 = t155;

    // 0x141a2045b: add rsi, r8
    rsi = t156;

    // 0x141a2045e: add rcx, r13
    rcx = t157;

    // 0x141a20465: sub rax, r13
    rax = t158;

    // 0x141a20468: mov rdi, rax
    rdi = v15308;

    // 0x141a20475: mov r8, rbx
    r8 = v15012;

    // 0x141a20478: xor r8, rax
    r8 = t159;

    // 0x141a2047b: imul r8, rax
    r8 = t160;

    // 0x141a2047f: mov rcx, r8
    rcx = v15329;

    // 0x141a20482: shr rcx, 0x3c
    rcx = t161;

    // 0x141a20486: mov r9, r8
    r9 = v15329;

    // 0x141a20489: shr r9, 0x20
    r9 = t162;

    // 0x141a2048d: shr r9, cl
    r9 = t163;

    // 0x141a20490: xor r9, r8
    r9 = t164;

    // 0x141a20493: mov rbx, r9
    rbx = v15358;

    // 0x141a204a0: mov r9, r11
    r9 = v15167;

    // 0x141a204a3: xor r9, r8
    r9 = v15367;

    // 0x141a204aa: mov rcx, r9
    rcx = v15378;

    // 0x141a204b1: mov r10, r9
    r10 = v15378;

    // 0x141a204bb: imul rbx, rax
    rbx = t165;

    // 0x141a204bf: xor rbx, rdx
    rbx = t166;

    // 0x141a204d3: mov rdx, r11
    rdx = v15167;

    // 0x141a204d6: xor rdx, rax
    rdx = v15429;

    // 0x141a204dd: mov rcx, rdx
    rcx = v15440;

    // 0x141a204e4: mov r8, rdx
    r8 = v15440;

    // 0x141a204f5: imul r14, r15
    r14 = v15273;

    // 0x141a204f9: imul rdi, r15
    rdi = v15316;

    // 0x141a204fd: mov r15, rdi
    r15 = v15484;

    // 0x141a2050a: add r9, rbx
    r9 = t167;

    // 0x141a2050d: mov r13, rbx
    r13 = v15411;

    // 0x141a2051e: imul r9, r12
    r9 = t168;

    // 0x141a20541: mov rdx, r11
    rdx = v15167;

    // 0x141a20544: mov rdi, r11
    rdi = v15167;

    // 0x141a20547: xor rdx, rax
    rdx = v15554;

    // 0x141a2054e: mov rcx, rdx
    rcx = v15567;

    // 0x141a20555: mov r10, rdx
    r10 = v15567;

    // 0x141a20585: mov r10, r11
    r10 = v15167;

    // 0x141a2058f: xor r10, rdx
    r10 = v15633;

    // 0x141a20596: mov rcx, r10
    rcx = v15655;

    // 0x141a2059d: mov r11, r10
    r11 = v15655;

    // 0x141a205cc: mov r10, rcx
    r10 = v15718;

    // 0x141a205cf: and ebx, r12d
    rbx = t169;

    // 0x141a205dc: mov rsi, rdi
    rsi = v15558;

    // 0x141a205df: xor rsi, rax
    rsi = v15735;

    // 0x141a205e6: mov rcx, rsi
    rcx = v15746;

    // 0x141a205ed: mov rdi, rsi
    rdi = v15746;

    // 0x141a205f7: and r10d, ebx
    r10 = t170;

    // 0x141a205fa: mov rbx, r10
    rbx = v15776;

    // 0x141a2060e: mov rax, qword ptr [rbp - 0x158]
    rax = v7560;

    // 0x141a20623: add rdi, r13
    rdi = t171;

    // 0x141a2062d: mov rax, rdi
    rax = v15837;

    // 0x141a20630: sub rax, r9
    rax = t172;

    // 0x141a2063d: add rcx, rax
    rcx = t173;

    // 0x141a20640: mov r14, rcx
    r14 = v15868;

    // 0x141a2064d: mov r8, rdx
    r8 = v15712;

    // 0x141a20657: mov rcx, r8
    rcx = v15889;

    // 0x141a2065e: mov rax, r8
    rax = v15889;

    // 0x141a20672: mov r11, rdx
    r11 = v15712;

    // 0x141a2067c: mov rcx, r11
    rcx = v15929;

    // 0x141a20683: mov rsi, r11
    rsi = v15929;

    // 0x141a206b5: mov r8, rdx
    r8 = v15712;

    // 0x141a206bf: mov rcx, r8
    rcx = v16007;

    // 0x141a206c6: mov r10, r8
    r10 = v16007;

    // 0x141a206e7: imul r14, rbx
    r14 = t174;

    // 0x141a20704: mov r8, rdx
    r8 = v15712;

    // 0x141a2070e: mov rcx, r8
    rcx = v16105;

    // 0x141a20715: mov r10, r8
    r10 = v16105;

    // 0x141a2071f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v15289;

    // 0x141a20744: mov r10, rdi
    r10 = v16178;

    // 0x141a20758: mov rcx, rdx
    rcx = v16191;

    // 0x141a2075f: mov r8, rdx
    r8 = v16191;

    // 0x141a2076c: mov r11, r10
    r11 = v16220;

    // 0x141a20780: mov rax, qword ptr [rbp - 0x350]
    rax = v8627;

    // 0x141a20787: add rax, r9
    rax = t175;

    // 0x141a2078e: add r9, r14
    r9 = t176;

    // 0x141a20791: sub r8, r9
    r8 = t177;

    // 0x141a2079e: mov rsi, qword ptr [rbp - 0x108]
    rsi = v9188;

    // 0x141a207a5: mov r10, rsi
    r10 = v16297;

    // 0x141a207a8: xor r10, rdx
    r10 = v16295;

    // 0x141a207af: mov rcx, r10
    rcx = v16308;

    // 0x141a207b6: mov rax, r10
    rax = v16308;

    // 0x141a207ca: add rbx, r8
    rbx = t178;

    // 0x141a207de: mov r10, rsi
    r10 = v16297;

    // 0x141a207e1: mov rdi, rsi
    rdi = v16297;

    // 0x141a207e4: xor r10, r8
    r10 = v16358;

    // 0x141a207eb: mov rcx, r10
    rcx = v16371;

    // 0x141a207f2: mov rdx, r10
    rdx = v16371;

    // 0x141a2080b: add r9, rbx
    r9 = v16279;

    // 0x141a20818: sub r8, r9
    r8 = t179;

    // 0x141a2081b: add r8, 0xb006
    r8 = t180;

    // 0x141a20822: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v8997;

    // 0x141a2084a: mov r11, rdi
    r11 = v16362;

    // 0x141a2084d: xor r11, r10
    r11 = v16477;

    // 0x141a20854: mov rcx, r11
    rcx = v16488;

    // 0x141a2085b: mov rbx, r11
    rbx = v16488;

    // 0x141a20889: mov r11, rdi
    r11 = v16362;

    // 0x141a2088c: xor r11, r10
    r11 = v16547;

    // 0x141a20893: mov rcx, r11
    rcx = v16558;

    // 0x141a2089a: mov r14, r11
    r14 = v16558;

    // 0x141a208cd: mov rsi, rcx
    rsi = v16635;

    // 0x141a208e1: mov r10, rdi
    r10 = v16362;

    // 0x141a208e4: xor r10, rax
    r10 = v16655;

    // 0x141a208eb: mov rcx, r10
    rcx = v16666;

    // 0x141a208f2: mov rdi, r10
    rdi = v16666;

    // 0x141a2090d: mov rax, rdi
    rax = v16706;

    // 0x141a20910: sub rax, r9
    rax = t181;

    // 0x141a20913: sub rax, r8
    rax = v16726;

    // 0x141a20920: add r11, rax
    r11 = t182;

    // 0x141a2092d: mov rdi, qword ptr [rbp - 0x338]
    rdi = v9113;

    // 0x141a20934: mov rdx, rdi
    rdx = v16754;

    // 0x141a20937: xor rdx, rax
    rdx = v16752;

    // 0x141a2093e: mov rcx, rdx
    rcx = v16765;

    // 0x141a20945: mov r13, rdx
    r13 = v16765;

    // 0x141a2095e: add rcx, r9
    rcx = v16426;

    // 0x141a2096b: sub r12, rcx
    r12 = t183;

    // 0x141a2097f: mov rdx, rdi
    rdx = v16754;

    // 0x141a20982: mov rbx, rdi
    rbx = v16754;

    // 0x141a20985: xor rdx, rax
    rdx = v16840;

    // 0x141a2098c: mov rcx, rdx
    rcx = v16853;

    // 0x141a20993: mov r10, rdx
    r10 = v16853;

    // 0x141a209a4: mov rdi, qword ptr [rbp - 0x158]
    rdi = v7560;

    // 0x141a209ae: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7579;

    // 0x141a209b8: imul r12, r15
    r12 = v16821;

    // 0x141a209de: mov rdx, rbx
    rdx = v16844;

    // 0x141a209e1: xor rbx, r10
    rbx = v16933;

    // 0x141a209e8: mov rcx, rbx
    rcx = v16944;

    // 0x141a209ef: mov r14, rbx
    r14 = v16944;

    // 0x141a20a21: mov rax, rdx
    rax = v16935;

    // 0x141a20a24: xor rax, rbx
    rax = v17010;

    // 0x141a20a2b: mov rcx, rax
    rcx = v17021;

    // 0x141a20a32: mov r14, rax
    r14 = v17021;

    // 0x141a20a6b: xor rdx, r14
    rdx = v17103;

    // 0x141a20a72: mov rcx, rdx
    rcx = v17112;

    // 0x141a20a79: mov rax, rdx
    rax = v17112;

    // 0x141a20a94: sub rax, r9
    rax = t184;

    // 0x141a20a97: sub rax, r8
    rax = v17170;

    // 0x141a20a9a: sub rax, r11
    rax = v17178;

    // 0x141a20a9d: sub rax, r12
    rax = t185;

    // 0x141a20aaa: add rcx, rax
    rcx = t186;

    // 0x141a20aad: mov rax, qword ptr [rbp - 0x1a0]
    rax = v16063;

    // 0x141a20ab4: add rax, qword ptr [rbp - 0x30]
    rax = t187;

    // 0x141a20ab8: add rax, qword ptr [rbp - 0x38]
    rax = v17214;

    // 0x141a20abc: add rax, qword ptr [rbp - 0x138]
    rax = v17222;

    // 0x141a20ac3: add rax, r12
    rax = t188;

    // 0x141a20ad6: add rax, rcx
    rax = v17238;

    // 0x141a20ae0: mov rcx, qword ptr [rbp - 0x108]
    rcx = v9188;

    // 0x141a20ae7: mov r8, qword ptr [rbp - 0x2e0]
    r8 = v8640;

    // 0x141a20aee: sub r8, rcx
    r8 = v17291;

    // 0x141a20af1: mov rax, qword ptr [rbp - 0x198]
    rax = v15241;

    // 0x141a20af8: imul rax, r8
    rax = t189;

    // 0x141a20afc: add rcx, rax
    rcx = v17303;

    // 0x141a20aff: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v15167;

    // 0x141a20b06: sub rsi, rcx
    rsi = t190;

    // 0x141a20b09: imul rsi, qword ptr [rbp - 0x190]
    rsi = t191;

    // 0x141a20b11: add rcx, rsi
    rcx = t192;

    // 0x141a20b14: add rsi, rax
    rsi = t193;

    // 0x141a20b17: sub r8, rsi
    r8 = t194;

    // 0x141a20b1a: mov rax, qword ptr [rbp - 0x100]
    rax = v16220;

    // 0x141a20b21: or rax, qword ptr [rbp - 0x1a8]
    rax = v8997;

    // 0x141a20b2c: add rcx, rax
    rcx = v17329;

    // 0x141a20b2f: add rsi, rax
    rsi = v17337;

    // 0x141a20b32: sub r8, rax
    r8 = v17345;

    // 0x141a20b35: neg rsi
    rsi = t195;

    // 0x141a20b40: add rcx, rsi
    rcx = v17366;

    // 0x141a20b43: mov rax, r8
    rax = v17382;

    // 0x141a20b46: sub rax, rsi
    rax = v17410;

    // 0x141a20b49: mov rsi, rdx
    rsi = v17248;

    // 0x141a20b4c: or rsi, r15
    rsi = v16899;

    // 0x141a20b4f: imul rax, rsi
    rax = v17412;

    // 0x141a20b53: add rax, rcx
    rax = t196;

    // 0x141a20b5d: mov rax, qword ptr [rbp - 0x2d8]
    rax = v9143;

    // 0x141a20b64: mov rcx, qword ptr [rbp - 0x278]
    rcx = v8653;

    // 0x141a20b6e: imul rax, rsi
    rax = v17456;

    // 0x141a20b83: mov rax, qword ptr [rbp - 0x2d0]
    rax = v9128;

    // 0x141a20b8a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8679;

    // 0x141a20b8e: sub rax, rcx
    rax = t197;

    // 0x141a20b91: imul rax, rsi
    rax = v17502;

    // 0x141a20b95: add rax, rcx
    rax = t198;

    // 0x141a20b9f: pshufd xmm1, xmm0, 0xee
    zmm1 = 0x0;

    // 0x141a20ba4: mov rax, qword ptr [rbp - 0x2c8]
    rax = v9173;

    // 0x141a20bab: mov rcx, qword ptr [rbp - 0x330]
    rcx = v8666;

    // 0x141a20bb2: sub rax, rcx
    rax = t199;

    // 0x141a20bb5: imul rax, rsi
    rax = v17539;

    // 0x141a20bb9: add rax, rcx
    rax = t200;

    // 0x141a20bc8: mov r8, qword ptr [rbp - 0xb8]
    r8 = v8718;

    // 0x141a20bcf: sub rcx, r8
    rcx = v17570;

    // 0x141a20bd7: mov rsi, qword ptr [rbp - 0x238]
    rsi = v8705;

    // 0x141a20bde: sbb rdx, rsi
    rdx = v17582;

    // 0x141a20bfe: add rcx, r8
    rcx = v17572;

    // 0x141a20c12: mov rdi, qword ptr [rbp - 8]
    rdi = v13972;

    // 0x141a20c18: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v14037;

    // 0x141a20c26: mov rsi, rcx
    rsi = v17674;

    // 0x141a20c49: mov rsi, rcx
    rsi = v17763;

    // 0x141a20c77: or rdx, rax
    rdx = v17837;

    // 0x141a20c99: mov r9, qword ptr [rbp - 0x18]
    r9 = v13662;

    // 0x141a20c9d: mov rdi, r9
    rdi = v17870;

    // 0x141a20ca0: xor rdi, rsi
    rdi = t201;

    // 0x141a20ca3: imul rdi, rsi
    rdi = t202;

    // 0x141a20ca7: mov rcx, rdi
    rcx = v17881;

    // 0x141a20caa: shr rcx, 0x3c
    rcx = t203;

    // 0x141a20cae: mov rax, rdi
    rax = v17881;

    // 0x141a20cb1: shr rax, 0x20
    rax = t204;

    // 0x141a20cb5: shr rax, cl
    rax = t205;

    // 0x141a20cd7: mov rdx, r9
    rdx = v17870;

    // 0x141a20cda: xor rdx, r8
    rdx = t206;

    // 0x141a20cdd: imul rdx, r8
    rdx = t207;

    // 0x141a20ce1: mov rcx, rdx
    rcx = v17938;

    // 0x141a20ce4: mov r9, rdx
    r9 = v17938;

    // 0x141a20ce7: shr rcx, 0x3c
    rcx = t208;

    // 0x141a20ceb: shr rdx, 0x20
    rdx = t209;

    // 0x141a20cef: shr rdx, cl
    rdx = t210;

    // 0x141a20cf2: xor rax, rdi
    rax = t211;

    // 0x141a20cf5: imul rax, rsi
    rax = t212;

    // 0x141a20cf9: xor rdx, r9
    rdx = t213;

    // 0x141a20cfc: imul rdx, r8
    rdx = t214;

    // 0x141a20d00: mov esi, eax
    rsi = t215;

    // 0x141a20d02: xor esi, edx
    rsi = t216;

    // 0x141a20d04: xor rdx, rax
    rdx = t217;

    // 0x141a20d07: mov ecx, esi
    rcx = t216;

    // 0x141a20d09: mov r10, rsi
    r10 = v17993;

    // 0x141a20d0c: xor cl, 0xbd
    rcx = t218;

    // 0x141a20d0f: add cl, 0x81
    rcx = t219;

    // 0x141a20d12: mov r9d, edx
    r9 = t220;

    // 0x141a20d15: xor r9d, 0xffe375b1
    r9 = t221;

    // 0x141a20d1c: add r9d, 0x246176
    r9 = t222;

    // 0x141a20d2e: or al, cl
    rax = t223;

    // 0x141a20d30: lea esi, [r9 + rcx]
    rsi = t224;

    // 0x141a20d34: mov ebx, esi
    rbx = t224;

    // 0x141a20d36: sub sil, al
    rsi = t225;

    // 0x141a20d40: and bl, 0x1f
    rbx = t226;

    // 0x141a20d43: mov eax, ecx
    rax = t227;

    // 0x141a20d45: shr al, 5
    rax = t228;

    // 0x141a20d4f: or r8b, al
    r8 = t229;

    // 0x141a20d55: adc r9b, al
    r9 = t230;

    // 0x141a20d58: and sil, 0x1f
    rsi = t225;

    // 0x141a20d7a: xor rsi, rdx
    rsi = t231;

    // 0x141a20d87: add r14, rsi
    r14 = t232;

    // 0x141a20d94: xor rsi, rdx
    rsi = t233;

    // 0x141a20da1: add r15, rsi
    r15 = t234;

    // 0x141a20da4: mov edx, r10d
    rdx = t216;

    // 0x141a20da7: xor dl, 0x2e
    rdx = t235;

    // 0x141a20daa: dec dl
    rdx = t236;

    // 0x141a20dac: mov r9, qword ptr [rbp - 0xa8]
    r9 = v9207;

    // 0x141a20db3: lea esi, [r9 + rdx]
    rsi = t237;

    // 0x141a20db7: mov ebx, esi
    rbx = t237;

    // 0x141a20db9: lea edi, [rsi + rcx]
    rdi = t238;

    // 0x141a20dbc: or sil, cl
    rsi = t239;

    // 0x141a20dbf: mov r8d, edi
    r8 = t238;

    // 0x141a20dc2: sub dil, sil
    rdi = t240;

    // 0x141a20dc5: mov ecx, r10d
    rcx = t216;

    // 0x141a20dc8: xor cl, 0x1e
    rcx = t241;

    // 0x141a20dcb: dec cl
    rcx = t242;

    // 0x141a20dcd: movzx ecx, cl
    rcx = t243;

    // 0x141a20dd0: mov esi, ecx
    rsi = t243;

    // 0x141a20dd2: and esi, 0x1f
    rsi = t244;

    // 0x141a20ddb: mov rsi, qword ptr [rbp - 0x158]
    rsi = v7560;

    // 0x141a20e00: shl esi, cl
    rsi = t245;

    // 0x141a20e08: and esi, 0x1f
    rsi = t246;

    // 0x141a20e18: mov ecx, r10d
    rcx = t216;

    // 0x141a20e1b: xor ecx, 0xdd42ebfc
    rcx = t247;

    // 0x141a20e2f: mov ecx, r14d
    rcx = t248;

    // 0x141a20e38: and ecx, r11d
    rcx = t249;

    // 0x141a20e41: mov esi, r14d
    rsi = t250;

    // 0x141a20e49: and esi, ecx
    rsi = t251;

    // 0x141a20e4e: mov esi, r10d
    rsi = t216;

    // 0x141a20e51: xor esi, 0xcc28cddd
    rsi = t252;

    // 0x141a20e62: mov r12d, r15d
    r12 = t253;

    // 0x141a20e65: and r12d, r11d
    r12 = t254;

    // 0x141a20e68: mov esi, r15d
    rsi = t255;

    // 0x141a20e6b: and esi, ecx
    rsi = t256;

    // 0x141a20e70: and bl, 0x1f
    rbx = t257;

    // 0x141a20e73: and r8b, 0x1f
    r8 = t258;

    // 0x141a20e77: shr dl, 5
    rdx = t259;

    // 0x141a20e7d: adc dl, 0
    rdx = t260;

    // 0x141a20e80: mov ecx, edx
    rcx = t261;

    // 0x141a20e82: or cl, al
    rcx = t262;

    // 0x141a20e87: adc dl, al
    rdx = t263;

    // 0x141a20e89: and dil, 0x1f
    rdi = t264;

    // 0x141a20e90: sbb dl, cl
    rdx = t265;

    // 0x141a20e92: shl dl, 5
    rdx = t266;

    // 0x141a20e95: or dl, dil
    rdx = t267;

    // 0x141a20e98: mov r8, qword ptr [rbp - 0x2c0]
    r8 = v9314;

    // 0x141a20ea2: mov ecx, edx
    rcx = t268;

    // 0x141a20eaa: mov rcx, r8
    rcx = v18600;

    // 0x141a20ef2: mov r11, qword ptr [rbp - 0xd8]
    r11 = v9316;

    // 0x141a20f78: mov rdi, r11
    rdi = v18724;

    // 0x141a2101b: mov eax, dword ptr [rbp - 0x58]
    rax = t256;

    // 0x141a21029: shr r12d, 0xc
    r12 = t269;

    // 0x141a21061: mov rcx, qword ptr [rbp - 0x138]
    rcx = v18009;

    // 0x141a21068: xor cl, 0xa0
    rcx = t270;

    // 0x141a2106b: add cl, 0x8a
    rcx = t271;

    // 0x141a21071: shl r12d, cl
    r12 = t272;

    // 0x141a21078: mov r8, qword ptr [rbp - 8]
    r8 = v18442;

    // 0x141a2107c: lea r11d, [r8 + rax]
    r11 = t252;

    // 0x141a21080: add r11d, 0x6e5efdaf
    r11 = t273;

    // 0x141a21087: mov r14d, r11d
    r14 = t273;

    // 0x141a2108a: and r14d, r15d
    r14 = t274;

    // 0x141a2108d: mov esi, r12d
    rsi = t272;

    // 0x141a21090: and esi, 0x1f
    rsi = t275;

    // 0x141a21093: mov edi, r11d
    rdi = t273;

    // 0x141a21096: and edi, 0x1f
    rdi = t276;

    // 0x141a2109f: mov ebx, edi
    rbx = t276;

    // 0x141a210a1: imul ebx, esi
    rbx = t277;

    // 0x141a210ad: shr r12d, 5
    r12 = t278;

    // 0x141a210b1: and r12d, 0x1f
    r12 = t279;

    // 0x141a210b5: mov r13d, edi
    r13 = t276;

    // 0x141a210b8: imul r13d, r12d
    r13 = t280;

    // 0x141a210bc: mov edi, r13d
    rdi = t280;

    // 0x141a210bf: shl edi, 5
    rdi = t281;

    // 0x141a210c2: mov r15d, r14d
    r15 = t274;

    // 0x141a210c5: shr r15d, 5
    r15 = t282;

    // 0x141a210c9: mov ecx, r15d
    rcx = t282;

    // 0x141a210cc: imul ecx, esi
    rcx = t283;

    // 0x141a210d3: mov r9d, ecx
    r9 = t283;

    // 0x141a210d6: shl r9d, 5
    r9 = t284;

    // 0x141a210da: add r9d, ebx
    r9 = t285;

    // 0x141a210dd: mov edx, r9d
    rdx = t285;

    // 0x141a210e0: add r9d, edi
    r9 = t286;

    // 0x141a210e3: lea edi, [r9 + r11]
    rdi = t287;

    // 0x141a210e7: mov ecx, r9d
    rcx = t286;

    // 0x141a210ea: and r9d, r11d
    r9 = t288;

    // 0x141a210ed: add r9d, r9d
    r9 = t289;

    // 0x141a210f0: mov ebx, edi
    rbx = t287;

    // 0x141a210f2: sub edi, r9d
    rdi = t290;

    // 0x141a210f5: mov r9, rdi
    r9 = v19480;

    // 0x141a210ff: lea r11d, [r8 + 0x6e5efdaf]
    r11 = t291;

    // 0x141a2113a: and edx, esi
    rdx = t292;

    // 0x141a21142: and ebx, esi
    rbx = t293;

    // 0x141a21144: and ecx, esi
    rcx = t294;

    // 0x141a2114a: mov eax, r9d
    rax = t290;

    // 0x141a2114d: and eax, esi
    rax = t295;

    // 0x141a2115a: mov rax, qword ptr [rbp - 0x138]
    rax = v18009;

    // 0x141a21161: xor al, 0xcc
    rax = t296;

    // 0x141a21163: add al, 0x22
    rax = t297;

    // 0x141a2116b: shr r11d, 0xa
    r11 = t298;

    // 0x141a21185: add eax, r11d
    rax = t298;

    // 0x141a21188: mov ecx, r15d
    rcx = t282;

    // 0x141a2118b: mov edx, r15d
    rdx = t282;

    // 0x141a21192: imul ecx, r12d
    rcx = t299;

    // 0x141a21196: mov r9, rcx
    r9 = v19720;

    // 0x141a2119d: mov r11d, r12d
    r11 = t279;

    // 0x141a211ad: seta dil
    rdi = t300;

    // 0x141a211b1: mov rsi, rdi
    rsi = v19761;

    // 0x141a211b4: mov r10d, dword ptr [rbp - 0x50]
    r10 = t272;

    // 0x141a211b8: mov ecx, r10d
    rcx = t272;

    // 0x141a211bb: shr ecx, 0xa
    rcx = t301;

    // 0x141a211be: and ecx, 0x1f
    rcx = t302;

    // 0x141a211c1: mov r15d, dword ptr [rbp - 0xf8]
    r15 = t276;

    // 0x141a211c8: mov edi, r15d
    rdi = t276;

    // 0x141a211cb: imul edi, ecx
    rdi = t303;

    // 0x141a211d2: mov r8d, ecx
    r8 = t302;

    // 0x141a211d8: lea edi, [rsi + rdi]
    rdi = t304;

    // 0x141a211e2: add edi, r9d
    rdi = t305;

    // 0x141a211e5: add edi, eax
    rdi = t306;

    // 0x141a211e7: shr r13d, 5
    r13 = t307;

    // 0x141a211eb: mov rcx, qword ptr [rbp - 0x30]
    rcx = v19410;

    // 0x141a211ef: shr ecx, 5
    rcx = t308;

    // 0x141a211f6: add ecx, r13d
    rcx = t309;

    // 0x141a211f9: add edi, ecx
    rdi = t310;

    // 0x141a211fb: mov ecx, r10d
    rcx = t272;

    // 0x141a211fe: shr ecx, 0xf
    rcx = t311;

    // 0x141a21201: and ecx, 0x1f
    rcx = t312;

    // 0x141a2120a: mov r9d, r15d
    r9 = t276;

    // 0x141a2120d: imul r9d, ecx
    r9 = t313;

    // 0x141a21215: mov r10d, r9d
    r10 = t313;

    // 0x141a21218: shl r10d, 5
    r10 = t314;

    // 0x141a21220: mov ecx, edx
    rcx = t282;

    // 0x141a21222: imul ecx, r8d
    rcx = t315;

    // 0x141a2122a: mov r8d, ecx
    r8 = t315;

    // 0x141a2122d: shl r8d, 5
    r8 = t316;

    // 0x141a21231: add edi, r10d
    rdi = t317;

    // 0x141a21234: add edi, r8d
    rdi = t318;

    // 0x141a21237: add eax, esi
    rax = t319;

    // 0x141a21239: mov esi, eax
    rsi = t319;

    // 0x141a21240: and esi, edx
    rsi = t320;

    // 0x141a21249: mov edx, eax
    rdx = t319;

    // 0x141a2124b: and edx, 0x1f
    rdx = t321;

    // 0x141a21254: mov r12d, edx
    r12 = t321;

    // 0x141a21257: mov r10d, dword ptr [rbp - 0xa0]
    r10 = t275;

    // 0x141a2125e: imul r12d, r10d
    r12 = t322;

    // 0x141a21266: mov r9, rdi
    r9 = v19995;

    // 0x141a21269: add r9d, r12d
    r9 = t323;

    // 0x141a2126c: mov r12d, edx
    r12 = t321;

    // 0x141a2126f: imul r12d, r11d
    r12 = t324;

    // 0x141a21277: shl r12d, 5
    r12 = t325;

    // 0x141a2127b: add r9d, r12d
    r9 = t326;

    // 0x141a2127e: mov edx, esi
    rdx = t320;

    // 0x141a21280: shr edx, 5
    rdx = t327;

    // 0x141a21289: mov edi, edx
    rdi = t327;

    // 0x141a2128b: imul edi, r10d
    rdi = t328;

    // 0x141a21293: shl edi, 5
    rdi = t329;

    // 0x141a21296: add r9d, edi
    r9 = t330;

    // 0x141a2129c: mov edx, dword ptr [rbp - 0x88]
    rdx = t292;

    // 0x141a212a6: seta r15b
    r15 = t331;

    // 0x141a212aa: add r9d, r15d
    r9 = t332;

    // 0x141a212af: mov r11, qword ptr [rbp - 0x80]
    r11 = v19602;

    // 0x141a212b7: seta cl
    rcx = t333;

    // 0x141a212ba: add r9d, ecx
    r9 = t334;

    // 0x141a212bf: mov edx, ebx
    rdx = t293;

    // 0x141a212c5: seta sil
    rsi = t335;

    // 0x141a212cf: add r9d, esi
    r9 = t336;

    // 0x141a212d2: mov esi, r9d
    rsi = t336;

    // 0x141a212da: and esi, ebx
    rsi = t337;

    // 0x141a212ec: seta r10b
    r10 = t338;

    // 0x141a212f7: shr r14d, 9
    r14 = t339;

    // 0x141a212fb: lea eax, [r14 + rax*2]
    rax = t340;

    // 0x141a212ff: add r13d, dword ptr [rbp - 0x68]
    r13 = t341;

    // 0x141a21303: add r13d, dword ptr [rbp - 0x30]
    r13 = t342;

    // 0x141a21307: mov rdx, rdi
    rdx = v20146;

    // 0x141a2130a: add edx, dword ptr [rbp - 0x3c]
    rdx = t343;

    // 0x141a21313: add edx, r12d
    rdx = t344;

    // 0x141a21316: add r8d, dword ptr [rbp - 0x48]
    r8 = t345;

    // 0x141a2131a: add r13d, r8d
    r13 = t346;

    // 0x141a2131d: mov rbx, r8
    rbx = v20353;

    // 0x141a21320: add r13d, dword ptr [rbp - 8]
    r13 = t347;

    // 0x141a21324: add r13d, r15d
    r13 = t348;

    // 0x141a21327: add r13d, ecx
    r13 = t349;

    // 0x141a2132a: mov rcx, r11
    rcx = v20197;

    // 0x141a2132d: shr ecx, 9
    rcx = t350;

    // 0x141a21330: mov edi, edx
    rdi = t344;

    // 0x141a21332: add edx, r13d
    rdx = t351;

    // 0x141a2133c: lea r15d, [rcx + rdx*2]
    r15 = t352;

    // 0x141a21340: and r15d, eax
    r15 = t353;

    // 0x141a21343: mov eax, dword ptr [rbp - 0x60]
    rax = t291;

    // 0x141a21346: mov edx, eax
    rdx = t291;

    // 0x141a21348: shr edx, 0x14
    rdx = t354;

    // 0x141a2134f: mov r11d, dword ptr [rbp - 0x50]
    r11 = t272;

    // 0x141a21353: mov eax, r11d
    rax = t272;

    // 0x141a21356: shr eax, 0x14
    rax = t355;

    // 0x141a21359: and eax, 0x1f
    rax = t356;

    // 0x141a2135c: mov r14d, dword ptr [rbp - 0xf8]
    r14 = t276;

    // 0x141a21363: mov esi, r14d
    rsi = t276;

    // 0x141a21366: imul esi, eax
    rsi = t357;

    // 0x141a21370: mov r8d, eax
    r8 = t356;

    // 0x141a21379: mov ecx, dword ptr [rbp - 0xc]
    rcx = t282;

    // 0x141a2137c: mov r12d, ecx
    r12 = t282;

    // 0x141a2137f: mov r10d, dword ptr [rbp - 0xbc]
    r10 = t312;

    // 0x141a21386: imul r12d, r10d
    r12 = t358;

    // 0x141a21391: lea eax, [rsi + rdx]
    rax = t359;

    // 0x141a21394: add eax, r12d
    rax = t360;

    // 0x141a21397: mov esi, ecx
    rsi = t282;

    // 0x141a21399: imul esi, r8d
    rsi = t361;

    // 0x141a213a3: shl esi, 5
    rsi = t362;

    // 0x141a213a9: add eax, esi
    rax = t363;

    // 0x141a213ab: mov rsi, qword ptr [rbp - 0x18]
    rsi = v19921;

    // 0x141a213af: shr esi, 5
    rsi = t364;

    // 0x141a213b6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v19960;

    // 0x141a213ba: shr ecx, 5
    rcx = t365;

    // 0x141a213c1: add ecx, esi
    rcx = t366;

    // 0x141a213c3: add eax, ecx
    rax = t367;

    // 0x141a213c5: mov r12, rbx
    r12 = v20370;

    // 0x141a213c8: mov esi, r12d
    rsi = t345;

    // 0x141a213d1: and esi, r8d
    rsi = t368;

    // 0x141a213db: and edi, r8d
    rdi = t369;

    // 0x141a213e4: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v20412;

    // 0x141a213eb: and ecx, r8d
    rcx = t370;

    // 0x141a213f5: add r15d, dword ptr [rbp - 0x88]
    r15 = t371;

    // 0x141a21403: sub r9d, r15d
    r9 = t372;

    // 0x141a2140d: mov ecx, r9d
    rcx = t372;

    // 0x141a21410: and ecx, r8d
    rcx = t373;

    // 0x141a2141c: mov edx, r9d
    rdx = t372;

    // 0x141a2141f: shl edx, 0xa
    rdx = t374;

    // 0x141a21422: add edx, dword ptr [rbp - 0xb8]
    rdx = t375;

    // 0x141a2142c: shr r11d, 0x19
    r11 = t376;

    // 0x141a21430: and r11d, 0x1f
    r11 = t377;

    // 0x141a2143b: mov edx, r14d
    rdx = t276;

    // 0x141a2143e: imul edx, r11d
    rdx = t378;

    // 0x141a21448: mov ecx, edx
    rcx = t378;

    // 0x141a2144a: shl ecx, 5
    rcx = t379;

    // 0x141a21453: add eax, ecx
    rax = t380;

    // 0x141a21455: mov r8d, dword ptr [rbp - 0x120]
    r8 = t321;

    // 0x141a2145c: mov edx, r8d
    rdx = t321;

    // 0x141a2145f: mov ecx, dword ptr [rbp - 0x40]
    rcx = t302;

    // 0x141a21462: imul edx, ecx
    rdx = t381;

    // 0x141a2146c: add eax, edx
    rax = t382;

    // 0x141a2146e: mov r11d, dword ptr [rbp - 0x180]
    r11 = t327;

    // 0x141a21475: mov edx, r11d
    rdx = t327;

    // 0x141a21478: imul edx, dword ptr [rbp - 0xd8]
    rdx = t383;

    // 0x141a21486: add eax, edx
    rax = t384;

    // 0x141a21488: mov edx, dword ptr [rbp - 0x20]
    rdx = t324;

    // 0x141a2148b: shr edx, 5
    rdx = t385;

    // 0x141a21491: add eax, edx
    rax = t386;

    // 0x141a21499: seta dl
    rdx = t387;

    // 0x141a214a3: mov r14d, r11d
    r14 = t327;

    // 0x141a214a6: imul r14d, ecx
    r14 = t388;

    // 0x141a214b1: mov ecx, r14d
    rcx = t388;

    // 0x141a214b4: shl ecx, 5
    rcx = t389;

    // 0x141a214be: add ecx, edx
    rcx = t390;

    // 0x141a214c6: add eax, ecx
    rax = t391;

    // 0x141a214c8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v20130;

    // 0x141a214cc: shr ecx, 5
    rcx = t392;

    // 0x141a214d3: mov ecx, r8d
    rcx = t321;

    // 0x141a214d6: imul ecx, r10d
    rcx = t393;

    // 0x141a214e0: shl ecx, 5
    rcx = t394;

    // 0x141a214f9: seta cl
    rcx = t395;

    // 0x141a214fc: mov edx, ecx
    rdx = t396;

    // 0x141a21504: mov rcx, qword ptr [rbp - 0x118]
    rcx = v19763;

    // 0x141a2150b: mov r10d, dword ptr [rbp - 0x13c]
    r10 = t298;

    // 0x141a21512: add r10d, ecx
    r10 = t397;

    // 0x141a2151f: sete r8b
    r8 = t398;

    // 0x141a2152a: mov rdi, rbx
    rdi = v20370;

    // 0x141a2152d: add edi, dword ptr [rbp - 8]
    rdi = t399;

    // 0x141a21530: and r8d, ecx
    r8 = t400;

    // 0x141a21533: or r8d, edx
    r8 = t401;

    // 0x141a21536: mov r9, r8
    r9 = v21165;

    // 0x141a2153d: and edi, r15d
    rdi = t402;

    // 0x141a21545: seta cl
    rcx = t403;

    // 0x141a21558: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v18208;

    // 0x141a2155f: shr rcx, 0x18
    rcx = t404;

    // 0x141a215a5: mov r14, qword ptr [rbp - 0x1b0]
    r14 = v18607;

    // 0x141a21697: mov edx, dword ptr [rbp - 0x110]
    rdx = t405;

    // 0x141a216a1: seta cl
    rcx = t406;

    // 0x141a216ac: mov r10d, dword ptr [rbp - 0x1f4]
    r10 = t369;

    // 0x141a216b7: seta cl
    rcx = t407;

    // 0x141a216c0: mov rcx, qword ptr [rbp - 0x68]
    rcx = v20447;

    // 0x141a216c4: add ecx, r9d
    rcx = t408;

    // 0x141a216cb: add ecx, r8d
    rcx = t408;

    // 0x141a216d5: mov edx, ecx
    rdx = t408;

    // 0x141a216d7: and edx, esi
    rdx = t409;

    // 0x141a216de: mov esi, edx
    rsi = t409;

    // 0x141a216e3: and ecx, 0x1f
    rcx = t410;

    // 0x141a216ec: mov r9d, ecx
    r9 = t410;

    // 0x141a216ef: mov edx, dword ptr [rbp - 0xa0]
    rdx = t275;

    // 0x141a216f5: imul r9d, edx
    r9 = t411;

    // 0x141a21700: imul ecx, dword ptr [rbp - 0xd8]
    rcx = t412;

    // 0x141a2170d: mov r12d, ecx
    r12 = t412;

    // 0x141a21710: shl r12d, 5
    r12 = t413;

    // 0x141a2171b: and r13d, ebx
    r13 = t414;

    // 0x141a21725: seta r11b
    r11 = t415;

    // 0x141a2172d: mov ecx, esi
    rcx = t409;

    // 0x141a2172f: shr ecx, 5
    rcx = t416;

    // 0x141a21738: imul ecx, edx
    rcx = t417;

    // 0x141a21741: mov r13d, ecx
    r13 = t417;

    // 0x141a21744: shl r13d, 5
    r13 = t418;

    // 0x141a21752: seta dil
    rdi = t419;

    // 0x141a21756: mov edx, dword ptr [rbp - 0x168]
    rdx = t420;

    // 0x141a2175c: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v20412;

    // 0x141a21763: add esi, edx
    rsi = t421;

    // 0x141a21771: sete r10b
    r10 = t422;

    // 0x141a2177c: and r10d, edx
    r10 = t423;

    // 0x141a21781: mov rbx, qword ptr [rbp - 0x178]
    rbx = v20017;

    // 0x141a21788: mov r9d, dword ptr [rbp - 0x20c]
    r9 = t337;

    // 0x141a21793: seta cl
    rcx = t424;

    // 0x141a2179c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v21029;

    // 0x141a217a0: mov rsi, qword ptr [rbp - 0x128]
    rsi = v21062;

    // 0x141a217a7: lea r15d, [rdx + rsi]
    r15 = t425;

    // 0x141a217ab: add r8d, r15d
    r8 = t425;

    // 0x141a217ae: add r8d, eax
    r8 = t426;

    // 0x141a217b1: mov rax, qword ptr [rbp - 8]
    rax = v21165;

    // 0x141a217b5: add eax, dword ptr [rbp - 0x48]
    rax = t427;

    // 0x141a217b8: add eax, r8d
    rax = t428;

    // 0x141a217bb: mov edx, dword ptr [rbp - 0x98]
    rdx = t429;

    // 0x141a217c1: add eax, edx
    rax = t430;

    // 0x141a217c3: mov r8d, dword ptr [rbp - 0xe8]
    r8 = t431;

    // 0x141a217ca: add eax, r8d
    rax = t432;

    // 0x141a217cd: mov rsi, rax
    rsi = v21991;

    // 0x141a217d0: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v21723;

    // 0x141a217d7: add esi, edx
    rsi = t433;

    // 0x141a217d9: add esi, r11d
    rsi = t434;

    // 0x141a217dc: add esi, r12d
    rsi = t435;

    // 0x141a217df: add esi, r13d
    rsi = t436;

    // 0x141a217e2: or r10d, ecx
    r10 = t437;

    // 0x141a217e5: add esi, edi
    rsi = t438;

    // 0x141a217e7: mov r11, rdi
    r11 = v21861;

    // 0x141a217f1: add esi, r10d
    rsi = t439;

    // 0x141a217f8: mov eax, esi
    rax = t439;

    // 0x141a217ff: and eax, ecx
    rax = t440;

    // 0x141a2180f: seta r12b
    r12 = t441;

    // 0x141a21820: sete r9b
    r9 = t442;

    // 0x141a21824: shr ebx, 9
    rbx = t443;

    // 0x141a21827: mov rcx, qword ptr [rbp - 0x160]
    rcx = v21663;

    // 0x141a2182e: lea ecx, [rbx + rcx*2]
    rcx = t444;

    // 0x141a21831: mov rsi, qword ptr [rbp - 0x18]
    rsi = v20585;

    // 0x141a21835: add esi, dword ptr [rbp - 0x204]
    rsi = t445;

    // 0x141a2183b: add esi, dword ptr [rbp - 0x70]
    rsi = t446;

    // 0x141a2183e: mov rax, qword ptr [rbp - 0x90]
    rax = v20888;

    // 0x141a21845: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v20859;

    // 0x141a2184c: add eax, edi
    rax = t447;

    // 0x141a2184e: add eax, dword ptr [rbp - 0x20]
    rax = t448;

    // 0x141a21851: add eax, dword ptr [rbp - 0x1f8]
    rax = t449;

    // 0x141a21857: mov edi, dword ptr [rbp - 0x78]
    rdi = t362;

    // 0x141a2185a: add edi, dword ptr [rbp - 0xd0]
    rdi = t450;

    // 0x141a21863: add esi, edi
    rsi = t451;

    // 0x141a21865: add esi, dword ptr [rbp - 0x130]
    rsi = t452;

    // 0x141a2186f: add r15d, esi
    r15 = t453;

    // 0x141a21872: add r15d, eax
    r15 = t454;

    // 0x141a21875: add r13d, edx
    r13 = t455;

    // 0x141a2187c: add r13d, dword ptr [rbp - 0x248]
    r13 = t456;

    // 0x141a2188a: add r15d, dword ptr [rbp - 0x48]
    r15 = t457;

    // 0x141a2188e: add r15d, dword ptr [rbp - 0x98]
    r15 = t458;

    // 0x141a21895: add r15d, r8d
    r15 = t459;

    // 0x141a21898: mov rax, qword ptr [rbp - 0x58]
    rax = v21794;

    // 0x141a2189c: add eax, r11d
    rax = t460;

    // 0x141a2189f: add r15d, eax
    r15 = t461;

    // 0x141a218a2: mov rax, qword ptr [rbp - 0x170]
    rax = v20686;

    // 0x141a218a9: shr eax, 9
    rax = t462;

    // 0x141a218ac: lea edi, [r15 + r13]
    rdi = t463;

    // 0x141a218b0: lea edx, [rax + rdi*2]
    rdx = t464;

    // 0x141a218b3: and edx, ecx
    rdx = t465;

    // 0x141a218b5: mov ecx, r9d
    rcx = t466;

    // 0x141a218b8: and ecx, dword ptr [rbp - 0x88]
    rcx = t467;

    // 0x141a218be: or ecx, r12d
    rcx = t468;

    // 0x141a218c1: add edx, ecx
    rdx = t469;

    // 0x141a218c3: mov r8, qword ptr [rbp - 8]
    r8 = v22070;

    // 0x141a218c7: sub r8d, edx
    r8 = t470;

    // 0x141a218ca: mov ecx, r8d
    rcx = t470;

    // 0x141a218d1: shl ecx, 0x14
    rcx = t471;

    // 0x141a218d9: mov rax, qword ptr [rbp - 0x30]
    rax = v20770;

    // 0x141a218dd: and eax, esi
    rax = t472;

    // 0x141a218df: or eax, ecx
    rax = t473;

    // 0x141a218e5: mov ecx, dword ptr [rbp - 0x60]
    rcx = t291;

    // 0x141a218e8: shr ecx, 0x1e
    rcx = t474;

    // 0x141a218ef: add r14b, cl
    r14 = t475;

    // 0x141a218f2: mov r11d, dword ptr [rbp - 0x78]
    r11 = t450;

    // 0x141a218fb: and r11d, ecx
    r11 = t476;

    // 0x141a21901: mov esi, edi
    rsi = t463;

    // 0x141a21903: and esi, ecx
    rsi = t477;

    // 0x141a2190a: and r8d, eax
    r8 = t478;

    // 0x141a21914: mov ecx, dword ptr [rbp - 0x3c]
    rcx = t409;

    // 0x141a2191e: seta bl
    rbx = t479;

    // 0x141a21921: mov r13d, dword ptr [rbp - 0x13c]
    r13 = t480;

    // 0x141a21928: and r13b, byte ptr [rbp - 0x118]
    r13 = t481;

    // 0x141a2192f: mov eax, dword ptr [rbp - 0x140]
    rax = t482;

    // 0x141a21935: or al, r13b
    rax = t483;

    // 0x141a2193f: sete r13b
    r13 = t484;

    // 0x141a21943: and r13b, al
    r13 = t485;

    // 0x141a21946: or r13b, bl
    r13 = t486;

    // 0x141a21949: add r13b, r14b
    r13 = t487;

    // 0x141a2194c: mov ebx, dword ptr [rbp - 0xe0]
    rbx = t488;

    // 0x141a21952: and bl, byte ptr [rbp - 0x168]
    rbx = t489;

    // 0x141a21958: mov eax, dword ptr [rbp - 0x250]
    rax = t490;

    // 0x141a2195e: or al, bl
    rax = t491;

    // 0x141a21960: add r10d, edi
    r10 = t492;

    // 0x141a2196a: sete bl
    rbx = t493;

    // 0x141a2196d: and bl, al
    rbx = t494;

    // 0x141a2196f: mov edi, dword ptr [rbp - 0x144]
    rdi = t440;

    // 0x141a21978: seta cl
    rcx = t495;

    // 0x141a2197b: and r9b, byte ptr [rbp - 0x88]
    r9 = t496;

    // 0x141a21982: or r12b, r9b
    r12 = t497;

    // 0x141a21985: or cl, bl
    rcx = t498;

    // 0x141a2198d: sete al
    rax = t499;

    // 0x141a21990: and al, r12b
    rax = t500;

    // 0x141a21997: seta dl
    rdx = t501;

    // 0x141a2199a: mov edi, dword ptr [rbp - 0x50]
    rdi = t272;

    // 0x141a2199d: shr edi, 0x1e
    rdi = t502;

    // 0x141a219a0: imul edi, dword ptr [rbp - 0xf8]
    rdi = t503;

    // 0x141a219a7: mov ebx, dword ptr [rbp - 0x2a8]
    rbx = t377;

    // 0x141a219ad: imul ebx, dword ptr [rbp - 0xc]
    rbx = t504;

    // 0x141a219b1: add ebx, edi
    rbx = t505;

    // 0x141a219b3: mov edi, dword ptr [rbp - 0x2b0]
    rdi = t378;

    // 0x141a219b9: shr edi, 5
    rdi = t506;

    // 0x141a219bc: add edi, ebx
    rdi = t507;

    // 0x141a219be: mov ebx, edi
    rbx = t507;

    // 0x141a219c0: mov edi, dword ptr [rbp - 0x220]
    rdi = t361;

    // 0x141a219c6: shr edi, 5
    rdi = t508;

    // 0x141a219c9: add edi, ebx
    rdi = t509;

    // 0x141a219cb: mov ebx, edi
    rbx = t509;

    // 0x141a219cd: mov r8d, dword ptr [rbp - 0x180]
    r8 = t327;

    // 0x141a219d4: imul r8d, dword ptr [rbp - 0xbc]
    r8 = t510;

    // 0x141a219dc: mov edi, dword ptr [rbp - 0x224]
    rdi = t356;

    // 0x141a219e2: imul edi, dword ptr [rbp - 0x120]
    rdi = t511;

    // 0x141a219e9: add edi, ebx
    rdi = t512;

    // 0x141a219eb: add edi, r8d
    rdi = t513;

    // 0x141a219ee: or dl, al
    rdx = t514;

    // 0x141a219f6: mov eax, dword ptr [rbp - 0x218]
    rax = t388;

    // 0x141a219fc: shr eax, 5
    rax = t515;

    // 0x141a21a07: adc ax, di
    rax = t516;

    // 0x141a21a0a: mov edi, eax
    rdi = t517;

    // 0x141a21a0c: mov r10d, dword ptr [rbp - 0x78]
    r10 = t450;

    // 0x141a21a10: add r10d, dword ptr [rbp - 0x130]
    r10 = t518;

    // 0x141a21a17: mov eax, dword ptr [rbp - 0x2a0]
    rax = t393;

    // 0x141a21a1d: shr eax, 5
    rax = t519;

    // 0x141a21a25: and r10d, edx
    r10 = t520;

    // 0x141a21a2c: mov r11d, r10d
    r11 = t520;

    // 0x141a21a2f: adc ax, di
    rax = t521;

    // 0x141a21a32: mov r9d, eax
    r9 = t522;

    // 0x141a21a35: mov r14, qword ptr [rbp - 0x240]
    r14 = v20983;

    // 0x141a21a3c: mov r8, qword ptr [rbp - 0xf0]
    r8 = v20859;

    // 0x141a21a43: add r14d, r8d
    r14 = t523;

    // 0x141a21a46: mov eax, r14d
    rax = t523;

    // 0x141a21a49: and eax, edx
    rax = t524;

    // 0x141a21a51: seta dil
    rdi = t525;

    // 0x141a21a55: mov r10, qword ptr [rbp - 0x128]
    r10 = v21062;

    // 0x141a21a5c: lea ebx, [r14 + r10]
    rbx = t526;

    // 0x141a21a60: and ebx, edx
    rbx = t527;

    // 0x141a21a65: adc di, r9w
    rdi = t528;

    // 0x141a21a69: mov edx, dword ptr [rbp - 0x14c]
    rdx = t416;

    // 0x141a21a6f: imul edx, dword ptr [rbp - 0xd8]
    rdx = t529;

    // 0x141a21a76: mov eax, dword ptr [rbp - 0x110]
    rax = t410;

    // 0x141a21a7c: imul eax, dword ptr [rbp - 0x40]
    rax = t530;

    // 0x141a21a80: add eax, edx
    rax = t531;

    // 0x141a21a82: add eax, edi
    rax = t532;

    // 0x141a21a84: mov edx, eax
    rdx = t532;

    // 0x141a21a86: mov edi, dword ptr [rbp - 0x1c8]
    rdi = t417;

    // 0x141a21a8c: shr edi, 5
    rdi = t533;

    // 0x141a21a8f: mov eax, dword ptr [rbp - 0xa8]
    rax = t412;

    // 0x141a21a95: shr eax, 5
    rax = t534;

    // 0x141a21a98: add eax, edi
    rax = t535;

    // 0x141a21a9a: add eax, edx
    rax = t536;

    // 0x141a21aa2: movzx r12d, r13b
    r12 = t537;

    // 0x141a21aa6: mov edi, r12d
    rdi = t537;

    // 0x141a21aa9: and edi, 3
    rdi = t538;

    // 0x141a21aac: imul edi, dword ptr [rbp - 0xa0]
    rdi = t539;

    // 0x141a21ab3: mov r8, qword ptr [rbp - 0x18]
    r8 = v22233;

    // 0x141a21ab7: add r8d, dword ptr [rbp - 0x2b8]
    r8 = t540;

    // 0x141a21abe: add r8d, dword ptr [rbp - 0x48]
    r8 = t541;

    // 0x141a21ac2: add r8d, dword ptr [rbp - 0x58]
    r8 = t542;

    // 0x141a21acb: and r8d, edx
    r8 = t543;

    // 0x141a21ace: mov r9, r8
    r9 = v23107;

    // 0x141a21ad8: seta r8b
    r8 = t544;

    // 0x141a21adc: mov rax, qword ptr [rbp - 0x178]
    rax = v22287;

    // 0x141a21ae3: and eax, edx
    rax = t545;

    // 0x141a21ae8: mov r13d, dword ptr [rbp - 0x70]
    r13 = t546;

    // 0x141a21af0: seta r9b
    r9 = t547;

    // 0x141a21af4: mov r11d, dword ptr [rbp - 0x20]
    r11 = t385;

    // 0x141a21af8: add r11d, dword ptr [rbp - 0x90]
    r11 = t548;

    // 0x141a21aff: add r11d, dword ptr [rbp - 0x38]
    r11 = t549;

    // 0x141a21b03: add r11d, r14d
    r11 = t550;

    // 0x141a21b06: add r11d, r10d
    r11 = t551;

    // 0x141a21b09: add r11d, dword ptr [rbp - 0x98]
    r11 = t552;

    // 0x141a21b10: add r11d, dword ptr [rbp - 0xe8]
    r11 = t553;

    // 0x141a21b17: add r11d, dword ptr [rbp - 0x258]
    r11 = t554;

    // 0x141a21b1e: and r11d, edx
    r11 = t555;

    // 0x141a21b28: seta r10b
    r10 = t556;

    // 0x141a21b2c: and r15d, edx
    r15 = t557;

    // 0x141a21b3b: seta bl
    rbx = t558;

    // 0x141a21b43: seta dl
    rdx = t559;

    // 0x141a21b4e: adc r8w, word ptr [rbp - 0xa8]
    r8 = t560;

    // 0x141a21b56: add r8d, edi
    r8 = t561;

    // 0x141a21b59: add r10d, r9d
    r10 = t562;

    // 0x141a21b5c: add r10d, r8d
    r10 = t563;

    // 0x141a21b5f: add edx, ebx
    rdx = t564;

    // 0x141a21b61: add edx, r10d
    rdx = t565;

    // 0x141a21b64: mov ebx, dword ptr [rbp - 0x3c]
    rbx = t409;

    // 0x141a21b67: shr ebx, 9
    rbx = t566;

    // 0x141a21b6a: lea edi, [r12 + r12]
    rdi = t567;

    // 0x141a21b6e: or bl, dil
    rbx = t568;

    // 0x141a21b71: shr esi, 9
    rsi = t569;

    // 0x141a21b74: lea edi, [rdx + rdx]
    rdi = t570;

    // 0x141a21b77: or sil, dil
    rsi = t571;

    // 0x141a21b7a: and sil, bl
    rsi = t572;

    // 0x141a21b7d: add cl, r12b
    rcx = t573;

    // 0x141a21b80: add cl, dl
    rcx = t574;

    // 0x141a21b82: add sil, byte ptr [rbp - 0x88]
    rsi = t575;

    // 0x141a21b89: sub cl, sil
    rcx = t576;

    // 0x141a21b8c: movzx eax, cl
    rax = t577;

    // 0x141a21b96: shl eax, 0x1e
    rax = t578;

    // 0x141a21b9e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v22450;

    // 0x141a21ba2: and edx, ecx
    rdx = t579;

    // 0x141a21ba4: or edx, eax
    rdx = t580;

    // 0x141a21ba6: mov cl, byte ptr [rbp - 0x268]
    rcx = t581;

    // 0x141a21bac: shr edx, cl
    rdx = t582;

    // 0x141a21bae: mov rcx, qword ptr [rbp - 0x270]
    rcx = v19480;

    // 0x141a21bb5: lea eax, [rdx + rcx]
    rax = t583;

    // 0x141a21bb8: and ecx, edx
    rcx = t584;

    // 0x141a21bba: mov r9, rdx
    r9 = v23481;

    // 0x141a21bbd: add ecx, ecx
    rcx = t585;

    // 0x141a21bbf: mov r15d, eax
    r15 = t583;

    // 0x141a21bc2: sub eax, ecx
    rax = t586;

    // 0x141a21bc4: mov ecx, eax
    rcx = t586;

    // 0x141a21bc6: and ecx, r14d
    rcx = t587;

    // 0x141a21bc9: mov rsi, rcx
    rsi = v23526;

    // 0x141a21bd0: mov rcx, qword ptr [rbp - 0x138]
    rcx = v18009;

    // 0x141a21bd7: xor cl, 0x10
    rcx = t588;

    // 0x141a21bda: add cl, 0xd2
    rcx = t589;

    // 0x141a21be3: shl edx, cl
    rdx = t590;

    // 0x141a21be5: mov ecx, edx
    rcx = t590;

    // 0x141a21be7: mov edi, edx
    rdi = t590;

    // 0x141a21bef: and ecx, 0x1f
    rcx = t591;

    // 0x141a21bf8: mov edx, eax
    rdx = t586;

    // 0x141a21bfa: and edx, 0x1f
    rdx = t592;

    // 0x141a21bfd: mov r11d, edx
    r11 = t592;

    // 0x141a21c00: mov r13d, edx
    r13 = t592;

    // 0x141a21c06: imul r11d, ecx
    r11 = t593;

    // 0x141a21c0a: shr esi, 5
    rsi = t594;

    // 0x141a21c13: mov r12d, esi
    r12 = t594;

    // 0x141a21c16: imul r12d, ecx
    r12 = t595;

    // 0x141a21c1a: mov ecx, r12d
    rcx = t595;

    // 0x141a21c1d: shl ecx, 5
    rcx = t596;

    // 0x141a21c20: mov esi, edi
    rsi = t590;

    // 0x141a21c22: shr esi, 5
    rsi = t597;

    // 0x141a21c25: and esi, 0x1f
    rsi = t598;

    // 0x141a21c2e: imul r13d, esi
    r13 = t599;

    // 0x141a21c32: mov edi, r13d
    rdi = t599;

    // 0x141a21c35: shl edi, 5
    rdi = t600;

    // 0x141a21c38: add ecx, r11d
    rcx = t601;

    // 0x141a21c3b: mov r10d, ecx
    r10 = t601;

    // 0x141a21c3e: add ecx, edi
    rcx = t602;

    // 0x141a21c40: lea edx, [rcx + rax]
    rdx = t603;

    // 0x141a21c43: mov r14d, ecx
    r14 = t602;

    // 0x141a21c46: and ecx, eax
    rcx = t604;

    // 0x141a21c48: add ecx, ecx
    rcx = t605;

    // 0x141a21c4a: mov edi, edx
    rdi = t603;

    // 0x141a21c4c: sub edx, ecx
    rdx = t606;

    // 0x141a21c4e: mov esi, edx
    rsi = t606;

    // 0x141a21c50: mov ebx, dword ptr [rbp - 0xb8]
    rbx = t295;

    // 0x141a21c56: mov eax, ebx
    rax = t295;

    // 0x141a21c58: shr eax, 9
    rax = t607;

    // 0x141a21c5b: mov rcx, qword ptr [rbp - 0x260]
    rcx = v20721;

    // 0x141a21c62: lea eax, [rax + rcx*2]
    rax = t608;

    // 0x141a21c65: mov r8, r9
    r8 = v23501;

    // 0x141a21c6c: mov edx, r8d
    rdx = t582;

    // 0x141a21c6f: shr edx, 9
    rdx = t609;

    // 0x141a21c72: and edx, eax
    rdx = t610;

    // 0x141a21c74: mov r9d, edx
    r9 = t610;

    // 0x141a21c82: and r15d, eax
    r15 = t611;

    // 0x141a21c85: and r10d, eax
    r10 = t612;

    // 0x141a21c8c: and edi, eax
    rdi = t613;

    // 0x141a21c91: and r14d, eax
    r14 = t614;

    // 0x141a21c94: and esi, eax
    rsi = t615;

    // 0x141a21c99: mov eax, r8d
    rax = t582;

    // 0x141a21c9c: mov rdx, rax
    rdx = v23872;

    // 0x141a21c9f: shr edx, 0xa
    rdx = t616;

    // 0x141a21cac: lea edx, [rdx + rcx]
    rdx = t617;

    // 0x141a21caf: seta al
    rax = t618;

    // 0x141a21cb8: add edx, eax
    rdx = t619;

    // 0x141a21cba: mov ebx, edx
    rbx = t619;

    // 0x141a21cbc: sub edx, r9d
    rdx = t620;

    // 0x141a21cbf: mov esi, dword ptr [rbp - 0xb0]
    rsi = t590;

    // 0x141a21cc5: mov ecx, esi
    rcx = t590;

    // 0x141a21cc7: shr ecx, 0xa
    rcx = t621;

    // 0x141a21cca: and ecx, 0x1f
    rcx = t622;

    // 0x141a21ccd: mov edi, dword ptr [rbp - 0x70]
    rdi = t592;

    // 0x141a21cd0: mov r9d, edi
    r9 = t592;

    // 0x141a21cd3: imul r9d, ecx
    r9 = t623;

    // 0x141a21cde: mov eax, dword ptr [rbp - 0xa0]
    rax = t594;

    // 0x141a21ce4: mov r8d, eax
    r8 = t594;

    // 0x141a21ce7: imul r8d, dword ptr [rbp - 0x88]
    r8 = t624;

    // 0x141a21cef: add r9d, edx
    r9 = t625;

    // 0x141a21cf2: add r9d, r8d
    r9 = t626;

    // 0x141a21cf5: shr r12d, 5
    r12 = t627;

    // 0x141a21cf9: imul eax, ecx
    rax = t628;

    // 0x141a21d00: mov r10d, eax
    r10 = t628;

    // 0x141a21d03: shl r10d, 5
    r10 = t629;

    // 0x141a21d07: add r9d, r12d
    r9 = t630;

    // 0x141a21d0a: add r9d, r10d
    r9 = t631;

    // 0x141a21d12: and ebx, eax
    rbx = t632;

    // 0x141a21d1a: shr r13d, 5
    r13 = t633;

    // 0x141a21d1e: shr esi, 0xf
    rsi = t634;

    // 0x141a21d21: and esi, 0x1f
    rsi = t635;

    // 0x141a21d2a: imul edi, esi
    rdi = t636;

    // 0x141a21d30: shl edi, 5
    rdi = t637;

    // 0x141a21d39: add r13d, edi
    r13 = t638;

    // 0x141a21d3c: add r9d, r13d
    r9 = t639;

    // 0x141a21d46: seta al
    rax = t640;

    // 0x141a21d4f: sub r9d, eax
    r9 = t641;

    // 0x141a21d55: mov edi, dword ptr [rbp - 0x78]
    rdi = t612;

    // 0x141a21d5c: seta r15b
    r15 = t642;

    // 0x141a21d60: sub edx, eax
    rdx = t643;

    // 0x141a21d62: mov eax, edx
    rax = t643;

    // 0x14048796d: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x79;
    *(uint64_t*)0x7fff001fee38 = 0x140487972;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t644;
    *(uint8_t*)0x7fff001fee4e = t645;
    *(uint8_t*)0x7fff001fee4d = t646;
    *(uint8_t*)0x7fff001fee4c = t647;
    *(uint8_t*)0x7fff001fee4b = t648;
    *(uint8_t*)0x7fff001fee4a = t649;
    *(uint8_t*)0x7fff001fee49 = t650;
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
    *(uint8_t*)0x7fff001fee77 = t651;
    *(uint8_t*)0x7fff001fee76 = t652;
    *(uint8_t*)0x7fff001fee75 = t653;
    *(uint8_t*)0x7fff001fee74 = t654;
    *(uint8_t*)0x7fff001fee73 = t655;
    *(uint8_t*)0x7fff001fee72 = t656;
    *(uint8_t*)0x7fff001fee71 = t657;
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
    *(uint8_t*)0x7fff001fee97 = t658;
    *(uint8_t*)0x7fff001fee96 = t659;
    *(uint8_t*)0x7fff001fee95 = t660;
    *(uint8_t*)0x7fff001fee94 = t661;
    *(uint8_t*)0x7fff001fee93 = t662;
    *(uint8_t*)0x7fff001fee92 = t663;
    *(uint8_t*)0x7fff001fee91 = t664;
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
    *(uint8_t*)0x7fff001feecf = t665;
    *(uint8_t*)0x7fff001feece = t666;
    *(uint8_t*)0x7fff001feecd = t667;
    *(uint8_t*)0x7fff001feecc = t668;
    *(uint8_t*)0x7fff001feecb = t669;
    *(uint8_t*)0x7fff001feeca = t670;
    *(uint8_t*)0x7fff001feec9 = t671;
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
    *(uint8_t*)0x7fff001fee27 = t672;
    *(uint8_t*)0x7fff001fee26 = t673;
    *(uint8_t*)0x7fff001fee25 = t674;
    *(uint8_t*)0x7fff001fee24 = t675;
    *(uint8_t*)0x7fff001fee23 = t676;
    *(uint8_t*)0x7fff001fee22 = t677;
    *(uint8_t*)0x7fff001fee21 = t678;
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
    *(uint8_t*)0x7fff001fef2f = t679;
    *(uint8_t*)0x7fff001fef2e = t680;
    *(uint8_t*)0x7fff001fef2d = t681;
    *(uint8_t*)0x7fff001fef2c = t682;
    *(uint8_t*)0x7fff001fef2b = t683;
    *(uint8_t*)0x7fff001fef2a = t684;
    *(uint8_t*)0x7fff001fef29 = t685;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t686;
    *(uint8_t*)0x7fff001fef3e = t687;
    *(uint8_t*)0x7fff001fef3d = t688;
    *(uint8_t*)0x7fff001fef3c = t689;
    *(uint8_t*)0x7fff001fef3b = t690;
    *(uint8_t*)0x7fff001fef3a = t691;
    *(uint8_t*)0x7fff001fef39 = t692;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t693;
    *(uint8_t*)0x7fff001fef46 = t694;
    *(uint8_t*)0x7fff001fef45 = t695;
    *(uint8_t*)0x7fff001fef44 = t696;
    *(uint8_t*)0x7fff001fef43 = t697;
    *(uint8_t*)0x7fff001fef42 = t698;
    *(uint8_t*)0x7fff001fef41 = t699;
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
    *(uint8_t*)0x7fff001fef67 = t700;
    *(uint8_t*)0x7fff001fef66 = t701;
    *(uint8_t*)0x7fff001fef65 = t702;
    *(uint8_t*)0x7fff001fef64 = t703;
    *(uint8_t*)0x7fff001fef63 = t704;
    *(uint8_t*)0x7fff001fef62 = t705;
    *(uint8_t*)0x7fff001fef61 = t706;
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
    *(uint8_t*)0x7fff001fef97 = t707;
    *(uint8_t*)0x7fff001fef96 = t708;
    *(uint8_t*)0x7fff001fef95 = t709;
    *(uint8_t*)0x7fff001fef94 = t710;
    *(uint8_t*)0x7fff001fef93 = t711;
    *(uint8_t*)0x7fff001fef92 = t712;
    *(uint8_t*)0x7fff001fef91 = t713;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t714;
    *(uint8_t*)0x7fff001fef9e = t715;
    *(uint8_t*)0x7fff001fef9d = t716;
    *(uint8_t*)0x7fff001fef9c = t717;
    *(uint8_t*)0x7fff001fef9b = t718;
    *(uint8_t*)0x7fff001fef9a = t719;
    *(uint8_t*)0x7fff001fef99 = t720;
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
    *(uint8_t*)0x7fff001fefb7 = t721;
    *(uint8_t*)0x7fff001fefb6 = t722;
    *(uint8_t*)0x7fff001fefb5 = t723;
    *(uint8_t*)0x7fff001fefb4 = t724;
    *(uint8_t*)0x7fff001fefb3 = t725;
    *(uint8_t*)0x7fff001fefb2 = t726;
    *(uint8_t*)0x7fff001fefb1 = t727;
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

    // 0x14048797c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14000f8ea: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14000f8f8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14000f90a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14000f91c: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x67;
    *(uint8_t*)0x7fff001fefee = 0x11;
    *(uint8_t*)0x7fff001fefed = 0x93;
    *(uint8_t*)0x7fff001fefec = 0x8f;
    *(uint8_t*)0x7fff001fefeb = 0x8c;
    *(uint8_t*)0x7fff001fefea = 0x3;
    *(uint8_t*)0x7fff001fefe9 = 0xa7;
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x14000f931: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0x4d;
    *(uint8_t*)0x7fff001feff6 = 0x46;
    *(uint8_t*)0x7fff001feff5 = 0x5b;
    *(uint8_t*)0x7fff001feff4 = 0xff;
    *(uint8_t*)0x7fff001feff3 = 0xf4;
    *(uint8_t*)0x7fff001feff2 = 0xdb;
    *(uint8_t*)0x7fff001feff1 = 0x72;
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x140f8fb71: push rbp
    *(uint8_t*)0x7fff001fee37 = t700;
    *(uint8_t*)0x7fff001fee36 = t701;
    *(uint8_t*)0x7fff001fee35 = t702;
    *(uint8_t*)0x7fff001fee34 = t703;
    *(uint8_t*)0x7fff001fee33 = t704;
    *(uint8_t*)0x7fff001fee32 = t705;
    *(uint8_t*)0x7fff001fee31 = t706;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f8fb84: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v2831;

    // 0x140f8fba5: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb6dedb45997328e3;

    // 0x140f8fbb8: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb6dedb45997328e4;

    // 0x140f8fbc2: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2879;

    // 0x140f8fbf1: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2931;

    // 0x140f8fc02: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v2844;

    // 0x140f8fc7b: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8fc83: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8fcc7: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8fcd8: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8fce4: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f8fd4d: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3420;

    // 0x140f8fdc8: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t728;
    *(uint8_t*)0x7fff001fed16 = t729;
    *(uint8_t*)0x7fff001fed15 = t730;
    *(uint8_t*)0x7fff001fed14 = t731;
    *(uint8_t*)0x7fff001fed13 = t732;
    *(uint8_t*)0x7fff001fed12 = t733;
    *(uint8_t*)0x7fff001fed11 = t734;
    *(uint64_t*)0x7fff001fed10 = v3562;

    // 0x140f8fdd2: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3581;

    // 0x140f8fdf8: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x140f8fe3c: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x140f8fe79: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1eb36c5793155d14;

    // 0x140f8fe80: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3804;

    // 0x140f8ff38: mov dword ptr [rbp - 0x6c], ecx
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x140f8ff77: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v4087;

    // 0x140f8ff91: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v4132;

    // 0x140f8ffa6: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xefd7141aeb1b50b;

    // 0x140f8ffb9: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xefd7141aeb1b50c;

    // 0x140f90078: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4187;

    // 0x140f900b4: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v4461;

    // 0x140f900e0: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4508;

    // 0x140f90116: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v4579;

    // 0x140f90141: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf04a5b6124125b6b;

    // 0x140f90152: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf04a5b6124125b6c;

    // 0x140f901d2: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed73 = 0x2d;
    *(uint8_t*)0x7fff001fed72 = 0x7e;
    *(uint8_t*)0x7fff001fed71 = 0x6a;
    *(uint64_t*)0x7fff001fed70 = v4778;

    // 0x140f90215: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v4858;

    // 0x140f90227: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v2846;

    // 0x140f90241: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4919;

    // 0x140f90260: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v4661;

    // 0x140f90296: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5025;

    // 0x140f902ae: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5049;

    // 0x140f902e1: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x3a;
    *(uint8_t*)0x7fff001fed26 = 0x33;
    *(uint8_t*)0x7fff001fed25 = 0xe2;
    *(uint8_t*)0x7fff001fed24 = 0xd6;
    *(uint64_t*)0x7fff001fed20 = v5120;

    // 0x140f903d3: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v5390;

    // 0x140f90421: cmp r13, rcx
    *(bytes<0>*)<sym> = t735;

    // 0x140f9045b: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t736;
    *(uint8_t*)0x7fff001fed3e = t737;
    *(uint8_t*)0x7fff001fed3d = t738;
    *(uint8_t*)0x7fff001fed3c = t739;
    *(uint8_t*)0x7fff001fed3b = t740;
    *(uint8_t*)0x7fff001fed3a = t741;
    *(uint8_t*)0x7fff001fed39 = t742;
    *(uint64_t*)0x7fff001fed38 = v5558;

    // 0x140f90481: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5620;

    // 0x140f904a5: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v5663;

    // 0x140f904d8: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5684;

    // 0x140f904e0: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xfffff001;

    // 0x140f904e7: cmp edi, esi
    *(bytes<0>*)<sym> = 0xffee0001;

    // 0x140f90504: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f9050d: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xfffffd06;

    // 0x140f90513: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint64_t*)0x7fff001fedb8 = v5182;

    // 0x140f90523: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t743;
    *(uint8_t*)0x7fff001fed5e = t744;
    *(uint8_t*)0x7fff001fed5d = t745;
    *(uint8_t*)0x7fff001fed5c = t746;
    *(uint8_t*)0x7fff001fed5b = t747;
    *(uint8_t*)0x7fff001fed5a = t748;
    *(uint8_t*)0x7fff001fed59 = t749;
    *(uint64_t*)0x7fff001fed58 = v5885;

    // 0x140f90531: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v5898;

    // 0x140f9053f: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t750;
    *(uint8_t*)0x7fff001fed4e = t751;
    *(uint8_t*)0x7fff001fed4d = t752;
    *(uint8_t*)0x7fff001fed4c = t753;
    *(uint8_t*)0x7fff001fed4b = t754;
    *(uint8_t*)0x7fff001fed4a = t755;
    *(uint8_t*)0x7fff001fed49 = t756;
    *(uint64_t*)0x7fff001fed48 = v5911;

    // 0x140f90555: mov qword ptr [r11 + r9], r14
    *(uint64_t*)0x7fff001fed08 = v5928;

    // 0x140f90598: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f905a1: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f90667: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5540;

    // 0x140f90671: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6288;

    // 0x140f9069b: mov qword ptr [r15], rbx
    *(uint8_t*)0x7fff001fee47 = 0xc8;
    *(uint8_t*)0x7fff001fee46 = 0xc0;
    *(uint8_t*)0x7fff001fee45 = 0x79;
    *(uint8_t*)0x7fff001fee44 = 0x7f;
    *(uint8_t*)0x7fff001fee43 = 0xa4;
    *(uint8_t*)0x7fff001fee42 = 0xc0;
    *(uint8_t*)0x7fff001fee41 = 0xe2;
    *(uint64_t*)0x7fff001fee40 = v5671;

    // 0x140f9069e: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t757;
    *(uint8_t*)0x7fff001fee4e = t758;
    *(uint8_t*)0x7fff001fee4d = t759;
    *(uint8_t*)0x7fff001fee4c = t760;
    *(uint8_t*)0x7fff001fee4b = t761;
    *(uint8_t*)0x7fff001fee4a = t762;
    *(uint8_t*)0x7fff001fee49 = t763;
    *(uint64_t*)0x7fff001fee48 = v6210;

    // 0x140f906a2: mov qword ptr [r15 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t764;
    *(uint8_t*)0x7fff001fee76 = t765;
    *(uint8_t*)0x7fff001fee75 = t766;
    *(uint8_t*)0x7fff001fee74 = t767;
    *(uint8_t*)0x7fff001fee73 = t768;
    *(uint8_t*)0x7fff001fee72 = t769;
    *(uint8_t*)0x7fff001fee71 = t770;
    *(uint64_t*)0x7fff001fee70 = v6310;

    // 0x140f906ae: cmp qword ptr [rbp - 0x108], 0
    *(bytes<0>*)<sym> = v4087;

    // 0x140f9070f: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v6490;

    // 0x140f9072b: mov qword ptr [r15 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6508;

    // 0x140f9074e: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6571;

    // 0x140f9075d: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v6596;

    // 0x140f90765: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v6615;

    // 0x140f907b1: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6708;

    // 0x140f907d6: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v6753;

    // 0x140f907ff: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0b = 0xd5;
    *(uint8_t*)0x7fff001fee0a = 0x7b;
    *(uint8_t*)0x7fff001fee09 = 0x2d;
    *(uint64_t*)0x7fff001fee08 = v6791;

    // 0x140f9081c: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6837;

    // 0x140f9082e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6864;

    // 0x140f908dc: mov qword ptr [r9 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t771;
    *(uint8_t*)0x7fff001fee96 = t772;
    *(uint8_t*)0x7fff001fee95 = t773;
    *(uint8_t*)0x7fff001fee94 = t774;
    *(uint8_t*)0x7fff001fee93 = t775;
    *(uint8_t*)0x7fff001fee92 = t776;
    *(uint8_t*)0x7fff001fee91 = t777;
    *(uint64_t*)0x7fff001fee90 = v7028;

    // 0x140f90904: mov qword ptr [r9 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7099;

    // 0x140f90924: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t778;
    *(uint8_t*)0x7fff001fefb6 = t779;
    *(uint8_t*)0x7fff001fefb5 = t780;
    *(uint8_t*)0x7fff001fefb4 = t781;
    *(uint8_t*)0x7fff001fefb3 = t782;
    *(uint8_t*)0x7fff001fefb2 = t783;
    *(uint8_t*)0x7fff001fefb1 = t784;
    *(uint64_t*)0x7fff001fefb0 = v7134;

    // 0x140f909d6: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xea;
    *(uint8_t*)0x7fff001fefde = 0xd5;
    *(uint8_t*)0x7fff001fefdd = 0xa0;
    *(uint8_t*)0x7fff001fefdc = 0xf2;
    *(uint8_t*)0x7fff001fefdb = 0x90;
    *(uint8_t*)0x7fff001fefda = 0x1d;
    *(uint8_t*)0x7fff001fefd9 = 0xbd;
    *(uint64_t*)0x7fff001fefd8 = v7369;

    // 0x140f90a07: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x43;
    *(uint8_t*)0x7fff001fefe1 = 0x6b;
    *(uint64_t*)0x7fff001fefe0 = v7414;

    // 0x141a1ee0e: push rbp
    *(uint8_t*)0x7fff001fee37 = t785;
    *(uint8_t*)0x7fff001fee36 = t786;
    *(uint8_t*)0x7fff001fee35 = t787;
    *(uint8_t*)0x7fff001fee34 = t788;
    *(uint8_t*)0x7fff001fee33 = t789;
    *(uint8_t*)0x7fff001fee32 = t790;
    *(uint8_t*)0x7fff001fee31 = t791;
    *(uint64_t*)0x7fff001fee30 = v7529;

    // 0x141a1ee3e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x37fd8af60c80b0be;

    // 0x141a1ee52: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t792;
    *(uint8_t*)0x7fff001fee06 = t793;
    *(uint8_t*)0x7fff001fee05 = t794;
    *(uint8_t*)0x7fff001fee04 = t795;
    *(uint8_t*)0x7fff001fee03 = t796;
    *(uint8_t*)0x7fff001fee02 = t797;
    *(uint8_t*)0x7fff001fee01 = t798;
    *(uint64_t*)0x7fff001fee00 = v7558;

    // 0x141a1ee79: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = t799;
    *(uint8_t*)0x7fff001fec96 = t800;
    *(uint8_t*)0x7fff001fec95 = t801;
    *(uint8_t*)0x7fff001fec94 = t802;
    *(uint8_t*)0x7fff001fec93 = t803;
    *(uint8_t*)0x7fff001fec92 = t804;
    *(uint8_t*)0x7fff001fec91 = t805;
    *(uint64_t*)0x7fff001fec90 = v7627;

    // 0x141a1ee9a: mov qword ptr [rbp - 0x1a8], r8
    *(uint64_t*)0x7fff001fec88 = v7657;

    // 0x141a1eebe: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t806;
    *(uint8_t*)0x7fff001fec9e = t807;
    *(uint8_t*)0x7fff001fec9d = t808;
    *(uint8_t*)0x7fff001fec9c = t809;
    *(uint8_t*)0x7fff001fec9b = t810;
    *(uint8_t*)0x7fff001fec9a = t811;
    *(uint8_t*)0x7fff001fec99 = t812;
    *(uint64_t*)0x7fff001fec98 = v7695;

    // 0x141a1eee8: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v7743;

    // 0x141a1ef09: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v7781;

    // 0x141a1ef4a: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v7848;

    // 0x141a1ef6e: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v7886;

    // 0x141a1ef8f: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7924;

    // 0x141a1ef9d: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0xea;
    *(uint8_t*)0x7fff001fecde = 0xd5;
    *(uint8_t*)0x7fff001fecdd = 0xa0;
    *(uint8_t*)0x7fff001fecdc = 0xf2;
    *(uint8_t*)0x7fff001fecdb = 0x90;
    *(uint8_t*)0x7fff001fecda = 0x1d;
    *(uint8_t*)0x7fff001fecd9 = 0xbd;
    *(uint64_t*)0x7fff001fecd8 = v7560;

    // 0x141a1efaa: mov qword ptr [rbp - 0x280], rsi
    *(uint8_t*)0x7fff001febb7 = t813;
    *(uint8_t*)0x7fff001febb6 = t814;
    *(uint8_t*)0x7fff001febb5 = t815;
    *(uint8_t*)0x7fff001febb4 = t816;
    *(uint8_t*)0x7fff001febb3 = t817;
    *(uint8_t*)0x7fff001febb2 = t818;
    *(uint8_t*)0x7fff001febb1 = t819;
    *(uint64_t*)0x7fff001febb0 = v7963;

    // 0x141a1efc4: mov qword ptr [rbp - 0x1e8], r11
    *(uint8_t*)0x7fff001fec4f = 0x94;
    *(uint8_t*)0x7fff001fec4e = 0x53;
    *(uint8_t*)0x7fff001fec4d = 0xcb;
    *(uint8_t*)0x7fff001fec4c = 0xe8;
    *(uint64_t*)0x7fff001fec48 = v7956;

    // 0x141a1efe0: mov qword ptr [rbp - 0x400], rax
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v8028;

    // 0x141a1f027: mov qword ptr [rbp - 0x2f8], r12
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x7f;
    *(uint8_t*)0x7fff001feb3c = 0xff;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x1f;
    *(uint8_t*)0x7fff001feb39 = 0xee;
    *(uint64_t*)0x7fff001feb38 = v7153;

    // 0x141a1f0e2: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7579;

    // 0x141a1f107: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v8344;

    // 0x141a1f113: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8361;

    // 0x141a1f11b: mov qword ptr [rbp - 0x100], rbx
    *(uint64_t*)0x7fff001fed30 = v8376;

    // 0x141a1f12d: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v8393;

    // 0x141a1f13c: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8410;

    // 0x141a1f148: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8427;

    // 0x141a1f164: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t820;
    *(uint8_t*)0x7fff001fec96 = t821;
    *(uint8_t*)0x7fff001fec95 = t822;
    *(uint8_t*)0x7fff001fec94 = t823;
    *(uint8_t*)0x7fff001fec93 = t824;
    *(uint8_t*)0x7fff001fec92 = t825;
    *(uint8_t*)0x7fff001fec91 = t826;
    *(uint64_t*)0x7fff001fec90 = v8458;

    // 0x141a1f186: mov qword ptr [rbp - 0x198], r14
    *(uint8_t*)0x7fff001fec9f = t827;
    *(uint8_t*)0x7fff001fec9e = t828;
    *(uint8_t*)0x7fff001fec9d = t829;
    *(uint8_t*)0x7fff001fec9c = t830;
    *(uint8_t*)0x7fff001fec9b = t831;
    *(uint8_t*)0x7fff001fec9a = t832;
    *(uint8_t*)0x7fff001fec99 = t833;
    *(uint64_t*)0x7fff001fec98 = v8488;

    // 0x141a1f1c5: cmp di, si
    *(bytes<0>*)<sym> = 0x1;

    // 0x141a1f1d8: cmp dx, ax
    *(bytes<0>*)<sym> = 0xfc20;

    // 0x141a1f1e9: mov qword ptr [rbp - 0x350], rdx
    *(uint8_t*)0x7fff001feae7 = 0xc8;
    *(uint8_t*)0x7fff001feae6 = 0xc0;
    *(uint8_t*)0x7fff001feae5 = 0x79;
    *(uint8_t*)0x7fff001feae4 = 0x7f;
    *(uint8_t*)0x7fff001feae3 = 0xa4;
    *(uint8_t*)0x7fff001feae2 = 0xc0;
    *(uint8_t*)0x7fff001feae1 = 0xe2;
    *(uint64_t*)0x7fff001feae0 = v8627;

    // 0x141a1f1f4: mov qword ptr [rbp - 0x2e0], rdx
    *(uint8_t*)0x7fff001feb57 = t834;
    *(uint8_t*)0x7fff001feb56 = t835;
    *(uint8_t*)0x7fff001feb55 = t836;
    *(uint8_t*)0x7fff001feb54 = t837;
    *(uint8_t*)0x7fff001feb53 = t838;
    *(uint8_t*)0x7fff001feb52 = t839;
    *(uint8_t*)0x7fff001feb51 = t840;
    *(uint64_t*)0x7fff001feb50 = v8640;

    // 0x141a1f1ff: mov qword ptr [rbp - 0x278], rdx
    *(uint64_t*)0x7fff001febb8 = v8653;

    // 0x141a1f20a: mov qword ptr [rbp - 0x330], rdx
    *(uint8_t*)0x7fff001feb07 = t841;
    *(uint8_t*)0x7fff001feb06 = t842;
    *(uint8_t*)0x7fff001feb05 = t843;
    *(uint8_t*)0x7fff001feb04 = t844;
    *(uint8_t*)0x7fff001feb03 = t845;
    *(uint8_t*)0x7fff001feb02 = t846;
    *(uint8_t*)0x7fff001feb01 = t847;
    *(uint64_t*)0x7fff001feb00 = v8666;

    // 0x141a1f218: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t848;
    *(uint8_t*)0x7fff001fede6 = t849;
    *(uint8_t*)0x7fff001fede5 = t850;
    *(uint8_t*)0x7fff001fede4 = t851;
    *(uint8_t*)0x7fff001fede3 = t852;
    *(uint8_t*)0x7fff001fede2 = t853;
    *(uint8_t*)0x7fff001fede1 = t854;
    *(uint64_t*)0x7fff001fede0 = v8679;

    // 0x141a1f223: mov qword ptr [rbp - 0x428], rdx
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x1;
    *(uint8_t*)0x7fff001fea0b = 0x40;
    *(uint8_t*)0x7fff001fea0a = 0x0;
    *(uint8_t*)0x7fff001fea09 = 0x3d;
    *(uint64_t*)0x7fff001fea08 = v8692;

    // 0x141a1f231: mov qword ptr [rbp - 0x238], rdx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint64_t*)0x7fff001febf8 = v8705;

    // 0x141a1f23f: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8718;

    // 0x141a1f24d: mov qword ptr [rbp - 0x3e0], rdx
    *(uint8_t*)0x7fff001fea57 = t855;
    *(uint8_t*)0x7fff001fea56 = t856;
    *(uint8_t*)0x7fff001fea55 = t857;
    *(uint8_t*)0x7fff001fea54 = t858;
    *(uint8_t*)0x7fff001fea53 = t859;
    *(uint8_t*)0x7fff001fea52 = t860;
    *(uint8_t*)0x7fff001fea51 = t861;
    *(uint64_t*)0x7fff001fea50 = v8731;

    // 0x141a1f25b: mov qword ptr [rbp - 0x3f0], rdx
    *(uint8_t*)0x7fff001fea47 = t862;
    *(uint8_t*)0x7fff001fea46 = t863;
    *(uint8_t*)0x7fff001fea45 = t864;
    *(uint8_t*)0x7fff001fea44 = t865;
    *(uint8_t*)0x7fff001fea43 = t866;
    *(uint8_t*)0x7fff001fea42 = t867;
    *(uint8_t*)0x7fff001fea41 = t868;
    *(uint64_t*)0x7fff001fea40 = v8744;

    // 0x141a1f269: mov qword ptr [rbp - 0x3f8], rdx
    *(uint8_t*)0x7fff001fea3f = t869;
    *(uint8_t*)0x7fff001fea3e = t870;
    *(uint8_t*)0x7fff001fea3d = t871;
    *(uint8_t*)0x7fff001fea3c = t872;
    *(uint8_t*)0x7fff001fea3b = t873;
    *(uint8_t*)0x7fff001fea3a = t874;
    *(uint8_t*)0x7fff001fea39 = t875;
    *(uint64_t*)0x7fff001fea38 = v8757;

    // 0x141a1f277: mov qword ptr [rbp - 0x410], rdx
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint64_t*)0x7fff001fea20 = v8770;

    // 0x141a1f285: mov qword ptr [rbp - 0x418], rdx
    *(uint8_t*)0x7fff001fea1f = t876;
    *(uint8_t*)0x7fff001fea1e = t877;
    *(uint8_t*)0x7fff001fea1d = t878;
    *(uint8_t*)0x7fff001fea1c = t879;
    *(uint8_t*)0x7fff001fea1b = t880;
    *(uint8_t*)0x7fff001fea1a = t881;
    *(uint8_t*)0x7fff001fea19 = t882;
    *(uint64_t*)0x7fff001fea18 = v8783;

    // 0x141a1f293: mov qword ptr [rbp - 0x420], rdx
    *(uint8_t*)0x7fff001fea17 = t883;
    *(uint8_t*)0x7fff001fea16 = t884;
    *(uint8_t*)0x7fff001fea15 = t885;
    *(uint8_t*)0x7fff001fea14 = t886;
    *(uint8_t*)0x7fff001fea13 = t887;
    *(uint8_t*)0x7fff001fea12 = t888;
    *(uint8_t*)0x7fff001fea11 = t889;
    *(uint64_t*)0x7fff001fea10 = v8796;

    // 0x141a1f2a1: mov qword ptr [rbp - 0x340], rax
    *(uint8_t*)0x7fff001feaf7 = t890;
    *(uint8_t*)0x7fff001feaf6 = t891;
    *(uint8_t*)0x7fff001feaf5 = t892;
    *(uint8_t*)0x7fff001feaf4 = t893;
    *(uint8_t*)0x7fff001feaf3 = t894;
    *(uint8_t*)0x7fff001feaf2 = t895;
    *(uint8_t*)0x7fff001feaf1 = t896;
    *(uint64_t*)0x7fff001feaf0 = v8809;

    // 0x141a1f2b6: mov qword ptr [r9 + rdi], rax
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v8824;

    // 0x141a1f2ba: mov qword ptr [rbp - 0x2e8], r8
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v8043;

    // 0x141a1f2d1: cmp ax, dx
    *(bytes<0>*)<sym> = 0xfc01;

    // 0x141a1f315: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v8997;

    // 0x141a1f331: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t897;
    *(uint8_t*)0x7fff001feca6 = t898;
    *(uint8_t*)0x7fff001feca5 = t899;
    *(uint8_t*)0x7fff001feca4 = t900;
    *(uint8_t*)0x7fff001feca3 = t901;
    *(uint8_t*)0x7fff001feca2 = t902;
    *(uint8_t*)0x7fff001feca1 = t903;
    *(uint64_t*)0x7fff001feca0 = v9022;

    // 0x141a1f34f: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t904;
    *(uint8_t*)0x7fff001fed3e = t905;
    *(uint8_t*)0x7fff001fed3d = t906;
    *(uint8_t*)0x7fff001fed3c = t907;
    *(uint8_t*)0x7fff001fed3b = t908;
    *(uint8_t*)0x7fff001fed3a = t909;
    *(uint8_t*)0x7fff001fed39 = t910;
    *(uint64_t*)0x7fff001fed38 = v9077;

    // 0x141a1f35e: mov qword ptr [rbp - 0x408], rax
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v9098;

    // 0x141a1f36d: mov qword ptr [rbp - 0x338], rax
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v9113;

    // 0x141a1f37f: mov qword ptr [rbp - 0x2d0], rax
    *(uint64_t*)0x7fff001feb60 = v9128;

    // 0x141a1f391: mov qword ptr [rbp - 0x2d8], rax
    *(uint64_t*)0x7fff001feb58 = v9143;

    // 0x141a1f3a0: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v9158;

    // 0x141a1f3af: mov qword ptr [rbp - 0x2c8], rax
    *(uint64_t*)0x7fff001feb68 = v9173;

    // 0x141a1f3c1: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9188;

    // 0x141a1f3db: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9207;

    // 0x141a1f3f5: mov dword ptr [rbp - 0x324], edi
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint32_t*)0x7fff001feb0c = 0x0;

    // 0x141a1f3ff: mov qword ptr [rbp - 0x3e8], rcx
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v9266;

    // 0x141a1f426: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9316;

    // 0x141a1f43c: mov qword ptr [rbp - 0x2c0], r10
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v9314;

    // 0x141a1f45a: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a1f464: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a1f498: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9495;

    // 0x141a1f4a6: mov qword ptr [rbp - 0x348], r14
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v9255;

    // 0x141a1f4b7: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v9544;

    // 0x141a1f4d7: cmp si, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a1f4ed: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a1f507: cmp r8w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a1f51d: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a1f5e3: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a1f5fe: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v10034;

    // 0x141a1f620: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v10096;

    // 0x141a1f62b: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x68;

    // 0x141a1f634: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10126;

    // 0x141a1f63b: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v10069;

    // 0x141a1f648: mov dword ptr [rbp - 0x138], ebx
    *(uint32_t*)0x7fff001fecf8 = 0x3c9;

    // 0x141a1f660: mov qword ptr [rbp - 0x188], rax
    *(uint64_t*)0x7fff001feca8 = v10197;

    // 0x141a1f670: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v10224;

    // 0x141a1f67c: cmp r9w, word ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x100;

    // 0x141a1f689: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10268;

    // 0x141a1f6b9: cmp dword ptr [rbp - 0xf0], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a1f6c2: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a1f704: cmp word ptr [rbp - 0x38], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a1f726: test ebx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a1f735: cmp ax, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a1f759: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a1f7a7: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v10663;

    // 0x141a1f7ad: test dword ptr [rbp - 0x58], 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a1f7d3: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a1f7e9: cmp cx, r13w
    *(bytes<0>*)<sym> = 0x298;

    // 0x141a1f807: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10781;

    // 0x141a1f813: cmp word ptr [rbp - 0xd0], r13w
    *(bytes<0>*)<sym> = 0x170;

    // 0x141a1f863: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v10924;

    // 0x141a1f8c0: cmp r11w, r15w
    *(bytes<0>*)<sym> = 0xff53;

    // 0x141a1f8cc: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v11119;

    // 0x141a1f8ed: cmp r13w, r15w
    *(bytes<0>*)<sym> = 0xffa6;

    // 0x141a1f8f7: mov dword ptr [rbp - 0x188], eax
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x141a1f91e: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a1f930: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a1f941: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x24a;

    // 0x141a1f952: cmp si, r10w
    *(bytes<0>*)<sym> = 0x1b6;

    // 0x141a1f973: cmp word ptr [rbp - 0x68], r8w
    *(bytes<0>*)<sym> = 0xfe00;

    // 0x141a1f981: cmp r8w, r14w
    *(bytes<0>*)<sym> = 0xffff;

    // 0x141a1f98c: test dword ptr [rbp - 0x58], 0x3ff
    *(bytes<0>*)<sym> = 0x81;

    // 0x141a1f99e: cmp r12w, r10w
    *(bytes<0>*)<sym> = 0xff7f;

    // 0x141a1f9ce: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v11511;

    // 0x141a1fa19: cmp di, cx
    *(bytes<0>*)<sym> = 0xfe00;

    // 0x141a1fa4f: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v11688;

    // 0x141a1fa68: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v11719;

    // 0x141a1fa8a: cmp r14w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a1fa91: mov dword ptr [rbp - 0x100], ebx
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x141a1fada: mov dword ptr [rbp - 8], edi
    *(uint32_t*)0x7fff001fee28 = 0x287;

    // 0x141a1fae9: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v11933;

    // 0x141a1faef: cmp word ptr [rbp - 0x80], 0x37
    *(bytes<0>*)<sym> = 0x2a1;

    // 0x141a1faf7: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x141a1faff: cmp r12w, r15w
    *(bytes<0>*)<sym> = 0xfd5f;

    // 0x141a1fb0d: cmp bx, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a1fb15: mov dword ptr [rbp - 0x1c0], edi
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x141a1fb2d: mov dword ptr [rbp - 0x1b0], r15d
    *(uint32_t*)0x7fff001fec80 = 0x1;

    // 0x141a1fb49: cmp r13w, r9w
    *(bytes<0>*)<sym> = 0xfffa;

    // 0x141a1fb5a: test r10d, 0x3ff
    *(bytes<0>*)<sym> = 0x26;

    // 0x141a1fb64: mov dword ptr [rbp - 0x1b8], ecx
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x141a1fb72: cmp bx, r14w
    *(bytes<0>*)<sym> = 0xffda;

    // 0x141a1fbb7: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v12268;

    // 0x141a1fbea: mov dword ptr [rbp - 0xf0], r12d
    *(uint32_t*)0x7fff001fed40 = 0xf;

    // 0x141a1fc04: cmp word ptr [rbp - 8], bx
    *(bytes<0>*)<sym> = 0xffc0;

    // 0x141a1fc0e: mov dword ptr [rbp - 0x90], ecx
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x141a1fc22: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x3c0;

    // 0x141a1fc2c: mov dword ptr [rbp - 0xd0], ebx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x141a1fcdc: cmp esi, r10d
    *(bytes<0>*)<sym> = 0xfffffed0;

    // 0x141a1fced: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v12710;

    // 0x141a1fcff: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v12748;

    // 0x141a1fd27: mov dword ptr [rbp - 0x128], eax
    *(uint32_t*)0x7fff001fed08 = 0xf;

    // 0x141a1fd30: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0xffcdf000;

    // 0x141a1fd37: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x430000;

    // 0x141a1fd55: cmp dword ptr [rbp - 0xc8], 0x1ba
    *(bytes<0>*)<sym> = 0xf;

    // 0x141a1fd7f: cmp dword ptr [rbp - 0x80], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a1fd8f: cmp di, word ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a1fdb4: test r9d, 0x3ff
    *(bytes<0>*)<sym> = 0x1f5;

    // 0x141a1fdc8: cmp di, r9w
    *(bytes<0>*)<sym> = 0xfe0b;

    // 0x141a1fdd9: cmp word ptr [rbp - 0x70], r12w
    *(bytes<0>*)<sym> = 0xffeb;

    // 0x141a1fe08: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x3f6;

    // 0x141a1fe15: cmp r11w, r9w
    *(bytes<0>*)<sym> = 0xfff6;

    // 0x141a1fe67: cmp dword ptr [rbp - 0x130], esi
    *(bytes<0>*)<sym> = 0xfffffcc2;

    // 0x141a1fe72: test dword ptr [rbp - 0x60], 0x3ff
    *(bytes<0>*)<sym> = 0xc2;

    // 0x141a1fec2: cmp r9d, esi
    *(bytes<0>*)<sym> = 0xffffff90;

    // 0x141a1fecf: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x390;

    // 0x141a1ff09: cmp cx, ax
    *(bytes<0>*)<sym> = 0x300;

    // 0x141a1ff22: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v13556;

    // 0x141a1ff92: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t911;
    *(uint8_t*)0x7fff001fee1e = t912;
    *(uint8_t*)0x7fff001fee1d = t913;
    *(uint8_t*)0x7fff001fee1c = t914;
    *(uint8_t*)0x7fff001fee1b = t915;
    *(uint8_t*)0x7fff001fee1a = t916;
    *(uint8_t*)0x7fff001fee19 = t917;
    *(uint64_t*)0x7fff001fee18 = v13662;

    // 0x141a1fff4: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a20015: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a2003c: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a20094: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v13972;

    // 0x141a200c2: cmp bl, dil
    *(bytes<0>*)<sym> = 0xf0;

    // 0x141a200ca: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a200f3: mov qword ptr [rbp - 0x1b8], r14
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v14037;

    // 0x141a20114: cmp r14w, bx
    *(bytes<0>*)<sym> = 0xfe00;

    // 0x141a20123: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a2013c: test eax, eax
    *(bytes<0>*)<sym> = 0x342;

    // 0x141a2014e: cmp ax, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a2017b: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a201f6: mov dword ptr [rbp - 0x310], eax
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x2;
    *(uint8_t*)0x7fff001feb20 = 0x90;
    *(uint32_t*)0x7fff001feb20 = 0x290;

    // 0x141a2020c: mov qword ptr [rbp - 0x3c8], r8
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x1f;
    *(uint8_t*)0x7fff001fea69 = 0xa7;
    *(uint64_t*)0x7fff001fea68 = v14547;

    // 0x141a2021c: mov dword ptr [rbp - 0x314], esi
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x3;
    *(uint8_t*)0x7fff001feb1c = 0x42;
    *(uint32_t*)0x7fff001feb1c = 0x342;

    // 0x141a20222: cmp ax, bx
    *(bytes<0>*)<sym> = 0x1;

    // 0x141a2023d: mov qword ptr [rbp - 0x3b8], r11
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x7e;
    *(uint8_t*)0x7fff001fea7a = 0x9d;
    *(uint8_t*)0x7fff001fea79 = 0xa;
    *(uint64_t*)0x7fff001fea78 = v14545;

    // 0x141a20248: mov dword ptr [rbp - 0x320], r8d
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x7;
    *(uint8_t*)0x7fff001feb10 = 0xe9;
    *(uint32_t*)0x7fff001feb10 = 0x7e9;

    // 0x141a20257: mov dword ptr [rbp - 0x31c], eax
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x3;
    *(uint8_t*)0x7fff001feb14 = 0xe9;
    *(uint32_t*)0x7fff001feb14 = 0x3e9;

    // 0x141a2025d: cmp si, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a20282: mov dword ptr [rbp - 0x318], eax
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint8_t*)0x7fff001feb18 = 0x1;
    *(uint32_t*)0x7fff001feb18 = 0x1;

    // 0x141a20288: cmp si, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a2029e: mov qword ptr [rbp - 0x3b0], r14
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x7e;
    *(uint8_t*)0x7fff001fea82 = 0x9d;
    *(uint8_t*)0x7fff001fea81 = 0xa;
    *(uint64_t*)0x7fff001fea80 = v14769;

    // 0x141a203ba: movzx eax, al
    *(bytes<0>*)<sym> = t918;
    *(bytes<0>*)<sym> = t919;

    // 0x141a2042b: test rdi, rdi
    *(bytes<0>*)<sym> = v15001;

    // 0x141a20431: and r10d, eax
    *(bytes<0>*)<sym> = t920;

    // 0x141a20461: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t921;
    *(uint8_t*)0x7fff001fee06 = t922;
    *(uint8_t*)0x7fff001fee05 = t923;
    *(uint8_t*)0x7fff001fee04 = t924;
    *(uint8_t*)0x7fff001fee03 = t925;
    *(uint8_t*)0x7fff001fee02 = t926;
    *(uint8_t*)0x7fff001fee01 = t927;
    *(uint64_t*)0x7fff001fee00 = v15289;

    // 0x141a20510: mov qword ptr [rbp - 0x3d8], rbx
    *(uint8_t*)0x7fff001fea5f = t928;
    *(uint8_t*)0x7fff001fea5e = t929;
    *(uint8_t*)0x7fff001fea5d = t930;
    *(uint8_t*)0x7fff001fea5c = t931;
    *(uint8_t*)0x7fff001fea5b = t932;
    *(uint8_t*)0x7fff001fea5a = t933;
    *(uint8_t*)0x7fff001fea59 = t934;
    *(uint64_t*)0x7fff001fea58 = v15411;

    // 0x141a20517: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = t935;
    *(uint8_t*)0x7fff001fec9e = t936;
    *(uint8_t*)0x7fff001fec9d = t937;
    *(uint8_t*)0x7fff001fec9c = t938;
    *(uint8_t*)0x7fff001fec9b = t939;
    *(uint8_t*)0x7fff001fec9a = t940;
    *(uint8_t*)0x7fff001fec99 = t941;
    *(uint64_t*)0x7fff001fec98 = v15241;

    // 0x141a20531: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a20575: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a20588: mov qword ptr [rbp - 0x1c0], r11
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v15167;

    // 0x141a205bb: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a205cf: and ebx, r12d
    *(bytes<0>*)<sym> = t942;

    // 0x141a205f7: and r10d, ebx
    *(bytes<0>*)<sym> = t943;

    // 0x141a205fd: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = t944;
    *(uint8_t*)0x7fff001feca6 = t945;
    *(uint8_t*)0x7fff001feca5 = t946;
    *(uint8_t*)0x7fff001feca4 = t947;
    *(uint8_t*)0x7fff001feca3 = t948;
    *(uint8_t*)0x7fff001feca2 = t949;
    *(uint8_t*)0x7fff001feca1 = t950;
    *(uint64_t*)0x7fff001feca0 = v15776;

    // 0x141a20626: mov qword ptr [rbp - 0x3d0], rdi
    *(uint8_t*)0x7fff001fea67 = t951;
    *(uint8_t*)0x7fff001fea66 = t952;
    *(uint8_t*)0x7fff001fea65 = t953;
    *(uint8_t*)0x7fff001fea64 = t954;
    *(uint8_t*)0x7fff001fea63 = t955;
    *(uint8_t*)0x7fff001fea62 = t956;
    *(uint8_t*)0x7fff001fea61 = t957;
    *(uint64_t*)0x7fff001fea60 = v15837;

    // 0x141a206eb: mov qword ptr [rbp - 0x1a0], r14
    *(uint8_t*)0x7fff001fec97 = t958;
    *(uint8_t*)0x7fff001fec96 = t959;
    *(uint8_t*)0x7fff001fec95 = t960;
    *(uint8_t*)0x7fff001fec94 = t961;
    *(uint8_t*)0x7fff001fec93 = t962;
    *(uint8_t*)0x7fff001fec92 = t963;
    *(uint8_t*)0x7fff001fec91 = t964;
    *(uint64_t*)0x7fff001fec90 = v16063;

    // 0x141a20723: mov dword ptr [r15 + rcx], edx
    *(uint8_t*)0x7fff001feac3 = 0x7e;
    *(uint8_t*)0x7fff001feac2 = 0x9d;
    *(uint8_t*)0x7fff001feac1 = 0xa;
    *(uint8_t*)0x7fff001feac0 = 0x91;
    *(uint32_t*)0x7fff001feac0 = 0x7e9d0a91;

    // 0x141a2073d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd90551d17b145d44;

    // 0x141a2076f: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v16220;

    // 0x141a2078a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t965;
    *(uint8_t*)0x7fff001fee06 = t966;
    *(uint8_t*)0x7fff001fee05 = t967;
    *(uint8_t*)0x7fff001fee04 = t968;
    *(uint8_t*)0x7fff001fee03 = t969;
    *(uint8_t*)0x7fff001fee02 = t970;
    *(uint8_t*)0x7fff001fee01 = t971;
    *(uint64_t*)0x7fff001fee00 = v16260;

    // 0x141a20807: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v16411;

    // 0x141a2083a: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a20879: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a208b8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a208d0: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v16635;

    // 0x141a20906: mov qword ptr [rbp - 0x3c0], rdi
    *(uint8_t*)0x7fff001fea77 = 0x4e;
    *(uint8_t*)0x7fff001fea76 = 0xd8;
    *(uint8_t*)0x7fff001fea75 = 0xce;
    *(uint8_t*)0x7fff001fea74 = 0xb6;
    *(uint8_t*)0x7fff001fea73 = 0x97;
    *(uint8_t*)0x7fff001fea72 = 0xce;
    *(uint8_t*)0x7fff001fea71 = 0x93;
    *(uint64_t*)0x7fff001fea70 = v16706;

    // 0x141a20957: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v16798;

    // 0x141a209c9: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc4193a7dbaa1e18e;

    // 0x141a20a10: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xbac594155576efc2;

    // 0x141a20a5a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2a9eb266499acd8b;

    // 0x141a20a8d: mov qword ptr [rbp - 0x3a8], rax
    *(uint8_t*)0x7fff001fea8f = 0x46;
    *(uint8_t*)0x7fff001fea8e = 0x29;
    *(uint8_t*)0x7fff001fea8d = 0x1c;
    *(uint8_t*)0x7fff001fea8c = 0xe4;
    *(uint8_t*)0x7fff001fea8b = 0x48;
    *(uint8_t*)0x7fff001fea8a = 0xe7;
    *(uint8_t*)0x7fff001fea89 = 0xba;
    *(uint64_t*)0x7fff001fea88 = v17152;

    // 0x141a20acf: mov qword ptr [rbp - 0x3a0], rdx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v17248;

    // 0x141a20ad9: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t972;
    *(uint8_t*)0x7fff001fec96 = t973;
    *(uint8_t*)0x7fff001fec95 = t974;
    *(uint8_t*)0x7fff001fec94 = t975;
    *(uint8_t*)0x7fff001fec93 = t976;
    *(uint8_t*)0x7fff001fec92 = t977;
    *(uint8_t*)0x7fff001fec91 = t978;
    *(uint64_t*)0x7fff001fec90 = v17270;

    // 0x141a20b56: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = t979;
    *(uint8_t*)0x7fff001feb56 = t980;
    *(uint8_t*)0x7fff001feb55 = t981;
    *(uint8_t*)0x7fff001feb54 = t982;
    *(uint8_t*)0x7fff001feb53 = t983;
    *(uint8_t*)0x7fff001feb52 = t984;
    *(uint8_t*)0x7fff001feb51 = t985;
    *(uint64_t*)0x7fff001feb50 = v17433;

    // 0x141a20b72: mov qword ptr [rbp - 0x280], rsi
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v17422;

    // 0x141a20b7c: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v17479;

    // 0x141a20b98: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = t986;
    *(uint8_t*)0x7fff001feb66 = t987;
    *(uint8_t*)0x7fff001feb65 = t988;
    *(uint8_t*)0x7fff001feb64 = t989;
    *(uint8_t*)0x7fff001feb63 = t990;
    *(uint8_t*)0x7fff001feb62 = t991;
    *(uint8_t*)0x7fff001feb61 = t992;
    *(uint64_t*)0x7fff001feb60 = v17514;

    // 0x141a20bbc: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = t993;
    *(uint8_t*)0x7fff001feb6e = t994;
    *(uint8_t*)0x7fff001feb6d = t995;
    *(uint8_t*)0x7fff001feb6c = t996;
    *(uint8_t*)0x7fff001feb6b = t997;
    *(uint8_t*)0x7fff001feb6a = t998;
    *(uint8_t*)0x7fff001feb69 = t999;
    *(uint64_t*)0x7fff001feb68 = v17551;

    // 0x141a20c01: mov qword ptr [rbp - 0x398], rcx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v17632;

    // 0x141a20c0b: mov qword ptr [rbp - 0x390], rdx
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v17651;

    // 0x141a20c3b: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xff62f570;

    // 0x141a20c42: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x120;

    // 0x141a20c55: test edi, edi
    *(bytes<0>*)<sym> = 0x7e;

    // 0x141a20c5d: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a20c88: mov qword ptr [rbp - 0x380], rax
    *(uint8_t*)0x7fff001feab7 = 0x2a;
    *(uint8_t*)0x7fff001feab6 = 0x83;
    *(uint8_t*)0x7fff001feab5 = 0xd7;
    *(uint8_t*)0x7fff001feab4 = 0xc5;
    *(uint8_t*)0x7fff001feab3 = 0xf5;
    *(uint8_t*)0x7fff001feab2 = 0xc0;
    *(uint8_t*)0x7fff001feab1 = 0x82;
    *(uint64_t*)0x7fff001feab0 = v17853;

    // 0x141a20cc6: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0xd5;
    *(uint8_t*)0x7fff001febbe = 0x7c;
    *(uint8_t*)0x7fff001febbd = 0x28;
    *(uint8_t*)0x7fff001febbc = 0x3a;
    *(uint8_t*)0x7fff001febbb = 0xa;
    *(uint8_t*)0x7fff001febba = 0x3f;
    *(uint8_t*)0x7fff001febb9 = 0x7e;
    *(uint64_t*)0x7fff001febb8 = v17912;

    // 0x141a20d00: mov esi, eax
    *(bytes<0>*)<sym> = t1000;

    // 0x141a20d02: xor esi, edx
    *(bytes<0>*)<sym> = t1001;

    // 0x141a20d12: mov r9d, edx
    *(bytes<0>*)<sym> = t1002;

    // 0x141a20d15: xor r9d, 0xffe375b1
    *(bytes<0>*)<sym> = t1003;

    // 0x141a20d1c: add r9d, 0x246176
    *(bytes<0>*)<sym> = t1004;

    // 0x141a20d30: lea esi, [r9 + rcx]
    *(bytes<0>*)<sym> = t1005;

    // 0x141a20d43: mov eax, ecx
    *(bytes<0>*)<sym> = t1005;

    // 0x141a20d52: cmp bl, dil
    *(bytes<0>*)<sym> = t1006;

    // 0x141a20d5c: cmp bl, sil
    *(bytes<0>*)<sym> = t1006;

    // 0x141a20d69: mov qword ptr [rbp - 0x378], r9
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v18160;

    // 0x141a20db3: lea esi, [r9 + rdx]
    *(bytes<0>*)<sym> = t1007;

    // 0x141a20db9: lea edi, [rsi + rcx]
    *(bytes<0>*)<sym> = t1008;

    // 0x141a20dcd: movzx ecx, cl
    *(bytes<0>*)<sym> = t1009;
    *(bytes<0>*)<sym> = t1010;

    // 0x141a20dd2: and esi, 0x1f
    *(bytes<0>*)<sym> = t1011;

    // 0x141a20dd5: mov dword ptr [rbp - 0x150], esi
    *(uint8_t*)0x7fff001fece3 = t1012;
    *(uint8_t*)0x7fff001fece2 = t1013;
    *(uint8_t*)0x7fff001fece1 = t1014;
    *(uint8_t*)0x7fff001fece0 = t1015;
    *(uint32_t*)0x7fff001fece0 = v18281;

    // 0x141a20e00: shl esi, cl
    *(bytes<0>*)<sym> = t1016;

    // 0x141a20e02: mov dword ptr [rbp - 0x1e8], esi
    *(uint8_t*)0x7fff001fec4b = t1017;
    *(uint8_t*)0x7fff001fec4a = t1018;
    *(uint8_t*)0x7fff001fec49 = t1019;
    *(uint32_t*)0x7fff001fec48 = v18326;

    // 0x141a20e08: and esi, 0x1f
    *(bytes<0>*)<sym> = t1020;

    // 0x141a20e0b: mov dword ptr [rbp - 0x238], esi
    *(uint8_t*)0x7fff001febfb = t1021;
    *(uint8_t*)0x7fff001febfa = t1022;
    *(uint8_t*)0x7fff001febf9 = t1023;
    *(uint32_t*)0x7fff001febf8 = v18341;

    // 0x141a20e11: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t1024;
    *(uint8_t*)0x7fff001fecfe = t1025;
    *(uint8_t*)0x7fff001fecfd = t1026;
    *(uint8_t*)0x7fff001fecfc = t1027;
    *(uint8_t*)0x7fff001fecfb = t1028;
    *(uint8_t*)0x7fff001fecfa = t1029;
    *(uint8_t*)0x7fff001fecf9 = t1030;
    *(uint64_t*)0x7fff001fecf8 = v18009;

    // 0x141a20e1b: xor ecx, 0xdd42ebfc
    *(bytes<0>*)<sym> = t1031;

    // 0x141a20e21: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t1032;
    *(uint8_t*)0x7fff001fec5e = t1033;
    *(uint8_t*)0x7fff001fec5d = t1034;
    *(uint8_t*)0x7fff001fec5c = t1035;
    *(uint8_t*)0x7fff001fec5b = t1036;
    *(uint8_t*)0x7fff001fec5a = t1037;
    *(uint8_t*)0x7fff001fec59 = t1038;
    *(uint64_t*)0x7fff001fec58 = v18370;

    // 0x141a20e28: mov qword ptr [rbp - 0x1e0], r14
    *(uint8_t*)0x7fff001fec57 = t1039;
    *(uint8_t*)0x7fff001fec56 = t1040;
    *(uint8_t*)0x7fff001fec55 = t1041;
    *(uint8_t*)0x7fff001fec54 = t1042;
    *(uint8_t*)0x7fff001fec53 = t1043;
    *(uint8_t*)0x7fff001fec52 = t1044;
    *(uint8_t*)0x7fff001fec51 = t1045;
    *(uint64_t*)0x7fff001fec50 = v18189;

    // 0x141a20e2f: mov ecx, r14d
    *(bytes<0>*)<sym> = t1046;

    // 0x141a20e38: and ecx, r11d
    *(bytes<0>*)<sym> = t1047;

    // 0x141a20e3b: mov dword ptr [rbp - 0x1d0], ecx
    *(uint8_t*)0x7fff001fec63 = t1048;
    *(uint8_t*)0x7fff001fec62 = t1049;
    *(uint8_t*)0x7fff001fec61 = t1050;
    *(uint8_t*)0x7fff001fec60 = t1051;
    *(uint32_t*)0x7fff001fec60 = v18404;

    // 0x141a20e41: mov esi, r14d
    *(bytes<0>*)<sym> = t1046;

    // 0x141a20e49: and esi, ecx
    *(bytes<0>*)<sym> = t1052;

    // 0x141a20e4b: mov dword ptr [rbp - 0x24], esi
    *(uint8_t*)0x7fff001fee0f = t1053;
    *(uint8_t*)0x7fff001fee0e = t1054;
    *(uint8_t*)0x7fff001fee0d = t1055;
    *(uint8_t*)0x7fff001fee0c = t1056;
    *(uint32_t*)0x7fff001fee0c = v18424;

    // 0x141a20e51: xor esi, 0xcc28cddd
    *(bytes<0>*)<sym> = t1057;

    // 0x141a20e57: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t1058;
    *(uint8_t*)0x7fff001fee2e = t1059;
    *(uint8_t*)0x7fff001fee2d = t1060;
    *(uint8_t*)0x7fff001fee2c = t1061;
    *(uint8_t*)0x7fff001fee2b = t1062;
    *(uint8_t*)0x7fff001fee2a = t1063;
    *(uint8_t*)0x7fff001fee29 = t1064;
    *(uint64_t*)0x7fff001fee28 = v18442;

    // 0x141a20e5b: mov qword ptr [rbp - 0x1c8], r15
    *(uint8_t*)0x7fff001fec6f = t1065;
    *(uint8_t*)0x7fff001fec6e = t1066;
    *(uint8_t*)0x7fff001fec6d = t1067;
    *(uint8_t*)0x7fff001fec6c = t1068;
    *(uint8_t*)0x7fff001fec6b = t1069;
    *(uint8_t*)0x7fff001fec6a = t1070;
    *(uint8_t*)0x7fff001fec69 = t1071;
    *(uint64_t*)0x7fff001fec68 = v18208;

    // 0x141a20e62: mov r12d, r15d
    *(bytes<0>*)<sym> = t1072;

    // 0x141a20e65: and r12d, r11d
    *(bytes<0>*)<sym> = t1073;

    // 0x141a20e68: mov esi, r15d
    *(bytes<0>*)<sym> = t1072;

    // 0x141a20e6b: and esi, ecx
    *(bytes<0>*)<sym> = t1074;

    // 0x141a20e6d: mov dword ptr [rbp - 0x58], esi
    *(uint8_t*)0x7fff001feddb = t1075;
    *(uint8_t*)0x7fff001fedda = t1076;
    *(uint8_t*)0x7fff001fedd9 = t1077;
    *(uint32_t*)0x7fff001fedd8 = v18485;

    // 0x141a20e7a: cmp bl, r9b
    *(bytes<0>*)<sym> = t1078;

    // 0x141a20e80: mov ecx, edx
    *(bytes<0>*)<sym> = t1079;

    // 0x141a20e84: cmp r8b, bl
    *(bytes<0>*)<sym> = t1080;

    // 0x141a20e8d: cmp r8b, dil
    *(bytes<0>*)<sym> = t1081;

    // 0x141a20ea2: mov ecx, edx
    *(bytes<0>*)<sym> = t1082;

    // 0x141a20eba: mov dword ptr [rbp - 0x30c], edx
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint32_t*)0x7fff001feb24 = 0x0;

    // 0x141a20ec2: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v18646;

    // 0x141a20efc: cmp dx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a20f0c: cmp cx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a20f25: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v18607;

    // 0x141a20f37: mov dword ptr [rbp - 0x22c], r9d
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint32_t*)0x7fff001fec04 = 0x0;

    // 0x141a20f6a: cmp di, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a20f71: mov dword ptr [rbp - 0x258], r10d
    *(uint32_t*)0x7fff001febd8 = 0x0;

    // 0x141a20f88: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a20fa6: mov dword ptr [rbp - 0x21c], r14d
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint32_t*)0x7fff001fec14 = 0x0;

    // 0x141a20faf: cmp r8w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a20fbd: mov dword ptr [rbp - 0x230], esi
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint8_t*)0x7fff001fec00 = 0x0;
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x141a20fc9: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a20fd1: mov dword ptr [rbp - 0x248], edx
    *(uint32_t*)0x7fff001febe8 = 0x1;

    // 0x141a20fdd: mov dword ptr [rbp - 0x228], eax
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x0;
    *(uint32_t*)0x7fff001fec08 = 0x0;

    // 0x141a21013: mov dword ptr [rbp - 0x1f0], ebx
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = 0x0;
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x141a21023: mov dword ptr [rbp - 0x298], ecx
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint8_t*)0x7fff001feb98 = 0x0;
    *(uint32_t*)0x7fff001feb98 = 0x0;

    // 0x141a21029: shr r12d, 0xc
    *(bytes<0>*)<sym> = t1083;

    // 0x141a2102d: mov dword ptr [rbp - 0x210], r12d
    *(uint8_t*)0x7fff001fec23 = t1084;
    *(uint8_t*)0x7fff001fec22 = t1085;
    *(uint8_t*)0x7fff001fec21 = t1086;
    *(uint8_t*)0x7fff001fec20 = t1087;
    *(uint32_t*)0x7fff001fec20 = v19172;

    // 0x141a2103a: mov dword ptr [rbp - 0x290], ecx
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint8_t*)0x7fff001feba0 = 0x0;
    *(uint32_t*)0x7fff001feba0 = 0x0;

    // 0x141a21046: mov dword ptr [rbp - 0x288], esi
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint8_t*)0x7fff001feba8 = 0x0;
    *(uint32_t*)0x7fff001feba8 = 0x0;

    // 0x141a2104f: mov dword ptr [rbp - 0x214], esi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint32_t*)0x7fff001fec1c = 0x0;

    // 0x141a21071: shl r12d, cl
    *(bytes<0>*)<sym> = t1088;

    // 0x141a21074: mov dword ptr [rbp - 0x50], r12d
    *(uint8_t*)0x7fff001fede3 = t1089;
    *(uint8_t*)0x7fff001fede2 = t1090;
    *(uint8_t*)0x7fff001fede1 = t1091;
    *(uint32_t*)0x7fff001fede0 = v19278;

    // 0x141a21080: add r11d, 0x6e5efdaf
    *(bytes<0>*)<sym> = t1092;

    // 0x141a2108a: and r14d, r15d
    *(bytes<0>*)<sym> = t1093;

    // 0x141a21090: and esi, 0x1f
    *(bytes<0>*)<sym> = t1094;

    // 0x141a21096: and edi, 0x1f
    *(bytes<0>*)<sym> = t1095;

    // 0x141a21099: mov dword ptr [rbp - 0xf8], edi
    *(uint8_t*)0x7fff001fed3b = t1096;
    *(uint8_t*)0x7fff001fed3a = t1097;
    *(uint8_t*)0x7fff001fed39 = t1098;
    *(uint32_t*)0x7fff001fed38 = v19328;

    // 0x141a210a1: imul ebx, esi
    *(bytes<0>*)<sym> = t1099;

    // 0x141a210a4: mov dword ptr [rbp - 0x78], ebx
    *(uint8_t*)0x7fff001fedbb = t1100;
    *(uint8_t*)0x7fff001fedba = t1101;
    *(uint8_t*)0x7fff001fedb9 = t1102;
    *(uint32_t*)0x7fff001fedb8 = v19345;

    // 0x141a210a7: mov dword ptr [rbp - 0xa0], esi
    *(uint8_t*)0x7fff001fed93 = t1103;
    *(uint8_t*)0x7fff001fed92 = t1104;
    *(uint8_t*)0x7fff001fed91 = t1105;
    *(uint32_t*)0x7fff001fed90 = v19318;

    // 0x141a210ad: shr r12d, 5
    *(bytes<0>*)<sym> = t1106;

    // 0x141a210b1: and r12d, 0x1f
    *(bytes<0>*)<sym> = t1107;

    // 0x141a210b8: imul r13d, r12d
    *(bytes<0>*)<sym> = t1108;

    // 0x141a210bf: shl edi, 5
    *(bytes<0>*)<sym> = t1109;

    // 0x141a210c5: shr r15d, 5
    *(bytes<0>*)<sym> = t1110;

    // 0x141a210cc: imul ecx, esi
    *(bytes<0>*)<sym> = t1111;

    // 0x141a210cf: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t1112;
    *(uint8_t*)0x7fff001fee06 = t1113;
    *(uint8_t*)0x7fff001fee05 = t1114;
    *(uint8_t*)0x7fff001fee04 = t1115;
    *(uint8_t*)0x7fff001fee03 = t1116;
    *(uint8_t*)0x7fff001fee02 = t1117;
    *(uint8_t*)0x7fff001fee01 = t1118;
    *(uint64_t*)0x7fff001fee00 = v19410;

    // 0x141a210d6: shl r9d, 5
    *(bytes<0>*)<sym> = t1119;

    // 0x141a210da: add r9d, ebx
    *(bytes<0>*)<sym> = t1120;

    // 0x141a210e0: add r9d, edi
    *(bytes<0>*)<sym> = t1121;

    // 0x141a210e3: lea edi, [r9 + r11]
    *(bytes<0>*)<sym> = t1122;

    // 0x141a210ea: and r9d, r11d
    *(bytes<0>*)<sym> = t1123;

    // 0x141a210ed: add r9d, r9d
    *(bytes<0>*)<sym> = t1124;

    // 0x141a210f2: sub edi, r9d
    *(bytes<0>*)<sym> = t1125;

    // 0x141a210f8: mov qword ptr [rbp - 0x270], rdi
    *(uint8_t*)0x7fff001febc7 = t1126;
    *(uint8_t*)0x7fff001febc6 = t1127;
    *(uint8_t*)0x7fff001febc5 = t1128;
    *(uint8_t*)0x7fff001febc4 = t1129;
    *(uint8_t*)0x7fff001febc3 = t1130;
    *(uint8_t*)0x7fff001febc2 = t1131;
    *(uint8_t*)0x7fff001febc1 = t1132;
    *(uint64_t*)0x7fff001febc0 = v19480;

    // 0x141a210ff: lea r11d, [r8 + 0x6e5efdaf]
    *(bytes<0>*)<sym> = t1133;

    // 0x141a21106: mov dword ptr [rbp - 0x60], r11d
    *(uint8_t*)0x7fff001fedd3 = t1134;
    *(uint8_t*)0x7fff001fedd2 = t1135;
    *(uint8_t*)0x7fff001fedd1 = t1136;
    *(uint32_t*)0x7fff001fedd0 = v19501;

    // 0x141a21115: and dword ptr [rbp - 0xc8], esi
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x141a21123: mov dword ptr [rbp - 0x208], r10d
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = 0x0;
    *(uint32_t*)0x7fff001fec28 = 0x0;

    // 0x141a21131: mov dword ptr [rbp - 0x200], eax
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint8_t*)0x7fff001fec30 = 0x0;
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x141a2113a: and edx, esi
    *(bytes<0>*)<sym> = t1137;

    // 0x141a2113c: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = t1138;
    *(uint8_t*)0x7fff001fedaa = t1139;
    *(uint8_t*)0x7fff001feda9 = t1140;
    *(uint32_t*)0x7fff001feda8 = v19578;

    // 0x141a21142: and ebx, esi
    *(bytes<0>*)<sym> = t1141;

    // 0x141a21144: and ecx, esi
    *(bytes<0>*)<sym> = t1142;

    // 0x141a21146: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t1143;
    *(uint8_t*)0x7fff001fedb6 = t1144;
    *(uint8_t*)0x7fff001fedb5 = t1145;
    *(uint8_t*)0x7fff001fedb4 = t1146;
    *(uint8_t*)0x7fff001fedb3 = t1147;
    *(uint8_t*)0x7fff001fedb2 = t1148;
    *(uint8_t*)0x7fff001fedb1 = t1149;
    *(uint64_t*)0x7fff001fedb0 = v19602;

    // 0x141a2114d: and eax, esi
    *(bytes<0>*)<sym> = t1150;

    // 0x141a2114f: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed7b = t1151;
    *(uint8_t*)0x7fff001fed7a = t1152;
    *(uint8_t*)0x7fff001fed79 = t1153;
    *(uint32_t*)0x7fff001fed78 = v19622;

    // 0x141a21165: mov byte ptr [rbp - 0x268], al
    *(uint8_t*)0x7fff001febc8 = t1154;
    *(uint8_t*)0x7fff001febc8 = t1154;

    // 0x141a2116b: shr r11d, 0xa
    *(bytes<0>*)<sym> = t1155;

    // 0x141a2116f: mov dword ptr [rbp - 0x13c], r11d
    *(uint8_t*)0x7fff001fecf7 = t1156;
    *(uint8_t*)0x7fff001fecf6 = t1157;
    *(uint8_t*)0x7fff001fecf5 = t1158;
    *(uint8_t*)0x7fff001fecf4 = t1159;
    *(uint32_t*)0x7fff001fecf4 = v19660;

    // 0x141a2118e: mov dword ptr [rbp - 0xc], r15d
    *(uint8_t*)0x7fff001fee27 = t1160;
    *(uint8_t*)0x7fff001fee26 = t1161;
    *(uint8_t*)0x7fff001fee25 = t1162;
    *(uint8_t*)0x7fff001fee24 = t1163;
    *(uint32_t*)0x7fff001fee24 = v19399;

    // 0x141a21192: imul ecx, r12d
    *(bytes<0>*)<sym> = t1164;

    // 0x141a21199: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t1165;
    *(uint8_t*)0x7fff001fedce = t1166;
    *(uint8_t*)0x7fff001fedcd = t1167;
    *(uint8_t*)0x7fff001fedcc = t1168;
    *(uint8_t*)0x7fff001fedcb = t1169;
    *(uint8_t*)0x7fff001fedca = t1170;
    *(uint8_t*)0x7fff001fedc9 = t1171;
    *(uint64_t*)0x7fff001fedc8 = v19720;

    // 0x141a211a0: mov dword ptr [rbp - 0xd8], r12d
    *(uint8_t*)0x7fff001fed5b = t1172;
    *(uint8_t*)0x7fff001fed5a = t1173;
    *(uint8_t*)0x7fff001fed59 = t1174;
    *(uint32_t*)0x7fff001fed58 = v19372;

    // 0x141a211a9: cmp r8w, r14w
    *(bytes<0>*)<sym> = t1175;

    // 0x141a211bb: shr ecx, 0xa
    *(bytes<0>*)<sym> = t1176;

    // 0x141a211be: and ecx, 0x1f
    *(bytes<0>*)<sym> = t1177;

    // 0x141a211cb: imul edi, ecx
    *(bytes<0>*)<sym> = t1178;

    // 0x141a211ce: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t1179;
    *(uint8_t*)0x7fff001fedee = t1180;
    *(uint8_t*)0x7fff001feded = t1181;
    *(uint8_t*)0x7fff001fedec = t1182;
    *(uint8_t*)0x7fff001fedeb = t1183;
    *(uint8_t*)0x7fff001fedea = t1184;
    *(uint8_t*)0x7fff001fede9 = t1185;
    *(uint64_t*)0x7fff001fede8 = v19790;

    // 0x141a211d5: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = t1186;
    *(uint8_t*)0x7fff001fedf2 = t1187;
    *(uint8_t*)0x7fff001fedf1 = t1188;
    *(uint32_t*)0x7fff001fedf0 = v19777;

    // 0x141a211d8: lea edi, [rsi + rdi]
    *(bytes<0>*)<sym> = t1189;

    // 0x141a211db: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v19763;

    // 0x141a211e2: add edi, r9d
    *(bytes<0>*)<sym> = t1190;

    // 0x141a211e5: add edi, eax
    *(bytes<0>*)<sym> = t1191;

    // 0x141a211e7: shr r13d, 5
    *(bytes<0>*)<sym> = t1192;

    // 0x141a211ef: shr ecx, 5
    *(bytes<0>*)<sym> = t1193;

    // 0x141a211f2: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t1194;
    *(uint8_t*)0x7fff001fee06 = t1195;
    *(uint8_t*)0x7fff001fee05 = t1196;
    *(uint8_t*)0x7fff001fee04 = t1197;
    *(uint8_t*)0x7fff001fee03 = t1198;
    *(uint8_t*)0x7fff001fee02 = t1199;
    *(uint8_t*)0x7fff001fee01 = t1200;
    *(uint64_t*)0x7fff001fee00 = v19857;

    // 0x141a211f6: add ecx, r13d
    *(bytes<0>*)<sym> = t1201;

    // 0x141a211f9: add edi, ecx
    *(bytes<0>*)<sym> = t1202;

    // 0x141a211fe: shr ecx, 0xf
    *(bytes<0>*)<sym> = t1203;

    // 0x141a21201: and ecx, 0x1f
    *(bytes<0>*)<sym> = t1204;

    // 0x141a21204: mov dword ptr [rbp - 0xbc], ecx
    *(uint8_t*)0x7fff001fed77 = t1205;
    *(uint8_t*)0x7fff001fed76 = t1206;
    *(uint8_t*)0x7fff001fed75 = t1207;
    *(uint8_t*)0x7fff001fed74 = t1208;
    *(uint32_t*)0x7fff001fed74 = v19903;

    // 0x141a2120d: imul r9d, ecx
    *(bytes<0>*)<sym> = t1209;

    // 0x141a21211: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t1210;
    *(uint8_t*)0x7fff001fee1e = t1211;
    *(uint8_t*)0x7fff001fee1d = t1212;
    *(uint8_t*)0x7fff001fee1c = t1213;
    *(uint8_t*)0x7fff001fee1b = t1214;
    *(uint8_t*)0x7fff001fee1a = t1215;
    *(uint8_t*)0x7fff001fee19 = t1216;
    *(uint64_t*)0x7fff001fee18 = v19921;

    // 0x141a21218: shl r10d, 5
    *(bytes<0>*)<sym> = t1217;

    // 0x141a2121c: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t1218;
    *(uint8_t*)0x7fff001fee2e = t1219;
    *(uint8_t*)0x7fff001fee2d = t1220;
    *(uint8_t*)0x7fff001fee2c = t1221;
    *(uint8_t*)0x7fff001fee2b = t1222;
    *(uint8_t*)0x7fff001fee2a = t1223;
    *(uint8_t*)0x7fff001fee29 = t1224;
    *(uint64_t*)0x7fff001fee28 = v19939;

    // 0x141a21222: imul ecx, r8d
    *(bytes<0>*)<sym> = t1225;

    // 0x141a21226: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t1226;
    *(uint8_t*)0x7fff001fedc6 = t1227;
    *(uint8_t*)0x7fff001fedc5 = t1228;
    *(uint8_t*)0x7fff001fedc4 = t1229;
    *(uint8_t*)0x7fff001fedc3 = t1230;
    *(uint8_t*)0x7fff001fedc2 = t1231;
    *(uint8_t*)0x7fff001fedc1 = t1232;
    *(uint64_t*)0x7fff001fedc0 = v19960;

    // 0x141a2122d: shl r8d, 5
    *(bytes<0>*)<sym> = t1233;

    // 0x141a21231: add edi, r10d
    *(bytes<0>*)<sym> = t1234;

    // 0x141a21234: add edi, r8d
    *(bytes<0>*)<sym> = t1235;

    // 0x141a21237: add eax, esi
    *(bytes<0>*)<sym> = t1236;

    // 0x141a21240: and esi, edx
    *(bytes<0>*)<sym> = t1237;

    // 0x141a21242: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t1238;
    *(uint8_t*)0x7fff001fecbe = t1239;
    *(uint8_t*)0x7fff001fecbd = t1240;
    *(uint8_t*)0x7fff001fecbc = t1241;
    *(uint8_t*)0x7fff001fecbb = t1242;
    *(uint8_t*)0x7fff001fecba = t1243;
    *(uint8_t*)0x7fff001fecb9 = t1244;
    *(uint64_t*)0x7fff001fecb8 = v20017;

    // 0x141a2124b: and edx, 0x1f
    *(bytes<0>*)<sym> = t1245;

    // 0x141a2124e: mov dword ptr [rbp - 0x120], edx
    *(uint8_t*)0x7fff001fed13 = t1246;
    *(uint8_t*)0x7fff001fed12 = t1247;
    *(uint8_t*)0x7fff001fed11 = t1248;
    *(uint32_t*)0x7fff001fed10 = v20037;

    // 0x141a2125e: imul r12d, r10d
    *(bytes<0>*)<sym> = t1249;

    // 0x141a21262: mov dword ptr [rbp - 0x3c], r12d
    *(uint8_t*)0x7fff001fedf7 = t1250;
    *(uint8_t*)0x7fff001fedf6 = t1251;
    *(uint8_t*)0x7fff001fedf5 = t1252;
    *(uint8_t*)0x7fff001fedf4 = t1253;
    *(uint32_t*)0x7fff001fedf4 = v20056;

    // 0x141a21269: add r9d, r12d
    *(bytes<0>*)<sym> = t1254;

    // 0x141a2126f: imul r12d, r11d
    *(bytes<0>*)<sym> = t1255;

    // 0x141a21273: mov dword ptr [rbp - 0x20], r12d
    *(uint8_t*)0x7fff001fee13 = t1256;
    *(uint8_t*)0x7fff001fee12 = t1257;
    *(uint8_t*)0x7fff001fee11 = t1258;
    *(uint32_t*)0x7fff001fee10 = v20081;

    // 0x141a21277: shl r12d, 5
    *(bytes<0>*)<sym> = t1259;

    // 0x141a2127b: add r9d, r12d
    *(bytes<0>*)<sym> = t1260;

    // 0x141a21280: shr edx, 5
    *(bytes<0>*)<sym> = t1261;

    // 0x141a21283: mov dword ptr [rbp - 0x180], edx
    *(uint8_t*)0x7fff001fecb3 = t1262;
    *(uint8_t*)0x7fff001fecb2 = t1263;
    *(uint8_t*)0x7fff001fecb1 = t1264;
    *(uint8_t*)0x7fff001fecb0 = t1265;
    *(uint32_t*)0x7fff001fecb0 = v20112;

    // 0x141a2128b: imul edi, r10d
    *(bytes<0>*)<sym> = t1266;

    // 0x141a2128f: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t1267;
    *(uint8_t*)0x7fff001fedfe = t1268;
    *(uint8_t*)0x7fff001fedfd = t1269;
    *(uint8_t*)0x7fff001fedfc = t1270;
    *(uint8_t*)0x7fff001fedfb = t1271;
    *(uint8_t*)0x7fff001fedfa = t1272;
    *(uint8_t*)0x7fff001fedf9 = t1273;
    *(uint64_t*)0x7fff001fedf8 = v20130;

    // 0x141a21293: shl edi, 5
    *(bytes<0>*)<sym> = t1274;

    // 0x141a21296: add r9d, edi
    *(bytes<0>*)<sym> = t1275;

    // 0x141a212a2: cmp word ptr [rbp - 0x78], dx
    *(bytes<0>*)<sym> = t1276;

    // 0x141a212aa: add r9d, r15d
    *(bytes<0>*)<sym> = t1277;

    // 0x141a212b3: cmp dx, r11w
    *(bytes<0>*)<sym> = t1278;

    // 0x141a212ba: add r9d, ecx
    *(bytes<0>*)<sym> = t1279;

    // 0x141a212c1: cmp r14w, dx
    *(bytes<0>*)<sym> = t1280;

    // 0x141a212c9: mov dword ptr [rbp - 0x168], esi
    *(uint8_t*)0x7fff001fecc8 = t1281;
    *(uint32_t*)0x7fff001fecc8 = t1282;

    // 0x141a212cf: add r9d, esi
    *(bytes<0>*)<sym> = t1283;

    // 0x141a212da: and esi, ebx
    *(bytes<0>*)<sym> = t1284;

    // 0x141a212dc: mov dword ptr [rbp - 0x20c], esi
    *(uint8_t*)0x7fff001fec27 = t1285;
    *(uint8_t*)0x7fff001fec26 = t1286;
    *(uint8_t*)0x7fff001fec25 = t1287;
    *(uint8_t*)0x7fff001fec24 = t1288;
    *(uint32_t*)0x7fff001fec24 = v20257;

    // 0x141a212e5: cmp word ptr [rbp - 0xb8], dx
    *(bytes<0>*)<sym> = t1289;

    // 0x141a212f0: mov dword ptr [rbp - 0x88], r10d
    *(uint32_t*)0x7fff001feda8 = t1290;

    // 0x141a212f7: shr r14d, 9
    *(bytes<0>*)<sym> = t1291;

    // 0x141a212fb: lea eax, [r14 + rax*2]
    *(bytes<0>*)<sym> = t1292;

    // 0x141a212ff: add r13d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t1293;

    // 0x141a21303: add r13d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t1294;

    // 0x141a2130a: add edx, dword ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = t1295;

    // 0x141a2130d: mov dword ptr [rbp - 0x110], edx
    *(uint8_t*)0x7fff001fed23 = t1296;
    *(uint8_t*)0x7fff001fed22 = t1297;
    *(uint8_t*)0x7fff001fed21 = t1298;
    *(uint32_t*)0x7fff001fed20 = v20327;

    // 0x141a21313: add edx, r12d
    *(bytes<0>*)<sym> = t1299;

    // 0x141a21316: add r8d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t1300;

    // 0x141a2131a: add r13d, r8d
    *(bytes<0>*)<sym> = t1301;

    // 0x141a21320: add r13d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t1302;

    // 0x141a21324: add r13d, r15d
    *(bytes<0>*)<sym> = t1303;

    // 0x141a21327: add r13d, ecx
    *(bytes<0>*)<sym> = t1304;

    // 0x141a2132d: shr ecx, 9
    *(bytes<0>*)<sym> = t1305;

    // 0x141a21332: add edx, r13d
    *(bytes<0>*)<sym> = t1306;

    // 0x141a21335: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t1307;
    *(uint8_t*)0x7fff001fed56 = t1308;
    *(uint8_t*)0x7fff001fed55 = t1309;
    *(uint8_t*)0x7fff001fed54 = t1310;
    *(uint8_t*)0x7fff001fed53 = t1311;
    *(uint8_t*)0x7fff001fed52 = t1312;
    *(uint8_t*)0x7fff001fed51 = t1313;
    *(uint64_t*)0x7fff001fed50 = v20412;

    // 0x141a2133c: lea r15d, [rcx + rdx*2]
    *(bytes<0>*)<sym> = t1314;

    // 0x141a21340: and r15d, eax
    *(bytes<0>*)<sym> = t1315;

    // 0x141a21348: shr edx, 0x14
    *(bytes<0>*)<sym> = t1316;

    // 0x141a2134b: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t1317;
    *(uint8_t*)0x7fff001fedce = t1318;
    *(uint8_t*)0x7fff001fedcd = t1319;
    *(uint8_t*)0x7fff001fedcc = t1320;
    *(uint8_t*)0x7fff001fedcb = t1321;
    *(uint8_t*)0x7fff001fedca = t1322;
    *(uint8_t*)0x7fff001fedc9 = t1323;
    *(uint64_t*)0x7fff001fedc8 = v20447;

    // 0x141a21356: shr eax, 0x14
    *(bytes<0>*)<sym> = t1324;

    // 0x141a21359: and eax, 0x1f
    *(bytes<0>*)<sym> = t1325;

    // 0x141a21366: imul esi, eax
    *(bytes<0>*)<sym> = t1326;

    // 0x141a21369: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t1327;
    *(uint8_t*)0x7fff001fed66 = t1328;
    *(uint8_t*)0x7fff001fed65 = t1329;
    *(uint8_t*)0x7fff001fed64 = t1330;
    *(uint8_t*)0x7fff001fed63 = t1331;
    *(uint8_t*)0x7fff001fed62 = t1332;
    *(uint8_t*)0x7fff001fed61 = t1333;
    *(uint64_t*)0x7fff001fed60 = v20490;

    // 0x141a21373: mov dword ptr [rbp - 0x224], eax
    *(uint8_t*)0x7fff001fec0f = t1334;
    *(uint8_t*)0x7fff001fec0e = t1335;
    *(uint8_t*)0x7fff001fec0d = t1336;
    *(uint8_t*)0x7fff001fec0c = t1337;
    *(uint32_t*)0x7fff001fec0c = v20477;

    // 0x141a21386: imul r12d, r10d
    *(bytes<0>*)<sym> = t1338;

    // 0x141a2138a: mov dword ptr [rbp - 0x204], r12d
    *(uint8_t*)0x7fff001fec2f = t1339;
    *(uint8_t*)0x7fff001fec2e = t1340;
    *(uint8_t*)0x7fff001fec2d = t1341;
    *(uint8_t*)0x7fff001fec2c = t1342;
    *(uint32_t*)0x7fff001fec2c = v20520;

    // 0x141a21391: lea eax, [rsi + rdx]
    *(bytes<0>*)<sym> = t1343;

    // 0x141a21394: add eax, r12d
    *(bytes<0>*)<sym> = t1344;

    // 0x141a21399: imul esi, r8d
    *(bytes<0>*)<sym> = t1345;

    // 0x141a2139d: mov dword ptr [rbp - 0x220], esi
    *(uint8_t*)0x7fff001fec13 = t1346;
    *(uint8_t*)0x7fff001fec12 = t1347;
    *(uint8_t*)0x7fff001fec11 = t1348;
    *(uint8_t*)0x7fff001fec10 = t1349;
    *(uint32_t*)0x7fff001fec10 = v20546;

    // 0x141a213a3: shl esi, 5
    *(bytes<0>*)<sym> = t1350;

    // 0x141a213a6: mov dword ptr [rbp - 0x78], esi
    *(uint8_t*)0x7fff001fedbb = t1351;
    *(uint8_t*)0x7fff001fedba = t1352;
    *(uint8_t*)0x7fff001fedb9 = t1353;
    *(uint32_t*)0x7fff001fedb8 = v20558;

    // 0x141a213a9: add eax, esi
    *(bytes<0>*)<sym> = t1354;

    // 0x141a213af: shr esi, 5
    *(bytes<0>*)<sym> = t1355;

    // 0x141a213b2: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t1356;
    *(uint8_t*)0x7fff001fee1e = t1357;
    *(uint8_t*)0x7fff001fee1d = t1358;
    *(uint8_t*)0x7fff001fee1c = t1359;
    *(uint8_t*)0x7fff001fee1b = t1360;
    *(uint8_t*)0x7fff001fee1a = t1361;
    *(uint8_t*)0x7fff001fee19 = t1362;
    *(uint64_t*)0x7fff001fee18 = v20585;

    // 0x141a213ba: shr ecx, 5
    *(bytes<0>*)<sym> = t1363;

    // 0x141a213bd: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t1364;
    *(uint8_t*)0x7fff001fedc6 = t1365;
    *(uint8_t*)0x7fff001fedc5 = t1366;
    *(uint8_t*)0x7fff001fedc4 = t1367;
    *(uint8_t*)0x7fff001fedc3 = t1368;
    *(uint8_t*)0x7fff001fedc2 = t1369;
    *(uint8_t*)0x7fff001fedc1 = t1370;
    *(uint64_t*)0x7fff001fedc0 = v20606;

    // 0x141a213c1: add ecx, esi
    *(bytes<0>*)<sym> = t1371;

    // 0x141a213c3: add eax, ecx
    *(bytes<0>*)<sym> = t1372;

    // 0x141a213d1: and esi, r8d
    *(bytes<0>*)<sym> = t1373;

    // 0x141a213d4: and dword ptr [rbp - 0x110], r8d
    *(uint8_t*)0x7fff001fed23 = t1374;
    *(uint8_t*)0x7fff001fed22 = t1375;
    *(uint8_t*)0x7fff001fed21 = t1376;
    *(uint32_t*)0x7fff001fed20 = t1377;

    // 0x141a213db: and edi, r8d
    *(bytes<0>*)<sym> = t1378;

    // 0x141a213de: mov dword ptr [rbp - 0x1f4], edi
    *(uint8_t*)0x7fff001fec3f = t1379;
    *(uint8_t*)0x7fff001fec3e = t1380;
    *(uint8_t*)0x7fff001fec3d = t1381;
    *(uint8_t*)0x7fff001fec3c = t1382;
    *(uint32_t*)0x7fff001fec3c = v20668;

    // 0x141a213eb: and ecx, r8d
    *(bytes<0>*)<sym> = t1383;

    // 0x141a213ee: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t1384;
    *(uint8_t*)0x7fff001fecc6 = t1385;
    *(uint8_t*)0x7fff001fecc5 = t1386;
    *(uint8_t*)0x7fff001fecc4 = t1387;
    *(uint8_t*)0x7fff001fecc3 = t1388;
    *(uint8_t*)0x7fff001fecc2 = t1389;
    *(uint8_t*)0x7fff001fecc1 = t1390;
    *(uint64_t*)0x7fff001fecc0 = v20686;

    // 0x141a213f5: add r15d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t1391;

    // 0x141a213fc: mov dword ptr [rbp - 0x1fc], r15d
    *(uint8_t*)0x7fff001fec37 = t1392;
    *(uint8_t*)0x7fff001fec36 = t1393;
    *(uint8_t*)0x7fff001fec35 = t1394;
    *(uint8_t*)0x7fff001fec34 = t1395;
    *(uint32_t*)0x7fff001fec34 = v20704;

    // 0x141a21403: sub r9d, r15d
    *(bytes<0>*)<sym> = t1396;

    // 0x141a21406: mov qword ptr [rbp - 0x260], r9
    *(uint8_t*)0x7fff001febd7 = t1397;
    *(uint8_t*)0x7fff001febd6 = t1398;
    *(uint8_t*)0x7fff001febd5 = t1399;
    *(uint8_t*)0x7fff001febd4 = t1400;
    *(uint8_t*)0x7fff001febd3 = t1401;
    *(uint8_t*)0x7fff001febd2 = t1402;
    *(uint8_t*)0x7fff001febd1 = t1403;
    *(uint64_t*)0x7fff001febd0 = v20721;

    // 0x141a21410: and ecx, r8d
    *(bytes<0>*)<sym> = t1404;

    // 0x141a21419: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001fedb3 = t1405;
    *(uint8_t*)0x7fff001fedb2 = t1406;
    *(uint8_t*)0x7fff001fedb1 = t1407;
    *(uint32_t*)0x7fff001fedb0 = v20742;

    // 0x141a2141f: shl edx, 0xa
    *(bytes<0>*)<sym> = t1408;

    // 0x141a21422: add edx, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t1409;

    // 0x141a21428: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t1410;
    *(uint8_t*)0x7fff001fee06 = t1411;
    *(uint8_t*)0x7fff001fee05 = t1412;
    *(uint8_t*)0x7fff001fee04 = t1413;
    *(uint8_t*)0x7fff001fee03 = t1414;
    *(uint8_t*)0x7fff001fee02 = t1415;
    *(uint8_t*)0x7fff001fee01 = t1416;
    *(uint64_t*)0x7fff001fee00 = v20770;

    // 0x141a2142c: shr r11d, 0x19
    *(bytes<0>*)<sym> = t1417;

    // 0x141a21430: and r11d, 0x1f
    *(bytes<0>*)<sym> = t1418;

    // 0x141a21434: mov dword ptr [rbp - 0x2a8], r11d
    *(uint8_t*)0x7fff001feb8b = t1419;
    *(uint8_t*)0x7fff001feb8a = t1420;
    *(uint8_t*)0x7fff001feb89 = t1421;
    *(uint8_t*)0x7fff001feb88 = t1422;
    *(uint32_t*)0x7fff001feb88 = v20797;

    // 0x141a2143e: imul edx, r11d
    *(bytes<0>*)<sym> = t1423;

    // 0x141a21442: mov dword ptr [rbp - 0x2b0], edx
    *(uint8_t*)0x7fff001feb83 = t1424;
    *(uint8_t*)0x7fff001feb82 = t1425;
    *(uint8_t*)0x7fff001feb81 = t1426;
    *(uint8_t*)0x7fff001feb80 = t1427;
    *(uint32_t*)0x7fff001feb80 = v20814;

    // 0x141a2144a: shl ecx, 5
    *(bytes<0>*)<sym> = t1428;

    // 0x141a2144d: mov dword ptr [rbp - 0x130], ecx
    *(uint8_t*)0x7fff001fed03 = t1429;
    *(uint8_t*)0x7fff001fed02 = t1430;
    *(uint8_t*)0x7fff001fed01 = t1431;
    *(uint8_t*)0x7fff001fed00 = t1432;
    *(uint32_t*)0x7fff001fed00 = v20828;

    // 0x141a21453: add eax, ecx
    *(bytes<0>*)<sym> = t1433;

    // 0x141a21462: imul edx, ecx
    *(bytes<0>*)<sym> = t1434;

    // 0x141a21465: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t1435;
    *(uint8_t*)0x7fff001fed46 = t1436;
    *(uint8_t*)0x7fff001fed45 = t1437;
    *(uint8_t*)0x7fff001fed44 = t1438;
    *(uint8_t*)0x7fff001fed43 = t1439;
    *(uint8_t*)0x7fff001fed42 = t1440;
    *(uint8_t*)0x7fff001fed41 = t1441;
    *(uint64_t*)0x7fff001fed40 = v20859;

    // 0x141a2146c: add eax, edx
    *(bytes<0>*)<sym> = t1442;

    // 0x141a21478: imul edx, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t1443;

    // 0x141a2147f: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t1444;
    *(uint8_t*)0x7fff001feda6 = t1445;
    *(uint8_t*)0x7fff001feda5 = t1446;
    *(uint8_t*)0x7fff001feda4 = t1447;
    *(uint8_t*)0x7fff001feda3 = t1448;
    *(uint8_t*)0x7fff001feda2 = t1449;
    *(uint8_t*)0x7fff001feda1 = t1450;
    *(uint64_t*)0x7fff001feda0 = v20888;

    // 0x141a21486: add eax, edx
    *(bytes<0>*)<sym> = t1451;

    // 0x141a2148b: shr edx, 5
    *(bytes<0>*)<sym> = t1452;

    // 0x141a2148e: mov dword ptr [rbp - 0x20], edx
    *(uint8_t*)0x7fff001fee13 = t1453;
    *(uint8_t*)0x7fff001fee12 = t1454;
    *(uint8_t*)0x7fff001fee11 = t1455;
    *(uint32_t*)0x7fff001fee10 = v20914;

    // 0x141a21491: add eax, edx
    *(bytes<0>*)<sym> = t1456;

    // 0x141a21495: cmp word ptr [rbp - 0x48], si
    *(bytes<0>*)<sym> = t1457;

    // 0x141a2149c: mov qword ptr [rbp - 0x2b8], rdx
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v20953;

    // 0x141a214a6: imul r14d, ecx
    *(bytes<0>*)<sym> = t1458;

    // 0x141a214aa: mov dword ptr [rbp - 0x218], r14d
    *(uint8_t*)0x7fff001fec1b = t1459;
    *(uint8_t*)0x7fff001fec1a = t1460;
    *(uint8_t*)0x7fff001fec19 = t1461;
    *(uint8_t*)0x7fff001fec18 = t1462;
    *(uint32_t*)0x7fff001fec18 = v20968;

    // 0x141a214b4: shl ecx, 5
    *(bytes<0>*)<sym> = t1463;

    // 0x141a214b7: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = t1464;
    *(uint8_t*)0x7fff001febf6 = t1465;
    *(uint8_t*)0x7fff001febf5 = t1466;
    *(uint8_t*)0x7fff001febf4 = t1467;
    *(uint8_t*)0x7fff001febf3 = t1468;
    *(uint8_t*)0x7fff001febf2 = t1469;
    *(uint8_t*)0x7fff001febf1 = t1470;
    *(uint64_t*)0x7fff001febf0 = v20983;

    // 0x141a214be: add ecx, edx
    *(bytes<0>*)<sym> = t1471;

    // 0x141a214c0: mov dword ptr [rbp - 0x1f8], ecx
    *(uint8_t*)0x7fff001fec3b = t1472;
    *(uint8_t*)0x7fff001fec3a = t1473;
    *(uint8_t*)0x7fff001fec39 = t1474;
    *(uint8_t*)0x7fff001fec38 = t1475;
    *(uint32_t*)0x7fff001fec38 = v21001;

    // 0x141a214c6: add eax, ecx
    *(bytes<0>*)<sym> = t1476;

    // 0x141a214cc: shr ecx, 5
    *(bytes<0>*)<sym> = t1477;

    // 0x141a214cf: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t1478;
    *(uint8_t*)0x7fff001fedfe = t1479;
    *(uint8_t*)0x7fff001fedfd = t1480;
    *(uint8_t*)0x7fff001fedfc = t1481;
    *(uint8_t*)0x7fff001fedfb = t1482;
    *(uint8_t*)0x7fff001fedfa = t1483;
    *(uint8_t*)0x7fff001fedf9 = t1484;
    *(uint64_t*)0x7fff001fedf8 = v21029;

    // 0x141a214d6: imul ecx, r10d
    *(bytes<0>*)<sym> = t1485;

    // 0x141a214da: mov dword ptr [rbp - 0x2a0], ecx
    *(uint8_t*)0x7fff001feb93 = t1486;
    *(uint8_t*)0x7fff001feb92 = t1487;
    *(uint8_t*)0x7fff001feb91 = t1488;
    *(uint8_t*)0x7fff001feb90 = t1489;
    *(uint32_t*)0x7fff001feb90 = v21049;

    // 0x141a214e0: shl ecx, 5
    *(bytes<0>*)<sym> = t1490;

    // 0x141a214e3: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t1491;
    *(uint8_t*)0x7fff001fed0e = t1492;
    *(uint8_t*)0x7fff001fed0d = t1493;
    *(uint8_t*)0x7fff001fed0c = t1494;
    *(uint8_t*)0x7fff001fed0b = t1495;
    *(uint8_t*)0x7fff001fed0a = t1496;
    *(uint8_t*)0x7fff001fed09 = t1497;
    *(uint64_t*)0x7fff001fed08 = v21062;

    // 0x141a214f2: cmp dx, word ptr [rbp - 0x178]
    *(bytes<0>*)<sym> = t1498;

    // 0x141a214fc: mov edx, ecx
    *(bytes<0>*)<sym> = t1499;

    // 0x141a214fe: mov dword ptr [rbp - 0x140], ecx
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint8_t*)0x7fff001fecf0 = t1500;
    *(uint32_t*)0x7fff001fecf0 = t1499;

    // 0x141a21512: add r10d, ecx
    *(bytes<0>*)<sym> = t1501;

    // 0x141a21518: test r10d, 0x3ff
    *(bytes<0>*)<sym> = t1502;

    // 0x141a21523: mov dword ptr [rbp - 0x13c], r8d
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = t1503;
    *(uint32_t*)0x7fff001fecf4 = t1504;

    // 0x141a2152d: add edi, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t1505;

    // 0x141a21530: and r8d, ecx
    *(bytes<0>*)<sym> = t1506;

    // 0x141a21533: or r8d, edx
    *(bytes<0>*)<sym> = t1507;

    // 0x141a21539: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t1508;
    *(uint8_t*)0x7fff001fee2e = t1509;
    *(uint8_t*)0x7fff001fee2d = t1510;
    *(uint8_t*)0x7fff001fee2c = t1511;
    *(uint8_t*)0x7fff001fee2b = t1512;
    *(uint8_t*)0x7fff001fee2a = t1513;
    *(uint8_t*)0x7fff001fee29 = t1514;
    *(uint64_t*)0x7fff001fee28 = v21165;

    // 0x141a2153d: and edi, r15d
    *(bytes<0>*)<sym> = t1515;

    // 0x141a21542: cmp si, di
    *(bytes<0>*)<sym> = t1516;

    // 0x141a21548: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = t1517;

    // 0x141a21597: cmp dword ptr [rbp - 0x298], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a215a0: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a215d5: cmp word ptr [rbp - 0x14c], r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a21606: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a21617: cmp r12w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a21647: test r14d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a2168f: mov dword ptr [rbp - 0x148], ecx
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x141a21697: mov edx, dword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = t1377;

    // 0x141a2169d: cmp word ptr [rbp - 0x3c], dx
    *(bytes<0>*)<sym> = t1518;

    // 0x141a216a4: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = t1519;

    // 0x141a216b3: cmp dx, r10w
    *(bytes<0>*)<sym> = t1520;

    // 0x141a216ba: mov dword ptr [rbp - 0xe8], ecx
    *(uint32_t*)0x7fff001fed48 = t1521;

    // 0x141a216c4: add ecx, r9d
    *(bytes<0>*)<sym> = t1522;

    // 0x141a216c7: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t1523;
    *(uint8_t*)0x7fff001fedce = t1524;
    *(uint8_t*)0x7fff001fedcd = t1525;
    *(uint8_t*)0x7fff001fedcc = t1526;
    *(uint8_t*)0x7fff001fedcb = t1527;
    *(uint8_t*)0x7fff001fedca = t1528;
    *(uint8_t*)0x7fff001fedc9 = t1529;
    *(uint64_t*)0x7fff001fedc8 = v21644;

    // 0x141a216ce: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t1530;
    *(uint8_t*)0x7fff001fecd6 = t1531;
    *(uint8_t*)0x7fff001fecd5 = t1532;
    *(uint8_t*)0x7fff001fecd4 = t1533;
    *(uint8_t*)0x7fff001fecd3 = t1527;
    *(uint8_t*)0x7fff001fecd2 = t1528;
    *(uint8_t*)0x7fff001fecd1 = t1529;
    *(uint64_t*)0x7fff001fecd0 = v21663;

    // 0x141a216d7: and edx, esi
    *(bytes<0>*)<sym> = t1534;

    // 0x141a216e0: mov dword ptr [rbp - 0x3c], edx
    *(uint8_t*)0x7fff001fedf7 = t1535;
    *(uint8_t*)0x7fff001fedf6 = t1536;
    *(uint8_t*)0x7fff001fedf5 = t1537;
    *(uint8_t*)0x7fff001fedf4 = t1538;
    *(uint32_t*)0x7fff001fedf4 = v21684;

    // 0x141a216e3: and ecx, 0x1f
    *(bytes<0>*)<sym> = t1539;

    // 0x141a216e6: mov dword ptr [rbp - 0x110], ecx
    *(uint8_t*)0x7fff001fed23 = t1540;
    *(uint8_t*)0x7fff001fed22 = t1541;
    *(uint8_t*)0x7fff001fed21 = t1542;
    *(uint32_t*)0x7fff001fed20 = v21703;

    // 0x141a216f5: imul r9d, edx
    *(bytes<0>*)<sym> = t1543;

    // 0x141a216f9: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t1544;
    *(uint8_t*)0x7fff001fed6e = t1545;
    *(uint8_t*)0x7fff001fed6d = t1546;
    *(uint8_t*)0x7fff001fed6c = t1547;
    *(uint8_t*)0x7fff001fed6b = t1548;
    *(uint8_t*)0x7fff001fed6a = t1549;
    *(uint8_t*)0x7fff001fed69 = t1550;
    *(uint64_t*)0x7fff001fed68 = v21723;

    // 0x141a21700: imul ecx, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t1551;

    // 0x141a21707: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = t1552;
    *(uint8_t*)0x7fff001fed8a = t1553;
    *(uint8_t*)0x7fff001fed89 = t1554;
    *(uint32_t*)0x7fff001fed88 = v21738;

    // 0x141a21710: shl r12d, 5
    *(bytes<0>*)<sym> = t1555;

    // 0x141a21714: mov qword ptr [rbp - 0x248], r12
    *(uint8_t*)0x7fff001febef = t1556;
    *(uint8_t*)0x7fff001febee = t1557;
    *(uint8_t*)0x7fff001febed = t1558;
    *(uint8_t*)0x7fff001febec = t1559;
    *(uint8_t*)0x7fff001febeb = t1560;
    *(uint8_t*)0x7fff001febea = t1561;
    *(uint8_t*)0x7fff001febe9 = t1562;
    *(uint64_t*)0x7fff001febe8 = v21753;

    // 0x141a2171b: and r13d, ebx
    *(bytes<0>*)<sym> = t1563;

    // 0x141a21721: cmp di, r13w
    *(bytes<0>*)<sym> = t1564;

    // 0x141a21729: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v21794;

    // 0x141a2172f: shr ecx, 5
    *(bytes<0>*)<sym> = t1565;

    // 0x141a21732: mov dword ptr [rbp - 0x14c], ecx
    *(uint8_t*)0x7fff001fece7 = t1566;
    *(uint8_t*)0x7fff001fece6 = t1567;
    *(uint8_t*)0x7fff001fece5 = t1568;
    *(uint8_t*)0x7fff001fece4 = t1569;
    *(uint32_t*)0x7fff001fece4 = v21809;

    // 0x141a21738: imul ecx, edx
    *(bytes<0>*)<sym> = t1570;

    // 0x141a2173b: mov dword ptr [rbp - 0x1c8], ecx
    *(uint8_t*)0x7fff001fec6b = t1571;
    *(uint8_t*)0x7fff001fec6a = t1572;
    *(uint8_t*)0x7fff001fec69 = t1573;
    *(uint32_t*)0x7fff001fec68 = v21824;

    // 0x141a21744: shl r13d, 5
    *(bytes<0>*)<sym> = t1574;

    // 0x141a2174a: cmp r10w, word ptr [rbp - 0x170]
    *(bytes<0>*)<sym> = t1575;

    // 0x141a21756: mov edx, dword ptr [rbp - 0x168]
    *(bytes<0>*)<sym> = t1282;

    // 0x141a21763: add esi, edx
    *(bytes<0>*)<sym> = t1576;

    // 0x141a21765: test esi, 0x3ff
    *(bytes<0>*)<sym> = t1577;

    // 0x141a21775: mov dword ptr [rbp - 0xe0], r10d
    *(uint32_t*)0x7fff001fed50 = t1578;

    // 0x141a2177c: and r10d, edx
    *(bytes<0>*)<sym> = t1579;

    // 0x141a2178f: cmp bx, r9w
    *(bytes<0>*)<sym> = t1580;

    // 0x141a21796: mov dword ptr [rbp - 0x250], ecx
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint8_t*)0x7fff001febe0 = t1581;
    *(uint32_t*)0x7fff001febe0 = t1582;

    // 0x141a217a7: lea r15d, [rdx + rsi]
    *(bytes<0>*)<sym> = t1583;

    // 0x141a217ae: add r8d, eax
    *(bytes<0>*)<sym> = t1584;

    // 0x141a217b5: add eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t1585;

    // 0x141a217b8: add eax, r8d
    *(bytes<0>*)<sym> = t1586;

    // 0x141a217bb: mov edx, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t1519;

    // 0x141a217c1: add eax, edx
    *(bytes<0>*)<sym> = t1587;

    // 0x141a217c3: mov r8d, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t1521;

    // 0x141a217ca: add eax, r8d
    *(bytes<0>*)<sym> = t1588;

    // 0x141a217d7: add esi, edx
    *(bytes<0>*)<sym> = t1589;

    // 0x141a217d9: add esi, r11d
    *(bytes<0>*)<sym> = t1590;

    // 0x141a217dc: add esi, r12d
    *(bytes<0>*)<sym> = t1591;

    // 0x141a217df: add esi, r13d
    *(bytes<0>*)<sym> = t1592;

    // 0x141a217e2: or r10d, ecx
    *(bytes<0>*)<sym> = t1593;

    // 0x141a217e5: add esi, edi
    *(bytes<0>*)<sym> = t1594;

    // 0x141a217ea: mov qword ptr [rbp - 0x258], rdi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v21861;

    // 0x141a217f1: add esi, r10d
    *(bytes<0>*)<sym> = t1595;

    // 0x141a217f4: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t1596;
    *(uint8_t*)0x7fff001fee2e = t1597;
    *(uint8_t*)0x7fff001fee2d = t1598;
    *(uint8_t*)0x7fff001fee2c = t1599;
    *(uint8_t*)0x7fff001fee2b = t1600;
    *(uint8_t*)0x7fff001fee2a = t1601;
    *(uint8_t*)0x7fff001fee29 = t1602;
    *(uint64_t*)0x7fff001fee28 = v22070;

    // 0x141a217ff: and eax, ecx
    *(bytes<0>*)<sym> = t1603;

    // 0x141a21801: mov dword ptr [rbp - 0x144], eax
    *(uint8_t*)0x7fff001fecef = t1604;
    *(uint8_t*)0x7fff001fecee = t1605;
    *(uint8_t*)0x7fff001feced = t1606;
    *(uint8_t*)0x7fff001fecec = t1607;
    *(uint32_t*)0x7fff001fecec = v22093;

    // 0x141a2180a: cmp word ptr [rbp - 0x80], r9w
    *(bytes<0>*)<sym> = t1608;

    // 0x141a21816: test dword ptr [rbp - 0x1fc], 0x3ff
    *(bytes<0>*)<sym> = t1609;

    // 0x141a21824: shr ebx, 9
    *(bytes<0>*)<sym> = t1610;

    // 0x141a2182e: lea ecx, [rbx + rcx*2]
    *(bytes<0>*)<sym> = t1611;

    // 0x141a21835: add esi, dword ptr [rbp - 0x204]
    *(bytes<0>*)<sym> = t1612;

    // 0x141a2183b: add esi, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t1613;

    // 0x141a2184c: add eax, edi
    *(bytes<0>*)<sym> = t1614;

    // 0x141a2184e: add eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t1615;

    // 0x141a21851: add eax, dword ptr [rbp - 0x1f8]
    *(bytes<0>*)<sym> = t1616;

    // 0x141a2185a: add edi, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t1617;

    // 0x141a21860: mov dword ptr [rbp - 0x78], edi
    *(uint8_t*)0x7fff001fedbb = t1618;
    *(uint8_t*)0x7fff001fedba = t1619;
    *(uint8_t*)0x7fff001fedb9 = t1620;
    *(uint32_t*)0x7fff001fedb8 = v22207;

    // 0x141a21863: add esi, edi
    *(bytes<0>*)<sym> = t1621;

    // 0x141a21865: add esi, dword ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = t1622;

    // 0x141a2186b: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t1623;
    *(uint8_t*)0x7fff001fee1e = t1624;
    *(uint8_t*)0x7fff001fee1d = t1625;
    *(uint8_t*)0x7fff001fee1c = t1626;
    *(uint8_t*)0x7fff001fee1b = t1627;
    *(uint8_t*)0x7fff001fee1a = t1628;
    *(uint8_t*)0x7fff001fee19 = t1629;
    *(uint64_t*)0x7fff001fee18 = v22233;

    // 0x141a2186f: add r15d, esi
    *(bytes<0>*)<sym> = t1630;

    // 0x141a21872: add r15d, eax
    *(bytes<0>*)<sym> = t1631;

    // 0x141a21875: add r13d, edx
    *(bytes<0>*)<sym> = t1632;

    // 0x141a21878: mov dword ptr [rbp - 0x70], r13d
    *(uint8_t*)0x7fff001fedc3 = t1633;
    *(uint8_t*)0x7fff001fedc2 = t1634;
    *(uint8_t*)0x7fff001fedc1 = t1635;
    *(uint32_t*)0x7fff001fedc0 = v22270;

    // 0x141a2187c: add r13d, dword ptr [rbp - 0x248]
    *(bytes<0>*)<sym> = t1636;

    // 0x141a21883: mov qword ptr [rbp - 0x178], r13
    *(uint8_t*)0x7fff001fecbf = t1637;
    *(uint8_t*)0x7fff001fecbe = t1638;
    *(uint8_t*)0x7fff001fecbd = t1639;
    *(uint8_t*)0x7fff001fecbc = t1640;
    *(uint8_t*)0x7fff001fecbb = t1641;
    *(uint8_t*)0x7fff001fecba = t1642;
    *(uint8_t*)0x7fff001fecb9 = t1643;
    *(uint64_t*)0x7fff001fecb8 = v22287;

    // 0x141a2188a: add r15d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t1644;

    // 0x141a2188e: add r15d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t1645;

    // 0x141a21895: add r15d, r8d
    *(bytes<0>*)<sym> = t1646;

    // 0x141a2189c: add eax, r11d
    *(bytes<0>*)<sym> = t1647;

    // 0x141a2189f: add r15d, eax
    *(bytes<0>*)<sym> = t1648;

    // 0x141a218a9: shr eax, 9
    *(bytes<0>*)<sym> = t1649;

    // 0x141a218ac: lea edi, [r15 + r13]
    *(bytes<0>*)<sym> = t1650;

    // 0x141a218b0: lea edx, [rax + rdi*2]
    *(bytes<0>*)<sym> = t1651;

    // 0x141a218b3: and edx, ecx
    *(bytes<0>*)<sym> = t1652;

    // 0x141a218b5: mov ecx, r9d
    *(bytes<0>*)<sym> = t1653;

    // 0x141a218b8: and ecx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t1654;

    // 0x141a218be: or ecx, r12d
    *(bytes<0>*)<sym> = t1655;

    // 0x141a218c1: add edx, ecx
    *(bytes<0>*)<sym> = t1656;

    // 0x141a218c7: sub r8d, edx
    *(bytes<0>*)<sym> = t1657;

    // 0x141a218cd: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t1658;
    *(uint8_t*)0x7fff001fee2e = t1659;
    *(uint8_t*)0x7fff001fee2d = t1660;
    *(uint8_t*)0x7fff001fee2c = t1661;
    *(uint8_t*)0x7fff001fee2b = t1662;
    *(uint8_t*)0x7fff001fee2a = t1663;
    *(uint8_t*)0x7fff001fee29 = t1664;
    *(uint64_t*)0x7fff001fee28 = v22408;

    // 0x141a218d1: shl ecx, 0x14
    *(bytes<0>*)<sym> = t1665;

    // 0x141a218dd: and eax, esi
    *(bytes<0>*)<sym> = t1666;

    // 0x141a218df: or eax, ecx
    *(bytes<0>*)<sym> = t1667;

    // 0x141a218e1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t1668;
    *(uint8_t*)0x7fff001fee06 = t1669;
    *(uint8_t*)0x7fff001fee05 = t1670;
    *(uint8_t*)0x7fff001fee04 = t1671;
    *(uint8_t*)0x7fff001fee03 = t1672;
    *(uint8_t*)0x7fff001fee02 = t1673;
    *(uint8_t*)0x7fff001fee01 = t1674;
    *(uint64_t*)0x7fff001fee00 = v22450;

    // 0x141a218e8: shr ecx, 0x1e
    *(bytes<0>*)<sym> = t1675;

    // 0x141a218fb: and r11d, ecx
    *(bytes<0>*)<sym> = t1676;

    // 0x141a218fe: and dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = t1677;
    *(uint8_t*)0x7fff001fedc2 = t1678;
    *(uint8_t*)0x7fff001fedc1 = t1679;
    *(uint32_t*)0x7fff001fedc0 = t1680;

    // 0x141a21903: and esi, ecx
    *(bytes<0>*)<sym> = t1681;

    // 0x141a2190a: and r8d, eax
    *(bytes<0>*)<sym> = t1682;

    // 0x141a2190d: mov dword ptr [rbp - 0x160], r8d
    *(uint8_t*)0x7fff001fecd3 = t1683;
    *(uint8_t*)0x7fff001fecd2 = t1684;
    *(uint8_t*)0x7fff001fecd1 = t1685;
    *(uint32_t*)0x7fff001fecd0 = v22529;

    // 0x141a21917: cmp word ptr [rbp - 0x148], cx
    *(bytes<0>*)<sym> = t1686;

    // 0x141a21921: mov r13d, dword ptr [rbp - 0x13c]
    *(bytes<0>*)<sym> = t1504;

    // 0x141a2192f: mov eax, dword ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = t1499;

    // 0x141a21938: test dword ptr [rbp - 0x68], 0x3ff
    *(bytes<0>*)<sym> = t1534;

    // 0x141a2194c: mov ebx, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t1578;

    // 0x141a21958: mov eax, dword ptr [rbp - 0x250]
    *(bytes<0>*)<sym> = t1582;

    // 0x141a21960: add r10d, edi
    *(bytes<0>*)<sym> = t1687;

    // 0x141a21963: test r10d, 0x3ff
    *(bytes<0>*)<sym> = t1688;

    // 0x141a21975: cmp cx, di
    *(bytes<0>*)<sym> = t1689;

    // 0x141a21987: test edx, 0x3ff
    *(bytes<0>*)<sym> = t1690;

    // 0x141a21993: cmp r8w, di
    *(bytes<0>*)<sym> = t1691;

    // 0x141a2199d: shr edi, 0x1e
    *(bytes<0>*)<sym> = t1692;

    // 0x141a219a0: imul edi, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = t1693;

    // 0x141a219ad: imul ebx, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t1694;

    // 0x141a219b1: add ebx, edi
    *(bytes<0>*)<sym> = t1695;

    // 0x141a219b9: shr edi, 5
    *(bytes<0>*)<sym> = t1696;

    // 0x141a219bc: add edi, ebx
    *(bytes<0>*)<sym> = t1697;

    // 0x141a219c6: shr edi, 5
    *(bytes<0>*)<sym> = t1698;

    // 0x141a219c9: add edi, ebx
    *(bytes<0>*)<sym> = t1699;

    // 0x141a219d4: imul r8d, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = t1700;

    // 0x141a219e2: imul edi, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = t1701;

    // 0x141a219e9: add edi, ebx
    *(bytes<0>*)<sym> = t1702;

    // 0x141a219eb: add edi, r8d
    *(bytes<0>*)<sym> = t1703;

    // 0x141a219fc: shr eax, 5
    *(bytes<0>*)<sym> = t1704;

    // 0x141a219ff: cmp r11w, word ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t1705;

    // 0x141a21a0a: mov edi, eax
    *(bytes<0>*)<sym> = t1706;

    // 0x141a21a10: add r10d, dword ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = t1707;

    // 0x141a21a1d: shr eax, 5
    *(bytes<0>*)<sym> = t1708;

    // 0x141a21a25: and r10d, edx
    *(bytes<0>*)<sym> = t1709;

    // 0x141a21a28: cmp r10w, r11w
    *(bytes<0>*)<sym> = t1710;

    // 0x141a21a32: mov r9d, eax
    *(bytes<0>*)<sym> = t1711;

    // 0x141a21a43: add r14d, r8d
    *(bytes<0>*)<sym> = t1712;

    // 0x141a21a49: and eax, edx
    *(bytes<0>*)<sym> = t1713;

    // 0x141a21a4d: cmp r8w, ax
    *(bytes<0>*)<sym> = t1714;

    // 0x141a21a5c: lea ebx, [r14 + r10]
    *(bytes<0>*)<sym> = t1715;

    // 0x141a21a60: and ebx, edx
    *(bytes<0>*)<sym> = t1716;

    // 0x141a21a62: cmp bx, ax
    *(bytes<0>*)<sym> = t1717;

    // 0x141a21a6f: imul edx, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t1718;

    // 0x141a21a7c: imul eax, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t1719;

    // 0x141a21a80: add eax, edx
    *(bytes<0>*)<sym> = t1720;

    // 0x141a21a82: add eax, edi
    *(bytes<0>*)<sym> = t1721;

    // 0x141a21a8c: shr edi, 5
    *(bytes<0>*)<sym> = t1722;

    // 0x141a21a95: shr eax, 5
    *(bytes<0>*)<sym> = t1723;

    // 0x141a21a98: add eax, edi
    *(bytes<0>*)<sym> = t1724;

    // 0x141a21a9a: add eax, edx
    *(bytes<0>*)<sym> = t1725;

    // 0x141a21a9c: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = t1726;
    *(uint8_t*)0x7fff001fed8a = t1727;
    *(uint8_t*)0x7fff001fed89 = t1728;
    *(uint32_t*)0x7fff001fed88 = v23040;

    // 0x141a21aa2: movzx r12d, r13b
    *(bytes<0>*)<sym> = t1729;
    *(bytes<0>*)<sym> = t1730;

    // 0x141a21aa9: and edi, 3
    *(bytes<0>*)<sym> = t1731;

    // 0x141a21aac: imul edi, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t1732;

    // 0x141a21ab7: add r8d, dword ptr [rbp - 0x2b8]
    *(bytes<0>*)<sym> = t1733;

    // 0x141a21abe: add r8d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t1734;

    // 0x141a21ac2: add r8d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t1735;

    // 0x141a21acb: and r8d, edx
    *(bytes<0>*)<sym> = t1736;

    // 0x141a21ad4: cmp r11w, r9w
    *(bytes<0>*)<sym> = t1737;

    // 0x141a21ae3: and eax, edx
    *(bytes<0>*)<sym> = t1738;

    // 0x141a21ae8: mov r13d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t1680;

    // 0x141a21aec: cmp r13w, ax
    *(bytes<0>*)<sym> = t1739;

    // 0x141a21af8: add r11d, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t1740;

    // 0x141a21aff: add r11d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t1741;

    // 0x141a21b03: add r11d, r14d
    *(bytes<0>*)<sym> = t1742;

    // 0x141a21b06: add r11d, r10d
    *(bytes<0>*)<sym> = t1743;

    // 0x141a21b09: add r11d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t1744;

    // 0x141a21b10: add r11d, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t1745;

    // 0x141a21b17: add r11d, dword ptr [rbp - 0x258]
    *(bytes<0>*)<sym> = t1746;

    // 0x141a21b1e: and r11d, edx
    *(bytes<0>*)<sym> = t1747;

    // 0x141a21b24: cmp bx, r11w
    *(bytes<0>*)<sym> = t1748;

    // 0x141a21b2c: and r15d, edx
    *(bytes<0>*)<sym> = t1749;

    // 0x141a21b37: cmp r11w, r15w
    *(bytes<0>*)<sym> = t1750;

    // 0x141a21b40: cmp ax, si
    *(bytes<0>*)<sym> = t1751;

    // 0x141a21b46: cmp r13w, word ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t1752;

    // 0x141a21b56: add r8d, edi
    *(bytes<0>*)<sym> = t1753;

    // 0x141a21b59: add r10d, r9d
    *(bytes<0>*)<sym> = t1754;

    // 0x141a21b5c: add r10d, r8d
    *(bytes<0>*)<sym> = t1755;

    // 0x141a21b5f: add edx, ebx
    *(bytes<0>*)<sym> = t1756;

    // 0x141a21b61: add edx, r10d
    *(bytes<0>*)<sym> = t1757;

    // 0x141a21b67: shr ebx, 9
    *(bytes<0>*)<sym> = t1758;

    // 0x141a21b6a: lea edi, [r12 + r12]
    *(bytes<0>*)<sym> = t1759;

    // 0x141a21b71: shr esi, 9
    *(bytes<0>*)<sym> = t1760;

    // 0x141a21b74: lea edi, [rdx + rdx]
    *(bytes<0>*)<sym> = t1761;

    // 0x141a21b8c: movzx eax, cl
    *(bytes<0>*)<sym> = t1762;
    *(bytes<0>*)<sym> = t1763;

    // 0x141a21b8f: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = t1764;
    *(uint8_t*)0x7fff001fec6e = t1765;
    *(uint8_t*)0x7fff001fec6d = t1766;
    *(uint8_t*)0x7fff001fec6c = t1767;
    *(uint8_t*)0x7fff001fec6b = t1768;
    *(uint8_t*)0x7fff001fec6a = t1769;
    *(uint8_t*)0x7fff001fec69 = t1770;
    *(uint64_t*)0x7fff001fec68 = v23437;

    // 0x141a21b96: shl eax, 0x1e
    *(bytes<0>*)<sym> = t1771;

    // 0x141a21ba2: and edx, ecx
    *(bytes<0>*)<sym> = t1772;

    // 0x141a21ba4: or edx, eax
    *(bytes<0>*)<sym> = t1773;

    // 0x141a21bac: shr edx, cl
    *(bytes<0>*)<sym> = t1774;

    // 0x141a21bb5: lea eax, [rdx + rcx]
    *(bytes<0>*)<sym> = t1775;

    // 0x141a21bb8: and ecx, edx
    *(bytes<0>*)<sym> = t1776;

    // 0x141a21bbd: add ecx, ecx
    *(bytes<0>*)<sym> = t1777;

    // 0x141a21bc2: sub eax, ecx
    *(bytes<0>*)<sym> = t1778;

    // 0x141a21bc6: and ecx, r14d
    *(bytes<0>*)<sym> = t1779;

    // 0x141a21bcc: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t1780;
    *(uint8_t*)0x7fff001fee16 = t1781;
    *(uint8_t*)0x7fff001fee15 = t1782;
    *(uint8_t*)0x7fff001fee14 = t1783;
    *(uint8_t*)0x7fff001fee13 = t1784;
    *(uint8_t*)0x7fff001fee12 = t1785;
    *(uint8_t*)0x7fff001fee11 = t1786;
    *(uint64_t*)0x7fff001fee10 = v23526;

    // 0x141a21be3: shl edx, cl
    *(bytes<0>*)<sym> = t1787;

    // 0x141a21be9: mov dword ptr [rbp - 0xb0], edx
    *(uint8_t*)0x7fff001fed83 = t1788;
    *(uint8_t*)0x7fff001fed82 = t1789;
    *(uint8_t*)0x7fff001fed81 = t1790;
    *(uint32_t*)0x7fff001fed80 = v23565;

    // 0x141a21bef: and ecx, 0x1f
    *(bytes<0>*)<sym> = t1791;

    // 0x141a21bf2: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = t1792;
    *(uint8_t*)0x7fff001fed5a = t1793;
    *(uint8_t*)0x7fff001fed59 = t1794;
    *(uint32_t*)0x7fff001fed58 = v23584;

    // 0x141a21bfa: and edx, 0x1f
    *(bytes<0>*)<sym> = t1795;

    // 0x141a21c03: mov dword ptr [rbp - 0x70], edx
    *(uint8_t*)0x7fff001fedc3 = t1796;
    *(uint8_t*)0x7fff001fedc2 = t1797;
    *(uint8_t*)0x7fff001fedc1 = t1798;
    *(uint32_t*)0x7fff001fedc0 = v23601;

    // 0x141a21c06: imul r11d, ecx
    *(bytes<0>*)<sym> = t1799;

    // 0x141a21c0a: shr esi, 5
    *(bytes<0>*)<sym> = t1800;

    // 0x141a21c0d: mov dword ptr [rbp - 0xa0], esi
    *(uint8_t*)0x7fff001fed93 = t1801;
    *(uint8_t*)0x7fff001fed92 = t1802;
    *(uint8_t*)0x7fff001fed91 = t1803;
    *(uint32_t*)0x7fff001fed90 = v23625;

    // 0x141a21c16: imul r12d, ecx
    *(bytes<0>*)<sym> = t1804;

    // 0x141a21c1d: shl ecx, 5
    *(bytes<0>*)<sym> = t1805;

    // 0x141a21c22: shr esi, 5
    *(bytes<0>*)<sym> = t1806;

    // 0x141a21c25: and esi, 0x1f
    *(bytes<0>*)<sym> = t1807;

    // 0x141a21c28: mov dword ptr [rbp - 0x88], esi
    *(uint8_t*)0x7fff001fedab = t1808;
    *(uint8_t*)0x7fff001fedaa = t1809;
    *(uint8_t*)0x7fff001feda9 = t1810;
    *(uint32_t*)0x7fff001feda8 = v23667;

    // 0x141a21c2e: imul r13d, esi
    *(bytes<0>*)<sym> = t1811;

    // 0x141a21c35: shl edi, 5
    *(bytes<0>*)<sym> = t1812;

    // 0x141a21c38: add ecx, r11d
    *(bytes<0>*)<sym> = t1813;

    // 0x141a21c3e: add ecx, edi
    *(bytes<0>*)<sym> = t1814;

    // 0x141a21c40: lea edx, [rcx + rax]
    *(bytes<0>*)<sym> = t1815;

    // 0x141a21c46: and ecx, eax
    *(bytes<0>*)<sym> = t1816;

    // 0x141a21c48: add ecx, ecx
    *(bytes<0>*)<sym> = t1817;

    // 0x141a21c4c: sub edx, ecx
    *(bytes<0>*)<sym> = t1818;

    // 0x141a21c58: shr eax, 9
    *(bytes<0>*)<sym> = t1819;

    // 0x141a21c62: lea eax, [rax + rcx*2]
    *(bytes<0>*)<sym> = t1820;

    // 0x141a21c68: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t1821;
    *(uint8_t*)0x7fff001fee06 = t1822;
    *(uint8_t*)0x7fff001fee05 = t1823;
    *(uint8_t*)0x7fff001fee04 = t1824;
    *(uint8_t*)0x7fff001fee03 = t1825;
    *(uint8_t*)0x7fff001fee02 = t1826;
    *(uint8_t*)0x7fff001fee01 = t1827;
    *(uint64_t*)0x7fff001fee00 = v23501;

    // 0x141a21c6f: shr edx, 9
    *(bytes<0>*)<sym> = t1828;

    // 0x141a21c72: and edx, eax
    *(bytes<0>*)<sym> = t1829;

    // 0x141a21c77: mov dword ptr [rbp - 0x120], edx
    *(uint8_t*)0x7fff001fed13 = t1830;
    *(uint8_t*)0x7fff001fed12 = t1831;
    *(uint8_t*)0x7fff001fed11 = t1832;
    *(uint32_t*)0x7fff001fed10 = v23792;

    // 0x141a21c82: and r15d, eax
    *(bytes<0>*)<sym> = t1833;

    // 0x141a21c85: and r10d, eax
    *(bytes<0>*)<sym> = t1834;

    // 0x141a21c88: mov dword ptr [rbp - 0x78], r10d
    *(uint8_t*)0x7fff001fedbb = t1835;
    *(uint8_t*)0x7fff001fedba = t1836;
    *(uint8_t*)0x7fff001fedb9 = t1837;
    *(uint32_t*)0x7fff001fedb8 = v23819;

    // 0x141a21c8c: and edi, eax
    *(bytes<0>*)<sym> = t1838;

    // 0x141a21c8e: mov dword ptr [rbp - 0x48], edi
    *(uint8_t*)0x7fff001fedeb = t1839;
    *(uint8_t*)0x7fff001fedea = t1840;
    *(uint8_t*)0x7fff001fede9 = t1841;
    *(uint32_t*)0x7fff001fede8 = v23834;

    // 0x141a21c91: and r14d, eax
    *(bytes<0>*)<sym> = t1842;

    // 0x141a21c94: and esi, eax
    *(bytes<0>*)<sym> = t1843;

    // 0x141a21c96: mov dword ptr [rbp - 0x50], esi
    *(uint8_t*)0x7fff001fede3 = t1844;
    *(uint8_t*)0x7fff001fede2 = t1845;
    *(uint8_t*)0x7fff001fede1 = t1846;
    *(uint32_t*)0x7fff001fede0 = v23857;

    // 0x141a21c9f: shr edx, 0xa
    *(bytes<0>*)<sym> = t1847;

    // 0x141a21ca2: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t1848;
    *(uint8_t*)0x7fff001fedd6 = t1849;
    *(uint8_t*)0x7fff001fedd5 = t1850;
    *(uint8_t*)0x7fff001fedd4 = t1851;
    *(uint8_t*)0x7fff001fedd3 = t1852;
    *(uint8_t*)0x7fff001fedd2 = t1853;
    *(uint8_t*)0x7fff001fedd1 = t1854;
    *(uint64_t*)0x7fff001fedd0 = v23877;

    // 0x141a21ca8: cmp bx, r15w
    *(bytes<0>*)<sym> = t1855;

    // 0x141a21cac: lea edx, [rdx + rcx]
    *(bytes<0>*)<sym> = t1856;

    // 0x141a21cb2: mov dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = t1857;
    *(uint32_t*)0x7fff001fed74 = t1858;

    // 0x141a21cb8: add edx, eax
    *(bytes<0>*)<sym> = t1859;

    // 0x141a21cbc: sub edx, r9d
    *(bytes<0>*)<sym> = t1860;

    // 0x141a21cc7: shr ecx, 0xa
    *(bytes<0>*)<sym> = t1861;

    // 0x141a21cca: and ecx, 0x1f
    *(bytes<0>*)<sym> = t1862;

    // 0x141a21cd3: imul r9d, ecx
    *(bytes<0>*)<sym> = t1863;

    // 0x141a21cd7: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t1864;
    *(uint8_t*)0x7fff001fedde = t1865;
    *(uint8_t*)0x7fff001feddd = t1866;
    *(uint8_t*)0x7fff001feddc = t1867;
    *(uint8_t*)0x7fff001feddb = t1868;
    *(uint8_t*)0x7fff001fedda = t1869;
    *(uint8_t*)0x7fff001fedd9 = t1870;
    *(uint64_t*)0x7fff001fedd8 = v23967;

    // 0x141a21cdb: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = t1871;
    *(uint8_t*)0x7fff001fedf2 = t1872;
    *(uint8_t*)0x7fff001fedf1 = t1873;
    *(uint32_t*)0x7fff001fedf0 = v23954;

    // 0x141a21ce7: imul r8d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t1874;

    // 0x141a21cef: add r9d, edx
    *(bytes<0>*)<sym> = t1875;

    // 0x141a21cf2: add r9d, r8d
    *(bytes<0>*)<sym> = t1876;

    // 0x141a21cf5: shr r12d, 5
    *(bytes<0>*)<sym> = t1877;

    // 0x141a21cf9: imul eax, ecx
    *(bytes<0>*)<sym> = t1878;

    // 0x141a21cfc: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t1879;
    *(uint8_t*)0x7fff001fee1e = t1880;
    *(uint8_t*)0x7fff001fee1d = t1881;
    *(uint8_t*)0x7fff001fee1c = t1882;
    *(uint8_t*)0x7fff001fee1b = t1883;
    *(uint8_t*)0x7fff001fee1a = t1884;
    *(uint8_t*)0x7fff001fee19 = t1885;
    *(uint64_t*)0x7fff001fee18 = v24025;

    // 0x141a21d03: shl r10d, 5
    *(bytes<0>*)<sym> = t1886;

    // 0x141a21d07: add r9d, r12d
    *(bytes<0>*)<sym> = t1887;

    // 0x141a21d0a: add r9d, r10d
    *(bytes<0>*)<sym> = t1888;

    // 0x141a21d12: and ebx, eax
    *(bytes<0>*)<sym> = t1889;

    // 0x141a21d14: mov dword ptr [rbp - 0xe0], ebx
    *(uint8_t*)0x7fff001fed53 = t1890;
    *(uint8_t*)0x7fff001fed52 = t1891;
    *(uint8_t*)0x7fff001fed51 = t1892;
    *(uint32_t*)0x7fff001fed50 = v24070;

    // 0x141a21d1a: shr r13d, 5
    *(bytes<0>*)<sym> = t1893;

    // 0x141a21d1e: shr esi, 0xf
    *(bytes<0>*)<sym> = t1894;

    // 0x141a21d21: and esi, 0x1f
    *(bytes<0>*)<sym> = t1895;

    // 0x141a21d24: mov dword ptr [rbp - 0x180], esi
    *(uint8_t*)0x7fff001fecb3 = t1896;
    *(uint8_t*)0x7fff001fecb2 = t1897;
    *(uint8_t*)0x7fff001fecb1 = t1898;
    *(uint8_t*)0x7fff001fecb0 = t1899;
    *(uint32_t*)0x7fff001fecb0 = v24101;

    // 0x141a21d2a: imul edi, esi
    *(bytes<0>*)<sym> = t1900;

    // 0x141a21d2d: mov dword ptr [rbp - 0x38], edi
    *(uint8_t*)0x7fff001fedfb = t1901;
    *(uint8_t*)0x7fff001fedfa = t1902;
    *(uint8_t*)0x7fff001fedf9 = t1903;
    *(uint32_t*)0x7fff001fedf8 = v24116;

    // 0x141a21d30: shl edi, 5
    *(bytes<0>*)<sym> = t1904;

    // 0x141a21d33: mov dword ptr [rbp - 0xe8], edi
    *(uint8_t*)0x7fff001fed4b = t1905;
    *(uint8_t*)0x7fff001fed4a = t1906;
    *(uint8_t*)0x7fff001fed49 = t1907;
    *(uint32_t*)0x7fff001fed48 = v24128;

    // 0x141a21d39: add r13d, edi
    *(bytes<0>*)<sym> = t1908;

    // 0x141a21d3c: add r9d, r13d
    *(bytes<0>*)<sym> = t1909;

    // 0x141a21d41: cmp word ptr [rbp - 0x20], r15w
    *(bytes<0>*)<sym> = t1910;

    // 0x141a21d49: mov dword ptr [rbp - 0x168], eax
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = t1911;
    *(uint32_t*)0x7fff001fecc8 = t1912;

    // 0x141a21d4f: sub r9d, eax
    *(bytes<0>*)<sym> = t1913;

    // 0x141a21d58: cmp r11w, di
    *(bytes<0>*)<sym> = t1914;

    // 0x141a21d60: sub edx, eax
    *(bytes<0>*)<sym> = t1915;

    // 0x141a21d64: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t1916;
    *(uint8_t*)0x7fff001fedce = t1917;
    *(uint8_t*)0x7fff001fedcd = t1918;
    *(uint8_t*)0x7fff001fedcc = t1919;
    *(uint8_t*)0x7fff001fedcb = t1920;
    *(uint8_t*)0x7fff001fedca = t1921;
    *(uint8_t*)0x7fff001fedc9 = t1922;
    *(uint64_t*)0x7fff001fedc8 = v24214;
```
