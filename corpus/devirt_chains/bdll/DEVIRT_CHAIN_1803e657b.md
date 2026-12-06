# Devirtualized pseudocode — chain bdll_1803e657b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e657b` |
| seed | `0x1aeaa606aae749dd` |
| insns_emulated | `4000` |
| expected_insns | `10389` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180910389` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3698 |
| raw mem_writes | 2256 |
| stmts after lifting | 5954 |
| constant-only writes before fold | 3938 |
| constant-only writes after fold  | 3938 |
| byte-stores coalesced | 223 |
| stmts killed by DCE | 2937 |
| CSE duplicate RHS avoided | 32 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x78b990f6a4205a61
   rcx = 0x3
   rdx = 0x1
   r12 = 0x0
   r13 = 0xfb6b6776820ba42b
   rsp = 0x7fff001fec68
   rip = 0x180910393
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = zext<?>(v3688)
    t3 = zext<?>(v3691)
    t4 = zext<?>(v3699)
    t5 = zext<?>(v3702)
    t6 = (v3710 >> 0x1b)
    t7 = zext<?>(v3730)
    t8 = zext<?>(v3733)
    t9 = zext<?>(v3749)
   t10 = (v3750 << 0x1b)
   t11 = (v3703 | v3760)
   t12 = zext<?>(v3774)
   t13 = (v3782 >> 0x36)
   t14 = concat(extract<63:16>(v3784), (extract<15:0>(v3784) + zext<?>(v3793)))
   t15 = zext<?>(v3808)
   t16 = (v3809 << 0x36)
   t17 = (v3767 & v3818)
   t18 = (v3820 | v3811)
   t19 = (v3849 - v3827)
   t20 = (v8412 - v8414)
   t21 = (v8708 * v3340)
   t22 = (v8714 & v8710)
   t23 = (v8734 & v8697)
   t24 = (v8750 >> 0x26)
   t25 = zext<?>(v8778)
   t26 = (v8779 << 0x26)
   t27 = (v8787 + v8736)
   t28 = (v8794 + v8810)
   t29 = (v9361 & v9369)
   t30 = zext<?>(v9457)
   t31 = (v9458 << 0x26)
   t32 = (v9466 | v9371)
   t33 = (v9405 - v9473)
   t34 = zext<?>(v9542)
   t35 = zext<?>(v9547)
   t36 = zext<?>(v9552)
   t37 = zext<?>(v9555)
   t38 = zext<?>(v9564)
   t39 = zext<?>(v9581)
   t40 = zext<?>(v9632)
   t41 = zext<?>(v9640)
   t42 = zext<?>(v9648)
   t43 = zext<?>(v9665)
   t44 = concat(extract<63:16>(v9666), (extract<15:0>(v9665) + zext<?>(v9698)))
   t45 = zext<?>(v9712)
   t46 = zext<?>(v9721)
   t47 = zext<?>(v9729)
   t48 = (v10457 * v3340)
   t49 = (v10465 ^ v10463)
   t50 = (v10467 * v10463)
   t51 = (v10478 >> 0x3c)
   t52 = (v10487 >> 0x20)
   t53 = (v10489 >> (zext<64>(extract<7:0>(v10480)) & 0x3f))
   t54 = (v10496 ^ v10474)
   t55 = (v10503 * v10463)
   t56 = (v10516 ^ v10514)
   t57 = (v10518 * v10514)
   t58 = (v10529 >> 0x3c)
   t59 = (v10538 >> 0x20)
   t60 = (v10540 >> (zext<64>(extract<7:0>(v10531)) & 0x3f))
   t61 = (v10547 ^ v10525)
   t62 = (v10554 * v10514)
   t63 = (v10510 ^ v10619)
   t64 = concat(0x0, ((v10645 == 0) ? 0x1 : 0x0))
   t65 = (v10666 ^ v10664)
   t66 = (v10668 * v10664)
   t67 = (v10679 >> 0x3c)
   t68 = (v10688 >> 0x20)
   t69 = (v10690 >> (zext<64>(extract<7:0>(v10681)) & 0x3f))
   t70 = (v10697 ^ v10675)
   t71 = (v10704 * v10664)
   t72 = (v10711 ^ v10619)
   t73 = concat(0x0, ((v10737 == 0) ? 0x1 : 0x0))
   t74 = concat(0xe9c593698b8aa8, ((v10737 == 1) ? 0x1 : 0x0))
   t75 = (v10760 ^ v10758)
   t76 = (v10762 * v10758)
   t77 = (v10773 >> 0x3c)
   t78 = (v10782 >> 0x20)
   t79 = (v10784 >> (zext<64>(extract<7:0>(v10775)) & 0x3f))
   t80 = (v10791 ^ v10769)
   t81 = (v10798 * v10758)
   t82 = (v10805 ^ v10619)
   t83 = concat(0x0, ((v10831 == 0) ? 0x1 : 0x0))
   t84 = concat(0x0, ((v10831 == 1) ? 0x1 : 0x0))
   t85 = (v10854 ^ v10852)
   t86 = (v10856 * v10852)
   t87 = (v10867 >> 0x3c)
   t88 = (v10876 >> 0x20)
   t89 = (v10878 >> (zext<64>(extract<7:0>(v10869)) & 0x3f))
   t90 = (v10885 ^ v10863)
   t91 = (v10892 * v10852)
   t92 = (v10899 ^ v10619)
   t93 = (v10903 - v9991)
   t94 = (v10918 - v10079)
   t95 = (v10952 + v10944)
   t96 = concat(0xe9c593698b8aa8, (((v10737 == 1) ? 0x1 : 0x0) & ((v10645 == 1) ? 0x1 : 0x0)))
   t97 = concat(0xe9c593698b8aa8, ((((v10737 == 1) ? 0x1 : 0x0) & ((v10645 == 1) ? 0x1 : 0x0)) & ((v10831 == 1) ? 0x1 : 0x0)))
   t98 = zext<?>(v10977)
   t99 = (v11564 ^ v11562)
  t100 = (v11566 * v11562)
  t101 = (v11577 >> 0x3c)
  t102 = (v11586 >> 0x20)
  t103 = (v11588 >> (zext<64>(extract<7:0>(v11579)) & 0x3f))
  t104 = (v11595 ^ v11573)
  t105 = (v10459 ^ v11609)
  t106 = (v11611 * v11609)
  t107 = (v11622 >> 0x3c)
  t108 = (v11631 >> 0x20)
  t109 = (v11633 >> (zext<64>(extract<7:0>(v11624)) & 0x3f))
  t110 = (v11602 * v11562)
  t111 = (v11640 ^ v11618)
  t112 = (v11651 * v11609)
  t113 = (v11658 ^ v11647)
  t114 = (v11680 ^ v11662)
  t115 = (v11689 - v11682)
  t116 = (v11699 + v11691)
  t117 = (v11709 | v10647)
  t118 = (v11736 | v8549)
  t119 = (v11738 | v11729)
  t120 = (v11765 + v11682)
  t121 = (v11701 * v11752)
  t122 = (v12066 + v11767)
  t123 = concat(0x0, (((v10831 == 1) ? 0x1 : 0x0) & ((v10737 == 1) ? 0x1 : 0x0)))
  t124 = concat(0x0, ((((v10831 == 1) ? 0x1 : 0x0) & ((v10737 == 1) ? 0x1 : 0x0)) & ((v10645 == 1) ? 0x1 : 0x0)))
  t125 = zext<?>(v13253)
  t126 = zext<?>(v13275)
  t127 = (v13456 * v13458)
  t128 = (v13472 * v13470)
  t129 = (v13474 + v13460)
  t130 = (v13466 * v13454)
  t131 = (v13490 * v13458)
  t132 = (v13492 + v13486)
  t133 = (v13524 * v13470)
  t134 = (v13530 * v13458)
  t135 = (v13526 + v13516)
  t136 = (v13537 + v13516)
  t137 = (v11767 + v13549)
  t138 = (v13678 * v9556)
  t139 = (v13680 - v13693)
  t140 = (v13717 - v13707)
  t141 = (v13719 + v13686)
  t142 = -(v13707)
  t143 = (v13757 + v13749)
  t144 = -(v13840)
  t145 = (v13902 * v13904)
  t146 = (v13906 + v13715)
  t147 = (v13918 ^ v11662)
  t148 = (v13715 + v13920)
  t149 = (v13927 + v13935)
  t150 = (v13937 + v13892)
  t151 = (v13892 + v3405)
  t152 = (v14139 * v13904)
  t153 = (v14156 * v13900)
  t154 = (v14158 + v14141)
  t155 = (v14152 * v14137)
  t156 = (v13910 + v13920)
  t157 = (v14174 + v13935)
  t158 = (v14182 + v14170)
  t159 = (v13900 * v13904)
  t160 = (v14222 * v13904)
  t161 = (v14218 + v14210)
  t162 = (v14224 + v14210)
  t163 = (v14287 ^ v11662)
  t164 = (v14296 + v14289)
  t165 = (v14298 ^ v14306)
  t166 = (v14315 - v14308)
  t167 = (v14317 * v11745)
  t168 = (v14325 + v14308)
  t169 = (v22319 * v22306)
  t170 = zext<?>(v22327)
  t171 = zext<?>(v22330)
  t172 = zext<?>(v22347)
  t173 = zext<?>(v22350)
  t174 = (v22358 >> 0x18)
  t175 = zext<?>(v22369)
  t176 = zext<?>(v22372)
  t177 = zext<?>(v22397)
  t178 = zext<?>(v22400)
  t179 = zext<?>(v22411)
  t180 = (v22401 << 0x18)
  t181 = (v22351 | v22419)
  t182 = (v22433 >> 0x30)
  t183 = concat(extract<63:16>(v22448), (extract<15:0>(v22448) + zext<?>(v22468)))
  t184 = zext<?>(v22485)
  t185 = (v22486 << 0x30)
  t186 = (v22426 & v22495)
  t187 = (v22497 | v22488)
  t188 = (v22511 - v22504)
  t189 = (v22532 >> 0x30)
  t190 = (v22552 >> 0x18)
  t191 = zext<?>(v22561)
  t192 = zext<?>(v22564)
  t193 = zext<?>(v22582)
  t194 = concat(0x0, ((v22588 == 0) ? 0x1 : 0x0))
  t195 = zext<?>(v22592)
  t196 = zext<?>(v22606)
  t197 = zext<?>(v22617)
  t198 = concat(0x0, (((~(v22636) & ~(v22640)) == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v22644)
  t200 = zext<?>(v22655)
  t201 = zext<?>(v22664)
  t202 = zext<?>(v22675)
  t203 = zext<?>(v22683)
  t204 = zext<?>(v22686)
  t205 = zext<?>(v22695)
  t206 = concat(0x0, (((~(v22712) & ~(v22716)) == 1) ? 0x1 : 0x0))
  t207 = concat(0x0, ((v22732 == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v22736)
  t209 = zext<?>(v22744)
  t210 = concat(0x0, ((v22771 == 0) ? 0x1 : 0x0))
  t211 = concat(0x0, ((v22771 == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v22777)
  t213 = zext<?>(v22785)
  t214 = zext<?>(v22793)
  t215 = zext<?>(v22804)
  t216 = zext<?>(v22813)
  t217 = zext<?>(v22822)
  t218 = zext<?>(v22833)
  t219 = concat(0x0, (((~(v22850) & ~(v22854)) == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v22858)
  t221 = zext<?>(v22861)
  t222 = zext<?>(v22869)
  t223 = concat(extract<63:8>(v22870), (((~(v22879) & ~(v22883)) == 1) ? 0x1 : 0x0))
  t224 = concat(0x0, ((((~(v22850) & ~(v22854)) == 1) ? 0x1 : 0x0) | (((~(v22879) & ~(v22883)) == 1) ? 0x1 : 0x0)))
  t225 = zext<?>(v22895)
  t226 = zext<?>(v22898)
  t227 = zext<?>(v22901)
  t228 = zext<?>(v22911)
  t229 = zext<?>(v22921)
  t230 = (v22482 >> 0x3f)
  t231 = zext<?>(v22938)
  t232 = zext<?>(v22941)
  t233 = concat(0x0, ((v22969 == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v22977)
  t235 = concat(0x0, ((v23003 == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v23007)
  t237 = zext<?>(v23015)
  t238 = zext<?>(v23037)
  t239 = zext<?>(v23045)
  t240 = zext<?>(v23053)
  t241 = concat(extract<63:8>(v23054), (extract<7:0>(v22929) ^ extract<7:0>(v23045)))
  t242 = zext<?>(v23063)
  t243 = concat(extract<63:8>(v23064), (extract<7:0>(v22929) ^ extract<7:0>(v22921)))
  t244 = concat(extract<63:8>(v23064), ((extract<7:0>(v22929) ^ extract<7:0>(v22921)) & (extract<7:0>(v22929) ^ extract<7:0>(v23045))))
  t245 = concat(extract<63:8>(v23064), (((extract<7:0>(v22929) ^ extract<7:0>(v22921)) & (extract<7:0>(v22929) ^ extract<7:0>(v23045))) ^ extract<7:0>(v22921)))
  t246 = (v22665 << 0x18)
  t247 = (v22618 | v23087)
  t248 = (v22814 << 0x30)
  t249 = (v23094 & v23108)
  t250 = (v23110 | v23101)
  t251 = (v23126 ^ v23124)
  t252 = (v23128 * v23124)
  t253 = (v23139 >> 0x3c)
  t254 = (v23148 >> 0x20)
  t255 = (v23150 >> (zext<64>(extract<7:0>(v23141)) & 0x3f))
  t256 = (v23157 ^ v23135)
  t257 = (v23173 ^ v23171)
  t258 = (v23175 * v23171)
  t259 = (v23186 >> 0x3c)
  t260 = (v23195 >> 0x20)
  t261 = (v23197 >> (zext<64>(extract<7:0>(v23188)) & 0x3f))
  t262 = (v23164 * v23124)
  t263 = (v23204 ^ v23182)
  t264 = (v23215 * v23171)
  t265 = (v23211 ^ v23222)
  t266 = (v23235 ^ v23233)
  t267 = (v23237 * v23233)
  t268 = (v23248 >> 0x3c)
  t269 = (v23257 >> 0x20)
  t270 = (v23259 >> (zext<64>(extract<7:0>(v23250)) & 0x3f))
  t271 = (v23273 ^ v23226)
  t272 = (v23266 ^ v23244)
  t273 = (v23282 * v23233)
  t274 = (v23289 ^ v23222)
  t275 = (v23300 ^ v23293)
  t276 = (v23302 | v23275)
  t277 = (v23117 ^ v23316)
  t278 = (v23318 * v23316)
  t279 = (v23329 >> 0x3c)
  t280 = (v23338 >> 0x20)
  t281 = (v23340 >> (zext<64>(extract<7:0>(v23331)) & 0x3f))
  t282 = (v23347 ^ v23325)
  t283 = (v23354 * v23316)
  t284 = (v23361 ^ v23222)
  t285 = extract<63:56>(v2059)
  t286 = extract<55:48>(v2059)
  t287 = extract<47:40>(v2059)
  t288 = extract<39:32>(v2059)
  t289 = extract<31:24>(v2059)
  t290 = extract<23:16>(v2059)
  t291 = extract<15:8>(v2059)
  t292 = extract<63:56>(v2050)
  t293 = extract<55:48>(v2050)
  t294 = extract<47:40>(v2050)
  t295 = extract<39:32>(v2050)
  t296 = extract<31:24>(v2050)
  t297 = extract<23:16>(v2050)
  t298 = extract<15:8>(v2050)
  t299 = extract<63:56>(v2056)
  t300 = extract<55:48>(v2056)
  t301 = extract<47:40>(v2056)
  t302 = extract<39:32>(v2056)
  t303 = extract<31:24>(v2056)
  t304 = extract<23:16>(v2056)
  t305 = extract<15:8>(v2056)
  t306 = extract<63:56>(v2048)
  t307 = extract<55:48>(v2048)
  t308 = extract<47:40>(v2048)
  t309 = extract<39:32>(v2048)
  t310 = extract<31:24>(v2048)
  t311 = extract<23:16>(v2048)
  t312 = extract<15:8>(v2048)
  t313 = extract<63:56>(v2049)
  t314 = extract<55:48>(v2049)
  t315 = extract<47:40>(v2049)
  t316 = extract<39:32>(v2049)
  t317 = extract<31:24>(v2049)
  t318 = extract<23:16>(v2049)
  t319 = extract<15:8>(v2049)
  t320 = extract<63:56>(v2055)
  t321 = extract<55:48>(v2055)
  t322 = extract<47:40>(v2055)
  t323 = extract<39:32>(v2055)
  t324 = extract<31:24>(v2055)
  t325 = extract<23:16>(v2055)
  t326 = extract<15:8>(v2055)
  t327 = extract<63:56>(v2054)
  t328 = extract<55:48>(v2054)
  t329 = extract<47:40>(v2054)
  t330 = extract<39:32>(v2054)
  t331 = extract<31:24>(v2054)
  t332 = extract<23:16>(v2054)
  t333 = extract<15:8>(v2054)
  t334 = extract<63:56>(v2051)
  t335 = extract<55:48>(v2051)
  t336 = extract<47:40>(v2051)
  t337 = extract<39:32>(v2051)
  t338 = extract<31:24>(v2051)
  t339 = extract<23:16>(v2051)
  t340 = extract<15:8>(v2051)
  t341 = extract<63:56>(v2247)
  t342 = extract<55:48>(v2247)
  t343 = extract<47:40>(v2247)
  t344 = extract<39:32>(v2247)
  t345 = extract<31:24>(v2247)
  t346 = extract<23:16>(v2247)
  t347 = extract<15:8>(v2247)
  t348 = extract<63:56>(v2058)
  t349 = extract<55:48>(v2058)
  t350 = extract<47:40>(v2058)
  t351 = extract<39:32>(v2058)
  t352 = extract<31:24>(v2058)
  t353 = extract<23:16>(v2058)
  t354 = extract<15:8>(v2058)
  t355 = extract<63:56>(v2053)
  t356 = extract<55:48>(v2053)
  t357 = extract<47:40>(v2053)
  t358 = extract<39:32>(v2053)
  t359 = extract<31:24>(v2053)
  t360 = extract<23:16>(v2053)
  t361 = extract<15:8>(v2053)
  t362 = extract<63:56>(v2057)
  t363 = extract<55:48>(v2057)
  t364 = extract<47:40>(v2057)
  t365 = extract<39:32>(v2057)
  t366 = extract<31:24>(v2057)
  t367 = extract<23:16>(v2057)
  t368 = extract<15:8>(v2057)
  t369 = extract<63:56>(v3275)
  t370 = extract<55:48>(v3275)
  t371 = extract<47:40>(v3275)
  t372 = extract<39:32>(v3275)
  t373 = extract<31:24>(v3275)
  t374 = extract<23:16>(v3275)
  t375 = extract<15:8>(v3275)
  t376 = extract<63:56>(v3314)
  t377 = extract<55:48>(v3314)
  t378 = extract<47:40>(v3314)
  t379 = extract<39:32>(v3314)
  t380 = extract<31:24>(v3314)
  t381 = extract<23:16>(v3314)
  t382 = extract<15:8>(v3314)
  t383 = extract<63:56>(v3327)
  t384 = extract<55:48>(v3327)
  t385 = extract<47:40>(v3327)
  t386 = extract<39:32>(v3327)
  t387 = extract<31:24>(v3327)
  t388 = extract<23:16>(v3327)
  t389 = extract<15:8>(v3327)
  t390 = extract<63:56>(v3340)
  t391 = extract<55:48>(v3340)
  t392 = extract<47:40>(v3340)
  t393 = extract<39:32>(v3340)
  t394 = extract<31:24>(v3340)
  t395 = extract<23:16>(v3340)
  t396 = extract<15:8>(v3340)
  t397 = extract<63:56>(v3353)
  t398 = extract<55:48>(v3353)
  t399 = extract<47:40>(v3353)
  t400 = extract<39:32>(v3353)
  t401 = extract<31:24>(v3353)
  t402 = extract<23:16>(v3353)
  t403 = extract<15:8>(v3353)
  t404 = extract<63:56>(v3366)
  t405 = extract<55:48>(v3366)
  t406 = extract<47:40>(v3366)
  t407 = extract<39:32>(v3366)
  t408 = extract<31:24>(v3366)
  t409 = extract<23:16>(v3366)
  t410 = extract<15:8>(v3366)
  t411 = extract<63:56>(v3379)
  t412 = extract<55:48>(v3379)
  t413 = extract<47:40>(v3379)
  t414 = extract<39:32>(v3379)
  t415 = extract<31:24>(v3379)
  t416 = extract<23:16>(v3379)
  t417 = extract<15:8>(v3379)
  t418 = extract<31:0>(v3686)
  t419 = (v3688 & 0x7ffffff)
  t420 = extract<31:0>((0x10 + v3405))
  t421 = (v3699 & 0x7ffffff)
  t422 = extract<63:56>(v3405)
  t423 = extract<55:48>(v3405)
  t424 = extract<47:40>(v3405)
  t425 = extract<39:32>(v3405)
  t426 = extract<31:24>(v3405)
  t427 = extract<23:16>(v3405)
  t428 = extract<15:8>(v3405)
  t429 = extract<31:0>(v3723)
  t430 = (v3730 & 0x7ffffff)
  t431 = (v3702 - v3691)
  t432 = (extract<31:0>(v3723) + zext<?>(v3743))
  t433 = (v3749 & 0x7ffffff)
  t434 = (v3774 - v3733)
  t435 = (extract<15:0>(v3784) + zext<?>(v3793))
  t436 = zext<?>(v3807)
  t437 = extract<63:56>(v3827)
  t438 = extract<55:48>(v3827)
  t439 = extract<47:40>(v3827)
  t440 = extract<39:32>(v3827)
  t441 = extract<31:24>(v3827)
  t442 = extract<23:16>(v3827)
  t443 = extract<15:8>(v3827)
  t444 = extract<63:56>(v3851)
  t445 = extract<55:48>(v3851)
  t446 = extract<47:40>(v3851)
  t447 = extract<39:32>(v3851)
  t448 = extract<31:24>(v3851)
  t449 = extract<23:16>(v3851)
  t450 = extract<15:8>(v3851)
  t451 = extract<63:56>(v8716)
  t452 = extract<55:48>(v8716)
  t453 = extract<47:40>(v8716)
  t454 = extract<39:32>(v8716)
  t455 = extract<31:24>(v8716)
  t456 = extract<23:16>(v8716)
  t457 = extract<15:8>(v8716)
  t458 = extract<63:56>(v8752)
  t459 = extract<55:48>(v8752)
  t460 = extract<47:40>(v8752)
  t461 = extract<39:32>(v8752)
  t462 = extract<31:24>(v8752)
  t463 = extract<23:16>(v8752)
  t464 = extract<15:8>(v8752)
  t465 = (extract<31:0>(v8752) + zext<?>(v8772))
  t466 = (v9371 - v8716)
  t467 = (extract<31:0>(v8752) + zext<?>(v9451))
  t468 = extract<63:56>(v9473)
  t469 = extract<55:48>(v9473)
  t470 = extract<47:40>(v9473)
  t471 = extract<39:32>(v9473)
  t472 = extract<31:24>(v9473)
  t473 = extract<23:16>(v9473)
  t474 = extract<15:8>(v9473)
  t475 = extract<63:56>(v9499)
  t476 = extract<55:48>(v9499)
  t477 = extract<47:40>(v9499)
  t478 = extract<39:32>(v9499)
  t479 = extract<31:24>(v9499)
  t480 = extract<23:16>(v9499)
  t481 = extract<15:8>(v9499)
  t482 = (0x642d9bcd * extract<31:0>(v3327))
  t483 = (v9542 * 0xf70d7b0d)
  t484 = extract<31:0>((v9516 + v9548))
  t485 = (v9552 + 0xfe867d28)
  t486 = (0xed81c42e + v9547)
  t487 = (v9564 + 0xfe867d28)
  t488 = extract<63:56>(v9556)
  t489 = extract<55:48>(v9556)
  t490 = extract<47:40>(v9556)
  t491 = extract<39:32>(v9556)
  t492 = extract<31:24>(v9555)
  t493 = extract<23:16>(v9555)
  t494 = extract<15:8>(v9555)
  t495 = (v9555 & 0xfffff)
  t496 = (v9581 & 0xfffff)
  t497 = (v9555 >> 0x14)
  t498 = (v9640 - v9632)
  t499 = extract<31:0>(v9704)
  t500 = (v9712 << 0x14)
  t501 = (v9721 | v9648)
  t502 = extract<31:24>(v9729)
  t503 = extract<23:16>(v9729)
  t504 = extract<15:8>(v9729)
  t505 = (v10623 - v10630)
  t506 = (v10715 - v10722)
  t507 = ((v10737 == 1) ? 0x1 : 0x0)
  t508 = (v10809 - v10816)
  t509 = ((v10831 == 1) ? 0x1 : 0x0)
  t510 = ((((v10737 == 1) ? 0x1 : 0x0) & ((v10645 == 1) ? 0x1 : 0x0)) & ((v10831 == 1) ? 0x1 : 0x0))
  t511 = zext<?>(v10976)
  t512 = extract<63:56>(v11662)
  t513 = extract<55:48>(v11662)
  t514 = extract<47:40>(v11662)
  t515 = extract<39:32>(v11662)
  t516 = extract<31:24>(v11662)
  t517 = extract<23:16>(v11662)
  t518 = extract<15:8>(v11662)
  t519 = extract<63:56>(v11745)
  t520 = extract<55:48>(v11745)
  t521 = extract<47:40>(v11745)
  t522 = extract<39:32>(v11745)
  t523 = extract<31:24>(v11745)
  t524 = extract<23:16>(v11745)
  t525 = extract<15:8>(v11745)
  t526 = extract<63:56>(v12070)
  t527 = extract<55:48>(v12070)
  t528 = extract<47:40>(v12070)
  t529 = extract<39:32>(v12070)
  t530 = extract<31:24>(v12070)
  t531 = extract<23:16>(v12070)
  t532 = extract<15:8>(v12070)
  t533 = extract<31:0>(v13246)
  t534 = ((((v10831 == 1) ? 0x1 : 0x0) & ((v10737 == 1) ? 0x1 : 0x0)) & ((v10645 == 1) ? 0x1 : 0x0))
  t535 = zext<?>(v13274)
  t536 = extract<63:56>(v13659)
  t537 = extract<55:48>(v13659)
  t538 = extract<47:40>(v13659)
  t539 = extract<39:32>(v13659)
  t540 = extract<31:24>(v13659)
  t541 = extract<23:16>(v13659)
  t542 = extract<15:8>(v13659)
  t543 = extract<63:56>(v13819)
  t544 = extract<55:48>(v13819)
  t545 = extract<47:40>(v13819)
  t546 = extract<39:32>(v13819)
  t547 = extract<31:24>(v13819)
  t548 = extract<23:16>(v13819)
  t549 = extract<15:8>(v13819)
  t550 = extract<63:56>(v14023)
  t551 = extract<55:48>(v14023)
  t552 = extract<47:40>(v14023)
  t553 = extract<39:32>(v14023)
  t554 = extract<31:24>(v14023)
  t555 = extract<23:16>(v14023)
  t556 = extract<15:8>(v14023)
  t557 = extract<63:56>(v14122)
  t558 = extract<55:48>(v14122)
  t559 = extract<47:40>(v14122)
  t560 = extract<39:32>(v14122)
  t561 = extract<31:24>(v14122)
  t562 = extract<23:16>(v14122)
  t563 = extract<15:8>(v14122)
  t564 = extract<63:56>(v14268)
  t565 = extract<55:48>(v14268)
  t566 = extract<47:40>(v14268)
  t567 = extract<39:32>(v14268)
  t568 = extract<31:24>(v14268)
  t569 = extract<23:16>(v14268)
  t570 = extract<15:8>(v14268)
  t571 = extract<63:56>(v14329)
  t572 = extract<55:48>(v14329)
  t573 = extract<47:40>(v14329)
  t574 = extract<39:32>(v14329)
  t575 = extract<31:24>(v14329)
  t576 = extract<23:16>(v14329)
  t577 = extract<15:8>(v14329)
  t578 = extract<7:0>(v9729)
  t579 = extract<63:56>(v21626)
  t580 = extract<55:48>(v21626)
  t581 = extract<47:40>(v21626)
  t582 = extract<39:32>(v21626)
  t583 = extract<31:24>(v21626)
  t584 = extract<23:16>(v21626)
  t585 = extract<15:8>(v21626)
  t586 = extract<63:56>(v21665)
  t587 = extract<55:48>(v21665)
  t588 = extract<47:40>(v21665)
  t589 = extract<39:32>(v21665)
  t590 = extract<31:24>(v21665)
  t591 = extract<23:16>(v21665)
  t592 = extract<15:8>(v21665)
  t593 = extract<63:56>(v21678)
  t594 = extract<55:48>(v21678)
  t595 = extract<47:40>(v21678)
  t596 = extract<39:32>(v21678)
  t597 = extract<31:24>(v21678)
  t598 = extract<23:16>(v21678)
  t599 = extract<15:8>(v21678)
  t600 = extract<63:56>(v21691)
  t601 = extract<55:48>(v21691)
  t602 = extract<47:40>(v21691)
  t603 = extract<39:32>(v21691)
  t604 = extract<31:24>(v21691)
  t605 = extract<23:16>(v21691)
  t606 = extract<15:8>(v21691)
  t607 = extract<63:56>(v21704)
  t608 = extract<55:48>(v21704)
  t609 = extract<47:40>(v21704)
  t610 = extract<39:32>(v21704)
  t611 = extract<31:24>(v21704)
  t612 = extract<23:16>(v21704)
  t613 = extract<15:8>(v21704)
  t614 = extract<63:56>(v21717)
  t615 = extract<55:48>(v21717)
  t616 = extract<47:40>(v21717)
  t617 = extract<39:32>(v21717)
  t618 = extract<31:24>(v21717)
  t619 = extract<23:16>(v21717)
  t620 = extract<15:8>(v21717)
  t621 = extract<63:56>(v21730)
  t622 = extract<55:48>(v21730)
  t623 = extract<47:40>(v21730)
  t624 = extract<39:32>(v21730)
  t625 = extract<31:24>(v21730)
  t626 = extract<23:16>(v21730)
  t627 = extract<15:8>(v21730)
  t628 = extract<63:56>(v22279)
  t629 = extract<55:48>(v22279)
  t630 = extract<47:40>(v22279)
  t631 = extract<39:32>(v22279)
  t632 = extract<31:24>(v22279)
  t633 = extract<23:16>(v22279)
  t634 = extract<15:8>(v22279)
  t635 = extract<63:56>(v22306)
  t636 = extract<55:48>(v22306)
  t637 = extract<47:40>(v22306)
  t638 = extract<39:32>(v22306)
  t639 = extract<31:24>(v22306)
  t640 = extract<23:16>(v22306)
  t641 = extract<15:8>(v22306)
  t642 = extract<31:0>(v22321)
  t643 = (v22327 & 0xffffff)
  t644 = extract<31:24>(v22330)
  t645 = extract<23:16>(v22330)
  t646 = extract<15:8>(v22330)
  t647 = extract<31:0>((0x4 + v22321))
  t648 = (v22347 & 0xffffff)
  t649 = extract<31:0>(v22362)
  t650 = (v22369 & 0xffffff)
  t651 = extract<31:24>(v22372)
  t652 = extract<23:16>(v22372)
  t653 = extract<15:8>(v22372)
  t654 = (v22350 - v22330)
  t655 = (v22397 + zext<?>(v22391))
  t656 = (v22400 & 0xffffff)
  t657 = extract<63:56>(v22360)
  t658 = extract<55:48>(v22360)
  t659 = extract<47:40>(v22360)
  t660 = extract<39:32>(v22360)
  t661 = extract<31:24>(v22360)
  t662 = extract<23:16>(v22360)
  t663 = extract<15:8>(v22360)
  t664 = extract<63:56>(v22448)
  t665 = extract<55:48>(v22448)
  t666 = extract<47:40>(v22448)
  t667 = extract<39:32>(v22448)
  t668 = extract<31:24>(v22448)
  t669 = extract<23:16>(v22448)
  t670 = extract<15:8>(v22448)
  t671 = (v22411 - v22372)
  t672 = (extract<15:0>(v22448) + zext<?>(v22468))
  t673 = zext<?>(v22484)
  t674 = extract<63:56>(v22513)
  t675 = extract<55:48>(v22513)
  t676 = extract<47:40>(v22513)
  t677 = extract<39:32>(v22513)
  t678 = extract<31:24>(v22513)
  t679 = extract<23:16>(v22513)
  t680 = extract<15:8>(v22513)
  t681 = extract<31:0>(v22435)
  t682 = -(v22561)
  t683 = (v22564 & 0xffffff)
  t684 = extract<31:0>(v22482)
  t685 = extract<63:56>(v22482)
  t686 = extract<55:48>(v22482)
  t687 = extract<47:40>(v22482)
  t688 = extract<39:32>(v22482)
  t689 = extract<31:24>(v22482)
  t690 = extract<23:16>(v22482)
  t691 = extract<15:8>(v22482)
  t692 = (v22592 - extract<31:0>(v22435))
  t693 = (v22606 & 0xffffff)
  t694 = (v22582 - v22617)
  t695 = (extract<31:0>(v22554) + extract<31:0>(v22642))
  t696 = (v22644 - extract<31:0>(v22362))
  t697 = (v22655 - extract<31:0>(v22590))
  t698 = (v22664 & 0xffffff)
  t699 = extract<31:0>((v22362 + v22590))
  t700 = -(v22683)
  t701 = (v22686 & 0xffffff)
  t702 = (v22695 - v22675)
  t703 = (v22644 & 0xffffff)
  t704 = (extract<31:0>(v22734) & extract<31:0>(v22642))
  t705 = (v22736 | extract<31:0>(v22718))
  t706 = (extract<31:0>(v22775) & extract<31:0>(v22590))
  t707 = (v22777 | extract<31:0>(v22773))
  t708 = (v22744 + extract<31:0>(v22534))
  t709 = (v22785 + extract<31:0>(v22802))
  t710 = (v22793 - v22804)
  t711 = (v22606 + 0xfffffff8)
  t712 = (v22822 & 0xffffff)
  t713 = (v22617 - v22833)
  t714 = extract<31:0>((v22856 + v22665))
  t715 = (v22858 - 0x1)
  t716 = (v22861 & 0xffffff)
  t717 = (v22675 - v22869)
  t718 = ((((~(v22850) & ~(v22854)) == 1) ? 0x1 : 0x0) | (((~(v22879) & ~(v22883)) == 1) ? 0x1 : 0x0))
  t719 = zext<?>(v22894)
  t720 = extract<31:0>((v22896 + v22814))
  t721 = (v22898 - 0x1)
  t722 = (v22901 & 0xffff)
  t723 = (v22911 >> 0xf)
  t724 = extract<31:0>((0x8 + v22936))
  t725 = (v22938 & 0xffffff)
  t726 = extract<63:56>(v22942)
  t727 = extract<55:48>(v22942)
  t728 = extract<47:40>(v22942)
  t729 = extract<39:32>(v22942)
  t730 = extract<31:24>(v22941)
  t731 = extract<23:16>(v22941)
  t732 = extract<15:8>(v22941)
  t733 = (v22941 - 0x8)
  t734 = extract<31:0>((v22975 + v22362))
  t735 = extract<63:56>(v22978)
  t736 = extract<55:48>(v22978)
  t737 = extract<47:40>(v22978)
  t738 = extract<39:32>(v22978)
  t739 = extract<31:24>((v22975 + v22362))
  t740 = extract<23:16>((v22975 + v22362))
  t741 = extract<15:8>((v22975 + v22362))
  t742 = (v22977 & 0xffffff)
  t743 = (extract<31:0>(v23005) & extract<31:0>(v22975))
  t744 = (v23007 + extract<31:0>(v22802))
  t745 = extract<63:56>(v23016)
  t746 = extract<55:48>(v23016)
  t747 = extract<47:40>(v23016)
  t748 = extract<39:32>(v23016)
  t749 = extract<31:24>(v23015)
  t750 = extract<23:16>(v23015)
  t751 = extract<15:8>(v23015)
  t752 = (v23015 & 0xffff)
  t753 = (v23037 >> 0xf)
  t754 = extract<31:0>(v22929)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801de71f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1811d2f1f: mov rbp, rsp
    rbp = v2770;

    // 0x1811d2f29: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x1811d2f31: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1811d2f58: mov r9, rdx
    r9 = v2822;

    // 0x1811d2f5b: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x1811d2f6d: mov rcx, rdx
    rcx = v2830;

    // 0x1811d2f70: mov r14, rdx
    r14 = v2830;

    // 0x1811d2f83: imul rdx, r9
    rdx = v2852;

    // 0x1811d2f97: mov rsi, r10
    rsi = v2826;

    // 0x1811d2f9a: xor rsi, rdx
    rsi = v2880;

    // 0x1811d2fa1: mov rcx, rsi
    rcx = v2891;

    // 0x1811d2fa8: mov rdi, rsi
    rdi = v2891;

    // 0x1811d2fb5: mov r11, rdi
    r11 = v2920;

    // 0x1811d2fc2: mov r8, r10
    r8 = v2826;

    // 0x1811d2fc5: xor r8, rdi
    r8 = v2929;

    // 0x1811d2fcc: mov rcx, r8
    rcx = v2940;

    // 0x1811d2fd3: mov rsi, r8
    rsi = v2940;

    // 0x1811d2ff5: mov rdx, r10
    rdx = v2826;

    // 0x1811d2ffc: xor rdx, rdi
    rdx = v2991;

    // 0x1811d3003: mov rcx, rdx
    rcx = v3013;

    // 0x1811d300a: mov r8, rdx
    r8 = v3013;

    // 0x1811d3048: sete bl
    rbx = t1;

    // 0x1811d304b: and bl, r9b
    rbx = t1;

    // 0x1811d3058: mov rdi, r10
    rdi = v2826;

    // 0x1811d305b: xor rdi, rsi
    rdi = v3114;

    // 0x1811d3062: mov rcx, rdi
    rcx = v3125;

    // 0x1811d3069: mov r8, rdi
    r8 = v3125;

    // 0x1811d30a8: or rdx, rdi
    rdx = v3182;

    // 0x1811d30bc: imul rcx, rdx
    rcx = v3237;

    // 0x1811d30cc: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1811d30d7: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1811d30fb: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1811d3107: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1811d3113: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1811d311f: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1811d312e: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1811d313d: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1811d315b: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x1811d31a9: movdqu xmm0, xmmword ptr [rcx + rax]
    zmm0 = 0x0;

    // 0x1811d31bb: mov rcx, r14
    rcx = v2840;

    // 0x1811d31ce: imul rdx, r9
    rdx = v3484;

    // 0x1811d31fa: mov rcx, r14
    rcx = v2840;

    // 0x1811d3211: imul rdx, r9
    rdx = v3570;

    // 0x1811d3243: mov rcx, r14
    rcx = v2840;

    // 0x1811d3256: imul rdx, r9
    rdx = v3652;

    // 0x1811d326a: movdqu xmm1, xmmword ptr [rcx + rax]
    zmm1 = 0x0;

    // 0x1811d3274: mov rdx, rsi
    rdx = v3405;

    // 0x1811d3277: mov eax, edx
    rax = t2;

    // 0x1811d3279: and eax, edi
    rax = t3;

    // 0x1811d327b: lea r8d, [rsi + 0x10]
    r8 = t4;

    // 0x1811d327f: and r8d, edi
    r8 = t5;

    // 0x1811d3282: mov rcx, rsi
    rcx = v3405;

    // 0x1811d328c: shr rcx, 0x1b
    rcx = t6;

    // 0x1811d3290: mov edx, ecx
    rdx = t7;

    // 0x1811d3292: and edx, edi
    rdx = t8;

    // 0x1811d3297: adc ecx, 0
    rcx = t9;

    // 0x1811d329a: mov eax, ecx
    rax = t9;

    // 0x1811d329c: shl rcx, 0x1b
    rcx = t10;

    // 0x1811d32a0: or r8, rcx
    r8 = t11;

    // 0x1811d32a3: and eax, edi
    rax = t12;

    // 0x1811d32a5: mov rcx, rsi
    rcx = v3405;

    // 0x1811d32a8: shr rcx, 0x36
    rcx = t13;

    // 0x1811d32ae: adc cx, 0
    rcx = t14;

    // 0x1811d32b2: movzx eax, cx
    rax = t15;

    // 0x1811d32b5: shl rax, 0x36
    rax = t16;

    // 0x1811d32c3: and r8, rcx
    r8 = t17;

    // 0x1811d32c6: or r8, rax
    r8 = t18;

    // 0x1811d32cd: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x1811d32d2: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x1811d32de: sub rax, r8
    rax = t19;

    // 0x1811d32ef: mov r8, rax
    r8 = v3870;

    // 0x1811d331f: mov r9, rsi
    r9 = v3921;

    // 0x1811d338b: mov rax, r8
    rax = v3874;

    // 0x1811d33b6: mov rcx, r8
    rcx = v4181;

    // 0x1811d33c4: mov r8, r9
    r8 = v3925;

    // 0x1811d33d2: mov r12, rax
    r12 = v4121;

    // 0x1811d33d9: mov r9, r15
    r9 = v3890;

    // 0x1811d342a: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3514;

    // 0x1811d34f3: mov rsi, r13
    rsi = v4569;

    // 0x1811d3509: mov rdi, rsi
    rdi = v4681;

    // 0x1811d350c: mov r12, rsi
    r12 = v4681;

    // 0x1811d350f: xor rdi, rax
    rdi = v4688;

    // 0x1811d3516: mov rcx, rdi
    rcx = v4701;

    // 0x1811d351d: mov rsi, rdi
    rsi = v4701;

    // 0x1811d3531: mov r9, r12
    r9 = v4692;

    // 0x1811d3534: xor r9, r8
    r9 = v4730;

    // 0x1811d353b: mov rcx, r9
    rcx = v4741;

    // 0x1811d3542: mov r13, r9
    r13 = v4741;

    // 0x1811d3578: mov rdi, r12
    rdi = v4692;

    // 0x1811d357b: xor rdi, rsi
    rdi = v4808;

    // 0x1811d3582: mov rcx, rdi
    rcx = v4830;

    // 0x1811d3589: mov r8, rdi
    r8 = v4830;

    // 0x1811d35bb: mov rdi, r12
    rdi = v4692;

    // 0x1811d35be: xor rdi, r9
    rdi = v4897;

    // 0x1811d35c5: mov rcx, rdi
    rcx = v4908;

    // 0x1811d35cc: mov r8, rdi
    r8 = v4908;

    // 0x1811d35d6: or rsi, rax
    rsi = v4801;

    // 0x1811d35f0: or rax, rsi
    rax = v4937;

    // 0x1811d35f7: mov r11, qword ptr [rbp - 0x150]
    r11 = v3903;

    // 0x1811d35fe: mov rax, r11
    rax = v4989;

    // 0x1811d3609: mov rbx, qword ptr [rbp - 0x158]
    rbx = v3925;

    // 0x1811d3610: mov rax, rbx
    rax = v5011;

    // 0x1811d361d: mov r10, qword ptr [rbp - 0x20]
    r10 = v3874;

    // 0x1811d3621: mov rcx, r10
    rcx = v5031;

    // 0x1811d362f: mov rdi, r15
    rdi = v3890;

    // 0x1811d3640: mov rcx, r11
    rcx = v4989;

    // 0x1811d364b: mov rcx, rbx
    rcx = v5011;

    // 0x1811d3652: mov r8, r10
    r8 = v5031;

    // 0x1811d3660: mov r8, r15
    r8 = v3890;

    // 0x1811d36ee: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3514;

    // 0x1811d3717: mov r9, rsi
    r9 = v5389;

    // 0x1811d37ca: mov rcx, rsi
    rcx = v5746;

    // 0x1811d37d1: or r13, rcx
    r13 = v5750;

    // 0x1811d3816: or r13, rax
    r13 = v5859;

    // 0x1811d3819: mov rcx, rbx
    rcx = v5011;

    // 0x1811d3820: mov rax, r15
    rax = v3890;

    // 0x1811d382c: mov rcx, rdx
    rcx = v5908;

    // 0x1811d382f: mov r8, rdx
    r8 = v5908;

    // 0x1811d3843: or r13, rcx
    r13 = v5914;

    // 0x1811d3846: mov r12, r11
    r12 = v4989;

    // 0x1811d3849: mov r14, r11
    r14 = v4989;

    // 0x1811d3850: mov rcx, r10
    rcx = v5031;

    // 0x1811d385b: mov rsi, r11
    rsi = v4989;

    // 0x1811d3863: mov rdx, r11
    rdx = v4989;

    // 0x1811d386a: mov rdi, r15
    rdi = v3890;

    // 0x1811d3871: mov r11, r10
    r11 = v5031;

    // 0x1811d38b3: or r13, rax
    r13 = v6081;

    // 0x1811d38b6: mov rdi, r12
    rdi = v5937;

    // 0x1811d38bd: mov rax, r10
    rax = v5031;

    // 0x1811d38cd: mov rdi, r9
    rdi = v6132;

    // 0x1811d38e1: or r13, rdi
    r13 = v6136;

    // 0x1811d38ec: mov rdi, r12
    rdi = v5937;

    // 0x1811d38f3: mov r8, r10
    r8 = v5031;

    // 0x1811d3931: or r13, rax
    r13 = v6270;

    // 0x1811d393e: mov rsi, r8
    rsi = v6303;

    // 0x1811d3952: or r13, rsi
    r13 = v6307;

    // 0x1811d3991: or r13, rax
    r13 = v6423;

    // 0x1811d399e: mov rdx, r13
    rdx = v6439;

    // 0x1811d39a1: xor rdx, rax
    rdx = v6446;

    // 0x1811d39a8: mov rcx, rdx
    rcx = v6457;

    // 0x1811d39af: mov rsi, rdx
    rsi = v6457;

    // 0x1811d39c0: mov rdi, rsi
    rdi = v6493;

    // 0x1811d39cd: mov rsi, r13
    rsi = v6439;

    // 0x1811d39d0: xor rsi, rdx
    rsi = v6499;

    // 0x1811d39d7: mov rcx, rsi
    rcx = v6510;

    // 0x1811d39de: mov rax, rsi
    rax = v6510;

    // 0x1811d39f2: mov r8, rdi
    r8 = v6497;

    // 0x1811d3a03: mov rsi, r13
    rsi = v6439;

    // 0x1811d3a06: xor rsi, rdx
    rsi = v6570;

    // 0x1811d3a0d: mov rcx, rsi
    rcx = v6581;

    // 0x1811d3a14: mov rdi, rsi
    rdi = v6581;

    // 0x1811d3a59: mov r8, rbx
    r8 = v5011;

    // 0x1811d3a9f: mov rdx, r8
    rdx = v6686;

    // 0x1811d3aa6: mov rsi, r15
    rsi = v3890;

    // 0x1811d3ace: mov rax, r8
    rax = v6686;

    // 0x1811d3ad5: mov rdx, r15
    rdx = v3890;

    // 0x1811d3b09: mov rax, r15
    rax = v3890;

    // 0x1811d3b10: mov rdx, r8
    rdx = v6686;

    // 0x1811d3b2c: mov rcx, r10
    rcx = v5031;

    // 0x1811d3b33: mov rdi, r12
    rdi = v5937;

    // 0x1811d3b43: mov r14, r15
    r14 = v3890;

    // 0x1811d3b4a: mov r11, r12
    r11 = v5937;

    // 0x1811d3b51: mov rax, r8
    rax = v6686;

    // 0x1811d3b8b: mov rax, qword ptr [rbp - 0x28]
    rax = v4993;

    // 0x1811d3b8f: mov r14, qword ptr [rbp - 0x170]
    r14 = v5035;

    // 0x1811d3bac: mov rax, r14
    rax = v7202;

    // 0x1811d3bc0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5087;

    // 0x1811d3bf1: mov rax, rcx
    rax = v7354;

    // 0x1811d3bf8: or r9, rax
    r9 = v7358;

    // 0x1811d3c3c: or r9, rax
    r9 = v7465;

    // 0x1811d3c50: mov rcx, rdx
    rcx = v7514;

    // 0x1811d3c53: mov rsi, rdx
    rsi = v7514;

    // 0x1811d3c6e: or r9, rcx
    r9 = v7531;

    // 0x1811d3cb3: or r9, rax
    r9 = v7649;

    // 0x1811d3cc0: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3514;

    // 0x1811d3cce: mov rcx, rdi
    rcx = v7702;

    // 0x1811d3ce2: or r9, rcx
    r9 = v7706;

    // 0x1811d3d27: or r9, rax
    r9 = v7833;

    // 0x1811d3d2a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3874;

    // 0x1811d3d36: mov rcx, rsi
    rcx = v7868;

    // 0x1811d3d4a: or r9, rcx
    r9 = v7872;

    // 0x1811d3d8f: or r9, rax
    r9 = v7997;

    // 0x1811d3d9c: mov rdx, r9
    rdx = v8004;

    // 0x1811d3d9f: xor rdx, rax
    rdx = v8011;

    // 0x1811d3da6: mov rcx, rdx
    rcx = v8022;

    // 0x1811d3dad: mov rsi, rdx
    rsi = v8022;

    // 0x1811d3dbe: mov rdi, rsi
    rdi = v8058;

    // 0x1811d3dcb: mov rsi, r9
    rsi = v8004;

    // 0x1811d3dce: xor rsi, rax
    rsi = v8064;

    // 0x1811d3dd5: mov rcx, rsi
    rcx = v8075;

    // 0x1811d3ddc: mov rdx, rsi
    rdx = v8075;

    // 0x1811d3df0: mov r8, rdi
    r8 = v8062;

    // 0x1811d3dfd: mov rdi, r9
    rdi = v8004;

    // 0x1811d3e00: xor rdi, rsi
    rdi = v8124;

    // 0x1811d3e07: mov rcx, rdi
    rcx = v8135;

    // 0x1811d3e0e: mov rbx, rdi
    rbx = v8135;

    // 0x1811d3e25: or rax, qword ptr [rbp - 0x38]
    rax = v4971;

    // 0x1811d3e4e: mov rdi, r9
    rdi = v8004;

    // 0x1811d3e51: xor rdi, rsi
    rdi = v8218;

    // 0x1811d3e58: mov rcx, rdi
    rcx = v8229;

    // 0x1811d3e5f: mov rbx, rdi
    rbx = v8229;

    // 0x1811d3e8a: mov rbx, r13
    rbx = v6439;

    // 0x1811d3e8d: xor rbx, rdi
    rbx = v8285;

    // 0x1811d3e94: mov rcx, rbx
    rcx = v8296;

    // 0x1811d3e9b: mov r14, rbx
    r14 = v8296;

    // 0x1811d3ea5: or rsi, rdx
    rsi = v8211;

    // 0x1811d3ea8: or rsi, rax
    rsi = v8173;

    // 0x1811d3ec3: mov rcx, qword ptr [rbp - 0x168]
    rcx = v6650;

    // 0x1811d3eca: or rcx, qword ptr [rbp - 0x80]
    rcx = v6612;

    // 0x1811d3ece: or rcx, rsi
    rcx = v8332;

    // 0x1811d3ed1: or rcx, rax
    rcx = v8359;

    // 0x1811d3edc: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3851;

    // 0x1811d3ee7: mov r11, rax
    r11 = v8391;

    // 0x1811d3ef5: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3827;

    // 0x1811d3ef9: sub rax, rcx
    rax = t20;

    // 0x1811d3efc: add rcx, rdx
    rcx = v8414;

    // 0x1811d3eff: sub rax, rdx
    rax = v8416;

    // 0x1811d3f02: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2824;

    // 0x1811d3f06: imul rax, rbx
    rax = v8432;

    // 0x1811d3f1f: mov r10, qword ptr [rbp - 0x60]
    r10 = v2794;

    // 0x1811d3f39: mov r8, rdi
    r8 = v8487;

    // 0x1811d3f6a: mov rdi, rsi
    rdi = v8549;

    // 0x1811d3f74: mov r12, qword ptr [rbp - 0x68]
    r12 = v2840;

    // 0x1811d3f78: mov rcx, r12
    rcx = v8564;

    // 0x1811d3f8b: or rdi, r8
    rdi = v8551;

    // 0x1811d3f92: imul rdx, rdi
    rdx = v8578;

    // 0x1811d3f96: mov r14, qword ptr [rbp - 0x88]
    r14 = v2792;

    // 0x1811d3fd2: mov rcx, rdx
    rcx = v8649;

    // 0x1811d3fe3: sub r12, r10
    r12 = v8667;

    // 0x1811d3fe9: mov r8, r12
    r8 = v8683;

    // 0x1811d3fec: imul r8, rbx
    r8 = v8691;

    // 0x1811d3ffa: mov rsi, rdi
    rsi = v8628;

    // 0x1811d400a: imul rbx, qword ptr [rbp - 0x70]
    rbx = t21;

    // 0x1811d4019: and rdx, rbx
    rdx = t22;

    // 0x1811d4020: lea rdx, [rdi + rbx]
    rdx = v8710;

    // 0x1811d4024: and rdx, r11
    rdx = t23;

    // 0x1811d402b: mov r11, rbx
    r11 = v8710;

    // 0x1811d402e: shr r11, 0x26
    r11 = t24;

    // 0x1811d4039: adc edi, r11d
    rdi = t25;

    // 0x1811d403c: shl rdi, 0x26
    rdi = t26;

    // 0x1811d4040: add rdi, rdx
    rdi = t27;

    // 0x1811d4049: add rdi, rcx
    rdi = t28;

    // 0x1811d404c: sub rdi, r10
    rdi = v8818;

    // 0x1811d4052: add rax, r10
    rax = v8834;

    // 0x1811d405b: mov r10, qword ptr [rbp - 0x20]
    r10 = v8519;

    // 0x1811d4063: sub r12, rdi
    r12 = v8850;

    // 0x1811d4066: add rax, rdi
    rax = v8858;

    // 0x1811d4069: mov r11, qword ptr [rbp - 0x40]
    r11 = v8487;

    // 0x1811d4071: add rax, r12
    rax = v8880;

    // 0x1811d408c: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2794;

    // 0x1811d40a8: lea rdx, [rax + r15]
    rdx = v8910;

    // 0x1811d40ac: mov r8, qword ptr [rbp - 0x68]
    r8 = v2840;

    // 0x1811d40b6: imul r8, qword ptr [rbp - 0x58]
    r8 = v8951;

    // 0x1811d40f2: sub rcx, rsi
    rcx = v9019;

    // 0x1811d4105: add rax, r15
    rax = v9045;

    // 0x1811d410b: add rax, rsi
    rax = v9061;

    // 0x1811d4112: add rax, rdx
    rax = v9069;

    // 0x1811d4160: mov r10, rcx
    r10 = v9181;

    // 0x1811d4163: mov rcx, r15
    rcx = v9091;

    // 0x1811d4187: mov rsi, r15
    rsi = v9091;

    // 0x1811d41bb: or r10, rax
    r10 = v9336;

    // 0x1811d41c5: add rbx, r15
    rbx = v8710;

    // 0x1811d41d2: and rbx, rax
    rbx = t29;

    // 0x1811d41df: mov r14, qword ptr [rbp - 0x50]
    r14 = v8391;

    // 0x1811d41f5: mov rdx, rax
    rdx = v9405;

    // 0x1811d41fb: sub rdx, rcx
    rdx = v9409;

    // 0x1811d41fe: imul rdx, qword ptr [rbp - 0x58]
    rdx = v9417;

    // 0x1811d420a: mov rcx, r15
    rcx = v9091;

    // 0x1811d4215: adc ecx, dword ptr [rbp - 0x80]
    rcx = t30;

    // 0x1811d4218: shl rcx, 0x26
    rcx = t31;

    // 0x1811d421c: or rcx, rbx
    rcx = t32;

    // 0x1811d4226: sub rax, rcx
    rax = t33;

    // 0x1811d4229: imul rax, qword ptr [rbp - 0x38]
    rax = v9491;

    // 0x1811d423e: mov r10, rdi
    r10 = v8908;

    // 0x1811d424d: imul ecx, dword ptr [rbp - 0x90]
    rcx = t34;

    // 0x1811d4254: imul ecx, ecx, 0xf70d7b0d
    rcx = t35;

    // 0x1811d425a: lea r8d, [rax + rcx]
    r8 = t36;

    // 0x1811d425e: add r8d, 0xfe867d28
    r8 = t37;

    // 0x1811d4265: add eax, ecx
    rax = t38;

    // 0x1811d4267: add eax, r12d
    rax = t38;

    // 0x1811d426a: add eax, 0xfe867d28
    rax = t39;

    // 0x1811d4275: mov edx, eax
    rdx = t39;

    // 0x1811d4277: sub eax, ecx
    rax = t39;

    // 0x1811d4279: sub eax, ecx
    rax = t39;

    // 0x1811d4280: mov ebx, r8d
    rbx = t37;

    // 0x1811d428a: and ebx, esi
    rbx = t40;

    // 0x1811d428c: and edx, esi
    rdx = t41;

    // 0x1811d428e: and eax, esi
    rax = t42;

    // 0x1811d4294: mov esi, r8d
    rsi = t37;

    // 0x1811d4297: shr esi, 0x14
    rsi = t43;

    // 0x1811d42a5: adc si, r12w
    rsi = t44;

    // 0x1811d42a9: sub esi, ecx
    rsi = t45;

    // 0x1811d42ab: shl esi, 0x14
    rsi = t46;

    // 0x1811d42ae: or esi, eax
    rsi = t47;

    // 0x1811d42c0: xor r13, rax
    r13 = v9744;

    // 0x1811d42c7: mov rcx, r13
    rcx = v9753;

    // 0x1811d42ce: mov r8, r13
    r8 = v9753;

    // 0x1811d42e5: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4692;

    // 0x1811d42e9: xor rdi, rsi
    rdi = v9789;

    // 0x1811d42f0: mov rcx, rdi
    rcx = v9800;

    // 0x1811d42f7: mov rdx, rdi
    rdx = v9800;

    // 0x1811d4333: xor r9, rdi
    r9 = v9881;

    // 0x1811d433a: mov rcx, r9
    rcx = v9890;

    // 0x1811d4341: mov rsi, r9
    rsi = v9890;

    // 0x1811d4368: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2826;

    // 0x1811d436c: xor rdx, rax
    rdx = v9951;

    // 0x1811d4373: mov rcx, rdx
    rcx = v9962;

    // 0x1811d437a: mov rdi, rdx
    rdi = v9962;

    // 0x1811d4392: mov r10, r8
    r10 = v10001;

    // 0x1811d43b8: lea r14, [rcx + rax]
    r14 = v9991;

    // 0x1811d43bc: mov rsi, rax
    rsi = v10050;

    // 0x1811d43d3: imul rax, qword ptr [rbp - 0x198]
    rax = v10060;

    // 0x1811d43de: sub rdi, rsi
    rdi = v10083;

    // 0x1811d43e1: mov rbx, rsi
    rbx = v10056;

    // 0x1811d43ec: mov rdx, rdi
    rdx = v10091;

    // 0x1811d43fc: mov rdi, r15
    rdi = v9091;

    // 0x1811d43ff: xor rdi, r9
    rdi = v10133;

    // 0x1811d4406: mov rcx, rdi
    rcx = v10144;

    // 0x1811d440d: mov rsi, rdi
    rsi = v10144;

    // 0x1811d4431: mov r8, r15
    r8 = v9091;

    // 0x1811d4434: xor r8, rdi
    r8 = v10190;

    // 0x1811d443b: mov rcx, r8
    rcx = v10201;

    // 0x1811d4442: mov rdx, r8
    rdx = v10201;

    // 0x1811d4453: add r10, rbx
    r10 = v10009;

    // 0x1811d448b: mov rdi, r15
    rdi = v9091;

    // 0x1811d4495: xor rdi, rsi
    rdi = v10291;

    // 0x1811d449c: mov rcx, rdi
    rcx = v10313;

    // 0x1811d44a3: mov r8, rdi
    r8 = v10313;

    // 0x1811d44d4: mov rdi, r15
    rdi = v9091;

    // 0x1811d44d7: xor rdi, rsi
    rdi = v10376;

    // 0x1811d44de: mov rcx, rdi
    rcx = v10387;

    // 0x1811d44e5: mov r8, rdi
    r8 = v10387;

    // 0x1811d451b: imul r9, qword ptr [rbp - 0x70]
    r9 = t48;

    // 0x1811d452a: mov rdi, r9
    rdi = v10459;

    // 0x1811d452d: xor rdi, rdx
    rdi = t49;

    // 0x1811d4530: imul rdi, rdx
    rdi = t50;

    // 0x1811d4534: mov rcx, rdi
    rcx = v10474;

    // 0x1811d4537: shr rcx, 0x3c
    rcx = t51;

    // 0x1811d453b: mov rsi, rdi
    rsi = v10474;

    // 0x1811d453e: shr rsi, 0x20
    rsi = t52;

    // 0x1811d4542: shr rsi, cl
    rsi = t53;

    // 0x1811d4545: xor rsi, rdi
    rsi = t54;

    // 0x1811d4548: imul rsi, rdx
    rsi = t55;

    // 0x1811d4556: mov rdi, r9
    rdi = v10459;

    // 0x1811d4559: xor rdi, r8
    rdi = t56;

    // 0x1811d455c: imul rdi, r8
    rdi = t57;

    // 0x1811d4560: mov rcx, rdi
    rcx = v10525;

    // 0x1811d4563: shr rcx, 0x3c
    rcx = t58;

    // 0x1811d4567: mov rdx, rdi
    rdx = v10525;

    // 0x1811d456a: shr rdx, 0x20
    rdx = t59;

    // 0x1811d456e: shr rdx, cl
    rdx = t60;

    // 0x1811d4571: xor rdx, rdi
    rdx = t61;

    // 0x1811d457a: mov r10, qword ptr [rbp - 0x20]
    r10 = v8519;

    // 0x1811d4588: lea r12, [rax + r11]
    r12 = v10079;

    // 0x1811d45a5: imul rdx, r8
    rdx = t62;

    // 0x1811d45a9: xor rsi, rdx
    rsi = t63;

    // 0x1811d45bb: setne dil
    rdi = t64;

    // 0x1811d45d4: mov rdi, r9
    rdi = v10459;

    // 0x1811d45d7: xor rdi, rsi
    rdi = t65;

    // 0x1811d45da: imul rdi, rsi
    rdi = t66;

    // 0x1811d45de: mov rcx, rdi
    rcx = v10675;

    // 0x1811d45e1: shr rcx, 0x3c
    rcx = t67;

    // 0x1811d45e5: mov r14, rdi
    r14 = v10675;

    // 0x1811d45e8: shr r14, 0x20
    r14 = t68;

    // 0x1811d45ec: shr r14, cl
    r14 = t69;

    // 0x1811d45ef: xor r14, rdi
    r14 = t70;

    // 0x1811d45f2: imul r14, rsi
    r14 = t71;

    // 0x1811d45f6: xor r14, rdx
    r14 = t72;

    // 0x1811d4608: setne sil
    rsi = t73;

    // 0x1811d4610: sete r8b
    r8 = t74;

    // 0x1811d4622: mov rdi, r9
    rdi = v10459;

    // 0x1811d4625: xor rdi, rsi
    rdi = t75;

    // 0x1811d4628: imul rdi, rsi
    rdi = t76;

    // 0x1811d462c: mov rcx, rdi
    rcx = v10769;

    // 0x1811d462f: shr rcx, 0x3c
    rcx = t77;

    // 0x1811d4633: mov r13, rdi
    r13 = v10769;

    // 0x1811d4636: shr r13, 0x20
    r13 = t78;

    // 0x1811d463a: shr r13, cl
    r13 = t79;

    // 0x1811d463d: xor r13, rdi
    r13 = t80;

    // 0x1811d4640: imul r13, rsi
    r13 = t81;

    // 0x1811d4644: xor r13, rdx
    r13 = t82;

    // 0x1811d4656: setne sil
    rsi = t83;

    // 0x1811d4661: sete bl
    rbx = t84;

    // 0x1811d4671: mov rdi, r9
    rdi = v10459;

    // 0x1811d4674: xor rdi, rsi
    rdi = t85;

    // 0x1811d4677: imul rdi, rsi
    rdi = t86;

    // 0x1811d467b: mov rcx, rdi
    rcx = v10863;

    // 0x1811d467e: shr rcx, 0x3c
    rcx = t87;

    // 0x1811d4682: mov r13, rdi
    r13 = v10863;

    // 0x1811d4685: shr r13, 0x20
    r13 = t88;

    // 0x1811d4689: shr r13, cl
    r13 = t89;

    // 0x1811d468c: xor r13, rdi
    r13 = t90;

    // 0x1811d468f: imul r13, rsi
    r13 = t91;

    // 0x1811d4693: xor r13, rdx
    r13 = t92;

    // 0x1811d4696: sub r13, qword ptr [rbp - 0x18]
    r13 = t93;

    // 0x1811d469a: sub r13, qword ptr [rbp - 0x30]
    r13 = v10910;

    // 0x1811d469e: sub r13, rax
    r13 = t94;

    // 0x1811d46a1: sub r13, r11
    r13 = v10926;

    // 0x1811d46a4: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10604;

    // 0x1811d46a8: sub r13, rcx
    r13 = v10934;

    // 0x1811d46b5: add r14, r13
    r14 = t95;

    // 0x1811d46b8: and r8b, byte ptr [rbp - 0x38]
    r8 = t96;

    // 0x1811d46bc: and r8b, bl
    r8 = t97;

    // 0x1811d46bf: movzx eax, r8b
    rax = t98;

    // 0x1811d46d9: add r15, rax
    r15 = v10592;

    // 0x1811d46f3: mov rax, qword ptr [rbp - 0x78]
    rax = v2826;

    // 0x1811d46f7: mov r15, rax
    r15 = v11035;

    // 0x1811d46fa: xor r15, r10
    r15 = v11033;

    // 0x1811d4701: mov rcx, r15
    rcx = v11046;

    // 0x1811d4708: mov rsi, r15
    rsi = v11046;

    // 0x1811d471c: mov rdx, rax
    rdx = v11035;

    // 0x1811d471f: mov rbx, rax
    rbx = v11035;

    // 0x1811d4722: xor rdx, r13
    rdx = v11075;

    // 0x1811d4729: mov rcx, rdx
    rcx = v11088;

    // 0x1811d4730: mov rax, rdx
    rax = v11088;

    // 0x1811d4748: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2794;

    // 0x1811d474c: mov r13, qword ptr [rbp - 0x40]
    r13 = v8487;

    // 0x1811d4783: mov rax, rbx
    rax = v11079;

    // 0x1811d4786: xor rax, rdi
    rax = v11190;

    // 0x1811d478d: mov rcx, rax
    rcx = v11201;

    // 0x1811d4794: mov rdx, rax
    rdx = v11201;

    // 0x1811d47cc: mov rdx, rbx
    rdx = v11079;

    // 0x1811d47cf: mov rdi, rbx
    rdi = v11079;

    // 0x1811d47d2: xor rdx, r8
    rdx = v11276;

    // 0x1811d47d9: mov rcx, rdx
    rcx = v11289;

    // 0x1811d47e0: mov r10, rdx
    r10 = v11289;

    // 0x1811d481a: xor rdi, rdx
    rdi = v11371;

    // 0x1811d4821: mov rcx, rdi
    rcx = v11380;

    // 0x1811d4828: mov r10, rdi
    r10 = v11380;

    // 0x1811d4840: sub r10, qword ptr [rbp - 0x30]
    r10 = v11427;

    // 0x1811d484b: sub r10, qword ptr [rbp - 0x28]
    r10 = v11454;

    // 0x1811d484f: sub r10, r14
    r10 = v11462;

    // 0x1811d4852: sub r10, r11
    r10 = v11470;

    // 0x1811d4869: add r12, qword ptr [rbp - 0xf0]
    r12 = v11496;

    // 0x1811d4870: add r12, r11
    r12 = v11504;

    // 0x1811d488b: add rcx, rdx
    rcx = v11522;

    // 0x1811d489c: mov rsi, r9
    rsi = v10459;

    // 0x1811d489f: xor rsi, rax
    rsi = t99;

    // 0x1811d48a2: imul rsi, rax
    rsi = t100;

    // 0x1811d48a6: mov rcx, rsi
    rcx = v11573;

    // 0x1811d48a9: shr rcx, 0x3c
    rcx = t101;

    // 0x1811d48ad: mov rdx, rsi
    rdx = v11573;

    // 0x1811d48b0: shr rdx, 0x20
    rdx = t102;

    // 0x1811d48b4: shr rdx, cl
    rdx = t103;

    // 0x1811d48b7: xor rdx, rsi
    rdx = t104;

    // 0x1811d48c4: xor r9, rsi
    r9 = t105;

    // 0x1811d48c7: imul r9, rsi
    r9 = t106;

    // 0x1811d48cb: mov rcx, r9
    rcx = v11618;

    // 0x1811d48ce: shr rcx, 0x3c
    rcx = t107;

    // 0x1811d48d2: mov rdi, r9
    rdi = v11618;

    // 0x1811d48d5: shr rdi, 0x20
    rdi = t108;

    // 0x1811d48d9: shr rdi, cl
    rdi = t109;

    // 0x1811d48dc: imul rdx, rax
    rdx = t110;

    // 0x1811d48e0: xor rdi, r9
    rdi = t111;

    // 0x1811d48e3: imul rdi, rsi
    rdi = t112;

    // 0x1811d48e7: xor rdi, rdx
    rdi = t113;

    // 0x1811d48f8: xor rax, rdi
    rax = t114;

    // 0x1811d48fb: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3275;

    // 0x1811d4902: sub rcx, rax
    rcx = t115;

    // 0x1811d490f: add r11, rcx
    r11 = t116;

    // 0x1811d4912: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v10833;

    // 0x1811d4919: or rdx, qword ptr [rbp - 0x1f8]
    rdx = t117;

    // 0x1811d4920: mov rcx, r13
    rcx = v11532;

    // 0x1811d4923: mov r12, qword ptr [rbp - 0xa0]
    r12 = v11150;

    // 0x1811d492a: or rcx, r12
    rcx = v11720;

    // 0x1811d492d: or rcx, rdx
    rcx = v11711;

    // 0x1811d4930: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10739;

    // 0x1811d4934: or rdx, qword ptr [rbp - 0x200]
    rdx = t118;

    // 0x1811d493b: or rdx, rcx
    rdx = t119;

    // 0x1811d493e: mov r14, rdx
    r14 = v11745;

    // 0x1811d494f: add rsi, rax
    rsi = t120;

    // 0x1811d496e: mov rdi, rax
    rdi = v11792;

    // 0x1811d4971: mov rbx, rax
    rbx = v11792;

    // 0x1811d4974: xor rdi, rdx
    rdi = v11794;

    // 0x1811d497b: mov rcx, rdi
    rcx = v11807;

    // 0x1811d4982: mov rax, rdi
    rax = v11807;

    // 0x1811d4996: mov r9, rbx
    r9 = v11798;

    // 0x1811d4999: xor r9, r8
    r9 = v11836;

    // 0x1811d49a0: mov rcx, r9
    rcx = v11847;

    // 0x1811d49a7: mov r10, r9
    r10 = v11847;

    // 0x1811d49e0: mov r8, rbx
    r8 = v11798;

    // 0x1811d49e3: xor r8, rdx
    r8 = v11914;

    // 0x1811d49ea: mov rcx, r8
    rcx = v11936;

    // 0x1811d49f1: mov r9, r8
    r9 = v11936;

    // 0x1811d4a12: or rdx, rdi
    rdx = v11907;

    // 0x1811d4a15: mov rdi, rbx
    rdi = v11798;

    // 0x1811d4a22: xor rdi, r9
    rdi = v12001;

    // 0x1811d4a29: mov rcx, rdi
    rcx = v12010;

    // 0x1811d4a30: mov r8, rdi
    r8 = v12010;

    // 0x1811d4a51: imul r11, r14
    r11 = t121;

    // 0x1811d4a55: add r11, rsi
    r11 = t122;

    // 0x1811d4a5f: or rax, rdx
    rax = v11992;

    // 0x1811d4a81: mov r8, rcx
    r8 = v12115;

    // 0x1811d4a84: mov r9, rcx
    r9 = v12115;

    // 0x1811d4a87: xor r8, rdi
    r8 = v12117;

    // 0x1811d4a8e: mov rcx, r8
    rcx = v12130;

    // 0x1811d4a95: mov rdx, r8
    rdx = v12130;

    // 0x1811d4ab0: mov r8, r9
    r8 = v12121;

    // 0x1811d4ab3: mov r11, r9
    r11 = v12121;

    // 0x1811d4ab6: xor r8, rdi
    r8 = v12170;

    // 0x1811d4abd: mov rcx, r8
    rcx = v12183;

    // 0x1811d4ac4: mov r9, r8
    r9 = v12183;

    // 0x1811d4aef: mov r10, r11
    r10 = v12174;

    // 0x1811d4af9: xor r10, r9
    r10 = v12239;

    // 0x1811d4b00: mov rcx, r10
    rcx = v12261;

    // 0x1811d4b07: mov r8, r10
    r8 = v12261;

    // 0x1811d4b25: mov r10, r11
    r10 = v12174;

    // 0x1811d4b28: xor r10, r9
    r10 = v12308;

    // 0x1811d4b2f: mov rcx, r10
    rcx = v12319;

    // 0x1811d4b36: mov r11, r10
    r11 = v12319;

    // 0x1811d4b4d: or rcx, rdi
    rcx = v12232;

    // 0x1811d4b6b: or rdx, rcx
    rdx = v12357;

    // 0x1811d4b8e: mov rdx, rax
    rdx = v12449;

    // 0x1811d4b91: mov r9, rax
    r9 = v12449;

    // 0x1811d4b9e: xor rdx, rbx
    rdx = v12455;

    // 0x1811d4ba5: mov rcx, rdx
    rcx = v12464;

    // 0x1811d4bac: mov rax, rdx
    rax = v12464;

    // 0x1811d4bc0: mov r8, r9
    r8 = v12453;

    // 0x1811d4bc3: mov r10, r9
    r10 = v12453;

    // 0x1811d4bc6: xor r8, rdi
    r8 = v12493;

    // 0x1811d4bcd: mov rcx, r8
    rcx = v12506;

    // 0x1811d4bd4: mov r9, r8
    r9 = v12506;

    // 0x1811d4c06: mov r8, r10
    r8 = v12497;

    // 0x1811d4c10: xor r8, rdi
    r8 = v12573;

    // 0x1811d4c17: mov rcx, r8
    rcx = v12595;

    // 0x1811d4c1e: mov r9, r8
    r9 = v12595;

    // 0x1811d4c49: mov r9, r10
    r9 = v12497;

    // 0x1811d4c4c: xor r9, r8
    r9 = v12651;

    // 0x1811d4c53: mov rcx, r9
    rcx = v12662;

    // 0x1811d4c5a: mov r10, r9
    r10 = v12662;

    // 0x1811d4c64: or rdi, rdx
    rdi = v12566;

    // 0x1811d4c80: or rax, rdi
    rax = v12691;

    // 0x1811d4c94: mov rax, qword ptr [rbp - 0x218]
    rax = v7820;

    // 0x1811d4cb1: mov rdi, rax
    rdi = v12782;

    // 0x1811d4cb4: mov r10, rax
    r10 = v12782;

    // 0x1811d4cb7: xor rdi, rdx
    rdi = v12784;

    // 0x1811d4cbe: mov rcx, rdi
    rcx = v12797;

    // 0x1811d4cc5: mov rax, rdi
    rax = v12797;

    // 0x1811d4cdc: mov r9, r10
    r9 = v12788;

    // 0x1811d4cdf: xor r9, r8
    r9 = v12833;

    // 0x1811d4ce6: mov rcx, r9
    rcx = v12844;

    // 0x1811d4ced: mov rdi, r9
    rdi = v12844;

    // 0x1811d4d0f: mov r8, r10
    r8 = v12788;

    // 0x1811d4d19: xor r8, rdx
    r8 = v12895;

    // 0x1811d4d20: mov rcx, r8
    rcx = v12917;

    // 0x1811d4d27: mov r9, r8
    r9 = v12917;

    // 0x1811d4d55: or rdx, rcx
    rdx = v12948;

    // 0x1811d4d62: mov r8, r10
    r8 = v12788;

    // 0x1811d4d65: xor r8, rdi
    r8 = v12989;

    // 0x1811d4d6c: mov rcx, r8
    rcx = v13000;

    // 0x1811d4d73: mov r9, r8
    r9 = v13000;

    // 0x1811d4d96: or rax, rdx
    rax = v12982;

    // 0x1811d4dbb: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2794;

    // 0x1811d4deb: mov rax, r8
    rax = v13157;

    // 0x1811d4df1: mov rcx, rax
    rcx = v13168;

    // 0x1811d4e10: mov r10, qword ptr [rbp - 0x58]
    r10 = v2824;

    // 0x1811d4e14: mov rax, qword ptr [rbp - 0x40]
    rax = v8487;

    // 0x1811d4e2c: mov al, byte ptr [rbp - 2]
    rax = t84;

    // 0x1811d4e2f: and al, byte ptr [rbp - 3]
    rax = t123;

    // 0x1811d4e32: and al, byte ptr [rbp - 0x38]
    rax = t124;

    // 0x1811d4e35: mov r11d, eax
    r11 = t125;

    // 0x1811d4e43: movzx eax, r11b
    rax = t126;

    // 0x1811d4e47: mov r11, qword ptr [rbp - 0x20]
    r11 = v8519;

    // 0x1811d4e5b: mov r11, qword ptr [rbp - 0x188]
    r11 = v3201;

    // 0x1811d4e6e: mov r14, r10
    r14 = v13328;

    // 0x1811d4e8d: mov rax, r8
    rax = v13157;

    // 0x1811d4e99: add rax, qword ptr [rbp - 0xf8]
    rax = v13351;

    // 0x1811d4ea0: adc rdi, qword ptr [rbp - 0x100]
    rdi = v13364;

    // 0x1811d4eab: imul rdi, r14
    rdi = v13380;

    // 0x1811d4eaf: mul r14
    rax = v13372;

    // 0x1811d4eb2: add rdx, rdi
    rdx = v13399;

    // 0x1811d4ed4: mov r9, qword ptr [rbp - 0x108]
    r9 = v3314;

    // 0x1811d4edb: imul r8, r9
    r8 = t127;

    // 0x1811d4edf: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3182;

    // 0x1811d4ee6: imul rdx, r9
    rdx = v13458;

    // 0x1811d4ef4: mov rax, rdx
    rax = v13466;

    // 0x1811d4ef7: imul rax, rcx
    rax = t128;

    // 0x1811d4efb: add rax, r8
    rax = t129;

    // 0x1811d4efe: imul rdx, rdi
    rdx = t130;

    // 0x1811d4f0c: imul rdi, r9
    rdi = t131;

    // 0x1811d4f10: add rdi, rdx
    rdi = t132;

    // 0x1811d4f17: add rax, rdi
    rax = v13478;

    // 0x1811d4f1a: sub rdx, rdi
    rdx = v13486;

    // 0x1811d4f1d: mov rdi, r9
    rdi = v13458;

    // 0x1811d4f20: imul rdi, rcx
    rdi = t133;

    // 0x1811d4f27: imul rcx, r9
    rcx = t134;

    // 0x1811d4f2b: add rdi, rdx
    rdi = t135;

    // 0x1811d4f2e: add rcx, rdx
    rcx = t136;

    // 0x1811d4f31: add rsi, rcx
    rsi = t137;

    // 0x1811d4f34: add rcx, qword ptr [rbp - 0x208]
    rcx = v13549;

    // 0x1811d4f3b: mov r14, qword ptr [rbp - 0x98]
    r14 = v10572;

    // 0x1811d4f42: mov rdx, r14
    rdx = v13573;

    // 0x1811d4f49: sub rsi, rdx
    rsi = v13557;

    // 0x1811d4f4c: mov r8, qword ptr [rbp - 0x68]
    r8 = v10980;

    // 0x1811d4f54: sub rcx, rdx
    rcx = v13565;

    // 0x1811d4f57: add rdx, rsi
    rdx = v13591;

    // 0x1811d4f5a: sub rcx, rsi
    rcx = v13595;

    // 0x1811d4f5d: add rax, rdx
    rax = v13508;

    // 0x1811d4f60: sub rdi, rdx
    rdi = v13541;

    // 0x1811d4f67: add rax, rcx
    rax = v13619;

    // 0x1811d4f6a: sub rdi, rcx
    rdi = v13627;

    // 0x1811d4f71: add rdi, rax
    rdi = v13639;

    // 0x1811d4f85: imul rax, qword ptr [rbp - 0x210]
    rax = t138;

    // 0x1811d4f9a: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3327;

    // 0x1811d4fa1: sub rax, rsi
    rax = t139;

    // 0x1811d4fa8: add rsi, rax
    rsi = v13693;

    // 0x1811d4fab: mov r10, qword ptr [rbp - 0x88]
    r10 = v2792;

    // 0x1811d4fb2: mov rdx, r10
    rdx = v13715;

    // 0x1811d4fb5: sub rdx, rsi
    rdx = t140;

    // 0x1811d4fb8: add rdx, rcx
    rdx = t141;

    // 0x1811d4fbb: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2826;

    // 0x1811d4fbf: sub rdi, rsi
    rdi = t142;

    // 0x1811d4fc6: sub rdx, rdi
    rdx = v13727;

    // 0x1811d4fd3: add rcx, rdx
    rcx = t143;

    // 0x1811d4fd6: add rax, rdi
    rax = v13745;

    // 0x1811d4fd9: add rdi, rsi
    rdi = v13707;

    // 0x1811d4fe0: mov rbx, r12
    rbx = v11720;

    // 0x1811d4fe3: add rax, rcx
    rax = v13783;

    // 0x1811d4fe6: add rdi, rcx
    rdi = v13775;

    // 0x1811d4ff0: mov r12, r13
    r12 = v11532;

    // 0x1811d4ff3: add rdi, rax
    rdi = v13797;

    // 0x1811d4ffd: mov rdx, r11
    rdx = v13305;

    // 0x1811d5000: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3340;

    // 0x1811d5024: add rcx, rsi
    rcx = v13840;

    // 0x1811d5031: add rdx, rax
    rdx = v13866;

    // 0x1811d5038: sub rax, rdx
    rax = v13854;

    // 0x1811d503b: mov r9, rdx
    r9 = v13876;

    // 0x1811d503e: mov rdx, rax
    rdx = v13880;

    // 0x1811d5041: sub rdx, rsi
    rdx = t144;

    // 0x1811d5052: mov r15, qword ptr [rbp - 0x118]
    r15 = v3366;

    // 0x1811d5059: imul rdi, r15
    rdi = t145;

    // 0x1811d505d: add rdi, r10
    rdi = t146;

    // 0x1811d506a: xor r8, qword ptr [rbp - 0x18]
    r8 = t147;

    // 0x1811d506e: add r10, r8
    r10 = t148;

    // 0x1811d507b: add r10, r13
    r10 = t149;

    // 0x1811d507e: add r10, rdx
    r10 = t150;

    // 0x1811d5081: add rdx, qword ptr [rbp - 0x110]
    rdx = t151;

    // 0x1811d5088: add r9, rcx
    r9 = v13858;

    // 0x1811d508b: mov rcx, qword ptr [rbp - 0x68]
    rcx = v10980;

    // 0x1811d5093: sub rdx, r10
    rdx = v13953;

    // 0x1811d5096: sub rax, r10
    rax = v13880;

    // 0x1811d5099: add r9, r10
    r9 = v13961;

    // 0x1811d50a0: sub rax, rdx
    rax = v13983;

    // 0x1811d50a3: add r9, rdx
    r9 = v13991;

    // 0x1811d50aa: add r9, rax
    r9 = v14011;

    // 0x1811d50b4: mov r11, qword ptr [rbp - 0x1e0]
    r11 = v3219;

    // 0x1811d50bb: mov rdx, r11
    rdx = v14042;

    // 0x1811d50be: or rdx, rbx
    rdx = v14044;

    // 0x1811d50c1: mov r9, rbx
    r9 = v13787;

    // 0x1811d50c4: or rdx, r12
    rdx = v14046;

    // 0x1811d50c7: mov rbx, r12
    rbx = v13817;

    // 0x1811d50d1: or rdx, rcx
    rdx = v14055;

    // 0x1811d50d4: mov r12, rcx
    r12 = v13969;

    // 0x1811d50d7: mov rcx, r14
    rcx = v13573;

    // 0x1811d50da: or rdx, r14
    rdx = v14075;

    // 0x1811d50e7: imul rax, rdx
    rax = v14093;

    // 0x1811d50eb: mov r14, rdx
    r14 = v14086;

    // 0x1811d5102: imul rdx, qword ptr [rbp - 0x120]
    rdx = v3353;

    // 0x1811d511f: imul r10, r15
    r10 = t152;

    // 0x1811d5123: or rcx, r11
    rcx = v14042;

    // 0x1811d5126: imul rcx, r15
    rcx = v13904;

    // 0x1811d512a: mov rax, rcx
    rax = v14152;

    // 0x1811d512d: imul rax, rsi
    rax = t153;

    // 0x1811d5131: add rax, r10
    rax = t154;

    // 0x1811d5134: imul rcx, rdx
    rcx = t155;

    // 0x1811d5138: add rdi, r8
    rdi = t156;

    // 0x1811d513b: add rdi, r13
    rdi = t157;

    // 0x1811d513e: add rdi, rcx
    rdi = t158;

    // 0x1811d5145: add rax, rdi
    rax = v14162;

    // 0x1811d5148: sub rcx, rdi
    rcx = v14170;

    // 0x1811d514b: imul rsi, r15
    rsi = t159;

    // 0x1811d5159: imul rdx, r15
    rdx = t160;

    // 0x1811d515d: add rsi, rcx
    rsi = t161;

    // 0x1811d5160: add rdx, rcx
    rdx = t162;

    // 0x1811d5167: add rax, rsi
    rax = v14202;

    // 0x1811d516a: sub rdx, rsi
    rdx = v14236;

    // 0x1811d5171: add rdx, rax
    rdx = v14248;

    // 0x1811d5185: xor rax, qword ptr [rbp - 0x18]
    rax = t163;

    // 0x1811d5193: add rcx, rax
    rcx = t164;

    // 0x1811d5196: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3392;

    // 0x1811d519d: xor rcx, rdx
    rcx = t165;

    // 0x1811d51a0: mov rax, qword ptr [rbp - 0x190]
    rax = v3379;

    // 0x1811d51a7: sub rax, rcx
    rax = t166;

    // 0x1811d51aa: imul rax, qword ptr [rbp - 0x10]
    rax = t167;

    // 0x1811d51af: add rax, rcx
    rax = t168;

    // 0x1811d51c3: imul rax, r14
    rax = v14348;

    // 0x1811d51d4: imul rcx, rdx
    rcx = v14306;

    // 0x1811d51e9: mov r8, qword ptr [rbp - 0x48]
    r8 = v3514;

    // 0x1811d51fb: mov rax, r8
    rax = v14381;

    // 0x1811d5201: mov r10, rax
    r10 = v14391;

    // 0x1811d5204: mov rcx, rdx
    rcx = v14392;

    // 0x1811d5207: add rcx, rsi
    rcx = v14383;

    // 0x1811d5222: mov rax, r8
    rax = v14381;

    // 0x1811d5228: mov rsi, rax
    rsi = v14418;

    // 0x1811d522b: mov r11, rdx
    r11 = v14419;

    // 0x1811d522e: add r11, rdi
    r11 = v14410;

    // 0x1811d5231: add rsi, qword ptr [rbp - 0x130]
    rsi = v3420;

    // 0x1811d523f: mov rax, qword ptr [rbp - 0x58]
    rax = v13335;

    // 0x1811d524a: add rdx, r11
    rdx = v14453;

    // 0x1811d524d: add rax, r10
    rax = v14396;

    // 0x1811d5261: mov rax, qword ptr [rbp - 0x228]
    rax = v7984;

    // 0x1811d527e: mov rdi, rax
    rdi = v14525;

    // 0x1811d5281: xor rdi, rsi
    rdi = v14527;

    // 0x1811d5288: mov rcx, rdi
    rcx = v14538;

    // 0x1811d528f: mov rdx, rdi
    rdx = v14538;

    // 0x1811d52aa: mov rdi, rax
    rdi = v14525;

    // 0x1811d52ad: xor rdi, rsi
    rdi = v14578;

    // 0x1811d52b4: mov rcx, rdi
    rcx = v14589;

    // 0x1811d52bb: mov r8, rdi
    r8 = v14589;

    // 0x1811d52e6: mov r8, rax
    r8 = v14525;

    // 0x1811d52e9: xor r8, rdi
    r8 = v14645;

    // 0x1811d52f0: mov rcx, r8
    rcx = v14656;

    // 0x1811d52f7: mov r9, r8
    r9 = v14656;

    // 0x1811d5322: xor rax, r8
    rax = v14712;

    // 0x1811d5329: mov rcx, rax
    rcx = v14721;

    // 0x1811d5330: mov r9, rax
    r9 = v14721;

    // 0x1811d533a: or rdi, rsi
    rdi = v14638;

    // 0x1811d5356: or rax, rdi
    rax = v14750;

    // 0x1811d537d: mov rdi, rax
    rdi = v14826;

    // 0x1811d5380: xor rdi, rsi
    rdi = v14828;

    // 0x1811d5387: mov rcx, rdi
    rcx = v14839;

    // 0x1811d538e: mov rdx, rdi
    rdx = v14839;

    // 0x1811d53a9: mov rdi, rax
    rdi = v14826;

    // 0x1811d53ac: xor rdi, rsi
    rdi = v14879;

    // 0x1811d53b3: mov rcx, rdi
    rcx = v14890;

    // 0x1811d53ba: mov r8, rdi
    r8 = v14890;

    // 0x1811d53e5: mov r8, rax
    r8 = v14826;

    // 0x1811d53e8: xor r8, rdi
    r8 = v14946;

    // 0x1811d53ef: mov rcx, r8
    rcx = v14957;

    // 0x1811d53f6: mov r9, r8
    r9 = v14957;

    // 0x1811d5421: xor rax, r8
    rax = v15013;

    // 0x1811d5428: mov rcx, rax
    rcx = v15022;

    // 0x1811d542f: mov r9, rax
    r9 = v15022;

    // 0x1811d5439: or rdi, rsi
    rdi = v14939;

    // 0x1811d5455: or rax, rdi
    rax = v15051;

    // 0x1811d545b: mov r11, rcx
    r11 = v15099;

    // 0x1811d5462: mov rax, qword ptr [rbp - 0x248]
    rax = v5846;

    // 0x1811d547f: mov rdi, rax
    rdi = v15131;

    // 0x1811d5482: xor rdi, rsi
    rdi = v15133;

    // 0x1811d5489: mov rcx, rdi
    rcx = v15144;

    // 0x1811d5490: mov rdx, rdi
    rdx = v15144;

    // 0x1811d54ab: mov r8, rax
    r8 = v15131;

    // 0x1811d54ae: xor r8, rsi
    r8 = v15184;

    // 0x1811d54b5: mov rcx, r8
    rcx = v15195;

    // 0x1811d54bc: mov rdi, r8
    rdi = v15195;

    // 0x1811d54da: mov r9, rax
    r9 = v15131;

    // 0x1811d54dd: xor r9, r8
    r9 = v15242;

    // 0x1811d54e4: mov rcx, r9
    rcx = v15253;

    // 0x1811d54eb: mov rsi, r9
    rsi = v15253;

    // 0x1811d5516: xor rax, rdi
    rax = v15309;

    // 0x1811d551d: mov rcx, rax
    rcx = v15318;

    // 0x1811d5524: mov r8, rax
    r8 = v15318;

    // 0x1811d553b: or rcx, r10
    rcx = v15284;

    // 0x1811d555e: or rax, rcx
    rax = v15356;

    // 0x1811d5584: mov r9, rax
    r9 = v15443;

    // 0x1811d5587: xor r9, r8
    r9 = v15445;

    // 0x1811d558e: mov rcx, r9
    rcx = v15456;

    // 0x1811d5595: mov rsi, r9
    rsi = v15456;

    // 0x1811d55ba: mov r8, rax
    r8 = v15443;

    // 0x1811d55bd: xor r8, rdi
    r8 = v15505;

    // 0x1811d55c4: mov rcx, r8
    rcx = v15516;

    // 0x1811d55cb: mov r9, r8
    r9 = v15516;

    // 0x1811d55f6: mov r9, rax
    r9 = v15443;

    // 0x1811d55f9: xor r9, r8
    r9 = v15572;

    // 0x1811d5600: mov rcx, r9
    rcx = v15583;

    // 0x1811d5607: mov r10, r9
    r10 = v15583;

    // 0x1811d5632: xor rax, r9
    rax = v15639;

    // 0x1811d5639: mov rcx, rax
    rcx = v15648;

    // 0x1811d5640: mov r10, rax
    r10 = v15648;

    // 0x1811d564a: or r8, rdi
    r8 = v15565;

    // 0x1811d5666: or rax, r8
    rax = v15677;

    // 0x1811d566c: mov rdi, rcx
    rdi = v15725;

    // 0x1811d568f: mov r9, rsi
    r9 = v15757;

    // 0x1811d5692: xor r9, rax
    r9 = v15759;

    // 0x1811d5699: mov rcx, r9
    rcx = v15770;

    // 0x1811d56a0: mov r8, r9
    r8 = v15770;

    // 0x1811d56c1: mov r10, rsi
    r10 = v15757;

    // 0x1811d56c4: xor r10, rdx
    r10 = v15815;

    // 0x1811d56cb: mov rcx, r10
    rcx = v15826;

    // 0x1811d56d2: mov r9, r10
    r9 = v15826;

    // 0x1811d56f4: mov r11, rsi
    r11 = v15757;

    // 0x1811d56f7: xor r11, r10
    r11 = v15877;

    // 0x1811d56fe: mov rcx, r11
    rcx = v15888;

    // 0x1811d5705: mov rdx, r11
    rdx = v15888;

    // 0x1811d5730: xor rsi, r9
    rsi = v15944;

    // 0x1811d5737: mov rcx, rsi
    rcx = v15953;

    // 0x1811d573e: mov r10, rsi
    r10 = v15953;

    // 0x1811d5755: or rcx, rbx
    rcx = v15919;

    // 0x1811d576f: or rdx, rcx
    rdx = v15991;

    // 0x1811d5786: mov rcx, qword ptr [rbp - 0x258]
    rcx = v6257;

    // 0x1811d57a3: mov r8, rdx
    r8 = v16080;

    // 0x1811d57a6: xor r8, rdi
    r8 = v16082;

    // 0x1811d57ad: mov rcx, r8
    rcx = v16093;

    // 0x1811d57b4: mov rsi, r8
    rsi = v16093;

    // 0x1811d57c8: mov r10, rdx
    r10 = v16080;

    // 0x1811d57cb: xor r10, r9
    r10 = v16122;

    // 0x1811d57d2: mov rcx, r10
    rcx = v16133;

    // 0x1811d57d9: mov r11, r10
    r11 = v16133;

    // 0x1811d580b: mov r9, rdx
    r9 = v16080;

    // 0x1811d580e: xor r9, rdi
    r9 = v16200;

    // 0x1811d5815: mov rcx, r9
    rcx = v16211;

    // 0x1811d581c: mov r10, r9
    r10 = v16211;

    // 0x1811d583d: or rdi, r8
    rdi = v16193;

    // 0x1811d584a: xor rdx, r8
    rdx = v16274;

    // 0x1811d5851: mov rcx, rdx
    rcx = v16283;

    // 0x1811d5858: mov r9, rdx
    r9 = v16283;

    // 0x1811d587b: or rcx, rdi
    rcx = v16267;

    // 0x1811d5881: mov r14, rdx
    r14 = v16353;

    // 0x1811d588b: mov rcx, qword ptr [rbp - 0x238]
    rcx = v7452;

    // 0x1811d58a8: mov r8, rdx
    r8 = v16385;

    // 0x1811d58ab: xor r8, rdi
    r8 = v16387;

    // 0x1811d58b2: mov rcx, r8
    rcx = v16398;

    // 0x1811d58b9: mov rsi, r8
    rsi = v16398;

    // 0x1811d58ca: mov rdi, rdx
    rdi = v16385;

    // 0x1811d58d7: xor rdi, r9
    rdi = v16440;

    // 0x1811d58de: mov rcx, rdi
    rcx = v16449;

    // 0x1811d58e5: mov r8, rdi
    r8 = v16449;

    // 0x1811d5903: mov r10, rdx
    r10 = v16385;

    // 0x1811d5906: xor r10, r9
    r10 = v16496;

    // 0x1811d590d: mov rcx, r10
    rcx = v16507;

    // 0x1811d5914: mov rdi, r10
    rdi = v16507;

    // 0x1811d593f: xor rdx, r8
    rdx = v16563;

    // 0x1811d5946: mov rcx, rdx
    rcx = v16572;

    // 0x1811d594d: mov r9, rdx
    r9 = v16572;

    // 0x1811d5954: shr r9, cl
    r9 = v16587;

    // 0x1811d5964: or rcx, r11
    rcx = v16538;

    // 0x1811d5988: or rsi, rcx
    rsi = v16610;

    // 0x1811d5998: mov rcx, qword ptr [rbp - 0x270]
    rcx = v6410;

    // 0x1811d59b5: mov r9, rsi
    r9 = v16702;

    // 0x1811d59b8: xor r9, r8
    r9 = v16704;

    // 0x1811d59bf: mov rcx, r9
    rcx = v16715;

    // 0x1811d59c6: mov rdi, r9
    rdi = v16715;

    // 0x1811d59e1: mov r10, rsi
    r10 = v16702;

    // 0x1811d59e4: xor r10, r8
    r10 = v16755;

    // 0x1811d59eb: mov rcx, r10
    rcx = v16766;

    // 0x1811d59f2: mov r9, r10
    r9 = v16766;

    // 0x1811d5a10: mov r11, rsi
    r11 = v16702;

    // 0x1811d5a13: xor r11, r10
    r11 = v16813;

    // 0x1811d5a1a: mov rcx, r11
    rcx = v16824;

    // 0x1811d5a21: mov r8, r11
    r8 = v16824;

    // 0x1811d5a28: shr r8, cl
    r8 = v16839;

    // 0x1811d5a4c: xor rsi, r9
    rsi = v16880;

    // 0x1811d5a53: mov rcx, rsi
    rcx = v16889;

    // 0x1811d5a5a: mov r10, rsi
    r10 = v16889;

    // 0x1811d5a71: or rcx, rbx
    rcx = v16855;

    // 0x1811d5a93: or rsi, rcx
    rsi = v16927;

    // 0x1811d5ad1: mov r9, rsi
    r9 = v17039;

    // 0x1811d5ad4: xor r9, r8
    r9 = v17046;

    // 0x1811d5adb: mov rcx, r9
    rcx = v17057;

    // 0x1811d5ae2: mov rdi, r9
    rdi = v17057;

    // 0x1811d5afd: mov r10, rsi
    r10 = v17039;

    // 0x1811d5b00: xor r10, r8
    r10 = v17097;

    // 0x1811d5b07: mov rcx, r10
    rcx = v17108;

    // 0x1811d5b0e: mov r9, r10
    r9 = v17108;

    // 0x1811d5b2c: mov r11, rsi
    r11 = v17039;

    // 0x1811d5b2f: xor r11, r10
    r11 = v17155;

    // 0x1811d5b36: mov rcx, r11
    rcx = v17166;

    // 0x1811d5b3d: mov r8, r11
    r8 = v17166;

    // 0x1811d5b68: xor rsi, r9
    rsi = v17222;

    // 0x1811d5b6f: mov rcx, rsi
    rcx = v17231;

    // 0x1811d5b76: mov r10, rsi
    r10 = v17231;

    // 0x1811d5b8d: or rcx, r14
    rcx = v17197;

    // 0x1811d5bbc: add r14, qword ptr [rbp - 0xa8]
    r14 = v17328;

    // 0x1811d5bea: or rsi, rcx
    rsi = v17269;

    // 0x1811d5bf0: mov rbx, qword ptr [rbp - 0x268]
    rbx = v7514;

    // 0x1811d5c00: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7636;

    // 0x1811d5c28: mov rdi, rbx
    rdi = v17430;

    // 0x1811d5c2b: xor rdi, rsi
    rdi = v17437;

    // 0x1811d5c32: mov rcx, rdi
    rcx = v17448;

    // 0x1811d5c39: mov r8, rdi
    r8 = v17448;

    // 0x1811d5c54: mov r9, rbx
    r9 = v17430;

    // 0x1811d5c57: xor r9, rdi
    r9 = v17488;

    // 0x1811d5c5e: mov rcx, r9
    rcx = v17499;

    // 0x1811d5c65: mov rsi, r9
    rsi = v17499;

    // 0x1811d5c90: mov r9, rbx
    r9 = v17430;

    // 0x1811d5c93: xor r9, r8
    r9 = v17555;

    // 0x1811d5c9a: mov rcx, r9
    rcx = v17566;

    // 0x1811d5ca1: mov r10, r9
    r10 = v17566;

    // 0x1811d5ccc: xor rbx, r9
    rbx = v17622;

    // 0x1811d5cd3: mov rcx, rbx
    rcx = v17631;

    // 0x1811d5cda: mov r10, rbx
    r10 = v17631;

    // 0x1811d5ce4: or r8, rdi
    r8 = v17548;

    // 0x1811d5cfe: or rcx, r8
    rcx = v17660;

    // 0x1811d5d2c: mov rsi, rdi
    rsi = v17745;

    // 0x1811d5d2f: xor rsi, rax
    rsi = v15759;

    // 0x1811d5d36: mov rcx, rsi
    rcx = v17761;

    // 0x1811d5d3d: mov r8, rsi
    r8 = v17761;

    // 0x1811d5d54: mov r10, rdi
    r10 = v17745;

    // 0x1811d5d57: xor r10, r9
    r10 = v17797;

    // 0x1811d5d5e: mov rcx, r10
    rcx = v17808;

    // 0x1811d5d65: mov rsi, r10
    rsi = v17808;

    // 0x1811d5d87: mov rax, rdi
    rax = v17745;

    // 0x1811d5d8a: xor rax, r10
    rax = v17859;

    // 0x1811d5d91: mov rcx, rax
    rcx = v17870;

    // 0x1811d5d98: mov r9, rax
    r9 = v17870;

    // 0x1811d5dc6: or rax, rcx
    rax = v17901;

    // 0x1811d5dd3: xor rdi, r8
    rdi = v17942;

    // 0x1811d5dda: mov rcx, rdi
    rcx = v17951;

    // 0x1811d5de1: mov r9, rdi
    r9 = v17951;

    // 0x1811d5e06: or rcx, rax
    rcx = v17935;

    // 0x1811d5e0c: mov r11, qword ptr [rbp - 0x2a8]
    r11 = v4181;

    // 0x1811d5e31: mov rdi, r11
    rdi = v18056;

    // 0x1811d5e34: xor rdi, rsi
    rdi = v18063;

    // 0x1811d5e3b: mov rcx, rdi
    rcx = v18074;

    // 0x1811d5e42: mov rdx, rdi
    rdx = v18074;

    // 0x1811d5e49: shr rdx, cl
    rdx = v18089;

    // 0x1811d5e5d: mov r8, r11
    r8 = v18056;

    // 0x1811d5e60: xor r8, rsi
    r8 = v18114;

    // 0x1811d5e67: mov rcx, r8
    rcx = v18125;

    // 0x1811d5e6e: mov rdi, r8
    rdi = v18125;

    // 0x1811d5e8c: mov r9, r11
    r9 = v18056;

    // 0x1811d5e8f: xor r9, r8
    r9 = v18172;

    // 0x1811d5e96: mov rcx, r9
    rcx = v18183;

    // 0x1811d5e9d: mov rsi, r9
    rsi = v18183;

    // 0x1811d5ec8: xor r11, rdi
    r11 = v18239;

    // 0x1811d5ecf: mov rcx, r11
    rcx = v18248;

    // 0x1811d5ed6: mov r8, r11
    r8 = v18248;

    // 0x1811d5eed: or rcx, r10
    rcx = v18214;

    // 0x1811d5f0c: or rdx, rcx
    rdx = v18286;

    // 0x1811d5f1c: mov r11, qword ptr [rbp - 0x298]
    r11 = v5265;

    // 0x1811d5f23: mov rsi, r11
    rsi = v18345;

    // 0x1811d5f26: xor rsi, r8
    rsi = v18343;

    // 0x1811d5f2d: mov rcx, rsi
    rcx = v18356;

    // 0x1811d5f34: mov rdi, rsi
    rdi = v18356;

    // 0x1811d5f4b: mov r10, r11
    r10 = v18345;

    // 0x1811d5f4e: xor r10, r9
    r10 = v18392;

    // 0x1811d5f55: mov rcx, r10
    rcx = v18403;

    // 0x1811d5f5c: mov rsi, r10
    rsi = v18403;

    // 0x1811d5f7e: mov r9, r11
    r9 = v18345;

    // 0x1811d5f81: xor r9, r8
    r9 = v18454;

    // 0x1811d5f88: mov rcx, r9
    rcx = v18465;

    // 0x1811d5f8f: mov r10, r9
    r10 = v18465;

    // 0x1811d5fbd: or rdi, rcx
    rdi = v18496;

    // 0x1811d5fca: mov r10, r11
    r10 = v18345;

    // 0x1811d5fcd: xor r10, r8
    r10 = v18537;

    // 0x1811d5fd4: mov rcx, r10
    rcx = v18548;

    // 0x1811d5fdb: mov r9, r10
    r9 = v18548;

    // 0x1811d6004: or rcx, rdi
    rcx = v18530;

    // 0x1811d6027: mov r8, rsi
    r8 = v18651;

    // 0x1811d602a: xor r8, rdi
    r8 = v18653;

    // 0x1811d6031: mov rcx, r8
    rcx = v18664;

    // 0x1811d6038: mov rax, r8
    rax = v18664;

    // 0x1811d6053: mov r9, rsi
    r9 = v18651;

    // 0x1811d6056: xor r9, r8
    r9 = v18704;

    // 0x1811d605d: mov rcx, r9
    rcx = v18715;

    // 0x1811d6064: mov rdi, r9
    rdi = v18715;

    // 0x1811d606b: shr rdi, cl
    rdi = v18730;

    // 0x1811d608f: mov r9, rsi
    r9 = v18651;

    // 0x1811d6092: xor r9, r11
    r9 = v18771;

    // 0x1811d6099: mov rcx, r9
    rcx = v18782;

    // 0x1811d60a0: mov r15, r9
    r15 = v18782;

    // 0x1811d60cb: xor rsi, r9
    rsi = v18838;

    // 0x1811d60d2: mov rcx, rsi
    rcx = v18847;

    // 0x1811d60d9: mov r15, rsi
    r15 = v18847;

    // 0x1811d60e3: or r10, r8
    r10 = v18764;

    // 0x1811d610a: or rcx, r10
    rcx = v18876;

    // 0x1811d612d: mov r9, rdx
    r9 = v18959;

    // 0x1811d6130: xor r9, r8
    r9 = v18961;

    // 0x1811d6137: mov rcx, r9
    rcx = v18972;

    // 0x1811d613e: mov rsi, r9
    rsi = v18972;

    // 0x1811d6155: mov r15, rdx
    r15 = v18959;

    // 0x1811d6158: xor r15, r10
    r15 = v19008;

    // 0x1811d615f: mov rcx, r15
    rcx = v19019;

    // 0x1811d6166: mov r9, r15
    r9 = v19019;

    // 0x1811d6188: mov r15, rdx
    r15 = v18959;

    // 0x1811d618b: xor r15, r10
    r15 = v19070;

    // 0x1811d6192: mov rcx, r15
    rcx = v19081;

    // 0x1811d6199: mov r8, r15
    r8 = v19081;

    // 0x1811d61ba: xor rdx, r11
    rdx = v18771;

    // 0x1811d61c1: mov rcx, rdx
    rcx = v19144;

    // 0x1811d61c8: mov r9, rdx
    r9 = v19144;

    // 0x1811d61df: or rcx, rax
    rcx = v19112;

    // 0x1811d6205: or rdx, rcx
    rdx = v19182;

    // 0x1811d620c: mov rcx, qword ptr [rbp - 0x178]
    rcx = v6068;

    // 0x1811d6229: mov r8, rdi
    r8 = v19265;

    // 0x1811d622c: xor r8, rsi
    r8 = v19267;

    // 0x1811d6233: mov rcx, r8
    rcx = v19278;

    // 0x1811d623a: mov rdx, r8
    rdx = v19278;

    // 0x1811d6244: mov rcx, qword ptr [rbp - 0x290]
    rcx = v9343;

    // 0x1811d624b: mov r9, qword ptr [rbp - 0x288]
    r9 = v9390;

    // 0x1811d6252: add rcx, r9
    rcx = v19307;

    // 0x1811d6255: mov r9, qword ptr [rbp - 0xa8]
    r9 = v8446;

    // 0x1811d625c: mov r10, qword ptr [rbp - 0x280]
    r10 = v9425;

    // 0x1811d6278: mov r10, rdi
    r10 = v19265;

    // 0x1811d627b: xor r10, rsi
    r10 = v19338;

    // 0x1811d6282: mov rcx, r10
    rcx = v19349;

    // 0x1811d6289: mov r8, r10
    r8 = v19349;

    // 0x1811d62a7: mov r11, rdi
    r11 = v19265;

    // 0x1811d62aa: xor r11, r10
    r11 = v19396;

    // 0x1811d62b1: mov rcx, r11
    rcx = v19407;

    // 0x1811d62b8: mov rsi, r11
    rsi = v19407;

    // 0x1811d62e3: xor rdi, r8
    rdi = v19463;

    // 0x1811d62ea: mov rcx, rdi
    rcx = v19472;

    // 0x1811d62f1: mov r10, rdi
    r10 = v19472;

    // 0x1811d6308: or rcx, r15
    rcx = v19438;

    // 0x1811d632c: or rdx, rcx
    rdx = v19510;

    // 0x1811d6349: mov rcx, qword ptr [rbp - 0x60]
    rcx = v15099;

    // 0x1811d6350: mov rdx, qword ptr [rbp - 0x10]
    rdx = v15413;

    // 0x1811d6359: mov rcx, qword ptr [rbp - 0x20]
    rcx = v15725;

    // 0x1811d6362: mov rdx, qword ptr [rbp - 0x40]
    rdx = v16034;

    // 0x1811d636b: mov rcx, qword ptr [rbp - 0x90]
    rcx = v16353;

    // 0x1811d63a1: mov rax, qword ptr [rbp - 0x48]
    rax = v17345;

    // 0x1811d63ad: add rax, qword ptr [rbp - 0x78]
    rax = v19737;

    // 0x1811d63b1: mov rdx, qword ptr [rbp - 0x148]
    rdx = v17362;

    // 0x1811d63b8: add rdx, rcx
    rdx = v19759;

    // 0x1811d63bb: sub rax, rcx
    rax = v19751;

    // 0x1811d63be: imul rax, qword ptr [rbp - 0xe0]
    rax = v19769;

    // 0x1811d63e8: mov r9, qword ptr [rbp - 0x2a0]
    r9 = v6870;

    // 0x1811d63ef: mov rdi, r9
    rdi = v19811;

    // 0x1811d63f2: xor rdi, rdx
    rdi = v19809;

    // 0x1811d63f9: mov rcx, rdi
    rcx = v19822;

    // 0x1811d6400: mov rax, rdi
    rax = v19822;

    // 0x1811d6414: mov r10, r9
    r10 = v19811;

    // 0x1811d6417: xor r10, r8
    r10 = v19851;

    // 0x1811d641e: mov rcx, r10
    rcx = v19862;

    // 0x1811d6425: mov rsi, r10
    rsi = v19862;

    // 0x1811d6440: mov rdx, r9
    rdx = v19811;

    // 0x1811d644d: xor rdx, r8
    rdx = v19922;

    // 0x1811d6454: mov rcx, rdx
    rcx = v19931;

    // 0x1811d645b: mov rdi, rdx
    rdi = v19931;

    // 0x1811d6489: or rdx, rcx
    rdx = v19962;

    // 0x1811d6496: mov rdi, r9
    rdi = v19811;

    // 0x1811d6499: xor rdi, rsi
    rdi = v20003;

    // 0x1811d64a0: mov rcx, rdi
    rcx = v20014;

    // 0x1811d64a3: mov r8, rdi
    r8 = v20014;

    // 0x1811d64d2: mov rcx, r11
    rcx = v19802;

    // 0x1811d64dc: or rax, rdx
    rax = v19996;

    // 0x1811d64e2: mov rax, qword ptr [rbp - 0xb8]
    rax = v7636;

    // 0x1811d6500: mov rdi, r9
    rdi = v20118;

    // 0x1811d6503: xor rdi, rsi
    rdi = v20120;

    // 0x1811d650a: mov rcx, rdi
    rcx = v20131;

    // 0x1811d6511: mov r8, rdi
    r8 = v20131;

    // 0x1811d651b: mov rax, qword ptr [rbp - 0x160]
    rax = v9473;

    // 0x1811d6522: mov rcx, qword ptr [rbp - 0x158]
    rcx = v9499;

    // 0x1811d6529: mov edx, dword ptr [rbp - 0x150]
    rdx = t47;

    // 0x1811d6543: mov rsi, r9
    rsi = v20118;

    // 0x1811d6546: xor rsi, rdi
    rsi = v20184;

    // 0x1811d654d: mov rcx, rsi
    rcx = v20195;

    // 0x1811d6554: mov rax, rsi
    rax = v20195;

    // 0x1811d657f: mov rdx, r9
    rdx = v20118;

    // 0x1811d6582: xor rdx, rsi
    rdx = v20251;

    // 0x1811d6589: mov rcx, rdx
    rcx = v20262;

    // 0x1811d6590: mov r8, rdx
    r8 = v20262;

    // 0x1811d65bb: xor r9, rsi
    r9 = v20318;

    // 0x1811d65c2: mov rcx, r9
    rcx = v20327;

    // 0x1811d65c9: mov r8, r9
    r8 = v20327;

    // 0x1811d65d3: or rdx, rdi
    rdx = v20244;

    // 0x1811d65f1: or rax, rdx
    rax = v20356;

    // 0x1811d6605: mov r10, qword ptr [rbp - 0x2b0]
    r10 = v4323;

    // 0x1811d660c: mov rdx, r10
    rdx = v20423;

    // 0x1811d660f: xor rdx, rax
    rdx = v20421;

    // 0x1811d6616: mov rcx, rdx
    rcx = v20434;

    // 0x1811d661d: mov rdi, rdx
    rdi = v20434;

    // 0x1811d663f: mov rsi, r10
    rsi = v20423;

    // 0x1811d6642: xor rsi, rdx
    rsi = v20484;

    // 0x1811d6649: mov rcx, rsi
    rcx = v20495;

    // 0x1811d6650: mov rax, rsi
    rax = v20495;

    // 0x1811d667b: mov rdi, r10
    rdi = v20423;

    // 0x1811d667e: xor rdi, rsi
    rdi = v20551;

    // 0x1811d6685: mov rcx, rdi
    rcx = v20562;

    // 0x1811d668c: mov r9, rdi
    r9 = v20562;

    // 0x1811d66b7: mov r9, r10
    r9 = v20423;

    // 0x1811d66ba: xor r9, rdi
    r9 = v20618;

    // 0x1811d66c1: mov rcx, r9
    rcx = v20629;

    // 0x1811d66c4: mov r10, r9
    r10 = v20629;

    // 0x1811d66d2: or rsi, rdx
    rsi = v20544;

    // 0x1811d66ee: or rcx, rsi
    rcx = v20658;

    // 0x1811d670e: mov rsi, rdi
    rsi = v20734;

    // 0x1811d671b: xor rsi, r9
    rsi = v20738;

    // 0x1811d6722: mov rcx, rsi
    rcx = v20747;

    // 0x1811d6729: mov rdx, rsi
    rdx = v20747;

    // 0x1811d674a: mov r9, rdi
    r9 = v20734;

    // 0x1811d674d: xor r9, rax
    r9 = v20802;

    // 0x1811d6754: mov rcx, r9
    rcx = v20813;

    // 0x1811d675b: mov rsi, r9
    rsi = v20813;

    // 0x1811d6779: mov rbx, rdi
    rbx = v20734;

    // 0x1811d677c: xor rbx, r10
    rbx = v20860;

    // 0x1811d6783: mov rcx, rbx
    rcx = v20871;

    // 0x1811d678a: mov rax, rbx
    rax = v20871;

    // 0x1811d67b5: xor rdi, rdx
    rdi = v20927;

    // 0x1811d67bc: mov rcx, rdi
    rcx = v20936;

    // 0x1811d67c3: mov r10, rdi
    r10 = v20936;

    // 0x1811d67da: or rcx, r9
    rcx = v20902;

    // 0x1811d67f6: or rax, rcx
    rax = v20974;

    // 0x1811d681e: and r8, rax
    r8 = v21070;

    // 0x1811d6835: and r8, rax
    r8 = v21101;

    // 0x1811d684c: and r8, rax
    r8 = v21132;

    // 0x1811d6862: mov rcx, rbx
    rcx = v21165;

    // 0x1811d6881: mov rdx, qword ptr [rbp - 0x60]
    rdx = v15099;

    // 0x1811d6891: mov rdx, qword ptr [rbp - 0x10]
    rdx = v15413;

    // 0x1811d68a1: mov rdx, qword ptr [rbp - 0x20]
    rdx = v15725;

    // 0x1811d68bb: mov rdx, qword ptr [rbp - 0x40]
    rdx = v16034;

    // 0x1811d68d2: and rax, rdx
    rax = v21336;

    // 0x1811d68d5: mov rdx, qword ptr [rbp - 0x90]
    rdx = v16353;

    // 0x1811d68ef: and rax, rdx
    rax = v21369;

    // 0x1811d691b: and rbx, r14
    rbx = v21176;

    // 0x1811d692b: mov rcx, r10
    rcx = v21454;

    // 0x1811d6931: mov r8, rcx
    r8 = v21458;

    // 0x1811d6934: mov rdi, rcx
    rdi = v21458;

    // 0x1811d6953: and r8, r14
    r8 = v21404;

    // 0x1811d6961: and r9, r14
    r9 = v21404;

    // 0x1811d6980: mov r12, qword ptr [rbp - 0x2b8]
    r12 = v2673;

    // 0x1811d6987: mov r11, qword ptr [rbp - 0x28]
    r11 = v11543;

    // 0x1811d698f: mov rdx, qword ptr [rbp - 0x140]
    rdx = v12070;

    // 0x1811d699b: mov rdx, qword ptr [rbp - 0x100]
    rdx = v13435;

    // 0x1811d69a7: mov rdx, qword ptr [rbp - 0x38]
    rdx = v13416;

    // 0x1811d69b0: mov rdx, qword ptr [rbp - 0x108]
    rdx = v13659;

    // 0x1811d69bc: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v13819;

    // 0x1811d69c8: mov rdx, qword ptr [rbp - 0x110]
    rdx = v14023;

    // 0x1811d69d7: mov rdx, qword ptr [rbp - 0x120]
    rdx = v14122;

    // 0x1811d69e6: mov rdx, qword ptr [rbp - 0x118]
    rdx = v14268;

    // 0x1811d69f5: mov rdx, qword ptr [rbp - 0x190]
    rdx = v14329;

    // 0x1811d6a04: mov rdx, qword ptr [rbp - 0x128]
    rdx = v14364;

    // 0x1811d6a13: mov rdx, qword ptr [rbp - 0x130]
    rdx = v14489;

    // 0x1811d6a22: mov rdx, qword ptr [rbp - 0x138]
    rdx = v14470;

    // 0x1811d6a34: mov r8, qword ptr [rbp - 0x48]
    r8 = v19781;

    // 0x1811d6a67: mov rax, rcx
    rax = v21477;

    // 0x1811d6a6d: mov rsi, rax
    rsi = v21841;

    // 0x1811d6aa0: mov rax, rcx
    rax = v21477;

    // 0x1811d6ab0: add rax, qword ptr [rbp - 0x2c0]
    rax = v21884;

    // 0x1811d6ab7: adc rdi, qword ptr [rbp - 0x2c8]
    rdi = v21901;

    // 0x1811d6abe: mov rcx, qword ptr [rbp - 0x58]
    rcx = v13335;

    // 0x1811d6ac2: imul rdi, rcx
    rdi = v21917;

    // 0x1811d6ac6: mul rcx
    rax = v21909;

    // 0x1811d6ac9: add rdx, rdi
    rdx = v21927;

    // 0x1811d6aec: mov rdx, qword ptr [rbp - 0x168]
    rdx = v10054;

    // 0x1811d6af6: imul rcx, qword ptr [rbp - 0x198]
    rcx = v21986;

    // 0x1811d6afe: mov rsi, qword ptr [rbp - 0x80]
    rsi = v10091;

    // 0x1811d6b1a: add rax, rcx
    rax = v21994;

    // 0x1811d6b2d: mov rdi, qword ptr [rbp - 0x98]
    rdi = v10572;

    // 0x1811d6b38: mov rdx, qword ptr [rbp - 0x30]
    rdx = v11435;

    // 0x1811d6b3f: sub rdx, rcx
    rdx = v22056;

    // 0x1811d6b42: mov rsi, rdx
    rsi = v22064;

    // 0x1811d6b59: add rax, rcx
    rax = v22084;

    // 0x1811d6b69: mov r8, qword ptr [rbp - 0xf0]
    r8 = v13817;

    // 0x1811d6b74: add rcx, rdx
    rcx = v22102;

    // 0x1811d6b89: imul rcx, qword ptr [rbp - 0x1e0]
    rcx = v22135;

    // 0x1811d6ba2: sub rcx, rax
    rcx = v22137;

    // 0x1811d6bb7: sub rcx, rdx
    rcx = v22155;

    // 0x1811d6bcf: sub rcx, rsi
    rcx = v22177;

    // 0x1811d6be3: add rax, qword ptr [rbp - 0x2d0]
    rax = v3243;

    // 0x1811d6bea: add rax, rdx
    rax = v22221;

    // 0x1811d6bed: add rax, rsi
    rax = v22229;

    // 0x1811d6bf0: add rax, rdi
    rax = v22237;

    // 0x1811d6c0a: pop rbp
    rbp = v2057;

    // 0x1809100c5: mov rbp, rsp
    rbp = v22284;

    // 0x1809100c8: sub rsp, 0x1c8
    rsp = 0x7fff001fec68;

    // 0x1809100cf: mov rax, qword ptr [r12 + 0x80]
    rax = v21691;

    // 0x1809100e8: imul rcx, rax
    rcx = t169;

    // 0x1809100f1: mov eax, ecx
    rax = t170;

    // 0x1809100f3: and eax, esi
    rax = t171;

    // 0x1809100f5: mov edi, eax
    rdi = t171;

    // 0x1809100fa: lea r11d, [rcx + 4]
    r11 = t172;

    // 0x1809100fe: and r11d, esi
    r11 = t173;

    // 0x180910101: mov r14, rcx
    r14 = v22321;

    // 0x180910104: mov rdx, rcx
    rdx = v22321;

    // 0x180910107: shr r14, 0x18
    r14 = t174;

    // 0x18091010b: mov eax, r14d
    rax = t175;

    // 0x18091010e: and eax, esi
    rax = t176;

    // 0x180910110: mov ebx, eax
    rbx = t176;

    // 0x180910118: mov eax, r14d
    rax = t177;

    // 0x18091011b: adc eax, 0
    rax = t178;

    // 0x18091011e: mov ecx, eax
    rcx = t178;

    // 0x180910120: and ecx, esi
    rcx = t179;

    // 0x180910122: shl rax, 0x18
    rax = t180;

    // 0x180910126: or r11, rax
    r11 = t181;

    // 0x180910129: mov rax, rdx
    rax = v22360;

    // 0x18091012c: mov rdi, rdx
    rdi = v22360;

    // 0x180910133: shr rax, 0x30
    rax = t182;

    // 0x18091013d: adc ax, 0
    rax = t183;

    // 0x180910141: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v21704;

    // 0x180910149: movzx eax, ax
    rax = t184;

    // 0x18091014c: shl rax, 0x30
    rax = t185;

    // 0x18091015a: and r11, rdx
    r11 = t186;

    // 0x18091015d: or r11, rax
    r11 = t187;

    // 0x180910167: sub rax, r11
    rax = t188;

    // 0x18091016e: mov r10, rbx
    r10 = v22482;

    // 0x180910171: shr r10, 0x30
    r10 = t189;

    // 0x18091017c: mov r12, rbx
    r12 = v22482;

    // 0x18091017f: shr r12, 0x18
    r12 = t190;

    // 0x180910183: mov eax, edi
    rax = t191;

    // 0x180910185: neg eax
    rax = t192;

    // 0x18091018f: and eax, edx
    rax = t193;

    // 0x180910191: setne r15b
    r15 = t194;

    // 0x180910195: mov esi, ebx
    rsi = t195;

    // 0x18091019e: sub esi, edi
    rsi = t196;

    // 0x1809101a0: mov edi, esi
    rdi = t196;

    // 0x1809101a2: and edi, edx
    rdi = t197;

    // 0x1809101ae: seta r13b
    r13 = t198;

    // 0x1809101b2: add r12d, r13d
    r12 = t199;

    // 0x1809101b5: mov r9d, r12d
    r9 = t199;

    // 0x1809101b8: sub r9d, r14d
    r9 = t200;

    // 0x1809101bb: sub r9d, r15d
    r9 = t201;

    // 0x1809101be: mov r8d, r9d
    r8 = t201;

    // 0x1809101c1: and r8d, ecx
    r8 = t202;

    // 0x1809101c4: lea eax, [r14 + r15]
    rax = t203;

    // 0x1809101c8: neg eax
    rax = t204;

    // 0x1809101ca: and eax, ecx
    rax = t205;

    // 0x1809101d1: seta dl
    rdx = t206;

    // 0x1809101dd: sete cl
    rcx = t207;

    // 0x1809101e0: and ecx, r13d
    rcx = t208;

    // 0x1809101e3: or ecx, edx
    rcx = t209;

    // 0x1809101ec: setne dl
    rdx = t210;

    // 0x1809101ef: sete r12b
    r12 = t211;

    // 0x1809101f3: and r12d, r15d
    r12 = t212;

    // 0x1809101f6: or r12d, edx
    r12 = t213;

    // 0x1809101f9: add ecx, r10d
    rcx = t214;

    // 0x1809101fc: mov r15, qword ptr [rbp - 0x20]
    r15 = v22448;

    // 0x180910200: add r12d, r15d
    r12 = t215;

    // 0x180910203: sub ecx, r12d
    rcx = t216;

    // 0x180910206: add esi, -8
    rsi = t217;

    // 0x18091020f: and esi, r10d
    rsi = t218;

    // 0x180910216: seta al
    rax = t219;

    // 0x180910219: lea edx, [rax + r9]
    rdx = t220;

    // 0x18091021d: dec edx
    rdx = t221;

    // 0x18091021f: and edx, r10d
    rdx = t222;

    // 0x180910225: seta dl
    rdx = t223;

    // 0x180910228: or al, dl
    rax = t224;

    // 0x18091022a: movzx eax, al
    rax = t225;

    // 0x18091022d: lea r8d, [rax + rcx]
    r8 = t226;

    // 0x180910231: dec r8d
    r8 = t227;

    // 0x180910239: and r8d, eax
    r8 = t228;

    // 0x180910242: shr r8d, 0xf
    r8 = t229;

    // 0x180910246: shr rbx, 0x3f
    rbx = t230;

    // 0x18091024a: mov rax, qword ptr [rbp - 0x28]
    rax = v22360;

    // 0x18091024e: lea edx, [rax + 8]
    rdx = t231;

    // 0x180910251: and edx, r10d
    rdx = t232;

    // 0x180910260: setb al
    rax = t233;

    // 0x180910263: lea r10d, [rax + r14]
    r10 = t234;

    // 0x180910274: sete dl
    rdx = t235;

    // 0x180910277: and edx, eax
    rdx = t236;

    // 0x180910279: add edx, r15d
    rdx = t237;

    // 0x180910280: mov r15d, edx
    r15 = t237;

    // 0x180910283: and r15d, r12d
    r15 = t238;

    // 0x180910286: shr r15d, 0xf
    r15 = t239;

    // 0x18091028a: mov r12d, ebx
    r12 = t240;

    // 0x18091028d: xor r12b, r15b
    r12 = t241;

    // 0x180910290: mov edx, ebx
    rdx = t242;

    // 0x180910292: xor dl, r8b
    rdx = t243;

    // 0x180910295: and dl, r12b
    rdx = t244;

    // 0x180910298: xor dl, r8b
    rdx = t245;

    // 0x18091029b: shl r9, 0x18
    r9 = t246;

    // 0x18091029f: or rdi, r9
    rdi = t247;

    // 0x1809102a2: shl rcx, 0x30
    rcx = t248;

    // 0x1809102b0: and rdi, rax
    rdi = t249;

    // 0x1809102b3: or rdi, rcx
    rdi = t250;

    // 0x1809102c0: mov rax, rdi
    rax = v23117;

    // 0x1809102c3: xor rax, r13
    rax = t251;

    // 0x1809102c6: imul rax, r13
    rax = t252;

    // 0x1809102ca: mov rcx, rax
    rcx = v23135;

    // 0x1809102cd: shr rcx, 0x3c
    rcx = t253;

    // 0x1809102d1: mov r8, rax
    r8 = v23135;

    // 0x1809102d4: shr r8, 0x20
    r8 = t254;

    // 0x1809102d8: shr r8, cl
    r8 = t255;

    // 0x1809102db: xor r8, rax
    r8 = t256;

    // 0x1809102e8: mov r10, rdi
    r10 = v23117;

    // 0x1809102eb: xor r10, r9
    r10 = t257;

    // 0x1809102ee: imul r10, r9
    r10 = t258;

    // 0x1809102f2: mov rcx, r10
    rcx = v23182;

    // 0x1809102f5: shr rcx, 0x3c
    rcx = t259;

    // 0x1809102f9: mov rax, r10
    rax = v23182;

    // 0x1809102fc: shr rax, 0x20
    rax = t260;

    // 0x180910300: shr rax, cl
    rax = t261;

    // 0x180910303: imul r8, r13
    r8 = t262;

    // 0x180910307: xor rax, r10
    rax = t263;

    // 0x18091030a: imul rax, r9
    rax = t264;

    // 0x18091030e: xor r8, rax
    r8 = t265;

    // 0x18091031b: mov r10, rdi
    r10 = v23117;

    // 0x18091031e: xor r10, r9
    r10 = t266;

    // 0x180910321: imul r10, r9
    r10 = t267;

    // 0x180910325: mov rcx, r10
    rcx = v23244;

    // 0x180910328: shr rcx, 0x3c
    rcx = t268;

    // 0x18091032c: mov r13, r10
    r13 = v23244;

    // 0x18091032f: shr r13, 0x20
    r13 = t269;

    // 0x180910333: shr r13, cl
    r13 = t270;

    // 0x180910340: xor rcx, r8
    rcx = t271;

    // 0x180910343: xor r13, r10
    r13 = t272;

    // 0x180910346: imul r13, r9
    r13 = t273;

    // 0x18091034a: xor r13, rax
    r13 = t274;

    // 0x180910357: xor r8, r13
    r8 = t275;

    // 0x18091035a: or r8, rcx
    r8 = t276;

    // 0x18091035d: movabs r9, 0x352e9b49ce9598e7
    r9 = 0x352e9b49ce9598e7;

    // 0x180910367: xor rdi, r9
    rdi = t277;

    // 0x18091036a: imul rdi, r9
    rdi = t278;

    // 0x18091036e: mov rcx, rdi
    rcx = v23325;

    // 0x180910371: shr rcx, 0x3c
    rcx = t279;

    // 0x180910375: mov r10, rdi
    r10 = v23325;

    // 0x180910378: shr r10, 0x20
    r10 = t280;

    // 0x18091037c: shr r10, cl
    r10 = t281;

    // 0x18091037f: xor r10, rdi
    r10 = t282;

    // 0x180910382: imul r10, r9
    r10 = t283;

    // 0x180910386: xor r10, rax
    r10 = t284;

    // 0x180910389: movabs rax, 0x78b990f6a4205a61
    rax = 0x78b990f6a4205a61;

    // 0x1803e6583: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x65;
    *(uint64_t*)0x7fff001fee38 = 0x1803e6588;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t285;
    *(uint8_t*)0x7fff001fee4e = t286;
    *(uint8_t*)0x7fff001fee4d = t287;
    *(uint8_t*)0x7fff001fee4c = t288;
    *(uint8_t*)0x7fff001fee4b = t289;
    *(uint8_t*)0x7fff001fee4a = t290;
    *(uint8_t*)0x7fff001fee49 = t291;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t292;
    *(uint8_t*)0x7fff001fee7e = t293;
    *(uint8_t*)0x7fff001fee7d = t294;
    *(uint8_t*)0x7fff001fee7c = t295;
    *(uint8_t*)0x7fff001fee7b = t296;
    *(uint8_t*)0x7fff001fee7a = t297;
    *(uint8_t*)0x7fff001fee79 = t298;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t299;
    *(uint8_t*)0x7fff001fee26 = t300;
    *(uint8_t*)0x7fff001fee25 = t301;
    *(uint8_t*)0x7fff001fee24 = t302;
    *(uint8_t*)0x7fff001fee23 = t303;
    *(uint8_t*)0x7fff001fee22 = t304;
    *(uint8_t*)0x7fff001fee21 = t305;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t306;
    *(uint8_t*)0x7fff001feebe = t307;
    *(uint8_t*)0x7fff001feebd = t308;
    *(uint8_t*)0x7fff001feebc = t309;
    *(uint8_t*)0x7fff001feebb = t310;
    *(uint8_t*)0x7fff001feeba = t311;
    *(uint8_t*)0x7fff001feeb9 = t312;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t313;
    *(uint8_t*)0x7fff001feec6 = t314;
    *(uint8_t*)0x7fff001feec5 = t315;
    *(uint8_t*)0x7fff001feec4 = t316;
    *(uint8_t*)0x7fff001feec3 = t317;
    *(uint8_t*)0x7fff001feec2 = t318;
    *(uint8_t*)0x7fff001feec1 = t319;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t320;
    *(uint8_t*)0x7fff001feee6 = t321;
    *(uint8_t*)0x7fff001feee5 = t322;
    *(uint8_t*)0x7fff001feee4 = t323;
    *(uint8_t*)0x7fff001feee3 = t324;
    *(uint8_t*)0x7fff001feee2 = t325;
    *(uint8_t*)0x7fff001feee1 = t326;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t327;
    *(uint8_t*)0x7fff001feefe = t328;
    *(uint8_t*)0x7fff001feefd = t329;
    *(uint8_t*)0x7fff001feefc = t330;
    *(uint8_t*)0x7fff001feefb = t331;
    *(uint8_t*)0x7fff001feefa = t332;
    *(uint8_t*)0x7fff001feef9 = t333;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t334;
    *(uint8_t*)0x7fff001fef0e = t335;
    *(uint8_t*)0x7fff001fef0d = t336;
    *(uint8_t*)0x7fff001fef0c = t337;
    *(uint8_t*)0x7fff001fef0b = t338;
    *(uint8_t*)0x7fff001fef0a = t339;
    *(uint8_t*)0x7fff001fef09 = t340;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t341;
    *(uint8_t*)0x7fff001fef36 = t342;
    *(uint8_t*)0x7fff001fef35 = t343;
    *(uint8_t*)0x7fff001fef34 = t344;
    *(uint8_t*)0x7fff001fef33 = t345;
    *(uint8_t*)0x7fff001fef32 = t346;
    *(uint8_t*)0x7fff001fef31 = t347;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t348;
    *(uint8_t*)0x7fff001fef66 = t349;
    *(uint8_t*)0x7fff001fef65 = t350;
    *(uint8_t*)0x7fff001fef64 = t351;
    *(uint8_t*)0x7fff001fef63 = t352;
    *(uint8_t*)0x7fff001fef62 = t353;
    *(uint8_t*)0x7fff001fef61 = t354;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t355;
    *(uint8_t*)0x7fff001fef7e = t356;
    *(uint8_t*)0x7fff001fef7d = t357;
    *(uint8_t*)0x7fff001fef7c = t358;
    *(uint8_t*)0x7fff001fef7b = t359;
    *(uint8_t*)0x7fff001fef7a = t360;
    *(uint8_t*)0x7fff001fef79 = t361;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t362;
    *(uint8_t*)0x7fff001fefbe = t363;
    *(uint8_t*)0x7fff001fefbd = t364;
    *(uint8_t*)0x7fff001fefbc = t365;
    *(uint8_t*)0x7fff001fefbb = t366;
    *(uint8_t*)0x7fff001fefba = t367;
    *(uint8_t*)0x7fff001fefb9 = t368;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803e6592: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801de730: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801de741: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1811d2f1e: push rbp
    *(uint8_t*)0x7fff001fee37 = t362;
    *(uint8_t*)0x7fff001fee36 = t363;
    *(uint8_t*)0x7fff001fee35 = t364;
    *(uint8_t*)0x7fff001fee34 = t365;
    *(uint8_t*)0x7fff001fee33 = t366;
    *(uint8_t*)0x7fff001fee32 = t367;
    *(uint8_t*)0x7fff001fee31 = t368;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1811d2f52: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2a68fc3b3ce14c4c;

    // 0x1811d2ff8: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v2826;

    // 0x1811d3031: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v2969;

    // 0x1811d3087: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x96e5680d740a68f;

    // 0x1811d308d: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3182;

    // 0x1811d30a1: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3201;

    // 0x1811d30ab: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3219;

    // 0x1811d30c5: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = 0x85;
    *(uint8_t*)0x7fff001feb66 = 0x50;
    *(uint8_t*)0x7fff001feb65 = 0x15;
    *(uint8_t*)0x7fff001feb64 = 0xf7;
    *(uint8_t*)0x7fff001feb63 = 0xb4;
    *(uint8_t*)0x7fff001feb62 = 0xea;
    *(uint8_t*)0x7fff001feb61 = 0xe7;
    *(uint64_t*)0x7fff001feb60 = v3243;

    // 0x1811d30d0: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3262;

    // 0x1811d30dc: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t369;
    *(uint8_t*)0x7fff001fecf6 = t370;
    *(uint8_t*)0x7fff001fecf5 = t371;
    *(uint8_t*)0x7fff001fecf4 = t372;
    *(uint8_t*)0x7fff001fecf3 = t373;
    *(uint8_t*)0x7fff001fecf2 = t374;
    *(uint8_t*)0x7fff001fecf1 = t375;
    *(uint64_t*)0x7fff001fecf0 = v3275;

    // 0x1811d30e8: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3288;

    // 0x1811d30f4: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v3301;

    // 0x1811d3100: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t376;
    *(uint8_t*)0x7fff001fed2e = t377;
    *(uint8_t*)0x7fff001fed2d = t378;
    *(uint8_t*)0x7fff001fed2c = t379;
    *(uint8_t*)0x7fff001fed2b = t380;
    *(uint8_t*)0x7fff001fed2a = t381;
    *(uint8_t*)0x7fff001fed29 = t382;
    *(uint64_t*)0x7fff001fed28 = v3314;

    // 0x1811d310c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t383;
    *(uint8_t*)0x7fff001feda6 = t384;
    *(uint8_t*)0x7fff001feda5 = t385;
    *(uint8_t*)0x7fff001feda4 = t386;
    *(uint8_t*)0x7fff001feda3 = t387;
    *(uint8_t*)0x7fff001feda2 = t388;
    *(uint8_t*)0x7fff001feda1 = t389;
    *(uint64_t*)0x7fff001feda0 = v3327;

    // 0x1811d311b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t390;
    *(uint8_t*)0x7fff001fedc6 = t391;
    *(uint8_t*)0x7fff001fedc5 = t392;
    *(uint8_t*)0x7fff001fedc4 = t393;
    *(uint8_t*)0x7fff001fedc3 = t394;
    *(uint8_t*)0x7fff001fedc2 = t395;
    *(uint8_t*)0x7fff001fedc1 = t396;
    *(uint64_t*)0x7fff001fedc0 = v3340;

    // 0x1811d3127: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t397;
    *(uint8_t*)0x7fff001fed16 = t398;
    *(uint8_t*)0x7fff001fed15 = t399;
    *(uint8_t*)0x7fff001fed14 = t400;
    *(uint8_t*)0x7fff001fed13 = t401;
    *(uint8_t*)0x7fff001fed12 = t402;
    *(uint8_t*)0x7fff001fed11 = t403;
    *(uint64_t*)0x7fff001fed10 = v3353;

    // 0x1811d3136: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t404;
    *(uint8_t*)0x7fff001fed1e = t405;
    *(uint8_t*)0x7fff001fed1d = t406;
    *(uint8_t*)0x7fff001fed1c = t407;
    *(uint8_t*)0x7fff001fed1b = t408;
    *(uint8_t*)0x7fff001fed1a = t409;
    *(uint8_t*)0x7fff001fed19 = t410;
    *(uint64_t*)0x7fff001fed18 = v3366;

    // 0x1811d3145: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t411;
    *(uint8_t*)0x7fff001feca6 = t412;
    *(uint8_t*)0x7fff001feca5 = t413;
    *(uint8_t*)0x7fff001feca4 = t414;
    *(uint8_t*)0x7fff001feca3 = t415;
    *(uint8_t*)0x7fff001feca2 = t416;
    *(uint8_t*)0x7fff001feca1 = t417;
    *(uint64_t*)0x7fff001feca0 = v3379;

    // 0x1811d3154: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v3392;

    // 0x1811d316b: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v3407;

    // 0x1811d317a: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v3420;

    // 0x1811d3189: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v3433;

    // 0x1811d3198: mov qword ptr [rbp - 0x2c0], rcx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v3446;

    // 0x1811d31e5: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3514;

    // 0x1811d31f6: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x1811d31fd: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v2840;

    // 0x1811d3215: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v2824;

    // 0x1811d3219: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x1811d3233: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1811d3277: mov eax, edx
    *(bytes<0>*)<sym> = t418;

    // 0x1811d3279: and eax, edi
    *(bytes<0>*)<sym> = t419;

    // 0x1811d327b: lea r8d, [rsi + 0x10]
    *(bytes<0>*)<sym> = t420;

    // 0x1811d327f: and r8d, edi
    *(bytes<0>*)<sym> = t421;

    // 0x1811d3285: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t422;
    *(uint8_t*)0x7fff001fed26 = t423;
    *(uint8_t*)0x7fff001fed25 = t424;
    *(uint8_t*)0x7fff001fed24 = t425;
    *(uint8_t*)0x7fff001fed23 = t426;
    *(uint8_t*)0x7fff001fed22 = t427;
    *(uint8_t*)0x7fff001fed21 = t428;
    *(uint64_t*)0x7fff001fed20 = v3405;

    // 0x1811d3290: mov edx, ecx
    *(bytes<0>*)<sym> = t429;

    // 0x1811d3292: and edx, edi
    *(bytes<0>*)<sym> = t430;

    // 0x1811d3294: cmp r8d, eax
    *(bytes<0>*)<sym> = t431;

    // 0x1811d3297: adc ecx, 0
    *(bytes<0>*)<sym> = t432;

    // 0x1811d32a3: and eax, edi
    *(bytes<0>*)<sym> = t433;

    // 0x1811d32ac: cmp eax, edx
    *(bytes<0>*)<sym> = t434;

    // 0x1811d32b2: movzx eax, cx
    *(bytes<0>*)<sym> = t435;
    *(bytes<0>*)<sym> = t436;

    // 0x1811d32c9: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t437;
    *(uint8_t*)0x7fff001fedf6 = t438;
    *(uint8_t*)0x7fff001fedf5 = t439;
    *(uint8_t*)0x7fff001fedf4 = t440;
    *(uint8_t*)0x7fff001fedf3 = t441;
    *(uint8_t*)0x7fff001fedf2 = t442;
    *(uint8_t*)0x7fff001fedf1 = t443;
    *(uint64_t*)0x7fff001fedf0 = v3827;

    // 0x1811d32e1: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t444;
    *(uint8_t*)0x7fff001fed8e = t445;
    *(uint8_t*)0x7fff001fed8d = t446;
    *(uint8_t*)0x7fff001fed8c = t447;
    *(uint8_t*)0x7fff001fed8b = t448;
    *(uint8_t*)0x7fff001fed8a = t449;
    *(uint8_t*)0x7fff001fed89 = t450;
    *(uint64_t*)0x7fff001fed88 = v3851;

    // 0x1811d32f5: mov dword ptr [rbp - 0x180], ecx
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x1811d3312: mov dword ptr [rbp - 0x178], eax
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x1811d3329: mov dword ptr [rbp - 0x1c8], ecx
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x1811d3339: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1811d334f: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d335d: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d3363: mov dword ptr [rbp - 0x1cc], edi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint32_t*)0x7fff001fec64 = 0x0;

    // 0x1811d3374: mov qword ptr [rbp - 0x150], rdx
    *(uint64_t*)0x7fff001fece0 = v3903;

    // 0x1811d3381: mov qword ptr [rbp - 0x158], r9
    *(uint64_t*)0x7fff001fecd8 = v3925;

    // 0x1811d338e: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3874;

    // 0x1811d33b9: mov qword ptr [rbp - 0x2a8], r8
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v4181;

    // 0x1811d33cb: mov qword ptr [rbp - 0x2b8], r12
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x7f;
    *(uint8_t*)0x7fff001feb7c = 0xff;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x1f;
    *(uint8_t*)0x7fff001feb79 = 0xee;
    *(uint64_t*)0x7fff001feb78 = v2673;

    // 0x1811d33e4: mov dword ptr [rbp - 0x1d8], r10d
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x1811d33eb: cmp r10b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d33f2: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d3401: mov dword ptr [rbp - 0x1d4], edi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x1811d340a: mov dword ptr [rbp - 0x1d0], edi
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x1811d3414: mov qword ptr [rbp - 0x2b0], rsi
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v4323;

    // 0x1811d3471: mov dword ptr [rbp - 0xe8], r10d
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1811d3478: cmp r10b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d347f: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d348e: mov dword ptr [rbp - 0xe0], esi
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1811d34cb: mov dword ptr [rbp - 0x148], r8d
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x1811d34d2: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d34d8: cmp r11b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d34e5: mov dword ptr [rbp - 0x1b4], eax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint32_t*)0x7fff001fec7c = 0x0;

    // 0x1811d3574: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v4692;

    // 0x1811d359d: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v4788;

    // 0x1811d35f3: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4971;

    // 0x1811d3605: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4993;

    // 0x1811d3628: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5035;

    // 0x1811d3647: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5087;

    // 0x1811d3659: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v5116;

    // 0x1811d3669: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d366f: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d36a6: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v5265;

    // 0x1811d36bc: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d36ca: mov dword ptr [rbp - 0x1ac], r8d
    *(uint32_t*)0x7fff001fec84 = 0x0;

    // 0x1811d36d1: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d36da: mov dword ptr [rbp - 0x1a8], eax
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x1811d3727: mov dword ptr [rbp - 0xc8], edi
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1811d372d: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d3733: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d373e: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1811d3790: mov dword ptr [rbp - 0xd8], r8d
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1811d3797: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d379d: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d37a8: mov dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1811d37e1: mov qword ptr [rbp - 0x250], rsi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v5788;

    // 0x1811d37e8: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d37ef: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d37fe: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v5846;

    // 0x1811d387c: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6008;

    // 0x1811d3883: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d388a: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d389b: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v6068;

    // 0x1811d38fe: mov qword ptr [rbp - 0x260], r9
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v6199;

    // 0x1811d3905: cmp r9b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d390c: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d3919: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v6257;

    // 0x1811d3960: mov qword ptr [rbp - 0x278], r8
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v6352;

    // 0x1811d3967: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d396d: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d3979: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v6410;

    // 0x1811d39f5: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6497;

    // 0x1811d3a2b: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v6612;

    // 0x1811d3a46: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v6650;

    // 0x1811d3a54: mov byte ptr [rbp - 7], al
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x1811d3a72: mov dword ptr [rbp - 0x160], edx
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x1811d3a7e: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d3a8c: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d3a92: mov dword ptr [rbp - 0x1b0], esi
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x1811d3ac4: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v6870;

    // 0x1811d3adf: mov dword ptr [rbp - 0x1bc], ecx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint32_t*)0x7fff001fec74 = 0x0;

    // 0x1811d3ae5: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d3aea: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d3af5: mov dword ptr [rbp - 0x1b8], eax
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x1811d3b58: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d3b66: mov dword ptr [rbp - 0x1c4], esi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint32_t*)0x7fff001fec6c = 0x0;

    // 0x1811d3b6c: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d3b77: mov dword ptr [rbp - 0x1c0], eax
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x1811d3bb7: mov dword ptr [rbp - 0x1a4], esi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint32_t*)0x7fff001fec8c = 0x0;

    // 0x1811d3bbd: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d3bc7: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d3bd5: mov dword ptr [rbp - 0x1a0], eax
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x1811d3c05: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d3c13: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v7418;

    // 0x1811d3c1a: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d3c24: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v7452;

    // 0x1811d3c56: mov qword ptr [rbp - 0x268], rdx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v7514;

    // 0x1811d3c7d: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d3c91: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d3c9b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7636;

    // 0x1811d3cf8: mov qword ptr [rbp - 0x220], rdi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v7762;

    // 0x1811d3cff: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d3d05: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d3d0f: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v7820;

    // 0x1811d3d56: cmp r12b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1811d3d67: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v7941;

    // 0x1811d3d6e: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d3d84: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v7984;

    // 0x1811d3e33: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v8122;

    // 0x1811d3eea: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8391;

    // 0x1811d3f0e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8446;

    // 0x1811d3f32: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa52d5d201c3b1be0;

    // 0x1811d3f3c: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v8487;

    // 0x1811d3f4c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xddfd5685e1627a26;

    // 0x1811d3f53: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v8519;

    // 0x1811d3f63: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xddfd5685e1627a25;

    // 0x1811d3f6d: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v8549;

    // 0x1811d3f8e: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v8586;

    // 0x1811d401c: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t451;
    *(uint8_t*)0x7fff001fee0e = t452;
    *(uint8_t*)0x7fff001fee0d = t453;
    *(uint8_t*)0x7fff001fee0c = t454;
    *(uint8_t*)0x7fff001fee0b = t455;
    *(uint8_t*)0x7fff001fee0a = t456;
    *(uint8_t*)0x7fff001fee09 = t457;
    *(uint64_t*)0x7fff001fee08 = v8716;

    // 0x1811d4032: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t458;
    *(uint8_t*)0x7fff001fedb6 = t459;
    *(uint8_t*)0x7fff001fedb5 = t460;
    *(uint8_t*)0x7fff001fedb4 = t461;
    *(uint8_t*)0x7fff001fedb3 = t462;
    *(uint8_t*)0x7fff001fedb2 = t463;
    *(uint8_t*)0x7fff001fedb1 = t464;
    *(uint64_t*)0x7fff001fedb0 = v8752;

    // 0x1811d4036: cmp rdx, rsi
    *(bytes<0>*)<sym> = v8736;

    // 0x1811d4039: adc edi, r11d
    *(bytes<0>*)<sym> = t465;

    // 0x1811d413a: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x1ffff;

    // 0x1811d4172: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d4191: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d419a: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d41be: mov qword ptr [rbp - 0x290], r10
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0xff;
    *(uint8_t*)0x7fff001feba2 = 0xff;
    *(uint8_t*)0x7fff001feba1 = 0xff;
    *(uint64_t*)0x7fff001feba0 = v9343;

    // 0x1811d41e7: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v9390;

    // 0x1811d4203: mov qword ptr [rbp - 0x280], rdx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x7f;
    *(uint8_t*)0x7fff001febb4 = 0xfe;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x1f;
    *(uint8_t*)0x7fff001febb1 = 0xeb;
    *(uint64_t*)0x7fff001febb0 = v9425;

    // 0x1811d4211: cmp rbx, qword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t466;

    // 0x1811d4215: adc ecx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t467;

    // 0x1811d421f: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t468;
    *(uint8_t*)0x7fff001fecd6 = t469;
    *(uint8_t*)0x7fff001fecd5 = t470;
    *(uint8_t*)0x7fff001fecd4 = t471;
    *(uint8_t*)0x7fff001fecd3 = t472;
    *(uint8_t*)0x7fff001fecd2 = t473;
    *(uint8_t*)0x7fff001fecd1 = t474;
    *(uint64_t*)0x7fff001fecd0 = v9473;

    // 0x1811d422e: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t475;
    *(uint8_t*)0x7fff001fecde = t476;
    *(uint8_t*)0x7fff001fecdd = t477;
    *(uint8_t*)0x7fff001fecdc = t478;
    *(uint8_t*)0x7fff001fecdb = t479;
    *(uint8_t*)0x7fff001fecda = t480;
    *(uint8_t*)0x7fff001fecd9 = t481;
    *(uint64_t*)0x7fff001fecd8 = v9499;

    // 0x1811d424d: imul ecx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t482;

    // 0x1811d4254: imul ecx, ecx, 0xf70d7b0d
    *(bytes<0>*)<sym> = t483;

    // 0x1811d425a: lea r8d, [rax + rcx]
    *(bytes<0>*)<sym> = t484;

    // 0x1811d425e: add r8d, 0xfe867d28
    *(bytes<0>*)<sym> = t485;

    // 0x1811d4265: add eax, ecx
    *(bytes<0>*)<sym> = t486;

    // 0x1811d426a: add eax, 0xfe867d28
    *(bytes<0>*)<sym> = t487;

    // 0x1811d4283: mov qword ptr [rbp - 0x210], r8
    *(uint8_t*)0x7fff001fec27 = t488;
    *(uint8_t*)0x7fff001fec26 = t489;
    *(uint8_t*)0x7fff001fec25 = t490;
    *(uint8_t*)0x7fff001fec24 = t491;
    *(uint8_t*)0x7fff001fec23 = t492;
    *(uint8_t*)0x7fff001fec22 = t493;
    *(uint8_t*)0x7fff001fec21 = t494;
    *(uint64_t*)0x7fff001fec20 = v9556;

    // 0x1811d428a: and ebx, esi
    *(bytes<0>*)<sym> = t495;

    // 0x1811d428c: and edx, esi
    *(bytes<0>*)<sym> = t496;

    // 0x1811d428e: and eax, esi
    *(bytes<0>*)<sym> = t496;

    // 0x1811d4297: shr esi, 0x14
    *(bytes<0>*)<sym> = t497;

    // 0x1811d429d: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d42a3: cmp edx, ebx
    *(bytes<0>*)<sym> = t498;

    // 0x1811d42a9: sub esi, ecx
    *(bytes<0>*)<sym> = t499;

    // 0x1811d42ab: shl esi, 0x14
    *(bytes<0>*)<sym> = t500;

    // 0x1811d42ae: or esi, eax
    *(bytes<0>*)<sym> = t501;

    // 0x1811d42b0: mov dword ptr [rbp - 0x150], esi
    *(uint8_t*)0x7fff001fece3 = t502;
    *(uint8_t*)0x7fff001fece2 = t503;
    *(uint8_t*)0x7fff001fece1 = t504;
    *(uint32_t*)0x7fff001fece0 = v9729;

    // 0x1811d43ad: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v9991;

    // 0x1811d43cc: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = 0x69;
    *(uint8_t*)0x7fff001fecce = 0x78;
    *(uint8_t*)0x7fff001feccd = 0x84;
    *(uint8_t*)0x7fff001feccc = 0x8f;
    *(uint8_t*)0x7fff001feccb = 0x3c;
    *(uint8_t*)0x7fff001fecca = 0x83;
    *(uint8_t*)0x7fff001fecc9 = 0x27;
    *(uint64_t*)0x7fff001fecc8 = v10054;

    // 0x1811d43e4: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v10056;

    // 0x1811d43e8: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x65;
    *(uint8_t*)0x7fff001fedb6 = 0x8;
    *(uint8_t*)0x7fff001fedb5 = 0x3a;
    *(uint8_t*)0x7fff001fedb4 = 0x91;
    *(uint8_t*)0x7fff001fedb3 = 0xab;
    *(uint8_t*)0x7fff001fedb2 = 0x7f;
    *(uint8_t*)0x7fff001fedb1 = 0x91;
    *(uint64_t*)0x7fff001fedb0 = v10091;

    // 0x1811d4456: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v10241;

    // 0x1811d4476: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x3f467ed743b87710;

    // 0x1811d447d: mov byte ptr [rbp - 6], r10b
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x1811d448e: mov qword ptr [rbp - 0x208], r15
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v9091;

    // 0x1811d44c1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1a63a0103b603846;

    // 0x1811d44c7: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x1811d4506: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x869fa6bea4d9a537;

    // 0x1811d450d: mov byte ptr [rbp - 4], r10b
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1811d4581: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10572;

    // 0x1811d45a1: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v10604;

    // 0x1811d45b8: cmp rsi, rcx
    *(bytes<0>*)<sym> = t505;

    // 0x1811d45bf: mov qword ptr [rbp - 0x1f8], rdi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v10647;

    // 0x1811d4605: cmp r14, rcx
    *(bytes<0>*)<sym> = t506;

    // 0x1811d460c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v10739;

    // 0x1811d4614: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = t507;
    *(uint8_t*)0x7fff001fee2d = t507;

    // 0x1811d4653: cmp r13, rcx
    *(bytes<0>*)<sym> = t508;

    // 0x1811d465a: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v10833;

    // 0x1811d4664: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t509;
    *(uint8_t*)0x7fff001fee2e = t509;

    // 0x1811d46bf: movzx eax, r8b
    *(bytes<0>*)<sym> = t510;
    *(bytes<0>*)<sym> = t511;

    // 0x1811d46c6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10980;

    // 0x1811d46d2: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v11002;

    // 0x1811d4756: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11150;

    // 0x1811d476e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x44500d6dc8a510cd;

    // 0x1811d4775: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1811d47b4: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xdfb7b5ad3fe8b6c6;

    // 0x1811d47bc: mov dword ptr [rbp - 0x19c], ecx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint32_t*)0x7fff001fec94 = 0x0;

    // 0x1811d4809: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe5340e5315d3eee7;

    // 0x1811d4844: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x6b;
    *(uint8_t*)0x7fff001fee06 = 0x96;
    *(uint8_t*)0x7fff001fee05 = 0x18;
    *(uint8_t*)0x7fff001fee04 = 0xaa;
    *(uint64_t*)0x7fff001fee00 = v11435;

    // 0x1811d488e: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v11543;

    // 0x1811d48ea: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t512;
    *(uint8_t*)0x7fff001fee1e = t513;
    *(uint8_t*)0x7fff001fee1d = t514;
    *(uint8_t*)0x7fff001fee1c = t515;
    *(uint8_t*)0x7fff001fee1b = t516;
    *(uint8_t*)0x7fff001fee1a = t517;
    *(uint8_t*)0x7fff001fee19 = t518;
    *(uint64_t*)0x7fff001fee18 = v11662;

    // 0x1811d4941: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t519;
    *(uint8_t*)0x7fff001fee26 = t520;
    *(uint8_t*)0x7fff001fee25 = t521;
    *(uint8_t*)0x7fff001fee24 = t522;
    *(uint8_t*)0x7fff001fee23 = t523;
    *(uint8_t*)0x7fff001fee22 = t524;
    *(uint8_t*)0x7fff001fee21 = t525;
    *(uint64_t*)0x7fff001fee20 = v11745;

    // 0x1811d49d9: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v11798;

    // 0x1811d4a58: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = t526;
    *(uint8_t*)0x7fff001fecf6 = t527;
    *(uint8_t*)0x7fff001fecf5 = t528;
    *(uint8_t*)0x7fff001fecf4 = t529;
    *(uint8_t*)0x7fff001fecf3 = t530;
    *(uint8_t*)0x7fff001fecf2 = t531;
    *(uint8_t*)0x7fff001fecf1 = t532;
    *(uint64_t*)0x7fff001fecf0 = v12070;

    // 0x1811d4af2: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v12174;

    // 0x1811d4c09: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v12497;

    // 0x1811d4d12: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v12788;

    // 0x1811d4daa: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0xff;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xff;
    *(uint64_t*)0x7fff001fed48 = v13088;

    // 0x1811d4e35: mov r11d, eax
    *(bytes<0>*)<sym> = t533;

    // 0x1811d4e43: movzx eax, r11b
    *(bytes<0>*)<sym> = t534;
    *(bytes<0>*)<sym> = t535;

    // 0x1811d4ea7: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v13335;

    // 0x1811d4eb8: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v13416;

    // 0x1811d4ebf: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v13435;

    // 0x1811d4f74: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t536;
    *(uint8_t*)0x7fff001fed2e = t537;
    *(uint8_t*)0x7fff001fed2d = t538;
    *(uint8_t*)0x7fff001fed2c = t539;
    *(uint8_t*)0x7fff001fed2b = t540;
    *(uint8_t*)0x7fff001fed2a = t541;
    *(uint8_t*)0x7fff001fed29 = t542;
    *(uint64_t*)0x7fff001fed28 = v13659;

    // 0x1811d4ff6: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t543;
    *(uint8_t*)0x7fff001fed3e = t544;
    *(uint8_t*)0x7fff001fed3d = t545;
    *(uint8_t*)0x7fff001fed3c = t546;
    *(uint8_t*)0x7fff001fed3b = t547;
    *(uint8_t*)0x7fff001fed3a = t548;
    *(uint8_t*)0x7fff001fed39 = t549;
    *(uint64_t*)0x7fff001fed38 = v13819;

    // 0x1811d50ad: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t550;
    *(uint8_t*)0x7fff001fed26 = t551;
    *(uint8_t*)0x7fff001fed25 = t552;
    *(uint8_t*)0x7fff001fed24 = t553;
    *(uint8_t*)0x7fff001fed23 = t554;
    *(uint8_t*)0x7fff001fed22 = t555;
    *(uint8_t*)0x7fff001fed21 = t556;
    *(uint64_t*)0x7fff001fed20 = v14023;

    // 0x1811d50ca: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v13817;

    // 0x1811d50ee: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v14086;

    // 0x1811d510a: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t557;
    *(uint8_t*)0x7fff001fed16 = t558;
    *(uint8_t*)0x7fff001fed15 = t559;
    *(uint8_t*)0x7fff001fed14 = t560;
    *(uint8_t*)0x7fff001fed13 = t561;
    *(uint8_t*)0x7fff001fed12 = t562;
    *(uint8_t*)0x7fff001fed11 = t563;
    *(uint64_t*)0x7fff001fed10 = v14122;

    // 0x1811d5174: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t564;
    *(uint8_t*)0x7fff001fed1e = t565;
    *(uint8_t*)0x7fff001fed1d = t566;
    *(uint8_t*)0x7fff001fed1c = t567;
    *(uint8_t*)0x7fff001fed1b = t568;
    *(uint8_t*)0x7fff001fed1a = t569;
    *(uint8_t*)0x7fff001fed19 = t570;
    *(uint64_t*)0x7fff001fed18 = v14268;

    // 0x1811d51b2: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t571;
    *(uint8_t*)0x7fff001feca6 = t572;
    *(uint8_t*)0x7fff001feca5 = t573;
    *(uint8_t*)0x7fff001feca4 = t574;
    *(uint8_t*)0x7fff001feca3 = t575;
    *(uint8_t*)0x7fff001feca2 = t576;
    *(uint8_t*)0x7fff001feca1 = t577;
    *(uint64_t*)0x7fff001feca0 = v14329;

    // 0x1811d51d8: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v14364;

    // 0x1811d5250: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v14470;

    // 0x1811d525a: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v14489;

    // 0x1811d535e: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x1811d545e: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v15099;

    // 0x1811d5564: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v15413;

    // 0x1811d566f: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v15725;

    // 0x1811d577a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v16034;

    // 0x1811d5884: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v16353;

    // 0x1811d5992: mov dword ptr [rbp - 0x88], edi
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x1;

    // 0x1811d5bd1: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v17345;

    // 0x1811d5be3: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0xf3;
    *(uint8_t*)0x7fff001fecee = 0x58;
    *(uint8_t*)0x7fff001feced = 0x4b;
    *(uint8_t*)0x7fff001fecec = 0xa2;
    *(uint8_t*)0x7fff001feceb = 0x99;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x83;
    *(uint64_t*)0x7fff001fece8 = v17362;

    // 0x1811d63c9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v19781;

    // 0x1811d64d8: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v20074;

    // 0x1811d652f: mov dword ptr [rcx + rax], edx
    *(uint8_t*)0x7fff001feb53 = t502;
    *(uint8_t*)0x7fff001feb52 = t503;
    *(uint8_t*)0x7fff001feb51 = t504;
    *(uint8_t*)0x7fff001feb50 = t578;
    *(uint32_t*)0x7fff001feb50 = v9729;

    // 0x1811d6914: cmp qword ptr [rbp - 0x78], rcx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1811d6920: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1811d6967: cmp r9, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d6970: test r10, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d697d: cmp r8, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811d698b: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0x1b;
    *(uint8_t*)0x7fff001fee46 = 0xb7;
    *(uint8_t*)0x7fff001fee45 = 0x26;
    *(uint8_t*)0x7fff001fee44 = 0xe8;
    *(uint8_t*)0x7fff001fee43 = 0xfc;
    *(uint8_t*)0x7fff001fee42 = 0x26;
    *(uint8_t*)0x7fff001fee41 = 0x87;
    *(uint64_t*)0x7fff001fee40 = v21613;

    // 0x1811d6996: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t579;
    *(uint8_t*)0x7fff001fee4e = t580;
    *(uint8_t*)0x7fff001fee4d = t581;
    *(uint8_t*)0x7fff001fee4c = t582;
    *(uint8_t*)0x7fff001fee4b = t583;
    *(uint8_t*)0x7fff001fee4a = t584;
    *(uint8_t*)0x7fff001fee49 = t585;
    *(uint64_t*)0x7fff001fee48 = v21626;

    // 0x1811d69a2: mov qword ptr [r12 + 0x20], rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v21639;

    // 0x1811d69ab: mov qword ptr [r12 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v21652;

    // 0x1811d69b7: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t586;
    *(uint8_t*)0x7fff001fee7e = t587;
    *(uint8_t*)0x7fff001fee7d = t588;
    *(uint8_t*)0x7fff001fee7c = t589;
    *(uint8_t*)0x7fff001fee7b = t590;
    *(uint8_t*)0x7fff001fee7a = t591;
    *(uint8_t*)0x7fff001fee79 = t592;
    *(uint64_t*)0x7fff001fee78 = v21665;

    // 0x1811d69c3: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t593;
    *(uint8_t*)0x7fff001feebe = t594;
    *(uint8_t*)0x7fff001feebd = t595;
    *(uint8_t*)0x7fff001feebc = t596;
    *(uint8_t*)0x7fff001feebb = t597;
    *(uint8_t*)0x7fff001feeba = t598;
    *(uint8_t*)0x7fff001feeb9 = t599;
    *(uint64_t*)0x7fff001feeb8 = v21678;

    // 0x1811d69cf: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t600;
    *(uint8_t*)0x7fff001feec6 = t601;
    *(uint8_t*)0x7fff001feec5 = t602;
    *(uint8_t*)0x7fff001feec4 = t603;
    *(uint8_t*)0x7fff001feec3 = t604;
    *(uint8_t*)0x7fff001feec2 = t605;
    *(uint8_t*)0x7fff001feec1 = t606;
    *(uint64_t*)0x7fff001feec0 = v21691;

    // 0x1811d69de: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t607;
    *(uint8_t*)0x7fff001feee6 = t608;
    *(uint8_t*)0x7fff001feee5 = t609;
    *(uint8_t*)0x7fff001feee4 = t610;
    *(uint8_t*)0x7fff001feee3 = t611;
    *(uint8_t*)0x7fff001feee2 = t612;
    *(uint8_t*)0x7fff001feee1 = t613;
    *(uint64_t*)0x7fff001feee0 = v21704;

    // 0x1811d69ed: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t614;
    *(uint8_t*)0x7fff001feefe = t615;
    *(uint8_t*)0x7fff001feefd = t616;
    *(uint8_t*)0x7fff001feefc = t617;
    *(uint8_t*)0x7fff001feefb = t618;
    *(uint8_t*)0x7fff001feefa = t619;
    *(uint8_t*)0x7fff001feef9 = t620;
    *(uint64_t*)0x7fff001feef8 = v21717;

    // 0x1811d69fc: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t621;
    *(uint8_t*)0x7fff001fef0e = t622;
    *(uint8_t*)0x7fff001fef0d = t623;
    *(uint8_t*)0x7fff001fef0c = t624;
    *(uint8_t*)0x7fff001fef0b = t625;
    *(uint8_t*)0x7fff001fef0a = t626;
    *(uint8_t*)0x7fff001fef09 = t627;
    *(uint64_t*)0x7fff001fef08 = v21730;

    // 0x1811d6a0b: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v21743;

    // 0x1811d6a1a: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v21756;

    // 0x1811d6a29: mov qword ptr [r12 + 0x140], rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v21769;

    // 0x1811d6a38: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v21784;

    // 0x1811d6ad2: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v21952;

    // 0x1811d6ada: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v21944;

    // 0x1811d6b77: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xea;
    *(uint8_t*)0x7fff001fefde = 0x49;
    *(uint8_t*)0x7fff001fefdd = 0x2d;
    *(uint8_t*)0x7fff001fefdc = 0xec;
    *(uint8_t*)0x7fff001fefdb = 0x4a;
    *(uint8_t*)0x7fff001fefda = 0xd1;
    *(uint8_t*)0x7fff001fefd9 = 0x37;
    *(uint64_t*)0x7fff001fefd8 = v22116;

    // 0x1809100c4: push rbp
    *(uint8_t*)0x7fff001fee37 = t628;
    *(uint8_t*)0x7fff001fee36 = t629;
    *(uint8_t*)0x7fff001fee35 = t630;
    *(uint8_t*)0x7fff001fee34 = t631;
    *(uint8_t*)0x7fff001fee33 = t632;
    *(uint8_t*)0x7fff001fee32 = t633;
    *(uint8_t*)0x7fff001fee31 = t634;
    *(uint64_t*)0x7fff001fee30 = v22279;

    // 0x1809100d7: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t635;
    *(uint8_t*)0x7fff001fed86 = t636;
    *(uint8_t*)0x7fff001fed85 = t637;
    *(uint8_t*)0x7fff001fed84 = t638;
    *(uint8_t*)0x7fff001fed83 = t639;
    *(uint8_t*)0x7fff001fed82 = t640;
    *(uint8_t*)0x7fff001fed81 = t641;
    *(uint64_t*)0x7fff001fed80 = v22306;

    // 0x1809100f1: mov eax, ecx
    *(bytes<0>*)<sym> = t642;

    // 0x1809100f3: and eax, esi
    *(bytes<0>*)<sym> = t643;

    // 0x1809100f7: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = t644;
    *(uint8_t*)0x7fff001fee1a = t645;
    *(uint8_t*)0x7fff001fee19 = t646;
    *(uint32_t*)0x7fff001fee18 = v22330;

    // 0x1809100fa: lea r11d, [rcx + 4]
    *(bytes<0>*)<sym> = t647;

    // 0x1809100fe: and r11d, esi
    *(bytes<0>*)<sym> = t648;

    // 0x18091010b: mov eax, r14d
    *(bytes<0>*)<sym> = t649;

    // 0x18091010e: and eax, esi
    *(bytes<0>*)<sym> = t650;

    // 0x180910112: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = t651;
    *(uint8_t*)0x7fff001fee02 = t652;
    *(uint8_t*)0x7fff001fee01 = t653;
    *(uint32_t*)0x7fff001fee00 = v22372;

    // 0x180910115: cmp r11d, edi
    *(bytes<0>*)<sym> = t654;

    // 0x180910118: mov eax, r14d
    *(bytes<0>*)<sym> = t649;

    // 0x18091011b: adc eax, 0
    *(bytes<0>*)<sym> = t655;

    // 0x180910120: and ecx, esi
    *(bytes<0>*)<sym> = t656;

    // 0x18091012f: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t657;
    *(uint8_t*)0x7fff001fee0e = t658;
    *(uint8_t*)0x7fff001fee0d = t659;
    *(uint8_t*)0x7fff001fee0c = t660;
    *(uint8_t*)0x7fff001fee0b = t661;
    *(uint8_t*)0x7fff001fee0a = t662;
    *(uint8_t*)0x7fff001fee09 = t663;
    *(uint64_t*)0x7fff001fee08 = v22360;

    // 0x180910137: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t664;
    *(uint8_t*)0x7fff001fee16 = t665;
    *(uint8_t*)0x7fff001fee15 = t666;
    *(uint8_t*)0x7fff001fee14 = t667;
    *(uint8_t*)0x7fff001fee13 = t668;
    *(uint8_t*)0x7fff001fee12 = t669;
    *(uint8_t*)0x7fff001fee11 = t670;
    *(uint64_t*)0x7fff001fee10 = v22448;

    // 0x18091013b: cmp ecx, ebx
    *(bytes<0>*)<sym> = t671;

    // 0x180910149: movzx eax, ax
    *(bytes<0>*)<sym> = t672;
    *(bytes<0>*)<sym> = t673;

    // 0x18091016a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t674;
    *(uint8_t*)0x7fff001fee26 = t675;
    *(uint8_t*)0x7fff001fee25 = t676;
    *(uint8_t*)0x7fff001fee24 = t677;
    *(uint8_t*)0x7fff001fee23 = t678;
    *(uint8_t*)0x7fff001fee22 = t679;
    *(uint8_t*)0x7fff001fee21 = t680;
    *(uint64_t*)0x7fff001fee20 = v22513;

    // 0x180910175: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v21611;

    // 0x180910183: mov eax, edi
    *(bytes<0>*)<sym> = t681;

    // 0x180910185: neg eax
    *(bytes<0>*)<sym> = t682;

    // 0x18091018f: and eax, edx
    *(bytes<0>*)<sym> = t683;

    // 0x180910195: mov esi, ebx
    *(bytes<0>*)<sym> = t684;

    // 0x180910197: mov qword ptr [rbp - 0x1b0], rbx
    *(uint8_t*)0x7fff001fec87 = t685;
    *(uint8_t*)0x7fff001fec86 = t686;
    *(uint8_t*)0x7fff001fec85 = t687;
    *(uint8_t*)0x7fff001fec84 = t688;
    *(uint8_t*)0x7fff001fec83 = t689;
    *(uint8_t*)0x7fff001fec82 = t690;
    *(uint8_t*)0x7fff001fec81 = t691;
    *(uint64_t*)0x7fff001fec80 = v22482;

    // 0x18091019e: sub esi, edi
    *(bytes<0>*)<sym> = t692;

    // 0x1809101a2: and edi, edx
    *(bytes<0>*)<sym> = t693;

    // 0x1809101ac: cmp eax, edi
    *(bytes<0>*)<sym> = t694;

    // 0x1809101b2: add r12d, r13d
    *(bytes<0>*)<sym> = t695;

    // 0x1809101b8: sub r9d, r14d
    *(bytes<0>*)<sym> = t696;

    // 0x1809101bb: sub r9d, r15d
    *(bytes<0>*)<sym> = t697;

    // 0x1809101c1: and r8d, ecx
    *(bytes<0>*)<sym> = t698;

    // 0x1809101c4: lea eax, [r14 + r15]
    *(bytes<0>*)<sym> = t699;

    // 0x1809101c8: neg eax
    *(bytes<0>*)<sym> = t700;

    // 0x1809101ca: and eax, ecx
    *(bytes<0>*)<sym> = t701;

    // 0x1809101ce: cmp eax, r8d
    *(bytes<0>*)<sym> = t702;

    // 0x1809101d6: test r12d, 0xffffff
    *(bytes<0>*)<sym> = t703;

    // 0x1809101e0: and ecx, r13d
    *(bytes<0>*)<sym> = t704;

    // 0x1809101e3: or ecx, edx
    *(bytes<0>*)<sym> = t705;

    // 0x1809101ea: test eax, eax
    *(bytes<0>*)<sym> = v22695;

    // 0x1809101f3: and r12d, r15d
    *(bytes<0>*)<sym> = t706;

    // 0x1809101f6: or r12d, edx
    *(bytes<0>*)<sym> = t707;

    // 0x1809101f9: add ecx, r10d
    *(bytes<0>*)<sym> = t708;

    // 0x180910200: add r12d, r15d
    *(bytes<0>*)<sym> = t709;

    // 0x180910203: sub ecx, r12d
    *(bytes<0>*)<sym> = t710;

    // 0x180910206: add esi, -8
    *(bytes<0>*)<sym> = t711;

    // 0x18091020f: and esi, r10d
    *(bytes<0>*)<sym> = t712;

    // 0x180910214: cmp edi, esi
    *(bytes<0>*)<sym> = t713;

    // 0x180910219: lea edx, [rax + r9]
    *(bytes<0>*)<sym> = t714;

    // 0x18091021d: dec edx
    *(bytes<0>*)<sym> = t715;

    // 0x18091021f: and edx, r10d
    *(bytes<0>*)<sym> = t716;

    // 0x180910222: cmp r8d, edx
    *(bytes<0>*)<sym> = t717;

    // 0x18091022a: movzx eax, al
    *(bytes<0>*)<sym> = t718;
    *(bytes<0>*)<sym> = t719;

    // 0x18091022d: lea r8d, [rax + rcx]
    *(bytes<0>*)<sym> = t720;

    // 0x180910231: dec r8d
    *(bytes<0>*)<sym> = t721;

    // 0x180910239: and r8d, eax
    *(bytes<0>*)<sym> = t722;

    // 0x180910242: shr r8d, 0xf
    *(bytes<0>*)<sym> = t723;

    // 0x18091024e: lea edx, [rax + 8]
    *(bytes<0>*)<sym> = t724;

    // 0x180910251: and edx, r10d
    *(bytes<0>*)<sym> = t725;

    // 0x180910254: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t726;
    *(uint8_t*)0x7fff001feda6 = t727;
    *(uint8_t*)0x7fff001feda5 = t728;
    *(uint8_t*)0x7fff001feda4 = t729;
    *(uint8_t*)0x7fff001feda3 = t730;
    *(uint8_t*)0x7fff001feda2 = t731;
    *(uint8_t*)0x7fff001feda1 = t732;
    *(uint64_t*)0x7fff001feda0 = v22942;

    // 0x18091025d: cmp edx, 8
    *(bytes<0>*)<sym> = t733;

    // 0x180910263: lea r10d, [rax + r14]
    *(bytes<0>*)<sym> = t734;

    // 0x180910267: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t735;
    *(uint8_t*)0x7fff001fedfe = t736;
    *(uint8_t*)0x7fff001fedfd = t737;
    *(uint8_t*)0x7fff001fedfc = t738;
    *(uint8_t*)0x7fff001fedfb = t739;
    *(uint8_t*)0x7fff001fedfa = t740;
    *(uint8_t*)0x7fff001fedf9 = t741;
    *(uint64_t*)0x7fff001fedf8 = v22978;

    // 0x18091026d: test r10d, 0xffffff
    *(bytes<0>*)<sym> = t742;

    // 0x180910277: and edx, eax
    *(bytes<0>*)<sym> = t743;

    // 0x180910279: add edx, r15d
    *(bytes<0>*)<sym> = t744;

    // 0x18091027c: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t745;
    *(uint8_t*)0x7fff001fedbe = t746;
    *(uint8_t*)0x7fff001fedbd = t747;
    *(uint8_t*)0x7fff001fedbc = t748;
    *(uint8_t*)0x7fff001fedbb = t749;
    *(uint8_t*)0x7fff001fedba = t750;
    *(uint8_t*)0x7fff001fedb9 = t751;
    *(uint64_t*)0x7fff001fedb8 = v23016;

    // 0x180910283: and r15d, r12d
    *(bytes<0>*)<sym> = t752;

    // 0x180910286: shr r15d, 0xf
    *(bytes<0>*)<sym> = t753;

    // 0x18091028a: mov r12d, ebx
    *(bytes<0>*)<sym> = t754;

    // 0x180910290: mov edx, ebx
    *(bytes<0>*)<sym> = t754;
```
