# Devirtualized pseudocode — chain driver_1403d12d4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d12d4` |
| seed | `0xec9474861543bb82` |
| insns_emulated | `3578` |
| expected_insns | `1069` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x152abe79db8fbd8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1019 |
| raw mem_writes | 6054 |
| stmts after lifting | 2263 |
| constant-only writes before fold | 1226 |
| constant-only writes after fold  | 1226 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 650 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x152abe79db8e8ba
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x152abe79db8fbda
```

## CSE common sub-expressions

```
    t1 = (v4224 * v3985)
    t2 = (v4237 + v2782)
    t3 = (v4241 + 0xfffffffffffffea0)
    t4 = (v4249 - v4216)
    t5 = (v4265 + v4257)
    t6 = concat(extract<63:8>(v4257), 0x0)
    t7 = concat(extract<63:8>(v4257), 0x1)
    t8 = (v4290 * v3985)
    t9 = (v4216 + v4292)
   t10 = (v4338 + v4286)
   t11 = (v4855 ^ v4853)
   t12 = (v4857 * v4853)
   t13 = (v4868 >> 0x3c)
   t14 = (v4877 >> 0x20)
   t15 = (v4879 >> (zext<64>(extract<7:0>(v4870)) & 0x3f))
   t16 = (v4886 ^ v4864)
   t17 = (v4902 ^ v4900)
   t18 = (v4904 * v4900)
   t19 = (v4915 >> 0x3c)
   t20 = (v4924 >> 0x20)
   t21 = (v4926 >> (zext<64>(extract<7:0>(v4917)) & 0x3f))
   t22 = (v4893 * v4853)
   t23 = (v4933 ^ v4911)
   t24 = (v4944 * v4900)
   t25 = (v4940 ^ v4951)
   t26 = (v4964 ^ v4962)
   t27 = (v4966 * v4962)
   t28 = (v4977 >> 0x3c)
   t29 = (v4986 >> 0x20)
   t30 = (v4988 >> (zext<64>(extract<7:0>(v4979)) & 0x3f))
   t31 = (v5002 ^ v4955)
   t32 = (v4995 ^ v4973)
   t33 = (v5024 * v4962)
   t34 = (v5031 ^ v4951)
   t35 = (v5042 ^ v5035)
   t36 = (v5100 | v5044)
   t37 = concat(extract<63:8>(v5011), ((v5107 == 1) ? 0x1 : 0x0))
   t38 = (v5113 ^ v5111)
   t39 = (v5126 * v5111)
   t40 = (v5137 >> 0x3c)
   t41 = (v5146 >> 0x20)
   t42 = (v5148 >> (zext<64>(extract<7:0>(v5139)) & 0x3f))
   t43 = (v5155 ^ v5133)
   t44 = (v5162 * v5111)
   t45 = concat(extract<63:8>(v5011), (((v5107 == 1) ? 0x1 : 0x0) & 0x1))
   t46 = (v5169 ^ v4951)
   t47 = (v5189 ^ v5182)
   t48 = concat(0x0, ((v5203 == 1) ? 0x1 : 0x0))
   t49 = (v4292 ^ v5220)
   t50 = (v5222 * v5220)
   t51 = (v5233 >> 0x3c)
   t52 = (v5242 >> 0x20)
   t53 = (v5244 >> (zext<64>(extract<7:0>(v5235)) & 0x3f))
   t54 = zext<?>(v5259)
   t55 = zext<?>(v5262)
   t56 = (v5251 ^ v5229)
   t57 = (v5281 * v5220)
   t58 = (v5288 ^ v4951)
   t59 = (v5310 - v4845)
   t60 = (v5312 - v5096)
   t61 = (v5370 + v5320)
   t62 = (v5372 * v5263)
   t63 = (v5765 - v5547)
   t64 = (v5781 + v5773)
   t65 = (v5096 + v5547)
   t66 = (v5795 + v4845)
   t67 = (v5808 + v5791)
   t68 = (v5824 - v5816)
   t69 = (v5838 ^ v5834)
   t70 = (v5840 * v5834)
   t71 = (v5851 >> 0x3c)
   t72 = (v5860 >> 0x20)
   t73 = (v5862 >> (zext<64>(extract<7:0>(v5853)) & 0x3f))
   t74 = (v5869 ^ v5847)
   t75 = (v5885 ^ v5883)
   t76 = (v5887 * v5883)
   t77 = (v5898 >> 0x3c)
   t78 = (v5907 >> 0x20)
   t79 = (v5909 >> (zext<64>(extract<7:0>(v5900)) & 0x3f))
   t80 = (v5876 * v5834)
   t81 = (v5916 ^ v5894)
   t82 = (v5927 * v5883)
   t83 = (v5934 ^ v5923)
   t84 = (v5947 ^ v5945)
   t85 = (v5949 * v5945)
   t86 = (v5960 >> 0x3c)
   t87 = (v5969 >> 0x20)
   t88 = (v5971 >> (zext<64>(extract<7:0>(v5962)) & 0x3f))
   t89 = (v5985 ^ v5938)
   t90 = (v5978 ^ v5956)
   t91 = (v5994 * v5945)
   t92 = (v6001 ^ v5923)
   t93 = (v6012 ^ v6005)
   t94 = (v6014 | v5987)
   t95 = concat(extract<63:8>(v6049), ((v6054 == 1) ? 0x1 : 0x0))
   t96 = (v6060 ^ v6058)
   t97 = (v6062 * v6058)
   t98 = (v6073 >> 0x3c)
   t99 = (v6082 >> 0x20)
  t100 = (v6084 >> (zext<64>(extract<7:0>(v6075)) & 0x3f))
  t101 = concat(extract<63:8>(v6049), (((v6054 == 1) ? 0x1 : 0x0) & 0x1))
  t102 = (v6091 ^ v6069)
  t103 = (v6105 * v6058)
  t104 = (v6112 ^ v5923)
  t105 = concat(0x0, ((v6131 == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v6138)
  t107 = zext<?>(v6141)
  t108 = (v5836 ^ v6151)
  t109 = (v6153 * v6151)
  t110 = (v6164 >> 0x3c)
  t111 = (v6173 >> 0x20)
  t112 = (v6175 >> (zext<64>(extract<7:0>(v6166)) & 0x3f))
  t113 = (v6182 ^ v6160)
  t114 = (v6189 * v6151)
  t115 = (v6196 ^ v5923)
  t116 = (v6218 - v4845)
  t117 = (v6220 - v5763)
  t118 = (v6228 - v5547)
  t119 = (v6236 - v5791)
  t120 = (v6244 - v6045)
  t121 = (v6260 + v6252)
  t122 = (v6270 + v5795)
  t123 = (v6278 + v5791)
  t124 = (v6286 + v6045)
  t125 = (v6262 * v6149)
  t126 = (v6294 + v6317)
  t127 = (v6319 + v6313)
  t128 = (v6383 | v6385)
  t129 = (v6362 | v6387)
  t130 = (v6405 * v6373)
  t131 = (v6418 - v6412)
  t132 = (v6373 - v6412)
  t133 = (v6426 + v6452)
  t134 = (v6442 - v6452)
  t135 = (v6464 * v6149)
  t136 = (v6472 + v6456)
  t137 = (v6499 ^ v6495)
  t138 = (v6501 * v6495)
  t139 = (v6512 >> 0x3c)
  t140 = (v6521 >> 0x20)
  t141 = (v6523 >> (zext<64>(extract<7:0>(v6514)) & 0x3f))
  t142 = (v6530 ^ v6508)
  t143 = (v6537 * v6495)
  t144 = (v6550 ^ v6548)
  t145 = (v6552 * v6548)
  t146 = (v6563 >> 0x3c)
  t147 = (v6559 >> 0x20)
  t148 = (v6574 >> (zext<64>(extract<7:0>(v6567)) & 0x3f))
  t149 = (v6581 ^ v6565)
  t150 = (v6588 * v6548)
  t151 = (v6595 ^ v6544)
  t152 = (v6606 ^ v6599)
  t153 = (v6608 * v6615)
  t154 = (v6617 - v6621)
  t155 = (v6673 + v6623)
  t156 = (v6675 * v6385)
  t157 = (v6769 + v6765)
  t158 = (v6761 - v6771)
  t159 = (v6787 + v6779)
  t160 = (v6771 + v6797)
  t161 = (v6797 + v6765)
  t162 = (v6817 | v6450)
  t163 = -(v6809)
  t164 = (v6839 * v6819)
  t165 = (v6847 + v6801)
  t166 = (v6877 * v6879)
  t167 = (v6902 * v6900)
  t168 = (v6904 + v6881)
  t169 = (v6896 * v6875)
  t170 = (v6920 ^ v6599)
  t171 = (v6929 * v6922)
  t172 = (v6879 * v6900)
  t173 = (v6941 * v6935)
  t174 = (v6931 + v6948)
  t175 = (v6962 + v6954)
  t176 = (v6937 + v6916)
  t177 = (v6980 + v6972)
  t178 = (v6916 - v6992)
  t179 = (v6964 + v6996)
  t180 = (v7004 * v6385)
  t181 = (v6992 + v7012)
  t182 = (v6908 + v7016)
  t183 = (v6972 - v7016)
  t184 = (v7040 * v6952)
  t185 = (v7046 * v6952)
  t186 = (v7042 + v6996)
  t187 = (v7048 + v6996)
  t188 = (v7052 - v7012)
  t189 = (v7060 - v7012)
  t190 = (v7024 + v7084)
  t191 = (v7032 - v7084)
  t192 = (v7076 - v7084)
  t193 = (v7088 + v7112)
  t194 = (v7104 - v7112)
  t195 = (v7124 * v7132)
  t196 = (v7134 + v7116)
  t197 = (v7169 | v7176)
  t198 = (v7259 * v7132)
  t199 = (v7267 + v7251)
  t200 = (v7293 | v7176)
  t201 = (v7309 | v7132)
  t202 = (v7318 * v7311)
  t203 = (v7324 + v7320)
  t204 = (v7396 | v5044)
  t205 = (v7398 | v5004)
  t206 = concat(0xe5c2d3d658038, ((v7410 == 0) ? 0x1 : 0x0))
  t207 = concat(extract<63:8>(v6851), 0x0)
  t208 = zext<?>(v7536)
  t209 = (v7553 * v7546)
  t210 = (v7559 + v7555)
  t211 = (v7561 * v4026)
  t212 = (v7648 - v7622)
  t213 = (v7640 + v7668)
  t214 = -(v7668)
  t215 = (v7688 * v7622)
  t216 = (v7279 | v7694)
  t217 = (v7696 * v7680)
  t218 = (v7690 + v7680)
  t219 = (v7672 + v7703)
  t220 = (v7707 - v7703)
  t221 = (v7723 * v7132)
  t222 = (v7731 + v7715)
  t223 = (v7754 + v5292)
  t224 = (v7756 + v7800)
  t225 = (v7808 * v5263)
  t226 = (v7822 - v7816)
  t227 = (v7840 + v7838)
  t228 = (v7800 + v6200)
  t229 = (v7854 - v7816)
  t230 = (v7862 - v7850)
  t231 = (v7878 + v7870)
  t232 = (v7888 + v7816)
  t233 = (v7896 + v7850)
  t234 = (v7912 + v7904)
  t235 = (v7880 * v7132)
  t236 = (v7914 + v7922)
  t237 = (v8010 * v7694)
  t238 = (v8000 - v8018)
  t239 = (v8030 + v8022)
  t240 = (v8022 - v8040)
  t241 = (v8052 + v8044)
  t242 = (v8054 * v7132)
  t243 = (v8082 + v8018)
  t244 = (v8090 + v8040)
  t245 = (v8098 + v8062)
  t246 = (v8114 + v8106)
  t247 = (v8116 + v6327)
  t248 = extract<63:56>(v2048)
  t249 = extract<55:48>(v2048)
  t250 = extract<47:40>(v2048)
  t251 = extract<39:32>(v2048)
  t252 = extract<31:24>(v2048)
  t253 = extract<23:16>(v2048)
  t254 = extract<15:8>(v2048)
  t255 = extract<63:56>(v2050)
  t256 = extract<55:48>(v2050)
  t257 = extract<47:40>(v2050)
  t258 = extract<39:32>(v2050)
  t259 = extract<31:24>(v2050)
  t260 = extract<23:16>(v2050)
  t261 = extract<15:8>(v2050)
  t262 = extract<63:56>(v2054)
  t263 = extract<55:48>(v2054)
  t264 = extract<47:40>(v2054)
  t265 = extract<39:32>(v2054)
  t266 = extract<31:24>(v2054)
  t267 = extract<23:16>(v2054)
  t268 = extract<15:8>(v2054)
  t269 = extract<63:56>(v2058)
  t270 = extract<55:48>(v2058)
  t271 = extract<47:40>(v2058)
  t272 = extract<39:32>(v2058)
  t273 = extract<31:24>(v2058)
  t274 = extract<23:16>(v2058)
  t275 = extract<15:8>(v2058)
  t276 = extract<63:56>(v2056)
  t277 = extract<55:48>(v2056)
  t278 = extract<47:40>(v2056)
  t279 = extract<39:32>(v2056)
  t280 = extract<31:24>(v2056)
  t281 = extract<23:16>(v2056)
  t282 = extract<15:8>(v2056)
  t283 = extract<63:56>(v2051)
  t284 = extract<55:48>(v2051)
  t285 = extract<47:40>(v2051)
  t286 = extract<39:32>(v2051)
  t287 = extract<31:24>(v2051)
  t288 = extract<23:16>(v2051)
  t289 = extract<15:8>(v2051)
  t290 = extract<63:56>(v2053)
  t291 = extract<55:48>(v2053)
  t292 = extract<47:40>(v2053)
  t293 = extract<39:32>(v2053)
  t294 = extract<31:24>(v2053)
  t295 = extract<23:16>(v2053)
  t296 = extract<15:8>(v2053)
  t297 = extract<63:56>(v2055)
  t298 = extract<55:48>(v2055)
  t299 = extract<47:40>(v2055)
  t300 = extract<39:32>(v2055)
  t301 = extract<31:24>(v2055)
  t302 = extract<23:16>(v2055)
  t303 = extract<15:8>(v2055)
  t304 = extract<63:56>(v2057)
  t305 = extract<55:48>(v2057)
  t306 = extract<47:40>(v2057)
  t307 = extract<39:32>(v2057)
  t308 = extract<31:24>(v2057)
  t309 = extract<23:16>(v2057)
  t310 = extract<15:8>(v2057)
  t311 = extract<63:56>(v2403)
  t312 = extract<55:48>(v2403)
  t313 = extract<47:40>(v2403)
  t314 = extract<39:32>(v2403)
  t315 = extract<31:24>(v2403)
  t316 = extract<23:16>(v2403)
  t317 = extract<15:8>(v2403)
  t318 = extract<63:56>(v2059)
  t319 = extract<55:48>(v2059)
  t320 = extract<47:40>(v2059)
  t321 = extract<39:32>(v2059)
  t322 = extract<31:24>(v2059)
  t323 = extract<23:16>(v2059)
  t324 = extract<15:8>(v2059)
  t325 = extract<63:56>(v2049)
  t326 = extract<55:48>(v2049)
  t327 = extract<47:40>(v2049)
  t328 = extract<39:32>(v2049)
  t329 = extract<31:24>(v2049)
  t330 = extract<23:16>(v2049)
  t331 = extract<15:8>(v2049)
  t332 = extract<63:56>(v3946)
  t333 = extract<55:48>(v3946)
  t334 = extract<47:40>(v3946)
  t335 = extract<39:32>(v3946)
  t336 = extract<31:24>(v3946)
  t337 = extract<23:16>(v3946)
  t338 = extract<15:8>(v3946)
  t339 = extract<63:56>(v3959)
  t340 = extract<55:48>(v3959)
  t341 = extract<47:40>(v3959)
  t342 = extract<39:32>(v3959)
  t343 = extract<31:24>(v3959)
  t344 = extract<23:16>(v3959)
  t345 = extract<15:8>(v3959)
  t346 = extract<63:56>(v3987)
  t347 = extract<55:48>(v3987)
  t348 = extract<47:40>(v3987)
  t349 = extract<39:32>(v3987)
  t350 = extract<31:24>(v3987)
  t351 = extract<23:16>(v3987)
  t352 = extract<15:8>(v3987)
  t353 = extract<63:56>(v4026)
  t354 = extract<55:48>(v4026)
  t355 = extract<47:40>(v4026)
  t356 = extract<39:32>(v4026)
  t357 = extract<31:24>(v4026)
  t358 = extract<23:16>(v4026)
  t359 = extract<15:8>(v4026)
  t360 = extract<63:56>(v4039)
  t361 = extract<55:48>(v4039)
  t362 = extract<47:40>(v4039)
  t363 = extract<39:32>(v4039)
  t364 = extract<31:24>(v4039)
  t365 = extract<23:16>(v4039)
  t366 = extract<15:8>(v4039)
  t367 = extract<63:56>(v4052)
  t368 = extract<55:48>(v4052)
  t369 = extract<47:40>(v4052)
  t370 = extract<39:32>(v4052)
  t371 = extract<31:24>(v4052)
  t372 = extract<23:16>(v4052)
  t373 = extract<15:8>(v4052)
  t374 = extract<63:56>(v3985)
  t375 = extract<55:48>(v3985)
  t376 = extract<47:40>(v3985)
  t377 = extract<39:32>(v3985)
  t378 = extract<31:24>(v3985)
  t379 = extract<23:16>(v3985)
  t380 = extract<15:8>(v3985)
  t381 = extract<63:56>(v5004)
  t382 = extract<55:48>(v5004)
  t383 = extract<47:40>(v5004)
  t384 = extract<39:32>(v5004)
  t385 = extract<31:24>(v5004)
  t386 = extract<23:16>(v5004)
  t387 = extract<15:8>(v5004)
  t388 = extract<63:56>(v5044)
  t389 = extract<55:48>(v5044)
  t390 = extract<47:40>(v5044)
  t391 = extract<39:32>(v5044)
  t392 = extract<31:24>(v5044)
  t393 = extract<23:16>(v5044)
  t394 = extract<15:8>(v5044)
  t395 = extract<63:56>(v4292)
  t396 = extract<55:48>(v4292)
  t397 = extract<47:40>(v4292)
  t398 = extract<39:32>(v4292)
  t399 = extract<31:24>(v4292)
  t400 = extract<23:16>(v4292)
  t401 = extract<15:8>(v4292)
  t402 = extract<63:56>(v5198)
  t403 = extract<55:48>(v5198)
  t404 = extract<47:40>(v5198)
  t405 = extract<39:32>(v5198)
  t406 = extract<31:24>(v5198)
  t407 = extract<23:16>(v5198)
  t408 = extract<15:8>(v5198)
  t409 = (((v5107 == 1) ? 0x1 : 0x0) & 0x1)
  t410 = zext<?>(v5258)
  t411 = (extract<31:0>(v5218) & v5259)
  t412 = extract<63:56>(v5263)
  t413 = extract<55:48>(v5263)
  t414 = extract<47:40>(v5263)
  t415 = extract<39:32>(v5263)
  t416 = extract<31:24>(v5262)
  t417 = extract<23:16>(v5262)
  t418 = extract<15:8>(v5262)
  t419 = extract<63:56>(v5292)
  t420 = extract<55:48>(v5292)
  t421 = extract<47:40>(v5292)
  t422 = extract<39:32>(v5292)
  t423 = extract<31:24>(v5292)
  t424 = extract<23:16>(v5292)
  t425 = extract<15:8>(v5292)
  t426 = extract<63:56>(v5795)
  t427 = extract<55:48>(v5795)
  t428 = extract<47:40>(v5795)
  t429 = extract<39:32>(v5795)
  t430 = extract<31:24>(v5795)
  t431 = extract<23:16>(v5795)
  t432 = extract<15:8>(v5795)
  t433 = (v6116 - v6123)
  t434 = (((v6054 == 1) ? 0x1 : 0x0) & 0x1)
  t435 = zext<?>(v6137)
  t436 = (extract<31:0>(v6135) & v6138)
  t437 = extract<63:56>(v6200)
  t438 = extract<55:48>(v6200)
  t439 = extract<47:40>(v6200)
  t440 = extract<39:32>(v6200)
  t441 = extract<31:24>(v6200)
  t442 = extract<23:16>(v6200)
  t443 = extract<15:8>(v6200)
  t444 = extract<63:56>(v6149)
  t445 = extract<55:48>(v6149)
  t446 = extract<47:40>(v6149)
  t447 = extract<39:32>(v6149)
  t448 = extract<31:24>(v6141)
  t449 = extract<23:16>(v6141)
  t450 = extract<15:8>(v6141)
  t451 = extract<63:56>(v6327)
  t452 = extract<55:48>(v6327)
  t453 = extract<47:40>(v6327)
  t454 = extract<39:32>(v6327)
  t455 = extract<31:24>(v6327)
  t456 = extract<23:16>(v6327)
  t457 = extract<15:8>(v6327)
  t458 = extract<63:56>(v6387)
  t459 = extract<55:48>(v6387)
  t460 = extract<47:40>(v6387)
  t461 = extract<39:32>(v6387)
  t462 = extract<31:24>(v6387)
  t463 = extract<23:16>(v6387)
  t464 = extract<15:8>(v6387)
  t465 = extract<63:56>(v6476)
  t466 = extract<55:48>(v6476)
  t467 = extract<47:40>(v6476)
  t468 = extract<39:32>(v6476)
  t469 = extract<31:24>(v6476)
  t470 = extract<23:16>(v6476)
  t471 = extract<15:8>(v6476)
  t472 = extract<63:56>(v6819)
  t473 = extract<55:48>(v6819)
  t474 = extract<47:40>(v6819)
  t475 = extract<39:32>(v6819)
  t476 = extract<31:24>(v6819)
  t477 = extract<23:16>(v6819)
  t478 = extract<15:8>(v6819)
  t479 = extract<63:56>(v7441)
  t480 = extract<55:48>(v7441)
  t481 = extract<47:40>(v7441)
  t482 = extract<39:32>(v7441)
  t483 = extract<31:24>(v7441)
  t484 = extract<23:16>(v7441)
  t485 = extract<15:8>(v7441)
  t486 = extract<63:56>(v7454)
  t487 = extract<55:48>(v7454)
  t488 = extract<47:40>(v7454)
  t489 = extract<39:32>(v7454)
  t490 = extract<31:24>(v7454)
  t491 = extract<23:16>(v7454)
  t492 = extract<15:8>(v7454)
  t493 = extract<63:56>(v6851)
  t494 = extract<55:48>(v6851)
  t495 = extract<47:40>(v6851)
  t496 = extract<39:32>(v6851)
  t497 = extract<31:24>(v6851)
  t498 = extract<23:16>(v6851)
  t499 = extract<15:8>(v6851)
  t500 = extract<63:56>(v7138)
  t501 = extract<55:48>(v7138)
  t502 = extract<47:40>(v7138)
  t503 = extract<39:32>(v7138)
  t504 = extract<31:24>(v7138)
  t505 = extract<23:16>(v7138)
  t506 = extract<15:8>(v7138)
  t507 = extract<63:56>(v7271)
  t508 = extract<55:48>(v7271)
  t509 = extract<47:40>(v7271)
  t510 = extract<39:32>(v7271)
  t511 = extract<31:24>(v7271)
  t512 = extract<23:16>(v7271)
  t513 = extract<15:8>(v7271)
  t514 = ((v7410 == 0) ? 0x1 : 0x0)
  t515 = zext<?>(v7535)
  t516 = extract<63:56>(v7569)
  t517 = extract<55:48>(v7569)
  t518 = extract<47:40>(v7569)
  t519 = extract<39:32>(v7569)
  t520 = extract<31:24>(v7569)
  t521 = extract<23:16>(v7569)
  t522 = extract<15:8>(v7569)
  t523 = extract<63:56>(v7735)
  t524 = extract<55:48>(v7735)
  t525 = extract<47:40>(v7735)
  t526 = extract<39:32>(v7735)
  t527 = extract<31:24>(v7735)
  t528 = extract<23:16>(v7735)
  t529 = extract<15:8>(v7735)
  t530 = extract<63:56>(v7926)
  t531 = extract<55:48>(v7926)
  t532 = extract<47:40>(v7926)
  t533 = extract<39:32>(v7926)
  t534 = extract<31:24>(v7926)
  t535 = extract<23:16>(v7926)
  t536 = extract<15:8>(v7926)
  t537 = extract<7:0>(v8190)
  t538 = (0x2 * extract<7:0>(v8190))
  t539 = (0x3 * extract<7:0>(v8190))
  t540 = (0x4 * extract<7:0>(v8190))
  t541 = (0x5 * extract<7:0>(v8190))
  t542 = (0x6 * extract<7:0>(v8190))
  t543 = (0x7 * extract<7:0>(v8190))
  t544 = (0x8 * extract<7:0>(v8190))
  t545 = (0x9 * extract<7:0>(v8190))
  t546 = (0xa * extract<7:0>(v8190))
  t547 = (0xb * extract<7:0>(v8190))
  t548 = (0xc * extract<7:0>(v8190))
  t549 = (0xd * extract<7:0>(v8190))
  t550 = (0xe * extract<7:0>(v8190))
  t551 = (0xf * extract<7:0>(v8190))
  t552 = (0x10 * extract<7:0>(v8190))
  t553 = (0x11 * extract<7:0>(v8190))
  t554 = (0x12 * extract<7:0>(v8190))
  t555 = (0x13 * extract<7:0>(v8190))
  t556 = (0x14 * extract<7:0>(v8190))
  t557 = (0x15 * extract<7:0>(v8190))
  t558 = (0x16 * extract<7:0>(v8190))
  t559 = (0x17 * extract<7:0>(v8190))
  t560 = (0x18 * extract<7:0>(v8190))
  t561 = (0x19 * extract<7:0>(v8190))
  t562 = (0x1a * extract<7:0>(v8190))
  t563 = (0x1b * extract<7:0>(v8190))
  t564 = (0x1c * extract<7:0>(v8190))
  t565 = (0x1d * extract<7:0>(v8190))
  t566 = (0x1e * extract<7:0>(v8190))
  t567 = (0x1f * extract<7:0>(v8190))
  t568 = (0x20 * extract<7:0>(v8190))
  t569 = (0x21 * extract<7:0>(v8190))
  t570 = (0x22 * extract<7:0>(v8190))
  t571 = (0x23 * extract<7:0>(v8190))
  t572 = (0x24 * extract<7:0>(v8190))
  t573 = (0x25 * extract<7:0>(v8190))
  t574 = (0x26 * extract<7:0>(v8190))
  t575 = (0x27 * extract<7:0>(v8190))
  t576 = (0x28 * extract<7:0>(v8190))
  t577 = (0x29 * extract<7:0>(v8190))
  t578 = (0x2a * extract<7:0>(v8190))
  t579 = (0x2b * extract<7:0>(v8190))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141dd44ca: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140dc4745: mov rbp, rsp
    rbp = v2770;

    // 0x140dc474f: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140dc475b: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x140dc4763: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140dc47a0: mov rdi, rcx
    rdi = v2846;

    // 0x140dc47a3: mov r14, rcx
    r14 = v2846;

    // 0x140dc47a6: xor rdi, rsi
    rdi = v2848;

    // 0x140dc47ad: mov rcx, rdi
    rcx = v2861;

    // 0x140dc47b4: mov r8, rdi
    r8 = v2861;

    // 0x140dc47c1: mov rbx, r8
    rbx = v2890;

    // 0x140dc47ce: mov r8, r14
    r8 = v2852;

    // 0x140dc47d1: xor r8, rdi
    r8 = v2899;

    // 0x140dc47d8: mov rcx, r8
    rcx = v2910;

    // 0x140dc47df: mov r9, r8
    r9 = v2910;

    // 0x140dc481b: mov r8, r14
    r8 = v2852;

    // 0x140dc481e: xor r8, rsi
    r8 = v2990;

    // 0x140dc4825: mov rcx, r8
    rcx = v3012;

    // 0x140dc482c: mov r9, r8
    r9 = v3012;

    // 0x140dc4860: or rcx, rdi
    rcx = v2970;

    // 0x140dc4871: mov r8, r14
    r8 = v2852;

    // 0x140dc4874: xor r8, rdi
    r8 = v3115;

    // 0x140dc487b: mov rcx, r8
    rcx = v3126;

    // 0x140dc4882: mov r9, r8
    r9 = v3126;

    // 0x140dc48ba: imul rdx, rcx
    rdx = v2838;

    // 0x140dc48be: mov rdi, rcx
    rdi = v3207;

    // 0x140dc48e9: mov r8, rsi
    r8 = v3262;

    // 0x140dc4914: mov r9, r15
    r9 = v2809;

    // 0x140dc491a: mov r15, rsi
    r15 = v3308;

    // 0x140dc4927: imul r15, r8
    r15 = v3318;

    // 0x140dc492b: imul rcx, rdi
    rcx = v3296;

    // 0x140dc4935: imul rsi, r8
    rsi = v3361;

    // 0x140dc4953: mov rbx, rdi
    rbx = v3409;

    // 0x140dc4967: mov r8, r11
    r8 = v2807;

    // 0x140dc4984: mov r9, rax
    r9 = v3472;

    // 0x140dc4987: mov rsi, r10
    rsi = v2805;

    // 0x140dc4998: mov rax, rsi
    rax = v3484;

    // 0x140dc499e: mov rcx, rax
    rcx = v3495;

    // 0x140dc49d1: mov r12, rax
    r12 = v3545;

    // 0x140dc49d9: imul r9, rbx
    r9 = v3480;

    // 0x140dc49ee: add r12, rcx
    r12 = v3500;

    // 0x140dc4a1e: mov rax, r12
    rax = v3603;

    // 0x140dc4a25: mov r8, r12
    r8 = v3603;

    // 0x140dc4a6b: mov rsi, r12
    rsi = v3603;

    // 0x140dc4ab3: mov r8, qword ptr [rbp - 0x80]
    r8 = v2673;

    // 0x140dc4ab7: mov r9, qword ptr [r8]
    r9 = v2710;

    // 0x140dc4ac1: mov r9, qword ptr [r8 + 8]
    r9 = v2048;

    // 0x140dc4ac9: mov r9, qword ptr [r8 + 0x30]
    r9 = v2050;

    // 0x140dc4ad4: mov r9, qword ptr [r8 + 0xc0]
    r9 = v2390;

    // 0x140dc4ae2: mov rbx, qword ptr [r8 + 0xe8]
    rbx = v2051;

    // 0x140dc4ae9: mov r10, qword ptr [r8 + 0x100]
    r10 = v2055;

    // 0x140dc4b13: mov r10, qword ptr [r8 + 0x150]
    r10 = v2403;

    // 0x140dc4b21: mov r10, qword ptr [r8 + 0x158]
    r10 = v2059;

    // 0x140dc4b2c: mov r10, qword ptr [r8 + 0x170]
    r10 = v2049;

    // 0x140dc4b3a: mov r8, qword ptr [rbp - 0x58]
    r8 = v3326;

    // 0x140dc4b94: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3409;

    // 0x140dc4b98: imul rcx, rdi
    rcx = v4173;

    // 0x140dc4ba9: mov r13, qword ptr [rbp - 0x10]
    r13 = v2807;

    // 0x140dc4bc5: imul rcx, rbx
    rcx = t1;

    // 0x140dc4bc9: add rcx, rbp
    rcx = t2;

    // 0x140dc4bcc: add rcx, -0x160
    rcx = t3;

    // 0x140dc4bd3: sub rcx, rax
    rcx = t4;

    // 0x140dc4be0: add rsi, rcx
    rsi = t5;

    // 0x140dc4be3: mov cl, byte ptr [rbp - 1]
    rcx = t6;

    // 0x140dc4be6: or cl, dil
    rcx = t7;

    // 0x140dc4bec: imul rsi, rcx
    rsi = v4267;

    // 0x140dc4bfa: imul r15, rbx
    r15 = t8;

    // 0x140dc4c08: mov r9, qword ptr [rbp - 0x70]
    r9 = v2805;

    // 0x140dc4c0c: mov r8, r9
    r8 = v4298;

    // 0x140dc4c0f: xor r8, rdi
    r8 = v4296;

    // 0x140dc4c16: mov rcx, r8
    rcx = v4309;

    // 0x140dc4c1d: mov r10, r8
    r10 = v4309;

    // 0x140dc4c27: add rax, r15
    rax = t9;

    // 0x140dc4c2a: add rax, rsi
    rax = t10;

    // 0x140dc4c3e: mov r8, r9
    r8 = v4298;

    // 0x140dc4c41: mov r14, r9
    r14 = v4298;

    // 0x140dc4c44: xor r8, rsi
    r8 = v4365;

    // 0x140dc4c4b: mov rcx, r8
    rcx = v4378;

    // 0x140dc4c52: mov rdi, r8
    rdi = v4378;

    // 0x140dc4c66: mov r11, r14
    r11 = v4369;

    // 0x140dc4c69: xor r11, r9
    r11 = v4407;

    // 0x140dc4c70: mov rcx, r11
    rcx = v4418;

    // 0x140dc4c77: mov rbx, r11
    rbx = v4418;

    // 0x140dc4cc4: mov r8, r14
    r8 = v4369;

    // 0x140dc4cc7: mov rbx, r14
    rbx = v4369;

    // 0x140dc4cca: xor rbx, r11
    rbx = v4522;

    // 0x140dc4cd1: mov rcx, rbx
    rcx = v4535;

    // 0x140dc4cd8: mov r14, rbx
    r14 = v4535;

    // 0x140dc4ce2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3373;

    // 0x140dc4ce6: mov r10, qword ptr [rbp - 0x48]
    r10 = v3579;

    // 0x140dc4d23: mov r11, r8
    r11 = v4524;

    // 0x140dc4d26: xor r11, r9
    r11 = v4642;

    // 0x140dc4d2d: mov rcx, r11
    rcx = v4653;

    // 0x140dc4d34: mov rbx, r11
    rbx = v4653;

    // 0x140dc4d73: mov r9, qword ptr [rbp - 0x40]
    r9 = v2852;

    // 0x140dc4d77: xor r9, rdi
    r9 = v4739;

    // 0x140dc4d7e: mov rcx, r9
    rcx = v4750;

    // 0x140dc4d85: mov rbx, r9
    rbx = v4750;

    // 0x140dc4db4: sub rbx, rsi
    rbx = v4812;

    // 0x140dc4dc4: imul r10, qword ptr [rbp - 0x78]
    r10 = v4833;

    // 0x140dc4dc9: add r10, rsi
    r10 = v4841;

    // 0x140dc4dd6: mov rax, r15
    rax = v4292;

    // 0x140dc4dd9: xor rax, rsi
    rax = t11;

    // 0x140dc4ddc: imul rax, rsi
    rax = t12;

    // 0x140dc4de0: mov rcx, rax
    rcx = v4864;

    // 0x140dc4de3: shr rcx, 0x3c
    rcx = t13;

    // 0x140dc4de7: mov rdx, rax
    rdx = v4864;

    // 0x140dc4dea: shr rdx, 0x20
    rdx = t14;

    // 0x140dc4dee: shr rdx, cl
    rdx = t15;

    // 0x140dc4df1: xor rdx, rax
    rdx = t16;

    // 0x140dc4dfe: mov rbx, r15
    rbx = v4292;

    // 0x140dc4e01: xor rbx, rdi
    rbx = t17;

    // 0x140dc4e04: imul rbx, rdi
    rbx = t18;

    // 0x140dc4e08: mov rcx, rbx
    rcx = v4911;

    // 0x140dc4e0b: shr rcx, 0x3c
    rcx = t19;

    // 0x140dc4e0f: mov rax, rbx
    rax = v4911;

    // 0x140dc4e12: shr rax, 0x20
    rax = t20;

    // 0x140dc4e16: shr rax, cl
    rax = t21;

    // 0x140dc4e19: imul rdx, rsi
    rdx = t22;

    // 0x140dc4e1d: xor rax, rbx
    rax = t23;

    // 0x140dc4e20: imul rax, rdi
    rax = t24;

    // 0x140dc4e24: xor rdx, rax
    rdx = t25;

    // 0x140dc4e31: mov rdi, r15
    rdi = v4292;

    // 0x140dc4e34: xor rdi, rsi
    rdi = t26;

    // 0x140dc4e37: imul rdi, rsi
    rdi = t27;

    // 0x140dc4e3b: mov rcx, rdi
    rcx = v4973;

    // 0x140dc4e3e: shr rcx, 0x3c
    rcx = t28;

    // 0x140dc4e42: mov rbx, rdi
    rbx = v4973;

    // 0x140dc4e45: shr rbx, 0x20
    rbx = t29;

    // 0x140dc4e49: shr rbx, cl
    rbx = t30;

    // 0x140dc4e56: xor rcx, rdx
    rcx = t31;

    // 0x140dc4e59: mov rdx, rcx
    rdx = v5004;

    // 0x140dc4e63: xor rbx, rdi
    rbx = t32;

    // 0x140dc4e66: imul rbx, rsi
    rbx = t33;

    // 0x140dc4e6a: xor rbx, rax
    rbx = t34;

    // 0x140dc4e77: xor rsi, rbx
    rsi = t35;

    // 0x140dc4e81: mov r8, qword ptr [rbp - 0x38]
    r8 = v3262;

    // 0x140dc4e9f: imul r11, rcx
    r11 = v5075;

    // 0x140dc4ea3: mov rcx, rdx
    rcx = v5011;

    // 0x140dc4ea6: or rcx, rsi
    rcx = t36;

    // 0x140dc4ea9: sete dl
    rdx = t37;

    // 0x140dc4eb6: mov rdi, r15
    rdi = v4292;

    // 0x140dc4ec0: xor rdi, rsi
    rdi = t38;

    // 0x140dc4ec3: imul rdi, rsi
    rdi = t39;

    // 0x140dc4ec7: mov rcx, rdi
    rcx = v5133;

    // 0x140dc4eca: shr rcx, 0x3c
    rcx = t40;

    // 0x140dc4ece: mov rbx, rdi
    rbx = v5133;

    // 0x140dc4ed1: shr rbx, 0x20
    rbx = t41;

    // 0x140dc4ed5: shr rbx, cl
    rbx = t42;

    // 0x140dc4ed8: xor rbx, rdi
    rbx = t43;

    // 0x140dc4edb: imul rbx, rsi
    rbx = t44;

    // 0x140dc4edf: and dl, r8b
    rdx = t45;

    // 0x140dc4ee2: mov r13, r8
    r13 = v5062;

    // 0x140dc4ee5: xor rbx, rax
    rbx = t46;

    // 0x140dc4ef4: xor rsi, rbx
    rsi = t47;

    // 0x140dc4efe: sete cl
    rcx = t48;

    // 0x140dc4f01: mov r8, rcx
    r8 = v5216;

    // 0x140dc4f0e: xor r15, rsi
    r15 = t49;

    // 0x140dc4f11: imul r15, rsi
    r15 = t50;

    // 0x140dc4f15: mov rcx, r15
    rcx = v5229;

    // 0x140dc4f18: shr rcx, 0x3c
    rcx = t51;

    // 0x140dc4f1c: mov r9, r15
    r9 = v5229;

    // 0x140dc4f1f: shr r9, 0x20
    r9 = t52;

    // 0x140dc4f23: shr r9, cl
    r9 = t53;

    // 0x140dc4f26: movzx ecx, dl
    rcx = t54;

    // 0x140dc4f29: and r8d, ecx
    r8 = t55;

    // 0x140dc4f30: xor r9, r15
    r9 = t56;

    // 0x140dc4f33: imul r9, rsi
    r9 = t57;

    // 0x140dc4f37: xor r9, rax
    r9 = t58;

    // 0x140dc4f41: mov rax, r9
    rax = v5292;

    // 0x140dc4f44: sub rax, r10
    rax = t59;

    // 0x140dc4f47: sub rax, r11
    rax = t60;

    // 0x140dc4f54: mov rdi, r14
    rdi = v4781;

    // 0x140dc4f57: mov rbx, r14
    rbx = v4781;

    // 0x140dc4f5a: xor rbx, rsi
    rbx = v5328;

    // 0x140dc4f61: mov rcx, rbx
    rcx = v5341;

    // 0x140dc4f68: mov rdx, rbx
    rdx = v5341;

    // 0x140dc4f7c: add r14, rax
    r14 = t61;

    // 0x140dc4f90: mov rbx, rdi
    rbx = v5330;

    // 0x140dc4f93: xor rbx, rsi
    rbx = v5391;

    // 0x140dc4f9a: mov rcx, rbx
    rcx = v5402;

    // 0x140dc4fa1: mov rax, rbx
    rax = v5402;

    // 0x140dc4fbf: mov rbx, rdi
    rbx = v5330;

    // 0x140dc4fc2: xor rbx, rsi
    rbx = v5449;

    // 0x140dc4fc9: mov rcx, rbx
    rcx = v5460;

    // 0x140dc4fd0: mov r15, rbx
    r15 = v5460;

    // 0x140dc500c: imul r14, r8
    r14 = t62;

    // 0x140dc5010: or rcx, rdx
    rcx = v5529;

    // 0x140dc5023: mov rbx, rdi
    rbx = v5330;

    // 0x140dc5026: mov r8, rdi
    r8 = v5330;

    // 0x140dc5030: xor rbx, rsi
    rbx = v5567;

    // 0x140dc5037: mov rcx, rbx
    rcx = v5591;

    // 0x140dc503e: mov r15, rbx
    r15 = v5591;

    // 0x140dc5074: mov rdi, rsi
    rdi = v5664;

    // 0x140dc5085: mov rsi, r8
    rsi = v5571;

    // 0x140dc5088: xor rsi, rdx
    rsi = v5684;

    // 0x140dc508f: mov rcx, rsi
    rcx = v5695;

    // 0x140dc5096: mov r8, rsi
    r8 = v5695;

    // 0x140dc50b1: mov rax, r8
    rax = v5735;

    // 0x140dc50b7: mov rbx, r11
    rbx = v5096;

    // 0x140dc50bd: sub rax, r14
    rax = t63;

    // 0x140dc50ca: add r9, rax
    r9 = t64;

    // 0x140dc50cd: imul r9, rdi
    r9 = v5783;

    // 0x140dc50d1: lea rax, [r11 + r14]
    rax = t65;

    // 0x140dc50dc: add rax, r10
    rax = t66;

    // 0x140dc50df: add rax, r9
    rax = t67;

    // 0x140dc50ec: sub r11, rax
    r11 = t68;

    // 0x140dc50f9: mov r8, qword ptr [rbp - 0x68]
    r8 = v4039;

    // 0x140dc50fd: mov r13, r8
    r13 = v5836;

    // 0x140dc5100: xor r13, r15
    r13 = t69;

    // 0x140dc5103: imul r13, r15
    r13 = t70;

    // 0x140dc5107: mov rcx, r13
    rcx = v5847;

    // 0x140dc510a: shr rcx, 0x3c
    rcx = t71;

    // 0x140dc510e: mov rdx, r13
    rdx = v5847;

    // 0x140dc5111: shr rdx, 0x20
    rdx = t72;

    // 0x140dc5115: shr rdx, cl
    rdx = t73;

    // 0x140dc5118: xor rdx, r13
    rdx = t74;

    // 0x140dc5125: mov rax, r8
    rax = v5836;

    // 0x140dc5128: xor rax, rdi
    rax = t75;

    // 0x140dc512b: imul rax, rdi
    rax = t76;

    // 0x140dc512f: mov rcx, rax
    rcx = v5894;

    // 0x140dc5132: shr rcx, 0x3c
    rcx = t77;

    // 0x140dc5136: mov r13, rax
    r13 = v5894;

    // 0x140dc5139: shr r13, 0x20
    r13 = t78;

    // 0x140dc513d: shr r13, cl
    r13 = t79;

    // 0x140dc5140: imul rdx, r15
    rdx = t80;

    // 0x140dc5144: xor r13, rax
    r13 = t81;

    // 0x140dc5147: imul r13, rdi
    r13 = t82;

    // 0x140dc514b: xor r13, rdx
    r13 = t83;

    // 0x140dc5158: mov rsi, r8
    rsi = v5836;

    // 0x140dc515b: xor rsi, rax
    rsi = t84;

    // 0x140dc515e: imul rsi, rax
    rsi = t85;

    // 0x140dc5162: mov rcx, rsi
    rcx = v5956;

    // 0x140dc5165: shr rcx, 0x3c
    rcx = t86;

    // 0x140dc5169: mov r15, rsi
    r15 = v5956;

    // 0x140dc516c: shr r15, 0x20
    r15 = t87;

    // 0x140dc5170: shr r15, cl
    r15 = t88;

    // 0x140dc517d: xor rcx, r13
    rcx = t89;

    // 0x140dc5180: xor r15, rsi
    r15 = t90;

    // 0x140dc5183: imul r15, rax
    r15 = t91;

    // 0x140dc5187: xor r15, rdx
    r15 = t92;

    // 0x140dc5194: xor rax, r15
    rax = t93;

    // 0x140dc5197: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2807;

    // 0x140dc519b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3409;

    // 0x140dc51aa: imul r11, rsi
    r11 = v5826;

    // 0x140dc51ae: or rax, rcx
    rax = t94;

    // 0x140dc51b1: sete al
    rax = t95;

    // 0x140dc51be: mov r13, r8
    r13 = v5836;

    // 0x140dc51c1: xor r13, rsi
    r13 = t96;

    // 0x140dc51c4: imul r13, rsi
    r13 = t97;

    // 0x140dc51c8: mov rcx, r13
    rcx = v6069;

    // 0x140dc51cb: shr rcx, 0x3c
    rcx = t98;

    // 0x140dc51cf: mov r15, r13
    r15 = v6069;

    // 0x140dc51d2: shr r15, 0x20
    r15 = t99;

    // 0x140dc51d6: shr r15, cl
    r15 = t100;

    // 0x140dc51d9: and al, dil
    rax = t101;

    // 0x140dc51dc: xor r15, r13
    r15 = t102;

    // 0x140dc51df: imul r15, rsi
    r15 = t103;

    // 0x140dc51e3: xor r15, rdx
    r15 = t104;

    // 0x140dc51f8: sete cl
    rcx = t105;

    // 0x140dc51fb: movzx eax, al
    rax = t106;

    // 0x140dc51fe: and ecx, eax
    rcx = t107;

    // 0x140dc5200: mov r15, rcx
    r15 = v6142;

    // 0x140dc520d: xor r8, rax
    r8 = t108;

    // 0x140dc5210: imul r8, rax
    r8 = t109;

    // 0x140dc5214: mov rcx, r8
    rcx = v6160;

    // 0x140dc5217: shr rcx, 0x3c
    rcx = t110;

    // 0x140dc521b: mov rdi, r8
    rdi = v6160;

    // 0x140dc521e: shr rdi, 0x20
    rdi = t111;

    // 0x140dc5222: shr rdi, cl
    rdi = t112;

    // 0x140dc5225: xor rdi, r8
    rdi = t113;

    // 0x140dc5228: imul rdi, rax
    rdi = t114;

    // 0x140dc522c: xor rdi, rdx
    rdi = t115;

    // 0x140dc5236: mov rax, rdi
    rax = v6200;

    // 0x140dc5239: sub rax, r10
    rax = t116;

    // 0x140dc523c: sub rax, rbx
    rax = t117;

    // 0x140dc523f: sub rax, r14
    rax = t118;

    // 0x140dc5242: sub rax, r9
    rax = t119;

    // 0x140dc5245: sub rax, r11
    rax = t120;

    // 0x140dc5252: add rcx, rax
    rcx = t121;

    // 0x140dc525c: add r10, qword ptr [rbp - 0x90]
    r10 = t122;

    // 0x140dc5263: add r10, r9
    r10 = t123;

    // 0x140dc5266: add r10, r11
    r10 = t124;

    // 0x140dc526d: imul rcx, r15
    rcx = t125;

    // 0x140dc527b: add r10, rax
    r10 = t126;

    // 0x140dc527e: add r10, rcx
    r10 = t127;

    // 0x140dc5285: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3086;

    // 0x140dc528c: or rdx, qword ptr [rbp - 0x20]
    rdx = v5083;

    // 0x140dc5290: or rdx, qword ptr [rbp - 0x120]
    rdx = v6348;

    // 0x140dc5297: or rdx, qword ptr [rbp - 0x50]
    rdx = v6355;

    // 0x140dc529b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3946;

    // 0x140dc529f: mov rax, qword ptr [rbp - 0xd8]
    rax = v4067;

    // 0x140dc52a6: sub rcx, rax
    rcx = v6369;

    // 0x140dc52a9: mov r13, qword ptr [rbp - 0x38]
    r13 = v5664;

    // 0x140dc52ad: mov rsi, r13
    rsi = v6381;

    // 0x140dc52b0: mov r14, qword ptr [rbp - 0x40]
    r14 = v5263;

    // 0x140dc52b4: or rsi, r14
    rsi = t128;

    // 0x140dc52bb: or rdx, rsi
    rdx = t129;

    // 0x140dc52be: imul rdx, rcx
    rdx = t130;

    // 0x140dc52c2: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3987;

    // 0x140dc52c9: sub rsi, rax
    rsi = v6416;

    // 0x140dc52cc: add rax, rdx
    rax = v6412;

    // 0x140dc52cf: sub rsi, rdx
    rsi = t131;

    // 0x140dc52d2: sub rcx, rdx
    rcx = t132;

    // 0x140dc52d5: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6032;

    // 0x140dc52d9: imul rsi, rbx
    rsi = v6434;

    // 0x140dc52dd: add rax, rsi
    rax = t133;

    // 0x140dc52e0: sub rcx, rsi
    rcx = t134;

    // 0x140dc52e3: imul rcx, r15
    rcx = t135;

    // 0x140dc52e7: add rcx, rax
    rcx = t136;

    // 0x140dc52f8: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4292;

    // 0x140dc52ff: mov rdx, rdi
    rdx = v6497;

    // 0x140dc5302: xor rdx, rax
    rdx = t137;

    // 0x140dc5305: imul rdx, rax
    rdx = t138;

    // 0x140dc5309: mov rcx, rdx
    rcx = v6508;

    // 0x140dc530c: shr rcx, 0x3c
    rcx = t139;

    // 0x140dc5310: mov rsi, rdx
    rsi = v6508;

    // 0x140dc5313: shr rsi, 0x20
    rsi = t140;

    // 0x140dc5317: shr rsi, cl
    rsi = t141;

    // 0x140dc531a: xor rsi, rdx
    rsi = t142;

    // 0x140dc531d: imul rsi, rax
    rsi = t143;

    // 0x140dc532b: mov rdx, rdi
    rdx = v6497;

    // 0x140dc532e: xor rdx, rax
    rdx = t144;

    // 0x140dc5331: imul rdx, rax
    rdx = t145;

    // 0x140dc5335: mov rcx, rdx
    rcx = v6559;

    // 0x140dc5338: mov rdi, rdx
    rdi = v6559;

    // 0x140dc533b: shr rcx, 0x3c
    rcx = t146;

    // 0x140dc533f: shr rdx, 0x20
    rdx = t147;

    // 0x140dc5343: shr rdx, cl
    rdx = t148;

    // 0x140dc5346: xor rdx, rdi
    rdx = t149;

    // 0x140dc5349: imul rdx, rax
    rdx = t150;

    // 0x140dc534d: xor rdx, rsi
    rdx = t151;

    // 0x140dc535a: xor r10, rdx
    r10 = t152;

    // 0x140dc5367: imul r10, rax
    r10 = t153;

    // 0x140dc536b: mov r11, qword ptr [rbp - 0x108]
    r11 = v3959;

    // 0x140dc5372: sub r10, r11
    r10 = t154;

    // 0x140dc537f: mov r15, qword ptr [rbp - 0x98]
    r15 = v5330;

    // 0x140dc5386: mov r9, r15
    r9 = v6633;

    // 0x140dc5389: xor r9, r8
    r9 = v6631;

    // 0x140dc5390: mov rcx, r9
    rcx = v6644;

    // 0x140dc5397: mov rdi, r9
    rdi = v6644;

    // 0x140dc53ab: add rsi, r10
    rsi = t155;

    // 0x140dc53bf: mov r10, r15
    r10 = v6633;

    // 0x140dc53c2: xor r10, r8
    r10 = v6694;

    // 0x140dc53c9: mov rcx, r10
    rcx = v6705;

    // 0x140dc53d0: mov r9, r10
    r9 = v6705;

    // 0x140dc53f5: imul rsi, r14
    rsi = t156;

    // 0x140dc53f9: mov rax, r11
    rax = v6621;

    // 0x140dc53fc: add rax, rsi
    rax = t157;

    // 0x140dc53ff: sub rdi, rax
    rdi = t158;

    // 0x140dc540c: add rcx, rdi
    rcx = t159;

    // 0x140dc540f: imul rcx, r13
    rcx = v6789;

    // 0x140dc5413: add rax, rcx
    rax = t160;

    // 0x140dc5416: add rcx, rsi
    rcx = t161;

    // 0x140dc5419: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6149;

    // 0x140dc541d: or rsi, rbx
    rsi = t162;

    // 0x140dc5424: mov r15, rbx
    r15 = v6450;

    // 0x140dc5427: neg rcx
    rcx = t163;

    // 0x140dc542a: imul rcx, rsi
    rcx = t164;

    // 0x140dc542e: add rcx, rax
    rcx = t165;

    // 0x140dc5431: mov rax, qword ptr [rbp - 0xd0]
    rax = v4613;

    // 0x140dc543f: or r12, rax
    r12 = v4520;

    // 0x140dc5450: mov r10, qword ptr [rbp - 0x110]
    r10 = v3985;

    // 0x140dc5457: imul r9, r10
    r9 = t166;

    // 0x140dc545b: mov rdi, r12
    rdi = v6868;

    // 0x140dc545e: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3207;

    // 0x140dc5465: imul rdi, r10
    rdi = v6879;

    // 0x140dc5473: mov rsi, rdi
    rsi = v6896;

    // 0x140dc5476: imul rsi, r11
    rsi = t167;

    // 0x140dc547a: add rsi, r9
    rsi = t168;

    // 0x140dc547d: imul rdi, r8
    rdi = t169;

    // 0x140dc548b: xor r8, rdx
    r8 = t170;

    // 0x140dc5498: imul rdx, r8
    rdx = t171;

    // 0x140dc549c: mov r8, r10
    r8 = v6879;

    // 0x140dc549f: imul r10, r11
    r10 = t172;

    // 0x140dc54a6: imul r11, r8
    r11 = t173;

    // 0x140dc54aa: mov r9, r8
    r9 = v6935;

    // 0x140dc54ad: add rdx, r11
    rdx = t174;

    // 0x140dc54ba: add r11, rdx
    r11 = t175;

    // 0x140dc54bd: add r10, rdi
    r10 = t176;

    // 0x140dc54ca: add rdx, r10
    rdx = t177;

    // 0x140dc54cd: mov rax, qword ptr [rbp - 0x20]
    rax = v5083;

    // 0x140dc54d1: imul rdx, rax
    rdx = v6982;

    // 0x140dc54d5: sub rdi, rdx
    rdi = t178;

    // 0x140dc54d8: add r11, rdi
    r11 = t179;

    // 0x140dc54db: imul r11, r14
    r11 = t180;

    // 0x140dc54df: add rdx, r11
    rdx = t181;

    // 0x140dc54e2: add rsi, rdx
    rsi = t182;

    // 0x140dc54e5: sub r10, rdx
    r10 = t183;

    // 0x140dc54f2: imul r8, r9
    r8 = t184;

    // 0x140dc5500: imul rdx, r9
    rdx = t185;

    // 0x140dc5504: add r8, rdi
    r8 = t186;

    // 0x140dc5507: add rdx, rdi
    rdx = t187;

    // 0x140dc550a: sub r8, r11
    r8 = t188;

    // 0x140dc550d: sub rdx, r11
    rdx = t189;

    // 0x140dc5510: imul r8, r13
    r8 = v7068;

    // 0x140dc5514: add rsi, r8
    rsi = t190;

    // 0x140dc5517: sub r10, r8
    r10 = t191;

    // 0x140dc551a: sub rdx, r8
    rdx = t192;

    // 0x140dc551d: imul r10, r15
    r10 = v7096;

    // 0x140dc5521: add rsi, r10
    rsi = t193;

    // 0x140dc5524: sub rdx, r10
    rdx = t194;

    // 0x140dc5527: mov r13, qword ptr [rbp - 0x28]
    r13 = v6149;

    // 0x140dc552b: imul rdx, r13
    rdx = t195;

    // 0x140dc552f: add rdx, rsi
    rdx = t196;

    // 0x140dc5540: mov r9, qword ptr [rbp - 0x70]
    r9 = v2805;

    // 0x140dc5548: mov rdi, r12
    rdi = v6868;

    // 0x140dc554e: mov r14, rax
    r14 = v6990;

    // 0x140dc5551: mov r11, rbx
    r11 = v6887;

    // 0x140dc5557: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6387;

    // 0x140dc555b: or rdi, rbx
    rdi = t197;

    // 0x140dc5562: mov rax, r9
    rax = v7150;

    // 0x140dc5577: add r10, r8
    r10 = v7152;

    // 0x140dc5582: add r9, qword ptr [rbp - 0x130]
    r9 = v4137;

    // 0x140dc5597: add r9, rdi
    r9 = v7215;

    // 0x140dc559a: add rsi, rdi
    rsi = v7207;

    // 0x140dc559d: mov rdi, r15
    rdi = v6837;

    // 0x140dc55a0: imul r9, r15
    r9 = v7229;

    // 0x140dc55a4: add r10, r9
    r10 = v7247;

    // 0x140dc55aa: imul rsi, r13
    rsi = t198;

    // 0x140dc55ae: add rsi, r10
    rsi = t199;

    // 0x140dc55ba: mov r14, r11
    r14 = v7167;

    // 0x140dc55bd: or r12, rbx
    r12 = t200;

    // 0x140dc55c0: mov r8, r12
    r8 = v7302;

    // 0x140dc55c3: or r8, r13
    r8 = t201;

    // 0x140dc55d0: imul r9, r8
    r9 = t202;

    // 0x140dc55de: add r10, r9
    r10 = t203;

    // 0x140dc55f7: mov rax, qword ptr [rbp - 0x140]
    rax = v4013;

    // 0x140dc5614: add r11, r9
    r11 = v7344;

    // 0x140dc5629: add r12, r9
    r12 = v7368;

    // 0x140dc5630: add r12, r11
    r12 = v7358;

    // 0x140dc5633: mov rax, qword ptr [rbp - 0xe0]
    rax = v5198;

    // 0x140dc563a: or rax, qword ptr [rbp - 0xf8]
    rax = t204;

    // 0x140dc5641: or rax, qword ptr [rbp - 0x100]
    rax = t205;

    // 0x140dc5648: setne r8b
    r8 = t206;

    // 0x140dc564c: mov rax, qword ptr [rbp - 0xb0]
    rax = v5640;

    // 0x140dc5653: or rax, qword ptr [rbp - 0xb8]
    rax = v5529;

    // 0x140dc565e: or r8b, r11b
    r8 = t206;

    // 0x140dc5661: or rax, qword ptr [rbp - 0xc0]
    rax = v5491;

    // 0x140dc5668: mov r9, qword ptr [rbp - 0x80]
    r9 = v2673;

    // 0x140dc566c: mov rax, qword ptr [rbp - 0x18]
    rax = v6327;

    // 0x140dc5673: mov rax, qword ptr [rbp - 0x60]
    rax = v6476;

    // 0x140dc569b: mov r12, r9
    r12 = v7439;

    // 0x140dc569e: setne cl
    rcx = t207;

    // 0x140dc56a1: or cl, r11b
    rcx = t207;

    // 0x140dc56a7: movzx edx, r8b
    rdx = t208;

    // 0x140dc56ad: or rdx, qword ptr [rbp - 0x50]
    rdx = v6819;

    // 0x140dc56bb: imul rax, rdx
    rax = t209;

    // 0x140dc56c9: add rcx, rax
    rcx = t210;

    // 0x140dc56cc: imul rcx, qword ptr [rbp - 0x148]
    rcx = t211;

    // 0x140dc56e5: mov r10, qword ptr [rbp - 0x88]
    r10 = v3933;

    // 0x140dc56f3: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4783;

    // 0x140dc5717: mov r11, qword ptr [rbp - 0x150]
    r11 = v4052;

    // 0x140dc573e: add r8, r11
    r8 = v7622;

    // 0x140dc5741: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4039;

    // 0x140dc5745: sub rsi, r11
    rsi = t212;

    // 0x140dc5748: add rsi, r9
    rsi = v7650;

    // 0x140dc574b: mov rbx, r14
    rbx = v7300;

    // 0x140dc574e: imul rsi, r14
    rsi = v7658;

    // 0x140dc5752: add r8, rsi
    r8 = t213;

    // 0x140dc5755: sub r9, rsi
    r9 = t214;

    // 0x140dc5762: imul rsi, r11
    rsi = t215;

    // 0x140dc5766: mov r15, qword ptr [rbp - 0x10]
    r15 = v6387;

    // 0x140dc576a: or rdi, r15
    rdi = t216;

    // 0x140dc576d: imul rdi, r9
    rdi = t217;

    // 0x140dc5771: add rsi, r9
    rsi = t218;

    // 0x140dc5774: add r8, rdi
    r8 = t219;

    // 0x140dc5777: sub rsi, rdi
    rsi = t220;

    // 0x140dc577a: imul rsi, r13
    rsi = t221;

    // 0x140dc577e: add rsi, r8
    rsi = t222;

    // 0x140dc5793: add rsi, qword ptr [rbp - 0x118]
    rsi = t223;

    // 0x140dc57a4: mov r8, r10
    r8 = v7586;

    // 0x140dc57aa: sub r8, rax
    r8 = v7766;

    // 0x140dc57ba: mov r14, qword ptr [rbp - 0x20]
    r14 = v5083;

    // 0x140dc57be: imul r9, r14
    r9 = v7786;

    // 0x140dc57c5: add rsi, r8
    rsi = t224;

    // 0x140dc57c8: imul rsi, qword ptr [rbp - 0x40]
    rsi = t225;

    // 0x140dc57cd: mov r10, qword ptr [rbp - 0xf0]
    r10 = v5735;

    // 0x140dc57d7: sub r10, rsi
    r10 = t226;

    // 0x140dc57da: mov r11, r10
    r11 = v7830;

    // 0x140dc57e7: add r10, r11
    r10 = t227;

    // 0x140dc57ea: imul r10, qword ptr [rbp - 0x38]
    r10 = v7842;

    // 0x140dc57ef: add r8, qword ptr [rbp - 0xa8]
    r8 = t228;

    // 0x140dc57f6: sub r8, rsi
    r8 = t229;

    // 0x140dc57f9: sub r8, r10
    r8 = t230;

    // 0x140dc5806: add r11, r8
    r11 = t231;

    // 0x140dc5809: add r9, rax
    r9 = v7796;

    // 0x140dc580c: add r9, rsi
    r9 = t232;

    // 0x140dc580f: add r9, r10
    r9 = t233;

    // 0x140dc581c: add rax, r9
    rax = t234;

    // 0x140dc581f: imul r11, r13
    r11 = t235;

    // 0x140dc5823: add rax, r11
    rax = t236;

    // 0x140dc5840: add rax, rdx
    rax = v7956;

    // 0x140dc5843: imul rax, rbx
    rax = v7958;

    // 0x140dc585e: imul rsi, r14
    rsi = v7988;

    // 0x140dc5872: imul rdi, r15
    rdi = t237;

    // 0x140dc5876: sub rdx, rdi
    rdx = t238;

    // 0x140dc5883: add r8, rdx
    r8 = t239;

    // 0x140dc5886: imul r8, qword ptr [rbp - 0x30]
    r8 = v8032;

    // 0x140dc588b: sub rdx, r8
    rdx = t240;

    // 0x140dc5898: add r9, rdx
    r9 = t241;

    // 0x140dc589b: imul r9, r13
    r9 = t242;

    // 0x140dc589f: add rcx, qword ptr [rbp - 0x158]
    rcx = v3972;

    // 0x140dc58ac: add rcx, rdi
    rcx = t243;

    // 0x140dc58af: add rcx, r8
    rcx = t244;

    // 0x140dc58b2: add rcx, r9
    rcx = t245;

    // 0x140dc58bf: add rax, rcx
    rax = t246;

    // 0x140dc58c2: add rax, qword ptr [rbp - 0x18]
    rax = t247;

    // 0x140dc58cd: pop rbp
    rbp = v2057;

    // 0x14040b9f4: mov rsp, r12
    rsp = v7522;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7454;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6851;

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
    r9 = v7138;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7271;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7334;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7388;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7569;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7735;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040ba04: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t248;
    *(uint8_t*)0x7fff001fee4e = t249;
    *(uint8_t*)0x7fff001fee4d = t250;
    *(uint8_t*)0x7fff001fee4c = t251;
    *(uint8_t*)0x7fff001fee4b = t252;
    *(uint8_t*)0x7fff001fee4a = t253;
    *(uint8_t*)0x7fff001fee49 = t254;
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
    *(uint8_t*)0x7fff001fee77 = t255;
    *(uint8_t*)0x7fff001fee76 = t256;
    *(uint8_t*)0x7fff001fee75 = t257;
    *(uint8_t*)0x7fff001fee74 = t258;
    *(uint8_t*)0x7fff001fee73 = t259;
    *(uint8_t*)0x7fff001fee72 = t260;
    *(uint8_t*)0x7fff001fee71 = t261;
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
    *(uint8_t*)0x7fff001fee97 = t262;
    *(uint8_t*)0x7fff001fee96 = t263;
    *(uint8_t*)0x7fff001fee95 = t264;
    *(uint8_t*)0x7fff001fee94 = t265;
    *(uint8_t*)0x7fff001fee93 = t266;
    *(uint8_t*)0x7fff001fee92 = t267;
    *(uint8_t*)0x7fff001fee91 = t268;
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
    *(uint8_t*)0x7fff001feecf = t269;
    *(uint8_t*)0x7fff001feece = t270;
    *(uint8_t*)0x7fff001feecd = t271;
    *(uint8_t*)0x7fff001feecc = t272;
    *(uint8_t*)0x7fff001feecb = t273;
    *(uint8_t*)0x7fff001feeca = t274;
    *(uint8_t*)0x7fff001feec9 = t275;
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
    *(uint8_t*)0x7fff001fee27 = t276;
    *(uint8_t*)0x7fff001fee26 = t277;
    *(uint8_t*)0x7fff001fee25 = t278;
    *(uint8_t*)0x7fff001fee24 = t279;
    *(uint8_t*)0x7fff001fee23 = t280;
    *(uint8_t*)0x7fff001fee22 = t281;
    *(uint8_t*)0x7fff001fee21 = t282;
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
    *(uint8_t*)0x7fff001fef2f = t283;
    *(uint8_t*)0x7fff001fef2e = t284;
    *(uint8_t*)0x7fff001fef2d = t285;
    *(uint8_t*)0x7fff001fef2c = t286;
    *(uint8_t*)0x7fff001fef2b = t287;
    *(uint8_t*)0x7fff001fef2a = t288;
    *(uint8_t*)0x7fff001fef29 = t289;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t290;
    *(uint8_t*)0x7fff001fef3e = t291;
    *(uint8_t*)0x7fff001fef3d = t292;
    *(uint8_t*)0x7fff001fef3c = t293;
    *(uint8_t*)0x7fff001fef3b = t294;
    *(uint8_t*)0x7fff001fef3a = t295;
    *(uint8_t*)0x7fff001fef39 = t296;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t297;
    *(uint8_t*)0x7fff001fef46 = t298;
    *(uint8_t*)0x7fff001fef45 = t299;
    *(uint8_t*)0x7fff001fef44 = t300;
    *(uint8_t*)0x7fff001fef43 = t301;
    *(uint8_t*)0x7fff001fef42 = t302;
    *(uint8_t*)0x7fff001fef41 = t303;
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
    *(uint8_t*)0x7fff001fef67 = t304;
    *(uint8_t*)0x7fff001fef66 = t305;
    *(uint8_t*)0x7fff001fef65 = t306;
    *(uint8_t*)0x7fff001fef64 = t307;
    *(uint8_t*)0x7fff001fef63 = t308;
    *(uint8_t*)0x7fff001fef62 = t309;
    *(uint8_t*)0x7fff001fef61 = t310;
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
    *(uint8_t*)0x7fff001fef97 = t311;
    *(uint8_t*)0x7fff001fef96 = t312;
    *(uint8_t*)0x7fff001fef95 = t313;
    *(uint8_t*)0x7fff001fef94 = t314;
    *(uint8_t*)0x7fff001fef93 = t315;
    *(uint8_t*)0x7fff001fef92 = t316;
    *(uint8_t*)0x7fff001fef91 = t317;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t318;
    *(uint8_t*)0x7fff001fef9e = t319;
    *(uint8_t*)0x7fff001fef9d = t320;
    *(uint8_t*)0x7fff001fef9c = t321;
    *(uint8_t*)0x7fff001fef9b = t322;
    *(uint8_t*)0x7fff001fef9a = t323;
    *(uint8_t*)0x7fff001fef99 = t324;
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
    *(uint8_t*)0x7fff001fefb7 = t325;
    *(uint8_t*)0x7fff001fefb6 = t326;
    *(uint8_t*)0x7fff001fefb5 = t327;
    *(uint8_t*)0x7fff001fefb4 = t328;
    *(uint8_t*)0x7fff001fefb3 = t329;
    *(uint8_t*)0x7fff001fefb2 = t330;
    *(uint8_t*)0x7fff001fefb1 = t331;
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

    // 0x1403d12eb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141dd44db: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141dd44ec: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140dc4744: push rbp
    *(uint8_t*)0x7fff001fee37 = t304;
    *(uint8_t*)0x7fff001fee36 = t305;
    *(uint8_t*)0x7fff001fee35 = t306;
    *(uint8_t*)0x7fff001fee34 = t307;
    *(uint8_t*)0x7fff001fee33 = t308;
    *(uint8_t*)0x7fff001fee32 = t309;
    *(uint8_t*)0x7fff001fee31 = t310;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140dc4757: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x140dc4809: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2977;

    // 0x140dc4817: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v2852;

    // 0x140dc4840: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2939;

    // 0x140dc4857: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3086;

    // 0x140dc48a2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dc48a9: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3190;

    // 0x140dc48c1: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3207;

    // 0x140dc48cf: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8126b9c142edc455;

    // 0x140dc48d2: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140dc48e2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8126b9c142edc456;

    // 0x140dc48ec: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3262;

    // 0x140dc4923: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3326;

    // 0x140dc493c: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3373;

    // 0x140dc494c: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x1d88cce83477789a;

    // 0x140dc4956: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3409;

    // 0x140dc496a: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2807;

    // 0x140dc49b9: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x140dc49cd: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x140dc49dd: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3579;

    // 0x140dc4a35: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dc4a3e: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dc4a82: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dc4a90: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dc4aa1: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dc4ab0: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dc4aba: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x36;
    *(uint8_t*)0x7fff001fedae = 0x9c;
    *(uint8_t*)0x7fff001fedad = 0x69;
    *(uint8_t*)0x7fff001fedac = 0x5f;
    *(uint8_t*)0x7fff001fedab = 0xa4;
    *(uint8_t*)0x7fff001fedaa = 0x1a;
    *(uint8_t*)0x7fff001feda9 = 0xd7;
    *(uint64_t*)0x7fff001feda8 = v3933;

    // 0x140dc4ac5: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t332;
    *(uint8_t*)0x7fff001fedd6 = t333;
    *(uint8_t*)0x7fff001fedd5 = t334;
    *(uint8_t*)0x7fff001fedd4 = t335;
    *(uint8_t*)0x7fff001fedd3 = t336;
    *(uint8_t*)0x7fff001fedd2 = t337;
    *(uint8_t*)0x7fff001fedd1 = t338;
    *(uint64_t*)0x7fff001fedd0 = v3946;

    // 0x140dc4acd: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t339;
    *(uint8_t*)0x7fff001fed2e = t340;
    *(uint8_t*)0x7fff001fed2d = t341;
    *(uint8_t*)0x7fff001fed2c = t342;
    *(uint8_t*)0x7fff001fed2b = t343;
    *(uint8_t*)0x7fff001fed2a = t344;
    *(uint8_t*)0x7fff001fed29 = t345;
    *(uint64_t*)0x7fff001fed28 = v3959;

    // 0x140dc4adb: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x3d;
    *(uint64_t*)0x7fff001fecd8 = v3972;

    // 0x140dc4af0: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t346;
    *(uint8_t*)0x7fff001fed4e = t347;
    *(uint8_t*)0x7fff001fed4d = t348;
    *(uint8_t*)0x7fff001fed4c = t349;
    *(uint8_t*)0x7fff001fed4b = t350;
    *(uint8_t*)0x7fff001fed4a = t351;
    *(uint8_t*)0x7fff001fed49 = t352;
    *(uint64_t*)0x7fff001fed48 = v3987;

    // 0x140dc4afe: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4000;

    // 0x140dc4b0c: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4013;

    // 0x140dc4b1a: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t353;
    *(uint8_t*)0x7fff001fecee = t354;
    *(uint8_t*)0x7fff001feced = t355;
    *(uint8_t*)0x7fff001fecec = t356;
    *(uint8_t*)0x7fff001feceb = t357;
    *(uint8_t*)0x7fff001fecea = t358;
    *(uint8_t*)0x7fff001fece9 = t359;
    *(uint64_t*)0x7fff001fece8 = v4026;

    // 0x140dc4b28: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t360;
    *(uint8_t*)0x7fff001fedce = t361;
    *(uint8_t*)0x7fff001fedcd = t362;
    *(uint8_t*)0x7fff001fedcc = t363;
    *(uint8_t*)0x7fff001fedcb = t364;
    *(uint8_t*)0x7fff001fedca = t365;
    *(uint8_t*)0x7fff001fedc9 = t366;
    *(uint64_t*)0x7fff001fedc8 = v4039;

    // 0x140dc4b33: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = t367;
    *(uint8_t*)0x7fff001fece6 = t368;
    *(uint8_t*)0x7fff001fece5 = t369;
    *(uint8_t*)0x7fff001fece4 = t370;
    *(uint8_t*)0x7fff001fece3 = t371;
    *(uint8_t*)0x7fff001fece2 = t372;
    *(uint8_t*)0x7fff001fece1 = t373;
    *(uint64_t*)0x7fff001fece0 = v4052;

    // 0x140dc4b42: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4067;

    // 0x140dc4b6d: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x1;
    *(uint8_t*)0x7fff001fed06 = 0x52;
    *(uint8_t*)0x7fff001fed05 = 0xab;
    *(uint8_t*)0x7fff001fed04 = 0xe7;
    *(uint8_t*)0x7fff001fed03 = 0x9d;
    *(uint8_t*)0x7fff001fed02 = 0xb8;
    *(uint8_t*)0x7fff001fed01 = 0xe8;
    *(uint64_t*)0x7fff001fed00 = v4137;

    // 0x140dc4bbe: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t374;
    *(uint8_t*)0x7fff001fed26 = t375;
    *(uint8_t*)0x7fff001fed25 = t376;
    *(uint8_t*)0x7fff001fed24 = t377;
    *(uint8_t*)0x7fff001fed23 = t378;
    *(uint8_t*)0x7fff001fed22 = t379;
    *(uint8_t*)0x7fff001fed21 = t380;
    *(uint64_t*)0x7fff001fed20 = v3985;

    // 0x140dc4c92: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x4b;
    *(uint8_t*)0x7fff001fedde = 0x5a;
    *(uint8_t*)0x7fff001feddd = 0x50;
    *(uint8_t*)0x7fff001feddc = 0x62;
    *(uint8_t*)0x7fff001feddb = 0x5d;
    *(uint8_t*)0x7fff001fedda = 0x82;
    *(uint8_t*)0x7fff001fedd9 = 0x9a;
    *(uint64_t*)0x7fff001fedd8 = v4469;

    // 0x140dc4cea: mov qword ptr [r10 + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x1;
    *(uint8_t*)0x7fff001ff00e = 0x52;
    *(uint8_t*)0x7fff001ff00d = 0xab;
    *(uint8_t*)0x7fff001ff00c = 0xe7;
    *(uint8_t*)0x7fff001ff00b = 0x9d;
    *(uint8_t*)0x7fff001ff00a = 0xb8;
    *(uint8_t*)0x7fff001ff009 = 0xe8;
    *(uint64_t*)0x7fff001ff008 = v4197;

    // 0x140dc4d0a: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4613;

    // 0x140dc4d57: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xbf7f8181a54ea45d;

    // 0x140dc4d5e: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4724;

    // 0x140dc4da1: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4783;

    // 0x140dc4e5c: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t381;
    *(uint8_t*)0x7fff001fed36 = t382;
    *(uint8_t*)0x7fff001fed35 = t383;
    *(uint8_t*)0x7fff001fed34 = t384;
    *(uint8_t*)0x7fff001fed33 = t385;
    *(uint8_t*)0x7fff001fed32 = t386;
    *(uint8_t*)0x7fff001fed31 = t387;
    *(uint64_t*)0x7fff001fed30 = v5004;

    // 0x140dc4e7a: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t388;
    *(uint8_t*)0x7fff001fed3e = t389;
    *(uint8_t*)0x7fff001fed3d = t390;
    *(uint8_t*)0x7fff001fed3c = t391;
    *(uint8_t*)0x7fff001fed3b = t392;
    *(uint8_t*)0x7fff001fed3a = t393;
    *(uint8_t*)0x7fff001fed39 = t394;
    *(uint64_t*)0x7fff001fed38 = v5044;

    // 0x140dc4e9b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5083;

    // 0x140dc4eb9: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t395;
    *(uint8_t*)0x7fff001fed96 = t396;
    *(uint8_t*)0x7fff001fed95 = t397;
    *(uint8_t*)0x7fff001fed94 = t398;
    *(uint8_t*)0x7fff001fed93 = t399;
    *(uint8_t*)0x7fff001fed92 = t400;
    *(uint8_t*)0x7fff001fed91 = t401;
    *(uint64_t*)0x7fff001fed90 = v4292;

    // 0x140dc4ef7: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t402;
    *(uint8_t*)0x7fff001fed56 = t403;
    *(uint8_t*)0x7fff001fed55 = t404;
    *(uint8_t*)0x7fff001fed54 = t405;
    *(uint8_t*)0x7fff001fed53 = t406;
    *(uint8_t*)0x7fff001fed52 = t407;
    *(uint8_t*)0x7fff001fed51 = t408;
    *(uint64_t*)0x7fff001fed50 = v5198;

    // 0x140dc4f26: movzx ecx, dl
    *(bytes<0>*)<sym> = t409;
    *(bytes<0>*)<sym> = t410;

    // 0x140dc4f29: and r8d, ecx
    *(bytes<0>*)<sym> = t411;

    // 0x140dc4f2c: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t412;
    *(uint8_t*)0x7fff001fedf6 = t413;
    *(uint8_t*)0x7fff001fedf5 = t414;
    *(uint8_t*)0x7fff001fedf4 = t415;
    *(uint8_t*)0x7fff001fedf3 = t416;
    *(uint8_t*)0x7fff001fedf2 = t417;
    *(uint8_t*)0x7fff001fedf1 = t418;
    *(uint64_t*)0x7fff001fedf0 = v5263;

    // 0x140dc4f3a: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t419;
    *(uint8_t*)0x7fff001fed1e = t420;
    *(uint8_t*)0x7fff001fed1d = t421;
    *(uint8_t*)0x7fff001fed1c = t422;
    *(uint8_t*)0x7fff001fed1b = t423;
    *(uint8_t*)0x7fff001fed1a = t424;
    *(uint8_t*)0x7fff001fed19 = t425;
    *(uint64_t*)0x7fff001fed18 = v5292;

    // 0x140dc4fe7: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5491;

    // 0x140dc5005: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5529;

    // 0x140dc5029: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5330;

    // 0x140dc505f: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5640;

    // 0x140dc5077: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5664;

    // 0x140dc50aa: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0xf;
    *(uint8_t*)0x7fff001fed46 = 0x20;
    *(uint8_t*)0x7fff001fed45 = 0xe4;
    *(uint8_t*)0x7fff001fed44 = 0x58;
    *(uint8_t*)0x7fff001fed43 = 0xbb;
    *(uint8_t*)0x7fff001fed42 = 0x1b;
    *(uint8_t*)0x7fff001fed41 = 0x31;
    *(uint64_t*)0x7fff001fed40 = v5735;

    // 0x140dc50d5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t426;
    *(uint8_t*)0x7fff001feda6 = t427;
    *(uint8_t*)0x7fff001feda5 = t428;
    *(uint8_t*)0x7fff001feda4 = t429;
    *(uint8_t*)0x7fff001feda3 = t430;
    *(uint8_t*)0x7fff001feda2 = t431;
    *(uint8_t*)0x7fff001feda1 = t432;
    *(uint64_t*)0x7fff001feda0 = v5795;

    // 0x140dc51a6: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6032;

    // 0x140dc51f0: cmp r15, rcx
    *(bytes<0>*)<sym> = t433;

    // 0x140dc51fb: movzx eax, al
    *(bytes<0>*)<sym> = t434;
    *(bytes<0>*)<sym> = t435;

    // 0x140dc51fe: and ecx, eax
    *(bytes<0>*)<sym> = t436;

    // 0x140dc522f: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t437;
    *(uint8_t*)0x7fff001fed8e = t438;
    *(uint8_t*)0x7fff001fed8d = t439;
    *(uint8_t*)0x7fff001fed8c = t440;
    *(uint8_t*)0x7fff001fed8b = t441;
    *(uint8_t*)0x7fff001fed8a = t442;
    *(uint8_t*)0x7fff001fed89 = t443;
    *(uint64_t*)0x7fff001fed88 = v6200;

    // 0x140dc5269: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t444;
    *(uint8_t*)0x7fff001fee0e = t445;
    *(uint8_t*)0x7fff001fee0d = t446;
    *(uint8_t*)0x7fff001fee0c = t447;
    *(uint8_t*)0x7fff001fee0b = t448;
    *(uint8_t*)0x7fff001fee0a = t449;
    *(uint8_t*)0x7fff001fee09 = t450;
    *(uint64_t*)0x7fff001fee08 = v6149;

    // 0x140dc5281: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t451;
    *(uint8_t*)0x7fff001fee1e = t452;
    *(uint8_t*)0x7fff001fee1d = t453;
    *(uint8_t*)0x7fff001fee1c = t454;
    *(uint8_t*)0x7fff001fee1b = t455;
    *(uint8_t*)0x7fff001fee1a = t456;
    *(uint8_t*)0x7fff001fee19 = t457;
    *(uint64_t*)0x7fff001fee18 = v6327;

    // 0x140dc52b7: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t458;
    *(uint8_t*)0x7fff001fee26 = t459;
    *(uint8_t*)0x7fff001fee25 = t460;
    *(uint8_t*)0x7fff001fee24 = t461;
    *(uint8_t*)0x7fff001fee23 = t462;
    *(uint8_t*)0x7fff001fee22 = t463;
    *(uint8_t*)0x7fff001fee21 = t464;
    *(uint64_t*)0x7fff001fee20 = v6387;

    // 0x140dc52ea: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t465;
    *(uint8_t*)0x7fff001fedd6 = t466;
    *(uint8_t*)0x7fff001fedd5 = t467;
    *(uint8_t*)0x7fff001fedd4 = t468;
    *(uint8_t*)0x7fff001fedd3 = t469;
    *(uint8_t*)0x7fff001fedd2 = t470;
    *(uint8_t*)0x7fff001fedd1 = t471;
    *(uint64_t*)0x7fff001fedd0 = v6476;

    // 0x140dc5420: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t472;
    *(uint8_t*)0x7fff001fede6 = t473;
    *(uint8_t*)0x7fff001fede5 = t474;
    *(uint8_t*)0x7fff001fede4 = t475;
    *(uint8_t*)0x7fff001fede3 = t476;
    *(uint8_t*)0x7fff001fede2 = t477;
    *(uint8_t*)0x7fff001fede1 = t478;
    *(uint64_t*)0x7fff001fede0 = v6819;

    // 0x140dc5670: mov qword ptr [r9], rax
    *(uint8_t*)0x7fff001fee47 = t479;
    *(uint8_t*)0x7fff001fee46 = t480;
    *(uint8_t*)0x7fff001fee45 = t481;
    *(uint8_t*)0x7fff001fee44 = t482;
    *(uint8_t*)0x7fff001fee43 = t483;
    *(uint8_t*)0x7fff001fee42 = t484;
    *(uint8_t*)0x7fff001fee41 = t485;
    *(uint64_t*)0x7fff001fee40 = v7441;

    // 0x140dc5677: mov qword ptr [r9 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t486;
    *(uint8_t*)0x7fff001fee4e = t487;
    *(uint8_t*)0x7fff001fee4d = t488;
    *(uint8_t*)0x7fff001fee4c = t489;
    *(uint8_t*)0x7fff001fee4b = t490;
    *(uint8_t*)0x7fff001fee4a = t491;
    *(uint8_t*)0x7fff001fee49 = t492;
    *(uint64_t*)0x7fff001fee48 = v7454;

    // 0x140dc567b: mov qword ptr [r9 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t493;
    *(uint8_t*)0x7fff001fee76 = t494;
    *(uint8_t*)0x7fff001fee75 = t495;
    *(uint8_t*)0x7fff001fee74 = t496;
    *(uint8_t*)0x7fff001fee73 = t497;
    *(uint8_t*)0x7fff001fee72 = t498;
    *(uint8_t*)0x7fff001fee71 = t499;
    *(uint64_t*)0x7fff001fee70 = v6851;

    // 0x140dc567f: mov qword ptr [r9 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t500;
    *(uint8_t*)0x7fff001fef2e = t501;
    *(uint8_t*)0x7fff001fef2d = t502;
    *(uint8_t*)0x7fff001fef2c = t503;
    *(uint8_t*)0x7fff001fef2b = t504;
    *(uint8_t*)0x7fff001fef2a = t505;
    *(uint8_t*)0x7fff001fef29 = t506;
    *(uint64_t*)0x7fff001fef28 = v7138;

    // 0x140dc5686: mov qword ptr [r9 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t507;
    *(uint8_t*)0x7fff001fef36 = t508;
    *(uint8_t*)0x7fff001fef35 = t509;
    *(uint8_t*)0x7fff001fef34 = t510;
    *(uint8_t*)0x7fff001fef33 = t511;
    *(uint8_t*)0x7fff001fef32 = t512;
    *(uint8_t*)0x7fff001fef31 = t513;
    *(uint64_t*)0x7fff001fef30 = v7271;

    // 0x140dc568d: mov qword ptr [r9 + 0x108], r10
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7334;

    // 0x140dc5694: mov qword ptr [r9 + 0x128], r12
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7388;

    // 0x140dc56a7: movzx edx, r8b
    *(bytes<0>*)<sym> = t514;
    *(bytes<0>*)<sym> = t515;

    // 0x140dc56d4: mov qword ptr [r9 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t516;
    *(uint8_t*)0x7fff001fef96 = t517;
    *(uint8_t*)0x7fff001fef95 = t518;
    *(uint8_t*)0x7fff001fef94 = t519;
    *(uint8_t*)0x7fff001fef93 = t520;
    *(uint8_t*)0x7fff001fef92 = t521;
    *(uint8_t*)0x7fff001fef91 = t522;
    *(uint64_t*)0x7fff001fef90 = v7569;

    // 0x140dc5781: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t523;
    *(uint8_t*)0x7fff001fefb6 = t524;
    *(uint8_t*)0x7fff001fefb5 = t525;
    *(uint8_t*)0x7fff001fefb4 = t526;
    *(uint8_t*)0x7fff001fefb3 = t527;
    *(uint8_t*)0x7fff001fefb2 = t528;
    *(uint8_t*)0x7fff001fefb1 = t529;
    *(uint64_t*)0x7fff001fefb0 = v7735;

    // 0x140dc5826: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t530;
    *(uint8_t*)0x7fff001fefde = t531;
    *(uint8_t*)0x7fff001fefdd = t532;
    *(uint8_t*)0x7fff001fefdc = t533;
    *(uint8_t*)0x7fff001fefdb = t534;
    *(uint8_t*)0x7fff001fefda = t535;
    *(uint8_t*)0x7fff001fefd9 = t536;
    *(uint64_t*)0x7fff001fefd8 = v7926;

    // 0x140dc582e: mov qword ptr [r12 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = 0x5d;
    *(uint8_t*)0x7fff001fefe6 = 0xcd;
    *(uint8_t*)0x7fff001fefe5 = 0xa4;
    *(uint8_t*)0x7fff001fefe4 = 0xa7;
    *(uint8_t*)0x7fff001fefe3 = 0xb7;
    *(uint8_t*)0x7fff001fefe2 = 0xd1;
    *(uint8_t*)0x7fff001fefe1 = 0x61;
    *(uint64_t*)0x7fff001fefe0 = v7768;

    // 0x14040b9f7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xb9;
    *(uint64_t*)0x7fff001fee38 = 0x14040b9fc;

    // 0x14040ba04: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xba;
    *(uint64_t*)0x7fff001feff8 = 0x14040ba08;

    // 0x152abe79db8e8ba: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t537;
    *(uint8_t*)0x152abe79db8e8ba = t537;

    // 0x152abe79db8e8bc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t538;
    *(uint8_t*)0x152abe79db8e8ba = t538;

    // 0x152abe79db8e8be: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t539;
    *(uint8_t*)0x152abe79db8e8ba = t539;

    // 0x152abe79db8e8c0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t540;
    *(uint8_t*)0x152abe79db8e8ba = t540;

    // 0x152abe79db8e8c2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t541;
    *(uint8_t*)0x152abe79db8e8ba = t541;

    // 0x152abe79db8e8c4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t542;
    *(uint8_t*)0x152abe79db8e8ba = t542;

    // 0x152abe79db8e8c6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t543;
    *(uint8_t*)0x152abe79db8e8ba = t543;

    // 0x152abe79db8e8c8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t544;
    *(uint8_t*)0x152abe79db8e8ba = t544;

    // 0x152abe79db8e8ca: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t545;
    *(uint8_t*)0x152abe79db8e8ba = t545;

    // 0x152abe79db8e8cc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t546;
    *(uint8_t*)0x152abe79db8e8ba = t546;

    // 0x152abe79db8e8ce: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t547;
    *(uint8_t*)0x152abe79db8e8ba = t547;

    // 0x152abe79db8e8d0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t548;
    *(uint8_t*)0x152abe79db8e8ba = t548;

    // 0x152abe79db8e8d2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t549;
    *(uint8_t*)0x152abe79db8e8ba = t549;

    // 0x152abe79db8e8d4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t550;
    *(uint8_t*)0x152abe79db8e8ba = t550;

    // 0x152abe79db8e8d6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t551;
    *(uint8_t*)0x152abe79db8e8ba = t551;

    // 0x152abe79db8e8d8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t552;
    *(uint8_t*)0x152abe79db8e8ba = t552;

    // 0x152abe79db8e8da: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t553;
    *(uint8_t*)0x152abe79db8e8ba = t553;

    // 0x152abe79db8e8dc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t554;
    *(uint8_t*)0x152abe79db8e8ba = t554;

    // 0x152abe79db8e8de: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t555;
    *(uint8_t*)0x152abe79db8e8ba = t555;

    // 0x152abe79db8e8e0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t556;
    *(uint8_t*)0x152abe79db8e8ba = t556;

    // 0x152abe79db8e8e2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t557;
    *(uint8_t*)0x152abe79db8e8ba = t557;

    // 0x152abe79db8e8e4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t558;
    *(uint8_t*)0x152abe79db8e8ba = t558;

    // 0x152abe79db8e8e6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t559;
    *(uint8_t*)0x152abe79db8e8ba = t559;

    // 0x152abe79db8e8e8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t560;
    *(uint8_t*)0x152abe79db8e8ba = t560;

    // 0x152abe79db8e8ea: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t561;
    *(uint8_t*)0x152abe79db8e8ba = t561;

    // 0x152abe79db8e8ec: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t562;
    *(uint8_t*)0x152abe79db8e8ba = t562;

    // 0x152abe79db8e8ee: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t563;
    *(uint8_t*)0x152abe79db8e8ba = t563;

    // 0x152abe79db8e8f0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t564;
    *(uint8_t*)0x152abe79db8e8ba = t564;

    // 0x152abe79db8e8f2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t565;
    *(uint8_t*)0x152abe79db8e8ba = t565;

    // 0x152abe79db8e8f4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t566;
    *(uint8_t*)0x152abe79db8e8ba = t566;

    // 0x152abe79db8e8f6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t567;
    *(uint8_t*)0x152abe79db8e8ba = t567;

    // 0x152abe79db8e8f8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t568;
    *(uint8_t*)0x152abe79db8e8ba = t568;

    // 0x152abe79db8e8fa: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t569;
    *(uint8_t*)0x152abe79db8e8ba = t569;

    // 0x152abe79db8e8fc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t570;
    *(uint8_t*)0x152abe79db8e8ba = t570;

    // 0x152abe79db8e8fe: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t571;
    *(uint8_t*)0x152abe79db8e8ba = t571;

    // 0x152abe79db8e900: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t572;
    *(uint8_t*)0x152abe79db8e8ba = t572;

    // 0x152abe79db8e902: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t573;
    *(uint8_t*)0x152abe79db8e8ba = t573;

    // 0x152abe79db8e904: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t574;
    *(uint8_t*)0x152abe79db8e8ba = t574;

    // 0x152abe79db8e906: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t575;
    *(uint8_t*)0x152abe79db8e8ba = t575;

    // 0x152abe79db8e908: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t576;
    *(uint8_t*)0x152abe79db8e8ba = t576;

    // 0x152abe79db8e90a: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t577;
    *(uint8_t*)0x152abe79db8e8ba = t577;

    // 0x152abe79db8e90c: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t578;
    *(uint8_t*)0x152abe79db8e8ba = t578;

    // 0x152abe79db8e90e: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t579;
    *(uint8_t*)0x152abe79db8e8ba = t579;
```
