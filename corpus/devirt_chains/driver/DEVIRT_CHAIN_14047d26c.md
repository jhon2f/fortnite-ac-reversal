# Devirtualized pseudocode — chain driver_14047d26c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047d26c` |
| seed | `0x66500465324c7dfb` |
| insns_emulated | `3584` |
| expected_insns | `931` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13d7551e38d25688` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 880 |
| raw mem_writes | 6260 |
| stmts after lifting | 2042 |
| constant-only writes before fold | 1093 |
| constant-only writes after fold  | 1093 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 539 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.34 |

## Final register state (meta.final_regs)

```
   rax = 0x13d7551e38d2424a
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13d7551e38d2568a
```

## CSE common sub-expressions

```
    t1 = (v4515 ^ v4511)
    t2 = (v4517 * v4511)
    t3 = (v4528 >> 0x3c)
    t4 = (v4537 >> 0x20)
    t5 = (v4539 >> (zext<64>(extract<7:0>(v4530)) & 0x3f))
    t6 = (v4546 ^ v4524)
    t7 = (v4559 * v4511)
    t8 = (v4572 ^ v4570)
    t9 = (v4574 * v4570)
   t10 = (v4585 >> 0x3c)
   t11 = (v4594 >> 0x20)
   t12 = (v4596 >> (zext<64>(extract<7:0>(v4587)) & 0x3f))
   t13 = (v4603 ^ v4581)
   t14 = (v4610 * v4570)
   t15 = (v4566 ^ v4617)
   t16 = (v4630 ^ v4628)
   t17 = (v4632 * v4628)
   t18 = (v4643 >> 0x3c)
   t19 = (v4652 >> 0x20)
   t20 = (v4654 >> (zext<64>(extract<7:0>(v4645)) & 0x3f))
   t21 = (v4668 + v4621)
   t22 = (v4661 ^ v4639)
   t23 = (v4678 * v4628)
   t24 = (v4685 ^ v4617)
   t25 = (v4698 ^ v4696)
   t26 = (v4700 * v4696)
   t27 = (v4711 >> 0x3c)
   t28 = (v4720 >> 0x20)
   t29 = (v4722 >> (zext<64>(extract<7:0>(v4713)) & 0x3f))
   t30 = (v4736 ^ v4689)
   t31 = (v4729 ^ v4707)
   t32 = (v4745 * v4696)
   t33 = (v4752 ^ v4617)
   t34 = (v4763 ^ v4756)
   t35 = (v4765 | v4738)
   t36 = concat(0x0, ((v4801 == 1) ? 0x1 : 0x0))
   t37 = (v4807 ^ v4805)
   t38 = (v4809 * v4805)
   t39 = (v4820 >> 0x3c)
   t40 = (v4816 >> 0x20)
   t41 = (v4831 >> (zext<64>(extract<7:0>(v4824)) & 0x3f))
   t42 = (v4838 ^ v4822)
   t43 = (v4849 * v4805)
   t44 = (v4856 ^ v4617)
   t45 = concat(0x0, ((v4882 == 1) ? 0x1 : 0x0))
   t46 = (v4892 ^ v4888)
   t47 = (v4894 * v4888)
   t48 = (v4905 >> 0x3c)
   t49 = (v4914 >> 0x20)
   t50 = (v4916 >> (zext<64>(extract<7:0>(v4907)) & 0x3f))
   t51 = zext<?>(v4930)
   t52 = (v4923 ^ v4901)
   t53 = (v4951 * v4888)
   t54 = (v4964 ^ v4962)
   t55 = (v4966 * v4962)
   t56 = (v4977 >> 0x3c)
   t57 = (v4986 >> 0x20)
   t58 = (v4988 >> (zext<64>(extract<7:0>(v4979)) & 0x3f))
   t59 = (v4995 ^ v4973)
   t60 = (v5002 * v4962)
   t61 = (v4958 ^ v5009)
   t62 = (v5020 ^ v5013)
   t63 = (v5031 ^ v5029)
   t64 = (v5033 * v5029)
   t65 = (v5044 >> 0x3c)
   t66 = (v5053 >> 0x20)
   t67 = (v5055 >> (zext<64>(extract<7:0>(v5046)) & 0x3f))
   t68 = (v5062 ^ v5040)
   t69 = (v5069 * v5029)
   t70 = (v5076 ^ v5009)
   t71 = (v5089 ^ v5087)
   t72 = (v5091 * v5087)
   t73 = (v5102 >> 0x3c)
   t74 = (v5111 >> 0x20)
   t75 = (v5113 >> (zext<64>(extract<7:0>(v5104)) & 0x3f))
   t76 = (v5127 ^ v5080)
   t77 = (v5129 | v5022)
   t78 = (v5120 ^ v5098)
   t79 = (v5143 * v5087)
   t80 = (v5150 ^ v5009)
   t81 = (v5161 ^ v5154)
   t82 = (v4670 * v4938)
   t83 = (v5207 - v5170)
   t84 = (v5163 | v5136)
   t85 = concat(0x0, ((v5226 == 1) ? 0x1 : 0x0))
   t86 = (v5254 ^ v5252)
   t87 = (v5256 * v5252)
   t88 = (v5267 >> 0x3c)
   t89 = (v5276 >> 0x20)
   t90 = (v5278 >> (zext<64>(extract<7:0>(v5269)) & 0x3f))
   t91 = (v5285 ^ v5263)
   t92 = (v5292 * v5252)
   t93 = (v5299 ^ v5009)
   t94 = (v5329 - v5321)
   t95 = (v5339 + v5331)
   t96 = (v5355 ^ v5353)
   t97 = (v5357 * v5353)
   t98 = (v5368 >> 0x3c)
   t99 = (v5377 >> 0x20)
  t100 = (v5379 >> (zext<64>(extract<7:0>(v5370)) & 0x3f))
  t101 = (v5386 ^ v5364)
  t102 = (v5401 * v5353)
  t103 = (v5414 ^ v5412)
  t104 = (v5416 * v5412)
  t105 = (v5427 >> 0x3c)
  t106 = (v5436 >> 0x20)
  t107 = (v5438 >> (zext<64>(extract<7:0>(v5429)) & 0x3f))
  t108 = (v5445 ^ v5423)
  t109 = (v5452 * v5412)
  t110 = (v5408 ^ v5459)
  t111 = (v5470 ^ v5463)
  t112 = (v5481 ^ v5479)
  t113 = (v5483 * v5479)
  t114 = (v5494 >> 0x3c)
  t115 = (v5503 >> 0x20)
  t116 = (v5505 >> (zext<64>(extract<7:0>(v5496)) & 0x3f))
  t117 = (v5512 ^ v5490)
  t118 = (v5519 * v5479)
  t119 = (v5526 ^ v5459)
  t120 = (v5539 ^ v5537)
  t121 = (v5541 * v5537)
  t122 = (v5552 >> 0x3c)
  t123 = (v5561 >> 0x20)
  t124 = (v5563 >> (zext<64>(extract<7:0>(v5554)) & 0x3f))
  t125 = (v5577 ^ v5530)
  t126 = (v5579 | v5472)
  t127 = (v5570 ^ v5548)
  t128 = (v5593 * v5537)
  t129 = (v5600 ^ v5459)
  t130 = (v5611 ^ v5604)
  t131 = (v5631 - v5393)
  t132 = (v5613 | v5586)
  t133 = concat(0x0, ((v5670 == 1) ? 0x1 : 0x0))
  t134 = (v5678 ^ v5676)
  t135 = (v5680 * v5676)
  t136 = (v5691 >> 0x3c)
  t137 = (v5700 >> 0x20)
  t138 = (v5702 >> (zext<64>(extract<7:0>(v5693)) & 0x3f))
  t139 = (v5709 ^ v5687)
  t140 = (v5736 * v5676)
  t141 = (v5743 ^ v5459)
  t142 = (v5765 - v5393)
  t143 = (v5825 + v5775)
  t144 = (v6005 - v5997)
  t145 = (v6187 - v5393)
  t146 = (v6226 + v6218)
  t147 = (v5997 + v2792)
  t148 = (v6252 + v6244)
  t149 = (v6305 - v4890)
  t150 = zext<?>(v6328)
  t151 = (v6343 * v6307)
  t152 = -(v4890)
  t153 = (v6398 - v6361)
  t154 = (v6361 + v4890)
  t155 = (v6484 * v6477)
  t156 = (v6490 - v6486)
  t157 = zext<?>(v6568)
  t158 = zext<?>(v6576)
  t159 = (v6589 * v6477)
  t160 = zext<?>(v6606)
  t161 = zext<?>(v6611)
  t162 = zext<?>(v6619)
  t163 = (v6645 >> 0x1d)
  t164 = zext<?>(v6654)
  t165 = zext<?>(v6657)
  t166 = zext<?>(v6665)
  t167 = zext<?>(v6668)
  t168 = concat(0x0, (((~(v6702) & ~(v6706)) == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v6720)
  t170 = zext<?>(v6736)
  t171 = zext<?>(v6745)
  t172 = (v6737 << 0x1d)
  t173 = (v6566 >> 0x3a)
  t174 = concat(0x0, extract<7:0>(v6774))
  t175 = concat(extract<63:8>(v6753), 0x0)
  t176 = concat(extract<63:8>(v6878), (((~(v6833) & ~(v6837)) == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v6893)
  t178 = zext<?>(v6902)
  t179 = concat(extract<63:8>(v6903), ((v6916 == 1) ? 0x1 : 0x0))
  t180 = concat(0x0, ((((~(v6702) & ~(v6706)) == 1) ? 0x1 : 0x0) & ((v6916 == 1) ? 0x1 : 0x0)))
  t181 = concat(0x0, (((((~(v6702) & ~(v6706)) == 1) ? 0x1 : 0x0) & ((v6916 == 1) ? 0x1 : 0x0)) | (((~(v6833) & ~(v6837)) == 1) ? 0x1 : 0x0)))
  t182 = concat(0x0, ((((((~(v6702) & ~(v6706)) == 1) ? 0x1 : 0x0) & ((v6916 == 1) ? 0x1 : 0x0)) | (((~(v6833) & ~(v6837)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6774)))
  t183 = concat(0x0, (extract<7:0>(v6774) - ((((((~(v6702) & ~(v6706)) == 1) ? 0x1 : 0x0) & ((v6916 == 1) ? 0x1 : 0x0)) | (((~(v6833) & ~(v6837)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6774))))
  t184 = (v6760 & v6966)
  t185 = -(v6975)
  t186 = (v6979 + v6968)
  t187 = zext<?>(v6996)
  t188 = (v6997 << 0x3a)
  t189 = (v6987 + v6999)
  t190 = (v7063 * v7065)
  t191 = (v7071 - v7067)
  t192 = (v7055 - v7087)
  t193 = -(v7087)
  t194 = (v7087 + v7053)
  t195 = (v7109 - v7053)
  t196 = (v6477 * v3139)
  t197 = -(v7166)
  t198 = (v7211 - v7213)
  t199 = (v7229 - v7213)
  t200 = (v7249 + v7247)
  t201 = (v7213 + v2792)
  t202 = (v7275 + v7267)
  t203 = (v7310 * v7065)
  t204 = (v7316 * v7065)
  t205 = (v7322 + v7318)
  t206 = (v7344 + v7336)
  t207 = (v7366 + v7358)
  t208 = (v7388 + v7380)
  t209 = (v7410 + v7402)
  t210 = (v7432 + v7424)
  t211 = (v7312 + v2981)
  t212 = (v7502 + v7494)
  t213 = (v7504 + v6841)
  t214 = extract<63:56>(v2048)
  t215 = extract<55:48>(v2048)
  t216 = extract<47:40>(v2048)
  t217 = extract<39:32>(v2048)
  t218 = extract<31:24>(v2048)
  t219 = extract<23:16>(v2048)
  t220 = extract<15:8>(v2048)
  t221 = extract<63:56>(v2050)
  t222 = extract<55:48>(v2050)
  t223 = extract<47:40>(v2050)
  t224 = extract<39:32>(v2050)
  t225 = extract<31:24>(v2050)
  t226 = extract<23:16>(v2050)
  t227 = extract<15:8>(v2050)
  t228 = extract<63:56>(v2054)
  t229 = extract<55:48>(v2054)
  t230 = extract<47:40>(v2054)
  t231 = extract<39:32>(v2054)
  t232 = extract<31:24>(v2054)
  t233 = extract<23:16>(v2054)
  t234 = extract<15:8>(v2054)
  t235 = extract<63:56>(v2058)
  t236 = extract<55:48>(v2058)
  t237 = extract<47:40>(v2058)
  t238 = extract<39:32>(v2058)
  t239 = extract<31:24>(v2058)
  t240 = extract<23:16>(v2058)
  t241 = extract<15:8>(v2058)
  t242 = extract<63:56>(v2056)
  t243 = extract<55:48>(v2056)
  t244 = extract<47:40>(v2056)
  t245 = extract<39:32>(v2056)
  t246 = extract<31:24>(v2056)
  t247 = extract<23:16>(v2056)
  t248 = extract<15:8>(v2056)
  t249 = extract<63:56>(v2051)
  t250 = extract<55:48>(v2051)
  t251 = extract<47:40>(v2051)
  t252 = extract<39:32>(v2051)
  t253 = extract<31:24>(v2051)
  t254 = extract<23:16>(v2051)
  t255 = extract<15:8>(v2051)
  t256 = extract<63:56>(v2053)
  t257 = extract<55:48>(v2053)
  t258 = extract<47:40>(v2053)
  t259 = extract<39:32>(v2053)
  t260 = extract<31:24>(v2053)
  t261 = extract<23:16>(v2053)
  t262 = extract<15:8>(v2053)
  t263 = extract<63:56>(v2055)
  t264 = extract<55:48>(v2055)
  t265 = extract<47:40>(v2055)
  t266 = extract<39:32>(v2055)
  t267 = extract<31:24>(v2055)
  t268 = extract<23:16>(v2055)
  t269 = extract<15:8>(v2055)
  t270 = extract<63:56>(v2057)
  t271 = extract<55:48>(v2057)
  t272 = extract<47:40>(v2057)
  t273 = extract<39:32>(v2057)
  t274 = extract<31:24>(v2057)
  t275 = extract<23:16>(v2057)
  t276 = extract<15:8>(v2057)
  t277 = extract<63:56>(v2403)
  t278 = extract<55:48>(v2403)
  t279 = extract<47:40>(v2403)
  t280 = extract<39:32>(v2403)
  t281 = extract<31:24>(v2403)
  t282 = extract<23:16>(v2403)
  t283 = extract<15:8>(v2403)
  t284 = extract<63:56>(v2059)
  t285 = extract<55:48>(v2059)
  t286 = extract<47:40>(v2059)
  t287 = extract<39:32>(v2059)
  t288 = extract<31:24>(v2059)
  t289 = extract<23:16>(v2059)
  t290 = extract<15:8>(v2059)
  t291 = extract<63:56>(v2049)
  t292 = extract<55:48>(v2049)
  t293 = extract<47:40>(v2049)
  t294 = extract<39:32>(v2049)
  t295 = extract<31:24>(v2049)
  t296 = extract<23:16>(v2049)
  t297 = extract<15:8>(v2049)
  t298 = extract<63:56>(v2805)
  t299 = extract<55:48>(v2805)
  t300 = extract<47:40>(v2805)
  t301 = extract<39:32>(v2805)
  t302 = extract<31:24>(v2805)
  t303 = extract<23:16>(v2805)
  t304 = extract<15:8>(v2805)
  t305 = extract<63:56>(v2924)
  t306 = extract<55:48>(v2924)
  t307 = extract<47:40>(v2924)
  t308 = extract<39:32>(v2924)
  t309 = extract<31:24>(v2924)
  t310 = extract<23:16>(v2924)
  t311 = extract<15:8>(v2924)
  t312 = extract<63:56>(v2968)
  t313 = extract<55:48>(v2968)
  t314 = extract<47:40>(v2968)
  t315 = extract<39:32>(v2968)
  t316 = extract<31:24>(v2968)
  t317 = extract<23:16>(v2968)
  t318 = extract<15:8>(v2968)
  t319 = extract<63:56>(v3007)
  t320 = extract<55:48>(v3007)
  t321 = extract<47:40>(v3007)
  t322 = extract<39:32>(v3007)
  t323 = extract<31:24>(v3007)
  t324 = extract<23:16>(v3007)
  t325 = extract<15:8>(v3007)
  t326 = extract<63:56>(v3082)
  t327 = extract<55:48>(v3082)
  t328 = extract<47:40>(v3082)
  t329 = extract<39:32>(v3082)
  t330 = extract<31:24>(v3082)
  t331 = extract<23:16>(v3082)
  t332 = extract<15:8>(v3082)
  t333 = extract<63:56>(v3101)
  t334 = extract<55:48>(v3101)
  t335 = extract<47:40>(v3101)
  t336 = extract<39:32>(v3101)
  t337 = extract<31:24>(v3101)
  t338 = extract<23:16>(v3101)
  t339 = extract<15:8>(v3101)
  t340 = extract<63:56>(v3120)
  t341 = extract<55:48>(v3120)
  t342 = extract<47:40>(v3120)
  t343 = extract<39:32>(v3120)
  t344 = extract<31:24>(v3120)
  t345 = extract<23:16>(v3120)
  t346 = extract<15:8>(v3120)
  t347 = extract<63:56>(v3139)
  t348 = extract<55:48>(v3139)
  t349 = extract<47:40>(v3139)
  t350 = extract<39:32>(v3139)
  t351 = extract<31:24>(v3139)
  t352 = extract<23:16>(v3139)
  t353 = extract<15:8>(v3139)
  t354 = (v4860 - v4867)
  t355 = (extract<31:0>(v4886) & extract<31:0>(v4803))
  t356 = extract<63:56>(v4931)
  t357 = extract<55:48>(v4931)
  t358 = extract<47:40>(v4931)
  t359 = extract<39:32>(v4931)
  t360 = extract<31:24>(v4930)
  t361 = extract<23:16>(v4930)
  t362 = extract<15:8>(v4930)
  t363 = extract<63:56>(v5303)
  t364 = extract<55:48>(v5303)
  t365 = extract<47:40>(v5303)
  t366 = extract<39:32>(v5303)
  t367 = extract<31:24>(v5303)
  t368 = extract<23:16>(v5303)
  t369 = extract<15:8>(v5303)
  t370 = extract<63:56>(v5747)
  t371 = extract<55:48>(v5747)
  t372 = extract<47:40>(v5747)
  t373 = extract<39:32>(v5747)
  t374 = extract<31:24>(v5747)
  t375 = extract<23:16>(v5747)
  t376 = extract<15:8>(v5747)
  t377 = extract<63:56>(v6277)
  t378 = extract<55:48>(v6277)
  t379 = extract<47:40>(v6277)
  t380 = extract<39:32>(v6277)
  t381 = extract<31:24>(v6277)
  t382 = extract<23:16>(v6277)
  t383 = extract<15:8>(v6277)
  t384 = (0xed & v4930)
  t385 = extract<63:56>(v6512)
  t386 = extract<55:48>(v6512)
  t387 = extract<47:40>(v6512)
  t388 = extract<39:32>(v6512)
  t389 = extract<31:24>(v6512)
  t390 = extract<23:16>(v6512)
  t391 = extract<15:8>(v6512)
  t392 = extract<63:56>(v6545)
  t393 = extract<55:48>(v6545)
  t394 = extract<47:40>(v6545)
  t395 = extract<39:32>(v6545)
  t396 = extract<31:24>(v6545)
  t397 = extract<23:16>(v6545)
  t398 = extract<15:8>(v6545)
  t399 = extract<31:0>(v6566)
  t400 = extract<63:56>(v6591)
  t401 = extract<55:48>(v6591)
  t402 = extract<47:40>(v6591)
  t403 = extract<39:32>(v6591)
  t404 = extract<31:24>(v6591)
  t405 = extract<23:16>(v6591)
  t406 = extract<15:8>(v6591)
  t407 = (v6606 & 0x1fffffff)
  t408 = (v6576 & 0x1fffffff)
  t409 = extract<31:0>(v6647)
  t410 = (v6654 & 0x1fffffff)
  t411 = -(v6619)
  t412 = (v6665 & 0x1fffffff)
  t413 = -(extract<31:0>(v6708))
  t414 = (0x1fffffff & v6736)
  t415 = (v6745 - v6720)
  t416 = extract<63:56>(v6841)
  t417 = extract<55:48>(v6841)
  t418 = extract<47:40>(v6841)
  t419 = extract<39:32>(v6841)
  t420 = extract<31:24>(v6841)
  t421 = extract<23:16>(v6841)
  t422 = extract<15:8>(v6841)
  t423 = extract<63:56>(v6439)
  t424 = extract<55:48>(v6439)
  t425 = extract<47:40>(v6439)
  t426 = extract<39:32>(v6439)
  t427 = extract<31:24>(v6439)
  t428 = extract<23:16>(v6439)
  t429 = extract<15:8>(v6439)
  t430 = extract<63:56>(v6865)
  t431 = extract<55:48>(v6865)
  t432 = extract<47:40>(v6865)
  t433 = extract<39:32>(v6865)
  t434 = extract<31:24>(v6865)
  t435 = extract<23:16>(v6865)
  t436 = extract<15:8>(v6865)
  t437 = extract<63:56>(v6878)
  t438 = extract<55:48>(v6878)
  t439 = extract<47:40>(v6878)
  t440 = extract<39:32>(v6878)
  t441 = extract<31:24>(v6878)
  t442 = extract<23:16>(v6878)
  t443 = extract<15:8>(v6878)
  t444 = (v6668 + extract<31:0>(v6708))
  t445 = -(v6893)
  t446 = (v6902 & 0x1fffffff)
  t447 = (extract<7:0>(v6774) - ((((((~(v6702) & ~(v6706)) == 1) ? 0x1 : 0x0) & ((v6916 == 1) ? 0x1 : 0x0)) | (((~(v6833) & ~(v6837)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6774)))
  t448 = zext<?>(v6995)
  t449 = extract<63:56>(v7032)
  t450 = extract<55:48>(v7032)
  t451 = extract<47:40>(v7032)
  t452 = extract<39:32>(v7032)
  t453 = extract<31:24>(v7032)
  t454 = extract<23:16>(v7032)
  t455 = extract<15:8>(v7032)
  t456 = extract<63:56>(v7147)
  t457 = extract<55:48>(v7147)
  t458 = extract<47:40>(v7147)
  t459 = extract<39:32>(v7147)
  t460 = extract<31:24>(v7147)
  t461 = extract<23:16>(v7147)
  t462 = extract<15:8>(v7147)
  t463 = extract<63:56>(v7192)
  t464 = extract<55:48>(v7192)
  t465 = extract<47:40>(v7192)
  t466 = extract<39:32>(v7192)
  t467 = extract<31:24>(v7192)
  t468 = extract<23:16>(v7192)
  t469 = extract<15:8>(v7192)
  t470 = extract<63:56>(v7291)
  t471 = extract<55:48>(v7291)
  t472 = extract<47:40>(v7291)
  t473 = extract<39:32>(v7291)
  t474 = extract<31:24>(v7291)
  t475 = extract<23:16>(v7291)
  t476 = extract<15:8>(v7291)
  t477 = extract<7:0>(v7580)
  t478 = (0x2 * extract<7:0>(v7580))
  t479 = (0x3 * extract<7:0>(v7580))
  t480 = (0x4 * extract<7:0>(v7580))
  t481 = (0x5 * extract<7:0>(v7580))
  t482 = (0x6 * extract<7:0>(v7580))
  t483 = (0x7 * extract<7:0>(v7580))
  t484 = (0x8 * extract<7:0>(v7580))
  t485 = (0x9 * extract<7:0>(v7580))
  t486 = (0xa * extract<7:0>(v7580))
  t487 = (0xb * extract<7:0>(v7580))
  t488 = (0xc * extract<7:0>(v7580))
  t489 = (0xd * extract<7:0>(v7580))
  t490 = (0xe * extract<7:0>(v7580))
  t491 = (0xf * extract<7:0>(v7580))
  t492 = (0x10 * extract<7:0>(v7580))
  t493 = (0x11 * extract<7:0>(v7580))
  t494 = (0x12 * extract<7:0>(v7580))
  t495 = (0x13 * extract<7:0>(v7580))
  t496 = (0x14 * extract<7:0>(v7580))
  t497 = (0x15 * extract<7:0>(v7580))
  t498 = (0x16 * extract<7:0>(v7580))
  t499 = (0x17 * extract<7:0>(v7580))
  t500 = (0x18 * extract<7:0>(v7580))
  t501 = (0x19 * extract<7:0>(v7580))
  t502 = (0x1a * extract<7:0>(v7580))
  t503 = (0x1b * extract<7:0>(v7580))
  t504 = (0x1c * extract<7:0>(v7580))
  t505 = (0x1d * extract<7:0>(v7580))
  t506 = (0x1e * extract<7:0>(v7580))
  t507 = (0x1f * extract<7:0>(v7580))
  t508 = (0x20 * extract<7:0>(v7580))
  t509 = (0x21 * extract<7:0>(v7580))
  t510 = (0x22 * extract<7:0>(v7580))
  t511 = (0x23 * extract<7:0>(v7580))
  t512 = (0x24 * extract<7:0>(v7580))
  t513 = (0x25 * extract<7:0>(v7580))
  t514 = (0x26 * extract<7:0>(v7580))
  t515 = (0x27 * extract<7:0>(v7580))
  t516 = (0x28 * extract<7:0>(v7580))
  t517 = (0x29 * extract<7:0>(v7580))
  t518 = (0x2a * extract<7:0>(v7580))
  t519 = (0x2b * extract<7:0>(v7580))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140045b7b: mov rax, qword ptr [r12]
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

    // 0x141f1b903: add rcx, rdi
    rcx = v2941;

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
    r11 = v3020;

    // 0x141f1b995: add r13, rcx
    r13 = v3022;

    // 0x141f1b99f: add r10, rcx
    r10 = v3024;

    // 0x141f1b9a6: add rdi, rcx
    rdi = v3026;

    // 0x141f1b9d1: mov rsi, rax
    rsi = v2831;

    // 0x141f1ba00: mov rsi, rdi
    rsi = v3218;

    // 0x141f1ba03: mov r8, rdi
    r8 = v3218;

    // 0x141f1ba21: or rbx, rsi
    rbx = v3233;

    // 0x141f1ba27: mov rsi, r8
    rsi = v3242;

    // 0x141f1ba4c: add rbx, rcx
    rbx = v3353;

    // 0x141f1ba5c: mov rsi, r9
    rsi = v2981;

    // 0x141f1ba8f: mov r8, rsi
    r8 = v3425;

    // 0x141f1bb05: add r10, rcx
    r10 = v3437;

    // 0x141f1bb2c: sub rdx, rcx
    rdx = v3614;

    // 0x141f1bb3f: add r10, rcx
    r10 = v3640;

    // 0x141f1bb46: add r10, rsi
    r10 = v3648;

    // 0x141f1bb49: mov r15, qword ptr [rbp - 0x80]
    r15 = v2994;

    // 0x141f1bb4d: mov rdi, r15
    rdi = v3668;

    // 0x141f1bb5e: mov rax, rdi
    rax = v3672;

    // 0x141f1bb64: mov r11, rax
    r11 = v3683;

    // 0x141f1bb79: mov rax, r15
    rax = v3668;

    // 0x141f1bb97: add rax, r11
    rax = v3688;

    // 0x141f1bba6: mov r9, rax
    r9 = v3745;

    // 0x141f1bbac: add r9, r9
    r9 = v3765;

    // 0x141f1bbaf: lea rcx, [rax + rsi]
    rcx = v3761;

    // 0x141f1bbb3: mov rdi, rcx
    rdi = v3780;

    // 0x141f1bbb6: sub rcx, r9
    rcx = v3780;

    // 0x141f1bbbc: mov r12, rax
    r12 = v3745;

    // 0x141f1bc06: mov r11, r15
    r11 = v3668;

    // 0x141f1bc09: mov rsi, r15
    rsi = v3668;

    // 0x141f1bc0f: mov rcx, r15
    rcx = v3668;

    // 0x141f1bc20: mov rax, rdi
    rax = v3944;

    // 0x141f1bc2e: mov r15, r9
    r15 = v3957;

    // 0x141f1bc3c: add r15, r14
    r15 = v3970;

    // 0x141f1bc3f: mov r8, r15
    r8 = v3974;

    // 0x141f1bc42: add r15, rax
    r15 = v3950;

    // 0x141f1bc62: add rax, rax
    rax = v4010;

    // 0x141f1bc6f: add r15, r13
    r15 = v4025;

    // 0x141f1bc72: mov r13, r15
    r13 = v4027;

    // 0x141f1bc75: sub r15, rax
    r15 = v4027;

    // 0x141f1bcae: mov rcx, rdx
    rcx = v4001;

    // 0x141f1bd0c: mov r14, qword ptr [rbp - 0x10]
    r14 = v2877;

    // 0x141f1bd1e: mov r13, qword ptr [rbp - 0x18]
    r13 = v2835;

    // 0x141f1bd2f: sub rcx, r15
    rcx = v4317;

    // 0x141f1bd3f: add r15, r12
    r15 = v3908;

    // 0x141f1bd42: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3175;

    // 0x141f1bd4a: add rdx, r15
    rdx = v4343;

    // 0x141f1bd5c: mov rax, qword ptr [rbp - 0x50]
    rax = v3475;

    // 0x141f1bd6b: mov rax, qword ptr [rbp - 0x20]
    rax = v3490;

    // 0x141f1bd73: mov rbx, rcx
    rbx = v4365;

    // 0x141f1bd84: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2818;

    // 0x141f1bd88: mov rax, rdx
    rax = v4414;

    // 0x141f1bd9f: add rsi, qword ptr [rbp - 0x88]
    rsi = v3063;

    // 0x141f1bdbb: mov r10, rdx
    r10 = v4485;

    // 0x141f1bdd2: mov r15, qword ptr [rbp - 0x38]
    r15 = v3007;

    // 0x141f1bdd6: mov rdx, r15
    rdx = v4513;

    // 0x141f1bdd9: xor rdx, rax
    rdx = t1;

    // 0x141f1bddc: imul rdx, rax
    rdx = t2;

    // 0x141f1bde0: mov rcx, rdx
    rcx = v4524;

    // 0x141f1bde3: shr rcx, 0x3c
    rcx = t3;

    // 0x141f1bde7: mov rsi, rdx
    rsi = v4524;

    // 0x141f1bdea: shr rsi, 0x20
    rsi = t4;

    // 0x141f1bdee: shr rsi, cl
    rsi = t5;

    // 0x141f1bdf5: imul rbx, rcx
    rbx = v4503;

    // 0x141f1bdf9: xor rsi, rdx
    rsi = t6;

    // 0x141f1bdfc: imul rsi, rax
    rsi = t7;

    // 0x141f1be0a: mov rdi, r15
    rdi = v4513;

    // 0x141f1be0d: xor rdi, rax
    rdi = t8;

    // 0x141f1be10: imul rdi, rax
    rdi = t9;

    // 0x141f1be14: mov rcx, rdi
    rcx = v4581;

    // 0x141f1be17: shr rcx, 0x3c
    rcx = t10;

    // 0x141f1be1b: mov rdx, rdi
    rdx = v4581;

    // 0x141f1be1e: shr rdx, 0x20
    rdx = t11;

    // 0x141f1be22: shr rdx, cl
    rdx = t12;

    // 0x141f1be25: xor rdx, rdi
    rdx = t13;

    // 0x141f1be28: imul rdx, rax
    rdx = t14;

    // 0x141f1be2c: xor rsi, rdx
    rsi = t15;

    // 0x141f1be39: mov r9, r15
    r9 = v4513;

    // 0x141f1be3c: xor r9, r8
    r9 = t16;

    // 0x141f1be3f: imul r9, r8
    r9 = t17;

    // 0x141f1be43: mov rcx, r9
    rcx = v4639;

    // 0x141f1be46: shr rcx, 0x3c
    rcx = t18;

    // 0x141f1be4a: mov rdi, r9
    rdi = v4639;

    // 0x141f1be4d: shr rdi, 0x20
    rdi = t19;

    // 0x141f1be51: shr rdi, cl
    rdi = t20;

    // 0x141f1be5e: add rax, rsi
    rax = t21;

    // 0x141f1be61: xor rdi, r9
    rdi = t22;

    // 0x141f1be64: imul rdi, r8
    rdi = t23;

    // 0x141f1be68: xor rdi, rdx
    rdi = t24;

    // 0x141f1be75: mov r8, r15
    r8 = v4513;

    // 0x141f1be78: xor r8, rsi
    r8 = t25;

    // 0x141f1be7b: imul r8, rsi
    r8 = t26;

    // 0x141f1be7f: mov rcx, r8
    rcx = v4707;

    // 0x141f1be82: shr rcx, 0x3c
    rcx = t27;

    // 0x141f1be86: mov r9, r8
    r9 = v4707;

    // 0x141f1be89: shr r9, 0x20
    r9 = t28;

    // 0x141f1be8d: shr r9, cl
    r9 = t29;

    // 0x141f1be9a: xor rcx, rdi
    rcx = t30;

    // 0x141f1be9d: xor r9, r8
    r9 = t31;

    // 0x141f1bea0: imul r9, rsi
    r9 = t32;

    // 0x141f1bea4: xor r9, rdx
    r9 = t33;

    // 0x141f1beb1: xor rdi, r9
    rdi = t34;

    // 0x141f1bec1: or rdi, rcx
    rdi = t35;

    // 0x141f1bec4: sete sil
    rsi = t36;

    // 0x141f1bed2: mov r9, r15
    r9 = v4513;

    // 0x141f1bed5: xor r9, rdi
    r9 = t37;

    // 0x141f1bed8: imul r9, rdi
    r9 = t38;

    // 0x141f1bedc: mov rcx, r9
    rcx = v4816;

    // 0x141f1bedf: mov r15, r9
    r15 = v4816;

    // 0x141f1bee2: shr rcx, 0x3c
    rcx = t39;

    // 0x141f1bee6: shr r9, 0x20
    r9 = t40;

    // 0x141f1beea: shr r9, cl
    r9 = t41;

    // 0x141f1bef1: xor r9, r15
    r9 = t42;

    // 0x141f1bef4: imul r9, rdi
    r9 = t43;

    // 0x141f1bef8: xor r9, rdx
    r9 = t44;

    // 0x141f1bf0a: sete dl
    rdx = t45;

    // 0x141f1bf0d: mov r9, rdx
    r9 = v4884;

    // 0x141f1bf1a: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2968;

    // 0x141f1bf21: mov r8, r12
    r8 = v4890;

    // 0x141f1bf24: xor r8, rdx
    r8 = t46;

    // 0x141f1bf27: imul r8, rdx
    r8 = t47;

    // 0x141f1bf2b: mov rcx, r8
    rcx = v4901;

    // 0x141f1bf2e: shr rcx, 0x3c
    rcx = t48;

    // 0x141f1bf32: mov rdi, r8
    rdi = v4901;

    // 0x141f1bf35: shr rdi, 0x20
    rdi = t49;

    // 0x141f1bf39: shr rdi, cl
    rdi = t50;

    // 0x141f1bf3c: and r9d, esi
    r9 = t51;

    // 0x141f1bf3f: mov rbx, r9
    rbx = v4931;

    // 0x141f1bf46: xor rdi, r8
    rdi = t52;

    // 0x141f1bf49: imul rdi, rdx
    rdi = t53;

    // 0x141f1bf57: mov r8, r12
    r8 = v4890;

    // 0x141f1bf5a: xor r8, rsi
    r8 = t54;

    // 0x141f1bf5d: imul r8, rsi
    r8 = t55;

    // 0x141f1bf61: mov rcx, r8
    rcx = v4973;

    // 0x141f1bf64: shr rcx, 0x3c
    rcx = t56;

    // 0x141f1bf68: mov rdx, r8
    rdx = v4973;

    // 0x141f1bf6b: shr rdx, 0x20
    rdx = t57;

    // 0x141f1bf6f: shr rdx, cl
    rdx = t58;

    // 0x141f1bf72: xor rdx, r8
    rdx = t59;

    // 0x141f1bf75: imul rdx, rsi
    rdx = t60;

    // 0x141f1bf79: xor rdi, rdx
    rdi = t61;

    // 0x141f1bf86: xor rsi, rdi
    rsi = t62;

    // 0x141f1bf93: mov r9, r12
    r9 = v4890;

    // 0x141f1bf96: xor r9, r8
    r9 = t63;

    // 0x141f1bf99: imul r9, r8
    r9 = t64;

    // 0x141f1bf9d: mov rcx, r9
    rcx = v5040;

    // 0x141f1bfa0: shr rcx, 0x3c
    rcx = t65;

    // 0x141f1bfa4: mov rdi, r9
    rdi = v5040;

    // 0x141f1bfa7: shr rdi, 0x20
    rdi = t66;

    // 0x141f1bfab: shr rdi, cl
    rdi = t67;

    // 0x141f1bfae: xor rdi, r9
    rdi = t68;

    // 0x141f1bfb1: imul rdi, r8
    rdi = t69;

    // 0x141f1bfb5: xor rdi, rdx
    rdi = t70;

    // 0x141f1bfc2: mov r9, r12
    r9 = v4890;

    // 0x141f1bfc5: xor r9, r8
    r9 = t71;

    // 0x141f1bfc8: imul r9, r8
    r9 = t72;

    // 0x141f1bfcc: mov rcx, r9
    rcx = v5098;

    // 0x141f1bfcf: shr rcx, 0x3c
    rcx = t73;

    // 0x141f1bfd3: mov r10, r9
    r10 = v5098;

    // 0x141f1bfd6: shr r10, 0x20
    r10 = t74;

    // 0x141f1bfda: shr r10, cl
    r10 = t75;

    // 0x141f1bfe7: xor rcx, rdi
    rcx = t76;

    // 0x141f1bfea: or rcx, rsi
    rcx = t77;

    // 0x141f1bfed: xor r10, r9
    r10 = t78;

    // 0x141f1bff0: imul r10, r8
    r10 = t79;

    // 0x141f1bff4: xor r10, rdx
    r10 = t80;

    // 0x141f1c001: xor rdi, r10
    rdi = t81;

    // 0x141f1c004: imul rax, rbx
    rax = t82;

    // 0x141f1c025: sub rsi, rax
    rsi = t83;

    // 0x141f1c02c: or rdi, rcx
    rdi = t84;

    // 0x141f1c034: sete cl
    rcx = t85;

    // 0x141f1c03a: mov r9, rcx
    r9 = v5232;

    // 0x141f1c04b: mov r8, r12
    r8 = v4890;

    // 0x141f1c04e: xor r8, rdi
    r8 = t86;

    // 0x141f1c051: imul r8, rdi
    r8 = t87;

    // 0x141f1c055: mov rcx, r8
    rcx = v5263;

    // 0x141f1c058: shr rcx, 0x3c
    rcx = t88;

    // 0x141f1c05c: mov r10, r8
    r10 = v5263;

    // 0x141f1c05f: shr r10, 0x20
    r10 = t89;

    // 0x141f1c063: shr r10, cl
    r10 = t90;

    // 0x141f1c066: xor r10, r8
    r10 = t91;

    // 0x141f1c069: imul r10, rdi
    r10 = t92;

    // 0x141f1c06d: xor r10, rdx
    r10 = t93;

    // 0x141f1c077: add rsi, rax
    rsi = v5170;

    // 0x141f1c07a: mov rax, r10
    rax = v5303;

    // 0x141f1c07d: sub rax, rsi
    rax = t94;

    // 0x141f1c08a: add r11, rax
    r11 = t95;

    // 0x141f1c09b: mov rdx, r12
    rdx = v4890;

    // 0x141f1c09e: xor rdx, rax
    rdx = t96;

    // 0x141f1c0a1: imul rdx, rax
    rdx = t97;

    // 0x141f1c0a5: mov rcx, rdx
    rcx = v5364;

    // 0x141f1c0a8: shr rcx, 0x3c
    rcx = t98;

    // 0x141f1c0ac: mov rdi, rdx
    rdi = v5364;

    // 0x141f1c0af: shr rdi, 0x20
    rdi = t99;

    // 0x141f1c0b3: shr rdi, cl
    rdi = t100;

    // 0x141f1c0b6: add r11, rsi
    r11 = v5321;

    // 0x141f1c0b9: xor rdi, rdx
    rdi = t101;

    // 0x141f1c0bc: imul rdi, rax
    rdi = t102;

    // 0x141f1c0ca: mov rsi, r12
    rsi = v4890;

    // 0x141f1c0cd: xor rsi, rdx
    rsi = t103;

    // 0x141f1c0d0: imul rsi, rdx
    rsi = t104;

    // 0x141f1c0d4: mov rcx, rsi
    rcx = v5423;

    // 0x141f1c0d7: shr rcx, 0x3c
    rcx = t105;

    // 0x141f1c0db: mov rax, rsi
    rax = v5423;

    // 0x141f1c0de: shr rax, 0x20
    rax = t106;

    // 0x141f1c0e2: shr rax, cl
    rax = t107;

    // 0x141f1c0e5: xor rax, rsi
    rax = t108;

    // 0x141f1c0e8: imul rax, rdx
    rax = t109;

    // 0x141f1c0ec: xor rdi, rax
    rdi = t110;

    // 0x141f1c0f9: xor rdx, rdi
    rdx = t111;

    // 0x141f1c106: mov r9, r12
    r9 = v4890;

    // 0x141f1c109: xor r9, rdi
    r9 = t112;

    // 0x141f1c10c: imul r9, rdi
    r9 = t113;

    // 0x141f1c110: mov rcx, r9
    rcx = v5490;

    // 0x141f1c113: shr rcx, 0x3c
    rcx = t114;

    // 0x141f1c117: mov rsi, r9
    rsi = v5490;

    // 0x141f1c11a: shr rsi, 0x20
    rsi = t115;

    // 0x141f1c11e: shr rsi, cl
    rsi = t116;

    // 0x141f1c121: xor rsi, r9
    rsi = t117;

    // 0x141f1c124: imul rsi, rdi
    rsi = t118;

    // 0x141f1c128: xor rsi, rax
    rsi = t119;

    // 0x141f1c135: mov r9, r12
    r9 = v4890;

    // 0x141f1c138: xor r9, rdi
    r9 = t120;

    // 0x141f1c13b: imul r9, rdi
    r9 = t121;

    // 0x141f1c13f: mov rcx, r9
    rcx = v5548;

    // 0x141f1c142: shr rcx, 0x3c
    rcx = t122;

    // 0x141f1c146: mov r10, r9
    r10 = v5548;

    // 0x141f1c149: shr r10, 0x20
    r10 = t123;

    // 0x141f1c14d: shr r10, cl
    r10 = t124;

    // 0x141f1c15a: xor rcx, rsi
    rcx = t125;

    // 0x141f1c15d: or rcx, rdx
    rcx = t126;

    // 0x141f1c160: xor r10, r9
    r10 = t127;

    // 0x141f1c163: imul r10, rdi
    r10 = t128;

    // 0x141f1c167: xor r10, rax
    r10 = t129;

    // 0x141f1c174: xor rdx, r10
    rdx = t130;

    // 0x141f1c177: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3562;

    // 0x141f1c18a: sub rbx, r11
    rbx = t131;

    // 0x141f1c19b: or rdx, rcx
    rdx = t132;

    // 0x141f1c19e: sete sil
    rsi = t133;

    // 0x141f1c1a2: mov r8, rsi
    r8 = v5672;

    // 0x141f1c1af: mov rsi, r12
    rsi = v4890;

    // 0x141f1c1b2: xor rsi, rdx
    rsi = t134;

    // 0x141f1c1b5: imul rsi, rdx
    rsi = t135;

    // 0x141f1c1b9: mov rcx, rsi
    rcx = v5687;

    // 0x141f1c1bc: shr rcx, 0x3c
    rcx = t136;

    // 0x141f1c1c0: mov r9, rsi
    r9 = v5687;

    // 0x141f1c1c3: shr r9, 0x20
    r9 = t137;

    // 0x141f1c1c7: shr r9, cl
    r9 = t138;

    // 0x141f1c1cd: mov r10, r8
    r10 = v5716;

    // 0x141f1c1d4: xor r9, rsi
    r9 = t139;

    // 0x141f1c1d7: imul r9, rdx
    r9 = t140;

    // 0x141f1c1db: xor r9, rax
    r9 = t141;

    // 0x141f1c1e5: mov rdx, r9
    rdx = v5747;

    // 0x141f1c1e8: sub rdx, r11
    rdx = t142;

    // 0x141f1c1eb: sub rdx, rbx
    rdx = v5767;

    // 0x141f1c1f8: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4382;

    // 0x141f1c1ff: mov r9, r14
    r9 = v5785;

    // 0x141f1c202: xor r9, rsi
    r9 = v5783;

    // 0x141f1c209: mov rcx, r9
    rcx = v5796;

    // 0x141f1c210: mov rdi, r9
    rdi = v5796;

    // 0x141f1c224: add r8, rdx
    r8 = t143;

    // 0x141f1c238: mov rsi, r14
    rsi = v5785;

    // 0x141f1c23b: xor rsi, rdx
    rsi = v5846;

    // 0x141f1c242: mov rcx, rsi
    rcx = v5857;

    // 0x141f1c249: mov r15, rsi
    r15 = v5857;

    // 0x141f1c274: mov rsi, r14
    rsi = v5785;

    // 0x141f1c277: xor rsi, rdx
    rsi = v5913;

    // 0x141f1c27e: mov rcx, rsi
    rcx = v5924;

    // 0x141f1c285: mov r15, rsi
    r15 = v5924;

    // 0x141f1c2ad: mov r10, qword ptr [rbp - 0x40]
    r10 = v3175;

    // 0x141f1c2b8: add rdx, r11
    rdx = v5393;

    // 0x141f1c2c5: sub rsi, rdx
    rsi = t144;

    // 0x141f1c2e5: mov rax, r14
    rax = v5785;

    // 0x141f1c2e8: xor rax, r9
    rax = v6041;

    // 0x141f1c2ef: mov rcx, rax
    rcx = v6052;

    // 0x141f1c2f6: mov r13, rax
    r13 = v6052;

    // 0x141f1c31f: mov r10, rcx
    r10 = v6123;

    // 0x141f1c32c: mov r9, r14
    r9 = v5785;

    // 0x141f1c32f: xor r9, rax
    r9 = v6127;

    // 0x141f1c336: mov rcx, r9
    rcx = v6138;

    // 0x141f1c33d: mov r13, r9
    r13 = v6138;

    // 0x141f1c358: sub r13, r11
    r13 = t145;

    // 0x141f1c35b: sub r13, rbx
    r13 = v6194;

    // 0x141f1c35e: sub r13, r8
    r13 = v6202;

    // 0x141f1c361: sub r13, rsi
    r13 = v6210;

    // 0x141f1c36e: add rax, r13
    rax = t146;

    // 0x141f1c371: add rdx, qword ptr [rbp - 0x98]
    rdx = t147;

    // 0x141f1c378: add rdx, rsi
    rdx = v6236;

    // 0x141f1c385: add rcx, rdx
    rcx = t148;

    // 0x141f1c390: add rcx, rax
    rcx = v6254;

    // 0x141f1c3a0: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2805;

    // 0x141f1c3a4: sub rcx, r12
    rcx = t149;

    // 0x141f1c3a7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5232;

    // 0x141f1c3ab: or rsi, qword ptr [rbp - 0x38]
    rsi = v5641;

    // 0x141f1c3b2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4931;

    // 0x141f1c3b6: and eax, edx
    rax = t150;

    // 0x141f1c3b8: or rsi, qword ptr [rbp - 0x20]
    rsi = v5716;

    // 0x141f1c3bc: or rax, rsi
    rax = v6329;

    // 0x141f1c3c3: imul rax, rcx
    rax = t151;

    // 0x141f1c3c7: or r10, qword ptr [rbp - 0x30]
    r10 = v6015;

    // 0x141f1c3cb: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2835;

    // 0x141f1c3d5: mov rdi, r14
    rdi = v5785;

    // 0x141f1c3db: sub rdi, r12
    rdi = t152;

    // 0x141f1c3de: sub rdi, rax
    rdi = t153;

    // 0x141f1c3e1: add rax, r12
    rax = t154;

    // 0x141f1c3e8: mov r8, r10
    r8 = v6365;

    // 0x141f1c3ef: add rdi, rax
    rdi = v6414;

    // 0x141f1c407: mov r10, qword ptr [rbp - 0x48]
    r10 = v5189;

    // 0x141f1c40b: or r10, rdx
    r10 = v6326;

    // 0x141f1c40e: or r10, rsi
    r10 = v6470;

    // 0x141f1c411: mov rax, qword ptr [rbp - 0x70]
    rax = v3082;

    // 0x141f1c415: imul rax, r10
    rax = t155;

    // 0x141f1c419: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3101;

    // 0x141f1c420: sub rdx, rax
    rdx = t156;

    // 0x141f1c427: add rax, r9
    rax = v6486;

    // 0x141f1c42a: add rax, rdx
    rax = v6504;

    // 0x141f1c431: mov rax, qword ptr [rbp - 0x68]
    rax = v4367;

    // 0x141f1c435: sub rax, r12
    rax = t152;

    // 0x141f1c43c: add rax, r12
    rax = v4890;

    // 0x141f1c446: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2924;

    // 0x141f1c44d: or eax, r9d
    rax = t157;

    // 0x141f1c450: lea ecx, [r14 + r9]
    rcx = t158;

    // 0x141f1c454: mov edx, ecx
    rdx = t158;

    // 0x141f1c458: mov rax, qword ptr [rbp - 0x78]
    rax = v3120;

    // 0x141f1c45c: imul rax, r10
    rax = t159;

    // 0x141f1c464: mov ebx, r9d
    rbx = t160;

    // 0x141f1c46c: and ebx, eax
    rbx = t161;

    // 0x141f1c46e: and edx, eax
    rdx = t162;

    // 0x141f1c478: mov r15, r14
    r15 = v5785;

    // 0x141f1c47f: mov rax, r9
    rax = v6566;

    // 0x141f1c482: shr rax, 0x1d
    rax = t163;

    // 0x141f1c486: mov r13d, eax
    r13 = t164;

    // 0x141f1c489: and r13d, r8d
    r13 = t165;

    // 0x141f1c48c: lea r11d, [r15 + rax]
    r11 = t166;

    // 0x141f1c490: or eax, r15d
    rax = t167;

    // 0x141f1c4a0: seta r12b
    r12 = t168;

    // 0x141f1c4a4: add r11d, esi
    r11 = t166;

    // 0x141f1c4a7: mov edx, r11d
    rdx = t166;

    // 0x141f1c4aa: and edx, r8d
    rdx = t169;

    // 0x141f1c4b0: sub r11d, r12d
    r11 = t170;

    // 0x141f1c4b3: and r8d, r11d
    r8 = t171;

    // 0x141f1c4b6: shl r11, 0x1d
    r11 = t172;

    // 0x141f1c4ba: or rcx, r11
    rcx = v6753;

    // 0x141f1c4c1: shr r9, 0x3a
    r9 = t173;

    // 0x141f1c4c8: or bl, r9b
    rbx = t174;

    // 0x141f1c4ce: seta r11b
    r11 = t175;

    // 0x141f1c4e9: mov r11, qword ptr [rbp - 0xf0]
    r11 = v2833;

    // 0x141f1c4f0: mov r15, qword ptr [rbp - 0xa0]
    r15 = v6277;

    // 0x141f1c4fe: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6512;

    // 0x141f1c506: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6545;

    // 0x141f1c511: seta dl
    rdx = t176;

    // 0x141f1c514: add eax, r12d
    rax = t177;

    // 0x141f1c517: neg eax
    rax = t178;

    // 0x141f1c51e: sete al
    rax = t179;

    // 0x141f1c521: add r14b, r9b
    r14 = t174;

    // 0x141f1c524: add r14b, sil
    r14 = t174;

    // 0x141f1c527: and r12b, al
    r12 = t180;

    // 0x141f1c52a: or r12b, dl
    r12 = t181;

    // 0x141f1c52d: add r12b, bl
    r12 = t182;

    // 0x141f1c530: sub r14b, r12b
    r14 = t183;

    // 0x141f1c53d: and rcx, rax
    rcx = t184;

    // 0x141f1c540: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6591;

    // 0x141f1c544: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3063;

    // 0x141f1c54b: sub rsi, rdx
    rsi = t185;

    // 0x141f1c54e: add rsi, rcx
    rsi = t186;

    // 0x141f1c551: movzx eax, r14b
    rax = t187;

    // 0x141f1c555: shl rax, 0x3a
    rax = t188;

    // 0x141f1c559: add rsi, rax
    rsi = t189;

    // 0x141f1c55c: mov r14, qword ptr [rbp - 0x58]
    r14 = v6365;

    // 0x141f1c564: mov rax, rdx
    rax = v6975;

    // 0x141f1c567: mov r9, qword ptr [rbp - 0x18]
    r9 = v6449;

    // 0x141f1c56b: add rax, r9
    rax = v7020;

    // 0x141f1c56e: add rax, rsi
    rax = v7024;

    // 0x141f1c578: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2994;

    // 0x141f1c57c: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3908;

    // 0x141f1c586: mov rax, rcx
    rax = v7055;

    // 0x141f1c589: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4931;

    // 0x141f1c58d: imul rax, rbx
    rax = t190;

    // 0x141f1c591: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4273;

    // 0x141f1c598: sub rsi, rax
    rsi = t191;

    // 0x141f1c59b: mov r8, qword ptr [rbp - 0x48]
    r8 = v5189;

    // 0x141f1c5a3: add rsi, rax
    rsi = v7067;

    // 0x141f1c5a6: sub rcx, rsi
    rcx = t192;

    // 0x141f1c5ae: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3218;

    // 0x141f1c5b5: sub rdx, rsi
    rdx = t193;

    // 0x141f1c5b8: lea rax, [rsi + rdi]
    rax = t194;

    // 0x141f1c5bc: sub rdx, rdi
    rdx = t195;

    // 0x141f1c5bf: add rax, rcx
    rax = v7117;

    // 0x141f1c5c2: sub rdx, rcx
    rdx = v7119;

    // 0x141f1c5c9: add rdx, rax
    rdx = v7127;

    // 0x141f1c5d3: imul r10, qword ptr [rbp - 0x100]
    r10 = t196;

    // 0x141f1c5db: mov rax, qword ptr [rbp - 0x50]
    rax = v4436;

    // 0x141f1c5df: sub rax, r10
    rax = t197;

    // 0x141f1c5e6: add r10, r9
    r10 = v7166;

    // 0x141f1c5e9: add r10, rax
    r10 = v7184;

    // 0x141f1c5fd: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5303;

    // 0x141f1c604: sub rax, rdx
    rax = t198;

    // 0x141f1c607: mov r9, qword ptr [rbp - 0x38]
    r9 = v5641;

    // 0x141f1c60f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5747;

    // 0x141f1c616: sub rcx, rdx
    rcx = t199;

    // 0x141f1c619: sub rcx, rax
    rcx = v7231;

    // 0x141f1c61c: mov rsi, rcx
    rsi = v7239;

    // 0x141f1c629: add rcx, rsi
    rcx = t200;

    // 0x141f1c62c: add rdx, qword ptr [rbp - 0x98]
    rdx = t201;

    // 0x141f1c633: add rdx, rax
    rdx = v7259;

    // 0x141f1c640: add rax, rdx
    rax = t202;

    // 0x141f1c643: mov r10, qword ptr [rbp - 0x20]
    r10 = v5716;

    // 0x141f1c64b: add rax, rcx
    rax = v7277;

    // 0x141f1c65f: imul rax, rbx
    rax = t203;

    // 0x141f1c66d: imul rdx, rbx
    rdx = t204;

    // 0x141f1c67b: add rcx, rdx
    rcx = t205;

    // 0x141f1c682: sub rdx, rcx
    rdx = v7318;

    // 0x141f1c68f: add rsi, rdx
    rsi = t206;

    // 0x141f1c697: sub rdx, rsi
    rdx = v7336;

    // 0x141f1c6a4: add rdi, rdx
    rdi = t207;

    // 0x141f1c6ab: sub rdx, rdi
    rdx = v7358;

    // 0x141f1c6b8: add r8, rdx
    r8 = t208;

    // 0x141f1c6bf: sub rdx, r8
    rdx = v7380;

    // 0x141f1c6cc: add r9, rdx
    r9 = t209;

    // 0x141f1c6d4: sub rdx, r9
    rdx = v7402;

    // 0x141f1c6e1: add r10, rdx
    r10 = t210;

    // 0x141f1c6e9: add rax, qword ptr [rbp - 0x90]
    rax = t211;

    // 0x141f1c6f0: add rax, rcx
    rax = v7446;

    // 0x141f1c6f3: add rax, rsi
    rax = v7454;

    // 0x141f1c6f6: add rax, rdi
    rax = v7462;

    // 0x141f1c6f9: add rax, r8
    rax = v7470;

    // 0x141f1c6fc: add rax, r9
    rax = v7478;

    // 0x141f1c6ff: add rax, r10
    rax = v7486;

    // 0x141f1c70c: add rcx, rax
    rcx = t212;

    // 0x141f1c70f: add rcx, r15
    rcx = t213;

    // 0x141f1c712: mov r12, r11
    r12 = v6839;

    // 0x141f1c71c: pop rbp
    rbp = v2057;

    // 0x140399a77: mov rsp, r12
    rsp = v7520;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6439;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6865;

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
    rsi = v6878;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7032;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7147;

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
    rdx = v7192;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140399a87: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t214;
    *(uint8_t*)0x7fff001fee4e = t215;
    *(uint8_t*)0x7fff001fee4d = t216;
    *(uint8_t*)0x7fff001fee4c = t217;
    *(uint8_t*)0x7fff001fee4b = t218;
    *(uint8_t*)0x7fff001fee4a = t219;
    *(uint8_t*)0x7fff001fee49 = t220;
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
    *(uint8_t*)0x7fff001fee77 = t221;
    *(uint8_t*)0x7fff001fee76 = t222;
    *(uint8_t*)0x7fff001fee75 = t223;
    *(uint8_t*)0x7fff001fee74 = t224;
    *(uint8_t*)0x7fff001fee73 = t225;
    *(uint8_t*)0x7fff001fee72 = t226;
    *(uint8_t*)0x7fff001fee71 = t227;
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
    *(uint8_t*)0x7fff001fee97 = t228;
    *(uint8_t*)0x7fff001fee96 = t229;
    *(uint8_t*)0x7fff001fee95 = t230;
    *(uint8_t*)0x7fff001fee94 = t231;
    *(uint8_t*)0x7fff001fee93 = t232;
    *(uint8_t*)0x7fff001fee92 = t233;
    *(uint8_t*)0x7fff001fee91 = t234;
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
    *(uint8_t*)0x7fff001feecf = t235;
    *(uint8_t*)0x7fff001feece = t236;
    *(uint8_t*)0x7fff001feecd = t237;
    *(uint8_t*)0x7fff001feecc = t238;
    *(uint8_t*)0x7fff001feecb = t239;
    *(uint8_t*)0x7fff001feeca = t240;
    *(uint8_t*)0x7fff001feec9 = t241;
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
    *(uint8_t*)0x7fff001fee27 = t242;
    *(uint8_t*)0x7fff001fee26 = t243;
    *(uint8_t*)0x7fff001fee25 = t244;
    *(uint8_t*)0x7fff001fee24 = t245;
    *(uint8_t*)0x7fff001fee23 = t246;
    *(uint8_t*)0x7fff001fee22 = t247;
    *(uint8_t*)0x7fff001fee21 = t248;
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
    *(uint8_t*)0x7fff001fef2f = t249;
    *(uint8_t*)0x7fff001fef2e = t250;
    *(uint8_t*)0x7fff001fef2d = t251;
    *(uint8_t*)0x7fff001fef2c = t252;
    *(uint8_t*)0x7fff001fef2b = t253;
    *(uint8_t*)0x7fff001fef2a = t254;
    *(uint8_t*)0x7fff001fef29 = t255;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t256;
    *(uint8_t*)0x7fff001fef3e = t257;
    *(uint8_t*)0x7fff001fef3d = t258;
    *(uint8_t*)0x7fff001fef3c = t259;
    *(uint8_t*)0x7fff001fef3b = t260;
    *(uint8_t*)0x7fff001fef3a = t261;
    *(uint8_t*)0x7fff001fef39 = t262;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t263;
    *(uint8_t*)0x7fff001fef46 = t264;
    *(uint8_t*)0x7fff001fef45 = t265;
    *(uint8_t*)0x7fff001fef44 = t266;
    *(uint8_t*)0x7fff001fef43 = t267;
    *(uint8_t*)0x7fff001fef42 = t268;
    *(uint8_t*)0x7fff001fef41 = t269;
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
    *(uint8_t*)0x7fff001fef67 = t270;
    *(uint8_t*)0x7fff001fef66 = t271;
    *(uint8_t*)0x7fff001fef65 = t272;
    *(uint8_t*)0x7fff001fef64 = t273;
    *(uint8_t*)0x7fff001fef63 = t274;
    *(uint8_t*)0x7fff001fef62 = t275;
    *(uint8_t*)0x7fff001fef61 = t276;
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
    *(uint8_t*)0x7fff001fef97 = t277;
    *(uint8_t*)0x7fff001fef96 = t278;
    *(uint8_t*)0x7fff001fef95 = t279;
    *(uint8_t*)0x7fff001fef94 = t280;
    *(uint8_t*)0x7fff001fef93 = t281;
    *(uint8_t*)0x7fff001fef92 = t282;
    *(uint8_t*)0x7fff001fef91 = t283;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t284;
    *(uint8_t*)0x7fff001fef9e = t285;
    *(uint8_t*)0x7fff001fef9d = t286;
    *(uint8_t*)0x7fff001fef9c = t287;
    *(uint8_t*)0x7fff001fef9b = t288;
    *(uint8_t*)0x7fff001fef9a = t289;
    *(uint8_t*)0x7fff001fef99 = t290;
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
    *(uint8_t*)0x7fff001fefb7 = t291;
    *(uint8_t*)0x7fff001fefb6 = t292;
    *(uint8_t*)0x7fff001fefb5 = t293;
    *(uint8_t*)0x7fff001fefb4 = t294;
    *(uint8_t*)0x7fff001fefb3 = t295;
    *(uint8_t*)0x7fff001fefb2 = t296;
    *(uint8_t*)0x7fff001fefb1 = t297;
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

    // 0x14047d283: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140045b8c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140045b9d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141f1b85e: push rbp
    *(uint8_t*)0x7fff001fee37 = t270;
    *(uint8_t*)0x7fff001fee36 = t271;
    *(uint8_t*)0x7fff001fee35 = t272;
    *(uint8_t*)0x7fff001fee34 = t273;
    *(uint8_t*)0x7fff001fee33 = t274;
    *(uint8_t*)0x7fff001fee32 = t275;
    *(uint8_t*)0x7fff001fee31 = t276;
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
    *(uint8_t*)0x7fff001fedd7 = t298;
    *(uint8_t*)0x7fff001fedd6 = t299;
    *(uint8_t*)0x7fff001fedd5 = t300;
    *(uint8_t*)0x7fff001fedd4 = t301;
    *(uint8_t*)0x7fff001fedd3 = t302;
    *(uint8_t*)0x7fff001fedd2 = t303;
    *(uint8_t*)0x7fff001fedd1 = t304;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x141f1b882: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x141f1b8b0: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xf9baa7ba04ffcf3d;

    // 0x141f1b8c3: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xf9baa7ba04ffcf3e;

    // 0x141f1b8cd: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2877;

    // 0x141f1b8f5: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t305;
    *(uint8_t*)0x7fff001fed4e = t306;
    *(uint8_t*)0x7fff001fed4d = t307;
    *(uint8_t*)0x7fff001fed4c = t308;
    *(uint8_t*)0x7fff001fed4b = t309;
    *(uint8_t*)0x7fff001fed4a = t310;
    *(uint8_t*)0x7fff001fed49 = t311;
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
    *(uint8_t*)0x7fff001fed77 = t312;
    *(uint8_t*)0x7fff001fed76 = t313;
    *(uint8_t*)0x7fff001fed75 = t314;
    *(uint8_t*)0x7fff001fed74 = t315;
    *(uint8_t*)0x7fff001fed73 = t316;
    *(uint8_t*)0x7fff001fed72 = t317;
    *(uint8_t*)0x7fff001fed71 = t318;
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
    *(uint8_t*)0x7fff001fedff = t319;
    *(uint8_t*)0x7fff001fedfe = t320;
    *(uint8_t*)0x7fff001fedfd = t321;
    *(uint8_t*)0x7fff001fedfc = t322;
    *(uint8_t*)0x7fff001fedfb = t323;
    *(uint8_t*)0x7fff001fedfa = t324;
    *(uint8_t*)0x7fff001fedf9 = t325;
    *(uint64_t*)0x7fff001fedf8 = v3007;

    // 0x141f1b962: mov qword ptr [rsi + rcx], rbx
    *(uint8_t*)0x7fff001ff027 = t319;
    *(uint8_t*)0x7fff001ff026 = t320;
    *(uint8_t*)0x7fff001ff025 = t321;
    *(uint8_t*)0x7fff001ff024 = t322;
    *(uint8_t*)0x7fff001ff023 = t323;
    *(uint8_t*)0x7fff001ff022 = t324;
    *(uint8_t*)0x7fff001ff021 = t325;
    *(uint64_t*)0x7fff001ff020 = v3007;

    // 0x141f1b973: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x46;
    *(uint8_t*)0x7fff001fed5e = 0x6f;
    *(uint8_t*)0x7fff001fed5d = 0x57;
    *(uint8_t*)0x7fff001fed5c = 0x81;
    *(uint8_t*)0x7fff001fed5b = 0x3b;
    *(uint8_t*)0x7fff001fed5a = 0x77;
    *(uint8_t*)0x7fff001fed59 = 0x71;
    *(uint64_t*)0x7fff001fed58 = v3043;

    // 0x141f1b987: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3063;

    // 0x141f1b991: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t326;
    *(uint8_t*)0x7fff001fedc6 = t327;
    *(uint8_t*)0x7fff001fedc5 = t328;
    *(uint8_t*)0x7fff001fedc4 = t329;
    *(uint8_t*)0x7fff001fedc3 = t330;
    *(uint8_t*)0x7fff001fedc2 = t331;
    *(uint8_t*)0x7fff001fedc1 = t332;
    *(uint64_t*)0x7fff001fedc0 = v3082;

    // 0x141f1b998: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = t333;
    *(uint8_t*)0x7fff001fed56 = t334;
    *(uint8_t*)0x7fff001fed55 = t335;
    *(uint8_t*)0x7fff001fed54 = t336;
    *(uint8_t*)0x7fff001fed53 = t337;
    *(uint8_t*)0x7fff001fed52 = t338;
    *(uint8_t*)0x7fff001fed51 = t339;
    *(uint64_t*)0x7fff001fed50 = v3101;

    // 0x141f1b9a2: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t340;
    *(uint8_t*)0x7fff001fedbe = t341;
    *(uint8_t*)0x7fff001fedbd = t342;
    *(uint8_t*)0x7fff001fedbc = t343;
    *(uint8_t*)0x7fff001fedbb = t344;
    *(uint8_t*)0x7fff001fedba = t345;
    *(uint8_t*)0x7fff001fedb9 = t346;
    *(uint64_t*)0x7fff001fedb8 = v3120;

    // 0x141f1b9a9: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t347;
    *(uint8_t*)0x7fff001fed36 = t348;
    *(uint8_t*)0x7fff001fed35 = t349;
    *(uint8_t*)0x7fff001fed34 = t350;
    *(uint8_t*)0x7fff001fed33 = t351;
    *(uint8_t*)0x7fff001fed32 = t352;
    *(uint8_t*)0x7fff001fed31 = t353;
    *(uint64_t*)0x7fff001fed30 = v3139;

    // 0x141f1b9bd: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7fa33d08055d8996;

    // 0x141f1ba06: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3218;

    // 0x141f1ba16: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x78;

    // 0x141f1ba2e: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f1bac4: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3475;

    // 0x141f1bacc: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3490;

    // 0x141f1bad0: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3175;

    // 0x141f1bae3: cmp r12, rsi
    *(bytes<0>*)<sym> = 0xd418eae32d94830b;

    // 0x141f1baf6: cmp r12, rsi
    *(bytes<0>*)<sym> = 0xd418eae32d94830c;

    // 0x141f1baf9: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v2835;

    // 0x141f1bb01: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3562;

    // 0x141f1bbe1: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f1bbe9: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f1bcb7: cmp r14, r8
    *(bytes<0>*)<sym> = v3970;

    // 0x141f1bcbe: cmp rdx, r8
    *(bytes<0>*)<sym> = v4001;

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
    *(uint64_t*)0x7fff001fed68 = v3908;

    // 0x141f1bd05: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x1f;
    *(uint8_t*)0x7fff001fed66 = 0x63;
    *(uint8_t*)0x7fff001fed65 = 0xf4;
    *(uint8_t*)0x7fff001fed64 = 0xd9;
    *(uint8_t*)0x7fff001fed63 = 0x69;
    *(uint8_t*)0x7fff001fed62 = 0x82;
    *(uint8_t*)0x7fff001fed61 = 0xa6;
    *(uint64_t*)0x7fff001fed60 = v4273;

    // 0x141f1bd58: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4367;

    // 0x141f1bd64: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4382;

    // 0x141f1bd80: mov qword ptr [rax + r10], rdx
    *(uint8_t*)0x7fff001ff00f = 0x13;
    *(uint8_t*)0x7fff001ff00e = 0xd7;
    *(uint8_t*)0x7fff001ff00d = 0x55;
    *(uint8_t*)0x7fff001ff00c = 0x1e;
    *(uint8_t*)0x7fff001ff00b = 0x38;
    *(uint8_t*)0x7fff001ff00a = 0xd2;
    *(uint8_t*)0x7fff001ff009 = 0x42;
    *(uint64_t*)0x7fff001ff008 = v4357;

    // 0x141f1bda6: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4436;

    // 0x141f1bdae: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x58;

    // 0x141f1beed: mov byte ptr [rbx + r10], r8b
    *(uint8_t*)0x7fff001fed28 = 0xd6;

    // 0x141f1bf07: cmp r9, rcx
    *(bytes<0>*)<sym> = t354;

    // 0x141f1bf3c: and r9d, esi
    *(bytes<0>*)<sym> = t355;

    // 0x141f1bf42: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t356;
    *(uint8_t*)0x7fff001fee0e = t357;
    *(uint8_t*)0x7fff001fee0d = t358;
    *(uint8_t*)0x7fff001fee0c = t359;
    *(uint8_t*)0x7fff001fee0b = t360;
    *(uint8_t*)0x7fff001fee0a = t361;
    *(uint8_t*)0x7fff001fee09 = t362;
    *(uint64_t*)0x7fff001fee08 = v4931;

    // 0x141f1c00e: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xec;

    // 0x141f1c017: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5189;

    // 0x141f1c03d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5232;

    // 0x141f1c070: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t363;
    *(uint8_t*)0x7fff001fed7e = t364;
    *(uint8_t*)0x7fff001fed7d = t365;
    *(uint8_t*)0x7fff001fed7c = t366;
    *(uint8_t*)0x7fff001fed7b = t367;
    *(uint8_t*)0x7fff001fed7a = t368;
    *(uint8_t*)0x7fff001fed79 = t369;
    *(uint64_t*)0x7fff001fed78 = v5303;

    // 0x141f1c191: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5641;

    // 0x141f1c1d0: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5716;

    // 0x141f1c1de: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t370;
    *(uint8_t*)0x7fff001fed86 = t371;
    *(uint8_t*)0x7fff001fed85 = t372;
    *(uint8_t*)0x7fff001fed84 = t373;
    *(uint8_t*)0x7fff001fed83 = t374;
    *(uint8_t*)0x7fff001fed82 = t375;
    *(uint8_t*)0x7fff001fed81 = t376;
    *(uint64_t*)0x7fff001fed80 = v5747;

    // 0x141f1c2cc: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6015;

    // 0x141f1c319: cmp r13, rax
    *(bytes<0>*)<sym> = 0x357949abf685cdfd;

    // 0x141f1c388: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6169;

    // 0x141f1c393: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t377;
    *(uint8_t*)0x7fff001fed96 = t378;
    *(uint8_t*)0x7fff001fed95 = t379;
    *(uint8_t*)0x7fff001fed94 = t380;
    *(uint8_t*)0x7fff001fed93 = t381;
    *(uint8_t*)0x7fff001fed92 = t382;
    *(uint8_t*)0x7fff001fed91 = t383;
    *(uint64_t*)0x7fff001fed90 = v6277;

    // 0x141f1c3b6: and eax, edx
    *(bytes<0>*)<sym> = t384;

    // 0x141f1c3bf: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6336;

    // 0x141f1c3eb: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6365;

    // 0x141f1c403: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6449;

    // 0x141f1c42d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t385;
    *(uint8_t*)0x7fff001fedc6 = t386;
    *(uint8_t*)0x7fff001fedc5 = t387;
    *(uint8_t*)0x7fff001fedc4 = t388;
    *(uint8_t*)0x7fff001fedc3 = t389;
    *(uint8_t*)0x7fff001fedc2 = t390;
    *(uint8_t*)0x7fff001fedc1 = t391;
    *(uint64_t*)0x7fff001fedc0 = v6512;

    // 0x141f1c43f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t392;
    *(uint8_t*)0x7fff001fedce = t393;
    *(uint8_t*)0x7fff001fedcd = t394;
    *(uint8_t*)0x7fff001fedcc = t395;
    *(uint8_t*)0x7fff001fedcb = t396;
    *(uint8_t*)0x7fff001fedca = t397;
    *(uint8_t*)0x7fff001fedc9 = t398;
    *(uint64_t*)0x7fff001fedc8 = v6545;

    // 0x141f1c44d: or eax, r9d
    *(bytes<0>*)<sym> = t399;

    // 0x141f1c450: lea ecx, [r14 + r9]
    *(bytes<0>*)<sym> = t399;

    // 0x141f1c460: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t400;
    *(uint8_t*)0x7fff001fedbe = t401;
    *(uint8_t*)0x7fff001fedbd = t402;
    *(uint8_t*)0x7fff001fedbc = t403;
    *(uint8_t*)0x7fff001fedbb = t404;
    *(uint8_t*)0x7fff001fedba = t405;
    *(uint8_t*)0x7fff001fedb9 = t406;
    *(uint64_t*)0x7fff001fedb8 = v6591;

    // 0x141f1c464: mov ebx, r9d
    *(bytes<0>*)<sym> = t399;

    // 0x141f1c46c: and ebx, eax
    *(bytes<0>*)<sym> = t407;

    // 0x141f1c46e: and edx, eax
    *(bytes<0>*)<sym> = t408;

    // 0x141f1c486: mov r13d, eax
    *(bytes<0>*)<sym> = t409;

    // 0x141f1c489: and r13d, r8d
    *(bytes<0>*)<sym> = t410;

    // 0x141f1c48c: lea r11d, [r15 + rax]
    *(bytes<0>*)<sym> = t409;

    // 0x141f1c490: or eax, r15d
    *(bytes<0>*)<sym> = t409;

    // 0x141f1c495: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f1c49e: cmp ecx, edx
    *(bytes<0>*)<sym> = t411;

    // 0x141f1c4aa: and edx, r8d
    *(bytes<0>*)<sym> = t412;

    // 0x141f1c4b0: sub r11d, r12d
    *(bytes<0>*)<sym> = t413;

    // 0x141f1c4b3: and r8d, r11d
    *(bytes<0>*)<sym> = t414;

    // 0x141f1c4cb: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f1c4d5: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f1c4e6: cmp r8d, edx
    *(bytes<0>*)<sym> = t415;

    // 0x141f1c4f7: mov qword ptr [r11], r15
    *(uint8_t*)0x7fff001fee47 = t416;
    *(uint8_t*)0x7fff001fee46 = t417;
    *(uint8_t*)0x7fff001fee45 = t418;
    *(uint8_t*)0x7fff001fee44 = t419;
    *(uint8_t*)0x7fff001fee43 = t420;
    *(uint8_t*)0x7fff001fee42 = t421;
    *(uint8_t*)0x7fff001fee41 = t422;
    *(uint64_t*)0x7fff001fee40 = v6841;

    // 0x141f1c4fa: mov qword ptr [r11 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t423;
    *(uint8_t*)0x7fff001fee4e = t424;
    *(uint8_t*)0x7fff001fee4d = t425;
    *(uint8_t*)0x7fff001fee4c = t426;
    *(uint8_t*)0x7fff001fee4b = t427;
    *(uint8_t*)0x7fff001fee4a = t428;
    *(uint8_t*)0x7fff001fee49 = t429;
    *(uint64_t*)0x7fff001fee48 = v6439;

    // 0x141f1c502: mov qword ptr [r11 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t430;
    *(uint8_t*)0x7fff001fee76 = t431;
    *(uint8_t*)0x7fff001fee75 = t432;
    *(uint8_t*)0x7fff001fee74 = t433;
    *(uint8_t*)0x7fff001fee73 = t434;
    *(uint8_t*)0x7fff001fee72 = t435;
    *(uint8_t*)0x7fff001fee71 = t436;
    *(uint64_t*)0x7fff001fee70 = v6865;

    // 0x141f1c50a: mov qword ptr [r11 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t437;
    *(uint8_t*)0x7fff001feece = t438;
    *(uint8_t*)0x7fff001feecd = t439;
    *(uint8_t*)0x7fff001feecc = t440;
    *(uint8_t*)0x7fff001feecb = t441;
    *(uint8_t*)0x7fff001feeca = t442;
    *(uint8_t*)0x7fff001feec9 = t443;
    *(uint64_t*)0x7fff001feec8 = v6878;

    // 0x141f1c514: add eax, r12d
    *(bytes<0>*)<sym> = t444;

    // 0x141f1c517: neg eax
    *(bytes<0>*)<sym> = t445;

    // 0x141f1c519: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t446;

    // 0x141f1c551: movzx eax, r14b
    *(bytes<0>*)<sym> = t447;
    *(bytes<0>*)<sym> = t448;

    // 0x141f1c571: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t449;
    *(uint8_t*)0x7fff001fef2e = t450;
    *(uint8_t*)0x7fff001fef2d = t451;
    *(uint8_t*)0x7fff001fef2c = t452;
    *(uint8_t*)0x7fff001fef2b = t453;
    *(uint8_t*)0x7fff001fef2a = t454;
    *(uint8_t*)0x7fff001fef29 = t455;
    *(uint64_t*)0x7fff001fef28 = v7032;

    // 0x141f1c5cc: mov qword ptr [r11 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t456;
    *(uint8_t*)0x7fff001fef36 = t457;
    *(uint8_t*)0x7fff001fef35 = t458;
    *(uint8_t*)0x7fff001fef34 = t459;
    *(uint8_t*)0x7fff001fef33 = t460;
    *(uint8_t*)0x7fff001fef32 = t461;
    *(uint8_t*)0x7fff001fef31 = t462;
    *(uint64_t*)0x7fff001fef30 = v7147;

    // 0x141f1c5ec: mov qword ptr [r11 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t463;
    *(uint8_t*)0x7fff001fefb6 = t464;
    *(uint8_t*)0x7fff001fefb5 = t465;
    *(uint8_t*)0x7fff001fefb4 = t466;
    *(uint8_t*)0x7fff001fefb3 = t467;
    *(uint8_t*)0x7fff001fefb2 = t468;
    *(uint8_t*)0x7fff001fefb1 = t469;
    *(uint64_t*)0x7fff001fefb0 = v7192;

    // 0x141f1c64e: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t470;
    *(uint8_t*)0x7fff001fefde = t471;
    *(uint8_t*)0x7fff001fefdd = t472;
    *(uint8_t*)0x7fff001fefdc = t473;
    *(uint8_t*)0x7fff001fefdb = t474;
    *(uint8_t*)0x7fff001fefda = t475;
    *(uint8_t*)0x7fff001fefd9 = t476;
    *(uint64_t*)0x7fff001fefd8 = v7291;

    // 0x140399a7a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x9a;
    *(uint64_t*)0x7fff001fee38 = 0x140399a7f;

    // 0x140399a87: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x9a;
    *(uint64_t*)0x7fff001feff8 = 0x140399a8b;

    // 0x13d7551e38d2424a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t477;
    *(uint8_t*)0x13d7551e38d2424a = t477;

    // 0x13d7551e38d2424c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t478;
    *(uint8_t*)0x13d7551e38d2424a = t478;

    // 0x13d7551e38d2424e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t479;
    *(uint8_t*)0x13d7551e38d2424a = t479;

    // 0x13d7551e38d24250: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t480;
    *(uint8_t*)0x13d7551e38d2424a = t480;

    // 0x13d7551e38d24252: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t481;
    *(uint8_t*)0x13d7551e38d2424a = t481;

    // 0x13d7551e38d24254: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t482;
    *(uint8_t*)0x13d7551e38d2424a = t482;

    // 0x13d7551e38d24256: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t483;
    *(uint8_t*)0x13d7551e38d2424a = t483;

    // 0x13d7551e38d24258: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t484;
    *(uint8_t*)0x13d7551e38d2424a = t484;

    // 0x13d7551e38d2425a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t485;
    *(uint8_t*)0x13d7551e38d2424a = t485;

    // 0x13d7551e38d2425c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t486;
    *(uint8_t*)0x13d7551e38d2424a = t486;

    // 0x13d7551e38d2425e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t487;
    *(uint8_t*)0x13d7551e38d2424a = t487;

    // 0x13d7551e38d24260: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t488;
    *(uint8_t*)0x13d7551e38d2424a = t488;

    // 0x13d7551e38d24262: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t489;
    *(uint8_t*)0x13d7551e38d2424a = t489;

    // 0x13d7551e38d24264: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t490;
    *(uint8_t*)0x13d7551e38d2424a = t490;

    // 0x13d7551e38d24266: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t491;
    *(uint8_t*)0x13d7551e38d2424a = t491;

    // 0x13d7551e38d24268: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t492;
    *(uint8_t*)0x13d7551e38d2424a = t492;

    // 0x13d7551e38d2426a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t493;
    *(uint8_t*)0x13d7551e38d2424a = t493;

    // 0x13d7551e38d2426c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t494;
    *(uint8_t*)0x13d7551e38d2424a = t494;

    // 0x13d7551e38d2426e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t495;
    *(uint8_t*)0x13d7551e38d2424a = t495;

    // 0x13d7551e38d24270: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t496;
    *(uint8_t*)0x13d7551e38d2424a = t496;

    // 0x13d7551e38d24272: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t497;
    *(uint8_t*)0x13d7551e38d2424a = t497;

    // 0x13d7551e38d24274: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t498;
    *(uint8_t*)0x13d7551e38d2424a = t498;

    // 0x13d7551e38d24276: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t499;
    *(uint8_t*)0x13d7551e38d2424a = t499;

    // 0x13d7551e38d24278: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t500;
    *(uint8_t*)0x13d7551e38d2424a = t500;

    // 0x13d7551e38d2427a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t501;
    *(uint8_t*)0x13d7551e38d2424a = t501;

    // 0x13d7551e38d2427c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t502;
    *(uint8_t*)0x13d7551e38d2424a = t502;

    // 0x13d7551e38d2427e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t503;
    *(uint8_t*)0x13d7551e38d2424a = t503;

    // 0x13d7551e38d24280: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t504;
    *(uint8_t*)0x13d7551e38d2424a = t504;

    // 0x13d7551e38d24282: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t505;
    *(uint8_t*)0x13d7551e38d2424a = t505;

    // 0x13d7551e38d24284: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t506;
    *(uint8_t*)0x13d7551e38d2424a = t506;

    // 0x13d7551e38d24286: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t507;
    *(uint8_t*)0x13d7551e38d2424a = t507;

    // 0x13d7551e38d24288: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t508;
    *(uint8_t*)0x13d7551e38d2424a = t508;

    // 0x13d7551e38d2428a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t509;
    *(uint8_t*)0x13d7551e38d2424a = t509;

    // 0x13d7551e38d2428c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t510;
    *(uint8_t*)0x13d7551e38d2424a = t510;

    // 0x13d7551e38d2428e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t511;
    *(uint8_t*)0x13d7551e38d2424a = t511;

    // 0x13d7551e38d24290: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t512;
    *(uint8_t*)0x13d7551e38d2424a = t512;

    // 0x13d7551e38d24292: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t513;
    *(uint8_t*)0x13d7551e38d2424a = t513;

    // 0x13d7551e38d24294: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t514;
    *(uint8_t*)0x13d7551e38d2424a = t514;

    // 0x13d7551e38d24296: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t515;
    *(uint8_t*)0x13d7551e38d2424a = t515;

    // 0x13d7551e38d24298: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t516;
    *(uint8_t*)0x13d7551e38d2424a = t516;

    // 0x13d7551e38d2429a: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t517;
    *(uint8_t*)0x13d7551e38d2424a = t517;

    // 0x13d7551e38d2429c: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t518;
    *(uint8_t*)0x13d7551e38d2424a = t518;

    // 0x13d7551e38d2429e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = t519;
    *(uint8_t*)0x13d7551e38d2424a = t519;
```
