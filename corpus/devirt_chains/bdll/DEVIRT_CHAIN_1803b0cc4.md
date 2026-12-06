# Devirtualized pseudocode — chain bdll_1803b0cc4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b0cc4` |
| seed | `0x7fde62b72918de3` |
| insns_emulated | `1128` |
| expected_insns | `5033` |
| halt_reason | `cpu_fault=3 (disasm='cvttss2si rax, xmm0' va=0x1803bf62b)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803bf62b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 954 |
| raw mem_writes | 1687 |
| stmts after lifting | 2641 |
| constant-only writes before fold | 1398 |
| constant-only writes after fold  | 1398 |
| byte-stores coalesced | 178 |
| stmts killed by DCE | 700 |
| CSE duplicate RHS avoided | 25 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xaad2f2a75175fa36
   rcx = 0x1803bf61a
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x1803bf62b
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2051), 0x0)
    t2 = concat(extract<63:8>(v2247), 0x0)
    t3 = (v4042 * v4027)
    t4 = (v4162 * v4147)
    t5 = zext<?>(v4179)
    t6 = (v4193 * v4180)
    t7 = (v4195 + v2054)
    t8 = zext<?>(v4218)
    t9 = (v4232 * v4219)
   t10 = (v4234 + 0x600000000400)
   t11 = (v4572 + v4403)
   t12 = (v4585 + v4565)
   t13 = (v4857 - v4849)
   t14 = (v4859 + v4831)
   t15 = (v4923 ^ v4921)
   t16 = (v4925 * v4921)
   t17 = (v4936 >> 0x3c)
   t18 = (v4945 >> 0x20)
   t19 = (v4947 >> (zext<64>(extract<7:0>(v4938)) & 0x3f))
   t20 = (v4963 ^ v4961)
   t21 = (v4965 * v4961)
   t22 = (v4976 >> 0x3c)
   t23 = (v4985 >> 0x20)
   t24 = (v4987 >> (zext<64>(extract<7:0>(v4978)) & 0x3f))
   t25 = (v4954 ^ v4932)
   t26 = (v5001 * v4921)
   t27 = (v4994 ^ v4972)
   t28 = (v5012 * v4961)
   t29 = (v5008 ^ v5019)
   t30 = (v5030 + v5023)
   t31 = (v5042 ^ v5040)
   t32 = (v5044 * v5040)
   t33 = (v5055 >> 0x3c)
   t34 = (v5064 >> 0x20)
   t35 = (v5066 >> (zext<64>(extract<7:0>(v5057)) & 0x3f))
   t36 = (v5073 ^ v5051)
   t37 = (v5080 * v5040)
   t38 = (v5087 ^ v5019)
   t39 = (v5098 ^ v5091)
   t40 = (v5109 ^ v5107)
   t41 = (v5111 * v5107)
   t42 = (v5122 >> 0x3c)
   t43 = (v5131 >> 0x20)
   t44 = (v5133 >> (zext<64>(extract<7:0>(v5124)) & 0x3f))
   t45 = (v5140 ^ v5118)
   t46 = (v5147 * v5107)
   t47 = (v5154 ^ v5019)
   t48 = (v5165 ^ v5158)
   t49 = (v5167 | v5100)
   t50 = concat(0x0, ((v5186 == 1) ? 0x1 : 0x0))
   t51 = (v5192 ^ v5190)
   t52 = (v5194 * v5190)
   t53 = (v5205 >> 0x3c)
   t54 = (v5214 >> 0x20)
   t55 = (v5216 >> (zext<64>(extract<7:0>(v5207)) & 0x3f))
   t56 = (v5223 ^ v5201)
   t57 = (v5230 * v5190)
   t58 = (v5237 ^ v5019)
   t59 = concat(0x0, ((v5256 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v5262)
   t61 = (v5032 * v5270)
   t62 = (v5407 - v5383)
   t63 = (v5417 + v5383)
   t64 = (v5429 - v5421)
   t65 = (v5439 + v5431)
   t66 = (v5565 - v5506)
   t67 = (v5579 - v5506)
   t68 = (v5597 + v5589)
   t69 = (v5703 - v5506)
   t70 = (v5748 - v5716)
   t71 = (v5783 + v5775)
   t72 = (v5716 + v4312)
   t73 = (v5821 + v5813)
   t74 = (v5823 + 0x172d6)
   t75 = (v5907 * v5922)
   t76 = (v5939 * v5941)
   t77 = (v5960 * v5941)
   t78 = (v5981 * v5941)
   t79 = (v5941 * v5979)
   t80 = (v5987 + v4727)
   t81 = (v5999 * v5966)
   t82 = (v5983 + v6001)
   t83 = (v5991 + v6001)
   t84 = (v6043 * v4403)
   t85 = (v6070 + v6062)
   t86 = -(v4919)
   t87 = (v6122 * v5958)
   t88 = (v6130 + v4919)
   t89 = -(v6134)
   t90 = (v6227 | v5958)
   t91 = (v6264 * v4128)
   t92 = -(v6266)
   t93 = (v6302 + v6283)
   t94 = (v6331 * v4147)
   t95 = (v6338 + v5924)
   t96 = (v6342 + v6120)
   t97 = (v6384 * v4418)
   t98 = zext<?>(v6401)
   t99 = (v6415 * v6402)
  t100 = (v6421 * v6423)
  t101 = (v6423 + v6417)
  t102 = (v6257 * v6429)
  t103 = (v6417 - v6448)
  t104 = (v6425 + v6463)
  t105 = (v6494 - v6103)
  t106 = (v6580 - v6180)
  t107 = (v6651 * v6255)
  t108 = (v6659 + v6655)
  t109 = (v6655 - v6671)
  t110 = (v6694 + v6686)
  t111 = (v6729 + v6721)
  t112 = zext<?>(v6798)
  t113 = (v6806 * v6796)
  t114 = zext<?>(v6853)
  t115 = (v6867 * v6653)
  t116 = -(v6875)
  t117 = (v6796 + v6879)
  t118 = (v6912 * v6918)
  t119 = (v6799 + v6920)
  t120 = (v6932 * v6914)
  t121 = (v6914 * v6949)
  t122 = (v6951 + v6924)
  t123 = (v6975 - v6967)
  t124 = (v6985 * v6987)
  t125 = (v6997 + v6989)
  t126 = (v7017 + v6342)
  t127 = (v7063 + v7055)
  t128 = (v6887 >> 0x1d)
  t129 = (v6463 + v7171)
  t130 = (v6879 + v7171)
  t131 = (v7194 * v4418)
  t132 = (v7292 + v4364)
  t133 = (v6429 - v7125)
  t134 = (v7186 - v7376)
  t135 = (v7420 + v7412)
  t136 = (v7459 | v5263)
  t137 = (v7483 * v7476)
  t138 = (v7510 + v4049)
  t139 = (v7590 * v7592)
  t140 = (v7594 + v4164)
  t141 = (v7682 * v7684)
  t142 = (v7690 * v7684)
  t143 = (v7692 + v4364)
  t144 = (v7696 * v7476)
  t145 = (v7704 + v7686)
  t146 = (v7727 * v4180)
  t147 = (v7733 * v7476)
  t148 = (v7735 + v7729)
  t149 = (v7758 * v6402)
  t150 = (v7764 + v7760)
  t151 = (v7815 + v7376)
  t152 = (v7850 * v4219)
  t153 = (v7476 * v4238)
  t154 = (v7856 + v7852)
  t155 = concat(extract<63:8>(v7860), 0xdb)
  t156 = concat(extract<63:8>(v7860), 0x24)
  t157 = (v7946 * v5962)
  t158 = (v7948 + v5943)
  t159 = (v7952 + v7960)
  t160 = (v7970 - v7960)
  t161 = (v7472 + v6386)
  t162 = (v8164 - v8166)
  t163 = (v8166 + v6134)
  t164 = (v8374 * v5263)
  t165 = (v8390 + v8382)
  t166 = (v8412 + v8404)
  t167 = (v8376 + v8299)
  t168 = (v8422 + v6671)
  t169 = (v8438 + v5831)
  t170 = (v8482 + v8474)
  t171 = extract<63:56>(v2059)
  t172 = extract<55:48>(v2059)
  t173 = extract<47:40>(v2059)
  t174 = extract<39:32>(v2059)
  t175 = extract<31:24>(v2059)
  t176 = extract<23:16>(v2059)
  t177 = extract<15:8>(v2059)
  t178 = extract<63:56>(v2050)
  t179 = extract<55:48>(v2050)
  t180 = extract<47:40>(v2050)
  t181 = extract<39:32>(v2050)
  t182 = extract<31:24>(v2050)
  t183 = extract<23:16>(v2050)
  t184 = extract<15:8>(v2050)
  t185 = extract<63:56>(v2056)
  t186 = extract<55:48>(v2056)
  t187 = extract<47:40>(v2056)
  t188 = extract<39:32>(v2056)
  t189 = extract<31:24>(v2056)
  t190 = extract<23:16>(v2056)
  t191 = extract<15:8>(v2056)
  t192 = extract<63:56>(v2048)
  t193 = extract<55:48>(v2048)
  t194 = extract<47:40>(v2048)
  t195 = extract<39:32>(v2048)
  t196 = extract<31:24>(v2048)
  t197 = extract<23:16>(v2048)
  t198 = extract<15:8>(v2048)
  t199 = extract<63:56>(v2049)
  t200 = extract<55:48>(v2049)
  t201 = extract<47:40>(v2049)
  t202 = extract<39:32>(v2049)
  t203 = extract<31:24>(v2049)
  t204 = extract<23:16>(v2049)
  t205 = extract<15:8>(v2049)
  t206 = extract<63:56>(v2055)
  t207 = extract<55:48>(v2055)
  t208 = extract<47:40>(v2055)
  t209 = extract<39:32>(v2055)
  t210 = extract<31:24>(v2055)
  t211 = extract<23:16>(v2055)
  t212 = extract<15:8>(v2055)
  t213 = extract<63:56>(v2054)
  t214 = extract<55:48>(v2054)
  t215 = extract<47:40>(v2054)
  t216 = extract<39:32>(v2054)
  t217 = extract<31:24>(v2054)
  t218 = extract<23:16>(v2054)
  t219 = extract<15:8>(v2054)
  t220 = extract<63:56>(v2051)
  t221 = extract<55:48>(v2051)
  t222 = extract<47:40>(v2051)
  t223 = extract<39:32>(v2051)
  t224 = extract<31:24>(v2051)
  t225 = extract<23:16>(v2051)
  t226 = extract<15:8>(v2051)
  t227 = extract<63:56>(v2247)
  t228 = extract<55:48>(v2247)
  t229 = extract<47:40>(v2247)
  t230 = extract<39:32>(v2247)
  t231 = extract<31:24>(v2247)
  t232 = extract<23:16>(v2247)
  t233 = extract<15:8>(v2247)
  t234 = extract<63:56>(v2058)
  t235 = extract<55:48>(v2058)
  t236 = extract<47:40>(v2058)
  t237 = extract<39:32>(v2058)
  t238 = extract<31:24>(v2058)
  t239 = extract<23:16>(v2058)
  t240 = extract<15:8>(v2058)
  t241 = extract<63:56>(v2053)
  t242 = extract<55:48>(v2053)
  t243 = extract<47:40>(v2053)
  t244 = extract<39:32>(v2053)
  t245 = extract<31:24>(v2053)
  t246 = extract<23:16>(v2053)
  t247 = extract<15:8>(v2053)
  t248 = extract<63:56>(v2057)
  t249 = extract<55:48>(v2057)
  t250 = extract<47:40>(v2057)
  t251 = extract<39:32>(v2057)
  t252 = extract<31:24>(v2057)
  t253 = extract<23:16>(v2057)
  t254 = extract<15:8>(v2057)
  t255 = extract<63:56>(v4027)
  t256 = extract<55:48>(v4027)
  t257 = extract<47:40>(v4027)
  t258 = extract<39:32>(v4027)
  t259 = extract<31:24>(v4027)
  t260 = extract<23:16>(v4027)
  t261 = extract<15:8>(v4027)
  t262 = extract<63:56>(v4049)
  t263 = extract<55:48>(v4049)
  t264 = extract<47:40>(v4049)
  t265 = extract<39:32>(v4049)
  t266 = extract<31:24>(v4049)
  t267 = extract<23:16>(v4049)
  t268 = extract<15:8>(v4049)
  t269 = extract<63:56>(v4128)
  t270 = extract<55:48>(v4128)
  t271 = extract<47:40>(v4128)
  t272 = extract<39:32>(v4128)
  t273 = extract<31:24>(v4128)
  t274 = extract<23:16>(v4128)
  t275 = extract<15:8>(v4128)
  t276 = extract<63:56>(v4147)
  t277 = extract<55:48>(v4147)
  t278 = extract<47:40>(v4147)
  t279 = extract<39:32>(v4147)
  t280 = extract<31:24>(v4147)
  t281 = extract<23:16>(v4147)
  t282 = extract<15:8>(v4147)
  t283 = extract<63:56>(v4164)
  t284 = extract<55:48>(v4164)
  t285 = extract<47:40>(v4164)
  t286 = extract<39:32>(v4164)
  t287 = extract<31:24>(v4164)
  t288 = extract<23:16>(v4164)
  t289 = extract<15:8>(v4164)
  t290 = extract<31:0>(v4053)
  t291 = extract<63:56>(v4180)
  t292 = extract<55:48>(v4180)
  t293 = extract<47:40>(v4180)
  t294 = extract<39:32>(v4180)
  t295 = extract<31:24>(v4053)
  t296 = extract<23:16>(v4053)
  t297 = extract<15:8>(v4053)
  t298 = extract<63:56>(v4199)
  t299 = extract<55:48>(v4199)
  t300 = extract<47:40>(v4199)
  t301 = extract<39:32>(v4199)
  t302 = extract<31:24>(v4199)
  t303 = extract<23:16>(v4199)
  t304 = extract<15:8>(v4199)
  t305 = extract<31:0>(v4164)
  t306 = extract<63:56>(v4219)
  t307 = extract<55:48>(v4219)
  t308 = extract<47:40>(v4219)
  t309 = extract<39:32>(v4219)
  t310 = extract<63:56>(v4238)
  t311 = extract<55:48>(v4238)
  t312 = extract<47:40>(v4238)
  t313 = extract<39:32>(v4238)
  t314 = extract<31:24>(v4238)
  t315 = extract<23:16>(v4238)
  t316 = extract<15:8>(v4238)
  t317 = extract<63:56>(v4325)
  t318 = extract<55:48>(v4325)
  t319 = extract<47:40>(v4325)
  t320 = extract<39:32>(v4325)
  t321 = extract<31:24>(v4325)
  t322 = extract<23:16>(v4325)
  t323 = extract<15:8>(v4325)
  t324 = extract<63:56>(v4364)
  t325 = extract<55:48>(v4364)
  t326 = extract<47:40>(v4364)
  t327 = extract<39:32>(v4364)
  t328 = extract<31:24>(v4364)
  t329 = extract<23:16>(v4364)
  t330 = extract<15:8>(v4364)
  t331 = extract<63:56>(v4377)
  t332 = extract<55:48>(v4377)
  t333 = extract<47:40>(v4377)
  t334 = extract<39:32>(v4377)
  t335 = extract<31:24>(v4377)
  t336 = extract<23:16>(v4377)
  t337 = extract<15:8>(v4377)
  t338 = extract<63:56>(v4390)
  t339 = extract<55:48>(v4390)
  t340 = extract<47:40>(v4390)
  t341 = extract<39:32>(v4390)
  t342 = extract<31:24>(v4390)
  t343 = extract<23:16>(v4390)
  t344 = extract<15:8>(v4390)
  t345 = extract<63:56>(v4405)
  t346 = extract<55:48>(v4405)
  t347 = extract<47:40>(v4405)
  t348 = extract<39:32>(v4405)
  t349 = extract<31:24>(v4405)
  t350 = extract<23:16>(v4405)
  t351 = extract<15:8>(v4405)
  t352 = extract<63:56>(v4418)
  t353 = extract<55:48>(v4418)
  t354 = extract<47:40>(v4418)
  t355 = extract<39:32>(v4418)
  t356 = extract<31:24>(v4418)
  t357 = extract<23:16>(v4418)
  t358 = extract<15:8>(v4418)
  t359 = extract<63:56>(v4403)
  t360 = extract<55:48>(v4403)
  t361 = extract<47:40>(v4403)
  t362 = extract<39:32>(v4403)
  t363 = extract<31:24>(v4403)
  t364 = extract<23:16>(v4403)
  t365 = extract<15:8>(v4403)
  t366 = extract<63:56>(v4593)
  t367 = extract<55:48>(v4593)
  t368 = extract<47:40>(v4593)
  t369 = extract<39:32>(v4593)
  t370 = extract<31:24>(v4593)
  t371 = extract<23:16>(v4593)
  t372 = extract<15:8>(v4593)
  t373 = extract<63:56>(v4727)
  t374 = extract<55:48>(v4727)
  t375 = extract<47:40>(v4727)
  t376 = extract<39:32>(v4727)
  t377 = extract<31:24>(v4727)
  t378 = extract<23:16>(v4727)
  t379 = extract<15:8>(v4727)
  t380 = extract<63:56>(v4793)
  t381 = extract<55:48>(v4793)
  t382 = extract<47:40>(v4793)
  t383 = extract<39:32>(v4793)
  t384 = extract<31:24>(v4793)
  t385 = extract<23:16>(v4793)
  t386 = extract<15:8>(v4793)
  t387 = (v5241 - v5248)
  t388 = (extract<31:0>(v5260) & extract<31:0>(v5188))
  t389 = extract<63:56>(v5263)
  t390 = extract<55:48>(v5263)
  t391 = extract<47:40>(v5263)
  t392 = extract<39:32>(v5263)
  t393 = extract<31:24>(v5262)
  t394 = extract<23:16>(v5262)
  t395 = extract<15:8>(v5262)
  t396 = extract<63:56>(v5831)
  t397 = extract<55:48>(v5831)
  t398 = extract<47:40>(v5831)
  t399 = extract<39:32>(v5831)
  t400 = extract<31:24>(v5831)
  t401 = extract<23:16>(v5831)
  t402 = extract<15:8>(v5831)
  t403 = extract<63:56>(v5877)
  t404 = extract<55:48>(v5877)
  t405 = extract<47:40>(v5877)
  t406 = extract<39:32>(v5877)
  t407 = extract<31:24>(v5877)
  t408 = extract<23:16>(v5877)
  t409 = extract<15:8>(v5877)
  t410 = extract<63:56>(v5907)
  t411 = extract<55:48>(v5907)
  t412 = extract<47:40>(v5907)
  t413 = extract<39:32>(v5907)
  t414 = extract<31:24>(v5907)
  t415 = extract<23:16>(v5907)
  t416 = extract<15:8>(v5907)
  t417 = extract<63:56>(v5924)
  t418 = extract<55:48>(v5924)
  t419 = extract<47:40>(v5924)
  t420 = extract<39:32>(v5924)
  t421 = extract<31:24>(v5924)
  t422 = extract<23:16>(v5924)
  t423 = extract<15:8>(v5924)
  t424 = extract<63:56>(v5943)
  t425 = extract<55:48>(v5943)
  t426 = extract<47:40>(v5943)
  t427 = extract<39:32>(v5943)
  t428 = extract<31:24>(v5943)
  t429 = extract<23:16>(v5943)
  t430 = extract<15:8>(v5943)
  t431 = extract<63:56>(v5962)
  t432 = extract<55:48>(v5962)
  t433 = extract<47:40>(v5962)
  t434 = extract<39:32>(v5962)
  t435 = extract<31:24>(v5962)
  t436 = extract<23:16>(v5962)
  t437 = extract<15:8>(v5962)
  t438 = extract<63:56>(v6005)
  t439 = extract<55:48>(v6005)
  t440 = extract<47:40>(v6005)
  t441 = extract<39:32>(v6005)
  t442 = extract<31:24>(v6005)
  t443 = extract<23:16>(v6005)
  t444 = extract<15:8>(v6005)
  t445 = extract<63:56>(v6024)
  t446 = extract<55:48>(v6024)
  t447 = extract<47:40>(v6024)
  t448 = extract<39:32>(v6024)
  t449 = extract<31:24>(v6024)
  t450 = extract<23:16>(v6024)
  t451 = extract<15:8>(v6024)
  t452 = extract<63:56>(v6072)
  t453 = extract<55:48>(v6072)
  t454 = extract<47:40>(v6072)
  t455 = extract<39:32>(v6072)
  t456 = extract<31:24>(v6072)
  t457 = extract<23:16>(v6072)
  t458 = extract<15:8>(v6072)
  t459 = extract<63:56>(v6103)
  t460 = extract<55:48>(v6103)
  t461 = extract<47:40>(v6103)
  t462 = extract<39:32>(v6103)
  t463 = extract<31:24>(v6103)
  t464 = extract<23:16>(v6103)
  t465 = extract<15:8>(v6103)
  t466 = extract<63:56>(v6150)
  t467 = extract<55:48>(v6150)
  t468 = extract<47:40>(v6150)
  t469 = extract<39:32>(v6150)
  t470 = extract<31:24>(v6150)
  t471 = extract<23:16>(v6150)
  t472 = extract<15:8>(v6150)
  t473 = extract<63:56>(v6134)
  t474 = extract<55:48>(v6134)
  t475 = extract<47:40>(v6134)
  t476 = extract<39:32>(v6134)
  t477 = extract<31:24>(v6134)
  t478 = extract<23:16>(v6134)
  t479 = extract<15:8>(v6134)
  t480 = extract<63:56>(v6180)
  t481 = extract<55:48>(v6180)
  t482 = extract<47:40>(v6180)
  t483 = extract<39:32>(v6180)
  t484 = extract<31:24>(v6180)
  t485 = extract<23:16>(v6180)
  t486 = extract<15:8>(v6180)
  t487 = extract<63:56>(v6266)
  t488 = extract<55:48>(v6266)
  t489 = extract<47:40>(v6266)
  t490 = extract<39:32>(v6266)
  t491 = extract<31:24>(v6266)
  t492 = extract<23:16>(v6266)
  t493 = extract<15:8>(v6266)
  t494 = extract<63:56>(v6283)
  t495 = extract<55:48>(v6283)
  t496 = extract<47:40>(v6283)
  t497 = extract<39:32>(v6283)
  t498 = extract<31:24>(v6283)
  t499 = extract<23:16>(v6283)
  t500 = extract<15:8>(v6283)
  t501 = extract<63:56>(v6342)
  t502 = extract<55:48>(v6342)
  t503 = extract<47:40>(v6342)
  t504 = extract<39:32>(v6342)
  t505 = extract<31:24>(v6342)
  t506 = extract<23:16>(v6342)
  t507 = extract<15:8>(v6342)
  t508 = extract<63:56>(v6386)
  t509 = extract<55:48>(v6386)
  t510 = extract<47:40>(v6386)
  t511 = extract<39:32>(v6386)
  t512 = extract<31:24>(v6386)
  t513 = extract<23:16>(v6386)
  t514 = extract<15:8>(v6386)
  t515 = extract<31:0>(v6386)
  t516 = extract<63:56>(v6402)
  t517 = extract<55:48>(v6402)
  t518 = extract<47:40>(v6402)
  t519 = extract<39:32>(v6402)
  t520 = extract<63:56>(v6429)
  t521 = extract<55:48>(v6429)
  t522 = extract<47:40>(v6429)
  t523 = extract<39:32>(v6429)
  t524 = extract<31:24>(v6429)
  t525 = extract<23:16>(v6429)
  t526 = extract<15:8>(v6429)
  t527 = extract<63:56>(v6448)
  t528 = extract<55:48>(v6448)
  t529 = extract<47:40>(v6448)
  t530 = extract<39:32>(v6448)
  t531 = extract<31:24>(v6448)
  t532 = extract<23:16>(v6448)
  t533 = extract<15:8>(v6448)
  t534 = extract<63:56>(v6671)
  t535 = extract<55:48>(v6671)
  t536 = extract<47:40>(v6671)
  t537 = extract<39:32>(v6671)
  t538 = extract<31:24>(v6671)
  t539 = extract<23:16>(v6671)
  t540 = extract<15:8>(v6671)
  t541 = (0xc3d6c20b & extract<31:0>(v6796))
  t542 = extract<31:0>(v6808)
  t543 = extract<63:56>(v6854)
  t544 = extract<55:48>(v6854)
  t545 = extract<47:40>(v6854)
  t546 = extract<39:32>(v6854)
  t547 = extract<31:24>(v6808)
  t548 = extract<23:16>(v6808)
  t549 = extract<15:8>(v6808)
  t550 = extract<63:56>(v6897)
  t551 = extract<55:48>(v6897)
  t552 = extract<47:40>(v6897)
  t553 = extract<39:32>(v6897)
  t554 = extract<31:24>(v6897)
  t555 = extract<23:16>(v6897)
  t556 = extract<15:8>(v6897)
  t557 = extract<63:56>(v6934)
  t558 = extract<55:48>(v6934)
  t559 = extract<47:40>(v6934)
  t560 = extract<39:32>(v6934)
  t561 = extract<31:24>(v6934)
  t562 = extract<23:16>(v6934)
  t563 = extract<15:8>(v6934)
  t564 = extract<63:56>(v7065)
  t565 = extract<55:48>(v7065)
  t566 = extract<47:40>(v7065)
  t567 = extract<39:32>(v7065)
  t568 = extract<31:24>(v7065)
  t569 = extract<23:16>(v7065)
  t570 = extract<15:8>(v7065)
  t571 = extract<63:56>((v6429 - v7125))
  t572 = extract<55:48>((v6429 - v7125))
  t573 = extract<47:40>((v6429 - v7125))
  t574 = extract<39:32>((v6429 - v7125))
  t575 = extract<31:24>((v6429 - v7125))
  t576 = extract<23:16>((v6429 - v7125))
  t577 = extract<15:8>((v6429 - v7125))
  t578 = extract<63:56>(v7196)
  t579 = extract<55:48>(v7196)
  t580 = extract<47:40>(v7196)
  t581 = extract<39:32>(v7196)
  t582 = extract<31:24>(v7196)
  t583 = extract<23:16>(v7196)
  t584 = extract<15:8>(v7196)
  t585 = extract<63:56>(v7489)
  t586 = extract<55:48>(v7489)
  t587 = extract<47:40>(v7489)
  t588 = extract<39:32>(v7489)
  t589 = extract<31:24>(v7489)
  t590 = extract<23:16>(v7489)
  t591 = extract<15:8>(v7489)
  t592 = extract<63:56>(v7520)
  t593 = extract<55:48>(v7520)
  t594 = extract<47:40>(v7520)
  t595 = extract<39:32>(v7520)
  t596 = extract<31:24>(v7520)
  t597 = extract<23:16>(v7520)
  t598 = extract<15:8>(v7520)
  t599 = extract<63:56>(v7571)
  t600 = extract<55:48>(v7571)
  t601 = extract<47:40>(v7571)
  t602 = extract<39:32>(v7571)
  t603 = extract<31:24>(v7571)
  t604 = extract<23:16>(v7571)
  t605 = extract<15:8>(v7571)
  t606 = extract<63:56>(v7622)
  t607 = extract<55:48>(v7622)
  t608 = extract<47:40>(v7622)
  t609 = extract<39:32>(v7622)
  t610 = extract<31:24>(v7622)
  t611 = extract<23:16>(v7622)
  t612 = extract<15:8>(v7622)
  t613 = extract<63:56>(v7708)
  t614 = extract<55:48>(v7708)
  t615 = extract<47:40>(v7708)
  t616 = extract<39:32>(v7708)
  t617 = extract<31:24>(v7708)
  t618 = extract<23:16>(v7708)
  t619 = extract<15:8>(v7708)
  t620 = extract<63:56>(v7739)
  t621 = extract<55:48>(v7739)
  t622 = extract<47:40>(v7739)
  t623 = extract<39:32>(v7739)
  t624 = extract<31:24>(v7739)
  t625 = extract<23:16>(v7739)
  t626 = extract<15:8>(v7739)
  t627 = extract<63:56>(v7790)
  t628 = extract<55:48>(v7790)
  t629 = extract<47:40>(v7790)
  t630 = extract<39:32>(v7790)
  t631 = extract<31:24>(v7790)
  t632 = extract<23:16>(v7790)
  t633 = extract<15:8>(v7790)
  t634 = extract<63:56>(v7831)
  t635 = extract<55:48>(v7831)
  t636 = extract<47:40>(v7831)
  t637 = extract<39:32>(v7831)
  t638 = extract<31:24>(v7831)
  t639 = extract<23:16>(v7831)
  t640 = extract<15:8>(v7831)
  t641 = extract<63:56>(v7860)
  t642 = extract<55:48>(v7860)
  t643 = extract<47:40>(v7860)
  t644 = extract<39:32>(v7860)
  t645 = extract<31:24>(v7860)
  t646 = extract<23:16>(v7860)
  t647 = extract<15:8>(v7860)
  t648 = extract<63:56>(v7931)
  t649 = extract<55:48>(v7931)
  t650 = extract<47:40>(v7931)
  t651 = extract<39:32>(v7931)
  t652 = extract<31:24>(v7931)
  t653 = extract<23:16>(v7931)
  t654 = extract<15:8>(v7931)
  t655 = extract<63:56>(v8002)
  t656 = extract<55:48>(v8002)
  t657 = extract<47:40>(v8002)
  t658 = extract<39:32>(v8002)
  t659 = extract<31:24>(v8002)
  t660 = extract<23:16>(v8002)
  t661 = extract<15:8>(v8002)
  t662 = extract<63:56>(v8092)
  t663 = extract<55:48>(v8092)
  t664 = extract<47:40>(v8092)
  t665 = extract<39:32>(v8092)
  t666 = extract<31:24>(v8092)
  t667 = extract<23:16>(v8092)
  t668 = extract<15:8>(v8092)
  t669 = extract<63:56>(v8206)
  t670 = extract<55:48>(v8206)
  t671 = extract<47:40>(v8206)
  t672 = extract<39:32>(v8206)
  t673 = extract<31:24>(v8206)
  t674 = extract<23:16>(v8206)
  t675 = extract<15:8>(v8206)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180222b69: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e29eb4: mov rbp, rsp
    rbp = v2770;

    // 0x180e29ebe: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180e29eca: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x180e29ed2: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x180e29f05: mov rax, r14
    rax = v2839;

    // 0x180e29f18: imul rcx, r11
    rcx = v2859;

    // 0x180e29f5e: mov rdx, r10
    rdx = v2805;

    // 0x180e29f61: xor rdx, rax
    rdx = v2958;

    // 0x180e29f68: mov rcx, rdx
    rcx = v2969;

    // 0x180e29f6f: mov rsi, rdx
    rsi = v2969;

    // 0x180e29f7c: mov rdi, rsi
    rdi = v2998;

    // 0x180e29f89: mov rsi, r10
    rsi = v2805;

    // 0x180e29f8c: xor rsi, rdx
    rsi = v3007;

    // 0x180e29f93: mov rcx, rsi
    rcx = v3018;

    // 0x180e29f9a: mov r8, rsi
    r8 = v3018;

    // 0x180e29fd1: mov rdx, r10
    rdx = v2805;

    // 0x180e29fd4: xor rdx, rax
    rdx = v3095;

    // 0x180e29fdb: mov rcx, rdx
    rcx = v3106;

    // 0x180e29fe2: mov rsi, rdx
    rsi = v3106;

    // 0x180e2a018: mov rdx, r10
    rdx = v2805;

    // 0x180e2a01b: xor rdx, rax
    rdx = v3178;

    // 0x180e2a022: mov rcx, rdx
    rcx = v3189;

    // 0x180e2a029: mov rsi, rdx
    rsi = v3189;

    // 0x180e2a05d: mov rdx, r10
    rdx = v2805;

    // 0x180e2a060: xor rdx, rax
    rdx = v3266;

    // 0x180e2a067: mov rcx, rdx
    rcx = v3277;

    // 0x180e2a06e: mov rsi, rdx
    rsi = v3277;

    // 0x180e2a07f: mov rdi, rsi
    rdi = v3313;

    // 0x180e2a08c: mov rdx, r10
    rdx = v2805;

    // 0x180e2a08f: mov r15, r10
    r15 = v2805;

    // 0x180e2a092: xor rdx, rax
    rdx = v3319;

    // 0x180e2a099: mov rcx, rdx
    rcx = v3332;

    // 0x180e2a0a0: mov rsi, rdx
    rsi = v3332;

    // 0x180e2a0cb: mov rsi, r10
    rsi = v2805;

    // 0x180e2a0ce: xor rsi, rdx
    rsi = v3388;

    // 0x180e2a0d5: mov rcx, rsi
    rcx = v3399;

    // 0x180e2a0dc: mov r10, rsi
    r10 = v3399;

    // 0x180e2a0e3: shr r10, cl
    r10 = v3414;

    // 0x180e2a104: sete r9b
    r9 = t1;

    // 0x180e2a112: mov rsi, r15
    rsi = v3323;

    // 0x180e2a115: xor rsi, rdx
    rsi = v3475;

    // 0x180e2a11c: mov rcx, rsi
    rcx = v3486;

    // 0x180e2a123: mov r10, rsi
    r10 = v3486;

    // 0x180e2a134: and r9b, r13b
    r9 = t1;

    // 0x180e2a157: mov rax, r15
    rax = v3323;

    // 0x180e2a15a: mov r10, r15
    r10 = v3323;

    // 0x180e2a15d: xor r10, rdx
    r10 = v3559;

    // 0x180e2a164: mov rcx, r10
    rcx = v3572;

    // 0x180e2a16b: mov rsi, r10
    rsi = v3572;

    // 0x180e2a182: xor r15, r10
    r15 = v3608;

    // 0x180e2a189: mov rcx, r15
    rcx = v3617;

    // 0x180e2a190: mov r8, r12
    r8 = v2673;

    // 0x180e2a193: mov r12, r15
    r12 = v3617;

    // 0x180e2a1c9: mov r15, rax
    r15 = v3561;

    // 0x180e2a1d3: xor r15, rdx
    r15 = v3689;

    // 0x180e2a1da: mov rcx, r15
    rcx = v3711;

    // 0x180e2a1e1: mov r12, r15
    r12 = v3711;

    // 0x180e2a206: sete bl
    rbx = t2;

    // 0x180e2a216: xor rax, rdx
    rax = v3785;

    // 0x180e2a21d: mov rcx, rax
    rcx = v3794;

    // 0x180e2a224: mov r12, rax
    r12 = v3794;

    // 0x180e2a24a: mov rsi, rax
    rsi = v3858;

    // 0x180e2a254: mov r15, qword ptr [rbp - 0x58]
    r15 = v2926;

    // 0x180e2a25e: mov r12, r13
    r12 = v2956;

    // 0x180e2a26e: mov r13, qword ptr [rbp - 0x40]
    r13 = v2807;

    // 0x180e2a275: mov rax, qword ptr [rbp - 0x28]
    rax = v3253;

    // 0x180e2a296: and bl, sil
    rbx = t2;

    // 0x180e2a299: and bl, r15b
    rbx = t2;

    // 0x180e2a2b0: imul rcx, rax
    rcx = v4006;

    // 0x180e2a2be: mul rdx
    rax = v4012;

    // 0x180e2a2c1: add rdx, rcx
    rdx = v4008;

    // 0x180e2a2c4: mov rdi, qword ptr [r8 + 0x38]
    rdi = v2050;

    // 0x180e2a2dc: imul rcx, rdi
    rcx = t3;

    // 0x180e2a2e0: mov rdi, rcx
    rdi = v4049;

    // 0x180e2a328: mov rcx, qword ptr [r8 + 0x78]
    rcx = v2048;

    // 0x180e2a32c: add rcx, rbx
    rcx = v4126;

    // 0x180e2a336: mov rcx, qword ptr [r8 + 0x80]
    rcx = v2049;

    // 0x180e2a34f: imul rbx, rcx
    rbx = t4;

    // 0x180e2a35a: mov edi, edi
    rdi = t5;

    // 0x180e2a36d: imul rcx, rdi
    rcx = t6;

    // 0x180e2a371: add rcx, qword ptr [r8 + 0xb8]
    rcx = t7;

    // 0x180e2a37f: mov ecx, ebx
    rcx = t8;

    // 0x180e2a392: imul rdi, rcx
    rdi = t9;

    // 0x180e2a396: add rdi, qword ptr [r8 + 0xf8]
    rdi = t10;

    // 0x180e2a3ae: mov rcx, rax
    rcx = v4014;

    // 0x180e2a3d6: mov rax, qword ptr [r8]
    rax = v2710;

    // 0x180e2a3e0: mov rax, qword ptr [r8 + 8]
    rax = v2059;

    // 0x180e2a3e8: mov rax, qword ptr [r8 + 0x50]
    rax = v2234;

    // 0x180e2a401: mov rax, qword ptr [r8 + 0xa0]
    rax = v2055;

    // 0x180e2a40f: mov rax, qword ptr [r8 + 0xc8]
    rax = v2051;

    // 0x180e2a41d: mov rax, qword ptr [r8 + 0xf0]
    rax = v2247;

    // 0x180e2a42b: mov rbx, qword ptr [r8 + 0x120]
    rbx = v2058;

    // 0x180e2a432: mov rax, qword ptr [r8 + 0x138]
    rax = v2053;

    // 0x180e2a43d: mov rax, qword ptr [r8 + 0x178]
    rax = v2057;

    // 0x180e2a46a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2879;

    // 0x180e2a4aa: mov rax, r14
    rax = v2839;

    // 0x180e2a4bd: mov rax, rsi
    rax = v4499;

    // 0x180e2a4c0: or rax, r15
    rax = v4532;

    // 0x180e2a4c3: imul rdx, rax
    rdx = v4524;

    // 0x180e2a4c7: mov r8, qword ptr [rbp - 0x38]
    r8 = v2792;

    // 0x180e2a4ef: add rdi, rbx
    rdi = t11;

    // 0x180e2a4f2: add rdi, rdx
    rdi = t12;

    // 0x180e2a510: mov rdx, r14
    rdx = v2839;

    // 0x180e2a523: imul rdi, rax
    rdi = v4635;

    // 0x180e2a548: mov rdx, r14
    rdx = v2839;

    // 0x180e2a55b: imul rdi, rax
    rdi = v4697;

    // 0x180e2a56f: mov r9, qword ptr [rdx + rcx]
    r9 = v4403;

    // 0x180e2a584: mov rbx, r13
    rbx = v3906;

    // 0x180e2a587: mov rdx, r14
    rdx = v2839;

    // 0x180e2a59a: imul rdi, rax
    rdi = v4763;

    // 0x180e2a5ae: mov rax, qword ptr [rax + rcx]
    rax = v4403;

    // 0x180e2a5d6: mov rdx, r14
    rdx = v4833;

    // 0x180e2a5d9: mov rsi, r11
    rsi = v2835;

    // 0x180e2a5dc: imul rdx, r11
    rdx = v4841;

    // 0x180e2a5e3: mov rdi, r9
    rdi = v4727;

    // 0x180e2a5e6: sub rdi, rax
    rdi = t13;

    // 0x180e2a5e9: add rdi, rcx
    rdi = t14;

    // 0x180e2a5f3: sub r14, rdi
    r14 = v4875;

    // 0x180e2a5f6: add rdi, rax
    rdi = v4849;

    // 0x180e2a5fd: mov r13, r15
    r13 = v3873;

    // 0x180e2a600: add rdi, r14
    rdi = v4895;

    // 0x180e2a60d: mov r12, qword ptr [rax + rdi]
    r12 = v4403;

    // 0x180e2a61b: mov r11, r12
    r11 = v4919;

    // 0x180e2a61e: xor r11, rax
    r11 = t15;

    // 0x180e2a621: imul r11, rax
    r11 = t16;

    // 0x180e2a625: mov rcx, r11
    rcx = v4932;

    // 0x180e2a628: shr rcx, 0x3c
    rcx = t17;

    // 0x180e2a62c: mov rdi, r11
    rdi = v4932;

    // 0x180e2a62f: shr rdi, 0x20
    rdi = t18;

    // 0x180e2a633: shr rdi, cl
    rdi = t19;

    // 0x180e2a640: mov r15, r12
    r15 = v4919;

    // 0x180e2a643: xor r15, r14
    r15 = t20;

    // 0x180e2a646: imul r15, r14
    r15 = t21;

    // 0x180e2a64a: mov rcx, r15
    rcx = v4972;

    // 0x180e2a64d: shr rcx, 0x3c
    rcx = t22;

    // 0x180e2a651: mov rdx, r15
    rdx = v4972;

    // 0x180e2a654: shr rdx, 0x20
    rdx = t23;

    // 0x180e2a658: shr rdx, cl
    rdx = t24;

    // 0x180e2a65b: xor rdi, r11
    rdi = t25;

    // 0x180e2a65e: imul rdi, rax
    rdi = t26;

    // 0x180e2a662: xor rdx, r15
    rdx = t27;

    // 0x180e2a665: imul rdx, r14
    rdx = t28;

    // 0x180e2a669: xor rdi, rdx
    rdi = t29;

    // 0x180e2a676: add rax, rdi
    rax = t30;

    // 0x180e2a683: mov r11, r12
    r11 = v4919;

    // 0x180e2a686: xor r11, rdi
    r11 = t31;

    // 0x180e2a689: imul r11, rdi
    r11 = t32;

    // 0x180e2a68d: mov rcx, r11
    rcx = v5051;

    // 0x180e2a690: shr rcx, 0x3c
    rcx = t33;

    // 0x180e2a694: mov r14, r11
    r14 = v5051;

    // 0x180e2a697: shr r14, 0x20
    r14 = t34;

    // 0x180e2a69b: shr r14, cl
    r14 = t35;

    // 0x180e2a69e: xor r14, r11
    r14 = t36;

    // 0x180e2a6a1: imul r14, rdi
    r14 = t37;

    // 0x180e2a6a5: xor r14, rdx
    r14 = t38;

    // 0x180e2a6b2: xor r11, r14
    r11 = t39;

    // 0x180e2a6bf: mov r14, r12
    r14 = v4919;

    // 0x180e2a6c2: xor r14, rdi
    r14 = t40;

    // 0x180e2a6c5: imul r14, rdi
    r14 = t41;

    // 0x180e2a6c9: mov rcx, r14
    rcx = v5118;

    // 0x180e2a6cc: shr rcx, 0x3c
    rcx = t42;

    // 0x180e2a6d0: mov r15, r14
    r15 = v5118;

    // 0x180e2a6d3: shr r15, 0x20
    r15 = t43;

    // 0x180e2a6d7: shr r15, cl
    r15 = t44;

    // 0x180e2a6da: xor r15, r14
    r15 = t45;

    // 0x180e2a6dd: imul r15, rdi
    r15 = t46;

    // 0x180e2a6e1: xor r15, rdx
    r15 = t47;

    // 0x180e2a6ee: xor rcx, r15
    rcx = t48;

    // 0x180e2a6f3: or rcx, r11
    rcx = t49;

    // 0x180e2a6f6: sete dil
    rdi = t50;

    // 0x180e2a704: mov r14, r12
    r14 = v4919;

    // 0x180e2a707: xor r14, r11
    r14 = t51;

    // 0x180e2a70a: imul r14, r11
    r14 = t52;

    // 0x180e2a70e: mov rcx, r14
    rcx = v5201;

    // 0x180e2a711: shr rcx, 0x3c
    rcx = t53;

    // 0x180e2a715: mov r15, r14
    r15 = v5201;

    // 0x180e2a718: shr r15, 0x20
    r15 = t54;

    // 0x180e2a71c: shr r15, cl
    r15 = t55;

    // 0x180e2a71f: xor r15, r14
    r15 = t56;

    // 0x180e2a722: imul r15, r11
    r15 = t57;

    // 0x180e2a726: xor r15, rdx
    r15 = t58;

    // 0x180e2a73b: sete cl
    rcx = t59;

    // 0x180e2a73e: and ecx, edi
    rcx = t60;

    // 0x180e2a740: mov r8, rcx
    r8 = v5263;

    // 0x180e2a74d: mov r15, rsi
    r15 = v4843;

    // 0x180e2a760: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3561;

    // 0x180e2a767: mov r11, rsi
    r11 = v5305;

    // 0x180e2a76a: xor r11, rdi
    r11 = v5303;

    // 0x180e2a771: mov rcx, r11
    rcx = v5316;

    // 0x180e2a778: mov r9, r11
    r9 = v5316;

    // 0x180e2a782: mov r14, qword ptr [rbp - 0x28]
    r14 = v3253;

    // 0x180e2a79e: imul rax, r8
    rax = t61;

    // 0x180e2a7b5: sub rdx, rax
    rdx = t62;

    // 0x180e2a7b8: imul rdx, rcx
    rdx = v5409;

    // 0x180e2a7bc: add rdx, rax
    rdx = t63;

    // 0x180e2a7bf: mov rcx, r9
    rcx = v5365;

    // 0x180e2a7c2: sub rcx, rdx
    rcx = t64;

    // 0x180e2a7cf: add rax, rcx
    rax = t65;

    // 0x180e2a7e4: mov r9, rsi
    r9 = v5305;

    // 0x180e2a7e7: mov r11, rsi
    r11 = v5305;

    // 0x180e2a7ea: xor r9, rdi
    r9 = v5464;

    // 0x180e2a7f1: mov rcx, r9
    rcx = v5477;

    // 0x180e2a7f8: mov r15, r9
    r15 = v5477;

    // 0x180e2a802: add rax, rdx
    rax = v5421;

    // 0x180e2a817: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2956;

    // 0x180e2a834: sub rdx, rax
    rdx = t66;

    // 0x180e2a83b: mov rcx, r15
    rcx = v5525;

    // 0x180e2a83e: sub rcx, rax
    rcx = t67;

    // 0x180e2a841: sub rcx, rdx
    rcx = v5581;

    // 0x180e2a84e: add rdi, rcx
    rdi = t68;

    // 0x180e2a855: mov rcx, r13
    rcx = v4907;

    // 0x180e2a861: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3858;

    // 0x180e2a87b: mov r9, r11
    r9 = v5468;

    // 0x180e2a87e: xor r9, r8
    r9 = v5652;

    // 0x180e2a885: mov rcx, r9
    rcx = v5663;

    // 0x180e2a88c: mov r10, r9
    r10 = v5663;

    // 0x180e2a8ad: add rcx, rax
    rcx = v5506;

    // 0x180e2a8b0: sub r10, rax
    r10 = t69;

    // 0x180e2a8b3: sub r10, rdx
    r10 = v5724;

    // 0x180e2a8b6: sub r10, rdi
    r10 = v5732;

    // 0x180e2a8c3: sub rax, rcx
    rax = t70;

    // 0x180e2a8d4: sub r10, rax
    r10 = v5740;

    // 0x180e2a8e1: add rdx, r10
    rdx = t71;

    // 0x180e2a8e4: add rcx, qword ptr [rbp - 0xb0]
    rcx = t72;

    // 0x180e2a8eb: add rcx, rax
    rcx = v5793;

    // 0x180e2a8f2: add rcx, rdx
    rcx = v5801;

    // 0x180e2a8ff: add rax, rcx
    rax = t73;

    // 0x180e2a902: add rax, 0x172d6
    rax = t74;

    // 0x180e2a908: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3630;

    // 0x180e2a91c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4450;

    // 0x180e2a939: add rax, qword ptr [rbp - 0x70]
    rax = v4325;

    // 0x180e2a944: mov r9, r14
    r9 = v5347;

    // 0x180e2a947: or r9, qword ptr [rbp - 0x20]
    r9 = v5389;

    // 0x180e2a94b: mov rax, r9
    rax = v5898;

    // 0x180e2a94e: imul rax, qword ptr [rbp - 8]
    rax = v4147;

    // 0x180e2a964: imul rax, rdx
    rax = t75;

    // 0x180e2a976: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4405;

    // 0x180e2a97a: imul rax, rcx
    rax = t76;

    // 0x180e2a985: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5263;

    // 0x180e2a989: mov rax, rbx
    rax = v5958;

    // 0x180e2a98c: imul rax, rcx
    rax = t77;

    // 0x180e2a990: mov rdi, rax
    rdi = v5962;

    // 0x180e2a9a8: imul r8, rcx
    r8 = t78;

    // 0x180e2a9ac: imul rcx, rax
    rcx = t79;

    // 0x180e2a9b0: add rcx, qword ptr [rbp - 0x30]
    rcx = t80;

    // 0x180e2a9be: imul rax, rdi
    rax = t81;

    // 0x180e2a9c2: add r8, rax
    r8 = t82;

    // 0x180e2a9cc: add rcx, rax
    rcx = t83;

    // 0x180e2a9dd: imul rax, qword ptr [rbp - 0x100]
    rax = t84;

    // 0x180e2a9fa: add rdx, rax
    rdx = v6045;

    // 0x180e2aa07: add rax, rdx
    rax = t85;

    // 0x180e2aa1e: add r15, rax
    r15 = v6093;

    // 0x180e2aa21: imul r8, r9
    r8 = v6005;

    // 0x180e2aa2c: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4081;

    // 0x180e2aa33: mov rdi, r12
    rdi = v4919;

    // 0x180e2aa36: sub r11, r12
    r11 = t86;

    // 0x180e2aa39: imul r11, rbx
    r11 = t87;

    // 0x180e2aa3d: add r11, r12
    r11 = t88;

    // 0x180e2aa4a: mov r10, qword ptr [rbp - 0x90]
    r10 = v4066;

    // 0x180e2aa55: sub r10, r11
    r10 = t89;

    // 0x180e2aa66: imul r10, r9
    r10 = v6150;

    // 0x180e2aa71: imul r15, r9
    r15 = v6095;

    // 0x180e2aa86: imul rax, r9
    rax = v6210;

    // 0x180e2aa91: mov r12, r9
    r12 = v5898;

    // 0x180e2aa94: mov rsi, r9
    rsi = v5898;

    // 0x180e2aaa1: imul r9, rax
    r9 = v6231;

    // 0x180e2aab9: mov r9, rbx
    r9 = v5958;

    // 0x180e2aabc: or r12, rbx
    r12 = t90;

    // 0x180e2aabf: mov rax, r12
    rax = v6257;

    // 0x180e2aac2: imul rax, qword ptr [rbp - 0xc0]
    rax = t91;

    // 0x180e2aace: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4111;

    // 0x180e2aad2: sub rbx, rax
    rbx = t92;

    // 0x180e2aad9: mov rax, qword ptr [rbp - 0x18]
    rax = v4793;

    // 0x180e2aadd: add rax, rbx
    rax = t93;

    // 0x180e2aae0: mov r14, qword ptr [rbp - 0xd0]
    r14 = v5552;

    // 0x180e2aafc: imul rax, qword ptr [rbp - 8]
    rax = t94;

    // 0x180e2ab01: add rax, qword ptr [rbp - 0x10]
    rax = t95;

    // 0x180e2ab0c: add rax, rdi
    rax = t96;

    // 0x180e2ab21: imul rax, qword ptr [rbp - 0xa0]
    rax = t97;

    // 0x180e2ab30: mov eax, eax
    rax = t98;

    // 0x180e2ab43: imul r13, rax
    r13 = t99;

    // 0x180e2ab51: mov rax, qword ptr [rbp - 0x88]
    rax = v4377;

    // 0x180e2ab58: imul rdi, rax
    rdi = t100;

    // 0x180e2ab5c: add rax, r13
    rax = t101;

    // 0x180e2ab63: imul r12, rax
    r12 = t102;

    // 0x180e2ab6b: sub r13, r12
    r13 = t103;

    // 0x180e2ab6e: add rdi, r13
    rdi = t104;

    // 0x180e2ab79: mov rax, qword ptr [rbp - 0x48]
    rax = v6024;

    // 0x180e2ab7d: sub rax, r8
    rax = t105;

    // 0x180e2ab88: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3561;

    // 0x180e2ab8f: mov rdi, rsi
    rdi = v6229;

    // 0x180e2abb2: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6072;

    // 0x180e2abb6: add rsi, rdi
    rsi = v6555;

    // 0x180e2abc1: sub rcx, r11
    rcx = t89;

    // 0x180e2abc4: sub rcx, r10
    rcx = t106;

    // 0x180e2abff: mov rbx, r9
    rbx = v6255;

    // 0x180e2ac02: imul r15, r9
    r15 = t107;

    // 0x180e2ac10: add rsi, r15
    rsi = t108;

    // 0x180e2ac13: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5389;

    // 0x180e2ac17: imul rsi, rdx
    rsi = v6661;

    // 0x180e2ac22: sub r15, rsi
    r15 = t109;

    // 0x180e2ac2f: add rdi, r15
    rdi = t110;

    // 0x180e2ac32: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5347;

    // 0x180e2ac41: sub r15, rdi
    r15 = v6686;

    // 0x180e2ac4e: add rdi, r15
    rdi = t111;

    // 0x180e2ac59: or r14, rdx
    r14 = v6669;

    // 0x180e2ac5c: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3951;

    // 0x180e2ac63: mov rdx, rcx
    rdx = v6761;

    // 0x180e2ac66: or rdx, rsi
    rdx = v6704;

    // 0x180e2ac69: or rdx, r14
    rdx = v6754;

    // 0x180e2ac6c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2807;

    // 0x180e2ac7c: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4390;

    // 0x180e2ac83: and esi, r9d
    rsi = t112;

    // 0x180e2ac90: imul rdi, r9
    rdi = t113;

    // 0x180e2acb9: mov eax, edi
    rax = t114;

    // 0x180e2acc2: add rdi, r10
    rdi = v6808;

    // 0x180e2acc5: imul rdi, rbx
    rdi = t115;

    // 0x180e2acc9: sub r10, rdi
    r10 = t116;

    // 0x180e2accc: mov rax, r9
    rax = v6796;

    // 0x180e2accf: add r9, r10
    r9 = t117;

    // 0x180e2acd2: imul r9, rdx
    r9 = v6889;

    // 0x180e2acdd: mov r12, qword ptr [rbp - 0xe0]
    r12 = v4027;

    // 0x180e2ace4: imul rdx, r12
    rdx = v6912;

    // 0x180e2acf2: imul r12, r9
    r12 = t118;

    // 0x180e2acf6: add rsi, r12
    rsi = t119;

    // 0x180e2acfd: imul r8, rdx
    r8 = t120;

    // 0x180e2ad12: imul rdx, r9
    rdx = t121;

    // 0x180e2ad16: add rdx, rsi
    rdx = t122;

    // 0x180e2ad19: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6266;

    // 0x180e2ad1d: mov r9, qword ptr [rbp - 0x18]
    r9 = v6314;

    // 0x180e2ad21: add rsi, r9
    rsi = v6963;

    // 0x180e2ad24: mov r12, qword ptr [rbp - 0xc0]
    r12 = v4128;

    // 0x180e2ad2b: sub r12, rsi
    r12 = t123;

    // 0x180e2ad2e: mov rsi, qword ptr [rbp - 8]
    rsi = v4147;

    // 0x180e2ad3c: imul rsi, r9
    rsi = t124;

    // 0x180e2ad40: mov r9, qword ptr [rbp - 0x10]
    r9 = v5924;

    // 0x180e2ad44: mov r11, qword ptr [rbp - 0x58]
    r11 = v6369;

    // 0x180e2ad48: sub r9, r11
    r9 = v6993;

    // 0x180e2ad4b: add r9, rsi
    r9 = t125;

    // 0x180e2ad58: mov r8, qword ptr [rbp - 0x40]
    r8 = v2807;

    // 0x180e2ad5f: add rsi, qword ptr [rbp - 0xc8]
    rsi = t126;

    // 0x180e2ad6e: sub rsi, r11
    rsi = v7024;

    // 0x180e2ad71: sub rsi, r9
    rsi = v7047;

    // 0x180e2ad7e: add rcx, rsi
    rcx = t127;

    // 0x180e2ad85: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4351;

    // 0x180e2adb3: add rsi, rcx
    rsi = v7103;

    // 0x180e2adb6: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6479;

    // 0x180e2adba: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6448;

    // 0x180e2adbe: add rcx, rbx
    rcx = v7123;

    // 0x180e2adc5: mov rcx, r8
    rcx = v7015;

    // 0x180e2add5: shr rax, cl
    rax = t128;

    // 0x180e2add8: add r13, rax
    r13 = t129;

    // 0x180e2addb: add r10, rax
    r10 = t130;

    // 0x180e2ade8: imul rax, qword ptr [rbp - 0xa0]
    rax = t131;

    // 0x180e2adf7: mov rax, qword ptr [rbp - 0x1d0]
    rax = v5525;

    // 0x180e2ae0c: sub rax, qword ptr [rbp - 0x88]
    rax = v7221;

    // 0x180e2ae20: mov rax, r14
    rax = v6754;

    // 0x180e2ae23: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5758;

    // 0x180e2ae2a: or rax, rcx
    rax = v7247;

    // 0x180e2ae2d: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5634;

    // 0x180e2ae34: mov r11, r9
    r11 = v7258;

    // 0x180e2ae37: or r11, rcx
    r11 = v7249;

    // 0x180e2ae3e: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3951;

    // 0x180e2ae45: mov rcx, r12
    rcx = v6977;

    // 0x180e2ae53: mov r12, qword ptr [rbp - 0x50]
    r12 = v6283;

    // 0x180e2ae57: add r12, qword ptr [rbp - 0x118]
    r12 = t132;

    // 0x180e2ae5e: sub r12, qword ptr [rbp - 0x18]
    r12 = v7294;

    // 0x180e2ae62: sub r12, rcx
    r12 = v7302;

    // 0x180e2ae6d: mov rcx, qword ptr [rbp - 8]
    rcx = v7065;

    // 0x180e2ae79: mov r12, qword ptr [rbp - 0x70]
    r12 = t133;

    // 0x180e2ae81: sub r13, rbx
    r13 = v7178;

    // 0x180e2ae84: sub r13, r12
    r13 = v7356;

    // 0x180e2ae87: imul r13, r11
    r13 = 0x0;

    // 0x180e2ae8b: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v6897;

    // 0x180e2ae92: sub r10, rbx
    r10 = t134;

    // 0x180e2ae99: or r11, r14
    r11 = v7273;

    // 0x180e2aea7: sub r15, qword ptr [rbp - 0x80]
    r15 = v6721;

    // 0x180e2aeb5: add rcx, r15
    rcx = t135;

    // 0x180e2aec0: or r14, r9
    r14 = v7258;

    // 0x180e2aec3: or rax, qword ptr [rbp - 0x28]
    rax = v7251;

    // 0x180e2aec7: or rax, r14
    rax = v7452;

    // 0x180e2aece: mov r8, qword ptr [rbp - 0x128]
    r8 = v7196;

    // 0x180e2aed5: imul r8, rax
    r8 = v7470;

    // 0x180e2aed9: or rax, qword ptr [rbp - 0x38]
    rax = t136;

    // 0x180e2aedd: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v5877;

    // 0x180e2aee4: imul r9, rax
    r9 = t137;

    // 0x180e2aee8: add r9, qword ptr [rbp - 0xd8]
    r9 = v7485;

    // 0x180e2aeef: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3630;

    // 0x180e2aefa: mov r9, qword ptr [rbp - 0x130]
    r9 = v6934;

    // 0x180e2af01: add r9, qword ptr [rbp - 0x1e0]
    r9 = t138;

    // 0x180e2af08: add rdx, r9
    rdx = v7512;

    // 0x180e2af21: mov r9, qword ptr [rbp - 0x78]
    r9 = v6266;

    // 0x180e2af25: add r9, rdx
    r9 = v7545;

    // 0x180e2af28: add r9, qword ptr [rbp - 0x18]
    r9 = v7547;

    // 0x180e2af2c: add r9, qword ptr [rbp - 0xc0]
    r9 = v7555;

    // 0x180e2af33: add r9, qword ptr [rbp - 0x50]
    r9 = v7563;

    // 0x180e2af3b: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v5907;

    // 0x180e2af4c: imul rdx, r9
    rdx = t139;

    // 0x180e2af50: add rdx, qword ptr [rbp - 0x1f0]
    rdx = t140;

    // 0x180e2af57: add rdx, qword ptr [rbp - 0x58]
    rdx = v7598;

    // 0x180e2af5b: add rdx, qword ptr [rbp - 0x10]
    rdx = v7606;

    // 0x180e2af5f: add rdx, qword ptr [rbp - 8]
    rdx = v7614;

    // 0x180e2af8e: add r9, rdx
    r9 = v7643;

    // 0x180e2af91: add rsi, r9
    rsi = v7653;

    // 0x180e2af94: mov r9, rcx
    r9 = v7497;

    // 0x180e2afa8: mov rcx, qword ptr [rbp - 0x138]
    rcx = v6854;

    // 0x180e2afaf: imul rdx, rcx
    rdx = t141;

    // 0x180e2afbd: imul rsi, rcx
    rsi = t142;

    // 0x180e2afc1: add rsi, qword ptr [rbp - 0x118]
    rsi = t143;

    // 0x180e2afc8: imul rsi, rax
    rsi = t144;

    // 0x180e2afcc: add rsi, rdx
    rsi = t145;

    // 0x180e2afe0: imul rdx, qword ptr [rbp - 0x208]
    rdx = t146;

    // 0x180e2afe8: mov rsi, qword ptr [rbp - 0x200]
    rsi = v4199;

    // 0x180e2afef: imul rsi, rax
    rsi = t147;

    // 0x180e2aff3: add rsi, rdx
    rsi = t148;

    // 0x180e2b007: imul rdx, qword ptr [rbp - 0x148]
    rdx = t149;

    // 0x180e2b00f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6448;

    // 0x180e2b013: add rcx, rdx
    rcx = t150;

    // 0x180e2b016: add rcx, qword ptr [rbp - 0x60]
    rcx = v7766;

    // 0x180e2b01a: add rcx, r12
    rcx = v7774;

    // 0x180e2b01d: add rcx, r13
    rcx = v7782;

    // 0x180e2b039: add rdi, rdx
    rdi = v6875;

    // 0x180e2b03c: add rdi, rbx
    rdi = t151;

    // 0x180e2b03f: add rdi, r10
    rdi = v7823;

    // 0x180e2b053: imul rdx, qword ptr [rbp - 0x218]
    rdx = t152;

    // 0x180e2b05b: imul rax, qword ptr [rbp - 0x210]
    rax = t153;

    // 0x180e2b063: add rax, rdx
    rax = t154;

    // 0x180e2b06d: mov al, byte ptr [rbp - 0xe0]
    rax = t155;

    // 0x180e2b073: not al
    rax = t156;

    // 0x180e2b07b: or rax, qword ptr [rbp - 0x1e8]
    rax = v4499;

    // 0x180e2b082: mov r10, qword ptr [rbp - 0x98]
    r10 = v5758;

    // 0x180e2b089: or rax, r10
    rax = v7892;

    // 0x180e2b08c: or rax, r14
    rax = v7901;

    // 0x180e2b099: imul rdx, rax
    rdx = v7915;

    // 0x180e2b0aa: imul rax, qword ptr [rbp - 0x100]
    rax = v4403;

    // 0x180e2b0c3: imul rax, qword ptr [rbp - 0x1b0]
    rax = t157;

    // 0x180e2b0cb: add rax, qword ptr [rbp - 0x1b8]
    rax = t158;

    // 0x180e2b0d2: mov rdx, qword ptr [rbp - 0x150]
    rdx = v6103;

    // 0x180e2b0d9: add rax, rdx
    rax = t159;

    // 0x180e2b0dc: mov rcx, qword ptr [rbp - 0x198]
    rcx = v6005;

    // 0x180e2b0e3: sub rcx, rdx
    rcx = t160;

    // 0x180e2b0e6: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6504;

    // 0x180e2b0ea: add rax, rdx
    rax = v7962;

    // 0x180e2b0ed: sub rcx, rdx
    rcx = v7972;

    // 0x180e2b0f4: add rcx, rax
    rcx = v7982;

    // 0x180e2b108: mov rdx, qword ptr [rbp - 0x158]
    rdx = v6523;

    // 0x180e2b113: add rdx, qword ptr [rbp - 0xd0]
    rdx = v6819;

    // 0x180e2b11a: mov rax, qword ptr [rbp - 0xa8]
    rax = v3561;

    // 0x180e2b125: add rax, qword ptr [rbp - 0x160]
    rax = v6540;

    // 0x180e2b12c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6565;

    // 0x180e2b130: add rdx, rcx
    rdx = v8051;

    // 0x180e2b133: sub rax, rcx
    rax = v8043;

    // 0x180e2b13a: add rax, rdx
    rax = v8053;

    // 0x180e2b144: add r8, qword ptr [rbp - 0x188]
    r8 = t161;

    // 0x180e2b152: mov rax, qword ptr [rbp - 0x220]
    rax = v4261;

    // 0x180e2b159: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4433;

    // 0x180e2b163: mov rsi, qword ptr [rbp - 0x230]
    rsi = v4282;

    // 0x180e2b16e: add rdx, rsi
    rdx = v8122;

    // 0x180e2b171: add rdx, qword ptr [rbp - 0x228]
    rdx = v4463;

    // 0x180e2b186: mov rax, qword ptr [rbp - 0x1a8]
    rax = v6150;

    // 0x180e2b18d: mov rcx, qword ptr [rbp - 0x178]
    rcx = v6180;

    // 0x180e2b194: sub rax, rcx
    rax = t162;

    // 0x180e2b197: mov rdx, qword ptr [rbp - 0x170]
    rdx = v6596;

    // 0x180e2b19e: sub rax, rdx
    rax = v8168;

    // 0x180e2b1a5: add rcx, qword ptr [rbp - 0xf0]
    rcx = t163;

    // 0x180e2b1ac: add rcx, rdx
    rcx = v8190;

    // 0x180e2b1af: add rcx, rax
    rcx = v8198;

    // 0x180e2b1b9: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6621;

    // 0x180e2b1c0: add rcx, qword ptr [rbp - 0x90]
    rcx = v6195;

    // 0x180e2b1d4: add rax, qword ptr [rbp - 0xa0]
    rax = v7397;

    // 0x180e2b1e2: mov rax, qword ptr [rbp - 0x1a0]
    rax = v6212;

    // 0x180e2b1f6: add rax, qword ptr [rbp - 0x190]
    rax = v6636;

    // 0x180e2b204: mov r12, r9
    r12 = v7669;

    // 0x180e2b211: mov rsi, qword ptr [rbp - 0x238]
    rsi = v4338;

    // 0x180e2b21b: imul rax, qword ptr [rbp - 0x20]
    rax = v8301;

    // 0x180e2b220: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v5365;

    // 0x180e2b250: add rdx, rcx
    rdx = v8347;

    // 0x180e2b264: imul rax, qword ptr [rbp - 0x38]
    rax = t164;

    // 0x180e2b269: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7430;

    // 0x180e2b26d: sub r15, rdi
    r15 = v7412;

    // 0x180e2b27a: add rcx, r15
    rcx = t165;

    // 0x180e2b281: sub r15, rcx
    r15 = v8382;

    // 0x180e2b28e: add rdx, r15
    rdx = t166;

    // 0x180e2b291: add rax, rsi
    rax = t167;

    // 0x180e2b294: add rax, qword ptr [rbp - 0x180]
    rax = t168;

    // 0x180e2b29b: add rax, qword ptr [rbp - 0x168]
    rax = v8430;

    // 0x180e2b2a2: add rax, qword ptr [r9]
    rax = t169;

    // 0x180e2b2a5: imul rdx, qword ptr [rbp - 0xb8]
    rdx = 0x0;

    // 0x180e2b2ad: add rax, qword ptr [rbp - 0x80]
    rax = v8446;

    // 0x180e2b2b1: add rax, rdi
    rax = v8458;

    // 0x180e2b2b4: add rax, rcx
    rax = v8466;

    // 0x180e2b2c1: add rcx, rax
    rcx = t170;

    // 0x180e2b2c4: add rcx, rdx
    rcx = v8484;

    // 0x180e2b2ce: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803bf61a: mov rbp, qword ptr [r12 + 0x1a8]
    rbp = v8355;

    // 0x1803bf622: movups xmm0, xmmword ptr [r12 + 0x198]
    zmm0 = 0x0;

    // 0x1803b0ccc: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xc;
    *(uint64_t*)0x7fff001fee38 = 0x1803b0cd1;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t171;
    *(uint8_t*)0x7fff001fee4e = t172;
    *(uint8_t*)0x7fff001fee4d = t173;
    *(uint8_t*)0x7fff001fee4c = t174;
    *(uint8_t*)0x7fff001fee4b = t175;
    *(uint8_t*)0x7fff001fee4a = t176;
    *(uint8_t*)0x7fff001fee49 = t177;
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
    *(uint8_t*)0x7fff001fee7f = t178;
    *(uint8_t*)0x7fff001fee7e = t179;
    *(uint8_t*)0x7fff001fee7d = t180;
    *(uint8_t*)0x7fff001fee7c = t181;
    *(uint8_t*)0x7fff001fee7b = t182;
    *(uint8_t*)0x7fff001fee7a = t183;
    *(uint8_t*)0x7fff001fee79 = t184;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t185;
    *(uint8_t*)0x7fff001fee26 = t186;
    *(uint8_t*)0x7fff001fee25 = t187;
    *(uint8_t*)0x7fff001fee24 = t188;
    *(uint8_t*)0x7fff001fee23 = t189;
    *(uint8_t*)0x7fff001fee22 = t190;
    *(uint8_t*)0x7fff001fee21 = t191;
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
    *(uint8_t*)0x7fff001feebf = t192;
    *(uint8_t*)0x7fff001feebe = t193;
    *(uint8_t*)0x7fff001feebd = t194;
    *(uint8_t*)0x7fff001feebc = t195;
    *(uint8_t*)0x7fff001feebb = t196;
    *(uint8_t*)0x7fff001feeba = t197;
    *(uint8_t*)0x7fff001feeb9 = t198;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t199;
    *(uint8_t*)0x7fff001feec6 = t200;
    *(uint8_t*)0x7fff001feec5 = t201;
    *(uint8_t*)0x7fff001feec4 = t202;
    *(uint8_t*)0x7fff001feec3 = t203;
    *(uint8_t*)0x7fff001feec2 = t204;
    *(uint8_t*)0x7fff001feec1 = t205;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t206;
    *(uint8_t*)0x7fff001feee6 = t207;
    *(uint8_t*)0x7fff001feee5 = t208;
    *(uint8_t*)0x7fff001feee4 = t209;
    *(uint8_t*)0x7fff001feee3 = t210;
    *(uint8_t*)0x7fff001feee2 = t211;
    *(uint8_t*)0x7fff001feee1 = t212;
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
    *(uint8_t*)0x7fff001feeff = t213;
    *(uint8_t*)0x7fff001feefe = t214;
    *(uint8_t*)0x7fff001feefd = t215;
    *(uint8_t*)0x7fff001feefc = t216;
    *(uint8_t*)0x7fff001feefb = t217;
    *(uint8_t*)0x7fff001feefa = t218;
    *(uint8_t*)0x7fff001feef9 = t219;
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
    *(uint8_t*)0x7fff001fef0f = t220;
    *(uint8_t*)0x7fff001fef0e = t221;
    *(uint8_t*)0x7fff001fef0d = t222;
    *(uint8_t*)0x7fff001fef0c = t223;
    *(uint8_t*)0x7fff001fef0b = t224;
    *(uint8_t*)0x7fff001fef0a = t225;
    *(uint8_t*)0x7fff001fef09 = t226;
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
    *(uint8_t*)0x7fff001fef37 = t227;
    *(uint8_t*)0x7fff001fef36 = t228;
    *(uint8_t*)0x7fff001fef35 = t229;
    *(uint8_t*)0x7fff001fef34 = t230;
    *(uint8_t*)0x7fff001fef33 = t231;
    *(uint8_t*)0x7fff001fef32 = t232;
    *(uint8_t*)0x7fff001fef31 = t233;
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
    *(uint8_t*)0x7fff001fef67 = t234;
    *(uint8_t*)0x7fff001fef66 = t235;
    *(uint8_t*)0x7fff001fef65 = t236;
    *(uint8_t*)0x7fff001fef64 = t237;
    *(uint8_t*)0x7fff001fef63 = t238;
    *(uint8_t*)0x7fff001fef62 = t239;
    *(uint8_t*)0x7fff001fef61 = t240;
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
    *(uint8_t*)0x7fff001fef7f = t241;
    *(uint8_t*)0x7fff001fef7e = t242;
    *(uint8_t*)0x7fff001fef7d = t243;
    *(uint8_t*)0x7fff001fef7c = t244;
    *(uint8_t*)0x7fff001fef7b = t245;
    *(uint8_t*)0x7fff001fef7a = t246;
    *(uint8_t*)0x7fff001fef79 = t247;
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
    *(uint8_t*)0x7fff001fefbf = t248;
    *(uint8_t*)0x7fff001fefbe = t249;
    *(uint8_t*)0x7fff001fefbd = t250;
    *(uint8_t*)0x7fff001fefbc = t251;
    *(uint8_t*)0x7fff001fefbb = t252;
    *(uint8_t*)0x7fff001fefba = t253;
    *(uint8_t*)0x7fff001fefb9 = t254;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b0cdb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180222b7a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180222b8b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e29eb3: push rbp
    *(uint8_t*)0x7fff001fee37 = t248;
    *(uint8_t*)0x7fff001fee36 = t249;
    *(uint8_t*)0x7fff001fee35 = t250;
    *(uint8_t*)0x7fff001fee34 = t251;
    *(uint8_t*)0x7fff001fee33 = t252;
    *(uint8_t*)0x7fff001fee32 = t253;
    *(uint8_t*)0x7fff001fee31 = t254;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e29ec6: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x180e29ef4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x106c05a17f1b3c8a;

    // 0x180e29f22: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2879;

    // 0x180e29f32: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x180e29f36: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc7c4064753bc8e72;

    // 0x180e29f3c: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2926;

    // 0x180e29f4d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe5073c0f2c6e315e;

    // 0x180e29fbe: cmp r8, rax
    *(bytes<0>*)<sym> = 0xa04f5bb3adc5f382;

    // 0x180e29fc4: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x180e29ff3: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3047;

    // 0x180e2a007: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x265802a8a522e69d;

    // 0x180e2a049: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xd03f35fb1b29da11;

    // 0x180e2a04f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3253;

    // 0x180e2a0f0: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3317;

    // 0x180e2a146: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfe94f7aadb7f0847;

    // 0x180e2a1b8: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x969994f9bf0d8110;

    // 0x180e2a1cc: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3561;

    // 0x180e2a1f5: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3648;

    // 0x180e2a203: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xdd252ea99696888b;

    // 0x180e2a244: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2b9805eba1f94d87;

    // 0x180e2a24d: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3858;

    // 0x180e2a261: mov qword ptr [rbp - 0xd8], r13
    *(uint64_t*)0x7fff001fed58 = v2956;

    // 0x180e2a28f: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3951;

    // 0x180e2a2c8: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t255;
    *(uint8_t*)0x7fff001fed56 = t256;
    *(uint8_t*)0x7fff001fed55 = t257;
    *(uint8_t*)0x7fff001fed54 = t258;
    *(uint8_t*)0x7fff001fed53 = t259;
    *(uint8_t*)0x7fff001fed52 = t260;
    *(uint8_t*)0x7fff001fed51 = t261;
    *(uint64_t*)0x7fff001fed50 = v4027;

    // 0x180e2a2e3: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = t262;
    *(uint8_t*)0x7fff001fec56 = t263;
    *(uint8_t*)0x7fff001fec55 = t264;
    *(uint8_t*)0x7fff001fec54 = t265;
    *(uint8_t*)0x7fff001fec53 = t266;
    *(uint8_t*)0x7fff001fec52 = t267;
    *(uint8_t*)0x7fff001fec51 = t268;
    *(uint64_t*)0x7fff001fec50 = v4049;

    // 0x180e2a2f1: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4066;

    // 0x180e2a306: mov qword ptr [rbp - 0xf0], rbx
    *(uint64_t*)0x7fff001fed40 = v4081;

    // 0x180e2a30f: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v4096;

    // 0x180e2a324: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v4111;

    // 0x180e2a32f: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t269;
    *(uint8_t*)0x7fff001fed76 = t270;
    *(uint8_t*)0x7fff001fed75 = t271;
    *(uint8_t*)0x7fff001fed74 = t272;
    *(uint8_t*)0x7fff001fed73 = t273;
    *(uint8_t*)0x7fff001fed72 = t274;
    *(uint8_t*)0x7fff001fed71 = t275;
    *(uint64_t*)0x7fff001fed70 = v4128;

    // 0x180e2a33d: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t276;
    *(uint8_t*)0x7fff001fee2e = t277;
    *(uint8_t*)0x7fff001fee2d = t278;
    *(uint8_t*)0x7fff001fee2c = t279;
    *(uint8_t*)0x7fff001fee2b = t280;
    *(uint8_t*)0x7fff001fee2a = t281;
    *(uint8_t*)0x7fff001fee29 = t282;
    *(uint64_t*)0x7fff001fee28 = v4147;

    // 0x180e2a353: mov qword ptr [rbp - 0x1f0], rbx
    *(uint8_t*)0x7fff001fec47 = t283;
    *(uint8_t*)0x7fff001fec46 = t284;
    *(uint8_t*)0x7fff001fec45 = t285;
    *(uint8_t*)0x7fff001fec44 = t286;
    *(uint8_t*)0x7fff001fec43 = t287;
    *(uint8_t*)0x7fff001fec42 = t288;
    *(uint8_t*)0x7fff001fec41 = t289;
    *(uint64_t*)0x7fff001fec40 = v4164;

    // 0x180e2a35a: mov edi, edi
    *(bytes<0>*)<sym> = t290;

    // 0x180e2a35c: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = t291;
    *(uint8_t*)0x7fff001fec2e = t292;
    *(uint8_t*)0x7fff001fec2d = t293;
    *(uint8_t*)0x7fff001fec2c = t294;
    *(uint8_t*)0x7fff001fec2b = t295;
    *(uint8_t*)0x7fff001fec2a = t296;
    *(uint8_t*)0x7fff001fec29 = t297;
    *(uint64_t*)0x7fff001fec28 = v4180;

    // 0x180e2a378: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = t298;
    *(uint8_t*)0x7fff001fec36 = t299;
    *(uint8_t*)0x7fff001fec35 = t300;
    *(uint8_t*)0x7fff001fec34 = t301;
    *(uint8_t*)0x7fff001fec33 = t302;
    *(uint8_t*)0x7fff001fec32 = t303;
    *(uint8_t*)0x7fff001fec31 = t304;
    *(uint64_t*)0x7fff001fec30 = v4199;

    // 0x180e2a37f: mov ecx, ebx
    *(bytes<0>*)<sym> = t305;

    // 0x180e2a381: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = t306;
    *(uint8_t*)0x7fff001fec1e = t307;
    *(uint8_t*)0x7fff001fec1d = t308;
    *(uint8_t*)0x7fff001fec1c = t309;
    *(uint8_t*)0x7fff001fec1b = t287;
    *(uint8_t*)0x7fff001fec1a = t288;
    *(uint8_t*)0x7fff001fec19 = t289;
    *(uint64_t*)0x7fff001fec18 = v4219;

    // 0x180e2a39d: mov qword ptr [rbp - 0x210], rdi
    *(uint8_t*)0x7fff001fec27 = t310;
    *(uint8_t*)0x7fff001fec26 = t311;
    *(uint8_t*)0x7fff001fec25 = t312;
    *(uint8_t*)0x7fff001fec24 = t313;
    *(uint8_t*)0x7fff001fec23 = t314;
    *(uint8_t*)0x7fff001fec22 = t315;
    *(uint8_t*)0x7fff001fec21 = t316;
    *(uint64_t*)0x7fff001fec20 = v4238;

    // 0x180e2a3b4: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v4261;

    // 0x180e2a3c8: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v4282;

    // 0x180e2a3cf: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v3630;

    // 0x180e2a3d9: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x46;
    *(uint8_t*)0x7fff001fed86 = 0x9f;
    *(uint8_t*)0x7fff001fed85 = 0xc7;
    *(uint8_t*)0x7fff001fed84 = 0xee;
    *(uint8_t*)0x7fff001fed83 = 0xfd;
    *(uint8_t*)0x7fff001fed82 = 0xf1;
    *(uint8_t*)0x7fff001fed81 = 0x3b;
    *(uint64_t*)0x7fff001fed80 = v4312;

    // 0x180e2a3e4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t317;
    *(uint8_t*)0x7fff001fedc6 = t318;
    *(uint8_t*)0x7fff001fedc5 = t319;
    *(uint8_t*)0x7fff001fedc4 = t320;
    *(uint8_t*)0x7fff001fedc3 = t321;
    *(uint8_t*)0x7fff001fedc2 = t322;
    *(uint8_t*)0x7fff001fedc1 = t323;
    *(uint64_t*)0x7fff001fedc0 = v4325;

    // 0x180e2a3ec: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x1;
    *(uint8_t*)0x7fff001febfb = 0x7f;
    *(uint8_t*)0x7fff001febfa = 0xff;
    *(uint8_t*)0x7fff001febf9 = 0xb6;
    *(uint64_t*)0x7fff001febf8 = v4338;

    // 0x180e2a3fa: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4351;

    // 0x180e2a408: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t324;
    *(uint8_t*)0x7fff001fed1e = t325;
    *(uint8_t*)0x7fff001fed1d = t326;
    *(uint8_t*)0x7fff001fed1c = t327;
    *(uint8_t*)0x7fff001fed1b = t328;
    *(uint8_t*)0x7fff001fed1a = t329;
    *(uint8_t*)0x7fff001fed19 = t330;
    *(uint64_t*)0x7fff001fed18 = v4364;

    // 0x180e2a416: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t331;
    *(uint8_t*)0x7fff001fedae = t332;
    *(uint8_t*)0x7fff001fedad = t333;
    *(uint8_t*)0x7fff001fedac = t334;
    *(uint8_t*)0x7fff001fedab = t335;
    *(uint8_t*)0x7fff001fedaa = t336;
    *(uint8_t*)0x7fff001feda9 = t337;
    *(uint64_t*)0x7fff001feda8 = v4377;

    // 0x180e2a424: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t338;
    *(uint8_t*)0x7fff001fed3e = t339;
    *(uint8_t*)0x7fff001fed3d = t340;
    *(uint8_t*)0x7fff001fed3c = t341;
    *(uint8_t*)0x7fff001fed3b = t342;
    *(uint8_t*)0x7fff001fed3a = t343;
    *(uint8_t*)0x7fff001fed39 = t344;
    *(uint64_t*)0x7fff001fed38 = v4390;

    // 0x180e2a439: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t345;
    *(uint8_t*)0x7fff001fedee = t346;
    *(uint8_t*)0x7fff001feded = t347;
    *(uint8_t*)0x7fff001fedec = t348;
    *(uint8_t*)0x7fff001fedeb = t349;
    *(uint8_t*)0x7fff001fedea = t350;
    *(uint8_t*)0x7fff001fede9 = t351;
    *(uint64_t*)0x7fff001fede8 = v4405;

    // 0x180e2a444: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t352;
    *(uint8_t*)0x7fff001fed96 = t353;
    *(uint8_t*)0x7fff001fed95 = t354;
    *(uint8_t*)0x7fff001fed94 = t355;
    *(uint8_t*)0x7fff001fed93 = t356;
    *(uint8_t*)0x7fff001fed92 = t357;
    *(uint8_t*)0x7fff001fed91 = t358;
    *(uint64_t*)0x7fff001fed90 = v4418;

    // 0x180e2a459: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4433;

    // 0x180e2a471: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4450;

    // 0x180e2a479: mov qword ptr [rbp - 0x228], rdx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v4463;

    // 0x180e2a497: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe5073c0f2c6e315d;

    // 0x180e2a4a3: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v4499;

    // 0x180e2a4e8: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t359;
    *(uint8_t*)0x7fff001fed36 = t360;
    *(uint8_t*)0x7fff001fed35 = t361;
    *(uint8_t*)0x7fff001fed34 = t362;
    *(uint8_t*)0x7fff001fed33 = t363;
    *(uint8_t*)0x7fff001fed32 = t364;
    *(uint8_t*)0x7fff001fed31 = t365;
    *(uint64_t*)0x7fff001fed30 = v4403;

    // 0x180e2a4ff: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001febf7 = t366;
    *(uint8_t*)0x7fff001febf6 = t367;
    *(uint8_t*)0x7fff001febf5 = t368;
    *(uint8_t*)0x7fff001febf4 = t369;
    *(uint8_t*)0x7fff001febf3 = t370;
    *(uint8_t*)0x7fff001febf2 = t371;
    *(uint8_t*)0x7fff001febf1 = t372;
    *(uint64_t*)0x7fff001febf0 = v4593;

    // 0x180e2a537: mov qword ptr [rdx + rcx], rbx
    *(uint8_t*)0x7fff001febf7 = t359;
    *(uint8_t*)0x7fff001febf6 = t360;
    *(uint8_t*)0x7fff001febf5 = t361;
    *(uint8_t*)0x7fff001febf4 = t362;
    *(uint8_t*)0x7fff001febf3 = t363;
    *(uint8_t*)0x7fff001febf2 = t364;
    *(uint8_t*)0x7fff001febf1 = t365;
    *(uint64_t*)0x7fff001febf0 = v4403;

    // 0x180e2a573: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t373;
    *(uint8_t*)0x7fff001fee06 = t374;
    *(uint8_t*)0x7fff001fee05 = t375;
    *(uint8_t*)0x7fff001fee04 = t376;
    *(uint8_t*)0x7fff001fee03 = t377;
    *(uint8_t*)0x7fff001fee02 = t378;
    *(uint8_t*)0x7fff001fee01 = t379;
    *(uint64_t*)0x7fff001fee00 = v4727;

    // 0x180e2a5b2: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t380;
    *(uint8_t*)0x7fff001fee1e = t381;
    *(uint8_t*)0x7fff001fee1d = t382;
    *(uint8_t*)0x7fff001fee1c = t383;
    *(uint8_t*)0x7fff001fee1b = t384;
    *(uint8_t*)0x7fff001fee1a = t385;
    *(uint8_t*)0x7fff001fee19 = t386;
    *(uint64_t*)0x7fff001fee18 = v4793;

    // 0x180e2a733: cmp r15, rcx
    *(bytes<0>*)<sym> = t387;

    // 0x180e2a73e: and ecx, edi
    *(bytes<0>*)<sym> = t388;

    // 0x180e2a743: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t389;
    *(uint8_t*)0x7fff001fedfe = t390;
    *(uint8_t*)0x7fff001fedfd = t391;
    *(uint8_t*)0x7fff001fedfc = t392;
    *(uint8_t*)0x7fff001fedfb = t393;
    *(uint8_t*)0x7fff001fedfa = t394;
    *(uint8_t*)0x7fff001fedf9 = t395;
    *(uint64_t*)0x7fff001fedf8 = v5263;

    // 0x180e2a797: mov qword ptr [rbp - 0x1d8], r9
    *(uint8_t*)0x7fff001fec5f = 0xdd;
    *(uint8_t*)0x7fff001fec5e = 0x41;
    *(uint8_t*)0x7fff001fec5d = 0xab;
    *(uint8_t*)0x7fff001fec5c = 0x2e;
    *(uint8_t*)0x7fff001fec5b = 0x6c;
    *(uint8_t*)0x7fff001fec5a = 0x5f;
    *(uint8_t*)0x7fff001fec59 = 0x48;
    *(uint64_t*)0x7fff001fec58 = v5365;

    // 0x180e2a7a7: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5389;

    // 0x180e2a7d6: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5347;

    // 0x180e2a810: mov qword ptr [rbp - 0x1d0], r15
    *(uint8_t*)0x7fff001fec67 = 0xf;
    *(uint8_t*)0x7fff001fec66 = 0x17;
    *(uint8_t*)0x7fff001fec65 = 0x34;
    *(uint8_t*)0x7fff001fec64 = 0x29;
    *(uint8_t*)0x7fff001fec63 = 0x60;
    *(uint8_t*)0x7fff001fec62 = 0xaa;
    *(uint8_t*)0x7fff001fec61 = 0xdc;
    *(uint64_t*)0x7fff001fec60 = v5525;

    // 0x180e2a823: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v5552;

    // 0x180e2a86a: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5634;

    // 0x180e2a8c9: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5758;

    // 0x180e2a90f: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = t396;
    *(uint8_t*)0x7fff001fee46 = t397;
    *(uint8_t*)0x7fff001fee45 = t398;
    *(uint8_t*)0x7fff001fee44 = t399;
    *(uint8_t*)0x7fff001fee43 = t400;
    *(uint8_t*)0x7fff001fee42 = t401;
    *(uint8_t*)0x7fff001fee41 = t402;
    *(uint64_t*)0x7fff001fee40 = v5831;

    // 0x180e2a924: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5856;

    // 0x180e2a93d: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = t403;
    *(uint8_t*)0x7fff001fec6e = t404;
    *(uint8_t*)0x7fff001fec6d = t405;
    *(uint8_t*)0x7fff001fec6c = t406;
    *(uint8_t*)0x7fff001fec6b = t407;
    *(uint8_t*)0x7fff001fec6a = t408;
    *(uint8_t*)0x7fff001fec69 = t409;
    *(uint64_t*)0x7fff001fec68 = v5877;

    // 0x180e2a953: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t410;
    *(uint8_t*)0x7fff001fec76 = t411;
    *(uint8_t*)0x7fff001fec75 = t412;
    *(uint8_t*)0x7fff001fec74 = t413;
    *(uint8_t*)0x7fff001fec73 = t414;
    *(uint8_t*)0x7fff001fec72 = t415;
    *(uint8_t*)0x7fff001fec71 = t416;
    *(uint64_t*)0x7fff001fec70 = v5907;

    // 0x180e2a968: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t417;
    *(uint8_t*)0x7fff001fee26 = t418;
    *(uint8_t*)0x7fff001fee25 = t419;
    *(uint8_t*)0x7fff001fee24 = t420;
    *(uint8_t*)0x7fff001fee23 = t421;
    *(uint8_t*)0x7fff001fee22 = t422;
    *(uint8_t*)0x7fff001fee21 = t423;
    *(uint64_t*)0x7fff001fee20 = v5924;

    // 0x180e2a97e: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t424;
    *(uint8_t*)0x7fff001fec7e = t425;
    *(uint8_t*)0x7fff001fec7d = t426;
    *(uint8_t*)0x7fff001fec7c = t427;
    *(uint8_t*)0x7fff001fec7b = t428;
    *(uint8_t*)0x7fff001fec7a = t429;
    *(uint8_t*)0x7fff001fec79 = t430;
    *(uint64_t*)0x7fff001fec78 = v5943;

    // 0x180e2a993: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t431;
    *(uint8_t*)0x7fff001fec86 = t432;
    *(uint8_t*)0x7fff001fec85 = t433;
    *(uint8_t*)0x7fff001fec84 = t434;
    *(uint8_t*)0x7fff001fec83 = t435;
    *(uint8_t*)0x7fff001fec82 = t436;
    *(uint8_t*)0x7fff001fec81 = t437;
    *(uint64_t*)0x7fff001fec80 = v5962;

    // 0x180e2a9c5: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = t438;
    *(uint8_t*)0x7fff001fec9e = t439;
    *(uint8_t*)0x7fff001fec9d = t440;
    *(uint8_t*)0x7fff001fec9c = t441;
    *(uint8_t*)0x7fff001fec9b = t442;
    *(uint8_t*)0x7fff001fec9a = t443;
    *(uint8_t*)0x7fff001fec99 = t444;
    *(uint64_t*)0x7fff001fec98 = v6005;

    // 0x180e2a9cf: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t445;
    *(uint8_t*)0x7fff001fedee = t446;
    *(uint8_t*)0x7fff001feded = t447;
    *(uint8_t*)0x7fff001fedec = t448;
    *(uint8_t*)0x7fff001fedeb = t449;
    *(uint8_t*)0x7fff001fedea = t450;
    *(uint8_t*)0x7fff001fede9 = t451;
    *(uint64_t*)0x7fff001fede8 = v6024;

    // 0x180e2aa0a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t452;
    *(uint8_t*)0x7fff001fee06 = t453;
    *(uint8_t*)0x7fff001fee05 = t454;
    *(uint8_t*)0x7fff001fee04 = t455;
    *(uint8_t*)0x7fff001fee03 = t456;
    *(uint8_t*)0x7fff001fee02 = t457;
    *(uint8_t*)0x7fff001fee01 = t458;
    *(uint64_t*)0x7fff001fee00 = v6072;

    // 0x180e2aa25: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t459;
    *(uint8_t*)0x7fff001fece6 = t460;
    *(uint8_t*)0x7fff001fece5 = t461;
    *(uint8_t*)0x7fff001fece4 = t462;
    *(uint8_t*)0x7fff001fece3 = t463;
    *(uint8_t*)0x7fff001fece2 = t464;
    *(uint8_t*)0x7fff001fece1 = t465;
    *(uint64_t*)0x7fff001fece0 = v6103;

    // 0x180e2aa58: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = t466;
    *(uint8_t*)0x7fff001fec8e = t467;
    *(uint8_t*)0x7fff001fec8d = t468;
    *(uint8_t*)0x7fff001fec8c = t469;
    *(uint8_t*)0x7fff001fec8b = t470;
    *(uint8_t*)0x7fff001fec8a = t471;
    *(uint8_t*)0x7fff001fec89 = t472;
    *(uint64_t*)0x7fff001fec88 = v6150;

    // 0x180e2aa5f: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t473;
    *(uint8_t*)0x7fff001fed46 = t474;
    *(uint8_t*)0x7fff001fed45 = t475;
    *(uint8_t*)0x7fff001fed44 = t476;
    *(uint8_t*)0x7fff001fed43 = t477;
    *(uint8_t*)0x7fff001fed42 = t478;
    *(uint8_t*)0x7fff001fed41 = t479;
    *(uint64_t*)0x7fff001fed40 = v6134;

    // 0x180e2aa6a: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = t480;
    *(uint8_t*)0x7fff001fecbe = t481;
    *(uint8_t*)0x7fff001fecbd = t482;
    *(uint8_t*)0x7fff001fecbc = t483;
    *(uint8_t*)0x7fff001fecbb = t484;
    *(uint8_t*)0x7fff001fecba = t485;
    *(uint8_t*)0x7fff001fecb9 = t486;
    *(uint64_t*)0x7fff001fecb8 = v6180;

    // 0x180e2aa75: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0xa1;
    *(uint8_t*)0x7fff001feda6 = 0xc1;
    *(uint8_t*)0x7fff001feda5 = 0x6f;
    *(uint8_t*)0x7fff001feda4 = 0xec;
    *(uint8_t*)0x7fff001feda3 = 0x41;
    *(uint8_t*)0x7fff001feda2 = 0xa;
    *(uint8_t*)0x7fff001feda1 = 0x29;
    *(uint64_t*)0x7fff001feda0 = v6195;

    // 0x180e2aa8a: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0xc9;
    *(uint8_t*)0x7fff001fec96 = 0xf0;
    *(uint8_t*)0x7fff001fec95 = 0x1e;
    *(uint8_t*)0x7fff001fec94 = 0xe8;
    *(uint8_t*)0x7fff001fec93 = 0x63;
    *(uint8_t*)0x7fff001fec92 = 0xf;
    *(uint8_t*)0x7fff001fec91 = 0x8c;
    *(uint64_t*)0x7fff001fec90 = v6212;

    // 0x180e2aaca: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t487;
    *(uint8_t*)0x7fff001fedbe = t488;
    *(uint8_t*)0x7fff001fedbd = t489;
    *(uint8_t*)0x7fff001fedbc = t490;
    *(uint8_t*)0x7fff001fedbb = t491;
    *(uint8_t*)0x7fff001fedba = t492;
    *(uint8_t*)0x7fff001fedb9 = t493;
    *(uint64_t*)0x7fff001fedb8 = v6266;

    // 0x180e2aad5: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t494;
    *(uint8_t*)0x7fff001fede6 = t495;
    *(uint8_t*)0x7fff001fede5 = t496;
    *(uint8_t*)0x7fff001fede4 = t497;
    *(uint8_t*)0x7fff001fede3 = t498;
    *(uint8_t*)0x7fff001fede2 = t499;
    *(uint8_t*)0x7fff001fede1 = t500;
    *(uint64_t*)0x7fff001fede0 = v6283;

    // 0x180e2aaeb: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6314;

    // 0x180e2ab05: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t501;
    *(uint8_t*)0x7fff001fed6e = t502;
    *(uint8_t*)0x7fff001fed6d = t503;
    *(uint8_t*)0x7fff001fed6c = t504;
    *(uint8_t*)0x7fff001fed6b = t505;
    *(uint8_t*)0x7fff001fed6a = t506;
    *(uint8_t*)0x7fff001fed69 = t507;
    *(uint64_t*)0x7fff001fed68 = v6342;

    // 0x180e2ab13: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6369;

    // 0x180e2ab29: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t508;
    *(uint8_t*)0x7fff001fecae = t509;
    *(uint8_t*)0x7fff001fecad = t510;
    *(uint8_t*)0x7fff001fecac = t511;
    *(uint8_t*)0x7fff001fecab = t512;
    *(uint8_t*)0x7fff001fecaa = t513;
    *(uint8_t*)0x7fff001feca9 = t514;
    *(uint64_t*)0x7fff001feca8 = v6386;

    // 0x180e2ab30: mov eax, eax
    *(bytes<0>*)<sym> = t515;

    // 0x180e2ab32: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t516;
    *(uint8_t*)0x7fff001fecee = t517;
    *(uint8_t*)0x7fff001feced = t518;
    *(uint8_t*)0x7fff001fecec = t519;
    *(uint8_t*)0x7fff001feceb = t512;
    *(uint8_t*)0x7fff001fecea = t513;
    *(uint8_t*)0x7fff001fece9 = t514;
    *(uint64_t*)0x7fff001fece8 = v6402;

    // 0x180e2ab5f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t520;
    *(uint8_t*)0x7fff001fedc6 = t521;
    *(uint8_t*)0x7fff001fedc5 = t522;
    *(uint8_t*)0x7fff001fedc4 = t523;
    *(uint8_t*)0x7fff001fedc3 = t524;
    *(uint8_t*)0x7fff001fedc2 = t525;
    *(uint8_t*)0x7fff001fedc1 = t526;
    *(uint64_t*)0x7fff001fedc0 = v6429;

    // 0x180e2ab67: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t527;
    *(uint8_t*)0x7fff001fedce = t528;
    *(uint8_t*)0x7fff001fedcd = t529;
    *(uint8_t*)0x7fff001fedcc = t530;
    *(uint8_t*)0x7fff001fedcb = t531;
    *(uint8_t*)0x7fff001fedca = t532;
    *(uint8_t*)0x7fff001fedc9 = t533;
    *(uint64_t*)0x7fff001fedc8 = v6448;

    // 0x180e2ab75: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6479;

    // 0x180e2ab84: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6504;

    // 0x180e2aba0: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v6523;

    // 0x180e2abab: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v6540;

    // 0x180e2abbd: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6565;

    // 0x180e2abcb: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v6596;

    // 0x180e2abe3: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6621;

    // 0x180e2abee: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v6636;

    // 0x180e2ac1b: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t534;
    *(uint8_t*)0x7fff001fecb6 = t535;
    *(uint8_t*)0x7fff001fecb5 = t536;
    *(uint8_t*)0x7fff001fecb4 = t537;
    *(uint8_t*)0x7fff001fecb3 = t538;
    *(uint8_t*)0x7fff001fecb2 = t539;
    *(uint8_t*)0x7fff001fecb1 = t540;
    *(uint64_t*)0x7fff001fecb0 = v6671;

    // 0x180e2ac3a: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6706;

    // 0x180e2ac55: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6739;

    // 0x180e2ac83: and esi, r9d
    *(bytes<0>*)<sym> = t541;

    // 0x180e2ac9b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6819;

    // 0x180e2aca4: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6834;

    // 0x180e2acb9: mov eax, edi
    *(bytes<0>*)<sym> = t542;

    // 0x180e2acbb: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t543;
    *(uint8_t*)0x7fff001fecfe = t544;
    *(uint8_t*)0x7fff001fecfd = t545;
    *(uint8_t*)0x7fff001fecfc = t546;
    *(uint8_t*)0x7fff001fecfb = t547;
    *(uint8_t*)0x7fff001fecfa = t548;
    *(uint8_t*)0x7fff001fecf9 = t549;
    *(uint64_t*)0x7fff001fecf8 = v6854;

    // 0x180e2acd6: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t550;
    *(uint8_t*)0x7fff001fed3e = t551;
    *(uint8_t*)0x7fff001fed3d = t552;
    *(uint8_t*)0x7fff001fed3c = t553;
    *(uint8_t*)0x7fff001fed3b = t554;
    *(uint8_t*)0x7fff001fed3a = t555;
    *(uint8_t*)0x7fff001fed39 = t556;
    *(uint64_t*)0x7fff001fed38 = v6897;

    // 0x180e2ad01: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t557;
    *(uint8_t*)0x7fff001fed06 = t558;
    *(uint8_t*)0x7fff001fed05 = t559;
    *(uint8_t*)0x7fff001fed04 = t560;
    *(uint8_t*)0x7fff001fed03 = t561;
    *(uint8_t*)0x7fff001fed02 = t562;
    *(uint8_t*)0x7fff001fed01 = t563;
    *(uint64_t*)0x7fff001fed00 = v6934;

    // 0x180e2ad6a: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7032;

    // 0x180e2ad81: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t564;
    *(uint8_t*)0x7fff001fee2e = t565;
    *(uint8_t*)0x7fff001fee2d = t566;
    *(uint8_t*)0x7fff001fee2c = t567;
    *(uint8_t*)0x7fff001fee2b = t568;
    *(uint8_t*)0x7fff001fee2a = t569;
    *(uint8_t*)0x7fff001fee29 = t570;
    *(uint64_t*)0x7fff001fee28 = v7065;

    // 0x180e2ad90: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7086;

    // 0x180e2adc1: sub qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t571;
    *(uint8_t*)0x7fff001fedc6 = t572;
    *(uint8_t*)0x7fff001fedc5 = t573;
    *(uint8_t*)0x7fff001fedc4 = t574;
    *(uint8_t*)0x7fff001fedc3 = t575;
    *(uint8_t*)0x7fff001fedc2 = t576;
    *(uint8_t*)0x7fff001fedc1 = t577;
    *(uint64_t*)0x7fff001fedc0 = t133;

    // 0x180e2adf0: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t578;
    *(uint8_t*)0x7fff001fed0e = t579;
    *(uint8_t*)0x7fff001fed0d = t580;
    *(uint8_t*)0x7fff001fed0c = t581;
    *(uint8_t*)0x7fff001fed0b = t582;
    *(uint8_t*)0x7fff001fed0a = t583;
    *(uint8_t*)0x7fff001fed09 = t584;
    *(uint64_t*)0x7fff001fed08 = v7196;

    // 0x180e2ae4c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7277;

    // 0x180e2ae69: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7318;

    // 0x180e2ae75: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7335;

    // 0x180e2aea0: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7397;

    // 0x180e2aebc: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7430;

    // 0x180e2aef6: mov qword ptr [rcx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t585;
    *(uint8_t*)0x7fff001fee4e = t586;
    *(uint8_t*)0x7fff001fee4d = t587;
    *(uint8_t*)0x7fff001fee4c = t588;
    *(uint8_t*)0x7fff001fee4b = t589;
    *(uint8_t*)0x7fff001fee4a = t590;
    *(uint8_t*)0x7fff001fee49 = t591;
    *(uint64_t*)0x7fff001fee48 = v7489;

    // 0x180e2af0b: mov qword ptr [rcx + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t592;
    *(uint8_t*)0x7fff001fee7e = t593;
    *(uint8_t*)0x7fff001fee7d = t594;
    *(uint8_t*)0x7fff001fee7c = t595;
    *(uint8_t*)0x7fff001fee7b = t596;
    *(uint8_t*)0x7fff001fee7a = t597;
    *(uint8_t*)0x7fff001fee79 = t598;
    *(uint64_t*)0x7fff001fee78 = v7520;

    // 0x180e2af37: mov qword ptr [rcx + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t599;
    *(uint8_t*)0x7fff001feebe = t600;
    *(uint8_t*)0x7fff001feebd = t601;
    *(uint8_t*)0x7fff001feebc = t602;
    *(uint8_t*)0x7fff001feebb = t603;
    *(uint8_t*)0x7fff001feeba = t604;
    *(uint8_t*)0x7fff001feeb9 = t605;
    *(uint64_t*)0x7fff001feeb8 = v7571;

    // 0x180e2af63: mov qword ptr [rcx + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t606;
    *(uint8_t*)0x7fff001feec6 = t607;
    *(uint8_t*)0x7fff001feec5 = t608;
    *(uint8_t*)0x7fff001feec4 = t609;
    *(uint8_t*)0x7fff001feec3 = t610;
    *(uint8_t*)0x7fff001feec2 = t611;
    *(uint8_t*)0x7fff001feec1 = t612;
    *(uint64_t*)0x7fff001feec0 = v7622;

    // 0x180e2af97: mov qword ptr [rcx + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7661;

    // 0x180e2afcf: mov qword ptr [r9 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t613;
    *(uint8_t*)0x7fff001feee6 = t614;
    *(uint8_t*)0x7fff001feee5 = t615;
    *(uint8_t*)0x7fff001feee4 = t616;
    *(uint8_t*)0x7fff001feee3 = t617;
    *(uint8_t*)0x7fff001feee2 = t618;
    *(uint8_t*)0x7fff001feee1 = t619;
    *(uint64_t*)0x7fff001feee0 = v7708;

    // 0x180e2aff6: mov qword ptr [r9 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t620;
    *(uint8_t*)0x7fff001feefe = t621;
    *(uint8_t*)0x7fff001feefd = t622;
    *(uint8_t*)0x7fff001feefc = t623;
    *(uint8_t*)0x7fff001feefb = t624;
    *(uint8_t*)0x7fff001feefa = t625;
    *(uint8_t*)0x7fff001feef9 = t626;
    *(uint64_t*)0x7fff001feef8 = v7739;

    // 0x180e2b020: mov qword ptr [r9 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t627;
    *(uint8_t*)0x7fff001fef0e = t628;
    *(uint8_t*)0x7fff001fef0d = t629;
    *(uint8_t*)0x7fff001fef0c = t630;
    *(uint8_t*)0x7fff001fef0b = t631;
    *(uint8_t*)0x7fff001fef0a = t632;
    *(uint8_t*)0x7fff001fef09 = t633;
    *(uint64_t*)0x7fff001fef08 = v7790;

    // 0x180e2b042: mov qword ptr [r9 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t634;
    *(uint8_t*)0x7fff001fef36 = t635;
    *(uint8_t*)0x7fff001fef35 = t636;
    *(uint8_t*)0x7fff001fef34 = t637;
    *(uint8_t*)0x7fff001fef33 = t638;
    *(uint8_t*)0x7fff001fef32 = t639;
    *(uint8_t*)0x7fff001fef31 = t640;
    *(uint64_t*)0x7fff001fef30 = v7831;

    // 0x180e2b066: mov qword ptr [r9 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t641;
    *(uint8_t*)0x7fff001fef3e = t642;
    *(uint8_t*)0x7fff001fef3d = t643;
    *(uint8_t*)0x7fff001fef3c = t644;
    *(uint8_t*)0x7fff001fef3b = t645;
    *(uint8_t*)0x7fff001fef3a = t646;
    *(uint8_t*)0x7fff001fef39 = t647;
    *(uint64_t*)0x7fff001fef38 = v7860;

    // 0x180e2b0b2: mov qword ptr [r9 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t648;
    *(uint8_t*)0x7fff001fef66 = t649;
    *(uint8_t*)0x7fff001fef65 = t650;
    *(uint8_t*)0x7fff001fef64 = t651;
    *(uint8_t*)0x7fff001fef63 = t652;
    *(uint8_t*)0x7fff001fef62 = t653;
    *(uint8_t*)0x7fff001fef61 = t654;
    *(uint64_t*)0x7fff001fef60 = v7931;

    // 0x180e2b0f7: mov qword ptr [r9 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t655;
    *(uint8_t*)0x7fff001fef7e = t656;
    *(uint8_t*)0x7fff001fef7d = t657;
    *(uint8_t*)0x7fff001fef7c = t658;
    *(uint8_t*)0x7fff001fef7b = t659;
    *(uint8_t*)0x7fff001fef7a = t660;
    *(uint8_t*)0x7fff001fef79 = t661;
    *(uint64_t*)0x7fff001fef78 = v8002;

    // 0x180e2b13d: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8073;

    // 0x180e2b14b: mov qword ptr [r9 + 0x178], r8
    *(uint8_t*)0x7fff001fefbf = t662;
    *(uint8_t*)0x7fff001fefbe = t663;
    *(uint8_t*)0x7fff001fefbd = t664;
    *(uint8_t*)0x7fff001fefbc = t665;
    *(uint8_t*)0x7fff001fefbb = t666;
    *(uint8_t*)0x7fff001fefba = t667;
    *(uint8_t*)0x7fff001fefb9 = t668;
    *(uint64_t*)0x7fff001fefb8 = v8092;

    // 0x180e2b178: mov qword ptr [r9 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v8134;

    // 0x180e2b17f: mov qword ptr [r9 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8115;

    // 0x180e2b1b2: mov qword ptr [r9 + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = t669;
    *(uint8_t*)0x7fff001fefd6 = t670;
    *(uint8_t*)0x7fff001fefd5 = t671;
    *(uint8_t*)0x7fff001fefd4 = t672;
    *(uint8_t*)0x7fff001fefd3 = t673;
    *(uint8_t*)0x7fff001fefd2 = t674;
    *(uint8_t*)0x7fff001fefd1 = t675;
    *(uint64_t*)0x7fff001fefd0 = v8206;

    // 0x180e2b1db: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v8245;

    // 0x180e2b1fd: mov qword ptr [r9 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v8276;

    // 0x180e2b253: mov qword ptr [r9 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3d;
    *(uint8_t*)0x7fff001fefe9 = 0xf4;
    *(uint64_t*)0x7fff001fefe8 = v8355;
```
