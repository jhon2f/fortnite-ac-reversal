# Devirtualized pseudocode — chain driver_140421180

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140421180` |
| seed | `0xb6c005cfad40f533` |
| insns_emulated | `3588` |
| expected_insns | `931` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x333b49f7a254fd6c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 880 |
| raw mem_writes | 6286 |
| stmts after lifting | 2060 |
| constant-only writes before fold | 960 |
| constant-only writes after fold  | 960 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 452 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.38 |

## Final register state (meta.final_regs)

```
   rax = 0x333b49f7a254e926
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x333b49f7a254fd6e
```

## CSE common sub-expressions

```
    t1 = (v3020 + v3063)
    t2 = (v3022 + v3063)
    t3 = (v3024 + v3063)
    t4 = (v3026 + v3063)
    t5 = zext<?>(v3222)
    t6 = zext<?>(v3225)
    t7 = zext<?>(v3233)
    t8 = zext<?>(v3236)
    t9 = (v3244 >> 0x1d)
   t10 = zext<?>(v3266)
   t11 = zext<?>(v3269)
   t12 = zext<?>(v3285)
   t13 = (v3286 << 0x1d)
   t14 = (v3237 | v3296)
   t15 = zext<?>(v3310)
   t16 = (v3318 >> 0x3a)
   t17 = concat(extract<63:8>(v3320), (extract<7:0>(v3320) + zext<?>(v3329)))
   t18 = zext<?>(v3344)
   t19 = (v3345 << 0x3a)
   t20 = (v3303 & v3354)
   t21 = (v3356 - v2892)
   t22 = (v3363 + v3347)
   t23 = (v4407 + v3063)
   t24 = (v4525 ^ v4521)
   t25 = (v4527 * v4521)
   t26 = (v4538 >> 0x3c)
   t27 = (v4547 >> 0x20)
   t28 = (v4549 >> (zext<64>(extract<7:0>(v4540)) & 0x3f))
   t29 = (v4556 ^ v4534)
   t30 = (v4569 * v4521)
   t31 = (v4582 ^ v4580)
   t32 = (v4584 * v4580)
   t33 = (v4595 >> 0x3c)
   t34 = (v4604 >> 0x20)
   t35 = (v4606 >> (zext<64>(extract<7:0>(v4597)) & 0x3f))
   t36 = (v4613 ^ v4591)
   t37 = (v4620 * v4580)
   t38 = (v4576 ^ v4627)
   t39 = (v4640 ^ v4638)
   t40 = (v4642 * v4638)
   t41 = (v4653 >> 0x3c)
   t42 = (v4662 >> 0x20)
   t43 = (v4664 >> (zext<64>(extract<7:0>(v4655)) & 0x3f))
   t44 = (v4678 + v4631)
   t45 = (v4671 ^ v4649)
   t46 = (v4688 * v4638)
   t47 = (v4695 ^ v4627)
   t48 = (v4708 ^ v4706)
   t49 = (v4710 * v4706)
   t50 = (v4721 >> 0x3c)
   t51 = (v4730 >> 0x20)
   t52 = (v4732 >> (zext<64>(extract<7:0>(v4723)) & 0x3f))
   t53 = (v4746 ^ v4699)
   t54 = (v4739 ^ v4717)
   t55 = (v4755 * v4706)
   t56 = (v4762 ^ v4627)
   t57 = (v4773 ^ v4766)
   t58 = (v4775 | v4748)
   t59 = concat(0x0, ((v4811 == 1) ? 0x1 : 0x0))
   t60 = (v4817 ^ v4815)
   t61 = (v4819 * v4815)
   t62 = (v4830 >> 0x3c)
   t63 = (v4826 >> 0x20)
   t64 = (v4841 >> (zext<64>(extract<7:0>(v4834)) & 0x3f))
   t65 = (v4848 ^ v4832)
   t66 = (v4859 * v4815)
   t67 = (v4866 ^ v4627)
   t68 = concat(0x0, ((v4892 == 1) ? 0x1 : 0x0))
   t69 = (v4902 ^ v4898)
   t70 = (v4904 * v4898)
   t71 = (v4915 >> 0x3c)
   t72 = (v4924 >> 0x20)
   t73 = (v4926 >> (zext<64>(extract<7:0>(v4917)) & 0x3f))
   t74 = zext<?>(v4940)
   t75 = (v4933 ^ v4911)
   t76 = (v4961 * v4898)
   t77 = (v4974 ^ v4972)
   t78 = (v4976 * v4972)
   t79 = (v4987 >> 0x3c)
   t80 = (v4996 >> 0x20)
   t81 = (v4998 >> (zext<64>(extract<7:0>(v4989)) & 0x3f))
   t82 = (v5005 ^ v4983)
   t83 = (v5012 * v4972)
   t84 = (v4968 ^ v5019)
   t85 = (v5030 ^ v5023)
   t86 = (v5041 ^ v5039)
   t87 = (v5043 * v5039)
   t88 = (v5054 >> 0x3c)
   t89 = (v5063 >> 0x20)
   t90 = (v5065 >> (zext<64>(extract<7:0>(v5056)) & 0x3f))
   t91 = (v5072 ^ v5050)
   t92 = (v5079 * v5039)
   t93 = (v5086 ^ v5019)
   t94 = (v5099 ^ v5097)
   t95 = (v5101 * v5097)
   t96 = (v5112 >> 0x3c)
   t97 = (v5121 >> 0x20)
   t98 = (v5123 >> (zext<64>(extract<7:0>(v5114)) & 0x3f))
   t99 = (v5137 ^ v5090)
  t100 = (v5139 | v5032)
  t101 = (v5130 ^ v5108)
  t102 = (v5153 * v5097)
  t103 = (v5160 ^ v5019)
  t104 = (v5171 ^ v5164)
  t105 = (v4680 * v4948)
  t106 = (v5217 - v5180)
  t107 = (v5173 | v5146)
  t108 = concat(0x0, ((v5236 == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v5242)
  t110 = (v5265 ^ v5263)
  t111 = (v5267 * v5263)
  t112 = (v5278 >> 0x3c)
  t113 = (v5287 >> 0x20)
  t114 = (v5289 >> (zext<64>(extract<7:0>(v5280)) & 0x3f))
  t115 = (v5296 ^ v5274)
  t116 = (v5303 * v5263)
  t117 = (v5310 ^ v5019)
  t118 = (v5227 + v5180)
  t119 = (v5340 - v5332)
  t120 = (v5350 + v5342)
  t121 = (v5352 * v5250)
  t122 = (v5366 ^ v5364)
  t123 = (v5368 * v5364)
  t124 = (v5379 >> 0x3c)
  t125 = (v5388 >> 0x20)
  t126 = (v5390 >> (zext<64>(extract<7:0>(v5381)) & 0x3f))
  t127 = (v5360 + v5332)
  t128 = (v5397 ^ v5375)
  t129 = (v5412 * v5364)
  t130 = (v5425 ^ v5423)
  t131 = (v5427 * v5423)
  t132 = (v5438 >> 0x3c)
  t133 = (v5447 >> 0x20)
  t134 = (v5449 >> (zext<64>(extract<7:0>(v5440)) & 0x3f))
  t135 = (v5456 ^ v5434)
  t136 = (v5463 * v5423)
  t137 = (v5419 ^ v5470)
  t138 = (v5481 ^ v5474)
  t139 = (v5492 ^ v5490)
  t140 = (v5494 * v5490)
  t141 = (v5505 >> 0x3c)
  t142 = (v5514 >> 0x20)
  t143 = (v5516 >> (zext<64>(extract<7:0>(v5507)) & 0x3f))
  t144 = (v5523 ^ v5501)
  t145 = (v5530 * v5490)
  t146 = (v5537 ^ v5470)
  t147 = (v5550 ^ v5548)
  t148 = (v5552 * v5548)
  t149 = (v5563 >> 0x3c)
  t150 = (v5572 >> 0x20)
  t151 = (v5574 >> (zext<64>(extract<7:0>(v5565)) & 0x3f))
  t152 = (v5588 ^ v5541)
  t153 = (v5590 | v5483)
  t154 = (v5581 ^ v5559)
  t155 = (v5604 * v5548)
  t156 = (v5611 ^ v5470)
  t157 = (v5622 ^ v5615)
  t158 = (v5642 - v5404)
  t159 = (v5624 | v5597)
  t160 = concat(0x0, ((v5681 == 1) ? 0x1 : 0x0))
  t161 = (v5689 ^ v5687)
  t162 = (v5691 * v5687)
  t163 = (v5702 >> 0x3c)
  t164 = (v5711 >> 0x20)
  t165 = (v5713 >> (zext<64>(extract<7:0>(v5704)) & 0x3f))
  t166 = (v5720 ^ v5698)
  t167 = (v5747 * v5687)
  t168 = (v5754 ^ v5470)
  t169 = (v5776 - v5404)
  t170 = (v5798 ^ v5794)
  t171 = (v5800 * v5794)
  t172 = (v5811 >> 0x3c)
  t173 = (v5820 >> 0x20)
  t174 = (v5822 >> (zext<64>(extract<7:0>(v5813)) & 0x3f))
  t175 = (v5836 + v5786)
  t176 = (v5829 ^ v5807)
  t177 = (v5846 * v5794)
  t178 = (v5859 ^ v5857)
  t179 = (v5861 * v5857)
  t180 = (v5872 >> 0x3c)
  t181 = (v5881 >> 0x20)
  t182 = (v5883 >> (zext<64>(extract<7:0>(v5874)) & 0x3f))
  t183 = (v5890 ^ v5868)
  t184 = (v5897 * v5857)
  t185 = (v5904 ^ v5853)
  t186 = (v5915 ^ v5908)
  t187 = (v5926 ^ v5924)
  t188 = (v5928 * v5924)
  t189 = (v5939 >> 0x3c)
  t190 = (v5948 >> 0x20)
  t191 = (v5950 >> (zext<64>(extract<7:0>(v5941)) & 0x3f))
  t192 = (v5957 ^ v5935)
  t193 = (v5964 * v5924)
  t194 = (v5971 ^ v5853)
  t195 = (v5982 ^ v5975)
  t196 = (v6016 - v6008)
  t197 = (v5984 | v5917)
  t198 = concat(0x9c45f6, ((v6048 == 1) ? 0x1 : 0x0))
  t199 = (v6054 ^ v6052)
  t200 = (v6056 * v6052)
  t201 = (v6067 >> 0x3c)
  t202 = (v6076 >> 0x20)
  t203 = (v6078 >> (zext<64>(extract<7:0>(v6069)) & 0x3f))
  t204 = (v6085 ^ v6063)
  t205 = (v6099 * v6052)
  t206 = (v6106 ^ v5853)
  t207 = concat(0x0, ((v6132 == 1) ? 0x1 : 0x0))
  t208 = (v6140 ^ v6138)
  t209 = (v6142 * v6138)
  t210 = (v6153 >> 0x3c)
  t211 = (v6162 >> 0x20)
  t212 = (v6164 >> (zext<64>(extract<7:0>(v6155)) & 0x3f))
  t213 = (v6171 ^ v6149)
  t214 = (v6187 * v6138)
  t215 = (v6194 ^ v5853)
  t216 = (v6198 - v5404)
  t217 = (v6237 + v6229)
  t218 = (v6008 + v2792)
  t219 = (v6263 + v6255)
  t220 = (v6316 - v4900)
  t221 = zext<?>(v6339)
  t222 = (v6340 | v6347)
  t223 = (v6354 * v6318)
  t224 = (v6400 >> 0x1c)
  t225 = (v6402 - v4900)
  t226 = (v6409 - v6372)
  t227 = (v6372 + v4900)
  t228 = (v6479 | v6337)
  t229 = (v6481 | v6347)
  t230 = (v6495 * v6488)
  t231 = (v6501 - v6497)
  t232 = (v6497 + v6460)
  t233 = (v6542 - v4900)
  t234 = zext<?>(v6575)
  t235 = zext<?>(v6580)
  t236 = zext<?>(v6588)
  t237 = zext<?>(v6593)
  t238 = (v6602 * v6488)
  t239 = zext<?>(v6619)
  t240 = zext<?>(v6624)
  t241 = zext<?>(v6632)
  t242 = zext<?>(v6640)
  t243 = (v6650 >> 0x1d)
  t244 = (v6659 >> 0x1d)
  t245 = zext<?>(v6668)
  t246 = zext<?>(v6671)
  t247 = zext<?>(v6679)
  t248 = zext<?>(v6682)
  t249 = concat(0x0, (((~(v6699) & ~(v6703)) == 1) ? 0x1 : 0x0))
  t250 = concat(0x0, (((~(v6716) & ~(v6720)) == 1) ? 0x1 : 0x0))
  t251 = zext<?>(v6724)
  t252 = zext<?>(v6735)
  t253 = zext<?>(v6743)
  t254 = zext<?>(v6752)
  t255 = zext<?>(v6761)
  t256 = (v6753 << 0x1d)
  t257 = (v6641 | v6769)
  t258 = (v5796 >> 0x3a)
  t259 = (v6578 >> 0x3a)
  t260 = zext<?>(v6797)
  t261 = concat(extract<63:8>(v6798), (extract<7:0>(v6783) | extract<7:0>(v6790)))
  t262 = concat(extract<63:8>(v6769), (((~(v6809) & ~(v6813)) == 1) ? 0x1 : 0x0))
  t263 = zext<?>(v6817)
  t264 = concat(extract<63:8>(v6818), ((v6831 == 1) ? 0x1 : 0x0))
  t265 = concat(0x0, ((((~(v6699) & ~(v6703)) == 1) ? 0x1 : 0x0) & ((v6831 == 1) ? 0x1 : 0x0)))
  t266 = concat(0x0, (((((~(v6699) & ~(v6703)) == 1) ? 0x1 : 0x0) & ((v6831 == 1) ? 0x1 : 0x0)) | (((~(v6809) & ~(v6813)) == 1) ? 0x1 : 0x0)))
  t267 = concat(extract<63:8>(v6896), (((~(v6851) & ~(v6855)) == 1) ? 0x1 : 0x0))
  t268 = zext<?>(v6911)
  t269 = zext<?>(v6920)
  t270 = concat(extract<63:8>(v6921), ((v6934 == 1) ? 0x1 : 0x0))
  t271 = concat(extract<63:8>(v6783), (extract<7:0>(v6783) + extract<7:0>(v6790)))
  t272 = concat(extract<63:8>(v6783), ((extract<7:0>(v6783) + extract<7:0>(v6790)) + (((((~(v6699) & ~(v6703)) == 1) ? 0x1 : 0x0) & ((v6831 == 1) ? 0x1 : 0x0)) | (((~(v6809) & ~(v6813)) == 1) ? 0x1 : 0x0))))
  t273 = concat(0x0, ((((~(v6716) & ~(v6720)) == 1) ? 0x1 : 0x0) & ((v6934 == 1) ? 0x1 : 0x0)))
  t274 = concat(0x0, (((((~(v6716) & ~(v6720)) == 1) ? 0x1 : 0x0) & ((v6934 == 1) ? 0x1 : 0x0)) | (((~(v6851) & ~(v6855)) == 1) ? 0x1 : 0x0)))
  t275 = concat(0x0, ((((((~(v6716) & ~(v6720)) == 1) ? 0x1 : 0x0) & ((v6934 == 1) ? 0x1 : 0x0)) | (((~(v6851) & ~(v6855)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6783) | extract<7:0>(v6790))))
  t276 = concat(extract<63:8>(v6783), (((extract<7:0>(v6783) + extract<7:0>(v6790)) + (((((~(v6699) & ~(v6703)) == 1) ? 0x1 : 0x0) & ((v6831 == 1) ? 0x1 : 0x0)) | (((~(v6809) & ~(v6813)) == 1) ? 0x1 : 0x0))) - ((((((~(v6716) & ~(v6720)) == 1) ? 0x1 : 0x0) & ((v6934 == 1) ? 0x1 : 0x0)) | (((~(v6851) & ~(v6855)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6783) | extract<7:0>(v6790)))))
  t277 = (v6776 & v6984)
  t278 = (v6995 - v6993)
  t279 = (v6997 + v6986)
  t280 = zext<?>(v7014)
  t281 = (v7015 << 0x3a)
  t282 = (v7005 + v7017)
  t283 = (v7038 + v7040)
  t284 = (v7081 * v7083)
  t285 = (v7089 - v7085)
  t286 = (v7101 + v7085)
  t287 = (v7073 - v7105)
  t288 = (v7113 * v6347)
  t289 = (v7125 - v7105)
  t290 = (v7105 + v7071)
  t291 = (v7127 - v7071)
  t292 = (v7135 + v7121)
  t293 = (v7137 - v7121)
  t294 = (v6488 * v3139)
  t295 = (v7188 - v7184)
  t296 = (v7184 + v7040)
  t297 = (v7229 - v7231)
  t298 = (v7247 - v7231)
  t299 = (v7267 + v7265)
  t300 = (v7231 + v2792)
  t301 = (v7293 + v7285)
  t302 = (v7328 * v7083)
  t303 = (v7334 * v7083)
  t304 = (v7340 + v7336)
  t305 = (v7336 - v7350)
  t306 = (v7362 + v7354)
  t307 = (v7364 * v5243)
  t308 = (v7354 - v7372)
  t309 = (v7384 + v7376)
  t310 = (v7406 + v7398)
  t311 = (v7428 + v7420)
  t312 = (v7450 + v7442)
  t313 = (v7330 + v2981)
  t314 = (v7464 + v7350)
  t315 = (v7472 + v7372)
  t316 = (v7520 + v7512)
  t317 = (v7522 + v6859)
  t318 = extract<63:56>(v2048)
  t319 = extract<55:48>(v2048)
  t320 = extract<47:40>(v2048)
  t321 = extract<39:32>(v2048)
  t322 = extract<31:24>(v2048)
  t323 = extract<23:16>(v2048)
  t324 = extract<15:8>(v2048)
  t325 = extract<63:56>(v2050)
  t326 = extract<55:48>(v2050)
  t327 = extract<47:40>(v2050)
  t328 = extract<39:32>(v2050)
  t329 = extract<31:24>(v2050)
  t330 = extract<23:16>(v2050)
  t331 = extract<15:8>(v2050)
  t332 = extract<63:56>(v2054)
  t333 = extract<55:48>(v2054)
  t334 = extract<47:40>(v2054)
  t335 = extract<39:32>(v2054)
  t336 = extract<31:24>(v2054)
  t337 = extract<23:16>(v2054)
  t338 = extract<15:8>(v2054)
  t339 = extract<63:56>(v2058)
  t340 = extract<55:48>(v2058)
  t341 = extract<47:40>(v2058)
  t342 = extract<39:32>(v2058)
  t343 = extract<31:24>(v2058)
  t344 = extract<23:16>(v2058)
  t345 = extract<15:8>(v2058)
  t346 = extract<63:56>(v2056)
  t347 = extract<55:48>(v2056)
  t348 = extract<47:40>(v2056)
  t349 = extract<39:32>(v2056)
  t350 = extract<31:24>(v2056)
  t351 = extract<23:16>(v2056)
  t352 = extract<15:8>(v2056)
  t353 = extract<63:56>(v2051)
  t354 = extract<55:48>(v2051)
  t355 = extract<47:40>(v2051)
  t356 = extract<39:32>(v2051)
  t357 = extract<31:24>(v2051)
  t358 = extract<23:16>(v2051)
  t359 = extract<15:8>(v2051)
  t360 = extract<63:56>(v2053)
  t361 = extract<55:48>(v2053)
  t362 = extract<47:40>(v2053)
  t363 = extract<39:32>(v2053)
  t364 = extract<31:24>(v2053)
  t365 = extract<23:16>(v2053)
  t366 = extract<15:8>(v2053)
  t367 = extract<63:56>(v2055)
  t368 = extract<55:48>(v2055)
  t369 = extract<47:40>(v2055)
  t370 = extract<39:32>(v2055)
  t371 = extract<31:24>(v2055)
  t372 = extract<23:16>(v2055)
  t373 = extract<15:8>(v2055)
  t374 = extract<63:56>(v2057)
  t375 = extract<55:48>(v2057)
  t376 = extract<47:40>(v2057)
  t377 = extract<39:32>(v2057)
  t378 = extract<31:24>(v2057)
  t379 = extract<23:16>(v2057)
  t380 = extract<15:8>(v2057)
  t381 = extract<63:56>(v2403)
  t382 = extract<55:48>(v2403)
  t383 = extract<47:40>(v2403)
  t384 = extract<39:32>(v2403)
  t385 = extract<31:24>(v2403)
  t386 = extract<23:16>(v2403)
  t387 = extract<15:8>(v2403)
  t388 = extract<63:56>(v2059)
  t389 = extract<55:48>(v2059)
  t390 = extract<47:40>(v2059)
  t391 = extract<39:32>(v2059)
  t392 = extract<31:24>(v2059)
  t393 = extract<23:16>(v2059)
  t394 = extract<15:8>(v2059)
  t395 = extract<63:56>(v2049)
  t396 = extract<55:48>(v2049)
  t397 = extract<47:40>(v2049)
  t398 = extract<39:32>(v2049)
  t399 = extract<31:24>(v2049)
  t400 = extract<23:16>(v2049)
  t401 = extract<15:8>(v2049)
  t402 = extract<63:56>(v2805)
  t403 = extract<55:48>(v2805)
  t404 = extract<47:40>(v2805)
  t405 = extract<39:32>(v2805)
  t406 = extract<31:24>(v2805)
  t407 = extract<23:16>(v2805)
  t408 = extract<15:8>(v2805)
  t409 = extract<63:56>(v2924)
  t410 = extract<55:48>(v2924)
  t411 = extract<47:40>(v2924)
  t412 = extract<39:32>(v2924)
  t413 = extract<31:24>(v2924)
  t414 = extract<23:16>(v2924)
  t415 = extract<15:8>(v2924)
  t416 = extract<63:56>(v2968)
  t417 = extract<55:48>(v2968)
  t418 = extract<47:40>(v2968)
  t419 = extract<39:32>(v2968)
  t420 = extract<31:24>(v2968)
  t421 = extract<23:16>(v2968)
  t422 = extract<15:8>(v2968)
  t423 = extract<63:56>(v3007)
  t424 = extract<55:48>(v3007)
  t425 = extract<47:40>(v3007)
  t426 = extract<39:32>(v3007)
  t427 = extract<31:24>(v3007)
  t428 = extract<23:16>(v3007)
  t429 = extract<15:8>(v3007)
  t430 = extract<63:56>(v3082)
  t431 = extract<55:48>(v3082)
  t432 = extract<47:40>(v3082)
  t433 = extract<39:32>(v3082)
  t434 = extract<31:24>(v3082)
  t435 = extract<23:16>(v3082)
  t436 = extract<15:8>(v3082)
  t437 = extract<63:56>(v3101)
  t438 = extract<55:48>(v3101)
  t439 = extract<47:40>(v3101)
  t440 = extract<39:32>(v3101)
  t441 = extract<31:24>(v3101)
  t442 = extract<23:16>(v3101)
  t443 = extract<15:8>(v3101)
  t444 = extract<63:56>(v3120)
  t445 = extract<55:48>(v3120)
  t446 = extract<47:40>(v3120)
  t447 = extract<39:32>(v3120)
  t448 = extract<31:24>(v3120)
  t449 = extract<23:16>(v3120)
  t450 = extract<15:8>(v3120)
  t451 = extract<63:56>(v3139)
  t452 = extract<55:48>(v3139)
  t453 = extract<47:40>(v3139)
  t454 = extract<39:32>(v3139)
  t455 = extract<31:24>(v3139)
  t456 = extract<23:16>(v3139)
  t457 = extract<15:8>(v3139)
  t458 = extract<31:0>(v3218)
  t459 = (v3222 & 0x1fffffff)
  t460 = extract<31:0>((0x78 + v3218))
  t461 = (v3233 & 0x1fffffff)
  t462 = extract<63:56>(v3218)
  t463 = extract<55:48>(v3218)
  t464 = extract<47:40>(v3218)
  t465 = extract<39:32>(v3218)
  t466 = extract<31:24>(v3218)
  t467 = extract<23:16>(v3218)
  t468 = extract<15:8>(v3218)
  t469 = extract<31:0>(v3259)
  t470 = (v3266 & 0x1fffffff)
  t471 = (v3236 - v3225)
  t472 = (extract<31:0>(v3259) + zext<?>(v3279))
  t473 = (v3285 & 0x1fffffff)
  t474 = (v3310 - v3269)
  t475 = (extract<7:0>(v3320) + zext<?>(v3329))
  t476 = zext<?>(v3343)
  t477 = extract<63:56>(v4377)
  t478 = extract<55:48>(v4377)
  t479 = extract<47:40>(v4377)
  t480 = extract<39:32>(v4377)
  t481 = extract<31:24>(v4377)
  t482 = extract<23:16>(v4377)
  t483 = extract<15:8>(v4377)
  t484 = extract<63:56>(v4392)
  t485 = extract<55:48>(v4392)
  t486 = extract<47:40>(v4392)
  t487 = extract<39:32>(v4392)
  t488 = extract<31:24>(v4392)
  t489 = extract<23:16>(v4392)
  t490 = extract<15:8>(v4392)
  t491 = extract<63:56>(v4446)
  t492 = extract<55:48>(v4446)
  t493 = extract<47:40>(v4446)
  t494 = extract<39:32>(v4446)
  t495 = extract<31:24>(v4446)
  t496 = extract<23:16>(v4446)
  t497 = extract<15:8>(v4446)
  t498 = (v4870 - v4877)
  t499 = (extract<31:0>(v4896) & extract<31:0>(v4813))
  t500 = extract<63:56>(v4941)
  t501 = extract<55:48>(v4941)
  t502 = extract<47:40>(v4941)
  t503 = extract<39:32>(v4941)
  t504 = extract<31:24>(v4940)
  t505 = extract<23:16>(v4940)
  t506 = extract<15:8>(v4940)
  t507 = (extract<31:0>(v5240) & 0x1)
  t508 = extract<63:56>(v5243)
  t509 = extract<55:48>(v5243)
  t510 = extract<47:40>(v5243)
  t511 = extract<39:32>(v5243)
  t512 = extract<31:24>(v5242)
  t513 = extract<23:16>(v5242)
  t514 = extract<15:8>(v5242)
  t515 = extract<63:56>(v5314)
  t516 = extract<55:48>(v5314)
  t517 = extract<47:40>(v5314)
  t518 = extract<39:32>(v5314)
  t519 = extract<31:24>(v5314)
  t520 = extract<23:16>(v5314)
  t521 = extract<15:8>(v5314)
  t522 = extract<63:56>(v5758)
  t523 = extract<55:48>(v5758)
  t524 = extract<47:40>(v5758)
  t525 = extract<39:32>(v5758)
  t526 = extract<31:24>(v5758)
  t527 = extract<23:16>(v5758)
  t528 = extract<15:8>(v5758)
  t529 = (v6110 - v6117)
  t530 = extract<63:56>(v6288)
  t531 = extract<55:48>(v6288)
  t532 = extract<47:40>(v6288)
  t533 = extract<39:32>(v6288)
  t534 = extract<31:24>(v6288)
  t535 = extract<23:16>(v6288)
  t536 = extract<15:8>(v6288)
  t537 = (0xf6 & v4940)
  t538 = extract<63:56>(v6347)
  t539 = extract<55:48>(v6347)
  t540 = extract<47:40>(v6347)
  t541 = extract<39:32>(v6347)
  t542 = extract<63:56>(v6523)
  t543 = extract<55:48>(v6523)
  t544 = extract<47:40>(v6523)
  t545 = extract<39:32>(v6523)
  t546 = extract<31:24>(v6523)
  t547 = extract<23:16>(v6523)
  t548 = extract<15:8>(v6523)
  t549 = extract<63:56>(v6556)
  t550 = extract<55:48>(v6556)
  t551 = extract<47:40>(v6556)
  t552 = extract<39:32>(v6556)
  t553 = extract<31:24>(v6556)
  t554 = extract<23:16>(v6556)
  t555 = extract<15:8>(v6556)
  t556 = extract<31:0>(v5796)
  t557 = (v6575 | extract<31:0>(v6578))
  t558 = extract<31:0>((v5796 + v6578))
  t559 = (v6588 - v6580)
  t560 = extract<63:56>(v6604)
  t561 = extract<55:48>(v6604)
  t562 = extract<47:40>(v6604)
  t563 = extract<39:32>(v6604)
  t564 = extract<31:24>(v6604)
  t565 = extract<23:16>(v6604)
  t566 = extract<15:8>(v6604)
  t567 = extract<31:0>(v6578)
  t568 = (v6619 & 0x1fffffff)
  t569 = (v6588 & 0x1fffffff)
  t570 = (v6593 & 0x1fffffff)
  t571 = extract<31:0>(v6661)
  t572 = (v6668 & 0x1fffffff)
  t573 = extract<31:0>((v6652 + v6661))
  t574 = (extract<31:0>(v6661) | extract<31:0>(v6652))
  t575 = (v6624 - v6632)
  t576 = (v6640 - v6632)
  t577 = (v6679 + extract<31:0>(v6705))
  t578 = (v6724 & 0x1fffffff)
  t579 = (v6724 - v6682)
  t580 = (v6743 - extract<31:0>(v6722))
  t581 = (0x1fffffff & v6752)
  t582 = extract<31:0>(v6783)
  t583 = (v6671 - v6735)
  t584 = (extract<31:0>(v6652) + extract<31:0>(v6705))
  t585 = (v6817 & 0x1fffffff)
  t586 = (v6761 - v6735)
  t587 = extract<63:56>(v6859)
  t588 = extract<55:48>(v6859)
  t589 = extract<47:40>(v6859)
  t590 = extract<39:32>(v6859)
  t591 = extract<31:24>(v6859)
  t592 = extract<23:16>(v6859)
  t593 = extract<15:8>(v6859)
  t594 = extract<63:56>(v6450)
  t595 = extract<55:48>(v6450)
  t596 = extract<47:40>(v6450)
  t597 = extract<39:32>(v6450)
  t598 = extract<31:24>(v6450)
  t599 = extract<23:16>(v6450)
  t600 = extract<15:8>(v6450)
  t601 = extract<63:56>(v6883)
  t602 = extract<55:48>(v6883)
  t603 = extract<47:40>(v6883)
  t604 = extract<39:32>(v6883)
  t605 = extract<31:24>(v6883)
  t606 = extract<23:16>(v6883)
  t607 = extract<15:8>(v6883)
  t608 = extract<63:56>(v6896)
  t609 = extract<55:48>(v6896)
  t610 = extract<47:40>(v6896)
  t611 = extract<39:32>(v6896)
  t612 = extract<31:24>(v6896)
  t613 = extract<23:16>(v6896)
  t614 = extract<15:8>(v6896)
  t615 = (v6682 + extract<31:0>(v6722))
  t616 = -(v6911)
  t617 = (v6920 & 0x1fffffff)
  t618 = (((extract<7:0>(v6783) + extract<7:0>(v6790)) + (((((~(v6699) & ~(v6703)) == 1) ? 0x1 : 0x0) & ((v6831 == 1) ? 0x1 : 0x0)) | (((~(v6809) & ~(v6813)) == 1) ? 0x1 : 0x0))) - ((((((~(v6716) & ~(v6720)) == 1) ? 0x1 : 0x0) & ((v6934 == 1) ? 0x1 : 0x0)) | (((~(v6851) & ~(v6855)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6783) | extract<7:0>(v6790))))
  t619 = zext<?>(v7013)
  t620 = extract<63:56>(v7050)
  t621 = extract<55:48>(v7050)
  t622 = extract<47:40>(v7050)
  t623 = extract<39:32>(v7050)
  t624 = extract<31:24>(v7050)
  t625 = extract<23:16>(v7050)
  t626 = extract<15:8>(v7050)
  t627 = extract<63:56>(v7165)
  t628 = extract<55:48>(v7165)
  t629 = extract<47:40>(v7165)
  t630 = extract<39:32>(v7165)
  t631 = extract<31:24>(v7165)
  t632 = extract<23:16>(v7165)
  t633 = extract<15:8>(v7165)
  t634 = extract<63:56>(v7210)
  t635 = extract<55:48>(v7210)
  t636 = extract<47:40>(v7210)
  t637 = extract<39:32>(v7210)
  t638 = extract<31:24>(v7210)
  t639 = extract<23:16>(v7210)
  t640 = extract<15:8>(v7210)
  t641 = extract<63:56>(v7309)
  t642 = extract<55:48>(v7309)
  t643 = extract<47:40>(v7309)
  t644 = extract<39:32>(v7309)
  t645 = extract<31:24>(v7309)
  t646 = extract<23:16>(v7309)
  t647 = extract<15:8>(v7309)
  t648 = extract<7:0>(v7598)
  t649 = (0x2 * extract<7:0>(v7598))
  t650 = (0x3 * extract<7:0>(v7598))
  t651 = (0x4 * extract<7:0>(v7598))
  t652 = (0x5 * extract<7:0>(v7598))
  t653 = (0x6 * extract<7:0>(v7598))
  t654 = (0x7 * extract<7:0>(v7598))
  t655 = (0x8 * extract<7:0>(v7598))
  t656 = (0x9 * extract<7:0>(v7598))
  t657 = (0xa * extract<7:0>(v7598))
  t658 = (0xb * extract<7:0>(v7598))
  t659 = (0xc * extract<7:0>(v7598))
  t660 = (0xd * extract<7:0>(v7598))
  t661 = (0xe * extract<7:0>(v7598))
  t662 = (0xf * extract<7:0>(v7598))
  t663 = (0x10 * extract<7:0>(v7598))
  t664 = (0x11 * extract<7:0>(v7598))
  t665 = (0x12 * extract<7:0>(v7598))
  t666 = (0x13 * extract<7:0>(v7598))
  t667 = (0x14 * extract<7:0>(v7598))
  t668 = (0x15 * extract<7:0>(v7598))
  t669 = (0x16 * extract<7:0>(v7598))
  t670 = (0x17 * extract<7:0>(v7598))
  t671 = (0x18 * extract<7:0>(v7598))
  t672 = (0x19 * extract<7:0>(v7598))
  t673 = (0x1a * extract<7:0>(v7598))
  t674 = (0x1b * extract<7:0>(v7598))
  t675 = (0x1c * extract<7:0>(v7598))
  t676 = (0x1d * extract<7:0>(v7598))
  t677 = (0x1e * extract<7:0>(v7598))
  t678 = (0x1f * extract<7:0>(v7598))
  t679 = (0x20 * extract<7:0>(v7598))
  t680 = (0x21 * extract<7:0>(v7598))
  t681 = (0x22 * extract<7:0>(v7598))
  t682 = (0x23 * extract<7:0>(v7598))
  t683 = (0x24 * extract<7:0>(v7598))
  t684 = (0x25 * extract<7:0>(v7598))
  t685 = (0x26 * extract<7:0>(v7598))
  t686 = (0x27 * extract<7:0>(v7598))
  t687 = (0x28 * extract<7:0>(v7598))
  t688 = (0x29 * extract<7:0>(v7598))
  t689 = (0x2a * extract<7:0>(v7598))
  t690 = (0x2b * extract<7:0>(v7598))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410a0aff: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f1b85f: mov rbp, rsp
    rbp = v2770;

    // 0x141f1b869: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141f1b874: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141f1b886: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141f1b88e: mov r8, r12
    r8 = v2673;

    // 0x141f1b891: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x141f1b8ca: mov r9, rdi
    r9 = v2877;

    // 0x141f1b8d8: mov rdx, r15
    rdx = v2892;

    // 0x141f1b8de: mov rsi, rdx
    rsi = v2896;

    // 0x141f1b8f1: mov rsi, qword ptr [r8 + 0x50]
    rsi = v2054;

    // 0x141f1b8fc: imul rdi, r9
    rdi = v2916;

    // 0x141f1b90d: mov rsi, qword ptr [r8 + 0x88]
    rsi = v2058;

    // 0x141f1b91b: mov r9, qword ptr [r8 + 0xc0]
    r9 = v2390;

    // 0x141f1b929: mov rsi, qword ptr [r8 + 0xf0]
    rsi = v2406;

    // 0x141f1b934: mov rbx, qword ptr [r8 + 0x158]
    rbx = v2059;

    // 0x141f1b93f: mov r11, qword ptr [r8 + 0x30]
    r11 = v2050;

    // 0x141f1b943: mov r13, qword ptr [r8 + 0x150]
    r13 = v2403;

    // 0x141f1b94a: mov r10, qword ptr [r8 + 0xe8]
    r10 = v2051;

    // 0x141f1b951: mov rdi, qword ptr [r8 + 0x170]
    rdi = v2049;

    // 0x141f1b98e: add r11, rcx
    r11 = t1;

    // 0x141f1b995: add r13, rcx
    r13 = t2;

    // 0x141f1b99f: add r10, rcx
    r10 = t3;

    // 0x141f1b9a6: add rdi, rcx
    rdi = t4;

    // 0x141f1b9d1: mov rsi, rax
    rsi = v2831;

    // 0x141f1b9eb: mov rdi, qword ptr [rcx + r15]
    rdi = v3007;

    // 0x141f1b9f5: mov ecx, edi
    rcx = t5;

    // 0x141f1b9f7: and ecx, r11d
    rcx = t6;

    // 0x141f1b9fa: lea ebx, [rdi + 0x78]
    rbx = t7;

    // 0x141f1b9fd: and ebx, r11d
    rbx = t8;

    // 0x141f1ba00: mov rsi, rdi
    rsi = v3218;

    // 0x141f1ba03: mov r8, rdi
    r8 = v3218;

    // 0x141f1ba0d: shr rsi, 0x1d
    rsi = t9;

    // 0x141f1ba11: mov edi, esi
    rdi = t10;

    // 0x141f1ba13: and edi, r11d
    rdi = t11;

    // 0x141f1ba18: adc esi, 0
    rsi = t12;

    // 0x141f1ba1b: mov ecx, esi
    rcx = t12;

    // 0x141f1ba1d: shl rsi, 0x1d
    rsi = t13;

    // 0x141f1ba21: or rbx, rsi
    rbx = t14;

    // 0x141f1ba24: and ecx, r11d
    rcx = t15;

    // 0x141f1ba27: mov rsi, r8
    rsi = v3246;

    // 0x141f1ba2a: shr rsi, 0x3a
    rsi = t16;

    // 0x141f1ba30: adc sil, 0
    rsi = t17;

    // 0x141f1ba34: movzx ecx, sil
    rcx = t18;

    // 0x141f1ba38: shl rcx, 0x3a
    rcx = t19;

    // 0x141f1ba46: and rbx, rsi
    rbx = t20;

    // 0x141f1ba49: sub rbx, r15
    rbx = t21;

    // 0x141f1ba4c: add rbx, rcx
    rbx = t22;

    // 0x141f1ba5c: mov rsi, r9
    rsi = v2981;

    // 0x141f1ba8f: mov r8, rsi
    r8 = v3435;

    // 0x141f1bad4: imul r10, qword ptr [rbp - 0x10]
    r10 = v3473;

    // 0x141f1bb2c: sub rdx, rcx
    rdx = v3624;

    // 0x141f1bb3f: add r10, rcx
    r10 = v3650;

    // 0x141f1bb46: add r10, rsi
    r10 = v3658;

    // 0x141f1bb49: mov r15, qword ptr [rbp - 0x80]
    r15 = v2994;

    // 0x141f1bb4d: mov rdi, r15
    rdi = v3678;

    // 0x141f1bb5e: mov rax, rdi
    rax = v3682;

    // 0x141f1bb64: mov r11, rax
    r11 = v3693;

    // 0x141f1bb79: mov rax, r15
    rax = v3678;

    // 0x141f1bb97: add rax, r11
    rax = v3698;

    // 0x141f1bba6: mov r9, rax
    r9 = v3755;

    // 0x141f1bbac: add r9, r9
    r9 = v3775;

    // 0x141f1bbaf: lea rcx, [rax + rsi]
    rcx = v3771;

    // 0x141f1bbb3: mov rdi, rcx
    rdi = v3790;

    // 0x141f1bbb6: sub rcx, r9
    rcx = v3790;

    // 0x141f1bbbc: mov r12, rax
    r12 = v3755;

    // 0x141f1bc06: mov r11, r15
    r11 = v3678;

    // 0x141f1bc09: mov rsi, r15
    rsi = v3678;

    // 0x141f1bc0f: mov rcx, r15
    rcx = v3678;

    // 0x141f1bc20: mov rax, rdi
    rax = v3954;

    // 0x141f1bc2e: mov r15, r9
    r15 = v3967;

    // 0x141f1bc3c: add r15, r14
    r15 = v3980;

    // 0x141f1bc3f: mov r8, r15
    r8 = v3984;

    // 0x141f1bc42: add r15, rax
    r15 = v3960;

    // 0x141f1bc62: add rax, rax
    rax = v4020;

    // 0x141f1bc6f: add r15, r13
    r15 = v4035;

    // 0x141f1bc72: mov r13, r15
    r13 = v4037;

    // 0x141f1bc75: sub r15, rax
    r15 = v4037;

    // 0x141f1bcae: mov rcx, rdx
    rcx = v4011;

    // 0x141f1bd0c: mov r14, qword ptr [rbp - 0x10]
    r14 = v2877;

    // 0x141f1bd10: imul r15, r14
    r15 = v4283;

    // 0x141f1bd1e: mov r13, qword ptr [rbp - 0x18]
    r13 = v2835;

    // 0x141f1bd42: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3175;

    // 0x141f1bd4a: add rdx, r15
    rdx = v4353;

    // 0x141f1bd54: mov rax, qword ptr [rbx + rcx]
    rax = v3007;

    // 0x141f1bd5c: mov rax, qword ptr [rbp - 0x50]
    rax = v3485;

    // 0x141f1bd60: mov rax, qword ptr [rax + rcx]
    rax = v3007;

    // 0x141f1bd6b: mov rax, qword ptr [rbp - 0x20]
    rax = v3500;

    // 0x141f1bd6f: mov rsi, qword ptr [rax + rcx]
    rsi = v3007;

    // 0x141f1bd73: mov rbx, rcx
    rbx = v4375;

    // 0x141f1bd84: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2818;

    // 0x141f1bd88: mov rax, rdx
    rax = v4424;

    // 0x141f1bd9f: add rsi, qword ptr [rbp - 0x88]
    rsi = t23;

    // 0x141f1bdbb: mov r10, rdx
    r10 = v4495;

    // 0x141f1bdd2: mov r15, qword ptr [rbp - 0x38]
    r15 = v3007;

    // 0x141f1bdd6: mov rdx, r15
    rdx = v4523;

    // 0x141f1bdd9: xor rdx, rax
    rdx = t24;

    // 0x141f1bddc: imul rdx, rax
    rdx = t25;

    // 0x141f1bde0: mov rcx, rdx
    rcx = v4534;

    // 0x141f1bde3: shr rcx, 0x3c
    rcx = t26;

    // 0x141f1bde7: mov rsi, rdx
    rsi = v4534;

    // 0x141f1bdea: shr rsi, 0x20
    rsi = t27;

    // 0x141f1bdee: shr rsi, cl
    rsi = t28;

    // 0x141f1bdf5: imul rbx, rcx
    rbx = v4513;

    // 0x141f1bdf9: xor rsi, rdx
    rsi = t29;

    // 0x141f1bdfc: imul rsi, rax
    rsi = t30;

    // 0x141f1be0a: mov rdi, r15
    rdi = v4523;

    // 0x141f1be0d: xor rdi, rax
    rdi = t31;

    // 0x141f1be10: imul rdi, rax
    rdi = t32;

    // 0x141f1be14: mov rcx, rdi
    rcx = v4591;

    // 0x141f1be17: shr rcx, 0x3c
    rcx = t33;

    // 0x141f1be1b: mov rdx, rdi
    rdx = v4591;

    // 0x141f1be1e: shr rdx, 0x20
    rdx = t34;

    // 0x141f1be22: shr rdx, cl
    rdx = t35;

    // 0x141f1be25: xor rdx, rdi
    rdx = t36;

    // 0x141f1be28: imul rdx, rax
    rdx = t37;

    // 0x141f1be2c: xor rsi, rdx
    rsi = t38;

    // 0x141f1be39: mov r9, r15
    r9 = v4523;

    // 0x141f1be3c: xor r9, r8
    r9 = t39;

    // 0x141f1be3f: imul r9, r8
    r9 = t40;

    // 0x141f1be43: mov rcx, r9
    rcx = v4649;

    // 0x141f1be46: shr rcx, 0x3c
    rcx = t41;

    // 0x141f1be4a: mov rdi, r9
    rdi = v4649;

    // 0x141f1be4d: shr rdi, 0x20
    rdi = t42;

    // 0x141f1be51: shr rdi, cl
    rdi = t43;

    // 0x141f1be5e: add rax, rsi
    rax = t44;

    // 0x141f1be61: xor rdi, r9
    rdi = t45;

    // 0x141f1be64: imul rdi, r8
    rdi = t46;

    // 0x141f1be68: xor rdi, rdx
    rdi = t47;

    // 0x141f1be75: mov r8, r15
    r8 = v4523;

    // 0x141f1be78: xor r8, rsi
    r8 = t48;

    // 0x141f1be7b: imul r8, rsi
    r8 = t49;

    // 0x141f1be7f: mov rcx, r8
    rcx = v4717;

    // 0x141f1be82: shr rcx, 0x3c
    rcx = t50;

    // 0x141f1be86: mov r9, r8
    r9 = v4717;

    // 0x141f1be89: shr r9, 0x20
    r9 = t51;

    // 0x141f1be8d: shr r9, cl
    r9 = t52;

    // 0x141f1be9a: xor rcx, rdi
    rcx = t53;

    // 0x141f1be9d: xor r9, r8
    r9 = t54;

    // 0x141f1bea0: imul r9, rsi
    r9 = t55;

    // 0x141f1bea4: xor r9, rdx
    r9 = t56;

    // 0x141f1beb1: xor rdi, r9
    rdi = t57;

    // 0x141f1bec1: or rdi, rcx
    rdi = t58;

    // 0x141f1bec4: sete sil
    rsi = t59;

    // 0x141f1bed2: mov r9, r15
    r9 = v4523;

    // 0x141f1bed5: xor r9, rdi
    r9 = t60;

    // 0x141f1bed8: imul r9, rdi
    r9 = t61;

    // 0x141f1bedc: mov rcx, r9
    rcx = v4826;

    // 0x141f1bedf: mov r15, r9
    r15 = v4826;

    // 0x141f1bee2: shr rcx, 0x3c
    rcx = t62;

    // 0x141f1bee6: shr r9, 0x20
    r9 = t63;

    // 0x141f1beea: shr r9, cl
    r9 = t64;

    // 0x141f1bef1: xor r9, r15
    r9 = t65;

    // 0x141f1bef4: imul r9, rdi
    r9 = t66;

    // 0x141f1bef8: xor r9, rdx
    r9 = t67;

    // 0x141f1bf0a: sete dl
    rdx = t68;

    // 0x141f1bf0d: mov r9, rdx
    r9 = v4894;

    // 0x141f1bf1a: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2968;

    // 0x141f1bf21: mov r8, r12
    r8 = v4900;

    // 0x141f1bf24: xor r8, rdx
    r8 = t69;

    // 0x141f1bf27: imul r8, rdx
    r8 = t70;

    // 0x141f1bf2b: mov rcx, r8
    rcx = v4911;

    // 0x141f1bf2e: shr rcx, 0x3c
    rcx = t71;

    // 0x141f1bf32: mov rdi, r8
    rdi = v4911;

    // 0x141f1bf35: shr rdi, 0x20
    rdi = t72;

    // 0x141f1bf39: shr rdi, cl
    rdi = t73;

    // 0x141f1bf3c: and r9d, esi
    r9 = t74;

    // 0x141f1bf3f: mov rbx, r9
    rbx = v4941;

    // 0x141f1bf46: xor rdi, r8
    rdi = t75;

    // 0x141f1bf49: imul rdi, rdx
    rdi = t76;

    // 0x141f1bf57: mov r8, r12
    r8 = v4900;

    // 0x141f1bf5a: xor r8, rsi
    r8 = t77;

    // 0x141f1bf5d: imul r8, rsi
    r8 = t78;

    // 0x141f1bf61: mov rcx, r8
    rcx = v4983;

    // 0x141f1bf64: shr rcx, 0x3c
    rcx = t79;

    // 0x141f1bf68: mov rdx, r8
    rdx = v4983;

    // 0x141f1bf6b: shr rdx, 0x20
    rdx = t80;

    // 0x141f1bf6f: shr rdx, cl
    rdx = t81;

    // 0x141f1bf72: xor rdx, r8
    rdx = t82;

    // 0x141f1bf75: imul rdx, rsi
    rdx = t83;

    // 0x141f1bf79: xor rdi, rdx
    rdi = t84;

    // 0x141f1bf86: xor rsi, rdi
    rsi = t85;

    // 0x141f1bf93: mov r9, r12
    r9 = v4900;

    // 0x141f1bf96: xor r9, r8
    r9 = t86;

    // 0x141f1bf99: imul r9, r8
    r9 = t87;

    // 0x141f1bf9d: mov rcx, r9
    rcx = v5050;

    // 0x141f1bfa0: shr rcx, 0x3c
    rcx = t88;

    // 0x141f1bfa4: mov rdi, r9
    rdi = v5050;

    // 0x141f1bfa7: shr rdi, 0x20
    rdi = t89;

    // 0x141f1bfab: shr rdi, cl
    rdi = t90;

    // 0x141f1bfae: xor rdi, r9
    rdi = t91;

    // 0x141f1bfb1: imul rdi, r8
    rdi = t92;

    // 0x141f1bfb5: xor rdi, rdx
    rdi = t93;

    // 0x141f1bfc2: mov r9, r12
    r9 = v4900;

    // 0x141f1bfc5: xor r9, r8
    r9 = t94;

    // 0x141f1bfc8: imul r9, r8
    r9 = t95;

    // 0x141f1bfcc: mov rcx, r9
    rcx = v5108;

    // 0x141f1bfcf: shr rcx, 0x3c
    rcx = t96;

    // 0x141f1bfd3: mov r10, r9
    r10 = v5108;

    // 0x141f1bfd6: shr r10, 0x20
    r10 = t97;

    // 0x141f1bfda: shr r10, cl
    r10 = t98;

    // 0x141f1bfe7: xor rcx, rdi
    rcx = t99;

    // 0x141f1bfea: or rcx, rsi
    rcx = t100;

    // 0x141f1bfed: xor r10, r9
    r10 = t101;

    // 0x141f1bff0: imul r10, r8
    r10 = t102;

    // 0x141f1bff4: xor r10, rdx
    r10 = t103;

    // 0x141f1c001: xor rdi, r10
    rdi = t104;

    // 0x141f1c004: imul rax, rbx
    rax = t105;

    // 0x141f1c025: sub rsi, rax
    rsi = t106;

    // 0x141f1c028: imul rsi, r9
    rsi = v5219;

    // 0x141f1c02c: or rdi, rcx
    rdi = t107;

    // 0x141f1c034: sete cl
    rcx = t108;

    // 0x141f1c037: and ecx, r14d
    rcx = t109;

    // 0x141f1c03a: mov r9, rcx
    r9 = v5243;

    // 0x141f1c04b: mov r8, r12
    r8 = v4900;

    // 0x141f1c04e: xor r8, rdi
    r8 = t110;

    // 0x141f1c051: imul r8, rdi
    r8 = t111;

    // 0x141f1c055: mov rcx, r8
    rcx = v5274;

    // 0x141f1c058: shr rcx, 0x3c
    rcx = t112;

    // 0x141f1c05c: mov r10, r8
    r10 = v5274;

    // 0x141f1c05f: shr r10, 0x20
    r10 = t113;

    // 0x141f1c063: shr r10, cl
    r10 = t114;

    // 0x141f1c066: xor r10, r8
    r10 = t115;

    // 0x141f1c069: imul r10, rdi
    r10 = t116;

    // 0x141f1c06d: xor r10, rdx
    r10 = t117;

    // 0x141f1c077: add rsi, rax
    rsi = t118;

    // 0x141f1c07a: mov rax, r10
    rax = v5314;

    // 0x141f1c07d: sub rax, rsi
    rax = t119;

    // 0x141f1c08a: add r11, rax
    r11 = t120;

    // 0x141f1c08d: imul r11, r9
    r11 = t121;

    // 0x141f1c09b: mov rdx, r12
    rdx = v4900;

    // 0x141f1c09e: xor rdx, rax
    rdx = t122;

    // 0x141f1c0a1: imul rdx, rax
    rdx = t123;

    // 0x141f1c0a5: mov rcx, rdx
    rcx = v5375;

    // 0x141f1c0a8: shr rcx, 0x3c
    rcx = t124;

    // 0x141f1c0ac: mov rdi, rdx
    rdi = v5375;

    // 0x141f1c0af: shr rdi, 0x20
    rdi = t125;

    // 0x141f1c0b3: shr rdi, cl
    rdi = t126;

    // 0x141f1c0b6: add r11, rsi
    r11 = t127;

    // 0x141f1c0b9: xor rdi, rdx
    rdi = t128;

    // 0x141f1c0bc: imul rdi, rax
    rdi = t129;

    // 0x141f1c0ca: mov rsi, r12
    rsi = v4900;

    // 0x141f1c0cd: xor rsi, rdx
    rsi = t130;

    // 0x141f1c0d0: imul rsi, rdx
    rsi = t131;

    // 0x141f1c0d4: mov rcx, rsi
    rcx = v5434;

    // 0x141f1c0d7: shr rcx, 0x3c
    rcx = t132;

    // 0x141f1c0db: mov rax, rsi
    rax = v5434;

    // 0x141f1c0de: shr rax, 0x20
    rax = t133;

    // 0x141f1c0e2: shr rax, cl
    rax = t134;

    // 0x141f1c0e5: xor rax, rsi
    rax = t135;

    // 0x141f1c0e8: imul rax, rdx
    rax = t136;

    // 0x141f1c0ec: xor rdi, rax
    rdi = t137;

    // 0x141f1c0f9: xor rdx, rdi
    rdx = t138;

    // 0x141f1c106: mov r9, r12
    r9 = v4900;

    // 0x141f1c109: xor r9, rdi
    r9 = t139;

    // 0x141f1c10c: imul r9, rdi
    r9 = t140;

    // 0x141f1c110: mov rcx, r9
    rcx = v5501;

    // 0x141f1c113: shr rcx, 0x3c
    rcx = t141;

    // 0x141f1c117: mov rsi, r9
    rsi = v5501;

    // 0x141f1c11a: shr rsi, 0x20
    rsi = t142;

    // 0x141f1c11e: shr rsi, cl
    rsi = t143;

    // 0x141f1c121: xor rsi, r9
    rsi = t144;

    // 0x141f1c124: imul rsi, rdi
    rsi = t145;

    // 0x141f1c128: xor rsi, rax
    rsi = t146;

    // 0x141f1c135: mov r9, r12
    r9 = v4900;

    // 0x141f1c138: xor r9, rdi
    r9 = t147;

    // 0x141f1c13b: imul r9, rdi
    r9 = t148;

    // 0x141f1c13f: mov rcx, r9
    rcx = v5559;

    // 0x141f1c142: shr rcx, 0x3c
    rcx = t149;

    // 0x141f1c146: mov r10, r9
    r10 = v5559;

    // 0x141f1c149: shr r10, 0x20
    r10 = t150;

    // 0x141f1c14d: shr r10, cl
    r10 = t151;

    // 0x141f1c15a: xor rcx, rsi
    rcx = t152;

    // 0x141f1c15d: or rcx, rdx
    rcx = t153;

    // 0x141f1c160: xor r10, r9
    r10 = t154;

    // 0x141f1c163: imul r10, rdi
    r10 = t155;

    // 0x141f1c167: xor r10, rax
    r10 = t156;

    // 0x141f1c174: xor rdx, r10
    rdx = t157;

    // 0x141f1c177: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3572;

    // 0x141f1c18a: sub rbx, r11
    rbx = t158;

    // 0x141f1c19b: or rdx, rcx
    rdx = t159;

    // 0x141f1c19e: sete sil
    rsi = t160;

    // 0x141f1c1a2: mov r8, rsi
    r8 = v5683;

    // 0x141f1c1af: mov rsi, r12
    rsi = v4900;

    // 0x141f1c1b2: xor rsi, rdx
    rsi = t161;

    // 0x141f1c1b5: imul rsi, rdx
    rsi = t162;

    // 0x141f1c1b9: mov rcx, rsi
    rcx = v5698;

    // 0x141f1c1bc: shr rcx, 0x3c
    rcx = t163;

    // 0x141f1c1c0: mov r9, rsi
    r9 = v5698;

    // 0x141f1c1c3: shr r9, 0x20
    r9 = t164;

    // 0x141f1c1c7: shr r9, cl
    r9 = t165;

    // 0x141f1c1cd: mov r10, r8
    r10 = v5727;

    // 0x141f1c1d4: xor r9, rsi
    r9 = t166;

    // 0x141f1c1d7: imul r9, rdx
    r9 = t167;

    // 0x141f1c1db: xor r9, rax
    r9 = t168;

    // 0x141f1c1e5: mov rdx, r9
    rdx = v5758;

    // 0x141f1c1e8: sub rdx, r11
    rdx = t169;

    // 0x141f1c1eb: sub rdx, rbx
    rdx = v5778;

    // 0x141f1c1f8: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4392;

    // 0x141f1c1ff: mov r9, r14
    r9 = v5796;

    // 0x141f1c202: xor r9, rsi
    r9 = t170;

    // 0x141f1c205: imul r9, rsi
    r9 = t171;

    // 0x141f1c209: mov rcx, r9
    rcx = v5807;

    // 0x141f1c20c: shr rcx, 0x3c
    rcx = t172;

    // 0x141f1c210: mov rdi, r9
    rdi = v5807;

    // 0x141f1c213: shr rdi, 0x20
    rdi = t173;

    // 0x141f1c217: shr rdi, cl
    rdi = t174;

    // 0x141f1c224: add r8, rdx
    r8 = t175;

    // 0x141f1c227: xor rdi, r9
    rdi = t176;

    // 0x141f1c22a: imul rdi, rsi
    rdi = t177;

    // 0x141f1c238: mov rsi, r14
    rsi = v5796;

    // 0x141f1c23b: xor rsi, rdx
    rsi = t178;

    // 0x141f1c23e: imul rsi, rdx
    rsi = t179;

    // 0x141f1c242: mov rcx, rsi
    rcx = v5868;

    // 0x141f1c245: shr rcx, 0x3c
    rcx = t180;

    // 0x141f1c249: mov r15, rsi
    r15 = v5868;

    // 0x141f1c24c: shr r15, 0x20
    r15 = t181;

    // 0x141f1c250: shr r15, cl
    r15 = t182;

    // 0x141f1c253: xor r15, rsi
    r15 = t183;

    // 0x141f1c256: imul r15, rdx
    r15 = t184;

    // 0x141f1c25a: xor r15, rdi
    r15 = t185;

    // 0x141f1c267: xor r9, r15
    r9 = t186;

    // 0x141f1c274: mov rsi, r14
    rsi = v5796;

    // 0x141f1c277: xor rsi, rdx
    rsi = t187;

    // 0x141f1c27a: imul rsi, rdx
    rsi = t188;

    // 0x141f1c27e: mov rcx, rsi
    rcx = v5935;

    // 0x141f1c281: shr rcx, 0x3c
    rcx = t189;

    // 0x141f1c285: mov r15, rsi
    r15 = v5935;

    // 0x141f1c288: shr r15, 0x20
    r15 = t190;

    // 0x141f1c28c: shr r15, cl
    r15 = t191;

    // 0x141f1c28f: xor r15, rsi
    r15 = t192;

    // 0x141f1c292: imul r15, rdx
    r15 = t193;

    // 0x141f1c296: xor r15, rdi
    r15 = t194;

    // 0x141f1c2a3: xor rcx, r15
    rcx = t195;

    // 0x141f1c2ad: mov r10, qword ptr [rbp - 0x40]
    r10 = v3175;

    // 0x141f1c2b8: add rdx, r11
    rdx = v5404;

    // 0x141f1c2c5: sub rsi, rdx
    rsi = t196;

    // 0x141f1c2d4: or rcx, r9
    rcx = t197;

    // 0x141f1c2d7: sete r15b
    r15 = t198;

    // 0x141f1c2e5: mov rax, r14
    rax = v5796;

    // 0x141f1c2e8: xor rax, r9
    rax = t199;

    // 0x141f1c2eb: imul rax, r9
    rax = t200;

    // 0x141f1c2ef: mov rcx, rax
    rcx = v6063;

    // 0x141f1c2f2: shr rcx, 0x3c
    rcx = t201;

    // 0x141f1c2f6: mov r13, rax
    r13 = v6063;

    // 0x141f1c2f9: shr r13, 0x20
    r13 = t202;

    // 0x141f1c2fd: shr r13, cl
    r13 = t203;

    // 0x141f1c303: xor r13, rax
    r13 = t204;

    // 0x141f1c306: imul r13, r9
    r13 = t205;

    // 0x141f1c30a: xor r13, rdi
    r13 = t206;

    // 0x141f1c31c: sete cl
    rcx = t207;

    // 0x141f1c31f: mov r10, rcx
    r10 = v6134;

    // 0x141f1c32c: mov r9, r14
    r9 = v5796;

    // 0x141f1c32f: xor r9, rax
    r9 = t208;

    // 0x141f1c332: imul r9, rax
    r9 = t209;

    // 0x141f1c336: mov rcx, r9
    rcx = v6149;

    // 0x141f1c339: shr rcx, 0x3c
    rcx = t210;

    // 0x141f1c33d: mov r13, r9
    r13 = v6149;

    // 0x141f1c340: shr r13, 0x20
    r13 = t211;

    // 0x141f1c344: shr r13, cl
    r13 = t212;

    // 0x141f1c34e: xor r13, r9
    r13 = t213;

    // 0x141f1c351: imul r13, rax
    r13 = t214;

    // 0x141f1c355: xor r13, rdi
    r13 = t215;

    // 0x141f1c358: sub r13, r11
    r13 = t216;

    // 0x141f1c35b: sub r13, rbx
    r13 = v6205;

    // 0x141f1c35e: sub r13, r8
    r13 = v6213;

    // 0x141f1c361: sub r13, rsi
    r13 = v6221;

    // 0x141f1c36e: add rax, r13
    rax = t217;

    // 0x141f1c371: add rdx, qword ptr [rbp - 0x98]
    rdx = t218;

    // 0x141f1c378: add rdx, rsi
    rdx = v6247;

    // 0x141f1c385: add rcx, rdx
    rcx = t219;

    // 0x141f1c390: add rcx, rax
    rcx = v6265;

    // 0x141f1c3a0: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2805;

    // 0x141f1c3a4: sub rcx, r12
    rcx = t220;

    // 0x141f1c3a7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5243;

    // 0x141f1c3ab: or rsi, qword ptr [rbp - 0x38]
    rsi = v6326;

    // 0x141f1c3b2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4941;

    // 0x141f1c3b6: and eax, edx
    rax = t221;

    // 0x141f1c3b8: or rsi, qword ptr [rbp - 0x20]
    rsi = v6328;

    // 0x141f1c3bc: or rax, rsi
    rax = t222;

    // 0x141f1c3c3: imul rax, rcx
    rax = t223;

    // 0x141f1c3c7: or r10, qword ptr [rbp - 0x30]
    r10 = v6026;

    // 0x141f1c3cb: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2835;

    // 0x141f1c3d5: mov rdi, r14
    rdi = v5796;

    // 0x141f1c3d8: shr rdi, cl
    rdi = t224;

    // 0x141f1c3db: sub rdi, r12
    rdi = t225;

    // 0x141f1c3de: sub rdi, rax
    rdi = t226;

    // 0x141f1c3e1: add rax, r12
    rax = t227;

    // 0x141f1c3e8: mov r8, r10
    r8 = v6376;

    // 0x141f1c3ef: add rdi, rax
    rdi = v6425;

    // 0x141f1c407: mov r10, qword ptr [rbp - 0x48]
    r10 = v5199;

    // 0x141f1c40b: or r10, rdx
    r10 = t228;

    // 0x141f1c40e: or r10, rsi
    r10 = t229;

    // 0x141f1c411: mov rax, qword ptr [rbp - 0x70]
    rax = v3082;

    // 0x141f1c415: imul rax, r10
    rax = t230;

    // 0x141f1c419: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3101;

    // 0x141f1c420: sub rdx, rax
    rdx = t231;

    // 0x141f1c427: add rax, r9
    rax = t232;

    // 0x141f1c42a: add rax, rdx
    rax = v6515;

    // 0x141f1c431: mov rax, qword ptr [rbp - 0x68]
    rax = v4377;

    // 0x141f1c435: sub rax, r12
    rax = t233;

    // 0x141f1c43c: add rax, r12
    rax = v4900;

    // 0x141f1c443: mov eax, r14d
    rax = t234;

    // 0x141f1c446: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2924;

    // 0x141f1c44d: or eax, r9d
    rax = t235;

    // 0x141f1c450: lea ecx, [r14 + r9]
    rcx = t236;

    // 0x141f1c454: mov edx, ecx
    rdx = t236;

    // 0x141f1c456: sub ecx, eax
    rcx = t237;

    // 0x141f1c458: mov rax, qword ptr [rbp - 0x78]
    rax = v3120;

    // 0x141f1c45c: imul rax, r10
    rax = t238;

    // 0x141f1c464: mov ebx, r9d
    rbx = t239;

    // 0x141f1c46c: and ebx, eax
    rbx = t240;

    // 0x141f1c46e: and edx, eax
    rdx = t241;

    // 0x141f1c470: and ecx, eax
    rcx = t242;

    // 0x141f1c478: mov r15, r14
    r15 = v5796;

    // 0x141f1c47b: shr r15, 0x1d
    r15 = t243;

    // 0x141f1c47f: mov rax, r9
    rax = v6578;

    // 0x141f1c482: shr rax, 0x1d
    rax = t244;

    // 0x141f1c486: mov r13d, eax
    r13 = t245;

    // 0x141f1c489: and r13d, r8d
    r13 = t246;

    // 0x141f1c48c: lea r11d, [r15 + rax]
    r11 = t247;

    // 0x141f1c490: or eax, r15d
    rax = t248;

    // 0x141f1c497: seta sil
    rsi = t249;

    // 0x141f1c4a0: seta r12b
    r12 = t250;

    // 0x141f1c4a4: add r11d, esi
    r11 = t251;

    // 0x141f1c4a7: mov edx, r11d
    rdx = t251;

    // 0x141f1c4aa: and edx, r8d
    rdx = t252;

    // 0x141f1c4ad: sub r11d, eax
    r11 = t253;

    // 0x141f1c4b0: sub r11d, r12d
    r11 = t254;

    // 0x141f1c4b3: and r8d, r11d
    r8 = t255;

    // 0x141f1c4b6: shl r11, 0x1d
    r11 = t256;

    // 0x141f1c4ba: or rcx, r11
    rcx = t257;

    // 0x141f1c4bd: shr r14, 0x3a
    r14 = t258;

    // 0x141f1c4c1: shr r9, 0x3a
    r9 = t259;

    // 0x141f1c4c5: mov ebx, r14d
    rbx = t260;

    // 0x141f1c4c8: or bl, r9b
    rbx = t261;

    // 0x141f1c4ce: seta r11b
    r11 = t262;

    // 0x141f1c4d2: add r15d, esi
    r15 = t263;

    // 0x141f1c4dc: sete r15b
    r15 = t264;

    // 0x141f1c4e0: and sil, r15b
    rsi = t265;

    // 0x141f1c4e3: or sil, r11b
    rsi = t266;

    // 0x141f1c4e9: mov r11, qword ptr [rbp - 0xf0]
    r11 = v2833;

    // 0x141f1c4f0: mov r15, qword ptr [rbp - 0xa0]
    r15 = v6288;

    // 0x141f1c4fe: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6523;

    // 0x141f1c506: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6556;

    // 0x141f1c511: seta dl
    rdx = t267;

    // 0x141f1c514: add eax, r12d
    rax = t268;

    // 0x141f1c517: neg eax
    rax = t269;

    // 0x141f1c51e: sete al
    rax = t270;

    // 0x141f1c521: add r14b, r9b
    r14 = t271;

    // 0x141f1c524: add r14b, sil
    r14 = t272;

    // 0x141f1c527: and r12b, al
    r12 = t273;

    // 0x141f1c52a: or r12b, dl
    r12 = t274;

    // 0x141f1c52d: add r12b, bl
    r12 = t275;

    // 0x141f1c530: sub r14b, r12b
    r14 = t276;

    // 0x141f1c53d: and rcx, rax
    rcx = t277;

    // 0x141f1c540: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6604;

    // 0x141f1c544: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3063;

    // 0x141f1c54b: sub rsi, rdx
    rsi = t278;

    // 0x141f1c54e: add rsi, rcx
    rsi = t279;

    // 0x141f1c551: movzx eax, r14b
    rax = t280;

    // 0x141f1c555: shl rax, 0x3a
    rax = t281;

    // 0x141f1c559: add rsi, rax
    rsi = t282;

    // 0x141f1c55c: mov r14, qword ptr [rbp - 0x58]
    r14 = v6376;

    // 0x141f1c564: mov rax, rdx
    rax = v6993;

    // 0x141f1c567: mov r9, qword ptr [rbp - 0x18]
    r9 = v6460;

    // 0x141f1c56b: add rax, r9
    rax = t283;

    // 0x141f1c56e: add rax, rsi
    rax = v7042;

    // 0x141f1c578: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2994;

    // 0x141f1c57c: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3918;

    // 0x141f1c586: mov rax, rcx
    rax = v7073;

    // 0x141f1c589: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4941;

    // 0x141f1c58d: imul rax, rbx
    rax = t284;

    // 0x141f1c591: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4283;

    // 0x141f1c598: sub rsi, rax
    rsi = t285;

    // 0x141f1c59b: mov r8, qword ptr [rbp - 0x48]
    r8 = v5199;

    // 0x141f1c59f: imul rsi, r8
    rsi = v7091;

    // 0x141f1c5a3: add rsi, rax
    rsi = t286;

    // 0x141f1c5a6: sub rcx, rsi
    rcx = t287;

    // 0x141f1c5a9: imul rcx, qword ptr [rbp - 0x60]
    rcx = t288;

    // 0x141f1c5ae: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3218;

    // 0x141f1c5b5: sub rdx, rsi
    rdx = t289;

    // 0x141f1c5b8: lea rax, [rsi + rdi]
    rax = t290;

    // 0x141f1c5bc: sub rdx, rdi
    rdx = t291;

    // 0x141f1c5bf: add rax, rcx
    rax = t292;

    // 0x141f1c5c2: sub rdx, rcx
    rdx = t293;

    // 0x141f1c5c9: add rdx, rax
    rdx = v7145;

    // 0x141f1c5d3: imul r10, qword ptr [rbp - 0x100]
    r10 = t294;

    // 0x141f1c5db: mov rax, qword ptr [rbp - 0x50]
    rax = v4446;

    // 0x141f1c5df: sub rax, r10
    rax = t295;

    // 0x141f1c5e6: add r10, r9
    r10 = t296;

    // 0x141f1c5e9: add r10, rax
    r10 = v7202;

    // 0x141f1c5fd: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5314;

    // 0x141f1c604: sub rax, rdx
    rax = t297;

    // 0x141f1c607: mov r9, qword ptr [rbp - 0x38]
    r9 = v5652;

    // 0x141f1c60f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5758;

    // 0x141f1c616: sub rcx, rdx
    rcx = t298;

    // 0x141f1c619: sub rcx, rax
    rcx = v7249;

    // 0x141f1c61c: mov rsi, rcx
    rsi = v7257;

    // 0x141f1c629: add rcx, rsi
    rcx = t299;

    // 0x141f1c62c: add rdx, qword ptr [rbp - 0x98]
    rdx = t300;

    // 0x141f1c633: add rdx, rax
    rdx = v7277;

    // 0x141f1c640: add rax, rdx
    rax = t301;

    // 0x141f1c643: mov r10, qword ptr [rbp - 0x20]
    r10 = v5727;

    // 0x141f1c64b: add rax, rcx
    rax = v7295;

    // 0x141f1c65f: imul rax, rbx
    rax = t302;

    // 0x141f1c66d: imul rdx, rbx
    rdx = t303;

    // 0x141f1c67b: add rcx, rdx
    rcx = t304;

    // 0x141f1c67e: imul rcx, r8
    rcx = v7342;

    // 0x141f1c682: sub rdx, rcx
    rdx = t305;

    // 0x141f1c68f: add rsi, rdx
    rsi = t306;

    // 0x141f1c692: imul rsi, qword ptr [rbp - 0x10]
    rsi = t307;

    // 0x141f1c697: sub rdx, rsi
    rdx = t308;

    // 0x141f1c6a4: add rdi, rdx
    rdi = t309;

    // 0x141f1c6ab: sub rdx, rdi
    rdx = v7376;

    // 0x141f1c6b8: add r8, rdx
    r8 = t310;

    // 0x141f1c6bf: sub rdx, r8
    rdx = v7398;

    // 0x141f1c6cc: add r9, rdx
    r9 = t311;

    // 0x141f1c6d4: sub rdx, r9
    rdx = v7420;

    // 0x141f1c6e1: add r10, rdx
    r10 = t312;

    // 0x141f1c6e9: add rax, qword ptr [rbp - 0x90]
    rax = t313;

    // 0x141f1c6f0: add rax, rcx
    rax = t314;

    // 0x141f1c6f3: add rax, rsi
    rax = t315;

    // 0x141f1c6f6: add rax, rdi
    rax = v7480;

    // 0x141f1c6f9: add rax, r8
    rax = v7488;

    // 0x141f1c6fc: add rax, r9
    rax = v7496;

    // 0x141f1c6ff: add rax, r10
    rax = v7504;

    // 0x141f1c70c: add rcx, rax
    rcx = t316;

    // 0x141f1c70f: add rcx, r15
    rcx = t317;

    // 0x141f1c712: mov r12, r11
    r12 = v6857;

    // 0x141f1c71c: pop rbp
    rbp = v2057;

    // 0x14047e8cd: mov rsp, r12
    rsp = v7538;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6450;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6883;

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
    rsi = v6896;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7050;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7165;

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
    rdx = v7210;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14047e8dd: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t318;
    *(uint8_t*)0x7fff001fee4e = t319;
    *(uint8_t*)0x7fff001fee4d = t320;
    *(uint8_t*)0x7fff001fee4c = t321;
    *(uint8_t*)0x7fff001fee4b = t322;
    *(uint8_t*)0x7fff001fee4a = t323;
    *(uint8_t*)0x7fff001fee49 = t324;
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
    *(uint8_t*)0x7fff001fee77 = t325;
    *(uint8_t*)0x7fff001fee76 = t326;
    *(uint8_t*)0x7fff001fee75 = t327;
    *(uint8_t*)0x7fff001fee74 = t328;
    *(uint8_t*)0x7fff001fee73 = t329;
    *(uint8_t*)0x7fff001fee72 = t330;
    *(uint8_t*)0x7fff001fee71 = t331;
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
    *(uint8_t*)0x7fff001fee97 = t332;
    *(uint8_t*)0x7fff001fee96 = t333;
    *(uint8_t*)0x7fff001fee95 = t334;
    *(uint8_t*)0x7fff001fee94 = t335;
    *(uint8_t*)0x7fff001fee93 = t336;
    *(uint8_t*)0x7fff001fee92 = t337;
    *(uint8_t*)0x7fff001fee91 = t338;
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
    *(uint8_t*)0x7fff001feecf = t339;
    *(uint8_t*)0x7fff001feece = t340;
    *(uint8_t*)0x7fff001feecd = t341;
    *(uint8_t*)0x7fff001feecc = t342;
    *(uint8_t*)0x7fff001feecb = t343;
    *(uint8_t*)0x7fff001feeca = t344;
    *(uint8_t*)0x7fff001feec9 = t345;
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
    *(uint8_t*)0x7fff001fee27 = t346;
    *(uint8_t*)0x7fff001fee26 = t347;
    *(uint8_t*)0x7fff001fee25 = t348;
    *(uint8_t*)0x7fff001fee24 = t349;
    *(uint8_t*)0x7fff001fee23 = t350;
    *(uint8_t*)0x7fff001fee22 = t351;
    *(uint8_t*)0x7fff001fee21 = t352;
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
    *(uint8_t*)0x7fff001fef2f = t353;
    *(uint8_t*)0x7fff001fef2e = t354;
    *(uint8_t*)0x7fff001fef2d = t355;
    *(uint8_t*)0x7fff001fef2c = t356;
    *(uint8_t*)0x7fff001fef2b = t357;
    *(uint8_t*)0x7fff001fef2a = t358;
    *(uint8_t*)0x7fff001fef29 = t359;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t360;
    *(uint8_t*)0x7fff001fef3e = t361;
    *(uint8_t*)0x7fff001fef3d = t362;
    *(uint8_t*)0x7fff001fef3c = t363;
    *(uint8_t*)0x7fff001fef3b = t364;
    *(uint8_t*)0x7fff001fef3a = t365;
    *(uint8_t*)0x7fff001fef39 = t366;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t367;
    *(uint8_t*)0x7fff001fef46 = t368;
    *(uint8_t*)0x7fff001fef45 = t369;
    *(uint8_t*)0x7fff001fef44 = t370;
    *(uint8_t*)0x7fff001fef43 = t371;
    *(uint8_t*)0x7fff001fef42 = t372;
    *(uint8_t*)0x7fff001fef41 = t373;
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
    *(uint8_t*)0x7fff001fef67 = t374;
    *(uint8_t*)0x7fff001fef66 = t375;
    *(uint8_t*)0x7fff001fef65 = t376;
    *(uint8_t*)0x7fff001fef64 = t377;
    *(uint8_t*)0x7fff001fef63 = t378;
    *(uint8_t*)0x7fff001fef62 = t379;
    *(uint8_t*)0x7fff001fef61 = t380;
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
    *(uint8_t*)0x7fff001fef97 = t381;
    *(uint8_t*)0x7fff001fef96 = t382;
    *(uint8_t*)0x7fff001fef95 = t383;
    *(uint8_t*)0x7fff001fef94 = t384;
    *(uint8_t*)0x7fff001fef93 = t385;
    *(uint8_t*)0x7fff001fef92 = t386;
    *(uint8_t*)0x7fff001fef91 = t387;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t388;
    *(uint8_t*)0x7fff001fef9e = t389;
    *(uint8_t*)0x7fff001fef9d = t390;
    *(uint8_t*)0x7fff001fef9c = t391;
    *(uint8_t*)0x7fff001fef9b = t392;
    *(uint8_t*)0x7fff001fef9a = t393;
    *(uint8_t*)0x7fff001fef99 = t394;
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
    *(uint8_t*)0x7fff001fefb7 = t395;
    *(uint8_t*)0x7fff001fefb6 = t396;
    *(uint8_t*)0x7fff001fefb5 = t397;
    *(uint8_t*)0x7fff001fefb4 = t398;
    *(uint8_t*)0x7fff001fefb3 = t399;
    *(uint8_t*)0x7fff001fefb2 = t400;
    *(uint8_t*)0x7fff001fefb1 = t401;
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

    // 0x140421197: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410a0b10: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410a0b21: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141f1b85e: push rbp
    *(uint8_t*)0x7fff001fee37 = t374;
    *(uint8_t*)0x7fff001fee36 = t375;
    *(uint8_t*)0x7fff001fee35 = t376;
    *(uint8_t*)0x7fff001fee34 = t377;
    *(uint8_t*)0x7fff001fee33 = t378;
    *(uint8_t*)0x7fff001fee32 = t379;
    *(uint8_t*)0x7fff001fee31 = t380;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f1b86d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xeb;
    *(uint8_t*)0x7fff001fed9e = 0x4d;
    *(uint8_t*)0x7fff001fed9d = 0xb7;
    *(uint8_t*)0x7fff001fed9c = 0xef;
    *(uint8_t*)0x7fff001fed9b = 0xe4;
    *(uint8_t*)0x7fff001fed9a = 0xb5;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x141f1b879: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t402;
    *(uint8_t*)0x7fff001fedd6 = t403;
    *(uint8_t*)0x7fff001fedd5 = t404;
    *(uint8_t*)0x7fff001fedd4 = t405;
    *(uint8_t*)0x7fff001fedd3 = t406;
    *(uint8_t*)0x7fff001fedd2 = t407;
    *(uint8_t*)0x7fff001fedd1 = t408;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x141f1b882: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x141f1b8b0: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x228ae6916f226147;

    // 0x141f1b8c3: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x228ae6916f226148;

    // 0x141f1b8cd: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2877;

    // 0x141f1b8f5: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t409;
    *(uint8_t*)0x7fff001fed4e = t410;
    *(uint8_t*)0x7fff001fed4d = t411;
    *(uint8_t*)0x7fff001fed4c = t412;
    *(uint8_t*)0x7fff001fed4b = t413;
    *(uint8_t*)0x7fff001fed4a = t414;
    *(uint8_t*)0x7fff001fed49 = t415;
    *(uint64_t*)0x7fff001fed48 = v2924;

    // 0x141f1b906: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2833;

    // 0x141f1b914: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t416;
    *(uint8_t*)0x7fff001fed76 = t417;
    *(uint8_t*)0x7fff001fed75 = t418;
    *(uint8_t*)0x7fff001fed74 = t419;
    *(uint8_t*)0x7fff001fed73 = t420;
    *(uint8_t*)0x7fff001fed72 = t421;
    *(uint8_t*)0x7fff001fed71 = t422;
    *(uint64_t*)0x7fff001fed70 = v2968;

    // 0x141f1b922: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2981;

    // 0x141f1b930: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2994;

    // 0x141f1b93b: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t423;
    *(uint8_t*)0x7fff001fedfe = t424;
    *(uint8_t*)0x7fff001fedfd = t425;
    *(uint8_t*)0x7fff001fedfc = t426;
    *(uint8_t*)0x7fff001fedfb = t427;
    *(uint8_t*)0x7fff001fedfa = t428;
    *(uint8_t*)0x7fff001fedf9 = t429;
    *(uint64_t*)0x7fff001fedf8 = v3007;

    // 0x141f1b962: mov qword ptr [rsi + rcx], rbx
    *(uint8_t*)0x7fff001fed2f = t423;
    *(uint8_t*)0x7fff001fed2e = t424;
    *(uint8_t*)0x7fff001fed2d = t425;
    *(uint8_t*)0x7fff001fed2c = t426;
    *(uint8_t*)0x7fff001fed2b = t427;
    *(uint8_t*)0x7fff001fed2a = t428;
    *(uint8_t*)0x7fff001fed29 = t429;
    *(uint64_t*)0x7fff001fed28 = v3007;

    // 0x141f1b973: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x1e;
    *(uint8_t*)0x7fff001fed5e = 0xbe;
    *(uint8_t*)0x7fff001fed5d = 0x96;
    *(uint8_t*)0x7fff001fed5c = 0xa8;
    *(uint8_t*)0x7fff001fed5b = 0x95;
    *(uint8_t*)0x7fff001fed5a = 0x11;
    *(uint8_t*)0x7fff001fed59 = 0xe3;
    *(uint64_t*)0x7fff001fed58 = v3043;

    // 0x141f1b987: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x27;
    *(uint8_t*)0x7fff001fedae = 0xb0;
    *(uint8_t*)0x7fff001fedad = 0xc0;
    *(uint8_t*)0x7fff001fedac = 0xd8;
    *(uint8_t*)0x7fff001fedab = 0xa6;
    *(uint8_t*)0x7fff001fedaa = 0x65;
    *(uint8_t*)0x7fff001feda9 = 0x8d;
    *(uint64_t*)0x7fff001feda8 = v3063;

    // 0x141f1b991: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t430;
    *(uint8_t*)0x7fff001fedc6 = t431;
    *(uint8_t*)0x7fff001fedc5 = t432;
    *(uint8_t*)0x7fff001fedc4 = t433;
    *(uint8_t*)0x7fff001fedc3 = t434;
    *(uint8_t*)0x7fff001fedc2 = t435;
    *(uint8_t*)0x7fff001fedc1 = t436;
    *(uint64_t*)0x7fff001fedc0 = v3082;

    // 0x141f1b998: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = t437;
    *(uint8_t*)0x7fff001fed56 = t438;
    *(uint8_t*)0x7fff001fed55 = t439;
    *(uint8_t*)0x7fff001fed54 = t440;
    *(uint8_t*)0x7fff001fed53 = t441;
    *(uint8_t*)0x7fff001fed52 = t442;
    *(uint8_t*)0x7fff001fed51 = t443;
    *(uint64_t*)0x7fff001fed50 = v3101;

    // 0x141f1b9a2: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t444;
    *(uint8_t*)0x7fff001fedbe = t445;
    *(uint8_t*)0x7fff001fedbd = t446;
    *(uint8_t*)0x7fff001fedbc = t447;
    *(uint8_t*)0x7fff001fedbb = t448;
    *(uint8_t*)0x7fff001fedba = t449;
    *(uint8_t*)0x7fff001fedb9 = t450;
    *(uint64_t*)0x7fff001fedb8 = v3120;

    // 0x141f1b9a9: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t451;
    *(uint8_t*)0x7fff001fed36 = t452;
    *(uint8_t*)0x7fff001fed35 = t453;
    *(uint8_t*)0x7fff001fed34 = t454;
    *(uint8_t*)0x7fff001fed33 = t455;
    *(uint8_t*)0x7fff001fed32 = t456;
    *(uint8_t*)0x7fff001fed31 = t457;
    *(uint64_t*)0x7fff001fed30 = v3139;

    // 0x141f1b9bd: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa8737bdf6f801ba0;

    // 0x141f1b9f5: mov ecx, edi
    *(bytes<0>*)<sym> = t458;

    // 0x141f1b9f7: and ecx, r11d
    *(bytes<0>*)<sym> = t459;

    // 0x141f1b9fa: lea ebx, [rdi + 0x78]
    *(bytes<0>*)<sym> = t460;

    // 0x141f1b9fd: and ebx, r11d
    *(bytes<0>*)<sym> = t461;

    // 0x141f1ba06: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t462;
    *(uint8_t*)0x7fff001fed3e = t463;
    *(uint8_t*)0x7fff001fed3d = t464;
    *(uint8_t*)0x7fff001fed3c = t465;
    *(uint8_t*)0x7fff001fed3b = t466;
    *(uint8_t*)0x7fff001fed3a = t467;
    *(uint8_t*)0x7fff001fed39 = t468;
    *(uint64_t*)0x7fff001fed38 = v3218;

    // 0x141f1ba11: mov edi, esi
    *(bytes<0>*)<sym> = t469;

    // 0x141f1ba13: and edi, r11d
    *(bytes<0>*)<sym> = t470;

    // 0x141f1ba16: cmp ebx, ecx
    *(bytes<0>*)<sym> = t471;

    // 0x141f1ba18: adc esi, 0
    *(bytes<0>*)<sym> = t472;

    // 0x141f1ba24: and ecx, r11d
    *(bytes<0>*)<sym> = t473;

    // 0x141f1ba2e: cmp ecx, edi
    *(bytes<0>*)<sym> = t474;

    // 0x141f1ba34: movzx ecx, sil
    *(bytes<0>*)<sym> = t475;
    *(bytes<0>*)<sym> = t476;

    // 0x141f1bac4: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3485;

    // 0x141f1bacc: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3500;

    // 0x141f1bad0: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3175;

    // 0x141f1bae3: cmp r12, rsi
    *(bytes<0>*)<sym> = 0xfce929ba97b71515;

    // 0x141f1baf6: cmp r12, rsi
    *(bytes<0>*)<sym> = 0xfce929ba97b71516;

    // 0x141f1baf9: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v2835;

    // 0x141f1bb01: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3572;

    // 0x141f1bbe1: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f1bbe9: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f1bcb7: cmp r14, r8
    *(bytes<0>*)<sym> = v3980;

    // 0x141f1bcbe: cmp rdx, r8
    *(bytes<0>*)<sym> = v4011;

    // 0x141f1bce1: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f1bce9: cmp r13, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f1bcf8: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x13;
    *(uint8_t*)0x7fff001fed6e = 0xd7;
    *(uint8_t*)0x7fff001fed6d = 0x55;
    *(uint8_t*)0x7fff001fed6c = 0x1e;
    *(uint8_t*)0x7fff001fed6b = 0x38;
    *(uint8_t*)0x7fff001fed6a = 0xd2;
    *(uint8_t*)0x7fff001fed69 = 0x42;
    *(uint64_t*)0x7fff001fed68 = v3918;

    // 0x141f1bd05: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x1f;
    *(uint8_t*)0x7fff001fed66 = 0x63;
    *(uint8_t*)0x7fff001fed65 = 0xf4;
    *(uint8_t*)0x7fff001fed64 = 0xd9;
    *(uint8_t*)0x7fff001fed63 = 0x69;
    *(uint8_t*)0x7fff001fed62 = 0x82;
    *(uint8_t*)0x7fff001fed61 = 0xa6;
    *(uint64_t*)0x7fff001fed60 = v4283;

    // 0x141f1bd58: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t477;
    *(uint8_t*)0x7fff001fedce = t478;
    *(uint8_t*)0x7fff001fedcd = t479;
    *(uint8_t*)0x7fff001fedcc = t480;
    *(uint8_t*)0x7fff001fedcb = t481;
    *(uint8_t*)0x7fff001fedca = t482;
    *(uint8_t*)0x7fff001fedc9 = t483;
    *(uint64_t*)0x7fff001fedc8 = v4377;

    // 0x141f1bd64: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t484;
    *(uint8_t*)0x7fff001fed8e = t485;
    *(uint8_t*)0x7fff001fed8d = t486;
    *(uint8_t*)0x7fff001fed8c = t487;
    *(uint8_t*)0x7fff001fed8b = t488;
    *(uint8_t*)0x7fff001fed8a = t489;
    *(uint8_t*)0x7fff001fed89 = t490;
    *(uint64_t*)0x7fff001fed88 = v4392;

    // 0x141f1bd80: mov qword ptr [rax + r10], rdx
    *(uint8_t*)0x7fff001ff00f = 0x33;
    *(uint8_t*)0x7fff001ff00e = 0x3b;
    *(uint8_t*)0x7fff001ff00d = 0x49;
    *(uint8_t*)0x7fff001ff00c = 0xf7;
    *(uint8_t*)0x7fff001ff00b = 0xa2;
    *(uint8_t*)0x7fff001ff00a = 0x54;
    *(uint8_t*)0x7fff001ff009 = 0xe9;
    *(uint64_t*)0x7fff001ff008 = v4367;

    // 0x141f1bda6: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t491;
    *(uint8_t*)0x7fff001fede6 = t492;
    *(uint8_t*)0x7fff001fede5 = t493;
    *(uint8_t*)0x7fff001fede4 = t494;
    *(uint8_t*)0x7fff001fede3 = t495;
    *(uint8_t*)0x7fff001fede2 = t496;
    *(uint8_t*)0x7fff001fede1 = t497;
    *(uint64_t*)0x7fff001fede0 = v4446;

    // 0x141f1bdae: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x58;

    // 0x141f1bf07: cmp r9, rcx
    *(bytes<0>*)<sym> = t498;

    // 0x141f1bf3c: and r9d, esi
    *(bytes<0>*)<sym> = t499;

    // 0x141f1bf42: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t500;
    *(uint8_t*)0x7fff001fee0e = t501;
    *(uint8_t*)0x7fff001fee0d = t502;
    *(uint8_t*)0x7fff001fee0c = t503;
    *(uint8_t*)0x7fff001fee0b = t504;
    *(uint8_t*)0x7fff001fee0a = t505;
    *(uint8_t*)0x7fff001fee09 = t506;
    *(uint64_t*)0x7fff001fee08 = v4941;

    // 0x141f1c00e: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xf6;

    // 0x141f1c017: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5199;

    // 0x141f1c037: and ecx, r14d
    *(bytes<0>*)<sym> = t507;

    // 0x141f1c03d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t508;
    *(uint8_t*)0x7fff001fee26 = t509;
    *(uint8_t*)0x7fff001fee25 = t510;
    *(uint8_t*)0x7fff001fee24 = t511;
    *(uint8_t*)0x7fff001fee23 = t512;
    *(uint8_t*)0x7fff001fee22 = t513;
    *(uint8_t*)0x7fff001fee21 = t514;
    *(uint64_t*)0x7fff001fee20 = v5243;

    // 0x141f1c070: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t515;
    *(uint8_t*)0x7fff001fed7e = t516;
    *(uint8_t*)0x7fff001fed7d = t517;
    *(uint8_t*)0x7fff001fed7c = t518;
    *(uint8_t*)0x7fff001fed7b = t519;
    *(uint8_t*)0x7fff001fed7a = t520;
    *(uint8_t*)0x7fff001fed79 = t521;
    *(uint64_t*)0x7fff001fed78 = v5314;

    // 0x141f1c191: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5652;

    // 0x141f1c1d0: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5727;

    // 0x141f1c1de: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t522;
    *(uint8_t*)0x7fff001fed86 = t523;
    *(uint8_t*)0x7fff001fed85 = t524;
    *(uint8_t*)0x7fff001fed84 = t525;
    *(uint8_t*)0x7fff001fed83 = t526;
    *(uint8_t*)0x7fff001fed82 = t527;
    *(uint8_t*)0x7fff001fed81 = t528;
    *(uint64_t*)0x7fff001fed80 = v5758;

    // 0x141f1c2cc: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6026;

    // 0x141f1c319: cmp r13, rax
    *(bytes<0>*)<sym> = t529;

    // 0x141f1c388: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6180;

    // 0x141f1c393: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t530;
    *(uint8_t*)0x7fff001fed96 = t531;
    *(uint8_t*)0x7fff001fed95 = t532;
    *(uint8_t*)0x7fff001fed94 = t533;
    *(uint8_t*)0x7fff001fed93 = t534;
    *(uint8_t*)0x7fff001fed92 = t535;
    *(uint8_t*)0x7fff001fed91 = t536;
    *(uint64_t*)0x7fff001fed90 = v6288;

    // 0x141f1c3b6: and eax, edx
    *(bytes<0>*)<sym> = t537;

    // 0x141f1c3bf: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t538;
    *(uint8_t*)0x7fff001fedd6 = t539;
    *(uint8_t*)0x7fff001fedd5 = t540;
    *(uint8_t*)0x7fff001fedd4 = t541;
    *(uint8_t*)0x7fff001fedd3 = t512;
    *(uint8_t*)0x7fff001fedd2 = t513;
    *(uint8_t*)0x7fff001fedd1 = t514;
    *(uint64_t*)0x7fff001fedd0 = v6347;

    // 0x141f1c3eb: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6376;

    // 0x141f1c403: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0xd8;
    *(uint8_t*)0x7fff001fee1e = 0x4f;
    *(uint8_t*)0x7fff001fee1d = 0x3f;
    *(uint8_t*)0x7fff001fee1c = 0x27;
    *(uint8_t*)0x7fff001fee1b = 0x59;
    *(uint8_t*)0x7fff001fee1a = 0x9a;
    *(uint8_t*)0x7fff001fee19 = 0x72;
    *(uint64_t*)0x7fff001fee18 = v6460;

    // 0x141f1c42d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t542;
    *(uint8_t*)0x7fff001fedc6 = t543;
    *(uint8_t*)0x7fff001fedc5 = t544;
    *(uint8_t*)0x7fff001fedc4 = t545;
    *(uint8_t*)0x7fff001fedc3 = t546;
    *(uint8_t*)0x7fff001fedc2 = t547;
    *(uint8_t*)0x7fff001fedc1 = t548;
    *(uint64_t*)0x7fff001fedc0 = v6523;

    // 0x141f1c43f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t549;
    *(uint8_t*)0x7fff001fedce = t550;
    *(uint8_t*)0x7fff001fedcd = t551;
    *(uint8_t*)0x7fff001fedcc = t552;
    *(uint8_t*)0x7fff001fedcb = t553;
    *(uint8_t*)0x7fff001fedca = t554;
    *(uint8_t*)0x7fff001fedc9 = t555;
    *(uint64_t*)0x7fff001fedc8 = v6556;

    // 0x141f1c443: mov eax, r14d
    *(bytes<0>*)<sym> = t556;

    // 0x141f1c44d: or eax, r9d
    *(bytes<0>*)<sym> = t557;

    // 0x141f1c450: lea ecx, [r14 + r9]
    *(bytes<0>*)<sym> = t558;

    // 0x141f1c456: sub ecx, eax
    *(bytes<0>*)<sym> = t559;

    // 0x141f1c460: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t560;
    *(uint8_t*)0x7fff001fedbe = t561;
    *(uint8_t*)0x7fff001fedbd = t562;
    *(uint8_t*)0x7fff001fedbc = t563;
    *(uint8_t*)0x7fff001fedbb = t564;
    *(uint8_t*)0x7fff001fedba = t565;
    *(uint8_t*)0x7fff001fedb9 = t566;
    *(uint64_t*)0x7fff001fedb8 = v6604;

    // 0x141f1c464: mov ebx, r9d
    *(bytes<0>*)<sym> = t567;

    // 0x141f1c46c: and ebx, eax
    *(bytes<0>*)<sym> = t568;

    // 0x141f1c46e: and edx, eax
    *(bytes<0>*)<sym> = t569;

    // 0x141f1c470: and ecx, eax
    *(bytes<0>*)<sym> = t570;

    // 0x141f1c486: mov r13d, eax
    *(bytes<0>*)<sym> = t571;

    // 0x141f1c489: and r13d, r8d
    *(bytes<0>*)<sym> = t572;

    // 0x141f1c48c: lea r11d, [r15 + rax]
    *(bytes<0>*)<sym> = t573;

    // 0x141f1c490: or eax, r15d
    *(bytes<0>*)<sym> = t574;

    // 0x141f1c495: cmp ebx, edx
    *(bytes<0>*)<sym> = t575;

    // 0x141f1c49e: cmp ecx, edx
    *(bytes<0>*)<sym> = t576;

    // 0x141f1c4a4: add r11d, esi
    *(bytes<0>*)<sym> = t577;

    // 0x141f1c4aa: and edx, r8d
    *(bytes<0>*)<sym> = t578;

    // 0x141f1c4ad: sub r11d, eax
    *(bytes<0>*)<sym> = t579;

    // 0x141f1c4b0: sub r11d, r12d
    *(bytes<0>*)<sym> = t580;

    // 0x141f1c4b3: and r8d, r11d
    *(bytes<0>*)<sym> = t581;

    // 0x141f1c4c5: mov ebx, r14d
    *(bytes<0>*)<sym> = t582;

    // 0x141f1c4cb: cmp r13d, edx
    *(bytes<0>*)<sym> = t583;

    // 0x141f1c4d2: add r15d, esi
    *(bytes<0>*)<sym> = t584;

    // 0x141f1c4d5: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = t585;

    // 0x141f1c4e6: cmp r8d, edx
    *(bytes<0>*)<sym> = t586;

    // 0x141f1c4f7: mov qword ptr [r11], r15
    *(uint8_t*)0x7fff001fee47 = t587;
    *(uint8_t*)0x7fff001fee46 = t588;
    *(uint8_t*)0x7fff001fee45 = t589;
    *(uint8_t*)0x7fff001fee44 = t590;
    *(uint8_t*)0x7fff001fee43 = t591;
    *(uint8_t*)0x7fff001fee42 = t592;
    *(uint8_t*)0x7fff001fee41 = t593;
    *(uint64_t*)0x7fff001fee40 = v6859;

    // 0x141f1c4fa: mov qword ptr [r11 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t594;
    *(uint8_t*)0x7fff001fee4e = t595;
    *(uint8_t*)0x7fff001fee4d = t596;
    *(uint8_t*)0x7fff001fee4c = t597;
    *(uint8_t*)0x7fff001fee4b = t598;
    *(uint8_t*)0x7fff001fee4a = t599;
    *(uint8_t*)0x7fff001fee49 = t600;
    *(uint64_t*)0x7fff001fee48 = v6450;

    // 0x141f1c502: mov qword ptr [r11 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t601;
    *(uint8_t*)0x7fff001fee76 = t602;
    *(uint8_t*)0x7fff001fee75 = t603;
    *(uint8_t*)0x7fff001fee74 = t604;
    *(uint8_t*)0x7fff001fee73 = t605;
    *(uint8_t*)0x7fff001fee72 = t606;
    *(uint8_t*)0x7fff001fee71 = t607;
    *(uint64_t*)0x7fff001fee70 = v6883;

    // 0x141f1c50a: mov qword ptr [r11 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t608;
    *(uint8_t*)0x7fff001feece = t609;
    *(uint8_t*)0x7fff001feecd = t610;
    *(uint8_t*)0x7fff001feecc = t611;
    *(uint8_t*)0x7fff001feecb = t612;
    *(uint8_t*)0x7fff001feeca = t613;
    *(uint8_t*)0x7fff001feec9 = t614;
    *(uint64_t*)0x7fff001feec8 = v6896;

    // 0x141f1c514: add eax, r12d
    *(bytes<0>*)<sym> = t615;

    // 0x141f1c517: neg eax
    *(bytes<0>*)<sym> = t616;

    // 0x141f1c519: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t617;

    // 0x141f1c551: movzx eax, r14b
    *(bytes<0>*)<sym> = t618;
    *(bytes<0>*)<sym> = t619;

    // 0x141f1c571: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t620;
    *(uint8_t*)0x7fff001fef2e = t621;
    *(uint8_t*)0x7fff001fef2d = t622;
    *(uint8_t*)0x7fff001fef2c = t623;
    *(uint8_t*)0x7fff001fef2b = t624;
    *(uint8_t*)0x7fff001fef2a = t625;
    *(uint8_t*)0x7fff001fef29 = t626;
    *(uint64_t*)0x7fff001fef28 = v7050;

    // 0x141f1c5cc: mov qword ptr [r11 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t627;
    *(uint8_t*)0x7fff001fef36 = t628;
    *(uint8_t*)0x7fff001fef35 = t629;
    *(uint8_t*)0x7fff001fef34 = t630;
    *(uint8_t*)0x7fff001fef33 = t631;
    *(uint8_t*)0x7fff001fef32 = t632;
    *(uint8_t*)0x7fff001fef31 = t633;
    *(uint64_t*)0x7fff001fef30 = v7165;

    // 0x141f1c5ec: mov qword ptr [r11 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t634;
    *(uint8_t*)0x7fff001fefb6 = t635;
    *(uint8_t*)0x7fff001fefb5 = t636;
    *(uint8_t*)0x7fff001fefb4 = t637;
    *(uint8_t*)0x7fff001fefb3 = t638;
    *(uint8_t*)0x7fff001fefb2 = t639;
    *(uint8_t*)0x7fff001fefb1 = t640;
    *(uint64_t*)0x7fff001fefb0 = v7210;

    // 0x141f1c64e: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t641;
    *(uint8_t*)0x7fff001fefde = t642;
    *(uint8_t*)0x7fff001fefdd = t643;
    *(uint8_t*)0x7fff001fefdc = t644;
    *(uint8_t*)0x7fff001fefdb = t645;
    *(uint8_t*)0x7fff001fefda = t646;
    *(uint8_t*)0x7fff001fefd9 = t647;
    *(uint64_t*)0x7fff001fefd8 = v7309;

    // 0x14047e8d0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xe8;
    *(uint64_t*)0x7fff001fee38 = 0x14047e8d5;

    // 0x14047e8dd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xe8;
    *(uint64_t*)0x7fff001feff8 = 0x14047e8e1;

    // 0x333b49f7a254e926: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t648;
    *(uint8_t*)0x333b49f7a254e926 = t648;

    // 0x333b49f7a254e928: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t649;
    *(uint8_t*)0x333b49f7a254e926 = t649;

    // 0x333b49f7a254e92a: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t650;
    *(uint8_t*)0x333b49f7a254e926 = t650;

    // 0x333b49f7a254e92c: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t651;
    *(uint8_t*)0x333b49f7a254e926 = t651;

    // 0x333b49f7a254e92e: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t652;
    *(uint8_t*)0x333b49f7a254e926 = t652;

    // 0x333b49f7a254e930: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t653;
    *(uint8_t*)0x333b49f7a254e926 = t653;

    // 0x333b49f7a254e932: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t654;
    *(uint8_t*)0x333b49f7a254e926 = t654;

    // 0x333b49f7a254e934: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t655;
    *(uint8_t*)0x333b49f7a254e926 = t655;

    // 0x333b49f7a254e936: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t656;
    *(uint8_t*)0x333b49f7a254e926 = t656;

    // 0x333b49f7a254e938: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t657;
    *(uint8_t*)0x333b49f7a254e926 = t657;

    // 0x333b49f7a254e93a: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t658;
    *(uint8_t*)0x333b49f7a254e926 = t658;

    // 0x333b49f7a254e93c: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t659;
    *(uint8_t*)0x333b49f7a254e926 = t659;

    // 0x333b49f7a254e93e: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t660;
    *(uint8_t*)0x333b49f7a254e926 = t660;

    // 0x333b49f7a254e940: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t661;
    *(uint8_t*)0x333b49f7a254e926 = t661;

    // 0x333b49f7a254e942: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t662;
    *(uint8_t*)0x333b49f7a254e926 = t662;

    // 0x333b49f7a254e944: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t663;
    *(uint8_t*)0x333b49f7a254e926 = t663;

    // 0x333b49f7a254e946: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t664;
    *(uint8_t*)0x333b49f7a254e926 = t664;

    // 0x333b49f7a254e948: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t665;
    *(uint8_t*)0x333b49f7a254e926 = t665;

    // 0x333b49f7a254e94a: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t666;
    *(uint8_t*)0x333b49f7a254e926 = t666;

    // 0x333b49f7a254e94c: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t667;
    *(uint8_t*)0x333b49f7a254e926 = t667;

    // 0x333b49f7a254e94e: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t668;
    *(uint8_t*)0x333b49f7a254e926 = t668;

    // 0x333b49f7a254e950: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t669;
    *(uint8_t*)0x333b49f7a254e926 = t669;

    // 0x333b49f7a254e952: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t670;
    *(uint8_t*)0x333b49f7a254e926 = t670;

    // 0x333b49f7a254e954: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t671;
    *(uint8_t*)0x333b49f7a254e926 = t671;

    // 0x333b49f7a254e956: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t672;
    *(uint8_t*)0x333b49f7a254e926 = t672;

    // 0x333b49f7a254e958: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t673;
    *(uint8_t*)0x333b49f7a254e926 = t673;

    // 0x333b49f7a254e95a: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t674;
    *(uint8_t*)0x333b49f7a254e926 = t674;

    // 0x333b49f7a254e95c: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t675;
    *(uint8_t*)0x333b49f7a254e926 = t675;

    // 0x333b49f7a254e95e: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t676;
    *(uint8_t*)0x333b49f7a254e926 = t676;

    // 0x333b49f7a254e960: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t677;
    *(uint8_t*)0x333b49f7a254e926 = t677;

    // 0x333b49f7a254e962: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t678;
    *(uint8_t*)0x333b49f7a254e926 = t678;

    // 0x333b49f7a254e964: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t679;
    *(uint8_t*)0x333b49f7a254e926 = t679;

    // 0x333b49f7a254e966: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t680;
    *(uint8_t*)0x333b49f7a254e926 = t680;

    // 0x333b49f7a254e968: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t681;
    *(uint8_t*)0x333b49f7a254e926 = t681;

    // 0x333b49f7a254e96a: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t682;
    *(uint8_t*)0x333b49f7a254e926 = t682;

    // 0x333b49f7a254e96c: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t683;
    *(uint8_t*)0x333b49f7a254e926 = t683;

    // 0x333b49f7a254e96e: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t684;
    *(uint8_t*)0x333b49f7a254e926 = t684;

    // 0x333b49f7a254e970: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t685;
    *(uint8_t*)0x333b49f7a254e926 = t685;

    // 0x333b49f7a254e972: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t686;
    *(uint8_t*)0x333b49f7a254e926 = t686;

    // 0x333b49f7a254e974: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t687;
    *(uint8_t*)0x333b49f7a254e926 = t687;

    // 0x333b49f7a254e976: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t688;
    *(uint8_t*)0x333b49f7a254e926 = t688;

    // 0x333b49f7a254e978: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t689;
    *(uint8_t*)0x333b49f7a254e926 = t689;

    // 0x333b49f7a254e97a: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t690;
    *(uint8_t*)0x333b49f7a254e926 = t690;
```
