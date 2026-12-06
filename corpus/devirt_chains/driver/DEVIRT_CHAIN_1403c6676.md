# Devirtualized pseudocode — chain driver_1403c6676

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c6676` |
| seed | `0xf5414d6ba0056cae` |
| insns_emulated | `3914` |
| expected_insns | `1446` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25894` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1379 |
| raw mem_writes | 6174 |
| stmts after lifting | 2895 |
| constant-only writes before fold | 1470 |
| constant-only writes after fold  | 1470 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 844 |
| CSE duplicate RHS avoided | 76 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.82 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0xcdd337c23154b62c
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25896
```

## CSE common sub-expressions

```
    t1 = (v2881 & v2879)
    t2 = (v2967 >> 0x1d)
    t3 = (v2969 & v2879)
    t4 = (v3349 >> 0x3a)
    t5 = (v4489 & v4504)
    t6 = (v4517 >> 0x24)
    t7 = (v4577 * v3347)
    t8 = zext<?>(v4585)
    t9 = zext<?>(v4588)
   t10 = zext<?>(v4605)
   t11 = zext<?>(v4608)
   t12 = (v4616 >> 0x17)
   t13 = zext<?>(v4625)
   t14 = zext<?>(v4628)
   t15 = zext<?>(v4673)
   t16 = (v4674 << 0x17)
   t17 = (v4609 | v4684)
   t18 = zext<?>(v4698)
   t19 = (v4579 >> 0x2e)
   t20 = zext<?>(v4733)
   t21 = (v4789 << 0x2e)
   t22 = (v4691 & v4804)
   t23 = (v4806 | v4797)
   t24 = (v4822 ^ v4820)
   t25 = (v4824 * v4820)
   t26 = (v4835 >> 0x3c)
   t27 = (v4844 >> 0x20)
   t28 = (v4846 >> (zext<64>(extract<7:0>(v4837)) & 0x3f))
   t29 = (v4853 ^ v4831)
   t30 = (v4869 ^ v4867)
   t31 = (v4871 * v4867)
   t32 = (v4882 >> 0x3c)
   t33 = (v4891 >> 0x20)
   t34 = (v4893 >> (zext<64>(extract<7:0>(v4884)) & 0x3f))
   t35 = (v4860 * v4820)
   t36 = (v4900 ^ v4878)
   t37 = (v4911 * v4867)
   t38 = (v4918 ^ v4907)
   t39 = concat(extract<63:8>(v4922), ((v4937 == 1) ? 0x1 : 0x0))
   t40 = (v4947 ^ v4945)
   t41 = (v4949 * v4945)
   t42 = (v4960 >> 0x3c)
   t43 = (v4969 >> 0x20)
   t44 = (v4971 >> (zext<64>(extract<7:0>(v4962)) & 0x3f))
   t45 = (v4978 ^ v4956)
   t46 = (v4985 * v4945)
   t47 = (v4992 ^ v4907)
   t48 = concat(extract<63:8>(v4996), ((v5011 == 1) ? 0x1 : 0x0))
   t49 = (v4813 ^ v5019)
   t50 = (v5021 * v5019)
   t51 = (v5032 >> 0x3c)
   t52 = (v5041 >> 0x20)
   t53 = (v5043 >> (zext<64>(extract<7:0>(v5034)) & 0x3f))
   t54 = (v5050 ^ v5028)
   t55 = (v5057 * v5019)
   t56 = (v5064 ^ v4907)
   t57 = zext<?>(v5075)
   t58 = concat(extract<63:8>(v5076), (((v5011 == 1) ? 0x1 : 0x0) & ((v4937 == 1) ? 0x1 : 0x0)))
   t59 = concat(0x0, ((v5100 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v5145)
   t61 = zext<?>(v5148)
   t62 = (v5136 ^ v2796)
   t63 = (v4481 * v5156)
   t64 = zext<?>(v5178)
   t65 = zext<?>(v5181)
   t66 = (v5189 >> 0x17)
   t67 = concat(0x0, (((~(v5207) & ~(v5211)) == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v5215)
   t69 = (v5224 << 0x17)
   t70 = (v5182 | v5234)
   t71 = (v5174 >> 0x2e)
   t72 = zext<?>(v5255)
   t73 = zext<?>(v5264)
   t74 = concat(0x0, (((~(v5281) & ~(v5285)) == 1) ? 0x1 : 0x0))
   t75 = concat(0x0, ((v5301 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v5305)
   t77 = zext<?>(v5313)
   t78 = zext<?>(v5321)
   t79 = (v5322 << 0x2e)
   t80 = (v5241 & v5337)
   t81 = (v5339 | v5330)
   t82 = (v5355 ^ v5353)
   t83 = (v5357 * v5353)
   t84 = (v5368 >> 0x3c)
   t85 = (v5377 >> 0x20)
   t86 = (v5379 >> (zext<64>(extract<7:0>(v5370)) & 0x3f))
   t87 = (v5386 ^ v5364)
   t88 = (v5393 * v5353)
   t89 = (v5406 ^ v5404)
   t90 = (v5408 * v5404)
   t91 = (v5419 >> 0x3c)
   t92 = (v5428 >> 0x20)
   t93 = (v5430 >> (zext<64>(extract<7:0>(v5421)) & 0x3f))
   t94 = (v5437 ^ v5415)
   t95 = (v5444 * v5404)
   t96 = (v5451 ^ v5400)
   t97 = (v5464 ^ v5462)
   t98 = (v5466 * v5462)
   t99 = (v5477 >> 0x3c)
  t100 = (v5486 >> 0x20)
  t101 = (v5488 >> (zext<64>(extract<7:0>(v5479)) & 0x3f))
  t102 = (v5502 ^ v5455)
  t103 = (v5495 ^ v5473)
  t104 = (v5511 * v5462)
  t105 = (v5518 ^ v5400)
  t106 = (v5529 ^ v5522)
  t107 = (v5531 | v5504)
  t108 = concat(0x0, ((v5550 == 1) ? 0x1 : 0x0))
  t109 = (v5346 ^ v5561)
  t110 = (v5563 * v5561)
  t111 = (v5574 >> 0x3c)
  t112 = (v5583 >> 0x20)
  t113 = (v5585 >> (zext<64>(extract<7:0>(v5576)) & 0x3f))
  t114 = (v5592 ^ v5570)
  t115 = (v5599 * v5561)
  t116 = (v5606 ^ v5400)
  t117 = concat(0x0, ((v5625 == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v5638)
  t119 = zext<?>(v5641)
  t120 = zext<?>(v5649)
  t121 = (v5668 * v5650)
  t122 = (v5674 + v5670)
  t123 = (v5676 + v5698)
  t124 = (v5927 * v5935)
  t125 = (v5941 + v5937)
  t126 = (v5943 + v5965)
  t127 = (v6060 * v5935)
  t128 = (v6072 + v6068)
  t129 = (v6074 + v6094)
  t130 = (v6243 ^ v6241)
  t131 = (v6245 * v6241)
  t132 = (v6256 >> 0x3c)
  t133 = (v6265 >> 0x20)
  t134 = (v6267 >> (zext<64>(extract<7:0>(v6258)) & 0x3f))
  t135 = (v6274 ^ v6252)
  t136 = (v6304 * v6241)
  t137 = (v6317 ^ v6315)
  t138 = (v6319 * v6315)
  t139 = (v6330 >> 0x3c)
  t140 = (v6339 >> 0x20)
  t141 = (v6341 >> (zext<64>(extract<7:0>(v6332)) & 0x3f))
  t142 = (v6348 ^ v6326)
  t143 = (v6355 * v6315)
  t144 = (v6362 ^ v6311)
  t145 = (v6375 ^ v6373)
  t146 = (v6377 * v6373)
  t147 = (v6388 >> 0x3c)
  t148 = (v6397 >> 0x20)
  t149 = (v6399 >> (zext<64>(extract<7:0>(v6390)) & 0x3f))
  t150 = (v6413 ^ v6366)
  t151 = (v6406 ^ v6384)
  t152 = (v6422 * v6373)
  t153 = (v6429 ^ v6311)
  t154 = (v6440 ^ v6433)
  t155 = (v6442 | v6415)
  t156 = concat(0x0, ((v6482 == 1) ? 0x1 : 0x0))
  t157 = (v6488 ^ v6486)
  t158 = (v6490 * v6486)
  t159 = (v6501 >> 0x3c)
  t160 = (v6510 >> 0x20)
  t161 = (v6512 >> (zext<64>(extract<7:0>(v6503)) & 0x3f))
  t162 = (v6519 ^ v6497)
  t163 = (v6526 * v6486)
  t164 = (v6533 ^ v6311)
  t165 = concat(0x0, ((v6552 == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v6670)
  t167 = (v6239 ^ v6689)
  t168 = (v6691 * v6689)
  t169 = (v6702 >> 0x3c)
  t170 = (v6711 >> 0x20)
  t171 = (v6713 >> (zext<64>(extract<7:0>(v6704)) & 0x3f))
  t172 = (v6720 ^ v6698)
  t173 = (v6727 * v6689)
  t174 = (v6734 ^ v6311)
  t175 = (v6953 + v6745)
  t176 = (v6963 * v6671)
  t177 = -(v6971)
  t178 = (v6992 + v6984)
  t179 = (v6984 + v7189)
  t180 = (v7217 + v7209)
  t181 = (v7251 ^ v7247)
  t182 = (v7253 * v7247)
  t183 = (v7264 >> 0x3c)
  t184 = (v7273 >> 0x20)
  t185 = (v7275 >> (zext<64>(extract<7:0>(v7266)) & 0x3f))
  t186 = (v7291 ^ v7289)
  t187 = (v7293 * v7289)
  t188 = (v7304 >> 0x3c)
  t189 = (v7313 >> 0x20)
  t190 = (v7315 >> (zext<64>(extract<7:0>(v7306)) & 0x3f))
  t191 = (v7282 ^ v7260)
  t192 = (v7329 * v7247)
  t193 = (v7322 ^ v7300)
  t194 = (v7340 * v7289)
  t195 = (v7347 ^ v7336)
  t196 = (v7358 ^ v7351)
  t197 = (v7369 ^ v7367)
  t198 = (v7371 * v7367)
  t199 = (v7382 >> 0x3c)
  t200 = (v7391 >> 0x20)
  t201 = (v7393 >> (zext<64>(extract<7:0>(v7384)) & 0x3f))
  t202 = (v7400 ^ v7378)
  t203 = (v7407 * v7367)
  t204 = (v7414 ^ v7336)
  t205 = (v7425 ^ v7418)
  t206 = (v7436 ^ v7434)
  t207 = (v7438 * v7434)
  t208 = (v7449 >> 0x3c)
  t209 = (v7458 >> 0x20)
  t210 = (v7460 >> (zext<64>(extract<7:0>(v7451)) & 0x3f))
  t211 = (v7427 | v7360)
  t212 = (v7467 ^ v7445)
  t213 = (v7481 * v7434)
  t214 = (v7488 ^ v7336)
  t215 = (v7499 ^ v7492)
  t216 = (v7560 + v7568)
  t217 = (v7501 | v7474)
  t218 = concat(0x0, ((v7594 == 1) ? 0x1 : 0x0))
  t219 = (v7249 ^ v7600)
  t220 = (v7602 * v7600)
  t221 = (v7613 >> 0x3c)
  t222 = (v7622 >> 0x20)
  t223 = (v7624 >> (zext<64>(extract<7:0>(v7615)) & 0x3f))
  t224 = (v7631 ^ v7609)
  t225 = (v7656 * v7600)
  t226 = (v7663 ^ v7336)
  t227 = (v6984 + v7667)
  t228 = (v7717 + v7709)
  t229 = (v7729 + v6971)
  t230 = (v7763 + v7761)
  t231 = (v7935 * v7937)
  t232 = -(v7943)
  t233 = (v7899 - v7939)
  t234 = zext<?>(v7979)
  t235 = concat(extract<63:8>(v7980), (((v5625 == 1) ? 0x1 : 0x0) & v5558))
  t236 = (v7989 & v7991)
  t237 = zext<?>(v8001)
  t238 = (v7993 | v8002)
  t239 = (v8015 * v7873)
  t240 = (v8026 * v7873)
  t241 = (v8022 + v8046)
  t242 = (v8028 + v8046)
  t243 = (v8187 - v8189)
  t244 = zext<?>(v8257)
  t245 = zext<?>(v8265)
  t246 = (v8291 * v8273)
  t247 = (v8293 + v8189)
  t248 = zext<?>(v8322)
  t249 = zext<?>(v8330)
  t250 = zext<?>(v8365)
  t251 = (v8320 >> 0x19)
  t252 = zext<?>(v8411)
  t253 = zext<?>(v8414)
  t254 = concat(0x0, (((~(v8431) & ~(v8435)) == 1) ? 0x1 : 0x0))
  t255 = concat(0x0, (((~(v8448) & ~(v8452)) == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v8456)
  t257 = zext<?>(v8467)
  t258 = zext<?>(v8475)
  t259 = zext<?>(v8484)
  t260 = zext<?>(v8493)
  t261 = (v8485 << 0x19)
  t262 = (v8522 >> 0x32)
  t263 = zext<?>(v8533)
  t264 = concat(0x0, (((~(v8550) & ~(v8554)) == 1) ? 0x1 : 0x0))
  t265 = zext<?>(v8558)
  t266 = concat(0x0, ((v8579 == 1) ? 0x1 : 0x0))
  t267 = zext<?>(v8583)
  t268 = zext<?>(v8591)
  t269 = concat(0x0, (((~(v8608) & ~(v8612)) == 1) ? 0x1 : 0x0))
  t270 = zext<?>(v8616)
  t271 = zext<?>(v8625)
  t272 = concat(0x0, ((v8646 == 1) ? 0x1 : 0x0))
  t273 = zext<?>(v8650)
  t274 = zext<?>(v8658)
  t275 = zext<?>(v8666)
  t276 = zext<?>(v8675)
  t277 = zext<?>(v8684)
  t278 = zext<?>(v8693)
  t279 = (v8508 & v8702)
  t280 = (v8694 << 0x32)
  t281 = (v8704 | v8711)
  t282 = (v8725 - v8718)
  t283 = (v8746 * v8727)
  t284 = zext<?>(v8778)
  t285 = (v8817 >> 0x17)
  t286 = zext<?>(v8826)
  t287 = zext<?>(v8829)
  t288 = concat(0x0, (((~(v8846) & ~(v8850)) == 1) ? 0x1 : 0x0))
  t289 = concat(0x0, (((~(v8863) & ~(v8867)) == 1) ? 0x1 : 0x0))
  t290 = zext<?>(v8871)
  t291 = zext<?>(v8882)
  t292 = zext<?>(v8890)
  t293 = zext<?>(v8899)
  t294 = zext<?>(v8908)
  t295 = (v8900 << 0x17)
  t296 = (v8815 >> 0x2e)
  t297 = zext<?>(v8968)
  t298 = concat(0x0, (((~(v8985) & ~(v8989)) == 1) ? 0x1 : 0x0))
  t299 = zext<?>(v9010)
  t300 = concat(0x0, ((v9031 == 1) ? 0x1 : 0x0))
  t301 = zext<?>(v9035)
  t302 = zext<?>(v9043)
  t303 = concat(0x0, (((~(v9060) & ~(v9064)) == 1) ? 0x1 : 0x0))
  t304 = zext<?>(v9107)
  t305 = zext<?>(v9116)
  t306 = concat(0x0, ((v9137 == 1) ? 0x1 : 0x0))
  t307 = zext<?>(v9141)
  t308 = zext<?>(v9149)
  t309 = zext<?>(v9157)
  t310 = zext<?>(v9168)
  t311 = zext<?>(v9177)
  t312 = zext<?>(v9186)
  t313 = (v8923 & v9195)
  t314 = (v9187 << 0x2e)
  t315 = (v9197 | v9204)
  t316 = (v9211 - v8718)
  t317 = (v9226 + v8718)
  t318 = (v9218 - v9226)
  t319 = (v9238 - v9226)
  t320 = concat(0x0, (((v5100 == 1) ? 0x1 : 0x0) & ((v4937 == 1) ? 0x1 : 0x0)))
  t321 = concat(0x0, ((((v5100 == 1) ? 0x1 : 0x0) & ((v4937 == 1) ? 0x1 : 0x0)) & ((v5011 == 1) ? 0x1 : 0x0)))
  t322 = zext<?>(v9443)
  t323 = concat(0x0, (((((v5100 == 1) ? 0x1 : 0x0) & ((v4937 == 1) ? 0x1 : 0x0)) & ((v5011 == 1) ? 0x1 : 0x0)) & v8000))
  t324 = concat(extract<63:8>(v9455), (extract<7:0>((v9441 + v9434)) - (((((v5100 == 1) ? 0x1 : 0x0) & ((v4937 == 1) ? 0x1 : 0x0)) & ((v5011 == 1) ? 0x1 : 0x0)) & v8000)))
  t325 = concat(extract<63:8>(v9158), (((~(v9485) & ~(v9489)) == 1) ? 0x1 : 0x0))
  t326 = concat(extract<63:8>(v9158), ((((~(v9485) & ~(v9489)) == 1) ? 0x1 : 0x0) - zext<?>(v9495)))
  t327 = concat(extract<63:8>(v9158), (((((~(v9485) & ~(v9489)) == 1) ? 0x1 : 0x0) - zext<?>(v9495)) << 0x5))
  t328 = concat(extract<63:8>(v9455), ((extract<7:0>((v9441 + v9434)) - (((((v5100 == 1) ? 0x1 : 0x0) & ((v4937 == 1) ? 0x1 : 0x0)) & ((v5011 == 1) ? 0x1 : 0x0)) & v8000)) & 0x1f))
  t329 = concat(extract<63:8>(v9455), (((extract<7:0>((v9441 + v9434)) - (((((v5100 == 1) ? 0x1 : 0x0) & ((v4937 == 1) ? 0x1 : 0x0)) & ((v5011 == 1) ? 0x1 : 0x0)) & v8000)) & 0x1f) | (((((~(v9485) & ~(v9489)) == 1) ? 0x1 : 0x0) - zext<?>(v9495)) << 0x5)))
  t330 = zext<?>(v9542)
  t331 = (v9634 - v9627)
  t332 = (v9644 + v9636)
  t333 = (v9690 * v9646)
  t334 = (v9703 + v9697)
  t335 = (v9758 * v9670)
  t336 = (v9770 + v6738)
  t337 = (v9772 * v9780)
  t338 = (v9786 - v9782)
  t339 = (v9796 + v9788)
  t340 = (v9826 * v9780)
  t341 = -(v9828)
  t342 = (v9846 + v9838)
  t343 = (v9824 + v9860)
  t344 = (v9766 + v9732)
  t345 = (v9895 - v9887)
  t346 = (v9905 + v9897)
  t347 = (v9917 - v9887)
  t348 = (v9944 + v9936)
  t349 = (v9994 + v9986)
  t350 = (v10027 * v8273)
  t351 = -(v10066)
  t352 = (v10080 - v10058)
  t353 = (v10100 + v10098)
  t354 = (v10058 + v6554)
  t355 = (v10130 + v10122)
  t356 = (v10167 + v10161)
  t357 = (v10187 + v9828)
  t358 = (v10227 + v10219)
  t359 = (v10229 + v7777)
  t360 = (v10411 * v10409)
  t361 = (v10417 >> 0x20)
  t362 = (v10426 >> 0x3c)
  t363 = (v10419 >> (zext<64>(extract<7:0>(v10428)) & 0x3f))
  t364 = (v10435 ^ v10413)
  t365 = (v10444 * v10409)
  t366 = (v10451 ^ v10405)
  t367 = (v10407 << 0x30)
  t368 = (v10462 | v10301)
  t369 = (v10476 * v10455)
  t370 = -(v10478)
  t371 = (v10494 * v10455)
  t372 = (v10500 ^ v10405)
  t373 = (v10502 ^ v10496)
  t374 = (v10516 * v10455)
  t375 = (v10522 - v10518)
  t376 = extract<63:56>(v2048)
  t377 = extract<55:48>(v2048)
  t378 = extract<47:40>(v2048)
  t379 = extract<39:32>(v2048)
  t380 = extract<31:24>(v2048)
  t381 = extract<23:16>(v2048)
  t382 = extract<15:8>(v2048)
  t383 = extract<63:56>(v2050)
  t384 = extract<55:48>(v2050)
  t385 = extract<47:40>(v2050)
  t386 = extract<39:32>(v2050)
  t387 = extract<31:24>(v2050)
  t388 = extract<23:16>(v2050)
  t389 = extract<15:8>(v2050)
  t390 = extract<63:56>(v2054)
  t391 = extract<55:48>(v2054)
  t392 = extract<47:40>(v2054)
  t393 = extract<39:32>(v2054)
  t394 = extract<31:24>(v2054)
  t395 = extract<23:16>(v2054)
  t396 = extract<15:8>(v2054)
  t397 = extract<63:56>(v2058)
  t398 = extract<55:48>(v2058)
  t399 = extract<47:40>(v2058)
  t400 = extract<39:32>(v2058)
  t401 = extract<31:24>(v2058)
  t402 = extract<23:16>(v2058)
  t403 = extract<15:8>(v2058)
  t404 = extract<63:56>(v2056)
  t405 = extract<55:48>(v2056)
  t406 = extract<47:40>(v2056)
  t407 = extract<39:32>(v2056)
  t408 = extract<31:24>(v2056)
  t409 = extract<23:16>(v2056)
  t410 = extract<15:8>(v2056)
  t411 = extract<63:56>(v2051)
  t412 = extract<55:48>(v2051)
  t413 = extract<47:40>(v2051)
  t414 = extract<39:32>(v2051)
  t415 = extract<31:24>(v2051)
  t416 = extract<23:16>(v2051)
  t417 = extract<15:8>(v2051)
  t418 = extract<63:56>(v2053)
  t419 = extract<55:48>(v2053)
  t420 = extract<47:40>(v2053)
  t421 = extract<39:32>(v2053)
  t422 = extract<31:24>(v2053)
  t423 = extract<23:16>(v2053)
  t424 = extract<15:8>(v2053)
  t425 = extract<63:56>(v2055)
  t426 = extract<55:48>(v2055)
  t427 = extract<47:40>(v2055)
  t428 = extract<39:32>(v2055)
  t429 = extract<31:24>(v2055)
  t430 = extract<23:16>(v2055)
  t431 = extract<15:8>(v2055)
  t432 = extract<63:56>(v2057)
  t433 = extract<55:48>(v2057)
  t434 = extract<47:40>(v2057)
  t435 = extract<39:32>(v2057)
  t436 = extract<31:24>(v2057)
  t437 = extract<23:16>(v2057)
  t438 = extract<15:8>(v2057)
  t439 = extract<63:56>(v2403)
  t440 = extract<55:48>(v2403)
  t441 = extract<47:40>(v2403)
  t442 = extract<39:32>(v2403)
  t443 = extract<31:24>(v2403)
  t444 = extract<23:16>(v2403)
  t445 = extract<15:8>(v2403)
  t446 = extract<63:56>(v2059)
  t447 = extract<55:48>(v2059)
  t448 = extract<47:40>(v2059)
  t449 = extract<39:32>(v2059)
  t450 = extract<31:24>(v2059)
  t451 = extract<23:16>(v2059)
  t452 = extract<15:8>(v2059)
  t453 = extract<63:56>(v2049)
  t454 = extract<55:48>(v2049)
  t455 = extract<47:40>(v2049)
  t456 = extract<39:32>(v2049)
  t457 = extract<31:24>(v2049)
  t458 = extract<23:16>(v2049)
  t459 = extract<15:8>(v2049)
  t460 = extract<63:56>(v2796)
  t461 = extract<55:48>(v2796)
  t462 = extract<47:40>(v2796)
  t463 = extract<39:32>(v2796)
  t464 = extract<31:24>(v2796)
  t465 = extract<23:16>(v2796)
  t466 = extract<15:8>(v2796)
  t467 = extract<63:56>(v2883)
  t468 = extract<55:48>(v2883)
  t469 = extract<47:40>(v2883)
  t470 = extract<39:32>(v2883)
  t471 = extract<31:24>(v2883)
  t472 = extract<23:16>(v2883)
  t473 = extract<15:8>(v2883)
  t474 = extract<63:56>(v4504)
  t475 = extract<55:48>(v4504)
  t476 = extract<47:40>(v4504)
  t477 = extract<39:32>(v4504)
  t478 = extract<31:24>(v4504)
  t479 = extract<23:16>(v4504)
  t480 = extract<15:8>(v4504)
  t481 = extract<31:0>(v4579)
  t482 = (v4585 & 0x7fffff)
  t483 = (v4605 & 0x7fffff)
  t484 = extract<31:0>(v4618)
  t485 = (v4625 & 0x7fffff)
  t486 = (v4673 & 0x7fffff)
  t487 = extract<31:0>(v4706)
  t488 = (v4922 - v4929)
  t489 = ((v4937 == 1) ? 0x1 : 0x0)
  t490 = (v4996 - v5003)
  t491 = ((v5011 == 1) ? 0x1 : 0x0)
  t492 = extract<31:0>(v5013)
  t493 = (v5068 - v5085)
  t494 = (((v5011 == 1) ? 0x1 : 0x0) & ((v4937 == 1) ? 0x1 : 0x0))
  t495 = zext<?>(v5144)
  t496 = (v5145 & extract<31:0>(v5102))
  t497 = extract<63:56>(v5156)
  t498 = extract<55:48>(v5156)
  t499 = extract<47:40>(v5156)
  t500 = extract<39:32>(v5156)
  t501 = extract<31:24>(v5156)
  t502 = extract<23:16>(v5156)
  t503 = extract<15:8>(v5156)
  t504 = extract<31:0>(v5174)
  t505 = (v5178 & 0x7fffff)
  t506 = -(v5181)
  t507 = (extract<31:0>(v5191) + extract<31:0>(v5213))
  t508 = extract<31:0>(v5248)
  t509 = (v5215 & 0x7fffff)
  t510 = -(v5264)
  t511 = (extract<31:0>(v5303) & extract<31:0>(v5213))
  t512 = (v5305 | extract<31:0>(v5287))
  t513 = (v5313 + v5255)
  t514 = extract<31:0>(v5552)
  t515 = (v5610 - v5617)
  t516 = extract<31:0>(v5629)
  t517 = (v5638 & extract<31:0>(v5629))
  t518 = (v5641 | v5148)
  t519 = extract<63:56>(v5650)
  t520 = extract<55:48>(v5650)
  t521 = extract<47:40>(v5650)
  t522 = extract<39:32>(v5650)
  t523 = extract<31:24>(v5649)
  t524 = extract<23:16>(v5649)
  t525 = extract<15:8>(v5649)
  t526 = (v6537 - v6544)
  t527 = extract<63:56>(v6567)
  t528 = extract<55:48>(v6567)
  t529 = extract<47:40>(v6567)
  t530 = extract<39:32>(v6567)
  t531 = extract<31:24>(v6567)
  t532 = extract<23:16>(v6567)
  t533 = extract<15:8>(v6567)
  t534 = extract<63:56>(v6580)
  t535 = extract<55:48>(v6580)
  t536 = extract<47:40>(v6580)
  t537 = extract<39:32>(v6580)
  t538 = extract<31:24>(v6580)
  t539 = extract<23:16>(v6580)
  t540 = extract<15:8>(v6580)
  t541 = extract<63:56>(v6593)
  t542 = extract<55:48>(v6593)
  t543 = extract<47:40>(v6593)
  t544 = extract<39:32>(v6593)
  t545 = extract<31:24>(v6593)
  t546 = extract<23:16>(v6593)
  t547 = extract<15:8>(v6593)
  t548 = extract<63:56>(v6606)
  t549 = extract<55:48>(v6606)
  t550 = extract<47:40>(v6606)
  t551 = extract<39:32>(v6606)
  t552 = extract<31:24>(v6606)
  t553 = extract<23:16>(v6606)
  t554 = extract<15:8>(v6606)
  t555 = extract<63:56>(v6619)
  t556 = extract<55:48>(v6619)
  t557 = extract<47:40>(v6619)
  t558 = extract<39:32>(v6619)
  t559 = extract<31:24>(v6619)
  t560 = extract<23:16>(v6619)
  t561 = extract<15:8>(v6619)
  t562 = extract<63:56>(v6632)
  t563 = extract<55:48>(v6632)
  t564 = extract<47:40>(v6632)
  t565 = extract<39:32>(v6632)
  t566 = extract<31:24>(v6632)
  t567 = extract<23:16>(v6632)
  t568 = extract<15:8>(v6632)
  t569 = (extract<31:0>(v6668) & extract<31:0>(v6484))
  t570 = extract<63:56>(v6671)
  t571 = extract<55:48>(v6671)
  t572 = extract<47:40>(v6671)
  t573 = extract<39:32>(v6671)
  t574 = extract<31:24>(v6670)
  t575 = extract<23:16>(v6670)
  t576 = extract<15:8>(v6670)
  t577 = extract<63:56>(v6738)
  t578 = extract<55:48>(v6738)
  t579 = extract<47:40>(v6738)
  t580 = extract<39:32>(v6738)
  t581 = extract<31:24>(v6738)
  t582 = extract<23:16>(v6738)
  t583 = extract<15:8>(v6738)
  t584 = extract<63:56>(v7667)
  t585 = extract<55:48>(v7667)
  t586 = extract<47:40>(v7667)
  t587 = extract<39:32>(v7667)
  t588 = extract<31:24>(v7667)
  t589 = extract<23:16>(v7667)
  t590 = extract<15:8>(v7667)
  t591 = extract<63:56>(v7777)
  t592 = extract<55:48>(v7777)
  t593 = extract<47:40>(v7777)
  t594 = extract<39:32>(v7777)
  t595 = extract<31:24>(v7777)
  t596 = extract<23:16>(v7777)
  t597 = extract<15:8>(v7777)
  t598 = (((v5625 == 1) ? 0x1 : 0x0) & v5558)
  t599 = zext<?>(v8000)
  t600 = extract<63:56>(v8002)
  t601 = extract<55:48>(v8002)
  t602 = extract<47:40>(v8002)
  t603 = extract<39:32>(v8002)
  t604 = extract<31:24>(v8001)
  t605 = extract<23:16>(v8001)
  t606 = extract<15:8>(v8001)
  t607 = extract<63:56>(v8237)
  t608 = extract<55:48>(v8237)
  t609 = extract<47:40>(v8237)
  t610 = extract<39:32>(v8237)
  t611 = (0x8b & v6670)
  t612 = (v8257 & 0x1)
  t613 = extract<63:56>(v8273)
  t614 = extract<55:48>(v8273)
  t615 = extract<47:40>(v8273)
  t616 = extract<39:32>(v8273)
  t617 = extract<31:24>(v8265)
  t618 = extract<23:16>(v8265)
  t619 = extract<15:8>(v8265)
  t620 = extract<63:56>(v8297)
  t621 = extract<55:48>(v8297)
  t622 = extract<47:40>(v8297)
  t623 = extract<39:32>(v8297)
  t624 = extract<31:24>(v8297)
  t625 = extract<23:16>(v8297)
  t626 = extract<15:8>(v8297)
  t627 = extract<31:0>(v8320)
  t628 = extract<31:24>(v8320)
  t629 = extract<23:16>(v8320)
  t630 = extract<15:8>(v8320)
  t631 = (v8330 & 0x1ffffff)
  t632 = extract<31:0>(v8384)
  t633 = -(v8365)
  t634 = (v8411 + extract<31:0>(v8437))
  t635 = (v8456 & 0x1ffffff)
  t636 = (v8456 - v8414)
  t637 = (v8475 - extract<31:0>(v8454))
  t638 = (0x1ffffff & v8484)
  t639 = extract<31:0>(v8524)
  t640 = -(v8467)
  t641 = (extract<31:0>(v8384) + extract<31:0>(v8437))
  t642 = (v8558 & 0x1ffffff)
  t643 = (extract<31:0>(v8581) & extract<31:0>(v8437))
  t644 = (v8583 | extract<31:0>(v8556))
  t645 = (v8493 - v8467)
  t646 = (v8414 + extract<31:0>(v8454))
  t647 = -(v8616)
  t648 = (v8625 & 0x1ffffff)
  t649 = (extract<31:0>(v8648) & extract<31:0>(v8454))
  t650 = (v8650 | extract<31:0>(v8614))
  t651 = (v8658 + v8533)
  t652 = (v8675 + v8591)
  t653 = (v8684 - v8666)
  t654 = extract<63:56>(v8727)
  t655 = extract<55:48>(v8727)
  t656 = extract<47:40>(v8727)
  t657 = extract<39:32>(v8727)
  t658 = extract<31:24>(v8727)
  t659 = extract<23:16>(v8727)
  t660 = extract<15:8>(v8727)
  t661 = extract<63:56>(v8748)
  t662 = extract<55:48>(v8748)
  t663 = extract<47:40>(v8748)
  t664 = extract<39:32>(v8748)
  t665 = extract<31:24>(v8748)
  t666 = extract<23:16>(v8748)
  t667 = extract<15:8>(v8748)
  t668 = (v8330 & 0x7fffff)
  t669 = extract<31:0>(v8819)
  t670 = -(v8778)
  t671 = (v8826 + extract<31:0>(v8852))
  t672 = (v8871 & 0x7fffff)
  t673 = (v8871 - v8829)
  t674 = (v8890 - extract<31:0>(v8869))
  t675 = (0x7fffff & v8899)
  t676 = extract<63:56>(v8930)
  t677 = extract<55:48>(v8930)
  t678 = extract<47:40>(v8930)
  t679 = extract<39:32>(v8930)
  t680 = extract<31:24>(v8930)
  t681 = extract<23:16>(v8930)
  t682 = extract<15:8>(v8930)
  t683 = extract<31:0>(v8930)
  t684 = -(v8882)
  t685 = (extract<31:0>(v8819) + extract<31:0>(v8852))
  t686 = (v9010 & 0x7fffff)
  t687 = (extract<31:0>(v9033) & extract<31:0>(v8852))
  t688 = (v9035 | extract<31:0>(v8991))
  t689 = (v8908 - v8882)
  t690 = extract<63:56>(v9068)
  t691 = extract<55:48>(v9068)
  t692 = extract<47:40>(v9068)
  t693 = extract<39:32>(v9068)
  t694 = extract<31:24>(v9068)
  t695 = extract<23:16>(v9068)
  t696 = extract<15:8>(v9068)
  t697 = extract<63:56>(v8168)
  t698 = extract<55:48>(v8168)
  t699 = extract<47:40>(v8168)
  t700 = extract<39:32>(v8168)
  t701 = extract<31:24>(v8168)
  t702 = extract<23:16>(v8168)
  t703 = extract<15:8>(v8168)
  t704 = extract<63:56>(v9092)
  t705 = extract<55:48>(v9092)
  t706 = extract<47:40>(v9092)
  t707 = extract<39:32>(v9092)
  t708 = extract<31:24>(v9092)
  t709 = extract<23:16>(v9092)
  t710 = extract<15:8>(v9092)
  t711 = (v8829 + extract<31:0>(v8869))
  t712 = -(v9107)
  t713 = (v9116 & 0x7fffff)
  t714 = (extract<31:0>(v9139) & extract<31:0>(v8869))
  t715 = (v9141 | extract<31:0>(v9105))
  t716 = (v9149 + v8968)
  t717 = (v9168 + v9043)
  t718 = (v9177 - v9157)
  t719 = extract<63:56>(v9276)
  t720 = extract<55:48>(v9276)
  t721 = extract<47:40>(v9276)
  t722 = extract<39:32>(v9276)
  t723 = extract<31:24>(v9276)
  t724 = extract<23:16>(v9276)
  t725 = extract<15:8>(v9276)
  t726 = extract<31:0>((v9441 + v9434))
  t727 = (v8000 - extract<7:0>((v9441 + v9434)))
  t728 = (extract<7:0>((v9441 + v9434)) - (extract<7:0>((v9441 + v9434)) - (((((v5100 == 1) ? 0x1 : 0x0) & ((v4937 == 1) ? 0x1 : 0x0)) & ((v5011 == 1) ? 0x1 : 0x0)) & v8000)))
  t729 = (((extract<7:0>((v9441 + v9434)) - (((((v5100 == 1) ? 0x1 : 0x0) & ((v4937 == 1) ? 0x1 : 0x0)) & ((v5011 == 1) ? 0x1 : 0x0)) & v8000)) & 0x1f) | (((((~(v9485) & ~(v9489)) == 1) ? 0x1 : 0x0) - zext<?>(v9495)) << 0x5))
  t730 = zext<?>(v9541)
  t731 = extract<63:56>(v9711)
  t732 = extract<55:48>(v9711)
  t733 = extract<47:40>(v9711)
  t734 = extract<39:32>(v9711)
  t735 = extract<31:24>(v9711)
  t736 = extract<23:16>(v9711)
  t737 = extract<15:8>(v9711)
  t738 = extract<63:56>(v10004)
  t739 = extract<55:48>(v10004)
  t740 = extract<47:40>(v10004)
  t741 = extract<39:32>(v10004)
  t742 = extract<31:24>(v10004)
  t743 = extract<23:16>(v10004)
  t744 = extract<15:8>(v10004)
  t745 = extract<63:56>(v10039)
  t746 = extract<55:48>(v10039)
  t747 = extract<47:40>(v10039)
  t748 = extract<39:32>(v10039)
  t749 = extract<31:24>(v10039)
  t750 = extract<23:16>(v10039)
  t751 = extract<15:8>(v10039)
  t752 = extract<63:56>(v10140)
  t753 = extract<55:48>(v10140)
  t754 = extract<47:40>(v10140)
  t755 = extract<39:32>(v10140)
  t756 = extract<31:24>(v10140)
  t757 = extract<23:16>(v10140)
  t758 = extract<15:8>(v10140)
  t759 = extract<63:56>(v10283)
  t760 = extract<55:48>(v10283)
  t761 = extract<47:40>(v10283)
  t762 = extract<39:32>(v10283)
  t763 = extract<31:24>(v10283)
  t764 = extract<23:16>(v10283)
  t765 = extract<15:8>(v10283)
  t766 = extract<63:56>(v10291)
  t767 = extract<55:48>(v10291)
  t768 = extract<47:40>(v10291)
  t769 = extract<39:32>(v10291)
  t770 = extract<31:24>(v10291)
  t771 = extract<23:16>(v10291)
  t772 = extract<15:8>(v10291)
  t773 = extract<63:56>(v10323)
  t774 = extract<55:48>(v10323)
  t775 = extract<47:40>(v10323)
  t776 = extract<39:32>(v10323)
  t777 = extract<31:24>(v10323)
  t778 = extract<23:16>(v10323)
  t779 = extract<15:8>(v10323)
  t780 = extract<63:56>(v10321)
  t781 = extract<55:48>(v10321)
  t782 = extract<47:40>(v10321)
  t783 = extract<39:32>(v10321)
  t784 = extract<31:24>(v10321)
  t785 = extract<23:16>(v10321)
  t786 = extract<15:8>(v10321)
  t787 = extract<7:0>(v10469)
  t788 = (0x2 * extract<7:0>(v10469))
  t789 = (0x3 * extract<7:0>(v10469))
  t790 = (0x4 * extract<7:0>(v10469))
  t791 = (0x5 * extract<7:0>(v10469))
  t792 = (0x6 * extract<7:0>(v10469))
  t793 = (0x7 * extract<7:0>(v10469))
  t794 = (0x8 * extract<7:0>(v10469))
  t795 = (0x9 * extract<7:0>(v10469))
  t796 = (0xa * extract<7:0>(v10469))
  t797 = (0xb * extract<7:0>(v10469))
  t798 = (0xc * extract<7:0>(v10469))
  t799 = (0xd * extract<7:0>(v10469))
  t800 = (0xe * extract<7:0>(v10469))
  t801 = (0xf * extract<7:0>(v10469))
  t802 = (0x10 * extract<7:0>(v10469))
  t803 = (0x11 * extract<7:0>(v10469))
  t804 = (0x12 * extract<7:0>(v10469))
  t805 = (0x13 * extract<7:0>(v10469))
  t806 = (0x14 * extract<7:0>(v10469))
  t807 = (0x15 * extract<7:0>(v10469))
  t808 = (0x16 * extract<7:0>(v10469))
  t809 = (0x17 * extract<7:0>(v10469))
  t810 = (0x18 * extract<7:0>(v10469))
  t811 = (0x19 * extract<7:0>(v10469))
  t812 = (0x1a * extract<7:0>(v10469))
  t813 = (0x1b * extract<7:0>(v10469))
  t814 = (0x1c * extract<7:0>(v10469))
  t815 = (0x1d * extract<7:0>(v10469))
  t816 = (0x1e * extract<7:0>(v10469))
  t817 = (0x1f * extract<7:0>(v10469))
  t818 = (0x20 * extract<7:0>(v10469))
  t819 = (0x21 * extract<7:0>(v10469))
  t820 = (0x22 * extract<7:0>(v10469))
  t821 = (0x23 * extract<7:0>(v10469))
  t822 = (0x24 * extract<7:0>(v10469))
  t823 = (0x25 * extract<7:0>(v10469))
  t824 = (0x26 * extract<7:0>(v10469))
  t825 = (0x27 * extract<7:0>(v10469))
  t826 = (0x28 * extract<7:0>(v10469))
  t827 = (0x29 * extract<7:0>(v10469))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421415e8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142326f3d: mov rbp, rsp
    rbp = v2770;

    // 0x142326f47: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142326f4f: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x142326f57: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x142326f66: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x142326fb2: mov r9, rcx
    r9 = v2796;

    // 0x142326fb5: and r9, rax
    r9 = t1;

    // 0x142326fbf: mov rsi, r13
    rsi = v2794;

    // 0x142326fc5: mov r8, r9
    r8 = v2883;

    // 0x142326fc8: mov rbx, r9
    rbx = v2883;

    // 0x142326fd3: mov r15, rsi
    r15 = v2903;

    // 0x142326fe5: mov r9, rcx
    r9 = v2796;

    // 0x142326fe8: shr r9, 0x1d
    r9 = t2;

    // 0x142326fec: and r9, rax
    r9 = t3;

    // 0x142326fef: mov rsi, r12
    rsi = v2673;

    // 0x142326ff6: mov r12, rbx
    r12 = v2912;

    // 0x142326ffd: mov rax, r12
    rax = v2998;

    // 0x142327004: mov r14, r9
    r14 = v2976;

    // 0x14232700b: mov rcx, r14
    rcx = v3013;

    // 0x142327012: add rcx, r8
    rcx = v2925;

    // 0x142327015: mov rbx, rcx
    rbx = v3026;

    // 0x142327018: add rcx, rax
    rcx = v3004;

    // 0x14232701b: mov rax, rcx
    rax = v3036;

    // 0x142327092: mov rbx, rdx
    rbx = v3150;

    // 0x1423270de: mov r13, qword ptr [rbp - 0xd0]
    r13 = v2796;

    // 0x1423270e5: mov rcx, r13
    rcx = v3347;

    // 0x1423270e8: shr rcx, 0x3a
    rcx = t4;

    // 0x1423270f1: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2794;

    // 0x142327101: mov rbx, r15
    rbx = v3174;

    // 0x142327112: mov r8, qword ptr [rbp - 0x70]
    r8 = v3156;

    // 0x14232711e: add rdi, rcx
    rdi = v3358;

    // 0x142327121: add rdi, r9
    rdi = v3343;

    // 0x142327124: add rdi, r14
    rdi = v3384;

    // 0x142327127: add rdi, r12
    rdi = v3391;

    // 0x142327160: mov rax, r10
    rax = v3524;

    // 0x14232716a: mov rcx, rax
    rcx = v3542;

    // 0x142327171: mov rdx, rax
    rdx = v3542;

    // 0x142327188: mov r8, r10
    r8 = v3524;

    // 0x142327192: mov rcx, r8
    rcx = v3589;

    // 0x142327199: mov rax, r8
    rax = v3589;

    // 0x1423271d3: mov rsi, r10
    rsi = v3524;

    // 0x1423271dd: mov rcx, rsi
    rcx = v3667;

    // 0x1423271e4: mov rdi, rsi
    rdi = v3667;

    // 0x142327221: mov rcx, r10
    rcx = v3739;

    // 0x142327228: mov rsi, r10
    rsi = v3739;

    // 0x142327273: mov rax, qword ptr [rbp - 0x100]
    rax = v3036;

    // 0x142327281: mov rsi, r11
    rsi = v3821;

    // 0x142327295: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3212;

    // 0x14232729d: mov r10, rcx
    r10 = v3900;

    // 0x1423272e2: mov rdi, r9
    rdi = v4025;

    // 0x1423272ec: mov rcx, rdi
    rcx = v4043;

    // 0x1423272f3: mov rax, rdi
    rax = v4043;

    // 0x14232730e: mov r8, r9
    r8 = v4025;

    // 0x142327318: mov rcx, r8
    rcx = v4094;

    // 0x14232731f: mov rsi, r8
    rsi = v4094;

    // 0x14232733d: mov r8, r9
    r8 = v4025;

    // 0x142327347: mov rcx, r8
    rcx = v4152;

    // 0x14232734e: mov r10, r8
    r10 = v4152;

    // 0x14232739f: mov rcx, r9
    rcx = v4251;

    // 0x1423273a6: mov rdi, r9
    rdi = v4251;

    // 0x1423273e0: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3079;

    // 0x1423273e4: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3100;

    // 0x1423273fd: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2809;

    // 0x142327433: mov rax, rdx
    rax = v4346;

    // 0x14232746e: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2794;

    // 0x142327475: mov rcx, rdx
    rcx = v4491;

    // 0x14232747b: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2673;

    // 0x14232747f: mov rdi, qword ptr [rsi + 0x120]
    rdi = v2057;

    // 0x142327486: and rax, rdi
    rax = t5;

    // 0x14232748d: mov rcx, rdi
    rcx = v4504;

    // 0x142327497: shr rcx, 0x24
    rcx = t6;

    // 0x14232749e: mov rsi, rdx
    rsi = v4491;

    // 0x1423274ae: add rsi, rax
    rsi = v4513;

    // 0x1423274b1: mov rax, r10
    rax = v4481;

    // 0x1423274b4: imul rax, r13
    rax = t7;

    // 0x1423274bd: mov r15d, eax
    r15 = t8;

    // 0x1423274c0: and r15d, edi
    r15 = t9;

    // 0x1423274c9: lea r9d, [rsi + rax]
    r9 = t10;

    // 0x1423274cd: and r9d, edi
    r9 = t11;

    // 0x1423274d0: mov r12, rax
    r12 = v4579;

    // 0x1423274d3: shr r12, 0x17
    r12 = t12;

    // 0x1423274d7: mov r11d, r12d
    r11 = t13;

    // 0x1423274da: and r11d, edi
    r11 = t14;

    // 0x1423274dd: mov rbx, rsi
    rbx = v4569;

    // 0x1423274f6: add r12d, r13d
    r12 = t15;

    // 0x1423274f9: mov ecx, r12d
    rcx = t15;

    // 0x1423274fc: shl r12, 0x17
    r12 = t16;

    // 0x142327500: or r9, r12
    r9 = t17;

    // 0x142327503: and ecx, edi
    rcx = t18;

    // 0x142327505: shr rax, 0x2e
    rax = t19;

    // 0x142327509: mov r15, rsi
    r15 = v4569;

    // 0x142327517: add eax, r15d
    rax = t20;

    // 0x142327535: add ecx, eax
    rcx = t20;

    // 0x142327537: shl rcx, 0x2e
    rcx = t21;

    // 0x142327545: and r9, rax
    r9 = t22;

    // 0x142327548: or r9, rcx
    r9 = t23;

    // 0x142327555: mov rdx, r9
    rdx = v4813;

    // 0x142327558: xor rdx, r11
    rdx = t24;

    // 0x14232755b: imul rdx, r11
    rdx = t25;

    // 0x14232755f: mov rcx, rdx
    rcx = v4831;

    // 0x142327562: shr rcx, 0x3c
    rcx = t26;

    // 0x142327566: mov rax, rdx
    rax = v4831;

    // 0x142327569: shr rax, 0x20
    rax = t27;

    // 0x14232756d: shr rax, cl
    rax = t28;

    // 0x142327570: xor rax, rdx
    rax = t29;

    // 0x14232757d: mov r12, r9
    r12 = v4813;

    // 0x142327580: xor r12, rdx
    r12 = t30;

    // 0x142327583: imul r12, rdx
    r12 = t31;

    // 0x142327587: mov rcx, r12
    rcx = v4878;

    // 0x14232758a: shr rcx, 0x3c
    rcx = t32;

    // 0x14232758e: mov r13, r12
    r13 = v4878;

    // 0x142327591: shr r13, 0x20
    r13 = t33;

    // 0x142327595: shr r13, cl
    r13 = t34;

    // 0x142327598: imul rax, r11
    rax = t35;

    // 0x14232759c: xor r13, r12
    r13 = t36;

    // 0x14232759f: imul r13, rdx
    r13 = t37;

    // 0x1423275a3: xor r13, rax
    r13 = t38;

    // 0x1423275b3: sete r13b
    r13 = t39;

    // 0x1423275c5: mov r11, r9
    r11 = v4813;

    // 0x1423275c8: xor r11, rdx
    r11 = t40;

    // 0x1423275cb: imul r11, rdx
    r11 = t41;

    // 0x1423275cf: mov rcx, r11
    rcx = v4956;

    // 0x1423275d2: shr rcx, 0x3c
    rcx = t42;

    // 0x1423275d6: mov r12, r11
    r12 = v4956;

    // 0x1423275d9: shr r12, 0x20
    r12 = t43;

    // 0x1423275dd: shr r12, cl
    r12 = t44;

    // 0x1423275e0: xor r12, r11
    r12 = t45;

    // 0x1423275e3: imul r12, rdx
    r12 = t46;

    // 0x1423275e7: xor r12, rax
    r12 = t47;

    // 0x1423275f7: sete r12b
    r12 = t48;

    // 0x142327609: xor r9, rdx
    r9 = t49;

    // 0x14232760c: imul r9, rdx
    r9 = t50;

    // 0x142327610: mov rcx, r9
    rcx = v5028;

    // 0x142327613: shr rcx, 0x3c
    rcx = t51;

    // 0x142327617: mov r11, r9
    r11 = v5028;

    // 0x14232761a: shr r11, 0x20
    r11 = t52;

    // 0x14232761e: shr r11, cl
    r11 = t53;

    // 0x142327621: xor r11, r9
    r11 = t54;

    // 0x142327624: imul r11, rdx
    r11 = t55;

    // 0x142327628: xor r11, rax
    r11 = t56;

    // 0x14232762b: mov eax, r12d
    rax = t57;

    // 0x14232762e: and al, r13b
    rax = t58;

    // 0x142327640: sete dl
    rdx = t59;

    // 0x142327654: mov r13, qword ptr [rbp - 0x58]
    r13 = v2809;

    // 0x14232766c: movzx r12d, al
    r12 = t60;

    // 0x142327670: and r12d, edx
    r12 = t61;

    // 0x142327673: xor r9, qword ptr [rbp - 0xd0]
    r9 = t62;

    // 0x142327681: imul r10, r9
    r10 = t63;

    // 0x142327685: lea r9d, [r10 + rsi]
    r9 = t64;

    // 0x142327689: and r9d, edi
    r9 = t65;

    // 0x14232768c: mov rcx, r10
    rcx = v5174;

    // 0x14232768f: shr rcx, 0x17
    rcx = t66;

    // 0x142327698: seta al
    rax = t67;

    // 0x14232769b: add ecx, eax
    rcx = t68;

    // 0x14232769d: add ebx, ecx
    rbx = t68;

    // 0x14232769f: mov edx, ebx
    rdx = t68;

    // 0x1423276a1: shl rbx, 0x17
    rbx = t69;

    // 0x1423276a5: or r9, rbx
    r9 = t70;

    // 0x1423276a8: shr r10, 0x2e
    r10 = t71;

    // 0x1423276ac: add r10d, r15d
    r10 = t72;

    // 0x1423276af: and edx, edi
    rdx = t73;

    // 0x1423276b6: seta bl
    rbx = t74;

    // 0x1423276c1: sete dl
    rdx = t75;

    // 0x1423276c4: and edx, eax
    rdx = t76;

    // 0x1423276c6: or edx, ebx
    rdx = t77;

    // 0x1423276c8: add edx, r10d
    rdx = t78;

    // 0x1423276cb: shl rdx, 0x2e
    rdx = t79;

    // 0x1423276d9: and r9, rax
    r9 = t80;

    // 0x1423276dc: or r9, rdx
    r9 = t81;

    // 0x1423276e9: mov rdi, r9
    rdi = v5346;

    // 0x1423276ec: xor rdi, rdx
    rdi = t82;

    // 0x1423276ef: imul rdi, rdx
    rdi = t83;

    // 0x1423276f3: mov rcx, rdi
    rcx = v5364;

    // 0x1423276f6: shr rcx, 0x3c
    rcx = t84;

    // 0x1423276fa: mov rax, rdi
    rax = v5364;

    // 0x1423276fd: shr rax, 0x20
    rax = t85;

    // 0x142327701: shr rax, cl
    rax = t86;

    // 0x142327704: xor rax, rdi
    rax = t87;

    // 0x142327707: imul rax, rdx
    rax = t88;

    // 0x142327715: mov r10, r9
    r10 = v5346;

    // 0x142327718: xor r10, rdx
    r10 = t89;

    // 0x14232771b: imul r10, rdx
    r10 = t90;

    // 0x14232771f: mov rcx, r10
    rcx = v5415;

    // 0x142327722: shr rcx, 0x3c
    rcx = t91;

    // 0x142327726: mov rdi, r10
    rdi = v5415;

    // 0x142327729: shr rdi, 0x20
    rdi = t92;

    // 0x14232772d: shr rdi, cl
    rdi = t93;

    // 0x142327730: xor rdi, r10
    rdi = t94;

    // 0x142327733: imul rdi, rdx
    rdi = t95;

    // 0x142327737: xor rdi, rax
    rdi = t96;

    // 0x142327744: mov r10, r9
    r10 = v5346;

    // 0x142327747: xor r10, rdx
    r10 = t97;

    // 0x14232774a: imul r10, rdx
    r10 = t98;

    // 0x14232774e: mov rcx, r10
    rcx = v5473;

    // 0x142327751: shr rcx, 0x3c
    rcx = t99;

    // 0x142327755: mov r11, r10
    r11 = v5473;

    // 0x142327758: shr r11, 0x20
    r11 = t100;

    // 0x14232775c: shr r11, cl
    r11 = t101;

    // 0x142327769: xor rcx, rdi
    rcx = t102;

    // 0x14232776c: xor r11, r10
    r11 = t103;

    // 0x14232776f: imul r11, rdx
    r11 = t104;

    // 0x142327773: xor r11, rax
    r11 = t105;

    // 0x142327780: xor rdx, r11
    rdx = t106;

    // 0x142327785: or rdx, rcx
    rdx = t107;

    // 0x142327788: sete sil
    rsi = t108;

    // 0x14232779c: xor r9, rdx
    r9 = t109;

    // 0x14232779f: imul r9, rdx
    r9 = t110;

    // 0x1423277a3: mov rcx, r9
    rcx = v5570;

    // 0x1423277a6: shr rcx, 0x3c
    rcx = t111;

    // 0x1423277aa: mov rdi, r9
    rdi = v5570;

    // 0x1423277ad: shr rdi, 0x20
    rdi = t112;

    // 0x1423277b1: shr rdi, cl
    rdi = t113;

    // 0x1423277b4: xor rdi, r9
    rdi = t114;

    // 0x1423277b7: imul rdi, rdx
    rdi = t115;

    // 0x1423277bb: xor rdi, rax
    rdi = t116;

    // 0x1423277d0: sete cl
    rcx = t117;

    // 0x1423277d9: mov eax, esi
    rax = t118;

    // 0x1423277db: and eax, ecx
    rax = t119;

    // 0x1423277dd: or eax, r12d
    rax = t120;

    // 0x1423277e4: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4451;

    // 0x1423277e8: imul rdx, rax
    rdx = t121;

    // 0x1423277f6: add rcx, rdx
    rcx = t122;

    // 0x1423277f9: mov r15, qword ptr [rbp - 0x18]
    r15 = v3059;

    // 0x1423277fd: mov r10, qword ptr [rbp - 0x30]
    r10 = v4358;

    // 0x142327801: add r15, r10
    r15 = v5684;

    // 0x142327804: mov rax, qword ptr [rbp - 0x10]
    rax = v4421;

    // 0x14232780b: mov r11, r15
    r11 = v5688;

    // 0x14232780e: add rcx, rax
    rcx = t123;

    // 0x142327828: mov rbx, rdx
    rbx = v5737;

    // 0x14232783c: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x142327840: mov rax, qword ptr [rax + 0xa8]
    rax = v2315;

    // 0x142327870: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2792;

    // 0x142327877: mov r9, qword ptr [rbp - 0x20]
    r9 = v3100;

    // 0x14232787e: sub r9, r10
    r9 = v5820;

    // 0x142327881: sub r9, rcx
    r9 = v5828;

    // 0x142327887: add r11, rcx
    r11 = v5844;

    // 0x14232788e: add r11, r9
    r11 = v5852;

    // 0x1423278bc: mov r11, qword ptr [rbp - 0x40]
    r11 = v3079;

    // 0x1423278c7: mov rbx, r11
    rbx = v5915;

    // 0x1423278d7: mov rax, qword ptr [rbp - 0x38]
    rax = v5650;

    // 0x1423278db: imul r11, rax
    r11 = t124;

    // 0x1423278e9: add rbx, r11
    rbx = t125;

    // 0x1423278ec: mov r11, qword ptr [rbp - 0x50]
    r11 = v4328;

    // 0x1423278f4: add r14, r10
    r14 = v5885;

    // 0x1423278fa: add rbx, r9
    rbx = t126;

    // 0x142327900: sub rcx, r10
    rcx = v5981;

    // 0x142327903: mov r10, qword ptr [rbp - 0x28]
    r10 = v4406;

    // 0x14232790b: sub rcx, rbx
    rcx = v5989;

    // 0x142327911: add r14, rbx
    r14 = v6011;

    // 0x142327914: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5737;

    // 0x14232791c: add r14, rcx
    r14 = v6019;

    // 0x14232793c: imul rsi, rax
    rsi = t127;

    // 0x14232794a: add r9, rsi
    r9 = t128;

    // 0x142327951: add r15, r8
    r15 = v5754;

    // 0x142327957: add r9, rcx
    r9 = t129;

    // 0x14232795a: mov rax, qword ptr [rbp - 0x10]
    rax = v5763;

    // 0x142327961: sub rdx, r8
    rdx = v6112;

    // 0x14232796b: mov r12, r10
    r12 = v5997;

    // 0x14232796e: sub rdx, r9
    rdx = v6120;

    // 0x142327971: add r15, r9
    r15 = v6128;

    // 0x142327978: add r15, rdx
    r15 = v6150;

    // 0x1423279bd: mov rax, rdx
    rax = v6227;

    // 0x1423279c0: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2673;

    // 0x1423279c4: mov rdx, qword ptr [rbx + 0x50]
    rdx = v2054;

    // 0x1423279d2: mov r9, rdx
    r9 = v6239;

    // 0x1423279d5: xor r9, r8
    r9 = t130;

    // 0x1423279d8: imul r9, r8
    r9 = t131;

    // 0x1423279dc: mov rcx, r9
    rcx = v6252;

    // 0x1423279df: shr rcx, 0x3c
    rcx = t132;

    // 0x1423279e3: mov rsi, r9
    rsi = v6252;

    // 0x1423279e6: shr rsi, 0x20
    rsi = t133;

    // 0x1423279ea: shr rsi, cl
    rsi = t134;

    // 0x1423279f1: add rax, rdi
    rax = v6235;

    // 0x1423279fb: xor rsi, r9
    rsi = t135;

    // 0x1423279fe: imul rsi, r8
    rsi = t136;

    // 0x142327a0c: mov r9, rdx
    r9 = v6239;

    // 0x142327a0f: xor r9, r8
    r9 = t137;

    // 0x142327a12: imul r9, r8
    r9 = t138;

    // 0x142327a16: mov rcx, r9
    rcx = v6326;

    // 0x142327a19: shr rcx, 0x3c
    rcx = t139;

    // 0x142327a1d: mov rdi, r9
    rdi = v6326;

    // 0x142327a20: shr rdi, 0x20
    rdi = t140;

    // 0x142327a24: shr rdi, cl
    rdi = t141;

    // 0x142327a27: xor rdi, r9
    rdi = t142;

    // 0x142327a2a: imul rdi, r8
    rdi = t143;

    // 0x142327a2e: xor rdi, rsi
    rdi = t144;

    // 0x142327a3b: mov r9, rdx
    r9 = v6239;

    // 0x142327a3e: xor r9, r8
    r9 = t145;

    // 0x142327a41: imul r9, r8
    r9 = t146;

    // 0x142327a45: mov rcx, r9
    rcx = v6384;

    // 0x142327a48: shr rcx, 0x3c
    rcx = t147;

    // 0x142327a4c: mov r10, r9
    r10 = v6384;

    // 0x142327a4f: shr r10, 0x20
    r10 = t148;

    // 0x142327a53: shr r10, cl
    r10 = t149;

    // 0x142327a60: xor rcx, rdi
    rcx = t150;

    // 0x142327a63: xor r10, r9
    r10 = t151;

    // 0x142327a66: imul r10, r8
    r10 = t152;

    // 0x142327a6a: xor r10, rsi
    r10 = t153;

    // 0x142327a77: xor r8, r10
    r8 = t154;

    // 0x142327a84: mov r10, r11
    r10 = v5951;

    // 0x142327a87: mov rax, r11
    rax = v5951;

    // 0x142327a97: or r8, rcx
    r8 = t155;

    // 0x142327a9a: sete dil
    rdi = t156;

    // 0x142327aa8: mov r9, rdx
    r9 = v6239;

    // 0x142327aab: xor r9, r8
    r9 = t157;

    // 0x142327aae: imul r9, r8
    r9 = t158;

    // 0x142327ab2: mov rcx, r9
    rcx = v6497;

    // 0x142327ab5: shr rcx, 0x3c
    rcx = t159;

    // 0x142327ab9: mov r11, r9
    r11 = v6497;

    // 0x142327abc: shr r11, 0x20
    r11 = t160;

    // 0x142327ac0: shr r11, cl
    r11 = t161;

    // 0x142327ac3: xor r11, r9
    r11 = t162;

    // 0x142327ac6: imul r11, r8
    r11 = t163;

    // 0x142327aca: xor r11, rsi
    r11 = t164;

    // 0x142327ada: mov r8, qword ptr [rbx]
    r8 = v2710;

    // 0x142327ae1: mov rcx, qword ptr [rbx + 8]
    rcx = v2048;

    // 0x142327aec: mov rcx, qword ptr [rbx + 0x30]
    rcx = v2050;

    // 0x142327af4: mov rcx, qword ptr [rbx + 0x88]
    rcx = v2058;

    // 0x142327aff: mov rcx, qword ptr [rbx + 0xe8]
    rcx = v2051;

    // 0x142327b0a: mov rcx, qword ptr [rbx + 0x158]
    rcx = v2059;

    // 0x142327b18: mov r8, qword ptr [rbx + 0x170]
    r8 = v2049;

    // 0x142327b30: mov rax, qword ptr [rbp - 0x18]
    rax = v5864;

    // 0x142327b50: sete r15b
    r15 = t165;

    // 0x142327b54: and r15d, edi
    r15 = t166;

    // 0x142327b68: xor rdx, rax
    rdx = t167;

    // 0x142327b6b: imul rdx, rax
    rdx = t168;

    // 0x142327b6f: mov rcx, rdx
    rcx = v6698;

    // 0x142327b72: shr rcx, 0x3c
    rcx = t169;

    // 0x142327b76: mov rdi, rdx
    rdi = v6698;

    // 0x142327b79: shr rdi, 0x20
    rdi = t170;

    // 0x142327b7d: shr rdi, cl
    rdi = t171;

    // 0x142327b80: xor rdi, rdx
    rdi = t172;

    // 0x142327b83: imul rdi, rax
    rdi = t173;

    // 0x142327b87: xor rdi, rsi
    rdi = t174;

    // 0x142327b8a: mov rbx, rdi
    rbx = v6738;

    // 0x142327b9e: mov rax, r9
    rax = v6664;

    // 0x142327ba1: xor rax, rsi
    rax = v6758;

    // 0x142327ba8: mov rcx, rax
    rcx = v6769;

    // 0x142327baf: mov rdx, rax
    rdx = v6769;

    // 0x142327bc6: mov r8, r9
    r8 = v6664;

    // 0x142327bc9: xor r8, rdi
    r8 = v6805;

    // 0x142327bd0: mov rcx, r8
    rcx = v6816;

    // 0x142327bd7: mov rax, r8
    rax = v6816;

    // 0x142327bf9: mov rdi, r9
    rdi = v6664;

    // 0x142327bfc: xor rdi, rsi
    rdi = v6867;

    // 0x142327c03: mov rcx, rdi
    rcx = v6878;

    // 0x142327c0a: mov r8, rdi
    r8 = v6878;

    // 0x142327c5b: add r11, rbx
    r11 = t175;

    // 0x142327c5e: add r11, r8
    r11 = v6955;

    // 0x142327c61: imul r11, r15
    r11 = t176;

    // 0x142327c6b: sub r8, r11
    r8 = t177;

    // 0x142327c78: add r13, r8
    r13 = t178;

    // 0x142327c99: mov rdi, r9
    rdi = v6664;

    // 0x142327ca3: xor rdi, rsi
    rdi = v7028;

    // 0x142327caa: mov rcx, rdi
    rcx = v7050;

    // 0x142327cb1: mov r14, rdi
    r14 = v7050;

    // 0x142327cf0: mov rdi, r9
    rdi = v6664;

    // 0x142327cf3: xor rdi, rsi
    rdi = v7138;

    // 0x142327cfa: mov rcx, rdi
    rcx = v7149;

    // 0x142327d01: mov rbx, rdi
    rbx = v7149;

    // 0x142327d1c: lea rax, [r8 + rbx]
    rax = t179;

    // 0x142327d20: sub rax, r13
    rax = v7207;

    // 0x142327d2d: add r10, rax
    r10 = t180;

    // 0x142327d30: mov rax, qword ptr [rbp - 0x38]
    rax = v5650;

    // 0x142327d45: mov r9, qword ptr [rbp - 0x20]
    r9 = v6593;

    // 0x142327d49: mov rbx, r9
    rbx = v7249;

    // 0x142327d4c: xor rbx, rsi
    rbx = t181;

    // 0x142327d4f: imul rbx, rsi
    rbx = t182;

    // 0x142327d53: mov rcx, rbx
    rcx = v7260;

    // 0x142327d56: shr rcx, 0x3c
    rcx = t183;

    // 0x142327d5a: mov rdx, rbx
    rdx = v7260;

    // 0x142327d5d: shr rdx, 0x20
    rdx = t184;

    // 0x142327d61: shr rdx, cl
    rdx = t185;

    // 0x142327d6e: mov r15, r9
    r15 = v7249;

    // 0x142327d71: xor r15, r14
    r15 = t186;

    // 0x142327d74: imul r15, r14
    r15 = t187;

    // 0x142327d78: mov rcx, r15
    rcx = v7300;

    // 0x142327d7b: shr rcx, 0x3c
    rcx = t188;

    // 0x142327d7f: mov r12, r15
    r12 = v7300;

    // 0x142327d82: shr r12, 0x20
    r12 = t189;

    // 0x142327d86: shr r12, cl
    r12 = t190;

    // 0x142327d89: xor rdx, rbx
    rdx = t191;

    // 0x142327d8c: imul rdx, rsi
    rdx = t192;

    // 0x142327d90: xor r12, r15
    r12 = t193;

    // 0x142327d93: imul r12, r14
    r12 = t194;

    // 0x142327d97: xor r12, rdx
    r12 = t195;

    // 0x142327da4: xor rsi, r12
    rsi = t196;

    // 0x142327db1: mov r14, r9
    r14 = v7249;

    // 0x142327db4: xor r14, rbx
    r14 = t197;

    // 0x142327db7: imul r14, rbx
    r14 = t198;

    // 0x142327dbb: mov rcx, r14
    rcx = v7378;

    // 0x142327dbe: shr rcx, 0x3c
    rcx = t199;

    // 0x142327dc2: mov r12, r14
    r12 = v7378;

    // 0x142327dc5: shr r12, 0x20
    r12 = t200;

    // 0x142327dc9: shr r12, cl
    r12 = t201;

    // 0x142327dcc: xor r12, r14
    r12 = t202;

    // 0x142327dcf: imul r12, rbx
    r12 = t203;

    // 0x142327dd3: xor r12, rdx
    r12 = t204;

    // 0x142327de0: xor r15, r12
    r15 = t205;

    // 0x142327ded: mov r14, r9
    r14 = v7249;

    // 0x142327df0: xor r14, rbx
    r14 = t206;

    // 0x142327df3: imul r14, rbx
    r14 = t207;

    // 0x142327df7: mov rcx, r14
    rcx = v7445;

    // 0x142327dfa: shr rcx, 0x3c
    rcx = t208;

    // 0x142327dfe: mov r12, r14
    r12 = v7445;

    // 0x142327e01: shr r12, 0x20
    r12 = t209;

    // 0x142327e05: shr r12, cl
    r12 = t210;

    // 0x142327e08: or r15, rsi
    r15 = t211;

    // 0x142327e0b: xor r12, r14
    r12 = t212;

    // 0x142327e0e: imul r12, rbx
    r12 = t213;

    // 0x142327e12: xor r12, rdx
    r12 = t214;

    // 0x142327e1f: xor rcx, r12
    rcx = t215;

    // 0x142327e27: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5737;

    // 0x142327e3a: mov r14, rax
    r14 = v7229;

    // 0x142327e3d: or r14, rsi
    r14 = v7523;

    // 0x142327e4b: mov r12, r8
    r12 = v6984;

    // 0x142327e4e: sub r12, rsi
    r12 = v7558;

    // 0x142327e5b: add r12, rbx
    r12 = t216;

    // 0x142327e64: or rcx, r15
    rcx = t217;

    // 0x142327e67: sete bl
    rbx = t218;

    // 0x142327e6a: mov r15, rbx
    r15 = v7596;

    // 0x142327e77: xor r9, rbx
    r9 = t219;

    // 0x142327e7a: imul r9, rbx
    r9 = t220;

    // 0x142327e7e: mov rcx, r9
    rcx = v7609;

    // 0x142327e81: shr rcx, 0x3c
    rcx = t221;

    // 0x142327e85: mov r14, r9
    r14 = v7609;

    // 0x142327e88: shr r14, 0x20
    r14 = t222;

    // 0x142327e8c: shr r14, cl
    r14 = t223;

    // 0x142327e96: xor r14, r9
    r14 = t224;

    // 0x142327e99: imul r14, rbx
    r14 = t225;

    // 0x142327e9d: xor r14, rdx
    r14 = t226;

    // 0x142327ea7: add r8, r14
    r8 = t227;

    // 0x142327eaa: sub r8, r13
    r8 = v7685;

    // 0x142327ead: sub r8, r10
    r8 = v7693;

    // 0x142327eb0: sub r8, r12
    r8 = v7701;

    // 0x142327ebd: add rax, r8
    rax = t228;

    // 0x142327ec0: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6455;

    // 0x142327ec7: add rcx, qword ptr [rbp - 0x68]
    rcx = v6554;

    // 0x142327ecb: add rcx, r11
    rcx = t229;

    // 0x142327ece: add rcx, rsi
    rcx = v7737;

    // 0x142327ed1: add rcx, r12
    rcx = v7745;

    // 0x142327ed4: mov rdx, rcx
    rdx = v7753;

    // 0x142327ee1: add rcx, rdx
    rcx = t230;

    // 0x142327ee8: add rcx, rax
    rcx = v7765;

    // 0x142327eef: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2809;

    // 0x142327efb: mov r14, qword ptr [rbp - 0x18]
    r14 = v6649;

    // 0x142327eff: mov r9, r14
    r9 = v7815;

    // 0x142327f1b: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3132;

    // 0x142327f2c: or rdi, rax
    rdi = v7846;

    // 0x142327f3d: sub rdi, r9
    rdi = v7875;

    // 0x142327f40: mov r10, qword ptr [rbp - 0x50]
    r10 = v4328;

    // 0x142327f4c: mov r13, qword ptr [rbp - 0x108]
    r13 = v6567;

    // 0x142327f53: mov rsi, r13
    rsi = v7895;

    // 0x142327f56: sub rsi, r8
    rsi = v7897;

    // 0x142327f5b: mov r11, rbx
    r11 = v7796;

    // 0x142327f64: mov rax, r14
    rax = v7815;

    // 0x142327f6a: mov r14, rsi
    r14 = v7899;

    // 0x142327f6d: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v6671;

    // 0x142327f74: imul r14, rbx
    r14 = t231;

    // 0x142327f78: add r8, r14
    r8 = v7939;

    // 0x142327f7b: sub rax, r8
    rax = t232;

    // 0x142327f86: sub rsi, r14
    rsi = t233;

    // 0x142327f89: sub rsi, rax
    rsi = v7963;

    // 0x142327f8c: mov ecx, dword ptr [rbp - 0x98]
    rcx = t234;

    // 0x142327f92: and cl, byte ptr [rbp - 0xa0]
    rcx = t235;

    // 0x142327f98: mov r15, qword ptr [rbp - 0xa8]
    r15 = v5156;

    // 0x142327fa6: and r15, r12
    r15 = t236;

    // 0x142327fa9: movzx ecx, cl
    rcx = t237;

    // 0x142327fb3: or r15, rcx
    r15 = t238;

    // 0x142327fb6: imul r15, rdx
    r15 = t239;

    // 0x142327fba: mov rcx, r13
    rcx = v7895;

    // 0x142327fbd: imul rcx, rdx
    rcx = t240;

    // 0x142327fc1: mov r12, qword ptr [rbp - 0x10]
    r12 = v7120;

    // 0x142327fc9: neg r8
    r8 = t232;

    // 0x142327fcc: sub r8, rsi
    r8 = v8038;

    // 0x142327fcf: add r15, r8
    r15 = t241;

    // 0x142327fd2: add rcx, r8
    rcx = t242;

    // 0x142327fd5: mov rdx, rcx
    rdx = v8062;

    // 0x142327fd8: add r14, r9
    r14 = v7939;

    // 0x142327fdb: add r14, rdi
    r14 = v8072;

    // 0x142327fde: sub r15, rax
    r15 = v8054;

    // 0x142327fe1: sub rdx, rax
    rdx = v8070;

    // 0x142327fe4: add r14, rax
    r14 = v8080;

    // 0x142327fe7: add r14, rsi
    r14 = v8104;

    // 0x142327fea: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7229;

    // 0x142327ff2: sub rdx, r15
    rdx = v8096;

    // 0x142327ff5: add r14, r15
    r14 = v8112;

    // 0x142327ff8: mov rax, qword ptr [rbp - 0x28]
    rax = v7638;

    // 0x142327ffc: or rax, qword ptr [rbp - 0xf0]
    rax = v7523;

    // 0x142328007: mov rsi, rax
    rsi = v8144;

    // 0x142328011: add r14, rdx
    r14 = v8134;

    // 0x14232801f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6580;

    // 0x142328023: mov r8, qword ptr [rbp - 0x90]
    r8 = v6619;

    // 0x14232802a: sub rdi, r8
    rdi = t243;

    // 0x14232802d: mov rdx, rcx
    rdx = v8120;

    // 0x142328030: or rdx, rsi
    rdx = v8155;

    // 0x14232803a: or rdx, r12
    rdx = v8032;

    // 0x142328044: or r10, rbx
    r10 = v7937;

    // 0x14232804e: and ecx, r10d
    rcx = t244;

    // 0x142328051: and ecx, 1
    rcx = t245;

    // 0x142328054: or rcx, rdx
    rcx = v8266;

    // 0x14232805e: mov rax, rdi
    rax = v8191;

    // 0x142328061: imul rax, rcx
    rax = t246;

    // 0x142328065: add rax, r8
    rax = t247;

    // 0x14232806c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6649;

    // 0x142328072: mov r12, qword ptr [rbp - 0x20]
    r12 = v6593;

    // 0x142328076: or eax, r12d
    rax = t248;

    // 0x142328079: lea esi, [rdx + r12]
    rsi = t249;

    // 0x142328083: mov r11d, esi
    r11 = t249;

    // 0x14232808b: mov rdi, rdx
    rdi = v8316;

    // 0x142328095: mov ecx, esi
    rcx = t249;

    // 0x142328097: and ecx, edx
    rcx = t250;

    // 0x1423280a5: shr r12, 0x19
    r12 = t251;

    // 0x1423280a9: mov rsi, rdi
    rsi = v8352;

    // 0x1423280ac: mov r8, rdi
    r8 = v8352;

    // 0x1423280b8: lea edi, [rsi + r12]
    rdi = t252;

    // 0x1423280bc: or esi, r12d
    rsi = t253;

    // 0x1423280c4: seta r13b
    r13 = t254;

    // 0x1423280ce: seta r9b
    r9 = t255;

    // 0x1423280d2: add edi, r13d
    rdi = t256;

    // 0x1423280d5: mov ecx, edi
    rcx = t256;

    // 0x1423280d7: and ecx, r10d
    rcx = t257;

    // 0x1423280da: sub edi, esi
    rdi = t258;

    // 0x1423280dc: sub edi, r9d
    rdi = t259;

    // 0x1423280df: and r10d, edi
    r10 = t260;

    // 0x1423280e2: shl rdi, 0x19
    rdi = t261;

    // 0x1423280e6: or r15, rdi
    r15 = v8501;

    // 0x1423280ed: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6593;

    // 0x1423280f1: shr rdx, 0x32
    rdx = t262;

    // 0x1423280f8: or edi, edx
    rdi = t263;

    // 0x1423280fe: seta al
    rax = t264;

    // 0x142328101: add r12d, r13d
    r12 = t265;

    // 0x14232810d: sete bl
    rbx = t266;

    // 0x142328110: and ebx, r13d
    rbx = t267;

    // 0x142328113: or ebx, eax
    rbx = t268;

    // 0x14232811a: seta al
    rax = t269;

    // 0x14232811d: add esi, r9d
    rsi = t270;

    // 0x142328120: neg esi
    rsi = t271;

    // 0x14232812a: sete cl
    rcx = t272;

    // 0x14232812d: and ecx, r9d
    rcx = t273;

    // 0x142328130: or ecx, eax
    rcx = t274;

    // 0x142328132: add ecx, edi
    rcx = t275;

    // 0x142328134: add r8d, edx
    r8 = t276;

    // 0x142328137: add r8d, ebx
    r8 = t277;

    // 0x14232813a: sub r8d, ecx
    r8 = t278;

    // 0x142328147: and r15, rax
    r15 = t279;

    // 0x14232814a: shl r8, 0x32
    r8 = t280;

    // 0x14232814e: or r15, r8
    r15 = t281;

    // 0x142328151: mov rax, qword ptr [rbp - 0x40]
    rax = v6606;

    // 0x142328155: sub rax, r15
    rax = t282;

    // 0x14232815c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8237;

    // 0x142328160: imul rcx, rax
    rcx = t283;

    // 0x14232816b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6649;

    // 0x142328178: mov edi, dword ptr [rbp - 0x90]
    rdi = t249;

    // 0x14232817e: and edi, edx
    rdi = t284;

    // 0x142328183: mov r8, rcx
    r8 = v8763;

    // 0x142328186: mov r10, rcx
    r10 = v8763;

    // 0x142328197: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6593;

    // 0x14232819b: mov r12, rsi
    r12 = v8815;

    // 0x14232819e: shr r12, 0x17
    r12 = t285;

    // 0x1423281a2: lea edx, [r8 + r12]
    rdx = t286;

    // 0x1423281a6: or r8d, r12d
    r8 = t287;

    // 0x1423281ae: seta r13b
    r13 = t288;

    // 0x1423281b7: seta al
    rax = t289;

    // 0x1423281ba: add edx, r13d
    rdx = t290;

    // 0x1423281bd: mov r9d, edx
    r9 = t290;

    // 0x1423281c0: and r9d, ebx
    r9 = t291;

    // 0x1423281c3: sub edx, r8d
    rdx = t292;

    // 0x1423281c6: sub edx, eax
    rdx = t293;

    // 0x1423281c8: and ebx, edx
    rbx = t294;

    // 0x1423281ca: shl rdx, 0x17
    rdx = t295;

    // 0x1423281ce: or r11, rdx
    r11 = v8916;

    // 0x1423281d1: shr rsi, 0x2e
    rsi = t296;

    // 0x1423281e4: or edx, esi
    rdx = t297;

    // 0x1423281eb: seta dil
    rdi = t298;

    // 0x1423281f9: mov r10, qword ptr [rbp - 0x130]
    r10 = v6162;

    // 0x142328200: mov rsi, qword ptr [rbp - 0x128]
    rsi = v6285;

    // 0x14232820b: add r12d, r13d
    r12 = t299;

    // 0x142328217: sete cl
    rcx = t300;

    // 0x14232821a: and ecx, r13d
    rcx = t301;

    // 0x14232821d: or ecx, edi
    rcx = t302;

    // 0x142328224: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x142328228: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7777;

    // 0x142328235: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8297;

    // 0x14232823e: seta dil
    rdi = t303;

    // 0x142328242: add r8d, eax
    r8 = t304;

    // 0x142328245: neg r8d
    r8 = t305;

    // 0x142328251: sete bl
    rbx = t306;

    // 0x142328254: and ebx, eax
    rbx = t307;

    // 0x142328256: or ebx, edi
    rbx = t308;

    // 0x142328258: add ebx, edx
    rbx = t309;

    // 0x14232825a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8948;

    // 0x14232825e: add edx, dword ptr [rbp - 0x20]
    rdx = t310;

    // 0x142328261: add edx, ecx
    rdx = t311;

    // 0x142328263: sub edx, ebx
    rdx = t312;

    // 0x14232826f: and r11, rax
    r11 = t313;

    // 0x142328272: shl rdx, 0x2e
    rdx = t314;

    // 0x142328276: or r11, rdx
    r11 = t315;

    // 0x142328279: sub r11, r15
    r11 = t316;

    // 0x14232827c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8748;

    // 0x142328283: lea rax, [rdx + r15]
    rax = t317;

    // 0x142328287: sub r11, rdx
    r11 = t318;

    // 0x14232828a: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8727;

    // 0x14232828e: sub rcx, rdx
    rcx = t319;

    // 0x142328291: mov r9, qword ptr [rbp - 0xf8]
    r9 = v7002;

    // 0x14232829c: add rax, r11
    rax = v9228;

    // 0x14232829f: sub rcx, r11
    rcx = v9240;

    // 0x1423282a2: mov r14, qword ptr [rbp - 0xa0]
    r14 = v8219;

    // 0x1423282ad: add rcx, rax
    rcx = v9254;

    // 0x1423282cf: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7853;

    // 0x142328307: or rax, rdx
    rax = v9372;

    // 0x14232830a: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3457;

    // 0x142328315: or rdi, rax
    rdi = v9402;

    // 0x142328318: mov rax, qword ptr [rbp - 0x150]
    rax = v5102;

    // 0x14232831f: and al, byte ptr [rbp - 1]
    rax = t320;

    // 0x142328322: and al, byte ptr [rbp - 2]
    rax = t321;

    // 0x142328325: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v8002;

    // 0x14232832c: lea ecx, [rdx + rax]
    rcx = t322;

    // 0x14232832f: and al, dl
    rax = t323;

    // 0x142328331: mov r8, rdx
    r8 = v9441;

    // 0x142328334: mov edx, ecx
    rdx = t322;

    // 0x142328336: sub dl, al
    rdx = t324;

    // 0x142328338: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2794;

    // 0x14232833f: sub rsi, rdi
    rsi = v9465;

    // 0x142328342: mov rax, rsi
    rax = v9467;

    // 0x142328345: mov r10, qword ptr [rbp - 0x60]
    r10 = v8237;

    // 0x142328350: seta bl
    rbx = t325;

    // 0x142328355: sbb bl, 0
    rbx = t326;

    // 0x142328358: mov r8, qword ptr [rbp - 0x158]
    r8 = v4569;

    // 0x142328369: shl bl, 5
    rbx = t327;

    // 0x14232836c: and dl, 0x1f
    rdx = t328;

    // 0x14232836f: or dl, bl
    rdx = t329;

    // 0x142328371: movzx ecx, dl
    rcx = t330;

    // 0x142328374: or rcx, r8
    rcx = v9543;

    // 0x142328377: sub rcx, rdi
    rcx = v9545;

    // 0x14232837e: sub rcx, rax
    rcx = v9552;

    // 0x142328381: sub rsi, rax
    rsi = v9467;

    // 0x142328384: mov r11, r9
    r11 = v9248;

    // 0x14232838b: add rdx, rcx
    rdx = v9580;

    // 0x14232838e: sub rsi, rcx
    rsi = v9570;

    // 0x142328395: add rsi, rdx
    rsi = v9584;

    // 0x1423283aa: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2809;

    // 0x1423283b1: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2796;

    // 0x1423283b8: sub rdx, rax
    rdx = t331;

    // 0x1423283c5: add rcx, rdx
    rcx = t332;

    // 0x1423283c8: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v7523;

    // 0x1423283cf: or rdx, r9
    rdx = v9248;

    // 0x1423283d2: or rdx, qword ptr [rbp - 0x28]
    rdx = v7638;

    // 0x1423283d6: mov rsi, r10
    rsi = v9477;

    // 0x1423283d9: or rdx, r10
    rdx = v9477;

    // 0x1423283dc: mov r13, qword ptr [rbp - 0x38]
    r13 = v7229;

    // 0x1423283e0: or rdx, r13
    rdx = v9672;

    // 0x1423283e3: mov r10, qword ptr [rbp - 0x10]
    r10 = v7120;

    // 0x1423283e7: or rdx, r10
    rdx = v9681;

    // 0x1423283ea: imul rdx, rcx
    rdx = t333;

    // 0x1423283fb: add rcx, rdx
    rcx = t334;

    // 0x142328430: imul rax, rsi
    rax = t335;

    // 0x14232843e: add rsi, qword ptr [rbp - 0x138]
    rsi = t336;

    // 0x142328445: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v6671;

    // 0x14232844c: imul rsi, rdi
    rsi = t337;

    // 0x142328450: mov r8, qword ptr [rbp - 0x120]
    r8 = v7189;

    // 0x142328457: sub r8, rsi
    r8 = t338;

    // 0x142328464: add rdx, r8
    rdx = t339;

    // 0x14232847b: mov r14, qword ptr [rbp - 0x50]
    r14 = v4328;

    // 0x14232848d: lea r9, [r15 + r8]
    r9 = v9824;

    // 0x142328491: imul r9, rdi
    r9 = t340;

    // 0x142328495: mov rdi, r10
    rdi = v9688;

    // 0x14232849c: sub r15, r9
    r15 = t341;

    // 0x1423284a9: add r10, r15
    r10 = t342;

    // 0x1423284b0: sub r15, r10
    r15 = v9838;

    // 0x1423284b3: add r8, r15
    r8 = t343;

    // 0x1423284ba: or rdi, r11
    rdi = v9578;

    // 0x1423284bd: add rax, rcx
    rax = t344;

    // 0x1423284c0: mov r11, qword ptr [rbp - 0x160]
    r11 = v4504;

    // 0x1423284c7: sub r11, rax
    r11 = t345;

    // 0x1423284d4: add rcx, r11
    rcx = t346;

    // 0x1423284e8: sub r11, rax
    r11 = t347;

    // 0x1423284eb: sub r11, rdi
    r11 = v9928;

    // 0x1423284f8: add rbx, r11
    rbx = t348;

    // 0x1423284ff: sub rcx, rdi
    rcx = v9907;

    // 0x142328502: sub rcx, rbx
    rcx = v9958;

    // 0x14232850d: add rdi, rax
    rdi = v9887;

    // 0x142328510: add rdi, rbx
    rdi = v9978;

    // 0x14232851d: add rax, rdi
    rax = t349;

    // 0x142328520: add rax, rcx
    rax = v9996;

    // 0x14232852b: mov rax, qword ptr [rbp - 0x148]
    rax = v6632;

    // 0x142328532: mov rcx, qword ptr [rbp - 0x140]
    rcx = v6664;

    // 0x142328539: sub rax, rcx
    rax = v10023;

    // 0x14232853c: imul rax, qword ptr [rbp - 0xb0]
    rax = t350;

    // 0x142328544: add rax, rcx
    rax = v10035;

    // 0x14232854f: add rdx, rsi
    rdx = v9782;

    // 0x142328552: mov rax, rdx
    rax = v10058;

    // 0x142328555: neg rax
    rax = t351;

    // 0x142328560: mov rcx, qword ptr [rbp - 0x110]
    rcx = v7667;

    // 0x142328567: sub rcx, rdx
    rcx = t352;

    // 0x14232856a: sub rcx, rax
    rcx = v10082;

    // 0x14232856d: mov rsi, rcx
    rsi = v10090;

    // 0x14232857a: add rcx, rsi
    rcx = t353;

    // 0x142328582: add rdx, qword ptr [rbp - 0x68]
    rdx = t354;

    // 0x142328586: add rdx, rax
    rdx = v10114;

    // 0x142328593: add rax, rdx
    rax = t355;

    // 0x142328596: add rax, rcx
    rax = v10132;

    // 0x1423285a1: mov rax, r14
    rax = v9818;

    // 0x1423285b2: sub r15, r8
    r15 = v9860;

    // 0x1423285b5: add r15, rcx
    r15 = t356;

    // 0x1423285c0: add rax, qword ptr [rbp - 0x80]
    rax = v2792;

    // 0x1423285c4: add rax, r9
    rax = t357;

    // 0x1423285c7: add rax, r10
    rax = v10195;

    // 0x1423285ca: add rax, r8
    rax = v10203;

    // 0x1423285cd: add rax, r15
    rax = v10211;

    // 0x1423285da: add rcx, rax
    rcx = t358;

    // 0x1423285dd: add rcx, qword ptr [rbp - 0x48]
    rcx = t359;

    // 0x1423285e8: pop rbp
    rbp = v2057;

    // 0x1403900e4: mov rsp, r12
    rsp = v9066;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8168;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9092;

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
    r9 = v9276;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9604;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9711;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10004;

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
    rdx = v10039;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10277;

    // 0x14014ff7b: mov rax, rcx
    rax = v10271;

    // 0x14014ff88: mov r10, rsi
    r10 = v10405;

    // 0x14014ff8b: imul r10, r8
    r10 = t360;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10413;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t361;

    // 0x14014ff96: mov rcx, r10
    rcx = v10413;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t362;

    // 0x14014ff9d: shr rbx, cl
    rbx = t363;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10327;

    // 0x14014ffa3: xor rbx, r10
    rbx = t364;

    // 0x14014ffa6: imul rbx, r8
    rbx = t365;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t366;

    // 0x14014ffad: shl rax, 0x30
    rax = t367;

    // 0x14014ffb1: or rax, r9
    rax = t368;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t369;

    // 0x14014ffc9: neg rcx
    rcx = t370;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t371;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t372;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t373;

    // 0x14014fff8: imul rdx, rbx
    rdx = t374;

    // 0x140150003: sub r9, rdx
    r9 = t375;

    // 0x140150006: mov rdx, rax
    rdx = v10469;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t376;
    *(uint8_t*)0x7fff001fee4e = t377;
    *(uint8_t*)0x7fff001fee4d = t378;
    *(uint8_t*)0x7fff001fee4c = t379;
    *(uint8_t*)0x7fff001fee4b = t380;
    *(uint8_t*)0x7fff001fee4a = t381;
    *(uint8_t*)0x7fff001fee49 = t382;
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
    *(uint8_t*)0x7fff001fee77 = t383;
    *(uint8_t*)0x7fff001fee76 = t384;
    *(uint8_t*)0x7fff001fee75 = t385;
    *(uint8_t*)0x7fff001fee74 = t386;
    *(uint8_t*)0x7fff001fee73 = t387;
    *(uint8_t*)0x7fff001fee72 = t388;
    *(uint8_t*)0x7fff001fee71 = t389;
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
    *(uint8_t*)0x7fff001fee97 = t390;
    *(uint8_t*)0x7fff001fee96 = t391;
    *(uint8_t*)0x7fff001fee95 = t392;
    *(uint8_t*)0x7fff001fee94 = t393;
    *(uint8_t*)0x7fff001fee93 = t394;
    *(uint8_t*)0x7fff001fee92 = t395;
    *(uint8_t*)0x7fff001fee91 = t396;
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
    *(uint8_t*)0x7fff001feecf = t397;
    *(uint8_t*)0x7fff001feece = t398;
    *(uint8_t*)0x7fff001feecd = t399;
    *(uint8_t*)0x7fff001feecc = t400;
    *(uint8_t*)0x7fff001feecb = t401;
    *(uint8_t*)0x7fff001feeca = t402;
    *(uint8_t*)0x7fff001feec9 = t403;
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
    *(uint8_t*)0x7fff001fee27 = t404;
    *(uint8_t*)0x7fff001fee26 = t405;
    *(uint8_t*)0x7fff001fee25 = t406;
    *(uint8_t*)0x7fff001fee24 = t407;
    *(uint8_t*)0x7fff001fee23 = t408;
    *(uint8_t*)0x7fff001fee22 = t409;
    *(uint8_t*)0x7fff001fee21 = t410;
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
    *(uint8_t*)0x7fff001fef2f = t411;
    *(uint8_t*)0x7fff001fef2e = t412;
    *(uint8_t*)0x7fff001fef2d = t413;
    *(uint8_t*)0x7fff001fef2c = t414;
    *(uint8_t*)0x7fff001fef2b = t415;
    *(uint8_t*)0x7fff001fef2a = t416;
    *(uint8_t*)0x7fff001fef29 = t417;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t418;
    *(uint8_t*)0x7fff001fef3e = t419;
    *(uint8_t*)0x7fff001fef3d = t420;
    *(uint8_t*)0x7fff001fef3c = t421;
    *(uint8_t*)0x7fff001fef3b = t422;
    *(uint8_t*)0x7fff001fef3a = t423;
    *(uint8_t*)0x7fff001fef39 = t424;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t425;
    *(uint8_t*)0x7fff001fef46 = t426;
    *(uint8_t*)0x7fff001fef45 = t427;
    *(uint8_t*)0x7fff001fef44 = t428;
    *(uint8_t*)0x7fff001fef43 = t429;
    *(uint8_t*)0x7fff001fef42 = t430;
    *(uint8_t*)0x7fff001fef41 = t431;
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
    *(uint8_t*)0x7fff001fef67 = t432;
    *(uint8_t*)0x7fff001fef66 = t433;
    *(uint8_t*)0x7fff001fef65 = t434;
    *(uint8_t*)0x7fff001fef64 = t435;
    *(uint8_t*)0x7fff001fef63 = t436;
    *(uint8_t*)0x7fff001fef62 = t437;
    *(uint8_t*)0x7fff001fef61 = t438;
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
    *(uint8_t*)0x7fff001fef97 = t439;
    *(uint8_t*)0x7fff001fef96 = t440;
    *(uint8_t*)0x7fff001fef95 = t441;
    *(uint8_t*)0x7fff001fef94 = t442;
    *(uint8_t*)0x7fff001fef93 = t443;
    *(uint8_t*)0x7fff001fef92 = t444;
    *(uint8_t*)0x7fff001fef91 = t445;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t446;
    *(uint8_t*)0x7fff001fef9e = t447;
    *(uint8_t*)0x7fff001fef9d = t448;
    *(uint8_t*)0x7fff001fef9c = t449;
    *(uint8_t*)0x7fff001fef9b = t450;
    *(uint8_t*)0x7fff001fef9a = t451;
    *(uint8_t*)0x7fff001fef99 = t452;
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
    *(uint8_t*)0x7fff001fefb7 = t453;
    *(uint8_t*)0x7fff001fefb6 = t454;
    *(uint8_t*)0x7fff001fefb5 = t455;
    *(uint8_t*)0x7fff001fefb4 = t456;
    *(uint8_t*)0x7fff001fefb3 = t457;
    *(uint8_t*)0x7fff001fefb2 = t458;
    *(uint8_t*)0x7fff001fefb1 = t459;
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

    // 0x1403c668d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421415f9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14214160a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142326f3c: push rbp
    *(uint8_t*)0x7fff001fee37 = t432;
    *(uint8_t*)0x7fff001fee36 = t433;
    *(uint8_t*)0x7fff001fee35 = t434;
    *(uint8_t*)0x7fff001fee34 = t435;
    *(uint8_t*)0x7fff001fee33 = t436;
    *(uint8_t*)0x7fff001fee32 = t437;
    *(uint8_t*)0x7fff001fee31 = t438;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142326f5f: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t460;
    *(uint8_t*)0x7fff001fed66 = t461;
    *(uint8_t*)0x7fff001fed65 = t462;
    *(uint8_t*)0x7fff001fed64 = t463;
    *(uint8_t*)0x7fff001fed63 = t464;
    *(uint8_t*)0x7fff001fed62 = t465;
    *(uint8_t*)0x7fff001fed61 = t466;
    *(uint64_t*)0x7fff001fed60 = v2796;

    // 0x142326f95: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x5c;
    *(uint8_t*)0x7fff001fedde = 0xa2;
    *(uint8_t*)0x7fff001feddd = 0x7;
    *(uint8_t*)0x7fff001feddc = 0x1e;
    *(uint8_t*)0x7fff001feddb = 0xdb;
    *(uint8_t*)0x7fff001fedda = 0xb5;
    *(uint8_t*)0x7fff001fedd9 = 0xcc;
    *(uint64_t*)0x7fff001fedd8 = v2809;

    // 0x142326fa6: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x142326fb8: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2794;

    // 0x142326fcb: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t467;
    *(uint8_t*)0x7fff001fee0e = t468;
    *(uint8_t*)0x7fff001fee0d = t469;
    *(uint8_t*)0x7fff001fee0c = t470;
    *(uint8_t*)0x7fff001fee0b = t471;
    *(uint8_t*)0x7fff001fee0a = t472;
    *(uint8_t*)0x7fff001fee09 = t473;
    *(uint64_t*)0x7fff001fee08 = v2883;

    // 0x142326fd6: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2903;

    // 0x142326fda: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2925;

    // 0x142326ff2: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x14232701e: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3036;

    // 0x142327032: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3059;

    // 0x142327040: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3079;

    // 0x142327051: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3100;

    // 0x142327059: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3119;

    // 0x142327060: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3132;

    // 0x142327075: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3156;

    // 0x14232709f: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3212;

    // 0x1423270a8: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0xfe005ce0;

    // 0x1423270c6: cmp edi, eax
    *(bytes<0>*)<sym> = 0xfe3000a1;

    // 0x1423270cd: test ebx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x1cfff5f;

    // 0x142327116: cmp qword ptr [rbp - 0x30], r8
    *(bytes<0>*)<sym> = v2925;

    // 0x14232712a: cmp r15, r8
    *(bytes<0>*)<sym> = v3174;

    // 0x142327130: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3457;

    // 0x1423271bb: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x6a9dc6d60b6151d;

    // 0x142327202: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x97244b37eb0bc6da;

    // 0x14232724d: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe30a89f9d1fa8c68;

    // 0x142327254: mov dword ptr [rbp - 0x70], edi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x14232725f: mov dword ptr [rbp - 0xdc], edx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x14232728f: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423272b2: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423272ba: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142327388: mov dword ptr [rbp - 0xd8], edi
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1423273c4: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x549c20404e38481;

    // 0x1423273cf: mov dword ptr [rbp - 0xd4], ecx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x1423273dc: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4328;

    // 0x1423273ef: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4358;

    // 0x142327401: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xb8696b15201832d9;

    // 0x142327417: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xb8696b15201832da;

    // 0x14232741e: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4406;

    // 0x14232742f: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4421;

    // 0x142327446: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4451;

    // 0x142327490: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t474;
    *(uint8_t*)0x7fff001fecd6 = t475;
    *(uint8_t*)0x7fff001fecd5 = t476;
    *(uint8_t*)0x7fff001fecd4 = t477;
    *(uint8_t*)0x7fff001fecd3 = t478;
    *(uint8_t*)0x7fff001fecd2 = t479;
    *(uint8_t*)0x7fff001fecd1 = t480;
    *(uint64_t*)0x7fff001fecd0 = v4504;

    // 0x1423274bd: mov r15d, eax
    *(bytes<0>*)<sym> = t481;

    // 0x1423274c0: and r15d, edi
    *(bytes<0>*)<sym> = t482;

    // 0x1423274c9: lea r9d, [rsi + rax]
    *(bytes<0>*)<sym> = t481;

    // 0x1423274cd: and r9d, edi
    *(bytes<0>*)<sym> = t483;

    // 0x1423274d7: mov r11d, r12d
    *(bytes<0>*)<sym> = t484;

    // 0x1423274da: and r11d, edi
    *(bytes<0>*)<sym> = t485;

    // 0x1423274ec: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423274f6: add r12d, r13d
    *(bytes<0>*)<sym> = t484;

    // 0x142327503: and ecx, edi
    *(bytes<0>*)<sym> = t486;

    // 0x14232750c: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4569;

    // 0x142327517: add eax, r15d
    *(bytes<0>*)<sym> = t487;

    // 0x14232751d: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142327526: test r13d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423275b0: cmp r13, rcx
    *(bytes<0>*)<sym> = t488;

    // 0x1423275b7: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = t489;
    *(uint8_t*)0x7fff001fee2f = t489;

    // 0x1423275f4: cmp r12, rcx
    *(bytes<0>*)<sym> = t490;

    // 0x1423275fb: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = t491;
    *(uint8_t*)0x7fff001fee2e = t491;

    // 0x14232762b: mov eax, r12d
    *(bytes<0>*)<sym> = t492;

    // 0x14232763d: cmp r11, rcx
    *(bytes<0>*)<sym> = t493;

    // 0x142327643: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5102;

    // 0x14232766c: movzx r12d, al
    *(bytes<0>*)<sym> = t494;
    *(bytes<0>*)<sym> = t495;

    // 0x142327670: and r12d, edx
    *(bytes<0>*)<sym> = t496;

    // 0x14232767a: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t497;
    *(uint8_t*)0x7fff001fed8e = t498;
    *(uint8_t*)0x7fff001fed8d = t499;
    *(uint8_t*)0x7fff001fed8c = t500;
    *(uint8_t*)0x7fff001fed8b = t501;
    *(uint8_t*)0x7fff001fed8a = t502;
    *(uint8_t*)0x7fff001fed89 = t503;
    *(uint64_t*)0x7fff001fed88 = v5156;

    // 0x142327685: lea r9d, [r10 + rsi]
    *(bytes<0>*)<sym> = t504;

    // 0x142327689: and r9d, edi
    *(bytes<0>*)<sym> = t505;

    // 0x142327695: cmp r14d, r9d
    *(bytes<0>*)<sym> = t506;

    // 0x14232769b: add ecx, eax
    *(bytes<0>*)<sym> = t507;

    // 0x1423276ac: add r10d, r15d
    *(bytes<0>*)<sym> = t508;

    // 0x1423276af: and edx, edi
    *(bytes<0>*)<sym> = t509;

    // 0x1423276b3: cmp r8d, edx
    *(bytes<0>*)<sym> = t510;

    // 0x1423276bb: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t509;

    // 0x1423276c4: and edx, eax
    *(bytes<0>*)<sym> = t511;

    // 0x1423276c6: or edx, ebx
    *(bytes<0>*)<sym> = t512;

    // 0x1423276c8: add edx, r10d
    *(bytes<0>*)<sym> = t513;

    // 0x14232778c: mov dword ptr [rbp - 0xa0], esi
    *(uint32_t*)0x7fff001fed90 = t514;

    // 0x1423277c8: cmp rdi, rax
    *(bytes<0>*)<sym> = t515;

    // 0x1423277d3: mov dword ptr [rbp - 0x98], ecx
    *(uint32_t*)0x7fff001fed98 = t516;

    // 0x1423277d9: mov eax, esi
    *(bytes<0>*)<sym> = t514;

    // 0x1423277db: and eax, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x1423277dd: or eax, r12d
    *(bytes<0>*)<sym> = t518;

    // 0x1423277e0: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t519;
    *(uint8_t*)0x7fff001fedfe = t520;
    *(uint8_t*)0x7fff001fedfd = t521;
    *(uint8_t*)0x7fff001fedfc = t522;
    *(uint8_t*)0x7fff001fedfb = t523;
    *(uint8_t*)0x7fff001fedfa = t524;
    *(uint8_t*)0x7fff001fedf9 = t525;
    *(uint64_t*)0x7fff001fedf8 = v5650;

    // 0x142327822: cmp r13, rax
    *(bytes<0>*)<sym> = 0x81bf2941ea490d70;

    // 0x14232782b: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v5737;

    // 0x142327847: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5763;

    // 0x142327891: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v5864;

    // 0x14232797b: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = 0xcb;
    *(uint8_t*)0x7fff001fed06 = 0xbe;
    *(uint8_t*)0x7fff001fed05 = 0x7d;
    *(uint8_t*)0x7fff001fed04 = 0xa5;
    *(uint8_t*)0x7fff001fed03 = 0xcd;
    *(uint8_t*)0x7fff001fed02 = 0xa3;
    *(uint8_t*)0x7fff001fed01 = 0x9f;
    *(uint64_t*)0x7fff001fed00 = v6162;

    // 0x1423279f4: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x14;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint64_t*)0x7fff001fed08 = v6285;

    // 0x142327a8e: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v6455;

    // 0x142327ad7: cmp r11, rcx
    *(bytes<0>*)<sym> = t526;

    // 0x142327add: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x64;
    *(uint8_t*)0x7fff001fedce = 0x75;
    *(uint8_t*)0x7fff001fedcd = 0x6d;
    *(uint8_t*)0x7fff001fedcc = 0xe4;
    *(uint8_t*)0x7fff001fedcb = 0x59;
    *(uint8_t*)0x7fff001fedca = 0x22;
    *(uint8_t*)0x7fff001fedc9 = 0x27;
    *(uint64_t*)0x7fff001fedc8 = v6554;

    // 0x142327ae5: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t527;
    *(uint8_t*)0x7fff001fed2e = t528;
    *(uint8_t*)0x7fff001fed2d = t529;
    *(uint8_t*)0x7fff001fed2c = t530;
    *(uint8_t*)0x7fff001fed2b = t531;
    *(uint8_t*)0x7fff001fed2a = t532;
    *(uint8_t*)0x7fff001fed29 = t533;
    *(uint64_t*)0x7fff001fed28 = v6567;

    // 0x142327af0: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t534;
    *(uint8_t*)0x7fff001fee06 = t535;
    *(uint8_t*)0x7fff001fee05 = t536;
    *(uint8_t*)0x7fff001fee04 = t537;
    *(uint8_t*)0x7fff001fee03 = t538;
    *(uint8_t*)0x7fff001fee02 = t539;
    *(uint8_t*)0x7fff001fee01 = t540;
    *(uint64_t*)0x7fff001fee00 = v6580;

    // 0x142327afb: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t541;
    *(uint8_t*)0x7fff001fee16 = t542;
    *(uint8_t*)0x7fff001fee15 = t543;
    *(uint8_t*)0x7fff001fee14 = t544;
    *(uint8_t*)0x7fff001fee13 = t545;
    *(uint8_t*)0x7fff001fee12 = t546;
    *(uint8_t*)0x7fff001fee11 = t547;
    *(uint64_t*)0x7fff001fee10 = v6593;

    // 0x142327b06: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t548;
    *(uint8_t*)0x7fff001fedf6 = t549;
    *(uint8_t*)0x7fff001fedf5 = t550;
    *(uint8_t*)0x7fff001fedf4 = t551;
    *(uint8_t*)0x7fff001fedf3 = t552;
    *(uint8_t*)0x7fff001fedf2 = t553;
    *(uint8_t*)0x7fff001fedf1 = t554;
    *(uint64_t*)0x7fff001fedf0 = v6606;

    // 0x142327b11: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t555;
    *(uint8_t*)0x7fff001feda6 = t556;
    *(uint8_t*)0x7fff001feda5 = t557;
    *(uint8_t*)0x7fff001feda4 = t558;
    *(uint8_t*)0x7fff001feda3 = t559;
    *(uint8_t*)0x7fff001feda2 = t560;
    *(uint8_t*)0x7fff001feda1 = t561;
    *(uint64_t*)0x7fff001feda0 = v6619;

    // 0x142327b1f: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t562;
    *(uint8_t*)0x7fff001fecee = t563;
    *(uint8_t*)0x7fff001feced = t564;
    *(uint8_t*)0x7fff001fecec = t565;
    *(uint8_t*)0x7fff001feceb = t566;
    *(uint8_t*)0x7fff001fecea = t567;
    *(uint8_t*)0x7fff001fece9 = t568;
    *(uint64_t*)0x7fff001fece8 = v6632;

    // 0x142327b38: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6649;

    // 0x142327b54: and r15d, edi
    *(bytes<0>*)<sym> = t569;

    // 0x142327b57: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t570;
    *(uint8_t*)0x7fff001fed4e = t571;
    *(uint8_t*)0x7fff001fed4d = t572;
    *(uint8_t*)0x7fff001fed4c = t573;
    *(uint8_t*)0x7fff001fed4b = t574;
    *(uint8_t*)0x7fff001fed4a = t575;
    *(uint8_t*)0x7fff001fed49 = t576;
    *(uint64_t*)0x7fff001fed48 = v6671;

    // 0x142327b8d: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t577;
    *(uint8_t*)0x7fff001fecfe = t578;
    *(uint8_t*)0x7fff001fecfd = t579;
    *(uint8_t*)0x7fff001fecfc = t580;
    *(uint8_t*)0x7fff001fecfb = t581;
    *(uint8_t*)0x7fff001fecfa = t582;
    *(uint8_t*)0x7fff001fecf9 = t583;
    *(uint64_t*)0x7fff001fecf8 = v6738;

    // 0x142327c7e: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7002;

    // 0x142327c9c: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6664;

    // 0x142327cd2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfa933607473651c2;

    // 0x142327ce2: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7120;

    // 0x142327d15: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x1e;
    *(uint8_t*)0x7fff001fed16 = 0xc6;
    *(uint8_t*)0x7fff001fed15 = 0x1c;
    *(uint8_t*)0x7fff001fed14 = 0x21;
    *(uint8_t*)0x7fff001fed13 = 0x5c;
    *(uint8_t*)0x7fff001fed12 = 0x47;
    *(uint8_t*)0x7fff001fed11 = 0xc3;
    *(uint64_t*)0x7fff001fed10 = v7189;

    // 0x142327d37: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7229;

    // 0x142327e33: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7523;

    // 0x142327e40: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7538;

    // 0x142327e92: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7638;

    // 0x142327ea0: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = t584;
    *(uint8_t*)0x7fff001fed26 = t585;
    *(uint8_t*)0x7fff001fed25 = t586;
    *(uint8_t*)0x7fff001fed24 = t587;
    *(uint8_t*)0x7fff001fed23 = t588;
    *(uint8_t*)0x7fff001fed22 = t589;
    *(uint8_t*)0x7fff001fed21 = t590;
    *(uint64_t*)0x7fff001fed20 = v7667;

    // 0x142327eeb: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t591;
    *(uint8_t*)0x7fff001fedee = t592;
    *(uint8_t*)0x7fff001feded = t593;
    *(uint8_t*)0x7fff001fedec = t594;
    *(uint8_t*)0x7fff001fedeb = t595;
    *(uint8_t*)0x7fff001fedea = t596;
    *(uint8_t*)0x7fff001fede9 = t597;
    *(uint64_t*)0x7fff001fede8 = v7777;

    // 0x142327f25: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7853;

    // 0x142327f8c: mov ecx, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t516;

    // 0x142327fa9: movzx ecx, cl
    *(bytes<0>*)<sym> = t598;
    *(bytes<0>*)<sym> = t599;

    // 0x142327fac: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t600;
    *(uint8_t*)0x7fff001fed8e = t601;
    *(uint8_t*)0x7fff001fed8d = t602;
    *(uint8_t*)0x7fff001fed8c = t603;
    *(uint8_t*)0x7fff001fed8b = t604;
    *(uint8_t*)0x7fff001fed8a = t605;
    *(uint8_t*)0x7fff001fed89 = t606;
    *(uint64_t*)0x7fff001fed88 = v8002;

    // 0x14232800a: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8144;

    // 0x142328033: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8201;

    // 0x14232803d: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8219;

    // 0x142328047: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t607;
    *(uint8_t*)0x7fff001fedd6 = t608;
    *(uint8_t*)0x7fff001fedd5 = t609;
    *(uint8_t*)0x7fff001fedd4 = t610;
    *(uint8_t*)0x7fff001fedd3 = t574;
    *(uint8_t*)0x7fff001fedd2 = t575;
    *(uint8_t*)0x7fff001fedd1 = t576;
    *(uint64_t*)0x7fff001fedd0 = v8237;

    // 0x14232804e: and ecx, r10d
    *(bytes<0>*)<sym> = t611;

    // 0x142328051: and ecx, 1
    *(bytes<0>*)<sym> = t612;

    // 0x142328057: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t613;
    *(uint8_t*)0x7fff001fed86 = t614;
    *(uint8_t*)0x7fff001fed85 = t615;
    *(uint8_t*)0x7fff001fed84 = t616;
    *(uint8_t*)0x7fff001fed83 = t617;
    *(uint8_t*)0x7fff001fed82 = t618;
    *(uint8_t*)0x7fff001fed81 = t619;
    *(uint64_t*)0x7fff001fed80 = v8273;

    // 0x142328068: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t620;
    *(uint8_t*)0x7fff001fee06 = t621;
    *(uint8_t*)0x7fff001fee05 = t622;
    *(uint8_t*)0x7fff001fee04 = t623;
    *(uint8_t*)0x7fff001fee03 = t624;
    *(uint8_t*)0x7fff001fee02 = t625;
    *(uint8_t*)0x7fff001fee01 = t626;
    *(uint64_t*)0x7fff001fee00 = v8297;

    // 0x142328076: or eax, r12d
    *(bytes<0>*)<sym> = t627;

    // 0x142328079: lea esi, [rdx + r12]
    *(bytes<0>*)<sym> = t627;

    // 0x14232807d: mov dword ptr [rbp - 0x90], esi
    *(uint8_t*)0x7fff001feda3 = t628;
    *(uint8_t*)0x7fff001feda2 = t629;
    *(uint8_t*)0x7fff001feda1 = t630;
    *(uint32_t*)0x7fff001feda0 = v8330;

    // 0x142328097: and ecx, edx
    *(bytes<0>*)<sym> = t631;

    // 0x1423280b8: lea edi, [rsi + r12]
    *(bytes<0>*)<sym> = t632;

    // 0x1423280bc: or esi, r12d
    *(bytes<0>*)<sym> = t632;

    // 0x1423280c2: cmp eax, ecx
    *(bytes<0>*)<sym> = t633;

    // 0x1423280cb: cmp r15d, ecx
    *(bytes<0>*)<sym> = t633;

    // 0x1423280d2: add edi, r13d
    *(bytes<0>*)<sym> = t634;

    // 0x1423280d7: and ecx, r10d
    *(bytes<0>*)<sym> = t635;

    // 0x1423280da: sub edi, esi
    *(bytes<0>*)<sym> = t636;

    // 0x1423280dc: sub edi, r9d
    *(bytes<0>*)<sym> = t637;

    // 0x1423280df: and r10d, edi
    *(bytes<0>*)<sym> = t638;

    // 0x1423280f8: or edi, edx
    *(bytes<0>*)<sym> = t639;

    // 0x1423280fc: cmp ebx, ecx
    *(bytes<0>*)<sym> = t640;

    // 0x142328101: add r12d, r13d
    *(bytes<0>*)<sym> = t641;

    // 0x142328106: test r12d, 0x1ffffff
    *(bytes<0>*)<sym> = t642;

    // 0x142328110: and ebx, r13d
    *(bytes<0>*)<sym> = t643;

    // 0x142328113: or ebx, eax
    *(bytes<0>*)<sym> = t644;

    // 0x142328117: cmp r10d, ecx
    *(bytes<0>*)<sym> = t645;

    // 0x14232811d: add esi, r9d
    *(bytes<0>*)<sym> = t646;

    // 0x142328120: neg esi
    *(bytes<0>*)<sym> = t647;

    // 0x142328124: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t648;

    // 0x14232812d: and ecx, r9d
    *(bytes<0>*)<sym> = t649;

    // 0x142328130: or ecx, eax
    *(bytes<0>*)<sym> = t650;

    // 0x142328132: add ecx, edi
    *(bytes<0>*)<sym> = t651;

    // 0x142328134: add r8d, edx
    *(bytes<0>*)<sym> = t639;

    // 0x142328137: add r8d, ebx
    *(bytes<0>*)<sym> = t652;

    // 0x14232813a: sub r8d, ecx
    *(bytes<0>*)<sym> = t653;

    // 0x142328158: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t654;
    *(uint8_t*)0x7fff001fedf6 = t655;
    *(uint8_t*)0x7fff001fedf5 = t656;
    *(uint8_t*)0x7fff001fedf4 = t657;
    *(uint8_t*)0x7fff001fedf3 = t658;
    *(uint8_t*)0x7fff001fedf2 = t659;
    *(uint8_t*)0x7fff001fedf1 = t660;
    *(uint64_t*)0x7fff001fedf0 = v8727;

    // 0x142328164: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t661;
    *(uint8_t*)0x7fff001fed9e = t662;
    *(uint8_t*)0x7fff001fed9d = t663;
    *(uint8_t*)0x7fff001fed9c = t664;
    *(uint8_t*)0x7fff001fed9b = t665;
    *(uint8_t*)0x7fff001fed9a = t666;
    *(uint8_t*)0x7fff001fed99 = t667;
    *(uint64_t*)0x7fff001fed98 = v8748;

    // 0x14232817e: and edi, edx
    *(bytes<0>*)<sym> = t668;

    // 0x1423281a2: lea edx, [r8 + r12]
    *(bytes<0>*)<sym> = t669;

    // 0x1423281a6: or r8d, r12d
    *(bytes<0>*)<sym> = t669;

    // 0x1423281ac: cmp eax, edi
    *(bytes<0>*)<sym> = t670;

    // 0x1423281b4: cmp r11d, edi
    *(bytes<0>*)<sym> = t670;

    // 0x1423281ba: add edx, r13d
    *(bytes<0>*)<sym> = t671;

    // 0x1423281c0: and r9d, ebx
    *(bytes<0>*)<sym> = t672;

    // 0x1423281c3: sub edx, r8d
    *(bytes<0>*)<sym> = t673;

    // 0x1423281c6: sub edx, eax
    *(bytes<0>*)<sym> = t674;

    // 0x1423281c8: and ebx, edx
    *(bytes<0>*)<sym> = t675;

    // 0x1423281d5: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t676;
    *(uint8_t*)0x7fff001fee16 = t677;
    *(uint8_t*)0x7fff001fee15 = t678;
    *(uint8_t*)0x7fff001fee14 = t679;
    *(uint8_t*)0x7fff001fee13 = t680;
    *(uint8_t*)0x7fff001fee12 = t681;
    *(uint8_t*)0x7fff001fee11 = t682;
    *(uint64_t*)0x7fff001fee10 = v8930;

    // 0x1423281dd: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8948;

    // 0x1423281e4: or edx, esi
    *(bytes<0>*)<sym> = t683;

    // 0x1423281e8: cmp ecx, r9d
    *(bytes<0>*)<sym> = t684;

    // 0x142328207: mov qword ptr [rcx + r10], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8997;

    // 0x14232820b: add r12d, r13d
    *(bytes<0>*)<sym> = t685;

    // 0x142328210: test r12d, 0x7fffff
    *(bytes<0>*)<sym> = t686;

    // 0x14232821a: and ecx, r13d
    *(bytes<0>*)<sym> = t687;

    // 0x14232821d: or ecx, edi
    *(bytes<0>*)<sym> = t688;

    // 0x142328221: cmp ebx, r9d
    *(bytes<0>*)<sym> = t689;

    // 0x14232822c: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t690;
    *(uint8_t*)0x7fff001fee46 = t691;
    *(uint8_t*)0x7fff001fee45 = t692;
    *(uint8_t*)0x7fff001fee44 = t693;
    *(uint8_t*)0x7fff001fee43 = t694;
    *(uint8_t*)0x7fff001fee42 = t695;
    *(uint8_t*)0x7fff001fee41 = t696;
    *(uint64_t*)0x7fff001fee40 = v9068;

    // 0x142328230: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t697;
    *(uint8_t*)0x7fff001fee4e = t698;
    *(uint8_t*)0x7fff001fee4d = t699;
    *(uint8_t*)0x7fff001fee4c = t700;
    *(uint8_t*)0x7fff001fee4b = t701;
    *(uint8_t*)0x7fff001fee4a = t702;
    *(uint8_t*)0x7fff001fee49 = t703;
    *(uint64_t*)0x7fff001fee48 = v8168;

    // 0x142328239: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t704;
    *(uint8_t*)0x7fff001fee76 = t705;
    *(uint8_t*)0x7fff001fee75 = t706;
    *(uint8_t*)0x7fff001fee74 = t707;
    *(uint8_t*)0x7fff001fee73 = t708;
    *(uint8_t*)0x7fff001fee72 = t709;
    *(uint8_t*)0x7fff001fee71 = t710;
    *(uint64_t*)0x7fff001fee70 = v9092;

    // 0x142328242: add r8d, eax
    *(bytes<0>*)<sym> = t711;

    // 0x142328245: neg r8d
    *(bytes<0>*)<sym> = t712;

    // 0x14232824a: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t713;

    // 0x142328254: and ebx, eax
    *(bytes<0>*)<sym> = t714;

    // 0x142328256: or ebx, edi
    *(bytes<0>*)<sym> = t715;

    // 0x142328258: add ebx, edx
    *(bytes<0>*)<sym> = t716;

    // 0x14232825e: add edx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t683;

    // 0x142328261: add edx, ecx
    *(bytes<0>*)<sym> = t717;

    // 0x142328263: sub edx, ebx
    *(bytes<0>*)<sym> = t718;

    // 0x1423282b0: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t719;
    *(uint8_t*)0x7fff001fef2e = t720;
    *(uint8_t*)0x7fff001fef2d = t721;
    *(uint8_t*)0x7fff001fef2c = t722;
    *(uint8_t*)0x7fff001fef2b = t723;
    *(uint8_t*)0x7fff001fef2a = t724;
    *(uint8_t*)0x7fff001fef29 = t725;
    *(uint64_t*)0x7fff001fef28 = v9276;

    // 0x1423282e0: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423282e7: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14232832c: lea ecx, [rdx + rax]
    *(bytes<0>*)<sym> = t726;

    // 0x14232834d: cmp r8b, cl
    *(bytes<0>*)<sym> = t727;

    // 0x142328353: cmp cl, dl
    *(bytes<0>*)<sym> = t728;

    // 0x142328371: movzx ecx, dl
    *(bytes<0>*)<sym> = t729;
    *(bytes<0>*)<sym> = t730;

    // 0x142328398: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9604;

    // 0x1423283fe: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t731;
    *(uint8_t*)0x7fff001fef3e = t732;
    *(uint8_t*)0x7fff001fef3d = t733;
    *(uint8_t*)0x7fff001fef3c = t734;
    *(uint8_t*)0x7fff001fef3b = t735;
    *(uint8_t*)0x7fff001fef3a = t736;
    *(uint8_t*)0x7fff001fef39 = t737;
    *(uint64_t*)0x7fff001fef38 = v9711;

    // 0x142328523: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t738;
    *(uint8_t*)0x7fff001fef66 = t739;
    *(uint8_t*)0x7fff001fef65 = t740;
    *(uint8_t*)0x7fff001fef64 = t741;
    *(uint8_t*)0x7fff001fef63 = t742;
    *(uint8_t*)0x7fff001fef62 = t743;
    *(uint8_t*)0x7fff001fef61 = t744;
    *(uint64_t*)0x7fff001fef60 = v10004;

    // 0x142328547: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t745;
    *(uint8_t*)0x7fff001fefb6 = t746;
    *(uint8_t*)0x7fff001fefb5 = t747;
    *(uint8_t*)0x7fff001fefb4 = t748;
    *(uint8_t*)0x7fff001fefb3 = t749;
    *(uint8_t*)0x7fff001fefb2 = t750;
    *(uint8_t*)0x7fff001fefb1 = t751;
    *(uint64_t*)0x7fff001fefb0 = v10039;

    // 0x142328599: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t752;
    *(uint8_t*)0x7fff001fefde = t753;
    *(uint8_t*)0x7fff001fefdd = t754;
    *(uint8_t*)0x7fff001fefdc = t755;
    *(uint8_t*)0x7fff001fefdb = t756;
    *(uint8_t*)0x7fff001fefda = t757;
    *(uint8_t*)0x7fff001fefd9 = t758;
    *(uint64_t*)0x7fff001fefd8 = v10140;

    // 0x1403900e7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = 0x1403900ec;

    // 0x1403900f4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint64_t*)0x7fff001feff8 = 0x1403900f8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t759;
    *(uint8_t*)0x7fff001feff6 = t760;
    *(uint8_t*)0x7fff001feff5 = t761;
    *(uint8_t*)0x7fff001feff4 = t762;
    *(uint8_t*)0x7fff001feff3 = t763;
    *(uint8_t*)0x7fff001feff2 = t764;
    *(uint8_t*)0x7fff001feff1 = t765;
    *(uint64_t*)0x7fff001feff0 = v10283;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t766;
    *(uint8_t*)0x7fff001fefee = t767;
    *(uint8_t*)0x7fff001fefed = t768;
    *(uint8_t*)0x7fff001fefec = t769;
    *(uint8_t*)0x7fff001fefeb = t770;
    *(uint8_t*)0x7fff001fefea = t771;
    *(uint8_t*)0x7fff001fefe9 = t772;
    *(uint64_t*)0x7fff001fefe8 = v10291;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t773;
    *(uint8_t*)0x7fff001fefe6 = t774;
    *(uint8_t*)0x7fff001fefe5 = t775;
    *(uint8_t*)0x7fff001fefe4 = t776;
    *(uint8_t*)0x7fff001fefe3 = t777;
    *(uint8_t*)0x7fff001fefe2 = t778;
    *(uint8_t*)0x7fff001fefe1 = t779;
    *(uint64_t*)0x7fff001fefe0 = v10323;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t780;
    *(uint8_t*)0x7fff001fefde = t781;
    *(uint8_t*)0x7fff001fefdd = t782;
    *(uint8_t*)0x7fff001fefdc = t783;
    *(uint8_t*)0x7fff001fefdb = t784;
    *(uint8_t*)0x7fff001fefda = t785;
    *(uint8_t*)0x7fff001fefd9 = t786;
    *(uint64_t*)0x7fff001fefd8 = v10321;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;
```
