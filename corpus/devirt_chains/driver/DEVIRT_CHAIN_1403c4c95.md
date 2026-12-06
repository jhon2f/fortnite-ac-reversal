# Devirtualized pseudocode — chain driver_1403c4c95

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c4c95` |
| seed | `0x6c0f36a9297f20ca` |
| insns_emulated | `3947` |
| expected_insns | `1538` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe0f090efbcf88390` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1428 |
| raw mem_writes | 6158 |
| stmts after lifting | 2972 |
| constant-only writes before fold | 1651 |
| constant-only writes after fold  | 1651 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 980 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff080
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe0f090efbcf88392
```

## CSE common sub-expressions

```
    t1 = (v5607 ^ v5603)
    t2 = (v5609 * v5603)
    t3 = (v5620 >> 0x3c)
    t4 = (v5646 >> 0x26)
    t5 = zext<?>(v5657)
    t6 = (v5650 >> (zext<64>(extract<7:0>(v5622)) & 0x3f))
    t7 = (v5660 ^ v5616)
    t8 = (v5676 ^ v5674)
    t9 = (v5678 * v5674)
   t10 = (v5689 >> 0x3c)
   t11 = (v5698 >> 0x26)
   t12 = zext<?>(v5709)
   t13 = (v5702 >> (zext<64>(extract<7:0>(v5691)) & 0x3f))
   t14 = (v5667 * v5603)
   t15 = (v5712 ^ v5685)
   t16 = (v5723 * v5674)
   t17 = (v5730 ^ v5719)
   t18 = (v5743 ^ v5741)
   t19 = (v5747 * v5741)
   t20 = (v5758 >> 0x3c)
   t21 = (v5767 >> 0x26)
   t22 = zext<?>(v5778)
   t23 = (v5771 >> (zext<64>(extract<7:0>(v5760)) & 0x3f))
   t24 = (v5788 + v5734)
   t25 = (v5781 ^ v5754)
   t26 = (v5798 * v5741)
   t27 = (v5805 ^ v5719)
   t28 = (v5818 ^ v5816)
   t29 = (v5820 * v5816)
   t30 = (v5831 >> 0x3c)
   t31 = (v5840 >> 0x26)
   t32 = zext<?>(v5851)
   t33 = (v5844 >> (zext<64>(extract<7:0>(v5833)) & 0x3f))
   t34 = (v5861 ^ v5809)
   t35 = (v5854 ^ v5827)
   t36 = (v5870 * v5816)
   t37 = (v5877 ^ v5719)
   t38 = (v5888 ^ v5881)
   t39 = (v5890 | v5863)
   t40 = concat(0x0, ((v5979 == 1) ? 0x1 : 0x0))
   t41 = (v5985 ^ v5983)
   t42 = (v5987 * v5983)
   t43 = (v5998 >> 0x3c)
   t44 = (v6007 >> 0x26)
   t45 = zext<?>(v6018)
   t46 = (v6011 >> (zext<64>(extract<7:0>(v6000)) & 0x3f))
   t47 = (v6021 ^ v5994)
   t48 = (v6028 * v5983)
   t49 = (v6035 ^ v5719)
   t50 = concat(0x0, ((v6061 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v6065)
   t52 = (v6066 * v5790)
   t53 = (v6081 ^ v6077)
   t54 = (v6083 * v6077)
   t55 = (v6094 >> 0x3c)
   t56 = (v6103 >> 0x20)
   t57 = zext<?>(v6116)
   t58 = (v6109 >> (zext<64>(extract<7:0>(v6096)) & 0x3f))
   t59 = (v6119 ^ v6090)
   t60 = (v6135 ^ v6133)
   t61 = (v6139 * v6133)
   t62 = (v6150 >> 0x3c)
   t63 = (v6159 >> 0x20)
   t64 = zext<?>(v6170)
   t65 = (v6163 >> (zext<64>(extract<7:0>(v6152)) & 0x3f))
   t66 = (v6126 * v6077)
   t67 = (v6173 ^ v6146)
   t68 = (v6184 * v6133)
   t69 = (v6191 ^ v6180)
   t70 = (v6204 ^ v6202)
   t71 = (v6206 * v6202)
   t72 = (v6217 >> 0x3c)
   t73 = (v6226 >> 0x20)
   t74 = zext<?>(v6237)
   t75 = (v6230 >> (zext<64>(extract<7:0>(v6219)) & 0x3f))
   t76 = (v6247 ^ v6195)
   t77 = (v6240 ^ v6213)
   t78 = (v6256 * v6202)
   t79 = (v6263 ^ v6180)
   t80 = (v6274 ^ v6267)
   t81 = (v6320 - v6073)
   t82 = (v6322 + 0x5bccb)
   t83 = (v6283 | v6249)
   t84 = concat(0x0, ((v6347 == 1) ? 0x1 : 0x0))
   t85 = (v6364 ^ v6362)
   t86 = (v6366 * v6362)
   t87 = (v6377 >> 0x3c)
   t88 = (v6386 >> 0x20)
   t89 = zext<?>(v6397)
   t90 = (v6390 >> (zext<64>(extract<7:0>(v6379)) & 0x3f))
   t91 = (v6400 ^ v6373)
   t92 = (v6420 * v6362)
   t93 = concat(0x0, (0x1 & ((v6347 == 1) ? 0x1 : 0x0)))
   t94 = (v6427 ^ v6180)
   t95 = (v6447 ^ v6440)
   t96 = concat(0x0, ((v6454 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v6472)
   t98 = zext<?>(v6475)
   t99 = (v6498 ^ v6496)
  t100 = (v6500 * v6496)
  t101 = (v6511 >> 0x3c)
  t102 = (v6520 >> 0x20)
  t103 = zext<?>(v6531)
  t104 = (v6524 >> (zext<64>(extract<7:0>(v6513)) & 0x3f))
  t105 = (v6534 ^ v6507)
  t106 = (v6541 * v6496)
  t107 = (v6548 ^ v6180)
  t108 = (v6338 + v6073)
  t109 = (v6578 - v6570)
  t110 = (v6588 + v6580)
  t111 = (v6590 * v6483)
  t112 = (v6669 + v6570)
  t113 = (v6845 - v6673)
  t114 = (v7081 - v6673)
  t115 = (v7099 + v7091)
  t116 = (v7113 ^ v7109)
  t117 = (v7115 * v7109)
  t118 = (v7126 >> 0x3c)
  t119 = (v7135 >> 0x1a)
  t120 = zext<?>(v7148)
  t121 = (v7141 >> (zext<64>(extract<7:0>(v7128)) & 0x3f))
  t122 = (v7151 ^ v7122)
  t123 = (v7167 ^ v7165)
  t124 = (v7169 * v7165)
  t125 = (v7180 >> 0x3c)
  t126 = (v7189 >> 0x1a)
  t127 = zext<?>(v7200)
  t128 = (v7193 >> (zext<64>(extract<7:0>(v7182)) & 0x3f))
  t129 = (v7158 * v7109)
  t130 = (v7203 ^ v7176)
  t131 = (v7214 * v7165)
  t132 = (v7210 ^ v7221)
  t133 = (v7234 ^ v7232)
  t134 = (v7236 * v7232)
  t135 = (v7247 >> 0x3c)
  t136 = (v7256 >> 0x1a)
  t137 = zext<?>(v7267)
  t138 = (v7260 >> (zext<64>(extract<7:0>(v7249)) & 0x3f))
  t139 = (v7277 ^ v7225)
  t140 = (v7270 ^ v7243)
  t141 = (v7286 * v7232)
  t142 = (v7293 ^ v7221)
  t143 = (v7306 ^ v7304)
  t144 = (v7308 * v7304)
  t145 = (v7319 >> 0x3c)
  t146 = (v7328 >> 0x1a)
  t147 = zext<?>(v7339)
  t148 = (v7332 >> (zext<64>(extract<7:0>(v7321)) & 0x3f))
  t149 = (v7349 ^ v7297)
  t150 = (v7351 | v7279)
  t151 = (v7342 ^ v7315)
  t152 = (v7365 * v7304)
  t153 = (v7372 ^ v7221)
  t154 = (v7383 ^ v7376)
  t155 = (v7421 - v7413)
  t156 = (v7385 | v7358)
  t157 = concat(0x0, ((v7460 == 0) ? 0x1 : 0x0))
  t158 = (v7576 - v6673)
  t159 = (v7615 + v7607)
  t160 = (v7413 + v3670)
  t161 = (v7641 + v7633)
  t162 = (v7689 - v7691)
  t163 = (v7709 * v7687)
  t164 = (v7703 + v7691)
  t165 = (v7711 - v7715)
  t166 = (v7717 * v7725)
  t167 = (v7707 * v7691)
  t168 = (v7703 + v7727)
  t169 = (v7731 - v7735)
  t170 = -(v7759)
  t171 = (v7767 - v7691)
  t172 = (v7743 + v7715)
  t173 = -(v7919)
  t174 = (v7929 | v7701)
  t175 = (v7921 * v7931)
  t176 = (v7919 + v7949)
  t177 = -(v7953)
  t178 = -(v7997)
  t179 = zext<?>(v8021)
  t180 = zext<?>(v8024)
  t181 = zext<?>(v8032)
  t182 = zext<?>(v8041)
  t183 = zext<?>(v8046)
  t184 = zext<?>(v8054)
  t185 = zext<?>(v8063)
  t186 = zext<?>(v8066)
  t187 = zext<?>(v8075)
  t188 = (v8083 >> 0x15)
  t189 = (v8092 >> 0x14)
  t190 = zext<?>(v8101)
  t191 = concat(0x0, ((v8118 == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v8126)
  t193 = concat(0x0, (((~(v8138) & ~(v8142)) == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v8163)
  t195 = zext<?>(v8183)
  t196 = zext<?>(v8188)
  t197 = zext<?>(v8197)
  t198 = (v8198 << 0x15)
  t199 = (v8076 | v8208)
  t200 = zext<?>(v8224)
  t201 = zext<?>(v8232)
  t202 = (v8240 >> 0x2a)
  t203 = (v8019 >> 0x29)
  t204 = zext<?>(v8256)
  t205 = concat(0x0, ((v8273 == 1) ? 0x1 : 0x0))
  t206 = concat(0x0, ((v8293 == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v8297)
  t208 = zext<?>(v8300)
  t209 = zext<?>(v8308)
  t210 = zext<?>(v8323)
  t211 = concat(0x0, ((v8329 == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v8333)
  t213 = zext<?>(v8336)
  t214 = concat(0x0, (((~(v8353) & ~(v8357)) == 1) ? 0x1 : 0x0))
  t215 = zext<?>(v8361)
  t216 = zext<?>(v8370)
  t217 = zext<?>(v8380)
  t218 = zext<?>(v8391)
  t219 = zext<?>(v8400)
  t220 = (v8401 << 0x2a)
  t221 = (v8215 & v8418)
  t222 = (v8420 | v8411)
  t223 = zext<?>(v8436)
  t224 = zext<?>(v8444)
  t225 = (v8452 >> 0x3f)
  t226 = concat(0x3b8, ((v8465 == 1) ? 0x1 : 0x0))
  t227 = concat(0x0, (((v8293 == 1) ? 0x1 : 0x0) & v8178))
  t228 = concat(0x0, (((v8273 == 1) ? 0x1 : 0x0) | (((v8293 == 1) ? 0x1 : 0x0) & v8178)))
  t229 = concat(extract<63:8>(v8362), ((v8492 == 1) ? 0x1 : 0x0))
  t230 = concat(extract<63:8>(v8362), (((v8492 == 1) ? 0x1 : 0x0) & (((v8273 == 1) ? 0x1 : 0x0) | (((v8293 == 1) ? 0x1 : 0x0) & v8178))))
  t231 = concat(extract<63:8>(v8362), ((((v8492 == 1) ? 0x1 : 0x0) & (((v8273 == 1) ? 0x1 : 0x0) | (((v8293 == 1) ? 0x1 : 0x0) & v8178))) | ((v8465 == 1) ? 0x1 : 0x0)))
  t232 = concat(extract<63:8>(v8362), (((((v8492 == 1) ? 0x1 : 0x0) & (((v8273 == 1) ? 0x1 : 0x0) | (((v8293 == 1) ? 0x1 : 0x0) & v8178))) | ((v8465 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v8454)))
  t233 = concat(extract<63:8>(v8454), (((~(v8519) & ~(v8523)) == 1) ? 0x1 : 0x0))
  t234 = concat(0x0, (((v8329 == 1) ? 0x1 : 0x0) & (((~(v8138) & ~(v8142)) == 1) ? 0x1 : 0x0)))
  t235 = concat(0x0, ((((~(v8353) & ~(v8357)) == 1) ? 0x1 : 0x0) | (((v8329 == 1) ? 0x1 : 0x0) & (((~(v8138) & ~(v8142)) == 1) ? 0x1 : 0x0))))
  t236 = zext<?>(v8541)
  t237 = concat(extract<63:8>(v8445), ((v8548 == 1) ? 0x1 : 0x0))
  t238 = concat(extract<63:8>(v8445), (((v8548 == 1) ? 0x1 : 0x0) & ((((~(v8353) & ~(v8357)) == 1) ? 0x1 : 0x0) | (((v8329 == 1) ? 0x1 : 0x0) & (((~(v8138) & ~(v8142)) == 1) ? 0x1 : 0x0)))))
  t239 = concat(extract<63:8>(v8445), ((((v8548 == 1) ? 0x1 : 0x0) & ((((~(v8353) & ~(v8357)) == 1) ? 0x1 : 0x0) | (((v8329 == 1) ? 0x1 : 0x0) & (((~(v8138) & ~(v8142)) == 1) ? 0x1 : 0x0)))) | (((~(v8519) & ~(v8523)) == 1) ? 0x1 : 0x0)))
  t240 = concat(extract<63:8>(v8445), (((((v8548 == 1) ? 0x1 : 0x0) & ((((~(v8353) & ~(v8357)) == 1) ? 0x1 : 0x0) | (((v8329 == 1) ? 0x1 : 0x0) & (((~(v8138) & ~(v8142)) == 1) ? 0x1 : 0x0)))) | (((~(v8519) & ~(v8523)) == 1) ? 0x1 : 0x0)) ^ (((((v8492 == 1) ? 0x1 : 0x0) & (((v8273 == 1) ? 0x1 : 0x0) | (((v8293 == 1) ? 0x1 : 0x0) & v8178))) | ((v8465 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v8454))))
  t241 = zext<?>(v8574)
  t242 = (v8575 << 0x3f)
  t243 = ((extract<0:0>((v8427 >> 0x3f)) == 0) ? v8427 : (v8427 & (v8427 - 0x8000000000000000)))
  t244 = (v8585 | v8577)
  t245 = (v8587 - v8607)
  t246 = (v8666 * v8668)
  t247 = concat(extract<63:8>(v8645), 0x1)
  t248 = concat(extract<63:8>(v8542), 0xdc)
  t249 = concat(extract<63:8>(v8645), 0xdd)
  t250 = (v8685 | v6342)
  t251 = concat(extract<63:8>(v8687), ((v8692 == 0) ? 0x1 : 0x0))
  t252 = concat(extract<63:8>(v8645), (0xdd & ((v8692 == 0) ? 0x1 : 0x0)))
  t253 = zext<?>(v8713)
  t254 = (v8729 * v8668)
  t255 = (v8742 * v8740)
  t256 = (v8744 + v8670)
  t257 = (v8756 * v8668)
  t258 = (v8764 + v8758)
  t259 = (v8736 * v8664)
  t260 = (v8783 + v8771)
  t261 = (v8793 * v8740)
  t262 = (v8785 + v8779)
  t263 = (v8795 + v8779)
  t264 = (v8860 - v8862)
  t265 = concat(extract<63:8>(v8862), 0x1)
  t266 = concat(extract<63:8>(v8862), 0xdd)
  t267 = zext<?>(v8927)
  t268 = concat(extract<63:8>(v8928), 0xdc)
  t269 = concat(extract<63:8>(v8928), (0xdc & ((v8692 == 0) ? 0x1 : 0x0)))
  t270 = zext<?>(v8952)
  t271 = (v8962 * v3813)
  t272 = -(v8969)
  t273 = (v9556 * v9564)
  t274 = (v9540 + v9566)
  t275 = -(v9576)
  t276 = (v9566 + v9544)
  t277 = (v9608 + v9638)
  t278 = (v9749 - v9638)
  t279 = (v9770 * v9753)
  t280 = (v9781 - v9751)
  t281 = (v9751 + v9777)
  t282 = (v9783 - v9777)
  t283 = (v9866 * v9564)
  t284 = (v9850 + v9878)
  t285 = (v9878 + v9852)
  t286 = -(v9890)
  t287 = -(v9920)
  t288 = (v9972 - v9970)
  t289 = (v10016 * v10018)
  t290 = (v10007 * v10018)
  t291 = (v10032 * v10028)
  t292 = (v10034 + v10020)
  t293 = (v10018 * v10030)
  t294 = (v10055 + v10048)
  t295 = (v10028 * v10014)
  t296 = (v10071 + v10059)
  t297 = (v10073 + v10067)
  t298 = -(v10114)
  t299 = (v10116 * v9761)
  t300 = (v10128 - v10130)
  t301 = (v10152 - v10144)
  t302 = (v10162 + v10154)
  t303 = (v10194 * v10186)
  t304 = (v10180 - v10201)
  t305 = (v10219 + v10211)
  t306 = (v10240 * v10114)
  t307 = (v10242 - v10124)
  t308 = (v10258 + v10114)
  t309 = -(v10258)
  t310 = (v10268 - v10114)
  t311 = (v10347 - v10339)
  t312 = (v10339 + v3670)
  t313 = (v10365 + v10357)
  t314 = (v10406 + v10398)
  t315 = (v10428 + v10420)
  t316 = (v10442 + v10201)
  t317 = (v10482 + v10474)
  t318 = (v10484 + v7668)
  t319 = extract<63:56>(v2048)
  t320 = extract<55:48>(v2048)
  t321 = extract<47:40>(v2048)
  t322 = extract<39:32>(v2048)
  t323 = extract<31:24>(v2048)
  t324 = extract<23:16>(v2048)
  t325 = extract<15:8>(v2048)
  t326 = extract<63:56>(v2050)
  t327 = extract<55:48>(v2050)
  t328 = extract<47:40>(v2050)
  t329 = extract<39:32>(v2050)
  t330 = extract<31:24>(v2050)
  t331 = extract<23:16>(v2050)
  t332 = extract<15:8>(v2050)
  t333 = extract<63:56>(v2054)
  t334 = extract<55:48>(v2054)
  t335 = extract<47:40>(v2054)
  t336 = extract<39:32>(v2054)
  t337 = extract<31:24>(v2054)
  t338 = extract<23:16>(v2054)
  t339 = extract<15:8>(v2054)
  t340 = extract<63:56>(v2058)
  t341 = extract<55:48>(v2058)
  t342 = extract<47:40>(v2058)
  t343 = extract<39:32>(v2058)
  t344 = extract<31:24>(v2058)
  t345 = extract<23:16>(v2058)
  t346 = extract<15:8>(v2058)
  t347 = extract<63:56>(v2056)
  t348 = extract<55:48>(v2056)
  t349 = extract<47:40>(v2056)
  t350 = extract<39:32>(v2056)
  t351 = extract<31:24>(v2056)
  t352 = extract<23:16>(v2056)
  t353 = extract<15:8>(v2056)
  t354 = extract<63:56>(v2051)
  t355 = extract<55:48>(v2051)
  t356 = extract<47:40>(v2051)
  t357 = extract<39:32>(v2051)
  t358 = extract<31:24>(v2051)
  t359 = extract<23:16>(v2051)
  t360 = extract<15:8>(v2051)
  t361 = extract<63:56>(v2053)
  t362 = extract<55:48>(v2053)
  t363 = extract<47:40>(v2053)
  t364 = extract<39:32>(v2053)
  t365 = extract<31:24>(v2053)
  t366 = extract<23:16>(v2053)
  t367 = extract<15:8>(v2053)
  t368 = extract<63:56>(v2055)
  t369 = extract<55:48>(v2055)
  t370 = extract<47:40>(v2055)
  t371 = extract<39:32>(v2055)
  t372 = extract<31:24>(v2055)
  t373 = extract<23:16>(v2055)
  t374 = extract<15:8>(v2055)
  t375 = extract<63:56>(v2057)
  t376 = extract<55:48>(v2057)
  t377 = extract<47:40>(v2057)
  t378 = extract<39:32>(v2057)
  t379 = extract<31:24>(v2057)
  t380 = extract<23:16>(v2057)
  t381 = extract<15:8>(v2057)
  t382 = extract<63:56>(v2403)
  t383 = extract<55:48>(v2403)
  t384 = extract<47:40>(v2403)
  t385 = extract<39:32>(v2403)
  t386 = extract<31:24>(v2403)
  t387 = extract<23:16>(v2403)
  t388 = extract<15:8>(v2403)
  t389 = extract<63:56>(v2059)
  t390 = extract<55:48>(v2059)
  t391 = extract<47:40>(v2059)
  t392 = extract<39:32>(v2059)
  t393 = extract<31:24>(v2059)
  t394 = extract<23:16>(v2059)
  t395 = extract<15:8>(v2059)
  t396 = extract<63:56>(v2049)
  t397 = extract<55:48>(v2049)
  t398 = extract<47:40>(v2049)
  t399 = extract<39:32>(v2049)
  t400 = extract<31:24>(v2049)
  t401 = extract<23:16>(v2049)
  t402 = extract<15:8>(v2049)
  t403 = extract<63:56>(v3683)
  t404 = extract<55:48>(v3683)
  t405 = extract<47:40>(v3683)
  t406 = extract<39:32>(v3683)
  t407 = extract<31:24>(v3683)
  t408 = extract<23:16>(v3683)
  t409 = extract<15:8>(v3683)
  t410 = extract<63:56>(v3696)
  t411 = extract<55:48>(v3696)
  t412 = extract<47:40>(v3696)
  t413 = extract<39:32>(v3696)
  t414 = extract<31:24>(v3696)
  t415 = extract<23:16>(v3696)
  t416 = extract<15:8>(v3696)
  t417 = extract<63:56>(v3709)
  t418 = extract<55:48>(v3709)
  t419 = extract<47:40>(v3709)
  t420 = extract<39:32>(v3709)
  t421 = extract<31:24>(v3709)
  t422 = extract<23:16>(v3709)
  t423 = extract<15:8>(v3709)
  t424 = extract<63:56>(v3722)
  t425 = extract<55:48>(v3722)
  t426 = extract<47:40>(v3722)
  t427 = extract<39:32>(v3722)
  t428 = extract<31:24>(v3722)
  t429 = extract<23:16>(v3722)
  t430 = extract<15:8>(v3722)
  t431 = extract<63:56>(v3735)
  t432 = extract<55:48>(v3735)
  t433 = extract<47:40>(v3735)
  t434 = extract<39:32>(v3735)
  t435 = extract<31:24>(v3735)
  t436 = extract<23:16>(v3735)
  t437 = extract<15:8>(v3735)
  t438 = extract<63:56>(v3761)
  t439 = extract<55:48>(v3761)
  t440 = extract<47:40>(v3761)
  t441 = extract<39:32>(v3761)
  t442 = extract<31:24>(v3761)
  t443 = extract<23:16>(v3761)
  t444 = extract<15:8>(v3761)
  t445 = extract<63:56>(v3774)
  t446 = extract<55:48>(v3774)
  t447 = extract<47:40>(v3774)
  t448 = extract<39:32>(v3774)
  t449 = extract<31:24>(v3774)
  t450 = extract<23:16>(v3774)
  t451 = extract<15:8>(v3774)
  t452 = extract<63:56>(v3787)
  t453 = extract<55:48>(v3787)
  t454 = extract<47:40>(v3787)
  t455 = extract<39:32>(v3787)
  t456 = extract<31:24>(v3787)
  t457 = extract<23:16>(v3787)
  t458 = extract<15:8>(v3787)
  t459 = extract<63:56>(v3813)
  t460 = extract<55:48>(v3813)
  t461 = extract<47:40>(v3813)
  t462 = extract<39:32>(v3813)
  t463 = extract<31:24>(v3813)
  t464 = extract<23:16>(v3813)
  t465 = extract<15:8>(v3813)
  t466 = extract<31:0>(v5622)
  t467 = extract<31:0>(v5691)
  t468 = extract<31:0>(v5760)
  t469 = extract<31:0>(v5833)
  t470 = extract<31:0>(v6000)
  t471 = (v6039 - v6046)
  t472 = (extract<31:0>(v6063) & extract<31:0>(v5981))
  t473 = extract<31:0>(v6096)
  t474 = extract<31:0>(v6152)
  t475 = extract<31:0>(v6219)
  t476 = extract<63:56>(v6342)
  t477 = extract<55:48>(v6342)
  t478 = extract<47:40>(v6342)
  t479 = extract<39:32>(v6342)
  t480 = extract<31:24>(v6342)
  t481 = extract<23:16>(v6342)
  t482 = extract<15:8>(v6342)
  t483 = extract<31:0>(v6379)
  t484 = extract<63:56>(v6449)
  t485 = extract<55:48>(v6449)
  t486 = extract<47:40>(v6449)
  t487 = extract<39:32>(v6449)
  t488 = extract<31:24>(v6449)
  t489 = extract<23:16>(v6449)
  t490 = extract<15:8>(v6449)
  t491 = (0x1 & ((v6347 == 1) ? 0x1 : 0x0))
  t492 = zext<?>(v6471)
  t493 = (extract<31:0>(v6469) & v6472)
  t494 = extract<63:56>(v6476)
  t495 = extract<55:48>(v6476)
  t496 = extract<47:40>(v6476)
  t497 = extract<39:32>(v6476)
  t498 = extract<31:24>(v6475)
  t499 = extract<23:16>(v6475)
  t500 = extract<15:8>(v6475)
  t501 = extract<31:0>(v6513)
  t502 = extract<63:56>(v6552)
  t503 = extract<55:48>(v6552)
  t504 = extract<47:40>(v6552)
  t505 = extract<39:32>(v6552)
  t506 = extract<31:24>(v6552)
  t507 = extract<23:16>(v6552)
  t508 = extract<15:8>(v6552)
  t509 = extract<31:0>(v7128)
  t510 = extract<31:0>(v7182)
  t511 = extract<31:0>(v7249)
  t512 = extract<31:0>(v7321)
  t513 = extract<63:56>(v7668)
  t514 = extract<55:48>(v7668)
  t515 = extract<47:40>(v7668)
  t516 = extract<39:32>(v7668)
  t517 = extract<31:24>(v7668)
  t518 = extract<23:16>(v7668)
  t519 = extract<15:8>(v7668)
  t520 = extract<63:56>(v7879)
  t521 = extract<55:48>(v7879)
  t522 = extract<47:40>(v7879)
  t523 = extract<39:32>(v7879)
  t524 = extract<31:24>(v7879)
  t525 = extract<23:16>(v7879)
  t526 = extract<15:8>(v7879)
  t527 = extract<63:56>(v7931)
  t528 = extract<55:48>(v7931)
  t529 = extract<47:40>(v7931)
  t530 = extract<39:32>(v7931)
  t531 = extract<31:24>(v7931)
  t532 = extract<23:16>(v7931)
  t533 = extract<15:8>(v7931)
  t534 = extract<63:56>(v7953)
  t535 = extract<55:48>(v7953)
  t536 = extract<47:40>(v7953)
  t537 = extract<39:32>(v7953)
  t538 = extract<31:24>(v7953)
  t539 = extract<23:16>(v7953)
  t540 = extract<15:8>(v7953)
  t541 = extract<31:0>(v8019)
  t542 = (v8021 & 0xf276d)
  t543 = (v8024 + v8024)
  t544 = extract<31:0>((v8019 + v8017))
  t545 = (v8041 & 0x1fffff)
  t546 = -(v8032)
  t547 = extract<31:0>((v8019 + v8055))
  t548 = (v8063 + 0xf276d)
  t549 = (v8066 & 0x1fffff)
  t550 = (extract<31:0>(v8094) & 0x38816)
  t551 = (v8046 - 0xf276d)
  t552 = extract<31:0>(v8124)
  t553 = (v8075 - v8046)
  t554 = (extract<31:0>(v8085) + v8126)
  t555 = ((v8118 == 1) ? 0x1 : 0x0)
  t556 = extract<31:0>((v8164 + v8181))
  t557 = (v8183 - v8101)
  t558 = (v8188 - extract<31:0>(v8144))
  t559 = (v8183 & 0x1fffff)
  t560 = (v8197 & 0x1fffff)
  t561 = (extract<31:0>(v8249) & 0x77151)
  t562 = (v8224 - 0x11c40b)
  t563 = (v8163 & 0x1fffff)
  t564 = extract<31:0>(v8295)
  t565 = (v8297 & v8126)
  t566 = (v8300 | extract<31:0>(v8279))
  t567 = (v8101 | extract<31:0>(v8144))
  t568 = extract<31:0>(v8331)
  t569 = (v8333 & extract<31:0>(v8144))
  t570 = (v8232 - v8224)
  t571 = (v8308 + extract<31:0>(v8242))
  t572 = (v8336 | extract<31:0>(v8359))
  t573 = (0x3b8a8 + v8361)
  t574 = (v8380 - v8256)
  t575 = (v8391 - v8370)
  t576 = (v8380 & 0x1fffff)
  t577 = (v8400 & 0x1fffff)
  t578 = (v8436 - 0x3b8a8)
  t579 = (v8361 & 0x1fffff)
  t580 = (v8444 - v8436)
  t581 = (v8370 + v8256)
  t582 = (((((v8548 == 1) ? 0x1 : 0x0) & ((((~(v8353) & ~(v8357)) == 1) ? 0x1 : 0x0) | (((v8329 == 1) ? 0x1 : 0x0) & (((~(v8138) & ~(v8142)) == 1) ? 0x1 : 0x0)))) | (((~(v8519) & ~(v8523)) == 1) ? 0x1 : 0x0)) ^ (((((v8492 == 1) ? 0x1 : 0x0) & (((v8273 == 1) ? 0x1 : 0x0) | (((v8293 == 1) ? 0x1 : 0x0) & v8178))) | ((v8465 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v8454)))
  t583 = zext<?>(v8573)
  t584 = extract<63:56>(v8587)
  t585 = extract<55:48>(v8587)
  t586 = extract<47:40>(v8587)
  t587 = extract<39:32>(v8587)
  t588 = extract<31:24>(v8587)
  t589 = extract<23:16>(v8587)
  t590 = extract<15:8>(v8587)
  t591 = extract<63:56>(v8645)
  t592 = extract<55:48>(v8645)
  t593 = extract<47:40>(v8645)
  t594 = extract<39:32>(v8645)
  t595 = extract<31:24>(v8645)
  t596 = extract<23:16>(v8645)
  t597 = extract<15:8>(v8645)
  t598 = (0xdd & ((v8692 == 0) ? 0x1 : 0x0))
  t599 = zext<?>(v8712)
  t600 = extract<63:56>(v8714)
  t601 = extract<55:48>(v8714)
  t602 = extract<47:40>(v8714)
  t603 = extract<39:32>(v8714)
  t604 = extract<31:24>(v8713)
  t605 = extract<23:16>(v8713)
  t606 = extract<15:8>(v8713)
  t607 = extract<63:56>(v8841)
  t608 = extract<55:48>(v8841)
  t609 = extract<47:40>(v8841)
  t610 = extract<39:32>(v8841)
  t611 = extract<31:24>(v8841)
  t612 = extract<23:16>(v8841)
  t613 = extract<15:8>(v8841)
  t614 = extract<31:0>(v8676)
  t615 = (0xdc & ((v8692 == 0) ? 0x1 : 0x0))
  t616 = zext<?>(v8951)
  t617 = extract<63:56>(v9323)
  t618 = extract<55:48>(v9323)
  t619 = extract<47:40>(v9323)
  t620 = extract<39:32>(v9323)
  t621 = extract<31:24>(v9323)
  t622 = extract<23:16>(v9323)
  t623 = extract<15:8>(v9323)
  t624 = extract<63:56>(v9336)
  t625 = extract<55:48>(v9336)
  t626 = extract<47:40>(v9336)
  t627 = extract<39:32>(v9336)
  t628 = extract<31:24>(v9336)
  t629 = extract<23:16>(v9336)
  t630 = extract<15:8>(v9336)
  t631 = extract<63:56>(v9349)
  t632 = extract<55:48>(v9349)
  t633 = extract<47:40>(v9349)
  t634 = extract<39:32>(v9349)
  t635 = extract<31:24>(v9349)
  t636 = extract<23:16>(v9349)
  t637 = extract<15:8>(v9349)
  t638 = extract<63:56>(v9362)
  t639 = extract<55:48>(v9362)
  t640 = extract<47:40>(v9362)
  t641 = extract<39:32>(v9362)
  t642 = extract<31:24>(v9362)
  t643 = extract<23:16>(v9362)
  t644 = extract<15:8>(v9362)
  t645 = extract<63:56>(v8876)
  t646 = extract<55:48>(v8876)
  t647 = extract<47:40>(v8876)
  t648 = extract<39:32>(v8876)
  t649 = extract<31:24>(v8876)
  t650 = extract<23:16>(v8876)
  t651 = extract<15:8>(v8876)
  t652 = extract<63:56>(v9501)
  t653 = extract<55:48>(v9501)
  t654 = extract<47:40>(v9501)
  t655 = extract<39:32>(v9501)
  t656 = extract<31:24>(v9501)
  t657 = extract<23:16>(v9501)
  t658 = extract<15:8>(v9501)
  t659 = extract<63:56>(v9730)
  t660 = extract<55:48>(v9730)
  t661 = extract<47:40>(v9730)
  t662 = extract<39:32>(v9730)
  t663 = extract<31:24>(v9730)
  t664 = extract<23:16>(v9730)
  t665 = extract<15:8>(v9730)
  t666 = extract<63:56>(v9807)
  t667 = extract<55:48>(v9807)
  t668 = extract<47:40>(v9807)
  t669 = extract<39:32>(v9807)
  t670 = extract<31:24>(v9807)
  t671 = extract<23:16>(v9807)
  t672 = extract<15:8>(v9807)
  t673 = extract<63:56>(v9951)
  t674 = extract<55:48>(v9951)
  t675 = extract<47:40>(v9951)
  t676 = extract<39:32>(v9951)
  t677 = extract<31:24>(v9951)
  t678 = extract<23:16>(v9951)
  t679 = extract<15:8>(v9951)
  t680 = extract<63:56>(v9986)
  t681 = extract<55:48>(v9986)
  t682 = extract<47:40>(v9986)
  t683 = extract<39:32>(v9986)
  t684 = extract<31:24>(v9986)
  t685 = extract<23:16>(v9986)
  t686 = extract<15:8>(v9986)
  t687 = extract<63:56>(v10093)
  t688 = extract<55:48>(v10093)
  t689 = extract<47:40>(v10093)
  t690 = extract<39:32>(v10093)
  t691 = extract<31:24>(v10093)
  t692 = extract<23:16>(v10093)
  t693 = extract<15:8>(v10093)
  t694 = extract<63:56>(v10320)
  t695 = extract<55:48>(v10320)
  t696 = extract<47:40>(v10320)
  t697 = extract<39:32>(v10320)
  t698 = extract<31:24>(v10320)
  t699 = extract<23:16>(v10320)
  t700 = extract<15:8>(v10320)
  t701 = extract<63:56>(v10379)
  t702 = extract<55:48>(v10379)
  t703 = extract<47:40>(v10379)
  t704 = extract<39:32>(v10379)
  t705 = extract<31:24>(v10379)
  t706 = extract<23:16>(v10379)
  t707 = extract<15:8>(v10379)
  t708 = extract<7:0>(v10558)
  t709 = (0x2 * extract<7:0>(v10558))
  t710 = (0x3 * extract<7:0>(v10558))
  t711 = (0x4 * extract<7:0>(v10558))
  t712 = (0x5 * extract<7:0>(v10558))
  t713 = (0x6 * extract<7:0>(v10558))
  t714 = (0x7 * extract<7:0>(v10558))
  t715 = (0x8 * extract<7:0>(v10558))
  t716 = (0x9 * extract<7:0>(v10558))
  t717 = (0xa * extract<7:0>(v10558))
  t718 = (0xb * extract<7:0>(v10558))
  t719 = (0xc * extract<7:0>(v10558))
  t720 = (0xd * extract<7:0>(v10558))
  t721 = (0xe * extract<7:0>(v10558))
  t722 = (0xf * extract<7:0>(v10558))
  t723 = (0x10 * extract<7:0>(v10558))
  t724 = (0x11 * extract<7:0>(v10558))
  t725 = (0x12 * extract<7:0>(v10558))
  t726 = (0x13 * extract<7:0>(v10558))
  t727 = (0x14 * extract<7:0>(v10558))
  t728 = (0x15 * extract<7:0>(v10558))
  t729 = (0x16 * extract<7:0>(v10558))
  t730 = (0x17 * extract<7:0>(v10558))
  t731 = (0x18 * extract<7:0>(v10558))
  t732 = (0x19 * extract<7:0>(v10558))
  t733 = (0x1a * extract<7:0>(v10558))
  t734 = (0x1b * extract<7:0>(v10558))
  t735 = (0x1c * extract<7:0>(v10558))
  t736 = (0x1d * extract<7:0>(v10558))
  t737 = (0x1e * extract<7:0>(v10558))
  t738 = (0x1f * extract<7:0>(v10558))
  t739 = (0x20 * extract<7:0>(v10558))
  t740 = (0x21 * extract<7:0>(v10558))
  t741 = (0x22 * extract<7:0>(v10558))
  t742 = (0x23 * extract<7:0>(v10558))
  t743 = (0x24 * extract<7:0>(v10558))
  t744 = (0x25 * extract<7:0>(v10558))
  t745 = (0x26 * extract<7:0>(v10558))
  t746 = (0x27 * extract<7:0>(v10558))
  t747 = (0x28 * extract<7:0>(v10558))
  t748 = (0x29 * extract<7:0>(v10558))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400b740c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1413777dc: mov rbp, rsp
    rbp = v2783;

    // 0x1413777e6: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1413777ee: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1413777f6: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x14137786d: mov rax, r15
    rax = v2926;

    // 0x141377870: mov rdx, rcx
    rdx = v2807;

    // 0x141377898: add r9, rcx
    r9 = v2984;

    // 0x1413778b6: mov rax, r15
    rax = v3031;

    // 0x1413778d0: add rdi, rcx
    rdi = v3063;

    // 0x1413778d3: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1413778e0: mov rdx, r9
    rdx = v3079;

    // 0x1413778e6: mov rcx, r9
    rcx = v3079;

    // 0x1413778fe: mov r8, r14
    r8 = v3119;

    // 0x14137790c: mov rsi, r11
    rsi = v3132;

    // 0x14137791e: add rsi, rax
    rsi = v3145;

    // 0x141377928: mov r12, rsi
    r12 = v3160;

    // 0x14137792b: add rsi, r8
    rsi = v3125;

    // 0x1413779a7: mov rax, r13
    rax = v3198;

    // 0x141377a59: mov rax, qword ptr [rbp - 0xf0]
    rax = v2673;

    // 0x141377a60: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141377a6a: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x141377a75: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x141377a7d: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x141377a88: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x141377a96: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x141377ab2: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x141377ac0: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x141377ace: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x141377ad9: mov rcx, qword ptr [rax + 0x198]
    rcx = v2729;

    // 0x141377ae7: mov rax, qword ptr [rax + 0xe8]
    rax = v2051;

    // 0x141377afc: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2992;

    // 0x141377b1c: mov r10, qword ptr [rbp - 0x50]
    r10 = v2809;

    // 0x141377b23: mov rdx, r15
    rdx = v3031;

    // 0x141377b36: mov r9, qword ptr [rbp - 0x18]
    r9 = v2924;

    // 0x141377b3e: mov r8, qword ptr [rbp - 0x90]
    r8 = v2805;

    // 0x141377b48: add rcx, rdi
    rcx = v3884;

    // 0x141377b83: mov rdx, r15
    rdx = v3031;

    // 0x141377b9d: add rcx, rdi
    rcx = v3973;

    // 0x141377bd8: mov rdx, r15
    rdx = v3031;

    // 0x141377bf2: add rcx, rdi
    rcx = v4062;

    // 0x141377c34: mov rdx, r15
    rdx = v3031;

    // 0x141377c4e: add rcx, rdi
    rcx = v4162;

    // 0x141377c7a: mov rcx, r15
    rcx = v3031;

    // 0x141377c94: add rdi, rdx
    rdi = v4237;

    // 0x141377ca8: mov rcx, r15
    rcx = v3031;

    // 0x141377cc2: add rdi, rdx
    rdi = v4297;

    // 0x141377ced: add rdx, rcx
    rdx = v4355;

    // 0x141377d2d: mov r15, r9
    r15 = v4444;

    // 0x141377d37: mov rax, r15
    rax = v4457;

    // 0x141377d47: mov r11, r15
    r11 = v4457;

    // 0x141377d6b: mov r13, r9
    r13 = v4444;

    // 0x141377d75: mov rax, r13
    rax = v4528;

    // 0x141377d7c: mov rsi, r13
    rsi = v4528;

    // 0x141377da4: mov r15, r9
    r15 = v4444;

    // 0x141377dae: mov rax, r15
    rax = v4601;

    // 0x141377db5: mov r12, r15
    r12 = v4601;

    // 0x141377e29: mov r14, r10
    r14 = v3847;

    // 0x141377e3e: or rcx, rax
    rcx = v4640;

    // 0x141377e56: mov rax, r9
    rax = v4800;

    // 0x141377e5d: mov r13, r9
    r13 = v4800;

    // 0x141377e67: shr r13, cl
    r13 = v4817;

    // 0x141377e8c: imul rax, rdx
    rax = v4509;

    // 0x141377edc: mov r11, qword ptr [rbp - 0x98]
    r11 = v2807;

    // 0x141377f07: mov r13, rax
    r13 = v4989;

    // 0x141377f11: mov rsi, r13
    rsi = v5002;

    // 0x141377f20: mov rdi, r13
    rdi = v5002;

    // 0x141377f50: mov r9, rax
    r9 = v4989;

    // 0x141377f5a: mov rsi, r9
    rsi = v5093;

    // 0x141377f61: mov r13, r9
    r13 = v5093;

    // 0x141377fa1: mov r8, rax
    r8 = v4989;

    // 0x141377faf: mov rdx, rax
    rdx = v5195;

    // 0x141377fb6: mov rsi, rax
    rsi = v5195;

    // 0x141377fd2: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4245;

    // 0x14137801d: mov rsi, r8
    rsi = v5311;

    // 0x141378024: mov r9, r8
    r9 = v5311;

    // 0x141378063: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2805;

    // 0x14137806a: mov rcx, rdx
    rcx = v5399;

    // 0x14137809d: mov rax, rdx
    rax = v5399;

    // 0x1413780cc: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5052;

    // 0x1413780dc: add rsi, rbx
    rsi = v5139;

    // 0x1413780e8: add r13, rbx
    r13 = v5139;

    // 0x1413780eb: sub rbx, rdi
    rbx = v5139;

    // 0x1413780ee: add r11, rbx
    r11 = v5549;

    // 0x141378123: mov r10, qword ptr [rbp - 0x88]
    r10 = v3709;

    // 0x14137812a: mov rax, r10
    rax = v5605;

    // 0x14137812d: xor rax, r9
    rax = t1;

    // 0x141378130: imul rax, r9
    rax = t2;

    // 0x141378134: mov rsi, rax
    rsi = v5616;

    // 0x141378137: shr rsi, 0x3c
    rsi = t3;

    // 0x141378144: mov r8, rax
    r8 = v5616;

    // 0x141378149: shr r8, cl
    r8 = t4;

    // 0x14137814c: mov ecx, esi
    rcx = t5;

    // 0x14137814e: shr r8, cl
    r8 = t6;

    // 0x141378151: xor r8, rax
    r8 = t7;

    // 0x14137815e: mov rdx, r10
    rdx = v5605;

    // 0x141378161: xor rdx, rax
    rdx = t8;

    // 0x141378164: imul rdx, rax
    rdx = t9;

    // 0x141378168: mov rsi, rdx
    rsi = v5685;

    // 0x14137816b: shr rsi, 0x3c
    rsi = t10;

    // 0x14137816f: mov r15, rdx
    r15 = v5685;

    // 0x141378174: shr r15, cl
    r15 = t11;

    // 0x141378177: mov ecx, esi
    rcx = t12;

    // 0x141378179: shr r15, cl
    r15 = t13;

    // 0x14137817c: imul r8, r9
    r8 = t14;

    // 0x141378180: xor r15, rdx
    r15 = t15;

    // 0x141378183: imul r15, rax
    r15 = t16;

    // 0x141378187: xor r15, r8
    r15 = t17;

    // 0x141378194: mov rdx, r10
    rdx = v5605;

    // 0x141378197: mov r12, r10
    r12 = v5605;

    // 0x14137819a: xor rdx, rax
    rdx = t18;

    // 0x14137819d: imul rdx, rax
    rdx = t19;

    // 0x1413781a1: mov rsi, rdx
    rsi = v5754;

    // 0x1413781a4: shr rsi, 0x3c
    rsi = t20;

    // 0x1413781a8: mov r10, rdx
    r10 = v5754;

    // 0x1413781ad: shr r10, cl
    r10 = t21;

    // 0x1413781b0: mov ecx, esi
    rcx = t22;

    // 0x1413781b2: shr r10, cl
    r10 = t23;

    // 0x1413781bf: add r9, r15
    r9 = t24;

    // 0x1413781c2: xor r10, rdx
    r10 = t25;

    // 0x1413781c5: imul r10, rax
    r10 = t26;

    // 0x1413781c9: xor r10, r8
    r10 = t27;

    // 0x1413781d6: mov rdx, r12
    rdx = v5745;

    // 0x1413781d9: xor rdx, rax
    rdx = t28;

    // 0x1413781dc: imul rdx, rax
    rdx = t29;

    // 0x1413781e0: mov rsi, rdx
    rsi = v5827;

    // 0x1413781e3: shr rsi, 0x3c
    rsi = t30;

    // 0x1413781e7: mov r15, rdx
    r15 = v5827;

    // 0x1413781ec: shr r15, cl
    r15 = t31;

    // 0x1413781ef: mov ecx, esi
    rcx = t32;

    // 0x1413781f1: shr r15, cl
    r15 = t33;

    // 0x1413781fe: xor rcx, r10
    rcx = t34;

    // 0x141378201: xor r15, rdx
    r15 = t35;

    // 0x141378204: imul r15, rax
    r15 = t36;

    // 0x141378208: xor r15, r8
    r15 = t37;

    // 0x141378215: xor rax, r15
    rax = t38;

    // 0x141378218: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4947;

    // 0x14137821c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5518;

    // 0x14137822f: add rdi, rsi
    rdi = v5916;

    // 0x141378252: or rax, rcx
    rax = t39;

    // 0x141378255: sete r15b
    r15 = t40;

    // 0x141378263: mov rdx, r12
    rdx = v5745;

    // 0x141378266: xor rdx, rax
    rdx = t41;

    // 0x141378269: imul rdx, rax
    rdx = t42;

    // 0x14137826d: mov rsi, rdx
    rsi = v5994;

    // 0x141378270: shr rsi, 0x3c
    rsi = t43;

    // 0x141378274: mov r12, rdx
    r12 = v5994;

    // 0x141378279: shr r12, cl
    r12 = t44;

    // 0x14137827c: mov ecx, esi
    rcx = t45;

    // 0x14137827e: shr r12, cl
    r12 = t46;

    // 0x141378281: xor r12, rdx
    r12 = t47;

    // 0x141378284: imul r12, rax
    r12 = t48;

    // 0x141378288: xor r12, r8
    r12 = t49;

    // 0x14137829b: sete r10b
    r10 = t50;

    // 0x14137829f: and r10d, r15d
    r10 = t51;

    // 0x1413782a2: imul r10, r9
    r10 = t52;

    // 0x1413782b0: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3722;

    // 0x1413782b7: mov rax, rbx
    rax = v6079;

    // 0x1413782ba: xor rax, r9
    rax = t53;

    // 0x1413782bd: imul rax, r9
    rax = t54;

    // 0x1413782c1: mov rsi, rax
    rsi = v6090;

    // 0x1413782c4: shr rsi, 0x3c
    rsi = t55;

    // 0x1413782c8: mov r8, rax
    r8 = v6090;

    // 0x1413782d1: shr r8, cl
    r8 = t56;

    // 0x1413782d4: mov ecx, esi
    rcx = t57;

    // 0x1413782d6: shr r8, cl
    r8 = t58;

    // 0x1413782d9: xor r8, rax
    r8 = t59;

    // 0x1413782e6: mov rdx, rbx
    rdx = v6079;

    // 0x1413782e9: mov r11, rbx
    r11 = v6079;

    // 0x1413782ec: xor rdx, rax
    rdx = t60;

    // 0x1413782ef: imul rdx, rax
    rdx = t61;

    // 0x1413782f3: mov rsi, rdx
    rsi = v6146;

    // 0x1413782f6: shr rsi, 0x3c
    rsi = t62;

    // 0x1413782fa: mov rbx, rdx
    rbx = v6146;

    // 0x1413782ff: shr rbx, cl
    rbx = t63;

    // 0x141378302: mov ecx, esi
    rcx = t64;

    // 0x141378304: shr rbx, cl
    rbx = t65;

    // 0x141378307: imul r8, r9
    r8 = t66;

    // 0x14137830b: xor rbx, rdx
    rbx = t67;

    // 0x14137830e: imul rbx, rax
    rbx = t68;

    // 0x141378312: xor rbx, r8
    rbx = t69;

    // 0x14137831f: mov rdx, r11
    rdx = v6137;

    // 0x141378322: xor rdx, rax
    rdx = t70;

    // 0x141378325: imul rdx, rax
    rdx = t71;

    // 0x141378329: mov rsi, rdx
    rsi = v6213;

    // 0x14137832c: shr rsi, 0x3c
    rsi = t72;

    // 0x141378330: mov r9, rdx
    r9 = v6213;

    // 0x141378335: shr r9, cl
    r9 = t73;

    // 0x141378338: mov ecx, esi
    rcx = t74;

    // 0x14137833a: shr r9, cl
    r9 = t75;

    // 0x141378347: xor rcx, rbx
    rcx = t76;

    // 0x14137834a: xor r9, rdx
    r9 = t77;

    // 0x14137834d: imul r9, rax
    r9 = t78;

    // 0x141378351: xor r9, r8
    r9 = t79;

    // 0x14137835e: xor rax, r9
    rax = t80;

    // 0x141378361: mov rsi, rax
    rsi = v6276;

    // 0x141378384: sub r9, r10
    r9 = t81;

    // 0x141378387: add r9, 0x5bccb
    r9 = t82;

    // 0x14137838e: imul r9, rax
    r9 = v6330;

    // 0x141378392: or rsi, rcx
    rsi = t83;

    // 0x14137839c: sete al
    rax = t84;

    // 0x1413783a9: mov rbx, r11
    rbx = v6137;

    // 0x1413783ac: xor rbx, rdx
    rbx = t85;

    // 0x1413783af: imul rbx, rdx
    rbx = t86;

    // 0x1413783b3: mov rsi, rbx
    rsi = v6373;

    // 0x1413783b6: shr rsi, 0x3c
    rsi = t87;

    // 0x1413783ba: mov r15, rbx
    r15 = v6373;

    // 0x1413783bf: shr r15, cl
    r15 = t88;

    // 0x1413783c2: mov ecx, esi
    rcx = t89;

    // 0x1413783c4: shr r15, cl
    r15 = t90;

    // 0x1413783d1: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4305;

    // 0x1413783dd: xor r15, rbx
    r15 = t91;

    // 0x1413783e0: imul r15, rdx
    r15 = t92;

    // 0x1413783e7: and dl, al
    rdx = t93;

    // 0x1413783e9: xor r15, r8
    r15 = t94;

    // 0x1413783f6: xor rax, r15
    rax = t95;

    // 0x141378405: sete cl
    rcx = t96;

    // 0x141378408: movzx eax, dl
    rax = t97;

    // 0x14137840b: and ecx, eax
    rcx = t98;

    // 0x14137840d: mov r14, rcx
    r14 = v6476;

    // 0x14137841e: mov rdx, r11
    rdx = v6137;

    // 0x141378421: xor rdx, rax
    rdx = t99;

    // 0x141378424: imul rdx, rax
    rdx = t100;

    // 0x141378428: mov rsi, rdx
    rsi = v6507;

    // 0x14137842b: shr rsi, 0x3c
    rsi = t101;

    // 0x14137842f: mov rbx, rdx
    rbx = v6507;

    // 0x141378434: shr rbx, cl
    rbx = t102;

    // 0x141378437: mov ecx, esi
    rcx = t103;

    // 0x141378439: shr rbx, cl
    rbx = t104;

    // 0x14137843c: xor rbx, rdx
    rbx = t105;

    // 0x14137843f: imul rbx, rax
    rbx = t106;

    // 0x141378443: xor rbx, r8
    rbx = t107;

    // 0x14137844d: add r9, r10
    r9 = t108;

    // 0x141378450: mov rax, rbx
    rax = v6552;

    // 0x141378453: sub rax, r9
    rax = t109;

    // 0x141378460: add r12, rax
    r12 = t110;

    // 0x141378483: mov r10, rdi
    r10 = v6602;

    // 0x141378486: xor r10, rax
    r10 = v6606;

    // 0x14137848d: mov rsi, r10
    rsi = v6617;

    // 0x141378494: mov r11, qword ptr [rbp - 0x50]
    r11 = v2809;

    // 0x1413784a1: mov r8, r10
    r8 = v6617;

    // 0x1413784ab: shr r8, cl
    r8 = v6653;

    // 0x1413784ae: imul r12, r14
    r12 = t111;

    // 0x1413784b2: add r12, r9
    r12 = t112;

    // 0x1413784c6: mov r9, rdi
    r9 = v6602;

    // 0x1413784c9: xor r9, rax
    r9 = v6692;

    // 0x1413784d0: mov rsi, r9
    rsi = v6703;

    // 0x1413784d7: mov r10, r9
    r10 = v6703;

    // 0x141378505: mov r10, rdi
    r10 = v6602;

    // 0x141378508: xor r10, rax
    r10 = v6763;

    // 0x14137850f: mov rsi, r10
    rsi = v6774;

    // 0x141378516: mov rbx, r10
    rbx = v6774;

    // 0x14137853d: mov r11, qword ptr [rbp - 0x20]
    r11 = v2851;

    // 0x14137854e: sub rsi, r12
    rsi = t113;

    // 0x14137855c: mov r14, rsi
    r14 = v6868;

    // 0x14137856f: mov r9, rdi
    r9 = v6602;

    // 0x141378572: xor r9, rax
    r9 = v6883;

    // 0x141378579: mov rsi, r9
    rsi = v6894;

    // 0x141378580: mov r10, r9
    r10 = v6894;

    // 0x141378597: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4897;

    // 0x14137859e: mov r13, qword ptr [rbp - 0x18]
    r13 = v4363;

    // 0x1413785c5: mov r10, rcx
    r10 = v6986;

    // 0x1413785d2: xor rdi, rax
    rdi = v6990;

    // 0x1413785d9: mov rsi, rdi
    rsi = v6999;

    // 0x1413785e0: mov r9, rdi
    r9 = v6999;

    // 0x141378608: mov rax, r9
    rax = v7063;

    // 0x14137860b: sub rax, r12
    rax = t114;

    // 0x14137860e: sub rax, r14
    rax = v7083;

    // 0x14137861b: add r15, rax
    r15 = t115;

    // 0x141378628: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3683;

    // 0x14137862f: mov rax, r11
    rax = v7111;

    // 0x141378632: xor rax, r8
    rax = t116;

    // 0x141378635: imul rax, r8
    rax = t117;

    // 0x141378639: mov rdx, rax
    rdx = v7122;

    // 0x14137863c: shr rdx, 0x3c
    rdx = t118;

    // 0x141378640: mov rdi, rax
    rdi = v7122;

    // 0x14137864a: shr rdi, cl
    rdi = t119;

    // 0x14137864d: mov ecx, edx
    rcx = t120;

    // 0x14137864f: shr rdi, cl
    rdi = t121;

    // 0x141378652: xor rdi, rax
    rdi = t122;

    // 0x14137865f: mov r9, r11
    r9 = v7111;

    // 0x141378662: xor r9, rax
    r9 = t123;

    // 0x141378665: imul r9, rax
    r9 = t124;

    // 0x141378669: mov rdx, r9
    rdx = v7176;

    // 0x14137866c: shr rdx, 0x3c
    rdx = t125;

    // 0x141378670: mov rsi, r9
    rsi = v7176;

    // 0x141378676: shr rsi, cl
    rsi = t126;

    // 0x141378679: mov ecx, edx
    rcx = t127;

    // 0x14137867b: shr rsi, cl
    rsi = t128;

    // 0x14137867e: imul rdi, r8
    rdi = t129;

    // 0x141378682: xor rsi, r9
    rsi = t130;

    // 0x141378685: imul rsi, rax
    rsi = t131;

    // 0x141378689: xor rdi, rsi
    rdi = t132;

    // 0x141378696: mov rbx, r11
    rbx = v7111;

    // 0x141378699: xor rbx, rax
    rbx = t133;

    // 0x14137869c: imul rbx, rax
    rbx = t134;

    // 0x1413786a0: mov rdx, rbx
    rdx = v7243;

    // 0x1413786a3: shr rdx, 0x3c
    rdx = t135;

    // 0x1413786a7: mov r8, rbx
    r8 = v7243;

    // 0x1413786ad: shr r8, cl
    r8 = t136;

    // 0x1413786b0: mov ecx, edx
    rcx = t137;

    // 0x1413786b2: shr r8, cl
    r8 = t138;

    // 0x1413786bf: xor r9, rdi
    r9 = t139;

    // 0x1413786c2: xor r8, rbx
    r8 = t140;

    // 0x1413786c5: imul r8, rax
    r8 = t141;

    // 0x1413786c9: xor r8, rsi
    r8 = t142;

    // 0x1413786d6: mov rdi, r11
    rdi = v7111;

    // 0x1413786d9: xor rdi, rax
    rdi = t143;

    // 0x1413786dc: imul rdi, rax
    rdi = t144;

    // 0x1413786e0: mov rdx, rdi
    rdx = v7315;

    // 0x1413786e3: shr rdx, 0x3c
    rdx = t145;

    // 0x1413786e7: mov rbx, rdi
    rbx = v7315;

    // 0x1413786ed: shr rbx, cl
    rbx = t146;

    // 0x1413786f0: mov ecx, edx
    rcx = t147;

    // 0x1413786f2: shr rbx, cl
    rbx = t148;

    // 0x1413786ff: xor rcx, r8
    rcx = t149;

    // 0x141378702: or rcx, r9
    rcx = t150;

    // 0x141378705: xor rbx, rdi
    rbx = t151;

    // 0x141378708: imul rbx, rax
    rbx = t152;

    // 0x14137870c: xor rbx, rsi
    rbx = t153;

    // 0x141378719: xor rax, rbx
    rax = t154;

    // 0x141378720: mov r9, qword ptr [rbp - 0x38]
    r9 = v4947;

    // 0x141378727: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2809;

    // 0x141378731: mov r11, r14
    r11 = v6872;

    // 0x141378734: add rsi, r12
    rsi = v6673;

    // 0x141378741: sub rdi, rsi
    rdi = t155;

    // 0x141378752: or rax, rcx
    rax = t156;

    // 0x14137875c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5901;

    // 0x141378768: mov rax, qword ptr [rbp - 0x118]
    rax = v5918;

    // 0x14137876f: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5937;

    // 0x14137877e: setne r10b
    r10 = t157;

    // 0x141378793: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4989;

    // 0x14137879e: mov rdx, rcx
    rdx = v7516;

    // 0x1413787a5: mov r8, rcx
    r8 = v7516;

    // 0x1413787a8: mov r14, rcx
    r14 = v7516;

    // 0x1413787ce: sub r8, r12
    r8 = t158;

    // 0x1413787d1: sub r8, r11
    r8 = v7583;

    // 0x1413787d4: sub r8, r15
    r8 = v7591;

    // 0x1413787d7: sub r8, rdi
    r8 = v7599;

    // 0x1413787e4: add rax, r8
    rax = t159;

    // 0x1413787e7: add rsi, qword ptr [rbp - 0x108]
    rsi = t160;

    // 0x1413787ee: add rsi, rdi
    rsi = v7625;

    // 0x1413787fb: add rcx, rsi
    rcx = t161;

    // 0x141378802: mov r15, r10
    r15 = v7558;

    // 0x141378809: add rcx, rax
    rcx = v7643;

    // 0x141378810: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3761;

    // 0x141378817: mov rax, rcx
    rax = v7687;

    // 0x14137881a: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3683;

    // 0x141378821: sub rax, r11
    rax = t162;

    // 0x141378824: mov r10, qword ptr [rbp - 0x68]
    r10 = v6302;

    // 0x141378828: imul rax, r10
    rax = v7693;

    // 0x14137883a: imul r9, rcx
    r9 = t163;

    // 0x14137883e: lea rsi, [rax + r11]
    rsi = t164;

    // 0x141378842: sub r9, rsi
    r9 = t165;

    // 0x141378845: mov r8, qword ptr [rbp - 0x70]
    r8 = v6476;

    // 0x141378849: imul r9, r8
    r9 = t166;

    // 0x14137884d: imul rdx, r11
    rdx = t167;

    // 0x141378851: add rax, r9
    rax = t168;

    // 0x141378854: mov r14, r9
    r14 = v7727;

    // 0x141378857: sub rdx, rax
    rdx = t169;

    // 0x14137885a: mov r9, qword ptr [rbp - 0x40]
    r9 = v6855;

    // 0x141378862: add rax, rdx
    rax = v7735;

    // 0x141378865: neg rax
    rax = t170;

    // 0x141378870: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7466;

    // 0x141378877: mov rcx, rax
    rcx = v7767;

    // 0x14137887a: sub rax, r11
    rax = t171;

    // 0x14137887d: add rax, rdi
    rax = v7803;

    // 0x141378880: add r14, rsi
    r14 = t172;

    // 0x141378883: add r14, rdx
    r14 = v7819;

    // 0x141378886: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7034;

    // 0x14137888a: or rdx, qword ptr [rbp - 0x20]
    rdx = v7431;

    // 0x141378899: sub rax, rcx
    rax = v7811;

    // 0x14137889c: add r14, rcx
    r14 = v7827;

    // 0x1413788a3: add r14, rax
    r14 = v7867;

    // 0x1413788c5: mov rax, qword ptr [rbp - 0x48]
    rax = v3696;

    // 0x1413788c9: sub r12, rax
    r12 = t173;

    // 0x1413788cc: mov rcx, r8
    rcx = v7725;

    // 0x1413788cf: or rcx, r10
    rcx = t174;

    // 0x1413788d9: imul r12, rcx
    r12 = t175;

    // 0x1413788dd: add rax, r12
    rax = t176;

    // 0x1413788e4: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7483;

    // 0x1413788e8: sub rcx, rax
    rcx = t177;

    // 0x1413788f3: add r12, rcx
    r12 = v7949;

    // 0x1413788f6: neg r12
    r12 = t178;

    // 0x141378902: mov r15, qword ptr [rbp - 0x30]
    r15 = v3787;

    // 0x141378906: mov eax, r15d
    rax = t179;

    // 0x141378909: and eax, ecx
    rax = t180;

    // 0x14137890b: add eax, eax
    rax = t181;

    // 0x14137890d: lea edx, [r15 + rcx]
    rdx = t182;

    // 0x141378916: and edx, edi
    rdx = t183;

    // 0x141378918: neg eax
    rax = t184;

    // 0x14137891a: lea r10d, [r15 + rax]
    r10 = t185;

    // 0x14137891e: add r10d, 0xf276d
    r10 = t186;

    // 0x141378925: and r10d, edi
    r10 = t187;

    // 0x141378928: mov rax, r15
    rax = v8019;

    // 0x14137892b: shr rax, 0x15
    rax = t188;

    // 0x14137892f: mov r8, r15
    r8 = v8019;

    // 0x141378932: shr r8, 0x14
    r8 = t189;

    // 0x141378936: and r8d, 0x38816
    r8 = t190;

    // 0x141378941: setb dil
    rdi = t191;

    // 0x141378945: mov ebx, edi
    rbx = t192;

    // 0x14137894d: seta r13b
    r13 = t193;

    // 0x141378951: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5584;

    // 0x14137895f: mov rdi, qword ptr [rbp - 0x128]
    rdi = v5952;

    // 0x14137896a: add eax, ebx
    rax = t194;

    // 0x14137896c: mov r14d, ebx
    r14 = t192;

    // 0x141378977: lea edx, [rax + rdi]
    rdx = t195;

    // 0x14137897a: mov ebx, edx
    rbx = t195;

    // 0x14137897c: sub edx, r8d
    rdx = t196;

    // 0x14137897f: sub edx, r13d
    rdx = t197;

    // 0x141378982: mov r11d, edx
    r11 = t197;

    // 0x141378985: shl rdx, 0x15
    rdx = t198;

    // 0x141378989: or r10, rdx
    r10 = t199;

    // 0x141378991: and ebx, ecx
    rbx = t200;

    // 0x141378993: and r11d, ecx
    r11 = t201;

    // 0x141378996: mov rdx, r15
    rdx = v8019;

    // 0x141378999: shr rdx, 0x2a
    rdx = t202;

    // 0x14137899d: shr r15, 0x29
    r15 = t203;

    // 0x1413789a1: and r15d, 0x77151
    r15 = t204;

    // 0x1413789ac: setb sil
    rsi = t205;

    // 0x1413789b8: sete r9b
    r9 = t206;

    // 0x1413789bc: mov ecx, r9d
    rcx = t207;

    // 0x1413789bf: and ecx, r14d
    rcx = t208;

    // 0x1413789c2: or ecx, esi
    rcx = t209;

    // 0x1413789c6: or r8d, r13d
    r8 = t210;

    // 0x1413789c9: sete dil
    rdi = t211;

    // 0x1413789cd: mov r14d, edi
    r14 = t212;

    // 0x1413789d0: and r14d, r13d
    r14 = t213;

    // 0x1413789d9: seta r8b
    r8 = t214;

    // 0x1413789dd: add ecx, edx
    rcx = t215;

    // 0x1413789df: or r14d, r8d
    r14 = t216;

    // 0x1413789e7: add eax, ecx
    rax = t217;

    // 0x1413789e9: mov r11d, eax
    r11 = t217;

    // 0x1413789ec: sub eax, r15d
    rax = t218;

    // 0x1413789ef: sub eax, r14d
    rax = t219;

    // 0x1413789f2: mov edx, eax
    rdx = t219;

    // 0x1413789f4: shl rax, 0x2a
    rax = t220;

    // 0x141378a02: and r10, rbx
    r10 = t221;

    // 0x141378a05: or r10, rax
    r10 = t222;

    // 0x141378a0d: and r11d, eax
    r11 = t223;

    // 0x141378a10: and edx, eax
    rdx = t224;

    // 0x141378a12: mov rax, qword ptr [rbp - 0x30]
    rax = v3787;

    // 0x141378a16: shr rax, 0x3f
    rax = t225;

    // 0x141378a22: setb bl
    rbx = t226;

    // 0x141378a25: and r9b, byte ptr [rbp - 0x24]
    r9 = t227;

    // 0x141378a29: or sil, r9b
    rsi = t228;

    // 0x141378a32: sete cl
    rcx = t229;

    // 0x141378a35: and cl, sil
    rcx = t230;

    // 0x141378a38: or cl, bl
    rcx = t231;

    // 0x141378a3a: xor cl, al
    rcx = t232;

    // 0x141378a3f: seta al
    rax = t233;

    // 0x141378a42: and dil, r13b
    rdi = t234;

    // 0x141378a45: or r8b, dil
    r8 = t235;

    // 0x141378a48: add r14d, r15d
    r14 = t236;

    // 0x141378a4b: sete dl
    rdx = t237;

    // 0x141378a4e: and dl, r8b
    rdx = t238;

    // 0x141378a51: or dl, al
    rdx = t239;

    // 0x141378a53: xor dl, cl
    rdx = t240;

    // 0x141378a55: movzx eax, dl
    rax = t241;

    // 0x141378a58: shl rax, 0x3f
    rax = t242;

    // 0x141378a5c: btr r10, 0x3f
    r10 = t243;

    // 0x141378a61: or r10, rax
    r10 = t244;

    // 0x141378a6b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7982;

    // 0x141378a6f: add rcx, qword ptr [rbp - 0x48]
    rcx = v7953;

    // 0x141378a73: sub r10, rcx
    r10 = t245;

    // 0x141378a76: sub r10, r12
    r10 = v8615;

    // 0x141378a79: add rcx, r12
    rcx = v8607;

    // 0x141378a7c: mov r15, qword ptr [rbp - 0x58]
    r15 = v7558;

    // 0x141378a84: add rcx, r10
    rcx = v8631;

    // 0x141378a99: mov r10, qword ptr [rbp - 0x88]
    r10 = v3709;

    // 0x141378aa0: imul rdi, r10
    rdi = t246;

    // 0x141378aa4: mov cl, byte ptr [rbp - 4]
    rcx = t247;

    // 0x141378aa7: mov r14b, byte ptr [rbp - 1]
    r14 = t248;

    // 0x141378aab: or cl, r14b
    rcx = t249;

    // 0x141378aae: mov rax, qword ptr [rbp - 0x120]
    rax = v6449;

    // 0x141378ab5: or rax, qword ptr [rbp - 0x130]
    rax = t250;

    // 0x141378abc: setne al
    rax = t251;

    // 0x141378ac2: or al, bl
    rax = t251;

    // 0x141378ac4: and cl, al
    rcx = t252;

    // 0x141378ac6: movzx esi, cl
    rsi = t253;

    // 0x141378acd: mov r11, qword ptr [rbp - 0x18]
    r11 = v7034;

    // 0x141378ad1: or rsi, r11
    rsi = v8714;

    // 0x141378ad4: imul rsi, r10
    rsi = t254;

    // 0x141378ae2: mov rcx, rsi
    rcx = v8736;

    // 0x141378ae5: imul rcx, r8
    rcx = t255;

    // 0x141378ae9: add rcx, rdi
    rcx = t256;

    // 0x141378af0: imul rdi, r10
    rdi = t257;

    // 0x141378b02: add r9, rdi
    r9 = t258;

    // 0x141378b05: imul rsi, rdx
    rsi = t259;

    // 0x141378b13: add rdx, r9
    rdx = t260;

    // 0x141378b16: mov rdi, r10
    rdi = v8668;

    // 0x141378b19: imul rdi, r8
    rdi = t261;

    // 0x141378b1d: add rdx, rsi
    rdx = t262;

    // 0x141378b20: add rdi, rsi
    rdi = t263;

    // 0x141378b23: mov r13, qword ptr [rbp - 0x20]
    r13 = v7431;

    // 0x141378b2b: add rcx, rdx
    rcx = v8748;

    // 0x141378b2e: sub rdi, rdx
    rdi = v8807;

    // 0x141378b35: add rdi, rcx
    rdi = v8821;

    // 0x141378b3f: mov r9, qword ptr [rbp - 0x30]
    r9 = v3787;

    // 0x141378b43: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3722;

    // 0x141378b4a: sub r9, rcx
    r9 = t264;

    // 0x141378b51: add r9, rcx
    r9 = v8862;

    // 0x141378b54: mov cl, byte ptr [rbp - 2]
    rcx = t265;

    // 0x141378b57: or cl, r14b
    rcx = t266;

    // 0x141378b60: or rcx, r15
    rcx = v8895;

    // 0x141378b6d: imul rdx, rcx
    rdx = v8909;

    // 0x141378b7e: mov rdx, rcx
    rdx = v8917;

    // 0x141378b81: mov ecx, r14d
    rcx = t267;

    // 0x141378b84: or cl, bl
    rcx = t268;

    // 0x141378b86: and cl, al
    rcx = t269;

    // 0x141378b88: or r13, qword ptr [rbp - 0x40]
    r13 = v6855;

    // 0x141378b8c: movzx esi, cl
    rsi = t270;

    // 0x141378b8f: or rsi, r13
    rsi = v8953;

    // 0x141378b92: or rsi, r11
    rsi = v8955;

    // 0x141378b95: imul rsi, qword ptr [rbp - 0x80]
    rsi = t271;

    // 0x141378b9a: imul rdx, qword ptr [rbp - 0x90]
    rdx = v2805;

    // 0x141378ba6: mov r12, qword ptr [rbp - 0x60]
    r12 = v7466;

    // 0x141378bb4: mov rcx, r12
    rcx = v8988;

    // 0x141378bf1: or r14, rax
    r14 = v9069;

    // 0x141378c60: or r14, r15
    r14 = v9252;

    // 0x141378c82: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2673;

    // 0x141378c89: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7668;

    // 0x141378c91: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7879;

    // 0x141378c9d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8645;

    // 0x141378ca6: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8841;

    // 0x141378cba: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8973;

    // 0x141378cd5: btr r14, 0x3f
    r14 = v9259;

    // 0x141378cda: mov rdi, qword ptr [rbp - 0x148]
    rdi = v4696;

    // 0x141378ce1: sub rdi, rsi
    rdi = t272;

    // 0x141378ce4: add rdi, r14
    rdi = v9431;

    // 0x141378cf4: add rdi, rax
    rdi = v9439;

    // 0x141378cf7: mov r15, qword ptr [rbp - 0x58]
    r15 = v7558;

    // 0x141378cff: mov r14, qword ptr [rbp - 0xb0]
    r14 = v7900;

    // 0x141378d06: add rsi, r14
    rsi = v8969;

    // 0x141378d09: add rsi, rdi
    rsi = v9493;

    // 0x141378d26: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3079;

    // 0x141378d2d: mov r8, qword ptr [rbp - 0x158]
    r8 = v4097;

    // 0x141378d34: sub r8, rdi
    r8 = v9528;

    // 0x141378d37: mov r10, qword ptr [rbp - 0x68]
    r10 = v6302;

    // 0x141378d3b: imul r8, r10
    r8 = v9530;

    // 0x141378d3f: lea rcx, [r8 + rdi]
    rcx = v9540;

    // 0x141378d53: mov r11, qword ptr [rbp - 0x70]
    r11 = v6476;

    // 0x141378d57: imul rax, r11
    rax = t273;

    // 0x141378d69: add r8, rax
    r8 = t274;

    // 0x141378d6c: sub rdx, r8
    rdx = t275;

    // 0x141378d6f: neg r8
    r8 = t275;

    // 0x141378d80: mov rsi, r8
    rsi = v9592;

    // 0x141378d83: sub r8, rdi
    r8 = v9592;

    // 0x141378d86: add rax, rcx
    rax = t276;

    // 0x141378d89: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6855;

    // 0x141378d91: sub rsi, rdx
    rsi = v9606;

    // 0x141378d94: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3800;

    // 0x141378d9b: add r8, rcx
    r8 = t277;

    // 0x141378d9e: sub r8, rdx
    r8 = v9640;

    // 0x141378da1: add rax, rdx
    rax = v9616;

    // 0x141378da4: mov rdx, r9
    rdx = v9602;

    // 0x141378da7: add rdx, rsi
    rdx = v9630;

    // 0x141378daa: mov r9, qword ptr [rbp - 0x18]
    r9 = v7034;

    // 0x141378db2: sub rsi, rdx
    rsi = v9630;

    // 0x141378db5: sub r8, rdx
    r8 = v9648;

    // 0x141378db8: add rax, rdx
    rax = v9656;

    // 0x141378dc0: sub r8, rsi
    r8 = v9688;

    // 0x141378dc3: add rax, rsi
    rax = v9696;

    // 0x141378dc6: mov rsi, r15
    rsi = v9485;

    // 0x141378dcd: add rax, r8
    rax = v9716;

    // 0x141378dd8: mov rax, qword ptr [rbp - 0x160]
    rax = v3735;

    // 0x141378ddf: mov rdx, rcx
    rdx = v9638;

    // 0x141378de2: sub rax, rcx
    rax = t278;

    // 0x141378de5: mov r15, qword ptr [rbp - 0xc8]
    r15 = v7931;

    // 0x141378dec: or r13, r15
    r13 = v9761;

    // 0x141378def: or r13, r9
    r13 = v9763;

    // 0x141378df2: imul r13, rax
    r13 = t279;

    // 0x141378df6: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3683;

    // 0x141378dfd: sub rcx, rdx
    rcx = t280;

    // 0x141378e00: lea rax, [rdx + r13]
    rax = t281;

    // 0x141378e04: sub rcx, r13
    rcx = t282;

    // 0x141378e0b: mov r13, rsi
    r13 = v9724;

    // 0x141378e0e: add rcx, rax
    rcx = v9791;

    // 0x141378e2f: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3748;

    // 0x141378e36: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4897;

    // 0x141378e3d: sub rdi, rsi
    rdi = v9836;

    // 0x141378e40: imul rdi, r10
    rdi = v9838;

    // 0x141378e44: lea rcx, [rdi + rsi]
    rcx = v9846;

    // 0x141378e48: mov r8, rdi
    r8 = v9846;

    // 0x141378e4b: mov rdi, rsi
    rdi = v9834;

    // 0x141378e62: imul rsi, r11
    rsi = t283;

    // 0x141378e66: add rcx, rsi
    rcx = t284;

    // 0x141378e69: add rsi, r8
    rsi = t285;

    // 0x141378e6c: sub rax, rsi
    rax = t286;

    // 0x141378e73: mov r8, rbx
    r8 = v9624;

    // 0x141378e76: add rcx, rax
    rcx = v9882;

    // 0x141378e79: add rax, rsi
    rax = v9890;

    // 0x141378e7c: mov rdx, r13
    rdx = v9805;

    // 0x141378e7f: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v7837;

    // 0x141378e86: or rdx, rsi
    rdx = v9930;

    // 0x141378e89: neg rax
    rax = t287;

    // 0x141378e90: add rax, rcx
    rax = v9912;

    // 0x141378e9b: mov rax, qword ptr [rbp - 0xe0]
    rax = v3761;

    // 0x141378ea2: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v8587;

    // 0x141378ea9: sub rcx, rax
    rcx = t288;

    // 0x141378eb0: add rcx, rax
    rcx = v9970;

    // 0x141378ebb: mov rdx, rsi
    rdx = v9930;

    // 0x141378ebe: or rdx, qword ptr [rbp - 0x48]
    rdx = v8714;

    // 0x141378ed0: mov rdi, qword ptr [rbp - 0x170]
    rdi = v3774;

    // 0x141378ed7: imul rcx, rdi
    rcx = t289;

    // 0x141378edb: imul rdx, rdi
    rdx = t290;

    // 0x141378edf: mov rbx, rdx
    rbx = v10024;

    // 0x141378ef0: imul rsi, rbx
    rsi = t291;

    // 0x141378ef4: add rsi, rcx
    rsi = t292;

    // 0x141378f05: imul rdi, rdx
    rdi = t293;

    // 0x141378f09: add rdi, rcx
    rdi = t294;

    // 0x141378f0c: imul rbx, rax
    rbx = t295;

    // 0x141378f1a: add rax, rdi
    rax = t296;

    // 0x141378f1d: add rax, rbx
    rax = t297;

    // 0x141378f24: add rax, rsi
    rax = v10038;

    // 0x141378f2f: mov rbx, r14
    rbx = v9491;

    // 0x141378f32: mov r14, qword ptr [rbp - 0x30]
    r14 = v3787;

    // 0x141378f36: sub rbx, r14
    rbx = t298;

    // 0x141378f39: imul rbx, r15
    rbx = t299;

    // 0x141378f47: mov rax, qword ptr [rbp - 0x140]
    rax = v6552;

    // 0x141378f4e: sub rcx, rax
    rcx = t300;

    // 0x141378f55: add rcx, rax
    rcx = v10130;

    // 0x141378f58: mov rax, qword ptr [rbp - 0x138]
    rax = v7063;

    // 0x141378f5f: sub rax, rcx
    rax = t301;

    // 0x141378f6c: add rdx, rax
    rdx = t302;

    // 0x141378f79: imul rax, r10
    rax = v10172;

    // 0x141378f87: imul r10, rsi
    r10 = v10178;

    // 0x141378f98: or r11, r8
    r11 = v9564;

    // 0x141378f9b: imul r11, rsi
    r11 = t303;

    // 0x141378f9f: mov rdi, r9
    rdi = v9674;

    // 0x141378fa6: sub r10, r11
    r10 = t304;

    // 0x141378fb3: add rsi, r10
    rsi = t305;

    // 0x141378fba: or rdi, r8
    rdi = v9910;

    // 0x141378fc7: imul r8, r14
    r8 = t306;

    // 0x141378fcb: sub r8, rbx
    r8 = t307;

    // 0x141378fd2: add r8, rbx
    r8 = v10124;

    // 0x141378fd5: lea rdi, [r8 + r14]
    rdi = t308;

    // 0x141378fd9: neg r8
    r8 = t309;

    // 0x141378fdc: mov r9, r8
    r9 = v10268;

    // 0x141378fdf: sub r8, r14
    r8 = t310;

    // 0x141378fe2: add r8, qword ptr [rbp - 0x78]
    r8 = v10278;

    // 0x141378fe6: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7431;

    // 0x141378fee: add rdi, r9
    rdi = v10266;

    // 0x141378ff1: sub r8, r9
    r8 = v10286;

    // 0x141378ff8: add r8, rdi
    r8 = v10300;

    // 0x141379003: add rdx, rcx
    rdx = v10144;

    // 0x141379010: sub rcx, rdx
    rcx = t311;

    // 0x141379013: add rdx, qword ptr [rbp - 0x108]
    rdx = t312;

    // 0x141379024: add rdi, rdx
    rdi = t313;

    // 0x14137902b: add rdi, rcx
    rdi = v10367;

    // 0x141379036: sub r10, rsi
    r10 = v10211;

    // 0x141379043: add rcx, r10
    rcx = t314;

    // 0x14137904a: sub r10, rcx
    r10 = v10398;

    // 0x141379057: add rdx, r10
    rdx = t315;

    // 0x141379065: add rax, r11
    rax = t316;

    // 0x141379068: add rax, rsi
    rax = v10450;

    // 0x14137906b: add rax, rcx
    rax = v10458;

    // 0x14137906e: add rax, rdx
    rax = v10466;

    // 0x14137907b: add rcx, rax
    rcx = t317;

    // 0x14137907e: add rcx, qword ptr [rbp - 0x38]
    rcx = t318;

    // 0x141379089: pop rbp
    rbp = v2057;

    // 0x14042b453: mov rsp, r12
    rsp = v9321;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9336;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9349;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9362;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8876;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9501;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9730;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9807;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9951;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9986;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10093;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10320;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042b463: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t319;
    *(uint8_t*)0x7fff001fee4e = t320;
    *(uint8_t*)0x7fff001fee4d = t321;
    *(uint8_t*)0x7fff001fee4c = t322;
    *(uint8_t*)0x7fff001fee4b = t323;
    *(uint8_t*)0x7fff001fee4a = t324;
    *(uint8_t*)0x7fff001fee49 = t325;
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
    *(uint8_t*)0x7fff001fee77 = t326;
    *(uint8_t*)0x7fff001fee76 = t327;
    *(uint8_t*)0x7fff001fee75 = t328;
    *(uint8_t*)0x7fff001fee74 = t329;
    *(uint8_t*)0x7fff001fee73 = t330;
    *(uint8_t*)0x7fff001fee72 = t331;
    *(uint8_t*)0x7fff001fee71 = t332;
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
    *(uint8_t*)0x7fff001fee97 = t333;
    *(uint8_t*)0x7fff001fee96 = t334;
    *(uint8_t*)0x7fff001fee95 = t335;
    *(uint8_t*)0x7fff001fee94 = t336;
    *(uint8_t*)0x7fff001fee93 = t337;
    *(uint8_t*)0x7fff001fee92 = t338;
    *(uint8_t*)0x7fff001fee91 = t339;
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
    *(uint8_t*)0x7fff001feecf = t340;
    *(uint8_t*)0x7fff001feece = t341;
    *(uint8_t*)0x7fff001feecd = t342;
    *(uint8_t*)0x7fff001feecc = t343;
    *(uint8_t*)0x7fff001feecb = t344;
    *(uint8_t*)0x7fff001feeca = t345;
    *(uint8_t*)0x7fff001feec9 = t346;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t347;
    *(uint8_t*)0x7fff001fee26 = t348;
    *(uint8_t*)0x7fff001fee25 = t349;
    *(uint8_t*)0x7fff001fee24 = t350;
    *(uint8_t*)0x7fff001fee23 = t351;
    *(uint8_t*)0x7fff001fee22 = t352;
    *(uint8_t*)0x7fff001fee21 = t353;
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
    *(uint8_t*)0x7fff001fef2f = t354;
    *(uint8_t*)0x7fff001fef2e = t355;
    *(uint8_t*)0x7fff001fef2d = t356;
    *(uint8_t*)0x7fff001fef2c = t357;
    *(uint8_t*)0x7fff001fef2b = t358;
    *(uint8_t*)0x7fff001fef2a = t359;
    *(uint8_t*)0x7fff001fef29 = t360;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t361;
    *(uint8_t*)0x7fff001fef3e = t362;
    *(uint8_t*)0x7fff001fef3d = t363;
    *(uint8_t*)0x7fff001fef3c = t364;
    *(uint8_t*)0x7fff001fef3b = t365;
    *(uint8_t*)0x7fff001fef3a = t366;
    *(uint8_t*)0x7fff001fef39 = t367;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t368;
    *(uint8_t*)0x7fff001fef46 = t369;
    *(uint8_t*)0x7fff001fef45 = t370;
    *(uint8_t*)0x7fff001fef44 = t371;
    *(uint8_t*)0x7fff001fef43 = t372;
    *(uint8_t*)0x7fff001fef42 = t373;
    *(uint8_t*)0x7fff001fef41 = t374;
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
    *(uint8_t*)0x7fff001fef67 = t375;
    *(uint8_t*)0x7fff001fef66 = t376;
    *(uint8_t*)0x7fff001fef65 = t377;
    *(uint8_t*)0x7fff001fef64 = t378;
    *(uint8_t*)0x7fff001fef63 = t379;
    *(uint8_t*)0x7fff001fef62 = t380;
    *(uint8_t*)0x7fff001fef61 = t381;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t382;
    *(uint8_t*)0x7fff001fef96 = t383;
    *(uint8_t*)0x7fff001fef95 = t384;
    *(uint8_t*)0x7fff001fef94 = t385;
    *(uint8_t*)0x7fff001fef93 = t386;
    *(uint8_t*)0x7fff001fef92 = t387;
    *(uint8_t*)0x7fff001fef91 = t388;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t389;
    *(uint8_t*)0x7fff001fef9e = t390;
    *(uint8_t*)0x7fff001fef9d = t391;
    *(uint8_t*)0x7fff001fef9c = t392;
    *(uint8_t*)0x7fff001fef9b = t393;
    *(uint8_t*)0x7fff001fef9a = t394;
    *(uint8_t*)0x7fff001fef99 = t395;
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
    *(uint8_t*)0x7fff001fefb7 = t396;
    *(uint8_t*)0x7fff001fefb6 = t397;
    *(uint8_t*)0x7fff001fefb5 = t398;
    *(uint8_t*)0x7fff001fefb4 = t399;
    *(uint8_t*)0x7fff001fefb3 = t400;
    *(uint8_t*)0x7fff001fefb2 = t401;
    *(uint8_t*)0x7fff001fefb1 = t402;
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

    // 0x1403c4cac: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400b741d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400b742b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400b7440: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x7c;
    *(uint8_t*)0x7fff001fefe6 = 0xb5;
    *(uint8_t*)0x7fff001fefe5 = 0xbf;
    *(uint8_t*)0x7fff001fefe4 = 0xf7;
    *(uint8_t*)0x7fff001fefe3 = 0xcf;
    *(uint8_t*)0x7fff001fefe2 = 0x85;
    *(uint8_t*)0x7fff001fefe1 = 0xfa;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1413777db: push rbp
    *(uint8_t*)0x7fff001fee37 = t375;
    *(uint8_t*)0x7fff001fee36 = t376;
    *(uint8_t*)0x7fff001fee35 = t377;
    *(uint8_t*)0x7fff001fee34 = t378;
    *(uint8_t*)0x7fff001fee33 = t379;
    *(uint8_t*)0x7fff001fee32 = t380;
    *(uint8_t*)0x7fff001fee31 = t381;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141377815: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf3154884ca1994a5;

    // 0x141377818: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x141377828: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf3154884ca1994a6;

    // 0x14137782f: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2851;

    // 0x14137783f: cmp r10, rax
    *(bytes<0>*)<sym> = 0x79a3e8b5f69af68;

    // 0x141377846: mov dword ptr [rbp - 0x40], edi
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x141377853: cmp r10, rax
    *(bytes<0>*)<sym> = 0x79a3e8b5f69af67;

    // 0x141377856: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x7c;
    *(uint8_t*)0x7fff001fede6 = 0xb5;
    *(uint8_t*)0x7fff001fede5 = 0xbf;
    *(uint8_t*)0x7fff001fede4 = 0xf7;
    *(uint8_t*)0x7fff001fede3 = 0xcf;
    *(uint8_t*)0x7fff001fede2 = 0x85;
    *(uint8_t*)0x7fff001fede1 = 0xfa;
    *(uint64_t*)0x7fff001fede0 = v2809;

    // 0x14137785d: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141377873: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2807;

    // 0x141377891: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2924;

    // 0x14137789b: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2992;

    // 0x1413778ac: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x1413778e9: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3079;

    // 0x14137791a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3145;

    // 0x141377921: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x14137796e: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141377977: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413779b1: cmp qword ptr [rbp - 0x30], r12
    *(bytes<0>*)<sym> = v3145;

    // 0x1413779b9: cmp r13, r12
    *(bytes<0>*)<sym> = v3198;

    // 0x141377a0e: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141377a15: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141377a22: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141377a27: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141377a63: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xdb;
    *(uint8_t*)0x7fff001fed2e = 0x58;
    *(uint8_t*)0x7fff001fed2d = 0xab;
    *(uint8_t*)0x7fff001fed2c = 0x33;
    *(uint8_t*)0x7fff001fed2b = 0x38;
    *(uint8_t*)0x7fff001fed2a = 0x97;
    *(uint8_t*)0x7fff001fed29 = 0xac;
    *(uint64_t*)0x7fff001fed28 = v3670;

    // 0x141377a6e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t403;
    *(uint8_t*)0x7fff001fed66 = t404;
    *(uint8_t*)0x7fff001fed65 = t405;
    *(uint8_t*)0x7fff001fed64 = t406;
    *(uint8_t*)0x7fff001fed63 = t407;
    *(uint8_t*)0x7fff001fed62 = t408;
    *(uint8_t*)0x7fff001fed61 = t409;
    *(uint64_t*)0x7fff001fed60 = v3683;

    // 0x141377a79: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t410;
    *(uint8_t*)0x7fff001fedee = t411;
    *(uint8_t*)0x7fff001feded = t412;
    *(uint8_t*)0x7fff001fedec = t413;
    *(uint8_t*)0x7fff001fedeb = t414;
    *(uint8_t*)0x7fff001fedea = t415;
    *(uint8_t*)0x7fff001fede9 = t416;
    *(uint64_t*)0x7fff001fede8 = v3696;

    // 0x141377a81: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t417;
    *(uint8_t*)0x7fff001fedae = t418;
    *(uint8_t*)0x7fff001fedad = t419;
    *(uint8_t*)0x7fff001fedac = t420;
    *(uint8_t*)0x7fff001fedab = t421;
    *(uint8_t*)0x7fff001fedaa = t422;
    *(uint8_t*)0x7fff001feda9 = t423;
    *(uint64_t*)0x7fff001feda8 = v3709;

    // 0x141377a8f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t424;
    *(uint8_t*)0x7fff001fed5e = t425;
    *(uint8_t*)0x7fff001fed5d = t426;
    *(uint8_t*)0x7fff001fed5c = t427;
    *(uint8_t*)0x7fff001fed5b = t428;
    *(uint8_t*)0x7fff001fed5a = t429;
    *(uint8_t*)0x7fff001fed59 = t430;
    *(uint64_t*)0x7fff001fed58 = v3722;

    // 0x141377a9d: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t431;
    *(uint8_t*)0x7fff001fecd6 = t432;
    *(uint8_t*)0x7fff001fecd5 = t433;
    *(uint8_t*)0x7fff001fecd4 = t434;
    *(uint8_t*)0x7fff001fecd3 = t435;
    *(uint8_t*)0x7fff001fecd2 = t436;
    *(uint8_t*)0x7fff001fecd1 = t437;
    *(uint64_t*)0x7fff001fecd0 = v3735;

    // 0x141377aab: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3748;

    // 0x141377ab9: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t438;
    *(uint8_t*)0x7fff001fed56 = t439;
    *(uint8_t*)0x7fff001fed55 = t440;
    *(uint8_t*)0x7fff001fed54 = t441;
    *(uint8_t*)0x7fff001fed53 = t442;
    *(uint8_t*)0x7fff001fed52 = t443;
    *(uint8_t*)0x7fff001fed51 = t444;
    *(uint64_t*)0x7fff001fed50 = v3761;

    // 0x141377ac7: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t445;
    *(uint8_t*)0x7fff001fecc6 = t446;
    *(uint8_t*)0x7fff001fecc5 = t447;
    *(uint8_t*)0x7fff001fecc4 = t448;
    *(uint8_t*)0x7fff001fecc3 = t449;
    *(uint8_t*)0x7fff001fecc2 = t450;
    *(uint8_t*)0x7fff001fecc1 = t451;
    *(uint64_t*)0x7fff001fecc0 = v3774;

    // 0x141377ad5: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t452;
    *(uint8_t*)0x7fff001fee06 = t453;
    *(uint8_t*)0x7fff001fee05 = t454;
    *(uint8_t*)0x7fff001fee04 = t455;
    *(uint8_t*)0x7fff001fee03 = t456;
    *(uint8_t*)0x7fff001fee02 = t457;
    *(uint8_t*)0x7fff001fee01 = t458;
    *(uint64_t*)0x7fff001fee00 = v3787;

    // 0x141377ae0: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x5b;
    *(uint8_t*)0x7fff001fed3e = 0x70;
    *(uint8_t*)0x7fff001fed3d = 0x6e;
    *(uint8_t*)0x7fff001fed3c = 0x26;
    *(uint8_t*)0x7fff001fed3b = 0x65;
    *(uint8_t*)0x7fff001fed3a = 0x1e;
    *(uint8_t*)0x7fff001fed39 = 0x52;
    *(uint64_t*)0x7fff001fed38 = v3800;

    // 0x141377aee: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t459;
    *(uint8_t*)0x7fff001fedb6 = t460;
    *(uint8_t*)0x7fff001fedb5 = t461;
    *(uint8_t*)0x7fff001fedb4 = t462;
    *(uint8_t*)0x7fff001fedb3 = t463;
    *(uint8_t*)0x7fff001fedb2 = t464;
    *(uint8_t*)0x7fff001fedb1 = t465;
    *(uint64_t*)0x7fff001fedb0 = v3813;

    // 0x141377b0e: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001ff057 = 0xe0;
    *(uint8_t*)0x7fff001ff056 = 0xf0;
    *(uint8_t*)0x7fff001ff055 = 0x90;
    *(uint8_t*)0x7fff001ff054 = 0xef;
    *(uint8_t*)0x7fff001ff053 = 0xbc;
    *(uint8_t*)0x7fff001ff052 = 0xf8;
    *(uint8_t*)0x7fff001ff051 = 0x71;
    *(uint64_t*)0x7fff001ff050 = v3661;

    // 0x141377b72: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x7f;
    *(uint8_t*)0x7fff001ff044 = 0xff;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x1f;
    *(uint8_t*)0x7fff001ff041 = 0xf0;
    *(uint64_t*)0x7fff001ff040 = v3919;

    // 0x141377bc7: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x7f;
    *(uint8_t*)0x7fff001ff034 = 0xff;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x1f;
    *(uint8_t*)0x7fff001ff031 = 0xf0;
    *(uint64_t*)0x7fff001ff030 = v4008;

    // 0x141377c12: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xf0;
    *(uint64_t*)0x7fff001fecd8 = v4097;

    // 0x141377c23: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v4097;

    // 0x141377c6a: mov dword ptr [rdi + rcx], edx
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint8_t*)0x7fff001ff048 = 0x6;
    *(uint32_t*)0x7fff001ff048 = 0x6;

    // 0x141377c97: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v4245;

    // 0x141377cc5: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v4305;

    // 0x141377cf0: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4363;

    // 0x141377df6: mov qword ptr [rbp - 0xc8], r15
    *(uint64_t*)0x7fff001fed68 = v4676;

    // 0x141377e0a: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4696;

    // 0x141377e11: add qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t459;
    *(uint8_t*)0x7fff001fedb6 = t460;
    *(uint8_t*)0x7fff001fedb5 = t461;
    *(uint8_t*)0x7fff001fedb4 = t462;
    *(uint8_t*)0x7fff001fedb3 = t463;
    *(uint8_t*)0x7fff001fedb2 = t464;
    *(uint8_t*)0x7fff001fedb1 = t465;
    *(uint64_t*)0x7fff001fedb0 = v3813;

    // 0x141377e38: mov dword ptr [rbp - 0x70], edi
    *(uint32_t*)0x7fff001fedc0 = 0x170002;

    // 0x141377e7e: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141377e93: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xa;
    *(uint8_t*)0x7fff001fece6 = 0xb6;
    *(uint8_t*)0x7fff001fece5 = 0x97;
    *(uint8_t*)0x7fff001fece4 = 0x6d;
    *(uint8_t*)0x7fff001fece3 = 0xd;
    *(uint8_t*)0x7fff001fece2 = 0x61;
    *(uint8_t*)0x7fff001fece1 = 0x1b;
    *(uint64_t*)0x7fff001fece0 = v4876;

    // 0x141377ea7: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xe0;
    *(uint8_t*)0x7fff001fed4e = 0xf0;
    *(uint8_t*)0x7fff001fed4d = 0x90;
    *(uint8_t*)0x7fff001fed4c = 0xef;
    *(uint8_t*)0x7fff001fed4b = 0xbc;
    *(uint8_t*)0x7fff001fed4a = 0xf8;
    *(uint8_t*)0x7fff001fed49 = 0x71;
    *(uint64_t*)0x7fff001fed48 = v4897;

    // 0x141377eb8: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa2e58e23d7e136a3;

    // 0x141377ebb: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141377ecb: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa2e58e23d7e136a4;

    // 0x141377ed1: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4947;

    // 0x141377f3b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5052;

    // 0x141377f90: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5a988dcbbc7bc32b;

    // 0x141377fa4: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4989;

    // 0x141377fd6: mov dword ptr [rcx + rdx], r12d
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x4;
    *(uint32_t*)0x7fff001ff038 = 0x4;

    // 0x141377fe1: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v5078;

    // 0x141377ff5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc15ac7a9ef0bc67e;

    // 0x141378006: mov dword ptr [rbp - 0xb0], eax
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x141378048: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc53a6f92b8221ca6;

    // 0x141378050: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1413780df: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5518;

    // 0x141378112: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v5584;

    // 0x14137814c: mov ecx, esi
    *(bytes<0>*)<sym> = t466;

    // 0x141378177: mov ecx, esi
    *(bytes<0>*)<sym> = t467;

    // 0x1413781b0: mov ecx, esi
    *(bytes<0>*)<sym> = t468;

    // 0x1413781ef: mov ecx, esi
    *(bytes<0>*)<sym> = t469;

    // 0x141378224: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5901;

    // 0x141378232: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xed;
    *(uint64_t*)0x7fff001fed18 = v5918;

    // 0x14137823d: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5937;

    // 0x141378248: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5952;

    // 0x14137827c: mov ecx, esi
    *(bytes<0>*)<sym> = t470;

    // 0x141378298: cmp r12, rax
    *(bytes<0>*)<sym> = t471;

    // 0x14137829f: and r10d, r15d
    *(bytes<0>*)<sym> = t472;

    // 0x1413782d4: mov ecx, esi
    *(bytes<0>*)<sym> = t473;

    // 0x141378302: mov ecx, esi
    *(bytes<0>*)<sym> = t474;

    // 0x141378338: mov ecx, esi
    *(bytes<0>*)<sym> = t475;

    // 0x141378369: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xdc;

    // 0x141378376: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6302;

    // 0x141378395: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t476;
    *(uint8_t*)0x7fff001fed06 = t477;
    *(uint8_t*)0x7fff001fed05 = t478;
    *(uint8_t*)0x7fff001fed04 = t479;
    *(uint8_t*)0x7fff001fed03 = t480;
    *(uint8_t*)0x7fff001fed02 = t481;
    *(uint8_t*)0x7fff001fed01 = t482;
    *(uint64_t*)0x7fff001fed00 = v6342;

    // 0x1413783c2: mov ecx, esi
    *(bytes<0>*)<sym> = t483;

    // 0x1413783d9: mov dword ptr [rcx + rsi], r13d
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x17;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x2;
    *(uint32_t*)0x7fff001ff028 = 0x170002;

    // 0x1413783f9: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t484;
    *(uint8_t*)0x7fff001fed16 = t485;
    *(uint8_t*)0x7fff001fed15 = t486;
    *(uint8_t*)0x7fff001fed14 = t487;
    *(uint8_t*)0x7fff001fed13 = t488;
    *(uint8_t*)0x7fff001fed12 = t489;
    *(uint8_t*)0x7fff001fed11 = t490;
    *(uint64_t*)0x7fff001fed10 = v6449;

    // 0x141378408: movzx eax, dl
    *(bytes<0>*)<sym> = t491;
    *(bytes<0>*)<sym> = t492;

    // 0x14137840b: and ecx, eax
    *(bytes<0>*)<sym> = t493;

    // 0x141378410: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t494;
    *(uint8_t*)0x7fff001fedc6 = t495;
    *(uint8_t*)0x7fff001fedc5 = t496;
    *(uint8_t*)0x7fff001fedc4 = t497;
    *(uint8_t*)0x7fff001fedc3 = t498;
    *(uint8_t*)0x7fff001fedc2 = t499;
    *(uint8_t*)0x7fff001fedc1 = t500;
    *(uint64_t*)0x7fff001fedc0 = v6476;

    // 0x141378437: mov ecx, esi
    *(bytes<0>*)<sym> = t501;

    // 0x141378446: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = t502;
    *(uint8_t*)0x7fff001fecf6 = t503;
    *(uint8_t*)0x7fff001fecf5 = t504;
    *(uint8_t*)0x7fff001fecf4 = t505;
    *(uint8_t*)0x7fff001fecf3 = t506;
    *(uint8_t*)0x7fff001fecf2 = t507;
    *(uint8_t*)0x7fff001fecf1 = t508;
    *(uint64_t*)0x7fff001fecf0 = v6552;

    // 0x141378554: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6855;

    // 0x1413785a2: mov qword ptr [rcx + r13], rsi
    *(uint8_t*)0x7fff001ff00f = 0xe0;
    *(uint8_t*)0x7fff001ff00e = 0xf0;
    *(uint8_t*)0x7fff001ff00d = 0x90;
    *(uint8_t*)0x7fff001ff00c = 0xef;
    *(uint8_t*)0x7fff001ff00b = 0xbc;
    *(uint8_t*)0x7fff001ff00a = 0xf8;
    *(uint8_t*)0x7fff001ff009 = 0x71;
    *(uint64_t*)0x7fff001ff008 = v6929;

    // 0x1413785bf: cmp r10, rax
    *(bytes<0>*)<sym> = 0x60ddcdcf5885eee0;

    // 0x1413785f3: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7034;

    // 0x141378601: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x6e;
    *(uint8_t*)0x7fff001fecfe = 0x61;
    *(uint8_t*)0x7fff001fecfd = 0x73;
    *(uint8_t*)0x7fff001fecfc = 0x3d;
    *(uint8_t*)0x7fff001fecfb = 0xb;
    *(uint8_t*)0x7fff001fecfa = 0xd3;
    *(uint8_t*)0x7fff001fecf9 = 0x5;
    *(uint64_t*)0x7fff001fecf8 = v7063;

    // 0x14137864d: mov ecx, edx
    *(bytes<0>*)<sym> = t509;

    // 0x141378679: mov ecx, edx
    *(bytes<0>*)<sym> = t510;

    // 0x1413786b0: mov ecx, edx
    *(bytes<0>*)<sym> = t511;

    // 0x1413786f0: mov ecx, edx
    *(bytes<0>*)<sym> = t512;

    // 0x141378747: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7431;

    // 0x141378764: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7466;

    // 0x14137877a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7483;

    // 0x141378805: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7558;

    // 0x14137880c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t513;
    *(uint8_t*)0x7fff001fedfe = t514;
    *(uint8_t*)0x7fff001fedfd = t515;
    *(uint8_t*)0x7fff001fedfc = t516;
    *(uint8_t*)0x7fff001fedfb = t517;
    *(uint8_t*)0x7fff001fedfa = t518;
    *(uint8_t*)0x7fff001fedf9 = t519;
    *(uint64_t*)0x7fff001fedf8 = v7668;

    // 0x141378892: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7837;

    // 0x1413788a6: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t520;
    *(uint8_t*)0x7fff001fed8e = t521;
    *(uint8_t*)0x7fff001fed8d = t522;
    *(uint8_t*)0x7fff001fed8c = t523;
    *(uint8_t*)0x7fff001fed8b = t524;
    *(uint8_t*)0x7fff001fed8a = t525;
    *(uint8_t*)0x7fff001fed89 = t526;
    *(uint64_t*)0x7fff001fed88 = v7879;

    // 0x1413788be: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7900;

    // 0x1413788d2: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t527;
    *(uint8_t*)0x7fff001fed6e = t528;
    *(uint8_t*)0x7fff001fed6d = t529;
    *(uint8_t*)0x7fff001fed6c = t530;
    *(uint8_t*)0x7fff001fed6b = t531;
    *(uint8_t*)0x7fff001fed6a = t532;
    *(uint8_t*)0x7fff001fed69 = t533;
    *(uint64_t*)0x7fff001fed68 = v7931;

    // 0x1413788e0: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t534;
    *(uint8_t*)0x7fff001fedee = t535;
    *(uint8_t*)0x7fff001feded = t536;
    *(uint8_t*)0x7fff001fedec = t537;
    *(uint8_t*)0x7fff001fedeb = t538;
    *(uint8_t*)0x7fff001fedea = t539;
    *(uint8_t*)0x7fff001fede9 = t540;
    *(uint64_t*)0x7fff001fede8 = v7953;

    // 0x1413788ef: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7982;

    // 0x141378906: mov eax, r15d
    *(bytes<0>*)<sym> = t541;

    // 0x141378909: and eax, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x14137890b: add eax, eax
    *(bytes<0>*)<sym> = t543;

    // 0x14137890d: lea edx, [r15 + rcx]
    *(bytes<0>*)<sym> = t544;

    // 0x141378916: and edx, edi
    *(bytes<0>*)<sym> = t545;

    // 0x141378918: neg eax
    *(bytes<0>*)<sym> = t546;

    // 0x14137891a: lea r10d, [r15 + rax]
    *(bytes<0>*)<sym> = t547;

    // 0x14137891e: add r10d, 0xf276d
    *(bytes<0>*)<sym> = t548;

    // 0x141378925: and r10d, edi
    *(bytes<0>*)<sym> = t549;

    // 0x141378936: and r8d, 0x38816
    *(bytes<0>*)<sym> = t550;

    // 0x14137893f: cmp edx, ecx
    *(bytes<0>*)<sym> = t551;

    // 0x141378945: mov ebx, edi
    *(bytes<0>*)<sym> = t552;

    // 0x14137894a: cmp r10d, edx
    *(bytes<0>*)<sym> = t553;

    // 0x141378966: mov qword ptr [rdi + rdx], rcx
    *(uint8_t*)0x7fff001fed97 = 0xa1;
    *(uint8_t*)0x7fff001fed96 = 0x32;
    *(uint8_t*)0x7fff001fed95 = 0x8;
    *(uint8_t*)0x7fff001fed94 = 0x71;
    *(uint8_t*)0x7fff001fed93 = 0x86;
    *(uint8_t*)0x7fff001fed92 = 0x9d;
    *(uint8_t*)0x7fff001fed91 = 0x4a;
    *(uint64_t*)0x7fff001fed90 = v8146;

    // 0x14137896a: add eax, ebx
    *(bytes<0>*)<sym> = t554;

    // 0x14137896f: mov dword ptr [rbp - 0x24], ebx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = t555;
    *(uint32_t*)0x7fff001fee0c = v8126;

    // 0x141378977: lea edx, [rax + rdi]
    *(bytes<0>*)<sym> = t556;

    // 0x14137897c: sub edx, r8d
    *(bytes<0>*)<sym> = t557;

    // 0x14137897f: sub edx, r13d
    *(bytes<0>*)<sym> = t558;

    // 0x141378991: and ebx, ecx
    *(bytes<0>*)<sym> = t559;

    // 0x141378993: and r11d, ecx
    *(bytes<0>*)<sym> = t560;

    // 0x1413789a1: and r15d, 0x77151
    *(bytes<0>*)<sym> = t561;

    // 0x1413789aa: cmp ebx, edi
    *(bytes<0>*)<sym> = t562;

    // 0x1413789b3: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t563;

    // 0x1413789bc: mov ecx, r9d
    *(bytes<0>*)<sym> = t564;

    // 0x1413789bf: and ecx, r14d
    *(bytes<0>*)<sym> = t565;

    // 0x1413789c2: or ecx, esi
    *(bytes<0>*)<sym> = t566;

    // 0x1413789c6: or r8d, r13d
    *(bytes<0>*)<sym> = t567;

    // 0x1413789cd: mov r14d, edi
    *(bytes<0>*)<sym> = t568;

    // 0x1413789d0: and r14d, r13d
    *(bytes<0>*)<sym> = t569;

    // 0x1413789d6: cmp r11d, ebx
    *(bytes<0>*)<sym> = t570;

    // 0x1413789dd: add ecx, edx
    *(bytes<0>*)<sym> = t571;

    // 0x1413789df: or r14d, r8d
    *(bytes<0>*)<sym> = t572;

    // 0x1413789e7: add eax, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x1413789ec: sub eax, r15d
    *(bytes<0>*)<sym> = t574;

    // 0x1413789ef: sub eax, r14d
    *(bytes<0>*)<sym> = t575;

    // 0x141378a0d: and r11d, eax
    *(bytes<0>*)<sym> = t576;

    // 0x141378a10: and edx, eax
    *(bytes<0>*)<sym> = t577;

    // 0x141378a1f: cmp r11d, ebx
    *(bytes<0>*)<sym> = t578;

    // 0x141378a2c: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t579;

    // 0x141378a3c: cmp edx, r11d
    *(bytes<0>*)<sym> = t580;

    // 0x141378a48: add r14d, r15d
    *(bytes<0>*)<sym> = t581;

    // 0x141378a55: movzx eax, dl
    *(bytes<0>*)<sym> = t582;
    *(bytes<0>*)<sym> = t583;

    // 0x141378a64: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t584;
    *(uint8_t*)0x7fff001fed76 = t585;
    *(uint8_t*)0x7fff001fed75 = t586;
    *(uint8_t*)0x7fff001fed74 = t587;
    *(uint8_t*)0x7fff001fed73 = t588;
    *(uint8_t*)0x7fff001fed72 = t589;
    *(uint8_t*)0x7fff001fed71 = t590;
    *(uint64_t*)0x7fff001fed70 = v8587;

    // 0x141378a87: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t591;
    *(uint8_t*)0x7fff001fee26 = t592;
    *(uint8_t*)0x7fff001fee25 = t593;
    *(uint8_t*)0x7fff001fee24 = t594;
    *(uint8_t*)0x7fff001fee23 = t595;
    *(uint8_t*)0x7fff001fee22 = t596;
    *(uint8_t*)0x7fff001fee21 = t597;
    *(uint64_t*)0x7fff001fee20 = v8645;

    // 0x141378ac6: movzx esi, cl
    *(bytes<0>*)<sym> = t598;
    *(bytes<0>*)<sym> = t599;

    // 0x141378ac9: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t600;
    *(uint8_t*)0x7fff001fedee = t601;
    *(uint8_t*)0x7fff001feded = t602;
    *(uint8_t*)0x7fff001fedec = t603;
    *(uint8_t*)0x7fff001fedeb = t604;
    *(uint8_t*)0x7fff001fedea = t605;
    *(uint8_t*)0x7fff001fede9 = t606;
    *(uint64_t*)0x7fff001fede8 = v8714;

    // 0x141378b38: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t607;
    *(uint8_t*)0x7fff001fedae = t608;
    *(uint8_t*)0x7fff001fedad = t609;
    *(uint8_t*)0x7fff001fedac = t610;
    *(uint8_t*)0x7fff001fedab = t611;
    *(uint8_t*)0x7fff001fedaa = t612;
    *(uint8_t*)0x7fff001feda9 = t613;
    *(uint64_t*)0x7fff001feda8 = v8841;

    // 0x141378b81: mov ecx, r14d
    *(bytes<0>*)<sym> = t614;

    // 0x141378b8c: movzx esi, cl
    *(bytes<0>*)<sym> = t615;
    *(bytes<0>*)<sym> = t616;

    // 0x141378ba2: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v8973;

    // 0x141378bc5: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141378bd2: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x141378c0d: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141378c15: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141378c28: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x141378c63: cmp r11d, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x141378c70: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141378c7f: cmp edi, r11d
    *(bytes<0>*)<sym> = 0xffffffc1;

    // 0x141378c8d: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t617;
    *(uint8_t*)0x7fff001fee46 = t618;
    *(uint8_t*)0x7fff001fee45 = t619;
    *(uint8_t*)0x7fff001fee44 = t620;
    *(uint8_t*)0x7fff001fee43 = t621;
    *(uint8_t*)0x7fff001fee42 = t622;
    *(uint8_t*)0x7fff001fee41 = t623;
    *(uint64_t*)0x7fff001fee40 = v9323;

    // 0x141378c98: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t624;
    *(uint8_t*)0x7fff001fee4e = t625;
    *(uint8_t*)0x7fff001fee4d = t626;
    *(uint8_t*)0x7fff001fee4c = t627;
    *(uint8_t*)0x7fff001fee4b = t628;
    *(uint8_t*)0x7fff001fee4a = t629;
    *(uint8_t*)0x7fff001fee49 = t630;
    *(uint64_t*)0x7fff001fee48 = v9336;

    // 0x141378ca1: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t631;
    *(uint8_t*)0x7fff001fee76 = t632;
    *(uint8_t*)0x7fff001fee75 = t633;
    *(uint8_t*)0x7fff001fee74 = t634;
    *(uint8_t*)0x7fff001fee73 = t635;
    *(uint8_t*)0x7fff001fee72 = t636;
    *(uint8_t*)0x7fff001fee71 = t637;
    *(uint64_t*)0x7fff001fee70 = v9349;

    // 0x141378cad: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t638;
    *(uint8_t*)0x7fff001fee96 = t639;
    *(uint8_t*)0x7fff001fee95 = t640;
    *(uint8_t*)0x7fff001fee94 = t641;
    *(uint8_t*)0x7fff001fee93 = t642;
    *(uint8_t*)0x7fff001fee92 = t643;
    *(uint8_t*)0x7fff001fee91 = t644;
    *(uint64_t*)0x7fff001fee90 = v9362;

    // 0x141378cb2: mov qword ptr [r12 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t645;
    *(uint8_t*)0x7fff001feece = t646;
    *(uint8_t*)0x7fff001feecd = t647;
    *(uint8_t*)0x7fff001feecc = t648;
    *(uint8_t*)0x7fff001feecb = t649;
    *(uint8_t*)0x7fff001feeca = t650;
    *(uint8_t*)0x7fff001feec9 = t651;
    *(uint64_t*)0x7fff001feec8 = v8876;

    // 0x141378cbe: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9386;

    // 0x141378ccd: test eax, 0x1fffc1
    *(bytes<0>*)<sym> = 0x1fffc1;

    // 0x141378d0c: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t652;
    *(uint8_t*)0x7fff001fef2e = t653;
    *(uint8_t*)0x7fff001fef2d = t654;
    *(uint8_t*)0x7fff001fef2c = t655;
    *(uint8_t*)0x7fff001fef2b = t656;
    *(uint8_t*)0x7fff001fef2a = t657;
    *(uint8_t*)0x7fff001fef29 = t658;
    *(uint64_t*)0x7fff001fef28 = v9501;

    // 0x141378dd0: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t659;
    *(uint8_t*)0x7fff001fef36 = t660;
    *(uint8_t*)0x7fff001fef35 = t661;
    *(uint8_t*)0x7fff001fef34 = t662;
    *(uint8_t*)0x7fff001fef33 = t663;
    *(uint8_t*)0x7fff001fef32 = t664;
    *(uint8_t*)0x7fff001fef31 = t665;
    *(uint64_t*)0x7fff001fef30 = v9730;

    // 0x141378e11: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t666;
    *(uint8_t*)0x7fff001fef46 = t667;
    *(uint8_t*)0x7fff001fef45 = t668;
    *(uint8_t*)0x7fff001fef44 = t669;
    *(uint8_t*)0x7fff001fef43 = t670;
    *(uint8_t*)0x7fff001fef42 = t671;
    *(uint8_t*)0x7fff001fef41 = t672;
    *(uint64_t*)0x7fff001fef40 = v9807;

    // 0x141378e93: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = t673;
    *(uint8_t*)0x7fff001fef6e = t674;
    *(uint8_t*)0x7fff001fef6d = t675;
    *(uint8_t*)0x7fff001fef6c = t676;
    *(uint8_t*)0x7fff001fef6b = t677;
    *(uint8_t*)0x7fff001fef6a = t678;
    *(uint8_t*)0x7fff001fef69 = t679;
    *(uint64_t*)0x7fff001fef68 = v9951;

    // 0x141378eb3: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t680;
    *(uint8_t*)0x7fff001fef96 = t681;
    *(uint8_t*)0x7fff001fef95 = t682;
    *(uint8_t*)0x7fff001fef94 = t683;
    *(uint8_t*)0x7fff001fef93 = t684;
    *(uint8_t*)0x7fff001fef92 = t685;
    *(uint8_t*)0x7fff001fef91 = t686;
    *(uint64_t*)0x7fff001fef90 = v9986;

    // 0x141378f27: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t687;
    *(uint8_t*)0x7fff001fef9e = t688;
    *(uint8_t*)0x7fff001fef9d = t689;
    *(uint8_t*)0x7fff001fef9c = t690;
    *(uint8_t*)0x7fff001fef9b = t691;
    *(uint8_t*)0x7fff001fef9a = t692;
    *(uint8_t*)0x7fff001fef99 = t693;
    *(uint64_t*)0x7fff001fef98 = v10093;

    // 0x141378ffb: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t694;
    *(uint8_t*)0x7fff001fefb6 = t695;
    *(uint8_t*)0x7fff001fefb5 = t696;
    *(uint8_t*)0x7fff001fefb4 = t697;
    *(uint8_t*)0x7fff001fefb3 = t698;
    *(uint8_t*)0x7fff001fefb2 = t699;
    *(uint8_t*)0x7fff001fefb1 = t700;
    *(uint64_t*)0x7fff001fefb0 = v10320;

    // 0x14137902e: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t701;
    *(uint8_t*)0x7fff001fefde = t702;
    *(uint8_t*)0x7fff001fefdd = t703;
    *(uint8_t*)0x7fff001fefdc = t704;
    *(uint8_t*)0x7fff001fefdb = t705;
    *(uint8_t*)0x7fff001fefda = t706;
    *(uint8_t*)0x7fff001fefd9 = t707;
    *(uint64_t*)0x7fff001fefd8 = v10379;

    // 0x14042b456: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xb4;
    *(uint64_t*)0x7fff001fee38 = 0x14042b45b;

    // 0x14042b463: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xb4;
    *(uint64_t*)0x7fff001feff8 = 0x14042b467;

    // 0xe0f090efbcf8713a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t708;
    *(uint8_t*)0x7fff001ff080 = t708;

    // 0xe0f090efbcf8713c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t709;
    *(uint8_t*)0x7fff001ff080 = t709;

    // 0xe0f090efbcf8713e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t710;
    *(uint8_t*)0x7fff001ff080 = t710;

    // 0xe0f090efbcf87140: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t711;
    *(uint8_t*)0x7fff001ff080 = t711;

    // 0xe0f090efbcf87142: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t712;
    *(uint8_t*)0x7fff001ff080 = t712;

    // 0xe0f090efbcf87144: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t713;
    *(uint8_t*)0x7fff001ff080 = t713;

    // 0xe0f090efbcf87146: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t714;
    *(uint8_t*)0x7fff001ff080 = t714;

    // 0xe0f090efbcf87148: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t715;
    *(uint8_t*)0x7fff001ff080 = t715;

    // 0xe0f090efbcf8714a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t716;
    *(uint8_t*)0x7fff001ff080 = t716;

    // 0xe0f090efbcf8714c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t717;
    *(uint8_t*)0x7fff001ff080 = t717;

    // 0xe0f090efbcf8714e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t718;
    *(uint8_t*)0x7fff001ff080 = t718;

    // 0xe0f090efbcf87150: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t719;
    *(uint8_t*)0x7fff001ff080 = t719;

    // 0xe0f090efbcf87152: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t720;
    *(uint8_t*)0x7fff001ff080 = t720;

    // 0xe0f090efbcf87154: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t721;
    *(uint8_t*)0x7fff001ff080 = t721;

    // 0xe0f090efbcf87156: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t722;
    *(uint8_t*)0x7fff001ff080 = t722;

    // 0xe0f090efbcf87158: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t723;
    *(uint8_t*)0x7fff001ff080 = t723;

    // 0xe0f090efbcf8715a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t724;
    *(uint8_t*)0x7fff001ff080 = t724;

    // 0xe0f090efbcf8715c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t725;
    *(uint8_t*)0x7fff001ff080 = t725;

    // 0xe0f090efbcf8715e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t726;
    *(uint8_t*)0x7fff001ff080 = t726;

    // 0xe0f090efbcf87160: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t727;
    *(uint8_t*)0x7fff001ff080 = t727;

    // 0xe0f090efbcf87162: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t728;
    *(uint8_t*)0x7fff001ff080 = t728;

    // 0xe0f090efbcf87164: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t729;
    *(uint8_t*)0x7fff001ff080 = t729;

    // 0xe0f090efbcf87166: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t730;
    *(uint8_t*)0x7fff001ff080 = t730;

    // 0xe0f090efbcf87168: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t731;
    *(uint8_t*)0x7fff001ff080 = t731;

    // 0xe0f090efbcf8716a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t732;
    *(uint8_t*)0x7fff001ff080 = t732;

    // 0xe0f090efbcf8716c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t733;
    *(uint8_t*)0x7fff001ff080 = t733;

    // 0xe0f090efbcf8716e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t734;
    *(uint8_t*)0x7fff001ff080 = t734;

    // 0xe0f090efbcf87170: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t735;
    *(uint8_t*)0x7fff001ff080 = t735;

    // 0xe0f090efbcf87172: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t736;
    *(uint8_t*)0x7fff001ff080 = t736;

    // 0xe0f090efbcf87174: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t737;
    *(uint8_t*)0x7fff001ff080 = t737;

    // 0xe0f090efbcf87176: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t738;
    *(uint8_t*)0x7fff001ff080 = t738;

    // 0xe0f090efbcf87178: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t739;
    *(uint8_t*)0x7fff001ff080 = t739;

    // 0xe0f090efbcf8717a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t740;
    *(uint8_t*)0x7fff001ff080 = t740;

    // 0xe0f090efbcf8717c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t741;
    *(uint8_t*)0x7fff001ff080 = t741;

    // 0xe0f090efbcf8717e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t742;
    *(uint8_t*)0x7fff001ff080 = t742;

    // 0xe0f090efbcf87180: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t743;
    *(uint8_t*)0x7fff001ff080 = t743;

    // 0xe0f090efbcf87182: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t744;
    *(uint8_t*)0x7fff001ff080 = t744;

    // 0xe0f090efbcf87184: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t745;
    *(uint8_t*)0x7fff001ff080 = t745;

    // 0xe0f090efbcf87186: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t746;
    *(uint8_t*)0x7fff001ff080 = t746;

    // 0xe0f090efbcf87188: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t747;
    *(uint8_t*)0x7fff001ff080 = t747;

    // 0xe0f090efbcf8718a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff080 = t748;
    *(uint8_t*)0x7fff001ff080 = t748;
```
