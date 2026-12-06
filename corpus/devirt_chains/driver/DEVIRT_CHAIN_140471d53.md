# Devirtualized pseudocode — chain driver_140471d53

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140471d53` |
| seed | `0x754bc45e5b6e9ac2` |
| insns_emulated | `4000` |
| expected_insns | `1161` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140115e02` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3208 |
| raw mem_writes | 6751 |
| stmts after lifting | 9959 |
| constant-only writes before fold | 7038 |
| constant-only writes after fold  | 7038 |
| byte-stores coalesced | 732 |
| stmts killed by DCE | 5866 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x22
   rcx = 0x14031306a
   rdx = 0xd500
   r12 = 0x7fff001fec30
   r13 = 0x0
   rsp = 0x7fff001fec18
   rip = 0x140115e0a
```

## CSE common sub-expressions

```
    t1 = (v4257 ^ v4255)
    t2 = (v4259 * v4255)
    t3 = (v4270 >> 0x3c)
    t4 = (v4279 >> 0x20)
    t5 = (v4281 >> (zext<64>(extract<7:0>(v4272)) & 0x3f))
    t6 = (v4288 ^ v4266)
    t7 = (v4304 ^ v4302)
    t8 = (v4306 * v4302)
    t9 = (v4317 >> 0x3c)
   t10 = (v4328 >> 0x20)
   t11 = (v4330 >> (zext<64>(extract<7:0>(v4319)) & 0x3f))
   t12 = (v4295 * v4255)
   t13 = (v4337 ^ v4313)
   t14 = (v4348 * v4302)
   t15 = (v4355 ^ v4344)
   t16 = (v4428 ^ v4421)
   t17 = concat(0x0, ((v4442 == 0) ? 0x1 : 0x0))
   t18 = (v4459 ^ v4457)
   t19 = (v4461 * v4457)
   t20 = (v4472 >> 0x3c)
   t21 = (v4481 >> 0x20)
   t22 = (v4483 >> (zext<64>(extract<7:0>(v4474)) & 0x3f))
   t23 = (v4490 ^ v4468)
   t24 = (v4497 * v4457)
   t25 = (v4504 ^ v4344)
   t26 = (v4515 ^ v4508)
   t27 = concat(0x0, ((v4529 == 0) ? 0x1 : 0x0))
   t28 = (v4546 ^ v4544)
   t29 = (v4559 * v4544)
   t30 = (v4570 >> 0x3c)
   t31 = (v4579 >> 0x20)
   t32 = (v4581 >> (zext<64>(extract<7:0>(v4572)) & 0x3f))
   t33 = (v4588 ^ v4566)
   t34 = (v4595 * v4544)
   t35 = (v4602 ^ v4344)
   t36 = (v4613 ^ v4606)
   t37 = concat(0x0, ((v4627 == 0) ? 0x1 : 0x0))
   t38 = (v4524 | v4437)
   t39 = (v4642 | v4622)
   t40 = concat(0x0, ((v4654 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v4813)
   t42 = (v4253 ^ v4834)
   t43 = (v4836 * v4834)
   t44 = (v4847 >> 0x3c)
   t45 = (v4856 >> 0x20)
   t46 = (v4858 >> (zext<64>(extract<7:0>(v4849)) & 0x3f))
   t47 = (v4865 ^ v4843)
   t48 = (v4872 * v4834)
   t49 = (v4879 ^ v4344)
   t50 = (v4909 - v4901)
   t51 = (v4919 + v4911)
   t52 = (v4921 * v4821)
   t53 = (v4969 + v4901)
   t54 = (v5224 - v4973)
   t55 = (v5362 - v4973)
   t56 = (v5380 + v5372)
   t57 = (v5392 ^ v5390)
   t58 = (v5394 * v5390)
   t59 = (v5405 >> 0x3c)
   t60 = (v5414 >> 0x20)
   t61 = (v5416 >> (zext<64>(extract<7:0>(v5407)) & 0x3f))
   t62 = (v5423 ^ v5401)
   t63 = (v5439 ^ v5437)
   t64 = (v5441 * v5437)
   t65 = (v5452 >> 0x3c)
   t66 = (v5461 >> 0x20)
   t67 = (v5463 >> (zext<64>(extract<7:0>(v5454)) & 0x3f))
   t68 = (v5430 * v5390)
   t69 = (v5470 ^ v5448)
   t70 = (v5481 * v5437)
   t71 = (v5488 ^ v5477)
   t72 = (v5501 ^ v5499)
   t73 = (v5503 * v5499)
   t74 = (v5514 >> 0x3c)
   t75 = (v5523 >> 0x20)
   t76 = (v5525 >> (zext<64>(extract<7:0>(v5516)) & 0x3f))
   t77 = (v5539 ^ v5492)
   t78 = (v5532 ^ v5510)
   t79 = (v5548 * v5499)
   t80 = (v5555 ^ v5477)
   t81 = (v5566 ^ v5559)
   t82 = (v5600 - v5592)
   t83 = (v5568 | v5541)
   t84 = concat(0xd26e1a, ((v5632 == 1) ? 0x1 : 0x0))
   t85 = (v5645 ^ v5643)
   t86 = (v5660 * v5643)
   t87 = (v5671 >> 0x3c)
   t88 = (v5680 >> 0x20)
   t89 = (v5682 >> (zext<64>(extract<7:0>(v5673)) & 0x3f))
   t90 = (v5689 ^ v5667)
   t91 = (v5696 * v5643)
   t92 = (v5703 ^ v5477)
   t93 = concat(0x0, ((v5722 == 1) ? 0x1 : 0x0))
   t94 = (v5741 ^ v5739)
   t95 = (v5743 * v5739)
   t96 = (v5754 >> 0x3c)
   t97 = (v5763 >> 0x20)
   t98 = (v5765 >> (zext<64>(extract<7:0>(v5756)) & 0x3f))
   t99 = (v5772 ^ v5750)
  t100 = (v5779 * v5739)
  t101 = (v5786 ^ v5477)
  t102 = (v5808 - v4973)
  t103 = (v5842 + v5834)
  t104 = (v5592 + v4656)
  t105 = (v5868 + v5860)
  t106 = (v5966 | v4389)
  t107 = (v6013 * v5979)
  t108 = -(v6028)
  t109 = (v6062 - v6054)
  t110 = (v5979 - v6052)
  t111 = zext<?>(v6173)
  t112 = zext<?>(v6176)
  t113 = zext<?>(v6186)
  t114 = zext<?>(v6189)
  t115 = zext<?>(v6197)
  t116 = zext<?>(v6206)
  t117 = zext<?>(v6215)
  t118 = zext<?>(v6223)
  t119 = zext<?>(v6232)
  t120 = zext<?>(v6241)
  t121 = zext<?>(v6250)
  t122 = (v6258 >> 0x1f)
  t123 = zext<?>(v6267)
  t124 = zext<?>(v6270)
  t125 = (v6278 >> 0x1e)
  t126 = zext<?>(v6287)
  t127 = concat(0x0, (((~(v6304) & ~(v6308)) == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v6320)
  t129 = zext<?>(v6331)
  t130 = zext<?>(v6340)
  t131 = (v6341 << 0x1f)
  t132 = (v6251 | v6351)
  t133 = zext<?>(v6365)
  t134 = zext<?>(v6373)
  t135 = (v6381 >> 0x3e)
  t136 = (v6390 >> 0x3d)
  t137 = concat(extract<63:8>(v6392), (extract<7:0>(v6392) & 0x2))
  t138 = zext<?>(v6406)
  t139 = concat(extract<63:8>(v6407), ((v6412 == 1) ? 0x1 : 0x0))
  t140 = concat(0x0, ((((~(v6304) & ~(v6308)) == 1) ? 0x1 : 0x0) & ((v6412 == 1) ? 0x1 : 0x0)))
  t141 = concat(extract<63:8>(v6407), (((~(v6425) & ~(v6429)) == 1) ? 0x1 : 0x0))
  t142 = concat(extract<63:8>(v6407), ((((~(v6425) & ~(v6429)) == 1) ? 0x1 : 0x0) | ((((~(v6304) & ~(v6308)) == 1) ? 0x1 : 0x0) & ((v6412 == 1) ? 0x1 : 0x0))))
  t143 = concat(extract<63:8>(v6407), (((((~(v6425) & ~(v6429)) == 1) ? 0x1 : 0x0) | ((((~(v6304) & ~(v6308)) == 1) ? 0x1 : 0x0) & ((v6412 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6392) & 0x2)))
  t144 = concat(extract<63:8>(v6383), (extract<7:0>(v6383) + zext<?>(v6449)))
  t145 = concat(extract<63:8>(v6407), ~((((((~(v6425) & ~(v6429)) == 1) ? 0x1 : 0x0) | ((((~(v6304) & ~(v6308)) == 1) ? 0x1 : 0x0) & ((v6412 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6392) & 0x2))))
  t146 = concat(extract<63:8>(v6407), (~((((((~(v6425) & ~(v6429)) == 1) ? 0x1 : 0x0) | ((((~(v6304) & ~(v6308)) == 1) ? 0x1 : 0x0) & ((v6412 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6392) & 0x2))) + (extract<7:0>(v6383) + zext<?>(v6449))))
  t147 = (v6473 & v6358)
  t148 = zext<?>(v6483)
  t149 = (v6484 << 0x3e)
  t150 = (v6475 | v6486)
  t151 = (v6511 - v6493)
  t152 = (v6521 * v6502)
  t153 = (v6493 + v6523)
  t154 = zext<?>(v6537)
  t155 = zext<?>(v6540)
  t156 = zext<?>(v6550)
  t157 = zext<?>(v6553)
  t158 = zext<?>(v6561)
  t159 = zext<?>(v6570)
  t160 = zext<?>(v6579)
  t161 = zext<?>(v6587)
  t162 = zext<?>(v6596)
  t163 = zext<?>(v6605)
  t164 = zext<?>(v6614)
  t165 = (v6622 >> 0x1d)
  t166 = zext<?>(v6631)
  t167 = zext<?>(v6634)
  t168 = (v6642 >> 0x1c)
  t169 = zext<?>(v6651)
  t170 = concat(0x0, (((~(v6668) & ~(v6672)) == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v6684)
  t172 = zext<?>(v6695)
  t173 = zext<?>(v6704)
  t174 = (v6705 << 0x1d)
  t175 = (v6615 | v6715)
  t176 = zext<?>(v6729)
  t177 = (v6737 >> 0x3a)
  t178 = (v6171 >> 0x39)
  t179 = concat(extract<63:8>(v6746), (extract<7:0>(v6746) & 0x15))
  t180 = zext<?>(v6760)
  t181 = zext<?>(v6768)
  t182 = concat(extract<63:8>(v6769), ((v6774 == 1) ? 0x1 : 0x0))
  t183 = concat(0x0, ((((~(v6668) & ~(v6672)) == 1) ? 0x1 : 0x0) & ((v6774 == 1) ? 0x1 : 0x0)))
  t184 = concat(extract<63:8>(v6730), (((~(v6787) & ~(v6791)) == 1) ? 0x1 : 0x0))
  t185 = concat(extract<63:8>(v6730), ((((~(v6787) & ~(v6791)) == 1) ? 0x1 : 0x0) | ((((~(v6668) & ~(v6672)) == 1) ? 0x1 : 0x0) & ((v6774 == 1) ? 0x1 : 0x0))))
  t186 = concat(extract<63:8>(v6730), (((((~(v6787) & ~(v6791)) == 1) ? 0x1 : 0x0) | ((((~(v6668) & ~(v6672)) == 1) ? 0x1 : 0x0) & ((v6774 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6746) & 0x15)))
  t187 = concat(extract<63:8>(v6739), (extract<7:0>(v6739) + zext<?>(v6812)))
  t188 = concat(extract<63:8>(v6739), ((extract<7:0>(v6739) + zext<?>(v6812)) - (((((~(v6787) & ~(v6791)) == 1) ? 0x1 : 0x0) | ((((~(v6668) & ~(v6672)) == 1) ? 0x1 : 0x0) & ((v6774 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6746) & 0x15))))
  t189 = concat(extract<63:8>(v6739), (((extract<7:0>(v6739) + zext<?>(v6812)) - (((((~(v6787) & ~(v6791)) == 1) ? 0x1 : 0x0) | ((((~(v6668) & ~(v6672)) == 1) ? 0x1 : 0x0) & ((v6774 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6746) & 0x15))) + 0xa))
  t190 = zext<?>(v6843)
  t191 = (v6844 << 0x3a)
  t192 = (v6722 & v6853)
  t193 = (v6855 - v6527)
  t194 = (v6862 + v6846)
  t195 = (v6513 - v6882)
  t196 = (v6898 * v6509)
  t197 = (v6900 - v6527)
  t198 = (v6987 - v6980)
  t199 = (v6997 + v6989)
  t200 = (v7060 + v7054)
  t201 = (v7085 - v7078)
  t202 = (v7087 + v7095)
  t203 = (v7097 * v6502)
  t204 = (v7095 - v7099)
  t205 = (v7396 - v7078)
  t206 = (v7388 + v7087)
  t207 = (v7430 * v4708)
  t208 = (v7432 + v7398)
  t209 = (v7099 + v7078)
  t210 = (v7504 + v7496)
  t211 = (v7656 | v7658)
  t212 = (v7669 | v7660)
  t213 = (v7708 * v7701)
  t214 = (v7714 + v7710)
  t215 = (v7716 * v4721)
  t216 = (v7739 * v7701)
  t217 = (v7745 + v7741)
  t218 = (v7747 * v4734)
  t219 = (v7770 * v7701)
  t220 = (v7776 + v7772)
  t221 = (v7801 * v7701)
  t222 = (v7807 + v7803)
  t223 = (v7809 * v4747)
  t224 = concat(0x0, (((v4529 == 0) ? 0x1 : 0x0) | ((v4627 == 0) ? 0x1 : 0x0)))
  t225 = concat(0x0, (((v4442 == 0) ? 0x1 : 0x0) | (((v4529 == 0) ? 0x1 : 0x0) | ((v4627 == 0) ? 0x1 : 0x0))))
  t226 = concat(0x0, ((((v4442 == 0) ? 0x1 : 0x0) | (((v4529 == 0) ? 0x1 : 0x0) | ((v4627 == 0) ? 0x1 : 0x0))) & 0x9c))
  t227 = zext<?>(v7890)
  t228 = (v7909 * v7881)
  t229 = zext<?>(v7986)
  t230 = zext<?>(v7989)
  t231 = (v7990 + v7990)
  t232 = (v8005 + v7984)
  t233 = (v8007 - v7997)
  t234 = (v8025 * v8027)
  t235 = (v8035 * v8033)
  t236 = (v8045 & v8043)
  t237 = (v8015 & v8043)
  t238 = (v8061 >> 0x22)
  t239 = (v7984 >> 0x21)
  t240 = zext<?>(v8077)
  t241 = zext<?>(v8093)
  t242 = (v8017 & v8043)
  t243 = zext<?>(v8117)
  t244 = zext<?>(v8137)
  t245 = (v8138 << 0x22)
  t246 = (v8146 | v8102)
  t247 = (v8160 * v8153)
  t248 = (v8153 + v8039)
  t249 = (v8180 - v8176)
  t250 = (v8182 + v8162)
  t251 = (v8190 * v8198)
  t252 = (v8200 + v8176)
  t253 = (v8039 - v8204)
  t254 = (v8214 + v8221)
  t255 = (v8251 * v8037)
  t256 = (v8258 - v8204)
  t257 = (v8298 + v8290)
  t258 = (v8308 * v8037)
  t259 = (v8029 + v8204)
  t260 = (v8310 - v8204)
  t261 = (v8411 - v8409)
  t262 = (v8421 + v8413)
  t263 = (v8423 * v8198)
  t264 = (v8431 + v8409)
  t265 = (v8443 - v8435)
  t266 = (v8453 + v8445)
  t267 = (v8467 - v8435)
  t268 = (v8487 + v8485)
  t269 = (v8435 + v4656)
  t270 = (v8513 + v8505)
  t271 = (v8584 * v8198)
  t272 = (v8574 - v8592)
  t273 = (v8604 + v8596)
  t274 = (v8626 + v8618)
  t275 = (v8648 + v8640)
  t276 = (v8670 + v8662)
  t277 = (v8692 + v8592)
  t278 = (v8740 + v8732)
  t279 = (v8742 + v5895)
  t280 = zext<?>(v9566)
  t281 = zext<?>(v9643)
  t282 = zext<?>(v9720)
  t283 = zext<?>(v9873)
  t284 = zext<?>(v10102)
  t285 = zext<?>(v10141)
  t286 = zext<?>(v10218)
  t287 = zext<?>(v10333)
  t288 = zext<?>(v10372)
  t289 = zext<?>(v10411)
  t290 = (v10727 ^ v10567)
  t291 = zext<?>(v11616)
  t292 = zext<?>(v11769)
  t293 = zext<?>(v11922)
  t294 = zext<?>(v12151)
  t295 = zext<?>(v12190)
  t296 = zext<?>(v12267)
  t297 = zext<?>(v12382)
  t298 = zext<?>(v12421)
  t299 = extract<63:56>(v2048)
  t300 = extract<55:48>(v2048)
  t301 = extract<47:40>(v2048)
  t302 = extract<39:32>(v2048)
  t303 = extract<31:24>(v2048)
  t304 = extract<23:16>(v2048)
  t305 = extract<15:8>(v2048)
  t306 = extract<63:56>(v2050)
  t307 = extract<55:48>(v2050)
  t308 = extract<47:40>(v2050)
  t309 = extract<39:32>(v2050)
  t310 = extract<31:24>(v2050)
  t311 = extract<23:16>(v2050)
  t312 = extract<15:8>(v2050)
  t313 = extract<63:56>(v2054)
  t314 = extract<55:48>(v2054)
  t315 = extract<47:40>(v2054)
  t316 = extract<39:32>(v2054)
  t317 = extract<31:24>(v2054)
  t318 = extract<23:16>(v2054)
  t319 = extract<15:8>(v2054)
  t320 = extract<63:56>(v2058)
  t321 = extract<55:48>(v2058)
  t322 = extract<47:40>(v2058)
  t323 = extract<39:32>(v2058)
  t324 = extract<31:24>(v2058)
  t325 = extract<23:16>(v2058)
  t326 = extract<15:8>(v2058)
  t327 = extract<63:56>(v2056)
  t328 = extract<55:48>(v2056)
  t329 = extract<47:40>(v2056)
  t330 = extract<39:32>(v2056)
  t331 = extract<31:24>(v2056)
  t332 = extract<23:16>(v2056)
  t333 = extract<15:8>(v2056)
  t334 = extract<63:56>(v2051)
  t335 = extract<55:48>(v2051)
  t336 = extract<47:40>(v2051)
  t337 = extract<39:32>(v2051)
  t338 = extract<31:24>(v2051)
  t339 = extract<23:16>(v2051)
  t340 = extract<15:8>(v2051)
  t341 = extract<63:56>(v2053)
  t342 = extract<55:48>(v2053)
  t343 = extract<47:40>(v2053)
  t344 = extract<39:32>(v2053)
  t345 = extract<31:24>(v2053)
  t346 = extract<23:16>(v2053)
  t347 = extract<15:8>(v2053)
  t348 = extract<63:56>(v2055)
  t349 = extract<55:48>(v2055)
  t350 = extract<47:40>(v2055)
  t351 = extract<39:32>(v2055)
  t352 = extract<31:24>(v2055)
  t353 = extract<23:16>(v2055)
  t354 = extract<15:8>(v2055)
  t355 = extract<63:56>(v2057)
  t356 = extract<55:48>(v2057)
  t357 = extract<47:40>(v2057)
  t358 = extract<39:32>(v2057)
  t359 = extract<31:24>(v2057)
  t360 = extract<23:16>(v2057)
  t361 = extract<15:8>(v2057)
  t362 = extract<63:56>(v2403)
  t363 = extract<55:48>(v2403)
  t364 = extract<47:40>(v2403)
  t365 = extract<39:32>(v2403)
  t366 = extract<31:24>(v2403)
  t367 = extract<23:16>(v2403)
  t368 = extract<15:8>(v2403)
  t369 = extract<63:56>(v2059)
  t370 = extract<55:48>(v2059)
  t371 = extract<47:40>(v2059)
  t372 = extract<39:32>(v2059)
  t373 = extract<31:24>(v2059)
  t374 = extract<23:16>(v2059)
  t375 = extract<15:8>(v2059)
  t376 = extract<63:56>(v2049)
  t377 = extract<55:48>(v2049)
  t378 = extract<47:40>(v2049)
  t379 = extract<39:32>(v2049)
  t380 = extract<31:24>(v2049)
  t381 = extract<23:16>(v2049)
  t382 = extract<15:8>(v2049)
  t383 = extract<63:56>(v4253)
  t384 = extract<55:48>(v4253)
  t385 = extract<47:40>(v4253)
  t386 = extract<39:32>(v4253)
  t387 = extract<31:24>(v4253)
  t388 = extract<23:16>(v4253)
  t389 = extract<15:8>(v4253)
  t390 = extract<63:56>(v4669)
  t391 = extract<55:48>(v4669)
  t392 = extract<47:40>(v4669)
  t393 = extract<39:32>(v4669)
  t394 = extract<31:24>(v4669)
  t395 = extract<23:16>(v4669)
  t396 = extract<15:8>(v4669)
  t397 = extract<63:56>(v4682)
  t398 = extract<55:48>(v4682)
  t399 = extract<47:40>(v4682)
  t400 = extract<39:32>(v4682)
  t401 = extract<31:24>(v4682)
  t402 = extract<23:16>(v4682)
  t403 = extract<15:8>(v4682)
  t404 = extract<63:56>(v4695)
  t405 = extract<55:48>(v4695)
  t406 = extract<47:40>(v4695)
  t407 = extract<39:32>(v4695)
  t408 = extract<31:24>(v4695)
  t409 = extract<23:16>(v4695)
  t410 = extract<15:8>(v4695)
  t411 = extract<63:56>(v4708)
  t412 = extract<55:48>(v4708)
  t413 = extract<47:40>(v4708)
  t414 = extract<39:32>(v4708)
  t415 = extract<31:24>(v4708)
  t416 = extract<23:16>(v4708)
  t417 = extract<15:8>(v4708)
  t418 = extract<63:56>(v4721)
  t419 = extract<55:48>(v4721)
  t420 = extract<47:40>(v4721)
  t421 = extract<39:32>(v4721)
  t422 = extract<31:24>(v4721)
  t423 = extract<23:16>(v4721)
  t424 = extract<15:8>(v4721)
  t425 = extract<63:56>(v4734)
  t426 = extract<55:48>(v4734)
  t427 = extract<47:40>(v4734)
  t428 = extract<39:32>(v4734)
  t429 = extract<31:24>(v4734)
  t430 = extract<23:16>(v4734)
  t431 = extract<15:8>(v4734)
  t432 = extract<63:56>(v4747)
  t433 = extract<55:48>(v4747)
  t434 = extract<47:40>(v4747)
  t435 = extract<39:32>(v4747)
  t436 = extract<31:24>(v4747)
  t437 = extract<23:16>(v4747)
  t438 = extract<15:8>(v4747)
  t439 = extract<63:56>(v4760)
  t440 = extract<55:48>(v4760)
  t441 = extract<47:40>(v4760)
  t442 = extract<39:32>(v4760)
  t443 = extract<31:24>(v4760)
  t444 = extract<23:16>(v4760)
  t445 = extract<15:8>(v4760)
  t446 = extract<63:56>(v4773)
  t447 = extract<55:48>(v4773)
  t448 = extract<47:40>(v4773)
  t449 = extract<39:32>(v4773)
  t450 = extract<31:24>(v4773)
  t451 = extract<23:16>(v4773)
  t452 = extract<15:8>(v4773)
  t453 = (extract<31:0>(v4811) & 0x1)
  t454 = extract<63:56>(v4814)
  t455 = extract<55:48>(v4814)
  t456 = extract<47:40>(v4814)
  t457 = extract<39:32>(v4814)
  t458 = extract<31:24>(v4813)
  t459 = extract<23:16>(v4813)
  t460 = extract<15:8>(v4813)
  t461 = extract<63:56>(v4883)
  t462 = extract<55:48>(v4883)
  t463 = extract<47:40>(v4883)
  t464 = extract<39:32>(v4883)
  t465 = extract<31:24>(v4883)
  t466 = extract<23:16>(v4883)
  t467 = extract<15:8>(v4883)
  t468 = extract<63:56>(v4786)
  t469 = extract<55:48>(v4786)
  t470 = extract<47:40>(v4786)
  t471 = extract<39:32>(v4786)
  t472 = extract<31:24>(v4786)
  t473 = extract<23:16>(v4786)
  t474 = extract<15:8>(v4786)
  t475 = (v5707 - v5714)
  t476 = extract<63:56>(v5790)
  t477 = extract<55:48>(v5790)
  t478 = extract<47:40>(v5790)
  t479 = extract<39:32>(v5790)
  t480 = extract<31:24>(v5790)
  t481 = extract<23:16>(v5790)
  t482 = extract<15:8>(v5790)
  t483 = extract<63:56>(v5895)
  t484 = extract<55:48>(v5895)
  t485 = extract<47:40>(v5895)
  t486 = extract<39:32>(v5895)
  t487 = extract<31:24>(v5895)
  t488 = extract<23:16>(v5895)
  t489 = extract<15:8>(v5895)
  t490 = extract<63:56>(v5975)
  t491 = extract<55:48>(v5975)
  t492 = extract<47:40>(v5975)
  t493 = extract<39:32>(v5975)
  t494 = extract<31:24>(v5975)
  t495 = extract<23:16>(v5975)
  t496 = extract<15:8>(v5975)
  t497 = extract<63:56>(v6150)
  t498 = extract<55:48>(v6150)
  t499 = extract<47:40>(v6150)
  t500 = extract<39:32>(v6150)
  t501 = extract<31:24>(v6150)
  t502 = extract<23:16>(v6150)
  t503 = extract<15:8>(v6150)
  t504 = extract<31:0>(v6171)
  t505 = (v6173 & 0x7fffffff)
  t506 = (v6186 & 0x3da8f24d)
  t507 = (v6189 + v6189)
  t508 = (0x3da8f24d + extract<31:0>(v6171))
  t509 = (v6206 & 0x7fffffff)
  t510 = -(v6197)
  t511 = (v6223 + extract<31:0>(v6171))
  t512 = (v6232 + 0x3da8f24d)
  t513 = (v6241 & 0x7fffffff)
  t514 = extract<31:0>(v6260)
  t515 = (v6267 & 0x7fffffff)
  t516 = (extract<31:0>(v6280) & 0x1c92dec)
  t517 = (v6250 - v6215)
  t518 = (v6215 - v6176)
  t519 = ((extract<31:0>(v6260) + 0xe496f6) + zext<?>(v6314))
  t520 = (v6320 - v6287)
  t521 = (v6331 - extract<31:0>(v6310))
  t522 = (v6340 & 0x7fffffff)
  t523 = (v6320 & 0x7fffffff)
  t524 = (v6287 | extract<31:0>(v6310))
  t525 = (v6365 - v6373)
  t526 = (v6373 - v6270)
  t527 = (~((((((~(v6425) & ~(v6429)) == 1) ? 0x1 : 0x0) | ((((~(v6304) & ~(v6308)) == 1) ? 0x1 : 0x0) & ((v6412 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6392) & 0x2))) + (extract<7:0>(v6383) + zext<?>(v6449)))
  t528 = zext<?>(v6482)
  t529 = (v6537 & 0x1fffffff)
  t530 = (v6550 & 0x84c11ed)
  t531 = (v6553 + v6553)
  t532 = (0x84c11ed + extract<31:0>(v6171))
  t533 = (v6570 & 0x1fffffff)
  t534 = -(v6561)
  t535 = (v6587 + extract<31:0>(v6171))
  t536 = (v6596 + 0x84c11ed)
  t537 = (v6605 & 0x1fffffff)
  t538 = extract<31:0>(v6624)
  t539 = (v6631 & 0x1fffffff)
  t540 = (extract<31:0>(v6644) & 0x53e244)
  t541 = (v6614 - v6579)
  t542 = (v6579 - v6540)
  t543 = ((extract<31:0>(v6624) + 0x1029f122) + zext<?>(v6678))
  t544 = (v6684 - v6651)
  t545 = (v6695 - extract<31:0>(v6674))
  t546 = (v6704 & 0x1fffffff)
  t547 = (v6684 & 0x1fffffff)
  t548 = (v6651 | extract<31:0>(v6674))
  t549 = (v6729 - v6760)
  t550 = (v6760 - v6634)
  t551 = (((extract<7:0>(v6739) + zext<?>(v6812)) - (((((~(v6787) & ~(v6791)) == 1) ? 0x1 : 0x0) | ((((~(v6668) & ~(v6672)) == 1) ? 0x1 : 0x0) & ((v6774 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6746) & 0x15))) + 0xa)
  t552 = zext<?>(v6842)
  t553 = extract<63:56>(v7306)
  t554 = extract<55:48>(v7306)
  t555 = extract<47:40>(v7306)
  t556 = extract<39:32>(v7306)
  t557 = extract<31:24>(v7306)
  t558 = extract<23:16>(v7306)
  t559 = extract<15:8>(v7306)
  t560 = extract<63:56>(v7319)
  t561 = extract<55:48>(v7319)
  t562 = extract<47:40>(v7319)
  t563 = extract<39:32>(v7319)
  t564 = extract<31:24>(v7319)
  t565 = extract<23:16>(v7319)
  t566 = extract<15:8>(v7319)
  t567 = extract<63:56>(v6968)
  t568 = extract<55:48>(v6968)
  t569 = extract<47:40>(v6968)
  t570 = extract<39:32>(v6968)
  t571 = extract<31:24>(v6968)
  t572 = extract<23:16>(v6968)
  t573 = extract<15:8>(v6968)
  t574 = extract<63:56>(v7068)
  t575 = extract<55:48>(v7068)
  t576 = extract<47:40>(v7068)
  t577 = extract<39:32>(v7068)
  t578 = extract<31:24>(v7068)
  t579 = extract<23:16>(v7068)
  t580 = extract<15:8>(v7068)
  t581 = extract<63:56>(v7520)
  t582 = extract<55:48>(v7520)
  t583 = extract<47:40>(v7520)
  t584 = extract<39:32>(v7520)
  t585 = extract<31:24>(v7520)
  t586 = extract<23:16>(v7520)
  t587 = extract<15:8>(v7520)
  t588 = extract<63:56>(v7724)
  t589 = extract<55:48>(v7724)
  t590 = extract<47:40>(v7724)
  t591 = extract<39:32>(v7724)
  t592 = extract<31:24>(v7724)
  t593 = extract<23:16>(v7724)
  t594 = extract<15:8>(v7724)
  t595 = extract<63:56>(v7755)
  t596 = extract<55:48>(v7755)
  t597 = extract<47:40>(v7755)
  t598 = extract<39:32>(v7755)
  t599 = extract<31:24>(v7755)
  t600 = extract<23:16>(v7755)
  t601 = extract<15:8>(v7755)
  t602 = extract<63:56>(v7817)
  t603 = extract<55:48>(v7817)
  t604 = extract<47:40>(v7817)
  t605 = extract<39:32>(v7817)
  t606 = extract<31:24>(v7817)
  t607 = extract<23:16>(v7817)
  t608 = extract<15:8>(v7817)
  t609 = ((((v4442 == 0) ? 0x1 : 0x0) | (((v4529 == 0) ? 0x1 : 0x0) | ((v4627 == 0) ? 0x1 : 0x0))) & 0x9c)
  t610 = zext<?>(v7889)
  t611 = extract<63:56>(v7920)
  t612 = extract<55:48>(v7920)
  t613 = extract<47:40>(v7920)
  t614 = extract<39:32>(v7920)
  t615 = extract<31:24>(v7920)
  t616 = extract<23:16>(v7920)
  t617 = extract<15:8>(v7920)
  t618 = extract<31:0>(v7984)
  t619 = (v7986 & 0xbca52b74)
  t620 = (extract<31:0>(v8070) & 0x29ac8551)
  t621 = (v8054 - v8047)
  t622 = (extract<31:0>(v8063) + zext<?>(v8087))
  t623 = (v8054 - v8102)
  t624 = (v8093 - (v8077 + zext<?>(v8111)))
  t625 = extract<63:56>(v7976)
  t626 = extract<55:48>(v7976)
  t627 = extract<47:40>(v7976)
  t628 = extract<39:32>(v7976)
  t629 = extract<31:24>(v7976)
  t630 = extract<23:16>(v7976)
  t631 = extract<15:8>(v7976)
  t632 = (v8117 + 0x34d642a8)
  t633 = extract<63:56>(v8390)
  t634 = extract<55:48>(v8390)
  t635 = extract<47:40>(v8390)
  t636 = extract<39:32>(v8390)
  t637 = extract<31:24>(v8390)
  t638 = extract<23:16>(v8390)
  t639 = extract<15:8>(v8390)
  t640 = extract<63:56>(v8527)
  t641 = extract<55:48>(v8527)
  t642 = extract<47:40>(v8527)
  t643 = extract<39:32>(v8527)
  t644 = extract<31:24>(v8527)
  t645 = extract<23:16>(v8527)
  t646 = extract<15:8>(v8527)
  t647 = extract<63:56>(v8786)
  t648 = extract<55:48>(v8786)
  t649 = extract<47:40>(v8786)
  t650 = extract<39:32>(v8786)
  t651 = extract<31:24>(v8786)
  t652 = extract<23:16>(v8786)
  t653 = extract<15:8>(v8786)
  t654 = extract<63:56>(v8792)
  t655 = extract<55:48>(v8792)
  t656 = extract<47:40>(v8792)
  t657 = extract<39:32>(v8792)
  t658 = extract<31:24>(v8792)
  t659 = extract<23:16>(v8792)
  t660 = extract<15:8>(v8792)
  t661 = extract<63:56>(v8798)
  t662 = extract<55:48>(v8798)
  t663 = extract<47:40>(v8798)
  t664 = extract<39:32>(v8798)
  t665 = extract<31:24>(v8798)
  t666 = extract<23:16>(v8798)
  t667 = extract<15:8>(v8798)
  t668 = extract<63:56>(v8806)
  t669 = extract<55:48>(v8806)
  t670 = extract<47:40>(v8806)
  t671 = extract<39:32>(v8806)
  t672 = extract<31:24>(v8806)
  t673 = extract<23:16>(v8806)
  t674 = extract<15:8>(v8806)
  t675 = extract<63:56>(v8836)
  t676 = extract<55:48>(v8836)
  t677 = extract<47:40>(v8836)
  t678 = extract<39:32>(v8836)
  t679 = extract<31:24>(v8836)
  t680 = extract<23:16>(v8836)
  t681 = extract<15:8>(v8836)
  t682 = extract<63:56>(v8816)
  t683 = extract<55:48>(v8816)
  t684 = extract<47:40>(v8816)
  t685 = extract<39:32>(v8816)
  t686 = extract<31:24>(v8816)
  t687 = extract<23:16>(v8816)
  t688 = extract<15:8>(v8816)
  t689 = extract<63:56>(v8820)
  t690 = extract<55:48>(v8820)
  t691 = extract<47:40>(v8820)
  t692 = extract<39:32>(v8820)
  t693 = extract<31:24>(v8820)
  t694 = extract<23:16>(v8820)
  t695 = extract<15:8>(v8820)
  t696 = extract<63:56>(v8822)
  t697 = extract<55:48>(v8822)
  t698 = extract<47:40>(v8822)
  t699 = extract<39:32>(v8822)
  t700 = extract<31:24>(v8822)
  t701 = extract<23:16>(v8822)
  t702 = extract<15:8>(v8822)
  t703 = extract<63:56>(v8828)
  t704 = extract<55:48>(v8828)
  t705 = extract<47:40>(v8828)
  t706 = extract<39:32>(v8828)
  t707 = extract<31:24>(v8828)
  t708 = extract<23:16>(v8828)
  t709 = extract<15:8>(v8828)
  t710 = extract<63:56>(v9208)
  t711 = extract<55:48>(v9208)
  t712 = extract<47:40>(v9208)
  t713 = extract<39:32>(v9208)
  t714 = extract<31:24>(v9208)
  t715 = extract<23:16>(v9208)
  t716 = extract<15:8>(v9208)
  t717 = extract<63:56>(v8838)
  t718 = extract<55:48>(v8838)
  t719 = extract<47:40>(v8838)
  t720 = extract<39:32>(v8838)
  t721 = extract<31:24>(v8838)
  t722 = extract<23:16>(v8838)
  t723 = extract<15:8>(v8838)
  t724 = extract<63:56>(v8842)
  t725 = extract<55:48>(v8842)
  t726 = extract<47:40>(v8842)
  t727 = extract<39:32>(v8842)
  t728 = extract<31:24>(v8842)
  t729 = extract<23:16>(v8842)
  t730 = extract<15:8>(v8842)
  t731 = concat(v8899, v8900, v8901, v8902, v8903, v8904, v8905, v8906, v8880, v8881, v8882, v8883, v8884, v8885, v8886, v8887)
  t732 = concat(v8929, v8930, v8931, v8932, v8933, v8934, v8935, v8936, v8910, v8911, v8912, v8913, v8914, v8915, v8916, v8917)
  t733 = concat(v8970, v8971, v8972, v8973, v8974, v8975, v8976, v8977, v8959, v8960, v8961, v8962, v8963, v8964, v8965, v8966)
  t734 = concat(v9076, v9077, v9078, v9079, v9080, v9081, v9082, v9083, v9038, v9039, v9040, v9041, v9042, v9043, v9044, v9045)
  t735 = concat(v9266, v9267, v9268, v9269, v9270, v9271, v9272, v9273, v9255, v9256, v9257, v9258, v9259, v9260, v9261, v9262)
  t736 = concat(v9288, v9289, v9290, v9291, v9292, v9293, v9294, v9295, v9277, v9278, v9279, v9280, v9281, v9282, v9283, v9284)
  t737 = concat(v9329, v9330, v9331, v9332, v9333, v9334, v9335, v9336, v9310, v9311, v9312, v9313, v9314, v9315, v9316, v9317)
  t738 = concat(v9389, v9390, v9391, v9392, v9393, v9394, v9395, v9396, v9370, v9371, v9372, v9373, v9374, v9375, v9376, v9377)
  t739 = concat(v9419, v9420, v9421, v9422, v9423, v9424, v9425, v9426, v9400, v9401, v9402, v9403, v9404, v9405, v9406, v9407)
  t740 = concat(v9430, v9431, v9432, v9433, v9434, v9435, v9436, v9437, v9411, v9412, v9413, v9414, v9415, v9416, v9417, v9418)
  t741 = extract<63:56>(v10559)
  t742 = extract<55:48>(v10559)
  t743 = extract<47:40>(v10559)
  t744 = extract<39:32>(v10559)
  t745 = extract<31:24>(v10559)
  t746 = extract<23:16>(v10559)
  t747 = extract<15:8>(v10559)
  t748 = extract<63:56>(v10549)
  t749 = extract<55:48>(v10549)
  t750 = extract<47:40>(v10549)
  t751 = extract<39:32>(v10549)
  t752 = extract<31:24>(v10549)
  t753 = extract<23:16>(v10549)
  t754 = extract<15:8>(v10549)
  t755 = extract<63:56>(v10557)
  t756 = extract<55:48>(v10557)
  t757 = extract<47:40>(v10557)
  t758 = extract<39:32>(v10557)
  t759 = extract<31:24>(v10557)
  t760 = extract<23:16>(v10557)
  t761 = extract<15:8>(v10557)
  t762 = extract<63:56>(v10551)
  t763 = extract<55:48>(v10551)
  t764 = extract<47:40>(v10551)
  t765 = extract<39:32>(v10551)
  t766 = extract<31:24>(v10551)
  t767 = extract<23:16>(v10551)
  t768 = extract<15:8>(v10551)
  t769 = extract<63:56>(v10565)
  t770 = extract<55:48>(v10565)
  t771 = extract<47:40>(v10565)
  t772 = extract<39:32>(v10565)
  t773 = extract<31:24>(v10565)
  t774 = extract<23:16>(v10565)
  t775 = extract<15:8>(v10565)
  t776 = extract<63:56>(v10561)
  t777 = extract<55:48>(v10561)
  t778 = extract<47:40>(v10561)
  t779 = extract<39:32>(v10561)
  t780 = extract<31:24>(v10561)
  t781 = extract<23:16>(v10561)
  t782 = extract<15:8>(v10561)
  t783 = extract<63:56>(v10563)
  t784 = extract<55:48>(v10563)
  t785 = extract<47:40>(v10563)
  t786 = extract<39:32>(v10563)
  t787 = extract<31:24>(v10563)
  t788 = extract<23:16>(v10563)
  t789 = extract<15:8>(v10563)
  t790 = extract<63:56>(v10729)
  t791 = extract<55:48>(v10729)
  t792 = extract<47:40>(v10729)
  t793 = extract<39:32>(v10729)
  t794 = extract<31:24>(v10729)
  t795 = extract<23:16>(v10729)
  t796 = extract<15:8>(v10729)
  t797 = extract<63:56>(v10567)
  t798 = extract<55:48>(v10567)
  t799 = extract<47:40>(v10567)
  t800 = extract<39:32>(v10567)
  t801 = extract<31:24>(v10567)
  t802 = extract<23:16>(v10567)
  t803 = extract<15:8>(v10567)
  t804 = extract<63:56>(v10545)
  t805 = extract<55:48>(v10545)
  t806 = extract<47:40>(v10545)
  t807 = extract<39:32>(v10545)
  t808 = extract<31:24>(v10545)
  t809 = extract<23:16>(v10545)
  t810 = extract<15:8>(v10545)
  t811 = extract<63:56>(v10836)
  t812 = extract<55:48>(v10836)
  t813 = extract<47:40>(v10836)
  t814 = extract<39:32>(v10836)
  t815 = extract<31:24>(v10836)
  t816 = extract<23:16>(v10836)
  t817 = extract<15:8>(v10836)
  t818 = extract<63:56>(v10848)
  t819 = extract<55:48>(v10848)
  t820 = extract<47:40>(v10848)
  t821 = extract<39:32>(v10848)
  t822 = extract<31:24>(v10848)
  t823 = extract<23:16>(v10848)
  t824 = extract<15:8>(v10848)
  t825 = extract<63:56>(v10856)
  t826 = extract<55:48>(v10856)
  t827 = extract<47:40>(v10856)
  t828 = extract<39:32>(v10856)
  t829 = extract<31:24>(v10856)
  t830 = extract<23:16>(v10856)
  t831 = extract<15:8>(v10856)
  t832 = extract<63:56>(v10886)
  t833 = extract<55:48>(v10886)
  t834 = extract<47:40>(v10886)
  t835 = extract<39:32>(v10886)
  t836 = extract<31:24>(v10886)
  t837 = extract<23:16>(v10886)
  t838 = extract<15:8>(v10886)
  t839 = extract<63:56>(v10866)
  t840 = extract<55:48>(v10866)
  t841 = extract<47:40>(v10866)
  t842 = extract<39:32>(v10866)
  t843 = extract<31:24>(v10866)
  t844 = extract<23:16>(v10866)
  t845 = extract<15:8>(v10866)
  t846 = extract<63:56>(v10870)
  t847 = extract<55:48>(v10870)
  t848 = extract<47:40>(v10870)
  t849 = extract<39:32>(v10870)
  t850 = extract<31:24>(v10870)
  t851 = extract<23:16>(v10870)
  t852 = extract<15:8>(v10870)
  t853 = extract<63:56>(v10878)
  t854 = extract<55:48>(v10878)
  t855 = extract<47:40>(v10878)
  t856 = extract<39:32>(v10878)
  t857 = extract<31:24>(v10878)
  t858 = extract<23:16>(v10878)
  t859 = extract<15:8>(v10878)
  t860 = extract<63:56>(v11258)
  t861 = extract<55:48>(v11258)
  t862 = extract<47:40>(v11258)
  t863 = extract<39:32>(v11258)
  t864 = extract<31:24>(v11258)
  t865 = extract<23:16>(v11258)
  t866 = extract<15:8>(v11258)
  t867 = extract<63:56>(v10888)
  t868 = extract<55:48>(v10888)
  t869 = extract<47:40>(v10888)
  t870 = extract<39:32>(v10888)
  t871 = extract<31:24>(v10888)
  t872 = extract<23:16>(v10888)
  t873 = extract<15:8>(v10888)
  t874 = concat(v10949, v10950, v10951, v10952, v10953, v10954, v10955, v10956, v10930, v10931, v10932, v10933, v10934, v10935, v10936, v10937)
  t875 = concat(v11020, v11021, v11022, v11023, v11024, v11025, v11026, v11027, v11009, v11010, v11011, v11012, v11013, v11014, v11015, v11016)
  t876 = concat(v11126, v11127, v11128, v11129, v11130, v11131, v11132, v11133, v11088, v11089, v11090, v11091, v11092, v11093, v11094, v11095)
  t877 = concat(v11316, v11317, v11318, v11319, v11320, v11321, v11322, v11323, v11305, v11306, v11307, v11308, v11309, v11310, v11311, v11312)
  t878 = concat(v11338, v11339, v11340, v11341, v11342, v11343, v11344, v11345, v11327, v11328, v11329, v11330, v11331, v11332, v11333, v11334)
  t879 = concat(v11379, v11380, v11381, v11382, v11383, v11384, v11385, v11386, v11360, v11361, v11362, v11363, v11364, v11365, v11366, v11367)
  t880 = concat(v11439, v11440, v11441, v11442, v11443, v11444, v11445, v11446, v11420, v11421, v11422, v11423, v11424, v11425, v11426, v11427)
  t881 = concat(v11469, v11470, v11471, v11472, v11473, v11474, v11475, v11476, v11450, v11451, v11452, v11453, v11454, v11455, v11456, v11457)
  t882 = extract<63:56>(v12599)
  t883 = extract<55:48>(v12599)
  t884 = extract<47:40>(v12599)
  t885 = extract<39:32>(v12599)
  t886 = extract<31:24>(v12599)
  t887 = extract<23:16>(v12599)
  t888 = extract<15:8>(v12599)
  t889 = extract<63:56>(v12607)
  t890 = extract<55:48>(v12607)
  t891 = extract<47:40>(v12607)
  t892 = extract<39:32>(v12607)
  t893 = extract<31:24>(v12607)
  t894 = extract<23:16>(v12607)
  t895 = extract<15:8>(v12607)
  t896 = extract<63:56>(v12601)
  t897 = extract<55:48>(v12601)
  t898 = extract<47:40>(v12601)
  t899 = extract<39:32>(v12601)
  t900 = extract<31:24>(v12601)
  t901 = extract<23:16>(v12601)
  t902 = extract<15:8>(v12601)
  t903 = extract<63:56>(v12615)
  t904 = extract<55:48>(v12615)
  t905 = extract<47:40>(v12615)
  t906 = extract<39:32>(v12615)
  t907 = extract<31:24>(v12615)
  t908 = extract<23:16>(v12615)
  t909 = extract<15:8>(v12615)
  t910 = extract<63:56>(v12611)
  t911 = extract<55:48>(v12611)
  t912 = extract<47:40>(v12611)
  t913 = extract<39:32>(v12611)
  t914 = extract<31:24>(v12611)
  t915 = extract<23:16>(v12611)
  t916 = extract<15:8>(v12611)
  t917 = extract<63:56>(v12613)
  t918 = extract<55:48>(v12613)
  t919 = extract<47:40>(v12613)
  t920 = extract<39:32>(v12613)
  t921 = extract<31:24>(v12613)
  t922 = extract<23:16>(v12613)
  t923 = extract<15:8>(v12613)
  t924 = extract<63:56>(v12593)
  t925 = extract<55:48>(v12593)
  t926 = extract<47:40>(v12593)
  t927 = extract<39:32>(v12593)
  t928 = extract<31:24>(v12593)
  t929 = extract<23:16>(v12593)
  t930 = extract<15:8>(v12593)
  t931 = extract<63:56>(v12915)
  t932 = extract<55:48>(v12915)
  t933 = extract<47:40>(v12915)
  t934 = extract<39:32>(v12915)
  t935 = extract<31:24>(v12915)
  t936 = extract<23:16>(v12915)
  t937 = extract<15:8>(v12915)
  t938 = extract<63:56>(v12923)
  t939 = extract<55:48>(v12923)
  t940 = extract<47:40>(v12923)
  t941 = extract<39:32>(v12923)
  t942 = extract<31:24>(v12923)
  t943 = extract<23:16>(v12923)
  t944 = extract<15:8>(v12923)
  t945 = extract<63:56>(v12933)
  t946 = extract<55:48>(v12933)
  t947 = extract<47:40>(v12933)
  t948 = extract<39:32>(v12933)
  t949 = extract<31:24>(v12933)
  t950 = extract<23:16>(v12933)
  t951 = extract<15:8>(v12933)
  t952 = extract<63:56>(v14346)
  t953 = extract<55:48>(v14346)
  t954 = extract<47:40>(v14346)
  t955 = extract<39:32>(v14346)
  t956 = extract<31:24>(v14346)
  t957 = extract<23:16>(v14346)
  t958 = extract<15:8>(v14346)
  t959 = extract<63:56>(v14662)
  t960 = extract<55:48>(v14662)
  t961 = extract<47:40>(v14662)
  t962 = extract<39:32>(v14662)
  t963 = extract<31:24>(v14662)
  t964 = extract<23:16>(v14662)
  t965 = extract<15:8>(v14662)
  t966 = extract<63:56>(v14978)
  t967 = extract<55:48>(v14978)
  t968 = extract<47:40>(v14978)
  t969 = extract<39:32>(v14978)
  t970 = extract<31:24>(v14978)
  t971 = extract<23:16>(v14978)
  t972 = extract<15:8>(v14978)
  t973 = extract<63:56>(v15294)
  t974 = extract<55:48>(v15294)
  t975 = extract<47:40>(v15294)
  t976 = extract<39:32>(v15294)
  t977 = extract<31:24>(v15294)
  t978 = extract<23:16>(v15294)
  t979 = extract<15:8>(v15294)
  t980 = extract<63:56>(v15610)
  t981 = extract<55:48>(v15610)
  t982 = extract<47:40>(v15610)
  t983 = extract<39:32>(v15610)
  t984 = extract<31:24>(v15610)
  t985 = extract<23:16>(v15610)
  t986 = extract<15:8>(v15610)
  t987 = extract<63:56>(v15926)
  t988 = extract<55:48>(v15926)
  t989 = extract<47:40>(v15926)
  t990 = extract<39:32>(v15926)
  t991 = extract<31:24>(v15926)
  t992 = extract<23:16>(v15926)
  t993 = extract<15:8>(v15926)
  t994 = extract<63:56>(v16242)
  t995 = extract<55:48>(v16242)
  t996 = extract<47:40>(v16242)
  t997 = extract<39:32>(v16242)
  t998 = extract<31:24>(v16242)
  t999 = extract<23:16>(v16242)
  t1000 = extract<15:8>(v16242)
  t1001 = extract<63:56>(v16558)
  t1002 = extract<55:48>(v16558)
  t1003 = extract<47:40>(v16558)
  t1004 = extract<39:32>(v16558)
  t1005 = extract<31:24>(v16558)
  t1006 = extract<23:16>(v16558)
  t1007 = extract<15:8>(v16558)
  t1008 = extract<63:56>(v16874)
  t1009 = extract<55:48>(v16874)
  t1010 = extract<47:40>(v16874)
  t1011 = extract<39:32>(v16874)
  t1012 = extract<31:24>(v16874)
  t1013 = extract<23:16>(v16874)
  t1014 = extract<15:8>(v16874)
  t1015 = extract<63:56>(v17190)
  t1016 = extract<55:48>(v17190)
  t1017 = extract<47:40>(v17190)
  t1018 = extract<39:32>(v17190)
  t1019 = extract<31:24>(v17190)
  t1020 = extract<23:16>(v17190)
  t1021 = extract<15:8>(v17190)
  t1022 = extract<63:56>(v17506)
  t1023 = extract<55:48>(v17506)
  t1024 = extract<47:40>(v17506)
  t1025 = extract<39:32>(v17506)
  t1026 = extract<31:24>(v17506)
  t1027 = extract<23:16>(v17506)
  t1028 = extract<15:8>(v17506)
  t1029 = extract<63:56>(v17822)
  t1030 = extract<55:48>(v17822)
  t1031 = extract<47:40>(v17822)
  t1032 = extract<39:32>(v17822)
  t1033 = extract<31:24>(v17822)
  t1034 = extract<23:16>(v17822)
  t1035 = extract<15:8>(v17822)
  t1036 = extract<63:56>(v18138)
  t1037 = extract<55:48>(v18138)
  t1038 = extract<47:40>(v18138)
  t1039 = extract<39:32>(v18138)
  t1040 = extract<31:24>(v18138)
  t1041 = extract<23:16>(v18138)
  t1042 = extract<15:8>(v18138)
  t1043 = extract<63:56>(v18454)
  t1044 = extract<55:48>(v18454)
  t1045 = extract<47:40>(v18454)
  t1046 = extract<39:32>(v18454)
  t1047 = extract<31:24>(v18454)
  t1048 = extract<23:16>(v18454)
  t1049 = extract<15:8>(v18454)
  t1050 = extract<63:56>(v18770)
  t1051 = extract<55:48>(v18770)
  t1052 = extract<47:40>(v18770)
  t1053 = extract<39:32>(v18770)
  t1054 = extract<31:24>(v18770)
  t1055 = extract<23:16>(v18770)
  t1056 = extract<15:8>(v18770)
  t1057 = extract<63:56>(v19086)
  t1058 = extract<55:48>(v19086)
  t1059 = extract<47:40>(v19086)
  t1060 = extract<39:32>(v19086)
  t1061 = extract<31:24>(v19086)
  t1062 = extract<23:16>(v19086)
  t1063 = extract<15:8>(v19086)
  t1064 = extract<63:56>(v19402)
  t1065 = extract<55:48>(v19402)
  t1066 = extract<47:40>(v19402)
  t1067 = extract<39:32>(v19402)
  t1068 = extract<31:24>(v19402)
  t1069 = extract<23:16>(v19402)
  t1070 = extract<15:8>(v19402)
  t1071 = extract<63:56>(v19718)
  t1072 = extract<55:48>(v19718)
  t1073 = extract<47:40>(v19718)
  t1074 = extract<39:32>(v19718)
  t1075 = extract<31:24>(v19718)
  t1076 = extract<23:16>(v19718)
  t1077 = extract<15:8>(v19718)
  t1078 = extract<63:56>(v20034)
  t1079 = extract<55:48>(v20034)
  t1080 = extract<47:40>(v20034)
  t1081 = extract<39:32>(v20034)
  t1082 = extract<31:24>(v20034)
  t1083 = extract<23:16>(v20034)
  t1084 = extract<15:8>(v20034)
  t1085 = extract<63:56>(v20350)
  t1086 = extract<55:48>(v20350)
  t1087 = extract<47:40>(v20350)
  t1088 = extract<39:32>(v20350)
  t1089 = extract<31:24>(v20350)
  t1090 = extract<23:16>(v20350)
  t1091 = extract<15:8>(v20350)
  t1092 = extract<63:56>(v20666)
  t1093 = extract<55:48>(v20666)
  t1094 = extract<47:40>(v20666)
  t1095 = extract<39:32>(v20666)
  t1096 = extract<31:24>(v20666)
  t1097 = extract<23:16>(v20666)
  t1098 = extract<15:8>(v20666)
  t1099 = extract<63:56>(v20982)
  t1100 = extract<55:48>(v20982)
  t1101 = extract<47:40>(v20982)
  t1102 = extract<39:32>(v20982)
  t1103 = extract<31:24>(v20982)
  t1104 = extract<23:16>(v20982)
  t1105 = extract<15:8>(v20982)
  t1106 = extract<63:56>(v21298)
  t1107 = extract<55:48>(v21298)
  t1108 = extract<47:40>(v21298)
  t1109 = extract<39:32>(v21298)
  t1110 = extract<31:24>(v21298)
  t1111 = extract<23:16>(v21298)
  t1112 = extract<15:8>(v21298)
  t1113 = extract<63:56>(v21614)
  t1114 = extract<55:48>(v21614)
  t1115 = extract<47:40>(v21614)
  t1116 = extract<39:32>(v21614)
  t1117 = extract<31:24>(v21614)
  t1118 = extract<23:16>(v21614)
  t1119 = extract<15:8>(v21614)
  t1120 = extract<63:56>(v21930)
  t1121 = extract<55:48>(v21930)
  t1122 = extract<47:40>(v21930)
  t1123 = extract<39:32>(v21930)
  t1124 = extract<31:24>(v21930)
  t1125 = extract<23:16>(v21930)
  t1126 = extract<15:8>(v21930)
  t1127 = extract<63:56>(v22246)
  t1128 = extract<55:48>(v22246)
  t1129 = extract<47:40>(v22246)
  t1130 = extract<39:32>(v22246)
  t1131 = extract<31:24>(v22246)
  t1132 = extract<23:16>(v22246)
  t1133 = extract<15:8>(v22246)
  t1134 = extract<63:56>(v22562)
  t1135 = extract<55:48>(v22562)
  t1136 = extract<47:40>(v22562)
  t1137 = extract<39:32>(v22562)
  t1138 = extract<31:24>(v22562)
  t1139 = extract<23:16>(v22562)
  t1140 = extract<15:8>(v22562)
  t1141 = extract<63:56>(v22878)
  t1142 = extract<55:48>(v22878)
  t1143 = extract<47:40>(v22878)
  t1144 = extract<39:32>(v22878)
  t1145 = extract<31:24>(v22878)
  t1146 = extract<23:16>(v22878)
  t1147 = extract<15:8>(v22878)
  t1148 = extract<63:56>(v23194)
  t1149 = extract<55:48>(v23194)
  t1150 = extract<47:40>(v23194)
  t1151 = extract<39:32>(v23194)
  t1152 = extract<31:24>(v23194)
  t1153 = extract<23:16>(v23194)
  t1154 = extract<15:8>(v23194)
  t1155 = extract<63:56>(v23510)
  t1156 = extract<55:48>(v23510)
  t1157 = extract<47:40>(v23510)
  t1158 = extract<39:32>(v23510)
  t1159 = extract<31:24>(v23510)
  t1160 = extract<23:16>(v23510)
  t1161 = extract<15:8>(v23510)
  t1162 = extract<63:56>(v23826)
  t1163 = extract<55:48>(v23826)
  t1164 = extract<47:40>(v23826)
  t1165 = extract<39:32>(v23826)
  t1166 = extract<31:24>(v23826)
  t1167 = extract<23:16>(v23826)
  t1168 = extract<15:8>(v23826)
  t1169 = extract<63:56>(v24142)
  t1170 = extract<55:48>(v24142)
  t1171 = extract<47:40>(v24142)
  t1172 = extract<39:32>(v24142)
  t1173 = extract<31:24>(v24142)
  t1174 = extract<23:16>(v24142)
  t1175 = extract<15:8>(v24142)
  t1176 = extract<63:56>(v24458)
  t1177 = extract<55:48>(v24458)
  t1178 = extract<47:40>(v24458)
  t1179 = extract<39:32>(v24458)
  t1180 = extract<31:24>(v24458)
  t1181 = extract<23:16>(v24458)
  t1182 = extract<15:8>(v24458)
  t1183 = extract<63:56>(v24774)
  t1184 = extract<55:48>(v24774)
  t1185 = extract<47:40>(v24774)
  t1186 = extract<39:32>(v24774)
  t1187 = extract<31:24>(v24774)
  t1188 = extract<23:16>(v24774)
  t1189 = extract<15:8>(v24774)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141eef718: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141588f22: mov rbp, rsp
    rbp = v2770;

    // 0x141588f2c: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x141588f34: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141588f40: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141588f76: mov r8, rcx
    r8 = v2794;

    // 0x141588f79: mov rbx, rcx
    rbx = v2794;

    // 0x141588f7c: xor r8, rdx
    r8 = v2838;

    // 0x141588f83: mov rcx, r8
    rcx = v2851;

    // 0x141588f8a: mov rdi, r8
    rdi = v2851;

    // 0x141588f9e: mov r11, rbx
    r11 = v2842;

    // 0x141588fa1: mov r13, rbx
    r13 = v2842;

    // 0x141588fa4: xor r11, r10
    r11 = v2880;

    // 0x141588fab: mov rcx, r11
    rcx = v2893;

    // 0x141588fb2: mov rbx, r11
    rbx = v2893;

    // 0x141588fe4: mov r10, r13
    r10 = v2884;

    // 0x141588feb: xor r10, r8
    r10 = v2960;

    // 0x141588ff2: mov rcx, r10
    rcx = v2982;

    // 0x141588ff9: mov r11, r10
    r11 = v2982;

    // 0x141589020: or rcx, rdx
    rcx = v2953;

    // 0x141589030: mov r10, r13
    r10 = v2884;

    // 0x141589033: xor r10, rdx
    r10 = v3065;

    // 0x14158903a: mov rcx, r10
    rcx = v3076;

    // 0x141589041: mov r11, r10
    r11 = v3076;

    // 0x141589070: imul r8, rcx
    r8 = v3098;

    // 0x141589074: mov r11, rcx
    r11 = v3139;

    // 0x1415890ec: or r10, r12
    r10 = v3248;

    // 0x1415890ef: imul rsi, r10
    rsi = v3279;

    // 0x14158911a: imul rax, r11
    rax = v3352;

    // 0x14158911e: mov rdi, r11
    rdi = v3150;

    // 0x141589128: imul rsi, r10
    rsi = v3385;

    // 0x141589182: mov r13, r15
    r13 = v2807;

    // 0x1415891a2: mov r15, qword ptr [rbp - 0x78]
    r15 = v2673;

    // 0x1415891a6: mov rcx, qword ptr [r15 + 0xa8]
    rcx = v2315;

    // 0x1415891cb: imul rdx, rsi
    rdx = v3511;

    // 0x1415891e2: imul rbx, rdi
    rbx = v3560;

    // 0x1415891e9: mov rdi, qword ptr [rbp - 8]
    rdi = v3218;

    // 0x141589201: sub r10, rax
    r10 = v3625;

    // 0x141589214: add rdx, rax
    rdx = v3651;

    // 0x14158921f: add rdx, r11
    rdx = v3659;

    // 0x141589253: imul rax, rsi
    rax = v3729;

    // 0x14158928b: sub rcx, r10
    rcx = v3789;

    // 0x14158929e: add rax, r10
    rax = v3815;

    // 0x1415892b2: add rcx, r11
    rcx = v3833;

    // 0x1415892c3: mov r12, r15
    r12 = v3528;

    // 0x1415892d0: mov r11, rcx
    r11 = v3864;

    // 0x1415892d3: mov rdx, rcx
    rdx = v3864;

    // 0x1415892d6: xor r11, rax
    r11 = v3868;

    // 0x1415892dd: mov rcx, r11
    rcx = v3881;

    // 0x1415892e4: mov r15, r11
    r15 = v3881;

    // 0x1415892f8: mov r14, rdx
    r14 = v3872;

    // 0x1415892fb: xor r14, rbx
    r14 = v3910;

    // 0x141589302: mov rcx, r14
    rcx = v3921;

    // 0x141589309: mov r10, r14
    r10 = v3921;

    // 0x14158932b: mov rbx, rdx
    rbx = v3872;

    // 0x14158932e: xor rbx, r11
    rbx = v3972;

    // 0x141589335: mov rcx, rbx
    rcx = v3983;

    // 0x14158933c: mov rax, rbx
    rax = v3983;

    // 0x14158935a: mov rbx, rdx
    rbx = v3872;

    // 0x141589364: xor rbx, r11
    rbx = v4030;

    // 0x14158936b: mov rcx, rbx
    rcx = v4052;

    // 0x141589372: mov r14, rbx
    r14 = v4052;

    // 0x1415893c9: mov r14, rdx
    r14 = v3872;

    // 0x1415893cc: xor r14, r11
    r14 = v4161;

    // 0x1415893d3: mov rcx, r14
    rcx = v4172;

    // 0x1415893da: mov r15, r14
    r15 = v4172;

    // 0x141589405: mov rax, rcx
    rax = v4233;

    // 0x14158940c: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x14158941e: mov rbx, rdi
    rbx = v4253;

    // 0x141589421: xor rbx, r10
    rbx = t1;

    // 0x141589424: imul rbx, r10
    rbx = t2;

    // 0x141589428: mov rcx, rbx
    rcx = v4266;

    // 0x14158942b: shr rcx, 0x3c
    rcx = t3;

    // 0x14158942f: mov r11, rbx
    r11 = v4266;

    // 0x141589432: shr r11, 0x20
    r11 = t4;

    // 0x141589436: shr r11, cl
    r11 = t5;

    // 0x141589439: xor r11, rbx
    r11 = t6;

    // 0x141589446: mov r14, rdi
    r14 = v4253;

    // 0x141589449: xor r14, rbx
    r14 = t7;

    // 0x14158944c: imul r14, rbx
    r14 = t8;

    // 0x141589450: mov rcx, r14
    rcx = v4313;

    // 0x141589453: shr rcx, 0x3c
    rcx = t9;

    // 0x141589457: mov rdx, r12
    rdx = v3866;

    // 0x14158945a: mov r12, r14
    r12 = v4313;

    // 0x14158945d: shr r12, 0x20
    r12 = t10;

    // 0x141589461: shr r12, cl
    r12 = t11;

    // 0x141589464: imul r11, r10
    r11 = t12;

    // 0x141589468: xor r12, r14
    r12 = t13;

    // 0x14158946b: imul r12, rbx
    r12 = t14;

    // 0x141589496: sub r10, r9
    r10 = v4407;

    // 0x141589499: imul r10, rcx
    r10 = v4409;

    // 0x14158949d: xor r12, r11
    r12 = t15;

    // 0x1415894ac: xor rbx, r12
    rbx = t16;

    // 0x1415894af: setne cl
    rcx = t17;

    // 0x1415894c3: mov r12, rdi
    r12 = v4253;

    // 0x1415894c6: xor r12, r14
    r12 = t18;

    // 0x1415894c9: imul r12, r14
    r12 = t19;

    // 0x1415894cd: mov rcx, r12
    rcx = v4468;

    // 0x1415894d0: shr rcx, 0x3c
    rcx = t20;

    // 0x1415894d4: mov r13, r12
    r13 = v4468;

    // 0x1415894d7: shr r13, 0x20
    r13 = t21;

    // 0x1415894db: shr r13, cl
    r13 = t22;

    // 0x1415894de: xor r13, r12
    r13 = t23;

    // 0x1415894e1: imul r13, r14
    r13 = t24;

    // 0x1415894e5: xor r13, r11
    r13 = t25;

    // 0x1415894f4: xor r14, r13
    r14 = t26;

    // 0x1415894f7: setne cl
    rcx = t27;

    // 0x14158950b: mov r15, rdi
    r15 = v4253;

    // 0x141589512: xor r15, r12
    r15 = t28;

    // 0x141589515: imul r15, r12
    r15 = t29;

    // 0x141589519: mov rcx, r15
    rcx = v4566;

    // 0x14158951c: shr rcx, 0x3c
    rcx = t30;

    // 0x141589520: mov r13, r15
    r13 = v4566;

    // 0x141589523: shr r13, 0x20
    r13 = t31;

    // 0x141589527: shr r13, cl
    r13 = t32;

    // 0x14158952a: xor r13, r15
    r13 = t33;

    // 0x14158952d: imul r13, r12
    r13 = t34;

    // 0x141589531: xor r13, r11
    r13 = t35;

    // 0x141589541: xor rcx, r13
    rcx = t36;

    // 0x141589544: setne r15b
    r15 = t37;

    // 0x14158954f: or r14, rbx
    r14 = t38;

    // 0x141589552: or r14, rcx
    r14 = t39;

    // 0x141589555: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x14158955f: mov rax, qword ptr [rdx + 8]
    rax = v2048;

    // 0x141589567: mov rcx, qword ptr [rdx + 0x30]
    rcx = v2050;

    // 0x14158956f: mov rcx, qword ptr [rdx + 0x50]
    rcx = v2054;

    // 0x141589577: mov rcx, qword ptr [rdx + 0xe8]
    rcx = v2051;

    // 0x141589585: mov rcx, qword ptr [rdx + 0xf8]
    rcx = v2053;

    // 0x141589593: mov rcx, qword ptr [rdx + 0x100]
    rcx = v2055;

    // 0x1415895a1: mov rcx, qword ptr [rdx + 0x120]
    rcx = v2057;

    // 0x1415895af: mov rcx, qword ptr [rdx + 0x150]
    rcx = v2403;

    // 0x1415895bd: mov rcx, qword ptr [rdx + 0x158]
    rcx = v2059;

    // 0x1415895cb: mov r14, qword ptr [rdx + 0x170]
    r14 = v2049;

    // 0x1415895dc: mov rax, qword ptr [rbp - 0x10]
    rax = v3314;

    // 0x1415895fb: sete cl
    rcx = t40;

    // 0x1415895fe: and ecx, esi
    rcx = t41;

    // 0x141589600: mov rdx, rcx
    rdx = v4814;

    // 0x141589611: xor rdi, rsi
    rdi = t42;

    // 0x141589614: imul rdi, rsi
    rdi = t43;

    // 0x141589618: mov rcx, rdi
    rcx = v4843;

    // 0x14158961b: shr rcx, 0x3c
    rcx = t44;

    // 0x14158961f: mov r8, rdi
    r8 = v4843;

    // 0x141589622: shr r8, 0x20
    r8 = t45;

    // 0x141589626: shr r8, cl
    r8 = t46;

    // 0x141589629: xor r8, rdi
    r8 = t47;

    // 0x14158962c: imul r8, rsi
    r8 = t48;

    // 0x141589630: xor r8, r11
    r8 = t49;

    // 0x14158963a: add r10, r9
    r10 = v4417;

    // 0x14158963d: mov rcx, r8
    rcx = v4883;

    // 0x141589640: sub rcx, r10
    rcx = t50;

    // 0x14158964d: add r15, rcx
    r15 = t51;

    // 0x14158965a: mov r8, rbx
    r8 = v4807;

    // 0x14158965d: xor r8, rsi
    r8 = v4929;

    // 0x141589664: mov rcx, r8
    rcx = v4940;

    // 0x14158966b: mov rdi, r8
    rdi = v4940;

    // 0x141589675: imul r15, rdx
    r15 = t52;

    // 0x141589679: add r15, r10
    r15 = t53;

    // 0x14158968d: mov r10, rbx
    r10 = v4807;

    // 0x141589690: xor r10, r8
    r10 = v4992;

    // 0x141589697: mov rcx, r10
    rcx = v5003;

    // 0x14158969e: mov rsi, r10
    rsi = v5003;

    // 0x1415896bc: mov r10, rbx
    r10 = v4807;

    // 0x1415896c6: xor r10, r8
    r10 = v5050;

    // 0x1415896cd: mov rcx, r10
    rcx = v5072;

    // 0x1415896d4: mov r11, r10
    r11 = v5072;

    // 0x14158970f: mov r10, rbx
    r10 = v4807;

    // 0x141589712: xor r10, rdi
    r10 = v5144;

    // 0x141589719: mov rcx, r10
    rcx = v5155;

    // 0x141589720: mov r11, r10
    r11 = v5155;

    // 0x141589741: mov rsi, qword ptr [rbp - 8]
    rsi = v3218;

    // 0x141589747: mov r12, qword ptr [rbp - 0x50]
    r12 = v3499;

    // 0x141589758: sub rdi, r15
    rdi = t54;

    // 0x141589771: mov rax, qword ptr [rbp - 0x20]
    rax = v3150;

    // 0x141589779: mov rax, rcx
    rax = v5271;

    // 0x14158978a: mov r13, qword ptr [rbp - 0x68]
    r13 = v2884;

    // 0x14158978e: mov rsi, r13
    rsi = v5293;

    // 0x141589791: xor rsi, rdx
    rsi = v5291;

    // 0x141589798: mov rcx, rsi
    rcx = v5304;

    // 0x14158979f: mov r8, rsi
    r8 = v5304;

    // 0x1415897bb: mov rcx, r8
    rcx = v5344;

    // 0x1415897be: sub rcx, r15
    rcx = t55;

    // 0x1415897c1: sub rcx, rdi
    rcx = v5364;

    // 0x1415897ce: add rdx, rcx
    rdx = t56;

    // 0x1415897db: mov r8, r14
    r8 = v4786;

    // 0x1415897de: xor r8, rsi
    r8 = t57;

    // 0x1415897e1: imul r8, rsi
    r8 = t58;

    // 0x1415897e5: mov rcx, r8
    rcx = v5401;

    // 0x1415897e8: shr rcx, 0x3c
    rcx = t59;

    // 0x1415897ec: mov r9, r8
    r9 = v5401;

    // 0x1415897ef: shr r9, 0x20
    r9 = t60;

    // 0x1415897f3: shr r9, cl
    r9 = t61;

    // 0x1415897f6: xor r9, r8
    r9 = t62;

    // 0x141589803: mov r11, r14
    r11 = v4786;

    // 0x141589806: xor r11, r10
    r11 = t63;

    // 0x141589809: imul r11, r10
    r11 = t64;

    // 0x14158980d: mov rcx, r11
    rcx = v5448;

    // 0x141589810: shr rcx, 0x3c
    rcx = t65;

    // 0x141589814: mov r8, r11
    r8 = v5448;

    // 0x141589817: shr r8, 0x20
    r8 = t66;

    // 0x14158981b: shr r8, cl
    r8 = t67;

    // 0x14158981e: imul r9, rsi
    r9 = t68;

    // 0x141589822: xor r8, r11
    r8 = t69;

    // 0x141589825: imul r8, r10
    r8 = t70;

    // 0x141589829: xor r8, r9
    r8 = t71;

    // 0x141589836: mov r10, r14
    r10 = v4786;

    // 0x141589839: xor r10, rsi
    r10 = t72;

    // 0x14158983c: imul r10, rsi
    r10 = t73;

    // 0x141589840: mov rcx, r10
    rcx = v5510;

    // 0x141589843: shr rcx, 0x3c
    rcx = t74;

    // 0x141589847: mov r11, r10
    r11 = v5510;

    // 0x14158984a: shr r11, 0x20
    r11 = t75;

    // 0x14158984e: shr r11, cl
    r11 = t76;

    // 0x14158985b: xor rcx, r8
    rcx = t77;

    // 0x14158985e: xor r11, r10
    r11 = t78;

    // 0x141589861: imul r11, rsi
    r11 = t79;

    // 0x141589865: xor r11, r9
    r11 = t80;

    // 0x141589872: xor r10, r11
    r10 = t81;

    // 0x14158987c: mov rax, qword ptr [rbp - 0x28]
    rax = v3199;

    // 0x141589886: add rsi, r15
    rsi = v4973;

    // 0x141589893: sub r8, rsi
    r8 = t82;

    // 0x1415898a2: or r10, rcx
    r10 = t83;

    // 0x1415898a5: sete bl
    rbx = t84;

    // 0x1415898b4: mov r11, r14
    r11 = v4786;

    // 0x1415898b7: mov rax, r14
    rax = v4786;

    // 0x1415898c1: xor r11, r10
    r11 = t85;

    // 0x1415898c4: imul r11, r10
    r11 = t86;

    // 0x1415898c8: mov rcx, r11
    rcx = v5667;

    // 0x1415898cb: shr rcx, 0x3c
    rcx = t87;

    // 0x1415898cf: mov r14, r11
    r14 = v5667;

    // 0x1415898d2: shr r14, 0x20
    r14 = t88;

    // 0x1415898d6: shr r14, cl
    r14 = t89;

    // 0x1415898d9: xor r14, r11
    r14 = t90;

    // 0x1415898dc: imul r14, r10
    r14 = t91;

    // 0x1415898e0: xor r14, r9
    r14 = t92;

    // 0x1415898f6: sete r10b
    r10 = t93;

    // 0x141589900: mov rbx, r10
    rbx = v5730;

    // 0x14158990d: mov r11, rax
    r11 = v5647;

    // 0x141589910: xor r11, r10
    r11 = t94;

    // 0x141589913: imul r11, r10
    r11 = t95;

    // 0x141589917: mov rcx, r11
    rcx = v5750;

    // 0x14158991a: shr rcx, 0x3c
    rcx = t96;

    // 0x14158991e: mov r14, r11
    r14 = v5750;

    // 0x141589921: shr r14, 0x20
    r14 = t97;

    // 0x141589925: shr r14, cl
    r14 = t98;

    // 0x141589928: xor r14, r11
    r14 = t99;

    // 0x14158992b: imul r14, r10
    r14 = t100;

    // 0x14158992f: xor r14, r9
    r14 = t101;

    // 0x141589939: mov rcx, r14
    rcx = v5790;

    // 0x14158993c: sub rcx, r15
    rcx = t102;

    // 0x14158993f: sub rcx, rdi
    rcx = v5810;

    // 0x141589942: sub rcx, rdx
    rcx = v5818;

    // 0x141589945: sub rcx, r8
    rcx = v5826;

    // 0x141589952: add rax, rcx
    rax = t103;

    // 0x141589955: add rsi, qword ptr [rbp - 0x90]
    rsi = t104;

    // 0x14158995c: add rsi, r8
    rsi = v5852;

    // 0x141589969: add rcx, rsi
    rcx = t105;

    // 0x141589970: mov r9, rbx
    r9 = v5737;

    // 0x141589977: add rcx, rax
    rcx = v5870;

    // 0x141589998: mov r13, qword ptr [rbp - 0x48]
    r13 = v4669;

    // 0x14158999c: sub r13, rax
    r13 = v5940;

    // 0x14158999f: mov r11, qword ptr [rbp - 0x60]
    r11 = v4233;

    // 0x1415899a3: mov rsi, r11
    rsi = v5950;

    // 0x1415899aa: add rax, rsi
    rax = v5954;

    // 0x1415899ad: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4814;

    // 0x1415899b1: or rcx, qword ptr [rbp - 0xa0]
    rcx = t106;

    // 0x1415899b8: mov r8, rcx
    r8 = v5968;

    // 0x1415899bb: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4773;

    // 0x1415899c2: sub rdx, rax
    rdx = v5977;

    // 0x1415899ce: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4792;

    // 0x1415899d5: mov rcx, r8
    rcx = v5975;

    // 0x1415899d8: mov rbx, r8
    rbx = v5975;

    // 0x1415899e2: imul rcx, rdx
    rcx = t107;

    // 0x1415899e6: sub rdi, rax
    rdi = v6006;

    // 0x1415899e9: sub rdi, rcx
    rdi = t108;

    // 0x1415899f1: lea r8, [rcx + rdi]
    r8 = v6028;

    // 0x1415899f5: add rcx, rsi
    rcx = v6028;

    // 0x1415899f8: mov rsi, r13
    rsi = v5942;

    // 0x1415899fb: sub rsi, rcx
    rsi = t109;

    // 0x1415899fe: sub rsi, rdi
    rsi = v6064;

    // 0x141589a01: add rax, r8
    rax = v6052;

    // 0x141589a04: sub rdx, r8
    rdx = t110;

    // 0x141589a07: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5271;

    // 0x141589a0f: add rax, rcx
    rax = v6080;

    // 0x141589a12: sub rdx, rcx
    rdx = v6088;

    // 0x141589a15: sub rsi, rcx
    rsi = v6072;

    // 0x141589a1d: add rax, rdx
    rax = v6102;

    // 0x141589a20: sub rsi, rdx
    rsi = v6118;

    // 0x141589a27: add rsi, rax
    rsi = v6130;

    // 0x141589a33: mov r12, qword ptr [rbp - 0x58]
    r12 = v4253;

    // 0x141589a37: mov r9d, r12d
    r9 = t111;

    // 0x141589a3a: and r9d, ecx
    r9 = t112;

    // 0x141589a43: mov eax, r12d
    rax = t113;

    // 0x141589a46: and eax, r10d
    rax = t114;

    // 0x141589a49: add eax, eax
    rax = t115;

    // 0x141589a4b: add r10d, r12d
    r10 = t116;

    // 0x141589a4e: and r10d, ecx
    r10 = t117;

    // 0x141589a51: neg eax
    rax = t118;

    // 0x141589a53: add eax, r12d
    rax = t119;

    // 0x141589a56: add eax, 0x3da8f24d
    rax = t120;

    // 0x141589a5b: and eax, ecx
    rax = t121;

    // 0x141589a5d: mov rdx, r12
    rdx = v6171;

    // 0x141589a60: shr rdx, 0x1f
    rdx = t122;

    // 0x141589a64: mov esi, edx
    rsi = t123;

    // 0x141589a66: and esi, ecx
    rsi = t124;

    // 0x141589a68: mov r8, r12
    r8 = v6171;

    // 0x141589a6b: shr r8, 0x1e
    r8 = t125;

    // 0x141589a6f: and r8d, 0x1c92dec
    r8 = t126;

    // 0x141589a7b: seta dil
    rdi = t127;

    // 0x141589a82: adc edx, 0xe496f6
    rdx = t128;

    // 0x141589a88: mov r10d, edx
    r10 = t128;

    // 0x141589a8b: sub r10d, r8d
    r10 = t129;

    // 0x141589a8e: sub r10d, edi
    r10 = t130;

    // 0x141589a91: mov r9d, r10d
    r9 = t130;

    // 0x141589a94: shl r10, 0x1f
    r10 = t131;

    // 0x141589a98: or rax, r10
    rax = t132;

    // 0x141589a9b: and r9d, ecx
    r9 = t133;

    // 0x141589a9e: and edx, ecx
    rdx = t134;

    // 0x141589aa0: mov rcx, r12
    rcx = v6171;

    // 0x141589aa3: shr rcx, 0x3e
    rcx = t135;

    // 0x141589aa7: mov r10, r12
    r10 = v6171;

    // 0x141589aaa: shr r10, 0x3d
    r10 = t136;

    // 0x141589aae: and r10b, 2
    r10 = t137;

    // 0x141589ab2: or r8d, edi
    r8 = t138;

    // 0x141589ab5: sete r8b
    r8 = t139;

    // 0x141589ab9: and dil, r8b
    rdi = t140;

    // 0x141589abf: seta r8b
    r8 = t141;

    // 0x141589ac3: or r8b, dil
    r8 = t142;

    // 0x141589ac6: or r8b, r10b
    r8 = t143;

    // 0x141589acb: adc cl, 0
    rcx = t144;

    // 0x141589ace: not r8b
    r8 = t145;

    // 0x141589ad1: add r8b, cl
    r8 = t146;

    // 0x141589ade: and rdi, rax
    rdi = t147;

    // 0x141589ae1: movzx eax, r8b
    rax = t148;

    // 0x141589ae5: shl rax, 0x3e
    rax = t149;

    // 0x141589ae9: or rdi, rax
    rdi = t150;

    // 0x141589aec: mov r10, rbx
    r10 = v6015;

    // 0x141589aef: or r10, r11
    r10 = v6500;

    // 0x141589af2: mov r14, qword ptr [rbp - 0x30]
    r14 = v4682;

    // 0x141589af6: mov r9, r14
    r9 = v6509;

    // 0x141589af9: sub r9, rdi
    r9 = t151;

    // 0x141589afc: mov rsi, r9
    rsi = v6513;

    // 0x141589aff: imul rsi, r10
    rsi = t152;

    // 0x141589b03: add rdi, rsi
    rdi = t153;

    // 0x141589b0b: mov r11d, r12d
    r11 = t154;

    // 0x141589b0e: and r11d, eax
    r11 = t155;

    // 0x141589b17: mov ecx, r12d
    rcx = t156;

    // 0x141589b1a: and ecx, r15d
    rcx = t157;

    // 0x141589b1d: add ecx, ecx
    rcx = t158;

    // 0x141589b1f: add r15d, r12d
    r15 = t159;

    // 0x141589b22: and r15d, eax
    r15 = t160;

    // 0x141589b25: neg ecx
    rcx = t161;

    // 0x141589b27: add ecx, r12d
    rcx = t162;

    // 0x141589b2a: add ecx, 0x84c11ed
    rcx = t163;

    // 0x141589b30: and ecx, eax
    rcx = t164;

    // 0x141589b32: mov rdx, r12
    rdx = v6171;

    // 0x141589b35: shr rdx, 0x1d
    rdx = t165;

    // 0x141589b39: mov ebx, edx
    rbx = t166;

    // 0x141589b3b: and ebx, eax
    rbx = t167;

    // 0x141589b3d: mov r13, r12
    r13 = v6171;

    // 0x141589b40: shr r13, 0x1c
    r13 = t168;

    // 0x141589b44: and r13d, 0x53e244
    r13 = t169;

    // 0x141589b51: seta r8b
    r8 = t170;

    // 0x141589b58: adc edx, 0x1029f122
    rdx = t171;

    // 0x141589b5e: mov r11d, edx
    r11 = t171;

    // 0x141589b61: sub r11d, r13d
    r11 = t172;

    // 0x141589b64: sub r11d, r8d
    r11 = t173;

    // 0x141589b67: mov r15d, r11d
    r15 = t173;

    // 0x141589b6a: shl r11, 0x1d
    r11 = t174;

    // 0x141589b6e: or rcx, r11
    rcx = t175;

    // 0x141589b71: and r15d, eax
    r15 = t176;

    // 0x141589b74: mov r11, r12
    r11 = v6171;

    // 0x141589b77: shr r11, 0x3a
    r11 = t177;

    // 0x141589b7b: shr r12, 0x39
    r12 = t178;

    // 0x141589b7f: and r12b, 0x15
    r12 = t179;

    // 0x141589b83: and edx, eax
    rdx = t180;

    // 0x141589b85: or r13d, r8d
    r13 = t181;

    // 0x141589b88: sete r13b
    r13 = t182;

    // 0x141589b8c: and r8b, r13b
    r8 = t183;

    // 0x141589b92: seta r15b
    r15 = t184;

    // 0x141589b96: or r15b, r8b
    r15 = t185;

    // 0x141589b99: add r15b, r12b
    r15 = t186;

    // 0x141589b9e: adc r11b, 0
    r11 = t187;

    // 0x141589ba2: sub r11b, r15b
    r11 = t188;

    // 0x141589ba5: add r11b, 0xa
    r11 = t189;

    // 0x141589ba9: movzx edx, r11b
    rdx = t190;

    // 0x141589bad: shl rdx, 0x3a
    rdx = t191;

    // 0x141589bbb: and rcx, rax
    rcx = t192;

    // 0x141589bbe: sub rcx, rdi
    rcx = t193;

    // 0x141589bc1: add rcx, rdx
    rcx = t194;

    // 0x141589bc9: add rsi, rcx
    rsi = v6523;

    // 0x141589bcc: sub r9, rsi
    r9 = t195;

    // 0x141589bd9: imul rsi, r14
    rsi = t196;

    // 0x141589bdd: sub rsi, rdi
    rsi = t197;

    // 0x141589be0: lea rax, [rdi + rcx]
    rax = v6527;

    // 0x141589be4: sub rsi, rcx
    rsi = v6904;

    // 0x141589bec: add rax, r9
    rax = v6912;

    // 0x141589bef: sub rsi, r9
    rsi = v6914;

    // 0x141589bf2: mov r8, qword ptr [rbp - 0x18]
    r8 = v5737;

    // 0x141589bf6: mov rcx, r8
    rcx = v6942;

    // 0x141589bf9: or rcx, qword ptr [rbp - 8]
    rcx = v5610;

    // 0x141589c05: add rsi, rax
    rsi = v6926;

    // 0x141589c12: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3499;

    // 0x141589c19: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4695;

    // 0x141589c1d: sub rdx, rax
    rdx = t198;

    // 0x141589c2a: add rcx, rdx
    rcx = t199;

    // 0x141589c3e: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3169;

    // 0x141589c45: or rdx, r9
    rdx = v7038;

    // 0x141589c48: or rdx, r8
    rdx = v7040;

    // 0x141589c4b: imul rdx, rcx
    rdx = v6999;

    // 0x141589c5c: add r11, rdx
    r11 = t200;

    // 0x141589c6c: mov r12, qword ptr [rbp - 0x88]
    r12 = v4708;

    // 0x141589c73: sub r12, r14
    r12 = t201;

    // 0x141589c80: lea r8, [r12 + rdi]
    r8 = t202;

    // 0x141589c84: imul r8, r10
    r8 = t203;

    // 0x141589c88: mov rax, qword ptr [rbp - 0x70]
    rax = v4792;

    // 0x141589c8c: mov r13, rax
    r13 = v7103;

    // 0x141589cb6: or r10, r15
    r10 = v7143;

    // 0x141589d09: mov r15, qword ptr [rbp - 0x118]
    r15 = v3682;

    // 0x141589d10: mov r13, qword ptr [rbp - 0x110]
    r13 = v3845;

    // 0x141589d1f: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2673;

    // 0x141589d23: mov rax, qword ptr [rbp - 0x28]
    rax = v5895;

    // 0x141589d2a: mov rax, qword ptr [rbp - 0x48]
    rax = v6150;

    // 0x141589d53: sub rdi, r8
    rdi = t204;

    // 0x141589d56: mov rcx, rdi
    rcx = v7388;

    // 0x141589d59: sub rcx, r14
    rcx = t205;

    // 0x141589d5c: add r10, rcx
    r10 = v7398;

    // 0x141589d5f: add r10, rax
    r10 = v7406;

    // 0x141589d62: add rdi, r12
    rdi = t206;

    // 0x141589d6f: imul rax, qword ptr [rbp - 0x88]
    rax = t207;

    // 0x141589d77: add rax, rcx
    rax = t208;

    // 0x141589d7a: add r8, r14
    r8 = t209;

    // 0x141589d7d: mov r13, qword ptr [rbp - 0x10]
    r13 = v5234;

    // 0x141589d85: sub rdi, r10
    rdi = v7422;

    // 0x141589d88: sub rax, r10
    rax = v7436;

    // 0x141589d8b: add r8, r10
    r8 = v7444;

    // 0x141589d8e: mov r12, qword ptr [rbp - 0x20]
    r12 = v5271;

    // 0x141589d96: sub rax, rdi
    rax = v7466;

    // 0x141589d99: add r8, rdi
    r8 = v7474;

    // 0x141589da6: add rcx, r8
    rcx = t210;

    // 0x141589da9: mov r11, qword ptr [rbp - 0x30]
    r11 = v6946;

    // 0x141589db1: add rcx, rax
    rcx = v7506;

    // 0x141589dbb: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5975;

    // 0x141589dc2: or rdx, r13
    rdx = v7539;

    // 0x141589dc5: or rdx, r12
    rdx = v7541;

    // 0x141589dc8: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2884;

    // 0x141589dde: add rax, qword ptr [rbp - 0xb0]
    rax = v5923;

    // 0x141589e01: add rcx, rdx
    rcx = v7577;

    // 0x141589e04: mov rdi, rdx
    rdi = v7577;

    // 0x141589e15: add rdx, rdi
    rdx = v7595;

    // 0x141589e1d: add rax, rcx
    rax = v7611;

    // 0x141589e20: sub rdx, rcx
    rdx = v7603;

    // 0x141589e28: add rdx, rax
    rdx = v7615;

    // 0x141589e32: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4531;

    // 0x141589e39: mov rcx, r9
    rcx = v7654;

    // 0x141589e3c: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4629;

    // 0x141589e43: or rcx, r10
    rcx = t211;

    // 0x141589e46: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4444;

    // 0x141589e4d: mov rax, r8
    rax = v7667;

    // 0x141589e50: or rax, rcx
    rax = t212;

    // 0x141589e53: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3458;

    // 0x141589e5a: or rax, rdi
    rax = v7671;

    // 0x141589e5d: or rax, r13
    rax = v7680;

    // 0x141589e60: or rax, r11
    rax = v7687;

    // 0x141589e63: or rax, r12
    rax = v7694;

    // 0x141589e70: imul rcx, rax
    rcx = t213;

    // 0x141589e7e: add rdx, rcx
    rdx = t214;

    // 0x141589e81: imul rdx, qword ptr [rbp - 0xd0]
    rdx = t215;

    // 0x141589e9a: imul rcx, rax
    rcx = t216;

    // 0x141589ea8: add rdx, rcx
    rdx = t217;

    // 0x141589eab: imul rdx, qword ptr [rbp - 0xd8]
    rdx = t218;

    // 0x141589ec4: imul rcx, rax
    rcx = t219;

    // 0x141589ed2: add rdx, rcx
    rdx = t220;

    // 0x141589eee: imul rcx, rax
    rcx = t221;

    // 0x141589efc: add rax, rcx
    rax = t222;

    // 0x141589eff: imul rax, qword ptr [rbp - 0xe8]
    rax = t223;

    // 0x141589f0e: mov rdx, r9
    rdx = v7654;

    // 0x141589f11: or dl, r10b
    rdx = t224;

    // 0x141589f14: mov rax, rdi
    rax = v7678;

    // 0x141589f17: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7007;

    // 0x141589f1e: mov rcx, r8
    rcx = v7667;

    // 0x141589f21: or cl, al
    rcx = t17;

    // 0x141589f23: or cl, dl
    rcx = t225;

    // 0x141589f25: and cl, dil
    rcx = t226;

    // 0x141589f28: mov rax, rcx
    rax = v7868;

    // 0x141589f2b: mov rcx, rsi
    rcx = v7555;

    // 0x141589f2e: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4760;

    // 0x141589f35: sub rdx, rsi
    rdx = v7879;

    // 0x141589f38: movzx eax, al
    rax = t227;

    // 0x141589f3b: or rax, r13
    rax = v7891;

    // 0x141589f3e: mov rsi, r11
    rsi = v7514;

    // 0x141589f41: or rax, r11
    rax = v7893;

    // 0x141589f44: or rax, r12
    rax = v7902;

    // 0x141589f47: imul rax, rdx
    rax = t228;

    // 0x141589f4b: add rax, rcx
    rax = v7916;

    // 0x141589f55: mov r11, qword ptr [rbp - 0x148]
    r11 = v3248;

    // 0x141589f5c: or r11, qword ptr [rbp - 0x40]
    r11 = v7939;

    // 0x141589f60: or r11, rsi
    r11 = v7941;

    // 0x141589f63: mov rax, qword ptr [rbp - 0x98]
    rax = v4773;

    // 0x141589f6a: sub rax, rcx
    rax = v7955;

    // 0x141589f6d: or r11, r12
    r11 = v7948;

    // 0x141589f70: imul r11, rax
    r11 = v7957;

    // 0x141589f74: add r11, rcx
    r11 = v7972;

    // 0x141589f77: mov r10, qword ptr [rbp - 0x58]
    r10 = v4253;

    // 0x141589f7b: mov eax, r10d
    rax = t229;

    // 0x141589f7e: and eax, 0xbca52b74
    rax = t230;

    // 0x141589f83: add rax, rax
    rax = t231;

    // 0x141589f90: add rsi, r10
    rsi = t232;

    // 0x141589f93: mov r8, rsi
    r8 = v8007;

    // 0x141589f96: sub rsi, rax
    rsi = t233;

    // 0x141589fa3: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4786;

    // 0x141589faa: imul r9, rdi
    r9 = t234;

    // 0x141589fb8: mov rdx, rdi
    rdx = v8027;

    // 0x141589fbb: mov r14, rdi
    r14 = v8027;

    // 0x141589fbe: imul rdx, rcx
    rdx = t235;

    // 0x141589fcc: mov rax, r10
    rax = v7984;

    // 0x141589fcf: and rax, r15
    rax = t236;

    // 0x141589fd2: and r8, r15
    r8 = t237;

    // 0x141589fd5: mov rdi, r10
    rdi = v7984;

    // 0x141589fd8: shr rdi, 0x22
    rdi = t238;

    // 0x141589fdc: shr r10, 0x21
    r10 = t239;

    // 0x141589fe0: and r10d, 0x29ac8551
    r10 = t240;

    // 0x141589fea: adc edi, 0
    rdi = t241;

    // 0x141589fed: and rsi, r15
    rsi = t242;

    // 0x141589ff3: sbb edi, r10d
    rdi = t243;

    // 0x141589ffd: add edi, 0x34d642a8
    rdi = t244;

    // 0x14158a003: shl rdi, 0x22
    rdi = t245;

    // 0x14158a007: or rdi, rsi
    rdi = t246;

    // 0x14158a014: imul r8, rdi
    r8 = t247;

    // 0x14158a018: add rdi, rdx
    rdi = t248;

    // 0x14158a01b: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4389;

    // 0x14158a022: imul rdi, r15
    rdi = v8166;

    // 0x14158a026: mov rsi, rdx
    rsi = v8039;

    // 0x14158a029: sub rsi, rdi
    rsi = t249;

    // 0x14158a02c: add rsi, r8
    rsi = t250;

    // 0x14158a02f: mov r10, qword ptr [rbp - 0x80]
    r10 = v4814;

    // 0x14158a033: imul rsi, r10
    rsi = t251;

    // 0x14158a037: add rsi, rdi
    rsi = t252;

    // 0x14158a048: sub rdx, rsi
    rdx = t253;

    // 0x14158a04b: mov r8, qword ptr [rbp - 0x108]
    r8 = v4807;

    // 0x14158a052: add r8, rdx
    r8 = v8221;

    // 0x14158a055: add rdi, rdx
    rdi = t254;

    // 0x14158a05f: imul rcx, r14
    rcx = t255;

    // 0x14158a063: sub rcx, rsi
    rcx = t256;

    // 0x14158a066: sub rcx, r8
    rcx = v8262;

    // 0x14158a06d: sub rdi, r8
    rdi = v8239;

    // 0x14158a070: sub rdi, rcx
    rdi = v8282;

    // 0x14158a07d: add rdx, rdi
    rdx = t257;

    // 0x14158a08a: imul rdi, r14
    rdi = t258;

    // 0x14158a08e: add r9, rsi
    r9 = t259;

    // 0x14158a091: sub rdi, rsi
    rdi = t260;

    // 0x14158a094: add r9, r8
    r9 = v8314;

    // 0x14158a097: sub rdi, r8
    rdi = v8322;

    // 0x14158a09a: add r9, rcx
    r9 = v8330;

    // 0x14158a09d: sub rdi, rcx
    rdi = v8338;

    // 0x14158a0a0: mov r11, qword ptr [rbp - 8]
    r11 = v5610;

    // 0x14158a0a8: add r9, rdx
    r9 = v8346;

    // 0x14158a0ab: sub rdi, rdx
    rdi = v8354;

    // 0x14158a0ae: mov r14, qword ptr [rbp - 0x18]
    r14 = v5737;

    // 0x14158a0b6: add rdi, r9
    rdi = v8368;

    // 0x14158a0c0: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4117;

    // 0x14158a0c7: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4883;

    // 0x14158a0ce: sub rdx, rcx
    rdx = t261;

    // 0x14158a0db: add rax, rdx
    rax = t262;

    // 0x14158a0de: imul rax, r10
    rax = t263;

    // 0x14158a0e2: add rax, rcx
    rax = t264;

    // 0x14158a0e5: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5344;

    // 0x14158a0ec: sub rdx, rax
    rdx = t265;

    // 0x14158a0f9: add rcx, rdx
    rcx = t266;

    // 0x14158a100: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5790;

    // 0x14158a107: sub rdx, rax
    rdx = t267;

    // 0x14158a10a: sub rdx, rcx
    rdx = v8469;

    // 0x14158a10d: mov rsi, rdx
    rsi = v8477;

    // 0x14158a11a: add rdx, rsi
    rdx = t268;

    // 0x14158a11d: add rax, qword ptr [rbp - 0x90]
    rax = t269;

    // 0x14158a124: add rax, rcx
    rax = v8497;

    // 0x14158a131: add rcx, rax
    rcx = t270;

    // 0x14158a138: add rcx, rdx
    rcx = v8515;

    // 0x14158a14c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4233;

    // 0x14158a16c: add rcx, rdx
    rcx = v8560;

    // 0x14158a16f: imul rcx, r15
    rcx = v8562;

    // 0x14158a183: imul rsi, r10
    rsi = t271;

    // 0x14158a187: sub rdx, rsi
    rdx = t272;

    // 0x14158a194: add rdi, rdx
    rdi = t273;

    // 0x14158a19b: sub rdx, rdi
    rdx = v8596;

    // 0x14158a1a8: add r8, rdx
    r8 = t274;

    // 0x14158a1af: sub rdx, r8
    rdx = v8618;

    // 0x14158a1bc: add r9, rdx
    r9 = t275;

    // 0x14158a1c3: sub rdx, r9
    rdx = v8640;

    // 0x14158a1d0: add r10, rdx
    r10 = t276;

    // 0x14158a1d7: add rax, qword ptr [rbp - 0x150]
    rax = v2792;

    // 0x14158a1e1: add rax, rsi
    rax = t277;

    // 0x14158a1e4: add rax, rdi
    rax = v8700;

    // 0x14158a1e7: add rax, r8
    rax = v8708;

    // 0x14158a1ea: add rax, r9
    rax = v8716;

    // 0x14158a1ed: add rax, r10
    rax = v8724;

    // 0x14158a1fa: add rcx, rax
    rcx = t278;

    // 0x14158a1fd: add rcx, qword ptr [rbp - 0x28]
    rcx = t279;

    // 0x14158a201: mov r12, rbx
    r12 = v7304;

    // 0x14158a20b: pop rbp
    rbp = v2057;

    // 0x1403ac9c4: mov rsp, r12
    rsp = v8758;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7319;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6968;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7068;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7520;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7635;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7724;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7755;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7786;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7817;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7920;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7976;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8390;

    // 0x14038d2f8: pop rax
    rax = v8818;

    // 0x14038d313: pop rax
    rax = v9086;

    // 0x14038d3d5: pop rbx
    rbx = v8836;

    // 0x14038d3d6: pop rax
    rax = v9133;

    // 0x14007eaf3: mov rax, qword ptr [r12 + 0xb8]
    rax = v9195;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9511;

    // 0x14038efcd: mov rsp, r12
    rsp = v9478;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t280;
    zmm0 = t281;
    zmm0 = t282;
    zmm0 = t283;
    zmm0 = t284;
    zmm0 = t285;
    zmm0 = t286;
    zmm0 = t287;
    zmm0 = t288;
    zmm0 = t289;

    // 0x14038f004: mov r12, rsp
    r12 = v9551;

    // 0x14123c303: mov rax, qword ptr [r12]
    rax = v8786;

    // 0x14123c30c: mov rsi, qword ptr [r12 + 0x48]
    rsi = v8798;

    // 0x14123c311: mov rdi, qword ptr [r12 + 0x80]
    rdi = v8806;

    // 0x14123c329: mov r9, qword ptr [r12 + 0xf0]
    r9 = v8820;

    // 0x14123c331: mov r10, qword ptr [r12 + 0xf8]
    r10 = v8822;

    // 0x14123c339: mov r11, qword ptr [r12 + 0x118]
    r11 = v8828;

    // 0x14123c341: mov rbx, qword ptr [r12 + 0x148]
    rbx = v9208;

    // 0x14123c349: mov r14, qword ptr [r12 + 0x150]
    r14 = v8838;

    // 0x14123c351: mov r15, qword ptr [r12 + 0x168]
    r15 = v8842;

    // 0x14123c3b6: xor r8, r15
    r8 = t290;

    // 0x1403e07f6: mov rsp, r12
    rsp = v10526;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v10729;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v10701;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v8798;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v10567;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v8816;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v10657;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v8820;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v10683;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v8828;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v10545;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v8838;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v10681;

    // 0x14038d2f8: pop rax
    rax = v10868;

    // 0x14038d313: pop rax
    rax = v11136;

    // 0x14038d3d5: pop rbx
    rbx = v10886;

    // 0x14038d3d6: pop rax
    rax = v11183;

    // 0x140231593: mov rax, qword ptr [r12 + 0xb8]
    rax = v11245;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v11561;

    // 0x14038efcd: mov rsp, r12
    rsp = v11528;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t291;
    zmm0 = t292;
    zmm0 = t293;
    zmm0 = t294;
    zmm0 = t295;
    zmm0 = t296;
    zmm0 = t297;
    zmm0 = t298;

    // 0x14038f004: mov r12, rsp
    r12 = v11601;

    // 0x14019c768: mov rax, qword ptr [r12]
    rax = v10836;

    // 0x14019c776: mov rdi, qword ptr [r12 + 0x48]
    rdi = v10848;

    // 0x14019c77b: mov r8, qword ptr [r12 + 0x80]
    r8 = v10856;

    // 0x14019c793: mov r10, qword ptr [r12 + 0xf0]
    r10 = v10870;

    // 0x14019c7a3: mov rbx, qword ptr [r12 + 0x118]
    rbx = v10878;

    // 0x14019c7ab: mov r14, qword ptr [r12 + 0x148]
    r14 = v11258;

    // 0x14019c7b3: mov r15, qword ptr [r12 + 0x150]
    r15 = v10888;

    // 0x1403ae0da: mov rsp, r12
    rsp = v12574;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v12744;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v12617;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v12744;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v12796;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v10866;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v12707;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v10870;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v10878;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v12595;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v12593;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v12796;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14027c200: mov rax, rcx
    rax = v12881;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x14038d2f8: pop rax
    rax = v12959;

    // 0x14038d313: pop rax
    rax = v13559;

    // 0x14038d3d5: pop rbx
    rbx = v12931;

    // 0x14038d3d6: pop rax
    rax = v13606;

    // 0x14038d3b5: lea r12, [rsp + 8]
    r12 = 0x7fff001fec30;

    // 0x1427525ea: mov rax, qword ptr [r12 + 0x48]
    rax = v12893;

    // 0x1427525ef: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v13593;

    // 0x1427525f7: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v13668;

    // 0x140115d8e: mov rbp, rsp
    rbp = v14035;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v12901;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v13977;

    // 0x140115def: cmovne r8, rcx
    r8 = v14065;

    // 0x140115dfe: cmove r11, rbx
    r11 = v14200;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v14172;

    // 0x140115e1a: cmovne r10, r14
    r10 = v14218;

    // 0x140115e26: cmovne r15, r14
    r15 = v14218;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v12923;

    // 0x140115d8e: mov rbp, rsp
    rbp = v14351;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v14309;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v14196;

    // 0x140115def: cmovne r8, rcx
    r8 = v14381;

    // 0x140115dfe: cmove r11, rbx
    r11 = v14516;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v14488;

    // 0x140115e1a: cmovne r10, r14
    r10 = v14534;

    // 0x140115e26: cmovne r15, r14
    r15 = v14534;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v14346;

    // 0x140115d8e: mov rbp, rsp
    rbp = v14667;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v14625;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v14512;

    // 0x140115def: cmovne r8, rcx
    r8 = v14697;

    // 0x140115dfe: cmove r11, rbx
    r11 = v14832;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v14804;

    // 0x140115e1a: cmovne r10, r14
    r10 = v14850;

    // 0x140115e26: cmovne r15, r14
    r15 = v14850;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v14662;

    // 0x140115d8e: mov rbp, rsp
    rbp = v14983;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v14941;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v14828;

    // 0x140115def: cmovne r8, rcx
    r8 = v15013;

    // 0x140115dfe: cmove r11, rbx
    r11 = v15148;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v15120;

    // 0x140115e1a: cmovne r10, r14
    r10 = v15166;

    // 0x140115e26: cmovne r15, r14
    r15 = v15166;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v14978;

    // 0x140115d8e: mov rbp, rsp
    rbp = v15299;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v15257;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v15144;

    // 0x140115def: cmovne r8, rcx
    r8 = v15329;

    // 0x140115dfe: cmove r11, rbx
    r11 = v15464;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v15436;

    // 0x140115e1a: cmovne r10, r14
    r10 = v15482;

    // 0x140115e26: cmovne r15, r14
    r15 = v15482;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v15294;

    // 0x140115d8e: mov rbp, rsp
    rbp = v15615;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v15573;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v15460;

    // 0x140115def: cmovne r8, rcx
    r8 = v15645;

    // 0x140115dfe: cmove r11, rbx
    r11 = v15780;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v15752;

    // 0x140115e1a: cmovne r10, r14
    r10 = v15798;

    // 0x140115e26: cmovne r15, r14
    r15 = v15798;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v15610;

    // 0x140115d8e: mov rbp, rsp
    rbp = v15931;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v15889;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v15776;

    // 0x140115def: cmovne r8, rcx
    r8 = v15961;

    // 0x140115dfe: cmove r11, rbx
    r11 = v16096;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v16068;

    // 0x140115e1a: cmovne r10, r14
    r10 = v16114;

    // 0x140115e26: cmovne r15, r14
    r15 = v16114;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v15926;

    // 0x140115d8e: mov rbp, rsp
    rbp = v16247;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v16205;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v16092;

    // 0x140115def: cmovne r8, rcx
    r8 = v16277;

    // 0x140115dfe: cmove r11, rbx
    r11 = v16412;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v16384;

    // 0x140115e1a: cmovne r10, r14
    r10 = v16430;

    // 0x140115e26: cmovne r15, r14
    r15 = v16430;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v16242;

    // 0x140115d8e: mov rbp, rsp
    rbp = v16563;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v16521;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v16408;

    // 0x140115def: cmovne r8, rcx
    r8 = v16593;

    // 0x140115dfe: cmove r11, rbx
    r11 = v16728;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v16700;

    // 0x140115e1a: cmovne r10, r14
    r10 = v16746;

    // 0x140115e26: cmovne r15, r14
    r15 = v16746;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v16558;

    // 0x140115d8e: mov rbp, rsp
    rbp = v16879;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v16837;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v16724;

    // 0x140115def: cmovne r8, rcx
    r8 = v16909;

    // 0x140115dfe: cmove r11, rbx
    r11 = v17044;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v17016;

    // 0x140115e1a: cmovne r10, r14
    r10 = v17062;

    // 0x140115e26: cmovne r15, r14
    r15 = v17062;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v16874;

    // 0x140115d8e: mov rbp, rsp
    rbp = v17195;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v17153;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v17040;

    // 0x140115def: cmovne r8, rcx
    r8 = v17225;

    // 0x140115dfe: cmove r11, rbx
    r11 = v17360;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v17332;

    // 0x140115e1a: cmovne r10, r14
    r10 = v17378;

    // 0x140115e26: cmovne r15, r14
    r15 = v17378;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v17190;

    // 0x140115d8e: mov rbp, rsp
    rbp = v17511;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v17469;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v17356;

    // 0x140115def: cmovne r8, rcx
    r8 = v17541;

    // 0x140115dfe: cmove r11, rbx
    r11 = v17676;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v17648;

    // 0x140115e1a: cmovne r10, r14
    r10 = v17694;

    // 0x140115e26: cmovne r15, r14
    r15 = v17694;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v17506;

    // 0x140115d8e: mov rbp, rsp
    rbp = v17827;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v17785;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v17672;

    // 0x140115def: cmovne r8, rcx
    r8 = v17857;

    // 0x140115dfe: cmove r11, rbx
    r11 = v17992;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v17964;

    // 0x140115e1a: cmovne r10, r14
    r10 = v18010;

    // 0x140115e26: cmovne r15, r14
    r15 = v18010;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v17822;

    // 0x140115d8e: mov rbp, rsp
    rbp = v18143;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v18101;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v17988;

    // 0x140115def: cmovne r8, rcx
    r8 = v18173;

    // 0x140115dfe: cmove r11, rbx
    r11 = v18308;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v18280;

    // 0x140115e1a: cmovne r10, r14
    r10 = v18326;

    // 0x140115e26: cmovne r15, r14
    r15 = v18326;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v18138;

    // 0x140115d8e: mov rbp, rsp
    rbp = v18459;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v18417;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v18304;

    // 0x140115def: cmovne r8, rcx
    r8 = v18489;

    // 0x140115dfe: cmove r11, rbx
    r11 = v18624;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v18596;

    // 0x140115e1a: cmovne r10, r14
    r10 = v18642;

    // 0x140115e26: cmovne r15, r14
    r15 = v18642;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v18454;

    // 0x140115d8e: mov rbp, rsp
    rbp = v18775;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v18733;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v18620;

    // 0x140115def: cmovne r8, rcx
    r8 = v18805;

    // 0x140115dfe: cmove r11, rbx
    r11 = v18940;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v18912;

    // 0x140115e1a: cmovne r10, r14
    r10 = v18958;

    // 0x140115e26: cmovne r15, r14
    r15 = v18958;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v18770;

    // 0x140115d8e: mov rbp, rsp
    rbp = v19091;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v19049;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v18936;

    // 0x140115def: cmovne r8, rcx
    r8 = v19121;

    // 0x140115dfe: cmove r11, rbx
    r11 = v19256;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v19228;

    // 0x140115e1a: cmovne r10, r14
    r10 = v19274;

    // 0x140115e26: cmovne r15, r14
    r15 = v19274;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v19086;

    // 0x140115d8e: mov rbp, rsp
    rbp = v19407;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v19365;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v19252;

    // 0x140115def: cmovne r8, rcx
    r8 = v19437;

    // 0x140115dfe: cmove r11, rbx
    r11 = v19572;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v19544;

    // 0x140115e1a: cmovne r10, r14
    r10 = v19590;

    // 0x140115e26: cmovne r15, r14
    r15 = v19590;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v19402;

    // 0x140115d8e: mov rbp, rsp
    rbp = v19723;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v19681;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v19568;

    // 0x140115def: cmovne r8, rcx
    r8 = v19753;

    // 0x140115dfe: cmove r11, rbx
    r11 = v19888;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v19860;

    // 0x140115e1a: cmovne r10, r14
    r10 = v19906;

    // 0x140115e26: cmovne r15, r14
    r15 = v19906;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v19718;

    // 0x140115d8e: mov rbp, rsp
    rbp = v20039;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v19997;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v19884;

    // 0x140115def: cmovne r8, rcx
    r8 = v20069;

    // 0x140115dfe: cmove r11, rbx
    r11 = v20204;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v20176;

    // 0x140115e1a: cmovne r10, r14
    r10 = v20222;

    // 0x140115e26: cmovne r15, r14
    r15 = v20222;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v20034;

    // 0x140115d8e: mov rbp, rsp
    rbp = v20355;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v20313;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v20200;

    // 0x140115def: cmovne r8, rcx
    r8 = v20385;

    // 0x140115dfe: cmove r11, rbx
    r11 = v20520;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v20492;

    // 0x140115e1a: cmovne r10, r14
    r10 = v20538;

    // 0x140115e26: cmovne r15, r14
    r15 = v20538;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v20350;

    // 0x140115d8e: mov rbp, rsp
    rbp = v20671;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v20629;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v20516;

    // 0x140115def: cmovne r8, rcx
    r8 = v20701;

    // 0x140115dfe: cmove r11, rbx
    r11 = v20836;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v20808;

    // 0x140115e1a: cmovne r10, r14
    r10 = v20854;

    // 0x140115e26: cmovne r15, r14
    r15 = v20854;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v20666;

    // 0x140115d8e: mov rbp, rsp
    rbp = v20987;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v20945;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v20832;

    // 0x140115def: cmovne r8, rcx
    r8 = v21017;

    // 0x140115dfe: cmove r11, rbx
    r11 = v21152;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v21124;

    // 0x140115e1a: cmovne r10, r14
    r10 = v21170;

    // 0x140115e26: cmovne r15, r14
    r15 = v21170;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v20982;

    // 0x140115d8e: mov rbp, rsp
    rbp = v21303;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v21261;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v21148;

    // 0x140115def: cmovne r8, rcx
    r8 = v21333;

    // 0x140115dfe: cmove r11, rbx
    r11 = v21468;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v21440;

    // 0x140115e1a: cmovne r10, r14
    r10 = v21486;

    // 0x140115e26: cmovne r15, r14
    r15 = v21486;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v21298;

    // 0x140115d8e: mov rbp, rsp
    rbp = v21619;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v21577;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v21464;

    // 0x140115def: cmovne r8, rcx
    r8 = v21649;

    // 0x140115dfe: cmove r11, rbx
    r11 = v21784;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v21756;

    // 0x140115e1a: cmovne r10, r14
    r10 = v21802;

    // 0x140115e26: cmovne r15, r14
    r15 = v21802;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v21614;

    // 0x140115d8e: mov rbp, rsp
    rbp = v21935;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v21893;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v21780;

    // 0x140115def: cmovne r8, rcx
    r8 = v21965;

    // 0x140115dfe: cmove r11, rbx
    r11 = v22100;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v22072;

    // 0x140115e1a: cmovne r10, r14
    r10 = v22118;

    // 0x140115e26: cmovne r15, r14
    r15 = v22118;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v21930;

    // 0x140115d8e: mov rbp, rsp
    rbp = v22251;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v22209;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v22096;

    // 0x140115def: cmovne r8, rcx
    r8 = v22281;

    // 0x140115dfe: cmove r11, rbx
    r11 = v22416;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v22388;

    // 0x140115e1a: cmovne r10, r14
    r10 = v22434;

    // 0x140115e26: cmovne r15, r14
    r15 = v22434;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v22246;

    // 0x140115d8e: mov rbp, rsp
    rbp = v22567;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v22525;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v22412;

    // 0x140115def: cmovne r8, rcx
    r8 = v22597;

    // 0x140115dfe: cmove r11, rbx
    r11 = v22732;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v22704;

    // 0x140115e1a: cmovne r10, r14
    r10 = v22750;

    // 0x140115e26: cmovne r15, r14
    r15 = v22750;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v22562;

    // 0x140115d8e: mov rbp, rsp
    rbp = v22883;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v22841;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v22728;

    // 0x140115def: cmovne r8, rcx
    r8 = v22913;

    // 0x140115dfe: cmove r11, rbx
    r11 = v23048;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v23020;

    // 0x140115e1a: cmovne r10, r14
    r10 = v23066;

    // 0x140115e26: cmovne r15, r14
    r15 = v23066;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v22878;

    // 0x140115d8e: mov rbp, rsp
    rbp = v23199;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v23157;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v23044;

    // 0x140115def: cmovne r8, rcx
    r8 = v23229;

    // 0x140115dfe: cmove r11, rbx
    r11 = v23364;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v23336;

    // 0x140115e1a: cmovne r10, r14
    r10 = v23382;

    // 0x140115e26: cmovne r15, r14
    r15 = v23382;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v23194;

    // 0x140115d8e: mov rbp, rsp
    rbp = v23515;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v23473;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v23360;

    // 0x140115def: cmovne r8, rcx
    r8 = v23545;

    // 0x140115dfe: cmove r11, rbx
    r11 = v23680;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v23652;

    // 0x140115e1a: cmovne r10, r14
    r10 = v23698;

    // 0x140115e26: cmovne r15, r14
    r15 = v23698;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v23510;

    // 0x140115d8e: mov rbp, rsp
    rbp = v23831;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v23789;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v23676;

    // 0x140115def: cmovne r8, rcx
    r8 = v23861;

    // 0x140115dfe: cmove r11, rbx
    r11 = v23996;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v23968;

    // 0x140115e1a: cmovne r10, r14
    r10 = v24014;

    // 0x140115e26: cmovne r15, r14
    r15 = v24014;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v23826;

    // 0x140115d8e: mov rbp, rsp
    rbp = v24147;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v24105;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v23992;

    // 0x140115def: cmovne r8, rcx
    r8 = v24177;

    // 0x140115dfe: cmove r11, rbx
    r11 = v24312;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v24284;

    // 0x140115e1a: cmovne r10, r14
    r10 = v24330;

    // 0x140115e26: cmovne r15, r14
    r15 = v24330;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v24142;

    // 0x140115d8e: mov rbp, rsp
    rbp = v24463;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v24421;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v24308;

    // 0x140115def: cmovne r8, rcx
    r8 = v24493;

    // 0x140115dfe: cmove r11, rbx
    r11 = v24628;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x140115e0a: cmovne r9, r10
    r9 = v24600;

    // 0x140115e16: lea r14, [rbp - 8]
    r14 = 0x7fff001fec18;

    // 0x140115e1a: cmovne r10, r14
    r10 = v24646;

    // 0x140115e26: cmovne r15, r14
    r15 = v24646;

    // 0x140115e2c: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12893;

    // 0x140115e3b: mov rdx, qword ptr [rbx + 0x38]
    rdx = v13977;

    // 0x140115e42: mov rdx, qword ptr [rbx + 0x20]
    rdx = v13971;

    // 0x140115e6a: pop rbp
    rbp = v24458;

    // 0x140115d8e: mov rbp, rsp
    rbp = v24779;

    // 0x140115d91: push rax
    rsp = 0x7fff001fec18;

    // 0x140115d96: mov rax, qword ptr [r12 + 0x80]
    rax = v24737;

    // 0x140115d9e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v24624;

    // 0x140115dc5: or edi, esi
    rdi = 0x8c0000b4;

    // 0x140115dcc: and esi, 0xff0000
    rsi = 0xd40000;

    // 0x140115dd5: and edx, 0xff00
    rdx = 0xd500;

    // 0x140115ddf: or r10d, esi
    r10 = 0x8cd4d5b4;

    // 0x140115de2: xor r9d, r9d
    r9 = 0x0;

    // 0x140115def: cmovne r8, rcx
    r8 = v24809;

    // 0x140115dfe: cmove r11, rbx
    r11 = v24944;

    // 0x140115e02: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v13593;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t299;
    *(uint8_t*)0x7fff001fee4e = t300;
    *(uint8_t*)0x7fff001fee4d = t301;
    *(uint8_t*)0x7fff001fee4c = t302;
    *(uint8_t*)0x7fff001fee4b = t303;
    *(uint8_t*)0x7fff001fee4a = t304;
    *(uint8_t*)0x7fff001fee49 = t305;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t306;
    *(uint8_t*)0x7fff001fee76 = t307;
    *(uint8_t*)0x7fff001fee75 = t308;
    *(uint8_t*)0x7fff001fee74 = t309;
    *(uint8_t*)0x7fff001fee73 = t310;
    *(uint8_t*)0x7fff001fee72 = t311;
    *(uint8_t*)0x7fff001fee71 = t312;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t313;
    *(uint8_t*)0x7fff001fee96 = t314;
    *(uint8_t*)0x7fff001fee95 = t315;
    *(uint8_t*)0x7fff001fee94 = t316;
    *(uint8_t*)0x7fff001fee93 = t317;
    *(uint8_t*)0x7fff001fee92 = t318;
    *(uint8_t*)0x7fff001fee91 = t319;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t320;
    *(uint8_t*)0x7fff001feece = t321;
    *(uint8_t*)0x7fff001feecd = t322;
    *(uint8_t*)0x7fff001feecc = t323;
    *(uint8_t*)0x7fff001feecb = t324;
    *(uint8_t*)0x7fff001feeca = t325;
    *(uint8_t*)0x7fff001feec9 = t326;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t327;
    *(uint8_t*)0x7fff001fee26 = t328;
    *(uint8_t*)0x7fff001fee25 = t329;
    *(uint8_t*)0x7fff001fee24 = t330;
    *(uint8_t*)0x7fff001fee23 = t331;
    *(uint8_t*)0x7fff001fee22 = t332;
    *(uint8_t*)0x7fff001fee21 = t333;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t334;
    *(uint8_t*)0x7fff001fef2e = t335;
    *(uint8_t*)0x7fff001fef2d = t336;
    *(uint8_t*)0x7fff001fef2c = t337;
    *(uint8_t*)0x7fff001fef2b = t338;
    *(uint8_t*)0x7fff001fef2a = t339;
    *(uint8_t*)0x7fff001fef29 = t340;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t341;
    *(uint8_t*)0x7fff001fef3e = t342;
    *(uint8_t*)0x7fff001fef3d = t343;
    *(uint8_t*)0x7fff001fef3c = t344;
    *(uint8_t*)0x7fff001fef3b = t345;
    *(uint8_t*)0x7fff001fef3a = t346;
    *(uint8_t*)0x7fff001fef39 = t347;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t348;
    *(uint8_t*)0x7fff001fef46 = t349;
    *(uint8_t*)0x7fff001fef45 = t350;
    *(uint8_t*)0x7fff001fef44 = t351;
    *(uint8_t*)0x7fff001fef43 = t352;
    *(uint8_t*)0x7fff001fef42 = t353;
    *(uint8_t*)0x7fff001fef41 = t354;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t355;
    *(uint8_t*)0x7fff001fef66 = t356;
    *(uint8_t*)0x7fff001fef65 = t357;
    *(uint8_t*)0x7fff001fef64 = t358;
    *(uint8_t*)0x7fff001fef63 = t359;
    *(uint8_t*)0x7fff001fef62 = t360;
    *(uint8_t*)0x7fff001fef61 = t361;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t362;
    *(uint8_t*)0x7fff001fef96 = t363;
    *(uint8_t*)0x7fff001fef95 = t364;
    *(uint8_t*)0x7fff001fef94 = t365;
    *(uint8_t*)0x7fff001fef93 = t366;
    *(uint8_t*)0x7fff001fef92 = t367;
    *(uint8_t*)0x7fff001fef91 = t368;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t369;
    *(uint8_t*)0x7fff001fef9e = t370;
    *(uint8_t*)0x7fff001fef9d = t371;
    *(uint8_t*)0x7fff001fef9c = t372;
    *(uint8_t*)0x7fff001fef9b = t373;
    *(uint8_t*)0x7fff001fef9a = t374;
    *(uint8_t*)0x7fff001fef99 = t375;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t376;
    *(uint8_t*)0x7fff001fefb6 = t377;
    *(uint8_t*)0x7fff001fefb5 = t378;
    *(uint8_t*)0x7fff001fefb4 = t379;
    *(uint8_t*)0x7fff001fefb3 = t380;
    *(uint8_t*)0x7fff001fefb2 = t381;
    *(uint8_t*)0x7fff001fefb1 = t382;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140471d6a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141eef729: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141eef73a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141588f21: push rbp
    *(uint8_t*)0x7fff001fee37 = t355;
    *(uint8_t*)0x7fff001fee36 = t356;
    *(uint8_t*)0x7fff001fee35 = t357;
    *(uint8_t*)0x7fff001fee34 = t358;
    *(uint8_t*)0x7fff001fee33 = t359;
    *(uint8_t*)0x7fff001fee32 = t360;
    *(uint8_t*)0x7fff001fee31 = t361;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141588f3c: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x141588fe7: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v2884;

    // 0x14158900d: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2929;

    // 0x141589063: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141589083: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x66367eb7e8002a29;

    // 0x141589089: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v3169;

    // 0x14158909d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x66367eb7e8002a2a;

    // 0x1415890b0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8b9fc95f4e1d8cf4;

    // 0x1415890b7: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v3218;

    // 0x1415890c8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8b9fc95f4e1d8cf3;

    // 0x1415890cf: mov qword ptr [rbp - 0x148], r10
    *(uint64_t*)0x7fff001fece8 = v3248;

    // 0x1415890f6: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3314;

    // 0x141589121: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3150;

    // 0x14158912f: mov qword ptr [rbp - 0x150], r14
    *(uint64_t*)0x7fff001fece0 = v2792;

    // 0x141589155: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1e55a2b1e847d957;

    // 0x14158915b: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v3458;

    // 0x14158916e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1e55a2b1e847d958;

    // 0x141589217: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v3199;

    // 0x141589222: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v3682;

    // 0x1415892b5: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3845;

    // 0x14158935d: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v3872;

    // 0x1415893a3: mov qword ptr [rbp - 0x140], r15
    *(uint64_t*)0x7fff001fecf0 = v4117;

    // 0x1415893f8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf80d0421a1c40b5;

    // 0x141589408: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4233;

    // 0x141589473: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v3499;

    // 0x141589485: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4389;

    // 0x1415894b2: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v4444;

    // 0x1415894fa: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v4531;

    // 0x14158950e: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t383;
    *(uint8_t*)0x7fff001fedde = t384;
    *(uint8_t*)0x7fff001feddd = t385;
    *(uint8_t*)0x7fff001feddc = t386;
    *(uint8_t*)0x7fff001feddb = t387;
    *(uint8_t*)0x7fff001fedda = t388;
    *(uint8_t*)0x7fff001fedd9 = t389;
    *(uint64_t*)0x7fff001fedd8 = v4253;

    // 0x141589548: mov qword ptr [rbp - 0xc8], r15
    *(uint64_t*)0x7fff001fed68 = v4629;

    // 0x141589558: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4656;

    // 0x141589563: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t390;
    *(uint8_t*)0x7fff001fedee = t391;
    *(uint8_t*)0x7fff001feded = t392;
    *(uint8_t*)0x7fff001fedec = t393;
    *(uint8_t*)0x7fff001fedeb = t394;
    *(uint8_t*)0x7fff001fedea = t395;
    *(uint8_t*)0x7fff001fede9 = t396;
    *(uint64_t*)0x7fff001fede8 = v4669;

    // 0x14158956b: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t397;
    *(uint8_t*)0x7fff001fee06 = t398;
    *(uint8_t*)0x7fff001fee05 = t399;
    *(uint8_t*)0x7fff001fee04 = t400;
    *(uint8_t*)0x7fff001fee03 = t401;
    *(uint8_t*)0x7fff001fee02 = t402;
    *(uint8_t*)0x7fff001fee01 = t403;
    *(uint64_t*)0x7fff001fee00 = v4682;

    // 0x141589573: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t404;
    *(uint8_t*)0x7fff001fedfe = t405;
    *(uint8_t*)0x7fff001fedfd = t406;
    *(uint8_t*)0x7fff001fedfc = t407;
    *(uint8_t*)0x7fff001fedfb = t408;
    *(uint8_t*)0x7fff001fedfa = t409;
    *(uint8_t*)0x7fff001fedf9 = t410;
    *(uint64_t*)0x7fff001fedf8 = v4695;

    // 0x14158957e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t411;
    *(uint8_t*)0x7fff001fedae = t412;
    *(uint8_t*)0x7fff001fedad = t413;
    *(uint8_t*)0x7fff001fedac = t414;
    *(uint8_t*)0x7fff001fedab = t415;
    *(uint8_t*)0x7fff001fedaa = t416;
    *(uint8_t*)0x7fff001feda9 = t417;
    *(uint64_t*)0x7fff001feda8 = v4708;

    // 0x14158958c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t418;
    *(uint8_t*)0x7fff001fed66 = t419;
    *(uint8_t*)0x7fff001fed65 = t420;
    *(uint8_t*)0x7fff001fed64 = t421;
    *(uint8_t*)0x7fff001fed63 = t422;
    *(uint8_t*)0x7fff001fed62 = t423;
    *(uint8_t*)0x7fff001fed61 = t424;
    *(uint64_t*)0x7fff001fed60 = v4721;

    // 0x14158959a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t425;
    *(uint8_t*)0x7fff001fed5e = t426;
    *(uint8_t*)0x7fff001fed5d = t427;
    *(uint8_t*)0x7fff001fed5c = t428;
    *(uint8_t*)0x7fff001fed5b = t429;
    *(uint8_t*)0x7fff001fed5a = t430;
    *(uint8_t*)0x7fff001fed59 = t431;
    *(uint64_t*)0x7fff001fed58 = v4734;

    // 0x1415895a8: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t432;
    *(uint8_t*)0x7fff001fed4e = t433;
    *(uint8_t*)0x7fff001fed4d = t434;
    *(uint8_t*)0x7fff001fed4c = t435;
    *(uint8_t*)0x7fff001fed4b = t436;
    *(uint8_t*)0x7fff001fed4a = t437;
    *(uint8_t*)0x7fff001fed49 = t438;
    *(uint64_t*)0x7fff001fed48 = v4747;

    // 0x1415895b6: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t439;
    *(uint8_t*)0x7fff001fed36 = t440;
    *(uint8_t*)0x7fff001fed35 = t441;
    *(uint8_t*)0x7fff001fed34 = t442;
    *(uint8_t*)0x7fff001fed33 = t443;
    *(uint8_t*)0x7fff001fed32 = t444;
    *(uint8_t*)0x7fff001fed31 = t445;
    *(uint64_t*)0x7fff001fed30 = v4760;

    // 0x1415895c4: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t446;
    *(uint8_t*)0x7fff001fed9e = t447;
    *(uint8_t*)0x7fff001fed9d = t448;
    *(uint8_t*)0x7fff001fed9c = t449;
    *(uint8_t*)0x7fff001fed9b = t450;
    *(uint8_t*)0x7fff001fed9a = t451;
    *(uint8_t*)0x7fff001fed99 = t452;
    *(uint64_t*)0x7fff001fed98 = v4773;

    // 0x1415895e4: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4792;

    // 0x1415895fe: and ecx, esi
    *(bytes<0>*)<sym> = t453;

    // 0x141589603: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t454;
    *(uint8_t*)0x7fff001fedb6 = t455;
    *(uint8_t*)0x7fff001fedb5 = t456;
    *(uint8_t*)0x7fff001fedb4 = t457;
    *(uint8_t*)0x7fff001fedb3 = t458;
    *(uint8_t*)0x7fff001fedb2 = t459;
    *(uint8_t*)0x7fff001fedb1 = t460;
    *(uint64_t*)0x7fff001fedb0 = v4814;

    // 0x141589633: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t461;
    *(uint8_t*)0x7fff001fed0e = t462;
    *(uint8_t*)0x7fff001fed0d = t463;
    *(uint8_t*)0x7fff001fed0c = t464;
    *(uint8_t*)0x7fff001fed0b = t465;
    *(uint8_t*)0x7fff001fed0a = t466;
    *(uint8_t*)0x7fff001fed09 = t467;
    *(uint64_t*)0x7fff001fed08 = v4883;

    // 0x1415896bf: mov qword ptr [rbp - 0x108], rbx
    *(uint64_t*)0x7fff001fed28 = v4807;

    // 0x14158975e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5234;

    // 0x14158977c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5271;

    // 0x1415897b4: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v5344;

    // 0x14158989a: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v5610;

    // 0x1415898ba: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t468;
    *(uint8_t*)0x7fff001fed7e = t469;
    *(uint8_t*)0x7fff001fed7d = t470;
    *(uint8_t*)0x7fff001fed7c = t471;
    *(uint8_t*)0x7fff001fed7b = t472;
    *(uint8_t*)0x7fff001fed7a = t473;
    *(uint8_t*)0x7fff001fed79 = t474;
    *(uint64_t*)0x7fff001fed78 = v4786;

    // 0x1415898ed: cmp r14, rcx
    *(bytes<0>*)<sym> = t475;

    // 0x141589932: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t476;
    *(uint8_t*)0x7fff001fed76 = t477;
    *(uint8_t*)0x7fff001fed75 = t478;
    *(uint8_t*)0x7fff001fed74 = t479;
    *(uint8_t*)0x7fff001fed73 = t480;
    *(uint8_t*)0x7fff001fed72 = t481;
    *(uint8_t*)0x7fff001fed71 = t482;
    *(uint64_t*)0x7fff001fed70 = v5790;

    // 0x141589973: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v5737;

    // 0x14158997a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t483;
    *(uint8_t*)0x7fff001fee0e = t484;
    *(uint8_t*)0x7fff001fee0d = t485;
    *(uint8_t*)0x7fff001fee0c = t486;
    *(uint8_t*)0x7fff001fee0b = t487;
    *(uint8_t*)0x7fff001fee0a = t488;
    *(uint8_t*)0x7fff001fee09 = t489;
    *(uint64_t*)0x7fff001fee08 = v5895;

    // 0x14158998f: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5923;

    // 0x1415899db: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t490;
    *(uint8_t*)0x7fff001fed8e = t491;
    *(uint8_t*)0x7fff001fed8d = t492;
    *(uint8_t*)0x7fff001fed8c = t493;
    *(uint8_t*)0x7fff001fed8b = t494;
    *(uint8_t*)0x7fff001fed8a = t495;
    *(uint8_t*)0x7fff001fed89 = t496;
    *(uint64_t*)0x7fff001fed88 = v5975;

    // 0x141589a2a: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t497;
    *(uint8_t*)0x7fff001fedee = t498;
    *(uint8_t*)0x7fff001feded = t499;
    *(uint8_t*)0x7fff001fedec = t500;
    *(uint8_t*)0x7fff001fedeb = t501;
    *(uint8_t*)0x7fff001fedea = t502;
    *(uint8_t*)0x7fff001fede9 = t503;
    *(uint64_t*)0x7fff001fede8 = v6150;

    // 0x141589a37: mov r9d, r12d
    *(bytes<0>*)<sym> = t504;

    // 0x141589a3a: and r9d, ecx
    *(bytes<0>*)<sym> = t505;

    // 0x141589a43: mov eax, r12d
    *(bytes<0>*)<sym> = t504;

    // 0x141589a46: and eax, r10d
    *(bytes<0>*)<sym> = t506;

    // 0x141589a49: add eax, eax
    *(bytes<0>*)<sym> = t507;

    // 0x141589a4b: add r10d, r12d
    *(bytes<0>*)<sym> = t508;

    // 0x141589a4e: and r10d, ecx
    *(bytes<0>*)<sym> = t509;

    // 0x141589a51: neg eax
    *(bytes<0>*)<sym> = t510;

    // 0x141589a53: add eax, r12d
    *(bytes<0>*)<sym> = t511;

    // 0x141589a56: add eax, 0x3da8f24d
    *(bytes<0>*)<sym> = t512;

    // 0x141589a5b: and eax, ecx
    *(bytes<0>*)<sym> = t513;

    // 0x141589a64: mov esi, edx
    *(bytes<0>*)<sym> = t514;

    // 0x141589a66: and esi, ecx
    *(bytes<0>*)<sym> = t515;

    // 0x141589a6f: and r8d, 0x1c92dec
    *(bytes<0>*)<sym> = t516;

    // 0x141589a78: cmp eax, r10d
    *(bytes<0>*)<sym> = t517;

    // 0x141589a7f: cmp r10d, r9d
    *(bytes<0>*)<sym> = t518;

    // 0x141589a82: adc edx, 0xe496f6
    *(bytes<0>*)<sym> = t519;

    // 0x141589a8b: sub r10d, r8d
    *(bytes<0>*)<sym> = t520;

    // 0x141589a8e: sub r10d, edi
    *(bytes<0>*)<sym> = t521;

    // 0x141589a9b: and r9d, ecx
    *(bytes<0>*)<sym> = t522;

    // 0x141589a9e: and edx, ecx
    *(bytes<0>*)<sym> = t523;

    // 0x141589ab2: or r8d, edi
    *(bytes<0>*)<sym> = t524;

    // 0x141589abc: cmp r9d, edx
    *(bytes<0>*)<sym> = t525;

    // 0x141589ac9: cmp edx, esi
    *(bytes<0>*)<sym> = t526;

    // 0x141589ae1: movzx eax, r8b
    *(bytes<0>*)<sym> = t527;
    *(bytes<0>*)<sym> = t528;

    // 0x141589b0b: mov r11d, r12d
    *(bytes<0>*)<sym> = t504;

    // 0x141589b0e: and r11d, eax
    *(bytes<0>*)<sym> = t529;

    // 0x141589b17: mov ecx, r12d
    *(bytes<0>*)<sym> = t504;

    // 0x141589b1a: and ecx, r15d
    *(bytes<0>*)<sym> = t530;

    // 0x141589b1d: add ecx, ecx
    *(bytes<0>*)<sym> = t531;

    // 0x141589b1f: add r15d, r12d
    *(bytes<0>*)<sym> = t532;

    // 0x141589b22: and r15d, eax
    *(bytes<0>*)<sym> = t533;

    // 0x141589b25: neg ecx
    *(bytes<0>*)<sym> = t534;

    // 0x141589b27: add ecx, r12d
    *(bytes<0>*)<sym> = t535;

    // 0x141589b2a: add ecx, 0x84c11ed
    *(bytes<0>*)<sym> = t536;

    // 0x141589b30: and ecx, eax
    *(bytes<0>*)<sym> = t537;

    // 0x141589b39: mov ebx, edx
    *(bytes<0>*)<sym> = t538;

    // 0x141589b3b: and ebx, eax
    *(bytes<0>*)<sym> = t539;

    // 0x141589b44: and r13d, 0x53e244
    *(bytes<0>*)<sym> = t540;

    // 0x141589b4e: cmp ecx, r15d
    *(bytes<0>*)<sym> = t541;

    // 0x141589b55: cmp r15d, r11d
    *(bytes<0>*)<sym> = t542;

    // 0x141589b58: adc edx, 0x1029f122
    *(bytes<0>*)<sym> = t543;

    // 0x141589b61: sub r11d, r13d
    *(bytes<0>*)<sym> = t544;

    // 0x141589b64: sub r11d, r8d
    *(bytes<0>*)<sym> = t545;

    // 0x141589b71: and r15d, eax
    *(bytes<0>*)<sym> = t546;

    // 0x141589b83: and edx, eax
    *(bytes<0>*)<sym> = t547;

    // 0x141589b85: or r13d, r8d
    *(bytes<0>*)<sym> = t548;

    // 0x141589b8f: cmp r15d, edx
    *(bytes<0>*)<sym> = t549;

    // 0x141589b9c: cmp edx, ebx
    *(bytes<0>*)<sym> = t550;

    // 0x141589ba9: movzx edx, r11b
    *(bytes<0>*)<sym> = t551;
    *(bytes<0>*)<sym> = t552;

    // 0x141589bfd: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6946;

    // 0x141589c32: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v7007;

    // 0x141589c3a: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v7020;

    // 0x141589cd3: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x141589cee: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x141589cf9: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0xfff80001;

    // 0x141589d17: mov qword ptr [r9 + r15], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x23;
    *(uint8_t*)0x7fff001ff009 = 0xea;
    *(uint64_t*)0x7fff001ff008 = v7276;

    // 0x141589d1d: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x141589d27: mov qword ptr [rbx], rax
    *(uint8_t*)0x7fff001fee47 = t553;
    *(uint8_t*)0x7fff001fee46 = t554;
    *(uint8_t*)0x7fff001fee45 = t555;
    *(uint8_t*)0x7fff001fee44 = t556;
    *(uint8_t*)0x7fff001fee43 = t557;
    *(uint8_t*)0x7fff001fee42 = t558;
    *(uint8_t*)0x7fff001fee41 = t559;
    *(uint64_t*)0x7fff001fee40 = v7306;

    // 0x141589d2e: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t560;
    *(uint8_t*)0x7fff001fee4e = t561;
    *(uint8_t*)0x7fff001fee4d = t562;
    *(uint8_t*)0x7fff001fee4c = t563;
    *(uint8_t*)0x7fff001fee4b = t564;
    *(uint8_t*)0x7fff001fee4a = t565;
    *(uint8_t*)0x7fff001fee49 = t566;
    *(uint64_t*)0x7fff001fee48 = v7319;

    // 0x141589d32: mov qword ptr [rbx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t567;
    *(uint8_t*)0x7fff001fee76 = t568;
    *(uint8_t*)0x7fff001fee75 = t569;
    *(uint8_t*)0x7fff001fee74 = t570;
    *(uint8_t*)0x7fff001fee73 = t571;
    *(uint8_t*)0x7fff001fee72 = t572;
    *(uint8_t*)0x7fff001fee71 = t573;
    *(uint64_t*)0x7fff001fee70 = v6968;

    // 0x141589d39: mov qword ptr [rbx + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t574;
    *(uint8_t*)0x7fff001fee96 = t575;
    *(uint8_t*)0x7fff001fee95 = t576;
    *(uint8_t*)0x7fff001fee94 = t577;
    *(uint8_t*)0x7fff001fee93 = t578;
    *(uint8_t*)0x7fff001fee92 = t579;
    *(uint8_t*)0x7fff001fee91 = t580;
    *(uint64_t*)0x7fff001fee90 = v7068;

    // 0x141589db4: mov qword ptr [rbx + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t581;
    *(uint8_t*)0x7fff001fef2e = t582;
    *(uint8_t*)0x7fff001fef2d = t583;
    *(uint8_t*)0x7fff001fef2c = t584;
    *(uint8_t*)0x7fff001fef2b = t585;
    *(uint8_t*)0x7fff001fef2a = t586;
    *(uint8_t*)0x7fff001fef29 = t587;
    *(uint64_t*)0x7fff001fef28 = v7520;

    // 0x141589e2b: mov qword ptr [rbx + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v7635;

    // 0x141589e89: mov qword ptr [rbx + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t588;
    *(uint8_t*)0x7fff001fef3e = t589;
    *(uint8_t*)0x7fff001fef3d = t590;
    *(uint8_t*)0x7fff001fef3c = t591;
    *(uint8_t*)0x7fff001fef3b = t592;
    *(uint8_t*)0x7fff001fef3a = t593;
    *(uint8_t*)0x7fff001fef39 = t594;
    *(uint64_t*)0x7fff001fef38 = v7724;

    // 0x141589eb3: mov qword ptr [rbx + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t595;
    *(uint8_t*)0x7fff001fef46 = t596;
    *(uint8_t*)0x7fff001fef45 = t597;
    *(uint8_t*)0x7fff001fef44 = t598;
    *(uint8_t*)0x7fff001fef43 = t599;
    *(uint8_t*)0x7fff001fef42 = t600;
    *(uint8_t*)0x7fff001fef41 = t601;
    *(uint64_t*)0x7fff001fef40 = v7755;

    // 0x141589edd: mov qword ptr [rbx + 0x108], rdx
    *(uint64_t*)0x7fff001fef48 = v7786;

    // 0x141589f07: mov qword ptr [rbx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t602;
    *(uint8_t*)0x7fff001fef66 = t603;
    *(uint8_t*)0x7fff001fef65 = t604;
    *(uint8_t*)0x7fff001fef64 = t605;
    *(uint8_t*)0x7fff001fef63 = t606;
    *(uint8_t*)0x7fff001fef62 = t607;
    *(uint8_t*)0x7fff001fef61 = t608;
    *(uint64_t*)0x7fff001fef60 = v7817;

    // 0x141589f38: movzx eax, al
    *(bytes<0>*)<sym> = t609;
    *(bytes<0>*)<sym> = t610;

    // 0x141589f4e: mov qword ptr [rbx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t611;
    *(uint8_t*)0x7fff001fef96 = t612;
    *(uint8_t*)0x7fff001fef95 = t613;
    *(uint8_t*)0x7fff001fef94 = t614;
    *(uint8_t*)0x7fff001fef93 = t615;
    *(uint8_t*)0x7fff001fef92 = t616;
    *(uint8_t*)0x7fff001fef91 = t617;
    *(uint64_t*)0x7fff001fef90 = v7920;

    // 0x141589f7b: mov eax, r10d
    *(bytes<0>*)<sym> = t618;

    // 0x141589f7e: and eax, 0xbca52b74
    *(bytes<0>*)<sym> = t619;

    // 0x141589fe0: and r10d, 0x29ac8551
    *(bytes<0>*)<sym> = t620;

    // 0x141589fe7: cmp r8, rax
    *(bytes<0>*)<sym> = t621;

    // 0x141589fea: adc edi, 0
    *(bytes<0>*)<sym> = t622;

    // 0x141589ff0: cmp r8, rsi
    *(bytes<0>*)<sym> = t623;

    // 0x141589ff3: sbb edi, r10d
    *(bytes<0>*)<sym> = t624;

    // 0x141589ff6: mov qword ptr [rbx + 0x158], r11
    *(uint8_t*)0x7fff001fef9f = t625;
    *(uint8_t*)0x7fff001fef9e = t626;
    *(uint8_t*)0x7fff001fef9d = t627;
    *(uint8_t*)0x7fff001fef9c = t628;
    *(uint8_t*)0x7fff001fef9b = t629;
    *(uint8_t*)0x7fff001fef9a = t630;
    *(uint8_t*)0x7fff001fef99 = t631;
    *(uint64_t*)0x7fff001fef98 = v7976;

    // 0x141589ffd: add edi, 0x34d642a8
    *(bytes<0>*)<sym> = t632;

    // 0x14158a0b9: mov qword ptr [rbx + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t633;
    *(uint8_t*)0x7fff001fefb6 = t634;
    *(uint8_t*)0x7fff001fefb5 = t635;
    *(uint8_t*)0x7fff001fefb4 = t636;
    *(uint8_t*)0x7fff001fefb3 = t637;
    *(uint8_t*)0x7fff001fefb2 = t638;
    *(uint8_t*)0x7fff001fefb1 = t639;
    *(uint64_t*)0x7fff001fefb0 = v8390;

    // 0x14158a13b: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t640;
    *(uint8_t*)0x7fff001fefde = t641;
    *(uint8_t*)0x7fff001fefdd = t642;
    *(uint8_t*)0x7fff001fefdc = t643;
    *(uint8_t*)0x7fff001fefdb = t644;
    *(uint8_t*)0x7fff001fefda = t645;
    *(uint8_t*)0x7fff001fefd9 = t646;
    *(uint64_t*)0x7fff001fefd8 = v8527;

    // 0x1403ac9d4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xc9;
    *(uint64_t*)0x7fff001feff8 = 0x1403ac9d8;

    // 0x14039cf3b: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x14039cf40;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t647;
    *(uint8_t*)0x7fff001fee3e = t648;
    *(uint8_t*)0x7fff001fee3d = t649;
    *(uint8_t*)0x7fff001fee3c = t650;
    *(uint8_t*)0x7fff001fee3b = t651;
    *(uint8_t*)0x7fff001fee3a = t652;
    *(uint8_t*)0x7fff001fee39 = t653;
    *(uint64_t*)0x7fff001fee38 = v8786;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t654;
    *(uint8_t*)0x7fff001fee66 = t655;
    *(uint8_t*)0x7fff001fee65 = t656;
    *(uint8_t*)0x7fff001fee64 = t657;
    *(uint8_t*)0x7fff001fee63 = t658;
    *(uint8_t*)0x7fff001fee62 = t659;
    *(uint8_t*)0x7fff001fee61 = t660;
    *(uint64_t*)0x7fff001fee60 = v8792;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v8796;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t661;
    *(uint8_t*)0x7fff001fee86 = t662;
    *(uint8_t*)0x7fff001fee85 = t663;
    *(uint8_t*)0x7fff001fee84 = t664;
    *(uint8_t*)0x7fff001fee83 = t665;
    *(uint8_t*)0x7fff001fee82 = t666;
    *(uint8_t*)0x7fff001fee81 = t667;
    *(uint64_t*)0x7fff001fee80 = v8798;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t668;
    *(uint8_t*)0x7fff001feebe = t669;
    *(uint8_t*)0x7fff001feebd = t670;
    *(uint8_t*)0x7fff001feebc = t671;
    *(uint8_t*)0x7fff001feebb = t672;
    *(uint8_t*)0x7fff001feeba = t673;
    *(uint8_t*)0x7fff001feeb9 = t674;
    *(uint64_t*)0x7fff001feeb8 = v8806;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v8818;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v9072;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v9086;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v9120;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v9133;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t675;
    *(uint8_t*)0x7fff001fee1e = t676;
    *(uint8_t*)0x7fff001fee1d = t677;
    *(uint8_t*)0x7fff001fee1c = t678;
    *(uint8_t*)0x7fff001fee1b = t679;
    *(uint8_t*)0x7fff001fee1a = t680;
    *(uint8_t*)0x7fff001fee19 = t681;
    *(uint64_t*)0x7fff001fee18 = v8836;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v9195;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t682;
    *(uint8_t*)0x7fff001fef1e = t683;
    *(uint8_t*)0x7fff001fef1d = t684;
    *(uint8_t*)0x7fff001fef1c = t685;
    *(uint8_t*)0x7fff001fef1b = t686;
    *(uint8_t*)0x7fff001fef1a = t687;
    *(uint8_t*)0x7fff001fef19 = t688;
    *(uint64_t*)0x7fff001fef18 = v8816;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v9211;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t689;
    *(uint8_t*)0x7fff001fef2e = t690;
    *(uint8_t*)0x7fff001fef2d = t691;
    *(uint8_t*)0x7fff001fef2c = t692;
    *(uint8_t*)0x7fff001fef2b = t693;
    *(uint8_t*)0x7fff001fef2a = t694;
    *(uint8_t*)0x7fff001fef29 = t695;
    *(uint64_t*)0x7fff001fef28 = v8820;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t696;
    *(uint8_t*)0x7fff001fef36 = t697;
    *(uint8_t*)0x7fff001fef35 = t698;
    *(uint8_t*)0x7fff001fef34 = t699;
    *(uint8_t*)0x7fff001fef33 = t700;
    *(uint8_t*)0x7fff001fef32 = t701;
    *(uint8_t*)0x7fff001fef31 = t702;
    *(uint64_t*)0x7fff001fef30 = v8822;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v8824;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t703;
    *(uint8_t*)0x7fff001fef56 = t704;
    *(uint8_t*)0x7fff001fef55 = t705;
    *(uint8_t*)0x7fff001fef54 = t706;
    *(uint8_t*)0x7fff001fef53 = t707;
    *(uint8_t*)0x7fff001fef52 = t708;
    *(uint8_t*)0x7fff001fef51 = t709;
    *(uint64_t*)0x7fff001fef50 = v8828;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v8830;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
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

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t710;
    *(uint8_t*)0x7fff001fef86 = t711;
    *(uint8_t*)0x7fff001fef85 = t712;
    *(uint8_t*)0x7fff001fef84 = t713;
    *(uint8_t*)0x7fff001fef83 = t714;
    *(uint8_t*)0x7fff001fef82 = t715;
    *(uint8_t*)0x7fff001fef81 = t716;
    *(uint64_t*)0x7fff001fef80 = v9208;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t717;
    *(uint8_t*)0x7fff001fef8e = t718;
    *(uint8_t*)0x7fff001fef8d = t719;
    *(uint8_t*)0x7fff001fef8c = t720;
    *(uint8_t*)0x7fff001fef8b = t721;
    *(uint8_t*)0x7fff001fef8a = t722;
    *(uint8_t*)0x7fff001fef89 = t723;
    *(uint64_t*)0x7fff001fef88 = v8838;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t724;
    *(uint8_t*)0x7fff001fefa6 = t725;
    *(uint8_t*)0x7fff001fefa5 = t726;
    *(uint8_t*)0x7fff001fefa4 = t727;
    *(uint8_t*)0x7fff001fefa3 = t728;
    *(uint8_t*)0x7fff001fefa2 = t729;
    *(uint8_t*)0x7fff001fefa1 = t730;
    *(uint64_t*)0x7fff001fefa0 = v8842;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14007eb0e: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v9511;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v9533;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t731;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = v8899;
    *(uint8_t*)0x7fff001fedae = v8900;
    *(uint8_t*)0x7fff001fedad = v8901;
    *(uint8_t*)0x7fff001fedac = v8902;
    *(uint8_t*)0x7fff001fedab = v8903;
    *(uint8_t*)0x7fff001fedaa = v8904;
    *(uint8_t*)0x7fff001feda9 = v8905;
    *(uint8_t*)0x7fff001feda7 = v8880;
    *(uint8_t*)0x7fff001feda6 = v8881;
    *(uint8_t*)0x7fff001feda5 = v8882;
    *(uint8_t*)0x7fff001feda4 = v8883;
    *(uint8_t*)0x7fff001feda3 = v8884;
    *(uint8_t*)0x7fff001feda2 = v8885;
    *(uint8_t*)0x7fff001feda1 = v8886;
    *(uint128_t*)0x7fff001feda0 = v9566;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t732;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v8929;
    *(uint8_t*)0x7fff001fedce = v8930;
    *(uint8_t*)0x7fff001fedcd = v8931;
    *(uint8_t*)0x7fff001fedcc = v8932;
    *(uint8_t*)0x7fff001fedcb = v8933;
    *(uint8_t*)0x7fff001fedca = v8934;
    *(uint8_t*)0x7fff001fedc9 = v8935;
    *(uint8_t*)0x7fff001fedc7 = v8910;
    *(uint8_t*)0x7fff001fedc6 = v8911;
    *(uint8_t*)0x7fff001fedc5 = v8912;
    *(uint8_t*)0x7fff001fedc4 = v8913;
    *(uint8_t*)0x7fff001fedc3 = v8914;
    *(uint8_t*)0x7fff001fedc2 = v8915;
    *(uint8_t*)0x7fff001fedc1 = v8916;
    *(uint128_t*)0x7fff001fedc0 = v9643;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t733;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v8970;
    *(uint8_t*)0x7fff001fedee = v8971;
    *(uint8_t*)0x7fff001feded = v8972;
    *(uint8_t*)0x7fff001fedec = v8973;
    *(uint8_t*)0x7fff001fedeb = v8974;
    *(uint8_t*)0x7fff001fedea = v8975;
    *(uint8_t*)0x7fff001fede9 = v8976;
    *(uint8_t*)0x7fff001fede7 = v8959;
    *(uint8_t*)0x7fff001fede6 = v8960;
    *(uint8_t*)0x7fff001fede5 = v8961;
    *(uint8_t*)0x7fff001fede4 = v8962;
    *(uint8_t*)0x7fff001fede3 = v8963;
    *(uint8_t*)0x7fff001fede2 = v8964;
    *(uint8_t*)0x7fff001fede1 = v8965;
    *(uint128_t*)0x7fff001fede0 = v9720;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t734;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = v9076;
    *(uint8_t*)0x7fff001fee2e = v9077;
    *(uint8_t*)0x7fff001fee2d = v9078;
    *(uint8_t*)0x7fff001fee2c = v9079;
    *(uint8_t*)0x7fff001fee2b = v9080;
    *(uint8_t*)0x7fff001fee2a = v9081;
    *(uint8_t*)0x7fff001fee29 = v9082;
    *(uint8_t*)0x7fff001fee27 = v9038;
    *(uint8_t*)0x7fff001fee26 = v9039;
    *(uint8_t*)0x7fff001fee25 = v9040;
    *(uint8_t*)0x7fff001fee24 = v9041;
    *(uint8_t*)0x7fff001fee23 = v9042;
    *(uint8_t*)0x7fff001fee22 = v9043;
    *(uint8_t*)0x7fff001fee21 = v9044;
    *(uint128_t*)0x7fff001fee20 = v9873;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee50 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t735;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = v9266;
    *(uint8_t*)0x7fff001fee8e = v9267;
    *(uint8_t*)0x7fff001fee8d = v9268;
    *(uint8_t*)0x7fff001fee8c = v9269;
    *(uint8_t*)0x7fff001fee8b = v9270;
    *(uint8_t*)0x7fff001fee8a = v9271;
    *(uint8_t*)0x7fff001fee89 = v9272;
    *(uint8_t*)0x7fff001fee87 = v9255;
    *(uint8_t*)0x7fff001fee86 = v9256;
    *(uint8_t*)0x7fff001fee85 = v9257;
    *(uint8_t*)0x7fff001fee84 = v9258;
    *(uint8_t*)0x7fff001fee83 = v9259;
    *(uint8_t*)0x7fff001fee82 = v9260;
    *(uint8_t*)0x7fff001fee81 = v9261;
    *(uint128_t*)0x7fff001fee80 = v10102;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t736;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v9288;
    *(uint8_t*)0x7fff001fee9e = v9289;
    *(uint8_t*)0x7fff001fee9d = v9290;
    *(uint8_t*)0x7fff001fee9c = v9291;
    *(uint8_t*)0x7fff001fee9b = v9292;
    *(uint8_t*)0x7fff001fee9a = v9293;
    *(uint8_t*)0x7fff001fee99 = v9294;
    *(uint8_t*)0x7fff001fee97 = v9277;
    *(uint8_t*)0x7fff001fee96 = v9278;
    *(uint8_t*)0x7fff001fee95 = v9279;
    *(uint8_t*)0x7fff001fee94 = v9280;
    *(uint8_t*)0x7fff001fee93 = v9281;
    *(uint8_t*)0x7fff001fee92 = v9282;
    *(uint8_t*)0x7fff001fee91 = v9283;
    *(uint128_t*)0x7fff001fee90 = v10141;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t737;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v9329;
    *(uint8_t*)0x7fff001feebe = v9330;
    *(uint8_t*)0x7fff001feebd = v9331;
    *(uint8_t*)0x7fff001feebc = v9332;
    *(uint8_t*)0x7fff001feebb = v9333;
    *(uint8_t*)0x7fff001feeba = v9334;
    *(uint8_t*)0x7fff001feeb9 = v9335;
    *(uint8_t*)0x7fff001feeb7 = v9310;
    *(uint8_t*)0x7fff001feeb6 = v9311;
    *(uint8_t*)0x7fff001feeb5 = v9312;
    *(uint8_t*)0x7fff001feeb4 = v9313;
    *(uint8_t*)0x7fff001feeb3 = v9314;
    *(uint8_t*)0x7fff001feeb2 = v9315;
    *(uint8_t*)0x7fff001feeb1 = v9316;
    *(uint128_t*)0x7fff001feeb0 = v10218;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t738;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v9389;
    *(uint8_t*)0x7fff001feeee = v9390;
    *(uint8_t*)0x7fff001feeed = v9391;
    *(uint8_t*)0x7fff001feeec = v9392;
    *(uint8_t*)0x7fff001feeeb = v9393;
    *(uint8_t*)0x7fff001feeea = v9394;
    *(uint8_t*)0x7fff001feee9 = v9395;
    *(uint8_t*)0x7fff001feee7 = v9370;
    *(uint8_t*)0x7fff001feee6 = v9371;
    *(uint8_t*)0x7fff001feee5 = v9372;
    *(uint8_t*)0x7fff001feee4 = v9373;
    *(uint8_t*)0x7fff001feee3 = v9374;
    *(uint8_t*)0x7fff001feee2 = v9375;
    *(uint8_t*)0x7fff001feee1 = v9376;
    *(uint128_t*)0x7fff001feee0 = v10333;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t739;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = v9419;
    *(uint8_t*)0x7fff001feefe = v9420;
    *(uint8_t*)0x7fff001feefd = v9421;
    *(uint8_t*)0x7fff001feefc = v9422;
    *(uint8_t*)0x7fff001feefb = v9423;
    *(uint8_t*)0x7fff001feefa = v9424;
    *(uint8_t*)0x7fff001feef9 = v9425;
    *(uint8_t*)0x7fff001feef7 = v9400;
    *(uint8_t*)0x7fff001feef6 = v9401;
    *(uint8_t*)0x7fff001feef5 = v9402;
    *(uint8_t*)0x7fff001feef4 = v9403;
    *(uint8_t*)0x7fff001feef3 = v9404;
    *(uint8_t*)0x7fff001feef2 = v9405;
    *(uint8_t*)0x7fff001feef1 = v9406;
    *(uint128_t*)0x7fff001feef0 = v10372;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t740;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = v9430;
    *(uint8_t*)0x7fff001fef0e = v9431;
    *(uint8_t*)0x7fff001fef0d = v9432;
    *(uint8_t*)0x7fff001fef0c = v9433;
    *(uint8_t*)0x7fff001fef0b = v9434;
    *(uint8_t*)0x7fff001fef0a = v9435;
    *(uint8_t*)0x7fff001fef09 = v9436;
    *(uint8_t*)0x7fff001fef07 = v9411;
    *(uint8_t*)0x7fff001fef06 = v9412;
    *(uint8_t*)0x7fff001fef05 = v9413;
    *(uint8_t*)0x7fff001fef04 = v9414;
    *(uint8_t*)0x7fff001fef03 = v9415;
    *(uint8_t*)0x7fff001fef01 = v9417;
    *(uint128_t*)0x7fff001fef00 = v10411;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14123c359: mov qword ptr [r8 - 8], r10
    *(uint8_t*)0x7fff001feff7 = t741;
    *(uint8_t*)0x7fff001feff6 = t742;
    *(uint8_t*)0x7fff001feff5 = t743;
    *(uint8_t*)0x7fff001feff4 = t744;
    *(uint8_t*)0x7fff001feff3 = t745;
    *(uint8_t*)0x7fff001feff2 = t746;
    *(uint8_t*)0x7fff001feff1 = t747;
    *(uint64_t*)0x7fff001feff0 = v10559;

    // 0x14123c35d: mov qword ptr [r8 - 0x10], rsi
    *(uint8_t*)0x7fff001fefef = t748;
    *(uint8_t*)0x7fff001fefee = t749;
    *(uint8_t*)0x7fff001fefed = t750;
    *(uint8_t*)0x7fff001fefec = t751;
    *(uint8_t*)0x7fff001fefeb = t752;
    *(uint8_t*)0x7fff001fefea = t753;
    *(uint8_t*)0x7fff001fefe9 = t754;
    *(uint64_t*)0x7fff001fefe8 = v10549;

    // 0x14123c361: mov qword ptr [r8 - 0x18], r9
    *(uint8_t*)0x7fff001fefe7 = t755;
    *(uint8_t*)0x7fff001fefe6 = t756;
    *(uint8_t*)0x7fff001fefe5 = t757;
    *(uint8_t*)0x7fff001fefe4 = t758;
    *(uint8_t*)0x7fff001fefe3 = t759;
    *(uint8_t*)0x7fff001fefe2 = t760;
    *(uint8_t*)0x7fff001fefe1 = t761;
    *(uint64_t*)0x7fff001fefe0 = v10557;

    // 0x14123c365: mov qword ptr [r8 - 0x20], rdx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10547;

    // 0x14123c369: mov qword ptr [r8 - 0x28], rdi
    *(uint8_t*)0x7fff001fefd7 = t762;
    *(uint8_t*)0x7fff001fefd6 = t763;
    *(uint8_t*)0x7fff001fefd5 = t764;
    *(uint8_t*)0x7fff001fefd4 = t765;
    *(uint8_t*)0x7fff001fefd3 = t766;
    *(uint8_t*)0x7fff001fefd2 = t767;
    *(uint8_t*)0x7fff001fefd1 = t768;
    *(uint64_t*)0x7fff001fefd0 = v10551;

    // 0x14123c36d: mov qword ptr [r8 - 0x30], r14
    *(uint8_t*)0x7fff001fefcf = t769;
    *(uint8_t*)0x7fff001fefce = t770;
    *(uint8_t*)0x7fff001fefcd = t771;
    *(uint8_t*)0x7fff001fefcc = t772;
    *(uint8_t*)0x7fff001fefcb = t773;
    *(uint8_t*)0x7fff001fefca = t774;
    *(uint8_t*)0x7fff001fefc9 = t775;
    *(uint64_t*)0x7fff001fefc8 = v10565;

    // 0x14123c371: mov qword ptr [r8 - 0x38], r11
    *(uint8_t*)0x7fff001fefc7 = t776;
    *(uint8_t*)0x7fff001fefc6 = t777;
    *(uint8_t*)0x7fff001fefc5 = t778;
    *(uint8_t*)0x7fff001fefc4 = t779;
    *(uint8_t*)0x7fff001fefc3 = t780;
    *(uint8_t*)0x7fff001fefc2 = t781;
    *(uint8_t*)0x7fff001fefc1 = t782;
    *(uint64_t*)0x7fff001fefc0 = v10561;

    // 0x14123c375: mov qword ptr [r8 - 0x40], rbx
    *(uint8_t*)0x7fff001fefbf = t783;
    *(uint8_t*)0x7fff001fefbe = t784;
    *(uint8_t*)0x7fff001fefbd = t785;
    *(uint8_t*)0x7fff001fefbc = t786;
    *(uint8_t*)0x7fff001fefbb = t787;
    *(uint8_t*)0x7fff001fefba = t788;
    *(uint8_t*)0x7fff001fefb9 = t789;
    *(uint64_t*)0x7fff001fefb8 = v10563;

    // 0x14123c37d: mov qword ptr [r8 - 0x48], 0xeac9fd3
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xe;
    *(uint8_t*)0x7fff001fefb2 = 0xac;
    *(uint8_t*)0x7fff001fefb1 = 0x9f;
    *(uint64_t*)0x7fff001fefb0 = 0xeac9fd3;

    // 0x14123c385: mov qword ptr [rcx + 0x373f55], rdx
    *(uint64_t*)0x140377d18 = v10657;

    // 0x14123c392: mov qword ptr [r8 - 0x70], rdi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v10683;

    // 0x14123c39a: mov qword ptr [r8 - 0x78], rdi
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v10683;

    // 0x14123c3a5: mov qword ptr [r8 - 0x90], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0x23;
    *(uint8_t*)0x7fff001fef69 = 0xec;
    *(uint64_t*)0x7fff001fef68 = v10714;

    // 0x14123c3b9: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001feda7 = t790;
    *(uint8_t*)0x7fff001feda6 = t791;
    *(uint8_t*)0x7fff001feda5 = t792;
    *(uint8_t*)0x7fff001feda4 = t793;
    *(uint8_t*)0x7fff001feda3 = t794;
    *(uint8_t*)0x7fff001feda2 = t795;
    *(uint8_t*)0x7fff001feda1 = t796;
    *(uint64_t*)0x7fff001feda0 = v10729;

    // 0x14123c3bd: mov qword ptr [r12 + 0x28], r9
    *(uint64_t*)0x7fff001fedc8 = v10701;

    // 0x14123c3c2: mov qword ptr [r12 + 0x80], r15
    *(uint8_t*)0x7fff001fee27 = t797;
    *(uint8_t*)0x7fff001fee26 = t798;
    *(uint8_t*)0x7fff001fee25 = t799;
    *(uint8_t*)0x7fff001fee24 = t800;
    *(uint8_t*)0x7fff001fee23 = t801;
    *(uint8_t*)0x7fff001fee22 = t802;
    *(uint8_t*)0x7fff001fee21 = t803;
    *(uint64_t*)0x7fff001fee20 = v10567;

    // 0x14123c3ca: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee88 = v10657;

    // 0x14123c3d2: mov qword ptr [r12 + 0xf8], rdi
    *(uint64_t*)0x7fff001fee98 = v10683;

    // 0x14123c3da: mov qword ptr [r12 + 0x148], rax
    *(uint8_t*)0x7fff001feeef = t804;
    *(uint8_t*)0x7fff001feeee = t805;
    *(uint8_t*)0x7fff001feeed = t806;
    *(uint8_t*)0x7fff001feeec = t807;
    *(uint8_t*)0x7fff001feeeb = t808;
    *(uint8_t*)0x7fff001feeea = t809;
    *(uint8_t*)0x7fff001feee9 = t810;
    *(uint64_t*)0x7fff001feee8 = v10545;

    // 0x14123c3e2: mov qword ptr [r12 + 0x168], rsi
    *(uint64_t*)0x7fff001fef08 = v10681;

    // 0x1403e0806: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x3e;
    *(uint8_t*)0x7fff001fef59 = 0x8;
    *(uint64_t*)0x7fff001fef58 = 0x1403e080a;

    // 0x1403ef16b: call 0x14038d2b0
    *(uint64_t*)0x7fff001fed90 = 0x1403ef170;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fed9f = t811;
    *(uint8_t*)0x7fff001fed9e = t812;
    *(uint8_t*)0x7fff001fed9d = t813;
    *(uint8_t*)0x7fff001fed9c = t814;
    *(uint8_t*)0x7fff001fed9b = t815;
    *(uint8_t*)0x7fff001fed9a = t816;
    *(uint8_t*)0x7fff001fed99 = t817;
    *(uint64_t*)0x7fff001fed98 = v10836;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xef;
    *(uint64_t*)0x7fff001fedc0 = v10842;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint128_t*)0x7fff001fedc8 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v10846;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t818;
    *(uint8_t*)0x7fff001fede6 = t819;
    *(uint8_t*)0x7fff001fede5 = t820;
    *(uint8_t*)0x7fff001fede4 = t821;
    *(uint8_t*)0x7fff001fede3 = t822;
    *(uint8_t*)0x7fff001fede2 = t823;
    *(uint8_t*)0x7fff001fede1 = t824;
    *(uint64_t*)0x7fff001fede0 = v10848;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fede8 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fedf8 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint128_t*)0x7fff001fee08 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fee1f = t825;
    *(uint8_t*)0x7fff001fee1e = t826;
    *(uint8_t*)0x7fff001fee1d = t827;
    *(uint8_t*)0x7fff001fee1c = t828;
    *(uint8_t*)0x7fff001fee1b = t829;
    *(uint8_t*)0x7fff001fee1a = t830;
    *(uint8_t*)0x7fff001fee19 = t831;
    *(uint64_t*)0x7fff001fee18 = v10856;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fed88 = v10868;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11122;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee28 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fed88 = v11136;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x7f;
    *(uint8_t*)0x7fff001fee3c = 0xff;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x1f;
    *(uint8_t*)0x7fff001fee39 = 0xef;
    *(uint64_t*)0x7fff001fee38 = v11170;

    // 0x14038d314: movups xmmword ptr [rsp + 0xb0], xmm7
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fed88 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fed80 = v11183;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fed7f = t832;
    *(uint8_t*)0x7fff001fed7e = t833;
    *(uint8_t*)0x7fff001fed7d = t834;
    *(uint8_t*)0x7fff001fed7c = t835;
    *(uint8_t*)0x7fff001fed7b = t836;
    *(uint8_t*)0x7fff001fed7a = t837;
    *(uint8_t*)0x7fff001fed79 = t838;
    *(uint64_t*)0x7fff001fed78 = v10886;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x1;
    *(uint8_t*)0x7fff001fee53 = 0x40;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x3d;
    *(uint64_t*)0x7fff001fee50 = v11245;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fee7f = t839;
    *(uint8_t*)0x7fff001fee7e = t840;
    *(uint8_t*)0x7fff001fee7d = t841;
    *(uint8_t*)0x7fff001fee7c = t842;
    *(uint8_t*)0x7fff001fee7b = t843;
    *(uint8_t*)0x7fff001fee7a = t844;
    *(uint8_t*)0x7fff001fee79 = t845;
    *(uint64_t*)0x7fff001fee78 = v10866;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fee80 = v11261;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fee8f = t846;
    *(uint8_t*)0x7fff001fee8e = t847;
    *(uint8_t*)0x7fff001fee8d = t848;
    *(uint8_t*)0x7fff001fee8c = t849;
    *(uint8_t*)0x7fff001fee8b = t850;
    *(uint8_t*)0x7fff001fee8a = t851;
    *(uint8_t*)0x7fff001fee89 = t852;
    *(uint64_t*)0x7fff001fee88 = v10870;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint64_t*)0x7fff001fee90 = v10872;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fee98 = v10874;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001feeb7 = t853;
    *(uint8_t*)0x7fff001feeb6 = t854;
    *(uint8_t*)0x7fff001feeb5 = t855;
    *(uint8_t*)0x7fff001feeb4 = t856;
    *(uint8_t*)0x7fff001feeb3 = t857;
    *(uint8_t*)0x7fff001feeb2 = t858;
    *(uint8_t*)0x7fff001feeb1 = t859;
    *(uint64_t*)0x7fff001feeb0 = v10878;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001feeb8 = v10880;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001feee7 = t860;
    *(uint8_t*)0x7fff001feee6 = t861;
    *(uint8_t*)0x7fff001feee5 = t862;
    *(uint8_t*)0x7fff001feee4 = t863;
    *(uint8_t*)0x7fff001feee3 = t864;
    *(uint8_t*)0x7fff001feee2 = t865;
    *(uint8_t*)0x7fff001feee1 = t866;
    *(uint64_t*)0x7fff001feee0 = v11258;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001feeef = t867;
    *(uint8_t*)0x7fff001feeee = t868;
    *(uint8_t*)0x7fff001feeed = t869;
    *(uint8_t*)0x7fff001feeec = t870;
    *(uint8_t*)0x7fff001feeeb = t871;
    *(uint8_t*)0x7fff001feeea = t872;
    *(uint8_t*)0x7fff001feee9 = t873;
    *(uint64_t*)0x7fff001feee8 = v10888;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint64_t*)0x7fff001fef00 = v10892;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x1402315ae: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fef30 = v11561;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v11583;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t874;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec3f = v10949;
    *(uint8_t*)0x7fff001fec3e = v10950;
    *(uint8_t*)0x7fff001fec3d = v10951;
    *(uint8_t*)0x7fff001fec3c = v10952;
    *(uint8_t*)0x7fff001fec3b = v10953;
    *(uint8_t*)0x7fff001fec3a = v10954;
    *(uint8_t*)0x7fff001fec39 = v10955;
    *(uint8_t*)0x7fff001fec37 = v10930;
    *(uint8_t*)0x7fff001fec36 = v10931;
    *(uint8_t*)0x7fff001fec35 = v10932;
    *(uint8_t*)0x7fff001fec34 = v10933;
    *(uint8_t*)0x7fff001fec33 = v10934;
    *(uint8_t*)0x7fff001fec32 = v10935;
    *(uint8_t*)0x7fff001fec31 = v10936;
    *(uint128_t*)0x7fff001fec30 = v11616;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fec40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fec50 = 0x7fff001fef800000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t875;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec7f = v11020;
    *(uint8_t*)0x7fff001fec7e = v11021;
    *(uint8_t*)0x7fff001fec7d = v11022;
    *(uint8_t*)0x7fff001fec7c = v11023;
    *(uint8_t*)0x7fff001fec7b = v11024;
    *(uint8_t*)0x7fff001fec7a = v11025;
    *(uint8_t*)0x7fff001fec79 = v11026;
    *(uint8_t*)0x7fff001fec77 = v11009;
    *(uint8_t*)0x7fff001fec76 = v11010;
    *(uint8_t*)0x7fff001fec75 = v11011;
    *(uint8_t*)0x7fff001fec74 = v11012;
    *(uint8_t*)0x7fff001fec73 = v11013;
    *(uint8_t*)0x7fff001fec72 = v11014;
    *(uint8_t*)0x7fff001fec71 = v11015;
    *(uint128_t*)0x7fff001fec70 = v11769;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t876;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecbf = v11126;
    *(uint8_t*)0x7fff001fecbe = v11127;
    *(uint8_t*)0x7fff001fecbd = v11128;
    *(uint8_t*)0x7fff001fecbc = v11129;
    *(uint8_t*)0x7fff001fecbb = v11130;
    *(uint8_t*)0x7fff001fecba = v11131;
    *(uint8_t*)0x7fff001fecb9 = v11132;
    *(uint8_t*)0x7fff001fecb7 = v11088;
    *(uint8_t*)0x7fff001fecb6 = v11089;
    *(uint8_t*)0x7fff001fecb5 = v11090;
    *(uint8_t*)0x7fff001fecb4 = v11091;
    *(uint8_t*)0x7fff001fecb3 = v11092;
    *(uint8_t*)0x7fff001fecb2 = v11093;
    *(uint8_t*)0x7fff001fecb1 = v11094;
    *(uint128_t*)0x7fff001fecb0 = v11922;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fecd0 = 0x7fff001fef58;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fece0 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t877;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = v11316;
    *(uint8_t*)0x7fff001fed1e = v11317;
    *(uint8_t*)0x7fff001fed1d = v11318;
    *(uint8_t*)0x7fff001fed1c = v11319;
    *(uint8_t*)0x7fff001fed1b = v11320;
    *(uint8_t*)0x7fff001fed1a = v11321;
    *(uint8_t*)0x7fff001fed19 = v11322;
    *(uint8_t*)0x7fff001fed17 = v11305;
    *(uint8_t*)0x7fff001fed16 = v11306;
    *(uint8_t*)0x7fff001fed15 = v11307;
    *(uint8_t*)0x7fff001fed14 = v11308;
    *(uint8_t*)0x7fff001fed13 = v11309;
    *(uint8_t*)0x7fff001fed12 = v11310;
    *(uint8_t*)0x7fff001fed11 = v11311;
    *(uint128_t*)0x7fff001fed10 = v12151;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t878;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = v11338;
    *(uint8_t*)0x7fff001fed2e = v11339;
    *(uint8_t*)0x7fff001fed2d = v11340;
    *(uint8_t*)0x7fff001fed2c = v11341;
    *(uint8_t*)0x7fff001fed2b = v11342;
    *(uint8_t*)0x7fff001fed2a = v11343;
    *(uint8_t*)0x7fff001fed29 = v11344;
    *(uint8_t*)0x7fff001fed27 = v11327;
    *(uint8_t*)0x7fff001fed26 = v11328;
    *(uint8_t*)0x7fff001fed25 = v11329;
    *(uint8_t*)0x7fff001fed24 = v11330;
    *(uint8_t*)0x7fff001fed23 = v11331;
    *(uint8_t*)0x7fff001fed22 = v11332;
    *(uint8_t*)0x7fff001fed21 = v11333;
    *(uint128_t*)0x7fff001fed20 = v12190;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t879;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = v11379;
    *(uint8_t*)0x7fff001fed4e = v11380;
    *(uint8_t*)0x7fff001fed4d = v11381;
    *(uint8_t*)0x7fff001fed4c = v11382;
    *(uint8_t*)0x7fff001fed4b = v11383;
    *(uint8_t*)0x7fff001fed4a = v11384;
    *(uint8_t*)0x7fff001fed49 = v11385;
    *(uint8_t*)0x7fff001fed47 = v11360;
    *(uint8_t*)0x7fff001fed46 = v11361;
    *(uint8_t*)0x7fff001fed45 = v11362;
    *(uint8_t*)0x7fff001fed44 = v11363;
    *(uint8_t*)0x7fff001fed43 = v11364;
    *(uint8_t*)0x7fff001fed42 = v11365;
    *(uint8_t*)0x7fff001fed41 = v11366;
    *(uint128_t*)0x7fff001fed40 = v12267;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t880;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v11439;
    *(uint8_t*)0x7fff001fed7e = v11440;
    *(uint8_t*)0x7fff001fed7d = v11441;
    *(uint8_t*)0x7fff001fed7c = v11442;
    *(uint8_t*)0x7fff001fed7b = v11443;
    *(uint8_t*)0x7fff001fed7a = v11444;
    *(uint8_t*)0x7fff001fed79 = v11445;
    *(uint8_t*)0x7fff001fed77 = v11420;
    *(uint8_t*)0x7fff001fed76 = v11421;
    *(uint8_t*)0x7fff001fed75 = v11422;
    *(uint8_t*)0x7fff001fed74 = v11423;
    *(uint8_t*)0x7fff001fed73 = v11424;
    *(uint8_t*)0x7fff001fed72 = v11425;
    *(uint8_t*)0x7fff001fed71 = v11426;
    *(uint128_t*)0x7fff001fed70 = v12382;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t881;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = v11469;
    *(uint8_t*)0x7fff001fed8e = v11470;
    *(uint8_t*)0x7fff001fed8d = v11471;
    *(uint8_t*)0x7fff001fed8c = v11472;
    *(uint8_t*)0x7fff001fed8b = v11473;
    *(uint8_t*)0x7fff001fed8a = v11474;
    *(uint8_t*)0x7fff001fed89 = v11475;
    *(uint8_t*)0x7fff001fed87 = v11450;
    *(uint8_t*)0x7fff001fed86 = v11451;
    *(uint8_t*)0x7fff001fed85 = v11452;
    *(uint8_t*)0x7fff001fed84 = v11453;
    *(uint8_t*)0x7fff001fed83 = v11454;
    *(uint8_t*)0x7fff001fed82 = v11455;
    *(uint8_t*)0x7fff001fed81 = v11456;
    *(uint128_t*)0x7fff001fed80 = v12421;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed90 = 0x7fff001fef880000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;
    *(bytes<0>*)<sym> = 0x0;

    // 0x14019c7c3: mov qword ptr [r9 - 8], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v12609;

    // 0x14019c7c7: mov qword ptr [r9 - 0x10], rdi
    *(uint8_t*)0x7fff001fef4f = t882;
    *(uint8_t*)0x7fff001fef4e = t883;
    *(uint8_t*)0x7fff001fef4d = t884;
    *(uint8_t*)0x7fff001fef4c = t885;
    *(uint8_t*)0x7fff001fef4b = t886;
    *(uint8_t*)0x7fff001fef4a = t887;
    *(uint8_t*)0x7fff001fef49 = t888;
    *(uint64_t*)0x7fff001fef48 = v12599;

    // 0x14019c7cb: mov qword ptr [r9 - 0x18], r10
    *(uint8_t*)0x7fff001fef47 = t889;
    *(uint8_t*)0x7fff001fef46 = t890;
    *(uint8_t*)0x7fff001fef45 = t891;
    *(uint8_t*)0x7fff001fef44 = t892;
    *(uint8_t*)0x7fff001fef43 = t893;
    *(uint8_t*)0x7fff001fef42 = t894;
    *(uint8_t*)0x7fff001fef41 = t895;
    *(uint64_t*)0x7fff001fef40 = v12607;

    // 0x14019c7cf: mov qword ptr [r9 - 0x20], rsi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v12597;

    // 0x14019c7d3: mov qword ptr [r9 - 0x28], r8
    *(uint8_t*)0x7fff001fef37 = t896;
    *(uint8_t*)0x7fff001fef36 = t897;
    *(uint8_t*)0x7fff001fef35 = t898;
    *(uint8_t*)0x7fff001fef34 = t899;
    *(uint8_t*)0x7fff001fef33 = t900;
    *(uint8_t*)0x7fff001fef32 = t901;
    *(uint8_t*)0x7fff001fef31 = t902;
    *(uint64_t*)0x7fff001fef30 = v12601;

    // 0x14019c7d7: mov qword ptr [r9 - 0x30], r15
    *(uint8_t*)0x7fff001fef2f = t903;
    *(uint8_t*)0x7fff001fef2e = t904;
    *(uint8_t*)0x7fff001fef2d = t905;
    *(uint8_t*)0x7fff001fef2c = t906;
    *(uint8_t*)0x7fff001fef2b = t907;
    *(uint8_t*)0x7fff001fef2a = t908;
    *(uint8_t*)0x7fff001fef29 = t909;
    *(uint64_t*)0x7fff001fef28 = v12615;

    // 0x14019c7db: mov qword ptr [r9 - 0x38], rbx
    *(uint8_t*)0x7fff001fef27 = t910;
    *(uint8_t*)0x7fff001fef26 = t911;
    *(uint8_t*)0x7fff001fef25 = t912;
    *(uint8_t*)0x7fff001fef24 = t913;
    *(uint8_t*)0x7fff001fef23 = t914;
    *(uint8_t*)0x7fff001fef22 = t915;
    *(uint8_t*)0x7fff001fef21 = t916;
    *(uint64_t*)0x7fff001fef20 = v12611;

    // 0x14019c7df: mov qword ptr [r9 - 0x40], r14
    *(uint8_t*)0x7fff001fef1f = t917;
    *(uint8_t*)0x7fff001fef1e = t918;
    *(uint8_t*)0x7fff001fef1d = t919;
    *(uint8_t*)0x7fff001fef1c = t920;
    *(uint8_t*)0x7fff001fef1b = t921;
    *(uint8_t*)0x7fff001fef1a = t922;
    *(uint8_t*)0x7fff001fef19 = t923;
    *(uint64_t*)0x7fff001fef18 = v12613;

    // 0x14019c7ea: mov qword ptr [r9 - 0xe0], 0xeacf092
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0xe;
    *(uint8_t*)0x7fff001fee7a = 0xac;
    *(uint8_t*)0x7fff001fee79 = 0xf0;
    *(uint64_t*)0x7fff001fee78 = 0xeacf092;

    // 0x14019c7f5: mov qword ptr [rcx + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xee;
    *(uint64_t*)0x140377d18 = v12707;

    // 0x14019c803: mov qword ptr [r9 - 0x160], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x27;
    *(uint8_t*)0x7fff001fedf9 = 0xc2;
    *(uint64_t*)0x7fff001fedf8 = v12731;

    // 0x14019c811: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v12744;

    // 0x14019c81e: mov qword ptr [r12 + 0x40], r13
    *(uint64_t*)0x7fff001fec70 = v12617;

    // 0x14019c823: mov qword ptr [r12 + 0x48], r9
    *(uint64_t*)0x7fff001fec78 = v12744;

    // 0x14019c82a: mov qword ptr [r12 + 0x80], rdi
    *(uint64_t*)0x7fff001fecb0 = v12796;

    // 0x14019c832: mov qword ptr [r12 + 0xe8], rsi
    *(uint64_t*)0x7fff001fed18 = v12707;

    // 0x14019c83a: mov qword ptr [r12 + 0x148], rdx
    *(uint64_t*)0x7fff001fed78 = v12595;

    // 0x14019c842: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fed87 = t924;
    *(uint8_t*)0x7fff001fed86 = t925;
    *(uint8_t*)0x7fff001fed85 = t926;
    *(uint8_t*)0x7fff001fed84 = t927;
    *(uint8_t*)0x7fff001fed83 = t928;
    *(uint8_t*)0x7fff001fed82 = t929;
    *(uint8_t*)0x7fff001fed81 = t930;
    *(uint64_t*)0x7fff001fed80 = v12593;

    // 0x14019c84a: mov qword ptr [r12 + 0x168], rdi
    *(uint64_t*)0x7fff001fed98 = v12796;

    // 0x1403ae0ea: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x3a;
    *(uint8_t*)0x7fff001fede9 = 0xe0;
    *(uint64_t*)0x7fff001fede8 = 0x1403ae0ee;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0x52;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = 0xfffffffffffffd72;

    // 0x14027c238: movups xmmword ptr [rcx], xmm0
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14027c249: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0x42;

    // 0x14027c261: movaps xmmword ptr [rcx], xmm0
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14027c264: movaps xmmword ptr [rcx + 0x10], xmm0
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14027c26f: movaps xmmword ptr [rcx - 0x20], xmm0
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x14027c273: movaps xmmword ptr [rcx - 0x10], xmm0
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14027c261: movaps xmmword ptr [rcx], xmm0
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14027c279: movaps xmmword ptr [r9], xmm0
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14027c27d: movaps xmmword ptr [r9 + 0x10], xmm0
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14027c282: movaps xmmword ptr [r9 + 0x20], xmm0
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14027c287: movups xmmword ptr [rdx], xmm0
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef02 = 0x0;

    // 0x1403ae0f6: call 0x14038d2b0
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x1;
    *(uint8_t*)0x7fff001fec2b = 0x40;
    *(uint8_t*)0x7fff001fec2a = 0x3a;
    *(uint8_t*)0x7fff001fec29 = 0xe0;
    *(uint64_t*)0x7fff001fec28 = 0x1403ae0fb;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fec30 = v13206;

    // 0x14038d2b5: movups xmmword ptr [rsp + 0x10], xmm2
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint128_t*)0x7fff001fec38 = 0x0;

    // 0x14038d2ba: movups xmmword ptr [rsp + 0x20], xmm12
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint128_t*)0x7fff001fec48 = 0x0;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v13214;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint128_t*)0x7fff001fec60 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x7f;
    *(uint8_t*)0x7fff001fec74 = 0xff;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x1f;
    *(uint8_t*)0x7fff001fec71 = 0xef;
    *(uint64_t*)0x7fff001fec70 = v12891;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x7f;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x1f;
    *(uint8_t*)0x7fff001fec79 = 0xee;
    *(uint64_t*)0x7fff001fec78 = v12893;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint64_t*)0x7fff001fecb0 = v12901;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fec20 = v12959;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v13545;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fec20 = v13559;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xed;
    *(uint64_t*)0x7fff001fecd0 = v13593;

    // 0x14038d314: movups xmmword ptr [rsp + 0xb0], xmm7
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint128_t*)0x7fff001fecd8 = 0x0;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fec18 = v13606;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x7f;
    *(uint8_t*)0x7fff001fec14 = 0xff;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x1f;
    *(uint8_t*)0x7fff001fec11 = 0xef;
    *(uint64_t*)0x7fff001fec10 = v12931;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x3d;
    *(uint64_t*)0x7fff001fece8 = v13668;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint128_t*)0x7fff001fed00 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v13062;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fed18 = v13684;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fed27 = t931;
    *(uint8_t*)0x7fff001fed26 = t932;
    *(uint8_t*)0x7fff001fed25 = t933;
    *(uint8_t*)0x7fff001fed24 = t934;
    *(uint8_t*)0x7fff001fed23 = t935;
    *(uint8_t*)0x7fff001fed22 = t936;
    *(uint8_t*)0x7fff001fed21 = t937;
    *(uint64_t*)0x7fff001fed20 = v12915;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v12917;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v12919;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint128_t*)0x7fff001fed38 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fed4f = t938;
    *(uint8_t*)0x7fff001fed4e = t939;
    *(uint8_t*)0x7fff001fed4d = t940;
    *(uint8_t*)0x7fff001fed4c = t941;
    *(uint8_t*)0x7fff001fed4b = t942;
    *(uint8_t*)0x7fff001fed4a = t943;
    *(uint8_t*)0x7fff001fed49 = t944;
    *(uint64_t*)0x7fff001fed48 = v12923;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v12925;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint128_t*)0x7fff001fed58 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint128_t*)0x7fff001fed68 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xef;
    *(uint64_t*)0x7fff001fed78 = v13681;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fed87 = t945;
    *(uint8_t*)0x7fff001fed86 = t946;
    *(uint8_t*)0x7fff001fed85 = t947;
    *(uint8_t*)0x7fff001fed84 = t948;
    *(uint8_t*)0x7fff001fed83 = t949;
    *(uint8_t*)0x7fff001fed82 = t950;
    *(uint8_t*)0x7fff001fed81 = t951;
    *(uint64_t*)0x7fff001fed80 = v12933;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint128_t*)0x7fff001fed88 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xef;
    *(uint64_t*)0x7fff001fed98 = v13058;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x142752606: mov qword ptr [rcx + 0x38], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x31;
    *(uint8_t*)0x7fff001fee29 = 0x30;
    *(uint64_t*)0x7fff001fee28 = v13977;

    // 0x14275260a: mov qword ptr [rcx + 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xee;
    *(uint64_t*)0x7fff001fee10 = v13971;

    // 0x142752613: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fec30 = v14001;

    // 0x142752617: mov qword ptr [r12 + 0xe8], rsi
    *(uint64_t*)0x7fff001fed18 = v13977;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t938;
    *(uint8_t*)0x7fff001fec26 = t939;
    *(uint8_t*)0x7fff001fec25 = t940;
    *(uint8_t*)0x7fff001fec24 = t941;
    *(uint8_t*)0x7fff001fec23 = t942;
    *(uint8_t*)0x7fff001fec22 = t943;
    *(uint8_t*)0x7fff001fec21 = t944;
    *(uint64_t*)0x7fff001fec20 = v12923;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v14001;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffdd;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffdd;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffdd;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x52;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint32_t*)0x7fff001fee80 = 0x52005c;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v14065;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v14241;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v14206;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v14309;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v14196;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t952;
    *(uint8_t*)0x7fff001fec26 = t953;
    *(uint8_t*)0x7fff001fec25 = t954;
    *(uint8_t*)0x7fff001fec24 = t955;
    *(uint8_t*)0x7fff001fec23 = t956;
    *(uint8_t*)0x7fff001fec22 = t957;
    *(uint8_t*)0x7fff001fec21 = t958;
    *(uint64_t*)0x7fff001fec20 = v14346;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v14309;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffde;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffde;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffde;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x67;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x65;
    *(uint32_t*)0x7fff001fee84 = 0x670065;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v14381;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v14557;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v14522;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v14625;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v14512;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t959;
    *(uint8_t*)0x7fff001fec26 = t960;
    *(uint8_t*)0x7fff001fec25 = t961;
    *(uint8_t*)0x7fff001fec24 = t962;
    *(uint8_t*)0x7fff001fec23 = t963;
    *(uint8_t*)0x7fff001fec22 = t964;
    *(uint8_t*)0x7fff001fec21 = t965;
    *(uint64_t*)0x7fff001fec20 = v14662;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v14625;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffdf;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffdf;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffdf;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x73;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint32_t*)0x7fff001fee88 = 0x730069;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v14697;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v14873;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v14838;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v14941;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v14828;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t966;
    *(uint8_t*)0x7fff001fec26 = t967;
    *(uint8_t*)0x7fff001fec25 = t968;
    *(uint8_t*)0x7fff001fec24 = t969;
    *(uint8_t*)0x7fff001fec23 = t970;
    *(uint8_t*)0x7fff001fec22 = t971;
    *(uint8_t*)0x7fff001fec21 = t972;
    *(uint64_t*)0x7fff001fec20 = v14978;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v14941;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x72;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x74;
    *(uint32_t*)0x7fff001fee8c = 0x720074;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v15013;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v15189;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v15154;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v15257;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v15144;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t973;
    *(uint8_t*)0x7fff001fec26 = t974;
    *(uint8_t*)0x7fff001fec25 = t975;
    *(uint8_t*)0x7fff001fec24 = t976;
    *(uint8_t*)0x7fff001fec23 = t977;
    *(uint8_t*)0x7fff001fec22 = t978;
    *(uint8_t*)0x7fff001fec21 = t979;
    *(uint64_t*)0x7fff001fec20 = v15294;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v15257;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe1;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe1;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe1;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x5c;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint32_t*)0x7fff001fee90 = 0x5c0079;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v15329;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v15505;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v15470;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v15573;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v15460;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t980;
    *(uint8_t*)0x7fff001fec26 = t981;
    *(uint8_t*)0x7fff001fec25 = t982;
    *(uint8_t*)0x7fff001fec24 = t983;
    *(uint8_t*)0x7fff001fec23 = t984;
    *(uint8_t*)0x7fff001fec22 = t985;
    *(uint8_t*)0x7fff001fec21 = t986;
    *(uint64_t*)0x7fff001fec20 = v15610;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v15573;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe2;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe2;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe2;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x61;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x4d;
    *(uint32_t*)0x7fff001fee94 = 0x61004d;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v15645;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v15821;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v15786;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v15889;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v15776;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t987;
    *(uint8_t*)0x7fff001fec26 = t988;
    *(uint8_t*)0x7fff001fec25 = t989;
    *(uint8_t*)0x7fff001fec24 = t990;
    *(uint8_t*)0x7fff001fec23 = t991;
    *(uint8_t*)0x7fff001fec22 = t992;
    *(uint8_t*)0x7fff001fec21 = t993;
    *(uint64_t*)0x7fff001fec20 = v15926;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v15889;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe3;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe3;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe3;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x68;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint32_t*)0x7fff001fee98 = 0x680063;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v15961;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v16137;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v16102;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v16205;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v16092;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t994;
    *(uint8_t*)0x7fff001fec26 = t995;
    *(uint8_t*)0x7fff001fec25 = t996;
    *(uint8_t*)0x7fff001fec24 = t997;
    *(uint8_t*)0x7fff001fec23 = t998;
    *(uint8_t*)0x7fff001fec22 = t999;
    *(uint8_t*)0x7fff001fec21 = t1000;
    *(uint64_t*)0x7fff001fec20 = v16242;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v16205;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe4;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe4;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe4;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x6e;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x69;
    *(uint32_t*)0x7fff001fee9c = 0x6e0069;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v16277;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v16453;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v16418;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v16521;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v16408;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t1001;
    *(uint8_t*)0x7fff001fec26 = t1002;
    *(uint8_t*)0x7fff001fec25 = t1003;
    *(uint8_t*)0x7fff001fec24 = t1004;
    *(uint8_t*)0x7fff001fec23 = t1005;
    *(uint8_t*)0x7fff001fec22 = t1006;
    *(uint8_t*)0x7fff001fec21 = t1007;
    *(uint64_t*)0x7fff001fec20 = v16558;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v16521;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe5;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe5;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe5;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x5c;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint32_t*)0x7fff001feea0 = 0x5c0065;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v16593;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v16769;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v16734;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v16837;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v16724;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t1008;
    *(uint8_t*)0x7fff001fec26 = t1009;
    *(uint8_t*)0x7fff001fec25 = t1010;
    *(uint8_t*)0x7fff001fec24 = t1011;
    *(uint8_t*)0x7fff001fec23 = t1012;
    *(uint8_t*)0x7fff001fec22 = t1013;
    *(uint8_t*)0x7fff001fec21 = t1014;
    *(uint64_t*)0x7fff001fec20 = v16874;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v16837;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe6;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe6;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe6;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x61;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x48;
    *(uint32_t*)0x7fff001feea4 = 0x610048;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v16909;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v17085;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v17050;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v17153;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v17040;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t1015;
    *(uint8_t*)0x7fff001fec26 = t1016;
    *(uint8_t*)0x7fff001fec25 = t1017;
    *(uint8_t*)0x7fff001fec24 = t1018;
    *(uint8_t*)0x7fff001fec23 = t1019;
    *(uint8_t*)0x7fff001fec22 = t1020;
    *(uint8_t*)0x7fff001fec21 = t1021;
    *(uint64_t*)0x7fff001fec20 = v17190;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v17153;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe7;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe7;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe7;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x64;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint32_t*)0x7fff001feea8 = 0x640072;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v17225;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v17401;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v17366;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v17469;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v17356;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t1022;
    *(uint8_t*)0x7fff001fec26 = t1023;
    *(uint8_t*)0x7fff001fec25 = t1024;
    *(uint8_t*)0x7fff001fec24 = t1025;
    *(uint8_t*)0x7fff001fec23 = t1026;
    *(uint8_t*)0x7fff001fec22 = t1027;
    *(uint8_t*)0x7fff001fec21 = t1028;
    *(uint64_t*)0x7fff001fec20 = v17506;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v17469;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe8;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe8;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe8;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x61;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x77;
    *(uint32_t*)0x7fff001feeac = 0x610077;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v17541;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v17717;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v17682;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v17785;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v17672;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t1029;
    *(uint8_t*)0x7fff001fec26 = t1030;
    *(uint8_t*)0x7fff001fec25 = t1031;
    *(uint8_t*)0x7fff001fec24 = t1032;
    *(uint8_t*)0x7fff001fec23 = t1033;
    *(uint8_t*)0x7fff001fec22 = t1034;
    *(uint8_t*)0x7fff001fec21 = t1035;
    *(uint64_t*)0x7fff001fec20 = v17822;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v17785;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe9;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe9;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffe9;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x65;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint32_t*)0x7fff001feeb0 = 0x650072;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v17857;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v18033;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v17998;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v18101;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v17988;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t1036;
    *(uint8_t*)0x7fff001fec26 = t1037;
    *(uint8_t*)0x7fff001fec25 = t1038;
    *(uint8_t*)0x7fff001fec24 = t1039;
    *(uint8_t*)0x7fff001fec23 = t1040;
    *(uint8_t*)0x7fff001fec22 = t1041;
    *(uint8_t*)0x7fff001fec21 = t1042;
    *(uint64_t*)0x7fff001fec20 = v18138;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v18101;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffea;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffea;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffea;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x52;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x5c;
    *(uint32_t*)0x7fff001feeb4 = 0x52005c;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v18173;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v18349;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v18314;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v18417;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v18304;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t1043;
    *(uint8_t*)0x7fff001fec26 = t1044;
    *(uint8_t*)0x7fff001fec25 = t1045;
    *(uint8_t*)0x7fff001fec24 = t1046;
    *(uint8_t*)0x7fff001fec23 = t1047;
    *(uint8_t*)0x7fff001fec22 = t1048;
    *(uint8_t*)0x7fff001fec21 = t1049;
    *(uint64_t*)0x7fff001fec20 = v18454;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v18417;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffeb;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffeb;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffeb;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x73;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint32_t*)0x7fff001feeb8 = 0x730065;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v18489;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v18665;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v18630;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v18733;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v18620;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t1050;
    *(uint8_t*)0x7fff001fec26 = t1051;
    *(uint8_t*)0x7fff001fec25 = t1052;
    *(uint8_t*)0x7fff001fec24 = t1053;
    *(uint8_t*)0x7fff001fec23 = t1054;
    *(uint8_t*)0x7fff001fec22 = t1055;
    *(uint8_t*)0x7fff001fec21 = t1056;
    *(uint64_t*)0x7fff001fec20 = v18770;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v18733;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffec;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffec;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffec;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x75;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x6f;
    *(uint32_t*)0x7fff001feebc = 0x75006f;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v18805;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v18981;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v18946;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v19049;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v18936;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t1057;
    *(uint8_t*)0x7fff001fec26 = t1058;
    *(uint8_t*)0x7fff001fec25 = t1059;
    *(uint8_t*)0x7fff001fec24 = t1060;
    *(uint8_t*)0x7fff001fec23 = t1061;
    *(uint8_t*)0x7fff001fec22 = t1062;
    *(uint8_t*)0x7fff001fec21 = t1063;
    *(uint64_t*)0x7fff001fec20 = v19086;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v19049;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffed;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffed;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffed;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x63;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint32_t*)0x7fff001feec0 = 0x630072;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v19121;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v19297;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v19262;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v19365;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v19252;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t1064;
    *(uint8_t*)0x7fff001fec26 = t1065;
    *(uint8_t*)0x7fff001fec25 = t1066;
    *(uint8_t*)0x7fff001fec24 = t1067;
    *(uint8_t*)0x7fff001fec23 = t1068;
    *(uint8_t*)0x7fff001fec22 = t1069;
    *(uint8_t*)0x7fff001fec21 = t1070;
    *(uint64_t*)0x7fff001fec20 = v19402;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v19365;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffee;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffee;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffee;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x4d;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x65;
    *(uint32_t*)0x7fff001feec4 = 0x4d0065;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v19437;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v19613;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v19578;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v19681;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v19568;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t1071;
    *(uint8_t*)0x7fff001fec26 = t1072;
    *(uint8_t*)0x7fff001fec25 = t1073;
    *(uint8_t*)0x7fff001fec24 = t1074;
    *(uint8_t*)0x7fff001fec23 = t1075;
    *(uint8_t*)0x7fff001fec22 = t1076;
    *(uint8_t*)0x7fff001fec21 = t1077;
    *(uint64_t*)0x7fff001fec20 = v19718;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v19681;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffef;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffef;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffef;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x70;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint32_t*)0x7fff001feec8 = 0x700061;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v19753;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v19929;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v19894;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v19997;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v19884;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t1078;
    *(uint8_t*)0x7fff001fec26 = t1079;
    *(uint8_t*)0x7fff001fec25 = t1080;
    *(uint8_t*)0x7fff001fec24 = t1081;
    *(uint8_t*)0x7fff001fec23 = t1082;
    *(uint8_t*)0x7fff001fec22 = t1083;
    *(uint8_t*)0x7fff001fec21 = t1084;
    *(uint64_t*)0x7fff001fec20 = v20034;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v19997;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x53;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x5c;
    *(uint32_t*)0x7fff001feecc = 0x53005c;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v20069;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v20245;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v20210;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v20313;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v20200;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t1085;
    *(uint8_t*)0x7fff001fec26 = t1086;
    *(uint8_t*)0x7fff001fec25 = t1087;
    *(uint8_t*)0x7fff001fec24 = t1088;
    *(uint8_t*)0x7fff001fec23 = t1089;
    *(uint8_t*)0x7fff001fec22 = t1090;
    *(uint8_t*)0x7fff001fec21 = t1091;
    *(uint64_t*)0x7fff001fec20 = v20350;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v20313;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x73;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint32_t*)0x7fff001feed0 = 0x730079;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v20385;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v20561;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v20526;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v20629;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v20516;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t1092;
    *(uint8_t*)0x7fff001fec26 = t1093;
    *(uint8_t*)0x7fff001fec25 = t1094;
    *(uint8_t*)0x7fff001fec24 = t1095;
    *(uint8_t*)0x7fff001fec23 = t1096;
    *(uint8_t*)0x7fff001fec22 = t1097;
    *(uint8_t*)0x7fff001fec21 = t1098;
    *(uint64_t*)0x7fff001fec20 = v20666;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v20629;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff2;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff2;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff2;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x65;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x74;
    *(uint32_t*)0x7fff001feed4 = 0x650074;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v20701;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v20877;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v20842;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v20945;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v20832;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t1099;
    *(uint8_t*)0x7fff001fec26 = t1100;
    *(uint8_t*)0x7fff001fec25 = t1101;
    *(uint8_t*)0x7fff001fec24 = t1102;
    *(uint8_t*)0x7fff001fec23 = t1103;
    *(uint8_t*)0x7fff001fec22 = t1104;
    *(uint8_t*)0x7fff001fec21 = t1105;
    *(uint64_t*)0x7fff001fec20 = v20982;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v20945;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff3;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff3;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff3;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x20;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint32_t*)0x7fff001feed8 = 0x20006d;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v21017;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v21193;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v21158;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v21261;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v21148;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t1106;
    *(uint8_t*)0x7fff001fec26 = t1107;
    *(uint8_t*)0x7fff001fec25 = t1108;
    *(uint8_t*)0x7fff001fec24 = t1109;
    *(uint8_t*)0x7fff001fec23 = t1110;
    *(uint8_t*)0x7fff001fec22 = t1111;
    *(uint8_t*)0x7fff001fec21 = t1112;
    *(uint64_t*)0x7fff001fec20 = v21298;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v21261;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff4;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff4;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff4;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x65;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x52;
    *(uint32_t*)0x7fff001feedc = 0x650052;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v21333;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v21509;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v21474;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v21577;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v21464;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t1113;
    *(uint8_t*)0x7fff001fec26 = t1114;
    *(uint8_t*)0x7fff001fec25 = t1115;
    *(uint8_t*)0x7fff001fec24 = t1116;
    *(uint8_t*)0x7fff001fec23 = t1117;
    *(uint8_t*)0x7fff001fec22 = t1118;
    *(uint8_t*)0x7fff001fec21 = t1119;
    *(uint64_t*)0x7fff001fec20 = v21614;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v21577;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff5;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff5;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff5;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x6f;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint32_t*)0x7fff001feee0 = 0x6f0073;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v21649;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v21825;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v21790;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v21893;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v21780;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t1120;
    *(uint8_t*)0x7fff001fec26 = t1121;
    *(uint8_t*)0x7fff001fec25 = t1122;
    *(uint8_t*)0x7fff001fec24 = t1123;
    *(uint8_t*)0x7fff001fec23 = t1124;
    *(uint8_t*)0x7fff001fec22 = t1125;
    *(uint8_t*)0x7fff001fec21 = t1126;
    *(uint64_t*)0x7fff001fec20 = v21930;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v21893;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff6;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff6;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff6;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x72;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x75;
    *(uint32_t*)0x7fff001feee4 = 0x720075;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v21965;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v22141;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v22106;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v22209;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v22096;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t1127;
    *(uint8_t*)0x7fff001fec26 = t1128;
    *(uint8_t*)0x7fff001fec25 = t1129;
    *(uint8_t*)0x7fff001fec24 = t1130;
    *(uint8_t*)0x7fff001fec23 = t1131;
    *(uint8_t*)0x7fff001fec22 = t1132;
    *(uint8_t*)0x7fff001fec21 = t1133;
    *(uint64_t*)0x7fff001fec20 = v22246;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v22209;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff7;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff7;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff7;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x65;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint32_t*)0x7fff001feee8 = 0x650063;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v22281;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v22457;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v22422;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v22525;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v22412;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t1134;
    *(uint8_t*)0x7fff001fec26 = t1135;
    *(uint8_t*)0x7fff001fec25 = t1136;
    *(uint8_t*)0x7fff001fec24 = t1137;
    *(uint8_t*)0x7fff001fec23 = t1138;
    *(uint8_t*)0x7fff001fec22 = t1139;
    *(uint8_t*)0x7fff001fec21 = t1140;
    *(uint64_t*)0x7fff001fec20 = v22562;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v22525;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff8;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff8;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff8;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x5c;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x73;
    *(uint32_t*)0x7fff001feeec = 0x5c0073;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v22597;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v22773;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v22738;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v22841;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v22728;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t1141;
    *(uint8_t*)0x7fff001fec26 = t1142;
    *(uint8_t*)0x7fff001fec25 = t1143;
    *(uint8_t*)0x7fff001fec24 = t1144;
    *(uint8_t*)0x7fff001fec23 = t1145;
    *(uint8_t*)0x7fff001fec22 = t1146;
    *(uint8_t*)0x7fff001fec21 = t1147;
    *(uint64_t*)0x7fff001fec20 = v22878;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v22841;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff9;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff9;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffff9;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x6f;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint32_t*)0x7fff001feef0 = 0x6f004c;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v22913;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v23089;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v23054;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v23157;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v23044;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t1148;
    *(uint8_t*)0x7fff001fec26 = t1149;
    *(uint8_t*)0x7fff001fec25 = t1150;
    *(uint8_t*)0x7fff001fec24 = t1151;
    *(uint8_t*)0x7fff001fec23 = t1152;
    *(uint8_t*)0x7fff001fec22 = t1153;
    *(uint8_t*)0x7fff001fec21 = t1154;
    *(uint64_t*)0x7fff001fec20 = v23194;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v23157;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffa;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffa;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffa;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x64;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x61;
    *(uint32_t*)0x7fff001feef4 = 0x640061;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v23229;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v23405;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v23370;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v23473;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v23360;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t1155;
    *(uint8_t*)0x7fff001fec26 = t1156;
    *(uint8_t*)0x7fff001fec25 = t1157;
    *(uint8_t*)0x7fff001fec24 = t1158;
    *(uint8_t*)0x7fff001fec23 = t1159;
    *(uint8_t*)0x7fff001fec22 = t1160;
    *(uint8_t*)0x7fff001fec21 = t1161;
    *(uint64_t*)0x7fff001fec20 = v23510;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v23473;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffb;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffb;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffb;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x72;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint32_t*)0x7fff001feef8 = 0x720065;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v23545;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v23721;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v23686;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v23789;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v23676;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t1162;
    *(uint8_t*)0x7fff001fec26 = t1163;
    *(uint8_t*)0x7fff001fec25 = t1164;
    *(uint8_t*)0x7fff001fec24 = t1165;
    *(uint8_t*)0x7fff001fec23 = t1166;
    *(uint8_t*)0x7fff001fec22 = t1167;
    *(uint8_t*)0x7fff001fec21 = t1168;
    *(uint64_t*)0x7fff001fec20 = v23826;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v23789;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x52;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x20;
    *(uint32_t*)0x7fff001feefc = 0x520020;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v23861;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v24037;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v24002;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v24105;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v23992;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t1169;
    *(uint8_t*)0x7fff001fec26 = t1170;
    *(uint8_t*)0x7fff001fec25 = t1171;
    *(uint8_t*)0x7fff001fec24 = t1172;
    *(uint8_t*)0x7fff001fec23 = t1173;
    *(uint8_t*)0x7fff001fec22 = t1174;
    *(uint8_t*)0x7fff001fec21 = t1175;
    *(uint64_t*)0x7fff001fec20 = v24142;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v24105;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffd;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffd;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffd;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint32_t*)0x7fff001fef00 = 0x730065;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v24177;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v24353;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fec30 = v24318;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001fecb0 = v24421;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint64_t*)0x7fff001fed18 = v24308;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t1176;
    *(uint8_t*)0x7fff001fec26 = t1177;
    *(uint8_t*)0x7fff001fec25 = t1178;
    *(uint8_t*)0x7fff001fec24 = t1179;
    *(uint8_t*)0x7fff001fec23 = t1180;
    *(uint8_t*)0x7fff001fec22 = t1181;
    *(uint8_t*)0x7fff001fec21 = t1182;
    *(uint64_t*)0x7fff001fec20 = v24458;

    // 0x140115d91: push rax
    *(uint64_t*)0x7fff001fec18 = v24421;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x140115e12: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x140115e22: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x140115e46: mov dword ptr [rdx + rax*4], esi
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x72;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x65;
    *(uint32_t*)0x7fff001fef04 = 0x720065;

    // 0x140115e49: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fec18 = v24493;

    // 0x140115e4c: mov qword ptr [r10], rdi
    *(uint64_t*)0x7fff001fec18 = v24669;

    // 0x140115e4f: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0xa5;
    *(uint8_t*)0x7fff001fec32 = 0x42;
    *(uint8_t*)0x7fff001fec31 = 0xe9;
    *(uint64_t*)0x7fff001fec30 = v24634;

    // 0x140115e56: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v24737;

    // 0x140115e5e: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x31;
    *(uint8_t*)0x7fff001fed19 = 0x30;
    *(uint64_t*)0x7fff001fed18 = v24624;

    // 0x140115d8d: push rbp
    *(uint8_t*)0x7fff001fec27 = t1183;
    *(uint8_t*)0x7fff001fec26 = t1184;
    *(uint8_t*)0x7fff001fec25 = t1185;
    *(uint8_t*)0x7fff001fec24 = t1186;
    *(uint8_t*)0x7fff001fec23 = t1187;
    *(uint8_t*)0x7fff001fec22 = t1188;
    *(uint8_t*)0x7fff001fec21 = t1189;
    *(uint64_t*)0x7fff001fec20 = v24774;

    // 0x140115d91: push rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v24737;

    // 0x140115de5: cmp rax, 0x23
    *(bytes<0>*)<sym> = 0xffffffffffffffff;
```
