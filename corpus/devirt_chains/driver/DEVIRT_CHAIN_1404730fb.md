# Devirtualized pseudocode — chain driver_1404730fb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404730fb` |
| seed | `0x99f7b1c65a775f6d` |
| insns_emulated | `4000` |
| expected_insns | `1541` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd0b325d838c6799f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1462 |
| raw mem_writes | 6383 |
| stmts after lifting | 3193 |
| constant-only writes before fold | 1661 |
| constant-only writes after fold  | 1661 |
| byte-stores coalesced | 163 |
| stmts killed by DCE | 1065 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.13 |

## Final register state (meta.final_regs)

```
   rax = 0xd0b325d838c66723
   rcx = 0xbe2441613ff1be18
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xd0b325d838c679a1
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3927)
    t2 = zext<?>(v3930)
    t3 = (v4271 - v4261)
    t4 = (v4281 + v4273)
    t5 = (v4330 ^ v4328)
    t6 = (v4332 * v4328)
    t7 = (v4343 >> 0x3c)
    t8 = (v4352 >> 0x20)
    t9 = (v4354 >> (zext<64>(extract<7:0>(v4345)) & 0x3f))
   t10 = (v4381 ^ v4368)
   t11 = (v4383 * v4368)
   t12 = (v4394 >> 0x3c)
   t13 = (v4403 >> 0x20)
   t14 = (v4405 >> (zext<64>(extract<7:0>(v4396)) & 0x3f))
   t15 = (v4361 ^ v4339)
   t16 = (v4419 * v4328)
   t17 = (v4412 ^ v4390)
   t18 = (v4430 * v4368)
   t19 = (v4426 ^ v4437)
   t20 = (v4448 ^ v4441)
   t21 = (v4461 ^ v4457)
   t22 = (v4463 * v4457)
   t23 = (v4474 >> 0x3c)
   t24 = (v4483 >> 0x20)
   t25 = (v4485 >> (zext<64>(extract<7:0>(v4476)) & 0x3f))
   t26 = (v4492 ^ v4470)
   t27 = (v4499 * v4457)
   t28 = (v4506 ^ v4437)
   t29 = (v4517 ^ v4510)
   t30 = (v4519 | v4450)
   t31 = concat(0x0, ((v4708 == 1) ? 0x1 : 0x0))
   t32 = (v4714 ^ v4712)
   t33 = (v4716 * v4712)
   t34 = (v4727 >> 0x3c)
   t35 = (v4736 >> 0x20)
   t36 = (v4738 >> (zext<64>(extract<7:0>(v4729)) & 0x3f))
   t37 = (v4745 ^ v4723)
   t38 = (v4767 * v4712)
   t39 = (v4774 ^ v4437)
   t40 = concat(0x0, ((v4800 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v4819)
   t42 = (v4820 * v4283)
   t43 = (v4833 + v4827)
   t44 = (v5782 ^ v5778)
   t45 = (v5784 * v5778)
   t46 = (v5795 >> 0x3c)
   t47 = (v5804 >> 0x20)
   t48 = (v5806 >> (zext<64>(extract<7:0>(v5797)) & 0x3f))
   t49 = (v5813 ^ v5791)
   t50 = (v5842 * v5778)
   t51 = (v5855 ^ v5853)
   t52 = (v5857 * v5853)
   t53 = (v5868 >> 0x3c)
   t54 = (v5877 >> 0x20)
   t55 = (v5879 >> (zext<64>(extract<7:0>(v5870)) & 0x3f))
   t56 = (v5886 ^ v5864)
   t57 = (v5893 * v5853)
   t58 = (v5849 ^ v5900)
   t59 = (v5913 ^ v5911)
   t60 = (v5917 * v5911)
   t61 = (v5928 >> 0x3c)
   t62 = (v5937 >> 0x20)
   t63 = (v5939 >> (zext<64>(extract<7:0>(v5930)) & 0x3f))
   t64 = (v5953 ^ v5904)
   t65 = (v5946 ^ v5924)
   t66 = (v5962 * v5911)
   t67 = (v5969 ^ v5900)
   t68 = (v5980 ^ v5973)
   t69 = (v5982 | v5955)
   t70 = (v5998 ^ v5996)
   t71 = (v6000 * v5996)
   t72 = (v6011 >> 0x3c)
   t73 = (v6020 >> 0x20)
   t74 = (v6022 >> (zext<64>(extract<7:0>(v6013)) & 0x3f))
   t75 = (v6029 ^ v6007)
   t76 = (v6036 * v5996)
   t77 = (v6043 ^ v5900)
   t78 = (v6054 ^ v6047)
   t79 = (v6056 | v5989)
   t80 = concat(0x0, ((v6118 == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v6124)
   t82 = (v6147 ^ v6145)
   t83 = (v6149 * v6145)
   t84 = (v6160 >> 0x3c)
   t85 = (v6169 >> 0x20)
   t86 = (v6171 >> (zext<64>(extract<7:0>(v6162)) & 0x3f))
   t87 = (v6178 ^ v6156)
   t88 = (v6185 * v6145)
   t89 = (v6192 ^ v5900)
   t90 = (v6222 - v6214)
   t91 = (v6232 + v6224)
   t92 = (v6246 ^ v6242)
   t93 = (v6248 * v6242)
   t94 = (v6259 >> 0x3c)
   t95 = (v6268 >> 0x20)
   t96 = (v6270 >> (zext<64>(extract<7:0>(v6261)) & 0x3f))
   t97 = (v6234 * v6132)
   t98 = (v6284 + v6214)
   t99 = (v6277 ^ v6255)
  t100 = (v6296 * v6242)
  t101 = (v6309 ^ v6307)
  t102 = (v6311 * v6307)
  t103 = (v6322 >> 0x3c)
  t104 = (v6331 >> 0x20)
  t105 = (v6333 >> (zext<64>(extract<7:0>(v6324)) & 0x3f))
  t106 = (v6340 ^ v6318)
  t107 = (v6347 * v6307)
  t108 = (v6303 ^ v6354)
  t109 = (v6367 ^ v6365)
  t110 = (v6371 * v6365)
  t111 = (v6382 >> 0x3c)
  t112 = (v6391 >> 0x20)
  t113 = (v6393 >> (zext<64>(extract<7:0>(v6384)) & 0x3f))
  t114 = (v6407 ^ v6358)
  t115 = (v6400 ^ v6378)
  t116 = (v6416 * v6365)
  t117 = (v6423 ^ v6354)
  t118 = (v6434 ^ v6427)
  t119 = (v6436 | v6409)
  t120 = (v6452 ^ v6450)
  t121 = (v6454 * v6450)
  t122 = (v6465 >> 0x3c)
  t123 = (v6474 >> 0x20)
  t124 = (v6476 >> (zext<64>(extract<7:0>(v6467)) & 0x3f))
  t125 = (v6483 ^ v6461)
  t126 = (v6490 * v6450)
  t127 = (v6497 ^ v6354)
  t128 = (v6508 ^ v6501)
  t129 = (v6526 - v6288)
  t130 = (v6510 | v6443)
  t131 = concat(0x0, ((v6565 == 1) ? 0x1 : 0x0))
  t132 = (v6620 ^ v6618)
  t133 = (v6622 * v6618)
  t134 = (v6633 >> 0x3c)
  t135 = (v6642 >> 0x20)
  t136 = (v6644 >> (zext<64>(extract<7:0>(v6635)) & 0x3f))
  t137 = (v6651 ^ v6629)
  t138 = (v6693 * v6618)
  t139 = (v6700 ^ v6354)
  t140 = (v6722 - v6288)
  t141 = (v6782 + v6732)
  t142 = (v7038 - v7030)
  t143 = (v7134 - v6288)
  t144 = (v7173 + v7165)
  t145 = (v7276 - v6288)
  t146 = (v7338 + v7330)
  t147 = (v7030 + v3328)
  t148 = (v7372 + v7364)
  t149 = (v7469 * v3341)
  t150 = (v7471 - v7462)
  t151 = (v7483 + v7462)
  t152 = zext<?>(v7499)
  t153 = zext<?>(v7502)
  t154 = zext<?>(v7510)
  t155 = zext<?>(v7519)
  t156 = zext<?>(v7524)
  t157 = zext<?>(v7532)
  t158 = zext<?>(v7541)
  t159 = zext<?>(v7550)
  t160 = zext<?>(v7559)
  t161 = (v7567 >> 0x19)
  t162 = (v7576 >> 0x18)
  t163 = zext<?>(v7585)
  t164 = concat(0x0, ((v7602 == 1) ? 0x1 : 0x0))
  t165 = concat(0x0, (((~(v7619) & ~(v7623)) == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v7627)
  t167 = zext<?>(v7638)
  t168 = zext<?>(v7643)
  t169 = zext<?>(v7652)
  t170 = (v7653 << 0x19)
  t171 = (v7560 | v7663)
  t172 = zext<?>(v7679)
  t173 = zext<?>(v7687)
  t174 = (v7695 >> 0x32)
  t175 = (v7704 >> 0x31)
  t176 = zext<?>(v7713)
  t177 = concat(0x0, ((v7733 == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v7737)
  t179 = concat(0x0, ((v7754 == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v7762)
  t181 = concat(0x0, (((~(v7779) & ~(v7783)) == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v7804)
  t183 = zext<?>(v7812)
  t184 = concat(0x0, ((v7833 == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v7837)
  t186 = zext<?>(v7845)
  t187 = zext<?>(v7853)
  t188 = zext<?>(v7861)
  t189 = zext<?>(v7870)
  t190 = zext<?>(v7879)
  t191 = (v7880 << 0x32)
  t192 = (v7670 & v7895)
  t193 = (v7897 - v7487)
  t194 = (v7904 + v7888)
  t195 = (v7945 - v7487)
  t196 = (v7947 - v7941)
  t197 = (v7963 * v6125)
  t198 = (v7933 ^ v7497)
  t199 = (v7969 - v7487)
  t200 = (v7976 - v7941)
  t201 = (v7984 - v7965)
  t202 = (v7487 + v7941)
  t203 = (v8004 + v8006)
  t204 = (v7955 - v8006)
  t205 = (v8024 - v7487)
  t206 = (v8026 + v8036)
  t207 = (v8045 - v7941)
  t208 = (v8053 - v7965)
  t209 = (v8091 + v8083)
  t210 = (v8270 - v8263)
  t211 = (v8263 + v8291)
  t212 = (v8828 - v8295)
  t213 = (v8850 + v8843)
  t214 = (v8291 + v8868)
  t215 = (v8880 - v8872)
  t216 = (v8903 * v8882)
  t217 = (v8916 >> 0x27)
  t218 = zext<?>(v8925)
  t219 = zext<?>(v8928)
  t220 = (0xffffffffffffffff + v8914)
  t221 = (v8936 & v8938)
  t222 = concat(0x0, ((v8960 == 0) ? 0x1 : 0x0))
  t223 = zext<?>(v8964)
  t224 = (v8938 & v8914)
  t225 = zext<?>(v8990)
  t226 = zext<?>(v8999)
  t227 = (v9000 << 0x27)
  t228 = (v8973 - v8295)
  t229 = (v9015 + v9008)
  t230 = (v9023 - v8910)
  t231 = (v9031 - v8868)
  t232 = (v8868 + v8295)
  t233 = (v8882 - v8910)
  t234 = (v9047 + v8910)
  t235 = (v9206 - v9208)
  t236 = (v9210 - v9199)
  t237 = (v9226 + v9218)
  t238 = (v9279 * v9228)
  t239 = (v9286 + v9300)
  t240 = (v9374 | v8892)
  t241 = (v9408 * v9401)
  t242 = (v9414 + v9410)
  t243 = (v9416 * v9208)
  t244 = zext<?>(v9441)
  t245 = zext<?>(v9444)
  t246 = (v9445 + v9445)
  t247 = (v9439 + v9460)
  t248 = (v9462 - v9452)
  t249 = (v9464 & v9474)
  t250 = (v9483 >> 0x21)
  t251 = (v9492 >> 0x20)
  t252 = zext<?>(v9501)
  t253 = zext<?>(v9517)
  t254 = (v9466 & v9474)
  t255 = zext<?>(v9541)
  t256 = zext<?>(v9550)
  t257 = (v9551 << 0x21)
  t258 = (v9559 | v9526)
  t259 = (v9584 ^ v9439)
  t260 = (v9619 - v9617)
  t261 = (v9617 + v9633)
  t262 = (v9300 - v9648)
  t263 = (v9621 - v9633)
  t264 = (v9686 - v9671)
  t265 = (v9738 * v8892)
  t266 = (v9715 + v9746)
  t267 = (v9769 - v9750)
  t268 = (v9779 + v9771)
  t269 = (v9822 * v8892)
  t270 = (v9838 * v8892)
  t271 = (v9861 - v9648)
  t272 = (v9863 - v9671)
  t273 = (v9871 - v9824)
  t274 = (v9828 - v9846)
  t275 = (v9919 + v9927)
  t276 = (v9946 - v9566)
  t277 = (v9980 - v9967)
  t278 = (v10028 + v10020)
  t279 = (v10053 | v10060)
  t280 = (v10062 * v9948)
  t281 = (v9592 - v9566)
  t282 = (v9566 + v10069)
  t283 = (v10073 - v10069)
  t284 = (v9948 - v10069)
  t285 = (v10218 & v10216)
  t286 = (v10208 | v10220)
  t287 = (v10319 + v3432)
  t288 = (v10337 + v4023)
  t289 = concat(0x71802813031c62, (0xc8 | extract<7:0>(v10216)))
  t290 = (v10427 & 0xffffffffffffff00)
  t291 = zext<?>(v10437)
  t292 = (v10438 | v10429)
  t293 = (v10216 - v10440)
  t294 = (v10455 + v10440)
  t295 = -(v10480)
  t296 = (v10490 + v10480)
  t297 = (v10513 - v3393)
  t298 = (v10515 - v10523)
  t299 = (v10525 - v9633)
  t300 = (v10533 - v9824)
  t301 = (v10523 + v9648)
  t302 = (v10593 + v9967)
  t303 = (v10644 - v9750)
  t304 = (v10666 + v10664)
  t305 = (v9746 + v9717)
  t306 = (v10692 + v10684)
  t307 = (v10729 + v6196)
  t308 = (v10772 + v10764)
  t309 = (v10794 + v10786)
  t310 = (v10818 + v10808)
  t311 = (v10840 + v9846)
  t312 = (v10896 + v10888)
  t313 = (v10898 + v7386)
  t314 = (v11084 * v11082)
  t315 = (v11090 >> 0x20)
  t316 = (v11099 >> 0x3c)
  t317 = (v11092 >> (zext<64>(extract<7:0>(v11101)) & 0x3f))
  t318 = (v11108 ^ v11086)
  t319 = (v11115 * v11082)
  t320 = (v11122 ^ v11078)
  t321 = (v11146 * v11126)
  t322 = (v11152 ^ v11078)
  t323 = (v11154 ^ v11148)
  t324 = (v11126 * v11080)
  t325 = (v11172 - v11168)
  t326 = extract<63:56>(v2048)
  t327 = extract<55:48>(v2048)
  t328 = extract<47:40>(v2048)
  t329 = extract<39:32>(v2048)
  t330 = extract<31:24>(v2048)
  t331 = extract<23:16>(v2048)
  t332 = extract<15:8>(v2048)
  t333 = extract<63:56>(v2050)
  t334 = extract<55:48>(v2050)
  t335 = extract<47:40>(v2050)
  t336 = extract<39:32>(v2050)
  t337 = extract<31:24>(v2050)
  t338 = extract<23:16>(v2050)
  t339 = extract<15:8>(v2050)
  t340 = extract<63:56>(v2054)
  t341 = extract<55:48>(v2054)
  t342 = extract<47:40>(v2054)
  t343 = extract<39:32>(v2054)
  t344 = extract<31:24>(v2054)
  t345 = extract<23:16>(v2054)
  t346 = extract<15:8>(v2054)
  t347 = extract<63:56>(v2058)
  t348 = extract<55:48>(v2058)
  t349 = extract<47:40>(v2058)
  t350 = extract<39:32>(v2058)
  t351 = extract<31:24>(v2058)
  t352 = extract<23:16>(v2058)
  t353 = extract<15:8>(v2058)
  t354 = extract<63:56>(v2056)
  t355 = extract<55:48>(v2056)
  t356 = extract<47:40>(v2056)
  t357 = extract<39:32>(v2056)
  t358 = extract<31:24>(v2056)
  t359 = extract<23:16>(v2056)
  t360 = extract<15:8>(v2056)
  t361 = extract<63:56>(v2051)
  t362 = extract<55:48>(v2051)
  t363 = extract<47:40>(v2051)
  t364 = extract<39:32>(v2051)
  t365 = extract<31:24>(v2051)
  t366 = extract<23:16>(v2051)
  t367 = extract<15:8>(v2051)
  t368 = extract<63:56>(v2053)
  t369 = extract<55:48>(v2053)
  t370 = extract<47:40>(v2053)
  t371 = extract<39:32>(v2053)
  t372 = extract<31:24>(v2053)
  t373 = extract<23:16>(v2053)
  t374 = extract<15:8>(v2053)
  t375 = extract<63:56>(v2055)
  t376 = extract<55:48>(v2055)
  t377 = extract<47:40>(v2055)
  t378 = extract<39:32>(v2055)
  t379 = extract<31:24>(v2055)
  t380 = extract<23:16>(v2055)
  t381 = extract<15:8>(v2055)
  t382 = extract<63:56>(v2057)
  t383 = extract<55:48>(v2057)
  t384 = extract<47:40>(v2057)
  t385 = extract<39:32>(v2057)
  t386 = extract<31:24>(v2057)
  t387 = extract<23:16>(v2057)
  t388 = extract<15:8>(v2057)
  t389 = extract<63:56>(v2403)
  t390 = extract<55:48>(v2403)
  t391 = extract<47:40>(v2403)
  t392 = extract<39:32>(v2403)
  t393 = extract<31:24>(v2403)
  t394 = extract<23:16>(v2403)
  t395 = extract<15:8>(v2403)
  t396 = extract<63:56>(v2059)
  t397 = extract<55:48>(v2059)
  t398 = extract<47:40>(v2059)
  t399 = extract<39:32>(v2059)
  t400 = extract<31:24>(v2059)
  t401 = extract<23:16>(v2059)
  t402 = extract<15:8>(v2059)
  t403 = extract<63:56>(v2049)
  t404 = extract<55:48>(v2049)
  t405 = extract<47:40>(v2049)
  t406 = extract<39:32>(v2049)
  t407 = extract<31:24>(v2049)
  t408 = extract<23:16>(v2049)
  t409 = extract<15:8>(v2049)
  t410 = extract<63:56>(v3341)
  t411 = extract<55:48>(v3341)
  t412 = extract<47:40>(v3341)
  t413 = extract<39:32>(v3341)
  t414 = extract<31:24>(v3341)
  t415 = extract<23:16>(v3341)
  t416 = extract<15:8>(v3341)
  t417 = extract<63:56>(v3354)
  t418 = extract<55:48>(v3354)
  t419 = extract<47:40>(v3354)
  t420 = extract<39:32>(v3354)
  t421 = extract<31:24>(v3354)
  t422 = extract<23:16>(v3354)
  t423 = extract<15:8>(v3354)
  t424 = extract<63:56>(v3380)
  t425 = extract<55:48>(v3380)
  t426 = extract<47:40>(v3380)
  t427 = extract<39:32>(v3380)
  t428 = extract<31:24>(v3380)
  t429 = extract<23:16>(v3380)
  t430 = extract<15:8>(v3380)
  t431 = extract<63:56>(v3393)
  t432 = extract<55:48>(v3393)
  t433 = extract<47:40>(v3393)
  t434 = extract<39:32>(v3393)
  t435 = extract<31:24>(v3393)
  t436 = extract<23:16>(v3393)
  t437 = extract<15:8>(v3393)
  t438 = extract<63:56>(v3419)
  t439 = extract<55:48>(v3419)
  t440 = extract<47:40>(v3419)
  t441 = extract<39:32>(v3419)
  t442 = extract<31:24>(v3419)
  t443 = extract<23:16>(v3419)
  t444 = extract<15:8>(v3419)
  t445 = extract<63:56>(v3432)
  t446 = extract<55:48>(v3432)
  t447 = extract<47:40>(v3432)
  t448 = extract<39:32>(v3432)
  t449 = extract<31:24>(v3432)
  t450 = extract<23:16>(v3432)
  t451 = extract<15:8>(v3432)
  t452 = extract<63:56>(v3458)
  t453 = extract<55:48>(v3458)
  t454 = extract<47:40>(v3458)
  t455 = extract<39:32>(v3458)
  t456 = extract<31:24>(v3458)
  t457 = extract<23:16>(v3458)
  t458 = extract<15:8>(v3458)
  t459 = extract<63:56>(v3484)
  t460 = extract<55:48>(v3484)
  t461 = extract<47:40>(v3484)
  t462 = extract<39:32>(v3484)
  t463 = extract<31:24>(v3484)
  t464 = extract<23:16>(v3484)
  t465 = extract<15:8>(v3484)
  t466 = extract<63:56>(v3497)
  t467 = extract<55:48>(v3497)
  t468 = extract<47:40>(v3497)
  t469 = extract<39:32>(v3497)
  t470 = extract<31:24>(v3497)
  t471 = extract<23:16>(v3497)
  t472 = extract<15:8>(v3497)
  t473 = extract<63:56>(v3510)
  t474 = extract<55:48>(v3510)
  t475 = extract<47:40>(v3510)
  t476 = extract<39:32>(v3510)
  t477 = extract<31:24>(v3510)
  t478 = extract<23:16>(v3510)
  t479 = extract<15:8>(v3510)
  t480 = extract<7:0>(v3458)
  t481 = zext<?>(v3926)
  t482 = (0xafe3ff4c | v3927)
  t483 = extract<31:24>(v3930)
  t484 = extract<23:16>(v3930)
  t485 = extract<15:8>(v3930)
  t486 = extract<63:56>(v4310)
  t487 = extract<55:48>(v4310)
  t488 = extract<47:40>(v4310)
  t489 = extract<39:32>(v4310)
  t490 = extract<31:24>(v4310)
  t491 = extract<23:16>(v4310)
  t492 = extract<15:8>(v4310)
  t493 = (v4778 - v4785)
  t494 = (extract<31:0>(v4817) & extract<31:0>(v4710))
  t495 = extract<63:56>(v4841)
  t496 = extract<55:48>(v4841)
  t497 = extract<47:40>(v4841)
  t498 = extract<39:32>(v4841)
  t499 = extract<31:24>(v4841)
  t500 = extract<23:16>(v4841)
  t501 = extract<15:8>(v4841)
  t502 = extract<63:56>(v4459)
  t503 = extract<55:48>(v4459)
  t504 = extract<47:40>(v4459)
  t505 = extract<39:32>(v4459)
  t506 = extract<31:24>(v4459)
  t507 = extract<23:16>(v4459)
  t508 = extract<15:8>(v4459)
  t509 = extract<63:56>(v5093)
  t510 = extract<55:48>(v5093)
  t511 = extract<47:40>(v5093)
  t512 = extract<39:32>(v5093)
  t513 = extract<31:24>(v5093)
  t514 = extract<23:16>(v5093)
  t515 = extract<15:8>(v5093)
  t516 = (extract<31:0>(v6122) & 0x1)
  t517 = extract<63:56>(v6125)
  t518 = extract<55:48>(v6125)
  t519 = extract<47:40>(v6125)
  t520 = extract<39:32>(v6125)
  t521 = extract<31:24>(v6124)
  t522 = extract<23:16>(v6124)
  t523 = extract<15:8>(v6124)
  t524 = extract<63:56>(v6196)
  t525 = extract<55:48>(v6196)
  t526 = extract<47:40>(v6196)
  t527 = extract<39:32>(v6196)
  t528 = extract<31:24>(v6196)
  t529 = extract<23:16>(v6196)
  t530 = extract<15:8>(v6196)
  t531 = extract<63:56>(v6584)
  t532 = extract<55:48>(v6584)
  t533 = extract<47:40>(v6584)
  t534 = extract<39:32>(v6584)
  t535 = extract<31:24>(v6584)
  t536 = extract<23:16>(v6584)
  t537 = extract<15:8>(v6584)
  t538 = extract<63:56>(v6660)
  t539 = extract<55:48>(v6660)
  t540 = extract<47:40>(v6660)
  t541 = extract<39:32>(v6660)
  t542 = extract<31:24>(v6660)
  t543 = extract<23:16>(v6660)
  t544 = extract<15:8>(v6660)
  t545 = extract<63:56>(v6704)
  t546 = extract<55:48>(v6704)
  t547 = extract<47:40>(v6704)
  t548 = extract<39:32>(v6704)
  t549 = extract<31:24>(v6704)
  t550 = extract<23:16>(v6704)
  t551 = extract<15:8>(v6704)
  t552 = extract<63:56>(v7386)
  t553 = extract<55:48>(v7386)
  t554 = extract<47:40>(v7386)
  t555 = extract<39:32>(v7386)
  t556 = extract<31:24>(v7386)
  t557 = extract<23:16>(v7386)
  t558 = extract<15:8>(v7386)
  t559 = extract<31:0>(v7497)
  t560 = (v7499 & 0xac3270)
  t561 = (v7502 + v7502)
  t562 = extract<31:0>((v7497 + v7495))
  t563 = (v7519 & 0x1ffffff)
  t564 = -(v7510)
  t565 = (v7532 + extract<31:0>(v7497))
  t566 = (v7541 + 0xac3270)
  t567 = (v7550 & 0x1ffffff)
  t568 = (extract<31:0>(v7578) & 0x15aa7ba)
  t569 = (v7524 - 0xac3270)
  t570 = (v7559 - v7524)
  t571 = (extract<31:0>(v7569) + extract<31:0>(v7608))
  t572 = extract<31:0>((v7628 + v7636))
  t573 = (v7638 - v7585)
  t574 = (v7643 - extract<31:0>(v7625))
  t575 = (v7638 & 0x1ffffff)
  t576 = (v7652 & 0x1ffffff)
  t577 = (extract<31:0>(v7706) & 0x2574)
  t578 = (v7627 & 0x1ffffff)
  t579 = (extract<31:0>(v7735) & extract<31:0>(v7608))
  t580 = (v7679 - 0xad53dd)
  t581 = (extract<31:0>(v7760) | v7737)
  t582 = (v7687 - v7679)
  t583 = (v7585 | extract<31:0>(v7625))
  t584 = -(v7804)
  t585 = (v7812 & 0x1ffffff)
  t586 = (extract<31:0>(v7835) & extract<31:0>(v7625))
  t587 = (v7837 | extract<31:0>(v7785))
  t588 = (v7845 | v7713)
  t589 = (v7762 + extract<31:0>(v7697))
  t590 = (v7861 - v7853)
  t591 = (v7870 + 0x32ba)
  t592 = extract<63:56>(v8272)
  t593 = extract<55:48>(v8272)
  t594 = extract<47:40>(v8272)
  t595 = extract<39:32>(v8272)
  t596 = extract<31:24>(v8272)
  t597 = extract<23:16>(v8272)
  t598 = extract<15:8>(v8272)
  t599 = extract<63:56>(v8770)
  t600 = extract<55:48>(v8770)
  t601 = extract<47:40>(v8770)
  t602 = extract<39:32>(v8770)
  t603 = extract<31:24>(v8770)
  t604 = extract<23:16>(v8770)
  t605 = extract<15:8>(v8770)
  t606 = extract<63:56>(v8161)
  t607 = extract<55:48>(v8161)
  t608 = extract<47:40>(v8161)
  t609 = extract<39:32>(v8161)
  t610 = extract<31:24>(v8161)
  t611 = extract<23:16>(v8161)
  t612 = extract<15:8>(v8161)
  t613 = extract<31:0>(v8918)
  t614 = (v8925 | 0x7)
  t615 = (v8940 - v8938)
  t616 = (extract<31:0>(v8962) + extract<31:0>(v8918))
  t617 = (v8940 - v8973)
  t618 = (v8964 - (v8928 + zext<?>(v8984)))
  t619 = (v8990 + 0x7)
  t620 = extract<63:56>(v9099)
  t621 = extract<55:48>(v9099)
  t622 = extract<47:40>(v9099)
  t623 = extract<39:32>(v9099)
  t624 = extract<31:24>(v9099)
  t625 = extract<23:16>(v9099)
  t626 = extract<15:8>(v9099)
  t627 = extract<63:56>(v9308)
  t628 = extract<55:48>(v9308)
  t629 = extract<47:40>(v9308)
  t630 = extract<39:32>(v9308)
  t631 = extract<31:24>(v9308)
  t632 = extract<23:16>(v9308)
  t633 = extract<15:8>(v9308)
  t634 = extract<63:56>(v9376)
  t635 = extract<55:48>(v9376)
  t636 = extract<47:40>(v9376)
  t637 = extract<39:32>(v9376)
  t638 = extract<31:24>(v9376)
  t639 = extract<23:16>(v9376)
  t640 = extract<15:8>(v9376)
  t641 = extract<63:56>(v9424)
  t642 = extract<55:48>(v9424)
  t643 = extract<47:40>(v9424)
  t644 = extract<39:32>(v9424)
  t645 = extract<31:24>(v9424)
  t646 = extract<23:16>(v9424)
  t647 = extract<15:8>(v9424)
  t648 = extract<31:0>(v9439)
  t649 = (v9441 & 0x7eb92)
  t650 = (extract<31:0>(v9494) & 0x311a32b9)
  t651 = (v9476 - v9460)
  t652 = (extract<31:0>(v9485) + zext<?>(v9511))
  t653 = (v9476 - v9526)
  t654 = (v9517 - (v9501 + zext<?>(v9535)))
  t655 = (v9541 + 0x588d195c)
  t656 = extract<63:56>(v9633)
  t657 = extract<55:48>(v9633)
  t658 = extract<47:40>(v9633)
  t659 = extract<39:32>(v9633)
  t660 = extract<31:24>(v9633)
  t661 = extract<23:16>(v9633)
  t662 = extract<15:8>(v9633)
  t663 = extract<63:56>(v9648)
  t664 = extract<55:48>(v9648)
  t665 = extract<47:40>(v9648)
  t666 = extract<39:32>(v9648)
  t667 = extract<31:24>(v9648)
  t668 = extract<23:16>(v9648)
  t669 = extract<15:8>(v9648)
  t670 = extract<63:56>(v9671)
  t671 = extract<55:48>(v9671)
  t672 = extract<47:40>(v9671)
  t673 = extract<39:32>(v9671)
  t674 = extract<31:24>(v9671)
  t675 = extract<23:16>(v9671)
  t676 = extract<15:8>(v9671)
  t677 = extract<63:56>(v9694)
  t678 = extract<55:48>(v9694)
  t679 = extract<47:40>(v9694)
  t680 = extract<39:32>(v9694)
  t681 = extract<31:24>(v9694)
  t682 = extract<23:16>(v9694)
  t683 = extract<15:8>(v9694)
  t684 = extract<63:56>(v9750)
  t685 = extract<55:48>(v9750)
  t686 = extract<47:40>(v9750)
  t687 = extract<39:32>(v9750)
  t688 = extract<31:24>(v9750)
  t689 = extract<23:16>(v9750)
  t690 = extract<15:8>(v9750)
  t691 = extract<63:56>(v9846)
  t692 = extract<55:48>(v9846)
  t693 = extract<47:40>(v9846)
  t694 = extract<39:32>(v9846)
  t695 = extract<31:24>(v9846)
  t696 = extract<23:16>(v9846)
  t697 = extract<15:8>(v9846)
  t698 = extract<63:56>(v9824)
  t699 = extract<55:48>(v9824)
  t700 = extract<47:40>(v9824)
  t701 = extract<39:32>(v9824)
  t702 = extract<31:24>(v9824)
  t703 = extract<23:16>(v9824)
  t704 = extract<15:8>(v9824)
  t705 = extract<63:56>(v9967)
  t706 = extract<55:48>(v9967)
  t707 = extract<47:40>(v9967)
  t708 = extract<39:32>(v9967)
  t709 = extract<31:24>(v9967)
  t710 = extract<23:16>(v9967)
  t711 = extract<15:8>(v9967)
  t712 = extract<63:56>(v9982)
  t713 = extract<55:48>(v9982)
  t714 = extract<47:40>(v9982)
  t715 = extract<39:32>(v9982)
  t716 = extract<31:24>(v9982)
  t717 = extract<23:16>(v9982)
  t718 = extract<15:8>(v9982)
  t719 = extract<63:56>(v10135)
  t720 = extract<55:48>(v10135)
  t721 = extract<47:40>(v10135)
  t722 = extract<39:32>(v10135)
  t723 = extract<31:24>(v10135)
  t724 = extract<23:16>(v10135)
  t725 = extract<15:8>(v10135)
  t726 = extract<63:56>(v10341)
  t727 = extract<55:48>(v10341)
  t728 = extract<47:40>(v10341)
  t729 = extract<39:32>(v10341)
  t730 = extract<31:24>(v10341)
  t731 = extract<23:16>(v10341)
  t732 = extract<15:8>(v10341)
  t733 = (0xc8 | extract<7:0>(v10216))
  t734 = zext<?>(v10436)
  t735 = extract<63:56>(v10459)
  t736 = extract<55:48>(v10459)
  t737 = extract<47:40>(v10459)
  t738 = extract<39:32>(v10459)
  t739 = extract<31:24>(v10459)
  t740 = extract<23:16>(v10459)
  t741 = extract<15:8>(v10459)
  t742 = extract<63:56>(v10494)
  t743 = extract<55:48>(v10494)
  t744 = extract<47:40>(v10494)
  t745 = extract<39:32>(v10494)
  t746 = extract<31:24>(v10494)
  t747 = extract<23:16>(v10494)
  t748 = extract<15:8>(v10494)
  t749 = extract<63:56>(v10625)
  t750 = extract<55:48>(v10625)
  t751 = extract<47:40>(v10625)
  t752 = extract<39:32>(v10625)
  t753 = extract<31:24>(v10625)
  t754 = extract<23:16>(v10625)
  t755 = extract<15:8>(v10625)
  t756 = extract<63:56>(v10708)
  t757 = extract<55:48>(v10708)
  t758 = extract<47:40>(v10708)
  t759 = extract<39:32>(v10708)
  t760 = extract<31:24>(v10708)
  t761 = extract<23:16>(v10708)
  t762 = extract<15:8>(v10708)
  t763 = extract<63:56>(v10737)
  t764 = extract<55:48>(v10737)
  t765 = extract<47:40>(v10737)
  t766 = extract<39:32>(v10737)
  t767 = extract<31:24>(v10737)
  t768 = extract<23:16>(v10737)
  t769 = extract<15:8>(v10737)
  t770 = extract<63:56>(v10954)
  t771 = extract<55:48>(v10954)
  t772 = extract<47:40>(v10954)
  t773 = extract<39:32>(v10954)
  t774 = extract<31:24>(v10954)
  t775 = extract<23:16>(v10954)
  t776 = extract<15:8>(v10954)
  t777 = extract<63:56>(v10962)
  t778 = extract<55:48>(v10962)
  t779 = extract<47:40>(v10962)
  t780 = extract<39:32>(v10962)
  t781 = extract<31:24>(v10962)
  t782 = extract<23:16>(v10962)
  t783 = extract<15:8>(v10962)
  t784 = extract<63:56>(v10994)
  t785 = extract<55:48>(v10994)
  t786 = extract<47:40>(v10994)
  t787 = extract<39:32>(v10994)
  t788 = extract<31:24>(v10994)
  t789 = extract<23:16>(v10994)
  t790 = extract<15:8>(v10994)
  t791 = extract<63:56>(v10992)
  t792 = extract<55:48>(v10992)
  t793 = extract<47:40>(v10992)
  t794 = extract<39:32>(v10992)
  t795 = extract<31:24>(v10992)
  t796 = extract<23:16>(v10992)
  t797 = extract<15:8>(v10992)
  t798 = extract<63:56>(v10948)
  t799 = extract<55:48>(v10948)
  t800 = extract<47:40>(v10948)
  t801 = extract<39:32>(v10948)
  t802 = extract<31:24>(v10948)
  t803 = extract<23:16>(v10948)
  t804 = extract<15:8>(v10948)
  t805 = extract<7:0>(v11174)
  t806 = (0x2 * extract<7:0>(v11174))
  t807 = (0x3 * extract<7:0>(v11174))
  t808 = (0x4 * extract<7:0>(v11174))
  t809 = (0x5 * extract<7:0>(v11174))
  t810 = (0x6 * extract<7:0>(v11174))
  t811 = (0x7 * extract<7:0>(v11174))
  t812 = (0x8 * extract<7:0>(v11174))
  t813 = (0x9 * extract<7:0>(v11174))
  t814 = (0xa * extract<7:0>(v11174))
  t815 = (0xb * extract<7:0>(v11174))
  t816 = (0xc * extract<7:0>(v11174))
  t817 = (0xd * extract<7:0>(v11174))
  t818 = (0xe * extract<7:0>(v11174))
  t819 = (0xf * extract<7:0>(v11174))
  t820 = (0x10 * extract<7:0>(v11174))
  t821 = (0x11 * extract<7:0>(v11174))
  t822 = (0x12 * extract<7:0>(v11174))
  t823 = (0x13 * extract<7:0>(v11174))
  t824 = (0x14 * extract<7:0>(v11174))
  t825 = (0x15 * extract<7:0>(v11174))
  t826 = (0x16 * extract<7:0>(v11174))
  t827 = (0x17 * extract<7:0>(v11174))
  t828 = (0x18 * extract<7:0>(v11174))
  t829 = (0x19 * extract<7:0>(v11174))
  t830 = (0x1a * extract<7:0>(v11174))
  t831 = (0x1b * extract<7:0>(v11174))
  t832 = (0x1c * extract<7:0>(v11174))
  t833 = (0x1d * extract<7:0>(v11174))
  t834 = (0x1e * extract<7:0>(v11174))
  t835 = (0x1f * extract<7:0>(v11174))
  t836 = (0x20 * extract<7:0>(v11174))
  t837 = (0x21 * extract<7:0>(v11174))
  t838 = (0x22 * extract<7:0>(v11174))
  t839 = (0x23 * extract<7:0>(v11174))
  t840 = (0x24 * extract<7:0>(v11174))
  t841 = (0x25 * extract<7:0>(v11174))
  t842 = (0x26 * extract<7:0>(v11174))
  t843 = (0x27 * extract<7:0>(v11174))
  t844 = (0x28 * extract<7:0>(v11174))
  t845 = (0x29 * extract<7:0>(v11174))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423e7252: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1404ae8fa: mov rbp, rsp
    rbp = v2770;

    // 0x1404ae904: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1404ae90c: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1404ae93f: mov r13, rdx
    r13 = v2843;

    // 0x1404ae942: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1404ae961: mov rsi, r14
    rsi = v2860;

    // 0x1404ae971: mov r8, rdx
    r8 = v2847;

    // 0x1404ae974: mov rbx, rdx
    rbx = v2847;

    // 0x1404ae977: xor r8, rdi
    r8 = v2878;

    // 0x1404ae97e: mov rcx, r8
    rcx = v2891;

    // 0x1404ae985: mov r10, r8
    r10 = v2891;

    // 0x1404ae9ad: mov rdi, rbx
    rdi = v2882;

    // 0x1404ae9b0: mov r15, rbx
    r15 = v2882;

    // 0x1404ae9b3: xor rdi, rsi
    rdi = v2941;

    // 0x1404ae9ba: mov rcx, rdi
    rcx = v2954;

    // 0x1404ae9c1: mov r8, rdi
    r8 = v2954;

    // 0x1404ae9d5: mov rbx, r10
    rbx = v2937;

    // 0x1404ae9ef: mov r8, r15
    r8 = v2945;

    // 0x1404ae9f6: xor r8, rsi
    r8 = v3012;

    // 0x1404ae9fd: mov rcx, r8
    rcx = v3034;

    // 0x1404aea04: mov r10, r8
    r10 = v3034;

    // 0x1404aea2e: or rcx, rdi
    rcx = v3005;

    // 0x1404aea3f: mov r8, r15
    r8 = v2945;

    // 0x1404aea42: xor r8, rdi
    r8 = v3117;

    // 0x1404aea49: mov rcx, r8
    rcx = v3128;

    // 0x1404aea50: mov r10, r8
    r10 = v3128;

    // 0x1404aea57: shr r10, cl
    r10 = v3143;

    // 0x1404aea83: mov rcx, r9
    rcx = v2792;

    // 0x1404aeaa0: imul rdx, rdi
    rdx = v2922;

    // 0x1404aeacb: imul rax, rdi
    rax = v3279;

    // 0x1404aeae3: mov r10, r13
    r10 = v2845;

    // 0x1404aeaee: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1404aeaf9: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1404aeb05: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1404aeb17: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1404aeb20: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1404aeb2f: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1404aeb3e: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1404aeb4d: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1404aeb6b: mov r13, qword ptr [r12 + 0x120]
    r13 = v2057;

    // 0x1404aeb89: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1404aeb95: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1404aeba4: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1404aebc9: mov rdx, r14
    rdx = v2860;

    // 0x1404aebec: imul rsi, rdi
    rsi = v3561;

    // 0x1404aec28: mov rdx, r14
    rdx = v2860;

    // 0x1404aec4b: imul rsi, rdi
    rsi = v3661;

    // 0x1404aec5f: mov rdx, r14
    rdx = v2860;

    // 0x1404aec82: imul rsi, rdi
    rsi = v3720;

    // 0x1404aec9a: mov rdx, r14
    rdx = v2860;

    // 0x1404aecbd: imul rsi, rdi
    rsi = v3790;

    // 0x1404aecd5: mov rdx, r14
    rdx = v2860;

    // 0x1404aecf8: imul rsi, rdi
    rsi = v3860;

    // 0x1404aed12: movzx eax, r13b
    rax = t1;

    // 0x1404aed16: or edx, eax
    rdx = t2;

    // 0x1404aed28: mov rdx, r14
    rdx = v2860;

    // 0x1404aed4b: imul rsi, rdi
    rsi = v3966;

    // 0x1404aed70: mov rdx, r14
    rdx = v2860;

    // 0x1404aed93: imul rsi, rdi
    rsi = v4063;

    // 0x1404aedab: mov rdx, r14
    rdx = v2860;

    // 0x1404aedce: imul rsi, rdi
    rsi = v4133;

    // 0x1404aedea: mov rdx, r14
    rdx = v2860;

    // 0x1404aee0d: imul rsi, rdi
    rsi = v4214;

    // 0x1404aee28: mov r8, qword ptr [rbp - 0x118]
    r8 = v3432;

    // 0x1404aee2f: mov rax, r8
    rax = v4269;

    // 0x1404aee32: sub rax, rbx
    rax = t3;

    // 0x1404aee3f: add r13, rax
    r13 = t4;

    // 0x1404aee4b: mov rax, qword ptr [rbp - 0x50]
    rax = v3380;

    // 0x1404aee4f: shr rax, cl
    rax = v4308;

    // 0x1404aee63: mov rdx, r8
    rdx = v4269;

    // 0x1404aee66: xor rdx, r9
    rdx = t5;

    // 0x1404aee69: imul rdx, r9
    rdx = t6;

    // 0x1404aee6d: mov rcx, rdx
    rcx = v4339;

    // 0x1404aee70: shr rcx, 0x3c
    rcx = t7;

    // 0x1404aee74: mov rax, rdx
    rax = v4339;

    // 0x1404aee77: shr rax, 0x20
    rax = t8;

    // 0x1404aee7b: shr rax, cl
    rax = t9;

    // 0x1404aee8f: mov r12, r8
    r12 = v4269;

    // 0x1404aee92: xor r12, rdi
    r12 = t10;

    // 0x1404aee95: imul r12, rdi
    r12 = t11;

    // 0x1404aee99: mov rcx, r12
    rcx = v4390;

    // 0x1404aee9c: shr rcx, 0x3c
    rcx = t12;

    // 0x1404aeea0: mov rsi, r12
    rsi = v4390;

    // 0x1404aeea3: shr rsi, 0x20
    rsi = t13;

    // 0x1404aeea7: shr rsi, cl
    rsi = t14;

    // 0x1404aeeaa: xor rax, rdx
    rax = t15;

    // 0x1404aeead: imul rax, r9
    rax = t16;

    // 0x1404aeeb1: xor rsi, r12
    rsi = t17;

    // 0x1404aeeb4: imul rsi, rdi
    rsi = t18;

    // 0x1404aeeb8: xor rax, rsi
    rax = t19;

    // 0x1404aeec5: xor r9, rax
    r9 = t20;

    // 0x1404aeed2: mov r12, r8
    r12 = v4269;

    // 0x1404aeed5: mov rdi, r8
    rdi = v4269;

    // 0x1404aeed8: xor rdi, rax
    rdi = t21;

    // 0x1404aeedb: imul rdi, rax
    rdi = t22;

    // 0x1404aeedf: mov rcx, rdi
    rcx = v4470;

    // 0x1404aeee2: shr rcx, 0x3c
    rcx = t23;

    // 0x1404aeee6: mov r8, rdi
    r8 = v4470;

    // 0x1404aeee9: shr r8, 0x20
    r8 = t24;

    // 0x1404aeeed: shr r8, cl
    r8 = t25;

    // 0x1404aeef0: xor r8, rdi
    r8 = t26;

    // 0x1404aeef3: imul r8, rax
    r8 = t27;

    // 0x1404aeef7: xor r8, rsi
    r8 = t28;

    // 0x1404aef04: xor rcx, r8
    rcx = t29;

    // 0x1404aef07: mov r8, qword ptr [rbp - 0x40]
    r8 = v2845;

    // 0x1404aef0b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3591;

    // 0x1404aef1a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3750;

    // 0x1404aef26: mov rdi, qword ptr [rbp - 8]
    rdi = v3820;

    // 0x1404aef32: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3890;

    // 0x1404aef3e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3996;

    // 0x1404aef4a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4093;

    // 0x1404aef56: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4174;

    // 0x1404aef94: or rcx, r9
    rcx = t30;

    // 0x1404aef97: sete al
    rax = t31;

    // 0x1404aefa4: mov rdi, r12
    rdi = v4459;

    // 0x1404aefa7: xor rdi, r10
    rdi = t32;

    // 0x1404aefaa: imul rdi, r10
    rdi = t33;

    // 0x1404aefae: mov rcx, rdi
    rcx = v4723;

    // 0x1404aefb1: shr rcx, 0x3c
    rcx = t34;

    // 0x1404aefb5: mov r8, rdi
    r8 = v4723;

    // 0x1404aefb8: shr r8, 0x20
    r8 = t35;

    // 0x1404aefbc: shr r8, cl
    r8 = t36;

    // 0x1404aefc6: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3621;

    // 0x1404aefd1: xor r8, rdi
    r8 = t37;

    // 0x1404aefd4: imul r8, r10
    r8 = t38;

    // 0x1404aefd8: xor r8, rsi
    r8 = t39;

    // 0x1404aefea: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2945;

    // 0x1404aeff2: mov r15, r9
    r15 = v4752;

    // 0x1404aeff5: sete dl
    rdx = t40;

    // 0x1404aeff8: and edx, eax
    rdx = t41;

    // 0x1404aeffa: imul rdx, r13
    rdx = t42;

    // 0x1404af00b: add rax, rdx
    rax = t43;

    // 0x1404af022: mov rax, r14
    rax = v2860;

    // 0x1404af03a: mov r13, rcx
    r13 = v4802;

    // 0x1404af04a: mov rax, r13
    rax = v4893;

    // 0x1404af04d: xor rax, rsi
    rax = v4900;

    // 0x1404af054: mov rcx, rax
    rcx = v4911;

    // 0x1404af05b: mov rdx, rax
    rdx = v4911;

    // 0x1404af072: mov r10, r13
    r10 = v4893;

    // 0x1404af075: xor r10, r8
    r10 = v4947;

    // 0x1404af07c: mov rcx, r10
    rcx = v4958;

    // 0x1404af083: mov rax, r10
    rax = v4958;

    // 0x1404af0be: mov rsi, r13
    rsi = v4893;

    // 0x1404af0c1: xor rsi, rdx
    rsi = v5038;

    // 0x1404af0c8: mov rcx, rsi
    rcx = v5049;

    // 0x1404af0cf: mov r8, rsi
    r8 = v5049;

    // 0x1404af0d9: mov rcx, r15
    rcx = v4815;

    // 0x1404af0dc: mov r10, qword ptr [rbp - 0x18]
    r10 = v4540;

    // 0x1404af0e4: mov r10, qword ptr [rbp - 0x20]
    r10 = v3484;

    // 0x1404af0e8: mov r15, qword ptr [rbp - 8]
    r15 = v4557;

    // 0x1404af0f0: mov r12, rcx
    r12 = v5078;

    // 0x1404af118: or rcx, rbx
    rcx = v5018;

    // 0x1404af128: mov r8, r13
    r8 = v4893;

    // 0x1404af12b: xor r8, rsi
    r8 = v5173;

    // 0x1404af132: mov rcx, r8
    rcx = v5184;

    // 0x1404af139: mov r10, r8
    r10 = v5184;

    // 0x1404af175: imul rdi, rcx
    rdi = v4881;

    // 0x1404af1c4: imul rcx, rdx
    rcx = v5363;

    // 0x1404af1dc: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4574;

    // 0x1404af1e0: mov ebx, dword ptr [rbp - 0x38]
    rbx = t2;

    // 0x1404af224: imul r10, qword ptr [rbp - 0x68]
    r10 = v5459;

    // 0x1404af236: sub rsi, r8
    rsi = v5491;

    // 0x1404af250: add rdi, r8
    rdi = v5525;

    // 0x1404af253: mov r10, qword ptr [rbp - 0x40]
    r10 = v2845;

    // 0x1404af25b: add rdi, r9
    rdi = v5533;

    // 0x1404af26f: mov r12, r11
    r12 = v2794;

    // 0x1404af292: imul rcx, rdx
    rcx = v5596;

    // 0x1404af2ca: sub rsi, r8
    rsi = v5656;

    // 0x1404af2e1: add rcx, r8
    rcx = v5682;

    // 0x1404af2f5: add rsi, r9
    rsi = v5700;

    // 0x1404af309: xor r13, r9
    r13 = v5731;

    // 0x1404af310: mov rcx, r13
    rcx = v5740;

    // 0x1404af317: mov rsi, r13
    rsi = v5740;

    // 0x1404af324: mov r14, rsi
    r14 = v5769;

    // 0x1404af331: mov r11, qword ptr [rbp - 0x50]
    r11 = v3380;

    // 0x1404af335: mov r10, r11
    r10 = v5780;

    // 0x1404af338: xor r10, rsi
    r10 = t44;

    // 0x1404af33b: imul r10, rsi
    r10 = t45;

    // 0x1404af33f: mov rcx, r10
    rcx = v5791;

    // 0x1404af342: shr rcx, 0x3c
    rcx = t46;

    // 0x1404af346: mov r8, r10
    r8 = v5791;

    // 0x1404af349: shr r8, 0x20
    r8 = t47;

    // 0x1404af34d: shr r8, cl
    r8 = t48;

    // 0x1404af35b: xor r8, r10
    r8 = t49;

    // 0x1404af35e: imul r8, rsi
    r8 = t50;

    // 0x1404af36c: mov r9, r11
    r9 = v5780;

    // 0x1404af36f: xor r9, rsi
    r9 = t51;

    // 0x1404af372: imul r9, rsi
    r9 = t52;

    // 0x1404af376: mov rcx, r9
    rcx = v5864;

    // 0x1404af379: shr rcx, 0x3c
    rcx = t53;

    // 0x1404af37d: mov rax, r9
    rax = v5864;

    // 0x1404af380: shr rax, 0x20
    rax = t54;

    // 0x1404af384: shr rax, cl
    rax = t55;

    // 0x1404af387: xor rax, r9
    rax = t56;

    // 0x1404af38a: imul rax, rsi
    rax = t57;

    // 0x1404af38e: xor r8, rax
    r8 = t58;

    // 0x1404af39b: mov r9, r11
    r9 = v5780;

    // 0x1404af39e: mov rbx, r11
    rbx = v5780;

    // 0x1404af3a1: xor r9, rsi
    r9 = t59;

    // 0x1404af3a4: imul r9, rsi
    r9 = t60;

    // 0x1404af3a8: mov rcx, r9
    rcx = v5924;

    // 0x1404af3ab: shr rcx, 0x3c
    rcx = t61;

    // 0x1404af3af: mov r11, r9
    r11 = v5924;

    // 0x1404af3b2: shr r11, 0x20
    r11 = t62;

    // 0x1404af3b6: shr r11, cl
    r11 = t63;

    // 0x1404af3c3: xor rcx, r8
    rcx = t64;

    // 0x1404af3c6: xor r11, r9
    r11 = t65;

    // 0x1404af3c9: imul r11, rsi
    r11 = t66;

    // 0x1404af3cd: xor r11, rax
    r11 = t67;

    // 0x1404af3da: xor r10, r11
    r10 = t68;

    // 0x1404af3dd: or r10, rcx
    r10 = t69;

    // 0x1404af3ea: mov r8, rbx
    r8 = v5915;

    // 0x1404af3ed: xor r8, rsi
    r8 = t70;

    // 0x1404af3f0: imul r8, rsi
    r8 = t71;

    // 0x1404af3f4: mov rcx, r8
    rcx = v6007;

    // 0x1404af3f7: shr rcx, 0x3c
    rcx = t72;

    // 0x1404af3fb: mov r9, r8
    r9 = v6007;

    // 0x1404af3fe: shr r9, 0x20
    r9 = t73;

    // 0x1404af402: shr r9, cl
    r9 = t74;

    // 0x1404af405: xor r9, r8
    r9 = t75;

    // 0x1404af408: imul r9, rsi
    r9 = t76;

    // 0x1404af40c: xor r9, rax
    r9 = t77;

    // 0x1404af419: xor rcx, r9
    rcx = t78;

    // 0x1404af429: mov r13, qword ptr [rbp - 0x18]
    r13 = v5265;

    // 0x1404af42d: imul r9, r13
    r9 = v6065;

    // 0x1404af447: imul r8, rsi
    r8 = v6101;

    // 0x1404af44b: or rcx, r10
    rcx = t79;

    // 0x1404af453: sete cl
    rcx = t80;

    // 0x1404af456: and ecx, edx
    rcx = t81;

    // 0x1404af458: mov rdi, rcx
    rdi = v6125;

    // 0x1404af469: mov rsi, rbx
    rsi = v5915;

    // 0x1404af46c: xor rsi, rdx
    rsi = t82;

    // 0x1404af46f: imul rsi, rdx
    rsi = t83;

    // 0x1404af473: mov rcx, rsi
    rcx = v6156;

    // 0x1404af476: shr rcx, 0x3c
    rcx = t84;

    // 0x1404af47a: mov r10, rsi
    r10 = v6156;

    // 0x1404af47d: shr r10, 0x20
    r10 = t85;

    // 0x1404af481: shr r10, cl
    r10 = t86;

    // 0x1404af484: xor r10, rsi
    r10 = t87;

    // 0x1404af487: imul r10, rdx
    r10 = t88;

    // 0x1404af48b: xor r10, rax
    r10 = t89;

    // 0x1404af498: mov rcx, r10
    rcx = v6196;

    // 0x1404af49b: sub rcx, r8
    rcx = t90;

    // 0x1404af4a8: add rbx, rcx
    rbx = t91;

    // 0x1404af4b5: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3393;

    // 0x1404af4bc: mov r9, r10
    r9 = v6244;

    // 0x1404af4bf: xor r9, rsi
    r9 = t92;

    // 0x1404af4c2: imul r9, rsi
    r9 = t93;

    // 0x1404af4c6: mov rcx, r9
    rcx = v6255;

    // 0x1404af4c9: shr rcx, 0x3c
    rcx = t94;

    // 0x1404af4cd: mov rdx, r9
    rdx = v6255;

    // 0x1404af4d0: shr rdx, 0x20
    rdx = t95;

    // 0x1404af4d4: shr rdx, cl
    rdx = t96;

    // 0x1404af4d7: imul rbx, rdi
    rbx = t97;

    // 0x1404af4db: add rbx, r8
    rbx = t98;

    // 0x1404af4de: xor rdx, r9
    rdx = t99;

    // 0x1404af4e1: imul rdx, rsi
    rdx = t100;

    // 0x1404af4ef: mov r9, r10
    r9 = v6244;

    // 0x1404af4f2: xor r9, rsi
    r9 = t101;

    // 0x1404af4f5: imul r9, rsi
    r9 = t102;

    // 0x1404af4f9: mov rcx, r9
    rcx = v6318;

    // 0x1404af4fc: shr rcx, 0x3c
    rcx = t103;

    // 0x1404af500: mov r8, r9
    r8 = v6318;

    // 0x1404af503: shr r8, 0x20
    r8 = t104;

    // 0x1404af507: shr r8, cl
    r8 = t105;

    // 0x1404af50a: xor r8, r9
    r8 = t106;

    // 0x1404af50d: imul r8, rsi
    r8 = t107;

    // 0x1404af511: xor rdx, r8
    rdx = t108;

    // 0x1404af51e: mov r9, r10
    r9 = v6244;

    // 0x1404af521: mov r11, r10
    r11 = v6244;

    // 0x1404af524: xor r9, rsi
    r9 = t109;

    // 0x1404af527: imul r9, rsi
    r9 = t110;

    // 0x1404af52b: mov rcx, r9
    rcx = v6378;

    // 0x1404af52e: shr rcx, 0x3c
    rcx = t111;

    // 0x1404af532: mov r10, r9
    r10 = v6378;

    // 0x1404af535: shr r10, 0x20
    r10 = t112;

    // 0x1404af539: shr r10, cl
    r10 = t113;

    // 0x1404af546: xor rcx, rdx
    rcx = t114;

    // 0x1404af549: xor r10, r9
    r10 = t115;

    // 0x1404af54c: imul r10, rsi
    r10 = t116;

    // 0x1404af550: xor r10, r8
    r10 = t117;

    // 0x1404af55d: xor r9, r10
    r9 = t118;

    // 0x1404af560: or r9, rcx
    r9 = t119;

    // 0x1404af56d: mov rsi, r11
    rsi = v6369;

    // 0x1404af570: xor rsi, rdx
    rsi = t120;

    // 0x1404af573: imul rsi, rdx
    rsi = t121;

    // 0x1404af577: mov rcx, rsi
    rcx = v6461;

    // 0x1404af57a: shr rcx, 0x3c
    rcx = t122;

    // 0x1404af57e: mov r10, rsi
    r10 = v6461;

    // 0x1404af581: shr r10, 0x20
    r10 = t123;

    // 0x1404af585: shr r10, cl
    r10 = t124;

    // 0x1404af588: xor r10, rsi
    r10 = t125;

    // 0x1404af58b: imul r10, rdx
    r10 = t126;

    // 0x1404af58f: xor r10, r8
    r10 = t127;

    // 0x1404af59c: xor rcx, r10
    rcx = t128;

    // 0x1404af5af: sub rdx, rbx
    rdx = t129;

    // 0x1404af5c0: or rcx, r9
    rcx = t130;

    // 0x1404af5c3: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4023;

    // 0x1404af5d1: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4591;

    // 0x1404af5d9: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4310;

    // 0x1404af5e0: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4608;

    // 0x1404af5e8: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4662;

    // 0x1404af5ef: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4625;

    // 0x1404af5f7: sete sil
    rsi = t131;

    // 0x1404af5fb: mov r10, rsi
    r10 = v6614;

    // 0x1404af608: mov r9, r11
    r9 = v6369;

    // 0x1404af60b: xor r9, rsi
    r9 = t132;

    // 0x1404af60e: imul r9, rsi
    r9 = t133;

    // 0x1404af612: mov rcx, r9
    rcx = v6629;

    // 0x1404af615: shr rcx, 0x3c
    rcx = t134;

    // 0x1404af619: mov r11, r9
    r11 = v6629;

    // 0x1404af61c: shr r11, 0x20
    r11 = t135;

    // 0x1404af620: shr r11, cl
    r11 = t136;

    // 0x1404af623: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4681;

    // 0x1404af627: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4841;

    // 0x1404af635: mov rax, r10
    rax = v6673;

    // 0x1404af63c: xor r11, r9
    r11 = t137;

    // 0x1404af63f: imul r11, rsi
    r11 = t138;

    // 0x1404af643: xor r11, r8
    r11 = t139;

    // 0x1404af64d: mov r9, r11
    r9 = v6704;

    // 0x1404af650: sub r9, rbx
    r9 = t140;

    // 0x1404af653: sub r9, rdx
    r9 = v6724;

    // 0x1404af660: mov r10, qword ptr [rbp - 0x78]
    r10 = v3367;

    // 0x1404af664: mov r11, r10
    r11 = v6742;

    // 0x1404af66e: mov rcx, r11
    rcx = v6753;

    // 0x1404af675: mov r8, r11
    r8 = v6753;

    // 0x1404af689: add rdi, r9
    rdi = t141;

    // 0x1404af69d: mov r11, r10
    r11 = v6742;

    // 0x1404af6a7: mov rcx, r11
    rcx = v6814;

    // 0x1404af6ae: mov rsi, r11
    rsi = v6814;

    // 0x1404af6cc: mov r11, r10
    r11 = v6742;

    // 0x1404af6d6: mov rcx, r11
    rcx = v6872;

    // 0x1404af6dd: mov r15, r11
    r15 = v6872;

    // 0x1404af718: mov r15, r10
    r15 = v6742;

    // 0x1404af71b: mov r9, r10
    r9 = v6742;

    // 0x1404af725: mov rcx, r9
    rcx = v6957;

    // 0x1404af72c: mov r11, r9
    r11 = v6957;

    // 0x1404af751: mov r10, qword ptr [rbp - 0x40]
    r10 = v2845;

    // 0x1404af75f: add r9, rbx
    r9 = v6288;

    // 0x1404af76c: sub r11, r9
    r11 = t142;

    // 0x1404af784: mov rax, rsi
    rax = v7079;

    // 0x1404af791: mov r14, r15
    r14 = v6946;

    // 0x1404af79b: mov rcx, r14
    rcx = v7094;

    // 0x1404af7a2: mov r15, r14
    r15 = v7094;

    // 0x1404af7b6: sub r15, rbx
    r15 = t143;

    // 0x1404af7b9: sub r15, rdx
    r15 = v7141;

    // 0x1404af7bc: sub r15, rdi
    r15 = v7149;

    // 0x1404af7bf: sub r15, r11
    r15 = v7157;

    // 0x1404af7cc: add r8, r15
    r8 = t144;

    // 0x1404af7cf: mov r15, rax
    r15 = v7081;

    // 0x1404af7d2: mov rax, r10
    rax = v7017;

    // 0x1404af7dc: mov r10, qword ptr [rbp - 0x68]
    r10 = v3189;

    // 0x1404af7f1: mov rax, qword ptr [rbp - 0x58]
    rax = v2945;

    // 0x1404af7f5: xor rax, rsi
    rax = v7225;

    // 0x1404af7fc: mov rcx, rax
    rcx = v7236;

    // 0x1404af803: mov r14, rax
    r14 = v7236;

    // 0x1404af822: sub r14, rbx
    r14 = t145;

    // 0x1404af825: sub r14, rdx
    r14 = v7294;

    // 0x1404af828: sub r14, rdi
    r14 = v7302;

    // 0x1404af82f: sub r14, r11
    r14 = v7310;

    // 0x1404af832: sub r14, r8
    r14 = v7322;

    // 0x1404af83f: add rax, r14
    rax = t146;

    // 0x1404af842: add r9, qword ptr [rbp - 0x110]
    r9 = t147;

    // 0x1404af849: add r9, r11
    r9 = v7348;

    // 0x1404af84c: add r9, r8
    r9 = v7356;

    // 0x1404af859: add rcx, r9
    rcx = t148;

    // 0x1404af860: add rcx, rax
    rcx = v7374;

    // 0x1404af8b6: imul r9, qword ptr [rbp - 0x90]
    r9 = t149;

    // 0x1404af8be: sub r9, rcx
    r9 = t150;

    // 0x1404af8c1: imul r9, r13
    r9 = v7475;

    // 0x1404af8c5: add r9, rcx
    r9 = t151;

    // 0x1404af8cd: mov r10, qword ptr [rbp - 0x88]
    r10 = v3497;

    // 0x1404af8d4: mov ecx, r10d
    rcx = t152;

    // 0x1404af8d7: and ecx, eax
    rcx = t153;

    // 0x1404af8d9: add ecx, ecx
    rcx = t154;

    // 0x1404af8db: lea r11d, [r10 + rax]
    r11 = t155;

    // 0x1404af8e4: and r11d, esi
    r11 = t156;

    // 0x1404af8e7: neg ecx
    rcx = t157;

    // 0x1404af8e9: add ecx, r10d
    rcx = t158;

    // 0x1404af8ec: add ecx, 0xac3270
    rcx = t159;

    // 0x1404af8f2: and ecx, esi
    rcx = t160;

    // 0x1404af8f4: mov r8, r10
    r8 = v7497;

    // 0x1404af8f7: shr r8, 0x19
    r8 = t161;

    // 0x1404af8fb: mov rdi, r10
    rdi = v7497;

    // 0x1404af8fe: shr rdi, 0x18
    rdi = t162;

    // 0x1404af902: and edi, 0x15aa7ba
    rdi = t163;

    // 0x1404af90d: setb dl
    rdx = t164;

    // 0x1404af915: seta bl
    rbx = t165;

    // 0x1404af918: add r8d, edx
    r8 = t166;

    // 0x1404af921: lea r11d, [r8 + r13]
    r11 = t167;

    // 0x1404af925: mov r12d, r11d
    r12 = t167;

    // 0x1404af928: sub r11d, edi
    r11 = t168;

    // 0x1404af92b: sub r11d, ebx
    r11 = t169;

    // 0x1404af92e: mov esi, r11d
    rsi = t169;

    // 0x1404af931: shl r11, 0x19
    r11 = t170;

    // 0x1404af935: or rcx, r11
    rcx = t171;

    // 0x1404af93d: and r12d, eax
    r12 = t172;

    // 0x1404af940: and esi, eax
    rsi = t173;

    // 0x1404af942: mov r11, r10
    r11 = v7497;

    // 0x1404af945: shr r11, 0x32
    r11 = t174;

    // 0x1404af949: mov r14, r10
    r14 = v7497;

    // 0x1404af94c: shr r14, 0x31
    r14 = t175;

    // 0x1404af950: and r14d, 0x2574
    r14 = t176;

    // 0x1404af960: sete al
    rax = t177;

    // 0x1404af963: and eax, edx
    rax = t178;

    // 0x1404af96b: setb r8b
    r8 = t179;

    // 0x1404af96f: or r8d, eax
    r8 = t180;

    // 0x1404af977: seta al
    rax = t181;

    // 0x1404af984: mov rsi, qword ptr [rbp - 0x140]
    rsi = v5547;

    // 0x1404af98b: mov r12, qword ptr [rbp - 0x138]
    r12 = v5712;

    // 0x1404af996: or edi, ebx
    rdi = t182;

    // 0x1404af998: neg edi
    rdi = t183;

    // 0x1404af9a2: sete dl
    rdx = t184;

    // 0x1404af9a5: and edx, ebx
    rdx = t185;

    // 0x1404af9a7: or edx, eax
    rdx = t186;

    // 0x1404af9a9: or edx, r14d
    rdx = t187;

    // 0x1404af9ac: add r8d, r11d
    r8 = t188;

    // 0x1404af9af: sub r8d, edx
    r8 = t189;

    // 0x1404af9b2: add r8d, 0x32ba
    r8 = t190;

    // 0x1404af9b9: shl r8, 0x32
    r8 = t191;

    // 0x1404af9c7: and rcx, rax
    rcx = t192;

    // 0x1404af9ca: sub rcx, r9
    rcx = t193;

    // 0x1404af9cd: add rcx, r8
    rcx = t194;

    // 0x1404af9da: mov r11, qword ptr [rbp - 0xa0]
    r11 = v5568;

    // 0x1404af9f1: imul rcx, qword ptr [rbp - 8]
    rcx = v7912;

    // 0x1404af9f6: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3341;

    // 0x1404af9fd: sub rbx, r9
    rbx = t195;

    // 0x1404afa00: sub rbx, rcx
    rbx = t196;

    // 0x1404afa03: mov rdi, rbx
    rdi = v7955;

    // 0x1404afa06: imul rdi, qword ptr [rbp - 0x38]
    rdi = t197;

    // 0x1404afa0b: xor rsi, r10
    rsi = t198;

    // 0x1404afa0e: sub rsi, r9
    rsi = t199;

    // 0x1404afa11: sub rsi, rcx
    rsi = t200;

    // 0x1404afa14: sub rsi, rdi
    rsi = t201;

    // 0x1404afa1c: lea rdx, [r9 + rcx]
    rdx = t202;

    // 0x1404afa20: lea rax, [rdi + rsi]
    rax = v7965;

    // 0x1404afa24: add rdx, rax
    rdx = t203;

    // 0x1404afa27: sub rbx, rax
    rbx = t204;

    // 0x1404afa2a: mov rax, qword ptr [rbp - 0xb0]
    rax = v3406;

    // 0x1404afa31: sub rax, r9
    rax = t205;

    // 0x1404afa41: mov r9, r11
    r9 = v7922;

    // 0x1404afa44: add rax, r8
    rax = t206;

    // 0x1404afa47: sub rax, rcx
    rax = t207;

    // 0x1404afa4a: sub rax, rdi
    rax = t208;

    // 0x1404afa4d: sub rax, rsi
    rax = v8061;

    // 0x1404afa50: mov rcx, rbx
    rcx = v8016;

    // 0x1404afa58: sub rax, rcx
    rax = v8069;

    // 0x1404afa65: add rsi, rax
    rsi = t209;

    // 0x1404afa68: add rdx, rcx
    rdx = v8008;

    // 0x1404afa6b: sub rbx, rcx
    rbx = v8016;

    // 0x1404afa73: add rdx, rsi
    rdx = v8101;

    // 0x1404afa76: sub rbx, rsi
    rbx = v8109;

    // 0x1404afa79: mov rax, qword ptr [rbp - 0x80]
    rax = v7187;

    // 0x1404afa7d: or rax, qword ptr [rbp - 0x68]
    rax = v7207;

    // 0x1404afa89: add rbx, rdx
    rbx = v8121;

    // 0x1404afa91: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2945;

    // 0x1404afa95: mov rsi, rdx
    rsi = v8171;

    // 0x1404afaa9: mov rax, r11
    rax = v8196;

    // 0x1404afab7: mov rdi, r13
    rdi = v8209;

    // 0x1404afac5: add rdi, r14
    rdi = v8222;

    // 0x1404afac8: mov r12, rdi
    r12 = v8226;

    // 0x1404afacb: add rdi, rax
    rdi = v8202;

    // 0x1404afad7: mov r10, r15
    r10 = v7454;

    // 0x1404afadd: mov r15, qword ptr [rbp - 0x60]
    r15 = v3354;

    // 0x1404afae1: sub r15, r10
    r15 = t210;

    // 0x1404afae8: imul r15, qword ptr [rbp - 0x18]
    r15 = v8272;

    // 0x1404afaed: add r10, r15
    r10 = t211;

    // 0x1404afb52: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2945;

    // 0x1404afb66: mov rdx, rax
    rdx = v8312;

    // 0x1404afc04: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2673;

    // 0x1404afc0b: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7386;

    // 0x1404afc3c: sub rcx, r10
    rcx = t212;

    // 0x1404afc3f: add rcx, r14
    rcx = t213;

    // 0x1404afc42: mov r14, qword ptr [rbp - 8]
    r14 = v6081;

    // 0x1404afc46: imul rcx, r14
    rcx = v8858;

    // 0x1404afc4a: add r15, rcx
    r15 = t214;

    // 0x1404afc4d: mov r11, qword ptr [rbp - 0x60]
    r11 = v8272;

    // 0x1404afc51: sub r11, r15
    r11 = t215;

    // 0x1404afc54: mov rax, qword ptr [rbp - 0x10]
    rax = v6673;

    // 0x1404afc58: mov r13, qword ptr [rbp - 0x38]
    r13 = v6125;

    // 0x1404afc5c: or rax, r13
    rax = v8892;

    // 0x1404afc5f: mov r15, qword ptr [rbp - 0x20]
    r15 = v6536;

    // 0x1404afc63: or rax, r15
    rax = v8894;

    // 0x1404afc66: imul rax, r11
    rax = t216;

    // 0x1404afc6a: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3380;

    // 0x1404afc6e: mov rsi, rbx
    rsi = v8914;

    // 0x1404afc71: shr rsi, 0x27
    rsi = t217;

    // 0x1404afc75: mov edi, esi
    rdi = t218;

    // 0x1404afc77: or edi, 7
    rdi = t219;

    // 0x1404afc7a: lea r8, [rbx - 1]
    r8 = t220;

    // 0x1404afc88: and r8, rdx
    r8 = t221;

    // 0x1404afc91: setne r9b
    r9 = t222;

    // 0x1404afc95: add r9d, esi
    r9 = t223;

    // 0x1404afc98: and rdx, rbx
    rdx = t224;

    // 0x1404afc9b: mov r12, rbx
    r12 = v8914;

    // 0x1404afca1: sbb r9d, edi
    r9 = t225;

    // 0x1404afca4: add r9d, 7
    r9 = t226;

    // 0x1404afca8: shl r9, 0x27
    r9 = t227;

    // 0x1404afcac: sub rdx, r10
    rdx = t228;

    // 0x1404afcaf: add rdx, r9
    rdx = t229;

    // 0x1404afcb2: sub rdx, rax
    rdx = t230;

    // 0x1404afcb5: sub rdx, rcx
    rdx = t231;

    // 0x1404afcb8: add rcx, r10
    rcx = t232;

    // 0x1404afcbb: sub r11, rax
    r11 = t233;

    // 0x1404afcbe: add rcx, rax
    rcx = t234;

    // 0x1404afcc1: mov r8, qword ptr [rbp - 0x28]
    r8 = v7048;

    // 0x1404afcc9: sub r11, rdx
    r11 = v9055;

    // 0x1404afccc: add rcx, rdx
    rcx = v9063;

    // 0x1404afccf: mov rbx, qword ptr [rbp - 0x40]
    rbx = v8139;

    // 0x1404afcd7: add rcx, r11
    rcx = v9085;

    // 0x1404afcda: mov r10, qword ptr [rbp - 0x100]
    r10 = v2673;

    // 0x1404afce5: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5568;

    // 0x1404afcf0: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3367;

    // 0x1404afcf4: mov r9, qword ptr [rbp - 0x58]
    r9 = v2945;

    // 0x1404afcf8: sub rdx, r9
    rdx = v9126;

    // 0x1404afd01: mov rax, qword ptr [rbp - 0x108]
    rax = v2813;

    // 0x1404afd08: or rax, rcx
    rax = v9147;

    // 0x1404afd0b: or rax, rbx
    rax = v9149;

    // 0x1404afd15: imul rdx, rax
    rdx = v9130;

    // 0x1404afd19: add rdx, r9
    rdx = v9174;

    // 0x1404afd2d: mov rdx, r12
    rdx = v8980;

    // 0x1404afd30: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2792;

    // 0x1404afd37: sub rdx, rdi
    rdx = t235;

    // 0x1404afd3a: sub rdx, rax
    rdx = t236;

    // 0x1404afd47: add rsi, rdx
    rsi = t237;

    // 0x1404afd4a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5304;

    // 0x1404afd51: or rdx, rcx
    rdx = v9140;

    // 0x1404afd54: or rdx, r15
    rdx = v8901;

    // 0x1404afd57: or rdx, r8
    rdx = v9071;

    // 0x1404afd5a: mov r11, r8
    r11 = v9071;

    // 0x1404afd5d: or rdx, r13
    rdx = v8892;

    // 0x1404afd60: mov r9, rbx
    r9 = v9093;

    // 0x1404afd63: or rdx, rbx
    rdx = v9261;

    // 0x1404afd66: mov r8, qword ptr [rbp - 0x10]
    r8 = v6673;

    // 0x1404afd6a: or rdx, r8
    rdx = v9270;

    // 0x1404afd6d: imul rdx, rsi
    rdx = t238;

    // 0x1404afd81: add rdx, r12
    rdx = t239;

    // 0x1404afd88: mov rax, r14
    rax = v8866;

    // 0x1404afd8b: or rax, r15
    rax = v9327;

    // 0x1404afd8e: mov r14, rax
    r14 = v9329;

    // 0x1404afd91: mov rax, r11
    rax = v9259;

    // 0x1404afd94: mov r11, qword ptr [rbp - 0xd8]
    r11 = v5144;

    // 0x1404afd9b: or rax, r11
    rax = v9340;

    // 0x1404afd9e: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v5248;

    // 0x1404afda5: or rax, rbx
    rax = v9349;

    // 0x1404afda8: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5025;

    // 0x1404afdaf: or rax, rdx
    rax = v9358;

    // 0x1404afdb2: or rax, r9
    rax = v9268;

    // 0x1404afdb5: mov rcx, r14
    rcx = v9336;

    // 0x1404afdb8: or rcx, r13
    rcx = t240;

    // 0x1404afdbf: or rcx, r8
    rcx = v9376;

    // 0x1404afdc2: or rcx, rax
    rcx = v9394;

    // 0x1404afdcf: imul rax, rcx
    rax = t241;

    // 0x1404afddd: add rcx, rax
    rcx = t242;

    // 0x1404afde0: imul rcx, rdi
    rcx = t243;

    // 0x1404afdeb: mov r15, qword ptr [rbp - 0x88]
    r15 = v3497;

    // 0x1404afdf2: mov ecx, r15d
    rcx = t244;

    // 0x1404afdf5: and ecx, 0x7eb92
    rcx = t245;

    // 0x1404afdfb: add rcx, rcx
    rcx = t246;

    // 0x1404afe08: lea rax, [r15 + rsi]
    rax = t247;

    // 0x1404afe0c: mov r8, rax
    r8 = v9462;

    // 0x1404afe0f: sub rax, rcx
    rax = t248;

    // 0x1404afe1c: and r8, rcx
    r8 = t249;

    // 0x1404afe1f: mov rdi, r15
    rdi = v9439;

    // 0x1404afe22: shr rdi, 0x21
    rdi = t250;

    // 0x1404afe26: mov r9, r15
    r9 = v9439;

    // 0x1404afe29: shr r9, 0x20
    r9 = t251;

    // 0x1404afe2d: and r9d, 0x311a32b9
    r9 = t252;

    // 0x1404afe37: adc edi, 0
    rdi = t253;

    // 0x1404afe3a: and rax, rcx
    rax = t254;

    // 0x1404afe40: sbb edi, r9d
    rdi = t255;

    // 0x1404afe43: add edi, 0x588d195c
    rdi = t256;

    // 0x1404afe49: shl rdi, 0x21
    rdi = t257;

    // 0x1404afe4d: or rdi, rax
    rdi = t258;

    // 0x1404afe6e: xor r14, r15
    r14 = t259;

    // 0x1404afe71: mov r9, rbx
    r9 = v9349;

    // 0x1404afe74: or r9, r11
    r9 = v9340;

    // 0x1404afe77: or r9, rdx
    r9 = v9358;

    // 0x1404afe7a: mov rcx, r9
    rcx = v9608;

    // 0x1404afe7d: mov rax, qword ptr [rbp - 0xf8]
    rax = v3393;

    // 0x1404afe84: mov r8, qword ptr [rbp - 0x70]
    r8 = v3510;

    // 0x1404afe88: sub r8, rax
    r8 = t260;

    // 0x1404afe8b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5265;

    // 0x1404afe8f: mov r15, rdx
    r15 = v9629;

    // 0x1404afe92: imul r15, r8
    r15 = v9621;

    // 0x1404afe9a: lea rbx, [rax + r15]
    rbx = t261;

    // 0x1404afe9e: sub r12, rbx
    r12 = t262;

    // 0x1404afea8: mov r9, qword ptr [rbp - 8]
    r9 = v6081;

    // 0x1404afeac: imul r12, r9
    r12 = v9650;

    // 0x1404afeb7: sub r8, r15
    r8 = t263;

    // 0x1404afeba: sub r8, r12
    r8 = t264;

    // 0x1404afec1: mov rax, qword ptr [rbp - 0x110]
    rax = v3328;

    // 0x1404afec8: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5824;

    // 0x1404afee3: imul r15, r13
    r15 = t265;

    // 0x1404afee7: add rsi, r15
    rsi = t266;

    // 0x1404afeee: mov rax, qword ptr [rbp - 0xb8]
    rax = v6704;

    // 0x1404afef5: sub rax, rsi
    rax = t267;

    // 0x1404aff02: add r10, rax
    r10 = t268;

    // 0x1404aff0f: imul rsi, rdx
    rsi = v9789;

    // 0x1404aff13: mov r11, rdx
    r11 = v9629;

    // 0x1404aff23: imul rax, r9
    rax = v9799;

    // 0x1404aff2b: mov rdx, r8
    rdx = v9694;

    // 0x1404aff2e: imul rdx, r13
    rdx = t269;

    // 0x1404aff42: imul r9, r13
    r9 = t270;

    // 0x1404aff4d: mov rax, qword ptr [rbp - 0x50]
    rax = v3380;

    // 0x1404aff51: sub rax, rbx
    rax = t271;

    // 0x1404aff54: sub rax, r12
    rax = t272;

    // 0x1404aff57: sub rax, rdx
    rax = t273;

    // 0x1404aff5a: mov r12, rdx
    r12 = v9824;

    // 0x1404aff64: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6536;

    // 0x1404aff6c: mov r13, rax
    r13 = v9902;

    // 0x1404aff73: sub rsi, r9
    rsi = t274;

    // 0x1404aff80: lea r9, [rsi + rax]
    r9 = t275;

    // 0x1404aff8c: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3419;

    // 0x1404aff93: sub rdx, rdi
    rdx = t276;

    // 0x1404aff96: mov rax, qword ptr [rbp - 0x10]
    rax = v6673;

    // 0x1404aff9a: mov r8, rcx
    r8 = v9615;

    // 0x1404aff9d: or r8, rax
    r8 = v9956;

    // 0x1404affa0: lea rcx, [r12 + r13]
    rcx = v9887;

    // 0x1404affab: mov r12, qword ptr [rbp - 0x70]
    r12 = v9694;

    // 0x1404affaf: sub r12, rcx
    r12 = t277;

    // 0x1404affc5: sub rsi, r9
    rsi = v9919;

    // 0x1404affd2: add rcx, rsi
    rcx = t278;

    // 0x1404affdd: or rax, r11
    rax = v9795;

    // 0x1404affe0: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9376;

    // 0x1404affe4: or rax, rcx
    rax = t279;

    // 0x1404affe7: imul rax, rdx
    rax = t280;

    // 0x1404affeb: sub r14, rdi
    r14 = t281;

    // 0x1404affee: add rdi, rax
    rdi = t282;

    // 0x1404afff1: sub r14, rax
    r14 = t283;

    // 0x1404afff4: sub rdx, rax
    rdx = t284;

    // 0x1404afff7: mov rax, rdx
    rax = v10097;

    // 0x1404afffa: mov r9, qword ptr [rbp - 0x28]
    r9 = v7048;

    // 0x1404b0002: add rdi, r14
    rdi = v10081;

    // 0x1404b0005: sub rax, r14
    rax = v10105;

    // 0x1404b0008: mov rbx, qword ptr [rbp - 0x40]
    rbx = v8139;

    // 0x1404b0010: add rax, rdi
    rax = v10113;

    // 0x1404b0013: mov r11, qword ptr [rbp - 0x100]
    r11 = v2673;

    // 0x1404b0021: mov rdx, r8
    rdx = v9960;

    // 0x1404b0024: or rdx, rcx
    rdx = v10060;

    // 0x1404b0035: mov r8, qword ptr [rbp - 0x58]
    r8 = v2945;

    // 0x1404b004b: mov rcx, rdx
    rcx = v10175;

    // 0x1404b0052: add rcx, rdi
    rcx = v10171;

    // 0x1404b005f: mov r14, qword ptr [rbp - 0xa0]
    r14 = v5568;

    // 0x1404b0076: mov r10, qword ptr [rbp - 0x150]
    r10 = v3458;

    // 0x1404b0082: and rdi, r10
    rdi = t285;

    // 0x1404b0085: or rax, rdi
    rax = t286;

    // 0x1404b0090: add rax, rdi
    rax = v10227;

    // 0x1404b00a5: add rax, rdx
    rax = v10240;

    // 0x1404b00a8: add r8, rdx
    r8 = v10250;

    // 0x1404b00af: add rcx, rax
    rcx = v10274;

    // 0x1404b00b2: sub r8, rax
    r8 = v10266;

    // 0x1404b00b9: add r8, rcx
    r8 = v10278;

    // 0x1404b00c3: mov rax, qword ptr [rbp - 0x160]
    rax = v3260;

    // 0x1404b00d1: add rax, qword ptr [rbp - 0x118]
    rax = t287;

    // 0x1404b00d8: mov rdi, qword ptr [rbp - 0x108]
    rdi = v9156;

    // 0x1404b00df: imul rax, rdi
    rax = v10327;

    // 0x1404b00e3: add rax, qword ptr [rbp - 0x128]
    rax = t288;

    // 0x1404b00f1: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3445;

    // 0x1404b010c: imul rax, rdi
    rax = v10372;

    // 0x1404b0110: mov r8, qword ptr [rbp - 0x98]
    r8 = v4662;

    // 0x1404b0129: or r14b, r10b
    r14 = t289;

    // 0x1404b012c: mov rax, r10
    rax = v10216;

    // 0x1404b012f: and rax, 0xffffffffffffff00
    rax = t290;

    // 0x1404b0135: movzx ecx, r14b
    rcx = t291;

    // 0x1404b0139: or rcx, rax
    rcx = t292;

    // 0x1404b013c: sub r10, rcx
    r10 = t293;

    // 0x1404b013f: imul r10, rdi
    r10 = v10447;

    // 0x1404b0143: add r10, rcx
    r10 = t294;

    // 0x1404b014d: mov rax, qword ptr [rbp - 0x168]
    rax = v3471;

    // 0x1404b0154: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4310;

    // 0x1404b015b: sub rax, rcx
    rax = t295;

    // 0x1404b015e: imul rax, rdi
    rax = v10482;

    // 0x1404b0162: add rax, rcx
    rax = t296;

    // 0x1404b016c: mov rcx, r8
    rcx = v10384;

    // 0x1404b016f: sub rcx, qword ptr [rbp - 0xf8]
    rcx = t297;

    // 0x1404b0176: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v9671;

    // 0x1404b017d: sub rcx, rdx
    rcx = t298;

    // 0x1404b0180: sub rcx, qword ptr [rbp - 0x60]
    rcx = t299;

    // 0x1404b0184: sub rcx, qword ptr [rbp - 0xc8]
    rcx = t300;

    // 0x1404b018b: sub rcx, qword ptr [rbp - 0x50]
    rcx = v10541;

    // 0x1404b018f: sub rcx, r12
    rcx = v10549;

    // 0x1404b0196: mov r8, r9
    r8 = v10107;

    // 0x1404b0199: mov rax, qword ptr [rbp - 0x70]
    rax = v9982;

    // 0x1404b019d: sub rax, r12
    rax = v10571;

    // 0x1404b01a0: sub rax, rcx
    rax = v10573;

    // 0x1404b01a7: add rdx, qword ptr [rbp - 0xe0]
    rdx = t301;

    // 0x1404b01ae: add rdx, qword ptr [rbp - 0xd0]
    rdx = t302;

    // 0x1404b01b5: add rdx, r12
    rdx = v10601;

    // 0x1404b01b8: add rdx, rcx
    rdx = v10609;

    // 0x1404b01bb: add rdx, rax
    rdx = v10617;

    // 0x1404b01c5: mov rax, qword ptr [rbp - 0xc0]
    rax = v7276;

    // 0x1404b01cc: sub rax, qword ptr [rbp - 0x30]
    rax = t303;

    // 0x1404b01d0: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v10005;

    // 0x1404b01d7: sub rax, rdx
    rax = v10646;

    // 0x1404b01da: mov rcx, rax
    rcx = v10656;

    // 0x1404b01e7: add rax, rcx
    rax = t304;

    // 0x1404b01ea: add r15, qword ptr [rbp - 0x90]
    r15 = t305;

    // 0x1404b01f1: add r15, rdx
    r15 = v10676;

    // 0x1404b01fe: add rcx, r15
    rcx = t306;

    // 0x1404b0201: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7207;

    // 0x1404b0209: add rcx, rax
    rcx = v10694;

    // 0x1404b0224: add rax, qword ptr [rbp - 0xe8]
    rax = t307;

    // 0x1404b023c: imul rcx, qword ptr [rbp - 0x18]
    rcx = v10756;

    // 0x1404b0241: mov r9, qword ptr [rbp - 0x38]
    r9 = v10038;

    // 0x1404b0245: sub rsi, r9
    rsi = v10020;

    // 0x1404b0252: add rdx, rsi
    rdx = t308;

    // 0x1404b0259: sub rsi, rdx
    rsi = v10764;

    // 0x1404b0266: add rax, rsi
    rax = t309;

    // 0x1404b026e: sub rsi, rax
    rsi = v10786;

    // 0x1404b0271: mov r8, rax
    r8 = v10804;

    // 0x1404b027e: add rax, rsi
    rax = t310;

    // 0x1404b0290: add rcx, qword ptr [rbp - 0x88]
    rcx = t311;

    // 0x1404b0297: add rcx, qword ptr [rbp - 0x20]
    rcx = v10848;

    // 0x1404b029b: add rcx, r9
    rcx = v10856;

    // 0x1404b029e: add rcx, rdx
    rcx = v10864;

    // 0x1404b02a1: add rcx, r8
    rcx = v10872;

    // 0x1404b02a4: add rcx, rax
    rcx = v10880;

    // 0x1404b02b1: add rax, rcx
    rax = t312;

    // 0x1404b02b4: add rax, qword ptr [rbp - 0x48]
    rax = t313;

    // 0x1404b02b8: mov r12, r11
    r12 = v10143;

    // 0x1404b02c2: pop rbp
    rbp = v2057;

    // 0x1403f6e3a: mov rsp, r12
    rsp = v10914;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8161;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9099;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9178;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9308;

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
    r9 = v10135;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10298;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10341;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v10386;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10459;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10494;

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
    rdx = v10625;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v10998;

    // 0x14001603c: mov rax, rcx
    rax = v10942;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v10942;

    // 0x140016056: imul r10, r9
    r10 = t314;

    // 0x14001605a: mov rbx, r10
    rbx = v11086;

    // 0x14001605d: shr rbx, 0x20
    rbx = t315;

    // 0x140016061: mov rcx, r10
    rcx = v11086;

    // 0x140016064: shr rcx, 0x3c
    rcx = t316;

    // 0x140016068: shr rbx, cl
    rbx = t317;

    // 0x14001606b: xor rbx, r10
    rbx = t318;

    // 0x14001606e: imul rbx, r9
    rbx = t319;

    // 0x140016072: xor rbx, rax
    rbx = t320;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t321;

    // 0x140016099: xor rdi, rax
    rdi = t322;

    // 0x14001609c: xor rdi, rcx
    rdi = t323;

    // 0x14001609f: imul rbx, rdx
    rbx = t324;

    // 0x1400160aa: sub rax, rbx
    rax = t325;

    // 0x1400160ad: mov rcx, rdi
    rcx = v11161;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t326;
    *(uint8_t*)0x7fff001fee4e = t327;
    *(uint8_t*)0x7fff001fee4d = t328;
    *(uint8_t*)0x7fff001fee4c = t329;
    *(uint8_t*)0x7fff001fee4b = t330;
    *(uint8_t*)0x7fff001fee4a = t331;
    *(uint8_t*)0x7fff001fee49 = t332;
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
    *(uint8_t*)0x7fff001fee77 = t333;
    *(uint8_t*)0x7fff001fee76 = t334;
    *(uint8_t*)0x7fff001fee75 = t335;
    *(uint8_t*)0x7fff001fee74 = t336;
    *(uint8_t*)0x7fff001fee73 = t337;
    *(uint8_t*)0x7fff001fee72 = t338;
    *(uint8_t*)0x7fff001fee71 = t339;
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
    *(uint8_t*)0x7fff001fee97 = t340;
    *(uint8_t*)0x7fff001fee96 = t341;
    *(uint8_t*)0x7fff001fee95 = t342;
    *(uint8_t*)0x7fff001fee94 = t343;
    *(uint8_t*)0x7fff001fee93 = t344;
    *(uint8_t*)0x7fff001fee92 = t345;
    *(uint8_t*)0x7fff001fee91 = t346;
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
    *(uint8_t*)0x7fff001feecf = t347;
    *(uint8_t*)0x7fff001feece = t348;
    *(uint8_t*)0x7fff001feecd = t349;
    *(uint8_t*)0x7fff001feecc = t350;
    *(uint8_t*)0x7fff001feecb = t351;
    *(uint8_t*)0x7fff001feeca = t352;
    *(uint8_t*)0x7fff001feec9 = t353;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t354;
    *(uint8_t*)0x7fff001fee26 = t355;
    *(uint8_t*)0x7fff001fee25 = t356;
    *(uint8_t*)0x7fff001fee24 = t357;
    *(uint8_t*)0x7fff001fee23 = t358;
    *(uint8_t*)0x7fff001fee22 = t359;
    *(uint8_t*)0x7fff001fee21 = t360;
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
    *(uint8_t*)0x7fff001fef2f = t361;
    *(uint8_t*)0x7fff001fef2e = t362;
    *(uint8_t*)0x7fff001fef2d = t363;
    *(uint8_t*)0x7fff001fef2c = t364;
    *(uint8_t*)0x7fff001fef2b = t365;
    *(uint8_t*)0x7fff001fef2a = t366;
    *(uint8_t*)0x7fff001fef29 = t367;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t368;
    *(uint8_t*)0x7fff001fef3e = t369;
    *(uint8_t*)0x7fff001fef3d = t370;
    *(uint8_t*)0x7fff001fef3c = t371;
    *(uint8_t*)0x7fff001fef3b = t372;
    *(uint8_t*)0x7fff001fef3a = t373;
    *(uint8_t*)0x7fff001fef39 = t374;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t375;
    *(uint8_t*)0x7fff001fef46 = t376;
    *(uint8_t*)0x7fff001fef45 = t377;
    *(uint8_t*)0x7fff001fef44 = t378;
    *(uint8_t*)0x7fff001fef43 = t379;
    *(uint8_t*)0x7fff001fef42 = t380;
    *(uint8_t*)0x7fff001fef41 = t381;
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
    *(uint8_t*)0x7fff001fef67 = t382;
    *(uint8_t*)0x7fff001fef66 = t383;
    *(uint8_t*)0x7fff001fef65 = t384;
    *(uint8_t*)0x7fff001fef64 = t385;
    *(uint8_t*)0x7fff001fef63 = t386;
    *(uint8_t*)0x7fff001fef62 = t387;
    *(uint8_t*)0x7fff001fef61 = t388;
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
    *(uint8_t*)0x7fff001fef97 = t389;
    *(uint8_t*)0x7fff001fef96 = t390;
    *(uint8_t*)0x7fff001fef95 = t391;
    *(uint8_t*)0x7fff001fef94 = t392;
    *(uint8_t*)0x7fff001fef93 = t393;
    *(uint8_t*)0x7fff001fef92 = t394;
    *(uint8_t*)0x7fff001fef91 = t395;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t396;
    *(uint8_t*)0x7fff001fef9e = t397;
    *(uint8_t*)0x7fff001fef9d = t398;
    *(uint8_t*)0x7fff001fef9c = t399;
    *(uint8_t*)0x7fff001fef9b = t400;
    *(uint8_t*)0x7fff001fef9a = t401;
    *(uint8_t*)0x7fff001fef99 = t402;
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
    *(uint8_t*)0x7fff001fefb7 = t403;
    *(uint8_t*)0x7fff001fefb6 = t404;
    *(uint8_t*)0x7fff001fefb5 = t405;
    *(uint8_t*)0x7fff001fefb4 = t406;
    *(uint8_t*)0x7fff001fefb3 = t407;
    *(uint8_t*)0x7fff001fefb2 = t408;
    *(uint8_t*)0x7fff001fefb1 = t409;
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

    // 0x140473112: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423e7263: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423e7274: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1404ae8f9: push rbp
    *(uint8_t*)0x7fff001fee37 = t382;
    *(uint8_t*)0x7fff001fee36 = t383;
    *(uint8_t*)0x7fff001fee35 = t384;
    *(uint8_t*)0x7fff001fee34 = t385;
    *(uint8_t*)0x7fff001fee33 = t386;
    *(uint8_t*)0x7fff001fee32 = t387;
    *(uint8_t*)0x7fff001fee31 = t388;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1404ae920: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa43f93897baf2c29;

    // 0x1404ae926: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v2813;

    // 0x1404ae939: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa43f93897baf2c2a;

    // 0x1404ae9f2: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2945;

    // 0x1404aea18: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v3001;

    // 0x1404aea6e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404aea86: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x1404aeac1: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x8c;
    *(uint8_t*)0x7fff001fecd6 = 0x77;
    *(uint8_t*)0x7fff001fecd5 = 0x88;
    *(uint8_t*)0x7fff001fecd4 = 0x7c;
    *(uint8_t*)0x7fff001fecd3 = 0x70;
    *(uint8_t*)0x7fff001fecd2 = 0x24;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3260;

    // 0x1404aeae6: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v2845;

    // 0x1404aeaf2: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x1a;
    *(uint8_t*)0x7fff001fed26 = 0x40;
    *(uint8_t*)0x7fff001fed25 = 0xd1;
    *(uint8_t*)0x7fff001fed24 = 0x15;
    *(uint8_t*)0x7fff001fed23 = 0x77;
    *(uint8_t*)0x7fff001fed22 = 0x8b;
    *(uint8_t*)0x7fff001fed21 = 0xa;
    *(uint64_t*)0x7fff001fed20 = v3328;

    // 0x1404aeafe: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t410;
    *(uint8_t*)0x7fff001feda6 = t411;
    *(uint8_t*)0x7fff001feda5 = t412;
    *(uint8_t*)0x7fff001feda4 = t413;
    *(uint8_t*)0x7fff001feda3 = t414;
    *(uint8_t*)0x7fff001feda2 = t415;
    *(uint8_t*)0x7fff001feda1 = t416;
    *(uint64_t*)0x7fff001feda0 = v3341;

    // 0x1404aeb0a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t417;
    *(uint8_t*)0x7fff001fedd6 = t418;
    *(uint8_t*)0x7fff001fedd5 = t419;
    *(uint8_t*)0x7fff001fedd4 = t420;
    *(uint8_t*)0x7fff001fedd3 = t421;
    *(uint8_t*)0x7fff001fedd2 = t422;
    *(uint8_t*)0x7fff001fedd1 = t423;
    *(uint64_t*)0x7fff001fedd0 = v3354;

    // 0x1404aeb13: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3367;

    // 0x1404aeb1c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t424;
    *(uint8_t*)0x7fff001fede6 = t425;
    *(uint8_t*)0x7fff001fede5 = t426;
    *(uint8_t*)0x7fff001fede4 = t427;
    *(uint8_t*)0x7fff001fede3 = t428;
    *(uint8_t*)0x7fff001fede2 = t429;
    *(uint8_t*)0x7fff001fede1 = t430;
    *(uint64_t*)0x7fff001fede0 = v3380;

    // 0x1404aeb28: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t431;
    *(uint8_t*)0x7fff001fed3e = t432;
    *(uint8_t*)0x7fff001fed3d = t433;
    *(uint8_t*)0x7fff001fed3c = t434;
    *(uint8_t*)0x7fff001fed3b = t435;
    *(uint8_t*)0x7fff001fed3a = t436;
    *(uint8_t*)0x7fff001fed39 = t437;
    *(uint64_t*)0x7fff001fed38 = v3393;

    // 0x1404aeb37: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3406;

    // 0x1404aeb46: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t438;
    *(uint8_t*)0x7fff001fed46 = t439;
    *(uint8_t*)0x7fff001fed45 = t440;
    *(uint8_t*)0x7fff001fed44 = t441;
    *(uint8_t*)0x7fff001fed43 = t442;
    *(uint8_t*)0x7fff001fed42 = t443;
    *(uint8_t*)0x7fff001fed41 = t444;
    *(uint64_t*)0x7fff001fed40 = v3419;

    // 0x1404aeb55: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t445;
    *(uint8_t*)0x7fff001fed1e = t446;
    *(uint8_t*)0x7fff001fed1d = t447;
    *(uint8_t*)0x7fff001fed1c = t448;
    *(uint8_t*)0x7fff001fed1b = t449;
    *(uint8_t*)0x7fff001fed1a = t450;
    *(uint8_t*)0x7fff001fed19 = t451;
    *(uint64_t*)0x7fff001fed18 = v3432;

    // 0x1404aeb64: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3445;

    // 0x1404aeb73: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = t452;
    *(uint8_t*)0x7fff001fece6 = t453;
    *(uint8_t*)0x7fff001fece5 = t454;
    *(uint8_t*)0x7fff001fece4 = t455;
    *(uint8_t*)0x7fff001fece3 = t456;
    *(uint8_t*)0x7fff001fece2 = t457;
    *(uint8_t*)0x7fff001fece1 = t458;
    *(uint64_t*)0x7fff001fece0 = v3458;

    // 0x1404aeb82: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3471;

    // 0x1404aeb91: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t459;
    *(uint8_t*)0x7fff001fee16 = t460;
    *(uint8_t*)0x7fff001fee15 = t461;
    *(uint8_t*)0x7fff001fee14 = t462;
    *(uint8_t*)0x7fff001fee13 = t463;
    *(uint8_t*)0x7fff001fee12 = t464;
    *(uint8_t*)0x7fff001fee11 = t465;
    *(uint64_t*)0x7fff001fee10 = v3484;

    // 0x1404aeb9d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t466;
    *(uint8_t*)0x7fff001fedae = t467;
    *(uint8_t*)0x7fff001fedad = t468;
    *(uint8_t*)0x7fff001fedac = t469;
    *(uint8_t*)0x7fff001fedab = t470;
    *(uint8_t*)0x7fff001fedaa = t471;
    *(uint8_t*)0x7fff001feda9 = t472;
    *(uint64_t*)0x7fff001feda8 = v3497;

    // 0x1404aebac: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t473;
    *(uint8_t*)0x7fff001fedc6 = t474;
    *(uint8_t*)0x7fff001fedc5 = t475;
    *(uint8_t*)0x7fff001fedc4 = t476;
    *(uint8_t*)0x7fff001fedc3 = t477;
    *(uint8_t*)0x7fff001fedc2 = t478;
    *(uint8_t*)0x7fff001fedc1 = t479;
    *(uint64_t*)0x7fff001fedc0 = v3510;

    // 0x1404aebb8: mov qword ptr [rdx + r15], rax
    *(uint64_t*)0x7fff001fed00 = v3523;

    // 0x1404aebf3: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3591;

    // 0x1404aec14: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v3621;

    // 0x1404aec89: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3750;

    // 0x1404aecc4: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3820;

    // 0x1404aecff: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3890;

    // 0x1404aed12: movzx eax, r13b
    *(bytes<0>*)<sym> = t480;
    *(bytes<0>*)<sym> = t481;

    // 0x1404aed16: or edx, eax
    *(bytes<0>*)<sym> = t482;

    // 0x1404aed18: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = t483;
    *(uint8_t*)0x7fff001fedfa = t484;
    *(uint8_t*)0x7fff001fedf9 = t485;
    *(uint32_t*)0x7fff001fedf8 = v3930;

    // 0x1404aed52: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3996;

    // 0x1404aed5c: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x73;
    *(uint8_t*)0x7fff001fed0e = 0x88;
    *(uint8_t*)0x7fff001fed0d = 0xf7;
    *(uint8_t*)0x7fff001fed0c = 0x82;
    *(uint8_t*)0x7fff001fed0b = 0x8f;
    *(uint8_t*)0x7fff001fed0a = 0xfb;
    *(uint8_t*)0x7fff001fed09 = 0xef;
    *(uint64_t*)0x7fff001fed08 = v4023;

    // 0x1404aed9a: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4093;

    // 0x1404aedd2: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3189;

    // 0x1404aedd9: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4174;

    // 0x1404aee52: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t486;
    *(uint8_t*)0x7fff001fed16 = t487;
    *(uint8_t*)0x7fff001fed15 = t488;
    *(uint8_t*)0x7fff001fed14 = t489;
    *(uint8_t*)0x7fff001fed13 = t490;
    *(uint8_t*)0x7fff001fed12 = t491;
    *(uint8_t*)0x7fff001fed11 = t492;
    *(uint64_t*)0x7fff001fed10 = v4310;

    // 0x1404aee88: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x1404aef22: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4540;

    // 0x1404aef2e: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v4557;

    // 0x1404aef3a: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4574;

    // 0x1404aef46: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4591;

    // 0x1404aef52: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v4608;

    // 0x1404aef5e: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4625;

    // 0x1404aef6f: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0xec;
    *(uint8_t*)0x7fff001fecee = 0xf9;
    *(uint8_t*)0x7fff001feced = 0x74;
    *(uint8_t*)0x7fff001fecec = 0x9e;
    *(uint8_t*)0x7fff001feceb = 0xf1;
    *(uint8_t*)0x7fff001fecea = 0xdb;
    *(uint8_t*)0x7fff001fece9 = 0x22;
    *(uint64_t*)0x7fff001fece8 = v4642;

    // 0x1404aef83: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x71;
    *(uint8_t*)0x7fff001fed9e = 0xaa;
    *(uint8_t*)0x7fff001fed9d = 0x78;
    *(uint8_t*)0x7fff001fed9c = 0x83;
    *(uint8_t*)0x7fff001fed9b = 0xaf;
    *(uint8_t*)0x7fff001fed9a = 0xdb;
    *(uint8_t*)0x7fff001fed99 = 0xff;
    *(uint64_t*)0x7fff001fed98 = v4662;

    // 0x1404aef8e: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v4681;

    // 0x1404aefcd: mov qword ptr [rdx + r9], rcx
    *(uint64_t*)0x7fff001fed00 = v4754;

    // 0x1404aefe7: cmp r8, rcx
    *(bytes<0>*)<sym> = t493;

    // 0x1404aefee: mov qword ptr [r15 + r9], rcx
    *(uint64_t*)0x7fff001fed00 = v4802;

    // 0x1404aeff8: and edx, eax
    *(bytes<0>*)<sym> = t494;

    // 0x1404af00e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t495;
    *(uint8_t*)0x7fff001fed7e = t496;
    *(uint8_t*)0x7fff001fed7d = t497;
    *(uint8_t*)0x7fff001fed7c = t498;
    *(uint8_t*)0x7fff001fed7b = t499;
    *(uint8_t*)0x7fff001fed7a = t500;
    *(uint8_t*)0x7fff001fed79 = t501;
    *(uint64_t*)0x7fff001fed78 = v4841;

    // 0x1404af0ad: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v5025;

    // 0x1404af0e0: mov qword ptr [r10 + r15], r12
    *(uint8_t*)0x7fff001fed07 = t502;
    *(uint8_t*)0x7fff001fed06 = t503;
    *(uint8_t*)0x7fff001fed05 = t504;
    *(uint8_t*)0x7fff001fed04 = t505;
    *(uint8_t*)0x7fff001fed03 = t506;
    *(uint8_t*)0x7fff001fed02 = t507;
    *(uint8_t*)0x7fff001fed01 = t508;
    *(uint64_t*)0x7fff001fed00 = v4459;

    // 0x1404af0ec: mov qword ptr [r15 + rcx], r10
    *(uint8_t*)0x7fff001fed07 = t509;
    *(uint8_t*)0x7fff001fed06 = t510;
    *(uint8_t*)0x7fff001fed05 = t511;
    *(uint8_t*)0x7fff001fed04 = t512;
    *(uint8_t*)0x7fff001fed03 = t513;
    *(uint8_t*)0x7fff001fed02 = t514;
    *(uint8_t*)0x7fff001fed01 = t515;
    *(uint64_t*)0x7fff001fed00 = v5093;

    // 0x1404af10f: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v5144;

    // 0x1404af159: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404af160: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v5248;

    // 0x1404af171: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5265;

    // 0x1404af185: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x18c2676a02eae745;

    // 0x1404af18b: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v5304;

    // 0x1404af19e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x18c2676a02eae746;

    // 0x1404af1d5: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xbaa1738913791d82;

    // 0x1404af1e3: mov dword ptr [rsi + r12], ebx
    *(uint8_t*)0x7fff001fed03 = t483;
    *(uint8_t*)0x7fff001fed02 = t484;
    *(uint8_t*)0x7fff001fed01 = t485;
    *(uint32_t*)0x7fff001fed00 = v3930;

    // 0x1404af25e: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0xcf;
    *(uint8_t*)0x7fff001fecf6 = 0x9d;
    *(uint8_t*)0x7fff001fecf5 = 0xc3;
    *(uint8_t*)0x7fff001fecf4 = 0x4a;
    *(uint8_t*)0x7fff001fecf3 = 0x2e;
    *(uint8_t*)0x7fff001fecf2 = 0xab;
    *(uint8_t*)0x7fff001fecf1 = 0xcd;
    *(uint64_t*)0x7fff001fecf0 = v5547;

    // 0x1404af2f8: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x1;
    *(uint8_t*)0x7fff001fecf9 = 0x60;
    *(uint64_t*)0x7fff001fecf8 = v5712;

    // 0x1404af357: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v5824;

    // 0x1404af436: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v6081;

    // 0x1404af456: and ecx, edx
    *(bytes<0>*)<sym> = t516;

    // 0x1404af45b: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t517;
    *(uint8_t*)0x7fff001fedfe = t518;
    *(uint8_t*)0x7fff001fedfd = t519;
    *(uint8_t*)0x7fff001fedfc = t520;
    *(uint8_t*)0x7fff001fedfb = t521;
    *(uint8_t*)0x7fff001fedfa = t522;
    *(uint8_t*)0x7fff001fedf9 = t523;
    *(uint64_t*)0x7fff001fedf8 = v6125;

    // 0x1404af48e: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t524;
    *(uint8_t*)0x7fff001fed4e = t525;
    *(uint8_t*)0x7fff001fed4d = t526;
    *(uint8_t*)0x7fff001fed4c = t527;
    *(uint8_t*)0x7fff001fed4b = t528;
    *(uint8_t*)0x7fff001fed4a = t529;
    *(uint8_t*)0x7fff001fed49 = t530;
    *(uint64_t*)0x7fff001fed48 = v6196;

    // 0x1404af5b6: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6536;

    // 0x1404af5d5: mov qword ptr [rdi + rax], rcx
    *(uint64_t*)0x7fff001fed00 = v6567;

    // 0x1404af5e4: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0x7fff001fed07 = t531;
    *(uint8_t*)0x7fff001fed06 = t532;
    *(uint8_t*)0x7fff001fed05 = t533;
    *(uint8_t*)0x7fff001fed04 = t534;
    *(uint8_t*)0x7fff001fed03 = t535;
    *(uint8_t*)0x7fff001fed02 = t536;
    *(uint8_t*)0x7fff001fed01 = t537;
    *(uint64_t*)0x7fff001fed00 = v6584;

    // 0x1404af5f3: mov qword ptr [rdi + rax], rcx
    *(uint64_t*)0x7fff001fed00 = v6599;

    // 0x1404af62e: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001fed07 = t538;
    *(uint8_t*)0x7fff001fed06 = t539;
    *(uint8_t*)0x7fff001fed05 = t540;
    *(uint8_t*)0x7fff001fed04 = t541;
    *(uint8_t*)0x7fff001fed03 = t542;
    *(uint8_t*)0x7fff001fed02 = t543;
    *(uint8_t*)0x7fff001fed01 = t544;
    *(uint64_t*)0x7fff001fed00 = v6660;

    // 0x1404af638: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6673;

    // 0x1404af646: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t545;
    *(uint8_t*)0x7fff001fed7e = t546;
    *(uint8_t*)0x7fff001fed7d = t547;
    *(uint8_t*)0x7fff001fed7c = t548;
    *(uint8_t*)0x7fff001fed7b = t549;
    *(uint8_t*)0x7fff001fed7a = t550;
    *(uint8_t*)0x7fff001fed79 = t551;
    *(uint64_t*)0x7fff001fed78 = v6704;

    // 0x1404af773: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7048;

    // 0x1404af7d8: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7187;

    // 0x1404af7e3: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7207;

    // 0x1404af81b: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x29;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x8b;
    *(uint8_t*)0x7fff001fed74 = 0xcf;
    *(uint8_t*)0x7fff001fed73 = 0xd8;
    *(uint8_t*)0x7fff001fed72 = 0x62;
    *(uint8_t*)0x7fff001fed71 = 0xe6;
    *(uint64_t*)0x7fff001fed70 = v7276;

    // 0x1404af863: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t552;
    *(uint8_t*)0x7fff001fedee = t553;
    *(uint8_t*)0x7fff001feded = t554;
    *(uint8_t*)0x7fff001fedec = t555;
    *(uint8_t*)0x7fff001fedeb = t556;
    *(uint8_t*)0x7fff001fedea = t557;
    *(uint8_t*)0x7fff001fede9 = t558;
    *(uint64_t*)0x7fff001fede8 = v7386;

    // 0x1404af871: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x71;
    *(uint8_t*)0x7fff001fed96 = 0x80;
    *(uint8_t*)0x7fff001fed95 = 0x28;
    *(uint8_t*)0x7fff001fed94 = 0x13;
    *(uint8_t*)0x7fff001fed93 = 0x3;
    *(uint8_t*)0x7fff001fed92 = 0x1c;
    *(uint8_t*)0x7fff001fed91 = 0x62;
    *(uint64_t*)0x7fff001fed90 = v5568;

    // 0x1404af8d4: mov ecx, r10d
    *(bytes<0>*)<sym> = t559;

    // 0x1404af8d7: and ecx, eax
    *(bytes<0>*)<sym> = t560;

    // 0x1404af8d9: add ecx, ecx
    *(bytes<0>*)<sym> = t561;

    // 0x1404af8db: lea r11d, [r10 + rax]
    *(bytes<0>*)<sym> = t562;

    // 0x1404af8e4: and r11d, esi
    *(bytes<0>*)<sym> = t563;

    // 0x1404af8e7: neg ecx
    *(bytes<0>*)<sym> = t564;

    // 0x1404af8e9: add ecx, r10d
    *(bytes<0>*)<sym> = t565;

    // 0x1404af8ec: add ecx, 0xac3270
    *(bytes<0>*)<sym> = t566;

    // 0x1404af8f2: and ecx, esi
    *(bytes<0>*)<sym> = t567;

    // 0x1404af902: and edi, 0x15aa7ba
    *(bytes<0>*)<sym> = t568;

    // 0x1404af90a: cmp r11d, eax
    *(bytes<0>*)<sym> = t569;

    // 0x1404af912: cmp ecx, r11d
    *(bytes<0>*)<sym> = t570;

    // 0x1404af918: add r8d, edx
    *(bytes<0>*)<sym> = t571;

    // 0x1404af921: lea r11d, [r8 + r13]
    *(bytes<0>*)<sym> = t572;

    // 0x1404af928: sub r11d, edi
    *(bytes<0>*)<sym> = t573;

    // 0x1404af92b: sub r11d, ebx
    *(bytes<0>*)<sym> = t574;

    // 0x1404af93d: and r12d, eax
    *(bytes<0>*)<sym> = t575;

    // 0x1404af940: and esi, eax
    *(bytes<0>*)<sym> = t576;

    // 0x1404af950: and r14d, 0x2574
    *(bytes<0>*)<sym> = t577;

    // 0x1404af959: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t578;

    // 0x1404af963: and eax, edx
    *(bytes<0>*)<sym> = t579;

    // 0x1404af968: cmp r12d, r13d
    *(bytes<0>*)<sym> = t580;

    // 0x1404af96f: or r8d, eax
    *(bytes<0>*)<sym> = t581;

    // 0x1404af974: cmp esi, r12d
    *(bytes<0>*)<sym> = t582;

    // 0x1404af992: mov qword ptr [rdx + rsi], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v7791;

    // 0x1404af996: or edi, ebx
    *(bytes<0>*)<sym> = t583;

    // 0x1404af998: neg edi
    *(bytes<0>*)<sym> = t584;

    // 0x1404af99c: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t585;

    // 0x1404af9a5: and edx, ebx
    *(bytes<0>*)<sym> = t586;

    // 0x1404af9a7: or edx, eax
    *(bytes<0>*)<sym> = t587;

    // 0x1404af9a9: or edx, r14d
    *(bytes<0>*)<sym> = t588;

    // 0x1404af9ac: add r8d, r11d
    *(bytes<0>*)<sym> = t589;

    // 0x1404af9af: sub r8d, edx
    *(bytes<0>*)<sym> = t590;

    // 0x1404af9b2: add r8d, 0x32ba
    *(bytes<0>*)<sym> = t591;

    // 0x1404afa81: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8139;

    // 0x1404afae4: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t592;
    *(uint8_t*)0x7fff001fedd6 = t593;
    *(uint8_t*)0x7fff001fedd5 = t594;
    *(uint8_t*)0x7fff001fedd4 = t595;
    *(uint8_t*)0x7fff001fedd3 = t596;
    *(uint8_t*)0x7fff001fedd2 = t597;
    *(uint8_t*)0x7fff001fedd1 = t598;
    *(uint64_t*)0x7fff001fedd0 = v8272;

    // 0x1404afb29: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404afb33: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404afb70: cmp r14, r12
    *(bytes<0>*)<sym> = v8222;

    // 0x1404afb77: cmp rax, r12
    *(bytes<0>*)<sym> = v8312;

    // 0x1404afbd8: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404afbe2: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404afbf4: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404afc01: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404afc0f: mov qword ptr [rsi], rdi
    *(uint8_t*)0x7fff001fee47 = t599;
    *(uint8_t*)0x7fff001fee46 = t600;
    *(uint8_t*)0x7fff001fee45 = t601;
    *(uint8_t*)0x7fff001fee44 = t602;
    *(uint8_t*)0x7fff001fee43 = t603;
    *(uint8_t*)0x7fff001fee42 = t604;
    *(uint8_t*)0x7fff001fee41 = t605;
    *(uint64_t*)0x7fff001fee40 = v8770;

    // 0x1404afc12: mov qword ptr [rsi + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t606;
    *(uint8_t*)0x7fff001fee4e = t607;
    *(uint8_t*)0x7fff001fee4d = t608;
    *(uint8_t*)0x7fff001fee4c = t609;
    *(uint8_t*)0x7fff001fee4b = t610;
    *(uint8_t*)0x7fff001fee4a = t611;
    *(uint8_t*)0x7fff001fee49 = t612;
    *(uint64_t*)0x7fff001fee48 = v8161;

    // 0x1404afc75: mov edi, esi
    *(bytes<0>*)<sym> = t613;

    // 0x1404afc77: or edi, 7
    *(bytes<0>*)<sym> = t614;

    // 0x1404afc8e: cmp r8, rdx
    *(bytes<0>*)<sym> = t615;

    // 0x1404afc95: add r9d, esi
    *(bytes<0>*)<sym> = t616;

    // 0x1404afc9e: cmp r8, rdx
    *(bytes<0>*)<sym> = t617;

    // 0x1404afca1: sbb r9d, edi
    *(bytes<0>*)<sym> = t618;

    // 0x1404afca4: add r9d, 7
    *(bytes<0>*)<sym> = t619;

    // 0x1404afce1: mov qword ptr [r10 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t620;
    *(uint8_t*)0x7fff001fee76 = t621;
    *(uint8_t*)0x7fff001fee75 = t622;
    *(uint8_t*)0x7fff001fee74 = t623;
    *(uint8_t*)0x7fff001fee73 = t624;
    *(uint8_t*)0x7fff001fee72 = t625;
    *(uint8_t*)0x7fff001fee71 = t626;
    *(uint64_t*)0x7fff001fee70 = v9099;

    // 0x1404afd0e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9156;

    // 0x1404afd1c: mov qword ptr [r10 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9178;

    // 0x1404afd84: mov qword ptr [r10 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t627;
    *(uint8_t*)0x7fff001fee96 = t628;
    *(uint8_t*)0x7fff001fee95 = t629;
    *(uint8_t*)0x7fff001fee94 = t630;
    *(uint8_t*)0x7fff001fee93 = t631;
    *(uint8_t*)0x7fff001fee92 = t632;
    *(uint8_t*)0x7fff001fee91 = t633;
    *(uint64_t*)0x7fff001fee90 = v9308;

    // 0x1404afdbb: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t634;
    *(uint8_t*)0x7fff001fedbe = t635;
    *(uint8_t*)0x7fff001fedbd = t636;
    *(uint8_t*)0x7fff001fedbc = t637;
    *(uint8_t*)0x7fff001fedbb = t638;
    *(uint8_t*)0x7fff001fedba = t639;
    *(uint8_t*)0x7fff001fedb9 = t640;
    *(uint64_t*)0x7fff001fedb8 = v9376;

    // 0x1404afde4: mov qword ptr [r10 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t641;
    *(uint8_t*)0x7fff001feeee = t642;
    *(uint8_t*)0x7fff001feeed = t643;
    *(uint8_t*)0x7fff001feeec = t644;
    *(uint8_t*)0x7fff001feeeb = t645;
    *(uint8_t*)0x7fff001feeea = t646;
    *(uint8_t*)0x7fff001feee9 = t647;
    *(uint64_t*)0x7fff001feee8 = v9424;

    // 0x1404afdf2: mov ecx, r15d
    *(bytes<0>*)<sym> = t648;

    // 0x1404afdf5: and ecx, 0x7eb92
    *(bytes<0>*)<sym> = t649;

    // 0x1404afe2d: and r9d, 0x311a32b9
    *(bytes<0>*)<sym> = t650;

    // 0x1404afe34: cmp r8, rsi
    *(bytes<0>*)<sym> = t651;

    // 0x1404afe37: adc edi, 0
    *(bytes<0>*)<sym> = t652;

    // 0x1404afe3d: cmp r8, rax
    *(bytes<0>*)<sym> = t653;

    // 0x1404afe40: sbb edi, r9d
    *(bytes<0>*)<sym> = t654;

    // 0x1404afe43: add edi, 0x588d195c
    *(bytes<0>*)<sym> = t655;

    // 0x1404afe96: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t656;
    *(uint8_t*)0x7fff001fedd6 = t657;
    *(uint8_t*)0x7fff001fedd5 = t658;
    *(uint8_t*)0x7fff001fedd4 = t659;
    *(uint8_t*)0x7fff001fedd3 = t660;
    *(uint8_t*)0x7fff001fedd2 = t661;
    *(uint8_t*)0x7fff001fedd1 = t662;
    *(uint64_t*)0x7fff001fedd0 = v9633;

    // 0x1404afea1: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t663;
    *(uint8_t*)0x7fff001fed56 = t664;
    *(uint8_t*)0x7fff001fed55 = t665;
    *(uint8_t*)0x7fff001fed54 = t666;
    *(uint8_t*)0x7fff001fed53 = t667;
    *(uint8_t*)0x7fff001fed52 = t668;
    *(uint8_t*)0x7fff001fed51 = t669;
    *(uint64_t*)0x7fff001fed50 = v9648;

    // 0x1404afeb0: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = t670;
    *(uint8_t*)0x7fff001fed5e = t671;
    *(uint8_t*)0x7fff001fed5d = t672;
    *(uint8_t*)0x7fff001fed5c = t673;
    *(uint8_t*)0x7fff001fed5b = t674;
    *(uint8_t*)0x7fff001fed5a = t675;
    *(uint8_t*)0x7fff001fed59 = t676;
    *(uint64_t*)0x7fff001fed58 = v9671;

    // 0x1404afebd: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t677;
    *(uint8_t*)0x7fff001fedc6 = t678;
    *(uint8_t*)0x7fff001fedc5 = t679;
    *(uint8_t*)0x7fff001fedc4 = t680;
    *(uint8_t*)0x7fff001fedc3 = t681;
    *(uint8_t*)0x7fff001fedc2 = t682;
    *(uint8_t*)0x7fff001fedc1 = t683;
    *(uint64_t*)0x7fff001fedc0 = v9694;

    // 0x1404afecf: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x34;
    *(uint8_t*)0x7fff001feda6 = 0x77;
    *(uint8_t*)0x7fff001feda5 = 0x9f;
    *(uint8_t*)0x7fff001feda4 = 0xa7;
    *(uint8_t*)0x7fff001feda3 = 0xbd;
    *(uint8_t*)0x7fff001feda2 = 0x1c;
    *(uint8_t*)0x7fff001feda1 = 0x6c;
    *(uint64_t*)0x7fff001feda0 = v9717;

    // 0x1404afeea: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t684;
    *(uint8_t*)0x7fff001fee06 = t685;
    *(uint8_t*)0x7fff001fee05 = t686;
    *(uint8_t*)0x7fff001fee04 = t687;
    *(uint8_t*)0x7fff001fee03 = t688;
    *(uint8_t*)0x7fff001fee02 = t689;
    *(uint8_t*)0x7fff001fee01 = t690;
    *(uint64_t*)0x7fff001fee00 = v9750;

    // 0x1404aff27: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x1c;
    *(uint8_t*)0x7fff001fee2e = 0x1b;
    *(uint8_t*)0x7fff001fee2d = 0x44;
    *(uint8_t*)0x7fff001fee2c = 0xfe;
    *(uint8_t*)0x7fff001fee2b = 0x8;
    *(uint8_t*)0x7fff001fee2a = 0x35;
    *(uint8_t*)0x7fff001fee29 = 0x58;
    *(uint64_t*)0x7fff001fee28 = v9807;

    // 0x1404aff46: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t691;
    *(uint8_t*)0x7fff001fedae = t692;
    *(uint8_t*)0x7fff001fedad = t693;
    *(uint8_t*)0x7fff001fedac = t694;
    *(uint8_t*)0x7fff001fedab = t695;
    *(uint8_t*)0x7fff001fedaa = t696;
    *(uint8_t*)0x7fff001feda9 = t697;
    *(uint64_t*)0x7fff001feda8 = v9846;

    // 0x1404aff5d: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t698;
    *(uint8_t*)0x7fff001fed6e = t699;
    *(uint8_t*)0x7fff001fed6d = t700;
    *(uint8_t*)0x7fff001fed6c = t701;
    *(uint8_t*)0x7fff001fed6b = t702;
    *(uint8_t*)0x7fff001fed6a = t703;
    *(uint8_t*)0x7fff001fed69 = t704;
    *(uint64_t*)0x7fff001fed68 = v9824;

    // 0x1404aff6f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9902;

    // 0x1404aff88: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9931;

    // 0x1404affa4: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t705;
    *(uint8_t*)0x7fff001fed66 = t706;
    *(uint8_t*)0x7fff001fed65 = t707;
    *(uint8_t*)0x7fff001fed64 = t708;
    *(uint8_t*)0x7fff001fed63 = t709;
    *(uint8_t*)0x7fff001fed62 = t710;
    *(uint8_t*)0x7fff001fed61 = t711;
    *(uint64_t*)0x7fff001fed60 = v9967;

    // 0x1404affb2: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t712;
    *(uint8_t*)0x7fff001fedc6 = t713;
    *(uint8_t*)0x7fff001fedc5 = t714;
    *(uint8_t*)0x7fff001fedc4 = t715;
    *(uint8_t*)0x7fff001fedc3 = t716;
    *(uint8_t*)0x7fff001fedc2 = t717;
    *(uint8_t*)0x7fff001fedc1 = t718;
    *(uint64_t*)0x7fff001fedc0 = v9982;

    // 0x1404affbe: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v10005;

    // 0x1404affd9: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10038;

    // 0x1404b001a: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t719;
    *(uint8_t*)0x7fff001fef2e = t720;
    *(uint8_t*)0x7fff001fef2d = t721;
    *(uint8_t*)0x7fff001fef2c = t722;
    *(uint8_t*)0x7fff001fef2b = t723;
    *(uint8_t*)0x7fff001fef2a = t724;
    *(uint8_t*)0x7fff001fef29 = t725;
    *(uint64_t*)0x7fff001fef28 = v10135;

    // 0x1404b00bc: mov qword ptr [r11 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10298;

    // 0x1404b00ea: mov qword ptr [r11 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t726;
    *(uint8_t*)0x7fff001fef3e = t727;
    *(uint8_t*)0x7fff001fef3d = t728;
    *(uint8_t*)0x7fff001fef3c = t729;
    *(uint8_t*)0x7fff001fef3b = t730;
    *(uint8_t*)0x7fff001fef3a = t731;
    *(uint8_t*)0x7fff001fef39 = t732;
    *(uint64_t*)0x7fff001fef38 = v10341;

    // 0x1404b011a: mov qword ptr [r11 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v10386;

    // 0x1404b0135: movzx ecx, r14b
    *(bytes<0>*)<sym> = t733;
    *(bytes<0>*)<sym> = t734;

    // 0x1404b0146: mov qword ptr [r11 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t735;
    *(uint8_t*)0x7fff001fef66 = t736;
    *(uint8_t*)0x7fff001fef65 = t737;
    *(uint8_t*)0x7fff001fef64 = t738;
    *(uint8_t*)0x7fff001fef63 = t739;
    *(uint8_t*)0x7fff001fef62 = t740;
    *(uint8_t*)0x7fff001fef61 = t741;
    *(uint64_t*)0x7fff001fef60 = v10459;

    // 0x1404b0165: mov qword ptr [r11 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = t742;
    *(uint8_t*)0x7fff001fef6e = t743;
    *(uint8_t*)0x7fff001fef6d = t744;
    *(uint8_t*)0x7fff001fef6c = t745;
    *(uint8_t*)0x7fff001fef6b = t746;
    *(uint8_t*)0x7fff001fef6a = t747;
    *(uint8_t*)0x7fff001fef69 = t748;
    *(uint64_t*)0x7fff001fef68 = v10494;

    // 0x1404b01be: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t749;
    *(uint8_t*)0x7fff001fefb6 = t750;
    *(uint8_t*)0x7fff001fefb5 = t751;
    *(uint8_t*)0x7fff001fefb4 = t752;
    *(uint8_t*)0x7fff001fefb3 = t753;
    *(uint8_t*)0x7fff001fefb2 = t754;
    *(uint8_t*)0x7fff001fefb1 = t755;
    *(uint64_t*)0x7fff001fefb0 = v10625;

    // 0x1404b020c: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t756;
    *(uint8_t*)0x7fff001fefde = t757;
    *(uint8_t*)0x7fff001fefdd = t758;
    *(uint8_t*)0x7fff001fefdc = t759;
    *(uint8_t*)0x7fff001fefdb = t760;
    *(uint8_t*)0x7fff001fefda = t761;
    *(uint8_t*)0x7fff001fefd9 = t762;
    *(uint64_t*)0x7fff001fefd8 = v10708;

    // 0x1404b022b: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t763;
    *(uint8_t*)0x7fff001fefe6 = t764;
    *(uint8_t*)0x7fff001fefe5 = t765;
    *(uint8_t*)0x7fff001fefe4 = t766;
    *(uint8_t*)0x7fff001fefe3 = t767;
    *(uint8_t*)0x7fff001fefe2 = t768;
    *(uint8_t*)0x7fff001fefe1 = t769;
    *(uint64_t*)0x7fff001fefe0 = v10737;

    // 0x1403f6e3d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x6e;
    *(uint64_t*)0x7fff001fee38 = 0x1403f6e42;

    // 0x1403f6e4a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x6e;
    *(uint64_t*)0x7fff001feff8 = 0x1403f6e4e;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t770;
    *(uint8_t*)0x7fff001feff6 = t771;
    *(uint8_t*)0x7fff001feff5 = t772;
    *(uint8_t*)0x7fff001feff4 = t773;
    *(uint8_t*)0x7fff001feff3 = t774;
    *(uint8_t*)0x7fff001feff2 = t775;
    *(uint8_t*)0x7fff001feff1 = t776;
    *(uint64_t*)0x7fff001feff0 = v10954;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t777;
    *(uint8_t*)0x7fff001fefee = t778;
    *(uint8_t*)0x7fff001fefed = t779;
    *(uint8_t*)0x7fff001fefec = t780;
    *(uint8_t*)0x7fff001fefeb = t781;
    *(uint8_t*)0x7fff001fefea = t782;
    *(uint8_t*)0x7fff001fefe9 = t783;
    *(uint64_t*)0x7fff001fefe8 = v10962;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t784;
    *(uint8_t*)0x7fff001fefe6 = t785;
    *(uint8_t*)0x7fff001fefe5 = t786;
    *(uint8_t*)0x7fff001fefe4 = t787;
    *(uint8_t*)0x7fff001fefe3 = t788;
    *(uint8_t*)0x7fff001fefe2 = t789;
    *(uint8_t*)0x7fff001fefe1 = t790;
    *(uint64_t*)0x7fff001fefe0 = v10994;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t791;
    *(uint8_t*)0x7fff001fefde = t792;
    *(uint8_t*)0x7fff001fefdd = t793;
    *(uint8_t*)0x7fff001fefdc = t794;
    *(uint8_t*)0x7fff001fefdb = t795;
    *(uint8_t*)0x7fff001fefda = t796;
    *(uint8_t*)0x7fff001fefd9 = t797;
    *(uint64_t*)0x7fff001fefd8 = v10992;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff0c7 = t798;
    *(uint8_t*)0x7fff001ff0c6 = t799;
    *(uint8_t*)0x7fff001ff0c5 = t800;
    *(uint8_t*)0x7fff001ff0c4 = t801;
    *(uint8_t*)0x7fff001ff0c3 = t802;
    *(uint8_t*)0x7fff001ff0c2 = t803;
    *(uint8_t*)0x7fff001ff0c1 = t804;
    *(uint64_t*)0x7fff001ff0c0 = v10948;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0xd0b325d838c66723: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t805;
    *(uint8_t*)0xd0b325d838c66723 = t805;

    // 0xd0b325d838c66725: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t806;
    *(uint8_t*)0xd0b325d838c66723 = t806;

    // 0xd0b325d838c66727: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t807;
    *(uint8_t*)0xd0b325d838c66723 = t807;

    // 0xd0b325d838c66729: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t808;
    *(uint8_t*)0xd0b325d838c66723 = t808;

    // 0xd0b325d838c6672b: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t809;
    *(uint8_t*)0xd0b325d838c66723 = t809;

    // 0xd0b325d838c6672d: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t810;
    *(uint8_t*)0xd0b325d838c66723 = t810;

    // 0xd0b325d838c6672f: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t811;
    *(uint8_t*)0xd0b325d838c66723 = t811;

    // 0xd0b325d838c66731: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t812;
    *(uint8_t*)0xd0b325d838c66723 = t812;

    // 0xd0b325d838c66733: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t813;
    *(uint8_t*)0xd0b325d838c66723 = t813;

    // 0xd0b325d838c66735: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t814;
    *(uint8_t*)0xd0b325d838c66723 = t814;

    // 0xd0b325d838c66737: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t815;
    *(uint8_t*)0xd0b325d838c66723 = t815;

    // 0xd0b325d838c66739: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t816;
    *(uint8_t*)0xd0b325d838c66723 = t816;

    // 0xd0b325d838c6673b: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t817;
    *(uint8_t*)0xd0b325d838c66723 = t817;

    // 0xd0b325d838c6673d: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t818;
    *(uint8_t*)0xd0b325d838c66723 = t818;

    // 0xd0b325d838c6673f: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t819;
    *(uint8_t*)0xd0b325d838c66723 = t819;

    // 0xd0b325d838c66741: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t820;
    *(uint8_t*)0xd0b325d838c66723 = t820;

    // 0xd0b325d838c66743: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t821;
    *(uint8_t*)0xd0b325d838c66723 = t821;

    // 0xd0b325d838c66745: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t822;
    *(uint8_t*)0xd0b325d838c66723 = t822;

    // 0xd0b325d838c66747: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t823;
    *(uint8_t*)0xd0b325d838c66723 = t823;

    // 0xd0b325d838c66749: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t824;
    *(uint8_t*)0xd0b325d838c66723 = t824;

    // 0xd0b325d838c6674b: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t825;
    *(uint8_t*)0xd0b325d838c66723 = t825;

    // 0xd0b325d838c6674d: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t826;
    *(uint8_t*)0xd0b325d838c66723 = t826;

    // 0xd0b325d838c6674f: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t827;
    *(uint8_t*)0xd0b325d838c66723 = t827;

    // 0xd0b325d838c66751: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t828;
    *(uint8_t*)0xd0b325d838c66723 = t828;

    // 0xd0b325d838c66753: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t829;
    *(uint8_t*)0xd0b325d838c66723 = t829;

    // 0xd0b325d838c66755: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t830;
    *(uint8_t*)0xd0b325d838c66723 = t830;

    // 0xd0b325d838c66757: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t831;
    *(uint8_t*)0xd0b325d838c66723 = t831;

    // 0xd0b325d838c66759: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t832;
    *(uint8_t*)0xd0b325d838c66723 = t832;

    // 0xd0b325d838c6675b: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t833;
    *(uint8_t*)0xd0b325d838c66723 = t833;

    // 0xd0b325d838c6675d: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t834;
    *(uint8_t*)0xd0b325d838c66723 = t834;

    // 0xd0b325d838c6675f: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t835;
    *(uint8_t*)0xd0b325d838c66723 = t835;

    // 0xd0b325d838c66761: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t836;
    *(uint8_t*)0xd0b325d838c66723 = t836;

    // 0xd0b325d838c66763: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t837;
    *(uint8_t*)0xd0b325d838c66723 = t837;

    // 0xd0b325d838c66765: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t838;
    *(uint8_t*)0xd0b325d838c66723 = t838;

    // 0xd0b325d838c66767: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t839;
    *(uint8_t*)0xd0b325d838c66723 = t839;

    // 0xd0b325d838c66769: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t840;
    *(uint8_t*)0xd0b325d838c66723 = t840;

    // 0xd0b325d838c6676b: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t841;
    *(uint8_t*)0xd0b325d838c66723 = t841;

    // 0xd0b325d838c6676d: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t842;
    *(uint8_t*)0xd0b325d838c66723 = t842;

    // 0xd0b325d838c6676f: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t843;
    *(uint8_t*)0xd0b325d838c66723 = t843;

    // 0xd0b325d838c66771: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t844;
    *(uint8_t*)0xd0b325d838c66723 = t844;

    // 0xd0b325d838c66773: add byte ptr [rax], al
    *(uint8_t*)0xd0b325d838c66723 = t845;
    *(uint8_t*)0xd0b325d838c66723 = t845;
```
