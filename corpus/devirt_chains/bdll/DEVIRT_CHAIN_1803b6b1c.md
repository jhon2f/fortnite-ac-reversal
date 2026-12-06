# Devirtualized pseudocode — chain bdll_1803b6b1c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b6b1c` |
| seed | `0x6fd281b1d12da323` |
| insns_emulated | `866` |
| expected_insns | `774` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 768 |
| raw mem_writes | 1085 |
| stmts after lifting | 1853 |
| constant-only writes before fold | 991 |
| constant-only writes after fold  | 991 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 450 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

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
    t1 = (v3453 + v3445)
    t2 = (v3474 + v3445)
    t3 = (v3545 + v3526)
    t4 = (v3445 + v2247)
    t5 = (v3585 + v3526)
    t6 = (v4275 ^ v4273)
    t7 = (v4277 * v4273)
    t8 = (v4288 >> 0x3c)
    t9 = (v4297 >> 0x20)
   t10 = (v4299 >> (zext<64>(extract<7:0>(v4290)) & 0x3f))
   t11 = (v4306 ^ v4284)
   t12 = (v4321 * v4273)
   t13 = (v4334 ^ v4332)
   t14 = (v4336 * v4332)
   t15 = (v4347 >> 0x3c)
   t16 = (v4356 >> 0x20)
   t17 = (v4358 >> (zext<64>(extract<7:0>(v4349)) & 0x3f))
   t18 = (v4365 ^ v4343)
   t19 = (v4372 * v4332)
   t20 = (v4328 ^ v4379)
   t21 = (v4390 ^ v4383)
   t22 = (v4401 ^ v4399)
   t23 = (v4403 * v4399)
   t24 = (v4414 >> 0x3c)
   t25 = (v4423 >> 0x20)
   t26 = (v4425 >> (zext<64>(extract<7:0>(v4416)) & 0x3f))
   t27 = (v4432 ^ v4410)
   t28 = (v4439 * v4399)
   t29 = (v4446 ^ v4379)
   t30 = (v4459 ^ v4457)
   t31 = (v4461 * v4457)
   t32 = (v4472 >> 0x3c)
   t33 = (v4481 >> 0x20)
   t34 = (v4483 >> (zext<64>(extract<7:0>(v4474)) & 0x3f))
   t35 = (v4497 ^ v4450)
   t36 = (v4499 | v4392)
   t37 = (v4490 ^ v4468)
   t38 = (v4513 * v4457)
   t39 = (v4520 ^ v4379)
   t40 = (v4531 ^ v4524)
   t41 = (v4533 | v4506)
   t42 = concat(0x0, ((v4592 == 1) ? 0x1 : 0x0))
   t43 = (v4600 ^ v4598)
   t44 = (v4602 * v4598)
   t45 = (v4613 >> 0x3c)
   t46 = (v4622 >> 0x20)
   t47 = (v4624 >> (zext<64>(extract<7:0>(v4615)) & 0x3f))
   t48 = zext<?>(v4638)
   t49 = (v4631 ^ v4609)
   t50 = (v4657 * v4598)
   t51 = (v4664 ^ v4379)
   t52 = (v4686 - v4313)
   t53 = (v4688 - v4576)
   t54 = (v4706 ^ v4704)
   t55 = (v4708 * v4704)
   t56 = (v4719 >> 0x3c)
   t57 = (v4728 >> 0x20)
   t58 = (v4730 >> (zext<64>(extract<7:0>(v4721)) & 0x3f))
   t59 = (v4744 + v4696)
   t60 = (v4737 ^ v4715)
   t61 = (v4754 * v4704)
   t62 = (v4767 ^ v4765)
   t63 = (v4769 * v4765)
   t64 = (v4780 >> 0x3c)
   t65 = (v4789 >> 0x20)
   t66 = (v4791 >> (zext<64>(extract<7:0>(v4782)) & 0x3f))
   t67 = (v4798 ^ v4776)
   t68 = (v4805 * v4765)
   t69 = (v4761 ^ v4812)
   t70 = (v4823 ^ v4816)
   t71 = (v4834 ^ v4832)
   t72 = (v4836 * v4832)
   t73 = (v4847 >> 0x3c)
   t74 = (v4856 >> 0x20)
   t75 = (v4858 >> (zext<64>(extract<7:0>(v4849)) & 0x3f))
   t76 = (v4865 ^ v4843)
   t77 = (v4872 * v4832)
   t78 = (v4879 ^ v4812)
   t79 = (v4892 ^ v4890)
   t80 = (v4894 * v4890)
   t81 = (v4905 >> 0x3c)
   t82 = (v4914 >> 0x20)
   t83 = (v4916 >> (zext<64>(extract<7:0>(v4907)) & 0x3f))
   t84 = (v4930 ^ v4883)
   t85 = (v4932 | v4825)
   t86 = (v4923 ^ v4901)
   t87 = (v4946 * v4890)
   t88 = (v4953 ^ v4812)
   t89 = (v4964 ^ v4957)
   t90 = (v4746 * v4639)
   t91 = (v4576 + v4973)
   t92 = (v4988 + v4313)
   t93 = (v4998 - v4990)
   t94 = (v4966 | v4939)
   t95 = concat(0x0, ((v5037 == 1) ? 0x1 : 0x0))
   t96 = (v5073 ^ v5060)
   t97 = (v5075 * v5060)
   t98 = (v5086 >> 0x3c)
   t99 = (v5095 >> 0x20)
  t100 = (v5097 >> (zext<64>(extract<7:0>(v5088)) & 0x3f))
  t101 = zext<?>(v5111)
  t102 = (v5104 ^ v5082)
  t103 = (v5119 * v5060)
  t104 = (v5126 ^ v4812)
  t105 = (v5137 - v4313)
  t106 = (v5139 - v4576)
  t107 = (v5147 - v4973)
  t108 = (v5155 - v5021)
  t109 = (v5171 + v5163)
  t110 = (v4990 + v5181)
  t111 = (v5183 + v5021)
  t112 = (v5199 + v5191)
  t113 = (v5173 * v5112)
  t114 = (v5201 + v5209)
  t115 = (v5130 - v5271)
  t116 = (v5283 * v5299)
  t117 = (v5291 - v5301)
  t118 = (v5324 + v5316)
  t119 = (v5453 * v5299)
  t120 = (v5443 - v5461)
  t121 = (v5484 + v5476)
  t122 = (v5476 - v5496)
  t123 = (v5519 + v5511)
  t124 = (v5334 * v5213)
  t125 = (v5521 * v5213)
  t126 = (v5529 | v5494)
  t127 = (v5610 - v5608)
  t128 = (v4070 - v5608)
  t129 = (v5666 + v5676)
  t130 = (v5658 - v5676)
  t131 = (v5650 - v5676)
  t132 = (v5688 * v5299)
  t133 = (v5680 + v5704)
  t134 = (v5696 - v5704)
  t135 = (v5716 * v5561)
  t136 = (v5724 + v5708)
  t137 = (v5784 + v5782)
  t138 = (v5816 - v5810)
  t139 = (v5786 - v5824)
  t140 = (v5866 + v5782)
  t141 = (v5874 - v5910)
  t142 = (v5898 - v5910)
  t143 = (v5890 + v5910)
  t144 = (v5914 * v5299)
  t145 = (v5922 - v5938)
  t146 = (v5930 + v5938)
  t147 = (v5942 * v5958)
  t148 = (v5950 + v5960)
  t149 = (v6019 + v6017)
  t150 = (v6021 - v6055)
  t151 = (v6111 - v6147)
  t152 = (v6151 * v6175)
  t153 = -(v6177)
  t154 = (v6181 * v5958)
  t155 = (v6189 + v6197)
  t156 = (v6228 - v6224)
  t157 = (v6230 + v6238)
  t158 = (v6252 - v6250)
  t159 = (v6274 - v6266)
  t160 = (v6286 | v6175)
  t161 = (v6292 | v6201)
  t162 = (v6248 * v6306)
  t163 = (v6313 + v6321)
  t164 = (v6354 - v6346)
  t165 = (v6356 * v6175)
  t166 = (v6368 - v6284)
  t167 = (v6370 - v6288)
  t168 = (v6378 - v6364)
  t169 = (v6386 * v6201)
  t170 = (v6288 + v6284)
  t171 = (v6398 + v6364)
  t172 = (v6406 + v6394)
  t173 = (v6439 - v6435)
  t174 = (v6441 + v6449)
  t175 = (v6451 * v6306)
  t176 = (v6463 + v6459)
  t177 = (v6502 + v5301)
  t178 = (v6520 + v6518)
  t179 = (v6522 + v5531)
  t180 = (v6577 + v4668)
  t181 = (v6628 + v5461)
  t182 = (v6636 + v5496)
  t183 = (v6644 + v5546)
  t184 = (v6660 + v6652)
  t185 = (v6662 + v5215)
  t186 = (v6824 * v6822)
  t187 = (v6830 >> 0x20)
  t188 = (v6839 >> 0x3c)
  t189 = (v6832 >> (zext<64>(extract<7:0>(v6841)) & 0x3f))
  t190 = (v6848 ^ v6826)
  t191 = (v6855 * v6822)
  t192 = (v6862 ^ v6820)
  t193 = (v6873 * v6866)
  t194 = (v6879 ^ v6875)
  t195 = (v6866 * v6896)
  t196 = (v6902 ^ v6898)
  t197 = (v6921 * v6818)
  t198 = extract<127:64>((zext<?>(v6921) * zext<?>(v6818)))
  t199 = extract<63:0>(bvudiv(concat(v6924, v6923), zext<?>(v6710)))
  t200 = extract<63:0>(bvurem(concat(v6924, v6923), zext<?>(v6710)))
  t201 = extract<63:56>(v2059)
  t202 = extract<55:48>(v2059)
  t203 = extract<47:40>(v2059)
  t204 = extract<39:32>(v2059)
  t205 = extract<31:24>(v2059)
  t206 = extract<23:16>(v2059)
  t207 = extract<15:8>(v2059)
  t208 = extract<63:56>(v2050)
  t209 = extract<55:48>(v2050)
  t210 = extract<47:40>(v2050)
  t211 = extract<39:32>(v2050)
  t212 = extract<31:24>(v2050)
  t213 = extract<23:16>(v2050)
  t214 = extract<15:8>(v2050)
  t215 = extract<63:56>(v2056)
  t216 = extract<55:48>(v2056)
  t217 = extract<47:40>(v2056)
  t218 = extract<39:32>(v2056)
  t219 = extract<31:24>(v2056)
  t220 = extract<23:16>(v2056)
  t221 = extract<15:8>(v2056)
  t222 = extract<63:56>(v2048)
  t223 = extract<55:48>(v2048)
  t224 = extract<47:40>(v2048)
  t225 = extract<39:32>(v2048)
  t226 = extract<31:24>(v2048)
  t227 = extract<23:16>(v2048)
  t228 = extract<15:8>(v2048)
  t229 = extract<63:56>(v2049)
  t230 = extract<55:48>(v2049)
  t231 = extract<47:40>(v2049)
  t232 = extract<39:32>(v2049)
  t233 = extract<31:24>(v2049)
  t234 = extract<23:16>(v2049)
  t235 = extract<15:8>(v2049)
  t236 = extract<63:56>(v2055)
  t237 = extract<55:48>(v2055)
  t238 = extract<47:40>(v2055)
  t239 = extract<39:32>(v2055)
  t240 = extract<31:24>(v2055)
  t241 = extract<23:16>(v2055)
  t242 = extract<15:8>(v2055)
  t243 = extract<63:56>(v2054)
  t244 = extract<55:48>(v2054)
  t245 = extract<47:40>(v2054)
  t246 = extract<39:32>(v2054)
  t247 = extract<31:24>(v2054)
  t248 = extract<23:16>(v2054)
  t249 = extract<15:8>(v2054)
  t250 = extract<63:56>(v2051)
  t251 = extract<55:48>(v2051)
  t252 = extract<47:40>(v2051)
  t253 = extract<39:32>(v2051)
  t254 = extract<31:24>(v2051)
  t255 = extract<23:16>(v2051)
  t256 = extract<15:8>(v2051)
  t257 = extract<63:56>(v2247)
  t258 = extract<55:48>(v2247)
  t259 = extract<47:40>(v2247)
  t260 = extract<39:32>(v2247)
  t261 = extract<31:24>(v2247)
  t262 = extract<23:16>(v2247)
  t263 = extract<15:8>(v2247)
  t264 = extract<63:56>(v2058)
  t265 = extract<55:48>(v2058)
  t266 = extract<47:40>(v2058)
  t267 = extract<39:32>(v2058)
  t268 = extract<31:24>(v2058)
  t269 = extract<23:16>(v2058)
  t270 = extract<15:8>(v2058)
  t271 = extract<63:56>(v2053)
  t272 = extract<55:48>(v2053)
  t273 = extract<47:40>(v2053)
  t274 = extract<39:32>(v2053)
  t275 = extract<31:24>(v2053)
  t276 = extract<23:16>(v2053)
  t277 = extract<15:8>(v2053)
  t278 = extract<63:56>(v2057)
  t279 = extract<55:48>(v2057)
  t280 = extract<47:40>(v2057)
  t281 = extract<39:32>(v2057)
  t282 = extract<31:24>(v2057)
  t283 = extract<23:16>(v2057)
  t284 = extract<15:8>(v2057)
  t285 = extract<63:56>(v3455)
  t286 = extract<55:48>(v3455)
  t287 = extract<47:40>(v3455)
  t288 = extract<39:32>(v3455)
  t289 = extract<31:24>(v3455)
  t290 = extract<23:16>(v3455)
  t291 = extract<15:8>(v3455)
  t292 = extract<63:56>(v3476)
  t293 = extract<55:48>(v3476)
  t294 = extract<47:40>(v3476)
  t295 = extract<39:32>(v3476)
  t296 = extract<31:24>(v3476)
  t297 = extract<23:16>(v3476)
  t298 = extract<15:8>(v3476)
  t299 = extract<63:56>(v3547)
  t300 = extract<55:48>(v3547)
  t301 = extract<47:40>(v3547)
  t302 = extract<39:32>(v3547)
  t303 = extract<31:24>(v3547)
  t304 = extract<23:16>(v3547)
  t305 = extract<15:8>(v3547)
  t306 = extract<63:56>(v3566)
  t307 = extract<55:48>(v3566)
  t308 = extract<47:40>(v3566)
  t309 = extract<39:32>(v3566)
  t310 = extract<31:24>(v3566)
  t311 = extract<23:16>(v3566)
  t312 = extract<15:8>(v3566)
  t313 = extract<63:56>(v3587)
  t314 = extract<55:48>(v3587)
  t315 = extract<47:40>(v3587)
  t316 = extract<39:32>(v3587)
  t317 = extract<31:24>(v3587)
  t318 = extract<23:16>(v3587)
  t319 = extract<15:8>(v3587)
  t320 = extract<63:56>(v4044)
  t321 = extract<55:48>(v4044)
  t322 = extract<47:40>(v4044)
  t323 = extract<39:32>(v4044)
  t324 = extract<31:24>(v4044)
  t325 = extract<23:16>(v4044)
  t326 = extract<15:8>(v4044)
  t327 = extract<63:56>(v4057)
  t328 = extract<55:48>(v4057)
  t329 = extract<47:40>(v4057)
  t330 = extract<39:32>(v4057)
  t331 = extract<31:24>(v4057)
  t332 = extract<23:16>(v4057)
  t333 = extract<15:8>(v4057)
  t334 = extract<63:56>(v4072)
  t335 = extract<55:48>(v4072)
  t336 = extract<47:40>(v4072)
  t337 = extract<39:32>(v4072)
  t338 = extract<31:24>(v4072)
  t339 = extract<23:16>(v4072)
  t340 = extract<15:8>(v4072)
  t341 = extract<63:56>(v4098)
  t342 = extract<55:48>(v4098)
  t343 = extract<47:40>(v4098)
  t344 = extract<39:32>(v4098)
  t345 = extract<31:24>(v4098)
  t346 = extract<23:16>(v4098)
  t347 = extract<15:8>(v4098)
  t348 = (extract<31:0>(v4596) & 0x1)
  t349 = extract<63:56>(v4639)
  t350 = extract<55:48>(v4639)
  t351 = extract<47:40>(v4639)
  t352 = extract<39:32>(v4639)
  t353 = extract<31:24>(v4638)
  t354 = extract<23:16>(v4638)
  t355 = extract<15:8>(v4638)
  t356 = extract<63:56>(v4668)
  t357 = extract<55:48>(v4668)
  t358 = extract<47:40>(v4668)
  t359 = extract<39:32>(v4668)
  t360 = extract<31:24>(v4668)
  t361 = extract<23:16>(v4668)
  t362 = extract<15:8>(v4668)
  t363 = (extract<31:0>(v5058) & 0x1)
  t364 = extract<63:56>(v5215)
  t365 = extract<55:48>(v5215)
  t366 = extract<47:40>(v5215)
  t367 = extract<39:32>(v5215)
  t368 = extract<31:24>(v5215)
  t369 = extract<23:16>(v5215)
  t370 = extract<15:8>(v5215)
  t371 = extract<63:56>(v5301)
  t372 = extract<55:48>(v5301)
  t373 = extract<47:40>(v5301)
  t374 = extract<39:32>(v5301)
  t375 = extract<31:24>(v5301)
  t376 = extract<23:16>(v5301)
  t377 = extract<15:8>(v5301)
  t378 = extract<63:56>(v5461)
  t379 = extract<55:48>(v5461)
  t380 = extract<47:40>(v5461)
  t381 = extract<39:32>(v5461)
  t382 = extract<31:24>(v5461)
  t383 = extract<23:16>(v5461)
  t384 = extract<15:8>(v5461)
  t385 = extract<63:56>(v5496)
  t386 = extract<55:48>(v5496)
  t387 = extract<47:40>(v5496)
  t388 = extract<39:32>(v5496)
  t389 = extract<31:24>(v5496)
  t390 = extract<23:16>(v5496)
  t391 = extract<15:8>(v5496)
  t392 = extract<63:56>(v5531)
  t393 = extract<55:48>(v5531)
  t394 = extract<47:40>(v5531)
  t395 = extract<39:32>(v5531)
  t396 = extract<31:24>(v5531)
  t397 = extract<23:16>(v5531)
  t398 = extract<15:8>(v5531)
  t399 = extract<63:56>(v5546)
  t400 = extract<55:48>(v5546)
  t401 = extract<47:40>(v5546)
  t402 = extract<39:32>(v5546)
  t403 = extract<31:24>(v5546)
  t404 = extract<23:16>(v5546)
  t405 = extract<15:8>(v5546)
  t406 = extract<63:56>(v5561)
  t407 = extract<55:48>(v5561)
  t408 = extract<47:40>(v5561)
  t409 = extract<39:32>(v5561)
  t410 = extract<31:24>(v5561)
  t411 = extract<23:16>(v5561)
  t412 = extract<15:8>(v5561)
  t413 = extract<63:56>(v5738)
  t414 = extract<55:48>(v5738)
  t415 = extract<47:40>(v5738)
  t416 = extract<39:32>(v5738)
  t417 = extract<31:24>(v5738)
  t418 = extract<23:16>(v5738)
  t419 = extract<15:8>(v5738)
  t420 = extract<63:56>(v5728)
  t421 = extract<55:48>(v5728)
  t422 = extract<47:40>(v5728)
  t423 = extract<39:32>(v5728)
  t424 = extract<31:24>(v5728)
  t425 = extract<23:16>(v5728)
  t426 = extract<15:8>(v5728)
  t427 = extract<63:56>(v5964)
  t428 = extract<55:48>(v5964)
  t429 = extract<47:40>(v5964)
  t430 = extract<39:32>(v5964)
  t431 = extract<31:24>(v5964)
  t432 = extract<23:16>(v5964)
  t433 = extract<15:8>(v5964)
  t434 = extract<63:56>(v6203)
  t435 = extract<55:48>(v6203)
  t436 = extract<47:40>(v6203)
  t437 = extract<39:32>(v6203)
  t438 = extract<31:24>(v6203)
  t439 = extract<23:16>(v6203)
  t440 = extract<15:8>(v6203)
  t441 = extract<63:56>(v6325)
  t442 = extract<55:48>(v6325)
  t443 = extract<47:40>(v6325)
  t444 = extract<39:32>(v6325)
  t445 = extract<31:24>(v6325)
  t446 = extract<23:16>(v6325)
  t447 = extract<15:8>(v6325)
  t448 = extract<63:56>(v6414)
  t449 = extract<55:48>(v6414)
  t450 = extract<47:40>(v6414)
  t451 = extract<39:32>(v6414)
  t452 = extract<31:24>(v6414)
  t453 = extract<23:16>(v6414)
  t454 = extract<15:8>(v6414)
  t455 = extract<63:56>(v6471)
  t456 = extract<55:48>(v6471)
  t457 = extract<47:40>(v6471)
  t458 = extract<39:32>(v6471)
  t459 = extract<31:24>(v6471)
  t460 = extract<23:16>(v6471)
  t461 = extract<15:8>(v6471)
  t462 = extract<63:56>(v6530)
  t463 = extract<55:48>(v6530)
  t464 = extract<47:40>(v6530)
  t465 = extract<39:32>(v6530)
  t466 = extract<31:24>(v6530)
  t467 = extract<23:16>(v6530)
  t468 = extract<15:8>(v6530)
  t469 = extract<63:56>(v6585)
  t470 = extract<55:48>(v6585)
  t471 = extract<47:40>(v6585)
  t472 = extract<39:32>(v6585)
  t473 = extract<31:24>(v6585)
  t474 = extract<23:16>(v6585)
  t475 = extract<15:8>(v6585)
  t476 = extract<63:56>(v6746)
  t477 = extract<55:48>(v6746)
  t478 = extract<47:40>(v6746)
  t479 = extract<39:32>(v6746)
  t480 = extract<31:24>(v6746)
  t481 = extract<23:16>(v6746)
  t482 = extract<15:8>(v6746)
  t483 = extract<63:56>(v6704)
  t484 = extract<55:48>(v6704)
  t485 = extract<47:40>(v6704)
  t486 = extract<39:32>(v6704)
  t487 = extract<31:24>(v6704)
  t488 = extract<23:16>(v6704)
  t489 = extract<15:8>(v6704)
  t490 = extract<63:56>(v6738)
  t491 = extract<55:48>(v6738)
  t492 = extract<47:40>(v6738)
  t493 = extract<39:32>(v6738)
  t494 = extract<31:24>(v6738)
  t495 = extract<23:16>(v6738)
  t496 = extract<15:8>(v6738)
  t497 = (v6732 & v6881)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800e0a89: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18144a8c1: mov rbp, rsp
    rbp = v2770;

    // 0x18144a8cb: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x18144a907: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x18144a929: imul rsi, rax
    rsi = v2868;

    // 0x18144a960: imul rcx, rdi
    rcx = v2926;

    // 0x18144a964: mov r11, rdi
    r11 = v2897;

    // 0x18144a97e: mov r10, rdi
    r10 = v2968;

    // 0x18144a981: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x18144a9a9: imul r8, r10
    r8 = v3001;

    // 0x18144a9ad: mov r15, r10
    r15 = v2970;

    // 0x18144a9cb: mov rcx, r9
    rcx = v2847;

    // 0x18144a9d1: mov r9, rdx
    r9 = v3061;

    // 0x18144a9f1: imul r8, r11
    r8 = v3094;

    // 0x18144aa1c: mov r13, rcx
    r13 = v3152;

    // 0x18144aa29: mov r8, rdi
    r8 = v2972;

    // 0x18144aa2c: xor r8, rdx
    r8 = v3162;

    // 0x18144aa33: mov rcx, r8
    rcx = v3173;

    // 0x18144aa3a: mov r9, r8
    r9 = v3173;

    // 0x18144aa47: mov rbx, r9
    rbx = v3202;

    // 0x18144aa54: mov r10, rdi
    r10 = v2972;

    // 0x18144aa57: xor r10, r9
    r10 = v3211;

    // 0x18144aa5e: mov rcx, r10
    rcx = v3222;

    // 0x18144aa65: mov r8, r10
    r8 = v3222;

    // 0x18144aa84: mov r9, rdi
    r9 = v2972;

    // 0x18144aa87: xor r9, rdx
    r9 = v3266;

    // 0x18144aa8e: mov rcx, r9
    rcx = v3277;

    // 0x18144aa95: mov r10, r9
    r10 = v3277;

    // 0x18144aa9c: shr r10, cl
    r10 = v3292;

    // 0x18144aac0: mov r10, rdi
    r10 = v2972;

    // 0x18144aac3: xor r10, rdx
    r10 = v3333;

    // 0x18144aaca: mov rcx, r10
    rcx = v3344;

    // 0x18144aad1: mov r11, r10
    r11 = v3344;

    // 0x18144aafc: mov rax, r14
    rax = v2792;

    // 0x18144ab09: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x18144ab18: mov rdx, r11
    rdx = v3435;

    // 0x18144ab1e: mov r10, qword ptr [r12 + 0x78]
    r10 = v2048;

    // 0x18144ab23: add r10, rdx
    r10 = t1;

    // 0x18144ab2d: mov r10, qword ptr [r12 + 0x138]
    r10 = v2053;

    // 0x18144ab35: add r10, rdx
    r10 = t2;

    // 0x18144ab61: mov r10, qword ptr [r12 + 0x80]
    r10 = v2049;

    // 0x18144ab69: add r10, r11
    r10 = t3;

    // 0x18144ab73: add rdx, qword ptr [r12 + 0xf0]
    rdx = t4;

    // 0x18144ab82: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x18144ab8a: add rdx, r11
    rdx = t5;

    // 0x18144ab94: imul r13, r15
    r13 = v3160;

    // 0x18144abc2: mov r10, rdi
    r10 = v2972;

    // 0x18144abc5: xor r10, r9
    r10 = v3665;

    // 0x18144abcc: mov rcx, r10
    rcx = v3676;

    // 0x18144abd3: mov r11, r10
    r11 = v3676;

    // 0x18144abfe: mov r15, rcx
    r15 = v3737;

    // 0x18144ac0f: mov r9, rdi
    r9 = v2972;

    // 0x18144ac12: xor r9, r8
    r9 = v3757;

    // 0x18144ac19: mov rcx, r9
    rcx = v3768;

    // 0x18144ac20: mov r10, r9
    r10 = v3768;

    // 0x18144ac27: shr r10, cl
    r10 = v3783;

    // 0x18144ac34: mov rbx, rdi
    rbx = v2972;

    // 0x18144ac37: xor rbx, r11
    rbx = v3797;

    // 0x18144ac3e: mov rcx, rbx
    rcx = v3808;

    // 0x18144ac45: mov r14, rbx
    r14 = v3808;

    // 0x18144ac77: mov r11, rdi
    r11 = v2972;

    // 0x18144ac7a: xor r11, r9
    r11 = v3875;

    // 0x18144ac81: mov rcx, r11
    rcx = v3886;

    // 0x18144ac88: mov rbx, r11
    rbx = v3886;

    // 0x18144acb0: mov rax, qword ptr [rbp - 0x10]
    rax = v2834;

    // 0x18144acc5: sub r11, rdx
    r11 = v3968;

    // 0x18144acc8: imul r11, r9
    r11 = v3970;

    // 0x18144acdc: mov r14, rdi
    r14 = v2972;

    // 0x18144acdf: xor r14, r9
    r14 = v3991;

    // 0x18144ace6: mov rcx, r14
    rcx = v4002;

    // 0x18144aced: mov r15, r14
    r15 = v4002;

    // 0x18144acf7: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18144acff: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x18144ad0b: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x18144ad17: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x18144ad1f: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18144ad3a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18144ad7d: mov rsi, rcx
    rsi = v4165;

    // 0x18144ad8e: xor rdi, rax
    rdi = v4185;

    // 0x18144ad95: mov rcx, rdi
    rcx = v4194;

    // 0x18144ad9c: mov r13, rdi
    r13 = v4194;

    // 0x18144adb0: add r11, rdx
    r11 = v3978;

    // 0x18144adb3: mov rax, r13
    rax = v4234;

    // 0x18144add4: mov rsi, r8
    rsi = v4070;

    // 0x18144add7: xor rsi, rax
    rsi = t6;

    // 0x18144adda: imul rsi, rax
    rsi = t7;

    // 0x18144adde: mov rcx, rsi
    rcx = v4284;

    // 0x18144ade1: shr rcx, 0x3c
    rcx = t8;

    // 0x18144ade5: mov rdi, rsi
    rdi = v4284;

    // 0x18144ade8: shr rdi, 0x20
    rdi = t9;

    // 0x18144adec: shr rdi, cl
    rdi = t10;

    // 0x18144adef: add rdx, r11
    rdx = v4241;

    // 0x18144adf2: xor rdi, rsi
    rdi = t11;

    // 0x18144adf5: imul rdi, rax
    rdi = t12;

    // 0x18144ae03: mov r9, r8
    r9 = v4070;

    // 0x18144ae06: xor r9, rsi
    r9 = t13;

    // 0x18144ae09: imul r9, rsi
    r9 = t14;

    // 0x18144ae0d: mov rcx, r9
    rcx = v4343;

    // 0x18144ae10: shr rcx, 0x3c
    rcx = t15;

    // 0x18144ae14: mov rax, r9
    rax = v4343;

    // 0x18144ae17: shr rax, 0x20
    rax = t16;

    // 0x18144ae1b: shr rax, cl
    rax = t17;

    // 0x18144ae1e: xor rax, r9
    rax = t18;

    // 0x18144ae21: imul rax, rsi
    rax = t19;

    // 0x18144ae25: xor rdi, rax
    rdi = t20;

    // 0x18144ae32: xor rsi, rdi
    rsi = t21;

    // 0x18144ae3f: mov r10, r8
    r10 = v4070;

    // 0x18144ae42: xor r10, r9
    r10 = t22;

    // 0x18144ae45: imul r10, r9
    r10 = t23;

    // 0x18144ae49: mov rcx, r10
    rcx = v4410;

    // 0x18144ae4c: shr rcx, 0x3c
    rcx = t24;

    // 0x18144ae50: mov rdi, r10
    rdi = v4410;

    // 0x18144ae53: shr rdi, 0x20
    rdi = t25;

    // 0x18144ae57: shr rdi, cl
    rdi = t26;

    // 0x18144ae5a: xor rdi, r10
    rdi = t27;

    // 0x18144ae5d: imul rdi, r9
    rdi = t28;

    // 0x18144ae61: xor rdi, rax
    rdi = t29;

    // 0x18144ae6e: mov r10, r8
    r10 = v4070;

    // 0x18144ae71: xor r10, r9
    r10 = t30;

    // 0x18144ae74: imul r10, r9
    r10 = t31;

    // 0x18144ae78: mov rcx, r10
    rcx = v4468;

    // 0x18144ae7b: shr rcx, 0x3c
    rcx = t32;

    // 0x18144ae7f: mov r11, r10
    r11 = v4468;

    // 0x18144ae82: shr r11, 0x20
    r11 = t33;

    // 0x18144ae86: shr r11, cl
    r11 = t34;

    // 0x18144ae93: xor rcx, rdi
    rcx = t35;

    // 0x18144ae96: or rcx, rsi
    rcx = t36;

    // 0x18144ae99: xor r11, r10
    r11 = t37;

    // 0x18144ae9c: imul r11, r9
    r11 = t38;

    // 0x18144aea0: xor r11, rax
    r11 = t39;

    // 0x18144aead: xor rdi, r11
    rdi = t40;

    // 0x18144aeb0: mov r14, qword ptr [rbp - 0x18]
    r14 = v2897;

    // 0x18144aeb7: mov r15, qword ptr [rbp - 0x60]
    r15 = v2792;

    // 0x18144aed3: imul rsi, r9
    rsi = v4555;

    // 0x18144aeda: or rdi, rcx
    rdi = t41;

    // 0x18144aedd: sete r9b
    r9 = t42;

    // 0x18144aee1: mov r11, r9
    r11 = v4594;

    // 0x18144aeee: mov r9, r8
    r9 = v4070;

    // 0x18144aef1: xor r9, rdi
    r9 = t43;

    // 0x18144aef4: imul r9, rdi
    r9 = t44;

    // 0x18144aef8: mov rcx, r9
    rcx = v4609;

    // 0x18144aefb: shr rcx, 0x3c
    rcx = t45;

    // 0x18144aeff: mov r10, r9
    r10 = v4609;

    // 0x18144af02: shr r10, 0x20
    r10 = t46;

    // 0x18144af06: shr r10, cl
    r10 = t47;

    // 0x18144af09: and r11d, r14d
    r11 = t48;

    // 0x18144af10: xor r10, r9
    r10 = t49;

    // 0x18144af13: imul r10, rdi
    r10 = t50;

    // 0x18144af17: xor r10, rax
    r10 = t51;

    // 0x18144af21: mov rax, r10
    rax = v4668;

    // 0x18144af24: sub rax, rdx
    rax = t52;

    // 0x18144af27: sub rax, rsi
    rax = t53;

    // 0x18144af34: mov r11, r8
    r11 = v4070;

    // 0x18144af37: xor r11, r9
    r11 = t54;

    // 0x18144af3a: imul r11, r9
    r11 = t55;

    // 0x18144af3e: mov rcx, r11
    rcx = v4715;

    // 0x18144af41: shr rcx, 0x3c
    rcx = t56;

    // 0x18144af45: mov rdi, r11
    rdi = v4715;

    // 0x18144af48: shr rdi, 0x20
    rdi = t57;

    // 0x18144af4c: shr rdi, cl
    rdi = t58;

    // 0x18144af59: add r10, rax
    r10 = t59;

    // 0x18144af5c: xor rdi, r11
    rdi = t60;

    // 0x18144af5f: imul rdi, r9
    rdi = t61;

    // 0x18144af6d: mov r9, r8
    r9 = v4070;

    // 0x18144af70: xor r9, rax
    r9 = t62;

    // 0x18144af73: imul r9, rax
    r9 = t63;

    // 0x18144af77: mov rcx, r9
    rcx = v4776;

    // 0x18144af7a: shr rcx, 0x3c
    rcx = t64;

    // 0x18144af7e: mov r11, r9
    r11 = v4776;

    // 0x18144af81: shr r11, 0x20
    r11 = t65;

    // 0x18144af85: shr r11, cl
    r11 = t66;

    // 0x18144af88: xor r11, r9
    r11 = t67;

    // 0x18144af8b: imul r11, rax
    r11 = t68;

    // 0x18144af8f: xor rdi, r11
    rdi = t69;

    // 0x18144af9c: xor rax, rdi
    rax = t70;

    // 0x18144afa9: mov rbx, r8
    rbx = v4070;

    // 0x18144afac: xor rbx, r9
    rbx = t71;

    // 0x18144afaf: imul rbx, r9
    rbx = t72;

    // 0x18144afb3: mov rcx, rbx
    rcx = v4843;

    // 0x18144afb6: shr rcx, 0x3c
    rcx = t73;

    // 0x18144afba: mov rdi, rbx
    rdi = v4843;

    // 0x18144afbd: shr rdi, 0x20
    rdi = t74;

    // 0x18144afc1: shr rdi, cl
    rdi = t75;

    // 0x18144afc4: xor rdi, rbx
    rdi = t76;

    // 0x18144afc7: imul rdi, r9
    rdi = t77;

    // 0x18144afcb: xor rdi, r11
    rdi = t78;

    // 0x18144afd8: mov rbx, r8
    rbx = v4070;

    // 0x18144afdb: xor rbx, r9
    rbx = t79;

    // 0x18144afde: imul rbx, r9
    rbx = t80;

    // 0x18144afe2: mov rcx, rbx
    rcx = v4901;

    // 0x18144afe5: shr rcx, 0x3c
    rcx = t81;

    // 0x18144afe9: mov r14, rbx
    r14 = v4901;

    // 0x18144afec: shr r14, 0x20
    r14 = t82;

    // 0x18144aff0: shr r14, cl
    r14 = t83;

    // 0x18144affd: xor rcx, rdi
    rcx = t84;

    // 0x18144b000: or rcx, rax
    rcx = t85;

    // 0x18144b003: xor r14, rbx
    r14 = t86;

    // 0x18144b006: imul r14, r9
    r14 = t87;

    // 0x18144b00a: xor r14, r11
    r14 = t88;

    // 0x18144b017: xor rax, r14
    rax = t89;

    // 0x18144b01a: imul r10, qword ptr [rbp - 0x18]
    r10 = t90;

    // 0x18144b01f: mov r9, qword ptr [rbp - 0x38]
    r9 = v2970;

    // 0x18144b029: lea rbx, [rsi + r10]
    rbx = t91;

    // 0x18144b02d: add rbx, rdx
    rbx = t92;

    // 0x18144b03a: sub r14, rbx
    r14 = t93;

    // 0x18144b045: imul r14, rdi
    r14 = v5000;

    // 0x18144b04b: or rax, rcx
    rax = t94;

    // 0x18144b04e: mov rax, qword ptr [rbp - 0x20]
    rax = v3106;

    // 0x18144b052: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3606;

    // 0x18144b05d: sete dil
    rdi = t95;

    // 0x18144b061: mov r15, rdi
    r15 = v5056;

    // 0x18144b072: mov r12, r8
    r12 = v4070;

    // 0x18144b075: xor r12, rdi
    r12 = t96;

    // 0x18144b078: imul r12, rdi
    r12 = t97;

    // 0x18144b07c: mov rcx, r12
    rcx = v5082;

    // 0x18144b07f: shr rcx, 0x3c
    rcx = t98;

    // 0x18144b083: mov rax, r12
    rax = v5082;

    // 0x18144b086: shr rax, 0x20
    rax = t99;

    // 0x18144b08a: shr rax, cl
    rax = t100;

    // 0x18144b08d: and r15d, r9d
    r15 = t101;

    // 0x18144b090: xor rax, r12
    rax = t102;

    // 0x18144b093: imul rax, rdi
    rax = t103;

    // 0x18144b097: xor rax, r11
    rax = t104;

    // 0x18144b09a: mov rcx, rax
    rcx = v5130;

    // 0x18144b09d: sub rcx, rdx
    rcx = t105;

    // 0x18144b0a0: sub rcx, rsi
    rcx = t106;

    // 0x18144b0a3: sub rcx, r10
    rcx = t107;

    // 0x18144b0a6: sub rcx, r14
    rcx = t108;

    // 0x18144b0b3: add rdx, rcx
    rdx = t109;

    // 0x18144b0b6: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4031;

    // 0x18144b0ba: add rbx, rsi
    rbx = t110;

    // 0x18144b0bd: add rbx, r14
    rbx = t111;

    // 0x18144b0ca: add rcx, rbx
    rcx = t112;

    // 0x18144b0cd: imul rdx, r15
    rdx = t113;

    // 0x18144b0d1: mov r11, r15
    r11 = v5112;

    // 0x18144b0d4: add rcx, rdx
    rcx = t114;

    // 0x18144b0db: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3621;

    // 0x18144b0ef: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4165;

    // 0x18144b0fb: add rcx, rdx
    rcx = v5234;

    // 0x18144b10f: sub rax, rcx
    rax = t115;

    // 0x18144b112: mov r15, qword ptr [rbp - 0x18]
    r15 = v4639;

    // 0x18144b116: imul rsi, r15
    rsi = t116;

    // 0x18144b121: sub rax, rsi
    rax = t117;

    // 0x18144b12e: add rcx, rax
    rcx = t118;

    // 0x18144b131: mov rsi, rcx
    rsi = v5326;

    // 0x18144b13e: mov r12, qword ptr [rbp - 0x68]
    r12 = v3737;

    // 0x18144b142: mov r14, r12
    r14 = v5338;

    // 0x18144b161: add rcx, rax
    rcx = v5352;

    // 0x18144b164: imul rcx, qword ptr [rbp - 0x28]
    rcx = v5354;

    // 0x18144b181: sub rax, r9
    rax = v5377;

    // 0x18144b191: mov r9, qword ptr [rbp - 0x50]
    r9 = v4563;

    // 0x18144b195: imul rcx, r9
    rcx = v5418;

    // 0x18144b1b0: imul rcx, r15
    rcx = t119;

    // 0x18144b1bb: sub rax, rcx
    rax = t120;

    // 0x18144b1c8: add rdx, rax
    rdx = t121;

    // 0x18144b1cb: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5008;

    // 0x18144b1cf: imul rdx, rcx
    rdx = v5486;

    // 0x18144b1da: sub rax, rdx
    rax = t122;

    // 0x18144b1e7: add rdx, rax
    rdx = t123;

    // 0x18144b1ea: mov r13, r11
    r13 = v5213;

    // 0x18144b1ed: imul rsi, r11
    rsi = t124;

    // 0x18144b1f8: imul rdx, r11
    rdx = t125;

    // 0x18144b203: or r13, rcx
    r13 = t126;

    // 0x18144b214: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2792;

    // 0x18144b22d: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4085;

    // 0x18144b231: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4057;

    // 0x18144b238: sub r11, rdx
    r11 = t127;

    // 0x18144b245: mov rdi, r10
    rdi = v5629;

    // 0x18144b24c: sub r8, rdx
    r8 = t128;

    // 0x18144b24f: sub r8, rdi
    r8 = v5642;

    // 0x18144b252: sub r11, rdi
    r11 = v5612;

    // 0x18144b255: add rdi, rdx
    rdi = v5608;

    // 0x18144b258: mov rbx, r8
    rbx = v5650;

    // 0x18144b25b: imul rbx, r9
    rbx = v5674;

    // 0x18144b25f: add rdi, rbx
    rdi = t129;

    // 0x18144b262: sub r11, rbx
    r11 = t130;

    // 0x18144b265: sub r8, rbx
    r8 = t131;

    // 0x18144b268: imul r11, r15
    r11 = t132;

    // 0x18144b26c: add rdi, r11
    rdi = t133;

    // 0x18144b26f: sub r8, r11
    r8 = t134;

    // 0x18144b272: imul r8, r13
    r8 = t135;

    // 0x18144b276: add r8, rdi
    r8 = t136;

    // 0x18144b279: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2673;

    // 0x18144b27d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5215;

    // 0x18144b288: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3404;

    // 0x18144b2a9: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3455;

    // 0x18144b2b0: add rcx, r11
    rcx = t137;

    // 0x18144b2b7: mov rdi, r9
    rdi = v5774;

    // 0x18144b2ba: sub rdi, r12
    rdi = v5798;

    // 0x18144b2bd: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3950;

    // 0x18144b2c1: imul rdi, rdx
    rdi = v5800;

    // 0x18144b2c5: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3476;

    // 0x18144b2cc: sub rdx, r12
    rdx = v5814;

    // 0x18144b2cf: lea rax, [r12 + rdi]
    rax = v5810;

    // 0x18144b2d3: sub rdx, rdi
    rdx = t138;

    // 0x18144b2e7: sub rcx, rax
    rcx = t139;

    // 0x18144b2ea: mov rbx, rcx
    rbx = v5852;

    // 0x18144b2f2: sub rdx, rbx
    rdx = v5826;

    // 0x18144b2f5: sub rcx, rbx
    rcx = v5852;

    // 0x18144b2fb: add rax, rbx
    rax = v5882;

    // 0x18144b2fe: add rdx, r11
    rdx = t140;

    // 0x18144b301: mov rbx, rdx
    rbx = v5898;

    // 0x18144b304: mov r8, qword ptr [rbp - 0x50]
    r8 = v4563;

    // 0x18144b308: imul rbx, r8
    rbx = v5906;

    // 0x18144b30c: sub rcx, rbx
    rcx = t141;

    // 0x18144b30f: sub rdx, rbx
    rdx = t142;

    // 0x18144b312: add rax, rbx
    rax = t143;

    // 0x18144b315: imul rcx, r15
    rcx = t144;

    // 0x18144b319: sub rdx, rcx
    rdx = t145;

    // 0x18144b31c: add rax, rcx
    rax = t146;

    // 0x18144b31f: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5561;

    // 0x18144b323: imul rdx, rbx
    rdx = t147;

    // 0x18144b327: add rax, rdx
    rax = t148;

    // 0x18144b32a: mov r11, qword ptr [rbp - 0x48]
    r11 = v2673;

    // 0x18144b332: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3497;

    // 0x18144b349: mov r15, qword ptr [rbp - 0x40]
    r15 = v5043;

    // 0x18144b34d: add r15, qword ptr [rbp - 0x108]
    r15 = v3526;

    // 0x18144b354: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3737;

    // 0x18144b362: mov rax, qword ptr [rbp - 0x118]
    rax = v3547;

    // 0x18144b369: add rax, rdx
    rax = t149;

    // 0x18144b370: mov rdx, rcx
    rdx = v5997;

    // 0x18144b373: sub rdx, rsi
    rdx = v6033;

    // 0x18144b376: imul rdx, qword ptr [rbp - 0x28]
    rdx = v6035;

    // 0x18144b37b: sub r15, rsi
    r15 = v6007;

    // 0x18144b37e: add rsi, rdx
    rsi = v6043;

    // 0x18144b395: sub rax, rsi
    rax = t150;

    // 0x18144b398: mov rdi, rax
    rdi = v6089;

    // 0x18144b3a0: sub r15, rdi
    r15 = v6063;

    // 0x18144b3a3: sub rax, rdi
    rax = v6089;

    // 0x18144b3a9: add rsi, rdi
    rsi = v6119;

    // 0x18144b3b9: mov rdi, r15
    rdi = v6137;

    // 0x18144b3bc: imul rdi, r8
    rdi = v6145;

    // 0x18144b3c0: sub rax, rdi
    rax = t151;

    // 0x18144b3c9: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4639;

    // 0x18144b3cd: imul rax, rdi
    rax = t152;

    // 0x18144b3d1: sub r15, rax
    r15 = t153;

    // 0x18144b3d4: add rsi, rax
    rsi = v6177;

    // 0x18144b3d7: imul r15, rbx
    r15 = t154;

    // 0x18144b3db: mov r8, rbx
    r8 = v5958;

    // 0x18144b3de: add rsi, r15
    rsi = t155;

    // 0x18144b3e8: mov r11, qword ptr [rbp - 0x28]
    r11 = v3950;

    // 0x18144b3ec: imul rcx, r11
    rcx = v5997;

    // 0x18144b3f0: mov rax, qword ptr [rbp - 0x120]
    rax = v3587;

    // 0x18144b3f7: sub rax, rcx
    rax = t156;

    // 0x18144b404: add rax, rsi
    rax = t157;

    // 0x18144b407: mov rsi, rax
    rsi = v6240;

    // 0x18144b40a: mov rax, qword ptr [rbp - 0xe8]
    rax = v4044;

    // 0x18144b411: mov r12, qword ptr [rbp - 0xd8]
    r12 = v4072;

    // 0x18144b418: sub r12, rax
    r12 = t158;

    // 0x18144b41f: add rax, r10
    rax = v6250;

    // 0x18144b422: mov r15, qword ptr [rbp - 0xe0]
    r15 = v4098;

    // 0x18144b429: sub r15, rax
    r15 = t159;

    // 0x18144b42c: mov rbx, rax
    rbx = v6266;

    // 0x18144b42f: mov rax, qword ptr [rbp - 0x50]
    rax = v4563;

    // 0x18144b433: imul r15, rax
    r15 = v6276;

    // 0x18144b437: or rax, rdi
    rax = t160;

    // 0x18144b43a: or rax, r8
    rax = t161;

    // 0x18144b43d: or rax, qword ptr [rbp - 0x10]
    rax = v6299;

    // 0x18144b444: imul rsi, rax
    rsi = t162;

    // 0x18144b448: add rcx, rsi
    rcx = t163;

    // 0x18144b44b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2673;

    // 0x18144b456: add r10, r15
    r10 = v6288;

    // 0x18144b459: mov rcx, r12
    rcx = v6254;

    // 0x18144b45c: sub rcx, r10
    rcx = t164;

    // 0x18144b45f: imul rcx, rdi
    rcx = t165;

    // 0x18144b463: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4085;

    // 0x18144b467: sub rdx, rbx
    rdx = t166;

    // 0x18144b46a: sub rdx, r15
    rdx = t167;

    // 0x18144b46d: sub rdx, rcx
    rdx = t168;

    // 0x18144b470: imul rdx, r8
    rdx = t169;

    // 0x18144b474: add r15, rbx
    r15 = t170;

    // 0x18144b477: add r15, rcx
    r15 = t171;

    // 0x18144b47a: add r15, rdx
    r15 = t172;

    // 0x18144b484: mov r12, rsi
    r12 = v6333;

    // 0x18144b487: imul r9, r11
    r9 = v5774;

    // 0x18144b48b: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3566;

    // 0x18144b492: sub rcx, r9
    rcx = t173;

    // 0x18144b49f: add rcx, rdx
    rcx = t174;

    // 0x18144b4a2: imul rcx, rax
    rcx = t175;

    // 0x18144b4a9: add r9, rcx
    r9 = t176;

    // 0x18144b4b3: mov rax, qword ptr [rbp - 0x78]
    rax = v3621;

    // 0x18144b4b7: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4031;

    // 0x18144b4be: add rax, qword ptr [rbp - 0x38]
    rax = v6494;

    // 0x18144b4c2: add rax, qword ptr [rbp - 0xc0]
    rax = t177;

    // 0x18144b4c9: mov rcx, rax
    rcx = v6510;

    // 0x18144b4d6: add rax, rcx
    rax = t178;

    // 0x18144b4d9: add rax, qword ptr [rbp - 0x88]
    rax = t179;

    // 0x18144b516: add rax, qword ptr [rbp - 0xc8]
    rax = t180;

    // 0x18144b524: add r14, qword ptr [rbp - 0x130]
    r14 = v2847;

    // 0x18144b532: add r14, qword ptr [rbp - 0xb0]
    r14 = v6612;

    // 0x18144b540: add r14, qword ptr [rbp - 0xa0]
    r14 = t181;

    // 0x18144b547: add r14, qword ptr [rbp - 0x98]
    r14 = t182;

    // 0x18144b54e: add r14, qword ptr [rbp - 0x90]
    r14 = t183;

    // 0x18144b55f: add rax, r14
    rax = t184;

    // 0x18144b562: add rax, qword ptr [rbp - 0x20]
    rax = t185;

    // 0x18144b56d: pop rbp
    rbp = v2057;

    // 0x1803eda31: mov rsp, r12
    rsp = v6433;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5728;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5964;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6203;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6325;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6414;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6471;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6720;

    // 0x18014a178: mov rax, rcx
    rax = v6718;

    // 0x18014a185: mov rsi, rcx
    rsi = v6718;

    // 0x18014a188: imul rsi, r11
    rsi = t186;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6826;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t187;

    // 0x18014a193: mov rcx, rsi
    rcx = v6826;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t188;

    // 0x18014a19a: shr rdx, cl
    rdx = t189;

    // 0x18014a19d: xor rdx, rsi
    rdx = t190;

    // 0x18014a1a0: imul rdx, r11
    rdx = t191;

    // 0x18014a1a4: xor rdx, rax
    rdx = t192;

    // 0x18014a1b1: imul rax, rdx
    rax = t193;

    // 0x18014a1bf: xor rcx, rax
    rcx = t194;

    // 0x18014a1d1: imul rdx, rax
    rdx = t195;

    // 0x18014a1df: xor rsi, rdx
    rsi = t196;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6881;

    // 0x18014a1ea: mov rax, r11
    rax = v6911;

    // 0x18014a1ed: mul r10
    rax = t197;
    rdx = t198;

    // 0x18014a1f0: div r8
    rax = t199;
    rdx = t200;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t201;
    *(uint8_t*)0x7fff001fee4e = t202;
    *(uint8_t*)0x7fff001fee4d = t203;
    *(uint8_t*)0x7fff001fee4c = t204;
    *(uint8_t*)0x7fff001fee4b = t205;
    *(uint8_t*)0x7fff001fee4a = t206;
    *(uint8_t*)0x7fff001fee49 = t207;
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
    *(uint8_t*)0x7fff001fee7f = t208;
    *(uint8_t*)0x7fff001fee7e = t209;
    *(uint8_t*)0x7fff001fee7d = t210;
    *(uint8_t*)0x7fff001fee7c = t211;
    *(uint8_t*)0x7fff001fee7b = t212;
    *(uint8_t*)0x7fff001fee7a = t213;
    *(uint8_t*)0x7fff001fee79 = t214;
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
    *(uint8_t*)0x7fff001fee27 = t215;
    *(uint8_t*)0x7fff001fee26 = t216;
    *(uint8_t*)0x7fff001fee25 = t217;
    *(uint8_t*)0x7fff001fee24 = t218;
    *(uint8_t*)0x7fff001fee23 = t219;
    *(uint8_t*)0x7fff001fee22 = t220;
    *(uint8_t*)0x7fff001fee21 = t221;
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
    *(uint8_t*)0x7fff001feebf = t222;
    *(uint8_t*)0x7fff001feebe = t223;
    *(uint8_t*)0x7fff001feebd = t224;
    *(uint8_t*)0x7fff001feebc = t225;
    *(uint8_t*)0x7fff001feebb = t226;
    *(uint8_t*)0x7fff001feeba = t227;
    *(uint8_t*)0x7fff001feeb9 = t228;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t229;
    *(uint8_t*)0x7fff001feec6 = t230;
    *(uint8_t*)0x7fff001feec5 = t231;
    *(uint8_t*)0x7fff001feec4 = t232;
    *(uint8_t*)0x7fff001feec3 = t233;
    *(uint8_t*)0x7fff001feec2 = t234;
    *(uint8_t*)0x7fff001feec1 = t235;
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
    *(uint8_t*)0x7fff001feee7 = t236;
    *(uint8_t*)0x7fff001feee6 = t237;
    *(uint8_t*)0x7fff001feee5 = t238;
    *(uint8_t*)0x7fff001feee4 = t239;
    *(uint8_t*)0x7fff001feee3 = t240;
    *(uint8_t*)0x7fff001feee2 = t241;
    *(uint8_t*)0x7fff001feee1 = t242;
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
    *(uint8_t*)0x7fff001feeff = t243;
    *(uint8_t*)0x7fff001feefe = t244;
    *(uint8_t*)0x7fff001feefd = t245;
    *(uint8_t*)0x7fff001feefc = t246;
    *(uint8_t*)0x7fff001feefb = t247;
    *(uint8_t*)0x7fff001feefa = t248;
    *(uint8_t*)0x7fff001feef9 = t249;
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
    *(uint8_t*)0x7fff001fef0f = t250;
    *(uint8_t*)0x7fff001fef0e = t251;
    *(uint8_t*)0x7fff001fef0d = t252;
    *(uint8_t*)0x7fff001fef0c = t253;
    *(uint8_t*)0x7fff001fef0b = t254;
    *(uint8_t*)0x7fff001fef0a = t255;
    *(uint8_t*)0x7fff001fef09 = t256;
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
    *(uint8_t*)0x7fff001fef37 = t257;
    *(uint8_t*)0x7fff001fef36 = t258;
    *(uint8_t*)0x7fff001fef35 = t259;
    *(uint8_t*)0x7fff001fef34 = t260;
    *(uint8_t*)0x7fff001fef33 = t261;
    *(uint8_t*)0x7fff001fef32 = t262;
    *(uint8_t*)0x7fff001fef31 = t263;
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
    *(uint8_t*)0x7fff001fef67 = t264;
    *(uint8_t*)0x7fff001fef66 = t265;
    *(uint8_t*)0x7fff001fef65 = t266;
    *(uint8_t*)0x7fff001fef64 = t267;
    *(uint8_t*)0x7fff001fef63 = t268;
    *(uint8_t*)0x7fff001fef62 = t269;
    *(uint8_t*)0x7fff001fef61 = t270;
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
    *(uint8_t*)0x7fff001fef7f = t271;
    *(uint8_t*)0x7fff001fef7e = t272;
    *(uint8_t*)0x7fff001fef7d = t273;
    *(uint8_t*)0x7fff001fef7c = t274;
    *(uint8_t*)0x7fff001fef7b = t275;
    *(uint8_t*)0x7fff001fef7a = t276;
    *(uint8_t*)0x7fff001fef79 = t277;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t278;
    *(uint8_t*)0x7fff001fefbe = t279;
    *(uint8_t*)0x7fff001fefbd = t280;
    *(uint8_t*)0x7fff001fefbc = t281;
    *(uint8_t*)0x7fff001fefbb = t282;
    *(uint8_t*)0x7fff001fefba = t283;
    *(uint8_t*)0x7fff001fefb9 = t284;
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

    // 0x1803b6b33: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800e0a9a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800e0aab: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18144a8c0: push rbp
    *(uint8_t*)0x7fff001fee37 = t278;
    *(uint8_t*)0x7fff001fee36 = t279;
    *(uint8_t*)0x7fff001fee35 = t280;
    *(uint8_t*)0x7fff001fee34 = t281;
    *(uint8_t*)0x7fff001fee33 = t282;
    *(uint8_t*)0x7fff001fee32 = t283;
    *(uint8_t*)0x7fff001fee31 = t284;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18144a8ea: cmp r14, rax
    *(bytes<0>*)<sym> = 0x76cb36d58339899d;

    // 0x18144a8ed: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18144a8fd: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x76cb36d58339899e;

    // 0x18144a903: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2834;

    // 0x18144a939: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x4dd202779a6c83aa;

    // 0x18144a967: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2897;

    // 0x18144a977: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x2810dd9c33fbfbf0;

    // 0x18144a9b0: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2970;

    // 0x18144a9b4: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v2847;

    // 0x18144a9f8: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3106;

    // 0x18144ab02: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0xdf;
    *(uint8_t*)0x7fff001fed46 = 0x23;
    *(uint8_t*)0x7fff001fed45 = 0xe2;
    *(uint8_t*)0x7fff001fed44 = 0xb5;
    *(uint8_t*)0x7fff001fed43 = 0x4f;
    *(uint8_t*)0x7fff001fed42 = 0x2e;
    *(uint8_t*)0x7fff001fed41 = 0xcb;
    *(uint64_t*)0x7fff001fed40 = v3404;

    // 0x18144ab11: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v3422;

    // 0x18144ab26: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t285;
    *(uint8_t*)0x7fff001fed3e = t286;
    *(uint8_t*)0x7fff001fed3d = t287;
    *(uint8_t*)0x7fff001fed3c = t288;
    *(uint8_t*)0x7fff001fed3b = t289;
    *(uint8_t*)0x7fff001fed3a = t290;
    *(uint8_t*)0x7fff001fed39 = t291;
    *(uint64_t*)0x7fff001fed38 = v3455;

    // 0x18144ab38: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t292;
    *(uint8_t*)0x7fff001fed36 = t293;
    *(uint8_t*)0x7fff001fed35 = t294;
    *(uint8_t*)0x7fff001fed34 = t295;
    *(uint8_t*)0x7fff001fed33 = t296;
    *(uint8_t*)0x7fff001fed32 = t297;
    *(uint8_t*)0x7fff001fed31 = t298;
    *(uint64_t*)0x7fff001fed30 = v3476;

    // 0x18144ab4c: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x43;
    *(uint8_t*)0x7fff001fed26 = 0x50;
    *(uint8_t*)0x7fff001fed25 = 0x18;
    *(uint8_t*)0x7fff001fed24 = 0x4f;
    *(uint8_t*)0x7fff001fed23 = 0x98;
    *(uint8_t*)0x7fff001fed22 = 0xb5;
    *(uint8_t*)0x7fff001fed21 = 0xf2;
    *(uint64_t*)0x7fff001fed20 = v3497;

    // 0x18144ab53: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0xf3;
    *(uint8_t*)0x7fff001fedd6 = 0xf5;
    *(uint8_t*)0x7fff001fedd5 = 0x3a;
    *(uint8_t*)0x7fff001fedd4 = 0x2c;
    *(uint8_t*)0x7fff001fedd3 = 0xbd;
    *(uint8_t*)0x7fff001fedd2 = 0x98;
    *(uint8_t*)0x7fff001fedd1 = 0x4e;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x18144ab5a: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0xbc;
    *(uint8_t*)0x7fff001fed2e = 0xaf;
    *(uint8_t*)0x7fff001fed2d = 0x67;
    *(uint8_t*)0x7fff001fed2c = 0xb1;
    *(uint8_t*)0x7fff001fed2b = 0x67;
    *(uint8_t*)0x7fff001fed2a = 0x2a;
    *(uint8_t*)0x7fff001fed29 = 0x1d;
    *(uint64_t*)0x7fff001fed28 = v3526;

    // 0x18144ab6c: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t299;
    *(uint8_t*)0x7fff001fed1e = t300;
    *(uint8_t*)0x7fff001fed1d = t301;
    *(uint8_t*)0x7fff001fed1c = t302;
    *(uint8_t*)0x7fff001fed1b = t303;
    *(uint8_t*)0x7fff001fed1a = t304;
    *(uint8_t*)0x7fff001fed19 = t305;
    *(uint64_t*)0x7fff001fed18 = v3547;

    // 0x18144ab7b: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t306;
    *(uint8_t*)0x7fff001fed0e = t307;
    *(uint8_t*)0x7fff001fed0d = t308;
    *(uint8_t*)0x7fff001fed0c = t309;
    *(uint8_t*)0x7fff001fed0b = t310;
    *(uint8_t*)0x7fff001fed0a = t311;
    *(uint8_t*)0x7fff001fed09 = t312;
    *(uint64_t*)0x7fff001fed08 = v3566;

    // 0x18144ab8d: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t313;
    *(uint8_t*)0x7fff001fed16 = t314;
    *(uint8_t*)0x7fff001fed15 = t315;
    *(uint8_t*)0x7fff001fed14 = t316;
    *(uint8_t*)0x7fff001fed13 = t317;
    *(uint8_t*)0x7fff001fed12 = t318;
    *(uint8_t*)0x7fff001fed11 = t319;
    *(uint64_t*)0x7fff001fed10 = v3587;

    // 0x18144ab98: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3606;

    // 0x18144ab9f: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0xcf;
    *(uint8_t*)0x7fff001fedbe = 0x5;
    *(uint8_t*)0x7fff001fedbd = 0x69;
    *(uint8_t*)0x7fff001fedbc = 0x52;
    *(uint8_t*)0x7fff001fedbb = 0xde;
    *(uint8_t*)0x7fff001fedba = 0x66;
    *(uint8_t*)0x7fff001fedb9 = 0x9;
    *(uint64_t*)0x7fff001fedb8 = v3621;

    // 0x18144abf1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x91f2b8930f61b70a;

    // 0x18144ac01: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3737;

    // 0x18144acb7: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3950;

    // 0x18144acfb: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x66;
    *(uint8_t*)0x7fff001fedde = 0x6b;
    *(uint8_t*)0x7fff001feddd = 0x9c;
    *(uint8_t*)0x7fff001feddc = 0x77;
    *(uint8_t*)0x7fff001feddb = 0x95;
    *(uint8_t*)0x7fff001fedda = 0x55;
    *(uint8_t*)0x7fff001fedd9 = 0x93;
    *(uint64_t*)0x7fff001fedd8 = v4031;

    // 0x18144ad04: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t320;
    *(uint8_t*)0x7fff001fed4e = t321;
    *(uint8_t*)0x7fff001fed4d = t322;
    *(uint8_t*)0x7fff001fed4c = t323;
    *(uint8_t*)0x7fff001fed4b = t324;
    *(uint8_t*)0x7fff001fed4a = t325;
    *(uint8_t*)0x7fff001fed49 = t326;
    *(uint64_t*)0x7fff001fed48 = v4044;

    // 0x18144ad10: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t327;
    *(uint8_t*)0x7fff001fed66 = t328;
    *(uint8_t*)0x7fff001fed65 = t329;
    *(uint8_t*)0x7fff001fed64 = t330;
    *(uint8_t*)0x7fff001fed63 = t331;
    *(uint8_t*)0x7fff001fed62 = t332;
    *(uint8_t*)0x7fff001fed61 = t333;
    *(uint64_t*)0x7fff001fed60 = v4057;

    // 0x18144ad27: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t334;
    *(uint8_t*)0x7fff001fed5e = t335;
    *(uint8_t*)0x7fff001fed5d = t336;
    *(uint8_t*)0x7fff001fed5c = t337;
    *(uint8_t*)0x7fff001fed5b = t338;
    *(uint8_t*)0x7fff001fed5a = t339;
    *(uint8_t*)0x7fff001fed59 = t340;
    *(uint64_t*)0x7fff001fed58 = v4072;

    // 0x18144ad36: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v4085;

    // 0x18144ad42: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t341;
    *(uint8_t*)0x7fff001fed56 = t342;
    *(uint8_t*)0x7fff001fed55 = t343;
    *(uint8_t*)0x7fff001fed54 = t344;
    *(uint8_t*)0x7fff001fed53 = t345;
    *(uint8_t*)0x7fff001fed52 = t346;
    *(uint8_t*)0x7fff001fed51 = t347;
    *(uint64_t*)0x7fff001fed50 = v4098;

    // 0x18144ad53: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x180320bcf = 0x0;
    *(uint8_t*)0x180320bce = 0x0;
    *(uint8_t*)0x180320bcd = 0x0;
    *(uint8_t*)0x180320bcc = 0x0;
    *(uint8_t*)0x180320bcb = 0x0;
    *(uint8_t*)0x180320bca = 0x0;
    *(uint8_t*)0x180320bc9 = 0x0;
    *(uint64_t*)0x180320bc8 = v2972;

    // 0x18144ad6d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x783d1557790fc589;

    // 0x18144ad80: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4165;

    // 0x18144aecf: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4563;

    // 0x18144af09: and r11d, r14d
    *(bytes<0>*)<sym> = t348;

    // 0x18144af0c: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t349;
    *(uint8_t*)0x7fff001fee1e = t350;
    *(uint8_t*)0x7fff001fee1d = t351;
    *(uint8_t*)0x7fff001fee1c = t352;
    *(uint8_t*)0x7fff001fee1b = t353;
    *(uint8_t*)0x7fff001fee1a = t354;
    *(uint8_t*)0x7fff001fee19 = t355;
    *(uint64_t*)0x7fff001fee18 = v4639;

    // 0x18144af1a: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t356;
    *(uint8_t*)0x7fff001fed6e = t357;
    *(uint8_t*)0x7fff001fed6d = t358;
    *(uint8_t*)0x7fff001fed6c = t359;
    *(uint8_t*)0x7fff001fed6b = t360;
    *(uint8_t*)0x7fff001fed6a = t361;
    *(uint8_t*)0x7fff001fed69 = t362;
    *(uint64_t*)0x7fff001fed68 = v4668;

    // 0x18144b041: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v5008;

    // 0x18144b059: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5043;

    // 0x18144b06e: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x18144b08d: and r15d, r9d
    *(bytes<0>*)<sym> = t363;

    // 0x18144b0d7: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t364;
    *(uint8_t*)0x7fff001fee16 = t365;
    *(uint8_t*)0x7fff001fee15 = t366;
    *(uint8_t*)0x7fff001fee14 = t367;
    *(uint8_t*)0x7fff001fee13 = t368;
    *(uint8_t*)0x7fff001fee12 = t369;
    *(uint8_t*)0x7fff001fee11 = t370;
    *(uint64_t*)0x7fff001fee10 = v5215;

    // 0x18144b0f7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5256;

    // 0x18144b11a: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t371;
    *(uint8_t*)0x7fff001fed76 = t372;
    *(uint8_t*)0x7fff001fed75 = t373;
    *(uint8_t*)0x7fff001fed74 = t374;
    *(uint8_t*)0x7fff001fed73 = t375;
    *(uint8_t*)0x7fff001fed72 = t376;
    *(uint8_t*)0x7fff001fed71 = t377;
    *(uint64_t*)0x7fff001fed70 = v5301;

    // 0x18144b169: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xd7;
    *(uint8_t*)0x7fff001fed7e = 0x78;
    *(uint8_t*)0x7fff001fed7d = 0xba;
    *(uint8_t*)0x7fff001fed7c = 0x50;
    *(uint8_t*)0x7fff001fed7b = 0xe7;
    *(uint8_t*)0x7fff001fed7a = 0x9a;
    *(uint8_t*)0x7fff001fed79 = 0x74;
    *(uint64_t*)0x7fff001fed78 = v5362;

    // 0x18144b17a: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5393;

    // 0x18144b199: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xef;
    *(uint8_t*)0x7fff001fed8e = 0xf3;
    *(uint8_t*)0x7fff001fed8d = 0xa5;
    *(uint8_t*)0x7fff001fed8c = 0x18;
    *(uint8_t*)0x7fff001fed8b = 0x76;
    *(uint8_t*)0x7fff001fed8a = 0x2e;
    *(uint8_t*)0x7fff001fed89 = 0xf6;
    *(uint64_t*)0x7fff001fed88 = v5428;

    // 0x18144b1b4: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t378;
    *(uint8_t*)0x7fff001fed96 = t379;
    *(uint8_t*)0x7fff001fed95 = t380;
    *(uint8_t*)0x7fff001fed94 = t381;
    *(uint8_t*)0x7fff001fed93 = t382;
    *(uint8_t*)0x7fff001fed92 = t383;
    *(uint8_t*)0x7fff001fed91 = t384;
    *(uint64_t*)0x7fff001fed90 = v5461;

    // 0x18144b1d3: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t385;
    *(uint8_t*)0x7fff001fed9e = t386;
    *(uint8_t*)0x7fff001fed9d = t387;
    *(uint8_t*)0x7fff001fed9c = t388;
    *(uint8_t*)0x7fff001fed9b = t389;
    *(uint8_t*)0x7fff001fed9a = t390;
    *(uint8_t*)0x7fff001fed99 = t391;
    *(uint64_t*)0x7fff001fed98 = v5496;

    // 0x18144b1f1: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t392;
    *(uint8_t*)0x7fff001fedae = t393;
    *(uint8_t*)0x7fff001fedad = t394;
    *(uint8_t*)0x7fff001fedac = t395;
    *(uint8_t*)0x7fff001fedab = t396;
    *(uint8_t*)0x7fff001fedaa = t397;
    *(uint8_t*)0x7fff001feda9 = t398;
    *(uint64_t*)0x7fff001feda8 = v5531;

    // 0x18144b1fc: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t399;
    *(uint8_t*)0x7fff001feda6 = t400;
    *(uint8_t*)0x7fff001feda5 = t401;
    *(uint8_t*)0x7fff001feda4 = t402;
    *(uint8_t*)0x7fff001feda3 = t403;
    *(uint8_t*)0x7fff001feda2 = t404;
    *(uint8_t*)0x7fff001feda1 = t405;
    *(uint64_t*)0x7fff001feda0 = v5546;

    // 0x18144b206: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t406;
    *(uint8_t*)0x7fff001fee06 = t407;
    *(uint8_t*)0x7fff001fee05 = t408;
    *(uint8_t*)0x7fff001fee04 = t409;
    *(uint8_t*)0x7fff001fee03 = t410;
    *(uint8_t*)0x7fff001fee02 = t411;
    *(uint8_t*)0x7fff001fee01 = t412;
    *(uint64_t*)0x7fff001fee00 = v5561;

    // 0x18144b281: mov qword ptr [rdx], rcx
    *(uint8_t*)0x7fff001fee47 = t413;
    *(uint8_t*)0x7fff001fee46 = t414;
    *(uint8_t*)0x7fff001fee45 = t415;
    *(uint8_t*)0x7fff001fee44 = t416;
    *(uint8_t*)0x7fff001fee43 = t417;
    *(uint8_t*)0x7fff001fee42 = t418;
    *(uint8_t*)0x7fff001fee41 = t419;
    *(uint64_t*)0x7fff001fee40 = v5738;

    // 0x18144b284: mov qword ptr [rdx + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t420;
    *(uint8_t*)0x7fff001fee7e = t421;
    *(uint8_t*)0x7fff001fee7d = t422;
    *(uint8_t*)0x7fff001fee7c = t423;
    *(uint8_t*)0x7fff001fee7b = t424;
    *(uint8_t*)0x7fff001fee7a = t425;
    *(uint8_t*)0x7fff001fee79 = t426;
    *(uint64_t*)0x7fff001fee78 = v5728;

    // 0x18144b32e: mov qword ptr [r11 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t427;
    *(uint8_t*)0x7fff001feebe = t428;
    *(uint8_t*)0x7fff001feebd = t429;
    *(uint8_t*)0x7fff001feebc = t430;
    *(uint8_t*)0x7fff001feebb = t431;
    *(uint8_t*)0x7fff001feeba = t432;
    *(uint8_t*)0x7fff001feeb9 = t433;
    *(uint64_t*)0x7fff001feeb8 = v5964;

    // 0x18144b3e1: mov qword ptr [r11 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t434;
    *(uint8_t*)0x7fff001feec6 = t435;
    *(uint8_t*)0x7fff001feec5 = t436;
    *(uint8_t*)0x7fff001feec4 = t437;
    *(uint8_t*)0x7fff001feec3 = t438;
    *(uint8_t*)0x7fff001feec2 = t439;
    *(uint8_t*)0x7fff001feec1 = t440;
    *(uint64_t*)0x7fff001feec0 = v6203;

    // 0x18144b44f: mov qword ptr [rsi + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t441;
    *(uint8_t*)0x7fff001feee6 = t442;
    *(uint8_t*)0x7fff001feee5 = t443;
    *(uint8_t*)0x7fff001feee4 = t444;
    *(uint8_t*)0x7fff001feee3 = t445;
    *(uint8_t*)0x7fff001feee2 = t446;
    *(uint8_t*)0x7fff001feee1 = t447;
    *(uint64_t*)0x7fff001feee0 = v6325;

    // 0x18144b47d: mov qword ptr [rsi + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = t448;
    *(uint8_t*)0x7fff001fef0e = t449;
    *(uint8_t*)0x7fff001fef0d = t450;
    *(uint8_t*)0x7fff001fef0c = t451;
    *(uint8_t*)0x7fff001fef0b = t452;
    *(uint8_t*)0x7fff001fef0a = t453;
    *(uint8_t*)0x7fff001fef09 = t454;
    *(uint64_t*)0x7fff001fef08 = v6414;

    // 0x18144b4ac: mov qword ptr [rsi + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t455;
    *(uint8_t*)0x7fff001fef36 = t456;
    *(uint8_t*)0x7fff001fef35 = t457;
    *(uint8_t*)0x7fff001fef34 = t458;
    *(uint8_t*)0x7fff001fef33 = t459;
    *(uint8_t*)0x7fff001fef32 = t460;
    *(uint8_t*)0x7fff001fef31 = t461;
    *(uint64_t*)0x7fff001fef30 = v6471;

    // 0x18144b4e0: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t462;
    *(uint8_t*)0x7fff001fefde = t463;
    *(uint8_t*)0x7fff001fefdd = t464;
    *(uint8_t*)0x7fff001fefdc = t465;
    *(uint8_t*)0x7fff001fefdb = t466;
    *(uint8_t*)0x7fff001fefda = t467;
    *(uint8_t*)0x7fff001fefd9 = t468;
    *(uint64_t*)0x7fff001fefd8 = v6530;

    // 0x18144b4f1: mov qword ptr [rsi + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6549;

    // 0x18144b502: mov qword ptr [rsi + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6562;

    // 0x18144b51d: mov qword ptr [rsi + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t469;
    *(uint8_t*)0x7fff001feff6 = t470;
    *(uint8_t*)0x7fff001feff5 = t471;
    *(uint8_t*)0x7fff001feff4 = t472;
    *(uint8_t*)0x7fff001feff3 = t473;
    *(uint8_t*)0x7fff001feff2 = t474;
    *(uint8_t*)0x7fff001feff1 = t475;
    *(uint64_t*)0x7fff001feff0 = v6585;

    // 0x1803eda34: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xda;
    *(uint64_t*)0x7fff001fee38 = 0x1803eda39;

    // 0x1803eda41: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xda;
    *(uint64_t*)0x7fff001feff8 = 0x1803eda46;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t476;
    *(uint8_t*)0x7fff001feff6 = t477;
    *(uint8_t*)0x7fff001feff5 = t478;
    *(uint8_t*)0x7fff001feff4 = t479;
    *(uint8_t*)0x7fff001feff3 = t480;
    *(uint8_t*)0x7fff001feff2 = t481;
    *(uint8_t*)0x7fff001feff1 = t482;
    *(uint64_t*)0x7fff001feff0 = v6746;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t483;
    *(uint8_t*)0x7fff001fefee = t484;
    *(uint8_t*)0x7fff001fefed = t485;
    *(uint8_t*)0x7fff001fefec = t486;
    *(uint8_t*)0x7fff001fefeb = t487;
    *(uint8_t*)0x7fff001fefea = t488;
    *(uint8_t*)0x7fff001fefe9 = t489;
    *(uint64_t*)0x7fff001fefe8 = v6704;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t490;
    *(uint8_t*)0x7fff001fefe6 = t491;
    *(uint8_t*)0x7fff001fefe5 = t492;
    *(uint8_t*)0x7fff001fefe4 = t493;
    *(uint8_t*)0x7fff001fefe3 = t494;
    *(uint8_t*)0x7fff001fefe2 = t495;
    *(uint8_t*)0x7fff001fefe1 = t496;
    *(uint64_t*)0x7fff001fefe0 = v6738;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6732;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t497;
```
