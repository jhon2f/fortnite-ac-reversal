# Devirtualized pseudocode — chain driver_1403f39fd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f39fd` |
| seed | `0xe71af9795baa5b55` |
| insns_emulated | `3771` |
| expected_insns | `1168` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x665bb55253f16ec3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1091 |
| raw mem_writes | 6363 |
| stmts after lifting | 2456 |
| constant-only writes before fold | 1398 |
| constant-only writes after fold  | 1398 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 779 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.96 |

## Final register state (meta.final_regs)

```
   rax = 0x665bb55253f15ae9
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x665bb55253f16ec5
```

## CSE common sub-expressions

```
    t1 = (v4011 & v3994)
    t2 = (v4020 >> 0x1e)
    t3 = (v4022 & v3994)
    t4 = (v4009 >> 0x3c)
    t5 = (v4833 ^ v4831)
    t6 = (v4835 * v4831)
    t7 = (v4846 >> 0x3c)
    t8 = (v4855 >> 0x20)
    t9 = (v4857 >> (zext<64>(extract<7:0>(v4848)) & 0x3f))
   t10 = (v4864 ^ v4842)
   t11 = (v4890 * v4831)
   t12 = (v4903 ^ v4901)
   t13 = (v4905 * v4901)
   t14 = (v4916 >> 0x3c)
   t15 = (v4925 >> 0x20)
   t16 = (v4927 >> (zext<64>(extract<7:0>(v4918)) & 0x3f))
   t17 = (v4934 ^ v4912)
   t18 = (v4941 * v4901)
   t19 = (v4948 ^ v4897)
   t20 = (v4959 + v4952)
   t21 = (v4971 ^ v4969)
   t22 = (v4973 * v4969)
   t23 = (v4984 >> 0x3c)
   t24 = (v4993 >> 0x20)
   t25 = (v4995 >> (zext<64>(extract<7:0>(v4986)) & 0x3f))
   t26 = (v5002 ^ v4980)
   t27 = (v5009 * v4969)
   t28 = (v5016 ^ v4897)
   t29 = (v5029 ^ v5027)
   t30 = (v5031 * v5027)
   t31 = (v5042 >> 0x3c)
   t32 = (v5051 >> 0x20)
   t33 = (v5053 >> (zext<64>(extract<7:0>(v5044)) & 0x3f))
   t34 = (v5067 ^ v5020)
   t35 = (v5060 ^ v5038)
   t36 = (v5076 * v5027)
   t37 = (v5083 ^ v4897)
   t38 = (v5094 ^ v5087)
   t39 = (v5096 | v5069)
   t40 = concat(0x0, ((v5115 == 1) ? 0x1 : 0x0))
   t41 = (v4829 ^ v5119)
   t42 = (v5121 * v5119)
   t43 = (v5132 >> 0x3c)
   t44 = (v5141 >> 0x20)
   t45 = (v5143 >> (zext<64>(extract<7:0>(v5134)) & 0x3f))
   t46 = (v5150 ^ v5128)
   t47 = (v5157 * v5119)
   t48 = (v5164 ^ v4897)
   t49 = concat(0x0, ((v5183 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v5189)
   t51 = (v5214 ^ v5212)
   t52 = (v5216 * v5212)
   t53 = (v5227 >> 0x3c)
   t54 = (v5236 >> 0x20)
   t55 = (v5238 >> (zext<64>(extract<7:0>(v5229)) & 0x3f))
   t56 = (v5245 ^ v5223)
   t57 = (v5261 ^ v5259)
   t58 = (v5263 * v5259)
   t59 = (v5274 >> 0x3c)
   t60 = (v5283 >> 0x20)
   t61 = (v5285 >> (zext<64>(extract<7:0>(v5276)) & 0x3f))
   t62 = (v5252 * v5212)
   t63 = (v5292 ^ v5270)
   t64 = (v5303 * v5259)
   t65 = (v5299 ^ v5310)
   t66 = (v5323 ^ v5321)
   t67 = (v5325 * v5321)
   t68 = (v5336 >> 0x3c)
   t69 = (v5345 >> 0x20)
   t70 = (v5347 >> (zext<64>(extract<7:0>(v5338)) & 0x3f))
   t71 = (v5361 ^ v5314)
   t72 = (v5354 ^ v5332)
   t73 = (v5370 * v5321)
   t74 = (v5377 ^ v5310)
   t75 = (v5388 ^ v5381)
   t76 = (v5390 | v5363)
   t77 = (v5406 ^ v5404)
   t78 = (v5408 * v5404)
   t79 = (v5419 >> 0x3c)
   t80 = (v5428 >> 0x20)
   t81 = (v5430 >> (zext<64>(extract<7:0>(v5421)) & 0x3f))
   t82 = (v5437 ^ v5415)
   t83 = (v5444 * v5404)
   t84 = (v5451 ^ v5310)
   t85 = (v5462 ^ v5455)
   t86 = (v4961 * v5197)
   t87 = (v5495 - v5471)
   t88 = (v5464 | v5397)
   t89 = concat(0x0, ((v5521 == 1) ? 0x1 : 0x0))
   t90 = (v5210 ^ v5674)
   t91 = (v5676 * v5674)
   t92 = (v5687 >> 0x3c)
   t93 = (v5696 >> 0x20)
   t94 = (v5698 >> (zext<64>(extract<7:0>(v5689)) & 0x3f))
   t95 = (v5705 ^ v5683)
   t96 = (v5718 * v5674)
   t97 = (v5725 ^ v5310)
   t98 = (v5729 - v5736)
   t99 = (v5752 + v5744)
  t100 = (v5814 - v5786)
  t101 = (v5868 - v5786)
  t102 = (v5943 - v5786)
  t103 = (v5969 + v5961)
  t104 = (v6442 - v5786)
  t105 = (v6476 + v6468)
  t106 = (v5786 + v5523)
  t107 = (v6518 + v6510)
  t108 = (v6551 - v5614)
  t109 = (v6561 * v6553)
  t110 = zext<?>(v6569)
  t111 = zext<?>(v6572)
  t112 = zext<?>(v6580)
  t113 = zext<?>(v6591)
  t114 = zext<?>(v6596)
  t115 = zext<?>(v6604)
  t116 = zext<?>(v6613)
  t117 = zext<?>(v6616)
  t118 = zext<?>(v6625)
  t119 = (v6633 >> 0x1e)
  t120 = (v6642 >> 0x1d)
  t121 = zext<?>(v6651)
  t122 = concat(0x0, ((v6668 == 1) ? 0x1 : 0x0))
  t123 = concat(0x0, (((~(v6685) & ~(v6689)) == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v6693)
  t125 = zext<?>(v6704)
  t126 = zext<?>(v6709)
  t127 = zext<?>(v6717)
  t128 = zext<?>(v6726)
  t129 = zext<?>(v6735)
  t130 = (v6727 << 0x1e)
  t131 = (v6626 | v6743)
  t132 = (v6757 >> 0x3c)
  t133 = (v6766 >> 0x3b)
  t134 = concat(extract<63:8>(v6768), (extract<7:0>(v6768) & 0x3))
  t135 = concat(0x361ad7, ((v6784 == 1) ? 0x1 : 0x0))
  t136 = concat(extract<63:8>(v6694), ((v6797 == 1) ? 0x1 : 0x0))
  t137 = concat(0x0, (((v6668 == 1) ? 0x1 : 0x0) & ((v6797 == 1) ? 0x1 : 0x0)))
  t138 = concat(0x0, ((((v6668 == 1) ? 0x1 : 0x0) & ((v6797 == 1) ? 0x1 : 0x0)) | ((v6784 == 1) ? 0x1 : 0x0)))
  t139 = zext<?>(v6815)
  t140 = zext<?>(v6824)
  t141 = concat(extract<63:8>(v6825), ((v6838 == 1) ? 0x1 : 0x0))
  t142 = concat(0x0, ((((~(v6685) & ~(v6689)) == 1) ? 0x1 : 0x0) & ((v6838 == 1) ? 0x1 : 0x0)))
  t143 = concat(extract<63:8>(v6825), (((~(v6851) & ~(v6855)) == 1) ? 0x1 : 0x0))
  t144 = concat(extract<63:8>(v6825), ((((~(v6851) & ~(v6855)) == 1) ? 0x1 : 0x0) | ((((~(v6685) & ~(v6689)) == 1) ? 0x1 : 0x0) & ((v6838 == 1) ? 0x1 : 0x0))))
  t145 = concat(extract<63:8>(v6825), (((((~(v6851) & ~(v6855)) == 1) ? 0x1 : 0x0) | ((((~(v6685) & ~(v6689)) == 1) ? 0x1 : 0x0) & ((v6838 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6768) & 0x3)))
  t146 = concat(0x0, (((((v6668 == 1) ? 0x1 : 0x0) & ((v6797 == 1) ? 0x1 : 0x0)) | ((v6784 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6759)))
  t147 = (v6750 & v6882)
  t148 = concat(0x0, ((((((v6668 == 1) ? 0x1 : 0x0) & ((v6797 == 1) ? 0x1 : 0x0)) | ((v6784 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6759)) - (((((~(v6851) & ~(v6855)) == 1) ? 0x1 : 0x0) | ((((~(v6685) & ~(v6689)) == 1) ? 0x1 : 0x0) & ((v6838 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6768) & 0x3))))
  t149 = concat(0x0, (((((((v6668 == 1) ? 0x1 : 0x0) & ((v6797 == 1) ? 0x1 : 0x0)) | ((v6784 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6759)) - (((((~(v6851) & ~(v6855)) == 1) ? 0x1 : 0x0) | ((((~(v6685) & ~(v6689)) == 1) ? 0x1 : 0x0) & ((v6838 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6768) & 0x3))) + 0x1))
  t150 = zext<?>(v6907)
  t151 = (v6908 << 0x3c)
  t152 = (v6884 | v6910)
  t153 = (v6567 - v6917)
  t154 = (v7076 + v6917)
  t155 = (v6563 + v7099)
  t156 = (v6917 - v7101)
  t157 = (v6553 - v7115)
  t158 = (v7131 * v7133)
  t159 = (v7139 * v7133)
  t160 = (v7135 - v7101)
  t161 = (v7153 - v7101)
  t162 = (v7141 - v7101)
  t163 = (v7356 - v7099)
  t164 = (v7376 - v7358)
  t165 = (v7358 + v7370)
  t166 = (v7378 - v7370)
  t167 = (v7360 - v7370)
  t168 = (v7574 * v7576)
  t169 = (v7582 * v7576)
  t170 = (v7576 - v7457)
  t171 = (v7457 + v7605)
  t172 = (v7557 - v7609)
  t173 = (v7617 + v2830)
  t174 = (v7578 - v7609)
  t175 = (v7647 + v7655)
  t176 = (v7588 - v7665)
  t177 = (v7584 - v7609)
  t178 = (v7785 * v5190)
  t179 = (v7775 + v7787)
  t180 = (v7799 - v7791)
  t181 = (v7811 + v7801)
  t182 = (v7777 - v7825)
  t183 = -(v7809)
  t184 = -(v8474)
  t185 = (v8626 * v8628)
  t186 = (v8634 * v8628)
  t187 = (v8640 + v8636)
  t188 = (v8662 + v8654)
  t189 = (v8676 + v8684)
  t190 = (v8700 + v8692)
  t191 = (v8684 + v8714)
  t192 = (v8742 + v8734)
  t193 = (v8630 + v4736)
  t194 = (v8804 + v8318)
  t195 = (v8820 + v8812)
  t196 = extract<63:56>(v2048)
  t197 = extract<55:48>(v2048)
  t198 = extract<47:40>(v2048)
  t199 = extract<39:32>(v2048)
  t200 = extract<31:24>(v2048)
  t201 = extract<23:16>(v2048)
  t202 = extract<15:8>(v2048)
  t203 = extract<63:56>(v2050)
  t204 = extract<55:48>(v2050)
  t205 = extract<47:40>(v2050)
  t206 = extract<39:32>(v2050)
  t207 = extract<31:24>(v2050)
  t208 = extract<23:16>(v2050)
  t209 = extract<15:8>(v2050)
  t210 = extract<63:56>(v2054)
  t211 = extract<55:48>(v2054)
  t212 = extract<47:40>(v2054)
  t213 = extract<39:32>(v2054)
  t214 = extract<31:24>(v2054)
  t215 = extract<23:16>(v2054)
  t216 = extract<15:8>(v2054)
  t217 = extract<63:56>(v2058)
  t218 = extract<55:48>(v2058)
  t219 = extract<47:40>(v2058)
  t220 = extract<39:32>(v2058)
  t221 = extract<31:24>(v2058)
  t222 = extract<23:16>(v2058)
  t223 = extract<15:8>(v2058)
  t224 = extract<63:56>(v2056)
  t225 = extract<55:48>(v2056)
  t226 = extract<47:40>(v2056)
  t227 = extract<39:32>(v2056)
  t228 = extract<31:24>(v2056)
  t229 = extract<23:16>(v2056)
  t230 = extract<15:8>(v2056)
  t231 = extract<63:56>(v2051)
  t232 = extract<55:48>(v2051)
  t233 = extract<47:40>(v2051)
  t234 = extract<39:32>(v2051)
  t235 = extract<31:24>(v2051)
  t236 = extract<23:16>(v2051)
  t237 = extract<15:8>(v2051)
  t238 = extract<63:56>(v2053)
  t239 = extract<55:48>(v2053)
  t240 = extract<47:40>(v2053)
  t241 = extract<39:32>(v2053)
  t242 = extract<31:24>(v2053)
  t243 = extract<23:16>(v2053)
  t244 = extract<15:8>(v2053)
  t245 = extract<63:56>(v2055)
  t246 = extract<55:48>(v2055)
  t247 = extract<47:40>(v2055)
  t248 = extract<39:32>(v2055)
  t249 = extract<31:24>(v2055)
  t250 = extract<23:16>(v2055)
  t251 = extract<15:8>(v2055)
  t252 = extract<63:56>(v2057)
  t253 = extract<55:48>(v2057)
  t254 = extract<47:40>(v2057)
  t255 = extract<39:32>(v2057)
  t256 = extract<31:24>(v2057)
  t257 = extract<23:16>(v2057)
  t258 = extract<15:8>(v2057)
  t259 = extract<63:56>(v2403)
  t260 = extract<55:48>(v2403)
  t261 = extract<47:40>(v2403)
  t262 = extract<39:32>(v2403)
  t263 = extract<31:24>(v2403)
  t264 = extract<23:16>(v2403)
  t265 = extract<15:8>(v2403)
  t266 = extract<63:56>(v2059)
  t267 = extract<55:48>(v2059)
  t268 = extract<47:40>(v2059)
  t269 = extract<39:32>(v2059)
  t270 = extract<31:24>(v2059)
  t271 = extract<23:16>(v2059)
  t272 = extract<15:8>(v2059)
  t273 = extract<63:56>(v2049)
  t274 = extract<55:48>(v2049)
  t275 = extract<47:40>(v2049)
  t276 = extract<39:32>(v2049)
  t277 = extract<31:24>(v2049)
  t278 = extract<23:16>(v2049)
  t279 = extract<15:8>(v2049)
  t280 = extract<63:56>(v4013)
  t281 = extract<55:48>(v4013)
  t282 = extract<47:40>(v4013)
  t283 = extract<39:32>(v4013)
  t284 = extract<31:24>(v4013)
  t285 = extract<23:16>(v4013)
  t286 = extract<15:8>(v4013)
  t287 = (v5168 - v5175)
  t288 = (extract<31:0>(v5187) & extract<31:0>(v5117))
  t289 = extract<63:56>(v5190)
  t290 = extract<55:48>(v5190)
  t291 = extract<47:40>(v5190)
  t292 = extract<39:32>(v5190)
  t293 = extract<31:24>(v5189)
  t294 = extract<23:16>(v5189)
  t295 = extract<15:8>(v5189)
  t296 = extract<63:56>(v5536)
  t297 = extract<55:48>(v5536)
  t298 = extract<47:40>(v5536)
  t299 = extract<39:32>(v5536)
  t300 = extract<31:24>(v5536)
  t301 = extract<23:16>(v5536)
  t302 = extract<15:8>(v5536)
  t303 = extract<63:56>(v5549)
  t304 = extract<55:48>(v5549)
  t305 = extract<47:40>(v5549)
  t306 = extract<39:32>(v5549)
  t307 = extract<31:24>(v5549)
  t308 = extract<23:16>(v5549)
  t309 = extract<15:8>(v5549)
  t310 = extract<63:56>(v5575)
  t311 = extract<55:48>(v5575)
  t312 = extract<47:40>(v5575)
  t313 = extract<39:32>(v5575)
  t314 = extract<31:24>(v5575)
  t315 = extract<23:16>(v5575)
  t316 = extract<15:8>(v5575)
  t317 = extract<63:56>(v5588)
  t318 = extract<55:48>(v5588)
  t319 = extract<47:40>(v5588)
  t320 = extract<39:32>(v5588)
  t321 = extract<31:24>(v5588)
  t322 = extract<23:16>(v5588)
  t323 = extract<15:8>(v5588)
  t324 = extract<63:56>(v5601)
  t325 = extract<55:48>(v5601)
  t326 = extract<47:40>(v5601)
  t327 = extract<39:32>(v5601)
  t328 = extract<31:24>(v5601)
  t329 = extract<23:16>(v5601)
  t330 = extract<15:8>(v5601)
  t331 = extract<63:56>(v5614)
  t332 = extract<55:48>(v5614)
  t333 = extract<47:40>(v5614)
  t334 = extract<39:32>(v5614)
  t335 = extract<31:24>(v5614)
  t336 = extract<23:16>(v5614)
  t337 = extract<15:8>(v5614)
  t338 = extract<63:56>(v5627)
  t339 = extract<55:48>(v5627)
  t340 = extract<47:40>(v5627)
  t341 = extract<39:32>(v5627)
  t342 = extract<31:24>(v5627)
  t343 = extract<23:16>(v5627)
  t344 = extract<15:8>(v5627)
  t345 = extract<63:56>(v6532)
  t346 = extract<55:48>(v6532)
  t347 = extract<47:40>(v6532)
  t348 = extract<39:32>(v6532)
  t349 = extract<31:24>(v6532)
  t350 = extract<23:16>(v6532)
  t351 = extract<15:8>(v6532)
  t352 = extract<31:0>(v6567)
  t353 = (v6569 & 0x3dc9d12)
  t354 = (v6572 + v6572)
  t355 = extract<31:0>((v6567 + v6589))
  t356 = (v6591 & 0x3fffffff)
  t357 = -(v6580)
  t358 = extract<31:0>((v6567 + v6605))
  t359 = (v6613 + 0x23dc9d12)
  t360 = (v6616 & 0x3fffffff)
  t361 = (extract<31:0>(v6644) & 0x2c35ae09)
  t362 = (v6596 - 0x23dc9d12)
  t363 = (v6625 - v6596)
  t364 = (extract<31:0>(v6635) + extract<31:0>(v6674))
  t365 = extract<31:0>((v6694 + v6702))
  t366 = (v6704 & 0x3fffffff)
  t367 = (v6704 - v6651)
  t368 = (v6717 - extract<31:0>(v6691))
  t369 = (0x3fffffff & v6726)
  t370 = (v6709 - 0x361ad704)
  t371 = (v6693 & 0x3fffffff)
  t372 = (v6651 + extract<31:0>(v6691))
  t373 = -(v6815)
  t374 = (v6824 & 0x3fffffff)
  t375 = (v6735 - v6709)
  t376 = (((((((v6668 == 1) ? 0x1 : 0x0) & ((v6797 == 1) ? 0x1 : 0x0)) | ((v6784 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6759)) - (((((~(v6851) & ~(v6855)) == 1) ? 0x1 : 0x0) | ((((~(v6685) & ~(v6689)) == 1) ? 0x1 : 0x0) & ((v6838 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v6768) & 0x3))) + 0x1)
  t377 = zext<?>(v6906)
  t378 = extract<63:56>(v7080)
  t379 = extract<55:48>(v7080)
  t380 = extract<47:40>(v7080)
  t381 = extract<39:32>(v7080)
  t382 = extract<31:24>(v7080)
  t383 = extract<23:16>(v7080)
  t384 = extract<15:8>(v7080)
  t385 = extract<63:56>(v7337)
  t386 = extract<55:48>(v7337)
  t387 = extract<47:40>(v7337)
  t388 = extract<39:32>(v7337)
  t389 = extract<31:24>(v7337)
  t390 = extract<23:16>(v7337)
  t391 = extract<15:8>(v7337)
  t392 = extract<63:56>(v7436)
  t393 = extract<55:48>(v7436)
  t394 = extract<47:40>(v7436)
  t395 = extract<39:32>(v7436)
  t396 = extract<31:24>(v7436)
  t397 = extract<23:16>(v7436)
  t398 = extract<15:8>(v7436)
  t399 = extract<63:56>(v7973)
  t400 = extract<55:48>(v7973)
  t401 = extract<47:40>(v7973)
  t402 = extract<39:32>(v7973)
  t403 = extract<31:24>(v7973)
  t404 = extract<23:16>(v7973)
  t405 = extract<15:8>(v7973)
  t406 = extract<63:56>(v7994)
  t407 = extract<55:48>(v7994)
  t408 = extract<47:40>(v7994)
  t409 = extract<39:32>(v7994)
  t410 = extract<31:24>(v7994)
  t411 = extract<23:16>(v7994)
  t412 = extract<15:8>(v7994)
  t413 = extract<63:56>(v8009)
  t414 = extract<55:48>(v8009)
  t415 = extract<47:40>(v8009)
  t416 = extract<39:32>(v8009)
  t417 = extract<31:24>(v8009)
  t418 = extract<23:16>(v8009)
  t419 = extract<15:8>(v8009)
  t420 = extract<63:56>(v8318)
  t421 = extract<55:48>(v8318)
  t422 = extract<47:40>(v8318)
  t423 = extract<39:32>(v8318)
  t424 = extract<31:24>(v8318)
  t425 = extract<23:16>(v8318)
  t426 = extract<15:8>(v8318)
  t427 = extract<63:56>(v8331)
  t428 = extract<55:48>(v8331)
  t429 = extract<47:40>(v8331)
  t430 = extract<39:32>(v8331)
  t431 = extract<31:24>(v8331)
  t432 = extract<23:16>(v8331)
  t433 = extract<15:8>(v8331)
  t434 = extract<63:56>(v8344)
  t435 = extract<55:48>(v8344)
  t436 = extract<47:40>(v8344)
  t437 = extract<39:32>(v8344)
  t438 = extract<31:24>(v8344)
  t439 = extract<23:16>(v8344)
  t440 = extract<15:8>(v8344)
  t441 = extract<63:56>(v8368)
  t442 = extract<55:48>(v8368)
  t443 = extract<47:40>(v8368)
  t444 = extract<39:32>(v8368)
  t445 = extract<31:24>(v8368)
  t446 = extract<23:16>(v8368)
  t447 = extract<15:8>(v8368)
  t448 = extract<63:56>(v7759)
  t449 = extract<55:48>(v7759)
  t450 = extract<47:40>(v7759)
  t451 = extract<39:32>(v7759)
  t452 = extract<31:24>(v7759)
  t453 = extract<23:16>(v7759)
  t454 = extract<15:8>(v7759)
  t455 = extract<63:56>(v7961)
  t456 = extract<55:48>(v7961)
  t457 = extract<47:40>(v7961)
  t458 = extract<39:32>(v7961)
  t459 = extract<31:24>(v7961)
  t460 = extract<23:16>(v7961)
  t461 = extract<15:8>(v7961)
  t462 = extract<63:56>(v8528)
  t463 = extract<55:48>(v8528)
  t464 = extract<47:40>(v8528)
  t465 = extract<39:32>(v8528)
  t466 = extract<31:24>(v8528)
  t467 = extract<23:16>(v8528)
  t468 = extract<15:8>(v8528)
  t469 = extract<7:0>(v8888)
  t470 = (0x2 * extract<7:0>(v8888))
  t471 = (0x3 * extract<7:0>(v8888))
  t472 = (0x4 * extract<7:0>(v8888))
  t473 = (0x5 * extract<7:0>(v8888))
  t474 = (0x6 * extract<7:0>(v8888))
  t475 = (0x7 * extract<7:0>(v8888))
  t476 = (0x8 * extract<7:0>(v8888))
  t477 = (0x9 * extract<7:0>(v8888))
  t478 = (0xa * extract<7:0>(v8888))
  t479 = (0xb * extract<7:0>(v8888))
  t480 = (0xc * extract<7:0>(v8888))
  t481 = (0xd * extract<7:0>(v8888))
  t482 = (0xe * extract<7:0>(v8888))
  t483 = (0xf * extract<7:0>(v8888))
  t484 = (0x10 * extract<7:0>(v8888))
  t485 = (0x11 * extract<7:0>(v8888))
  t486 = (0x12 * extract<7:0>(v8888))
  t487 = (0x13 * extract<7:0>(v8888))
  t488 = (0x14 * extract<7:0>(v8888))
  t489 = (0x15 * extract<7:0>(v8888))
  t490 = (0x16 * extract<7:0>(v8888))
  t491 = (0x17 * extract<7:0>(v8888))
  t492 = (0x18 * extract<7:0>(v8888))
  t493 = (0x19 * extract<7:0>(v8888))
  t494 = (0x1a * extract<7:0>(v8888))
  t495 = (0x1b * extract<7:0>(v8888))
  t496 = (0x1c * extract<7:0>(v8888))
  t497 = (0x1d * extract<7:0>(v8888))
  t498 = (0x1e * extract<7:0>(v8888))
  t499 = (0x1f * extract<7:0>(v8888))
  t500 = (0x20 * extract<7:0>(v8888))
  t501 = (0x21 * extract<7:0>(v8888))
  t502 = (0x22 * extract<7:0>(v8888))
  t503 = (0x23 * extract<7:0>(v8888))
  t504 = (0x24 * extract<7:0>(v8888))
  t505 = (0x25 * extract<7:0>(v8888))
  t506 = (0x26 * extract<7:0>(v8888))
  t507 = (0x27 * extract<7:0>(v8888))
  t508 = (0x28 * extract<7:0>(v8888))
  t509 = (0x29 * extract<7:0>(v8888))
  t510 = (0x2a * extract<7:0>(v8888))
  t511 = (0x2b * extract<7:0>(v8888))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411c37a6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142bfce64: mov rbp, rsp
    rbp = v2770;

    // 0x142bfce75: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x142bfce7d: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x142bfce85: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x142bfcebf: mov rsi, rdx
    rsi = v2839;

    // 0x142bfcec5: mov r10, rax
    r10 = v2830;

    // 0x142bfced3: mov r12, rdi
    r12 = v2805;

    // 0x142bfcee4: mov r8, rax
    r8 = v2881;

    // 0x142bfcee7: mov r14, rax
    r14 = v2881;

    // 0x142bfceea: xor r8, rdi
    r8 = v2896;

    // 0x142bfcef1: mov rcx, r8
    rcx = v2909;

    // 0x142bfcef8: mov r9, r8
    r9 = v2909;

    // 0x142bfcf20: mov rdi, r14
    rdi = v2900;

    // 0x142bfcf23: mov r13, r14
    r13 = v2900;

    // 0x142bfcf26: xor rdi, rsi
    rdi = v2959;

    // 0x142bfcf2d: mov rcx, rdi
    rcx = v2972;

    // 0x142bfcf34: mov r8, rdi
    r8 = v2972;

    // 0x142bfcf48: mov r14, r9
    r14 = v2955;

    // 0x142bfcf62: mov r8, r13
    r8 = v2963;

    // 0x142bfcf69: xor r8, rsi
    r8 = v3030;

    // 0x142bfcf70: mov rcx, r8
    rcx = v3052;

    // 0x142bfcf77: mov r9, r8
    r9 = v3052;

    // 0x142bfcf9e: or rcx, rdi
    rcx = v3023;

    // 0x142bfcfaf: mov r8, r13
    r8 = v2963;

    // 0x142bfcfb2: xor r8, rdi
    r8 = v3135;

    // 0x142bfcfb9: mov rcx, r8
    rcx = v3146;

    // 0x142bfcfc0: mov r9, r8
    r9 = v3146;

    // 0x142bfcfeb: imul rax, rcx
    rax = v2940;

    // 0x142bfcfef: mov r8, rcx
    r8 = v3207;

    // 0x142bfcff9: mov rcx, r11
    rcx = v2803;

    // 0x142bfd013: mov r10, rdi
    r10 = v3244;

    // 0x142bfd023: mov rsi, rdx
    rsi = v2839;

    // 0x142bfd046: imul rdi, r8
    rdi = v3275;

    // 0x142bfd04a: mov r9, r8
    r9 = v3218;

    // 0x142bfd08d: mov r10, rsi
    r10 = v3392;

    // 0x142bfd09d: mov rsi, rdx
    rsi = v2839;

    // 0x142bfd0cf: add r8, rdi
    r8 = v3435;

    // 0x142bfd0df: mov rsi, rdx
    rsi = v2839;

    // 0x142bfd0f6: mov r12, r10
    r12 = v3394;

    // 0x142bfd103: sub rax, r8
    rax = v3521;

    // 0x142bfd113: imul rdi, r9
    rdi = v3496;

    // 0x142bfd12b: mov rsi, rdx
    rsi = v2839;

    // 0x142bfd14e: imul rdi, r9
    rdi = v3591;

    // 0x142bfd155: mov r10, rsi
    r10 = v3621;

    // 0x142bfd165: mov rsi, rdx
    rsi = v2839;

    // 0x142bfd18c: imul rdi, r9
    rdi = v3652;

    // 0x142bfd196: mov r13, rdi
    r13 = v3693;

    // 0x142bfd1c4: mov r14, rbx
    r14 = v2807;

    // 0x142bfd1ce: mov rsi, rdx
    rsi = v2839;

    // 0x142bfd1f5: imul rdi, r9
    rdi = v3767;

    // 0x142bfd1fc: mov rbx, rcx
    rbx = v3808;

    // 0x142bfd20c: mov rax, rdx
    rax = v2839;

    // 0x142bfd240: add rax, rsi
    rax = v3866;

    // 0x142bfd267: sub rcx, rax
    rcx = v3917;

    // 0x142bfd277: imul rsi, r9
    rsi = v3905;

    // 0x142bfd285: add rdi, rax
    rdi = v3955;

    // 0x142bfd28c: add rdi, rdx
    rdi = v3963;

    // 0x142bfd29b: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2805;

    // 0x142bfd29f: mov rcx, rdi
    rcx = v3996;

    // 0x142bfd2a5: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2673;

    // 0x142bfd2ac: mov r12, qword ptr [rdx + 0x120]
    r12 = v2057;

    // 0x142bfd2b3: mov rdx, r12
    rdx = v4009;

    // 0x142bfd2b6: and rdx, rax
    rdx = t1;

    // 0x142bfd2b9: mov r14, r12
    r14 = v4009;

    // 0x142bfd2bc: shr r14, 0x1e
    r14 = t2;

    // 0x142bfd2c0: and r14, rax
    r14 = t3;

    // 0x142bfd2d1: add r8, rax
    r8 = v4050;

    // 0x142bfd2df: mov rax, qword ptr [rbp - 8]
    rax = v3551;

    // 0x142bfd309: mov r15, rdx
    r15 = v4013;

    // 0x142bfd310: mov rax, rdx
    rax = v4013;

    // 0x142bfd31f: mov r11, rcx
    r11 = v4174;

    // 0x142bfd326: add r11, rax
    r11 = v4159;

    // 0x142bfd32d: mov rbx, r15
    rbx = v4195;

    // 0x142bfd334: add rbx, r11
    rbx = v4187;

    // 0x142bfd344: mov rsi, rbx
    rsi = v4208;

    // 0x142bfd37c: mov r13, rbx
    r13 = v4208;

    // 0x142bfd3c8: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2805;

    // 0x142bfd3cc: mov rax, rdi
    rax = v4427;

    // 0x142bfd3d7: mov rdx, rsi
    rdx = v4227;

    // 0x142bfd3e6: shr r12, 0x3c
    r12 = t4;

    // 0x142bfd464: mov rdx, rax
    rdx = v4704;

    // 0x142bfd471: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2807;

    // 0x142bfd488: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2673;

    // 0x142bfd48f: mov rax, qword ptr [r15 + 0xc0]
    rax = v2390;

    // 0x142bfd4a0: mov rdi, rdx
    rdi = v4711;

    // 0x142bfd4bd: mov r14, qword ptr [rbp - 0x98]
    r14 = v3394;

    // 0x142bfd4c8: sub rdx, rcx
    rdx = v4787;

    // 0x142bfd4d8: lea rsi, [rdi + rcx]
    rsi = v4757;

    // 0x142bfd4dc: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2826;

    // 0x142bfd4e7: mov r9, rax
    r9 = v4823;

    // 0x142bfd4ea: mov rax, qword ptr [r15 + 0x158]
    rax = v2059;

    // 0x142bfd4fb: mov r8, rax
    r8 = v4829;

    // 0x142bfd4fe: xor r8, rdi
    r8 = t5;

    // 0x142bfd501: imul r8, rdi
    r8 = t6;

    // 0x142bfd505: mov rcx, r8
    rcx = v4842;

    // 0x142bfd508: shr rcx, 0x3c
    rcx = t7;

    // 0x142bfd50c: mov rdx, r8
    rdx = v4842;

    // 0x142bfd50f: shr rdx, 0x20
    rdx = t8;

    // 0x142bfd513: shr rdx, cl
    rdx = t9;

    // 0x142bfd516: add r9, rsi
    r9 = v4819;

    // 0x142bfd520: xor rdx, r8
    rdx = t10;

    // 0x142bfd523: imul rdx, rdi
    rdx = t11;

    // 0x142bfd531: mov rdi, rax
    rdi = v4829;

    // 0x142bfd534: xor rdi, rsi
    rdi = t12;

    // 0x142bfd537: imul rdi, rsi
    rdi = t13;

    // 0x142bfd53b: mov rcx, rdi
    rcx = v4912;

    // 0x142bfd53e: shr rcx, 0x3c
    rcx = t14;

    // 0x142bfd542: mov r8, rdi
    r8 = v4912;

    // 0x142bfd545: shr r8, 0x20
    r8 = t15;

    // 0x142bfd549: shr r8, cl
    r8 = t16;

    // 0x142bfd54c: xor r8, rdi
    r8 = t17;

    // 0x142bfd54f: imul r8, rsi
    r8 = t18;

    // 0x142bfd553: xor r8, rdx
    r8 = t19;

    // 0x142bfd560: add rsi, r8
    rsi = t20;

    // 0x142bfd56d: mov r9, rax
    r9 = v4829;

    // 0x142bfd570: xor r9, r8
    r9 = t21;

    // 0x142bfd573: imul r9, r8
    r9 = t22;

    // 0x142bfd577: mov rcx, r9
    rcx = v4980;

    // 0x142bfd57a: shr rcx, 0x3c
    rcx = t23;

    // 0x142bfd57e: mov rdi, r9
    rdi = v4980;

    // 0x142bfd581: shr rdi, 0x20
    rdi = t24;

    // 0x142bfd585: shr rdi, cl
    rdi = t25;

    // 0x142bfd588: xor rdi, r9
    rdi = t26;

    // 0x142bfd58b: imul rdi, r8
    rdi = t27;

    // 0x142bfd58f: xor rdi, rdx
    rdi = t28;

    // 0x142bfd59c: mov r9, rax
    r9 = v4829;

    // 0x142bfd59f: xor r9, r8
    r9 = t29;

    // 0x142bfd5a2: imul r9, r8
    r9 = t30;

    // 0x142bfd5a6: mov rcx, r9
    rcx = v5038;

    // 0x142bfd5a9: shr rcx, 0x3c
    rcx = t31;

    // 0x142bfd5ad: mov r10, r9
    r10 = v5038;

    // 0x142bfd5b0: shr r10, 0x20
    r10 = t32;

    // 0x142bfd5b4: shr r10, cl
    r10 = t33;

    // 0x142bfd5c1: xor rcx, rdi
    rcx = t34;

    // 0x142bfd5c4: xor r10, r9
    r10 = t35;

    // 0x142bfd5c7: imul r10, r8
    r10 = t36;

    // 0x142bfd5cb: xor r10, rdx
    r10 = t37;

    // 0x142bfd5d8: xor r8, r10
    r8 = t38;

    // 0x142bfd5dd: or r8, rcx
    r8 = t39;

    // 0x142bfd5e0: sete dil
    rdi = t40;

    // 0x142bfd5ee: xor rax, r8
    rax = t41;

    // 0x142bfd5f1: imul rax, r8
    rax = t42;

    // 0x142bfd5f5: mov rcx, rax
    rcx = v5128;

    // 0x142bfd5f8: shr rcx, 0x3c
    rcx = t43;

    // 0x142bfd5fc: mov r9, rax
    r9 = v5128;

    // 0x142bfd5ff: shr r9, 0x20
    r9 = t44;

    // 0x142bfd603: shr r9, cl
    r9 = t45;

    // 0x142bfd606: xor r9, rax
    r9 = t46;

    // 0x142bfd609: imul r9, r8
    r9 = t47;

    // 0x142bfd60d: xor r9, rdx
    r9 = t48;

    // 0x142bfd622: sete al
    rax = t49;

    // 0x142bfd625: and eax, edi
    rax = t50;

    // 0x142bfd627: mov r11, rax
    r11 = v5190;

    // 0x142bfd62e: mov rdx, qword ptr [r15 + 0x50]
    rdx = v2054;

    // 0x142bfd63c: mov rax, rdx
    rax = v5210;

    // 0x142bfd63f: xor rax, r8
    rax = t51;

    // 0x142bfd642: imul rax, r8
    rax = t52;

    // 0x142bfd646: mov rcx, rax
    rcx = v5223;

    // 0x142bfd649: shr rcx, 0x3c
    rcx = t53;

    // 0x142bfd64d: mov rdi, rax
    rdi = v5223;

    // 0x142bfd650: shr rdi, 0x20
    rdi = t54;

    // 0x142bfd654: shr rdi, cl
    rdi = t55;

    // 0x142bfd657: xor rdi, rax
    rdi = t56;

    // 0x142bfd664: mov r10, rdx
    r10 = v5210;

    // 0x142bfd667: xor r10, r9
    r10 = t57;

    // 0x142bfd66a: imul r10, r9
    r10 = t58;

    // 0x142bfd66e: mov rcx, r10
    rcx = v5270;

    // 0x142bfd671: shr rcx, 0x3c
    rcx = t59;

    // 0x142bfd675: mov rax, r10
    rax = v5270;

    // 0x142bfd678: shr rax, 0x20
    rax = t60;

    // 0x142bfd67c: shr rax, cl
    rax = t61;

    // 0x142bfd67f: imul rdi, r8
    rdi = t62;

    // 0x142bfd683: xor rax, r10
    rax = t63;

    // 0x142bfd686: imul rax, r9
    rax = t64;

    // 0x142bfd68a: xor rdi, rax
    rdi = t65;

    // 0x142bfd697: mov r9, rdx
    r9 = v5210;

    // 0x142bfd69a: xor r9, r8
    r9 = t66;

    // 0x142bfd69d: imul r9, r8
    r9 = t67;

    // 0x142bfd6a1: mov rcx, r9
    rcx = v5332;

    // 0x142bfd6a4: shr rcx, 0x3c
    rcx = t68;

    // 0x142bfd6a8: mov r10, r9
    r10 = v5332;

    // 0x142bfd6ab: shr r10, 0x20
    r10 = t69;

    // 0x142bfd6af: shr r10, cl
    r10 = t70;

    // 0x142bfd6bc: xor rcx, rdi
    rcx = t71;

    // 0x142bfd6bf: xor r10, r9
    r10 = t72;

    // 0x142bfd6c2: imul r10, r8
    r10 = t73;

    // 0x142bfd6c6: xor r10, rax
    r10 = t74;

    // 0x142bfd6d3: xor rdi, r10
    rdi = t75;

    // 0x142bfd6d6: or rdi, rcx
    rdi = t76;

    // 0x142bfd6e3: mov r9, rdx
    r9 = v5210;

    // 0x142bfd6e6: xor r9, r8
    r9 = t77;

    // 0x142bfd6e9: imul r9, r8
    r9 = t78;

    // 0x142bfd6ed: mov rcx, r9
    rcx = v5415;

    // 0x142bfd6f0: shr rcx, 0x3c
    rcx = t79;

    // 0x142bfd6f4: mov r10, r9
    r10 = v5415;

    // 0x142bfd6f7: shr r10, 0x20
    r10 = t80;

    // 0x142bfd6fb: shr r10, cl
    r10 = t81;

    // 0x142bfd6fe: xor r10, r9
    r10 = t82;

    // 0x142bfd701: imul r10, r8
    r10 = t83;

    // 0x142bfd705: xor r10, rax
    r10 = t84;

    // 0x142bfd712: xor rcx, r10
    rcx = t85;

    // 0x142bfd715: imul rsi, r11
    rsi = t86;

    // 0x142bfd72d: sub r8, rsi
    r8 = t87;

    // 0x142bfd737: or rcx, rdi
    rcx = t88;

    // 0x142bfd73a: mov rdi, qword ptr [r15]
    rdi = v2710;

    // 0x142bfd744: mov rdi, qword ptr [r15 + 8]
    rdi = v2048;

    // 0x142bfd74c: mov rdi, qword ptr [r15 + 0x30]
    rdi = v2050;

    // 0x142bfd75f: mov rdi, qword ptr [r15 + 0x88]
    rdi = v2058;

    // 0x142bfd76d: mov rdi, qword ptr [r15 + 0xe8]
    rdi = v2051;

    // 0x142bfd77b: mov rdi, qword ptr [r15 + 0xf8]
    rdi = v2053;

    // 0x142bfd789: mov rdi, qword ptr [r15 + 0x100]
    rdi = v2055;

    // 0x142bfd797: mov rcx, qword ptr [r15 + 0x170]
    rcx = v2049;

    // 0x142bfd7a9: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3315;

    // 0x142bfd7b8: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3330;

    // 0x142bfd7c7: sete r11b
    r11 = t89;

    // 0x142bfd7d5: xor rdx, r9
    rdx = t90;

    // 0x142bfd7d8: imul rdx, r9
    rdx = t91;

    // 0x142bfd7dc: mov rcx, rdx
    rcx = v5683;

    // 0x142bfd7df: shr rcx, 0x3c
    rcx = t92;

    // 0x142bfd7e3: mov r10, rdx
    r10 = v5683;

    // 0x142bfd7e6: shr r10, 0x20
    r10 = t93;

    // 0x142bfd7ea: shr r10, cl
    r10 = t94;

    // 0x142bfd7ed: mov rcx, qword ptr [rbp - 8]
    rcx = v4084;

    // 0x142bfd7f1: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4052;

    // 0x142bfd7f9: xor r10, rdx
    r10 = t95;

    // 0x142bfd7fc: imul r10, r9
    r10 = t96;

    // 0x142bfd800: xor r10, rax
    r10 = t97;

    // 0x142bfd803: add r8, rsi
    r8 = v5471;

    // 0x142bfd806: sub r10, r8
    r10 = t98;

    // 0x142bfd813: add rax, r10
    rax = t99;

    // 0x142bfd816: mov rcx, r14
    rcx = v4795;

    // 0x142bfd824: add rax, r8
    rax = v5736;

    // 0x142bfd83b: sub r15, rax
    r15 = t100;

    // 0x142bfd84c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2963;

    // 0x142bfd850: xor rdx, r8
    rdx = v5828;

    // 0x142bfd857: mov rcx, rdx
    rcx = v5839;

    // 0x142bfd85e: mov r10, rdx
    r10 = v5839;

    // 0x142bfd872: sub rsi, rax
    rsi = t101;

    // 0x142bfd875: sub rsi, r15
    rsi = v5870;

    // 0x142bfd88a: mov r14, r12
    r14 = v4821;

    // 0x142bfd89d: mov rcx, r10
    rcx = v5897;

    // 0x142bfd8a0: sub rcx, rax
    rcx = t102;

    // 0x142bfd8a3: sub rcx, r15
    rcx = v5945;

    // 0x142bfd8a6: sub rcx, rsi
    rcx = v5953;

    // 0x142bfd8b3: add r12, rcx
    r12 = t103;

    // 0x142bfd8c0: mov r10, rdi
    r10 = v5716;

    // 0x142bfd8c3: xor r10, r9
    r10 = v5979;

    // 0x142bfd8ca: mov rcx, r10
    rcx = v5990;

    // 0x142bfd8d1: mov r8, r10
    r8 = v5990;

    // 0x142bfd8e8: mov r11, rdi
    r11 = v5716;

    // 0x142bfd8eb: xor r11, r10
    r11 = v6026;

    // 0x142bfd8f2: mov rcx, r11
    rcx = v6037;

    // 0x142bfd8f9: mov rbx, r11
    rbx = v6037;

    // 0x142bfd90e: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3305;

    // 0x142bfd912: mov r10, r14
    r10 = v5915;

    // 0x142bfd944: mov r11, rdi
    r11 = v5716;

    // 0x142bfd947: xor r11, r10
    r11 = v6140;

    // 0x142bfd94e: mov rcx, r11
    rcx = v6151;

    // 0x142bfd955: mov r14, r11
    r14 = v6151;

    // 0x142bfd978: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4099;

    // 0x142bfd980: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3714;

    // 0x142bfd984: mov r10, qword ptr [rbp - 0xf0]
    r10 = v4114;

    // 0x142bfd99c: mov r11, rdi
    r11 = v5716;

    // 0x142bfd99f: mov rdx, rdi
    rdx = v5716;

    // 0x142bfd9a6: xor r11, r10
    r11 = v6245;

    // 0x142bfd9ad: mov rcx, r11
    rcx = v6269;

    // 0x142bfd9b4: mov r14, r11
    r14 = v6269;

    // 0x142bfd9be: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3662;

    // 0x142bfd9c5: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4129;

    // 0x142bfd9f8: xor rdx, r14
    rdx = v6350;

    // 0x142bfd9ff: mov rcx, rdx
    rcx = v6359;

    // 0x142bfda06: mov rdi, rdx
    rdi = v6359;

    // 0x142bfda2b: mov rcx, rdi
    rcx = v6424;

    // 0x142bfda2e: sub rcx, rax
    rcx = t104;

    // 0x142bfda31: sub rcx, r15
    rcx = v6444;

    // 0x142bfda34: sub rcx, rsi
    rcx = v6452;

    // 0x142bfda37: sub rcx, r12
    rcx = v6460;

    // 0x142bfda44: add r8, rcx
    r8 = t105;

    // 0x142bfda47: add rax, qword ptr [rbp - 0xc0]
    rax = t106;

    // 0x142bfda4e: add rax, r15
    rax = v6486;

    // 0x142bfda51: add rax, rsi
    rax = v6494;

    // 0x142bfda54: add rax, r12
    rax = v6502;

    // 0x142bfda61: add rcx, rax
    rcx = t107;

    // 0x142bfda68: add rcx, r8
    rcx = v6520;

    // 0x142bfda72: mov r15, qword ptr [rbp - 0x68]
    r15 = v5536;

    // 0x142bfda76: sub r15, qword ptr [rbp - 0xb8]
    r15 = t108;

    // 0x142bfda7d: mov r8, qword ptr [rbp - 0x40]
    r8 = v5190;

    // 0x142bfda81: imul r8, r15
    r8 = t109;

    // 0x142bfda85: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5575;

    // 0x142bfda8c: mov eax, edi
    rax = t110;

    // 0x142bfda8e: and eax, 0x3dc9d12
    rax = t111;

    // 0x142bfda93: add eax, eax
    rax = t112;

    // 0x142bfda9b: lea r11d, [rdi + r10]
    r11 = t113;

    // 0x142bfdaa4: and r11d, esi
    r11 = t114;

    // 0x142bfdaa7: neg eax
    rax = t115;

    // 0x142bfdaa9: lea edx, [rdi + rax]
    rdx = t116;

    // 0x142bfdaac: add edx, 0x23dc9d12
    rdx = t117;

    // 0x142bfdab2: and edx, esi
    rdx = t118;

    // 0x142bfdab4: mov r9, rdi
    r9 = v6567;

    // 0x142bfdab7: shr r9, 0x1e
    r9 = t119;

    // 0x142bfdabb: mov rcx, rdi
    rcx = v6567;

    // 0x142bfdabe: shr rcx, 0x1d
    rcx = t120;

    // 0x142bfdac2: and ecx, 0x2c35ae09
    rcx = t121;

    // 0x142bfdacd: setb al
    rax = t122;

    // 0x142bfdad5: seta bl
    rbx = t123;

    // 0x142bfdad8: add r9d, eax
    r9 = t124;

    // 0x142bfdae1: lea r11d, [r9 + r14]
    r11 = t125;

    // 0x142bfdae5: mov r10d, r11d
    r10 = t125;

    // 0x142bfdae8: and r10d, esi
    r10 = t126;

    // 0x142bfdaeb: sub r11d, ecx
    r11 = t127;

    // 0x142bfdaee: sub r11d, ebx
    r11 = t128;

    // 0x142bfdaf1: and esi, r11d
    rsi = t129;

    // 0x142bfdaf4: shl r11, 0x1e
    r11 = t130;

    // 0x142bfdaf8: or rdx, r11
    rdx = t131;

    // 0x142bfdafb: mov r11, rdi
    r11 = v6567;

    // 0x142bfdafe: shr r11, 0x3c
    r11 = t132;

    // 0x142bfdb02: mov r12, rdi
    r12 = v6567;

    // 0x142bfdb05: shr r12, 0x3b
    r12 = t133;

    // 0x142bfdb09: and r12b, 3
    r12 = t134;

    // 0x142bfdb10: setb r14b
    r14 = t135;

    // 0x142bfdb1b: sete r9b
    r9 = t136;

    // 0x142bfdb1f: and al, r9b
    rax = t137;

    // 0x142bfdb22: or al, r14b
    rax = t138;

    // 0x142bfdb25: add ecx, ebx
    rcx = t139;

    // 0x142bfdb27: neg ecx
    rcx = t140;

    // 0x142bfdb2f: sete cl
    rcx = t141;

    // 0x142bfdb32: and bl, cl
    rbx = t142;

    // 0x142bfdb37: seta cl
    rcx = t143;

    // 0x142bfdb3a: or cl, bl
    rcx = t144;

    // 0x142bfdb3c: add cl, r12b
    rcx = t145;

    // 0x142bfdb3f: add al, r11b
    rax = t146;

    // 0x142bfdb4c: and rdx, rsi
    rdx = t147;

    // 0x142bfdb4f: sub al, cl
    rax = t148;

    // 0x142bfdb51: inc al
    rax = t149;

    // 0x142bfdb53: movzx eax, al
    rax = t150;

    // 0x142bfdb56: shl rax, 0x3c
    rax = t151;

    // 0x142bfdb5a: or rdx, rax
    rdx = t152;

    // 0x142bfdb67: mov rax, qword ptr [rbp - 0xb0]
    rax = v2807;

    // 0x142bfdb75: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3445;

    // 0x142bfdb81: mov r9, qword ptr [rbp - 0x120]
    r9 = v3362;

    // 0x142bfdb98: mov r9, rax
    r9 = v6979;

    // 0x142bfdb9b: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5801;

    // 0x142bfdb9f: or r9, rbx
    r9 = v6986;

    // 0x142bfdba2: mov r10, qword ptr [rbp - 0x28]
    r10 = v5764;

    // 0x142bfdba6: mov rcx, r10
    rcx = v6997;

    // 0x142bfdba9: or rcx, r9
    rcx = v6990;

    // 0x142bfdbb0: mov r13, qword ptr [rbp - 0x58]
    r13 = v6395;

    // 0x142bfdbb4: mov r14, r13
    r14 = v7019;

    // 0x142bfdbb7: mov r11, qword ptr [rbp - 0x78]
    r11 = v6085;

    // 0x142bfdbbb: or r14, r11
    r14 = v7023;

    // 0x142bfdbc2: mov r12, qword ptr [rbp - 0x60]
    r12 = v5926;

    // 0x142bfdbc6: or r9, r12
    r9 = v6990;

    // 0x142bfdbc9: or r9, r10
    r9 = v7045;

    // 0x142bfdbcc: mov rcx, r10
    rcx = v6997;

    // 0x142bfdbcf: or r9, r14
    r9 = v7052;

    // 0x142bfdbd2: sub rdi, rdx
    rdi = t153;

    // 0x142bfdbd5: imul rdi, r9
    rdi = v7068;

    // 0x142bfdbd9: add rdi, rdx
    rdi = t154;

    // 0x142bfdbe3: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5614;

    // 0x142bfdbea: lea r9, [r8 + rdi]
    r9 = t155;

    // 0x142bfdbee: sub rdx, r9
    rdx = t156;

    // 0x142bfdbf6: add r8, rdx
    r8 = v6563;

    // 0x142bfdbf9: sub r15, r8
    r15 = t157;

    // 0x142bfdc06: mov r14, qword ptr [rbp - 0x68]
    r14 = v5536;

    // 0x142bfdc0a: imul r8, r14
    r8 = t158;

    // 0x142bfdc18: imul r10, r14
    r10 = t159;

    // 0x142bfdc1c: sub r8, r9
    r8 = t160;

    // 0x142bfdc1f: mov r14, qword ptr [rbp - 0xe8]
    r14 = v5601;

    // 0x142bfdc26: sub r14, r9
    r14 = t161;

    // 0x142bfdc29: sub r10, r9
    r10 = t162;

    // 0x142bfdc2c: add r9, rdx
    r9 = v7101;

    // 0x142bfdc2f: sub r8, rdx
    r8 = v7145;

    // 0x142bfdc32: sub r14, rdx
    r14 = v7155;

    // 0x142bfdc35: sub r10, rdx
    r10 = v7163;

    // 0x142bfdc38: mov rdx, r15
    rdx = v7123;

    // 0x142bfdc3f: sub r8, rdx
    r8 = v7179;

    // 0x142bfdc46: sub r14, rdx
    r14 = v7187;

    // 0x142bfdc49: sub r10, rdx
    r10 = v7195;

    // 0x142bfdc4c: add rdx, r8
    rdx = v7217;

    // 0x142bfdc4f: sub r14, r8
    r14 = v7221;

    // 0x142bfdc52: mov rbx, r14
    rbx = v7245;

    // 0x142bfdc55: sub r10, r8
    r10 = v7229;

    // 0x142bfdc58: add r9, rdx
    r9 = v7171;

    // 0x142bfdc5b: sub r15, rdx
    r15 = v7123;

    // 0x142bfdc5e: mov r14, r12
    r14 = v7043;

    // 0x142bfdc61: mov rdx, rbx
    rdx = v7253;

    // 0x142bfdc68: add r9, rdx
    r9 = v7263;

    // 0x142bfdc6b: sub r10, rdx
    r10 = v7255;

    // 0x142bfdc6e: sub r15, rdx
    r15 = v7271;

    // 0x142bfdc75: add r9, r10
    r9 = v7287;

    // 0x142bfdc78: sub r15, r10
    r15 = v7303;

    // 0x142bfdc7b: mov rcx, r13
    rcx = v7019;

    // 0x142bfdc82: add r15, r9
    r15 = v7315;

    // 0x142bfdc89: mov r10, qword ptr [rbp - 0x38]
    r10 = v5549;

    // 0x142bfdc8d: mov r8, rdi
    r8 = v7099;

    // 0x142bfdc90: sub r10, rdi
    r10 = t163;

    // 0x142bfdc93: mov rdx, qword ptr [rbp - 8]
    rdx = v7001;

    // 0x142bfdc97: imul rdx, r10
    rdx = v7360;

    // 0x142bfdc9b: mov r9, qword ptr [rbp - 0x70]
    r9 = v3714;

    // 0x142bfdc9f: mov rdi, r9
    rdi = v7374;

    // 0x142bfdca2: sub rdi, r8
    rdi = t164;

    // 0x142bfdca5: add r8, rdx
    r8 = t165;

    // 0x142bfdca8: sub rdi, rdx
    rdi = t166;

    // 0x142bfdcab: sub r10, rdx
    r10 = t167;

    // 0x142bfdcb2: add r8, rdi
    r8 = v7386;

    // 0x142bfdcb5: sub r10, rdi
    r10 = v7402;

    // 0x142bfdcb8: mov r12, qword ptr [rbp - 0x10]
    r12 = v7025;

    // 0x142bfdcc0: add r10, r8
    r10 = v7414;

    // 0x142bfdcc7: mov rdx, r9
    rdx = v7374;

    // 0x142bfdcca: mov r15, qword ptr [rbp - 0xf8]
    r15 = v5562;

    // 0x142bfdcd4: mov rdi, r14
    rdi = v7279;

    // 0x142bfdce9: sub r14, rdx
    r14 = v7475;

    // 0x142bfdcf0: mov r13, r11
    r13 = v7023;

    // 0x142bfdcf3: add r14, rdx
    r14 = v7469;

    // 0x142bfdcf6: lea rdx, [r14 + r15]
    rdx = v7457;

    // 0x142bfdcfd: mov r10, rcx
    r10 = v7331;

    // 0x142bfdd04: add r14, rdx
    r14 = v7501;

    // 0x142bfdd07: or rsi, rdi
    rsi = v6959;

    // 0x142bfdd0a: mov rcx, rdi
    rcx = v7467;

    // 0x142bfdd0d: or rsi, r12
    rsi = v7525;

    // 0x142bfdd1a: imul rdx, rsi
    rdx = v7541;

    // 0x142bfdd2b: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2803;

    // 0x142bfdd32: imul rsi, rdi
    rsi = v7557;

    // 0x142bfdd44: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5588;

    // 0x142bfdd4b: imul r9, rsi
    r9 = t168;

    // 0x142bfdd59: imul rdx, rsi
    rdx = t169;

    // 0x142bfdd5d: sub rsi, r15
    rsi = t170;

    // 0x142bfdd60: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5764;

    // 0x142bfdd64: or rax, rbx
    rax = v6979;

    // 0x142bfdd67: imul rax, rsi
    rax = v7588;

    // 0x142bfdd6b: add r15, rax
    r15 = t171;

    // 0x142bfdd6e: sub rdi, r15
    rdi = t172;

    // 0x142bfdd71: add rdi, qword ptr [rbp - 0x138]
    rdi = t173;

    // 0x142bfdd78: sub r9, r15
    r9 = t174;

    // 0x142bfdd7b: mov r12, qword ptr [rbp - 0x20]
    r12 = v5801;

    // 0x142bfdd83: sub rdi, r9
    rdi = v7625;

    // 0x142bfdd90: add rdi, r8
    rdi = t175;

    // 0x142bfdd93: add rax, r9
    rax = v7605;

    // 0x142bfdd96: sub rsi, rax
    rsi = t176;

    // 0x142bfdd99: sub rdx, r15
    rdx = t177;

    // 0x142bfdd9c: sub rdx, r9
    rdx = v7681;

    // 0x142bfdd9f: add r9, r15
    r9 = v7609;

    // 0x142bfdda6: mov r11, rcx
    r11 = v7532;

    // 0x142bfdda9: sub rdx, rdi
    rdx = v7689;

    // 0x142bfddac: sub rsi, rdi
    rsi = v7673;

    // 0x142bfddaf: add r9, rdi
    r9 = v7697;

    // 0x142bfddb6: sub rsi, rdx
    rsi = v7719;

    // 0x142bfddb9: add r9, rdx
    r9 = v7727;

    // 0x142bfddc0: add r9, rsi
    r9 = v7747;

    // 0x142bfddcd: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2805;

    // 0x142bfddd5: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4711;

    // 0x142bfdddf: mov rdx, rdi
    rdx = v7777;

    // 0x142bfdde2: imul rdx, qword ptr [rbp - 0x40]
    rdx = t178;

    // 0x142bfdde7: add rsi, rdx
    rsi = t179;

    // 0x142bfddea: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6928;

    // 0x142bfddee: sub rcx, rsi
    rcx = t180;

    // 0x142bfddf1: mov r8, rsi
    r8 = v7791;

    // 0x142bfddfe: add rsi, rcx
    rsi = t181;

    // 0x142bfde06: add rdx, rsi
    rdx = v7787;

    // 0x142bfde09: sub rdi, rdx
    rdi = t182;

    // 0x142bfde0c: sub rax, r8
    rax = t183;

    // 0x142bfde0f: mov r10, qword ptr [rbp - 0x18]
    r10 = v5716;

    // 0x142bfde13: mov rcx, r10
    rcx = v7849;

    // 0x142bfde16: sub rcx, r8
    rcx = t183;

    // 0x142bfde19: lea rdx, [r8 + rsi]
    rdx = v7809;

    // 0x142bfde1d: sub rax, rsi
    rax = v7841;

    // 0x142bfde20: sub rcx, rsi
    rcx = v7853;

    // 0x142bfde23: mov rsi, rdi
    rsi = v7833;

    // 0x142bfde2a: sub rax, rsi
    rax = v7863;

    // 0x142bfde31: sub rcx, rsi
    rcx = v7871;

    // 0x142bfde34: add rsi, rax
    rsi = v7893;

    // 0x142bfde37: sub rcx, rax
    rcx = v7897;

    // 0x142bfde3a: add rdx, rsi
    rdx = v7861;

    // 0x142bfde3d: sub rdi, rsi
    rdi = v7833;

    // 0x142bfde44: add rdx, rcx
    rdx = v7921;

    // 0x142bfde47: sub rdi, rcx
    rdi = v7929;

    // 0x142bfde4f: add rdi, rdx
    rdi = v7941;

    // 0x142bfde52: mov rax, qword ptr [rbp - 0x48]
    rax = v5627;

    // 0x142bfde56: mov rcx, r10
    rcx = v7849;

    // 0x142bfde59: sub rax, r10
    rax = v7969;

    // 0x142bfde60: mov rdx, qword ptr [rbp - 8]
    rdx = v7001;

    // 0x142bfde64: imul rdx, rax
    rdx = v7973;

    // 0x142bfde6c: add rcx, rdx
    rcx = v7994;

    // 0x142bfde78: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5644;

    // 0x142bfde83: mov r15, qword ptr [rbp - 0x108]
    r15 = v5659;

    // 0x142bfde91: mov rax, r15
    rax = v8041;

    // 0x142bfde98: mov rsi, rdx
    rsi = v8030;

    // 0x142bfde9b: mov r8, rdx
    r8 = v8030;

    // 0x142bfdebd: or r13, rsi
    r13 = v8123;

    // 0x142bfdec2: mov rcx, r8
    rcx = v8063;

    // 0x142bfdecf: mov r8, r15
    r8 = v8041;

    // 0x142bfdeea: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3975;

    // 0x142bfdef1: mov r11, qword ptr [rbp - 0x118]
    r11 = v4871;

    // 0x142bfdf2b: or rax, rcx
    rax = v8271;

    // 0x142bfdf32: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5644;

    // 0x142bfdf43: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x142bfdf4a: mov r13, qword ptr [rbp - 0x88]
    r13 = v6532;

    // 0x142bfdf55: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7337;

    // 0x142bfdf5e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7436;

    // 0x142bfdf6c: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7080;

    // 0x142bfdf7b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7559;

    // 0x142bfdfb8: btr rax, 0x3f
    rax = v8278;

    // 0x142bfdfbd: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8009;

    // 0x142bfdfc1: sub rax, rdx
    rax = t184;

    // 0x142bfdfc4: add rax, rcx
    rax = v8476;

    // 0x142bfdfc7: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7973;

    // 0x142bfdfcf: mov r14, qword ptr [rbp - 0x60]
    r14 = v5926;

    // 0x142bfdfd7: add rdx, rax
    rdx = v8474;

    // 0x142bfdfda: sub rcx, rax
    rcx = v8494;

    // 0x142bfdfe2: add rcx, rdx
    rcx = v8508;

    // 0x142bfdffe: mov r10, qword ptr [rbp - 0x78]
    r10 = v6085;

    // 0x142bfe006: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6424;

    // 0x142bfe00d: sub rdx, rax
    rdx = v8563;

    // 0x142bfe01d: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6395;

    // 0x142bfe025: add rax, qword ptr [rbp - 0xc0]
    rax = v5523;

    // 0x142bfe039: add rdx, rcx
    rdx = v8599;

    // 0x142bfe04e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5190;

    // 0x142bfe052: imul rax, rcx
    rax = t185;

    // 0x142bfe060: imul rdx, rcx
    rdx = t186;

    // 0x142bfe06e: add rcx, rdx
    rcx = t187;

    // 0x142bfe076: sub rdx, rcx
    rdx = v8636;

    // 0x142bfe083: add rsi, rdx
    rsi = t188;

    // 0x142bfe08b: sub rdx, rsi
    rdx = v8654;

    // 0x142bfe098: lea r8, [rdx + rdi]
    r8 = t189;

    // 0x142bfe0a1: sub rdx, r8
    rdx = v8676;

    // 0x142bfe0ae: add r9, rdx
    r9 = t190;

    // 0x142bfe0b5: sub rdx, r9
    rdx = v8692;

    // 0x142bfe0b8: add rdi, rdx
    rdi = t191;

    // 0x142bfe0bf: sub rdx, rdi
    rdx = v8714;

    // 0x142bfe0cc: add r10, rdx
    r10 = t192;

    // 0x142bfe0d3: add rax, qword ptr [rbp - 0x128]
    rax = t193;

    // 0x142bfe0da: add rax, rcx
    rax = v8756;

    // 0x142bfe0dd: add rax, rsi
    rax = v8764;

    // 0x142bfe0e0: add rax, r8
    rax = v8772;

    // 0x142bfe0e3: add rax, r9
    rax = v8780;

    // 0x142bfe0e6: add rax, rdi
    rax = v8788;

    // 0x142bfe0e9: add rax, r10
    rax = v8796;

    // 0x142bfe0ec: add rax, r13
    rax = t194;

    // 0x142bfe0f9: add rcx, rax
    rcx = t195;

    // 0x142bfe103: pop rbp
    rbp = v2057;

    // 0x14046ba41: mov rsp, r12
    rsp = v8316;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8331;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8344;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7517;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8368;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7759;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7961;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8528;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046ba51: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t196;
    *(uint8_t*)0x7fff001fee4e = t197;
    *(uint8_t*)0x7fff001fee4d = t198;
    *(uint8_t*)0x7fff001fee4c = t199;
    *(uint8_t*)0x7fff001fee4b = t200;
    *(uint8_t*)0x7fff001fee4a = t201;
    *(uint8_t*)0x7fff001fee49 = t202;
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
    *(uint8_t*)0x7fff001fee77 = t203;
    *(uint8_t*)0x7fff001fee76 = t204;
    *(uint8_t*)0x7fff001fee75 = t205;
    *(uint8_t*)0x7fff001fee74 = t206;
    *(uint8_t*)0x7fff001fee73 = t207;
    *(uint8_t*)0x7fff001fee72 = t208;
    *(uint8_t*)0x7fff001fee71 = t209;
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
    *(uint8_t*)0x7fff001fee97 = t210;
    *(uint8_t*)0x7fff001fee96 = t211;
    *(uint8_t*)0x7fff001fee95 = t212;
    *(uint8_t*)0x7fff001fee94 = t213;
    *(uint8_t*)0x7fff001fee93 = t214;
    *(uint8_t*)0x7fff001fee92 = t215;
    *(uint8_t*)0x7fff001fee91 = t216;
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
    *(uint8_t*)0x7fff001feecf = t217;
    *(uint8_t*)0x7fff001feece = t218;
    *(uint8_t*)0x7fff001feecd = t219;
    *(uint8_t*)0x7fff001feecc = t220;
    *(uint8_t*)0x7fff001feecb = t221;
    *(uint8_t*)0x7fff001feeca = t222;
    *(uint8_t*)0x7fff001feec9 = t223;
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
    *(uint8_t*)0x7fff001fee27 = t224;
    *(uint8_t*)0x7fff001fee26 = t225;
    *(uint8_t*)0x7fff001fee25 = t226;
    *(uint8_t*)0x7fff001fee24 = t227;
    *(uint8_t*)0x7fff001fee23 = t228;
    *(uint8_t*)0x7fff001fee22 = t229;
    *(uint8_t*)0x7fff001fee21 = t230;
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
    *(uint8_t*)0x7fff001fef2f = t231;
    *(uint8_t*)0x7fff001fef2e = t232;
    *(uint8_t*)0x7fff001fef2d = t233;
    *(uint8_t*)0x7fff001fef2c = t234;
    *(uint8_t*)0x7fff001fef2b = t235;
    *(uint8_t*)0x7fff001fef2a = t236;
    *(uint8_t*)0x7fff001fef29 = t237;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t238;
    *(uint8_t*)0x7fff001fef3e = t239;
    *(uint8_t*)0x7fff001fef3d = t240;
    *(uint8_t*)0x7fff001fef3c = t241;
    *(uint8_t*)0x7fff001fef3b = t242;
    *(uint8_t*)0x7fff001fef3a = t243;
    *(uint8_t*)0x7fff001fef39 = t244;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t245;
    *(uint8_t*)0x7fff001fef46 = t246;
    *(uint8_t*)0x7fff001fef45 = t247;
    *(uint8_t*)0x7fff001fef44 = t248;
    *(uint8_t*)0x7fff001fef43 = t249;
    *(uint8_t*)0x7fff001fef42 = t250;
    *(uint8_t*)0x7fff001fef41 = t251;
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
    *(uint8_t*)0x7fff001fef67 = t252;
    *(uint8_t*)0x7fff001fef66 = t253;
    *(uint8_t*)0x7fff001fef65 = t254;
    *(uint8_t*)0x7fff001fef64 = t255;
    *(uint8_t*)0x7fff001fef63 = t256;
    *(uint8_t*)0x7fff001fef62 = t257;
    *(uint8_t*)0x7fff001fef61 = t258;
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
    *(uint8_t*)0x7fff001fef97 = t259;
    *(uint8_t*)0x7fff001fef96 = t260;
    *(uint8_t*)0x7fff001fef95 = t261;
    *(uint8_t*)0x7fff001fef94 = t262;
    *(uint8_t*)0x7fff001fef93 = t263;
    *(uint8_t*)0x7fff001fef92 = t264;
    *(uint8_t*)0x7fff001fef91 = t265;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t266;
    *(uint8_t*)0x7fff001fef9e = t267;
    *(uint8_t*)0x7fff001fef9d = t268;
    *(uint8_t*)0x7fff001fef9c = t269;
    *(uint8_t*)0x7fff001fef9b = t270;
    *(uint8_t*)0x7fff001fef9a = t271;
    *(uint8_t*)0x7fff001fef99 = t272;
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
    *(uint8_t*)0x7fff001fefb7 = t273;
    *(uint8_t*)0x7fff001fefb6 = t274;
    *(uint8_t*)0x7fff001fefb5 = t275;
    *(uint8_t*)0x7fff001fefb4 = t276;
    *(uint8_t*)0x7fff001fefb3 = t277;
    *(uint8_t*)0x7fff001fefb2 = t278;
    *(uint8_t*)0x7fff001fefb1 = t279;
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

    // 0x1403f3a14: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411c37b7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411c37c8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142bfce63: push rbp
    *(uint8_t*)0x7fff001fee37 = t252;
    *(uint8_t*)0x7fff001fee36 = t253;
    *(uint8_t*)0x7fff001fee35 = t254;
    *(uint8_t*)0x7fff001fee34 = t255;
    *(uint8_t*)0x7fff001fee33 = t256;
    *(uint8_t*)0x7fff001fee32 = t257;
    *(uint8_t*)0x7fff001fee31 = t258;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142bfce6e: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x142bfce9a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x67df324dee8c9386;

    // 0x142bfceb8: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v2803;

    // 0x142bfcec8: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xf4;
    *(uint8_t*)0x7fff001fecfe = 0xa8;
    *(uint8_t*)0x7fff001fecfd = 0x15;
    *(uint8_t*)0x7fff001fecfc = 0xe7;
    *(uint8_t*)0x7fff001fecfb = 0x3d;
    *(uint8_t*)0x7fff001fecfa = 0x18;
    *(uint8_t*)0x7fff001fecf9 = 0x95;
    *(uint64_t*)0x7fff001fecf8 = v2830;

    // 0x142bfced6: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x142bfcf65: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v2963;

    // 0x142bfcf8b: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v3019;

    // 0x142bfcfde: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bfd054: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3315;

    // 0x142bfd05c: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3330;

    // 0x142bfd06c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfede1ed46dad9ea3;

    // 0x142bfd073: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3362;

    // 0x142bfd086: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfede1ed46dad9ea4;

    // 0x142bfd0cb: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3445;

    // 0x142bfd0f9: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v3394;

    // 0x142bfd11a: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3551;

    // 0x142bfd185: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3662;

    // 0x142bfd1b3: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3714;

    // 0x142bfd1c7: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x18;
    *(uint8_t*)0x7fff001fed86 = 0xab;
    *(uint8_t*)0x7fff001fed85 = 0xb6;
    *(uint8_t*)0x7fff001fed84 = 0xa;
    *(uint8_t*)0x7fff001fed83 = 0xda;
    *(uint8_t*)0x7fff001fed82 = 0x2a;
    *(uint8_t*)0x7fff001fed81 = 0xd8;
    *(uint64_t*)0x7fff001fed80 = v2807;

    // 0x142bfd1f1: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v3305;

    // 0x142bfd28f: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0xb4;
    *(uint8_t*)0x7fff001fed06 = 0x8d;
    *(uint8_t*)0x7fff001fed05 = 0xe4;
    *(uint8_t*)0x7fff001fed04 = 0x3f;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x50;
    *(uint8_t*)0x7fff001fed01 = 0xa5;
    *(uint64_t*)0x7fff001fed00 = v3975;

    // 0x142bfd2d4: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4052;

    // 0x142bfd2d8: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2826;

    // 0x142bfd2e7: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4084;

    // 0x142bfd2ef: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v4099;

    // 0x142bfd2f7: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4114;

    // 0x142bfd302: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v4129;

    // 0x142bfd30c: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t280;
    *(uint8_t*)0x7fff001fedfe = t281;
    *(uint8_t*)0x7fff001fedfd = t282;
    *(uint8_t*)0x7fff001fedfc = t283;
    *(uint8_t*)0x7fff001fedfb = t284;
    *(uint8_t*)0x7fff001fedfa = t285;
    *(uint8_t*)0x7fff001fedf9 = t286;
    *(uint64_t*)0x7fff001fedf8 = v4013;

    // 0x142bfd317: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4159;

    // 0x142bfd389: mov dword ptr [rbp - 0x48], r8d
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x142bfd39a: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bfd3a1: cmp eax, edx
    *(bytes<0>*)<sym> = 0x3f15ae9;

    // 0x142bfd3be: mov dword ptr [rbp - 0x30], edx
    *(uint32_t*)0x7fff001fee00 = 0x2ed5494;

    // 0x142bfd3f0: cmp qword ptr [rbp - 0x40], r11
    *(bytes<0>*)<sym> = v4159;

    // 0x142bfd403: cmp rsi, r11
    *(bytes<0>*)<sym> = v4227;

    // 0x142bfd424: test ebx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bfd432: cmp dword ptr [rbp - 0x30], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bfd440: cmp r13d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x2ed5494;

    // 0x142bfd496: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v4736;

    // 0x142bfd4a3: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x66;
    *(uint8_t*)0x7fff001fed26 = 0x5b;
    *(uint8_t*)0x7fff001fed25 = 0xb5;
    *(uint8_t*)0x7fff001fed24 = 0x52;
    *(uint8_t*)0x7fff001fed23 = 0x53;
    *(uint8_t*)0x7fff001fed22 = 0xf1;
    *(uint8_t*)0x7fff001fed21 = 0x5a;
    *(uint64_t*)0x7fff001fed20 = v4711;

    // 0x142bfd519: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x66;
    *(uint8_t*)0x7fff001fed1e = 0x5b;
    *(uint8_t*)0x7fff001fed1d = 0xb5;
    *(uint8_t*)0x7fff001fed1c = 0x52;
    *(uint8_t*)0x7fff001fed1b = 0x53;
    *(uint8_t*)0x7fff001fed1a = 0xf1;
    *(uint8_t*)0x7fff001fed19 = 0x5a;
    *(uint64_t*)0x7fff001fed18 = v4871;

    // 0x142bfd61a: cmp r9, rax
    *(bytes<0>*)<sym> = t287;

    // 0x142bfd625: and eax, edi
    *(bytes<0>*)<sym> = t288;

    // 0x142bfd62a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t289;
    *(uint8_t*)0x7fff001fedf6 = t290;
    *(uint8_t*)0x7fff001fedf5 = t291;
    *(uint8_t*)0x7fff001fedf4 = t292;
    *(uint8_t*)0x7fff001fedf3 = t293;
    *(uint8_t*)0x7fff001fedf2 = t294;
    *(uint8_t*)0x7fff001fedf1 = t295;
    *(uint64_t*)0x7fff001fedf0 = v5190;

    // 0x142bfd71f: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5477;

    // 0x142bfd73d: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x76;
    *(uint8_t*)0x7fff001fed76 = 0xe9;
    *(uint8_t*)0x7fff001fed75 = 0xfd;
    *(uint8_t*)0x7fff001fed74 = 0xf7;
    *(uint8_t*)0x7fff001fed73 = 0x97;
    *(uint8_t*)0x7fff001fed72 = 0x56;
    *(uint8_t*)0x7fff001fed71 = 0xf6;
    *(uint64_t*)0x7fff001fed70 = v5523;

    // 0x142bfd748: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t296;
    *(uint8_t*)0x7fff001fedce = t297;
    *(uint8_t*)0x7fff001fedcd = t298;
    *(uint8_t*)0x7fff001fedcc = t299;
    *(uint8_t*)0x7fff001fedcb = t300;
    *(uint8_t*)0x7fff001fedca = t301;
    *(uint8_t*)0x7fff001fedc9 = t302;
    *(uint64_t*)0x7fff001fedc8 = v5536;

    // 0x142bfd750: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t303;
    *(uint8_t*)0x7fff001fedfe = t304;
    *(uint8_t*)0x7fff001fedfd = t305;
    *(uint8_t*)0x7fff001fedfc = t306;
    *(uint8_t*)0x7fff001fedfb = t307;
    *(uint8_t*)0x7fff001fedfa = t308;
    *(uint8_t*)0x7fff001fedf9 = t309;
    *(uint64_t*)0x7fff001fedf8 = v5549;

    // 0x142bfd758: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v5562;

    // 0x142bfd766: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t310;
    *(uint8_t*)0x7fff001fed96 = t311;
    *(uint8_t*)0x7fff001fed95 = t312;
    *(uint8_t*)0x7fff001fed94 = t313;
    *(uint8_t*)0x7fff001fed93 = t314;
    *(uint8_t*)0x7fff001fed92 = t315;
    *(uint8_t*)0x7fff001fed91 = t316;
    *(uint64_t*)0x7fff001fed90 = v5575;

    // 0x142bfd774: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t317;
    *(uint8_t*)0x7fff001fed36 = t318;
    *(uint8_t*)0x7fff001fed35 = t319;
    *(uint8_t*)0x7fff001fed34 = t320;
    *(uint8_t*)0x7fff001fed33 = t321;
    *(uint8_t*)0x7fff001fed32 = t322;
    *(uint8_t*)0x7fff001fed31 = t323;
    *(uint64_t*)0x7fff001fed30 = v5588;

    // 0x142bfd782: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t324;
    *(uint8_t*)0x7fff001fed4e = t325;
    *(uint8_t*)0x7fff001fed4d = t326;
    *(uint8_t*)0x7fff001fed4c = t327;
    *(uint8_t*)0x7fff001fed4b = t328;
    *(uint8_t*)0x7fff001fed4a = t329;
    *(uint8_t*)0x7fff001fed49 = t330;
    *(uint64_t*)0x7fff001fed48 = v5601;

    // 0x142bfd790: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t331;
    *(uint8_t*)0x7fff001fed7e = t332;
    *(uint8_t*)0x7fff001fed7d = t333;
    *(uint8_t*)0x7fff001fed7c = t334;
    *(uint8_t*)0x7fff001fed7b = t335;
    *(uint8_t*)0x7fff001fed7a = t336;
    *(uint8_t*)0x7fff001fed79 = t337;
    *(uint64_t*)0x7fff001fed78 = v5614;

    // 0x142bfd79e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t338;
    *(uint8_t*)0x7fff001fedee = t339;
    *(uint8_t*)0x7fff001feded = t340;
    *(uint8_t*)0x7fff001fedec = t341;
    *(uint8_t*)0x7fff001fedeb = t342;
    *(uint8_t*)0x7fff001fedea = t343;
    *(uint8_t*)0x7fff001fede9 = t344;
    *(uint64_t*)0x7fff001fede8 = v5627;

    // 0x142bfd7b1: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5644;

    // 0x142bfd7c0: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5659;

    // 0x142bfd81c: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5764;

    // 0x142bfd82d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5801;

    // 0x142bfd883: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0xcb;
    *(uint8_t*)0x7fff001fed9e = 0xd9;
    *(uint8_t*)0x7fff001fed9d = 0x69;
    *(uint8_t*)0x7fff001fed9c = 0xdf;
    *(uint8_t*)0x7fff001fed9b = 0xae;
    *(uint8_t*)0x7fff001fed9a = 0xf4;
    *(uint8_t*)0x7fff001fed99 = 0x71;
    *(uint64_t*)0x7fff001fed98 = v5897;

    // 0x142bfd895: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5926;

    // 0x142bfd918: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6085;

    // 0x142bfd930: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x63680c484f6d02eb;

    // 0x142bfd975: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x74d0beac264d535d;

    // 0x142bfd97c: mov qword ptr [rcx + r13], rdi
    *(uint64_t*)0x7fff001fed58 = v5716;

    // 0x142bfd98b: mov qword ptr [r10 + r13], rcx
    *(uint64_t*)0x7fff001fed58 = v6228;

    // 0x142bfd9a2: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v5716;

    // 0x142bfd9cc: mov qword ptr [rdi + r13], rcx
    *(uint8_t*)0x7fff001fed5f = 0x58;
    *(uint8_t*)0x7fff001fed5e = 0xfd;
    *(uint8_t*)0x7fff001fed5d = 0xe7;
    *(uint8_t*)0x7fff001fed5c = 0x56;
    *(uint8_t*)0x7fff001fed5b = 0xaf;
    *(uint8_t*)0x7fff001fed5a = 0x1c;
    *(uint8_t*)0x7fff001fed59 = 0x89;
    *(uint64_t*)0x7fff001fed58 = v6298;

    // 0x142bfd9e7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe8721daddb2daead;

    // 0x142bfda16: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6395;

    // 0x142bfda24: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0xa1;
    *(uint8_t*)0x7fff001feda6 = 0xcb;
    *(uint8_t*)0x7fff001feda5 = 0x20;
    *(uint8_t*)0x7fff001feda4 = 0x13;
    *(uint8_t*)0x7fff001feda3 = 0xf;
    *(uint8_t*)0x7fff001feda2 = 0x8a;
    *(uint8_t*)0x7fff001feda1 = 0x1e;
    *(uint64_t*)0x7fff001feda0 = v6424;

    // 0x142bfda6b: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t345;
    *(uint8_t*)0x7fff001fedae = t346;
    *(uint8_t*)0x7fff001fedad = t347;
    *(uint8_t*)0x7fff001fedac = t348;
    *(uint8_t*)0x7fff001fedab = t349;
    *(uint8_t*)0x7fff001fedaa = t350;
    *(uint8_t*)0x7fff001feda9 = t351;
    *(uint64_t*)0x7fff001feda8 = v6532;

    // 0x142bfda8c: mov eax, edi
    *(bytes<0>*)<sym> = t352;

    // 0x142bfda8e: and eax, 0x3dc9d12
    *(bytes<0>*)<sym> = t353;

    // 0x142bfda93: add eax, eax
    *(bytes<0>*)<sym> = t354;

    // 0x142bfda9b: lea r11d, [rdi + r10]
    *(bytes<0>*)<sym> = t355;

    // 0x142bfdaa4: and r11d, esi
    *(bytes<0>*)<sym> = t356;

    // 0x142bfdaa7: neg eax
    *(bytes<0>*)<sym> = t357;

    // 0x142bfdaa9: lea edx, [rdi + rax]
    *(bytes<0>*)<sym> = t358;

    // 0x142bfdaac: add edx, 0x23dc9d12
    *(bytes<0>*)<sym> = t359;

    // 0x142bfdab2: and edx, esi
    *(bytes<0>*)<sym> = t360;

    // 0x142bfdac2: and ecx, 0x2c35ae09
    *(bytes<0>*)<sym> = t361;

    // 0x142bfdaca: cmp r11d, r10d
    *(bytes<0>*)<sym> = t362;

    // 0x142bfdad2: cmp edx, r11d
    *(bytes<0>*)<sym> = t363;

    // 0x142bfdad8: add r9d, eax
    *(bytes<0>*)<sym> = t364;

    // 0x142bfdae1: lea r11d, [r9 + r14]
    *(bytes<0>*)<sym> = t365;

    // 0x142bfdae8: and r10d, esi
    *(bytes<0>*)<sym> = t366;

    // 0x142bfdaeb: sub r11d, ecx
    *(bytes<0>*)<sym> = t367;

    // 0x142bfdaee: sub r11d, ebx
    *(bytes<0>*)<sym> = t368;

    // 0x142bfdaf1: and esi, r11d
    *(bytes<0>*)<sym> = t369;

    // 0x142bfdb0d: cmp r10d, r14d
    *(bytes<0>*)<sym> = t370;

    // 0x142bfdb14: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t371;

    // 0x142bfdb25: add ecx, ebx
    *(bytes<0>*)<sym> = t372;

    // 0x142bfdb27: neg ecx
    *(bytes<0>*)<sym> = t373;

    // 0x142bfdb29: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t374;

    // 0x142bfdb34: cmp esi, r10d
    *(bytes<0>*)<sym> = t375;

    // 0x142bfdb53: movzx eax, al
    *(bytes<0>*)<sym> = t376;
    *(bytes<0>*)<sym> = t377;

    // 0x142bfdb71: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x9e;
    *(uint8_t*)0x7fff001fedb6 = 0xbb;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x52;
    *(uint8_t*)0x7fff001fedb3 = 0x54;
    *(uint8_t*)0x7fff001fedb2 = 0xec;
    *(uint8_t*)0x7fff001fedb1 = 0x8b;
    *(uint64_t*)0x7fff001fedb0 = v6928;

    // 0x142bfdbac: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v7001;

    // 0x142bfdbbe: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7025;

    // 0x142bfdbdc: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t378;
    *(uint8_t*)0x7fff001fed96 = t379;
    *(uint8_t*)0x7fff001fed95 = t380;
    *(uint8_t*)0x7fff001fed94 = t381;
    *(uint8_t*)0x7fff001fed93 = t382;
    *(uint8_t*)0x7fff001fed92 = t383;
    *(uint8_t*)0x7fff001fed91 = t384;
    *(uint64_t*)0x7fff001fed90 = v7080;

    // 0x142bfdc85: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t385;
    *(uint8_t*)0x7fff001fedce = t386;
    *(uint8_t*)0x7fff001fedcd = t387;
    *(uint8_t*)0x7fff001fedcc = t388;
    *(uint8_t*)0x7fff001fedcb = t389;
    *(uint8_t*)0x7fff001fedca = t390;
    *(uint8_t*)0x7fff001fedc9 = t391;
    *(uint64_t*)0x7fff001fedc8 = v7337;

    // 0x142bfdcc3: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t392;
    *(uint8_t*)0x7fff001fedfe = t393;
    *(uint8_t*)0x7fff001fedfd = t394;
    *(uint8_t*)0x7fff001fedfc = t395;
    *(uint8_t*)0x7fff001fedfb = t396;
    *(uint8_t*)0x7fff001fedfa = t397;
    *(uint8_t*)0x7fff001fedf9 = t398;
    *(uint64_t*)0x7fff001fedf8 = v7436;

    // 0x142bfdd36: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v7559;

    // 0x142bfde5c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t399;
    *(uint8_t*)0x7fff001fedee = t400;
    *(uint8_t*)0x7fff001feded = t401;
    *(uint8_t*)0x7fff001fedec = t402;
    *(uint8_t*)0x7fff001fedeb = t403;
    *(uint8_t*)0x7fff001fedea = t404;
    *(uint8_t*)0x7fff001fede9 = t405;
    *(uint64_t*)0x7fff001fede8 = v7973;

    // 0x142bfde68: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t406;
    *(uint8_t*)0x7fff001fee2e = t407;
    *(uint8_t*)0x7fff001fee2d = t408;
    *(uint8_t*)0x7fff001fee2c = t409;
    *(uint8_t*)0x7fff001fee2b = t410;
    *(uint8_t*)0x7fff001fee2a = t411;
    *(uint8_t*)0x7fff001fee29 = t412;
    *(uint64_t*)0x7fff001fee28 = v7994;

    // 0x142bfde6f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t413;
    *(uint8_t*)0x7fff001fee1e = t414;
    *(uint8_t*)0x7fff001fee1d = t415;
    *(uint8_t*)0x7fff001fee1c = t416;
    *(uint8_t*)0x7fff001fee1b = t417;
    *(uint8_t*)0x7fff001fee1a = t418;
    *(uint8_t*)0x7fff001fee19 = t419;
    *(uint64_t*)0x7fff001fee18 = v8009;

    // 0x142bfdeaa: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bfdeb0: mov dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x142bfded9: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bfdef8: mov qword ptr [rdx + rsi], r11
    *(uint8_t*)0x7fff001ff00f = 0x66;
    *(uint8_t*)0x7fff001ff00e = 0x5b;
    *(uint8_t*)0x7fff001ff00d = 0xb5;
    *(uint8_t*)0x7fff001ff00c = 0x52;
    *(uint8_t*)0x7fff001ff00b = 0x53;
    *(uint8_t*)0x7fff001ff00a = 0xf1;
    *(uint8_t*)0x7fff001ff009 = 0x5a;
    *(uint64_t*)0x7fff001ff008 = v8192;

    // 0x142bfdefe: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bfdf40: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bfdf51: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t420;
    *(uint8_t*)0x7fff001fee46 = t421;
    *(uint8_t*)0x7fff001fee45 = t422;
    *(uint8_t*)0x7fff001fee44 = t423;
    *(uint8_t*)0x7fff001fee43 = t424;
    *(uint8_t*)0x7fff001fee42 = t425;
    *(uint8_t*)0x7fff001fee41 = t426;
    *(uint64_t*)0x7fff001fee40 = v8318;

    // 0x142bfdf59: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t427;
    *(uint8_t*)0x7fff001fee4e = t428;
    *(uint8_t*)0x7fff001fee4d = t429;
    *(uint8_t*)0x7fff001fee4c = t430;
    *(uint8_t*)0x7fff001fee4b = t431;
    *(uint8_t*)0x7fff001fee4a = t432;
    *(uint8_t*)0x7fff001fee49 = t433;
    *(uint64_t*)0x7fff001fee48 = v8331;

    // 0x142bfdf62: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t434;
    *(uint8_t*)0x7fff001fee76 = t435;
    *(uint8_t*)0x7fff001fee75 = t436;
    *(uint8_t*)0x7fff001fee74 = t437;
    *(uint8_t*)0x7fff001fee73 = t438;
    *(uint8_t*)0x7fff001fee72 = t439;
    *(uint8_t*)0x7fff001fee71 = t440;
    *(uint64_t*)0x7fff001fee70 = v8344;

    // 0x142bfdf67: mov qword ptr [r12 + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7517;

    // 0x142bfdf73: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t441;
    *(uint8_t*)0x7fff001feece = t442;
    *(uint8_t*)0x7fff001feecd = t443;
    *(uint8_t*)0x7fff001feecc = t444;
    *(uint8_t*)0x7fff001feecb = t445;
    *(uint8_t*)0x7fff001feeca = t446;
    *(uint8_t*)0x7fff001feec9 = t447;
    *(uint64_t*)0x7fff001feec8 = v8368;

    // 0x142bfdf7f: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8381;

    // 0x142bfdf87: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t448;
    *(uint8_t*)0x7fff001fef2e = t449;
    *(uint8_t*)0x7fff001fef2d = t450;
    *(uint8_t*)0x7fff001fef2c = t451;
    *(uint8_t*)0x7fff001fef2b = t452;
    *(uint8_t*)0x7fff001fef2a = t453;
    *(uint8_t*)0x7fff001fef29 = t454;
    *(uint64_t*)0x7fff001fef28 = v7759;

    // 0x142bfdf8f: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t455;
    *(uint8_t*)0x7fff001fef36 = t456;
    *(uint8_t*)0x7fff001fef35 = t457;
    *(uint8_t*)0x7fff001fef34 = t458;
    *(uint8_t*)0x7fff001fef33 = t459;
    *(uint8_t*)0x7fff001fef32 = t460;
    *(uint8_t*)0x7fff001fef31 = t461;
    *(uint64_t*)0x7fff001fef30 = v7961;

    // 0x142bfdfa0: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bfdfe5: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t462;
    *(uint8_t*)0x7fff001fefb6 = t463;
    *(uint8_t*)0x7fff001fefb5 = t464;
    *(uint8_t*)0x7fff001fefb4 = t465;
    *(uint8_t*)0x7fff001fefb3 = t466;
    *(uint8_t*)0x7fff001fefb2 = t467;
    *(uint8_t*)0x7fff001fefb1 = t468;
    *(uint64_t*)0x7fff001fefb0 = v8528;

    // 0x142bfe03c: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xa2;
    *(uint8_t*)0x7fff001fefde = 0x94;
    *(uint8_t*)0x7fff001fefdd = 0xc9;
    *(uint8_t*)0x7fff001fefdc = 0x81;
    *(uint8_t*)0x7fff001fefdb = 0x24;
    *(uint8_t*)0x7fff001fefda = 0x46;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8607;

    // 0x14046ba44: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xba;
    *(uint64_t*)0x7fff001fee38 = 0x14046ba49;

    // 0x14046ba51: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xba;
    *(uint64_t*)0x7fff001feff8 = 0x14046ba55;

    // 0x665bb55253f15ae9: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t469;
    *(uint8_t*)0x665bb55253f15ae9 = t469;

    // 0x665bb55253f15aeb: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t470;
    *(uint8_t*)0x665bb55253f15ae9 = t470;

    // 0x665bb55253f15aed: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t471;
    *(uint8_t*)0x665bb55253f15ae9 = t471;

    // 0x665bb55253f15aef: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t472;
    *(uint8_t*)0x665bb55253f15ae9 = t472;

    // 0x665bb55253f15af1: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t473;
    *(uint8_t*)0x665bb55253f15ae9 = t473;

    // 0x665bb55253f15af3: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t474;
    *(uint8_t*)0x665bb55253f15ae9 = t474;

    // 0x665bb55253f15af5: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t475;
    *(uint8_t*)0x665bb55253f15ae9 = t475;

    // 0x665bb55253f15af7: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t476;
    *(uint8_t*)0x665bb55253f15ae9 = t476;

    // 0x665bb55253f15af9: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t477;
    *(uint8_t*)0x665bb55253f15ae9 = t477;

    // 0x665bb55253f15afb: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t478;
    *(uint8_t*)0x665bb55253f15ae9 = t478;

    // 0x665bb55253f15afd: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t479;
    *(uint8_t*)0x665bb55253f15ae9 = t479;

    // 0x665bb55253f15aff: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t480;
    *(uint8_t*)0x665bb55253f15ae9 = t480;

    // 0x665bb55253f15b01: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t481;
    *(uint8_t*)0x665bb55253f15ae9 = t481;

    // 0x665bb55253f15b03: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t482;
    *(uint8_t*)0x665bb55253f15ae9 = t482;

    // 0x665bb55253f15b05: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t483;
    *(uint8_t*)0x665bb55253f15ae9 = t483;

    // 0x665bb55253f15b07: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t484;
    *(uint8_t*)0x665bb55253f15ae9 = t484;

    // 0x665bb55253f15b09: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t485;
    *(uint8_t*)0x665bb55253f15ae9 = t485;

    // 0x665bb55253f15b0b: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t486;
    *(uint8_t*)0x665bb55253f15ae9 = t486;

    // 0x665bb55253f15b0d: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t487;
    *(uint8_t*)0x665bb55253f15ae9 = t487;

    // 0x665bb55253f15b0f: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t488;
    *(uint8_t*)0x665bb55253f15ae9 = t488;

    // 0x665bb55253f15b11: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t489;
    *(uint8_t*)0x665bb55253f15ae9 = t489;

    // 0x665bb55253f15b13: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t490;
    *(uint8_t*)0x665bb55253f15ae9 = t490;

    // 0x665bb55253f15b15: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t491;
    *(uint8_t*)0x665bb55253f15ae9 = t491;

    // 0x665bb55253f15b17: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t492;
    *(uint8_t*)0x665bb55253f15ae9 = t492;

    // 0x665bb55253f15b19: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t493;
    *(uint8_t*)0x665bb55253f15ae9 = t493;

    // 0x665bb55253f15b1b: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t494;
    *(uint8_t*)0x665bb55253f15ae9 = t494;

    // 0x665bb55253f15b1d: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t495;
    *(uint8_t*)0x665bb55253f15ae9 = t495;

    // 0x665bb55253f15b1f: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t496;
    *(uint8_t*)0x665bb55253f15ae9 = t496;

    // 0x665bb55253f15b21: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t497;
    *(uint8_t*)0x665bb55253f15ae9 = t497;

    // 0x665bb55253f15b23: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t498;
    *(uint8_t*)0x665bb55253f15ae9 = t498;

    // 0x665bb55253f15b25: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t499;
    *(uint8_t*)0x665bb55253f15ae9 = t499;

    // 0x665bb55253f15b27: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t500;
    *(uint8_t*)0x665bb55253f15ae9 = t500;

    // 0x665bb55253f15b29: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t501;
    *(uint8_t*)0x665bb55253f15ae9 = t501;

    // 0x665bb55253f15b2b: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t502;
    *(uint8_t*)0x665bb55253f15ae9 = t502;

    // 0x665bb55253f15b2d: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t503;
    *(uint8_t*)0x665bb55253f15ae9 = t503;

    // 0x665bb55253f15b2f: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t504;
    *(uint8_t*)0x665bb55253f15ae9 = t504;

    // 0x665bb55253f15b31: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t505;
    *(uint8_t*)0x665bb55253f15ae9 = t505;

    // 0x665bb55253f15b33: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t506;
    *(uint8_t*)0x665bb55253f15ae9 = t506;

    // 0x665bb55253f15b35: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t507;
    *(uint8_t*)0x665bb55253f15ae9 = t507;

    // 0x665bb55253f15b37: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t508;
    *(uint8_t*)0x665bb55253f15ae9 = t508;

    // 0x665bb55253f15b39: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t509;
    *(uint8_t*)0x665bb55253f15ae9 = t509;

    // 0x665bb55253f15b3b: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t510;
    *(uint8_t*)0x665bb55253f15ae9 = t510;

    // 0x665bb55253f15b3d: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t511;
    *(uint8_t*)0x665bb55253f15ae9 = t511;
```
