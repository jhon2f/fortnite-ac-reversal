# Devirtualized pseudocode — chain driver_1403a7106

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a7106` |
| seed | `0x480205b28cdb1dfe` |
| insns_emulated | `3668` |
| expected_insns | `1489` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25652` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1430 |
| raw mem_writes | 5607 |
| stmts after lifting | 2957 |
| constant-only writes before fold | 1458 |
| constant-only writes after fold  | 1458 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 878 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x1
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25654
```

## CSE common sub-expressions

```
    t1 = (v2794 - v2809)
    t2 = (v5027 ^ v5023)
    t3 = (v5029 * v5023)
    t4 = (v5040 >> 0x3c)
    t5 = (v5049 >> 0x20)
    t6 = (v5051 >> (zext<64>(extract<7:0>(v5042)) & 0x3f))
    t7 = (v5067 ^ v5065)
    t8 = (v5071 * v5065)
    t9 = (v5082 >> 0x3c)
   t10 = (v5091 >> 0x20)
   t11 = (v5093 >> (zext<64>(extract<7:0>(v5084)) & 0x3f))
   t12 = (v5058 ^ v5036)
   t13 = (v5107 * v5023)
   t14 = (v5100 ^ v5078)
   t15 = (v5118 * v5065)
   t16 = (v5131 ^ v5129)
   t17 = (v5133 * v5129)
   t18 = (v5144 >> 0x3c)
   t19 = (v5153 >> 0x20)
   t20 = (v5155 >> (zext<64>(extract<7:0>(v5146)) & 0x3f))
   t21 = (v5162 ^ v5140)
   t22 = (v5169 * v5129)
   t23 = (v5176 ^ v5114)
   t24 = (v5189 ^ v5187)
   t25 = (v5191 * v5187)
   t26 = (v5202 >> 0x3c)
   t27 = (v5211 >> 0x20)
   t28 = (v5213 >> (zext<64>(extract<7:0>(v5204)) & 0x3f))
   t29 = (v5227 ^ v5180)
   t30 = (v5220 ^ v5198)
   t31 = (v5236 * v5187)
   t32 = (v5243 ^ v5114)
   t33 = (v5254 ^ v5247)
   t34 = (v5125 ^ v5114)
   t35 = (v5281 + v5263)
   t36 = (v5256 | v5229)
   t37 = concat(0x0, ((v5303 == 1) ? 0x1 : 0x0))
   t38 = (v5309 ^ v5307)
   t39 = (v5311 * v5307)
   t40 = (v5322 >> 0x3c)
   t41 = (v5331 >> 0x20)
   t42 = (v5333 >> (zext<64>(extract<7:0>(v5324)) & 0x3f))
   t43 = (v5340 ^ v5318)
   t44 = (v5347 * v5307)
   t45 = (v5354 ^ v5114)
   t46 = concat(0x0, ((v5373 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v5385)
   t48 = (v5283 * v5393)
   t49 = (v5617 - v5591)
   t50 = concat(extract<63:8>(v5393), 0x0)
   t51 = (v5627 + v5591)
   t52 = (v5815 - v5822)
   t53 = (v5838 + v5830)
   t54 = (v6082 - v5894)
   t55 = (v6289 - v5894)
   t56 = (v6291 - v6105)
   t57 = (v6307 + v6299)
   t58 = (v6321 ^ v6317)
   t59 = (v6323 * v6317)
   t60 = (v6334 >> 0x3c)
   t61 = (v6343 >> 0x20)
   t62 = (v6345 >> (zext<64>(extract<7:0>(v6336)) & 0x3f))
   t63 = (v6361 ^ v6359)
   t64 = (v6363 * v6359)
   t65 = (v6374 >> 0x3c)
   t66 = (v6383 >> 0x20)
   t67 = (v6385 >> (zext<64>(extract<7:0>(v6376)) & 0x3f))
   t68 = (v6352 ^ v6330)
   t69 = (v6399 * v6317)
   t70 = (v6392 ^ v6370)
   t71 = (v6410 * v6359)
   t72 = (v6406 ^ v6417)
   t73 = (v6428 ^ v6421)
   t74 = (v6439 ^ v6437)
   t75 = (v6441 * v6437)
   t76 = (v6452 >> 0x3c)
   t77 = (v6461 >> 0x20)
   t78 = (v6463 >> (zext<64>(extract<7:0>(v6454)) & 0x3f))
   t79 = (v6470 ^ v6448)
   t80 = (v6477 * v6437)
   t81 = (v6484 ^ v6417)
   t82 = (v6495 ^ v6488)
   t83 = (v6506 ^ v6504)
   t84 = (v6508 * v6504)
   t85 = (v6519 >> 0x3c)
   t86 = (v6528 >> 0x20)
   t87 = (v6530 >> (zext<64>(extract<7:0>(v6521)) & 0x3f))
   t88 = (v6497 | v6430)
   t89 = (v6537 ^ v6515)
   t90 = (v6551 * v6504)
   t91 = (v6558 ^ v6417)
   t92 = (v6569 ^ v6562)
   t93 = (v5894 + v6105)
   t94 = (v6603 - v6595)
   t95 = (v6571 | v6544)
   t96 = concat(extract<63:8>(v6630), ((v6635 == 1) ? 0x1 : 0x0))
   t97 = concat(0x0, ((v6635 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v6649)
   t99 = zext<?>(v6652)
  t100 = (v6595 + v6615)
  t101 = (v6670 - v6662)
  t102 = (v5894 + v3478)
  t103 = (v6680 + v6105)
  t104 = (v6696 + v6615)
  t105 = (v6712 + v6704)
  t106 = (v6672 * v6660)
  t107 = (v6714 + v6722)
  t108 = (v6796 * v5386)
  t109 = -(v6802)
  t110 = (v6798 + v6877)
  t111 = (v6788 - v6881)
  t112 = (v6802 + v6877)
  t113 = (v6934 - v6877)
  t114 = (v6966 - v6877)
  t115 = (v6974 + v7000)
  t116 = (v6889 - v7000)
  t117 = (v6990 - v7000)
  t118 = (v7045 + v7069)
  t119 = (v7061 - v7069)
  t120 = (v7081 * v6726)
  t121 = (v7089 + v7073)
  t122 = zext<?>(v7114)
  t123 = zext<?>(v7117)
  t124 = zext<?>(v7125)
  t125 = zext<?>(v7136)
  t126 = zext<?>(v7141)
  t127 = zext<?>(v7149)
  t128 = zext<?>(v7158)
  t129 = zext<?>(v7161)
  t130 = zext<?>(v7170)
  t131 = (v7178 >> 0x19)
  t132 = (v7187 >> 0x18)
  t133 = zext<?>(v7198)
  t134 = concat(0x0, ((v7215 == 1) ? 0x1 : 0x0))
  t135 = concat(0x0, (((~(v7232) & ~(v7236)) == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v7240)
  t137 = zext<?>(v7251)
  t138 = zext<?>(v7256)
  t139 = zext<?>(v7265)
  t140 = (v7266 << 0x19)
  t141 = (v7171 | v7276)
  t142 = zext<?>(v7290)
  t143 = zext<?>(v7298)
  t144 = (v7308 >> 0x32)
  t145 = (v7306 >> 0x31)
  t146 = zext<?>(v7324)
  t147 = concat(0x0, ((v7341 == 1) ? 0x1 : 0x0))
  t148 = concat(0x0, ((v7361 == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v7365)
  t150 = zext<?>(v7373)
  t151 = zext<?>(v7381)
  t152 = zext<?>(v7390)
  t153 = concat(0x0, ((v7411 == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v7415)
  t155 = concat(0x0, (((~(v7432) & ~(v7436)) == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v7440)
  t157 = zext<?>(v7448)
  t158 = zext<?>(v7456)
  t159 = zext<?>(v7465)
  t160 = zext<?>(v7474)
  t161 = (v7475 << 0x32)
  t162 = (v7283 & v7490)
  t163 = (v7492 | v7483)
  t164 = (v7506 - v7499)
  t165 = (v7529 * v5386)
  t166 = (v7537 - v7516)
  t167 = (v7539 - v7533)
  t168 = (v7531 - v7533)
  t169 = (v7533 + v7516)
  t170 = (v7574 + v7600)
  t171 = (v7566 - v7600)
  t172 = (v7558 - v7600)
  t173 = (v7634 + v7660)
  t174 = (v7650 - v7660)
  t175 = (v7672 * v7722)
  t176 = (v7724 + v7664)
  t177 = zext<?>(v7903)
  t178 = zext<?>(v7906)
  t179 = zext<?>(v7915)
  t180 = zext<?>(v7926)
  t181 = zext<?>(v7929)
  t182 = zext<?>(v8044)
  t183 = zext<?>(v8049)
  t184 = zext<?>(v8052)
  t185 = (v8061 * v8053)
  t186 = (v8053 - v8067)
  t187 = (v8063 - v8067)
  t188 = (v8067 + v8077)
  t189 = (v8081 - v8077)
  t190 = (v8097 * v7722)
  t191 = (v8105 + v8089)
  t192 = (v8130 - v8128)
  t193 = (v8146 | v7584)
  t194 = (v8162 * v8132)
  t195 = -(v8128)
  t196 = (v8175 - v8169)
  t197 = (v8169 + v8128)
  t198 = (v8199 | v7658)
  t199 = (v8183 * v8201)
  t200 = (v8219 + v8191)
  t201 = (v8251 - v8244)
  t202 = (v8261 + v8253)
  t203 = (v8288 | v7722)
  t204 = (v8309 * v8302)
  t205 = (v8302 | v8144)
  t206 = (v8263 * v8315)
  t207 = (v8273 + v8333)
  t208 = (v8311 + v4689)
  t209 = zext<?>(v8659)
  t210 = zext<?>(v8667)
  t211 = (v8682 * v8144)
  t212 = zext<?>(v8724)
  t213 = (v8657 >> 0x1d)
  t214 = zext<?>(v8768)
  t215 = zext<?>(v8771)
  t216 = concat(0x0, (((~(v8788) & ~(v8792)) == 1) ? 0x1 : 0x0))
  t217 = concat(0x0, (((~(v8805) & ~(v8809)) == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v8813)
  t219 = zext<?>(v8824)
  t220 = zext<?>(v8832)
  t221 = zext<?>(v8841)
  t222 = zext<?>(v8850)
  t223 = (v8842 << 0x1d)
  t224 = (v8872 >> 0x3a)
  t225 = concat(0x0, extract<7:0>(v8874))
  t226 = concat(0x0, (((~(v8901) & ~(v8905)) == 1) ? 0x1 : 0x0))
  t227 = zext<?>(v8909)
  t228 = concat(extract<63:8>(v8910), ((v8923 == 1) ? 0x1 : 0x0))
  t229 = concat(0x0, ((((~(v8788) & ~(v8792)) == 1) ? 0x1 : 0x0) & ((v8923 == 1) ? 0x1 : 0x0)))
  t230 = concat(0x0, (((((~(v8788) & ~(v8792)) == 1) ? 0x1 : 0x0) & ((v8923 == 1) ? 0x1 : 0x0)) | (((~(v8901) & ~(v8905)) == 1) ? 0x1 : 0x0)))
  t231 = concat(extract<63:8>(v8910), (((~(v8943) & ~(v8947)) == 1) ? 0x1 : 0x0))
  t232 = zext<?>(v8968)
  t233 = zext<?>(v8977)
  t234 = concat(extract<63:8>(v8978), ((v8991 == 1) ? 0x1 : 0x0))
  t235 = concat(0x0, (extract<7:0>(v8874) + (((((~(v8788) & ~(v8792)) == 1) ? 0x1 : 0x0) & ((v8923 == 1) ? 0x1 : 0x0)) | (((~(v8901) & ~(v8905)) == 1) ? 0x1 : 0x0))))
  t236 = concat(0x0, ((((~(v8805) & ~(v8809)) == 1) ? 0x1 : 0x0) & ((v8991 == 1) ? 0x1 : 0x0)))
  t237 = concat(0x0, (((((~(v8805) & ~(v8809)) == 1) ? 0x1 : 0x0) & ((v8991 == 1) ? 0x1 : 0x0)) | (((~(v8943) & ~(v8947)) == 1) ? 0x1 : 0x0)))
  t238 = concat(0x0, ((((((~(v8805) & ~(v8809)) == 1) ? 0x1 : 0x0) & ((v8991 == 1) ? 0x1 : 0x0)) | (((~(v8943) & ~(v8947)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8874)))
  t239 = concat(0x0, ((extract<7:0>(v8874) + (((((~(v8788) & ~(v8792)) == 1) ? 0x1 : 0x0) & ((v8923 == 1) ? 0x1 : 0x0)) | (((~(v8901) & ~(v8905)) == 1) ? 0x1 : 0x0))) - ((((((~(v8805) & ~(v8809)) == 1) ? 0x1 : 0x0) & ((v8991 == 1) ? 0x1 : 0x0)) | (((~(v8943) & ~(v8947)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8874))))
  t240 = (v8865 & v9041)
  t241 = zext<?>(v9051)
  t242 = (v9052 << 0x3a)
  t243 = (v9043 - v8705)
  t244 = (v9061 + v9054)
  t245 = (v9092 - v9083)
  t246 = (v9117 & v9106)
  t247 = (v9126 >> 0x29)
  t248 = zext<?>(v9146)
  t249 = zext<?>(v9162)
  t250 = (v9106 & v9094)
  t251 = zext<?>(v9186)
  t252 = (v9187 << 0x29)
  t253 = (v9171 - v8705)
  t254 = (v9202 + v9195)
  t255 = (v8701 + v9102)
  t256 = (v9226 - v9218)
  t257 = (v9210 - v9102)
  t258 = (v8705 + v9102)
  t259 = (v9250 + v9246)
  t260 = (v9228 - v9246)
  t261 = (v9090 & v9284)
  t262 = (v9081 >> 0x23)
  t263 = zext<?>(v9316)
  t264 = zext<?>(v9332)
  t265 = (v9094 & v9284)
  t266 = zext<?>(v9356)
  t267 = (v9341 - v8705)
  t268 = (v9357 << 0x23)
  t269 = (v9382 + v9390)
  t270 = (v9397 - v9102)
  t271 = (v9405 - v9246)
  t272 = (v9274 + v9441)
  t273 = (v9431 - v9441)
  t274 = (v9453 * v9461)
  t275 = (v9463 + v9445)
  t276 = zext<?>(v9549)
  t277 = (v9552 * v9550)
  t278 = (v9550 + v9538)
  t279 = (v9554 + v9538)
  t280 = (v9558 - v9585)
  t281 = (v9566 - v9585)
  t282 = (v9605 - v9613)
  t283 = (v9625 * v9461)
  t284 = (v9633 + v9617)
  t285 = concat(extract<63:8>(v8705), 0xfa)
  t286 = zext<?>(v9656)
  t287 = concat(extract<63:8>(v9317), 0x0)
  t288 = concat(extract<63:8>(v9657), 0xfa)
  t289 = concat(extract<63:8>(v9657), 0x1)
  t290 = (v9731 * v9724)
  t291 = (v9737 + v9733)
  t292 = (v9739 * v9546)
  t293 = (v9779 * v9764)
  t294 = (v9790 - v9753)
  t295 = (v9792 + v9800)
  t296 = (v9810 * v5386)
  t297 = -(v9812)
  t298 = (v9824 - v9753)
  t299 = (v9832 + v9800)
  t300 = (v9578 | v9722)
  t301 = (v9802 - v9812)
  t302 = (v9859 - v9848)
  t303 = (v9867 * v9852)
  t304 = (v9812 + v9753)
  t305 = (v9879 + v9848)
  t306 = (v9895 + v9887)
  t307 = (v9897 + v9875)
  t308 = (v9913 - v9915)
  t309 = (v9917 * v9925)
  t310 = (v9927 + v9915)
  t311 = (v9925 * v7539)
  t312 = (v9939 + v7499)
  t313 = concat(extract<63:8>(v9875), 0x0)
  t314 = zext<?>(v9967)
  t315 = concat(extract<63:8>(v9875), 0xfa)
  t316 = concat(extract<63:8>(v9852), 0x0)
  t317 = concat(extract<63:8>(v9968), 0xfa)
  t318 = concat(extract<63:8>(v9637), 0x1)
  t319 = (v10223 * v9957)
  t320 = (v10253 + v10255)
  t321 = (v10259 - v10257)
  t322 = (v10283 - v10281)
  t323 = (v10301 + v10293)
  t324 = (v10285 * v10221)
  t325 = (v10303 + v10311)
  t326 = (v10365 * v10185)
  t327 = (v10377 + v10373)
  t328 = (v10373 - v10387)
  t329 = (v10399 + v10391)
  t330 = (v10421 + v10413)
  t331 = (v10413 - v10431)
  t332 = (v10443 + v10435)
  t333 = (v10465 + v10457)
  t334 = (v10185 * v10479)
  t335 = (v10457 - v10475)
  t336 = (v10485 + v10479)
  t337 = (v10493 * v10221)
  t338 = (v10481 + v3543)
  t339 = (v10505 + v10387)
  t340 = (v10521 + v10431)
  t341 = (v10537 + v10475)
  t342 = (v10545 + v10501)
  t343 = (v10553 + v9997)
  t344 = (v10569 + v10561)
  t345 = (v10745 * v10743)
  t346 = (v10751 >> 0x20)
  t347 = (v10760 >> 0x3c)
  t348 = (v10753 >> (zext<64>(extract<7:0>(v10762)) & 0x3f))
  t349 = (v10769 ^ v10747)
  t350 = (v10778 * v10743)
  t351 = (v10785 ^ v10739)
  t352 = (v10741 << 0x30)
  t353 = (v10796 | v10635)
  t354 = (v10810 * v10789)
  t355 = -(v10812)
  t356 = (v10828 * v10789)
  t357 = (v10834 ^ v10739)
  t358 = (v10836 ^ v10830)
  t359 = (v10850 * v10789)
  t360 = (v10856 - v10852)
  t361 = extract<63:56>(v2048)
  t362 = extract<55:48>(v2048)
  t363 = extract<47:40>(v2048)
  t364 = extract<39:32>(v2048)
  t365 = extract<31:24>(v2048)
  t366 = extract<23:16>(v2048)
  t367 = extract<15:8>(v2048)
  t368 = extract<63:56>(v2050)
  t369 = extract<55:48>(v2050)
  t370 = extract<47:40>(v2050)
  t371 = extract<39:32>(v2050)
  t372 = extract<31:24>(v2050)
  t373 = extract<23:16>(v2050)
  t374 = extract<15:8>(v2050)
  t375 = extract<63:56>(v2054)
  t376 = extract<55:48>(v2054)
  t377 = extract<47:40>(v2054)
  t378 = extract<39:32>(v2054)
  t379 = extract<31:24>(v2054)
  t380 = extract<23:16>(v2054)
  t381 = extract<15:8>(v2054)
  t382 = extract<63:56>(v2058)
  t383 = extract<55:48>(v2058)
  t384 = extract<47:40>(v2058)
  t385 = extract<39:32>(v2058)
  t386 = extract<31:24>(v2058)
  t387 = extract<23:16>(v2058)
  t388 = extract<15:8>(v2058)
  t389 = extract<63:56>(v2056)
  t390 = extract<55:48>(v2056)
  t391 = extract<47:40>(v2056)
  t392 = extract<39:32>(v2056)
  t393 = extract<31:24>(v2056)
  t394 = extract<23:16>(v2056)
  t395 = extract<15:8>(v2056)
  t396 = extract<63:56>(v2051)
  t397 = extract<55:48>(v2051)
  t398 = extract<47:40>(v2051)
  t399 = extract<39:32>(v2051)
  t400 = extract<31:24>(v2051)
  t401 = extract<23:16>(v2051)
  t402 = extract<15:8>(v2051)
  t403 = extract<63:56>(v2053)
  t404 = extract<55:48>(v2053)
  t405 = extract<47:40>(v2053)
  t406 = extract<39:32>(v2053)
  t407 = extract<31:24>(v2053)
  t408 = extract<23:16>(v2053)
  t409 = extract<15:8>(v2053)
  t410 = extract<63:56>(v2055)
  t411 = extract<55:48>(v2055)
  t412 = extract<47:40>(v2055)
  t413 = extract<39:32>(v2055)
  t414 = extract<31:24>(v2055)
  t415 = extract<23:16>(v2055)
  t416 = extract<15:8>(v2055)
  t417 = extract<63:56>(v2057)
  t418 = extract<55:48>(v2057)
  t419 = extract<47:40>(v2057)
  t420 = extract<39:32>(v2057)
  t421 = extract<31:24>(v2057)
  t422 = extract<23:16>(v2057)
  t423 = extract<15:8>(v2057)
  t424 = extract<63:56>(v2403)
  t425 = extract<55:48>(v2403)
  t426 = extract<47:40>(v2403)
  t427 = extract<39:32>(v2403)
  t428 = extract<31:24>(v2403)
  t429 = extract<23:16>(v2403)
  t430 = extract<15:8>(v2403)
  t431 = extract<63:56>(v2059)
  t432 = extract<55:48>(v2059)
  t433 = extract<47:40>(v2059)
  t434 = extract<39:32>(v2059)
  t435 = extract<31:24>(v2059)
  t436 = extract<23:16>(v2059)
  t437 = extract<15:8>(v2059)
  t438 = extract<63:56>(v2049)
  t439 = extract<55:48>(v2049)
  t440 = extract<47:40>(v2049)
  t441 = extract<39:32>(v2049)
  t442 = extract<31:24>(v2049)
  t443 = extract<23:16>(v2049)
  t444 = extract<15:8>(v2049)
  t445 = extract<63:56>(v2794)
  t446 = extract<55:48>(v2794)
  t447 = extract<47:40>(v2794)
  t448 = extract<39:32>(v2794)
  t449 = extract<31:24>(v2794)
  t450 = extract<23:16>(v2794)
  t451 = extract<15:8>(v2794)
  t452 = extract<63:56>(v3491)
  t453 = extract<55:48>(v3491)
  t454 = extract<47:40>(v3491)
  t455 = extract<39:32>(v3491)
  t456 = extract<31:24>(v3491)
  t457 = extract<23:16>(v3491)
  t458 = extract<15:8>(v3491)
  t459 = extract<63:56>(v3504)
  t460 = extract<55:48>(v3504)
  t461 = extract<47:40>(v3504)
  t462 = extract<39:32>(v3504)
  t463 = extract<31:24>(v3504)
  t464 = extract<23:16>(v3504)
  t465 = extract<15:8>(v3504)
  t466 = extract<63:56>(v3530)
  t467 = extract<55:48>(v3530)
  t468 = extract<47:40>(v3530)
  t469 = extract<39:32>(v3530)
  t470 = extract<31:24>(v3530)
  t471 = extract<23:16>(v3530)
  t472 = extract<15:8>(v3530)
  t473 = extract<63:56>(v3556)
  t474 = extract<55:48>(v3556)
  t475 = extract<47:40>(v3556)
  t476 = extract<39:32>(v3556)
  t477 = extract<31:24>(v3556)
  t478 = extract<23:16>(v3556)
  t479 = extract<15:8>(v3556)
  t480 = extract<63:56>(v3569)
  t481 = extract<55:48>(v3569)
  t482 = extract<47:40>(v3569)
  t483 = extract<39:32>(v3569)
  t484 = extract<31:24>(v3569)
  t485 = extract<23:16>(v3569)
  t486 = extract<15:8>(v3569)
  t487 = extract<63:56>(v3582)
  t488 = extract<55:48>(v3582)
  t489 = extract<47:40>(v3582)
  t490 = extract<39:32>(v3582)
  t491 = extract<31:24>(v3582)
  t492 = extract<23:16>(v3582)
  t493 = extract<15:8>(v3582)
  t494 = extract<63:56>(v3595)
  t495 = extract<55:48>(v3595)
  t496 = extract<47:40>(v3595)
  t497 = extract<39:32>(v3595)
  t498 = extract<31:24>(v3595)
  t499 = extract<23:16>(v3595)
  t500 = extract<15:8>(v3595)
  t501 = extract<63:56>(v3608)
  t502 = extract<55:48>(v3608)
  t503 = extract<47:40>(v3608)
  t504 = extract<39:32>(v3608)
  t505 = extract<31:24>(v3608)
  t506 = extract<23:16>(v3608)
  t507 = extract<15:8>(v3608)
  t508 = extract<63:56>(v3621)
  t509 = extract<55:48>(v3621)
  t510 = extract<47:40>(v3621)
  t511 = extract<39:32>(v3621)
  t512 = extract<31:24>(v3621)
  t513 = extract<23:16>(v3621)
  t514 = extract<15:8>(v3621)
  t515 = extract<63:56>(v3634)
  t516 = extract<55:48>(v3634)
  t517 = extract<47:40>(v3634)
  t518 = extract<39:32>(v3634)
  t519 = extract<31:24>(v3634)
  t520 = extract<23:16>(v3634)
  t521 = extract<15:8>(v3634)
  t522 = extract<63:56>(v5263)
  t523 = extract<55:48>(v5263)
  t524 = extract<47:40>(v5263)
  t525 = extract<39:32>(v5263)
  t526 = extract<31:24>(v5263)
  t527 = extract<23:16>(v5263)
  t528 = extract<15:8>(v5263)
  t529 = (v5358 - v5365)
  t530 = (extract<31:0>(v5383) & extract<31:0>(v5305))
  t531 = extract<63:56>(v5386)
  t532 = extract<55:48>(v5386)
  t533 = extract<47:40>(v5386)
  t534 = extract<39:32>(v5386)
  t535 = extract<31:24>(v5385)
  t536 = extract<23:16>(v5385)
  t537 = extract<15:8>(v5385)
  t538 = ((v6635 == 1) ? 0x1 : 0x0)
  t539 = zext<?>(v6648)
  t540 = (v6649 & 0x1)
  t541 = extract<63:56>(v6660)
  t542 = extract<55:48>(v6660)
  t543 = extract<47:40>(v6660)
  t544 = extract<39:32>(v6660)
  t545 = extract<31:24>(v6652)
  t546 = extract<23:16>(v6652)
  t547 = extract<15:8>(v6652)
  t548 = extract<63:56>(v6739)
  t549 = extract<55:48>(v6739)
  t550 = extract<47:40>(v6739)
  t551 = extract<39:32>(v6739)
  t552 = extract<31:24>(v6739)
  t553 = extract<23:16>(v6739)
  t554 = extract<15:8>(v6739)
  t555 = extract<63:56>(v7093)
  t556 = extract<55:48>(v7093)
  t557 = extract<47:40>(v7093)
  t558 = extract<39:32>(v7093)
  t559 = extract<31:24>(v7093)
  t560 = extract<23:16>(v7093)
  t561 = extract<15:8>(v7093)
  t562 = extract<31:0>(v7112)
  t563 = (v7114 & 0xebab89)
  t564 = (v7117 + v7117)
  t565 = extract<31:0>((v6784 + v7134))
  t566 = (v7136 & 0x1ffffff)
  t567 = -(v7125)
  t568 = extract<31:0>((v6784 + v7150))
  t569 = (v7158 + 0x1ebab89)
  t570 = (v7161 & 0x1ffffff)
  t571 = (extract<31:0>(v7191) & 0xa5b06d)
  t572 = (v7141 - 0x1ebab89)
  t573 = (v7170 - v7141)
  t574 = (extract<31:0>(v7180) + extract<31:0>(v7221))
  t575 = extract<31:0>((v7241 + v7249))
  t576 = (v7251 - v7198)
  t577 = (v7256 - extract<31:0>(v7238))
  t578 = (v7251 & 0x1ffffff)
  t579 = (v7265 & 0x1ffffff)
  t580 = (extract<31:0>(v7317) & 0x3630)
  t581 = (v7290 - 0x52d836)
  t582 = (v7240 & 0x1ffffff)
  t583 = (extract<31:0>(v7363) & extract<31:0>(v7221))
  t584 = (v7365 | extract<31:0>(v7347))
  t585 = (v7198 + extract<31:0>(v7238))
  t586 = -(v7381)
  t587 = (v7390 & 0x1ffffff)
  t588 = (extract<31:0>(v7413) & extract<31:0>(v7238))
  t589 = (v7298 - v7290)
  t590 = (extract<31:0>(v7438) | v7415)
  t591 = (v7440 | v7324)
  t592 = (v7373 + extract<31:0>(v7310))
  t593 = (v7456 - v7448)
  t594 = (v7465 + 0x1b18)
  t595 = extract<63:56>(v7499)
  t596 = extract<55:48>(v7499)
  t597 = extract<47:40>(v7499)
  t598 = extract<39:32>(v7499)
  t599 = extract<31:24>(v7499)
  t600 = extract<23:16>(v7499)
  t601 = extract<15:8>(v7499)
  t602 = extract<63:56>(v7539)
  t603 = extract<55:48>(v7539)
  t604 = extract<47:40>(v7539)
  t605 = extract<39:32>(v7539)
  t606 = extract<31:24>(v7539)
  t607 = extract<23:16>(v7539)
  t608 = extract<15:8>(v7539)
  t609 = extract<63:56>(v7728)
  t610 = extract<55:48>(v7728)
  t611 = extract<47:40>(v7728)
  t612 = extract<39:32>(v7728)
  t613 = extract<31:24>(v7728)
  t614 = extract<23:16>(v7728)
  t615 = extract<15:8>(v7728)
  t616 = zext<?>(v3579)
  t617 = (v7903 - 0x8b9db410)
  t618 = (v7906 + 0x8b9db40f)
  t619 = extract<31:0>(v7924)
  t620 = (v7926 >> 0x1f)
  t621 = (v7929 * v7915)
  t622 = extract<31:0>((v7896 + v8045))
  t623 = (v8049 + 0x74624bf1)
  t624 = extract<63:56>(v8109)
  t625 = extract<55:48>(v8109)
  t626 = extract<47:40>(v8109)
  t627 = extract<39:32>(v8109)
  t628 = extract<31:24>(v8109)
  t629 = extract<23:16>(v8109)
  t630 = extract<15:8>(v8109)
  t631 = extract<63:56>(v8201)
  t632 = extract<55:48>(v8201)
  t633 = extract<47:40>(v8201)
  t634 = extract<39:32>(v8201)
  t635 = extract<31:24>(v8201)
  t636 = extract<23:16>(v8201)
  t637 = extract<15:8>(v8201)
  t638 = extract<63:56>(v8223)
  t639 = extract<55:48>(v8223)
  t640 = extract<47:40>(v8223)
  t641 = extract<39:32>(v8223)
  t642 = extract<31:24>(v8223)
  t643 = extract<23:16>(v8223)
  t644 = extract<15:8>(v8223)
  t645 = extract<63:56>(v8315)
  t646 = extract<55:48>(v8315)
  t647 = extract<47:40>(v8315)
  t648 = extract<39:32>(v8315)
  t649 = extract<31:24>(v8315)
  t650 = extract<23:16>(v8315)
  t651 = extract<15:8>(v8315)
  t652 = extract<63:56>(v8337)
  t653 = extract<55:48>(v8337)
  t654 = extract<47:40>(v8337)
  t655 = extract<39:32>(v8337)
  t656 = extract<31:24>(v8337)
  t657 = extract<23:16>(v8337)
  t658 = extract<15:8>(v8337)
  t659 = extract<63:56>(v8356)
  t660 = extract<55:48>(v8356)
  t661 = extract<47:40>(v8356)
  t662 = extract<39:32>(v8356)
  t663 = extract<31:24>(v8356)
  t664 = extract<23:16>(v8356)
  t665 = extract<15:8>(v8356)
  t666 = extract<31:0>(v8657)
  t667 = extract<63:56>(v8682)
  t668 = extract<55:48>(v8682)
  t669 = extract<47:40>(v8682)
  t670 = extract<39:32>(v8682)
  t671 = extract<31:24>(v8682)
  t672 = extract<23:16>(v8682)
  t673 = extract<15:8>(v8682)
  t674 = (v8667 & 0x1fffffff)
  t675 = extract<31:0>(v8743)
  t676 = -(v8724)
  t677 = (v8768 + extract<31:0>(v8794))
  t678 = (v8813 & 0x1fffffff)
  t679 = (v8813 - v8771)
  t680 = (v8832 - extract<31:0>(v8811))
  t681 = (0x1fffffff & v8841)
  t682 = -(v8824)
  t683 = (extract<31:0>(v8743) + extract<31:0>(v8794))
  t684 = (v8909 & 0x1fffffff)
  t685 = (v8850 - v8824)
  t686 = (v8771 + extract<31:0>(v8811))
  t687 = -(v8968)
  t688 = (v8977 & 0x1fffffff)
  t689 = ((extract<7:0>(v8874) + (((((~(v8788) & ~(v8792)) == 1) ? 0x1 : 0x0) & ((v8923 == 1) ? 0x1 : 0x0)) | (((~(v8901) & ~(v8905)) == 1) ? 0x1 : 0x0))) - ((((((~(v8805) & ~(v8809)) == 1) ? 0x1 : 0x0) & ((v8991 == 1) ? 0x1 : 0x0)) | (((~(v8943) & ~(v8947)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8874)))
  t690 = zext<?>(v9050)
  t691 = extract<31:0>(v9128)
  t692 = (extract<31:0>(v9128) + zext<?>(v9156))
  t693 = (v9119 - v9171)
  t694 = (v9162 - (v9146 + zext<?>(v9180)))
  t695 = extract<31:0>(v9307)
  t696 = (extract<31:0>(v9307) + zext<?>(v9326))
  t697 = (v9293 - v9341)
  t698 = (v9332 - (v9316 + zext<?>(v9350)))
  t699 = extract<63:56>(v9467)
  t700 = extract<55:48>(v9467)
  t701 = extract<47:40>(v9467)
  t702 = extract<39:32>(v9467)
  t703 = extract<31:24>(v9467)
  t704 = extract<23:16>(v9467)
  t705 = extract<15:8>(v9467)
  t706 = extract<7:0>(v9546)
  t707 = zext<?>(v9548)
  t708 = extract<31:0>(v9654)
  t709 = extract<63:56>(v9997)
  t710 = extract<55:48>(v9997)
  t711 = extract<47:40>(v9997)
  t712 = extract<39:32>(v9997)
  t713 = extract<31:24>(v9997)
  t714 = extract<23:16>(v9997)
  t715 = extract<15:8>(v9997)
  t716 = extract<63:56>(v10010)
  t717 = extract<55:48>(v10010)
  t718 = extract<47:40>(v10010)
  t719 = extract<39:32>(v10010)
  t720 = extract<31:24>(v10010)
  t721 = extract<23:16>(v10010)
  t722 = extract<15:8>(v10010)
  t723 = extract<63:56>(v10023)
  t724 = extract<55:48>(v10023)
  t725 = extract<47:40>(v10023)
  t726 = extract<39:32>(v10023)
  t727 = extract<31:24>(v10023)
  t728 = extract<23:16>(v10023)
  t729 = extract<15:8>(v10023)
  t730 = extract<63:56>(v10036)
  t731 = extract<55:48>(v10036)
  t732 = extract<47:40>(v10036)
  t733 = extract<39:32>(v10036)
  t734 = extract<31:24>(v10036)
  t735 = extract<23:16>(v10036)
  t736 = extract<15:8>(v10036)
  t737 = extract<63:56>(v10049)
  t738 = extract<55:48>(v10049)
  t739 = extract<47:40>(v10049)
  t740 = extract<39:32>(v10049)
  t741 = extract<31:24>(v10049)
  t742 = extract<23:16>(v10049)
  t743 = extract<15:8>(v10049)
  t744 = extract<63:56>(v10062)
  t745 = extract<55:48>(v10062)
  t746 = extract<47:40>(v10062)
  t747 = extract<39:32>(v10062)
  t748 = extract<31:24>(v10062)
  t749 = extract<23:16>(v10062)
  t750 = extract<15:8>(v10062)
  t751 = extract<63:56>(v10075)
  t752 = extract<55:48>(v10075)
  t753 = extract<47:40>(v10075)
  t754 = extract<39:32>(v10075)
  t755 = extract<31:24>(v10075)
  t756 = extract<23:16>(v10075)
  t757 = extract<15:8>(v10075)
  t758 = extract<63:56>(v10088)
  t759 = extract<55:48>(v10088)
  t760 = extract<47:40>(v10088)
  t761 = extract<39:32>(v10088)
  t762 = extract<31:24>(v10088)
  t763 = extract<23:16>(v10088)
  t764 = extract<15:8>(v10088)
  t765 = extract<63:56>(v9637)
  t766 = extract<55:48>(v9637)
  t767 = extract<47:40>(v9637)
  t768 = extract<39:32>(v9637)
  t769 = extract<31:24>(v9637)
  t770 = extract<23:16>(v9637)
  t771 = extract<15:8>(v9637)
  t772 = extract<63:56>(v9747)
  t773 = extract<55:48>(v9747)
  t774 = extract<47:40>(v9747)
  t775 = extract<39:32>(v9747)
  t776 = extract<31:24>(v9747)
  t777 = extract<23:16>(v9747)
  t778 = extract<15:8>(v9747)
  t779 = extract<63:56>(v9905)
  t780 = extract<55:48>(v9905)
  t781 = extract<47:40>(v9905)
  t782 = extract<39:32>(v9905)
  t783 = extract<31:24>(v9905)
  t784 = extract<23:16>(v9905)
  t785 = extract<15:8>(v9905)
  t786 = extract<63:56>(v9816)
  t787 = extract<55:48>(v9816)
  t788 = extract<47:40>(v9816)
  t789 = extract<39:32>(v9816)
  t790 = extract<31:24>(v9816)
  t791 = extract<23:16>(v9816)
  t792 = extract<15:8>(v9816)
  t793 = extract<63:56>(v9931)
  t794 = extract<55:48>(v9931)
  t795 = extract<47:40>(v9931)
  t796 = extract<39:32>(v9931)
  t797 = extract<31:24>(v9931)
  t798 = extract<23:16>(v9931)
  t799 = extract<15:8>(v9931)
  t800 = extract<63:56>(v9951)
  t801 = extract<55:48>(v9951)
  t802 = extract<47:40>(v9951)
  t803 = extract<39:32>(v9951)
  t804 = extract<31:24>(v9951)
  t805 = extract<23:16>(v9951)
  t806 = extract<15:8>(v9951)
  t807 = extract<63:56>(v10234)
  t808 = extract<55:48>(v10234)
  t809 = extract<47:40>(v10234)
  t810 = extract<39:32>(v10234)
  t811 = extract<31:24>(v10234)
  t812 = extract<23:16>(v10234)
  t813 = extract<15:8>(v10234)
  t814 = extract<63:56>(v10315)
  t815 = extract<55:48>(v10315)
  t816 = extract<47:40>(v10315)
  t817 = extract<39:32>(v10315)
  t818 = extract<31:24>(v10315)
  t819 = extract<23:16>(v10315)
  t820 = extract<15:8>(v10315)
  t821 = extract<63:56>(v10617)
  t822 = extract<55:48>(v10617)
  t823 = extract<47:40>(v10617)
  t824 = extract<39:32>(v10617)
  t825 = extract<31:24>(v10617)
  t826 = extract<23:16>(v10617)
  t827 = extract<15:8>(v10617)
  t828 = extract<63:56>(v10625)
  t829 = extract<55:48>(v10625)
  t830 = extract<47:40>(v10625)
  t831 = extract<39:32>(v10625)
  t832 = extract<31:24>(v10625)
  t833 = extract<23:16>(v10625)
  t834 = extract<15:8>(v10625)
  t835 = extract<63:56>(v10657)
  t836 = extract<55:48>(v10657)
  t837 = extract<47:40>(v10657)
  t838 = extract<39:32>(v10657)
  t839 = extract<31:24>(v10657)
  t840 = extract<23:16>(v10657)
  t841 = extract<15:8>(v10657)
  t842 = extract<63:56>(v10655)
  t843 = extract<55:48>(v10655)
  t844 = extract<47:40>(v10655)
  t845 = extract<39:32>(v10655)
  t846 = extract<31:24>(v10655)
  t847 = extract<23:16>(v10655)
  t848 = extract<15:8>(v10655)
  t849 = extract<7:0>(v10803)
  t850 = (0x2 * extract<7:0>(v10803))
  t851 = (0x3 * extract<7:0>(v10803))
  t852 = (0x4 * extract<7:0>(v10803))
  t853 = (0x5 * extract<7:0>(v10803))
  t854 = (0x6 * extract<7:0>(v10803))
  t855 = (0x7 * extract<7:0>(v10803))
  t856 = (0x8 * extract<7:0>(v10803))
  t857 = (0x9 * extract<7:0>(v10803))
  t858 = (0xa * extract<7:0>(v10803))
  t859 = (0xb * extract<7:0>(v10803))
  t860 = (0xc * extract<7:0>(v10803))
  t861 = (0xd * extract<7:0>(v10803))
  t862 = (0xe * extract<7:0>(v10803))
  t863 = (0xf * extract<7:0>(v10803))
  t864 = (0x10 * extract<7:0>(v10803))
  t865 = (0x11 * extract<7:0>(v10803))
  t866 = (0x12 * extract<7:0>(v10803))
  t867 = (0x13 * extract<7:0>(v10803))
  t868 = (0x14 * extract<7:0>(v10803))
  t869 = (0x15 * extract<7:0>(v10803))
  t870 = (0x16 * extract<7:0>(v10803))
  t871 = (0x17 * extract<7:0>(v10803))
  t872 = (0x18 * extract<7:0>(v10803))
  t873 = (0x19 * extract<7:0>(v10803))
  t874 = (0x1a * extract<7:0>(v10803))
  t875 = (0x1b * extract<7:0>(v10803))
  t876 = (0x1c * extract<7:0>(v10803))
  t877 = (0x1d * extract<7:0>(v10803))
  t878 = (0x1e * extract<7:0>(v10803))
  t879 = (0x1f * extract<7:0>(v10803))
  t880 = (0x20 * extract<7:0>(v10803))
  t881 = (0x21 * extract<7:0>(v10803))
  t882 = (0x22 * extract<7:0>(v10803))
  t883 = (0x23 * extract<7:0>(v10803))
  t884 = (0x24 * extract<7:0>(v10803))
  t885 = (0x25 * extract<7:0>(v10803))
  t886 = (0x26 * extract<7:0>(v10803))
  t887 = (0x27 * extract<7:0>(v10803))
  t888 = (0x28 * extract<7:0>(v10803))
  t889 = (0x29 * extract<7:0>(v10803))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b6fb43: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a6c91e: mov rbp, rsp
    rbp = v2770;

    // 0x140a6c928: mov r13, r12
    r13 = v2673;

    // 0x140a6c92b: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x140a6c934: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140a6c943: sub r15, rax
    r15 = t1;

    // 0x140a6c96d: imul r15, rcx
    r15 = v2811;

    // 0x140a6c998: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x140a6c9b1: mov rsi, r10
    rsi = v2911;

    // 0x140a6c9c2: mov rax, rsi
    rax = v2928;

    // 0x140a6c9c8: mov rdi, rax
    rdi = v2939;

    // 0x140a6c9cb: mov r8, rdx
    r8 = v2940;

    // 0x140a6c9e1: mov rax, rcx
    rax = v2948;

    // 0x140a6c9ea: add rax, rdi
    rax = v2944;

    // 0x140a6ca1a: mov r8, rax
    r8 = v2976;

    // 0x140a6ca21: mov rcx, rax
    rcx = v2976;

    // 0x140a6ca5e: mov r10, rax
    r10 = v2976;

    // 0x140a6cae3: mov r8, qword ptr [rbp - 0x20]
    r8 = v2898;

    // 0x140a6cae7: imul r12, r8
    r12 = v3356;

    // 0x140a6cb0e: mov rdi, rdx
    rdi = v3401;

    // 0x140a6cb1e: mov rsi, qword ptr [r13 + 0xa8]
    rsi = v2315;

    // 0x140a6cb4f: mov rsi, qword ptr [r13]
    rsi = v2710;

    // 0x140a6cb5a: mov rsi, qword ptr [r13 + 8]
    rsi = v2048;

    // 0x140a6cb65: mov rsi, qword ptr [r13 + 0x30]
    rsi = v2050;

    // 0x140a6cb78: mov rsi, qword ptr [r13 + 0x88]
    rsi = v2058;

    // 0x140a6cb83: mov rbx, qword ptr [r13 + 0xc0]
    rbx = v2390;

    // 0x140a6cb91: mov rsi, qword ptr [r13 + 0xe8]
    rsi = v2051;

    // 0x140a6cb9c: mov rsi, qword ptr [r13 + 0xf8]
    rsi = v2053;

    // 0x140a6cbaa: mov rsi, qword ptr [r13 + 0x100]
    rsi = v2055;

    // 0x140a6cbb8: mov rsi, qword ptr [r13 + 0x120]
    rsi = v2057;

    // 0x140a6cbc6: mov rsi, qword ptr [r13 + 0x150]
    rsi = v2403;

    // 0x140a6cbd4: mov rsi, qword ptr [r13 + 0x158]
    rsi = v2059;

    // 0x140a6cbdf: mov rsi, qword ptr [r13 + 0x170]
    rsi = v2049;

    // 0x140a6cbfc: imul rcx, rdi
    rcx = v3453;

    // 0x140a6cc00: mov r10, rdi
    r10 = v3403;

    // 0x140a6cc1a: imul rax, qword ptr [rbp - 0x18]
    rax = v3705;

    // 0x140a6cc4d: imul rsi, r8
    rsi = v3747;

    // 0x140a6cca0: imul r8, r10
    r8 = v3797;

    // 0x140a6cca4: mov rcx, rdx
    rcx = v3717;

    // 0x140a6cca7: mov r10, rdx
    r10 = v3717;

    // 0x140a6cccf: mov r15, rcx
    r15 = v3857;

    // 0x140a6ccf8: mov r12, rcx
    r12 = v3857;

    // 0x140a6ccfb: mov rax, rcx
    rax = v3857;

    // 0x140a6ccfe: xor r12, rbx
    r12 = v3947;

    // 0x140a6cd05: mov rcx, r12
    rcx = v3971;

    // 0x140a6cd0c: mov r14, r12
    r14 = v3971;

    // 0x140a6cd2a: mov r12, rax
    r12 = v3962;

    // 0x140a6cd2d: xor r12, rbx
    r12 = v4018;

    // 0x140a6cd34: mov rcx, r12
    rcx = v4029;

    // 0x140a6cd3b: mov r10, r12
    r10 = v4029;

    // 0x140a6cd66: mov r13, rax
    r13 = v3962;

    // 0x140a6cd70: xor rax, r12
    rax = v4085;

    // 0x140a6cd77: mov rcx, rax
    rcx = v4107;

    // 0x140a6cd7e: mov r14, rax
    r14 = v4107;

    // 0x140a6cd9c: mov rax, r13
    rax = v4087;

    // 0x140a6cd9f: xor rax, rsi
    rax = v4154;

    // 0x140a6cda6: mov rcx, rax
    rcx = v4165;

    // 0x140a6cdad: mov r12, rax
    r12 = v4165;

    // 0x140a6cdf0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3759;

    // 0x140a6ce1b: mov r9, rax
    r9 = v4322;

    // 0x140a6ce1e: add rcx, rdi
    rcx = v4286;

    // 0x140a6ce21: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3543;

    // 0x140a6ce28: mov rax, rsi
    rax = v4266;

    // 0x140a6ce31: mov r13, qword ptr [rbp - 0x18]
    r13 = v2850;

    // 0x140a6ce35: imul rcx, r13
    rcx = v4330;

    // 0x140a6ce6a: mov r15, qword ptr [rbp - 0x20]
    r15 = v2898;

    // 0x140a6ce6e: imul rdx, r15
    rdx = v4411;

    // 0x140a6ce85: mov r8, rdx
    r8 = v4425;

    // 0x140a6cea2: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3816;

    // 0x140a6ceb6: mov r10, qword ptr [rbp - 0x30]
    r10 = v3403;

    // 0x140a6ceba: imul rax, r10
    rax = v4454;

    // 0x140a6ced9: add rsi, rdx
    rsi = v4515;

    // 0x140a6cee2: imul rsi, r13
    rsi = v4538;

    // 0x140a6cf1e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3414;

    // 0x140a6cf30: imul rax, r15
    rax = v4640;

    // 0x140a6cf62: mov r14, rdx
    r14 = v4689;

    // 0x140a6cf99: imul rcx, r10
    rcx = v4679;

    // 0x140a6cfb4: add rsi, r8
    rsi = v4787;

    // 0x140a6cfc0: mov rdi, r13
    rdi = v4358;

    // 0x140a6cfc3: imul rsi, r13
    rsi = v4799;

    // 0x140a6cfeb: mov r13, r11
    r13 = v2807;

    // 0x140a6cffe: imul rax, r15
    rax = v4886;

    // 0x140a6d022: imul rdx, r10
    rdx = v4925;

    // 0x140a6d026: mov r14, r10
    r14 = v4491;

    // 0x140a6d060: imul rsi, rdi
    rsi = v4966;

    // 0x140a6d078: mov r10, qword ptr [rbp - 0x90]
    r10 = v3491;

    // 0x140a6d07f: mov rdi, r10
    rdi = v5025;

    // 0x140a6d082: xor rdi, rsi
    rdi = t2;

    // 0x140a6d085: imul rdi, rsi
    rdi = t3;

    // 0x140a6d089: mov rcx, rdi
    rcx = v5036;

    // 0x140a6d08c: shr rcx, 0x3c
    rcx = t4;

    // 0x140a6d090: mov rax, rdi
    rax = v5036;

    // 0x140a6d093: shr rax, 0x20
    rax = t5;

    // 0x140a6d097: shr rax, cl
    rax = t6;

    // 0x140a6d0a4: mov r8, r10
    r8 = v5025;

    // 0x140a6d0a7: mov r9, r10
    r9 = v5025;

    // 0x140a6d0aa: xor r8, rdx
    r8 = t7;

    // 0x140a6d0ad: imul r8, rdx
    r8 = t8;

    // 0x140a6d0b1: mov rcx, r8
    rcx = v5078;

    // 0x140a6d0b4: shr rcx, 0x3c
    rcx = t9;

    // 0x140a6d0b8: mov r10, r8
    r10 = v5078;

    // 0x140a6d0bb: shr r10, 0x20
    r10 = t10;

    // 0x140a6d0bf: shr r10, cl
    r10 = t11;

    // 0x140a6d0c2: xor rax, rdi
    rax = t12;

    // 0x140a6d0c5: imul rax, rsi
    rax = t13;

    // 0x140a6d0c9: xor r10, r8
    r10 = t14;

    // 0x140a6d0cc: imul r10, rdx
    r10 = t15;

    // 0x140a6d0da: mov rdi, r9
    rdi = v5069;

    // 0x140a6d0dd: xor rdi, rdx
    rdi = t16;

    // 0x140a6d0e0: imul rdi, rdx
    rdi = t17;

    // 0x140a6d0e4: mov rcx, rdi
    rcx = v5140;

    // 0x140a6d0e7: shr rcx, 0x3c
    rcx = t18;

    // 0x140a6d0eb: mov rsi, rdi
    rsi = v5140;

    // 0x140a6d0ee: shr rsi, 0x20
    rsi = t19;

    // 0x140a6d0f2: shr rsi, cl
    rsi = t20;

    // 0x140a6d0f5: xor rsi, rdi
    rsi = t21;

    // 0x140a6d0f8: imul rsi, rdx
    rsi = t22;

    // 0x140a6d0fc: xor rsi, rax
    rsi = t23;

    // 0x140a6d109: mov rdi, r9
    rdi = v5069;

    // 0x140a6d10c: xor rdi, rdx
    rdi = t24;

    // 0x140a6d10f: imul rdi, rdx
    rdi = t25;

    // 0x140a6d113: mov rcx, rdi
    rcx = v5198;

    // 0x140a6d116: shr rcx, 0x3c
    rcx = t26;

    // 0x140a6d11a: mov r8, rdi
    r8 = v5198;

    // 0x140a6d11d: shr r8, 0x20
    r8 = t27;

    // 0x140a6d121: shr r8, cl
    r8 = t28;

    // 0x140a6d12e: xor rcx, rsi
    rcx = t29;

    // 0x140a6d131: xor r8, rdi
    r8 = t30;

    // 0x140a6d134: imul r8, rdx
    r8 = t31;

    // 0x140a6d138: xor r8, rax
    r8 = t32;

    // 0x140a6d145: xor rdx, r8
    rdx = t33;

    // 0x140a6d148: xor r10, rax
    r10 = t34;

    // 0x140a6d15c: add rsi, r10
    rsi = t35;

    // 0x140a6d161: or rdx, rcx
    rdx = t36;

    // 0x140a6d164: sete dil
    rdi = t37;

    // 0x140a6d172: mov r8, r9
    r8 = v5069;

    // 0x140a6d175: xor r8, rdx
    r8 = t38;

    // 0x140a6d178: imul r8, rdx
    r8 = t39;

    // 0x140a6d17c: mov rcx, r8
    rcx = v5318;

    // 0x140a6d17f: shr rcx, 0x3c
    rcx = t40;

    // 0x140a6d183: mov r10, r8
    r10 = v5318;

    // 0x140a6d186: shr r10, 0x20
    r10 = t41;

    // 0x140a6d18a: shr r10, cl
    r10 = t42;

    // 0x140a6d18d: xor r10, r8
    r10 = t43;

    // 0x140a6d190: imul r10, rdx
    r10 = t44;

    // 0x140a6d194: xor r10, rax
    r10 = t45;

    // 0x140a6d1ae: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4364;

    // 0x140a6d1bb: sete al
    rax = t46;

    // 0x140a6d1be: and eax, edi
    rax = t47;

    // 0x140a6d1c0: mov rbx, rax
    rbx = v5386;

    // 0x140a6d1d1: mov rdi, r9
    rdi = v5379;

    // 0x140a6d1d4: xor rdi, rdx
    rdi = v5406;

    // 0x140a6d1db: mov rcx, rdi
    rcx = v5417;

    // 0x140a6d1e2: mov rax, rdi
    rax = v5417;

    // 0x140a6d1f6: mov r10, r9
    r10 = v5379;

    // 0x140a6d1f9: xor r10, r8
    r10 = v5446;

    // 0x140a6d200: mov rcx, r10
    rcx = v5457;

    // 0x140a6d207: mov r11, r10
    r11 = v5457;

    // 0x140a6d239: mov r8, r9
    r8 = v5379;

    // 0x140a6d23c: xor r8, rdx
    r8 = v5524;

    // 0x140a6d243: mov rcx, r8
    rcx = v5535;

    // 0x140a6d24a: mov r10, r8
    r10 = v5535;

    // 0x140a6d26b: imul rsi, rbx
    rsi = t48;

    // 0x140a6d272: mov r11, r15
    r11 = v4419;

    // 0x140a6d286: sub rdx, rsi
    rdx = t49;

    // 0x140a6d289: imul rdx, rcx
    rdx = v5619;

    // 0x140a6d297: sete bl
    rbx = t50;

    // 0x140a6d2a4: mov r8, r9
    r8 = v5379;

    // 0x140a6d2a7: xor r8, rdi
    r8 = v5651;

    // 0x140a6d2ae: mov rcx, r8
    rcx = v5662;

    // 0x140a6d2b5: mov r10, r8
    r10 = v5662;

    // 0x140a6d2c6: mov r8, r15
    r8 = v4419;

    // 0x140a6d2f2: mov r11, rdi
    r11 = v5744;

    // 0x140a6d303: mov r8, r9
    r8 = v5379;

    // 0x140a6d306: xor r8, rdi
    r8 = v5764;

    // 0x140a6d30d: mov rcx, r8
    rcx = v5775;

    // 0x140a6d314: mov r10, r8
    r10 = v5775;

    // 0x140a6d328: add rdx, rsi
    rdx = t51;

    // 0x140a6d32b: sub r10, rdx
    r10 = t52;

    // 0x140a6d338: add rdi, r10
    rdi = t53;

    // 0x140a6d349: mov r10, qword ptr [rbp - 0x98]
    r10 = v3962;

    // 0x140a6d350: mov r8, r10
    r8 = v5854;

    // 0x140a6d353: xor r8, rax
    r8 = v5852;

    // 0x140a6d35a: mov rcx, r8
    rcx = v5865;

    // 0x140a6d361: mov rsi, r8
    rsi = v5865;

    // 0x140a6d36b: add rdi, rdx
    rdi = v5822;

    // 0x140a6d37f: mov r8, r10
    r8 = v5854;

    // 0x140a6d382: xor r8, rdx
    r8 = v5913;

    // 0x140a6d389: mov rcx, r8
    rcx = v5924;

    // 0x140a6d390: mov rax, r8
    rax = v5924;

    // 0x140a6d3b1: mov r11, rcx
    r11 = v5973;

    // 0x140a6d3c5: mov rsi, r10
    rsi = v5854;

    // 0x140a6d3c8: xor rsi, rdx
    rsi = v5993;

    // 0x140a6d3cf: mov rcx, rsi
    rcx = v6004;

    // 0x140a6d3d6: mov r8, rsi
    r8 = v6004;

    // 0x140a6d401: mov r8, r14
    r8 = v4937;

    // 0x140a6d411: sub rdx, rdi
    rdx = t54;

    // 0x140a6d41e: imul rdx, rcx
    rdx = v6084;

    // 0x140a6d422: mov rcx, r11
    rcx = v5980;

    // 0x140a6d428: sete bl
    rbx = t50;

    // 0x140a6d42b: and bl, r8b
    rbx = t50;

    // 0x140a6d438: mov r8, r10
    r8 = v5854;

    // 0x140a6d43b: mov r11, r10
    r11 = v5854;

    // 0x140a6d43e: xor r8, rsi
    r8 = v6127;

    // 0x140a6d445: mov rcx, r8
    rcx = v6140;

    // 0x140a6d44c: mov r10, r8
    r10 = v6140;

    // 0x140a6d48e: mov r8, r11
    r8 = v6131;

    // 0x140a6d491: xor r8, rsi
    r8 = v6220;

    // 0x140a6d498: mov rcx, r8
    rcx = v6231;

    // 0x140a6d49f: mov r10, r8
    r10 = v6231;

    // 0x140a6d4ba: mov rcx, r10
    rcx = v6271;

    // 0x140a6d4bd: sub rcx, rdi
    rcx = t55;

    // 0x140a6d4c0: sub rcx, rdx
    rcx = t56;

    // 0x140a6d4cd: add rax, rcx
    rax = t57;

    // 0x140a6d4da: mov r15, qword ptr [rbp - 0x60]
    r15 = v3621;

    // 0x140a6d4de: mov r11, r15
    r11 = v6319;

    // 0x140a6d4e1: xor r11, r8
    r11 = t58;

    // 0x140a6d4e4: imul r11, r8
    r11 = t59;

    // 0x140a6d4e8: mov rcx, r11
    rcx = v6330;

    // 0x140a6d4eb: shr rcx, 0x3c
    rcx = t60;

    // 0x140a6d4ef: mov r10, r11
    r10 = v6330;

    // 0x140a6d4f2: shr r10, 0x20
    r10 = t61;

    // 0x140a6d4f6: shr r10, cl
    r10 = t62;

    // 0x140a6d503: mov r14, r15
    r14 = v6319;

    // 0x140a6d506: xor r14, rbx
    r14 = t63;

    // 0x140a6d509: imul r14, rbx
    r14 = t64;

    // 0x140a6d50d: mov rcx, r14
    rcx = v6370;

    // 0x140a6d510: shr rcx, 0x3c
    rcx = t65;

    // 0x140a6d514: mov rsi, r14
    rsi = v6370;

    // 0x140a6d517: shr rsi, 0x20
    rsi = t66;

    // 0x140a6d51b: shr rsi, cl
    rsi = t67;

    // 0x140a6d51e: xor r10, r11
    r10 = t68;

    // 0x140a6d521: imul r10, r8
    r10 = t69;

    // 0x140a6d525: xor rsi, r14
    rsi = t70;

    // 0x140a6d528: imul rsi, rbx
    rsi = t71;

    // 0x140a6d52c: xor r10, rsi
    r10 = t72;

    // 0x140a6d539: xor r8, r10
    r8 = t73;

    // 0x140a6d546: mov r11, r15
    r11 = v6319;

    // 0x140a6d549: xor r11, r10
    r11 = t74;

    // 0x140a6d54c: imul r11, r10
    r11 = t75;

    // 0x140a6d550: mov rcx, r11
    rcx = v6448;

    // 0x140a6d553: shr rcx, 0x3c
    rcx = t76;

    // 0x140a6d557: mov rbx, r11
    rbx = v6448;

    // 0x140a6d55a: shr rbx, 0x20
    rbx = t77;

    // 0x140a6d55e: shr rbx, cl
    rbx = t78;

    // 0x140a6d561: xor rbx, r11
    rbx = t79;

    // 0x140a6d564: imul rbx, r10
    rbx = t80;

    // 0x140a6d568: xor rbx, rsi
    rbx = t81;

    // 0x140a6d575: xor r10, rbx
    r10 = t82;

    // 0x140a6d582: mov rbx, r15
    rbx = v6319;

    // 0x140a6d585: xor rbx, r11
    rbx = t83;

    // 0x140a6d588: imul rbx, r11
    rbx = t84;

    // 0x140a6d58c: mov rcx, rbx
    rcx = v6515;

    // 0x140a6d58f: shr rcx, 0x3c
    rcx = t85;

    // 0x140a6d593: mov r14, rbx
    r14 = v6515;

    // 0x140a6d596: shr r14, 0x20
    r14 = t86;

    // 0x140a6d59a: shr r14, cl
    r14 = t87;

    // 0x140a6d59d: or r10, r8
    r10 = t88;

    // 0x140a6d5a0: xor r14, rbx
    r14 = t89;

    // 0x140a6d5a3: imul r14, r11
    r14 = t90;

    // 0x140a6d5a7: xor r14, rsi
    r14 = t91;

    // 0x140a6d5b4: xor rcx, r14
    rcx = t92;

    // 0x140a6d5bb: mov r11, qword ptr [rbp - 0x18]
    r11 = v2850;

    // 0x140a6d5c5: lea rsi, [rdi + rdx]
    rsi = t93;

    // 0x140a6d5c9: add rsi, rax
    rsi = v6593;

    // 0x140a6d5d6: sub r8, rsi
    r8 = t94;

    // 0x140a6d5dc: imul r8, rbx
    r8 = v6605;

    // 0x140a6d5e4: or rcx, r10
    rcx = t95;

    // 0x140a6d5e7: sete cl
    rcx = t96;

    // 0x140a6d5ea: mov r10, qword ptr [rbp - 0x58]
    r10 = v4328;

    // 0x140a6d5ee: or r10b, cl
    r10 = t97;

    // 0x140a6d5f1: movzx ecx, r10b
    rcx = t98;

    // 0x140a6d5f5: and ecx, r11d
    rcx = t99;

    // 0x140a6d5f8: mov r10, rcx
    r10 = v6653;

    // 0x140a6d5fb: add rsi, r8
    rsi = t100;

    // 0x140a6d608: sub rcx, rsi
    rcx = t101;

    // 0x140a6d60b: add rdi, qword ptr [rbp - 0xd0]
    rdi = t102;

    // 0x140a6d612: add rdi, rdx
    rdi = t103;

    // 0x140a6d615: add rdi, rax
    rdi = v6688;

    // 0x140a6d618: add rdi, r8
    rdi = t104;

    // 0x140a6d625: add rax, rdi
    rax = t105;

    // 0x140a6d628: imul rcx, r10
    rcx = t106;

    // 0x140a6d62c: mov r11, r10
    r11 = v6660;

    // 0x140a6d633: add rax, rcx
    rax = t107;

    // 0x140a6d646: mov rax, r9
    rax = v5379;

    // 0x140a6d64c: mov r10, qword ptr [rbp - 0x90]
    r10 = v3491;

    // 0x140a6d653: mov r8, r10
    r8 = v6784;

    // 0x140a6d656: sub r8, rax
    r8 = v6786;

    // 0x140a6d659: mov rsi, r8
    rsi = v6788;

    // 0x140a6d65c: imul rsi, qword ptr [rbp - 0x10]
    rsi = t108;

    // 0x140a6d661: add rax, rsi
    rax = v6798;

    // 0x140a6d664: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5744;

    // 0x140a6d668: or rcx, qword ptr [rbp - 0x38]
    rcx = v5599;

    // 0x140a6d66c: mov rdi, rcx
    rdi = v6812;

    // 0x140a6d67c: mov rdx, r9
    rdx = v5379;

    // 0x140a6d689: sub rdx, rax
    rdx = t109;

    // 0x140a6d68c: imul rdx, rdi
    rdx = v6869;

    // 0x140a6d690: add rsi, rdx
    rsi = t110;

    // 0x140a6d693: sub r8, rsi
    r8 = t111;

    // 0x140a6d6a6: mov rsi, r9
    rsi = v5379;

    // 0x140a6d6ac: sub rsi, rax
    rsi = t109;

    // 0x140a6d6bb: sub r9, rax
    r9 = t109;

    // 0x140a6d6be: add rax, rdx
    rax = t112;

    // 0x140a6d6c1: sub rsi, rdx
    rsi = t113;

    // 0x140a6d6c4: sub r9, rdx
    r9 = t114;

    // 0x140a6d6c7: mov r15, qword ptr [rbp - 0x88]
    r15 = v6092;

    // 0x140a6d6ce: imul rsi, r15
    rsi = v6982;

    // 0x140a6d6d2: add rax, rsi
    rax = t115;

    // 0x140a6d6d5: sub r8, rsi
    r8 = t116;

    // 0x140a6d6d8: sub r9, rsi
    r9 = t117;

    // 0x140a6d6db: mov rcx, r8
    rcx = v7012;

    // 0x140a6d6e6: add rax, rcx
    rax = v7004;

    // 0x140a6d6e9: sub r9, rcx
    r9 = v7020;

    // 0x140a6d6ec: sub r8, rcx
    r8 = v7012;

    // 0x140a6d6ef: imul r9, rbx
    r9 = v7053;

    // 0x140a6d6f3: add rax, r9
    rax = t118;

    // 0x140a6d6f6: sub r8, r9
    r8 = t119;

    // 0x140a6d6f9: imul r8, r11
    r8 = t120;

    // 0x140a6d6fd: add r8, rax
    r8 = t121;

    // 0x140a6d707: mov rdi, r10
    rdi = v6784;

    // 0x140a6d70a: mov ecx, edi
    rcx = t122;

    // 0x140a6d70c: and ecx, 0xebab89
    rcx = t123;

    // 0x140a6d712: add ecx, ecx
    rcx = t124;

    // 0x140a6d719: lea ebx, [r10 + rdx]
    rbx = t125;

    // 0x140a6d723: and ebx, r13d
    rbx = t126;

    // 0x140a6d726: neg ecx
    rcx = t127;

    // 0x140a6d728: lea eax, [r10 + rcx]
    rax = t128;

    // 0x140a6d72c: add eax, 0x1ebab89
    rax = t129;

    // 0x140a6d731: and eax, r13d
    rax = t130;

    // 0x140a6d734: mov rsi, r10
    rsi = v6784;

    // 0x140a6d737: shr rsi, 0x19
    rsi = t131;

    // 0x140a6d73b: mov rcx, r10
    rcx = v6784;

    // 0x140a6d73e: mov r14, r10
    r14 = v6784;

    // 0x140a6d741: shr rcx, 0x18
    rcx = t132;

    // 0x140a6d745: and ecx, 0xa5b06d
    rcx = t133;

    // 0x140a6d74f: setb dil
    rdi = t134;

    // 0x140a6d757: seta dl
    rdx = t135;

    // 0x140a6d75a: add esi, edi
    rsi = t136;

    // 0x140a6d762: lea r10d, [rsi + r11]
    r10 = t137;

    // 0x140a6d766: mov r8d, r10d
    r8 = t137;

    // 0x140a6d769: sub r10d, ecx
    r10 = t138;

    // 0x140a6d76c: sub r10d, edx
    r10 = t139;

    // 0x140a6d76f: mov r9d, r10d
    r9 = t139;

    // 0x140a6d772: shl r10, 0x19
    r10 = t140;

    // 0x140a6d776: or rax, r10
    rax = t141;

    // 0x140a6d779: and r8d, r13d
    r8 = t142;

    // 0x140a6d77c: and r9d, r13d
    r9 = t143;

    // 0x140a6d77f: mov rbx, r14
    rbx = v7189;

    // 0x140a6d782: mov r10, r14
    r10 = v7189;

    // 0x140a6d785: shr r10, 0x32
    r10 = t144;

    // 0x140a6d789: shr rbx, 0x31
    rbx = t145;

    // 0x140a6d78d: and ebx, 0x3630
    rbx = t146;

    // 0x140a6d799: setb r14b
    r14 = t147;

    // 0x140a6d7a6: sete r11b
    r11 = t148;

    // 0x140a6d7aa: and r11d, edi
    r11 = t149;

    // 0x140a6d7ad: or r11d, r14d
    r11 = t150;

    // 0x140a6d7b0: add ecx, edx
    rcx = t151;

    // 0x140a6d7b2: neg ecx
    rcx = t152;

    // 0x140a6d7bc: sete sil
    rsi = t153;

    // 0x140a6d7c0: and esi, edx
    rsi = t154;

    // 0x140a6d7c7: seta cl
    rcx = t155;

    // 0x140a6d7ca: or ecx, esi
    rcx = t156;

    // 0x140a6d7cc: or ecx, ebx
    rcx = t157;

    // 0x140a6d7ce: add r11d, r10d
    r11 = t158;

    // 0x140a6d7d1: sub r11d, ecx
    r11 = t159;

    // 0x140a6d7d4: add r11d, 0x1b18
    r11 = t160;

    // 0x140a6d7db: shl r11, 0x32
    r11 = t161;

    // 0x140a6d7e9: and rax, rcx
    rax = t162;

    // 0x140a6d7ec: or rax, r11
    rax = t163;

    // 0x140a6d7ef: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3504;

    // 0x140a6d7f6: sub rcx, rax
    rcx = t164;

    // 0x140a6d7f9: mov rsi, rax
    rsi = v7499;

    // 0x140a6d803: mov rdx, rcx
    rdx = v7508;

    // 0x140a6d806: mov rax, rcx
    rax = v7508;

    // 0x140a6d809: imul rdx, qword ptr [rbp - 0x10]
    rdx = t165;

    // 0x140a6d80e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3621;

    // 0x140a6d812: sub rcx, rsi
    rcx = t166;

    // 0x140a6d819: sub rcx, rdx
    rcx = t167;

    // 0x140a6d81c: sub rax, rdx
    rax = t168;

    // 0x140a6d81f: add rdx, rsi
    rdx = t169;

    // 0x140a6d822: mov r14, qword ptr [rbp - 0x38]
    r14 = v5599;

    // 0x140a6d826: or r14, r15
    r14 = v7582;

    // 0x140a6d829: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5744;

    // 0x140a6d82d: or rsi, r14
    rsi = v7584;

    // 0x140a6d830: imul rsi, rcx
    rsi = v7558;

    // 0x140a6d834: add rdx, rsi
    rdx = t170;

    // 0x140a6d837: sub rax, rsi
    rax = t171;

    // 0x140a6d83a: sub rcx, rsi
    rcx = t172;

    // 0x140a6d83d: mov rsi, rax
    rsi = v7612;

    // 0x140a6d844: add rdx, rsi
    rdx = v7604;

    // 0x140a6d847: sub rcx, rsi
    rcx = v7620;

    // 0x140a6d84a: sub rax, rsi
    rax = v7612;

    // 0x140a6d84d: mov r12, qword ptr [rbp - 0x30]
    r12 = v6613;

    // 0x140a6d851: imul rcx, r12
    rcx = v7642;

    // 0x140a6d855: add rdx, rcx
    rdx = t173;

    // 0x140a6d858: sub rax, rcx
    rax = t174;

    // 0x140a6d865: mov r11, qword ptr [rbp - 0x68]
    r11 = v3647;

    // 0x140a6d869: mov r8, r11
    r8 = v7682;

    // 0x140a6d86c: xor r8, rdi
    r8 = v7680;

    // 0x140a6d873: mov rcx, r8
    rcx = v7693;

    // 0x140a6d87a: mov rsi, r8
    rsi = v7693;

    // 0x140a6d884: mov r15, qword ptr [rbp - 0x18]
    r15 = v6660;

    // 0x140a6d888: imul rax, r15
    rax = t175;

    // 0x140a6d88c: add rax, rdx
    rax = t176;

    // 0x140a6d8a7: mov r8, r11
    r8 = v7682;

    // 0x140a6d8aa: xor r8, rdi
    r8 = v7758;

    // 0x140a6d8b1: mov rcx, r8
    rcx = v7769;

    // 0x140a6d8b8: mov rdx, r8
    rdx = v7769;

    // 0x140a6d8d6: mov r8, r11
    r8 = v7682;

    // 0x140a6d8d9: xor r8, rdi
    r8 = v7816;

    // 0x140a6d8e0: mov rcx, r8
    rcx = v7827;

    // 0x140a6d8e7: mov r9, r8
    r9 = v7827;

    // 0x140a6d915: mov rax, qword ptr [rbp - 0xb0]
    rax = v4874;

    // 0x140a6d924: movzx edi, byte ptr [rbp - 0xc0]
    rdi = t177;

    // 0x140a6d92b: sub edi, esi
    rdi = t178;

    // 0x140a6d92d: add edi, 0x8b9db40f
    rdi = t179;

    // 0x140a6d933: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3595;

    // 0x140a6d93a: mov ebx, r8d
    rbx = t180;

    // 0x140a6d93d: shr ebx, 0x1f
    rbx = t181;

    // 0x140a6d954: mov r10, r11
    r10 = v7682;

    // 0x140a6d957: xor r10, r9
    r10 = v7953;

    // 0x140a6d95e: mov rcx, r10
    rcx = v7964;

    // 0x140a6d961: mov r11, r10
    r11 = v7964;

    // 0x140a6d96c: shr r10, cl
    r10 = v7979;

    // 0x140a6d98e: or edx, ebx
    rdx = t181;

    // 0x140a6d990: imul edx, edi
    rdx = t182;

    // 0x140a6d993: lea ecx, [rsi + rdx]
    rcx = t183;

    // 0x140a6d996: add ecx, 0x74624bf1
    rcx = t184;

    // 0x140a6d9a6: imul rsi, rcx
    rsi = t185;

    // 0x140a6d9aa: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3517;

    // 0x140a6d9ae: sub rcx, rdx
    rcx = t186;

    // 0x140a6d9b1: imul rcx, r12
    rcx = v8069;

    // 0x140a6d9b5: sub rsi, rdx
    rsi = t187;

    // 0x140a6d9b8: add rdx, rcx
    rdx = t188;

    // 0x140a6d9bb: sub rsi, rcx
    rsi = t189;

    // 0x140a6d9be: imul rsi, r15
    rsi = t190;

    // 0x140a6d9c2: add rsi, rdx
    rsi = t191;

    // 0x140a6d9c9: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3634;

    // 0x140a6d9d0: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2794;

    // 0x140a6d9d4: sub rsi, rdx
    rsi = t192;

    // 0x140a6d9d7: mov r8, qword ptr [rbp - 0x28]
    r8 = v6213;

    // 0x140a6d9db: mov rcx, r8
    rcx = v8140;

    // 0x140a6d9de: mov r11, qword ptr [rbp - 0x10]
    r11 = v5386;

    // 0x140a6d9e2: or rcx, r11
    rcx = v8144;

    // 0x140a6d9e5: or rcx, r14
    rcx = t193;

    // 0x140a6d9e8: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5744;

    // 0x140a6d9ec: or rcx, rdi
    rcx = v8153;

    // 0x140a6d9ef: imul rcx, rsi
    rcx = t194;

    // 0x140a6d9f3: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3962;

    // 0x140a6d9fa: sub rsi, rdx
    rsi = t195;

    // 0x140a6d9fd: sub rsi, rcx
    rsi = t196;

    // 0x140a6da00: add rcx, rdx
    rcx = t197;

    // 0x140a6da03: mov rdx, r15
    rdx = v7722;

    // 0x140a6da06: or rdx, r12
    rdx = t198;

    // 0x140a6da10: imul rsi, rdx
    rsi = t199;

    // 0x140a6da14: add rsi, rcx
    rsi = t200;

    // 0x140a6da28: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3530;

    // 0x140a6da2c: sub rdx, rcx
    rdx = t201;

    // 0x140a6da39: add rsi, rdx
    rsi = t202;

    // 0x140a6da4c: or r14, r8
    r14 = v8281;

    // 0x140a6da4f: or r14, r15
    r14 = t203;

    // 0x140a6da52: or r14, rdi
    r14 = v8295;

    // 0x140a6da55: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4617;

    // 0x140a6da59: imul rcx, r14
    rcx = t204;

    // 0x140a6da5d: or r14, r11
    r14 = t205;

    // 0x140a6da67: imul rsi, r14
    rsi = t206;

    // 0x140a6da6b: add rax, rsi
    rax = t207;

    // 0x140a6da72: add rcx, qword ptr [rbp - 0x120]
    rcx = t208;

    // 0x140a6da7d: mov r15, qword ptr [rbp - 0xd8]
    r15 = v5379;

    // 0x140a6da8a: mov r8, r15
    r8 = v8375;

    // 0x140a6dad7: or r12, r10
    r12 = v8491;

    // 0x140a6db25: or r12, r8
    r12 = v8641;

    // 0x140a6db2b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3530;

    // 0x140a6db2f: or eax, ecx
    rax = t209;

    // 0x140a6db31: lea r8d, [r15 + rcx]
    r8 = t210;

    // 0x140a6db35: mov edi, r8d
    rdi = t210;

    // 0x140a6db3b: mov r13, qword ptr [rbp - 0x50]
    r13 = v3556;

    // 0x140a6db3f: sub r13, r12
    r13 = v8680;

    // 0x140a6db46: imul r13, r11
    r13 = t211;

    // 0x140a6db4a: add r12, r13
    r12 = v8701;

    // 0x140a6db57: and edi, eax
    rdi = t212;

    // 0x140a6db61: mov r10, rcx
    r10 = v8657;

    // 0x140a6db64: shr rcx, 0x1d
    rcx = t213;

    // 0x140a6db68: mov rsi, r15
    rsi = v8375;

    // 0x140a6db75: lea r9d, [rsi + rcx]
    r9 = t214;

    // 0x140a6db79: or esi, ecx
    rsi = t215;

    // 0x140a6db7f: seta al
    rax = t216;

    // 0x140a6db87: seta dl
    rdx = t217;

    // 0x140a6db8a: add r9d, eax
    r9 = t218;

    // 0x140a6db8d: mov edi, r9d
    rdi = t218;

    // 0x140a6db90: and edi, ebx
    rdi = t219;

    // 0x140a6db92: sub r9d, esi
    r9 = t220;

    // 0x140a6db95: sub r9d, edx
    r9 = t221;

    // 0x140a6db98: and ebx, r9d
    rbx = t222;

    // 0x140a6db9b: shl r9, 0x1d
    r9 = t223;

    // 0x140a6db9f: or r8, r9
    r8 = v8858;

    // 0x140a6dba2: mov r9, r10
    r9 = v8741;

    // 0x140a6dba5: shr r9, 0x3a
    r9 = t224;

    // 0x140a6dba9: mov r11, r15
    r11 = v8375;

    // 0x140a6dbb3: or r10b, r9b
    r10 = t225;

    // 0x140a6dbb9: seta r14b
    r14 = t226;

    // 0x140a6dbbd: add ecx, eax
    rcx = t227;

    // 0x140a6dbc5: sete cl
    rcx = t228;

    // 0x140a6dbc8: and al, cl
    rax = t229;

    // 0x140a6dbca: or al, r14b
    rax = t230;

    // 0x140a6dbcf: seta cl
    rcx = t231;

    // 0x140a6dbdc: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4566;

    // 0x140a6dbe8: add esi, edx
    rsi = t232;

    // 0x140a6dbea: neg esi
    rsi = t233;

    // 0x140a6dbf2: sete sil
    rsi = t234;

    // 0x140a6dbf6: add r11b, r9b
    r11 = t225;

    // 0x140a6dbf9: add r11b, al
    r11 = t235;

    // 0x140a6dbfc: and dl, sil
    rdx = t236;

    // 0x140a6dbff: or dl, cl
    rdx = t237;

    // 0x140a6dc01: add dl, r10b
    rdx = t238;

    // 0x140a6dc04: sub r11b, dl
    r11 = t239;

    // 0x140a6dc11: and r8, rax
    r8 = t240;

    // 0x140a6dc14: movzx eax, r11b
    rax = t241;

    // 0x140a6dc18: shl rax, 0x3a
    rax = t242;

    // 0x140a6dc1c: sub r8, r12
    r8 = t243;

    // 0x140a6dc1f: add r8, rax
    r8 = t244;

    // 0x140a6dc22: mov rcx, r15
    rcx = v8375;

    // 0x140a6dc25: mov rax, r15
    rax = v8375;

    // 0x140a6dc28: mov r15, qword ptr [rbp - 0x48]
    r15 = v3530;

    // 0x140a6dc2c: or rax, r15
    rax = v9081;

    // 0x140a6dc2f: lea rdx, [rcx + r15]
    rdx = v9081;

    // 0x140a6dc33: mov rsi, rdx
    rsi = v9090;

    // 0x140a6dc36: sub rsi, rax
    rsi = t245;

    // 0x140a6dc39: imul r8, qword ptr [rbp - 0x58]
    r8 = v9069;

    // 0x140a6dc48: mov r11, rcx
    r11 = v9077;

    // 0x140a6dc4e: mov rdi, rdx
    rdi = v9090;

    // 0x140a6dc51: and rdi, rax
    rdi = t246;

    // 0x140a6dc54: mov r9, r15
    r9 = v9081;

    // 0x140a6dc57: shr r9, 0x29
    r9 = t247;

    // 0x140a6dc5b: mov r10, rcx
    r10 = v9077;

    // 0x140a6dc65: or ebx, r9d
    rbx = t248;

    // 0x140a6dc6b: adc r10d, r9d
    r10 = t249;

    // 0x140a6dc6e: and rax, rsi
    rax = t250;

    // 0x140a6dc74: sbb r10d, ebx
    r10 = t251;

    // 0x140a6dc77: shl r10, 0x29
    r10 = t252;

    // 0x140a6dc7b: sub rax, r12
    rax = t253;

    // 0x140a6dc7e: add rax, r10
    rax = t254;

    // 0x140a6dc81: add r13, r8
    r13 = t255;

    // 0x140a6dc84: mov r14, qword ptr [rbp - 0x50]
    r14 = v8682;

    // 0x140a6dc88: sub r14, r13
    r14 = t256;

    // 0x140a6dc8b: sub rax, r8
    rax = t257;

    // 0x140a6dc8e: mov r13, qword ptr [rbp - 0x88]
    r13 = v6092;

    // 0x140a6dc95: imul rax, r13
    rax = v9236;

    // 0x140a6dc99: lea rdi, [r12 + r8]
    rdi = t258;

    // 0x140a6dc9d: add rdi, rax
    rdi = t259;

    // 0x140a6dca0: sub r14, rax
    r14 = t260;

    // 0x140a6dca3: mov r11, r14
    r11 = v9260;

    // 0x140a6dcab: add rdi, r11
    rdi = v9252;

    // 0x140a6dcae: mov r9, rcx
    r9 = v9077;

    // 0x140a6dcbe: and rdx, r10
    rdx = t261;

    // 0x140a6dcc5: shr r15, 0x23
    r15 = t262;

    // 0x140a6dccb: or ebx, r15d
    rbx = t263;

    // 0x140a6dcd1: adc ecx, r15d
    rcx = t264;

    // 0x140a6dcd4: and rsi, r10
    rsi = t265;

    // 0x140a6dcda: sbb ecx, ebx
    rcx = t266;

    // 0x140a6dce6: mov r9, qword ptr [rbp - 0x148]
    r9 = v4837;

    // 0x140a6dced: mov r10, qword ptr [rbp - 0x138]
    r10 = v5004;

    // 0x140a6dcf8: sub rsi, r12
    rsi = t267;

    // 0x140a6dcfb: shl rcx, 0x23
    rcx = t268;

    // 0x140a6dcff: add rsi, rcx
    rsi = t269;

    // 0x140a6dd02: sub rsi, r8
    rsi = t270;

    // 0x140a6dd05: sub rsi, rax
    rsi = t271;

    // 0x140a6dd08: sub rsi, r11
    rsi = v9413;

    // 0x140a6dd0b: mov rax, r14
    rax = v9260;

    // 0x140a6dd0e: sub rax, r11
    rax = v9429;

    // 0x140a6dd11: mov r10, qword ptr [rbp - 0x30]
    r10 = v6613;

    // 0x140a6dd15: imul rsi, r10
    rsi = v9421;

    // 0x140a6dd19: add rdi, rsi
    rdi = t272;

    // 0x140a6dd1c: sub rax, rsi
    rax = t273;

    // 0x140a6dd1f: mov r11, qword ptr [rbp - 0x18]
    r11 = v6660;

    // 0x140a6dd23: imul rax, r11
    rax = t274;

    // 0x140a6dd27: add rax, rdi
    rax = t275;

    // 0x140a6dd38: mov rax, qword ptr [rbp - 0x178]
    rax = v2911;

    // 0x140a6dd5f: mov rax, qword ptr [rbp - 0x158]
    rax = v3336;

    // 0x140a6dd66: add rax, rdx
    rax = v9506;

    // 0x140a6dd69: mov r15, qword ptr [rbp - 0x58]
    r15 = v6812;

    // 0x140a6dd6d: imul rax, r15
    rax = v9508;

    // 0x140a6dd71: add rcx, rax
    rcx = v9518;

    // 0x140a6dd7a: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3569;

    // 0x140a6dd81: movzx edi, r9b
    rdi = t276;

    // 0x140a6dd8f: imul rax, rdi
    rax = t277;

    // 0x140a6dd93: add rdi, rdx
    rdi = t278;

    // 0x140a6dd96: add rax, rdx
    rax = t279;

    // 0x140a6dd99: mov r14, qword ptr [rbp - 0x28]
    r14 = v6213;

    // 0x140a6dd9d: mov r8, r14
    r8 = v9574;

    // 0x140a6dda0: or r8, r13
    r8 = v9244;

    // 0x140a6dda3: imul rsi, r8
    rsi = v9530;

    // 0x140a6ddaa: sub rdi, rsi
    rdi = t280;

    // 0x140a6ddad: sub rax, rsi
    rax = t281;

    // 0x140a6ddb0: imul rdi, r10
    rdi = v9597;

    // 0x140a6ddb4: add rcx, rdi
    rcx = v9613;

    // 0x140a6ddb7: sub rax, rdi
    rax = t282;

    // 0x140a6ddba: imul rax, r11
    rax = t283;

    // 0x140a6ddbe: add rax, rcx
    rax = t284;

    // 0x140a6ddc1: mov rdi, qword ptr [rbp - 0x108]
    rdi = v6189;

    // 0x140a6ddcf: mov r12b, byte ptr [rbp - 1]
    r12 = t285;

    // 0x140a6ddd3: mov ecx, r12d
    rcx = t286;

    // 0x140a6ddd6: mov bl, byte ptr [rbp - 2]
    rbx = t287;

    // 0x140a6ddd9: or cl, bl
    rcx = t288;

    // 0x140a6ddea: setne cl
    rcx = t289;

    // 0x140a6dded: or cl, bl
    rcx = t289;

    // 0x140a6ddfb: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v8201;

    // 0x140a6de02: or rcx, rsi
    rcx = v9722;

    // 0x140a6de0f: imul rdi, rcx
    rdi = t290;

    // 0x140a6de1d: add rcx, rdi
    rcx = t291;

    // 0x140a6de20: imul rcx, r9
    rcx = t292;

    // 0x140a6de35: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3595;

    // 0x140a6de3c: mov r11, qword ptr [rbp - 0x98]
    r11 = v3962;

    // 0x140a6de43: sub r9, r11
    r9 = v9760;

    // 0x140a6de46: or rdx, r14
    rdx = v9574;

    // 0x140a6de49: or rdx, rsi
    rdx = v9722;

    // 0x140a6de4c: imul rdx, r9
    rdx = t293;

    // 0x140a6de50: mov rbx, qword ptr [rbp - 0x168]
    rbx = v3582;

    // 0x140a6de57: sub rbx, rdi
    rbx = t294;

    // 0x140a6de64: add rbx, r9
    rbx = t295;

    // 0x140a6de67: mov r10, rbx
    r10 = v9802;

    // 0x140a6de6a: imul r10, qword ptr [rbp - 0x10]
    r10 = t296;

    // 0x140a6de6f: add rdx, r11
    rdx = v9786;

    // 0x140a6de72: sub r11, r10
    r11 = t297;

    // 0x140a6de75: sub r11, rdi
    r11 = t298;

    // 0x140a6de78: add r11, r9
    r11 = t299;

    // 0x140a6de7b: imul r11, r15
    r11 = v9840;

    // 0x140a6de7f: or r8, rsi
    r8 = t300;

    // 0x140a6de82: sub rbx, r10
    rbx = t301;

    // 0x140a6de85: sub rbx, r11
    rbx = t302;

    // 0x140a6de88: imul rbx, r8
    rbx = t303;

    // 0x140a6de8c: add r10, rdi
    r10 = t304;

    // 0x140a6de8f: add r10, r11
    r10 = t305;

    // 0x140a6de9c: add rdi, r10
    rdi = t306;

    // 0x140a6de9f: add rdi, rbx
    rdi = t307;

    // 0x140a6dea2: mov r13, qword ptr [rbp - 0x170]
    r13 = v3608;

    // 0x140a6dea9: mov r9, qword ptr [rbp - 0x90]
    r9 = v3491;

    // 0x140a6deb0: sub r13, r9
    r13 = t308;

    // 0x140a6deb3: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v8315;

    // 0x140a6deba: imul r13, rsi
    r13 = t309;

    // 0x140a6debe: add r13, r9
    r13 = t310;

    // 0x140a6dec1: imul rsi, qword ptr [rbp - 0x60]
    rsi = t311;

    // 0x140a6dec6: add rsi, qword ptr [rbp - 0xf0]
    rsi = t312;

    // 0x140a6decd: mov r9, rsi
    r9 = v9943;

    // 0x140a6ded0: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3634;

    // 0x140a6ded7: mov r14, qword ptr [rbp - 0x70]
    r14 = v8955;

    // 0x140a6dedb: sub rsi, r14
    rsi = v9953;

    // 0x140a6dede: mov bl, byte ptr [rbp - 4]
    rbx = t313;

    // 0x140a6dee1: mov r10d, r12d
    r10 = t314;

    // 0x140a6dee4: or bl, r12b
    rbx = t315;

    // 0x140a6dee7: mov r8b, byte ptr [rbp - 3]
    r8 = t316;

    // 0x140a6deeb: or r10b, r8b
    r10 = t317;

    // 0x140a6deee: mov r11, qword ptr [rbp - 0x130]
    r11 = v5720;

    // 0x140a6defc: mov r12, qword ptr [rbp - 0x160]
    r12 = v2792;

    // 0x140a6df03: mov r11, qword ptr [rbp - 0x100]
    r11 = v6739;

    // 0x140a6df0e: mov r15, qword ptr [rbp - 0xf8]
    r15 = v7093;

    // 0x140a6df1a: mov r15, qword ptr [rbp - 0xa0]
    r15 = v7728;

    // 0x140a6df26: mov r15, qword ptr [rbp - 0x78]
    r15 = v8109;

    // 0x140a6df2f: mov r15, qword ptr [rbp - 0x80]
    r15 = v8223;

    // 0x140a6df38: mov r15, qword ptr [rbp - 0x68]
    r15 = v8337;

    // 0x140a6df44: mov r15, qword ptr [rbp - 0x40]
    r15 = v8356;

    // 0x140a6df50: mov r15, qword ptr [rbp - 0x50]
    r15 = v9467;

    // 0x140a6df8c: setne al
    rax = t318;

    // 0x140a6df96: or al, r8b
    rax = t318;

    // 0x140a6df99: mov r9, qword ptr [rbp - 0x10]
    r9 = v5386;

    // 0x140a6dfa5: mov r8, qword ptr [rbp - 0x28]
    r8 = v6213;

    // 0x140a6dfb1: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6660;

    // 0x140a6dfb5: or ecx, ebx
    rcx = t99;

    // 0x140a6dfb7: imul rcx, rsi
    rcx = t319;

    // 0x140a6dfbb: add rcx, r14
    rcx = v10230;

    // 0x140a6dfc6: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3478;

    // 0x140a6dfcd: mov rdx, qword ptr [rbp - 0x150]
    rdx = v5263;

    // 0x140a6dfd4: lea rax, [rsi + rdx]
    rax = t320;

    // 0x140a6dfe2: sub rcx, rax
    rcx = t321;

    // 0x140a6dfe9: add rdx, rcx
    rdx = v10255;

    // 0x140a6dfec: mov rdi, rdx
    rdi = v10273;

    // 0x140a6dff9: sub rdx, rdi
    rdx = t322;

    // 0x140a6dffc: add rcx, rax
    rcx = v10257;

    // 0x140a6e009: add rax, rcx
    rax = t323;

    // 0x140a6e00c: imul rdx, rbx
    rdx = t324;

    // 0x140a6e010: add rax, rdx
    rax = t325;

    // 0x140a6e048: imul r10, r9
    r10 = t326;

    // 0x140a6e056: add rax, r10
    rax = t327;

    // 0x140a6e059: imul rax, qword ptr [rbp - 0x38]
    rax = v10379;

    // 0x140a6e05e: sub r10, rax
    r10 = t328;

    // 0x140a6e06b: add rcx, r10
    rcx = t329;

    // 0x140a6e073: sub r10, rcx
    r10 = v10391;

    // 0x140a6e080: add rdx, r10
    rdx = t330;

    // 0x140a6e083: imul rdx, qword ptr [rbp - 0x88]
    rdx = v10423;

    // 0x140a6e08b: sub r10, rdx
    r10 = t331;

    // 0x140a6e098: add rsi, r10
    rsi = t332;

    // 0x140a6e09f: sub r10, rsi
    r10 = v10435;

    // 0x140a6e0ac: add rdi, r10
    rdi = t333;

    // 0x140a6e0af: imul rdi, qword ptr [rbp - 0x30]
    rdi = v10467;

    // 0x140a6e0be: imul r9, r8
    r9 = t334;

    // 0x140a6e0c2: sub r10, rdi
    r10 = t335;

    // 0x140a6e0c5: add r10, r8
    r10 = t336;

    // 0x140a6e0c8: imul r10, rbx
    r10 = t337;

    // 0x140a6e0cc: add r9, qword ptr [rbp - 0xa8]
    r9 = t338;

    // 0x140a6e0d3: add r9, rax
    r9 = t339;

    // 0x140a6e0d6: add r9, rcx
    r9 = v10513;

    // 0x140a6e0d9: add r9, rdx
    r9 = t340;

    // 0x140a6e0dc: add r9, rsi
    r9 = v10529;

    // 0x140a6e0df: add r9, rdi
    r9 = t341;

    // 0x140a6e0e2: add r9, r10
    r9 = t342;

    // 0x140a6e0e5: add r9, r11
    r9 = t343;

    // 0x140a6e0f2: add rax, r9
    rax = t344;

    // 0x140a6e0fc: pop rbp
    rbp = v2057;

    // 0x1403d1200: mov rsp, r12
    rsp = v9995;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10010;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10023;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10036;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10049;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10062;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10088;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9637;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9747;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9905;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9816;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9931;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9951;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10234;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10611;

    // 0x14014ff7b: mov rax, rcx
    rax = v10605;

    // 0x14014ff88: mov r10, rsi
    r10 = v10739;

    // 0x14014ff8b: imul r10, r8
    r10 = t345;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10747;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t346;

    // 0x14014ff96: mov rcx, r10
    rcx = v10747;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t347;

    // 0x14014ff9d: shr rbx, cl
    rbx = t348;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10661;

    // 0x14014ffa3: xor rbx, r10
    rbx = t349;

    // 0x14014ffa6: imul rbx, r8
    rbx = t350;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t351;

    // 0x14014ffad: shl rax, 0x30
    rax = t352;

    // 0x14014ffb1: or rax, r9
    rax = t353;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t354;

    // 0x14014ffc9: neg rcx
    rcx = t355;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t356;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t357;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t358;

    // 0x14014fff8: imul rdx, rbx
    rdx = t359;

    // 0x140150003: sub r9, rdx
    r9 = t360;

    // 0x140150006: mov rdx, rax
    rdx = v10803;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t361;
    *(uint8_t*)0x7fff001fee4e = t362;
    *(uint8_t*)0x7fff001fee4d = t363;
    *(uint8_t*)0x7fff001fee4c = t364;
    *(uint8_t*)0x7fff001fee4b = t365;
    *(uint8_t*)0x7fff001fee4a = t366;
    *(uint8_t*)0x7fff001fee49 = t367;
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
    *(uint8_t*)0x7fff001fee77 = t368;
    *(uint8_t*)0x7fff001fee76 = t369;
    *(uint8_t*)0x7fff001fee75 = t370;
    *(uint8_t*)0x7fff001fee74 = t371;
    *(uint8_t*)0x7fff001fee73 = t372;
    *(uint8_t*)0x7fff001fee72 = t373;
    *(uint8_t*)0x7fff001fee71 = t374;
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
    *(uint8_t*)0x7fff001fee97 = t375;
    *(uint8_t*)0x7fff001fee96 = t376;
    *(uint8_t*)0x7fff001fee95 = t377;
    *(uint8_t*)0x7fff001fee94 = t378;
    *(uint8_t*)0x7fff001fee93 = t379;
    *(uint8_t*)0x7fff001fee92 = t380;
    *(uint8_t*)0x7fff001fee91 = t381;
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
    *(uint8_t*)0x7fff001feecf = t382;
    *(uint8_t*)0x7fff001feece = t383;
    *(uint8_t*)0x7fff001feecd = t384;
    *(uint8_t*)0x7fff001feecc = t385;
    *(uint8_t*)0x7fff001feecb = t386;
    *(uint8_t*)0x7fff001feeca = t387;
    *(uint8_t*)0x7fff001feec9 = t388;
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
    *(uint8_t*)0x7fff001fee27 = t389;
    *(uint8_t*)0x7fff001fee26 = t390;
    *(uint8_t*)0x7fff001fee25 = t391;
    *(uint8_t*)0x7fff001fee24 = t392;
    *(uint8_t*)0x7fff001fee23 = t393;
    *(uint8_t*)0x7fff001fee22 = t394;
    *(uint8_t*)0x7fff001fee21 = t395;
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
    *(uint8_t*)0x7fff001fef2f = t396;
    *(uint8_t*)0x7fff001fef2e = t397;
    *(uint8_t*)0x7fff001fef2d = t398;
    *(uint8_t*)0x7fff001fef2c = t399;
    *(uint8_t*)0x7fff001fef2b = t400;
    *(uint8_t*)0x7fff001fef2a = t401;
    *(uint8_t*)0x7fff001fef29 = t402;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t403;
    *(uint8_t*)0x7fff001fef3e = t404;
    *(uint8_t*)0x7fff001fef3d = t405;
    *(uint8_t*)0x7fff001fef3c = t406;
    *(uint8_t*)0x7fff001fef3b = t407;
    *(uint8_t*)0x7fff001fef3a = t408;
    *(uint8_t*)0x7fff001fef39 = t409;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t410;
    *(uint8_t*)0x7fff001fef46 = t411;
    *(uint8_t*)0x7fff001fef45 = t412;
    *(uint8_t*)0x7fff001fef44 = t413;
    *(uint8_t*)0x7fff001fef43 = t414;
    *(uint8_t*)0x7fff001fef42 = t415;
    *(uint8_t*)0x7fff001fef41 = t416;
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
    *(uint8_t*)0x7fff001fef67 = t417;
    *(uint8_t*)0x7fff001fef66 = t418;
    *(uint8_t*)0x7fff001fef65 = t419;
    *(uint8_t*)0x7fff001fef64 = t420;
    *(uint8_t*)0x7fff001fef63 = t421;
    *(uint8_t*)0x7fff001fef62 = t422;
    *(uint8_t*)0x7fff001fef61 = t423;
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
    *(uint8_t*)0x7fff001fef97 = t424;
    *(uint8_t*)0x7fff001fef96 = t425;
    *(uint8_t*)0x7fff001fef95 = t426;
    *(uint8_t*)0x7fff001fef94 = t427;
    *(uint8_t*)0x7fff001fef93 = t428;
    *(uint8_t*)0x7fff001fef92 = t429;
    *(uint8_t*)0x7fff001fef91 = t430;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t431;
    *(uint8_t*)0x7fff001fef9e = t432;
    *(uint8_t*)0x7fff001fef9d = t433;
    *(uint8_t*)0x7fff001fef9c = t434;
    *(uint8_t*)0x7fff001fef9b = t435;
    *(uint8_t*)0x7fff001fef9a = t436;
    *(uint8_t*)0x7fff001fef99 = t437;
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
    *(uint8_t*)0x7fff001fefb7 = t438;
    *(uint8_t*)0x7fff001fefb6 = t439;
    *(uint8_t*)0x7fff001fefb5 = t440;
    *(uint8_t*)0x7fff001fefb4 = t441;
    *(uint8_t*)0x7fff001fefb3 = t442;
    *(uint8_t*)0x7fff001fefb2 = t443;
    *(uint8_t*)0x7fff001fefb1 = t444;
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

    // 0x1403a711d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b6fb54: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b6fb65: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a6c91d: push rbp
    *(uint8_t*)0x7fff001fee37 = t417;
    *(uint8_t*)0x7fff001fee36 = t418;
    *(uint8_t*)0x7fff001fee35 = t419;
    *(uint8_t*)0x7fff001fee34 = t420;
    *(uint8_t*)0x7fff001fee33 = t421;
    *(uint8_t*)0x7fff001fee32 = t422;
    *(uint8_t*)0x7fff001fee31 = t423;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a6c930: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t445;
    *(uint8_t*)0x7fff001fedb6 = t446;
    *(uint8_t*)0x7fff001fedb5 = t447;
    *(uint8_t*)0x7fff001fedb4 = t448;
    *(uint8_t*)0x7fff001fedb3 = t449;
    *(uint8_t*)0x7fff001fedb2 = t450;
    *(uint8_t*)0x7fff001fedb1 = t451;
    *(uint64_t*)0x7fff001fedb0 = v2794;

    // 0x140a6c950: cmp r11, rax
    *(bytes<0>*)<sym> = 0x263103d3b80db00f;

    // 0x140a6c953: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140a6c963: cmp r11, rax
    *(bytes<0>*)<sym> = 0x263103d3b80db010;

    // 0x140a6c969: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2850;

    // 0x140a6c97b: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb1e66fccf2cce107;

    // 0x140a6c97e: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140a6c98e: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb1e66fccf2cce108;

    // 0x140a6c994: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2898;

    // 0x140a6c9a0: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v2911;

    // 0x140a6ca30: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6ca38: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6ca77: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6ca8b: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6ca99: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6caa5: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6cad2: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0xad;
    *(uint8_t*)0x7fff001fecde = 0xb2;
    *(uint8_t*)0x7fff001fecdd = 0x35;
    *(uint8_t*)0x7fff001fecdc = 0xed;
    *(uint8_t*)0x7fff001fecdb = 0x1a;
    *(uint8_t*)0x7fff001fecda = 0x76;
    *(uint8_t*)0x7fff001fecd9 = 0x57;
    *(uint64_t*)0x7fff001fecd8 = v3336;

    // 0x140a6caf5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x92994371033533cd;

    // 0x140a6caf8: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140a6cb08: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x92994371033533ce;

    // 0x140a6cb25: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3414;

    // 0x140a6cb53: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x89;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x6a;
    *(uint8_t*)0x7fff001fed63 = 0xe;
    *(uint8_t*)0x7fff001fed62 = 0xd8;
    *(uint8_t*)0x7fff001fed61 = 0x48;
    *(uint64_t*)0x7fff001fed60 = v3478;

    // 0x140a6cb5e: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t452;
    *(uint8_t*)0x7fff001feda6 = t453;
    *(uint8_t*)0x7fff001feda5 = t454;
    *(uint8_t*)0x7fff001feda4 = t455;
    *(uint8_t*)0x7fff001feda3 = t456;
    *(uint8_t*)0x7fff001feda2 = t457;
    *(uint8_t*)0x7fff001feda1 = t458;
    *(uint64_t*)0x7fff001feda0 = v3491;

    // 0x140a6cb69: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t459;
    *(uint8_t*)0x7fff001fed96 = t460;
    *(uint8_t*)0x7fff001fed95 = t461;
    *(uint8_t*)0x7fff001fed94 = t462;
    *(uint8_t*)0x7fff001fed93 = t463;
    *(uint8_t*)0x7fff001fed92 = t464;
    *(uint8_t*)0x7fff001fed91 = t465;
    *(uint64_t*)0x7fff001fed90 = v3504;

    // 0x140a6cb74: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3517;

    // 0x140a6cb7f: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t466;
    *(uint8_t*)0x7fff001fedee = t467;
    *(uint8_t*)0x7fff001feded = t468;
    *(uint8_t*)0x7fff001fedec = t469;
    *(uint8_t*)0x7fff001fedeb = t470;
    *(uint8_t*)0x7fff001fedea = t471;
    *(uint8_t*)0x7fff001fede9 = t472;
    *(uint64_t*)0x7fff001fede8 = v3530;

    // 0x140a6cb8a: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3543;

    // 0x140a6cb98: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t473;
    *(uint8_t*)0x7fff001fede6 = t474;
    *(uint8_t*)0x7fff001fede5 = t475;
    *(uint8_t*)0x7fff001fede4 = t476;
    *(uint8_t*)0x7fff001fede3 = t477;
    *(uint8_t*)0x7fff001fede2 = t478;
    *(uint8_t*)0x7fff001fede1 = t479;
    *(uint64_t*)0x7fff001fede0 = v3556;

    // 0x140a6cba3: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t480;
    *(uint8_t*)0x7fff001fed76 = t481;
    *(uint8_t*)0x7fff001fed75 = t482;
    *(uint8_t*)0x7fff001fed74 = t483;
    *(uint8_t*)0x7fff001fed73 = t484;
    *(uint8_t*)0x7fff001fed72 = t485;
    *(uint8_t*)0x7fff001fed71 = t486;
    *(uint64_t*)0x7fff001fed70 = v3569;

    // 0x140a6cbb1: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t487;
    *(uint8_t*)0x7fff001fecce = t488;
    *(uint8_t*)0x7fff001feccd = t489;
    *(uint8_t*)0x7fff001feccc = t490;
    *(uint8_t*)0x7fff001feccb = t491;
    *(uint8_t*)0x7fff001fecca = t492;
    *(uint8_t*)0x7fff001fecc9 = t493;
    *(uint64_t*)0x7fff001fecc8 = v3582;

    // 0x140a6cbbf: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t494;
    *(uint8_t*)0x7fff001fed6e = t495;
    *(uint8_t*)0x7fff001fed6d = t496;
    *(uint8_t*)0x7fff001fed6c = t497;
    *(uint8_t*)0x7fff001fed6b = t498;
    *(uint8_t*)0x7fff001fed6a = t499;
    *(uint8_t*)0x7fff001fed69 = t500;
    *(uint64_t*)0x7fff001fed68 = v3595;

    // 0x140a6cbcd: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t501;
    *(uint8_t*)0x7fff001fecc6 = t502;
    *(uint8_t*)0x7fff001fecc5 = t503;
    *(uint8_t*)0x7fff001fecc4 = t504;
    *(uint8_t*)0x7fff001fecc3 = t505;
    *(uint8_t*)0x7fff001fecc2 = t506;
    *(uint8_t*)0x7fff001fecc1 = t507;
    *(uint64_t*)0x7fff001fecc0 = v3608;

    // 0x140a6cbdb: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t508;
    *(uint8_t*)0x7fff001fedd6 = t509;
    *(uint8_t*)0x7fff001fedd5 = t510;
    *(uint8_t*)0x7fff001fedd4 = t511;
    *(uint8_t*)0x7fff001fedd3 = t512;
    *(uint8_t*)0x7fff001fedd2 = t513;
    *(uint8_t*)0x7fff001fedd1 = t514;
    *(uint64_t*)0x7fff001fedd0 = v3621;

    // 0x140a6cbe6: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t515;
    *(uint8_t*)0x7fff001fed7e = t516;
    *(uint8_t*)0x7fff001fed7d = t517;
    *(uint8_t*)0x7fff001fed7c = t518;
    *(uint8_t*)0x7fff001fed7b = t519;
    *(uint8_t*)0x7fff001fed7a = t520;
    *(uint8_t*)0x7fff001fed79 = t521;
    *(uint64_t*)0x7fff001fed78 = v3634;

    // 0x140a6cbf1: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3647;

    // 0x140a6cc03: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3403;

    // 0x140a6cc54: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3759;

    // 0x140a6cc8c: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3816;

    // 0x140a6ccbf: cmp rax, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6ccf1: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v2792;

    // 0x140a6cd69: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3962;

    // 0x140a6cde4: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xfa;

    // 0x140a6ce3c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4364;

    // 0x140a6ced5: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v4328;

    // 0x140a6cee9: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4566;

    // 0x140a6cf26: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4617;

    // 0x140a6cf65: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x30;
    *(uint8_t*)0x7fff001fed16 = 0x87;
    *(uint8_t*)0x7fff001fed15 = 0xda;
    *(uint8_t*)0x7fff001fed14 = 0x91;
    *(uint8_t*)0x7fff001fed13 = 0xe8;
    *(uint8_t*)0x7fff001fed12 = 0x30;
    *(uint8_t*)0x7fff001fed11 = 0xb0;
    *(uint64_t*)0x7fff001fed10 = v4689;

    // 0x140a6cfca: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0xd1;
    *(uint8_t*)0x7fff001fecee = 0xde;
    *(uint8_t*)0x7fff001feced = 0xb0;
    *(uint8_t*)0x7fff001fecec = 0x25;
    *(uint8_t*)0x7fff001feceb = 0x4a;
    *(uint8_t*)0x7fff001fecea = 0xc3;
    *(uint8_t*)0x7fff001fece9 = 0xe9;
    *(uint64_t*)0x7fff001fece8 = v4837;

    // 0x140a6d067: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x14;
    *(uint8_t*)0x7fff001fecf9 = 0xff;
    *(uint64_t*)0x7fff001fecf8 = v5004;

    // 0x140a6d14b: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = t522;
    *(uint8_t*)0x7fff001fece6 = t523;
    *(uint8_t*)0x7fff001fece5 = t524;
    *(uint8_t*)0x7fff001fece4 = t525;
    *(uint8_t*)0x7fff001fece3 = t526;
    *(uint8_t*)0x7fff001fece2 = t527;
    *(uint8_t*)0x7fff001fece1 = t528;
    *(uint64_t*)0x7fff001fece0 = v5263;

    // 0x140a6d1a1: cmp r10, rax
    *(bytes<0>*)<sym> = t529;

    // 0x140a6d1be: and eax, edi
    *(bytes<0>*)<sym> = t530;

    // 0x140a6d1c3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t531;
    *(uint8_t*)0x7fff001fee26 = t532;
    *(uint8_t*)0x7fff001fee25 = t533;
    *(uint8_t*)0x7fff001fee24 = t534;
    *(uint8_t*)0x7fff001fee23 = t535;
    *(uint8_t*)0x7fff001fee22 = t536;
    *(uint8_t*)0x7fff001fee21 = t537;
    *(uint64_t*)0x7fff001fee20 = v5386;

    // 0x140a6d278: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5599;

    // 0x140a6d290: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0xf9;
    *(uint8_t*)0x7fff001fecf6 = 0xe9;
    *(uint8_t*)0x7fff001fecf5 = 0x2f;
    *(uint8_t*)0x7fff001fecf4 = 0x77;
    *(uint8_t*)0x7fff001fecf3 = 0xff;
    *(uint8_t*)0x7fff001fecf2 = 0xf3;
    *(uint8_t*)0x7fff001fecf1 = 0xff;
    *(uint64_t*)0x7fff001fecf0 = v5631;

    // 0x140a6d2dc: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0xb3;
    *(uint8_t*)0x7fff001fed06 = 0xa6;
    *(uint8_t*)0x7fff001fed05 = 0xe5;
    *(uint8_t*)0x7fff001fed04 = 0xd0;
    *(uint8_t*)0x7fff001fed03 = 0xf6;
    *(uint8_t*)0x7fff001fed02 = 0x78;
    *(uint8_t*)0x7fff001fed01 = 0x8d;
    *(uint64_t*)0x7fff001fed00 = v5720;

    // 0x140a6d2f5: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5744;

    // 0x140a6d3b4: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x14;
    *(uint8_t*)0x7fff001fed1e = 0x2e;
    *(uint8_t*)0x7fff001fed1d = 0xc5;
    *(uint8_t*)0x7fff001fed1c = 0x10;
    *(uint8_t*)0x7fff001fed1b = 0x9;
    *(uint8_t*)0x7fff001fed1a = 0xf0;
    *(uint8_t*)0x7fff001fed19 = 0xcc;
    *(uint64_t*)0x7fff001fed18 = v5973;

    // 0x140a6d3f7: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x75;
    *(uint8_t*)0x7fff001fed26 = 0x6f;
    *(uint8_t*)0x7fff001fed25 = 0xe;
    *(uint8_t*)0x7fff001fed24 = 0xcf;
    *(uint8_t*)0x7fff001fed23 = 0x16;
    *(uint8_t*)0x7fff001fed22 = 0x58;
    *(uint8_t*)0x7fff001fed21 = 0xb5;
    *(uint64_t*)0x7fff001fed20 = v6053;

    // 0x140a6d417: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6092;

    // 0x140a6d46d: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x7c;
    *(uint8_t*)0x7fff001fed2e = 0x2a;
    *(uint8_t*)0x7fff001fed2d = 0x96;
    *(uint8_t*)0x7fff001fed2c = 0xe1;
    *(uint8_t*)0x7fff001fed2b = 0xba;
    *(uint8_t*)0x7fff001fed2a = 0xfd;
    *(uint8_t*)0x7fff001fed29 = 0x7e;
    *(uint64_t*)0x7fff001fed28 = v6189;

    // 0x140a6d4b3: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x4;
    *(uint8_t*)0x7fff001fed0e = 0x8;
    *(uint8_t*)0x7fff001fed0d = 0xa;
    *(uint8_t*)0x7fff001fed0c = 0xd1;
    *(uint8_t*)0x7fff001fed0b = 0x52;
    *(uint8_t*)0x7fff001fed0a = 0xbc;
    *(uint8_t*)0x7fff001fed09 = 0x6e;
    *(uint64_t*)0x7fff001fed08 = v6271;

    // 0x140a6d5e0: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6613;

    // 0x140a6d5f1: movzx ecx, r10b
    *(bytes<0>*)<sym> = t538;
    *(bytes<0>*)<sym> = t539;

    // 0x140a6d5f5: and ecx, r11d
    *(bytes<0>*)<sym> = t540;

    // 0x140a6d62f: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t541;
    *(uint8_t*)0x7fff001fee1e = t542;
    *(uint8_t*)0x7fff001fee1d = t543;
    *(uint8_t*)0x7fff001fee1c = t544;
    *(uint8_t*)0x7fff001fee1b = t545;
    *(uint8_t*)0x7fff001fee1a = t546;
    *(uint8_t*)0x7fff001fee19 = t547;
    *(uint64_t*)0x7fff001fee18 = v6660;

    // 0x140a6d636: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t548;
    *(uint8_t*)0x7fff001fed36 = t549;
    *(uint8_t*)0x7fff001fed35 = t550;
    *(uint8_t*)0x7fff001fed34 = t551;
    *(uint8_t*)0x7fff001fed33 = t552;
    *(uint8_t*)0x7fff001fed32 = t553;
    *(uint8_t*)0x7fff001fed31 = t554;
    *(uint64_t*)0x7fff001fed30 = v6739;

    // 0x140a6d66f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6812;

    // 0x140a6d67f: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5379;

    // 0x140a6d696: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0xf0;
    *(uint8_t*)0x7fff001fed86 = 0x16;
    *(uint8_t*)0x7fff001fed85 = 0x12;
    *(uint8_t*)0x7fff001fed84 = 0x6b;
    *(uint8_t*)0x7fff001fed83 = 0xe2;
    *(uint8_t*)0x7fff001fed82 = 0xb6;
    *(uint8_t*)0x7fff001fed81 = 0x3a;
    *(uint64_t*)0x7fff001fed80 = v4874;

    // 0x140a6d6e2: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6213;

    // 0x140a6d700: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t555;
    *(uint8_t*)0x7fff001fed3e = t556;
    *(uint8_t*)0x7fff001fed3d = t557;
    *(uint8_t*)0x7fff001fed3c = t558;
    *(uint8_t*)0x7fff001fed3b = t559;
    *(uint8_t*)0x7fff001fed3a = t560;
    *(uint8_t*)0x7fff001fed39 = t561;
    *(uint64_t*)0x7fff001fed38 = v7093;

    // 0x140a6d70a: mov ecx, edi
    *(bytes<0>*)<sym> = t562;

    // 0x140a6d70c: and ecx, 0xebab89
    *(bytes<0>*)<sym> = t563;

    // 0x140a6d712: add ecx, ecx
    *(bytes<0>*)<sym> = t564;

    // 0x140a6d719: lea ebx, [r10 + rdx]
    *(bytes<0>*)<sym> = t565;

    // 0x140a6d723: and ebx, r13d
    *(bytes<0>*)<sym> = t566;

    // 0x140a6d726: neg ecx
    *(bytes<0>*)<sym> = t567;

    // 0x140a6d728: lea eax, [r10 + rcx]
    *(bytes<0>*)<sym> = t568;

    // 0x140a6d72c: add eax, 0x1ebab89
    *(bytes<0>*)<sym> = t569;

    // 0x140a6d731: and eax, r13d
    *(bytes<0>*)<sym> = t570;

    // 0x140a6d745: and ecx, 0xa5b06d
    *(bytes<0>*)<sym> = t571;

    // 0x140a6d74d: cmp ebx, edx
    *(bytes<0>*)<sym> = t572;

    // 0x140a6d755: cmp eax, ebx
    *(bytes<0>*)<sym> = t573;

    // 0x140a6d75a: add esi, edi
    *(bytes<0>*)<sym> = t574;

    // 0x140a6d762: lea r10d, [rsi + r11]
    *(bytes<0>*)<sym> = t575;

    // 0x140a6d769: sub r10d, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x140a6d76c: sub r10d, edx
    *(bytes<0>*)<sym> = t577;

    // 0x140a6d779: and r8d, r13d
    *(bytes<0>*)<sym> = t578;

    // 0x140a6d77c: and r9d, r13d
    *(bytes<0>*)<sym> = t579;

    // 0x140a6d78d: and ebx, 0x3630
    *(bytes<0>*)<sym> = t580;

    // 0x140a6d796: cmp r8d, r11d
    *(bytes<0>*)<sym> = t581;

    // 0x140a6d7a0: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t582;

    // 0x140a6d7aa: and r11d, edi
    *(bytes<0>*)<sym> = t583;

    // 0x140a6d7ad: or r11d, r14d
    *(bytes<0>*)<sym> = t584;

    // 0x140a6d7b0: add ecx, edx
    *(bytes<0>*)<sym> = t585;

    // 0x140a6d7b2: neg ecx
    *(bytes<0>*)<sym> = t586;

    // 0x140a6d7b6: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t587;

    // 0x140a6d7c0: and esi, edx
    *(bytes<0>*)<sym> = t588;

    // 0x140a6d7c4: cmp r9d, r8d
    *(bytes<0>*)<sym> = t589;

    // 0x140a6d7ca: or ecx, esi
    *(bytes<0>*)<sym> = t590;

    // 0x140a6d7cc: or ecx, ebx
    *(bytes<0>*)<sym> = t591;

    // 0x140a6d7ce: add r11d, r10d
    *(bytes<0>*)<sym> = t592;

    // 0x140a6d7d1: sub r11d, ecx
    *(bytes<0>*)<sym> = t593;

    // 0x140a6d7d4: add r11d, 0x1b18
    *(bytes<0>*)<sym> = t594;

    // 0x140a6d7fc: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t595;
    *(uint8_t*)0x7fff001fed46 = t596;
    *(uint8_t*)0x7fff001fed45 = t597;
    *(uint8_t*)0x7fff001fed44 = t598;
    *(uint8_t*)0x7fff001fed43 = t599;
    *(uint8_t*)0x7fff001fed42 = t600;
    *(uint8_t*)0x7fff001fed41 = t601;
    *(uint64_t*)0x7fff001fed40 = v7499;

    // 0x140a6d815: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t602;
    *(uint8_t*)0x7fff001fedd6 = t603;
    *(uint8_t*)0x7fff001fedd5 = t604;
    *(uint8_t*)0x7fff001fedd4 = t605;
    *(uint8_t*)0x7fff001fedd3 = t606;
    *(uint8_t*)0x7fff001fedd2 = t607;
    *(uint8_t*)0x7fff001fedd1 = t608;
    *(uint64_t*)0x7fff001fedd0 = v7539;

    // 0x140a6d88f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t609;
    *(uint8_t*)0x7fff001fed96 = t610;
    *(uint8_t*)0x7fff001fed95 = t611;
    *(uint8_t*)0x7fff001fed94 = t612;
    *(uint8_t*)0x7fff001fed93 = t613;
    *(uint8_t*)0x7fff001fed92 = t614;
    *(uint8_t*)0x7fff001fed91 = t615;
    *(uint64_t*)0x7fff001fed90 = v7728;

    // 0x140a6d924: movzx edi, byte ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t616;

    // 0x140a6d92b: sub edi, esi
    *(bytes<0>*)<sym> = t617;

    // 0x140a6d92d: add edi, 0x8b9db40f
    *(bytes<0>*)<sym> = t618;

    // 0x140a6d93a: mov ebx, r8d
    *(bytes<0>*)<sym> = t619;

    // 0x140a6d93d: shr ebx, 0x1f
    *(bytes<0>*)<sym> = t620;

    // 0x140a6d985: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xde551e73d6b70121;

    // 0x140a6d990: imul edx, edi
    *(bytes<0>*)<sym> = t621;

    // 0x140a6d993: lea ecx, [rsi + rdx]
    *(bytes<0>*)<sym> = t622;

    // 0x140a6d996: add ecx, 0x74624bf1
    *(bytes<0>*)<sym> = t623;

    // 0x140a6d9c5: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t624;
    *(uint8_t*)0x7fff001fedbe = t625;
    *(uint8_t*)0x7fff001fedbd = t626;
    *(uint8_t*)0x7fff001fedbc = t627;
    *(uint8_t*)0x7fff001fedbb = t628;
    *(uint8_t*)0x7fff001fedba = t629;
    *(uint8_t*)0x7fff001fedb9 = t630;
    *(uint64_t*)0x7fff001fedb8 = v8109;

    // 0x140a6da09: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t631;
    *(uint8_t*)0x7fff001fed56 = t632;
    *(uint8_t*)0x7fff001fed55 = t633;
    *(uint8_t*)0x7fff001fed54 = t634;
    *(uint8_t*)0x7fff001fed53 = t635;
    *(uint8_t*)0x7fff001fed52 = t636;
    *(uint8_t*)0x7fff001fed51 = t637;
    *(uint64_t*)0x7fff001fed50 = v8201;

    // 0x140a6da17: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t638;
    *(uint8_t*)0x7fff001fedb6 = t639;
    *(uint8_t*)0x7fff001fedb5 = t640;
    *(uint8_t*)0x7fff001fedb4 = t641;
    *(uint8_t*)0x7fff001fedb3 = t642;
    *(uint8_t*)0x7fff001fedb2 = t643;
    *(uint8_t*)0x7fff001fedb1 = t644;
    *(uint64_t*)0x7fff001fedb0 = v8223;

    // 0x140a6da60: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t645;
    *(uint8_t*)0x7fff001fed4e = t646;
    *(uint8_t*)0x7fff001fed4d = t647;
    *(uint8_t*)0x7fff001fed4c = t648;
    *(uint8_t*)0x7fff001fed4b = t649;
    *(uint8_t*)0x7fff001fed4a = t650;
    *(uint8_t*)0x7fff001fed49 = t651;
    *(uint64_t*)0x7fff001fed48 = v8315;

    // 0x140a6da6e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t652;
    *(uint8_t*)0x7fff001fedce = t653;
    *(uint8_t*)0x7fff001fedcd = t654;
    *(uint8_t*)0x7fff001fedcc = t655;
    *(uint8_t*)0x7fff001fedcb = t656;
    *(uint8_t*)0x7fff001fedca = t657;
    *(uint8_t*)0x7fff001fedc9 = t658;
    *(uint64_t*)0x7fff001fedc8 = v8337;

    // 0x140a6da79: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t659;
    *(uint8_t*)0x7fff001fedf6 = t660;
    *(uint8_t*)0x7fff001fedf5 = t661;
    *(uint8_t*)0x7fff001fedf4 = t662;
    *(uint8_t*)0x7fff001fedf3 = t663;
    *(uint8_t*)0x7fff001fedf2 = t664;
    *(uint8_t*)0x7fff001fedf1 = t665;
    *(uint64_t*)0x7fff001fedf0 = v8356;

    // 0x140a6daa5: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6daae: cmp edi, ebx
    *(bytes<0>*)<sym> = 0xfe000001;

    // 0x140a6dadc: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6daec: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a6dafb: test ecx, 0x1800001
    *(bytes<0>*)<sym> = 0x1800001;

    // 0x140a6db09: cmp r13d, edi
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x140a6db2f: or eax, ecx
    *(bytes<0>*)<sym> = t666;

    // 0x140a6db31: lea r8d, [r15 + rcx]
    *(bytes<0>*)<sym> = t666;

    // 0x140a6db42: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t667;
    *(uint8_t*)0x7fff001fede6 = t668;
    *(uint8_t*)0x7fff001fede5 = t669;
    *(uint8_t*)0x7fff001fede4 = t670;
    *(uint8_t*)0x7fff001fede3 = t671;
    *(uint8_t*)0x7fff001fede2 = t672;
    *(uint8_t*)0x7fff001fede1 = t673;
    *(uint64_t*)0x7fff001fede0 = v8682;

    // 0x140a6db57: and edi, eax
    *(bytes<0>*)<sym> = t674;

    // 0x140a6db75: lea r9d, [rsi + rcx]
    *(bytes<0>*)<sym> = t675;

    // 0x140a6db79: or esi, ecx
    *(bytes<0>*)<sym> = t675;

    // 0x140a6db7d: cmp edx, edi
    *(bytes<0>*)<sym> = t676;

    // 0x140a6db84: cmp r8d, edi
    *(bytes<0>*)<sym> = t676;

    // 0x140a6db8a: add r9d, eax
    *(bytes<0>*)<sym> = t677;

    // 0x140a6db90: and edi, ebx
    *(bytes<0>*)<sym> = t678;

    // 0x140a6db92: sub r9d, esi
    *(bytes<0>*)<sym> = t679;

    // 0x140a6db95: sub r9d, edx
    *(bytes<0>*)<sym> = t680;

    // 0x140a6db98: and ebx, r9d
    *(bytes<0>*)<sym> = t681;

    // 0x140a6dbb6: cmp r14d, edi
    *(bytes<0>*)<sym> = t682;

    // 0x140a6dbbd: add ecx, eax
    *(bytes<0>*)<sym> = t683;

    // 0x140a6dbbf: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t684;

    // 0x140a6dbcd: cmp ebx, edi
    *(bytes<0>*)<sym> = t685;

    // 0x140a6dbe4: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8955;

    // 0x140a6dbe8: add esi, edx
    *(bytes<0>*)<sym> = t686;

    // 0x140a6dbea: neg esi
    *(bytes<0>*)<sym> = t687;

    // 0x140a6dbec: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t688;

    // 0x140a6dc14: movzx eax, r11b
    *(bytes<0>*)<sym> = t689;
    *(bytes<0>*)<sym> = t690;

    // 0x140a6dc65: or ebx, r9d
    *(bytes<0>*)<sym> = t691;

    // 0x140a6dc68: cmp rdi, r11
    *(bytes<0>*)<sym> = v9119;

    // 0x140a6dc6b: adc r10d, r9d
    *(bytes<0>*)<sym> = t692;

    // 0x140a6dc71: cmp rdi, rax
    *(bytes<0>*)<sym> = t693;

    // 0x140a6dc74: sbb r10d, ebx
    *(bytes<0>*)<sym> = t694;

    // 0x140a6dccb: or ebx, r15d
    *(bytes<0>*)<sym> = t695;

    // 0x140a6dcce: cmp rdx, r9
    *(bytes<0>*)<sym> = v9293;

    // 0x140a6dcd1: adc ecx, r15d
    *(bytes<0>*)<sym> = t696;

    // 0x140a6dcd7: cmp rdx, rsi
    *(bytes<0>*)<sym> = t697;

    // 0x140a6dcda: sbb ecx, ebx
    *(bytes<0>*)<sym> = t698;

    // 0x140a6dcf4: mov qword ptr [rdx + r9], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9369;

    // 0x140a6dd2a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t699;
    *(uint8_t*)0x7fff001fede6 = t700;
    *(uint8_t*)0x7fff001fede5 = t701;
    *(uint8_t*)0x7fff001fede4 = t702;
    *(uint8_t*)0x7fff001fede3 = t703;
    *(uint8_t*)0x7fff001fede2 = t704;
    *(uint8_t*)0x7fff001fede1 = t705;
    *(uint64_t*)0x7fff001fede0 = v9467;

    // 0x140a6dd81: movzx edi, r9b
    *(bytes<0>*)<sym> = t706;
    *(bytes<0>*)<sym> = t707;

    // 0x140a6ddd3: mov ecx, r12d
    *(bytes<0>*)<sym> = t708;

    // 0x140a6ddf2: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9695;

    // 0x140a6dee1: mov r10d, r12d
    *(bytes<0>*)<sym> = t708;

    // 0x140a6df0a: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t709;
    *(uint8_t*)0x7fff001fee46 = t710;
    *(uint8_t*)0x7fff001fee45 = t711;
    *(uint8_t*)0x7fff001fee44 = t712;
    *(uint8_t*)0x7fff001fee43 = t713;
    *(uint8_t*)0x7fff001fee42 = t714;
    *(uint8_t*)0x7fff001fee41 = t715;
    *(uint64_t*)0x7fff001fee40 = v9997;

    // 0x140a6df15: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t716;
    *(uint8_t*)0x7fff001fee4e = t717;
    *(uint8_t*)0x7fff001fee4d = t718;
    *(uint8_t*)0x7fff001fee4c = t719;
    *(uint8_t*)0x7fff001fee4b = t720;
    *(uint8_t*)0x7fff001fee4a = t721;
    *(uint8_t*)0x7fff001fee49 = t722;
    *(uint64_t*)0x7fff001fee48 = v10010;

    // 0x140a6df21: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t723;
    *(uint8_t*)0x7fff001fee76 = t724;
    *(uint8_t*)0x7fff001fee75 = t725;
    *(uint8_t*)0x7fff001fee74 = t726;
    *(uint8_t*)0x7fff001fee73 = t727;
    *(uint8_t*)0x7fff001fee72 = t728;
    *(uint8_t*)0x7fff001fee71 = t729;
    *(uint64_t*)0x7fff001fee70 = v10023;

    // 0x140a6df2a: mov qword ptr [r12 + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = t730;
    *(uint8_t*)0x7fff001fee8e = t731;
    *(uint8_t*)0x7fff001fee8d = t732;
    *(uint8_t*)0x7fff001fee8c = t733;
    *(uint8_t*)0x7fff001fee8b = t734;
    *(uint8_t*)0x7fff001fee8a = t735;
    *(uint8_t*)0x7fff001fee89 = t736;
    *(uint64_t*)0x7fff001fee88 = v10036;

    // 0x140a6df33: mov qword ptr [r12 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t737;
    *(uint8_t*)0x7fff001fee96 = t738;
    *(uint8_t*)0x7fff001fee95 = t739;
    *(uint8_t*)0x7fff001fee94 = t740;
    *(uint8_t*)0x7fff001fee93 = t741;
    *(uint8_t*)0x7fff001fee92 = t742;
    *(uint8_t*)0x7fff001fee91 = t743;
    *(uint64_t*)0x7fff001fee90 = v10049;

    // 0x140a6df3c: mov qword ptr [r12 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t744;
    *(uint8_t*)0x7fff001feece = t745;
    *(uint8_t*)0x7fff001feecd = t746;
    *(uint8_t*)0x7fff001feecc = t747;
    *(uint8_t*)0x7fff001feecb = t748;
    *(uint8_t*)0x7fff001feeca = t749;
    *(uint8_t*)0x7fff001feec9 = t750;
    *(uint64_t*)0x7fff001feec8 = v10062;

    // 0x140a6df48: mov qword ptr [r12 + 0xa8], r15
    *(uint8_t*)0x7fff001feeef = t751;
    *(uint8_t*)0x7fff001feeee = t752;
    *(uint8_t*)0x7fff001feeed = t753;
    *(uint8_t*)0x7fff001feeec = t754;
    *(uint8_t*)0x7fff001feeeb = t755;
    *(uint8_t*)0x7fff001feeea = t756;
    *(uint8_t*)0x7fff001feee9 = t757;
    *(uint64_t*)0x7fff001feee8 = v10075;

    // 0x140a6df54: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t758;
    *(uint8_t*)0x7fff001fef2e = t759;
    *(uint8_t*)0x7fff001fef2d = t760;
    *(uint8_t*)0x7fff001fef2c = t761;
    *(uint8_t*)0x7fff001fef2b = t762;
    *(uint8_t*)0x7fff001fef2a = t763;
    *(uint8_t*)0x7fff001fef29 = t764;
    *(uint64_t*)0x7fff001fef28 = v10088;

    // 0x140a6df5c: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t765;
    *(uint8_t*)0x7fff001fef36 = t766;
    *(uint8_t*)0x7fff001fef35 = t767;
    *(uint8_t*)0x7fff001fef34 = t768;
    *(uint8_t*)0x7fff001fef33 = t769;
    *(uint8_t*)0x7fff001fef32 = t770;
    *(uint8_t*)0x7fff001fef31 = t771;
    *(uint64_t*)0x7fff001fef30 = v9637;

    // 0x140a6df64: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t772;
    *(uint8_t*)0x7fff001fef3e = t773;
    *(uint8_t*)0x7fff001fef3d = t774;
    *(uint8_t*)0x7fff001fef3c = t775;
    *(uint8_t*)0x7fff001fef3b = t776;
    *(uint8_t*)0x7fff001fef3a = t777;
    *(uint8_t*)0x7fff001fef39 = t778;
    *(uint64_t*)0x7fff001fef38 = v9747;

    // 0x140a6df6c: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t779;
    *(uint8_t*)0x7fff001fef46 = t780;
    *(uint8_t*)0x7fff001fef45 = t781;
    *(uint8_t*)0x7fff001fef44 = t782;
    *(uint8_t*)0x7fff001fef43 = t783;
    *(uint8_t*)0x7fff001fef42 = t784;
    *(uint8_t*)0x7fff001fef41 = t785;
    *(uint64_t*)0x7fff001fef40 = v9905;

    // 0x140a6df74: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t786;
    *(uint8_t*)0x7fff001fef66 = t787;
    *(uint8_t*)0x7fff001fef65 = t788;
    *(uint8_t*)0x7fff001fef64 = t789;
    *(uint8_t*)0x7fff001fef63 = t790;
    *(uint8_t*)0x7fff001fef62 = t791;
    *(uint8_t*)0x7fff001fef61 = t792;
    *(uint64_t*)0x7fff001fef60 = v9816;

    // 0x140a6df7c: mov qword ptr [r12 + 0x150], r13
    *(uint8_t*)0x7fff001fef97 = t793;
    *(uint8_t*)0x7fff001fef96 = t794;
    *(uint8_t*)0x7fff001fef95 = t795;
    *(uint8_t*)0x7fff001fef94 = t796;
    *(uint8_t*)0x7fff001fef93 = t797;
    *(uint8_t*)0x7fff001fef92 = t798;
    *(uint8_t*)0x7fff001fef91 = t799;
    *(uint64_t*)0x7fff001fef90 = v9931;

    // 0x140a6df84: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t800;
    *(uint8_t*)0x7fff001fef9e = t801;
    *(uint8_t*)0x7fff001fef9d = t802;
    *(uint8_t*)0x7fff001fef9c = t803;
    *(uint8_t*)0x7fff001fef9b = t804;
    *(uint8_t*)0x7fff001fef9a = t805;
    *(uint8_t*)0x7fff001fef99 = t806;
    *(uint64_t*)0x7fff001fef98 = v9951;

    // 0x140a6dfbe: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t807;
    *(uint8_t*)0x7fff001fefb6 = t808;
    *(uint8_t*)0x7fff001fefb5 = t809;
    *(uint8_t*)0x7fff001fefb4 = t810;
    *(uint8_t*)0x7fff001fefb3 = t811;
    *(uint8_t*)0x7fff001fefb2 = t812;
    *(uint8_t*)0x7fff001fefb1 = t813;
    *(uint64_t*)0x7fff001fefb0 = v10234;

    // 0x140a6e013: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t814;
    *(uint8_t*)0x7fff001fefde = t815;
    *(uint8_t*)0x7fff001fefdd = t816;
    *(uint8_t*)0x7fff001fefdc = t817;
    *(uint8_t*)0x7fff001fefdb = t818;
    *(uint8_t*)0x7fff001fefda = t819;
    *(uint8_t*)0x7fff001fefd9 = t820;
    *(uint64_t*)0x7fff001fefd8 = v10315;

    // 0x140a6e02f: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10344;

    // 0x1403d1203: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x12;
    *(uint64_t*)0x7fff001fee38 = 0x1403d1208;

    // 0x1403d1210: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x12;
    *(uint64_t*)0x7fff001feff8 = 0x1403d1214;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t821;
    *(uint8_t*)0x7fff001feff6 = t822;
    *(uint8_t*)0x7fff001feff5 = t823;
    *(uint8_t*)0x7fff001feff4 = t824;
    *(uint8_t*)0x7fff001feff3 = t825;
    *(uint8_t*)0x7fff001feff2 = t826;
    *(uint8_t*)0x7fff001feff1 = t827;
    *(uint64_t*)0x7fff001feff0 = v10617;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t828;
    *(uint8_t*)0x7fff001fefee = t829;
    *(uint8_t*)0x7fff001fefed = t830;
    *(uint8_t*)0x7fff001fefec = t831;
    *(uint8_t*)0x7fff001fefeb = t832;
    *(uint8_t*)0x7fff001fefea = t833;
    *(uint8_t*)0x7fff001fefe9 = t834;
    *(uint64_t*)0x7fff001fefe8 = v10625;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t835;
    *(uint8_t*)0x7fff001fefe6 = t836;
    *(uint8_t*)0x7fff001fefe5 = t837;
    *(uint8_t*)0x7fff001fefe4 = t838;
    *(uint8_t*)0x7fff001fefe3 = t839;
    *(uint8_t*)0x7fff001fefe2 = t840;
    *(uint8_t*)0x7fff001fefe1 = t841;
    *(uint64_t*)0x7fff001fefe0 = v10657;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t842;
    *(uint8_t*)0x7fff001fefde = t843;
    *(uint8_t*)0x7fff001fefdd = t844;
    *(uint8_t*)0x7fff001fefdc = t845;
    *(uint8_t*)0x7fff001fefdb = t846;
    *(uint8_t*)0x7fff001fefda = t847;
    *(uint8_t*)0x7fff001fefd9 = t848;
    *(uint64_t*)0x7fff001fefd8 = v10655;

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
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;
```
