# Devirtualized pseudocode — chain bdll_1803e09bd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e09bd` |
| seed | `0xb744131a7a5b8668` |
| insns_emulated | `4000` |
| expected_insns | `1346` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x56288e07fc88a679` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1265 |
| raw mem_writes | 6738 |
| stmts after lifting | 2961 |
| constant-only writes before fold | 1638 |
| constant-only writes after fold  | 1638 |
| byte-stores coalesced | 159 |
| stmts killed by DCE | 945 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x178
   rdx = 0x5387c07f65ceb628
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x56288e07fc88a67b
```

## CSE common sub-expressions

```
    t1 = (v3169 + v2050)
    t2 = (v3435 + v3416)
    t3 = (v4056 - v3647)
    t4 = (v4098 - v4081)
    t5 = (v4100 + v4091)
    t6 = (v4118 - v4081)
    t7 = (v4108 - v4128)
    t8 = (v4140 + v4132)
    t9 = (v4128 + v4081)
   t10 = (v4461 * v3688)
   t11 = (v4476 + v3714)
   t12 = (v4490 ^ v4488)
   t13 = (v4492 * v4488)
   t14 = (v4503 >> 0x3c)
   t15 = (v4529 >> 0x20)
   t16 = zext<?>(v4540)
   t17 = (v4533 >> (zext<64>(extract<7:0>(v4505)) & 0x3f))
   t18 = (v4543 ^ v4499)
   t19 = (v4566 * v4488)
   t20 = (v4579 ^ v4577)
   t21 = (v4581 * v4577)
   t22 = (v4592 >> 0x3c)
   t23 = (v4612 >> 0x20)
   t24 = zext<?>(v4623)
   t25 = (v4616 >> (zext<64>(extract<7:0>(v4594)) & 0x3f))
   t26 = (v4626 ^ v4588)
   t27 = (v4633 * v4577)
   t28 = (v4670 - v4644)
   t29 = (v4640 ^ v4573)
   t30 = concat(0x0, ((v4704 == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v4708)
   t32 = (v4720 ^ v4718)
   t33 = (v4722 * v4718)
   t34 = (v4733 >> 0x3c)
   t35 = (v4742 >> 0x20)
   t36 = zext<?>(v4757)
   t37 = (v4750 >> (zext<64>(extract<7:0>(v4735)) & 0x3f))
   t38 = (v4760 ^ v4729)
   t39 = (v4767 * v4718)
   t40 = (v4774 ^ v4573)
   t41 = concat(0x0, ((v4811 == 1) ? 0x1 : 0x0))
   t42 = (v4824 ^ v4822)
   t43 = (v4826 * v4822)
   t44 = (v4837 >> 0x3c)
   t45 = (v4846 >> 0x20)
   t46 = zext<?>(v4857)
   t47 = (v4850 >> (zext<64>(extract<7:0>(v4839)) & 0x3f))
   t48 = (v4860 ^ v4833)
   t49 = (v4867 * v4822)
   t50 = zext<?>(v4878)
   t51 = (v4874 ^ v4687)
   t52 = concat(0x0, ((v4908 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4923)
   t54 = (v4931 * v4672)
   t55 = (v4933 + v4648)
   t56 = (v4662 + v4953)
   t57 = (v5011 - v4953)
   t58 = (v4999 - v4953)
   t59 = (v5081 + v5073)
   t60 = (v5095 + v4672)
   t61 = (v5110 + v5102)
   t62 = (v5112 * v4924)
   t63 = (v5150 - v5124)
   t64 = zext<?>(v5988)
   t65 = zext<?>(v5996)
   t66 = (v4480 ^ v6017)
   t67 = (v6019 * v6017)
   t68 = (v6030 >> 0x3c)
   t69 = (v6039 >> 0x20)
   t70 = zext<?>(v6050)
   t71 = (v6043 >> (zext<64>(extract<7:0>(v6032)) & 0x3f))
   t72 = (v6053 ^ v6026)
   t73 = (v6060 * v6017)
   t74 = (v6067 ^ v4573)
   t75 = (v6097 - v6089)
   t76 = (v6107 + v6099)
   t77 = (v6109 * v6004)
   t78 = (v6117 + v6089)
   t79 = (v6135 ^ v6131)
   t80 = (v6137 * v6131)
   t81 = (v6148 >> 0x3c)
   t82 = (v6176 >> 0x26)
   t83 = zext<?>(v6187)
   t84 = (v6180 >> (zext<64>(extract<7:0>(v6150)) & 0x3f))
   t85 = (v6190 ^ v6144)
   t86 = (v6197 * v6131)
   t87 = (v6210 ^ v6208)
   t88 = (v6212 * v6208)
   t89 = (v6223 >> 0x3c)
   t90 = (v6232 >> 0x26)
   t91 = zext<?>(v6243)
   t92 = (v6236 >> (zext<64>(extract<7:0>(v6225)) & 0x3f))
   t93 = (v6246 ^ v6219)
   t94 = (v6253 * v6208)
   t95 = (v6204 ^ v6260)
   t96 = (v6271 ^ v6264)
   t97 = (v6282 ^ v6280)
   t98 = (v6286 * v6280)
   t99 = (v6297 >> 0x3c)
  t100 = (v6306 >> 0x26)
  t101 = zext<?>(v6317)
  t102 = (v6310 >> (zext<64>(extract<7:0>(v6299)) & 0x3f))
  t103 = (v6320 ^ v6293)
  t104 = (v6327 * v6280)
  t105 = (v6334 ^ v6260)
  t106 = (v6345 ^ v6338)
  t107 = (v6365 - v6129)
  t108 = (v6347 | v6273)
  t109 = concat(extract<63:8>(v6338), ((v6397 == 1) ? 0x1 : 0x0))
  t110 = (v6405 ^ v6401)
  t111 = (v6407 * v6401)
  t112 = (v6418 >> 0x3c)
  t113 = (v6427 >> 0x26)
  t114 = zext<?>(v6438)
  t115 = (v6431 >> (zext<64>(extract<7:0>(v6420)) & 0x3f))
  t116 = (v6441 ^ v6414)
  t117 = (v6448 * v6401)
  t118 = concat(extract<63:8>(v6338), 0x0)
  t119 = (v6455 ^ v6260)
  t120 = concat(0x0, ((v6488 == 1) ? 0x1 : 0x0))
  t121 = (v6500 ^ v6498)
  t122 = (v6502 * v6498)
  t123 = (v6513 >> 0x3c)
  t124 = (v6522 >> 0x26)
  t125 = zext<?>(v6533)
  t126 = (v6526 >> (zext<64>(extract<7:0>(v6515)) & 0x3f))
  t127 = (v6536 ^ v6509)
  t128 = (v6563 * v6498)
  t129 = (v6570 ^ v6260)
  t130 = (v6592 - v6129)
  t131 = (v6636 + v6615)
  t132 = (v6811 - v6803)
  t133 = (v7112 - v6129)
  t134 = (v7162 + v7154)
  t135 = (v6803 + v3634)
  t136 = (v7188 + v7180)
  t137 = (v7230 - v7232)
  t138 = (v7285 - v2792)
  t139 = (v7349 | v7331)
  t140 = (v7287 * v7358)
  t141 = (v7376 + v3253)
  t142 = (v7399 + v7401)
  t143 = (v7403 + v4268)
  t144 = (v7446 * v4288)
  t145 = (v7401 + v7453)
  t146 = (v7453 + v7411)
  t147 = (v7509 - v7525)
  t148 = (v7537 * v7552)
  t149 = (v7559 + v7529)
  t150 = (v7590 + v7592)
  t151 = (v7608 - v7604)
  t152 = (v7616 * v7552)
  t153 = (v7640 + v7604)
  t154 = (v7648 + v7628)
  t155 = (v7664 | v7310)
  t156 = (v7590 + v7684)
  t157 = (v7686 * v7666)
  t158 = (v7688 - v7696)
  t159 = (v7696 + v7632)
  t160 = (v7741 - v7734)
  t161 = (v7751 + v7743)
  t162 = (v7763 * v7358)
  t163 = (v7753 * v7358)
  t164 = (v7783 + v7777)
  t165 = (v7810 - v7477)
  t166 = (v7867 - v7869)
  t167 = (v7902 - v7904)
  t168 = concat(extract<63:8>(v7777), 0x1)
  t169 = zext<?>(v7996)
  t170 = zext<?>(v7999)
  t171 = concat(extract<63:8>(v8000), (((v4908 == 1) ? 0x1 : 0x0) & 0x1))
  t172 = zext<?>(v8009)
  t173 = concat(extract<63:8>(v8010), (((v4704 == 1) ? 0x1 : 0x0) & (((v4908 == 1) ? 0x1 : 0x0) & 0x1)))
  t174 = zext<?>(v8020)
  t175 = zext<?>(v8023)
  t176 = zext<?>(v8038)
  t177 = (v8046 * v8039)
  t178 = (v8039 * v3500)
  t179 = extract<127:64>((zext<?>(v8039) * 0xb180774ec18fe200))
  t180 = (v8057 + v8048)
  t181 = (v8133 - v8052)
  t182 = -((v8059 + zext<?>(v8155)))
  t183 = (v8177 + v8052)
  t184 = (v8059 + zext<?>(v8181))
  t185 = (v8187 + zext<?>(v8197))
  t186 = (v8538 + v8536)
  t187 = (v8951 * v7666)
  t188 = concat(0xed9dcd, (0x75 & extract<7:0>(v9000)))
  t189 = zext<?>(v9009)
  t190 = zext<?>(v9020)
  t191 = zext<?>(v9023)
  t192 = (v9024 - v8942)
  t193 = (v8942 + v8959)
  t194 = (v9031 - v8959)
  t195 = (v9082 - v9080)
  t196 = (v9117 - v9115)
  t197 = (v9127 + v9119)
  t198 = (v9129 * v9137)
  t199 = (v9153 - v9139)
  t200 = (v9169 + v9161)
  t201 = (v9194 - v9139)
  t202 = (v9218 + v9210)
  t203 = (v9145 + v9139)
  t204 = (v9244 + v9236)
  t205 = (v9277 + v6574)
  t206 = (v9457 * v9137)
  t207 = (v9447 - v9465)
  t208 = (v9477 + v9469)
  t209 = (v9499 + v9491)
  t210 = (v9521 + v9465)
  t211 = (v9553 + v7211)
  t212 = (v9555 + v9545)
  t213 = zext<?>(v9647)
  t214 = (v9613 * v9748)
  t215 = (v9754 >> 0x20)
  t216 = (v9763 >> 0x3c)
  t217 = (v9756 >> (zext<64>(extract<7:0>(v9765)) & 0x3f))
  t218 = (v9772 ^ v9750)
  t219 = (v9779 * v9748)
  t220 = (v9786 ^ v9744)
  t221 = (0xb0 + v9746)
  t222 = (v9799 * v9790)
  t223 = (v9805 ^ v9744)
  t224 = (v9807 ^ v9801)
  t225 = (v9821 * v9790)
  t226 = (v9827 - v9823)
  t227 = extract<63:56>(v2059)
  t228 = extract<55:48>(v2059)
  t229 = extract<47:40>(v2059)
  t230 = extract<39:32>(v2059)
  t231 = extract<31:24>(v2059)
  t232 = extract<23:16>(v2059)
  t233 = extract<15:8>(v2059)
  t234 = extract<63:56>(v2050)
  t235 = extract<55:48>(v2050)
  t236 = extract<47:40>(v2050)
  t237 = extract<39:32>(v2050)
  t238 = extract<31:24>(v2050)
  t239 = extract<23:16>(v2050)
  t240 = extract<15:8>(v2050)
  t241 = extract<63:56>(v2056)
  t242 = extract<55:48>(v2056)
  t243 = extract<47:40>(v2056)
  t244 = extract<39:32>(v2056)
  t245 = extract<31:24>(v2056)
  t246 = extract<23:16>(v2056)
  t247 = extract<15:8>(v2056)
  t248 = extract<63:56>(v2048)
  t249 = extract<55:48>(v2048)
  t250 = extract<47:40>(v2048)
  t251 = extract<39:32>(v2048)
  t252 = extract<31:24>(v2048)
  t253 = extract<23:16>(v2048)
  t254 = extract<15:8>(v2048)
  t255 = extract<63:56>(v2049)
  t256 = extract<55:48>(v2049)
  t257 = extract<47:40>(v2049)
  t258 = extract<39:32>(v2049)
  t259 = extract<31:24>(v2049)
  t260 = extract<23:16>(v2049)
  t261 = extract<15:8>(v2049)
  t262 = extract<63:56>(v2055)
  t263 = extract<55:48>(v2055)
  t264 = extract<47:40>(v2055)
  t265 = extract<39:32>(v2055)
  t266 = extract<31:24>(v2055)
  t267 = extract<23:16>(v2055)
  t268 = extract<15:8>(v2055)
  t269 = extract<63:56>(v2054)
  t270 = extract<55:48>(v2054)
  t271 = extract<47:40>(v2054)
  t272 = extract<39:32>(v2054)
  t273 = extract<31:24>(v2054)
  t274 = extract<23:16>(v2054)
  t275 = extract<15:8>(v2054)
  t276 = extract<63:56>(v2051)
  t277 = extract<55:48>(v2051)
  t278 = extract<47:40>(v2051)
  t279 = extract<39:32>(v2051)
  t280 = extract<31:24>(v2051)
  t281 = extract<23:16>(v2051)
  t282 = extract<15:8>(v2051)
  t283 = extract<63:56>(v2247)
  t284 = extract<55:48>(v2247)
  t285 = extract<47:40>(v2247)
  t286 = extract<39:32>(v2247)
  t287 = extract<31:24>(v2247)
  t288 = extract<23:16>(v2247)
  t289 = extract<15:8>(v2247)
  t290 = extract<63:56>(v2058)
  t291 = extract<55:48>(v2058)
  t292 = extract<47:40>(v2058)
  t293 = extract<39:32>(v2058)
  t294 = extract<31:24>(v2058)
  t295 = extract<23:16>(v2058)
  t296 = extract<15:8>(v2058)
  t297 = extract<63:56>(v2053)
  t298 = extract<55:48>(v2053)
  t299 = extract<47:40>(v2053)
  t300 = extract<39:32>(v2053)
  t301 = extract<31:24>(v2053)
  t302 = extract<23:16>(v2053)
  t303 = extract<15:8>(v2053)
  t304 = extract<63:56>(v2057)
  t305 = extract<55:48>(v2057)
  t306 = extract<47:40>(v2057)
  t307 = extract<39:32>(v2057)
  t308 = extract<31:24>(v2057)
  t309 = extract<23:16>(v2057)
  t310 = extract<15:8>(v2057)
  t311 = extract<63:56>(v3375)
  t312 = extract<55:48>(v3375)
  t313 = extract<47:40>(v3375)
  t314 = extract<39:32>(v3375)
  t315 = extract<31:24>(v3375)
  t316 = extract<23:16>(v3375)
  t317 = extract<15:8>(v3375)
  t318 = extract<63:56>(v3437)
  t319 = extract<55:48>(v3437)
  t320 = extract<47:40>(v3437)
  t321 = extract<39:32>(v3437)
  t322 = extract<31:24>(v3437)
  t323 = extract<23:16>(v3437)
  t324 = extract<15:8>(v3437)
  t325 = extract<63:56>(v3662)
  t326 = extract<55:48>(v3662)
  t327 = extract<47:40>(v3662)
  t328 = extract<39:32>(v3662)
  t329 = extract<31:24>(v3662)
  t330 = extract<23:16>(v3662)
  t331 = extract<15:8>(v3662)
  t332 = extract<63:56>(v3675)
  t333 = extract<55:48>(v3675)
  t334 = extract<47:40>(v3675)
  t335 = extract<39:32>(v3675)
  t336 = extract<31:24>(v3675)
  t337 = extract<23:16>(v3675)
  t338 = extract<15:8>(v3675)
  t339 = extract<63:56>(v3688)
  t340 = extract<55:48>(v3688)
  t341 = extract<47:40>(v3688)
  t342 = extract<39:32>(v3688)
  t343 = extract<31:24>(v3688)
  t344 = extract<23:16>(v3688)
  t345 = extract<15:8>(v3688)
  t346 = extract<63:56>(v3701)
  t347 = extract<55:48>(v3701)
  t348 = extract<47:40>(v3701)
  t349 = extract<39:32>(v3701)
  t350 = extract<31:24>(v3701)
  t351 = extract<23:16>(v3701)
  t352 = extract<15:8>(v3701)
  t353 = extract<63:56>(v3714)
  t354 = extract<55:48>(v3714)
  t355 = extract<47:40>(v3714)
  t356 = extract<39:32>(v3714)
  t357 = extract<31:24>(v3714)
  t358 = extract<23:16>(v3714)
  t359 = extract<15:8>(v3714)
  t360 = extract<63:56>(v3740)
  t361 = extract<55:48>(v3740)
  t362 = extract<47:40>(v3740)
  t363 = extract<39:32>(v3740)
  t364 = extract<31:24>(v3740)
  t365 = extract<23:16>(v3740)
  t366 = extract<15:8>(v3740)
  t367 = extract<63:56>(v3753)
  t368 = extract<55:48>(v3753)
  t369 = extract<47:40>(v3753)
  t370 = extract<39:32>(v3753)
  t371 = extract<31:24>(v3753)
  t372 = extract<23:16>(v3753)
  t373 = extract<15:8>(v3753)
  t374 = extract<63:56>(v3766)
  t375 = extract<55:48>(v3766)
  t376 = extract<47:40>(v3766)
  t377 = extract<39:32>(v3766)
  t378 = extract<31:24>(v3766)
  t379 = extract<23:16>(v3766)
  t380 = extract<15:8>(v3766)
  t381 = extract<63:56>(v3647)
  t382 = extract<55:48>(v3647)
  t383 = extract<47:40>(v3647)
  t384 = extract<39:32>(v3647)
  t385 = extract<31:24>(v3647)
  t386 = extract<23:16>(v3647)
  t387 = extract<15:8>(v3647)
  t388 = extract<31:0>(v4505)
  t389 = extract<31:0>(v4594)
  t390 = (v4680 - v4689)
  t391 = extract<31:0>(v4706)
  t392 = ((v4704 == 1) ? 0x1 : 0x0)
  t393 = extract<31:0>(v4735)
  t394 = extract<63:56>(v4573)
  t395 = extract<55:48>(v4573)
  t396 = extract<47:40>(v4573)
  t397 = extract<39:32>(v4573)
  t398 = extract<31:24>(v4573)
  t399 = extract<23:16>(v4573)
  t400 = extract<15:8>(v4573)
  t401 = (v4778 - v4796)
  t402 = ((v4811 == 1) ? 0x1 : 0x0)
  t403 = extract<31:0>(v4813)
  t404 = extract<31:0>(v4839)
  t405 = (extract<31:0>(v4813) & v4708)
  t406 = extract<31:24>(v4878)
  t407 = extract<23:16>(v4878)
  t408 = extract<15:8>(v4878)
  t409 = (v4893 - v4900)
  t410 = ((v4908 == 1) ? 0x1 : 0x0)
  t411 = extract<31:0>(v4912)
  t412 = (v4878 & extract<31:0>(v4912))
  t413 = extract<63:56>(v5054)
  t414 = extract<55:48>(v5054)
  t415 = extract<47:40>(v5054)
  t416 = extract<39:32>(v5054)
  t417 = extract<31:24>(v5054)
  t418 = extract<23:16>(v5054)
  t419 = extract<15:8>(v5054)
  t420 = extract<63:56>(v5120)
  t421 = extract<55:48>(v5120)
  t422 = extract<47:40>(v5120)
  t423 = extract<39:32>(v5120)
  t424 = extract<31:24>(v5120)
  t425 = extract<23:16>(v5120)
  t426 = extract<15:8>(v5120)
  t427 = (0x1 & extract<31:0>(v4912))
  t428 = (v5988 & v4878)
  t429 = extract<63:56>(v5997)
  t430 = extract<55:48>(v5997)
  t431 = extract<47:40>(v5997)
  t432 = extract<39:32>(v5997)
  t433 = extract<31:24>(v5996)
  t434 = extract<23:16>(v5996)
  t435 = extract<15:8>(v5996)
  t436 = extract<31:0>(v6032)
  t437 = extract<63:56>(v6071)
  t438 = extract<55:48>(v6071)
  t439 = extract<47:40>(v6071)
  t440 = extract<39:32>(v6071)
  t441 = extract<31:24>(v6071)
  t442 = extract<23:16>(v6071)
  t443 = extract<15:8>(v6071)
  t444 = extract<31:0>(v6150)
  t445 = extract<31:0>(v6225)
  t446 = extract<31:0>(v6299)
  t447 = extract<31:0>(v6420)
  t448 = (v6466 - v6473)
  t449 = extract<31:0>(v6515)
  t450 = extract<63:56>(v6574)
  t451 = extract<55:48>(v6574)
  t452 = extract<47:40>(v6574)
  t453 = extract<39:32>(v6574)
  t454 = extract<31:24>(v6574)
  t455 = extract<23:16>(v6574)
  t456 = extract<15:8>(v6574)
  t457 = extract<63:56>(v6129)
  t458 = extract<55:48>(v6129)
  t459 = extract<47:40>(v6129)
  t460 = extract<39:32>(v6129)
  t461 = extract<31:24>(v6129)
  t462 = extract<23:16>(v6129)
  t463 = extract<15:8>(v6129)
  t464 = extract<63:56>(v7211)
  t465 = extract<55:48>(v7211)
  t466 = extract<47:40>(v7211)
  t467 = extract<39:32>(v7211)
  t468 = extract<31:24>(v7211)
  t469 = extract<23:16>(v7211)
  t470 = extract<15:8>(v7211)
  t471 = extract<63:56>(v7266)
  t472 = extract<55:48>(v7266)
  t473 = extract<47:40>(v7266)
  t474 = extract<39:32>(v7266)
  t475 = extract<31:24>(v7266)
  t476 = extract<23:16>(v7266)
  t477 = extract<15:8>(v7266)
  t478 = extract<63:56>(v7380)
  t479 = extract<55:48>(v7380)
  t480 = extract<47:40>(v7380)
  t481 = extract<39:32>(v7380)
  t482 = extract<31:24>(v7380)
  t483 = extract<23:16>(v7380)
  t484 = extract<15:8>(v7380)
  t485 = extract<63:56>(v7563)
  t486 = extract<55:48>(v7563)
  t487 = extract<47:40>(v7563)
  t488 = extract<39:32>(v7563)
  t489 = extract<31:24>(v7563)
  t490 = extract<23:16>(v7563)
  t491 = extract<15:8>(v7563)
  t492 = extract<63:56>(v7666)
  t493 = extract<55:48>(v7666)
  t494 = extract<47:40>(v7666)
  t495 = extract<39:32>(v7666)
  t496 = extract<31:24>(v7666)
  t497 = extract<23:16>(v7666)
  t498 = extract<15:8>(v7666)
  t499 = extract<63:56>(v7791)
  t500 = extract<55:48>(v7791)
  t501 = extract<47:40>(v7791)
  t502 = extract<39:32>(v7791)
  t503 = extract<31:24>(v7791)
  t504 = extract<23:16>(v7791)
  t505 = extract<15:8>(v7791)
  t506 = extract<63:56>(v7883)
  t507 = extract<55:48>(v7883)
  t508 = extract<47:40>(v7883)
  t509 = extract<39:32>(v7883)
  t510 = extract<31:24>(v7883)
  t511 = extract<23:16>(v7883)
  t512 = extract<15:8>(v7883)
  t513 = extract<63:56>(v7918)
  t514 = extract<55:48>(v7918)
  t515 = extract<47:40>(v7918)
  t516 = extract<39:32>(v7918)
  t517 = extract<31:24>(v7918)
  t518 = extract<23:16>(v7918)
  t519 = extract<15:8>(v7918)
  t520 = extract<31:0>(v7989)
  t521 = (((v4704 == 1) ? 0x1 : 0x0) & (((v4908 == 1) ? 0x1 : 0x0) & 0x1))
  t522 = zext<?>(v8019)
  t523 = (v8020 & extract<31:0>(v4813))
  t524 = (v8023 | 0x1)
  t525 = extract<63:56>(v8112)
  t526 = extract<55:48>(v8112)
  t527 = extract<47:40>(v8112)
  t528 = extract<39:32>(v8112)
  t529 = extract<31:24>(v8112)
  t530 = extract<23:16>(v8112)
  t531 = extract<15:8>(v8112)
  t532 = extract<63:56>(v8195)
  t533 = extract<55:48>(v8195)
  t534 = extract<47:40>(v8195)
  t535 = extract<39:32>(v8195)
  t536 = extract<31:24>(v8195)
  t537 = extract<23:16>(v8195)
  t538 = extract<15:8>(v8195)
  t539 = extract<63:56>(v8746)
  t540 = extract<55:48>(v8746)
  t541 = extract<47:40>(v8746)
  t542 = extract<39:32>(v8746)
  t543 = extract<31:24>(v8746)
  t544 = extract<23:16>(v8746)
  t545 = extract<15:8>(v8746)
  t546 = extract<63:56>(v8759)
  t547 = extract<55:48>(v8759)
  t548 = extract<47:40>(v8759)
  t549 = extract<39:32>(v8759)
  t550 = extract<31:24>(v8759)
  t551 = extract<23:16>(v8759)
  t552 = extract<15:8>(v8759)
  t553 = extract<63:56>(v8772)
  t554 = extract<55:48>(v8772)
  t555 = extract<47:40>(v8772)
  t556 = extract<39:32>(v8772)
  t557 = extract<31:24>(v8772)
  t558 = extract<23:16>(v8772)
  t559 = extract<15:8>(v8772)
  t560 = extract<63:56>(v8785)
  t561 = extract<55:48>(v8785)
  t562 = extract<47:40>(v8785)
  t563 = extract<39:32>(v8785)
  t564 = extract<31:24>(v8785)
  t565 = extract<23:16>(v8785)
  t566 = extract<15:8>(v8785)
  t567 = extract<63:56>(v7656)
  t568 = extract<55:48>(v7656)
  t569 = extract<47:40>(v7656)
  t570 = extract<39:32>(v7656)
  t571 = extract<31:24>(v7656)
  t572 = extract<23:16>(v7656)
  t573 = extract<15:8>(v7656)
  t574 = extract<63:56>(v8809)
  t575 = extract<55:48>(v8809)
  t576 = extract<47:40>(v8809)
  t577 = extract<39:32>(v8809)
  t578 = extract<31:24>(v8809)
  t579 = extract<23:16>(v8809)
  t580 = extract<15:8>(v8809)
  t581 = extract<63:56>(v7722)
  t582 = extract<55:48>(v7722)
  t583 = extract<47:40>(v7722)
  t584 = extract<39:32>(v7722)
  t585 = extract<31:24>(v7722)
  t586 = extract<23:16>(v7722)
  t587 = extract<15:8>(v7722)
  t588 = extract<63:56>(v8833)
  t589 = extract<55:48>(v8833)
  t590 = extract<47:40>(v8833)
  t591 = extract<39:32>(v8833)
  t592 = extract<31:24>(v8833)
  t593 = extract<23:16>(v8833)
  t594 = extract<15:8>(v8833)
  t595 = extract<63:56>(v7824)
  t596 = extract<55:48>(v7824)
  t597 = extract<47:40>(v7824)
  t598 = extract<39:32>(v7824)
  t599 = extract<31:24>(v7824)
  t600 = extract<23:16>(v7824)
  t601 = extract<15:8>(v7824)
  t602 = extract<63:56>(v8870)
  t603 = extract<55:48>(v8870)
  t604 = extract<47:40>(v8870)
  t605 = extract<39:32>(v8870)
  t606 = extract<31:24>(v8870)
  t607 = extract<23:16>(v8870)
  t608 = extract<15:8>(v8870)
  t609 = extract<63:56>(v8883)
  t610 = extract<55:48>(v8883)
  t611 = extract<47:40>(v8883)
  t612 = extract<39:32>(v8883)
  t613 = extract<31:24>(v8883)
  t614 = extract<23:16>(v8883)
  t615 = extract<15:8>(v8883)
  t616 = extract<63:56>(v8896)
  t617 = extract<55:48>(v8896)
  t618 = extract<47:40>(v8896)
  t619 = extract<39:32>(v8896)
  t620 = extract<31:24>(v8896)
  t621 = extract<23:16>(v8896)
  t622 = extract<15:8>(v8896)
  t623 = extract<63:56>(v8214)
  t624 = extract<55:48>(v8214)
  t625 = extract<47:40>(v8214)
  t626 = extract<39:32>(v8214)
  t627 = extract<31:24>(v8214)
  t628 = extract<23:16>(v8214)
  t629 = extract<15:8>(v8214)
  t630 = (extract<31:0>(v9000) & 0xffffff00)
  t631 = (0x75 & extract<7:0>(v9000))
  t632 = zext<?>(v9019)
  t633 = (v9020 | v9009)
  t634 = extract<63:56>(v9061)
  t635 = extract<55:48>(v9061)
  t636 = extract<47:40>(v9061)
  t637 = extract<39:32>(v9061)
  t638 = extract<31:24>(v9061)
  t639 = extract<23:16>(v9061)
  t640 = extract<15:8>(v9061)
  t641 = extract<63:56>(v9096)
  t642 = extract<55:48>(v9096)
  t643 = extract<47:40>(v9096)
  t644 = extract<39:32>(v9096)
  t645 = extract<31:24>(v9096)
  t646 = extract<23:16>(v9096)
  t647 = extract<15:8>(v9096)
  t648 = extract<63:56>(v9258)
  t649 = extract<55:48>(v9258)
  t650 = extract<47:40>(v9258)
  t651 = extract<39:32>(v9258)
  t652 = extract<31:24>(v9258)
  t653 = extract<23:16>(v9258)
  t654 = extract<15:8>(v9258)
  t655 = concat(v8910, v8911, v8912, v8913, v8914, v8915, v8916, v8917, v8899, v8900, v8901, v8902, v8903, v8904, v8905, v8906)
  t656 = extract<63:56>(v9619)
  t657 = extract<55:48>(v9619)
  t658 = extract<47:40>(v9619)
  t659 = extract<39:32>(v9619)
  t660 = extract<31:24>(v9619)
  t661 = extract<23:16>(v9619)
  t662 = extract<15:8>(v9619)
  t663 = extract<63:56>(v9623)
  t664 = extract<55:48>(v9623)
  t665 = extract<47:40>(v9623)
  t666 = extract<39:32>(v9623)
  t667 = extract<31:24>(v9623)
  t668 = extract<23:16>(v9623)
  t669 = extract<15:8>(v9623)
  t670 = extract<63:56>(v9639)
  t671 = extract<55:48>(v9639)
  t672 = extract<47:40>(v9639)
  t673 = extract<39:32>(v9639)
  t674 = extract<31:24>(v9639)
  t675 = extract<23:16>(v9639)
  t676 = extract<15:8>(v9639)
  t677 = extract<63:56>(v9597)
  t678 = extract<55:48>(v9597)
  t679 = extract<47:40>(v9597)
  t680 = extract<39:32>(v9597)
  t681 = extract<31:24>(v9597)
  t682 = extract<23:16>(v9597)
  t683 = extract<15:8>(v9597)
  t684 = extract<63:56>(v9631)
  t685 = extract<55:48>(v9631)
  t686 = extract<47:40>(v9631)
  t687 = extract<39:32>(v9631)
  t688 = extract<31:24>(v9631)
  t689 = extract<23:16>(v9631)
  t690 = extract<15:8>(v9631)
  t691 = extract<7:0>(v9823)
  t692 = (0x2 * extract<7:0>(v9823))
  t693 = (0x3 * extract<7:0>(v9823))
  t694 = (0x4 * extract<7:0>(v9823))
  t695 = (0x5 * extract<7:0>(v9823))
  t696 = (0x6 * extract<7:0>(v9823))
  t697 = (0x7 * extract<7:0>(v9823))
  t698 = (0x8 * extract<7:0>(v9823))
  t699 = (0x9 * extract<7:0>(v9823))
  t700 = (0xa * extract<7:0>(v9823))
  t701 = (0xb * extract<7:0>(v9823))
  t702 = (0xc * extract<7:0>(v9823))
  t703 = (0xd * extract<7:0>(v9823))
  t704 = (0xe * extract<7:0>(v9823))
  t705 = (0xf * extract<7:0>(v9823))
  t706 = (0x10 * extract<7:0>(v9823))
  t707 = (0x11 * extract<7:0>(v9823))
  t708 = (0x12 * extract<7:0>(v9823))
  t709 = (0x13 * extract<7:0>(v9823))
  t710 = (0x14 * extract<7:0>(v9823))
  t711 = (0x15 * extract<7:0>(v9823))
  t712 = (0x16 * extract<7:0>(v9823))
  t713 = (0x17 * extract<7:0>(v9823))
  t714 = (0x18 * extract<7:0>(v9823))
  t715 = (0x19 * extract<7:0>(v9823))
  t716 = (0x1a * extract<7:0>(v9823))
  t717 = (0x1b * extract<7:0>(v9823))
  t718 = (0x1c * extract<7:0>(v9823))
  t719 = (0x1d * extract<7:0>(v9823))
  t720 = (0x1e * extract<7:0>(v9823))
  t721 = (0x1f * extract<7:0>(v9823))
  t722 = (0x20 * extract<7:0>(v9823))
  t723 = (0x21 * extract<7:0>(v9823))
  t724 = (0x22 * extract<7:0>(v9823))
  t725 = (0x23 * extract<7:0>(v9823))
  t726 = (0x24 * extract<7:0>(v9823))
  t727 = (0x25 * extract<7:0>(v9823))
  t728 = (0x26 * extract<7:0>(v9823))
  t729 = (0x27 * extract<7:0>(v9823))
  t730 = (0x28 * extract<7:0>(v9823))
  t731 = (0x29 * extract<7:0>(v9823))
  t732 = (0x2a * extract<7:0>(v9823))
  t733 = (0x2b * extract<7:0>(v9823))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18013e31d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a47b61: mov rbp, rsp
    rbp = v2770;

    // 0x180a47b6b: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x180a47b77: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x180a47b7f: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180a47ba5: mov r10, r13
    r10 = v2805;

    // 0x180a47ba8: xor r10, rdi
    r10 = v2820;

    // 0x180a47baf: mov rdx, r10
    rdx = v2831;

    // 0x180a47bc7: mov r9, r10
    r9 = v2831;

    // 0x180a47be9: mov r11, r13
    r11 = v2805;

    // 0x180a47bec: xor r11, r10
    r11 = v2900;

    // 0x180a47bf3: mov rdx, r11
    rdx = v2911;

    // 0x180a47bfa: mov rax, r11
    rax = v2911;

    // 0x180a47c12: mov rdi, rax
    rdi = v2951;

    // 0x180a47c2c: mov r11, r13
    r11 = v2805;

    // 0x180a47c36: xor r11, r9
    r11 = v2973;

    // 0x180a47c3d: mov rdx, r11
    rdx = v2995;

    // 0x180a47c44: mov rbx, r11
    rbx = v2995;

    // 0x180a47c90: xor r13, r9
    r13 = v3099;

    // 0x180a47c97: mov rdx, r13
    rdx = v3108;

    // 0x180a47c9e: mov r11, r13
    r11 = v3108;

    // 0x180a47cc3: mov rdi, rax
    rdi = v3044;

    // 0x180a47cd8: mov rbx, rax
    rbx = v3177;

    // 0x180a47d00: mov r14, r15
    r14 = v2807;

    // 0x180a47d10: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2792;

    // 0x180a47d2f: sub rdx, rcx
    rdx = v3282;

    // 0x180a47d32: imul rdx, rax
    rdx = v3284;

    // 0x180a47d36: mov r15, rax
    r15 = v3239;

    // 0x180a47d3d: add rcx, r9
    rcx = v3253;

    // 0x180a47d5c: mov r11, r10
    r11 = v3335;

    // 0x180a47d71: add rdi, qword ptr [r12 + 0x38]
    rdi = t1;

    // 0x180a47da5: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x180a47dad: add rdi, r10
    rdi = t2;

    // 0x180a47de7: add r13, r10
    r13 = v3458;

    // 0x180a47df9: adc r10, r9
    r10 = v3479;

    // 0x180a47e2b: sub r10, rsi
    r10 = v3567;

    // 0x180a47e2e: mov r13, qword ptr [rbp - 0x18]
    r13 = v2792;

    // 0x180a47e35: add r9, rsi
    r9 = v3600;

    // 0x180a47e38: imul r10, r15
    r10 = v3590;

    // 0x180a47e4d: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x180a47e58: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x180a47e5d: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x180a47e69: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180a47e72: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180a47e81: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180a47e90: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180a47e9f: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180a47ebd: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180a47ecc: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180a47edb: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x180a47f11: mov rax, r14
    rax = v3237;

    // 0x180a47f1b: mov rsi, r13
    rsi = v3598;

    // 0x180a4800b: sub r11, r15
    r11 = t3;

    // 0x180a48012: add r11, r15
    r11 = v3647;

    // 0x180a48022: mov r14, r13
    r14 = v3598;

    // 0x180a48025: sub r14, r11
    r14 = t4;

    // 0x180a48028: add r14, rbx
    r14 = t5;

    // 0x180a48032: mov rbx, r13
    rbx = v4116;

    // 0x180a48035: sub rbx, r11
    rbx = t6;

    // 0x180a48038: imul rbx, qword ptr [rbp - 0x60]
    rbx = v4120;

    // 0x180a4803d: sub r14, rbx
    r14 = t7;

    // 0x180a4804a: add r15, r14
    r15 = t8;

    // 0x180a4804d: add rbx, r11
    rbx = t9;

    // 0x180a480f4: mov rdx, rsi
    rdx = v4264;

    // 0x180a480f7: mov r9, rsi
    r9 = v4264;

    // 0x180a48146: imul r10, qword ptr [rbp - 0xd0]
    r10 = t10;

    // 0x180a4814e: add r10, qword ptr [rbp - 0x108]
    r10 = t11;

    // 0x180a4815f: mov r14, r10
    r14 = v4480;

    // 0x180a48162: xor r14, rbx
    r14 = t12;

    // 0x180a48165: imul r14, rbx
    r14 = t13;

    // 0x180a48169: mov rsi, r14
    rsi = v4499;

    // 0x180a4816c: shr rsi, 0x3c
    rsi = t14;

    // 0x180a4817b: mov rdx, r14
    rdx = v4499;

    // 0x180a48181: shr rdx, cl
    rdx = t15;

    // 0x180a48184: mov ecx, esi
    rcx = t16;

    // 0x180a48186: shr rdx, cl
    rdx = t17;

    // 0x180a48199: xor rdx, r14
    rdx = t18;

    // 0x180a4819c: imul rdx, rbx
    rdx = t19;

    // 0x180a481aa: mov rbx, r10
    rbx = v4480;

    // 0x180a481ad: xor rbx, r9
    rbx = t20;

    // 0x180a481b0: imul rbx, r9
    rbx = t21;

    // 0x180a481b4: mov rsi, rbx
    rsi = v4588;

    // 0x180a481b7: shr rsi, 0x3c
    rsi = t22;

    // 0x180a481c2: mov r12, rbx
    r12 = v4588;

    // 0x180a481c8: shr r12, cl
    r12 = t23;

    // 0x180a481cb: mov ecx, esi
    rcx = t24;

    // 0x180a481cd: shr r12, cl
    r12 = t25;

    // 0x180a481d0: xor r12, rbx
    r12 = t26;

    // 0x180a481d3: imul r12, r9
    r12 = t27;

    // 0x180a481de: mov r14, rax
    r14 = v4644;

    // 0x180a481e4: mov r15, r14
    r15 = v4648;

    // 0x180a481ec: add r8, r15
    r8 = v4559;

    // 0x180a481ef: mov r9, qword ptr [rbp - 0x110]
    r9 = v3753;

    // 0x180a481f6: sub r9, rax
    r9 = t28;

    // 0x180a481f9: xor r12, rdx
    r12 = t29;

    // 0x180a481fc: mov rax, rdx
    rax = v4573;

    // 0x180a4820e: sete sil
    rsi = t30;

    // 0x180a48212: mov edi, esi
    rdi = t31;

    // 0x180a48224: mov r12, r10
    r12 = v4480;

    // 0x180a48227: xor r12, rbx
    r12 = t32;

    // 0x180a4822a: imul r12, rbx
    r12 = t33;

    // 0x180a4822e: mov rsi, r12
    rsi = v4729;

    // 0x180a48231: shr rsi, 0x3c
    rsi = t34;

    // 0x180a48235: mov r13, r12
    r13 = v4729;

    // 0x180a4823f: shr r13, cl
    r13 = t35;

    // 0x180a48242: mov ecx, esi
    rcx = t36;

    // 0x180a48244: shr r13, cl
    r13 = t37;

    // 0x180a48247: xor r13, r12
    r13 = t38;

    // 0x180a4824a: imul r13, rbx
    r13 = t39;

    // 0x180a4824e: xor r13, rdx
    r13 = t40;

    // 0x180a48264: sete bl
    rbx = t41;

    // 0x180a48277: mov r12, r10
    r12 = v4480;

    // 0x180a4827a: xor r12, rdx
    r12 = t42;

    // 0x180a4827d: imul r12, rdx
    r12 = t43;

    // 0x180a48281: mov rsi, r12
    rsi = v4833;

    // 0x180a48284: shr rsi, 0x3c
    rsi = t44;

    // 0x180a48288: mov r13, r12
    r13 = v4833;

    // 0x180a4828e: shr r13, cl
    r13 = t45;

    // 0x180a48291: mov ecx, esi
    rcx = t46;

    // 0x180a48293: shr r13, cl
    r13 = t47;

    // 0x180a48296: xor r13, r12
    r13 = t48;

    // 0x180a48299: imul r13, rdx
    r13 = t49;

    // 0x180a4829d: and ebx, edi
    rbx = t50;

    // 0x180a482a2: xor r13, rax
    r13 = t51;

    // 0x180a482b7: sete al
    rax = t52;

    // 0x180a482bd: mov ecx, ebx
    rcx = t50;

    // 0x180a482bf: and ecx, eax
    rcx = t53;

    // 0x180a482c1: mov rsi, rcx
    rsi = v4924;

    // 0x180a482c4: imul rsi, r9
    rsi = t54;

    // 0x180a482c8: add rsi, r14
    rsi = t55;

    // 0x180a482cb: sub rsi, r15
    rsi = v4937;

    // 0x180a482ce: imul rsi, qword ptr [rbp - 0x60]
    rsi = v4945;

    // 0x180a482df: mov rax, qword ptr [rbp - 0x20]
    rax = v3837;

    // 0x180a482ea: mov r11, rdi
    r11 = v4976;

    // 0x180a482fa: mov r15, qword ptr [rbp - 0x18]
    r15 = v2792;

    // 0x180a4830b: mov r14, rdx
    r14 = v5007;

    // 0x180a48311: lea rdi, [r8 + rsi]
    rdi = t56;

    // 0x180a48315: sub r14, rsi
    r14 = t57;

    // 0x180a48318: sub r15, rsi
    r15 = t58;

    // 0x180a4831b: mov r8, r11
    r8 = v4978;

    // 0x180a48329: add rdi, r14
    rdi = v5019;

    // 0x180a48330: sub r15, r14
    r15 = v5029;

    // 0x180a4833d: add rsi, r15
    rsi = t59;

    // 0x180a48340: mov r11, rsi
    r11 = v5083;

    // 0x180a48350: add rsi, r9
    rsi = t60;

    // 0x180a4835d: add rax, rsi
    rax = t61;

    // 0x180a48360: imul rax, rcx
    rax = t62;

    // 0x180a48364: mov rsi, rax
    rsi = v5120;

    // 0x180a4836e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3207;

    // 0x180a48372: or rcx, r8
    rcx = v5037;

    // 0x180a48375: mov rax, rdx
    rax = v5007;

    // 0x180a48382: sub rax, rsi
    rax = t63;

    // 0x180a4839a: mov r8, qword ptr [rbp - 0x88]
    r8 = v2805;

    // 0x180a483a1: mov r14, r8
    r14 = v5183;

    // 0x180a483a4: xor r14, r9
    r14 = v5181;

    // 0x180a483ab: mov rsi, r14
    rsi = v5194;

    // 0x180a483b2: mov rax, r14
    rax = v5194;

    // 0x180a483d3: mov r15, r8
    r15 = v5183;

    // 0x180a483d6: xor r15, r14
    r15 = v5240;

    // 0x180a483dd: mov rsi, r15
    rsi = v5251;

    // 0x180a483e4: mov r9, r15
    r9 = v5251;

    // 0x180a48408: mov r13, r8
    r13 = v5183;

    // 0x180a4840b: xor r13, r12
    r13 = v5304;

    // 0x180a48412: mov rsi, r13
    rsi = v5315;

    // 0x180a48419: mov rdi, r13
    rdi = v5315;

    // 0x180a48441: mov r15, r8
    r15 = v5183;

    // 0x180a48444: xor r15, r14
    r15 = v5377;

    // 0x180a4844b: mov rsi, r15
    rsi = v5388;

    // 0x180a48452: mov r12, r15
    r12 = v5388;

    // 0x180a484b0: mov r12, r8
    r12 = v5183;

    // 0x180a484b3: xor r12, r15
    r12 = v5498;

    // 0x180a484ba: mov rsi, r12
    rsi = v5509;

    // 0x180a484c1: mov r13, r12
    r13 = v5509;

    // 0x180a484ea: mov r12, rcx
    r12 = v5577;

    // 0x180a484f7: mov rdi, r8
    rdi = v5183;

    // 0x180a484fa: mov r15, r8
    r15 = v5183;

    // 0x180a484fd: xor r15, r9
    r15 = v5581;

    // 0x180a48504: mov rax, r15
    rax = v5594;

    // 0x180a4850b: mov rsi, r15
    rsi = v5594;

    // 0x180a4851a: shr rsi, cl
    rsi = v5613;

    // 0x180a48520: mov rdx, r12
    rdx = v5629;

    // 0x180a48534: mov r12, r8
    r12 = v5183;

    // 0x180a48537: xor r12, r14
    r12 = v5649;

    // 0x180a4853e: mov rax, r12
    rax = v5660;

    // 0x180a48545: mov r13, r12
    r13 = v5660;

    // 0x180a48561: mov rax, qword ptr [rbp - 0x70]
    rax = v3188;

    // 0x180a48565: or rax, rdx
    rax = v5636;

    // 0x180a48577: mov rax, qword ptr [rbp - 0x20]
    rax = v3837;

    // 0x180a4857b: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3239;

    // 0x180a48592: sub r9, rbx
    r9 = v5772;

    // 0x180a48595: imul r9, rax
    r9 = v5774;

    // 0x180a485bb: mov r15, rdi
    r15 = v5583;

    // 0x180a485be: xor r15, r14
    r15 = v5809;

    // 0x180a485c5: mov rax, r15
    rax = v5820;

    // 0x180a485cc: mov r12, r15
    r12 = v5820;

    // 0x180a48603: xor rdi, r14
    rdi = v5887;

    // 0x180a4860a: mov rax, rdi
    rax = v5896;

    // 0x180a48611: mov r12, rdi
    r12 = v5896;

    // 0x180a48649: and eax, dword ptr [rbp - 0x34]
    rax = t64;

    // 0x180a4864c: and eax, dword ptr [rbp - 0x28]
    rax = t65;

    // 0x180a4864f: mov rdx, rax
    rdx = v5997;

    // 0x180a48660: xor r10, rsi
    r10 = t66;

    // 0x180a48663: imul r10, rsi
    r10 = t67;

    // 0x180a48667: mov rax, r10
    rax = v6026;

    // 0x180a4866a: shr rax, 0x3c
    rax = t68;

    // 0x180a4866e: mov rbx, r10
    rbx = v6026;

    // 0x180a48674: shr rbx, cl
    rbx = t69;

    // 0x180a48677: mov ecx, eax
    rcx = t70;

    // 0x180a48679: shr rbx, cl
    rbx = t71;

    // 0x180a4867c: xor rbx, r10
    rbx = t72;

    // 0x180a4867f: imul rbx, rsi
    rbx = t73;

    // 0x180a48683: xor rbx, qword ptr [rbp - 0x48]
    rbx = t74;

    // 0x180a4868b: add r9, qword ptr [rbp - 0x10]
    r9 = v5782;

    // 0x180a4868f: mov rax, rbx
    rax = v6071;

    // 0x180a48692: sub rax, r9
    rax = t75;

    // 0x180a4869f: add rcx, rax
    rcx = t76;

    // 0x180a486a2: imul rcx, rdx
    rcx = t77;

    // 0x180a486a6: add rcx, r9
    rcx = t78;

    // 0x180a486a9: mov r12, rcx
    r12 = v6121;

    // 0x180a486b6: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3662;

    // 0x180a486ba: mov r10, rbx
    r10 = v6133;

    // 0x180a486bd: xor r10, rdi
    r10 = t79;

    // 0x180a486c0: imul r10, rdi
    r10 = t80;

    // 0x180a486c4: mov rdx, r10
    rdx = v6144;

    // 0x180a486c7: shr rdx, 0x3c
    rdx = t81;

    // 0x180a486cb: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3837;

    // 0x180a486d5: mov r9, r10
    r9 = v6144;

    // 0x180a486da: shr r9, cl
    r9 = t82;

    // 0x180a486dd: mov ecx, edx
    rcx = t83;

    // 0x180a486df: shr r9, cl
    r9 = t84;

    // 0x180a486e2: xor r9, r10
    r9 = t85;

    // 0x180a486e5: imul r9, rdi
    r9 = t86;

    // 0x180a486f3: mov r11, rbx
    r11 = v6133;

    // 0x180a486f6: xor r11, r10
    r11 = t87;

    // 0x180a486f9: imul r11, r10
    r11 = t88;

    // 0x180a486fd: mov rdx, r11
    rdx = v6219;

    // 0x180a48700: shr rdx, 0x3c
    rdx = t89;

    // 0x180a48704: mov rdi, r11
    rdi = v6219;

    // 0x180a48709: shr rdi, cl
    rdi = t90;

    // 0x180a4870c: mov ecx, edx
    rcx = t91;

    // 0x180a4870e: shr rdi, cl
    rdi = t92;

    // 0x180a48711: xor rdi, r11
    rdi = t93;

    // 0x180a48714: imul rdi, r10
    rdi = t94;

    // 0x180a48718: xor r9, rdi
    r9 = t95;

    // 0x180a48725: xor r11, r9
    r11 = t96;

    // 0x180a48732: mov r10, rbx
    r10 = v6133;

    // 0x180a48735: mov r8, rbx
    r8 = v6133;

    // 0x180a48738: xor r10, r9
    r10 = t97;

    // 0x180a4873b: imul r10, r9
    r10 = t98;

    // 0x180a4873f: mov rdx, r10
    rdx = v6293;

    // 0x180a48742: shr rdx, 0x3c
    rdx = t99;

    // 0x180a48746: mov rbx, r10
    rbx = v6293;

    // 0x180a4874b: shr rbx, cl
    rbx = t100;

    // 0x180a4874e: mov ecx, edx
    rcx = t101;

    // 0x180a48750: shr rbx, cl
    rbx = t102;

    // 0x180a48753: xor rbx, r10
    rbx = t103;

    // 0x180a48756: imul rbx, r9
    rbx = t104;

    // 0x180a4875a: xor rbx, rdi
    rbx = t105;

    // 0x180a48767: xor rcx, rbx
    rcx = t106;

    // 0x180a4876c: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4978;

    // 0x180a48780: sub r15, r12
    r15 = t107;

    // 0x180a4878e: or rcx, r11
    rcx = t108;

    // 0x180a48791: sete bl
    rbx = t109;

    // 0x180a4879e: mov r10, r8
    r10 = v6284;

    // 0x180a487a1: mov r11, r8
    r11 = v6284;

    // 0x180a487a4: xor r11, r9
    r11 = t110;

    // 0x180a487a7: imul r11, r9
    r11 = t111;

    // 0x180a487ab: mov rdx, r11
    rdx = v6414;

    // 0x180a487ae: shr rdx, 0x3c
    rdx = t112;

    // 0x180a487b2: mov r14, r11
    r14 = v6414;

    // 0x180a487b7: shr r14, cl
    r14 = t113;

    // 0x180a487ba: mov ecx, edx
    rcx = t114;

    // 0x180a487bc: shr r14, cl
    r14 = t115;

    // 0x180a487bf: xor r14, r11
    r14 = t116;

    // 0x180a487c2: imul r14, r9
    r14 = t117;

    // 0x180a487c6: and bl, sil
    rbx = t118;

    // 0x180a487c9: xor r14, rdi
    r14 = t119;

    // 0x180a487dc: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5054;

    // 0x180a487e0: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5457;

    // 0x180a487e8: sete r13b
    r13 = t120;

    // 0x180a487f6: mov r9, r10
    r9 = v6403;

    // 0x180a487f9: xor r9, r8
    r9 = t121;

    // 0x180a487fc: imul r9, r8
    r9 = t122;

    // 0x180a48800: mov rdx, r9
    rdx = v6509;

    // 0x180a48803: shr rdx, 0x3c
    rdx = t123;

    // 0x180a48807: mov r11, r9
    r11 = v6509;

    // 0x180a4880c: shr r11, cl
    r11 = t124;

    // 0x180a4880f: mov ecx, edx
    rcx = t125;

    // 0x180a48811: shr r11, cl
    r11 = t126;

    // 0x180a4881e: xor r11, r9
    r11 = t127;

    // 0x180a48821: imul r11, r8
    r11 = t128;

    // 0x180a48825: xor r11, rdi
    r11 = t129;

    // 0x180a4882f: mov rax, r11
    rax = v6574;

    // 0x180a48832: mov r8, r12
    r8 = v6129;

    // 0x180a48839: sub rax, r12
    rax = t130;

    // 0x180a4883c: sub rax, r15
    rax = v6607;

    // 0x180a4883f: mov rdi, r15
    rdi = v6388;

    // 0x180a48850: add r15, rax
    r15 = t131;

    // 0x180a4885d: mov r9, rsi
    r9 = v6494;

    // 0x180a48860: xor r9, r12
    r9 = v6646;

    // 0x180a48867: mov rdx, r9
    rdx = v6657;

    // 0x180a4886e: mov r10, qword ptr [rbp - 0x20]
    r10 = v3837;

    // 0x180a48879: mov rbx, r9
    rbx = v6657;

    // 0x180a48886: xor rbx, r9
    rbx = v6657;

    // 0x180a48893: mov r14, rsi
    r14 = v6494;

    // 0x180a48896: xor r14, r11
    r14 = v6716;

    // 0x180a4889d: mov rdx, r14
    rdx = v6727;

    // 0x180a488a4: mov r9, r14
    r9 = v6727;

    // 0x180a488b5: xor r9, r14
    r9 = v6727;

    // 0x180a488c7: mov r12, qword ptr [rbp - 0x90]
    r12 = v3847;

    // 0x180a488d5: add r14, r8
    r14 = v6594;

    // 0x180a488e2: sub r11, r14
    r11 = t132;

    // 0x180a48915: mov rbx, rsi
    rbx = v6494;

    // 0x180a48918: xor rbx, rdi
    rbx = v6864;

    // 0x180a4891f: mov rdx, rbx
    rdx = v6875;

    // 0x180a48926: mov r13, rbx
    r13 = v6875;

    // 0x180a48933: xor r13, rbx
    r13 = v6875;

    // 0x180a4895c: mov r13, rsi
    r13 = v6494;

    // 0x180a48963: xor r13, r8
    r13 = v6942;

    // 0x180a4896a: mov rdx, r13
    rdx = v6964;

    // 0x180a48971: mov rbx, r13
    rbx = v6964;

    // 0x180a4897e: xor rbx, r13
    rbx = v6964;

    // 0x180a489b6: xor rsi, r8
    rsi = v7059;

    // 0x180a489bd: mov rdx, rsi
    rdx = v7068;

    // 0x180a489c4: mov rdi, rsi
    rdi = v7068;

    // 0x180a489d1: xor rdi, rsi
    rdi = v7068;

    // 0x180a489e2: sub rdi, qword ptr [rbp - 0x78]
    rdi = t133;

    // 0x180a489e6: sub rdi, qword ptr [rbp - 0x28]
    rdi = v7130;

    // 0x180a489ea: sub rdi, qword ptr [rbp - 0x30]
    rdi = v7138;

    // 0x180a489ee: sub rdi, r11
    rdi = v7146;

    // 0x180a489fb: add rcx, rdi
    rcx = t134;

    // 0x180a489fe: add r14, qword ptr [rbp - 0x118]
    r14 = t135;

    // 0x180a48a05: add r14, r11
    r14 = v7172;

    // 0x180a48a12: add rax, r14
    rax = t136;

    // 0x180a48a20: add rax, rcx
    rax = v7190;

    // 0x180a48a27: mov rax, qword ptr [rbp - 0x98]
    rax = v4196;

    // 0x180a48a2e: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3647;

    // 0x180a48a35: sub rax, rcx
    rax = t137;

    // 0x180a48a38: mov rdx, r13
    rdx = v7200;

    // 0x180a48a3b: or rdx, r15
    rdx = v6821;

    // 0x180a48a46: add rax, rcx
    rax = v7232;

    // 0x180a48a50: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3375;

    // 0x180a48a57: sub rcx, qword ptr [rbp - 0x18]
    rcx = t138;

    // 0x180a48a5b: mov r11, qword ptr [rbp - 0x48]
    r11 = v6375;

    // 0x180a48a5f: mov rdi, r11
    rdi = v7295;

    // 0x180a48a62: mov r14, qword ptr [rbp - 0xf0]
    r14 = v5754;

    // 0x180a48a69: or rdi, r14
    rdi = v7299;

    // 0x180a48a6c: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5997;

    // 0x180a48a70: or rdx, qword ptr [rbp - 0x10]
    rdx = v7308;

    // 0x180a48a74: or r15, rdx
    r15 = v7310;

    // 0x180a48a77: or rdi, qword ptr [rbp - 0x100]
    rdi = v7301;

    // 0x180a48a7e: or rdi, qword ptr [rbp - 0x70]
    rdi = v7324;

    // 0x180a48a86: mov rax, r15
    rax = v7317;

    // 0x180a48a89: or rax, rdi
    rax = t139;

    // 0x180a48a8c: or rax, r13
    rax = v7351;

    // 0x180a48a93: imul rcx, rax
    rcx = t140;

    // 0x180a48a97: add rcx, qword ptr [rbp - 0x1a0]
    rcx = t141;

    // 0x180a48aaf: mov r12, qword ptr [rbp - 0x108]
    r12 = v3714;

    // 0x180a48ab6: add rsi, r12
    rsi = t142;

    // 0x180a48ab9: add rsi, qword ptr [rbp - 0x160]
    rsi = t143;

    // 0x180a48ac0: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3837;

    // 0x180a48acc: or rdi, qword ptr [rbp - 0x58]
    rdi = v3207;

    // 0x180a48ad0: or rdi, r11
    rdi = v7295;

    // 0x180a48ad3: or rdi, rdx
    rdi = v7310;

    // 0x180a48ad6: imul rdi, qword ptr [rbp - 0x170]
    rdi = t144;

    // 0x180a48ade: mov r10, qword ptr [rbp - 0x88]
    r10 = v2805;

    // 0x180a48ae5: mov r9, qword ptr [rbp - 0x68]
    r9 = v3662;

    // 0x180a48ae9: sub r9, r10
    r9 = v7459;

    // 0x180a48aec: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v5717;

    // 0x180a48af3: mov rcx, rbx
    rcx = v7469;

    // 0x180a48afa: add r12, rdi
    r12 = t145;

    // 0x180a48afd: add rdi, rsi
    rdi = t146;

    // 0x180a48b00: sub rsi, r10
    rsi = v7411;

    // 0x180a48b03: sub rsi, rcx
    rsi = v7493;

    // 0x180a48b06: sub r9, rcx
    r9 = v7461;

    // 0x180a48b09: add rcx, r10
    rcx = v7457;

    // 0x180a48b0c: imul rsi, r14
    rsi = v7501;

    // 0x180a48b10: add rcx, rsi
    rcx = v7525;

    // 0x180a48b13: sub r9, rsi
    r9 = t147;

    // 0x180a48b16: or r15, r11
    r15 = v7317;

    // 0x180a48b19: or r15, r13
    r15 = v7545;

    // 0x180a48b1c: imul r9, r15
    r9 = t148;

    // 0x180a48b20: add r9, rcx
    r9 = t149;

    // 0x180a48b27: mov r11, rbx
    r11 = v7469;

    // 0x180a48b2a: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v3437;

    // 0x180a48b35: mov r8, qword ptr [rbp - 0x1c8]
    r8 = v3416;

    // 0x180a48b3c: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3675;

    // 0x180a48b43: lea rcx, [r8 + rbx]
    rcx = t150;

    // 0x180a48b47: sub rcx, r11
    rcx = v7594;

    // 0x180a48b4a: imul rcx, r14
    rcx = v7596;

    // 0x180a48b4e: sub rsi, r11
    rsi = v7584;

    // 0x180a48b51: sub rsi, rcx
    rsi = t151;

    // 0x180a48b54: imul rsi, r15
    rsi = t152;

    // 0x180a48b58: mov r9, rsi
    r9 = v7624;

    // 0x180a48b6c: add r11, rsi
    r11 = v7632;

    // 0x180a48b6f: add r11, rcx
    r11 = t153;

    // 0x180a48b72: add r11, r9
    r11 = t154;

    // 0x180a48b75: mov r9, qword ptr [rbp - 0x18]
    r9 = v7331;

    // 0x180a48b79: or r9, rdx
    r9 = t155;

    // 0x180a48b80: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3688;

    // 0x180a48b87: lea r14, [r8 + rcx]
    r14 = t156;

    // 0x180a48b92: imul r14, r9
    r14 = t157;

    // 0x180a48b96: sub r8, r14
    r8 = t158;

    // 0x180a48b99: add r14, rsi
    r14 = t159;

    // 0x180a48b9c: mov r9, qword ptr [rbp - 0x28]
    r9 = v7244;

    // 0x180a48ba4: add r14, r8
    r14 = v7708;

    // 0x180a48bb1: mov r8, qword ptr [rbp - 0x20]
    r8 = v3837;

    // 0x180a48bb8: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v3701;

    // 0x180a48bbf: sub rsi, rcx
    rsi = t160;

    // 0x180a48bcc: add rdx, rsi
    rdx = t161;

    // 0x180a48bcf: mov rsi, rbx
    rsi = v7592;

    // 0x180a48bd2: sub rsi, r10
    rsi = v7761;

    // 0x180a48bd5: imul rsi, rax
    rsi = t162;

    // 0x180a48bd9: mov rbx, rsi
    rbx = v7771;

    // 0x180a48bdc: imul rdx, rax
    rdx = t163;

    // 0x180a48bed: add rax, rdx
    rax = t164;

    // 0x180a48bf4: mov rax, qword ptr [rbp - 0x188]
    rax = v4307;

    // 0x180a48bfb: sub rax, r12
    rax = t165;

    // 0x180a48c02: add rdi, rax
    rdi = v7485;

    // 0x180a48c05: mov rax, qword ptr [rbp - 0xa0]
    rax = v4230;

    // 0x180a48c0c: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v3727;

    // 0x180a48c1a: add rax, rcx
    rax = v7834;

    // 0x180a48c24: mov rax, qword ptr [rbp - 0xa8]
    rax = v4213;

    // 0x180a48c2b: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v3740;

    // 0x180a48c32: sub rax, rcx
    rax = t166;

    // 0x180a48c39: add rax, rcx
    rax = v7869;

    // 0x180a48c43: mov rax, qword ptr [rbp - 0xb8]
    rax = v4247;

    // 0x180a48c4a: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3753;

    // 0x180a48c51: sub rax, rcx
    rax = t167;

    // 0x180a48c58: add rax, rcx
    rax = v7904;

    // 0x180a48c62: mov rax, qword ptr [rbp - 0x60]
    rax = v3239;

    // 0x180a48c66: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4978;

    // 0x180a48c75: mov r9, r8
    r9 = v7732;

    // 0x180a48c81: mov dl, byte ptr [rbp - 3]
    rdx = t168;

    // 0x180a48c84: or dl, byte ptr [rbp - 2]
    rdx = t168;

    // 0x180a48c87: or dl, byte ptr [rbp - 4]
    rdx = t168;

    // 0x180a48c8a: and dl, al
    rdx = t168;

    // 0x180a48c8c: mov eax, edx
    rax = t169;

    // 0x180a48c8e: mov edx, dword ptr [rbp - 0x34]
    rdx = t170;

    // 0x180a48c91: and dl, al
    rdx = t171;

    // 0x180a48c93: mov eax, dword ptr [rbp - 0xd8]
    rax = t172;

    // 0x180a48c99: and al, dl
    rax = t173;

    // 0x180a48c9b: movzx eax, al
    rax = t174;

    // 0x180a48c9e: and eax, dword ptr [rbp - 0xdc]
    rax = t175;

    // 0x180a48ca7: or eax, ecx
    rax = t176;

    // 0x180a48ca9: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v3521;

    // 0x180a48cb0: imul rcx, rax
    rcx = t177;

    // 0x180a48cb4: mul qword ptr [rbp - 0x1e8]
    rax = t178;
    rdx = t179;

    // 0x180a48cbb: mov r8, rdx
    r8 = v8053;

    // 0x180a48cbe: add r8, rcx
    r8 = t180;

    // 0x180a48cca: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3847;

    // 0x180a48cd6: mov rsi, qword ptr [rbp - 0x148]
    rsi = v6851;

    // 0x180a48ce6: add rbx, r10
    rbx = v7775;

    // 0x180a48d0d: sub rcx, rax
    rcx = t181;

    // 0x180a48d10: sbb rdx, r8
    rdx = t182;

    // 0x180a48d1b: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3335;

    // 0x180a48d22: add rsi, rax
    rsi = t183;

    // 0x180a48d25: adc r8, qword ptr [rbp - 0x1f0]
    r8 = t184;

    // 0x180a48d2c: add rsi, rcx
    rsi = v8179;

    // 0x180a48d36: adc r8, rdx
    r8 = t185;

    // 0x180a48d39: mov r10, qword ptr [rbp - 0x40]
    r10 = v6494;

    // 0x180a48d6a: mov r12, r10
    r12 = v8222;

    // 0x180a48d71: mov r9, r10
    r9 = v8222;

    // 0x180a48d74: mov r15, r10
    r15 = v8222;

    // 0x180a48db3: mov rcx, r15
    rcx = v8292;

    // 0x180a48e09: mov r9, qword ptr [rbp - 0x180]
    r9 = v5120;

    // 0x180a48e10: lea r10, [r9 + rsi]
    r10 = t186;

    // 0x180a48e7c: mov rdx, r9
    rdx = v8631;

    // 0x180a48e8f: mov rcx, qword ptr [rbp - 0x190]
    rcx = v5166;

    // 0x180a48e96: mov r15, qword ptr [rbp - 0x40]
    r15 = v6494;

    // 0x180a48ead: mov r12, qword ptr [rbp - 0x1d0]
    r12 = v2673;

    // 0x180a48eb4: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7211;

    // 0x180a48ebc: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7266;

    // 0x180a48ec8: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7380;

    // 0x180a48ed4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7563;

    // 0x180a48ee5: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v8112;

    // 0x180a48efc: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7791;

    // 0x180a48f10: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7848;

    // 0x180a48f1f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7883;

    // 0x180a48f2e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7918;

    // 0x180a48f3d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8195;

    // 0x180a48f65: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2805;

    // 0x180a48f6f: imul rdi, qword ptr [rbp - 0x18]
    rdi = t187;

    // 0x180a48f7e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3837;

    // 0x180a48f9a: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3688;

    // 0x180a48fa1: and bl, sil
    rbx = t188;

    // 0x180a48fa4: and esi, 0xffffff00
    rsi = t189;

    // 0x180a48faa: mov r8, rsi
    r8 = v9010;

    // 0x180a48fad: movzx esi, bl
    rsi = t190;

    // 0x180a48fb0: or esi, r8d
    rsi = t191;

    // 0x180a48fb3: sub rsi, rax
    rsi = t192;

    // 0x180a48fb6: add rax, rdi
    rax = t193;

    // 0x180a48fb9: sub rsi, rdi
    rsi = t194;

    // 0x180a48fbc: mov r14, qword ptr [rbp - 0x28]
    r14 = v7244;

    // 0x180a48fc4: add rsi, rax
    rsi = v9039;

    // 0x180a48fcf: mov rax, qword ptr [rbp - 0x210]
    rax = v3766;

    // 0x180a48fd6: mov rsi, qword ptr [rbp - 0x208]
    rsi = v4179;

    // 0x180a48fdd: sub rsi, rax
    rsi = t195;

    // 0x180a48fe4: add rsi, rax
    rsi = v9080;

    // 0x180a48fef: mov r8, qword ptr [rbp - 0x198]
    r8 = v5286;

    // 0x180a48ff6: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6071;

    // 0x180a48ffa: sub rsi, r8
    rsi = t196;

    // 0x180a49007: add rax, rsi
    rax = t197;

    // 0x180a4900a: mov r10, qword ptr [rbp - 0x50]
    r10 = v5997;

    // 0x180a4900e: imul rax, r10
    rax = t198;

    // 0x180a49012: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3634;

    // 0x180a4901f: sub rcx, rax
    rcx = t199;

    // 0x180a4902c: add rsi, rcx
    rsi = t200;

    // 0x180a4902f: mov r11, qword ptr [rbp - 0x48]
    r11 = v6375;

    // 0x180a49033: mov r9, qword ptr [rbp - 0x10]
    r9 = v6545;

    // 0x180a49037: or r11, r9
    r11 = v9181;

    // 0x180a49041: sub r15, rax
    r15 = t201;

    // 0x180a49044: sub r15, rsi
    r15 = v9202;

    // 0x180a49051: add rcx, r15
    rcx = t202;

    // 0x180a49054: add r8, rax
    r8 = t203;

    // 0x180a49057: add r8, rsi
    r8 = v9228;

    // 0x180a49064: add rax, r8
    rax = t204;

    // 0x180a4906b: add rax, rcx
    rax = v9246;

    // 0x180a49080: add rax, qword ptr [rbp - 0x158]
    rax = t205;

    // 0x180a4908e: mov r9, qword ptr [rbp - 0x218]
    r9 = v3649;

    // 0x180a49095: sub rdx, rax
    rdx = v9291;

    // 0x180a490b0: add rax, rdx
    rax = v9327;

    // 0x180a490b3: add rax, rcx
    rax = v9333;

    // 0x180a490ea: add rdx, rax
    rdx = v9392;

    // 0x180a490ff: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5717;

    // 0x180a49122: add rcx, rdx
    rcx = v9433;

    // 0x180a49125: imul rcx, qword ptr [rbp - 0xf0]
    rcx = v9435;

    // 0x180a4913d: imul rsi, r10
    rsi = t206;

    // 0x180a49141: sub rdx, rsi
    rdx = t207;

    // 0x180a4914e: add rdi, rdx
    rdi = t208;

    // 0x180a49155: sub rdx, rdi
    rdx = v9469;

    // 0x180a49162: add r8, rdx
    r8 = t209;

    // 0x180a49169: add rax, r9
    rax = v9299;

    // 0x180a4916f: add rax, rsi
    rax = t210;

    // 0x180a49172: add rax, rdi
    rax = v9529;

    // 0x180a49175: add rax, r8
    rax = v9537;

    // 0x180a49182: add rcx, qword ptr [rbp - 0x30]
    rcx = t211;

    // 0x180a49186: add rcx, rax
    rcx = t212;

    // 0x180a49190: pop rbp
    rbp = v2057;

    // 0x1803e09a8: mov rsp, r12
    rsp = v8744;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8759;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8772;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8785;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7656;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8809;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7722;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8833;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7824;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8857;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8870;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8883;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = t213;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9061;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9096;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18001895f: mov rdi, rdx
    rdi = v9613;

    // 0x180018962: mov rsi, rcx
    rsi = v9611;

    // 0x18001896f: imul rdx, rax
    rdx = t214;

    // 0x180018973: mov r14, rdx
    r14 = v9750;

    // 0x180018976: shr r14, 0x20
    r14 = t215;

    // 0x18001897a: mov rcx, rdx
    rcx = v9750;

    // 0x18001897d: shr rcx, 0x3c
    rcx = t216;

    // 0x180018981: shr r14, cl
    r14 = t217;

    // 0x180018984: xor r14, rdx
    r14 = t218;

    // 0x180018987: imul r14, rax
    r14 = t219;

    // 0x18001898b: xor r14, rdi
    r14 = t220;

    // 0x18001898e: lea rcx, [rsi + 0xb0]
    rcx = t221;

    // 0x18001899f: imul rax, r14
    rax = t222;

    // 0x1800189ad: xor rdx, rdi
    rdx = t223;

    // 0x1800189b0: xor rdx, rax
    rdx = t224;

    // 0x1800189bd: imul rax, r14
    rax = t225;

    // 0x1800189c8: sub r8, rax
    r8 = t226;

    // 0x1800189cb: call r8
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t227;
    *(uint8_t*)0x7fff001fee4e = t228;
    *(uint8_t*)0x7fff001fee4d = t229;
    *(uint8_t*)0x7fff001fee4c = t230;
    *(uint8_t*)0x7fff001fee4b = t231;
    *(uint8_t*)0x7fff001fee4a = t232;
    *(uint8_t*)0x7fff001fee49 = t233;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t234;
    *(uint8_t*)0x7fff001fee7e = t235;
    *(uint8_t*)0x7fff001fee7d = t236;
    *(uint8_t*)0x7fff001fee7c = t237;
    *(uint8_t*)0x7fff001fee7b = t238;
    *(uint8_t*)0x7fff001fee7a = t239;
    *(uint8_t*)0x7fff001fee79 = t240;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t241;
    *(uint8_t*)0x7fff001fee26 = t242;
    *(uint8_t*)0x7fff001fee25 = t243;
    *(uint8_t*)0x7fff001fee24 = t244;
    *(uint8_t*)0x7fff001fee23 = t245;
    *(uint8_t*)0x7fff001fee22 = t246;
    *(uint8_t*)0x7fff001fee21 = t247;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t248;
    *(uint8_t*)0x7fff001feebe = t249;
    *(uint8_t*)0x7fff001feebd = t250;
    *(uint8_t*)0x7fff001feebc = t251;
    *(uint8_t*)0x7fff001feebb = t252;
    *(uint8_t*)0x7fff001feeba = t253;
    *(uint8_t*)0x7fff001feeb9 = t254;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t255;
    *(uint8_t*)0x7fff001feec6 = t256;
    *(uint8_t*)0x7fff001feec5 = t257;
    *(uint8_t*)0x7fff001feec4 = t258;
    *(uint8_t*)0x7fff001feec3 = t259;
    *(uint8_t*)0x7fff001feec2 = t260;
    *(uint8_t*)0x7fff001feec1 = t261;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t262;
    *(uint8_t*)0x7fff001feee6 = t263;
    *(uint8_t*)0x7fff001feee5 = t264;
    *(uint8_t*)0x7fff001feee4 = t265;
    *(uint8_t*)0x7fff001feee3 = t266;
    *(uint8_t*)0x7fff001feee2 = t267;
    *(uint8_t*)0x7fff001feee1 = t268;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t269;
    *(uint8_t*)0x7fff001feefe = t270;
    *(uint8_t*)0x7fff001feefd = t271;
    *(uint8_t*)0x7fff001feefc = t272;
    *(uint8_t*)0x7fff001feefb = t273;
    *(uint8_t*)0x7fff001feefa = t274;
    *(uint8_t*)0x7fff001feef9 = t275;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t276;
    *(uint8_t*)0x7fff001fef0e = t277;
    *(uint8_t*)0x7fff001fef0d = t278;
    *(uint8_t*)0x7fff001fef0c = t279;
    *(uint8_t*)0x7fff001fef0b = t280;
    *(uint8_t*)0x7fff001fef0a = t281;
    *(uint8_t*)0x7fff001fef09 = t282;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t283;
    *(uint8_t*)0x7fff001fef36 = t284;
    *(uint8_t*)0x7fff001fef35 = t285;
    *(uint8_t*)0x7fff001fef34 = t286;
    *(uint8_t*)0x7fff001fef33 = t287;
    *(uint8_t*)0x7fff001fef32 = t288;
    *(uint8_t*)0x7fff001fef31 = t289;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t290;
    *(uint8_t*)0x7fff001fef66 = t291;
    *(uint8_t*)0x7fff001fef65 = t292;
    *(uint8_t*)0x7fff001fef64 = t293;
    *(uint8_t*)0x7fff001fef63 = t294;
    *(uint8_t*)0x7fff001fef62 = t295;
    *(uint8_t*)0x7fff001fef61 = t296;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t297;
    *(uint8_t*)0x7fff001fef7e = t298;
    *(uint8_t*)0x7fff001fef7d = t299;
    *(uint8_t*)0x7fff001fef7c = t300;
    *(uint8_t*)0x7fff001fef7b = t301;
    *(uint8_t*)0x7fff001fef7a = t302;
    *(uint8_t*)0x7fff001fef79 = t303;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t304;
    *(uint8_t*)0x7fff001fefbe = t305;
    *(uint8_t*)0x7fff001fefbd = t306;
    *(uint8_t*)0x7fff001fefbc = t307;
    *(uint8_t*)0x7fff001fefbb = t308;
    *(uint8_t*)0x7fff001fefba = t309;
    *(uint8_t*)0x7fff001fefb9 = t310;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e09d4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18013e32e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18013e33f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a47b60: push rbp
    *(uint8_t*)0x7fff001fee37 = t304;
    *(uint8_t*)0x7fff001fee36 = t305;
    *(uint8_t*)0x7fff001fee35 = t306;
    *(uint8_t*)0x7fff001fee34 = t307;
    *(uint8_t*)0x7fff001fee33 = t308;
    *(uint8_t*)0x7fff001fee32 = t309;
    *(uint8_t*)0x7fff001fee31 = t310;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a47b73: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x180a47c2f: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x180a47c47: mov dword ptr [rbp - 0x10], r14d
    *(uint32_t*)0x7fff001fee20 = 0x3e702620;

    // 0x180a47c6d: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v2962;

    // 0x180a47cc0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8dbb769b728da047;

    // 0x180a47ce7: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x3ca6489772ec9b61;

    // 0x180a47ced: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3207;

    // 0x180a47cfd: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x3ca6489772ec9b62;

    // 0x180a47d1a: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = 0x3e;
    *(uint8_t*)0x7fff001fec96 = 0x86;
    *(uint8_t*)0x7fff001fec95 = 0xf8;
    *(uint8_t*)0x7fff001fec94 = 0x30;
    *(uint8_t*)0x7fff001fec93 = 0x41;
    *(uint8_t*)0x7fff001fec92 = 0x90;
    *(uint8_t*)0x7fff001fec91 = 0x13;
    *(uint64_t*)0x7fff001fec90 = v3253;

    // 0x180a47d39: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3239;

    // 0x180a47d5f: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v3335;

    // 0x180a47d6a: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3356;

    // 0x180a47d76: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t311;
    *(uint8_t*)0x7fff001fed86 = t312;
    *(uint8_t*)0x7fff001fed85 = t313;
    *(uint8_t*)0x7fff001fed84 = t314;
    *(uint8_t*)0x7fff001fed83 = t315;
    *(uint8_t*)0x7fff001fed82 = t316;
    *(uint8_t*)0x7fff001fed81 = t317;
    *(uint64_t*)0x7fff001fed80 = v3375;

    // 0x180a47d8a: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = 0x59;
    *(uint8_t*)0x7fff001fec5e = 0xa;
    *(uint8_t*)0x7fff001fec5d = 0x13;
    *(uint8_t*)0x7fff001fec5c = 0xab;
    *(uint8_t*)0x7fff001fec5b = 0x2;
    *(uint8_t*)0x7fff001fec5a = 0x70;
    *(uint8_t*)0x7fff001fec59 = 0x62;
    *(uint64_t*)0x7fff001fec58 = v3396;

    // 0x180a47d9e: mov qword ptr [rbp - 0x1c8], r10
    *(uint8_t*)0x7fff001fec6f = 0xbe;
    *(uint8_t*)0x7fff001fec6e = 0x83;
    *(uint8_t*)0x7fff001fec6d = 0x86;
    *(uint8_t*)0x7fff001fec6c = 0xba;
    *(uint8_t*)0x7fff001fec6b = 0xbe;
    *(uint8_t*)0x7fff001fec6a = 0x4f;
    *(uint8_t*)0x7fff001fec69 = 0xe2;
    *(uint64_t*)0x7fff001fec68 = v3416;

    // 0x180a47db0: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = t318;
    *(uint8_t*)0x7fff001fec76 = t319;
    *(uint8_t*)0x7fff001fec75 = t320;
    *(uint8_t*)0x7fff001fec74 = t321;
    *(uint8_t*)0x7fff001fec73 = t322;
    *(uint8_t*)0x7fff001fec72 = t323;
    *(uint8_t*)0x7fff001fec71 = t324;
    *(uint64_t*)0x7fff001fec70 = v3437;

    // 0x180a47dc4: mov qword ptr [rbp - 0x1f8], r10
    *(uint8_t*)0x7fff001fec3f = 0xb1;
    *(uint8_t*)0x7fff001fec3e = 0x80;
    *(uint8_t*)0x7fff001fec3d = 0x77;
    *(uint8_t*)0x7fff001fec3c = 0x4e;
    *(uint8_t*)0x7fff001fec3b = 0xc1;
    *(uint8_t*)0x7fff001fec3a = 0x8f;
    *(uint8_t*)0x7fff001fec39 = 0xe2;
    *(uint64_t*)0x7fff001fec38 = v3458;

    // 0x180a47dd8: mov qword ptr [rbp - 0x200], r9
    *(uint8_t*)0x7fff001fec37 = 0xff;
    *(uint8_t*)0x7fff001fec36 = 0xff;
    *(uint8_t*)0x7fff001fec35 = 0xff;
    *(uint8_t*)0x7fff001fec34 = 0xff;
    *(uint8_t*)0x7fff001fec33 = 0xff;
    *(uint8_t*)0x7fff001fec32 = 0xff;
    *(uint8_t*)0x7fff001fec31 = 0xff;
    *(uint64_t*)0x7fff001fec30 = v3479;

    // 0x180a47dea: mov qword ptr [rbp - 0x1e8], r13
    *(uint8_t*)0x7fff001fec4f = 0xb1;
    *(uint8_t*)0x7fff001fec4e = 0x80;
    *(uint8_t*)0x7fff001fec4d = 0x77;
    *(uint8_t*)0x7fff001fec4c = 0x4e;
    *(uint8_t*)0x7fff001fec4b = 0xc1;
    *(uint8_t*)0x7fff001fec4a = 0x8f;
    *(uint8_t*)0x7fff001fec49 = 0xe2;
    *(uint64_t*)0x7fff001fec48 = v3500;

    // 0x180a47dfc: mov qword ptr [rbp - 0x1e0], r10
    *(uint8_t*)0x7fff001fec57 = 0xff;
    *(uint8_t*)0x7fff001fec56 = 0xff;
    *(uint8_t*)0x7fff001fec55 = 0xff;
    *(uint8_t*)0x7fff001fec54 = 0xff;
    *(uint8_t*)0x7fff001fec53 = 0xff;
    *(uint8_t*)0x7fff001fec52 = 0xff;
    *(uint8_t*)0x7fff001fec51 = 0xff;
    *(uint64_t*)0x7fff001fec50 = v3521;

    // 0x180a47e27: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3188;

    // 0x180a47e51: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xa6;
    *(uint8_t*)0x7fff001fed1e = 0x21;
    *(uint8_t*)0x7fff001fed1d = 0x3c;
    *(uint8_t*)0x7fff001fed1c = 0xbb;
    *(uint8_t*)0x7fff001fed1b = 0xe8;
    *(uint8_t*)0x7fff001fed1a = 0x3c;
    *(uint8_t*)0x7fff001fed19 = 0x1f;
    *(uint64_t*)0x7fff001fed18 = v3634;

    // 0x180a47e62: mov qword ptr [rbp - 0x218], rsi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x1;
    *(uint8_t*)0x7fff001fec1b = 0x7f;
    *(uint8_t*)0x7fff001fec1a = 0xff;
    *(uint8_t*)0x7fff001fec19 = 0xb6;
    *(uint64_t*)0x7fff001fec18 = v3649;

    // 0x180a47e6e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t325;
    *(uint8_t*)0x7fff001fedce = t326;
    *(uint8_t*)0x7fff001fedcd = t327;
    *(uint8_t*)0x7fff001fedcc = t328;
    *(uint8_t*)0x7fff001fedcb = t329;
    *(uint8_t*)0x7fff001fedca = t330;
    *(uint8_t*)0x7fff001fedc9 = t331;
    *(uint64_t*)0x7fff001fedc8 = v3662;

    // 0x180a47e7a: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t332;
    *(uint8_t*)0x7fff001fed76 = t333;
    *(uint8_t*)0x7fff001fed75 = t334;
    *(uint8_t*)0x7fff001fed74 = t335;
    *(uint8_t*)0x7fff001fed73 = t336;
    *(uint8_t*)0x7fff001fed72 = t337;
    *(uint8_t*)0x7fff001fed71 = t338;
    *(uint64_t*)0x7fff001fed70 = v3675;

    // 0x180a47e89: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t339;
    *(uint8_t*)0x7fff001fed66 = t340;
    *(uint8_t*)0x7fff001fed65 = t341;
    *(uint8_t*)0x7fff001fed64 = t342;
    *(uint8_t*)0x7fff001fed63 = t343;
    *(uint8_t*)0x7fff001fed62 = t344;
    *(uint8_t*)0x7fff001fed61 = t345;
    *(uint64_t*)0x7fff001fed60 = v3688;

    // 0x180a47e98: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t346;
    *(uint8_t*)0x7fff001fec8e = t347;
    *(uint8_t*)0x7fff001fec8d = t348;
    *(uint8_t*)0x7fff001fec8c = t349;
    *(uint8_t*)0x7fff001fec8b = t350;
    *(uint8_t*)0x7fff001fec8a = t351;
    *(uint8_t*)0x7fff001fec89 = t352;
    *(uint64_t*)0x7fff001fec88 = v3701;

    // 0x180a47ea7: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t353;
    *(uint8_t*)0x7fff001fed2e = t354;
    *(uint8_t*)0x7fff001fed2d = t355;
    *(uint8_t*)0x7fff001fed2c = t356;
    *(uint8_t*)0x7fff001fed2b = t357;
    *(uint8_t*)0x7fff001fed2a = t358;
    *(uint8_t*)0x7fff001fed29 = t359;
    *(uint64_t*)0x7fff001fed28 = v3714;

    // 0x180a47eb6: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x60;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x4;
    *(uint64_t*)0x7fff001fec80 = v3727;

    // 0x180a47ec5: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t360;
    *(uint8_t*)0x7fff001fec7e = t361;
    *(uint8_t*)0x7fff001fec7d = t362;
    *(uint8_t*)0x7fff001fec7c = t363;
    *(uint8_t*)0x7fff001fec7b = t364;
    *(uint8_t*)0x7fff001fec7a = t365;
    *(uint8_t*)0x7fff001fec79 = t366;
    *(uint64_t*)0x7fff001fec78 = v3740;

    // 0x180a47ed4: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t367;
    *(uint8_t*)0x7fff001fed26 = t368;
    *(uint8_t*)0x7fff001fed25 = t369;
    *(uint8_t*)0x7fff001fed24 = t370;
    *(uint8_t*)0x7fff001fed23 = t371;
    *(uint8_t*)0x7fff001fed22 = t372;
    *(uint8_t*)0x7fff001fed21 = t373;
    *(uint64_t*)0x7fff001fed20 = v3753;

    // 0x180a47ee3: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001fec27 = t374;
    *(uint8_t*)0x7fff001fec26 = t375;
    *(uint8_t*)0x7fff001fec25 = t376;
    *(uint8_t*)0x7fff001fec24 = t377;
    *(uint8_t*)0x7fff001fec23 = t378;
    *(uint8_t*)0x7fff001fec22 = t379;
    *(uint8_t*)0x7fff001fec21 = t380;
    *(uint64_t*)0x7fff001fec20 = v3766;

    // 0x180a47ef9: movdqu xmmword ptr [rsi + r9], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x4e;
    *(uint8_t*)0x7fff001fecf6 = 0x7f;
    *(uint8_t*)0x7fff001fecf5 = 0x88;
    *(uint8_t*)0x7fff001fecf4 = 0xb1;
    *(uint128_t*)0x7fff001fecf0 = 0x4e7f88b13e701e00;

    // 0x180a47f02: mov dword ptr [rdx + rcx], eax
    *(uint8_t*)0x7fff001fecf3 = 0x3e;
    *(uint8_t*)0x7fff001fecf2 = 0x70;
    *(uint8_t*)0x7fff001fecf1 = 0x26;
    *(uint32_t*)0x7fff001fecf0 = 0x3e702620;

    // 0x180a47f14: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa9581fc364b4e0c2;

    // 0x180a48004: mov qword ptr [rbp - 0x168], r15
    *(uint8_t*)0x7fff001feccf = t381;
    *(uint8_t*)0x7fff001fecce = t382;
    *(uint8_t*)0x7fff001feccd = t383;
    *(uint8_t*)0x7fff001feccc = t384;
    *(uint8_t*)0x7fff001feccb = t385;
    *(uint8_t*)0x7fff001fecca = t386;
    *(uint8_t*)0x7fff001fecc9 = t387;
    *(uint64_t*)0x7fff001fecc8 = v3647;

    // 0x180a48050: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3847;

    // 0x180a48067: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x4e;
    *(uint8_t*)0x7fff001fec2e = 0x7f;
    *(uint8_t*)0x7fff001fec2d = 0x88;
    *(uint8_t*)0x7fff001fec2c = 0xb1;
    *(uint8_t*)0x7fff001fec2b = 0x3e;
    *(uint8_t*)0x7fff001fec2a = 0x70;
    *(uint8_t*)0x7fff001fec29 = 0x26;
    *(uint64_t*)0x7fff001fec28 = v4179;

    // 0x180a48076: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4196;

    // 0x180a48085: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4213;

    // 0x180a48094: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4230;

    // 0x180a480a3: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4247;

    // 0x180a480bf: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x5e;
    *(uint8_t*)0x7fff001fecd6 = 0x7d;
    *(uint8_t*)0x7fff001fecd5 = 0xe1;
    *(uint8_t*)0x7fff001fecd4 = 0x9;
    *(uint8_t*)0x7fff001fecd3 = 0x94;
    *(uint8_t*)0x7fff001fecd2 = 0x95;
    *(uint8_t*)0x7fff001fecd1 = 0x98;
    *(uint64_t*)0x7fff001fecd0 = v4268;

    // 0x180a480d3: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0xff;
    *(uint8_t*)0x7fff001fecc6 = 0xff;
    *(uint8_t*)0x7fff001fecc5 = 0xff;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0xff;
    *(uint8_t*)0x7fff001fecc2 = 0xff;
    *(uint8_t*)0x7fff001fecc1 = 0xff;
    *(uint64_t*)0x7fff001fecc0 = v4288;

    // 0x180a480dd: mov qword ptr [rbp - 0x188], r14
    *(uint8_t*)0x7fff001fecaf = 0x4e;
    *(uint8_t*)0x7fff001fecae = 0x7f;
    *(uint8_t*)0x7fff001fecad = 0x88;
    *(uint8_t*)0x7fff001fecac = 0xb1;
    *(uint8_t*)0x7fff001fecab = 0x3e;
    *(uint8_t*)0x7fff001fecaa = 0x70;
    *(uint8_t*)0x7fff001feca9 = 0x25;
    *(uint64_t*)0x7fff001feca8 = v4307;

    // 0x180a480fa: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x4e;
    *(uint8_t*)0x7fff001fecbe = 0x7f;
    *(uint8_t*)0x7fff001fecbd = 0x88;
    *(uint8_t*)0x7fff001fecbc = 0xb1;
    *(uint8_t*)0x7fff001fecbb = 0x3e;
    *(uint8_t*)0x7fff001fecba = 0x70;
    *(uint8_t*)0x7fff001fecb9 = 0x26;
    *(uint64_t*)0x7fff001fecb8 = v4264;

    // 0x180a48109: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x10;

    // 0x180a4811e: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a4812e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x7c;
    *(uint8_t*)0x7fff001fee16 = 0x1f;
    *(uint8_t*)0x7fff001fee15 = 0xb8;
    *(uint8_t*)0x7fff001fee14 = 0x7d;
    *(uint8_t*)0x7fff001fee13 = 0xed;
    *(uint8_t*)0x7fff001fee12 = 0x9d;
    *(uint8_t*)0x7fff001fee11 = 0xcd;
    *(uint64_t*)0x7fff001fee10 = v3837;

    // 0x180a48184: mov ecx, esi
    *(bytes<0>*)<sym> = t388;

    // 0x180a481bb: mov qword ptr [rbp - 0x1d0], r12
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x7f;
    *(uint8_t*)0x7fff001fec64 = 0xff;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x1f;
    *(uint8_t*)0x7fff001fec61 = 0xee;
    *(uint64_t*)0x7fff001fec60 = v2673;

    // 0x180a481cb: mov ecx, esi
    *(bytes<0>*)<sym> = t389;

    // 0x180a4820b: cmp r12, rcx
    *(bytes<0>*)<sym> = t390;

    // 0x180a48212: mov edi, esi
    *(bytes<0>*)<sym> = t391;

    // 0x180a48214: mov dword ptr [rbp - 0xd8], esi
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = t392;
    *(uint32_t*)0x7fff001fed58 = t391;

    // 0x180a48242: mov ecx, esi
    *(bytes<0>*)<sym> = t393;

    // 0x180a48251: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t394;
    *(uint8_t*)0x7fff001fedee = t395;
    *(uint8_t*)0x7fff001feded = t396;
    *(uint8_t*)0x7fff001fedec = t397;
    *(uint8_t*)0x7fff001fedeb = t398;
    *(uint8_t*)0x7fff001fedea = t399;
    *(uint8_t*)0x7fff001fede9 = t400;
    *(uint64_t*)0x7fff001fede8 = v4573;

    // 0x180a48261: cmp r13, rcx
    *(bytes<0>*)<sym> = t401;

    // 0x180a48267: mov dword ptr [rbp - 0xdc], ebx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = t402;
    *(uint32_t*)0x7fff001fed54 = t403;

    // 0x180a48291: mov ecx, esi
    *(bytes<0>*)<sym> = t404;

    // 0x180a4829d: and ebx, edi
    *(bytes<0>*)<sym> = t405;

    // 0x180a4829f: mov dword ptr [rbp - 0x28], ebx
    *(uint8_t*)0x7fff001fee0b = t406;
    *(uint8_t*)0x7fff001fee0a = t407;
    *(uint8_t*)0x7fff001fee09 = t408;
    *(uint32_t*)0x7fff001fee08 = v4878;

    // 0x180a482af: cmp r13, rcx
    *(bytes<0>*)<sym> = t409;

    // 0x180a482ba: mov dword ptr [rbp - 0x34], eax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = t410;
    *(uint32_t*)0x7fff001fedfc = t411;

    // 0x180a482bf: and ecx, eax
    *(bytes<0>*)<sym> = t412;

    // 0x180a482e3: cmp rax, r14
    *(bytes<0>*)<sym> = 0xde3ba9018e268bfa;

    // 0x180a4831e: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4978;

    // 0x180a4832c: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t413;
    *(uint8_t*)0x7fff001fee06 = t414;
    *(uint8_t*)0x7fff001fee05 = t415;
    *(uint8_t*)0x7fff001fee04 = t416;
    *(uint8_t*)0x7fff001fee03 = t417;
    *(uint8_t*)0x7fff001fee02 = t418;
    *(uint8_t*)0x7fff001fee01 = t419;
    *(uint64_t*)0x7fff001fee00 = v5054;

    // 0x180a48367: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t420;
    *(uint8_t*)0x7fff001fecb6 = t421;
    *(uint8_t*)0x7fff001fecb5 = t422;
    *(uint8_t*)0x7fff001fecb4 = t423;
    *(uint8_t*)0x7fff001fecb3 = t424;
    *(uint8_t*)0x7fff001fecb2 = t425;
    *(uint8_t*)0x7fff001fecb1 = t426;
    *(uint64_t*)0x7fff001fecb0 = v5120;

    // 0x180a48389: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5166;

    // 0x180a483f7: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x9a;
    *(uint8_t*)0x7fff001fec9e = 0x45;
    *(uint8_t*)0x7fff001fec9d = 0x95;
    *(uint8_t*)0x7fff001fec9c = 0xac;
    *(uint8_t*)0x7fff001fec9b = 0xa9;
    *(uint8_t*)0x7fff001fec9a = 0x10;
    *(uint8_t*)0x7fff001fec99 = 0x24;
    *(uint64_t*)0x7fff001fec98 = v5286;

    // 0x180a4848b: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v5457;

    // 0x180a484e4: cmp r13, rax
    *(bytes<0>*)<sym> = 0x905c66d1c66ca8ed;

    // 0x180a48523: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5629;

    // 0x180a48568: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5717;

    // 0x180a48573: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v5735;

    // 0x180a48581: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5754;

    // 0x180a485a6: cmp r13, rax
    *(bytes<0>*)<sym> = 0xed494cadeaf4a728;

    // 0x180a485ad: mov byte ptr [rbp - 4], r8b
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x180a485ee: cmp r12, rax
    *(bytes<0>*)<sym> = 0x5600ab54ceedf660;

    // 0x180a485f5: mov byte ptr [rbp - 3], r13b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180a48639: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xafc2f742de75547c;

    // 0x180a4863f: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180a48649: and eax, dword ptr [rbp - 0x34]
    *(bytes<0>*)<sym> = t427;

    // 0x180a4864c: and eax, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t428;

    // 0x180a48652: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t429;
    *(uint8_t*)0x7fff001fede6 = t430;
    *(uint8_t*)0x7fff001fede5 = t431;
    *(uint8_t*)0x7fff001fede4 = t432;
    *(uint8_t*)0x7fff001fede3 = t433;
    *(uint8_t*)0x7fff001fede2 = t434;
    *(uint8_t*)0x7fff001fede1 = t435;
    *(uint64_t*)0x7fff001fede0 = v5997;

    // 0x180a48677: mov ecx, eax
    *(bytes<0>*)<sym> = t436;

    // 0x180a48687: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t437;
    *(uint8_t*)0x7fff001fedb6 = t438;
    *(uint8_t*)0x7fff001fedb5 = t439;
    *(uint8_t*)0x7fff001fedb4 = t440;
    *(uint8_t*)0x7fff001fedb3 = t441;
    *(uint8_t*)0x7fff001fedb2 = t442;
    *(uint8_t*)0x7fff001fedb1 = t443;
    *(uint64_t*)0x7fff001fedb0 = v6071;

    // 0x180a486dd: mov ecx, edx
    *(bytes<0>*)<sym> = t444;

    // 0x180a4870c: mov ecx, edx
    *(bytes<0>*)<sym> = t445;

    // 0x180a4874e: mov ecx, edx
    *(bytes<0>*)<sym> = t446;

    // 0x180a48786: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6375;

    // 0x180a487ba: mov ecx, edx
    *(bytes<0>*)<sym> = t447;

    // 0x180a487d9: cmp r14, rcx
    *(bytes<0>*)<sym> = t448;

    // 0x180a4880f: mov ecx, edx
    *(bytes<0>*)<sym> = t449;

    // 0x180a4881a: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6545;

    // 0x180a48828: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t450;
    *(uint8_t*)0x7fff001fecde = t451;
    *(uint8_t*)0x7fff001fecdd = t452;
    *(uint8_t*)0x7fff001fecdc = t453;
    *(uint8_t*)0x7fff001fecdb = t454;
    *(uint8_t*)0x7fff001fecda = t455;
    *(uint8_t*)0x7fff001fecd9 = t456;
    *(uint64_t*)0x7fff001fecd8 = v6574;

    // 0x180a48835: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = t457;
    *(uint8_t*)0x7fff001fedbe = t458;
    *(uint8_t*)0x7fff001fedbd = t459;
    *(uint8_t*)0x7fff001fedbc = t460;
    *(uint8_t*)0x7fff001fedbb = t461;
    *(uint8_t*)0x7fff001fedba = t462;
    *(uint8_t*)0x7fff001fedb9 = t463;
    *(uint64_t*)0x7fff001fedb8 = v6129;

    // 0x180a48842: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v6388;

    // 0x180a488c0: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v6775;

    // 0x180a488fd: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xab6ad55944ff385a;

    // 0x180a48904: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v6851;

    // 0x180a48947: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xea64d4813b75fe59;

    // 0x180a4894e: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180a4895f: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6494;

    // 0x180a4899d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x72eb02de4e1dba79;

    // 0x180a489a6: mov dword ptr [rbp - 0xd4], edx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x180a489db: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0xdd;
    *(uint8_t*)0x7fff001fece6 = 0xd8;
    *(uint8_t*)0x7fff001fece5 = 0x3f;
    *(uint8_t*)0x7fff001fece4 = 0x85;
    *(uint8_t*)0x7fff001fece3 = 0x26;
    *(uint8_t*)0x7fff001fece2 = 0xe8;
    *(uint8_t*)0x7fff001fece1 = 0x64;
    *(uint64_t*)0x7fff001fece0 = v7112;

    // 0x180a48a23: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t464;
    *(uint8_t*)0x7fff001fee06 = t465;
    *(uint8_t*)0x7fff001fee05 = t466;
    *(uint8_t*)0x7fff001fee04 = t467;
    *(uint8_t*)0x7fff001fee03 = t468;
    *(uint8_t*)0x7fff001fee02 = t469;
    *(uint8_t*)0x7fff001fee01 = t470;
    *(uint64_t*)0x7fff001fee00 = v7211;

    // 0x180a48a3e: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7244;

    // 0x180a48a49: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t471;
    *(uint8_t*)0x7fff001fed9e = t472;
    *(uint8_t*)0x7fff001fed9d = t473;
    *(uint8_t*)0x7fff001fed9c = t474;
    *(uint8_t*)0x7fff001fed9b = t475;
    *(uint8_t*)0x7fff001fed9a = t476;
    *(uint8_t*)0x7fff001fed99 = t477;
    *(uint64_t*)0x7fff001fed98 = v7266;

    // 0x180a48a82: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v7331;

    // 0x180a48a8f: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7200;

    // 0x180a48a9e: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t478;
    *(uint8_t*)0x7fff001fed86 = t479;
    *(uint8_t*)0x7fff001fed85 = t480;
    *(uint8_t*)0x7fff001fed84 = t481;
    *(uint8_t*)0x7fff001fed83 = t482;
    *(uint8_t*)0x7fff001fed82 = t483;
    *(uint8_t*)0x7fff001fed81 = t484;
    *(uint64_t*)0x7fff001fed80 = v7380;

    // 0x180a48b23: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t485;
    *(uint8_t*)0x7fff001fedce = t486;
    *(uint8_t*)0x7fff001fedcd = t487;
    *(uint8_t*)0x7fff001fedcc = t488;
    *(uint8_t*)0x7fff001fedcb = t489;
    *(uint8_t*)0x7fff001fedca = t490;
    *(uint8_t*)0x7fff001fedc9 = t491;
    *(uint64_t*)0x7fff001fedc8 = v7563;

    // 0x180a48b7c: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t492;
    *(uint8_t*)0x7fff001fee1e = t493;
    *(uint8_t*)0x7fff001fee1d = t494;
    *(uint8_t*)0x7fff001fee1c = t495;
    *(uint8_t*)0x7fff001fee1b = t496;
    *(uint8_t*)0x7fff001fee1a = t497;
    *(uint8_t*)0x7fff001fee19 = t498;
    *(uint64_t*)0x7fff001fee18 = v7666;

    // 0x180a48bf0: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t499;
    *(uint8_t*)0x7fff001fedde = t500;
    *(uint8_t*)0x7fff001feddd = t501;
    *(uint8_t*)0x7fff001feddc = t502;
    *(uint8_t*)0x7fff001feddb = t503;
    *(uint8_t*)0x7fff001fedda = t504;
    *(uint8_t*)0x7fff001fedd9 = t505;
    *(uint64_t*)0x7fff001fedd8 = v7791;

    // 0x180a48c1d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v7848;

    // 0x180a48c3c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t506;
    *(uint8_t*)0x7fff001fed8e = t507;
    *(uint8_t*)0x7fff001fed8d = t508;
    *(uint8_t*)0x7fff001fed8c = t509;
    *(uint8_t*)0x7fff001fed8b = t510;
    *(uint8_t*)0x7fff001fed8a = t511;
    *(uint8_t*)0x7fff001fed89 = t512;
    *(uint64_t*)0x7fff001fed88 = v7883;

    // 0x180a48c5b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t513;
    *(uint8_t*)0x7fff001fed7e = t514;
    *(uint8_t*)0x7fff001fed7d = t515;
    *(uint8_t*)0x7fff001fed7c = t516;
    *(uint8_t*)0x7fff001fed7b = t517;
    *(uint8_t*)0x7fff001fed7a = t518;
    *(uint8_t*)0x7fff001fed79 = t519;
    *(uint64_t*)0x7fff001fed78 = v7918;

    // 0x180a48c8c: mov eax, edx
    *(bytes<0>*)<sym> = t520;

    // 0x180a48c8e: mov edx, dword ptr [rbp - 0x34]
    *(bytes<0>*)<sym> = t411;

    // 0x180a48c93: mov eax, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t391;

    // 0x180a48c9b: movzx eax, al
    *(bytes<0>*)<sym> = t521;
    *(bytes<0>*)<sym> = t522;

    // 0x180a48c9e: and eax, dword ptr [rbp - 0xdc]
    *(bytes<0>*)<sym> = t523;

    // 0x180a48ca7: or eax, ecx
    *(bytes<0>*)<sym> = t524;

    // 0x180a48ce9: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t525;
    *(uint8_t*)0x7fff001fed76 = t526;
    *(uint8_t*)0x7fff001fed75 = t527;
    *(uint8_t*)0x7fff001fed74 = t528;
    *(uint8_t*)0x7fff001fed73 = t529;
    *(uint8_t*)0x7fff001fed72 = t530;
    *(uint8_t*)0x7fff001fed71 = t531;
    *(uint64_t*)0x7fff001fed70 = v8112;

    // 0x180a48d2f: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t532;
    *(uint8_t*)0x7fff001fed6e = t533;
    *(uint8_t*)0x7fff001fed6d = t534;
    *(uint8_t*)0x7fff001fed6c = t535;
    *(uint8_t*)0x7fff001fed6b = t536;
    *(uint8_t*)0x7fff001fed6a = t537;
    *(uint8_t*)0x7fff001fed69 = t538;
    *(uint64_t*)0x7fff001fed68 = v8195;

    // 0x180a48d85: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a48d8d: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a48dc6: test r12d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a48ddc: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a48dee: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a48dfc: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a48e87: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x3d6ff7;

    // 0x180a48e9a: mov qword ptr [rcx + r10], r15
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8695;

    // 0x180a48eab: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x12dc63;

    // 0x180a48eb8: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t539;
    *(uint8_t*)0x7fff001fee46 = t540;
    *(uint8_t*)0x7fff001fee45 = t541;
    *(uint8_t*)0x7fff001fee44 = t542;
    *(uint8_t*)0x7fff001fee43 = t543;
    *(uint8_t*)0x7fff001fee42 = t544;
    *(uint8_t*)0x7fff001fee41 = t545;
    *(uint64_t*)0x7fff001fee40 = v8746;

    // 0x180a48ec3: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t546;
    *(uint8_t*)0x7fff001fee4e = t547;
    *(uint8_t*)0x7fff001fee4d = t548;
    *(uint8_t*)0x7fff001fee4c = t549;
    *(uint8_t*)0x7fff001fee4b = t550;
    *(uint8_t*)0x7fff001fee4a = t551;
    *(uint8_t*)0x7fff001fee49 = t552;
    *(uint64_t*)0x7fff001fee48 = v8759;

    // 0x180a48ecf: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t553;
    *(uint8_t*)0x7fff001fee7e = t554;
    *(uint8_t*)0x7fff001fee7d = t555;
    *(uint8_t*)0x7fff001fee7c = t556;
    *(uint8_t*)0x7fff001fee7b = t557;
    *(uint8_t*)0x7fff001fee7a = t558;
    *(uint8_t*)0x7fff001fee79 = t559;
    *(uint64_t*)0x7fff001fee78 = v8772;

    // 0x180a48ed8: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t560;
    *(uint8_t*)0x7fff001feebe = t561;
    *(uint8_t*)0x7fff001feebd = t562;
    *(uint8_t*)0x7fff001feebc = t563;
    *(uint8_t*)0x7fff001feebb = t564;
    *(uint8_t*)0x7fff001feeba = t565;
    *(uint8_t*)0x7fff001feeb9 = t566;
    *(uint64_t*)0x7fff001feeb8 = v8785;

    // 0x180a48edd: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t567;
    *(uint8_t*)0x7fff001feec6 = t568;
    *(uint8_t*)0x7fff001feec5 = t569;
    *(uint8_t*)0x7fff001feec4 = t570;
    *(uint8_t*)0x7fff001feec3 = t571;
    *(uint8_t*)0x7fff001feec2 = t572;
    *(uint8_t*)0x7fff001feec1 = t573;
    *(uint64_t*)0x7fff001feec0 = v7656;

    // 0x180a48eec: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t574;
    *(uint8_t*)0x7fff001feee6 = t575;
    *(uint8_t*)0x7fff001feee5 = t576;
    *(uint8_t*)0x7fff001feee4 = t577;
    *(uint8_t*)0x7fff001feee3 = t578;
    *(uint8_t*)0x7fff001feee2 = t579;
    *(uint8_t*)0x7fff001feee1 = t580;
    *(uint64_t*)0x7fff001feee0 = v8809;

    // 0x180a48ef4: mov qword ptr [r12 + 0xb8], r14
    *(uint8_t*)0x7fff001feeff = t581;
    *(uint8_t*)0x7fff001feefe = t582;
    *(uint8_t*)0x7fff001feefd = t583;
    *(uint8_t*)0x7fff001feefc = t584;
    *(uint8_t*)0x7fff001feefb = t585;
    *(uint8_t*)0x7fff001feefa = t586;
    *(uint8_t*)0x7fff001feef9 = t587;
    *(uint64_t*)0x7fff001feef8 = v7722;

    // 0x180a48f00: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t588;
    *(uint8_t*)0x7fff001fef0e = t589;
    *(uint8_t*)0x7fff001fef0d = t590;
    *(uint8_t*)0x7fff001fef0c = t591;
    *(uint8_t*)0x7fff001fef0b = t592;
    *(uint8_t*)0x7fff001fef0a = t593;
    *(uint8_t*)0x7fff001fef09 = t594;
    *(uint64_t*)0x7fff001fef08 = v8833;

    // 0x180a48f08: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t595;
    *(uint8_t*)0x7fff001fef36 = t596;
    *(uint8_t*)0x7fff001fef35 = t597;
    *(uint8_t*)0x7fff001fef34 = t598;
    *(uint8_t*)0x7fff001fef33 = t599;
    *(uint8_t*)0x7fff001fef32 = t600;
    *(uint8_t*)0x7fff001fef31 = t601;
    *(uint64_t*)0x7fff001fef30 = v7824;

    // 0x180a48f17: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8857;

    // 0x180a48f26: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t602;
    *(uint8_t*)0x7fff001fef66 = t603;
    *(uint8_t*)0x7fff001fef65 = t604;
    *(uint8_t*)0x7fff001fef64 = t605;
    *(uint8_t*)0x7fff001fef63 = t606;
    *(uint8_t*)0x7fff001fef62 = t607;
    *(uint8_t*)0x7fff001fef61 = t608;
    *(uint64_t*)0x7fff001fef60 = v8870;

    // 0x180a48f35: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t609;
    *(uint8_t*)0x7fff001fef7e = t610;
    *(uint8_t*)0x7fff001fef7d = t611;
    *(uint8_t*)0x7fff001fef7c = t612;
    *(uint8_t*)0x7fff001fef7b = t613;
    *(uint8_t*)0x7fff001fef7a = t614;
    *(uint8_t*)0x7fff001fef79 = t615;
    *(uint64_t*)0x7fff001fef78 = v8883;

    // 0x180a48f44: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t616;
    *(uint8_t*)0x7fff001fef96 = t617;
    *(uint8_t*)0x7fff001fef95 = t618;
    *(uint8_t*)0x7fff001fef94 = t619;
    *(uint8_t*)0x7fff001fef93 = t620;
    *(uint8_t*)0x7fff001fef92 = t621;
    *(uint8_t*)0x7fff001fef91 = t622;
    *(uint64_t*)0x7fff001fef90 = v8896;

    // 0x180a48f4c: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t623;
    *(uint8_t*)0x7fff001fef9e = t624;
    *(uint8_t*)0x7fff001fef9d = t625;
    *(uint8_t*)0x7fff001fef9c = t626;
    *(uint8_t*)0x7fff001fef9b = t627;
    *(uint8_t*)0x7fff001fef9a = t628;
    *(uint8_t*)0x7fff001fef99 = t629;
    *(uint64_t*)0x7fff001fef98 = v8214;

    // 0x180a48fa4: and esi, 0xffffff00
    *(bytes<0>*)<sym> = t630;

    // 0x180a48fad: movzx esi, bl
    *(bytes<0>*)<sym> = t631;
    *(bytes<0>*)<sym> = t632;

    // 0x180a48fb0: or esi, r8d
    *(bytes<0>*)<sym> = t633;

    // 0x180a48fc7: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t634;
    *(uint8_t*)0x7fff001fefb6 = t635;
    *(uint8_t*)0x7fff001fefb5 = t636;
    *(uint8_t*)0x7fff001fefb4 = t637;
    *(uint8_t*)0x7fff001fefb3 = t638;
    *(uint8_t*)0x7fff001fefb2 = t639;
    *(uint8_t*)0x7fff001fefb1 = t640;
    *(uint64_t*)0x7fff001fefb0 = v9061;

    // 0x180a48fe7: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t641;
    *(uint8_t*)0x7fff001fefbe = t642;
    *(uint8_t*)0x7fff001fefbd = t643;
    *(uint8_t*)0x7fff001fefbc = t644;
    *(uint8_t*)0x7fff001fefbb = t645;
    *(uint8_t*)0x7fff001fefba = t646;
    *(uint8_t*)0x7fff001fefb9 = t647;
    *(uint64_t*)0x7fff001fefb8 = v9096;

    // 0x180a4906e: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t648;
    *(uint8_t*)0x7fff001fefde = t649;
    *(uint8_t*)0x7fff001fefdd = t650;
    *(uint8_t*)0x7fff001fefdc = t651;
    *(uint8_t*)0x7fff001fefdb = t652;
    *(uint8_t*)0x7fff001fefda = t653;
    *(uint8_t*)0x7fff001fefd9 = t654;
    *(uint64_t*)0x7fff001fefd8 = v9258;

    // 0x180a490c9: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9359;

    // 0x180a490ed: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v9400;

    // 0x1803e09ab: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x9;
    *(uint64_t*)0x7fff001fee38 = 0x1803e09b0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    *(bytes<0>*)<sym> = t655;

    // 0x1803e09b8: call 0x180018954
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x9;
    *(uint64_t*)0x7fff001feff8 = 0x1803e09bd;

    // 0x180018954: push r15
    *(uint8_t*)0x7fff001feff7 = t656;
    *(uint8_t*)0x7fff001feff6 = t657;
    *(uint8_t*)0x7fff001feff5 = t658;
    *(uint8_t*)0x7fff001feff4 = t659;
    *(uint8_t*)0x7fff001feff3 = t660;
    *(uint8_t*)0x7fff001feff2 = t661;
    *(uint8_t*)0x7fff001feff1 = t662;
    *(uint64_t*)0x7fff001feff0 = v9619;

    // 0x180018956: push r14
    *(uint8_t*)0x7fff001fefef = t663;
    *(uint8_t*)0x7fff001fefee = t664;
    *(uint8_t*)0x7fff001fefed = t665;
    *(uint8_t*)0x7fff001fefec = t666;
    *(uint8_t*)0x7fff001fefeb = t667;
    *(uint8_t*)0x7fff001fefea = t668;
    *(uint8_t*)0x7fff001fefe9 = t669;
    *(uint64_t*)0x7fff001fefe8 = v9623;

    // 0x180018958: push rsi
    *(uint8_t*)0x7fff001fefe7 = t670;
    *(uint8_t*)0x7fff001fefe6 = t671;
    *(uint8_t*)0x7fff001fefe5 = t672;
    *(uint8_t*)0x7fff001fefe4 = t673;
    *(uint8_t*)0x7fff001fefe3 = t674;
    *(uint8_t*)0x7fff001fefe2 = t675;
    *(uint8_t*)0x7fff001fefe1 = t676;
    *(uint64_t*)0x7fff001fefe0 = v9639;

    // 0x180018959: push rdi
    *(uint8_t*)0x7fff001fefdf = t677;
    *(uint8_t*)0x7fff001fefde = t678;
    *(uint8_t*)0x7fff001fefdd = t679;
    *(uint8_t*)0x7fff001fefdc = t680;
    *(uint8_t*)0x7fff001fefdb = t681;
    *(uint8_t*)0x7fff001fefda = t682;
    *(uint8_t*)0x7fff001fefd9 = t683;
    *(uint64_t*)0x7fff001fefd8 = v9597;

    // 0x18001895a: push rbx
    *(uint8_t*)0x7fff001fefd7 = t684;
    *(uint8_t*)0x7fff001fefd6 = t685;
    *(uint8_t*)0x7fff001fefd5 = t686;
    *(uint8_t*)0x7fff001fefd4 = t687;
    *(uint8_t*)0x7fff001fefd3 = t688;
    *(uint8_t*)0x7fff001fefd2 = t689;
    *(uint8_t*)0x7fff001fefd1 = t690;
    *(uint64_t*)0x7fff001fefd0 = v9631;

    // 0x1800189cb: call r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x89;
    *(uint64_t*)0x7fff001fefa8 = 0x1800189ce;

    // 0x56288e07fc889273: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x56288e07fc889275: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x56288e07fc889277: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x56288e07fc889279: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x56288e07fc88927b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x56288e07fc88927d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x56288e07fc88927f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x56288e07fc889281: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x56288e07fc889283: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x56288e07fc889285: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x56288e07fc889287: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x56288e07fc889289: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x56288e07fc88928b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x56288e07fc88928d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x56288e07fc88928f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x56288e07fc889291: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x56288e07fc889293: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x56288e07fc889295: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x56288e07fc889297: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x56288e07fc889299: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x56288e07fc88929b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x56288e07fc88929d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x56288e07fc88929f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x56288e07fc8892a1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x56288e07fc8892a3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x56288e07fc8892a5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x56288e07fc8892a7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x56288e07fc8892a9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x56288e07fc8892ab: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x56288e07fc8892ad: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x56288e07fc8892af: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x56288e07fc8892b1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x56288e07fc8892b3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x56288e07fc8892b5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x56288e07fc8892b7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x56288e07fc8892b9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x56288e07fc8892bb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x56288e07fc8892bd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x56288e07fc8892bf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x56288e07fc8892c1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x56288e07fc8892c3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x56288e07fc8892c5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x56288e07fc8892c7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;
```
