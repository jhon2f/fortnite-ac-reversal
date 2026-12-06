# Devirtualized pseudocode — chain bdll_180406f82

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180406f82` |
| seed | `0x9ceaea98b19bbf22` |
| insns_emulated | `4000` |
| expected_insns | `1614` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7e28314bc595f1d0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1541 |
| raw mem_writes | 6222 |
| stmts after lifting | 7763 |
| constant-only writes before fold | 6641 |
| constant-only writes after fold  | 6641 |
| byte-stores coalesced | 166 |
| stmts killed by DCE | 5953 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x49f457e3eee7e2ce
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0x7e28314bc595f1d2
```

## CSE common sub-expressions

```
    t1 = (v4703 ^ v4699)
    t2 = (v4705 * v4699)
    t3 = (v4716 >> 0x3c)
    t4 = (v4725 >> 0x20)
    t5 = (v4727 >> (zext<64>(extract<7:0>(v4718)) & 0x3f))
    t6 = (v4734 ^ v4712)
    t7 = (v4776 * v4699)
    t8 = (v4789 ^ v4787)
    t9 = (v4791 * v4787)
   t10 = (v4802 >> 0x3c)
   t11 = (v4811 >> 0x20)
   t12 = (v4813 >> (zext<64>(extract<7:0>(v4804)) & 0x3f))
   t13 = (v4820 ^ v4798)
   t14 = (v4827 * v4787)
   t15 = (v4783 ^ v4834)
   t16 = (v4935 ^ v4933)
   t17 = (v4937 * v4933)
   t18 = (v4948 >> 0x3c)
   t19 = (v4957 >> 0x20)
   t20 = (v4959 >> (zext<64>(extract<7:0>(v4950)) & 0x3f))
   t21 = (v4966 ^ v4944)
   t22 = (v4973 * v4933)
   t23 = (v4980 ^ v4834)
   t24 = concat(0x0, ((v4999 == 1) ? 0x1 : 0x0))
   t25 = (v5009 ^ v5007)
   t26 = (v5011 * v5007)
   t27 = (v5022 >> 0x3c)
   t28 = (v5031 >> 0x20)
   t29 = (v5033 >> (zext<64>(extract<7:0>(v5024)) & 0x3f))
   t30 = (v5040 ^ v5018)
   t31 = (v5047 * v5007)
   t32 = (v5054 ^ v4834)
   t33 = concat(extract<63:8>(v5058), ((v5073 == 1) ? 0x1 : 0x0))
   t34 = (v5083 ^ v5081)
   t35 = (v5085 * v5081)
   t36 = (v5096 >> 0x3c)
   t37 = (v5107 >> 0x20)
   t38 = (v5109 >> (zext<64>(extract<7:0>(v5098)) & 0x3f))
   t39 = (v5116 ^ v5092)
   t40 = (v5123 * v5081)
   t41 = (v5130 ^ v4834)
   t42 = (v5152 - v4670)
   t43 = (v5178 + v5170)
   t44 = concat(0x0, (((v4999 == 1) ? 0x1 : 0x0) & ((v4927 == 1) ? 0x1 : 0x0)))
   t45 = concat(0x0, ((((v4999 == 1) ? 0x1 : 0x0) & ((v4927 == 1) ? 0x1 : 0x0)) & ((v5073 == 1) ? 0x1 : 0x0)))
   t46 = zext<?>(v5237)
   t47 = (v5540 + v3431)
   t48 = (v5542 + v5536)
   t49 = concat(0x0, ((v5073 == 1) ? 0x1 : 0x0))
   t50 = concat(0x0, (((v5073 == 1) ? 0x1 : 0x0) & ((v4927 == 1) ? 0x1 : 0x0)))
   t51 = concat(0x0, ((((v5073 == 1) ? 0x1 : 0x0) & ((v4927 == 1) ? 0x1 : 0x0)) & ((v4999 == 1) ? 0x1 : 0x0)))
   t52 = zext<?>(v6025)
   t53 = (v6587 + v5134)
   t54 = zext<?>(v6618)
   t55 = zext<?>(v6621)
   t56 = zext<?>(v6646)
   t57 = (v6595 >> 0x20)
   t58 = zext<?>(v6755)
   t59 = (v7197 - v7154)
   t60 = (v7207 - v7171)
   t61 = (v7217 + v7209)
   t62 = (v7171 + v7154)
   t63 = (v7372 ^ v7370)
   t64 = (v7374 * v7370)
   t65 = (v7385 >> 0x3c)
   t66 = (v7394 >> 0x20)
   t67 = (v7396 >> (zext<64>(extract<7:0>(v7387)) & 0x3f))
   t68 = (v7403 ^ v7381)
   t69 = (v7421 * v7370)
   t70 = (v7434 ^ v7432)
   t71 = (v7436 * v7432)
   t72 = (v7447 >> 0x3c)
   t73 = (v7456 >> 0x20)
   t74 = (v7458 >> (zext<64>(extract<7:0>(v7449)) & 0x3f))
   t75 = (v7465 ^ v7443)
   t76 = (v7472 * v7432)
   t77 = (v7428 ^ v7479)
   t78 = (v7492 ^ v7490)
   t79 = (v7494 * v7490)
   t80 = (v7505 >> 0x3c)
   t81 = (v7514 >> 0x20)
   t82 = (v7516 >> (zext<64>(extract<7:0>(v7507)) & 0x3f))
   t83 = (v7530 ^ v7483)
   t84 = (v7523 ^ v7501)
   t85 = (v7539 * v7490)
   t86 = (v7546 ^ v7479)
   t87 = (v7557 ^ v7550)
   t88 = (v7559 | v7532)
   t89 = (v7575 ^ v7573)
   t90 = (v7577 * v7573)
   t91 = (v7588 >> 0x3c)
   t92 = (v7597 >> 0x20)
   t93 = (v7599 >> (zext<64>(extract<7:0>(v7590)) & 0x3f))
   t94 = (v7606 ^ v7584)
   t95 = (v7613 * v7573)
   t96 = (v7620 ^ v7479)
   t97 = (v7631 ^ v7624)
   t98 = (v7633 | v7566)
   t99 = concat(0x0, ((v7704 == 1) ? 0x1 : 0x0))
  t100 = (v7199 - v7817)
  t101 = (v7832 + v7824)
  t102 = (v7817 + v7154)
  t103 = (v7361 ^ v8162)
  t104 = (v8164 * v8162)
  t105 = (v8175 >> 0x3c)
  t106 = (v8184 >> 0x20)
  t107 = (v8186 >> (zext<64>(extract<7:0>(v8177)) & 0x3f))
  t108 = (v8193 ^ v8171)
  t109 = (v8218 * v8162)
  t110 = (v8225 ^ v7479)
  t111 = (v8283 + v8275)
  t112 = (v8338 ^ v8336)
  t113 = (v8340 * v8336)
  t114 = (v8351 >> 0x3c)
  t115 = (v8360 >> 0x20)
  t116 = (v8362 >> (zext<64>(extract<7:0>(v8353)) & 0x3f))
  t117 = (v8369 ^ v8347)
  t118 = (v8384 * v8336)
  t119 = (v8397 ^ v8395)
  t120 = (v8399 * v8395)
  t121 = (v8410 >> 0x3c)
  t122 = (v8419 >> 0x20)
  t123 = (v8421 >> (zext<64>(extract<7:0>(v8412)) & 0x3f))
  t124 = (v8428 ^ v8406)
  t125 = (v8435 * v8395)
  t126 = (v8391 ^ v8442)
  t127 = (v8511 ^ v8504)
  t128 = concat(0x4c766c11e15e7d, ((v8518 == 1) ? 0x1 : 0x0))
  t129 = (v8539 ^ v8537)
  t130 = (v8541 * v8537)
  t131 = (v8552 >> 0x3c)
  t132 = (v8561 >> 0x20)
  t133 = (v8563 >> (zext<64>(extract<7:0>(v8554)) & 0x3f))
  t134 = (v8570 ^ v8548)
  t135 = (v8577 * v8537)
  t136 = (v8584 ^ v8442)
  t137 = (v8595 ^ v8588)
  t138 = concat(0x7fff001fee, ((v8602 == 1) ? 0x1 : 0x0))
  t139 = (v8623 ^ v8621)
  t140 = (v8625 * v8621)
  t141 = (v8636 >> 0x3c)
  t142 = (v8645 >> 0x20)
  t143 = (v8647 >> (zext<64>(extract<7:0>(v8638)) & 0x3f))
  t144 = (v8654 ^ v8632)
  t145 = (v8661 * v8621)
  t146 = (v8668 ^ v8442)
  t147 = (v8679 ^ v8672)
  t148 = concat(extract<63:8>(v8672), ((v8686 == 1) ? 0x1 : 0x0))
  t149 = (v8334 ^ v8705)
  t150 = (v8707 * v8705)
  t151 = (v8718 >> 0x3c)
  t152 = (v8727 >> 0x20)
  t153 = (v8729 >> (zext<64>(extract<7:0>(v8720)) & 0x3f))
  t154 = (v8736 ^ v8714)
  t155 = (v8743 * v8705)
  t156 = (v8750 ^ v8442)
  t157 = (v8790 + v8782)
  t158 = zext<?>(v8800)
  t159 = concat(extract<63:8>(v8801), (((v8602 == 1) ? 0x1 : 0x0) & ((v8518 == 1) ? 0x1 : 0x0)))
  t160 = concat(extract<63:8>(v8801), ((((v8602 == 1) ? 0x1 : 0x0) & ((v8518 == 1) ? 0x1 : 0x0)) & ((v8686 == 1) ? 0x1 : 0x0)))
  t161 = zext<?>(v8818)
  t162 = (v9597 * v9589)
  t163 = (v9719 | v8513)
  t164 = (v9721 | v8597)
  t165 = concat(extract<63:8>(v9766), ((v9762 == 0) ? 0x1 : 0x0))
  t166 = concat(extract<63:8>(v9766), (((v9762 == 0) ? 0x1 : 0x0) | 0x1))
  t167 = concat(extract<63:8>(v9766), ((((v9762 == 0) ? 0x1 : 0x0) | 0x1) & 0x21))
  t168 = zext<?>(v9794)
  t169 = (v9675 * v9797)
  t170 = (v9797 * v9663)
  t171 = (v9808 + v9659)
  t172 = (v9804 + zext<?>(v9814))
  t173 = (v10008 - v10001)
  t174 = (v10018 + v10010)
  t175 = (v10059 - v9971)
  t176 = (v10073 - v9971)
  t177 = zext<?>(v10129)
  t178 = zext<?>(v10132)
  t179 = zext<?>(v10142)
  t180 = zext<?>(v10145)
  t181 = (v10153 >> 0x19)
  t182 = zext<?>(v10162)
  t183 = zext<?>(v10165)
  t184 = (v10173 >> 0x19)
  t185 = concat(0x0, (((~(v10191) & ~(v10195)) == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v10199)
  t187 = zext<?>(v10208)
  t188 = zext<?>(v10217)
  t189 = (v10209 << 0x19)
  t190 = (v10146 | v10225)
  t191 = (v10140 >> 0x32)
  t192 = (v10246 >> 0x32)
  t193 = zext<?>(v10255)
  t194 = concat(0x0, (((~(v10273) & ~(v10277)) == 1) ? 0x1 : 0x0))
  t195 = concat(0x0, ((v10380 == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v10384)
  t197 = zext<?>(v10392)
  t198 = zext<?>(v10400)
  t199 = (v10409 & v10232)
  t200 = (v10401 << 0x32)
  t201 = (v10411 | v10418)
  t202 = (v10432 * v10425)
  t203 = (v10434 - v10438)
  t204 = concat(0x0, ((v8686 == 1) ? 0x1 : 0x0))
  t205 = concat(0x0, (((v8686 == 1) ? 0x1 : 0x0) & ((v8518 == 1) ? 0x1 : 0x0)))
  t206 = concat(0x0, ((((v8686 == 1) ? 0x1 : 0x0) & ((v8518 == 1) ? 0x1 : 0x0)) & ((v8602 == 1) ? 0x1 : 0x0)))
  t207 = zext<?>(v10711)
  t208 = (v10789 + v8229)
  t209 = (v10839 + v10837)
  t210 = zext<?>(v11118)
  t211 = extract<63:56>(v2059)
  t212 = extract<55:48>(v2059)
  t213 = extract<47:40>(v2059)
  t214 = extract<39:32>(v2059)
  t215 = extract<31:24>(v2059)
  t216 = extract<23:16>(v2059)
  t217 = extract<15:8>(v2059)
  t218 = extract<63:56>(v2050)
  t219 = extract<55:48>(v2050)
  t220 = extract<47:40>(v2050)
  t221 = extract<39:32>(v2050)
  t222 = extract<31:24>(v2050)
  t223 = extract<23:16>(v2050)
  t224 = extract<15:8>(v2050)
  t225 = extract<63:56>(v2056)
  t226 = extract<55:48>(v2056)
  t227 = extract<47:40>(v2056)
  t228 = extract<39:32>(v2056)
  t229 = extract<31:24>(v2056)
  t230 = extract<23:16>(v2056)
  t231 = extract<15:8>(v2056)
  t232 = extract<63:56>(v2048)
  t233 = extract<55:48>(v2048)
  t234 = extract<47:40>(v2048)
  t235 = extract<39:32>(v2048)
  t236 = extract<31:24>(v2048)
  t237 = extract<23:16>(v2048)
  t238 = extract<15:8>(v2048)
  t239 = extract<63:56>(v2049)
  t240 = extract<55:48>(v2049)
  t241 = extract<47:40>(v2049)
  t242 = extract<39:32>(v2049)
  t243 = extract<31:24>(v2049)
  t244 = extract<23:16>(v2049)
  t245 = extract<15:8>(v2049)
  t246 = extract<63:56>(v2055)
  t247 = extract<55:48>(v2055)
  t248 = extract<47:40>(v2055)
  t249 = extract<39:32>(v2055)
  t250 = extract<31:24>(v2055)
  t251 = extract<23:16>(v2055)
  t252 = extract<15:8>(v2055)
  t253 = extract<63:56>(v2054)
  t254 = extract<55:48>(v2054)
  t255 = extract<47:40>(v2054)
  t256 = extract<39:32>(v2054)
  t257 = extract<31:24>(v2054)
  t258 = extract<23:16>(v2054)
  t259 = extract<15:8>(v2054)
  t260 = extract<63:56>(v2051)
  t261 = extract<55:48>(v2051)
  t262 = extract<47:40>(v2051)
  t263 = extract<39:32>(v2051)
  t264 = extract<31:24>(v2051)
  t265 = extract<23:16>(v2051)
  t266 = extract<15:8>(v2051)
  t267 = extract<63:56>(v2247)
  t268 = extract<55:48>(v2247)
  t269 = extract<47:40>(v2247)
  t270 = extract<39:32>(v2247)
  t271 = extract<31:24>(v2247)
  t272 = extract<23:16>(v2247)
  t273 = extract<15:8>(v2247)
  t274 = extract<63:56>(v2058)
  t275 = extract<55:48>(v2058)
  t276 = extract<47:40>(v2058)
  t277 = extract<39:32>(v2058)
  t278 = extract<31:24>(v2058)
  t279 = extract<23:16>(v2058)
  t280 = extract<15:8>(v2058)
  t281 = extract<63:56>(v2053)
  t282 = extract<55:48>(v2053)
  t283 = extract<47:40>(v2053)
  t284 = extract<39:32>(v2053)
  t285 = extract<31:24>(v2053)
  t286 = extract<23:16>(v2053)
  t287 = extract<15:8>(v2053)
  t288 = extract<63:56>(v2057)
  t289 = extract<55:48>(v2057)
  t290 = extract<47:40>(v2057)
  t291 = extract<39:32>(v2057)
  t292 = extract<31:24>(v2057)
  t293 = extract<23:16>(v2057)
  t294 = extract<15:8>(v2057)
  t295 = extract<63:56>(v3405)
  t296 = extract<55:48>(v3405)
  t297 = extract<47:40>(v3405)
  t298 = extract<39:32>(v3405)
  t299 = extract<31:24>(v3405)
  t300 = extract<23:16>(v3405)
  t301 = extract<15:8>(v3405)
  t302 = extract<63:56>(v3418)
  t303 = extract<55:48>(v3418)
  t304 = extract<47:40>(v3418)
  t305 = extract<39:32>(v3418)
  t306 = extract<31:24>(v3418)
  t307 = extract<23:16>(v3418)
  t308 = extract<15:8>(v3418)
  t309 = extract<63:56>(v3431)
  t310 = extract<55:48>(v3431)
  t311 = extract<47:40>(v3431)
  t312 = extract<39:32>(v3431)
  t313 = extract<31:24>(v3431)
  t314 = extract<23:16>(v3431)
  t315 = extract<15:8>(v3431)
  t316 = (v4912 - v4919)
  t317 = ((v4927 == 1) ? 0x1 : 0x0)
  t318 = (v4984 - v4991)
  t319 = ((v4999 == 1) ? 0x1 : 0x0)
  t320 = (v5058 - v5065)
  t321 = ((v5073 == 1) ? 0x1 : 0x0)
  t322 = extract<63:56>(v5134)
  t323 = extract<55:48>(v5134)
  t324 = extract<47:40>(v5134)
  t325 = extract<39:32>(v5134)
  t326 = extract<31:24>(v5134)
  t327 = extract<23:16>(v5134)
  t328 = extract<15:8>(v5134)
  t329 = ((((v4999 == 1) ? 0x1 : 0x0) & ((v4927 == 1) ? 0x1 : 0x0)) & ((v5073 == 1) ? 0x1 : 0x0))
  t330 = zext<?>(v5236)
  t331 = extract<63:56>(v5382)
  t332 = extract<55:48>(v5382)
  t333 = extract<47:40>(v5382)
  t334 = extract<39:32>(v5382)
  t335 = extract<31:24>(v5382)
  t336 = extract<23:16>(v5382)
  t337 = extract<15:8>(v5382)
  t338 = ((((v5073 == 1) ? 0x1 : 0x0) & ((v4927 == 1) ? 0x1 : 0x0)) & ((v4999 == 1) ? 0x1 : 0x0))
  t339 = zext<?>(v6024)
  t340 = extract<31:0>(v6595)
  t341 = (v6618 - 0xcc5cddf7)
  t342 = (v6621 - 0x12d1abed)
  t343 = (0xb25778bb + extract<31:0>(v6736))
  t344 = extract<63:56>(v7112)
  t345 = extract<55:48>(v7112)
  t346 = extract<47:40>(v7112)
  t347 = extract<39:32>(v7112)
  t348 = extract<31:24>(v7112)
  t349 = extract<23:16>(v7112)
  t350 = extract<15:8>(v7112)
  t351 = extract<63:56>(v7300)
  t352 = extract<55:48>(v7300)
  t353 = extract<47:40>(v7300)
  t354 = extract<39:32>(v7300)
  t355 = extract<31:24>(v7300)
  t356 = extract<23:16>(v7300)
  t357 = extract<15:8>(v7300)
  t358 = extract<63:56>(v7854)
  t359 = extract<55:48>(v7854)
  t360 = extract<47:40>(v7854)
  t361 = extract<39:32>(v7854)
  t362 = extract<31:24>(v7854)
  t363 = extract<23:16>(v7854)
  t364 = extract<15:8>(v7854)
  t365 = extract<63:56>(v8229)
  t366 = extract<55:48>(v8229)
  t367 = extract<47:40>(v8229)
  t368 = extract<39:32>(v8229)
  t369 = extract<31:24>(v8229)
  t370 = extract<23:16>(v8229)
  t371 = extract<15:8>(v8229)
  t372 = extract<63:56>(v8513)
  t373 = extract<55:48>(v8513)
  t374 = extract<47:40>(v8513)
  t375 = extract<39:32>(v8513)
  t376 = extract<31:24>(v8513)
  t377 = extract<23:16>(v8513)
  t378 = extract<15:8>(v8513)
  t379 = ((v8518 == 1) ? 0x1 : 0x0)
  t380 = extract<63:56>(v8597)
  t381 = extract<55:48>(v8597)
  t382 = extract<47:40>(v8597)
  t383 = extract<39:32>(v8597)
  t384 = extract<31:24>(v8597)
  t385 = extract<23:16>(v8597)
  t386 = extract<15:8>(v8597)
  t387 = ((v8602 == 1) ? 0x1 : 0x0)
  t388 = extract<63:56>(v8681)
  t389 = extract<55:48>(v8681)
  t390 = extract<47:40>(v8681)
  t391 = extract<39:32>(v8681)
  t392 = extract<31:24>(v8681)
  t393 = extract<23:16>(v8681)
  t394 = extract<15:8>(v8681)
  t395 = ((v8686 == 1) ? 0x1 : 0x0)
  t396 = extract<63:56>(v8754)
  t397 = extract<55:48>(v8754)
  t398 = extract<47:40>(v8754)
  t399 = extract<39:32>(v8754)
  t400 = extract<31:24>(v8754)
  t401 = extract<23:16>(v8754)
  t402 = extract<15:8>(v8754)
  t403 = extract<31:0>(v8615)
  t404 = ((((v8602 == 1) ? 0x1 : 0x0) & ((v8518 == 1) ? 0x1 : 0x0)) & ((v8686 == 1) ? 0x1 : 0x0))
  t405 = zext<?>(v8817)
  t406 = extract<63:56>(v9178)
  t407 = extract<55:48>(v9178)
  t408 = extract<47:40>(v9178)
  t409 = extract<39:32>(v9178)
  t410 = extract<31:24>(v9178)
  t411 = extract<23:16>(v9178)
  t412 = extract<15:8>(v9178)
  t413 = extract<63:56>(v9230)
  t414 = extract<55:48>(v9230)
  t415 = extract<47:40>(v9230)
  t416 = extract<39:32>(v9230)
  t417 = extract<31:24>(v9230)
  t418 = extract<23:16>(v9230)
  t419 = extract<15:8>(v9230)
  t420 = extract<63:56>(v9243)
  t421 = extract<55:48>(v9243)
  t422 = extract<47:40>(v9243)
  t423 = extract<39:32>(v9243)
  t424 = extract<31:24>(v9243)
  t425 = extract<23:16>(v9243)
  t426 = extract<15:8>(v9243)
  t427 = extract<63:56>(v9256)
  t428 = extract<55:48>(v9256)
  t429 = extract<47:40>(v9256)
  t430 = extract<39:32>(v9256)
  t431 = extract<31:24>(v9256)
  t432 = extract<23:16>(v9256)
  t433 = extract<15:8>(v9256)
  t434 = extract<63:56>(v9269)
  t435 = extract<55:48>(v9269)
  t436 = extract<47:40>(v9269)
  t437 = extract<39:32>(v9269)
  t438 = extract<31:24>(v9269)
  t439 = extract<23:16>(v9269)
  t440 = extract<15:8>(v9269)
  t441 = ((((v9762 == 0) ? 0x1 : 0x0) | 0x1) & 0x21)
  t442 = zext<?>(v9793)
  t443 = extract<63:56>(v9820)
  t444 = extract<55:48>(v9820)
  t445 = extract<47:40>(v9820)
  t446 = extract<39:32>(v9820)
  t447 = extract<31:24>(v9820)
  t448 = extract<23:16>(v9820)
  t449 = extract<15:8>(v9820)
  t450 = extract<31:0>(v10127)
  t451 = (v10129 & 0x1ffffff)
  t452 = extract<31:0>((v10140 + v10127))
  t453 = (v10142 & 0x1ffffff)
  t454 = extract<31:0>(v10155)
  t455 = (v10162 & 0x1ffffff)
  t456 = (v10132 - v10145)
  t457 = (extract<31:0>(v10175) + extract<31:0>(v10197))
  t458 = (extract<31:0>(v10155) + v10199)
  t459 = (0x1ffffff & v10208)
  t460 = (extract<31:0>(v10248) + extract<31:0>(v10239))
  t461 = (v10165 - v10217)
  t462 = extract<63:56>(v10305)
  t463 = extract<55:48>(v10305)
  t464 = extract<47:40>(v10305)
  t465 = extract<39:32>(v10305)
  t466 = extract<31:24>(v10305)
  t467 = extract<23:16>(v10305)
  t468 = extract<15:8>(v10305)
  t469 = extract<63:56>(v9812)
  t470 = extract<55:48>(v9812)
  t471 = extract<47:40>(v9812)
  t472 = extract<39:32>(v9812)
  t473 = extract<31:24>(v9812)
  t474 = extract<23:16>(v9812)
  t475 = extract<15:8>(v9812)
  t476 = (v10199 & 0x1ffffff)
  t477 = (extract<31:0>(v10382) & extract<31:0>(v10197))
  t478 = (v10384 | extract<31:0>(v10366))
  t479 = (v10392 + v10255)
  t480 = extract<63:56>(v10454)
  t481 = extract<55:48>(v10454)
  t482 = extract<47:40>(v10454)
  t483 = extract<39:32>(v10454)
  t484 = extract<31:24>(v10454)
  t485 = extract<23:16>(v10454)
  t486 = extract<15:8>(v10454)
  t487 = ((((v8686 == 1) ? 0x1 : 0x0) & ((v8518 == 1) ? 0x1 : 0x0)) & ((v8602 == 1) ? 0x1 : 0x0))
  t488 = zext<?>(v10710)
  t489 = concat(v10308, v10309, v10310, v10311, v10312, v10313, v10314, v10315, v10319, v10320, v10321, v10322, v10323, v10324, v10325, v10326)
  t490 = extract<63:56>(v11139)
  t491 = extract<55:48>(v11139)
  t492 = extract<47:40>(v11139)
  t493 = extract<39:32>(v11139)
  t494 = extract<31:24>(v11139)
  t495 = extract<23:16>(v11139)
  t496 = extract<15:8>(v11139)
  t497 = extract<63:56>(v11151)
  t498 = extract<55:48>(v11151)
  t499 = extract<47:40>(v11151)
  t500 = extract<39:32>(v11151)
  t501 = extract<31:24>(v11151)
  t502 = extract<23:16>(v11151)
  t503 = extract<15:8>(v11151)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1813cb358: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18113b180: mov rbp, rsp
    rbp = v2783;

    // 0x18113b18a: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x18113b18f: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x18113b1ae: mov rsi, rcx
    rsi = v2820;

    // 0x18113b1ee: mov r11, qword ptr [r12 + 0x198]
    r11 = v2729;

    // 0x18113b22d: add rax, rdx
    rax = v2961;

    // 0x18113b254: add rdx, rdi
    rdx = v3008;

    // 0x18113b264: mov r9, rsi
    r9 = v3024;

    // 0x18113b26e: mov rcx, r9
    rcx = v3037;

    // 0x18113b275: mov rdi, r9
    rdi = v3037;

    // 0x18113b289: mov r11, rsi
    r11 = v3024;

    // 0x18113b293: mov rcx, r11
    rcx = v3077;

    // 0x18113b29a: mov rbx, r11
    rbx = v3077;

    // 0x18113b2b2: mov r14, rbx
    r14 = v3124;

    // 0x18113b2bf: mov r9, rsi
    r9 = v3024;

    // 0x18113b2c9: mov rcx, r9
    rcx = v3141;

    // 0x18113b2d0: mov r10, r9
    r10 = v3141;

    // 0x18113b2ee: mov rbx, rsi
    rbx = v3024;

    // 0x18113b2f8: mov rcx, rbx
    rcx = v3199;

    // 0x18113b2ff: mov r8, rbx
    r8 = v3199;

    // 0x18113b331: mov rcx, rsi
    rcx = v3264;

    // 0x18113b338: mov r11, rsi
    r11 = v3264;

    // 0x18113b38c: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18113b394: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x18113b39d: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18113b3a9: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18113b3c3: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18113b425: mov rsi, rax
    rsi = v3511;

    // 0x18113b428: mov rcx, rax
    rcx = v3511;

    // 0x18113b43b: mov rax, r12
    rax = v3507;

    // 0x18113b43e: sub rax, rsi
    rax = v3554;

    // 0x18113b441: mov r9, rsi
    r9 = v3533;

    // 0x18113b455: mov rdi, r13
    rdi = v2807;

    // 0x18113b473: sub rsi, r8
    rsi = v3623;

    // 0x18113b476: imul rsi, rdx
    rsi = v3625;

    // 0x18113b47a: mov r15, r12
    r15 = v3507;

    // 0x18113b481: mov rdx, r9
    rdx = v3564;

    // 0x18113b49e: or r15, rax
    r15 = v3577;

    // 0x18113b4ab: mov rdx, r15
    rdx = v3702;

    // 0x18113b4ae: xor rdx, rax
    rdx = v3709;

    // 0x18113b4b5: mov rcx, rdx
    rcx = v3720;

    // 0x18113b4bc: mov r9, rdx
    r9 = v3720;

    // 0x18113b4cd: mov r10, r9
    r10 = v3756;

    // 0x18113b4da: mov r9, r15
    r9 = v3702;

    // 0x18113b4dd: xor r9, rdx
    r9 = v3762;

    // 0x18113b4e4: mov rcx, r9
    rcx = v3773;

    // 0x18113b4eb: mov rax, r9
    rax = v3773;

    // 0x18113b4fc: add rsi, r8
    rsi = v3633;

    // 0x18113b4ff: mov rcx, r10
    rcx = v3760;

    // 0x18113b526: mov r8, r15
    r8 = v3702;

    // 0x18113b529: xor r8, rdx
    r8 = v3859;

    // 0x18113b530: mov rcx, r8
    rcx = v3870;

    // 0x18113b537: mov r10, r8
    r10 = v3870;

    // 0x18113b57a: mov r8, r15
    r8 = v3702;

    // 0x18113b57d: xor r8, rdx
    r8 = v3965;

    // 0x18113b584: mov rcx, r8
    rcx = v3976;

    // 0x18113b58b: mov r10, r8
    r10 = v3976;

    // 0x18113b5cf: mov r8, r15
    r8 = v3702;

    // 0x18113b5d2: xor r8, rdx
    r8 = v4071;

    // 0x18113b5d9: mov rcx, r8
    rcx = v4082;

    // 0x18113b5e0: mov r10, r8
    r10 = v4082;

    // 0x18113b626: mov r11, rax
    r11 = v4188;

    // 0x18113b633: mov r10, r12
    r10 = v3507;

    // 0x18113b636: xor r10, r8
    r10 = v4197;

    // 0x18113b63d: mov rcx, r10
    rcx = v4208;

    // 0x18113b644: mov rax, r10
    rax = v4208;

    // 0x18113b666: mov r8, r12
    r8 = v3507;

    // 0x18113b669: xor r8, rdx
    r8 = v4266;

    // 0x18113b670: mov rcx, r8
    rcx = v4277;

    // 0x18113b677: mov r10, r8
    r10 = v4277;

    // 0x18113b688: imul r9, r11
    r9 = v3851;

    // 0x18113b6b7: mov r8, r12
    r8 = v3507;

    // 0x18113b6ba: xor r8, rdx
    r8 = v4366;

    // 0x18113b6c1: mov rcx, r8
    rcx = v4377;

    // 0x18113b6c8: mov r10, r8
    r10 = v4377;

    // 0x18113b6fa: mov rbx, rcx
    rbx = v4460;

    // 0x18113b70e: mov r10, r12
    r10 = v3507;

    // 0x18113b711: xor r10, r8
    r10 = v4475;

    // 0x18113b718: mov rcx, r10
    rcx = v4486;

    // 0x18113b71f: mov r14, r10
    r14 = v4486;

    // 0x18113b755: mov r10, rcx
    r10 = v4562;

    // 0x18113b766: mov r8, r12
    r8 = v3507;

    // 0x18113b769: xor r8, rdx
    r8 = v4582;

    // 0x18113b770: mov rcx, r8
    rcx = v4593;

    // 0x18113b777: mov r14, r8
    r14 = v4593;

    // 0x18113b77e: shr r14, cl
    r14 = v4608;

    // 0x18113b7a2: add rdx, r9
    rdx = v4640;

    // 0x18113b7c6: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3405;

    // 0x18113b7ca: mov r13, rdi
    r13 = v4701;

    // 0x18113b7cd: xor r13, r9
    r13 = t1;

    // 0x18113b7d0: imul r13, r9
    r13 = t2;

    // 0x18113b7d4: mov rcx, r13
    rcx = v4712;

    // 0x18113b7d7: shr rcx, 0x3c
    rcx = t3;

    // 0x18113b7db: mov r14, r13
    r14 = v4712;

    // 0x18113b7de: shr r14, 0x20
    r14 = t4;

    // 0x18113b7e2: shr r14, cl
    r14 = t5;

    // 0x18113b7fd: sub rsi, r8
    rsi = v4760;

    // 0x18113b800: xor r14, r13
    r14 = t6;

    // 0x18113b803: imul r14, r9
    r14 = t7;

    // 0x18113b811: mov r13, rdi
    r13 = v4701;

    // 0x18113b814: xor r13, r9
    r13 = t8;

    // 0x18113b817: imul r13, r9
    r13 = t9;

    // 0x18113b81b: mov rcx, r13
    rcx = v4798;

    // 0x18113b81e: shr rcx, 0x3c
    rcx = t10;

    // 0x18113b822: mov rax, r13
    rax = v4798;

    // 0x18113b825: shr rax, 0x20
    rax = t11;

    // 0x18113b829: shr rax, cl
    rax = t12;

    // 0x18113b82c: xor rax, r13
    rax = t13;

    // 0x18113b82f: imul rax, r9
    rax = t14;

    // 0x18113b833: mov r9, qword ptr [rbp - 0x28]
    r9 = v2897;

    // 0x18113b864: xor r14, rax
    r14 = t15;

    // 0x18113b882: mov rbx, rdi
    rbx = v4701;

    // 0x18113b885: xor rbx, r14
    rbx = t16;

    // 0x18113b888: imul rbx, r14
    rbx = t17;

    // 0x18113b88c: mov rcx, rbx
    rcx = v4944;

    // 0x18113b88f: shr rcx, 0x3c
    rcx = t18;

    // 0x18113b893: mov r13, rbx
    r13 = v4944;

    // 0x18113b896: shr r13, 0x20
    r13 = t19;

    // 0x18113b89a: shr r13, cl
    r13 = t20;

    // 0x18113b89d: xor r13, rbx
    r13 = t21;

    // 0x18113b8a0: imul r13, r14
    r13 = t22;

    // 0x18113b8a4: xor r13, rax
    r13 = t23;

    // 0x18113b8b4: sete r10b
    r10 = t24;

    // 0x18113b8c6: mov r14, rdi
    r14 = v4701;

    // 0x18113b8c9: xor r14, rbx
    r14 = t25;

    // 0x18113b8cc: imul r14, rbx
    r14 = t26;

    // 0x18113b8d0: mov rcx, r14
    rcx = v5018;

    // 0x18113b8d3: shr rcx, 0x3c
    rcx = t27;

    // 0x18113b8d7: mov r13, r14
    r13 = v5018;

    // 0x18113b8da: shr r13, 0x20
    r13 = t28;

    // 0x18113b8de: shr r13, cl
    r13 = t29;

    // 0x18113b8e1: xor r13, r14
    r13 = t30;

    // 0x18113b8e4: imul r13, rbx
    r13 = t31;

    // 0x18113b8e8: xor r13, rax
    r13 = t32;

    // 0x18113b8f8: sete r13b
    r13 = t33;

    // 0x18113b90a: mov r9, rdi
    r9 = v4701;

    // 0x18113b90d: xor r9, rbx
    r9 = t34;

    // 0x18113b910: imul r9, rbx
    r9 = t35;

    // 0x18113b914: mov rcx, r9
    rcx = v5092;

    // 0x18113b917: shr rcx, 0x3c
    rcx = t36;

    // 0x18113b91b: mov r14, qword ptr [rbp - 0x70]
    r14 = v2673;

    // 0x18113b91f: mov rdi, r9
    rdi = v5092;

    // 0x18113b922: shr rdi, 0x20
    rdi = t37;

    // 0x18113b926: shr rdi, cl
    rdi = t38;

    // 0x18113b929: xor rdi, r9
    rdi = t39;

    // 0x18113b92c: imul rdi, rbx
    rdi = t40;

    // 0x18113b930: xor rdi, rax
    rdi = t41;

    // 0x18113b93a: mov rax, rdi
    rax = v5134;

    // 0x18113b93d: sub rax, rdx
    rax = t42;

    // 0x18113b940: sub rax, r8
    rax = v5154;

    // 0x18113b943: sub rax, rsi
    rax = v5162;

    // 0x18113b950: add rcx, rax
    rcx = t43;

    // 0x18113b957: add rdx, r8
    rdx = v5188;

    // 0x18113b95a: add rdx, rsi
    rdx = v5196;

    // 0x18113b96a: and r10b, byte ptr [rbp - 1]
    r10 = t44;

    // 0x18113b96e: and r10b, r13b
    r10 = t45;

    // 0x18113b971: movzx eax, r10b
    rax = t46;

    // 0x18113b97c: mov rdx, rax
    rdx = v5240;

    // 0x18113b983: add rsi, rcx
    rsi = v5214;

    // 0x18113b986: mov r8, rsi
    r8 = v5264;

    // 0x18113b997: mov rax, qword ptr [rbp - 0xd8]
    rax = v3418;

    // 0x18113b99e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3533;

    // 0x18113b9a5: sub rax, rdi
    rax = v5292;

    // 0x18113b9a8: mov r9, qword ptr [rbp - 0x58]
    r9 = v4890;

    // 0x18113b9ac: or r9, qword ptr [rbp - 0x80]
    r9 = v4741;

    // 0x18113b9b0: or r9, rdx
    r9 = v5251;

    // 0x18113b9ba: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2807;

    // 0x18113b9c3: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2922;

    // 0x18113b9d0: mov r13, rsi
    r13 = v5333;

    // 0x18113b9d6: mov r11, qword ptr [rbp - 0x60]
    r11 = v4237;

    // 0x18113b9e2: or rdx, r9
    rdx = v5364;

    // 0x18113b9e5: imul rdx, rax
    rdx = v5296;

    // 0x18113b9e9: add rdx, rdi
    rdx = v5378;

    // 0x18113b9fd: mov r8, r15
    r8 = v3702;

    // 0x18113ba00: xor r8, rdx
    r8 = v5412;

    // 0x18113ba07: mov rcx, r8
    rcx = v5423;

    // 0x18113ba0e: mov r10, r8
    r10 = v5423;

    // 0x18113ba29: xor r15, rdx
    r15 = v5463;

    // 0x18113ba30: mov rcx, r15
    rcx = v5472;

    // 0x18113ba37: mov r8, r15
    r8 = v5472;

    // 0x18113ba7e: add rdi, qword ptr [rbp - 0xe8]
    rdi = t47;

    // 0x18113ba85: add rdi, r8
    rdi = t48;

    // 0x18113ba88: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3941;

    // 0x18113ba8f: or rdx, qword ptr [rbp - 0xb0]
    rdx = v4162;

    // 0x18113baa4: mov rax, qword ptr [rbp - 0x78]
    rax = v3453;

    // 0x18113baa8: sub r10, rax
    r10 = v5569;

    // 0x18113bac5: sub rcx, r8
    rcx = v5589;

    // 0x18113bacc: sub r12, r8
    r12 = v3507;

    // 0x18113bacf: add r8, rcx
    r8 = v5603;

    // 0x18113bad2: sub r12, rcx
    r12 = v5607;

    // 0x18113bad5: add rcx, r10
    rcx = v5583;

    // 0x18113bad8: mov r10, qword ptr [rbp - 0x68]
    r10 = v4562;

    // 0x18113bae0: add rcx, r12
    rcx = v5641;

    // 0x18113baea: or r9, r13
    r9 = v5349;

    // 0x18113baed: or r9, r10
    r9 = v5639;

    // 0x18113baf0: or r9, qword ptr [rbp - 0xd0]
    r9 = v4047;

    // 0x18113baf7: or r9, rdx
    r9 = v5560;

    // 0x18113bb0b: add rdi, r9
    rdi = v5693;

    // 0x18113bb15: mov r13, r14
    r13 = v5105;

    // 0x18113bb18: add r8, r12
    r8 = v5641;

    // 0x18113bb1b: add rcx, r8
    rcx = v5728;

    // 0x18113bb28: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2807;

    // 0x18113bb2f: mov rax, qword ptr [rbp - 0xf0]
    rax = v3479;

    // 0x18113bb43: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3466;

    // 0x18113bb65: mov rax, qword ptr [rbp - 0xa8]
    rax = v4460;

    // 0x18113bb7c: mov r15, rax
    r15 = v5824;

    // 0x18113bb97: or rax, r9
    rax = v5857;

    // 0x18113bb9a: or rax, qword ptr [rbp - 0x18]
    rax = v5864;

    // 0x18113bb9e: or rax, r15
    rax = v5871;

    // 0x18113bba8: mul rdx
    rax = v5779;

    // 0x18113bbab: add rdx, r14
    rdx = v5892;

    // 0x18113bbb1: adc rdx, r8
    rdx = v5765;

    // 0x18113bbe3: mov al, byte ptr [rbp - 2]
    rax = t49;

    // 0x18113bbe6: and al, byte ptr [rbp - 1]
    rax = t50;

    // 0x18113bbe9: and al, byte ptr [rbp - 3]
    rax = t51;

    // 0x18113bbf1: mov r11, qword ptr [rbp - 0x28]
    r11 = v2897;

    // 0x18113bc06: movzx r14d, al
    r14 = t52;

    // 0x18113bc18: mov r15, rsi
    r15 = v6044;

    // 0x18113bc32: mov rax, qword ptr [rbp - 0x78]
    rax = v3453;

    // 0x18113bc65: mov r12, qword ptr [rbp - 0x58]
    r12 = v4890;

    // 0x18113bc7e: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2805;

    // 0x18113bc85: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3392;

    // 0x18113bcbb: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3515;

    // 0x18113bd04: mov rax, qword ptr [rbp - 0x28]
    rax = v2897;

    // 0x18113bd3b: mov rax, qword ptr [rbp - 0x70]
    rax = v2673;

    // 0x18113bd51: mov r15, rsi
    r15 = v6306;

    // 0x18113bd84: add r10, qword ptr [rbp - 0xc8]
    r10 = t53;

    // 0x18113bd92: mov ebx, r10d
    rbx = t54;

    // 0x18113bd95: sub ebx, r8d
    rbx = t55;

    // 0x18113bd9e: sub ebx, r11d
    rbx = t56;

    // 0x18113bdae: sub ebx, r11d
    rbx = t56;

    // 0x18113bdb4: mov r13, r12
    r13 = v6213;

    // 0x18113bdbb: sub ebx, r9d
    rbx = t56;

    // 0x18113bdc8: mov r12, rax
    r12 = v6499;

    // 0x18113bdd2: shr r10, 0x20
    r10 = t57;

    // 0x18113bde2: add ebx, r10d
    rbx = t58;

    // 0x18113bdfe: mov rax, qword ptr [rbp - 0x118]
    rax = v3823;

    // 0x18113be09: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3492;

    // 0x18113be13: mov rsi, rax
    rsi = v6797;

    // 0x18113be30: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4741;

    // 0x18113be38: add rcx, rax
    rcx = v6829;

    // 0x18113be8a: add rcx, rdx
    rcx = v6906;

    // 0x18113be8d: imul rcx, qword ptr [rbp - 0x88]
    rcx = v6908;

    // 0x18113bea5: imul rdi, qword ptr [rbp - 0x60]
    rdi = v6930;

    // 0x18113bebf: sub rdx, r8
    rdx = v6942;

    // 0x18113bed3: sub rdx, r9
    rdx = v6964;

    // 0x18113bee7: sub rdx, r10
    rdx = v6986;

    // 0x18113befc: add rax, qword ptr [rbp - 0x90]
    rax = v2805;

    // 0x18113bf09: add rax, r8
    rax = v7046;

    // 0x18113bf0c: add rax, r9
    rax = v7054;

    // 0x18113bf0f: add rax, r10
    rax = v7062;

    // 0x18113bf12: add rax, r11
    rax = v7070;

    // 0x18113bf30: pop rbp
    rbp = v2057;

    // 0x181109588: mov rbp, rsp
    rbp = v7117;

    // 0x181109592: mov r13, r12
    r13 = v6727;

    // 0x181109595: mov rdx, qword ptr [r12 + 0x170]
    rdx = v5736;

    // 0x1811095a4: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x1811095ac: mov rcx, qword ptr [r12 + 0x1a8]
    rcx = v6843;

    // 0x1811095e0: sub r10, r8
    r10 = t59;

    // 0x1811095e3: mov rcx, r10
    rcx = v7199;

    // 0x1811095e6: sub rcx, rsi
    rcx = t60;

    // 0x1811095f3: add rax, rcx
    rax = t61;

    // 0x1811095fa: add rsi, r8
    rsi = t62;

    // 0x1811095fd: mov rdi, rsi
    rdi = v7231;

    // 0x181109618: mov rsi, rcx
    rsi = v7243;

    // 0x18110961b: mov rbx, rcx
    rbx = v7243;

    // 0x181109625: xor rsi, rdx
    rsi = v7247;

    // 0x18110962c: mov rcx, rsi
    rcx = v7271;

    // 0x181109633: mov r11, rsi
    r11 = v7271;

    // 0x18110963d: add rdi, rax
    rdi = v7239;

    // 0x181109655: xor rbx, rdi
    rbx = v7330;

    // 0x18110965c: mov rcx, rbx
    rcx = v7339;

    // 0x181109663: mov rsi, rbx
    rsi = v7339;

    // 0x18110966a: mov r12, qword ptr [r12 + 0xa0]
    r12 = v2055;

    // 0x18110967f: mov r15, r12
    r15 = v7361;

    // 0x181109682: xor r15, r14
    r15 = t63;

    // 0x181109685: imul r15, r14
    r15 = t64;

    // 0x181109689: mov rcx, r15
    rcx = v7381;

    // 0x18110968c: shr rcx, 0x3c
    rcx = t65;

    // 0x181109690: mov rax, r15
    rax = v7381;

    // 0x181109693: shr rax, 0x20
    rax = t66;

    // 0x181109697: shr rax, cl
    rax = t67;

    // 0x1811096a1: xor rax, r15
    rax = t68;

    // 0x1811096a4: imul rax, r14
    rax = t69;

    // 0x1811096b2: mov r14, r12
    r14 = v7361;

    // 0x1811096b5: xor r14, rbx
    r14 = t70;

    // 0x1811096b8: imul r14, rbx
    r14 = t71;

    // 0x1811096bc: mov rcx, r14
    rcx = v7443;

    // 0x1811096bf: shr rcx, 0x3c
    rcx = t72;

    // 0x1811096c3: mov rdi, r14
    rdi = v7443;

    // 0x1811096c6: shr rdi, 0x20
    rdi = t73;

    // 0x1811096ca: shr rdi, cl
    rdi = t74;

    // 0x1811096cd: xor rdi, r14
    rdi = t75;

    // 0x1811096d0: imul rdi, rbx
    rdi = t76;

    // 0x1811096d4: xor rax, rdi
    rax = t77;

    // 0x1811096e1: mov r14, r12
    r14 = v7361;

    // 0x1811096e4: xor r14, rbx
    r14 = t78;

    // 0x1811096e7: imul r14, rbx
    r14 = t79;

    // 0x1811096eb: mov rcx, r14
    rcx = v7501;

    // 0x1811096ee: shr rcx, 0x3c
    rcx = t80;

    // 0x1811096f2: mov r15, r14
    r15 = v7501;

    // 0x1811096f5: shr r15, 0x20
    r15 = t81;

    // 0x1811096f9: shr r15, cl
    r15 = t82;

    // 0x181109706: xor rcx, rax
    rcx = t83;

    // 0x181109709: xor r15, r14
    r15 = t84;

    // 0x18110970c: imul r15, rbx
    r15 = t85;

    // 0x181109710: xor r15, rdi
    r15 = t86;

    // 0x18110971d: xor rax, r15
    rax = t87;

    // 0x181109720: or rax, rcx
    rax = t88;

    // 0x18110972d: mov r14, r12
    r14 = v7361;

    // 0x181109730: xor r14, rbx
    r14 = t89;

    // 0x181109733: imul r14, rbx
    r14 = t90;

    // 0x181109737: mov rcx, r14
    rcx = v7584;

    // 0x18110973a: shr rcx, 0x3c
    rcx = t91;

    // 0x18110973e: mov r15, r14
    r15 = v7584;

    // 0x181109741: shr r15, 0x20
    r15 = t92;

    // 0x181109745: shr r15, cl
    r15 = t93;

    // 0x181109748: xor r15, r14
    r15 = t94;

    // 0x18110974b: imul r15, rbx
    r15 = t95;

    // 0x18110974f: xor r15, rdi
    r15 = t96;

    // 0x18110975c: xor rcx, r15
    rcx = t97;

    // 0x181109769: mov r14, qword ptr [rbp - 0x50]
    r14 = v7156;

    // 0x18110978e: or rcx, rax
    rcx = t98;

    // 0x181109796: sete cl
    rcx = t99;

    // 0x1811097a4: mov rax, qword ptr [r13]
    rax = v5272;

    // 0x1811097d2: or rcx, rbx
    rcx = v7692;

    // 0x1811097ed: sub r10, rdx
    r10 = t100;

    // 0x1811097fa: add rax, r10
    rax = t101;

    // 0x181109801: add rdx, r8
    rdx = t102;

    // 0x181109804: add rdx, rax
    rdx = v7846;

    // 0x18110980e: add rcx, r11
    rcx = v7683;

    // 0x181109811: mov rdx, rcx
    rdx = v7873;

    // 0x181109832: mov r13, qword ptr [rbp - 0xa0]
    r13 = v7243;

    // 0x181109839: mov r10, r13
    r10 = v7906;

    // 0x18110983c: xor r10, r9
    r10 = v7904;

    // 0x181109843: mov rcx, r10
    rcx = v7917;

    // 0x18110984a: mov rax, r10
    rax = v7917;

    // 0x181109868: mov r10, r13
    r10 = v7906;

    // 0x18110986b: xor r10, r9
    r10 = v7964;

    // 0x181109872: mov rcx, r10
    rcx = v7975;

    // 0x181109879: mov r11, r10
    r11 = v7975;

    // 0x18110989a: mov r14, qword ptr [rbp - 0x30]
    r14 = v7139;

    // 0x18110989e: add r15, qword ptr [r14 + 0x40]
    r15 = v8024;

    // 0x1811098cb: mov r10, r13
    r10 = v7906;

    // 0x1811098ce: xor r10, r9
    r10 = v8085;

    // 0x1811098d5: mov rcx, r10
    rcx = v8096;

    // 0x1811098dc: mov r11, r10
    r11 = v8096;

    // 0x18110990c: xor r12, rsi
    r12 = t103;

    // 0x18110990f: imul r12, rsi
    r12 = t104;

    // 0x181109913: mov rcx, r12
    rcx = v8171;

    // 0x181109916: shr rcx, 0x3c
    rcx = t105;

    // 0x18110991a: mov r9, r12
    r9 = v8171;

    // 0x18110991d: shr r9, 0x20
    r9 = t106;

    // 0x181109921: shr r9, cl
    r9 = t107;

    // 0x18110992a: xor r9, r12
    r9 = t108;

    // 0x18110992d: imul r9, rsi
    r9 = t109;

    // 0x181109931: xor r9, rdi
    r9 = t110;

    // 0x181109934: mov rcx, r9
    rcx = v8229;

    // 0x18110994c: sub rax, r8
    rax = v8253;

    // 0x181109953: add rax, r8
    rax = v8249;

    // 0x181109956: sub rcx, rax
    rcx = v8236;

    // 0x181109963: add r13, rcx
    r13 = t111;

    // 0x181109975: mov r11, qword ptr [rbp - 0x50]
    r11 = v7156;

    // 0x181109995: mov rdx, qword ptr [r14 + 0x38]
    rdx = v2050;

    // 0x1811099a3: mov r8, rdx
    r8 = v8334;

    // 0x1811099a6: xor r8, rdi
    r8 = t112;

    // 0x1811099a9: imul r8, rdi
    r8 = t113;

    // 0x1811099ad: mov rcx, r8
    rcx = v8347;

    // 0x1811099b0: shr rcx, 0x3c
    rcx = t114;

    // 0x1811099b4: mov rsi, r8
    rsi = v8347;

    // 0x1811099b7: shr rsi, 0x20
    rsi = t115;

    // 0x1811099bb: shr rsi, cl
    rsi = t116;

    // 0x1811099be: add r13, rax
    r13 = v8267;

    // 0x1811099c1: xor rsi, r8
    rsi = t117;

    // 0x1811099c4: imul rsi, rdi
    rsi = t118;

    // 0x1811099d2: mov r8, rdx
    r8 = v8334;

    // 0x1811099d5: xor r8, rdi
    r8 = t119;

    // 0x1811099d8: imul r8, rdi
    r8 = t120;

    // 0x1811099dc: mov rcx, r8
    rcx = v8406;

    // 0x1811099df: shr rcx, 0x3c
    rcx = t121;

    // 0x1811099e3: mov rax, r8
    rax = v8406;

    // 0x1811099e6: shr rax, 0x20
    rax = t122;

    // 0x1811099ea: shr rax, cl
    rax = t123;

    // 0x1811099ed: xor rax, r8
    rax = t124;

    // 0x1811099f0: imul rax, rdi
    rax = t125;

    // 0x181109a09: sub rdi, r13
    rdi = v8464;

    // 0x181109a1a: mov rbx, rdi
    rbx = v8487;

    // 0x181109a21: xor rsi, rax
    rsi = t126;

    // 0x181109a2e: xor rcx, rsi
    rcx = t127;

    // 0x181109a38: sete r10b
    r10 = t128;

    // 0x181109a4a: mov rdi, rdx
    rdi = v8334;

    // 0x181109a4d: xor rdi, rsi
    rdi = t129;

    // 0x181109a50: imul rdi, rsi
    rdi = t130;

    // 0x181109a54: mov rcx, rdi
    rcx = v8548;

    // 0x181109a57: shr rcx, 0x3c
    rcx = t131;

    // 0x181109a5b: mov r8, rdi
    r8 = v8548;

    // 0x181109a5e: shr r8, 0x20
    r8 = t132;

    // 0x181109a62: shr r8, cl
    r8 = t133;

    // 0x181109a65: xor r8, rdi
    r8 = t134;

    // 0x181109a68: imul r8, rsi
    r8 = t135;

    // 0x181109a6c: xor r8, rax
    r8 = t136;

    // 0x181109a79: xor rcx, r8
    rcx = t137;

    // 0x181109a83: sete r14b
    r14 = t138;

    // 0x181109a95: mov rdi, rdx
    rdi = v8334;

    // 0x181109a98: xor rdi, rsi
    rdi = t139;

    // 0x181109a9b: imul rdi, rsi
    rdi = t140;

    // 0x181109a9f: mov rcx, rdi
    rcx = v8632;

    // 0x181109aa2: shr rcx, 0x3c
    rcx = t141;

    // 0x181109aa6: mov r8, rdi
    r8 = v8632;

    // 0x181109aa9: shr r8, 0x20
    r8 = t142;

    // 0x181109aad: shr r8, cl
    r8 = t143;

    // 0x181109ab0: xor r8, rdi
    r8 = t144;

    // 0x181109ab3: imul r8, rsi
    r8 = t145;

    // 0x181109ab7: xor r8, rax
    r8 = t146;

    // 0x181109ac4: xor rcx, r8
    rcx = t147;

    // 0x181109ace: sete r8b
    r8 = t148;

    // 0x181109ae0: xor rdx, rsi
    rdx = t149;

    // 0x181109ae3: imul rdx, rsi
    rdx = t150;

    // 0x181109ae7: mov rcx, rdx
    rcx = v8714;

    // 0x181109aea: shr rcx, 0x3c
    rcx = t151;

    // 0x181109aee: mov rdi, rdx
    rdi = v8714;

    // 0x181109af1: shr rdi, 0x20
    rdi = t152;

    // 0x181109af5: shr rdi, cl
    rdi = t153;

    // 0x181109af8: xor rdi, rdx
    rdi = t154;

    // 0x181109afb: imul rdi, rsi
    rdi = t155;

    // 0x181109aff: xor rdi, rax
    rdi = t156;

    // 0x181109b09: mov rax, rdi
    rax = v8754;

    // 0x181109b0c: sub rax, r13
    rax = v8772;

    // 0x181109b0f: sub rax, rbx
    rax = v8774;

    // 0x181109b1c: add r12, rax
    r12 = t157;

    // 0x181109b1f: mov eax, r14d
    rax = t158;

    // 0x181109b22: and al, r10b
    rax = t159;

    // 0x181109b25: and al, r8b
    rax = t160;

    // 0x181109b28: movzx eax, al
    rax = t161;

    // 0x181109b50: mov rax, qword ptr [rbp - 0x30]
    rax = v7139;

    // 0x181109b54: mov rcx, qword ptr [rax + 0x120]
    rcx = v5707;

    // 0x181109b65: mov rdx, rcx
    rdx = v8873;

    // 0x181109b68: mov r8, rcx
    r8 = v8873;

    // 0x181109b6b: xor rdx, rax
    rdx = v8875;

    // 0x181109b72: mov rcx, rdx
    rcx = v8888;

    // 0x181109b79: mov r9, rdx
    r9 = v8888;

    // 0x181109b8d: mov rdi, r8
    rdi = v8879;

    // 0x181109b90: xor rdi, rsi
    rdi = v8917;

    // 0x181109b97: mov rcx, rdi
    rcx = v8928;

    // 0x181109b9e: mov r10, rdi
    r10 = v8928;

    // 0x181109ba5: shr r10, cl
    r10 = v8943;

    // 0x181109bbb: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8487;

    // 0x181109bc3: add rdx, r13
    rdx = v8376;

    // 0x181109bd0: sub rdi, rdx
    rdi = v9000;

    // 0x181109bfc: mov rsi, r8
    rsi = v8879;

    // 0x181109bff: mov rbx, r8
    rbx = v8879;

    // 0x181109c02: xor rsi, rax
    rsi = v9046;

    // 0x181109c09: mov rcx, rsi
    rcx = v9059;

    // 0x181109c10: mov r10, rsi
    r10 = v9059;

    // 0x181109c42: mov rsi, r8
    rsi = v8879;

    // 0x181109c4c: xor rsi, rax
    rsi = v9125;

    // 0x181109c53: mov rcx, rsi
    rcx = v9147;

    // 0x181109c5a: mov r10, rsi
    r10 = v9147;

    // 0x181109c61: shr r10, cl
    r10 = v9162;

    // 0x181109c64: mov r8, qword ptr [rbp - 0x30]
    r8 = v7139;

    // 0x181109c68: mov rcx, qword ptr [r8 + 8]
    rcx = v2059;

    // 0x181109c86: mov rcx, qword ptr [r8 + 0x50]
    rcx = v2234;

    // 0x181109c91: mov rcx, qword ptr [r8 + 0x78]
    rcx = v5382;

    // 0x181109c99: mov rcx, qword ptr [r8 + 0x80]
    rcx = v2049;

    // 0x181109ca7: mov rcx, qword ptr [r8 + 0xb8]
    rcx = v2054;

    // 0x181109cb2: mov rcx, qword ptr [r8 + 0xf0]
    rcx = v2247;

    // 0x181109cd5: mov r8, qword ptr [rbp - 0x40]
    r8 = v7300;

    // 0x181109cd9: mov r11, qword ptr [rbp - 0x28]
    r11 = v7664;

    // 0x181109d11: xor rbx, r8
    rbx = v9365;

    // 0x181109d18: mov rcx, rbx
    rcx = v9374;

    // 0x181109d1f: mov r11, rbx
    r11 = v9374;

    // 0x181109d33: mov rcx, r11
    rcx = v9414;

    // 0x181109d36: sub rcx, r13
    rcx = v9421;

    // 0x181109d39: sub rcx, qword ptr [rbp - 0x10]
    rcx = v9423;

    // 0x181109d3d: sub rcx, r12
    rcx = v9431;

    // 0x181109d40: sub rcx, rdi
    rcx = v9439;

    // 0x181109d50: add rdx, qword ptr [rbp - 0xb0]
    rdx = v7739;

    // 0x181109d57: add rdx, rdi
    rdx = v9465;

    // 0x181109d70: mov rdi, rax
    rdi = v9493;

    // 0x181109d77: add rcx, r8
    rcx = v9483;

    // 0x181109d8f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7692;

    // 0x181109d96: or rcx, qword ptr [rbp - 0x98]
    rcx = v8474;

    // 0x181109d9d: mov r8, qword ptr [rbp - 0x70]
    r8 = v7710;

    // 0x181109da1: or r8, qword ptr [rbp - 0x88]
    r8 = v8821;

    // 0x181109dac: or r8, rcx
    r8 = v9548;

    // 0x181109daf: or r8, qword ptr [rbp - 0x68]
    r8 = v8200;

    // 0x181109db3: mov r10, qword ptr [rbp - 0x78]
    r10 = v9178;

    // 0x181109db7: lea rdx, [rax + r10]
    rdx = v9589;

    // 0x181109dc9: imul rdx, r10
    rdx = t162;

    // 0x181109dcd: add rdx, rax
    rdx = v9599;

    // 0x181109dd0: sub rdx, r8
    rdx = v9603;

    // 0x181109dd3: add r8, qword ptr [rbp - 0x28]
    r8 = v7664;

    // 0x181109dd7: mov rax, rdi
    rax = v9504;

    // 0x181109dda: or rax, qword ptr [rbp - 0x48]
    rax = v9010;

    // 0x181109de6: add r8, rdx
    r8 = v9647;

    // 0x181109de9: mov r12, qword ptr [rbp - 0x90]
    r12 = v7762;

    // 0x181109df0: mov rax, qword ptr [rbp - 0xb8]
    rax = v9204;

    // 0x181109dfa: mov r10, qword ptr [rbp - 0xc0]
    r10 = v9191;

    // 0x181109e01: mov r9, r10
    r9 = v9671;

    // 0x181109e0a: mov r13, qword ptr [rbp - 0x50]
    r13 = v7156;

    // 0x181109e1f: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8681;

    // 0x181109e26: or rdx, qword ptr [rbp - 0xf0]
    rdx = t163;

    // 0x181109e42: or rdx, qword ptr [rbp - 0xe0]
    rdx = t164;

    // 0x181109e53: mov rsi, qword ptr [rbp - 0x108]
    rsi = v7854;

    // 0x181109e5e: setne sil
    rsi = t165;

    // 0x181109e62: or r14, rdi
    r14 = v9696;

    // 0x181109e65: or sil, r15b
    rsi = t166;

    // 0x181109e68: and sil, bl
    rsi = t167;

    // 0x181109e6b: movzx esi, sil
    rsi = t168;

    // 0x181109e6f: or r14, rsi
    r14 = v9795;

    // 0x181109e72: imul r9, r14
    r9 = t169;

    // 0x181109e76: imul r14, rax
    r14 = t170;

    // 0x181109e7a: add r14, r12
    r14 = t171;

    // 0x181109e7d: adc r9, r10
    r9 = t172;

    // 0x181109e91: add rdi, rdi
    rdi = v9841;

    // 0x181109e9e: add rsi, rdx
    rsi = v9856;

    // 0x181109ea1: mov rbx, rsi
    rbx = v9858;

    // 0x181109ea4: sub rsi, rdi
    rsi = v9858;

    // 0x181109eb1: mov r12, rdx
    r12 = v9768;

    // 0x181109eba: mov rdi, rdx
    rdi = v9768;

    // 0x181109ee6: or rcx, qword ptr [rbp - 0x48]
    rcx = v9010;

    // 0x181109eea: or rcx, qword ptr [rbp - 0x10]
    rcx = v9493;

    // 0x181109eee: or rcx, qword ptr [rbp - 0x38]
    rcx = v9557;

    // 0x181109eff: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v9243;

    // 0x181109f06: sub rdx, rsi
    rdx = t173;

    // 0x181109f13: add r9, rdx
    r9 = t174;

    // 0x181109f23: mov rsi, rcx
    rsi = v9992;

    // 0x181109f26: or rsi, qword ptr [rbp - 0x68]
    rsi = v8200;

    // 0x181109f2e: add rdx, r9
    rdx = v10030;

    // 0x181109f31: mov rax, qword ptr [rbp - 0x58]
    rax = v9230;

    // 0x181109f35: sub rax, rdi
    rax = t175;

    // 0x181109f3c: mov r9, qword ptr [rbp - 0x60]
    r9 = v9256;

    // 0x181109f40: sub r9, rdi
    r9 = t176;

    // 0x181109f47: add rax, rdi
    rax = v9971;

    // 0x181109f4e: add r9, rdi
    r9 = v9971;

    // 0x181109f5a: mov rax, qword ptr [rbp - 0x80]
    rax = v9269;

    // 0x181109f5e: mov r15d, eax
    r15 = t177;

    // 0x181109f61: and r15d, ebx
    r15 = t178;

    // 0x181109f64: mov r10, qword ptr [rbp - 0x78]
    r10 = v9178;

    // 0x181109f68: lea edi, [r10 + rax]
    rdi = t179;

    // 0x181109f6c: and edi, ebx
    rdi = t180;

    // 0x181109f6e: mov r12, rax
    r12 = v10127;

    // 0x181109f71: shr r12, 0x19
    r12 = t181;

    // 0x181109f75: mov r13d, r12d
    r13 = t182;

    // 0x181109f78: and r13d, ebx
    r13 = t183;

    // 0x181109f7b: mov r9, r10
    r9 = v10140;

    // 0x181109f7e: shr r9, 0x19
    r9 = t184;

    // 0x181109f87: seta sil
    rsi = t185;

    // 0x181109f8b: add r9d, esi
    r9 = t186;

    // 0x181109f8e: add r12d, r9d
    r12 = t187;

    // 0x181109f91: and ebx, r12d
    rbx = t188;

    // 0x181109f94: shl r12, 0x19
    r12 = t189;

    // 0x181109f98: or rdi, r12
    rdi = t190;

    // 0x181109f9b: shr r10, 0x32
    r10 = t191;

    // 0x181109f9f: mov r15, rax
    r15 = v10127;

    // 0x181109fa2: shr r15, 0x32
    r15 = t192;

    // 0x181109fa6: add r15d, r10d
    r15 = t193;

    // 0x181109faf: mov r12, qword ptr [rbp - 0x30]
    r12 = v7139;

    // 0x181109fb3: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v9517;

    // 0x181109fc3: mov rax, qword ptr [rbp - 0x20]
    rax = v9820;

    // 0x181109fd1: mov rax, qword ptr [rbp - 0x58]
    rax = v10087;

    // 0x181109fe2: mov rax, qword ptr [rbp - 0x60]
    rax = v10106;

    // 0x181109fee: seta r10b
    r10 = t194;

    // 0x181109ffb: sete al
    rax = t195;

    // 0x181109ffe: and eax, esi
    rax = t196;

    // 0x18110a000: or eax, r10d
    rax = t197;

    // 0x18110a003: add eax, r15d
    rax = t198;

    // 0x18110a010: and rdx, rdi
    rdx = t199;

    // 0x18110a013: shl rax, 0x32
    rax = t200;

    // 0x18110a017: or rdx, rax
    rdx = t201;

    // 0x18110a024: imul rax, rdx
    rax = t202;

    // 0x18110a028: mov rdx, qword ptr [rbp - 0x80]
    rdx = v9269;

    // 0x18110a02c: sub rax, rdx
    rax = t203;

    // 0x18110a02f: mov r14, qword ptr [rbp - 0x40]
    r14 = v9629;

    // 0x18110a037: add rax, rdx
    rax = v10438;

    // 0x18110a05a: add rdx, rax
    rdx = v10479;

    // 0x18110a083: add rax, qword ptr [rbp - 0xa0]
    rax = v7243;

    // 0x18110a092: mov r10, qword ptr [rbp - 0x88]
    r10 = v8821;

    // 0x18110a099: mov rax, r10
    rax = v10533;

    // 0x18110a09c: mov r8, qword ptr [rbp - 0x98]
    r8 = v8474;

    // 0x18110a0a3: or rax, r8
    rax = v10537;

    // 0x18110a0ae: mov rdi, qword ptr [rbp - 0x128]
    rdi = v7873;

    // 0x18110a0c2: sub rdx, rax
    rdx = v10554;

    // 0x18110a0cd: sub r11, rax
    r11 = v10574;

    // 0x18110a0d0: sub r11, rdx
    r11 = v10582;

    // 0x18110a0e5: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7739;

    // 0x18110a0ef: add rdi, rax
    rdi = v10614;

    // 0x18110a0f2: add rdi, rdx
    rdi = v10622;

    // 0x18110a102: add rax, rcx
    rax = v10640;

    // 0x18110a10f: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7762;

    // 0x18110a116: mov r9, qword ptr [rbp - 0xf8]
    r9 = v9282;

    // 0x18110a11d: sub rdi, r9
    rdi = v10674;

    // 0x18110a120: sbb rax, rax
    rax = v10667;

    // 0x18110a123: mov cl, byte ptr [rbp - 2]
    rcx = t204;

    // 0x18110a126: and cl, byte ptr [rbp - 3]
    rcx = t205;

    // 0x18110a129: and cl, byte ptr [rbp - 4]
    rcx = t206;

    // 0x18110a12c: movzx ecx, cl
    rcx = t207;

    // 0x18110a13c: mov rdx, rdi
    rdx = v10678;

    // 0x18110a143: add rdx, r9
    rdx = v10676;

    // 0x18110a170: add rax, qword ptr [rbp - 0x118]
    rax = t208;

    // 0x18110a177: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7710;

    // 0x18110a186: sub rcx, rax
    rcx = v10805;

    // 0x18110a18d: mov rdx, qword ptr [rbp - 0x110]
    rdx = v8754;

    // 0x18110a194: sub rdx, rax
    rdx = v10819;

    // 0x18110a197: sub rdx, rcx
    rdx = v10821;

    // 0x18110a19a: mov r9, rdx
    r9 = v10829;

    // 0x18110a1a7: add rdx, r9
    rdx = t209;

    // 0x18110a1aa: mov r11, qword ptr [rbp - 0x100]
    r11 = v9217;

    // 0x18110a1b4: add rsi, rax
    rsi = v10851;

    // 0x18110a1b7: add rsi, rcx
    rsi = v10859;

    // 0x18110a1cb: add rax, rdx
    rax = v10877;

    // 0x18110a1e0: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8200;

    // 0x18110a200: add rcx, rdx
    rcx = v10922;

    // 0x18110a20b: sub rdx, rcx
    rdx = v10918;

    // 0x18110a218: add rsi, rdx
    rsi = v10944;

    // 0x18110a21f: sub rdx, rsi
    rdx = v10936;

    // 0x18110a22c: add rdi, rdx
    rdi = v10966;

    // 0x18110a233: sub rdx, rdi
    rdx = v10958;

    // 0x18110a240: add r8, rdx
    r8 = v10988;

    // 0x18110a247: sub rdx, r8
    rdx = v10980;

    // 0x18110a254: add r9, rdx
    r9 = v11010;

    // 0x18110a25b: add rax, r11
    rax = v10849;

    // 0x18110a25e: add rax, rcx
    rax = v11024;

    // 0x18110a261: add rax, rsi
    rax = v11032;

    // 0x18110a264: add rax, rdi
    rax = v11040;

    // 0x18110a267: add rax, r8
    rax = v11048;

    // 0x18110a26a: add rax, r9
    rax = v11056;

    // 0x18110a284: pop rbp
    rbp = v7112;

    // 0x1803fd81b: mov rsp, r12
    rsp = v10279;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9651;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = t210;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10329;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10051;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10353;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10454;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10489;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10514;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v11133;

    // 0x180185aa0: mov rbx, rcx
    rbx = v11131;

    // 0x180185aad: mov rdx, rcx
    rdx = v11131;

    // 0x180185ab4: mov r15, rdx
    r15 = v11283;

    // 0x180185abb: mov rcx, rdx
    rcx = v11283;

    // 0x180185acc: xor r15, rbx
    r15 = 0x10cbb738d9034362;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b5a: xor r8, rax
    r8 = 0x27a8cd31500ce9c1;

    // 0x180185b67: imul rax, r15
    rax = 0x49f457e3eee7e2ce;

    // 0x180185b72: sub r9, rax
    r9 = 0x7e28314bc595e00c;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t211;
    *(uint8_t*)0x7fff001fee4e = t212;
    *(uint8_t*)0x7fff001fee4d = t213;
    *(uint8_t*)0x7fff001fee4c = t214;
    *(uint8_t*)0x7fff001fee4b = t215;
    *(uint8_t*)0x7fff001fee4a = t216;
    *(uint8_t*)0x7fff001fee49 = t217;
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
    *(uint8_t*)0x7fff001fee7f = t218;
    *(uint8_t*)0x7fff001fee7e = t219;
    *(uint8_t*)0x7fff001fee7d = t220;
    *(uint8_t*)0x7fff001fee7c = t221;
    *(uint8_t*)0x7fff001fee7b = t222;
    *(uint8_t*)0x7fff001fee7a = t223;
    *(uint8_t*)0x7fff001fee79 = t224;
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
    *(uint8_t*)0x7fff001fee27 = t225;
    *(uint8_t*)0x7fff001fee26 = t226;
    *(uint8_t*)0x7fff001fee25 = t227;
    *(uint8_t*)0x7fff001fee24 = t228;
    *(uint8_t*)0x7fff001fee23 = t229;
    *(uint8_t*)0x7fff001fee22 = t230;
    *(uint8_t*)0x7fff001fee21 = t231;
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
    *(uint8_t*)0x7fff001feebf = t232;
    *(uint8_t*)0x7fff001feebe = t233;
    *(uint8_t*)0x7fff001feebd = t234;
    *(uint8_t*)0x7fff001feebc = t235;
    *(uint8_t*)0x7fff001feebb = t236;
    *(uint8_t*)0x7fff001feeba = t237;
    *(uint8_t*)0x7fff001feeb9 = t238;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t239;
    *(uint8_t*)0x7fff001feec6 = t240;
    *(uint8_t*)0x7fff001feec5 = t241;
    *(uint8_t*)0x7fff001feec4 = t242;
    *(uint8_t*)0x7fff001feec3 = t243;
    *(uint8_t*)0x7fff001feec2 = t244;
    *(uint8_t*)0x7fff001feec1 = t245;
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
    *(uint8_t*)0x7fff001feee7 = t246;
    *(uint8_t*)0x7fff001feee6 = t247;
    *(uint8_t*)0x7fff001feee5 = t248;
    *(uint8_t*)0x7fff001feee4 = t249;
    *(uint8_t*)0x7fff001feee3 = t250;
    *(uint8_t*)0x7fff001feee2 = t251;
    *(uint8_t*)0x7fff001feee1 = t252;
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
    *(uint8_t*)0x7fff001feeff = t253;
    *(uint8_t*)0x7fff001feefe = t254;
    *(uint8_t*)0x7fff001feefd = t255;
    *(uint8_t*)0x7fff001feefc = t256;
    *(uint8_t*)0x7fff001feefb = t257;
    *(uint8_t*)0x7fff001feefa = t258;
    *(uint8_t*)0x7fff001feef9 = t259;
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
    *(uint8_t*)0x7fff001fef0f = t260;
    *(uint8_t*)0x7fff001fef0e = t261;
    *(uint8_t*)0x7fff001fef0d = t262;
    *(uint8_t*)0x7fff001fef0c = t263;
    *(uint8_t*)0x7fff001fef0b = t264;
    *(uint8_t*)0x7fff001fef0a = t265;
    *(uint8_t*)0x7fff001fef09 = t266;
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
    *(uint8_t*)0x7fff001fef37 = t267;
    *(uint8_t*)0x7fff001fef36 = t268;
    *(uint8_t*)0x7fff001fef35 = t269;
    *(uint8_t*)0x7fff001fef34 = t270;
    *(uint8_t*)0x7fff001fef33 = t271;
    *(uint8_t*)0x7fff001fef32 = t272;
    *(uint8_t*)0x7fff001fef31 = t273;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t274;
    *(uint8_t*)0x7fff001fef66 = t275;
    *(uint8_t*)0x7fff001fef65 = t276;
    *(uint8_t*)0x7fff001fef64 = t277;
    *(uint8_t*)0x7fff001fef63 = t278;
    *(uint8_t*)0x7fff001fef62 = t279;
    *(uint8_t*)0x7fff001fef61 = t280;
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
    *(uint8_t*)0x7fff001fef7f = t281;
    *(uint8_t*)0x7fff001fef7e = t282;
    *(uint8_t*)0x7fff001fef7d = t283;
    *(uint8_t*)0x7fff001fef7c = t284;
    *(uint8_t*)0x7fff001fef7b = t285;
    *(uint8_t*)0x7fff001fef7a = t286;
    *(uint8_t*)0x7fff001fef79 = t287;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t288;
    *(uint8_t*)0x7fff001fefbe = t289;
    *(uint8_t*)0x7fff001fefbd = t290;
    *(uint8_t*)0x7fff001fefbc = t291;
    *(uint8_t*)0x7fff001fefbb = t292;
    *(uint8_t*)0x7fff001fefba = t293;
    *(uint8_t*)0x7fff001fefb9 = t294;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180406f99: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1813cb369: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1813cb377: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1813cb38c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x18113b17f: push rbp
    *(uint8_t*)0x7fff001fee37 = t288;
    *(uint8_t*)0x7fff001fee36 = t289;
    *(uint8_t*)0x7fff001fee35 = t290;
    *(uint8_t*)0x7fff001fee34 = t291;
    *(uint8_t*)0x7fff001fee33 = t292;
    *(uint8_t*)0x7fff001fee32 = t293;
    *(uint8_t*)0x7fff001fee31 = t294;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18113b1cd: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xe90e50bb518eee74;

    // 0x18113b1d6: mov dword ptr [rbp - 8], ebx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x18113b1e5: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x1aeb5a074159c386;

    // 0x18113b1f6: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2897;

    // 0x18113b204: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x1aeb5a074159c385;

    // 0x18113b210: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v2922;

    // 0x18113b223: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x18113b359: mov qword ptr [rbp - 0x110], r14
    *(uint64_t*)0x7fff001fed20 = v3313;

    // 0x18113b37c: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xa6d3718eb611da25;

    // 0x18113b388: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x18113b390: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3392;

    // 0x18113b399: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t295;
    *(uint8_t*)0x7fff001fee1e = t296;
    *(uint8_t*)0x7fff001fee1d = t297;
    *(uint8_t*)0x7fff001fee1c = t298;
    *(uint8_t*)0x7fff001fee1b = t299;
    *(uint8_t*)0x7fff001fee1a = t300;
    *(uint8_t*)0x7fff001fee19 = t301;
    *(uint64_t*)0x7fff001fee18 = v3405;

    // 0x18113b3a2: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t302;
    *(uint8_t*)0x7fff001fed5e = t303;
    *(uint8_t*)0x7fff001fed5d = t304;
    *(uint8_t*)0x7fff001fed5c = t305;
    *(uint8_t*)0x7fff001fed5b = t306;
    *(uint8_t*)0x7fff001fed5a = t307;
    *(uint8_t*)0x7fff001fed59 = t308;
    *(uint64_t*)0x7fff001fed58 = v3418;

    // 0x18113b3b1: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t309;
    *(uint8_t*)0x7fff001fed4e = t310;
    *(uint8_t*)0x7fff001fed4d = t311;
    *(uint8_t*)0x7fff001fed4c = t312;
    *(uint8_t*)0x7fff001fed4b = t313;
    *(uint8_t*)0x7fff001fed4a = t314;
    *(uint8_t*)0x7fff001fed49 = t315;
    *(uint64_t*)0x7fff001fed48 = v3431;

    // 0x18113b3c0: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x18113b3cb: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3453;

    // 0x18113b3d7: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v3466;

    // 0x18113b3e6: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3479;

    // 0x18113b3f5: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v3492;

    // 0x18113b41e: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v3515;

    // 0x18113b444: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3533;

    // 0x18113b458: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x18113b462: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3605;

    // 0x18113b488: cmp rax, rcx
    *(bytes<0>*)<sym> = v3577;

    // 0x18113b48f: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18113b505: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v3823;

    // 0x18113b55a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18113b561: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v3941;

    // 0x18113b5ae: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18113b5b5: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v4047;

    // 0x18113b5c2: mov dword ptr [rbp - 0x4c], edx
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x18113b5f9: mov dword ptr [rbp - 0x40], r13d
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x18113b609: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18113b60f: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4162;

    // 0x18113b61e: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x18113b651: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v4237;

    // 0x18113b69e: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v4337;

    // 0x18113b6aa: mov dword ptr [rbp - 0x44], ecx
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x18113b6f0: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v4442;

    // 0x18113b6fd: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4460;

    // 0x18113b74a: mov dword ptr [rbp - 0x3c], r8d
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x18113b758: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4562;

    // 0x18113b7e8: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4741;

    // 0x18113b849: mov dword ptr [rbp - 0x38], ebx
    *(uint32_t*)0x7fff001fedf8 = 0x5d;

    // 0x18113b850: mov dword ptr [rbp - 0x34], r9d
    *(uint32_t*)0x7fff001fedfc = 0x18;

    // 0x18113b85c: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4890;

    // 0x18113b871: cmp r14, rcx
    *(bytes<0>*)<sym> = t316;

    // 0x18113b874: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t317;
    *(uint8_t*)0x7fff001fee2f = t317;

    // 0x18113b8b1: cmp r13, rcx
    *(bytes<0>*)<sym> = t318;

    // 0x18113b8b8: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = t319;
    *(uint8_t*)0x7fff001fee2d = t319;

    // 0x18113b8f5: cmp r13, rcx
    *(bytes<0>*)<sym> = t320;

    // 0x18113b8fc: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = t321;
    *(uint8_t*)0x7fff001fee2e = t321;

    // 0x18113b933: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t322;
    *(uint8_t*)0x7fff001fed6e = t323;
    *(uint8_t*)0x7fff001fed6d = t324;
    *(uint8_t*)0x7fff001fed6c = t325;
    *(uint8_t*)0x7fff001fed6b = t326;
    *(uint8_t*)0x7fff001fed6a = t327;
    *(uint8_t*)0x7fff001fed69 = t328;
    *(uint64_t*)0x7fff001fed68 = v5134;

    // 0x18113b971: movzx eax, r10b
    *(bytes<0>*)<sym> = t329;
    *(bytes<0>*)<sym> = t330;

    // 0x18113b97f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5240;

    // 0x18113b989: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v5264;

    // 0x18113b9ec: mov qword ptr [r14], r8
    *(uint64_t*)0x7fff001fee40 = v5272;

    // 0x18113b9ef: mov qword ptr [r14 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t331;
    *(uint8_t*)0x7fff001feebe = t332;
    *(uint8_t*)0x7fff001feebd = t333;
    *(uint8_t*)0x7fff001feebc = t334;
    *(uint8_t*)0x7fff001feebb = t335;
    *(uint8_t*)0x7fff001feeba = t336;
    *(uint8_t*)0x7fff001feeb9 = t337;
    *(uint64_t*)0x7fff001feeb8 = v5382;

    // 0x18113bb0e: mov qword ptr [r14 + 0x120], rdi
    *(uint64_t*)0x7fff001fef60 = v5707;

    // 0x18113bbb4: mov qword ptr [r13 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v5736;

    // 0x18113bbd5: mov qword ptr [r13 + 0x180], rcx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v5938;

    // 0x18113bbdc: mov qword ptr [r13 + 0x188], rax
    *(uint64_t*)0x7fff001fefc8 = v5948;

    // 0x18113bc06: movzx r14d, al
    *(bytes<0>*)<sym> = t338;
    *(bytes<0>*)<sym> = t339;

    // 0x18113bc1b: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6044;

    // 0x18113bc2f: mov dword ptr [rbp - 0xc], esi
    *(uint32_t*)0x7fff001fee24 = 0x1;

    // 0x18113bc77: mov dword ptr [r13 + 0x198], edi
    *(uint32_t*)0x7fff001fefd8 = 0xbd972013;

    // 0x18113bd3f: mov dword ptr [rax + 0x19c], r13d
    *(uint32_t*)0x7fff001fefdc = 0xaa19fd6b;

    // 0x18113bd92: mov ebx, r10d
    *(bytes<0>*)<sym> = t340;

    // 0x18113bd95: sub ebx, r8d
    *(bytes<0>*)<sym> = t341;

    // 0x18113bd9e: sub ebx, r11d
    *(bytes<0>*)<sym> = t342;

    // 0x18113bdcb: mov dword ptr [rax + 0x1a0], r11d
    *(uint32_t*)0x7fff001fefe0 = 0xdf2e89e4;

    // 0x18113bde2: add ebx, r10d
    *(bytes<0>*)<sym> = t343;

    // 0x18113bdf6: mov dword ptr [r12 + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0x4da88745;

    // 0x18113be3b: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v6843;

    // 0x18113be5c: mov qword ptr [r12 + 0x1b8], rdx
    *(uint64_t*)0x7fff001feff8 = v6875;

    // 0x181109587: push rbp
    *(uint8_t*)0x7fff001fee37 = t344;
    *(uint8_t*)0x7fff001fee36 = t345;
    *(uint8_t*)0x7fff001fee35 = t346;
    *(uint8_t*)0x7fff001fee34 = t347;
    *(uint8_t*)0x7fff001fee33 = t348;
    *(uint8_t*)0x7fff001fee32 = t349;
    *(uint8_t*)0x7fff001fee31 = t350;
    *(uint64_t*)0x7fff001fee30 = v7112;

    // 0x18110959d: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7141;

    // 0x1811095b4: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x79;
    *(uint8_t*)0x7fff001fede6 = 0xd8;
    *(uint8_t*)0x7fff001fede5 = 0x32;
    *(uint8_t*)0x7fff001fede4 = 0x2f;
    *(uint8_t*)0x7fff001fede3 = 0x7c;
    *(uint8_t*)0x7fff001fede2 = 0x4e;
    *(uint8_t*)0x7fff001fede1 = 0x3a;
    *(uint64_t*)0x7fff001fede0 = v7156;

    // 0x1811095d2: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf1ac92782042e606;

    // 0x18110961e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7243;

    // 0x181109640: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t351;
    *(uint8_t*)0x7fff001fedf6 = t352;
    *(uint8_t*)0x7fff001fedf5 = t353;
    *(uint8_t*)0x7fff001fedf4 = t354;
    *(uint8_t*)0x7fff001fedf3 = t355;
    *(uint8_t*)0x7fff001fedf2 = t356;
    *(uint8_t*)0x7fff001fedf1 = t357;
    *(uint64_t*)0x7fff001fedf0 = v7300;

    // 0x181109770: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v7644;

    // 0x181109781: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7664;

    // 0x18110979c: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7710;

    // 0x1811097a0: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v7139;

    // 0x1811097a8: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x14;
    *(uint8_t*)0x7fff001fed86 = 0x66;
    *(uint8_t*)0x7fff001fed85 = 0x2d;
    *(uint8_t*)0x7fff001fed84 = 0x3c;
    *(uint8_t*)0x7fff001fed83 = 0x47;
    *(uint8_t*)0x7fff001fed82 = 0x33;
    *(uint8_t*)0x7fff001fed81 = 0xe6;
    *(uint64_t*)0x7fff001fed80 = v7739;

    // 0x1811097c3: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xaa;
    *(uint8_t*)0x7fff001feda6 = 0x19;
    *(uint8_t*)0x7fff001feda5 = 0xfd;
    *(uint8_t*)0x7fff001feda4 = 0x6b;
    *(uint8_t*)0x7fff001feda3 = 0xbd;
    *(uint8_t*)0x7fff001feda2 = 0x97;
    *(uint8_t*)0x7fff001feda1 = 0x20;
    *(uint64_t*)0x7fff001feda0 = v7762;

    // 0x1811097d5: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7692;

    // 0x181109807: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t358;
    *(uint8_t*)0x7fff001fed2e = t359;
    *(uint8_t*)0x7fff001fed2d = t360;
    *(uint8_t*)0x7fff001fed2c = t361;
    *(uint8_t*)0x7fff001fed2b = t362;
    *(uint8_t*)0x7fff001fed2a = t363;
    *(uint8_t*)0x7fff001fed29 = t364;
    *(uint64_t*)0x7fff001fed28 = v7854;

    // 0x181109814: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x22;
    *(uint8_t*)0x7fff001fed0e = 0x14;
    *(uint8_t*)0x7fff001fed0d = 0x65;
    *(uint8_t*)0x7fff001fed0c = 0x6c;
    *(uint8_t*)0x7fff001fed0b = 0x23;
    *(uint8_t*)0x7fff001fed0a = 0xad;
    *(uint8_t*)0x7fff001fed09 = 0x38;
    *(uint64_t*)0x7fff001fed08 = v7873;

    // 0x1811098a2: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x46;
    *(uint8_t*)0x7fff001fed16 = 0x2b;
    *(uint8_t*)0x7fff001fed15 = 0x3d;
    *(uint8_t*)0x7fff001fed14 = 0x8;
    *(uint8_t*)0x7fff001fed13 = 0x1c;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x80;
    *(uint64_t*)0x7fff001fed10 = v8034;

    // 0x1811098fc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb91bc2131feda933;

    // 0x181109926: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8200;

    // 0x181109937: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t365;
    *(uint8_t*)0x7fff001fed1e = t366;
    *(uint8_t*)0x7fff001fed1d = t367;
    *(uint8_t*)0x7fff001fed1c = t368;
    *(uint8_t*)0x7fff001fed1b = t369;
    *(uint8_t*)0x7fff001fed1a = t370;
    *(uint8_t*)0x7fff001fed19 = t371;
    *(uint64_t*)0x7fff001fed18 = v8229;

    // 0x181109979: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc77385ed59a77e6f;

    // 0x18110997c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x18110998c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc77385ed59a77e70;

    // 0x1811099fc: mov dword ptr [rbp - 0x14], ebx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x181109a0f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8474;

    // 0x181109a1d: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v8487;

    // 0x181109a31: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t372;
    *(uint8_t*)0x7fff001fed46 = t373;
    *(uint8_t*)0x7fff001fed45 = t374;
    *(uint8_t*)0x7fff001fed44 = t375;
    *(uint8_t*)0x7fff001fed43 = t376;
    *(uint8_t*)0x7fff001fed42 = t377;
    *(uint8_t*)0x7fff001fed41 = t378;
    *(uint64_t*)0x7fff001fed40 = v8513;

    // 0x181109a3c: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = t379;
    *(uint8_t*)0x7fff001fee2d = t379;

    // 0x181109a7c: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t380;
    *(uint8_t*)0x7fff001fed56 = t381;
    *(uint8_t*)0x7fff001fed55 = t382;
    *(uint8_t*)0x7fff001fed54 = t383;
    *(uint8_t*)0x7fff001fed53 = t384;
    *(uint8_t*)0x7fff001fed52 = t385;
    *(uint8_t*)0x7fff001fed51 = t386;
    *(uint64_t*)0x7fff001fed50 = v8597;

    // 0x181109a87: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = t387;
    *(uint8_t*)0x7fff001fee2c = t387;

    // 0x181109ac7: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t388;
    *(uint8_t*)0x7fff001fed5e = t389;
    *(uint8_t*)0x7fff001fed5d = t390;
    *(uint8_t*)0x7fff001fed5c = t391;
    *(uint8_t*)0x7fff001fed5b = t392;
    *(uint8_t*)0x7fff001fed5a = t393;
    *(uint8_t*)0x7fff001fed59 = t394;
    *(uint64_t*)0x7fff001fed58 = v8681;

    // 0x181109ad2: mov byte ptr [rbp - 2], r8b
    *(uint8_t*)0x7fff001fee2e = t395;
    *(uint8_t*)0x7fff001fee2e = t395;

    // 0x181109b02: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t396;
    *(uint8_t*)0x7fff001fed26 = t397;
    *(uint8_t*)0x7fff001fed25 = t398;
    *(uint8_t*)0x7fff001fed24 = t399;
    *(uint8_t*)0x7fff001fed23 = t400;
    *(uint8_t*)0x7fff001fed22 = t401;
    *(uint8_t*)0x7fff001fed21 = t402;
    *(uint64_t*)0x7fff001fed20 = v8754;

    // 0x181109b1f: mov eax, r14d
    *(bytes<0>*)<sym> = t403;

    // 0x181109b28: movzx eax, al
    *(bytes<0>*)<sym> = t404;
    *(bytes<0>*)<sym> = t405;

    // 0x181109b2e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8821;

    // 0x181109b45: cmp r11, rax
    *(bytes<0>*)<sym> = 0xbd98a9ced0c843e8;

    // 0x181109b4d: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x181109bd6: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9010;

    // 0x181109beb: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1e25a0f33699560;

    // 0x181109c31: cmp r10, rax
    *(bytes<0>*)<sym> = 0x874a896c1750f0b6;

    // 0x181109c45: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8879;

    // 0x181109c6c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t406;
    *(uint8_t*)0x7fff001fedbe = t407;
    *(uint8_t*)0x7fff001fedbd = t408;
    *(uint8_t*)0x7fff001fedbc = t409;
    *(uint8_t*)0x7fff001fedbb = t410;
    *(uint8_t*)0x7fff001fedba = t411;
    *(uint8_t*)0x7fff001fedb9 = t412;
    *(uint64_t*)0x7fff001fedb8 = v9178;

    // 0x181109c74: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9191;

    // 0x181109c7f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9204;

    // 0x181109c8a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x7f;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xb6;
    *(uint64_t*)0x7fff001fed30 = v9217;

    // 0x181109c95: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t413;
    *(uint8_t*)0x7fff001fedde = t414;
    *(uint8_t*)0x7fff001feddd = t415;
    *(uint8_t*)0x7fff001feddc = t416;
    *(uint8_t*)0x7fff001feddb = t417;
    *(uint8_t*)0x7fff001fedda = t418;
    *(uint8_t*)0x7fff001fedd9 = t419;
    *(uint64_t*)0x7fff001fedd8 = v9230;

    // 0x181109ca0: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t420;
    *(uint8_t*)0x7fff001fed6e = t421;
    *(uint8_t*)0x7fff001fed6d = t422;
    *(uint8_t*)0x7fff001fed6c = t423;
    *(uint8_t*)0x7fff001fed6b = t424;
    *(uint8_t*)0x7fff001fed6a = t425;
    *(uint8_t*)0x7fff001fed69 = t426;
    *(uint64_t*)0x7fff001fed68 = v9243;

    // 0x181109cae: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t427;
    *(uint8_t*)0x7fff001fedd6 = t428;
    *(uint8_t*)0x7fff001fedd5 = t429;
    *(uint8_t*)0x7fff001fedd4 = t430;
    *(uint8_t*)0x7fff001fedd3 = t431;
    *(uint8_t*)0x7fff001fedd2 = t432;
    *(uint8_t*)0x7fff001fedd1 = t433;
    *(uint64_t*)0x7fff001fedd0 = v9256;

    // 0x181109cb9: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t434;
    *(uint8_t*)0x7fff001fedb6 = t435;
    *(uint8_t*)0x7fff001fedb5 = t436;
    *(uint8_t*)0x7fff001fedb4 = t437;
    *(uint8_t*)0x7fff001fedb3 = t438;
    *(uint8_t*)0x7fff001fedb2 = t439;
    *(uint8_t*)0x7fff001fedb1 = t440;
    *(uint64_t*)0x7fff001fedb0 = v9269;

    // 0x181109cc4: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9282;

    // 0x181109cdd: mov qword ptr [rcx + r8], r11
    *(uint8_t*)0x2a7 = 0x0;
    *(uint8_t*)0x2a6 = 0x0;
    *(uint8_t*)0x2a5 = 0x0;
    *(uint8_t*)0x2a4 = 0x0;
    *(uint8_t*)0x2a3 = 0x0;
    *(uint8_t*)0x2a2 = 0x0;
    *(uint8_t*)0x2a1 = 0x0;
    *(uint64_t*)0x2a0 = v9299;

    // 0x181109d00: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe8de9c652a551758;

    // 0x181109d73: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9493;

    // 0x181109d7a: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xe6;
    *(uint8_t*)0x7fff001fed66 = 0xe3;
    *(uint8_t*)0x7fff001fed65 = 0xb5;
    *(uint8_t*)0x7fff001fed64 = 0xa2;
    *(uint8_t*)0x7fff001fed63 = 0x32;
    *(uint8_t*)0x7fff001fed62 = 0x8d;
    *(uint8_t*)0x7fff001fed61 = 0x12;
    *(uint64_t*)0x7fff001fed60 = v9517;

    // 0x181109da8: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9557;

    // 0x181109dde: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9629;

    // 0x181109e38: mov dword ptr [rbp - 0x28], esi
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x181109e6b: movzx esi, sil
    *(bytes<0>*)<sym> = t441;
    *(bytes<0>*)<sym> = t442;

    // 0x181109e80: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t443;
    *(uint8_t*)0x7fff001fee16 = t444;
    *(uint8_t*)0x7fff001fee15 = t445;
    *(uint8_t*)0x7fff001fee14 = t446;
    *(uint8_t*)0x7fff001fee13 = t447;
    *(uint8_t*)0x7fff001fee12 = t448;
    *(uint8_t*)0x7fff001fee11 = t449;
    *(uint64_t*)0x7fff001fee10 = v9820;

    // 0x181109ecb: cmp rbx, r12
    *(bytes<0>*)<sym> = v9887;

    // 0x181109ed4: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181109f4a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x75;
    *(uint8_t*)0x7fff001fedde = 0x56;
    *(uint8_t*)0x7fff001feddd = 0xd0;
    *(uint8_t*)0x7fff001feddc = 0xee;
    *(uint8_t*)0x7fff001feddb = 0x9e;
    *(uint8_t*)0x7fff001fedda = 0x20;
    *(uint8_t*)0x7fff001fedd9 = 0xb4;
    *(uint64_t*)0x7fff001fedd8 = v10087;

    // 0x181109f51: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x75;
    *(uint8_t*)0x7fff001fedd6 = 0x56;
    *(uint8_t*)0x7fff001fedd5 = 0xd0;
    *(uint8_t*)0x7fff001fedd4 = 0xee;
    *(uint8_t*)0x7fff001fedd3 = 0x9e;
    *(uint8_t*)0x7fff001fedd2 = 0x20;
    *(uint8_t*)0x7fff001fedd1 = 0xb4;
    *(uint64_t*)0x7fff001fedd0 = v10106;

    // 0x181109f5e: mov r15d, eax
    *(bytes<0>*)<sym> = t450;

    // 0x181109f61: and r15d, ebx
    *(bytes<0>*)<sym> = t451;

    // 0x181109f68: lea edi, [r10 + rax]
    *(bytes<0>*)<sym> = t452;

    // 0x181109f6c: and edi, ebx
    *(bytes<0>*)<sym> = t453;

    // 0x181109f75: mov r13d, r12d
    *(bytes<0>*)<sym> = t454;

    // 0x181109f78: and r13d, ebx
    *(bytes<0>*)<sym> = t455;

    // 0x181109f84: cmp r15d, edi
    *(bytes<0>*)<sym> = t456;

    // 0x181109f8b: add r9d, esi
    *(bytes<0>*)<sym> = t457;

    // 0x181109f8e: add r12d, r9d
    *(bytes<0>*)<sym> = t458;

    // 0x181109f91: and ebx, r12d
    *(bytes<0>*)<sym> = t459;

    // 0x181109fa6: add r15d, r10d
    *(bytes<0>*)<sym> = t460;

    // 0x181109fac: cmp r13d, ebx
    *(bytes<0>*)<sym> = t461;

    // 0x181109fba: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = 0xe6;
    *(uint8_t*)0x7fff001fee46 = 0xe3;
    *(uint8_t*)0x7fff001fee45 = 0xb5;
    *(uint8_t*)0x7fff001fee44 = 0xa2;
    *(uint8_t*)0x7fff001fee43 = 0x32;
    *(uint8_t*)0x7fff001fee42 = 0x8d;
    *(uint8_t*)0x7fff001fee41 = 0x12;
    *(uint64_t*)0x7fff001fee40 = v10281;

    // 0x181109fbe: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v9651;

    // 0x181109fc7: mov qword ptr [r12 + 0x20], rax
    *(uint8_t*)0x7fff001fee67 = t462;
    *(uint8_t*)0x7fff001fee66 = t463;
    *(uint8_t*)0x7fff001fee65 = t464;
    *(uint8_t*)0x7fff001fee64 = t465;
    *(uint8_t*)0x7fff001fee63 = t466;
    *(uint8_t*)0x7fff001fee62 = t467;
    *(uint8_t*)0x7fff001fee61 = t468;
    *(uint64_t*)0x7fff001fee60 = v10305;

    // 0x181109fcc: mov qword ptr [r12 + 0x18], r14
    *(uint8_t*)0x7fff001fee5f = t469;
    *(uint8_t*)0x7fff001fee5e = t470;
    *(uint8_t*)0x7fff001fee5d = t471;
    *(uint8_t*)0x7fff001fee5c = t472;
    *(uint8_t*)0x7fff001fee5b = t473;
    *(uint8_t*)0x7fff001fee5a = t474;
    *(uint8_t*)0x7fff001fee59 = t475;
    *(uint64_t*)0x7fff001fee58 = v9812;

    // 0x181109fd5: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x75;
    *(uint8_t*)0x7fff001feebe = 0x56;
    *(uint8_t*)0x7fff001feebd = 0xd0;
    *(uint8_t*)0x7fff001feebc = 0xee;
    *(uint8_t*)0x7fff001feebb = 0x9e;
    *(uint8_t*)0x7fff001feeba = 0x20;
    *(uint8_t*)0x7fff001feeb9 = 0xb4;
    *(uint64_t*)0x7fff001feeb8 = v10329;

    // 0x181109fda: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v10051;

    // 0x181109fe6: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = 0x75;
    *(uint8_t*)0x7fff001feefe = 0x56;
    *(uint8_t*)0x7fff001feefd = 0xd0;
    *(uint8_t*)0x7fff001feefc = 0xee;
    *(uint8_t*)0x7fff001feefb = 0x9e;
    *(uint8_t*)0x7fff001feefa = 0x20;
    *(uint8_t*)0x7fff001feef9 = 0xb4;
    *(uint64_t*)0x7fff001feef8 = v10353;

    // 0x181109ff4: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t476;

    // 0x181109ffe: and eax, esi
    *(bytes<0>*)<sym> = t477;

    // 0x18110a000: or eax, r10d
    *(bytes<0>*)<sym> = t478;

    // 0x18110a003: add eax, r15d
    *(bytes<0>*)<sym> = t479;

    // 0x18110a03a: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t480;
    *(uint8_t*)0x7fff001fef36 = t481;
    *(uint8_t*)0x7fff001fef35 = t482;
    *(uint8_t*)0x7fff001fef34 = t483;
    *(uint8_t*)0x7fff001fef33 = t484;
    *(uint8_t*)0x7fff001fef32 = t485;
    *(uint8_t*)0x7fff001fef31 = t486;
    *(uint64_t*)0x7fff001fef30 = v10454;

    // 0x18110a065: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v10489;

    // 0x18110a08a: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10514;

    // 0x18110a105: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10648;

    // 0x18110a12c: movzx ecx, cl
    *(bytes<0>*)<sym> = t487;
    *(bytes<0>*)<sym> = t488;

    // 0x18110a156: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v10759;

    // 0x18110a15e: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v10740;

    // 0x18110a1ce: mov qword ptr [r12 + 0x1b8], rax
    *(uint64_t*)0x7fff001feff8 = v10889;

    // 0x1803fd81e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xd8;
    *(uint64_t*)0x7fff001fee38 = 0x1803fd823;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    *(bytes<0>*)<sym> = t489;

    // 0x1803fd82b: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xd8;
    *(uint64_t*)0x7fff001feff8 = 0x1803fd830;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t490;
    *(uint8_t*)0x7fff001feff6 = t491;
    *(uint8_t*)0x7fff001feff5 = t492;
    *(uint8_t*)0x7fff001feff4 = t493;
    *(uint8_t*)0x7fff001feff3 = t494;
    *(uint8_t*)0x7fff001feff2 = t495;
    *(uint8_t*)0x7fff001feff1 = t496;
    *(uint64_t*)0x7fff001feff0 = v11139;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = 0x75;
    *(uint8_t*)0x7fff001fefee = 0x56;
    *(uint8_t*)0x7fff001fefed = 0xd0;
    *(uint8_t*)0x7fff001fefec = 0xee;
    *(uint8_t*)0x7fff001fefeb = 0x9e;
    *(uint8_t*)0x7fff001fefea = 0x20;
    *(uint8_t*)0x7fff001fefe9 = 0xb4;
    *(uint64_t*)0x7fff001fefe8 = v11143;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v11153;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v11159;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v11116;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t497;
    *(uint8_t*)0x7fff001fefce = t498;
    *(uint8_t*)0x7fff001fefcd = t499;
    *(uint8_t*)0x7fff001fefcc = t500;
    *(uint8_t*)0x7fff001fefcb = t501;
    *(uint8_t*)0x7fff001fefca = t502;
    *(uint8_t*)0x7fff001fefc9 = t503;
    *(uint64_t*)0x7fff001fefc8 = v11151;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0x7e28314bc595f1d0: add byte ptr [rax], al
    *(uint8_t*)0x49f457e3eee7e2ce = 0xaa;
```
