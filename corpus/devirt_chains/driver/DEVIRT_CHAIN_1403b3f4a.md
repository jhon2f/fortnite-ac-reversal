# Devirtualized pseudocode — chain driver_1403b3f4a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b3f4a` |
| seed | `0x584eb98f1d66c7c4` |
| insns_emulated | `4000` |
| expected_insns | `1614` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd257f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1555 |
| raw mem_writes | 6054 |
| stmts after lifting | 3115 |
| constant-only writes before fold | 1795 |
| constant-only writes after fold  | 1795 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 1174 |
| CSE duplicate RHS avoided | 48 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd257f2
```

## CSE common sub-expressions

```
    t1 = (v3023 + v3011)
    t2 = (v3011 + v2053)
    t3 = (v4402 ^ v4400)
    t4 = (v4406 * v4400)
    t5 = (v4417 >> 0x3c)
    t6 = (v4426 >> 0x20)
    t7 = (v4428 >> (zext<64>(extract<7:0>(v4419)) & 0x3f))
    t8 = (v4444 ^ v4442)
    t9 = (v4448 * v4442)
   t10 = (v4459 >> 0x3c)
   t11 = (v4468 >> 0x20)
   t12 = (v4470 >> (zext<64>(extract<7:0>(v4461)) & 0x3f))
   t13 = (v4435 ^ v4413)
   t14 = (v4484 * v4400)
   t15 = (v4477 ^ v4455)
   t16 = (v4495 * v4442)
   t17 = (v4502 ^ v4491)
   t18 = (v4513 ^ v4506)
   t19 = (v4524 ^ v4522)
   t20 = (v4526 * v4522)
   t21 = (v4537 >> 0x3c)
   t22 = (v4546 >> 0x20)
   t23 = (v4548 >> (zext<64>(extract<7:0>(v4539)) & 0x3f))
   t24 = (v4555 ^ v4533)
   t25 = (v4562 * v4522)
   t26 = (v4569 ^ v4491)
   t27 = (v4580 ^ v4573)
   t28 = (v4582 | v4515)
   t29 = concat(extract<63:8>(v4515), ((v4632 == 1) ? 0x1 : 0x0))
   t30 = (v4649 ^ v4636)
   t31 = (v4651 * v4636)
   t32 = (v4662 >> 0x3c)
   t33 = (v4671 >> 0x20)
   t34 = (v4673 >> (zext<64>(extract<7:0>(v4664)) & 0x3f))
   t35 = concat(extract<63:8>(v4515), 0x0)
   t36 = (v4680 ^ v4658)
   t37 = (v4694 * v4636)
   t38 = (v4701 ^ v4491)
   t39 = concat(0x0, ((v4720 == 1) ? 0x1 : 0x0))
   t40 = (v4750 ^ v4748)
   t41 = (v4752 * v4748)
   t42 = (v4763 >> 0x3c)
   t43 = (v4772 >> 0x20)
   t44 = (v4774 >> (zext<64>(extract<7:0>(v4765)) & 0x3f))
   t45 = (v4781 ^ v4759)
   t46 = (v4788 * v4748)
   t47 = (v4795 ^ v4491)
   t48 = (v4848 + v4827)
   t49 = (v4862 ^ v4860)
   t50 = (v4864 * v4860)
   t51 = (v4875 >> 0x3c)
   t52 = (v4884 >> 0x20)
   t53 = (v4886 >> (zext<64>(extract<7:0>(v4877)) & 0x3f))
   t54 = (v4893 ^ v4871)
   t55 = (v4909 ^ v4907)
   t56 = (v4911 * v4907)
   t57 = (v4922 >> 0x3c)
   t58 = (v4931 >> 0x20)
   t59 = (v4933 >> (zext<64>(extract<7:0>(v4924)) & 0x3f))
   t60 = (v4900 * v4860)
   t61 = (v4940 ^ v4918)
   t62 = (v4951 * v4907)
   t63 = (v4958 ^ v4947)
   t64 = (v4971 ^ v4969)
   t65 = (v4973 * v4969)
   t66 = (v4984 >> 0x3c)
   t67 = (v4993 >> 0x20)
   t68 = (v4995 >> (zext<64>(extract<7:0>(v4986)) & 0x3f))
   t69 = (v5009 ^ v4962)
   t70 = (v5002 ^ v4980)
   t71 = (v5018 * v4969)
   t72 = (v5025 ^ v4947)
   t73 = (v5036 ^ v5029)
   t74 = (v5038 | v5011)
   t75 = (v5054 ^ v5052)
   t76 = (v5056 * v5052)
   t77 = (v5067 >> 0x3c)
   t78 = (v5076 >> 0x20)
   t79 = (v5078 >> (zext<64>(extract<7:0>(v5069)) & 0x3f))
   t80 = (v5085 ^ v5063)
   t81 = (v5092 * v5052)
   t82 = (v5099 ^ v4947)
   t83 = (v5110 ^ v5103)
   t84 = (v5112 | v5045)
   t85 = concat(0x0, ((v5214 == 1) ? 0x1 : 0x0))
   t86 = (v4858 ^ v5330)
   t87 = (v5332 * v5330)
   t88 = (v5343 >> 0x3c)
   t89 = (v5352 >> 0x20)
   t90 = (v5354 >> (zext<64>(extract<7:0>(v5345)) & 0x3f))
   t91 = (v5361 ^ v5339)
   t92 = (v5392 * v5330)
   t93 = (v5399 ^ v4947)
   t94 = (v5444 + v5436)
   t95 = (v5240 - v5527)
   t96 = -(v5527)
   t97 = (v5587 - v5555)
   t98 = (v5529 - v5555)
   t99 = (v5555 + v5527)
  t100 = (v5735 + v5711)
  t101 = (v5963 + v5711)
  t102 = (v5995 - v5988)
  t103 = (v6005 + v5997)
  t104 = (v6017 + v6025)
  t105 = (v6048 * v6050)
  t106 = (v6081 * v6083)
  t107 = (v6197 + v6189)
  t108 = (v6707 + v6699)
  t109 = (v6806 - v6695)
  t110 = (v6821 + v6799)
  t111 = (v6829 - v6732)
  t112 = (v6853 + v6845)
  t113 = (v8719 ^ v8717)
  t114 = (v8721 * v8717)
  t115 = (v8732 >> 0x3c)
  t116 = (v8741 >> 0x20)
  t117 = (v8743 >> (zext<64>(extract<7:0>(v8734)) & 0x3f))
  t118 = (v8750 ^ v8728)
  t119 = (v8775 * v8717)
  t120 = (v8788 ^ v8786)
  t121 = (v8790 * v8786)
  t122 = (v8801 >> 0x3c)
  t123 = (v8810 >> 0x20)
  t124 = (v8812 >> (zext<64>(extract<7:0>(v8803)) & 0x3f))
  t125 = (v8819 ^ v8797)
  t126 = (v8826 * v8786)
  t127 = (v8833 ^ v8782)
  t128 = (v8844 ^ v8837)
  t129 = (v8855 ^ v8853)
  t130 = (v8857 * v8853)
  t131 = (v8868 >> 0x3c)
  t132 = (v8877 >> 0x20)
  t133 = (v8879 >> (zext<64>(extract<7:0>(v8870)) & 0x3f))
  t134 = (v8886 ^ v8864)
  t135 = (v8893 * v8853)
  t136 = (v8900 ^ v8782)
  t137 = (v8913 ^ v8911)
  t138 = (v8915 * v8911)
  t139 = (v8926 >> 0x3c)
  t140 = (v8935 >> 0x20)
  t141 = (v8937 >> (zext<64>(extract<7:0>(v8928)) & 0x3f))
  t142 = (v8951 ^ v8904)
  t143 = (v8953 | v8846)
  t144 = (v8944 ^ v8922)
  t145 = (v8967 * v8911)
  t146 = (v8974 ^ v8782)
  t147 = (v8985 ^ v8978)
  t148 = (v8987 | v8960)
  t149 = concat(0x0, ((v9048 == 1) ? 0x1 : 0x0))
  t150 = (v9056 ^ v9054)
  t151 = (v9058 * v9054)
  t152 = (v9069 >> 0x3c)
  t153 = (v9078 >> 0x20)
  t154 = (v9080 >> (zext<64>(extract<7:0>(v9071)) & 0x3f))
  t155 = (v9087 ^ v9065)
  t156 = (v9112 * v9054)
  t157 = (v9119 ^ v8782)
  t158 = (v9159 + v9151)
  t159 = (v9621 ^ v9619)
  t160 = (v9623 * v9619)
  t161 = (v9634 >> 0x3c)
  t162 = (v9643 >> 0x20)
  t163 = (v9645 >> (zext<64>(extract<7:0>(v9636)) & 0x3f))
  t164 = (v9652 ^ v9630)
  t165 = (v9668 ^ v9666)
  t166 = (v9670 * v9666)
  t167 = (v9681 >> 0x3c)
  t168 = (v9690 >> 0x20)
  t169 = (v9692 >> (zext<64>(extract<7:0>(v9683)) & 0x3f))
  t170 = (v9659 * v9619)
  t171 = (v9699 ^ v9677)
  t172 = (v9710 * v9666)
  t173 = (v9717 ^ v9706)
  t174 = (v9730 ^ v9728)
  t175 = (v9732 * v9728)
  t176 = (v9743 >> 0x3c)
  t177 = (v9752 >> 0x20)
  t178 = (v9754 >> (zext<64>(extract<7:0>(v9745)) & 0x3f))
  t179 = (v9768 ^ v9721)
  t180 = (v9761 ^ v9739)
  t181 = (v9777 * v9728)
  t182 = (v9784 ^ v9706)
  t183 = (v9795 ^ v9788)
  t184 = (v9797 | v9770)
  t185 = (v9813 ^ v9811)
  t186 = (v9815 * v9811)
  t187 = (v9826 >> 0x3c)
  t188 = (v9835 >> 0x20)
  t189 = (v9837 >> (zext<64>(extract<7:0>(v9828)) & 0x3f))
  t190 = (v9844 ^ v9822)
  t191 = (v9851 * v9811)
  t192 = (v9858 ^ v9706)
  t193 = (v9869 ^ v9862)
  t194 = (v9871 | v9804)
  t195 = concat(0x0, ((v9944 == 1) ? 0x1 : 0x0))
  t196 = (v8518 ^ v9948)
  t197 = (v9950 * v9948)
  t198 = (v9961 >> 0x3c)
  t199 = (v9970 >> 0x20)
  t200 = (v9972 >> (zext<64>(extract<7:0>(v9963)) & 0x3f))
  t201 = (v9979 ^ v9957)
  t202 = (v9993 * v9948)
  t203 = (v10000 ^ v9706)
  t204 = (v10043 + v10035)
  t205 = (v10321 - v10323)
  t206 = (v10337 - v10323)
  t207 = (v10418 & v10428)
  t208 = (v10407 >> 0x25)
  t209 = zext<?>(v10462)
  t210 = zext<?>(v10478)
  t211 = zext<?>(v10502)
  t212 = (v10503 << 0x25)
  t213 = (v10525 - v10518)
  t214 = (v10539 - v10518)
  t215 = (v9584 - v10831)
  t216 = (v10841 + v10833)
  t217 = (v10831 + v8479)
  t218 = (v10861 + v10859)
  t219 = (v11276 * v11274)
  t220 = (v11282 >> 0x20)
  t221 = (v11291 >> 0x3c)
  t222 = (v11284 >> (zext<64>(extract<7:0>(v11293)) & 0x3f))
  t223 = (v11300 ^ v11278)
  t224 = (v11309 * v11274)
  t225 = (v11316 ^ v11270)
  t226 = (v11341 * v11320)
  t227 = -(v11343)
  t228 = (v11359 * v11320)
  t229 = (v11365 ^ v11270)
  t230 = (v11367 ^ v11361)
  t231 = (v11381 * v11320)
  t232 = (v11387 - v11383)
  t233 = extract<63:56>(v2048)
  t234 = extract<55:48>(v2048)
  t235 = extract<47:40>(v2048)
  t236 = extract<39:32>(v2048)
  t237 = extract<31:24>(v2048)
  t238 = extract<23:16>(v2048)
  t239 = extract<15:8>(v2048)
  t240 = extract<63:56>(v2050)
  t241 = extract<55:48>(v2050)
  t242 = extract<47:40>(v2050)
  t243 = extract<39:32>(v2050)
  t244 = extract<31:24>(v2050)
  t245 = extract<23:16>(v2050)
  t246 = extract<15:8>(v2050)
  t247 = extract<63:56>(v2054)
  t248 = extract<55:48>(v2054)
  t249 = extract<47:40>(v2054)
  t250 = extract<39:32>(v2054)
  t251 = extract<31:24>(v2054)
  t252 = extract<23:16>(v2054)
  t253 = extract<15:8>(v2054)
  t254 = extract<63:56>(v2058)
  t255 = extract<55:48>(v2058)
  t256 = extract<47:40>(v2058)
  t257 = extract<39:32>(v2058)
  t258 = extract<31:24>(v2058)
  t259 = extract<23:16>(v2058)
  t260 = extract<15:8>(v2058)
  t261 = extract<63:56>(v2056)
  t262 = extract<55:48>(v2056)
  t263 = extract<47:40>(v2056)
  t264 = extract<39:32>(v2056)
  t265 = extract<31:24>(v2056)
  t266 = extract<23:16>(v2056)
  t267 = extract<15:8>(v2056)
  t268 = extract<63:56>(v2051)
  t269 = extract<55:48>(v2051)
  t270 = extract<47:40>(v2051)
  t271 = extract<39:32>(v2051)
  t272 = extract<31:24>(v2051)
  t273 = extract<23:16>(v2051)
  t274 = extract<15:8>(v2051)
  t275 = extract<63:56>(v2053)
  t276 = extract<55:48>(v2053)
  t277 = extract<47:40>(v2053)
  t278 = extract<39:32>(v2053)
  t279 = extract<31:24>(v2053)
  t280 = extract<23:16>(v2053)
  t281 = extract<15:8>(v2053)
  t282 = extract<63:56>(v2055)
  t283 = extract<55:48>(v2055)
  t284 = extract<47:40>(v2055)
  t285 = extract<39:32>(v2055)
  t286 = extract<31:24>(v2055)
  t287 = extract<23:16>(v2055)
  t288 = extract<15:8>(v2055)
  t289 = extract<63:56>(v2057)
  t290 = extract<55:48>(v2057)
  t291 = extract<47:40>(v2057)
  t292 = extract<39:32>(v2057)
  t293 = extract<31:24>(v2057)
  t294 = extract<23:16>(v2057)
  t295 = extract<15:8>(v2057)
  t296 = extract<63:56>(v2403)
  t297 = extract<55:48>(v2403)
  t298 = extract<47:40>(v2403)
  t299 = extract<39:32>(v2403)
  t300 = extract<31:24>(v2403)
  t301 = extract<23:16>(v2403)
  t302 = extract<15:8>(v2403)
  t303 = extract<63:56>(v2059)
  t304 = extract<55:48>(v2059)
  t305 = extract<47:40>(v2059)
  t306 = extract<39:32>(v2059)
  t307 = extract<31:24>(v2059)
  t308 = extract<23:16>(v2059)
  t309 = extract<15:8>(v2059)
  t310 = extract<63:56>(v2049)
  t311 = extract<55:48>(v2049)
  t312 = extract<47:40>(v2049)
  t313 = extract<39:32>(v2049)
  t314 = extract<31:24>(v2049)
  t315 = extract<23:16>(v2049)
  t316 = extract<15:8>(v2049)
  t317 = extract<63:56>(v3025)
  t318 = extract<55:48>(v3025)
  t319 = extract<47:40>(v3025)
  t320 = extract<39:32>(v3025)
  t321 = extract<31:24>(v3025)
  t322 = extract<23:16>(v3025)
  t323 = extract<15:8>(v3025)
  t324 = extract<63:56>(v3044)
  t325 = extract<55:48>(v3044)
  t326 = extract<47:40>(v3044)
  t327 = extract<39:32>(v3044)
  t328 = extract<31:24>(v3044)
  t329 = extract<23:16>(v3044)
  t330 = extract<15:8>(v3044)
  t331 = extract<63:56>(v4446)
  t332 = extract<55:48>(v4446)
  t333 = extract<47:40>(v4446)
  t334 = extract<39:32>(v4446)
  t335 = extract<31:24>(v4446)
  t336 = extract<23:16>(v4446)
  t337 = extract<15:8>(v4446)
  t338 = (v4705 - v4712)
  t339 = extract<63:56>(v5242)
  t340 = extract<55:48>(v5242)
  t341 = extract<47:40>(v5242)
  t342 = extract<39:32>(v5242)
  t343 = extract<31:24>(v5242)
  t344 = extract<23:16>(v5242)
  t345 = extract<15:8>(v5242)
  t346 = extract<63:56>(v5255)
  t347 = extract<55:48>(v5255)
  t348 = extract<47:40>(v5255)
  t349 = extract<39:32>(v5255)
  t350 = extract<31:24>(v5255)
  t351 = extract<23:16>(v5255)
  t352 = extract<15:8>(v5255)
  t353 = extract<63:56>(v5268)
  t354 = extract<55:48>(v5268)
  t355 = extract<47:40>(v5268)
  t356 = extract<39:32>(v5268)
  t357 = extract<31:24>(v5268)
  t358 = extract<23:16>(v5268)
  t359 = extract<15:8>(v5268)
  t360 = extract<63:56>(v5281)
  t361 = extract<55:48>(v5281)
  t362 = extract<47:40>(v5281)
  t363 = extract<39:32>(v5281)
  t364 = extract<31:24>(v5281)
  t365 = extract<23:16>(v5281)
  t366 = extract<15:8>(v5281)
  t367 = extract<63:56>(v5663)
  t368 = extract<55:48>(v5663)
  t369 = extract<47:40>(v5663)
  t370 = extract<39:32>(v5663)
  t371 = extract<31:24>(v5663)
  t372 = extract<23:16>(v5663)
  t373 = extract<15:8>(v5663)
  t374 = extract<63:56>(v5739)
  t375 = extract<55:48>(v5739)
  t376 = extract<47:40>(v5739)
  t377 = extract<39:32>(v5739)
  t378 = extract<31:24>(v5739)
  t379 = extract<23:16>(v5739)
  t380 = extract<15:8>(v5739)
  t381 = extract<63:56>(v5875)
  t382 = extract<55:48>(v5875)
  t383 = extract<47:40>(v5875)
  t384 = extract<39:32>(v5875)
  t385 = extract<31:24>(v5875)
  t386 = extract<23:16>(v5875)
  t387 = extract<15:8>(v5875)
  t388 = extract<63:56>(v5967)
  t389 = extract<55:48>(v5967)
  t390 = extract<47:40>(v5967)
  t391 = extract<39:32>(v5967)
  t392 = extract<31:24>(v5967)
  t393 = extract<23:16>(v5967)
  t394 = extract<15:8>(v5967)
  t395 = extract<63:56>(v6029)
  t396 = extract<55:48>(v6029)
  t397 = extract<47:40>(v6029)
  t398 = extract<39:32>(v6029)
  t399 = extract<31:24>(v6029)
  t400 = extract<23:16>(v6029)
  t401 = extract<15:8>(v6029)
  t402 = extract<63:56>(v6062)
  t403 = extract<55:48>(v6062)
  t404 = extract<47:40>(v6062)
  t405 = extract<39:32>(v6062)
  t406 = extract<31:24>(v6062)
  t407 = extract<23:16>(v6062)
  t408 = extract<15:8>(v6062)
  t409 = extract<63:56>(v6093)
  t410 = extract<55:48>(v6093)
  t411 = extract<47:40>(v6093)
  t412 = extract<39:32>(v6093)
  t413 = extract<31:24>(v6093)
  t414 = extract<23:16>(v6093)
  t415 = extract<15:8>(v6093)
  t416 = extract<63:56>(v6128)
  t417 = extract<55:48>(v6128)
  t418 = extract<47:40>(v6128)
  t419 = extract<39:32>(v6128)
  t420 = extract<31:24>(v6128)
  t421 = extract<23:16>(v6128)
  t422 = extract<15:8>(v6128)
  t423 = extract<63:56>(v6529)
  t424 = extract<55:48>(v6529)
  t425 = extract<47:40>(v6529)
  t426 = extract<39:32>(v6529)
  t427 = extract<31:24>(v6529)
  t428 = extract<23:16>(v6529)
  t429 = extract<15:8>(v6529)
  t430 = extract<63:56>(v6711)
  t431 = extract<55:48>(v6711)
  t432 = extract<47:40>(v6711)
  t433 = extract<39:32>(v6711)
  t434 = extract<31:24>(v6711)
  t435 = extract<23:16>(v6711)
  t436 = extract<15:8>(v6711)
  t437 = extract<63:56>(v8492)
  t438 = extract<55:48>(v8492)
  t439 = extract<47:40>(v8492)
  t440 = extract<39:32>(v8492)
  t441 = extract<31:24>(v8492)
  t442 = extract<23:16>(v8492)
  t443 = extract<15:8>(v8492)
  t444 = extract<63:56>(v8505)
  t445 = extract<55:48>(v8505)
  t446 = extract<47:40>(v8505)
  t447 = extract<39:32>(v8505)
  t448 = extract<31:24>(v8505)
  t449 = extract<23:16>(v8505)
  t450 = extract<15:8>(v8505)
  t451 = extract<63:56>(v8520)
  t452 = extract<55:48>(v8520)
  t453 = extract<47:40>(v8520)
  t454 = extract<39:32>(v8520)
  t455 = extract<31:24>(v8520)
  t456 = extract<23:16>(v8520)
  t457 = extract<15:8>(v8520)
  t458 = extract<63:56>(v8533)
  t459 = extract<55:48>(v8533)
  t460 = extract<47:40>(v8533)
  t461 = extract<39:32>(v8533)
  t462 = extract<31:24>(v8533)
  t463 = extract<23:16>(v8533)
  t464 = extract<15:8>(v8533)
  t465 = extract<63:56>(v8546)
  t466 = extract<55:48>(v8546)
  t467 = extract<47:40>(v8546)
  t468 = extract<39:32>(v8546)
  t469 = extract<31:24>(v8546)
  t470 = extract<23:16>(v8546)
  t471 = extract<15:8>(v8546)
  t472 = extract<63:56>(v8559)
  t473 = extract<55:48>(v8559)
  t474 = extract<47:40>(v8559)
  t475 = extract<39:32>(v8559)
  t476 = extract<31:24>(v8559)
  t477 = extract<23:16>(v8559)
  t478 = extract<15:8>(v8559)
  t479 = extract<63:56>(v8572)
  t480 = extract<55:48>(v8572)
  t481 = extract<47:40>(v8572)
  t482 = extract<39:32>(v8572)
  t483 = extract<31:24>(v8572)
  t484 = extract<23:16>(v8572)
  t485 = extract<15:8>(v8572)
  t486 = extract<63:56>(v9123)
  t487 = extract<55:48>(v9123)
  t488 = extract<47:40>(v9123)
  t489 = extract<39:32>(v9123)
  t490 = extract<31:24>(v9123)
  t491 = extract<23:16>(v9123)
  t492 = extract<15:8>(v9123)
  t493 = extract<63:56>(v10386)
  t494 = extract<55:48>(v10386)
  t495 = extract<47:40>(v10386)
  t496 = extract<39:32>(v10386)
  t497 = extract<31:24>(v10386)
  t498 = extract<23:16>(v10386)
  t499 = extract<15:8>(v10386)
  t500 = extract<31:0>(v10453)
  t501 = (extract<31:0>(v10453) + zext<?>(v10472))
  t502 = (v10478 - (v10462 + zext<?>(v10496)))
  t503 = extract<63:56>(v10569)
  t504 = extract<55:48>(v10569)
  t505 = extract<47:40>(v10569)
  t506 = extract<39:32>(v10569)
  t507 = extract<31:24>(v10569)
  t508 = extract<23:16>(v10569)
  t509 = extract<15:8>(v10569)
  t510 = extract<63:56>(v10877)
  t511 = extract<55:48>(v10877)
  t512 = extract<47:40>(v10877)
  t513 = extract<39:32>(v10877)
  t514 = extract<31:24>(v10877)
  t515 = extract<23:16>(v10877)
  t516 = extract<15:8>(v10877)
  t517 = extract<63:56>(v11148)
  t518 = extract<55:48>(v11148)
  t519 = extract<47:40>(v11148)
  t520 = extract<39:32>(v11148)
  t521 = extract<31:24>(v11148)
  t522 = extract<23:16>(v11148)
  t523 = extract<15:8>(v11148)
  t524 = extract<63:56>(v11156)
  t525 = extract<55:48>(v11156)
  t526 = extract<47:40>(v11156)
  t527 = extract<39:32>(v11156)
  t528 = extract<31:24>(v11156)
  t529 = extract<23:16>(v11156)
  t530 = extract<15:8>(v11156)
  t531 = extract<63:56>(v11188)
  t532 = extract<55:48>(v11188)
  t533 = extract<47:40>(v11188)
  t534 = extract<39:32>(v11188)
  t535 = extract<31:24>(v11188)
  t536 = extract<23:16>(v11188)
  t537 = extract<15:8>(v11188)
  t538 = extract<63:56>(v11186)
  t539 = extract<55:48>(v11186)
  t540 = extract<47:40>(v11186)
  t541 = extract<39:32>(v11186)
  t542 = extract<31:24>(v11186)
  t543 = extract<23:16>(v11186)
  t544 = extract<15:8>(v11186)
  t545 = extract<7:0>(v11334)
  t546 = (0x2 * extract<7:0>(v11334))
  t547 = (0x3 * extract<7:0>(v11334))
  t548 = (0x4 * extract<7:0>(v11334))
  t549 = (0x5 * extract<7:0>(v11334))
  t550 = (0x6 * extract<7:0>(v11334))
  t551 = (0x7 * extract<7:0>(v11334))
  t552 = (0x8 * extract<7:0>(v11334))
  t553 = (0x9 * extract<7:0>(v11334))
  t554 = (0xa * extract<7:0>(v11334))
  t555 = (0xb * extract<7:0>(v11334))
  t556 = (0xc * extract<7:0>(v11334))
  t557 = (0xd * extract<7:0>(v11334))
  t558 = (0xe * extract<7:0>(v11334))
  t559 = (0xf * extract<7:0>(v11334))
  t560 = (0x10 * extract<7:0>(v11334))
  t561 = (0x11 * extract<7:0>(v11334))
  t562 = (0x12 * extract<7:0>(v11334))
  t563 = (0x13 * extract<7:0>(v11334))
  t564 = (0x14 * extract<7:0>(v11334))
  t565 = (0x15 * extract<7:0>(v11334))
  t566 = (0x16 * extract<7:0>(v11334))
  t567 = (0x17 * extract<7:0>(v11334))
  t568 = (0x18 * extract<7:0>(v11334))
  t569 = (0x19 * extract<7:0>(v11334))
  t570 = (0x1a * extract<7:0>(v11334))
  t571 = (0x1b * extract<7:0>(v11334))
  t572 = (0x1c * extract<7:0>(v11334))
  t573 = (0x1d * extract<7:0>(v11334))
  t574 = (0x1e * extract<7:0>(v11334))
  t575 = (0x1f * extract<7:0>(v11334))
  t576 = (0x20 * extract<7:0>(v11334))
  t577 = (0x21 * extract<7:0>(v11334))
  t578 = (0x22 * extract<7:0>(v11334))
  t579 = (0x23 * extract<7:0>(v11334))
  t580 = (0x24 * extract<7:0>(v11334))
  t581 = (0x25 * extract<7:0>(v11334))
  t582 = (0x26 * extract<7:0>(v11334))
  t583 = (0x27 * extract<7:0>(v11334))
  t584 = (0x28 * extract<7:0>(v11334))
  t585 = (0x29 * extract<7:0>(v11334))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401bca58: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1423b6ea4: mov rbp, rsp
    rbp = v2770;

    // 0x1423b6eae: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1423b6ed5: mov rsi, rdx
    rsi = v2820;

    // 0x1423b6ed8: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1423b6f0d: mov rcx, rdx
    rcx = v2862;

    // 0x1423b6f10: or rcx, rsi
    rcx = v2875;

    // 0x1423b6f13: mov rbx, rsi
    rbx = v2822;

    // 0x1423b6f24: mov rdx, rax
    rdx = v2897;

    // 0x1423b6f2a: mov rsi, rdx
    rsi = v2901;

    // 0x1423b6f3d: imul rdi, rcx
    rdi = v2921;

    // 0x1423b6f58: mov rdi, rsi
    rdi = v2962;

    // 0x1423b6f8c: imul rsi, rcx
    rsi = v3001;

    // 0x1423b6f90: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1423b6f95: add rcx, rdx
    rcx = t1;

    // 0x1423b6f9f: add rdx, qword ptr [r12 + 0xf8]
    rdx = t2;

    // 0x1423b6fb1: mov r10, r9
    r10 = v2824;

    // 0x1423b6fe6: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1423b7022: sub rax, r9
    rax = v3182;

    // 0x1423b7036: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x1423b703e: mov rcx, r11
    rcx = v3216;

    // 0x1423b704f: mov rax, rcx
    rax = v3220;

    // 0x1423b7055: mov rsi, rax
    rsi = v3231;

    // 0x1423b7058: add r14, r9
    r14 = v3190;

    // 0x1423b7060: lea rax, [r14 + rbp]
    rax = v2782;

    // 0x1423b7096: add rax, rsi
    rax = v3236;

    // 0x1423b709b: mov rcx, rax
    rcx = v3318;

    // 0x1423b70af: add rcx, rcx
    rcx = v3359;

    // 0x1423b70b8: lea rsi, [rax + r14]
    rsi = v3374;

    // 0x1423b70cc: add rcx, rax
    rcx = v3318;

    // 0x1423b7114: mov rbx, rdx
    rbx = v3495;

    // 0x1423b7128: mov r9, r11
    r9 = v3216;

    // 0x1423b712b: xor r9, rsi
    r9 = v3540;

    // 0x1423b7132: mov rcx, r9
    rcx = v3551;

    // 0x1423b7139: mov rdx, r9
    rdx = v3551;

    // 0x1423b7161: mov rsi, r11
    rsi = v3216;

    // 0x1423b7164: mov r14, r11
    r14 = v3216;

    // 0x1423b7167: xor rsi, rax
    rsi = v3601;

    // 0x1423b716e: mov rcx, rsi
    rcx = v3614;

    // 0x1423b7175: mov r9, rsi
    r9 = v3614;

    // 0x1423b7182: mov r11, r9
    r11 = v3643;

    // 0x1423b718f: mov r10, r14
    r10 = v3605;

    // 0x1423b7192: xor r10, r9
    r10 = v3652;

    // 0x1423b7199: mov rcx, r10
    rcx = v3663;

    // 0x1423b71a0: mov rsi, r10
    rsi = v3663;

    // 0x1423b71c2: mov r9, r14
    r9 = v3605;

    // 0x1423b71c5: xor r9, rax
    r9 = v3714;

    // 0x1423b71cc: mov rcx, r9
    rcx = v3725;

    // 0x1423b71d3: mov r10, r9
    r10 = v3725;

    // 0x1423b7205: add r15, rbx
    r15 = v3527;

    // 0x1423b7239: mov r10, r14
    r10 = v3605;

    // 0x1423b723c: xor r10, r9
    r10 = v3857;

    // 0x1423b7243: mov rcx, r10
    rcx = v3868;

    // 0x1423b724a: mov r11, r10
    r11 = v3868;

    // 0x1423b7275: mov rbx, rcx
    rbx = v3929;

    // 0x1423b7289: mov r9, r14
    r9 = v3605;

    // 0x1423b728c: xor r9, rsi
    r9 = v3949;

    // 0x1423b7293: mov rcx, r9
    rcx = v3960;

    // 0x1423b729a: mov rdx, r9
    rdx = v3960;

    // 0x1423b72b1: mov r11, r14
    r11 = v3605;

    // 0x1423b72b4: xor r11, r10
    r11 = v3996;

    // 0x1423b72bb: mov rcx, r11
    rcx = v4007;

    // 0x1423b72c2: mov r9, r11
    r9 = v4007;

    // 0x1423b72e4: mov r10, r14
    r10 = v3605;

    // 0x1423b72e7: xor r10, rsi
    r10 = v4058;

    // 0x1423b72ee: mov rcx, r10
    rcx = v4069;

    // 0x1423b72f5: mov r11, r10
    r11 = v4069;

    // 0x1423b72fc: shr r11, cl
    r11 = v4084;

    // 0x1423b7336: sub rsi, rax
    rsi = v4147;

    // 0x1423b7358: mov r10, r14
    r10 = v3605;

    // 0x1423b7362: xor r10, r9
    r10 = v4183;

    // 0x1423b7369: mov rcx, r10
    rcx = v4205;

    // 0x1423b7370: mov r11, r10
    r11 = v4205;

    // 0x1423b739a: mov r11, rdi
    r11 = v4276;

    // 0x1423b73a7: mov r9, r14
    r9 = v3605;

    // 0x1423b73aa: xor r9, rdi
    r9 = v4280;

    // 0x1423b73b1: mov rcx, r9
    rcx = v4291;

    // 0x1423b73b8: mov r10, r9
    r10 = v4291;

    // 0x1423b73bf: shr r10, cl
    r10 = v4306;

    // 0x1423b73d6: add rsi, rax
    rsi = v4134;

    // 0x1423b73d9: sub r10, rsi
    r10 = v4351;

    // 0x1423b73ed: add rax, rsi
    rax = v4358;

    // 0x1423b73f0: mov r14, rax
    r14 = v4388;

    // 0x1423b73f3: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1423b7405: mov rsi, rax
    rsi = v4398;

    // 0x1423b7408: mov r10, rax
    r10 = v4398;

    // 0x1423b740b: xor rsi, rdx
    rsi = t3;

    // 0x1423b740e: imul rsi, rdx
    rsi = t4;

    // 0x1423b7412: mov rcx, rsi
    rcx = v4413;

    // 0x1423b7415: shr rcx, 0x3c
    rcx = t5;

    // 0x1423b7419: mov rax, rsi
    rax = v4413;

    // 0x1423b741c: shr rax, 0x20
    rax = t6;

    // 0x1423b7420: shr rax, cl
    rax = t7;

    // 0x1423b742d: mov r9, r10
    r9 = v4404;

    // 0x1423b7430: mov r11, r10
    r11 = v4404;

    // 0x1423b7433: xor r9, rdi
    r9 = t8;

    // 0x1423b7436: imul r9, rdi
    r9 = t9;

    // 0x1423b743a: mov rcx, r9
    rcx = v4455;

    // 0x1423b743d: shr rcx, 0x3c
    rcx = t10;

    // 0x1423b7441: mov r10, r9
    r10 = v4455;

    // 0x1423b7444: shr r10, 0x20
    r10 = t11;

    // 0x1423b7448: shr r10, cl
    r10 = t12;

    // 0x1423b744b: xor rax, rsi
    rax = t13;

    // 0x1423b744e: imul rax, rdx
    rax = t14;

    // 0x1423b7452: xor r10, r9
    r10 = t15;

    // 0x1423b7455: imul r10, rdi
    r10 = t16;

    // 0x1423b7459: xor r10, rax
    r10 = t17;

    // 0x1423b7466: xor rdx, r10
    rdx = t18;

    // 0x1423b7473: mov rdi, r11
    rdi = v4446;

    // 0x1423b7476: xor rdi, rsi
    rdi = t19;

    // 0x1423b7479: imul rdi, rsi
    rdi = t20;

    // 0x1423b747d: mov rcx, rdi
    rcx = v4533;

    // 0x1423b7480: shr rcx, 0x3c
    rcx = t21;

    // 0x1423b7484: mov r9, rdi
    r9 = v4533;

    // 0x1423b7487: shr r9, 0x20
    r9 = t22;

    // 0x1423b748b: shr r9, cl
    r9 = t23;

    // 0x1423b748e: xor r9, rdi
    r9 = t24;

    // 0x1423b7491: imul r9, rsi
    r9 = t25;

    // 0x1423b7495: xor r9, rax
    r9 = t26;

    // 0x1423b74a2: xor rcx, r9
    rcx = t27;

    // 0x1423b74b5: sub rdi, r14
    rdi = v4598;

    // 0x1423b74c3: mov r10, rdi
    r10 = v4621;

    // 0x1423b74c6: or rcx, rdx
    rcx = t28;

    // 0x1423b74c9: sete dl
    rdx = t29;

    // 0x1423b74dd: mov rdi, r11
    rdi = v4446;

    // 0x1423b74e0: xor rdi, rsi
    rdi = t30;

    // 0x1423b74e3: imul rdi, rsi
    rdi = t31;

    // 0x1423b74e7: mov rcx, rdi
    rcx = v4658;

    // 0x1423b74ea: shr rcx, 0x3c
    rcx = t32;

    // 0x1423b74ee: mov r9, rdi
    r9 = v4658;

    // 0x1423b74f1: shr r9, 0x20
    r9 = t33;

    // 0x1423b74f5: shr r9, cl
    r9 = t34;

    // 0x1423b74f8: and dl, r8b
    rdx = t35;

    // 0x1423b74fb: xor r9, rdi
    r9 = t36;

    // 0x1423b74fe: imul r9, rsi
    r9 = t37;

    // 0x1423b7502: xor r9, rax
    r9 = t38;

    // 0x1423b7517: sete sil
    rsi = t39;

    // 0x1423b7520: mov rdi, rsi
    rdi = v4728;

    // 0x1423b7531: mov rsi, r11
    rsi = v4446;

    // 0x1423b7534: xor rsi, rdx
    rsi = t40;

    // 0x1423b7537: imul rsi, rdx
    rsi = t41;

    // 0x1423b753b: mov rcx, rsi
    rcx = v4759;

    // 0x1423b753e: shr rcx, 0x3c
    rcx = t42;

    // 0x1423b7542: mov r8, rsi
    r8 = v4759;

    // 0x1423b7545: shr r8, 0x20
    r8 = t43;

    // 0x1423b7549: shr r8, cl
    r8 = t44;

    // 0x1423b754c: xor r8, rsi
    r8 = t45;

    // 0x1423b754f: imul r8, rdx
    r8 = t46;

    // 0x1423b7553: xor r8, rax
    r8 = t47;

    // 0x1423b7556: sub r8, r14
    r8 = v4799;

    // 0x1423b7559: mov rbx, r14
    rbx = v4396;

    // 0x1423b7560: sub r8, r10
    r8 = v4806;

    // 0x1423b7563: mov r15, r10
    r15 = v4625;

    // 0x1423b7574: add r11, r8
    r11 = t48;

    // 0x1423b7577: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x1423b7586: mov rsi, r8
    rsi = v4858;

    // 0x1423b7589: xor rsi, rax
    rsi = t49;

    // 0x1423b758c: imul rsi, rax
    rsi = t50;

    // 0x1423b7590: mov rcx, rsi
    rcx = v4871;

    // 0x1423b7593: shr rcx, 0x3c
    rcx = t51;

    // 0x1423b7597: mov rdx, rsi
    rdx = v4871;

    // 0x1423b759a: shr rdx, 0x20
    rdx = t52;

    // 0x1423b759e: shr rdx, cl
    rdx = t53;

    // 0x1423b75a1: xor rdx, rsi
    rdx = t54;

    // 0x1423b75ae: mov r10, r8
    r10 = v4858;

    // 0x1423b75b1: xor r10, r9
    r10 = t55;

    // 0x1423b75b4: imul r10, r9
    r10 = t56;

    // 0x1423b75b8: mov rcx, r10
    rcx = v4918;

    // 0x1423b75bb: shr rcx, 0x3c
    rcx = t57;

    // 0x1423b75bf: mov rsi, r10
    rsi = v4918;

    // 0x1423b75c2: shr rsi, 0x20
    rsi = t58;

    // 0x1423b75c6: shr rsi, cl
    rsi = t59;

    // 0x1423b75c9: imul rdx, rax
    rdx = t60;

    // 0x1423b75cd: xor rsi, r10
    rsi = t61;

    // 0x1423b75d0: imul rsi, r9
    rsi = t62;

    // 0x1423b75d4: xor rsi, rdx
    rsi = t63;

    // 0x1423b75e1: mov r9, r8
    r9 = v4858;

    // 0x1423b75e4: xor r9, rax
    r9 = t64;

    // 0x1423b75e7: imul r9, rax
    r9 = t65;

    // 0x1423b75eb: mov rcx, r9
    rcx = v4980;

    // 0x1423b75ee: shr rcx, 0x3c
    rcx = t66;

    // 0x1423b75f2: mov r10, r9
    r10 = v4980;

    // 0x1423b75f5: shr r10, 0x20
    r10 = t67;

    // 0x1423b75f9: shr r10, cl
    r10 = t68;

    // 0x1423b7606: xor rcx, rsi
    rcx = t69;

    // 0x1423b7609: xor r10, r9
    r10 = t70;

    // 0x1423b760c: imul r10, rax
    r10 = t71;

    // 0x1423b7610: xor r10, rdx
    r10 = t72;

    // 0x1423b761d: xor rax, r10
    rax = t73;

    // 0x1423b7620: or rax, rcx
    rax = t74;

    // 0x1423b762d: mov r9, r8
    r9 = v4858;

    // 0x1423b7630: xor r9, rsi
    r9 = t75;

    // 0x1423b7633: imul r9, rsi
    r9 = t76;

    // 0x1423b7637: mov rcx, r9
    rcx = v5063;

    // 0x1423b763a: shr rcx, 0x3c
    rcx = t77;

    // 0x1423b763e: mov r10, r9
    r10 = v5063;

    // 0x1423b7641: shr r10, 0x20
    r10 = t78;

    // 0x1423b7645: shr r10, cl
    r10 = t79;

    // 0x1423b7648: xor r10, r9
    r10 = t80;

    // 0x1423b764b: imul r10, rsi
    r10 = t81;

    // 0x1423b764f: xor r10, rdx
    r10 = t82;

    // 0x1423b765c: xor rcx, r10
    rcx = t83;

    // 0x1423b7672: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2822;

    // 0x1423b7683: add r13, rbx
    r13 = v4814;

    // 0x1423b7690: sub rsi, r13
    rsi = v5175;

    // 0x1423b76a2: or rcx, rax
    rcx = t84;

    // 0x1423b76a9: mov rbx, qword ptr [r12]
    rbx = v2710;

    // 0x1423b76b4: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1423b76b9: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1423b76c5: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1423b76d4: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1423b76e0: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1423b76f9: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2941;

    // 0x1423b770f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3084;

    // 0x1423b771b: sete r11b
    r11 = t85;

    // 0x1423b7729: xor r8, rdi
    r8 = t86;

    // 0x1423b772c: imul r8, rdi
    r8 = t87;

    // 0x1423b7730: mov rcx, r8
    rcx = v5339;

    // 0x1423b7733: shr rcx, 0x3c
    rcx = t88;

    // 0x1423b7737: mov r9, r8
    r9 = v5339;

    // 0x1423b773a: shr r9, 0x20
    r9 = t89;

    // 0x1423b773e: shr r9, cl
    r9 = t90;

    // 0x1423b7741: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3260;

    // 0x1423b7745: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3287;

    // 0x1423b774c: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3794;

    // 0x1423b775a: xor r9, r8
    r9 = t91;

    // 0x1423b775d: imul r9, rdi
    r9 = t92;

    // 0x1423b7761: xor r9, rdx
    r9 = t93;

    // 0x1423b7764: mov rcx, r9
    rcx = v5403;

    // 0x1423b7767: sub rcx, qword ptr [rbp - 0x50]
    rcx = v5410;

    // 0x1423b776b: sub rcx, qword ptr [rbp - 0x58]
    rcx = v5412;

    // 0x1423b776f: sub rcx, qword ptr [rbp - 0x60]
    rcx = v5420;

    // 0x1423b7773: sub rcx, rsi
    rcx = v5428;

    // 0x1423b7780: add rdi, rcx
    rdi = t94;

    // 0x1423b7783: add r13, rbx
    r13 = v5227;

    // 0x1423b7786: add r13, rsi
    r13 = v5454;

    // 0x1423b779e: add rcx, rdi
    rcx = v5472;

    // 0x1423b77a1: mov rdx, rcx
    rdx = v5495;

    // 0x1423b77b1: mov r14, qword ptr [rbp - 0x28]
    r14 = v5268;

    // 0x1423b77b5: sub rax, r14
    rax = t95;

    // 0x1423b77be: mov r8, qword ptr [rbp - 0x48]
    r8 = v4322;

    // 0x1423b77c2: or r8, rsi
    r8 = v5539;

    // 0x1423b77c5: imul r8, rax
    r8 = v5529;

    // 0x1423b77c9: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2792;

    // 0x1423b77d3: mov r10, qword ptr [rbp - 0x68]
    r10 = v5298;

    // 0x1423b77d7: mov rbx, r10
    rbx = v5576;

    // 0x1423b77dd: sub rbx, r14
    rbx = t96;

    // 0x1423b77e0: sub rbx, r8
    rbx = t97;

    // 0x1423b77e3: sub rax, r8
    rax = t98;

    // 0x1423b77e6: add r8, r14
    r8 = t99;

    // 0x1423b77ee: add r8, rbx
    r8 = v5611;

    // 0x1423b77f1: sub rax, rbx
    rax = v5603;

    // 0x1423b77f4: mov rcx, r11
    rcx = v5385;

    // 0x1423b77f7: or rcx, qword ptr [rbp - 0x38]
    rcx = v5185;

    // 0x1423b77fb: mov rbx, rcx
    rbx = v5641;

    // 0x1423b77fe: mov r11, qword ptr [rbp - 0x78]
    r11 = v4728;

    // 0x1423b7802: or rbx, r11
    rbx = v5650;

    // 0x1423b7809: add rax, r8
    rax = v5623;

    // 0x1423b780c: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x1423b781c: or rdi, qword ptr [rbp - 0xf8]
    rdi = v2862;

    // 0x1423b7834: or rdi, r11
    rdi = v5702;

    // 0x1423b7837: or rdi, rcx
    rdi = v5719;

    // 0x1423b783a: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3025;

    // 0x1423b7841: imul r8, rdi
    r8 = v5733;

    // 0x1423b7845: add r8, rax
    r8 = t100;

    // 0x1423b784d: mov rdx, r10
    rdx = v5576;

    // 0x1423b7850: mov r8, r10
    r8 = v5576;

    // 0x1423b7870: and r15, r10
    r15 = v5782;

    // 0x1423b7890: or r13, rdx
    r13 = v5816;

    // 0x1423b7893: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5242;

    // 0x1423b7897: sub rdx, r13
    rdx = v5861;

    // 0x1423b789a: imul rdx, rdi
    rdx = v5863;

    // 0x1423b789e: add rdx, r13
    rdx = v5871;

    // 0x1423b78a9: mov r14, qword ptr [rbp - 0x40]
    r14 = v4608;

    // 0x1423b78ad: or rsi, r14
    rsi = v5539;

    // 0x1423b78b0: mov r10, qword ptr [rbp - 0x48]
    r10 = v4322;

    // 0x1423b78b4: or rsi, r10
    rsi = v5896;

    // 0x1423b78b7: or rsi, rcx
    rsi = v5905;

    // 0x1423b78ba: or rsi, r11
    rsi = v5912;

    // 0x1423b78bd: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3605;

    // 0x1423b78c4: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3495;

    // 0x1423b78ce: imul rcx, rsi
    rcx = v5930;

    // 0x1423b78dd: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3044;

    // 0x1423b78e4: imul rcx, rdi
    rcx = v5961;

    // 0x1423b78e8: add rcx, rax
    rcx = t101;

    // 0x1423b7901: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5255;

    // 0x1423b7908: sub rdx, rax
    rdx = t102;

    // 0x1423b7915: add rcx, rdx
    rcx = t103;

    // 0x1423b7925: imul rcx, rdi
    rcx = v6007;

    // 0x1423b7929: add rsi, rcx
    rsi = t104;

    // 0x1423b793e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5268;

    // 0x1423b7942: imul rax, rcx
    rax = t105;

    // 0x1423b7946: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5385;

    // 0x1423b794e: add rax, rcx
    rax = v6050;

    // 0x1423b7963: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4446;

    // 0x1423b796a: imul rax, rcx
    rax = t106;

    // 0x1423b7972: add rax, rcx
    rax = v6083;

    // 0x1423b797d: mov rax, qword ptr [rbp - 0x98]
    rax = v5281;

    // 0x1423b7984: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5315;

    // 0x1423b7988: sub rax, rcx
    rax = v6112;

    // 0x1423b798b: imul rax, rdi
    rax = v6116;

    // 0x1423b798f: add rax, rcx
    rax = v6124;

    // 0x1423b79a4: mov r8, qword ptr [rbp - 0x88]
    r8 = v5227;

    // 0x1423b79ae: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3929;

    // 0x1423b79c3: sub rcx, rax
    rcx = v6165;

    // 0x1423b79c6: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5185;

    // 0x1423b79ce: sub r9, rax
    r9 = v5403;

    // 0x1423b79d1: sub r9, rcx
    r9 = v6181;

    // 0x1423b79de: add rsi, r9
    rsi = t107;

    // 0x1423b79e1: add rax, r8
    rax = v6149;

    // 0x1423b79e4: add rax, rcx
    rax = v6207;

    // 0x1423b79f8: add rcx, rsi
    rcx = v6225;

    // 0x1423b7a69: add rcx, rsi
    rcx = v6323;

    // 0x1423b7a74: sub rsi, rcx
    rsi = v6319;

    // 0x1423b7a81: add rdi, rsi
    rdi = v6345;

    // 0x1423b7a88: sub rsi, rdi
    rsi = v6337;

    // 0x1423b7a95: add r8, rsi
    r8 = v6367;

    // 0x1423b7a9c: sub rsi, r8
    rsi = v6359;

    // 0x1423b7aa9: add r9, rsi
    r9 = v6389;

    // 0x1423b7ab0: sub rsi, r9
    rsi = v6381;

    // 0x1423b7abd: add r10, rsi
    r10 = v6411;

    // 0x1423b7ac4: sub rsi, r10
    rsi = v6403;

    // 0x1423b7ad1: add r11, rsi
    r11 = v6433;

    // 0x1423b7ad8: add rax, qword ptr [rbp - 0x100]
    rax = v2824;

    // 0x1423b7adf: add rax, rcx
    rax = v6447;

    // 0x1423b7ae2: add rax, rdi
    rax = v6455;

    // 0x1423b7ae5: add rax, r8
    rax = v6463;

    // 0x1423b7ae8: add rax, r9
    rax = v6471;

    // 0x1423b7aeb: add rax, r10
    rax = v6479;

    // 0x1423b7aee: add rax, r11
    rax = v6487;

    // 0x1423b7b09: pop rbp
    rbp = v2057;

    // 0x140fc63fe: mov rbp, rsp
    rbp = v6534;

    // 0x140fc6408: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140fc6410: mov r11, qword ptr [r12 + 0x198]
    r11 = v6237;

    // 0x140fc6449: mov r9, rsi
    r9 = v6598;

    // 0x140fc6453: mov rsi, rcx
    rsi = v6602;

    // 0x140fc6459: mov rdx, rsi
    rdx = v6606;

    // 0x140fc6470: mov r10, r9
    r10 = v6600;

    // 0x140fc6476: add rbx, rdi
    rbx = v6640;

    // 0x140fc6491: mov rdi, r8
    rdi = v6556;

    // 0x140fc64a1: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140fc64a6: mov r14, r12
    r14 = v5671;

    // 0x140fc64a9: add rax, r9
    rax = t108;

    // 0x140fc64cd: mov rsi, rdx
    rsi = v6749;

    // 0x140fc64d4: mov r12, r10
    r12 = v6638;

    // 0x140fc64ef: mov rbx, r10
    rbx = v6793;

    // 0x140fc64ff: mov r10, qword ptr [r14 + 0x120]
    r10 = v2057;

    // 0x140fc6506: mov rax, r14
    rax = v6709;

    // 0x140fc6510: sub r10, rdi
    r10 = t109;

    // 0x140fc6513: add r10, r8
    r10 = t110;

    // 0x140fc6516: sub r10, r13
    r10 = t111;

    // 0x140fc6519: sub r10, rsi
    r10 = v6837;

    // 0x140fc6526: add r8, r10
    r8 = t112;

    // 0x140fc652d: mov r14, rbx
    r14 = v6795;

    // 0x140fc6542: sub rdx, rsi
    rdx = v6749;

    // 0x140fc6548: add r13, rsi
    r13 = v6896;

    // 0x140fc654b: sub rdx, r8
    rdx = v6888;

    // 0x140fc654e: add r13, r8
    r13 = v6904;

    // 0x140fc6559: add r13, rdx
    r13 = v6920;

    // 0x140fc656d: mov r13, rax
    r13 = v6808;

    // 0x140fc6574: mov rdx, qword ptr [rax + 0xa8]
    rdx = v2315;

    // 0x140fc6599: imul rdi, rax
    rdi = v7004;

    // 0x140fc65f4: add rsi, rax
    rsi = v7087;

    // 0x140fc6628: sub rax, rcx
    rax = v7184;

    // 0x140fc663b: add rsi, rcx
    rsi = v7210;

    // 0x140fc663e: mov r10, rsi
    r10 = v7218;

    // 0x140fc6645: mov rdi, qword ptr [r13 + 0xf0]
    rdi = v5942;

    // 0x140fc664c: mov rsi, rdi
    rsi = v7232;

    // 0x140fc665d: mov rax, rsi
    rax = v7236;

    // 0x140fc6663: mov rcx, rax
    rcx = v7247;

    // 0x140fc6666: add r10, r8
    r10 = v7226;

    // 0x140fc6698: add rax, rcx
    rax = v7252;

    // 0x140fc66cb: mov rcx, rax
    rcx = v7326;

    // 0x140fc66d6: mov r14, rax
    r14 = v7326;

    // 0x140fc670d: mov r10, rax
    r10 = v7326;

    // 0x140fc676a: mov r8, rax
    r8 = v7682;

    // 0x140fc6778: mov rax, rdi
    rax = v7232;

    // 0x140fc67a8: add rcx, rsi
    rcx = v7724;

    // 0x140fc67b4: mov r12, qword ptr [rbp - 0x48]
    r12 = v6711;

    // 0x140fc67b8: sub r12, rdi
    r12 = v7757;

    // 0x140fc67e5: mov r14, rcx
    r14 = v7743;

    // 0x140fc67ec: mov r11, rcx
    r11 = v7743;

    // 0x140fc682f: mov r13, rcx
    r13 = v7743;

    // 0x140fc68a4: sub r9, rdi
    r9 = v8146;

    // 0x140fc68a7: add rdi, qword ptr [rbp - 0x38]
    rdi = v6676;

    // 0x140fc68ab: sub r9, r12
    r9 = v8154;

    // 0x140fc68ae: add rdi, r12
    rdi = v8162;

    // 0x140fc68c8: mov r13, qword ptr [rbp - 0x58]
    r13 = v7232;

    // 0x140fc68cc: mov rdi, r13
    rdi = v8198;

    // 0x140fc68cf: xor rdi, rdx
    rdi = v8196;

    // 0x140fc68d6: mov rcx, rdi
    rcx = v8209;

    // 0x140fc68dd: mov rsi, rdi
    rsi = v8209;

    // 0x140fc68ec: add rax, r9
    rax = v8188;

    // 0x140fc6900: mov r8, r13
    r8 = v8198;

    // 0x140fc6903: xor r8, rdx
    r8 = v8261;

    // 0x140fc690a: mov rcx, r8
    rcx = v8272;

    // 0x140fc6911: mov rdi, r8
    rdi = v8272;

    // 0x140fc692f: mov r10, r13
    r10 = v8198;

    // 0x140fc6932: xor r10, r9
    r10 = v8319;

    // 0x140fc6939: mov rcx, r10
    rcx = v8330;

    // 0x140fc6940: mov r8, r10
    r8 = v8330;

    // 0x140fc696b: mov r9, r13
    r9 = v8198;

    // 0x140fc696e: xor r9, rsi
    r9 = v8387;

    // 0x140fc6975: mov rcx, r9
    rcx = v8398;

    // 0x140fc697c: mov r10, r9
    r10 = v8398;

    // 0x140fc69b0: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6808;

    // 0x140fc69b4: mov rsi, qword ptr [rcx]
    rsi = v5503;

    // 0x140fc69bb: mov rsi, qword ptr [rcx + 8]
    rsi = v5663;

    // 0x140fc69c3: mov rsi, qword ptr [rcx + 0x30]
    rsi = v5739;

    // 0x140fc69ce: mov rbx, qword ptr [rcx + 0x88]
    rbx = v2058;

    // 0x140fc69d5: mov rsi, qword ptr [rcx + 0xe8]
    rsi = v5875;

    // 0x140fc69e3: mov rsi, qword ptr [rcx + 0xf8]
    rsi = v5967;

    // 0x140fc69f1: mov rsi, qword ptr [rcx + 0x100]
    rsi = v6029;

    // 0x140fc69ff: mov rsi, qword ptr [rcx + 0x150]
    rsi = v6062;

    // 0x140fc6a0a: mov rsi, qword ptr [rcx + 0x170]
    rsi = v6128;

    // 0x140fc6a22: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6648;

    // 0x140fc6a38: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6943;

    // 0x140fc6a52: mov r9, r13
    r9 = v8198;

    // 0x140fc6a55: xor r9, rsi
    r9 = v8621;

    // 0x140fc6a5c: mov rcx, r9
    rcx = v8632;

    // 0x140fc6a63: mov r11, r9
    r11 = v8632;

    // 0x140fc6a77: mov r10, qword ptr [rbp - 0x68]
    r10 = v7066;

    // 0x140fc6a7b: mov r14, qword ptr [rbp - 0x20]
    r14 = v7036;

    // 0x140fc6aa0: mov r10, rsi
    r10 = v8713;

    // 0x140fc6aad: mov r9, rbx
    r9 = v8518;

    // 0x140fc6ab0: xor r9, rsi
    r9 = t113;

    // 0x140fc6ab3: imul r9, rsi
    r9 = t114;

    // 0x140fc6ab7: mov rcx, r9
    rcx = v8728;

    // 0x140fc6aba: shr rcx, 0x3c
    rcx = t115;

    // 0x140fc6abe: mov rdi, r9
    rdi = v8728;

    // 0x140fc6ac1: shr rdi, 0x20
    rdi = t116;

    // 0x140fc6ac5: shr rdi, cl
    rdi = t117;

    // 0x140fc6ad2: xor rdi, r9
    rdi = t118;

    // 0x140fc6ad5: imul rdi, rsi
    rdi = t119;

    // 0x140fc6ae3: mov r8, rbx
    r8 = v8518;

    // 0x140fc6ae6: xor r8, rsi
    r8 = t120;

    // 0x140fc6ae9: imul r8, rsi
    r8 = t121;

    // 0x140fc6aed: mov rcx, r8
    rcx = v8797;

    // 0x140fc6af0: shr rcx, 0x3c
    rcx = t122;

    // 0x140fc6af4: mov r9, r8
    r9 = v8797;

    // 0x140fc6af7: shr r9, 0x20
    r9 = t123;

    // 0x140fc6afb: shr r9, cl
    r9 = t124;

    // 0x140fc6afe: xor r9, r8
    r9 = t125;

    // 0x140fc6b01: imul r9, rsi
    r9 = t126;

    // 0x140fc6b05: xor r9, rdi
    r9 = t127;

    // 0x140fc6b12: xor rsi, r9
    rsi = t128;

    // 0x140fc6b1f: mov r11, rbx
    r11 = v8518;

    // 0x140fc6b22: xor r11, r9
    r11 = t129;

    // 0x140fc6b25: imul r11, r9
    r11 = t130;

    // 0x140fc6b29: mov rcx, r11
    rcx = v8864;

    // 0x140fc6b2c: shr rcx, 0x3c
    rcx = t131;

    // 0x140fc6b30: mov r8, r11
    r8 = v8864;

    // 0x140fc6b33: shr r8, 0x20
    r8 = t132;

    // 0x140fc6b37: shr r8, cl
    r8 = t133;

    // 0x140fc6b3a: xor r8, r11
    r8 = t134;

    // 0x140fc6b3d: imul r8, r9
    r8 = t135;

    // 0x140fc6b41: xor r8, rdi
    r8 = t136;

    // 0x140fc6b4e: mov r11, rbx
    r11 = v8518;

    // 0x140fc6b51: xor r11, r9
    r11 = t137;

    // 0x140fc6b54: imul r11, r9
    r11 = t138;

    // 0x140fc6b58: mov rcx, r11
    rcx = v8922;

    // 0x140fc6b5b: shr rcx, 0x3c
    rcx = t139;

    // 0x140fc6b5f: mov r14, r11
    r14 = v8922;

    // 0x140fc6b62: shr r14, 0x20
    r14 = t140;

    // 0x140fc6b66: shr r14, cl
    r14 = t141;

    // 0x140fc6b73: xor rcx, r8
    rcx = t142;

    // 0x140fc6b76: or rcx, rsi
    rcx = t143;

    // 0x140fc6b79: xor r14, r11
    r14 = t144;

    // 0x140fc6b7c: imul r14, r9
    r14 = t145;

    // 0x140fc6b80: xor r14, rdi
    r14 = t146;

    // 0x140fc6b8d: xor r8, r14
    r8 = t147;

    // 0x140fc6b94: mov r10, qword ptr [rbp - 0x50]
    r10 = v6558;

    // 0x140fc6b9b: mov r11, qword ptr [rbp - 8]
    r11 = v6638;

    // 0x140fc6bb0: sub rsi, rdx
    rsi = v9022;

    // 0x140fc6bba: or r8, rcx
    r8 = t148;

    // 0x140fc6bbd: sete r9b
    r9 = t149;

    // 0x140fc6bc1: mov r14, r9
    r14 = v9050;

    // 0x140fc6bce: mov r9, rbx
    r9 = v8518;

    // 0x140fc6bd1: xor r9, r8
    r9 = t150;

    // 0x140fc6bd4: imul r9, r8
    r9 = t151;

    // 0x140fc6bd8: mov rcx, r9
    rcx = v9065;

    // 0x140fc6bdb: shr rcx, 0x3c
    rcx = t152;

    // 0x140fc6bdf: mov r15, r9
    r15 = v9065;

    // 0x140fc6be2: shr r15, 0x20
    r15 = t153;

    // 0x140fc6be6: shr r15, cl
    r15 = t154;

    // 0x140fc6bf0: xor r15, r9
    r15 = t155;

    // 0x140fc6bf3: imul r15, r8
    r15 = t156;

    // 0x140fc6bf7: xor r15, rdi
    r15 = t157;

    // 0x140fc6c01: add rsi, rdx
    rsi = v8994;

    // 0x140fc6c04: mov rcx, r15
    rcx = v9123;

    // 0x140fc6c07: sub rcx, rsi
    rcx = v9149;

    // 0x140fc6c14: add r12, rcx
    r12 = t158;

    // 0x140fc6c1b: add r12, rsi
    r12 = v9141;

    // 0x140fc6c28: mov r14, r13
    r14 = v8198;

    // 0x140fc6c2b: mov rdx, r13
    rdx = v8198;

    // 0x140fc6c2e: xor rdx, rdi
    rdx = v9181;

    // 0x140fc6c35: mov rcx, rdx
    rcx = v9194;

    // 0x140fc6c3c: mov rsi, rdx
    rsi = v9194;

    // 0x140fc6c53: mov r9, r13
    r9 = v8198;

    // 0x140fc6c56: xor r9, r8
    r9 = v9230;

    // 0x140fc6c5d: mov rcx, r9
    rcx = v9241;

    // 0x140fc6c64: mov rdx, r9
    rdx = v9241;

    // 0x140fc6c86: mov r8, r13
    r8 = v8198;

    // 0x140fc6c89: xor r8, rdi
    r8 = v9292;

    // 0x140fc6c90: mov rcx, r8
    rcx = v9303;

    // 0x140fc6c97: mov r9, r8
    r9 = v9303;

    // 0x140fc6cc8: mov r10, qword ptr [rbp - 0x10]
    r10 = v6867;

    // 0x140fc6cd9: sub r13, r12
    r13 = v9379;

    // 0x140fc6cf9: mov r8, r14
    r8 = v9183;

    // 0x140fc6cfc: mov r11, r14
    r11 = v9183;

    // 0x140fc6cff: xor r8, rdi
    r8 = v9415;

    // 0x140fc6d06: mov rcx, r8
    rcx = v9428;

    // 0x140fc6d0d: mov r9, r8
    r9 = v9428;

    // 0x140fc6d21: mov r14, qword ptr [rbp - 0x18]
    r14 = v7254;

    // 0x140fc6d51: mov r8, rcx
    r8 = v9513;

    // 0x140fc6d62: mov rsi, r11
    rsi = v9419;

    // 0x140fc6d65: xor rsi, rax
    rsi = v9533;

    // 0x140fc6d6c: mov rcx, rsi
    rcx = v9544;

    // 0x140fc6d73: mov r15, rsi
    r15 = v9544;

    // 0x140fc6d87: mov rax, r15
    rax = v9584;

    // 0x140fc6d8a: sub rax, r12
    rax = v9591;

    // 0x140fc6d8d: sub rax, r13
    rax = v9593;

    // 0x140fc6da7: mov rdx, rbx
    rdx = v8518;

    // 0x140fc6daa: xor rdx, rax
    rdx = t159;

    // 0x140fc6dad: imul rdx, rax
    rdx = t160;

    // 0x140fc6db1: mov rcx, rdx
    rcx = v9630;

    // 0x140fc6db4: shr rcx, 0x3c
    rcx = t161;

    // 0x140fc6db8: mov rdi, rdx
    rdi = v9630;

    // 0x140fc6dbb: shr rdi, 0x20
    rdi = t162;

    // 0x140fc6dbf: shr rdi, cl
    rdi = t163;

    // 0x140fc6dc2: xor rdi, rdx
    rdi = t164;

    // 0x140fc6dcf: mov r14, rbx
    r14 = v8518;

    // 0x140fc6dd2: xor r14, rsi
    r14 = t165;

    // 0x140fc6dd5: imul r14, rsi
    r14 = t166;

    // 0x140fc6dd9: mov rcx, r14
    rcx = v9677;

    // 0x140fc6ddc: shr rcx, 0x3c
    rcx = t167;

    // 0x140fc6de0: mov rdx, r14
    rdx = v9677;

    // 0x140fc6de3: shr rdx, 0x20
    rdx = t168;

    // 0x140fc6de7: shr rdx, cl
    rdx = t169;

    // 0x140fc6dea: imul rdi, rax
    rdi = t170;

    // 0x140fc6dee: xor rdx, r14
    rdx = t171;

    // 0x140fc6df1: imul rdx, rsi
    rdx = t172;

    // 0x140fc6df5: xor rdx, rdi
    rdx = t173;

    // 0x140fc6e02: mov rsi, rbx
    rsi = v8518;

    // 0x140fc6e05: xor rsi, rax
    rsi = t174;

    // 0x140fc6e08: imul rsi, rax
    rsi = t175;

    // 0x140fc6e0c: mov rcx, rsi
    rcx = v9739;

    // 0x140fc6e0f: shr rcx, 0x3c
    rcx = t176;

    // 0x140fc6e13: mov r14, rsi
    r14 = v9739;

    // 0x140fc6e16: shr r14, 0x20
    r14 = t177;

    // 0x140fc6e1a: shr r14, cl
    r14 = t178;

    // 0x140fc6e27: xor rcx, rdx
    rcx = t179;

    // 0x140fc6e2a: xor r14, rsi
    r14 = t180;

    // 0x140fc6e2d: imul r14, rax
    r14 = t181;

    // 0x140fc6e31: xor r14, rdi
    r14 = t182;

    // 0x140fc6e3e: xor rdx, r14
    rdx = t183;

    // 0x140fc6e41: or rdx, rcx
    rdx = t184;

    // 0x140fc6e4e: mov rsi, rbx
    rsi = v8518;

    // 0x140fc6e51: xor rsi, rax
    rsi = t185;

    // 0x140fc6e54: imul rsi, rax
    rsi = t186;

    // 0x140fc6e58: mov rcx, rsi
    rcx = v9822;

    // 0x140fc6e5b: shr rcx, 0x3c
    rcx = t187;

    // 0x140fc6e5f: mov r14, rsi
    r14 = v9822;

    // 0x140fc6e62: shr r14, 0x20
    r14 = t188;

    // 0x140fc6e66: shr r14, cl
    r14 = t189;

    // 0x140fc6e69: xor r14, rsi
    r14 = t190;

    // 0x140fc6e6c: imul r14, rax
    r14 = t191;

    // 0x140fc6e70: xor r14, rdi
    r14 = t192;

    // 0x140fc6e7d: xor rcx, r14
    rcx = t193;

    // 0x140fc6e84: mov r8, qword ptr [rbp - 0x40]
    r8 = v6886;

    // 0x140fc6e8b: mov r9, qword ptr [rbp - 0x50]
    r9 = v6558;

    // 0x140fc6e96: add rax, r12
    rax = v9173;

    // 0x140fc6ea3: sub rsi, rax
    rsi = v9905;

    // 0x140fc6eb5: or rcx, rdx
    rcx = t194;

    // 0x140fc6eb8: sete r14b
    r14 = t195;

    // 0x140fc6ec6: xor rbx, rdx
    rbx = t196;

    // 0x140fc6ec9: imul rbx, rdx
    rbx = t197;

    // 0x140fc6ecd: mov rcx, rbx
    rcx = v9957;

    // 0x140fc6ed0: shr rcx, 0x3c
    rcx = t198;

    // 0x140fc6ed4: mov r10, rbx
    r10 = v9957;

    // 0x140fc6ed7: shr r10, 0x20
    r10 = t199;

    // 0x140fc6edb: shr r10, cl
    r10 = t200;

    // 0x140fc6ee1: xor r10, rbx
    r10 = t201;

    // 0x140fc6ee4: imul r10, rdx
    r10 = t202;

    // 0x140fc6ee8: xor r10, rdi
    r10 = t203;

    // 0x140fc6eeb: sub r10, r12
    r10 = v10004;

    // 0x140fc6eee: sub r10, r13
    r10 = v10011;

    // 0x140fc6ef1: sub r10, r11
    r10 = v10019;

    // 0x140fc6ef4: sub r10, rsi
    r10 = v10027;

    // 0x140fc6f01: add rcx, r10
    rcx = t204;

    // 0x140fc6f04: add rax, qword ptr [rbp - 0x38]
    rax = v8479;

    // 0x140fc6f08: add rax, rsi
    rax = v10053;

    // 0x140fc6f1c: add rdx, rcx
    rdx = v10071;

    // 0x140fc6f1f: mov r13, rdx
    r13 = v10083;

    // 0x140fc6f2f: mov r12, qword ptr [rbp - 0x70]
    r12 = v8589;

    // 0x140fc6f33: mov rax, r12
    rax = v10121;

    // 0x140fc6f39: mov rsi, qword ptr [rbp - 0x78]
    rsi = v8559;

    // 0x140fc6f3d: sub rsi, rax
    rsi = v10132;

    // 0x140fc6f40: mov rcx, qword ptr [rbp - 8]
    rcx = v9094;

    // 0x140fc6f44: or rcx, qword ptr [rbp - 0x28]
    rcx = v9004;

    // 0x140fc6f48: mov rdx, rsi
    rdx = v10134;

    // 0x140fc6f4b: mov r8, rsi
    r8 = v10134;

    // 0x140fc6f52: add rax, rdx
    rax = v10155;

    // 0x140fc6f55: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8606;

    // 0x140fc6f59: sub rsi, rax
    rsi = v10167;

    // 0x140fc6f5c: mov r10, qword ptr [rbp - 0x20]
    r10 = v9389;

    // 0x140fc6f64: mov rdi, qword ptr [rbp - 0x80]
    rdi = v8492;

    // 0x140fc6f68: sub rdi, rax
    rdi = v10183;

    // 0x140fc6f6b: add rax, rsi
    rax = v10179;

    // 0x140fc6f6e: sub rdi, rsi
    rdi = v10185;

    // 0x140fc6f71: add rsi, rdx
    rsi = v10155;

    // 0x140fc6f74: sub r8, rsi
    r8 = v10153;

    // 0x140fc6f77: mov rdx, rdi
    rdx = v10201;

    // 0x140fc6f7a: mov r11, qword ptr [rbp - 0x10]
    r11 = v9513;

    // 0x140fc6f82: add rax, rdx
    rax = v10229;

    // 0x140fc6f85: mov rsi, r8
    rsi = v10217;

    // 0x140fc6f88: sub rsi, rdx
    rsi = v10241;

    // 0x140fc6f8b: sub rdi, rdx
    rdi = v10201;

    // 0x140fc6f8e: mov rbx, qword ptr [rbp - 0x18]
    rbx = v9915;

    // 0x140fc6f96: add rax, rsi
    rax = v10261;

    // 0x140fc6f99: mov rdx, rdi
    rdx = v10251;

    // 0x140fc6f9c: sub rdx, rsi
    rdx = v10273;

    // 0x140fc6fa3: add rdx, rax
    rdx = v10265;

    // 0x140fc6fa6: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6808;

    // 0x140fc6fb1: mov r13, qword ptr [rbp - 0x68]
    r13 = v7066;

    // 0x140fc6fb5: mov rax, r13
    rax = v10319;

    // 0x140fc6fb8: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8533;

    // 0x140fc6fbf: sub rax, rdx
    rax = t205;

    // 0x140fc6fc6: mov r9, qword ptr [rbp - 0x98]
    r9 = v8505;

    // 0x140fc6fcd: sub r9, rdx
    r9 = t206;

    // 0x140fc6fd0: lea r8, [rax + rdx]
    r8 = v10323;

    // 0x140fc6fd4: sub r9, rax
    r9 = v10339;

    // 0x140fc6fd7: mov rdx, r11
    rdx = v10227;

    // 0x140fc6fda: or rdx, r10
    rdx = v10177;

    // 0x140fc6fdd: mov rsi, rbx
    rsi = v10259;

    // 0x140fc6fe0: or rsi, r14
    rsi = v9986;

    // 0x140fc6fe3: or rsi, rdx
    rsi = v10359;

    // 0x140fc6fea: add r9, r8
    r9 = v10347;

    // 0x140fc6ff1: mov rax, r12
    rax = v10121;

    // 0x140fc6ff4: mov r9, qword ptr [rbp - 0xa8]
    r9 = v8546;

    // 0x140fc6ffb: or rax, r9
    rax = v10407;

    // 0x140fc6ffe: lea r8, [r12 + r9]
    r8 = v10407;

    // 0x140fc7002: mov r10, r8
    r10 = v10416;

    // 0x140fc7012: mov r11, r12
    r11 = v10121;

    // 0x140fc7018: and r10, rax
    r10 = t207;

    // 0x140fc701f: shr r9, 0x25
    r9 = t208;

    // 0x140fc7026: or ebx, r9d
    rbx = t209;

    // 0x140fc702c: adc r12d, r9d
    r12 = t210;

    // 0x140fc7035: sbb r12d, ebx
    r12 = t211;

    // 0x140fc7038: shl r12, 0x25
    r12 = t212;

    // 0x140fc703c: or r12, r8
    r12 = v10511;

    // 0x140fc703f: mov r8, r13
    r8 = v10319;

    // 0x140fc7042: sub r8, r12
    r8 = t213;

    // 0x140fc7049: mov r9, qword ptr [rbp - 0xb0]
    r9 = v8520;

    // 0x140fc7050: sub r9, r12
    r9 = t214;

    // 0x140fc7053: sub r9, r8
    r9 = v10541;

    // 0x140fc705a: add r9, r8
    r9 = v10535;

    // 0x140fc705d: add r9, r12
    r9 = v10518;

    // 0x140fc7071: mov rax, qword ptr [rbp - 0xc0]
    rax = v7682;

    // 0x140fc707c: mov r10, qword ptr [rbp - 0x58]
    r10 = v7232;

    // 0x140fc7080: sub rax, r10
    rax = v10590;

    // 0x140fc7083: mov r11, qword ptr [rbp - 0x28]
    r11 = v9004;

    // 0x140fc708b: add r10, rax
    r10 = v10608;

    // 0x140fc708e: sub r8, r10
    r8 = v10592;

    // 0x140fc7091: mov rbx, qword ptr [rbp - 8]
    rbx = v9094;

    // 0x140fc7099: mov r9, qword ptr [rbp - 0x48]
    r9 = v8128;

    // 0x140fc709d: sub r9, r10
    r9 = v10634;

    // 0x140fc70a0: add r10, r8
    r10 = v10630;

    // 0x140fc70a3: add rax, r8
    rax = v10630;

    // 0x140fc70a6: sub r9, r8
    r9 = v10636;

    // 0x140fc70b0: add r10, rdx
    r10 = v10676;

    // 0x140fc70b3: sub r9, rdx
    r9 = v10660;

    // 0x140fc70b6: sub rax, rdx
    rax = v10668;

    // 0x140fc70b9: mov r12, qword ptr [rbp - 0x18]
    r12 = v9915;

    // 0x140fc70c1: add r10, r9
    r10 = v10706;

    // 0x140fc70c4: sub rax, r9
    rax = v10696;

    // 0x140fc70cb: add rax, r10
    rax = v10710;

    // 0x140fc70e3: mov r8, qword ptr [rbp - 0x30]
    r8 = v8606;

    // 0x140fc70e7: sub rax, r8
    rax = v10751;

    // 0x140fc70fb: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8572;

    // 0x140fc7102: sub rcx, r8
    rcx = v10782;

    // 0x140fc7105: sub rcx, rdx
    rcx = v10784;

    // 0x140fc710c: add rcx, rdx
    rcx = v10778;

    // 0x140fc710f: add rcx, r8
    rcx = v10758;

    // 0x140fc7119: mov rcx, qword ptr [rbp - 0x88]
    rcx = v9123;

    // 0x140fc7120: sub r15, rcx
    r15 = t215;

    // 0x140fc712d: add rax, r15
    rax = t216;

    // 0x140fc7130: add rcx, qword ptr [rbp - 0x38]
    rcx = t217;

    // 0x140fc7134: mov rdx, rcx
    rdx = v10851;

    // 0x140fc7141: add rcx, rdx
    rcx = t218;

    // 0x140fc7144: mov r10, qword ptr [rbp - 0x10]
    r10 = v9513;

    // 0x140fc714c: add rcx, rax
    rcx = v10863;

    // 0x140fc7160: mov rax, qword ptr [rbp - 0xa0]
    rax = v8757;

    // 0x140fc7183: add rax, rdx
    rax = v10910;

    // 0x140fc718a: sub rdx, rax
    rdx = v10906;

    // 0x140fc7197: add rsi, rdx
    rsi = v10932;

    // 0x140fc719e: sub rdx, rsi
    rdx = v10924;

    // 0x140fc71ab: add r8, rdx
    r8 = v10954;

    // 0x140fc71b3: sub rdx, r8
    rdx = v10946;

    // 0x140fc71c0: add r9, rdx
    r9 = v10976;

    // 0x140fc71c7: sub rdx, r9
    rdx = v10968;

    // 0x140fc71d4: add r10, rdx
    r10 = v10998;

    // 0x140fc71db: sub rdx, r10
    rdx = v10990;

    // 0x140fc71e8: add r11, rdx
    r11 = v11020;

    // 0x140fc71ef: add rcx, qword ptr [rbp - 0xc8]
    rcx = v6695;

    // 0x140fc71f6: add rcx, rax
    rcx = v11034;

    // 0x140fc71f9: add rcx, rsi
    rcx = v11042;

    // 0x140fc71fc: add rcx, r8
    rcx = v11050;

    // 0x140fc71ff: add rcx, r9
    rcx = v11058;

    // 0x140fc7202: add rcx, r10
    rcx = v11066;

    // 0x140fc7205: add rcx, r11
    rcx = v11074;

    // 0x140fc7219: mov r12, rdi
    r12 = v10295;

    // 0x140fc7223: pop rbp
    rbp = v6529;

    // 0x14045f6e6: mov rsp, r12
    rsp = v11108;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10287;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10386;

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
    r9 = v10569;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10730;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v5967;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6029;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6062;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6093;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10812;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11142;

    // 0x14014ff7b: mov rax, rcx
    rax = v11136;

    // 0x14014ff88: mov r10, rsi
    r10 = v11270;

    // 0x14014ff8b: imul r10, r8
    r10 = t219;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11278;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t220;

    // 0x14014ff96: mov rcx, r10
    rcx = v11278;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t221;

    // 0x14014ff9d: shr rbx, cl
    rbx = t222;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11192;

    // 0x14014ffa3: xor rbx, r10
    rbx = t223;

    // 0x14014ffa6: imul rbx, r8
    rbx = t224;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t225;

    // 0x14014ffb1: or rax, r9
    rax = v11166;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t226;

    // 0x14014ffc9: neg rcx
    rcx = t227;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t228;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t229;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t230;

    // 0x14014fff8: imul rdx, rbx
    rdx = t231;

    // 0x140150003: sub r9, rdx
    r9 = t232;

    // 0x140150006: mov rdx, rax
    rdx = v11334;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t233;
    *(uint8_t*)0x7fff001fee4e = t234;
    *(uint8_t*)0x7fff001fee4d = t235;
    *(uint8_t*)0x7fff001fee4c = t236;
    *(uint8_t*)0x7fff001fee4b = t237;
    *(uint8_t*)0x7fff001fee4a = t238;
    *(uint8_t*)0x7fff001fee49 = t239;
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
    *(uint8_t*)0x7fff001fee77 = t240;
    *(uint8_t*)0x7fff001fee76 = t241;
    *(uint8_t*)0x7fff001fee75 = t242;
    *(uint8_t*)0x7fff001fee74 = t243;
    *(uint8_t*)0x7fff001fee73 = t244;
    *(uint8_t*)0x7fff001fee72 = t245;
    *(uint8_t*)0x7fff001fee71 = t246;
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
    *(uint8_t*)0x7fff001fee97 = t247;
    *(uint8_t*)0x7fff001fee96 = t248;
    *(uint8_t*)0x7fff001fee95 = t249;
    *(uint8_t*)0x7fff001fee94 = t250;
    *(uint8_t*)0x7fff001fee93 = t251;
    *(uint8_t*)0x7fff001fee92 = t252;
    *(uint8_t*)0x7fff001fee91 = t253;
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
    *(uint8_t*)0x7fff001feecf = t254;
    *(uint8_t*)0x7fff001feece = t255;
    *(uint8_t*)0x7fff001feecd = t256;
    *(uint8_t*)0x7fff001feecc = t257;
    *(uint8_t*)0x7fff001feecb = t258;
    *(uint8_t*)0x7fff001feeca = t259;
    *(uint8_t*)0x7fff001feec9 = t260;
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
    *(uint8_t*)0x7fff001fee27 = t261;
    *(uint8_t*)0x7fff001fee26 = t262;
    *(uint8_t*)0x7fff001fee25 = t263;
    *(uint8_t*)0x7fff001fee24 = t264;
    *(uint8_t*)0x7fff001fee23 = t265;
    *(uint8_t*)0x7fff001fee22 = t266;
    *(uint8_t*)0x7fff001fee21 = t267;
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
    *(uint8_t*)0x7fff001fef2f = t268;
    *(uint8_t*)0x7fff001fef2e = t269;
    *(uint8_t*)0x7fff001fef2d = t270;
    *(uint8_t*)0x7fff001fef2c = t271;
    *(uint8_t*)0x7fff001fef2b = t272;
    *(uint8_t*)0x7fff001fef2a = t273;
    *(uint8_t*)0x7fff001fef29 = t274;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t275;
    *(uint8_t*)0x7fff001fef3e = t276;
    *(uint8_t*)0x7fff001fef3d = t277;
    *(uint8_t*)0x7fff001fef3c = t278;
    *(uint8_t*)0x7fff001fef3b = t279;
    *(uint8_t*)0x7fff001fef3a = t280;
    *(uint8_t*)0x7fff001fef39 = t281;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t282;
    *(uint8_t*)0x7fff001fef46 = t283;
    *(uint8_t*)0x7fff001fef45 = t284;
    *(uint8_t*)0x7fff001fef44 = t285;
    *(uint8_t*)0x7fff001fef43 = t286;
    *(uint8_t*)0x7fff001fef42 = t287;
    *(uint8_t*)0x7fff001fef41 = t288;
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
    *(uint8_t*)0x7fff001fef67 = t289;
    *(uint8_t*)0x7fff001fef66 = t290;
    *(uint8_t*)0x7fff001fef65 = t291;
    *(uint8_t*)0x7fff001fef64 = t292;
    *(uint8_t*)0x7fff001fef63 = t293;
    *(uint8_t*)0x7fff001fef62 = t294;
    *(uint8_t*)0x7fff001fef61 = t295;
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
    *(uint8_t*)0x7fff001fef97 = t296;
    *(uint8_t*)0x7fff001fef96 = t297;
    *(uint8_t*)0x7fff001fef95 = t298;
    *(uint8_t*)0x7fff001fef94 = t299;
    *(uint8_t*)0x7fff001fef93 = t300;
    *(uint8_t*)0x7fff001fef92 = t301;
    *(uint8_t*)0x7fff001fef91 = t302;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t303;
    *(uint8_t*)0x7fff001fef9e = t304;
    *(uint8_t*)0x7fff001fef9d = t305;
    *(uint8_t*)0x7fff001fef9c = t306;
    *(uint8_t*)0x7fff001fef9b = t307;
    *(uint8_t*)0x7fff001fef9a = t308;
    *(uint8_t*)0x7fff001fef99 = t309;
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
    *(uint8_t*)0x7fff001fefb7 = t310;
    *(uint8_t*)0x7fff001fefb6 = t311;
    *(uint8_t*)0x7fff001fefb5 = t312;
    *(uint8_t*)0x7fff001fefb4 = t313;
    *(uint8_t*)0x7fff001fefb3 = t314;
    *(uint8_t*)0x7fff001fefb2 = t315;
    *(uint8_t*)0x7fff001fefb1 = t316;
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

    // 0x1403b3f61: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401bca69: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401bca7a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1423b6ea3: push rbp
    *(uint8_t*)0x7fff001fee37 = t289;
    *(uint8_t*)0x7fff001fee36 = t290;
    *(uint8_t*)0x7fff001fee35 = t291;
    *(uint8_t*)0x7fff001fee34 = t292;
    *(uint8_t*)0x7fff001fee33 = t293;
    *(uint8_t*)0x7fff001fee32 = t294;
    *(uint8_t*)0x7fff001fee31 = t295;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1423b6ecf: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8f46ee604476d258;

    // 0x1423b6eed: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb01d944b54042ce6;

    // 0x1423b6f00: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb01d944b54042ce5;

    // 0x1423b6f06: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v2862;

    // 0x1423b6f16: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v2822;

    // 0x1423b6f47: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2941;

    // 0x1423b6f5b: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0xdc;
    *(uint8_t*)0x7fff001fed46 = 0x62;
    *(uint8_t*)0x7fff001fed45 = 0x3f;
    *(uint8_t*)0x7fff001fed44 = 0x64;
    *(uint8_t*)0x7fff001fed43 = 0xd0;
    *(uint8_t*)0x7fff001fed42 = 0xb;
    *(uint8_t*)0x7fff001fed41 = 0xd8;
    *(uint64_t*)0x7fff001fed40 = v2962;

    // 0x1423b6f98: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t317;
    *(uint8_t*)0x7fff001fed4e = t318;
    *(uint8_t*)0x7fff001fed4d = t319;
    *(uint8_t*)0x7fff001fed4c = t320;
    *(uint8_t*)0x7fff001fed4b = t321;
    *(uint8_t*)0x7fff001fed4a = t322;
    *(uint8_t*)0x7fff001fed49 = t323;
    *(uint64_t*)0x7fff001fed48 = v3025;

    // 0x1423b6fa7: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t324;
    *(uint8_t*)0x7fff001fed2e = t325;
    *(uint8_t*)0x7fff001fed2d = t326;
    *(uint8_t*)0x7fff001fed2c = t327;
    *(uint8_t*)0x7fff001fed2b = t328;
    *(uint8_t*)0x7fff001fed2a = t329;
    *(uint8_t*)0x7fff001fed29 = t330;
    *(uint64_t*)0x7fff001fed28 = v3044;

    // 0x1423b6fb4: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v2824;

    // 0x1423b6fbe: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3084;

    // 0x1423b6fcc: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf1b0811d187e2839;

    // 0x1423b6fdf: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf1b0811d187e283a;

    // 0x1423b706a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3260;

    // 0x1423b7075: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3287;

    // 0x1423b70e4: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b70ec: cmp rsi, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b7117: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v3495;

    // 0x1423b7208: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v3794;

    // 0x1423b7212: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0xec;
    *(uint8_t*)0x7fff001fed56 = 0x16;
    *(uint8_t*)0x7fff001fed55 = 0x43;
    *(uint8_t*)0x7fff001fed54 = 0xc9;
    *(uint8_t*)0x7fff001fed53 = 0xa0;
    *(uint8_t*)0x7fff001fed52 = 0xb6;
    *(uint8_t*)0x7fff001fed51 = 0x9a;
    *(uint64_t*)0x7fff001fed50 = v3813;

    // 0x1423b7268: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x90ae00e4585c9b18;

    // 0x1423b7278: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3929;

    // 0x1423b733d: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v4157;

    // 0x1423b735b: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v3605;

    // 0x1423b7393: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd42620e5affb12cd;

    // 0x1423b73c8: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4322;

    // 0x1423b74bb: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4608;

    // 0x1423b74d6: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t331;
    *(uint8_t*)0x7fff001fed96 = t332;
    *(uint8_t*)0x7fff001fed95 = t333;
    *(uint8_t*)0x7fff001fed94 = t334;
    *(uint8_t*)0x7fff001fed93 = t335;
    *(uint8_t*)0x7fff001fed92 = t336;
    *(uint8_t*)0x7fff001fed91 = t337;
    *(uint64_t*)0x7fff001fed90 = v4446;

    // 0x1423b750f: cmp r9, rcx
    *(bytes<0>*)<sym> = t338;

    // 0x1423b7523: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4728;

    // 0x1423b755c: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v4396;

    // 0x1423b7566: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v4625;

    // 0x1423b7663: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v5119;

    // 0x1423b7667: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x1423b7697: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5185;

    // 0x1423b76a5: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x1423b76ad: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v5227;

    // 0x1423b76c1: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t339;
    *(uint8_t*)0x7fff001fedb6 = t340;
    *(uint8_t*)0x7fff001fedb5 = t341;
    *(uint8_t*)0x7fff001fedb4 = t342;
    *(uint8_t*)0x7fff001fedb3 = t343;
    *(uint8_t*)0x7fff001fedb2 = t344;
    *(uint8_t*)0x7fff001fedb1 = t345;
    *(uint64_t*)0x7fff001fedb0 = v5242;

    // 0x1423b76cd: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t346;
    *(uint8_t*)0x7fff001feda6 = t347;
    *(uint8_t*)0x7fff001feda5 = t348;
    *(uint8_t*)0x7fff001feda4 = t349;
    *(uint8_t*)0x7fff001feda3 = t350;
    *(uint8_t*)0x7fff001feda2 = t351;
    *(uint8_t*)0x7fff001feda1 = t352;
    *(uint64_t*)0x7fff001feda0 = v5255;

    // 0x1423b76dc: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t353;
    *(uint8_t*)0x7fff001fee0e = t354;
    *(uint8_t*)0x7fff001fee0d = t355;
    *(uint8_t*)0x7fff001fee0c = t356;
    *(uint8_t*)0x7fff001fee0b = t357;
    *(uint8_t*)0x7fff001fee0a = t358;
    *(uint8_t*)0x7fff001fee09 = t359;
    *(uint64_t*)0x7fff001fee08 = v5268;

    // 0x1423b76e8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t360;
    *(uint8_t*)0x7fff001fed9e = t361;
    *(uint8_t*)0x7fff001fed9d = t362;
    *(uint8_t*)0x7fff001fed9c = t363;
    *(uint8_t*)0x7fff001fed9b = t364;
    *(uint8_t*)0x7fff001fed9a = t365;
    *(uint8_t*)0x7fff001fed99 = t366;
    *(uint64_t*)0x7fff001fed98 = v5281;

    // 0x1423b7701: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5298;

    // 0x1423b7717: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5315;

    // 0x1423b7753: mov qword ptr [r12 + rcx], r15
    *(uint8_t*)0x7fff001fed27 = 0xc8;
    *(uint8_t*)0x7fff001fed26 = 0xe7;
    *(uint8_t*)0x7fff001fed25 = 0x6a;
    *(uint8_t*)0x7fff001fed24 = 0x46;
    *(uint8_t*)0x7fff001fed23 = 0x38;
    *(uint8_t*)0x7fff001fed22 = 0xf9;
    *(uint8_t*)0x7fff001fed21 = 0xbe;
    *(uint64_t*)0x7fff001fed20 = v5372;

    // 0x1423b779a: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v5385;

    // 0x1423b77a4: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5495;

    // 0x1423b7810: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fee40 = v5503;

    // 0x1423b7814: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t367;
    *(uint8_t*)0x7fff001fee4e = t368;
    *(uint8_t*)0x7fff001fee4d = t369;
    *(uint8_t*)0x7fff001fee4c = t370;
    *(uint8_t*)0x7fff001fee4b = t371;
    *(uint8_t*)0x7fff001fee4a = t372;
    *(uint8_t*)0x7fff001fee49 = t373;
    *(uint64_t*)0x7fff001fee48 = v5663;

    // 0x1423b7848: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t374;
    *(uint8_t*)0x7fff001fee76 = t375;
    *(uint8_t*)0x7fff001fee75 = t376;
    *(uint8_t*)0x7fff001fee74 = t377;
    *(uint8_t*)0x7fff001fee73 = t378;
    *(uint8_t*)0x7fff001fee72 = t379;
    *(uint8_t*)0x7fff001fee71 = t380;
    *(uint64_t*)0x7fff001fee70 = v5739;

    // 0x1423b7876: cmp r15, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b7883: cmp r15, rdx
    *(bytes<0>*)<sym> = v5784;

    // 0x1423b78a1: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t381;
    *(uint8_t*)0x7fff001fef2e = t382;
    *(uint8_t*)0x7fff001fef2d = t383;
    *(uint8_t*)0x7fff001fef2c = t384;
    *(uint8_t*)0x7fff001fef2b = t385;
    *(uint8_t*)0x7fff001fef2a = t386;
    *(uint8_t*)0x7fff001fef29 = t387;
    *(uint64_t*)0x7fff001fef28 = v5875;

    // 0x1423b78d5: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v5942;

    // 0x1423b78eb: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t388;
    *(uint8_t*)0x7fff001fef3e = t389;
    *(uint8_t*)0x7fff001fef3d = t390;
    *(uint8_t*)0x7fff001fef3c = t391;
    *(uint8_t*)0x7fff001fef3b = t392;
    *(uint8_t*)0x7fff001fef3a = t393;
    *(uint8_t*)0x7fff001fef39 = t394;
    *(uint64_t*)0x7fff001fef38 = v5967;

    // 0x1423b792c: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t395;
    *(uint8_t*)0x7fff001fef46 = t396;
    *(uint8_t*)0x7fff001fef45 = t397;
    *(uint8_t*)0x7fff001fef44 = t398;
    *(uint8_t*)0x7fff001fef43 = t399;
    *(uint8_t*)0x7fff001fef42 = t400;
    *(uint8_t*)0x7fff001fef41 = t401;
    *(uint64_t*)0x7fff001fef40 = v6029;

    // 0x1423b7951: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t402;
    *(uint8_t*)0x7fff001fef96 = t403;
    *(uint8_t*)0x7fff001fef95 = t404;
    *(uint8_t*)0x7fff001fef94 = t405;
    *(uint8_t*)0x7fff001fef93 = t406;
    *(uint8_t*)0x7fff001fef92 = t407;
    *(uint8_t*)0x7fff001fef91 = t408;
    *(uint64_t*)0x7fff001fef90 = v6062;

    // 0x1423b7975: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t409;
    *(uint8_t*)0x7fff001fef9e = t410;
    *(uint8_t*)0x7fff001fef9d = t411;
    *(uint8_t*)0x7fff001fef9c = t412;
    *(uint8_t*)0x7fff001fef9b = t413;
    *(uint8_t*)0x7fff001fef9a = t414;
    *(uint8_t*)0x7fff001fef99 = t415;
    *(uint64_t*)0x7fff001fef98 = v6093;

    // 0x1423b7992: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t416;
    *(uint8_t*)0x7fff001fefb6 = t417;
    *(uint8_t*)0x7fff001fefb5 = t418;
    *(uint8_t*)0x7fff001fefb4 = t419;
    *(uint8_t*)0x7fff001fefb3 = t420;
    *(uint8_t*)0x7fff001fefb2 = t421;
    *(uint8_t*)0x7fff001fefb1 = t422;
    *(uint64_t*)0x7fff001fefb0 = v6128;

    // 0x1423b79fb: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6237;

    // 0x1423b7a0d: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6256;

    // 0x1423b7a1f: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6269;

    // 0x1423b7a3b: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v6292;

    // 0x140fc63fd: push rbp
    *(uint8_t*)0x7fff001fee37 = t423;
    *(uint8_t*)0x7fff001fee36 = t424;
    *(uint8_t*)0x7fff001fee35 = t425;
    *(uint8_t*)0x7fff001fee34 = t426;
    *(uint8_t*)0x7fff001fee33 = t427;
    *(uint8_t*)0x7fff001fee32 = t428;
    *(uint8_t*)0x7fff001fee31 = t429;
    *(uint64_t*)0x7fff001fee30 = v6529;

    // 0x140fc642f: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe47f1c20b5e821ff;

    // 0x140fc6442: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe47f1c20b5e82200;

    // 0x140fc6479: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v6648;

    // 0x140fc648d: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6676;

    // 0x140fc64ac: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t430;
    *(uint8_t*)0x7fff001fedee = t431;
    *(uint8_t*)0x7fff001feded = t432;
    *(uint8_t*)0x7fff001fedec = t433;
    *(uint8_t*)0x7fff001fedeb = t434;
    *(uint8_t*)0x7fff001fedea = t435;
    *(uint8_t*)0x7fff001fede9 = t436;
    *(uint64_t*)0x7fff001fede8 = v6711;

    // 0x140fc64d7: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v6638;

    // 0x140fc64e8: cmp r11, r8
    *(bytes<0>*)<sym> = 0x93a81f9a24124f3e;

    // 0x140fc6509: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v6695;

    // 0x140fc653c: cmp r11, r10
    *(bytes<0>*)<sym> = 0x2c8bbba83a348964;

    // 0x140fc6555: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v6886;

    // 0x140fc655c: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v6943;

    // 0x140fc6570: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v6808;

    // 0x140fc658e: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v6867;

    // 0x140fc65a0: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v7036;

    // 0x140fc65be: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xdb;
    *(uint8_t*)0x7fff001fedce = 0xe8;
    *(uint8_t*)0x7fff001fedcd = 0xd1;
    *(uint8_t*)0x7fff001fedcc = 0x7e;
    *(uint8_t*)0x7fff001fedcb = 0x39;
    *(uint8_t*)0x7fff001fedca = 0x95;
    *(uint8_t*)0x7fff001fedc9 = 0x5d;
    *(uint64_t*)0x7fff001fedc8 = v7066;

    // 0x140fc65dc: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x16;
    *(uint8_t*)0x7fff001fede6 = 0xd2;
    *(uint8_t*)0x7fff001fede5 = 0x6;
    *(uint8_t*)0x7fff001fede4 = 0xdf;
    *(uint8_t*)0x7fff001fede3 = 0xda;
    *(uint8_t*)0x7fff001fede2 = 0x47;
    *(uint8_t*)0x7fff001fede1 = 0xb0;
    *(uint64_t*)0x7fff001fede0 = v6558;

    // 0x140fc6669: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v7254;

    // 0x140fc66e7: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc66ee: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x5c34f;

    // 0x140fc672d: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc673c: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc6746: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x2a54cf;

    // 0x140fc676d: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xc7;
    *(uint8_t*)0x7fff001fed76 = 0x76;
    *(uint8_t*)0x7fff001fed75 = 0xea;
    *(uint8_t*)0x7fff001fed74 = 0x95;
    *(uint8_t*)0x7fff001fed73 = 0x33;
    *(uint8_t*)0x7fff001fed72 = 0xc5;
    *(uint8_t*)0x7fff001fed71 = 0xc3;
    *(uint64_t*)0x7fff001fed70 = v7682;

    // 0x140fc6774: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7232;

    // 0x140fc67fd: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc6806: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc6842: test r14d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc6852: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc6864: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc6872: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc689d: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x8c;
    *(uint8_t*)0x7fff001fedee = 0x6;
    *(uint8_t*)0x7fff001feded = 0x26;
    *(uint8_t*)0x7fff001fedec = 0xd6;
    *(uint8_t*)0x7fff001fedeb = 0x46;
    *(uint8_t*)0x7fff001fedea = 0x2b;
    *(uint8_t*)0x7fff001fede9 = 0xe5;
    *(uint64_t*)0x7fff001fede8 = v8128;

    // 0x140fc69b7: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0xc2;
    *(uint8_t*)0x7fff001fedfe = 0x95;
    *(uint8_t*)0x7fff001fedfd = 0x22;
    *(uint8_t*)0x7fff001fedfc = 0x2;
    *(uint8_t*)0x7fff001fedfb = 0xba;
    *(uint8_t*)0x7fff001fedfa = 0x6f;
    *(uint8_t*)0x7fff001fedf9 = 0x59;
    *(uint64_t*)0x7fff001fedf8 = v8479;

    // 0x140fc69bf: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t437;
    *(uint8_t*)0x7fff001fedb6 = t438;
    *(uint8_t*)0x7fff001fedb5 = t439;
    *(uint8_t*)0x7fff001fedb4 = t440;
    *(uint8_t*)0x7fff001fedb3 = t441;
    *(uint8_t*)0x7fff001fedb2 = t442;
    *(uint8_t*)0x7fff001fedb1 = t443;
    *(uint64_t*)0x7fff001fedb0 = v8492;

    // 0x140fc69c7: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t444;
    *(uint8_t*)0x7fff001fed9e = t445;
    *(uint8_t*)0x7fff001fed9d = t446;
    *(uint8_t*)0x7fff001fed9c = t447;
    *(uint8_t*)0x7fff001fed9b = t448;
    *(uint8_t*)0x7fff001fed9a = t449;
    *(uint8_t*)0x7fff001fed99 = t450;
    *(uint64_t*)0x7fff001fed98 = v8505;

    // 0x140fc69dc: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t451;
    *(uint8_t*)0x7fff001fed86 = t452;
    *(uint8_t*)0x7fff001fed85 = t453;
    *(uint8_t*)0x7fff001fed84 = t454;
    *(uint8_t*)0x7fff001fed83 = t455;
    *(uint8_t*)0x7fff001fed82 = t456;
    *(uint8_t*)0x7fff001fed81 = t457;
    *(uint64_t*)0x7fff001fed80 = v8520;

    // 0x140fc69ea: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t458;
    *(uint8_t*)0x7fff001feda6 = t459;
    *(uint8_t*)0x7fff001feda5 = t460;
    *(uint8_t*)0x7fff001feda4 = t461;
    *(uint8_t*)0x7fff001feda3 = t462;
    *(uint8_t*)0x7fff001feda2 = t463;
    *(uint8_t*)0x7fff001feda1 = t464;
    *(uint64_t*)0x7fff001feda0 = v8533;

    // 0x140fc69f8: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t465;
    *(uint8_t*)0x7fff001fed8e = t466;
    *(uint8_t*)0x7fff001fed8d = t467;
    *(uint8_t*)0x7fff001fed8c = t468;
    *(uint8_t*)0x7fff001fed8b = t469;
    *(uint8_t*)0x7fff001fed8a = t470;
    *(uint8_t*)0x7fff001fed89 = t471;
    *(uint64_t*)0x7fff001fed88 = v8546;

    // 0x140fc6a06: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t472;
    *(uint8_t*)0x7fff001fedbe = t473;
    *(uint8_t*)0x7fff001fedbd = t474;
    *(uint8_t*)0x7fff001fedbc = t475;
    *(uint8_t*)0x7fff001fedbb = t476;
    *(uint8_t*)0x7fff001fedba = t477;
    *(uint8_t*)0x7fff001fedb9 = t478;
    *(uint64_t*)0x7fff001fedb8 = v8559;

    // 0x140fc6a11: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t479;
    *(uint8_t*)0x7fff001fed7e = t480;
    *(uint8_t*)0x7fff001fed7d = t481;
    *(uint8_t*)0x7fff001fed7c = t482;
    *(uint8_t*)0x7fff001fed7b = t483;
    *(uint8_t*)0x7fff001fed7a = t484;
    *(uint8_t*)0x7fff001fed79 = t485;
    *(uint64_t*)0x7fff001fed78 = v8572;

    // 0x140fc6a2a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8589;

    // 0x140fc6a40: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8606;

    // 0x140fc6a7f: mov qword ptr [rcx + r14], r10
    *(uint8_t*)0x7fff001fed67 = 0xdb;
    *(uint8_t*)0x7fff001fed66 = 0xe8;
    *(uint8_t*)0x7fff001fed65 = 0xd1;
    *(uint8_t*)0x7fff001fed64 = 0x7e;
    *(uint8_t*)0x7fff001fed63 = 0x39;
    *(uint8_t*)0x7fff001fed62 = 0x95;
    *(uint8_t*)0x7fff001fed61 = 0x5d;
    *(uint64_t*)0x7fff001fed60 = v8663;

    // 0x140fc6a99: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc7411e9a80c10e74;

    // 0x140fc6acb: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8757;

    // 0x140fc6ba2: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9004;

    // 0x140fc6bec: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9094;

    // 0x140fc6bfa: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t486;
    *(uint8_t*)0x7fff001fedae = t487;
    *(uint8_t*)0x7fff001fedad = t488;
    *(uint8_t*)0x7fff001fedac = t489;
    *(uint8_t*)0x7fff001fedab = t490;
    *(uint8_t*)0x7fff001fedaa = t491;
    *(uint8_t*)0x7fff001feda9 = t492;
    *(uint64_t*)0x7fff001feda8 = v9123;

    // 0x140fc6ce0: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9389;

    // 0x140fc6d25: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8242;

    // 0x140fc6d40: cmp r9, rax
    *(bytes<0>*)<sym> = 0x7b6de716a2041d8;

    // 0x140fc6d54: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9513;

    // 0x140fc6eaa: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9915;

    // 0x140fc6f22: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x64;
    *(uint8_t*)0x7fff001fedf6 = 0x5e;
    *(uint8_t*)0x7fff001fedf5 = 0x3c;
    *(uint8_t*)0x7fff001fedf4 = 0x9b;
    *(uint8_t*)0x7fff001fedf3 = 0x5c;
    *(uint8_t*)0x7fff001fedf2 = 0x78;
    *(uint8_t*)0x7fff001fedf1 = 0x8a;
    *(uint64_t*)0x7fff001fedf0 = v10083;

    // 0x140fc6faa: mov qword ptr [rdi], r13
    *(uint8_t*)0x7fff001fee47 = 0x64;
    *(uint8_t*)0x7fff001fee46 = 0x5e;
    *(uint8_t*)0x7fff001fee45 = 0x3c;
    *(uint8_t*)0x7fff001fee44 = 0x9b;
    *(uint8_t*)0x7fff001fee43 = 0x5c;
    *(uint8_t*)0x7fff001fee42 = 0x78;
    *(uint8_t*)0x7fff001fee41 = 0x8a;
    *(uint64_t*)0x7fff001fee40 = v10091;

    // 0x140fc6fad: mov qword ptr [rdi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v10287;

    // 0x140fc6fed: mov qword ptr [rdi + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t493;
    *(uint8_t*)0x7fff001fee76 = t494;
    *(uint8_t*)0x7fff001fee75 = t495;
    *(uint8_t*)0x7fff001fee74 = t496;
    *(uint8_t*)0x7fff001fee73 = t497;
    *(uint8_t*)0x7fff001fee72 = t498;
    *(uint8_t*)0x7fff001fee71 = t499;
    *(uint64_t*)0x7fff001fee70 = v10386;

    // 0x140fc7026: or ebx, r9d
    *(bytes<0>*)<sym> = t500;

    // 0x140fc7029: cmp r10, r11
    *(bytes<0>*)<sym> = v10439;

    // 0x140fc702c: adc r12d, r9d
    *(bytes<0>*)<sym> = t501;

    // 0x140fc7032: cmp r10, r8
    *(bytes<0>*)<sym> = v10439;

    // 0x140fc7035: sbb r12d, ebx
    *(bytes<0>*)<sym> = t502;

    // 0x140fc7060: mov qword ptr [rdi + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t503;
    *(uint8_t*)0x7fff001fef2e = t504;
    *(uint8_t*)0x7fff001fef2d = t505;
    *(uint8_t*)0x7fff001fef2c = t506;
    *(uint8_t*)0x7fff001fef2b = t507;
    *(uint8_t*)0x7fff001fef2a = t508;
    *(uint8_t*)0x7fff001fef29 = t509;
    *(uint64_t*)0x7fff001fef28 = v10569;

    // 0x140fc70ce: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10730;

    // 0x140fc7112: mov qword ptr [rdi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10812;

    // 0x140fc714f: mov qword ptr [rdi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t510;
    *(uint8_t*)0x7fff001fefde = t511;
    *(uint8_t*)0x7fff001fefdd = t512;
    *(uint8_t*)0x7fff001fefdc = t513;
    *(uint8_t*)0x7fff001fefdb = t514;
    *(uint8_t*)0x7fff001fefda = t515;
    *(uint8_t*)0x7fff001fefd9 = t516;
    *(uint64_t*)0x7fff001fefd8 = v10877;

    // 0x14045f6e9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xf6;
    *(uint64_t*)0x7fff001fee38 = 0x14045f6ee;

    // 0x14045f6f6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xf6;
    *(uint64_t*)0x7fff001feff8 = 0x14045f6fa;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t517;
    *(uint8_t*)0x7fff001feff6 = t518;
    *(uint8_t*)0x7fff001feff5 = t519;
    *(uint8_t*)0x7fff001feff4 = t520;
    *(uint8_t*)0x7fff001feff3 = t521;
    *(uint8_t*)0x7fff001feff2 = t522;
    *(uint8_t*)0x7fff001feff1 = t523;
    *(uint64_t*)0x7fff001feff0 = v11148;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t524;
    *(uint8_t*)0x7fff001fefee = t525;
    *(uint8_t*)0x7fff001fefed = t526;
    *(uint8_t*)0x7fff001fefec = t527;
    *(uint8_t*)0x7fff001fefeb = t528;
    *(uint8_t*)0x7fff001fefea = t529;
    *(uint8_t*)0x7fff001fefe9 = t530;
    *(uint64_t*)0x7fff001fefe8 = v11156;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t531;
    *(uint8_t*)0x7fff001fefe6 = t532;
    *(uint8_t*)0x7fff001fefe5 = t533;
    *(uint8_t*)0x7fff001fefe4 = t534;
    *(uint8_t*)0x7fff001fefe3 = t535;
    *(uint8_t*)0x7fff001fefe2 = t536;
    *(uint8_t*)0x7fff001fefe1 = t537;
    *(uint64_t*)0x7fff001fefe0 = v11188;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t538;
    *(uint8_t*)0x7fff001fefde = t539;
    *(uint8_t*)0x7fff001fefdd = t540;
    *(uint8_t*)0x7fff001fefdc = t541;
    *(uint8_t*)0x7fff001fefdb = t542;
    *(uint8_t*)0x7fff001fefda = t543;
    *(uint8_t*)0x7fff001fefd9 = t544;
    *(uint64_t*)0x7fff001fefd8 = v11186;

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
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;
```
