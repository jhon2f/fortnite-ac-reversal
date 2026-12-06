# Devirtualized pseudocode — chain driver_1403f49ec

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f49ec` |
| seed | `0x21563a1511c4d796` |
| insns_emulated | `4000` |
| expected_insns | `1777` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd256aa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1664 |
| raw mem_writes | 6087 |
| stmts after lifting | 3583 |
| constant-only writes before fold | 1983 |
| constant-only writes after fold  | 1983 |
| byte-stores coalesced | 266 |
| stmts killed by DCE | 1135 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.06 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd256ac
```

## CSE common sub-expressions

```
    t1 = (v2890 - v2886)
    t2 = (v3230 - v3223)
    t3 = (v3240 + v3232)
    t4 = (v3223 + v2886)
    t5 = (v2894 - v3304)
    t6 = (v3319 + v3311)
    t7 = (v3304 + v2886)
    t8 = (v4799 * v3005)
    t9 = zext<?>(v4807)
   t10 = zext<?>(v4810)
   t11 = zext<?>(v4827)
   t12 = zext<?>(v4830)
   t13 = zext<?>(v4838)
   t14 = zext<?>(v4841)
   t15 = zext<?>(v4850)
   t16 = (v4880 >> 0x15)
   t17 = zext<?>(v4891)
   t18 = zext<?>(v4894)
   t19 = zext<?>(v4936)
   t20 = zext<?>(v4939)
   t21 = zext<?>(v4957)
   t22 = (v4958 << 0x15)
   t23 = (v4851 | v4979)
   t24 = zext<?>(v4993)
   t25 = (v5010 >> 0x2a)
   t26 = zext<?>(v5021)
   t27 = zext<?>(v5024)
   t28 = zext<?>(v5088)
   t29 = zext<?>(v5095)
   t30 = zext<?>(v5111)
   t31 = (v5112 << 0x2a)
   t32 = (v4986 & v5129)
   t33 = (v5131 | v5122)
   t34 = zext<?>(v5145)
   t35 = (v5162 >> 0x3f)
   t36 = zext<?>(v5182)
   t37 = concat(extract<63:8>(v5146), (((~(v5192) & ~(v5196)) == 1) ? 0x1 : 0x0))
   t38 = concat(extract<63:8>(v5146), ((((~(v5192) & ~(v5196)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v5164)))
   t39 = concat(extract<63:8>(v5183), 0x0)
   t40 = concat(0x0, ((((~(v5192) & ~(v5196)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v5164)))
   t41 = zext<?>(v5270)
   t42 = (v5271 << 0x3f)
   t43 = ((extract<0:0>((v5138 >> 0x3f)) == 0) ? v5138 : (v5138 & (v5138 - 0x8000000000000000)))
   t44 = (v5281 | v5273)
   t45 = (v5290 - v5283)
   t46 = zext<?>(v5483)
   t47 = zext<?>(v5488)
   t48 = zext<?>(v5496)
   t49 = zext<?>(v5499)
   t50 = zext<?>(v5508)
   t51 = concat(0x0, (((~(v5536) & ~(v5540)) == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v5544)
   t53 = zext<?>(v5553)
   t54 = zext<?>(v5556)
   t55 = zext<?>(v5572)
   t56 = (v5573 << 0x15)
   t57 = (v5509 | v5583)
   t58 = zext<?>(v5597)
   t59 = zext<?>(v5625)
   t60 = concat(0x0, (((~(v5643) & ~(v5647)) == 1) ? 0x1 : 0x0))
   t61 = concat(0x0, ((v5663 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v5667)
   t63 = zext<?>(v5670)
   t64 = zext<?>(v5678)
   t65 = zext<?>(v5686)
   t66 = zext<?>(v5689)
   t67 = zext<?>(v5705)
   t68 = (v5706 << 0x2a)
   t69 = (v5590 & v5723)
   t70 = (v5725 | v5716)
   t71 = zext<?>(v5746)
   t72 = zext<?>(v5754)
   t73 = concat(extract<63:8>(v5755), (((~(v5764) & ~(v5768)) == 1) ? 0x1 : 0x0))
   t74 = concat(extract<63:8>(v5755), ((((~(v5764) & ~(v5768)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v5164)))
   t75 = concat(extract<63:8>(v5690), (((~(v5781) & ~(v5785)) == 1) ? 0x1 : 0x0))
   t76 = concat(0x0, (((v5663 == 1) ? 0x1 : 0x0) & (((~(v5536) & ~(v5540)) == 1) ? 0x1 : 0x0)))
   t77 = concat(0x0, ((((~(v5643) & ~(v5647)) == 1) ? 0x1 : 0x0) | (((v5663 == 1) ? 0x1 : 0x0) & (((~(v5536) & ~(v5540)) == 1) ? 0x1 : 0x0))))
   t78 = concat(0x0, ((v5816 == 1) ? 0x1 : 0x0))
   t79 = concat(0x0, (((v5816 == 1) ? 0x1 : 0x0) & ((((~(v5643) & ~(v5647)) == 1) ? 0x1 : 0x0) | (((v5663 == 1) ? 0x1 : 0x0) & (((~(v5536) & ~(v5540)) == 1) ? 0x1 : 0x0)))))
   t80 = concat(0x0, ((((v5816 == 1) ? 0x1 : 0x0) & ((((~(v5643) & ~(v5647)) == 1) ? 0x1 : 0x0) | (((v5663 == 1) ? 0x1 : 0x0) & (((~(v5536) & ~(v5540)) == 1) ? 0x1 : 0x0)))) | (((~(v5781) & ~(v5785)) == 1) ? 0x1 : 0x0)))
   t81 = concat(0x0, (((((v5816 == 1) ? 0x1 : 0x0) & ((((~(v5643) & ~(v5647)) == 1) ? 0x1 : 0x0) | (((v5663 == 1) ? 0x1 : 0x0) & (((~(v5536) & ~(v5540)) == 1) ? 0x1 : 0x0)))) | (((~(v5781) & ~(v5785)) == 1) ? 0x1 : 0x0)) ^ ((((~(v5764) & ~(v5768)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v5164))))
   t82 = zext<?>(v5842)
   t83 = (v5843 << 0x3f)
   t84 = ((extract<0:0>((v5732 >> 0x3f)) == 0) ? v5732 : (v5732 & (v5732 - 0x8000000000000000)))
   t85 = (v5853 | v5845)
   t86 = (v5915 - v5855)
   t87 = (v6157 ^ v6153)
   t88 = (v6159 * v6153)
   t89 = (v6170 >> 0x3c)
   t90 = (v6179 >> 0x20)
   t91 = (v6181 >> (zext<64>(extract<7:0>(v6172)) & 0x3f))
   t92 = (v6188 ^ v6166)
   t93 = (v6205 * v6153)
   t94 = (v6218 ^ v6216)
   t95 = (v6220 * v6216)
   t96 = (v6231 >> 0x3c)
   t97 = (v6240 >> 0x20)
   t98 = (v6242 >> (zext<64>(extract<7:0>(v6233)) & 0x3f))
   t99 = (v6249 ^ v6227)
  t100 = (v6256 * v6216)
  t101 = (v6212 ^ v6263)
  t102 = (v6276 ^ v6274)
  t103 = (v6278 * v6274)
  t104 = (v6289 >> 0x3c)
  t105 = (v6298 >> 0x20)
  t106 = (v6300 >> (zext<64>(extract<7:0>(v6291)) & 0x3f))
  t107 = (v6314 ^ v6267)
  t108 = (v6307 ^ v6285)
  t109 = (v6336 * v6274)
  t110 = (v6343 ^ v6263)
  t111 = (v6354 ^ v6347)
  t112 = (v6356 | v6323)
  t113 = concat(0x0, ((v6443 == 1) ? 0x1 : 0x0))
  t114 = (v6155 ^ v6447)
  t115 = (v6449 * v6447)
  t116 = (v6460 >> 0x3c)
  t117 = (v6469 >> 0x20)
  t118 = (v6471 >> (zext<64>(extract<7:0>(v6462)) & 0x3f))
  t119 = (v6478 ^ v6456)
  t120 = (v6485 * v6447)
  t121 = (v6492 ^ v6263)
  t122 = (v6503 ^ v6496)
  t123 = concat(0x0, ((v6510 == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v6527)
  t125 = (v6197 * v6535)
  t126 = -(v6564)
  t127 = (v6605 - v6564)
  t128 = (v6564 + v6593)
  t129 = (v6621 + v6631)
  t130 = (v6613 - v6631)
  t131 = (v6662 + v6654)
  t132 = (v6702 * v6568)
  t133 = -(v6737)
  t134 = (v6762 - v6737)
  t135 = (v6737 + v6593)
  t136 = (v6778 + v6788)
  t137 = (v6770 - v6788)
  t138 = (v6819 + v6811)
  t139 = (v6871 * v6568)
  t140 = -(v6916)
  t141 = (v6908 - v6916)
  t142 = (v6916 + v6593)
  t143 = (v6940 + v6948)
  t144 = (v6932 - v6948)
  t145 = (v6981 + v6973)
  t146 = (v7010 * v6568)
  t147 = (v6859 + v7018)
  t148 = -(v7018)
  t149 = (v7045 - v7018)
  t150 = (v7053 + v7081)
  t151 = (v7073 - v7081)
  t152 = (v7186 ^ v7182)
  t153 = (v7188 * v7182)
  t154 = (v7199 >> 0x3c)
  t155 = (v7208 >> 0x20)
  t156 = (v7210 >> (zext<64>(extract<7:0>(v7201)) & 0x3f))
  t157 = (v7226 ^ v7224)
  t158 = (v7230 * v7224)
  t159 = (v7241 >> 0x3c)
  t160 = (v7250 >> 0x20)
  t161 = (v7252 >> (zext<64>(extract<7:0>(v7243)) & 0x3f))
  t162 = (v7217 ^ v7195)
  t163 = (v7266 * v7182)
  t164 = (v7259 ^ v7237)
  t165 = (v7277 * v7224)
  t166 = (v7290 ^ v7288)
  t167 = (v7292 * v7288)
  t168 = (v7303 >> 0x3c)
  t169 = (v7312 >> 0x20)
  t170 = (v7314 >> (zext<64>(extract<7:0>(v7305)) & 0x3f))
  t171 = (v7321 ^ v7299)
  t172 = (v7328 * v7288)
  t173 = (v7335 ^ v7284)
  t174 = (v7348 ^ v7346)
  t175 = (v7350 * v7346)
  t176 = (v7361 >> 0x3c)
  t177 = (v7370 >> 0x20)
  t178 = (v7372 >> (zext<64>(extract<7:0>(v7363)) & 0x3f))
  t179 = (v7386 ^ v7339)
  t180 = (v7379 ^ v7357)
  t181 = (v7395 * v7346)
  t182 = (v7402 ^ v7284)
  t183 = (v7413 ^ v7406)
  t184 = (v7273 ^ v7284)
  t185 = (v7506 + v7488)
  t186 = (v7415 | v7388)
  t187 = concat(0x0, ((v7528 == 1) ? 0x1 : 0x0))
  t188 = (v7545 ^ v7543)
  t189 = (v7547 * v7543)
  t190 = (v7558 >> 0x3c)
  t191 = (v7567 >> 0x20)
  t192 = (v7569 >> (zext<64>(extract<7:0>(v7560)) & 0x3f))
  t193 = (v7576 ^ v7554)
  t194 = (v7583 * v7543)
  t195 = (v7590 ^ v7284)
  t196 = (v7601 ^ v7594)
  t197 = concat(0x0, ((v7608 == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v7625)
  t199 = (v7648 ^ v7646)
  t200 = (v7650 * v7646)
  t201 = (v7661 >> 0x3c)
  t202 = (v7670 >> 0x20)
  t203 = (v7672 >> (zext<64>(extract<7:0>(v7663)) & 0x3f))
  t204 = (v7679 ^ v7657)
  t205 = (v7686 * v7646)
  t206 = (v7693 ^ v6263)
  t207 = (v7508 * v7633)
  t208 = (v7697 - v7704)
  t209 = (v7716 + v7708)
  t210 = (v7718 * v7022)
  t211 = (v7726 + v7704)
  t212 = (v7877 - v7772)
  t213 = (v8209 - v7772)
  t214 = (v8211 - v7891)
  t215 = (v8227 + v8219)
  t216 = (v7772 + v8272)
  t217 = (v8285 + v8287)
  t218 = (v8287 + v7772)
  t219 = (v8305 - v8297)
  t220 = (v8395 - v8341)
  t221 = (v8870 - v7772)
  t222 = (v8872 - v7891)
  t223 = (v8912 + v8904)
  t224 = (v8969 * v8967)
  t225 = (v8971 + v8975)
  t226 = (v8977 * v7626)
  t227 = (v8975 - v8985)
  t228 = (v9027 * v8967)
  t229 = (v9031 + v9019)
  t230 = (v9043 * v9029)
  t231 = (v9045 + v9019)
  t232 = (v9057 - v9029)
  t233 = (v8985 + v9067)
  t234 = (v9095 * v9136)
  t235 = (v9103 - v9138)
  t236 = (v9035 - v9138)
  t237 = (v9120 - v9138)
  t238 = (v9049 - v9138)
  t239 = (v9128 + v9138)
  t240 = (v9150 - v9184)
  t241 = (v9158 - v9184)
  t242 = (v9166 - v9184)
  t243 = (v9174 + v9184)
  t244 = (v9272 + v9264)
  t245 = -(v9318)
  t246 = (v9328 * v9136)
  t247 = (v9338 - v9330)
  t248 = (v9354 + v9330)
  t249 = (v9366 * v9318)
  t250 = (v9372 * v9318)
  t251 = (v9318 + v9358)
  t252 = (v9368 - v9358)
  t253 = (v9320 - v9358)
  t254 = (v9374 - v9358)
  t255 = -(v9529)
  t256 = -(v9564)
  t257 = -(v10255)
  t258 = (v10265 * v10303)
  t259 = (v10255 + v10305)
  t260 = -(v10333)
  t261 = (v10305 + v10359)
  t262 = -(v10363)
  t263 = (v10479 - v10359)
  t264 = (v10359 + v10333)
  t265 = (v10637 ^ v10633)
  t266 = (v10639 * v10633)
  t267 = (v10650 >> 0x3c)
  t268 = (v10659 >> 0x20)
  t269 = (v10661 >> (zext<64>(extract<7:0>(v10652)) & 0x3f))
  t270 = (v10635 ^ v10683)
  t271 = (v10685 * v10683)
  t272 = (v10696 >> 0x3c)
  t273 = (v10705 >> 0x20)
  t274 = (v10707 >> (zext<64>(extract<7:0>(v10698)) & 0x3f))
  t275 = zext<?>(v10721)
  t276 = zext<?>(v10729)
  t277 = zext<?>(v10734)
  t278 = zext<?>(v10742)
  t279 = zext<?>(v10747)
  t280 = concat(extract<63:8>(v10748), (extract<7:0>(v10747) ^ 0xd3))
  t281 = concat(extract<63:8>(v10748), ((extract<7:0>(v10747) ^ 0xd3) + 0x6))
  t282 = zext<?>(v10770)
  t283 = -(v10982)
  t284 = (v11015 | v7523)
  t285 = concat(0x0, ((v11022 == 0) ? 0x1 : 0x0))
  t286 = (v11026 | v6316)
  t287 = (v11028 | v6356)
  t288 = concat(0x0, ((v11047 == 0) ? 0x1 : 0x0))
  t289 = zext<?>(v11177)
  t290 = (v11178 | v10357)
  t291 = -(v11244)
  t292 = (v11279 + v2886)
  t293 = -(v11382)
  t294 = -(v11637)
  t295 = (v11649 * v10836)
  t296 = (v11661 - v11655)
  t297 = (v11677 + v11655)
  t298 = (v11689 * v11637)
  t299 = (v11637 + v11681)
  t300 = (v11651 - v11681)
  t301 = (v11691 - v11681)
  t302 = -(v11681)
  t303 = (v11798 + v7488)
  t304 = (v11800 * v11808)
  t305 = (v11814 - v11810)
  t306 = (v11824 + v11816)
  t307 = -(v11810)
  t308 = (v11850 - v11848)
  t309 = (v11866 + v11858)
  t310 = (v11810 + v11848)
  t311 = (v11892 + v11884)
  t312 = (v12010 * v11808)
  t313 = (v12016 * v11808)
  t314 = (v12022 + v12018)
  t315 = (v12024 * v11653)
  t316 = (v12018 - v12032)
  t317 = (v12044 + v12036)
  t318 = (v12036 - v12054)
  t319 = (v12066 + v12058)
  t320 = (v12088 + v12080)
  t321 = (v12110 + v12102)
  t322 = (v12012 + v11971)
  t323 = (v12124 + v12032)
  t324 = (v12132 + v12054)
  t325 = (v12164 + v11051)
  t326 = (v11981 + v12172)
  t327 = (v12180 + 0x63448)
  t328 = (v12362 * v12360)
  t329 = (v12368 >> 0x20)
  t330 = (v12377 >> 0x3c)
  t331 = (v12370 >> (zext<64>(extract<7:0>(v12379)) & 0x3f))
  t332 = (v12386 ^ v12364)
  t333 = (v12395 * v12360)
  t334 = (v12402 ^ v12356)
  t335 = (v12358 << 0x30)
  t336 = (v12413 | v12252)
  t337 = (v12427 * v12406)
  t338 = -(v12429)
  t339 = (v12445 * v12406)
  t340 = (v12451 ^ v12356)
  t341 = (v12453 ^ v12447)
  t342 = (v12467 * v12406)
  t343 = (v12473 - v12469)
  t344 = extract<63:56>(v2048)
  t345 = extract<55:48>(v2048)
  t346 = extract<47:40>(v2048)
  t347 = extract<39:32>(v2048)
  t348 = extract<31:24>(v2048)
  t349 = extract<23:16>(v2048)
  t350 = extract<15:8>(v2048)
  t351 = extract<63:56>(v2050)
  t352 = extract<55:48>(v2050)
  t353 = extract<47:40>(v2050)
  t354 = extract<39:32>(v2050)
  t355 = extract<31:24>(v2050)
  t356 = extract<23:16>(v2050)
  t357 = extract<15:8>(v2050)
  t358 = extract<63:56>(v2054)
  t359 = extract<55:48>(v2054)
  t360 = extract<47:40>(v2054)
  t361 = extract<39:32>(v2054)
  t362 = extract<31:24>(v2054)
  t363 = extract<23:16>(v2054)
  t364 = extract<15:8>(v2054)
  t365 = extract<63:56>(v2058)
  t366 = extract<55:48>(v2058)
  t367 = extract<47:40>(v2058)
  t368 = extract<39:32>(v2058)
  t369 = extract<31:24>(v2058)
  t370 = extract<23:16>(v2058)
  t371 = extract<15:8>(v2058)
  t372 = extract<63:56>(v2056)
  t373 = extract<55:48>(v2056)
  t374 = extract<47:40>(v2056)
  t375 = extract<39:32>(v2056)
  t376 = extract<31:24>(v2056)
  t377 = extract<23:16>(v2056)
  t378 = extract<15:8>(v2056)
  t379 = extract<63:56>(v2051)
  t380 = extract<55:48>(v2051)
  t381 = extract<47:40>(v2051)
  t382 = extract<39:32>(v2051)
  t383 = extract<31:24>(v2051)
  t384 = extract<23:16>(v2051)
  t385 = extract<15:8>(v2051)
  t386 = extract<63:56>(v2053)
  t387 = extract<55:48>(v2053)
  t388 = extract<47:40>(v2053)
  t389 = extract<39:32>(v2053)
  t390 = extract<31:24>(v2053)
  t391 = extract<23:16>(v2053)
  t392 = extract<15:8>(v2053)
  t393 = extract<63:56>(v2055)
  t394 = extract<55:48>(v2055)
  t395 = extract<47:40>(v2055)
  t396 = extract<39:32>(v2055)
  t397 = extract<31:24>(v2055)
  t398 = extract<23:16>(v2055)
  t399 = extract<15:8>(v2055)
  t400 = extract<63:56>(v2057)
  t401 = extract<55:48>(v2057)
  t402 = extract<47:40>(v2057)
  t403 = extract<39:32>(v2057)
  t404 = extract<31:24>(v2057)
  t405 = extract<23:16>(v2057)
  t406 = extract<15:8>(v2057)
  t407 = extract<63:56>(v2403)
  t408 = extract<55:48>(v2403)
  t409 = extract<47:40>(v2403)
  t410 = extract<39:32>(v2403)
  t411 = extract<31:24>(v2403)
  t412 = extract<23:16>(v2403)
  t413 = extract<15:8>(v2403)
  t414 = extract<63:56>(v2059)
  t415 = extract<55:48>(v2059)
  t416 = extract<47:40>(v2059)
  t417 = extract<39:32>(v2059)
  t418 = extract<31:24>(v2059)
  t419 = extract<23:16>(v2059)
  t420 = extract<15:8>(v2059)
  t421 = extract<63:56>(v2049)
  t422 = extract<55:48>(v2049)
  t423 = extract<47:40>(v2049)
  t424 = extract<39:32>(v2049)
  t425 = extract<31:24>(v2049)
  t426 = extract<23:16>(v2049)
  t427 = extract<15:8>(v2049)
  t428 = extract<63:56>(v3005)
  t429 = extract<55:48>(v3005)
  t430 = extract<47:40>(v3005)
  t431 = extract<39:32>(v3005)
  t432 = extract<31:24>(v3005)
  t433 = extract<23:16>(v3005)
  t434 = extract<15:8>(v3005)
  t435 = extract<63:56>(v3018)
  t436 = extract<55:48>(v3018)
  t437 = extract<47:40>(v3018)
  t438 = extract<39:32>(v3018)
  t439 = extract<31:24>(v3018)
  t440 = extract<23:16>(v3018)
  t441 = extract<15:8>(v3018)
  t442 = extract<63:56>(v3044)
  t443 = extract<55:48>(v3044)
  t444 = extract<47:40>(v3044)
  t445 = extract<39:32>(v3044)
  t446 = extract<31:24>(v3044)
  t447 = extract<23:16>(v3044)
  t448 = extract<15:8>(v3044)
  t449 = extract<63:56>(v3057)
  t450 = extract<55:48>(v3057)
  t451 = extract<47:40>(v3057)
  t452 = extract<39:32>(v3057)
  t453 = extract<31:24>(v3057)
  t454 = extract<23:16>(v3057)
  t455 = extract<15:8>(v3057)
  t456 = extract<63:56>(v3085)
  t457 = extract<55:48>(v3085)
  t458 = extract<47:40>(v3085)
  t459 = extract<39:32>(v3085)
  t460 = extract<31:24>(v3085)
  t461 = extract<23:16>(v3085)
  t462 = extract<15:8>(v3085)
  t463 = extract<63:56>(v3111)
  t464 = extract<55:48>(v3111)
  t465 = extract<47:40>(v3111)
  t466 = extract<39:32>(v3111)
  t467 = extract<31:24>(v3111)
  t468 = extract<23:16>(v3111)
  t469 = extract<15:8>(v3111)
  t470 = extract<63:56>(v3137)
  t471 = extract<55:48>(v3137)
  t472 = extract<47:40>(v3137)
  t473 = extract<39:32>(v3137)
  t474 = extract<31:24>(v3137)
  t475 = extract<23:16>(v3137)
  t476 = extract<15:8>(v3137)
  t477 = extract<63:56>(v3150)
  t478 = extract<55:48>(v3150)
  t479 = extract<47:40>(v3150)
  t480 = extract<39:32>(v3150)
  t481 = extract<31:24>(v3150)
  t482 = extract<23:16>(v3150)
  t483 = extract<15:8>(v3150)
  t484 = extract<63:56>(v3189)
  t485 = extract<55:48>(v3189)
  t486 = extract<47:40>(v3189)
  t487 = extract<39:32>(v3189)
  t488 = extract<31:24>(v3189)
  t489 = extract<23:16>(v3189)
  t490 = extract<15:8>(v3189)
  t491 = extract<63:56>(v2886)
  t492 = extract<55:48>(v2886)
  t493 = extract<47:40>(v2886)
  t494 = extract<39:32>(v2886)
  t495 = extract<31:24>(v2886)
  t496 = extract<23:16>(v2886)
  t497 = extract<15:8>(v2886)
  t498 = extract<31:0>(v4801)
  t499 = (v4807 & 0x1fffff)
  t500 = extract<31:24>(v4810)
  t501 = extract<23:16>(v4810)
  t502 = extract<15:8>(v4810)
  t503 = (v4827 & 0x1fffff)
  t504 = (v4838 + 0x8)
  t505 = (v4841 & 0x1fffff)
  t506 = extract<31:0>(v4884)
  t507 = (v4891 & 0x1fffff)
  t508 = extract<31:24>(v4894)
  t509 = extract<23:16>(v4894)
  t510 = extract<15:8>(v4894)
  t511 = (v4936 & 0x1fffff)
  t512 = (v4850 - v4830)
  t513 = (extract<31:0>(v4884) + zext<?>(v4949))
  t514 = (v4957 & 0x1fffff)
  t515 = extract<31:0>(v5014)
  t516 = (v5021 & 0x1fffff)
  t517 = extract<31:24>(v5024)
  t518 = extract<23:16>(v5024)
  t519 = extract<15:8>(v5024)
  t520 = (v5088 & 0x1fffff)
  t521 = (v4993 - v4939)
  t522 = (v5088 + zext<?>(v5105))
  t523 = (v5111 & 0x1fffff)
  t524 = extract<63:56>(v5164)
  t525 = extract<55:48>(v5164)
  t526 = extract<47:40>(v5164)
  t527 = extract<39:32>(v5164)
  t528 = extract<31:24>(v5164)
  t529 = extract<23:16>(v5164)
  t530 = extract<15:8>(v5164)
  t531 = extract<31:0>(v5164)
  t532 = (v5095 - v5145)
  t533 = ((((~(v5192) & ~(v5196)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v5164))
  t534 = zext<?>(v5269)
  t535 = extract<63:56>(v5012)
  t536 = extract<55:48>(v5012)
  t537 = extract<47:40>(v5012)
  t538 = extract<39:32>(v5012)
  t539 = extract<31:24>(v5012)
  t540 = extract<23:16>(v5012)
  t541 = extract<15:8>(v5012)
  t542 = extract<31:0>(v5012)
  t543 = (v5483 & 0x1fffff)
  t544 = extract<31:0>(v5470)
  t545 = (v5496 + 0x8)
  t546 = (v5499 & 0x1fffff)
  t547 = (v4810 - v5488)
  t548 = extract<31:0>(v5542)
  t549 = extract<31:0>((v5545 + v4884))
  t550 = (v5553 & 0x1fffff)
  t551 = (v5508 - v5488)
  t552 = ((extract<31:0>(v4884) + v5544) + zext<?>(v5566))
  t553 = (v5572 & 0x1fffff)
  t554 = (v4894 - v5556)
  t555 = (v5544 & 0x1fffff)
  t556 = extract<31:0>(v5665)
  t557 = (v5667 & extract<31:0>(v5542))
  t558 = (v5670 | extract<31:0>(v5649))
  t559 = extract<31:0>((v5679 + v5626))
  t560 = (v5686 & 0x1fffff)
  t561 = (v5597 - v5556)
  t562 = ((v5625 + v5678) + zext<?>(v5699))
  t563 = (v5705 & 0x1fffff)
  t564 = (v5689 - v5754)
  t565 = (v5024 - v5689)
  t566 = (v5678 & 0x1fffff)
  t567 = (((((v5816 == 1) ? 0x1 : 0x0) & ((((~(v5643) & ~(v5647)) == 1) ? 0x1 : 0x0) | (((v5663 == 1) ? 0x1 : 0x0) & (((~(v5536) & ~(v5540)) == 1) ? 0x1 : 0x0)))) | (((~(v5781) & ~(v5785)) == 1) ? 0x1 : 0x0)) ^ ((((~(v5764) & ~(v5768)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v5164)))
  t568 = zext<?>(v5841)
  t569 = extract<63:56>(v5855)
  t570 = extract<55:48>(v5855)
  t571 = extract<47:40>(v5855)
  t572 = extract<39:32>(v5855)
  t573 = extract<31:24>(v5855)
  t574 = extract<23:16>(v5855)
  t575 = extract<15:8>(v5855)
  t576 = extract<63:56>(v5925)
  t577 = extract<55:48>(v5925)
  t578 = extract<47:40>(v5925)
  t579 = extract<39:32>(v5925)
  t580 = extract<31:24>(v5925)
  t581 = extract<23:16>(v5925)
  t582 = extract<15:8>(v5925)
  t583 = extract<63:56>(v6316)
  t584 = extract<55:48>(v6316)
  t585 = extract<47:40>(v6316)
  t586 = extract<39:32>(v6316)
  t587 = extract<31:24>(v6316)
  t588 = extract<23:16>(v6316)
  t589 = extract<15:8>(v6316)
  t590 = extract<63:56>(v6356)
  t591 = extract<55:48>(v6356)
  t592 = extract<47:40>(v6356)
  t593 = extract<39:32>(v6356)
  t594 = extract<31:24>(v6356)
  t595 = extract<23:16>(v6356)
  t596 = extract<15:8>(v6356)
  t597 = extract<63:56>(v6505)
  t598 = extract<55:48>(v6505)
  t599 = extract<47:40>(v6505)
  t600 = extract<39:32>(v6505)
  t601 = extract<31:24>(v6505)
  t602 = extract<23:16>(v6505)
  t603 = extract<15:8>(v6505)
  t604 = (extract<31:0>(v6525) & extract<31:0>(v6445))
  t605 = extract<63:56>(v6635)
  t606 = extract<55:48>(v6635)
  t607 = extract<47:40>(v6635)
  t608 = extract<39:32>(v6635)
  t609 = extract<31:24>(v6635)
  t610 = extract<23:16>(v6635)
  t611 = extract<15:8>(v6635)
  t612 = extract<63:56>(v6664)
  t613 = extract<55:48>(v6664)
  t614 = extract<47:40>(v6664)
  t615 = extract<39:32>(v6664)
  t616 = extract<31:24>(v6664)
  t617 = extract<23:16>(v6664)
  t618 = extract<15:8>(v6664)
  t619 = extract<63:56>(v6792)
  t620 = extract<55:48>(v6792)
  t621 = extract<47:40>(v6792)
  t622 = extract<39:32>(v6792)
  t623 = extract<31:24>(v6792)
  t624 = extract<23:16>(v6792)
  t625 = extract<15:8>(v6792)
  t626 = extract<63:56>(v6821)
  t627 = extract<55:48>(v6821)
  t628 = extract<47:40>(v6821)
  t629 = extract<39:32>(v6821)
  t630 = extract<31:24>(v6821)
  t631 = extract<23:16>(v6821)
  t632 = extract<15:8>(v6821)
  t633 = extract<63:56>(v6954)
  t634 = extract<55:48>(v6954)
  t635 = extract<47:40>(v6954)
  t636 = extract<39:32>(v6954)
  t637 = extract<31:24>(v6954)
  t638 = extract<23:16>(v6954)
  t639 = extract<15:8>(v6954)
  t640 = extract<63:56>(v6568)
  t641 = extract<55:48>(v6568)
  t642 = extract<47:40>(v6568)
  t643 = extract<39:32>(v6568)
  t644 = extract<31:24>(v6527)
  t645 = extract<23:16>(v6527)
  t646 = extract<15:8>(v6527)
  t647 = extract<63:56>(v7085)
  t648 = extract<55:48>(v7085)
  t649 = extract<47:40>(v7085)
  t650 = extract<39:32>(v7085)
  t651 = extract<31:24>(v7085)
  t652 = extract<23:16>(v7085)
  t653 = extract<15:8>(v7085)
  t654 = extract<63:56>(v7488)
  t655 = extract<55:48>(v7488)
  t656 = extract<47:40>(v7488)
  t657 = extract<39:32>(v7488)
  t658 = extract<31:24>(v7488)
  t659 = extract<23:16>(v7488)
  t660 = extract<15:8>(v7488)
  t661 = extract<63:56>(v7523)
  t662 = extract<55:48>(v7523)
  t663 = extract<47:40>(v7523)
  t664 = extract<39:32>(v7523)
  t665 = extract<31:24>(v7523)
  t666 = extract<23:16>(v7523)
  t667 = extract<15:8>(v7523)
  t668 = extract<63:56>(v7603)
  t669 = extract<55:48>(v7603)
  t670 = extract<47:40>(v7603)
  t671 = extract<39:32>(v7603)
  t672 = extract<31:24>(v7603)
  t673 = extract<23:16>(v7603)
  t674 = extract<15:8>(v7603)
  t675 = (extract<31:0>(v7623) & extract<31:0>(v7541))
  t676 = extract<63:56>(v7626)
  t677 = extract<55:48>(v7626)
  t678 = extract<47:40>(v7626)
  t679 = extract<39:32>(v7626)
  t680 = extract<31:24>(v7625)
  t681 = extract<23:16>(v7625)
  t682 = extract<15:8>(v7625)
  t683 = extract<63:56>(v7891)
  t684 = extract<55:48>(v7891)
  t685 = extract<47:40>(v7891)
  t686 = extract<39:32>(v7891)
  t687 = extract<31:24>(v7891)
  t688 = extract<23:16>(v7891)
  t689 = extract<15:8>(v7891)
  t690 = extract<63:56>(v7772)
  t691 = extract<55:48>(v7772)
  t692 = extract<47:40>(v7772)
  t693 = extract<39:32>(v7772)
  t694 = extract<31:24>(v7772)
  t695 = extract<23:16>(v7772)
  t696 = extract<15:8>(v7772)
  t697 = extract<63:56>(v8948)
  t698 = extract<55:48>(v8948)
  t699 = extract<47:40>(v8948)
  t700 = extract<39:32>(v8948)
  t701 = extract<31:24>(v8948)
  t702 = extract<23:16>(v8948)
  t703 = extract<15:8>(v8948)
  t704 = extract<63:56>(v9297)
  t705 = extract<55:48>(v9297)
  t706 = extract<47:40>(v9297)
  t707 = extract<39:32>(v9297)
  t708 = extract<31:24>(v9297)
  t709 = extract<23:16>(v9297)
  t710 = extract<15:8>(v9297)
  t711 = extract<63:56>(v9473)
  t712 = extract<55:48>(v9473)
  t713 = extract<47:40>(v9473)
  t714 = extract<39:32>(v9473)
  t715 = extract<31:24>(v9473)
  t716 = extract<23:16>(v9473)
  t717 = extract<15:8>(v9473)
  t718 = extract<63:56>(v9543)
  t719 = extract<55:48>(v9543)
  t720 = extract<47:40>(v9543)
  t721 = extract<39:32>(v9543)
  t722 = extract<31:24>(v9543)
  t723 = extract<23:16>(v9543)
  t724 = extract<15:8>(v9543)
  t725 = extract<63:56>(v9578)
  t726 = extract<55:48>(v9578)
  t727 = extract<47:40>(v9578)
  t728 = extract<39:32>(v9578)
  t729 = extract<31:24>(v9578)
  t730 = extract<23:16>(v9578)
  t731 = extract<15:8>(v9578)
  t732 = (extract<31:0>(v10646) ^ extract<31:0>(v10668))
  t733 = (0x5a8e91cb * v10721)
  t734 = (extract<31:0>(v10692) ^ extract<31:0>(v10714))
  t735 = (0xe4a5aead * v10734)
  t736 = (v10742 ^ v10729)
  t737 = extract<31:0>(v10762)
  t738 = extract<63:56>(v11051)
  t739 = extract<55:48>(v11051)
  t740 = extract<47:40>(v11051)
  t741 = extract<39:32>(v11051)
  t742 = extract<31:24>(v11051)
  t743 = extract<23:16>(v11051)
  t744 = extract<15:8>(v11051)
  t745 = extract<63:56>(v11064)
  t746 = extract<55:48>(v11064)
  t747 = extract<47:40>(v11064)
  t748 = extract<39:32>(v11064)
  t749 = extract<31:24>(v11064)
  t750 = extract<23:16>(v11064)
  t751 = extract<15:8>(v11064)
  t752 = extract<63:56>(v11077)
  t753 = extract<55:48>(v11077)
  t754 = extract<47:40>(v11077)
  t755 = extract<39:32>(v11077)
  t756 = extract<31:24>(v11077)
  t757 = extract<23:16>(v11077)
  t758 = extract<15:8>(v11077)
  t759 = extract<63:56>(v11103)
  t760 = extract<55:48>(v11103)
  t761 = extract<47:40>(v11103)
  t762 = extract<39:32>(v11103)
  t763 = extract<31:24>(v11103)
  t764 = extract<23:16>(v11103)
  t765 = extract<15:8>(v11103)
  t766 = extract<63:56>(v11116)
  t767 = extract<55:48>(v11116)
  t768 = extract<47:40>(v11116)
  t769 = extract<39:32>(v11116)
  t770 = extract<31:24>(v11116)
  t771 = extract<23:16>(v11116)
  t772 = extract<15:8>(v11116)
  t773 = extract<63:56>(v10561)
  t774 = extract<55:48>(v10561)
  t775 = extract<47:40>(v10561)
  t776 = extract<39:32>(v10561)
  t777 = extract<31:24>(v10561)
  t778 = extract<23:16>(v10561)
  t779 = extract<15:8>(v10561)
  t780 = extract<63:56>(v11006)
  t781 = extract<55:48>(v11006)
  t782 = extract<47:40>(v11006)
  t783 = extract<39:32>(v11006)
  t784 = extract<31:24>(v11006)
  t785 = extract<23:16>(v11006)
  t786 = extract<15:8>(v11006)
  t787 = (extract<31:0>(v11175) & extract<31:0>(v11024))
  t788 = extract<63:56>(v11260)
  t789 = extract<55:48>(v11260)
  t790 = extract<47:40>(v11260)
  t791 = extract<39:32>(v11260)
  t792 = extract<31:24>(v11260)
  t793 = extract<23:16>(v11260)
  t794 = extract<15:8>(v11260)
  t795 = extract<63:56>(v11398)
  t796 = extract<55:48>(v11398)
  t797 = extract<47:40>(v11398)
  t798 = extract<39:32>(v11398)
  t799 = extract<31:24>(v11398)
  t800 = extract<23:16>(v11398)
  t801 = extract<15:8>(v11398)
  t802 = extract<63:56>(v11779)
  t803 = extract<55:48>(v11779)
  t804 = extract<47:40>(v11779)
  t805 = extract<39:32>(v11779)
  t806 = extract<31:24>(v11779)
  t807 = extract<23:16>(v11779)
  t808 = extract<15:8>(v11779)
  t809 = extract<63:56>(v11906)
  t810 = extract<55:48>(v11906)
  t811 = extract<47:40>(v11906)
  t812 = extract<39:32>(v11906)
  t813 = extract<31:24>(v11906)
  t814 = extract<23:16>(v11906)
  t815 = extract<15:8>(v11906)
  t816 = extract<63:56>(v12234)
  t817 = extract<55:48>(v12234)
  t818 = extract<47:40>(v12234)
  t819 = extract<39:32>(v12234)
  t820 = extract<31:24>(v12234)
  t821 = extract<23:16>(v12234)
  t822 = extract<15:8>(v12234)
  t823 = extract<63:56>(v12242)
  t824 = extract<55:48>(v12242)
  t825 = extract<47:40>(v12242)
  t826 = extract<39:32>(v12242)
  t827 = extract<31:24>(v12242)
  t828 = extract<23:16>(v12242)
  t829 = extract<15:8>(v12242)
  t830 = extract<63:56>(v12274)
  t831 = extract<55:48>(v12274)
  t832 = extract<47:40>(v12274)
  t833 = extract<39:32>(v12274)
  t834 = extract<31:24>(v12274)
  t835 = extract<23:16>(v12274)
  t836 = extract<15:8>(v12274)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400378d4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14173d1d1: mov rbp, rsp
    rbp = v2770;

    // 0x14173d1db: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14173d225: mov rdi, rsi
    rdi = v2871;

    // 0x14173d22c: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x14173d23b: mov rax, rsi
    rax = v2888;

    // 0x14173d23e: mov r11, rsi
    r11 = v2888;

    // 0x14173d241: sub rax, r8
    rax = t1;

    // 0x14173d244: mov rdx, rcx
    rdx = v2841;

    // 0x14173d247: or rdx, rdi
    rdx = v2873;

    // 0x14173d24a: mov rcx, rdx
    rcx = v2904;

    // 0x14173d24d: mov r10, rdx
    r10 = v2904;

    // 0x14173d297: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x14173d2a2: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x14173d2ab: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x14173d2c3: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14173d2cf: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x14173d2de: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14173d2e6: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14173d2f5: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14173d304: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14173d313: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x14173d331: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x14173d340: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x14173d36d: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14173d38f: mov rdx, rax
    rdx = v2894;

    // 0x14173d392: sub rdx, rcx
    rdx = t2;

    // 0x14173d39f: add rsi, rdx
    rsi = t3;

    // 0x14173d3a6: add rcx, r8
    rcx = t4;

    // 0x14173d3b0: add rcx, rsi
    rcx = v3254;

    // 0x14173d3cf: sub rax, rcx
    rax = t5;

    // 0x14173d3dc: add rdx, rax
    rdx = t6;

    // 0x14173d3e7: add rcx, r8
    rcx = t7;

    // 0x14173d3ea: add rcx, rdx
    rcx = v3344;

    // 0x14173d446: mov rsi, r11
    rsi = v2892;

    // 0x14173d453: sub rcx, rdx
    rcx = v3471;

    // 0x14173d459: add rax, rdx
    rax = v3487;

    // 0x14173d460: add rax, rcx
    rax = v3495;

    // 0x14173d47d: mov rcx, rdi
    rcx = v3404;

    // 0x14173d49a: mov r9, rsi
    r9 = v3517;

    // 0x14173d49d: xor r9, r8
    r9 = v3548;

    // 0x14173d4a4: mov rcx, r9
    rcx = v3559;

    // 0x14173d4ab: mov rdi, r9
    rdi = v3559;

    // 0x14173d4c2: mov r11, rsi
    r11 = v3517;

    // 0x14173d4c5: xor r11, r10
    r11 = v3595;

    // 0x14173d4cc: mov rcx, r11
    rcx = v3606;

    // 0x14173d4d3: mov r9, r11
    r9 = v3606;

    // 0x14173d4f5: mov r10, rsi
    r10 = v3517;

    // 0x14173d4f8: xor r10, r8
    r10 = v3657;

    // 0x14173d4ff: mov rcx, r10
    rcx = v3668;

    // 0x14173d506: mov r11, r10
    r11 = v3668;

    // 0x14173d541: mov r10, rsi
    r10 = v3517;

    // 0x14173d544: xor r10, r9
    r10 = v3740;

    // 0x14173d54b: mov rcx, r10
    rcx = v3751;

    // 0x14173d552: mov r11, r10
    r11 = v3751;

    // 0x14173d607: mov r8, r15
    r8 = v3070;

    // 0x14173d60e: mov rsi, r15
    rsi = v3070;

    // 0x14173d63c: mov rbx, rdx
    rbx = v4114;

    // 0x14173d63f: add rcx, rax
    rcx = v4086;

    // 0x14173d642: mov r13, qword ptr [rbp - 0x68]
    r13 = v2811;

    // 0x14173d646: imul rcx, r13
    rcx = v4122;

    // 0x14173d6c3: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2871;

    // 0x14173d6cf: add r8, rdi
    r8 = v4241;

    // 0x14173d6e0: mov r11, r14
    r11 = v2792;

    // 0x14173d721: mov r10, qword ptr [rbp - 0x98]
    r10 = v3072;

    // 0x14173d72b: mov r8, rsi
    r8 = v4350;

    // 0x14173d73e: mov r8, r10
    r8 = v4348;

    // 0x14173d75f: mov r15, rbx
    r15 = v4120;

    // 0x14173d766: add rdi, r9
    rdi = v4400;

    // 0x14173d77f: mov r14, r13
    r14 = v4130;

    // 0x14173d782: imul rdi, r13
    rdi = v4425;

    // 0x14173d796: mov r9, qword ptr [rbp - 0x58]
    r9 = v2871;

    // 0x14173d7e7: mov rdx, r10
    rdx = v4348;

    // 0x14173d7ea: mov r13, qword ptr [rbp - 0x28]
    r13 = v3070;

    // 0x14173d801: mov rdi, r11
    rdi = v4299;

    // 0x14173d818: add rsi, rcx
    rsi = v4610;

    // 0x14173d81b: imul rsi, r14
    rsi = v4622;

    // 0x14173d865: add rax, rdx
    rax = v4713;

    // 0x14173d89e: add r8, rdx
    r8 = v4759;

    // 0x14173d8b6: imul r8, qword ptr [rbp - 0x80]
    r8 = t8;

    // 0x14173d8c1: mov eax, r8d
    rax = t9;

    // 0x14173d8c4: and eax, r9d
    rax = t10;

    // 0x14173d8c7: mov ebx, eax
    rbx = t10;

    // 0x14173d8cc: lea eax, [rcx + r8]
    rax = t11;

    // 0x14173d8d0: and eax, r9d
    rax = t12;

    // 0x14173d8d3: lea esi, [rcx + r8]
    rsi = t13;

    // 0x14173d8d7: add esi, 8
    rsi = t14;

    // 0x14173d8da: and esi, r9d
    rsi = t15;

    // 0x14173d8dd: mov r14, rcx
    r14 = v4735;

    // 0x14173d8e0: mov rdx, rcx
    rdx = v4735;

    // 0x14173d8ee: mov rdi, r8
    rdi = v4801;

    // 0x14173d8f1: mov r10, r8
    r10 = v4801;

    // 0x14173d8f4: shr rdi, 0x15
    rdi = t16;

    // 0x14173d8f8: mov ecx, edi
    rcx = t17;

    // 0x14173d8fa: and ecx, r9d
    rcx = t18;

    // 0x14173d912: lea r15d, [r14 + rdi]
    r15 = t19;

    // 0x14173d916: and r15d, r13d
    r15 = t20;

    // 0x14173d91e: adc eax, edi
    rax = t21;

    // 0x14173d927: mov r12d, eax
    r12 = t21;

    // 0x14173d92a: shl rax, 0x15
    rax = t22;

    // 0x14173d92e: or rsi, rax
    rsi = t23;

    // 0x14173d931: and r12d, r13d
    r12 = t24;

    // 0x14173d934: mov r9, rdx
    r9 = v4860;

    // 0x14173d93b: mov rdx, r10
    rdx = v4882;

    // 0x14173d93e: mov rbx, r10
    rbx = v4882;

    // 0x14173d941: shr rdx, 0x2a
    rdx = t25;

    // 0x14173d945: mov eax, edx
    rax = t26;

    // 0x14173d947: and eax, r13d
    rax = t27;

    // 0x14173d96e: lea eax, [r9 + rdx]
    rax = t28;

    // 0x14173d972: lea r13d, [r14 + rax]
    r13 = t28;

    // 0x14173d97b: and r13d, ecx
    r13 = t29;

    // 0x14173d981: adc eax, r14d
    rax = t30;

    // 0x14173d984: mov r12d, eax
    r12 = t30;

    // 0x14173d987: shl rax, 0x2a
    rax = t31;

    // 0x14173d995: and rsi, r15
    rsi = t32;

    // 0x14173d998: or rsi, rax
    rsi = t33;

    // 0x14173d99b: and r12d, ecx
    r12 = t34;

    // 0x14173d99e: mov rax, qword ptr [rbp - 0x128]
    rax = v4735;

    // 0x14173d9a9: mov rcx, rbx
    rcx = v5012;

    // 0x14173d9ac: shr rcx, 0x3f
    rcx = t35;

    // 0x14173d9b4: xor eax, ecx
    rax = t36;

    // 0x14173d9b9: seta r12b
    r12 = t37;

    // 0x14173d9bd: xor r12b, al
    r12 = t38;

    // 0x14173d9c4: seta al
    rax = t39;

    // 0x14173d9e1: xor r8b, r12b
    r8 = t40;

    // 0x14173d9e4: movzx eax, r8b
    rax = t41;

    // 0x14173d9e8: shl rax, 0x3f
    rax = t42;

    // 0x14173d9ec: btr rsi, 0x3f
    rsi = t43;

    // 0x14173d9f1: or rsi, rax
    rsi = t44;

    // 0x14173d9fb: sub rax, rsi
    rax = t45;

    // 0x14173d9fe: mov r10, qword ptr [rbp - 0x68]
    r10 = v2811;

    // 0x14173da02: imul rax, r10
    rax = v5292;

    // 0x14173da14: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4598;

    // 0x14173da1f: mov rax, qword ptr [rbp - 0x10]
    rax = v3404;

    // 0x14173da40: mov rax, r9
    rax = v5312;

    // 0x14173da58: add r9, r8
    r9 = v5371;

    // 0x14173da5b: imul r9, r10
    r9 = v5383;

    // 0x14173da92: add rsi, r8
    rsi = v5446;

    // 0x14173daa3: mov rcx, rbx
    rcx = v5012;

    // 0x14173daad: lea eax, [r14 + rbx]
    rax = t46;

    // 0x14173dab6: and eax, ebx
    rax = t47;

    // 0x14173dab8: lea r13d, [r14 + rcx]
    r13 = t48;

    // 0x14173dabc: add r13d, 8
    r13 = t49;

    // 0x14173dac0: and r13d, ebx
    r13 = t50;

    // 0x14173dac9: mov r9, r14
    r9 = v5468;

    // 0x14173dad5: seta sil
    rsi = t51;

    // 0x14173dad9: add r9d, esi
    r9 = t52;

    // 0x14173dadc: lea r10d, [r9 + rdi]
    r10 = t53;

    // 0x14173dae0: and r10d, r12d
    r10 = t54;

    // 0x14173dae6: adc edi, r9d
    rdi = t55;

    // 0x14173dae9: mov r11d, edi
    r11 = t55;

    // 0x14173daec: shl rdi, 0x15
    rdi = t56;

    // 0x14173daf0: or r13, rdi
    r13 = t57;

    // 0x14173daf3: and r11d, r12d
    r11 = t58;

    // 0x14173daf6: mov rdi, r14
    rdi = v5468;

    // 0x14173db04: add edx, edi
    rdx = t59;

    // 0x14173db0c: seta bl
    rbx = t60;

    // 0x14173db18: sete cl
    rcx = t61;

    // 0x14173db1b: mov r9d, ecx
    r9 = t62;

    // 0x14173db1e: and r9d, esi
    r9 = t63;

    // 0x14173db21: or r9d, ebx
    r9 = t64;

    // 0x14173db24: lea eax, [r9 + rdx]
    rax = t65;

    // 0x14173db28: and eax, r12d
    rax = t66;

    // 0x14173db2e: adc edx, r9d
    rdx = t67;

    // 0x14173db31: mov r10d, edx
    r10 = t67;

    // 0x14173db34: shl rdx, 0x2a
    rdx = t68;

    // 0x14173db42: and r13, r8
    r13 = t69;

    // 0x14173db45: or r13, rdx
    r13 = t70;

    // 0x14173db4c: xor r14d, dword ptr [rbp - 0x38]
    r14 = t71;

    // 0x14173db50: and r10d, r12d
    r10 = t72;

    // 0x14173db56: seta r10b
    r10 = t73;

    // 0x14173db5a: xor r10b, r14b
    r10 = t74;

    // 0x14173db60: seta al
    rax = t75;

    // 0x14173db63: and cl, sil
    rcx = t76;

    // 0x14173db66: or bl, cl
    rbx = t77;

    // 0x14173db68: add r9d, edi
    r9 = t64;

    // 0x14173db72: sete cl
    rcx = t78;

    // 0x14173db75: and cl, bl
    rcx = t79;

    // 0x14173db77: or cl, al
    rcx = t80;

    // 0x14173db79: xor cl, r10b
    rcx = t81;

    // 0x14173db7c: movzx eax, cl
    rax = t82;

    // 0x14173db7f: shl rax, 0x3f
    rax = t83;

    // 0x14173db83: btr r13, 0x3f
    r13 = t84;

    // 0x14173db88: or r13, rax
    r13 = t85;

    // 0x14173dbad: mov rdi, rdx
    rdi = v5875;

    // 0x14173dbc6: sub rsi, r13
    rsi = t86;

    // 0x14173dbc9: imul rsi, qword ptr [rbp - 0x68]
    rsi = v5917;

    // 0x14173dc06: mov r13, qword ptr [rbp - 0x50]
    r13 = v4598;

    // 0x14173dc1a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3404;

    // 0x14173dc2a: sub rdx, rcx
    rdx = v6067;

    // 0x14173dc2d: mov rbx, rcx
    rbx = v6075;

    // 0x14173dc5a: mov rax, qword ptr [rbp - 0x98]
    rax = v3072;

    // 0x14173dc61: mov r8, rax
    r8 = v6131;

    // 0x14173dc7b: mov rsi, qword ptr [rbp - 0x118]
    rsi = v5012;

    // 0x14173dc82: mov r14, rsi
    r14 = v6155;

    // 0x14173dc85: xor r14, r11
    r14 = t87;

    // 0x14173dc88: imul r14, r11
    r14 = t88;

    // 0x14173dc8c: mov rcx, r14
    rcx = v6166;

    // 0x14173dc8f: shr rcx, 0x3c
    rcx = t89;

    // 0x14173dc93: mov rdi, r14
    rdi = v6166;

    // 0x14173dc96: shr rdi, 0x20
    rdi = t90;

    // 0x14173dc9a: shr rdi, cl
    rdi = t91;

    // 0x14173dcaa: xor rdi, r14
    rdi = t92;

    // 0x14173dcad: imul rdi, r11
    rdi = t93;

    // 0x14173dcbb: mov r11, rsi
    r11 = v6155;

    // 0x14173dcbe: xor r11, r10
    r11 = t94;

    // 0x14173dcc1: imul r11, r10
    r11 = t95;

    // 0x14173dcc5: mov rcx, r11
    rcx = v6227;

    // 0x14173dcc8: shr rcx, 0x3c
    rcx = t96;

    // 0x14173dccc: mov r15, r11
    r15 = v6227;

    // 0x14173dccf: shr r15, 0x20
    r15 = t97;

    // 0x14173dcd3: shr r15, cl
    r15 = t98;

    // 0x14173dcd6: xor r15, r11
    r15 = t99;

    // 0x14173dcd9: imul r15, r10
    r15 = t100;

    // 0x14173dcdd: xor rdi, r15
    rdi = t101;

    // 0x14173dcea: mov r11, rsi
    r11 = v6155;

    // 0x14173dced: xor r11, r10
    r11 = t102;

    // 0x14173dcf0: imul r11, r10
    r11 = t103;

    // 0x14173dcf4: mov rcx, r11
    rcx = v6285;

    // 0x14173dcf7: shr rcx, 0x3c
    rcx = t104;

    // 0x14173dcfb: mov r14, r11
    r14 = v6285;

    // 0x14173dcfe: shr r14, 0x20
    r14 = t105;

    // 0x14173dd02: shr r14, cl
    r14 = t106;

    // 0x14173dd0f: xor rcx, rdi
    rcx = t107;

    // 0x14173dd12: mov r12, rcx
    r12 = v6316;

    // 0x14173dd1c: xor r14, r11
    r14 = t108;

    // 0x14173dd1f: imul r14, r10
    r14 = t109;

    // 0x14173dd23: xor r14, r15
    r14 = t110;

    // 0x14173dd30: xor rcx, r14
    rcx = t111;

    // 0x14173dd3a: add rbx, r9
    rbx = v6114;

    // 0x14173dd68: or rcx, r12
    rcx = t112;

    // 0x14173dd6b: sete r10b
    r10 = t113;

    // 0x14173dd79: xor rsi, r11
    rsi = t114;

    // 0x14173dd7c: imul rsi, r11
    rsi = t115;

    // 0x14173dd80: mov rcx, rsi
    rcx = v6456;

    // 0x14173dd83: shr rcx, 0x3c
    rcx = t116;

    // 0x14173dd87: mov r12, rsi
    r12 = v6456;

    // 0x14173dd8a: shr r12, 0x20
    r12 = t117;

    // 0x14173dd8e: shr r12, cl
    r12 = t118;

    // 0x14173dd91: xor r12, rsi
    r12 = t119;

    // 0x14173dd94: imul r12, r11
    r12 = t120;

    // 0x14173dd98: xor r12, r15
    r12 = t121;

    // 0x14173dda5: xor rax, r12
    rax = t122;

    // 0x14173ddb4: sete al
    rax = t123;

    // 0x14173ddb7: and eax, r10d
    rax = t124;

    // 0x14173ddba: mov r10, rax
    r10 = v6528;

    // 0x14173ddda: imul rdx, r10
    rdx = t125;

    // 0x14173ddde: mov r11, r10
    r11 = v6535;

    // 0x14173dde1: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4120;

    // 0x14173dde9: sub rcx, rdx
    rcx = t126;

    // 0x14173de00: mov r10, qword ptr [rbp - 0x60]
    r10 = v4154;

    // 0x14173de0a: sub rax, rdx
    rax = t127;

    // 0x14173de0d: add rdx, r14
    rdx = t128;

    // 0x14173de10: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2811;

    // 0x14173de14: imul rcx, rsi
    rcx = v6576;

    // 0x14173de18: add rdx, rcx
    rdx = t129;

    // 0x14173de22: sub rax, rcx
    rax = t130;

    // 0x14173de2f: add rcx, rax
    rcx = t131;

    // 0x14173de70: imul rax, r11
    rax = t132;

    // 0x14173de78: sub rdx, rax
    rdx = t133;

    // 0x14173de8b: sub rcx, rax
    rcx = t134;

    // 0x14173de8e: add rax, r14
    rax = t135;

    // 0x14173de91: mov r12, rsi
    r12 = v6629;

    // 0x14173de94: imul rdx, rsi
    rdx = v6745;

    // 0x14173de98: add rax, rdx
    rax = t136;

    // 0x14173dea2: sub rcx, rdx
    rcx = t137;

    // 0x14173deaf: add rax, rcx
    rax = t138;

    // 0x14173dec3: mov rax, qword ptr [rbp - 0x28]
    rax = v3070;

    // 0x14173deca: mov rsi, r14
    rsi = v6593;

    // 0x14173dedd: mov r8, qword ptr [rbp - 0x70]
    r8 = v5312;

    // 0x14173df01: imul rcx, r11
    rcx = t139;

    // 0x14173df09: sub rdx, rcx
    rdx = t140;

    // 0x14173df0c: sub r8, rcx
    r8 = t141;

    // 0x14173df0f: add rcx, r14
    rcx = t142;

    // 0x14173df12: imul rdx, r12
    rdx = v6924;

    // 0x14173df16: mov r10, r12
    r10 = v6786;

    // 0x14173df19: add rcx, rdx
    rcx = t143;

    // 0x14173df23: sub r8, rdx
    r8 = t144;

    // 0x14173df30: add r14, r8
    r14 = t145;

    // 0x14173df50: imul rax, r11
    rax = t146;

    // 0x14173df54: mov r12, r11
    r12 = v6568;

    // 0x14173df68: add rsi, rax
    rsi = t147;

    // 0x14173df6f: sub r9, rax
    r9 = t148;

    // 0x14173df72: sub r11, rax
    r11 = t149;

    // 0x14173df75: imul r9, r10
    r9 = v7065;

    // 0x14173df79: add rsi, r9
    rsi = t150;

    // 0x14173df83: sub r11, r9
    r11 = t151;

    // 0x14173dfb7: imul rcx, r10
    rcx = v7131;

    // 0x14173dfbb: mov rbx, r10
    rbx = v6952;

    // 0x14173dfd2: mov rax, qword ptr [rbp - 0x158]
    rax = v3085;

    // 0x14173dfd9: mov rsi, rax
    rsi = v7184;

    // 0x14173dfdc: xor rsi, rdx
    rsi = t152;

    // 0x14173dfdf: imul rsi, rdx
    rsi = t153;

    // 0x14173dfe3: mov rcx, rsi
    rcx = v7195;

    // 0x14173dfe6: shr rcx, 0x3c
    rcx = t154;

    // 0x14173dfea: mov r10, rsi
    r10 = v7195;

    // 0x14173dfed: shr r10, 0x20
    r10 = t155;

    // 0x14173dff1: shr r10, cl
    r10 = t156;

    // 0x14173dffe: mov r8, rax
    r8 = v7184;

    // 0x14173e001: mov r9, rax
    r9 = v7184;

    // 0x14173e004: xor r8, rdi
    r8 = t157;

    // 0x14173e007: imul r8, rdi
    r8 = t158;

    // 0x14173e00b: mov rcx, r8
    rcx = v7237;

    // 0x14173e00e: shr rcx, 0x3c
    rcx = t159;

    // 0x14173e012: mov rax, r8
    rax = v7237;

    // 0x14173e015: shr rax, 0x20
    rax = t160;

    // 0x14173e019: shr rax, cl
    rax = t161;

    // 0x14173e01c: xor r10, rsi
    r10 = t162;

    // 0x14173e01f: imul r10, rdx
    r10 = t163;

    // 0x14173e023: xor rax, r8
    rax = t164;

    // 0x14173e026: imul rax, rdi
    rax = t165;

    // 0x14173e034: mov rdi, r9
    rdi = v7228;

    // 0x14173e037: xor rdi, rsi
    rdi = t166;

    // 0x14173e03a: imul rdi, rsi
    rdi = t167;

    // 0x14173e03e: mov rcx, rdi
    rcx = v7299;

    // 0x14173e041: shr rcx, 0x3c
    rcx = t168;

    // 0x14173e045: mov rdx, rdi
    rdx = v7299;

    // 0x14173e048: shr rdx, 0x20
    rdx = t169;

    // 0x14173e04c: shr rdx, cl
    rdx = t170;

    // 0x14173e04f: xor rdx, rdi
    rdx = t171;

    // 0x14173e052: imul rdx, rsi
    rdx = t172;

    // 0x14173e056: xor rdx, rax
    rdx = t173;

    // 0x14173e063: mov rdi, r9
    rdi = v7228;

    // 0x14173e066: xor rdi, rsi
    rdi = t174;

    // 0x14173e069: imul rdi, rsi
    rdi = t175;

    // 0x14173e06d: mov rcx, rdi
    rcx = v7357;

    // 0x14173e070: shr rcx, 0x3c
    rcx = t176;

    // 0x14173e074: mov r8, rdi
    r8 = v7357;

    // 0x14173e077: shr r8, 0x20
    r8 = t177;

    // 0x14173e07b: shr r8, cl
    r8 = t178;

    // 0x14173e088: xor rcx, rdx
    rcx = t179;

    // 0x14173e08b: xor r8, rdi
    r8 = t180;

    // 0x14173e08e: imul r8, rsi
    r8 = t181;

    // 0x14173e092: xor r8, rax
    r8 = t182;

    // 0x14173e09f: xor rdi, r8
    rdi = t183;

    // 0x14173e0a2: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2871;

    // 0x14173e0a6: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6664;

    // 0x14173e0b2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6821;

    // 0x14173e0d4: xor r10, rax
    r10 = t184;

    // 0x14173e0e8: add rdx, r10
    rdx = t185;

    // 0x14173e0ed: or rdi, rcx
    rdi = t186;

    // 0x14173e0f7: sete sil
    rsi = t187;

    // 0x14173e105: mov r8, r9
    r8 = v7228;

    // 0x14173e108: xor r8, rdi
    r8 = t188;

    // 0x14173e10b: imul r8, rdi
    r8 = t189;

    // 0x14173e10f: mov rcx, r8
    rcx = v7554;

    // 0x14173e112: shr rcx, 0x3c
    rcx = t190;

    // 0x14173e116: mov r10, r8
    r10 = v7554;

    // 0x14173e119: shr r10, 0x20
    r10 = t191;

    // 0x14173e11d: shr r10, cl
    r10 = t192;

    // 0x14173e120: xor r10, r8
    r10 = t193;

    // 0x14173e123: imul r10, rdi
    r10 = t194;

    // 0x14173e127: xor r10, rax
    r10 = t195;

    // 0x14173e134: xor rax, r10
    rax = t196;

    // 0x14173e143: sete al
    rax = t197;

    // 0x14173e146: and eax, esi
    rax = t198;

    // 0x14173e148: mov r8, rax
    r8 = v7626;

    // 0x14173e159: mov rsi, qword ptr [rbp - 0x118]
    rsi = v5012;

    // 0x14173e160: xor rsi, rax
    rsi = t199;

    // 0x14173e163: imul rsi, rax
    rsi = t200;

    // 0x14173e167: mov rcx, rsi
    rcx = v7657;

    // 0x14173e16a: shr rcx, 0x3c
    rcx = t201;

    // 0x14173e16e: mov rdi, rsi
    rdi = v7657;

    // 0x14173e171: shr rdi, 0x20
    rdi = t202;

    // 0x14173e175: shr rdi, cl
    rdi = t203;

    // 0x14173e178: xor rdi, rsi
    rdi = t204;

    // 0x14173e17b: imul rdi, rax
    rdi = t205;

    // 0x14173e17f: xor rdi, r15
    rdi = t206;

    // 0x14173e182: imul rdx, r8
    rdx = t207;

    // 0x14173e186: sub rdi, rdx
    rdi = t208;

    // 0x14173e193: add r11, rdi
    r11 = t209;

    // 0x14173e196: imul r11, r12
    r11 = t210;

    // 0x14173e1a4: mov r9, qword ptr [rbp - 0x88]
    r9 = v5468;

    // 0x14173e1ab: mov r8, r9
    r8 = v7732;

    // 0x14173e1ae: xor r8, rsi
    r8 = v7730;

    // 0x14173e1b5: mov rcx, r8
    rcx = v7743;

    // 0x14173e1bc: mov rdi, r8
    rdi = v7743;

    // 0x14173e1c6: add r11, rdx
    r11 = t211;

    // 0x14173e1da: mov r8, r9
    r8 = v7732;

    // 0x14173e1dd: xor r8, rdx
    r8 = v7791;

    // 0x14173e1e4: mov rcx, r8
    rcx = v7802;

    // 0x14173e1eb: mov rsi, r8
    rsi = v7802;

    // 0x14173e208: mov r14, rbx
    r14 = v7161;

    // 0x14173e21c: sub rcx, r11
    rcx = t212;

    // 0x14173e21f: imul rcx, rdx
    rcx = v7879;

    // 0x14173e223: mov r13, rcx
    r13 = v7887;

    // 0x14173e246: mov r8, r9
    r8 = v7732;

    // 0x14173e249: xor r8, rdi
    r8 = v7916;

    // 0x14173e250: mov rcx, r8
    rcx = v7927;

    // 0x14173e257: mov r10, r8
    r10 = v7927;

    // 0x14173e291: mov r8, r9
    r8 = v7732;

    // 0x14173e294: xor r8, rdi
    r8 = v8002;

    // 0x14173e29b: mov rcx, r8
    rcx = v8013;

    // 0x14173e2a2: mov r10, r8
    r10 = v8013;

    // 0x14173e2ac: mov rax, qword ptr [rbp - 0x40]
    rax = v5925;

    // 0x14173e2b3: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5855;

    // 0x14173e2bd: mov rax, qword ptr [rbp - 0xf0]
    rax = v6089;

    // 0x14173e2c4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6374;

    // 0x14173e2c8: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6412;

    // 0x14173e309: mov r8, r9
    r8 = v7732;

    // 0x14173e30c: xor r8, rdi
    r8 = v8129;

    // 0x14173e313: mov rcx, r8
    rcx = v8140;

    // 0x14173e31a: mov r9, r8
    r9 = v8140;

    // 0x14173e33c: mov rsi, r9
    rsi = v8180;

    // 0x14173e33f: sub rsi, r11
    rsi = t213;

    // 0x14173e342: sub rsi, r13
    rsi = t214;

    // 0x14173e34f: add rdx, rsi
    rdx = t215;

    // 0x14173e367: mov rcx, qword ptr [rbp - 0x168]
    rcx = v2992;

    // 0x14173e375: lea r12, [r11 + rcx]
    r12 = t216;

    // 0x14173e379: lea r10, [rdx + r13]
    r10 = v7891;

    // 0x14173e37d: add r12, r10
    r12 = t217;

    // 0x14173e380: add r10, r11
    r10 = t218;

    // 0x14173e38d: sub r8, r10
    r8 = t219;

    // 0x14173e390: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4120;

    // 0x14173e3a2: add r10, r8
    r10 = v8297;

    // 0x14173e3c1: mov r14, rax
    r14 = v8351;

    // 0x14173e3c4: xor r14, rbx
    r14 = v8355;

    // 0x14173e3cb: mov rcx, r14
    rcx = v8366;

    // 0x14173e3d2: mov r9, r14
    r9 = v8366;

    // 0x14173e3e6: sub r15, r10
    r15 = t220;

    // 0x14173e3fa: mov rbx, rax
    rbx = v8351;

    // 0x14173e3fd: xor rbx, r10
    rbx = v8416;

    // 0x14173e404: mov rcx, rbx
    rcx = v8427;

    // 0x14173e40b: mov r14, rbx
    r14 = v8427;

    // 0x14173e41c: add r12, r8
    r12 = v8289;

    // 0x14173e41f: mov r13, qword ptr [rbp - 0x58]
    r13 = v2871;

    // 0x14173e434: add r12, r15
    r12 = v8467;

    // 0x14173e45c: mov rbx, rax
    rbx = v8351;

    // 0x14173e45f: xor rbx, r10
    rbx = v8534;

    // 0x14173e466: mov rcx, rbx
    rcx = v8545;

    // 0x14173e46d: mov r14, rbx
    r14 = v8545;

    // 0x14173e491: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6635;

    // 0x14173e498: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7426;

    // 0x14173e4a4: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v6792;

    // 0x14173e4ab: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7443;

    // 0x14173e4cc: mov rbx, rax
    rbx = v8351;

    // 0x14173e4cf: mov rdx, rax
    rdx = v8351;

    // 0x14173e4d9: xor rbx, rsi
    rbx = v8656;

    // 0x14173e4e0: mov rcx, rbx
    rcx = v8680;

    // 0x14173e4e7: mov r14, rbx
    r14 = v8680;

    // 0x14173e4ee: shr r14, cl
    r14 = v8695;

    // 0x14173e4f1: mov rax, qword ptr [rbp - 0xc8]
    rax = v6954;

    // 0x14173e4f8: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7458;

    // 0x14173e507: mov rax, qword ptr [rbp - 0xc0]
    rax = v7085;

    // 0x14173e50e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7163;

    // 0x14173e515: mov r11, qword ptr [rbp - 0xa8]
    r11 = v7473;

    // 0x14173e554: xor rdx, r10
    rdx = v8803;

    // 0x14173e55b: mov rcx, rdx
    rcx = v8812;

    // 0x14173e562: mov r14, rdx
    r14 = v8812;

    // 0x14173e57d: mov rcx, r14
    rcx = v8852;

    // 0x14173e580: sub rcx, qword ptr [rbp - 0x170]
    rcx = t221;

    // 0x14173e587: sub rcx, qword ptr [rbp - 0x178]
    rcx = t222;

    // 0x14173e58e: sub rcx, qword ptr [rbp - 0xa0]
    rcx = v8880;

    // 0x14173e595: sub rcx, r8
    rcx = v8888;

    // 0x14173e598: sub rcx, r15
    rcx = v8896;

    // 0x14173e5a5: add rax, rcx
    rax = t223;

    // 0x14173e5b2: mov rbx, rcx
    rbx = v8924;

    // 0x14173e5bc: add rax, r12
    rax = v8503;

    // 0x14173e5c6: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3005;

    // 0x14173e5d4: imul r11, rdi
    r11 = t224;

    // 0x14173e5e2: add r11, rsi
    r11 = t225;

    // 0x14173e5e5: imul r11, qword ptr [rbp - 0x48]
    r11 = t226;

    // 0x14173e5ea: mov r8, qword ptr [rbp - 0x50]
    r8 = v4598;

    // 0x14173e5f7: mov r14, qword ptr [rbp - 0x10]
    r14 = v8613;

    // 0x14173e5fb: mov rax, r14
    rax = v9008;

    // 0x14173e601: sub rsi, r11
    rsi = t227;

    // 0x14173e60e: mov rcx, rdi
    rcx = v8967;

    // 0x14173e611: imul rdx, rdi
    rdx = t228;

    // 0x14173e615: add rdx, rsi
    rdx = t229;

    // 0x14173e622: imul rdi, rcx
    rdi = t230;

    // 0x14173e626: add rdi, rsi
    rdi = t231;

    // 0x14173e629: mov r9, rsi
    r9 = v9019;

    // 0x14173e62c: sub r9, rcx
    r9 = t232;

    // 0x14173e62f: mov r10, rcx
    r10 = v9029;

    // 0x14173e63b: mov r8, qword ptr [rbp - 0x120]
    r8 = v4529;

    // 0x14173e645: add rax, r9
    rax = v9059;

    // 0x14173e648: add r8, r9
    r8 = v9059;

    // 0x14173e64b: mov rsi, r14
    rsi = v9008;

    // 0x14173e651: add rsi, r9
    rsi = v9059;

    // 0x14173e654: add r11, r10
    r11 = t233;

    // 0x14173e657: mov r15, qword ptr [rbp - 0x78]
    r15 = v6568;

    // 0x14173e65b: imul rax, r15
    rax = t234;

    // 0x14173e65f: sub r8, rax
    r8 = t235;

    // 0x14173e662: sub rdx, rax
    rdx = t236;

    // 0x14173e665: sub rsi, rax
    rsi = t237;

    // 0x14173e668: sub rdi, rax
    rdi = t238;

    // 0x14173e66b: add r11, rax
    r11 = t239;

    // 0x14173e66e: mov r9, qword ptr [rbp - 0x70]
    r9 = v7859;

    // 0x14173e672: imul r8, r9
    r8 = v9142;

    // 0x14173e676: sub rdx, r8
    rdx = t240;

    // 0x14173e679: sub rsi, r8
    rsi = t241;

    // 0x14173e67c: sub rdi, r8
    rdi = t242;

    // 0x14173e67f: add r11, r8
    r11 = t243;

    // 0x14173e682: mov r8, qword ptr [rbp - 0x60]
    r8 = v8239;

    // 0x14173e68a: sub rsi, rdx
    rsi = v9196;

    // 0x14173e68d: sub rdi, rdx
    rdi = v9204;

    // 0x14173e690: add r11, rdx
    r11 = v9212;

    // 0x14173e693: mov r10, qword ptr [rbp - 0x38]
    r10 = v8324;

    // 0x14173e69b: sub rdi, rsi
    rdi = v9234;

    // 0x14173e69e: add r11, rsi
    r11 = v9242;

    // 0x14173e6ab: add rcx, r11
    rcx = t244;

    // 0x14173e6ae: mov rax, rbx
    rax = v8935;

    // 0x14173e6b1: or rax, qword ptr [rbp - 0x40]
    rax = v8486;

    // 0x14173e6b9: mov r11, rax
    r11 = v9284;

    // 0x14173e6bc: add rcx, rdi
    rcx = v9274;

    // 0x14173e6c3: mov rax, qword ptr [rbp - 0x30]
    rax = v8713;

    // 0x14173e6c7: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3018;

    // 0x14173e6ce: sub rax, rsi
    rax = t245;

    // 0x14173e6d1: mov rdx, rax
    rdx = v9320;

    // 0x14173e6d4: imul rdx, r15
    rdx = t246;

    // 0x14173e6d8: mov rbx, qword ptr [rbp - 0x88]
    rbx = v5468;

    // 0x14173e6df: mov rcx, rbx
    rcx = v9334;

    // 0x14173e6e2: sub rcx, rsi
    rcx = t245;

    // 0x14173e6e5: sub rcx, rdx
    rcx = t247;

    // 0x14173e6e8: imul rcx, r9
    rcx = v9346;

    // 0x14173e6ec: add rcx, rdx
    rcx = t248;

    // 0x14173e6f9: imul rdx, rsi
    rdx = t249;

    // 0x14173e707: imul rdi, rsi
    rdi = t250;

    // 0x14173e70b: add rsi, rcx
    rsi = t251;

    // 0x14173e70e: sub rdx, rcx
    rdx = t252;

    // 0x14173e711: sub rax, rcx
    rax = t253;

    // 0x14173e714: sub rdi, rcx
    rdi = t254;

    // 0x14173e71b: add rsi, rdx
    rsi = v9378;

    // 0x14173e71e: sub rax, rdx
    rax = v9394;

    // 0x14173e721: sub rdi, rdx
    rdi = v9402;

    // 0x14173e728: add rsi, rax
    rsi = v9414;

    // 0x14173e72b: sub rdi, rax
    rdi = v9430;

    // 0x14173e736: add rdi, rsi
    rdi = v9442;

    // 0x14173e740: mov rax, qword ptr [rbp - 0x100]
    rax = v3031;

    // 0x14173e747: mov rcx, rbx
    rcx = v9334;

    // 0x14173e751: add rcx, rax
    rcx = v9492;

    // 0x14173e75b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8630;

    // 0x14173e75f: mov rax, qword ptr [rbp - 0x108]
    rax = v3044;

    // 0x14173e766: sub rcx, rax
    rcx = t255;

    // 0x14173e76d: add rcx, rax
    rcx = v9529;

    // 0x14173e777: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4735;

    // 0x14173e77e: mov rax, qword ptr [rbp - 0x110]
    rax = v3057;

    // 0x14173e785: sub rcx, rax
    rcx = t256;

    // 0x14173e78c: add rcx, rax
    rcx = v9564;

    // 0x14173e796: mov rax, qword ptr [rbp - 0x90]
    rax = v4636;

    // 0x14173e7a1: add rax, qword ptr [rbp - 0x28]
    rax = v3070;

    // 0x14173e7be: mov rcx, r14
    rcx = v9008;

    // 0x14173e7e2: mov rcx, r14
    rcx = v9008;

    // 0x14173e7e5: mov r11, r14
    r11 = v9008;

    // 0x14173e7ec: mov r13, r10
    r13 = v9624;

    // 0x14173e82b: or rsi, r8
    rsi = v9796;

    // 0x14173e8cc: or rsi, rax
    rsi = v10056;

    // 0x14173e8cf: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8613;

    // 0x14173e8d7: mov rax, qword ptr [rbp - 0x28]
    rax = v9624;

    // 0x14173e93a: btr rsi, 0x3f
    rsi = v10063;

    // 0x14173e93f: mov r11, qword ptr [rbp - 0x158]
    r11 = v3085;

    // 0x14173e946: sub rsi, r11
    rsi = t257;

    // 0x14173e949: add rsi, rax
    rsi = v10257;

    // 0x14173e94c: mov r8, qword ptr [rbp - 0x120]
    r8 = v4529;

    // 0x14173e953: mov rdx, r8
    rdx = v10273;

    // 0x14173e965: mov r13, qword ptr [rbp - 0x78]
    r13 = v6568;

    // 0x14173e969: imul rsi, r13
    rsi = t258;

    // 0x14173e980: add r11, rsi
    r11 = t259;

    // 0x14173e983: sub r8, r11
    r8 = t260;

    // 0x14173e986: add r8, rdx
    r8 = v10341;

    // 0x14173e989: mov r14, qword ptr [rbp - 0x70]
    r14 = v7859;

    // 0x14173e98d: imul r8, r14
    r8 = v10349;

    // 0x14173e991: add rsi, r8
    rsi = t261;

    // 0x14173e994: neg rsi
    rsi = t262;

    // 0x14173e997: mov rdx, rsi
    rdx = v10371;

    // 0x14173e99f: mov r10, qword ptr [rbp - 0x10]
    r10 = v8613;

    // 0x14173e9a3: mov rdi, r10
    rdi = v10385;

    // 0x14173e9b2: mov r15, r10
    r15 = v10385;

    // 0x14173e9b5: and r9, rcx
    r9 = v10324;

    // 0x14173e9d5: sub rcx, r11
    rcx = t260;

    // 0x14173e9d8: sub rcx, r8
    rcx = t263;

    // 0x14173e9db: add rcx, r10
    rcx = v10487;

    // 0x14173e9de: add r8, r11
    r8 = t264;

    // 0x14173e9e1: sub rcx, rdx
    rcx = v10495;

    // 0x14173e9e4: sub rsi, rdx
    rsi = v10371;

    // 0x14173e9e7: add r8, rdx
    r8 = v10503;

    // 0x14173e9ea: mov r12, qword ptr [rbp - 0x38]
    r12 = v8324;

    // 0x14173e9f2: sub rsi, rcx
    rsi = v10519;

    // 0x14173e9f5: add r8, rcx
    r8 = v10527;

    // 0x14173e9fd: add r8, rsi
    r8 = v10549;

    // 0x14173ea00: mov rax, qword ptr [rbp - 0x50]
    rax = v4598;

    // 0x14173ea0c: mov r15, qword ptr [rbp - 0x1a8]
    r15 = v5875;

    // 0x14173ea34: mov rax, r15
    rax = v10588;

    // 0x14173ea37: add rax, r10
    rax = v10607;

    // 0x14173ea3f: add rdx, rax
    rdx = v10621;

    // 0x14173ea4c: mov rbx, qword ptr [rbp - 0x118]
    rbx = v5012;

    // 0x14173ea53: mov rdi, rbx
    rdi = v10635;

    // 0x14173ea56: xor rdi, rsi
    rdi = t265;

    // 0x14173ea59: imul rdi, rsi
    rdi = t266;

    // 0x14173ea5d: mov rcx, rdi
    rcx = v10646;

    // 0x14173ea60: shr rcx, 0x3c
    rcx = t267;

    // 0x14173ea64: mov r9, rdi
    r9 = v10646;

    // 0x14173ea67: shr r9, 0x20
    r9 = t268;

    // 0x14173ea6b: shr r9, cl
    r9 = t269;

    // 0x14173ea6e: sub r10, rax
    r10 = v10607;

    // 0x14173ea7b: xor rbx, rax
    rbx = t270;

    // 0x14173ea7e: imul rbx, rax
    rbx = t271;

    // 0x14173ea82: mov rcx, rbx
    rcx = v10692;

    // 0x14173ea85: shr rcx, 0x3c
    rcx = t272;

    // 0x14173ea89: mov r11, rbx
    r11 = v10692;

    // 0x14173ea8c: shr r11, 0x20
    r11 = t273;

    // 0x14173ea90: shr r11, cl
    r11 = t274;

    // 0x14173ea93: xor edi, r9d
    rdi = t275;

    // 0x14173ea96: imul esi, edi
    rsi = t276;

    // 0x14173ea99: xor ebx, r11d
    rbx = t277;

    // 0x14173ea9c: imul eax, ebx
    rax = t278;

    // 0x14173ea9f: xor eax, esi
    rax = t279;

    // 0x14173eaa1: xor al, 0xd3
    rax = t280;

    // 0x14173eaa3: add al, 6
    rax = t281;

    // 0x14173eaa5: mov ecx, eax
    rcx = t282;

    // 0x14173eaa7: mov rdi, r15
    rdi = v10588;

    // 0x14173eaac: add rdi, r10
    rdi = v10675;

    // 0x14173eaaf: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v4241;

    // 0x14173eab6: add rsi, r10
    rsi = v10675;

    // 0x14173eac3: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3098;

    // 0x14173eace: add rax, r10
    rax = v10675;

    // 0x14173ead1: add rcx, r10
    rcx = v10675;

    // 0x14173ead4: add r10, qword ptr [rbp - 0x180]
    r10 = v8351;

    // 0x14173eadf: mov r11, r13
    r11 = v10303;

    // 0x14173eae2: add rdx, rdi
    rdx = v10832;

    // 0x14173eae5: sub rsi, rdi
    rsi = v10792;

    // 0x14173eae8: sub rax, rdi
    rax = v10808;

    // 0x14173eaeb: sub rcx, rdi
    rcx = v10816;

    // 0x14173eaee: sub r10, rdi
    r10 = v10824;

    // 0x14173eaf5: add rdx, rsi
    rdx = v10878;

    // 0x14173eaf8: sub rax, rsi
    rax = v10854;

    // 0x14173eafb: sub rcx, rsi
    rcx = v10862;

    // 0x14173eafe: sub r10, rsi
    r10 = v10870;

    // 0x14173eb01: mov r9, qword ptr [rbp - 0x60]
    r9 = v8239;

    // 0x14173eb09: add rdx, rax
    rdx = v10916;

    // 0x14173eb0c: sub rcx, rax
    rcx = v10898;

    // 0x14173eb0f: sub r10, rax
    r10 = v10906;

    // 0x14173eb12: mov rax, rcx
    rax = v10928;

    // 0x14173eb15: mov rdi, r12
    rdi = v10535;

    // 0x14173eb1c: add rdx, rax
    rdx = v10948;

    // 0x14173eb1f: sub r10, rax
    r10 = v10936;

    // 0x14173eb22: mov r15, qword ptr [rbp - 0x18]
    r15 = v9295;

    // 0x14173eb2a: add r10, rdx
    r10 = v10952;

    // 0x14173eb2d: mov rax, qword ptr [rbp - 0x1f8]
    rax = v3111;

    // 0x14173eb34: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8613;

    // 0x14173eb38: sub rcx, rax
    rcx = t283;

    // 0x14173eb3f: add rcx, rax
    rcx = v10982;

    // 0x14173eb42: mov rsi, rcx
    rsi = v10998;

    // 0x14173eb47: mov rax, qword ptr [rbp - 0x188]
    rax = v7603;

    // 0x14173eb4e: or rax, qword ptr [rbp - 0x190]
    rax = t284;

    // 0x14173eb55: setne cl
    rcx = t285;

    // 0x14173eb58: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v6505;

    // 0x14173eb5f: or rdx, qword ptr [rbp - 0x1b0]
    rdx = t286;

    // 0x14173eb68: or rdx, qword ptr [rbp - 0x1b8]
    rdx = t287;

    // 0x14173eb6f: mov r12, qword ptr [rbp - 0x1c0]
    r12 = v2673;

    // 0x14173eb76: mov r13, qword ptr [rbp - 0xb8]
    r13 = v8948;

    // 0x14173eb81: mov rdx, qword ptr [rbp - 0x80]
    rdx = v9297;

    // 0x14173eb8a: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v9473;

    // 0x14173eb96: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9508;

    // 0x14173eba2: mov rdx, qword ptr [rbp - 0x108]
    rdx = v9543;

    // 0x14173ebae: mov rdx, qword ptr [rbp - 0x110]
    rdx = v9578;

    // 0x14173ebbd: mov rdx, qword ptr [rbp - 0x90]
    rdx = v9603;

    // 0x14173ebe4: setne al
    rax = t288;

    // 0x14173ebe7: and eax, ecx
    rax = t289;

    // 0x14173ebfb: or rax, r14
    rax = t290;

    // 0x14173ebfe: or rax, r15
    rax = v11191;

    // 0x14173ec01: mov rsi, rdi
    rsi = v10946;

    // 0x14173ec04: or rax, rdi
    rax = v11198;

    // 0x14173ec07: or rax, r9
    rax = v11207;

    // 0x14173ec0e: add rcx, qword ptr [rbp - 0x28]
    rcx = v9624;

    // 0x14173ec1a: mov rax, qword ptr [rbp - 0x208]
    rax = v3137;

    // 0x14173ec21: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v4504;

    // 0x14173ec28: sub rcx, rax
    rcx = t291;

    // 0x14173ec2f: add rcx, rax
    rcx = v11244;

    // 0x14173ec3a: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v4759;

    // 0x14173ec41: add rdi, qword ptr [rbp - 0x200]
    rdi = t292;

    // 0x14173ec51: mov rdx, rsi
    rdx = v11205;

    // 0x14173ec54: mov r10, rsi
    r10 = v11205;

    // 0x14173ec57: mov rsi, qword ptr [rbp - 0x228]
    rsi = v2841;

    // 0x14173ec5e: or rdx, rsi
    rdx = v11304;

    // 0x14173ec61: or rdx, rcx
    rdx = v11293;

    // 0x14173ec64: or rdx, r9
    rdx = v10914;

    // 0x14173ec6b: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v4778;

    // 0x14173ec72: sub rdi, rdx
    rdi = v11331;

    // 0x14173ec75: add rdx, qword ptr [rbp - 0x1e0]
    rdx = v4739;

    // 0x14173ec8d: add rcx, rdi
    rcx = v11351;

    // 0x14173ec98: mov rcx, qword ptr [rbp - 0x210]
    rcx = v3150;

    // 0x14173ec9f: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4529;

    // 0x14173eca6: sub rdx, rcx
    rdx = t293;

    // 0x14173ecad: add rdx, rcx
    rdx = v11382;

    // 0x14173ecb8: mov r8, qword ptr [rbp - 0x218]
    r8 = v3176;

    // 0x14173ecd0: mov rdi, qword ptr [rbp - 0x220]
    rdi = v3163;

    // 0x14173ecfc: mov r8, qword ptr [rbp - 0xd8]
    r8 = v8643;

    // 0x14173ed06: or r8, qword ptr [rbp - 0x40]
    r8 = v8486;

    // 0x14173ed21: mov rdx, rsi
    rdx = v11304;

    // 0x14173ed30: mov rax, qword ptr [rbp - 0x1f0]
    rax = v3395;

    // 0x14173ed47: or rax, r8
    rax = v11484;

    // 0x14173ed51: or rdx, rdi
    rdx = v11583;

    // 0x14173ed54: add rax, qword ptr [rbp - 0x240]
    rax = v2948;

    // 0x14173ed72: mov rcx, qword ptr [rbp - 0x238]
    rcx = v3189;

    // 0x14173ed79: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8630;

    // 0x14173ed7d: sub rdx, rcx
    rdx = t294;

    // 0x14173ed80: mov rax, rdx
    rax = v11641;

    // 0x14173ed83: mov rsi, rdx
    rsi = v11641;

    // 0x14173ed86: mov rbx, r11
    rbx = v10836;

    // 0x14173ed89: imul rax, r11
    rax = t295;

    // 0x14173ed8d: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4735;

    // 0x14173ed94: sub rdx, rcx
    rdx = t294;

    // 0x14173ed97: sub rdx, rax
    rdx = t296;

    // 0x14173ed9a: imul rdx, r14
    rdx = v11669;

    // 0x14173ed9e: add rdx, rax
    rdx = t297;

    // 0x14173edab: imul rax, rcx
    rax = t298;

    // 0x14173edaf: add rcx, rdx
    rcx = t299;

    // 0x14173edb2: sub rsi, rdx
    rsi = t300;

    // 0x14173edb5: sub rax, rdx
    rax = t301;

    // 0x14173edb8: neg rdx
    rdx = t302;

    // 0x14173edbf: add rcx, rdx
    rcx = v11695;

    // 0x14173edc2: sub rsi, rdx
    rsi = v11703;

    // 0x14173edc5: sub rax, rdx
    rax = v11711;

    // 0x14173edcc: add rcx, rsi
    rcx = v11731;

    // 0x14173edcf: sub rax, rsi
    rax = v11747;

    // 0x14173edd6: add rax, rcx
    rax = v11759;

    // 0x14173edeb: add rax, qword ptr [rbp - 0x198]
    rax = t303;

    // 0x14173edf2: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7626;

    // 0x14173edf6: imul rax, rdi
    rax = t304;

    // 0x14173edfa: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v8180;

    // 0x14173ee01: sub rdx, rax
    rdx = t305;

    // 0x14173ee0e: add rcx, rdx
    rcx = t306;

    // 0x14173ee15: mov r8, qword ptr [rbp - 0x30]
    r8 = v8713;

    // 0x14173ee19: sub r8, rax
    r8 = t307;

    // 0x14173ee1c: mov rsi, qword ptr [rbp - 0x168]
    rsi = v2992;

    // 0x14173ee23: sub r8, rcx
    r8 = v11840;

    // 0x14173ee26: sub r8, rsi
    r8 = t308;

    // 0x14173ee33: add rdx, r8
    rdx = t309;

    // 0x14173ee36: add rax, rsi
    rax = t310;

    // 0x14173ee39: add rax, rcx
    rax = v11876;

    // 0x14173ee46: add rcx, rax
    rcx = t311;

    // 0x14173ee4d: add rcx, rdx
    rcx = v11894;

    // 0x14173ee94: mov rdx, rsi
    rdx = v11848;

    // 0x14173ee97: mov r11, qword ptr [rbp - 0x98]
    r11 = v3072;

    // 0x14173eeae: add rdx, rcx
    rdx = v11983;

    // 0x14173eec3: imul rcx, rdi
    rcx = t312;

    // 0x14173eed1: imul rsi, rdi
    rsi = t313;

    // 0x14173eedf: add rdx, rsi
    rdx = t314;

    // 0x14173eee2: imul rdx, rbx
    rdx = t315;

    // 0x14173eee6: sub rsi, rdx
    rsi = t316;

    // 0x14173eef3: add rdi, rsi
    rdi = t317;

    // 0x14173eef6: imul rdi, r14
    rdi = v12046;

    // 0x14173eefa: sub rsi, rdi
    rsi = t318;

    // 0x14173ef07: add r8, rsi
    r8 = t319;

    // 0x14173ef0e: sub rsi, r8
    rsi = v12058;

    // 0x14173ef1b: add r9, rsi
    r9 = t320;

    // 0x14173ef22: sub rsi, r9
    rsi = v12080;

    // 0x14173ef2f: add r10, rsi
    r10 = t321;

    // 0x14173ef36: add rcx, r11
    rcx = t322;

    // 0x14173ef39: add rcx, rdx
    rcx = t323;

    // 0x14173ef3c: add rcx, rdi
    rcx = t324;

    // 0x14173ef3f: add rcx, r8
    rcx = v12140;

    // 0x14173ef42: add rcx, r9
    rcx = v12148;

    // 0x14173ef45: add rcx, r10
    rcx = v12156;

    // 0x14173ef48: add rcx, r13
    rcx = t325;

    // 0x14173ef4b: add rax, rcx
    rax = t326;

    // 0x14173ef4e: add rax, 0x63448
    rax = t327;

    // 0x14173ef5b: pop rbp
    rbp = v2057;

    // 0x14041d512: mov rsp, r12
    rsp = v11049;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11064;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11077;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11090;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11103;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11116;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10561;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10974;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11006;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v11225;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11260;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11363;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11398;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11779;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12228;

    // 0x14014ff7b: mov rax, rcx
    rax = v12222;

    // 0x14014ff88: mov r10, rsi
    r10 = v12356;

    // 0x14014ff8b: imul r10, r8
    r10 = t328;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12364;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t329;

    // 0x14014ff96: mov rcx, r10
    rcx = v12364;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t330;

    // 0x14014ff9d: shr rbx, cl
    rbx = t331;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12278;

    // 0x14014ffa3: xor rbx, r10
    rbx = t332;

    // 0x14014ffa6: imul rbx, r8
    rbx = t333;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t334;

    // 0x14014ffad: shl rax, 0x30
    rax = t335;

    // 0x14014ffb1: or rax, r9
    rax = t336;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t337;

    // 0x14014ffc9: neg rcx
    rcx = t338;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t339;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t340;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t341;

    // 0x14014fff8: imul rdx, rbx
    rdx = t342;

    // 0x140150003: sub r9, rdx
    r9 = t343;

    // 0x140150006: mov rdx, rax
    rdx = v12420;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t344;
    *(uint8_t*)0x7fff001fee4e = t345;
    *(uint8_t*)0x7fff001fee4d = t346;
    *(uint8_t*)0x7fff001fee4c = t347;
    *(uint8_t*)0x7fff001fee4b = t348;
    *(uint8_t*)0x7fff001fee4a = t349;
    *(uint8_t*)0x7fff001fee49 = t350;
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
    *(uint8_t*)0x7fff001fee77 = t351;
    *(uint8_t*)0x7fff001fee76 = t352;
    *(uint8_t*)0x7fff001fee75 = t353;
    *(uint8_t*)0x7fff001fee74 = t354;
    *(uint8_t*)0x7fff001fee73 = t355;
    *(uint8_t*)0x7fff001fee72 = t356;
    *(uint8_t*)0x7fff001fee71 = t357;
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
    *(uint8_t*)0x7fff001fee97 = t358;
    *(uint8_t*)0x7fff001fee96 = t359;
    *(uint8_t*)0x7fff001fee95 = t360;
    *(uint8_t*)0x7fff001fee94 = t361;
    *(uint8_t*)0x7fff001fee93 = t362;
    *(uint8_t*)0x7fff001fee92 = t363;
    *(uint8_t*)0x7fff001fee91 = t364;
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
    *(uint8_t*)0x7fff001feecf = t365;
    *(uint8_t*)0x7fff001feece = t366;
    *(uint8_t*)0x7fff001feecd = t367;
    *(uint8_t*)0x7fff001feecc = t368;
    *(uint8_t*)0x7fff001feecb = t369;
    *(uint8_t*)0x7fff001feeca = t370;
    *(uint8_t*)0x7fff001feec9 = t371;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t372;
    *(uint8_t*)0x7fff001fee26 = t373;
    *(uint8_t*)0x7fff001fee25 = t374;
    *(uint8_t*)0x7fff001fee24 = t375;
    *(uint8_t*)0x7fff001fee23 = t376;
    *(uint8_t*)0x7fff001fee22 = t377;
    *(uint8_t*)0x7fff001fee21 = t378;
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
    *(uint8_t*)0x7fff001fef2f = t379;
    *(uint8_t*)0x7fff001fef2e = t380;
    *(uint8_t*)0x7fff001fef2d = t381;
    *(uint8_t*)0x7fff001fef2c = t382;
    *(uint8_t*)0x7fff001fef2b = t383;
    *(uint8_t*)0x7fff001fef2a = t384;
    *(uint8_t*)0x7fff001fef29 = t385;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t386;
    *(uint8_t*)0x7fff001fef3e = t387;
    *(uint8_t*)0x7fff001fef3d = t388;
    *(uint8_t*)0x7fff001fef3c = t389;
    *(uint8_t*)0x7fff001fef3b = t390;
    *(uint8_t*)0x7fff001fef3a = t391;
    *(uint8_t*)0x7fff001fef39 = t392;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t393;
    *(uint8_t*)0x7fff001fef46 = t394;
    *(uint8_t*)0x7fff001fef45 = t395;
    *(uint8_t*)0x7fff001fef44 = t396;
    *(uint8_t*)0x7fff001fef43 = t397;
    *(uint8_t*)0x7fff001fef42 = t398;
    *(uint8_t*)0x7fff001fef41 = t399;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t400;
    *(uint8_t*)0x7fff001fef66 = t401;
    *(uint8_t*)0x7fff001fef65 = t402;
    *(uint8_t*)0x7fff001fef64 = t403;
    *(uint8_t*)0x7fff001fef63 = t404;
    *(uint8_t*)0x7fff001fef62 = t405;
    *(uint8_t*)0x7fff001fef61 = t406;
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
    *(uint8_t*)0x7fff001fef97 = t407;
    *(uint8_t*)0x7fff001fef96 = t408;
    *(uint8_t*)0x7fff001fef95 = t409;
    *(uint8_t*)0x7fff001fef94 = t410;
    *(uint8_t*)0x7fff001fef93 = t411;
    *(uint8_t*)0x7fff001fef92 = t412;
    *(uint8_t*)0x7fff001fef91 = t413;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t414;
    *(uint8_t*)0x7fff001fef9e = t415;
    *(uint8_t*)0x7fff001fef9d = t416;
    *(uint8_t*)0x7fff001fef9c = t417;
    *(uint8_t*)0x7fff001fef9b = t418;
    *(uint8_t*)0x7fff001fef9a = t419;
    *(uint8_t*)0x7fff001fef99 = t420;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t421;
    *(uint8_t*)0x7fff001fefb6 = t422;
    *(uint8_t*)0x7fff001fefb5 = t423;
    *(uint8_t*)0x7fff001fefb4 = t424;
    *(uint8_t*)0x7fff001fefb3 = t425;
    *(uint8_t*)0x7fff001fefb2 = t426;
    *(uint8_t*)0x7fff001fefb1 = t427;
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

    // 0x1403f4a03: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400378e5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400378f6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14173d1d0: push rbp
    *(uint8_t*)0x7fff001fee37 = t400;
    *(uint8_t*)0x7fff001fee36 = t401;
    *(uint8_t*)0x7fff001fee35 = t402;
    *(uint8_t*)0x7fff001fee34 = t403;
    *(uint8_t*)0x7fff001fee33 = t404;
    *(uint8_t*)0x7fff001fee32 = t405;
    *(uint8_t*)0x7fff001fee31 = t406;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14173d1ef: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2121a6d0b04907dc;

    // 0x14173d1f5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2811;

    // 0x14173d205: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2121a6d0b04907db;

    // 0x14173d20b: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v2841;

    // 0x14173d21e: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfbbbb9246befecfc;

    // 0x14173d228: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2871;

    // 0x14173d261: mov qword ptr [rbp - 0x230], rdi
    *(uint8_t*)0x7fff001fec07 = 0x92;
    *(uint8_t*)0x7fff001fec06 = 0xd8;
    *(uint8_t*)0x7fff001fec05 = 0x36;
    *(uint8_t*)0x7fff001fec04 = 0x9a;
    *(uint8_t*)0x7fff001fec03 = 0xb2;
    *(uint8_t*)0x7fff001fec02 = 0xd2;
    *(uint8_t*)0x7fff001fec01 = 0x45;
    *(uint64_t*)0x7fff001fec00 = v2921;

    // 0x14173d277: mov qword ptr [rbp - 0x240], rsi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v2948;

    // 0x14173d282: mov qword ptr [rbp - 0x248], rdx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v2967;

    // 0x14173d29b: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x7f;
    *(uint8_t*)0x7fff001fecce = 0x34;
    *(uint8_t*)0x7fff001feccd = 0x61;
    *(uint8_t*)0x7fff001feccc = 0xf7;
    *(uint8_t*)0x7fff001feccb = 0xe6;
    *(uint8_t*)0x7fff001fecca = 0x29;
    *(uint8_t*)0x7fff001fecc9 = 0x6f;
    *(uint64_t*)0x7fff001fecc8 = v2992;

    // 0x14173d2a7: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t428;
    *(uint8_t*)0x7fff001fedb6 = t429;
    *(uint8_t*)0x7fff001fedb5 = t430;
    *(uint8_t*)0x7fff001fedb4 = t431;
    *(uint8_t*)0x7fff001fedb3 = t432;
    *(uint8_t*)0x7fff001fedb2 = t433;
    *(uint8_t*)0x7fff001fedb1 = t434;
    *(uint64_t*)0x7fff001fedb0 = v3005;

    // 0x14173d2b0: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t435;
    *(uint8_t*)0x7fff001fed3e = t436;
    *(uint8_t*)0x7fff001fed3d = t437;
    *(uint8_t*)0x7fff001fed3c = t438;
    *(uint8_t*)0x7fff001fed3b = t439;
    *(uint8_t*)0x7fff001fed3a = t440;
    *(uint8_t*)0x7fff001fed39 = t441;
    *(uint64_t*)0x7fff001fed38 = v3018;

    // 0x14173d2bc: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v3031;

    // 0x14173d2c8: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t442;
    *(uint8_t*)0x7fff001fed2e = t443;
    *(uint8_t*)0x7fff001fed2d = t444;
    *(uint8_t*)0x7fff001fed2c = t445;
    *(uint8_t*)0x7fff001fed2b = t446;
    *(uint8_t*)0x7fff001fed2a = t447;
    *(uint8_t*)0x7fff001fed29 = t448;
    *(uint64_t*)0x7fff001fed28 = v3044;

    // 0x14173d2d7: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t449;
    *(uint8_t*)0x7fff001fed26 = t450;
    *(uint8_t*)0x7fff001fed25 = t451;
    *(uint8_t*)0x7fff001fed24 = t452;
    *(uint8_t*)0x7fff001fed23 = t453;
    *(uint8_t*)0x7fff001fed22 = t454;
    *(uint8_t*)0x7fff001fed21 = t455;
    *(uint64_t*)0x7fff001fed20 = v3057;

    // 0x14173d2ee: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3072;

    // 0x14173d2fd: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t456;
    *(uint8_t*)0x7fff001fecde = t457;
    *(uint8_t*)0x7fff001fecdd = t458;
    *(uint8_t*)0x7fff001fecdc = t459;
    *(uint8_t*)0x7fff001fecdb = t460;
    *(uint8_t*)0x7fff001fecda = t461;
    *(uint8_t*)0x7fff001fecd9 = t462;
    *(uint64_t*)0x7fff001fecd8 = v3085;

    // 0x14173d30c: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3098;

    // 0x14173d31b: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = t463;
    *(uint8_t*)0x7fff001fec3e = t464;
    *(uint8_t*)0x7fff001fec3d = t465;
    *(uint8_t*)0x7fff001fec3c = t466;
    *(uint8_t*)0x7fff001fec3b = t467;
    *(uint8_t*)0x7fff001fec3a = t468;
    *(uint8_t*)0x7fff001fec39 = t469;
    *(uint64_t*)0x7fff001fec38 = v3111;

    // 0x14173d32a: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3124;

    // 0x14173d339: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = t470;
    *(uint8_t*)0x7fff001fec2e = t471;
    *(uint8_t*)0x7fff001fec2d = t472;
    *(uint8_t*)0x7fff001fec2c = t473;
    *(uint8_t*)0x7fff001fec2b = t474;
    *(uint8_t*)0x7fff001fec2a = t475;
    *(uint8_t*)0x7fff001fec29 = t476;
    *(uint64_t*)0x7fff001fec28 = v3137;

    // 0x14173d348: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = t477;
    *(uint8_t*)0x7fff001fec26 = t478;
    *(uint8_t*)0x7fff001fec25 = t479;
    *(uint8_t*)0x7fff001fec24 = t480;
    *(uint8_t*)0x7fff001fec23 = t481;
    *(uint8_t*)0x7fff001fec22 = t482;
    *(uint8_t*)0x7fff001fec21 = t483;
    *(uint64_t*)0x7fff001fec20 = v3150;

    // 0x14173d357: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v3163;

    // 0x14173d366: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v3176;

    // 0x14173d375: mov qword ptr [rbp - 0x238], rdx
    *(uint8_t*)0x7fff001febff = t484;
    *(uint8_t*)0x7fff001febfe = t485;
    *(uint8_t*)0x7fff001febfd = t486;
    *(uint8_t*)0x7fff001febfc = t487;
    *(uint8_t*)0x7fff001febfb = t488;
    *(uint8_t*)0x7fff001febfa = t489;
    *(uint8_t*)0x7fff001febf9 = t490;
    *(uint64_t*)0x7fff001febf8 = v3189;

    // 0x14173d37c: movdqu xmmword ptr [rcx + r8], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x14173d3a9: mov qword ptr [rbp - 0x200], r8
    *(uint8_t*)0x7fff001fec37 = t491;
    *(uint8_t*)0x7fff001fec36 = t492;
    *(uint8_t*)0x7fff001fec35 = t493;
    *(uint8_t*)0x7fff001fec34 = t494;
    *(uint8_t*)0x7fff001fec33 = t495;
    *(uint8_t*)0x7fff001fec32 = t496;
    *(uint8_t*)0x7fff001fec31 = t497;
    *(uint64_t*)0x7fff001fec30 = v2886;

    // 0x14173d3bd: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint8_t*)0x18 = 0x0;
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint128_t*)0x10 = 0x0;

    // 0x14173d3e3: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2913;

    // 0x14173d404: mov word ptr [rdx + rcx], ax
    *(uint8_t*)0x21 = 0x0;
    *(uint8_t*)0x20 = 0x0;
    *(uint16_t*)0x20 = 0x0;

    // 0x14173d437: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3404;

    // 0x14173d43f: mov qword ptr [rbp - 0x1f0], r13
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3395;

    // 0x14173d44c: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3452;

    // 0x14173d596: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0xfc40;

    // 0x14173d5b2: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0xfc01;

    // 0x14173d5d5: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0xfc01;

    // 0x14173d60a: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3070;

    // 0x14173d62f: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14173d668: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4154;

    // 0x14173d6b9: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v4241;

    // 0x14173d6d2: mov qword ptr [rsi + rcx], r8
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint64_t*)0x7fff001ff080 = v4278;

    // 0x14173d762: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v4120;

    // 0x14173d7b1: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v4504;

    // 0x14173d7c3: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4529;

    // 0x14173d82d: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v4636;

    // 0x14173d841: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0xc9;
    *(uint8_t*)0x7fff001fede6 = 0x7f;
    *(uint8_t*)0x7fff001fede5 = 0x1f;
    *(uint8_t*)0x7fff001fede4 = 0x16;
    *(uint8_t*)0x7fff001fede3 = 0xe2;
    *(uint8_t*)0x7fff001fede2 = 0x49;
    *(uint8_t*)0x7fff001fede1 = 0xbb;
    *(uint64_t*)0x7fff001fede0 = v4598;

    // 0x14173d883: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0xb5;
    *(uint8_t*)0x7fff001fec56 = 0xf3;
    *(uint8_t*)0x7fff001fec55 = 0x8c;
    *(uint8_t*)0x7fff001fec54 = 0xd;
    *(uint8_t*)0x7fff001fec53 = 0x56;
    *(uint8_t*)0x7fff001fec52 = 0x84;
    *(uint8_t*)0x7fff001fec51 = 0x1f;
    *(uint64_t*)0x7fff001fec50 = v4739;

    // 0x14173d897: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0xff;
    *(uint8_t*)0x7fff001fec6e = 0xff;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v4759;

    // 0x14173d8a1: mov qword ptr [rbp - 0x1d8], r8
    *(uint8_t*)0x7fff001fec5f = 0xff;
    *(uint8_t*)0x7fff001fec5e = 0xff;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v4778;

    // 0x14173d8c1: mov eax, r8d
    *(bytes<0>*)<sym> = t498;

    // 0x14173d8c4: and eax, r9d
    *(bytes<0>*)<sym> = t499;

    // 0x14173d8c9: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fedf3 = t500;
    *(uint8_t*)0x7fff001fedf2 = t501;
    *(uint8_t*)0x7fff001fedf1 = t502;
    *(uint32_t*)0x7fff001fedf0 = v4810;

    // 0x14173d8cc: lea eax, [rcx + r8]
    *(bytes<0>*)<sym> = t498;

    // 0x14173d8d0: and eax, r9d
    *(bytes<0>*)<sym> = t503;

    // 0x14173d8d3: lea esi, [rcx + r8]
    *(bytes<0>*)<sym> = t498;

    // 0x14173d8d7: add esi, 8
    *(bytes<0>*)<sym> = t504;

    // 0x14173d8da: and esi, r9d
    *(bytes<0>*)<sym> = t505;

    // 0x14173d8e3: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4735;

    // 0x14173d8f8: mov ecx, edi
    *(bytes<0>*)<sym> = t506;

    // 0x14173d8fa: and ecx, r9d
    *(bytes<0>*)<sym> = t507;

    // 0x14173d8fd: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = t508;
    *(uint8_t*)0x7fff001fedba = t509;
    *(uint8_t*)0x7fff001fedb9 = t510;
    *(uint32_t*)0x7fff001fedb8 = v4894;

    // 0x14173d909: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173d912: lea r15d, [r14 + rdi]
    *(bytes<0>*)<sym> = t506;

    // 0x14173d916: and r15d, r13d
    *(bytes<0>*)<sym> = t511;

    // 0x14173d919: cmp esi, eax
    *(bytes<0>*)<sym> = t512;

    // 0x14173d91e: adc eax, edi
    *(bytes<0>*)<sym> = t513;

    // 0x14173d920: mov qword ptr [rbp - 0x1c0], r12
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x7f;
    *(uint8_t*)0x7fff001fec74 = 0xff;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x1f;
    *(uint8_t*)0x7fff001fec71 = 0xee;
    *(uint64_t*)0x7fff001fec70 = v2673;

    // 0x14173d931: and r12d, r13d
    *(bytes<0>*)<sym> = t514;

    // 0x14173d945: mov eax, edx
    *(bytes<0>*)<sym> = t515;

    // 0x14173d947: and eax, r13d
    *(bytes<0>*)<sym> = t516;

    // 0x14173d94a: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = t517;
    *(uint8_t*)0x7fff001fedea = t518;
    *(uint8_t*)0x7fff001fede9 = t519;
    *(uint32_t*)0x7fff001fede8 = v5024;

    // 0x14173d950: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173d95a: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173d96e: lea eax, [r9 + rdx]
    *(bytes<0>*)<sym> = t515;

    // 0x14173d97b: and r13d, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x14173d97e: cmp r12d, r15d
    *(bytes<0>*)<sym> = t521;

    // 0x14173d981: adc eax, r14d
    *(bytes<0>*)<sym> = t522;

    // 0x14173d99b: and r12d, ecx
    *(bytes<0>*)<sym> = t523;

    // 0x14173d9b0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t524;
    *(uint8_t*)0x7fff001fedfe = t525;
    *(uint8_t*)0x7fff001fedfd = t526;
    *(uint8_t*)0x7fff001fedfc = t527;
    *(uint8_t*)0x7fff001fedfb = t528;
    *(uint8_t*)0x7fff001fedfa = t529;
    *(uint8_t*)0x7fff001fedf9 = t530;
    *(uint64_t*)0x7fff001fedf8 = v5164;

    // 0x14173d9b4: xor eax, ecx
    *(bytes<0>*)<sym> = t531;

    // 0x14173d9b6: cmp r13d, r12d
    *(bytes<0>*)<sym> = t532;

    // 0x14173d9c0: cmp dword ptr [rbp - 0x48], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173d9d0: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173d9e4: movzx eax, r8b
    *(bytes<0>*)<sym> = t533;
    *(bytes<0>*)<sym> = t534;

    // 0x14173da1b: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v5312;

    // 0x14173daa6: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t535;
    *(uint8_t*)0x7fff001fed1e = t536;
    *(uint8_t*)0x7fff001fed1d = t537;
    *(uint8_t*)0x7fff001fed1c = t538;
    *(uint8_t*)0x7fff001fed1b = t539;
    *(uint8_t*)0x7fff001fed1a = t540;
    *(uint8_t*)0x7fff001fed19 = t541;
    *(uint64_t*)0x7fff001fed18 = v5012;

    // 0x14173daad: lea eax, [r14 + rbx]
    *(bytes<0>*)<sym> = t542;

    // 0x14173dab6: and eax, ebx
    *(bytes<0>*)<sym> = t543;

    // 0x14173dab8: lea r13d, [r14 + rcx]
    *(bytes<0>*)<sym> = t544;

    // 0x14173dabc: add r13d, 8
    *(bytes<0>*)<sym> = t545;

    // 0x14173dac0: and r13d, ebx
    *(bytes<0>*)<sym> = t546;

    // 0x14173dad2: cmp dword ptr [rbp - 0x40], eax
    *(bytes<0>*)<sym> = t547;

    // 0x14173dad9: add r9d, esi
    *(bytes<0>*)<sym> = t548;

    // 0x14173dadc: lea r10d, [r9 + rdi]
    *(bytes<0>*)<sym> = t549;

    // 0x14173dae0: and r10d, r12d
    *(bytes<0>*)<sym> = t550;

    // 0x14173dae3: cmp r13d, eax
    *(bytes<0>*)<sym> = t551;

    // 0x14173dae6: adc edi, r9d
    *(bytes<0>*)<sym> = t552;

    // 0x14173daf3: and r11d, r12d
    *(bytes<0>*)<sym> = t553;

    // 0x14173daf9: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v5468;

    // 0x14173db04: add edx, edi
    *(bytes<0>*)<sym> = t515;

    // 0x14173db08: cmp dword ptr [rbp - 0x78], r10d
    *(bytes<0>*)<sym> = t554;

    // 0x14173db11: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = t555;

    // 0x14173db1b: mov r9d, ecx
    *(bytes<0>*)<sym> = t556;

    // 0x14173db1e: and r9d, esi
    *(bytes<0>*)<sym> = t557;

    // 0x14173db21: or r9d, ebx
    *(bytes<0>*)<sym> = t558;

    // 0x14173db24: lea eax, [r9 + rdx]
    *(bytes<0>*)<sym> = t559;

    // 0x14173db28: and eax, r12d
    *(bytes<0>*)<sym> = t560;

    // 0x14173db2b: cmp r11d, r10d
    *(bytes<0>*)<sym> = t561;

    // 0x14173db2e: adc edx, r9d
    *(bytes<0>*)<sym> = t562;

    // 0x14173db4c: xor r14d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t531;

    // 0x14173db50: and r10d, r12d
    *(bytes<0>*)<sym> = t563;

    // 0x14173db53: cmp eax, r10d
    *(bytes<0>*)<sym> = t564;

    // 0x14173db5d: cmp dword ptr [rbp - 0x48], eax
    *(bytes<0>*)<sym> = t565;

    // 0x14173db6b: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = t566;

    // 0x14173db7c: movzx eax, cl
    *(bytes<0>*)<sym> = t567;
    *(bytes<0>*)<sym> = t568;

    // 0x14173db8b: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t569;
    *(uint8_t*)0x7fff001fed66 = t570;
    *(uint8_t*)0x7fff001fed65 = t571;
    *(uint8_t*)0x7fff001fed64 = t572;
    *(uint8_t*)0x7fff001fed63 = t573;
    *(uint8_t*)0x7fff001fed62 = t574;
    *(uint8_t*)0x7fff001fed61 = t575;
    *(uint64_t*)0x7fff001fed60 = v5855;

    // 0x14173dbb0: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v5875;

    // 0x14173dbce: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t576;
    *(uint8_t*)0x7fff001fedf6 = t577;
    *(uint8_t*)0x7fff001fedf5 = t578;
    *(uint8_t*)0x7fff001fedf4 = t579;
    *(uint8_t*)0x7fff001fedf3 = t580;
    *(uint8_t*)0x7fff001fedf2 = t581;
    *(uint8_t*)0x7fff001fedf1 = t582;
    *(uint64_t*)0x7fff001fedf0 = v5925;

    // 0x14173dbe8: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173dbf0: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173dc35: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v6089;

    // 0x14173dd15: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t583;
    *(uint8_t*)0x7fff001fec86 = t584;
    *(uint8_t*)0x7fff001fec85 = t585;
    *(uint8_t*)0x7fff001fec84 = t586;
    *(uint8_t*)0x7fff001fec83 = t587;
    *(uint8_t*)0x7fff001fec82 = t588;
    *(uint8_t*)0x7fff001fec81 = t589;
    *(uint64_t*)0x7fff001fec80 = v6316;

    // 0x14173dd33: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t590;
    *(uint8_t*)0x7fff001fec7e = t591;
    *(uint8_t*)0x7fff001fec7d = t592;
    *(uint8_t*)0x7fff001fec7c = t593;
    *(uint8_t*)0x7fff001fec7b = t594;
    *(uint8_t*)0x7fff001fec7a = t595;
    *(uint8_t*)0x7fff001fec79 = t596;
    *(uint64_t*)0x7fff001fec78 = v6356;

    // 0x14173dd3d: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v6374;

    // 0x14173dd5e: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint64_t*)0x7fff001fed48 = v6412;

    // 0x14173dda8: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t597;
    *(uint8_t*)0x7fff001fec96 = t598;
    *(uint8_t*)0x7fff001fec95 = t599;
    *(uint8_t*)0x7fff001fec94 = t600;
    *(uint8_t*)0x7fff001fec93 = t601;
    *(uint8_t*)0x7fff001fec92 = t602;
    *(uint8_t*)0x7fff001fec91 = t603;
    *(uint64_t*)0x7fff001fec90 = v6505;

    // 0x14173ddb7: and eax, r10d
    *(bytes<0>*)<sym> = t604;

    // 0x14173de1b: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t605;
    *(uint8_t*)0x7fff001fed56 = t606;
    *(uint8_t*)0x7fff001fed55 = t607;
    *(uint8_t*)0x7fff001fed54 = t608;
    *(uint8_t*)0x7fff001fed53 = t609;
    *(uint8_t*)0x7fff001fed52 = t610;
    *(uint8_t*)0x7fff001fed51 = t611;
    *(uint64_t*)0x7fff001fed50 = v6635;

    // 0x14173de32: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t612;
    *(uint8_t*)0x7fff001fee16 = t613;
    *(uint8_t*)0x7fff001fee15 = t614;
    *(uint8_t*)0x7fff001fee14 = t615;
    *(uint8_t*)0x7fff001fee13 = t616;
    *(uint8_t*)0x7fff001fee12 = t617;
    *(uint8_t*)0x7fff001fee11 = t618;
    *(uint64_t*)0x7fff001fee10 = v6664;

    // 0x14173de9b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t619;
    *(uint8_t*)0x7fff001fed5e = t620;
    *(uint8_t*)0x7fff001fed5d = t621;
    *(uint8_t*)0x7fff001fed5c = t622;
    *(uint8_t*)0x7fff001fed5b = t623;
    *(uint8_t*)0x7fff001fed5a = t624;
    *(uint8_t*)0x7fff001fed59 = t625;
    *(uint64_t*)0x7fff001fed58 = v6792;

    // 0x14173deb2: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t626;
    *(uint8_t*)0x7fff001fee1e = t627;
    *(uint8_t*)0x7fff001fee1d = t628;
    *(uint8_t*)0x7fff001fee1c = t629;
    *(uint8_t*)0x7fff001fee1b = t630;
    *(uint8_t*)0x7fff001fee1a = t631;
    *(uint8_t*)0x7fff001fee19 = t632;
    *(uint64_t*)0x7fff001fee18 = v6821;

    // 0x14173df1c: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t633;
    *(uint8_t*)0x7fff001fed6e = t634;
    *(uint8_t*)0x7fff001fed6d = t635;
    *(uint8_t*)0x7fff001fed6c = t636;
    *(uint8_t*)0x7fff001fed6b = t637;
    *(uint8_t*)0x7fff001fed6a = t638;
    *(uint8_t*)0x7fff001fed69 = t639;
    *(uint64_t*)0x7fff001fed68 = v6954;

    // 0x14173df57: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t640;
    *(uint8_t*)0x7fff001fedbe = t641;
    *(uint8_t*)0x7fff001fedbd = t642;
    *(uint8_t*)0x7fff001fedbc = t643;
    *(uint8_t*)0x7fff001fedbb = t644;
    *(uint8_t*)0x7fff001fedba = t645;
    *(uint8_t*)0x7fff001fedb9 = t646;
    *(uint64_t*)0x7fff001fedb8 = v6568;

    // 0x14173df7c: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t647;
    *(uint8_t*)0x7fff001fed76 = t648;
    *(uint8_t*)0x7fff001fed75 = t649;
    *(uint8_t*)0x7fff001fed74 = t650;
    *(uint8_t*)0x7fff001fed73 = t651;
    *(uint8_t*)0x7fff001fed72 = t652;
    *(uint8_t*)0x7fff001fed71 = t653;
    *(uint64_t*)0x7fff001fed70 = v7085;

    // 0x14173dfc1: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v7163;

    // 0x14173e0ae: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7426;

    // 0x14173e0ba: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v7443;

    // 0x14173e0c2: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7458;

    // 0x14173e0cd: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7473;

    // 0x14173e0d7: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = t654;
    *(uint8_t*)0x7fff001fec9e = t655;
    *(uint8_t*)0x7fff001fec9d = t656;
    *(uint8_t*)0x7fff001fec9c = t657;
    *(uint8_t*)0x7fff001fec9b = t658;
    *(uint8_t*)0x7fff001fec9a = t659;
    *(uint8_t*)0x7fff001fec99 = t660;
    *(uint64_t*)0x7fff001fec98 = v7488;

    // 0x14173e0f0: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = t661;
    *(uint8_t*)0x7fff001feca6 = t662;
    *(uint8_t*)0x7fff001feca5 = t663;
    *(uint8_t*)0x7fff001feca4 = t664;
    *(uint8_t*)0x7fff001feca3 = t665;
    *(uint8_t*)0x7fff001feca2 = t666;
    *(uint8_t*)0x7fff001feca1 = t667;
    *(uint64_t*)0x7fff001feca0 = v7523;

    // 0x14173e137: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t668;
    *(uint8_t*)0x7fff001fecae = t669;
    *(uint8_t*)0x7fff001fecad = t670;
    *(uint8_t*)0x7fff001fecac = t671;
    *(uint8_t*)0x7fff001fecab = t672;
    *(uint8_t*)0x7fff001fecaa = t673;
    *(uint8_t*)0x7fff001feca9 = t674;
    *(uint64_t*)0x7fff001feca8 = v7603;

    // 0x14173e146: and eax, esi
    *(bytes<0>*)<sym> = t675;

    // 0x14173e14b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t676;
    *(uint8_t*)0x7fff001fedee = t677;
    *(uint8_t*)0x7fff001feded = t678;
    *(uint8_t*)0x7fff001fedec = t679;
    *(uint8_t*)0x7fff001fedeb = t680;
    *(uint8_t*)0x7fff001fedea = t681;
    *(uint8_t*)0x7fff001fede9 = t682;
    *(uint64_t*)0x7fff001fede8 = v7626;

    // 0x14173e202: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x80;

    // 0x14173e20e: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7859;

    // 0x14173e233: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x40c2b4ad35318c51;

    // 0x14173e239: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14173e277: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xba8e5fb6f154992f;

    // 0x14173e281: mov dword ptr [rbp - 0x13c], edi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint32_t*)0x7fff001fecf4 = 0x0;

    // 0x14173e2ba: mov byte ptr [rax + rdx], cl
    *(uint8_t*)0x7fff001fece0 = 0x0;

    // 0x14173e2cf: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8056;

    // 0x14173e2ef: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa6179d4e5e0ed1a7;

    // 0x14173e2f9: mov dword ptr [rbp - 0xe8], edi
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x14173e32e: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0xd8;
    *(uint8_t*)0x7fff001fed46 = 0x3b;
    *(uint8_t*)0x7fff001fed45 = 0x13;
    *(uint8_t*)0x7fff001fed44 = 0xb1;
    *(uint8_t*)0x7fff001fed43 = 0x7a;
    *(uint8_t*)0x7fff001fed42 = 0x2a;
    *(uint8_t*)0x7fff001fed41 = 0xe0;
    *(uint64_t*)0x7fff001fed40 = v8180;

    // 0x14173e335: mov qword ptr [rbp - 0x178], r13
    *(uint8_t*)0x7fff001fecbf = t683;
    *(uint8_t*)0x7fff001fecbe = t684;
    *(uint8_t*)0x7fff001fecbd = t685;
    *(uint8_t*)0x7fff001fecbc = t686;
    *(uint8_t*)0x7fff001fecbb = t687;
    *(uint8_t*)0x7fff001fecba = t688;
    *(uint8_t*)0x7fff001fecb9 = t689;
    *(uint64_t*)0x7fff001fecb8 = v7891;

    // 0x14173e358: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8239;

    // 0x14173e360: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8257;

    // 0x14173e36e: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = t690;
    *(uint8_t*)0x7fff001fecc6 = t691;
    *(uint8_t*)0x7fff001fecc5 = t692;
    *(uint8_t*)0x7fff001fecc4 = t693;
    *(uint8_t*)0x7fff001fecc3 = t694;
    *(uint8_t*)0x7fff001fecc2 = t695;
    *(uint8_t*)0x7fff001fecc1 = t696;
    *(uint64_t*)0x7fff001fecc0 = v7772;

    // 0x14173e39a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8324;

    // 0x14173e42c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8486;

    // 0x14173e444: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb0fdf8a1bfd36982;

    // 0x14173e48e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5feb859dcd85aa47;

    // 0x14173e4a0: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8613;

    // 0x14173e4b3: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8630;

    // 0x14173e4bb: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8643;

    // 0x14173e4d2: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v8351;

    // 0x14173e503: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8713;

    // 0x14173e51c: mov qword ptr [r11 + rax], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x14;
    *(uint8_t*)0x7fff001fecf9 = 0xff;
    *(uint64_t*)0x7fff001fecf8 = v8728;

    // 0x14173e53c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x26bacb945ee3c25a;

    // 0x14173e544: mov dword ptr [rbp - 0xc0], eax
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x14173e576: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0xe6;
    *(uint8_t*)0x7fff001fed55 = 0x7a;
    *(uint8_t*)0x7fff001fed54 = 0x93;
    *(uint8_t*)0x7fff001fed53 = 0xf4;
    *(uint8_t*)0x7fff001fed52 = 0x6f;
    *(uint8_t*)0x7fff001fed51 = 0x84;
    *(uint64_t*)0x7fff001fed50 = v8852;

    // 0x14173e5b5: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8924;

    // 0x14173e5bf: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t697;
    *(uint8_t*)0x7fff001fed7e = t698;
    *(uint8_t*)0x7fff001fed7d = t699;
    *(uint8_t*)0x7fff001fed7c = t700;
    *(uint8_t*)0x7fff001fed7b = t701;
    *(uint8_t*)0x7fff001fed7a = t702;
    *(uint8_t*)0x7fff001fed79 = t703;
    *(uint64_t*)0x7fff001fed78 = v8948;

    // 0x14173e6bf: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t704;
    *(uint8_t*)0x7fff001fedb6 = t705;
    *(uint8_t*)0x7fff001fedb5 = t706;
    *(uint8_t*)0x7fff001fedb4 = t707;
    *(uint8_t*)0x7fff001fedb3 = t708;
    *(uint8_t*)0x7fff001fedb2 = t709;
    *(uint8_t*)0x7fff001fedb1 = t710;
    *(uint64_t*)0x7fff001fedb0 = v9297;

    // 0x14173e72e: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9295;

    // 0x14173e739: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t711;
    *(uint8_t*)0x7fff001fed3e = t712;
    *(uint8_t*)0x7fff001fed3d = t713;
    *(uint8_t*)0x7fff001fed3c = t714;
    *(uint8_t*)0x7fff001fed3b = t715;
    *(uint8_t*)0x7fff001fed3a = t716;
    *(uint8_t*)0x7fff001fed39 = t717;
    *(uint64_t*)0x7fff001fed38 = v9473;

    // 0x14173e754: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v9508;

    // 0x14173e770: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t718;
    *(uint8_t*)0x7fff001fed2e = t719;
    *(uint8_t*)0x7fff001fed2d = t720;
    *(uint8_t*)0x7fff001fed2c = t721;
    *(uint8_t*)0x7fff001fed2b = t722;
    *(uint8_t*)0x7fff001fed2a = t723;
    *(uint8_t*)0x7fff001fed29 = t724;
    *(uint64_t*)0x7fff001fed28 = v9543;

    // 0x14173e78f: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t725;
    *(uint8_t*)0x7fff001fed26 = t726;
    *(uint8_t*)0x7fff001fed25 = t727;
    *(uint8_t*)0x7fff001fed24 = t728;
    *(uint8_t*)0x7fff001fed23 = t729;
    *(uint8_t*)0x7fff001fed22 = t730;
    *(uint8_t*)0x7fff001fed21 = t731;
    *(uint64_t*)0x7fff001fed20 = v9578;

    // 0x14173e7a5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v9603;

    // 0x14173e7ef: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9624;

    // 0x14173e806: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173e80d: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173e812: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x14173e838: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9824;

    // 0x14173e849: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x14173e859: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173e862: mov dword ptr [rbp - 0xa8], ebx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x14173e86c: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173e87f: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173e896: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173e8e7: cmp dword ptr [rbp - 0xb0], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173e900: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173e910: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173e922: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173e9bb: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173e9c8: cmp r9, rcx
    *(bytes<0>*)<sym> = v10409;

    // 0x14173ea93: xor edi, r9d
    *(bytes<0>*)<sym> = t732;

    // 0x14173ea96: imul esi, edi
    *(bytes<0>*)<sym> = t733;

    // 0x14173ea99: xor ebx, r11d
    *(bytes<0>*)<sym> = t734;

    // 0x14173ea9c: imul eax, ebx
    *(bytes<0>*)<sym> = t735;

    // 0x14173ea9f: xor eax, esi
    *(bytes<0>*)<sym> = t736;

    // 0x14173eaa5: mov ecx, eax
    *(bytes<0>*)<sym> = t737;

    // 0x14173eb7d: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t738;
    *(uint8_t*)0x7fff001fee46 = t739;
    *(uint8_t*)0x7fff001fee45 = t740;
    *(uint8_t*)0x7fff001fee44 = t741;
    *(uint8_t*)0x7fff001fee43 = t742;
    *(uint8_t*)0x7fff001fee42 = t743;
    *(uint8_t*)0x7fff001fee41 = t744;
    *(uint64_t*)0x7fff001fee40 = v11051;

    // 0x14173eb85: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t745;
    *(uint8_t*)0x7fff001fee4e = t746;
    *(uint8_t*)0x7fff001fee4d = t747;
    *(uint8_t*)0x7fff001fee4c = t748;
    *(uint8_t*)0x7fff001fee4b = t749;
    *(uint8_t*)0x7fff001fee4a = t750;
    *(uint8_t*)0x7fff001fee49 = t751;
    *(uint64_t*)0x7fff001fee48 = v11064;

    // 0x14173eb91: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t752;
    *(uint8_t*)0x7fff001fee76 = t753;
    *(uint8_t*)0x7fff001fee75 = t754;
    *(uint8_t*)0x7fff001fee74 = t755;
    *(uint8_t*)0x7fff001fee73 = t756;
    *(uint8_t*)0x7fff001fee72 = t757;
    *(uint8_t*)0x7fff001fee71 = t758;
    *(uint64_t*)0x7fff001fee70 = v11077;

    // 0x14173eb9d: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v11090;

    // 0x14173eba9: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t759;
    *(uint8_t*)0x7fff001fee96 = t760;
    *(uint8_t*)0x7fff001fee95 = t761;
    *(uint8_t*)0x7fff001fee94 = t762;
    *(uint8_t*)0x7fff001fee93 = t763;
    *(uint8_t*)0x7fff001fee92 = t764;
    *(uint8_t*)0x7fff001fee91 = t765;
    *(uint64_t*)0x7fff001fee90 = v11103;

    // 0x14173ebb5: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t766;
    *(uint8_t*)0x7fff001feece = t767;
    *(uint8_t*)0x7fff001feecd = t768;
    *(uint8_t*)0x7fff001feecc = t769;
    *(uint8_t*)0x7fff001feecb = t770;
    *(uint8_t*)0x7fff001feeca = t771;
    *(uint8_t*)0x7fff001feec9 = t772;
    *(uint64_t*)0x7fff001feec8 = v11116;

    // 0x14173ebc4: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v11129;

    // 0x14173ebcc: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t773;
    *(uint8_t*)0x7fff001fef2e = t774;
    *(uint8_t*)0x7fff001fef2d = t775;
    *(uint8_t*)0x7fff001fef2c = t776;
    *(uint8_t*)0x7fff001fef2b = t777;
    *(uint8_t*)0x7fff001fef2a = t778;
    *(uint8_t*)0x7fff001fef29 = t779;
    *(uint64_t*)0x7fff001fef28 = v10561;

    // 0x14173ebd4: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10974;

    // 0x14173ebdc: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t780;
    *(uint8_t*)0x7fff001fef3e = t781;
    *(uint8_t*)0x7fff001fef3d = t782;
    *(uint8_t*)0x7fff001fef3c = t783;
    *(uint8_t*)0x7fff001fef3b = t784;
    *(uint8_t*)0x7fff001fef3a = t785;
    *(uint8_t*)0x7fff001fef39 = t786;
    *(uint64_t*)0x7fff001fef38 = v11006;

    // 0x14173ebe7: and eax, ecx
    *(bytes<0>*)<sym> = t787;

    // 0x14173ec12: mov qword ptr [r12 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v11225;

    // 0x14173ec32: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t788;
    *(uint8_t*)0x7fff001fef66 = t789;
    *(uint8_t*)0x7fff001fef65 = t790;
    *(uint8_t*)0x7fff001fef64 = t791;
    *(uint8_t*)0x7fff001fef63 = t792;
    *(uint8_t*)0x7fff001fef62 = t793;
    *(uint8_t*)0x7fff001fef61 = t794;
    *(uint64_t*)0x7fff001fef60 = v11260;

    // 0x14173ec90: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0xff;
    *(uint8_t*)0x7fff001fef94 = 0xff;
    *(uint8_t*)0x7fff001fef93 = 0xff;
    *(uint8_t*)0x7fff001fef92 = 0xff;
    *(uint8_t*)0x7fff001fef91 = 0xff;
    *(uint64_t*)0x7fff001fef90 = v11363;

    // 0x14173ecb0: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t795;
    *(uint8_t*)0x7fff001fef9e = t796;
    *(uint8_t*)0x7fff001fef9d = t797;
    *(uint8_t*)0x7fff001fef9c = t798;
    *(uint8_t*)0x7fff001fef9b = t799;
    *(uint8_t*)0x7fff001fef9a = t800;
    *(uint8_t*)0x7fff001fef99 = t801;
    *(uint64_t*)0x7fff001fef98 = v11398;

    // 0x14173ed62: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v11607;

    // 0x14173ed6a: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v11599;

    // 0x14173edd9: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t802;
    *(uint8_t*)0x7fff001fefb6 = t803;
    *(uint8_t*)0x7fff001fefb5 = t804;
    *(uint8_t*)0x7fff001fefb4 = t805;
    *(uint8_t*)0x7fff001fefb3 = t806;
    *(uint8_t*)0x7fff001fefb2 = t807;
    *(uint8_t*)0x7fff001fefb1 = t808;
    *(uint64_t*)0x7fff001fefb0 = v11779;

    // 0x14173ee50: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t809;
    *(uint8_t*)0x7fff001fefde = t810;
    *(uint8_t*)0x7fff001fefdd = t811;
    *(uint8_t*)0x7fff001fefdc = t812;
    *(uint8_t*)0x7fff001fefdb = t813;
    *(uint8_t*)0x7fff001fefda = t814;
    *(uint8_t*)0x7fff001fefd9 = t815;
    *(uint64_t*)0x7fff001fefd8 = v11906;

    // 0x14173ee73: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v11936;

    // 0x14173eeb1: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v11991;

    // 0x14041d515: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xd5;
    *(uint64_t*)0x7fff001fee38 = 0x14041d51a;

    // 0x14041d522: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xd5;
    *(uint64_t*)0x7fff001feff8 = 0x14041d526;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t816;
    *(uint8_t*)0x7fff001feff6 = t817;
    *(uint8_t*)0x7fff001feff5 = t818;
    *(uint8_t*)0x7fff001feff4 = t819;
    *(uint8_t*)0x7fff001feff3 = t820;
    *(uint8_t*)0x7fff001feff2 = t821;
    *(uint8_t*)0x7fff001feff1 = t822;
    *(uint64_t*)0x7fff001feff0 = v12234;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t823;
    *(uint8_t*)0x7fff001fefee = t824;
    *(uint8_t*)0x7fff001fefed = t825;
    *(uint8_t*)0x7fff001fefec = t826;
    *(uint8_t*)0x7fff001fefeb = t827;
    *(uint8_t*)0x7fff001fefea = t828;
    *(uint8_t*)0x7fff001fefe9 = t829;
    *(uint64_t*)0x7fff001fefe8 = v12242;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t830;
    *(uint8_t*)0x7fff001fefe6 = t831;
    *(uint8_t*)0x7fff001fefe5 = t832;
    *(uint8_t*)0x7fff001fefe4 = t833;
    *(uint8_t*)0x7fff001fefe3 = t834;
    *(uint8_t*)0x7fff001fefe2 = t835;
    *(uint8_t*)0x7fff001fefe1 = t836;
    *(uint64_t*)0x7fff001fefe0 = v12274;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0xff;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0xff;
    *(uint8_t*)0x7fff001fefda = 0xff;
    *(uint8_t*)0x7fff001fefd9 = 0xff;
    *(uint64_t*)0x7fff001fefd8 = v12272;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;
```
