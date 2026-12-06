# Devirtualized pseudocode — chain driver_1403f7687

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f7687` |
| seed | `0xb573ec653512ead9` |
| insns_emulated | `3871` |
| expected_insns | `1278` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaf80689b3eafe0e3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1199 |
| raw mem_writes | 6374 |
| stmts after lifting | 2595 |
| constant-only writes before fold | 1461 |
| constant-only writes after fold  | 1461 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 869 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.36 |

## Final register state (meta.final_regs)

```
   rax = 0xaf80689b3eafcd1d
   rcx = 0xaf80689b3eafffff
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xaf80689b3eafe0e5
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4489)
    t2 = zext<?>(v4494)
    t3 = zext<?>(v4502)
    t4 = zext<?>(v4505)
    t5 = (v4513 >> 0x15)
    t6 = zext<?>(v4522)
    t7 = zext<?>(v4525)
    t8 = concat(0x0, (((~(v4553) & ~(v4557)) == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v4561)
   t10 = zext<?>(v4570)
   t11 = (v4571 << 0x15)
   t12 = (v4506 | v4581)
   t13 = zext<?>(v4597)
   t14 = (v4625 >> 0x2a)
   t15 = zext<?>(v4634)
   t16 = zext<?>(v4637)
   t17 = concat(0x0, (((~(v4656) & ~(v4660)) == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, ((v4676 == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v4680)
   t20 = zext<?>(v4683)
   t21 = zext<?>(v4691)
   t22 = zext<?>(v4707)
   t23 = (v4708 << 0x2a)
   t24 = (v4588 & v4725)
   t25 = (v4727 | v4718)
   t26 = (v4487 >> 0x3f)
   t27 = zext<?>(v4757)
   t28 = zext<?>(v4765)
   t29 = concat(extract<63:8>(v4766), (((~(v4775) & ~(v4779)) == 1) ? 0x1 : 0x0))
   t30 = concat(0x0, (((v4676 == 1) ? 0x1 : 0x0) & (((~(v4553) & ~(v4557)) == 1) ? 0x1 : 0x0)))
   t31 = concat(0x0, ((((~(v4656) & ~(v4660)) == 1) ? 0x1 : 0x0) | (((v4676 == 1) ? 0x1 : 0x0) & (((~(v4553) & ~(v4557)) == 1) ? 0x1 : 0x0))))
   t32 = concat(0x0, ((v4802 == 1) ? 0x1 : 0x0))
   t33 = concat(0x0, (((v4802 == 1) ? 0x1 : 0x0) & ((((~(v4656) & ~(v4660)) == 1) ? 0x1 : 0x0) | (((v4676 == 1) ? 0x1 : 0x0) & (((~(v4553) & ~(v4557)) == 1) ? 0x1 : 0x0)))))
   t34 = concat(0x0, ((((v4802 == 1) ? 0x1 : 0x0) & ((((~(v4656) & ~(v4660)) == 1) ? 0x1 : 0x0) | (((v4676 == 1) ? 0x1 : 0x0) & (((~(v4553) & ~(v4557)) == 1) ? 0x1 : 0x0)))) | (((~(v4775) & ~(v4779)) == 1) ? 0x1 : 0x0)))
   t35 = concat(0x0, (((((v4802 == 1) ? 0x1 : 0x0) & ((((~(v4656) & ~(v4660)) == 1) ? 0x1 : 0x0) | (((v4676 == 1) ? 0x1 : 0x0) & (((~(v4553) & ~(v4557)) == 1) ? 0x1 : 0x0)))) | (((~(v4775) & ~(v4779)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4750)))
   t36 = zext<?>(v4828)
   t37 = (v4829 << 0x3f)
   t38 = ((extract<0:0>((v4734 >> 0x3f)) == 0) ? v4734 : (v4734 & (v4734 - 0x8000000000000000)))
   t39 = (v4839 | v4831)
   t40 = (v4848 - v4841)
   t41 = (v4875 - v4841)
   t42 = (v6413 ^ v6409)
   t43 = (v6415 * v6409)
   t44 = (v6426 >> 0x3c)
   t45 = (v6435 >> 0x20)
   t46 = (v6437 >> (zext<64>(extract<7:0>(v6428)) & 0x3f))
   t47 = (v6453 ^ v6451)
   t48 = (v6455 * v6451)
   t49 = (v6466 >> 0x3c)
   t50 = (v6475 >> 0x20)
   t51 = (v6477 >> (zext<64>(extract<7:0>(v6468)) & 0x3f))
   t52 = (v6444 ^ v6422)
   t53 = (v6491 * v6409)
   t54 = (v6484 ^ v6462)
   t55 = (v6502 * v6451)
   t56 = (v6509 ^ v6498)
   t57 = (v6520 ^ v6513)
   t58 = (v6531 ^ v6529)
   t59 = (v6533 * v6529)
   t60 = (v6544 >> 0x3c)
   t61 = (v6553 >> 0x20)
   t62 = (v6555 >> (zext<64>(extract<7:0>(v6546)) & 0x3f))
   t63 = (v6562 ^ v6540)
   t64 = (v6569 * v6529)
   t65 = (v6576 ^ v6498)
   t66 = (v6587 ^ v6580)
   t67 = (v6598 ^ v6596)
   t68 = (v6600 * v6596)
   t69 = (v6611 >> 0x3c)
   t70 = (v6620 >> 0x20)
   t71 = (v6622 >> (zext<64>(extract<7:0>(v6613)) & 0x3f))
   t72 = (v6589 | v6522)
   t73 = (v6629 ^ v6607)
   t74 = (v6643 * v6596)
   t75 = (v6650 ^ v6498)
   t76 = (v6661 ^ v6654)
   t77 = (v6663 | v6636)
   t78 = concat(0x0, ((v6734 == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v6740)
   t80 = (v6763 ^ v6761)
   t81 = (v6765 * v6761)
   t82 = (v6776 >> 0x3c)
   t83 = (v6785 >> 0x20)
   t84 = (v6787 >> (zext<64>(extract<7:0>(v6778)) & 0x3f))
   t85 = (v6794 ^ v6772)
   t86 = (v6801 * v6761)
   t87 = (v6808 ^ v6498)
   t88 = (v6830 - v6707)
   t89 = (v6832 - v6725)
   t90 = (v6848 + v6840)
   t91 = (v6850 * v6748)
   t92 = (v6725 + v6900)
   t93 = (v6919 - v6904)
   t94 = (v7305 - v6900)
   t95 = (v7329 + v7321)
   t96 = (v7357 + v6904)
   t97 = (v7373 + v7385)
   t98 = (v7442 - v7416)
   t99 = (v7416 + v7456)
  t100 = (v7468 - v7460)
  t101 = (v7456 + v7480)
  t102 = (v7444 - v7484)
  t103 = (v7512 - v7460)
  t104 = (v7527 - v7480)
  t105 = (v7543 + v7535)
  t106 = (v7480 + v7460)
  t107 = (v7561 - v7579)
  t108 = (v7569 + v7579)
  t109 = (v7627 | v7616)
  t110 = (v7583 * v7641)
  t111 = (v7591 + v7659)
  t112 = (v7671 - v7673)
  t113 = (v7683 | v7454)
  t114 = (v7701 | v7478)
  t115 = (v7675 * v7708)
  t116 = (v7715 + v7673)
  t117 = (v7762 * v7708)
  t118 = (v7614 | v7577)
  t119 = zext<?>(v7974)
  t120 = zext<?>(v7982)
  t121 = zext<?>(v7987)
  t122 = zext<?>(v7998)
  t123 = zext<?>(v8001)
  t124 = zext<?>(v8009)
  t125 = zext<?>(v8017)
  t126 = (v8025 >> 0x1f)
  t127 = zext<?>(v8034)
  t128 = zext<?>(v8037)
  t129 = zext<?>(v8054)
  t130 = zext<?>(v8057)
  t131 = concat(0x0, (((~(v8074) & ~(v8078)) == 1) ? 0x1 : 0x0))
  t132 = concat(0x0, (((~(v8091) & ~(v8095)) == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v8116)
  t134 = zext<?>(v8127)
  t135 = zext<?>(v8135)
  t136 = zext<?>(v8144)
  t137 = zext<?>(v8153)
  t138 = (v8145 << 0x1f)
  t139 = (v8018 | v8161)
  t140 = (v8175 >> 0x3e)
  t141 = concat(0x0, extract<7:0>(v8177))
  t142 = concat(extract<63:8>(v8038), (((~(v8204) & ~(v8208)) == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v8212)
  t144 = concat(extract<63:8>(v8213), ((v8226 == 1) ? 0x1 : 0x0))
  t145 = concat(0x0, ((((~(v8074) & ~(v8078)) == 1) ? 0x1 : 0x0) & ((v8226 == 1) ? 0x1 : 0x0)))
  t146 = concat(0x0, (((((~(v8074) & ~(v8078)) == 1) ? 0x1 : 0x0) & ((v8226 == 1) ? 0x1 : 0x0)) | (((~(v8204) & ~(v8208)) == 1) ? 0x1 : 0x0)))
  t147 = concat(extract<63:8>(v8291), (((~(v8246) & ~(v8250)) == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v8319)
  t149 = zext<?>(v8328)
  t150 = concat(extract<63:8>(v8329), ((v8342 == 1) ? 0x1 : 0x0))
  t151 = concat(0x0, (extract<7:0>(v8177) + (((((~(v8074) & ~(v8078)) == 1) ? 0x1 : 0x0) & ((v8226 == 1) ? 0x1 : 0x0)) | (((~(v8204) & ~(v8208)) == 1) ? 0x1 : 0x0))))
  t152 = concat(0x0, ((((~(v8091) & ~(v8095)) == 1) ? 0x1 : 0x0) & ((v8342 == 1) ? 0x1 : 0x0)))
  t153 = concat(0x0, (((((~(v8091) & ~(v8095)) == 1) ? 0x1 : 0x0) & ((v8342 == 1) ? 0x1 : 0x0)) | (((~(v8246) & ~(v8250)) == 1) ? 0x1 : 0x0)))
  t154 = concat(0x0, ((((((~(v8091) & ~(v8095)) == 1) ? 0x1 : 0x0) & ((v8342 == 1) ? 0x1 : 0x0)) | (((~(v8246) & ~(v8250)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8177)))
  t155 = concat(0x0, ((extract<7:0>(v8177) + (((((~(v8074) & ~(v8078)) == 1) ? 0x1 : 0x0) & ((v8226 == 1) ? 0x1 : 0x0)) | (((~(v8204) & ~(v8208)) == 1) ? 0x1 : 0x0))) - ((((((~(v8091) & ~(v8095)) == 1) ? 0x1 : 0x0) & ((v8342 == 1) ? 0x1 : 0x0)) | (((~(v8246) & ~(v8250)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8177))))
  t156 = (v8394 & v8168)
  t157 = zext<?>(v8404)
  t158 = (v8405 << 0x3e)
  t159 = (v8396 | v8407)
  t160 = (v8421 - v8414)
  t161 = (v8423 * v7708)
  t162 = (v8431 + v8414)
  t163 = (v8573 * v7641)
  t164 = (v8581 + v8565)
  t165 = (v8608 * v8610)
  t166 = (v8622 * v8620)
  t167 = (v8624 + v8612)
  t168 = (v8616 * v8606)
  t169 = (v8774 * v8610)
  t170 = (v8610 * v8620)
  t171 = (v8776 + v8760)
  t172 = (v8766 + v8784)
  t173 = (v8806 + v8780)
  t174 = (v8814 * v7890)
  t175 = (v8828 + v8784)
  t176 = (v8843 - v8822)
  t177 = (v8859 + v8851)
  t178 = (v8869 + v8822)
  t179 = (v8910 - v8912)
  t180 = (v8912 + v8926)
  t181 = (v8932 - v8926)
  t182 = (v8914 - v8926)
  t183 = (v8940 + v8966)
  t184 = (v8956 - v8966)
  t185 = (v8978 * v7683)
  t186 = (v8986 + v8970)
  t187 = (v9039 - v9037)
  t188 = (v9049 + v9041)
  t189 = (v9051 * v9059)
  t190 = -(v9061)
  t191 = (v9089 - v9061)
  t192 = (v9113 + v9105)
  t193 = (v9135 + v9061)
  t194 = (v9159 + v9151)
  t195 = (v9280 * v9059)
  t196 = (v9262 - v9288)
  t197 = (v9298 + v9292)
  t198 = (v9342 + v9288)
  t199 = (v9366 + v9358)
  t200 = (v9368 + v7423)
  t201 = extract<63:56>(v2048)
  t202 = extract<55:48>(v2048)
  t203 = extract<47:40>(v2048)
  t204 = extract<39:32>(v2048)
  t205 = extract<31:24>(v2048)
  t206 = extract<23:16>(v2048)
  t207 = extract<15:8>(v2048)
  t208 = extract<63:56>(v2050)
  t209 = extract<55:48>(v2050)
  t210 = extract<47:40>(v2050)
  t211 = extract<39:32>(v2050)
  t212 = extract<31:24>(v2050)
  t213 = extract<23:16>(v2050)
  t214 = extract<15:8>(v2050)
  t215 = extract<63:56>(v2054)
  t216 = extract<55:48>(v2054)
  t217 = extract<47:40>(v2054)
  t218 = extract<39:32>(v2054)
  t219 = extract<31:24>(v2054)
  t220 = extract<23:16>(v2054)
  t221 = extract<15:8>(v2054)
  t222 = extract<63:56>(v2058)
  t223 = extract<55:48>(v2058)
  t224 = extract<47:40>(v2058)
  t225 = extract<39:32>(v2058)
  t226 = extract<31:24>(v2058)
  t227 = extract<23:16>(v2058)
  t228 = extract<15:8>(v2058)
  t229 = extract<63:56>(v2056)
  t230 = extract<55:48>(v2056)
  t231 = extract<47:40>(v2056)
  t232 = extract<39:32>(v2056)
  t233 = extract<31:24>(v2056)
  t234 = extract<23:16>(v2056)
  t235 = extract<15:8>(v2056)
  t236 = extract<63:56>(v2051)
  t237 = extract<55:48>(v2051)
  t238 = extract<47:40>(v2051)
  t239 = extract<39:32>(v2051)
  t240 = extract<31:24>(v2051)
  t241 = extract<23:16>(v2051)
  t242 = extract<15:8>(v2051)
  t243 = extract<63:56>(v2053)
  t244 = extract<55:48>(v2053)
  t245 = extract<47:40>(v2053)
  t246 = extract<39:32>(v2053)
  t247 = extract<31:24>(v2053)
  t248 = extract<23:16>(v2053)
  t249 = extract<15:8>(v2053)
  t250 = extract<63:56>(v2055)
  t251 = extract<55:48>(v2055)
  t252 = extract<47:40>(v2055)
  t253 = extract<39:32>(v2055)
  t254 = extract<31:24>(v2055)
  t255 = extract<23:16>(v2055)
  t256 = extract<15:8>(v2055)
  t257 = extract<63:56>(v2057)
  t258 = extract<55:48>(v2057)
  t259 = extract<47:40>(v2057)
  t260 = extract<39:32>(v2057)
  t261 = extract<31:24>(v2057)
  t262 = extract<23:16>(v2057)
  t263 = extract<15:8>(v2057)
  t264 = extract<63:56>(v2403)
  t265 = extract<55:48>(v2403)
  t266 = extract<47:40>(v2403)
  t267 = extract<39:32>(v2403)
  t268 = extract<31:24>(v2403)
  t269 = extract<23:16>(v2403)
  t270 = extract<15:8>(v2403)
  t271 = extract<63:56>(v2059)
  t272 = extract<55:48>(v2059)
  t273 = extract<47:40>(v2059)
  t274 = extract<39:32>(v2059)
  t275 = extract<31:24>(v2059)
  t276 = extract<23:16>(v2059)
  t277 = extract<15:8>(v2059)
  t278 = extract<63:56>(v2049)
  t279 = extract<55:48>(v2049)
  t280 = extract<47:40>(v2049)
  t281 = extract<39:32>(v2049)
  t282 = extract<31:24>(v2049)
  t283 = extract<23:16>(v2049)
  t284 = extract<15:8>(v2049)
  t285 = extract<63:56>(v3298)
  t286 = extract<55:48>(v3298)
  t287 = extract<47:40>(v3298)
  t288 = extract<39:32>(v3298)
  t289 = extract<31:24>(v3298)
  t290 = extract<23:16>(v3298)
  t291 = extract<15:8>(v3298)
  t292 = extract<63:56>(v3311)
  t293 = extract<55:48>(v3311)
  t294 = extract<47:40>(v3311)
  t295 = extract<39:32>(v3311)
  t296 = extract<31:24>(v3311)
  t297 = extract<23:16>(v3311)
  t298 = extract<15:8>(v3311)
  t299 = extract<63:56>(v3326)
  t300 = extract<55:48>(v3326)
  t301 = extract<47:40>(v3326)
  t302 = extract<39:32>(v3326)
  t303 = extract<31:24>(v3326)
  t304 = extract<23:16>(v3326)
  t305 = extract<15:8>(v3326)
  t306 = extract<63:56>(v3339)
  t307 = extract<55:48>(v3339)
  t308 = extract<47:40>(v3339)
  t309 = extract<39:32>(v3339)
  t310 = extract<31:24>(v3339)
  t311 = extract<23:16>(v3339)
  t312 = extract<15:8>(v3339)
  t313 = extract<63:56>(v3378)
  t314 = extract<55:48>(v3378)
  t315 = extract<47:40>(v3378)
  t316 = extract<39:32>(v3378)
  t317 = extract<31:24>(v3378)
  t318 = extract<23:16>(v3378)
  t319 = extract<15:8>(v3378)
  t320 = extract<63:56>(v3391)
  t321 = extract<55:48>(v3391)
  t322 = extract<47:40>(v3391)
  t323 = extract<39:32>(v3391)
  t324 = extract<31:24>(v3391)
  t325 = extract<23:16>(v3391)
  t326 = extract<15:8>(v3391)
  t327 = extract<63:56>(v3404)
  t328 = extract<55:48>(v3404)
  t329 = extract<47:40>(v3404)
  t330 = extract<39:32>(v3404)
  t331 = extract<31:24>(v3404)
  t332 = extract<23:16>(v3404)
  t333 = extract<15:8>(v3404)
  t334 = extract<63:56>(v3417)
  t335 = extract<55:48>(v3417)
  t336 = extract<47:40>(v3417)
  t337 = extract<39:32>(v3417)
  t338 = extract<31:24>(v3417)
  t339 = extract<23:16>(v3417)
  t340 = extract<15:8>(v3417)
  t341 = extract<63:56>(v3430)
  t342 = extract<55:48>(v3430)
  t343 = extract<47:40>(v3430)
  t344 = extract<39:32>(v3430)
  t345 = extract<31:24>(v3430)
  t346 = extract<23:16>(v3430)
  t347 = extract<15:8>(v3430)
  t348 = extract<31:0>(v4487)
  t349 = (v4489 & 0x1fffff)
  t350 = extract<31:0>((v4485 + v4487))
  t351 = (v4502 & 0x1fffff)
  t352 = extract<31:0>(v4515)
  t353 = (v4522 & 0x1fffff)
  t354 = (v4494 - v4505)
  t355 = (0x5f4 + extract<31:0>(v4559))
  t356 = (extract<31:0>(v4515) + v4561)
  t357 = (v4570 & 0x1fffff)
  t358 = extract<31:0>(v4627)
  t359 = (v4634 & 0x1fffff)
  t360 = (v4525 - v4597)
  t361 = (v4561 & 0x1fffff)
  t362 = extract<31:0>(v4678)
  t363 = (v4680 & extract<31:0>(v4559))
  t364 = (v4683 | extract<31:0>(v4662))
  t365 = (extract<31:0>(v4627) + v4691)
  t366 = extract<31:0>(v4750)
  t367 = (v4707 & 0x1fffff)
  t368 = (v4637 - v4765)
  t369 = (v4691 & 0x1fffff)
  t370 = (((((v4802 == 1) ? 0x1 : 0x0) & ((((~(v4656) & ~(v4660)) == 1) ? 0x1 : 0x0) | (((v4676 == 1) ? 0x1 : 0x0) & (((~(v4553) & ~(v4557)) == 1) ? 0x1 : 0x0)))) | (((~(v4775) & ~(v4779)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4750))
  t371 = zext<?>(v4827)
  t372 = extract<63:56>(v4893)
  t373 = extract<55:48>(v4893)
  t374 = extract<47:40>(v4893)
  t375 = extract<39:32>(v4893)
  t376 = extract<31:24>(v4893)
  t377 = extract<23:16>(v4893)
  t378 = extract<15:8>(v4893)
  t379 = (extract<31:0>(v6738) & 0x1)
  t380 = extract<63:56>(v6741)
  t381 = extract<55:48>(v6741)
  t382 = extract<47:40>(v6741)
  t383 = extract<39:32>(v6741)
  t384 = extract<31:24>(v6740)
  t385 = extract<23:16>(v6740)
  t386 = extract<15:8>(v6740)
  t387 = extract<63:56>(v6812)
  t388 = extract<55:48>(v6812)
  t389 = extract<47:40>(v6812)
  t390 = extract<39:32>(v6812)
  t391 = extract<31:24>(v6812)
  t392 = extract<23:16>(v6812)
  t393 = extract<15:8>(v6812)
  t394 = extract<63:56>(v6904)
  t395 = extract<55:48>(v6904)
  t396 = extract<47:40>(v6904)
  t397 = extract<39:32>(v6904)
  t398 = extract<31:24>(v6904)
  t399 = extract<23:16>(v6904)
  t400 = extract<15:8>(v6904)
  t401 = extract<63:56>(v7423)
  t402 = extract<55:48>(v7423)
  t403 = extract<47:40>(v7423)
  t404 = extract<39:32>(v7423)
  t405 = extract<31:24>(v7423)
  t406 = extract<23:16>(v7423)
  t407 = extract<15:8>(v7423)
  t408 = extract<63:56>(v7641)
  t409 = extract<55:48>(v7641)
  t410 = extract<47:40>(v7641)
  t411 = extract<39:32>(v7641)
  t412 = extract<63:56>(v7683)
  t413 = extract<55:48>(v7683)
  t414 = extract<47:40>(v7683)
  t415 = extract<39:32>(v7683)
  t416 = extract<31:24>(v7683)
  t417 = extract<23:16>(v7683)
  t418 = extract<15:8>(v7683)
  t419 = extract<63:56>(v7708)
  t420 = extract<55:48>(v7708)
  t421 = extract<47:40>(v7708)
  t422 = extract<39:32>(v7708)
  t423 = extract<31:24>(v7708)
  t424 = extract<23:16>(v7708)
  t425 = extract<15:8>(v7708)
  t426 = extract<63:56>(v7730)
  t427 = extract<55:48>(v7730)
  t428 = extract<47:40>(v7730)
  t429 = extract<39:32>(v7730)
  t430 = extract<31:24>(v7730)
  t431 = extract<23:16>(v7730)
  t432 = extract<15:8>(v7730)
  t433 = extract<63:56>(v7774)
  t434 = extract<55:48>(v7774)
  t435 = extract<47:40>(v7774)
  t436 = extract<39:32>(v7774)
  t437 = extract<31:24>(v7774)
  t438 = extract<23:16>(v7774)
  t439 = extract<15:8>(v7774)
  t440 = extract<63:56>(v7890)
  t441 = extract<55:48>(v7890)
  t442 = extract<47:40>(v7890)
  t443 = extract<39:32>(v7890)
  t444 = extract<31:24>(v7890)
  t445 = extract<23:16>(v7890)
  t446 = extract<15:8>(v7890)
  t447 = (0xbe925150 | extract<31:0>(v7972))
  t448 = extract<31:0>((v7968 + v7972))
  t449 = (v7982 - v7974)
  t450 = extract<31:0>(v7972)
  t451 = (v7998 & 0x7fffffff)
  t452 = (v7982 & 0x7fffffff)
  t453 = (v7987 & 0x7fffffff)
  t454 = extract<31:0>(v8027)
  t455 = (v8034 & 0x7fffffff)
  t456 = extract<31:0>((v8047 + v8027))
  t457 = (extract<31:0>(v8027) | 0x1)
  t458 = (v8001 - v8009)
  t459 = (v8017 - v8009)
  t460 = (v8054 + extract<31:0>(v8080))
  t461 = (v8116 & 0x7fffffff)
  t462 = (v8116 - v8057)
  t463 = (v8135 - extract<31:0>(v8097))
  t464 = (0x7fffffff & v8144)
  t465 = (v8037 - v8127)
  t466 = (0x1 + extract<31:0>(v8080))
  t467 = (v8212 & 0x7fffffff)
  t468 = (v8153 - v8127)
  t469 = extract<63:56>(v8254)
  t470 = extract<55:48>(v8254)
  t471 = extract<47:40>(v8254)
  t472 = extract<39:32>(v8254)
  t473 = extract<31:24>(v8254)
  t474 = extract<23:16>(v8254)
  t475 = extract<15:8>(v8254)
  t476 = extract<63:56>(v7663)
  t477 = extract<55:48>(v7663)
  t478 = extract<47:40>(v7663)
  t479 = extract<39:32>(v7663)
  t480 = extract<31:24>(v7663)
  t481 = extract<23:16>(v7663)
  t482 = extract<15:8>(v7663)
  t483 = extract<63:56>(v8278)
  t484 = extract<55:48>(v8278)
  t485 = extract<47:40>(v8278)
  t486 = extract<39:32>(v8278)
  t487 = extract<31:24>(v8278)
  t488 = extract<23:16>(v8278)
  t489 = extract<15:8>(v8278)
  t490 = extract<63:56>(v8291)
  t491 = extract<55:48>(v8291)
  t492 = extract<47:40>(v8291)
  t493 = extract<39:32>(v8291)
  t494 = extract<31:24>(v8291)
  t495 = extract<23:16>(v8291)
  t496 = extract<15:8>(v8291)
  t497 = (v8057 + extract<31:0>(v8097))
  t498 = -(v8319)
  t499 = (v8328 & 0x7fffffff)
  t500 = ((extract<7:0>(v8177) + (((((~(v8074) & ~(v8078)) == 1) ? 0x1 : 0x0) & ((v8226 == 1) ? 0x1 : 0x0)) | (((~(v8204) & ~(v8208)) == 1) ? 0x1 : 0x0))) - ((((((~(v8091) & ~(v8095)) == 1) ? 0x1 : 0x0) & ((v8342 == 1) ? 0x1 : 0x0)) | (((~(v8246) & ~(v8250)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8177)))
  t501 = zext<?>(v8403)
  t502 = extract<63:56>(v8435)
  t503 = extract<55:48>(v8435)
  t504 = extract<47:40>(v8435)
  t505 = extract<39:32>(v8435)
  t506 = extract<31:24>(v8435)
  t507 = extract<23:16>(v8435)
  t508 = extract<15:8>(v8435)
  t509 = extract<63:56>(v8585)
  t510 = extract<55:48>(v8585)
  t511 = extract<47:40>(v8585)
  t512 = extract<39:32>(v8585)
  t513 = extract<31:24>(v8585)
  t514 = extract<23:16>(v8585)
  t515 = extract<15:8>(v8585)
  t516 = extract<63:56>(v8891)
  t517 = extract<55:48>(v8891)
  t518 = extract<47:40>(v8891)
  t519 = extract<39:32>(v8891)
  t520 = extract<31:24>(v8891)
  t521 = extract<23:16>(v8891)
  t522 = extract<15:8>(v8891)
  t523 = extract<63:56>(v8990)
  t524 = extract<55:48>(v8990)
  t525 = extract<47:40>(v8990)
  t526 = extract<39:32>(v8990)
  t527 = extract<31:24>(v8990)
  t528 = extract<23:16>(v8990)
  t529 = extract<15:8>(v8990)
  t530 = extract<63:56>(v9169)
  t531 = extract<55:48>(v9169)
  t532 = extract<47:40>(v9169)
  t533 = extract<39:32>(v9169)
  t534 = extract<31:24>(v9169)
  t535 = extract<23:16>(v9169)
  t536 = extract<15:8>(v9169)
  t537 = extract<7:0>(v9442)
  t538 = (0x2 * extract<7:0>(v9442))
  t539 = (0x3 * extract<7:0>(v9442))
  t540 = (0x4 * extract<7:0>(v9442))
  t541 = (0x5 * extract<7:0>(v9442))
  t542 = (0x6 * extract<7:0>(v9442))
  t543 = (0x7 * extract<7:0>(v9442))
  t544 = (0x8 * extract<7:0>(v9442))
  t545 = (0x9 * extract<7:0>(v9442))
  t546 = (0xa * extract<7:0>(v9442))
  t547 = (0xb * extract<7:0>(v9442))
  t548 = (0xc * extract<7:0>(v9442))
  t549 = (0xd * extract<7:0>(v9442))
  t550 = (0xe * extract<7:0>(v9442))
  t551 = (0xf * extract<7:0>(v9442))
  t552 = (0x10 * extract<7:0>(v9442))
  t553 = (0x11 * extract<7:0>(v9442))
  t554 = (0x12 * extract<7:0>(v9442))
  t555 = (0x13 * extract<7:0>(v9442))
  t556 = (0x14 * extract<7:0>(v9442))
  t557 = (0x15 * extract<7:0>(v9442))
  t558 = (0x16 * extract<7:0>(v9442))
  t559 = (0x17 * extract<7:0>(v9442))
  t560 = (0x18 * extract<7:0>(v9442))
  t561 = (0x19 * extract<7:0>(v9442))
  t562 = (0x1a * extract<7:0>(v9442))
  t563 = (0x1b * extract<7:0>(v9442))
  t564 = (0x1c * extract<7:0>(v9442))
  t565 = (0x1d * extract<7:0>(v9442))
  t566 = (0x1e * extract<7:0>(v9442))
  t567 = (0x1f * extract<7:0>(v9442))
  t568 = (0x20 * extract<7:0>(v9442))
  t569 = (0x21 * extract<7:0>(v9442))
  t570 = (0x22 * extract<7:0>(v9442))
  t571 = (0x23 * extract<7:0>(v9442))
  t572 = (0x24 * extract<7:0>(v9442))
  t573 = (0x25 * extract<7:0>(v9442))
  t574 = (0x26 * extract<7:0>(v9442))
  t575 = (0x27 * extract<7:0>(v9442))
  t576 = (0x28 * extract<7:0>(v9442))
  t577 = (0x29 * extract<7:0>(v9442))
  t578 = (0x2a * extract<7:0>(v9442))
  t579 = (0x2b * extract<7:0>(v9442))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14014612e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1429a2a26: mov rbp, rsp
    rbp = v2770;

    // 0x1429a2a30: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x1429a2a3f: sub rax, r11
    rax = v2794;

    // 0x1429a2a4c: mov rdi, r11
    rdi = v2792;

    // 0x1429a2a4f: xor rdi, rsi
    rdi = v2804;

    // 0x1429a2a56: mov rcx, rdi
    rcx = v2815;

    // 0x1429a2a5d: mov rdx, rdi
    rdx = v2815;

    // 0x1429a2a64: shr rdx, cl
    rdx = v2830;

    // 0x1429a2a71: mov r9, r11
    r9 = v2792;

    // 0x1429a2a74: xor r9, r8
    r9 = v2844;

    // 0x1429a2a7b: mov rcx, r9
    rcx = v2855;

    // 0x1429a2a82: mov r10, r9
    r10 = v2855;

    // 0x1429a2aaa: mov r8, rcx
    r8 = v2915;

    // 0x1429a2abe: mov rsi, r11
    rsi = v2792;

    // 0x1429a2ac1: xor rsi, rdx
    rsi = v2935;

    // 0x1429a2ac8: mov rcx, rsi
    rcx = v2946;

    // 0x1429a2acf: mov rdi, rsi
    rdi = v2946;

    // 0x1429a2afd: or rcx, r8
    rcx = v2922;

    // 0x1429a2b0d: mov rdi, r11
    rdi = v2792;

    // 0x1429a2b10: xor rdi, rsi
    rdi = v3040;

    // 0x1429a2b17: mov rcx, rdi
    rcx = v3051;

    // 0x1429a2b1e: mov r8, rdi
    r8 = v3051;

    // 0x1429a2b28: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1429a2b5c: imul rax, rcx
    rax = v2796;

    // 0x1429a2b72: mov r10, rdx
    r10 = v3163;

    // 0x1429a2b8e: mov rsi, rdx
    rsi = v3195;

    // 0x1429a2b95: mov rdx, r12
    rdx = v2673;

    // 0x1429a2ba6: mov rcx, rdi
    rcx = v3223;

    // 0x1429a2ba9: mov r12, rdi
    r12 = v3223;

    // 0x1429a2bb0: sub rcx, r11
    rcx = v3225;

    // 0x1429a2bb6: add rax, r11
    rax = v3142;

    // 0x1429a2bb9: imul rcx, rsi
    rcx = v3248;

    // 0x1429a2bcc: mov rdi, qword ptr [rdx]
    rdi = v2710;

    // 0x1429a2bd6: mov rdi, qword ptr [rdx + 8]
    rdi = v2048;

    // 0x1429a2be1: mov rdi, qword ptr [rdx + 0x30]
    rdi = v2050;

    // 0x1429a2bf0: mov r8, qword ptr [rdx + 0x50]
    r8 = v2054;

    // 0x1429a2bfb: mov r8, qword ptr [rdx + 0x88]
    r8 = v2058;

    // 0x1429a2c09: mov r8, qword ptr [rdx + 0xa8]
    r8 = v2315;

    // 0x1429a2c14: mov r8, qword ptr [rdx + 0xc0]
    r8 = v2390;

    // 0x1429a2c1f: mov r8, qword ptr [rdx + 0xe8]
    r8 = v2051;

    // 0x1429a2c2d: mov r8, qword ptr [rdx + 0xf8]
    r8 = v2053;

    // 0x1429a2c38: mov r8, qword ptr [rdx + 0x100]
    r8 = v2055;

    // 0x1429a2c46: mov r8, qword ptr [rdx + 0x150]
    r8 = v2403;

    // 0x1429a2c54: mov r8, qword ptr [rdx + 0x170]
    r8 = v2049;

    // 0x1429a2c6b: mov rdx, rdi
    rdx = v3324;

    // 0x1429a2c79: mov rax, rdx
    rax = v3452;

    // 0x1429a2c98: mov rcx, rdx
    rcx = v3452;

    // 0x1429a2cc5: mov r8, rdx
    r8 = v3452;

    // 0x1429a2cc8: mov r11, rdx
    r11 = v3452;

    // 0x1429a2ce6: btr rdi, 0x3f
    rdi = v3591;

    // 0x1429a2ceb: or rdi, rsi
    rdi = v3654;

    // 0x1429a2d04: or r10, rdx
    r10 = v3680;

    // 0x1429a2d07: mov rsi, r12
    rsi = v3227;

    // 0x1429a2d0d: imul rsi, r10
    rsi = v3702;

    // 0x1429a2d11: mov rbx, r10
    rbx = v3693;

    // 0x1429a2d31: mov r9, rax
    r9 = v3755;

    // 0x1429a2d70: btr rdi, 0x3f
    rdi = v3831;

    // 0x1429a2d75: or rdi, rax
    rdi = v3871;

    // 0x1429a2d82: mov r8, rdx
    r8 = v3727;

    // 0x1429a2d8c: mov rcx, r8
    rcx = v3891;

    // 0x1429a2d93: mov rax, r8
    rax = v3891;

    // 0x1429a2da7: mov r10, rdx
    r10 = v3727;

    // 0x1429a2db1: mov rcx, r10
    rcx = v3931;

    // 0x1429a2db8: mov r11, r10
    r11 = v3931;

    // 0x1429a2df1: mov r8, rdx
    r8 = v3727;

    // 0x1429a2dfb: mov rcx, r8
    rcx = v4020;

    // 0x1429a2e02: mov r9, r8
    r9 = v4020;

    // 0x1429a2e39: mov r8, rdx
    r8 = v3727;

    // 0x1429a2e43: mov rcx, r8
    rcx = v4114;

    // 0x1429a2e4a: mov r9, r8
    r9 = v4114;

    // 0x1429a2e7c: mov rax, r11
    rax = v4182;

    // 0x1429a2e86: mov r8, rcx
    r8 = v4175;

    // 0x1429a2e8d: mov rcx, r12
    rcx = v3227;

    // 0x1429a2e93: lea rsi, [rax + rdi]
    rsi = v3873;

    // 0x1429a2e97: sub rcx, rax
    rcx = v4213;

    // 0x1429a2e9a: imul rcx, rbx
    rcx = v4223;

    // 0x1429a2eba: mov rcx, r11
    rcx = v4182;

    // 0x1429a2ebd: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3352;

    // 0x1429a2ee5: mov r14, qword ptr [rbp - 0x60]
    r14 = v3365;

    // 0x1429a2efd: imul rdi, qword ptr [rbp - 0x40]
    rdi = v4338;

    // 0x1429a2f26: add rbx, r10
    rbx = v4389;

    // 0x1429a2f29: mov r10, r12
    r10 = v3227;

    // 0x1429a2f3b: imul rbx, qword ptr [rbp - 8]
    rbx = v4401;

    // 0x1429a2f46: imul rsi, qword ptr [rbp - 0x18]
    rsi = v4455;

    // 0x1429a2f5c: mov r8, qword ptr [rbp - 0x10]
    r8 = v3391;

    // 0x1429a2f60: mov ecx, r8d
    rcx = t1;

    // 0x1429a2f68: and ecx, edx
    rcx = t2;

    // 0x1429a2f6a: lea r12d, [rax + r8]
    r12 = t3;

    // 0x1429a2f6e: and r12d, edx
    r12 = t4;

    // 0x1429a2f71: mov r9, r8
    r9 = v4487;

    // 0x1429a2f74: shr r9, 0x15
    r9 = t5;

    // 0x1429a2f78: mov esi, r9d
    rsi = t6;

    // 0x1429a2f7b: and esi, edx
    rsi = t7;

    // 0x1429a2f7d: mov r13, rax
    r13 = v4485;

    // 0x1429a2f80: mov rdi, rax
    rdi = v4485;

    // 0x1429a2f8c: seta bl
    rbx = t8;

    // 0x1429a2f8f: add r13d, ebx
    r13 = t9;

    // 0x1429a2f92: add r9d, r13d
    r9 = t10;

    // 0x1429a2f95: mov eax, r9d
    rax = t10;

    // 0x1429a2f98: shl r9, 0x15
    r9 = t11;

    // 0x1429a2f9c: or r12, r9
    r12 = t12;

    // 0x1429a2fa4: and eax, ecx
    rax = t13;

    // 0x1429a2fa6: mov rdx, rdi
    rdx = v4535;

    // 0x1429a2fb4: mov r9, r8
    r9 = v4487;

    // 0x1429a2fb7: shr r9, 0x2a
    r9 = t14;

    // 0x1429a2fbb: mov r15d, r9d
    r15 = t15;

    // 0x1429a2fbe: and r15d, ecx
    r15 = t16;

    // 0x1429a2fcb: seta cl
    rcx = t17;

    // 0x1429a2fd7: sete sil
    rsi = t18;

    // 0x1429a2fdb: mov r13d, esi
    r13 = t19;

    // 0x1429a2fde: and r13d, ebx
    r13 = t20;

    // 0x1429a2fe1: or r13d, ecx
    r13 = t21;

    // 0x1429a2fe4: add r13d, edx
    r13 = t21;

    // 0x1429a2fe7: add r9d, r13d
    r9 = t22;

    // 0x1429a2fea: mov eax, r9d
    rax = t22;

    // 0x1429a2fed: shl r9, 0x2a
    r9 = t23;

    // 0x1429a2ffb: and r12, rdx
    r12 = t24;

    // 0x1429a2ffe: or r12, r9
    r12 = t25;

    // 0x1429a3001: mov rdx, rdi
    rdx = v4535;

    // 0x1429a3008: shr r8, 0x3f
    r8 = t26;

    // 0x1429a300c: xor r8d, edx
    r8 = t27;

    // 0x1429a300f: and eax, r14d
    rax = t28;

    // 0x1429a3015: seta al
    rax = t29;

    // 0x1429a3018: and sil, bl
    rsi = t30;

    // 0x1429a301b: or cl, sil
    rcx = t31;

    // 0x1429a3025: sete dl
    rdx = t32;

    // 0x1429a3028: and dl, cl
    rdx = t33;

    // 0x1429a302a: or dl, al
    rdx = t34;

    // 0x1429a302c: xor dl, r8b
    rdx = t35;

    // 0x1429a302f: movzx eax, dl
    rax = t36;

    // 0x1429a3032: shl rax, 0x3f
    rax = t37;

    // 0x1429a3036: btr r12, 0x3f
    r12 = t38;

    // 0x1429a303b: or r12, rax
    r12 = t39;

    // 0x1429a3045: sub rax, r12
    rax = t40;

    // 0x1429a3048: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4175;

    // 0x1429a305e: sub rcx, r12
    rcx = t41;

    // 0x1429a3061: sub rcx, rax
    rcx = v4877;

    // 0x1429a3064: imul rcx, qword ptr [rbp - 0x90]
    rcx = v4885;

    // 0x1429a307a: mov r14, qword ptr [rbp - 0x50]
    r14 = v3080;

    // 0x1429a3081: mov r13, qword ptr [rbp - 0x28]
    r13 = v4272;

    // 0x1429a3085: mov rcx, r13
    rcx = v4919;

    // 0x1429a30bc: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3124;

    // 0x1429a30c0: imul r11, rdi
    r11 = v4968;

    // 0x1429a30db: add rsi, rdx
    rsi = v5000;

    // 0x1429a30eb: mov r10, qword ptr [rbp - 8]
    r10 = v3195;

    // 0x1429a30ef: imul rsi, r10
    rsi = v5012;

    // 0x1429a30f9: mov r8, qword ptr [rbp - 0x18]
    r8 = v3680;

    // 0x1429a30fd: imul rcx, r8
    rcx = v5058;

    // 0x1429a3115: mov rcx, r13
    rcx = v4919;

    // 0x1429a3118: mov r9, r13
    r9 = v4919;

    // 0x1429a3148: imul r9, rdi
    r9 = v5149;

    // 0x1429a3163: add rcx, rsi
    rcx = v5179;

    // 0x1429a3166: imul rcx, r10
    rcx = v5191;

    // 0x1429a318a: imul rsi, r8
    rsi = v5230;

    // 0x1429a31af: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3352;

    // 0x1429a31cc: add r9, r8
    r9 = v5332;

    // 0x1429a3205: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2792;

    // 0x1429a3209: mov rbx, rcx
    rbx = v5401;

    // 0x1429a320f: mov rax, rcx
    rax = v5401;

    // 0x1429a3220: mov rsi, r11
    rsi = v5428;

    // 0x1429a322e: mov r8, rdi
    r8 = v5441;

    // 0x1429a3240: add r8, rdx
    r8 = v5454;

    // 0x1429a3243: mov rdx, r8
    rdx = v5469;

    // 0x1429a3246: add r8, rsi
    r8 = v5434;

    // 0x1429a3253: mov r13, r8
    r13 = v5479;

    // 0x1429a3259: mov r10, r8
    r10 = v5479;

    // 0x1429a325c: add r8, rsi
    r8 = v5487;

    // 0x1429a325f: add r13, r13
    r13 = v5491;

    // 0x1429a3262: mov rsi, r8
    rsi = v5500;

    // 0x1429a3265: sub r8, r13
    r8 = v5500;

    // 0x1429a3268: imul r15, qword ptr [rbp - 8]
    r15 = v5391;

    // 0x1429a3280: mov r13, rcx
    r13 = v5401;

    // 0x1429a32cd: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4860;

    // 0x1429a32d4: lea rcx, [rcx + r12]
    rcx = v4841;

    // 0x1429a32da: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4235;

    // 0x1429a32e1: mov rax, qword ptr [rbp - 0x10]
    rax = v4893;

    // 0x1429a3348: mov r8, rax
    r8 = v5815;

    // 0x1429a3355: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2792;

    // 0x1429a3359: xor rdx, rax
    rdx = v5825;

    // 0x1429a3360: mov rcx, rdx
    rcx = v5836;

    // 0x1429a3367: mov rdi, rdx
    rdi = v5836;

    // 0x1429a3371: mov r14, qword ptr [rbp - 0x18]
    r14 = v3680;

    // 0x1429a3375: imul rsi, r14
    rsi = v5805;

    // 0x1429a338a: mov r8, rdi
    r8 = v5897;

    // 0x1429a3397: mov rsi, r11
    rsi = v5677;

    // 0x1429a33a1: mov rcx, rsi
    rcx = v5914;

    // 0x1429a33a8: mov rdx, rsi
    rdx = v5914;

    // 0x1429a33b6: mov r10, r8
    r10 = v5943;

    // 0x1429a33d1: mov rsi, r11
    rsi = v5677;

    // 0x1429a33db: mov rcx, rsi
    rcx = v5985;

    // 0x1429a33e2: mov rdi, rsi
    rdi = v5985;

    // 0x1429a340d: mov r8, r11
    r8 = v5677;

    // 0x1429a3417: mov rcx, r8
    rcx = v6052;

    // 0x1429a341e: mov rsi, r8
    rsi = v6052;

    // 0x1429a343c: mov r8, r11
    r8 = v5677;

    // 0x1429a3446: mov rcx, r8
    rcx = v6110;

    // 0x1429a344d: mov r9, r8
    r9 = v6110;

    // 0x1429a3485: imul rax, qword ptr [rbp - 0x40]
    rax = v6186;

    // 0x1429a3497: mov r10, rax
    r10 = v6194;

    // 0x1429a34c2: mov rcx, qword ptr [rbp - 8]
    rcx = v3195;

    // 0x1429a34c8: mov rsi, rax
    rsi = v6263;

    // 0x1429a34cf: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4175;

    // 0x1429a34e3: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3727;

    // 0x1429a34f1: mov rcx, rdx
    rcx = v6314;

    // 0x1429a34f8: mov rdi, rdx
    rdi = v6314;

    // 0x1429a3514: imul r8, rsi
    r8 = v6200;

    // 0x1429a3520: mov rax, rdi
    rax = v6354;

    // 0x1429a353d: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3326;

    // 0x1429a3544: mov rdi, r11
    rdi = v6411;

    // 0x1429a3547: xor rdi, rdx
    rdi = t42;

    // 0x1429a354a: imul rdi, rdx
    rdi = t43;

    // 0x1429a354e: mov rcx, rdi
    rcx = v6422;

    // 0x1429a3551: shr rcx, 0x3c
    rcx = t44;

    // 0x1429a3555: mov rax, rdi
    rax = v6422;

    // 0x1429a3558: shr rax, 0x20
    rax = t45;

    // 0x1429a355c: shr rax, cl
    rax = t46;

    // 0x1429a3569: mov r9, r11
    r9 = v6411;

    // 0x1429a356c: xor r9, r8
    r9 = t47;

    // 0x1429a356f: imul r9, r8
    r9 = t48;

    // 0x1429a3573: mov rcx, r9
    rcx = v6462;

    // 0x1429a3576: shr rcx, 0x3c
    rcx = t49;

    // 0x1429a357a: mov r10, r9
    r10 = v6462;

    // 0x1429a357d: shr r10, 0x20
    r10 = t50;

    // 0x1429a3581: shr r10, cl
    r10 = t51;

    // 0x1429a3584: xor rax, rdi
    rax = t52;

    // 0x1429a3587: imul rax, rdx
    rax = t53;

    // 0x1429a358b: xor r10, r9
    r10 = t54;

    // 0x1429a358e: imul r10, r8
    r10 = t55;

    // 0x1429a3592: xor r10, rax
    r10 = t56;

    // 0x1429a359f: xor rdx, r10
    rdx = t57;

    // 0x1429a35ac: mov r8, r11
    r8 = v6411;

    // 0x1429a35af: xor r8, rdi
    r8 = t58;

    // 0x1429a35b2: imul r8, rdi
    r8 = t59;

    // 0x1429a35b6: mov rcx, r8
    rcx = v6540;

    // 0x1429a35b9: shr rcx, 0x3c
    rcx = t60;

    // 0x1429a35bd: mov r9, r8
    r9 = v6540;

    // 0x1429a35c0: shr r9, 0x20
    r9 = t61;

    // 0x1429a35c4: shr r9, cl
    r9 = t62;

    // 0x1429a35c7: xor r9, r8
    r9 = t63;

    // 0x1429a35ca: imul r9, rdi
    r9 = t64;

    // 0x1429a35ce: xor r9, rax
    r9 = t65;

    // 0x1429a35db: xor rdi, r9
    rdi = t66;

    // 0x1429a35e8: mov r9, r11
    r9 = v6411;

    // 0x1429a35eb: xor r9, r8
    r9 = t67;

    // 0x1429a35ee: imul r9, r8
    r9 = t68;

    // 0x1429a35f2: mov rcx, r9
    rcx = v6607;

    // 0x1429a35f5: shr rcx, 0x3c
    rcx = t69;

    // 0x1429a35f9: mov r10, r9
    r10 = v6607;

    // 0x1429a35fc: shr r10, 0x20
    r10 = t70;

    // 0x1429a3600: shr r10, cl
    r10 = t71;

    // 0x1429a3603: or rdi, rdx
    rdi = t72;

    // 0x1429a3606: xor r10, r9
    r10 = t73;

    // 0x1429a3609: imul r10, r8
    r10 = t74;

    // 0x1429a360d: xor r10, rax
    r10 = t75;

    // 0x1429a361a: xor rcx, r10
    rcx = t76;

    // 0x1429a3625: mov r8, qword ptr [rbp - 0x50]
    r8 = v3080;

    // 0x1429a3629: mov rdx, r14
    rdx = v5865;

    // 0x1429a3633: add r12, rsi
    r12 = v6387;

    // 0x1429a3643: imul r15, r8
    r15 = v6717;

    // 0x1429a3647: or rcx, rdi
    rcx = t77;

    // 0x1429a364f: sete cl
    rcx = t78;

    // 0x1429a3652: and ecx, edx
    rcx = t79;

    // 0x1429a3654: mov rsi, rcx
    rsi = v6741;

    // 0x1429a3665: mov rdi, r11
    rdi = v6411;

    // 0x1429a3668: xor rdi, rdx
    rdi = t80;

    // 0x1429a366b: imul rdi, rdx
    rdi = t81;

    // 0x1429a366f: mov rcx, rdi
    rcx = v6772;

    // 0x1429a3672: shr rcx, 0x3c
    rcx = t82;

    // 0x1429a3676: mov r9, rdi
    r9 = v6772;

    // 0x1429a3679: shr r9, 0x20
    r9 = t83;

    // 0x1429a367d: shr r9, cl
    r9 = t84;

    // 0x1429a3680: xor r9, rdi
    r9 = t85;

    // 0x1429a3683: imul r9, rdx
    r9 = t86;

    // 0x1429a3687: xor r9, rax
    r9 = t87;

    // 0x1429a3691: mov rax, r9
    rax = v6812;

    // 0x1429a3694: sub rax, r12
    rax = t88;

    // 0x1429a3697: sub rax, r15
    rax = t89;

    // 0x1429a36a4: add r14, rax
    r14 = t90;

    // 0x1429a36b1: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3452;

    // 0x1429a36b8: mov r9, r11
    r9 = v6860;

    // 0x1429a36c2: mov rcx, r9
    rcx = v6871;

    // 0x1429a36c9: mov rdx, r9
    rdx = v6871;

    // 0x1429a36d3: imul r14, rsi
    r14 = t91;

    // 0x1429a36d7: lea rax, [r15 + r14]
    rax = t92;

    // 0x1429a36ef: sub r8, rax
    r8 = t93;

    // 0x1429a3703: mov r10, r11
    r10 = v6860;

    // 0x1429a370d: mov rcx, r10
    rcx = v6957;

    // 0x1429a3714: mov rdi, r10
    rdi = v6957;

    // 0x1429a3732: mov r10, r11
    r10 = v6860;

    // 0x1429a3735: mov rax, r11
    rax = v6860;

    // 0x1429a373f: mov rcx, r10
    rcx = v7017;

    // 0x1429a3746: mov r11, r10
    r11 = v7017;

    // 0x1429a3781: mov r10, rax
    r10 = v7008;

    // 0x1429a378b: mov rcx, r10
    rcx = v7100;

    // 0x1429a3792: mov r11, r10
    r11 = v7100;

    // 0x1429a3799: shr r11, cl
    r11 = v7115;

    // 0x1429a37b3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5259;

    // 0x1429a37b9: mov r13, qword ptr [rbp - 0x50]
    r13 = v3080;

    // 0x1429a37d6: mov rbx, r9
    rbx = v7200;

    // 0x1429a37e3: mov r9, rax
    r9 = v7008;

    // 0x1429a37ed: mov rcx, r9
    rcx = v7215;

    // 0x1429a37f4: mov rax, r9
    rax = v7215;

    // 0x1429a3808: mov r10, qword ptr [rbp - 0x80]
    r10 = v5080;

    // 0x1429a382d: sub rax, r14
    rax = t94;

    // 0x1429a3830: sub rax, r8
    rax = v7313;

    // 0x1429a383d: add rdx, rax
    rdx = t95;

    // 0x1429a3840: mov r12, qword ptr [rbp - 0x20]
    r12 = v6194;

    // 0x1429a384f: add r12, qword ptr [rbp - 0x68]
    r12 = v7349;

    // 0x1429a3853: add r12, qword ptr [rbp - 0x108]
    r12 = t96;

    // 0x1429a385a: add r12, r8
    r12 = v7365;

    // 0x1429a386b: add r12, rax
    r12 = t97;

    // 0x1429a386e: mov rsi, r13
    rsi = v7160;

    // 0x1429a3879: mov rax, qword ptr [rbp - 0xc0]
    rax = v4535;

    // 0x1429a3880: shr rax, cl
    rax = v7414;

    // 0x1429a3883: add r12, rdx
    r12 = v7387;

    // 0x1429a388a: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3298;

    // 0x1429a3891: sub rdx, rax
    rdx = t98;

    // 0x1429a3894: mov rcx, rdx
    rcx = v7444;

    // 0x1429a3897: mov r10, qword ptr [rbp - 0x40]
    r10 = v3124;

    // 0x1429a389b: imul rcx, r10
    rcx = v7452;

    // 0x1429a389f: add rax, rcx
    rax = t99;

    // 0x1429a38a2: mov r9, r11
    r9 = v7248;

    // 0x1429a38a5: sub r9, rax
    r9 = t100;

    // 0x1429a38a8: mov r13, qword ptr [rbp - 0x10]
    r13 = v6263;

    // 0x1429a38ac: imul r9, r13
    r9 = v7470;

    // 0x1429a38b0: add rcx, r9
    rcx = t101;

    // 0x1429a38b3: sub rdx, rcx
    rdx = t102;

    // 0x1429a38b6: mov r8, qword ptr [rbp - 0x38]
    r8 = v6285;

    // 0x1429a38ba: mov rcx, r8
    rcx = v7500;

    // 0x1429a38c1: mov rdi, rdx
    rdi = v7492;

    // 0x1429a38d1: sub rdx, rax
    rdx = t103;

    // 0x1429a38d4: sub rdx, rcx
    rdx = v7519;

    // 0x1429a38d7: sub rdx, r9
    rdx = t104;

    // 0x1429a38e4: add rsi, rdx
    rsi = t105;

    // 0x1429a38e7: add r9, rax
    r9 = t106;

    // 0x1429a38ea: sub rdi, rcx
    rdi = v7508;

    // 0x1429a38ed: add r9, rcx
    r9 = v7553;

    // 0x1429a38f0: mov r15, qword ptr [rbp - 0x48]
    r15 = v6689;

    // 0x1429a38f4: imul rsi, r15
    rsi = v7545;

    // 0x1429a38f8: sub rdi, rsi
    rdi = t107;

    // 0x1429a38fb: add r9, rsi
    r9 = t108;

    // 0x1429a38fe: mov rax, rbx
    rax = v7261;

    // 0x1429a3901: mov r12, rbx
    r12 = v7261;

    // 0x1429a3908: mov r11, qword ptr [rbp - 0x18]
    r11 = v6741;

    // 0x1429a390c: or rax, r11
    rax = v7614;

    // 0x1429a390f: mov rdx, r15
    rdx = v7577;

    // 0x1429a3912: mov rcx, qword ptr [rbp - 8]
    rcx = v7169;

    // 0x1429a3916: or rdx, rcx
    rdx = v7623;

    // 0x1429a3919: or rdx, rax
    rdx = t109;

    // 0x1429a391c: or rax, rcx
    rax = v7616;

    // 0x1429a3923: imul rdi, rax
    rdi = t110;

    // 0x1429a3927: add r9, rdi
    r9 = t111;

    // 0x1429a392a: mov rax, qword ptr [rbp - 0xd0]
    rax = v3311;

    // 0x1429a3931: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3404;

    // 0x1429a3938: sub rax, rcx
    rax = t112;

    // 0x1429a393b: or rdx, r8
    rdx = v7634;

    // 0x1429a3945: or rdx, r10
    rdx = t113;

    // 0x1429a3948: or rdx, r13
    rdx = t114;

    // 0x1429a394b: imul rax, rdx
    rax = t115;

    // 0x1429a3953: add rax, rcx
    rax = t116;

    // 0x1429a395d: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3102;

    // 0x1429a3964: or rsi, qword ptr [rbp - 0xb0]
    rsi = v2915;

    // 0x1429a396b: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3452;

    // 0x1429a3972: mov rax, qword ptr [rbp - 0x58]
    rax = v2792;

    // 0x1429a3976: sub rcx, rax
    rcx = v7758;

    // 0x1429a3979: imul rcx, rdx
    rcx = t117;

    // 0x1429a397d: add rcx, rax
    rcx = v7770;

    // 0x1429a3995: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3352;

    // 0x1429a39a0: or rsi, qword ptr [rbp - 0xb8]
    rsi = v3006;

    // 0x1429a39ab: or r14, r13
    r14 = v7478;

    // 0x1429a39ae: mov r10, r14
    r10 = v7819;

    // 0x1429a39b1: imul r10, rdi
    r10 = v7797;

    // 0x1429a39bf: mov rax, r10
    rax = v7828;

    // 0x1429a39e6: add rax, rcx
    rax = v7840;

    // 0x1429a39e9: sub r10, rcx
    r10 = v7848;

    // 0x1429a39ec: or r11, r15
    r11 = t118;

    // 0x1429a39f6: mov rcx, rdi
    rcx = v7858;

    // 0x1429a3a00: add rax, rcx
    rax = v7874;

    // 0x1429a3a03: sub r10, rcx
    r10 = v7882;

    // 0x1429a3a06: or r12, qword ptr [rbp - 8]
    r12 = v7169;

    // 0x1429a3a12: add r10, rax
    r10 = v7922;

    // 0x1429a3a15: mov r12, qword ptr [rbp - 0xc0]
    r12 = v4535;

    // 0x1429a3a1f: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3339;

    // 0x1429a3a26: or eax, edx
    rax = t119;

    // 0x1429a3a28: lea r8d, [r12 + rdx]
    r8 = t120;

    // 0x1429a3a2c: mov ebx, r8d
    rbx = t120;

    // 0x1429a3a2f: sub r8d, eax
    r8 = t121;

    // 0x1429a3a37: mov ecx, edx
    rcx = t122;

    // 0x1429a3a39: and ecx, edi
    rcx = t123;

    // 0x1429a3a3b: and ebx, edi
    rbx = t124;

    // 0x1429a3a3d: and r8d, edi
    r8 = t125;

    // 0x1429a3a40: mov rax, rdx
    rax = v7972;

    // 0x1429a3a43: shr rax, 0x1f
    rax = t126;

    // 0x1429a3a47: mov r15d, eax
    r15 = t127;

    // 0x1429a3a4a: and r15d, edi
    r15 = t128;

    // 0x1429a3a4d: mov rdx, r12
    rdx = v7968;

    // 0x1429a3a54: lea r11d, [rdx + rax]
    r11 = t129;

    // 0x1429a3a58: or eax, edx
    rax = t130;

    // 0x1429a3a5e: seta sil
    rsi = t131;

    // 0x1429a3a67: seta cl
    rcx = t132;

    // 0x1429a3a74: mov r13, qword ptr [rbp - 0x90]
    r13 = v5344;

    // 0x1429a3a7b: mov r12, qword ptr [rbp - 0x128]
    r12 = v5871;

    // 0x1429a3a86: add r11d, esi
    r11 = t133;

    // 0x1429a3a89: mov ebx, r11d
    rbx = t133;

    // 0x1429a3a8c: and ebx, edi
    rbx = t134;

    // 0x1429a3a8e: sub r11d, eax
    r11 = t135;

    // 0x1429a3a91: sub r11d, ecx
    r11 = t136;

    // 0x1429a3a94: and edi, r11d
    rdi = t137;

    // 0x1429a3a97: shl r11, 0x1f
    r11 = t138;

    // 0x1429a3a9b: or r8, r11
    r8 = t139;

    // 0x1429a3a9e: mov r12, qword ptr [rbp - 0xe8]
    r12 = v3339;

    // 0x1429a3aa5: shr r12, 0x3e
    r12 = t140;

    // 0x1429a3aa9: mov r13, qword ptr [rbp - 0xc0]
    r13 = v4535;

    // 0x1429a3ab7: or r11b, r12b
    r11 = t141;

    // 0x1429a3abd: seta r15b
    r15 = t142;

    // 0x1429a3ac1: add edx, esi
    rdx = t143;

    // 0x1429a3ac9: sete dl
    rdx = t144;

    // 0x1429a3acc: and sil, dl
    rsi = t145;

    // 0x1429a3acf: or sil, r15b
    rsi = t146;

    // 0x1429a3ad4: mov rdi, qword ptr [rbp - 0x148]
    rdi = v2673;

    // 0x1429a3adb: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7423;

    // 0x1429a3ae6: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v7730;

    // 0x1429a3af1: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7774;

    // 0x1429a3afc: seta dl
    rdx = t147;

    // 0x1429a3b06: mov r9, rdi
    r9 = v8252;

    // 0x1429a3b09: add eax, ecx
    rax = t148;

    // 0x1429a3b0b: neg eax
    rax = t149;

    // 0x1429a3b12: sete al
    rax = t150;

    // 0x1429a3b15: mov rdi, r13
    rdi = v8186;

    // 0x1429a3b18: add dil, r12b
    rdi = t141;

    // 0x1429a3b1b: add dil, sil
    rdi = t151;

    // 0x1429a3b1e: and cl, al
    rcx = t152;

    // 0x1429a3b20: or cl, dl
    rcx = t153;

    // 0x1429a3b22: add cl, r11b
    rcx = t154;

    // 0x1429a3b25: sub dil, cl
    rdi = t155;

    // 0x1429a3b32: and rax, r8
    rax = t156;

    // 0x1429a3b35: movzx ecx, dil
    rcx = t157;

    // 0x1429a3b39: shl rcx, 0x3e
    rcx = t158;

    // 0x1429a3b3d: or rax, rcx
    rax = t159;

    // 0x1429a3b40: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3378;

    // 0x1429a3b47: sub rcx, rax
    rcx = t160;

    // 0x1429a3b4a: imul rcx, qword ptr [rbp - 0x68]
    rcx = t161;

    // 0x1429a3b4f: add rcx, rax
    rcx = t162;

    // 0x1429a3b59: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2792;

    // 0x1429a3b5d: mov rax, rcx
    rax = v8454;

    // 0x1429a3b66: add rax, qword ptr [rbp - 0xd8]
    rax = v4235;

    // 0x1429a3b70: mov rdi, rcx
    rdi = v8473;

    // 0x1429a3b80: mov rsi, qword ptr [rbp - 0x120]
    rsi = v6237;

    // 0x1429a3b89: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3163;

    // 0x1429a3b90: mov r15, qword ptr [rbp - 0x38]
    r15 = v6285;

    // 0x1429a3b94: or rdx, r15
    rdx = v8511;

    // 0x1429a3b97: or rdx, rsi
    rdx = v8502;

    // 0x1429a3b9a: mov rcx, rdi
    rcx = v8481;

    // 0x1429a3ba1: add rax, rdx
    rax = v8465;

    // 0x1429a3ba4: sub rcx, rdx
    rcx = v8527;

    // 0x1429a3ba7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5761;

    // 0x1429a3bae: mov r13, qword ptr [rbp - 0x48]
    r13 = v6689;

    // 0x1429a3bb2: imul rdx, r13
    rdx = v8551;

    // 0x1429a3bbc: imul rcx, qword ptr [rbp - 0x70]
    rcx = t163;

    // 0x1429a3bc1: add rcx, rax
    rcx = t164;

    // 0x1429a3bcb: mov r12, r9
    r12 = v8317;

    // 0x1429a3bdc: mov r11, qword ptr [rbp - 0x158]
    r11 = v3417;

    // 0x1429a3be3: imul rcx, r11
    rcx = t165;

    // 0x1429a3be7: imul r14, r11
    r14 = v8610;

    // 0x1429a3bf5: mov rax, r14
    rax = v8616;

    // 0x1429a3bf8: imul rax, rdx
    rax = t166;

    // 0x1429a3bfc: add rax, rcx
    rax = t167;

    // 0x1429a3c09: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3727;

    // 0x1429a3c10: mov r9, rbx
    r9 = v8638;

    // 0x1429a3c1a: mov rcx, r9
    rcx = v8649;

    // 0x1429a3c21: mov r8, r9
    r8 = v8649;

    // 0x1429a3c3f: mov rcx, rbx
    rcx = v8694;

    // 0x1429a3c46: mov r10, rbx
    r10 = v8694;

    // 0x1429a3c79: imul r14, rsi
    r14 = t168;

    // 0x1429a3c8e: imul rsi, r11
    rsi = t169;

    // 0x1429a3c92: imul r11, rdx
    r11 = t170;

    // 0x1429a3c96: add rsi, r14
    rsi = t171;

    // 0x1429a3c99: add rcx, rsi
    rcx = t172;

    // 0x1429a3c9c: mov rdi, r15
    rdi = v8511;

    // 0x1429a3ca3: sub r14, rcx
    r14 = v8760;

    // 0x1429a3ca6: add r14, r11
    r14 = t173;

    // 0x1429a3ca9: imul r14, qword ptr [rbp - 0xb8]
    r14 = t174;

    // 0x1429a3cbf: add rdx, rsi
    rdx = t175;

    // 0x1429a3cc2: sub rdx, rcx
    rdx = v8835;

    // 0x1429a3cc5: sub rdx, r14
    rdx = t176;

    // 0x1429a3cd2: add rsi, rdx
    rsi = t177;

    // 0x1429a3cd5: add rcx, rax
    rcx = v8628;

    // 0x1429a3cd8: add rcx, r14
    rcx = t178;

    // 0x1429a3cdb: mov r15, qword ptr [rbp - 0x30]
    r15 = v7938;

    // 0x1429a3ce3: add rcx, rsi
    rcx = v8877;

    // 0x1429a3cee: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3430;

    // 0x1429a3cf5: mov rcx, qword ptr [rbp - 0x110]
    rcx = v7248;

    // 0x1429a3cfc: sub rsi, rcx
    rsi = t179;

    // 0x1429a3cff: mov rax, rsi
    rax = v8914;

    // 0x1429a3d02: mov r11, qword ptr [rbp - 0x40]
    r11 = v3124;

    // 0x1429a3d06: imul rax, r11
    rax = v8922;

    // 0x1429a3d0a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3452;

    // 0x1429a3d14: add rcx, rax
    rcx = t180;

    // 0x1429a3d17: sub rdx, rax
    rdx = t181;

    // 0x1429a3d1a: sub rsi, rax
    rsi = t182;

    // 0x1429a3d1d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6263;

    // 0x1429a3d21: imul rdx, rbx
    rdx = v8948;

    // 0x1429a3d25: add rcx, rdx
    rcx = t183;

    // 0x1429a3d28: sub rsi, rdx
    rsi = t184;

    // 0x1429a3d2b: imul rsi, qword ptr [rbp - 0xa8]
    rsi = t185;

    // 0x1429a3d33: add rsi, rcx
    rsi = t186;

    // 0x1429a3d3e: mov r8, qword ptr [rbp - 0x98]
    r8 = v5943;

    // 0x1429a3d45: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6354;

    // 0x1429a3d60: mov r10, rdi
    r10 = v8800;

    // 0x1429a3d63: lea rcx, [r8 + rax]
    rcx = v9009;

    // 0x1429a3d67: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v6812;

    // 0x1429a3d6e: sub rsi, rcx
    rsi = t187;

    // 0x1429a3d7b: add rdx, rsi
    rdx = t188;

    // 0x1429a3d7e: mov r14, qword ptr [rbp - 0x18]
    r14 = v6741;

    // 0x1429a3d82: imul rdx, r14
    rdx = t189;

    // 0x1429a3d93: sub rdi, rdx
    rdi = t190;

    // 0x1429a3d9b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7279;

    // 0x1429a3da2: sub rsi, rdx
    rsi = t191;

    // 0x1429a3da5: sub rsi, rdi
    rsi = v9097;

    // 0x1429a3db2: add rcx, rsi
    rcx = t192;

    // 0x1429a3dc1: add r8, rax
    r8 = v9127;

    // 0x1429a3dc4: add r8, rdx
    r8 = t193;

    // 0x1429a3dc7: add r8, rdi
    r8 = v9143;

    // 0x1429a3dd4: add rax, r8
    rax = t194;

    // 0x1429a3dd7: add rax, rcx
    rax = v9161;

    // 0x1429a3df3: mov r8, r11
    r8 = v8924;

    // 0x1429a3df6: imul r9, r11
    r9 = v9190;

    // 0x1429a3e07: imul rax, rbx
    rax = v9206;

    // 0x1429a3e1f: sub r9, rcx
    r9 = v9218;

    // 0x1429a3e2f: imul rdx, r13
    rdx = v9250;

    // 0x1429a3e4a: imul rsi, r14
    rsi = t195;

    // 0x1429a3e58: imul r8, rdi
    r8 = v9292;

    // 0x1429a3e5c: sub r9, rsi
    r9 = t196;

    // 0x1429a3e5f: add r9, rdi
    r9 = t197;

    // 0x1429a3e6d: add r8, rcx
    r8 = v9326;

    // 0x1429a3e73: add r8, rsi
    r8 = t198;

    // 0x1429a3e76: add r8, r9
    r8 = v9350;

    // 0x1429a3e83: add rax, r8
    rax = t199;

    // 0x1429a3e86: add rax, qword ptr [rbp - 0x20]
    rax = t200;

    // 0x1429a3e91: pop rbp
    rbp = v2057;

    // 0x140479b14: mov rsp, r12
    rsp = v8604;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7663;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8278;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8291;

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
    r9 = v8435;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8585;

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
    rbx = v8891;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8990;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140479b24: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t201;
    *(uint8_t*)0x7fff001fee4e = t202;
    *(uint8_t*)0x7fff001fee4d = t203;
    *(uint8_t*)0x7fff001fee4c = t204;
    *(uint8_t*)0x7fff001fee4b = t205;
    *(uint8_t*)0x7fff001fee4a = t206;
    *(uint8_t*)0x7fff001fee49 = t207;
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
    *(uint8_t*)0x7fff001fee77 = t208;
    *(uint8_t*)0x7fff001fee76 = t209;
    *(uint8_t*)0x7fff001fee75 = t210;
    *(uint8_t*)0x7fff001fee74 = t211;
    *(uint8_t*)0x7fff001fee73 = t212;
    *(uint8_t*)0x7fff001fee72 = t213;
    *(uint8_t*)0x7fff001fee71 = t214;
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
    *(uint8_t*)0x7fff001fee97 = t215;
    *(uint8_t*)0x7fff001fee96 = t216;
    *(uint8_t*)0x7fff001fee95 = t217;
    *(uint8_t*)0x7fff001fee94 = t218;
    *(uint8_t*)0x7fff001fee93 = t219;
    *(uint8_t*)0x7fff001fee92 = t220;
    *(uint8_t*)0x7fff001fee91 = t221;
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
    *(uint8_t*)0x7fff001feecf = t222;
    *(uint8_t*)0x7fff001feece = t223;
    *(uint8_t*)0x7fff001feecd = t224;
    *(uint8_t*)0x7fff001feecc = t225;
    *(uint8_t*)0x7fff001feecb = t226;
    *(uint8_t*)0x7fff001feeca = t227;
    *(uint8_t*)0x7fff001feec9 = t228;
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
    *(uint8_t*)0x7fff001fee27 = t229;
    *(uint8_t*)0x7fff001fee26 = t230;
    *(uint8_t*)0x7fff001fee25 = t231;
    *(uint8_t*)0x7fff001fee24 = t232;
    *(uint8_t*)0x7fff001fee23 = t233;
    *(uint8_t*)0x7fff001fee22 = t234;
    *(uint8_t*)0x7fff001fee21 = t235;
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
    *(uint8_t*)0x7fff001fef2f = t236;
    *(uint8_t*)0x7fff001fef2e = t237;
    *(uint8_t*)0x7fff001fef2d = t238;
    *(uint8_t*)0x7fff001fef2c = t239;
    *(uint8_t*)0x7fff001fef2b = t240;
    *(uint8_t*)0x7fff001fef2a = t241;
    *(uint8_t*)0x7fff001fef29 = t242;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t243;
    *(uint8_t*)0x7fff001fef3e = t244;
    *(uint8_t*)0x7fff001fef3d = t245;
    *(uint8_t*)0x7fff001fef3c = t246;
    *(uint8_t*)0x7fff001fef3b = t247;
    *(uint8_t*)0x7fff001fef3a = t248;
    *(uint8_t*)0x7fff001fef39 = t249;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t250;
    *(uint8_t*)0x7fff001fef46 = t251;
    *(uint8_t*)0x7fff001fef45 = t252;
    *(uint8_t*)0x7fff001fef44 = t253;
    *(uint8_t*)0x7fff001fef43 = t254;
    *(uint8_t*)0x7fff001fef42 = t255;
    *(uint8_t*)0x7fff001fef41 = t256;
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
    *(uint8_t*)0x7fff001fef67 = t257;
    *(uint8_t*)0x7fff001fef66 = t258;
    *(uint8_t*)0x7fff001fef65 = t259;
    *(uint8_t*)0x7fff001fef64 = t260;
    *(uint8_t*)0x7fff001fef63 = t261;
    *(uint8_t*)0x7fff001fef62 = t262;
    *(uint8_t*)0x7fff001fef61 = t263;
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
    *(uint8_t*)0x7fff001fef97 = t264;
    *(uint8_t*)0x7fff001fef96 = t265;
    *(uint8_t*)0x7fff001fef95 = t266;
    *(uint8_t*)0x7fff001fef94 = t267;
    *(uint8_t*)0x7fff001fef93 = t268;
    *(uint8_t*)0x7fff001fef92 = t269;
    *(uint8_t*)0x7fff001fef91 = t270;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t271;
    *(uint8_t*)0x7fff001fef9e = t272;
    *(uint8_t*)0x7fff001fef9d = t273;
    *(uint8_t*)0x7fff001fef9c = t274;
    *(uint8_t*)0x7fff001fef9b = t275;
    *(uint8_t*)0x7fff001fef9a = t276;
    *(uint8_t*)0x7fff001fef99 = t277;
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
    *(uint8_t*)0x7fff001fefb7 = t278;
    *(uint8_t*)0x7fff001fefb6 = t279;
    *(uint8_t*)0x7fff001fefb5 = t280;
    *(uint8_t*)0x7fff001fefb4 = t281;
    *(uint8_t*)0x7fff001fefb3 = t282;
    *(uint8_t*)0x7fff001fefb2 = t283;
    *(uint8_t*)0x7fff001fefb1 = t284;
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

    // 0x1403f769e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14014613f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140146150: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1429a2a25: push rbp
    *(uint8_t*)0x7fff001fee37 = t257;
    *(uint8_t*)0x7fff001fee36 = t258;
    *(uint8_t*)0x7fff001fee35 = t259;
    *(uint8_t*)0x7fff001fee34 = t260;
    *(uint8_t*)0x7fff001fee33 = t261;
    *(uint8_t*)0x7fff001fee32 = t262;
    *(uint8_t*)0x7fff001fee31 = t263;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1429a2aad: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v2915;

    // 0x1429a2ae3: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2902;

    // 0x1429a2af4: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3006;

    // 0x1429a2b47: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3102;

    // 0x1429a2b58: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3124;

    // 0x1429a2b6c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2b130b36a5fec45b;

    // 0x1429a2b75: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3163;

    // 0x1429a2b88: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2b130b36a5fec45c;

    // 0x1429a2b91: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3195;

    // 0x1429a2b98: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x1429a2bac: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x1429a2bcf: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x1f;
    *(uint8_t*)0x7fff001fed46 = 0xd9;
    *(uint8_t*)0x7fff001fed45 = 0xa7;
    *(uint8_t*)0x7fff001fed44 = 0xb7;
    *(uint8_t*)0x7fff001fed43 = 0xfa;
    *(uint8_t*)0x7fff001fed42 = 0x91;
    *(uint8_t*)0x7fff001fed41 = 0x34;
    *(uint64_t*)0x7fff001fed40 = v3285;

    // 0x1429a2bda: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t285;
    *(uint8_t*)0x7fff001fed8e = t286;
    *(uint8_t*)0x7fff001fed8d = t287;
    *(uint8_t*)0x7fff001fed8c = t288;
    *(uint8_t*)0x7fff001fed8b = t289;
    *(uint8_t*)0x7fff001fed8a = t290;
    *(uint8_t*)0x7fff001fed89 = t291;
    *(uint64_t*)0x7fff001fed88 = v3298;

    // 0x1429a2be5: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t292;
    *(uint8_t*)0x7fff001fed66 = t293;
    *(uint8_t*)0x7fff001fed65 = t294;
    *(uint8_t*)0x7fff001fed64 = t295;
    *(uint8_t*)0x7fff001fed63 = t296;
    *(uint8_t*)0x7fff001fed62 = t297;
    *(uint8_t*)0x7fff001fed61 = t298;
    *(uint64_t*)0x7fff001fed60 = v3311;

    // 0x1429a2bf4: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t299;
    *(uint8_t*)0x7fff001fed96 = t300;
    *(uint8_t*)0x7fff001fed95 = t301;
    *(uint8_t*)0x7fff001fed94 = t302;
    *(uint8_t*)0x7fff001fed93 = t303;
    *(uint8_t*)0x7fff001fed92 = t304;
    *(uint8_t*)0x7fff001fed91 = t305;
    *(uint64_t*)0x7fff001fed90 = v3326;

    // 0x1429a2c02: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t306;
    *(uint8_t*)0x7fff001fed4e = t307;
    *(uint8_t*)0x7fff001fed4d = t308;
    *(uint8_t*)0x7fff001fed4c = t309;
    *(uint8_t*)0x7fff001fed4b = t310;
    *(uint8_t*)0x7fff001fed4a = t311;
    *(uint8_t*)0x7fff001fed49 = t312;
    *(uint64_t*)0x7fff001fed48 = v3339;

    // 0x1429a2c10: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3352;

    // 0x1429a2c1b: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v3365;

    // 0x1429a2c26: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t313;
    *(uint8_t*)0x7fff001fece6 = t314;
    *(uint8_t*)0x7fff001fece5 = t315;
    *(uint8_t*)0x7fff001fece4 = t316;
    *(uint8_t*)0x7fff001fece3 = t317;
    *(uint8_t*)0x7fff001fece2 = t318;
    *(uint8_t*)0x7fff001fece1 = t319;
    *(uint64_t*)0x7fff001fece0 = v3378;

    // 0x1429a2c34: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t320;
    *(uint8_t*)0x7fff001fee26 = t321;
    *(uint8_t*)0x7fff001fee25 = t322;
    *(uint8_t*)0x7fff001fee24 = t323;
    *(uint8_t*)0x7fff001fee23 = t324;
    *(uint8_t*)0x7fff001fee22 = t325;
    *(uint8_t*)0x7fff001fee21 = t326;
    *(uint64_t*)0x7fff001fee20 = v3391;

    // 0x1429a2c3f: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t327;
    *(uint8_t*)0x7fff001fed06 = t328;
    *(uint8_t*)0x7fff001fed05 = t329;
    *(uint8_t*)0x7fff001fed04 = t330;
    *(uint8_t*)0x7fff001fed03 = t331;
    *(uint8_t*)0x7fff001fed02 = t332;
    *(uint8_t*)0x7fff001fed01 = t333;
    *(uint64_t*)0x7fff001fed00 = v3404;

    // 0x1429a2c4d: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t334;
    *(uint8_t*)0x7fff001fecde = t335;
    *(uint8_t*)0x7fff001fecdd = t336;
    *(uint8_t*)0x7fff001fecdc = t337;
    *(uint8_t*)0x7fff001fecdb = t338;
    *(uint8_t*)0x7fff001fecda = t339;
    *(uint8_t*)0x7fff001fecd9 = t340;
    *(uint64_t*)0x7fff001fecd8 = v3417;

    // 0x1429a2c5b: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t341;
    *(uint8_t*)0x7fff001fecd6 = t342;
    *(uint8_t*)0x7fff001fecd5 = t343;
    *(uint8_t*)0x7fff001fecd4 = t344;
    *(uint8_t*)0x7fff001fecd3 = t345;
    *(uint8_t*)0x7fff001fecd2 = t346;
    *(uint8_t*)0x7fff001fecd1 = t347;
    *(uint64_t*)0x7fff001fecd0 = v3430;

    // 0x1429a2c62: mov dword ptr [rcx + rax], esi
    *(uint8_t*)0x7fff001fed33 = 0xbe;
    *(uint8_t*)0x7fff001fed32 = 0x92;
    *(uint8_t*)0x7fff001fed31 = 0x51;
    *(uint32_t*)0x7fff001fed30 = 0xbe925150;

    // 0x1429a2c85: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x14;

    // 0x1429a2ca5: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429a2ccb: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v3452;

    // 0x1429a2cd6: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429a2cfa: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x7edc78f57e7931a;

    // 0x1429a2d00: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3680;

    // 0x1429a2d14: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v3693;

    // 0x1429a2d28: cmp edi, 0x13
    *(bytes<0>*)<sym> = 0x400;

    // 0x1429a2d3e: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429a2d5a: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x18;

    // 0x1429a2dea: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3727;

    // 0x1429a2e16: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3978;

    // 0x1429a2e68: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbb25b49737476f32;

    // 0x1429a2e89: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4175;

    // 0x1429a2ea2: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4235;

    // 0x1429a2eb3: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x8b;
    *(uint8_t*)0x7fff001fede6 = 0x4b;
    *(uint8_t*)0x7fff001fede5 = 0xd1;
    *(uint8_t*)0x7fff001fede4 = 0x3b;
    *(uint8_t*)0x7fff001fede3 = 0x5d;
    *(uint8_t*)0x7fff001fede2 = 0xfd;
    *(uint8_t*)0x7fff001fede1 = 0x8c;
    *(uint64_t*)0x7fff001fede0 = v3080;

    // 0x1429a2ec4: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4272;

    // 0x1429a2f05: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4344;

    // 0x1429a2f60: mov ecx, r8d
    *(bytes<0>*)<sym> = t348;

    // 0x1429a2f68: and ecx, edx
    *(bytes<0>*)<sym> = t349;

    // 0x1429a2f6a: lea r12d, [rax + r8]
    *(bytes<0>*)<sym> = t350;

    // 0x1429a2f6e: and r12d, edx
    *(bytes<0>*)<sym> = t351;

    // 0x1429a2f78: mov esi, r9d
    *(bytes<0>*)<sym> = t352;

    // 0x1429a2f7b: and esi, edx
    *(bytes<0>*)<sym> = t353;

    // 0x1429a2f89: cmp ecx, r12d
    *(bytes<0>*)<sym> = t354;

    // 0x1429a2f8f: add r13d, ebx
    *(bytes<0>*)<sym> = t355;

    // 0x1429a2f92: add r9d, r13d
    *(bytes<0>*)<sym> = t356;

    // 0x1429a2fa4: and eax, ecx
    *(bytes<0>*)<sym> = t357;

    // 0x1429a2fa9: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0xbe;
    *(uint8_t*)0x7fff001fed72 = 0x92;
    *(uint8_t*)0x7fff001fed71 = 0x51;
    *(uint64_t*)0x7fff001fed70 = v4535;

    // 0x1429a2fbb: mov r15d, r9d
    *(bytes<0>*)<sym> = t358;

    // 0x1429a2fbe: and r15d, ecx
    *(bytes<0>*)<sym> = t359;

    // 0x1429a2fc9: cmp esi, eax
    *(bytes<0>*)<sym> = t360;

    // 0x1429a2fd0: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = t361;

    // 0x1429a2fdb: mov r13d, esi
    *(bytes<0>*)<sym> = t362;

    // 0x1429a2fde: and r13d, ebx
    *(bytes<0>*)<sym> = t363;

    // 0x1429a2fe1: or r13d, ecx
    *(bytes<0>*)<sym> = t364;

    // 0x1429a2fe7: add r9d, r13d
    *(bytes<0>*)<sym> = t365;

    // 0x1429a300c: xor r8d, edx
    *(bytes<0>*)<sym> = t366;

    // 0x1429a300f: and eax, r14d
    *(bytes<0>*)<sym> = t367;

    // 0x1429a3012: cmp r15d, eax
    *(bytes<0>*)<sym> = t368;

    // 0x1429a301e: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = t369;

    // 0x1429a302f: movzx eax, dl
    *(bytes<0>*)<sym> = t370;
    *(bytes<0>*)<sym> = t371;

    // 0x1429a3050: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4860;

    // 0x1429a306c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t372;
    *(uint8_t*)0x7fff001fee26 = t373;
    *(uint8_t*)0x7fff001fee25 = t374;
    *(uint8_t*)0x7fff001fee24 = t375;
    *(uint8_t*)0x7fff001fee23 = t376;
    *(uint8_t*)0x7fff001fee22 = t377;
    *(uint8_t*)0x7fff001fee21 = t378;
    *(uint64_t*)0x7fff001fee20 = v4893;

    // 0x1429a3104: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v5080;

    // 0x1429a319a: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xdc7c5af15ca90314;

    // 0x1429a31a1: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v5259;

    // 0x1429a31cf: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x27;
    *(uint8_t*)0x7fff001feda6 = 0x64;
    *(uint8_t*)0x7fff001feda5 = 0x9b;
    *(uint8_t*)0x7fff001feda4 = 0x86;
    *(uint8_t*)0x7fff001feda3 = 0x90;
    *(uint8_t*)0x7fff001feda2 = 0x45;
    *(uint8_t*)0x7fff001feda1 = 0xba;
    *(uint64_t*)0x7fff001feda0 = v5344;

    // 0x1429a323c: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5454;

    // 0x1429a32a5: cmp rdx, r10
    *(bytes<0>*)<sym> = v5532;

    // 0x1429a32c9: cmp rdx, qword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = v5532;

    // 0x1429a32e5: mov byte ptr [rax + rcx], r11b
    *(uint8_t*)0x7fff001fed30 = 0x50;

    // 0x1429a32f8: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429a3308: cmp rsi, r10
    *(bytes<0>*)<sym> = v5546;

    // 0x1429a3320: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0xaf;
    *(uint8_t*)0x7fff001fee0e = 0x80;
    *(uint8_t*)0x7fff001fee0d = 0x68;
    *(uint8_t*)0x7fff001fee0c = 0x9b;
    *(uint8_t*)0x7fff001fee0b = 0x3e;
    *(uint8_t*)0x7fff001fee0a = 0xaf;
    *(uint8_t*)0x7fff001fee09 = 0xcd;
    *(uint64_t*)0x7fff001fee08 = v5761;

    // 0x1429a337c: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0xaf;
    *(uint8_t*)0x7fff001fed0e = 0x80;
    *(uint8_t*)0x7fff001fed0d = 0x68;
    *(uint8_t*)0x7fff001fed0c = 0x9b;
    *(uint8_t*)0x7fff001fed0b = 0x3e;
    *(uint8_t*)0x7fff001fed0a = 0xaf;
    *(uint8_t*)0x7fff001fed09 = 0xcd;
    *(uint64_t*)0x7fff001fed08 = v5871;

    // 0x1429a33b9: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x10;
    *(uint8_t*)0x7fff001fed9e = 0xcd;
    *(uint8_t*)0x7fff001fed9d = 0xd2;
    *(uint8_t*)0x7fff001fed9c = 0xca;
    *(uint8_t*)0x7fff001fed9b = 0x5a;
    *(uint8_t*)0x7fff001fed9a = 0xe;
    *(uint8_t*)0x7fff001fed99 = 0xf4;
    *(uint64_t*)0x7fff001fed98 = v5943;

    // 0x1429a3467: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xbd;
    *(uint8_t*)0x7fff001fed1e = 0xbf;
    *(uint8_t*)0x7fff001fed1d = 0xde;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x47;
    *(uint8_t*)0x7fff001fed1a = 0xdf;
    *(uint8_t*)0x7fff001fed19 = 0xef;
    *(uint64_t*)0x7fff001fed18 = v6148;

    // 0x1429a349a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6194;

    // 0x1429a34b0: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6237;

    // 0x1429a34cb: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6263;

    // 0x1429a34d5: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6285;

    // 0x1429a350d: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0xc2;
    *(uint8_t*)0x7fff001fedae = 0xb1;
    *(uint8_t*)0x7fff001fedad = 0x88;
    *(uint8_t*)0x7fff001fedac = 0xe6;
    *(uint8_t*)0x7fff001fedab = 0xbe;
    *(uint8_t*)0x7fff001fedaa = 0xd0;
    *(uint8_t*)0x7fff001feda9 = 0x16;
    *(uint64_t*)0x7fff001feda8 = v6354;

    // 0x1429a3518: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v6372;

    // 0x1429a3621: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v6670;

    // 0x1429a362f: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6689;

    // 0x1429a3652: and ecx, edx
    *(bytes<0>*)<sym> = t379;

    // 0x1429a3657: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t380;
    *(uint8_t*)0x7fff001fee1e = t381;
    *(uint8_t*)0x7fff001fee1d = t382;
    *(uint8_t*)0x7fff001fee1c = t383;
    *(uint8_t*)0x7fff001fee1b = t384;
    *(uint8_t*)0x7fff001fee1a = t385;
    *(uint8_t*)0x7fff001fee19 = t386;
    *(uint64_t*)0x7fff001fee18 = v6741;

    // 0x1429a368a: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t387;
    *(uint8_t*)0x7fff001fed96 = t388;
    *(uint8_t*)0x7fff001fed95 = t389;
    *(uint8_t*)0x7fff001fed94 = t390;
    *(uint8_t*)0x7fff001fed93 = t391;
    *(uint8_t*)0x7fff001fed92 = t392;
    *(uint8_t*)0x7fff001fed91 = t393;
    *(uint64_t*)0x7fff001fed90 = v6812;

    // 0x1429a36db: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t394;
    *(uint8_t*)0x7fff001fed2e = t395;
    *(uint8_t*)0x7fff001fed2d = t396;
    *(uint8_t*)0x7fff001fed2c = t397;
    *(uint8_t*)0x7fff001fed2b = t398;
    *(uint8_t*)0x7fff001fed2a = t399;
    *(uint8_t*)0x7fff001fed29 = t400;
    *(uint64_t*)0x7fff001fed28 = v6904;

    // 0x1429a37c4: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7169;

    // 0x1429a3810: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0xbe;
    *(uint8_t*)0x7fff001fed22 = 0x92;
    *(uint8_t*)0x7fff001fed21 = 0x51;
    *(uint64_t*)0x7fff001fed20 = v7248;

    // 0x1429a3823: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xd5;
    *(uint8_t*)0x7fff001fedb6 = 0x33;
    *(uint8_t*)0x7fff001fedb5 = 0x4f;
    *(uint8_t*)0x7fff001fedb4 = 0x36;
    *(uint8_t*)0x7fff001fedb3 = 0xd8;
    *(uint8_t*)0x7fff001fedb2 = 0x53;
    *(uint8_t*)0x7fff001fedb1 = 0xbc;
    *(uint64_t*)0x7fff001fedb0 = v7279;

    // 0x1429a3886: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t401;
    *(uint8_t*)0x7fff001fee16 = t402;
    *(uint8_t*)0x7fff001fee15 = t403;
    *(uint8_t*)0x7fff001fee14 = t404;
    *(uint8_t*)0x7fff001fee13 = t405;
    *(uint8_t*)0x7fff001fee12 = t406;
    *(uint8_t*)0x7fff001fee11 = t407;
    *(uint64_t*)0x7fff001fee10 = v7423;

    // 0x1429a3904: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7261;

    // 0x1429a391f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t408;
    *(uint8_t*)0x7fff001fedc6 = t409;
    *(uint8_t*)0x7fff001fedc5 = t410;
    *(uint8_t*)0x7fff001fedc4 = t411;
    *(uint8_t*)0x7fff001fedc3 = t384;
    *(uint8_t*)0x7fff001fedc2 = t385;
    *(uint8_t*)0x7fff001fedc1 = t386;
    *(uint64_t*)0x7fff001fedc0 = v7641;

    // 0x1429a393e: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t412;
    *(uint8_t*)0x7fff001fed8e = t413;
    *(uint8_t*)0x7fff001fed8d = t414;
    *(uint8_t*)0x7fff001fed8c = t415;
    *(uint8_t*)0x7fff001fed8b = t416;
    *(uint8_t*)0x7fff001fed8a = t417;
    *(uint8_t*)0x7fff001fed89 = t418;
    *(uint64_t*)0x7fff001fed88 = v7683;

    // 0x1429a394f: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t419;
    *(uint8_t*)0x7fff001fedce = t420;
    *(uint8_t*)0x7fff001fedcd = t421;
    *(uint8_t*)0x7fff001fedcc = t422;
    *(uint8_t*)0x7fff001fedcb = t423;
    *(uint8_t*)0x7fff001fedca = t424;
    *(uint8_t*)0x7fff001fedc9 = t425;
    *(uint64_t*)0x7fff001fedc8 = v7708;

    // 0x1429a3956: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t426;
    *(uint8_t*)0x7fff001fed66 = t427;
    *(uint8_t*)0x7fff001fed65 = t428;
    *(uint8_t*)0x7fff001fed64 = t429;
    *(uint8_t*)0x7fff001fed63 = t430;
    *(uint8_t*)0x7fff001fed62 = t431;
    *(uint8_t*)0x7fff001fed61 = t432;
    *(uint64_t*)0x7fff001fed60 = v7730;

    // 0x1429a3980: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t433;
    *(uint8_t*)0x7fff001fed86 = t434;
    *(uint8_t*)0x7fff001fed85 = t435;
    *(uint8_t*)0x7fff001fed84 = t436;
    *(uint8_t*)0x7fff001fed83 = t437;
    *(uint8_t*)0x7fff001fed82 = t438;
    *(uint8_t*)0x7fff001fed81 = t439;
    *(uint64_t*)0x7fff001fed80 = v7774;

    // 0x1429a39ef: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t440;
    *(uint8_t*)0x7fff001fed7e = t441;
    *(uint8_t*)0x7fff001fed7d = t442;
    *(uint8_t*)0x7fff001fed7c = t443;
    *(uint8_t*)0x7fff001fed7b = t444;
    *(uint8_t*)0x7fff001fed7a = t445;
    *(uint8_t*)0x7fff001fed79 = t446;
    *(uint64_t*)0x7fff001fed78 = v7890;

    // 0x1429a3a0a: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7938;

    // 0x1429a3a26: or eax, edx
    *(bytes<0>*)<sym> = t447;

    // 0x1429a3a28: lea r8d, [r12 + rdx]
    *(bytes<0>*)<sym> = t448;

    // 0x1429a3a2f: sub r8d, eax
    *(bytes<0>*)<sym> = t449;

    // 0x1429a3a37: mov ecx, edx
    *(bytes<0>*)<sym> = t450;

    // 0x1429a3a39: and ecx, edi
    *(bytes<0>*)<sym> = t451;

    // 0x1429a3a3b: and ebx, edi
    *(bytes<0>*)<sym> = t452;

    // 0x1429a3a3d: and r8d, edi
    *(bytes<0>*)<sym> = t453;

    // 0x1429a3a47: mov r15d, eax
    *(bytes<0>*)<sym> = t454;

    // 0x1429a3a4a: and r15d, edi
    *(bytes<0>*)<sym> = t455;

    // 0x1429a3a54: lea r11d, [rdx + rax]
    *(bytes<0>*)<sym> = t456;

    // 0x1429a3a58: or eax, edx
    *(bytes<0>*)<sym> = t457;

    // 0x1429a3a5c: cmp ecx, ebx
    *(bytes<0>*)<sym> = t458;

    // 0x1429a3a64: cmp r8d, ebx
    *(bytes<0>*)<sym> = t459;

    // 0x1429a3a82: mov qword ptr [rbx + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0xaf;
    *(uint8_t*)0x7fff001ff00e = 0x80;
    *(uint8_t*)0x7fff001ff00d = 0x68;
    *(uint8_t*)0x7fff001ff00c = 0x9b;
    *(uint8_t*)0x7fff001ff00b = 0x3e;
    *(uint8_t*)0x7fff001ff00a = 0xaf;
    *(uint8_t*)0x7fff001ff009 = 0xcd;
    *(uint64_t*)0x7fff001ff008 = v8103;

    // 0x1429a3a86: add r11d, esi
    *(bytes<0>*)<sym> = t460;

    // 0x1429a3a8c: and ebx, edi
    *(bytes<0>*)<sym> = t461;

    // 0x1429a3a8e: sub r11d, eax
    *(bytes<0>*)<sym> = t462;

    // 0x1429a3a91: sub r11d, ecx
    *(bytes<0>*)<sym> = t463;

    // 0x1429a3a94: and edi, r11d
    *(bytes<0>*)<sym> = t464;

    // 0x1429a3aba: cmp r15d, ebx
    *(bytes<0>*)<sym> = t465;

    // 0x1429a3ac1: add edx, esi
    *(bytes<0>*)<sym> = t466;

    // 0x1429a3ac3: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t467;

    // 0x1429a3ad2: cmp edi, ebx
    *(bytes<0>*)<sym> = t468;

    // 0x1429a3adf: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001fee47 = t469;
    *(uint8_t*)0x7fff001fee46 = t470;
    *(uint8_t*)0x7fff001fee45 = t471;
    *(uint8_t*)0x7fff001fee44 = t472;
    *(uint8_t*)0x7fff001fee43 = t473;
    *(uint8_t*)0x7fff001fee42 = t474;
    *(uint8_t*)0x7fff001fee41 = t475;
    *(uint64_t*)0x7fff001fee40 = v8254;

    // 0x1429a3ae2: mov qword ptr [rdi + 8], r9
    *(uint8_t*)0x7fff001fee4f = t476;
    *(uint8_t*)0x7fff001fee4e = t477;
    *(uint8_t*)0x7fff001fee4d = t478;
    *(uint8_t*)0x7fff001fee4c = t479;
    *(uint8_t*)0x7fff001fee4b = t480;
    *(uint8_t*)0x7fff001fee4a = t481;
    *(uint8_t*)0x7fff001fee49 = t482;
    *(uint64_t*)0x7fff001fee48 = v7663;

    // 0x1429a3aed: mov qword ptr [rdi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t483;
    *(uint8_t*)0x7fff001fee76 = t484;
    *(uint8_t*)0x7fff001fee75 = t485;
    *(uint8_t*)0x7fff001fee74 = t486;
    *(uint8_t*)0x7fff001fee73 = t487;
    *(uint8_t*)0x7fff001fee72 = t488;
    *(uint8_t*)0x7fff001fee71 = t489;
    *(uint64_t*)0x7fff001fee70 = v8278;

    // 0x1429a3af8: mov qword ptr [rdi + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t490;
    *(uint8_t*)0x7fff001fee8e = t491;
    *(uint8_t*)0x7fff001fee8d = t492;
    *(uint8_t*)0x7fff001fee8c = t493;
    *(uint8_t*)0x7fff001fee8b = t494;
    *(uint8_t*)0x7fff001fee8a = t495;
    *(uint8_t*)0x7fff001fee89 = t496;
    *(uint64_t*)0x7fff001fee88 = v8291;

    // 0x1429a3aff: mov qword ptr [rdi + 0xa8], r10
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7960;

    // 0x1429a3b09: add eax, ecx
    *(bytes<0>*)<sym> = t497;

    // 0x1429a3b0b: neg eax
    *(bytes<0>*)<sym> = t498;

    // 0x1429a3b0d: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t499;

    // 0x1429a3b35: movzx ecx, dil
    *(bytes<0>*)<sym> = t500;
    *(bytes<0>*)<sym> = t501;

    // 0x1429a3b52: mov qword ptr [r9 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t502;
    *(uint8_t*)0x7fff001fef2e = t503;
    *(uint8_t*)0x7fff001fef2d = t504;
    *(uint8_t*)0x7fff001fef2c = t505;
    *(uint8_t*)0x7fff001fef2b = t506;
    *(uint8_t*)0x7fff001fef2a = t507;
    *(uint8_t*)0x7fff001fef29 = t508;
    *(uint64_t*)0x7fff001fef28 = v8435;

    // 0x1429a3b75: cmp qword ptr [rbp - 0x118], 0
    *(bytes<0>*)<sym> = v6148;

    // 0x1429a3bc4: mov qword ptr [r9 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t509;
    *(uint8_t*)0x7fff001fef36 = t510;
    *(uint8_t*)0x7fff001fef35 = t511;
    *(uint8_t*)0x7fff001fef34 = t512;
    *(uint8_t*)0x7fff001fef33 = t513;
    *(uint8_t*)0x7fff001fef32 = t514;
    *(uint8_t*)0x7fff001fef31 = t515;
    *(uint64_t*)0x7fff001fef30 = v8585;

    // 0x1429a3ce6: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t516;
    *(uint8_t*)0x7fff001fef96 = t517;
    *(uint8_t*)0x7fff001fef95 = t518;
    *(uint8_t*)0x7fff001fef94 = t519;
    *(uint8_t*)0x7fff001fef93 = t520;
    *(uint8_t*)0x7fff001fef92 = t521;
    *(uint8_t*)0x7fff001fef91 = t522;
    *(uint64_t*)0x7fff001fef90 = v8891;

    // 0x1429a3d36: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t523;
    *(uint8_t*)0x7fff001fefb6 = t524;
    *(uint8_t*)0x7fff001fefb5 = t525;
    *(uint8_t*)0x7fff001fefb4 = t526;
    *(uint8_t*)0x7fff001fefb3 = t527;
    *(uint8_t*)0x7fff001fefb2 = t528;
    *(uint8_t*)0x7fff001fefb1 = t529;
    *(uint64_t*)0x7fff001fefb0 = v8990;

    // 0x1429a3dda: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t530;
    *(uint8_t*)0x7fff001fefde = t531;
    *(uint8_t*)0x7fff001fefdd = t532;
    *(uint8_t*)0x7fff001fefdc = t533;
    *(uint8_t*)0x7fff001fefdb = t534;
    *(uint8_t*)0x7fff001fefda = t535;
    *(uint8_t*)0x7fff001fefd9 = t536;
    *(uint64_t*)0x7fff001fefd8 = v9169;

    // 0x140479b17: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x9b;
    *(uint64_t*)0x7fff001fee38 = 0x140479b1c;

    // 0x140479b24: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x9b;
    *(uint64_t*)0x7fff001feff8 = 0x140479b28;

    // 0xaf80689b3eafcd1d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t537;
    *(uint8_t*)0xaf80689b3eafcd1d = t537;

    // 0xaf80689b3eafcd1f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t538;
    *(uint8_t*)0xaf80689b3eafcd1d = t538;

    // 0xaf80689b3eafcd21: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t539;
    *(uint8_t*)0xaf80689b3eafcd1d = t539;

    // 0xaf80689b3eafcd23: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t540;
    *(uint8_t*)0xaf80689b3eafcd1d = t540;

    // 0xaf80689b3eafcd25: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t541;
    *(uint8_t*)0xaf80689b3eafcd1d = t541;

    // 0xaf80689b3eafcd27: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t542;
    *(uint8_t*)0xaf80689b3eafcd1d = t542;

    // 0xaf80689b3eafcd29: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t543;
    *(uint8_t*)0xaf80689b3eafcd1d = t543;

    // 0xaf80689b3eafcd2b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t544;
    *(uint8_t*)0xaf80689b3eafcd1d = t544;

    // 0xaf80689b3eafcd2d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t545;
    *(uint8_t*)0xaf80689b3eafcd1d = t545;

    // 0xaf80689b3eafcd2f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t546;
    *(uint8_t*)0xaf80689b3eafcd1d = t546;

    // 0xaf80689b3eafcd31: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t547;
    *(uint8_t*)0xaf80689b3eafcd1d = t547;

    // 0xaf80689b3eafcd33: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t548;
    *(uint8_t*)0xaf80689b3eafcd1d = t548;

    // 0xaf80689b3eafcd35: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t549;
    *(uint8_t*)0xaf80689b3eafcd1d = t549;

    // 0xaf80689b3eafcd37: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t550;
    *(uint8_t*)0xaf80689b3eafcd1d = t550;

    // 0xaf80689b3eafcd39: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t551;
    *(uint8_t*)0xaf80689b3eafcd1d = t551;

    // 0xaf80689b3eafcd3b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t552;
    *(uint8_t*)0xaf80689b3eafcd1d = t552;

    // 0xaf80689b3eafcd3d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t553;
    *(uint8_t*)0xaf80689b3eafcd1d = t553;

    // 0xaf80689b3eafcd3f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t554;
    *(uint8_t*)0xaf80689b3eafcd1d = t554;

    // 0xaf80689b3eafcd41: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t555;
    *(uint8_t*)0xaf80689b3eafcd1d = t555;

    // 0xaf80689b3eafcd43: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t556;
    *(uint8_t*)0xaf80689b3eafcd1d = t556;

    // 0xaf80689b3eafcd45: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t557;
    *(uint8_t*)0xaf80689b3eafcd1d = t557;

    // 0xaf80689b3eafcd47: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t558;
    *(uint8_t*)0xaf80689b3eafcd1d = t558;

    // 0xaf80689b3eafcd49: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t559;
    *(uint8_t*)0xaf80689b3eafcd1d = t559;

    // 0xaf80689b3eafcd4b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t560;
    *(uint8_t*)0xaf80689b3eafcd1d = t560;

    // 0xaf80689b3eafcd4d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t561;
    *(uint8_t*)0xaf80689b3eafcd1d = t561;

    // 0xaf80689b3eafcd4f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t562;
    *(uint8_t*)0xaf80689b3eafcd1d = t562;

    // 0xaf80689b3eafcd51: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t563;
    *(uint8_t*)0xaf80689b3eafcd1d = t563;

    // 0xaf80689b3eafcd53: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t564;
    *(uint8_t*)0xaf80689b3eafcd1d = t564;

    // 0xaf80689b3eafcd55: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t565;
    *(uint8_t*)0xaf80689b3eafcd1d = t565;

    // 0xaf80689b3eafcd57: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t566;
    *(uint8_t*)0xaf80689b3eafcd1d = t566;

    // 0xaf80689b3eafcd59: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t567;
    *(uint8_t*)0xaf80689b3eafcd1d = t567;

    // 0xaf80689b3eafcd5b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t568;
    *(uint8_t*)0xaf80689b3eafcd1d = t568;

    // 0xaf80689b3eafcd5d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t569;
    *(uint8_t*)0xaf80689b3eafcd1d = t569;

    // 0xaf80689b3eafcd5f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t570;
    *(uint8_t*)0xaf80689b3eafcd1d = t570;

    // 0xaf80689b3eafcd61: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t571;
    *(uint8_t*)0xaf80689b3eafcd1d = t571;

    // 0xaf80689b3eafcd63: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t572;
    *(uint8_t*)0xaf80689b3eafcd1d = t572;

    // 0xaf80689b3eafcd65: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t573;
    *(uint8_t*)0xaf80689b3eafcd1d = t573;

    // 0xaf80689b3eafcd67: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t574;
    *(uint8_t*)0xaf80689b3eafcd1d = t574;

    // 0xaf80689b3eafcd69: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t575;
    *(uint8_t*)0xaf80689b3eafcd1d = t575;

    // 0xaf80689b3eafcd6b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t576;
    *(uint8_t*)0xaf80689b3eafcd1d = t576;

    // 0xaf80689b3eafcd6d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t577;
    *(uint8_t*)0xaf80689b3eafcd1d = t577;

    // 0xaf80689b3eafcd6f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t578;
    *(uint8_t*)0xaf80689b3eafcd1d = t578;

    // 0xaf80689b3eafcd71: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t579;
    *(uint8_t*)0xaf80689b3eafcd1d = t579;
```
