# Devirtualized pseudocode — chain driver_140405e5a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140405e5a` |
| seed | `0xee808124a6b127c7` |
| insns_emulated | `4000` |
| expected_insns | `1021` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140149522` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3089 |
| raw mem_writes | 6890 |
| stmts after lifting | 9979 |
| constant-only writes before fold | 6267 |
| constant-only writes after fold  | 6267 |
| byte-stores coalesced | 872 |
| stmts killed by DCE | 5463 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.24 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x0
   rdx = 0x0
   r12 = 0x7fff001fee08
   r13 = 0x6
   rsp = 0x7fff001fedb8
   rip = 0x140149524
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2805)
    t2 = (v2815 + v2958)
    t3 = (v3451 + v3244)
    t4 = (v4310 - v4244)
    t5 = (v4320 + v4312)
    t6 = (v4334 - v4330)
    t7 = (v4330 + v4244)
    t8 = (v4422 - v4418)
    t9 = (v4418 + v4244)
   t10 = (v4480 + v4312)
   t11 = (v4495 + v4487)
   t12 = (v4244 + v4549)
   t13 = (v4278 - v4549)
   t14 = (v4774 ^ v4770)
   t15 = (v4776 * v4770)
   t16 = (v4787 >> 0x3c)
   t17 = (v4796 >> 0x20)
   t18 = (v4798 >> (zext<64>(extract<7:0>(v4789)) & 0x3f))
   t19 = (v4805 ^ v4783)
   t20 = (v4832 * v4770)
   t21 = (v4845 ^ v4843)
   t22 = (v4847 * v4843)
   t23 = (v4858 >> 0x3c)
   t24 = (v4867 >> 0x20)
   t25 = (v4869 >> (zext<64>(extract<7:0>(v4860)) & 0x3f))
   t26 = (v4876 ^ v4854)
   t27 = (v4883 * v4843)
   t28 = (v4890 ^ v4839)
   t29 = (v4903 ^ v4901)
   t30 = (v4905 * v4901)
   t31 = (v4916 >> 0x3c)
   t32 = (v4925 >> 0x20)
   t33 = (v4927 >> (zext<64>(extract<7:0>(v4918)) & 0x3f))
   t34 = (v4941 + v4894)
   t35 = (v4934 ^ v4912)
   t36 = (v4951 * v4901)
   t37 = (v4958 ^ v4839)
   t38 = (v4971 ^ v4969)
   t39 = (v4973 * v4969)
   t40 = (v4984 >> 0x3c)
   t41 = (v4993 >> 0x20)
   t42 = (v4995 >> (zext<64>(extract<7:0>(v4986)) & 0x3f))
   t43 = (v5009 ^ v4962)
   t44 = (v5002 ^ v4980)
   t45 = (v5018 * v4969)
   t46 = (v5025 ^ v4839)
   t47 = (v5036 ^ v5029)
   t48 = (v5038 | v5011)
   t49 = concat(0x0, ((v5153 == 1) ? 0x1 : 0x0))
   t50 = (v5159 ^ v5157)
   t51 = (v5161 * v5157)
   t52 = (v5172 >> 0x3c)
   t53 = (v5181 >> 0x20)
   t54 = (v5183 >> (zext<64>(extract<7:0>(v5174)) & 0x3f))
   t55 = (v5190 ^ v5168)
   t56 = (v5207 * v5157)
   t57 = (v5214 ^ v4839)
   t58 = concat(0x0, ((v5240 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v5244)
   t60 = (v5245 * v4943)
   t61 = (v5282 - v5252)
   t62 = (v5284 + 0x4321)
   t63 = (v5340 + v5252)
   t64 = (v5381 - v5344)
   t65 = (v5433 + v5383)
   t66 = (v5344 + v5651)
   t67 = (v5679 - v5666)
   t68 = (v5906 - v5344)
   t69 = (v5908 - v5651)
   t70 = (v5916 - v5702)
   t71 = (v5932 + v5924)
   t72 = (v5950 ^ v5946)
   t73 = (v5952 * v5946)
   t74 = (v5963 >> 0x3c)
   t75 = (v5972 >> 0x20)
   t76 = (v5974 >> (zext<64>(extract<7:0>(v5965)) & 0x3f))
   t77 = (v5988 + v5666)
   t78 = (v5981 ^ v5959)
   t79 = (v5998 * v5946)
   t80 = (v6011 ^ v6009)
   t81 = (v6013 * v6009)
   t82 = (v6024 >> 0x3c)
   t83 = (v6033 >> 0x20)
   t84 = (v6035 >> (zext<64>(extract<7:0>(v6026)) & 0x3f))
   t85 = (v6042 ^ v6020)
   t86 = (v6049 * v6009)
   t87 = (v6005 ^ v6056)
   t88 = (v6067 ^ v6060)
   t89 = (v6078 ^ v6076)
   t90 = (v6080 * v6076)
   t91 = (v6091 >> 0x3c)
   t92 = (v6100 >> 0x20)
   t93 = (v6102 >> (zext<64>(extract<7:0>(v6093)) & 0x3f))
   t94 = (v6109 ^ v6087)
   t95 = (v6116 * v6076)
   t96 = (v6123 ^ v6056)
   t97 = (v6136 ^ v6134)
   t98 = (v6138 * v6134)
   t99 = (v6149 >> 0x3c)
  t100 = (v6158 >> 0x20)
  t101 = (v6160 >> (zext<64>(extract<7:0>(v6151)) & 0x3f))
  t102 = (v6174 ^ v6127)
  t103 = (v6176 | v6069)
  t104 = (v6167 ^ v6145)
  t105 = (v6190 * v6134)
  t106 = (v6197 ^ v6056)
  t107 = (v6208 ^ v6201)
  t108 = (v6228 - v5990)
  t109 = (v6210 | v6183)
  t110 = concat(0x0, ((v6256 == 1) ? 0x1 : 0x0))
  t111 = (v5948 ^ v6260)
  t112 = (v6262 * v6260)
  t113 = (v6273 >> 0x3c)
  t114 = (v6282 >> 0x20)
  t115 = (v6284 >> (zext<64>(extract<7:0>(v6275)) & 0x3f))
  t116 = (v6291 ^ v6269)
  t117 = (v6305 * v6260)
  t118 = (v6312 ^ v6056)
  t119 = (v6334 - v5344)
  t120 = (v6336 - v5651)
  t121 = (v6344 - v5702)
  t122 = (v6376 + v6368)
  t123 = (v5990 + v3101)
  t124 = (v6402 + v6394)
  t125 = (v6468 - v6466)
  t126 = (v6514 - v6466)
  t127 = (v6516 + v6495)
  t128 = (v6524 - v6489)
  t129 = (v6489 + v6466)
  t130 = (v6550 + v6567)
  t131 = -(v6567)
  t132 = (v6645 - v6643)
  t133 = concat(extract<63:8>(v6615), 0x0)
  t134 = -(v6775)
  t135 = -(v6919)
  t136 = (v7405 - v7407)
  t137 = (v7424 + v7407)
  t138 = -(v7447)
  t139 = -(v7480)
  t140 = (v7515 - v7517)
  t141 = (v7693 + v6316)
  t142 = (v7876 + v7142)
  t143 = zext<?>(v8698)
  t144 = zext<?>(v8775)
  t145 = zext<?>(v8852)
  t146 = zext<?>(v9005)
  t147 = zext<?>(v9234)
  t148 = zext<?>(v9273)
  t149 = zext<?>(v9350)
  t150 = zext<?>(v9465)
  t151 = zext<?>(v9504)
  t152 = zext<?>(v9543)
  t153 = (v9683 + v7924)
  t154 = concat(extract<63:8>(v9857), 0x1)
  t155 = concat(extract<63:8>(v7954), 0x0)
  t156 = (0x1 + v9801)
  t157 = (0x2 + v9801)
  t158 = (0x3 + v9801)
  t159 = (0x4 + v9801)
  t160 = (0x5 + v9801)
  t161 = (v9801 + 0x6)
  t162 = (0x8 + v10146)
  t163 = concat(extract<63:8>(v10401), 0x1)
  t164 = concat(extract<63:8>(v10172), 0x0)
  t165 = (0x1 + v10345)
  t166 = (0x2 + v10345)
  t167 = (0x3 + v10345)
  t168 = (0x4 + v10345)
  t169 = (0x5 + v10345)
  t170 = (v10345 + 0x6)
  t171 = (0x8 + v10690)
  t172 = concat(extract<63:8>(v10945), 0x1)
  t173 = concat(extract<63:8>(v10716), 0x0)
  t174 = (0x1 + v10889)
  t175 = (0x2 + v10889)
  t176 = (0x3 + v10889)
  t177 = (0x4 + v10889)
  t178 = (0x5 + v10889)
  t179 = (v10889 + 0x6)
  t180 = (0x8 + v11234)
  t181 = concat(extract<63:8>(v11489), 0x1)
  t182 = concat(extract<63:8>(v11260), 0x0)
  t183 = (0x1 + v11433)
  t184 = (0x2 + v11433)
  t185 = (0x3 + v11433)
  t186 = (0x4 + v11433)
  t187 = (0x5 + v11433)
  t188 = (v11433 + 0x6)
  t189 = (0x8 + v11778)
  t190 = concat(extract<63:8>(v12033), 0x1)
  t191 = concat(extract<63:8>(v11804), 0x0)
  t192 = (0x1 + v11977)
  t193 = (0x2 + v11977)
  t194 = (0x3 + v11977)
  t195 = (0x4 + v11977)
  t196 = (0x5 + v11977)
  t197 = (v11977 + 0x6)
  t198 = (0x8 + v12322)
  t199 = concat(extract<63:8>(v12577), 0x1)
  t200 = concat(extract<63:8>(v12348), 0x0)
  t201 = (0x1 + v12521)
  t202 = (0x2 + v12521)
  t203 = (0x3 + v12521)
  t204 = (0x4 + v12521)
  t205 = (0x5 + v12521)
  t206 = (v12521 + 0x6)
  t207 = (0x8 + v12866)
  t208 = concat(extract<63:8>(v13121), 0x1)
  t209 = concat(extract<63:8>(v12892), 0x0)
  t210 = (0x1 + v13065)
  t211 = (0x2 + v13065)
  t212 = (0x3 + v13065)
  t213 = (0x4 + v13065)
  t214 = (0x5 + v13065)
  t215 = (v13065 + 0x6)
  t216 = (0x8 + v13410)
  t217 = concat(extract<63:8>(v13665), 0x1)
  t218 = concat(extract<63:8>(v13436), 0x0)
  t219 = (0x1 + v13609)
  t220 = (0x2 + v13609)
  t221 = (0x3 + v13609)
  t222 = (0x4 + v13609)
  t223 = (0x5 + v13609)
  t224 = (v13609 + 0x6)
  t225 = (0x8 + v13954)
  t226 = zext<?>(v14156)
  t227 = zext<?>(v14307)
  t228 = zext<?>(v14488)
  t229 = zext<?>(v14849)
  t230 = (v15817 - v15811)
  t231 = (v15821 + v15964)
  t232 = (v16457 + v16250)
  t233 = (v17316 - v17250)
  t234 = (v17326 + v17318)
  t235 = (v17486 + v17318)
  t236 = (v17501 + v17493)
  t237 = (v17780 ^ v17776)
  t238 = (v17782 * v17776)
  t239 = (v17793 >> 0x3c)
  t240 = (v17802 >> 0x20)
  t241 = (v17804 >> (zext<64>(extract<7:0>(v17795)) & 0x3f))
  t242 = (v17811 ^ v17789)
  t243 = (v17838 * v17776)
  t244 = (v17851 ^ v17849)
  t245 = (v17853 * v17849)
  t246 = (v17864 >> 0x3c)
  t247 = (v17873 >> 0x20)
  t248 = (v17875 >> (zext<64>(extract<7:0>(v17866)) & 0x3f))
  t249 = (v17882 ^ v17860)
  t250 = (v17889 * v17849)
  t251 = (v17896 ^ v17845)
  t252 = (v17909 ^ v17907)
  t253 = (v17911 * v17907)
  t254 = (v17922 >> 0x3c)
  t255 = (v17931 >> 0x20)
  t256 = (v17933 >> (zext<64>(extract<7:0>(v17924)) & 0x3f))
  t257 = (v17947 + v17900)
  t258 = (v17940 ^ v17918)
  t259 = (v17957 * v17907)
  t260 = (v17964 ^ v17845)
  t261 = (v17977 ^ v17975)
  t262 = (v17979 * v17975)
  t263 = (v17990 >> 0x3c)
  t264 = (v17999 >> 0x20)
  t265 = (v18001 >> (zext<64>(extract<7:0>(v17992)) & 0x3f))
  t266 = (v18015 ^ v17968)
  t267 = (v18008 ^ v17986)
  t268 = (v18024 * v17975)
  t269 = (v18031 ^ v17845)
  t270 = (v18042 ^ v18035)
  t271 = (v18044 | v18017)
  t272 = concat(0x0, ((v18159 == 1) ? 0x1 : 0x0))
  t273 = (v18165 ^ v18163)
  t274 = (v18167 * v18163)
  t275 = (v18178 >> 0x3c)
  t276 = (v18187 >> 0x20)
  t277 = (v18189 >> (zext<64>(extract<7:0>(v18180)) & 0x3f))
  t278 = (v18196 ^ v18174)
  t279 = (v18213 * v18163)
  t280 = (v18220 ^ v17845)
  t281 = concat(0x0, ((v18246 == 1) ? 0x1 : 0x0))
  t282 = zext<?>(v18250)
  t283 = (v18251 * v17949)
  t284 = (v18288 - v18258)
  t285 = (v18290 + 0x4321)
  t286 = (v18346 + v18258)
  t287 = (v18387 - v18350)
  t288 = (v18439 + v18389)
  t289 = (v18685 - v18672)
  t290 = (v18912 - v18350)
  t291 = (v18938 + v18930)
  t292 = (v18956 ^ v18952)
  t293 = (v18958 * v18952)
  t294 = (v18969 >> 0x3c)
  t295 = (v18978 >> 0x20)
  t296 = (v18980 >> (zext<64>(extract<7:0>(v18971)) & 0x3f))
  t297 = (v18987 ^ v18965)
  t298 = (v19004 * v18952)
  t299 = (v19017 ^ v19015)
  t300 = (v19019 * v19015)
  t301 = (v19030 >> 0x3c)
  t302 = (v19039 >> 0x20)
  t303 = (v19041 >> (zext<64>(extract<7:0>(v19032)) & 0x3f))
  t304 = (v19048 ^ v19026)
  t305 = (v19055 * v19015)
  t306 = (v19011 ^ v19062)
  t307 = (v19073 ^ v19066)
  t308 = (v19084 ^ v19082)
  t309 = (v19086 * v19082)
  t310 = (v19097 >> 0x3c)
  t311 = (v19106 >> 0x20)
  t312 = (v19108 >> (zext<64>(extract<7:0>(v19099)) & 0x3f))
  t313 = (v19115 ^ v19093)
  t314 = (v19122 * v19082)
  t315 = (v19129 ^ v19062)
  t316 = (v19142 ^ v19140)
  t317 = (v19144 * v19140)
  t318 = (v19155 >> 0x3c)
  t319 = (v19164 >> 0x20)
  t320 = (v19166 >> (zext<64>(extract<7:0>(v19157)) & 0x3f))
  t321 = (v19180 ^ v19133)
  t322 = (v19182 | v19075)
  t323 = (v19173 ^ v19151)
  t324 = (v19196 * v19140)
  t325 = (v19203 ^ v19062)
  t326 = (v19214 ^ v19207)
  t327 = (v19234 - v18996)
  t328 = (v19216 | v19189)
  t329 = concat(0x0, ((v19262 == 1) ? 0x1 : 0x0))
  t330 = (v18954 ^ v19266)
  t331 = (v19268 * v19266)
  t332 = (v19279 >> 0x3c)
  t333 = (v19288 >> 0x20)
  t334 = (v19290 >> (zext<64>(extract<7:0>(v19281)) & 0x3f))
  t335 = (v19297 ^ v19275)
  t336 = (v19311 * v19266)
  t337 = (v19318 ^ v19062)
  t338 = (v19340 - v18350)
  t339 = (v19382 + v19374)
  t340 = (v18996 + v16107)
  t341 = (v19408 + v19400)
  t342 = (v19474 - v19472)
  t343 = (v19520 - v19472)
  t344 = (v19522 + v19501)
  t345 = (v19651 - v19649)
  t346 = concat(extract<63:8>(v19621), 0x1)
  t347 = -(v19781)
  t348 = -(v19925)
  t349 = (v20411 - v20413)
  t350 = (v20430 + v20413)
  t351 = -(v20453)
  t352 = -(v20486)
  t353 = -(v20523)
  t354 = (v20699 + v19322)
  t355 = (v20882 + v20148)
  t356 = zext<?>(v21704)
  t357 = zext<?>(v21781)
  t358 = zext<?>(v21858)
  t359 = zext<?>(v22011)
  t360 = zext<?>(v22240)
  t361 = zext<?>(v22279)
  t362 = zext<?>(v22356)
  t363 = zext<?>(v22471)
  t364 = zext<?>(v22510)
  t365 = zext<?>(v22549)
  t366 = (v22689 + v20930)
  t367 = concat(extract<63:8>(v22863), 0x1)
  t368 = concat(extract<63:8>(v20960), 0x0)
  t369 = (0x1 + v22807)
  t370 = (0x2 + v22807)
  t371 = (0x3 + v22807)
  t372 = (0x4 + v22807)
  t373 = (0x5 + v22807)
  t374 = (v22807 + 0x6)
  t375 = (0x8 + v23152)
  t376 = concat(extract<63:8>(v23407), 0x1)
  t377 = concat(extract<63:8>(v23178), 0x0)
  t378 = (0x1 + v23351)
  t379 = (0x2 + v23351)
  t380 = (0x3 + v23351)
  t381 = (0x4 + v23351)
  t382 = (0x5 + v23351)
  t383 = (v23351 + 0x6)
  t384 = (0x8 + v23696)
  t385 = concat(extract<63:8>(v23951), 0x1)
  t386 = extract<63:56>(v2048)
  t387 = extract<55:48>(v2048)
  t388 = extract<47:40>(v2048)
  t389 = extract<39:32>(v2048)
  t390 = extract<31:24>(v2048)
  t391 = extract<23:16>(v2048)
  t392 = extract<15:8>(v2048)
  t393 = extract<63:56>(v2050)
  t394 = extract<55:48>(v2050)
  t395 = extract<47:40>(v2050)
  t396 = extract<39:32>(v2050)
  t397 = extract<31:24>(v2050)
  t398 = extract<23:16>(v2050)
  t399 = extract<15:8>(v2050)
  t400 = extract<63:56>(v2054)
  t401 = extract<55:48>(v2054)
  t402 = extract<47:40>(v2054)
  t403 = extract<39:32>(v2054)
  t404 = extract<31:24>(v2054)
  t405 = extract<23:16>(v2054)
  t406 = extract<15:8>(v2054)
  t407 = extract<63:56>(v2058)
  t408 = extract<55:48>(v2058)
  t409 = extract<47:40>(v2058)
  t410 = extract<39:32>(v2058)
  t411 = extract<31:24>(v2058)
  t412 = extract<23:16>(v2058)
  t413 = extract<15:8>(v2058)
  t414 = extract<63:56>(v2056)
  t415 = extract<55:48>(v2056)
  t416 = extract<47:40>(v2056)
  t417 = extract<39:32>(v2056)
  t418 = extract<31:24>(v2056)
  t419 = extract<23:16>(v2056)
  t420 = extract<15:8>(v2056)
  t421 = extract<63:56>(v2051)
  t422 = extract<55:48>(v2051)
  t423 = extract<47:40>(v2051)
  t424 = extract<39:32>(v2051)
  t425 = extract<31:24>(v2051)
  t426 = extract<23:16>(v2051)
  t427 = extract<15:8>(v2051)
  t428 = extract<63:56>(v2053)
  t429 = extract<55:48>(v2053)
  t430 = extract<47:40>(v2053)
  t431 = extract<39:32>(v2053)
  t432 = extract<31:24>(v2053)
  t433 = extract<23:16>(v2053)
  t434 = extract<15:8>(v2053)
  t435 = extract<63:56>(v2055)
  t436 = extract<55:48>(v2055)
  t437 = extract<47:40>(v2055)
  t438 = extract<39:32>(v2055)
  t439 = extract<31:24>(v2055)
  t440 = extract<23:16>(v2055)
  t441 = extract<15:8>(v2055)
  t442 = extract<63:56>(v2057)
  t443 = extract<55:48>(v2057)
  t444 = extract<47:40>(v2057)
  t445 = extract<39:32>(v2057)
  t446 = extract<31:24>(v2057)
  t447 = extract<23:16>(v2057)
  t448 = extract<15:8>(v2057)
  t449 = extract<63:56>(v2403)
  t450 = extract<55:48>(v2403)
  t451 = extract<47:40>(v2403)
  t452 = extract<39:32>(v2403)
  t453 = extract<31:24>(v2403)
  t454 = extract<23:16>(v2403)
  t455 = extract<15:8>(v2403)
  t456 = extract<63:56>(v2059)
  t457 = extract<55:48>(v2059)
  t458 = extract<47:40>(v2059)
  t459 = extract<39:32>(v2059)
  t460 = extract<31:24>(v2059)
  t461 = extract<23:16>(v2059)
  t462 = extract<15:8>(v2059)
  t463 = extract<63:56>(v2049)
  t464 = extract<55:48>(v2049)
  t465 = extract<47:40>(v2049)
  t466 = extract<39:32>(v2049)
  t467 = extract<31:24>(v2049)
  t468 = extract<23:16>(v2049)
  t469 = extract<15:8>(v2049)
  t470 = extract<63:56>(v3114)
  t471 = extract<55:48>(v3114)
  t472 = extract<47:40>(v3114)
  t473 = extract<39:32>(v3114)
  t474 = extract<31:24>(v3114)
  t475 = extract<23:16>(v3114)
  t476 = extract<15:8>(v3114)
  t477 = extract<63:56>(v3127)
  t478 = extract<55:48>(v3127)
  t479 = extract<47:40>(v3127)
  t480 = extract<39:32>(v3127)
  t481 = extract<31:24>(v3127)
  t482 = extract<23:16>(v3127)
  t483 = extract<15:8>(v3127)
  t484 = extract<63:56>(v3140)
  t485 = extract<55:48>(v3140)
  t486 = extract<47:40>(v3140)
  t487 = extract<39:32>(v3140)
  t488 = extract<31:24>(v3140)
  t489 = extract<23:16>(v3140)
  t490 = extract<15:8>(v3140)
  t491 = extract<63:56>(v3153)
  t492 = extract<55:48>(v3153)
  t493 = extract<47:40>(v3153)
  t494 = extract<39:32>(v3153)
  t495 = extract<31:24>(v3153)
  t496 = extract<23:16>(v3153)
  t497 = extract<15:8>(v3153)
  t498 = extract<63:56>(v3192)
  t499 = extract<55:48>(v3192)
  t500 = extract<47:40>(v3192)
  t501 = extract<39:32>(v3192)
  t502 = extract<31:24>(v3192)
  t503 = extract<23:16>(v3192)
  t504 = extract<15:8>(v3192)
  t505 = extract<63:56>(v3205)
  t506 = extract<55:48>(v3205)
  t507 = extract<47:40>(v3205)
  t508 = extract<39:32>(v3205)
  t509 = extract<31:24>(v3205)
  t510 = extract<23:16>(v3205)
  t511 = extract<15:8>(v3205)
  t512 = extract<63:56>(v3218)
  t513 = extract<55:48>(v3218)
  t514 = extract<47:40>(v3218)
  t515 = extract<39:32>(v3218)
  t516 = extract<31:24>(v3218)
  t517 = extract<23:16>(v3218)
  t518 = extract<15:8>(v3218)
  t519 = extract<63:56>(v2805)
  t520 = extract<55:48>(v2805)
  t521 = extract<47:40>(v2805)
  t522 = extract<39:32>(v2805)
  t523 = extract<31:24>(v2805)
  t524 = extract<23:16>(v2805)
  t525 = extract<15:8>(v2805)
  t526 = (v5218 - v5225)
  t527 = (extract<31:0>(v5242) & extract<31:0>(v5155))
  t528 = extract<63:56>(v5651)
  t529 = extract<55:48>(v5651)
  t530 = extract<47:40>(v5651)
  t531 = extract<39:32>(v5651)
  t532 = extract<31:24>(v5651)
  t533 = extract<23:16>(v5651)
  t534 = extract<15:8>(v5651)
  t535 = extract<63:56>(v6316)
  t536 = extract<55:48>(v6316)
  t537 = extract<47:40>(v6316)
  t538 = extract<39:32>(v6316)
  t539 = extract<31:24>(v6316)
  t540 = extract<23:16>(v6316)
  t541 = extract<15:8>(v6316)
  t542 = extract<63:56>(v6429)
  t543 = extract<55:48>(v6429)
  t544 = extract<47:40>(v6429)
  t545 = extract<39:32>(v6429)
  t546 = extract<31:24>(v6429)
  t547 = extract<23:16>(v6429)
  t548 = extract<15:8>(v6429)
  t549 = extract<63:56>(v6615)
  t550 = extract<55:48>(v6615)
  t551 = extract<47:40>(v6615)
  t552 = extract<39:32>(v6615)
  t553 = extract<31:24>(v6615)
  t554 = extract<23:16>(v6615)
  t555 = extract<15:8>(v6615)
  t556 = extract<63:56>(v6900)
  t557 = extract<55:48>(v6900)
  t558 = extract<47:40>(v6900)
  t559 = extract<39:32>(v6900)
  t560 = extract<31:24>(v6900)
  t561 = extract<23:16>(v6900)
  t562 = extract<15:8>(v6900)
  t563 = extract<63:56>(v7142)
  t564 = extract<55:48>(v7142)
  t565 = extract<47:40>(v7142)
  t566 = extract<39:32>(v7142)
  t567 = extract<31:24>(v7142)
  t568 = extract<23:16>(v7142)
  t569 = extract<15:8>(v7142)
  t570 = extract<63:56>(v7155)
  t571 = extract<55:48>(v7155)
  t572 = extract<47:40>(v7155)
  t573 = extract<39:32>(v7155)
  t574 = extract<31:24>(v7155)
  t575 = extract<23:16>(v7155)
  t576 = extract<15:8>(v7155)
  t577 = extract<63:56>(v7168)
  t578 = extract<55:48>(v7168)
  t579 = extract<47:40>(v7168)
  t580 = extract<39:32>(v7168)
  t581 = extract<31:24>(v7168)
  t582 = extract<23:16>(v7168)
  t583 = extract<15:8>(v7168)
  t584 = extract<63:56>(v6933)
  t585 = extract<55:48>(v6933)
  t586 = extract<47:40>(v6933)
  t587 = extract<39:32>(v6933)
  t588 = extract<31:24>(v6933)
  t589 = extract<23:16>(v6933)
  t590 = extract<15:8>(v6933)
  t591 = extract<63:56>(v6789)
  t592 = extract<55:48>(v6789)
  t593 = extract<47:40>(v6789)
  t594 = extract<39:32>(v6789)
  t595 = extract<31:24>(v6789)
  t596 = extract<23:16>(v6789)
  t597 = extract<15:8>(v6789)
  t598 = extract<63:56>(v7428)
  t599 = extract<55:48>(v7428)
  t600 = extract<47:40>(v7428)
  t601 = extract<39:32>(v7428)
  t602 = extract<31:24>(v7428)
  t603 = extract<23:16>(v7428)
  t604 = extract<15:8>(v7428)
  t605 = extract<63:56>(v7461)
  t606 = extract<55:48>(v7461)
  t607 = extract<47:40>(v7461)
  t608 = extract<39:32>(v7461)
  t609 = extract<31:24>(v7461)
  t610 = extract<23:16>(v7461)
  t611 = extract<15:8>(v7461)
  t612 = extract<63:56>(v7496)
  t613 = extract<55:48>(v7496)
  t614 = extract<47:40>(v7496)
  t615 = extract<39:32>(v7496)
  t616 = extract<31:24>(v7496)
  t617 = extract<23:16>(v7496)
  t618 = extract<15:8>(v7496)
  t619 = extract<63:56>(v7531)
  t620 = extract<55:48>(v7531)
  t621 = extract<47:40>(v7531)
  t622 = extract<39:32>(v7531)
  t623 = extract<31:24>(v7531)
  t624 = extract<23:16>(v7531)
  t625 = extract<15:8>(v7531)
  t626 = extract<63:56>(v7918)
  t627 = extract<55:48>(v7918)
  t628 = extract<47:40>(v7918)
  t629 = extract<39:32>(v7918)
  t630 = extract<31:24>(v7918)
  t631 = extract<23:16>(v7918)
  t632 = extract<15:8>(v7918)
  t633 = extract<63:56>(v7924)
  t634 = extract<55:48>(v7924)
  t635 = extract<47:40>(v7924)
  t636 = extract<39:32>(v7924)
  t637 = extract<31:24>(v7924)
  t638 = extract<23:16>(v7924)
  t639 = extract<15:8>(v7924)
  t640 = extract<63:56>(v7930)
  t641 = extract<55:48>(v7930)
  t642 = extract<47:40>(v7930)
  t643 = extract<39:32>(v7930)
  t644 = extract<31:24>(v7930)
  t645 = extract<23:16>(v7930)
  t646 = extract<15:8>(v7930)
  t647 = extract<63:56>(v7938)
  t648 = extract<55:48>(v7938)
  t649 = extract<47:40>(v7938)
  t650 = extract<39:32>(v7938)
  t651 = extract<31:24>(v7938)
  t652 = extract<23:16>(v7938)
  t653 = extract<15:8>(v7938)
  t654 = extract<63:56>(v7968)
  t655 = extract<55:48>(v7968)
  t656 = extract<47:40>(v7968)
  t657 = extract<39:32>(v7968)
  t658 = extract<31:24>(v7968)
  t659 = extract<23:16>(v7968)
  t660 = extract<15:8>(v7968)
  t661 = extract<63:56>(v7948)
  t662 = extract<55:48>(v7948)
  t663 = extract<47:40>(v7948)
  t664 = extract<39:32>(v7948)
  t665 = extract<31:24>(v7948)
  t666 = extract<23:16>(v7948)
  t667 = extract<15:8>(v7948)
  t668 = extract<63:56>(v7952)
  t669 = extract<55:48>(v7952)
  t670 = extract<47:40>(v7952)
  t671 = extract<39:32>(v7952)
  t672 = extract<31:24>(v7952)
  t673 = extract<23:16>(v7952)
  t674 = extract<15:8>(v7952)
  t675 = extract<63:56>(v7954)
  t676 = extract<55:48>(v7954)
  t677 = extract<47:40>(v7954)
  t678 = extract<39:32>(v7954)
  t679 = extract<31:24>(v7954)
  t680 = extract<23:16>(v7954)
  t681 = extract<15:8>(v7954)
  t682 = extract<63:56>(v7960)
  t683 = extract<55:48>(v7960)
  t684 = extract<47:40>(v7960)
  t685 = extract<39:32>(v7960)
  t686 = extract<31:24>(v7960)
  t687 = extract<23:16>(v7960)
  t688 = extract<15:8>(v7960)
  t689 = extract<63:56>(v8340)
  t690 = extract<55:48>(v8340)
  t691 = extract<47:40>(v8340)
  t692 = extract<39:32>(v8340)
  t693 = extract<31:24>(v8340)
  t694 = extract<23:16>(v8340)
  t695 = extract<15:8>(v8340)
  t696 = extract<63:56>(v7970)
  t697 = extract<55:48>(v7970)
  t698 = extract<47:40>(v7970)
  t699 = extract<39:32>(v7970)
  t700 = extract<31:24>(v7970)
  t701 = extract<23:16>(v7970)
  t702 = extract<15:8>(v7970)
  t703 = extract<63:56>(v7974)
  t704 = extract<55:48>(v7974)
  t705 = extract<47:40>(v7974)
  t706 = extract<39:32>(v7974)
  t707 = extract<31:24>(v7974)
  t708 = extract<23:16>(v7974)
  t709 = extract<15:8>(v7974)
  t710 = concat(v8031, v8032, v8033, v8034, v8035, v8036, v8037, v8038, v8012, v8013, v8014, v8015, v8016, v8017, v8018, v8019)
  t711 = concat(v8061, v8062, v8063, v8064, v8065, v8066, v8067, v8068, v8042, v8043, v8044, v8045, v8046, v8047, v8048, v8049)
  t712 = concat(v8102, v8103, v8104, v8105, v8106, v8107, v8108, v8109, v8091, v8092, v8093, v8094, v8095, v8096, v8097, v8098)
  t713 = concat(v8208, v8209, v8210, v8211, v8212, v8213, v8214, v8215, v8170, v8171, v8172, v8173, v8174, v8175, v8176, v8177)
  t714 = concat(v8398, v8399, v8400, v8401, v8402, v8403, v8404, v8405, v8387, v8388, v8389, v8390, v8391, v8392, v8393, v8394)
  t715 = concat(v8420, v8421, v8422, v8423, v8424, v8425, v8426, v8427, v8409, v8410, v8411, v8412, v8413, v8414, v8415, v8416)
  t716 = concat(v8461, v8462, v8463, v8464, v8465, v8466, v8467, v8468, v8442, v8443, v8444, v8445, v8446, v8447, v8448, v8449)
  t717 = concat(v8521, v8522, v8523, v8524, v8525, v8526, v8527, v8528, v8502, v8503, v8504, v8505, v8506, v8507, v8508, v8509)
  t718 = concat(v8551, v8552, v8553, v8554, v8555, v8556, v8557, v8558, v8532, v8533, v8534, v8535, v8536, v8537, v8538, v8539)
  t719 = concat(v8562, v8563, v8564, v8565, v8566, v8567, v8568, v8569, v8543, v8544, v8545, v8546, v8547, v8548, v8549, v8550)
  t720 = extract<63:56>(v9681)
  t721 = extract<55:48>(v9681)
  t722 = extract<47:40>(v9681)
  t723 = extract<39:32>(v9681)
  t724 = extract<31:24>(v9681)
  t725 = extract<23:16>(v9681)
  t726 = extract<15:8>(v9681)
  t727 = extract<63:56>(v9685)
  t728 = extract<55:48>(v9685)
  t729 = extract<47:40>(v9685)
  t730 = extract<39:32>(v9685)
  t731 = extract<31:24>(v9685)
  t732 = extract<23:16>(v9685)
  t733 = extract<15:8>(v9685)
  t734 = extract<63:56>(v9803)
  t735 = extract<55:48>(v9803)
  t736 = extract<47:40>(v9803)
  t737 = extract<39:32>(v9803)
  t738 = extract<31:24>(v9803)
  t739 = extract<23:16>(v9803)
  t740 = extract<15:8>(v9803)
  t741 = extract<63:56>(v9842)
  t742 = extract<55:48>(v9842)
  t743 = extract<47:40>(v9842)
  t744 = extract<39:32>(v9842)
  t745 = extract<31:24>(v9842)
  t746 = extract<23:16>(v9842)
  t747 = extract<15:8>(v9842)
  t748 = extract<63:56>(v9857)
  t749 = extract<55:48>(v9857)
  t750 = extract<47:40>(v9857)
  t751 = extract<39:32>(v9857)
  t752 = extract<31:24>(v9857)
  t753 = extract<23:16>(v9857)
  t754 = extract<15:8>(v9857)
  t755 = extract<63:56>(v10150)
  t756 = extract<55:48>(v10150)
  t757 = extract<47:40>(v10150)
  t758 = extract<39:32>(v10150)
  t759 = extract<31:24>(v10150)
  t760 = extract<23:16>(v10150)
  t761 = extract<15:8>(v10150)
  t762 = extract<63:56>(v10168)
  t763 = extract<55:48>(v10168)
  t764 = extract<47:40>(v10168)
  t765 = extract<39:32>(v10168)
  t766 = extract<31:24>(v10168)
  t767 = extract<23:16>(v10168)
  t768 = extract<15:8>(v10168)
  t769 = extract<63:56>(v10172)
  t770 = extract<55:48>(v10172)
  t771 = extract<47:40>(v10172)
  t772 = extract<39:32>(v10172)
  t773 = extract<31:24>(v10172)
  t774 = extract<23:16>(v10172)
  t775 = extract<15:8>(v10172)
  t776 = extract<63:56>(v10318)
  t777 = extract<55:48>(v10318)
  t778 = extract<47:40>(v10318)
  t779 = extract<39:32>(v10318)
  t780 = extract<31:24>(v10318)
  t781 = extract<23:16>(v10318)
  t782 = extract<15:8>(v10318)
  t783 = extract<63:56>(v10347)
  t784 = extract<55:48>(v10347)
  t785 = extract<47:40>(v10347)
  t786 = extract<39:32>(v10347)
  t787 = extract<31:24>(v10347)
  t788 = extract<23:16>(v10347)
  t789 = extract<15:8>(v10347)
  t790 = extract<63:56>(v10386)
  t791 = extract<55:48>(v10386)
  t792 = extract<47:40>(v10386)
  t793 = extract<39:32>(v10386)
  t794 = extract<31:24>(v10386)
  t795 = extract<23:16>(v10386)
  t796 = extract<15:8>(v10386)
  t797 = extract<63:56>(v10401)
  t798 = extract<55:48>(v10401)
  t799 = extract<47:40>(v10401)
  t800 = extract<39:32>(v10401)
  t801 = extract<31:24>(v10401)
  t802 = extract<23:16>(v10401)
  t803 = extract<15:8>(v10401)
  t804 = extract<63:56>(v10694)
  t805 = extract<55:48>(v10694)
  t806 = extract<47:40>(v10694)
  t807 = extract<39:32>(v10694)
  t808 = extract<31:24>(v10694)
  t809 = extract<23:16>(v10694)
  t810 = extract<15:8>(v10694)
  t811 = extract<63:56>(v10712)
  t812 = extract<55:48>(v10712)
  t813 = extract<47:40>(v10712)
  t814 = extract<39:32>(v10712)
  t815 = extract<31:24>(v10712)
  t816 = extract<23:16>(v10712)
  t817 = extract<15:8>(v10712)
  t818 = extract<63:56>(v10716)
  t819 = extract<55:48>(v10716)
  t820 = extract<47:40>(v10716)
  t821 = extract<39:32>(v10716)
  t822 = extract<31:24>(v10716)
  t823 = extract<23:16>(v10716)
  t824 = extract<15:8>(v10716)
  t825 = extract<63:56>(v10862)
  t826 = extract<55:48>(v10862)
  t827 = extract<47:40>(v10862)
  t828 = extract<39:32>(v10862)
  t829 = extract<31:24>(v10862)
  t830 = extract<23:16>(v10862)
  t831 = extract<15:8>(v10862)
  t832 = extract<63:56>(v10891)
  t833 = extract<55:48>(v10891)
  t834 = extract<47:40>(v10891)
  t835 = extract<39:32>(v10891)
  t836 = extract<31:24>(v10891)
  t837 = extract<23:16>(v10891)
  t838 = extract<15:8>(v10891)
  t839 = extract<63:56>(v10930)
  t840 = extract<55:48>(v10930)
  t841 = extract<47:40>(v10930)
  t842 = extract<39:32>(v10930)
  t843 = extract<31:24>(v10930)
  t844 = extract<23:16>(v10930)
  t845 = extract<15:8>(v10930)
  t846 = extract<63:56>(v10945)
  t847 = extract<55:48>(v10945)
  t848 = extract<47:40>(v10945)
  t849 = extract<39:32>(v10945)
  t850 = extract<31:24>(v10945)
  t851 = extract<23:16>(v10945)
  t852 = extract<15:8>(v10945)
  t853 = extract<63:56>(v11238)
  t854 = extract<55:48>(v11238)
  t855 = extract<47:40>(v11238)
  t856 = extract<39:32>(v11238)
  t857 = extract<31:24>(v11238)
  t858 = extract<23:16>(v11238)
  t859 = extract<15:8>(v11238)
  t860 = extract<63:56>(v11256)
  t861 = extract<55:48>(v11256)
  t862 = extract<47:40>(v11256)
  t863 = extract<39:32>(v11256)
  t864 = extract<31:24>(v11256)
  t865 = extract<23:16>(v11256)
  t866 = extract<15:8>(v11256)
  t867 = extract<63:56>(v11260)
  t868 = extract<55:48>(v11260)
  t869 = extract<47:40>(v11260)
  t870 = extract<39:32>(v11260)
  t871 = extract<31:24>(v11260)
  t872 = extract<23:16>(v11260)
  t873 = extract<15:8>(v11260)
  t874 = extract<63:56>(v11406)
  t875 = extract<55:48>(v11406)
  t876 = extract<47:40>(v11406)
  t877 = extract<39:32>(v11406)
  t878 = extract<31:24>(v11406)
  t879 = extract<23:16>(v11406)
  t880 = extract<15:8>(v11406)
  t881 = extract<63:56>(v11435)
  t882 = extract<55:48>(v11435)
  t883 = extract<47:40>(v11435)
  t884 = extract<39:32>(v11435)
  t885 = extract<31:24>(v11435)
  t886 = extract<23:16>(v11435)
  t887 = extract<15:8>(v11435)
  t888 = extract<63:56>(v11474)
  t889 = extract<55:48>(v11474)
  t890 = extract<47:40>(v11474)
  t891 = extract<39:32>(v11474)
  t892 = extract<31:24>(v11474)
  t893 = extract<23:16>(v11474)
  t894 = extract<15:8>(v11474)
  t895 = extract<63:56>(v11489)
  t896 = extract<55:48>(v11489)
  t897 = extract<47:40>(v11489)
  t898 = extract<39:32>(v11489)
  t899 = extract<31:24>(v11489)
  t900 = extract<23:16>(v11489)
  t901 = extract<15:8>(v11489)
  t902 = extract<63:56>(v11782)
  t903 = extract<55:48>(v11782)
  t904 = extract<47:40>(v11782)
  t905 = extract<39:32>(v11782)
  t906 = extract<31:24>(v11782)
  t907 = extract<23:16>(v11782)
  t908 = extract<15:8>(v11782)
  t909 = extract<63:56>(v11800)
  t910 = extract<55:48>(v11800)
  t911 = extract<47:40>(v11800)
  t912 = extract<39:32>(v11800)
  t913 = extract<31:24>(v11800)
  t914 = extract<23:16>(v11800)
  t915 = extract<15:8>(v11800)
  t916 = extract<63:56>(v11804)
  t917 = extract<55:48>(v11804)
  t918 = extract<47:40>(v11804)
  t919 = extract<39:32>(v11804)
  t920 = extract<31:24>(v11804)
  t921 = extract<23:16>(v11804)
  t922 = extract<15:8>(v11804)
  t923 = extract<63:56>(v11950)
  t924 = extract<55:48>(v11950)
  t925 = extract<47:40>(v11950)
  t926 = extract<39:32>(v11950)
  t927 = extract<31:24>(v11950)
  t928 = extract<23:16>(v11950)
  t929 = extract<15:8>(v11950)
  t930 = extract<63:56>(v11979)
  t931 = extract<55:48>(v11979)
  t932 = extract<47:40>(v11979)
  t933 = extract<39:32>(v11979)
  t934 = extract<31:24>(v11979)
  t935 = extract<23:16>(v11979)
  t936 = extract<15:8>(v11979)
  t937 = extract<63:56>(v12018)
  t938 = extract<55:48>(v12018)
  t939 = extract<47:40>(v12018)
  t940 = extract<39:32>(v12018)
  t941 = extract<31:24>(v12018)
  t942 = extract<23:16>(v12018)
  t943 = extract<15:8>(v12018)
  t944 = extract<63:56>(v12033)
  t945 = extract<55:48>(v12033)
  t946 = extract<47:40>(v12033)
  t947 = extract<39:32>(v12033)
  t948 = extract<31:24>(v12033)
  t949 = extract<23:16>(v12033)
  t950 = extract<15:8>(v12033)
  t951 = extract<63:56>(v12326)
  t952 = extract<55:48>(v12326)
  t953 = extract<47:40>(v12326)
  t954 = extract<39:32>(v12326)
  t955 = extract<31:24>(v12326)
  t956 = extract<23:16>(v12326)
  t957 = extract<15:8>(v12326)
  t958 = extract<63:56>(v12344)
  t959 = extract<55:48>(v12344)
  t960 = extract<47:40>(v12344)
  t961 = extract<39:32>(v12344)
  t962 = extract<31:24>(v12344)
  t963 = extract<23:16>(v12344)
  t964 = extract<15:8>(v12344)
  t965 = extract<63:56>(v12348)
  t966 = extract<55:48>(v12348)
  t967 = extract<47:40>(v12348)
  t968 = extract<39:32>(v12348)
  t969 = extract<31:24>(v12348)
  t970 = extract<23:16>(v12348)
  t971 = extract<15:8>(v12348)
  t972 = extract<63:56>(v12494)
  t973 = extract<55:48>(v12494)
  t974 = extract<47:40>(v12494)
  t975 = extract<39:32>(v12494)
  t976 = extract<31:24>(v12494)
  t977 = extract<23:16>(v12494)
  t978 = extract<15:8>(v12494)
  t979 = extract<63:56>(v12523)
  t980 = extract<55:48>(v12523)
  t981 = extract<47:40>(v12523)
  t982 = extract<39:32>(v12523)
  t983 = extract<31:24>(v12523)
  t984 = extract<23:16>(v12523)
  t985 = extract<15:8>(v12523)
  t986 = extract<63:56>(v12562)
  t987 = extract<55:48>(v12562)
  t988 = extract<47:40>(v12562)
  t989 = extract<39:32>(v12562)
  t990 = extract<31:24>(v12562)
  t991 = extract<23:16>(v12562)
  t992 = extract<15:8>(v12562)
  t993 = extract<63:56>(v12577)
  t994 = extract<55:48>(v12577)
  t995 = extract<47:40>(v12577)
  t996 = extract<39:32>(v12577)
  t997 = extract<31:24>(v12577)
  t998 = extract<23:16>(v12577)
  t999 = extract<15:8>(v12577)
  t1000 = extract<63:56>(v12870)
  t1001 = extract<55:48>(v12870)
  t1002 = extract<47:40>(v12870)
  t1003 = extract<39:32>(v12870)
  t1004 = extract<31:24>(v12870)
  t1005 = extract<23:16>(v12870)
  t1006 = extract<15:8>(v12870)
  t1007 = extract<63:56>(v12888)
  t1008 = extract<55:48>(v12888)
  t1009 = extract<47:40>(v12888)
  t1010 = extract<39:32>(v12888)
  t1011 = extract<31:24>(v12888)
  t1012 = extract<23:16>(v12888)
  t1013 = extract<15:8>(v12888)
  t1014 = extract<63:56>(v12892)
  t1015 = extract<55:48>(v12892)
  t1016 = extract<47:40>(v12892)
  t1017 = extract<39:32>(v12892)
  t1018 = extract<31:24>(v12892)
  t1019 = extract<23:16>(v12892)
  t1020 = extract<15:8>(v12892)
  t1021 = extract<63:56>(v13038)
  t1022 = extract<55:48>(v13038)
  t1023 = extract<47:40>(v13038)
  t1024 = extract<39:32>(v13038)
  t1025 = extract<31:24>(v13038)
  t1026 = extract<23:16>(v13038)
  t1027 = extract<15:8>(v13038)
  t1028 = extract<63:56>(v13067)
  t1029 = extract<55:48>(v13067)
  t1030 = extract<47:40>(v13067)
  t1031 = extract<39:32>(v13067)
  t1032 = extract<31:24>(v13067)
  t1033 = extract<23:16>(v13067)
  t1034 = extract<15:8>(v13067)
  t1035 = extract<63:56>(v13106)
  t1036 = extract<55:48>(v13106)
  t1037 = extract<47:40>(v13106)
  t1038 = extract<39:32>(v13106)
  t1039 = extract<31:24>(v13106)
  t1040 = extract<23:16>(v13106)
  t1041 = extract<15:8>(v13106)
  t1042 = extract<63:56>(v13121)
  t1043 = extract<55:48>(v13121)
  t1044 = extract<47:40>(v13121)
  t1045 = extract<39:32>(v13121)
  t1046 = extract<31:24>(v13121)
  t1047 = extract<23:16>(v13121)
  t1048 = extract<15:8>(v13121)
  t1049 = extract<63:56>(v13414)
  t1050 = extract<55:48>(v13414)
  t1051 = extract<47:40>(v13414)
  t1052 = extract<39:32>(v13414)
  t1053 = extract<31:24>(v13414)
  t1054 = extract<23:16>(v13414)
  t1055 = extract<15:8>(v13414)
  t1056 = extract<63:56>(v13432)
  t1057 = extract<55:48>(v13432)
  t1058 = extract<47:40>(v13432)
  t1059 = extract<39:32>(v13432)
  t1060 = extract<31:24>(v13432)
  t1061 = extract<23:16>(v13432)
  t1062 = extract<15:8>(v13432)
  t1063 = extract<63:56>(v13436)
  t1064 = extract<55:48>(v13436)
  t1065 = extract<47:40>(v13436)
  t1066 = extract<39:32>(v13436)
  t1067 = extract<31:24>(v13436)
  t1068 = extract<23:16>(v13436)
  t1069 = extract<15:8>(v13436)
  t1070 = extract<63:56>(v13582)
  t1071 = extract<55:48>(v13582)
  t1072 = extract<47:40>(v13582)
  t1073 = extract<39:32>(v13582)
  t1074 = extract<31:24>(v13582)
  t1075 = extract<23:16>(v13582)
  t1076 = extract<15:8>(v13582)
  t1077 = extract<63:56>(v13611)
  t1078 = extract<55:48>(v13611)
  t1079 = extract<47:40>(v13611)
  t1080 = extract<39:32>(v13611)
  t1081 = extract<31:24>(v13611)
  t1082 = extract<23:16>(v13611)
  t1083 = extract<15:8>(v13611)
  t1084 = extract<63:56>(v13650)
  t1085 = extract<55:48>(v13650)
  t1086 = extract<47:40>(v13650)
  t1087 = extract<39:32>(v13650)
  t1088 = extract<31:24>(v13650)
  t1089 = extract<23:16>(v13650)
  t1090 = extract<15:8>(v13650)
  t1091 = extract<63:56>(v13665)
  t1092 = extract<55:48>(v13665)
  t1093 = extract<47:40>(v13665)
  t1094 = extract<39:32>(v13665)
  t1095 = extract<31:24>(v13665)
  t1096 = extract<23:16>(v13665)
  t1097 = extract<15:8>(v13665)
  t1098 = extract<63:56>(v13958)
  t1099 = extract<55:48>(v13958)
  t1100 = extract<47:40>(v13958)
  t1101 = extract<39:32>(v13958)
  t1102 = extract<31:24>(v13958)
  t1103 = extract<23:16>(v13958)
  t1104 = extract<15:8>(v13958)
  t1105 = extract<63:56>(v13976)
  t1106 = extract<55:48>(v13976)
  t1107 = extract<47:40>(v13976)
  t1108 = extract<39:32>(v13976)
  t1109 = extract<31:24>(v13976)
  t1110 = extract<23:16>(v13976)
  t1111 = extract<15:8>(v13976)
  t1112 = extract<63:56>(v13980)
  t1113 = extract<55:48>(v13980)
  t1114 = extract<47:40>(v13980)
  t1115 = extract<39:32>(v13980)
  t1116 = extract<31:24>(v13980)
  t1117 = extract<23:16>(v13980)
  t1118 = extract<15:8>(v13980)
  t1119 = extract<63:56>(v14026)
  t1120 = extract<55:48>(v14026)
  t1121 = extract<47:40>(v14026)
  t1122 = extract<39:32>(v14026)
  t1123 = extract<31:24>(v14026)
  t1124 = extract<23:16>(v14026)
  t1125 = extract<15:8>(v14026)
  t1126 = concat(v14095, v14096, v14097, v14098, v14099, v14100, v14101, v14102, v14084, v14085, v14086, v14087, v14088, v14089, v14090, v14091)
  t1127 = concat(v14062, v14063, v14064, v14065, v14066, v14067, v14068, v14069, v9477, v9478, v9479, v9480, v9481, v9482, v9483, v9484)
  t1128 = concat(v14051, v14052, v14053, v14054, v14055, v14056, v14057, v14058, v14040, v14041, v14042, v14043, v14044, v14045, v14046, v14047)
  t1129 = concat(v14029, v14030, v14031, v14032, v14033, v14034, v14035, v14036, v8787, v8788, v8789, v8790, v8791, v8792, v8793, v8794)
  t1130 = extract<63:56>(v14960)
  t1131 = extract<55:48>(v14960)
  t1132 = extract<47:40>(v14960)
  t1133 = extract<39:32>(v14960)
  t1134 = extract<31:24>(v14960)
  t1135 = extract<23:16>(v14960)
  t1136 = extract<15:8>(v14960)
  t1137 = extract<63:56>(v14998)
  t1138 = extract<55:48>(v14998)
  t1139 = extract<47:40>(v14998)
  t1140 = extract<39:32>(v14998)
  t1141 = extract<31:24>(v14998)
  t1142 = extract<23:16>(v14998)
  t1143 = extract<15:8>(v14998)
  t1144 = extract<63:56>(v15004)
  t1145 = extract<55:48>(v15004)
  t1146 = extract<47:40>(v15004)
  t1147 = extract<39:32>(v15004)
  t1148 = extract<31:24>(v15004)
  t1149 = extract<23:16>(v15004)
  t1150 = extract<15:8>(v15004)
  t1151 = extract<63:56>(v15010)
  t1152 = extract<55:48>(v15010)
  t1153 = extract<47:40>(v15010)
  t1154 = extract<39:32>(v15010)
  t1155 = extract<31:24>(v15010)
  t1156 = extract<23:16>(v15010)
  t1157 = extract<15:8>(v15010)
  t1158 = extract<63:56>(v15018)
  t1159 = extract<55:48>(v15018)
  t1160 = extract<47:40>(v15018)
  t1161 = extract<39:32>(v15018)
  t1162 = extract<31:24>(v15018)
  t1163 = extract<23:16>(v15018)
  t1164 = extract<15:8>(v15018)
  t1165 = extract<63:56>(v15048)
  t1166 = extract<55:48>(v15048)
  t1167 = extract<47:40>(v15048)
  t1168 = extract<39:32>(v15048)
  t1169 = extract<31:24>(v15048)
  t1170 = extract<23:16>(v15048)
  t1171 = extract<15:8>(v15048)
  t1172 = extract<63:56>(v15028)
  t1173 = extract<55:48>(v15028)
  t1174 = extract<47:40>(v15028)
  t1175 = extract<39:32>(v15028)
  t1176 = extract<31:24>(v15028)
  t1177 = extract<23:16>(v15028)
  t1178 = extract<15:8>(v15028)
  t1179 = extract<63:56>(v15032)
  t1180 = extract<55:48>(v15032)
  t1181 = extract<47:40>(v15032)
  t1182 = extract<39:32>(v15032)
  t1183 = extract<31:24>(v15032)
  t1184 = extract<23:16>(v15032)
  t1185 = extract<15:8>(v15032)
  t1186 = extract<63:56>(v15034)
  t1187 = extract<55:48>(v15034)
  t1188 = extract<47:40>(v15034)
  t1189 = extract<39:32>(v15034)
  t1190 = extract<31:24>(v15034)
  t1191 = extract<23:16>(v15034)
  t1192 = extract<15:8>(v15034)
  t1193 = extract<63:56>(v15040)
  t1194 = extract<55:48>(v15040)
  t1195 = extract<47:40>(v15040)
  t1196 = extract<39:32>(v15040)
  t1197 = extract<31:24>(v15040)
  t1198 = extract<23:16>(v15040)
  t1199 = extract<15:8>(v15040)
  t1200 = extract<63:56>(v15409)
  t1201 = extract<55:48>(v15409)
  t1202 = extract<47:40>(v15409)
  t1203 = extract<39:32>(v15409)
  t1204 = extract<31:24>(v15409)
  t1205 = extract<23:16>(v15409)
  t1206 = extract<15:8>(v15409)
  t1207 = extract<63:56>(v15050)
  t1208 = extract<55:48>(v15050)
  t1209 = extract<47:40>(v15050)
  t1210 = extract<39:32>(v15050)
  t1211 = extract<31:24>(v15050)
  t1212 = extract<23:16>(v15050)
  t1213 = extract<15:8>(v15050)
  t1214 = extract<63:56>(v16120)
  t1215 = extract<55:48>(v16120)
  t1216 = extract<47:40>(v16120)
  t1217 = extract<39:32>(v16120)
  t1218 = extract<31:24>(v16120)
  t1219 = extract<23:16>(v16120)
  t1220 = extract<15:8>(v16120)
  t1221 = extract<63:56>(v16133)
  t1222 = extract<55:48>(v16133)
  t1223 = extract<47:40>(v16133)
  t1224 = extract<39:32>(v16133)
  t1225 = extract<31:24>(v16133)
  t1226 = extract<23:16>(v16133)
  t1227 = extract<15:8>(v16133)
  t1228 = extract<63:56>(v16146)
  t1229 = extract<55:48>(v16146)
  t1230 = extract<47:40>(v16146)
  t1231 = extract<39:32>(v16146)
  t1232 = extract<31:24>(v16146)
  t1233 = extract<23:16>(v16146)
  t1234 = extract<15:8>(v16146)
  t1235 = extract<63:56>(v16159)
  t1236 = extract<55:48>(v16159)
  t1237 = extract<47:40>(v16159)
  t1238 = extract<39:32>(v16159)
  t1239 = extract<31:24>(v16159)
  t1240 = extract<23:16>(v16159)
  t1241 = extract<15:8>(v16159)
  t1242 = extract<63:56>(v16198)
  t1243 = extract<55:48>(v16198)
  t1244 = extract<47:40>(v16198)
  t1245 = extract<39:32>(v16198)
  t1246 = extract<31:24>(v16198)
  t1247 = extract<23:16>(v16198)
  t1248 = extract<15:8>(v16198)
  t1249 = extract<63:56>(v16211)
  t1250 = extract<55:48>(v16211)
  t1251 = extract<47:40>(v16211)
  t1252 = extract<39:32>(v16211)
  t1253 = extract<31:24>(v16211)
  t1254 = extract<23:16>(v16211)
  t1255 = extract<15:8>(v16211)
  t1256 = extract<63:56>(v15811)
  t1257 = extract<55:48>(v15811)
  t1258 = extract<47:40>(v15811)
  t1259 = extract<39:32>(v15811)
  t1260 = extract<31:24>(v15811)
  t1261 = extract<23:16>(v15811)
  t1262 = extract<15:8>(v15811)
  t1263 = (v18224 - v18231)
  t1264 = (extract<31:0>(v18248) & extract<31:0>(v18161))
  t1265 = extract<63:56>(v19322)
  t1266 = extract<55:48>(v19322)
  t1267 = extract<47:40>(v19322)
  t1268 = extract<39:32>(v19322)
  t1269 = extract<31:24>(v19322)
  t1270 = extract<23:16>(v19322)
  t1271 = extract<15:8>(v19322)
  t1272 = extract<63:56>(v19435)
  t1273 = extract<55:48>(v19435)
  t1274 = extract<47:40>(v19435)
  t1275 = extract<39:32>(v19435)
  t1276 = extract<31:24>(v19435)
  t1277 = extract<23:16>(v19435)
  t1278 = extract<15:8>(v19435)
  t1279 = extract<63:56>(v19621)
  t1280 = extract<55:48>(v19621)
  t1281 = extract<47:40>(v19621)
  t1282 = extract<39:32>(v19621)
  t1283 = extract<31:24>(v19621)
  t1284 = extract<23:16>(v19621)
  t1285 = extract<15:8>(v19621)
  t1286 = extract<63:56>(v19906)
  t1287 = extract<55:48>(v19906)
  t1288 = extract<47:40>(v19906)
  t1289 = extract<39:32>(v19906)
  t1290 = extract<31:24>(v19906)
  t1291 = extract<23:16>(v19906)
  t1292 = extract<15:8>(v19906)
  t1293 = extract<63:56>(v20148)
  t1294 = extract<55:48>(v20148)
  t1295 = extract<47:40>(v20148)
  t1296 = extract<39:32>(v20148)
  t1297 = extract<31:24>(v20148)
  t1298 = extract<23:16>(v20148)
  t1299 = extract<15:8>(v20148)
  t1300 = extract<63:56>(v20161)
  t1301 = extract<55:48>(v20161)
  t1302 = extract<47:40>(v20161)
  t1303 = extract<39:32>(v20161)
  t1304 = extract<31:24>(v20161)
  t1305 = extract<23:16>(v20161)
  t1306 = extract<15:8>(v20161)
  t1307 = extract<63:56>(v20174)
  t1308 = extract<55:48>(v20174)
  t1309 = extract<47:40>(v20174)
  t1310 = extract<39:32>(v20174)
  t1311 = extract<31:24>(v20174)
  t1312 = extract<23:16>(v20174)
  t1313 = extract<15:8>(v20174)
  t1314 = extract<63:56>(v19939)
  t1315 = extract<55:48>(v19939)
  t1316 = extract<47:40>(v19939)
  t1317 = extract<39:32>(v19939)
  t1318 = extract<31:24>(v19939)
  t1319 = extract<23:16>(v19939)
  t1320 = extract<15:8>(v19939)
  t1321 = extract<63:56>(v19795)
  t1322 = extract<55:48>(v19795)
  t1323 = extract<47:40>(v19795)
  t1324 = extract<39:32>(v19795)
  t1325 = extract<31:24>(v19795)
  t1326 = extract<23:16>(v19795)
  t1327 = extract<15:8>(v19795)
  t1328 = extract<63:56>(v20434)
  t1329 = extract<55:48>(v20434)
  t1330 = extract<47:40>(v20434)
  t1331 = extract<39:32>(v20434)
  t1332 = extract<31:24>(v20434)
  t1333 = extract<23:16>(v20434)
  t1334 = extract<15:8>(v20434)
  t1335 = extract<63:56>(v20467)
  t1336 = extract<55:48>(v20467)
  t1337 = extract<47:40>(v20467)
  t1338 = extract<39:32>(v20467)
  t1339 = extract<31:24>(v20467)
  t1340 = extract<23:16>(v20467)
  t1341 = extract<15:8>(v20467)
  t1342 = extract<63:56>(v20502)
  t1343 = extract<55:48>(v20502)
  t1344 = extract<47:40>(v20502)
  t1345 = extract<39:32>(v20502)
  t1346 = extract<31:24>(v20502)
  t1347 = extract<23:16>(v20502)
  t1348 = extract<15:8>(v20502)
  t1349 = extract<63:56>(v20537)
  t1350 = extract<55:48>(v20537)
  t1351 = extract<47:40>(v20537)
  t1352 = extract<39:32>(v20537)
  t1353 = extract<31:24>(v20537)
  t1354 = extract<23:16>(v20537)
  t1355 = extract<15:8>(v20537)
  t1356 = extract<63:56>(v20924)
  t1357 = extract<55:48>(v20924)
  t1358 = extract<47:40>(v20924)
  t1359 = extract<39:32>(v20924)
  t1360 = extract<31:24>(v20924)
  t1361 = extract<23:16>(v20924)
  t1362 = extract<15:8>(v20924)
  t1363 = extract<63:56>(v20930)
  t1364 = extract<55:48>(v20930)
  t1365 = extract<47:40>(v20930)
  t1366 = extract<39:32>(v20930)
  t1367 = extract<31:24>(v20930)
  t1368 = extract<23:16>(v20930)
  t1369 = extract<15:8>(v20930)
  t1370 = extract<63:56>(v20936)
  t1371 = extract<55:48>(v20936)
  t1372 = extract<47:40>(v20936)
  t1373 = extract<39:32>(v20936)
  t1374 = extract<31:24>(v20936)
  t1375 = extract<23:16>(v20936)
  t1376 = extract<15:8>(v20936)
  t1377 = extract<63:56>(v20944)
  t1378 = extract<55:48>(v20944)
  t1379 = extract<47:40>(v20944)
  t1380 = extract<39:32>(v20944)
  t1381 = extract<31:24>(v20944)
  t1382 = extract<23:16>(v20944)
  t1383 = extract<15:8>(v20944)
  t1384 = extract<63:56>(v20974)
  t1385 = extract<55:48>(v20974)
  t1386 = extract<47:40>(v20974)
  t1387 = extract<39:32>(v20974)
  t1388 = extract<31:24>(v20974)
  t1389 = extract<23:16>(v20974)
  t1390 = extract<15:8>(v20974)
  t1391 = extract<63:56>(v20954)
  t1392 = extract<55:48>(v20954)
  t1393 = extract<47:40>(v20954)
  t1394 = extract<39:32>(v20954)
  t1395 = extract<31:24>(v20954)
  t1396 = extract<23:16>(v20954)
  t1397 = extract<15:8>(v20954)
  t1398 = extract<63:56>(v20958)
  t1399 = extract<55:48>(v20958)
  t1400 = extract<47:40>(v20958)
  t1401 = extract<39:32>(v20958)
  t1402 = extract<31:24>(v20958)
  t1403 = extract<23:16>(v20958)
  t1404 = extract<15:8>(v20958)
  t1405 = extract<63:56>(v20960)
  t1406 = extract<55:48>(v20960)
  t1407 = extract<47:40>(v20960)
  t1408 = extract<39:32>(v20960)
  t1409 = extract<31:24>(v20960)
  t1410 = extract<23:16>(v20960)
  t1411 = extract<15:8>(v20960)
  t1412 = extract<63:56>(v20966)
  t1413 = extract<55:48>(v20966)
  t1414 = extract<47:40>(v20966)
  t1415 = extract<39:32>(v20966)
  t1416 = extract<31:24>(v20966)
  t1417 = extract<23:16>(v20966)
  t1418 = extract<15:8>(v20966)
  t1419 = extract<63:56>(v21346)
  t1420 = extract<55:48>(v21346)
  t1421 = extract<47:40>(v21346)
  t1422 = extract<39:32>(v21346)
  t1423 = extract<31:24>(v21346)
  t1424 = extract<23:16>(v21346)
  t1425 = extract<15:8>(v21346)
  t1426 = extract<63:56>(v20976)
  t1427 = extract<55:48>(v20976)
  t1428 = extract<47:40>(v20976)
  t1429 = extract<39:32>(v20976)
  t1430 = extract<31:24>(v20976)
  t1431 = extract<23:16>(v20976)
  t1432 = extract<15:8>(v20976)
  t1433 = extract<63:56>(v20980)
  t1434 = extract<55:48>(v20980)
  t1435 = extract<47:40>(v20980)
  t1436 = extract<39:32>(v20980)
  t1437 = extract<31:24>(v20980)
  t1438 = extract<23:16>(v20980)
  t1439 = extract<15:8>(v20980)
  t1440 = concat(v21037, v21038, v21039, v21040, v21041, v21042, v21043, v21044, v21018, v21019, v21020, v21021, v21022, v21023, v21024, v21025)
  t1441 = concat(v21067, v21068, v21069, v21070, v21071, v21072, v21073, v21074, v21048, v21049, v21050, v21051, v21052, v21053, v21054, v21055)
  t1442 = concat(v21108, v21109, v21110, v21111, v21112, v21113, v21114, v21115, v21097, v21098, v21099, v21100, v21101, v21102, v21103, v21104)
  t1443 = concat(v21214, v21215, v21216, v21217, v21218, v21219, v21220, v21221, v21176, v21177, v21178, v21179, v21180, v21181, v21182, v21183)
  t1444 = concat(v21404, v21405, v21406, v21407, v21408, v21409, v21410, v21411, v21393, v21394, v21395, v21396, v21397, v21398, v21399, v21400)
  t1445 = concat(v21426, v21427, v21428, v21429, v21430, v21431, v21432, v21433, v21415, v21416, v21417, v21418, v21419, v21420, v21421, v21422)
  t1446 = concat(v21467, v21468, v21469, v21470, v21471, v21472, v21473, v21474, v21448, v21449, v21450, v21451, v21452, v21453, v21454, v21455)
  t1447 = concat(v21527, v21528, v21529, v21530, v21531, v21532, v21533, v21534, v21508, v21509, v21510, v21511, v21512, v21513, v21514, v21515)
  t1448 = concat(v21557, v21558, v21559, v21560, v21561, v21562, v21563, v21564, v21538, v21539, v21540, v21541, v21542, v21543, v21544, v21545)
  t1449 = concat(v21568, v21569, v21570, v21571, v21572, v21573, v21574, v21575, v21549, v21550, v21551, v21552, v21553, v21554, v21555, v21556)
  t1450 = extract<63:56>(v22687)
  t1451 = extract<55:48>(v22687)
  t1452 = extract<47:40>(v22687)
  t1453 = extract<39:32>(v22687)
  t1454 = extract<31:24>(v22687)
  t1455 = extract<23:16>(v22687)
  t1456 = extract<15:8>(v22687)
  t1457 = extract<63:56>(v22691)
  t1458 = extract<55:48>(v22691)
  t1459 = extract<47:40>(v22691)
  t1460 = extract<39:32>(v22691)
  t1461 = extract<31:24>(v22691)
  t1462 = extract<23:16>(v22691)
  t1463 = extract<15:8>(v22691)
  t1464 = extract<63:56>(v22809)
  t1465 = extract<55:48>(v22809)
  t1466 = extract<47:40>(v22809)
  t1467 = extract<39:32>(v22809)
  t1468 = extract<31:24>(v22809)
  t1469 = extract<23:16>(v22809)
  t1470 = extract<15:8>(v22809)
  t1471 = extract<63:56>(v22848)
  t1472 = extract<55:48>(v22848)
  t1473 = extract<47:40>(v22848)
  t1474 = extract<39:32>(v22848)
  t1475 = extract<31:24>(v22848)
  t1476 = extract<23:16>(v22848)
  t1477 = extract<15:8>(v22848)
  t1478 = extract<63:56>(v22863)
  t1479 = extract<55:48>(v22863)
  t1480 = extract<47:40>(v22863)
  t1481 = extract<39:32>(v22863)
  t1482 = extract<31:24>(v22863)
  t1483 = extract<23:16>(v22863)
  t1484 = extract<15:8>(v22863)
  t1485 = extract<63:56>(v23156)
  t1486 = extract<55:48>(v23156)
  t1487 = extract<47:40>(v23156)
  t1488 = extract<39:32>(v23156)
  t1489 = extract<31:24>(v23156)
  t1490 = extract<23:16>(v23156)
  t1491 = extract<15:8>(v23156)
  t1492 = extract<63:56>(v23174)
  t1493 = extract<55:48>(v23174)
  t1494 = extract<47:40>(v23174)
  t1495 = extract<39:32>(v23174)
  t1496 = extract<31:24>(v23174)
  t1497 = extract<23:16>(v23174)
  t1498 = extract<15:8>(v23174)
  t1499 = extract<63:56>(v23178)
  t1500 = extract<55:48>(v23178)
  t1501 = extract<47:40>(v23178)
  t1502 = extract<39:32>(v23178)
  t1503 = extract<31:24>(v23178)
  t1504 = extract<23:16>(v23178)
  t1505 = extract<15:8>(v23178)
  t1506 = extract<63:56>(v23324)
  t1507 = extract<55:48>(v23324)
  t1508 = extract<47:40>(v23324)
  t1509 = extract<39:32>(v23324)
  t1510 = extract<31:24>(v23324)
  t1511 = extract<23:16>(v23324)
  t1512 = extract<15:8>(v23324)
  t1513 = extract<63:56>(v23353)
  t1514 = extract<55:48>(v23353)
  t1515 = extract<47:40>(v23353)
  t1516 = extract<39:32>(v23353)
  t1517 = extract<31:24>(v23353)
  t1518 = extract<23:16>(v23353)
  t1519 = extract<15:8>(v23353)
  t1520 = extract<63:56>(v23392)
  t1521 = extract<55:48>(v23392)
  t1522 = extract<47:40>(v23392)
  t1523 = extract<39:32>(v23392)
  t1524 = extract<31:24>(v23392)
  t1525 = extract<23:16>(v23392)
  t1526 = extract<15:8>(v23392)
  t1527 = extract<63:56>(v23407)
  t1528 = extract<55:48>(v23407)
  t1529 = extract<47:40>(v23407)
  t1530 = extract<39:32>(v23407)
  t1531 = extract<31:24>(v23407)
  t1532 = extract<23:16>(v23407)
  t1533 = extract<15:8>(v23407)
  t1534 = extract<63:56>(v23700)
  t1535 = extract<55:48>(v23700)
  t1536 = extract<47:40>(v23700)
  t1537 = extract<39:32>(v23700)
  t1538 = extract<31:24>(v23700)
  t1539 = extract<23:16>(v23700)
  t1540 = extract<15:8>(v23700)
  t1541 = extract<63:56>(v23718)
  t1542 = extract<55:48>(v23718)
  t1543 = extract<47:40>(v23718)
  t1544 = extract<39:32>(v23718)
  t1545 = extract<31:24>(v23718)
  t1546 = extract<23:16>(v23718)
  t1547 = extract<15:8>(v23718)
  t1548 = extract<63:56>(v23722)
  t1549 = extract<55:48>(v23722)
  t1550 = extract<47:40>(v23722)
  t1551 = extract<39:32>(v23722)
  t1552 = extract<31:24>(v23722)
  t1553 = extract<23:16>(v23722)
  t1554 = extract<15:8>(v23722)
  t1555 = extract<63:56>(v23868)
  t1556 = extract<55:48>(v23868)
  t1557 = extract<47:40>(v23868)
  t1558 = extract<39:32>(v23868)
  t1559 = extract<31:24>(v23868)
  t1560 = extract<23:16>(v23868)
  t1561 = extract<15:8>(v23868)
  t1562 = extract<63:56>(v23897)
  t1563 = extract<55:48>(v23897)
  t1564 = extract<47:40>(v23897)
  t1565 = extract<39:32>(v23897)
  t1566 = extract<31:24>(v23897)
  t1567 = extract<23:16>(v23897)
  t1568 = extract<15:8>(v23897)
  t1569 = extract<63:56>(v23936)
  t1570 = extract<55:48>(v23936)
  t1571 = extract<47:40>(v23936)
  t1572 = extract<39:32>(v23936)
  t1573 = extract<31:24>(v23936)
  t1574 = extract<23:16>(v23936)
  t1575 = extract<15:8>(v23936)
  t1576 = extract<63:56>(v23951)
  t1577 = extract<55:48>(v23951)
  t1578 = extract<47:40>(v23951)
  t1579 = extract<39:32>(v23951)
  t1580 = extract<31:24>(v23951)
  t1581 = extract<23:16>(v23951)
  t1582 = extract<15:8>(v23951)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400e5b4f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416bb04b: mov rbp, rsp
    rbp = v2783;

    // 0x1416bb055: mov rbx, qword ptr [r12 + 0x100]
    rbx = v2055;

    // 0x1416bb05d: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x1416bb069: mov rdx, rcx
    rdx = v2809;

    // 0x1416bb06c: mov r8, rcx
    r8 = v2809;

    // 0x1416bb06f: sub rdx, rbx
    rdx = t1;

    // 0x1416bb095: mov rdi, rcx
    rdi = v2854;

    // 0x1416bb0ca: or r13, rdi
    r13 = v2856;

    // 0x1416bb0fc: mov r9, r13
    r9 = v2929;

    // 0x1416bb0ff: imul r9, rdx
    r9 = v2815;

    // 0x1416bb108: mov rdi, r8
    rdi = v2813;

    // 0x1416bb10e: mov r10, r13
    r10 = v2929;

    // 0x1416bb111: imul r10, rdi
    r10 = v2997;

    // 0x1416bb115: add rdx, rsi
    rdx = t2;

    // 0x1416bb12c: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1416bb15e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1416bb169: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1416bb175: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1416bb181: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1416bb18d: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1416bb19c: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1416bb1ab: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1416bb1ba: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1416bb1c9: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1416bb1d8: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1416bb1e7: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x1416bb1f6: mov rdi, rbx
    rdi = v2805;

    // 0x1416bb20f: mov r8, rcx
    r8 = v2993;

    // 0x1416bb246: imul rdx, r13
    rdx = v3011;

    // 0x1416bb24a: imul rsi, r13
    rsi = v3019;

    // 0x1416bb289: mov rax, qword ptr [rbp - 8]
    rax = v2968;

    // 0x1416bb28d: lea r9, [rax + rdi]
    r9 = t3;

    // 0x1416bb2c2: or r10, r11
    r10 = v3525;

    // 0x1416bb2e9: or rax, rcx
    rax = v3583;

    // 0x1416bb2f6: mov r10, rax
    r10 = v3590;

    // 0x1416bb2f9: mov rdx, rax
    rdx = v3590;

    // 0x1416bb2fc: xor r10, rsi
    r10 = v3597;

    // 0x1416bb303: mov rcx, r10
    rcx = v3610;

    // 0x1416bb30a: mov rax, r10
    rax = v3610;

    // 0x1416bb325: mov r10, rdx
    r10 = v3601;

    // 0x1416bb328: xor r10, rsi
    r10 = v3650;

    // 0x1416bb32f: mov rcx, r10
    rcx = v3661;

    // 0x1416bb336: mov r11, r10
    r11 = v3661;

    // 0x1416bb365: mov r11, rdx
    r11 = v3601;

    // 0x1416bb368: xor r11, rsi
    r11 = v3717;

    // 0x1416bb36f: mov rcx, r11
    rcx = v3739;

    // 0x1416bb376: mov r14, r11
    r14 = v3739;

    // 0x1416bb39d: or rcx, r10
    rcx = v3710;

    // 0x1416bb3ae: mov r11, rdx
    r11 = v3601;

    // 0x1416bb3b1: xor r11, r10
    r11 = v3822;

    // 0x1416bb3b8: mov rcx, r11
    rcx = v3833;

    // 0x1416bb3bf: mov r14, r11
    r14 = v3833;

    // 0x1416bb3ea: mov r15, rax
    r15 = v3894;

    // 0x1416bb3ed: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3047;

    // 0x1416bb3f4: mov rcx, rbx
    rcx = v3903;

    // 0x1416bb3fe: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3029;

    // 0x1416bb412: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3082;

    // 0x1416bb416: imul rdx, rax
    rdx = v3937;

    // 0x1416bb427: mov r12, qword ptr [rbp - 0x38]
    r12 = v2807;

    // 0x1416bb431: imul rsi, qword ptr [rbp - 0x28]
    rsi = v3943;

    // 0x1416bb446: mov r9, qword ptr [rbp - 0x20]
    r9 = v2854;

    // 0x1416bb44a: imul rdi, r9
    rdi = v3984;

    // 0x1416bb4c9: imul r11, r9
    r11 = v4114;

    // 0x1416bb4dd: mov rax, qword ptr [rbp - 0xe0]
    rax = v3166;

    // 0x1416bb512: add r8, r14
    r8 = v4189;

    // 0x1416bb544: imul r11, r15
    r11 = v4264;

    // 0x1416bb54f: mov rsi, r8
    rsi = v4278;

    // 0x1416bb558: imul rsi, r13
    rsi = v4288;

    // 0x1416bb561: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3192;

    // 0x1416bb568: sub rsi, rdi
    rsi = t4;

    // 0x1416bb56b: mov rax, qword ptr [rbp - 8]
    rax = v2968;

    // 0x1416bb56f: add rax, rsi
    rax = t5;

    // 0x1416bb572: imul rax, r15
    rax = v4322;

    // 0x1416bb576: mov r14, r8
    r14 = v4278;

    // 0x1416bb579: sub r14, rax
    r14 = t6;

    // 0x1416bb57c: add rax, rdi
    rax = t7;

    // 0x1416bb57f: imul r14, r13
    r14 = v4336;

    // 0x1416bb5a5: imul r11, r15
    r11 = v4380;

    // 0x1416bb5a9: mov rdx, r8
    rdx = v4278;

    // 0x1416bb5b2: imul rdx, r13
    rdx = v4394;

    // 0x1416bb5ba: mov r11, r15
    r11 = v3901;

    // 0x1416bb5bd: imul r11, rsi
    r11 = v4312;

    // 0x1416bb5c1: mov r14, r8
    r14 = v4278;

    // 0x1416bb5c4: sub r14, r11
    r14 = t8;

    // 0x1416bb5c7: add r11, rdi
    r11 = t9;

    // 0x1416bb5ca: imul r14, r13
    r14 = v4424;

    // 0x1416bb5fc: add rcx, rsi
    rcx = t10;

    // 0x1416bb609: add rsi, rcx
    rsi = t11;

    // 0x1416bb610: imul rax, r15
    rax = v4470;

    // 0x1416bb614: mov rcx, r8
    rcx = v4278;

    // 0x1416bb621: imul rsi, r15
    rsi = v4497;

    // 0x1416bb625: add rdi, rsi
    rdi = t12;

    // 0x1416bb628: sub r8, rsi
    r8 = t13;

    // 0x1416bb62b: imul rcx, r13
    rcx = v4522;

    // 0x1416bb633: imul r8, r13
    r8 = v4561;

    // 0x1416bb641: mov r13, r12
    r13 = v3953;

    // 0x1416bb66e: mov rsi, rcx
    rsi = v4620;

    // 0x1416bb68b: mov r9, rcx
    r9 = v4641;

    // 0x1416bb6a8: mov rbx, rcx
    rbx = v4662;

    // 0x1416bb6c5: mov r12, rcx
    r12 = v4683;

    // 0x1416bb6e2: mov r15, rcx
    r15 = v4704;

    // 0x1416bb6eb: mov r13, rsi
    r13 = v4722;

    // 0x1416bb706: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3140;

    // 0x1416bb70d: mov r14, rbx
    r14 = v4772;

    // 0x1416bb710: xor r14, rsi
    r14 = t14;

    // 0x1416bb713: imul r14, rsi
    r14 = t15;

    // 0x1416bb717: mov rcx, r14
    rcx = v4783;

    // 0x1416bb71a: shr rcx, 0x3c
    rcx = t16;

    // 0x1416bb71e: mov rax, r14
    rax = v4783;

    // 0x1416bb721: shr rax, 0x20
    rax = t17;

    // 0x1416bb725: shr rax, cl
    rax = t18;

    // 0x1416bb72b: mov r9, r12
    r9 = v4812;

    // 0x1416bb731: mov rdx, r15
    rdx = v4822;

    // 0x1416bb734: xor rax, r14
    rax = t19;

    // 0x1416bb737: imul rax, rsi
    rax = t20;

    // 0x1416bb745: mov r10, rbx
    r10 = v4772;

    // 0x1416bb748: xor r10, rsi
    r10 = t21;

    // 0x1416bb74b: imul r10, rsi
    r10 = t22;

    // 0x1416bb74f: mov rcx, r10
    rcx = v4854;

    // 0x1416bb752: shr rcx, 0x3c
    rcx = t23;

    // 0x1416bb756: mov r14, r10
    r14 = v4854;

    // 0x1416bb759: shr r14, 0x20
    r14 = t24;

    // 0x1416bb75d: shr r14, cl
    r14 = t25;

    // 0x1416bb760: xor r14, r10
    r14 = t26;

    // 0x1416bb763: imul r14, rsi
    r14 = t27;

    // 0x1416bb767: xor r14, rax
    r14 = t28;

    // 0x1416bb774: mov r12, rbx
    r12 = v4772;

    // 0x1416bb777: xor r12, r15
    r12 = t29;

    // 0x1416bb77a: imul r12, r15
    r12 = t30;

    // 0x1416bb77e: mov rcx, r12
    rcx = v4912;

    // 0x1416bb781: shr rcx, 0x3c
    rcx = t31;

    // 0x1416bb785: mov r10, r12
    r10 = v4912;

    // 0x1416bb788: shr r10, 0x20
    r10 = t32;

    // 0x1416bb78c: shr r10, cl
    r10 = t33;

    // 0x1416bb799: add rsi, r14
    rsi = t34;

    // 0x1416bb79c: xor r10, r12
    r10 = t35;

    // 0x1416bb79f: imul r10, r15
    r10 = t36;

    // 0x1416bb7a3: xor r10, rax
    r10 = t37;

    // 0x1416bb7b0: mov r15, rbx
    r15 = v4772;

    // 0x1416bb7b3: xor r15, r14
    r15 = t38;

    // 0x1416bb7b6: imul r15, r14
    r15 = t39;

    // 0x1416bb7ba: mov rcx, r15
    rcx = v4980;

    // 0x1416bb7bd: shr rcx, 0x3c
    rcx = t40;

    // 0x1416bb7c1: mov r12, r15
    r12 = v4980;

    // 0x1416bb7c4: shr r12, 0x20
    r12 = t41;

    // 0x1416bb7c8: shr r12, cl
    r12 = t42;

    // 0x1416bb7d5: xor rcx, r10
    rcx = t43;

    // 0x1416bb7d8: xor r12, r15
    r12 = t44;

    // 0x1416bb7db: imul r12, r14
    r12 = t45;

    // 0x1416bb7df: xor r12, rax
    r12 = t46;

    // 0x1416bb7ec: xor r14, r12
    r14 = t47;

    // 0x1416bb7ef: mov r10, qword ptr [rbp - 0x18]
    r10 = v4025;

    // 0x1416bb809: mov r11, qword ptr [rbp - 8]
    r11 = v4732;

    // 0x1416bb815: mov r11, qword ptr [rbp - 0x10]
    r11 = v4751;

    // 0x1416bb83a: or r14, rcx
    r14 = t48;

    // 0x1416bb83d: sete r10b
    r10 = t49;

    // 0x1416bb84b: mov r15, rbx
    r15 = v4772;

    // 0x1416bb84e: xor r15, r14
    r15 = t50;

    // 0x1416bb851: imul r15, r14
    r15 = t51;

    // 0x1416bb855: mov rcx, r15
    rcx = v5168;

    // 0x1416bb858: shr rcx, 0x3c
    rcx = t52;

    // 0x1416bb85c: mov r12, r15
    r12 = v5168;

    // 0x1416bb85f: shr r12, 0x20
    r12 = t53;

    // 0x1416bb863: shr r12, cl
    r12 = t54;

    // 0x1416bb866: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4530;

    // 0x1416bb86a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4569;

    // 0x1416bb875: xor r12, r15
    r12 = t55;

    // 0x1416bb878: imul r12, r14
    r12 = t56;

    // 0x1416bb87c: xor r12, rax
    r12 = t57;

    // 0x1416bb88e: sete al
    rax = t58;

    // 0x1416bb891: and eax, r10d
    rax = t59;

    // 0x1416bb894: imul rax, rsi
    rax = t60;

    // 0x1416bb898: mov r13, qword ptr [rbp - 0x38]
    r13 = v2807;

    // 0x1416bb89f: mov r11, qword ptr [rbp - 0x28]
    r11 = v2886;

    // 0x1416bb8a6: mov rsi, rcx
    rsi = v5262;

    // 0x1416bb8b7: sub rbx, rax
    rbx = t61;

    // 0x1416bb8ba: add rbx, 0x4321
    rbx = t62;

    // 0x1416bb8cb: mov r8, qword ptr [rbp - 0x60]
    r8 = v3601;

    // 0x1416bb8cf: xor r8, rdx
    r8 = v5300;

    // 0x1416bb8d6: mov rcx, r8
    rcx = v5311;

    // 0x1416bb8dd: mov rdi, r8
    rdi = v5311;

    // 0x1416bb8e7: imul rbx, rsi
    rbx = v5292;

    // 0x1416bb8eb: add rbx, rax
    rbx = t63;

    // 0x1416bb8fd: mov rdx, rdi
    rdx = v5363;

    // 0x1416bb900: sub rdx, rbx
    rdx = t64;

    // 0x1416bb90d: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3179;

    // 0x1416bb914: mov rdi, r9
    rdi = v5393;

    // 0x1416bb917: xor rdi, rsi
    rdi = v5391;

    // 0x1416bb91e: mov rcx, rdi
    rcx = v5404;

    // 0x1416bb925: mov rax, rdi
    rax = v5404;

    // 0x1416bb939: add rcx, rdx
    rcx = t65;

    // 0x1416bb93c: mov r8, rcx
    r8 = v5435;

    // 0x1416bb93f: mov r10, qword ptr [rbp - 0x40]
    r10 = v3901;

    // 0x1416bb95b: mov rdi, r9
    rdi = v5393;

    // 0x1416bb95e: xor rdi, rsi
    rdi = v5476;

    // 0x1416bb965: mov rcx, rdi
    rcx = v5487;

    // 0x1416bb96c: mov rdx, rdi
    rdx = v5487;

    // 0x1416bb98a: mov rdi, r9
    rdi = v5393;

    // 0x1416bb98d: mov r11, r9
    r11 = v5393;

    // 0x1416bb990: xor rdi, rsi
    rdi = v5534;

    // 0x1416bb997: mov rcx, rdi
    rcx = v5547;

    // 0x1416bb99e: mov r9, rdi
    r9 = v5547;

    // 0x1416bb9b5: mov rdx, rcx
    rdx = v5578;

    // 0x1416bb9d3: mov r9, rcx
    r9 = v5618;

    // 0x1416bb9e6: imul r8, r10
    r8 = v5443;

    // 0x1416bb9ed: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2854;

    // 0x1416bb9f4: lea rsi, [rbx + r8]
    rsi = t66;

    // 0x1416bba06: sub r12, rsi
    r12 = t67;

    // 0x1416bba10: imul r12, rcx
    r12 = v5681;

    // 0x1416bba14: mov rcx, rdx
    rcx = v5585;

    // 0x1416bba2a: mov r14, r11
    r14 = v5538;

    // 0x1416bba2d: mov r10, r11
    r10 = v5538;

    // 0x1416bba30: xor r10, rdi
    r10 = v5724;

    // 0x1416bba37: mov rcx, r10
    rcx = v5737;

    // 0x1416bba3e: mov r11, r10
    r11 = v5737;

    // 0x1416bba6b: mov r9, rcx
    r9 = v5811;

    // 0x1416bba78: mov r10, r14
    r10 = v5726;

    // 0x1416bba7b: xor r10, rdi
    r10 = v5815;

    // 0x1416bba82: mov rcx, r10
    rcx = v5826;

    // 0x1416bba89: mov r11, r10
    r11 = v5826;

    // 0x1416bba99: mov rcx, r9
    rcx = v5857;

    // 0x1416bbaae: mov rax, r11
    rax = v5888;

    // 0x1416bbab1: sub rax, rbx
    rax = t68;

    // 0x1416bbab4: sub rax, r8
    rax = t69;

    // 0x1416bbab7: sub rax, r12
    rax = t70;

    // 0x1416bbac4: add r9, rax
    r9 = t71;

    // 0x1416bbad5: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3153;

    // 0x1416bbadc: mov r11, r8
    r11 = v5948;

    // 0x1416bbadf: xor r11, rax
    r11 = t72;

    // 0x1416bbae2: imul r11, rax
    r11 = t73;

    // 0x1416bbae6: mov rcx, r11
    rcx = v5959;

    // 0x1416bbae9: shr rcx, 0x3c
    rcx = t74;

    // 0x1416bbaed: mov r10, r11
    r10 = v5959;

    // 0x1416bbaf0: shr r10, 0x20
    r10 = t75;

    // 0x1416bbaf4: shr r10, cl
    r10 = t76;

    // 0x1416bbaf7: lea rdi, [r12 + r9]
    rdi = v5702;

    // 0x1416bbafb: add rdi, rsi
    rdi = t77;

    // 0x1416bbafe: xor r10, r11
    r10 = t78;

    // 0x1416bbb01: imul r10, rax
    r10 = t79;

    // 0x1416bbb0f: mov r11, r8
    r11 = v5948;

    // 0x1416bbb12: xor r11, rsi
    r11 = t80;

    // 0x1416bbb15: imul r11, rsi
    r11 = t81;

    // 0x1416bbb19: mov rcx, r11
    rcx = v6020;

    // 0x1416bbb1c: shr rcx, 0x3c
    rcx = t82;

    // 0x1416bbb20: mov rdx, r11
    rdx = v6020;

    // 0x1416bbb23: shr rdx, 0x20
    rdx = t83;

    // 0x1416bbb27: shr rdx, cl
    rdx = t84;

    // 0x1416bbb2a: xor rdx, r11
    rdx = t85;

    // 0x1416bbb2d: imul rdx, rsi
    rdx = t86;

    // 0x1416bbb31: xor r10, rdx
    r10 = t87;

    // 0x1416bbb3e: xor rsi, r10
    rsi = t88;

    // 0x1416bbb4b: mov r14, r8
    r14 = v5948;

    // 0x1416bbb4e: xor r14, r11
    r14 = t89;

    // 0x1416bbb51: imul r14, r11
    r14 = t90;

    // 0x1416bbb55: mov rcx, r14
    rcx = v6087;

    // 0x1416bbb58: shr rcx, 0x3c
    rcx = t91;

    // 0x1416bbb5c: mov r10, r14
    r10 = v6087;

    // 0x1416bbb5f: shr r10, 0x20
    r10 = t92;

    // 0x1416bbb63: shr r10, cl
    r10 = t93;

    // 0x1416bbb66: xor r10, r14
    r10 = t94;

    // 0x1416bbb69: imul r10, r11
    r10 = t95;

    // 0x1416bbb6d: xor r10, rdx
    r10 = t96;

    // 0x1416bbb7a: mov rax, r8
    rax = v5948;

    // 0x1416bbb7d: xor rax, r11
    rax = t97;

    // 0x1416bbb80: imul rax, r11
    rax = t98;

    // 0x1416bbb84: mov rcx, rax
    rcx = v6145;

    // 0x1416bbb87: shr rcx, 0x3c
    rcx = t99;

    // 0x1416bbb8b: mov r14, rax
    r14 = v6145;

    // 0x1416bbb8e: shr r14, 0x20
    r14 = t100;

    // 0x1416bbb92: shr r14, cl
    r14 = t101;

    // 0x1416bbb9f: xor rcx, r10
    rcx = t102;

    // 0x1416bbba2: or rcx, rsi
    rcx = t103;

    // 0x1416bbba5: xor r14, rax
    r14 = t104;

    // 0x1416bbba8: imul r14, r11
    r14 = t105;

    // 0x1416bbbac: xor r14, rdx
    r14 = t106;

    // 0x1416bbbb9: xor rax, r14
    rax = t107;

    // 0x1416bbbbc: mov r11, qword ptr [rbp - 0x18]
    r11 = v4025;

    // 0x1416bbbd0: sub r14, rdi
    r14 = t108;

    // 0x1416bbbdd: or rax, rcx
    rax = t109;

    // 0x1416bbbe0: sete sil
    rsi = t110;

    // 0x1416bbbee: xor r8, rax
    r8 = t111;

    // 0x1416bbbf1: imul r8, rax
    r8 = t112;

    // 0x1416bbbf5: mov rcx, r8
    rcx = v6269;

    // 0x1416bbbf8: shr rcx, 0x3c
    rcx = t113;

    // 0x1416bbbfc: mov r13, r8
    r13 = v6269;

    // 0x1416bbbff: shr r13, 0x20
    r13 = t114;

    // 0x1416bbc03: shr r13, cl
    r13 = t115;

    // 0x1416bbc09: xor r13, r8
    r13 = t116;

    // 0x1416bbc0c: imul r13, rax
    r13 = t117;

    // 0x1416bbc10: xor r13, rdx
    r13 = t118;

    // 0x1416bbc17: mov rax, r13
    rax = v6316;

    // 0x1416bbc1a: sub rax, rbx
    rax = t119;

    // 0x1416bbc1d: sub rax, qword ptr [rbp - 0x48]
    rax = t120;

    // 0x1416bbc21: sub rax, r12
    rax = t121;

    // 0x1416bbc24: sub rax, r9
    rax = v6352;

    // 0x1416bbc27: sub rax, r14
    rax = v6360;

    // 0x1416bbc34: add rcx, rax
    rcx = t122;

    // 0x1416bbc37: add rdi, qword ptr [rbp - 0xe8]
    rdi = t123;

    // 0x1416bbc3e: add rdi, r14
    rdi = v6386;

    // 0x1416bbc4b: add rax, rdi
    rax = t124;

    // 0x1416bbc52: mov r9, rsi
    r9 = v6298;

    // 0x1416bbc5c: add rax, rcx
    rax = v6404;

    // 0x1416bbc6e: or r11, qword ptr [rbp - 0x78]
    r11 = v2916;

    // 0x1416bbc72: mov r14, qword ptr [rbp - 0x90]
    r14 = v3192;

    // 0x1416bbc79: mov r8, qword ptr [rbp - 0x98]
    r8 = v3114;

    // 0x1416bbc80: sub r8, r14
    r8 = t125;

    // 0x1416bbc83: mov r13, r11
    r13 = v6459;

    // 0x1416bbc86: or r13, qword ptr [rbp - 0x40]
    r13 = v5447;

    // 0x1416bbc8a: mov rax, r13
    rax = v6480;

    // 0x1416bbc8d: imul rax, r8
    rax = v6470;

    // 0x1416bbca9: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3047;

    // 0x1416bbcb3: mov rdx, rdi
    rdx = v6506;

    // 0x1416bbcb6: sub rdx, r14
    rdx = t126;

    // 0x1416bbcb9: add rdx, rbx
    rdx = t127;

    // 0x1416bbcbc: sub rdx, rax
    rdx = t128;

    // 0x1416bbcbf: mov rsi, r8
    rsi = v6470;

    // 0x1416bbcc5: add rax, r14
    rax = t129;

    // 0x1416bbcc8: mov r8, qword ptr [rbp - 0x20]
    r8 = v5857;

    // 0x1416bbccc: or r8, qword ptr [rbp - 0x28]
    r8 = v5689;

    // 0x1416bbcd0: imul rdx, r8
    rdx = v6532;

    // 0x1416bbcd4: mov r12, r8
    r12 = v6560;

    // 0x1416bbcdb: add rax, rdx
    rax = t130;

    // 0x1416bbcde: sub rsi, rdx
    rsi = t131;

    // 0x1416bbce1: mov rdx, r9
    rdx = v6416;

    // 0x1416bbce4: or rdx, r15
    rdx = v6238;

    // 0x1416bbceb: mov r14, rdx
    r14 = v6602;

    // 0x1416bbcee: add rsi, rax
    rsi = v6584;

    // 0x1416bbcf8: mov rax, qword ptr [rbp - 0xf8]
    rax = v5793;

    // 0x1416bbd06: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3205;

    // 0x1416bbd0d: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3127;

    // 0x1416bbd14: sub r8, rdx
    r8 = t132;

    // 0x1416bbd17: mov sil, byte ptr [rbp - 0x80]
    rsi = t133;

    // 0x1416bbd30: mov rax, qword ptr [rbp - 0x128]
    rax = v2993;

    // 0x1416bbd3d: imul rdi, r12
    rdi = v6706;

    // 0x1416bbd48: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5047;

    // 0x1416bbd53: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5062;

    // 0x1416bbd62: mov rcx, qword ptr [rbp - 8]
    rcx = v5079;

    // 0x1416bbd6a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5096;

    // 0x1416bbd79: add r12, rdi
    r12 = v6718;

    // 0x1416bbd7c: mov rax, qword ptr [rbp - 0xd8]
    rax = v3153;

    // 0x1416bbd83: sub r9, rax
    r9 = t134;

    // 0x1416bbd8a: add r9, rax
    r9 = v6775;

    // 0x1416bbd9f: mov rbx, r14
    rbx = v6613;

    // 0x1416bbda6: add rcx, r10
    rcx = v6504;

    // 0x1416bbdb2: mov r14, qword ptr [rbp - 0x130]
    r14 = v3259;

    // 0x1416bbdc8: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3335;

    // 0x1416bbdd1: mov rax, qword ptr [rbp - 0x118]
    rax = v5111;

    // 0x1416bbde0: or rdx, rbx
    rdx = v6807;

    // 0x1416bbde7: mov rax, r8
    rax = v6647;

    // 0x1416bbdee: add rax, qword ptr [rbp - 0xa0]
    rax = v3205;

    // 0x1416bbdfc: mov rax, qword ptr [rbp - 0x88]
    rax = v3140;

    // 0x1416bbe03: sub rsi, rax
    rsi = t135;

    // 0x1416bbe0a: add rsi, rax
    rsi = v6919;

    // 0x1416bbe0d: mov rax, qword ptr [rbp - 0x138]
    rax = v3257;

    // 0x1416bbe28: mov r10, rax
    r10 = v6976;

    // 0x1416bbe2b: mov rax, qword ptr [rbp - 0xb8]
    rax = v3287;

    // 0x1416bbe38: mov rcx, rdi
    rcx = v6863;

    // 0x1416bbe53: mov rax, rdx
    rax = v7037;

    // 0x1416bbe5a: or rcx, rax
    rcx = v7047;

    // 0x1416bbe7c: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5126;

    // 0x1416bbe8b: mov rdx, qword ptr [rbp - 0x140]
    rdx = v2673;

    // 0x1416bbe92: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6429;

    // 0x1416bbe99: mov r10, qword ptr [rbp - 0x98]
    r10 = v6615;

    // 0x1416bbea4: mov r10, qword ptr [rbp - 0xa8]
    r10 = v6900;

    // 0x1416bbebe: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6820;

    // 0x1416bbec9: mov r12, rdx
    r12 = v7140;

    // 0x1416bbef7: or rcx, rax
    rcx = v7279;

    // 0x1416bbf04: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3179;

    // 0x1416bbf0f: sub rdx, rcx
    rdx = v7295;

    // 0x1416bbf12: mov r8, qword ptr [rbp - 0x78]
    r8 = v6560;

    // 0x1416bbf16: or r11, r8
    r11 = v7309;

    // 0x1416bbf19: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5447;

    // 0x1416bbf24: sub rax, rcx
    rax = v7297;

    // 0x1416bbf27: add rcx, r11
    rcx = v7327;

    // 0x1416bbf2a: sub rax, r11
    rax = v7331;

    // 0x1416bbf2d: mov r14, qword ptr [rbp - 0x50]
    r14 = v6613;

    // 0x1416bbf35: add rax, rcx
    rax = v7339;

    // 0x1416bbf40: mov r9, qword ptr [rbp - 0x68]
    r9 = v5262;

    // 0x1416bbf44: or r15, r9
    r15 = v7380;

    // 0x1416bbf47: mov r11, qword ptr [rbp - 0xf0]
    r11 = v6298;

    // 0x1416bbf4e: or r15, r11
    r15 = v7382;

    // 0x1416bbf54: mov rax, qword ptr [rbp - 0x148]
    rax = v2805;

    // 0x1416bbf5b: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3231;

    // 0x1416bbf62: sub rax, rcx
    rax = t136;

    // 0x1416bbf68: imul r15, rax
    r15 = v7409;

    // 0x1416bbf6c: add r15, rcx
    r15 = t137;

    // 0x1416bbf77: mov rax, qword ptr [rbp - 0x90]
    rax = v3192;

    // 0x1416bbf7e: sub r13, rax
    r13 = t138;

    // 0x1416bbf85: add r13, rax
    r13 = v7447;

    // 0x1416bbf90: mov rax, qword ptr [rbp - 0xa0]
    rax = v3205;

    // 0x1416bbf97: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6734;

    // 0x1416bbf9b: sub rcx, rax
    rcx = t139;

    // 0x1416bbfa2: add rcx, rax
    rcx = v7480;

    // 0x1416bbfad: mov rax, qword ptr [rbp - 0x158]
    rax = v3218;

    // 0x1416bbfb4: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3140;

    // 0x1416bbfbb: sub rax, rcx
    rax = t140;

    // 0x1416bbfc3: add rax, rcx
    rax = v7517;

    // 0x1416bbfce: mov r8, qword ptr [rbp - 0x70]
    r8 = v5363;

    // 0x1416bbfd2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5888;

    // 0x1416bbfe6: mov r10, qword ptr [rbp - 0x20]
    r10 = v5857;

    // 0x1416bbff1: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3101;

    // 0x1416bbff8: sub rdi, rax
    rdi = v7578;

    // 0x1416bc00e: add r8, rax
    r8 = v7614;

    // 0x1416bc022: add rax, rcx
    rax = v7632;

    // 0x1416bc05a: add rax, qword ptr [rbp - 0x18]
    rax = t141;

    // 0x1416bc062: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3166;

    // 0x1416bc079: add rcx, rax
    rcx = v7719;

    // 0x1416bc08e: mov rdi, r9
    rdi = v7380;

    // 0x1416bc091: imul rax, r9
    rax = v7746;

    // 0x1416bc09f: imul rdi, rcx
    rdi = v7754;

    // 0x1416bc0b1: imul rdx, rsi
    rdx = v7762;

    // 0x1416bc0c5: imul rsi, qword ptr [rbp - 0x28]
    rsi = v7778;

    // 0x1416bc0d4: sub rdi, rcx
    rdi = v7790;

    // 0x1416bc0d7: mov r9, rdi
    r9 = v7810;

    // 0x1416bc0f4: add rax, rcx
    rax = v7850;

    // 0x1416bc0f7: add rax, rdi
    rax = v7858;

    // 0x1416bc107: add rcx, rbx
    rcx = t142;

    // 0x1416bc111: pop rbp
    rbp = v2057;

    // 0x1403f2aeb: mov rsp, r12
    rsp = v7227;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7155;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7168;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6767;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6933;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6789;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7361;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7428;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7461;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7496;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7531;

    // 0x14038d2f8: pop rax
    rax = v7950;

    // 0x14038d313: pop rax
    rax = v8218;

    // 0x14038d3d5: pop rbx
    rbx = v7968;

    // 0x14038d3d6: pop rax
    rax = v8265;

    // 0x1400b059a: mov rax, qword ptr [r12 + 0xb8]
    rax = v8327;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v8643;

    // 0x14038efcd: mov rsp, r12
    rsp = v8610;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t143;
    zmm0 = t144;
    zmm0 = t145;
    zmm0 = t146;
    zmm0 = t147;
    zmm0 = t148;
    zmm0 = t149;
    zmm0 = t150;
    zmm0 = t151;
    zmm0 = t152;

    // 0x14038f004: mov r12, rsp
    r12 = v8683;

    // 0x1411bfa5c: mov rdx, qword ptr [r12 + 0x148]
    rdx = v8340;

    // 0x1411bfa69: add rsi, qword ptr [r12 + 0x28]
    rsi = t153;

    // 0x1401494c9: mov rbp, rsp
    rbp = v9779;

    // 0x1401494d0: mov rsi, qword ptr [r12]
    rsi = v7918;

    // 0x1401494d4: mov rcx, qword ptr [r12 + 0x28]
    rcx = v9685;

    // 0x1401494dd: mov rax, qword ptr [r12 + 0xa0]
    rax = v9739;

    // 0x1401494f5: mov rax, qword ptr [r12 + 0xe0]
    rax = v7948;

    // 0x140149509: mov rax, qword ptr [r12 + 0x148]
    rax = v8340;

    // 0x14014951f: sete al
    rax = t154;

    // 0x14014952f: mov rdi, rcx
    rdi = v9885;

    // 0x140149532: setne r15b
    r15 = t155;

    // 0x14014955c: mov rcx, rsi
    rcx = v9801;

    // 0x14014955f: cmovne rcx, rdx
    rcx = v9963;

    // 0x140149565: lea rcx, [rsi + 1]
    rcx = t156;

    // 0x140149569: cmovne rcx, rdx
    rcx = v9963;

    // 0x14014956f: lea rcx, [rsi + 2]
    rcx = t157;

    // 0x140149573: cmovne rcx, rdx
    rcx = v9963;

    // 0x140149579: lea rax, [rsi + 3]
    rax = t158;

    // 0x14014957d: cmovne rax, rdx
    rax = v9963;

    // 0x140149581: lea r9, [rsi + 4]
    r9 = t159;

    // 0x140149585: mov r8, r9
    r8 = v9993;

    // 0x140149588: cmovne r8, rdx
    r8 = v9963;

    // 0x14014958f: lea rax, [rsi + 5]
    rax = t160;

    // 0x140149593: cmovne rax, rdx
    rax = v9963;

    // 0x140149597: mov rcx, rdi
    rcx = v9905;

    // 0x14014959f: mov r14, rdi
    r14 = v9905;

    // 0x1401495a2: or r15b, byte ptr [rbp - 1]
    r15 = t155;

    // 0x1401495a6: and r15b, r11b
    r15 = t155;

    // 0x1401495ad: mov rax, rcx
    rax = v10033;

    // 0x1401495c0: cmovne rax, rcx
    rax = v10033;

    // 0x1401495ce: cmovne r9, rdx
    r9 = v9963;

    // 0x1401495d2: mov rdi, rsi
    rdi = v9801;

    // 0x1401495d5: cmovne rdi, rdx
    rdi = v9963;

    // 0x1401495d9: add rsi, 6
    rsi = t161;

    // 0x1401495e0: mov r8, qword ptr [rbp - 0x10]
    r8 = v9816;

    // 0x1401495f0: or rcx, rbx
    rcx = v9870;

    // 0x140149612: mov r15, qword ptr [rbp - 0x18]
    r15 = v9803;

    // 0x140149616: lea r9, [r15 + 8]
    r9 = t162;

    // 0x14014961a: cmovne r9, r15
    r9 = v10148;

    // 0x140149624: cmove r10, rax
    r10 = v10059;

    // 0x14014962c: cmove rcx, qword ptr [rbp - 0x28]
    rcx = v9842;

    // 0x140149631: mov r15, qword ptr [rbp - 0x20]
    r15 = v9857;

    // 0x140149635: cmovne r15, rbx
    r15 = v10170;

    // 0x140149639: mov rdi, qword ptr [rbp - 0x30]
    rdi = v9829;

    // 0x140149659: cmove rsi, r13
    rsi = v10195;

    // 0x14014965d: cmove r11, r13
    r11 = v10195;

    // 0x14014966a: cmove r8, r13
    r8 = v10195;

    // 0x1401496b2: cmove rdi, rbx
    rdi = v10178;

    // 0x1401496ba: pop rbp
    rbp = v7960;

    // 0x1401494c9: mov rbp, rsp
    rbp = v10323;

    // 0x1401494d0: mov rsi, qword ptr [r12]
    rsi = v7918;

    // 0x1401494d4: mov rcx, qword ptr [r12 + 0x28]
    rcx = v10150;

    // 0x1401494dd: mov rax, qword ptr [r12 + 0xa0]
    rax = v9739;

    // 0x1401494f5: mov rax, qword ptr [r12 + 0xe0]
    rax = v10168;

    // 0x140149501: mov r13, qword ptr [r12 + 0xe8]
    r13 = v10159;

    // 0x140149509: mov rax, qword ptr [r12 + 0x148]
    rax = v10172;

    // 0x14014951f: sete al
    rax = t163;

    // 0x14014952f: mov rdi, rcx
    rdi = v10429;

    // 0x140149532: setne r15b
    r15 = t164;

    // 0x14014955c: mov rcx, rsi
    rcx = v10345;

    // 0x14014955f: cmovne rcx, rdx
    rcx = v10507;

    // 0x140149565: lea rcx, [rsi + 1]
    rcx = t165;

    // 0x140149569: cmovne rcx, rdx
    rcx = v10507;

    // 0x14014956f: lea rcx, [rsi + 2]
    rcx = t166;

    // 0x140149573: cmovne rcx, rdx
    rcx = v10507;

    // 0x140149579: lea rax, [rsi + 3]
    rax = t167;

    // 0x14014957d: cmovne rax, rdx
    rax = v10507;

    // 0x140149581: lea r9, [rsi + 4]
    r9 = t168;

    // 0x140149585: mov r8, r9
    r8 = v10537;

    // 0x140149588: cmovne r8, rdx
    r8 = v10507;

    // 0x14014958f: lea rax, [rsi + 5]
    rax = t169;

    // 0x140149593: cmovne rax, rdx
    rax = v10507;

    // 0x140149597: mov rcx, rdi
    rcx = v10449;

    // 0x14014959f: mov r14, rdi
    r14 = v10449;

    // 0x1401495a2: or r15b, byte ptr [rbp - 1]
    r15 = t164;

    // 0x1401495a6: and r15b, r11b
    r15 = t164;

    // 0x1401495ad: mov rax, rcx
    rax = v10577;

    // 0x1401495c0: cmovne rax, rcx
    rax = v10577;

    // 0x1401495ce: cmovne r9, rdx
    r9 = v10507;

    // 0x1401495d2: mov rdi, rsi
    rdi = v10345;

    // 0x1401495d5: cmovne rdi, rdx
    rdi = v10507;

    // 0x1401495d9: add rsi, 6
    rsi = t170;

    // 0x1401495e0: mov r8, qword ptr [rbp - 0x10]
    r8 = v10360;

    // 0x1401495f0: or rcx, rbx
    rcx = v10414;

    // 0x140149612: mov r15, qword ptr [rbp - 0x18]
    r15 = v10347;

    // 0x140149616: lea r9, [r15 + 8]
    r9 = t171;

    // 0x14014961a: cmovne r9, r15
    r9 = v10692;

    // 0x140149624: cmove r10, rax
    r10 = v10603;

    // 0x14014962c: cmove rcx, qword ptr [rbp - 0x28]
    rcx = v10386;

    // 0x140149631: mov r15, qword ptr [rbp - 0x20]
    r15 = v10401;

    // 0x140149635: cmovne r15, rbx
    r15 = v10714;

    // 0x140149639: mov rdi, qword ptr [rbp - 0x30]
    rdi = v10373;

    // 0x140149659: cmove rsi, r13
    rsi = v10739;

    // 0x14014965d: cmove r11, r13
    r11 = v10739;

    // 0x14014966a: cmove r8, r13
    r8 = v10739;

    // 0x1401496b2: cmove rdi, rbx
    rdi = v10722;

    // 0x1401496ba: pop rbp
    rbp = v10318;

    // 0x1401494c9: mov rbp, rsp
    rbp = v10867;

    // 0x1401494d0: mov rsi, qword ptr [r12]
    rsi = v7918;

    // 0x1401494d4: mov rcx, qword ptr [r12 + 0x28]
    rcx = v10694;

    // 0x1401494dd: mov rax, qword ptr [r12 + 0xa0]
    rax = v9739;

    // 0x1401494f5: mov rax, qword ptr [r12 + 0xe0]
    rax = v10712;

    // 0x140149501: mov r13, qword ptr [r12 + 0xe8]
    r13 = v10703;

    // 0x140149509: mov rax, qword ptr [r12 + 0x148]
    rax = v10716;

    // 0x14014951f: sete al
    rax = t172;

    // 0x14014952f: mov rdi, rcx
    rdi = v10973;

    // 0x140149532: setne r15b
    r15 = t173;

    // 0x14014955c: mov rcx, rsi
    rcx = v10889;

    // 0x14014955f: cmovne rcx, rdx
    rcx = v11051;

    // 0x140149565: lea rcx, [rsi + 1]
    rcx = t174;

    // 0x140149569: cmovne rcx, rdx
    rcx = v11051;

    // 0x14014956f: lea rcx, [rsi + 2]
    rcx = t175;

    // 0x140149573: cmovne rcx, rdx
    rcx = v11051;

    // 0x140149579: lea rax, [rsi + 3]
    rax = t176;

    // 0x14014957d: cmovne rax, rdx
    rax = v11051;

    // 0x140149581: lea r9, [rsi + 4]
    r9 = t177;

    // 0x140149585: mov r8, r9
    r8 = v11081;

    // 0x140149588: cmovne r8, rdx
    r8 = v11051;

    // 0x14014958f: lea rax, [rsi + 5]
    rax = t178;

    // 0x140149593: cmovne rax, rdx
    rax = v11051;

    // 0x140149597: mov rcx, rdi
    rcx = v10993;

    // 0x14014959f: mov r14, rdi
    r14 = v10993;

    // 0x1401495a2: or r15b, byte ptr [rbp - 1]
    r15 = t173;

    // 0x1401495a6: and r15b, r11b
    r15 = t173;

    // 0x1401495ad: mov rax, rcx
    rax = v11121;

    // 0x1401495c0: cmovne rax, rcx
    rax = v11121;

    // 0x1401495ce: cmovne r9, rdx
    r9 = v11051;

    // 0x1401495d2: mov rdi, rsi
    rdi = v10889;

    // 0x1401495d5: cmovne rdi, rdx
    rdi = v11051;

    // 0x1401495d9: add rsi, 6
    rsi = t179;

    // 0x1401495e0: mov r8, qword ptr [rbp - 0x10]
    r8 = v10904;

    // 0x1401495f0: or rcx, rbx
    rcx = v10958;

    // 0x140149612: mov r15, qword ptr [rbp - 0x18]
    r15 = v10891;

    // 0x140149616: lea r9, [r15 + 8]
    r9 = t180;

    // 0x14014961a: cmovne r9, r15
    r9 = v11236;

    // 0x140149624: cmove r10, rax
    r10 = v11147;

    // 0x14014962c: cmove rcx, qword ptr [rbp - 0x28]
    rcx = v10930;

    // 0x140149631: mov r15, qword ptr [rbp - 0x20]
    r15 = v10945;

    // 0x140149635: cmovne r15, rbx
    r15 = v11258;

    // 0x140149639: mov rdi, qword ptr [rbp - 0x30]
    rdi = v10917;

    // 0x140149659: cmove rsi, r13
    rsi = v11283;

    // 0x14014965d: cmove r11, r13
    r11 = v11283;

    // 0x14014966a: cmove r8, r13
    r8 = v11283;

    // 0x1401496b2: cmove rdi, rbx
    rdi = v11266;

    // 0x1401496ba: pop rbp
    rbp = v10862;

    // 0x1401494c9: mov rbp, rsp
    rbp = v11411;

    // 0x1401494d0: mov rsi, qword ptr [r12]
    rsi = v7918;

    // 0x1401494d4: mov rcx, qword ptr [r12 + 0x28]
    rcx = v11238;

    // 0x1401494dd: mov rax, qword ptr [r12 + 0xa0]
    rax = v9739;

    // 0x1401494f5: mov rax, qword ptr [r12 + 0xe0]
    rax = v11256;

    // 0x140149501: mov r13, qword ptr [r12 + 0xe8]
    r13 = v11247;

    // 0x140149509: mov rax, qword ptr [r12 + 0x148]
    rax = v11260;

    // 0x14014951f: sete al
    rax = t181;

    // 0x14014952f: mov rdi, rcx
    rdi = v11517;

    // 0x140149532: setne r15b
    r15 = t182;

    // 0x14014955c: mov rcx, rsi
    rcx = v11433;

    // 0x14014955f: cmovne rcx, rdx
    rcx = v11595;

    // 0x140149565: lea rcx, [rsi + 1]
    rcx = t183;

    // 0x140149569: cmovne rcx, rdx
    rcx = v11595;

    // 0x14014956f: lea rcx, [rsi + 2]
    rcx = t184;

    // 0x140149573: cmovne rcx, rdx
    rcx = v11595;

    // 0x140149579: lea rax, [rsi + 3]
    rax = t185;

    // 0x14014957d: cmovne rax, rdx
    rax = v11595;

    // 0x140149581: lea r9, [rsi + 4]
    r9 = t186;

    // 0x140149585: mov r8, r9
    r8 = v11625;

    // 0x140149588: cmovne r8, rdx
    r8 = v11595;

    // 0x14014958f: lea rax, [rsi + 5]
    rax = t187;

    // 0x140149593: cmovne rax, rdx
    rax = v11595;

    // 0x140149597: mov rcx, rdi
    rcx = v11537;

    // 0x14014959f: mov r14, rdi
    r14 = v11537;

    // 0x1401495a2: or r15b, byte ptr [rbp - 1]
    r15 = t182;

    // 0x1401495a6: and r15b, r11b
    r15 = t182;

    // 0x1401495ad: mov rax, rcx
    rax = v11665;

    // 0x1401495c0: cmovne rax, rcx
    rax = v11665;

    // 0x1401495ce: cmovne r9, rdx
    r9 = v11595;

    // 0x1401495d2: mov rdi, rsi
    rdi = v11433;

    // 0x1401495d5: cmovne rdi, rdx
    rdi = v11595;

    // 0x1401495d9: add rsi, 6
    rsi = t188;

    // 0x1401495e0: mov r8, qword ptr [rbp - 0x10]
    r8 = v11448;

    // 0x1401495f0: or rcx, rbx
    rcx = v11502;

    // 0x140149612: mov r15, qword ptr [rbp - 0x18]
    r15 = v11435;

    // 0x140149616: lea r9, [r15 + 8]
    r9 = t189;

    // 0x14014961a: cmovne r9, r15
    r9 = v11780;

    // 0x140149624: cmove r10, rax
    r10 = v11691;

    // 0x14014962c: cmove rcx, qword ptr [rbp - 0x28]
    rcx = v11474;

    // 0x140149631: mov r15, qword ptr [rbp - 0x20]
    r15 = v11489;

    // 0x140149635: cmovne r15, rbx
    r15 = v11802;

    // 0x140149639: mov rdi, qword ptr [rbp - 0x30]
    rdi = v11461;

    // 0x140149659: cmove rsi, r13
    rsi = v11827;

    // 0x14014965d: cmove r11, r13
    r11 = v11827;

    // 0x14014966a: cmove r8, r13
    r8 = v11827;

    // 0x1401496b2: cmove rdi, rbx
    rdi = v11810;

    // 0x1401496ba: pop rbp
    rbp = v11406;

    // 0x1401494c9: mov rbp, rsp
    rbp = v11955;

    // 0x1401494d0: mov rsi, qword ptr [r12]
    rsi = v7918;

    // 0x1401494d4: mov rcx, qword ptr [r12 + 0x28]
    rcx = v11782;

    // 0x1401494dd: mov rax, qword ptr [r12 + 0xa0]
    rax = v9739;

    // 0x1401494f5: mov rax, qword ptr [r12 + 0xe0]
    rax = v11800;

    // 0x140149501: mov r13, qword ptr [r12 + 0xe8]
    r13 = v11791;

    // 0x140149509: mov rax, qword ptr [r12 + 0x148]
    rax = v11804;

    // 0x14014951f: sete al
    rax = t190;

    // 0x14014952f: mov rdi, rcx
    rdi = v12061;

    // 0x140149532: setne r15b
    r15 = t191;

    // 0x14014955c: mov rcx, rsi
    rcx = v11977;

    // 0x14014955f: cmovne rcx, rdx
    rcx = v12139;

    // 0x140149565: lea rcx, [rsi + 1]
    rcx = t192;

    // 0x140149569: cmovne rcx, rdx
    rcx = v12139;

    // 0x14014956f: lea rcx, [rsi + 2]
    rcx = t193;

    // 0x140149573: cmovne rcx, rdx
    rcx = v12139;

    // 0x140149579: lea rax, [rsi + 3]
    rax = t194;

    // 0x14014957d: cmovne rax, rdx
    rax = v12139;

    // 0x140149581: lea r9, [rsi + 4]
    r9 = t195;

    // 0x140149585: mov r8, r9
    r8 = v12169;

    // 0x140149588: cmovne r8, rdx
    r8 = v12139;

    // 0x14014958f: lea rax, [rsi + 5]
    rax = t196;

    // 0x140149593: cmovne rax, rdx
    rax = v12139;

    // 0x140149597: mov rcx, rdi
    rcx = v12081;

    // 0x14014959f: mov r14, rdi
    r14 = v12081;

    // 0x1401495a2: or r15b, byte ptr [rbp - 1]
    r15 = t191;

    // 0x1401495a6: and r15b, r11b
    r15 = t191;

    // 0x1401495ad: mov rax, rcx
    rax = v12209;

    // 0x1401495c0: cmovne rax, rcx
    rax = v12209;

    // 0x1401495ce: cmovne r9, rdx
    r9 = v12139;

    // 0x1401495d2: mov rdi, rsi
    rdi = v11977;

    // 0x1401495d5: cmovne rdi, rdx
    rdi = v12139;

    // 0x1401495d9: add rsi, 6
    rsi = t197;

    // 0x1401495e0: mov r8, qword ptr [rbp - 0x10]
    r8 = v11992;

    // 0x1401495f0: or rcx, rbx
    rcx = v12046;

    // 0x140149612: mov r15, qword ptr [rbp - 0x18]
    r15 = v11979;

    // 0x140149616: lea r9, [r15 + 8]
    r9 = t198;

    // 0x14014961a: cmovne r9, r15
    r9 = v12324;

    // 0x140149624: cmove r10, rax
    r10 = v12235;

    // 0x14014962c: cmove rcx, qword ptr [rbp - 0x28]
    rcx = v12018;

    // 0x140149631: mov r15, qword ptr [rbp - 0x20]
    r15 = v12033;

    // 0x140149635: cmovne r15, rbx
    r15 = v12346;

    // 0x140149639: mov rdi, qword ptr [rbp - 0x30]
    rdi = v12005;

    // 0x140149659: cmove rsi, r13
    rsi = v12371;

    // 0x14014965d: cmove r11, r13
    r11 = v12371;

    // 0x14014966a: cmove r8, r13
    r8 = v12371;

    // 0x1401496b2: cmove rdi, rbx
    rdi = v12354;

    // 0x1401496ba: pop rbp
    rbp = v11950;

    // 0x1401494c9: mov rbp, rsp
    rbp = v12499;

    // 0x1401494d0: mov rsi, qword ptr [r12]
    rsi = v7918;

    // 0x1401494d4: mov rcx, qword ptr [r12 + 0x28]
    rcx = v12326;

    // 0x1401494dd: mov rax, qword ptr [r12 + 0xa0]
    rax = v9739;

    // 0x1401494f5: mov rax, qword ptr [r12 + 0xe0]
    rax = v12344;

    // 0x140149501: mov r13, qword ptr [r12 + 0xe8]
    r13 = v12335;

    // 0x140149509: mov rax, qword ptr [r12 + 0x148]
    rax = v12348;

    // 0x14014951f: sete al
    rax = t199;

    // 0x14014952f: mov rdi, rcx
    rdi = v12605;

    // 0x140149532: setne r15b
    r15 = t200;

    // 0x14014955c: mov rcx, rsi
    rcx = v12521;

    // 0x14014955f: cmovne rcx, rdx
    rcx = v12683;

    // 0x140149565: lea rcx, [rsi + 1]
    rcx = t201;

    // 0x140149569: cmovne rcx, rdx
    rcx = v12683;

    // 0x14014956f: lea rcx, [rsi + 2]
    rcx = t202;

    // 0x140149573: cmovne rcx, rdx
    rcx = v12683;

    // 0x140149579: lea rax, [rsi + 3]
    rax = t203;

    // 0x14014957d: cmovne rax, rdx
    rax = v12683;

    // 0x140149581: lea r9, [rsi + 4]
    r9 = t204;

    // 0x140149585: mov r8, r9
    r8 = v12713;

    // 0x140149588: cmovne r8, rdx
    r8 = v12683;

    // 0x14014958f: lea rax, [rsi + 5]
    rax = t205;

    // 0x140149593: cmovne rax, rdx
    rax = v12683;

    // 0x140149597: mov rcx, rdi
    rcx = v12625;

    // 0x14014959f: mov r14, rdi
    r14 = v12625;

    // 0x1401495a2: or r15b, byte ptr [rbp - 1]
    r15 = t200;

    // 0x1401495a6: and r15b, r11b
    r15 = t200;

    // 0x1401495ad: mov rax, rcx
    rax = v12753;

    // 0x1401495c0: cmovne rax, rcx
    rax = v12753;

    // 0x1401495ce: cmovne r9, rdx
    r9 = v12683;

    // 0x1401495d2: mov rdi, rsi
    rdi = v12521;

    // 0x1401495d5: cmovne rdi, rdx
    rdi = v12683;

    // 0x1401495d9: add rsi, 6
    rsi = t206;

    // 0x1401495e0: mov r8, qword ptr [rbp - 0x10]
    r8 = v12536;

    // 0x1401495f0: or rcx, rbx
    rcx = v12590;

    // 0x140149612: mov r15, qword ptr [rbp - 0x18]
    r15 = v12523;

    // 0x140149616: lea r9, [r15 + 8]
    r9 = t207;

    // 0x14014961a: cmovne r9, r15
    r9 = v12868;

    // 0x140149624: cmove r10, rax
    r10 = v12779;

    // 0x14014962c: cmove rcx, qword ptr [rbp - 0x28]
    rcx = v12562;

    // 0x140149631: mov r15, qword ptr [rbp - 0x20]
    r15 = v12577;

    // 0x140149635: cmovne r15, rbx
    r15 = v12890;

    // 0x140149639: mov rdi, qword ptr [rbp - 0x30]
    rdi = v12549;

    // 0x140149659: cmove rsi, r13
    rsi = v12915;

    // 0x14014965d: cmove r11, r13
    r11 = v12915;

    // 0x14014966a: cmove r8, r13
    r8 = v12915;

    // 0x1401496b2: cmove rdi, rbx
    rdi = v12898;

    // 0x1401496ba: pop rbp
    rbp = v12494;

    // 0x1401494c9: mov rbp, rsp
    rbp = v13043;

    // 0x1401494d0: mov rsi, qword ptr [r12]
    rsi = v7918;

    // 0x1401494d4: mov rcx, qword ptr [r12 + 0x28]
    rcx = v12870;

    // 0x1401494dd: mov rax, qword ptr [r12 + 0xa0]
    rax = v9739;

    // 0x1401494f5: mov rax, qword ptr [r12 + 0xe0]
    rax = v12888;

    // 0x140149501: mov r13, qword ptr [r12 + 0xe8]
    r13 = v12879;

    // 0x140149509: mov rax, qword ptr [r12 + 0x148]
    rax = v12892;

    // 0x14014951f: sete al
    rax = t208;

    // 0x14014952f: mov rdi, rcx
    rdi = v13149;

    // 0x140149532: setne r15b
    r15 = t209;

    // 0x14014955c: mov rcx, rsi
    rcx = v13065;

    // 0x14014955f: cmovne rcx, rdx
    rcx = v13227;

    // 0x140149565: lea rcx, [rsi + 1]
    rcx = t210;

    // 0x140149569: cmovne rcx, rdx
    rcx = v13227;

    // 0x14014956f: lea rcx, [rsi + 2]
    rcx = t211;

    // 0x140149573: cmovne rcx, rdx
    rcx = v13227;

    // 0x140149579: lea rax, [rsi + 3]
    rax = t212;

    // 0x14014957d: cmovne rax, rdx
    rax = v13227;

    // 0x140149581: lea r9, [rsi + 4]
    r9 = t213;

    // 0x140149585: mov r8, r9
    r8 = v13257;

    // 0x140149588: cmovne r8, rdx
    r8 = v13227;

    // 0x14014958f: lea rax, [rsi + 5]
    rax = t214;

    // 0x140149593: cmovne rax, rdx
    rax = v13227;

    // 0x140149597: mov rcx, rdi
    rcx = v13169;

    // 0x14014959f: mov r14, rdi
    r14 = v13169;

    // 0x1401495a2: or r15b, byte ptr [rbp - 1]
    r15 = t209;

    // 0x1401495a6: and r15b, r11b
    r15 = t209;

    // 0x1401495ad: mov rax, rcx
    rax = v13297;

    // 0x1401495c0: cmovne rax, rcx
    rax = v13297;

    // 0x1401495ce: cmovne r9, rdx
    r9 = v13227;

    // 0x1401495d2: mov rdi, rsi
    rdi = v13065;

    // 0x1401495d5: cmovne rdi, rdx
    rdi = v13227;

    // 0x1401495d9: add rsi, 6
    rsi = t215;

    // 0x1401495e0: mov r8, qword ptr [rbp - 0x10]
    r8 = v13080;

    // 0x1401495f0: or rcx, rbx
    rcx = v13134;

    // 0x140149612: mov r15, qword ptr [rbp - 0x18]
    r15 = v13067;

    // 0x140149616: lea r9, [r15 + 8]
    r9 = t216;

    // 0x14014961a: cmovne r9, r15
    r9 = v13412;

    // 0x140149624: cmove r10, rax
    r10 = v13323;

    // 0x14014962c: cmove rcx, qword ptr [rbp - 0x28]
    rcx = v13106;

    // 0x140149631: mov r15, qword ptr [rbp - 0x20]
    r15 = v13121;

    // 0x140149635: cmovne r15, rbx
    r15 = v13434;

    // 0x140149639: mov rdi, qword ptr [rbp - 0x30]
    rdi = v13093;

    // 0x140149659: cmove rsi, r13
    rsi = v13459;

    // 0x14014965d: cmove r11, r13
    r11 = v13459;

    // 0x14014966a: cmove r8, r13
    r8 = v13459;

    // 0x1401496b2: cmove rdi, rbx
    rdi = v13442;

    // 0x1401496ba: pop rbp
    rbp = v13038;

    // 0x1401494c9: mov rbp, rsp
    rbp = v13587;

    // 0x1401494d0: mov rsi, qword ptr [r12]
    rsi = v7918;

    // 0x1401494d4: mov rcx, qword ptr [r12 + 0x28]
    rcx = v13414;

    // 0x1401494dd: mov rax, qword ptr [r12 + 0xa0]
    rax = v9739;

    // 0x1401494f5: mov rax, qword ptr [r12 + 0xe0]
    rax = v13432;

    // 0x140149501: mov r13, qword ptr [r12 + 0xe8]
    r13 = v13423;

    // 0x140149509: mov rax, qword ptr [r12 + 0x148]
    rax = v13436;

    // 0x14014951f: sete al
    rax = t217;

    // 0x14014952f: mov rdi, rcx
    rdi = v13693;

    // 0x140149532: setne r15b
    r15 = t218;

    // 0x14014955c: mov rcx, rsi
    rcx = v13609;

    // 0x14014955f: cmovne rcx, rdx
    rcx = v13771;

    // 0x140149565: lea rcx, [rsi + 1]
    rcx = t219;

    // 0x140149569: cmovne rcx, rdx
    rcx = v13771;

    // 0x14014956f: lea rcx, [rsi + 2]
    rcx = t220;

    // 0x140149573: cmovne rcx, rdx
    rcx = v13771;

    // 0x140149579: lea rax, [rsi + 3]
    rax = t221;

    // 0x14014957d: cmovne rax, rdx
    rax = v13771;

    // 0x140149581: lea r9, [rsi + 4]
    r9 = t222;

    // 0x140149585: mov r8, r9
    r8 = v13801;

    // 0x140149588: cmovne r8, rdx
    r8 = v13771;

    // 0x14014958f: lea rax, [rsi + 5]
    rax = t223;

    // 0x140149593: cmovne rax, rdx
    rax = v13771;

    // 0x140149597: mov rcx, rdi
    rcx = v13713;

    // 0x14014959f: mov r14, rdi
    r14 = v13713;

    // 0x1401495a2: or r15b, byte ptr [rbp - 1]
    r15 = t218;

    // 0x1401495a6: and r15b, r11b
    r15 = t218;

    // 0x1401495ad: mov rax, rcx
    rax = v13841;

    // 0x1401495c0: cmovne rax, rcx
    rax = v13852;

    // 0x1401495ce: cmovne r9, rdx
    r9 = v13801;

    // 0x1401495d2: mov rdi, rsi
    rdi = v13609;

    // 0x1401495d5: cmovne rdi, rdx
    rdi = v13882;

    // 0x1401495d9: add rsi, 6
    rsi = t224;

    // 0x1401495e0: mov r8, qword ptr [rbp - 0x10]
    r8 = v13624;

    // 0x1401495f0: or rcx, rbx
    rcx = v13678;

    // 0x140149612: mov r15, qword ptr [rbp - 0x18]
    r15 = v13611;

    // 0x140149616: lea r9, [r15 + 8]
    r9 = t225;

    // 0x14014961a: cmovne r9, r15
    r9 = v13956;

    // 0x140149624: cmove r10, rax
    r10 = v13867;

    // 0x14014962c: cmove rcx, qword ptr [rbp - 0x28]
    rcx = v13650;

    // 0x140149631: mov r15, qword ptr [rbp - 0x20]
    r15 = v13665;

    // 0x140149635: cmovne r15, rbx
    r15 = v13978;

    // 0x140149639: mov rdi, qword ptr [rbp - 0x30]
    rdi = v13637;

    // 0x140149659: cmove rsi, r13
    rsi = v13886;

    // 0x14014965d: cmove r11, r13
    r11 = v13903;

    // 0x14014966a: cmove r8, r13
    r8 = v13905;

    // 0x14014966e: mov rdx, qword ptr [r8]
    rdx = v9681;

    // 0x1401496b2: cmove rdi, rbx
    rdi = v13988;

    // 0x1401496ba: pop rbp
    rbp = v13582;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v13984;

    // 0x14038d534: mov rsp, r12
    rsp = v9658;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t226;
    zmm0 = t151;
    zmm0 = t227;
    zmm0 = t149;
    zmm0 = t148;
    zmm0 = t228;
    zmm0 = t146;
    zmm0 = t145;
    zmm0 = t229;
    zmm0 = t143;

    // 0x14038d56b: mov r12, rsp
    r12 = v14932;

    // 0x1401a029d: mov rax, qword ptr [r12 + 0x190]
    rax = v14026;

    // 0x1403d761f: mov rsp, r12
    rsp = v14941;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v7918;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v13958;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v7930;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v7938;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v13976;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v7952;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v7954;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v7960;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v14960;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v7970;

    // 0x14038d0ae: pop rax
    rax = v15030;

    // 0x14038d0c9: pop rax
    rax = v15287;

    // 0x14038d18b: pop rbx
    rbx = v15048;

    // 0x14038d18c: pop rax
    rax = v15334;

    // 0x14017950a: mov rax, qword ptr [r12]
    rax = v15683;

    // 0x1416bb04b: mov rbp, rsp
    rbp = v15789;

    // 0x1416bb055: mov rbx, qword ptr [r12 + 0x100]
    rbx = v15034;

    // 0x1416bb05d: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v15750;

    // 0x1416bb069: mov rdx, rcx
    rdx = v15815;

    // 0x1416bb06c: mov r8, rcx
    r8 = v15815;

    // 0x1416bb06f: sub rdx, rbx
    rdx = t230;

    // 0x1416bb095: mov rdi, rcx
    rdi = v15860;

    // 0x1416bb0ca: or r13, rdi
    r13 = v15862;

    // 0x1416bb0fc: mov r9, r13
    r9 = v15935;

    // 0x1416bb103: mov rcx, qword ptr [r12 + 0x48]
    rcx = v15008;

    // 0x1416bb108: mov rdi, r8
    rdi = v15819;

    // 0x1416bb10e: mov r10, r13
    r10 = v15935;

    // 0x1416bb115: add rdx, rsi
    rdx = t231;

    // 0x1416bb12c: mov rax, qword ptr [r12 + 0xa8]
    rax = v15321;

    // 0x1416bb15e: mov rax, qword ptr [r12]
    rax = v15716;

    // 0x1416bb169: mov rax, qword ptr [r12 + 8]
    rax = v14998;

    // 0x1416bb175: mov rax, qword ptr [r12 + 0x30]
    rax = v15004;

    // 0x1416bb181: mov rax, qword ptr [r12 + 0x50]
    rax = v15010;

    // 0x1416bb18d: mov rax, qword ptr [r12 + 0x88]
    rax = v15018;

    // 0x1416bb19c: mov rax, qword ptr [r12 + 0xc0]
    rax = v15396;

    // 0x1416bb1ab: mov rax, qword ptr [r12 + 0xf0]
    rax = v15412;

    // 0x1416bb1ba: mov rax, qword ptr [r12 + 0x150]
    rax = v15409;

    // 0x1416bb1c9: mov rax, qword ptr [r12 + 0x158]
    rax = v15050;

    // 0x1416bb1d8: mov rax, qword ptr [r12 + 0x170]
    rax = v15054;

    // 0x1416bb1e7: mov rax, qword ptr [r12 + 0x198]
    rax = v15735;

    // 0x1416bb1f6: mov rdi, rbx
    rdi = v15811;

    // 0x1416bb20f: mov r8, rcx
    r8 = v15999;

    // 0x1416bb289: mov rax, qword ptr [rbp - 8]
    rax = v15974;

    // 0x1416bb28d: lea r9, [rax + rdi]
    r9 = t232;

    // 0x1416bb2e9: or rax, rcx
    rax = v16580;

    // 0x1416bb2f6: mov r10, rax
    r10 = v16596;

    // 0x1416bb2f9: mov rdx, rax
    rdx = v16596;

    // 0x1416bb303: mov rcx, r10
    rcx = v16616;

    // 0x1416bb30a: mov rax, r10
    rax = v16616;

    // 0x1416bb325: mov r10, rdx
    r10 = v16607;

    // 0x1416bb32f: mov rcx, r10
    rcx = v16667;

    // 0x1416bb336: mov r11, r10
    r11 = v16667;

    // 0x1416bb365: mov r11, rdx
    r11 = v16607;

    // 0x1416bb36f: mov rcx, r11
    rcx = v16745;

    // 0x1416bb376: mov r14, r11
    r14 = v16745;

    // 0x1416bb3ae: mov r11, rdx
    r11 = v16607;

    // 0x1416bb3b8: mov rcx, r11
    rcx = v16839;

    // 0x1416bb3bf: mov r14, r11
    r14 = v16839;

    // 0x1416bb3ea: mov r15, rax
    r15 = v16900;

    // 0x1416bb3ed: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v16053;

    // 0x1416bb3f4: mov rcx, rbx
    rcx = v16909;

    // 0x1416bb3fe: mov rdx, qword ptr [rbp - 0x10]
    rdx = v16035;

    // 0x1416bb412: mov rdx, qword ptr [rbp - 0x18]
    rdx = v16088;

    // 0x1416bb41a: add rsi, rdx
    rsi = v16935;

    // 0x1416bb427: mov r12, qword ptr [rbp - 0x38]
    r12 = v15813;

    // 0x1416bb431: imul rsi, qword ptr [rbp - 0x28]
    rsi = v16949;

    // 0x1416bb446: mov r9, qword ptr [rbp - 0x20]
    r9 = v15860;

    // 0x1416bb452: add rdx, rdi
    rdx = v17004;

    // 0x1416bb48f: sub r8, rdi
    r8 = v17066;

    // 0x1416bb4dd: mov rax, qword ptr [rbp - 0xe0]
    rax = v16172;

    // 0x1416bb4e4: sub r8, r11
    r8 = v17141;

    // 0x1416bb4fa: add rdi, r11
    rdi = v17177;

    // 0x1416bb512: add r8, r14
    r8 = v17195;

    // 0x1416bb54f: mov rsi, r8
    rsi = v17284;

    // 0x1416bb552: sub rsi, r11
    rsi = v17292;

    // 0x1416bb555: add r11, rdi
    r11 = v17250;

    // 0x1416bb561: mov rsi, qword ptr [rbp - 0x90]
    rsi = v16198;

    // 0x1416bb568: sub rsi, rdi
    rsi = t233;

    // 0x1416bb56b: mov rax, qword ptr [rbp - 8]
    rax = v15974;

    // 0x1416bb56f: add rax, rsi
    rax = t234;

    // 0x1416bb576: mov r14, r8
    r14 = v17284;

    // 0x1416bb579: sub r14, rax
    r14 = v17340;

    // 0x1416bb57c: add rax, rdi
    rax = v17250;

    // 0x1416bb5a9: mov rdx, r8
    rdx = v17284;

    // 0x1416bb5ac: sub rdx, r11
    rdx = v17398;

    // 0x1416bb5af: add r11, rdi
    r11 = v17250;

    // 0x1416bb5ba: mov r11, r15
    r11 = v16907;

    // 0x1416bb5c1: mov r14, r8
    r14 = v17284;

    // 0x1416bb5c4: sub r14, r11
    r14 = v17428;

    // 0x1416bb5c7: add r11, rdi
    r11 = v17250;

    // 0x1416bb5fc: add rcx, rsi
    rcx = t235;

    // 0x1416bb609: add rsi, rcx
    rsi = t236;

    // 0x1416bb614: mov rcx, r8
    rcx = v17284;

    // 0x1416bb617: sub rcx, rax
    rcx = v17526;

    // 0x1416bb61a: add rax, rdi
    rax = v17250;

    // 0x1416bb625: add rdi, rsi
    rdi = v17250;

    // 0x1416bb628: sub r8, rsi
    r8 = v17284;

    // 0x1416bb641: mov r13, r12
    r13 = v16959;

    // 0x1416bb66e: mov rsi, rcx
    rsi = v17626;

    // 0x1416bb68b: mov r9, rcx
    r9 = v17647;

    // 0x1416bb6a8: mov rbx, rcx
    rbx = v17668;

    // 0x1416bb6c5: mov r12, rcx
    r12 = v17689;

    // 0x1416bb6e2: mov r15, rcx
    r15 = v17710;

    // 0x1416bb6eb: mov r13, rsi
    r13 = v17728;

    // 0x1416bb706: mov rbx, qword ptr [rbp - 0x88]
    rbx = v16146;

    // 0x1416bb70d: mov r14, rbx
    r14 = v17778;

    // 0x1416bb710: xor r14, rsi
    r14 = t237;

    // 0x1416bb713: imul r14, rsi
    r14 = t238;

    // 0x1416bb717: mov rcx, r14
    rcx = v17789;

    // 0x1416bb71a: shr rcx, 0x3c
    rcx = t239;

    // 0x1416bb71e: mov rax, r14
    rax = v17789;

    // 0x1416bb721: shr rax, 0x20
    rax = t240;

    // 0x1416bb725: shr rax, cl
    rax = t241;

    // 0x1416bb72b: mov r9, r12
    r9 = v17818;

    // 0x1416bb731: mov rdx, r15
    rdx = v17828;

    // 0x1416bb734: xor rax, r14
    rax = t242;

    // 0x1416bb737: imul rax, rsi
    rax = t243;

    // 0x1416bb745: mov r10, rbx
    r10 = v17778;

    // 0x1416bb748: xor r10, rsi
    r10 = t244;

    // 0x1416bb74b: imul r10, rsi
    r10 = t245;

    // 0x1416bb74f: mov rcx, r10
    rcx = v17860;

    // 0x1416bb752: shr rcx, 0x3c
    rcx = t246;

    // 0x1416bb756: mov r14, r10
    r14 = v17860;

    // 0x1416bb759: shr r14, 0x20
    r14 = t247;

    // 0x1416bb75d: shr r14, cl
    r14 = t248;

    // 0x1416bb760: xor r14, r10
    r14 = t249;

    // 0x1416bb763: imul r14, rsi
    r14 = t250;

    // 0x1416bb767: xor r14, rax
    r14 = t251;

    // 0x1416bb774: mov r12, rbx
    r12 = v17778;

    // 0x1416bb777: xor r12, r15
    r12 = t252;

    // 0x1416bb77a: imul r12, r15
    r12 = t253;

    // 0x1416bb77e: mov rcx, r12
    rcx = v17918;

    // 0x1416bb781: shr rcx, 0x3c
    rcx = t254;

    // 0x1416bb785: mov r10, r12
    r10 = v17918;

    // 0x1416bb788: shr r10, 0x20
    r10 = t255;

    // 0x1416bb78c: shr r10, cl
    r10 = t256;

    // 0x1416bb799: add rsi, r14
    rsi = t257;

    // 0x1416bb79c: xor r10, r12
    r10 = t258;

    // 0x1416bb79f: imul r10, r15
    r10 = t259;

    // 0x1416bb7a3: xor r10, rax
    r10 = t260;

    // 0x1416bb7b0: mov r15, rbx
    r15 = v17778;

    // 0x1416bb7b3: xor r15, r14
    r15 = t261;

    // 0x1416bb7b6: imul r15, r14
    r15 = t262;

    // 0x1416bb7ba: mov rcx, r15
    rcx = v17986;

    // 0x1416bb7bd: shr rcx, 0x3c
    rcx = t263;

    // 0x1416bb7c1: mov r12, r15
    r12 = v17986;

    // 0x1416bb7c4: shr r12, 0x20
    r12 = t264;

    // 0x1416bb7c8: shr r12, cl
    r12 = t265;

    // 0x1416bb7d5: xor rcx, r10
    rcx = t266;

    // 0x1416bb7d8: xor r12, r15
    r12 = t267;

    // 0x1416bb7db: imul r12, r14
    r12 = t268;

    // 0x1416bb7df: xor r12, rax
    r12 = t269;

    // 0x1416bb7ec: xor r14, r12
    r14 = t270;

    // 0x1416bb7ef: mov r10, qword ptr [rbp - 0x18]
    r10 = v17031;

    // 0x1416bb809: mov r11, qword ptr [rbp - 8]
    r11 = v17738;

    // 0x1416bb815: mov r11, qword ptr [rbp - 0x10]
    r11 = v17757;

    // 0x1416bb83a: or r14, rcx
    r14 = t271;

    // 0x1416bb83d: sete r10b
    r10 = t272;

    // 0x1416bb84b: mov r15, rbx
    r15 = v17778;

    // 0x1416bb84e: xor r15, r14
    r15 = t273;

    // 0x1416bb851: imul r15, r14
    r15 = t274;

    // 0x1416bb855: mov rcx, r15
    rcx = v18174;

    // 0x1416bb858: shr rcx, 0x3c
    rcx = t275;

    // 0x1416bb85c: mov r12, r15
    r12 = v18174;

    // 0x1416bb85f: shr r12, 0x20
    r12 = t276;

    // 0x1416bb863: shr r12, cl
    r12 = t277;

    // 0x1416bb866: mov rcx, qword ptr [rbp - 0x68]
    rcx = v17536;

    // 0x1416bb86a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v17575;

    // 0x1416bb875: xor r12, r15
    r12 = t278;

    // 0x1416bb878: imul r12, r14
    r12 = t279;

    // 0x1416bb87c: xor r12, rax
    r12 = t280;

    // 0x1416bb88e: sete al
    rax = t281;

    // 0x1416bb891: and eax, r10d
    rax = t282;

    // 0x1416bb894: imul rax, rsi
    rax = t283;

    // 0x1416bb898: mov r13, qword ptr [rbp - 0x38]
    r13 = v15813;

    // 0x1416bb89f: mov r11, qword ptr [rbp - 0x28]
    r11 = v15892;

    // 0x1416bb8a6: mov rsi, rcx
    rsi = v18268;

    // 0x1416bb8b7: sub rbx, rax
    rbx = t284;

    // 0x1416bb8ba: add rbx, 0x4321
    rbx = t285;

    // 0x1416bb8cb: mov r8, qword ptr [rbp - 0x60]
    r8 = v16607;

    // 0x1416bb8d6: mov rcx, r8
    rcx = v18317;

    // 0x1416bb8dd: mov rdi, r8
    rdi = v18317;

    // 0x1416bb8e7: imul rbx, rsi
    rbx = v18298;

    // 0x1416bb8eb: add rbx, rax
    rbx = t286;

    // 0x1416bb8fd: mov rdx, rdi
    rdx = v18369;

    // 0x1416bb900: sub rdx, rbx
    rdx = t287;

    // 0x1416bb90d: mov r9, qword ptr [rbp - 0xc8]
    r9 = v16185;

    // 0x1416bb914: mov rdi, r9
    rdi = v18399;

    // 0x1416bb91e: mov rcx, rdi
    rcx = v18410;

    // 0x1416bb925: mov rax, rdi
    rax = v18410;

    // 0x1416bb939: add rcx, rdx
    rcx = t288;

    // 0x1416bb93c: mov r8, rcx
    r8 = v18441;

    // 0x1416bb93f: mov r10, qword ptr [rbp - 0x40]
    r10 = v16907;

    // 0x1416bb95b: mov rdi, r9
    rdi = v18399;

    // 0x1416bb965: mov rcx, rdi
    rcx = v18493;

    // 0x1416bb96c: mov rdx, rdi
    rdx = v18493;

    // 0x1416bb98a: mov rdi, r9
    rdi = v18399;

    // 0x1416bb98d: mov r11, r9
    r11 = v18399;

    // 0x1416bb997: mov rcx, rdi
    rcx = v18553;

    // 0x1416bb99e: mov r9, rdi
    r9 = v18553;

    // 0x1416bb9b5: mov rdx, rcx
    rdx = v18584;

    // 0x1416bb9d3: mov r9, rcx
    r9 = v18624;

    // 0x1416bb9ed: mov rdi, qword ptr [rbp - 0x20]
    rdi = v15860;

    // 0x1416bb9f4: lea rsi, [rbx + r8]
    rsi = v18350;

    // 0x1416bba06: sub r12, rsi
    r12 = t289;

    // 0x1416bba14: mov rcx, rdx
    rcx = v18591;

    // 0x1416bba2a: mov r14, r11
    r14 = v18544;

    // 0x1416bba2d: mov r10, r11
    r10 = v18544;

    // 0x1416bba37: mov rcx, r10
    rcx = v18743;

    // 0x1416bba3e: mov r11, r10
    r11 = v18743;

    // 0x1416bba6b: mov r9, rcx
    r9 = v18817;

    // 0x1416bba78: mov r10, r14
    r10 = v18732;

    // 0x1416bba82: mov rcx, r10
    rcx = v18832;

    // 0x1416bba89: mov r11, r10
    r11 = v18832;

    // 0x1416bba99: mov rcx, r9
    rcx = v18863;

    // 0x1416bbaae: mov rax, r11
    rax = v18894;

    // 0x1416bbab1: sub rax, rbx
    rax = t290;

    // 0x1416bbab4: sub rax, r8
    rax = v18914;

    // 0x1416bbab7: sub rax, r12
    rax = v18922;

    // 0x1416bbac4: add r9, rax
    r9 = t291;

    // 0x1416bbad5: mov r8, qword ptr [rbp - 0xd8]
    r8 = v16159;

    // 0x1416bbadc: mov r11, r8
    r11 = v18954;

    // 0x1416bbadf: xor r11, rax
    r11 = t292;

    // 0x1416bbae2: imul r11, rax
    r11 = t293;

    // 0x1416bbae6: mov rcx, r11
    rcx = v18965;

    // 0x1416bbae9: shr rcx, 0x3c
    rcx = t294;

    // 0x1416bbaed: mov r10, r11
    r10 = v18965;

    // 0x1416bbaf0: shr r10, 0x20
    r10 = t295;

    // 0x1416bbaf4: shr r10, cl
    r10 = t296;

    // 0x1416bbafb: add rdi, rsi
    rdi = v18672;

    // 0x1416bbafe: xor r10, r11
    r10 = t297;

    // 0x1416bbb01: imul r10, rax
    r10 = t298;

    // 0x1416bbb0f: mov r11, r8
    r11 = v18954;

    // 0x1416bbb12: xor r11, rsi
    r11 = t299;

    // 0x1416bbb15: imul r11, rsi
    r11 = t300;

    // 0x1416bbb19: mov rcx, r11
    rcx = v19026;

    // 0x1416bbb1c: shr rcx, 0x3c
    rcx = t301;

    // 0x1416bbb20: mov rdx, r11
    rdx = v19026;

    // 0x1416bbb23: shr rdx, 0x20
    rdx = t302;

    // 0x1416bbb27: shr rdx, cl
    rdx = t303;

    // 0x1416bbb2a: xor rdx, r11
    rdx = t304;

    // 0x1416bbb2d: imul rdx, rsi
    rdx = t305;

    // 0x1416bbb31: xor r10, rdx
    r10 = t306;

    // 0x1416bbb3e: xor rsi, r10
    rsi = t307;

    // 0x1416bbb4b: mov r14, r8
    r14 = v18954;

    // 0x1416bbb4e: xor r14, r11
    r14 = t308;

    // 0x1416bbb51: imul r14, r11
    r14 = t309;

    // 0x1416bbb55: mov rcx, r14
    rcx = v19093;

    // 0x1416bbb58: shr rcx, 0x3c
    rcx = t310;

    // 0x1416bbb5c: mov r10, r14
    r10 = v19093;

    // 0x1416bbb5f: shr r10, 0x20
    r10 = t311;

    // 0x1416bbb63: shr r10, cl
    r10 = t312;

    // 0x1416bbb66: xor r10, r14
    r10 = t313;

    // 0x1416bbb69: imul r10, r11
    r10 = t314;

    // 0x1416bbb6d: xor r10, rdx
    r10 = t315;

    // 0x1416bbb7a: mov rax, r8
    rax = v18954;

    // 0x1416bbb7d: xor rax, r11
    rax = t316;

    // 0x1416bbb80: imul rax, r11
    rax = t317;

    // 0x1416bbb84: mov rcx, rax
    rcx = v19151;

    // 0x1416bbb87: shr rcx, 0x3c
    rcx = t318;

    // 0x1416bbb8b: mov r14, rax
    r14 = v19151;

    // 0x1416bbb8e: shr r14, 0x20
    r14 = t319;

    // 0x1416bbb92: shr r14, cl
    r14 = t320;

    // 0x1416bbb9f: xor rcx, r10
    rcx = t321;

    // 0x1416bbba2: or rcx, rsi
    rcx = t322;

    // 0x1416bbba5: xor r14, rax
    r14 = t323;

    // 0x1416bbba8: imul r14, r11
    r14 = t324;

    // 0x1416bbbac: xor r14, rdx
    r14 = t325;

    // 0x1416bbbb9: xor rax, r14
    rax = t326;

    // 0x1416bbbbc: mov r11, qword ptr [rbp - 0x18]
    r11 = v17031;

    // 0x1416bbbd0: sub r14, rdi
    r14 = t327;

    // 0x1416bbbdd: or rax, rcx
    rax = t328;

    // 0x1416bbbe0: sete sil
    rsi = t329;

    // 0x1416bbbee: xor r8, rax
    r8 = t330;

    // 0x1416bbbf1: imul r8, rax
    r8 = t331;

    // 0x1416bbbf5: mov rcx, r8
    rcx = v19275;

    // 0x1416bbbf8: shr rcx, 0x3c
    rcx = t332;

    // 0x1416bbbfc: mov r13, r8
    r13 = v19275;

    // 0x1416bbbff: shr r13, 0x20
    r13 = t333;

    // 0x1416bbc03: shr r13, cl
    r13 = t334;

    // 0x1416bbc09: xor r13, r8
    r13 = t335;

    // 0x1416bbc0c: imul r13, rax
    r13 = t336;

    // 0x1416bbc10: xor r13, rdx
    r13 = t337;

    // 0x1416bbc17: mov rax, r13
    rax = v19322;

    // 0x1416bbc1a: sub rax, rbx
    rax = t338;

    // 0x1416bbc1d: sub rax, qword ptr [rbp - 0x48]
    rax = v19342;

    // 0x1416bbc21: sub rax, r12
    rax = v19350;

    // 0x1416bbc24: sub rax, r9
    rax = v19358;

    // 0x1416bbc27: sub rax, r14
    rax = v19366;

    // 0x1416bbc34: add rcx, rax
    rcx = t339;

    // 0x1416bbc37: add rdi, qword ptr [rbp - 0xe8]
    rdi = t340;

    // 0x1416bbc3e: add rdi, r14
    rdi = v19392;

    // 0x1416bbc4b: add rax, rdi
    rax = t341;

    // 0x1416bbc52: mov r9, rsi
    r9 = v19304;

    // 0x1416bbc5c: add rax, rcx
    rax = v19410;

    // 0x1416bbc6e: or r11, qword ptr [rbp - 0x78]
    r11 = v15922;

    // 0x1416bbc72: mov r14, qword ptr [rbp - 0x90]
    r14 = v16198;

    // 0x1416bbc79: mov r8, qword ptr [rbp - 0x98]
    r8 = v16120;

    // 0x1416bbc80: sub r8, r14
    r8 = t342;

    // 0x1416bbc83: mov r13, r11
    r13 = v19465;

    // 0x1416bbc86: or r13, qword ptr [rbp - 0x40]
    r13 = v18453;

    // 0x1416bbc8a: mov rax, r13
    rax = v19486;

    // 0x1416bbca9: mov r10, qword ptr [rbp - 0xd0]
    r10 = v16053;

    // 0x1416bbcb3: mov rdx, rdi
    rdx = v19512;

    // 0x1416bbcb6: sub rdx, r14
    rdx = t343;

    // 0x1416bbcb9: add rdx, rbx
    rdx = t344;

    // 0x1416bbcbc: sub rdx, rax
    rdx = v19530;

    // 0x1416bbcbf: mov rsi, r8
    rsi = v19476;

    // 0x1416bbcc2: sub rsi, rax
    rsi = v19546;

    // 0x1416bbcc5: add rax, r14
    rax = v19472;

    // 0x1416bbcc8: mov r8, qword ptr [rbp - 0x20]
    r8 = v18863;

    // 0x1416bbccc: or r8, qword ptr [rbp - 0x28]
    r8 = v18695;

    // 0x1416bbcd4: mov r12, r8
    r12 = v19566;

    // 0x1416bbcdb: add rax, rdx
    rax = v19556;

    // 0x1416bbcde: sub rsi, rdx
    rsi = v19548;

    // 0x1416bbce1: mov rdx, r9
    rdx = v19422;

    // 0x1416bbce4: or rdx, r15
    rdx = v19244;

    // 0x1416bbceb: mov r14, rdx
    r14 = v19608;

    // 0x1416bbcee: add rsi, rax
    rsi = v19590;

    // 0x1416bbcf8: mov rax, qword ptr [rbp - 0xf8]
    rax = v18799;

    // 0x1416bbd06: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v16211;

    // 0x1416bbd0d: mov r8, qword ptr [rbp - 0xa8]
    r8 = v16133;

    // 0x1416bbd14: sub r8, rdx
    r8 = t345;

    // 0x1416bbd17: mov sil, byte ptr [rbp - 0x80]
    rsi = t346;

    // 0x1416bbd30: mov rax, qword ptr [rbp - 0x128]
    rax = v15999;

    // 0x1416bbd41: add rdi, rax
    rdi = v19702;

    // 0x1416bbd48: mov rcx, qword ptr [rbp - 0x110]
    rcx = v18053;

    // 0x1416bbd53: mov rcx, qword ptr [rbp - 0x108]
    rcx = v18068;

    // 0x1416bbd62: mov rcx, qword ptr [rbp - 8]
    rcx = v18085;

    // 0x1416bbd6a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v18102;

    // 0x1416bbd79: add r12, rdi
    r12 = v19724;

    // 0x1416bbd7c: mov rax, qword ptr [rbp - 0xd8]
    rax = v16159;

    // 0x1416bbd83: sub r9, rax
    r9 = t347;

    // 0x1416bbd8a: add r9, rax
    r9 = v19781;

    // 0x1416bbd9f: mov rbx, r14
    rbx = v19619;

    // 0x1416bbda6: add rcx, r10
    rcx = v19510;

    // 0x1416bbdb2: mov r14, qword ptr [rbp - 0x130]
    r14 = v16265;

    // 0x1416bbdc8: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v16341;

    // 0x1416bbdd1: mov rax, qword ptr [rbp - 0x118]
    rax = v18117;

    // 0x1416bbde0: or rdx, rbx
    rdx = v19813;

    // 0x1416bbde7: mov rax, r8
    rax = v19653;

    // 0x1416bbdee: add rax, qword ptr [rbp - 0xa0]
    rax = v16211;

    // 0x1416bbdfc: mov rax, qword ptr [rbp - 0x88]
    rax = v16146;

    // 0x1416bbe03: sub rsi, rax
    rsi = t348;

    // 0x1416bbe0a: add rsi, rax
    rsi = v19925;

    // 0x1416bbe0d: mov rax, qword ptr [rbp - 0x138]
    rax = v16263;

    // 0x1416bbe28: mov r10, rax
    r10 = v19982;

    // 0x1416bbe2b: mov rax, qword ptr [rbp - 0xb8]
    rax = v16293;

    // 0x1416bbe38: mov rcx, rdi
    rcx = v19869;

    // 0x1416bbe53: mov rax, rdx
    rax = v20043;

    // 0x1416bbe7c: mov rdx, qword ptr [rbp - 0x120]
    rdx = v18132;

    // 0x1416bbe8b: mov rdx, qword ptr [rbp - 0x140]
    rdx = v15679;

    // 0x1416bbe92: mov rbx, qword ptr [rbp - 0x48]
    rbx = v19435;

    // 0x1416bbe99: mov r10, qword ptr [rbp - 0x98]
    r10 = v19621;

    // 0x1416bbea4: mov r10, qword ptr [rbp - 0xa8]
    r10 = v19906;

    // 0x1416bbebe: mov rsi, qword ptr [rbp - 0x10]
    rsi = v19826;

    // 0x1416bbec9: mov r12, rdx
    r12 = v20146;

    // 0x1416bbef7: or rcx, rax
    rcx = v20278;

    // 0x1416bbf04: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v16185;

    // 0x1416bbf12: mov r8, qword ptr [rbp - 0x78]
    r8 = v19566;

    // 0x1416bbf16: or r11, r8
    r11 = v20315;

    // 0x1416bbf19: mov rsi, qword ptr [rbp - 0x40]
    rsi = v18453;

    // 0x1416bbf1d: or r11, rsi
    r11 = v20324;

    // 0x1416bbf27: add rcx, r11
    rcx = v20292;

    // 0x1416bbf2a: sub rax, r11
    rax = v20337;

    // 0x1416bbf2d: mov r14, qword ptr [rbp - 0x50]
    r14 = v19619;

    // 0x1416bbf35: add rax, rcx
    rax = v20345;

    // 0x1416bbf40: mov r9, qword ptr [rbp - 0x68]
    r9 = v18268;

    // 0x1416bbf44: or r15, r9
    r15 = v20386;

    // 0x1416bbf47: mov r11, qword ptr [rbp - 0xf0]
    r11 = v19304;

    // 0x1416bbf4e: or r15, r11
    r15 = v20388;

    // 0x1416bbf51: or r15, r8
    r15 = v20397;

    // 0x1416bbf54: mov rax, qword ptr [rbp - 0x148]
    rax = v15811;

    // 0x1416bbf5b: mov rcx, qword ptr [rbp - 0x150]
    rcx = v16237;

    // 0x1416bbf62: sub rax, rcx
    rax = t349;

    // 0x1416bbf65: or r15, rsi
    r15 = v20404;

    // 0x1416bbf68: imul r15, rax
    r15 = v20415;

    // 0x1416bbf6c: add r15, rcx
    r15 = t350;

    // 0x1416bbf77: mov rax, qword ptr [rbp - 0x90]
    rax = v16198;

    // 0x1416bbf7e: sub r13, rax
    r13 = t351;

    // 0x1416bbf85: add r13, rax
    r13 = v20453;

    // 0x1416bbf90: mov rax, qword ptr [rbp - 0xa0]
    rax = v16211;

    // 0x1416bbf97: mov rcx, qword ptr [rbp - 0x80]
    rcx = v19740;

    // 0x1416bbf9b: sub rcx, rax
    rcx = t352;

    // 0x1416bbfa2: add rcx, rax
    rcx = v20486;

    // 0x1416bbfad: mov rax, qword ptr [rbp - 0x158]
    rax = v16224;

    // 0x1416bbfb4: mov rcx, qword ptr [rbp - 0x88]
    rcx = v16146;

    // 0x1416bbfbb: sub rax, rcx
    rax = t353;

    // 0x1416bbfc3: add rax, rcx
    rax = v20523;

    // 0x1416bbfce: mov r8, qword ptr [rbp - 0x70]
    r8 = v18369;

    // 0x1416bbfd2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v18894;

    // 0x1416bbfe6: mov r10, qword ptr [rbp - 0x20]
    r10 = v18863;

    // 0x1416bbff1: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v16107;

    // 0x1416bbff8: sub rdi, rax
    rdi = v20584;

    // 0x1416bc00e: add r8, rax
    r8 = v20620;

    // 0x1416bc022: add rax, rcx
    rax = v20638;

    // 0x1416bc05a: add rax, qword ptr [rbp - 0x18]
    rax = t354;

    // 0x1416bc062: mov r8, qword ptr [rbp - 0xe0]
    r8 = v16172;

    // 0x1416bc079: add rcx, rax
    rcx = v20725;

    // 0x1416bc08e: mov rdi, r9
    rdi = v20386;

    // 0x1416bc091: imul rax, r9
    rax = v20752;

    // 0x1416bc09f: imul rdi, rcx
    rdi = v20760;

    // 0x1416bc0b5: sub rdi, rdx
    rdi = v20762;

    // 0x1416bc0ca: sub rdi, rsi
    rdi = v20774;

    // 0x1416bc0d4: sub rdi, rcx
    rdi = v20796;

    // 0x1416bc0d7: mov r9, rdi
    r9 = v20816;

    // 0x1416bc0ee: add rax, rdx
    rax = v20840;

    // 0x1416bc0f1: add rax, rsi
    rax = v20848;

    // 0x1416bc0f4: add rax, rcx
    rax = v20856;

    // 0x1416bc0f7: add rax, rdi
    rax = v20864;

    // 0x1416bc107: add rcx, rbx
    rcx = t355;

    // 0x1416bc111: pop rbp
    rbp = v15040;

    // 0x1403ececa: mov rsp, r12
    rsp = v20233;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v20161;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v20174;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v19773;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v19939;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v19795;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v15028;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v20367;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v15032;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v20434;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v15036;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v15040;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v15042;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v20467;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v20502;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v20537;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d2f8: pop rax
    rax = v20956;

    // 0x14038d313: pop rax
    rax = v21224;

    // 0x14038d3d5: pop rbx
    rbx = v20974;

    // 0x14038d3d6: pop rax
    rax = v21271;

    // 0x1400b059a: mov rax, qword ptr [r12 + 0xb8]
    rax = v21333;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v21649;

    // 0x14038efcd: mov rsp, r12
    rsp = v21616;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t356;
    zmm0 = t357;
    zmm0 = t358;
    zmm0 = t359;
    zmm0 = t360;
    zmm0 = t361;
    zmm0 = t362;
    zmm0 = t363;
    zmm0 = t364;
    zmm0 = t365;
    zmm0 = 0x0;

    // 0x14038f004: mov r12, rsp
    r12 = v21689;

    // 0x1411bfa5c: mov rdx, qword ptr [r12 + 0x148]
    rdx = v21346;

    // 0x1411bfa69: add rsi, qword ptr [r12 + 0x28]
    rsi = t366;

    // 0x1401494c9: mov rbp, rsp
    rbp = v22785;

    // 0x1401494d0: mov rsi, qword ptr [r12]
    rsi = v20924;

    // 0x1401494d4: mov rcx, qword ptr [r12 + 0x28]
    rcx = v22691;

    // 0x1401494dd: mov rax, qword ptr [r12 + 0xa0]
    rax = v22745;

    // 0x1401494f5: mov rax, qword ptr [r12 + 0xe0]
    rax = v20954;

    // 0x140149509: mov rax, qword ptr [r12 + 0x148]
    rax = v21346;

    // 0x14014951f: sete al
    rax = t367;

    // 0x14014952f: mov rdi, rcx
    rdi = v22891;

    // 0x140149532: setne r15b
    r15 = t368;

    // 0x14014955c: mov rcx, rsi
    rcx = v22807;

    // 0x14014955f: cmovne rcx, rdx
    rcx = v22969;

    // 0x140149565: lea rcx, [rsi + 1]
    rcx = t369;

    // 0x140149569: cmovne rcx, rdx
    rcx = v22969;

    // 0x14014956f: lea rcx, [rsi + 2]
    rcx = t370;

    // 0x140149573: cmovne rcx, rdx
    rcx = v22969;

    // 0x140149579: lea rax, [rsi + 3]
    rax = t371;

    // 0x14014957d: cmovne rax, rdx
    rax = v22969;

    // 0x140149581: lea r9, [rsi + 4]
    r9 = t372;

    // 0x140149585: mov r8, r9
    r8 = v22999;

    // 0x140149588: cmovne r8, rdx
    r8 = v22969;

    // 0x14014958f: lea rax, [rsi + 5]
    rax = t373;

    // 0x140149593: cmovne rax, rdx
    rax = v22969;

    // 0x140149597: mov rcx, rdi
    rcx = v22911;

    // 0x14014959f: mov r14, rdi
    r14 = v22911;

    // 0x1401495a2: or r15b, byte ptr [rbp - 1]
    r15 = t368;

    // 0x1401495a6: and r15b, r11b
    r15 = t368;

    // 0x1401495ad: mov rax, rcx
    rax = v23039;

    // 0x1401495c0: cmovne rax, rcx
    rax = v23039;

    // 0x1401495ce: cmovne r9, rdx
    r9 = v22969;

    // 0x1401495d2: mov rdi, rsi
    rdi = v22807;

    // 0x1401495d5: cmovne rdi, rdx
    rdi = v22969;

    // 0x1401495d9: add rsi, 6
    rsi = t374;

    // 0x1401495e0: mov r8, qword ptr [rbp - 0x10]
    r8 = v22822;

    // 0x1401495f0: or rcx, rbx
    rcx = v22876;

    // 0x140149612: mov r15, qword ptr [rbp - 0x18]
    r15 = v22809;

    // 0x140149616: lea r9, [r15 + 8]
    r9 = t375;

    // 0x14014961a: cmovne r9, r15
    r9 = v23154;

    // 0x140149624: cmove r10, rax
    r10 = v23065;

    // 0x14014962c: cmove rcx, qword ptr [rbp - 0x28]
    rcx = v22848;

    // 0x140149631: mov r15, qword ptr [rbp - 0x20]
    r15 = v22863;

    // 0x140149635: cmovne r15, rbx
    r15 = v23176;

    // 0x140149639: mov rdi, qword ptr [rbp - 0x30]
    rdi = v22835;

    // 0x140149659: cmove rsi, r13
    rsi = v23201;

    // 0x14014965d: cmove r11, r13
    r11 = v23201;

    // 0x14014966a: cmove r8, r13
    r8 = v23201;

    // 0x1401496b2: cmove rdi, rbx
    rdi = v23184;

    // 0x1401496ba: pop rbp
    rbp = v20966;

    // 0x1401494c9: mov rbp, rsp
    rbp = v23329;

    // 0x1401494d0: mov rsi, qword ptr [r12]
    rsi = v20924;

    // 0x1401494d4: mov rcx, qword ptr [r12 + 0x28]
    rcx = v23156;

    // 0x1401494dd: mov rax, qword ptr [r12 + 0xa0]
    rax = v22745;

    // 0x1401494f5: mov rax, qword ptr [r12 + 0xe0]
    rax = v23174;

    // 0x140149501: mov r13, qword ptr [r12 + 0xe8]
    r13 = v23165;

    // 0x140149509: mov rax, qword ptr [r12 + 0x148]
    rax = v23178;

    // 0x14014951f: sete al
    rax = t376;

    // 0x14014952f: mov rdi, rcx
    rdi = v23435;

    // 0x140149532: setne r15b
    r15 = t377;

    // 0x14014955c: mov rcx, rsi
    rcx = v23351;

    // 0x14014955f: cmovne rcx, rdx
    rcx = v23513;

    // 0x140149565: lea rcx, [rsi + 1]
    rcx = t378;

    // 0x140149569: cmovne rcx, rdx
    rcx = v23513;

    // 0x14014956f: lea rcx, [rsi + 2]
    rcx = t379;

    // 0x140149573: cmovne rcx, rdx
    rcx = v23513;

    // 0x140149579: lea rax, [rsi + 3]
    rax = t380;

    // 0x14014957d: cmovne rax, rdx
    rax = v23513;

    // 0x140149581: lea r9, [rsi + 4]
    r9 = t381;

    // 0x140149585: mov r8, r9
    r8 = v23543;

    // 0x140149588: cmovne r8, rdx
    r8 = v23513;

    // 0x14014958f: lea rax, [rsi + 5]
    rax = t382;

    // 0x140149593: cmovne rax, rdx
    rax = v23513;

    // 0x140149597: mov rcx, rdi
    rcx = v23455;

    // 0x14014959f: mov r14, rdi
    r14 = v23455;

    // 0x1401495a2: or r15b, byte ptr [rbp - 1]
    r15 = t377;

    // 0x1401495a6: and r15b, r11b
    r15 = t377;

    // 0x1401495ad: mov rax, rcx
    rax = v23583;

    // 0x1401495c0: cmovne rax, rcx
    rax = v23583;

    // 0x1401495ce: cmovne r9, rdx
    r9 = v23513;

    // 0x1401495d2: mov rdi, rsi
    rdi = v23351;

    // 0x1401495d5: cmovne rdi, rdx
    rdi = v23513;

    // 0x1401495d9: add rsi, 6
    rsi = t383;

    // 0x1401495e0: mov r8, qword ptr [rbp - 0x10]
    r8 = v23366;

    // 0x1401495f0: or rcx, rbx
    rcx = v23420;

    // 0x140149612: mov r15, qword ptr [rbp - 0x18]
    r15 = v23353;

    // 0x140149616: lea r9, [r15 + 8]
    r9 = t384;

    // 0x14014961a: cmovne r9, r15
    r9 = v23698;

    // 0x140149624: cmove r10, rax
    r10 = v23609;

    // 0x14014962c: cmove rcx, qword ptr [rbp - 0x28]
    rcx = v23392;

    // 0x140149631: mov r15, qword ptr [rbp - 0x20]
    r15 = v23407;

    // 0x140149635: cmovne r15, rbx
    r15 = v23720;

    // 0x140149639: mov rdi, qword ptr [rbp - 0x30]
    rdi = v23379;

    // 0x140149659: cmove rsi, r13
    rsi = v23745;

    // 0x14014965d: cmove r11, r13
    r11 = v23745;

    // 0x14014966a: cmove r8, r13
    r8 = v23745;

    // 0x14014966e: mov rdx, qword ptr [r8]
    rdx = 0x0;

    // 0x1401496b2: cmove rdi, rbx
    rdi = v23728;

    // 0x1401496ba: pop rbp
    rbp = v23324;

    // 0x1401494c9: mov rbp, rsp
    rbp = v23873;

    // 0x1401494cc: sub rsp, 0x38
    rsp = 0x7fff001fedb8;

    // 0x1401494d0: mov rsi, qword ptr [r12]
    rsi = v20924;

    // 0x1401494d4: mov rcx, qword ptr [r12 + 0x28]
    rcx = v23700;

    // 0x1401494dd: mov rax, qword ptr [r12 + 0xa0]
    rax = v22745;

    // 0x1401494f5: mov rax, qword ptr [r12 + 0xe0]
    rax = v23718;

    // 0x140149501: mov r13, qword ptr [r12 + 0xe8]
    r13 = v23709;

    // 0x140149509: mov rax, qword ptr [r12 + 0x148]
    rax = v23722;

    // 0x140149515: mov ebx, dword ptr [rcx - 4]
    rbx = 0x0;

    // 0x14014951f: sete al
    rax = t385;

    // 0x140149522: mov ecx, dword ptr [rcx]
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t386;
    *(uint8_t*)0x7fff001fee4e = t387;
    *(uint8_t*)0x7fff001fee4d = t388;
    *(uint8_t*)0x7fff001fee4c = t389;
    *(uint8_t*)0x7fff001fee4b = t390;
    *(uint8_t*)0x7fff001fee4a = t391;
    *(uint8_t*)0x7fff001fee49 = t392;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t393;
    *(uint8_t*)0x7fff001fee76 = t394;
    *(uint8_t*)0x7fff001fee75 = t395;
    *(uint8_t*)0x7fff001fee74 = t396;
    *(uint8_t*)0x7fff001fee73 = t397;
    *(uint8_t*)0x7fff001fee72 = t398;
    *(uint8_t*)0x7fff001fee71 = t399;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t400;
    *(uint8_t*)0x7fff001fee96 = t401;
    *(uint8_t*)0x7fff001fee95 = t402;
    *(uint8_t*)0x7fff001fee94 = t403;
    *(uint8_t*)0x7fff001fee93 = t404;
    *(uint8_t*)0x7fff001fee92 = t405;
    *(uint8_t*)0x7fff001fee91 = t406;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t407;
    *(uint8_t*)0x7fff001feece = t408;
    *(uint8_t*)0x7fff001feecd = t409;
    *(uint8_t*)0x7fff001feecc = t410;
    *(uint8_t*)0x7fff001feecb = t411;
    *(uint8_t*)0x7fff001feeca = t412;
    *(uint8_t*)0x7fff001feec9 = t413;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t414;
    *(uint8_t*)0x7fff001fee26 = t415;
    *(uint8_t*)0x7fff001fee25 = t416;
    *(uint8_t*)0x7fff001fee24 = t417;
    *(uint8_t*)0x7fff001fee23 = t418;
    *(uint8_t*)0x7fff001fee22 = t419;
    *(uint8_t*)0x7fff001fee21 = t420;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t421;
    *(uint8_t*)0x7fff001fef2e = t422;
    *(uint8_t*)0x7fff001fef2d = t423;
    *(uint8_t*)0x7fff001fef2c = t424;
    *(uint8_t*)0x7fff001fef2b = t425;
    *(uint8_t*)0x7fff001fef2a = t426;
    *(uint8_t*)0x7fff001fef29 = t427;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t428;
    *(uint8_t*)0x7fff001fef3e = t429;
    *(uint8_t*)0x7fff001fef3d = t430;
    *(uint8_t*)0x7fff001fef3c = t431;
    *(uint8_t*)0x7fff001fef3b = t432;
    *(uint8_t*)0x7fff001fef3a = t433;
    *(uint8_t*)0x7fff001fef39 = t434;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t435;
    *(uint8_t*)0x7fff001fef46 = t436;
    *(uint8_t*)0x7fff001fef45 = t437;
    *(uint8_t*)0x7fff001fef44 = t438;
    *(uint8_t*)0x7fff001fef43 = t439;
    *(uint8_t*)0x7fff001fef42 = t440;
    *(uint8_t*)0x7fff001fef41 = t441;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t442;
    *(uint8_t*)0x7fff001fef66 = t443;
    *(uint8_t*)0x7fff001fef65 = t444;
    *(uint8_t*)0x7fff001fef64 = t445;
    *(uint8_t*)0x7fff001fef63 = t446;
    *(uint8_t*)0x7fff001fef62 = t447;
    *(uint8_t*)0x7fff001fef61 = t448;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t449;
    *(uint8_t*)0x7fff001fef96 = t450;
    *(uint8_t*)0x7fff001fef95 = t451;
    *(uint8_t*)0x7fff001fef94 = t452;
    *(uint8_t*)0x7fff001fef93 = t453;
    *(uint8_t*)0x7fff001fef92 = t454;
    *(uint8_t*)0x7fff001fef91 = t455;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t456;
    *(uint8_t*)0x7fff001fef9e = t457;
    *(uint8_t*)0x7fff001fef9d = t458;
    *(uint8_t*)0x7fff001fef9c = t459;
    *(uint8_t*)0x7fff001fef9b = t460;
    *(uint8_t*)0x7fff001fef9a = t461;
    *(uint8_t*)0x7fff001fef99 = t462;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t463;
    *(uint8_t*)0x7fff001fefb6 = t464;
    *(uint8_t*)0x7fff001fefb5 = t465;
    *(uint8_t*)0x7fff001fefb4 = t466;
    *(uint8_t*)0x7fff001fefb3 = t467;
    *(uint8_t*)0x7fff001fefb2 = t468;
    *(uint8_t*)0x7fff001fefb1 = t469;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140405e71: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400e5b60: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400e5b6e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400e5b83: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1416bb04a: push rbp
    *(uint8_t*)0x7fff001fee37 = t442;
    *(uint8_t*)0x7fff001fee36 = t443;
    *(uint8_t*)0x7fff001fee35 = t444;
    *(uint8_t*)0x7fff001fee34 = t445;
    *(uint8_t*)0x7fff001fee33 = t446;
    *(uint8_t*)0x7fff001fee32 = t447;
    *(uint8_t*)0x7fff001fee31 = t448;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416bb07c: cmp r11, rax
    *(bytes<0>*)<sym> = 0x693e81bbc946c417;

    // 0x1416bb08f: cmp r11, rax
    *(bytes<0>*)<sym> = 0x693e81bbc946c418;

    // 0x1416bb098: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2854;

    // 0x1416bb0a8: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7d52a45ebd836238;

    // 0x1416bb0ae: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2886;

    // 0x1416bb0bf: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7d52a45ebd836237;

    // 0x1416bb0c6: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v2916;

    // 0x1416bb0da: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x1416bb0f8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2968;

    // 0x1416bb128: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3029;

    // 0x1416bb134: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3047;

    // 0x1416bb15a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3082;

    // 0x1416bb162: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v3101;

    // 0x1416bb16e: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t470;
    *(uint8_t*)0x7fff001fed9e = t471;
    *(uint8_t*)0x7fff001fed9d = t472;
    *(uint8_t*)0x7fff001fed9c = t473;
    *(uint8_t*)0x7fff001fed9b = t474;
    *(uint8_t*)0x7fff001fed9a = t475;
    *(uint8_t*)0x7fff001fed99 = t476;
    *(uint64_t*)0x7fff001fed98 = v3114;

    // 0x1416bb17a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t477;
    *(uint8_t*)0x7fff001fed8e = t478;
    *(uint8_t*)0x7fff001fed8d = t479;
    *(uint8_t*)0x7fff001fed8c = t480;
    *(uint8_t*)0x7fff001fed8b = t481;
    *(uint8_t*)0x7fff001fed8a = t482;
    *(uint8_t*)0x7fff001fed89 = t483;
    *(uint64_t*)0x7fff001fed88 = v3127;

    // 0x1416bb186: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t484;
    *(uint8_t*)0x7fff001fedae = t485;
    *(uint8_t*)0x7fff001fedad = t486;
    *(uint8_t*)0x7fff001fedac = t487;
    *(uint8_t*)0x7fff001fedab = t488;
    *(uint8_t*)0x7fff001fedaa = t489;
    *(uint8_t*)0x7fff001feda9 = t490;
    *(uint64_t*)0x7fff001feda8 = v3140;

    // 0x1416bb195: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t491;
    *(uint8_t*)0x7fff001fed5e = t492;
    *(uint8_t*)0x7fff001fed5d = t493;
    *(uint8_t*)0x7fff001fed5c = t494;
    *(uint8_t*)0x7fff001fed5b = t495;
    *(uint8_t*)0x7fff001fed5a = t496;
    *(uint8_t*)0x7fff001fed59 = t497;
    *(uint64_t*)0x7fff001fed58 = v3153;

    // 0x1416bb1a4: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v3166;

    // 0x1416bb1b3: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3179;

    // 0x1416bb1c2: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t498;
    *(uint8_t*)0x7fff001feda6 = t499;
    *(uint8_t*)0x7fff001feda5 = t500;
    *(uint8_t*)0x7fff001feda4 = t501;
    *(uint8_t*)0x7fff001feda3 = t502;
    *(uint8_t*)0x7fff001feda2 = t503;
    *(uint8_t*)0x7fff001feda1 = t504;
    *(uint64_t*)0x7fff001feda0 = v3192;

    // 0x1416bb1d1: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t505;
    *(uint8_t*)0x7fff001fed96 = t506;
    *(uint8_t*)0x7fff001fed95 = t507;
    *(uint8_t*)0x7fff001fed94 = t508;
    *(uint8_t*)0x7fff001fed93 = t509;
    *(uint8_t*)0x7fff001fed92 = t510;
    *(uint8_t*)0x7fff001fed91 = t511;
    *(uint64_t*)0x7fff001fed90 = v3205;

    // 0x1416bb1e0: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t512;
    *(uint8_t*)0x7fff001fecde = t513;
    *(uint8_t*)0x7fff001fecdd = t514;
    *(uint8_t*)0x7fff001fecdc = t515;
    *(uint8_t*)0x7fff001fecdb = t516;
    *(uint8_t*)0x7fff001fecda = t517;
    *(uint8_t*)0x7fff001fecd9 = t518;
    *(uint64_t*)0x7fff001fecd8 = v3218;

    // 0x1416bb1ef: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v3231;

    // 0x1416bb1f9: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = t519;
    *(uint8_t*)0x7fff001fecee = t520;
    *(uint8_t*)0x7fff001feced = t521;
    *(uint8_t*)0x7fff001fecec = t522;
    *(uint8_t*)0x7fff001feceb = t523;
    *(uint8_t*)0x7fff001fecea = t524;
    *(uint8_t*)0x7fff001fece9 = t525;
    *(uint64_t*)0x7fff001fece8 = v2805;

    // 0x1416bb208: mov qword ptr [rbp - 0x130], r15
    *(uint64_t*)0x7fff001fed00 = v3259;

    // 0x1416bb212: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v2993;

    // 0x1416bb22a: mov qword ptr [rbp - 0x138], r14
    *(uint64_t*)0x7fff001fecf8 = v3257;

    // 0x1416bb231: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3287;

    // 0x1416bb23f: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3335;

    // 0x1416bb271: mov qword ptr [rbp - 0x140], r12
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x1416bb27e: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bb286: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bb2c7: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bb2ce: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bb361: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3601;

    // 0x1416bb38a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3646;

    // 0x1416bb3dd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bb461: cmp r12, r8
    *(bytes<0>*)<sym> = 0xcf4b961e4c8c8d80;

    // 0x1416bb50a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4025;

    // 0x1416bb519: mov qword ptr [rsi + rdx], r8
    *(uint64_t*)0x7fff001ff008 = v4212;

    // 0x1416bb583: mov word ptr [r14 + rax], r11w
    *(uint16_t*)0x7fff001fee00 = 0x0;

    // 0x1416bb5ce: mov dword ptr [r14 + r11], edx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1416bb60c: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3901;

    // 0x1416bb61d: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4530;

    // 0x1416bb62f: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4569;

    // 0x1416bb6f1: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v4732;

    // 0x1416bb6f8: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v4751;

    // 0x1416bb7f7: mov qword ptr [rbp - 0x110], r11
    *(uint64_t*)0x7fff001fed20 = v5047;

    // 0x1416bb802: mov qword ptr [rbp - 0x108], r13
    *(uint64_t*)0x7fff001fed28 = v5062;

    // 0x1416bb811: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v5079;

    // 0x1416bb81d: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v5096;

    // 0x1416bb825: mov qword ptr [rbp - 0x118], r9
    *(uint64_t*)0x7fff001fed18 = v5111;

    // 0x1416bb830: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v5126;

    // 0x1416bb871: mov byte ptr [r8 + rdi], cl
    *(uint8_t*)0x7fff001fee00 = 0x0;

    // 0x1416bb88b: cmp r12, rcx
    *(bytes<0>*)<sym> = t526;

    // 0x1416bb891: and eax, r10d
    *(bytes<0>*)<sym> = t527;

    // 0x1416bb8a9: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5262;

    // 0x1416bb8f9: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v5363;

    // 0x1416bb946: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v5447;

    // 0x1416bb9b8: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5578;

    // 0x1416bb9d6: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v5618;

    // 0x1416bb9f8: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t528;
    *(uint8_t*)0x7fff001fedee = t529;
    *(uint8_t*)0x7fff001feded = t530;
    *(uint8_t*)0x7fff001fedec = t531;
    *(uint8_t*)0x7fff001fedeb = t532;
    *(uint8_t*)0x7fff001fedea = t533;
    *(uint8_t*)0x7fff001fede9 = t534;
    *(uint64_t*)0x7fff001fede8 = v5651;

    // 0x1416bba0c: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5689;

    // 0x1416bba61: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v5793;

    // 0x1416bba9c: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v5857;

    // 0x1416bbaaa: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v5888;

    // 0x1416bbc13: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t535;
    *(uint8_t*)0x7fff001fee1e = t536;
    *(uint8_t*)0x7fff001fee1d = t537;
    *(uint8_t*)0x7fff001fee1c = t538;
    *(uint8_t*)0x7fff001fee1b = t539;
    *(uint8_t*)0x7fff001fee1a = t540;
    *(uint8_t*)0x7fff001fee19 = t541;
    *(uint64_t*)0x7fff001fee18 = v6316;

    // 0x1416bbc55: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v6298;

    // 0x1416bbc5f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t542;
    *(uint8_t*)0x7fff001fedee = t543;
    *(uint8_t*)0x7fff001feded = t544;
    *(uint8_t*)0x7fff001fedec = t545;
    *(uint8_t*)0x7fff001fedeb = t546;
    *(uint8_t*)0x7fff001fedea = t547;
    *(uint8_t*)0x7fff001fede9 = t548;
    *(uint64_t*)0x7fff001fede8 = v6429;

    // 0x1416bbcd7: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v6560;

    // 0x1416bbcf1: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t549;
    *(uint8_t*)0x7fff001fed9e = t550;
    *(uint8_t*)0x7fff001fed9d = t551;
    *(uint8_t*)0x7fff001fed9c = t552;
    *(uint8_t*)0x7fff001fed9b = t553;
    *(uint8_t*)0x7fff001fed9a = t554;
    *(uint8_t*)0x7fff001fed99 = t555;
    *(uint64_t*)0x7fff001fed98 = v6615;

    // 0x1416bbd5e: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v6734;

    // 0x1416bbda2: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v6613;

    // 0x1416bbda9: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6820;

    // 0x1416bbde3: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v6876;

    // 0x1416bbdf5: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t556;
    *(uint8_t*)0x7fff001fed8e = t557;
    *(uint8_t*)0x7fff001fed8d = t558;
    *(uint8_t*)0x7fff001fed8c = t559;
    *(uint8_t*)0x7fff001fed8b = t560;
    *(uint8_t*)0x7fff001fed8a = t561;
    *(uint8_t*)0x7fff001fed89 = t562;
    *(uint64_t*)0x7fff001fed88 = v6900;

    // 0x1416bbe1d: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bbe3b: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bbe44: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v7014;

    // 0x1416bbe5d: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v7054;

    // 0x1416bbe66: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bbe6e: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bbe7a: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bbe96: mov qword ptr [rdx], rbx
    *(uint8_t*)0x7fff001fee47 = t563;
    *(uint8_t*)0x7fff001fee46 = t564;
    *(uint8_t*)0x7fff001fee45 = t565;
    *(uint8_t*)0x7fff001fee44 = t566;
    *(uint8_t*)0x7fff001fee43 = t567;
    *(uint8_t*)0x7fff001fee42 = t568;
    *(uint8_t*)0x7fff001fee41 = t569;
    *(uint64_t*)0x7fff001fee40 = v7142;

    // 0x1416bbea0: mov qword ptr [rdx + 8], r10
    *(uint8_t*)0x7fff001fee4f = t570;
    *(uint8_t*)0x7fff001fee4e = t571;
    *(uint8_t*)0x7fff001fee4d = t572;
    *(uint8_t*)0x7fff001fee4c = t573;
    *(uint8_t*)0x7fff001fee4b = t574;
    *(uint8_t*)0x7fff001fee4a = t575;
    *(uint8_t*)0x7fff001fee49 = t576;
    *(uint64_t*)0x7fff001fee48 = v7155;

    // 0x1416bbeab: mov qword ptr [rdx + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t577;
    *(uint8_t*)0x7fff001fee76 = t578;
    *(uint8_t*)0x7fff001fee75 = t579;
    *(uint8_t*)0x7fff001fee74 = t580;
    *(uint8_t*)0x7fff001fee73 = t581;
    *(uint8_t*)0x7fff001fee72 = t582;
    *(uint8_t*)0x7fff001fee71 = t583;
    *(uint64_t*)0x7fff001fee70 = v7168;

    // 0x1416bbeaf: mov qword ptr [rdx + 0x48], r12
    *(uint64_t*)0x7fff001fee88 = v6767;

    // 0x1416bbeb3: mov qword ptr [rdx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t584;
    *(uint8_t*)0x7fff001fee96 = t585;
    *(uint8_t*)0x7fff001fee95 = t586;
    *(uint8_t*)0x7fff001fee94 = t587;
    *(uint8_t*)0x7fff001fee93 = t588;
    *(uint8_t*)0x7fff001fee92 = t589;
    *(uint8_t*)0x7fff001fee91 = t590;
    *(uint64_t*)0x7fff001fee90 = v6933;

    // 0x1416bbeb7: mov qword ptr [rdx + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t591;
    *(uint8_t*)0x7fff001feece = t592;
    *(uint8_t*)0x7fff001feecd = t593;
    *(uint8_t*)0x7fff001feecc = t594;
    *(uint8_t*)0x7fff001feecb = t595;
    *(uint8_t*)0x7fff001feeca = t596;
    *(uint8_t*)0x7fff001feec9 = t597;
    *(uint64_t*)0x7fff001feec8 = v6789;

    // 0x1416bbec2: mov qword ptr [rdx + 0xa8], rsi
    *(uint64_t*)0x7fff001feee8 = v7214;

    // 0x1416bbed1: cmp dword ptr [rbp - 0xb8], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bbf38: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v7361;

    // 0x1416bbf6f: mov qword ptr [r12 + 0x100], r15
    *(uint8_t*)0x7fff001fef47 = t598;
    *(uint8_t*)0x7fff001fef46 = t599;
    *(uint8_t*)0x7fff001fef45 = t600;
    *(uint8_t*)0x7fff001fef44 = t601;
    *(uint8_t*)0x7fff001fef43 = t602;
    *(uint8_t*)0x7fff001fef42 = t603;
    *(uint8_t*)0x7fff001fef41 = t604;
    *(uint64_t*)0x7fff001fef40 = v7428;

    // 0x1416bbf88: mov qword ptr [r12 + 0x150], r13
    *(uint8_t*)0x7fff001fef97 = t605;
    *(uint8_t*)0x7fff001fef96 = t606;
    *(uint8_t*)0x7fff001fef95 = t607;
    *(uint8_t*)0x7fff001fef94 = t608;
    *(uint8_t*)0x7fff001fef93 = t609;
    *(uint8_t*)0x7fff001fef92 = t610;
    *(uint8_t*)0x7fff001fef91 = t611;
    *(uint64_t*)0x7fff001fef90 = v7461;

    // 0x1416bbfa5: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t612;
    *(uint8_t*)0x7fff001fef9e = t613;
    *(uint8_t*)0x7fff001fef9d = t614;
    *(uint8_t*)0x7fff001fef9c = t615;
    *(uint8_t*)0x7fff001fef9b = t616;
    *(uint8_t*)0x7fff001fef9a = t617;
    *(uint8_t*)0x7fff001fef99 = t618;
    *(uint64_t*)0x7fff001fef98 = v7496;

    // 0x1416bbfc6: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t619;
    *(uint8_t*)0x7fff001fefb6 = t620;
    *(uint8_t*)0x7fff001fefb5 = t621;
    *(uint8_t*)0x7fff001fefb4 = t622;
    *(uint8_t*)0x7fff001fefb3 = t623;
    *(uint8_t*)0x7fff001fefb2 = t624;
    *(uint8_t*)0x7fff001fefb1 = t625;
    *(uint64_t*)0x7fff001fefb0 = v7531;

    // 0x1416bc025: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7644;

    // 0x1416bc048: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7674;

    // 0x1416bc07c: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7727;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t626;
    *(uint8_t*)0x7fff001fee3e = t627;
    *(uint8_t*)0x7fff001fee3d = t628;
    *(uint8_t*)0x7fff001fee3c = t629;
    *(uint8_t*)0x7fff001fee3b = t630;
    *(uint8_t*)0x7fff001fee3a = t631;
    *(uint8_t*)0x7fff001fee39 = t632;
    *(uint64_t*)0x7fff001fee38 = v7918;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t633;
    *(uint8_t*)0x7fff001fee66 = t634;
    *(uint8_t*)0x7fff001fee65 = t635;
    *(uint8_t*)0x7fff001fee64 = t636;
    *(uint8_t*)0x7fff001fee63 = t637;
    *(uint8_t*)0x7fff001fee62 = t638;
    *(uint8_t*)0x7fff001fee61 = t639;
    *(uint64_t*)0x7fff001fee60 = v7924;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v7928;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t640;
    *(uint8_t*)0x7fff001fee86 = t641;
    *(uint8_t*)0x7fff001fee85 = t642;
    *(uint8_t*)0x7fff001fee84 = t643;
    *(uint8_t*)0x7fff001fee83 = t644;
    *(uint8_t*)0x7fff001fee82 = t645;
    *(uint8_t*)0x7fff001fee81 = t646;
    *(uint64_t*)0x7fff001fee80 = v7930;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t647;
    *(uint8_t*)0x7fff001feebe = t648;
    *(uint8_t*)0x7fff001feebd = t649;
    *(uint8_t*)0x7fff001feebc = t650;
    *(uint8_t*)0x7fff001feebb = t651;
    *(uint8_t*)0x7fff001feeba = t652;
    *(uint8_t*)0x7fff001feeb9 = t653;
    *(uint64_t*)0x7fff001feeb8 = v7938;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v7950;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v8204;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v8218;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v8252;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v8265;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t654;
    *(uint8_t*)0x7fff001fee1e = t655;
    *(uint8_t*)0x7fff001fee1d = t656;
    *(uint8_t*)0x7fff001fee1c = t657;
    *(uint8_t*)0x7fff001fee1b = t658;
    *(uint8_t*)0x7fff001fee1a = t659;
    *(uint8_t*)0x7fff001fee19 = t660;
    *(uint64_t*)0x7fff001fee18 = v7968;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v8327;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t661;
    *(uint8_t*)0x7fff001fef1e = t662;
    *(uint8_t*)0x7fff001fef1d = t663;
    *(uint8_t*)0x7fff001fef1c = t664;
    *(uint8_t*)0x7fff001fef1b = t665;
    *(uint8_t*)0x7fff001fef1a = t666;
    *(uint8_t*)0x7fff001fef19 = t667;
    *(uint64_t*)0x7fff001fef18 = v7948;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v8343;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t668;
    *(uint8_t*)0x7fff001fef2e = t669;
    *(uint8_t*)0x7fff001fef2d = t670;
    *(uint8_t*)0x7fff001fef2c = t671;
    *(uint8_t*)0x7fff001fef2b = t672;
    *(uint8_t*)0x7fff001fef2a = t673;
    *(uint8_t*)0x7fff001fef29 = t674;
    *(uint64_t*)0x7fff001fef28 = v7952;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t675;
    *(uint8_t*)0x7fff001fef36 = t676;
    *(uint8_t*)0x7fff001fef35 = t677;
    *(uint8_t*)0x7fff001fef34 = t678;
    *(uint8_t*)0x7fff001fef33 = t679;
    *(uint8_t*)0x7fff001fef32 = t680;
    *(uint8_t*)0x7fff001fef31 = t681;
    *(uint64_t*)0x7fff001fef30 = v7954;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v7956;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t682;
    *(uint8_t*)0x7fff001fef56 = t683;
    *(uint8_t*)0x7fff001fef55 = t684;
    *(uint8_t*)0x7fff001fef54 = t685;
    *(uint8_t*)0x7fff001fef53 = t686;
    *(uint8_t*)0x7fff001fef52 = t687;
    *(uint8_t*)0x7fff001fef51 = t688;
    *(uint64_t*)0x7fff001fef50 = v7960;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v7962;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t689;
    *(uint8_t*)0x7fff001fef86 = t690;
    *(uint8_t*)0x7fff001fef85 = t691;
    *(uint8_t*)0x7fff001fef84 = t692;
    *(uint8_t*)0x7fff001fef83 = t693;
    *(uint8_t*)0x7fff001fef82 = t694;
    *(uint8_t*)0x7fff001fef81 = t695;
    *(uint64_t*)0x7fff001fef80 = v8340;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t696;
    *(uint8_t*)0x7fff001fef8e = t697;
    *(uint8_t*)0x7fff001fef8d = t698;
    *(uint8_t*)0x7fff001fef8c = t699;
    *(uint8_t*)0x7fff001fef8b = t700;
    *(uint8_t*)0x7fff001fef8a = t701;
    *(uint8_t*)0x7fff001fef89 = t702;
    *(uint64_t*)0x7fff001fef88 = v7970;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t703;
    *(uint8_t*)0x7fff001fefa6 = t704;
    *(uint8_t*)0x7fff001fefa5 = t705;
    *(uint8_t*)0x7fff001fefa4 = t706;
    *(uint8_t*)0x7fff001fefa3 = t707;
    *(uint8_t*)0x7fff001fefa2 = t708;
    *(uint8_t*)0x7fff001fefa1 = t709;
    *(uint64_t*)0x7fff001fefa0 = v7974;

    // 0x1400b05b5: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v8643;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v8665;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t710;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee17 = v8031;
    *(uint8_t*)0x7fff001fee16 = v8032;
    *(uint8_t*)0x7fff001fee15 = v8033;
    *(uint8_t*)0x7fff001fee14 = v8034;
    *(uint8_t*)0x7fff001fee13 = v8035;
    *(uint8_t*)0x7fff001fee12 = v8036;
    *(uint8_t*)0x7fff001fee11 = v8037;
    *(uint8_t*)0x7fff001fee0f = v8012;
    *(uint8_t*)0x7fff001fee0e = v8013;
    *(uint8_t*)0x7fff001fee0d = v8014;
    *(uint8_t*)0x7fff001fee0c = v8015;
    *(uint8_t*)0x7fff001fee0b = v8016;
    *(uint8_t*)0x7fff001fee0a = v8017;
    *(uint8_t*)0x7fff001fee09 = v8018;
    *(uint128_t*)0x7fff001fee08 = v8698;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t711;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee37 = v8061;
    *(uint8_t*)0x7fff001fee36 = v8062;
    *(uint8_t*)0x7fff001fee35 = v8063;
    *(uint8_t*)0x7fff001fee34 = v8064;
    *(uint8_t*)0x7fff001fee33 = v8065;
    *(uint8_t*)0x7fff001fee32 = v8066;
    *(uint8_t*)0x7fff001fee31 = v8067;
    *(uint8_t*)0x7fff001fee2f = v8042;
    *(uint8_t*)0x7fff001fee2e = v8043;
    *(uint8_t*)0x7fff001fee2d = v8044;
    *(uint8_t*)0x7fff001fee2c = v8045;
    *(uint8_t*)0x7fff001fee2b = v8046;
    *(uint8_t*)0x7fff001fee2a = v8047;
    *(uint8_t*)0x7fff001fee29 = v8048;
    *(uint128_t*)0x7fff001fee28 = v8775;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t712;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee57 = v8102;
    *(uint8_t*)0x7fff001fee56 = v8103;
    *(uint8_t*)0x7fff001fee55 = v8104;
    *(uint8_t*)0x7fff001fee54 = v8105;
    *(uint8_t*)0x7fff001fee53 = v8106;
    *(uint8_t*)0x7fff001fee52 = v8107;
    *(uint8_t*)0x7fff001fee51 = v8108;
    *(uint8_t*)0x7fff001fee4f = v8091;
    *(uint8_t*)0x7fff001fee4e = v8092;
    *(uint8_t*)0x7fff001fee4d = v8093;
    *(uint8_t*)0x7fff001fee4c = v8094;
    *(uint8_t*)0x7fff001fee4b = v8095;
    *(uint8_t*)0x7fff001fee4a = v8096;
    *(uint8_t*)0x7fff001fee49 = v8097;
    *(uint128_t*)0x7fff001fee48 = v8852;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t713;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee97 = v8208;
    *(uint8_t*)0x7fff001fee96 = v8209;
    *(uint8_t*)0x7fff001fee95 = v8210;
    *(uint8_t*)0x7fff001fee94 = v8211;
    *(uint8_t*)0x7fff001fee93 = v8212;
    *(uint8_t*)0x7fff001fee92 = v8213;
    *(uint8_t*)0x7fff001fee91 = v8214;
    *(uint8_t*)0x7fff001fee8f = v8170;
    *(uint8_t*)0x7fff001fee8e = v8171;
    *(uint8_t*)0x7fff001fee8d = v8172;
    *(uint8_t*)0x7fff001fee8c = v8173;
    *(uint8_t*)0x7fff001fee8b = v8174;
    *(uint8_t*)0x7fff001fee8a = v8175;
    *(uint8_t*)0x7fff001fee89 = v8176;
    *(uint128_t*)0x7fff001fee88 = v9005;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t714;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feef7 = v8398;
    *(uint8_t*)0x7fff001feef6 = v8399;
    *(uint8_t*)0x7fff001feef5 = v8400;
    *(uint8_t*)0x7fff001feef4 = v8401;
    *(uint8_t*)0x7fff001feef3 = v8402;
    *(uint8_t*)0x7fff001feef2 = v8403;
    *(uint8_t*)0x7fff001feef1 = v8404;
    *(uint8_t*)0x7fff001feeef = v8387;
    *(uint8_t*)0x7fff001feeee = v8388;
    *(uint8_t*)0x7fff001feeed = v8389;
    *(uint8_t*)0x7fff001feeec = v8390;
    *(uint8_t*)0x7fff001feeeb = v8391;
    *(uint8_t*)0x7fff001feeea = v8392;
    *(uint8_t*)0x7fff001feee9 = v8393;
    *(uint128_t*)0x7fff001feee8 = v9234;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t715;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef07 = v8420;
    *(uint8_t*)0x7fff001fef06 = v8421;
    *(uint8_t*)0x7fff001fef05 = v8422;
    *(uint8_t*)0x7fff001fef04 = v8423;
    *(uint8_t*)0x7fff001fef03 = v8424;
    *(uint8_t*)0x7fff001fef02 = v8425;
    *(uint8_t*)0x7fff001fef01 = v8426;
    *(uint8_t*)0x7fff001feeff = v8409;
    *(uint8_t*)0x7fff001feefe = v8410;
    *(uint8_t*)0x7fff001feefd = v8411;
    *(uint8_t*)0x7fff001feefc = v8412;
    *(uint8_t*)0x7fff001feefb = v8413;
    *(uint8_t*)0x7fff001feefa = v8414;
    *(uint8_t*)0x7fff001feef9 = v8415;
    *(uint128_t*)0x7fff001feef8 = v9273;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t716;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef27 = v8461;
    *(uint8_t*)0x7fff001fef26 = v8462;
    *(uint8_t*)0x7fff001fef25 = v8463;
    *(uint8_t*)0x7fff001fef24 = v8464;
    *(uint8_t*)0x7fff001fef23 = v8465;
    *(uint8_t*)0x7fff001fef22 = v8466;
    *(uint8_t*)0x7fff001fef21 = v8467;
    *(uint8_t*)0x7fff001fef1f = v8442;
    *(uint8_t*)0x7fff001fef1e = v8443;
    *(uint8_t*)0x7fff001fef1d = v8444;
    *(uint8_t*)0x7fff001fef1c = v8445;
    *(uint8_t*)0x7fff001fef1b = v8446;
    *(uint8_t*)0x7fff001fef1a = v8447;
    *(uint8_t*)0x7fff001fef19 = v8448;
    *(uint128_t*)0x7fff001fef18 = v9350;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t717;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef57 = v8521;
    *(uint8_t*)0x7fff001fef56 = v8522;
    *(uint8_t*)0x7fff001fef55 = v8523;
    *(uint8_t*)0x7fff001fef54 = v8524;
    *(uint8_t*)0x7fff001fef53 = v8525;
    *(uint8_t*)0x7fff001fef52 = v8526;
    *(uint8_t*)0x7fff001fef51 = v8527;
    *(uint8_t*)0x7fff001fef4f = v8502;
    *(uint8_t*)0x7fff001fef4e = v8503;
    *(uint8_t*)0x7fff001fef4d = v8504;
    *(uint8_t*)0x7fff001fef4c = v8505;
    *(uint8_t*)0x7fff001fef4b = v8506;
    *(uint8_t*)0x7fff001fef4a = v8507;
    *(uint8_t*)0x7fff001fef49 = v8508;
    *(uint128_t*)0x7fff001fef48 = v9465;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t718;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef67 = v8551;
    *(uint8_t*)0x7fff001fef66 = v8552;
    *(uint8_t*)0x7fff001fef65 = v8553;
    *(uint8_t*)0x7fff001fef64 = v8554;
    *(uint8_t*)0x7fff001fef63 = v8555;
    *(uint8_t*)0x7fff001fef62 = v8556;
    *(uint8_t*)0x7fff001fef61 = v8557;
    *(uint8_t*)0x7fff001fef5f = v8532;
    *(uint8_t*)0x7fff001fef5e = v8533;
    *(uint8_t*)0x7fff001fef5d = v8534;
    *(uint8_t*)0x7fff001fef5c = v8535;
    *(uint8_t*)0x7fff001fef5b = v8536;
    *(uint8_t*)0x7fff001fef5a = v8537;
    *(uint8_t*)0x7fff001fef59 = v8538;
    *(uint128_t*)0x7fff001fef58 = v9504;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t719;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef77 = v8562;
    *(uint8_t*)0x7fff001fef76 = v8563;
    *(uint8_t*)0x7fff001fef75 = v8564;
    *(uint8_t*)0x7fff001fef74 = v8565;
    *(uint8_t*)0x7fff001fef73 = v8566;
    *(uint8_t*)0x7fff001fef72 = v8567;
    *(uint8_t*)0x7fff001fef71 = v8568;
    *(uint8_t*)0x7fff001fef6f = v8543;
    *(uint8_t*)0x7fff001fef6e = v8544;
    *(uint8_t*)0x7fff001fef6d = v8545;
    *(uint8_t*)0x7fff001fef6c = v8546;
    *(uint8_t*)0x7fff001fef6b = v8547;
    *(uint8_t*)0x7fff001fef6a = v8548;
    *(uint8_t*)0x7fff001fef69 = v8549;
    *(uint128_t*)0x7fff001fef68 = v9543;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411bfa6e: mov qword ptr [rcx - 8], rdx
    *(uint8_t*)0x7fff001feff7 = t720;
    *(uint8_t*)0x7fff001feff6 = t721;
    *(uint8_t*)0x7fff001feff5 = t722;
    *(uint8_t*)0x7fff001feff4 = t723;
    *(uint8_t*)0x7fff001feff3 = t724;
    *(uint8_t*)0x7fff001feff2 = t725;
    *(uint8_t*)0x7fff001feff1 = t726;
    *(uint64_t*)0x7fff001feff0 = v9681;

    // 0x1411bfa7e: mov qword ptr [rax + 0x373f55], rdx
    *(uint64_t*)0x140377d18 = v9704;

    // 0x1411bfa85: mov qword ptr [r12 + 0x28], rsi
    *(uint8_t*)0x7fff001fee37 = t727;
    *(uint8_t*)0x7fff001fee36 = t728;
    *(uint8_t*)0x7fff001fee35 = t729;
    *(uint8_t*)0x7fff001fee34 = t730;
    *(uint8_t*)0x7fff001fee33 = t731;
    *(uint8_t*)0x7fff001fee32 = t732;
    *(uint8_t*)0x7fff001fee31 = t733;
    *(uint64_t*)0x7fff001fee30 = v9685;

    // 0x1411bfa8e: mov qword ptr [r12 + 0xa0], rcx
    *(uint64_t*)0x7fff001feea8 = v9739;

    // 0x1401494c8: push rbp
    *(uint8_t*)0x7fff001fedf7 = t682;
    *(uint8_t*)0x7fff001fedf6 = t683;
    *(uint8_t*)0x7fff001fedf5 = t684;
    *(uint8_t*)0x7fff001fedf4 = t685;
    *(uint8_t*)0x7fff001fedf3 = t686;
    *(uint8_t*)0x7fff001fedf2 = t687;
    *(uint8_t*)0x7fff001fedf1 = t688;
    *(uint64_t*)0x7fff001fedf0 = v7960;

    // 0x1401494d9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001feddf = t734;
    *(uint8_t*)0x7fff001fedde = t735;
    *(uint8_t*)0x7fff001feddd = t736;
    *(uint8_t*)0x7fff001feddc = t737;
    *(uint8_t*)0x7fff001feddb = t738;
    *(uint8_t*)0x7fff001fedda = t739;
    *(uint8_t*)0x7fff001fedd9 = t740;
    *(uint64_t*)0x7fff001fedd8 = v9803;

    // 0x1401494e5: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fede0 = v9816;

    // 0x1401494f1: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fedc0 = v9829;

    // 0x1401494fd: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fedcf = t741;
    *(uint8_t*)0x7fff001fedce = t742;
    *(uint8_t*)0x7fff001fedcd = t743;
    *(uint8_t*)0x7fff001fedcc = t744;
    *(uint8_t*)0x7fff001fedcb = t745;
    *(uint8_t*)0x7fff001fedca = t746;
    *(uint8_t*)0x7fff001fedc9 = t747;
    *(uint64_t*)0x7fff001fedc8 = v9842;

    // 0x140149511: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fedd7 = t748;
    *(uint8_t*)0x7fff001fedd6 = t749;
    *(uint8_t*)0x7fff001fedd5 = t750;
    *(uint8_t*)0x7fff001fedd4 = t751;
    *(uint8_t*)0x7fff001fedd3 = t752;
    *(uint8_t*)0x7fff001fedd2 = t753;
    *(uint8_t*)0x7fff001fedd1 = t754;
    *(uint64_t*)0x7fff001fedd0 = v9857;

    // 0x140149518: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14014952c: test cx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149555: test cl, 1
    *(bytes<0>*)<sym> = 0x1;

    // 0x1401495bc: cmp r13, 1
    *(bytes<0>*)<sym> = 0x7;

    // 0x1401495fa: test r15b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149628: test byte ptr [rbp - 8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149652: test r13b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149671: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fee37 = t755;
    *(uint8_t*)0x7fff001fee36 = t756;
    *(uint8_t*)0x7fff001fee35 = t757;
    *(uint8_t*)0x7fff001fee34 = t758;
    *(uint8_t*)0x7fff001fee33 = t759;
    *(uint8_t*)0x7fff001fee32 = t760;
    *(uint8_t*)0x7fff001fee31 = t761;
    *(uint64_t*)0x7fff001fee30 = v10150;

    // 0x140149676: mov qword ptr [r12 + 0xe0], rcx
    *(uint8_t*)0x7fff001feeef = t762;
    *(uint8_t*)0x7fff001feeee = t763;
    *(uint8_t*)0x7fff001feeed = t764;
    *(uint8_t*)0x7fff001feeec = t765;
    *(uint8_t*)0x7fff001feeeb = t766;
    *(uint8_t*)0x7fff001feeea = t767;
    *(uint8_t*)0x7fff001feee9 = t768;
    *(uint64_t*)0x7fff001feee8 = v10168;

    // 0x14014967e: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001feef0 = v10159;

    // 0x140149686: mov qword ptr [r12 + 0x148], r15
    *(uint8_t*)0x7fff001fef57 = t769;
    *(uint8_t*)0x7fff001fef56 = t770;
    *(uint8_t*)0x7fff001fef55 = t771;
    *(uint8_t*)0x7fff001fef54 = t772;
    *(uint8_t*)0x7fff001fef53 = t773;
    *(uint8_t*)0x7fff001fef52 = t774;
    *(uint8_t*)0x7fff001fef51 = t775;
    *(uint64_t*)0x7fff001fef50 = v10172;

    // 0x14014968e: mov qword ptr [r12 + 0x168], r14
    *(uint64_t*)0x7fff001fef70 = v10017;

    // 0x140149696: mov qword ptr [r12 + 0x190], rdx
    *(uint64_t*)0x7fff001fef98 = v10218;

    // 0x1401496aa: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefa8 = v10176;

    // 0x1401494c8: push rbp
    *(uint8_t*)0x7fff001fedf7 = t776;
    *(uint8_t*)0x7fff001fedf6 = t777;
    *(uint8_t*)0x7fff001fedf5 = t778;
    *(uint8_t*)0x7fff001fedf4 = t779;
    *(uint8_t*)0x7fff001fedf3 = t780;
    *(uint8_t*)0x7fff001fedf2 = t781;
    *(uint8_t*)0x7fff001fedf1 = t782;
    *(uint64_t*)0x7fff001fedf0 = v10318;

    // 0x1401494d9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001feddf = t783;
    *(uint8_t*)0x7fff001fedde = t784;
    *(uint8_t*)0x7fff001feddd = t785;
    *(uint8_t*)0x7fff001feddc = t786;
    *(uint8_t*)0x7fff001feddb = t787;
    *(uint8_t*)0x7fff001fedda = t788;
    *(uint8_t*)0x7fff001fedd9 = t789;
    *(uint64_t*)0x7fff001fedd8 = v10347;

    // 0x1401494e5: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fede0 = v10360;

    // 0x1401494f1: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fedc0 = v10373;

    // 0x1401494fd: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fedcf = t790;
    *(uint8_t*)0x7fff001fedce = t791;
    *(uint8_t*)0x7fff001fedcd = t792;
    *(uint8_t*)0x7fff001fedcc = t793;
    *(uint8_t*)0x7fff001fedcb = t794;
    *(uint8_t*)0x7fff001fedca = t795;
    *(uint8_t*)0x7fff001fedc9 = t796;
    *(uint64_t*)0x7fff001fedc8 = v10386;

    // 0x140149511: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fedd7 = t797;
    *(uint8_t*)0x7fff001fedd6 = t798;
    *(uint8_t*)0x7fff001fedd5 = t799;
    *(uint8_t*)0x7fff001fedd4 = t800;
    *(uint8_t*)0x7fff001fedd3 = t801;
    *(uint8_t*)0x7fff001fedd2 = t802;
    *(uint8_t*)0x7fff001fedd1 = t803;
    *(uint64_t*)0x7fff001fedd0 = v10401;

    // 0x140149518: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14014952c: test cx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149555: test cl, 1
    *(bytes<0>*)<sym> = 0x1;

    // 0x1401495bc: cmp r13, 1
    *(bytes<0>*)<sym> = 0x6;

    // 0x1401495fa: test r15b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149628: test byte ptr [rbp - 8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149652: test r13b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149671: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fee37 = t804;
    *(uint8_t*)0x7fff001fee36 = t805;
    *(uint8_t*)0x7fff001fee35 = t806;
    *(uint8_t*)0x7fff001fee34 = t807;
    *(uint8_t*)0x7fff001fee33 = t808;
    *(uint8_t*)0x7fff001fee32 = t809;
    *(uint8_t*)0x7fff001fee31 = t810;
    *(uint64_t*)0x7fff001fee30 = v10694;

    // 0x140149676: mov qword ptr [r12 + 0xe0], rcx
    *(uint8_t*)0x7fff001feeef = t811;
    *(uint8_t*)0x7fff001feeee = t812;
    *(uint8_t*)0x7fff001feeed = t813;
    *(uint8_t*)0x7fff001feeec = t814;
    *(uint8_t*)0x7fff001feeeb = t815;
    *(uint8_t*)0x7fff001feeea = t816;
    *(uint8_t*)0x7fff001feee9 = t817;
    *(uint64_t*)0x7fff001feee8 = v10712;

    // 0x14014967e: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001feef0 = v10703;

    // 0x140149686: mov qword ptr [r12 + 0x148], r15
    *(uint8_t*)0x7fff001fef57 = t818;
    *(uint8_t*)0x7fff001fef56 = t819;
    *(uint8_t*)0x7fff001fef55 = t820;
    *(uint8_t*)0x7fff001fef54 = t821;
    *(uint8_t*)0x7fff001fef53 = t822;
    *(uint8_t*)0x7fff001fef52 = t823;
    *(uint8_t*)0x7fff001fef51 = t824;
    *(uint64_t*)0x7fff001fef50 = v10716;

    // 0x14014968e: mov qword ptr [r12 + 0x168], r14
    *(uint64_t*)0x7fff001fef70 = v10561;

    // 0x140149696: mov qword ptr [r12 + 0x190], rdx
    *(uint64_t*)0x7fff001fef98 = v10762;

    // 0x1401496aa: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefa8 = v10720;

    // 0x1401494c8: push rbp
    *(uint8_t*)0x7fff001fedf7 = t825;
    *(uint8_t*)0x7fff001fedf6 = t826;
    *(uint8_t*)0x7fff001fedf5 = t827;
    *(uint8_t*)0x7fff001fedf4 = t828;
    *(uint8_t*)0x7fff001fedf3 = t829;
    *(uint8_t*)0x7fff001fedf2 = t830;
    *(uint8_t*)0x7fff001fedf1 = t831;
    *(uint64_t*)0x7fff001fedf0 = v10862;

    // 0x1401494d9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001feddf = t832;
    *(uint8_t*)0x7fff001fedde = t833;
    *(uint8_t*)0x7fff001feddd = t834;
    *(uint8_t*)0x7fff001feddc = t835;
    *(uint8_t*)0x7fff001feddb = t836;
    *(uint8_t*)0x7fff001fedda = t837;
    *(uint8_t*)0x7fff001fedd9 = t838;
    *(uint64_t*)0x7fff001fedd8 = v10891;

    // 0x1401494e5: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fede0 = v10904;

    // 0x1401494f1: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fedc0 = v10917;

    // 0x1401494fd: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fedcf = t839;
    *(uint8_t*)0x7fff001fedce = t840;
    *(uint8_t*)0x7fff001fedcd = t841;
    *(uint8_t*)0x7fff001fedcc = t842;
    *(uint8_t*)0x7fff001fedcb = t843;
    *(uint8_t*)0x7fff001fedca = t844;
    *(uint8_t*)0x7fff001fedc9 = t845;
    *(uint64_t*)0x7fff001fedc8 = v10930;

    // 0x140149511: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fedd7 = t846;
    *(uint8_t*)0x7fff001fedd6 = t847;
    *(uint8_t*)0x7fff001fedd5 = t848;
    *(uint8_t*)0x7fff001fedd4 = t849;
    *(uint8_t*)0x7fff001fedd3 = t850;
    *(uint8_t*)0x7fff001fedd2 = t851;
    *(uint8_t*)0x7fff001fedd1 = t852;
    *(uint64_t*)0x7fff001fedd0 = v10945;

    // 0x140149518: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14014952c: test cx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149555: test cl, 1
    *(bytes<0>*)<sym> = 0x1;

    // 0x1401495bc: cmp r13, 1
    *(bytes<0>*)<sym> = 0x5;

    // 0x1401495fa: test r15b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149628: test byte ptr [rbp - 8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149652: test r13b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149671: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fee37 = t853;
    *(uint8_t*)0x7fff001fee36 = t854;
    *(uint8_t*)0x7fff001fee35 = t855;
    *(uint8_t*)0x7fff001fee34 = t856;
    *(uint8_t*)0x7fff001fee33 = t857;
    *(uint8_t*)0x7fff001fee32 = t858;
    *(uint8_t*)0x7fff001fee31 = t859;
    *(uint64_t*)0x7fff001fee30 = v11238;

    // 0x140149676: mov qword ptr [r12 + 0xe0], rcx
    *(uint8_t*)0x7fff001feeef = t860;
    *(uint8_t*)0x7fff001feeee = t861;
    *(uint8_t*)0x7fff001feeed = t862;
    *(uint8_t*)0x7fff001feeec = t863;
    *(uint8_t*)0x7fff001feeeb = t864;
    *(uint8_t*)0x7fff001feeea = t865;
    *(uint8_t*)0x7fff001feee9 = t866;
    *(uint64_t*)0x7fff001feee8 = v11256;

    // 0x14014967e: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001feef0 = v11247;

    // 0x140149686: mov qword ptr [r12 + 0x148], r15
    *(uint8_t*)0x7fff001fef57 = t867;
    *(uint8_t*)0x7fff001fef56 = t868;
    *(uint8_t*)0x7fff001fef55 = t869;
    *(uint8_t*)0x7fff001fef54 = t870;
    *(uint8_t*)0x7fff001fef53 = t871;
    *(uint8_t*)0x7fff001fef52 = t872;
    *(uint8_t*)0x7fff001fef51 = t873;
    *(uint64_t*)0x7fff001fef50 = v11260;

    // 0x14014968e: mov qword ptr [r12 + 0x168], r14
    *(uint64_t*)0x7fff001fef70 = v11105;

    // 0x140149696: mov qword ptr [r12 + 0x190], rdx
    *(uint64_t*)0x7fff001fef98 = v11306;

    // 0x1401496aa: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefa8 = v11264;

    // 0x1401494c8: push rbp
    *(uint8_t*)0x7fff001fedf7 = t874;
    *(uint8_t*)0x7fff001fedf6 = t875;
    *(uint8_t*)0x7fff001fedf5 = t876;
    *(uint8_t*)0x7fff001fedf4 = t877;
    *(uint8_t*)0x7fff001fedf3 = t878;
    *(uint8_t*)0x7fff001fedf2 = t879;
    *(uint8_t*)0x7fff001fedf1 = t880;
    *(uint64_t*)0x7fff001fedf0 = v11406;

    // 0x1401494d9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001feddf = t881;
    *(uint8_t*)0x7fff001fedde = t882;
    *(uint8_t*)0x7fff001feddd = t883;
    *(uint8_t*)0x7fff001feddc = t884;
    *(uint8_t*)0x7fff001feddb = t885;
    *(uint8_t*)0x7fff001fedda = t886;
    *(uint8_t*)0x7fff001fedd9 = t887;
    *(uint64_t*)0x7fff001fedd8 = v11435;

    // 0x1401494e5: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fede0 = v11448;

    // 0x1401494f1: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fedc0 = v11461;

    // 0x1401494fd: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fedcf = t888;
    *(uint8_t*)0x7fff001fedce = t889;
    *(uint8_t*)0x7fff001fedcd = t890;
    *(uint8_t*)0x7fff001fedcc = t891;
    *(uint8_t*)0x7fff001fedcb = t892;
    *(uint8_t*)0x7fff001fedca = t893;
    *(uint8_t*)0x7fff001fedc9 = t894;
    *(uint64_t*)0x7fff001fedc8 = v11474;

    // 0x140149511: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fedd7 = t895;
    *(uint8_t*)0x7fff001fedd6 = t896;
    *(uint8_t*)0x7fff001fedd5 = t897;
    *(uint8_t*)0x7fff001fedd4 = t898;
    *(uint8_t*)0x7fff001fedd3 = t899;
    *(uint8_t*)0x7fff001fedd2 = t900;
    *(uint8_t*)0x7fff001fedd1 = t901;
    *(uint64_t*)0x7fff001fedd0 = v11489;

    // 0x140149518: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14014952c: test cx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149555: test cl, 1
    *(bytes<0>*)<sym> = 0x1;

    // 0x1401495bc: cmp r13, 1
    *(bytes<0>*)<sym> = 0x4;

    // 0x1401495fa: test r15b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149628: test byte ptr [rbp - 8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149652: test r13b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149671: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fee37 = t902;
    *(uint8_t*)0x7fff001fee36 = t903;
    *(uint8_t*)0x7fff001fee35 = t904;
    *(uint8_t*)0x7fff001fee34 = t905;
    *(uint8_t*)0x7fff001fee33 = t906;
    *(uint8_t*)0x7fff001fee32 = t907;
    *(uint8_t*)0x7fff001fee31 = t908;
    *(uint64_t*)0x7fff001fee30 = v11782;

    // 0x140149676: mov qword ptr [r12 + 0xe0], rcx
    *(uint8_t*)0x7fff001feeef = t909;
    *(uint8_t*)0x7fff001feeee = t910;
    *(uint8_t*)0x7fff001feeed = t911;
    *(uint8_t*)0x7fff001feeec = t912;
    *(uint8_t*)0x7fff001feeeb = t913;
    *(uint8_t*)0x7fff001feeea = t914;
    *(uint8_t*)0x7fff001feee9 = t915;
    *(uint64_t*)0x7fff001feee8 = v11800;

    // 0x14014967e: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001feef0 = v11791;

    // 0x140149686: mov qword ptr [r12 + 0x148], r15
    *(uint8_t*)0x7fff001fef57 = t916;
    *(uint8_t*)0x7fff001fef56 = t917;
    *(uint8_t*)0x7fff001fef55 = t918;
    *(uint8_t*)0x7fff001fef54 = t919;
    *(uint8_t*)0x7fff001fef53 = t920;
    *(uint8_t*)0x7fff001fef52 = t921;
    *(uint8_t*)0x7fff001fef51 = t922;
    *(uint64_t*)0x7fff001fef50 = v11804;

    // 0x14014968e: mov qword ptr [r12 + 0x168], r14
    *(uint64_t*)0x7fff001fef70 = v11649;

    // 0x140149696: mov qword ptr [r12 + 0x190], rdx
    *(uint64_t*)0x7fff001fef98 = v11850;

    // 0x1401496aa: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefa8 = v11808;

    // 0x1401494c8: push rbp
    *(uint8_t*)0x7fff001fedf7 = t923;
    *(uint8_t*)0x7fff001fedf6 = t924;
    *(uint8_t*)0x7fff001fedf5 = t925;
    *(uint8_t*)0x7fff001fedf4 = t926;
    *(uint8_t*)0x7fff001fedf3 = t927;
    *(uint8_t*)0x7fff001fedf2 = t928;
    *(uint8_t*)0x7fff001fedf1 = t929;
    *(uint64_t*)0x7fff001fedf0 = v11950;

    // 0x1401494d9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001feddf = t930;
    *(uint8_t*)0x7fff001fedde = t931;
    *(uint8_t*)0x7fff001feddd = t932;
    *(uint8_t*)0x7fff001feddc = t933;
    *(uint8_t*)0x7fff001feddb = t934;
    *(uint8_t*)0x7fff001fedda = t935;
    *(uint8_t*)0x7fff001fedd9 = t936;
    *(uint64_t*)0x7fff001fedd8 = v11979;

    // 0x1401494e5: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fede0 = v11992;

    // 0x1401494f1: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fedc0 = v12005;

    // 0x1401494fd: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fedcf = t937;
    *(uint8_t*)0x7fff001fedce = t938;
    *(uint8_t*)0x7fff001fedcd = t939;
    *(uint8_t*)0x7fff001fedcc = t940;
    *(uint8_t*)0x7fff001fedcb = t941;
    *(uint8_t*)0x7fff001fedca = t942;
    *(uint8_t*)0x7fff001fedc9 = t943;
    *(uint64_t*)0x7fff001fedc8 = v12018;

    // 0x140149511: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fedd7 = t944;
    *(uint8_t*)0x7fff001fedd6 = t945;
    *(uint8_t*)0x7fff001fedd5 = t946;
    *(uint8_t*)0x7fff001fedd4 = t947;
    *(uint8_t*)0x7fff001fedd3 = t948;
    *(uint8_t*)0x7fff001fedd2 = t949;
    *(uint8_t*)0x7fff001fedd1 = t950;
    *(uint64_t*)0x7fff001fedd0 = v12033;

    // 0x140149518: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14014952c: test cx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149555: test cl, 1
    *(bytes<0>*)<sym> = 0x1;

    // 0x1401495bc: cmp r13, 1
    *(bytes<0>*)<sym> = 0x3;

    // 0x1401495fa: test r15b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149628: test byte ptr [rbp - 8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149652: test r13b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149671: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fee37 = t951;
    *(uint8_t*)0x7fff001fee36 = t952;
    *(uint8_t*)0x7fff001fee35 = t953;
    *(uint8_t*)0x7fff001fee34 = t954;
    *(uint8_t*)0x7fff001fee33 = t955;
    *(uint8_t*)0x7fff001fee32 = t956;
    *(uint8_t*)0x7fff001fee31 = t957;
    *(uint64_t*)0x7fff001fee30 = v12326;

    // 0x140149676: mov qword ptr [r12 + 0xe0], rcx
    *(uint8_t*)0x7fff001feeef = t958;
    *(uint8_t*)0x7fff001feeee = t959;
    *(uint8_t*)0x7fff001feeed = t960;
    *(uint8_t*)0x7fff001feeec = t961;
    *(uint8_t*)0x7fff001feeeb = t962;
    *(uint8_t*)0x7fff001feeea = t963;
    *(uint8_t*)0x7fff001feee9 = t964;
    *(uint64_t*)0x7fff001feee8 = v12344;

    // 0x14014967e: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001feef0 = v12335;

    // 0x140149686: mov qword ptr [r12 + 0x148], r15
    *(uint8_t*)0x7fff001fef57 = t965;
    *(uint8_t*)0x7fff001fef56 = t966;
    *(uint8_t*)0x7fff001fef55 = t967;
    *(uint8_t*)0x7fff001fef54 = t968;
    *(uint8_t*)0x7fff001fef53 = t969;
    *(uint8_t*)0x7fff001fef52 = t970;
    *(uint8_t*)0x7fff001fef51 = t971;
    *(uint64_t*)0x7fff001fef50 = v12348;

    // 0x14014968e: mov qword ptr [r12 + 0x168], r14
    *(uint64_t*)0x7fff001fef70 = v12193;

    // 0x140149696: mov qword ptr [r12 + 0x190], rdx
    *(uint64_t*)0x7fff001fef98 = v12394;

    // 0x1401496aa: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefa8 = v12352;

    // 0x1401494c8: push rbp
    *(uint8_t*)0x7fff001fedf7 = t972;
    *(uint8_t*)0x7fff001fedf6 = t973;
    *(uint8_t*)0x7fff001fedf5 = t974;
    *(uint8_t*)0x7fff001fedf4 = t975;
    *(uint8_t*)0x7fff001fedf3 = t976;
    *(uint8_t*)0x7fff001fedf2 = t977;
    *(uint8_t*)0x7fff001fedf1 = t978;
    *(uint64_t*)0x7fff001fedf0 = v12494;

    // 0x1401494d9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001feddf = t979;
    *(uint8_t*)0x7fff001fedde = t980;
    *(uint8_t*)0x7fff001feddd = t981;
    *(uint8_t*)0x7fff001feddc = t982;
    *(uint8_t*)0x7fff001feddb = t983;
    *(uint8_t*)0x7fff001fedda = t984;
    *(uint8_t*)0x7fff001fedd9 = t985;
    *(uint64_t*)0x7fff001fedd8 = v12523;

    // 0x1401494e5: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fede0 = v12536;

    // 0x1401494f1: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fedc0 = v12549;

    // 0x1401494fd: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fedcf = t986;
    *(uint8_t*)0x7fff001fedce = t987;
    *(uint8_t*)0x7fff001fedcd = t988;
    *(uint8_t*)0x7fff001fedcc = t989;
    *(uint8_t*)0x7fff001fedcb = t990;
    *(uint8_t*)0x7fff001fedca = t991;
    *(uint8_t*)0x7fff001fedc9 = t992;
    *(uint64_t*)0x7fff001fedc8 = v12562;

    // 0x140149511: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fedd7 = t993;
    *(uint8_t*)0x7fff001fedd6 = t994;
    *(uint8_t*)0x7fff001fedd5 = t995;
    *(uint8_t*)0x7fff001fedd4 = t996;
    *(uint8_t*)0x7fff001fedd3 = t997;
    *(uint8_t*)0x7fff001fedd2 = t998;
    *(uint8_t*)0x7fff001fedd1 = t999;
    *(uint64_t*)0x7fff001fedd0 = v12577;

    // 0x140149518: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14014952c: test cx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149555: test cl, 1
    *(bytes<0>*)<sym> = 0x1;

    // 0x1401495bc: cmp r13, 1
    *(bytes<0>*)<sym> = 0x2;

    // 0x1401495fa: test r15b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149628: test byte ptr [rbp - 8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149652: test r13b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149671: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fee37 = t1000;
    *(uint8_t*)0x7fff001fee36 = t1001;
    *(uint8_t*)0x7fff001fee35 = t1002;
    *(uint8_t*)0x7fff001fee34 = t1003;
    *(uint8_t*)0x7fff001fee33 = t1004;
    *(uint8_t*)0x7fff001fee32 = t1005;
    *(uint8_t*)0x7fff001fee31 = t1006;
    *(uint64_t*)0x7fff001fee30 = v12870;

    // 0x140149676: mov qword ptr [r12 + 0xe0], rcx
    *(uint8_t*)0x7fff001feeef = t1007;
    *(uint8_t*)0x7fff001feeee = t1008;
    *(uint8_t*)0x7fff001feeed = t1009;
    *(uint8_t*)0x7fff001feeec = t1010;
    *(uint8_t*)0x7fff001feeeb = t1011;
    *(uint8_t*)0x7fff001feeea = t1012;
    *(uint8_t*)0x7fff001feee9 = t1013;
    *(uint64_t*)0x7fff001feee8 = v12888;

    // 0x14014967e: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001feef0 = v12879;

    // 0x140149686: mov qword ptr [r12 + 0x148], r15
    *(uint8_t*)0x7fff001fef57 = t1014;
    *(uint8_t*)0x7fff001fef56 = t1015;
    *(uint8_t*)0x7fff001fef55 = t1016;
    *(uint8_t*)0x7fff001fef54 = t1017;
    *(uint8_t*)0x7fff001fef53 = t1018;
    *(uint8_t*)0x7fff001fef52 = t1019;
    *(uint8_t*)0x7fff001fef51 = t1020;
    *(uint64_t*)0x7fff001fef50 = v12892;

    // 0x14014968e: mov qword ptr [r12 + 0x168], r14
    *(uint64_t*)0x7fff001fef70 = v12737;

    // 0x140149696: mov qword ptr [r12 + 0x190], rdx
    *(uint64_t*)0x7fff001fef98 = v12938;

    // 0x1401496aa: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefa8 = v12896;

    // 0x1401494c8: push rbp
    *(uint8_t*)0x7fff001fedf7 = t1021;
    *(uint8_t*)0x7fff001fedf6 = t1022;
    *(uint8_t*)0x7fff001fedf5 = t1023;
    *(uint8_t*)0x7fff001fedf4 = t1024;
    *(uint8_t*)0x7fff001fedf3 = t1025;
    *(uint8_t*)0x7fff001fedf2 = t1026;
    *(uint8_t*)0x7fff001fedf1 = t1027;
    *(uint64_t*)0x7fff001fedf0 = v13038;

    // 0x1401494d9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001feddf = t1028;
    *(uint8_t*)0x7fff001fedde = t1029;
    *(uint8_t*)0x7fff001feddd = t1030;
    *(uint8_t*)0x7fff001feddc = t1031;
    *(uint8_t*)0x7fff001feddb = t1032;
    *(uint8_t*)0x7fff001fedda = t1033;
    *(uint8_t*)0x7fff001fedd9 = t1034;
    *(uint64_t*)0x7fff001fedd8 = v13067;

    // 0x1401494e5: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fede0 = v13080;

    // 0x1401494f1: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fedc0 = v13093;

    // 0x1401494fd: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fedcf = t1035;
    *(uint8_t*)0x7fff001fedce = t1036;
    *(uint8_t*)0x7fff001fedcd = t1037;
    *(uint8_t*)0x7fff001fedcc = t1038;
    *(uint8_t*)0x7fff001fedcb = t1039;
    *(uint8_t*)0x7fff001fedca = t1040;
    *(uint8_t*)0x7fff001fedc9 = t1041;
    *(uint64_t*)0x7fff001fedc8 = v13106;

    // 0x140149511: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fedd7 = t1042;
    *(uint8_t*)0x7fff001fedd6 = t1043;
    *(uint8_t*)0x7fff001fedd5 = t1044;
    *(uint8_t*)0x7fff001fedd4 = t1045;
    *(uint8_t*)0x7fff001fedd3 = t1046;
    *(uint8_t*)0x7fff001fedd2 = t1047;
    *(uint8_t*)0x7fff001fedd1 = t1048;
    *(uint64_t*)0x7fff001fedd0 = v13121;

    // 0x140149518: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14014952c: test cx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149555: test cl, 1
    *(bytes<0>*)<sym> = 0x1;

    // 0x1401495bc: cmp r13, 1
    *(bytes<0>*)<sym> = 0x1;

    // 0x1401495fa: test r15b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149628: test byte ptr [rbp - 8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149652: test r13b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149671: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fee37 = t1049;
    *(uint8_t*)0x7fff001fee36 = t1050;
    *(uint8_t*)0x7fff001fee35 = t1051;
    *(uint8_t*)0x7fff001fee34 = t1052;
    *(uint8_t*)0x7fff001fee33 = t1053;
    *(uint8_t*)0x7fff001fee32 = t1054;
    *(uint8_t*)0x7fff001fee31 = t1055;
    *(uint64_t*)0x7fff001fee30 = v13414;

    // 0x140149676: mov qword ptr [r12 + 0xe0], rcx
    *(uint8_t*)0x7fff001feeef = t1056;
    *(uint8_t*)0x7fff001feeee = t1057;
    *(uint8_t*)0x7fff001feeed = t1058;
    *(uint8_t*)0x7fff001feeec = t1059;
    *(uint8_t*)0x7fff001feeeb = t1060;
    *(uint8_t*)0x7fff001feeea = t1061;
    *(uint8_t*)0x7fff001feee9 = t1062;
    *(uint64_t*)0x7fff001feee8 = v13432;

    // 0x14014967e: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001feef0 = v13423;

    // 0x140149686: mov qword ptr [r12 + 0x148], r15
    *(uint8_t*)0x7fff001fef57 = t1063;
    *(uint8_t*)0x7fff001fef56 = t1064;
    *(uint8_t*)0x7fff001fef55 = t1065;
    *(uint8_t*)0x7fff001fef54 = t1066;
    *(uint8_t*)0x7fff001fef53 = t1067;
    *(uint8_t*)0x7fff001fef52 = t1068;
    *(uint8_t*)0x7fff001fef51 = t1069;
    *(uint64_t*)0x7fff001fef50 = v13436;

    // 0x14014968e: mov qword ptr [r12 + 0x168], r14
    *(uint64_t*)0x7fff001fef70 = v13281;

    // 0x140149696: mov qword ptr [r12 + 0x190], rdx
    *(uint64_t*)0x7fff001fef98 = v13482;

    // 0x1401496aa: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefa8 = v13440;

    // 0x1401494c8: push rbp
    *(uint8_t*)0x7fff001fedf7 = t1070;
    *(uint8_t*)0x7fff001fedf6 = t1071;
    *(uint8_t*)0x7fff001fedf5 = t1072;
    *(uint8_t*)0x7fff001fedf4 = t1073;
    *(uint8_t*)0x7fff001fedf3 = t1074;
    *(uint8_t*)0x7fff001fedf2 = t1075;
    *(uint8_t*)0x7fff001fedf1 = t1076;
    *(uint64_t*)0x7fff001fedf0 = v13582;

    // 0x1401494d9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001feddf = t1077;
    *(uint8_t*)0x7fff001fedde = t1078;
    *(uint8_t*)0x7fff001feddd = t1079;
    *(uint8_t*)0x7fff001feddc = t1080;
    *(uint8_t*)0x7fff001feddb = t1081;
    *(uint8_t*)0x7fff001fedda = t1082;
    *(uint8_t*)0x7fff001fedd9 = t1083;
    *(uint64_t*)0x7fff001fedd8 = v13611;

    // 0x1401494e5: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fede0 = v13624;

    // 0x1401494f1: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fedc0 = v13637;

    // 0x1401494fd: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fedcf = t1084;
    *(uint8_t*)0x7fff001fedce = t1085;
    *(uint8_t*)0x7fff001fedcd = t1086;
    *(uint8_t*)0x7fff001fedcc = t1087;
    *(uint8_t*)0x7fff001fedcb = t1088;
    *(uint8_t*)0x7fff001fedca = t1089;
    *(uint8_t*)0x7fff001fedc9 = t1090;
    *(uint64_t*)0x7fff001fedc8 = v13650;

    // 0x140149511: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fedd7 = t1091;
    *(uint8_t*)0x7fff001fedd6 = t1092;
    *(uint8_t*)0x7fff001fedd5 = t1093;
    *(uint8_t*)0x7fff001fedd4 = t1094;
    *(uint8_t*)0x7fff001fedd3 = t1095;
    *(uint8_t*)0x7fff001fedd2 = t1096;
    *(uint8_t*)0x7fff001fedd1 = t1097;
    *(uint64_t*)0x7fff001fedd0 = v13665;

    // 0x140149518: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14014952c: test cx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149555: test cl, 1
    *(bytes<0>*)<sym> = 0x1;

    // 0x1401495bc: cmp r13, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401495fa: test r15b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14014960c: mov word ptr [r9], 0xffff
    *(uint8_t*)0x7fff001ff03e = 0xff;
    *(uint8_t*)0x7fff001ff03d = 0xff;
    *(uint16_t*)0x7fff001ff03d = 0xffff;

    // 0x14014961e: mov dword ptr [rdi], 0xffffffff
    *(uint8_t*)0x7fff001ff03c = 0xff;
    *(uint8_t*)0x7fff001ff03b = 0xff;
    *(uint8_t*)0x7fff001ff03a = 0xff;
    *(uint8_t*)0x7fff001ff039 = 0xff;
    *(uint32_t*)0x7fff001ff039 = 0xffffffff;

    // 0x140149628: test byte ptr [rbp - 8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149652: test r13b, r13b
    *(bytes<0>*)<sym> = 0x1;

    // 0x140149661: mov byte ptr [rsi], dl
    *(uint8_t*)0x7fff001ff03f = 0x80;

    // 0x140149671: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fee37 = t1098;
    *(uint8_t*)0x7fff001fee36 = t1099;
    *(uint8_t*)0x7fff001fee35 = t1100;
    *(uint8_t*)0x7fff001fee34 = t1101;
    *(uint8_t*)0x7fff001fee33 = t1102;
    *(uint8_t*)0x7fff001fee32 = t1103;
    *(uint8_t*)0x7fff001fee31 = t1104;
    *(uint64_t*)0x7fff001fee30 = v13958;

    // 0x140149676: mov qword ptr [r12 + 0xe0], rcx
    *(uint8_t*)0x7fff001feeef = t1105;
    *(uint8_t*)0x7fff001feeee = t1106;
    *(uint8_t*)0x7fff001feeed = t1107;
    *(uint8_t*)0x7fff001feeec = t1108;
    *(uint8_t*)0x7fff001feeeb = t1109;
    *(uint8_t*)0x7fff001feeea = t1110;
    *(uint8_t*)0x7fff001feee9 = t1111;
    *(uint64_t*)0x7fff001feee8 = v13976;

    // 0x14014967e: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001feef0 = v13967;

    // 0x140149686: mov qword ptr [r12 + 0x148], r15
    *(uint8_t*)0x7fff001fef57 = t1112;
    *(uint8_t*)0x7fff001fef56 = t1113;
    *(uint8_t*)0x7fff001fef55 = t1114;
    *(uint8_t*)0x7fff001fef54 = t1115;
    *(uint8_t*)0x7fff001fef53 = t1116;
    *(uint8_t*)0x7fff001fef52 = t1117;
    *(uint8_t*)0x7fff001fef51 = t1118;
    *(uint64_t*)0x7fff001fef50 = v13980;

    // 0x14014968e: mov qword ptr [r12 + 0x168], r14
    *(uint64_t*)0x7fff001fef70 = v13825;

    // 0x140149696: mov qword ptr [r12 + 0x190], rdx
    *(uint8_t*)0x7fff001fef9f = t1119;
    *(uint8_t*)0x7fff001fef9e = t1120;
    *(uint8_t*)0x7fff001fef9d = t1121;
    *(uint8_t*)0x7fff001fef9c = t1122;
    *(uint8_t*)0x7fff001fef9b = t1123;
    *(uint8_t*)0x7fff001fef9a = t1124;
    *(uint8_t*)0x7fff001fef99 = t1125;
    *(uint64_t*)0x7fff001fef98 = v14026;

    // 0x1401496aa: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefa8 = v13984;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v14130;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1126;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v14095;
    *(uint8_t*)0x7fff001fefd6 = v14096;
    *(uint8_t*)0x7fff001fefd5 = v14097;
    *(uint8_t*)0x7fff001fefd4 = v14098;
    *(uint8_t*)0x7fff001fefd3 = v14099;
    *(uint8_t*)0x7fff001fefd2 = v14100;
    *(uint8_t*)0x7fff001fefd1 = v14101;
    *(uint8_t*)0x7fff001fefcf = v14084;
    *(uint8_t*)0x7fff001fefce = v14085;
    *(uint8_t*)0x7fff001fefcd = v14086;
    *(uint8_t*)0x7fff001fefcc = v14087;
    *(uint8_t*)0x7fff001fefcb = v14088;
    *(uint8_t*)0x7fff001fefca = v14089;
    *(uint8_t*)0x7fff001fefc9 = v14090;
    *(uint128_t*)0x7fff001fefc8 = v14156;
    *(uint128_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = v8551;
    *(uint8_t*)0x7fff001fef96 = v8552;
    *(uint8_t*)0x7fff001fef95 = v8553;
    *(uint8_t*)0x7fff001fef94 = v8554;
    *(uint8_t*)0x7fff001fef93 = v8555;
    *(uint8_t*)0x7fff001fef92 = v8556;
    *(uint8_t*)0x7fff001fef91 = v8557;
    *(uint8_t*)0x7fff001fef8f = v8532;
    *(uint8_t*)0x7fff001fef8e = v8533;
    *(uint8_t*)0x7fff001fef8d = v8534;
    *(uint8_t*)0x7fff001fef8c = v8535;
    *(uint8_t*)0x7fff001fef8b = v8536;
    *(uint8_t*)0x7fff001fef8a = v8537;
    *(uint8_t*)0x7fff001fef89 = v8538;
    *(uint128_t*)0x7fff001fef88 = v9504;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1127;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v14062;
    *(uint8_t*)0x7fff001fef86 = v14063;
    *(uint8_t*)0x7fff001fef85 = v14064;
    *(uint8_t*)0x7fff001fef84 = v14065;
    *(uint8_t*)0x7fff001fef83 = v14066;
    *(uint8_t*)0x7fff001fef82 = v14067;
    *(uint8_t*)0x7fff001fef81 = v14068;
    *(uint8_t*)0x7fff001fef7f = v9477;
    *(uint8_t*)0x7fff001fef7e = v9478;
    *(uint8_t*)0x7fff001fef7d = v9479;
    *(uint8_t*)0x7fff001fef7c = v9480;
    *(uint8_t*)0x7fff001fef7b = v9481;
    *(uint8_t*)0x7fff001fef7a = v9482;
    *(uint8_t*)0x7fff001fef79 = v9483;
    *(uint128_t*)0x7fff001fef78 = v14307;
    *(uint8_t*)0x7fff001fef57 = v8461;
    *(uint8_t*)0x7fff001fef56 = v8462;
    *(uint8_t*)0x7fff001fef55 = v8463;
    *(uint8_t*)0x7fff001fef54 = v8464;
    *(uint8_t*)0x7fff001fef53 = v8465;
    *(uint8_t*)0x7fff001fef52 = v8466;
    *(uint8_t*)0x7fff001fef51 = v8467;
    *(uint8_t*)0x7fff001fef4f = v8442;
    *(uint8_t*)0x7fff001fef4e = v8443;
    *(uint8_t*)0x7fff001fef4d = v8444;
    *(uint8_t*)0x7fff001fef4c = v8445;
    *(uint8_t*)0x7fff001fef4b = v8446;
    *(uint8_t*)0x7fff001fef4a = v8447;
    *(uint8_t*)0x7fff001fef49 = v8448;
    *(uint128_t*)0x7fff001fef48 = v9350;
    *(uint8_t*)0x7fff001fef37 = v8420;
    *(uint8_t*)0x7fff001fef36 = v8421;
    *(uint8_t*)0x7fff001fef35 = v8422;
    *(uint8_t*)0x7fff001fef34 = v8423;
    *(uint8_t*)0x7fff001fef33 = v8424;
    *(uint8_t*)0x7fff001fef32 = v8425;
    *(uint8_t*)0x7fff001fef31 = v8426;
    *(uint8_t*)0x7fff001fef2f = v8409;
    *(uint8_t*)0x7fff001fef2e = v8410;
    *(uint8_t*)0x7fff001fef2d = v8411;
    *(uint8_t*)0x7fff001fef2c = v8412;
    *(uint8_t*)0x7fff001fef2b = v8413;
    *(uint8_t*)0x7fff001fef2a = v8414;
    *(uint8_t*)0x7fff001fef29 = v8415;
    *(uint128_t*)0x7fff001fef28 = v9273;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1128;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v14051;
    *(uint8_t*)0x7fff001fef26 = v14052;
    *(uint8_t*)0x7fff001fef25 = v14053;
    *(uint8_t*)0x7fff001fef24 = v14054;
    *(uint8_t*)0x7fff001fef23 = v14055;
    *(uint8_t*)0x7fff001fef22 = v14056;
    *(uint8_t*)0x7fff001fef21 = v14057;
    *(uint8_t*)0x7fff001fef1f = v14040;
    *(uint8_t*)0x7fff001fef1e = v14041;
    *(uint8_t*)0x7fff001fef1d = v14042;
    *(uint8_t*)0x7fff001fef1c = v14043;
    *(uint8_t*)0x7fff001fef1b = v14044;
    *(uint8_t*)0x7fff001fef1a = v14045;
    *(uint8_t*)0x7fff001fef19 = v14046;
    *(uint128_t*)0x7fff001fef18 = v14488;
    *(uint8_t*)0x7fff001feec7 = v8208;
    *(uint8_t*)0x7fff001feec6 = v8209;
    *(uint8_t*)0x7fff001feec5 = v8210;
    *(uint8_t*)0x7fff001feec4 = v8211;
    *(uint8_t*)0x7fff001feec3 = v8212;
    *(uint8_t*)0x7fff001feec2 = v8213;
    *(uint8_t*)0x7fff001feec1 = v8214;
    *(uint8_t*)0x7fff001feebf = v8170;
    *(uint8_t*)0x7fff001feebe = v8171;
    *(uint8_t*)0x7fff001feebd = v8172;
    *(uint8_t*)0x7fff001feebc = v8173;
    *(uint8_t*)0x7fff001feebb = v8174;
    *(uint8_t*)0x7fff001feeba = v8175;
    *(uint8_t*)0x7fff001feeb9 = v8176;
    *(uint128_t*)0x7fff001feeb8 = v9005;
    *(uint8_t*)0x7fff001fee87 = v8102;
    *(uint8_t*)0x7fff001fee86 = v8103;
    *(uint8_t*)0x7fff001fee85 = v8104;
    *(uint8_t*)0x7fff001fee84 = v8105;
    *(uint8_t*)0x7fff001fee83 = v8106;
    *(uint8_t*)0x7fff001fee82 = v8107;
    *(uint8_t*)0x7fff001fee81 = v8108;
    *(uint8_t*)0x7fff001fee7f = v8091;
    *(uint8_t*)0x7fff001fee7e = v8092;
    *(uint8_t*)0x7fff001fee7d = v8093;
    *(uint8_t*)0x7fff001fee7c = v8094;
    *(uint8_t*)0x7fff001fee7b = v8095;
    *(uint8_t*)0x7fff001fee7a = v8096;
    *(uint8_t*)0x7fff001fee79 = v8097;
    *(uint128_t*)0x7fff001fee78 = v8852;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1129;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee67 = v14029;
    *(uint8_t*)0x7fff001fee66 = v14030;
    *(uint8_t*)0x7fff001fee65 = v14031;
    *(uint8_t*)0x7fff001fee64 = v14032;
    *(uint8_t*)0x7fff001fee63 = v14033;
    *(uint8_t*)0x7fff001fee62 = v14034;
    *(uint8_t*)0x7fff001fee61 = v14035;
    *(uint8_t*)0x7fff001fee5f = v8787;
    *(uint8_t*)0x7fff001fee5e = v8788;
    *(uint8_t*)0x7fff001fee5d = v8789;
    *(uint8_t*)0x7fff001fee5c = v8790;
    *(uint8_t*)0x7fff001fee5b = v8791;
    *(uint8_t*)0x7fff001fee5a = v8792;
    *(uint8_t*)0x7fff001fee59 = v8793;
    *(uint128_t*)0x7fff001fee58 = v14849;
    *(uint8_t*)0x7fff001fee47 = v8031;
    *(uint8_t*)0x7fff001fee46 = v8032;
    *(uint8_t*)0x7fff001fee45 = v8033;
    *(uint8_t*)0x7fff001fee44 = v8034;
    *(uint8_t*)0x7fff001fee43 = v8035;
    *(uint8_t*)0x7fff001fee42 = v8036;
    *(uint8_t*)0x7fff001fee41 = v8037;
    *(uint8_t*)0x7fff001fee3f = v8012;
    *(uint8_t*)0x7fff001fee3e = v8013;
    *(uint8_t*)0x7fff001fee3d = v8014;
    *(uint8_t*)0x7fff001fee3c = v8015;
    *(uint8_t*)0x7fff001fee3b = v8016;
    *(uint8_t*)0x7fff001fee3a = v8017;
    *(uint8_t*)0x7fff001fee39 = v8018;
    *(uint128_t*)0x7fff001fee38 = v8698;

    // 0x1401a02a5: mov qword ptr [r12 + 0x148], rax
    *(uint8_t*)0x7fff001fef87 = t1130;
    *(uint8_t*)0x7fff001fef86 = t1131;
    *(uint8_t*)0x7fff001fef85 = t1132;
    *(uint8_t*)0x7fff001fef84 = t1133;
    *(uint8_t*)0x7fff001fef83 = t1134;
    *(uint8_t*)0x7fff001fef82 = t1135;
    *(uint8_t*)0x7fff001fef81 = t1136;
    *(uint64_t*)0x7fff001fef80 = v14960;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t1137;
    *(uint8_t*)0x7fff001fee4e = t1138;
    *(uint8_t*)0x7fff001fee4d = t1139;
    *(uint8_t*)0x7fff001fee4c = t1140;
    *(uint8_t*)0x7fff001fee4b = t1141;
    *(uint8_t*)0x7fff001fee4a = t1142;
    *(uint8_t*)0x7fff001fee49 = t1143;
    *(uint64_t*)0x7fff001fee48 = v14998;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t1144;
    *(uint8_t*)0x7fff001fee76 = t1145;
    *(uint8_t*)0x7fff001fee75 = t1146;
    *(uint8_t*)0x7fff001fee74 = t1147;
    *(uint8_t*)0x7fff001fee73 = t1148;
    *(uint8_t*)0x7fff001fee72 = t1149;
    *(uint8_t*)0x7fff001fee71 = t1150;
    *(uint64_t*)0x7fff001fee70 = v15004;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = v15008;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t1151;
    *(uint8_t*)0x7fff001fee96 = t1152;
    *(uint8_t*)0x7fff001fee95 = t1153;
    *(uint8_t*)0x7fff001fee94 = t1154;
    *(uint8_t*)0x7fff001fee93 = t1155;
    *(uint8_t*)0x7fff001fee92 = t1156;
    *(uint8_t*)0x7fff001fee91 = t1157;
    *(uint64_t*)0x7fff001fee90 = v15010;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t1158;
    *(uint8_t*)0x7fff001feece = t1159;
    *(uint8_t*)0x7fff001feecd = t1160;
    *(uint8_t*)0x7fff001feecc = t1161;
    *(uint8_t*)0x7fff001feecb = t1162;
    *(uint8_t*)0x7fff001feeca = t1163;
    *(uint8_t*)0x7fff001feec9 = t1164;
    *(uint64_t*)0x7fff001feec8 = v15018;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v15030;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v15273;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v15287;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v15321;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v15334;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t1165;
    *(uint8_t*)0x7fff001fee26 = t1166;
    *(uint8_t*)0x7fff001fee25 = t1167;
    *(uint8_t*)0x7fff001fee24 = t1168;
    *(uint8_t*)0x7fff001fee23 = t1169;
    *(uint8_t*)0x7fff001fee22 = t1170;
    *(uint8_t*)0x7fff001fee21 = t1171;
    *(uint64_t*)0x7fff001fee20 = v15048;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v15396;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t1172;
    *(uint8_t*)0x7fff001fef2e = t1173;
    *(uint8_t*)0x7fff001fef2d = t1174;
    *(uint8_t*)0x7fff001fef2c = t1175;
    *(uint8_t*)0x7fff001fef2b = t1176;
    *(uint8_t*)0x7fff001fef2a = t1177;
    *(uint8_t*)0x7fff001fef29 = t1178;
    *(uint64_t*)0x7fff001fef28 = v15028;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v15412;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t1179;
    *(uint8_t*)0x7fff001fef3e = t1180;
    *(uint8_t*)0x7fff001fef3d = t1181;
    *(uint8_t*)0x7fff001fef3c = t1182;
    *(uint8_t*)0x7fff001fef3b = t1183;
    *(uint8_t*)0x7fff001fef3a = t1184;
    *(uint8_t*)0x7fff001fef39 = t1185;
    *(uint64_t*)0x7fff001fef38 = v15032;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t1186;
    *(uint8_t*)0x7fff001fef46 = t1187;
    *(uint8_t*)0x7fff001fef45 = t1188;
    *(uint8_t*)0x7fff001fef44 = t1189;
    *(uint8_t*)0x7fff001fef43 = t1190;
    *(uint8_t*)0x7fff001fef42 = t1191;
    *(uint8_t*)0x7fff001fef41 = t1192;
    *(uint64_t*)0x7fff001fef40 = v15034;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = v15036;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t1193;
    *(uint8_t*)0x7fff001fef66 = t1194;
    *(uint8_t*)0x7fff001fef65 = t1195;
    *(uint8_t*)0x7fff001fef64 = t1196;
    *(uint8_t*)0x7fff001fef63 = t1197;
    *(uint8_t*)0x7fff001fef62 = t1198;
    *(uint8_t*)0x7fff001fef61 = t1199;
    *(uint64_t*)0x7fff001fef60 = v15040;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = v15042;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t1200;
    *(uint8_t*)0x7fff001fef96 = t1201;
    *(uint8_t*)0x7fff001fef95 = t1202;
    *(uint8_t*)0x7fff001fef94 = t1203;
    *(uint8_t*)0x7fff001fef93 = t1204;
    *(uint8_t*)0x7fff001fef92 = t1205;
    *(uint8_t*)0x7fff001fef91 = t1206;
    *(uint64_t*)0x7fff001fef90 = v15409;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t1207;
    *(uint8_t*)0x7fff001fef9e = t1208;
    *(uint8_t*)0x7fff001fef9d = t1209;
    *(uint8_t*)0x7fff001fef9c = t1210;
    *(uint8_t*)0x7fff001fef9b = t1211;
    *(uint8_t*)0x7fff001fef9a = t1212;
    *(uint8_t*)0x7fff001fef99 = t1213;
    *(uint64_t*)0x7fff001fef98 = v15050;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint64_t*)0x7fff001fefb0 = v15054;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403f2b16: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v15683;

    // 0x14017951b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v15716;

    // 0x140179529: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v15735;

    // 0x14017953e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v15750;

    // 0x1416bb04a: push rbp
    *(uint8_t*)0x7fff001fee37 = t1193;
    *(uint8_t*)0x7fff001fee36 = t1194;
    *(uint8_t*)0x7fff001fee35 = t1195;
    *(uint8_t*)0x7fff001fee34 = t1196;
    *(uint8_t*)0x7fff001fee33 = t1197;
    *(uint8_t*)0x7fff001fee32 = t1198;
    *(uint8_t*)0x7fff001fee31 = t1199;
    *(uint64_t*)0x7fff001fee30 = v15040;

    // 0x1416bb07c: cmp r11, rax
    *(bytes<0>*)<sym> = 0xfe2d40a70dcd358f;

    // 0x1416bb08f: cmp r11, rax
    *(bytes<0>*)<sym> = 0xfe2d40a70dcd3590;

    // 0x1416bb098: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v15860;

    // 0x1416bb0a8: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1241634a0209d3b0;

    // 0x1416bb0ae: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v15892;

    // 0x1416bb0bf: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1241634a0209d3af;

    // 0x1416bb0c6: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v15922;

    // 0x1416bb0da: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x38;
    *(uint8_t*)0x7fff001fedfe = 0x21;
    *(uint8_t*)0x7fff001fedfd = 0x71;
    *(uint8_t*)0x7fff001fedfc = 0xcd;
    *(uint8_t*)0x7fff001fedfb = 0x8f;
    *(uint8_t*)0x7fff001fedfa = 0x66;
    *(uint8_t*)0x7fff001fedf9 = 0xc7;
    *(uint64_t*)0x7fff001fedf8 = v15813;

    // 0x1416bb0f8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v15974;

    // 0x1416bb128: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v16035;

    // 0x1416bb134: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v16053;

    // 0x1416bb15a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v16088;

    // 0x1416bb162: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x1a;
    *(uint8_t*)0x7fff001fed4e = 0x9c;
    *(uint8_t*)0x7fff001fed4d = 0x5d;
    *(uint8_t*)0x7fff001fed4c = 0x6;
    *(uint8_t*)0x7fff001fed4b = 0x54;
    *(uint8_t*)0x7fff001fed4a = 0x54;
    *(uint8_t*)0x7fff001fed49 = 0x77;
    *(uint64_t*)0x7fff001fed48 = v16107;

    // 0x1416bb16e: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t1214;
    *(uint8_t*)0x7fff001fed9e = t1215;
    *(uint8_t*)0x7fff001fed9d = t1216;
    *(uint8_t*)0x7fff001fed9c = t1217;
    *(uint8_t*)0x7fff001fed9b = t1218;
    *(uint8_t*)0x7fff001fed9a = t1219;
    *(uint8_t*)0x7fff001fed99 = t1220;
    *(uint64_t*)0x7fff001fed98 = v16120;

    // 0x1416bb17a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t1221;
    *(uint8_t*)0x7fff001fed8e = t1222;
    *(uint8_t*)0x7fff001fed8d = t1223;
    *(uint8_t*)0x7fff001fed8c = t1224;
    *(uint8_t*)0x7fff001fed8b = t1225;
    *(uint8_t*)0x7fff001fed8a = t1226;
    *(uint8_t*)0x7fff001fed89 = t1227;
    *(uint64_t*)0x7fff001fed88 = v16133;

    // 0x1416bb186: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t1228;
    *(uint8_t*)0x7fff001fedae = t1229;
    *(uint8_t*)0x7fff001fedad = t1230;
    *(uint8_t*)0x7fff001fedac = t1231;
    *(uint8_t*)0x7fff001fedab = t1232;
    *(uint8_t*)0x7fff001fedaa = t1233;
    *(uint8_t*)0x7fff001feda9 = t1234;
    *(uint64_t*)0x7fff001feda8 = v16146;

    // 0x1416bb195: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t1235;
    *(uint8_t*)0x7fff001fed5e = t1236;
    *(uint8_t*)0x7fff001fed5d = t1237;
    *(uint8_t*)0x7fff001fed5c = t1238;
    *(uint8_t*)0x7fff001fed5b = t1239;
    *(uint8_t*)0x7fff001fed5a = t1240;
    *(uint8_t*)0x7fff001fed59 = t1241;
    *(uint64_t*)0x7fff001fed58 = v16159;

    // 0x1416bb1a4: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v16172;

    // 0x1416bb1b3: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v16185;

    // 0x1416bb1c2: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t1242;
    *(uint8_t*)0x7fff001feda6 = t1243;
    *(uint8_t*)0x7fff001feda5 = t1244;
    *(uint8_t*)0x7fff001feda4 = t1245;
    *(uint8_t*)0x7fff001feda3 = t1246;
    *(uint8_t*)0x7fff001feda2 = t1247;
    *(uint8_t*)0x7fff001feda1 = t1248;
    *(uint64_t*)0x7fff001feda0 = v16198;

    // 0x1416bb1d1: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t1249;
    *(uint8_t*)0x7fff001fed96 = t1250;
    *(uint8_t*)0x7fff001fed95 = t1251;
    *(uint8_t*)0x7fff001fed94 = t1252;
    *(uint8_t*)0x7fff001fed93 = t1253;
    *(uint8_t*)0x7fff001fed92 = t1254;
    *(uint8_t*)0x7fff001fed91 = t1255;
    *(uint64_t*)0x7fff001fed90 = v16211;

    // 0x1416bb1e0: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v16224;

    // 0x1416bb1ef: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x93;
    *(uint8_t*)0x7fff001fece6 = 0x44;
    *(uint8_t*)0x7fff001fece5 = 0xce;
    *(uint8_t*)0x7fff001fece4 = 0xaf;
    *(uint8_t*)0x7fff001fece3 = 0xba;
    *(uint8_t*)0x7fff001fece2 = 0x36;
    *(uint8_t*)0x7fff001fece1 = 0x6b;
    *(uint64_t*)0x7fff001fece0 = v16237;

    // 0x1416bb1f9: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = t1256;
    *(uint8_t*)0x7fff001fecee = t1257;
    *(uint8_t*)0x7fff001feced = t1258;
    *(uint8_t*)0x7fff001fecec = t1259;
    *(uint8_t*)0x7fff001feceb = t1260;
    *(uint8_t*)0x7fff001fecea = t1261;
    *(uint8_t*)0x7fff001fece9 = t1262;
    *(uint64_t*)0x7fff001fece8 = v15811;

    // 0x1416bb208: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0xff;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xff;
    *(uint64_t*)0x7fff001fed00 = v16265;

    // 0x1416bb212: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v15999;

    // 0x1416bb223: mov dword ptr [rbp - 0xbc], r10d
    *(uint8_t*)0x7fff001fed77 = 0xff;
    *(uint8_t*)0x7fff001fed76 = 0xff;
    *(uint8_t*)0x7fff001fed75 = 0xff;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint32_t*)0x7fff001fed74 = 0xffffffff;

    // 0x1416bb22a: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v16263;

    // 0x1416bb231: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v16293;

    // 0x1416bb23f: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v16341;

    // 0x1416bb271: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v15679;

    // 0x1416bb27e: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bb286: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bb2c7: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0xffff0001;

    // 0x1416bb2ce: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bb361: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v16607;

    // 0x1416bb38a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v16652;

    // 0x1416bb3dd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x266c7b8e095f17e8;

    // 0x1416bb461: cmp r12, r8
    *(bytes<0>*)<sym> = 0x643a55099112fef8;

    // 0x1416bb50a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v17031;

    // 0x1416bb519: mov qword ptr [rsi + rdx], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x21;
    *(uint8_t*)0x7fff001ff009 = 0x19;
    *(uint64_t*)0x7fff001ff008 = v17218;

    // 0x1416bb583: mov word ptr [r14 + rax], r11w
    *(uint16_t*)0x7fff001fecd0 = 0x0;

    // 0x1416bb5ce: mov dword ptr [r14 + r11], edx
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x1416bb60c: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v16907;

    // 0x1416bb61d: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v17536;

    // 0x1416bb62f: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v17575;

    // 0x1416bb6f1: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v17738;

    // 0x1416bb6f8: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v17757;

    // 0x1416bb7f7: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v18053;

    // 0x1416bb802: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v18068;

    // 0x1416bb811: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v18085;

    // 0x1416bb81d: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v18102;

    // 0x1416bb825: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v18117;

    // 0x1416bb830: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v18132;

    // 0x1416bb871: mov byte ptr [r8 + rdi], cl
    *(uint8_t*)0x7fff001fecd0 = 0x0;

    // 0x1416bb88b: cmp r12, rcx
    *(bytes<0>*)<sym> = t1263;

    // 0x1416bb891: and eax, r10d
    *(bytes<0>*)<sym> = t1264;

    // 0x1416bb8a9: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v18268;

    // 0x1416bb8f9: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v18369;

    // 0x1416bb946: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v18453;

    // 0x1416bb9b8: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v18584;

    // 0x1416bb9d6: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x42;
    *(uint8_t*)0x7fff001fed36 = 0x38;
    *(uint8_t*)0x7fff001fed35 = 0x9f;
    *(uint8_t*)0x7fff001fed34 = 0xde;
    *(uint8_t*)0x7fff001fed33 = 0x2a;
    *(uint8_t*)0x7fff001fed32 = 0x6c;
    *(uint8_t*)0x7fff001fed31 = 0xe7;
    *(uint64_t*)0x7fff001fed30 = v18624;

    // 0x1416bb9f8: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v18657;

    // 0x1416bba0c: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v18695;

    // 0x1416bba61: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0xb3;
    *(uint8_t*)0x7fff001fed3e = 0xd9;
    *(uint8_t*)0x7fff001fed3d = 0x34;
    *(uint8_t*)0x7fff001fed3c = 0xc4;
    *(uint8_t*)0x7fff001fed3b = 0x55;
    *(uint8_t*)0x7fff001fed3a = 0x94;
    *(uint8_t*)0x7fff001fed39 = 0x23;
    *(uint64_t*)0x7fff001fed38 = v18799;

    // 0x1416bba9c: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v18863;

    // 0x1416bbaaa: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v18894;

    // 0x1416bbc13: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t1265;
    *(uint8_t*)0x7fff001fee1e = t1266;
    *(uint8_t*)0x7fff001fee1d = t1267;
    *(uint8_t*)0x7fff001fee1c = t1268;
    *(uint8_t*)0x7fff001fee1b = t1269;
    *(uint8_t*)0x7fff001fee1a = t1270;
    *(uint8_t*)0x7fff001fee19 = t1271;
    *(uint64_t*)0x7fff001fee18 = v19322;

    // 0x1416bbc55: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v19304;

    // 0x1416bbc5f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t1272;
    *(uint8_t*)0x7fff001fedee = t1273;
    *(uint8_t*)0x7fff001feded = t1274;
    *(uint8_t*)0x7fff001fedec = t1275;
    *(uint8_t*)0x7fff001fedeb = t1276;
    *(uint8_t*)0x7fff001fedea = t1277;
    *(uint8_t*)0x7fff001fede9 = t1278;
    *(uint64_t*)0x7fff001fede8 = v19435;

    // 0x1416bbcd7: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v19566;

    // 0x1416bbcf1: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t1279;
    *(uint8_t*)0x7fff001fed9e = t1280;
    *(uint8_t*)0x7fff001fed9d = t1281;
    *(uint8_t*)0x7fff001fed9c = t1282;
    *(uint8_t*)0x7fff001fed9b = t1283;
    *(uint8_t*)0x7fff001fed9a = t1284;
    *(uint8_t*)0x7fff001fed99 = t1285;
    *(uint64_t*)0x7fff001fed98 = v19621;

    // 0x1416bbd5e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v19740;

    // 0x1416bbda2: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v19619;

    // 0x1416bbda9: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v19826;

    // 0x1416bbde3: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v19882;

    // 0x1416bbdf5: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t1286;
    *(uint8_t*)0x7fff001fed8e = t1287;
    *(uint8_t*)0x7fff001fed8d = t1288;
    *(uint8_t*)0x7fff001fed8c = t1289;
    *(uint8_t*)0x7fff001fed8b = t1290;
    *(uint8_t*)0x7fff001fed8a = t1291;
    *(uint8_t*)0x7fff001fed89 = t1292;
    *(uint64_t*)0x7fff001fed88 = v19906;

    // 0x1416bbe1d: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bbe3b: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bbe44: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v20020;

    // 0x1416bbe5d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0xff;
    *(uint8_t*)0x7fff001fed82 = 0xff;
    *(uint8_t*)0x7fff001fed81 = 0xff;
    *(uint64_t*)0x7fff001fed80 = v20060;

    // 0x1416bbe66: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bbe6e: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bbe7a: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bbe96: mov qword ptr [rdx], rbx
    *(uint8_t*)0x7fff001fee47 = t1293;
    *(uint8_t*)0x7fff001fee46 = t1294;
    *(uint8_t*)0x7fff001fee45 = t1295;
    *(uint8_t*)0x7fff001fee44 = t1296;
    *(uint8_t*)0x7fff001fee43 = t1297;
    *(uint8_t*)0x7fff001fee42 = t1298;
    *(uint8_t*)0x7fff001fee41 = t1299;
    *(uint64_t*)0x7fff001fee40 = v20148;

    // 0x1416bbea0: mov qword ptr [rdx + 8], r10
    *(uint8_t*)0x7fff001fee4f = t1300;
    *(uint8_t*)0x7fff001fee4e = t1301;
    *(uint8_t*)0x7fff001fee4d = t1302;
    *(uint8_t*)0x7fff001fee4c = t1303;
    *(uint8_t*)0x7fff001fee4b = t1304;
    *(uint8_t*)0x7fff001fee4a = t1305;
    *(uint8_t*)0x7fff001fee49 = t1306;
    *(uint64_t*)0x7fff001fee48 = v20161;

    // 0x1416bbeab: mov qword ptr [rdx + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t1307;
    *(uint8_t*)0x7fff001fee76 = t1308;
    *(uint8_t*)0x7fff001fee75 = t1309;
    *(uint8_t*)0x7fff001fee74 = t1310;
    *(uint8_t*)0x7fff001fee73 = t1311;
    *(uint8_t*)0x7fff001fee72 = t1312;
    *(uint8_t*)0x7fff001fee71 = t1313;
    *(uint64_t*)0x7fff001fee70 = v20174;

    // 0x1416bbeaf: mov qword ptr [rdx + 0x48], r12
    *(uint64_t*)0x7fff001fee88 = v19773;

    // 0x1416bbeb3: mov qword ptr [rdx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t1314;
    *(uint8_t*)0x7fff001fee96 = t1315;
    *(uint8_t*)0x7fff001fee95 = t1316;
    *(uint8_t*)0x7fff001fee94 = t1317;
    *(uint8_t*)0x7fff001fee93 = t1318;
    *(uint8_t*)0x7fff001fee92 = t1319;
    *(uint8_t*)0x7fff001fee91 = t1320;
    *(uint64_t*)0x7fff001fee90 = v19939;

    // 0x1416bbeb7: mov qword ptr [rdx + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t1321;
    *(uint8_t*)0x7fff001feece = t1322;
    *(uint8_t*)0x7fff001feecd = t1323;
    *(uint8_t*)0x7fff001feecc = t1324;
    *(uint8_t*)0x7fff001feecb = t1325;
    *(uint8_t*)0x7fff001feeca = t1326;
    *(uint8_t*)0x7fff001feec9 = t1327;
    *(uint64_t*)0x7fff001feec8 = v19795;

    // 0x1416bbec2: mov qword ptr [rdx + 0xa8], rsi
    *(uint64_t*)0x7fff001feee8 = v20220;

    // 0x1416bbed1: cmp dword ptr [rbp - 0xb8], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416bbf38: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v20367;

    // 0x1416bbf6f: mov qword ptr [r12 + 0x100], r15
    *(uint8_t*)0x7fff001fef47 = t1328;
    *(uint8_t*)0x7fff001fef46 = t1329;
    *(uint8_t*)0x7fff001fef45 = t1330;
    *(uint8_t*)0x7fff001fef44 = t1331;
    *(uint8_t*)0x7fff001fef43 = t1332;
    *(uint8_t*)0x7fff001fef42 = t1333;
    *(uint8_t*)0x7fff001fef41 = t1334;
    *(uint64_t*)0x7fff001fef40 = v20434;

    // 0x1416bbf88: mov qword ptr [r12 + 0x150], r13
    *(uint8_t*)0x7fff001fef97 = t1335;
    *(uint8_t*)0x7fff001fef96 = t1336;
    *(uint8_t*)0x7fff001fef95 = t1337;
    *(uint8_t*)0x7fff001fef94 = t1338;
    *(uint8_t*)0x7fff001fef93 = t1339;
    *(uint8_t*)0x7fff001fef92 = t1340;
    *(uint8_t*)0x7fff001fef91 = t1341;
    *(uint64_t*)0x7fff001fef90 = v20467;

    // 0x1416bbfa5: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t1342;
    *(uint8_t*)0x7fff001fef9e = t1343;
    *(uint8_t*)0x7fff001fef9d = t1344;
    *(uint8_t*)0x7fff001fef9c = t1345;
    *(uint8_t*)0x7fff001fef9b = t1346;
    *(uint8_t*)0x7fff001fef9a = t1347;
    *(uint8_t*)0x7fff001fef99 = t1348;
    *(uint64_t*)0x7fff001fef98 = v20502;

    // 0x1416bbfc6: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1349;
    *(uint8_t*)0x7fff001fefb6 = t1350;
    *(uint8_t*)0x7fff001fefb5 = t1351;
    *(uint8_t*)0x7fff001fefb4 = t1352;
    *(uint8_t*)0x7fff001fefb3 = t1353;
    *(uint8_t*)0x7fff001fefb2 = t1354;
    *(uint8_t*)0x7fff001fefb1 = t1355;
    *(uint64_t*)0x7fff001fefb0 = v20537;

    // 0x1416bc025: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xa5;
    *(uint8_t*)0x7fff001fefde = 0x8a;
    *(uint8_t*)0x7fff001fefdd = 0x42;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x4b;
    *(uint8_t*)0x7fff001fefda = 0x19;
    *(uint8_t*)0x7fff001fefd9 = 0xe3;
    *(uint64_t*)0x7fff001fefd8 = v20650;

    // 0x1416bc048: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xaf;
    *(uint8_t*)0x7fff001fefe6 = 0x88;
    *(uint8_t*)0x7fff001fefe5 = 0x3c;
    *(uint8_t*)0x7fff001fefe4 = 0x69;
    *(uint8_t*)0x7fff001fefe3 = 0x6f;
    *(uint8_t*)0x7fff001fefe2 = 0x1f;
    *(uint8_t*)0x7fff001fefe1 = 0xda;
    *(uint64_t*)0x7fff001fefe0 = v20680;

    // 0x1416bc07c: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v20733;

    // 0x1403eceda: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xce;
    *(uint64_t*)0x7fff001feff8 = 0x1403ecede;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t1356;
    *(uint8_t*)0x7fff001fee3e = t1357;
    *(uint8_t*)0x7fff001fee3d = t1358;
    *(uint8_t*)0x7fff001fee3c = t1359;
    *(uint8_t*)0x7fff001fee3b = t1360;
    *(uint8_t*)0x7fff001fee3a = t1361;
    *(uint8_t*)0x7fff001fee39 = t1362;
    *(uint64_t*)0x7fff001fee38 = v20924;

    // 0x14038d2b5: movups xmmword ptr [rsp + 0x10], xmm2
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038d2ba: movups xmmword ptr [rsp + 0x20], xmm12
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t1363;
    *(uint8_t*)0x7fff001fee66 = t1364;
    *(uint8_t*)0x7fff001fee65 = t1365;
    *(uint8_t*)0x7fff001fee64 = t1366;
    *(uint8_t*)0x7fff001fee63 = t1367;
    *(uint8_t*)0x7fff001fee62 = t1368;
    *(uint8_t*)0x7fff001fee61 = t1369;
    *(uint64_t*)0x7fff001fee60 = v20930;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v20934;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t1370;
    *(uint8_t*)0x7fff001fee86 = t1371;
    *(uint8_t*)0x7fff001fee85 = t1372;
    *(uint8_t*)0x7fff001fee84 = t1373;
    *(uint8_t*)0x7fff001fee83 = t1374;
    *(uint8_t*)0x7fff001fee82 = t1375;
    *(uint8_t*)0x7fff001fee81 = t1376;
    *(uint64_t*)0x7fff001fee80 = v20936;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t1377;
    *(uint8_t*)0x7fff001feebe = t1378;
    *(uint8_t*)0x7fff001feebd = t1379;
    *(uint8_t*)0x7fff001feebc = t1380;
    *(uint8_t*)0x7fff001feebb = t1381;
    *(uint8_t*)0x7fff001feeba = t1382;
    *(uint8_t*)0x7fff001feeb9 = t1383;
    *(uint64_t*)0x7fff001feeb8 = v20944;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v20956;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v21210;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v21224;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v21258;

    // 0x14038d314: movups xmmword ptr [rsp + 0xb0], xmm7
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v21271;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t1384;
    *(uint8_t*)0x7fff001fee1e = t1385;
    *(uint8_t*)0x7fff001fee1d = t1386;
    *(uint8_t*)0x7fff001fee1c = t1387;
    *(uint8_t*)0x7fff001fee1b = t1388;
    *(uint8_t*)0x7fff001fee1a = t1389;
    *(uint8_t*)0x7fff001fee19 = t1390;
    *(uint64_t*)0x7fff001fee18 = v20974;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v21333;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t1391;
    *(uint8_t*)0x7fff001fef1e = t1392;
    *(uint8_t*)0x7fff001fef1d = t1393;
    *(uint8_t*)0x7fff001fef1c = t1394;
    *(uint8_t*)0x7fff001fef1b = t1395;
    *(uint8_t*)0x7fff001fef1a = t1396;
    *(uint8_t*)0x7fff001fef19 = t1397;
    *(uint64_t*)0x7fff001fef18 = v20954;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v21349;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t1398;
    *(uint8_t*)0x7fff001fef2e = t1399;
    *(uint8_t*)0x7fff001fef2d = t1400;
    *(uint8_t*)0x7fff001fef2c = t1401;
    *(uint8_t*)0x7fff001fef2b = t1402;
    *(uint8_t*)0x7fff001fef2a = t1403;
    *(uint8_t*)0x7fff001fef29 = t1404;
    *(uint64_t*)0x7fff001fef28 = v20958;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t1405;
    *(uint8_t*)0x7fff001fef36 = t1406;
    *(uint8_t*)0x7fff001fef35 = t1407;
    *(uint8_t*)0x7fff001fef34 = t1408;
    *(uint8_t*)0x7fff001fef33 = t1409;
    *(uint8_t*)0x7fff001fef32 = t1410;
    *(uint8_t*)0x7fff001fef31 = t1411;
    *(uint64_t*)0x7fff001fef30 = v20960;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v20962;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t1412;
    *(uint8_t*)0x7fff001fef56 = t1413;
    *(uint8_t*)0x7fff001fef55 = t1414;
    *(uint8_t*)0x7fff001fef54 = t1415;
    *(uint8_t*)0x7fff001fef53 = t1416;
    *(uint8_t*)0x7fff001fef52 = t1417;
    *(uint8_t*)0x7fff001fef51 = t1418;
    *(uint64_t*)0x7fff001fef50 = v20966;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v20968;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t1419;
    *(uint8_t*)0x7fff001fef86 = t1420;
    *(uint8_t*)0x7fff001fef85 = t1421;
    *(uint8_t*)0x7fff001fef84 = t1422;
    *(uint8_t*)0x7fff001fef83 = t1423;
    *(uint8_t*)0x7fff001fef82 = t1424;
    *(uint8_t*)0x7fff001fef81 = t1425;
    *(uint64_t*)0x7fff001fef80 = v21346;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t1426;
    *(uint8_t*)0x7fff001fef8e = t1427;
    *(uint8_t*)0x7fff001fef8d = t1428;
    *(uint8_t*)0x7fff001fef8c = t1429;
    *(uint8_t*)0x7fff001fef8b = t1430;
    *(uint8_t*)0x7fff001fef8a = t1431;
    *(uint8_t*)0x7fff001fef89 = t1432;
    *(uint64_t*)0x7fff001fef88 = v20976;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t1433;
    *(uint8_t*)0x7fff001fefa6 = t1434;
    *(uint8_t*)0x7fff001fefa5 = t1435;
    *(uint8_t*)0x7fff001fefa4 = t1436;
    *(uint8_t*)0x7fff001fefa3 = t1437;
    *(uint8_t*)0x7fff001fefa2 = t1438;
    *(uint8_t*)0x7fff001fefa1 = t1439;
    *(uint64_t*)0x7fff001fefa0 = v20980;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x1400b05a2: mov qword ptr [r12 + 0x190], 0xffffffffffffffd0
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffffd0;

    // 0x1400b05b5: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x40;
    *(uint8_t*)0x7fff001fefd2 = 0x3f;
    *(uint8_t*)0x7fff001fefd1 = 0x13;
    *(uint64_t*)0x7fff001fefd0 = v21649;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v21671;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1440;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee17 = v21037;
    *(uint8_t*)0x7fff001fee16 = v21038;
    *(uint8_t*)0x7fff001fee15 = v21039;
    *(uint8_t*)0x7fff001fee14 = v21040;
    *(uint8_t*)0x7fff001fee13 = v21041;
    *(uint8_t*)0x7fff001fee12 = v21042;
    *(uint8_t*)0x7fff001fee11 = v21043;
    *(uint8_t*)0x7fff001fee0f = v21018;
    *(uint8_t*)0x7fff001fee0e = v21019;
    *(uint8_t*)0x7fff001fee0d = v21020;
    *(uint8_t*)0x7fff001fee0c = v21021;
    *(uint8_t*)0x7fff001fee0b = v21022;
    *(uint8_t*)0x7fff001fee0a = v21023;
    *(uint8_t*)0x7fff001fee09 = v21024;
    *(uint128_t*)0x7fff001fee08 = v21704;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1441;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee37 = v21067;
    *(uint8_t*)0x7fff001fee36 = v21068;
    *(uint8_t*)0x7fff001fee35 = v21069;
    *(uint8_t*)0x7fff001fee34 = v21070;
    *(uint8_t*)0x7fff001fee33 = v21071;
    *(uint8_t*)0x7fff001fee32 = v21072;
    *(uint8_t*)0x7fff001fee31 = v21073;
    *(uint8_t*)0x7fff001fee2f = v21048;
    *(uint8_t*)0x7fff001fee2e = v21049;
    *(uint8_t*)0x7fff001fee2d = v21050;
    *(uint8_t*)0x7fff001fee2c = v21051;
    *(uint8_t*)0x7fff001fee2b = v21052;
    *(uint8_t*)0x7fff001fee2a = v21053;
    *(uint8_t*)0x7fff001fee29 = v21054;
    *(uint128_t*)0x7fff001fee28 = v21781;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint128_t*)0x7fff001fee38 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1442;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee57 = v21108;
    *(uint8_t*)0x7fff001fee56 = v21109;
    *(uint8_t*)0x7fff001fee55 = v21110;
    *(uint8_t*)0x7fff001fee54 = v21111;
    *(uint8_t*)0x7fff001fee53 = v21112;
    *(uint8_t*)0x7fff001fee52 = v21113;
    *(uint8_t*)0x7fff001fee51 = v21114;
    *(uint8_t*)0x7fff001fee4f = v21097;
    *(uint8_t*)0x7fff001fee4e = v21098;
    *(uint8_t*)0x7fff001fee4d = v21099;
    *(uint8_t*)0x7fff001fee4c = v21100;
    *(uint8_t*)0x7fff001fee4b = v21101;
    *(uint8_t*)0x7fff001fee4a = v21102;
    *(uint8_t*)0x7fff001fee49 = v21103;
    *(uint128_t*)0x7fff001fee48 = v21858;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1443;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee97 = v21214;
    *(uint8_t*)0x7fff001fee96 = v21215;
    *(uint8_t*)0x7fff001fee95 = v21216;
    *(uint8_t*)0x7fff001fee94 = v21217;
    *(uint8_t*)0x7fff001fee93 = v21218;
    *(uint8_t*)0x7fff001fee92 = v21219;
    *(uint8_t*)0x7fff001fee91 = v21220;
    *(uint8_t*)0x7fff001fee8f = v21176;
    *(uint8_t*)0x7fff001fee8e = v21177;
    *(uint8_t*)0x7fff001fee8d = v21178;
    *(uint8_t*)0x7fff001fee8c = v21179;
    *(uint8_t*)0x7fff001fee8b = v21180;
    *(uint8_t*)0x7fff001fee8a = v21181;
    *(uint8_t*)0x7fff001fee89 = v21182;
    *(uint128_t*)0x7fff001fee88 = v22011;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x1;
    *(uint8_t*)0x7fff001feec3 = 0x40;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x3d;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1444;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feef7 = v21404;
    *(uint8_t*)0x7fff001feef6 = v21405;
    *(uint8_t*)0x7fff001feef5 = v21406;
    *(uint8_t*)0x7fff001feef4 = v21407;
    *(uint8_t*)0x7fff001feef3 = v21408;
    *(uint8_t*)0x7fff001feef2 = v21409;
    *(uint8_t*)0x7fff001feef1 = v21410;
    *(uint8_t*)0x7fff001feeef = v21393;
    *(uint8_t*)0x7fff001feeee = v21394;
    *(uint8_t*)0x7fff001feeed = v21395;
    *(uint8_t*)0x7fff001feeec = v21396;
    *(uint8_t*)0x7fff001feeeb = v21397;
    *(uint8_t*)0x7fff001feeea = v21398;
    *(uint8_t*)0x7fff001feee9 = v21399;
    *(uint128_t*)0x7fff001feee8 = v22240;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1445;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef07 = v21426;
    *(uint8_t*)0x7fff001fef06 = v21427;
    *(uint8_t*)0x7fff001fef05 = v21428;
    *(uint8_t*)0x7fff001fef04 = v21429;
    *(uint8_t*)0x7fff001fef03 = v21430;
    *(uint8_t*)0x7fff001fef02 = v21431;
    *(uint8_t*)0x7fff001fef01 = v21432;
    *(uint8_t*)0x7fff001feeff = v21415;
    *(uint8_t*)0x7fff001feefe = v21416;
    *(uint8_t*)0x7fff001feefd = v21417;
    *(uint8_t*)0x7fff001feefc = v21418;
    *(uint8_t*)0x7fff001feefb = v21419;
    *(uint8_t*)0x7fff001feefa = v21420;
    *(uint8_t*)0x7fff001feef9 = v21421;
    *(uint128_t*)0x7fff001feef8 = v22279;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1446;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef27 = v21467;
    *(uint8_t*)0x7fff001fef26 = v21468;
    *(uint8_t*)0x7fff001fef25 = v21469;
    *(uint8_t*)0x7fff001fef24 = v21470;
    *(uint8_t*)0x7fff001fef23 = v21471;
    *(uint8_t*)0x7fff001fef22 = v21472;
    *(uint8_t*)0x7fff001fef21 = v21473;
    *(uint8_t*)0x7fff001fef1f = v21448;
    *(uint8_t*)0x7fff001fef1e = v21449;
    *(uint8_t*)0x7fff001fef1d = v21450;
    *(uint8_t*)0x7fff001fef1c = v21451;
    *(uint8_t*)0x7fff001fef1b = v21452;
    *(uint8_t*)0x7fff001fef1a = v21453;
    *(uint8_t*)0x7fff001fef19 = v21454;
    *(uint128_t*)0x7fff001fef18 = v22356;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1447;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef57 = v21527;
    *(uint8_t*)0x7fff001fef56 = v21528;
    *(uint8_t*)0x7fff001fef55 = v21529;
    *(uint8_t*)0x7fff001fef54 = v21530;
    *(uint8_t*)0x7fff001fef53 = v21531;
    *(uint8_t*)0x7fff001fef52 = v21532;
    *(uint8_t*)0x7fff001fef51 = v21533;
    *(uint8_t*)0x7fff001fef4f = v21508;
    *(uint8_t*)0x7fff001fef4e = v21509;
    *(uint8_t*)0x7fff001fef4d = v21510;
    *(uint8_t*)0x7fff001fef4c = v21511;
    *(uint8_t*)0x7fff001fef4b = v21512;
    *(uint8_t*)0x7fff001fef4a = v21513;
    *(uint8_t*)0x7fff001fef49 = v21514;
    *(uint128_t*)0x7fff001fef48 = v22471;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1448;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef67 = v21557;
    *(uint8_t*)0x7fff001fef66 = v21558;
    *(uint8_t*)0x7fff001fef65 = v21559;
    *(uint8_t*)0x7fff001fef64 = v21560;
    *(uint8_t*)0x7fff001fef63 = v21561;
    *(uint8_t*)0x7fff001fef62 = v21562;
    *(uint8_t*)0x7fff001fef61 = v21563;
    *(uint8_t*)0x7fff001fef5f = v21538;
    *(uint8_t*)0x7fff001fef5e = v21539;
    *(uint8_t*)0x7fff001fef5d = v21540;
    *(uint8_t*)0x7fff001fef5c = v21541;
    *(uint8_t*)0x7fff001fef5b = v21542;
    *(uint8_t*)0x7fff001fef5a = v21543;
    *(uint8_t*)0x7fff001fef59 = v21544;
    *(uint128_t*)0x7fff001fef58 = v22510;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1449;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef77 = v21568;
    *(uint8_t*)0x7fff001fef76 = v21569;
    *(uint8_t*)0x7fff001fef75 = v21570;
    *(uint8_t*)0x7fff001fef74 = v21571;
    *(uint8_t*)0x7fff001fef73 = v21572;
    *(uint8_t*)0x7fff001fef72 = v21573;
    *(uint8_t*)0x7fff001fef71 = v21574;
    *(uint8_t*)0x7fff001fef6f = v21549;
    *(uint8_t*)0x7fff001fef6e = v21550;
    *(uint8_t*)0x7fff001fef6d = v21551;
    *(uint8_t*)0x7fff001fef6c = v21552;
    *(uint8_t*)0x7fff001fef6b = v21553;
    *(uint8_t*)0x7fff001fef6a = v21554;
    *(uint8_t*)0x7fff001fef69 = v21555;
    *(uint128_t*)0x7fff001fef68 = v22549;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411bfa6e: mov qword ptr [rcx - 8], rdx
    *(uint8_t*)0x7fff001feff7 = t1450;
    *(uint8_t*)0x7fff001feff6 = t1451;
    *(uint8_t*)0x7fff001feff5 = t1452;
    *(uint8_t*)0x7fff001feff4 = t1453;
    *(uint8_t*)0x7fff001feff3 = t1454;
    *(uint8_t*)0x7fff001feff2 = t1455;
    *(uint8_t*)0x7fff001feff1 = t1456;
    *(uint64_t*)0x7fff001feff0 = v22687;

    // 0x1411bfa76: mov qword ptr [rcx - 0x10], 0xeac06c1
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0xe;
    *(uint8_t*)0x7fff001fefea = 0xac;
    *(uint8_t*)0x7fff001fefe9 = 0x6;
    *(uint64_t*)0x7fff001fefe8 = 0xeac06c1;

    // 0x1411bfa7e: mov qword ptr [rax + 0x373f55], rdx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v22710;

    // 0x1411bfa85: mov qword ptr [r12 + 0x28], rsi
    *(uint8_t*)0x7fff001fee37 = t1457;
    *(uint8_t*)0x7fff001fee36 = t1458;
    *(uint8_t*)0x7fff001fee35 = t1459;
    *(uint8_t*)0x7fff001fee34 = t1460;
    *(uint8_t*)0x7fff001fee33 = t1461;
    *(uint8_t*)0x7fff001fee32 = t1462;
    *(uint8_t*)0x7fff001fee31 = t1463;
    *(uint64_t*)0x7fff001fee30 = v22691;

    // 0x1411bfa8e: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x7f;
    *(uint8_t*)0x7fff001feeac = 0xff;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x1f;
    *(uint8_t*)0x7fff001feea9 = 0xef;
    *(uint64_t*)0x7fff001feea8 = v22745;

    // 0x1401494c8: push rbp
    *(uint8_t*)0x7fff001fedf7 = t1412;
    *(uint8_t*)0x7fff001fedf6 = t1413;
    *(uint8_t*)0x7fff001fedf5 = t1414;
    *(uint8_t*)0x7fff001fedf4 = t1415;
    *(uint8_t*)0x7fff001fedf3 = t1416;
    *(uint8_t*)0x7fff001fedf2 = t1417;
    *(uint8_t*)0x7fff001fedf1 = t1418;
    *(uint64_t*)0x7fff001fedf0 = v20966;

    // 0x1401494d9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001feddf = t1464;
    *(uint8_t*)0x7fff001fedde = t1465;
    *(uint8_t*)0x7fff001feddd = t1466;
    *(uint8_t*)0x7fff001feddc = t1467;
    *(uint8_t*)0x7fff001feddb = t1468;
    *(uint8_t*)0x7fff001fedda = t1469;
    *(uint8_t*)0x7fff001fedd9 = t1470;
    *(uint64_t*)0x7fff001fedd8 = v22809;

    // 0x1401494e5: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fede0 = v22822;

    // 0x1401494f1: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fedc0 = v22835;

    // 0x1401494fd: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fedcf = t1471;
    *(uint8_t*)0x7fff001fedce = t1472;
    *(uint8_t*)0x7fff001fedcd = t1473;
    *(uint8_t*)0x7fff001fedcc = t1474;
    *(uint8_t*)0x7fff001fedcb = t1475;
    *(uint8_t*)0x7fff001fedca = t1476;
    *(uint8_t*)0x7fff001fedc9 = t1477;
    *(uint64_t*)0x7fff001fedc8 = v22848;

    // 0x140149511: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fedd7 = t1478;
    *(uint8_t*)0x7fff001fedd6 = t1479;
    *(uint8_t*)0x7fff001fedd5 = t1480;
    *(uint8_t*)0x7fff001fedd4 = t1481;
    *(uint8_t*)0x7fff001fedd3 = t1482;
    *(uint8_t*)0x7fff001fedd2 = t1483;
    *(uint8_t*)0x7fff001fedd1 = t1484;
    *(uint64_t*)0x7fff001fedd0 = v22863;

    // 0x140149518: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14014952c: test cx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149555: test cl, 1
    *(bytes<0>*)<sym> = 0x1;

    // 0x1401495bc: cmp r13, 1
    *(bytes<0>*)<sym> = 0x7;

    // 0x1401495fa: test r15b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149628: test byte ptr [rbp - 8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149652: test r13b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149671: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fee37 = t1485;
    *(uint8_t*)0x7fff001fee36 = t1486;
    *(uint8_t*)0x7fff001fee35 = t1487;
    *(uint8_t*)0x7fff001fee34 = t1488;
    *(uint8_t*)0x7fff001fee33 = t1489;
    *(uint8_t*)0x7fff001fee32 = t1490;
    *(uint8_t*)0x7fff001fee31 = t1491;
    *(uint64_t*)0x7fff001fee30 = v23156;

    // 0x140149676: mov qword ptr [r12 + 0xe0], rcx
    *(uint8_t*)0x7fff001feeef = t1492;
    *(uint8_t*)0x7fff001feeee = t1493;
    *(uint8_t*)0x7fff001feeed = t1494;
    *(uint8_t*)0x7fff001feeec = t1495;
    *(uint8_t*)0x7fff001feeeb = t1496;
    *(uint8_t*)0x7fff001feeea = t1497;
    *(uint8_t*)0x7fff001feee9 = t1498;
    *(uint64_t*)0x7fff001feee8 = v23174;

    // 0x14014967e: mov qword ptr [r12 + 0xe8], r10
    *(uint64_t*)0x7fff001feef0 = v23165;

    // 0x140149686: mov qword ptr [r12 + 0x148], r15
    *(uint8_t*)0x7fff001fef57 = t1499;
    *(uint8_t*)0x7fff001fef56 = t1500;
    *(uint8_t*)0x7fff001fef55 = t1501;
    *(uint8_t*)0x7fff001fef54 = t1502;
    *(uint8_t*)0x7fff001fef53 = t1503;
    *(uint8_t*)0x7fff001fef52 = t1504;
    *(uint8_t*)0x7fff001fef51 = t1505;
    *(uint64_t*)0x7fff001fef50 = v23178;

    // 0x14014968e: mov qword ptr [r12 + 0x168], r14
    *(uint64_t*)0x7fff001fef70 = v23023;

    // 0x140149696: mov qword ptr [r12 + 0x190], rdx
    *(uint64_t*)0x7fff001fef98 = v23224;

    // 0x1401496aa: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefa8 = v23182;

    // 0x1401494c8: push rbp
    *(uint8_t*)0x7fff001fedf7 = t1506;
    *(uint8_t*)0x7fff001fedf6 = t1507;
    *(uint8_t*)0x7fff001fedf5 = t1508;
    *(uint8_t*)0x7fff001fedf4 = t1509;
    *(uint8_t*)0x7fff001fedf3 = t1510;
    *(uint8_t*)0x7fff001fedf2 = t1511;
    *(uint8_t*)0x7fff001fedf1 = t1512;
    *(uint64_t*)0x7fff001fedf0 = v23324;

    // 0x1401494d9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001feddf = t1513;
    *(uint8_t*)0x7fff001fedde = t1514;
    *(uint8_t*)0x7fff001feddd = t1515;
    *(uint8_t*)0x7fff001feddc = t1516;
    *(uint8_t*)0x7fff001feddb = t1517;
    *(uint8_t*)0x7fff001fedda = t1518;
    *(uint8_t*)0x7fff001fedd9 = t1519;
    *(uint64_t*)0x7fff001fedd8 = v23353;

    // 0x1401494e5: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fede0 = v23366;

    // 0x1401494f1: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fedc0 = v23379;

    // 0x1401494fd: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fedcf = t1520;
    *(uint8_t*)0x7fff001fedce = t1521;
    *(uint8_t*)0x7fff001fedcd = t1522;
    *(uint8_t*)0x7fff001fedcc = t1523;
    *(uint8_t*)0x7fff001fedcb = t1524;
    *(uint8_t*)0x7fff001fedca = t1525;
    *(uint8_t*)0x7fff001fedc9 = t1526;
    *(uint64_t*)0x7fff001fedc8 = v23392;

    // 0x140149511: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fedd7 = t1527;
    *(uint8_t*)0x7fff001fedd6 = t1528;
    *(uint8_t*)0x7fff001fedd5 = t1529;
    *(uint8_t*)0x7fff001fedd4 = t1530;
    *(uint8_t*)0x7fff001fedd3 = t1531;
    *(uint8_t*)0x7fff001fedd2 = t1532;
    *(uint8_t*)0x7fff001fedd1 = t1533;
    *(uint64_t*)0x7fff001fedd0 = v23407;

    // 0x140149518: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14014952c: test cx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149541: mov dword ptr [rbp - 8], r8d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x140149555: test cl, 1
    *(bytes<0>*)<sym> = 0x1;

    // 0x1401495bc: cmp r13, 1
    *(bytes<0>*)<sym> = 0x6;

    // 0x1401495fa: test r15b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14014960c: mov word ptr [r9], 0xffff
    *(uint16_t*)0x7fff001fedb8 = 0xffff;

    // 0x14014961e: mov dword ptr [rdi], 0xffffffff
    *(uint32_t*)0x7fff001fedb8 = 0xffffffff;

    // 0x140149628: test byte ptr [rbp - 8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149652: test r13b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140149663: mov qword ptr [r11], 0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = 0x0;

    // 0x140149671: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fee37 = t1534;
    *(uint8_t*)0x7fff001fee36 = t1535;
    *(uint8_t*)0x7fff001fee35 = t1536;
    *(uint8_t*)0x7fff001fee34 = t1537;
    *(uint8_t*)0x7fff001fee33 = t1538;
    *(uint8_t*)0x7fff001fee32 = t1539;
    *(uint8_t*)0x7fff001fee31 = t1540;
    *(uint64_t*)0x7fff001fee30 = v23700;

    // 0x140149676: mov qword ptr [r12 + 0xe0], rcx
    *(uint8_t*)0x7fff001feeef = t1541;
    *(uint8_t*)0x7fff001feeee = t1542;
    *(uint8_t*)0x7fff001feeed = t1543;
    *(uint8_t*)0x7fff001feeec = t1544;
    *(uint8_t*)0x7fff001feeeb = t1545;
    *(uint8_t*)0x7fff001feeea = t1546;
    *(uint8_t*)0x7fff001feee9 = t1547;
    *(uint64_t*)0x7fff001feee8 = v23718;

    // 0x14014967e: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v23709;

    // 0x140149686: mov qword ptr [r12 + 0x148], r15
    *(uint8_t*)0x7fff001fef57 = t1548;
    *(uint8_t*)0x7fff001fef56 = t1549;
    *(uint8_t*)0x7fff001fef55 = t1550;
    *(uint8_t*)0x7fff001fef54 = t1551;
    *(uint8_t*)0x7fff001fef53 = t1552;
    *(uint8_t*)0x7fff001fef52 = t1553;
    *(uint8_t*)0x7fff001fef51 = t1554;
    *(uint64_t*)0x7fff001fef50 = v23722;

    // 0x14014968e: mov qword ptr [r12 + 0x168], r14
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v23567;

    // 0x140149696: mov qword ptr [r12 + 0x190], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v23768;

    // 0x14014969e: mov qword ptr [r12 + 0x198], 0x30
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = 0x30;

    // 0x1401496aa: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x3d;
    *(uint8_t*)0x7fff001fefa9 = 0xbe;
    *(uint64_t*)0x7fff001fefa8 = v23726;

    // 0x1401494c8: push rbp
    *(uint8_t*)0x7fff001fedf7 = t1555;
    *(uint8_t*)0x7fff001fedf6 = t1556;
    *(uint8_t*)0x7fff001fedf5 = t1557;
    *(uint8_t*)0x7fff001fedf4 = t1558;
    *(uint8_t*)0x7fff001fedf3 = t1559;
    *(uint8_t*)0x7fff001fedf2 = t1560;
    *(uint8_t*)0x7fff001fedf1 = t1561;
    *(uint64_t*)0x7fff001fedf0 = v23868;

    // 0x1401494d9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001feddf = t1562;
    *(uint8_t*)0x7fff001fedde = t1563;
    *(uint8_t*)0x7fff001feddd = t1564;
    *(uint8_t*)0x7fff001feddc = t1565;
    *(uint8_t*)0x7fff001feddb = t1566;
    *(uint8_t*)0x7fff001fedda = t1567;
    *(uint8_t*)0x7fff001fedd9 = t1568;
    *(uint64_t*)0x7fff001fedd8 = v23897;

    // 0x1401494e5: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xef;
    *(uint64_t*)0x7fff001fede0 = v23910;

    // 0x1401494f1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v23923;

    // 0x1401494fd: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fedcf = t1569;
    *(uint8_t*)0x7fff001fedce = t1570;
    *(uint8_t*)0x7fff001fedcd = t1571;
    *(uint8_t*)0x7fff001fedcc = t1572;
    *(uint8_t*)0x7fff001fedcb = t1573;
    *(uint8_t*)0x7fff001fedca = t1574;
    *(uint8_t*)0x7fff001fedc9 = t1575;
    *(uint64_t*)0x7fff001fedc8 = v23936;

    // 0x140149511: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fedd7 = t1576;
    *(uint8_t*)0x7fff001fedd6 = t1577;
    *(uint8_t*)0x7fff001fedd5 = t1578;
    *(uint8_t*)0x7fff001fedd4 = t1579;
    *(uint8_t*)0x7fff001fedd3 = t1580;
    *(uint8_t*)0x7fff001fedd2 = t1581;
    *(uint8_t*)0x7fff001fedd1 = t1582;
    *(uint64_t*)0x7fff001fedd0 = v23951;

    // 0x140149518: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14014951b: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fedef = 0x0;
```
