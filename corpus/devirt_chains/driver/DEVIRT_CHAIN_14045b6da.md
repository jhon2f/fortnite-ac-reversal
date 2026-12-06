# Devirtualized pseudocode — chain driver_14045b6da

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045b6da` |
| seed | `0x53f68656965c3e6b` |
| insns_emulated | `3444` |
| expected_insns | `790` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x843e059925cd94a4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 746 |
| raw mem_writes | 6262 |
| stmts after lifting | 1908 |
| constant-only writes before fold | 1061 |
| constant-only writes after fold  | 1061 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 496 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.37 |

## Final register state (meta.final_regs)

```
   rax = 0x843e059925cd8064
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x843e059925cd94a6
```

## CSE common sub-expressions

```
    t1 = (v4865 ^ v4861)
    t2 = (v4867 * v4861)
    t3 = (v4878 >> 0x3c)
    t4 = (v4887 >> 0x20)
    t5 = (v4889 >> (zext<64>(extract<7:0>(v4880)) & 0x3f))
    t6 = (v4896 ^ v4874)
    t7 = (v4913 * v4861)
    t8 = (v4926 ^ v4924)
    t9 = (v4928 * v4924)
   t10 = (v4939 >> 0x3c)
   t11 = (v4948 >> 0x20)
   t12 = (v4950 >> (zext<64>(extract<7:0>(v4941)) & 0x3f))
   t13 = (v4957 ^ v4935)
   t14 = (v4964 * v4924)
   t15 = (v4920 ^ v4971)
   t16 = (v4984 ^ v4982)
   t17 = (v4986 * v4982)
   t18 = (v4997 >> 0x3c)
   t19 = (v5006 >> 0x20)
   t20 = (v5008 >> (zext<64>(extract<7:0>(v4999)) & 0x3f))
   t21 = (v5022 ^ v4975)
   t22 = (v5015 ^ v4993)
   t23 = (v5044 * v4982)
   t24 = (v5051 ^ v4971)
   t25 = (v5064 ^ v5062)
   t26 = (v5066 * v5062)
   t27 = (v5077 >> 0x3c)
   t28 = (v5086 >> 0x20)
   t29 = (v5088 >> (zext<64>(extract<7:0>(v5079)) & 0x3f))
   t30 = (v5102 ^ v5055)
   t31 = (v5095 ^ v5073)
   t32 = (v5124 * v5062)
   t33 = (v5131 ^ v4971)
   t34 = (v5142 ^ v5135)
   t35 = (v5227 | v5031)
   t36 = (v5229 | v5151)
   t37 = concat(0x0, ((v5248 == 1) ? 0x1 : 0x0))
   t38 = (v4863 ^ v5254)
   t39 = (v5256 * v5254)
   t40 = (v5267 >> 0x3c)
   t41 = (v5276 >> 0x20)
   t42 = (v5278 >> (zext<64>(extract<7:0>(v5269)) & 0x3f))
   t43 = zext<?>(v5292)
   t44 = (v5285 ^ v5263)
   t45 = (v5313 * v5254)
   t46 = (v5320 ^ v4971)
   t47 = (v5324 - v5192)
   t48 = (v5331 - v5223)
   t49 = (v5349 ^ v5347)
   t50 = (v5351 * v5347)
   t51 = (v5362 >> 0x3c)
   t52 = (v5371 >> 0x20)
   t53 = (v5373 >> (zext<64>(extract<7:0>(v5364)) & 0x3f))
   t54 = (v5387 + v5339)
   t55 = (v5389 * v5300)
   t56 = (v5397 + v5223)
   t57 = (v5401 + v5192)
   t58 = (v5422 - v5414)
   t59 = (v5380 ^ v5358)
   t60 = (v5432 * v5347)
   t61 = (v3705 ^ v5443)
   t62 = (v5447 * v5443)
   t63 = (v5458 >> 0x3c)
   t64 = (v5467 >> 0x20)
   t65 = (v5469 >> (zext<64>(extract<7:0>(v5460)) & 0x3f))
   t66 = (v5476 ^ v5454)
   t67 = (v5483 * v5443)
   t68 = (v5439 ^ v5490)
   t69 = (v5503 ^ v5501)
   t70 = (v5505 * v5501)
   t71 = (v5516 >> 0x3c)
   t72 = (v5525 >> 0x20)
   t73 = (v5527 >> (zext<64>(extract<7:0>(v5518)) & 0x3f))
   t74 = (v5541 ^ v5494)
   t75 = (v5534 ^ v5512)
   t76 = (v5550 * v5501)
   t77 = (v5557 ^ v5490)
   t78 = (v5568 ^ v5561)
   t79 = (v5570 | v5543)
   t80 = concat(extract<63:8>(v5561), ((v5612 == 1) ? 0x1 : 0x0))
   t81 = (v5618 ^ v5616)
   t82 = (v5631 * v5616)
   t83 = (v5642 >> 0x3c)
   t84 = (v5651 >> 0x20)
   t85 = (v5653 >> (zext<64>(extract<7:0>(v5644)) & 0x3f))
   t86 = concat(extract<63:8>(v5561), (((v5612 == 1) ? 0x1 : 0x0) & 0x1))
   t87 = (v5660 ^ v5638)
   t88 = (v5674 * v5616)
   t89 = (v5681 ^ v5490)
   t90 = concat(0x0, ((v5700 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v5747)
   t92 = zext<?>(v5750)
   t93 = (v5445 ^ v5760)
   t94 = (v5762 * v5760)
   t95 = (v5773 >> 0x3c)
   t96 = (v5782 >> 0x20)
   t97 = (v5784 >> (zext<64>(extract<7:0>(v5775)) & 0x3f))
   t98 = (v5791 ^ v5769)
   t99 = (v5798 * v5760)
  t100 = (v5805 ^ v5490)
  t101 = (v5809 - v5192)
  t102 = (v5816 - v5223)
  t103 = (v5824 - v5397)
  t104 = (v5832 - v5603)
  t105 = (v5848 + v5840)
  t106 = (v5866 + v5401)
  t107 = (v5874 + v5603)
  t108 = (v5890 + v5882)
  t109 = (v5850 * v5758)
  t110 = (v5892 + v5902)
  t111 = -(v5937)
  t112 = (v5947 | v5962)
  t113 = (v5939 * v5964)
  t114 = (v5971 + v5937)
  t115 = (v5985 - v5987)
  t116 = (v5989 * v5964)
  t117 = (v5997 + v5987)
  t118 = (v6009 | v5210)
  t119 = (v6048 | v6011)
  t120 = (v6055 | v5949)
  t121 = (v6031 * v6062)
  t122 = (v6096 * v6062)
  t123 = (v6120 * v5964)
  t124 = (v6142 | v5104)
  t125 = (v5983 - v6155)
  t126 = concat(extract<63:8>(v6132), 0x0)
  t127 = (v6144 | v5024)
  t128 = concat(extract<63:8>(v6224), ((v6181 == 0) ? 0x1 : 0x0))
  t129 = concat(extract<63:8>(v6224), (((v6181 == 0) ? 0x1 : 0x0) & 0x94))
  t130 = zext<?>(v6276)
  t131 = (v6277 | v5964)
  t132 = (v6279 * v6165)
  t133 = (v6286 + v6155)
  t134 = (v6313 * v6062)
  t135 = (v6348 * v6062)
  t136 = -(v6379)
  t137 = (v6381 * v5964)
  t138 = (v6389 + v6379)
  t139 = (v6579 * v6011)
  t140 = (v6573 - v6587)
  t141 = (v6599 + v6591)
  t142 = (v6591 - v6609)
  t143 = (v6623 + v6621)
  t144 = (v6625 * v5900)
  t145 = (v6637 + v6587)
  t146 = (v6645 + v6609)
  t147 = (v6653 + v6633)
  t148 = (v6669 + v6661)
  t149 = (v6671 + v5906)
  t150 = extract<63:56>(v2048)
  t151 = extract<55:48>(v2048)
  t152 = extract<47:40>(v2048)
  t153 = extract<39:32>(v2048)
  t154 = extract<31:24>(v2048)
  t155 = extract<23:16>(v2048)
  t156 = extract<15:8>(v2048)
  t157 = extract<63:56>(v2050)
  t158 = extract<55:48>(v2050)
  t159 = extract<47:40>(v2050)
  t160 = extract<39:32>(v2050)
  t161 = extract<31:24>(v2050)
  t162 = extract<23:16>(v2050)
  t163 = extract<15:8>(v2050)
  t164 = extract<63:56>(v2054)
  t165 = extract<55:48>(v2054)
  t166 = extract<47:40>(v2054)
  t167 = extract<39:32>(v2054)
  t168 = extract<31:24>(v2054)
  t169 = extract<23:16>(v2054)
  t170 = extract<15:8>(v2054)
  t171 = extract<63:56>(v2058)
  t172 = extract<55:48>(v2058)
  t173 = extract<47:40>(v2058)
  t174 = extract<39:32>(v2058)
  t175 = extract<31:24>(v2058)
  t176 = extract<23:16>(v2058)
  t177 = extract<15:8>(v2058)
  t178 = extract<63:56>(v2056)
  t179 = extract<55:48>(v2056)
  t180 = extract<47:40>(v2056)
  t181 = extract<39:32>(v2056)
  t182 = extract<31:24>(v2056)
  t183 = extract<23:16>(v2056)
  t184 = extract<15:8>(v2056)
  t185 = extract<63:56>(v2051)
  t186 = extract<55:48>(v2051)
  t187 = extract<47:40>(v2051)
  t188 = extract<39:32>(v2051)
  t189 = extract<31:24>(v2051)
  t190 = extract<23:16>(v2051)
  t191 = extract<15:8>(v2051)
  t192 = extract<63:56>(v2053)
  t193 = extract<55:48>(v2053)
  t194 = extract<47:40>(v2053)
  t195 = extract<39:32>(v2053)
  t196 = extract<31:24>(v2053)
  t197 = extract<23:16>(v2053)
  t198 = extract<15:8>(v2053)
  t199 = extract<63:56>(v2055)
  t200 = extract<55:48>(v2055)
  t201 = extract<47:40>(v2055)
  t202 = extract<39:32>(v2055)
  t203 = extract<31:24>(v2055)
  t204 = extract<23:16>(v2055)
  t205 = extract<15:8>(v2055)
  t206 = extract<63:56>(v2057)
  t207 = extract<55:48>(v2057)
  t208 = extract<47:40>(v2057)
  t209 = extract<39:32>(v2057)
  t210 = extract<31:24>(v2057)
  t211 = extract<23:16>(v2057)
  t212 = extract<15:8>(v2057)
  t213 = extract<63:56>(v2403)
  t214 = extract<55:48>(v2403)
  t215 = extract<47:40>(v2403)
  t216 = extract<39:32>(v2403)
  t217 = extract<31:24>(v2403)
  t218 = extract<23:16>(v2403)
  t219 = extract<15:8>(v2403)
  t220 = extract<63:56>(v2059)
  t221 = extract<55:48>(v2059)
  t222 = extract<47:40>(v2059)
  t223 = extract<39:32>(v2059)
  t224 = extract<31:24>(v2059)
  t225 = extract<23:16>(v2059)
  t226 = extract<15:8>(v2059)
  t227 = extract<63:56>(v2049)
  t228 = extract<55:48>(v2049)
  t229 = extract<47:40>(v2049)
  t230 = extract<39:32>(v2049)
  t231 = extract<31:24>(v2049)
  t232 = extract<23:16>(v2049)
  t233 = extract<15:8>(v2049)
  t234 = extract<63:56>(v3627)
  t235 = extract<55:48>(v3627)
  t236 = extract<47:40>(v3627)
  t237 = extract<39:32>(v3627)
  t238 = extract<31:24>(v3627)
  t239 = extract<23:16>(v3627)
  t240 = extract<15:8>(v3627)
  t241 = extract<63:56>(v3640)
  t242 = extract<55:48>(v3640)
  t243 = extract<47:40>(v3640)
  t244 = extract<39:32>(v3640)
  t245 = extract<31:24>(v3640)
  t246 = extract<23:16>(v3640)
  t247 = extract<15:8>(v3640)
  t248 = extract<63:56>(v3653)
  t249 = extract<55:48>(v3653)
  t250 = extract<47:40>(v3653)
  t251 = extract<39:32>(v3653)
  t252 = extract<31:24>(v3653)
  t253 = extract<23:16>(v3653)
  t254 = extract<15:8>(v3653)
  t255 = extract<63:56>(v3666)
  t256 = extract<55:48>(v3666)
  t257 = extract<47:40>(v3666)
  t258 = extract<39:32>(v3666)
  t259 = extract<31:24>(v3666)
  t260 = extract<23:16>(v3666)
  t261 = extract<15:8>(v3666)
  t262 = extract<63:56>(v3679)
  t263 = extract<55:48>(v3679)
  t264 = extract<47:40>(v3679)
  t265 = extract<39:32>(v3679)
  t266 = extract<31:24>(v3679)
  t267 = extract<23:16>(v3679)
  t268 = extract<15:8>(v3679)
  t269 = extract<63:56>(v3692)
  t270 = extract<55:48>(v3692)
  t271 = extract<47:40>(v3692)
  t272 = extract<39:32>(v3692)
  t273 = extract<31:24>(v3692)
  t274 = extract<23:16>(v3692)
  t275 = extract<15:8>(v3692)
  t276 = extract<63:56>(v3707)
  t277 = extract<55:48>(v3707)
  t278 = extract<47:40>(v3707)
  t279 = extract<39:32>(v3707)
  t280 = extract<31:24>(v3707)
  t281 = extract<23:16>(v3707)
  t282 = extract<15:8>(v3707)
  t283 = extract<63:56>(v5024)
  t284 = extract<55:48>(v5024)
  t285 = extract<47:40>(v5024)
  t286 = extract<39:32>(v5024)
  t287 = extract<31:24>(v5024)
  t288 = extract<23:16>(v5024)
  t289 = extract<15:8>(v5024)
  t290 = extract<63:56>(v5104)
  t291 = extract<55:48>(v5104)
  t292 = extract<47:40>(v5104)
  t293 = extract<39:32>(v5104)
  t294 = extract<31:24>(v5104)
  t295 = extract<23:16>(v5104)
  t296 = extract<15:8>(v5104)
  t297 = extract<63:56>(v5144)
  t298 = extract<55:48>(v5144)
  t299 = extract<47:40>(v5144)
  t300 = extract<39:32>(v5144)
  t301 = extract<31:24>(v5144)
  t302 = extract<23:16>(v5144)
  t303 = extract<15:8>(v5144)
  t304 = (extract<31:0>(v5252) & 0x1)
  t305 = extract<63:56>(v5293)
  t306 = extract<55:48>(v5293)
  t307 = extract<47:40>(v5293)
  t308 = extract<39:32>(v5293)
  t309 = extract<31:24>(v5292)
  t310 = extract<23:16>(v5292)
  t311 = extract<15:8>(v5292)
  t312 = extract<63:56>(v5401)
  t313 = extract<55:48>(v5401)
  t314 = extract<47:40>(v5401)
  t315 = extract<39:32>(v5401)
  t316 = extract<31:24>(v5401)
  t317 = extract<23:16>(v5401)
  t318 = extract<15:8>(v5401)
  t319 = extract<63:56>(v5445)
  t320 = extract<55:48>(v5445)
  t321 = extract<47:40>(v5445)
  t322 = extract<39:32>(v5445)
  t323 = extract<31:24>(v5445)
  t324 = extract<23:16>(v5445)
  t325 = extract<15:8>(v5445)
  t326 = (v5685 - v5692)
  t327 = (((v5612 == 1) ? 0x1 : 0x0) & 0x1)
  t328 = zext<?>(v5746)
  t329 = (extract<31:0>(v5744) & v5747)
  t330 = extract<63:56>(v5900)
  t331 = extract<55:48>(v5900)
  t332 = extract<47:40>(v5900)
  t333 = extract<39:32>(v5900)
  t334 = extract<31:24>(v5750)
  t335 = extract<23:16>(v5750)
  t336 = extract<15:8>(v5750)
  t337 = extract<63:56>(v6011)
  t338 = extract<55:48>(v6011)
  t339 = extract<47:40>(v6011)
  t340 = extract<39:32>(v6011)
  t341 = extract<31:24>(v6011)
  t342 = extract<23:16>(v6011)
  t343 = extract<15:8>(v6011)
  t344 = extract<63:56>(v6073)
  t345 = extract<55:48>(v6073)
  t346 = extract<47:40>(v6073)
  t347 = extract<39:32>(v6073)
  t348 = extract<31:24>(v6073)
  t349 = extract<23:16>(v6073)
  t350 = extract<15:8>(v6073)
  t351 = extract<63:56>(v5906)
  t352 = extract<55:48>(v5906)
  t353 = extract<47:40>(v5906)
  t354 = extract<39:32>(v5906)
  t355 = extract<31:24>(v5906)
  t356 = extract<23:16>(v5906)
  t357 = extract<15:8>(v5906)
  t358 = extract<63:56>(v5975)
  t359 = extract<55:48>(v5975)
  t360 = extract<47:40>(v5975)
  t361 = extract<39:32>(v5975)
  t362 = extract<31:24>(v5975)
  t363 = extract<23:16>(v5975)
  t364 = extract<15:8>(v5975)
  t365 = extract<63:56>(v6001)
  t366 = extract<55:48>(v6001)
  t367 = extract<47:40>(v6001)
  t368 = extract<39:32>(v6001)
  t369 = extract<31:24>(v6001)
  t370 = extract<23:16>(v6001)
  t371 = extract<15:8>(v6001)
  t372 = extract<63:56>(v6224)
  t373 = extract<55:48>(v6224)
  t374 = extract<47:40>(v6224)
  t375 = extract<39:32>(v6224)
  t376 = extract<31:24>(v6224)
  t377 = extract<23:16>(v6224)
  t378 = extract<15:8>(v6224)
  t379 = extract<63:56>(v6108)
  t380 = extract<55:48>(v6108)
  t381 = extract<47:40>(v6108)
  t382 = extract<39:32>(v6108)
  t383 = extract<31:24>(v6108)
  t384 = extract<23:16>(v6108)
  t385 = extract<15:8>(v6108)
  t386 = extract<63:56>(v6140)
  t387 = extract<55:48>(v6140)
  t388 = extract<47:40>(v6140)
  t389 = extract<39:32>(v6140)
  t390 = extract<31:24>(v6140)
  t391 = extract<23:16>(v6140)
  t392 = extract<15:8>(v6140)
  t393 = (((v6181 == 0) ? 0x1 : 0x0) & 0x94)
  t394 = zext<?>(v6275)
  t395 = extract<63:56>(v6290)
  t396 = extract<55:48>(v6290)
  t397 = extract<47:40>(v6290)
  t398 = extract<39:32>(v6290)
  t399 = extract<31:24>(v6290)
  t400 = extract<23:16>(v6290)
  t401 = extract<15:8>(v6290)
  t402 = extract<63:56>(v6325)
  t403 = extract<55:48>(v6325)
  t404 = extract<47:40>(v6325)
  t405 = extract<39:32>(v6325)
  t406 = extract<31:24>(v6325)
  t407 = extract<23:16>(v6325)
  t408 = extract<15:8>(v6325)
  t409 = extract<63:56>(v6360)
  t410 = extract<55:48>(v6360)
  t411 = extract<47:40>(v6360)
  t412 = extract<39:32>(v6360)
  t413 = extract<31:24>(v6360)
  t414 = extract<23:16>(v6360)
  t415 = extract<15:8>(v6360)
  t416 = extract<63:56>(v6393)
  t417 = extract<55:48>(v6393)
  t418 = extract<47:40>(v6393)
  t419 = extract<39:32>(v6393)
  t420 = extract<31:24>(v6393)
  t421 = extract<23:16>(v6393)
  t422 = extract<15:8>(v6393)
  t423 = extract<7:0>(v6745)
  t424 = (0x2 * extract<7:0>(v6745))
  t425 = (0x3 * extract<7:0>(v6745))
  t426 = (0x4 * extract<7:0>(v6745))
  t427 = (0x5 * extract<7:0>(v6745))
  t428 = (0x6 * extract<7:0>(v6745))
  t429 = (0x7 * extract<7:0>(v6745))
  t430 = (0x8 * extract<7:0>(v6745))
  t431 = (0x9 * extract<7:0>(v6745))
  t432 = (0xa * extract<7:0>(v6745))
  t433 = (0xb * extract<7:0>(v6745))
  t434 = (0xc * extract<7:0>(v6745))
  t435 = (0xd * extract<7:0>(v6745))
  t436 = (0xe * extract<7:0>(v6745))
  t437 = (0xf * extract<7:0>(v6745))
  t438 = (0x10 * extract<7:0>(v6745))
  t439 = (0x11 * extract<7:0>(v6745))
  t440 = (0x12 * extract<7:0>(v6745))
  t441 = (0x13 * extract<7:0>(v6745))
  t442 = (0x14 * extract<7:0>(v6745))
  t443 = (0x15 * extract<7:0>(v6745))
  t444 = (0x16 * extract<7:0>(v6745))
  t445 = (0x17 * extract<7:0>(v6745))
  t446 = (0x18 * extract<7:0>(v6745))
  t447 = (0x19 * extract<7:0>(v6745))
  t448 = (0x1a * extract<7:0>(v6745))
  t449 = (0x1b * extract<7:0>(v6745))
  t450 = (0x1c * extract<7:0>(v6745))
  t451 = (0x1d * extract<7:0>(v6745))
  t452 = (0x1e * extract<7:0>(v6745))
  t453 = (0x1f * extract<7:0>(v6745))
  t454 = (0x20 * extract<7:0>(v6745))
  t455 = (0x21 * extract<7:0>(v6745))
  t456 = (0x22 * extract<7:0>(v6745))
  t457 = (0x23 * extract<7:0>(v6745))
  t458 = (0x24 * extract<7:0>(v6745))
  t459 = (0x25 * extract<7:0>(v6745))
  t460 = (0x26 * extract<7:0>(v6745))
  t461 = (0x27 * extract<7:0>(v6745))
  t462 = (0x28 * extract<7:0>(v6745))
  t463 = (0x29 * extract<7:0>(v6745))
  t464 = (0x2a * extract<7:0>(v6745))
  t465 = (0x2b * extract<7:0>(v6745))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141eb7384: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142279a7e: mov rbp, rsp
    rbp = v2783;

    // 0x142279a88: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x142279a90: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142279a9f: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x142279ac6: mov r8, rdx
    r8 = v2848;

    // 0x142279aec: imul rdx, r8
    rdx = v2887;

    // 0x142279af0: mov r11, r8
    r11 = v2850;

    // 0x142279b1b: mov rdi, rsi
    rdi = v2943;

    // 0x142279b33: mov rax, rsi
    rax = v2960;

    // 0x142279b46: imul rcx, rdi
    rcx = v2999;

    // 0x142279b5d: mov r8, rdi
    r8 = v3028;

    // 0x142279b84: imul rdi, r8
    rdi = v3070;

    // 0x142279bbf: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x142279bcb: mov rax, r9
    rax = v3153;

    // 0x142279bfb: add r9, rcx
    r9 = v3177;

    // 0x142279bfe: imul rdi, r11
    rdi = v3145;

    // 0x142279c2e: mov r13, r9
    r13 = v3196;

    // 0x142279c35: mov r11, r9
    r11 = v3196;

    // 0x142279c77: mov rcx, r9
    rcx = v3196;

    // 0x142279ce9: mov rax, rcx
    rax = v3544;

    // 0x142279d09: imul rcx, qword ptr [rbp - 0x28]
    rcx = v3582;

    // 0x142279d11: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2673;

    // 0x142279d15: mov r15, qword ptr [rcx]
    r15 = v2710;

    // 0x142279d1f: mov rdi, qword ptr [rcx + 8]
    rdi = v2048;

    // 0x142279d2a: mov rdi, qword ptr [rcx + 0x30]
    rdi = v2050;

    // 0x142279d35: mov rdi, qword ptr [rcx + 0x50]
    rdi = v2054;

    // 0x142279d3d: mov rdi, qword ptr [rcx + 0x88]
    rdi = v2058;

    // 0x142279d48: mov rdi, qword ptr [rcx + 0x100]
    rdi = v2055;

    // 0x142279d56: mov rdi, qword ptr [rcx + 0x150]
    rdi = v2403;

    // 0x142279d64: mov r12, qword ptr [rcx + 0x158]
    r12 = v2059;

    // 0x142279d6b: mov rdi, qword ptr [rcx + 0x170]
    rdi = v2049;

    // 0x142279d79: mov rcx, qword ptr [rcx + 0x198]
    rcx = v2729;

    // 0x142279d9f: mov r11, qword ptr [rbp - 0x40]
    r11 = v2820;

    // 0x142279da6: mov rcx, rsi
    rcx = v2960;

    // 0x142279db9: mov r14, qword ptr [rbp - 0x18]
    r14 = v2850;

    // 0x142279dbd: imul rdx, r14
    rdx = v3769;

    // 0x142279dc1: mov r8, qword ptr [rbp - 0x20]
    r8 = v2805;

    // 0x142279de6: mov rax, rsi
    rax = v2960;

    // 0x142279df9: imul rcx, r14
    rcx = v3826;

    // 0x142279e14: mov rax, rsi
    rax = v2960;

    // 0x142279e27: imul rcx, r14
    rcx = v3886;

    // 0x142279e42: mov rax, rsi
    rax = v2960;

    // 0x142279e55: imul rcx, r14
    rcx = v3946;

    // 0x142279e86: imul rax, r14
    rax = v4004;

    // 0x142279e9e: mov rsi, r10
    rsi = v3803;

    // 0x142279ea1: xor rsi, rax
    rsi = v4043;

    // 0x142279ea8: mov rcx, rsi
    rcx = v4054;

    // 0x142279eaf: mov rdx, rsi
    rdx = v4054;

    // 0x142279ec3: mov r8, r10
    r8 = v3803;

    // 0x142279ec6: xor r8, rdi
    r8 = v4083;

    // 0x142279ecd: mov rcx, r8
    rcx = v4094;

    // 0x142279ed4: mov r9, r8
    r9 = v4094;

    // 0x142279f06: mov rdi, r10
    rdi = v3803;

    // 0x142279f09: xor rdi, rsi
    rdi = v4162;

    // 0x142279f10: mov rcx, rdi
    rcx = v4173;

    // 0x142279f17: mov r8, rdi
    r8 = v4173;

    // 0x142279f42: mov r8, r10
    r8 = v3803;

    // 0x142279f4c: xor r8, rdi
    r8 = v4229;

    // 0x142279f53: mov rcx, r8
    rcx = v4251;

    // 0x142279f5a: mov r9, r8
    r9 = v4251;

    // 0x142279f8e: mov r8, r10
    r8 = v3803;

    // 0x142279f91: xor r8, rsi
    r8 = v4323;

    // 0x142279f98: mov rcx, r8
    rcx = v4334;

    // 0x142279f9f: mov r9, r8
    r9 = v4334;

    // 0x142279fcf: mov r8, qword ptr [rbp - 0x68]
    r8 = v3153;

    // 0x142279fd3: mov r9, r8
    r9 = v4402;

    // 0x142279fd6: xor r9, rsi
    r9 = v4400;

    // 0x142279fdd: mov rcx, r9
    rcx = v4413;

    // 0x142279fe4: mov rdx, r9
    rdx = v4413;

    // 0x14227a005: mov rdi, r8
    rdi = v4402;

    // 0x14227a008: mov r13, r8
    r13 = v4402;

    // 0x14227a00b: xor rdi, rsi
    rdi = v4464;

    // 0x14227a012: mov rcx, rdi
    rcx = v4477;

    // 0x14227a019: mov rax, rdi
    rax = v4477;

    // 0x14227a037: mov rdi, r8
    rdi = v4402;

    // 0x14227a03a: xor rdi, rsi
    rdi = v4524;

    // 0x14227a041: mov rcx, rdi
    rcx = v4535;

    // 0x14227a048: mov r9, rdi
    r9 = v4535;

    // 0x14227a076: mov r8, r11
    r8 = v3748;

    // 0x14227a08d: sub r10, rbx
    r10 = v4622;

    // 0x14227a097: imul r10, rsi
    r10 = v4632;

    // 0x14227a0ab: mov r9, r13
    r9 = v4468;

    // 0x14227a0ae: xor r9, rsi
    r9 = v4653;

    // 0x14227a0b5: mov rcx, r9
    rcx = v4664;

    // 0x14227a0bc: mov r11, r9
    r11 = v4664;

    // 0x14227a0e5: mov r11, rdx
    r11 = v4735;

    // 0x14227a0f6: mov r9, r13
    r9 = v4468;

    // 0x14227a0f9: xor r9, rsi
    r9 = v4741;

    // 0x14227a100: mov rcx, r9
    rcx = v4752;

    // 0x14227a107: mov rdi, r9
    rdi = v4752;

    // 0x14227a10e: shr rdi, cl
    rdi = v4767;

    // 0x14227a114: mov r13, r11
    r13 = v4781;

    // 0x14227a12c: lea rax, [rbx + r15]
    rax = v3614;

    // 0x14227a134: add rbx, r10
    rbx = v4640;

    // 0x14227a137: mov rax, rdi
    rax = v4812;

    // 0x14227a147: mov r15, qword ptr [rbp - 0x60]
    r15 = v3666;

    // 0x14227a14b: mov r9, r15
    r9 = v4863;

    // 0x14227a14e: xor r9, rsi
    r9 = t1;

    // 0x14227a151: imul r9, rsi
    r9 = t2;

    // 0x14227a155: mov rcx, r9
    rcx = v4874;

    // 0x14227a158: shr rcx, 0x3c
    rcx = t3;

    // 0x14227a15c: mov rdx, r9
    rdx = v4874;

    // 0x14227a15f: shr rdx, 0x20
    rdx = t4;

    // 0x14227a163: shr rdx, cl
    rdx = t5;

    // 0x14227a173: xor rdx, r9
    rdx = t6;

    // 0x14227a176: imul rdx, rsi
    rdx = t7;

    // 0x14227a184: mov r9, r15
    r9 = v4863;

    // 0x14227a187: xor r9, rsi
    r9 = t8;

    // 0x14227a18a: imul r9, rsi
    r9 = t9;

    // 0x14227a18e: mov rcx, r9
    rcx = v4935;

    // 0x14227a191: shr rcx, 0x3c
    rcx = t10;

    // 0x14227a195: mov rax, r9
    rax = v4935;

    // 0x14227a198: shr rax, 0x20
    rax = t11;

    // 0x14227a19c: shr rax, cl
    rax = t12;

    // 0x14227a19f: xor rax, r9
    rax = t13;

    // 0x14227a1a2: imul rax, rsi
    rax = t14;

    // 0x14227a1a6: xor rdx, rax
    rdx = t15;

    // 0x14227a1b3: mov r11, r15
    r11 = v4863;

    // 0x14227a1b6: xor r11, r9
    r11 = t16;

    // 0x14227a1b9: imul r11, r9
    r11 = t17;

    // 0x14227a1bd: mov rcx, r11
    rcx = v4993;

    // 0x14227a1c0: shr rcx, 0x3c
    rcx = t18;

    // 0x14227a1c4: mov rsi, r11
    rsi = v4993;

    // 0x14227a1c7: shr rsi, 0x20
    rsi = t19;

    // 0x14227a1cb: shr rsi, cl
    rsi = t20;

    // 0x14227a1d8: xor rcx, rdx
    rcx = t21;

    // 0x14227a1db: mov r14, rcx
    r14 = v5024;

    // 0x14227a1e5: xor rsi, r11
    rsi = t22;

    // 0x14227a1e8: imul rsi, r9
    rsi = t23;

    // 0x14227a1ec: xor rsi, rax
    rsi = t24;

    // 0x14227a1f9: mov r9, r15
    r9 = v4863;

    // 0x14227a1fc: xor r9, rdx
    r9 = t25;

    // 0x14227a1ff: imul r9, rdx
    r9 = t26;

    // 0x14227a203: mov rcx, r9
    rcx = v5073;

    // 0x14227a206: shr rcx, 0x3c
    rcx = t27;

    // 0x14227a20a: mov r11, r9
    r11 = v5073;

    // 0x14227a20d: shr r11, 0x20
    r11 = t28;

    // 0x14227a211: shr r11, cl
    r11 = t29;

    // 0x14227a21e: xor rcx, rsi
    rcx = t30;

    // 0x14227a221: mov rsi, rcx
    rsi = v5104;

    // 0x14227a22b: xor r11, r9
    r11 = t31;

    // 0x14227a22e: imul r11, rdx
    r11 = t32;

    // 0x14227a232: xor r11, rax
    r11 = t33;

    // 0x14227a23f: xor rcx, r11
    rcx = t34;

    // 0x14227a242: mov r11, rcx
    r11 = v5144;

    // 0x14227a24c: mov rdx, rdi
    rdx = v4905;

    // 0x14227a25a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2943;

    // 0x14227a263: add rbx, rdx
    rbx = v4843;

    // 0x14227a27d: imul r13, rcx
    r13 = v5202;

    // 0x14227a281: mov rcx, rsi
    rcx = v5111;

    // 0x14227a284: or rcx, r14
    rcx = t35;

    // 0x14227a289: or rcx, r11
    rcx = t36;

    // 0x14227a28c: sete dl
    rdx = t37;

    // 0x14227a28f: mov r8, rdx
    r8 = v5250;

    // 0x14227a29c: xor r15, rdx
    r15 = t38;

    // 0x14227a29f: imul r15, rdx
    r15 = t39;

    // 0x14227a2a3: mov rcx, r15
    rcx = v5263;

    // 0x14227a2a6: shr rcx, 0x3c
    rcx = t40;

    // 0x14227a2aa: mov rsi, r15
    rsi = v5263;

    // 0x14227a2ad: shr rsi, 0x20
    rsi = t41;

    // 0x14227a2b1: shr rsi, cl
    rsi = t42;

    // 0x14227a2b4: and r8d, edi
    r8 = t43;

    // 0x14227a2b7: mov rdi, r8
    rdi = v5293;

    // 0x14227a2be: xor rsi, r15
    rsi = t44;

    // 0x14227a2c1: imul rsi, rdx
    rsi = t45;

    // 0x14227a2c5: xor rsi, rax
    rsi = t46;

    // 0x14227a2c8: sub rsi, rbx
    rsi = t47;

    // 0x14227a2cb: sub rsi, r13
    rsi = t48;

    // 0x14227a2d8: mov r14, r12
    r14 = v3705;

    // 0x14227a2db: xor r14, rax
    r14 = t49;

    // 0x14227a2de: imul r14, rax
    r14 = t50;

    // 0x14227a2e2: mov rcx, r14
    rcx = v5358;

    // 0x14227a2e5: shr rcx, 0x3c
    rcx = t51;

    // 0x14227a2e9: mov r11, r14
    r11 = v5358;

    // 0x14227a2ec: shr r11, 0x20
    r11 = t52;

    // 0x14227a2f0: shr r11, cl
    r11 = t53;

    // 0x14227a2fd: add r8, rsi
    r8 = t54;

    // 0x14227a300: imul r8, rdi
    r8 = t55;

    // 0x14227a304: lea rcx, [r8 + r13]
    rcx = t56;

    // 0x14227a30c: add rcx, rbx
    rcx = t57;

    // 0x14227a319: sub r9, rcx
    r9 = t58;

    // 0x14227a31c: xor r11, r14
    r11 = t59;

    // 0x14227a31f: imul r11, rax
    r11 = t60;

    // 0x14227a32d: mov rdi, r12
    rdi = v3705;

    // 0x14227a330: xor r12, r14
    r12 = t61;

    // 0x14227a333: imul r12, r14
    r12 = t62;

    // 0x14227a337: mov rcx, r12
    rcx = v5454;

    // 0x14227a33a: shr rcx, 0x3c
    rcx = t63;

    // 0x14227a33e: mov rdx, r12
    rdx = v5454;

    // 0x14227a341: shr rdx, 0x20
    rdx = t64;

    // 0x14227a345: shr rdx, cl
    rdx = t65;

    // 0x14227a348: xor rdx, r12
    rdx = t66;

    // 0x14227a34b: imul rdx, r14
    rdx = t67;

    // 0x14227a34f: xor r11, rdx
    r11 = t68;

    // 0x14227a35c: mov rax, rdi
    rax = v5445;

    // 0x14227a35f: xor rax, r14
    rax = t69;

    // 0x14227a362: imul rax, r14
    rax = t70;

    // 0x14227a366: mov rcx, rax
    rcx = v5512;

    // 0x14227a369: shr rcx, 0x3c
    rcx = t71;

    // 0x14227a36d: mov r12, rax
    r12 = v5512;

    // 0x14227a370: shr r12, 0x20
    r12 = t72;

    // 0x14227a374: shr r12, cl
    r12 = t73;

    // 0x14227a381: xor rcx, r11
    rcx = t74;

    // 0x14227a384: xor r12, rax
    r12 = t75;

    // 0x14227a387: imul r12, r14
    r12 = t76;

    // 0x14227a38b: xor r12, rdx
    r12 = t77;

    // 0x14227a398: xor rax, r12
    rax = t78;

    // 0x14227a39b: mov r15, qword ptr [rbp - 0x40]
    r15 = v2820;

    // 0x14227a3a2: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3028;

    // 0x14227a3b1: imul r9, r11
    r9 = v5424;

    // 0x14227a3b5: or rax, rcx
    rax = t79;

    // 0x14227a3b8: sete r12b
    r12 = t80;

    // 0x14227a3c6: mov r11, rdi
    r11 = v5445;

    // 0x14227a3cd: xor r11, rax
    r11 = t81;

    // 0x14227a3d0: imul r11, rax
    r11 = t82;

    // 0x14227a3d4: mov rcx, r11
    rcx = v5638;

    // 0x14227a3d7: shr rcx, 0x3c
    rcx = t83;

    // 0x14227a3db: mov r14, r11
    r14 = v5638;

    // 0x14227a3de: shr r14, 0x20
    r14 = t84;

    // 0x14227a3e2: shr r14, cl
    r14 = t85;

    // 0x14227a3e5: and r12b, sil
    r12 = t86;

    // 0x14227a3e8: xor r14, r11
    r14 = t87;

    // 0x14227a3eb: imul r14, rax
    r14 = t88;

    // 0x14227a3ef: xor r14, rdx
    r14 = t89;

    // 0x14227a409: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3846;

    // 0x14227a41f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3906;

    // 0x14227a435: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3966;

    // 0x14227a445: sete cl
    rcx = t90;

    // 0x14227a448: movzx eax, r12b
    rax = t91;

    // 0x14227a44c: and ecx, eax
    rcx = t92;

    // 0x14227a44e: mov r11, rcx
    r11 = v5751;

    // 0x14227a45b: xor rdi, rsi
    rdi = t93;

    // 0x14227a45e: imul rdi, rsi
    rdi = t94;

    // 0x14227a462: mov rcx, rdi
    rcx = v5769;

    // 0x14227a465: shr rcx, 0x3c
    rcx = t95;

    // 0x14227a469: mov r12, rdi
    r12 = v5769;

    // 0x14227a46c: shr r12, 0x20
    r12 = t96;

    // 0x14227a470: shr r12, cl
    r12 = t97;

    // 0x14227a473: xor r12, rdi
    r12 = t98;

    // 0x14227a476: imul r12, rsi
    r12 = t99;

    // 0x14227a47a: xor r12, rdx
    r12 = t100;

    // 0x14227a47d: sub r12, rbx
    r12 = t101;

    // 0x14227a480: sub r12, r13
    r12 = t102;

    // 0x14227a483: sub r12, r8
    r12 = t103;

    // 0x14227a486: sub r12, r9
    r12 = t104;

    // 0x14227a493: add rax, r12
    rax = t105;

    // 0x14227a49a: add r10, qword ptr [rbp - 0x88]
    r10 = v5858;

    // 0x14227a4a1: add r10, qword ptr [rbp - 0x78]
    r10 = t106;

    // 0x14227a4a5: add r10, r9
    r10 = t107;

    // 0x14227a4b2: add r13, r10
    r13 = t108;

    // 0x14227a4b5: mov rsi, r11
    rsi = v5758;

    // 0x14227a4b8: imul rax, r11
    rax = t109;

    // 0x14227a4bc: add r13, rax
    r13 = t110;

    // 0x14227a4c9: mov r11, r15
    r11 = v5577;

    // 0x14227a4dc: mov rdi, rax
    rdi = v5927;

    // 0x14227a4df: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3627;

    // 0x14227a4e6: sub rdi, rcx
    rdi = t111;

    // 0x14227a4e9: mov rdx, rsi
    rdx = v5900;

    // 0x14227a4ec: mov r10, rsi
    r10 = v5900;

    // 0x14227a4f3: mov r8, qword ptr [rbp - 0x50]
    r8 = v5590;

    // 0x14227a4f7: or rdx, r8
    rdx = t112;

    // 0x14227a4fa: imul rdi, rdx
    rdi = t113;

    // 0x14227a4fe: add rdi, rcx
    rdi = t114;

    // 0x14227a501: mov r12, qword ptr [rbp - 0xe0]
    r12 = v3679;

    // 0x14227a508: mov r9, r12
    r9 = v5983;

    // 0x14227a50b: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3640;

    // 0x14227a512: sub r9, rcx
    r9 = t115;

    // 0x14227a515: imul r9, rdx
    r9 = t116;

    // 0x14227a519: add r9, rcx
    r9 = t117;

    // 0x14227a51c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5293;

    // 0x14227a520: or rbx, qword ptr [rbp - 0x90]
    rbx = t118;

    // 0x14227a52b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3653;

    // 0x14227a52f: sub rcx, r14
    rcx = v6029;

    // 0x14227a532: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4604;

    // 0x14227a536: or rsi, r8
    rsi = v6039;

    // 0x14227a539: or rsi, qword ptr [rbp - 0x58]
    rsi = v6041;

    // 0x14227a53d: or rsi, rbx
    rsi = t119;

    // 0x14227a540: or rsi, r10
    rsi = t120;

    // 0x14227a543: imul rcx, rsi
    rcx = t121;

    // 0x14227a547: add rcx, r14
    rcx = v6069;

    // 0x14227a54e: mov r15, qword ptr [rbp - 0x60]
    r15 = v3666;

    // 0x14227a552: mov r8, qword ptr [rbp - 0x30]
    r8 = v5723;

    // 0x14227a556: sub r15, r8
    r15 = v6092;

    // 0x14227a559: imul r15, rsi
    r15 = t122;

    // 0x14227a55d: add r15, r8
    r15 = v6104;

    // 0x14227a560: mov r8, qword ptr [rbp - 0x68]
    r8 = v3153;

    // 0x14227a564: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3544;

    // 0x14227a56b: sub r10, r8
    r10 = v6118;

    // 0x14227a56e: imul r10, rdx
    r10 = t123;

    // 0x14227a572: add r10, r8
    r10 = v6128;

    // 0x14227a575: mov r14, r10
    r14 = v6132;

    // 0x14227a578: mov r8, qword ptr [rbp - 0x98]
    r8 = v5144;

    // 0x14227a57f: or r8, qword ptr [rbp - 0xa0]
    r8 = t124;

    // 0x14227a58b: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3720;

    // 0x14227a592: sub r12, rcx
    r12 = t125;

    // 0x14227a595: mov r11, r12
    r11 = v6157;

    // 0x14227a598: mov r10b, byte ptr [rbp - 1]
    r10 = t126;

    // 0x14227a59f: or r8, qword ptr [rbp - 0xa8]
    r8 = t127;

    // 0x14227a5b0: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4024;

    // 0x14227a5bb: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x14227a5cd: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6073;

    // 0x14227a5e6: setne dil
    rdi = t128;

    // 0x14227a5ea: or dil, r10b
    rdi = t128;

    // 0x14227a5ed: and dil, bl
    rdi = t129;

    // 0x14227a5f0: movzx edi, dil
    rdi = t130;

    // 0x14227a5f4: or rdi, rdx
    rdi = t131;

    // 0x14227a5f7: imul rdi, r11
    rdi = t132;

    // 0x14227a5fb: add rdi, rcx
    rdi = t133;

    // 0x14227a606: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3692;

    // 0x14227a60d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3803;

    // 0x14227a614: sub rdi, rcx
    rdi = v6309;

    // 0x14227a617: imul rdi, rsi
    rdi = t134;

    // 0x14227a61b: add rdi, rcx
    rdi = v6321;

    // 0x14227a626: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5445;

    // 0x14227a62a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5706;

    // 0x14227a62e: sub rdi, rcx
    rdi = v6344;

    // 0x14227a631: imul rdi, rsi
    rdi = t135;

    // 0x14227a635: add rdi, rcx
    rdi = v6356;

    // 0x14227a640: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3707;

    // 0x14227a647: sub rax, rsi
    rax = t136;

    // 0x14227a64a: imul rax, rdx
    rax = t137;

    // 0x14227a64e: add rax, rsi
    rax = t138;

    // 0x14227a659: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3614;

    // 0x14227a660: sub rdx, r8
    rdx = v6412;

    // 0x14227a677: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4604;

    // 0x14227a67b: imul rax, rcx
    rax = v6424;

    // 0x14227a67f: add r8, rax
    r8 = v6442;

    // 0x14227a692: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4781;

    // 0x14227a69a: add rax, r8
    rax = v6446;

    // 0x14227a6d2: mov r8, qword ptr [rbp - 0x110]
    r8 = v2807;

    // 0x14227a6e8: or rdi, rcx
    rdi = v6440;

    // 0x14227a6f5: imul rax, rdi
    rax = v6565;

    // 0x14227a703: imul rdi, rcx
    rdi = v6571;

    // 0x14227a714: imul rdx, qword ptr [rbp - 0x10]
    rdx = t139;

    // 0x14227a719: sub rdi, rdx
    rdi = t140;

    // 0x14227a726: add rsi, rdi
    rsi = t141;

    // 0x14227a729: imul rsi, qword ptr [rbp - 0x50]
    rsi = v6601;

    // 0x14227a72e: sub rdi, rsi
    rdi = t142;

    // 0x14227a731: mov rcx, rdi
    rcx = v6613;

    // 0x14227a73e: add rdi, rcx
    rdi = t143;

    // 0x14227a741: imul rdi, qword ptr [rbp - 0x38]
    rdi = t144;

    // 0x14227a749: add rax, rdx
    rax = t145;

    // 0x14227a74c: add rax, rsi
    rax = t146;

    // 0x14227a74f: add rax, rdi
    rax = t147;

    // 0x14227a75c: add rdx, rax
    rdx = t148;

    // 0x14227a75f: add rdx, r13
    rdx = t149;

    // 0x14227a769: pop rbp
    rbp = v2057;

    // 0x14043a57e: mov rsp, r12
    rsp = v6189;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5975;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6001;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6224;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6108;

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
    rax = v6140;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6290;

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
    rbx = v6325;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6360;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6393;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043a58e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t150;
    *(uint8_t*)0x7fff001fee4e = t151;
    *(uint8_t*)0x7fff001fee4d = t152;
    *(uint8_t*)0x7fff001fee4c = t153;
    *(uint8_t*)0x7fff001fee4b = t154;
    *(uint8_t*)0x7fff001fee4a = t155;
    *(uint8_t*)0x7fff001fee49 = t156;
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
    *(uint8_t*)0x7fff001fee77 = t157;
    *(uint8_t*)0x7fff001fee76 = t158;
    *(uint8_t*)0x7fff001fee75 = t159;
    *(uint8_t*)0x7fff001fee74 = t160;
    *(uint8_t*)0x7fff001fee73 = t161;
    *(uint8_t*)0x7fff001fee72 = t162;
    *(uint8_t*)0x7fff001fee71 = t163;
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
    *(uint8_t*)0x7fff001fee97 = t164;
    *(uint8_t*)0x7fff001fee96 = t165;
    *(uint8_t*)0x7fff001fee95 = t166;
    *(uint8_t*)0x7fff001fee94 = t167;
    *(uint8_t*)0x7fff001fee93 = t168;
    *(uint8_t*)0x7fff001fee92 = t169;
    *(uint8_t*)0x7fff001fee91 = t170;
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
    *(uint8_t*)0x7fff001feecf = t171;
    *(uint8_t*)0x7fff001feece = t172;
    *(uint8_t*)0x7fff001feecd = t173;
    *(uint8_t*)0x7fff001feecc = t174;
    *(uint8_t*)0x7fff001feecb = t175;
    *(uint8_t*)0x7fff001feeca = t176;
    *(uint8_t*)0x7fff001feec9 = t177;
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
    *(uint8_t*)0x7fff001fee27 = t178;
    *(uint8_t*)0x7fff001fee26 = t179;
    *(uint8_t*)0x7fff001fee25 = t180;
    *(uint8_t*)0x7fff001fee24 = t181;
    *(uint8_t*)0x7fff001fee23 = t182;
    *(uint8_t*)0x7fff001fee22 = t183;
    *(uint8_t*)0x7fff001fee21 = t184;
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
    *(uint8_t*)0x7fff001fef2f = t185;
    *(uint8_t*)0x7fff001fef2e = t186;
    *(uint8_t*)0x7fff001fef2d = t187;
    *(uint8_t*)0x7fff001fef2c = t188;
    *(uint8_t*)0x7fff001fef2b = t189;
    *(uint8_t*)0x7fff001fef2a = t190;
    *(uint8_t*)0x7fff001fef29 = t191;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t192;
    *(uint8_t*)0x7fff001fef3e = t193;
    *(uint8_t*)0x7fff001fef3d = t194;
    *(uint8_t*)0x7fff001fef3c = t195;
    *(uint8_t*)0x7fff001fef3b = t196;
    *(uint8_t*)0x7fff001fef3a = t197;
    *(uint8_t*)0x7fff001fef39 = t198;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t199;
    *(uint8_t*)0x7fff001fef46 = t200;
    *(uint8_t*)0x7fff001fef45 = t201;
    *(uint8_t*)0x7fff001fef44 = t202;
    *(uint8_t*)0x7fff001fef43 = t203;
    *(uint8_t*)0x7fff001fef42 = t204;
    *(uint8_t*)0x7fff001fef41 = t205;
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
    *(uint8_t*)0x7fff001fef67 = t206;
    *(uint8_t*)0x7fff001fef66 = t207;
    *(uint8_t*)0x7fff001fef65 = t208;
    *(uint8_t*)0x7fff001fef64 = t209;
    *(uint8_t*)0x7fff001fef63 = t210;
    *(uint8_t*)0x7fff001fef62 = t211;
    *(uint8_t*)0x7fff001fef61 = t212;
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
    *(uint8_t*)0x7fff001fef97 = t213;
    *(uint8_t*)0x7fff001fef96 = t214;
    *(uint8_t*)0x7fff001fef95 = t215;
    *(uint8_t*)0x7fff001fef94 = t216;
    *(uint8_t*)0x7fff001fef93 = t217;
    *(uint8_t*)0x7fff001fef92 = t218;
    *(uint8_t*)0x7fff001fef91 = t219;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t220;
    *(uint8_t*)0x7fff001fef9e = t221;
    *(uint8_t*)0x7fff001fef9d = t222;
    *(uint8_t*)0x7fff001fef9c = t223;
    *(uint8_t*)0x7fff001fef9b = t224;
    *(uint8_t*)0x7fff001fef9a = t225;
    *(uint8_t*)0x7fff001fef99 = t226;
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
    *(uint8_t*)0x7fff001fefb7 = t227;
    *(uint8_t*)0x7fff001fefb6 = t228;
    *(uint8_t*)0x7fff001fefb5 = t229;
    *(uint8_t*)0x7fff001fefb4 = t230;
    *(uint8_t*)0x7fff001fefb3 = t231;
    *(uint8_t*)0x7fff001fefb2 = t232;
    *(uint8_t*)0x7fff001fefb1 = t233;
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

    // 0x14045b6f1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141eb7395: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141eb73a3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141eb73b8: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142279a7d: push rbp
    *(uint8_t*)0x7fff001fee37 = t206;
    *(uint8_t*)0x7fff001fee36 = t207;
    *(uint8_t*)0x7fff001fee35 = t208;
    *(uint8_t*)0x7fff001fee34 = t209;
    *(uint8_t*)0x7fff001fee33 = t210;
    *(uint8_t*)0x7fff001fee32 = t211;
    *(uint8_t*)0x7fff001fee31 = t212;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142279a98: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v2807;

    // 0x142279ac0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5585e5a4584c7838;

    // 0x142279af3: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2850;

    // 0x142279b01: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x242f3cb002c11e05;

    // 0x142279b04: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142279b14: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x242f3cb002c11e06;

    // 0x142279b1e: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2943;

    // 0x142279b2c: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x142279b56: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe855a8ecea963f0;

    // 0x142279b60: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3028;

    // 0x142279b9b: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0xdf;
    *(uint8_t*)0x7fff001fedf6 = 0x1d;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0x1e;
    *(uint8_t*)0x7fff001fedf3 = 0xa0;
    *(uint8_t*)0x7fff001fedf2 = 0xc5;
    *(uint8_t*)0x7fff001fedf1 = 0x70;
    *(uint64_t*)0x7fff001fedf0 = v2820;

    // 0x142279bc7: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3153;

    // 0x142279c0e: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x142279c46: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142279c50: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142279c86: test r13d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142279c94: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142279ca4: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142279cb2: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142279cdf: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x84;
    *(uint8_t*)0x7fff001fed3e = 0x3e;
    *(uint8_t*)0x7fff001fed3d = 0x5;
    *(uint8_t*)0x7fff001fed3c = 0x99;
    *(uint8_t*)0x7fff001fed3b = 0x25;
    *(uint8_t*)0x7fff001fed3a = 0xcd;
    *(uint8_t*)0x7fff001fed39 = 0x80;
    *(uint64_t*)0x7fff001fed38 = v3544;

    // 0x142279d18: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0xa4;
    *(uint8_t*)0x7fff001fed86 = 0xe1;
    *(uint8_t*)0x7fff001fed85 = 0x50;
    *(uint8_t*)0x7fff001fed84 = 0x7f;
    *(uint8_t*)0x7fff001fed83 = 0x4c;
    *(uint8_t*)0x7fff001fed82 = 0x8f;
    *(uint8_t*)0x7fff001fed81 = 0x16;
    *(uint64_t*)0x7fff001fed80 = v3614;

    // 0x142279d23: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t234;
    *(uint8_t*)0x7fff001fed5e = t235;
    *(uint8_t*)0x7fff001fed5d = t236;
    *(uint8_t*)0x7fff001fed5c = t237;
    *(uint8_t*)0x7fff001fed5b = t238;
    *(uint8_t*)0x7fff001fed5a = t239;
    *(uint8_t*)0x7fff001fed59 = t240;
    *(uint64_t*)0x7fff001fed58 = v3627;

    // 0x142279d2e: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t241;
    *(uint8_t*)0x7fff001fed4e = t242;
    *(uint8_t*)0x7fff001fed4d = t243;
    *(uint8_t*)0x7fff001fed4c = t244;
    *(uint8_t*)0x7fff001fed4b = t245;
    *(uint8_t*)0x7fff001fed4a = t246;
    *(uint8_t*)0x7fff001fed49 = t247;
    *(uint64_t*)0x7fff001fed48 = v3640;

    // 0x142279d39: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t248;
    *(uint8_t*)0x7fff001fedee = t249;
    *(uint8_t*)0x7fff001feded = t250;
    *(uint8_t*)0x7fff001fedec = t251;
    *(uint8_t*)0x7fff001fedeb = t252;
    *(uint8_t*)0x7fff001fedea = t253;
    *(uint8_t*)0x7fff001fede9 = t254;
    *(uint64_t*)0x7fff001fede8 = v3653;

    // 0x142279d44: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t255;
    *(uint8_t*)0x7fff001fedd6 = t256;
    *(uint8_t*)0x7fff001fedd5 = t257;
    *(uint8_t*)0x7fff001fedd4 = t258;
    *(uint8_t*)0x7fff001fedd3 = t259;
    *(uint8_t*)0x7fff001fedd2 = t260;
    *(uint8_t*)0x7fff001fedd1 = t261;
    *(uint64_t*)0x7fff001fedd0 = v3666;

    // 0x142279d4f: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t262;
    *(uint8_t*)0x7fff001fed56 = t263;
    *(uint8_t*)0x7fff001fed55 = t264;
    *(uint8_t*)0x7fff001fed54 = t265;
    *(uint8_t*)0x7fff001fed53 = t266;
    *(uint8_t*)0x7fff001fed52 = t267;
    *(uint8_t*)0x7fff001fed51 = t268;
    *(uint64_t*)0x7fff001fed50 = v3679;

    // 0x142279d5d: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t269;
    *(uint8_t*)0x7fff001fed36 = t270;
    *(uint8_t*)0x7fff001fed35 = t271;
    *(uint8_t*)0x7fff001fed34 = t272;
    *(uint8_t*)0x7fff001fed33 = t273;
    *(uint8_t*)0x7fff001fed32 = t274;
    *(uint8_t*)0x7fff001fed31 = t275;
    *(uint64_t*)0x7fff001fed30 = v3692;

    // 0x142279d72: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t276;
    *(uint8_t*)0x7fff001fed2e = t277;
    *(uint8_t*)0x7fff001fed2d = t278;
    *(uint8_t*)0x7fff001fed2c = t279;
    *(uint8_t*)0x7fff001fed2b = t280;
    *(uint8_t*)0x7fff001fed2a = t281;
    *(uint8_t*)0x7fff001fed29 = t282;
    *(uint64_t*)0x7fff001fed28 = v3707;

    // 0x142279d80: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x3f;
    *(uint8_t*)0x7fff001fed46 = 0x57;
    *(uint8_t*)0x7fff001fed45 = 0x3d;
    *(uint8_t*)0x7fff001fed44 = 0xee;
    *(uint8_t*)0x7fff001fed43 = 0x9a;
    *(uint8_t*)0x7fff001fed42 = 0x71;
    *(uint8_t*)0x7fff001fed41 = 0x3f;
    *(uint64_t*)0x7fff001fed40 = v3720;

    // 0x142279d91: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001ff00f = 0x84;
    *(uint8_t*)0x7fff001ff00e = 0x3e;
    *(uint8_t*)0x7fff001ff00d = 0x5;
    *(uint8_t*)0x7fff001ff00c = 0x99;
    *(uint8_t*)0x7fff001ff00b = 0x25;
    *(uint8_t*)0x7fff001ff00a = 0xcd;
    *(uint8_t*)0x7fff001ff009 = 0x80;
    *(uint64_t*)0x7fff001ff008 = v3604;

    // 0x142279e03: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3846;

    // 0x142279e31: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3906;

    // 0x142279e5f: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xe7;
    *(uint8_t*)0x7fff001fed76 = 0x86;
    *(uint8_t*)0x7fff001fed75 = 0xa1;
    *(uint8_t*)0x7fff001fed74 = 0x1c;
    *(uint8_t*)0x7fff001fed73 = 0xd1;
    *(uint8_t*)0x7fff001fed72 = 0xda;
    *(uint8_t*)0x7fff001fed71 = 0x8e;
    *(uint64_t*)0x7fff001fed70 = v3966;

    // 0x142279e8d: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x9b;
    *(uint8_t*)0x7fff001fed66 = 0x55;
    *(uint8_t*)0x7fff001fed65 = 0x83;
    *(uint8_t*)0x7fff001fed64 = 0x37;
    *(uint8_t*)0x7fff001fed63 = 0x46;
    *(uint8_t*)0x7fff001fed62 = 0xa4;
    *(uint8_t*)0x7fff001fed61 = 0xfe;
    *(uint64_t*)0x7fff001fed60 = v4024;

    // 0x142279f45: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3803;

    // 0x142279fbf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x88c160d1ba04c11a;

    // 0x14227a07f: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4604;

    // 0x14227a0df: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x88990934153bf29f;

    // 0x14227a117: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4781;

    // 0x14227a125: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x63;
    *(uint8_t*)0x7fff001fed7e = 0x94;
    *(uint8_t*)0x7fff001fed7d = 0xaa;
    *(uint8_t*)0x7fff001fed7c = 0x2;
    *(uint8_t*)0x7fff001fed7b = 0x66;
    *(uint8_t*)0x7fff001fed7a = 0x3f;
    *(uint8_t*)0x7fff001fed79 = 0xb3;
    *(uint64_t*)0x7fff001fed78 = v4812;

    // 0x14227a130: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xa4;
    *(uint8_t*)0x7fff001fee1e = 0xe1;
    *(uint8_t*)0x7fff001fee1d = 0x50;
    *(uint8_t*)0x7fff001fee1c = 0x7f;
    *(uint8_t*)0x7fff001fee1b = 0x4c;
    *(uint8_t*)0x7fff001fee1a = 0x8f;
    *(uint8_t*)0x7fff001fee19 = 0x16;
    *(uint64_t*)0x7fff001fee18 = v4830;

    // 0x14227a1de: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t283;
    *(uint8_t*)0x7fff001fed8e = t284;
    *(uint8_t*)0x7fff001fed8d = t285;
    *(uint8_t*)0x7fff001fed8c = t286;
    *(uint8_t*)0x7fff001fed8b = t287;
    *(uint8_t*)0x7fff001fed8a = t288;
    *(uint8_t*)0x7fff001fed89 = t289;
    *(uint64_t*)0x7fff001fed88 = v5024;

    // 0x14227a224: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t290;
    *(uint8_t*)0x7fff001fed96 = t291;
    *(uint8_t*)0x7fff001fed95 = t292;
    *(uint8_t*)0x7fff001fed94 = t293;
    *(uint8_t*)0x7fff001fed93 = t294;
    *(uint8_t*)0x7fff001fed92 = t295;
    *(uint8_t*)0x7fff001fed91 = t296;
    *(uint64_t*)0x7fff001fed90 = v5104;

    // 0x14227a245: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t297;
    *(uint8_t*)0x7fff001fed9e = t298;
    *(uint8_t*)0x7fff001fed9d = t299;
    *(uint8_t*)0x7fff001fed9c = t300;
    *(uint8_t*)0x7fff001fed9b = t301;
    *(uint8_t*)0x7fff001fed9a = t302;
    *(uint8_t*)0x7fff001fed99 = t303;
    *(uint64_t*)0x7fff001fed98 = v5144;

    // 0x14227a253: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5166;

    // 0x14227a276: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5210;

    // 0x14227a2b4: and r8d, edi
    *(bytes<0>*)<sym> = t304;

    // 0x14227a2ba: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t305;
    *(uint8_t*)0x7fff001fee26 = t306;
    *(uint8_t*)0x7fff001fee25 = t307;
    *(uint8_t*)0x7fff001fee24 = t308;
    *(uint8_t*)0x7fff001fee23 = t309;
    *(uint8_t*)0x7fff001fee22 = t310;
    *(uint8_t*)0x7fff001fee21 = t311;
    *(uint64_t*)0x7fff001fee20 = v5293;

    // 0x14227a308: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t312;
    *(uint8_t*)0x7fff001fedbe = t313;
    *(uint8_t*)0x7fff001fedbd = t314;
    *(uint8_t*)0x7fff001fedbc = t315;
    *(uint8_t*)0x7fff001fedbb = t316;
    *(uint8_t*)0x7fff001fedba = t317;
    *(uint8_t*)0x7fff001fedb9 = t318;
    *(uint64_t*)0x7fff001fedb8 = v5401;

    // 0x14227a3ad: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5590;

    // 0x14227a3c9: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t319;
    *(uint8_t*)0x7fff001fedb6 = t320;
    *(uint8_t*)0x7fff001fedb5 = t321;
    *(uint8_t*)0x7fff001fedb4 = t322;
    *(uint8_t*)0x7fff001fedb3 = t323;
    *(uint8_t*)0x7fff001fedb2 = t324;
    *(uint8_t*)0x7fff001fedb1 = t325;
    *(uint64_t*)0x7fff001fedb0 = v5445;

    // 0x14227a3fc: cmp r14, rax
    *(bytes<0>*)<sym> = t326;

    // 0x14227a411: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5706;

    // 0x14227a427: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5723;

    // 0x14227a448: movzx eax, r12b
    *(bytes<0>*)<sym> = t327;
    *(bytes<0>*)<sym> = t328;

    // 0x14227a44c: and ecx, eax
    *(bytes<0>*)<sym> = t329;

    // 0x14227a4ef: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t330;
    *(uint8_t*)0x7fff001fedfe = t331;
    *(uint8_t*)0x7fff001fedfd = t332;
    *(uint8_t*)0x7fff001fedfc = t333;
    *(uint8_t*)0x7fff001fedfb = t334;
    *(uint8_t*)0x7fff001fedfa = t335;
    *(uint8_t*)0x7fff001fedf9 = t336;
    *(uint64_t*)0x7fff001fedf8 = v5900;

    // 0x14227a527: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t337;
    *(uint8_t*)0x7fff001fee26 = t338;
    *(uint8_t*)0x7fff001fee25 = t339;
    *(uint8_t*)0x7fff001fee24 = t340;
    *(uint8_t*)0x7fff001fee23 = t341;
    *(uint8_t*)0x7fff001fee22 = t342;
    *(uint8_t*)0x7fff001fee21 = t343;
    *(uint64_t*)0x7fff001fee20 = v6011;

    // 0x14227a54a: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t344;
    *(uint8_t*)0x7fff001fedee = t345;
    *(uint8_t*)0x7fff001feded = t346;
    *(uint8_t*)0x7fff001fedec = t347;
    *(uint8_t*)0x7fff001fedeb = t348;
    *(uint8_t*)0x7fff001fedea = t349;
    *(uint8_t*)0x7fff001fede9 = t350;
    *(uint64_t*)0x7fff001fede8 = v6073;

    // 0x14227a5bf: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t351;
    *(uint8_t*)0x7fff001fee46 = t352;
    *(uint8_t*)0x7fff001fee45 = t353;
    *(uint8_t*)0x7fff001fee44 = t354;
    *(uint8_t*)0x7fff001fee43 = t355;
    *(uint8_t*)0x7fff001fee42 = t356;
    *(uint8_t*)0x7fff001fee41 = t357;
    *(uint64_t*)0x7fff001fee40 = v5906;

    // 0x14227a5c3: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t358;
    *(uint8_t*)0x7fff001fee4e = t359;
    *(uint8_t*)0x7fff001fee4d = t360;
    *(uint8_t*)0x7fff001fee4c = t361;
    *(uint8_t*)0x7fff001fee4b = t362;
    *(uint8_t*)0x7fff001fee4a = t363;
    *(uint8_t*)0x7fff001fee49 = t364;
    *(uint64_t*)0x7fff001fee48 = v5975;

    // 0x14227a5c8: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t365;
    *(uint8_t*)0x7fff001fee76 = t366;
    *(uint8_t*)0x7fff001fee75 = t367;
    *(uint8_t*)0x7fff001fee74 = t368;
    *(uint8_t*)0x7fff001fee73 = t369;
    *(uint8_t*)0x7fff001fee72 = t370;
    *(uint8_t*)0x7fff001fee71 = t371;
    *(uint64_t*)0x7fff001fee70 = v6001;

    // 0x14227a5d1: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t372;
    *(uint8_t*)0x7fff001fee96 = t373;
    *(uint8_t*)0x7fff001fee95 = t374;
    *(uint8_t*)0x7fff001fee94 = t375;
    *(uint8_t*)0x7fff001fee93 = t376;
    *(uint8_t*)0x7fff001fee92 = t377;
    *(uint8_t*)0x7fff001fee91 = t378;
    *(uint64_t*)0x7fff001fee90 = v6224;

    // 0x14227a5d6: mov qword ptr [r12 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t379;
    *(uint8_t*)0x7fff001feece = t380;
    *(uint8_t*)0x7fff001feecd = t381;
    *(uint8_t*)0x7fff001feecc = t382;
    *(uint8_t*)0x7fff001feecb = t383;
    *(uint8_t*)0x7fff001feeca = t384;
    *(uint8_t*)0x7fff001feec9 = t385;
    *(uint64_t*)0x7fff001feec8 = v6108;

    // 0x14227a5de: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t386;
    *(uint8_t*)0x7fff001fef36 = t387;
    *(uint8_t*)0x7fff001fef35 = t388;
    *(uint8_t*)0x7fff001fef34 = t389;
    *(uint8_t*)0x7fff001fef33 = t390;
    *(uint8_t*)0x7fff001fef32 = t391;
    *(uint8_t*)0x7fff001fef31 = t392;
    *(uint64_t*)0x7fff001fef30 = v6140;

    // 0x14227a5f0: movzx edi, dil
    *(bytes<0>*)<sym> = t393;
    *(bytes<0>*)<sym> = t394;

    // 0x14227a5fe: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t395;
    *(uint8_t*)0x7fff001fef46 = t396;
    *(uint8_t*)0x7fff001fef45 = t397;
    *(uint8_t*)0x7fff001fef44 = t398;
    *(uint8_t*)0x7fff001fef43 = t399;
    *(uint8_t*)0x7fff001fef42 = t400;
    *(uint8_t*)0x7fff001fef41 = t401;
    *(uint64_t*)0x7fff001fef40 = v6290;

    // 0x14227a61e: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t402;
    *(uint8_t*)0x7fff001fef96 = t403;
    *(uint8_t*)0x7fff001fef95 = t404;
    *(uint8_t*)0x7fff001fef94 = t405;
    *(uint8_t*)0x7fff001fef93 = t406;
    *(uint8_t*)0x7fff001fef92 = t407;
    *(uint8_t*)0x7fff001fef91 = t408;
    *(uint64_t*)0x7fff001fef90 = v6325;

    // 0x14227a638: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t409;
    *(uint8_t*)0x7fff001fef9e = t410;
    *(uint8_t*)0x7fff001fef9d = t411;
    *(uint8_t*)0x7fff001fef9c = t412;
    *(uint8_t*)0x7fff001fef9b = t413;
    *(uint8_t*)0x7fff001fef9a = t414;
    *(uint8_t*)0x7fff001fef99 = t415;
    *(uint64_t*)0x7fff001fef98 = v6360;

    // 0x14227a651: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t416;
    *(uint8_t*)0x7fff001fefb6 = t417;
    *(uint8_t*)0x7fff001fefb5 = t418;
    *(uint8_t*)0x7fff001fefb4 = t419;
    *(uint8_t*)0x7fff001fefb3 = t420;
    *(uint8_t*)0x7fff001fefb2 = t421;
    *(uint8_t*)0x7fff001fefb1 = t422;
    *(uint64_t*)0x7fff001fefb0 = v6393;

    // 0x14227a69d: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x44;
    *(uint8_t*)0x7fff001fefde = 0x31;
    *(uint8_t*)0x7fff001fefdd = 0x15;
    *(uint8_t*)0x7fff001fefdc = 0x9e;
    *(uint8_t*)0x7fff001fefdb = 0x3c;
    *(uint8_t*)0x7fff001fefda = 0xbc;
    *(uint8_t*)0x7fff001fefd9 = 0x53;
    *(uint64_t*)0x7fff001fefd8 = v6478;

    // 0x14227a6c0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x91;
    *(uint8_t*)0x7fff001fefe6 = 0xb6;
    *(uint8_t*)0x7fff001fefe5 = 0x73;
    *(uint8_t*)0x7fff001fefe4 = 0x3b;
    *(uint8_t*)0x7fff001fefe3 = 0x8a;
    *(uint8_t*)0x7fff001fefe2 = 0x71;
    *(uint8_t*)0x7fff001fefe1 = 0x8c;
    *(uint64_t*)0x7fff001fefe0 = v6508;

    // 0x14227a6e0: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x47;
    *(uint8_t*)0x7fff001fefe9 = 0x7c;
    *(uint64_t*)0x7fff001fefe8 = v6539;

    // 0x14043a581: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xa5;
    *(uint64_t*)0x7fff001fee38 = 0x14043a586;

    // 0x14043a58e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xa5;
    *(uint64_t*)0x7fff001feff8 = 0x14043a592;

    // 0x843e059925cd8064: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t423;
    *(uint8_t*)0x843e059925cd8064 = t423;

    // 0x843e059925cd8066: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t424;
    *(uint8_t*)0x843e059925cd8064 = t424;

    // 0x843e059925cd8068: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t425;
    *(uint8_t*)0x843e059925cd8064 = t425;

    // 0x843e059925cd806a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t426;
    *(uint8_t*)0x843e059925cd8064 = t426;

    // 0x843e059925cd806c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t427;
    *(uint8_t*)0x843e059925cd8064 = t427;

    // 0x843e059925cd806e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t428;
    *(uint8_t*)0x843e059925cd8064 = t428;

    // 0x843e059925cd8070: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t429;
    *(uint8_t*)0x843e059925cd8064 = t429;

    // 0x843e059925cd8072: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t430;
    *(uint8_t*)0x843e059925cd8064 = t430;

    // 0x843e059925cd8074: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t431;
    *(uint8_t*)0x843e059925cd8064 = t431;

    // 0x843e059925cd8076: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t432;
    *(uint8_t*)0x843e059925cd8064 = t432;

    // 0x843e059925cd8078: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t433;
    *(uint8_t*)0x843e059925cd8064 = t433;

    // 0x843e059925cd807a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t434;
    *(uint8_t*)0x843e059925cd8064 = t434;

    // 0x843e059925cd807c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t435;
    *(uint8_t*)0x843e059925cd8064 = t435;

    // 0x843e059925cd807e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t436;
    *(uint8_t*)0x843e059925cd8064 = t436;

    // 0x843e059925cd8080: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t437;
    *(uint8_t*)0x843e059925cd8064 = t437;

    // 0x843e059925cd8082: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t438;
    *(uint8_t*)0x843e059925cd8064 = t438;

    // 0x843e059925cd8084: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t439;
    *(uint8_t*)0x843e059925cd8064 = t439;

    // 0x843e059925cd8086: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t440;
    *(uint8_t*)0x843e059925cd8064 = t440;

    // 0x843e059925cd8088: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t441;
    *(uint8_t*)0x843e059925cd8064 = t441;

    // 0x843e059925cd808a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t442;
    *(uint8_t*)0x843e059925cd8064 = t442;

    // 0x843e059925cd808c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t443;
    *(uint8_t*)0x843e059925cd8064 = t443;

    // 0x843e059925cd808e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t444;
    *(uint8_t*)0x843e059925cd8064 = t444;

    // 0x843e059925cd8090: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t445;
    *(uint8_t*)0x843e059925cd8064 = t445;

    // 0x843e059925cd8092: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t446;
    *(uint8_t*)0x843e059925cd8064 = t446;

    // 0x843e059925cd8094: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t447;
    *(uint8_t*)0x843e059925cd8064 = t447;

    // 0x843e059925cd8096: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t448;
    *(uint8_t*)0x843e059925cd8064 = t448;

    // 0x843e059925cd8098: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t449;
    *(uint8_t*)0x843e059925cd8064 = t449;

    // 0x843e059925cd809a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t450;
    *(uint8_t*)0x843e059925cd8064 = t450;

    // 0x843e059925cd809c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t451;
    *(uint8_t*)0x843e059925cd8064 = t451;

    // 0x843e059925cd809e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t452;
    *(uint8_t*)0x843e059925cd8064 = t452;

    // 0x843e059925cd80a0: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t453;
    *(uint8_t*)0x843e059925cd8064 = t453;

    // 0x843e059925cd80a2: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t454;
    *(uint8_t*)0x843e059925cd8064 = t454;

    // 0x843e059925cd80a4: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t455;
    *(uint8_t*)0x843e059925cd8064 = t455;

    // 0x843e059925cd80a6: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t456;
    *(uint8_t*)0x843e059925cd8064 = t456;

    // 0x843e059925cd80a8: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t457;
    *(uint8_t*)0x843e059925cd8064 = t457;

    // 0x843e059925cd80aa: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t458;
    *(uint8_t*)0x843e059925cd8064 = t458;

    // 0x843e059925cd80ac: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t459;
    *(uint8_t*)0x843e059925cd8064 = t459;

    // 0x843e059925cd80ae: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t460;
    *(uint8_t*)0x843e059925cd8064 = t460;

    // 0x843e059925cd80b0: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t461;
    *(uint8_t*)0x843e059925cd8064 = t461;

    // 0x843e059925cd80b2: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t462;
    *(uint8_t*)0x843e059925cd8064 = t462;

    // 0x843e059925cd80b4: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t463;
    *(uint8_t*)0x843e059925cd8064 = t463;

    // 0x843e059925cd80b6: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t464;
    *(uint8_t*)0x843e059925cd8064 = t464;

    // 0x843e059925cd80b8: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t465;
    *(uint8_t*)0x843e059925cd8064 = t465;
```
