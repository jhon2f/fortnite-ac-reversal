# Devirtualized pseudocode — chain driver_14042101b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042101b` |
| seed | `0x959872fd0c757d98` |
| insns_emulated | `3624` |
| expected_insns | `931` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb8cacd1f25bc5c0b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 900 |
| raw mem_writes | 6486 |
| stmts after lifting | 2284 |
| constant-only writes before fold | 1347 |
| constant-only writes after fold  | 1347 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 696 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0x5c79074f4bc6482c
   rcx = 0x0
   rdx = 0x7cdb3d64ea3222ab
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xb8cacd1f25bc5c0d
```

## CSE common sub-expressions

```
    t1 = (v2898 + v2839)
    t2 = (v2949 - v2916)
    t3 = (v5081 ^ v5089)
    t4 = (v5109 - v5102)
    t5 = (v5155 - v5125)
    t6 = (v5245 * v5153)
    t7 = zext<?>(v5253)
    t8 = zext<?>(v5256)
    t9 = zext<?>(v5264)
   t10 = zext<?>(v5267)
   t11 = zext<?>(v5276)
   t12 = zext<?>(v5283)
   t13 = zext<?>(v5292)
   t14 = zext<?>(v5308)
   t15 = zext<?>(v5316)
   t16 = zext<?>(v5326)
   t17 = zext<?>(v5355)
   t18 = zext<?>(v5358)
   t19 = zext<?>(v5366)
   t20 = zext<?>(v5374)
   t21 = zext<?>(v5382)
   t22 = zext<?>(v5390)
   t23 = (v5398 >> 0x16)
   t24 = zext<?>(v5409)
   t25 = zext<?>(v5412)
   t26 = (v5247 >> 0x16)
   t27 = zext<?>(v5434)
   t28 = zext<?>(v5437)
   t29 = concat(0x0, (((~(v5454) & ~(v5458)) == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v5462)
   t31 = zext<?>(v5473)
   t32 = zext<?>(v5488)
   t33 = zext<?>(v5497)
   t34 = zext<?>(v5522)
   t35 = zext<?>(v5525)
   t36 = zext<?>(v5536)
   t37 = concat(0x0, (((~(v5553) & ~(v5557)) == 1) ? 0x1 : 0x0))
   t38 = concat(0x0, (((~(v5570) & ~(v5574)) == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v5578)
   t40 = zext<?>(v5589)
   t41 = zext<?>(v5604)
   t42 = zext<?>(v5618)
   t43 = zext<?>(v5629)
   t44 = zext<?>(v5644)
   t45 = concat(0x0, (((~(v5661) & ~(v5665)) == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5676)
   t47 = zext<?>(v5685)
   t48 = zext<?>(v5694)
   t49 = (v5686 << 0x16)
   t50 = (v5391 | v5702)
   t51 = (v5716 >> 0x2c)
   t52 = (v5736 >> 0x2c)
   t53 = zext<?>(v5745)
   t54 = zext<?>(v5748)
   t55 = concat(0x0, (((~(v5774) & ~(v5778)) == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v5782)
   t57 = concat(0x0, ((v5803 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v5807)
   t59 = zext<?>(v5815)
   t60 = concat(0x0, ((v5835 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v5839)
   t62 = concat(0x0, (((~(v5858) & ~(v5862)) == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v5866)
   t64 = concat(0x0, (((~(v5883) & ~(v5887)) == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v5891)
   t66 = zext<?>(v5900)
   t67 = concat(0x0, ((v5921 == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v5925)
   t69 = zext<?>(v5933)
   t70 = concat(0x0, (((~(v5950) & ~(v5954)) == 1) ? 0x1 : 0x0))
   t71 = concat(0x0, ((v6008 == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v6012)
   t73 = zext<?>(v6020)
   t74 = zext<?>(v6028)
   t75 = zext<?>(v6037)
   t76 = zext<?>(v6046)
   t77 = zext<?>(v6055)
   t78 = zext<?>(v6064)
   t79 = zext<?>(v6073)
   t80 = (v6082 & v5709)
   t81 = (v6074 << 0x2c)
   t82 = (v6084 - v6098)
   t83 = (v6100 + v6091)
   t84 = zext<?>(v6130)
   t85 = zext<?>(v6138)
   t86 = (v6139 - v5960)
   t87 = (v6354 - v6345)
   t88 = (v6364 + v6356)
   t89 = concat(extract<63:8>(v5867), 0x1)
   t90 = concat(extract<63:8>(v6122), 0x1)
   t91 = (v6490 + v6496)
   t92 = (v6496 - v6558)
   t93 = -(v6558)
   t94 = (v6639 + v6352)
   t95 = (v6657 - v6659)
   t96 = (v6673 * v6669)
   t97 = (v6679 + v6675)
   t98 = (v6655 + v6683)
   t99 = (v6683 + v5247)
  t100 = (v6710 - v7010)
  t101 = (v6669 + v7221)
  t102 = (v7231 * v7223)
  t103 = (v7233 + v7010)
  t104 = (v7745 * v7743)
  t105 = (v7751 >> 0x20)
  t106 = (v7760 >> 0x3c)
  t107 = (v7753 >> (zext<64>(extract<7:0>(v7762)) & 0x3f))
  t108 = (v7769 ^ v7747)
  t109 = (v7776 * v7743)
  t110 = (v7783 ^ v7741)
  t111 = (v7796 * v7787)
  t112 = (v7802 ^ v7798)
  t113 = (v7819 * v7787)
  t114 = (v7825 ^ v7741)
  t115 = (v7827 ^ v7821)
  t116 = zext<?>(v7841)
  t117 = zext<?>(v7846)
  t118 = (v7854 * v7787)
  t119 = (v7860 - v7856)
  t120 = extract<63:56>(v2048)
  t121 = extract<55:48>(v2048)
  t122 = extract<47:40>(v2048)
  t123 = extract<39:32>(v2048)
  t124 = extract<31:24>(v2048)
  t125 = extract<23:16>(v2048)
  t126 = extract<15:8>(v2048)
  t127 = extract<63:56>(v2050)
  t128 = extract<55:48>(v2050)
  t129 = extract<47:40>(v2050)
  t130 = extract<39:32>(v2050)
  t131 = extract<31:24>(v2050)
  t132 = extract<23:16>(v2050)
  t133 = extract<15:8>(v2050)
  t134 = extract<63:56>(v2054)
  t135 = extract<55:48>(v2054)
  t136 = extract<47:40>(v2054)
  t137 = extract<39:32>(v2054)
  t138 = extract<31:24>(v2054)
  t139 = extract<23:16>(v2054)
  t140 = extract<15:8>(v2054)
  t141 = extract<63:56>(v2058)
  t142 = extract<55:48>(v2058)
  t143 = extract<47:40>(v2058)
  t144 = extract<39:32>(v2058)
  t145 = extract<31:24>(v2058)
  t146 = extract<23:16>(v2058)
  t147 = extract<15:8>(v2058)
  t148 = extract<63:56>(v2056)
  t149 = extract<55:48>(v2056)
  t150 = extract<47:40>(v2056)
  t151 = extract<39:32>(v2056)
  t152 = extract<31:24>(v2056)
  t153 = extract<23:16>(v2056)
  t154 = extract<15:8>(v2056)
  t155 = extract<63:56>(v2051)
  t156 = extract<55:48>(v2051)
  t157 = extract<47:40>(v2051)
  t158 = extract<39:32>(v2051)
  t159 = extract<31:24>(v2051)
  t160 = extract<23:16>(v2051)
  t161 = extract<15:8>(v2051)
  t162 = extract<63:56>(v2053)
  t163 = extract<55:48>(v2053)
  t164 = extract<47:40>(v2053)
  t165 = extract<39:32>(v2053)
  t166 = extract<31:24>(v2053)
  t167 = extract<23:16>(v2053)
  t168 = extract<15:8>(v2053)
  t169 = extract<63:56>(v2055)
  t170 = extract<55:48>(v2055)
  t171 = extract<47:40>(v2055)
  t172 = extract<39:32>(v2055)
  t173 = extract<31:24>(v2055)
  t174 = extract<23:16>(v2055)
  t175 = extract<15:8>(v2055)
  t176 = extract<63:56>(v2057)
  t177 = extract<55:48>(v2057)
  t178 = extract<47:40>(v2057)
  t179 = extract<39:32>(v2057)
  t180 = extract<31:24>(v2057)
  t181 = extract<23:16>(v2057)
  t182 = extract<15:8>(v2057)
  t183 = extract<63:56>(v2403)
  t184 = extract<55:48>(v2403)
  t185 = extract<47:40>(v2403)
  t186 = extract<39:32>(v2403)
  t187 = extract<31:24>(v2403)
  t188 = extract<23:16>(v2403)
  t189 = extract<15:8>(v2403)
  t190 = extract<63:56>(v2059)
  t191 = extract<55:48>(v2059)
  t192 = extract<47:40>(v2059)
  t193 = extract<39:32>(v2059)
  t194 = extract<31:24>(v2059)
  t195 = extract<23:16>(v2059)
  t196 = extract<15:8>(v2059)
  t197 = extract<63:56>(v2049)
  t198 = extract<55:48>(v2049)
  t199 = extract<47:40>(v2049)
  t200 = extract<39:32>(v2049)
  t201 = extract<31:24>(v2049)
  t202 = extract<23:16>(v2049)
  t203 = extract<15:8>(v2049)
  t204 = extract<63:56>(v2839)
  t205 = extract<55:48>(v2839)
  t206 = extract<47:40>(v2839)
  t207 = extract<39:32>(v2839)
  t208 = extract<31:24>(v2839)
  t209 = extract<23:16>(v2839)
  t210 = extract<15:8>(v2839)
  t211 = extract<63:56>(v5089)
  t212 = extract<55:48>(v5089)
  t213 = extract<47:40>(v5089)
  t214 = extract<39:32>(v5089)
  t215 = extract<31:24>(v5089)
  t216 = extract<23:16>(v5089)
  t217 = extract<15:8>(v5089)
  t218 = extract<63:56>(v5153)
  t219 = extract<55:48>(v5153)
  t220 = extract<47:40>(v5153)
  t221 = extract<39:32>(v5153)
  t222 = extract<31:24>(v5153)
  t223 = extract<23:16>(v5153)
  t224 = extract<15:8>(v5153)
  t225 = extract<63:56>(v5226)
  t226 = extract<55:48>(v5226)
  t227 = extract<47:40>(v5226)
  t228 = extract<39:32>(v5226)
  t229 = extract<31:24>(v5226)
  t230 = extract<23:16>(v5226)
  t231 = extract<15:8>(v5226)
  t232 = extract<31:0>(v5247)
  t233 = (v5253 | extract<31:0>(v5251))
  t234 = extract<31:0>((v5251 + (v5247 * 0x2)))
  t235 = (v5264 - v5256)
  t236 = extract<31:0>((v5247 + v5251))
  t237 = (v5276 - v5256)
  t238 = extract<31:0>((0x1 + v5247))
  t239 = extract<63:56>(v5247)
  t240 = extract<55:48>(v5247)
  t241 = extract<47:40>(v5247)
  t242 = extract<39:32>(v5247)
  t243 = extract<31:24>(v5247)
  t244 = extract<23:16>(v5247)
  t245 = extract<15:8>(v5247)
  t246 = (v5283 & v5292)
  t247 = (v5267 + 0x1)
  t248 = (v5316 - v5308)
  t249 = extract<31:0>(v5279)
  t250 = (v5355 & 0x3fffff)
  t251 = (v5276 & 0x3fffff)
  t252 = (v5283 & 0x3fffff)
  t253 = (v5316 & 0x3fffff)
  t254 = (v5326 & 0x3fffff)
  t255 = extract<31:0>(v5402)
  t256 = (v5409 & 0x3fffff)
  t257 = extract<31:24>(v5412)
  t258 = extract<23:16>(v5412)
  t259 = extract<15:8>(v5412)
  t260 = extract<31:0>((v5427 + v5402))
  t261 = (extract<31:0>(v5402) | extract<31:0>(v5427))
  t262 = (v5358 - v5366)
  t263 = (v5434 + extract<31:0>(v5460))
  t264 = (v5462 & 0x3fffff)
  t265 = extract<31:24>(v5473)
  t266 = extract<23:16>(v5473)
  t267 = extract<15:8>(v5473)
  t268 = extract<7:0>(v5473)
  t269 = (v5462 - v5437)
  t270 = (v5292 & 0x3fffff)
  t271 = (v5497 - 0x1)
  t272 = extract<31:24>(v5497)
  t273 = extract<23:16>(v5497)
  t274 = extract<15:8>(v5497)
  t275 = extract<7:0>(v5497)
  t276 = extract<31:0>(v5427)
  t277 = (v5522 + zext<?>(v5507))
  t278 = (v5525 & 0x3ff)
  t279 = (v5497 - v5382)
  t280 = (v5374 - v5366)
  t281 = (v5488 - extract<31:0>(v5576))
  t282 = (v5578 & 0x3fffff)
  t283 = extract<31:24>(v5589)
  t284 = extract<23:16>(v5589)
  t285 = extract<15:8>(v5589)
  t286 = extract<31:0>((v5579 + v5559))
  t287 = extract<63:56>(v5605)
  t288 = extract<55:48>(v5605)
  t289 = extract<47:40>(v5605)
  t290 = extract<39:32>(v5605)
  t291 = extract<31:24>((v5579 + v5559))
  t292 = extract<23:16>((v5579 + v5559))
  t293 = extract<15:8>((v5579 + v5559))
  t294 = (v5604 + v5536)
  t295 = (v5618 & 0x3fffff)
  t296 = extract<31:24>(v5629)
  t297 = extract<23:16>(v5629)
  t298 = extract<15:8>(v5629)
  t299 = extract<7:0>(v5629)
  t300 = (v5578 & v5536)
  t301 = (v5390 - v5382)
  t302 = (((~(v5661) & ~(v5665)) == 1) ? 0x1 : 0x0)
  t303 = extract<31:0>(v5667)
  t304 = (v5644 + extract<31:0>(v5667))
  t305 = (v5618 - v5676)
  t306 = (0x3fffff & v5685)
  t307 = extract<63:56>(v5718)
  t308 = extract<55:48>(v5718)
  t309 = extract<47:40>(v5718)
  t310 = extract<39:32>(v5718)
  t311 = extract<31:24>(v5718)
  t312 = extract<23:16>(v5718)
  t313 = extract<15:8>(v5718)
  t314 = extract<31:0>(v5738)
  t315 = (v5745 | extract<31:0>(v5718))
  t316 = extract<31:24>(v5748)
  t317 = extract<23:16>(v5748)
  t318 = extract<15:8>(v5748)
  t319 = extract<7:0>(v5748)
  t320 = (v5412 - v5473)
  t321 = (extract<31:0>(v5427) + extract<31:0>(v5460))
  t322 = (v5782 & 0x3fffff)
  t323 = (extract<31:0>(v5805) & extract<31:0>(v5460))
  t324 = (v5807 | extract<31:0>(v5780))
  t325 = (extract<31:0>((v5579 + v5559)) & 0x3fffff)
  t326 = (extract<31:0>(v5837) & extract<31:0>(v5559))
  t327 = (v5536 - v5629)
  t328 = (extract<31:0>(v5864) | v5839)
  t329 = (v5589 - v5473)
  t330 = (v5437 + extract<31:0>(v5576))
  t331 = -(v5891)
  t332 = (v5900 & 0x3fffff)
  t333 = (extract<31:0>(v5923) & extract<31:0>(v5576))
  t334 = (v5925 | extract<31:0>(v5889))
  t335 = (v5694 - v5629)
  t336 = (extract<31:0>(v6010) & extract<31:0>(v5667))
  t337 = (v6012 | extract<31:0>(v5956))
  t338 = (v5933 + v5748)
  t339 = (v6028 + v6020)
  t340 = (extract<31:0>(v5738) + extract<31:0>(v5718))
  t341 = (v6046 + v5815)
  t342 = (v6055 + v5866)
  t343 = (v6064 - v6037)
  t344 = (v5525 << 0x16)
  t345 = (v6130 + v5497)
  t346 = extract<63:56>(v6122)
  t347 = extract<55:48>(v6122)
  t348 = extract<47:40>(v6122)
  t349 = extract<39:32>(v6122)
  t350 = extract<31:24>(v6122)
  t351 = extract<23:16>(v6122)
  t352 = extract<15:8>(v6122)
  t353 = extract<63:56>(v6159)
  t354 = extract<55:48>(v6159)
  t355 = extract<47:40>(v6159)
  t356 = extract<39:32>(v6159)
  t357 = extract<31:24>(v6159)
  t358 = extract<23:16>(v6159)
  t359 = extract<15:8>(v6159)
  t360 = extract<63:56>(v6504)
  t361 = extract<55:48>(v6504)
  t362 = extract<47:40>(v6504)
  t363 = extract<39:32>(v6504)
  t364 = extract<31:24>(v6504)
  t365 = extract<23:16>(v6504)
  t366 = extract<15:8>(v6504)
  t367 = extract<63:56>(v6691)
  t368 = extract<55:48>(v6691)
  t369 = extract<47:40>(v6691)
  t370 = extract<39:32>(v6691)
  t371 = extract<31:24>(v6691)
  t372 = extract<23:16>(v6691)
  t373 = extract<15:8>(v6691)
  t374 = extract<63:56>(v7010)
  t375 = extract<55:48>(v7010)
  t376 = extract<47:40>(v7010)
  t377 = extract<39:32>(v7010)
  t378 = extract<31:24>(v7010)
  t379 = extract<23:16>(v7010)
  t380 = extract<15:8>(v7010)
  t381 = extract<63:56>(v7202)
  t382 = extract<55:48>(v7202)
  t383 = extract<47:40>(v7202)
  t384 = extract<39:32>(v7202)
  t385 = extract<31:24>(v7202)
  t386 = extract<23:16>(v7202)
  t387 = extract<15:8>(v7202)
  t388 = extract<63:56>(v7245)
  t389 = extract<55:48>(v7245)
  t390 = extract<47:40>(v7245)
  t391 = extract<39:32>(v7245)
  t392 = extract<31:24>(v7245)
  t393 = extract<23:16>(v7245)
  t394 = extract<15:8>(v7245)
  t395 = extract<63:56>(v7619)
  t396 = extract<55:48>(v7619)
  t397 = extract<47:40>(v7619)
  t398 = extract<39:32>(v7619)
  t399 = extract<31:24>(v7619)
  t400 = extract<23:16>(v7619)
  t401 = extract<15:8>(v7619)
  t402 = extract<63:56>(v7627)
  t403 = extract<55:48>(v7627)
  t404 = extract<47:40>(v7627)
  t405 = extract<39:32>(v7627)
  t406 = extract<31:24>(v7627)
  t407 = extract<23:16>(v7627)
  t408 = extract<15:8>(v7627)
  t409 = extract<63:56>(v7659)
  t410 = extract<55:48>(v7659)
  t411 = extract<47:40>(v7659)
  t412 = extract<39:32>(v7659)
  t413 = extract<31:24>(v7659)
  t414 = extract<23:16>(v7659)
  t415 = extract<15:8>(v7659)
  t416 = extract<63:56>(v7657)
  t417 = extract<55:48>(v7657)
  t418 = extract<47:40>(v7657)
  t419 = extract<39:32>(v7657)
  t420 = extract<31:24>(v7657)
  t421 = extract<23:16>(v7657)
  t422 = extract<15:8>(v7657)
  t423 = (extract<31:0>(v7787) * 0xf9cdcad1)
  t424 = (v7841 ^ 0x6fb4020b)
  t425 = extract<7:0>(v7856)
  t426 = (0x2 * extract<7:0>(v7856))
  t427 = (0x3 * extract<7:0>(v7856))
  t428 = (0x4 * extract<7:0>(v7856))
  t429 = (0x5 * extract<7:0>(v7856))
  t430 = (0x6 * extract<7:0>(v7856))
  t431 = (0x7 * extract<7:0>(v7856))
  t432 = (0x8 * extract<7:0>(v7856))
  t433 = (0x9 * extract<7:0>(v7856))
  t434 = (0xa * extract<7:0>(v7856))
  t435 = (0xb * extract<7:0>(v7856))
  t436 = (0xc * extract<7:0>(v7856))
  t437 = (0xd * extract<7:0>(v7856))
  t438 = (0xe * extract<7:0>(v7856))
  t439 = (0xf * extract<7:0>(v7856))
  t440 = (0x10 * extract<7:0>(v7856))
  t441 = (0x11 * extract<7:0>(v7856))
  t442 = (0x12 * extract<7:0>(v7856))
  t443 = (0x13 * extract<7:0>(v7856))
  t444 = (0x14 * extract<7:0>(v7856))
  t445 = (0x15 * extract<7:0>(v7856))
  t446 = (0x16 * extract<7:0>(v7856))
  t447 = (0x17 * extract<7:0>(v7856))
  t448 = (0x18 * extract<7:0>(v7856))
  t449 = (0x19 * extract<7:0>(v7856))
  t450 = (0x1a * extract<7:0>(v7856))
  t451 = (0x1b * extract<7:0>(v7856))
  t452 = (0x1c * extract<7:0>(v7856))
  t453 = (0x1d * extract<7:0>(v7856))
  t454 = (0x1e * extract<7:0>(v7856))
  t455 = (0x1f * extract<7:0>(v7856))
  t456 = (0x20 * extract<7:0>(v7856))
  t457 = (0x21 * extract<7:0>(v7856))
  t458 = (0x22 * extract<7:0>(v7856))
  t459 = (0x23 * extract<7:0>(v7856))
  t460 = (0x24 * extract<7:0>(v7856))
  t461 = (0x25 * extract<7:0>(v7856))
  t462 = (0x26 * extract<7:0>(v7856))
  t463 = (0x27 * extract<7:0>(v7856))
  t464 = (0x28 * extract<7:0>(v7856))
  t465 = (0x29 * extract<7:0>(v7856))
  t466 = (0x2a * extract<7:0>(v7856))
  t467 = (0x2b * extract<7:0>(v7856))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ab05de: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141eb3af3: mov rbp, rsp
    rbp = v2809;

    // 0x141eb3afd: mov r13, r12
    r13 = v2673;

    // 0x141eb3b00: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141eb3b08: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x141eb3b10: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x141eb3b18: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x141eb3b27: mov r11, qword ptr [r12 + 0x1b0]
    r11 = v2770;

    // 0x141eb3b76: mov r14, rdi
    r14 = v2856;

    // 0x141eb3b94: add rdx, r9
    rdx = t1;

    // 0x141eb3b97: sub rdx, r14
    rdx = t2;

    // 0x141eb3b9a: sub rdx, rsi
    rdx = v2957;

    // 0x141eb3ba8: add r14, rsi
    r14 = v2988;

    // 0x141eb3bab: add r14, rdx
    r14 = v2996;

    // 0x141eb3bcc: mov rdi, r10
    rdi = v2837;

    // 0x141eb3bf1: mov r10, r8
    r10 = v2835;

    // 0x141eb3c05: add rdx, rsi
    rdx = v3104;

    // 0x141eb3c19: mov rsi, rdi
    rsi = v3034;

    // 0x141eb3c1c: mov r9, rdi
    r9 = v3034;

    // 0x141eb3c1f: xor rsi, rdx
    rsi = v3131;

    // 0x141eb3c26: mov rcx, rsi
    rcx = v3144;

    // 0x141eb3c2d: mov rdi, rsi
    rdi = v3144;

    // 0x141eb3c3a: mov r14, rdi
    r14 = v3173;

    // 0x141eb3c47: mov r8, r9
    r8 = v3135;

    // 0x141eb3c4a: xor r8, rdi
    r8 = v3182;

    // 0x141eb3c51: mov rcx, r8
    rcx = v3193;

    // 0x141eb3c58: mov rsi, r8
    rsi = v3193;

    // 0x141eb3c77: mov rdi, r9
    rdi = v3135;

    // 0x141eb3c7a: xor rdi, rdx
    rdi = v3237;

    // 0x141eb3c81: mov rcx, rdi
    rcx = v3248;

    // 0x141eb3c88: mov r8, rdi
    r8 = v3248;

    // 0x141eb3cb3: mov r8, r9
    r8 = v3135;

    // 0x141eb3cb6: mov r15, r9
    r15 = v3135;

    // 0x141eb3cb9: xor r8, rdx
    r8 = v3304;

    // 0x141eb3cc0: mov rcx, r8
    rcx = v3317;

    // 0x141eb3cc7: mov r9, r8
    r9 = v3317;

    // 0x141eb3ce6: add rcx, qword ptr [r12 + 0x108]
    rcx = v3359;

    // 0x141eb3d2d: mov r9, r15
    r9 = v3308;

    // 0x141eb3d30: xor r9, rdi
    r9 = v3442;

    // 0x141eb3d37: mov rcx, r9
    rcx = v3453;

    // 0x141eb3d3e: mov r10, r9
    r10 = v3453;

    // 0x141eb3d45: shr r10, cl
    r10 = v3468;

    // 0x141eb3d6a: mov r14, rcx
    r14 = v3514;

    // 0x141eb3d7b: mov rsi, r15
    rsi = v3308;

    // 0x141eb3d7e: xor rsi, r8
    rsi = v3534;

    // 0x141eb3d85: mov rcx, rsi
    rcx = v3545;

    // 0x141eb3d8c: mov rdi, rsi
    rdi = v3545;

    // 0x141eb3da3: mov r10, r15
    r10 = v3308;

    // 0x141eb3da6: xor r10, r9
    r10 = v3581;

    // 0x141eb3dad: mov rcx, r10
    rcx = v3592;

    // 0x141eb3db4: mov rsi, r10
    rsi = v3592;

    // 0x141eb3dd6: mov r9, r15
    r9 = v3308;

    // 0x141eb3dd9: xor r9, r8
    r9 = v3643;

    // 0x141eb3de0: mov rcx, r9
    rcx = v3654;

    // 0x141eb3de7: mov r10, r9
    r10 = v3654;

    // 0x141eb3dfe: mov rbx, rcx
    rbx = v3685;

    // 0x141eb3e1f: mov r10, rcx
    r10 = v3725;

    // 0x141eb3e33: mov r8, r15
    r8 = v3308;

    // 0x141eb3e3d: xor r8, rdi
    r8 = v3745;

    // 0x141eb3e44: mov rcx, r8
    rcx = v3767;

    // 0x141eb3e4b: mov r9, r8
    r9 = v3767;

    // 0x141eb3e6c: mov r9, rcx
    r9 = v3816;

    // 0x141eb3e89: sub r8, rdx
    r8 = v3849;

    // 0x141eb3e97: mov rcx, r10
    rcx = v3732;

    // 0x141eb3ea6: mov r10, rdi
    r10 = v3899;

    // 0x141eb3eb3: mov r9, r15
    r9 = v3308;

    // 0x141eb3eb6: xor r9, rdi
    r9 = v3903;

    // 0x141eb3ebd: mov rcx, r9
    rcx = v3914;

    // 0x141eb3ec4: mov r14, r9
    r14 = v3914;

    // 0x141eb3ee9: add r8, rdx
    r8 = v3836;

    // 0x141eb3eec: mov rax, r14
    rax = v3972;

    // 0x141eb3eef: sub rax, r8
    rax = v3998;

    // 0x141eb3f0f: mov r15, r11
    r15 = v2852;

    // 0x141eb3f2d: add rbx, r8
    rbx = v3990;

    // 0x141eb3f34: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v2742;

    // 0x141eb3f46: mov r8, rcx
    r8 = v4085;

    // 0x141eb3f49: mov r11, rcx
    r11 = v4085;

    // 0x141eb3f53: mov rcx, r8
    rcx = v4100;

    // 0x141eb3f5a: mov rsi, r8
    rsi = v4100;

    // 0x141eb3f6e: mov r10, r11
    r10 = v4091;

    // 0x141eb3f71: mov r14, r11
    r14 = v4091;

    // 0x141eb3f7b: mov rcx, r10
    rcx = v4142;

    // 0x141eb3f82: mov r11, r10
    r11 = v4142;

    // 0x141eb3fb4: mov r9, r14
    r9 = v4133;

    // 0x141eb3fbe: mov rcx, r9
    rcx = v4220;

    // 0x141eb3fc5: mov r10, r9
    r10 = v4220;

    // 0x141eb3ff6: sub r12, rbx
    r12 = v4285;

    // 0x141eb4016: mov r10, r14
    r10 = v4133;

    // 0x141eb4027: mov rcx, r10
    rcx = v4343;

    // 0x141eb402e: mov r11, r10
    r11 = v4343;

    // 0x141eb4058: mov r11, rdi
    r11 = v4414;

    // 0x141eb4065: mov r9, r14
    r9 = v4133;

    // 0x141eb406f: mov rcx, r9
    rcx = v4429;

    // 0x141eb4076: mov r10, r9
    r10 = v4429;

    // 0x141eb4087: mov rdx, r11
    rdx = v4460;

    // 0x141eb409b: mov rcx, r10
    rcx = v4480;

    // 0x141eb409e: sub rcx, rbx
    rcx = v4498;

    // 0x141eb40a1: sub rcx, r12
    rcx = v4500;

    // 0x141eb40bf: mov r9, rax
    r9 = v4526;

    // 0x141eb40c9: mov rcx, r9
    rcx = v4539;

    // 0x141eb40d0: mov r8, r9
    r8 = v4539;

    // 0x141eb40e7: mov r14, rax
    r14 = v4526;

    // 0x141eb40f1: mov rcx, r14
    rcx = v4586;

    // 0x141eb40f8: mov r9, r14
    r9 = v4586;

    // 0x141eb411a: mov r11, rax
    r11 = v4526;

    // 0x141eb4124: mov rcx, r11
    rcx = v4648;

    // 0x141eb412b: mov r14, r11
    r14 = v4648;

    // 0x141eb4166: mov r10, rax
    r10 = v4526;

    // 0x141eb4170: mov rcx, r10
    rcx = v4731;

    // 0x141eb4177: mov r14, r10
    r14 = v4731;

    // 0x141eb419c: mov r13, rdx
    r13 = v4467;

    // 0x141eb41a3: mov rdx, qword ptr [rbp - 8]
    rdx = v2947;

    // 0x141eb41b5: add r8, rbx
    r8 = v4066;

    // 0x141eb41c2: sub r10, r8
    r10 = v4836;

    // 0x141eb41ef: mov rcx, rax
    rcx = v4888;

    // 0x141eb41f6: mov rdi, rax
    rdi = v4888;

    // 0x141eb4214: sub rdi, rbx
    rdi = v4935;

    // 0x141eb4217: sub rdi, r12
    rdi = v4953;

    // 0x141eb421a: sub rdi, rsi
    rdi = v4961;

    // 0x141eb421d: sub rdi, r10
    rdi = v4969;

    // 0x141eb422d: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x141eb4231: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141eb423c: add r8, rcx
    r8 = v4997;

    // 0x141eb423f: add r8, r10
    r8 = v5010;

    // 0x141eb425a: add rcx, rax
    rcx = v5028;

    // 0x141eb427e: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141eb428d: xor rax, rcx
    rax = t3;

    // 0x141eb4290: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x141eb4295: sub r8, rax
    r8 = t4;

    // 0x141eb4298: mov rcx, r8
    rcx = v5111;

    // 0x141eb42a0: add rax, rcx
    rax = v5102;

    // 0x141eb42a3: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3859;

    // 0x141eb42a7: or rdi, qword ptr [rbp - 0xc0]
    rdi = v3943;

    // 0x141eb42b2: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141eb42ba: mov rdx, rsi
    rdx = v5153;

    // 0x141eb42c1: sub rdx, rax
    rdx = t5;

    // 0x141eb42c8: add rax, rdx
    rax = v5125;

    // 0x141eb42cb: add rdx, rcx
    rdx = v5121;

    // 0x141eb42ce: sub r8, rdx
    r8 = v5111;

    // 0x141eb42d1: or r13, qword ptr [rbp - 0x20]
    r13 = v4295;

    // 0x141eb42e0: add r8, rax
    r8 = v5180;

    // 0x141eb42f4: imul r10, rsi
    r10 = t6;

    // 0x141eb42f8: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141eb42fd: mov eax, r10d
    rax = t7;

    // 0x141eb4300: or eax, edx
    rax = t8;

    // 0x141eb4302: lea edi, [rdx + r10*2]
    rdi = t9;

    // 0x141eb4306: sub edi, eax
    rdi = t10;

    // 0x141eb4308: lea ecx, [r10 + rdx]
    rcx = t11;

    // 0x141eb430c: mov rbx, rdx
    rbx = v5251;

    // 0x141eb430f: mov edx, ecx
    rdx = t11;

    // 0x141eb4311: sub ecx, eax
    rcx = t12;

    // 0x141eb4313: lea r11d, [r10 + 1]
    r11 = t13;

    // 0x141eb431b: mov esi, ecx
    rsi = t12;

    // 0x141eb431d: and ecx, r11d
    rcx = t14;

    // 0x141eb4320: inc edi
    rdi = t15;

    // 0x141eb4322: mov eax, edi
    rax = t15;

    // 0x141eb4324: sub edi, ecx
    rdi = t16;

    // 0x141eb4326: or r14, qword ptr [rbp - 0xb0]
    r14 = v4846;

    // 0x141eb433a: mov r8d, ebx
    r8 = t17;

    // 0x141eb433d: and r8d, r9d
    r8 = t18;

    // 0x141eb4340: and edx, r9d
    rdx = t19;

    // 0x141eb4343: and esi, r9d
    rsi = t20;

    // 0x141eb4346: and eax, r9d
    rax = t21;

    // 0x141eb4349: and edi, r9d
    rdi = t22;

    // 0x141eb434c: mov r13, rbx
    r13 = v5279;

    // 0x141eb434f: mov r14, rbx
    r14 = v5279;

    // 0x141eb4352: shr r13, 0x16
    r13 = t23;

    // 0x141eb4356: mov ecx, r13d
    rcx = t24;

    // 0x141eb4359: and ecx, r9d
    rcx = t25;

    // 0x141eb435f: shr r10, 0x16
    r10 = t26;

    // 0x141eb4363: lea ecx, [r10 + r13]
    rcx = t27;

    // 0x141eb4367: or r13d, r10d
    r13 = t28;

    // 0x141eb436f: seta bl
    rbx = t29;

    // 0x141eb4372: add ecx, ebx
    rcx = t30;

    // 0x141eb4374: mov r8d, ecx
    r8 = t30;

    // 0x141eb4377: and r8d, r9d
    r8 = t31;

    // 0x141eb437e: sub ecx, r13d
    rcx = t32;

    // 0x141eb4381: and r11d, r9d
    r11 = t33;

    // 0x141eb4388: mov r15d, r11d
    r15 = t33;

    // 0x141eb4392: mov r11d, r10d
    r11 = t34;

    // 0x141eb4395: adc r11d, 0
    r11 = t35;

    // 0x141eb4399: mov r8d, r11d
    r8 = t35;

    // 0x141eb439c: and r8d, 0x3ff
    r8 = t36;

    // 0x141eb43a9: seta r12b
    r12 = t37;

    // 0x141eb43b2: seta r15b
    r15 = t38;

    // 0x141eb43b6: sub ecx, r15d
    rcx = t39;

    // 0x141eb43b9: mov edx, ecx
    rdx = t39;

    // 0x141eb43bb: and edx, r9d
    rdx = t40;

    // 0x141eb43c1: lea edx, [rcx + r12]
    rdx = t41;

    // 0x141eb43cc: add edx, r8d
    rdx = t42;

    // 0x141eb43cf: mov esi, edx
    rsi = t42;

    // 0x141eb43d1: and esi, r9d
    rsi = t43;

    // 0x141eb43d7: and ecx, r8d
    rcx = t44;

    // 0x141eb43de: seta sil
    rsi = t45;

    // 0x141eb43e8: add ecx, esi
    rcx = t46;

    // 0x141eb43ea: sub edx, ecx
    rdx = t47;

    // 0x141eb43ec: and r9d, edx
    r9 = t48;

    // 0x141eb43ef: shl rdx, 0x16
    rdx = t49;

    // 0x141eb43f3: or rdi, rdx
    rdi = t50;

    // 0x141eb43f6: mov rdx, r14
    rdx = v5400;

    // 0x141eb43f9: shr rdx, 0x2c
    rdx = t51;

    // 0x141eb4404: mov rax, qword ptr [rbp - 0x30]
    rax = v5247;

    // 0x141eb4408: shr rax, 0x2c
    rax = t52;

    // 0x141eb440c: mov esi, eax
    rsi = t53;

    // 0x141eb440e: or esi, edx
    rsi = t54;

    // 0x141eb4418: mov r14d, dword ptr [rbp - 0x80]
    r14 = t31;

    // 0x141eb4420: seta dl
    rdx = t55;

    // 0x141eb4423: add r10d, ebx
    r10 = t56;

    // 0x141eb442f: sete sil
    rsi = t57;

    // 0x141eb4433: and esi, ebx
    rsi = t58;

    // 0x141eb4435: or esi, edx
    rsi = t59;

    // 0x141eb4443: sete dl
    rdx = t60;

    // 0x141eb4446: and edx, r12d
    rdx = t61;

    // 0x141eb444b: mov r12d, dword ptr [rbp - 0x7c]
    r12 = t43;

    // 0x141eb4452: seta bl
    rbx = t62;

    // 0x141eb4455: or ebx, edx
    rbx = t63;

    // 0x141eb445d: seta dl
    rdx = t64;

    // 0x141eb4460: add r13d, r15d
    r13 = t65;

    // 0x141eb4463: neg r13d
    r13 = t66;

    // 0x141eb4470: sete r14b
    r14 = t67;

    // 0x141eb4474: and r14d, r15d
    r14 = t68;

    // 0x141eb4477: or r14d, edx
    r14 = t69;

    // 0x141eb4480: seta r10b
    r10 = t70;

    // 0x141eb4484: mov r8, qword ptr [rbp - 0x38]
    r8 = v2673;

    // 0x141eb4488: mov rdx, qword ptr [r8 + 0xe8]
    rdx = v2051;

    // 0x141eb449a: mov r12, qword ptr [r8 + 0x198]
    r12 = v2729;

    // 0x141eb44b2: mov r8, qword ptr [rbp - 0x130]
    r8 = v3004;

    // 0x141eb44b9: mov r15, qword ptr [rbp - 0x128]
    r15 = v3112;

    // 0x141eb44c9: sete r9b
    r9 = t71;

    // 0x141eb44cd: and r9d, dword ptr [rbp - 0x88]
    r9 = t72;

    // 0x141eb44d4: or r9d, r10d
    r9 = t73;

    // 0x141eb44d7: add r14d, dword ptr [rbp - 0x84]
    r14 = t74;

    // 0x141eb44de: add r14d, r9d
    r14 = t75;

    // 0x141eb44e1: add eax, dword ptr [rbp - 0xe0]
    rax = t76;

    // 0x141eb44e7: add eax, esi
    rax = t77;

    // 0x141eb44e9: add eax, ebx
    rax = t78;

    // 0x141eb44eb: sub eax, r14d
    rax = t79;

    // 0x141eb44f8: and rcx, rdi
    rcx = t80;

    // 0x141eb44fb: shl rax, 0x2c
    rax = t81;

    // 0x141eb44ff: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5226;

    // 0x141eb4506: sub rcx, rsi
    rcx = t82;

    // 0x141eb4509: add rcx, rax
    rcx = t83;

    // 0x141eb450c: mov r10, qword ptr [rbp - 0x98]
    r10 = v5335;

    // 0x141eb4517: add rcx, rsi
    rcx = v6098;

    // 0x141eb451a: shl r11d, 0x16
    r11 = t84;

    // 0x141eb451e: add r11d, dword ptr [rbp - 0x8c]
    r11 = t85;

    // 0x141eb4525: sub r11, rdx
    r11 = t86;

    // 0x141eb452c: add r11, rdx
    r11 = v5960;

    // 0x141eb452f: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3308;

    // 0x141eb4536: mov rdx, r9
    rdx = v6167;

    // 0x141eb4544: imul rdx, r13
    rdx = v6171;

    // 0x141eb4552: mov rax, r12
    rax = v5975;

    // 0x141eb4564: mov r15, qword ptr [rbp - 0x68]
    r15 = v4031;

    // 0x141eb4575: mov r8, qword ptr [rbp - 0x70]
    r8 = v4041;

    // 0x141eb4579: or r8, rdi
    r8 = v6250;

    // 0x141eb457c: add r9, rsi
    r9 = v6220;

    // 0x141eb457f: add rsi, qword ptr [rbp - 0x58]
    rsi = v3036;

    // 0x141eb4594: mov r14, qword ptr [rbp - 0x60]
    r14 = v4467;

    // 0x141eb4598: or r8, r14
    r8 = v6252;

    // 0x141eb459f: mov rdx, r9
    rdx = v6259;

    // 0x141eb45a6: sub rsi, rdx
    rsi = v6267;

    // 0x141eb45a9: add rdi, rdx
    rdi = v6311;

    // 0x141eb45b0: add rdi, rsi
    rdi = v6331;

    // 0x141eb45c0: mov r15, qword ptr [rbp - 0x140]
    r15 = v2839;

    // 0x141eb45c7: mov r9, r15
    r9 = v6352;

    // 0x141eb45ca: sub r9, rdx
    r9 = t87;

    // 0x141eb45d7: add rsi, r9
    rsi = t88;

    // 0x141eb45da: mov r8, qword ptr [rbp - 0x108]
    r8 = v3816;

    // 0x141eb45e8: mov bl, byte ptr [rbp - 0x28]
    rbx = t89;

    // 0x141eb45f4: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5051;

    // 0x141eb45fb: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x141eb4618: mov rdi, r12
    rdi = v6401;

    // 0x141eb461b: setne cl
    rcx = t90;

    // 0x141eb461e: or cl, bl
    rcx = t90;

    // 0x141eb4620: and cl, al
    rcx = t90;

    // 0x141eb4622: mov r12, qword ptr [rbp - 0x20]
    r12 = v4295;

    // 0x141eb4626: or r10, r12
    r10 = v6465;

    // 0x141eb462c: or rcx, r14
    rcx = v6474;

    // 0x141eb462f: or rcx, r10
    rcx = v6476;

    // 0x141eb4632: imul rcx, rsi
    rcx = v6366;

    // 0x141eb4643: add rcx, rsi
    rcx = t91;

    // 0x141eb4669: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3514;

    // 0x141eb467f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5089;

    // 0x141eb469c: sub rsi, rcx
    rsi = t92;

    // 0x141eb469f: add rsi, r14
    rsi = v6581;

    // 0x141eb46a2: mov r11, qword ptr [rbp - 0x18]
    r11 = v5135;

    // 0x141eb46ae: mov rdx, r14
    rdx = v6577;

    // 0x141eb46b1: sub rdx, rsi
    rdx = v6614;

    // 0x141eb46c0: sub r14, rcx
    r14 = t93;

    // 0x141eb46c3: add r14, r15
    r14 = t94;

    // 0x141eb46c6: mov rcx, qword ptr [rbp - 8]
    rcx = v5153;

    // 0x141eb46ca: mov rbx, rcx
    rbx = v6655;

    // 0x141eb46cd: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4133;

    // 0x141eb46d4: sub rbx, rdx
    rbx = t95;

    // 0x141eb46d7: imul rbx, r13
    rbx = v6661;

    // 0x141eb46e9: imul r13, rbx
    r13 = t96;

    // 0x141eb46ed: add r13, rdx
    r13 = t97;

    // 0x141eb46f0: add rcx, r13
    rcx = t98;

    // 0x141eb46f7: add r13, qword ptr [rbp - 0x30]
    r13 = t99;

    // 0x141eb4705: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4031;

    // 0x141eb4719: mov r10, qword ptr [rbp - 0x78]
    r10 = v2835;

    // 0x141eb471d: mov r15, qword ptr [rbp - 0xa8]
    r15 = v4997;

    // 0x141eb4727: mov rdi, r10
    rdi = v6743;

    // 0x141eb472a: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3398;

    // 0x141eb473b: mov rsi, r11
    rsi = v6597;

    // 0x141eb473e: lea rdi, [rcx + r8]
    rdi = v6753;

    // 0x141eb4742: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5975;

    // 0x141eb475d: sub rcx, r15
    rcx = v6789;

    // 0x141eb4780: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4467;

    // 0x141eb4788: sub r10, r15
    r10 = v6846;

    // 0x141eb478b: sub r10, r12
    r10 = v6860;

    // 0x141eb47a5: add rdx, rax
    rdx = v6886;

    // 0x141eb47b0: sub rax, rdx
    rax = v6554;

    // 0x141eb47bd: add rdx, rax
    rdx = v6919;

    // 0x141eb47c9: sub rax, rdx
    rax = v6911;

    // 0x141eb47d6: add r10, rax
    r10 = v6952;

    // 0x141eb47dd: sub rax, r10
    rax = v6944;

    // 0x141eb47ea: add rsi, rax
    rsi = v6974;

    // 0x141eb47ed: sub r14, qword ptr [rbp - 0x10]
    r14 = v6647;

    // 0x141eb47f1: sub r14, qword ptr [rbp - 0x28]
    r14 = v6984;

    // 0x141eb47f5: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5335;

    // 0x141eb4800: mov rax, qword ptr [rbp - 8]
    rax = v6691;

    // 0x141eb4804: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6291;

    // 0x141eb4808: imul rax, rcx
    rax = v7006;

    // 0x141eb4810: sub r13, rax
    r13 = t100;

    // 0x141eb4823: mov rsi, rdx
    rsi = v7000;

    // 0x141eb4826: or rsi, rcx
    rsi = v7008;

    // 0x141eb4845: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6525;

    // 0x141eb4849: imul rcx, rsi
    rcx = v7081;

    // 0x141eb4850: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2673;

    // 0x141eb4869: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5962;

    // 0x141eb487d: imul rcx, rsi
    rcx = v7129;

    // 0x141eb4891: mov rsi, rdi
    rsi = v7095;

    // 0x141eb48aa: add rax, qword ptr [rbp - 0xa0]
    rax = v5089;

    // 0x141eb48b1: add rax, qword ptr [rbp - 0x10]
    rax = v7178;

    // 0x141eb48b5: add rax, qword ptr [rbp - 0x28]
    rax = v7186;

    // 0x141eb48b9: add r14, rax
    r14 = v7194;

    // 0x141eb48c3: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4133;

    // 0x141eb48ca: add rbx, rdi
    rbx = t101;

    // 0x141eb48d7: imul rax, rbx
    rax = t102;

    // 0x141eb48db: add rax, qword ptr [rbp - 8]
    rax = t103;

    // 0x141eb48df: add rax, r13
    rax = v7237;

    // 0x141eb48e9: mov rax, qword ptr [rbp - 0xd0]
    rax = v3398;

    // 0x141eb48f0: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4997;

    // 0x141eb48fa: add rax, r8
    rax = v7268;

    // 0x141eb48fd: add rax, r15
    rax = v7276;

    // 0x141eb4900: add rax, r12
    rax = v7284;

    // 0x141eb4903: mov rcx, rax
    rcx = v7292;

    // 0x141eb4913: add rax, r11
    rax = v7304;

    // 0x141eb491d: mov r12, rsi
    r12 = v7159;

    // 0x141eb4939: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2835;

    // 0x141eb493d: add r9, rcx
    r9 = v7347;

    // 0x141eb4943: mov r8, rdx
    r8 = v7266;

    // 0x141eb4946: mov rdx, rdi
    rdx = v7221;

    // 0x141eb494c: sub rdx, rax
    rdx = v7369;

    // 0x141eb494f: mov rsi, rdx
    rsi = v7377;

    // 0x141eb4964: add rdx, rax
    rdx = v7343;

    // 0x141eb496c: sub rax, rdx
    rax = v7409;

    // 0x141eb4977: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4935;

    // 0x141eb497e: sub rsi, rdx
    rsi = v7423;

    // 0x141eb4981: sub rsi, rax
    rsi = v7425;

    // 0x141eb4984: mov rdi, rsi
    rdi = v7433;

    // 0x141eb499c: add rdx, rcx
    rdx = v7357;

    // 0x141eb499f: add rdx, rax
    rdx = v7457;

    // 0x141eb49af: add rax, rsi
    rax = v7475;

    // 0x141eb49d6: add r9, qword ptr [rbp - 0x18]
    r9 = v7349;

    // 0x141eb49da: add r9, qword ptr [rbp - 0x20]
    r9 = v7531;

    // 0x141eb49de: add r9, r10
    r9 = v7539;

    // 0x141eb49e1: add r9, qword ptr [rbp - 0x30]
    r9 = v7547;

    // 0x141eb4a00: pop rbp
    rbp = v2057;

    // 0x1403a1ab8: mov rsp, r12
    rsp = v7331;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6122;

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
    r9 = v6159;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6335;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6504;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7087;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7151;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7202;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7245;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401a4975: mov rsi, rcx
    rsi = v7607;

    // 0x1401a4982: mov rdx, rcx
    rdx = v7607;

    // 0x1401a4985: imul rdx, rax
    rdx = t104;

    // 0x1401a4989: mov r14, rdx
    r14 = v7747;

    // 0x1401a498c: shr r14, 0x20
    r14 = t105;

    // 0x1401a4990: mov rcx, rdx
    rcx = v7747;

    // 0x1401a4993: shr rcx, 0x3c
    rcx = t106;

    // 0x1401a4997: shr r14, cl
    r14 = t107;

    // 0x1401a499a: xor r14, rdx
    r14 = t108;

    // 0x1401a499d: imul r14, rax
    r14 = t109;

    // 0x1401a49a1: xor r14, rsi
    r14 = t110;

    // 0x1401a49b2: imul rcx, r14
    rcx = t111;

    // 0x1401a49c0: xor rdx, rcx
    rdx = t112;

    // 0x1401a49d9: imul rax, r14
    rax = t113;

    // 0x1401a49e7: xor rdx, rsi
    rdx = t114;

    // 0x1401a49ea: xor rdx, rax
    rdx = t115;

    // 0x1401a49ed: imul r8d, r14d, 0xf9cdcad1
    r8 = t116;

    // 0x1401a49f4: xor r8d, 0x6fb4020b
    r8 = t117;

    // 0x1401a4a05: imul rax, r14
    rax = t118;

    // 0x1401a4a10: sub r9, rax
    r9 = t119;

    // 0x1401a4a13: xor ebx, ebx
    rbx = 0x0;

    // 0x1401a4a15: xor ecx, ecx
    rcx = 0x0;

    // 0x1401a4a17: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t120;
    *(uint8_t*)0x7fff001fee4e = t121;
    *(uint8_t*)0x7fff001fee4d = t122;
    *(uint8_t*)0x7fff001fee4c = t123;
    *(uint8_t*)0x7fff001fee4b = t124;
    *(uint8_t*)0x7fff001fee4a = t125;
    *(uint8_t*)0x7fff001fee49 = t126;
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
    *(uint8_t*)0x7fff001fee77 = t127;
    *(uint8_t*)0x7fff001fee76 = t128;
    *(uint8_t*)0x7fff001fee75 = t129;
    *(uint8_t*)0x7fff001fee74 = t130;
    *(uint8_t*)0x7fff001fee73 = t131;
    *(uint8_t*)0x7fff001fee72 = t132;
    *(uint8_t*)0x7fff001fee71 = t133;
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
    *(uint8_t*)0x7fff001fee97 = t134;
    *(uint8_t*)0x7fff001fee96 = t135;
    *(uint8_t*)0x7fff001fee95 = t136;
    *(uint8_t*)0x7fff001fee94 = t137;
    *(uint8_t*)0x7fff001fee93 = t138;
    *(uint8_t*)0x7fff001fee92 = t139;
    *(uint8_t*)0x7fff001fee91 = t140;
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
    *(uint8_t*)0x7fff001feecf = t141;
    *(uint8_t*)0x7fff001feece = t142;
    *(uint8_t*)0x7fff001feecd = t143;
    *(uint8_t*)0x7fff001feecc = t144;
    *(uint8_t*)0x7fff001feecb = t145;
    *(uint8_t*)0x7fff001feeca = t146;
    *(uint8_t*)0x7fff001feec9 = t147;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t148;
    *(uint8_t*)0x7fff001fee26 = t149;
    *(uint8_t*)0x7fff001fee25 = t150;
    *(uint8_t*)0x7fff001fee24 = t151;
    *(uint8_t*)0x7fff001fee23 = t152;
    *(uint8_t*)0x7fff001fee22 = t153;
    *(uint8_t*)0x7fff001fee21 = t154;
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
    *(uint8_t*)0x7fff001fef2f = t155;
    *(uint8_t*)0x7fff001fef2e = t156;
    *(uint8_t*)0x7fff001fef2d = t157;
    *(uint8_t*)0x7fff001fef2c = t158;
    *(uint8_t*)0x7fff001fef2b = t159;
    *(uint8_t*)0x7fff001fef2a = t160;
    *(uint8_t*)0x7fff001fef29 = t161;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t162;
    *(uint8_t*)0x7fff001fef3e = t163;
    *(uint8_t*)0x7fff001fef3d = t164;
    *(uint8_t*)0x7fff001fef3c = t165;
    *(uint8_t*)0x7fff001fef3b = t166;
    *(uint8_t*)0x7fff001fef3a = t167;
    *(uint8_t*)0x7fff001fef39 = t168;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t169;
    *(uint8_t*)0x7fff001fef46 = t170;
    *(uint8_t*)0x7fff001fef45 = t171;
    *(uint8_t*)0x7fff001fef44 = t172;
    *(uint8_t*)0x7fff001fef43 = t173;
    *(uint8_t*)0x7fff001fef42 = t174;
    *(uint8_t*)0x7fff001fef41 = t175;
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
    *(uint8_t*)0x7fff001fef67 = t176;
    *(uint8_t*)0x7fff001fef66 = t177;
    *(uint8_t*)0x7fff001fef65 = t178;
    *(uint8_t*)0x7fff001fef64 = t179;
    *(uint8_t*)0x7fff001fef63 = t180;
    *(uint8_t*)0x7fff001fef62 = t181;
    *(uint8_t*)0x7fff001fef61 = t182;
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
    *(uint8_t*)0x7fff001fef97 = t183;
    *(uint8_t*)0x7fff001fef96 = t184;
    *(uint8_t*)0x7fff001fef95 = t185;
    *(uint8_t*)0x7fff001fef94 = t186;
    *(uint8_t*)0x7fff001fef93 = t187;
    *(uint8_t*)0x7fff001fef92 = t188;
    *(uint8_t*)0x7fff001fef91 = t189;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t190;
    *(uint8_t*)0x7fff001fef9e = t191;
    *(uint8_t*)0x7fff001fef9d = t192;
    *(uint8_t*)0x7fff001fef9c = t193;
    *(uint8_t*)0x7fff001fef9b = t194;
    *(uint8_t*)0x7fff001fef9a = t195;
    *(uint8_t*)0x7fff001fef99 = t196;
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
    *(uint8_t*)0x7fff001fefb7 = t197;
    *(uint8_t*)0x7fff001fefb6 = t198;
    *(uint8_t*)0x7fff001fefb5 = t199;
    *(uint8_t*)0x7fff001fefb4 = t200;
    *(uint8_t*)0x7fff001fefb3 = t201;
    *(uint8_t*)0x7fff001fefb2 = t202;
    *(uint8_t*)0x7fff001fefb1 = t203;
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

    // 0x140421032: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ab05ef: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ab05fd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141ab060f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141ab0621: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x141ab0636: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x141eb3af2: push rbp
    *(uint8_t*)0x7fff001fee37 = t176;
    *(uint8_t*)0x7fff001fee36 = t177;
    *(uint8_t*)0x7fff001fee35 = t178;
    *(uint8_t*)0x7fff001fee34 = t179;
    *(uint8_t*)0x7fff001fee33 = t180;
    *(uint8_t*)0x7fff001fee32 = t181;
    *(uint8_t*)0x7fff001fee31 = t182;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141eb3b20: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t204;
    *(uint8_t*)0x7fff001fecf6 = t205;
    *(uint8_t*)0x7fff001fecf5 = t206;
    *(uint8_t*)0x7fff001fecf4 = t207;
    *(uint8_t*)0x7fff001fecf3 = t208;
    *(uint8_t*)0x7fff001fecf2 = t209;
    *(uint8_t*)0x7fff001fecf1 = t210;
    *(uint64_t*)0x7fff001fecf0 = v2839;

    // 0x141eb3b46: cmp r11, rax
    *(bytes<0>*)<sym> = 0xba8bd3178bc9e45b;

    // 0x141eb3b59: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xba8bd3178bc9e45c;

    // 0x141eb3b8d: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x6fb3f5b89b3466d2;

    // 0x141eb3ba1: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v2947;

    // 0x141eb3bae: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x3a;
    *(uint8_t*)0x7fff001fed06 = 0x18;
    *(uint8_t*)0x7fff001fed05 = 0xc5;
    *(uint8_t*)0x7fff001fed04 = 0xbf;
    *(uint8_t*)0x7fff001fed03 = 0x82;
    *(uint8_t*)0x7fff001fed02 = 0xaa;
    *(uint8_t*)0x7fff001fed01 = 0x8d;
    *(uint64_t*)0x7fff001fed00 = v3004;

    // 0x141eb3bd3: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3036;

    // 0x141eb3bf4: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v2835;

    // 0x141eb3c08: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x1a;
    *(uint8_t*)0x7fff001fed09 = 0x49;
    *(uint64_t*)0x7fff001fed08 = v3112;

    // 0x141eb3cee: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3363;

    // 0x141eb3d05: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0xc;
    *(uint8_t*)0x7fff001fed66 = 0x8a;
    *(uint8_t*)0x7fff001fed65 = 0xea;
    *(uint8_t*)0x7fff001fed64 = 0x6c;
    *(uint8_t*)0x7fff001fed63 = 0x26;
    *(uint8_t*)0x7fff001fed62 = 0x20;
    *(uint8_t*)0x7fff001fed61 = 0x84;
    *(uint64_t*)0x7fff001fed60 = v3398;

    // 0x141eb3d5c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbb9b28705a6c53f4;

    // 0x141eb3d6d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3514;

    // 0x141eb3e01: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xf;
    *(uint8_t*)0x7fff001fed26 = 0xa0;
    *(uint8_t*)0x7fff001fed25 = 0x93;
    *(uint8_t*)0x7fff001fed24 = 0xd1;
    *(uint8_t*)0x7fff001fed23 = 0x7;
    *(uint8_t*)0x7fff001fed22 = 0xa;
    *(uint8_t*)0x7fff001fed21 = 0x5b;
    *(uint64_t*)0x7fff001fed20 = v3685;

    // 0x141eb3e22: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xa9;
    *(uint8_t*)0x7fff001fed1e = 0x2f;
    *(uint8_t*)0x7fff001fed1d = 0x45;
    *(uint8_t*)0x7fff001fed1c = 0xf;
    *(uint8_t*)0x7fff001fed1b = 0x3c;
    *(uint8_t*)0x7fff001fed1a = 0xc1;
    *(uint8_t*)0x7fff001fed19 = 0xd2;
    *(uint64_t*)0x7fff001fed18 = v3725;

    // 0x141eb3e36: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3308;

    // 0x141eb3e6f: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xdf;
    *(uint8_t*)0x7fff001fed2e = 0x99;
    *(uint8_t*)0x7fff001fed2d = 0x39;
    *(uint8_t*)0x7fff001fed2c = 0x85;
    *(uint8_t*)0x7fff001fed2b = 0x53;
    *(uint8_t*)0x7fff001fed2a = 0x2b;
    *(uint8_t*)0x7fff001fed29 = 0xa7;
    *(uint64_t*)0x7fff001fed28 = v3816;

    // 0x141eb3e8f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3859;

    // 0x141eb3ed1: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3943;

    // 0x141eb3ee2: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0x23;
    *(uint8_t*)0x7fff001fecee = 0x9f;
    *(uint8_t*)0x7fff001feced = 0x1a;
    *(uint8_t*)0x7fff001fecec = 0x34;
    *(uint8_t*)0x7fff001feceb = 0xe1;
    *(uint8_t*)0x7fff001fecea = 0xc3;
    *(uint8_t*)0x7fff001fece9 = 0x27;
    *(uint64_t*)0x7fff001fece8 = v3972;

    // 0x141eb3f12: cmp r11, rax
    *(bytes<0>*)<sym> = 0x867143ba90e099a5;

    // 0x141eb3f18: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4041;

    // 0x141eb3f26: cmp r11, rax
    *(bytes<0>*)<sym> = 0x867143ba90e099a6;

    // 0x141eb3f30: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x141eb3ffd: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4295;

    // 0x141eb4019: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x11;
    *(uint8_t*)0x7fff001fed6e = 0xb8;
    *(uint8_t*)0x7fff001fed6d = 0xff;
    *(uint8_t*)0x7fff001fed6c = 0x7b;
    *(uint8_t*)0x7fff001fed6b = 0xda;
    *(uint8_t*)0x7fff001fed6a = 0x33;
    *(uint8_t*)0x7fff001fed69 = 0x74;
    *(uint64_t*)0x7fff001fed68 = v4133;

    // 0x141eb4051: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x133ee5f46e5e80a4;

    // 0x141eb4094: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x30;
    *(uint8_t*)0x7fff001fecfe = 0x36;
    *(uint8_t*)0x7fff001fecfd = 0xf9;
    *(uint8_t*)0x7fff001fecfc = 0x68;
    *(uint8_t*)0x7fff001fecfb = 0x2;
    *(uint8_t*)0x7fff001fecfa = 0x63;
    *(uint8_t*)0x7fff001fecf9 = 0xc8;
    *(uint64_t*)0x7fff001fecf8 = v4480;

    // 0x141eb419f: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4467;

    // 0x141eb41aa: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x33;
    *(uint8_t*)0x7fff001fedce = 0x17;
    *(uint8_t*)0x7fff001fedcd = 0x3e;
    *(uint8_t*)0x7fff001fedcc = 0xed;
    *(uint8_t*)0x7fff001fedcb = 0x55;
    *(uint8_t*)0x7fff001fedca = 0xf9;
    *(uint8_t*)0x7fff001fedc9 = 0x7c;
    *(uint64_t*)0x7fff001fedc8 = v4031;

    // 0x141eb41c9: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4846;

    // 0x141eb420d: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0xd;
    *(uint8_t*)0x7fff001fed16 = 0xba;
    *(uint8_t*)0x7fff001fed15 = 0x3;
    *(uint8_t*)0x7fff001fed14 = 0x12;
    *(uint8_t*)0x7fff001fed13 = 0xf2;
    *(uint8_t*)0x7fff001fed12 = 0x38;
    *(uint8_t*)0x7fff001fed11 = 0x7b;
    *(uint64_t*)0x7fff001fed10 = v4935;

    // 0x141eb4235: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x3d;
    *(uint8_t*)0x7fff001fed8e = 0x49;
    *(uint8_t*)0x7fff001fed8d = 0x57;
    *(uint8_t*)0x7fff001fed8c = 0xe;
    *(uint8_t*)0x7fff001fed8b = 0xde;
    *(uint8_t*)0x7fff001fed8a = 0x6a;
    *(uint8_t*)0x7fff001fed89 = 0x8f;
    *(uint64_t*)0x7fff001fed88 = v4997;

    // 0x141eb4253: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4917;

    // 0x141eb425d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x2;
    *(uint8_t*)0x7fff001fed7e = 0xe7;
    *(uint8_t*)0x7fff001fed7d = 0x37;
    *(uint8_t*)0x7fff001fed7c = 0x47;
    *(uint8_t*)0x7fff001fed7b = 0xcb;
    *(uint8_t*)0x7fff001fed7a = 0x16;
    *(uint8_t*)0x7fff001fed79 = 0x1a;
    *(uint64_t*)0x7fff001fed78 = v5051;

    // 0x141eb4286: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t211;
    *(uint8_t*)0x7fff001fed96 = t212;
    *(uint8_t*)0x7fff001fed95 = t213;
    *(uint8_t*)0x7fff001fed94 = t214;
    *(uint8_t*)0x7fff001fed93 = t215;
    *(uint8_t*)0x7fff001fed92 = t216;
    *(uint8_t*)0x7fff001fed91 = t217;
    *(uint64_t*)0x7fff001fed90 = v5089;

    // 0x141eb42ae: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v5135;

    // 0x141eb42bd: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t218;
    *(uint8_t*)0x7fff001fee2e = t219;
    *(uint8_t*)0x7fff001fee2d = t220;
    *(uint8_t*)0x7fff001fee2c = t221;
    *(uint8_t*)0x7fff001fee2b = t222;
    *(uint8_t*)0x7fff001fee2a = t223;
    *(uint8_t*)0x7fff001fee29 = t224;
    *(uint64_t*)0x7fff001fee28 = v5153;

    // 0x141eb42d5: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5204;

    // 0x141eb42e3: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t225;
    *(uint8_t*)0x7fff001fed4e = t226;
    *(uint8_t*)0x7fff001fed4d = t227;
    *(uint8_t*)0x7fff001fed4c = t228;
    *(uint8_t*)0x7fff001fed4b = t229;
    *(uint8_t*)0x7fff001fed4a = t230;
    *(uint8_t*)0x7fff001fed49 = t231;
    *(uint64_t*)0x7fff001fed48 = v5226;

    // 0x141eb42fd: mov eax, r10d
    *(bytes<0>*)<sym> = t232;

    // 0x141eb4300: or eax, edx
    *(bytes<0>*)<sym> = t233;

    // 0x141eb4302: lea edi, [rdx + r10*2]
    *(bytes<0>*)<sym> = t234;

    // 0x141eb4306: sub edi, eax
    *(bytes<0>*)<sym> = t235;

    // 0x141eb4308: lea ecx, [r10 + rdx]
    *(bytes<0>*)<sym> = t236;

    // 0x141eb4311: sub ecx, eax
    *(bytes<0>*)<sym> = t237;

    // 0x141eb4313: lea r11d, [r10 + 1]
    *(bytes<0>*)<sym> = t238;

    // 0x141eb4317: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t239;
    *(uint8_t*)0x7fff001fee06 = t240;
    *(uint8_t*)0x7fff001fee05 = t241;
    *(uint8_t*)0x7fff001fee04 = t242;
    *(uint8_t*)0x7fff001fee03 = t243;
    *(uint8_t*)0x7fff001fee02 = t244;
    *(uint8_t*)0x7fff001fee01 = t245;
    *(uint64_t*)0x7fff001fee00 = v5247;

    // 0x141eb431d: and ecx, r11d
    *(bytes<0>*)<sym> = t246;

    // 0x141eb4320: inc edi
    *(bytes<0>*)<sym> = t247;

    // 0x141eb4324: sub edi, ecx
    *(bytes<0>*)<sym> = t248;

    // 0x141eb432d: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5335;

    // 0x141eb433a: mov r8d, ebx
    *(bytes<0>*)<sym> = t249;

    // 0x141eb433d: and r8d, r9d
    *(bytes<0>*)<sym> = t250;

    // 0x141eb4340: and edx, r9d
    *(bytes<0>*)<sym> = t251;

    // 0x141eb4343: and esi, r9d
    *(bytes<0>*)<sym> = t252;

    // 0x141eb4346: and eax, r9d
    *(bytes<0>*)<sym> = t253;

    // 0x141eb4349: and edi, r9d
    *(bytes<0>*)<sym> = t254;

    // 0x141eb4356: mov ecx, r13d
    *(bytes<0>*)<sym> = t255;

    // 0x141eb4359: and ecx, r9d
    *(bytes<0>*)<sym> = t256;

    // 0x141eb435c: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = t257;
    *(uint8_t*)0x7fff001fedea = t258;
    *(uint8_t*)0x7fff001fede9 = t259;
    *(uint32_t*)0x7fff001fede8 = v5412;

    // 0x141eb4363: lea ecx, [r10 + r13]
    *(bytes<0>*)<sym> = t260;

    // 0x141eb4367: or r13d, r10d
    *(bytes<0>*)<sym> = t261;

    // 0x141eb436c: cmp r8d, edx
    *(bytes<0>*)<sym> = t262;

    // 0x141eb4372: add ecx, ebx
    *(bytes<0>*)<sym> = t263;

    // 0x141eb4377: and r8d, r9d
    *(bytes<0>*)<sym> = t264;

    // 0x141eb437a: mov dword ptr [rbp - 0x80], r8d
    *(uint8_t*)0x7fff001fedb3 = t265;
    *(uint8_t*)0x7fff001fedb2 = t266;
    *(uint8_t*)0x7fff001fedb1 = t267;
    *(uint8_t*)0x7fff001fedb0 = t268;
    *(uint32_t*)0x7fff001fedb0 = v5473;

    // 0x141eb437e: sub ecx, r13d
    *(bytes<0>*)<sym> = t269;

    // 0x141eb4381: and r11d, r9d
    *(bytes<0>*)<sym> = t270;

    // 0x141eb4384: cmp r11d, 1
    *(bytes<0>*)<sym> = t271;

    // 0x141eb438b: mov dword ptr [rbp - 0x8c], r11d
    *(uint8_t*)0x7fff001feda7 = t272;
    *(uint8_t*)0x7fff001feda6 = t273;
    *(uint8_t*)0x7fff001feda5 = t274;
    *(uint8_t*)0x7fff001feda4 = t275;
    *(uint32_t*)0x7fff001feda4 = v5497;

    // 0x141eb4392: mov r11d, r10d
    *(bytes<0>*)<sym> = t276;

    // 0x141eb4395: adc r11d, 0
    *(bytes<0>*)<sym> = t277;

    // 0x141eb439c: and r8d, 0x3ff
    *(bytes<0>*)<sym> = t278;

    // 0x141eb43a6: cmp r15d, eax
    *(bytes<0>*)<sym> = t279;

    // 0x141eb43b0: cmp esi, edx
    *(bytes<0>*)<sym> = t280;

    // 0x141eb43b6: sub ecx, r15d
    *(bytes<0>*)<sym> = t281;

    // 0x141eb43bb: and edx, r9d
    *(bytes<0>*)<sym> = t282;

    // 0x141eb43be: mov dword ptr [rbp - 0x40], edx
    *(uint8_t*)0x7fff001fedf3 = t283;
    *(uint8_t*)0x7fff001fedf2 = t284;
    *(uint8_t*)0x7fff001fedf1 = t285;
    *(uint32_t*)0x7fff001fedf0 = v5589;

    // 0x141eb43c1: lea edx, [rcx + r12]
    *(bytes<0>*)<sym> = t286;

    // 0x141eb43c5: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t287;
    *(uint8_t*)0x7fff001fed5e = t288;
    *(uint8_t*)0x7fff001fed5d = t289;
    *(uint8_t*)0x7fff001fed5c = t290;
    *(uint8_t*)0x7fff001fed5b = t291;
    *(uint8_t*)0x7fff001fed5a = t292;
    *(uint8_t*)0x7fff001fed59 = t293;
    *(uint64_t*)0x7fff001fed58 = v5605;

    // 0x141eb43cc: add edx, r8d
    *(bytes<0>*)<sym> = t294;

    // 0x141eb43d1: and esi, r9d
    *(bytes<0>*)<sym> = t295;

    // 0x141eb43d4: mov dword ptr [rbp - 0x7c], esi
    *(uint8_t*)0x7fff001fedb7 = t296;
    *(uint8_t*)0x7fff001fedb6 = t297;
    *(uint8_t*)0x7fff001fedb5 = t298;
    *(uint8_t*)0x7fff001fedb4 = t299;
    *(uint32_t*)0x7fff001fedb4 = v5629;

    // 0x141eb43d7: and ecx, r8d
    *(bytes<0>*)<sym> = t300;

    // 0x141eb43dc: cmp edi, eax
    *(bytes<0>*)<sym> = t301;

    // 0x141eb43e2: mov dword ptr [rbp - 0x88], esi
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = t302;
    *(uint32_t*)0x7fff001feda8 = t303;

    // 0x141eb43e8: add ecx, esi
    *(bytes<0>*)<sym> = t304;

    // 0x141eb43ea: sub edx, ecx
    *(bytes<0>*)<sym> = t305;

    // 0x141eb43ec: and r9d, edx
    *(bytes<0>*)<sym> = t306;

    // 0x141eb43fd: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t307;
    *(uint8_t*)0x7fff001fed56 = t308;
    *(uint8_t*)0x7fff001fed55 = t309;
    *(uint8_t*)0x7fff001fed54 = t310;
    *(uint8_t*)0x7fff001fed53 = t311;
    *(uint8_t*)0x7fff001fed52 = t312;
    *(uint8_t*)0x7fff001fed51 = t313;
    *(uint64_t*)0x7fff001fed50 = v5718;

    // 0x141eb440c: mov esi, eax
    *(bytes<0>*)<sym> = t314;

    // 0x141eb440e: or esi, edx
    *(bytes<0>*)<sym> = t315;

    // 0x141eb4410: mov dword ptr [rbp - 0x84], esi
    *(uint8_t*)0x7fff001fedaf = t316;
    *(uint8_t*)0x7fff001fedae = t317;
    *(uint8_t*)0x7fff001fedad = t318;
    *(uint8_t*)0x7fff001fedac = t319;
    *(uint32_t*)0x7fff001fedac = v5748;

    // 0x141eb441c: cmp dword ptr [rbp - 0x48], r14d
    *(bytes<0>*)<sym> = t320;

    // 0x141eb4423: add r10d, ebx
    *(bytes<0>*)<sym> = t321;

    // 0x141eb4428: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = t322;

    // 0x141eb4433: and esi, ebx
    *(bytes<0>*)<sym> = t323;

    // 0x141eb4435: or esi, edx
    *(bytes<0>*)<sym> = t324;

    // 0x141eb4439: test dword ptr [rbp - 0xd8], 0x3fffff
    *(bytes<0>*)<sym> = t325;

    // 0x141eb4446: and edx, r12d
    *(bytes<0>*)<sym> = t326;

    // 0x141eb444f: cmp r8d, r12d
    *(bytes<0>*)<sym> = t327;

    // 0x141eb4455: or ebx, edx
    *(bytes<0>*)<sym> = t328;

    // 0x141eb4459: cmp dword ptr [rbp - 0x40], r14d
    *(bytes<0>*)<sym> = t329;

    // 0x141eb4460: add r13d, r15d
    *(bytes<0>*)<sym> = t330;

    // 0x141eb4463: neg r13d
    *(bytes<0>*)<sym> = t331;

    // 0x141eb4469: test r13d, 0x3fffff
    *(bytes<0>*)<sym> = t332;

    // 0x141eb4474: and r14d, r15d
    *(bytes<0>*)<sym> = t333;

    // 0x141eb4477: or r14d, edx
    *(bytes<0>*)<sym> = t334;

    // 0x141eb447d: cmp r9d, r12d
    *(bytes<0>*)<sym> = t335;

    // 0x141eb4496: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5962;

    // 0x141eb44c0: mov qword ptr [r9 + r8], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1a;
    *(uint8_t*)0x7fff001ff009 = 0x49;
    *(uint64_t*)0x7fff001ff008 = v5983;

    // 0x141eb44c7: test ecx, ecx
    *(bytes<0>*)<sym> = v5676;

    // 0x141eb44cd: and r9d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t336;

    // 0x141eb44d4: or r9d, r10d
    *(bytes<0>*)<sym> = t337;

    // 0x141eb44d7: add r14d, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t338;

    // 0x141eb44de: add r14d, r9d
    *(bytes<0>*)<sym> = t339;

    // 0x141eb44e1: add eax, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t340;

    // 0x141eb44e7: add eax, esi
    *(bytes<0>*)<sym> = t341;

    // 0x141eb44e9: add eax, ebx
    *(bytes<0>*)<sym> = t342;

    // 0x141eb44eb: sub eax, r14d
    *(bytes<0>*)<sym> = t343;

    // 0x141eb451a: shl r11d, 0x16
    *(bytes<0>*)<sym> = t344;

    // 0x141eb451e: add r11d, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t345;

    // 0x141eb4555: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0xab;
    *(uint8_t*)0x7fff001fedf6 = 0x3a;
    *(uint8_t*)0x7fff001fedf5 = 0x57;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x29;
    *(uint8_t*)0x7fff001fedf2 = 0xc7;
    *(uint8_t*)0x7fff001fedf1 = 0xfc;
    *(uint64_t*)0x7fff001fedf0 = v5975;

    // 0x141eb459b: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6291;

    // 0x141eb45ff: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = 0x2;
    *(uint8_t*)0x7fff001fee46 = 0xe7;
    *(uint8_t*)0x7fff001fee45 = 0x37;
    *(uint8_t*)0x7fff001fee44 = 0x47;
    *(uint8_t*)0x7fff001fee43 = 0xcb;
    *(uint8_t*)0x7fff001fee42 = 0x16;
    *(uint8_t*)0x7fff001fee41 = 0x1a;
    *(uint64_t*)0x7fff001fee40 = v6399;

    // 0x141eb4603: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t346;
    *(uint8_t*)0x7fff001fee4e = t347;
    *(uint8_t*)0x7fff001fee4d = t348;
    *(uint8_t*)0x7fff001fee4c = t349;
    *(uint8_t*)0x7fff001fee4b = t350;
    *(uint8_t*)0x7fff001fee4a = t351;
    *(uint8_t*)0x7fff001fee49 = t352;
    *(uint64_t*)0x7fff001fee48 = v6122;

    // 0x141eb4608: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t353;
    *(uint8_t*)0x7fff001fef2e = t354;
    *(uint8_t*)0x7fff001fef2d = t355;
    *(uint8_t*)0x7fff001fef2c = t356;
    *(uint8_t*)0x7fff001fef2b = t357;
    *(uint8_t*)0x7fff001fef2a = t358;
    *(uint8_t*)0x7fff001fef29 = t359;
    *(uint64_t*)0x7fff001fef28 = v6159;

    // 0x141eb4610: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6335;

    // 0x141eb4646: mov qword ptr [rdi + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t360;
    *(uint8_t*)0x7fff001fef3e = t361;
    *(uint8_t*)0x7fff001fef3d = t362;
    *(uint8_t*)0x7fff001fef3c = t363;
    *(uint8_t*)0x7fff001fef3b = t364;
    *(uint8_t*)0x7fff001fef3a = t365;
    *(uint8_t*)0x7fff001fef39 = t366;
    *(uint64_t*)0x7fff001fef38 = v6504;

    // 0x141eb465b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x3;
    *(uint8_t*)0x7fff001fedde = 0xea;
    *(uint8_t*)0x7fff001feddd = 0xef;
    *(uint8_t*)0x7fff001feddc = 0x31;
    *(uint8_t*)0x7fff001feddb = 0x90;
    *(uint8_t*)0x7fff001fedda = 0xba;
    *(uint8_t*)0x7fff001fedd9 = 0xde;
    *(uint64_t*)0x7fff001fedd8 = v6525;

    // 0x141eb468a: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6560;

    // 0x141eb46aa: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6599;

    // 0x141eb46bc: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6624;

    // 0x141eb46f3: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t367;
    *(uint8_t*)0x7fff001fee2e = t368;
    *(uint8_t*)0x7fff001fee2d = t369;
    *(uint8_t*)0x7fff001fee2c = t370;
    *(uint8_t*)0x7fff001fee2b = t371;
    *(uint8_t*)0x7fff001fee2a = t372;
    *(uint8_t*)0x7fff001fee29 = t373;
    *(uint64_t*)0x7fff001fee28 = v6691;

    // 0x141eb47ac: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6896;

    // 0x141eb47c5: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6929;

    // 0x141eb480c: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t374;
    *(uint8_t*)0x7fff001fee2e = t375;
    *(uint8_t*)0x7fff001fee2d = t376;
    *(uint8_t*)0x7fff001fee2c = t377;
    *(uint8_t*)0x7fff001fee2b = t378;
    *(uint8_t*)0x7fff001fee2a = t379;
    *(uint8_t*)0x7fff001fee29 = t380;
    *(uint64_t*)0x7fff001fee28 = v7010;

    // 0x141eb481f: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7041;

    // 0x141eb4854: mov qword ptr [rdi + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7087;

    // 0x141eb4894: mov qword ptr [rdi + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7151;

    // 0x141eb48bc: mov qword ptr [rdi + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = t381;
    *(uint8_t*)0x7fff001fef96 = t382;
    *(uint8_t*)0x7fff001fef95 = t383;
    *(uint8_t*)0x7fff001fef94 = t384;
    *(uint8_t*)0x7fff001fef93 = t385;
    *(uint8_t*)0x7fff001fef92 = t386;
    *(uint8_t*)0x7fff001fef91 = t387;
    *(uint64_t*)0x7fff001fef90 = v7202;

    // 0x141eb48e2: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t388;
    *(uint8_t*)0x7fff001fefb6 = t389;
    *(uint8_t*)0x7fff001fefb5 = t390;
    *(uint8_t*)0x7fff001fefb4 = t391;
    *(uint8_t*)0x7fff001fefb3 = t392;
    *(uint8_t*)0x7fff001fefb2 = t393;
    *(uint8_t*)0x7fff001fefb1 = t394;
    *(uint64_t*)0x7fff001fefb0 = v7245;

    // 0x141eb4916: mov qword ptr [rsi + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7312;

    // 0x141eb49b2: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7483;

    // 0x141eb49ce: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v7512;

    // 0x1403a1abb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x1a;
    *(uint64_t*)0x7fff001fee38 = 0x1403a1ac0;

    // 0x1403a1ac8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x1a;
    *(uint64_t*)0x7fff001feff8 = 0x1403a1acc;

    // 0x1401a496c: push r14
    *(uint8_t*)0x7fff001feff7 = t395;
    *(uint8_t*)0x7fff001feff6 = t396;
    *(uint8_t*)0x7fff001feff5 = t397;
    *(uint8_t*)0x7fff001feff4 = t398;
    *(uint8_t*)0x7fff001feff3 = t399;
    *(uint8_t*)0x7fff001feff2 = t400;
    *(uint8_t*)0x7fff001feff1 = t401;
    *(uint64_t*)0x7fff001feff0 = v7619;

    // 0x1401a496e: push rsi
    *(uint8_t*)0x7fff001fefef = t402;
    *(uint8_t*)0x7fff001fefee = t403;
    *(uint8_t*)0x7fff001fefed = t404;
    *(uint8_t*)0x7fff001fefec = t405;
    *(uint8_t*)0x7fff001fefeb = t406;
    *(uint8_t*)0x7fff001fefea = t407;
    *(uint8_t*)0x7fff001fefe9 = t408;
    *(uint64_t*)0x7fff001fefe8 = v7627;

    // 0x1401a496f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t409;
    *(uint8_t*)0x7fff001fefe6 = t410;
    *(uint8_t*)0x7fff001fefe5 = t411;
    *(uint8_t*)0x7fff001fefe4 = t412;
    *(uint8_t*)0x7fff001fefe3 = t413;
    *(uint8_t*)0x7fff001fefe2 = t414;
    *(uint8_t*)0x7fff001fefe1 = t415;
    *(uint64_t*)0x7fff001fefe0 = v7659;

    // 0x1401a4970: push rbx
    *(uint8_t*)0x7fff001fefdf = t416;
    *(uint8_t*)0x7fff001fefde = t417;
    *(uint8_t*)0x7fff001fefdd = t418;
    *(uint8_t*)0x7fff001fefdc = t419;
    *(uint8_t*)0x7fff001fefdb = t420;
    *(uint8_t*)0x7fff001fefda = t421;
    *(uint8_t*)0x7fff001fefd9 = t422;
    *(uint64_t*)0x7fff001fefd8 = v7657;

    // 0x1401a49c3: test rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401a49ed: imul r8d, r14d, 0xf9cdcad1
    *(bytes<0>*)<sym> = t423;

    // 0x1401a49f4: xor r8d, 0x6fb4020b
    *(bytes<0>*)<sym> = t424;

    // 0x1401a4a17: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1a;
    *(uint8_t*)0x7fff001fefa9 = 0x4a;
    *(uint64_t*)0x7fff001fefa8 = 0x1401a4a1a;

    // 0xb8cacd1f25bc47c9: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t425;
    *(uint8_t*)0x5c79074f4bc6482c = t425;

    // 0xb8cacd1f25bc47cb: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t426;
    *(uint8_t*)0x5c79074f4bc6482c = t426;

    // 0xb8cacd1f25bc47cd: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t427;
    *(uint8_t*)0x5c79074f4bc6482c = t427;

    // 0xb8cacd1f25bc47cf: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t428;
    *(uint8_t*)0x5c79074f4bc6482c = t428;

    // 0xb8cacd1f25bc47d1: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t429;
    *(uint8_t*)0x5c79074f4bc6482c = t429;

    // 0xb8cacd1f25bc47d3: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t430;
    *(uint8_t*)0x5c79074f4bc6482c = t430;

    // 0xb8cacd1f25bc47d5: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t431;
    *(uint8_t*)0x5c79074f4bc6482c = t431;

    // 0xb8cacd1f25bc47d7: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t432;
    *(uint8_t*)0x5c79074f4bc6482c = t432;

    // 0xb8cacd1f25bc47d9: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t433;
    *(uint8_t*)0x5c79074f4bc6482c = t433;

    // 0xb8cacd1f25bc47db: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t434;
    *(uint8_t*)0x5c79074f4bc6482c = t434;

    // 0xb8cacd1f25bc47dd: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t435;
    *(uint8_t*)0x5c79074f4bc6482c = t435;

    // 0xb8cacd1f25bc47df: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t436;
    *(uint8_t*)0x5c79074f4bc6482c = t436;

    // 0xb8cacd1f25bc47e1: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t437;
    *(uint8_t*)0x5c79074f4bc6482c = t437;

    // 0xb8cacd1f25bc47e3: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t438;
    *(uint8_t*)0x5c79074f4bc6482c = t438;

    // 0xb8cacd1f25bc47e5: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t439;
    *(uint8_t*)0x5c79074f4bc6482c = t439;

    // 0xb8cacd1f25bc47e7: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t440;
    *(uint8_t*)0x5c79074f4bc6482c = t440;

    // 0xb8cacd1f25bc47e9: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t441;
    *(uint8_t*)0x5c79074f4bc6482c = t441;

    // 0xb8cacd1f25bc47eb: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t442;
    *(uint8_t*)0x5c79074f4bc6482c = t442;

    // 0xb8cacd1f25bc47ed: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t443;
    *(uint8_t*)0x5c79074f4bc6482c = t443;

    // 0xb8cacd1f25bc47ef: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t444;
    *(uint8_t*)0x5c79074f4bc6482c = t444;

    // 0xb8cacd1f25bc47f1: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t445;
    *(uint8_t*)0x5c79074f4bc6482c = t445;

    // 0xb8cacd1f25bc47f3: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t446;
    *(uint8_t*)0x5c79074f4bc6482c = t446;

    // 0xb8cacd1f25bc47f5: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t447;
    *(uint8_t*)0x5c79074f4bc6482c = t447;

    // 0xb8cacd1f25bc47f7: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t448;
    *(uint8_t*)0x5c79074f4bc6482c = t448;

    // 0xb8cacd1f25bc47f9: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t449;
    *(uint8_t*)0x5c79074f4bc6482c = t449;

    // 0xb8cacd1f25bc47fb: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t450;
    *(uint8_t*)0x5c79074f4bc6482c = t450;

    // 0xb8cacd1f25bc47fd: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t451;
    *(uint8_t*)0x5c79074f4bc6482c = t451;

    // 0xb8cacd1f25bc47ff: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t452;
    *(uint8_t*)0x5c79074f4bc6482c = t452;

    // 0xb8cacd1f25bc4801: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t453;
    *(uint8_t*)0x5c79074f4bc6482c = t453;

    // 0xb8cacd1f25bc4803: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t454;
    *(uint8_t*)0x5c79074f4bc6482c = t454;

    // 0xb8cacd1f25bc4805: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t455;
    *(uint8_t*)0x5c79074f4bc6482c = t455;

    // 0xb8cacd1f25bc4807: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t456;
    *(uint8_t*)0x5c79074f4bc6482c = t456;

    // 0xb8cacd1f25bc4809: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t457;
    *(uint8_t*)0x5c79074f4bc6482c = t457;

    // 0xb8cacd1f25bc480b: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t458;
    *(uint8_t*)0x5c79074f4bc6482c = t458;

    // 0xb8cacd1f25bc480d: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t459;
    *(uint8_t*)0x5c79074f4bc6482c = t459;

    // 0xb8cacd1f25bc480f: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t460;
    *(uint8_t*)0x5c79074f4bc6482c = t460;

    // 0xb8cacd1f25bc4811: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t461;
    *(uint8_t*)0x5c79074f4bc6482c = t461;

    // 0xb8cacd1f25bc4813: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t462;
    *(uint8_t*)0x5c79074f4bc6482c = t462;

    // 0xb8cacd1f25bc4815: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t463;
    *(uint8_t*)0x5c79074f4bc6482c = t463;

    // 0xb8cacd1f25bc4817: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t464;
    *(uint8_t*)0x5c79074f4bc6482c = t464;

    // 0xb8cacd1f25bc4819: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t465;
    *(uint8_t*)0x5c79074f4bc6482c = t465;

    // 0xb8cacd1f25bc481b: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t466;
    *(uint8_t*)0x5c79074f4bc6482c = t466;

    // 0xb8cacd1f25bc481d: add byte ptr [rax], al
    *(uint8_t*)0x5c79074f4bc6482c = t467;
    *(uint8_t*)0x5c79074f4bc6482c = t467;
```
