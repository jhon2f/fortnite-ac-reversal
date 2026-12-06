# Devirtualized pseudocode — chain driver_1404018b3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404018b3` |
| seed | `0xd17bd775935c707b` |
| insns_emulated | `1097` |
| expected_insns | `2227` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 978 |
| raw mem_writes | 1260 |
| stmts after lifting | 2238 |
| constant-only writes before fold | 1300 |
| constant-only writes after fold  | 1300 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 726 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef20
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v3105 - v2871)
    t2 = (v3237 - v3058)
    t3 = (v3239 + v3230)
    t4 = (v3255 + v3247)
    t5 = (v3940 + v3058)
    t6 = (v3948 - v3148)
    t7 = (v3956 - v3278)
    t8 = (v3972 + v3966)
    t9 = (v3996 + v4006)
   t10 = (v4923 ^ v4919)
   t11 = (v4925 * v4919)
   t12 = (v4936 >> 0x3c)
   t13 = (v4945 >> 0x20)
   t14 = (v4947 >> (zext<64>(extract<7:0>(v4938)) & 0x3f))
   t15 = (v4963 ^ v4961)
   t16 = (v4967 * v4961)
   t17 = (v4978 >> 0x3c)
   t18 = (v4987 >> 0x20)
   t19 = (v4989 >> (zext<64>(extract<7:0>(v4980)) & 0x3f))
   t20 = (v4954 ^ v4932)
   t21 = (v5003 * v4919)
   t22 = (v4996 ^ v4974)
   t23 = (v5014 * v4961)
   t24 = (v5021 ^ v5010)
   t25 = (v5032 ^ v5025)
   t26 = (v5043 ^ v5041)
   t27 = (v5045 * v5041)
   t28 = (v5056 >> 0x3c)
   t29 = (v5065 >> 0x20)
   t30 = (v5067 >> (zext<64>(extract<7:0>(v5058)) & 0x3f))
   t31 = (v5074 ^ v5052)
   t32 = (v5081 * v5041)
   t33 = (v5088 ^ v5010)
   t34 = (v5099 ^ v5092)
   t35 = (v5110 ^ v5108)
   t36 = (v5112 * v5108)
   t37 = (v5123 >> 0x3c)
   t38 = (v5132 >> 0x20)
   t39 = (v5134 >> (zext<64>(extract<7:0>(v5125)) & 0x3f))
   t40 = (v5101 | v5034)
   t41 = (v5141 ^ v5119)
   t42 = (v5155 * v5108)
   t43 = (v5162 ^ v5010)
   t44 = (v5173 ^ v5166)
   t45 = (v5175 | v5148)
   t46 = concat(0x0, ((v5274 == 1) ? 0x1 : 0x0))
   t47 = (v5280 ^ v5278)
   t48 = (v5282 * v5278)
   t49 = (v5293 >> 0x3c)
   t50 = (v5302 >> 0x20)
   t51 = (v5304 >> (zext<64>(extract<7:0>(v5295)) & 0x3f))
   t52 = zext<?>(v5318)
   t53 = (v5311 ^ v5289)
   t54 = (v5326 * v5278)
   t55 = (v5333 ^ v5010)
   t56 = (v5363 - v5258)
   t57 = (v5415 + v5365)
   t58 = (v5417 * v5319)
   t59 = (v5674 - v5644)
   t60 = (v5690 + v5682)
   t61 = (v5682 + v5793)
   t62 = (v5811 - v5713)
   t63 = (v5821 + v5813)
   t64 = (v5682 - v5713)
   t65 = (v5951 + v5943)
   t66 = (v5943 - v5963)
   t67 = (v5988 + v5980)
   t68 = (v5990 + v5882)
   t69 = (v6029 + v5644)
   t70 = (v6037 + v5713)
   t71 = (v6053 + v5963)
   t72 = (v6061 + v6073)
   t73 = (v6075 + v6069)
   t74 = (v5648 | v5245)
   t75 = (v6102 * v6120)
   t76 = (v6126 * v6122)
   t77 = (v6132 * v6122)
   t78 = (v6138 * v6120)
   t79 = (v6157 * v6155)
   t80 = (v6163 * v6120)
   t81 = (v6159 + v6134)
   t82 = (v6182 + v6174)
   t83 = (v6134 - v6192)
   t84 = (v6207 + v6170)
   t85 = zext<?>(v6240)
   t86 = zext<?>(v6243)
   t87 = zext<?>(v6253)
   t88 = zext<?>(v6256)
   t89 = zext<?>(v6264)
   t90 = zext<?>(v6273)
   t91 = zext<?>(v6282)
   t92 = zext<?>(v6290)
   t93 = zext<?>(v6299)
   t94 = zext<?>(v6302)
   t95 = zext<?>(v6311)
   t96 = (v6319 >> 0x1c)
   t97 = zext<?>(v6328)
   t98 = zext<?>(v6331)
   t99 = (v6339 >> 0x1b)
  t100 = zext<?>(v6348)
  t101 = concat(0x0, (((~(v6365) & ~(v6369)) == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v6381)
  t103 = zext<?>(v6392)
  t104 = zext<?>(v6401)
  t105 = (v6402 << 0x1c)
  t106 = (v6312 | v6412)
  t107 = zext<?>(v6426)
  t108 = zext<?>(v6434)
  t109 = (v6442 >> 0x38)
  t110 = (v6238 >> 0x37)
  t111 = concat(extract<63:8>(v6451), (extract<7:0>(v6451) & 0x44))
  t112 = concat(extract<63:8>(v6412), (((~(v6467) & ~(v6471)) == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v6488)
  t114 = zext<?>(v6496)
  t115 = concat(extract<63:8>(v6497), ((v6510 == 1) ? 0x1 : 0x0))
  t116 = concat(0x0, ((((~(v6365) & ~(v6369)) == 1) ? 0x1 : 0x0) & ((v6510 == 1) ? 0x1 : 0x0)))
  t117 = concat(0x0, (((((~(v6365) & ~(v6369)) == 1) ? 0x1 : 0x0) & ((v6510 == 1) ? 0x1 : 0x0)) | (((~(v6467) & ~(v6471)) == 1) ? 0x1 : 0x0)))
  t118 = concat(0x0, ((((((~(v6365) & ~(v6369)) == 1) ? 0x1 : 0x0) & ((v6510 == 1) ? 0x1 : 0x0)) | (((~(v6467) & ~(v6471)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6451) & 0x44)))
  t119 = concat(extract<63:8>(v6444), (extract<7:0>(v6444) + zext<?>(v6537)))
  t120 = concat(extract<63:8>(v6444), ((extract<7:0>(v6444) + zext<?>(v6537)) - ((((((~(v6365) & ~(v6369)) == 1) ? 0x1 : 0x0) & ((v6510 == 1) ? 0x1 : 0x0)) | (((~(v6467) & ~(v6471)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6451) & 0x44))))
  t121 = (v6559 & v6419)
  t122 = (v6561 + v6174)
  t123 = concat(extract<63:8>(v6444), (((extract<7:0>(v6444) + zext<?>(v6537)) - ((((((~(v6365) & ~(v6369)) == 1) ? 0x1 : 0x0) & ((v6510 == 1) ? 0x1 : 0x0)) | (((~(v6467) & ~(v6471)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6451) & 0x44))) + 0x22))
  t124 = zext<?>(v6585)
  t125 = (v6586 << 0x38)
  t126 = (v6568 - v6595)
  t127 = (v6597 + v6588)
  t128 = (v6128 + v6140)
  t129 = (v6613 + v6595)
  t130 = (v6605 - v6232)
  t131 = (v6621 + v6232)
  t132 = (v6637 + v6645)
  t133 = (v6685 * v6687)
  t134 = (v6693 * v6689)
  t135 = (v6695 + v4594)
  t136 = (v6723 - v6719)
  t137 = (v6733 + v6725)
  t138 = (v6735 * v5319)
  t139 = (v6760 - v6743)
  t140 = (v6787 - v2792)
  t141 = (v6797 + v6789)
  t142 = (v6811 * v6683)
  t143 = (v6683 * v6834)
  t144 = (v6846 + v6836)
  t145 = (v6836 - v6858)
  t146 = (v6870 + v6862)
  t147 = (v6891 * v6689)
  t148 = (v6956 + v6893)
  t149 = (v6948 + v6893)
  t150 = (v6982 + v6978)
  t151 = (v6968 - v6978)
  t152 = (v6960 - v6978)
  t153 = (v6984 + v7010)
  t154 = (v7000 - v7010)
  t155 = (v7032 + v7014)
  t156 = (v7204 - v7206)
  t157 = (v7216 + v7206)
  t158 = (v7249 + v7241)
  t159 = (v7259 + v6743)
  t160 = (v7283 + v7275)
  t161 = (v7285 + v7293)
  t162 = (v7353 + v7345)
  t163 = (v7345 - v7363)
  t164 = (v7375 + v7367)
  t165 = (v7389 + v3019)
  t166 = (v7391 + v6858)
  t167 = (v7407 + v7363)
  t168 = (v7415 + v7385)
  t169 = (v7423 + v6083)
  t170 = (v7439 + v7431)
  t171 = (v7627 * v7625)
  t172 = (v7633 >> 0x20)
  t173 = (v7642 >> 0x3c)
  t174 = (v7651 >> (zext<64>(extract<7:0>(v7644)) & 0x3f))
  t175 = (v7653 ^ v7629)
  t176 = (v7668 * v7625)
  t177 = (v7675 ^ v7623)
  t178 = (v7635 >> (zext<64>(extract<7:0>(v7644)) & 0x3f))
  t179 = (v7686 ^ v7629)
  t180 = (v7693 * v7625)
  t181 = (v7700 ^ v7623)
  t182 = (v7711 * v7704)
  t183 = (v7717 ^ v7713)
  t184 = (v7743 * v7679)
  t185 = -(v7745)
  t186 = (v7776 * v7704)
  t187 = (v7782 ^ v7778)
  t188 = (v7791 * v7679)
  t189 = -(v7793)
  t190 = (v7719 + v7533)
  t191 = (v7828 * v7704)
  t192 = (v7834 ^ v7830)
  t193 = concat(extract<63:8>(v7843), 0x0)
  t194 = concat(extract<63:8>(v7843), 0x8)
  t195 = extract<63:56>(v2048)
  t196 = extract<55:48>(v2048)
  t197 = extract<47:40>(v2048)
  t198 = extract<39:32>(v2048)
  t199 = extract<31:24>(v2048)
  t200 = extract<23:16>(v2048)
  t201 = extract<15:8>(v2048)
  t202 = extract<63:56>(v2050)
  t203 = extract<55:48>(v2050)
  t204 = extract<47:40>(v2050)
  t205 = extract<39:32>(v2050)
  t206 = extract<31:24>(v2050)
  t207 = extract<23:16>(v2050)
  t208 = extract<15:8>(v2050)
  t209 = extract<63:56>(v2054)
  t210 = extract<55:48>(v2054)
  t211 = extract<47:40>(v2054)
  t212 = extract<39:32>(v2054)
  t213 = extract<31:24>(v2054)
  t214 = extract<23:16>(v2054)
  t215 = extract<15:8>(v2054)
  t216 = extract<63:56>(v2058)
  t217 = extract<55:48>(v2058)
  t218 = extract<47:40>(v2058)
  t219 = extract<39:32>(v2058)
  t220 = extract<31:24>(v2058)
  t221 = extract<23:16>(v2058)
  t222 = extract<15:8>(v2058)
  t223 = extract<63:56>(v2056)
  t224 = extract<55:48>(v2056)
  t225 = extract<47:40>(v2056)
  t226 = extract<39:32>(v2056)
  t227 = extract<31:24>(v2056)
  t228 = extract<23:16>(v2056)
  t229 = extract<15:8>(v2056)
  t230 = extract<63:56>(v2051)
  t231 = extract<55:48>(v2051)
  t232 = extract<47:40>(v2051)
  t233 = extract<39:32>(v2051)
  t234 = extract<31:24>(v2051)
  t235 = extract<23:16>(v2051)
  t236 = extract<15:8>(v2051)
  t237 = extract<63:56>(v2053)
  t238 = extract<55:48>(v2053)
  t239 = extract<47:40>(v2053)
  t240 = extract<39:32>(v2053)
  t241 = extract<31:24>(v2053)
  t242 = extract<23:16>(v2053)
  t243 = extract<15:8>(v2053)
  t244 = extract<63:56>(v2055)
  t245 = extract<55:48>(v2055)
  t246 = extract<47:40>(v2055)
  t247 = extract<39:32>(v2055)
  t248 = extract<31:24>(v2055)
  t249 = extract<23:16>(v2055)
  t250 = extract<15:8>(v2055)
  t251 = extract<63:56>(v2057)
  t252 = extract<55:48>(v2057)
  t253 = extract<47:40>(v2057)
  t254 = extract<39:32>(v2057)
  t255 = extract<31:24>(v2057)
  t256 = extract<23:16>(v2057)
  t257 = extract<15:8>(v2057)
  t258 = extract<63:56>(v2403)
  t259 = extract<55:48>(v2403)
  t260 = extract<47:40>(v2403)
  t261 = extract<39:32>(v2403)
  t262 = extract<31:24>(v2403)
  t263 = extract<23:16>(v2403)
  t264 = extract<15:8>(v2403)
  t265 = extract<63:56>(v2059)
  t266 = extract<55:48>(v2059)
  t267 = extract<47:40>(v2059)
  t268 = extract<39:32>(v2059)
  t269 = extract<31:24>(v2059)
  t270 = extract<23:16>(v2059)
  t271 = extract<15:8>(v2059)
  t272 = extract<63:56>(v2049)
  t273 = extract<55:48>(v2049)
  t274 = extract<47:40>(v2049)
  t275 = extract<39:32>(v2049)
  t276 = extract<31:24>(v2049)
  t277 = extract<23:16>(v2049)
  t278 = extract<15:8>(v2049)
  t279 = extract<63:56>(v2805)
  t280 = extract<55:48>(v2805)
  t281 = extract<47:40>(v2805)
  t282 = extract<39:32>(v2805)
  t283 = extract<31:24>(v2805)
  t284 = extract<23:16>(v2805)
  t285 = extract<15:8>(v2805)
  t286 = extract<63:56>(v2976)
  t287 = extract<55:48>(v2976)
  t288 = extract<47:40>(v2976)
  t289 = extract<39:32>(v2976)
  t290 = extract<31:24>(v2976)
  t291 = extract<23:16>(v2976)
  t292 = extract<15:8>(v2976)
  t293 = extract<63:56>(v3006)
  t294 = extract<55:48>(v3006)
  t295 = extract<47:40>(v3006)
  t296 = extract<39:32>(v3006)
  t297 = extract<31:24>(v3006)
  t298 = extract<23:16>(v3006)
  t299 = extract<15:8>(v3006)
  t300 = extract<63:56>(v3045)
  t301 = extract<55:48>(v3045)
  t302 = extract<47:40>(v3045)
  t303 = extract<39:32>(v3045)
  t304 = extract<31:24>(v3045)
  t305 = extract<23:16>(v3045)
  t306 = extract<15:8>(v3045)
  t307 = extract<63:56>(v3058)
  t308 = extract<55:48>(v3058)
  t309 = extract<47:40>(v3058)
  t310 = extract<39:32>(v3058)
  t311 = extract<31:24>(v3058)
  t312 = extract<23:16>(v3058)
  t313 = extract<15:8>(v3058)
  t314 = extract<63:56>(v3071)
  t315 = extract<55:48>(v3071)
  t316 = extract<47:40>(v3071)
  t317 = extract<39:32>(v3071)
  t318 = extract<31:24>(v3071)
  t319 = extract<23:16>(v3071)
  t320 = extract<15:8>(v3071)
  t321 = extract<63:56>(v3257)
  t322 = extract<55:48>(v3257)
  t323 = extract<47:40>(v3257)
  t324 = extract<39:32>(v3257)
  t325 = extract<31:24>(v3257)
  t326 = extract<23:16>(v3257)
  t327 = extract<15:8>(v3257)
  t328 = (extract<31:0>(v5276) & 0x1)
  t329 = extract<63:56>(v5344)
  t330 = extract<55:48>(v5344)
  t331 = extract<47:40>(v5344)
  t332 = extract<39:32>(v5344)
  t333 = extract<31:24>(v5344)
  t334 = extract<23:16>(v5344)
  t335 = extract<15:8>(v5344)
  t336 = extract<63:56>(v5319)
  t337 = extract<55:48>(v5319)
  t338 = extract<47:40>(v5319)
  t339 = extract<39:32>(v5319)
  t340 = extract<31:24>(v5318)
  t341 = extract<23:16>(v5318)
  t342 = extract<15:8>(v5318)
  t343 = extract<63:56>(v6083)
  t344 = extract<55:48>(v6083)
  t345 = extract<47:40>(v6083)
  t346 = extract<39:32>(v6083)
  t347 = extract<31:24>(v6083)
  t348 = extract<23:16>(v6083)
  t349 = extract<15:8>(v6083)
  t350 = extract<63:56>(v6102)
  t351 = extract<55:48>(v6102)
  t352 = extract<47:40>(v6102)
  t353 = extract<39:32>(v6102)
  t354 = extract<31:24>(v6102)
  t355 = extract<23:16>(v6102)
  t356 = extract<15:8>(v6102)
  t357 = extract<63:56>(v6140)
  t358 = extract<55:48>(v6140)
  t359 = extract<47:40>(v6140)
  t360 = extract<39:32>(v6140)
  t361 = extract<31:24>(v6140)
  t362 = extract<23:16>(v6140)
  t363 = extract<15:8>(v6140)
  t364 = extract<63:56>(v6192)
  t365 = extract<55:48>(v6192)
  t366 = extract<47:40>(v6192)
  t367 = extract<39:32>(v6192)
  t368 = extract<31:24>(v6192)
  t369 = extract<23:16>(v6192)
  t370 = extract<15:8>(v6192)
  t371 = extract<31:0>(v6238)
  t372 = (v6240 & 0xfffffff)
  t373 = (v6253 & 0x6b3e76d)
  t374 = (v6256 + v6256)
  t375 = (0x6b3e76d + extract<31:0>(v6238))
  t376 = (v6273 & 0xfffffff)
  t377 = -(v6264)
  t378 = extract<31:0>((v6238 + v6291))
  t379 = (v6299 + 0x6b3e76d)
  t380 = (v6302 & 0xfffffff)
  t381 = extract<31:0>(v6321)
  t382 = (v6328 & 0xfffffff)
  t383 = (extract<31:0>(v6341) & 0xf00e444)
  t384 = (v6311 - v6282)
  t385 = (v6282 - v6243)
  t386 = ((extract<31:0>(v6321) + 0x7807222) + zext<?>(v6375))
  t387 = (v6381 - v6348)
  t388 = (v6392 - extract<31:0>(v6371))
  t389 = (v6401 & 0xfffffff)
  t390 = (v6381 & 0xfffffff)
  t391 = (v6426 - v6434)
  t392 = (v6348 | extract<31:0>(v6371))
  t393 = -(v6488)
  t394 = (v6496 & 0xfffffff)
  t395 = (v6434 - v6331)
  t396 = (((extract<7:0>(v6444) + zext<?>(v6537)) - ((((((~(v6365) & ~(v6369)) == 1) ? 0x1 : 0x0) & ((v6510 == 1) ? 0x1 : 0x0)) | (((~(v6467) & ~(v6471)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6451) & 0x44))) + 0x22)
  t397 = zext<?>(v6584)
  t398 = extract<63:56>(v6659)
  t399 = extract<55:48>(v6659)
  t400 = extract<47:40>(v6659)
  t401 = extract<39:32>(v6659)
  t402 = extract<31:24>(v6659)
  t403 = extract<23:16>(v6659)
  t404 = extract<15:8>(v6659)
  t405 = extract<63:56>(v6649)
  t406 = extract<55:48>(v6649)
  t407 = extract<47:40>(v6649)
  t408 = extract<39:32>(v6649)
  t409 = extract<31:24>(v6649)
  t410 = extract<23:16>(v6649)
  t411 = extract<15:8>(v6649)
  t412 = extract<63:56>(v6743)
  t413 = extract<55:48>(v6743)
  t414 = extract<47:40>(v6743)
  t415 = extract<39:32>(v6743)
  t416 = extract<31:24>(v6743)
  t417 = extract<23:16>(v6743)
  t418 = extract<15:8>(v6743)
  t419 = extract<63:56>(v6768)
  t420 = extract<55:48>(v6768)
  t421 = extract<47:40>(v6768)
  t422 = extract<39:32>(v6768)
  t423 = extract<31:24>(v6768)
  t424 = extract<23:16>(v6768)
  t425 = extract<15:8>(v6768)
  t426 = extract<63:56>(v6819)
  t427 = extract<55:48>(v6819)
  t428 = extract<47:40>(v6819)
  t429 = extract<39:32>(v6819)
  t430 = extract<31:24>(v6819)
  t431 = extract<23:16>(v6819)
  t432 = extract<15:8>(v6819)
  t433 = extract<63:56>(v7036)
  t434 = extract<55:48>(v7036)
  t435 = extract<47:40>(v7036)
  t436 = extract<39:32>(v7036)
  t437 = extract<31:24>(v7036)
  t438 = extract<23:16>(v7036)
  t439 = extract<15:8>(v7036)
  t440 = extract<63:56>(v7189)
  t441 = extract<55:48>(v7189)
  t442 = extract<47:40>(v7189)
  t443 = extract<39:32>(v7189)
  t444 = extract<31:24>(v7189)
  t445 = extract<23:16>(v7189)
  t446 = extract<15:8>(v7189)
  t447 = extract<63:56>(v7220)
  t448 = extract<55:48>(v7220)
  t449 = extract<47:40>(v7220)
  t450 = extract<39:32>(v7220)
  t451 = extract<31:24>(v7220)
  t452 = extract<23:16>(v7220)
  t453 = extract<15:8>(v7220)
  t454 = extract<63:56>(v7297)
  t455 = extract<55:48>(v7297)
  t456 = extract<47:40>(v7297)
  t457 = extract<39:32>(v7297)
  t458 = extract<31:24>(v7297)
  t459 = extract<23:16>(v7297)
  t460 = extract<15:8>(v7297)
  t461 = extract<63:56>(v7513)
  t462 = extract<55:48>(v7513)
  t463 = extract<47:40>(v7513)
  t464 = extract<39:32>(v7513)
  t465 = extract<31:24>(v7513)
  t466 = extract<23:16>(v7513)
  t467 = extract<15:8>(v7513)
  t468 = extract<63:56>(v7489)
  t469 = extract<55:48>(v7489)
  t470 = extract<47:40>(v7489)
  t471 = extract<39:32>(v7489)
  t472 = extract<31:24>(v7489)
  t473 = extract<23:16>(v7489)
  t474 = extract<15:8>(v7489)
  t475 = extract<63:56>(v7497)
  t476 = extract<55:48>(v7497)
  t477 = extract<47:40>(v7497)
  t478 = extract<39:32>(v7497)
  t479 = extract<31:24>(v7497)
  t480 = extract<23:16>(v7497)
  t481 = extract<15:8>(v7497)
  t482 = extract<63:56>(v7529)
  t483 = extract<55:48>(v7529)
  t484 = extract<47:40>(v7529)
  t485 = extract<39:32>(v7529)
  t486 = extract<31:24>(v7529)
  t487 = extract<23:16>(v7529)
  t488 = extract<15:8>(v7529)
  t489 = extract<63:56>(v7527)
  t490 = extract<55:48>(v7527)
  t491 = extract<47:40>(v7527)
  t492 = extract<39:32>(v7527)
  t493 = extract<31:24>(v7527)
  t494 = extract<23:16>(v7527)
  t495 = extract<15:8>(v7527)
  t496 = extract<63:56>(-(v7784))
  t497 = extract<55:48>(-(v7784))
  t498 = extract<47:40>(-(v7784))
  t499 = extract<39:32>(-(v7784))
  t500 = extract<31:24>(-(v7784))
  t501 = extract<23:16>(-(v7784))
  t502 = extract<15:8>(-(v7784))
  t503 = -(v7784)
  t504 = (v7843 - 0x40)
  t505 = (v7843 - 0x320)
  t506 = extract<63:56>(v7824)
  t507 = extract<55:48>(v7824)
  t508 = extract<47:40>(v7824)
  t509 = extract<39:32>(v7824)
  t510 = extract<31:24>(v7824)
  t511 = extract<23:16>(v7824)
  t512 = extract<15:8>(v7824)
  t513 = extract<63:56>(v7843)
  t514 = extract<55:48>(v7843)
  t515 = extract<47:40>(v7843)
  t516 = extract<39:32>(v7843)
  t517 = extract<31:24>(v7843)
  t518 = extract<23:16>(v7843)
  t519 = extract<15:8>(v7843)
  t520 = extract<63:56>(v7851)
  t521 = extract<55:48>(v7851)
  t522 = extract<47:40>(v7851)
  t523 = extract<39:32>(v7851)
  t524 = extract<31:24>(v7851)
  t525 = extract<23:16>(v7851)
  t526 = extract<15:8>(v7851)
  t527 = extract<63:56>(v7872)
  t528 = extract<55:48>(v7872)
  t529 = extract<47:40>(v7872)
  t530 = extract<39:32>(v7872)
  t531 = extract<31:24>(v7872)
  t532 = extract<23:16>(v7872)
  t533 = extract<15:8>(v7872)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d92e61: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14262cbbb: mov rbp, rsp
    rbp = v2770;

    // 0x14262cbc5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14262cbcd: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14262cbe2: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x14262cc09: mov r8, rdx
    r8 = v2859;

    // 0x14262cc0c: mov rax, r12
    rax = v2673;

    // 0x14262cc0f: mov r12, qword ptr [r12 + 0xa8]
    r12 = v2315;

    // 0x14262cc1e: mov r11, rdx
    r11 = v2867;

    // 0x14262cc21: mov rbx, rdx
    rbx = v2867;

    // 0x14262cc27: mov rdx, r11
    rdx = v2873;

    // 0x14262cc3a: imul rsi, r8
    rsi = v2893;

    // 0x14262cc3e: mov r10, r8
    r10 = v2861;

    // 0x14262cc72: mov r8, qword ptr [rax + 0x50]
    r8 = v2054;

    // 0x14262cc7e: mov r9, rsi
    r9 = v2989;

    // 0x14262cc8c: mov rdx, qword ptr [rax + 0x88]
    rdx = v2058;

    // 0x14262cc97: mov rdx, qword ptr [rax + 0xc0]
    rdx = v2390;

    // 0x14262cca5: mov r14, qword ptr [rax + 0xf0]
    r14 = v2406;

    // 0x14262ccb0: mov rdx, qword ptr [rax + 0x120]
    rdx = v2057;

    // 0x14262ccbe: mov r13, qword ptr [rax + 0x150]
    r13 = v2403;

    // 0x14262ccc9: mov rdx, qword ptr [rax + 0x170]
    rdx = v2049;

    // 0x14262cce5: mov rcx, r8
    rcx = v2976;

    // 0x14262cce8: sub rcx, rbx
    rcx = t1;

    // 0x14262cceb: imul rcx, r9
    rcx = v3107;

    // 0x14262ccf9: mov rax, rdi
    rax = v2831;

    // 0x14262cd0f: imul r11, r10
    r11 = v3140;

    // 0x14262cd5a: mov r8, r12
    r8 = v2865;

    // 0x14262cd5d: sub r8, r13
    r8 = t2;

    // 0x14262cd60: add r8, rdi
    r8 = t3;

    // 0x14262cd6d: add rax, r8
    rax = t4;

    // 0x14262cd77: imul r15, rdx
    r15 = v3220;

    // 0x14262cd8c: mov r10, rax
    r10 = v3276;

    // 0x14262cd8f: xor r10, r8
    r10 = v3291;

    // 0x14262cd96: mov rcx, r10
    rcx = v3302;

    // 0x14262cd9d: mov rbx, r10
    rbx = v3302;

    // 0x14262cdb8: mov r14, rax
    r14 = v3276;

    // 0x14262cdbb: xor r14, r10
    r14 = v3342;

    // 0x14262cdc2: mov rcx, r14
    rcx = v3353;

    // 0x14262cdc9: mov r8, r14
    r8 = v3353;

    // 0x14262cdf4: mov r13, rax
    r13 = v3276;

    // 0x14262cdfe: xor r13, r14
    r13 = v3409;

    // 0x14262ce05: mov rcx, r13
    rcx = v3431;

    // 0x14262ce0c: mov rbx, r13
    rbx = v3431;

    // 0x14262ce13: shr rbx, cl
    rbx = v3446;

    // 0x14262ce2a: xor rax, r14
    rax = v3478;

    // 0x14262ce31: mov rcx, rax
    rcx = v3487;

    // 0x14262ce38: mov r13, rax
    r13 = v3487;

    // 0x14262ce3f: shr r13, cl
    r13 = v3502;

    // 0x14262ce4f: or rcx, r10
    rcx = v3402;

    // 0x14262ce69: or rax, rcx
    rax = v3525;

    // 0x14262ce98: mov r10, rax
    r10 = v3634;

    // 0x14262ce9b: mov rdx, rax
    rdx = v3634;

    // 0x14262ce9e: xor r10, rdi
    r10 = v3636;

    // 0x14262cea5: mov rcx, r10
    rcx = v3649;

    // 0x14262ceac: mov r8, r10
    r8 = v3649;

    // 0x14262cec0: mov rbx, rdx
    rbx = v3640;

    // 0x14262cec3: xor rbx, rax
    rbx = v3678;

    // 0x14262ceca: mov rcx, rbx
    rcx = v3689;

    // 0x14262ced1: mov r13, rbx
    r13 = v3689;

    // 0x14262cf07: mov r10, rdx
    r10 = v3640;

    // 0x14262cf0a: xor r10, rdi
    r10 = v3756;

    // 0x14262cf11: mov rcx, r10
    rcx = v3778;

    // 0x14262cf18: mov rbx, r10
    rbx = v3778;

    // 0x14262cf3f: or rcx, rax
    rcx = v3749;

    // 0x14262cf50: mov r10, rdx
    r10 = v3640;

    // 0x14262cf53: xor r10, rax
    r10 = v3861;

    // 0x14262cf5a: mov rcx, r10
    rcx = v3872;

    // 0x14262cf61: mov rbx, r10
    rbx = v3872;

    // 0x14262cf8f: add rsi, qword ptr [rbp - 0x18]
    rsi = t5;

    // 0x14262cf93: sub rsi, r11
    rsi = t6;

    // 0x14262cf96: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3257;

    // 0x14262cf9a: imul rcx, rax
    rcx = v3964;

    // 0x14262cf9e: mov r8, rax
    r8 = v3933;

    // 0x14262cfa1: sub rsi, r15
    rsi = t7;

    // 0x14262cfa4: add rsi, rcx
    rsi = t8;

    // 0x14262cfad: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2989;

    // 0x14262cfb1: imul rsi, rbx
    rsi = v3980;

    // 0x14262cfb5: add r9, rsi
    r9 = t9;

    // 0x14262cfb8: mov r10, qword ptr [rbp - 0x80]
    r10 = v3032;

    // 0x14262cfbc: mov rcx, r10
    rcx = v4018;

    // 0x14262cfcd: mov rax, rcx
    rax = v4022;

    // 0x14262cfd3: mov rsi, rax
    rsi = v4033;

    // 0x14262cfe8: mov r15, qword ptr [rbp - 0x70]
    r15 = v3121;

    // 0x14262d009: add rax, rsi
    rax = v4038;

    // 0x14262d018: lea r11, [rax + rdi]
    r11 = v4095;

    // 0x14262d01f: add rdi, rdi
    rdi = v4099;

    // 0x14262d022: mov rsi, r11
    rsi = v4097;

    // 0x14262d025: sub r11, rdi
    r11 = v4097;

    // 0x14262d028: mov rdi, rax
    rdi = v4079;

    // 0x14262d03e: mov r10, rax
    r10 = v4079;

    // 0x14262d073: mov rsi, rdx
    rsi = v4249;

    // 0x14262d08a: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3019;

    // 0x14262d091: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2818;

    // 0x14262d0b8: imul rsi, qword ptr [rbp - 0x10]
    rsi = v4318;

    // 0x14262d0bd: imul rax, r8
    rax = v4300;

    // 0x14262d0da: imul rdx, rbx
    rdx = v4350;

    // 0x14262d103: mov rcx, r10
    rcx = v4410;

    // 0x14262d133: imul rdx, r8
    rdx = v4432;

    // 0x14262d13e: imul rax, rbx
    rax = v4483;

    // 0x14262d142: mov r11, rbx
    r11 = v4004;

    // 0x14262d149: sub r10, rax
    r10 = v4410;

    // 0x14262d15d: mov r12, rdi
    r12 = v4280;

    // 0x14262d16a: mov rdi, rcx
    rdi = v4517;

    // 0x14262d16d: mov r9, rcx
    r9 = v4517;

    // 0x14262d177: mov rcx, rdi
    rcx = v4536;

    // 0x14262d17e: mov rsi, rdi
    rsi = v4536;

    // 0x14262d188: imul r10, r8
    r10 = v4499;

    // 0x14262d18f: mov r8, r10
    r8 = v4569;

    // 0x14262d1a3: mov rdi, r9
    rdi = v4527;

    // 0x14262d1a6: mov rbx, r9
    rbx = v4527;

    // 0x14262d1b0: mov rcx, rdi
    rcx = v4603;

    // 0x14262d1b7: mov rax, rdi
    rax = v4603;

    // 0x14262d1d5: mov r10, rbx
    r10 = v4594;

    // 0x14262d1df: mov rcx, r10
    rcx = v4661;

    // 0x14262d1e6: mov rdi, r10
    rdi = v4661;

    // 0x14262d211: mov r9, rbx
    r9 = v4594;

    // 0x14262d222: mov rcx, r9
    rcx = v4740;

    // 0x14262d229: mov r10, r9
    r10 = v4740;

    // 0x14262d257: imul r8, r11
    r8 = v4577;

    // 0x14262d275: mov r9, rbx
    r9 = v4594;

    // 0x14262d27f: mov rcx, r9
    rcx = v4847;

    // 0x14262d286: mov r10, r9
    r10 = v4847;

    // 0x14262d2c2: mov r10, qword ptr [rbp - 0x40]
    r10 = v3006;

    // 0x14262d2c6: mov rsi, r10
    rsi = v4921;

    // 0x14262d2c9: xor rsi, rdx
    rsi = t10;

    // 0x14262d2cc: imul rsi, rdx
    rsi = t11;

    // 0x14262d2d0: mov rcx, rsi
    rcx = v4932;

    // 0x14262d2d3: shr rcx, 0x3c
    rcx = t12;

    // 0x14262d2d7: mov rax, rsi
    rax = v4932;

    // 0x14262d2da: shr rax, 0x20
    rax = t13;

    // 0x14262d2de: shr rax, cl
    rax = t14;

    // 0x14262d2eb: mov r9, r10
    r9 = v4921;

    // 0x14262d2ee: mov r8, r10
    r8 = v4921;

    // 0x14262d2f1: xor r9, rdi
    r9 = t15;

    // 0x14262d2f4: imul r9, rdi
    r9 = t16;

    // 0x14262d2f8: mov rcx, r9
    rcx = v4974;

    // 0x14262d2fb: shr rcx, 0x3c
    rcx = t17;

    // 0x14262d2ff: mov r10, r9
    r10 = v4974;

    // 0x14262d302: shr r10, 0x20
    r10 = t18;

    // 0x14262d306: shr r10, cl
    r10 = t19;

    // 0x14262d309: xor rax, rsi
    rax = t20;

    // 0x14262d30c: imul rax, rdx
    rax = t21;

    // 0x14262d310: xor r10, r9
    r10 = t22;

    // 0x14262d313: imul r10, rdi
    r10 = t23;

    // 0x14262d317: xor r10, rax
    r10 = t24;

    // 0x14262d324: xor rsi, r10
    rsi = t25;

    // 0x14262d331: mov rdi, r8
    rdi = v4965;

    // 0x14262d334: xor rdi, rdx
    rdi = t26;

    // 0x14262d337: imul rdi, rdx
    rdi = t27;

    // 0x14262d33b: mov rcx, rdi
    rcx = v5052;

    // 0x14262d33e: shr rcx, 0x3c
    rcx = t28;

    // 0x14262d342: mov r9, rdi
    r9 = v5052;

    // 0x14262d345: shr r9, 0x20
    r9 = t29;

    // 0x14262d349: shr r9, cl
    r9 = t30;

    // 0x14262d34c: xor r9, rdi
    r9 = t31;

    // 0x14262d34f: imul r9, rdx
    r9 = t32;

    // 0x14262d353: xor r9, rax
    r9 = t33;

    // 0x14262d360: xor rdx, r9
    rdx = t34;

    // 0x14262d36d: mov r9, r8
    r9 = v4965;

    // 0x14262d370: xor r9, rdi
    r9 = t35;

    // 0x14262d373: imul r9, rdi
    r9 = t36;

    // 0x14262d377: mov rcx, r9
    rcx = v5119;

    // 0x14262d37a: shr rcx, 0x3c
    rcx = t37;

    // 0x14262d37e: mov r10, r9
    r10 = v5119;

    // 0x14262d381: shr r10, 0x20
    r10 = t38;

    // 0x14262d385: shr r10, cl
    r10 = t39;

    // 0x14262d388: or rdx, rsi
    rdx = t40;

    // 0x14262d38b: xor r10, r9
    r10 = t41;

    // 0x14262d38e: imul r10, rdi
    r10 = t42;

    // 0x14262d392: xor r10, rax
    r10 = t43;

    // 0x14262d39f: xor rcx, r10
    rcx = t44;

    // 0x14262d3a2: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2861;

    // 0x14262d3ab: mov r13, r11
    r13 = v4915;

    // 0x14262d3bf: sub r10, r11
    r10 = v5214;

    // 0x14262d3d5: imul r10, rsi
    r10 = v5237;

    // 0x14262d3dc: or rcx, rdx
    rcx = t45;

    // 0x14262d3df: sete r14b
    r14 = t46;

    // 0x14262d3ed: mov rsi, r8
    rsi = v4965;

    // 0x14262d3f0: xor rsi, rdx
    rsi = t47;

    // 0x14262d3f3: imul rsi, rdx
    rsi = t48;

    // 0x14262d3f7: mov rcx, rsi
    rcx = v5289;

    // 0x14262d3fa: shr rcx, 0x3c
    rcx = t49;

    // 0x14262d3fe: mov rbx, rsi
    rbx = v5289;

    // 0x14262d401: shr rbx, 0x20
    rbx = t50;

    // 0x14262d405: shr rbx, cl
    rbx = t51;

    // 0x14262d408: and r14d, edi
    r14 = t52;

    // 0x14262d40b: xor rbx, rsi
    rbx = t53;

    // 0x14262d40e: imul rbx, rdx
    rbx = t54;

    // 0x14262d412: xor rbx, rax
    rbx = t55;

    // 0x14262d415: sub rbx, r11
    rbx = v5337;

    // 0x14262d41f: mov rax, rbx
    rax = v5344;

    // 0x14262d422: sub rax, r10
    rax = t56;

    // 0x14262d42f: mov r8, r12
    r8 = v4521;

    // 0x14262d432: mov rsi, r12
    rsi = v4521;

    // 0x14262d43c: mov rcx, rsi
    rcx = v5386;

    // 0x14262d443: mov r11, rsi
    r11 = v5386;

    // 0x14262d457: add rbx, rax
    rbx = t57;

    // 0x14262d46b: mov rdx, r12
    rdx = v4521;

    // 0x14262d475: mov rcx, rdx
    rcx = v5447;

    // 0x14262d47c: mov rsi, rdx
    rsi = v5447;

    // 0x14262d4a7: mov rdi, r12
    rdi = v4521;

    // 0x14262d4b1: mov rcx, rdi
    rcx = v5514;

    // 0x14262d4b8: mov rdx, rdi
    rdx = v5514;

    // 0x14262d4d6: mov rdi, r12
    rdi = v4521;

    // 0x14262d4e0: mov rcx, rdi
    rcx = v5572;

    // 0x14262d4e7: mov r9, rdi
    r9 = v5572;

    // 0x14262d518: imul rbx, r14
    rbx = t58;

    // 0x14262d51c: mov r12, r14
    r12 = v5319;

    // 0x14262d526: mov r9, qword ptr [rbp - 0x10]
    r9 = v3169;

    // 0x14262d530: mov rax, r13
    rax = v5195;

    // 0x14262d536: sub rax, rbx
    rax = t59;

    // 0x14262d543: add rdx, rax
    rdx = t60;

    // 0x14262d54e: imul rdx, rdi
    rdx = v5692;

    // 0x14262d55b: mov r14, rdi
    r14 = v5731;

    // 0x14262d568: mov rdi, r8
    rdi = v5375;

    // 0x14262d572: mov rcx, rdi
    rcx = v5746;

    // 0x14262d579: mov r8, rdi
    r8 = v5746;

    // 0x14262d597: lea rcx, [rax + r8]
    rcx = t61;

    // 0x14262d59b: sub rcx, rdx
    rcx = t62;

    // 0x14262d5a8: add r11, rcx
    r11 = t63;

    // 0x14262d5b5: mov r8, qword ptr [rbp - 0x58]
    r8 = v3640;

    // 0x14262d5b9: xor r8, rsi
    r8 = v5831;

    // 0x14262d5c0: mov rcx, r8
    rcx = v5842;

    // 0x14262d5c7: mov rdi, r8
    rdi = v5842;

    // 0x14262d5dc: mov r13, qword ptr [rbp - 0x48]
    r13 = v3970;

    // 0x14262d5e0: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2989;

    // 0x14262d5eb: mov r8, r14
    r8 = v5775;

    // 0x14262d5fc: sub rax, rdx
    rax = t64;

    // 0x14262d5ff: sub rax, r11
    rax = v5935;

    // 0x14262d60c: add rsi, rax
    rsi = t65;

    // 0x14262d612: imul rsi, rcx
    rsi = v5953;

    // 0x14262d616: mov r9, rcx
    r9 = v5961;

    // 0x14262d61d: sub rax, rsi
    rax = t66;

    // 0x14262d62a: add rcx, rax
    rcx = t67;

    // 0x14262d62d: add rcx, rdi
    rcx = t68;

    // 0x14262d630: mov rax, qword ptr [rbp - 0x68]
    rax = v2792;

    // 0x14262d634: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4915;

    // 0x14262d638: add rax, rdi
    rax = v6006;

    // 0x14262d642: add r10, rbx
    r10 = t69;

    // 0x14262d645: add r10, rdx
    r10 = t70;

    // 0x14262d648: add r10, r11
    r10 = v6045;

    // 0x14262d64b: add r10, rsi
    r10 = t71;

    // 0x14262d64e: imul rcx, r13
    rcx = v5998;

    // 0x14262d65c: add r10, rax
    r10 = t72;

    // 0x14262d65f: add r10, rcx
    r10 = t73;

    // 0x14262d666: or r12, qword ptr [rbp - 0x38]
    r12 = t74;

    // 0x14262d66e: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2805;

    // 0x14262d675: imul r12, rcx
    r12 = t75;

    // 0x14262d683: imul rbx, r12
    rbx = t76;

    // 0x14262d691: imul r11, r12
    r11 = t77;

    // 0x14262d69f: imul rax, rcx
    rax = t78;

    // 0x14262d6b4: mov r14, rcx
    r14 = v6120;

    // 0x14262d6b7: imul r14, rax
    r14 = t79;

    // 0x14262d6be: imul rax, rcx
    rax = t80;

    // 0x14262d6c2: add r14, r11
    r14 = t81;

    // 0x14262d6c5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2976;

    // 0x14262d6c9: add rcx, r14
    rcx = t82;

    // 0x14262d6cc: imul rcx, qword ptr [rbp - 0x30]
    rcx = v6184;

    // 0x14262d6d5: sub r11, rcx
    r11 = t83;

    // 0x14262d6d8: add r11, rax
    r11 = t84;

    // 0x14262d6db: mov rax, r8
    rax = v5911;

    // 0x14262d6de: or rax, r9
    rax = v5967;

    // 0x14262d6e1: imul r11, rax
    r11 = v6215;

    // 0x14262d6eb: mov r10, qword ptr [rbp - 0x40]
    r10 = v3006;

    // 0x14262d6ef: mov edi, r10d
    rdi = t85;

    // 0x14262d6f2: and edi, r9d
    rdi = t86;

    // 0x14262d6fa: mov eax, r10d
    rax = t87;

    // 0x14262d6fd: and eax, edx
    rax = t88;

    // 0x14262d6ff: add eax, eax
    rax = t89;

    // 0x14262d701: add edx, r10d
    rdx = t90;

    // 0x14262d704: and edx, r9d
    rdx = t91;

    // 0x14262d707: neg eax
    rax = t92;

    // 0x14262d709: lea r8d, [r10 + rax]
    r8 = t93;

    // 0x14262d70d: add r8d, 0x6b3e76d
    r8 = t94;

    // 0x14262d714: and r8d, r9d
    r8 = t95;

    // 0x14262d717: mov rsi, r10
    rsi = v6238;

    // 0x14262d71a: shr rsi, 0x1c
    rsi = t96;

    // 0x14262d71e: mov r15d, esi
    r15 = t97;

    // 0x14262d721: and r15d, r9d
    r15 = t98;

    // 0x14262d724: mov rax, r10
    rax = v6238;

    // 0x14262d727: shr rax, 0x1b
    rax = t99;

    // 0x14262d72b: and eax, 0xf00e444
    rax = t100;

    // 0x14262d735: seta cl
    rcx = t101;

    // 0x14262d73a: adc esi, 0x7807222
    rsi = t102;

    // 0x14262d740: mov edx, esi
    rdx = t102;

    // 0x14262d742: sub edx, eax
    rdx = t103;

    // 0x14262d744: sub edx, ecx
    rdx = t104;

    // 0x14262d746: mov edi, edx
    rdi = t104;

    // 0x14262d748: shl rdx, 0x1c
    rdx = t105;

    // 0x14262d74c: or r8, rdx
    r8 = t106;

    // 0x14262d74f: and edi, r9d
    rdi = t107;

    // 0x14262d752: and esi, r9d
    rsi = t108;

    // 0x14262d755: mov r9, r10
    r9 = v6238;

    // 0x14262d758: shr r9, 0x38
    r9 = t109;

    // 0x14262d75c: shr r10, 0x37
    r10 = t110;

    // 0x14262d760: and r10b, 0x44
    r10 = t111;

    // 0x14262d766: seta dl
    rdx = t112;

    // 0x14262d769: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3276;

    // 0x14262d777: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4805;

    // 0x14262d782: or eax, ecx
    rax = t113;

    // 0x14262d784: neg eax
    rax = t114;

    // 0x14262d78b: sete al
    rax = t115;

    // 0x14262d78e: and cl, al
    rcx = t116;

    // 0x14262d790: or cl, dl
    rcx = t117;

    // 0x14262d792: or cl, r10b
    rcx = t118;

    // 0x14262d798: adc r9b, 0
    r9 = t119;

    // 0x14262d79c: sub r9b, cl
    r9 = t120;

    // 0x14262d7a9: and rax, r8
    rax = t121;

    // 0x14262d7ac: add rax, r14
    rax = t122;

    // 0x14262d7af: add r9b, 0x22
    r9 = t123;

    // 0x14262d7b3: movzx ecx, r9b
    rcx = t124;

    // 0x14262d7b7: shl rcx, 0x38
    rcx = t125;

    // 0x14262d7bb: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6192;

    // 0x14262d7bf: sub rax, rdx
    rax = t126;

    // 0x14262d7c2: add rax, rcx
    rax = t127;

    // 0x14262d7c5: add rbx, qword ptr [rbp - 0xa0]
    rbx = t128;

    // 0x14262d7cc: add rbx, rdx
    rbx = t129;

    // 0x14262d7cf: sub rax, r11
    rax = t130;

    // 0x14262d7d2: add rbx, r11
    rbx = t131;

    // 0x14262d7d5: imul rax, qword ptr [rbp - 0x48]
    rax = v6629;

    // 0x14262d7da: add rbx, rax
    rbx = t132;

    // 0x14262d7dd: mov rax, qword ptr [rbp - 0x88]
    rax = v2863;

    // 0x14262d7e4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6083;

    // 0x14262d7ef: mov r9, qword ptr [rbp - 0x50]
    r9 = v6102;

    // 0x14262d7f3: mov rdx, r9
    rdx = v6683;

    // 0x14262d7f6: mov r10, qword ptr [rbp - 0x60]
    r10 = v2818;

    // 0x14262d7fa: imul rdx, r10
    rdx = t133;

    // 0x14262d808: imul rax, rdx
    rax = t134;

    // 0x14262d80c: add rax, qword ptr [rbp - 0xd0]
    rax = t135;

    // 0x14262d813: mov r12, rax
    r12 = v6699;

    // 0x14262d820: sub rcx, qword ptr [rbp - 0x78]
    rcx = v6709;

    // 0x14262d824: imul rcx, qword ptr [rbp - 0x38]
    rcx = v6711;

    // 0x14262d829: mov rax, qword ptr [rbp - 0xc0]
    rax = v5344;

    // 0x14262d830: sub rax, rcx
    rax = t136;

    // 0x14262d83d: add rdi, rax
    rdi = t137;

    // 0x14262d840: imul rdi, qword ptr [rbp - 0xa8]
    rdi = t138;

    // 0x14262d84c: mov rax, qword ptr [rbp - 0x18]
    rax = v5195;

    // 0x14262d853: sub rax, rdi
    rax = t139;

    // 0x14262d85a: mov rdi, rax
    rdi = v6768;

    // 0x14262d85d: sub rdi, qword ptr [rbp - 0x68]
    rdi = t140;

    // 0x14262d86b: add r15, rdi
    r15 = t141;

    // 0x14262d880: imul rdi, r9
    rdi = t142;

    // 0x14262d892: imul r9, rax
    r9 = t143;

    // 0x14262d896: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5775;

    // 0x14262d8ab: add r11, r9
    r11 = t144;

    // 0x14262d8ae: mov rax, qword ptr [rbp - 0x30]
    rax = v5700;

    // 0x14262d8b2: imul r11, rax
    r11 = v6848;

    // 0x14262d8b6: sub r9, r11
    r9 = t145;

    // 0x14262d8c3: add rbx, r9
    rbx = t146;

    // 0x14262d8ca: or rdi, rax
    rdi = v6856;

    // 0x14262d8d7: imul r8, rdx
    r8 = t147;

    // 0x14262d8db: mov r13, qword ptr [rbp - 0x70]
    r13 = v3121;

    // 0x14262d8e8: mov rax, r10
    rax = v6687;

    // 0x14262d91f: add r14, r8
    r14 = t148;

    // 0x14262d922: add r10, r8
    r10 = t149;

    // 0x14262d925: mov rdx, r14
    rdx = v6960;

    // 0x14262d928: imul rdx, rdi
    rdx = v6976;

    // 0x14262d92c: mov rax, r12
    rax = v6707;

    // 0x14262d92f: add rax, rdx
    rax = t150;

    // 0x14262d932: sub r10, rdx
    r10 = t151;

    // 0x14262d935: sub r14, rdx
    r14 = t152;

    // 0x14262d938: mov r12, qword ptr [rbp - 0x58]
    r12 = v5961;

    // 0x14262d93c: imul r10, r12
    r10 = v6992;

    // 0x14262d940: add rax, r10
    rax = t153;

    // 0x14262d943: sub r14, r10
    r14 = t154;

    // 0x14262d946: mov r8, qword ptr [rbp - 0x48]
    r8 = v5893;

    // 0x14262d94a: imul r14, r8
    r14 = v7022;

    // 0x14262d94e: add r14, rax
    r14 = t155;

    // 0x14262d951: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2863;

    // 0x14262d95c: mov rax, qword ptr [rbp - 0x80]
    rax = v3032;

    // 0x14262d960: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4249;

    // 0x14262d967: sub r10, rax
    r10 = v7059;

    // 0x14262d96a: imul r10, rdi
    r10 = v7061;

    // 0x14262d96e: add r10, rax
    r10 = v7069;

    // 0x14262d97b: mov rax, qword ptr [rbp - 0x90]
    rax = v3276;

    // 0x14262d989: imul rdx, r12
    rdx = v7089;

    // 0x14262d99a: add rdx, rax
    rdx = v7125;

    // 0x14262d9b2: or rdx, r8
    rdx = v7030;

    // 0x14262d9bf: imul rdi, rdx
    rdi = v7173;

    // 0x14262d9d0: imul rdx, qword ptr [rbp - 0xf0]
    rdx = v3045;

    // 0x14262d9df: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2818;

    // 0x14262d9e3: mov rax, qword ptr [rbp - 0xe8]
    rax = v3071;

    // 0x14262d9ea: sub rdx, rax
    rdx = t156;

    // 0x14262d9ed: imul rdx, r8
    rdx = v7208;

    // 0x14262d9f1: add rdx, rax
    rdx = t157;

    // 0x14262d9fb: mov rax, qword ptr [rbp - 0x18]
    rax = v6768;

    // 0x14262d9ff: sub rax, r15
    rax = v7239;

    // 0x14262da0c: add rdx, rax
    rdx = t158;

    // 0x14262da13: add rcx, qword ptr [rbp - 0x20]
    rcx = t159;

    // 0x14262da17: add rcx, r15
    rcx = v7267;

    // 0x14262da24: add rax, rcx
    rax = t160;

    // 0x14262da27: imul rdx, r12
    rdx = v7251;

    // 0x14262da2b: add rax, rdx
    rax = t161;

    // 0x14262da51: sub r9, rbx
    r9 = v6862;

    // 0x14262da5e: add rax, r9
    rax = t162;

    // 0x14262da61: imul rax, r12
    rax = v7355;

    // 0x14262da65: sub r9, rax
    r9 = t163;

    // 0x14262da72: add rcx, r9
    rcx = t164;

    // 0x14262da75: imul rcx, r8
    rcx = v7377;

    // 0x14262da79: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6819;

    // 0x14262da7d: add rdx, qword ptr [rbp - 0x98]
    rdx = t165;

    // 0x14262da84: add rdx, r11
    rdx = t166;

    // 0x14262da87: add rdx, rbx
    rdx = v7399;

    // 0x14262da8a: add rdx, rax
    rdx = t167;

    // 0x14262da8d: add rdx, rcx
    rdx = t168;

    // 0x14262da90: add rdx, qword ptr [rbp - 0x10]
    rdx = t169;

    // 0x14262da9e: add rax, rdx
    rax = t170;

    // 0x14262daa1: mov r12, rsi
    r12 = v7044;

    // 0x14262daab: pop rbp
    rbp = v2057;

    // 0x14043343f: mov rsp, r12
    rsp = v7449;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6649;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7036;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7129;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7189;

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

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7220;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v7477;

    // 0x1401b0df3: mov r8, rcx
    r8 = v7477;

    // 0x1401b0df6: imul r8, rax
    r8 = t171;

    // 0x1401b0dfa: mov r14, r8
    r14 = v7629;

    // 0x1401b0dfd: shr r14, 0x20
    r14 = t172;

    // 0x1401b0e01: mov rcx, r8
    rcx = v7629;

    // 0x1401b0e04: shr rcx, 0x3c
    rcx = t173;

    // 0x1401b0e08: mov r15, r14
    r15 = v7635;

    // 0x1401b0e0b: shr r15, cl
    r15 = t174;

    // 0x1401b0e17: xor r15, r8
    r15 = t175;

    // 0x1401b0e1a: imul r15, rax
    r15 = t176;

    // 0x1401b0e1e: xor r15, rsi
    r15 = t177;

    // 0x1401b0e21: shr r14, cl
    r14 = t178;

    // 0x1401b0e24: xor r14, r8
    r14 = t179;

    // 0x1401b0e27: imul r14, rax
    r14 = t180;

    // 0x1401b0e2b: xor r14, rsi
    r14 = t181;

    // 0x1401b0e38: imul rcx, r14
    rcx = t182;

    // 0x1401b0e46: xor rax, rcx
    rax = t183;

    // 0x1401b0e51: sub r8, rcx
    r8 = v7728;

    // 0x1401b0e5e: imul rcx, r15
    rcx = t184;

    // 0x1401b0e69: neg rcx
    rcx = t185;

    // 0x1401b0e7b: imul rcx, r14
    rcx = t186;

    // 0x1401b0e89: xor r8, rcx
    r8 = t187;

    // 0x1401b0e96: imul rcx, r15
    rcx = t188;

    // 0x1401b0ea1: neg rcx
    rcx = t189;

    // 0x1401b0ea9: lea rdi, [rax + rdx]
    rdi = t190;

    // 0x1401b0eba: imul rcx, r14
    rcx = t191;

    // 0x1401b0ec8: xor r8, rcx
    r8 = t192;

    // 0x1401b0ecb: add r8, qword ptr [rax + rdx + 8]
    r8 = v7836;

    // 0x1401b0ed0: mov rcx, rdi
    rcx = v7824;

    // 0x14027c200: mov rax, rcx
    rax = v7851;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef20;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t193;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t194;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t195;
    *(uint8_t*)0x7fff001fee4e = t196;
    *(uint8_t*)0x7fff001fee4d = t197;
    *(uint8_t*)0x7fff001fee4c = t198;
    *(uint8_t*)0x7fff001fee4b = t199;
    *(uint8_t*)0x7fff001fee4a = t200;
    *(uint8_t*)0x7fff001fee49 = t201;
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
    *(uint8_t*)0x7fff001fee77 = t202;
    *(uint8_t*)0x7fff001fee76 = t203;
    *(uint8_t*)0x7fff001fee75 = t204;
    *(uint8_t*)0x7fff001fee74 = t205;
    *(uint8_t*)0x7fff001fee73 = t206;
    *(uint8_t*)0x7fff001fee72 = t207;
    *(uint8_t*)0x7fff001fee71 = t208;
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
    *(uint8_t*)0x7fff001fee97 = t209;
    *(uint8_t*)0x7fff001fee96 = t210;
    *(uint8_t*)0x7fff001fee95 = t211;
    *(uint8_t*)0x7fff001fee94 = t212;
    *(uint8_t*)0x7fff001fee93 = t213;
    *(uint8_t*)0x7fff001fee92 = t214;
    *(uint8_t*)0x7fff001fee91 = t215;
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
    *(uint8_t*)0x7fff001feecf = t216;
    *(uint8_t*)0x7fff001feece = t217;
    *(uint8_t*)0x7fff001feecd = t218;
    *(uint8_t*)0x7fff001feecc = t219;
    *(uint8_t*)0x7fff001feecb = t220;
    *(uint8_t*)0x7fff001feeca = t221;
    *(uint8_t*)0x7fff001feec9 = t222;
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
    *(uint8_t*)0x7fff001fee27 = t223;
    *(uint8_t*)0x7fff001fee26 = t224;
    *(uint8_t*)0x7fff001fee25 = t225;
    *(uint8_t*)0x7fff001fee24 = t226;
    *(uint8_t*)0x7fff001fee23 = t227;
    *(uint8_t*)0x7fff001fee22 = t228;
    *(uint8_t*)0x7fff001fee21 = t229;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t230;
    *(uint8_t*)0x7fff001fef2e = t231;
    *(uint8_t*)0x7fff001fef2d = t232;
    *(uint8_t*)0x7fff001fef2c = t233;
    *(uint8_t*)0x7fff001fef2b = t234;
    *(uint8_t*)0x7fff001fef2a = t235;
    *(uint8_t*)0x7fff001fef29 = t236;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t237;
    *(uint8_t*)0x7fff001fef3e = t238;
    *(uint8_t*)0x7fff001fef3d = t239;
    *(uint8_t*)0x7fff001fef3c = t240;
    *(uint8_t*)0x7fff001fef3b = t241;
    *(uint8_t*)0x7fff001fef3a = t242;
    *(uint8_t*)0x7fff001fef39 = t243;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t244;
    *(uint8_t*)0x7fff001fef46 = t245;
    *(uint8_t*)0x7fff001fef45 = t246;
    *(uint8_t*)0x7fff001fef44 = t247;
    *(uint8_t*)0x7fff001fef43 = t248;
    *(uint8_t*)0x7fff001fef42 = t249;
    *(uint8_t*)0x7fff001fef41 = t250;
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
    *(uint8_t*)0x7fff001fef67 = t251;
    *(uint8_t*)0x7fff001fef66 = t252;
    *(uint8_t*)0x7fff001fef65 = t253;
    *(uint8_t*)0x7fff001fef64 = t254;
    *(uint8_t*)0x7fff001fef63 = t255;
    *(uint8_t*)0x7fff001fef62 = t256;
    *(uint8_t*)0x7fff001fef61 = t257;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t258;
    *(uint8_t*)0x7fff001fef96 = t259;
    *(uint8_t*)0x7fff001fef95 = t260;
    *(uint8_t*)0x7fff001fef94 = t261;
    *(uint8_t*)0x7fff001fef93 = t262;
    *(uint8_t*)0x7fff001fef92 = t263;
    *(uint8_t*)0x7fff001fef91 = t264;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t265;
    *(uint8_t*)0x7fff001fef9e = t266;
    *(uint8_t*)0x7fff001fef9d = t267;
    *(uint8_t*)0x7fff001fef9c = t268;
    *(uint8_t*)0x7fff001fef9b = t269;
    *(uint8_t*)0x7fff001fef9a = t270;
    *(uint8_t*)0x7fff001fef99 = t271;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t272;
    *(uint8_t*)0x7fff001fefb6 = t273;
    *(uint8_t*)0x7fff001fefb5 = t274;
    *(uint8_t*)0x7fff001fefb4 = t275;
    *(uint8_t*)0x7fff001fefb3 = t276;
    *(uint8_t*)0x7fff001fefb2 = t277;
    *(uint8_t*)0x7fff001fefb1 = t278;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404018ca: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d92e72: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d92e83: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14262cbba: push rbp
    *(uint8_t*)0x7fff001fee37 = t251;
    *(uint8_t*)0x7fff001fee36 = t252;
    *(uint8_t*)0x7fff001fee35 = t253;
    *(uint8_t*)0x7fff001fee34 = t254;
    *(uint8_t*)0x7fff001fee33 = t255;
    *(uint8_t*)0x7fff001fee32 = t256;
    *(uint8_t*)0x7fff001fee31 = t257;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14262cbc9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x9d;
    *(uint8_t*)0x7fff001fedce = 0xe1;
    *(uint8_t*)0x7fff001fedcd = 0xde;
    *(uint8_t*)0x7fff001fedcc = 0x8e;
    *(uint8_t*)0x7fff001fedcb = 0x2a;
    *(uint8_t*)0x7fff001fedca = 0x58;
    *(uint8_t*)0x7fff001fedc9 = 0x9;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x14262cbd2: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t279;
    *(uint8_t*)0x7fff001fed56 = t280;
    *(uint8_t*)0x7fff001fed55 = t281;
    *(uint8_t*)0x7fff001fed54 = t282;
    *(uint8_t*)0x7fff001fed53 = t283;
    *(uint8_t*)0x7fff001fed52 = t284;
    *(uint8_t*)0x7fff001fed51 = t285;
    *(uint64_t*)0x7fff001fed50 = v2805;

    // 0x14262cbde: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x14262cc03: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x3d2c6685a7add8e6;

    // 0x14262cc41: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2861;

    // 0x14262cc55: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xf082b29e5b5cebf;

    // 0x14262cc58: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14262cc68: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xf082b29e5b5cec0;

    // 0x14262cc6b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2863;

    // 0x14262cc76: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t286;
    *(uint8_t*)0x7fff001fee16 = t287;
    *(uint8_t*)0x7fff001fee15 = t288;
    *(uint8_t*)0x7fff001fee14 = t289;
    *(uint8_t*)0x7fff001fee13 = t290;
    *(uint8_t*)0x7fff001fee12 = t291;
    *(uint8_t*)0x7fff001fee11 = t292;
    *(uint64_t*)0x7fff001fee10 = v2976;

    // 0x14262cc81: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2989;

    // 0x14262cc93: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t293;
    *(uint8_t*)0x7fff001fedf6 = t294;
    *(uint8_t*)0x7fff001fedf5 = t295;
    *(uint8_t*)0x7fff001fedf4 = t296;
    *(uint8_t*)0x7fff001fedf3 = t297;
    *(uint8_t*)0x7fff001fedf2 = t298;
    *(uint8_t*)0x7fff001fedf1 = t299;
    *(uint64_t*)0x7fff001fedf0 = v3006;

    // 0x14262cc9e: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3019;

    // 0x14262ccac: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3032;

    // 0x14262ccb7: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t300;
    *(uint8_t*)0x7fff001fed46 = t301;
    *(uint8_t*)0x7fff001fed45 = t302;
    *(uint8_t*)0x7fff001fed44 = t303;
    *(uint8_t*)0x7fff001fed43 = t304;
    *(uint8_t*)0x7fff001fed42 = t305;
    *(uint8_t*)0x7fff001fed41 = t306;
    *(uint64_t*)0x7fff001fed40 = v3045;

    // 0x14262ccc5: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t307;
    *(uint8_t*)0x7fff001fee1e = t308;
    *(uint8_t*)0x7fff001fee1d = t309;
    *(uint8_t*)0x7fff001fee1c = t310;
    *(uint8_t*)0x7fff001fee1b = t311;
    *(uint8_t*)0x7fff001fee1a = t312;
    *(uint8_t*)0x7fff001fee19 = t313;
    *(uint64_t*)0x7fff001fee18 = v3058;

    // 0x14262ccd0: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t314;
    *(uint8_t*)0x7fff001fed4e = t315;
    *(uint8_t*)0x7fff001fed4d = t316;
    *(uint8_t*)0x7fff001fed4c = t317;
    *(uint8_t*)0x7fff001fed4b = t318;
    *(uint8_t*)0x7fff001fed4a = t319;
    *(uint8_t*)0x7fff001fed49 = t320;
    *(uint64_t*)0x7fff001fed48 = v3071;

    // 0x14262cce1: movups xmmword ptr [rsi + rcx], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x0;

    // 0x14262cd1f: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x2ac5d53c2e9c43d4;

    // 0x14262cd25: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3169;

    // 0x14262cd36: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xe2;
    *(uint8_t*)0x7fff001fedc6 = 0xaa;
    *(uint8_t*)0x7fff001fedc5 = 0xf1;
    *(uint8_t*)0x7fff001fedc4 = 0x8f;
    *(uint8_t*)0x7fff001fedc3 = 0x65;
    *(uint8_t*)0x7fff001fedc2 = 0x77;
    *(uint8_t*)0x7fff001fedc1 = 0xc7;
    *(uint64_t*)0x7fff001fedc0 = v3121;

    // 0x14262cd70: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t321;
    *(uint8_t*)0x7fff001fedfe = t322;
    *(uint8_t*)0x7fff001fedfd = t323;
    *(uint8_t*)0x7fff001fedfc = t324;
    *(uint8_t*)0x7fff001fedfb = t325;
    *(uint8_t*)0x7fff001fedfa = t326;
    *(uint8_t*)0x7fff001fedf9 = t327;
    *(uint64_t*)0x7fff001fedf8 = v3257;

    // 0x14262cd7b: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14262cdf7: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3276;

    // 0x14262ce7a: cmp al, cl
    *(bytes<0>*)<sym> = 0xff;

    // 0x14262ce7f: cmp cl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x14262cf03: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3640;

    // 0x14262cf29: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3725;

    // 0x14262cf7f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14262d055: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14262d05e: cmp rsi, r10
    *(bytes<0>*)<sym> = v4158;

    // 0x14262d076: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0xb4;
    *(uint8_t*)0x7fff001fed5e = 0x73;
    *(uint8_t*)0x7fff001fed5d = 0xee;
    *(uint8_t*)0x7fff001fed5c = 0x7a;
    *(uint8_t*)0x7fff001fed5b = 0xc7;
    *(uint8_t*)0x7fff001fed5a = 0xc8;
    *(uint8_t*)0x7fff001fed59 = 0xba;
    *(uint64_t*)0x7fff001fed58 = v4249;

    // 0x14262d0eb: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xd;
    *(uint64_t*)0x7fff001ff008 = v4380;

    // 0x14262d137: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3970;

    // 0x14262d214: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x73;
    *(uint8_t*)0x7fff001fed66 = 0xa;
    *(uint8_t*)0x7fff001fed65 = 0x21;
    *(uint8_t*)0x7fff001fed64 = 0x54;
    *(uint8_t*)0x7fff001fed63 = 0xd3;
    *(uint8_t*)0x7fff001fed62 = 0x64;
    *(uint8_t*)0x7fff001fed61 = 0x4c;
    *(uint64_t*)0x7fff001fed60 = v4594;

    // 0x14262d25b: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0xff;
    *(uint8_t*)0x7fff001fed6e = 0xff;
    *(uint8_t*)0x7fff001fed6d = 0xff;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0xff;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xff;
    *(uint64_t*)0x7fff001fed68 = v4805;

    // 0x14262d2a4: cmp r10, rax
    *(bytes<0>*)<sym> = 0x26bd0142b10a3023;

    // 0x14262d3b1: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v5195;

    // 0x14262d3c2: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4915;

    // 0x14262d3d1: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5245;

    // 0x14262d408: and r14d, edi
    *(bytes<0>*)<sym> = t328;

    // 0x14262d418: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t329;
    *(uint8_t*)0x7fff001fed76 = t330;
    *(uint8_t*)0x7fff001fed75 = t331;
    *(uint8_t*)0x7fff001fed74 = t332;
    *(uint8_t*)0x7fff001fed73 = t333;
    *(uint8_t*)0x7fff001fed72 = t334;
    *(uint8_t*)0x7fff001fed71 = t335;
    *(uint64_t*)0x7fff001fed70 = v5344;

    // 0x14262d51f: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t336;
    *(uint8_t*)0x7fff001fed8e = t337;
    *(uint8_t*)0x7fff001fed8d = t338;
    *(uint8_t*)0x7fff001fed8c = t339;
    *(uint8_t*)0x7fff001fed8b = t340;
    *(uint8_t*)0x7fff001fed8a = t341;
    *(uint8_t*)0x7fff001fed89 = t342;
    *(uint64_t*)0x7fff001fed88 = v5319;

    // 0x14262d54a: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5700;

    // 0x14262d590: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x20;
    *(uint8_t*)0x7fff001fed7d = 0xc;
    *(uint8_t*)0x7fff001fed7c = 0xdc;
    *(uint8_t*)0x7fff001fed7b = 0x3b;
    *(uint8_t*)0x7fff001fed7a = 0x45;
    *(uint8_t*)0x7fff001fed79 = 0x10;
    *(uint64_t*)0x7fff001fed78 = v5793;

    // 0x14262d5e7: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5893;

    // 0x14262d5ee: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5775;

    // 0x14262d619: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5961;

    // 0x14262d63b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x9d;
    *(uint8_t*)0x7fff001fee0e = 0xe1;
    *(uint8_t*)0x7fff001fee0d = 0xde;
    *(uint8_t*)0x7fff001fee0c = 0x8e;
    *(uint8_t*)0x7fff001fee0b = 0x2a;
    *(uint8_t*)0x7fff001fee0a = 0x58;
    *(uint8_t*)0x7fff001fee09 = 0x9;
    *(uint64_t*)0x7fff001fee08 = v6010;

    // 0x14262d662: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t343;
    *(uint8_t*)0x7fff001fee26 = t344;
    *(uint8_t*)0x7fff001fee25 = t345;
    *(uint8_t*)0x7fff001fee24 = t346;
    *(uint8_t*)0x7fff001fee23 = t347;
    *(uint8_t*)0x7fff001fee22 = t348;
    *(uint8_t*)0x7fff001fee21 = t349;
    *(uint64_t*)0x7fff001fee20 = v6083;

    // 0x14262d66a: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t350;
    *(uint8_t*)0x7fff001fede6 = t351;
    *(uint8_t*)0x7fff001fede5 = t352;
    *(uint8_t*)0x7fff001fede4 = t353;
    *(uint8_t*)0x7fff001fede3 = t354;
    *(uint8_t*)0x7fff001fede2 = t355;
    *(uint8_t*)0x7fff001fede1 = t356;
    *(uint64_t*)0x7fff001fede0 = v6102;

    // 0x14262d6a3: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t357;
    *(uint8_t*)0x7fff001fed96 = t358;
    *(uint8_t*)0x7fff001fed95 = t359;
    *(uint8_t*)0x7fff001fed94 = t360;
    *(uint8_t*)0x7fff001fed93 = t361;
    *(uint8_t*)0x7fff001fed92 = t362;
    *(uint8_t*)0x7fff001fed91 = t363;
    *(uint64_t*)0x7fff001fed90 = v6140;

    // 0x14262d6d1: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t364;
    *(uint8_t*)0x7fff001fee16 = t365;
    *(uint8_t*)0x7fff001fee15 = t366;
    *(uint8_t*)0x7fff001fee14 = t367;
    *(uint8_t*)0x7fff001fee13 = t368;
    *(uint8_t*)0x7fff001fee12 = t369;
    *(uint8_t*)0x7fff001fee11 = t370;
    *(uint64_t*)0x7fff001fee10 = v6192;

    // 0x14262d6ef: mov edi, r10d
    *(bytes<0>*)<sym> = t371;

    // 0x14262d6f2: and edi, r9d
    *(bytes<0>*)<sym> = t372;

    // 0x14262d6fa: mov eax, r10d
    *(bytes<0>*)<sym> = t371;

    // 0x14262d6fd: and eax, edx
    *(bytes<0>*)<sym> = t373;

    // 0x14262d6ff: add eax, eax
    *(bytes<0>*)<sym> = t374;

    // 0x14262d701: add edx, r10d
    *(bytes<0>*)<sym> = t375;

    // 0x14262d704: and edx, r9d
    *(bytes<0>*)<sym> = t376;

    // 0x14262d707: neg eax
    *(bytes<0>*)<sym> = t377;

    // 0x14262d709: lea r8d, [r10 + rax]
    *(bytes<0>*)<sym> = t378;

    // 0x14262d70d: add r8d, 0x6b3e76d
    *(bytes<0>*)<sym> = t379;

    // 0x14262d714: and r8d, r9d
    *(bytes<0>*)<sym> = t380;

    // 0x14262d71e: mov r15d, esi
    *(bytes<0>*)<sym> = t381;

    // 0x14262d721: and r15d, r9d
    *(bytes<0>*)<sym> = t382;

    // 0x14262d72b: and eax, 0xf00e444
    *(bytes<0>*)<sym> = t383;

    // 0x14262d732: cmp r8d, edx
    *(bytes<0>*)<sym> = t384;

    // 0x14262d738: cmp edx, edi
    *(bytes<0>*)<sym> = t385;

    // 0x14262d73a: adc esi, 0x7807222
    *(bytes<0>*)<sym> = t386;

    // 0x14262d742: sub edx, eax
    *(bytes<0>*)<sym> = t387;

    // 0x14262d744: sub edx, ecx
    *(bytes<0>*)<sym> = t388;

    // 0x14262d74f: and edi, r9d
    *(bytes<0>*)<sym> = t389;

    // 0x14262d752: and esi, r9d
    *(bytes<0>*)<sym> = t390;

    // 0x14262d764: cmp edi, esi
    *(bytes<0>*)<sym> = t391;

    // 0x14262d77e: mov dword ptr [r12 + r13], edi
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x14262d782: or eax, ecx
    *(bytes<0>*)<sym> = t392;

    // 0x14262d784: neg eax
    *(bytes<0>*)<sym> = t393;

    // 0x14262d786: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t394;

    // 0x14262d795: cmp esi, r15d
    *(bytes<0>*)<sym> = t395;

    // 0x14262d7b3: movzx ecx, r9b
    *(bytes<0>*)<sym> = t396;
    *(bytes<0>*)<sym> = t397;

    // 0x14262d7e8: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t398;
    *(uint8_t*)0x7fff001fee46 = t399;
    *(uint8_t*)0x7fff001fee45 = t400;
    *(uint8_t*)0x7fff001fee44 = t401;
    *(uint8_t*)0x7fff001fee43 = t402;
    *(uint8_t*)0x7fff001fee42 = t403;
    *(uint8_t*)0x7fff001fee41 = t404;
    *(uint64_t*)0x7fff001fee40 = v6659;

    // 0x14262d7eb: mov qword ptr [rax + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t405;
    *(uint8_t*)0x7fff001fee4e = t406;
    *(uint8_t*)0x7fff001fee4d = t407;
    *(uint8_t*)0x7fff001fee4c = t408;
    *(uint8_t*)0x7fff001fee4b = t409;
    *(uint8_t*)0x7fff001fee4a = t410;
    *(uint8_t*)0x7fff001fee49 = t411;
    *(uint64_t*)0x7fff001fee48 = v6649;

    // 0x14262d848: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t412;
    *(uint8_t*)0x7fff001fee16 = t413;
    *(uint8_t*)0x7fff001fee15 = t414;
    *(uint8_t*)0x7fff001fee14 = t415;
    *(uint8_t*)0x7fff001fee13 = t416;
    *(uint8_t*)0x7fff001fee12 = t417;
    *(uint8_t*)0x7fff001fee11 = t418;
    *(uint64_t*)0x7fff001fee10 = v6743;

    // 0x14262d856: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t419;
    *(uint8_t*)0x7fff001fee1e = t420;
    *(uint8_t*)0x7fff001fee1d = t421;
    *(uint8_t*)0x7fff001fee1c = t422;
    *(uint8_t*)0x7fff001fee1b = t423;
    *(uint8_t*)0x7fff001fee1a = t424;
    *(uint8_t*)0x7fff001fee19 = t425;
    *(uint64_t*)0x7fff001fee18 = v6768;

    // 0x14262d884: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t426;
    *(uint8_t*)0x7fff001fedf6 = t427;
    *(uint8_t*)0x7fff001fedf5 = t428;
    *(uint8_t*)0x7fff001fedf4 = t429;
    *(uint8_t*)0x7fff001fedf3 = t430;
    *(uint8_t*)0x7fff001fedf2 = t431;
    *(uint8_t*)0x7fff001fedf1 = t432;
    *(uint64_t*)0x7fff001fedf0 = v6819;

    // 0x14262d958: mov qword ptr [rsi + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = t433;
    *(uint8_t*)0x7fff001fee8e = t434;
    *(uint8_t*)0x7fff001fee8d = t435;
    *(uint8_t*)0x7fff001fee8c = t436;
    *(uint8_t*)0x7fff001fee8b = t437;
    *(uint8_t*)0x7fff001fee8a = t438;
    *(uint8_t*)0x7fff001fee89 = t439;
    *(uint64_t*)0x7fff001fee88 = v7036;

    // 0x14262d99d: mov qword ptr [rsi + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v7129;

    // 0x14262d9d8: mov qword ptr [rsi + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t440;
    *(uint8_t*)0x7fff001fef66 = t441;
    *(uint8_t*)0x7fff001fef65 = t442;
    *(uint8_t*)0x7fff001fef64 = t443;
    *(uint8_t*)0x7fff001fef63 = t444;
    *(uint8_t*)0x7fff001fef62 = t445;
    *(uint8_t*)0x7fff001fef61 = t446;
    *(uint64_t*)0x7fff001fef60 = v7189;

    // 0x14262d9f4: mov qword ptr [rsi + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t447;
    *(uint8_t*)0x7fff001fefb6 = t448;
    *(uint8_t*)0x7fff001fefb5 = t449;
    *(uint8_t*)0x7fff001fefb4 = t450;
    *(uint8_t*)0x7fff001fefb3 = t451;
    *(uint8_t*)0x7fff001fefb2 = t452;
    *(uint8_t*)0x7fff001fefb1 = t453;
    *(uint64_t*)0x7fff001fefb0 = v7220;

    // 0x14262da2e: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t454;
    *(uint8_t*)0x7fff001fefde = t455;
    *(uint8_t*)0x7fff001fefdd = t456;
    *(uint8_t*)0x7fff001fefdc = t457;
    *(uint8_t*)0x7fff001fefdb = t458;
    *(uint8_t*)0x7fff001fefda = t459;
    *(uint8_t*)0x7fff001fefd9 = t460;
    *(uint64_t*)0x7fff001fefd8 = v7297;

    // 0x14262da4a: mov qword ptr [rsi + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7326;

    // 0x140433442: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x34;
    *(uint64_t*)0x7fff001fee38 = 0x140433447;

    // 0x14043344f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x34;
    *(uint64_t*)0x7fff001feff8 = 0x140433453;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t461;
    *(uint8_t*)0x7fff001feff6 = t462;
    *(uint8_t*)0x7fff001feff5 = t463;
    *(uint8_t*)0x7fff001feff4 = t464;
    *(uint8_t*)0x7fff001feff3 = t465;
    *(uint8_t*)0x7fff001feff2 = t466;
    *(uint8_t*)0x7fff001feff1 = t467;
    *(uint64_t*)0x7fff001feff0 = v7513;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t468;
    *(uint8_t*)0x7fff001fefee = t469;
    *(uint8_t*)0x7fff001fefed = t470;
    *(uint8_t*)0x7fff001fefec = t471;
    *(uint8_t*)0x7fff001fefeb = t472;
    *(uint8_t*)0x7fff001fefea = t473;
    *(uint8_t*)0x7fff001fefe9 = t474;
    *(uint64_t*)0x7fff001fefe8 = v7489;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t475;
    *(uint8_t*)0x7fff001fefe6 = t476;
    *(uint8_t*)0x7fff001fefe5 = t477;
    *(uint8_t*)0x7fff001fefe4 = t478;
    *(uint8_t*)0x7fff001fefe3 = t479;
    *(uint8_t*)0x7fff001fefe2 = t480;
    *(uint8_t*)0x7fff001fefe1 = t481;
    *(uint64_t*)0x7fff001fefe0 = v7497;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t482;
    *(uint8_t*)0x7fff001fefde = t483;
    *(uint8_t*)0x7fff001fefdd = t484;
    *(uint8_t*)0x7fff001fefdc = t485;
    *(uint8_t*)0x7fff001fefdb = t486;
    *(uint8_t*)0x7fff001fefda = t487;
    *(uint8_t*)0x7fff001fefd9 = t488;
    *(uint64_t*)0x7fff001fefd8 = v7529;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t489;
    *(uint8_t*)0x7fff001fefd6 = t490;
    *(uint8_t*)0x7fff001fefd5 = t491;
    *(uint8_t*)0x7fff001fefd4 = t492;
    *(uint8_t*)0x7fff001fefd3 = t493;
    *(uint8_t*)0x7fff001fefd2 = t494;
    *(uint8_t*)0x7fff001fefd1 = t495;
    *(uint64_t*)0x7fff001fefd0 = v7527;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v7533;

    // 0x1401b0e6c: lock add qword ptr [r9 + rcx], r8
    *(uint8_t*)0x76938e2c927162a8 = 0x0;
    *(uint8_t*)0x76938e2c927162a7 = 0x0;
    *(uint8_t*)0x76938e2c927162a6 = 0x0;
    *(uint8_t*)0x76938e2c927162a5 = 0x0;
    *(uint8_t*)0x76938e2c927162a4 = 0x0;
    *(uint8_t*)0x76938e2c927162a3 = 0x0;
    *(uint8_t*)0x76938e2c927162a2 = 0x0;
    *(uint64_t*)0x76938e2c927162a1 = v7735;

    // 0x1401b0ea4: lock sub qword ptr [r9 + rcx], r8
    *(uint8_t*)0xd39ceceeb6e10c88 = t496;
    *(uint8_t*)0xd39ceceeb6e10c87 = t497;
    *(uint8_t*)0xd39ceceeb6e10c86 = t498;
    *(uint8_t*)0xd39ceceeb6e10c85 = t499;
    *(uint8_t*)0xd39ceceeb6e10c84 = t500;
    *(uint8_t*)0xd39ceceeb6e10c83 = t501;
    *(uint8_t*)0xd39ceceeb6e10c82 = t502;
    *(uint64_t*)0xd39ceceeb6e10c81 = t503;

    // 0x1401b0ed5: call 0x14027c200
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1b;
    *(uint8_t*)0x7fff001fefa9 = 0xe;
    *(uint64_t*)0x7fff001fefa8 = 0x1401b0eda;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t504;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t505;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fefa7 = t506;
    *(uint8_t*)0x7fff001fefa6 = t507;
    *(uint8_t*)0x7fff001fefa5 = t508;
    *(uint8_t*)0x7fff001fefa4 = t509;
    *(uint8_t*)0x7fff001fefa3 = t510;
    *(uint8_t*)0x7fff001fefa2 = t511;
    *(uint8_t*)0x7fff001fefa1 = t512;
    *(uint64_t*)0x7fff001fefa0 = v7824;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x27;
    *(uint8_t*)0x7fff001fef99 = 0xc3;
    *(uint64_t*)0x7fff001fef98 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fef97 = 0x1;
    *(uint8_t*)0x7fff001fef96 = 0x1;
    *(uint8_t*)0x7fff001fef95 = 0x1;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x1;
    *(uint8_t*)0x7fff001fef92 = 0x1;
    *(uint8_t*)0x7fff001fef91 = 0x1;
    *(uint64_t*)0x7fff001fef90 = v7876;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fef8f = t513;
    *(uint8_t*)0x7fff001fef8e = t514;
    *(uint8_t*)0x7fff001fef8d = t515;
    *(uint8_t*)0x7fff001fef8c = t516;
    *(uint8_t*)0x7fff001fef8b = t517;
    *(uint8_t*)0x7fff001fef8a = t518;
    *(uint8_t*)0x7fff001fef89 = t519;
    *(uint64_t*)0x7fff001fef88 = v7843;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v7878;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fef7f = t520;
    *(uint8_t*)0x7fff001fef7e = t521;
    *(uint8_t*)0x7fff001fef7d = t522;
    *(uint8_t*)0x7fff001fef7c = t523;
    *(uint8_t*)0x7fff001fef7b = t524;
    *(uint8_t*)0x7fff001fef7a = t525;
    *(uint8_t*)0x7fff001fef79 = t526;
    *(uint64_t*)0x7fff001fef78 = v7851;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fef77 = t527;
    *(uint8_t*)0x7fff001fef76 = t528;
    *(uint8_t*)0x7fff001fef75 = t529;
    *(uint8_t*)0x7fff001fef74 = t530;
    *(uint8_t*)0x7fff001fef73 = t531;
    *(uint8_t*)0x7fff001fef72 = t532;
    *(uint8_t*)0x7fff001fef71 = t533;
    *(uint64_t*)0x7fff001fef70 = v7872;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x27;
    *(uint8_t*)0x7fff001fef39 = 0xc3;
    *(uint64_t*)0x7fff001fef38 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7826;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x3;
    *(uint8_t*)0x7fff001fef21 = 0x6;
    *(uint8_t*)0x7fff001fef20 = 0xa9;
    *(uint32_t*)0x7fff001fef20 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef27 = 0x2;
    *(uint8_t*)0x7fff001fef26 = 0x10;
    *(uint8_t*)0x7fff001fef25 = 0x8;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint32_t*)0x7fff001fef24 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef2b = 0x7f;
    *(uint8_t*)0x7fff001fef2a = 0xba;
    *(uint8_t*)0x7fff001fef29 = 0xe3;
    *(uint32_t*)0x7fff001fef28 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef2f = 0xbf;
    *(uint8_t*)0x7fff001fef2e = 0xeb;
    *(uint8_t*)0x7fff001fef2d = 0xfb;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint32_t*)0x7fff001fef2c = 0xbfebfbff;
```
