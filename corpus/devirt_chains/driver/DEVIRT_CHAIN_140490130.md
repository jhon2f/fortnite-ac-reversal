# Devirtualized pseudocode — chain driver_140490130

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140490130` |
| seed | `0x415e941dd3683309` |
| insns_emulated | `3916` |
| expected_insns | `960` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe19d4d24663fe38a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 905 |
| raw mem_writes | 6922 |
| stmts after lifting | 2123 |
| constant-only writes before fold | 1133 |
| constant-only writes after fold  | 1133 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 594 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.07 |

## Final register state (meta.final_regs)

```
   rax = 0xe19d4d24663fccee
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe19d4d24663fe38c
```

## CSE common sub-expressions

```
    t1 = (v4564 ^ v4562)
    t2 = (v4566 * v4562)
    t3 = (v4577 >> 0x3c)
    t4 = (v4586 >> 0x20)
    t5 = (v4588 >> (zext<64>(extract<7:0>(v4579)) & 0x3f))
    t6 = (v4595 ^ v4573)
    t7 = (v4622 * v4562)
    t8 = (v4635 ^ v4633)
    t9 = (v4637 * v4633)
   t10 = (v4648 >> 0x3c)
   t11 = (v4657 >> 0x20)
   t12 = (v4659 >> (zext<64>(extract<7:0>(v4650)) & 0x3f))
   t13 = (v4666 ^ v4644)
   t14 = (v4673 * v4633)
   t15 = (v4680 ^ v4629)
   t16 = (v4691 ^ v4684)
   t17 = (v4702 ^ v4700)
   t18 = (v4704 * v4700)
   t19 = (v4715 >> 0x3c)
   t20 = (v4724 >> 0x20)
   t21 = (v4726 >> (zext<64>(extract<7:0>(v4717)) & 0x3f))
   t22 = (v4733 ^ v4711)
   t23 = (v4740 * v4700)
   t24 = (v4747 ^ v4629)
   t25 = (v4760 ^ v4758)
   t26 = (v4773 * v4758)
   t27 = (v4784 >> 0x3c)
   t28 = (v4793 >> 0x20)
   t29 = (v4795 >> (zext<64>(extract<7:0>(v4786)) & 0x3f))
   t30 = (v4809 ^ v4751)
   t31 = (v4811 | v4693)
   t32 = (v4802 ^ v4780)
   t33 = (v4825 * v4758)
   t34 = (v4832 ^ v4629)
   t35 = (v4843 ^ v4836)
   t36 = (v4845 | v4818)
   t37 = concat(0x0, ((v4980 == 1) ? 0x1 : 0x0))
   t38 = (v4988 ^ v4986)
   t39 = (v4990 * v4986)
   t40 = (v5001 >> 0x3c)
   t41 = (v5010 >> 0x20)
   t42 = (v5012 >> (zext<64>(extract<7:0>(v5003)) & 0x3f))
   t43 = zext<?>(v5041)
   t44 = (v5019 ^ v4997)
   t45 = (v5060 * v4986)
   t46 = (v5067 ^ v4629)
   t47 = (v5097 - v5089)
   t48 = (v5107 + v5099)
   t49 = (v5109 * v5042)
   t50 = (v5117 + v5089)
   t51 = (v5133 ^ v5129)
   t52 = (v5135 * v5129)
   t53 = (v5146 >> 0x3c)
   t54 = (v5155 >> 0x20)
   t55 = (v5157 >> (zext<64>(extract<7:0>(v5148)) & 0x3f))
   t56 = (v5173 ^ v5171)
   t57 = (v5177 * v5171)
   t58 = (v5188 >> 0x3c)
   t59 = (v5197 >> 0x20)
   t60 = (v5199 >> (zext<64>(extract<7:0>(v5190)) & 0x3f))
   t61 = (v5164 ^ v5142)
   t62 = (v5213 * v5129)
   t63 = (v5206 ^ v5184)
   t64 = (v5224 * v5171)
   t65 = (v5220 ^ v5231)
   t66 = (v5242 ^ v5235)
   t67 = (v5253 ^ v5251)
   t68 = (v5255 * v5251)
   t69 = (v5266 >> 0x3c)
   t70 = (v5275 >> 0x20)
   t71 = (v5277 >> (zext<64>(extract<7:0>(v5268)) & 0x3f))
   t72 = (v5284 ^ v5262)
   t73 = (v5291 * v5251)
   t74 = (v5298 ^ v5231)
   t75 = (v5309 ^ v5302)
   t76 = (v5320 ^ v5318)
   t77 = (v5324 * v5318)
   t78 = (v5335 >> 0x3c)
   t79 = (v5344 >> 0x20)
   t80 = (v5346 >> (zext<64>(extract<7:0>(v5337)) & 0x3f))
   t81 = (v5311 | v5244)
   t82 = (v5353 ^ v5331)
   t83 = (v5367 * v5318)
   t84 = (v5374 ^ v5231)
   t85 = (v5385 ^ v5378)
   t86 = (v5407 - v5121)
   t87 = (v5387 | v5360)
   t88 = concat(0x0, ((v5439 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v5445)
   t90 = (v5468 ^ v5466)
   t91 = (v5470 * v5466)
   t92 = (v5481 >> 0x3c)
   t93 = (v5490 >> 0x20)
   t94 = (v5492 >> (zext<64>(extract<7:0>(v5483)) & 0x3f))
   t95 = (v5499 ^ v5477)
   t96 = (v5506 * v5466)
   t97 = (v5513 ^ v5231)
   t98 = (v5541 - v5121)
   t99 = (v5543 - v5430)
  t100 = (v5601 + v5551)
  t101 = (v5603 * v5453)
  t102 = (v5430 + v5758)
  t103 = (v5771 + v5121)
  t104 = (v5781 - v5773)
  t105 = (v5987 - v5121)
  t106 = (v5989 - v5430)
  t107 = (v5997 - v5758)
  t108 = (v6021 + v6013)
  t109 = (v5773 + v4090)
  t110 = (v6047 + v6039)
  t111 = zext<?>(v6097)
  t112 = zext<?>(v6100)
  t113 = zext<?>(v6110)
  t114 = zext<?>(v6113)
  t115 = zext<?>(v6121)
  t116 = zext<?>(v6130)
  t117 = zext<?>(v6133)
  t118 = zext<?>(v6142)
  t119 = zext<?>(v6151)
  t120 = (v6159 >> 0x1d)
  t121 = zext<?>(v6168)
  t122 = zext<?>(v6171)
  t123 = (v6186 >> 0x1c)
  t124 = zext<?>(v6195)
  t125 = zext<?>(v6214)
  t126 = zext<?>(v6223)
  t127 = zext<?>(v6239)
  t128 = zext<?>(v6250)
  t129 = zext<?>(v6259)
  t130 = zext<?>(v6268)
  t131 = zext<?>(v6277)
  t132 = zext<?>(v6286)
  t133 = concat(0x0, ((v6307 == 0) ? 0x1 : 0x0))
  t134 = concat(0x0, (((~(v6320) & ~(v6324)) == 1) ? 0x1 : 0x0))
  t135 = concat(0x0, (((~(v6337) & ~(v6341)) == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v6345)
  t137 = zext<?>(v6348)
  t138 = zext<?>(v6359)
  t139 = zext<?>(v6370)
  t140 = zext<?>(v6389)
  t141 = zext<?>(v6397)
  t142 = zext<?>(v6408)
  t143 = zext<?>(v6416)
  t144 = zext<?>(v6427)
  t145 = zext<?>(v6435)
  t146 = zext<?>(v6444)
  t147 = zext<?>(v6455)
  t148 = (v6445 << 0x1d)
  t149 = (v6463 | v6152)
  t150 = concat(0x1f, ((v6479 == 1) ? 0x1 : 0x0))
  t151 = concat(extract<63:8>(v6409), ((v6493 == 1) ? 0x1 : 0x0))
  t152 = concat(0x0, (((v6307 == 0) ? 0x1 : 0x0) & ((v6493 == 1) ? 0x1 : 0x0)))
  t153 = concat(0x0, ((((v6307 == 0) ? 0x1 : 0x0) & ((v6493 == 1) ? 0x1 : 0x0)) | ((v6479 == 1) ? 0x1 : 0x0)))
  t154 = concat(extract<63:8>(v6456), (((~(v6513) & ~(v6517)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v6521)
  t156 = zext<?>(v6530)
  t157 = concat(extract<63:8>(v6531), ((v6544 == 1) ? 0x1 : 0x0))
  t158 = concat(0x0, ((((~(v6320) & ~(v6324)) == 1) ? 0x1 : 0x0) & ((v6544 == 1) ? 0x1 : 0x0)))
  t159 = concat(0x0, (((((~(v6320) & ~(v6324)) == 1) ? 0x1 : 0x0) & ((v6544 == 1) ? 0x1 : 0x0)) | (((~(v6513) & ~(v6517)) == 1) ? 0x1 : 0x0)))
  t160 = concat(0x0, (((((v6307 == 0) ? 0x1 : 0x0) & ((v6493 == 1) ? 0x1 : 0x0)) | ((v6479 == 1) ? 0x1 : 0x0)) - (((((~(v6320) & ~(v6324)) == 1) ? 0x1 : 0x0) & ((v6544 == 1) ? 0x1 : 0x0)) | (((~(v6513) & ~(v6517)) == 1) ? 0x1 : 0x0))))
  t161 = zext<?>(v6571)
  t162 = (v6572 << 0x3a)
  t163 = (v6470 & v6581)
  t164 = (v6583 | v6574)
  t165 = (v6597 | v5042)
  t166 = (v6599 | v3281)
  t167 = (v6624 - v6590)
  t168 = (v6617 * v6626)
  t169 = (v6638 - v6590)
  t170 = (v6590 + v6634)
  t171 = (v6640 - v6634)
  t172 = (v6626 - v6634)
  t173 = (v6648 + v6672)
  t174 = (v6664 - v6672)
  t175 = (v6684 * v6705)
  t176 = (v6712 + v6676)
  t177 = (v6774 * v6757)
  t178 = (v6786 - v6782)
  t179 = (v6806 + v6772)
  t180 = -(v6822)
  t181 = -(v6852)
  t182 = (v6360 << 0x1d)
  t183 = (v6874 | v6152)
  t184 = zext<?>(v6890)
  t185 = zext<?>(v6899)
  t186 = -(v6913)
  t187 = (v6952 >> 0x3a)
  t188 = (v6913 >> 0x39)
  t189 = concat(extract<63:8>(v6961), (extract<7:0>(v6961) & 0xd))
  t190 = zext<?>(v6979)
  t191 = concat(extract<63:8>(v6961), ((v6985 == 1) ? 0x1 : 0x0))
  t192 = concat(0x0, ((((~(v6337) & ~(v6341)) == 1) ? 0x1 : 0x0) & ((v6985 == 1) ? 0x1 : 0x0)))
  t193 = concat(extract<63:8>(v6961), (((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0))
  t194 = concat(extract<63:8>(v6961), ((((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0) | ((((~(v6337) & ~(v6341)) == 1) ? 0x1 : 0x0) & ((v6985 == 1) ? 0x1 : 0x0))))
  t195 = concat(extract<63:8>(v6961), (((((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0) | ((((~(v6337) & ~(v6341)) == 1) ? 0x1 : 0x0) & ((v6985 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6961) & 0xd)))
  t196 = concat(extract<63:8>(v6954), (extract<7:0>(v6954) + zext<?>(v7023)))
  t197 = (v6881 & v7113)
  t198 = concat(extract<63:8>(v6954), ((extract<7:0>(v6954) + zext<?>(v7023)) - (((((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0) | ((((~(v6337) & ~(v6341)) == 1) ? 0x1 : 0x0) & ((v6985 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6961) & 0xd))))
  t199 = concat(extract<63:8>(v6954), (((extract<7:0>(v6954) + zext<?>(v7023)) - (((((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0) | ((((~(v6337) & ~(v6341)) == 1) ? 0x1 : 0x0) & ((v6985 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6961) & 0xd))) + 0x6))
  t200 = zext<?>(v7139)
  t201 = (v7140 << 0x3a)
  t202 = (v7115 | v7142)
  t203 = (v7149 >> 0x12)
  t204 = (v7165 | v7172)
  t205 = (v7174 | v7181)
  t206 = (v7183 | v7190)
  t207 = (v7210 - v7156)
  t208 = (v7212 * v7208)
  t209 = (v7220 + v7156)
  t210 = (v7270 * v7181)
  t211 = (v7256 + v7278)
  t212 = (v7292 - v7284)
  t213 = (v7302 + v7294)
  t214 = (v7304 * v7172)
  t215 = (v7316 - v7278)
  t216 = (v7324 - v7312)
  t217 = (v7340 + v7332)
  t218 = (v7278 + v7258)
  t219 = (v7350 + v7312)
  t220 = (v7366 + v7358)
  t221 = (v7399 + v5071)
  t222 = (v7401 * v5042)
  t223 = (v7434 - v7409)
  t224 = (v7450 + v7442)
  t225 = (v7409 + v7462)
  t226 = (v7476 + v7484)
  t227 = (v7486 + 0x5d9ed)
  t228 = (v7562 * v7282)
  t229 = (v7556 - v7570)
  t230 = (v7582 + v7574)
  t231 = (v7574 - v7592)
  t232 = (v7596 + v7602)
  t233 = (v7610 * v7172)
  t234 = (v7602 - v7618)
  t235 = (v7630 + v7622)
  t236 = (v7644 + v7570)
  t237 = (v7652 + v7592)
  t238 = (v7660 + v7618)
  t239 = (v7684 + v7676)
  t240 = (v7686 + v6074)
  t241 = extract<63:56>(v2048)
  t242 = extract<55:48>(v2048)
  t243 = extract<47:40>(v2048)
  t244 = extract<39:32>(v2048)
  t245 = extract<31:24>(v2048)
  t246 = extract<23:16>(v2048)
  t247 = extract<15:8>(v2048)
  t248 = extract<63:56>(v2050)
  t249 = extract<55:48>(v2050)
  t250 = extract<47:40>(v2050)
  t251 = extract<39:32>(v2050)
  t252 = extract<31:24>(v2050)
  t253 = extract<23:16>(v2050)
  t254 = extract<15:8>(v2050)
  t255 = extract<63:56>(v2054)
  t256 = extract<55:48>(v2054)
  t257 = extract<47:40>(v2054)
  t258 = extract<39:32>(v2054)
  t259 = extract<31:24>(v2054)
  t260 = extract<23:16>(v2054)
  t261 = extract<15:8>(v2054)
  t262 = extract<63:56>(v2058)
  t263 = extract<55:48>(v2058)
  t264 = extract<47:40>(v2058)
  t265 = extract<39:32>(v2058)
  t266 = extract<31:24>(v2058)
  t267 = extract<23:16>(v2058)
  t268 = extract<15:8>(v2058)
  t269 = extract<63:56>(v2056)
  t270 = extract<55:48>(v2056)
  t271 = extract<47:40>(v2056)
  t272 = extract<39:32>(v2056)
  t273 = extract<31:24>(v2056)
  t274 = extract<23:16>(v2056)
  t275 = extract<15:8>(v2056)
  t276 = extract<63:56>(v2051)
  t277 = extract<55:48>(v2051)
  t278 = extract<47:40>(v2051)
  t279 = extract<39:32>(v2051)
  t280 = extract<31:24>(v2051)
  t281 = extract<23:16>(v2051)
  t282 = extract<15:8>(v2051)
  t283 = extract<63:56>(v2053)
  t284 = extract<55:48>(v2053)
  t285 = extract<47:40>(v2053)
  t286 = extract<39:32>(v2053)
  t287 = extract<31:24>(v2053)
  t288 = extract<23:16>(v2053)
  t289 = extract<15:8>(v2053)
  t290 = extract<63:56>(v2055)
  t291 = extract<55:48>(v2055)
  t292 = extract<47:40>(v2055)
  t293 = extract<39:32>(v2055)
  t294 = extract<31:24>(v2055)
  t295 = extract<23:16>(v2055)
  t296 = extract<15:8>(v2055)
  t297 = extract<63:56>(v2057)
  t298 = extract<55:48>(v2057)
  t299 = extract<47:40>(v2057)
  t300 = extract<39:32>(v2057)
  t301 = extract<31:24>(v2057)
  t302 = extract<23:16>(v2057)
  t303 = extract<15:8>(v2057)
  t304 = extract<63:56>(v2403)
  t305 = extract<55:48>(v2403)
  t306 = extract<47:40>(v2403)
  t307 = extract<39:32>(v2403)
  t308 = extract<31:24>(v2403)
  t309 = extract<23:16>(v2403)
  t310 = extract<15:8>(v2403)
  t311 = extract<63:56>(v2059)
  t312 = extract<55:48>(v2059)
  t313 = extract<47:40>(v2059)
  t314 = extract<39:32>(v2059)
  t315 = extract<31:24>(v2059)
  t316 = extract<23:16>(v2059)
  t317 = extract<15:8>(v2059)
  t318 = extract<63:56>(v2049)
  t319 = extract<55:48>(v2049)
  t320 = extract<47:40>(v2049)
  t321 = extract<39:32>(v2049)
  t322 = extract<31:24>(v2049)
  t323 = extract<23:16>(v2049)
  t324 = extract<15:8>(v2049)
  t325 = extract<63:56>(v4105)
  t326 = extract<55:48>(v4105)
  t327 = extract<47:40>(v4105)
  t328 = extract<39:32>(v4105)
  t329 = extract<31:24>(v4105)
  t330 = extract<23:16>(v4105)
  t331 = extract<15:8>(v4105)
  t332 = extract<63:56>(v4118)
  t333 = extract<55:48>(v4118)
  t334 = extract<47:40>(v4118)
  t335 = extract<39:32>(v4118)
  t336 = extract<31:24>(v4118)
  t337 = extract<23:16>(v4118)
  t338 = extract<15:8>(v4118)
  t339 = extract<63:56>(v4131)
  t340 = extract<55:48>(v4131)
  t341 = extract<47:40>(v4131)
  t342 = extract<39:32>(v4131)
  t343 = extract<31:24>(v4131)
  t344 = extract<23:16>(v4131)
  t345 = extract<15:8>(v4131)
  t346 = extract<63:56>(v4144)
  t347 = extract<55:48>(v4144)
  t348 = extract<47:40>(v4144)
  t349 = extract<39:32>(v4144)
  t350 = extract<31:24>(v4144)
  t351 = extract<23:16>(v4144)
  t352 = extract<15:8>(v4144)
  t353 = extract<63:56>(v4157)
  t354 = extract<55:48>(v4157)
  t355 = extract<47:40>(v4157)
  t356 = extract<39:32>(v4157)
  t357 = extract<31:24>(v4157)
  t358 = extract<23:16>(v4157)
  t359 = extract<15:8>(v4157)
  t360 = extract<63:56>(v4103)
  t361 = extract<55:48>(v4103)
  t362 = extract<47:40>(v4103)
  t363 = extract<39:32>(v4103)
  t364 = extract<31:24>(v4103)
  t365 = extract<23:16>(v4103)
  t366 = extract<15:8>(v4103)
  t367 = (extract<31:0>(v4984) & 0x1)
  t368 = extract<63:56>(v5042)
  t369 = extract<55:48>(v5042)
  t370 = extract<47:40>(v5042)
  t371 = extract<39:32>(v5042)
  t372 = extract<31:24>(v5041)
  t373 = extract<23:16>(v5041)
  t374 = extract<15:8>(v5041)
  t375 = extract<63:56>(v5071)
  t376 = extract<55:48>(v5071)
  t377 = extract<47:40>(v5071)
  t378 = extract<39:32>(v5071)
  t379 = extract<31:24>(v5071)
  t380 = extract<23:16>(v5071)
  t381 = extract<15:8>(v5071)
  t382 = (extract<31:0>(v5443) & 0x1)
  t383 = extract<63:56>(v5446)
  t384 = extract<55:48>(v5446)
  t385 = extract<47:40>(v5446)
  t386 = extract<39:32>(v5446)
  t387 = extract<31:24>(v5445)
  t388 = extract<23:16>(v5445)
  t389 = extract<15:8>(v5445)
  t390 = extract<63:56>(v5517)
  t391 = extract<55:48>(v5517)
  t392 = extract<47:40>(v5517)
  t393 = extract<39:32>(v5517)
  t394 = extract<31:24>(v5517)
  t395 = extract<23:16>(v5517)
  t396 = extract<15:8>(v5517)
  t397 = extract<63:56>(v6074)
  t398 = extract<55:48>(v6074)
  t399 = extract<47:40>(v6074)
  t400 = extract<39:32>(v6074)
  t401 = extract<31:24>(v6074)
  t402 = extract<23:16>(v6074)
  t403 = extract<15:8>(v6074)
  t404 = extract<31:0>(v6095)
  t405 = (v6097 & 0x1fffffff)
  t406 = (v6110 & 0x78af3ea)
  t407 = (v6113 + v6113)
  t408 = (v6130 - v6121)
  t409 = (v6133 + 0x78af3ea)
  t410 = (v6142 & 0x1fffffff)
  t411 = extract<31:0>(v6161)
  t412 = (v6168 & 0x1fffffff)
  t413 = extract<31:24>(v6171)
  t414 = extract<23:16>(v6171)
  t415 = extract<15:8>(v6171)
  t416 = extract<7:0>(v6171)
  t417 = (extract<31:0>(v6188) & 0xff89b8)
  t418 = extract<63:56>(v6196)
  t419 = extract<55:48>(v6196)
  t420 = extract<47:40>(v6196)
  t421 = extract<39:32>(v6196)
  t422 = extract<31:24>(v6195)
  t423 = extract<23:16>(v6195)
  t424 = extract<15:8>(v6195)
  t425 = (0x78af3ea + extract<31:0>(v6095))
  t426 = (v6214 & 0x1fffffff)
  t427 = (v6223 - v6100)
  t428 = (extract<31:0>(v6161) + zext<?>(v6233))
  t429 = (v6239 - v6195)
  t430 = -(v6121)
  t431 = (v6259 + extract<31:0>(v6095))
  t432 = (v6268 + 0x78af3e9)
  t433 = (v6277 & 0x1fffffff)
  t434 = (v6286 - 0x1fffffff)
  t435 = (v6151 - v6286)
  t436 = (v6151 - v6223)
  t437 = extract<31:0>((v6309 + v6251))
  t438 = (v6250 - extract<31:0>(v6343))
  t439 = (v6348 + 0x107fc4dc)
  t440 = (v6359 & 0x1fffffff)
  t441 = extract<31:24>(v6370)
  t442 = extract<23:16>(v6370)
  t443 = extract<15:8>(v6370)
  t444 = extract<7:0>(v6370)
  t445 = (v6359 | 0x1fff)
  t446 = (v6345 - extract<31:0>(v6343))
  t447 = (v6397 & 0x1fffffff)
  t448 = (v6397 + 0x107fe4db)
  t449 = (v6416 & 0x1fffffff)
  t450 = (v6416 - extract<31:0>(v6326))
  t451 = (v6435 - v6389)
  t452 = (v6444 & 0x1fffffff)
  t453 = (v6427 - 0x1fff)
  t454 = (v6408 - 0xf803b24)
  t455 = (v6455 - v6427)
  t456 = (v6389 + extract<31:0>(v6326))
  t457 = -(v6521)
  t458 = (v6530 & 0x1fffffff)
  t459 = (((((v6307 == 0) ? 0x1 : 0x0) & ((v6493 == 1) ? 0x1 : 0x0)) | ((v6479 == 1) ? 0x1 : 0x0)) - (((((~(v6320) & ~(v6324)) == 1) ? 0x1 : 0x0) & ((v6544 == 1) ? 0x1 : 0x0)) | (((~(v6513) & ~(v6517)) == 1) ? 0x1 : 0x0)))
  t460 = zext<?>(v6570)
  t461 = extract<63:56>(v6599)
  t462 = extract<55:48>(v6599)
  t463 = extract<47:40>(v6599)
  t464 = extract<39:32>(v6599)
  t465 = extract<31:24>(v6599)
  t466 = extract<23:16>(v6599)
  t467 = extract<15:8>(v6599)
  t468 = extract<63:56>(v6716)
  t469 = extract<55:48>(v6716)
  t470 = extract<47:40>(v6716)
  t471 = extract<39:32>(v6716)
  t472 = extract<31:24>(v6716)
  t473 = extract<23:16>(v6716)
  t474 = extract<15:8>(v6716)
  t475 = (v6239 + 0x107fc4dc)
  t476 = (v6890 & 0x1fffffff)
  t477 = (v6195 | extract<31:0>(v6343))
  t478 = (v6370 - v6899)
  t479 = (v6899 - v6171)
  t480 = extract<63:56>(v7035)
  t481 = extract<55:48>(v7035)
  t482 = extract<47:40>(v7035)
  t483 = extract<39:32>(v7035)
  t484 = extract<31:24>(v7035)
  t485 = extract<23:16>(v7035)
  t486 = extract<15:8>(v7035)
  t487 = extract<63:56>(v7048)
  t488 = extract<55:48>(v7048)
  t489 = extract<47:40>(v7048)
  t490 = extract<39:32>(v7048)
  t491 = extract<31:24>(v7048)
  t492 = extract<23:16>(v7048)
  t493 = extract<15:8>(v7048)
  t494 = extract<63:56>(v6927)
  t495 = extract<55:48>(v6927)
  t496 = extract<47:40>(v6927)
  t497 = extract<39:32>(v6927)
  t498 = extract<31:24>(v6927)
  t499 = extract<23:16>(v6927)
  t500 = extract<15:8>(v6927)
  t501 = extract<63:56>(v6814)
  t502 = extract<55:48>(v6814)
  t503 = extract<47:40>(v6814)
  t504 = extract<39:32>(v6814)
  t505 = extract<31:24>(v6814)
  t506 = extract<23:16>(v6814)
  t507 = extract<15:8>(v6814)
  t508 = extract<63:56>(v6838)
  t509 = extract<55:48>(v6838)
  t510 = extract<47:40>(v6838)
  t511 = extract<39:32>(v6838)
  t512 = extract<31:24>(v6838)
  t513 = extract<23:16>(v6838)
  t514 = extract<15:8>(v6838)
  t515 = extract<63:56>(v6866)
  t516 = extract<55:48>(v6866)
  t517 = extract<47:40>(v6866)
  t518 = extract<39:32>(v6866)
  t519 = extract<31:24>(v6866)
  t520 = extract<23:16>(v6866)
  t521 = extract<15:8>(v6866)
  t522 = (((extract<7:0>(v6954) + zext<?>(v7023)) - (((((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0) | ((((~(v6337) & ~(v6341)) == 1) ? 0x1 : 0x0) & ((v6985 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6961) & 0xd))) + 0x6)
  t523 = zext<?>(v7138)
  t524 = extract<63:56>(v7224)
  t525 = extract<55:48>(v7224)
  t526 = extract<47:40>(v7224)
  t527 = extract<39:32>(v7224)
  t528 = extract<31:24>(v7224)
  t529 = extract<23:16>(v7224)
  t530 = extract<15:8>(v7224)
  t531 = extract<63:56>(v7380)
  t532 = extract<55:48>(v7380)
  t533 = extract<47:40>(v7380)
  t534 = extract<39:32>(v7380)
  t535 = extract<31:24>(v7380)
  t536 = extract<23:16>(v7380)
  t537 = extract<15:8>(v7380)
  t538 = extract<63:56>(v7494)
  t539 = extract<55:48>(v7494)
  t540 = extract<47:40>(v7494)
  t541 = extract<39:32>(v7494)
  t542 = extract<31:24>(v7494)
  t543 = extract<23:16>(v7494)
  t544 = extract<15:8>(v7494)
  t545 = extract<7:0>(v7760)
  t546 = (0x2 * extract<7:0>(v7760))
  t547 = (0x3 * extract<7:0>(v7760))
  t548 = (0x4 * extract<7:0>(v7760))
  t549 = (0x5 * extract<7:0>(v7760))
  t550 = (0x6 * extract<7:0>(v7760))
  t551 = (0x7 * extract<7:0>(v7760))
  t552 = (0x8 * extract<7:0>(v7760))
  t553 = (0x9 * extract<7:0>(v7760))
  t554 = (0xa * extract<7:0>(v7760))
  t555 = (0xb * extract<7:0>(v7760))
  t556 = (0xc * extract<7:0>(v7760))
  t557 = (0xd * extract<7:0>(v7760))
  t558 = (0xe * extract<7:0>(v7760))
  t559 = (0xf * extract<7:0>(v7760))
  t560 = (0x10 * extract<7:0>(v7760))
  t561 = (0x11 * extract<7:0>(v7760))
  t562 = (0x12 * extract<7:0>(v7760))
  t563 = (0x13 * extract<7:0>(v7760))
  t564 = (0x14 * extract<7:0>(v7760))
  t565 = (0x15 * extract<7:0>(v7760))
  t566 = (0x16 * extract<7:0>(v7760))
  t567 = (0x17 * extract<7:0>(v7760))
  t568 = (0x18 * extract<7:0>(v7760))
  t569 = (0x19 * extract<7:0>(v7760))
  t570 = (0x1a * extract<7:0>(v7760))
  t571 = (0x1b * extract<7:0>(v7760))
  t572 = (0x1c * extract<7:0>(v7760))
  t573 = (0x1d * extract<7:0>(v7760))
  t574 = (0x1e * extract<7:0>(v7760))
  t575 = (0x1f * extract<7:0>(v7760))
  t576 = (0x20 * extract<7:0>(v7760))
  t577 = (0x21 * extract<7:0>(v7760))
  t578 = (0x22 * extract<7:0>(v7760))
  t579 = (0x23 * extract<7:0>(v7760))
  t580 = (0x24 * extract<7:0>(v7760))
  t581 = (0x25 * extract<7:0>(v7760))
  t582 = (0x26 * extract<7:0>(v7760))
  t583 = (0x27 * extract<7:0>(v7760))
  t584 = (0x28 * extract<7:0>(v7760))
  t585 = (0x29 * extract<7:0>(v7760))
  t586 = (0x2a * extract<7:0>(v7760))
  t587 = (0x2b * extract<7:0>(v7760))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421a446c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140204436: mov rbp, rsp
    rbp = v2770;

    // 0x140204440: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140204448: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x140204450: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14020447e: mov rsi, rcx
    rsi = v2835;

    // 0x140204485: mov rax, rcx
    rax = v2839;

    // 0x140204488: mov r14, rcx
    r14 = v2839;

    // 0x14020449e: imul rcx, rsi
    rcx = v2863;

    // 0x1402044a2: mov r15, rsi
    r15 = v2837;

    // 0x1402044c4: mov rsi, rbx
    rsi = v2794;

    // 0x1402044c7: xor rsi, rax
    rsi = v2926;

    // 0x1402044ce: mov rcx, rsi
    rcx = v2937;

    // 0x1402044d5: mov rdx, rsi
    rdx = v2937;

    // 0x1402044ec: mov rdi, rbx
    rdi = v2794;

    // 0x1402044ef: xor rdi, rsi
    rdi = v2973;

    // 0x1402044f6: mov rcx, rdi
    rcx = v2984;

    // 0x1402044fd: mov r9, rdi
    r9 = v2984;

    // 0x14020452c: mov rsi, rbx
    rsi = v2794;

    // 0x14020452f: xor rsi, rdx
    rsi = v3044;

    // 0x140204536: mov rcx, rsi
    rcx = v3055;

    // 0x14020453d: mov rdi, rsi
    rdi = v3055;

    // 0x140204544: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x14020454c: shr rdi, cl
    rdi = v3070;

    // 0x140204563: mov r12, r9
    r12 = v3024;

    // 0x1402045a4: or rcx, rax
    rcx = v3037;

    // 0x1402045b5: mov rdi, rbx
    rdi = v2794;

    // 0x1402045b8: xor rdi, rax
    rdi = v3209;

    // 0x1402045bf: mov rcx, rdi
    rcx = v3220;

    // 0x1402045c6: mov r8, rdi
    r8 = v3220;

    // 0x1402045f5: imul r9, rax
    r9 = v3185;

    // 0x1402045fd: mov rax, r14
    rax = v2843;

    // 0x140204606: imul rax, r15
    rax = v3315;

    // 0x14020462e: mov rdi, rsi
    rdi = v3358;

    // 0x140204655: imul rdx, rdi
    rdx = v3400;

    // 0x1402046a7: add r13, rcx
    r13 = v3520;

    // 0x1402046b3: mov r15, rbx
    r15 = v2794;

    // 0x1402046b9: mov rsi, rbx
    rsi = v2794;

    // 0x1402046bc: mov rcx, rbx
    rcx = v2794;

    // 0x1402046d4: mov rax, r14
    rax = v3591;

    // 0x1402046e2: mov rdi, r12
    rdi = v3604;

    // 0x1402046f4: add rdi, rdx
    rdi = v3617;

    // 0x1402046f7: mov r8, rdi
    r8 = v3632;

    // 0x1402046fa: add rdi, rax
    rdi = v3597;

    // 0x14020470e: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3093;

    // 0x140204755: mov r11, rax
    r11 = v3700;

    // 0x140204763: mov r15, rcx
    r15 = v3564;

    // 0x140204813: mov r8, qword ptr [rbp - 0x98]
    r8 = v2673;

    // 0x14020481a: mov r9, qword ptr [r8]
    r9 = v2710;

    // 0x140204824: mov rbx, qword ptr [r8 + 8]
    rbx = v2048;

    // 0x140204828: mov r9, qword ptr [r8 + 0x50]
    r9 = v2054;

    // 0x140204830: mov r9, qword ptr [r8 + 0x88]
    r9 = v2058;

    // 0x14020483e: mov r9, qword ptr [r8 + 0x150]
    r9 = v2403;

    // 0x14020484c: mov r9, qword ptr [r8 + 0x158]
    r9 = v2059;

    // 0x14020485a: mov r9, qword ptr [r8 + 0x170]
    r9 = v2049;

    // 0x140204872: mov r14, qword ptr [rbp - 0x90]
    r14 = v2794;

    // 0x140204879: mov r9, qword ptr [rbp - 0x10]
    r9 = v2907;

    // 0x1402048a8: mov rdx, rcx
    rdx = v4251;

    // 0x1402048bc: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3672;

    // 0x1402048cd: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2796;

    // 0x1402048da: imul rax, qword ptr [rbp - 0x18]
    rax = v4302;

    // 0x1402048ef: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3652;

    // 0x14020490a: mov r11, qword ptr [rbp - 0x50]
    r11 = v3429;

    // 0x140204912: add r15, rdx
    r15 = v4352;

    // 0x14020491f: mov rcx, rsi
    rcx = v4285;

    // 0x140204925: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3077;

    // 0x14020497e: mov r12, rdx
    r12 = v4472;

    // 0x14020499b: mov rsi, r14
    rsi = v4172;

    // 0x14020499e: xor rsi, rdx
    rsi = v4499;

    // 0x1402049a5: mov rcx, rsi
    rcx = v4510;

    // 0x1402049ac: mov rdi, rsi
    rdi = v4510;

    // 0x1402049c3: mov r13, rcx
    r13 = v4541;

    // 0x1402049d7: mov rsi, rbx
    rsi = v4103;

    // 0x1402049da: xor rsi, rax
    rsi = t1;

    // 0x1402049dd: imul rsi, rax
    rsi = t2;

    // 0x1402049e1: mov rcx, rsi
    rcx = v4573;

    // 0x1402049e4: shr rcx, 0x3c
    rcx = t3;

    // 0x1402049e8: mov rdx, rsi
    rdx = v4573;

    // 0x1402049eb: shr rdx, 0x20
    rdx = t4;

    // 0x1402049ef: shr rdx, cl
    rdx = t5;

    // 0x1402049f6: mov r14, rdi
    r14 = v4602;

    // 0x1402049fd: xor rdx, rsi
    rdx = t6;

    // 0x140204a00: imul rdx, rax
    rdx = t7;

    // 0x140204a0e: mov rsi, rbx
    rsi = v4103;

    // 0x140204a11: xor rsi, rax
    rsi = t8;

    // 0x140204a14: imul rsi, rax
    rsi = t9;

    // 0x140204a18: mov rcx, rsi
    rcx = v4644;

    // 0x140204a1b: shr rcx, 0x3c
    rcx = t10;

    // 0x140204a1f: mov rdi, rsi
    rdi = v4644;

    // 0x140204a22: shr rdi, 0x20
    rdi = t11;

    // 0x140204a26: shr rdi, cl
    rdi = t12;

    // 0x140204a29: xor rdi, rsi
    rdi = t13;

    // 0x140204a2c: imul rdi, rax
    rdi = t14;

    // 0x140204a30: xor rdi, rdx
    rdi = t15;

    // 0x140204a3d: xor rax, rdi
    rax = t16;

    // 0x140204a4a: mov r8, rbx
    r8 = v4103;

    // 0x140204a4d: xor r8, rdi
    r8 = t17;

    // 0x140204a50: imul r8, rdi
    r8 = t18;

    // 0x140204a54: mov rcx, r8
    rcx = v4711;

    // 0x140204a57: shr rcx, 0x3c
    rcx = t19;

    // 0x140204a5b: mov rsi, r8
    rsi = v4711;

    // 0x140204a5e: shr rsi, 0x20
    rsi = t20;

    // 0x140204a62: shr rsi, cl
    rsi = t21;

    // 0x140204a65: xor rsi, r8
    rsi = t22;

    // 0x140204a68: imul rsi, rdi
    rsi = t23;

    // 0x140204a6c: xor rsi, rdx
    rsi = t24;

    // 0x140204a79: mov r8, rbx
    r8 = v4103;

    // 0x140204a80: xor r8, rdi
    r8 = t25;

    // 0x140204a83: imul r8, rdi
    r8 = t26;

    // 0x140204a87: mov rcx, r8
    rcx = v4780;

    // 0x140204a8a: shr rcx, 0x3c
    rcx = t27;

    // 0x140204a8e: mov r10, r8
    r10 = v4780;

    // 0x140204a91: shr r10, 0x20
    r10 = t28;

    // 0x140204a95: shr r10, cl
    r10 = t29;

    // 0x140204aa2: xor rcx, rsi
    rcx = t30;

    // 0x140204aa5: or rcx, rax
    rcx = t31;

    // 0x140204aa8: xor r10, r8
    r10 = t32;

    // 0x140204aab: imul r10, rdi
    r10 = t33;

    // 0x140204aaf: xor r10, rdx
    r10 = t34;

    // 0x140204abc: xor rdi, r10
    rdi = t35;

    // 0x140204abf: mov rax, qword ptr [rbp - 0x10]
    rax = v4407;

    // 0x140204af9: imul rax, qword ptr [rbp - 0x68]
    rax = v4916;

    // 0x140204afe: mov r14, qword ptr [rbp - 0x30]
    r14 = v2837;

    // 0x140204b05: mov r12, qword ptr [rbp - 0x48]
    r12 = v2796;

    // 0x140204b21: imul rsi, r8
    rsi = v4943;

    // 0x140204b28: or rdi, rcx
    rdi = t36;

    // 0x140204b2b: sete r8b
    r8 = t37;

    // 0x140204b2f: mov r9, r8
    r9 = v4982;

    // 0x140204b3c: mov r8, rbx
    r8 = v4103;

    // 0x140204b3f: xor r8, rdi
    r8 = t38;

    // 0x140204b42: imul r8, rdi
    r8 = t39;

    // 0x140204b46: mov rcx, r8
    rcx = v4997;

    // 0x140204b49: shr rcx, 0x3c
    rcx = t40;

    // 0x140204b4d: mov r10, r8
    r10 = v4997;

    // 0x140204b50: shr r10, 0x20
    r10 = t41;

    // 0x140204b54: shr r10, cl
    r10 = t42;

    // 0x140204b61: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3532;

    // 0x140204b69: and r9d, r14d
    r9 = t43;

    // 0x140204b70: xor r10, r8
    r10 = t44;

    // 0x140204b73: imul r10, rdi
    r10 = t45;

    // 0x140204b77: xor r10, rdx
    r10 = t46;

    // 0x140204b81: mov rcx, r10
    rcx = v5071;

    // 0x140204b84: sub rcx, rsi
    rcx = t47;

    // 0x140204b91: add rax, rcx
    rax = t48;

    // 0x140204b94: imul rax, r9
    rax = t49;

    // 0x140204b98: add rax, rsi
    rax = t50;

    // 0x140204ba5: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4105;

    // 0x140204ba9: mov r8, rsi
    r8 = v5131;

    // 0x140204bac: xor r8, rdx
    r8 = t51;

    // 0x140204baf: imul r8, rdx
    r8 = t52;

    // 0x140204bb3: mov rcx, r8
    rcx = v5142;

    // 0x140204bb6: shr rcx, 0x3c
    rcx = t53;

    // 0x140204bba: mov rdi, r8
    rdi = v5142;

    // 0x140204bbd: shr rdi, 0x20
    rdi = t54;

    // 0x140204bc1: shr rdi, cl
    rdi = t55;

    // 0x140204bce: mov rbx, rsi
    rbx = v5131;

    // 0x140204bd1: mov r9, rsi
    r9 = v5131;

    // 0x140204bd4: xor rbx, r10
    rbx = t56;

    // 0x140204bd7: imul rbx, r10
    rbx = t57;

    // 0x140204bdb: mov rcx, rbx
    rcx = v5184;

    // 0x140204bde: shr rcx, 0x3c
    rcx = t58;

    // 0x140204be2: mov rsi, rbx
    rsi = v5184;

    // 0x140204be5: shr rsi, 0x20
    rsi = t59;

    // 0x140204be9: shr rsi, cl
    rsi = t60;

    // 0x140204bec: xor rdi, r8
    rdi = t61;

    // 0x140204bef: imul rdi, rdx
    rdi = t62;

    // 0x140204bf3: xor rsi, rbx
    rsi = t63;

    // 0x140204bf6: imul rsi, r10
    rsi = t64;

    // 0x140204bfa: xor rdi, rsi
    rdi = t65;

    // 0x140204c07: xor rdx, rdi
    rdx = t66;

    // 0x140204c14: mov r8, r9
    r8 = v5175;

    // 0x140204c17: xor r8, rdi
    r8 = t67;

    // 0x140204c1a: imul r8, rdi
    r8 = t68;

    // 0x140204c1e: mov rcx, r8
    rcx = v5262;

    // 0x140204c21: shr rcx, 0x3c
    rcx = t69;

    // 0x140204c25: mov r10, r8
    r10 = v5262;

    // 0x140204c28: shr r10, 0x20
    r10 = t70;

    // 0x140204c2c: shr r10, cl
    r10 = t71;

    // 0x140204c2f: xor r10, r8
    r10 = t72;

    // 0x140204c32: imul r10, rdi
    r10 = t73;

    // 0x140204c36: xor r10, rsi
    r10 = t74;

    // 0x140204c43: xor rdi, r10
    rdi = t75;

    // 0x140204c50: mov r10, r9
    r10 = v5175;

    // 0x140204c53: mov r14, r9
    r14 = v5175;

    // 0x140204c56: xor r10, r8
    r10 = t76;

    // 0x140204c59: imul r10, r8
    r10 = t77;

    // 0x140204c5d: mov rcx, r10
    rcx = v5331;

    // 0x140204c60: shr rcx, 0x3c
    rcx = t78;

    // 0x140204c64: mov rbx, r10
    rbx = v5331;

    // 0x140204c67: shr rbx, 0x20
    rbx = t79;

    // 0x140204c6b: shr rbx, cl
    rbx = t80;

    // 0x140204c6e: or rdi, rdx
    rdi = t81;

    // 0x140204c71: xor rbx, r10
    rbx = t82;

    // 0x140204c74: imul rbx, r8
    rbx = t83;

    // 0x140204c78: xor rbx, rsi
    rbx = t84;

    // 0x140204c85: xor rcx, rbx
    rcx = t85;

    // 0x140204c88: mov r8, qword ptr [rbp - 0x18]
    r8 = v3358;

    // 0x140204c8f: mov r10, r12
    r10 = v4932;

    // 0x140204c9f: sub rdx, rax
    rdx = t86;

    // 0x140204caa: imul rdx, r9
    rdx = v5409;

    // 0x140204cae: or rcx, rdi
    rcx = t87;

    // 0x140204cb6: sete cl
    rcx = t88;

    // 0x140204cb9: and ecx, r8d
    rcx = t89;

    // 0x140204cbc: mov r12, rcx
    r12 = v5446;

    // 0x140204ccd: mov r8, r14
    r8 = v5322;

    // 0x140204cd0: xor r8, rdi
    r8 = t90;

    // 0x140204cd3: imul r8, rdi
    r8 = t91;

    // 0x140204cd7: mov rcx, r8
    rcx = v5477;

    // 0x140204cda: shr rcx, 0x3c
    rcx = t92;

    // 0x140204cde: mov r9, r8
    r9 = v5477;

    // 0x140204ce1: shr r9, 0x20
    r9 = t93;

    // 0x140204ce5: shr r9, cl
    r9 = t94;

    // 0x140204ce8: xor r9, r8
    r9 = t95;

    // 0x140204ceb: imul r9, rdi
    r9 = t96;

    // 0x140204cef: xor r9, rsi
    r9 = t97;

    // 0x140204cfd: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4854;

    // 0x140204d01: mov rcx, qword ptr [rsi + rcx]
    rcx = v4172;

    // 0x140204d05: mov rsi, r9
    rsi = v5517;

    // 0x140204d08: sub rsi, rax
    rsi = t98;

    // 0x140204d0b: sub rsi, rdx
    rsi = t99;

    // 0x140204d18: mov r9, rcx
    r9 = v5539;

    // 0x140204d1b: mov r8, rcx
    r8 = v5539;

    // 0x140204d1e: xor r8, rdi
    r8 = v5559;

    // 0x140204d25: mov rcx, r8
    rcx = v5572;

    // 0x140204d2c: mov r15, r8
    r15 = v5572;

    // 0x140204d40: add rbx, rsi
    rbx = t100;

    // 0x140204d54: mov rdi, r9
    rdi = v5561;

    // 0x140204d57: xor rdi, rsi
    rdi = v5622;

    // 0x140204d5e: mov rcx, rdi
    rcx = v5633;

    // 0x140204d65: mov r8, rdi
    r8 = v5633;

    // 0x140204d90: mov r8, r9
    r8 = v5561;

    // 0x140204d93: mov r14, r9
    r14 = v5561;

    // 0x140204d96: xor r8, rsi
    r8 = v5689;

    // 0x140204d9d: mov rcx, r8
    rcx = v5702;

    // 0x140204da4: mov r9, r8
    r9 = v5702;

    // 0x140204dc5: imul rbx, r12
    rbx = t101;

    // 0x140204dcf: lea rsi, [rdx + rbx]
    rsi = t102;

    // 0x140204dd3: add rsi, rax
    rsi = t103;

    // 0x140204de0: sub r12, rsi
    r12 = t104;

    // 0x140204e00: mov r10, r14
    r10 = v5693;

    // 0x140204e03: mov r13, r14
    r13 = v5693;

    // 0x140204e0d: xor r10, r9
    r10 = v5817;

    // 0x140204e14: mov rcx, r10
    rcx = v5841;

    // 0x140204e1b: mov r14, r10
    r14 = v5841;

    // 0x140204e5a: mov r9, r13
    r9 = v5821;

    // 0x140204e5d: xor r9, rdi
    r9 = v5918;

    // 0x140204e64: mov rcx, r9
    rcx = v5929;

    // 0x140204e6b: mov r10, r9
    r10 = v5929;

    // 0x140204e83: mov rcx, r10
    rcx = v5969;

    // 0x140204e86: sub rcx, rax
    rcx = t105;

    // 0x140204e89: sub rcx, rdx
    rcx = t106;

    // 0x140204e8c: sub rcx, rbx
    rcx = t107;

    // 0x140204e8f: sub rcx, r12
    rcx = v6005;

    // 0x140204e9c: add rax, rcx
    rax = t108;

    // 0x140204e9f: add rsi, qword ptr [rbp - 0xa0]
    rsi = t109;

    // 0x140204ea6: add rsi, r12
    rsi = v6031;

    // 0x140204eb3: add rcx, rsi
    rcx = t110;

    // 0x140204eba: mov r10, r8
    r10 = v5911;

    // 0x140204ec4: add rcx, rax
    rcx = v6049;

    // 0x140204ed1: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4118;

    // 0x140204ed8: mov edx, esi
    rdx = t111;

    // 0x140204eda: and edx, r14d
    rdx = t112;

    // 0x140204ee2: mov ecx, esi
    rcx = t113;

    // 0x140204ee4: and ecx, eax
    rcx = t114;

    // 0x140204ee6: add ecx, ecx
    rcx = t115;

    // 0x140204ee8: mov r12d, esi
    r12 = t116;

    // 0x140204eeb: sub r12d, ecx
    r12 = t117;

    // 0x140204eee: add r12d, eax
    r12 = t118;

    // 0x140204ef1: and r12d, r14d
    r12 = t119;

    // 0x140204ef4: mov r9, rsi
    r9 = v6095;

    // 0x140204ef7: shr r9, 0x1d
    r9 = t120;

    // 0x140204efb: mov edi, r9d
    rdi = t121;

    // 0x140204efe: and edi, r14d
    rdi = t122;

    // 0x140204f04: mov rdi, rsi
    rdi = v6095;

    // 0x140204f07: shr rdi, 0x1c
    rdi = t123;

    // 0x140204f0b: and edi, 0xff89b8
    rdi = t124;

    // 0x140204f18: add eax, esi
    rax = t125;

    // 0x140204f1a: and eax, r14d
    rax = t126;

    // 0x140204f1f: adc r9d, 0
    r9 = t127;

    // 0x140204f23: mov r15d, r9d
    r15 = t127;

    // 0x140204f26: sub r15d, edi
    r15 = t128;

    // 0x140204f29: neg ecx
    rcx = t129;

    // 0x140204f2b: add ecx, esi
    rcx = t130;

    // 0x140204f2d: add ecx, 0x78af3e9
    rcx = t131;

    // 0x140204f33: and ecx, r14d
    rcx = t132;

    // 0x140204f3b: setne sil
    rsi = t133;

    // 0x140204f44: seta dl
    rdx = t134;

    // 0x140204f4d: seta r13b
    r13 = t135;

    // 0x140204f51: lea eax, [rsi + r15]
    rax = t136;

    // 0x140204f55: sub r15d, r13d
    r15 = t137;

    // 0x140204f5d: add r15d, ecx
    r15 = t138;

    // 0x140204f60: mov ecx, r15d
    rcx = t138;

    // 0x140204f63: and ecx, r14d
    rcx = t139;

    // 0x140204f6f: mov ecx, r15d
    rcx = t138;

    // 0x140204f72: or ecx, r11d
    rcx = t140;

    // 0x140204f75: sub eax, r13d
    rax = t141;

    // 0x140204f78: mov r8d, eax
    r8 = t141;

    // 0x140204f7b: and r8d, r14d
    r8 = t142;

    // 0x140204f7e: add eax, 0x107fe4db
    rax = t143;

    // 0x140204f83: mov edi, eax
    rdi = t143;

    // 0x140204f85: and edi, r14d
    rdi = t144;

    // 0x140204f88: sub eax, edx
    rax = t145;

    // 0x140204f8a: sub eax, ecx
    rax = t146;

    // 0x140204f8c: mov ebx, eax
    rbx = t146;

    // 0x140204f8e: and ebx, r14d
    rbx = t147;

    // 0x140204f91: shl rax, 0x1d
    rax = t148;

    // 0x140204f95: or rax, r12
    rax = t149;

    // 0x140204f9b: setb r11b
    r11 = t150;

    // 0x140204fa6: sete r8b
    r8 = t151;

    // 0x140204faa: and sil, r8b
    rsi = t152;

    // 0x140204fad: or sil, r11b
    rsi = t153;

    // 0x140204fb2: seta bl
    rbx = t154;

    // 0x140204fb5: add ecx, edx
    rcx = t155;

    // 0x140204fb7: neg ecx
    rcx = t156;

    // 0x140204fbf: sete cl
    rcx = t157;

    // 0x140204fc2: and dl, cl
    rdx = t158;

    // 0x140204fc4: or dl, bl
    rdx = t159;

    // 0x140204fc6: sub sil, dl
    rsi = t160;

    // 0x140204fc9: movzx ecx, sil
    rcx = t161;

    // 0x140204fcd: shl rcx, 0x3a
    rcx = t162;

    // 0x140204fdb: and rax, rdx
    rax = t163;

    // 0x140204fde: or rax, rcx
    rax = t164;

    // 0x140204fe1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4951;

    // 0x140204fe5: or rcx, qword ptr [rbp - 0x40]
    rcx = t165;

    // 0x140204fed: or rcx, qword ptr [rbp - 0x68]
    rcx = t166;

    // 0x140204ff1: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4103;

    // 0x140204ff5: sub rsi, rax
    rsi = t167;

    // 0x140204ff8: imul rcx, rsi
    rcx = t168;

    // 0x140204ffc: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4105;

    // 0x140205000: sub rdx, rax
    rdx = t169;

    // 0x140205003: add rax, rcx
    rax = t170;

    // 0x140205006: sub rdx, rcx
    rdx = t171;

    // 0x140205009: sub rsi, rcx
    rsi = t172;

    // 0x14020500c: imul rdx, qword ptr [rbp - 0x30]
    rdx = v6656;

    // 0x140205011: add rax, rdx
    rax = t173;

    // 0x140205014: sub rsi, rdx
    rsi = t174;

    // 0x140205017: mov r11, r10
    r11 = v6061;

    // 0x14020501a: or r11, qword ptr [rbp - 0x18]
    r11 = v5791;

    // 0x14020501e: mov rcx, r11
    rcx = v6694;

    // 0x140205021: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5446;

    // 0x140205025: or rcx, rdx
    rcx = v6703;

    // 0x140205028: imul rsi, rcx
    rsi = t175;

    // 0x14020502c: add rsi, rax
    rsi = t176;

    // 0x140205033: mov r10, qword ptr [rbp - 0x48]
    r10 = v2796;

    // 0x140205045: or rcx, rdx
    rcx = v6703;

    // 0x140205052: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2794;

    // 0x14020505d: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4251;

    // 0x140205067: imul rdx, rcx
    rdx = t177;

    // 0x14020506e: sub rax, rdx
    rax = t178;

    // 0x140205075: add rax, rdx
    rax = v6782;

    // 0x140205078: add rax, rsi
    rax = t179;

    // 0x14020507b: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4131;

    // 0x140205082: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5693;

    // 0x140205089: sub r8, rcx
    r8 = t180;

    // 0x140205090: add r8, rcx
    r8 = v6822;

    // 0x140205097: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4869;

    // 0x14020509e: mov rdx, qword ptr [rdx + rcx]
    rdx = v4172;

    // 0x1402050a2: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4144;

    // 0x1402050a9: sub rdx, rsi
    rdx = t181;

    // 0x1402050b0: add rdx, rsi
    rdx = v6852;

    // 0x1402050b3: shl r15, 0x1d
    r15 = t182;

    // 0x1402050b7: or r15, r12
    r15 = t183;

    // 0x1402050bf: add r9d, esi
    r9 = t184;

    // 0x1402050c2: and r9d, r14d
    r9 = t185;

    // 0x1402050c5: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4884;

    // 0x1402050cc: mov rdi, qword ptr [rsi + rcx]
    rdi = v4172;

    // 0x1402050d0: mov rsi, rcx
    rsi = v6846;

    // 0x1402050d3: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4118;

    // 0x1402050da: sub rdi, rbx
    rdi = t186;

    // 0x1402050e1: add rdi, rbx
    rdi = v6913;

    // 0x1402050ed: mov r14, rbx
    r14 = v6913;

    // 0x1402050f0: shr r14, 0x3a
    r14 = t187;

    // 0x1402050f4: shr rbx, 0x39
    rbx = t188;

    // 0x1402050f8: and bl, 0xd
    rbx = t189;

    // 0x1402050fb: mov r12, rbx
    r12 = v6968;

    // 0x1402050fe: mov r10, qword ptr [rbp - 0xc0]
    r10 = v6196;

    // 0x140205105: or r10d, r13d
    r10 = t190;

    // 0x140205108: sete bl
    rbx = t191;

    // 0x14020510b: and r13b, bl
    r13 = t192;

    // 0x140205112: seta bl
    rbx = t193;

    // 0x140205115: or bl, r13b
    rbx = t194;

    // 0x140205118: add bl, r12b
    rbx = t195;

    // 0x14020511f: mov r9, qword ptr [rbp - 0xe8]
    r9 = v4899;

    // 0x140205126: mov rsi, qword ptr [r9 + rsi]
    rsi = v4172;

    // 0x14020512a: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x140205131: mov r9, qword ptr [rbp - 0x10]
    r9 = v6074;

    // 0x140205139: mov r9, qword ptr [rbp - 0x20]
    r9 = v6716;

    // 0x140205162: adc r14b, 0
    r14 = t196;

    // 0x140205170: and r15, rax
    r15 = t197;

    // 0x140205173: sub r14b, bl
    r14 = t198;

    // 0x140205176: add r14b, 6
    r14 = t199;

    // 0x14020517a: movzx eax, r14b
    rax = t200;

    // 0x14020517e: shl rax, 0x3a
    rax = t201;

    // 0x140205182: or r15, rax
    r15 = t202;

    // 0x140205185: shr r15, cl
    r15 = t203;

    // 0x140205188: mov rax, qword ptr [rbp - 0x18]
    rax = v5791;

    // 0x14020518c: or rax, qword ptr [rbp - 0x30]
    rax = v5417;

    // 0x140205190: mov r8, qword ptr [rbp - 0x38]
    r8 = v5446;

    // 0x140205194: or rax, r8
    rax = t204;

    // 0x140205197: mov r14, qword ptr [rbp - 0x28]
    r14 = v6599;

    // 0x14020519b: or rax, r14
    rax = t205;

    // 0x14020519e: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3281;

    // 0x1402051a2: or rax, rbx
    rax = t206;

    // 0x1402051a5: mov r13, qword ptr [rbp - 0xb8]
    r13 = v5911;

    // 0x1402051ac: or rax, r13
    rax = v7192;

    // 0x1402051af: mov rcx, rax
    rcx = v7201;

    // 0x1402051b2: mov rax, qword ptr [rbp - 0x108]
    rax = v4157;

    // 0x1402051b9: sub rax, r15
    rax = t207;

    // 0x1402051bc: imul rax, rcx
    rax = t208;

    // 0x1402051c0: add rax, r15
    rax = t209;

    // 0x1402051d5: mov r10, qword ptr [rbp - 0x48]
    r10 = v2796;

    // 0x1402051dc: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4090;

    // 0x1402051e3: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4602;

    // 0x1402051fb: imul rax, r14
    rax = t210;

    // 0x1402051ff: mov r15, r14
    r15 = v7181;

    // 0x140205202: add rdi, rax
    rdi = t211;

    // 0x140205205: mov r14, qword ptr [rbp - 0xd0]
    r14 = v5517;

    // 0x14020520c: sub r14, rdi
    r14 = t212;

    // 0x140205219: add rdx, r14
    rdx = t213;

    // 0x14020521c: imul rdx, r8
    rdx = t214;

    // 0x140205223: sub rsi, rax
    rsi = t215;

    // 0x140205226: sub rsi, rdx
    rsi = t216;

    // 0x140205233: add rdi, rsi
    rdi = t217;

    // 0x140205236: add rax, rcx
    rax = t218;

    // 0x140205239: add rax, rdx
    rax = t219;

    // 0x140205246: add rcx, rax
    rcx = t220;

    // 0x14020524d: add rcx, rdi
    rcx = v7368;

    // 0x140205262: add rax, qword ptr [rbp - 0x60]
    rax = t221;

    // 0x140205266: imul rax, qword ptr [rbp - 0x40]
    rax = t222;

    // 0x140205278: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3093;

    // 0x14020527f: mov rsi, r9
    rsi = v7254;

    // 0x140205288: sub rdx, rax
    rdx = t223;

    // 0x140205295: add rcx, rdx
    rcx = t224;

    // 0x140205298: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2792;

    // 0x1402052a7: add rax, rdx
    rax = t225;

    // 0x1402052aa: add rax, rcx
    rax = v7468;

    // 0x1402052b7: add rax, rcx
    rax = t226;

    // 0x1402052ba: add rax, 0x5d9ed
    rax = t227;

    // 0x1402052dd: add rdx, rax
    rdx = v7527;

    // 0x1402052f2: imul rcx, rbx
    rcx = v7554;

    // 0x140205303: imul rax, r15
    rax = t228;

    // 0x140205307: sub rcx, rax
    rcx = t229;

    // 0x140205314: add rdx, rcx
    rdx = t230;

    // 0x140205317: imul rdx, qword ptr [rbp - 0x30]
    rdx = v7584;

    // 0x140205326: imul rbx, rsi
    rbx = v7596;

    // 0x14020532a: sub rcx, rdx
    rcx = t231;

    // 0x14020532d: add rsi, rcx
    rsi = t232;

    // 0x140205330: imul rsi, r8
    rsi = t233;

    // 0x140205334: sub rcx, rsi
    rcx = t234;

    // 0x140205341: add r8, rcx
    r8 = t235;

    // 0x14020534b: add rbx, rax
    rbx = t236;

    // 0x14020534e: add rbx, rdx
    rbx = t237;

    // 0x140205351: add rbx, rsi
    rbx = t238;

    // 0x140205354: add rbx, r8
    rbx = v7668;

    // 0x140205361: add rax, rbx
    rax = t239;

    // 0x140205364: add rax, qword ptr [rbp - 0x10]
    rax = t240;

    // 0x14020536f: pop rbp
    rbp = v2057;

    // 0x140393ff6: mov rsp, r12
    rsp = v7033;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7048;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v6927;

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
    rax = v6814;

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
    rbx = v6838;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6866;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7224;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140394006: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t241;
    *(uint8_t*)0x7fff001fee4e = t242;
    *(uint8_t*)0x7fff001fee4d = t243;
    *(uint8_t*)0x7fff001fee4c = t244;
    *(uint8_t*)0x7fff001fee4b = t245;
    *(uint8_t*)0x7fff001fee4a = t246;
    *(uint8_t*)0x7fff001fee49 = t247;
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
    *(uint8_t*)0x7fff001fee77 = t248;
    *(uint8_t*)0x7fff001fee76 = t249;
    *(uint8_t*)0x7fff001fee75 = t250;
    *(uint8_t*)0x7fff001fee74 = t251;
    *(uint8_t*)0x7fff001fee73 = t252;
    *(uint8_t*)0x7fff001fee72 = t253;
    *(uint8_t*)0x7fff001fee71 = t254;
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
    *(uint8_t*)0x7fff001fee97 = t255;
    *(uint8_t*)0x7fff001fee96 = t256;
    *(uint8_t*)0x7fff001fee95 = t257;
    *(uint8_t*)0x7fff001fee94 = t258;
    *(uint8_t*)0x7fff001fee93 = t259;
    *(uint8_t*)0x7fff001fee92 = t260;
    *(uint8_t*)0x7fff001fee91 = t261;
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
    *(uint8_t*)0x7fff001feecf = t262;
    *(uint8_t*)0x7fff001feece = t263;
    *(uint8_t*)0x7fff001feecd = t264;
    *(uint8_t*)0x7fff001feecc = t265;
    *(uint8_t*)0x7fff001feecb = t266;
    *(uint8_t*)0x7fff001feeca = t267;
    *(uint8_t*)0x7fff001feec9 = t268;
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
    *(uint8_t*)0x7fff001fee27 = t269;
    *(uint8_t*)0x7fff001fee26 = t270;
    *(uint8_t*)0x7fff001fee25 = t271;
    *(uint8_t*)0x7fff001fee24 = t272;
    *(uint8_t*)0x7fff001fee23 = t273;
    *(uint8_t*)0x7fff001fee22 = t274;
    *(uint8_t*)0x7fff001fee21 = t275;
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
    *(uint8_t*)0x7fff001fef2f = t276;
    *(uint8_t*)0x7fff001fef2e = t277;
    *(uint8_t*)0x7fff001fef2d = t278;
    *(uint8_t*)0x7fff001fef2c = t279;
    *(uint8_t*)0x7fff001fef2b = t280;
    *(uint8_t*)0x7fff001fef2a = t281;
    *(uint8_t*)0x7fff001fef29 = t282;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t283;
    *(uint8_t*)0x7fff001fef3e = t284;
    *(uint8_t*)0x7fff001fef3d = t285;
    *(uint8_t*)0x7fff001fef3c = t286;
    *(uint8_t*)0x7fff001fef3b = t287;
    *(uint8_t*)0x7fff001fef3a = t288;
    *(uint8_t*)0x7fff001fef39 = t289;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t290;
    *(uint8_t*)0x7fff001fef46 = t291;
    *(uint8_t*)0x7fff001fef45 = t292;
    *(uint8_t*)0x7fff001fef44 = t293;
    *(uint8_t*)0x7fff001fef43 = t294;
    *(uint8_t*)0x7fff001fef42 = t295;
    *(uint8_t*)0x7fff001fef41 = t296;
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
    *(uint8_t*)0x7fff001fef67 = t297;
    *(uint8_t*)0x7fff001fef66 = t298;
    *(uint8_t*)0x7fff001fef65 = t299;
    *(uint8_t*)0x7fff001fef64 = t300;
    *(uint8_t*)0x7fff001fef63 = t301;
    *(uint8_t*)0x7fff001fef62 = t302;
    *(uint8_t*)0x7fff001fef61 = t303;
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
    *(uint8_t*)0x7fff001fef97 = t304;
    *(uint8_t*)0x7fff001fef96 = t305;
    *(uint8_t*)0x7fff001fef95 = t306;
    *(uint8_t*)0x7fff001fef94 = t307;
    *(uint8_t*)0x7fff001fef93 = t308;
    *(uint8_t*)0x7fff001fef92 = t309;
    *(uint8_t*)0x7fff001fef91 = t310;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t311;
    *(uint8_t*)0x7fff001fef9e = t312;
    *(uint8_t*)0x7fff001fef9d = t313;
    *(uint8_t*)0x7fff001fef9c = t314;
    *(uint8_t*)0x7fff001fef9b = t315;
    *(uint8_t*)0x7fff001fef9a = t316;
    *(uint8_t*)0x7fff001fef99 = t317;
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
    *(uint8_t*)0x7fff001fefb7 = t318;
    *(uint8_t*)0x7fff001fefb6 = t319;
    *(uint8_t*)0x7fff001fefb5 = t320;
    *(uint8_t*)0x7fff001fefb4 = t321;
    *(uint8_t*)0x7fff001fefb3 = t322;
    *(uint8_t*)0x7fff001fefb2 = t323;
    *(uint8_t*)0x7fff001fefb1 = t324;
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

    // 0x140490147: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421a447d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421a448e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140204435: push rbp
    *(uint8_t*)0x7fff001fee37 = t297;
    *(uint8_t*)0x7fff001fee36 = t298;
    *(uint8_t*)0x7fff001fee35 = t299;
    *(uint8_t*)0x7fff001fee34 = t300;
    *(uint8_t*)0x7fff001fee33 = t301;
    *(uint8_t*)0x7fff001fee32 = t302;
    *(uint8_t*)0x7fff001fee31 = t303;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140204458: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x140204478: cmp r10, rax
    *(bytes<0>*)<sym> = 0x46400a723403c594;

    // 0x1402044a5: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2837;

    // 0x1402044ac: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x1402044b6: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2907;

    // 0x140204555: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xff;
    *(uint8_t*)0x7fff001fed8e = 0xff;
    *(uint8_t*)0x7fff001fed8d = 0xff;
    *(uint8_t*)0x7fff001fed8c = 0xfe;
    *(uint8_t*)0x7fff001fed8b = 0xbf;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0xc2;
    *(uint64_t*)0x7fff001fed88 = v3093;

    // 0x140204566: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3024;

    // 0x140204591: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3077;

    // 0x1402045e4: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1402045f1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3281;

    // 0x140204614: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x7b4c460aca40253;

    // 0x140204617: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140204627: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x7b4c460aca40254;

    // 0x140204631: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3358;

    // 0x140204665: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x901fef6d46c33c94;

    // 0x14020466c: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3429;

    // 0x14020467d: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x6a;
    *(uint8_t*)0x7fff001fedee = 0xdb;
    *(uint8_t*)0x7fff001feded = 0xd9;
    *(uint8_t*)0x7fff001fedec = 0x97;
    *(uint8_t*)0x7fff001fedeb = 0xd4;
    *(uint8_t*)0x7fff001fedea = 0x77;
    *(uint8_t*)0x7fff001fede9 = 0xd7;
    *(uint64_t*)0x7fff001fede8 = v2796;

    // 0x1402046aa: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3532;

    // 0x1402046bf: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x1402046f0: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3617;

    // 0x14020470a: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3652;

    // 0x140204718: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3672;

    // 0x140204789: cmp qword ptr [rbp - 0x20], r8
    *(bytes<0>*)<sym> = v3617;

    // 0x1402047ac: cmp rax, r8
    *(bytes<0>*)<sym> = v3700;

    // 0x1402047c0: cmp edx, edi
    *(bytes<0>*)<sym> = 0x263fccee;

    // 0x1402047cb: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14020480e: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14020481d: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x5a;
    *(uint8_t*)0x7fff001fed96 = 0x45;
    *(uint8_t*)0x7fff001fed95 = 0x72;
    *(uint8_t*)0x7fff001fed94 = 0xdc;
    *(uint8_t*)0x7fff001fed93 = 0xe0;
    *(uint8_t*)0x7fff001fed92 = 0x96;
    *(uint8_t*)0x7fff001fed91 = 0x48;
    *(uint64_t*)0x7fff001fed90 = v4090;

    // 0x14020482c: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t325;
    *(uint8_t*)0x7fff001fedb6 = t326;
    *(uint8_t*)0x7fff001fedb5 = t327;
    *(uint8_t*)0x7fff001fedb4 = t328;
    *(uint8_t*)0x7fff001fedb3 = t329;
    *(uint8_t*)0x7fff001fedb2 = t330;
    *(uint8_t*)0x7fff001fedb1 = t331;
    *(uint64_t*)0x7fff001fedb0 = v4105;

    // 0x140204837: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t332;
    *(uint8_t*)0x7fff001fedae = t333;
    *(uint8_t*)0x7fff001fedad = t334;
    *(uint8_t*)0x7fff001fedac = t335;
    *(uint8_t*)0x7fff001fedab = t336;
    *(uint8_t*)0x7fff001fedaa = t337;
    *(uint8_t*)0x7fff001feda9 = t338;
    *(uint64_t*)0x7fff001feda8 = v4118;

    // 0x140204845: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t339;
    *(uint8_t*)0x7fff001fed3e = t340;
    *(uint8_t*)0x7fff001fed3d = t341;
    *(uint8_t*)0x7fff001fed3c = t342;
    *(uint8_t*)0x7fff001fed3b = t343;
    *(uint8_t*)0x7fff001fed3a = t344;
    *(uint8_t*)0x7fff001fed39 = t345;
    *(uint64_t*)0x7fff001fed38 = v4131;

    // 0x140204853: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t346;
    *(uint8_t*)0x7fff001fed36 = t347;
    *(uint8_t*)0x7fff001fed35 = t348;
    *(uint8_t*)0x7fff001fed34 = t349;
    *(uint8_t*)0x7fff001fed33 = t350;
    *(uint8_t*)0x7fff001fed32 = t351;
    *(uint8_t*)0x7fff001fed31 = t352;
    *(uint64_t*)0x7fff001fed30 = v4144;

    // 0x140204861: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t353;
    *(uint8_t*)0x7fff001fed2e = t354;
    *(uint8_t*)0x7fff001fed2d = t355;
    *(uint8_t*)0x7fff001fed2c = t356;
    *(uint8_t*)0x7fff001fed2b = t357;
    *(uint8_t*)0x7fff001fed2a = t358;
    *(uint8_t*)0x7fff001fed29 = t359;
    *(uint64_t*)0x7fff001fed28 = v4157;

    // 0x14020487d: mov qword ptr [r8 + r9], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4172;

    // 0x140204887: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x6753491;

    // 0x1402048ab: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xe1;
    *(uint8_t*)0x7fff001fed46 = 0x9d;
    *(uint8_t*)0x7fff001fed45 = 0x4d;
    *(uint8_t*)0x7fff001fed44 = 0x24;
    *(uint8_t*)0x7fff001fed43 = 0x66;
    *(uint8_t*)0x7fff001fed42 = 0x3f;
    *(uint8_t*)0x7fff001fed41 = 0xcc;
    *(uint64_t*)0x7fff001fed40 = v4251;

    // 0x140204940: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4407;

    // 0x1402049f9: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0xdd;
    *(uint8_t*)0x7fff001fedde = 0x6a;
    *(uint8_t*)0x7fff001feddd = 0x73;
    *(uint8_t*)0x7fff001feddc = 0xf0;
    *(uint8_t*)0x7fff001feddb = 0x5a;
    *(uint8_t*)0x7fff001fedda = 0x16;
    *(uint8_t*)0x7fff001fedd9 = 0x9b;
    *(uint64_t*)0x7fff001fedd8 = v4602;

    // 0x140204a7c: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t360;
    *(uint8_t*)0x7fff001fee16 = t361;
    *(uint8_t*)0x7fff001fee15 = t362;
    *(uint8_t*)0x7fff001fee14 = t363;
    *(uint8_t*)0x7fff001fee13 = t364;
    *(uint8_t*)0x7fff001fee12 = t365;
    *(uint8_t*)0x7fff001fee11 = t366;
    *(uint64_t*)0x7fff001fee10 = v4103;

    // 0x140204ac7: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4854;

    // 0x140204acf: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4869;

    // 0x140204ada: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4884;

    // 0x140204ae5: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4899;

    // 0x140204b1d: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4951;

    // 0x140204b65: mov qword ptr [rcx + rbx], r15
    *(uint8_t*)0x7fff001ff00f = 0xe1;
    *(uint8_t*)0x7fff001ff00e = 0x9d;
    *(uint8_t*)0x7fff001ff00d = 0x4d;
    *(uint8_t*)0x7fff001ff00c = 0x24;
    *(uint8_t*)0x7fff001ff00b = 0x66;
    *(uint8_t*)0x7fff001ff00a = 0x3f;
    *(uint8_t*)0x7fff001ff009 = 0xcc;
    *(uint64_t*)0x7fff001ff008 = v4366;

    // 0x140204b69: and r9d, r14d
    *(bytes<0>*)<sym> = t367;

    // 0x140204b6c: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t368;
    *(uint8_t*)0x7fff001fedf6 = t369;
    *(uint8_t*)0x7fff001fedf5 = t370;
    *(uint8_t*)0x7fff001fedf4 = t371;
    *(uint8_t*)0x7fff001fedf3 = t372;
    *(uint8_t*)0x7fff001fedf2 = t373;
    *(uint8_t*)0x7fff001fedf1 = t374;
    *(uint64_t*)0x7fff001fedf0 = v5042;

    // 0x140204b7a: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t375;
    *(uint8_t*)0x7fff001fedd6 = t376;
    *(uint8_t*)0x7fff001fedd5 = t377;
    *(uint8_t*)0x7fff001fedd4 = t378;
    *(uint8_t*)0x7fff001fedd3 = t379;
    *(uint8_t*)0x7fff001fedd2 = t380;
    *(uint8_t*)0x7fff001fedd1 = t381;
    *(uint64_t*)0x7fff001fedd0 = v5071;

    // 0x140204ca6: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5417;

    // 0x140204cb9: and ecx, r8d
    *(bytes<0>*)<sym> = t382;

    // 0x140204cbf: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t383;
    *(uint8_t*)0x7fff001fedfe = t384;
    *(uint8_t*)0x7fff001fedfd = t385;
    *(uint8_t*)0x7fff001fedfc = t386;
    *(uint8_t*)0x7fff001fedfb = t387;
    *(uint8_t*)0x7fff001fedfa = t388;
    *(uint8_t*)0x7fff001fedf9 = t389;
    *(uint64_t*)0x7fff001fedf8 = v5446;

    // 0x140204cf2: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t390;
    *(uint8_t*)0x7fff001fed66 = t391;
    *(uint8_t*)0x7fff001fed65 = t392;
    *(uint8_t*)0x7fff001fed64 = t393;
    *(uint8_t*)0x7fff001fed63 = t394;
    *(uint8_t*)0x7fff001fed62 = t395;
    *(uint8_t*)0x7fff001fed61 = t396;
    *(uint64_t*)0x7fff001fed60 = v5517;

    // 0x140204de7: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5791;

    // 0x140204e06: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5693;

    // 0x140204e3c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8040f5c16ceb7870;

    // 0x140204e7f: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0xd8;
    *(uint8_t*)0x7fff001fede6 = 0x60;
    *(uint8_t*)0x7fff001fede5 = 0x87;
    *(uint8_t*)0x7fff001fede4 = 0x5d;
    *(uint8_t*)0x7fff001fede3 = 0x56;
    *(uint8_t*)0x7fff001fede2 = 0x50;
    *(uint8_t*)0x7fff001fede1 = 0x25;
    *(uint64_t*)0x7fff001fede0 = v5969;

    // 0x140204ebd: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5911;

    // 0x140204ec7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t397;
    *(uint8_t*)0x7fff001fee26 = t398;
    *(uint8_t*)0x7fff001fee25 = t399;
    *(uint8_t*)0x7fff001fee24 = t400;
    *(uint8_t*)0x7fff001fee23 = t401;
    *(uint8_t*)0x7fff001fee22 = t402;
    *(uint8_t*)0x7fff001fee21 = t403;
    *(uint64_t*)0x7fff001fee20 = v6074;

    // 0x140204ed8: mov edx, esi
    *(bytes<0>*)<sym> = t404;

    // 0x140204eda: and edx, r14d
    *(bytes<0>*)<sym> = t405;

    // 0x140204ee2: mov ecx, esi
    *(bytes<0>*)<sym> = t404;

    // 0x140204ee4: and ecx, eax
    *(bytes<0>*)<sym> = t406;

    // 0x140204ee6: add ecx, ecx
    *(bytes<0>*)<sym> = t407;

    // 0x140204ee8: mov r12d, esi
    *(bytes<0>*)<sym> = t404;

    // 0x140204eeb: sub r12d, ecx
    *(bytes<0>*)<sym> = t408;

    // 0x140204eee: add r12d, eax
    *(bytes<0>*)<sym> = t409;

    // 0x140204ef1: and r12d, r14d
    *(bytes<0>*)<sym> = t410;

    // 0x140204efb: mov edi, r9d
    *(bytes<0>*)<sym> = t411;

    // 0x140204efe: and edi, r14d
    *(bytes<0>*)<sym> = t412;

    // 0x140204f01: mov dword ptr [rbp - 0x78], edi
    *(uint8_t*)0x7fff001fedbb = t413;
    *(uint8_t*)0x7fff001fedba = t414;
    *(uint8_t*)0x7fff001fedb9 = t415;
    *(uint8_t*)0x7fff001fedb8 = t416;
    *(uint32_t*)0x7fff001fedb8 = v6171;

    // 0x140204f0b: and edi, 0xff89b8
    *(bytes<0>*)<sym> = t417;

    // 0x140204f11: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t418;
    *(uint8_t*)0x7fff001fed76 = t419;
    *(uint8_t*)0x7fff001fed75 = t420;
    *(uint8_t*)0x7fff001fed74 = t421;
    *(uint8_t*)0x7fff001fed73 = t422;
    *(uint8_t*)0x7fff001fed72 = t423;
    *(uint8_t*)0x7fff001fed71 = t424;
    *(uint64_t*)0x7fff001fed70 = v6196;

    // 0x140204f18: add eax, esi
    *(bytes<0>*)<sym> = t425;

    // 0x140204f1a: and eax, r14d
    *(bytes<0>*)<sym> = t426;

    // 0x140204f1d: cmp eax, edx
    *(bytes<0>*)<sym> = t427;

    // 0x140204f1f: adc r9d, 0
    *(bytes<0>*)<sym> = t428;

    // 0x140204f26: sub r15d, edi
    *(bytes<0>*)<sym> = t429;

    // 0x140204f29: neg ecx
    *(bytes<0>*)<sym> = t430;

    // 0x140204f2b: add ecx, esi
    *(bytes<0>*)<sym> = t431;

    // 0x140204f2d: add ecx, 0x78af3e9
    *(bytes<0>*)<sym> = t432;

    // 0x140204f33: and ecx, r14d
    *(bytes<0>*)<sym> = t433;

    // 0x140204f38: cmp ecx, r14d
    *(bytes<0>*)<sym> = t434;

    // 0x140204f41: cmp r12d, ecx
    *(bytes<0>*)<sym> = t435;

    // 0x140204f4a: cmp r12d, eax
    *(bytes<0>*)<sym> = t436;

    // 0x140204f51: lea eax, [rsi + r15]
    *(bytes<0>*)<sym> = t437;

    // 0x140204f55: sub r15d, r13d
    *(bytes<0>*)<sym> = t438;

    // 0x140204f5d: add r15d, ecx
    *(bytes<0>*)<sym> = t439;

    // 0x140204f63: and ecx, r14d
    *(bytes<0>*)<sym> = t440;

    // 0x140204f66: mov dword ptr [rbp - 0x74], ecx
    *(uint8_t*)0x7fff001fedbf = t441;
    *(uint8_t*)0x7fff001fedbe = t442;
    *(uint8_t*)0x7fff001fedbd = t443;
    *(uint8_t*)0x7fff001fedbc = t444;
    *(uint32_t*)0x7fff001fedbc = v6370;

    // 0x140204f72: or ecx, r11d
    *(bytes<0>*)<sym> = t445;

    // 0x140204f75: sub eax, r13d
    *(bytes<0>*)<sym> = t446;

    // 0x140204f7b: and r8d, r14d
    *(bytes<0>*)<sym> = t447;

    // 0x140204f7e: add eax, 0x107fe4db
    *(bytes<0>*)<sym> = t448;

    // 0x140204f85: and edi, r14d
    *(bytes<0>*)<sym> = t449;

    // 0x140204f88: sub eax, edx
    *(bytes<0>*)<sym> = t450;

    // 0x140204f8a: sub eax, ecx
    *(bytes<0>*)<sym> = t451;

    // 0x140204f8e: and ebx, r14d
    *(bytes<0>*)<sym> = t452;

    // 0x140204f98: cmp edi, r11d
    *(bytes<0>*)<sym> = t453;

    // 0x140204f9f: cmp r8d, 0xf803b24
    *(bytes<0>*)<sym> = t454;

    // 0x140204fb0: cmp ebx, edi
    *(bytes<0>*)<sym> = t455;

    // 0x140204fb5: add ecx, edx
    *(bytes<0>*)<sym> = t456;

    // 0x140204fb7: neg ecx
    *(bytes<0>*)<sym> = t457;

    // 0x140204fb9: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t458;

    // 0x140204fc9: movzx ecx, sil
    *(bytes<0>*)<sym> = t459;
    *(bytes<0>*)<sym> = t460;

    // 0x140204fe9: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t461;
    *(uint8_t*)0x7fff001fee0e = t462;
    *(uint8_t*)0x7fff001fee0d = t463;
    *(uint8_t*)0x7fff001fee0c = t464;
    *(uint8_t*)0x7fff001fee0b = t465;
    *(uint8_t*)0x7fff001fee0a = t466;
    *(uint8_t*)0x7fff001fee09 = t467;
    *(uint64_t*)0x7fff001fee08 = v6599;

    // 0x14020502f: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t468;
    *(uint8_t*)0x7fff001fee16 = t469;
    *(uint8_t*)0x7fff001fee15 = t470;
    *(uint8_t*)0x7fff001fee14 = t471;
    *(uint8_t*)0x7fff001fee13 = t472;
    *(uint8_t*)0x7fff001fee12 = t473;
    *(uint8_t*)0x7fff001fee11 = t474;
    *(uint64_t*)0x7fff001fee10 = v6716;

    // 0x1402050bf: add r9d, esi
    *(bytes<0>*)<sym> = t475;

    // 0x1402050c2: and r9d, r14d
    *(bytes<0>*)<sym> = t476;

    // 0x140205105: or r10d, r13d
    *(bytes<0>*)<sym> = t477;

    // 0x14020510e: cmp dword ptr [rbp - 0x74], r9d
    *(bytes<0>*)<sym> = t478;

    // 0x14020511b: cmp r9d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t479;

    // 0x140205135: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t480;
    *(uint8_t*)0x7fff001fee46 = t481;
    *(uint8_t*)0x7fff001fee45 = t482;
    *(uint8_t*)0x7fff001fee44 = t483;
    *(uint8_t*)0x7fff001fee43 = t484;
    *(uint8_t*)0x7fff001fee42 = t485;
    *(uint8_t*)0x7fff001fee41 = t486;
    *(uint64_t*)0x7fff001fee40 = v7035;

    // 0x14020513d: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t487;
    *(uint8_t*)0x7fff001fee4e = t488;
    *(uint8_t*)0x7fff001fee4d = t489;
    *(uint8_t*)0x7fff001fee4c = t490;
    *(uint8_t*)0x7fff001fee4b = t491;
    *(uint8_t*)0x7fff001fee4a = t492;
    *(uint8_t*)0x7fff001fee49 = t493;
    *(uint64_t*)0x7fff001fee48 = v7048;

    // 0x140205142: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t494;
    *(uint8_t*)0x7fff001feece = t495;
    *(uint8_t*)0x7fff001feecd = t496;
    *(uint8_t*)0x7fff001feecc = t497;
    *(uint8_t*)0x7fff001feecb = t498;
    *(uint8_t*)0x7fff001feeca = t499;
    *(uint8_t*)0x7fff001feec9 = t500;
    *(uint64_t*)0x7fff001feec8 = v6927;

    // 0x14020514a: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t501;
    *(uint8_t*)0x7fff001fef36 = t502;
    *(uint8_t*)0x7fff001fef35 = t503;
    *(uint8_t*)0x7fff001fef34 = t504;
    *(uint8_t*)0x7fff001fef33 = t505;
    *(uint8_t*)0x7fff001fef32 = t506;
    *(uint8_t*)0x7fff001fef31 = t507;
    *(uint64_t*)0x7fff001fef30 = v6814;

    // 0x140205152: mov qword ptr [r12 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t508;
    *(uint8_t*)0x7fff001fef96 = t509;
    *(uint8_t*)0x7fff001fef95 = t510;
    *(uint8_t*)0x7fff001fef94 = t511;
    *(uint8_t*)0x7fff001fef93 = t512;
    *(uint8_t*)0x7fff001fef92 = t513;
    *(uint8_t*)0x7fff001fef91 = t514;
    *(uint64_t*)0x7fff001fef90 = v6838;

    // 0x14020515a: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t515;
    *(uint8_t*)0x7fff001fef9e = t516;
    *(uint8_t*)0x7fff001fef9d = t517;
    *(uint8_t*)0x7fff001fef9c = t518;
    *(uint8_t*)0x7fff001fef9b = t519;
    *(uint8_t*)0x7fff001fef9a = t520;
    *(uint8_t*)0x7fff001fef99 = t521;
    *(uint64_t*)0x7fff001fef98 = v6866;

    // 0x14020517a: movzx eax, r14b
    *(bytes<0>*)<sym> = t522;
    *(bytes<0>*)<sym> = t523;

    // 0x1402051c3: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t524;
    *(uint8_t*)0x7fff001fefb6 = t525;
    *(uint8_t*)0x7fff001fefb5 = t526;
    *(uint8_t*)0x7fff001fefb4 = t527;
    *(uint8_t*)0x7fff001fefb3 = t528;
    *(uint8_t*)0x7fff001fefb2 = t529;
    *(uint8_t*)0x7fff001fefb1 = t530;
    *(uint64_t*)0x7fff001fefb0 = v7224;

    // 0x140205250: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t531;
    *(uint8_t*)0x7fff001fefde = t532;
    *(uint8_t*)0x7fff001fefdd = t533;
    *(uint8_t*)0x7fff001fefdc = t534;
    *(uint8_t*)0x7fff001fefdb = t535;
    *(uint8_t*)0x7fff001fefda = t536;
    *(uint8_t*)0x7fff001fefd9 = t537;
    *(uint64_t*)0x7fff001fefd8 = v7380;

    // 0x1402052c0: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t538;
    *(uint8_t*)0x7fff001fefe6 = t539;
    *(uint8_t*)0x7fff001fefe5 = t540;
    *(uint8_t*)0x7fff001fefe4 = t541;
    *(uint8_t*)0x7fff001fefe3 = t542;
    *(uint8_t*)0x7fff001fefe2 = t543;
    *(uint8_t*)0x7fff001fefe1 = t544;
    *(uint64_t*)0x7fff001fefe0 = v7494;

    // 0x1402052e0: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x44;
    *(uint8_t*)0x7fff001fefe9 = 0x5;
    *(uint64_t*)0x7fff001fefe8 = v7535;

    // 0x140393ff9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x3f;
    *(uint64_t*)0x7fff001fee38 = 0x140393ffe;

    // 0x140394006: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x40;
    *(uint64_t*)0x7fff001feff8 = 0x14039400a;

    // 0xe19d4d24663fccee: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t545;
    *(uint8_t*)0xe19d4d24663fccee = t545;

    // 0xe19d4d24663fccf0: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t546;
    *(uint8_t*)0xe19d4d24663fccee = t546;

    // 0xe19d4d24663fccf2: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t547;
    *(uint8_t*)0xe19d4d24663fccee = t547;

    // 0xe19d4d24663fccf4: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t548;
    *(uint8_t*)0xe19d4d24663fccee = t548;

    // 0xe19d4d24663fccf6: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t549;
    *(uint8_t*)0xe19d4d24663fccee = t549;

    // 0xe19d4d24663fccf8: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t550;
    *(uint8_t*)0xe19d4d24663fccee = t550;

    // 0xe19d4d24663fccfa: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t551;
    *(uint8_t*)0xe19d4d24663fccee = t551;

    // 0xe19d4d24663fccfc: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t552;
    *(uint8_t*)0xe19d4d24663fccee = t552;

    // 0xe19d4d24663fccfe: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t553;
    *(uint8_t*)0xe19d4d24663fccee = t553;

    // 0xe19d4d24663fcd00: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t554;
    *(uint8_t*)0xe19d4d24663fccee = t554;

    // 0xe19d4d24663fcd02: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t555;
    *(uint8_t*)0xe19d4d24663fccee = t555;

    // 0xe19d4d24663fcd04: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t556;
    *(uint8_t*)0xe19d4d24663fccee = t556;

    // 0xe19d4d24663fcd06: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t557;
    *(uint8_t*)0xe19d4d24663fccee = t557;

    // 0xe19d4d24663fcd08: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t558;
    *(uint8_t*)0xe19d4d24663fccee = t558;

    // 0xe19d4d24663fcd0a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t559;
    *(uint8_t*)0xe19d4d24663fccee = t559;

    // 0xe19d4d24663fcd0c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t560;
    *(uint8_t*)0xe19d4d24663fccee = t560;

    // 0xe19d4d24663fcd0e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t561;
    *(uint8_t*)0xe19d4d24663fccee = t561;

    // 0xe19d4d24663fcd10: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t562;
    *(uint8_t*)0xe19d4d24663fccee = t562;

    // 0xe19d4d24663fcd12: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t563;
    *(uint8_t*)0xe19d4d24663fccee = t563;

    // 0xe19d4d24663fcd14: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t564;
    *(uint8_t*)0xe19d4d24663fccee = t564;

    // 0xe19d4d24663fcd16: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t565;
    *(uint8_t*)0xe19d4d24663fccee = t565;

    // 0xe19d4d24663fcd18: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t566;
    *(uint8_t*)0xe19d4d24663fccee = t566;

    // 0xe19d4d24663fcd1a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t567;
    *(uint8_t*)0xe19d4d24663fccee = t567;

    // 0xe19d4d24663fcd1c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t568;
    *(uint8_t*)0xe19d4d24663fccee = t568;

    // 0xe19d4d24663fcd1e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t569;
    *(uint8_t*)0xe19d4d24663fccee = t569;

    // 0xe19d4d24663fcd20: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t570;
    *(uint8_t*)0xe19d4d24663fccee = t570;

    // 0xe19d4d24663fcd22: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t571;
    *(uint8_t*)0xe19d4d24663fccee = t571;

    // 0xe19d4d24663fcd24: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t572;
    *(uint8_t*)0xe19d4d24663fccee = t572;

    // 0xe19d4d24663fcd26: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t573;
    *(uint8_t*)0xe19d4d24663fccee = t573;

    // 0xe19d4d24663fcd28: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t574;
    *(uint8_t*)0xe19d4d24663fccee = t574;

    // 0xe19d4d24663fcd2a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t575;
    *(uint8_t*)0xe19d4d24663fccee = t575;

    // 0xe19d4d24663fcd2c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t576;
    *(uint8_t*)0xe19d4d24663fccee = t576;

    // 0xe19d4d24663fcd2e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t577;
    *(uint8_t*)0xe19d4d24663fccee = t577;

    // 0xe19d4d24663fcd30: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t578;
    *(uint8_t*)0xe19d4d24663fccee = t578;

    // 0xe19d4d24663fcd32: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t579;
    *(uint8_t*)0xe19d4d24663fccee = t579;

    // 0xe19d4d24663fcd34: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t580;
    *(uint8_t*)0xe19d4d24663fccee = t580;

    // 0xe19d4d24663fcd36: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t581;
    *(uint8_t*)0xe19d4d24663fccee = t581;

    // 0xe19d4d24663fcd38: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t582;
    *(uint8_t*)0xe19d4d24663fccee = t582;

    // 0xe19d4d24663fcd3a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t583;
    *(uint8_t*)0xe19d4d24663fccee = t583;

    // 0xe19d4d24663fcd3c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t584;
    *(uint8_t*)0xe19d4d24663fccee = t584;

    // 0xe19d4d24663fcd3e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t585;
    *(uint8_t*)0xe19d4d24663fccee = t585;

    // 0xe19d4d24663fcd40: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t586;
    *(uint8_t*)0xe19d4d24663fccee = t586;

    // 0xe19d4d24663fcd42: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t587;
    *(uint8_t*)0xe19d4d24663fccee = t587;
```
