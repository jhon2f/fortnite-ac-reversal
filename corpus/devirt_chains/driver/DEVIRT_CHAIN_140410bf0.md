# Devirtualized pseudocode — chain driver_140410bf0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140410bf0` |
| seed | `0x6770b34db4bd7d31` |
| insns_emulated | `3502` |
| expected_insns | `835` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe19d4d24663fe148` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 796 |
| raw mem_writes | 6221 |
| stmts after lifting | 1891 |
| constant-only writes before fold | 1020 |
| constant-only writes after fold  | 1020 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 492 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.31 |

## Final register state (meta.final_regs)

```
   rax = 0xe19d4d24663fccee
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe19d4d24663fe14a
```

## CSE common sub-expressions

```
    t1 = (v4354 ^ v4350)
    t2 = (v4356 * v4350)
    t3 = (v4367 >> 0x3c)
    t4 = (v4376 >> 0x20)
    t5 = (v4378 >> (zext<64>(extract<7:0>(v4369)) & 0x3f))
    t6 = (v4385 ^ v4363)
    t7 = (v4401 ^ v4399)
    t8 = (v4403 * v4399)
    t9 = (v4414 >> 0x3c)
   t10 = (v4423 >> 0x20)
   t11 = (v4425 >> (zext<64>(extract<7:0>(v4416)) & 0x3f))
   t12 = (v4392 * v4350)
   t13 = (v4432 ^ v4410)
   t14 = (v4443 * v4399)
   t15 = (v4439 ^ v4450)
   t16 = (v4463 ^ v4461)
   t17 = (v4465 * v4461)
   t18 = (v4476 >> 0x3c)
   t19 = (v4485 >> 0x20)
   t20 = (v4487 >> (zext<64>(extract<7:0>(v4478)) & 0x3f))
   t21 = (v4501 + v4454)
   t22 = (v4494 ^ v4472)
   t23 = (v4511 * v4461)
   t24 = (v4518 ^ v4450)
   t25 = (v4529 ^ v4522)
   t26 = (v4540 ^ v4538)
   t27 = (v4542 * v4538)
   t28 = (v4553 >> 0x3c)
   t29 = (v4562 >> 0x20)
   t30 = (v4564 >> (zext<64>(extract<7:0>(v4555)) & 0x3f))
   t31 = (v4571 ^ v4549)
   t32 = (v4578 * v4538)
   t33 = (v4585 ^ v4450)
   t34 = (v4596 ^ v4589)
   t35 = (v4598 | v4531)
   t36 = concat(0x0, ((v4617 == 1) ? 0x1 : 0x0))
   t37 = (v4623 ^ v4621)
   t38 = (v4625 * v4621)
   t39 = (v4636 >> 0x3c)
   t40 = (v4645 >> 0x20)
   t41 = (v4647 >> (zext<64>(extract<7:0>(v4638)) & 0x3f))
   t42 = (v4654 ^ v4632)
   t43 = (v4661 * v4621)
   t44 = (v4668 ^ v4450)
   t45 = concat(0x0, ((v4687 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4693)
   t47 = (v4716 ^ v4714)
   t48 = (v4718 * v4714)
   t49 = (v4729 >> 0x3c)
   t50 = (v4738 >> 0x20)
   t51 = (v4740 >> (zext<64>(extract<7:0>(v4731)) & 0x3f))
   t52 = (v4747 ^ v4725)
   t53 = (v4763 ^ v4761)
   t54 = (v4765 * v4761)
   t55 = (v4776 >> 0x3c)
   t56 = (v4785 >> 0x20)
   t57 = (v4787 >> (zext<64>(extract<7:0>(v4778)) & 0x3f))
   t58 = (v4754 * v4714)
   t59 = (v4794 ^ v4772)
   t60 = (v4805 * v4761)
   t61 = (v4812 ^ v4801)
   t62 = (v4825 ^ v4823)
   t63 = (v4827 * v4823)
   t64 = (v4838 >> 0x3c)
   t65 = (v4847 >> 0x20)
   t66 = (v4849 >> (zext<64>(extract<7:0>(v4840)) & 0x3f))
   t67 = (v4863 ^ v4816)
   t68 = (v4856 ^ v4834)
   t69 = (v4883 * v4823)
   t70 = (v4890 ^ v4801)
   t71 = (v4901 ^ v4894)
   t72 = (v4925 ^ v4923)
   t73 = (v4927 * v4923)
   t74 = (v4938 >> 0x3c)
   t75 = (v4947 >> 0x20)
   t76 = (v4949 >> (zext<64>(extract<7:0>(v4940)) & 0x3f))
   t77 = (v4956 ^ v4934)
   t78 = (v4963 * v4923)
   t79 = (v4970 ^ v4801)
   t80 = (v4981 ^ v4974)
   t81 = (v4503 * v4701)
   t82 = (v5027 - v5003)
   t83 = (v5041 | v4865)
   t84 = (v5043 | v4990)
   t85 = concat(0x0, ((v5055 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5061)
   t87 = (v5071 ^ v5069)
   t88 = (v5073 * v5069)
   t89 = (v5084 >> 0x3c)
   t90 = (v5080 >> 0x20)
   t91 = (v5095 >> (zext<64>(extract<7:0>(v5088)) & 0x3f))
   t92 = (v5102 ^ v5086)
   t93 = (v5109 * v5069)
   t94 = (v5116 ^ v4801)
   t95 = (v5037 + v5003)
   t96 = (v5120 - v5127)
   t97 = (v5143 + v5135)
   t98 = (v5145 * v5062)
   t99 = (v5153 + v5127)
  t100 = (v5450 - v5168)
  t101 = (v5546 - v5168)
  t102 = (v5609 + v5561)
  t103 = (v5673 - v5168)
  t104 = (v5717 - v5665)
  t105 = (v5754 + v5746)
  t106 = (v5665 + v3288)
  t107 = (v5780 + v5772)
  t108 = (v5813 - v5815)
  t109 = (v5825 * v5817)
  t110 = (v5815 + v5827)
  t111 = (v5062 | v5009)
  t112 = (v5846 - v5831)
  t113 = (v5848 * v5839)
  t114 = (v5827 + v5862)
  t115 = (v5817 - v5892)
  t116 = -(v5856)
  t117 = (v5856 + v5862)
  t118 = (v5908 - v5862)
  t119 = (v6032 - v6034)
  t120 = concat(extract<63:8>(v5978), 0x1)
  t121 = concat(extract<63:8>(v5978), 0x1d)
  t122 = (v6089 + v6034)
  t123 = zext<?>(v6105)
  t124 = zext<?>(v6113)
  t125 = zext<?>(v6137)
  t126 = (v6170 >> 0x1e)
  t127 = zext<?>(v6179)
  t128 = zext<?>(v6182)
  t129 = concat(0x0, (((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0))
  t130 = concat(0x0, (((~(v6216) & ~(v6220)) == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v6224)
  t132 = zext<?>(v6235)
  t133 = zext<?>(v6243)
  t134 = zext<?>(v6252)
  t135 = zext<?>(v6261)
  t136 = (v6253 << 0x1e)
  t137 = (v6103 >> 0x3c)
  t138 = concat(0x0, extract<7:0>(v6290))
  t139 = concat(0x0, (((~(v6308) & ~(v6312)) == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v6316)
  t141 = concat(extract<63:8>(v6317), ((v6330 == 1) ? 0x1 : 0x0))
  t142 = concat(0x0, ((((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0) & ((v6330 == 1) ? 0x1 : 0x0)))
  t143 = concat(0x0, (((((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0) & ((v6330 == 1) ? 0x1 : 0x0)) | (((~(v6308) & ~(v6312)) == 1) ? 0x1 : 0x0)))
  t144 = concat(extract<63:8>(v6262), (((~(v6350) & ~(v6354)) == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v6358)
  t146 = zext<?>(v6367)
  t147 = concat(extract<63:8>(v6236), ((v6381 == 1) ? 0x1 : 0x0))
  t148 = concat(0x0, (extract<7:0>(v6290) + (((((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0) & ((v6330 == 1) ? 0x1 : 0x0)) | (((~(v6308) & ~(v6312)) == 1) ? 0x1 : 0x0))))
  t149 = concat(0x0, ((((~(v6216) & ~(v6220)) == 1) ? 0x1 : 0x0) & ((v6381 == 1) ? 0x1 : 0x0)))
  t150 = concat(0x0, (((((~(v6216) & ~(v6220)) == 1) ? 0x1 : 0x0) & ((v6381 == 1) ? 0x1 : 0x0)) | (((~(v6350) & ~(v6354)) == 1) ? 0x1 : 0x0)))
  t151 = concat(0x0, ((((((~(v6216) & ~(v6220)) == 1) ? 0x1 : 0x0) & ((v6381 == 1) ? 0x1 : 0x0)) | (((~(v6350) & ~(v6354)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6290)))
  t152 = concat(0x0, ((extract<7:0>(v6290) + (((((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0) & ((v6330 == 1) ? 0x1 : 0x0)) | (((~(v6308) & ~(v6312)) == 1) ? 0x1 : 0x0))) - ((((((~(v6216) & ~(v6220)) == 1) ? 0x1 : 0x0) & ((v6381 == 1) ? 0x1 : 0x0)) | (((~(v6350) & ~(v6354)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6290))))
  t153 = (v6431 & v6276)
  t154 = zext<?>(v6441)
  t155 = (v6442 << 0x3c)
  t156 = (v6433 | v6444)
  t157 = (v6458 - v6451)
  t158 = (v6468 + v6451)
  t159 = (v6480 | v4865)
  t160 = concat(extract<63:8>(v6451), 0x0)
  t161 = (v6482 | v4903)
  t162 = concat(0x840c91f0664591, ((v6505 == 0) ? 0x1 : 0x0))
  t163 = concat(0x840c91f0664591, (((v6505 == 0) ? 0x1 : 0x0) & 0x1c))
  t164 = (v6575 * v6577)
  t165 = (v6583 + v6579)
  t166 = zext<?>(v6599)
  t167 = zext<?>(v6611)
  t168 = zext<?>(v6638)
  t169 = (v6661 * v6650)
  t170 = (v6669 + v6659)
  t171 = zext<?>(v6692)
  t172 = zext<?>(v6712)
  t173 = (v6720 * v6704)
  t174 = (v6793 * v6607)
  t175 = (v6579 - v6595)
  t176 = (v6807 + v6799)
  t177 = (v6809 * v6609)
  t178 = (v6799 - v6817)
  t179 = (v6829 + v6821)
  t180 = (v6851 + v6843)
  t181 = (v6873 + v6865)
  t182 = (v6895 + v6887)
  t183 = (v6795 + v2792)
  t184 = (v6909 + v6595)
  t185 = (v6917 + v6817)
  t186 = (v6965 + v6957)
  t187 = (v6967 + v6509)
  t188 = extract<63:56>(v2048)
  t189 = extract<55:48>(v2048)
  t190 = extract<47:40>(v2048)
  t191 = extract<39:32>(v2048)
  t192 = extract<31:24>(v2048)
  t193 = extract<23:16>(v2048)
  t194 = extract<15:8>(v2048)
  t195 = extract<63:56>(v2050)
  t196 = extract<55:48>(v2050)
  t197 = extract<47:40>(v2050)
  t198 = extract<39:32>(v2050)
  t199 = extract<31:24>(v2050)
  t200 = extract<23:16>(v2050)
  t201 = extract<15:8>(v2050)
  t202 = extract<63:56>(v2054)
  t203 = extract<55:48>(v2054)
  t204 = extract<47:40>(v2054)
  t205 = extract<39:32>(v2054)
  t206 = extract<31:24>(v2054)
  t207 = extract<23:16>(v2054)
  t208 = extract<15:8>(v2054)
  t209 = extract<63:56>(v2058)
  t210 = extract<55:48>(v2058)
  t211 = extract<47:40>(v2058)
  t212 = extract<39:32>(v2058)
  t213 = extract<31:24>(v2058)
  t214 = extract<23:16>(v2058)
  t215 = extract<15:8>(v2058)
  t216 = extract<63:56>(v2056)
  t217 = extract<55:48>(v2056)
  t218 = extract<47:40>(v2056)
  t219 = extract<39:32>(v2056)
  t220 = extract<31:24>(v2056)
  t221 = extract<23:16>(v2056)
  t222 = extract<15:8>(v2056)
  t223 = extract<63:56>(v2051)
  t224 = extract<55:48>(v2051)
  t225 = extract<47:40>(v2051)
  t226 = extract<39:32>(v2051)
  t227 = extract<31:24>(v2051)
  t228 = extract<23:16>(v2051)
  t229 = extract<15:8>(v2051)
  t230 = extract<63:56>(v2053)
  t231 = extract<55:48>(v2053)
  t232 = extract<47:40>(v2053)
  t233 = extract<39:32>(v2053)
  t234 = extract<31:24>(v2053)
  t235 = extract<23:16>(v2053)
  t236 = extract<15:8>(v2053)
  t237 = extract<63:56>(v2055)
  t238 = extract<55:48>(v2055)
  t239 = extract<47:40>(v2055)
  t240 = extract<39:32>(v2055)
  t241 = extract<31:24>(v2055)
  t242 = extract<23:16>(v2055)
  t243 = extract<15:8>(v2055)
  t244 = extract<63:56>(v2057)
  t245 = extract<55:48>(v2057)
  t246 = extract<47:40>(v2057)
  t247 = extract<39:32>(v2057)
  t248 = extract<31:24>(v2057)
  t249 = extract<23:16>(v2057)
  t250 = extract<15:8>(v2057)
  t251 = extract<63:56>(v2403)
  t252 = extract<55:48>(v2403)
  t253 = extract<47:40>(v2403)
  t254 = extract<39:32>(v2403)
  t255 = extract<31:24>(v2403)
  t256 = extract<23:16>(v2403)
  t257 = extract<15:8>(v2403)
  t258 = extract<63:56>(v2059)
  t259 = extract<55:48>(v2059)
  t260 = extract<47:40>(v2059)
  t261 = extract<39:32>(v2059)
  t262 = extract<31:24>(v2059)
  t263 = extract<23:16>(v2059)
  t264 = extract<15:8>(v2059)
  t265 = extract<63:56>(v2049)
  t266 = extract<55:48>(v2049)
  t267 = extract<47:40>(v2049)
  t268 = extract<39:32>(v2049)
  t269 = extract<31:24>(v2049)
  t270 = extract<23:16>(v2049)
  t271 = extract<15:8>(v2049)
  t272 = extract<63:56>(v3301)
  t273 = extract<55:48>(v3301)
  t274 = extract<47:40>(v3301)
  t275 = extract<39:32>(v3301)
  t276 = extract<31:24>(v3301)
  t277 = extract<23:16>(v3301)
  t278 = extract<15:8>(v3301)
  t279 = extract<63:56>(v3314)
  t280 = extract<55:48>(v3314)
  t281 = extract<47:40>(v3314)
  t282 = extract<39:32>(v3314)
  t283 = extract<31:24>(v3314)
  t284 = extract<23:16>(v3314)
  t285 = extract<15:8>(v3314)
  t286 = extract<63:56>(v3340)
  t287 = extract<55:48>(v3340)
  t288 = extract<47:40>(v3340)
  t289 = extract<39:32>(v3340)
  t290 = extract<31:24>(v3340)
  t291 = extract<23:16>(v3340)
  t292 = extract<15:8>(v3340)
  t293 = extract<63:56>(v3353)
  t294 = extract<55:48>(v3353)
  t295 = extract<47:40>(v3353)
  t296 = extract<39:32>(v3353)
  t297 = extract<31:24>(v3353)
  t298 = extract<23:16>(v3353)
  t299 = extract<15:8>(v3353)
  t300 = extract<63:56>(v3368)
  t301 = extract<55:48>(v3368)
  t302 = extract<47:40>(v3368)
  t303 = extract<39:32>(v3368)
  t304 = extract<31:24>(v3368)
  t305 = extract<23:16>(v3368)
  t306 = extract<15:8>(v3368)
  t307 = extract<63:56>(v3381)
  t308 = extract<55:48>(v3381)
  t309 = extract<47:40>(v3381)
  t310 = extract<39:32>(v3381)
  t311 = extract<31:24>(v3381)
  t312 = extract<23:16>(v3381)
  t313 = extract<15:8>(v3381)
  t314 = extract<63:56>(v3394)
  t315 = extract<55:48>(v3394)
  t316 = extract<47:40>(v3394)
  t317 = extract<39:32>(v3394)
  t318 = extract<31:24>(v3394)
  t319 = extract<23:16>(v3394)
  t320 = extract<15:8>(v3394)
  t321 = extract<63:56>(v3407)
  t322 = extract<55:48>(v3407)
  t323 = extract<47:40>(v3407)
  t324 = extract<39:32>(v3407)
  t325 = extract<31:24>(v3407)
  t326 = extract<23:16>(v3407)
  t327 = extract<15:8>(v3407)
  t328 = (v4672 - v4679)
  t329 = (extract<31:0>(v4691) & extract<31:0>(v4619))
  t330 = extract<63:56>(v4694)
  t331 = extract<55:48>(v4694)
  t332 = extract<47:40>(v4694)
  t333 = extract<39:32>(v4694)
  t334 = extract<31:24>(v4693)
  t335 = extract<23:16>(v4693)
  t336 = extract<15:8>(v4693)
  t337 = extract<63:56>(v4865)
  t338 = extract<55:48>(v4865)
  t339 = extract<47:40>(v4865)
  t340 = extract<39:32>(v4865)
  t341 = extract<31:24>(v4865)
  t342 = extract<23:16>(v4865)
  t343 = extract<15:8>(v4865)
  t344 = extract<63:56>(v4903)
  t345 = extract<55:48>(v4903)
  t346 = extract<47:40>(v4903)
  t347 = extract<39:32>(v4903)
  t348 = extract<31:24>(v4903)
  t349 = extract<23:16>(v4903)
  t350 = extract<15:8>(v4903)
  t351 = extract<63:56>(v4983)
  t352 = extract<55:48>(v4983)
  t353 = extract<47:40>(v4983)
  t354 = extract<39:32>(v4983)
  t355 = extract<31:24>(v4983)
  t356 = extract<23:16>(v4983)
  t357 = extract<15:8>(v4983)
  t358 = (extract<31:0>(v5059) & 0x1)
  t359 = extract<63:56>(v5062)
  t360 = extract<55:48>(v5062)
  t361 = extract<47:40>(v5062)
  t362 = extract<39:32>(v5062)
  t363 = extract<31:24>(v5061)
  t364 = extract<23:16>(v5061)
  t365 = extract<15:8>(v5061)
  t366 = extract<63:56>(v5794)
  t367 = extract<55:48>(v5794)
  t368 = extract<47:40>(v5794)
  t369 = extract<39:32>(v5794)
  t370 = extract<31:24>(v5794)
  t371 = extract<23:16>(v5794)
  t372 = extract<15:8>(v5794)
  t373 = extract<63:56>(v6013)
  t374 = extract<55:48>(v6013)
  t375 = extract<47:40>(v6013)
  t376 = extract<39:32>(v6013)
  t377 = extract<31:24>(v6013)
  t378 = extract<23:16>(v6013)
  t379 = extract<15:8>(v6013)
  t380 = extract<31:0>(v6103)
  t381 = (v6113 & 0x3fffffff)
  t382 = extract<31:0>(v6172)
  t383 = -(v6137)
  t384 = (v6179 + extract<31:0>(v6205))
  t385 = (v6224 & 0x3fffffff)
  t386 = (v6224 - v6182)
  t387 = (v6243 - extract<31:0>(v6222))
  t388 = (0x3fffffff & v6252)
  t389 = -(v6235)
  t390 = (extract<31:0>(v6172) + extract<31:0>(v6205))
  t391 = (v6316 & 0x3fffffff)
  t392 = (v6261 - v6235)
  t393 = (v6182 + extract<31:0>(v6222))
  t394 = -(v6358)
  t395 = (v6367 & 0x3fffffff)
  t396 = ((extract<7:0>(v6290) + (((((~(v6199) & ~(v6203)) == 1) ? 0x1 : 0x0) & ((v6330 == 1) ? 0x1 : 0x0)) | (((~(v6308) & ~(v6312)) == 1) ? 0x1 : 0x0))) - ((((((~(v6216) & ~(v6220)) == 1) ? 0x1 : 0x0) & ((v6381 == 1) ? 0x1 : 0x0)) | (((~(v6350) & ~(v6354)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6290)))
  t397 = zext<?>(v6440)
  t398 = extract<63:56>(v6509)
  t399 = extract<55:48>(v6509)
  t400 = extract<47:40>(v6509)
  t401 = extract<39:32>(v6509)
  t402 = extract<31:24>(v6509)
  t403 = extract<23:16>(v6509)
  t404 = extract<15:8>(v6509)
  t405 = extract<63:56>(v6522)
  t406 = extract<55:48>(v6522)
  t407 = extract<47:40>(v6522)
  t408 = extract<39:32>(v6522)
  t409 = extract<31:24>(v6522)
  t410 = extract<23:16>(v6522)
  t411 = extract<15:8>(v6522)
  t412 = extract<63:56>(v6093)
  t413 = extract<55:48>(v6093)
  t414 = extract<47:40>(v6093)
  t415 = extract<39:32>(v6093)
  t416 = extract<31:24>(v6093)
  t417 = extract<23:16>(v6093)
  t418 = extract<15:8>(v6093)
  t419 = extract<63:56>(v6472)
  t420 = extract<55:48>(v6472)
  t421 = extract<47:40>(v6472)
  t422 = extract<39:32>(v6472)
  t423 = extract<31:24>(v6472)
  t424 = extract<23:16>(v6472)
  t425 = extract<15:8>(v6472)
  t426 = (0x1 | v4693)
  t427 = (v6599 | v5061)
  t428 = (((v6505 == 0) ? 0x1 : 0x0) & 0x1c)
  t429 = zext<?>(v6637)
  t430 = extract<63:56>(v6673)
  t431 = extract<55:48>(v6673)
  t432 = extract<47:40>(v6673)
  t433 = extract<39:32>(v6673)
  t434 = extract<31:24>(v6673)
  t435 = extract<23:16>(v6673)
  t436 = extract<15:8>(v6673)
  t437 = (v6611 & 0x1d)
  t438 = (v6692 & 0x1)
  t439 = extract<63:56>(v6731)
  t440 = extract<55:48>(v6731)
  t441 = extract<47:40>(v6731)
  t442 = extract<39:32>(v6731)
  t443 = extract<31:24>(v6731)
  t444 = extract<23:16>(v6731)
  t445 = extract<15:8>(v6731)
  t446 = extract<7:0>(v7041)
  t447 = (0x2 * extract<7:0>(v7041))
  t448 = (0x3 * extract<7:0>(v7041))
  t449 = (0x4 * extract<7:0>(v7041))
  t450 = (0x5 * extract<7:0>(v7041))
  t451 = (0x6 * extract<7:0>(v7041))
  t452 = (0x7 * extract<7:0>(v7041))
  t453 = (0x8 * extract<7:0>(v7041))
  t454 = (0x9 * extract<7:0>(v7041))
  t455 = (0xa * extract<7:0>(v7041))
  t456 = (0xb * extract<7:0>(v7041))
  t457 = (0xc * extract<7:0>(v7041))
  t458 = (0xd * extract<7:0>(v7041))
  t459 = (0xe * extract<7:0>(v7041))
  t460 = (0xf * extract<7:0>(v7041))
  t461 = (0x10 * extract<7:0>(v7041))
  t462 = (0x11 * extract<7:0>(v7041))
  t463 = (0x12 * extract<7:0>(v7041))
  t464 = (0x13 * extract<7:0>(v7041))
  t465 = (0x14 * extract<7:0>(v7041))
  t466 = (0x15 * extract<7:0>(v7041))
  t467 = (0x16 * extract<7:0>(v7041))
  t468 = (0x17 * extract<7:0>(v7041))
  t469 = (0x18 * extract<7:0>(v7041))
  t470 = (0x19 * extract<7:0>(v7041))
  t471 = (0x1a * extract<7:0>(v7041))
  t472 = (0x1b * extract<7:0>(v7041))
  t473 = (0x1c * extract<7:0>(v7041))
  t474 = (0x1d * extract<7:0>(v7041))
  t475 = (0x1e * extract<7:0>(v7041))
  t476 = (0x1f * extract<7:0>(v7041))
  t477 = (0x20 * extract<7:0>(v7041))
  t478 = (0x21 * extract<7:0>(v7041))
  t479 = (0x22 * extract<7:0>(v7041))
  t480 = (0x23 * extract<7:0>(v7041))
  t481 = (0x24 * extract<7:0>(v7041))
  t482 = (0x25 * extract<7:0>(v7041))
  t483 = (0x26 * extract<7:0>(v7041))
  t484 = (0x27 * extract<7:0>(v7041))
  t485 = (0x28 * extract<7:0>(v7041))
  t486 = (0x29 * extract<7:0>(v7041))
  t487 = (0x2a * extract<7:0>(v7041))
  t488 = (0x2b * extract<7:0>(v7041))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141650183: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14125b76e: mov rbp, rsp
    rbp = v2770;

    // 0x14125b778: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x14125b780: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14125b78c: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14125b7d0: mov r8, rsi
    r8 = v2853;

    // 0x14125b7e4: mov r10, rcx
    r10 = v2871;

    // 0x14125b7e7: mov r15, rcx
    r15 = v2871;

    // 0x14125b7ea: xor r10, r9
    r10 = v2873;

    // 0x14125b7f1: mov rcx, r10
    rcx = v2886;

    // 0x14125b7f8: mov rdi, r10
    rdi = v2886;

    // 0x14125b820: mov r9, r15
    r9 = v2877;

    // 0x14125b823: xor r9, r8
    r9 = v2936;

    // 0x14125b82a: mov rcx, r9
    rcx = v2947;

    // 0x14125b831: mov rax, r9
    rax = v2947;

    // 0x14125b85c: mov r9, r15
    r9 = v2877;

    // 0x14125b863: xor r9, rdi
    r9 = v3003;

    // 0x14125b86a: mov rcx, r9
    rcx = v3025;

    // 0x14125b871: mov r10, r9
    r10 = v3025;

    // 0x14125b898: or rcx, r8
    rcx = v2996;

    // 0x14125b8a9: mov r9, r15
    r9 = v2877;

    // 0x14125b8ac: xor r9, r8
    r9 = v3108;

    // 0x14125b8b3: mov rcx, r9
    rcx = v3119;

    // 0x14125b8ba: mov r10, r9
    r10 = v3119;

    // 0x14125b8e5: mov rax, rcx
    rax = v3180;

    // 0x14125b8f3: mov rdi, r11
    rdi = v2792;

    // 0x14125b909: imul rdx, rax
    rdx = v2917;

    // 0x14125b90d: mov r9, rax
    r9 = v3187;

    // 0x14125b944: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14125b94c: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14125b955: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14125b96d: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14125b979: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14125b985: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14125b98d: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14125b99c: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14125b9ab: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x14125b9ba: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14125b9d8: mov r10, rdi
    r10 = v3433;

    // 0x14125b9de: mov rdx, r8
    rdx = v3437;

    // 0x14125ba0e: mov rsi, r11
    rsi = v2792;

    // 0x14125ba17: mov r11, r10
    r11 = v3435;

    // 0x14125ba1e: imul rcx, r10
    rcx = v3457;

    // 0x14125ba39: imul rdi, r9
    rdi = v3484;

    // 0x14125ba4e: add r15, rdx
    r15 = v3584;

    // 0x14125ba7b: imul r10, r11
    r10 = v3643;

    // 0x14125ba96: mov rdi, rsi
    rdi = v3683;

    // 0x14125baca: mov r8, rsi
    r8 = v3743;

    // 0x14125bae1: sub rdx, rcx
    rdx = v3767;

    // 0x14125baf1: imul rsi, r9
    rsi = v3755;

    // 0x14125bafb: add r10, rcx
    r10 = v3805;

    // 0x14125bb02: add r10, rdi
    r10 = v3813;

    // 0x14125bb0a: mov r14, qword ptr [rbp - 0x68]
    r14 = v2794;

    // 0x14125bb0e: mov rdx, r14
    rdx = v3835;

    // 0x14125bb14: mov rcx, r14
    rcx = v3835;

    // 0x14125bb25: mov rdi, rsi
    rdi = v3862;

    // 0x14125bb33: mov r9, r8
    r9 = v3875;

    // 0x14125bb41: add r9, r13
    r9 = v3888;

    // 0x14125bb44: mov r11, r9
    r11 = v3892;

    // 0x14125bb47: add r9, rdi
    r9 = v3868;

    // 0x14125bb57: add rax, rax
    rax = v3912;

    // 0x14125bb64: add rbx, r9
    rbx = v3927;

    // 0x14125bb67: mov rdi, rbx
    rdi = v3929;

    // 0x14125bb6a: sub rbx, rax
    rbx = v3929;

    // 0x14125bba0: mov r14, qword ptr [rbp - 0x80]
    r14 = v2807;

    // 0x14125bbbe: mov rdx, r9
    rdx = v3902;

    // 0x14125bbd1: mov r9, r12
    r9 = v4043;

    // 0x14125bc34: mov rax, qword ptr [rbp - 0x78]
    rax = v2792;

    // 0x14125bc3b: mov rcx, r9
    rcx = v4216;

    // 0x14125bc5b: mov r12, r14
    r12 = v4014;

    // 0x14125bc61: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3435;

    // 0x14125bc65: imul rdx, rbx
    rdx = v4256;

    // 0x14125bc8e: add rax, rsi
    rax = v4317;

    // 0x14125bca9: mov r14, qword ptr [rbp - 0x20]
    r14 = v3353;

    // 0x14125bcad: mov rax, r14
    rax = v4352;

    // 0x14125bcb0: xor rax, rsi
    rax = t1;

    // 0x14125bcb3: imul rax, rsi
    rax = t2;

    // 0x14125bcb7: mov rcx, rax
    rcx = v4363;

    // 0x14125bcba: shr rcx, 0x3c
    rcx = t3;

    // 0x14125bcbe: mov rdx, rax
    rdx = v4363;

    // 0x14125bcc1: shr rdx, 0x20
    rdx = t4;

    // 0x14125bcc5: shr rdx, cl
    rdx = t5;

    // 0x14125bcc8: xor rdx, rax
    rdx = t6;

    // 0x14125bcd5: mov r8, r14
    r8 = v4352;

    // 0x14125bcd8: xor r8, rdi
    r8 = t7;

    // 0x14125bcdb: imul r8, rdi
    r8 = t8;

    // 0x14125bcdf: mov rcx, r8
    rcx = v4410;

    // 0x14125bce2: shr rcx, 0x3c
    rcx = t9;

    // 0x14125bce6: mov rax, r8
    rax = v4410;

    // 0x14125bce9: shr rax, 0x20
    rax = t10;

    // 0x14125bced: shr rax, cl
    rax = t11;

    // 0x14125bcf0: imul rdx, rsi
    rdx = t12;

    // 0x14125bcf4: xor rax, r8
    rax = t13;

    // 0x14125bcf7: imul rax, rdi
    rax = t14;

    // 0x14125bcfb: xor rdx, rax
    rdx = t15;

    // 0x14125bd08: mov r8, r14
    r8 = v4352;

    // 0x14125bd0b: xor r8, rdi
    r8 = t16;

    // 0x14125bd0e: imul r8, rdi
    r8 = t17;

    // 0x14125bd12: mov rcx, r8
    rcx = v4472;

    // 0x14125bd15: shr rcx, 0x3c
    rcx = t18;

    // 0x14125bd19: mov r9, r8
    r9 = v4472;

    // 0x14125bd1c: shr r9, 0x20
    r9 = t19;

    // 0x14125bd20: shr r9, cl
    r9 = t20;

    // 0x14125bd2d: add rsi, rdx
    rsi = t21;

    // 0x14125bd30: xor r9, r8
    r9 = t22;

    // 0x14125bd33: imul r9, rdi
    r9 = t23;

    // 0x14125bd37: xor r9, rax
    r9 = t24;

    // 0x14125bd44: xor rdi, r9
    rdi = t25;

    // 0x14125bd51: mov r8, r14
    r8 = v4352;

    // 0x14125bd54: xor r8, rdx
    r8 = t26;

    // 0x14125bd57: imul r8, rdx
    r8 = t27;

    // 0x14125bd5b: mov rcx, r8
    rcx = v4549;

    // 0x14125bd5e: shr rcx, 0x3c
    rcx = t28;

    // 0x14125bd62: mov r9, r8
    r9 = v4549;

    // 0x14125bd65: shr r9, 0x20
    r9 = t29;

    // 0x14125bd69: shr r9, cl
    r9 = t30;

    // 0x14125bd6c: xor r9, r8
    r9 = t31;

    // 0x14125bd6f: imul r9, rdx
    r9 = t32;

    // 0x14125bd73: xor r9, rax
    r9 = t33;

    // 0x14125bd80: xor rcx, r9
    rcx = t34;

    // 0x14125bd85: or rcx, rdi
    rcx = t35;

    // 0x14125bd88: sete dl
    rdx = t36;

    // 0x14125bd95: mov r8, r14
    r8 = v4352;

    // 0x14125bd98: xor r8, rdi
    r8 = t37;

    // 0x14125bd9b: imul r8, rdi
    r8 = t38;

    // 0x14125bd9f: mov rcx, r8
    rcx = v4632;

    // 0x14125bda2: shr rcx, 0x3c
    rcx = t39;

    // 0x14125bda6: mov r9, r8
    r9 = v4632;

    // 0x14125bda9: shr r9, 0x20
    r9 = t40;

    // 0x14125bdad: shr r9, cl
    r9 = t41;

    // 0x14125bdb0: xor r9, r8
    r9 = t42;

    // 0x14125bdb3: imul r9, rdi
    r9 = t43;

    // 0x14125bdb7: xor r9, rax
    r9 = t44;

    // 0x14125bdcc: sete al
    rax = t45;

    // 0x14125bdcf: and eax, edx
    rax = t46;

    // 0x14125bdd1: mov r10, rax
    r10 = v4694;

    // 0x14125bde2: mov rdi, r14
    rdi = v4352;

    // 0x14125bde5: xor rdi, rdx
    rdi = t47;

    // 0x14125bde8: imul rdi, rdx
    rdi = t48;

    // 0x14125bdec: mov rcx, rdi
    rcx = v4725;

    // 0x14125bdef: shr rcx, 0x3c
    rcx = t49;

    // 0x14125bdf3: mov rax, rdi
    rax = v4725;

    // 0x14125bdf6: shr rax, 0x20
    rax = t50;

    // 0x14125bdfa: shr rax, cl
    rax = t51;

    // 0x14125bdfd: xor rax, rdi
    rax = t52;

    // 0x14125be0a: mov r9, r14
    r9 = v4352;

    // 0x14125be0d: xor r9, r8
    r9 = t53;

    // 0x14125be10: imul r9, r8
    r9 = t54;

    // 0x14125be14: mov rcx, r9
    rcx = v4772;

    // 0x14125be17: shr rcx, 0x3c
    rcx = t55;

    // 0x14125be1b: mov rdi, r9
    rdi = v4772;

    // 0x14125be1e: shr rdi, 0x20
    rdi = t56;

    // 0x14125be22: shr rdi, cl
    rdi = t57;

    // 0x14125be25: imul rax, rdx
    rax = t58;

    // 0x14125be29: xor rdi, r9
    rdi = t59;

    // 0x14125be2c: imul rdi, r8
    rdi = t60;

    // 0x14125be30: xor rdi, rax
    rdi = t61;

    // 0x14125be3d: mov r8, r14
    r8 = v4352;

    // 0x14125be40: xor r8, rdx
    r8 = t62;

    // 0x14125be43: imul r8, rdx
    r8 = t63;

    // 0x14125be47: mov rcx, r8
    rcx = v4834;

    // 0x14125be4a: shr rcx, 0x3c
    rcx = t64;

    // 0x14125be4e: mov r9, r8
    r9 = v4834;

    // 0x14125be51: shr r9, 0x20
    r9 = t65;

    // 0x14125be55: shr r9, cl
    r9 = t66;

    // 0x14125be62: xor r11, rdi
    r11 = t67;

    // 0x14125be6c: xor r9, r8
    r9 = t68;

    // 0x14125be6f: imul r9, rdx
    r9 = t69;

    // 0x14125be73: xor r9, rax
    r9 = t70;

    // 0x14125be80: xor rcx, r9
    rcx = t71;

    // 0x14125be83: mov r9, rcx
    r9 = v4903;

    // 0x14125be97: mov rdi, r14
    rdi = v4352;

    // 0x14125be9a: xor rdi, rdx
    rdi = t72;

    // 0x14125be9d: imul rdi, rdx
    rdi = t73;

    // 0x14125bea1: mov rcx, rdi
    rcx = v4934;

    // 0x14125bea4: shr rcx, 0x3c
    rcx = t74;

    // 0x14125bea8: mov r8, rdi
    r8 = v4934;

    // 0x14125beab: shr r8, 0x20
    r8 = t75;

    // 0x14125beaf: shr r8, cl
    r8 = t76;

    // 0x14125beb2: xor r8, rdi
    r8 = t77;

    // 0x14125beb5: imul r8, rdx
    r8 = t78;

    // 0x14125beb9: xor r8, rax
    r8 = t79;

    // 0x14125bec6: xor rcx, r8
    rcx = t80;

    // 0x14125bec9: mov r8, rcx
    r8 = v4983;

    // 0x14125bed3: imul rsi, r10
    rsi = t81;

    // 0x14125beea: sub rdx, rsi
    rdx = t82;

    // 0x14125beed: imul rdx, rcx
    rdx = v5029;

    // 0x14125bef1: mov rcx, r9
    rcx = v4910;

    // 0x14125bef4: or rcx, r11
    rcx = t83;

    // 0x14125bef7: or rcx, r8
    rcx = t84;

    // 0x14125bf00: sete r13b
    r13 = t85;

    // 0x14125bf04: and r13d, ebx
    r13 = t86;

    // 0x14125bf11: mov r8, r14
    r8 = v4352;

    // 0x14125bf14: xor r8, rdi
    r8 = t87;

    // 0x14125bf17: imul r8, rdi
    r8 = t88;

    // 0x14125bf1b: mov rcx, r8
    rcx = v5080;

    // 0x14125bf1e: mov r11, r8
    r11 = v5080;

    // 0x14125bf21: shr rcx, 0x3c
    rcx = t89;

    // 0x14125bf25: shr r8, 0x20
    r8 = t90;

    // 0x14125bf29: shr r8, cl
    r8 = t91;

    // 0x14125bf2c: xor r8, r11
    r8 = t92;

    // 0x14125bf2f: imul r8, rdi
    r8 = t93;

    // 0x14125bf33: xor r8, rax
    r8 = t94;

    // 0x14125bf36: add rdx, rsi
    rdx = t95;

    // 0x14125bf39: sub r8, rdx
    r8 = t96;

    // 0x14125bf46: add r14, r8
    r14 = t97;

    // 0x14125bf49: imul r14, r13
    r14 = t98;

    // 0x14125bf51: add r14, rdx
    r14 = t99;

    // 0x14125bf5e: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3327;

    // 0x14125bf65: mov rsi, r11
    rsi = v5178;

    // 0x14125bf6f: mov rcx, rsi
    rcx = v5189;

    // 0x14125bf76: mov rax, rsi
    rax = v5189;

    // 0x14125bf8a: mov r8, r11
    r8 = v5178;

    // 0x14125bf94: mov rcx, r8
    rcx = v5229;

    // 0x14125bf9b: mov r9, r8
    r9 = v5229;

    // 0x14125bfcd: mov rdi, r11
    rdi = v5178;

    // 0x14125bfd7: mov rcx, rdi
    rcx = v5307;

    // 0x14125bfde: mov r8, rdi
    r8 = v5307;

    // 0x14125c009: mov r8, r11
    r8 = v5178;

    // 0x14125c013: mov rcx, r8
    rcx = v5374;

    // 0x14125c01a: mov r9, r8
    r9 = v5374;

    // 0x14125c03e: mov r8, qword ptr [rbp - 0x28]
    r8 = v3683;

    // 0x14125c048: mov rbx, r12
    rbx = v4273;

    // 0x14125c055: sub rsi, r14
    rsi = t100;

    // 0x14125c07e: mov r8, r11
    r8 = v5178;

    // 0x14125c088: mov rcx, r8
    rcx = v5506;

    // 0x14125c08f: mov rdx, r8
    rdx = v5506;

    // 0x14125c0a3: sub rdx, r14
    rdx = t101;

    // 0x14125c0a6: sub rdx, rsi
    rdx = v5553;

    // 0x14125c0b3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2877;

    // 0x14125c0b7: xor rdi, rax
    rdi = v5569;

    // 0x14125c0be: mov rcx, rdi
    rcx = v5580;

    // 0x14125c0c5: mov r8, rdi
    r8 = v5580;

    // 0x14125c0d9: add rcx, rdx
    rcx = t102;

    // 0x14125c0f7: add rax, r14
    rax = v5168;

    // 0x14125c0fa: mov rdx, r8
    rdx = v5630;

    // 0x14125c0fd: sub rdx, r14
    rdx = t103;

    // 0x14125c100: sub rdx, rsi
    rdx = v5675;

    // 0x14125c103: sub rdx, rcx
    rdx = v5683;

    // 0x14125c106: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2840;

    // 0x14125c10a: mov r12, qword ptr [rbp - 0x48]
    r12 = v3234;

    // 0x14125c11d: sub rsi, rax
    rsi = t104;

    // 0x14125c127: mov r14, rcx
    r14 = v5727;

    // 0x14125c12e: sub rdx, rsi
    rdx = v5691;

    // 0x14125c13b: add rcx, rdx
    rcx = t105;

    // 0x14125c13e: add rax, qword ptr [rbp - 0x70]
    rax = t106;

    // 0x14125c142: add rax, rsi
    rax = v5764;

    // 0x14125c14f: add rdx, rax
    rdx = t107;

    // 0x14125c156: add rdx, rcx
    rdx = v5782;

    // 0x14125c160: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3301;

    // 0x14125c164: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3394;

    // 0x14125c16b: sub rdi, rsi
    rdi = t108;

    // 0x14125c16e: mov rax, qword ptr [rbp - 0x58]
    rax = v4694;

    // 0x14125c172: imul rax, rdi
    rax = t109;

    // 0x14125c176: add rsi, rax
    rsi = t110;

    // 0x14125c179: or r13, qword ptr [rbp - 0x60]
    r13 = t111;

    // 0x14125c17d: mov rdx, r11
    rdx = v5178;

    // 0x14125c180: sub rdx, rsi
    rdx = t112;

    // 0x14125c183: mov r9, rsi
    r9 = v5831;

    // 0x14125c186: imul rdx, r13
    rdx = t113;

    // 0x14125c18a: mov r8, rdx
    r8 = v5858;

    // 0x14125c195: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3420;

    // 0x14125c19c: mov rdx, rsi
    rdx = v5881;

    // 0x14125c1a2: add rax, r8
    rax = t114;

    // 0x14125c1a5: sub rdi, rax
    rdi = t115;

    // 0x14125c1a8: sub rdx, r9
    rdx = t116;

    // 0x14125c1ab: lea rax, [r9 + r8]
    rax = t117;

    // 0x14125c1af: sub rdx, r8
    rdx = t118;

    // 0x14125c1b2: or r10, r15
    r10 = v5460;

    // 0x14125c1b9: mov rcx, rdi
    rcx = v5900;

    // 0x14125c1c0: add rax, rcx
    rax = v5916;

    // 0x14125c1c3: sub rdx, rcx
    rdx = v5918;

    // 0x14125c1c6: sub rdi, rcx
    rdi = v5900;

    // 0x14125c1cd: add rax, rdx
    rax = v5950;

    // 0x14125c1d0: mov rcx, rdi
    rcx = v5966;

    // 0x14125c1d3: sub rcx, rdx
    rcx = v5986;

    // 0x14125c1d6: mov rdi, r12
    rdi = v5703;

    // 0x14125c1e1: add rcx, rax
    rcx = v5978;

    // 0x14125c1e8: mov r12, qword ptr [rbp - 0xe0]
    r12 = v3314;

    // 0x14125c1ef: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3381;

    // 0x14125c1f6: sub r12, rdx
    r12 = t119;

    // 0x14125c1fc: mov al, byte ptr [rbp - 0x40]
    rax = t120;

    // 0x14125c1ff: or al, bl
    rax = t121;

    // 0x14125c201: mov r10, rbx
    r10 = v6044;

    // 0x14125c210: or r14, rdi
    r14 = v6075;

    // 0x14125c213: imul r12, r14
    r12 = v6036;

    // 0x14125c217: add r12, rdx
    r12 = t122;

    // 0x14125c21c: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3340;

    // 0x14125c223: or eax, r8d
    rax = t123;

    // 0x14125c226: lea r15d, [rsi + r8]
    r15 = t124;

    // 0x14125c22a: mov ebx, r15d
    rbx = t124;

    // 0x14125c239: and ebx, edx
    rbx = t125;

    // 0x14125c23e: mov r13, rsi
    r13 = v5881;

    // 0x14125c24b: mov rdi, r8
    rdi = v6103;

    // 0x14125c24e: shr rdi, 0x1e
    rdi = t126;

    // 0x14125c252: lea r11d, [rdi + r13]
    r11 = t127;

    // 0x14125c256: or r13d, edi
    r13 = t128;

    // 0x14125c25d: seta cl
    rcx = t129;

    // 0x14125c265: seta al
    rax = t130;

    // 0x14125c268: add r11d, ecx
    r11 = t131;

    // 0x14125c26b: mov ebx, r11d
    rbx = t131;

    // 0x14125c26e: and ebx, edx
    rbx = t132;

    // 0x14125c270: sub r11d, r13d
    r11 = t133;

    // 0x14125c273: sub r11d, eax
    r11 = t134;

    // 0x14125c276: and edx, r11d
    rdx = t135;

    // 0x14125c279: shl r11, 0x1e
    r11 = t136;

    // 0x14125c27d: or r15, r11
    r15 = v6269;

    // 0x14125c284: shr r8, 0x3c
    r8 = t137;

    // 0x14125c28b: or r11b, r8b
    r11 = t138;

    // 0x14125c291: seta r9b
    r9 = t139;

    // 0x14125c295: add edi, ecx
    rdi = t140;

    // 0x14125c29d: sete dil
    rdi = t141;

    // 0x14125c2a1: and cl, dil
    rcx = t142;

    // 0x14125c2a4: or cl, r9b
    rcx = t143;

    // 0x14125c2a9: seta dl
    rdx = t144;

    // 0x14125c2ac: add r13d, eax
    r13 = t145;

    // 0x14125c2af: neg r13d
    r13 = t146;

    // 0x14125c2b9: sete bl
    rbx = t147;

    // 0x14125c2bc: add sil, r8b
    rsi = t138;

    // 0x14125c2bf: add sil, cl
    rsi = t148;

    // 0x14125c2c2: and al, bl
    rax = t149;

    // 0x14125c2c4: or al, dl
    rax = t150;

    // 0x14125c2c6: add al, r11b
    rax = t151;

    // 0x14125c2c9: sub sil, al
    rsi = t152;

    // 0x14125c2d6: and rax, r15
    rax = t153;

    // 0x14125c2d9: movzx ecx, sil
    rcx = t154;

    // 0x14125c2dd: shl rcx, 0x3c
    rcx = t155;

    // 0x14125c2e1: or rax, rcx
    rax = t156;

    // 0x14125c2e4: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3368;

    // 0x14125c2eb: sub rcx, rax
    rcx = t157;

    // 0x14125c2ee: imul rcx, r14
    rcx = v6460;

    // 0x14125c2f2: add rcx, rax
    rcx = t158;

    // 0x14125c2f5: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4983;

    // 0x14125c2fc: or rdx, qword ptr [rbp - 0x98]
    rdx = t159;

    // 0x14125c303: mov al, byte ptr [rbp - 1]
    rax = t160;

    // 0x14125c306: mov rsi, r10
    rsi = v6060;

    // 0x14125c30c: or rdx, qword ptr [rbp - 0xa0]
    rdx = t161;

    // 0x14125c313: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2673;

    // 0x14125c31a: mov r14, qword ptr [rbp - 0x88]
    r14 = v5794;

    // 0x14125c324: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6013;

    // 0x14125c337: mov r12, rdx
    r12 = v6507;

    // 0x14125c33a: setne r10b
    r10 = t162;

    // 0x14125c33e: or r10b, al
    r10 = t162;

    // 0x14125c341: and r10b, sil
    r10 = t163;

    // 0x14125c34e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4694;

    // 0x14125c352: imul r11, rcx
    r11 = t164;

    // 0x14125c360: add rdi, r11
    rdi = t165;

    // 0x14125c363: mov rax, qword ptr [rbp - 0x60]
    rax = v5009;

    // 0x14125c367: imul rdi, rax
    rdi = v6585;

    // 0x14125c36b: or eax, ecx
    rax = t166;

    // 0x14125c36d: mov r8, rcx
    r8 = v6577;

    // 0x14125c370: mov r9, qword ptr [rbp - 0x18]
    r9 = v5062;

    // 0x14125c374: or eax, r9d
    rax = t167;

    // 0x14125c377: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5926;

    // 0x14125c37b: or eax, ebx
    rax = t167;

    // 0x14125c37d: mov r15, qword ptr [rbp - 0x30]
    r15 = v5727;

    // 0x14125c381: or rbx, r15
    rbx = v6628;

    // 0x14125c384: movzx ecx, r10b
    rcx = t168;

    // 0x14125c388: mov r10, qword ptr [rbp - 0x48]
    r10 = v5703;

    // 0x14125c38c: or rcx, r10
    rcx = v6639;

    // 0x14125c38f: or rcx, rbx
    rcx = v6643;

    // 0x14125c392: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2794;

    // 0x14125c396: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4216;

    // 0x14125c3a0: imul rdx, rcx
    rdx = t169;

    // 0x14125c3a4: add rdx, rsi
    rdx = t170;

    // 0x14125c3af: and eax, dword ptr [rbp - 0x40]
    rax = t171;

    // 0x14125c3b2: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3407;

    // 0x14125c3b9: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4188;

    // 0x14125c3c0: sub rcx, rdx
    rcx = v6700;

    // 0x14125c3c3: and eax, 1
    rax = t172;

    // 0x14125c3c6: or eax, r10d
    rax = t172;

    // 0x14125c3c9: imul rax, rcx
    rax = t173;

    // 0x14125c3cd: add rax, rdx
    rax = v6727;

    // 0x14125c3f8: add rcx, rax
    rcx = v6762;

    // 0x14125c40d: imul rax, r8
    rax = t174;

    // 0x14125c411: sub r11, rdi
    r11 = t175;

    // 0x14125c41e: add rcx, r11
    rcx = t176;

    // 0x14125c421: imul rcx, r9
    rcx = t177;

    // 0x14125c425: sub r11, rcx
    r11 = t178;

    // 0x14125c432: add rdx, r11
    rdx = t179;

    // 0x14125c43a: sub r11, rdx
    r11 = v6821;

    // 0x14125c447: add rsi, r11
    rsi = t180;

    // 0x14125c44f: sub r11, rsi
    r11 = v6843;

    // 0x14125c45c: add r8, r11
    r8 = t181;

    // 0x14125c463: sub r11, r8
    r11 = v6865;

    // 0x14125c470: add r9, r11
    r9 = t182;

    // 0x14125c477: add rax, qword ptr [rbp - 0x78]
    rax = t183;

    // 0x14125c47b: add rax, rdi
    rax = t184;

    // 0x14125c47e: add rax, rcx
    rax = t185;

    // 0x14125c481: add rax, rdx
    rax = v6925;

    // 0x14125c484: add rax, rsi
    rax = v6933;

    // 0x14125c487: add rax, r8
    rax = v6941;

    // 0x14125c48a: add rax, r9
    rax = v6949;

    // 0x14125c497: add rcx, rax
    rcx = t186;

    // 0x14125c49a: add rcx, r14
    rcx = t187;

    // 0x14125c4a4: pop rbp
    rbp = v2057;

    // 0x140399bd7: mov rsp, r12
    rsp = v6557;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6522;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6093;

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
    r9 = v6472;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6673;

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
    rdx = v6731;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140399be7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t188;
    *(uint8_t*)0x7fff001fee4e = t189;
    *(uint8_t*)0x7fff001fee4d = t190;
    *(uint8_t*)0x7fff001fee4c = t191;
    *(uint8_t*)0x7fff001fee4b = t192;
    *(uint8_t*)0x7fff001fee4a = t193;
    *(uint8_t*)0x7fff001fee49 = t194;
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
    *(uint8_t*)0x7fff001fee77 = t195;
    *(uint8_t*)0x7fff001fee76 = t196;
    *(uint8_t*)0x7fff001fee75 = t197;
    *(uint8_t*)0x7fff001fee74 = t198;
    *(uint8_t*)0x7fff001fee73 = t199;
    *(uint8_t*)0x7fff001fee72 = t200;
    *(uint8_t*)0x7fff001fee71 = t201;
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
    *(uint8_t*)0x7fff001fee97 = t202;
    *(uint8_t*)0x7fff001fee96 = t203;
    *(uint8_t*)0x7fff001fee95 = t204;
    *(uint8_t*)0x7fff001fee94 = t205;
    *(uint8_t*)0x7fff001fee93 = t206;
    *(uint8_t*)0x7fff001fee92 = t207;
    *(uint8_t*)0x7fff001fee91 = t208;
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
    *(uint8_t*)0x7fff001feecf = t209;
    *(uint8_t*)0x7fff001feece = t210;
    *(uint8_t*)0x7fff001feecd = t211;
    *(uint8_t*)0x7fff001feecc = t212;
    *(uint8_t*)0x7fff001feecb = t213;
    *(uint8_t*)0x7fff001feeca = t214;
    *(uint8_t*)0x7fff001feec9 = t215;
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
    *(uint8_t*)0x7fff001fee27 = t216;
    *(uint8_t*)0x7fff001fee26 = t217;
    *(uint8_t*)0x7fff001fee25 = t218;
    *(uint8_t*)0x7fff001fee24 = t219;
    *(uint8_t*)0x7fff001fee23 = t220;
    *(uint8_t*)0x7fff001fee22 = t221;
    *(uint8_t*)0x7fff001fee21 = t222;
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
    *(uint8_t*)0x7fff001fef2f = t223;
    *(uint8_t*)0x7fff001fef2e = t224;
    *(uint8_t*)0x7fff001fef2d = t225;
    *(uint8_t*)0x7fff001fef2c = t226;
    *(uint8_t*)0x7fff001fef2b = t227;
    *(uint8_t*)0x7fff001fef2a = t228;
    *(uint8_t*)0x7fff001fef29 = t229;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t230;
    *(uint8_t*)0x7fff001fef3e = t231;
    *(uint8_t*)0x7fff001fef3d = t232;
    *(uint8_t*)0x7fff001fef3c = t233;
    *(uint8_t*)0x7fff001fef3b = t234;
    *(uint8_t*)0x7fff001fef3a = t235;
    *(uint8_t*)0x7fff001fef39 = t236;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t237;
    *(uint8_t*)0x7fff001fef46 = t238;
    *(uint8_t*)0x7fff001fef45 = t239;
    *(uint8_t*)0x7fff001fef44 = t240;
    *(uint8_t*)0x7fff001fef43 = t241;
    *(uint8_t*)0x7fff001fef42 = t242;
    *(uint8_t*)0x7fff001fef41 = t243;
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
    *(uint8_t*)0x7fff001fef67 = t244;
    *(uint8_t*)0x7fff001fef66 = t245;
    *(uint8_t*)0x7fff001fef65 = t246;
    *(uint8_t*)0x7fff001fef64 = t247;
    *(uint8_t*)0x7fff001fef63 = t248;
    *(uint8_t*)0x7fff001fef62 = t249;
    *(uint8_t*)0x7fff001fef61 = t250;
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
    *(uint8_t*)0x7fff001fef97 = t251;
    *(uint8_t*)0x7fff001fef96 = t252;
    *(uint8_t*)0x7fff001fef95 = t253;
    *(uint8_t*)0x7fff001fef94 = t254;
    *(uint8_t*)0x7fff001fef93 = t255;
    *(uint8_t*)0x7fff001fef92 = t256;
    *(uint8_t*)0x7fff001fef91 = t257;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t258;
    *(uint8_t*)0x7fff001fef9e = t259;
    *(uint8_t*)0x7fff001fef9d = t260;
    *(uint8_t*)0x7fff001fef9c = t261;
    *(uint8_t*)0x7fff001fef9b = t262;
    *(uint8_t*)0x7fff001fef9a = t263;
    *(uint8_t*)0x7fff001fef99 = t264;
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
    *(uint8_t*)0x7fff001fefb7 = t265;
    *(uint8_t*)0x7fff001fefb6 = t266;
    *(uint8_t*)0x7fff001fefb5 = t267;
    *(uint8_t*)0x7fff001fefb4 = t268;
    *(uint8_t*)0x7fff001fefb3 = t269;
    *(uint8_t*)0x7fff001fefb2 = t270;
    *(uint8_t*)0x7fff001fefb1 = t271;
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

    // 0x140410c07: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141650194: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1416501a5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14125b76d: push rbp
    *(uint8_t*)0x7fff001fee37 = t244;
    *(uint8_t*)0x7fff001fee36 = t245;
    *(uint8_t*)0x7fff001fee35 = t246;
    *(uint8_t*)0x7fff001fee34 = t247;
    *(uint8_t*)0x7fff001fee33 = t248;
    *(uint8_t*)0x7fff001fee32 = t249;
    *(uint8_t*)0x7fff001fee31 = t250;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14125b788: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x14125b79e: cmp r13, rax
    *(bytes<0>*)<sym> = 0xbdb7ba01ee35cef9;

    // 0x14125b7b2: cmp r13, rax
    *(bytes<0>*)<sym> = 0xbdb7ba01ee35cefa;

    // 0x14125b85f: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v2877;

    // 0x14125b882: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2983;

    // 0x14125b8d8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125b8ef: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x14125b92e: cmp r13, rax
    *(bytes<0>*)<sym> = 0x621d5c307b116947;

    // 0x14125b931: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14125b941: cmp r13, rax
    *(bytes<0>*)<sym> = 0x621d5c307b116948;

    // 0x14125b948: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xa7;
    *(uint8_t*)0x7fff001fedc6 = 0x9a;
    *(uint8_t*)0x7fff001fedc5 = 0xe5;
    *(uint8_t*)0x7fff001fedc4 = 0xa0;
    *(uint8_t*)0x7fff001fedc3 = 0x59;
    *(uint8_t*)0x7fff001fedc2 = 0x9f;
    *(uint8_t*)0x7fff001fedc1 = 0x8e;
    *(uint64_t*)0x7fff001fedc0 = v3288;

    // 0x14125b951: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t272;
    *(uint8_t*)0x7fff001fede6 = t273;
    *(uint8_t*)0x7fff001fede5 = t274;
    *(uint8_t*)0x7fff001fede4 = t275;
    *(uint8_t*)0x7fff001fede3 = t276;
    *(uint8_t*)0x7fff001fede2 = t277;
    *(uint8_t*)0x7fff001fede1 = t278;
    *(uint64_t*)0x7fff001fede0 = v3301;

    // 0x14125b95a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t279;
    *(uint8_t*)0x7fff001fed56 = t280;
    *(uint8_t*)0x7fff001fed55 = t281;
    *(uint8_t*)0x7fff001fed54 = t282;
    *(uint8_t*)0x7fff001fed53 = t283;
    *(uint8_t*)0x7fff001fed52 = t284;
    *(uint8_t*)0x7fff001fed51 = t285;
    *(uint64_t*)0x7fff001fed50 = v3314;

    // 0x14125b966: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v3327;

    // 0x14125b972: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t286;
    *(uint8_t*)0x7fff001fed4e = t287;
    *(uint8_t*)0x7fff001fed4d = t288;
    *(uint8_t*)0x7fff001fed4c = t289;
    *(uint8_t*)0x7fff001fed4b = t290;
    *(uint8_t*)0x7fff001fed4a = t291;
    *(uint8_t*)0x7fff001fed49 = t292;
    *(uint64_t*)0x7fff001fed48 = v3340;

    // 0x14125b981: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t293;
    *(uint8_t*)0x7fff001fee16 = t294;
    *(uint8_t*)0x7fff001fee15 = t295;
    *(uint8_t*)0x7fff001fee14 = t296;
    *(uint8_t*)0x7fff001fee13 = t297;
    *(uint8_t*)0x7fff001fee12 = t298;
    *(uint8_t*)0x7fff001fee11 = t299;
    *(uint64_t*)0x7fff001fee10 = v3353;

    // 0x14125b995: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t300;
    *(uint8_t*)0x7fff001fed46 = t301;
    *(uint8_t*)0x7fff001fed45 = t302;
    *(uint8_t*)0x7fff001fed44 = t303;
    *(uint8_t*)0x7fff001fed43 = t304;
    *(uint8_t*)0x7fff001fed42 = t305;
    *(uint8_t*)0x7fff001fed41 = t306;
    *(uint64_t*)0x7fff001fed40 = v3368;

    // 0x14125b9a4: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t307;
    *(uint8_t*)0x7fff001fed66 = t308;
    *(uint8_t*)0x7fff001fed65 = t309;
    *(uint8_t*)0x7fff001fed64 = t310;
    *(uint8_t*)0x7fff001fed63 = t311;
    *(uint8_t*)0x7fff001fed62 = t312;
    *(uint8_t*)0x7fff001fed61 = t313;
    *(uint64_t*)0x7fff001fed60 = v3381;

    // 0x14125b9b3: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t314;
    *(uint8_t*)0x7fff001fed86 = t315;
    *(uint8_t*)0x7fff001fed85 = t316;
    *(uint8_t*)0x7fff001fed84 = t317;
    *(uint8_t*)0x7fff001fed83 = t318;
    *(uint8_t*)0x7fff001fed82 = t319;
    *(uint8_t*)0x7fff001fed81 = t320;
    *(uint64_t*)0x7fff001fed80 = v3394;

    // 0x14125b9c2: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t321;
    *(uint8_t*)0x7fff001fed3e = t322;
    *(uint8_t*)0x7fff001fed3d = t323;
    *(uint8_t*)0x7fff001fed3c = t324;
    *(uint8_t*)0x7fff001fed3b = t325;
    *(uint8_t*)0x7fff001fed3a = t326;
    *(uint8_t*)0x7fff001fed39 = t327;
    *(uint64_t*)0x7fff001fed38 = v3407;

    // 0x14125b9cd: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3420;

    // 0x14125ba1a: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3435;

    // 0x14125ba35: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3234;

    // 0x14125ba46: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2840;

    // 0x14125ba8b: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xf6db141409efec92;

    // 0x14125ba8e: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x84;
    *(uint8_t*)0x7fff001fedb6 = 0xc;
    *(uint8_t*)0x7fff001fedb5 = 0x91;
    *(uint8_t*)0x7fff001fedb4 = 0xf0;
    *(uint8_t*)0x7fff001fedb3 = 0x66;
    *(uint8_t*)0x7fff001fedb2 = 0x45;
    *(uint8_t*)0x7fff001fedb1 = 0x91;
    *(uint64_t*)0x7fff001fedb0 = v2807;

    // 0x14125ba99: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3683;

    // 0x14125bba7: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x14125bbda: cmp r13, r11
    *(bytes<0>*)<sym> = v3888;

    // 0x14125bbe0: cmp r12, r11
    *(bytes<0>*)<sym> = v4043;

    // 0x14125bbfb: cmp rdi, rdx
    *(bytes<0>*)<sym> = v4061;

    // 0x14125bc04: cmp rdi, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125bc18: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4188;

    // 0x14125bc2d: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0xe1;
    *(uint8_t*)0x7fff001fed6e = 0x9d;
    *(uint8_t*)0x7fff001fed6d = 0x4d;
    *(uint8_t*)0x7fff001fed6c = 0x24;
    *(uint8_t*)0x7fff001fed6b = 0x66;
    *(uint8_t*)0x7fff001fed6a = 0x3f;
    *(uint8_t*)0x7fff001fed69 = 0xcc;
    *(uint64_t*)0x7fff001fed68 = v4216;

    // 0x14125bc9b: mov qword ptr [rcx + r10], rax
    *(uint8_t*)0x7fff001ff00f = 0xe1;
    *(uint8_t*)0x7fff001ff00e = 0x9d;
    *(uint8_t*)0x7fff001ff00d = 0x4d;
    *(uint8_t*)0x7fff001ff00c = 0x24;
    *(uint8_t*)0x7fff001ff00b = 0x66;
    *(uint8_t*)0x7fff001ff00a = 0x3f;
    *(uint8_t*)0x7fff001ff009 = 0xcc;
    *(uint64_t*)0x7fff001ff008 = v4329;

    // 0x14125bdc4: cmp r9, rax
    *(bytes<0>*)<sym> = t328;

    // 0x14125bdcf: and eax, edx
    *(bytes<0>*)<sym> = t329;

    // 0x14125bdd4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t330;
    *(uint8_t*)0x7fff001fedde = t331;
    *(uint8_t*)0x7fff001feddd = t332;
    *(uint8_t*)0x7fff001feddc = t333;
    *(uint8_t*)0x7fff001feddb = t334;
    *(uint8_t*)0x7fff001fedda = t335;
    *(uint8_t*)0x7fff001fedd9 = t336;
    *(uint64_t*)0x7fff001fedd8 = v4694;

    // 0x14125be65: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t337;
    *(uint8_t*)0x7fff001fed9e = t338;
    *(uint8_t*)0x7fff001fed9d = t339;
    *(uint8_t*)0x7fff001fed9c = t340;
    *(uint8_t*)0x7fff001fed9b = t341;
    *(uint8_t*)0x7fff001fed9a = t342;
    *(uint8_t*)0x7fff001fed99 = t343;
    *(uint64_t*)0x7fff001fed98 = v4865;

    // 0x14125be86: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t344;
    *(uint8_t*)0x7fff001fed96 = t345;
    *(uint8_t*)0x7fff001fed95 = t346;
    *(uint8_t*)0x7fff001fed94 = t347;
    *(uint8_t*)0x7fff001fed93 = t348;
    *(uint8_t*)0x7fff001fed92 = t349;
    *(uint8_t*)0x7fff001fed91 = t350;
    *(uint64_t*)0x7fff001fed90 = v4903;

    // 0x14125becc: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t351;
    *(uint8_t*)0x7fff001feda6 = t352;
    *(uint8_t*)0x7fff001feda5 = t353;
    *(uint8_t*)0x7fff001feda4 = t354;
    *(uint8_t*)0x7fff001feda3 = t355;
    *(uint8_t*)0x7fff001feda2 = t356;
    *(uint8_t*)0x7fff001feda1 = t357;
    *(uint64_t*)0x7fff001feda0 = v4983;

    // 0x14125bedc: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5009;

    // 0x14125bf04: and r13d, ebx
    *(bytes<0>*)<sym> = t358;

    // 0x14125bf4d: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t359;
    *(uint8_t*)0x7fff001fee1e = t360;
    *(uint8_t*)0x7fff001fee1d = t361;
    *(uint8_t*)0x7fff001fee1c = t362;
    *(uint8_t*)0x7fff001fee1b = t363;
    *(uint8_t*)0x7fff001fee1a = t364;
    *(uint8_t*)0x7fff001fee19 = t365;
    *(uint64_t*)0x7fff001fee18 = v5062;

    // 0x14125c060: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5460;

    // 0x14125c0e7: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x42;
    *(uint8_t*)0x7fff001fedfe = 0xa6;
    *(uint8_t*)0x7fff001fedfd = 0x9e;
    *(uint8_t*)0x7fff001fedfc = 0xc6;
    *(uint8_t*)0x7fff001fedfb = 0xa7;
    *(uint8_t*)0x7fff001fedfa = 0xe8;
    *(uint8_t*)0x7fff001fedf9 = 0xb;
    *(uint64_t*)0x7fff001fedf8 = v5630;

    // 0x14125c0ef: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5488;

    // 0x14125c12a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5727;

    // 0x14125c159: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t366;
    *(uint8_t*)0x7fff001fedae = t367;
    *(uint8_t*)0x7fff001fedad = t368;
    *(uint8_t*)0x7fff001fedac = t369;
    *(uint8_t*)0x7fff001fedab = t370;
    *(uint8_t*)0x7fff001fedaa = t371;
    *(uint8_t*)0x7fff001feda9 = t372;
    *(uint64_t*)0x7fff001feda8 = v5794;

    // 0x14125c1b5: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5926;

    // 0x14125c1d9: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5703;

    // 0x14125c1e4: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t373;
    *(uint8_t*)0x7fff001fede6 = t374;
    *(uint8_t*)0x7fff001fede5 = t375;
    *(uint8_t*)0x7fff001fede4 = t376;
    *(uint8_t*)0x7fff001fede3 = t377;
    *(uint8_t*)0x7fff001fede2 = t378;
    *(uint8_t*)0x7fff001fede1 = t379;
    *(uint64_t*)0x7fff001fede0 = v6013;

    // 0x14125c208: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6062;

    // 0x14125c223: or eax, r8d
    *(bytes<0>*)<sym> = t380;

    // 0x14125c226: lea r15d, [rsi + r8]
    *(bytes<0>*)<sym> = t380;

    // 0x14125c239: and ebx, edx
    *(bytes<0>*)<sym> = t381;

    // 0x14125c252: lea r11d, [rdi + r13]
    *(bytes<0>*)<sym> = t382;

    // 0x14125c256: or r13d, edi
    *(bytes<0>*)<sym> = t382;

    // 0x14125c25b: cmp eax, ebx
    *(bytes<0>*)<sym> = t383;

    // 0x14125c262: cmp r15d, ebx
    *(bytes<0>*)<sym> = t383;

    // 0x14125c268: add r11d, ecx
    *(bytes<0>*)<sym> = t384;

    // 0x14125c26e: and ebx, edx
    *(bytes<0>*)<sym> = t385;

    // 0x14125c270: sub r11d, r13d
    *(bytes<0>*)<sym> = t386;

    // 0x14125c273: sub r11d, eax
    *(bytes<0>*)<sym> = t387;

    // 0x14125c276: and edx, r11d
    *(bytes<0>*)<sym> = t388;

    // 0x14125c28e: cmp r9d, ebx
    *(bytes<0>*)<sym> = t389;

    // 0x14125c295: add edi, ecx
    *(bytes<0>*)<sym> = t390;

    // 0x14125c297: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t391;

    // 0x14125c2a7: cmp edx, ebx
    *(bytes<0>*)<sym> = t392;

    // 0x14125c2ac: add r13d, eax
    *(bytes<0>*)<sym> = t393;

    // 0x14125c2af: neg r13d
    *(bytes<0>*)<sym> = t394;

    // 0x14125c2b2: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = t395;

    // 0x14125c2d9: movzx ecx, sil
    *(bytes<0>*)<sym> = t396;
    *(bytes<0>*)<sym> = t397;

    // 0x14125c321: mov qword ptr [rdx], r14
    *(uint8_t*)0x7fff001fee47 = t398;
    *(uint8_t*)0x7fff001fee46 = t399;
    *(uint8_t*)0x7fff001fee45 = t400;
    *(uint8_t*)0x7fff001fee44 = t401;
    *(uint8_t*)0x7fff001fee43 = t402;
    *(uint8_t*)0x7fff001fee42 = t403;
    *(uint8_t*)0x7fff001fee41 = t404;
    *(uint64_t*)0x7fff001fee40 = v6509;

    // 0x14125c328: mov qword ptr [rdx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t405;
    *(uint8_t*)0x7fff001fee4e = t406;
    *(uint8_t*)0x7fff001fee4d = t407;
    *(uint8_t*)0x7fff001fee4c = t408;
    *(uint8_t*)0x7fff001fee4b = t409;
    *(uint8_t*)0x7fff001fee4a = t410;
    *(uint8_t*)0x7fff001fee49 = t411;
    *(uint64_t*)0x7fff001fee48 = v6522;

    // 0x14125c32c: mov qword ptr [rdx + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t412;
    *(uint8_t*)0x7fff001fee76 = t413;
    *(uint8_t*)0x7fff001fee75 = t414;
    *(uint8_t*)0x7fff001fee74 = t415;
    *(uint8_t*)0x7fff001fee73 = t416;
    *(uint8_t*)0x7fff001fee72 = t417;
    *(uint8_t*)0x7fff001fee71 = t418;
    *(uint64_t*)0x7fff001fee70 = v6093;

    // 0x14125c330: mov qword ptr [rdx + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t419;
    *(uint8_t*)0x7fff001fef2e = t420;
    *(uint8_t*)0x7fff001fef2d = t421;
    *(uint8_t*)0x7fff001fef2c = t422;
    *(uint8_t*)0x7fff001fef2b = t423;
    *(uint8_t*)0x7fff001fef2a = t424;
    *(uint8_t*)0x7fff001fef29 = t425;
    *(uint64_t*)0x7fff001fef28 = v6472;

    // 0x14125c36b: or eax, ecx
    *(bytes<0>*)<sym> = t426;

    // 0x14125c374: or eax, r9d
    *(bytes<0>*)<sym> = t427;

    // 0x14125c384: movzx ecx, r10b
    *(bytes<0>*)<sym> = t428;
    *(bytes<0>*)<sym> = t429;

    // 0x14125c3a7: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t430;
    *(uint8_t*)0x7fff001fef36 = t431;
    *(uint8_t*)0x7fff001fef35 = t432;
    *(uint8_t*)0x7fff001fef34 = t433;
    *(uint8_t*)0x7fff001fef33 = t434;
    *(uint8_t*)0x7fff001fef32 = t435;
    *(uint8_t*)0x7fff001fef31 = t436;
    *(uint64_t*)0x7fff001fef30 = v6673;

    // 0x14125c3af: and eax, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t437;

    // 0x14125c3c3: and eax, 1
    *(bytes<0>*)<sym> = t438;

    // 0x14125c3d0: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t439;
    *(uint8_t*)0x7fff001fefb6 = t440;
    *(uint8_t*)0x7fff001fefb5 = t441;
    *(uint8_t*)0x7fff001fefb4 = t442;
    *(uint8_t*)0x7fff001fefb3 = t443;
    *(uint8_t*)0x7fff001fefb2 = t444;
    *(uint8_t*)0x7fff001fefb1 = t445;
    *(uint64_t*)0x7fff001fefb0 = v6731;

    // 0x14125c3fb: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x7a;
    *(uint8_t*)0x7fff001fefde = 0x77;
    *(uint8_t*)0x7fff001fefdd = 0xd;
    *(uint8_t*)0x7fff001fefdc = 0x1a;
    *(uint8_t*)0x7fff001fefdb = 0x28;
    *(uint8_t*)0x7fff001fefda = 0x6d;
    *(uint8_t*)0x7fff001fefd9 = 0xa1;
    *(uint64_t*)0x7fff001fefd8 = v6774;

    // 0x140399bda: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x9b;
    *(uint64_t*)0x7fff001fee38 = 0x140399bdf;

    // 0x140399be7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x9b;
    *(uint64_t*)0x7fff001feff8 = 0x140399beb;

    // 0xe19d4d24663fccee: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t446;
    *(uint8_t*)0xe19d4d24663fccee = t446;

    // 0xe19d4d24663fccf0: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t447;
    *(uint8_t*)0xe19d4d24663fccee = t447;

    // 0xe19d4d24663fccf2: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t448;
    *(uint8_t*)0xe19d4d24663fccee = t448;

    // 0xe19d4d24663fccf4: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t449;
    *(uint8_t*)0xe19d4d24663fccee = t449;

    // 0xe19d4d24663fccf6: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t450;
    *(uint8_t*)0xe19d4d24663fccee = t450;

    // 0xe19d4d24663fccf8: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t451;
    *(uint8_t*)0xe19d4d24663fccee = t451;

    // 0xe19d4d24663fccfa: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t452;
    *(uint8_t*)0xe19d4d24663fccee = t452;

    // 0xe19d4d24663fccfc: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t453;
    *(uint8_t*)0xe19d4d24663fccee = t453;

    // 0xe19d4d24663fccfe: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t454;
    *(uint8_t*)0xe19d4d24663fccee = t454;

    // 0xe19d4d24663fcd00: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t455;
    *(uint8_t*)0xe19d4d24663fccee = t455;

    // 0xe19d4d24663fcd02: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t456;
    *(uint8_t*)0xe19d4d24663fccee = t456;

    // 0xe19d4d24663fcd04: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t457;
    *(uint8_t*)0xe19d4d24663fccee = t457;

    // 0xe19d4d24663fcd06: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t458;
    *(uint8_t*)0xe19d4d24663fccee = t458;

    // 0xe19d4d24663fcd08: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t459;
    *(uint8_t*)0xe19d4d24663fccee = t459;

    // 0xe19d4d24663fcd0a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t460;
    *(uint8_t*)0xe19d4d24663fccee = t460;

    // 0xe19d4d24663fcd0c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t461;
    *(uint8_t*)0xe19d4d24663fccee = t461;

    // 0xe19d4d24663fcd0e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t462;
    *(uint8_t*)0xe19d4d24663fccee = t462;

    // 0xe19d4d24663fcd10: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t463;
    *(uint8_t*)0xe19d4d24663fccee = t463;

    // 0xe19d4d24663fcd12: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t464;
    *(uint8_t*)0xe19d4d24663fccee = t464;

    // 0xe19d4d24663fcd14: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t465;
    *(uint8_t*)0xe19d4d24663fccee = t465;

    // 0xe19d4d24663fcd16: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t466;
    *(uint8_t*)0xe19d4d24663fccee = t466;

    // 0xe19d4d24663fcd18: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t467;
    *(uint8_t*)0xe19d4d24663fccee = t467;

    // 0xe19d4d24663fcd1a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t468;
    *(uint8_t*)0xe19d4d24663fccee = t468;

    // 0xe19d4d24663fcd1c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t469;
    *(uint8_t*)0xe19d4d24663fccee = t469;

    // 0xe19d4d24663fcd1e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t470;
    *(uint8_t*)0xe19d4d24663fccee = t470;

    // 0xe19d4d24663fcd20: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t471;
    *(uint8_t*)0xe19d4d24663fccee = t471;

    // 0xe19d4d24663fcd22: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t472;
    *(uint8_t*)0xe19d4d24663fccee = t472;

    // 0xe19d4d24663fcd24: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t473;
    *(uint8_t*)0xe19d4d24663fccee = t473;

    // 0xe19d4d24663fcd26: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t474;
    *(uint8_t*)0xe19d4d24663fccee = t474;

    // 0xe19d4d24663fcd28: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t475;
    *(uint8_t*)0xe19d4d24663fccee = t475;

    // 0xe19d4d24663fcd2a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t476;
    *(uint8_t*)0xe19d4d24663fccee = t476;

    // 0xe19d4d24663fcd2c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t477;
    *(uint8_t*)0xe19d4d24663fccee = t477;

    // 0xe19d4d24663fcd2e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t478;
    *(uint8_t*)0xe19d4d24663fccee = t478;

    // 0xe19d4d24663fcd30: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t479;
    *(uint8_t*)0xe19d4d24663fccee = t479;

    // 0xe19d4d24663fcd32: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t480;
    *(uint8_t*)0xe19d4d24663fccee = t480;

    // 0xe19d4d24663fcd34: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t481;
    *(uint8_t*)0xe19d4d24663fccee = t481;

    // 0xe19d4d24663fcd36: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t482;
    *(uint8_t*)0xe19d4d24663fccee = t482;

    // 0xe19d4d24663fcd38: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t483;
    *(uint8_t*)0xe19d4d24663fccee = t483;

    // 0xe19d4d24663fcd3a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t484;
    *(uint8_t*)0xe19d4d24663fccee = t484;

    // 0xe19d4d24663fcd3c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t485;
    *(uint8_t*)0xe19d4d24663fccee = t485;

    // 0xe19d4d24663fcd3e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t486;
    *(uint8_t*)0xe19d4d24663fccee = t486;

    // 0xe19d4d24663fcd40: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t487;
    *(uint8_t*)0xe19d4d24663fccee = t487;

    // 0xe19d4d24663fcd42: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t488;
    *(uint8_t*)0xe19d4d24663fccee = t488;
```
