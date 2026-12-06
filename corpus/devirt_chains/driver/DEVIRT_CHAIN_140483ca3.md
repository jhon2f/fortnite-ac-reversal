# Devirtualized pseudocode — chain driver_140483ca3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140483ca3` |
| seed | `0x47430d618ddf7ebf` |
| insns_emulated | `3495` |
| expected_insns | `828` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8ceed` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 793 |
| raw mem_writes | 6215 |
| stmts after lifting | 1882 |
| constant-only writes before fold | 1046 |
| constant-only writes after fold  | 1046 |
| byte-stores coalesced | 94 |
| stmts killed by DCE | 507 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8ceef
```

## CSE common sub-expressions

```
    t1 = (v4652 ^ v4648)
    t2 = (v4654 * v4648)
    t3 = (v4665 >> 0x3c)
    t4 = (v4674 >> 0x20)
    t5 = (v4676 >> (zext<64>(extract<7:0>(v4667)) & 0x3f))
    t6 = (v4683 ^ v4661)
    t7 = (v4699 ^ v4697)
    t8 = (v4701 * v4697)
    t9 = (v4712 >> 0x3c)
   t10 = (v4721 >> 0x20)
   t11 = (v4723 >> (zext<64>(extract<7:0>(v4714)) & 0x3f))
   t12 = (v4690 * v4648)
   t13 = (v4730 ^ v4708)
   t14 = (v4741 * v4697)
   t15 = (v4737 ^ v4748)
   t16 = (v4761 ^ v4759)
   t17 = (v4763 * v4759)
   t18 = (v4774 >> 0x3c)
   t19 = (v4783 >> 0x20)
   t20 = (v4785 >> (zext<64>(extract<7:0>(v4776)) & 0x3f))
   t21 = (v4799 ^ v4752)
   t22 = (v4792 ^ v4770)
   t23 = (v4821 * v4759)
   t24 = (v4828 ^ v4748)
   t25 = (v4839 ^ v4832)
   t26 = (v4910 | v4841)
   t27 = concat(extract<63:8>(v4841), ((v4917 == 1) ? 0x1 : 0x0))
   t28 = (v4923 ^ v4921)
   t29 = (v4925 * v4921)
   t30 = (v4936 >> 0x3c)
   t31 = (v4945 >> 0x20)
   t32 = (v4947 >> (zext<64>(extract<7:0>(v4938)) & 0x3f))
   t33 = concat(extract<63:8>(v4841), (((v4917 == 1) ? 0x1 : 0x0) & 0x1))
   t34 = (v4954 ^ v4932)
   t35 = (v4968 * v4921)
   t36 = (v4975 ^ v4748)
   t37 = (v4986 ^ v4979)
   t38 = concat(0x0, ((v5000 == 1) ? 0x1 : 0x0))
   t39 = (v5019 ^ v5017)
   t40 = (v5021 * v5017)
   t41 = (v5032 >> 0x3c)
   t42 = (v5041 >> 0x20)
   t43 = (v5043 >> (zext<64>(extract<7:0>(v5034)) & 0x3f))
   t44 = zext<?>(v5058)
   t45 = zext<?>(v5061)
   t46 = (v5050 ^ v5028)
   t47 = (v5080 * v5017)
   t48 = (v5087 ^ v4748)
   t49 = (v5091 - v4640)
   t50 = (v5098 - v4908)
   t51 = (v5167 + v5117)
   t52 = (v5169 * v5062)
   t53 = (v4908 + v5322)
   t54 = (v5337 + v4640)
   t55 = (v5353 - v5345)
   t56 = (v5588 - v5322)
   t57 = (v5612 + v5604)
   t58 = (v5345 + v3238)
   t59 = (v5766 | v4891)
   t60 = (v5785 * v5768)
   t61 = (v5816 - v5793)
   t62 = (v5840 + v5832)
   t63 = (v5750 - v5824)
   t64 = (v5907 - v5909)
   t65 = (v5928 * v5911)
   t66 = (v5665 - v5909)
   t67 = (v5934 - v5930)
   t68 = (v5950 + v5942)
   t69 = (v5930 + v5909)
   t70 = (v5911 - v5930)
   t71 = (v6043 - v6034)
   t72 = (v6053 + v5650)
   t73 = (v6055 + 0xec653)
   t74 = (v5650 + v6053)
   t75 = (v6097 & v6095)
   t76 = (v6106 & v6095)
   t77 = (v6122 >> 0x2a)
   t78 = zext<?>(v6133)
   t79 = zext<?>(v6149)
   t80 = (v6095 & v6045)
   t81 = zext<?>(v6173)
   t82 = (v6174 << 0x2a)
   t83 = (v6182 | v6158)
   t84 = (v6198 & v6196)
   t85 = (v6041 & v6196)
   t86 = (v6214 >> 0x24)
   t87 = zext<?>(v6232)
   t88 = zext<?>(v6248)
   t89 = (v6045 & v6196)
   t90 = zext<?>(v6272)
   t91 = (v6273 << 0x24)
   t92 = (v6281 | v6257)
   t93 = (v6295 - v6189)
   t94 = (v6311 - v6189)
   t95 = (v6307 + v6189)
   t96 = (v6313 - v6307)
   t97 = (v6355 | v5062)
   t98 = (v6362 * v6331)
   t99 = (v6369 + v6321)
  t100 = (v6381 | v4801)
  t101 = concat(extract<63:8>(v6233), 0x0)
  t102 = (v6383 | v4841)
  t103 = concat(extract<63:8>(v6445), ((v6415 == 0) ? 0x1 : 0x0))
  t104 = concat(extract<63:8>(v6445), (((v6415 == 0) ? 0x1 : 0x0) & 0x48))
  t105 = zext<?>(v6486)
  t106 = (v6502 * v6489)
  t107 = (v6510 + v6500)
  t108 = (v6556 | v5062)
  t109 = (v6032 - v6297)
  t110 = (v6563 * v6570)
  t111 = (v6578 + v6297)
  t112 = (v5921 * v6605)
  t113 = -(v6613)
  t114 = (v6605 - v6613)
  t115 = (v6783 * v5768)
  t116 = (v6773 - v6791)
  t117 = (v6801 + v6795)
  t118 = (v6821 + v6823)
  t119 = (v6825 + 0xec653)
  t120 = (v6849 + v6791)
  t121 = (v6873 + v6865)
  t122 = (v6875 + v6833)
  t123 = extract<63:56>(v2048)
  t124 = extract<55:48>(v2048)
  t125 = extract<47:40>(v2048)
  t126 = extract<39:32>(v2048)
  t127 = extract<31:24>(v2048)
  t128 = extract<23:16>(v2048)
  t129 = extract<15:8>(v2048)
  t130 = extract<63:56>(v2050)
  t131 = extract<55:48>(v2050)
  t132 = extract<47:40>(v2050)
  t133 = extract<39:32>(v2050)
  t134 = extract<31:24>(v2050)
  t135 = extract<23:16>(v2050)
  t136 = extract<15:8>(v2050)
  t137 = extract<63:56>(v2054)
  t138 = extract<55:48>(v2054)
  t139 = extract<47:40>(v2054)
  t140 = extract<39:32>(v2054)
  t141 = extract<31:24>(v2054)
  t142 = extract<23:16>(v2054)
  t143 = extract<15:8>(v2054)
  t144 = extract<63:56>(v2058)
  t145 = extract<55:48>(v2058)
  t146 = extract<47:40>(v2058)
  t147 = extract<39:32>(v2058)
  t148 = extract<31:24>(v2058)
  t149 = extract<23:16>(v2058)
  t150 = extract<15:8>(v2058)
  t151 = extract<63:56>(v2056)
  t152 = extract<55:48>(v2056)
  t153 = extract<47:40>(v2056)
  t154 = extract<39:32>(v2056)
  t155 = extract<31:24>(v2056)
  t156 = extract<23:16>(v2056)
  t157 = extract<15:8>(v2056)
  t158 = extract<63:56>(v2051)
  t159 = extract<55:48>(v2051)
  t160 = extract<47:40>(v2051)
  t161 = extract<39:32>(v2051)
  t162 = extract<31:24>(v2051)
  t163 = extract<23:16>(v2051)
  t164 = extract<15:8>(v2051)
  t165 = extract<63:56>(v2053)
  t166 = extract<55:48>(v2053)
  t167 = extract<47:40>(v2053)
  t168 = extract<39:32>(v2053)
  t169 = extract<31:24>(v2053)
  t170 = extract<23:16>(v2053)
  t171 = extract<15:8>(v2053)
  t172 = extract<63:56>(v2055)
  t173 = extract<55:48>(v2055)
  t174 = extract<47:40>(v2055)
  t175 = extract<39:32>(v2055)
  t176 = extract<31:24>(v2055)
  t177 = extract<23:16>(v2055)
  t178 = extract<15:8>(v2055)
  t179 = extract<63:56>(v2057)
  t180 = extract<55:48>(v2057)
  t181 = extract<47:40>(v2057)
  t182 = extract<39:32>(v2057)
  t183 = extract<31:24>(v2057)
  t184 = extract<23:16>(v2057)
  t185 = extract<15:8>(v2057)
  t186 = extract<63:56>(v2403)
  t187 = extract<55:48>(v2403)
  t188 = extract<47:40>(v2403)
  t189 = extract<39:32>(v2403)
  t190 = extract<31:24>(v2403)
  t191 = extract<23:16>(v2403)
  t192 = extract<15:8>(v2403)
  t193 = extract<63:56>(v2059)
  t194 = extract<55:48>(v2059)
  t195 = extract<47:40>(v2059)
  t196 = extract<39:32>(v2059)
  t197 = extract<31:24>(v2059)
  t198 = extract<23:16>(v2059)
  t199 = extract<15:8>(v2059)
  t200 = extract<63:56>(v2049)
  t201 = extract<55:48>(v2049)
  t202 = extract<47:40>(v2049)
  t203 = extract<39:32>(v2049)
  t204 = extract<31:24>(v2049)
  t205 = extract<23:16>(v2049)
  t206 = extract<15:8>(v2049)
  t207 = extract<63:56>(v3251)
  t208 = extract<55:48>(v3251)
  t209 = extract<47:40>(v3251)
  t210 = extract<39:32>(v3251)
  t211 = extract<31:24>(v3251)
  t212 = extract<23:16>(v3251)
  t213 = extract<15:8>(v3251)
  t214 = extract<63:56>(v3264)
  t215 = extract<55:48>(v3264)
  t216 = extract<47:40>(v3264)
  t217 = extract<39:32>(v3264)
  t218 = extract<31:24>(v3264)
  t219 = extract<23:16>(v3264)
  t220 = extract<15:8>(v3264)
  t221 = extract<63:56>(v3277)
  t222 = extract<55:48>(v3277)
  t223 = extract<47:40>(v3277)
  t224 = extract<39:32>(v3277)
  t225 = extract<31:24>(v3277)
  t226 = extract<23:16>(v3277)
  t227 = extract<15:8>(v3277)
  t228 = extract<63:56>(v3290)
  t229 = extract<55:48>(v3290)
  t230 = extract<47:40>(v3290)
  t231 = extract<39:32>(v3290)
  t232 = extract<31:24>(v3290)
  t233 = extract<23:16>(v3290)
  t234 = extract<15:8>(v3290)
  t235 = extract<63:56>(v3305)
  t236 = extract<55:48>(v3305)
  t237 = extract<47:40>(v3305)
  t238 = extract<39:32>(v3305)
  t239 = extract<31:24>(v3305)
  t240 = extract<23:16>(v3305)
  t241 = extract<15:8>(v3305)
  t242 = extract<63:56>(v3318)
  t243 = extract<55:48>(v3318)
  t244 = extract<47:40>(v3318)
  t245 = extract<39:32>(v3318)
  t246 = extract<31:24>(v3318)
  t247 = extract<23:16>(v3318)
  t248 = extract<15:8>(v3318)
  t249 = extract<63:56>(v3331)
  t250 = extract<55:48>(v3331)
  t251 = extract<47:40>(v3331)
  t252 = extract<39:32>(v3331)
  t253 = extract<31:24>(v3331)
  t254 = extract<23:16>(v3331)
  t255 = extract<15:8>(v3331)
  t256 = extract<63:56>(v4801)
  t257 = extract<55:48>(v4801)
  t258 = extract<47:40>(v4801)
  t259 = extract<39:32>(v4801)
  t260 = extract<31:24>(v4801)
  t261 = extract<23:16>(v4801)
  t262 = extract<15:8>(v4801)
  t263 = extract<63:56>(v4841)
  t264 = extract<55:48>(v4841)
  t265 = extract<47:40>(v4841)
  t266 = extract<39:32>(v4841)
  t267 = extract<31:24>(v4841)
  t268 = extract<23:16>(v4841)
  t269 = extract<15:8>(v4841)
  t270 = extract<63:56>(v4995)
  t271 = extract<55:48>(v4995)
  t272 = extract<47:40>(v4995)
  t273 = extract<39:32>(v4995)
  t274 = extract<31:24>(v4995)
  t275 = extract<23:16>(v4995)
  t276 = extract<15:8>(v4995)
  t277 = (((v4917 == 1) ? 0x1 : 0x0) & 0x1)
  t278 = zext<?>(v5057)
  t279 = (extract<31:0>(v5015) & v5058)
  t280 = extract<63:56>(v5062)
  t281 = extract<55:48>(v5062)
  t282 = extract<47:40>(v5062)
  t283 = extract<39:32>(v5062)
  t284 = extract<31:24>(v5061)
  t285 = extract<23:16>(v5061)
  t286 = extract<15:8>(v5061)
  t287 = extract<63:56>(v5768)
  t288 = extract<55:48>(v5768)
  t289 = extract<47:40>(v5768)
  t290 = extract<39:32>(v5768)
  t291 = extract<31:24>(v5768)
  t292 = extract<23:16>(v5768)
  t293 = extract<15:8>(v5768)
  t294 = extract<63:56>(v5888)
  t295 = extract<55:48>(v5888)
  t296 = extract<47:40>(v5888)
  t297 = extract<39:32>(v5888)
  t298 = extract<31:24>(v5888)
  t299 = extract<23:16>(v5888)
  t300 = extract<15:8>(v5888)
  t301 = extract<63:56>(v6009)
  t302 = extract<55:48>(v6009)
  t303 = extract<47:40>(v6009)
  t304 = extract<39:32>(v6009)
  t305 = extract<31:24>(v6009)
  t306 = extract<23:16>(v6009)
  t307 = extract<15:8>(v6009)
  t308 = extract<63:56>(v6057)
  t309 = extract<55:48>(v6057)
  t310 = extract<47:40>(v6057)
  t311 = extract<39:32>(v6057)
  t312 = extract<31:24>(v6057)
  t313 = extract<23:16>(v6057)
  t314 = extract<15:8>(v6057)
  t315 = extract<63:56>(v6076)
  t316 = extract<55:48>(v6076)
  t317 = extract<47:40>(v6076)
  t318 = extract<39:32>(v6076)
  t319 = extract<31:24>(v6076)
  t320 = extract<23:16>(v6076)
  t321 = extract<15:8>(v6076)
  t322 = extract<31:0>(v6124)
  t323 = (v6108 - v6099)
  t324 = (extract<31:0>(v6124) + zext<?>(v6143))
  t325 = (v6108 - v6158)
  t326 = (v6149 - (v6133 + zext<?>(v6167)))
  t327 = extract<31:0>(v6216)
  t328 = (v6207 - v6257)
  t329 = (v6248 - (v6232 + zext<?>(v6266)))
  t330 = extract<63:56>(v6419)
  t331 = extract<55:48>(v6419)
  t332 = extract<47:40>(v6419)
  t333 = extract<39:32>(v6419)
  t334 = extract<31:24>(v6419)
  t335 = extract<23:16>(v6419)
  t336 = extract<15:8>(v6419)
  t337 = extract<63:56>(v6432)
  t338 = extract<55:48>(v6432)
  t339 = extract<47:40>(v6432)
  t340 = extract<39:32>(v6432)
  t341 = extract<31:24>(v6432)
  t342 = extract<23:16>(v6432)
  t343 = extract<15:8>(v6432)
  t344 = extract<63:56>(v6445)
  t345 = extract<55:48>(v6445)
  t346 = extract<47:40>(v6445)
  t347 = extract<39:32>(v6445)
  t348 = extract<31:24>(v6445)
  t349 = extract<23:16>(v6445)
  t350 = extract<15:8>(v6445)
  t351 = extract<63:56>(v6373)
  t352 = extract<55:48>(v6373)
  t353 = extract<47:40>(v6373)
  t354 = extract<39:32>(v6373)
  t355 = extract<31:24>(v6373)
  t356 = extract<23:16>(v6373)
  t357 = extract<15:8>(v6373)
  t358 = (((v6415 == 0) ? 0x1 : 0x0) & 0x48)
  t359 = zext<?>(v6485)
  t360 = extract<63:56>(v6514)
  t361 = extract<55:48>(v6514)
  t362 = extract<47:40>(v6514)
  t363 = extract<39:32>(v6514)
  t364 = extract<31:24>(v6514)
  t365 = extract<23:16>(v6514)
  t366 = extract<15:8>(v6514)
  t367 = extract<63:56>(v6582)
  t368 = extract<55:48>(v6582)
  t369 = extract<47:40>(v6582)
  t370 = extract<39:32>(v6582)
  t371 = extract<31:24>(v6582)
  t372 = extract<23:16>(v6582)
  t373 = extract<15:8>(v6582)
  t374 = extract<63:56>(v6675)
  t375 = extract<55:48>(v6675)
  t376 = extract<47:40>(v6675)
  t377 = extract<39:32>(v6675)
  t378 = extract<31:24>(v6675)
  t379 = extract<23:16>(v6675)
  t380 = extract<15:8>(v6675)
  t381 = extract<7:0>(v6951)
  t382 = (0x2 * extract<7:0>(v6951))
  t383 = (0x3 * extract<7:0>(v6951))
  t384 = (0x4 * extract<7:0>(v6951))
  t385 = (0x5 * extract<7:0>(v6951))
  t386 = (0x6 * extract<7:0>(v6951))
  t387 = (0x7 * extract<7:0>(v6951))
  t388 = (0x8 * extract<7:0>(v6951))
  t389 = (0x9 * extract<7:0>(v6951))
  t390 = (0xa * extract<7:0>(v6951))
  t391 = (0xb * extract<7:0>(v6951))
  t392 = (0xc * extract<7:0>(v6951))
  t393 = (0xd * extract<7:0>(v6951))
  t394 = (0xe * extract<7:0>(v6951))
  t395 = (0xf * extract<7:0>(v6951))
  t396 = (0x10 * extract<7:0>(v6951))
  t397 = (0x11 * extract<7:0>(v6951))
  t398 = (0x12 * extract<7:0>(v6951))
  t399 = (0x13 * extract<7:0>(v6951))
  t400 = (0x14 * extract<7:0>(v6951))
  t401 = (0x15 * extract<7:0>(v6951))
  t402 = (0x16 * extract<7:0>(v6951))
  t403 = (0x17 * extract<7:0>(v6951))
  t404 = (0x18 * extract<7:0>(v6951))
  t405 = (0x19 * extract<7:0>(v6951))
  t406 = (0x1a * extract<7:0>(v6951))
  t407 = (0x1b * extract<7:0>(v6951))
  t408 = (0x1c * extract<7:0>(v6951))
  t409 = (0x1d * extract<7:0>(v6951))
  t410 = (0x1e * extract<7:0>(v6951))
  t411 = (0x1f * extract<7:0>(v6951))
  t412 = (0x20 * extract<7:0>(v6951))
  t413 = (0x21 * extract<7:0>(v6951))
  t414 = (0x22 * extract<7:0>(v6951))
  t415 = (0x23 * extract<7:0>(v6951))
  t416 = (0x24 * extract<7:0>(v6951))
  t417 = (0x25 * extract<7:0>(v6951))
  t418 = (0x26 * extract<7:0>(v6951))
  t419 = (0x27 * extract<7:0>(v6951))
  t420 = (0x28 * extract<7:0>(v6951))
  t421 = (0x29 * extract<7:0>(v6951))
  t422 = (0x2a * extract<7:0>(v6951))
  t423 = (0x2b * extract<7:0>(v6951))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14188f950: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1400f17af: mov rbp, rsp
    rbp = v2770;

    // 0x1400f17b9: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1400f1818: imul rcx, r10
    rcx = v2871;

    // 0x1400f1840: mov rbx, rdi
    rbx = v2914;

    // 0x1400f1843: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x1400f1855: mov rsi, rdx
    rsi = v2922;

    // 0x1400f186b: imul rdi, rbx
    rdi = v2950;

    // 0x1400f18a2: imul rcx, r10
    rcx = v3014;

    // 0x1400f18d3: imul rdi, r10
    rdi = v3062;

    // 0x1400f18ea: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1400f18f5: imul rsi, rbx
    rsi = v3092;

    // 0x1400f192a: imul rdi, rbx
    rdi = v3179;

    // 0x1400f192e: mov r14, rbx
    r14 = v2916;

    // 0x1400f1935: mov r9, rdi
    r9 = v3187;

    // 0x1400f194b: mov rbx, rdi
    rbx = v3223;

    // 0x1400f1955: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1400f195d: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1400f1966: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1400f196f: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1400f197b: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1400f198a: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1400f1992: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1400f19a1: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1400f19ad: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1400f19f5: mov r12, rbx
    r12 = v3225;

    // 0x1400f19ff: add r9, rcx
    r9 = v3394;

    // 0x1400f1a30: mov r8, rdi
    r8 = v3303;

    // 0x1400f1a33: mov rcx, rdi
    rcx = v3303;

    // 0x1400f1a44: mov rax, rcx
    rax = v3478;

    // 0x1400f1a4a: mov rsi, rax
    rsi = v3489;

    // 0x1400f1a55: imul r9, r10
    r9 = v3466;

    // 0x1400f1a63: mov rax, r8
    rax = v3474;

    // 0x1400f1a76: add rax, rsi
    rax = v3494;

    // 0x1400f1a85: lea r15, [rax + rsi]
    r15 = v3546;

    // 0x1400f1a96: add rsi, rsi
    rsi = v3552;

    // 0x1400f1a99: mov rdi, r15
    rdi = v3548;

    // 0x1400f1a9c: sub r15, rsi
    r15 = v3548;

    // 0x1400f1a9f: mov rsi, rax
    rsi = v3530;

    // 0x1400f1aab: mov rsi, rax
    rsi = v3530;

    // 0x1400f1ae6: mov rcx, rdx
    rcx = v3684;

    // 0x1400f1b09: imul rdx, r14
    rdx = v3724;

    // 0x1400f1b31: add rax, rsi
    rax = v3781;

    // 0x1400f1b42: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3346;

    // 0x1400f1b46: mov rsi, rbx
    rsi = v3814;

    // 0x1400f1b49: xor rsi, rax
    rsi = v3812;

    // 0x1400f1b50: mov rcx, rsi
    rcx = v3825;

    // 0x1400f1b57: mov rdx, rsi
    rdx = v3825;

    // 0x1400f1b6b: mov r9, rbx
    r9 = v3814;

    // 0x1400f1b6e: mov r14, rbx
    r14 = v3814;

    // 0x1400f1b71: xor r9, rdi
    r9 = v3854;

    // 0x1400f1b78: mov rcx, r9
    rcx = v3867;

    // 0x1400f1b7f: mov rbx, r9
    rbx = v3867;

    // 0x1400f1b86: shr rbx, cl
    rbx = v3882;

    // 0x1400f1bb1: mov rdi, r14
    rdi = v3858;

    // 0x1400f1bb4: xor rdi, rsi
    rdi = v3935;

    // 0x1400f1bbb: mov rcx, rdi
    rcx = v3946;

    // 0x1400f1bc2: mov r9, rdi
    r9 = v3946;

    // 0x1400f1bed: mov r9, r14
    r9 = v3858;

    // 0x1400f1bf0: xor r9, rsi
    r9 = v4002;

    // 0x1400f1bf7: mov rcx, r9
    rcx = v4013;

    // 0x1400f1bfe: mov rbx, r9
    rbx = v4013;

    // 0x1400f1c32: mov r9, r14
    r9 = v3858;

    // 0x1400f1c35: xor r9, rdi
    r9 = v4085;

    // 0x1400f1c3c: mov rcx, r9
    rcx = v4096;

    // 0x1400f1c43: mov rbx, r9
    rbx = v4096;

    // 0x1400f1c69: mov rbx, rdx
    rbx = v4160;

    // 0x1400f1c76: mov r12, r8
    r12 = v3474;

    // 0x1400f1c79: mov rdi, r8
    rdi = v3474;

    // 0x1400f1c7c: xor rdi, rdx
    rdi = v4164;

    // 0x1400f1c83: mov rcx, rdi
    rcx = v4177;

    // 0x1400f1c8a: mov r9, rdi
    r9 = v4177;

    // 0x1400f1c96: mov r14, rbx
    r14 = v4206;

    // 0x1400f1cb1: mov rsi, r8
    rsi = v3474;

    // 0x1400f1cb4: xor rsi, rdx
    rsi = v4237;

    // 0x1400f1cbb: mov rcx, rsi
    rcx = v4248;

    // 0x1400f1cc2: mov rdi, rsi
    rdi = v4248;

    // 0x1400f1ced: mov rdi, r8
    rdi = v3474;

    // 0x1400f1cf0: xor rdi, rdx
    rdi = v4304;

    // 0x1400f1cf7: mov rcx, rdi
    rcx = v4315;

    // 0x1400f1cfe: mov rbx, rdi
    rbx = v4315;

    // 0x1400f1d23: mov r13, r11
    r13 = v2792;

    // 0x1400f1d43: sub rdx, rax
    rdx = v4410;

    // 0x1400f1d46: imul rdx, rdi
    rdx = v4412;

    // 0x1400f1d5a: mov r14, r8
    r14 = v3474;

    // 0x1400f1d5d: xor r14, rsi
    r14 = v4433;

    // 0x1400f1d64: mov rcx, r14
    rcx = v4444;

    // 0x1400f1d6b: mov rdi, r14
    rdi = v4444;

    // 0x1400f1d95: mov r8, rsi
    r8 = v4515;

    // 0x1400f1da6: mov r10, r12
    r10 = v4166;

    // 0x1400f1da9: xor r10, rdi
    r10 = v4521;

    // 0x1400f1db0: mov rcx, r10
    rcx = v4532;

    // 0x1400f1db7: mov r11, r10
    r11 = v4532;

    // 0x1400f1dbe: shr r11, cl
    r11 = v4547;

    // 0x1400f1dd9: add rdx, rax
    rdx = v4420;

    // 0x1400f1ddc: mov rax, r11
    rax = v4590;

    // 0x1400f1df3: add rbx, rdx
    rbx = v4608;

    // 0x1400f1e00: mov r15, qword ptr [rbp - 0x18]
    r15 = v3318;

    // 0x1400f1e04: mov rax, r15
    rax = v4650;

    // 0x1400f1e07: xor rax, rsi
    rax = t1;

    // 0x1400f1e0a: imul rax, rsi
    rax = t2;

    // 0x1400f1e0e: mov rcx, rax
    rcx = v4661;

    // 0x1400f1e11: shr rcx, 0x3c
    rcx = t3;

    // 0x1400f1e15: mov rdx, rax
    rdx = v4661;

    // 0x1400f1e18: shr rdx, 0x20
    rdx = t4;

    // 0x1400f1e1c: shr rdx, cl
    rdx = t5;

    // 0x1400f1e1f: xor rdx, rax
    rdx = t6;

    // 0x1400f1e2c: mov r9, r15
    r9 = v4650;

    // 0x1400f1e2f: xor r9, rdi
    r9 = t7;

    // 0x1400f1e32: imul r9, rdi
    r9 = t8;

    // 0x1400f1e36: mov rcx, r9
    rcx = v4708;

    // 0x1400f1e39: shr rcx, 0x3c
    rcx = t9;

    // 0x1400f1e3d: mov rax, r9
    rax = v4708;

    // 0x1400f1e40: shr rax, 0x20
    rax = t10;

    // 0x1400f1e44: shr rax, cl
    rax = t11;

    // 0x1400f1e47: imul rdx, rsi
    rdx = t12;

    // 0x1400f1e4b: xor rax, r9
    rax = t13;

    // 0x1400f1e4e: imul rax, rdi
    rax = t14;

    // 0x1400f1e52: xor rdx, rax
    rdx = t15;

    // 0x1400f1e5f: mov rdi, r15
    rdi = v4650;

    // 0x1400f1e62: xor rdi, rsi
    rdi = t16;

    // 0x1400f1e65: imul rdi, rsi
    rdi = t17;

    // 0x1400f1e69: mov rcx, rdi
    rcx = v4770;

    // 0x1400f1e6c: shr rcx, 0x3c
    rcx = t18;

    // 0x1400f1e70: mov r9, rdi
    r9 = v4770;

    // 0x1400f1e73: shr r9, 0x20
    r9 = t19;

    // 0x1400f1e77: shr r9, cl
    r9 = t20;

    // 0x1400f1e84: xor rcx, rdx
    rcx = t21;

    // 0x1400f1e87: mov rdx, rcx
    rdx = v4801;

    // 0x1400f1e91: xor r9, rdi
    r9 = t22;

    // 0x1400f1e94: imul r9, rsi
    r9 = t23;

    // 0x1400f1e98: xor r9, rax
    r9 = t24;

    // 0x1400f1ea5: xor rsi, r9
    rsi = t25;

    // 0x1400f1eb9: mov r8, qword ptr [rbp - 0x10]
    r8 = v2916;

    // 0x1400f1ed4: imul rdi, rcx
    rdi = v4883;

    // 0x1400f1ed8: mov r10, rdi
    r10 = v4904;

    // 0x1400f1edb: mov rcx, rdx
    rcx = v4808;

    // 0x1400f1ede: or rcx, rsi
    rcx = t26;

    // 0x1400f1ee1: sete sil
    rsi = t27;

    // 0x1400f1eef: mov rdi, r15
    rdi = v4650;

    // 0x1400f1ef2: xor rdi, rdx
    rdi = t28;

    // 0x1400f1ef5: imul rdi, rdx
    rdi = t29;

    // 0x1400f1ef9: mov rcx, rdi
    rcx = v4932;

    // 0x1400f1efc: shr rcx, 0x3c
    rcx = t30;

    // 0x1400f1f00: mov r9, rdi
    r9 = v4932;

    // 0x1400f1f03: shr r9, 0x20
    r9 = t31;

    // 0x1400f1f07: shr r9, cl
    r9 = t32;

    // 0x1400f1f0a: and sil, r8b
    rsi = t33;

    // 0x1400f1f0d: xor r9, rdi
    r9 = t34;

    // 0x1400f1f10: imul r9, rdx
    r9 = t35;

    // 0x1400f1f14: xor r9, rax
    r9 = t36;

    // 0x1400f1f23: xor rdx, r9
    rdx = t37;

    // 0x1400f1f2d: sete cl
    rcx = t38;

    // 0x1400f1f30: mov r8, rcx
    r8 = v5013;

    // 0x1400f1f3d: mov r9, r15
    r9 = v4650;

    // 0x1400f1f40: xor r9, rdi
    r9 = t39;

    // 0x1400f1f43: imul r9, rdi
    r9 = t40;

    // 0x1400f1f47: mov rcx, r9
    rcx = v5028;

    // 0x1400f1f4a: shr rcx, 0x3c
    rcx = t41;

    // 0x1400f1f4e: mov rdx, r9
    rdx = v5028;

    // 0x1400f1f51: shr rdx, 0x20
    rdx = t42;

    // 0x1400f1f55: shr rdx, cl
    rdx = t43;

    // 0x1400f1f58: movzx ecx, sil
    rcx = t44;

    // 0x1400f1f5c: and r8d, ecx
    r8 = t45;

    // 0x1400f1f63: xor rdx, r9
    rdx = t46;

    // 0x1400f1f66: imul rdx, rdi
    rdx = t47;

    // 0x1400f1f6a: xor rdx, rax
    rdx = t48;

    // 0x1400f1f6d: sub rdx, rbx
    rdx = t49;

    // 0x1400f1f74: sub rdx, r10
    rdx = t50;

    // 0x1400f1f81: mov r9, r12
    r9 = v4166;

    // 0x1400f1f84: mov rsi, r12
    rsi = v4166;

    // 0x1400f1f87: xor rsi, rax
    rsi = v5125;

    // 0x1400f1f8e: mov rcx, rsi
    rcx = v5138;

    // 0x1400f1f95: mov rdi, rsi
    rdi = v5138;

    // 0x1400f1fa9: add r11, rdx
    r11 = t51;

    // 0x1400f1fbd: mov rsi, r12
    rsi = v4166;

    // 0x1400f1fc0: xor rsi, rax
    rsi = v5188;

    // 0x1400f1fc7: mov rcx, rsi
    rcx = v5199;

    // 0x1400f1fce: mov rdx, rsi
    rdx = v5199;

    // 0x1400f1ff9: mov rdi, r12
    rdi = v4166;

    // 0x1400f1ffc: xor rdi, rax
    rdi = v5255;

    // 0x1400f2003: mov rcx, rdi
    rcx = v5266;

    // 0x1400f200a: mov r14, rdi
    r14 = v5266;

    // 0x1400f202b: imul r11, r8
    r11 = t52;

    // 0x1400f202f: mov r8, qword ptr [rbp - 0x98]
    r8 = v3225;

    // 0x1400f203c: add r10, r11
    r10 = t53;

    // 0x1400f203f: add r10, rbx
    r10 = t54;

    // 0x1400f204c: sub rdi, r10
    rdi = t55;

    // 0x1400f2068: mov rax, qword ptr [rbp - 0x20]
    rax = v3141;

    // 0x1400f2082: mov rax, r12
    rax = v4166;

    // 0x1400f208c: xor rax, r14
    rax = v5406;

    // 0x1400f2093: mov rcx, rax
    rcx = v5428;

    // 0x1400f209a: mov r13, rax
    r13 = v5428;

    // 0x1400f20ae: mov r15, qword ptr [rbp - 0x30]
    r15 = v3419;

    // 0x1400f20b2: mov r12, qword ptr [rbp - 0x28]
    r12 = v3793;

    // 0x1400f20e2: mov r14, rcx
    r14 = v5515;

    // 0x1400f20ef: xor r9, rax
    r9 = v5524;

    // 0x1400f20f6: mov rcx, r9
    rcx = v5533;

    // 0x1400f20fd: mov r13, r9
    r13 = v5533;

    // 0x1400f2118: sub r13, r11
    r13 = t56;

    // 0x1400f211b: sub r13, rdi
    r13 = v5596;

    // 0x1400f2128: add rax, r13
    rax = t57;

    // 0x1400f212b: add r10, qword ptr [rbp - 0x78]
    r10 = t58;

    // 0x1400f212f: add r10, rdi
    r10 = v5622;

    // 0x1400f2136: add r10, rax
    r10 = v5630;

    // 0x1400f2139: mov r13, r10
    r13 = v5642;

    // 0x1400f2146: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4375;

    // 0x1400f215f: mov rdi, rsi
    rdi = v5654;

    // 0x1400f2168: mov r9, qword ptr [rbp - 0x70]
    r9 = v3346;

    // 0x1400f216c: mov rsi, r9
    rsi = v5691;

    // 0x1400f217a: mov rdi, r9
    rdi = v5691;

    // 0x1400f2180: sub rdi, rsi
    rdi = v5721;

    // 0x1400f2188: add rdi, rsi
    rdi = v5695;

    // 0x1400f218b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3251;

    // 0x1400f218f: sub rcx, rdi
    rcx = v5748;

    // 0x1400f2192: mov r11, qword ptr [rbp - 0x60]
    r11 = v4561;

    // 0x1400f2196: mov rsi, r11
    rsi = v5758;

    // 0x1400f219d: mov r10, qword ptr [rbp - 0x10]
    r10 = v5062;

    // 0x1400f21a1: or r10, qword ptr [rbp - 0x68]
    r10 = t59;

    // 0x1400f21a5: mov r8, qword ptr [rbp - 0x38]
    r8 = v3277;

    // 0x1400f21a9: sub r8, rdi
    r8 = v5775;

    // 0x1400f21ac: sub r8, rsi
    r8 = v5777;

    // 0x1400f21af: imul r8, r10
    r8 = t60;

    // 0x1400f21b7: sub rax, rdi
    rax = v5656;

    // 0x1400f21ba: sub rax, rsi
    rax = v5808;

    // 0x1400f21bd: add rsi, r8
    rsi = v5793;

    // 0x1400f21c0: sub rax, r8
    rax = t61;

    // 0x1400f21cd: add r8, rax
    r8 = t62;

    // 0x1400f21d0: lea rax, [rsi + rdi]
    rax = v5824;

    // 0x1400f21d4: sub rcx, rsi
    rcx = t63;

    // 0x1400f21d7: mov r12, qword ptr [rbp - 0x58]
    r12 = v5363;

    // 0x1400f21df: add rax, r8
    rax = v5850;

    // 0x1400f21e2: sub rcx, r8
    rcx = v5852;

    // 0x1400f21e5: mov r8, r14
    r8 = v5522;

    // 0x1400f21ec: add rcx, rax
    rcx = v5866;

    // 0x1400f21f3: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3264;

    // 0x1400f21f7: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3318;

    // 0x1400f21fb: sub rcx, rdi
    rcx = t64;

    // 0x1400f21fe: mov r14, r10
    r14 = v5768;

    // 0x1400f2201: or r14, r11
    r14 = v5919;

    // 0x1400f2204: mov rax, r14
    rax = v5921;

    // 0x1400f2207: imul rax, rcx
    rax = t65;

    // 0x1400f220b: sub rdx, rdi
    rdx = t66;

    // 0x1400f220e: sub rdx, rax
    rdx = t67;

    // 0x1400f221b: add rsi, rdx
    rsi = t68;

    // 0x1400f221e: lea rdx, [rax + rdi]
    rdx = t69;

    // 0x1400f2222: sub rcx, rax
    rcx = t70;

    // 0x1400f2229: add rdx, rsi
    rdx = v5960;

    // 0x1400f222c: mov rax, rcx
    rax = v5962;

    // 0x1400f222f: sub rax, rsi
    rax = v5982;

    // 0x1400f2236: mov r10, r8
    r10 = v5882;

    // 0x1400f223d: add rax, rdx
    rax = v5974;

    // 0x1400f2244: mov rdi, r9
    rdi = v5691;

    // 0x1400f2247: mov rax, r9
    rax = v5691;

    // 0x1400f224a: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3305;

    // 0x1400f2251: or rax, rsi
    rax = v6032;

    // 0x1400f2254: lea rbx, [r9 + rsi]
    rbx = v6032;

    // 0x1400f2258: mov rdx, rbx
    rdx = v6041;

    // 0x1400f225b: sub rdx, rax
    rdx = t71;

    // 0x1400f2268: lea rax, [r15 + r13]
    rax = t72;

    // 0x1400f226c: add rax, 0xec653
    rax = t73;

    // 0x1400f2276: add r13, r15
    r13 = t74;

    // 0x1400f2287: mov r11, rsi
    r11 = v6032;

    // 0x1400f228a: and r11, r8
    r11 = t75;

    // 0x1400f228d: mov r13, rbx
    r13 = v6041;

    // 0x1400f2290: and r13, r8
    r13 = t76;

    // 0x1400f2297: mov rax, rsi
    rax = v6032;

    // 0x1400f229a: shr rax, 0x2a
    rax = t77;

    // 0x1400f22a1: or ecx, eax
    rcx = t78;

    // 0x1400f22a6: adc r9d, eax
    r9 = t79;

    // 0x1400f22a9: and r8, rdx
    r8 = t80;

    // 0x1400f22af: sbb r9d, ecx
    r9 = t81;

    // 0x1400f22b2: shl r9, 0x2a
    r9 = t82;

    // 0x1400f22b6: or r9, r8
    r9 = t83;

    // 0x1400f22c3: mov rcx, rsi
    rcx = v6032;

    // 0x1400f22c6: and rcx, rax
    rcx = t84;

    // 0x1400f22c9: and rbx, rax
    rbx = t85;

    // 0x1400f22cc: mov r8, rsi
    r8 = v6032;

    // 0x1400f22cf: shr r8, 0x24
    r8 = t86;

    // 0x1400f22da: or r11d, r8d
    r11 = t87;

    // 0x1400f22e0: adc edi, r8d
    rdi = t88;

    // 0x1400f22e3: and rdx, rax
    rdx = t89;

    // 0x1400f22e9: sbb edi, r11d
    rdi = t90;

    // 0x1400f22ec: shl rdi, 0x24
    rdi = t91;

    // 0x1400f22f0: or rdi, rdx
    rdi = t92;

    // 0x1400f22f3: mov rax, rdi
    rax = v6288;

    // 0x1400f22f6: mov r13, rdi
    r13 = v6288;

    // 0x1400f22f9: sub rax, r9
    rax = t93;

    // 0x1400f22fc: imul rax, qword ptr [rbp - 0x40]
    rax = v6299;

    // 0x1400f2301: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3290;

    // 0x1400f2308: sub rdx, r9
    rdx = t94;

    // 0x1400f230b: lea rcx, [rax + r9]
    rcx = t95;

    // 0x1400f230f: sub rdx, rax
    rdx = t96;

    // 0x1400f2312: mov rax, rdx
    rax = v6323;

    // 0x1400f2315: mov rbx, r10
    rbx = v5996;

    // 0x1400f2318: or rbx, r12
    rbx = v5860;

    // 0x1400f231b: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4891;

    // 0x1400f231f: mov rdx, rdi
    rdx = v6342;

    // 0x1400f2322: mov r12, qword ptr [rbp - 0x60]
    r12 = v4561;

    // 0x1400f2326: or rdx, r12
    rdx = v6344;

    // 0x1400f2329: or rdx, rbx
    rdx = v6348;

    // 0x1400f232c: or rdx, qword ptr [rbp - 0x10]
    rdx = t97;

    // 0x1400f2330: imul rdx, rax
    rdx = t98;

    // 0x1400f2334: add rdx, rcx
    rdx = t99;

    // 0x1400f2337: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4995;

    // 0x1400f233e: or rcx, qword ptr [rbp - 0xa8]
    rcx = t100;

    // 0x1400f2350: mov r11b, byte ptr [rbp - 2]
    r11 = t101;

    // 0x1400f2357: or rcx, qword ptr [rbp - 0xb0]
    rcx = t102;

    // 0x1400f235e: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2673;

    // 0x1400f2365: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6057;

    // 0x1400f236c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5888;

    // 0x1400f2374: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6009;

    // 0x1400f2383: setne cl
    rcx = t103;

    // 0x1400f2386: or cl, r11b
    rcx = t103;

    // 0x1400f2389: and cl, al
    rcx = t104;

    // 0x1400f238b: movzx eax, cl
    rax = t105;

    // 0x1400f238e: or rax, rbx
    rax = v6487;

    // 0x1400f2391: mov r10, qword ptr [rbp - 0x90]
    r10 = v4166;

    // 0x1400f2398: mov rcx, r10
    rcx = v6496;

    // 0x1400f239b: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3684;

    // 0x1400f23a5: imul rcx, rax
    rcx = t106;

    // 0x1400f23a9: add rcx, rdx
    rcx = t107;

    // 0x1400f23b3: mov rax, qword ptr [rbp - 0xf8]
    rax = v2820;

    // 0x1400f23ba: or rax, r8
    rax = v6394;

    // 0x1400f23bd: or rax, rdi
    rax = v6342;

    // 0x1400f23c0: or rax, r12
    rax = v6542;

    // 0x1400f23c3: or rax, rbx
    rax = v6549;

    // 0x1400f23c6: or rax, qword ptr [rbp - 0x10]
    rax = t108;

    // 0x1400f23ca: sub rsi, r13
    rsi = t109;

    // 0x1400f23cd: imul rax, rsi
    rax = t110;

    // 0x1400f23d1: add rax, r13
    rax = t111;

    // 0x1400f23db: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3331;

    // 0x1400f23e2: mov rax, qword ptr [rbp - 0x20]
    rax = v5391;

    // 0x1400f23e6: sub rcx, rax
    rcx = v6601;

    // 0x1400f23e9: imul r14, rcx
    r14 = t112;

    // 0x1400f23ed: mov rdx, r10
    rdx = v6496;

    // 0x1400f23f0: sub rdx, rax
    rdx = v6617;

    // 0x1400f23f3: sub rdx, r14
    rdx = t113;

    // 0x1400f23fb: add rax, r14
    rax = v6613;

    // 0x1400f23fe: sub rcx, r14
    rcx = t114;

    // 0x1400f2401: add rax, rdx
    rax = v6639;

    // 0x1400f2404: sub rcx, rdx
    rcx = v6647;

    // 0x1400f240c: add rcx, rax
    rcx = v6655;

    // 0x1400f2443: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4206;

    // 0x1400f2458: add rax, rsi
    rax = v6739;

    // 0x1400f245b: imul rax, qword ptr [rbp - 0x40]
    rax = v6741;

    // 0x1400f246a: sub rsi, r15
    rsi = v6753;

    // 0x1400f247a: imul rcx, qword ptr [rbp - 0x30]
    rcx = t115;

    // 0x1400f248d: sub rsi, rcx
    rsi = t116;

    // 0x1400f2490: add rsi, rdx
    rsi = t117;

    // 0x1400f2497: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2918;

    // 0x1400f249e: mov r8, qword ptr [rbp - 0x18]
    r8 = v6076;

    // 0x1400f24a2: add rdx, r8
    rdx = t118;

    // 0x1400f24a5: add rdx, 0xec653
    rdx = t119;

    // 0x1400f24ac: add rax, rdi
    rax = v6749;

    // 0x1400f24af: add rax, r15
    rax = v6841;

    // 0x1400f24b2: add rax, rcx
    rax = t120;

    // 0x1400f24b5: add rax, rsi
    rax = v6857;

    // 0x1400f24c2: add rcx, rax
    rcx = t121;

    // 0x1400f24c5: add rcx, rdx
    rcx = t122;

    // 0x1400f24c8: mov r12, r9
    r12 = v6417;

    // 0x1400f24d2: pop rbp
    rbp = v2057;

    // 0x1403911ad: mov rsp, r12
    rsp = v6891;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6432;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6445;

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
    r9 = v6373;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6514;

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
    rbx = v6582;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6675;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403911bd: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t123;
    *(uint8_t*)0x7fff001fee4e = t124;
    *(uint8_t*)0x7fff001fee4d = t125;
    *(uint8_t*)0x7fff001fee4c = t126;
    *(uint8_t*)0x7fff001fee4b = t127;
    *(uint8_t*)0x7fff001fee4a = t128;
    *(uint8_t*)0x7fff001fee49 = t129;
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
    *(uint8_t*)0x7fff001fee77 = t130;
    *(uint8_t*)0x7fff001fee76 = t131;
    *(uint8_t*)0x7fff001fee75 = t132;
    *(uint8_t*)0x7fff001fee74 = t133;
    *(uint8_t*)0x7fff001fee73 = t134;
    *(uint8_t*)0x7fff001fee72 = t135;
    *(uint8_t*)0x7fff001fee71 = t136;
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
    *(uint8_t*)0x7fff001fee97 = t137;
    *(uint8_t*)0x7fff001fee96 = t138;
    *(uint8_t*)0x7fff001fee95 = t139;
    *(uint8_t*)0x7fff001fee94 = t140;
    *(uint8_t*)0x7fff001fee93 = t141;
    *(uint8_t*)0x7fff001fee92 = t142;
    *(uint8_t*)0x7fff001fee91 = t143;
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
    *(uint8_t*)0x7fff001feecf = t144;
    *(uint8_t*)0x7fff001feece = t145;
    *(uint8_t*)0x7fff001feecd = t146;
    *(uint8_t*)0x7fff001feecc = t147;
    *(uint8_t*)0x7fff001feecb = t148;
    *(uint8_t*)0x7fff001feeca = t149;
    *(uint8_t*)0x7fff001feec9 = t150;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t151;
    *(uint8_t*)0x7fff001fee26 = t152;
    *(uint8_t*)0x7fff001fee25 = t153;
    *(uint8_t*)0x7fff001fee24 = t154;
    *(uint8_t*)0x7fff001fee23 = t155;
    *(uint8_t*)0x7fff001fee22 = t156;
    *(uint8_t*)0x7fff001fee21 = t157;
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
    *(uint8_t*)0x7fff001fef2f = t158;
    *(uint8_t*)0x7fff001fef2e = t159;
    *(uint8_t*)0x7fff001fef2d = t160;
    *(uint8_t*)0x7fff001fef2c = t161;
    *(uint8_t*)0x7fff001fef2b = t162;
    *(uint8_t*)0x7fff001fef2a = t163;
    *(uint8_t*)0x7fff001fef29 = t164;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t165;
    *(uint8_t*)0x7fff001fef3e = t166;
    *(uint8_t*)0x7fff001fef3d = t167;
    *(uint8_t*)0x7fff001fef3c = t168;
    *(uint8_t*)0x7fff001fef3b = t169;
    *(uint8_t*)0x7fff001fef3a = t170;
    *(uint8_t*)0x7fff001fef39 = t171;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t172;
    *(uint8_t*)0x7fff001fef46 = t173;
    *(uint8_t*)0x7fff001fef45 = t174;
    *(uint8_t*)0x7fff001fef44 = t175;
    *(uint8_t*)0x7fff001fef43 = t176;
    *(uint8_t*)0x7fff001fef42 = t177;
    *(uint8_t*)0x7fff001fef41 = t178;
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
    *(uint8_t*)0x7fff001fef67 = t179;
    *(uint8_t*)0x7fff001fef66 = t180;
    *(uint8_t*)0x7fff001fef65 = t181;
    *(uint8_t*)0x7fff001fef64 = t182;
    *(uint8_t*)0x7fff001fef63 = t183;
    *(uint8_t*)0x7fff001fef62 = t184;
    *(uint8_t*)0x7fff001fef61 = t185;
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
    *(uint8_t*)0x7fff001fef97 = t186;
    *(uint8_t*)0x7fff001fef96 = t187;
    *(uint8_t*)0x7fff001fef95 = t188;
    *(uint8_t*)0x7fff001fef94 = t189;
    *(uint8_t*)0x7fff001fef93 = t190;
    *(uint8_t*)0x7fff001fef92 = t191;
    *(uint8_t*)0x7fff001fef91 = t192;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t193;
    *(uint8_t*)0x7fff001fef9e = t194;
    *(uint8_t*)0x7fff001fef9d = t195;
    *(uint8_t*)0x7fff001fef9c = t196;
    *(uint8_t*)0x7fff001fef9b = t197;
    *(uint8_t*)0x7fff001fef9a = t198;
    *(uint8_t*)0x7fff001fef99 = t199;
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
    *(uint8_t*)0x7fff001fefb7 = t200;
    *(uint8_t*)0x7fff001fefb6 = t201;
    *(uint8_t*)0x7fff001fefb5 = t202;
    *(uint8_t*)0x7fff001fefb4 = t203;
    *(uint8_t*)0x7fff001fefb3 = t204;
    *(uint8_t*)0x7fff001fefb2 = t205;
    *(uint8_t*)0x7fff001fefb1 = t206;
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

    // 0x140483cba: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14188f961: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14188f972: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1400f17ae: push rbp
    *(uint8_t*)0x7fff001fee37 = t179;
    *(uint8_t*)0x7fff001fee36 = t180;
    *(uint8_t*)0x7fff001fee35 = t181;
    *(uint8_t*)0x7fff001fee34 = t182;
    *(uint8_t*)0x7fff001fee33 = t183;
    *(uint8_t*)0x7fff001fee32 = t184;
    *(uint8_t*)0x7fff001fee31 = t185;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1400f17da: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5e1a8581781617a7;

    // 0x1400f17e0: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v2820;

    // 0x1400f17f4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5e1a8581781617a8;

    // 0x1400f1826: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x41bb30d382b81245;

    // 0x1400f1829: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1400f1839: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x41bb30d382b81246;

    // 0x1400f18fc: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v2918;

    // 0x1400f1909: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3141;

    // 0x1400f1931: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2916;

    // 0x1400f1944: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xdedc52403a6a0a6e;

    // 0x1400f194e: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1400f1959: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0xbf;
    *(uint8_t*)0x7fff001fedbe = 0xb;
    *(uint8_t*)0x7fff001fedbd = 0x8d;
    *(uint8_t*)0x7fff001fedbc = 0xae;
    *(uint8_t*)0x7fff001fedbb = 0xbf;
    *(uint8_t*)0x7fff001fedba = 0x20;
    *(uint8_t*)0x7fff001fedb9 = 0x99;
    *(uint64_t*)0x7fff001fedb8 = v3238;

    // 0x1400f1962: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t207;
    *(uint8_t*)0x7fff001fedee = t208;
    *(uint8_t*)0x7fff001feded = t209;
    *(uint8_t*)0x7fff001fedec = t210;
    *(uint8_t*)0x7fff001fedeb = t211;
    *(uint8_t*)0x7fff001fedea = t212;
    *(uint8_t*)0x7fff001fede9 = t213;
    *(uint64_t*)0x7fff001fede8 = v3251;

    // 0x1400f196b: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t214;
    *(uint8_t*)0x7fff001fede6 = t215;
    *(uint8_t*)0x7fff001fede5 = t216;
    *(uint8_t*)0x7fff001fede4 = t217;
    *(uint8_t*)0x7fff001fede3 = t218;
    *(uint8_t*)0x7fff001fede2 = t219;
    *(uint8_t*)0x7fff001fede1 = t220;
    *(uint64_t*)0x7fff001fede0 = v3264;

    // 0x1400f1977: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t221;
    *(uint8_t*)0x7fff001fedfe = t222;
    *(uint8_t*)0x7fff001fedfd = t223;
    *(uint8_t*)0x7fff001fedfc = t224;
    *(uint8_t*)0x7fff001fedfb = t225;
    *(uint8_t*)0x7fff001fedfa = t226;
    *(uint8_t*)0x7fff001fedf9 = t227;
    *(uint64_t*)0x7fff001fedf8 = v3277;

    // 0x1400f1983: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t228;
    *(uint8_t*)0x7fff001fed5e = t229;
    *(uint8_t*)0x7fff001fed5d = t230;
    *(uint8_t*)0x7fff001fed5c = t231;
    *(uint8_t*)0x7fff001fed5b = t232;
    *(uint8_t*)0x7fff001fed5a = t233;
    *(uint8_t*)0x7fff001fed59 = t234;
    *(uint64_t*)0x7fff001fed58 = v3290;

    // 0x1400f199a: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t235;
    *(uint8_t*)0x7fff001fed66 = t236;
    *(uint8_t*)0x7fff001fed65 = t237;
    *(uint8_t*)0x7fff001fed64 = t238;
    *(uint8_t*)0x7fff001fed63 = t239;
    *(uint8_t*)0x7fff001fed62 = t240;
    *(uint8_t*)0x7fff001fed61 = t241;
    *(uint64_t*)0x7fff001fed60 = v3305;

    // 0x1400f19a9: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t242;
    *(uint8_t*)0x7fff001fee1e = t243;
    *(uint8_t*)0x7fff001fee1d = t244;
    *(uint8_t*)0x7fff001fee1c = t245;
    *(uint8_t*)0x7fff001fee1b = t246;
    *(uint8_t*)0x7fff001fee1a = t247;
    *(uint8_t*)0x7fff001fee19 = t248;
    *(uint64_t*)0x7fff001fee18 = v3318;

    // 0x1400f19b5: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t249;
    *(uint8_t*)0x7fff001fed46 = t250;
    *(uint8_t*)0x7fff001fed45 = t251;
    *(uint8_t*)0x7fff001fed44 = t252;
    *(uint8_t*)0x7fff001fed43 = t253;
    *(uint8_t*)0x7fff001fed42 = t254;
    *(uint8_t*)0x7fff001fed41 = t255;
    *(uint64_t*)0x7fff001fed40 = v3331;

    // 0x1400f19ca: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3346;

    // 0x1400f19f8: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3225;

    // 0x1400f1a02: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3419;

    // 0x1400f1abd: cmp rdi, rsi
    *(bytes<0>*)<sym> = v3609;

    // 0x1400f1ac6: cmp rdi, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400f1ad8: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xb4;
    *(uint8_t*)0x7fff001fed6e = 0x73;
    *(uint8_t*)0x7fff001fed6d = 0xee;
    *(uint8_t*)0x7fff001fed6c = 0x7a;
    *(uint8_t*)0x7fff001fed6b = 0xc7;
    *(uint8_t*)0x7fff001fed6a = 0xc8;
    *(uint8_t*)0x7fff001fed69 = 0xba;
    *(uint64_t*)0x7fff001fed68 = v3684;

    // 0x1400f1b34: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3793;

    // 0x1400f1c63: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1e6e6fabc9d1c5f4;

    // 0x1400f1c99: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4206;

    // 0x1400f1d2c: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x48;

    // 0x1400f1d35: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4392;

    // 0x1400f1d8e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x1d477afb16c5f352;

    // 0x1400f1dc4: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4561;

    // 0x1400f1dd2: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x36;
    *(uint8_t*)0x7fff001fed7e = 0xc1;
    *(uint8_t*)0x7fff001fed7d = 0x4d;
    *(uint8_t*)0x7fff001fed7c = 0x20;
    *(uint8_t*)0x7fff001fed7b = 0x93;
    *(uint8_t*)0x7fff001fed7a = 0x22;
    *(uint8_t*)0x7fff001fed79 = 0xdd;
    *(uint64_t*)0x7fff001fed78 = v4590;

    // 0x1400f1e8a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t256;
    *(uint8_t*)0x7fff001fed8e = t257;
    *(uint8_t*)0x7fff001fed8d = t258;
    *(uint8_t*)0x7fff001fed8c = t259;
    *(uint8_t*)0x7fff001fed8b = t260;
    *(uint8_t*)0x7fff001fed8a = t261;
    *(uint8_t*)0x7fff001fed89 = t262;
    *(uint64_t*)0x7fff001fed88 = v4801;

    // 0x1400f1ea8: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t263;
    *(uint8_t*)0x7fff001fed86 = t264;
    *(uint8_t*)0x7fff001fed85 = t265;
    *(uint8_t*)0x7fff001fed84 = t266;
    *(uint8_t*)0x7fff001fed83 = t267;
    *(uint8_t*)0x7fff001fed82 = t268;
    *(uint8_t*)0x7fff001fed81 = t269;
    *(uint64_t*)0x7fff001fed80 = v4841;

    // 0x1400f1eaf: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x90;
    *(uint8_t*)0x7fff001fedae = 0xdc;
    *(uint8_t*)0x7fff001fedad = 0xdb;
    *(uint8_t*)0x7fff001fedac = 0xf2;
    *(uint8_t*)0x7fff001fedab = 0x2f;
    *(uint8_t*)0x7fff001fedaa = 0xc2;
    *(uint8_t*)0x7fff001feda9 = 0x6a;
    *(uint64_t*)0x7fff001feda8 = v4375;

    // 0x1400f1ed0: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4891;

    // 0x1400f1f26: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t270;
    *(uint8_t*)0x7fff001fed96 = t271;
    *(uint8_t*)0x7fff001fed95 = t272;
    *(uint8_t*)0x7fff001fed94 = t273;
    *(uint8_t*)0x7fff001fed93 = t274;
    *(uint8_t*)0x7fff001fed92 = t275;
    *(uint8_t*)0x7fff001fed91 = t276;
    *(uint64_t*)0x7fff001fed90 = v4995;

    // 0x1400f1f58: movzx ecx, sil
    *(bytes<0>*)<sym> = t277;
    *(bytes<0>*)<sym> = t278;

    // 0x1400f1f5c: and r8d, ecx
    *(bytes<0>*)<sym> = t279;

    // 0x1400f1f5f: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t280;
    *(uint8_t*)0x7fff001fee26 = t281;
    *(uint8_t*)0x7fff001fee25 = t282;
    *(uint8_t*)0x7fff001fee24 = t283;
    *(uint8_t*)0x7fff001fee23 = t284;
    *(uint8_t*)0x7fff001fee22 = t285;
    *(uint8_t*)0x7fff001fee21 = t286;
    *(uint64_t*)0x7fff001fee20 = v5062;

    // 0x1400f1f70: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0xc3;
    *(uint8_t*)0x7fff001fedb6 = 0xbc;
    *(uint8_t*)0x7fff001fedb5 = 0x2e;
    *(uint8_t*)0x7fff001fedb4 = 0x8a;
    *(uint8_t*)0x7fff001fedb3 = 0xad;
    *(uint8_t*)0x7fff001fedb2 = 0x6b;
    *(uint8_t*)0x7fff001fedb1 = 0x98;
    *(uint64_t*)0x7fff001fedb0 = v4908;

    // 0x1400f2053: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5363;

    // 0x1400f2070: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5391;

    // 0x1400f2085: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4166;

    // 0x1400f20b6: mov qword ptr [rcx + r15], r12
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v5461;

    // 0x1400f20d1: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe9483a8eb7df4145;

    // 0x1400f21b3: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t287;
    *(uint8_t*)0x7fff001fee06 = t288;
    *(uint8_t*)0x7fff001fee05 = t289;
    *(uint8_t*)0x7fff001fee04 = t290;
    *(uint8_t*)0x7fff001fee03 = t291;
    *(uint8_t*)0x7fff001fee02 = t292;
    *(uint8_t*)0x7fff001fee01 = t293;
    *(uint64_t*)0x7fff001fee00 = v5768;

    // 0x1400f21ef: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t294;
    *(uint8_t*)0x7fff001fedee = t295;
    *(uint8_t*)0x7fff001feded = t296;
    *(uint8_t*)0x7fff001fedec = t297;
    *(uint8_t*)0x7fff001fedeb = t298;
    *(uint8_t*)0x7fff001fedea = t299;
    *(uint8_t*)0x7fff001fede9 = t300;
    *(uint64_t*)0x7fff001fede8 = v5888;

    // 0x1400f2239: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5882;

    // 0x1400f2240: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t301;
    *(uint8_t*)0x7fff001fede6 = t302;
    *(uint8_t*)0x7fff001fede5 = t303;
    *(uint8_t*)0x7fff001fede4 = t304;
    *(uint8_t*)0x7fff001fede3 = t305;
    *(uint8_t*)0x7fff001fede2 = t306;
    *(uint8_t*)0x7fff001fede1 = t307;
    *(uint64_t*)0x7fff001fede0 = v6009;

    // 0x1400f2272: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t308;
    *(uint8_t*)0x7fff001fedfe = t309;
    *(uint8_t*)0x7fff001fedfd = t310;
    *(uint8_t*)0x7fff001fedfc = t311;
    *(uint8_t*)0x7fff001fedfb = t312;
    *(uint8_t*)0x7fff001fedfa = t313;
    *(uint8_t*)0x7fff001fedf9 = t314;
    *(uint64_t*)0x7fff001fedf8 = v6057;

    // 0x1400f2279: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t315;
    *(uint8_t*)0x7fff001fee1e = t316;
    *(uint8_t*)0x7fff001fee1d = t317;
    *(uint8_t*)0x7fff001fee1c = t318;
    *(uint8_t*)0x7fff001fee1b = t319;
    *(uint8_t*)0x7fff001fee1a = t320;
    *(uint8_t*)0x7fff001fee19 = t321;
    *(uint64_t*)0x7fff001fee18 = v6076;

    // 0x1400f22a1: or ecx, eax
    *(bytes<0>*)<sym> = t322;

    // 0x1400f22a3: cmp r13, r11
    *(bytes<0>*)<sym> = t323;

    // 0x1400f22a6: adc r9d, eax
    *(bytes<0>*)<sym> = t324;

    // 0x1400f22ac: cmp r13, r8
    *(bytes<0>*)<sym> = t325;

    // 0x1400f22af: sbb r9d, ecx
    *(bytes<0>*)<sym> = t326;

    // 0x1400f22da: or r11d, r8d
    *(bytes<0>*)<sym> = t327;

    // 0x1400f22dd: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400f22e0: adc edi, r8d
    *(bytes<0>*)<sym> = t327;

    // 0x1400f22e6: cmp rbx, rdx
    *(bytes<0>*)<sym> = t328;

    // 0x1400f22e9: sbb edi, r11d
    *(bytes<0>*)<sym> = t329;

    // 0x1400f2369: mov qword ptr [r9], rcx
    *(uint8_t*)0x7fff001fee47 = t330;
    *(uint8_t*)0x7fff001fee46 = t331;
    *(uint8_t*)0x7fff001fee45 = t332;
    *(uint8_t*)0x7fff001fee44 = t333;
    *(uint8_t*)0x7fff001fee43 = t334;
    *(uint8_t*)0x7fff001fee42 = t335;
    *(uint8_t*)0x7fff001fee41 = t336;
    *(uint64_t*)0x7fff001fee40 = v6419;

    // 0x1400f2370: mov qword ptr [r9 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t337;
    *(uint8_t*)0x7fff001fee4e = t338;
    *(uint8_t*)0x7fff001fee4d = t339;
    *(uint8_t*)0x7fff001fee4c = t340;
    *(uint8_t*)0x7fff001fee4b = t341;
    *(uint8_t*)0x7fff001fee4a = t342;
    *(uint8_t*)0x7fff001fee49 = t343;
    *(uint64_t*)0x7fff001fee48 = v6432;

    // 0x1400f2378: mov qword ptr [r9 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t344;
    *(uint8_t*)0x7fff001fee76 = t345;
    *(uint8_t*)0x7fff001fee75 = t346;
    *(uint8_t*)0x7fff001fee74 = t347;
    *(uint8_t*)0x7fff001fee73 = t348;
    *(uint8_t*)0x7fff001fee72 = t349;
    *(uint8_t*)0x7fff001fee71 = t350;
    *(uint64_t*)0x7fff001fee70 = v6445;

    // 0x1400f237c: mov qword ptr [r9 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t351;
    *(uint8_t*)0x7fff001fef2e = t352;
    *(uint8_t*)0x7fff001fef2d = t353;
    *(uint8_t*)0x7fff001fef2c = t354;
    *(uint8_t*)0x7fff001fef2b = t355;
    *(uint8_t*)0x7fff001fef2a = t356;
    *(uint8_t*)0x7fff001fef29 = t357;
    *(uint64_t*)0x7fff001fef28 = v6373;

    // 0x1400f238b: movzx eax, cl
    *(bytes<0>*)<sym> = t358;
    *(bytes<0>*)<sym> = t359;

    // 0x1400f23ac: mov qword ptr [r9 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t360;
    *(uint8_t*)0x7fff001fef36 = t361;
    *(uint8_t*)0x7fff001fef35 = t362;
    *(uint8_t*)0x7fff001fef34 = t363;
    *(uint8_t*)0x7fff001fef33 = t364;
    *(uint8_t*)0x7fff001fef32 = t365;
    *(uint8_t*)0x7fff001fef31 = t366;
    *(uint64_t*)0x7fff001fef30 = v6514;

    // 0x1400f23d4: mov qword ptr [r9 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t367;
    *(uint8_t*)0x7fff001fef96 = t368;
    *(uint8_t*)0x7fff001fef95 = t369;
    *(uint8_t*)0x7fff001fef94 = t370;
    *(uint8_t*)0x7fff001fef93 = t371;
    *(uint8_t*)0x7fff001fef92 = t372;
    *(uint8_t*)0x7fff001fef91 = t373;
    *(uint64_t*)0x7fff001fef90 = v6582;

    // 0x1400f240f: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t374;
    *(uint8_t*)0x7fff001fefb6 = t375;
    *(uint8_t*)0x7fff001fefb5 = t376;
    *(uint8_t*)0x7fff001fefb4 = t377;
    *(uint8_t*)0x7fff001fefb3 = t378;
    *(uint8_t*)0x7fff001fefb2 = t379;
    *(uint8_t*)0x7fff001fefb1 = t380;
    *(uint64_t*)0x7fff001fefb0 = v6675;

    // 0x1400f242b: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x96;
    *(uint8_t*)0x7fff001fefde = 0xd0;
    *(uint8_t*)0x7fff001fefdd = 0x72;
    *(uint8_t*)0x7fff001fefdc = 0x34;
    *(uint8_t*)0x7fff001fefdb = 0x85;
    *(uint8_t*)0x7fff001fefda = 0xcf;
    *(uint8_t*)0x7fff001fefd9 = 0x2f;
    *(uint64_t*)0x7fff001fefd8 = v6704;

    // 0x1403911b0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x11;
    *(uint64_t*)0x7fff001fee38 = 0x1403911b5;

    // 0x1403911bd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x11;
    *(uint64_t*)0x7fff001feff8 = 0x1403911c1;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t381;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t381;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t382;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t382;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t383;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t383;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t384;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t384;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t385;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t385;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t386;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t386;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t387;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t387;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t388;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t388;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t389;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t389;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t390;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t390;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t391;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t391;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t392;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t392;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t393;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t393;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t394;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t394;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t395;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t395;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t396;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t396;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t397;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t397;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t398;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t398;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t399;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t399;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t400;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t400;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t401;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t401;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t402;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t402;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t403;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t403;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t404;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t404;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t405;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t405;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t406;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t406;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t407;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t407;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t408;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t408;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t409;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t409;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t410;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t410;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t411;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t411;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t412;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t412;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t413;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t413;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t414;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t414;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t415;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t415;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t416;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t416;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t417;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t417;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t418;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t418;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t419;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t419;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t420;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t420;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t421;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t421;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t422;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t422;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t423;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t423;
```
