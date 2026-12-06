# Devirtualized pseudocode — chain bdll_1803aa39d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803aa39d` |
| seed | `0x758a2a2cb8a22ec` |
| insns_emulated | `996` |
| expected_insns | `904` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 896 |
| raw mem_writes | 1050 |
| stmts after lifting | 1946 |
| constant-only writes before fold | 1059 |
| constant-only writes after fold  | 1059 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 539 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2863 - v2857)
    t2 = (v2923 + v2058)
    t3 = concat(extract<63:8>(v2247), 0x1)
    t4 = (v3698 - v3700)
    t5 = (v3872 - v3879)
    t6 = (v3889 + v3881)
    t7 = (v3912 - v3879)
    t8 = (v3927 + v3919)
    t9 = (v3929 - v3950)
   t10 = (v3966 + v3879)
   t11 = (v3950 + v3968)
   t12 = (v3987 + v3962)
   t13 = (v4424 - v4426)
   t14 = (v4428 - v4374)
   t15 = (v4446 - v4442)
   t16 = (v4462 + v4454)
   t17 = (v4374 + v4426)
   t18 = (v4474 + v4442)
   t19 = (v4482 + v4490)
   t20 = (v4554 ^ v4552)
   t21 = (v4556 * v4552)
   t22 = (v4567 >> 0x3c)
   t23 = (v4576 >> 0x20)
   t24 = (v4578 >> (zext<64>(extract<7:0>(v4569)) & 0x3f))
   t25 = (v4585 ^ v4563)
   t26 = (v4601 ^ v4599)
   t27 = (v4605 * v4599)
   t28 = (v4616 >> 0x3c)
   t29 = (v4625 >> 0x20)
   t30 = (v4627 >> (zext<64>(extract<7:0>(v4618)) & 0x3f))
   t31 = (v4592 * v4552)
   t32 = (v4634 ^ v4612)
   t33 = (v4645 * v4599)
   t34 = (v4658 ^ v4656)
   t35 = (v4662 * v4656)
   t36 = (v4673 >> 0x3c)
   t37 = (v4682 >> 0x20)
   t38 = (v4684 >> (zext<64>(extract<7:0>(v4675)) & 0x3f))
   t39 = (v4691 ^ v4669)
   t40 = (v4698 * v4656)
   t41 = (v4705 ^ v4652)
   t42 = (v4716 ^ v4709)
   t43 = (v4727 ^ v4725)
   t44 = (v4740 * v4725)
   t45 = (v4751 >> 0x3c)
   t46 = (v4760 >> 0x20)
   t47 = (v4762 >> (zext<64>(extract<7:0>(v4753)) & 0x3f))
   t48 = (v4769 ^ v4747)
   t49 = (v4776 * v4725)
   t50 = (v4783 ^ v4652)
   t51 = (v4794 ^ v4787)
   t52 = (v4641 ^ v4652)
   t53 = (v4836 + v4818)
   t54 = (v4796 | v4718)
   t55 = concat(0x0, ((v4858 == 1) ? 0x1 : 0x0))
   t56 = (v4864 ^ v4862)
   t57 = (v4866 * v4862)
   t58 = (v4877 >> 0x3c)
   t59 = (v4886 >> 0x20)
   t60 = (v4888 >> (zext<64>(extract<7:0>(v4879)) & 0x3f))
   t61 = (v4895 ^ v4873)
   t62 = (v4902 * v4862)
   t63 = (v4909 ^ v4652)
   t64 = concat(0x0, ((v4928 == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v4934)
   t66 = (v4838 * v4942)
   t67 = (v5177 - v5151)
   t68 = (v5187 + v5151)
   t69 = (v5381 - v5373)
   t70 = (v5391 + v5383)
   t71 = (v5417 ^ v5413)
   t72 = (v5419 * v5413)
   t73 = (v5430 >> 0x3c)
   t74 = (v5439 >> 0x20)
   t75 = (v5441 >> (zext<64>(extract<7:0>(v5432)) & 0x3f))
   t76 = (v5448 ^ v5426)
   t77 = (v5464 ^ v5462)
   t78 = (v5466 * v5462)
   t79 = (v5477 >> 0x3c)
   t80 = (v5486 >> 0x20)
   t81 = (v5488 >> (zext<64>(extract<7:0>(v5479)) & 0x3f))
   t82 = (v5455 * v5413)
   t83 = (v5495 ^ v5473)
   t84 = (v5506 * v5462)
   t85 = (v5513 ^ v5502)
   t86 = (v5526 ^ v5524)
   t87 = (v5528 * v5524)
   t88 = (v5539 >> 0x3c)
   t89 = (v5548 >> 0x20)
   t90 = (v5550 >> (zext<64>(extract<7:0>(v5541)) & 0x3f))
   t91 = (v5564 ^ v5517)
   t92 = (v5557 ^ v5535)
   t93 = (v5573 * v5524)
   t94 = (v5580 ^ v5502)
   t95 = (v5591 ^ v5584)
   t96 = (v5613 - v5405)
   t97 = (v5593 | v5566)
   t98 = concat(extract<63:8>(v5640), ((v5645 == 1) ? 0x1 : 0x0))
   t99 = concat(extract<63:8>(v5640), (((v5645 == 1) ? 0x1 : 0x0) & 0x1))
  t100 = (v5658 ^ v5656)
  t101 = (v5660 * v5656)
  t102 = (v5671 >> 0x3c)
  t103 = (v5680 >> 0x20)
  t104 = (v5682 >> (zext<64>(extract<7:0>(v5673)) & 0x3f))
  t105 = (v5689 ^ v5667)
  t106 = (v5696 * v5656)
  t107 = (v5703 ^ v5502)
  t108 = concat(0x0, ((v5729 == 1) ? 0x1 : 0x0))
  t109 = (v5735 ^ v5733)
  t110 = (v5737 * v5733)
  t111 = (v5748 >> 0x3c)
  t112 = (v5757 >> 0x20)
  t113 = (v5759 >> (zext<64>(extract<7:0>(v5750)) & 0x3f))
  t114 = zext<?>(v5774)
  t115 = zext<?>(v5777)
  t116 = (v5766 ^ v5744)
  t117 = (v5798 * v5733)
  t118 = (v5805 ^ v5502)
  t119 = (v5809 - v5405)
  t120 = (v5816 - v5636)
  t121 = (v5832 + v5824)
  t122 = (v5834 * v5785)
  t123 = (v5636 + v6029)
  t124 = (v6044 + v5405)
  t125 = (v6054 - v6046)
  t126 = (v6259 - v5405)
  t127 = (v6261 - v5636)
  t128 = (v6269 - v6029)
  t129 = (v6277 - v6077)
  t130 = (v6293 + v6285)
  t131 = (v6046 + v2792)
  t132 = (v6303 + v6077)
  t133 = (v6319 + v6311)
  t134 = (v6354 - v6169)
  t135 = (v6366 * v6356)
  t136 = (v6372 - v6169)
  t137 = (v6368 + v6169)
  t138 = (v6374 - v6368)
  t139 = (v6356 - v6368)
  t140 = (v6382 + v6400)
  t141 = (v6392 - v6400)
  t142 = zext<?>(v6502)
  t143 = (v6510 - v6512)
  t144 = (v6522 * v6514)
  t145 = (v6529 + v6512)
  t146 = (v6554 - v4818)
  t147 = (v6564 + v6556)
  t148 = (v6591 * v4935)
  t149 = (v6597 + v6593)
  t150 = (v6593 - v6609)
  t151 = (v6621 + v6613)
  t152 = (v6642 - v6644)
  t153 = -(v6644)
  t154 = (v6668 - v6664)
  t155 = (v6646 - v6664)
  t156 = (v6684 - v6680)
  t157 = (v6692 + v6700)
  t158 = (v6710 * v6712)
  t159 = (v6654 - v6664)
  t160 = (v6718 - v6680)
  t161 = (v6726 - v6714)
  t162 = (v6734 + v6700)
  t163 = (v6664 + v3968)
  t164 = (v6750 + v6680)
  t165 = (v6702 - v6714)
  t166 = (v6758 + v6714)
  t167 = (v6766 - v6784)
  t168 = (v6774 + v6784)
  t169 = (v6829 | v6712)
  t170 = (v6851 + v6843)
  t171 = (v6843 - v6861)
  t172 = (v6873 + v6865)
  t173 = (v6875 * v6712)
  t174 = (v6887 - v6889)
  t175 = (v6712 * v6891)
  t176 = (v6903 - v6889)
  t177 = (v6889 + v6899)
  t178 = (v6905 - v6899)
  t179 = (v6891 - v6899)
  t180 = (v6913 + v6937)
  t181 = (v6929 - v6937)
  t182 = (v7064 * v6836)
  t183 = (v7084 + v7072)
  t184 = (v7115 - v7113)
  t185 = (v7137 + v7135)
  t186 = (v7113 + v2792)
  t187 = (v7163 + v7155)
  t188 = (v7198 * v4935)
  t189 = (v6865 - v6883)
  t190 = (v7212 + v7204)
  t191 = (v7204 - v7222)
  t192 = (v7234 + v7226)
  t193 = (v7200 + v2818)
  t194 = (v7248 + v6609)
  t195 = (v7264 + v6861)
  t196 = (v7272 + v6883)
  t197 = (v7280 + v7222)
  t198 = (v7304 + v7296)
  t199 = (v7306 + v6333)
  t200 = (v7468 * v7466)
  t201 = (v7474 >> 0x20)
  t202 = (v7483 >> 0x3c)
  t203 = (v7476 >> (zext<64>(extract<7:0>(v7485)) & 0x3f))
  t204 = (v7492 ^ v7470)
  t205 = (v7499 * v7466)
  t206 = (v7506 ^ v7464)
  t207 = (v7517 * v7510)
  t208 = (v7523 ^ v7519)
  t209 = (v7510 * v7540)
  t210 = (v7546 ^ v7542)
  t211 = (v7565 * v7462)
  t212 = extract<127:64>((zext<?>(v7565) * zext<?>(v7462)))
  t213 = extract<63:0>(bvudiv(concat(v7568, v7567), zext<?>(v7354)))
  t214 = extract<63:0>(bvurem(concat(v7568, v7567), zext<?>(v7354)))
  t215 = extract<63:56>(v2059)
  t216 = extract<55:48>(v2059)
  t217 = extract<47:40>(v2059)
  t218 = extract<39:32>(v2059)
  t219 = extract<31:24>(v2059)
  t220 = extract<23:16>(v2059)
  t221 = extract<15:8>(v2059)
  t222 = extract<63:56>(v2050)
  t223 = extract<55:48>(v2050)
  t224 = extract<47:40>(v2050)
  t225 = extract<39:32>(v2050)
  t226 = extract<31:24>(v2050)
  t227 = extract<23:16>(v2050)
  t228 = extract<15:8>(v2050)
  t229 = extract<63:56>(v2056)
  t230 = extract<55:48>(v2056)
  t231 = extract<47:40>(v2056)
  t232 = extract<39:32>(v2056)
  t233 = extract<31:24>(v2056)
  t234 = extract<23:16>(v2056)
  t235 = extract<15:8>(v2056)
  t236 = extract<63:56>(v2048)
  t237 = extract<55:48>(v2048)
  t238 = extract<47:40>(v2048)
  t239 = extract<39:32>(v2048)
  t240 = extract<31:24>(v2048)
  t241 = extract<23:16>(v2048)
  t242 = extract<15:8>(v2048)
  t243 = extract<63:56>(v2049)
  t244 = extract<55:48>(v2049)
  t245 = extract<47:40>(v2049)
  t246 = extract<39:32>(v2049)
  t247 = extract<31:24>(v2049)
  t248 = extract<23:16>(v2049)
  t249 = extract<15:8>(v2049)
  t250 = extract<63:56>(v2055)
  t251 = extract<55:48>(v2055)
  t252 = extract<47:40>(v2055)
  t253 = extract<39:32>(v2055)
  t254 = extract<31:24>(v2055)
  t255 = extract<23:16>(v2055)
  t256 = extract<15:8>(v2055)
  t257 = extract<63:56>(v2054)
  t258 = extract<55:48>(v2054)
  t259 = extract<47:40>(v2054)
  t260 = extract<39:32>(v2054)
  t261 = extract<31:24>(v2054)
  t262 = extract<23:16>(v2054)
  t263 = extract<15:8>(v2054)
  t264 = extract<63:56>(v2051)
  t265 = extract<55:48>(v2051)
  t266 = extract<47:40>(v2051)
  t267 = extract<39:32>(v2051)
  t268 = extract<31:24>(v2051)
  t269 = extract<23:16>(v2051)
  t270 = extract<15:8>(v2051)
  t271 = extract<63:56>(v2247)
  t272 = extract<55:48>(v2247)
  t273 = extract<47:40>(v2247)
  t274 = extract<39:32>(v2247)
  t275 = extract<31:24>(v2247)
  t276 = extract<23:16>(v2247)
  t277 = extract<15:8>(v2247)
  t278 = extract<63:56>(v2058)
  t279 = extract<55:48>(v2058)
  t280 = extract<47:40>(v2058)
  t281 = extract<39:32>(v2058)
  t282 = extract<31:24>(v2058)
  t283 = extract<23:16>(v2058)
  t284 = extract<15:8>(v2058)
  t285 = extract<63:56>(v2053)
  t286 = extract<55:48>(v2053)
  t287 = extract<47:40>(v2053)
  t288 = extract<39:32>(v2053)
  t289 = extract<31:24>(v2053)
  t290 = extract<23:16>(v2053)
  t291 = extract<15:8>(v2053)
  t292 = extract<63:56>(v2057)
  t293 = extract<55:48>(v2057)
  t294 = extract<47:40>(v2057)
  t295 = extract<39:32>(v2057)
  t296 = extract<31:24>(v2057)
  t297 = extract<23:16>(v2057)
  t298 = extract<15:8>(v2057)
  t299 = extract<63:56>(v2805)
  t300 = extract<55:48>(v2805)
  t301 = extract<47:40>(v2805)
  t302 = extract<39:32>(v2805)
  t303 = extract<31:24>(v2805)
  t304 = extract<23:16>(v2805)
  t305 = extract<15:8>(v2805)
  t306 = extract<63:56>(v2831)
  t307 = extract<55:48>(v2831)
  t308 = extract<47:40>(v2831)
  t309 = extract<39:32>(v2831)
  t310 = extract<31:24>(v2831)
  t311 = extract<23:16>(v2831)
  t312 = extract<15:8>(v2831)
  t313 = extract<63:56>(v2844)
  t314 = extract<55:48>(v2844)
  t315 = extract<47:40>(v2844)
  t316 = extract<39:32>(v2844)
  t317 = extract<31:24>(v2844)
  t318 = extract<23:16>(v2844)
  t319 = extract<15:8>(v2844)
  t320 = extract<63:56>(v2930)
  t321 = extract<55:48>(v2930)
  t322 = extract<47:40>(v2930)
  t323 = extract<39:32>(v2930)
  t324 = extract<31:24>(v2930)
  t325 = extract<23:16>(v2930)
  t326 = extract<15:8>(v2930)
  t327 = extract<63:56>(v2949)
  t328 = extract<55:48>(v2949)
  t329 = extract<47:40>(v2949)
  t330 = extract<39:32>(v2949)
  t331 = extract<31:24>(v2949)
  t332 = extract<23:16>(v2949)
  t333 = extract<15:8>(v2949)
  t334 = extract<63:56>(v2962)
  t335 = extract<55:48>(v2962)
  t336 = extract<47:40>(v2962)
  t337 = extract<39:32>(v2962)
  t338 = extract<31:24>(v2962)
  t339 = extract<23:16>(v2962)
  t340 = extract<15:8>(v2962)
  t341 = extract<63:56>(v2975)
  t342 = extract<55:48>(v2975)
  t343 = extract<47:40>(v2975)
  t344 = extract<39:32>(v2975)
  t345 = extract<31:24>(v2975)
  t346 = extract<23:16>(v2975)
  t347 = extract<15:8>(v2975)
  t348 = extract<63:56>(v3001)
  t349 = extract<55:48>(v3001)
  t350 = extract<47:40>(v3001)
  t351 = extract<39:32>(v3001)
  t352 = extract<31:24>(v3001)
  t353 = extract<23:16>(v3001)
  t354 = extract<15:8>(v3001)
  t355 = extract<63:56>(v3027)
  t356 = extract<55:48>(v3027)
  t357 = extract<47:40>(v3027)
  t358 = extract<39:32>(v3027)
  t359 = extract<31:24>(v3027)
  t360 = extract<23:16>(v3027)
  t361 = extract<15:8>(v3027)
  t362 = extract<63:56>(v3891)
  t363 = extract<55:48>(v3891)
  t364 = extract<47:40>(v3891)
  t365 = extract<39:32>(v3891)
  t366 = extract<31:24>(v3891)
  t367 = extract<23:16>(v3891)
  t368 = extract<15:8>(v3891)
  t369 = extract<63:56>(v3929)
  t370 = extract<55:48>(v3929)
  t371 = extract<47:40>(v3929)
  t372 = extract<39:32>(v3929)
  t373 = extract<31:24>(v3929)
  t374 = extract<23:16>(v3929)
  t375 = extract<15:8>(v3929)
  t376 = extract<63:56>(v3968)
  t377 = extract<55:48>(v3968)
  t378 = extract<47:40>(v3968)
  t379 = extract<39:32>(v3968)
  t380 = extract<31:24>(v3968)
  t381 = extract<23:16>(v3968)
  t382 = extract<15:8>(v3968)
  t383 = extract<63:56>(v3995)
  t384 = extract<55:48>(v3995)
  t385 = extract<47:40>(v3995)
  t386 = extract<39:32>(v3995)
  t387 = extract<31:24>(v3995)
  t388 = extract<23:16>(v3995)
  t389 = extract<15:8>(v3995)
  t390 = extract<63:56>(v4496)
  t391 = extract<55:48>(v4496)
  t392 = extract<47:40>(v4496)
  t393 = extract<39:32>(v4496)
  t394 = extract<31:24>(v4496)
  t395 = extract<23:16>(v4496)
  t396 = extract<15:8>(v4496)
  t397 = extract<63:56>(v4660)
  t398 = extract<55:48>(v4660)
  t399 = extract<47:40>(v4660)
  t400 = extract<39:32>(v4660)
  t401 = extract<31:24>(v4660)
  t402 = extract<23:16>(v4660)
  t403 = extract<15:8>(v4660)
  t404 = extract<63:56>(v4818)
  t405 = extract<55:48>(v4818)
  t406 = extract<47:40>(v4818)
  t407 = extract<39:32>(v4818)
  t408 = extract<31:24>(v4818)
  t409 = extract<23:16>(v4818)
  t410 = extract<15:8>(v4818)
  t411 = (v4913 - v4920)
  t412 = (extract<31:0>(v4932) & extract<31:0>(v4860))
  t413 = extract<63:56>(v4935)
  t414 = extract<55:48>(v4935)
  t415 = extract<47:40>(v4935)
  t416 = extract<39:32>(v4935)
  t417 = extract<31:24>(v4934)
  t418 = extract<23:16>(v4934)
  t419 = extract<15:8>(v4934)
  t420 = (v5707 - v5714)
  t421 = (((v5645 == 1) ? 0x1 : 0x0) & 0x1)
  t422 = zext<?>(v5773)
  t423 = (extract<31:0>(v5731) & v5774)
  t424 = extract<63:56>(v5778)
  t425 = extract<55:48>(v5778)
  t426 = extract<47:40>(v5778)
  t427 = extract<39:32>(v5778)
  t428 = extract<31:24>(v5777)
  t429 = extract<23:16>(v5777)
  t430 = extract<15:8>(v5777)
  t431 = extract<63:56>(v6333)
  t432 = extract<55:48>(v6333)
  t433 = extract<47:40>(v6333)
  t434 = extract<39:32>(v6333)
  t435 = extract<31:24>(v6333)
  t436 = extract<23:16>(v6333)
  t437 = extract<15:8>(v6333)
  t438 = extract<63:56>(v6341)
  t439 = extract<55:48>(v6341)
  t440 = extract<47:40>(v6341)
  t441 = extract<39:32>(v6341)
  t442 = extract<31:24>(v6341)
  t443 = extract<23:16>(v6341)
  t444 = extract<15:8>(v6341)
  t445 = extract<63:56>(v6435)
  t446 = extract<55:48>(v6435)
  t447 = extract<47:40>(v6435)
  t448 = extract<39:32>(v6435)
  t449 = extract<31:24>(v6435)
  t450 = extract<23:16>(v6435)
  t451 = extract<15:8>(v6435)
  t452 = (0x68 & v5777)
  t453 = extract<63:56>(v6533)
  t454 = extract<55:48>(v6533)
  t455 = extract<47:40>(v6533)
  t456 = extract<39:32>(v6533)
  t457 = extract<31:24>(v6533)
  t458 = extract<23:16>(v6533)
  t459 = extract<15:8>(v6533)
  t460 = extract<63:56>(v6810)
  t461 = extract<55:48>(v6810)
  t462 = extract<47:40>(v6810)
  t463 = extract<39:32>(v6810)
  t464 = extract<31:24>(v6810)
  t465 = extract<23:16>(v6810)
  t466 = extract<15:8>(v6810)
  t467 = extract<63:56>(v6963)
  t468 = extract<55:48>(v6963)
  t469 = extract<47:40>(v6963)
  t470 = extract<39:32>(v6963)
  t471 = extract<31:24>(v6963)
  t472 = extract<23:16>(v6963)
  t473 = extract<15:8>(v6963)
  t474 = extract<63:56>(v7092)
  t475 = extract<55:48>(v7092)
  t476 = extract<47:40>(v7092)
  t477 = extract<39:32>(v7092)
  t478 = extract<31:24>(v7092)
  t479 = extract<23:16>(v7092)
  t480 = extract<15:8>(v7092)
  t481 = extract<63:56>(v7177)
  t482 = extract<55:48>(v7177)
  t483 = extract<47:40>(v7177)
  t484 = extract<39:32>(v7177)
  t485 = extract<31:24>(v7177)
  t486 = extract<23:16>(v7177)
  t487 = extract<15:8>(v7177)
  t488 = extract<63:56>(v7390)
  t489 = extract<55:48>(v7390)
  t490 = extract<47:40>(v7390)
  t491 = extract<39:32>(v7390)
  t492 = extract<31:24>(v7390)
  t493 = extract<23:16>(v7390)
  t494 = extract<15:8>(v7390)
  t495 = extract<63:56>(v7348)
  t496 = extract<55:48>(v7348)
  t497 = extract<47:40>(v7348)
  t498 = extract<39:32>(v7348)
  t499 = extract<31:24>(v7348)
  t500 = extract<23:16>(v7348)
  t501 = extract<15:8>(v7348)
  t502 = extract<63:56>(v7382)
  t503 = extract<55:48>(v7382)
  t504 = extract<47:40>(v7382)
  t505 = extract<39:32>(v7382)
  t506 = extract<31:24>(v7382)
  t507 = extract<23:16>(v7382)
  t508 = extract<15:8>(v7382)
  t509 = (v7376 & v7525)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812459ce: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c13f87: mov rbp, rsp
    rbp = v2770;

    // 0x180c13f91: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180c13f99: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180c13fa2: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180c13fab: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180c13fb7: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180c13fc6: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180c13fce: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x180c13fdd: mov rsi, r15
    rsi = v2861;

    // 0x180c13fe0: sub rsi, rax
    rsi = t1;

    // 0x180c1400b: imul rsi, rdi
    rsi = v2865;

    // 0x180c1401c: add rcx, qword ptr [r12 + 0x120]
    rcx = t2;

    // 0x180c14028: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180c14034: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180c14043: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180c14061: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180c14070: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180c1407c: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180c14097: mov r8, r14
    r8 = v3040;

    // 0x180c140ab: mov rsi, r8
    rsi = v3077;

    // 0x180c140b2: or r9, rsi
    r9 = v3044;

    // 0x180c140b5: mov rsi, r14
    rsi = v3040;

    // 0x180c140e4: or rsi, r10
    rsi = v3143;

    // 0x180c140e7: mov r9, r14
    r9 = v3040;

    // 0x180c140f5: sete bl
    rbx = t3;

    // 0x180c14106: btr rsi, 0x3f
    rsi = v3164;

    // 0x180c1410b: or rsi, rdi
    rsi = v3213;

    // 0x180c1412c: mov r11, r14
    r11 = v3040;

    // 0x180c14139: mov rdi, r14
    rdi = v3040;

    // 0x180c1414a: or rdi, r10
    rdi = v3254;

    // 0x180c14154: add rdi, rsi
    rdi = v3215;

    // 0x180c14173: mov r10, r14
    r10 = v3040;

    // 0x180c1417c: mov rsi, r14
    rsi = v3040;

    // 0x180c14190: add r8, rsi
    r8 = v3382;

    // 0x180c14197: mov rsi, r15
    rsi = v2861;

    // 0x180c1419d: add rdi, r8
    rdi = v3312;

    // 0x180c141a0: sub rsi, r8
    rsi = v3411;

    // 0x180c141cd: imul r11, r13
    r11 = v3463;

    // 0x180c141f1: mov r9, qword ptr [rbp - 0x70]
    r9 = v2818;

    // 0x180c14208: imul rbx, rax
    rbx = v3502;

    // 0x180c1420f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2904;

    // 0x180c14213: imul rsi, rcx
    rsi = v3427;

    // 0x180c14235: mov r11, rdx
    r11 = v2859;

    // 0x180c1423b: mov rdx, rdi
    rdx = v3569;

    // 0x180c14252: imul rdi, r13
    rdi = v3610;

    // 0x180c14276: imul r8, rax
    r8 = v3649;

    // 0x180c14294: mov rsi, r15
    rsi = v2861;

    // 0x180c14297: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2949;

    // 0x180c1429b: sub rsi, rdx
    rsi = t4;

    // 0x180c1429e: imul rsi, rcx
    rsi = v3702;

    // 0x180c142d0: imul rdx, r13
    rdx = v3753;

    // 0x180c142f4: imul rdi, rax
    rdi = v3792;

    // 0x180c142f8: mov rsi, r15
    rsi = v2861;

    // 0x180c142fe: mov r15, r9
    r15 = v3510;

    // 0x180c1431a: imul r8, rcx
    r8 = v3834;

    // 0x180c1432e: mov r10, qword ptr [rbp - 0x78]
    r10 = v2930;

    // 0x180c14332: sub rsi, r10
    rsi = t5;

    // 0x180c1433f: add r8, rsi
    r8 = t6;

    // 0x180c14356: sub rsi, r10
    rsi = t7;

    // 0x180c14363: add rdi, rsi
    rdi = t8;

    // 0x180c1436d: mov rsi, r8
    rsi = v3891;

    // 0x180c14370: imul rsi, r13
    rsi = v3948;

    // 0x180c14374: sub rdi, rsi
    rdi = t9;

    // 0x180c14377: imul rdi, rax
    rdi = v3954;

    // 0x180c14385: add r8, r10
    r8 = t10;

    // 0x180c1438f: add rsi, r8
    rsi = t11;

    // 0x180c14392: add rsi, rdi
    rsi = t12;

    // 0x180c143cd: imul rdx, r13
    rdx = v4044;

    // 0x180c143f1: imul rdi, rax
    rdi = v4083;

    // 0x180c1441b: imul r8, rcx
    r8 = v4122;

    // 0x180c14453: imul rsi, r13
    rsi = v4197;

    // 0x180c14477: imul r8, rax
    r8 = v4236;

    // 0x180c1447b: mov r9, rax
    r9 = v3337;

    // 0x180c14482: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3014;

    // 0x180c144a9: mov r8, rcx
    r8 = v3550;

    // 0x180c144ac: imul r10, rcx
    r10 = v4281;

    // 0x180c144eb: imul rsi, r13
    rsi = v4362;

    // 0x180c144ff: mov rbx, r11
    rbx = v3585;

    // 0x180c1451d: mov rdx, rax
    rdx = v4422;

    // 0x180c14520: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3027;

    // 0x180c14524: sub rdx, rcx
    rdx = t13;

    // 0x180c14527: mov r11, r8
    r11 = v4307;

    // 0x180c1452a: imul r8, rdx
    r8 = v4428;

    // 0x180c1452e: imul rdi, r9
    rdi = v4414;

    // 0x180c14532: sub rdx, rsi
    rdx = t14;

    // 0x180c14535: sub rdx, rdi
    rdx = t15;

    // 0x180c14542: add r10, rdx
    r10 = t16;

    // 0x180c14545: mov r8, qword ptr [r8 + rcx]
    r8 = v3995;

    // 0x180c14549: add rsi, rcx
    rsi = t17;

    // 0x180c1454c: add rsi, rdi
    rsi = t18;

    // 0x180c1454f: imul r10, r11
    r10 = v4464;

    // 0x180c14553: mov r9, r11
    r9 = v4436;

    // 0x180c14556: add rsi, r10
    rsi = t19;

    // 0x180c1456a: mov rdx, r15
    rdx = v3814;

    // 0x180c1458a: mov rdi, r8
    rdi = v4472;

    // 0x180c1458d: xor rdi, rdx
    rdi = t20;

    // 0x180c14590: imul rdi, rdx
    rdi = t21;

    // 0x180c14594: mov rcx, rdi
    rcx = v4563;

    // 0x180c14597: shr rcx, 0x3c
    rcx = t22;

    // 0x180c1459b: mov rsi, rdi
    rsi = v4563;

    // 0x180c1459e: shr rsi, 0x20
    rsi = t23;

    // 0x180c145a2: shr rsi, cl
    rsi = t24;

    // 0x180c145a5: xor rsi, rdi
    rsi = t25;

    // 0x180c145b2: mov r10, r8
    r10 = v4472;

    // 0x180c145b5: mov r11, r8
    r11 = v4472;

    // 0x180c145b8: xor r10, rdi
    r10 = t26;

    // 0x180c145bb: imul r10, rdi
    r10 = t27;

    // 0x180c145bf: mov rcx, r10
    rcx = v4612;

    // 0x180c145c2: shr rcx, 0x3c
    rcx = t28;

    // 0x180c145c6: mov r8, r10
    r8 = v4612;

    // 0x180c145c9: shr r8, 0x20
    r8 = t29;

    // 0x180c145cd: shr r8, cl
    r8 = t30;

    // 0x180c145d0: imul rsi, rdx
    rsi = t31;

    // 0x180c145d4: xor r8, r10
    r8 = t32;

    // 0x180c145d7: imul r8, rdi
    r8 = t33;

    // 0x180c145e5: mov rdi, r11
    rdi = v4603;

    // 0x180c145e8: mov rbx, r11
    rbx = v4603;

    // 0x180c145eb: xor rdi, rdx
    rdi = t34;

    // 0x180c145ee: imul rdi, rdx
    rdi = t35;

    // 0x180c145f2: mov rcx, rdi
    rcx = v4669;

    // 0x180c145f5: shr rcx, 0x3c
    rcx = t36;

    // 0x180c145f9: mov r11, rdi
    r11 = v4669;

    // 0x180c145fc: shr r11, 0x20
    r11 = t37;

    // 0x180c14600: shr r11, cl
    r11 = t38;

    // 0x180c14603: xor r11, rdi
    r11 = t39;

    // 0x180c14606: imul r11, rdx
    r11 = t40;

    // 0x180c1460a: xor r11, r8
    r11 = t41;

    // 0x180c14617: xor r10, r11
    r10 = t42;

    // 0x180c14624: mov rdi, rbx
    rdi = v4660;

    // 0x180c1462b: xor rdi, rdx
    rdi = t43;

    // 0x180c1462e: imul rdi, rdx
    rdi = t44;

    // 0x180c14632: mov rcx, rdi
    rcx = v4747;

    // 0x180c14635: shr rcx, 0x3c
    rcx = t45;

    // 0x180c14639: mov r11, rdi
    r11 = v4747;

    // 0x180c1463c: shr r11, 0x20
    r11 = t46;

    // 0x180c14640: shr r11, cl
    r11 = t47;

    // 0x180c14643: xor r11, rdi
    r11 = t48;

    // 0x180c14646: imul r11, rdx
    r11 = t49;

    // 0x180c1464a: xor r11, r8
    r11 = t50;

    // 0x180c14657: xor rcx, r11
    rcx = t51;

    // 0x180c1465a: imul rax, r9
    rax = v4544;

    // 0x180c14662: xor rsi, r8
    rsi = t52;

    // 0x180c14673: add rdi, rsi
    rdi = t53;

    // 0x180c14678: or rcx, r10
    rcx = t54;

    // 0x180c1467b: sete dl
    rdx = t55;

    // 0x180c14688: mov r11, rbx
    r11 = v4660;

    // 0x180c1468b: xor r11, r10
    r11 = t56;

    // 0x180c1468e: imul r11, r10
    r11 = t57;

    // 0x180c14692: mov rcx, r11
    rcx = v4873;

    // 0x180c14695: shr rcx, 0x3c
    rcx = t58;

    // 0x180c14699: mov rbx, r11
    rbx = v4873;

    // 0x180c1469c: shr rbx, 0x20
    rbx = t59;

    // 0x180c146a0: shr rbx, cl
    rbx = t60;

    // 0x180c146a3: xor rbx, r11
    rbx = t61;

    // 0x180c146a6: imul rbx, r10
    rbx = t62;

    // 0x180c146aa: xor rbx, r8
    rbx = t63;

    // 0x180c146bf: sete cl
    rcx = t64;

    // 0x180c146c2: and ecx, edx
    rcx = t65;

    // 0x180c146c4: mov rsi, rcx
    rsi = v4935;

    // 0x180c146d5: mov r10, r14
    r10 = v3040;

    // 0x180c146d8: xor r10, rdx
    r10 = v4955;

    // 0x180c146df: mov rcx, r10
    rcx = v4966;

    // 0x180c146e6: mov r8, r10
    r8 = v4966;

    // 0x180c146fa: mov rbx, r14
    rbx = v3040;

    // 0x180c146fd: xor rbx, r11
    rbx = v4995;

    // 0x180c14704: mov rcx, rbx
    rcx = v5006;

    // 0x180c14712: mov r12, rbx
    r12 = v5006;

    // 0x180c14744: mov r11, r14
    r11 = v3040;

    // 0x180c14747: xor r11, rdx
    r11 = v5084;

    // 0x180c1474e: mov rcx, r11
    rcx = v5095;

    // 0x180c14755: mov rbx, r11
    rbx = v5095;

    // 0x180c14776: imul rdi, rsi
    rdi = t66;

    // 0x180c1477a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3585;

    // 0x180c14795: sub rdx, rdi
    rdx = t67;

    // 0x180c14798: imul rdx, r11
    rdx = v5179;

    // 0x180c147ac: mov r11, r14
    r11 = v3040;

    // 0x180c147af: xor r11, r10
    r11 = v5200;

    // 0x180c147b6: mov rcx, r11
    rcx = v5211;

    // 0x180c147bd: mov r12, r11
    r12 = v5211;

    // 0x180c147f4: xor r14, r10
    r14 = v5286;

    // 0x180c147fb: mov rcx, r14
    rcx = v5295;

    // 0x180c14802: mov r11, r14
    r11 = v5295;

    // 0x180c1480c: mov rcx, rax
    rcx = v5282;

    // 0x180c1482a: add rdx, rdi
    rdx = t68;

    // 0x180c1482d: mov rax, r11
    rax = v5355;

    // 0x180c14830: sub rax, rdx
    rax = t69;

    // 0x180c1483d: add r15, rax
    r15 = t70;

    // 0x180c14844: add r15, rdx
    r15 = v5373;

    // 0x180c14851: mov r14, qword ptr [rbp - 0x68]
    r14 = v4660;

    // 0x180c14855: mov rdi, r14
    rdi = v5415;

    // 0x180c14858: xor rdi, rdx
    rdi = t71;

    // 0x180c1485b: imul rdi, rdx
    rdi = t72;

    // 0x180c1485f: mov rcx, rdi
    rcx = v5426;

    // 0x180c14862: shr rcx, 0x3c
    rcx = t73;

    // 0x180c14866: mov rax, rdi
    rax = v5426;

    // 0x180c14869: shr rax, 0x20
    rax = t74;

    // 0x180c1486d: shr rax, cl
    rax = t75;

    // 0x180c14870: xor rax, rdi
    rax = t76;

    // 0x180c1487d: mov r9, r14
    r9 = v5415;

    // 0x180c14880: xor r9, r8
    r9 = t77;

    // 0x180c14883: imul r9, r8
    r9 = t78;

    // 0x180c14887: mov rcx, r9
    rcx = v5473;

    // 0x180c1488a: shr rcx, 0x3c
    rcx = t79;

    // 0x180c1488e: mov rdi, r9
    rdi = v5473;

    // 0x180c14891: shr rdi, 0x20
    rdi = t80;

    // 0x180c14895: shr rdi, cl
    rdi = t81;

    // 0x180c14898: imul rax, rdx
    rax = t82;

    // 0x180c1489c: xor rdi, r9
    rdi = t83;

    // 0x180c1489f: imul rdi, r8
    rdi = t84;

    // 0x180c148a3: xor rdi, rax
    rdi = t85;

    // 0x180c148b0: mov r8, r14
    r8 = v5415;

    // 0x180c148b3: xor r8, rdx
    r8 = t86;

    // 0x180c148b6: imul r8, rdx
    r8 = t87;

    // 0x180c148ba: mov rcx, r8
    rcx = v5535;

    // 0x180c148bd: shr rcx, 0x3c
    rcx = t88;

    // 0x180c148c1: mov r9, r8
    r9 = v5535;

    // 0x180c148c4: shr r9, 0x20
    r9 = t89;

    // 0x180c148c8: shr r9, cl
    r9 = t90;

    // 0x180c148d5: xor rcx, rdi
    rcx = t91;

    // 0x180c148d8: xor r9, r8
    r9 = t92;

    // 0x180c148db: imul r9, rdx
    r9 = t93;

    // 0x180c148df: xor r9, rax
    r9 = t94;

    // 0x180c148ec: xor rdx, r9
    rdx = t95;

    // 0x180c148f1: mov r10, rsi
    r10 = v5155;

    // 0x180c148f4: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3337;

    // 0x180c14905: sub r12, r15
    r12 = t96;

    // 0x180c14910: imul r12, rdi
    r12 = v5615;

    // 0x180c14914: or rdx, rcx
    rdx = t97;

    // 0x180c14917: sete dl
    rdx = t98;

    // 0x180c1491a: and dl, sil
    rdx = t99;

    // 0x180c14927: mov r8, r14
    r8 = v5415;

    // 0x180c1492a: xor r8, rdi
    r8 = t100;

    // 0x180c1492d: imul r8, rdi
    r8 = t101;

    // 0x180c14931: mov rcx, r8
    rcx = v5667;

    // 0x180c14934: shr rcx, 0x3c
    rcx = t102;

    // 0x180c14938: mov r9, r8
    r9 = v5667;

    // 0x180c1493b: shr r9, 0x20
    r9 = t103;

    // 0x180c1493f: shr r9, cl
    r9 = t104;

    // 0x180c14942: xor r9, r8
    r9 = t105;

    // 0x180c14945: imul r9, rdi
    r9 = t106;

    // 0x180c14949: xor r9, rax
    r9 = t107;

    // 0x180c1495b: sete sil
    rsi = t108;

    // 0x180c14969: mov r8, r14
    r8 = v5415;

    // 0x180c1496c: xor r8, rdi
    r8 = t109;

    // 0x180c1496f: imul r8, rdi
    r8 = t110;

    // 0x180c14973: mov rcx, r8
    rcx = v5744;

    // 0x180c14976: shr rcx, 0x3c
    rcx = t111;

    // 0x180c1497a: mov r13, r8
    r13 = v5744;

    // 0x180c1497d: shr r13, 0x20
    r13 = t112;

    // 0x180c14981: shr r13, cl
    r13 = t113;

    // 0x180c14984: movzx ecx, dl
    rcx = t114;

    // 0x180c14987: and esi, ecx
    rsi = t115;

    // 0x180c14989: mov r11, rsi
    r11 = v5778;

    // 0x180c14990: xor r13, r8
    r13 = t116;

    // 0x180c14993: imul r13, rdi
    r13 = t117;

    // 0x180c14997: xor r13, rax
    r13 = t118;

    // 0x180c1499a: sub r13, r15
    r13 = t119;

    // 0x180c1499d: sub r13, r12
    r13 = t120;

    // 0x180c149aa: add rbx, r13
    rbx = t121;

    // 0x180c149b7: mov r9, qword ptr [rbp - 0x50]
    r9 = v3014;

    // 0x180c149bb: mov rdi, r9
    rdi = v5844;

    // 0x180c149be: xor rdi, rsi
    rdi = v5842;

    // 0x180c149c5: mov rcx, rdi
    rcx = v5855;

    // 0x180c149cc: mov rax, rdi
    rax = v5855;

    // 0x180c149e0: mov r13, r9
    r13 = v5844;

    // 0x180c149e3: xor r13, r8
    r13 = v5884;

    // 0x180c149ea: mov rcx, r13
    rcx = v5895;

    // 0x180c149f1: mov rdx, r13
    rdx = v5895;

    // 0x180c14a23: mov rsi, r9
    rsi = v5844;

    // 0x180c14a26: xor rsi, rax
    rsi = v5962;

    // 0x180c14a2d: mov rcx, rsi
    rcx = v5973;

    // 0x180c14a34: mov r8, rsi
    r8 = v5973;

    // 0x180c14a55: imul rbx, r11
    rbx = t122;

    // 0x180c14a5c: mov r8, qword ptr [rbp - 0x10]
    r8 = v2904;

    // 0x180c14a63: lea rax, [r12 + rbx]
    rax = t123;

    // 0x180c14a67: add rax, r15
    rax = t124;

    // 0x180c14a74: sub r13, rax
    r13 = t125;

    // 0x180c14a7f: imul r13, rsi
    r13 = v6056;

    // 0x180c14a97: mov r14, r9
    r14 = v5844;

    // 0x180c14a9a: xor r14, rsi
    r14 = v6097;

    // 0x180c14aa1: mov rcx, r14
    rcx = v6108;

    // 0x180c14aa8: mov r8, r14
    r8 = v6108;

    // 0x180c14ad3: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4496;

    // 0x180c14ad7: mov r11, qword ptr [rcx + rsi]
    r11 = v3995;

    // 0x180c14ae2: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4803;

    // 0x180c14afa: mov r14, r8
    r14 = v6183;

    // 0x180c14b07: xor r9, r10
    r9 = v6192;

    // 0x180c14b0e: mov rcx, r9
    rcx = v6201;

    // 0x180c14b15: mov r8, r9
    r8 = v6201;

    // 0x180c14b2d: mov rcx, r8
    rcx = v6241;

    // 0x180c14b30: sub rcx, r15
    rcx = t126;

    // 0x180c14b33: sub rcx, r12
    rcx = t127;

    // 0x180c14b36: sub rcx, rbx
    rcx = t128;

    // 0x180c14b39: sub rcx, r13
    rcx = t129;

    // 0x180c14b46: add rdx, rcx
    rdx = t130;

    // 0x180c14b49: add rax, qword ptr [rbp - 0x80]
    rax = t131;

    // 0x180c14b4d: add rax, r13
    rax = t132;

    // 0x180c14b5a: add rcx, rax
    rcx = t133;

    // 0x180c14b61: add rcx, rdx
    rcx = v6321;

    // 0x180c14b64: mov r10, rcx
    r10 = v6333;

    // 0x180c14b6b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2805;

    // 0x180c14b6f: sub rcx, r11
    rcx = t134;

    // 0x180c14b72: mov r9, qword ptr [rbp - 0x58]
    r9 = v5778;

    // 0x180c14b76: mov rax, r9
    rax = v6364;

    // 0x180c14b79: imul rax, rcx
    rax = t135;

    // 0x180c14b7d: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2962;

    // 0x180c14b84: sub rdi, r11
    rdi = t136;

    // 0x180c14b87: lea rdx, [rax + r11]
    rdx = t137;

    // 0x180c14b8b: sub rdi, rax
    rdi = t138;

    // 0x180c14b8e: sub rcx, rax
    rcx = t139;

    // 0x180c14b91: imul rdi, qword ptr [rbp - 0x20]
    rdi = v6384;

    // 0x180c14b96: add rdx, rdi
    rdx = t140;

    // 0x180c14b99: sub rcx, rdi
    rcx = t141;

    // 0x180c14ba4: add rcx, rdx
    rcx = v6404;

    // 0x180c14ba7: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2673;

    // 0x180c14bbf: mov rax, qword ptr [rbp - 0x18]
    rax = v3585;

    // 0x180c14bd4: and edx, r9d
    rdx = t142;

    // 0x180c14bd7: mov rax, qword ptr [rbp - 0xf0]
    rax = v2831;

    // 0x180c14bde: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3001;

    // 0x180c14be5: sub rax, rcx
    rax = t143;

    // 0x180c14be8: or edx, r14d
    rdx = t142;

    // 0x180c14beb: imul rdx, rax
    rdx = t144;

    // 0x180c14bef: add rdx, rcx
    rdx = t145;

    // 0x180c14bf6: mov rdx, rdi
    rdx = v6443;

    // 0x180c14bf9: mov rax, qword ptr [rbp - 0x90]
    rax = v5355;

    // 0x180c14c00: sub rax, qword ptr [rbp - 0x30]
    rax = t146;

    // 0x180c14c0e: add rcx, rax
    rcx = t147;

    // 0x180c14c11: mov r11, qword ptr [rbp - 0xa0]
    r11 = v5326;

    // 0x180c14c2a: imul r9, qword ptr [rbp - 0x28]
    r9 = t148;

    // 0x180c14c39: add r14, r9
    r14 = t149;

    // 0x180c14c3c: mov rax, qword ptr [rbp - 0xa8]
    rax = v5159;

    // 0x180c14c43: imul r14, rax
    r14 = v6599;

    // 0x180c14c47: sub r9, r14
    r9 = t150;

    // 0x180c14c54: add rbx, r9
    rbx = t151;

    // 0x180c14c5b: or r11, rax
    r11 = v6607;

    // 0x180c14c5e: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2844;

    // 0x180c14c65: mov rax, qword ptr [rbp - 0x78]
    rax = v2930;

    // 0x180c14c69: sub r12, rax
    r12 = t152;

    // 0x180c14c6c: sub rsi, rax
    rsi = t153;

    // 0x180c14c6f: mov rax, qword ptr [rbp - 0xc0]
    rax = v3891;

    // 0x180c14c76: imul rax, r11
    rax = v6662;

    // 0x180c14c7a: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3929;

    // 0x180c14c81: sub rcx, rax
    rcx = t154;

    // 0x180c14c84: mov r13, qword ptr [rbp - 0x60]
    r13 = v5623;

    // 0x180c14c88: imul rcx, r13
    rcx = v6670;

    // 0x180c14c8c: sub r12, rax
    r12 = t155;

    // 0x180c14c8f: sub r12, rcx
    r12 = t156;

    // 0x180c14c9c: add r12, r10
    r12 = t157;

    // 0x180c14c9f: mov r15, r12
    r15 = v6702;

    // 0x180c14ca2: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5778;

    // 0x180c14ca6: imul r15, rdi
    r15 = t158;

    // 0x180c14caa: sub rsi, rax
    rsi = t159;

    // 0x180c14cad: sub rsi, rcx
    rsi = t160;

    // 0x180c14cb0: sub rsi, r15
    rsi = t161;

    // 0x180c14cb3: add rsi, r10
    rsi = t162;

    // 0x180c14cb6: add rax, qword ptr [rbp - 0xc8]
    rax = t163;

    // 0x180c14cbd: add rax, rcx
    rax = t164;

    // 0x180c14cc0: sub r12, r15
    r12 = t165;

    // 0x180c14cc3: add rax, r15
    rax = t166;

    // 0x180c14cc6: mov r8, qword ptr [rbp - 0x20]
    r8 = v6064;

    // 0x180c14cca: imul rsi, r8
    rsi = v6742;

    // 0x180c14cce: sub r12, rsi
    r12 = t167;

    // 0x180c14cd1: add rax, rsi
    rax = t168;

    // 0x180c14cd4: mov r15, qword ptr [rbp - 0x10]
    r15 = v6190;

    // 0x180c14cdc: add rax, r12
    rax = v6796;

    // 0x180c14ce6: or r15, r8
    r15 = v6782;

    // 0x180c14ce9: or r15, rdi
    r15 = t169;

    // 0x180c14cec: sub r9, rbx
    r9 = v6613;

    // 0x180c14cf9: add rsi, r9
    rsi = t170;

    // 0x180c14cfc: imul rsi, r13
    rsi = v6853;

    // 0x180c14d00: sub r9, rsi
    r9 = t171;

    // 0x180c14d0d: add r10, r9
    r10 = t172;

    // 0x180c14d10: imul r10, rdi
    r10 = t173;

    // 0x180c14d14: mov rax, qword ptr [rbp - 0x100]
    rax = v2975;

    // 0x180c14d1b: mov r13, qword ptr [rbp - 0x68]
    r13 = v4660;

    // 0x180c14d1f: sub rax, r13
    rax = t174;

    // 0x180c14d22: imul rdi, rax
    rdi = t175;

    // 0x180c14d26: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2988;

    // 0x180c14d2d: sub rcx, r13
    rcx = t176;

    // 0x180c14d30: add r13, rdi
    r13 = t177;

    // 0x180c14d33: sub rcx, rdi
    rcx = t178;

    // 0x180c14d36: sub rax, rdi
    rax = t179;

    // 0x180c14d39: imul rcx, r8
    rcx = v6921;

    // 0x180c14d3d: add r13, rcx
    r13 = t180;

    // 0x180c14d40: sub rax, rcx
    rax = t181;

    // 0x180c14d43: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6190;

    // 0x180c14d4b: add rax, r13
    rax = v6941;

    // 0x180c14d55: mov rax, qword ptr [rbp - 0xd8]
    rax = v3569;

    // 0x180c14d5c: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4169;

    // 0x180c14d73: imul r12, r11
    r12 = v6996;

    // 0x180c14d7a: mov r13, qword ptr [rbp - 0x48]
    r13 = v6471;

    // 0x180c14d81: mov rcx, rax
    rcx = v7008;

    // 0x180c14d91: imul r11, qword ptr [rbp - 0x60]
    r11 = v7030;

    // 0x180c14d96: mov rax, qword ptr [rbp - 0x50]
    rax = v3014;

    // 0x180c14da0: mov r13, rax
    r13 = v7052;

    // 0x180c14db0: imul rax, r15
    rax = t182;

    // 0x180c14dbe: add r12, rax
    r12 = t183;

    // 0x180c14dc1: mov r11, rdx
    r11 = v6552;

    // 0x180c14dcb: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4818;

    // 0x180c14dcf: mov rax, qword ptr [rbp - 0x38]
    rax = v6241;

    // 0x180c14dd3: sub rax, rcx
    rax = t184;

    // 0x180c14dd6: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6576;

    // 0x180c14dda: sub rax, rdx
    rax = v7117;

    // 0x180c14ddd: mov r15, rax
    r15 = v7127;

    // 0x180c14dea: add rax, r15
    rax = t185;

    // 0x180c14ded: add rcx, qword ptr [rbp - 0x80]
    rcx = t186;

    // 0x180c14df1: add rcx, rdx
    rcx = v7147;

    // 0x180c14dfe: add rdx, rcx
    rdx = t187;

    // 0x180c14e05: add rdx, rax
    rdx = v7165;

    // 0x180c14e0f: mov r12, r11
    r12 = v7100;

    // 0x180c14e1c: imul rax, qword ptr [rbp - 0x28]
    rax = t188;

    // 0x180c14e21: sub r9, r10
    r9 = t189;

    // 0x180c14e2e: add rdx, r9
    rdx = t190;

    // 0x180c14e31: imul rdx, r8
    rdx = v7214;

    // 0x180c14e35: sub r9, rdx
    r9 = t191;

    // 0x180c14e42: add r8, r9
    r8 = t192;

    // 0x180c14e49: add rax, qword ptr [rbp - 0x70]
    rax = t193;

    // 0x180c14e4d: add rax, r14
    rax = t194;

    // 0x180c14e50: add rax, rbx
    rax = v7256;

    // 0x180c14e53: add rax, rsi
    rax = t195;

    // 0x180c14e56: add rax, r10
    rax = t196;

    // 0x180c14e59: add rax, rdx
    rax = t197;

    // 0x180c14e5c: add rax, r8
    rax = v7288;

    // 0x180c14e69: add rdx, rax
    rdx = t198;

    // 0x180c14e6c: add rdx, qword ptr [rbp - 0x40]
    rdx = t199;

    // 0x180c14e77: pop rbp
    rbp = v2057;

    // 0x1803c52e2: mov rsp, r12
    rsp = v7196;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6435;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6533;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6810;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6963;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7092;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7364;

    // 0x18014a178: mov rax, rcx
    rax = v7362;

    // 0x18014a185: mov rsi, rcx
    rsi = v7362;

    // 0x18014a188: imul rsi, r11
    rsi = t200;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7470;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t201;

    // 0x18014a193: mov rcx, rsi
    rcx = v7470;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t202;

    // 0x18014a19a: shr rdx, cl
    rdx = t203;

    // 0x18014a19d: xor rdx, rsi
    rdx = t204;

    // 0x18014a1a0: imul rdx, r11
    rdx = t205;

    // 0x18014a1a4: xor rdx, rax
    rdx = t206;

    // 0x18014a1b1: imul rax, rdx
    rax = t207;

    // 0x18014a1bf: xor rcx, rax
    rcx = t208;

    // 0x18014a1d1: imul rdx, rax
    rdx = t209;

    // 0x18014a1df: xor rsi, rdx
    rsi = t210;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7525;

    // 0x18014a1ea: mov rax, r11
    rax = v7555;

    // 0x18014a1ed: mul r10
    rax = t211;
    rdx = t212;

    // 0x18014a1f0: div r8
    rax = t213;
    rdx = t214;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t215;
    *(uint8_t*)0x7fff001fee4e = t216;
    *(uint8_t*)0x7fff001fee4d = t217;
    *(uint8_t*)0x7fff001fee4c = t218;
    *(uint8_t*)0x7fff001fee4b = t219;
    *(uint8_t*)0x7fff001fee4a = t220;
    *(uint8_t*)0x7fff001fee49 = t221;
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
    *(uint8_t*)0x7fff001fee7f = t222;
    *(uint8_t*)0x7fff001fee7e = t223;
    *(uint8_t*)0x7fff001fee7d = t224;
    *(uint8_t*)0x7fff001fee7c = t225;
    *(uint8_t*)0x7fff001fee7b = t226;
    *(uint8_t*)0x7fff001fee7a = t227;
    *(uint8_t*)0x7fff001fee79 = t228;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t229;
    *(uint8_t*)0x7fff001fee26 = t230;
    *(uint8_t*)0x7fff001fee25 = t231;
    *(uint8_t*)0x7fff001fee24 = t232;
    *(uint8_t*)0x7fff001fee23 = t233;
    *(uint8_t*)0x7fff001fee22 = t234;
    *(uint8_t*)0x7fff001fee21 = t235;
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
    *(uint8_t*)0x7fff001feebf = t236;
    *(uint8_t*)0x7fff001feebe = t237;
    *(uint8_t*)0x7fff001feebd = t238;
    *(uint8_t*)0x7fff001feebc = t239;
    *(uint8_t*)0x7fff001feebb = t240;
    *(uint8_t*)0x7fff001feeba = t241;
    *(uint8_t*)0x7fff001feeb9 = t242;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t243;
    *(uint8_t*)0x7fff001feec6 = t244;
    *(uint8_t*)0x7fff001feec5 = t245;
    *(uint8_t*)0x7fff001feec4 = t246;
    *(uint8_t*)0x7fff001feec3 = t247;
    *(uint8_t*)0x7fff001feec2 = t248;
    *(uint8_t*)0x7fff001feec1 = t249;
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
    *(uint8_t*)0x7fff001feee7 = t250;
    *(uint8_t*)0x7fff001feee6 = t251;
    *(uint8_t*)0x7fff001feee5 = t252;
    *(uint8_t*)0x7fff001feee4 = t253;
    *(uint8_t*)0x7fff001feee3 = t254;
    *(uint8_t*)0x7fff001feee2 = t255;
    *(uint8_t*)0x7fff001feee1 = t256;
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
    *(uint8_t*)0x7fff001feeff = t257;
    *(uint8_t*)0x7fff001feefe = t258;
    *(uint8_t*)0x7fff001feefd = t259;
    *(uint8_t*)0x7fff001feefc = t260;
    *(uint8_t*)0x7fff001feefb = t261;
    *(uint8_t*)0x7fff001feefa = t262;
    *(uint8_t*)0x7fff001feef9 = t263;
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
    *(uint8_t*)0x7fff001fef0f = t264;
    *(uint8_t*)0x7fff001fef0e = t265;
    *(uint8_t*)0x7fff001fef0d = t266;
    *(uint8_t*)0x7fff001fef0c = t267;
    *(uint8_t*)0x7fff001fef0b = t268;
    *(uint8_t*)0x7fff001fef0a = t269;
    *(uint8_t*)0x7fff001fef09 = t270;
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
    *(uint8_t*)0x7fff001fef37 = t271;
    *(uint8_t*)0x7fff001fef36 = t272;
    *(uint8_t*)0x7fff001fef35 = t273;
    *(uint8_t*)0x7fff001fef34 = t274;
    *(uint8_t*)0x7fff001fef33 = t275;
    *(uint8_t*)0x7fff001fef32 = t276;
    *(uint8_t*)0x7fff001fef31 = t277;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t278;
    *(uint8_t*)0x7fff001fef66 = t279;
    *(uint8_t*)0x7fff001fef65 = t280;
    *(uint8_t*)0x7fff001fef64 = t281;
    *(uint8_t*)0x7fff001fef63 = t282;
    *(uint8_t*)0x7fff001fef62 = t283;
    *(uint8_t*)0x7fff001fef61 = t284;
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
    *(uint8_t*)0x7fff001fef7f = t285;
    *(uint8_t*)0x7fff001fef7e = t286;
    *(uint8_t*)0x7fff001fef7d = t287;
    *(uint8_t*)0x7fff001fef7c = t288;
    *(uint8_t*)0x7fff001fef7b = t289;
    *(uint8_t*)0x7fff001fef7a = t290;
    *(uint8_t*)0x7fff001fef79 = t291;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t292;
    *(uint8_t*)0x7fff001fefbe = t293;
    *(uint8_t*)0x7fff001fefbd = t294;
    *(uint8_t*)0x7fff001fefbc = t295;
    *(uint8_t*)0x7fff001fefbb = t296;
    *(uint8_t*)0x7fff001fefba = t297;
    *(uint8_t*)0x7fff001fefb9 = t298;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803aa3b4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812459df: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812459f0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180c13f86: push rbp
    *(uint8_t*)0x7fff001fee37 = t292;
    *(uint8_t*)0x7fff001fee36 = t293;
    *(uint8_t*)0x7fff001fee35 = t294;
    *(uint8_t*)0x7fff001fee34 = t295;
    *(uint8_t*)0x7fff001fee33 = t296;
    *(uint8_t*)0x7fff001fee32 = t297;
    *(uint8_t*)0x7fff001fee31 = t298;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c13f95: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x1a;
    *(uint8_t*)0x7fff001fedb6 = 0x8a;
    *(uint8_t*)0x7fff001fedb5 = 0xc8;
    *(uint8_t*)0x7fff001fedb4 = 0xf2;
    *(uint8_t*)0x7fff001fedb3 = 0xc0;
    *(uint8_t*)0x7fff001fedb2 = 0x31;
    *(uint8_t*)0x7fff001fedb1 = 0xe1;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x180c13f9e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t299;
    *(uint8_t*)0x7fff001fedee = t300;
    *(uint8_t*)0x7fff001feded = t301;
    *(uint8_t*)0x7fff001fedec = t302;
    *(uint8_t*)0x7fff001fedeb = t303;
    *(uint8_t*)0x7fff001fedea = t304;
    *(uint8_t*)0x7fff001fede9 = t305;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x180c13fa7: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x7f;
    *(uint8_t*)0x7fff001fedc2 = 0xff;
    *(uint8_t*)0x7fff001fedc1 = 0xb6;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x180c13fb0: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t306;
    *(uint8_t*)0x7fff001fed46 = t307;
    *(uint8_t*)0x7fff001fed45 = t308;
    *(uint8_t*)0x7fff001fed44 = t309;
    *(uint8_t*)0x7fff001fed43 = t310;
    *(uint8_t*)0x7fff001fed42 = t311;
    *(uint8_t*)0x7fff001fed41 = t312;
    *(uint64_t*)0x7fff001fed40 = v2831;

    // 0x180c13fbf: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t313;
    *(uint8_t*)0x7fff001fed3e = t314;
    *(uint8_t*)0x7fff001fed3d = t315;
    *(uint8_t*)0x7fff001fed3c = t316;
    *(uint8_t*)0x7fff001fed3b = t317;
    *(uint8_t*)0x7fff001fed3a = t318;
    *(uint8_t*)0x7fff001fed39 = t319;
    *(uint64_t*)0x7fff001fed38 = v2844;

    // 0x180c13fed: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x2995501bde762c1;

    // 0x180c13ff0: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180c14000: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x2995501bde762c2;

    // 0x180c14007: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2904;

    // 0x180c14024: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t320;
    *(uint8_t*)0x7fff001fedbe = t321;
    *(uint8_t*)0x7fff001fedbd = t322;
    *(uint8_t*)0x7fff001fedbc = t323;
    *(uint8_t*)0x7fff001fedbb = t324;
    *(uint8_t*)0x7fff001fedba = t325;
    *(uint8_t*)0x7fff001fedb9 = t326;
    *(uint64_t*)0x7fff001fedb8 = v2930;

    // 0x180c14030: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t327;
    *(uint8_t*)0x7fff001fee0e = t328;
    *(uint8_t*)0x7fff001fee0d = t329;
    *(uint8_t*)0x7fff001fee0c = t330;
    *(uint8_t*)0x7fff001fee0b = t331;
    *(uint8_t*)0x7fff001fee0a = t332;
    *(uint8_t*)0x7fff001fee09 = t333;
    *(uint64_t*)0x7fff001fee08 = v2949;

    // 0x180c1403c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t334;
    *(uint8_t*)0x7fff001fed66 = t335;
    *(uint8_t*)0x7fff001fed65 = t336;
    *(uint8_t*)0x7fff001fed64 = t337;
    *(uint8_t*)0x7fff001fed63 = t338;
    *(uint8_t*)0x7fff001fed62 = t339;
    *(uint8_t*)0x7fff001fed61 = t340;
    *(uint64_t*)0x7fff001fed60 = v2962;

    // 0x180c1404b: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t341;
    *(uint8_t*)0x7fff001fed36 = t342;
    *(uint8_t*)0x7fff001fed35 = t343;
    *(uint8_t*)0x7fff001fed34 = t344;
    *(uint8_t*)0x7fff001fed33 = t345;
    *(uint8_t*)0x7fff001fed32 = t346;
    *(uint8_t*)0x7fff001fed31 = t347;
    *(uint64_t*)0x7fff001fed30 = v2975;

    // 0x180c1405a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v2988;

    // 0x180c14069: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t348;
    *(uint8_t*)0x7fff001fed4e = t349;
    *(uint8_t*)0x7fff001fed4d = t350;
    *(uint8_t*)0x7fff001fed4c = t351;
    *(uint8_t*)0x7fff001fed4b = t352;
    *(uint8_t*)0x7fff001fed4a = t353;
    *(uint8_t*)0x7fff001fed49 = t354;
    *(uint64_t*)0x7fff001fed48 = v3001;

    // 0x180c14078: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3014;

    // 0x180c14084: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t355;
    *(uint8_t*)0x7fff001fee06 = t356;
    *(uint8_t*)0x7fff001fee05 = t357;
    *(uint8_t*)0x7fff001fee04 = t358;
    *(uint8_t*)0x7fff001fee03 = t359;
    *(uint8_t*)0x7fff001fee02 = t360;
    *(uint8_t*)0x7fff001fee01 = t361;
    *(uint64_t*)0x7fff001fee00 = v3027;

    // 0x180c140a0: cmp r9d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c140bf: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c140ee: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c1411b: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x4ec5be43c2b5fd06;

    // 0x180c14140: cmp r10, r11
    *(bytes<0>*)<sym> = v3254;

    // 0x180c14163: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x2e06a80f25e41320;

    // 0x180c14183: cmp r8, r10
    *(bytes<0>*)<sym> = v3350;

    // 0x180c14217: mov qword ptr [rsi + rdi], r10
    *(uint64_t*)0x7fff001feda8 = v3542;

    // 0x180c1423e: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x32;
    *(uint8_t*)0x7fff001fed5e = 0x56;
    *(uint8_t*)0x7fff001fed5d = 0x1f;
    *(uint8_t*)0x7fff001fed5c = 0x78;
    *(uint8_t*)0x7fff001fed5b = 0x7;
    *(uint8_t*)0x7fff001fed5a = 0xbf;
    *(uint8_t*)0x7fff001fed59 = 0xd8;
    *(uint64_t*)0x7fff001fed58 = v3569;

    // 0x180c14287: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0xcb;
    *(uint8_t*)0x7fff001fed56 = 0x25;
    *(uint8_t*)0x7fff001fed55 = 0x48;
    *(uint8_t*)0x7fff001fed54 = 0x3b;
    *(uint8_t*)0x7fff001fed53 = 0xcd;
    *(uint8_t*)0x7fff001fed52 = 0x3f;
    *(uint8_t*)0x7fff001fed51 = 0xd;
    *(uint64_t*)0x7fff001fed50 = v3663;

    // 0x180c142a2: mov qword ptr [rsi + rdx], rdi
    *(uint64_t*)0x7fff001feda8 = v3690;

    // 0x180c14342: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t362;
    *(uint8_t*)0x7fff001fed76 = t363;
    *(uint8_t*)0x7fff001fed75 = t364;
    *(uint8_t*)0x7fff001fed74 = t365;
    *(uint8_t*)0x7fff001fed73 = t366;
    *(uint8_t*)0x7fff001fed72 = t367;
    *(uint8_t*)0x7fff001fed71 = t368;
    *(uint64_t*)0x7fff001fed70 = v3891;

    // 0x180c14366: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t369;
    *(uint8_t*)0x7fff001fed7e = t370;
    *(uint8_t*)0x7fff001fed7d = t371;
    *(uint8_t*)0x7fff001fed7c = t372;
    *(uint8_t*)0x7fff001fed7b = t373;
    *(uint8_t*)0x7fff001fed7a = t374;
    *(uint8_t*)0x7fff001fed79 = t375;
    *(uint64_t*)0x7fff001fed78 = v3929;

    // 0x180c14388: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t376;
    *(uint8_t*)0x7fff001fed6e = t377;
    *(uint8_t*)0x7fff001fed6d = t378;
    *(uint8_t*)0x7fff001fed6c = t379;
    *(uint8_t*)0x7fff001fed6b = t380;
    *(uint8_t*)0x7fff001fed6a = t381;
    *(uint8_t*)0x7fff001fed69 = t382;
    *(uint64_t*)0x7fff001fed68 = v3968;

    // 0x180c1439f: mov qword ptr [rdi + rdx], rsi
    *(uint8_t*)0x7fff001fedaf = t383;
    *(uint8_t*)0x7fff001fedae = t384;
    *(uint8_t*)0x7fff001fedad = t385;
    *(uint8_t*)0x7fff001fedac = t386;
    *(uint8_t*)0x7fff001fedab = t387;
    *(uint8_t*)0x7fff001fedaa = t388;
    *(uint8_t*)0x7fff001feda9 = t389;
    *(uint64_t*)0x7fff001feda8 = v3995;

    // 0x180c1443c: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0xf0;
    *(uint8_t*)0x7fff001fed86 = 0xa3;
    *(uint8_t*)0x7fff001fed85 = 0x71;
    *(uint8_t*)0x7fff001fed84 = 0x88;
    *(uint8_t*)0x7fff001fed83 = 0xc7;
    *(uint8_t*)0x7fff001fed82 = 0x5b;
    *(uint8_t*)0x7fff001fed81 = 0x60;
    *(uint64_t*)0x7fff001fed80 = v4169;

    // 0x180c1447e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3337;

    // 0x180c144bd: mov qword ptr [rdi + rdx], rsi
    *(uint8_t*)0x18032093f = 0x0;
    *(uint8_t*)0x18032093e = 0x0;
    *(uint8_t*)0x18032093d = 0x0;
    *(uint8_t*)0x18032093c = 0x0;
    *(uint8_t*)0x18032093b = 0x0;
    *(uint8_t*)0x18032093a = 0x0;
    *(uint8_t*)0x180320939 = 0x0;
    *(uint64_t*)0x180320938 = v4313;

    // 0x180c14502: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3585;

    // 0x180c14559: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t390;
    *(uint8_t*)0x7fff001fedf6 = t391;
    *(uint8_t*)0x7fff001fedf5 = t392;
    *(uint8_t*)0x7fff001fedf4 = t393;
    *(uint8_t*)0x7fff001fedf3 = t394;
    *(uint8_t*)0x7fff001fedf2 = t395;
    *(uint8_t*)0x7fff001fedf1 = t396;
    *(uint64_t*)0x7fff001fedf0 = v4496;

    // 0x180c14627: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t397;
    *(uint8_t*)0x7fff001fedce = t398;
    *(uint8_t*)0x7fff001fedcd = t399;
    *(uint8_t*)0x7fff001fedcc = t400;
    *(uint8_t*)0x7fff001fedcb = t401;
    *(uint8_t*)0x7fff001fedca = t402;
    *(uint8_t*)0x7fff001fedc9 = t403;
    *(uint64_t*)0x7fff001fedc8 = v4660;

    // 0x180c1465e: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4803;

    // 0x180c14665: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t404;
    *(uint8_t*)0x7fff001fee06 = t405;
    *(uint8_t*)0x7fff001fee05 = t406;
    *(uint8_t*)0x7fff001fee04 = t407;
    *(uint8_t*)0x7fff001fee03 = t408;
    *(uint8_t*)0x7fff001fee02 = t409;
    *(uint8_t*)0x7fff001fee01 = t410;
    *(uint64_t*)0x7fff001fee00 = v4818;

    // 0x180c146b7: cmp rbx, rcx
    *(bytes<0>*)<sym> = t411;

    // 0x180c146c2: and ecx, edx
    *(bytes<0>*)<sym> = t412;

    // 0x180c146c7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t413;
    *(uint8_t*)0x7fff001fee0e = t414;
    *(uint8_t*)0x7fff001fee0d = t415;
    *(uint8_t*)0x7fff001fee0c = t416;
    *(uint8_t*)0x7fff001fee0b = t417;
    *(uint8_t*)0x7fff001fee0a = t418;
    *(uint8_t*)0x7fff001fee09 = t419;
    *(uint64_t*)0x7fff001fee08 = v4935;

    // 0x180c1470b: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x180c14784: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5159;

    // 0x180c147e0: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xab8214e3a456d773;

    // 0x180c14812: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5326;

    // 0x180c14823: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0xa;
    *(uint8_t*)0x7fff001feda6 = 0xb5;
    *(uint8_t*)0x7fff001feda5 = 0x76;
    *(uint8_t*)0x7fff001feda4 = 0xf3;
    *(uint8_t*)0x7fff001feda3 = 0x56;
    *(uint8_t*)0x7fff001feda2 = 0xf7;
    *(uint8_t*)0x7fff001feda1 = 0x47;
    *(uint64_t*)0x7fff001feda0 = v5355;

    // 0x180c1490c: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5623;

    // 0x180c14958: cmp r9, rcx
    *(bytes<0>*)<sym> = t420;

    // 0x180c14984: movzx ecx, dl
    *(bytes<0>*)<sym> = t421;
    *(bytes<0>*)<sym> = t422;

    // 0x180c14987: and esi, ecx
    *(bytes<0>*)<sym> = t423;

    // 0x180c1498c: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t424;
    *(uint8_t*)0x7fff001fedde = t425;
    *(uint8_t*)0x7fff001feddd = t426;
    *(uint8_t*)0x7fff001feddc = t427;
    *(uint8_t*)0x7fff001feddb = t428;
    *(uint8_t*)0x7fff001fedda = t429;
    *(uint8_t*)0x7fff001fedd9 = t430;
    *(uint64_t*)0x7fff001fedd8 = v5778;

    // 0x180c14a7b: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6064;

    // 0x180c14ac6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7bfda180f8424ca3;

    // 0x180c14b29: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0xf9;
    *(uint8_t*)0x7fff001fedfe = 0xbc;
    *(uint8_t*)0x7fff001fedfd = 0x85;
    *(uint8_t*)0x7fff001fedfc = 0x7e;
    *(uint8_t*)0x7fff001fedfb = 0x3f;
    *(uint8_t*)0x7fff001fedfa = 0x80;
    *(uint8_t*)0x7fff001fedf9 = 0x70;
    *(uint64_t*)0x7fff001fedf8 = v6241;

    // 0x180c14b67: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t431;
    *(uint8_t*)0x7fff001fedf6 = t432;
    *(uint8_t*)0x7fff001fedf5 = t433;
    *(uint8_t*)0x7fff001fedf4 = t434;
    *(uint8_t*)0x7fff001fedf3 = t435;
    *(uint8_t*)0x7fff001fedf2 = t436;
    *(uint8_t*)0x7fff001fedf1 = t437;
    *(uint64_t*)0x7fff001fedf0 = v6333;

    // 0x180c14ba0: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6190;

    // 0x180c14bae: mov qword ptr [rdi], r10
    *(uint8_t*)0x7fff001fee47 = t438;
    *(uint8_t*)0x7fff001fee46 = t439;
    *(uint8_t*)0x7fff001fee45 = t440;
    *(uint8_t*)0x7fff001fee44 = t441;
    *(uint8_t*)0x7fff001fee43 = t442;
    *(uint8_t*)0x7fff001fee42 = t443;
    *(uint8_t*)0x7fff001fee41 = t444;
    *(uint64_t*)0x7fff001fee40 = v6341;

    // 0x180c14bb1: mov qword ptr [rdi + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t445;
    *(uint8_t*)0x7fff001fee7e = t446;
    *(uint8_t*)0x7fff001fee7d = t447;
    *(uint8_t*)0x7fff001fee7c = t448;
    *(uint8_t*)0x7fff001fee7b = t449;
    *(uint8_t*)0x7fff001fee7a = t450;
    *(uint8_t*)0x7fff001fee79 = t451;
    *(uint64_t*)0x7fff001fee78 = v6435;

    // 0x180c14bc6: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xa5;
    *(uint8_t*)0x7fff001fedee = 0xbf;
    *(uint8_t*)0x7fff001feded = 0x59;
    *(uint8_t*)0x7fff001fedec = 0xf5;
    *(uint8_t*)0x7fff001fedeb = 0xa8;
    *(uint8_t*)0x7fff001fedea = 0xef;
    *(uint8_t*)0x7fff001fede9 = 0x80;
    *(uint64_t*)0x7fff001fede8 = v6471;

    // 0x180c14bd4: and edx, r9d
    *(bytes<0>*)<sym> = t452;

    // 0x180c14bf2: mov qword ptr [rdi + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t453;
    *(uint8_t*)0x7fff001feebe = t454;
    *(uint8_t*)0x7fff001feebd = t455;
    *(uint8_t*)0x7fff001feebc = t456;
    *(uint8_t*)0x7fff001feebb = t457;
    *(uint8_t*)0x7fff001feeba = t458;
    *(uint8_t*)0x7fff001feeb9 = t459;
    *(uint64_t*)0x7fff001feeb8 = v6533;

    // 0x180c14c1c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6576;

    // 0x180c14cdf: mov qword ptr [rdx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t460;
    *(uint8_t*)0x7fff001feec6 = t461;
    *(uint8_t*)0x7fff001feec5 = t462;
    *(uint8_t*)0x7fff001feec4 = t463;
    *(uint8_t*)0x7fff001feec3 = t464;
    *(uint8_t*)0x7fff001feec2 = t465;
    *(uint8_t*)0x7fff001feec1 = t466;
    *(uint64_t*)0x7fff001feec0 = v6810;

    // 0x180c14d4e: mov qword ptr [rdx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t467;
    *(uint8_t*)0x7fff001fef0e = t468;
    *(uint8_t*)0x7fff001fef0d = t469;
    *(uint8_t*)0x7fff001fef0c = t470;
    *(uint8_t*)0x7fff001fef0b = t471;
    *(uint8_t*)0x7fff001fef0a = t472;
    *(uint8_t*)0x7fff001fef09 = t473;
    *(uint64_t*)0x7fff001fef08 = v6963;

    // 0x180c14dc4: mov qword ptr [rdx + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t474;
    *(uint8_t*)0x7fff001fefb6 = t475;
    *(uint8_t*)0x7fff001fefb5 = t476;
    *(uint8_t*)0x7fff001fefb4 = t477;
    *(uint8_t*)0x7fff001fefb3 = t478;
    *(uint8_t*)0x7fff001fefb2 = t479;
    *(uint8_t*)0x7fff001fefb1 = t480;
    *(uint64_t*)0x7fff001fefb0 = v7092;

    // 0x180c14e08: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t481;
    *(uint8_t*)0x7fff001fefde = t482;
    *(uint8_t*)0x7fff001fefdd = t483;
    *(uint8_t*)0x7fff001fefdc = t484;
    *(uint8_t*)0x7fff001fefdb = t485;
    *(uint8_t*)0x7fff001fefda = t486;
    *(uint8_t*)0x7fff001fefd9 = t487;
    *(uint64_t*)0x7fff001fefd8 = v7177;

    // 0x1803c52e5: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x52;
    *(uint64_t*)0x7fff001fee38 = 0x1803c52ea;

    // 0x1803c52f2: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x52;
    *(uint64_t*)0x7fff001feff8 = 0x1803c52f7;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t488;
    *(uint8_t*)0x7fff001feff6 = t489;
    *(uint8_t*)0x7fff001feff5 = t490;
    *(uint8_t*)0x7fff001feff4 = t491;
    *(uint8_t*)0x7fff001feff3 = t492;
    *(uint8_t*)0x7fff001feff2 = t493;
    *(uint8_t*)0x7fff001feff1 = t494;
    *(uint64_t*)0x7fff001feff0 = v7390;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t495;
    *(uint8_t*)0x7fff001fefee = t496;
    *(uint8_t*)0x7fff001fefed = t497;
    *(uint8_t*)0x7fff001fefec = t498;
    *(uint8_t*)0x7fff001fefeb = t499;
    *(uint8_t*)0x7fff001fefea = t500;
    *(uint8_t*)0x7fff001fefe9 = t501;
    *(uint64_t*)0x7fff001fefe8 = v7348;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t502;
    *(uint8_t*)0x7fff001fefe6 = t503;
    *(uint8_t*)0x7fff001fefe5 = t504;
    *(uint8_t*)0x7fff001fefe4 = t505;
    *(uint8_t*)0x7fff001fefe3 = t506;
    *(uint8_t*)0x7fff001fefe2 = t507;
    *(uint8_t*)0x7fff001fefe1 = t508;
    *(uint64_t*)0x7fff001fefe0 = v7382;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7376;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t509;
```
