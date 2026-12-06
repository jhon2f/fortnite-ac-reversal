# Devirtualized pseudocode — chain driver_14045786a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045786a` |
| seed | `0xab0854bb060ab5bf` |
| insns_emulated | `4000` |
| expected_insns | `6033` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140a9637b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3553 |
| raw mem_writes | 3068 |
| stmts after lifting | 6618 |
| constant-only writes before fold | 4670 |
| constant-only writes after fold  | 4670 |
| byte-stores coalesced | 331 |
| stmts killed by DCE | 3423 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0xd1c4ccdab6ed89cd
   rcx = 0x0
   rdx = 0x3bacbee43d46de39
   r12 = 0xabeb524433911b46
   r13 = 0x0
   rsp = 0x7fff001fea40
   rip = 0x140a96385
```

## CSE common sub-expressions

```
    t1 = -(v8331)
    t2 = (v8581 + v8566)
    t3 = (v8718 - v8698)
    t4 = (v9134 - v9138)
    t5 = (v9190 - v9164)
    t6 = (v9876 - v9828)
    t7 = (v9886 + v9828)
    t8 = zext<?>(v10724)
    t9 = (v16564 - v16566)
   t10 = (v16568 + v16557)
   t11 = (v16584 + v16576)
   t12 = (v16652 * v10777)
   t13 = (v16660 & v16658)
   t14 = (v16720 & v16658)
   t15 = (v16701 - v16742)
   t16 = (v16785 & v16783)
   t17 = (v16838 & v16783)
   t18 = (v16654 >> 0x26)
   t19 = concat(0x0, (((~(v16912) & ~(v16916)) == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v17024)
   t21 = zext<?>(v17041)
   t22 = zext<?>(v17058)
   t23 = zext<?>(v17067)
   t24 = (v17068 << 0x26)
   t25 = (v17076 | v16847)
   t26 = (v17092 ^ v17090)
   t27 = (v17094 * v17090)
   t28 = (v17105 >> 0x3c)
   t29 = (v17114 >> 0x12)
   t30 = zext<?>(v17127)
   t31 = (v17120 >> (zext<64>(extract<7:0>(v17107)) & 0x3f))
   t32 = (v17139 ^ v17137)
   t33 = (v17141 * v17137)
   t34 = (v17152 >> 0x3c)
   t35 = (v17161 >> 0x12)
   t36 = zext<?>(v17174)
   t37 = (v17167 >> (zext<64>(extract<7:0>(v17154)) & 0x3f))
   t38 = (v17130 ^ v17101)
   t39 = (v17184 * v17090)
   t40 = (v17177 ^ v17148)
   t41 = (v17195 * v17137)
   t42 = (v17202 ^ v17191)
   t43 = (v17213 ^ v17206)
   t44 = concat(0x0, ((v17227 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v17242)
   t46 = (v17265 ^ v17252)
   t47 = (v17267 * v17252)
   t48 = (v17278 >> 0x3c)
   t49 = (v17287 >> 0x12)
   t50 = zext<?>(v17298)
   t51 = (v17291 >> (zext<64>(extract<7:0>(v17280)) & 0x3f))
   t52 = (v17301 ^ v17274)
   t53 = (v17308 * v17252)
   t54 = (v17315 ^ v17191)
   t55 = (v17337 ^ v17330)
   t56 = concat(0x0, ((v17351 == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v17366)
   t58 = (v17371 ^ v17369)
   t59 = (v17373 * v17369)
   t60 = (v17384 >> 0x3c)
   t61 = (v17393 >> 0x12)
   t62 = zext<?>(v17406)
   t63 = (v17399 >> (zext<64>(extract<7:0>(v17386)) & 0x3f))
   t64 = (v17409 ^ v17380)
   t65 = (v17416 * v17369)
   t66 = (v17423 ^ v17191)
   t67 = (v17434 ^ v17427)
   t68 = concat(0x0, ((v17448 == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v17463)
   t70 = concat(extract<63:8>(v17514), (((v17227 == 1) ? 0x1 : 0x0) & ((v17448 == 1) ? 0x1 : 0x0)))
   t71 = zext<?>(v17523)
   t72 = concat(extract<63:8>(v17524), ((((v17227 == 1) ? 0x1 : 0x0) & ((v17448 == 1) ? 0x1 : 0x0)) & ((v17351 == 1) ? 0x1 : 0x0)))
   t73 = (v17583 & v17585)
   t74 = (0x10 + v17581)
   t75 = (v17605 & v17585)
   t76 = (v17614 >> 0x26)
   t77 = zext<?>(v17642)
   t78 = zext<?>(v17909)
   t79 = (v17643 << 0x26)
   t80 = (v17912 | v17607)
   t81 = (v17948 - v17919)
   t82 = zext<?>(v17969)
   t83 = (v19609 | v17970)
   t84 = (v17919 - v19638)
   t85 = (v19665 + v19657)
   t86 = (v19675 * v19616)
   t87 = (v19667 + v19677)
   t88 = concat(0xcead6dd2dd48aa, ((((v17227 == 1) ? 0x1 : 0x0) & ((v17448 == 1) ? 0x1 : 0x0)) & ((v17351 == 1) ? 0x1 : 0x0)))
   t89 = (v20354 - v19751)
   t90 = (v20370 + v20362)
   t91 = (v19751 + v19638)
   t92 = (v20380 + v20390)
   t93 = (v20660 & v20662)
   t94 = (v20671 + 0x20)
   t95 = (v20679 & v20662)
   t96 = zext<?>(v20719)
   t97 = (v20805 << 0x26)
   t98 = (v20813 | v20687)
   t99 = (v20838 - v20820)
  t100 = (v20840 * v19616)
  t101 = (v20863 - v20820)
  t102 = (v20865 - v20848)
  t103 = (v20900 >> 0x26)
  t104 = (0x11 + v20898)
  t105 = (v20909 & v20662)
  t106 = zext<?>(v20926)
  t107 = (v20937 ^ v20935)
  t108 = (v20939 * v20935)
  t109 = (v20965 >> 0x26)
  t110 = (v20976 >> 0x3c)
  t111 = (v20969 >> (zext<64>(extract<7:0>(v20978)) & 0x3f))
  t112 = (v20994 ^ v20992)
  t113 = (v20996 * v20992)
  t114 = (v21007 >> 0x26)
  t115 = (v21018 >> 0x3c)
  t116 = (v21011 >> (zext<64>(extract<7:0>(v21020)) & 0x3f))
  t117 = (v21036 ^ v21034)
  t118 = (v21038 * v21034)
  t119 = (v21049 >> 0x26)
  t120 = (v21060 >> 0x3c)
  t121 = (v21053 >> (zext<64>(extract<7:0>(v21062)) & 0x3f))
  t122 = (v21078 ^ v21076)
  t123 = (v21080 * v21076)
  t124 = (v21091 >> 0x26)
  t125 = (v21102 >> 0x3c)
  t126 = (v21095 >> (zext<64>(extract<7:0>(v21104)) & 0x3f))
  t127 = (v21118 << 0x26)
  t128 = (v21120 | v20911)
  t129 = (v21134 - v21127)
  t130 = (v21136 * v19616)
  t131 = (v21172 - v21144)
  t132 = (v21174 - v21157)
  t133 = (v20985 ^ v20946)
  t134 = (v21205 * v21212)
  t135 = (v21027 ^ v21003)
  t136 = (v21218 * v21225)
  t137 = (v21227 ^ v21214)
  t138 = (v21238 + v21231)
  t139 = (v21069 ^ v21045)
  t140 = (v21259 * v21266)
  t141 = (v21268 ^ v21214)
  t142 = (v21279 ^ v21272)
  t143 = (v21111 ^ v21087)
  t144 = (v21288 * v21295)
  t145 = (v21297 ^ v21214)
  t146 = (v21308 ^ v21301)
  t147 = (v21310 | v21281)
  t148 = concat(0x0, ((v21329 == 1) ? 0x1 : 0x0))
  t149 = (v20898 ^ v21340)
  t150 = (v21342 * v21340)
  t151 = (v21353 >> 0x26)
  t152 = (v21364 >> 0x3c)
  t153 = (v21357 >> (zext<64>(extract<7:0>(v21366)) & 0x3f))
  t154 = (v21373 ^ v21349)
  t155 = (v21380 * v21340)
  t156 = (v21387 ^ v21214)
  t157 = concat(0x0, ((v21413 == 1) ? 0x1 : 0x0))
  t158 = (v21668 ^ v21664)
  t159 = (v21670 * v21664)
  t160 = (v21681 >> 0x12)
  t161 = (v21692 >> 0x3c)
  t162 = (v21685 >> (zext<64>(extract<7:0>(v21694)) & 0x3f))
  t163 = (v21710 ^ v21708)
  t164 = (v21712 * v21708)
  t165 = (v21723 >> 0x12)
  t166 = (v21736 >> 0x3c)
  t167 = (v21729 >> (zext<64>(extract<7:0>(v21738)) & 0x3f))
  t168 = (v21754 ^ v21752)
  t169 = (v21756 * v21752)
  t170 = (v21767 >> 0x12)
  t171 = (v21778 >> 0x3c)
  t172 = (v21771 >> (zext<64>(extract<7:0>(v21780)) & 0x3f))
  t173 = zext<?>(v21794)
  t174 = (v21813 * v21795)
  t175 = (v21819 - v21815)
  t176 = (v21851 + v21815)
  t177 = (v21701 ^ v21677)
  t178 = (v21907 * v21914)
  t179 = (v21745 ^ v21719)
  t180 = (v21920 * v21927)
  t181 = (v21916 ^ v21929)
  t182 = (v21940 ^ v21933)
  t183 = (v21787 ^ v21763)
  t184 = (v21962 * v21752)
  t185 = (v21973 - v21855)
  t186 = (v21983 + v21975)
  t187 = (v21985 + v21649)
  t188 = (v21969 ^ v21929)
  t189 = (v22019 ^ v22012)
  t190 = concat(0x0, ((v22033 == 1) ? 0x1 : 0x0))
  t191 = (v22046 ^ v22044)
  t192 = (v22048 * v22044)
  t193 = concat(extract<63:8>(v21763), 0x52)
  t194 = zext<?>(v22063)
  t195 = (v22059 >> 0x12)
  t196 = (v22073 >> 0x3c)
  t197 = (v22066 >> (zext<64>(extract<7:0>(v22075)) & 0x3f))
  t198 = (v22082 ^ v22055)
  t199 = (v22089 * v22044)
  t200 = (v22096 ^ v21929)
  t201 = (v22107 ^ v22100)
  t202 = (v22028 | v21949)
  t203 = (v22127 | v22109)
  t204 = concat(0x0, ((v22146 == 0) ? 0x1 : 0x0))
  t205 = zext<?>(v22150)
  t206 = (v22162 ^ v22160)
  t207 = (v22164 * v22160)
  t208 = zext<?>(v22177)
  t209 = (v22175 >> 0x12)
  t210 = (v22187 >> 0x3c)
  t211 = (v22180 >> (zext<64>(extract<7:0>(v22189)) & 0x3f))
  t212 = (v22196 ^ v22171)
  t213 = (v22203 * v22160)
  t214 = (v22210 ^ v17191)
  t215 = concat(extract<63:8>(v22227), (((v22146 == 0) ? 0x1 : 0x0) & 0x1))
  t216 = concat(extract<63:8>(v22227), 0x0)
  t217 = (v22223 + v21536)
  t218 = (v22273 + v21632)
  t219 = (v21975 + v22285)
  t220 = (v22577 + v22556)
  t221 = (v22668 - v22649)
  t222 = extract<63:56>(v2048)
  t223 = extract<55:48>(v2048)
  t224 = extract<47:40>(v2048)
  t225 = extract<39:32>(v2048)
  t226 = extract<31:24>(v2048)
  t227 = extract<23:16>(v2048)
  t228 = extract<15:8>(v2048)
  t229 = extract<63:56>(v2050)
  t230 = extract<55:48>(v2050)
  t231 = extract<47:40>(v2050)
  t232 = extract<39:32>(v2050)
  t233 = extract<31:24>(v2050)
  t234 = extract<23:16>(v2050)
  t235 = extract<15:8>(v2050)
  t236 = extract<63:56>(v2054)
  t237 = extract<55:48>(v2054)
  t238 = extract<47:40>(v2054)
  t239 = extract<39:32>(v2054)
  t240 = extract<31:24>(v2054)
  t241 = extract<23:16>(v2054)
  t242 = extract<15:8>(v2054)
  t243 = extract<63:56>(v2058)
  t244 = extract<55:48>(v2058)
  t245 = extract<47:40>(v2058)
  t246 = extract<39:32>(v2058)
  t247 = extract<31:24>(v2058)
  t248 = extract<23:16>(v2058)
  t249 = extract<15:8>(v2058)
  t250 = extract<63:56>(v2056)
  t251 = extract<55:48>(v2056)
  t252 = extract<47:40>(v2056)
  t253 = extract<39:32>(v2056)
  t254 = extract<31:24>(v2056)
  t255 = extract<23:16>(v2056)
  t256 = extract<15:8>(v2056)
  t257 = extract<63:56>(v2051)
  t258 = extract<55:48>(v2051)
  t259 = extract<47:40>(v2051)
  t260 = extract<39:32>(v2051)
  t261 = extract<31:24>(v2051)
  t262 = extract<23:16>(v2051)
  t263 = extract<15:8>(v2051)
  t264 = extract<63:56>(v2053)
  t265 = extract<55:48>(v2053)
  t266 = extract<47:40>(v2053)
  t267 = extract<39:32>(v2053)
  t268 = extract<31:24>(v2053)
  t269 = extract<23:16>(v2053)
  t270 = extract<15:8>(v2053)
  t271 = extract<63:56>(v2055)
  t272 = extract<55:48>(v2055)
  t273 = extract<47:40>(v2055)
  t274 = extract<39:32>(v2055)
  t275 = extract<31:24>(v2055)
  t276 = extract<23:16>(v2055)
  t277 = extract<15:8>(v2055)
  t278 = extract<63:56>(v2057)
  t279 = extract<55:48>(v2057)
  t280 = extract<47:40>(v2057)
  t281 = extract<39:32>(v2057)
  t282 = extract<31:24>(v2057)
  t283 = extract<23:16>(v2057)
  t284 = extract<15:8>(v2057)
  t285 = extract<63:56>(v2403)
  t286 = extract<55:48>(v2403)
  t287 = extract<47:40>(v2403)
  t288 = extract<39:32>(v2403)
  t289 = extract<31:24>(v2403)
  t290 = extract<23:16>(v2403)
  t291 = extract<15:8>(v2403)
  t292 = extract<63:56>(v2059)
  t293 = extract<55:48>(v2059)
  t294 = extract<47:40>(v2059)
  t295 = extract<39:32>(v2059)
  t296 = extract<31:24>(v2059)
  t297 = extract<23:16>(v2059)
  t298 = extract<15:8>(v2059)
  t299 = extract<63:56>(v2049)
  t300 = extract<55:48>(v2049)
  t301 = extract<47:40>(v2049)
  t302 = extract<39:32>(v2049)
  t303 = extract<31:24>(v2049)
  t304 = extract<23:16>(v2049)
  t305 = extract<15:8>(v2049)
  t306 = extract<63:56>(v3800)
  t307 = extract<55:48>(v3800)
  t308 = extract<47:40>(v3800)
  t309 = extract<39:32>(v3800)
  t310 = extract<31:24>(v3800)
  t311 = extract<23:16>(v3800)
  t312 = extract<15:8>(v3800)
  t313 = extract<63:56>(v3813)
  t314 = extract<55:48>(v3813)
  t315 = extract<47:40>(v3813)
  t316 = extract<39:32>(v3813)
  t317 = extract<31:24>(v3813)
  t318 = extract<23:16>(v3813)
  t319 = extract<15:8>(v3813)
  t320 = extract<63:56>(v3826)
  t321 = extract<55:48>(v3826)
  t322 = extract<47:40>(v3826)
  t323 = extract<39:32>(v3826)
  t324 = extract<31:24>(v3826)
  t325 = extract<23:16>(v3826)
  t326 = extract<15:8>(v3826)
  t327 = extract<63:56>(v3852)
  t328 = extract<55:48>(v3852)
  t329 = extract<47:40>(v3852)
  t330 = extract<39:32>(v3852)
  t331 = extract<31:24>(v3852)
  t332 = extract<23:16>(v3852)
  t333 = extract<15:8>(v3852)
  t334 = extract<63:56>(v3891)
  t335 = extract<55:48>(v3891)
  t336 = extract<47:40>(v3891)
  t337 = extract<39:32>(v3891)
  t338 = extract<31:24>(v3891)
  t339 = extract<23:16>(v3891)
  t340 = extract<15:8>(v3891)
  t341 = extract<63:56>(v8677)
  t342 = extract<55:48>(v8677)
  t343 = extract<47:40>(v8677)
  t344 = extract<39:32>(v8677)
  t345 = extract<31:24>(v8677)
  t346 = extract<23:16>(v8677)
  t347 = extract<15:8>(v8677)
  t348 = extract<63:56>(v8814)
  t349 = extract<55:48>(v8814)
  t350 = extract<47:40>(v8814)
  t351 = extract<39:32>(v8814)
  t352 = extract<31:24>(v8814)
  t353 = extract<23:16>(v8814)
  t354 = extract<15:8>(v8814)
  t355 = extract<63:56>(v9732)
  t356 = extract<55:48>(v9732)
  t357 = extract<47:40>(v9732)
  t358 = extract<39:32>(v9732)
  t359 = extract<31:24>(v9732)
  t360 = extract<23:16>(v9732)
  t361 = extract<15:8>(v9732)
  t362 = extract<63:56>(v9745)
  t363 = extract<55:48>(v9745)
  t364 = extract<47:40>(v9745)
  t365 = extract<39:32>(v9745)
  t366 = extract<31:24>(v9745)
  t367 = extract<23:16>(v9745)
  t368 = extract<15:8>(v9745)
  t369 = extract<63:56>(v9154)
  t370 = extract<55:48>(v9154)
  t371 = extract<47:40>(v9154)
  t372 = extract<39:32>(v9154)
  t373 = extract<31:24>(v9154)
  t374 = extract<23:16>(v9154)
  t375 = extract<15:8>(v9154)
  t376 = extract<63:56>(v9234)
  t377 = extract<55:48>(v9234)
  t378 = extract<47:40>(v9234)
  t379 = extract<39:32>(v9234)
  t380 = extract<31:24>(v9234)
  t381 = extract<23:16>(v9234)
  t382 = extract<15:8>(v9234)
  t383 = extract<63:56>(v9890)
  t384 = extract<55:48>(v9890)
  t385 = extract<47:40>(v9890)
  t386 = extract<39:32>(v9890)
  t387 = extract<31:24>(v9890)
  t388 = extract<23:16>(v9890)
  t389 = extract<15:8>(v9890)
  t390 = extract<63:56>(v10369)
  t391 = extract<55:48>(v10369)
  t392 = extract<47:40>(v10369)
  t393 = extract<39:32>(v10369)
  t394 = extract<31:24>(v10369)
  t395 = extract<23:16>(v10369)
  t396 = extract<15:8>(v10369)
  t397 = extract<63:56>(v10409)
  t398 = extract<55:48>(v10409)
  t399 = extract<47:40>(v10409)
  t400 = extract<39:32>(v10409)
  t401 = extract<31:24>(v10409)
  t402 = extract<23:16>(v10409)
  t403 = extract<15:8>(v10409)
  t404 = extract<63:56>(v10620)
  t405 = extract<55:48>(v10620)
  t406 = extract<47:40>(v10620)
  t407 = extract<39:32>(v10620)
  t408 = extract<31:24>(v10620)
  t409 = extract<23:16>(v10620)
  t410 = extract<15:8>(v10620)
  t411 = extract<63:56>(v10646)
  t412 = extract<55:48>(v10646)
  t413 = extract<47:40>(v10646)
  t414 = extract<39:32>(v10646)
  t415 = extract<31:24>(v10646)
  t416 = extract<23:16>(v10646)
  t417 = extract<15:8>(v10646)
  t418 = extract<63:56>(v10659)
  t419 = extract<55:48>(v10659)
  t420 = extract<47:40>(v10659)
  t421 = extract<39:32>(v10659)
  t422 = extract<31:24>(v10659)
  t423 = extract<23:16>(v10659)
  t424 = extract<15:8>(v10659)
  t425 = extract<63:56>(v10685)
  t426 = extract<55:48>(v10685)
  t427 = extract<47:40>(v10685)
  t428 = extract<39:32>(v10685)
  t429 = extract<31:24>(v10685)
  t430 = extract<23:16>(v10685)
  t431 = extract<15:8>(v10685)
  t432 = extract<63:56>(v10711)
  t433 = extract<55:48>(v10711)
  t434 = extract<47:40>(v10711)
  t435 = extract<39:32>(v10711)
  t436 = extract<31:24>(v10711)
  t437 = extract<23:16>(v10711)
  t438 = extract<15:8>(v10711)
  t439 = extract<31:0>(v2055)
  t440 = extract<63:56>(v10725)
  t441 = extract<55:48>(v10725)
  t442 = extract<47:40>(v10725)
  t443 = extract<39:32>(v10725)
  t444 = extract<63:56>(v10751)
  t445 = extract<55:48>(v10751)
  t446 = extract<47:40>(v10751)
  t447 = extract<39:32>(v10751)
  t448 = extract<31:24>(v10751)
  t449 = extract<23:16>(v10751)
  t450 = extract<15:8>(v10751)
  t451 = extract<63:56>(v10777)
  t452 = extract<55:48>(v10777)
  t453 = extract<47:40>(v10777)
  t454 = extract<39:32>(v10777)
  t455 = extract<31:24>(v10777)
  t456 = extract<23:16>(v10777)
  t457 = extract<15:8>(v10777)
  t458 = extract<63:56>(v10790)
  t459 = extract<55:48>(v10790)
  t460 = extract<47:40>(v10790)
  t461 = extract<39:32>(v10790)
  t462 = extract<31:24>(v10790)
  t463 = extract<23:16>(v10790)
  t464 = extract<15:8>(v10790)
  t465 = extract<63:56>(v10829)
  t466 = extract<55:48>(v10829)
  t467 = extract<47:40>(v10829)
  t468 = extract<39:32>(v10829)
  t469 = extract<31:24>(v10829)
  t470 = extract<23:16>(v10829)
  t471 = extract<15:8>(v10829)
  t472 = extract<63:56>(v16662)
  t473 = extract<55:48>(v16662)
  t474 = extract<47:40>(v16662)
  t475 = extract<39:32>(v16662)
  t476 = extract<31:24>(v16662)
  t477 = extract<23:16>(v16662)
  t478 = extract<15:8>(v16662)
  t479 = extract<63:56>(v16722)
  t480 = extract<55:48>(v16722)
  t481 = extract<47:40>(v16722)
  t482 = extract<39:32>(v16722)
  t483 = extract<31:24>(v16722)
  t484 = extract<23:16>(v16722)
  t485 = extract<15:8>(v16722)
  t486 = (v16776 - v16840)
  t487 = (v17014 - v16662)
  t488 = (extract<31:0>(v16854) + zext<?>(v17018))
  t489 = (v16847 - v16840)
  t490 = ((v17024 + extract<31:0>(v16918)) + zext<?>(v17035))
  t491 = ((v17041 + 0xffffffff) + 0x1)
  t492 = (v17058 - 0x3596a98)
  t493 = extract<31:0>(v17107)
  t494 = extract<31:0>(v17154)
  t495 = extract<63:56>(v17222)
  t496 = extract<55:48>(v17222)
  t497 = extract<47:40>(v17222)
  t498 = extract<39:32>(v17222)
  t499 = extract<31:24>(v17222)
  t500 = extract<23:16>(v17222)
  t501 = extract<15:8>(v17222)
  t502 = extract<31:0>(v17240)
  t503 = ((v17227 == 1) ? 0x1 : 0x0)
  t504 = extract<63:56>(v17083)
  t505 = extract<55:48>(v17083)
  t506 = extract<47:40>(v17083)
  t507 = extract<39:32>(v17083)
  t508 = extract<31:24>(v17083)
  t509 = extract<23:16>(v17083)
  t510 = extract<15:8>(v17083)
  t511 = extract<31:0>(v17280)
  t512 = extract<63:56>(v17191)
  t513 = extract<55:48>(v17191)
  t514 = extract<47:40>(v17191)
  t515 = extract<39:32>(v17191)
  t516 = extract<31:24>(v17191)
  t517 = extract<23:16>(v17191)
  t518 = extract<15:8>(v17191)
  t519 = extract<63:56>(v17346)
  t520 = extract<55:48>(v17346)
  t521 = extract<47:40>(v17346)
  t522 = extract<39:32>(v17346)
  t523 = extract<31:24>(v17346)
  t524 = extract<23:16>(v17346)
  t525 = extract<15:8>(v17346)
  t526 = extract<31:0>(v17364)
  t527 = extract<31:0>(v17386)
  t528 = extract<63:56>(v17443)
  t529 = extract<55:48>(v17443)
  t530 = extract<47:40>(v17443)
  t531 = extract<39:32>(v17443)
  t532 = extract<31:24>(v17443)
  t533 = extract<23:16>(v17443)
  t534 = extract<15:8>(v17443)
  t535 = extract<31:0>(v17461)
  t536 = ((v17448 == 1) ? 0x1 : 0x0)
  t537 = extract<31:0>(v17516)
  t538 = ((v17351 == 1) ? 0x1 : 0x0)
  t539 = extract<63:56>(v17587)
  t540 = extract<55:48>(v17587)
  t541 = extract<47:40>(v17587)
  t542 = extract<39:32>(v17587)
  t543 = extract<31:24>(v17587)
  t544 = extract<23:16>(v17587)
  t545 = extract<15:8>(v17587)
  t546 = extract<63:56>(v17616)
  t547 = extract<55:48>(v17616)
  t548 = extract<47:40>(v17616)
  t549 = extract<39:32>(v17616)
  t550 = extract<31:24>(v17616)
  t551 = extract<23:16>(v17616)
  t552 = extract<15:8>(v17616)
  t553 = (v17607 - v17587)
  t554 = (extract<31:0>(v17616) + zext<?>(v17636))
  t555 = (((v17227 == 1) ? 0x1 : 0x0) & ((v17448 == 1) ? 0x1 : 0x0))
  t556 = zext<?>(v17908)
  t557 = extract<63:56>(v17950)
  t558 = extract<55:48>(v17950)
  t559 = extract<47:40>(v17950)
  t560 = extract<39:32>(v17950)
  t561 = extract<31:24>(v17950)
  t562 = extract<23:16>(v17950)
  t563 = extract<15:8>(v17950)
  t564 = (v17909 & v17366)
  t565 = extract<63:56>(v17970)
  t566 = extract<55:48>(v17970)
  t567 = extract<47:40>(v17970)
  t568 = extract<39:32>(v17970)
  t569 = extract<31:24>(v17969)
  t570 = extract<23:16>(v17969)
  t571 = extract<15:8>(v17969)
  t572 = extract<63:56>(v19616)
  t573 = extract<55:48>(v19616)
  t574 = extract<47:40>(v19616)
  t575 = extract<39:32>(v19616)
  t576 = extract<31:24>(v19616)
  t577 = extract<23:16>(v19616)
  t578 = extract<15:8>(v19616)
  t579 = extract<63:56>(v19898)
  t580 = extract<55:48>(v19898)
  t581 = extract<47:40>(v19898)
  t582 = extract<39:32>(v19898)
  t583 = extract<31:24>(v19898)
  t584 = extract<23:16>(v19898)
  t585 = extract<15:8>(v19898)
  t586 = (v20687 - v20664)
  t587 = (extract<31:0>(v17616) + zext<?>(v20713))
  t588 = extract<63:56>(v20820)
  t589 = extract<55:48>(v20820)
  t590 = extract<47:40>(v20820)
  t591 = extract<39:32>(v20820)
  t592 = extract<31:24>(v20820)
  t593 = extract<23:16>(v20820)
  t594 = extract<15:8>(v20820)
  t595 = extract<63:56>(v20848)
  t596 = extract<55:48>(v20848)
  t597 = extract<47:40>(v20848)
  t598 = extract<39:32>(v20848)
  t599 = extract<31:24>(v20848)
  t600 = extract<23:16>(v20848)
  t601 = extract<15:8>(v20848)
  t602 = extract<63:56>(v20883)
  t603 = extract<55:48>(v20883)
  t604 = extract<47:40>(v20883)
  t605 = extract<39:32>(v20883)
  t606 = extract<31:24>(v20883)
  t607 = extract<23:16>(v20883)
  t608 = extract<15:8>(v20883)
  t609 = (v20911 - 0x11)
  t610 = (extract<31:0>(v20902) + zext<?>(v20920))
  t611 = extract<63:56>(v21127)
  t612 = extract<55:48>(v21127)
  t613 = extract<47:40>(v21127)
  t614 = extract<39:32>(v21127)
  t615 = extract<31:24>(v21127)
  t616 = extract<23:16>(v21127)
  t617 = extract<15:8>(v21127)
  t618 = extract<63:56>(v21157)
  t619 = extract<55:48>(v21157)
  t620 = extract<47:40>(v21157)
  t621 = extract<39:32>(v21157)
  t622 = extract<31:24>(v21157)
  t623 = extract<23:16>(v21157)
  t624 = extract<15:8>(v21157)
  t625 = extract<63:56>(v21190)
  t626 = extract<55:48>(v21190)
  t627 = extract<47:40>(v21190)
  t628 = extract<39:32>(v21190)
  t629 = extract<31:24>(v21190)
  t630 = extract<23:16>(v21190)
  t631 = extract<15:8>(v21190)
  t632 = extract<63:56>(v21240)
  t633 = extract<55:48>(v21240)
  t634 = extract<47:40>(v21240)
  t635 = extract<39:32>(v21240)
  t636 = extract<31:24>(v21240)
  t637 = extract<23:16>(v21240)
  t638 = extract<15:8>(v21240)
  t639 = extract<31:0>(v21331)
  t640 = (v21391 - v21398)
  t641 = (extract<31:0>(v21415) & extract<31:0>(v21331))
  t642 = extract<63:56>(v21795)
  t643 = extract<55:48>(v21795)
  t644 = extract<47:40>(v21795)
  t645 = extract<39:32>(v21795)
  t646 = extract<31:24>(v21794)
  t647 = extract<23:16>(v21794)
  t648 = extract<15:8>(v21794)
  t649 = extract<63:56>(v21855)
  t650 = extract<55:48>(v21855)
  t651 = extract<47:40>(v21855)
  t652 = extract<39:32>(v21855)
  t653 = extract<31:24>(v21855)
  t654 = extract<23:16>(v21855)
  t655 = extract<15:8>(v21855)
  t656 = extract<63:56>(v21942)
  t657 = extract<55:48>(v21942)
  t658 = extract<47:40>(v21942)
  t659 = extract<39:32>(v21942)
  t660 = extract<31:24>(v21942)
  t661 = extract<23:16>(v21942)
  t662 = extract<15:8>(v21942)
  t663 = extract<63:56>(v21993)
  t664 = extract<55:48>(v21993)
  t665 = extract<47:40>(v21993)
  t666 = extract<39:32>(v21993)
  t667 = extract<31:24>(v21993)
  t668 = extract<23:16>(v21993)
  t669 = extract<15:8>(v21993)
  t670 = extract<31:0>(v22035)
  t671 = extract<31:0>(v22061)
  t672 = extract<63:56>(v22109)
  t673 = extract<55:48>(v22109)
  t674 = extract<47:40>(v22109)
  t675 = extract<39:32>(v22109)
  t676 = extract<31:24>(v22109)
  t677 = extract<23:16>(v22109)
  t678 = extract<15:8>(v22109)
  t679 = extract<31:0>(v22148)
  t680 = extract<63:56>(v22285)
  t681 = extract<55:48>(v22285)
  t682 = extract<47:40>(v22285)
  t683 = extract<39:32>(v22285)
  t684 = extract<31:24>(v22285)
  t685 = extract<23:16>(v22285)
  t686 = extract<15:8>(v22285)
  t687 = extract<63:56>(v22649)
  t688 = extract<55:48>(v22649)
  t689 = extract<47:40>(v22649)
  t690 = extract<39:32>(v22649)
  t691 = extract<31:24>(v22649)
  t692 = extract<23:16>(v22649)
  t693 = extract<15:8>(v22649)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141958ad2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14061f41d: mov rbp, rsp
    rbp = v2770;

    // 0x14061f42e: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x14061f436: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14061f445: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14061f476: mov r8, r12
    r8 = v2850;

    // 0x14061f479: xor r8, rax
    r8 = v2852;

    // 0x14061f480: mov rdx, r8
    rdx = v2863;

    // 0x14061f492: mov rdi, r8
    rdi = v2863;

    // 0x14061f4be: mov r8, r12
    r8 = v2850;

    // 0x14061f4c1: xor r8, rax
    r8 = v2934;

    // 0x14061f4c8: mov rdx, r8
    rdx = v2945;

    // 0x14061f4cf: mov r9, r8
    r9 = v2945;

    // 0x14061f506: mov r8, r12
    r8 = v2850;

    // 0x14061f509: xor r8, rax
    r8 = v3012;

    // 0x14061f510: mov rdx, r8
    rdx = v3023;

    // 0x14061f517: mov r9, r8
    r9 = v3023;

    // 0x14061f55e: mov r8, r12
    r8 = v2850;

    // 0x14061f561: xor r8, rax
    r8 = v3117;

    // 0x14061f568: mov rdx, r8
    rdx = v3128;

    // 0x14061f56f: mov r9, r8
    r9 = v3128;

    // 0x14061f5b0: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2831;

    // 0x14061f5b8: imul rcx, rax
    rcx = v3231;

    // 0x14061f5ce: mov r8, rdx
    r8 = v3254;

    // 0x14061f5f7: add r15, rsi
    r15 = v3325;

    // 0x14061f63c: mov rax, r13
    rax = v2818;

    // 0x14061f643: mov rbx, rdi
    rbx = v3229;

    // 0x14061f653: mov r15, r12
    r15 = v2850;

    // 0x14061f656: xor r15, r14
    r15 = v3436;

    // 0x14061f65d: mov rsi, r15
    rsi = v3447;

    // 0x14061f668: mov r11, r15
    r11 = v3447;

    // 0x14061f693: mov r14, r12
    r14 = v2850;

    // 0x14061f696: xor r14, rbx
    r14 = v3516;

    // 0x14061f69d: mov rsi, r14
    rsi = v3527;

    // 0x14061f6a4: mov r10, r14
    r10 = v3527;

    // 0x14061f6d2: mov r14, r12
    r14 = v2850;

    // 0x14061f6dc: xor r14, r11
    r14 = v3587;

    // 0x14061f6e3: mov rsi, r14
    rsi = v3609;

    // 0x14061f6ea: mov r15, r14
    r15 = v3609;

    // 0x14061f71c: imul r11, qword ptr [rbp - 0x38]
    r11 = v3684;

    // 0x14061f750: xor r12, rbx
    r12 = v3743;

    // 0x14061f757: mov rsi, r12
    rsi = v3752;

    // 0x14061f75e: mov r15, r12
    r15 = v3752;

    // 0x14061f76b: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2673;

    // 0x14061f772: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x14061f77c: mov rax, qword ptr [rsi + 8]
    rax = v2048;

    // 0x14061f787: mov rcx, qword ptr [rsi + 0x30]
    rcx = v2050;

    // 0x14061f792: mov rcx, qword ptr [rsi + 0x88]
    rcx = v2058;

    // 0x14061f7a0: mov rcx, qword ptr [rsi + 0xc0]
    rcx = v2390;

    // 0x14061f7ae: mov rcx, qword ptr [rsi + 0xe8]
    rcx = v2051;

    // 0x14061f7d8: mov rcx, qword ptr [rsi + 0x170]
    rcx = v2049;

    // 0x14061f80c: mov rax, qword ptr [rbp - 0x28]
    rax = v3337;

    // 0x14061f83b: mov r10, qword ptr [rbp - 0x48]
    r10 = v2803;

    // 0x14061f83f: mov rax, r10
    rax = v3991;

    // 0x14061f869: add rcx, r9
    rcx = v4026;

    // 0x14061f876: mov r14, qword ptr [rbp - 0x50]
    r14 = v2818;

    // 0x14061f87d: mov rax, qword ptr [rbp - 0x18]
    rax = v2831;

    // 0x14061f881: mov rdi, rax
    rdi = v4066;

    // 0x14061f8a1: mov r8, rax
    r8 = v4066;

    // 0x14061f8a4: mov r12, rax
    r12 = v4066;

    // 0x14061f8be: add rdi, r9
    rdi = v4123;

    // 0x14061f8c1: mov r13, qword ptr [rbp - 0x38]
    r13 = v3211;

    // 0x14061f8c5: imul rsi, r13
    rsi = v4080;

    // 0x14061f8d9: mov r15, r10
    r15 = v3991;

    // 0x14061f8e2: mov r10, qword ptr [rbp - 0x30]
    r10 = v3254;

    // 0x14061f8ea: add rdx, r8
    rdx = v4173;

    // 0x14061f902: mov rax, qword ptr [rsi + rdx]
    rax = v3934;

    // 0x14061f928: imul rdi, r13
    rdi = v4242;

    // 0x14061f92c: mov r11, qword ptr [rbp - 0x20]
    r11 = v3271;

    // 0x14061f940: add rdx, rsi
    rdx = v4274;

    // 0x14061f96f: imul rdi, r13
    rdi = v4326;

    // 0x14061f97c: mov rax, r15
    rax = v4163;

    // 0x14061f986: mov rcx, r10
    rcx = v4181;

    // 0x14061f989: add rdx, rsi
    rdx = v4358;

    // 0x14061f9b9: imul rdi, r13
    rdi = v4403;

    // 0x14061f9fe: imul r9, r13
    r9 = v4476;

    // 0x14061fa12: add rdx, rdi
    rdx = v4506;

    // 0x14061fa45: imul r9, r13
    r9 = v4566;

    // 0x14061fa76: mov r9, r12
    r9 = v4099;

    // 0x14061fa9a: add rsi, r11
    rsi = v4678;

    // 0x14061fabc: mov rdi, r12
    rdi = v4099;

    // 0x14061fae4: mov r9, rbx
    r9 = v4036;

    // 0x14061fae7: add rdi, r8
    rdi = v4752;

    // 0x14061fb0e: mov rdi, r12
    rdi = v4099;

    // 0x14061fb2e: mov r10, r14
    r10 = v4057;

    // 0x14061fb31: mov rbx, r9
    rbx = v4764;

    // 0x14061fb3f: add rsi, r8
    rsi = v4858;

    // 0x14061fb53: imul r8, r13
    r8 = v4884;

    // 0x14061fb7e: mov r14, rcx
    r14 = v4370;

    // 0x14061fb88: mov rax, qword ptr [rbp - 0xc0]
    rax = v4700;

    // 0x14061fbab: mov rsi, r12
    rsi = v4099;

    // 0x14061fbcf: add rdx, rdi
    rdx = v5023;

    // 0x14061fbea: mov rdx, r12
    rdx = v4099;

    // 0x14061fbfa: mov rbx, r8
    rbx = v5045;

    // 0x14061fbfd: xor rbx, r13
    rbx = v5066;

    // 0x14061fc04: mov rsi, rbx
    rsi = v5077;

    // 0x14061fc0b: mov r14, rbx
    r14 = v5077;

    // 0x14061fc33: mov r15, r8
    r15 = v5045;

    // 0x14061fc36: xor r15, rdx
    r15 = v5122;

    // 0x14061fc3d: mov rsi, r15
    rsi = v5133;

    // 0x14061fc44: mov r12, r15
    r12 = v5133;

    // 0x14061fc65: mov rdi, r14
    rdi = v5175;

    // 0x14061fc81: mov r14, rcx
    r14 = v5226;

    // 0x14061fc95: mov r12, r8
    r12 = v5045;

    // 0x14061fc9c: xor r8, rdx
    r8 = v5241;

    // 0x14061fca3: mov rsi, r8
    rsi = v5263;

    // 0x14061fcaa: mov rbx, r8
    rbx = v5263;

    // 0x14061fcbf: mov r15, rdi
    r15 = v5197;

    // 0x14061fce8: mov rdi, rsi
    rdi = v5364;

    // 0x14061fcfc: mov r8, r12
    r8 = v5243;

    // 0x14061fcff: xor r8, rdx
    r8 = v5379;

    // 0x14061fd06: mov rsi, r8
    rsi = v5390;

    // 0x14061fd0d: mov rbx, r8
    rbx = v5390;

    // 0x14061fd3e: mov r8, rcx
    r8 = v5468;

    // 0x14061fd52: mov r15, qword ptr [rbp - 0x50]
    r15 = v2818;

    // 0x14061fd59: mov r10, qword ptr [rbp - 0x18]
    r10 = v2831;

    // 0x14061fd5d: mov rdx, r10
    rdx = v5494;

    // 0x14061fd70: mov r12, qword ptr [rbp - 0x28]
    r12 = v4764;

    // 0x14061fd7b: add rcx, rsi
    rcx = v5522;

    // 0x14061fd7e: mov rdx, r8
    rdx = v5470;

    // 0x14061fd8f: or r14, rdx
    r14 = v5558;

    // 0x14061fd99: imul r9, r14
    r9 = v5114;

    // 0x14061fdad: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2803;

    // 0x14061fdb7: mov r13, qword ptr [rbp - 0x30]
    r13 = v3254;

    // 0x14061fdbf: add rax, rdx
    rax = v5615;

    // 0x14061fdc5: add r11, qword ptr [rbp - 0x58]
    r11 = v5637;

    // 0x14061fdcd: add r11, qword ptr [rbp - 0x100]
    r11 = v4918;

    // 0x14061fdef: mov rax, r10
    rax = v5494;

    // 0x14061fdf2: mov r14, r10
    r14 = v5494;

    // 0x14061fe05: mov r8, qword ptr [rbp - 0x10]
    r8 = v3997;

    // 0x14061fe1d: add rax, rdx
    rax = v5721;

    // 0x14061fe29: mov r10, qword ptr [rbp - 0x68]
    r10 = v5045;

    // 0x14061fe32: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4700;

    // 0x14061fe43: mov rdi, rcx
    rdi = v5758;

    // 0x14061feb8: mov r9, qword ptr [rbp - 0x50]
    r9 = v2818;

    // 0x14061febf: mov rdi, r14
    rdi = v5689;

    // 0x14061fec2: mov rcx, r14
    rcx = v5689;

    // 0x14061fee9: add rcx, rdx
    rcx = v5994;

    // 0x14061fef9: mov rax, r14
    rax = v5689;

    // 0x14061ff20: mov rax, rdi
    rax = v5962;

    // 0x14061ff30: mov r10, rcx
    r10 = v6047;

    // 0x14061ff33: mov rsi, rcx
    rsi = v6047;

    // 0x14061ff36: xor rsi, r12
    rsi = v6068;

    // 0x14061ff3d: mov r15, rsi
    r15 = v6081;

    // 0x14061ff44: mov r13, rsi
    r13 = v6081;

    // 0x14061ff75: mov rsi, r10
    rsi = v6070;

    // 0x14061ff78: mov rbx, r10
    rbx = v6070;

    // 0x14061ff7b: xor rsi, rdi
    rsi = v6137;

    // 0x14061ff82: mov rax, rsi
    rax = v6150;

    // 0x14061ff89: mov r12, rsi
    r12 = v6150;

    // 0x14061ffbb: mov rsi, rbx
    rsi = v6141;

    // 0x14061ffbe: mov r8, rbx
    r8 = v6141;

    // 0x14061ffc1: xor rsi, r9
    rsi = v6212;

    // 0x14061ffc8: mov rdi, rsi
    rdi = v6225;

    // 0x14061ffcf: mov r13, rsi
    r13 = v6225;

    // 0x14061fff7: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5565;

    // 0x14061fffe: imul r14, r9
    r14 = v6035;

    // 0x14062001e: mov rdi, r8
    rdi = v6216;

    // 0x140620021: mov r13, r8
    r13 = v6216;

    // 0x140620024: xor rdi, rax
    rdi = v6318;

    // 0x14062002b: mov rsi, rdi
    rsi = v6331;

    // 0x140620032: mov r8, rdi
    r8 = v6331;

    // 0x140620080: add rax, r15
    rax = v6436;

    // 0x14062008c: mov r11, qword ptr [rbp - 0x48]
    r11 = v2803;

    // 0x140620096: mov r14, qword ptr [rbp - 0x30]
    r14 = v3254;

    // 0x14062009e: add rdx, rax
    rdx = v6480;

    // 0x1406200ab: mov rbx, qword ptr [rax + rdx]
    rbx = v5657;

    // 0x1406200bd: mov r10, qword ptr [rbp - 0x50]
    r10 = v2818;

    // 0x1406200c4: mov r8, qword ptr [rbp - 0x18]
    r8 = v2831;

    // 0x1406200c8: mov rdx, r8
    rdx = v6528;

    // 0x1406200db: imul rsi, r9
    rsi = v6542;

    // 0x1406200ec: mov rdi, r8
    rdi = v6528;

    // 0x1406200ef: mov r9, r8
    r9 = v6528;

    // 0x140620110: add rdi, r8
    rdi = v6589;

    // 0x140620126: add rax, rdi
    rax = v6631;

    // 0x14062013d: mov rsi, rbx
    rsi = v6504;

    // 0x140620161: add rsi, rdi
    rsi = v6690;

    // 0x1406201a4: add rdi, rdx
    rdi = v6764;

    // 0x1406201b5: mov r14, qword ptr [rbp - 0x58]
    r14 = v4210;

    // 0x1406201b9: mov r9, r14
    r9 = v6786;

    // 0x1406201bc: xor r9, r8
    r9 = v6784;

    // 0x1406201c3: mov rsi, r9
    rsi = v6797;

    // 0x1406201ca: mov rax, r9
    rax = v6797;

    // 0x1406201f1: mov rdi, r14
    rdi = v6786;

    // 0x1406201f4: xor rdi, rdx
    rdi = v6841;

    // 0x1406201fb: mov rsi, rdi
    rsi = v6852;

    // 0x140620202: mov r11, rdi
    r11 = v6852;

    // 0x140620228: mov rdi, r14
    rdi = v6786;

    // 0x14062022b: xor rdi, rdx
    rdi = v6907;

    // 0x140620232: mov rsi, rdi
    rsi = v6918;

    // 0x140620239: mov r9, rdi
    r9 = v6918;

    // 0x140620268: mov rdi, r14
    rdi = v6786;

    // 0x14062026b: xor rdi, rdx
    rdi = v6978;

    // 0x140620272: mov rsi, rdi
    rsi = v6989;

    // 0x140620279: mov r9, rdi
    r9 = v6989;

    // 0x14062029e: mov rdx, r11
    rdx = v6903;

    // 0x1406202d3: mov rcx, r14
    rcx = v6786;

    // 0x1406202d6: xor rcx, rdx
    rcx = v7104;

    // 0x1406202dd: mov rsi, rcx
    rsi = v7115;

    // 0x1406202e4: mov rdi, rcx
    rdi = v7115;

    // 0x1406202e7: mov r8, rcx
    r8 = v7115;

    // 0x140620329: mov rax, qword ptr [rbp - 0x88]
    rax = v5450;

    // 0x140620344: mov r8, qword ptr [rbp - 0x68]
    r8 = v5045;

    // 0x140620348: xor r8, rdi
    r8 = v7231;

    // 0x14062034f: mov rsi, r8
    rsi = v7242;

    // 0x140620356: mov rax, r8
    rax = v7242;

    // 0x140620364: mov r9, qword ptr [rbp - 0x20]
    r9 = v5351;

    // 0x14062037d: sub rax, rbx
    rax = v7306;

    // 0x14062038a: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2850;

    // 0x140620391: xor rdi, rdx
    rdi = v7321;

    // 0x140620398: mov rsi, rdi
    rsi = v7332;

    // 0x14062039f: mov r8, rdi
    r8 = v7332;

    // 0x1406203d9: xor r13, rax
    r13 = v7404;

    // 0x1406203e0: mov rsi, r13
    rsi = v7413;

    // 0x1406203e7: mov rdx, r13
    rdx = v7413;

    // 0x140620403: mov rax, rdx
    rax = v7459;

    // 0x140620419: mov r12, r8
    r12 = v7386;

    // 0x14062041c: sub r12, rdx
    r12 = v7496;

    // 0x140620431: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2818;

    // 0x140620435: mov r11, qword ptr [rbp - 0x30]
    r11 = v3254;

    // 0x140620440: add rdx, r12
    rdx = v7516;

    // 0x140620451: sub r15, rdx
    r15 = v7561;

    // 0x140620458: mov rcx, rax
    rcx = v7466;

    // 0x14062045b: sub rcx, rdx
    rcx = v7575;

    // 0x14062045e: sub rcx, r15
    rcx = v7577;

    // 0x140620478: mov rax, qword ptr [rbp - 0x70]
    rax = v6504;

    // 0x14062047c: mov r9, rax
    r9 = v7605;

    // 0x140620486: mov rsi, r9
    rsi = v7616;

    // 0x14062048d: mov rdi, r9
    rdi = v7616;

    // 0x1406204af: mov r9, rax
    r9 = v7605;

    // 0x1406204b2: mov r8, rax
    r8 = v7605;

    // 0x1406204bc: mov rsi, r9
    rsi = v7675;

    // 0x1406204c3: mov r13, r9
    r13 = v7675;

    // 0x1406204d8: mov rax, qword ptr [rbp - 0x40]
    rax = v6405;

    // 0x140620513: mov r9, r8
    r9 = v7666;

    // 0x14062051d: mov rsi, r9
    rsi = v7798;

    // 0x140620524: mov r13, r9
    r13 = v7798;

    // 0x14062055e: mov r9, r8
    r9 = v7666;

    // 0x140620568: mov rsi, r9
    rsi = v7886;

    // 0x14062056f: mov r13, r9
    r13 = v7886;

    // 0x140620589: mov rax, qword ptr [rbp - 0x30]
    rax = v3254;

    // 0x1406205bb: mov rsi, r8
    rsi = v7666;

    // 0x1406205c5: mov rax, rsi
    rax = v7994;

    // 0x1406205cc: mov r13, rsi
    r13 = v7994;

    // 0x1406205e7: mov r14, qword ptr [rbp - 0x10]
    r14 = v7542;

    // 0x1406205eb: sub r13, r14
    r13 = v8040;

    // 0x1406205ee: sub r13, r15
    r13 = v8049;

    // 0x1406205f1: mov r9, qword ptr [rbp - 0x78]
    r9 = v7739;

    // 0x1406205f5: sub r13, r9
    r13 = v8057;

    // 0x14062060f: mov r13, qword ptr [rbp - 0xc8]
    r13 = v2850;

    // 0x140620616: xor r13, rax
    r13 = v8085;

    // 0x14062061d: mov rsi, r13
    rsi = v8096;

    // 0x140620624: mov rdx, r13
    rdx = v8096;

    // 0x140620647: mov rax, rdx
    rax = v8140;

    // 0x14062064a: sub rax, r14
    rax = v8158;

    // 0x14062065c: sub rax, r15
    rax = v8160;

    // 0x14062065f: sub rax, r9
    rax = v8192;

    // 0x140620662: sub rax, rdi
    rax = v8200;

    // 0x140620672: add rbx, qword ptr [rbp - 0x118]
    rbx = v3787;

    // 0x140620679: add rbx, qword ptr [rbp - 0x80]
    rbx = v8226;

    // 0x14062067d: add rbx, r12
    rbx = v8234;

    // 0x140620680: add rbx, r15
    rbx = v8242;

    // 0x140620683: add rbx, r9
    rbx = v8250;

    // 0x140620686: add rbx, rdi
    rbx = v8258;

    // 0x140620696: mov r12, qword ptr [rbp - 0x28]
    r12 = v4764;

    // 0x1406206a6: add rdx, rcx
    rdx = v8276;

    // 0x1406206ad: mov r13, qword ptr [rbp - 0x58]
    r13 = v7191;

    // 0x1406206b1: mov rcx, r13
    rcx = v8327;

    // 0x1406206b4: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3800;

    // 0x1406206e5: mov r10, qword ptr [rbp - 0x68]
    r10 = v5045;

    // 0x1406206e9: mov r9, r10
    r9 = v8351;

    // 0x1406206ec: xor r9, rdi
    r9 = v8349;

    // 0x1406206f3: mov rsi, r9
    rsi = v8362;

    // 0x1406206fa: mov rdx, r9
    rdx = v8362;

    // 0x14062071b: mov rcx, r10
    rcx = v8351;

    // 0x14062071e: xor rcx, rdi
    rcx = v8408;

    // 0x140620725: mov rsi, rcx
    rsi = v8419;

    // 0x14062072c: mov r11, rcx
    r11 = v8419;

    // 0x14062072f: mov r9, rcx
    r9 = v8419;

    // 0x140620739: shr r11, cl
    r11 = v8438;

    // 0x140620760: add rax, r8
    rax = v8331;

    // 0x14062076d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2803;

    // 0x140620771: mov rdx, rdi
    rdx = v8501;

    // 0x14062077e: mov r9, rdi
    r9 = v8501;

    // 0x140620793: mov rdx, r15
    rdx = v8345;

    // 0x140620796: sub rdx, r8
    rdx = t1;

    // 0x1406207a0: add rcx, rdx
    rcx = t2;

    // 0x1406207a3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7277;

    // 0x1406207ab: add rax, rcx
    rax = v8491;

    // 0x1406207ae: sub r15, rcx
    r15 = v8345;

    // 0x1406207b1: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7721;

    // 0x1406207b5: or rsi, qword ptr [rbp - 0x18]
    rsi = v7524;

    // 0x1406207bd: or rsi, qword ptr [rbp - 0x10]
    rsi = v8170;

    // 0x1406207c5: or r12, qword ptr [rbp - 0x38]
    r12 = v3211;

    // 0x1406207c9: mov r10, r12
    r10 = v8657;

    // 0x1406207cc: or r10, rsi
    r10 = v8664;

    // 0x1406207d3: add r15, rax
    r15 = v8603;

    // 0x1406207dd: mov rax, r13
    rax = v8327;

    // 0x1406207e0: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3813;

    // 0x1406207f9: add rsi, rcx
    rsi = v8698;

    // 0x1406207fc: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6504;

    // 0x140620800: sub rdi, rcx
    rdi = t3;

    // 0x140620811: add rdi, rbx
    rdi = v8720;

    // 0x140620818: add rsi, rdi
    rsi = v8710;

    // 0x14062081b: sub rbx, rdi
    rbx = v8730;

    // 0x140620828: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2850;

    // 0x14062082f: mov r9, rdi
    r9 = v8764;

    // 0x140620832: xor r9, r8
    r9 = v8762;

    // 0x140620839: mov rax, r9
    rax = v8775;

    // 0x140620840: mov r15, r9
    r15 = v8775;

    // 0x140620854: add rbx, rsi
    rbx = v8746;

    // 0x140620865: mov rcx, rdi
    rcx = v8764;

    // 0x140620868: xor rcx, rsi
    rcx = v8833;

    // 0x14062086f: mov rax, rcx
    rax = v8844;

    // 0x140620876: mov rdi, rcx
    rdi = v8844;

    // 0x140620879: mov rbx, rcx
    rbx = v8844;

    // 0x1406208ba: mov r14, qword ptr [rbp - 0x48]
    r14 = v2803;

    // 0x1406208c4: mov rdi, r14
    rdi = v8938;

    // 0x1406208cb: mov r15, rax
    r15 = v8919;

    // 0x1406208f0: mov rdx, r14
    rdx = v8938;

    // 0x140620939: mov rax, qword ptr [rbp - 0x158]
    rax = v3826;

    // 0x140620940: sub r15, rax
    r15 = t4;

    // 0x140620943: mov r14, qword ptr [rbp - 0x28]
    r14 = v8286;

    // 0x14062094b: add r15, rax
    r15 = v9138;

    // 0x14062094e: mov rax, r13
    rax = v8327;

    // 0x140620951: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3852;

    // 0x140620978: add rcx, rdx
    rcx = v9164;

    // 0x14062097b: mov rax, qword ptr [rbp - 0x110]
    rax = v3385;

    // 0x140620982: sub rax, rdx
    rax = t5;

    // 0x140620985: add rax, rsi
    rax = v9192;

    // 0x140620988: mov r8, qword ptr [rbp - 0x20]
    r8 = v7277;

    // 0x140620990: add rcx, rax
    rcx = v9182;

    // 0x140620993: sub rsi, rax
    rsi = v9178;

    // 0x14062099a: add rsi, rcx
    rsi = v9214;

    // 0x1406209a7: mov rax, qword ptr [rbp - 0xc0]
    rax = v4700;

    // 0x1406209ca: mov rdi, qword ptr [rbp - 0x190]
    rdi = v2805;

    // 0x1406209d5: add rdx, r9
    rdx = v9246;

    // 0x1406209dc: add rax, rdx
    rax = v9272;

    // 0x1406209df: mov r10, qword ptr [rbp - 0x100]
    r10 = v4918;

    // 0x1406209e6: add r10, r9
    r10 = v9284;

    // 0x1406209e9: sub r10, rdx
    r10 = v9286;

    // 0x1406209ec: sub r9, rdx
    r9 = v9246;

    // 0x1406209f3: add rcx, r9
    rcx = v9302;

    // 0x1406209f6: add r9, rdi
    r9 = v9258;

    // 0x1406209f9: mov rdx, r10
    rdx = v9294;

    // 0x140620a00: add rax, rdx
    rax = v9332;

    // 0x140620a03: sub rcx, rdx
    rcx = v9314;

    // 0x140620a06: sub r9, rdx
    r9 = v9322;

    // 0x140620a0e: add rax, rcx
    rax = v9360;

    // 0x140620a11: sub r9, rcx
    r9 = v9352;

    // 0x140620a14: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8639;

    // 0x140620a18: or rcx, r14
    rcx = v9148;

    // 0x140620a1f: add r9, rax
    r9 = v9364;

    // 0x140620a2c: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3878;

    // 0x140620a33: sub rdi, r13
    rdi = v9405;

    // 0x140620a3b: mov rbx, qword ptr [rbp - 0x170]
    rbx = v3865;

    // 0x140620a42: sbb rbx, r14
    rbx = v9417;

    // 0x140620a59: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3254;

    // 0x140620aa0: mov rdx, rcx
    rdx = v9522;

    // 0x140620ab1: mov rax, qword ptr [rbp - 0x138]
    rax = v5468;

    // 0x140620abe: mov rcx, qword ptr [rbp - 0x140]
    rcx = v5364;

    // 0x140620ad9: mov rax, rcx
    rax = v9576;

    // 0x140620adf: add rdx, rbx
    rdx = v9583;

    // 0x140620ae2: add rax, r13
    rax = v9403;

    // 0x140620b02: mov r10, rdi
    r10 = v9629;

    // 0x140620b12: mov r11, qword ptr [rbp - 0x48]
    r11 = v2803;

    // 0x140620b1c: mov rbx, r11
    rbx = v9650;

    // 0x140620b2c: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2818;

    // 0x140620b43: mov r10, qword ptr [rbp - 0x108]
    r10 = v2673;

    // 0x140620b4a: mov r13, qword ptr [rbp - 0x80]
    r13 = v8308;

    // 0x140620b51: mov r8, qword ptr [rbp - 0xb8]
    r8 = v8677;

    // 0x140620b5c: mov r8, qword ptr [rbp - 0x70]
    r8 = v8814;

    // 0x140620b91: mov r8, qword ptr [rbp - 0x18]
    r8 = v7524;

    // 0x140620b95: or r12, r8
    r12 = v8657;

    // 0x140620b9f: or r12, qword ptr [rbp - 0x148]
    r12 = v9844;

    // 0x140620ba6: mov r11, qword ptr [rbp - 0x40]
    r11 = v7721;

    // 0x140620baa: or r12, r11
    r12 = v9851;

    // 0x140620bad: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8170;

    // 0x140620bb1: or r12, rbx
    r12 = v9860;

    // 0x140620bb4: mov rax, qword ptr [rbp - 0x178]
    rax = v3891;

    // 0x140620bbb: sub rax, rdi
    rax = t6;

    // 0x140620bbe: imul rax, r12
    rax = v9878;

    // 0x140620bc2: add rax, rdi
    rax = t7;

    // 0x140620bcf: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3917;

    // 0x140620bd6: sub rdx, rsi
    rdx = v9902;

    // 0x140620bde: mov r9, qword ptr [rbp - 0x188]
    r9 = v3904;

    // 0x140620be5: sbb r9, rdi
    r9 = v9914;

    // 0x140620bef: mov rax, rcx
    rax = v9576;

    // 0x140620bf9: add rdx, r9
    rdx = v9942;

    // 0x140620bfc: add rax, rsi
    rax = v9900;

    // 0x140620c21: mov r9, qword ptr [rbp - 0x58]
    r9 = v7191;

    // 0x140620c29: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7386;

    // 0x140620c30: sub rcx, rax
    rcx = v10008;

    // 0x140620c40: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3211;

    // 0x140620c48: add rcx, rax
    rcx = v10004;

    // 0x140620c55: sub rax, rcx
    rax = v10042;

    // 0x140620c5c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7459;

    // 0x140620c63: sub rdx, rcx
    rdx = v10056;

    // 0x140620c66: mov rdi, rcx
    rdi = v10034;

    // 0x140620c69: sub rdx, rax
    rdx = v10058;

    // 0x140620c7d: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8140;

    // 0x140620c84: sub rdx, rdi
    rdx = v10090;

    // 0x140620c87: sub rdx, rax
    rdx = v10092;

    // 0x140620c8a: sub rdx, rcx
    rdx = v10100;

    // 0x140620c8d: mov r8, rdx
    r8 = v10108;

    // 0x140620c9d: add rdi, qword ptr [rbp - 0x118]
    rdi = v3787;

    // 0x140620ca4: add rdi, rax
    rdi = v10128;

    // 0x140620ca7: add rdi, rcx
    rdi = v10136;

    // 0x140620cb7: mov r11, qword ptr [rbp - 0x28]
    r11 = v8286;

    // 0x140620cbf: add rax, rdx
    rax = v10154;

    // 0x140620cef: add rcx, rdx
    rcx = v10199;

    // 0x140620cf7: sub rdx, rcx
    rdx = v10195;

    // 0x140620cfe: sub rdx, rsi
    rdx = v10213;

    // 0x140620d01: mov r9, rsi
    r9 = v10221;

    // 0x140620d0e: add rsi, rdx
    rsi = v10235;

    // 0x140620d16: sub rdx, rsi
    rdx = v10225;

    // 0x140620d23: add rdi, rdx
    rdi = v10257;

    // 0x140620d2a: sub rdx, rdi
    rdx = v10249;

    // 0x140620d37: add r8, rdx
    r8 = v10279;

    // 0x140620d3e: add rax, qword ptr [rbp - 0x120]
    rax = v3839;

    // 0x140620d45: add rax, rcx
    rax = v10293;

    // 0x140620d48: add rax, r9
    rax = v10301;

    // 0x140620d4b: add rax, rsi
    rax = v10309;

    // 0x140620d4e: add rax, rdi
    rax = v10317;

    // 0x140620d51: add rax, r8
    rax = v10325;

    // 0x140620d64: mov r12, r10
    r12 = v9717;

    // 0x140620d6e: pop rbp
    rbp = v2057;

    // 0x140a93c15: mov rbp, rsp
    rbp = v10374;

    // 0x140a93c18: sub rsp, 0x3f0
    rsp = 0x7fff001fea40;

    // 0x140a93c1f: mov rax, qword ptr [r12]
    rax = v9719;

    // 0x140a93c2a: mov rax, qword ptr [r12 + 8]
    rax = v9732;

    // 0x140a93c36: mov r8, qword ptr [r12 + 0x198]
    r8 = v10168;

    // 0x140a93c50: mov r14, rdx
    r14 = v10441;

    // 0x140a93c86: mov rdi, rdx
    rdi = v10501;

    // 0x140a93c89: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140a93ca8: mov rcx, rdx
    rcx = v10518;

    // 0x140a93cab: mov rbx, rdx
    rbx = v10518;

    // 0x140a93cc3: mov r11, rdi
    r11 = v10503;

    // 0x140a93ccd: imul rdx, rcx
    rdx = v10540;

    // 0x140a93cd1: mov rsi, rcx
    rsi = v10570;

    // 0x140a93cf2: mov rcx, qword ptr [r12 + 0x30]
    rcx = v9745;

    // 0x140a93d0a: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140a93d16: mov rcx, qword ptr [r12 + 0x88]
    rcx = v9154;

    // 0x140a93d25: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140a93d34: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v9234;

    // 0x140a93d43: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v9393;

    // 0x140a93d52: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140a93d5e: mov ecx, dword ptr [r12 + 0x100]
    rcx = t8;

    // 0x140a93d7c: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140a93d9a: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140a93da9: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140a93db8: mov rcx, qword ptr [r12 + 0x168]
    rcx = v9610;

    // 0x140a93dc7: mov rcx, qword ptr [r12 + 0x160]
    rcx = v9602;

    // 0x140a93dd6: mov rcx, qword ptr [r12 + 0x170]
    rcx = v9890;

    // 0x140a93de5: mov rcx, qword ptr [r12 + 0x180]
    rcx = v9962;

    // 0x140a93df4: mov rcx, qword ptr [r12 + 0x178]
    rcx = v9954;

    // 0x140a93e0d: movdqu xmm0, xmmword ptr [rcx + rax]
    zmm0 = 0x0;

    // 0x140a93e1f: mov rcx, rbx
    rcx = v10528;

    // 0x140a93e32: imul rdx, rsi
    rdx = v10893;

    // 0x140a93e36: mov rdi, rsi
    rdi = v10576;

    // 0x140a93e7b: imul rdx, r14
    rdx = v10966;

    // 0x140a93e86: mov rcx, rbx
    rcx = v10528;

    // 0x140a93ea2: imul rsi, r11
    rsi = v11009;

    // 0x140a93eca: mov rcx, rbx
    rcx = v10528;

    // 0x140a93edd: imul rdx, rdi
    rdx = v11081;

    // 0x140a93ef1: movdqu xmm1, xmmword ptr [rcx + rax]
    zmm1 = 0x0;

    // 0x140a93f00: mov r14, r8
    r14 = v10422;

    // 0x140a93f11: mov rcx, r9
    rcx = v10505;

    // 0x140a93f2e: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x140a93f33: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x140a93f4c: mov rax, rsi
    rax = v11124;

    // 0x140a93f5b: mov rax, rcx
    rax = v11221;

    // 0x140a93f5e: mov r11, rcx
    r11 = v11221;

    // 0x140a93f71: mov rcx, rax
    rcx = v11245;

    // 0x140a93f74: mov r13, rax
    r13 = v11245;

    // 0x140a93f7d: mov rdx, rcx
    rdx = v11251;

    // 0x140a93f87: mov rcx, r15
    rcx = v11269;

    // 0x140a93f9a: mov rcx, r9
    rcx = v11291;

    // 0x140a93fa3: mov rdi, rdx
    rdi = v11302;

    // 0x140a93faf: mov rdx, r11
    rdx = v11225;

    // 0x140a93fbd: mov rsi, r13
    rsi = v11249;

    // 0x140a93fc4: mov rdx, r15
    rdx = v11269;

    // 0x140a93fd2: mov rdx, r9
    rdx = v11291;

    // 0x140a9400f: mov rcx, r15
    rcx = v11269;

    // 0x140a94016: mov rdx, r11
    rdx = v11225;

    // 0x140a94040: mov rax, r15
    rax = v11269;

    // 0x140a94047: mov rcx, r11
    rcx = v11225;

    // 0x140a9407e: mov rsi, r13
    rsi = v11249;

    // 0x140a94091: mov r8, rdx
    r8 = v11736;

    // 0x140a940b3: mov rdx, r11
    rdx = v11225;

    // 0x140a940c6: mov rcx, r15
    rcx = v11269;

    // 0x140a94116: mov r8, qword ptr [rbp - 0x98]
    r8 = v11047;

    // 0x140a94144: mov r11, r10
    r11 = v10936;

    // 0x140a94177: mov rcx, rdi
    rcx = v12028;

    // 0x140a94188: mov rdi, rcx
    rdi = v12142;

    // 0x140a9418b: mov rdx, rcx
    rdx = v12142;

    // 0x140a9418e: xor rdi, rsi
    rdi = v12149;

    // 0x140a94195: mov rax, rdi
    rax = v12162;

    // 0x140a941a7: mov r10, rdi
    r10 = v12162;

    // 0x140a941c6: mov rdi, rdx
    rdi = v12153;

    // 0x140a941c9: xor rdi, rsi
    rdi = v12223;

    // 0x140a941d0: mov rax, rdi
    rax = v12234;

    // 0x140a941d7: mov r9, rdi
    r9 = v12234;

    // 0x140a94220: mov rdi, rdx
    rdi = v12153;

    // 0x140a9422a: xor rdi, rsi
    rdi = v12329;

    // 0x140a94231: mov rax, rdi
    rax = v12351;

    // 0x140a94238: mov r9, rdi
    r9 = v12351;

    // 0x140a9428b: xor rdx, r9
    rdx = v12461;

    // 0x140a94292: mov rax, rdx
    rax = v12470;

    // 0x140a94299: mov rdi, rdx
    rdi = v12470;

    // 0x140a942a4: shr rdi, cl
    rdi = v12487;

    // 0x140a942e6: mov r14, qword ptr [rbp - 0x98]
    r14 = v11047;

    // 0x140a942f7: mov r10, r11
    r10 = v12052;

    // 0x140a943b5: mov r12, qword ptr [rbp - 0x18]
    r12 = v11291;

    // 0x140a943b9: mov rax, r12
    rax = v12920;

    // 0x140a943c0: mov r9, qword ptr [rbp - 0x70]
    r9 = v11249;

    // 0x140a943c4: mov r13, r9
    r13 = v12931;

    // 0x140a943d5: mov r8, rcx
    r8 = v12952;

    // 0x140a943eb: mov rcx, r15
    rcx = v11269;

    // 0x140a943f5: mov rax, r15
    rax = v11269;

    // 0x140a943ff: mov rsi, qword ptr [rbp - 0x60]
    rsi = v11225;

    // 0x140a94403: mov rdi, rsi
    rdi = v13021;

    // 0x140a94415: mov r10, r12
    r10 = v12920;

    // 0x140a94420: mov r14, r9
    r14 = v12931;

    // 0x140a94423: mov r15, r9
    r15 = v12931;

    // 0x140a9446a: mov r9, r8
    r9 = v13174;

    // 0x140a944c1: mov r9, r15
    r9 = v13072;

    // 0x140a944cf: mov rax, rcx
    rax = v13347;

    // 0x140a944d2: mov r8, rcx
    r8 = v13347;

    // 0x140a944e0: or rdx, rax
    rdx = v13364;

    // 0x140a944e3: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v11269;

    // 0x140a944ef: mov r15, qword ptr [rbp - 0x60]
    r15 = v11225;

    // 0x140a94506: mov r11, r12
    r11 = v12920;

    // 0x140a94554: or rdx, r10
    rdx = v13520;

    // 0x140a94557: mov r10, r11
    r10 = v13431;

    // 0x140a9455a: mov r14, r11
    r14 = v13431;

    // 0x140a94561: mov r13, r9
    r13 = v13328;

    // 0x140a94564: mov r11, r9
    r11 = v13328;

    // 0x140a94575: mov r10, r9
    r10 = v13575;

    // 0x140a94589: or rdx, r10
    rdx = v13579;

    // 0x140a94596: mov r10, r14
    r10 = v13545;

    // 0x140a9459d: mov r14, r11
    r14 = v13556;

    // 0x140a945a7: mov r13, rdi
    r13 = v13378;

    // 0x140a945e3: or rdx, r10
    rdx = v13711;

    // 0x140a945e6: mov r8, rdx
    r8 = v13727;

    // 0x140a945fb: mov r10, rdx
    r10 = v13750;

    // 0x140a94616: or r8, r10
    r8 = v13765;

    // 0x140a94634: mov rdx, qword ptr [rbp - 0x88]
    rdx = v11863;

    // 0x140a9465f: or r8, rdx
    r8 = v13872;

    // 0x140a94669: mov rdx, r9
    rdx = v13903;

    // 0x140a9467d: or r8, rdx
    r8 = v13907;

    // 0x140a946b6: or r8, rax
    r8 = v14008;

    // 0x140a946c3: mov rdi, r8
    rdi = v14024;

    // 0x140a946c6: xor rdi, rdx
    rdi = v14031;

    // 0x140a946cd: mov rax, rdi
    rax = v14042;

    // 0x140a946d4: mov rsi, rdi
    rsi = v14042;

    // 0x140a946f7: mov rdi, r8
    rdi = v14024;

    // 0x140a946fa: mov r9, r8
    r9 = v14024;

    // 0x140a94701: xor rdi, rdx
    rdi = v14088;

    // 0x140a94708: mov rax, rdi
    rax = v14112;

    // 0x140a9470f: mov r8, rdi
    r8 = v14112;

    // 0x140a9475a: mov rsi, r9
    rsi = v14092;

    // 0x140a9475d: xor rsi, rdx
    rsi = v14218;

    // 0x140a94764: mov rax, rsi
    rax = v14229;

    // 0x140a9476b: mov rdi, rsi
    rdi = v14229;

    // 0x140a947ac: mov rcx, r13
    rcx = v13650;

    // 0x140a947b3: mov rdi, qword ptr [rbp - 0x60]
    rdi = v11225;

    // 0x140a947b7: mov rax, rdi
    rax = v14340;

    // 0x140a947c0: mov rsi, rcx
    rsi = v14351;

    // 0x140a947ce: mov rdx, r13
    rdx = v13650;

    // 0x140a947d5: mov rcx, rdi
    rcx = v14340;

    // 0x140a94802: mov rax, qword ptr [rbp - 0x18]
    rax = v11291;

    // 0x140a94812: mov r9, rdi
    r9 = v14340;

    // 0x140a94818: mov r8, qword ptr [rbp - 0x70]
    r8 = v11249;

    // 0x140a94890: mov rdi, qword ptr [rbp - 0x158]
    rdi = v11227;

    // 0x140a94897: mov rax, qword ptr [rbp - 0x128]
    rax = v11273;

    // 0x140a948bb: mov rsi, rdi
    rsi = v14699;

    // 0x140a948c8: mov rdi, qword ptr [rbp - 0x130]
    rdi = v11369;

    // 0x140a948fe: mov r9, qword ptr [rbp - 0x2b8]
    r9 = v12600;

    // 0x140a9490b: mov r14, qword ptr [rbp - 0x98]
    r14 = v11047;

    // 0x140a9497e: mov rdi, r8
    rdi = v14513;

    // 0x140a94985: mov r15, qword ptr [rbp - 0x18]
    r15 = v11291;

    // 0x140a94989: mov rsi, r15
    rsi = v15047;

    // 0x140a94999: mov rdi, rax
    rdi = v15068;

    // 0x140a949a7: or r10, rdi
    r10 = v15083;

    // 0x140a949b4: mov rdi, r8
    rdi = v14513;

    // 0x140a949bb: mov r9, r15
    r9 = v15047;

    // 0x140a949f6: or r10, rsi
    r10 = v15195;

    // 0x140a949ff: mov rdx, rax
    rdx = v15226;

    // 0x140a94a1a: or r10, rdx
    r10 = v15241;

    // 0x140a94a53: or r10, rax
    r10 = v15337;

    // 0x140a94a56: mov rsi, r8
    rsi = v14513;

    // 0x140a94a5b: mov rdi, r15
    rdi = v15047;

    // 0x140a94a64: mov rax, rcx
    rax = v15374;

    // 0x140a94a67: mov r8, rcx
    r8 = v15374;

    // 0x140a94a82: or r10, rax
    r10 = v15391;

    // 0x140a94a8c: mov r11, qword ptr [rbp - 0x60]
    r11 = v11225;

    // 0x140a94ad0: or r10, rdx
    r10 = v15523;

    // 0x140a94ad3: mov r8, r11
    r8 = v15431;

    // 0x140a94add: mov rdx, rsi
    rdx = v15556;

    // 0x140a94ae0: mov rdi, rsi
    rdi = v15556;

    // 0x140a94afb: or r10, rdx
    r10 = v15573;

    // 0x140a94afe: mov rdx, r11
    rdx = v15431;

    // 0x140a94b32: or r10, rax
    r10 = v15671;

    // 0x140a94b3f: mov rdi, r10
    rdi = v15687;

    // 0x140a94b42: xor rdi, rdx
    rdi = v15694;

    // 0x140a94b49: mov rax, rdi
    rax = v15705;

    // 0x140a94b50: mov rsi, rdi
    rsi = v15705;

    // 0x140a94b73: mov rdi, r10
    rdi = v15687;

    // 0x140a94b76: mov r11, r10
    r11 = v15687;

    // 0x140a94b79: xor rdi, rdx
    rdi = v15751;

    // 0x140a94b80: mov rax, rdi
    rax = v15764;

    // 0x140a94b87: mov r9, rdi
    r9 = v15764;

    // 0x140a94b9f: mov r10, r9
    r10 = v15804;

    // 0x140a94bc0: mov r9, rdx
    r9 = v15854;

    // 0x140a94bd1: mov rsi, r11
    rsi = v15755;

    // 0x140a94bdb: xor rsi, rdx
    rsi = v15869;

    // 0x140a94be2: mov rax, rsi
    rax = v15891;

    // 0x140a94be9: mov rdi, rsi
    rdi = v15891;

    // 0x140a94c37: mov rsi, qword ptr [rbp - 0x38]
    rsi = v14024;

    // 0x140a94c3b: xor rsi, rdx
    rsi = v15997;

    // 0x140a94c42: mov rax, rsi
    rax = v16008;

    // 0x140a94c49: mov rdi, rsi
    rdi = v16008;

    // 0x140a94c92: mov rsi, r11
    rsi = v15755;

    // 0x140a94c95: xor rsi, rdx
    rsi = v16103;

    // 0x140a94c9c: mov rax, rsi
    rax = v16114;

    // 0x140a94ca3: mov rdi, rsi
    rdi = v16114;

    // 0x140a94cfe: mov rcx, qword ptr [rbp - 0x48]
    rcx = v11202;

    // 0x140a94d02: mov r8, qword ptr [rbp - 0x230]
    r8 = v11182;

    // 0x140a94d1e: mov rcx, qword ptr [rbp - 0x110]
    rcx = v11157;

    // 0x140a94d29: add rdx, rcx
    rdx = v16261;

    // 0x140a94d2c: mov rdi, qword ptr [rbp - 0x90]
    rdi = v10441;

    // 0x140a94d33: imul rdx, rdi
    rdx = v16284;

    // 0x140a94d41: mov r10, qword ptr [rbp - 0x30]
    r10 = v10422;

    // 0x140a94d5b: mov r9, qword ptr [rbp - 0x20]
    r9 = v10505;

    // 0x140a94d5f: mov rcx, r8
    rcx = v16249;

    // 0x140a94d68: imul rsi, qword ptr [rbp - 0x50]
    rsi = v16327;

    // 0x140a94d70: mov rdx, rcx
    rdx = v16359;

    // 0x140a94d8e: mov r8, qword ptr [rbp - 0xe0]
    r8 = v10528;

    // 0x140a94d95: mov rcx, r8
    rcx = v16382;

    // 0x140a94da8: imul rdx, rdi
    rdx = v16396;

    // 0x140a94dc3: mov rcx, r8
    rcx = v16382;

    // 0x140a94dd6: imul rdx, rdi
    rdx = v16456;

    // 0x140a94df4: mov rcx, r8
    rcx = v16382;

    // 0x140a94e07: imul rdx, rdi
    rdx = v16516;

    // 0x140a94e25: mov rdx, qword ptr [rbp - 0x28]
    rdx = v10711;

    // 0x140a94e30: sub rdx, rdi
    rdx = t9;

    // 0x140a94e33: add rdx, rcx
    rdx = t10;

    // 0x140a94e40: add rcx, rdx
    rcx = t11;

    // 0x140a94e51: sub rdx, rcx
    rdx = v16600;

    // 0x140a94e54: add rcx, rdi
    rcx = v16566;

    // 0x140a94e5e: imul rdx, qword ptr [rbp - 0x40]
    rdx = v16608;

    // 0x140a94e78: imul rdi, qword ptr [rbp - 0x138]
    rdi = t12;

    // 0x140a94e8a: mov rax, rdi
    rax = v16654;

    // 0x140a94e8d: and rax, rcx
    rax = t13;

    // 0x140a94e94: mov r11, rsi
    r11 = v16371;

    // 0x140a94e97: mov r8, rsi
    r8 = v16371;

    // 0x140a94ea0: mov r10, rdi
    r10 = v16654;

    // 0x140a94ea3: sub r10, rsi
    r10 = v16699;

    // 0x140a94ead: mov rax, r10
    rax = v16701;

    // 0x140a94eb0: and rax, rcx
    rax = t14;

    // 0x140a94ec9: mov rax, rdx
    rax = v16742;

    // 0x140a94ed6: mov r12, rdx
    r12 = v16742;

    // 0x140a94edf: mov rsi, rcx
    rsi = v16658;

    // 0x140a94ee2: sub r10, rdx
    r10 = t15;

    // 0x140a94ef1: mov r15, qword ptr [rbp - 0x2a8]
    r15 = v10698;

    // 0x140a94f09: mov rcx, r15
    rcx = v16806;

    // 0x140a94f13: lea r14, [r10 + r13]
    r14 = v16785;

    // 0x140a94f17: and r10, rsi
    r10 = t16;

    // 0x140a94f1a: and r14, rsi
    r14 = t17;

    // 0x140a94f1d: shr rdi, 0x26
    rdi = t18;

    // 0x140a94f25: mov r9, r11
    r9 = v16861;

    // 0x140a94f2f: mov rax, rdx
    rax = v16742;

    // 0x140a94f36: mov rdx, rax
    rdx = v16883;

    // 0x140a94f45: seta sil
    rsi = t19;

    // 0x140a94f49: mov rax, r15
    rax = v16806;

    // 0x140a94f66: mov r15, rax
    r15 = v16922;

    // 0x140a94f86: mov rcx, qword ptr [rbp - 0x28]
    rcx = v16722;

    // 0x140a94f8e: adc r15d, edi
    r15 = t20;

    // 0x140a94f94: adc r15d, esi
    r15 = t21;

    // 0x140a94f9b: adc r15d, -1
    r15 = t22;

    // 0x140a94f9f: sub r15d, eax
    r15 = t23;

    // 0x140a94fa2: shl r15, 0x26
    r15 = t24;

    // 0x140a94fa6: or r15, r14
    r15 = t25;

    // 0x140a94fb3: mov rsi, r15
    rsi = v17083;

    // 0x140a94fb6: xor rsi, rdx
    rsi = t26;

    // 0x140a94fb9: imul rsi, rdx
    rsi = t27;

    // 0x140a94fbd: mov rax, rsi
    rax = v17101;

    // 0x140a94fc0: shr rax, 0x3c
    rax = t28;

    // 0x140a94fc4: mov r9, rsi
    r9 = v17101;

    // 0x140a94fcc: shr r9, cl
    r9 = t29;

    // 0x140a94fcf: mov ecx, eax
    rcx = t30;

    // 0x140a94fd1: shr r9, cl
    r9 = t31;

    // 0x140a94fde: mov r8, r15
    r8 = v17083;

    // 0x140a94fe1: xor r8, rdi
    r8 = t32;

    // 0x140a94fe4: imul r8, rdi
    r8 = t33;

    // 0x140a94fe8: mov rax, r8
    rax = v17148;

    // 0x140a94feb: shr rax, 0x3c
    rax = t34;

    // 0x140a94fef: mov r10, r8
    r10 = v17148;

    // 0x140a94ff7: shr r10, cl
    r10 = t35;

    // 0x140a94ffa: mov ecx, eax
    rcx = t36;

    // 0x140a94ffc: shr r10, cl
    r10 = t37;

    // 0x140a94fff: xor r9, rsi
    r9 = t38;

    // 0x140a95002: imul r9, rdx
    r9 = t39;

    // 0x140a95006: xor r10, r8
    r10 = t40;

    // 0x140a95009: imul r10, rdi
    r10 = t41;

    // 0x140a9500d: xor r10, r9
    r10 = t42;

    // 0x140a9501c: xor rax, r10
    rax = t43;

    // 0x140a95026: sete cl
    rcx = t44;

    // 0x140a95029: mov ebx, ecx
    rbx = t45;

    // 0x140a95042: mov rsi, r15
    rsi = v17083;

    // 0x140a95045: xor rsi, rdx
    rsi = t46;

    // 0x140a95048: imul rsi, rdx
    rsi = t47;

    // 0x140a9504c: mov rax, rsi
    rax = v17274;

    // 0x140a9504f: shr rax, 0x3c
    rax = t48;

    // 0x140a95053: mov rdi, rsi
    rdi = v17274;

    // 0x140a95059: shr rdi, cl
    rdi = t49;

    // 0x140a9505c: mov ecx, eax
    rcx = t50;

    // 0x140a9505e: shr rdi, cl
    rdi = t51;

    // 0x140a95061: xor rdi, rsi
    rdi = t52;

    // 0x140a95064: imul rdi, rdx
    rdi = t53;

    // 0x140a9506f: xor rdi, r9
    rdi = t54;

    // 0x140a9507e: xor rax, rdi
    rax = t55;

    // 0x140a95088: sete cl
    rcx = t56;

    // 0x140a9508b: mov r8d, ecx
    r8 = t57;

    // 0x140a95098: mov rsi, r15
    rsi = v17083;

    // 0x140a9509b: xor rsi, rdx
    rsi = t58;

    // 0x140a9509e: imul rsi, rdx
    rsi = t59;

    // 0x140a950a2: mov rax, rsi
    rax = v17380;

    // 0x140a950a5: shr rax, 0x3c
    rax = t60;

    // 0x140a950a9: mov rdi, rsi
    rdi = v17380;

    // 0x140a950b2: shr rdi, cl
    rdi = t61;

    // 0x140a950b5: mov ecx, eax
    rcx = t62;

    // 0x140a950b7: shr rdi, cl
    rdi = t63;

    // 0x140a950ba: xor rdi, rsi
    rdi = t64;

    // 0x140a950bd: imul rdi, rdx
    rdi = t65;

    // 0x140a950c1: xor rdi, r9
    rdi = t66;

    // 0x140a950d0: xor rax, rdi
    rax = t67;

    // 0x140a950da: sete cl
    rcx = t68;

    // 0x140a950dd: mov esi, ecx
    rsi = t69;

    // 0x140a950ef: mov rdi, qword ptr [rbp - 0x30]
    rdi = v10422;

    // 0x140a950f6: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10505;

    // 0x140a95114: mov r9d, ebx
    r9 = t45;

    // 0x140a95117: and r9b, sil
    r9 = t70;

    // 0x140a9511a: mov ecx, r9d
    rcx = t71;

    // 0x140a9511d: and cl, r8b
    rcx = t72;

    // 0x140a95123: mov r11d, r8d
    r11 = t57;

    // 0x140a9512d: imul rax, qword ptr [rbp - 0x50]
    rax = v17506;

    // 0x140a9514a: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v10790;

    // 0x140a95151: mov rax, rcx
    rax = v17581;

    // 0x140a9515e: and rax, rdx
    rax = t73;

    // 0x140a95168: lea r10, [rcx + 0x10]
    r10 = t74;

    // 0x140a9516c: and r10, rdx
    r10 = t75;

    // 0x140a9516f: mov r13, rcx
    r13 = v17581;

    // 0x140a95172: shr r13, 0x26
    r13 = t76;

    // 0x140a95180: adc r13d, 0
    r13 = t77;

    // 0x140a95184: mov rax, qword ptr [rbp - 0x170]
    rax = v13995;

    // 0x140a95194: mov rcx, rax
    rcx = v17660;

    // 0x140a95197: mov rax, qword ptr [rbp - 0x250]
    rax = v11997;

    // 0x140a951c1: mov rcx, qword ptr [rbp - 0x2d8]
    rcx = v15556;

    // 0x140a951d4: mov rcx, qword ptr [rbp - 0x130]
    rcx = v15658;

    // 0x140a951e7: mov rdx, qword ptr [rbp - 0x2e0]
    rdx = v15226;

    // 0x140a951fa: mov rcx, qword ptr [rbp - 0x140]
    rcx = v15324;

    // 0x140a95217: mov rbx, rax
    rbx = v17817;

    // 0x140a9521a: xor rbx, rdx
    rbx = v17824;

    // 0x140a95221: mov rsi, rbx
    rsi = v17835;

    // 0x140a9522a: mov rcx, rbx
    rcx = v17835;

    // 0x140a9523e: mov r8, rax
    r8 = v17817;

    // 0x140a95241: xor r8, rdi
    r8 = v17866;

    // 0x140a95248: mov r14, r8
    r14 = v17877;

    // 0x140a95251: mov rcx, r8
    rcx = v17877;

    // 0x140a95258: shr r14, cl
    r14 = v17885;

    // 0x140a9525b: movzx r9d, r9b
    r9 = t78;

    // 0x140a9525f: shl r13, 0x26
    r13 = t79;

    // 0x140a95263: or r13, r10
    r13 = t80;

    // 0x140a9527b: sub rcx, r13
    rcx = t81;

    // 0x140a95285: and r9d, r11d
    r9 = t82;

    // 0x140a952af: mov r8, rax
    r8 = v17817;

    // 0x140a952b2: xor r8, rdx
    r8 = v18014;

    // 0x140a952b9: mov rbx, r8
    rbx = v18025;

    // 0x140a952c2: mov rcx, r8
    rcx = v18025;

    // 0x140a952f4: xor rax, rdx
    rax = v18093;

    // 0x140a952fb: mov rbx, rax
    rbx = v18102;

    // 0x140a95304: mov rcx, rax
    rcx = v18102;

    // 0x140a9530e: or r10, rdi
    r10 = v18091;

    // 0x140a9532f: mov rax, qword ptr [rbp - 0x1c8]
    rax = v13698;

    // 0x140a95349: mov r9, qword ptr [rbp - 0x1f8]
    r9 = v12778;

    // 0x140a95385: mov rax, qword ptr [rbp - 0x2e8]
    rax = v15374;

    // 0x140a9539a: mov rax, qword ptr [rbp - 0x68]
    rax = v15510;

    // 0x140a953ac: mov rax, qword ptr [rbp - 0x300]
    rax = v14711;

    // 0x140a953b7: or r9, rax
    r9 = v18333;

    // 0x140a953ba: mov rax, qword ptr [rbp - 0x158]
    rax = v14813;

    // 0x140a953d2: or r9, rax
    r9 = v18349;

    // 0x140a953d5: mov rax, qword ptr [rbp - 0x1e8]
    rax = v13174;

    // 0x140a953ed: or r9, rax
    r9 = v18374;

    // 0x140a953f0: mov rax, qword ptr [rbp - 0x2c0]
    rax = v13283;

    // 0x140a95408: or r9, rax
    r9 = v18399;

    // 0x140a9540b: mov rax, qword ptr [rbp - 0x1d8]
    rax = v13347;

    // 0x140a95423: or r9, rax
    r9 = v18424;

    // 0x140a95426: mov rax, qword ptr [rbp - 0x2b0]
    rax = v13507;

    // 0x140a9543e: or r9, rax
    r9 = v18449;

    // 0x140a95441: mov rcx, qword ptr [rbp - 0x2f8]
    rcx = v14881;

    // 0x140a95459: or r9, rcx
    r9 = v18474;

    // 0x140a9545c: mov rax, qword ptr [rbp - 0x118]
    rax = v15002;

    // 0x140a95474: or r9, rax
    r9 = v18499;

    // 0x140a95481: mov r14, r9
    r14 = v18515;

    // 0x140a95484: xor r14, rbx
    r14 = v18522;

    // 0x140a9548b: mov rax, r14
    rax = v18533;

    // 0x140a95497: mov rcx, r14
    rcx = v18533;

    // 0x140a954ab: mov r15, r9
    r15 = v18515;

    // 0x140a954ae: xor r15, rsi
    r15 = v18566;

    // 0x140a954b5: mov rdi, r15
    rdi = v18577;

    // 0x140a954be: mov rcx, r15
    rcx = v18577;

    // 0x140a95557: mov rax, qword ptr [rbp - 0x308]
    rax = v15068;

    // 0x140a95574: mov rax, qword ptr [rbp - 0x128]
    rax = v15182;

    // 0x140a95581: mov rax, qword ptr [rbp - 0x1e0]
    rax = v13750;

    // 0x140a9558c: or r10, rax
    r10 = v18836;

    // 0x140a9559c: mov rax, qword ptr [rbp - 0x160]
    rax = v13859;

    // 0x140a955a7: or r10, rax
    r10 = v18861;

    // 0x140a955aa: mov rax, qword ptr [rbp - 0x208]
    rax = v12952;

    // 0x140a955c2: or r10, rax
    r10 = v18877;

    // 0x140a955d2: mov rax, qword ptr [rbp - 0x150]
    rax = v13126;

    // 0x140a955dd: or r10, rax
    r10 = v18911;

    // 0x140a955e0: mov rax, qword ptr [rbp - 0xd0]
    rax = v11736;

    // 0x140a955ee: or r10, rax
    r10 = v18927;

    // 0x140a955fe: mov rax, qword ptr [rbp - 0x148]
    rax = v11933;

    // 0x140a95609: or r10, rax
    r10 = v18959;

    // 0x140a95621: or r10, rax
    r10 = v18975;

    // 0x140a95639: or r10, rax
    r10 = v19009;

    // 0x140a95646: mov r12, r10
    r12 = v19016;

    // 0x140a95649: xor r12, rbx
    r12 = v19023;

    // 0x140a95650: mov rdx, r12
    rdx = v19034;

    // 0x140a95659: mov rcx, r12
    rcx = v19034;

    // 0x140a9566d: mov rax, r10
    rax = v19016;

    // 0x140a95670: xor rax, rsi
    rax = v19065;

    // 0x140a95677: mov r15, rax
    r15 = v19076;

    // 0x140a95680: mov rcx, rax
    rcx = v19076;

    // 0x140a9568a: or r14, r8
    r14 = v18661;

    // 0x140a956bc: mov rsi, r9
    rsi = v18515;

    // 0x140a956bf: xor rsi, rax
    rsi = v19162;

    // 0x140a956c6: mov rbx, rsi
    rbx = v19173;

    // 0x140a956cf: mov rcx, rsi
    rcx = v19173;

    // 0x140a95704: mov rsi, r10
    rsi = v19016;

    // 0x140a95707: xor rsi, rax
    rsi = v19248;

    // 0x140a9570e: mov rbx, rsi
    rbx = v19259;

    // 0x140a95717: mov rcx, rsi
    rcx = v19259;

    // 0x140a95721: or r14, r8
    r14 = v19246;

    // 0x140a9574c: xor r10, rax
    r10 = v19334;

    // 0x140a95753: mov rsi, r10
    rsi = v19343;

    // 0x140a9575c: mov rcx, r10
    rcx = v19343;

    // 0x140a95791: xor r9, rax
    r9 = v19418;

    // 0x140a95798: mov rdx, r9
    rdx = v19427;

    // 0x140a957a1: mov rcx, r9
    rcx = v19427;

    // 0x140a957ab: or r8, r12
    r8 = v19416;

    // 0x140a957d6: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v16371;

    // 0x140a957dd: mov rax, rdx
    rax = v19504;

    // 0x140a957e0: xor rax, r10
    rax = v19502;

    // 0x140a957e7: mov r15, qword ptr [rbp - 0x30]
    r15 = v10422;

    // 0x140a957f6: mov r12, rax
    r12 = v19515;

    // 0x140a957ff: mov rcx, rax
    rcx = v19515;

    // 0x140a95813: mov r14, rdx
    r14 = v19504;

    // 0x140a95816: mov rdi, rdx
    rdi = v19504;

    // 0x140a95819: xor r14, rbx
    r14 = v19565;

    // 0x140a95820: mov rsi, r14
    rsi = v19578;

    // 0x140a95829: mov rcx, r14
    rcx = v19578;

    // 0x140a95836: or r9, qword ptr [rbp - 0x170]
    r9 = t83;

    // 0x140a95841: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10505;

    // 0x140a95845: mov rdx, qword ptr [rbp - 0x28]
    rdx = v17563;

    // 0x140a95853: sub r13, rcx
    r13 = t84;

    // 0x140a95860: add r8, r13
    r8 = t85;

    // 0x140a95863: mov rcx, qword ptr [rbp - 0x178]
    rcx = v17950;

    // 0x140a9586a: imul rcx, r9
    rcx = t86;

    // 0x140a9586e: add r8, rcx
    r8 = t87;

    // 0x140a9587e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v11202;

    // 0x140a958a7: imul r8, qword ptr [rbp - 0x90]
    r8 = v19681;

    // 0x140a958c9: mov rbx, rdi
    rbx = v19569;

    // 0x140a958d7: xor rdi, rax
    rdi = v19772;

    // 0x140a958de: mov r10, rdi
    r10 = v19789;

    // 0x140a958e7: mov rcx, rdi
    rcx = v19789;

    // 0x140a95912: mov rdi, rbx
    rdi = v19774;

    // 0x140a9591e: xor rdi, rax
    rdi = v19848;

    // 0x140a95925: mov r10, rdi
    r10 = v19865;

    // 0x140a9592e: mov rcx, rdi
    rcx = v19865;

    // 0x140a95942: mov r14, qword ptr [rbp - 0xb0]
    r14 = v10646;

    // 0x140a95949: mov r12, qword ptr [rbp - 0x70]
    r12 = v16416;

    // 0x140a9595b: mov r14, qword ptr [rbp - 0x188]
    r14 = v16476;

    // 0x140a95970: mov rbx, qword ptr [rbp - 0x98]
    rbx = v11047;

    // 0x140a95977: mov r14, qword ptr [rbp - 0x180]
    r14 = v16536;

    // 0x140a95982: mov cl, byte ptr [rbp - 0x18]
    rcx = t88;

    // 0x140a95985: mov rbx, qword ptr [rbp - 0x318]
    rbx = v16616;

    // 0x140a9598c: mov r14, qword ptr [rbp - 0x310]
    r14 = v16635;

    // 0x140a959ba: mov rcx, qword ptr [rbp - 0x2f0]
    rcx = v17546;

    // 0x140a959d7: mov r12, rax
    r12 = v19997;

    // 0x140a959da: xor r12, r13
    r12 = v20008;

    // 0x140a959e1: mov r10, r12
    r10 = v20019;

    // 0x140a959ea: mov rcx, r12
    rcx = v20019;

    // 0x140a959fe: mov rsi, rax
    rsi = v19997;

    // 0x140a95a01: xor rsi, rdi
    rsi = v20050;

    // 0x140a95a08: mov r14, rsi
    r14 = v20061;

    // 0x140a95a11: mov rcx, rsi
    rcx = v20061;

    // 0x140a95a4a: mov rdi, rax
    rdi = v19997;

    // 0x140a95a50: xor rdi, rsi
    rdi = v20140;

    // 0x140a95a57: mov r14, rdi
    r14 = v20153;

    // 0x140a95a64: mov rcx, rdi
    rcx = v20153;

    // 0x140a95a93: xor rax, rdi
    rax = v20216;

    // 0x140a95a9a: mov r14, rax
    r14 = v20227;

    // 0x140a95aa6: mov rcx, rax
    rcx = v20227;

    // 0x140a95ae8: mov rax, qword ptr [rbp - 0xc8]
    rax = v19710;

    // 0x140a95aef: imul rax, rcx
    rax = v20335;

    // 0x140a95af3: mov r10, rcx
    r10 = v20320;

    // 0x140a95afd: sub r9, r8
    r9 = t89;

    // 0x140a95b0a: add rax, r9
    rax = t90;

    // 0x140a95b0d: add r8, qword ptr [rbp - 0xd0]
    r8 = t91;

    // 0x140a95b14: mov rdi, qword ptr [rbp - 0x50]
    rdi = v10503;

    // 0x140a95b18: imul rax, rdi
    rax = v20372;

    // 0x140a95b1c: add r8, rax
    r8 = t92;

    // 0x140a95b29: mov r11, qword ptr [rax + r8]
    r11 = v3878;

    // 0x140a95b37: mov r8, qword ptr [rbp - 0x30]
    r8 = v10422;

    // 0x140a95b3e: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v10528;

    // 0x140a95b62: mov rsi, qword ptr [rbp - 0x48]
    rsi = v11202;

    // 0x140a95b76: imul rax, qword ptr [rbp - 0x90]
    rax = v20429;

    // 0x140a95b91: imul rdx, r10
    rdx = v20458;

    // 0x140a95b9f: imul rsi, rdi
    rsi = v20500;

    // 0x140a95bc7: mov rbx, r8
    rbx = v20408;

    // 0x140a95bee: imul rdx, rdi
    rdx = v20577;

    // 0x140a95bfc: mov rdx, r11
    rdx = v20404;

    // 0x140a95c1d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v10790;

    // 0x140a95c24: lea rdi, [rdx + rcx]
    rdi = v20658;

    // 0x140a95c32: and rdi, r10
    rdi = t93;

    // 0x140a95c35: add rcx, rdx
    rcx = v20658;

    // 0x140a95c38: add rcx, 0x20
    rcx = t94;

    // 0x140a95c3c: and rcx, r10
    rcx = t95;

    // 0x140a95c4f: adc esi, dword ptr [rbp - 0x328]
    rsi = t96;

    // 0x140a95c5c: mov rdi, r11
    rdi = v20404;

    // 0x140a95c66: mov r9, r11
    r9 = v20404;

    // 0x140a95c89: add r9d, esi
    r9 = t96;

    // 0x140a95c8c: shl r9, 0x26
    r9 = t97;

    // 0x140a95c90: or r9, rcx
    r9 = t98;

    // 0x140a95ca1: sub rax, r9
    rax = t99;

    // 0x140a95ca4: imul rax, qword ptr [rbp - 0x58]
    rax = t100;

    // 0x140a95cb7: sub rcx, r9
    rcx = t101;

    // 0x140a95cba: sub rcx, rax
    rcx = t102;

    // 0x140a95cbd: mov r13, qword ptr [rbp - 0x40]
    r13 = v10576;

    // 0x140a95cc1: imul rcx, r13
    rcx = v20873;

    // 0x140a95ccc: mov r11, qword ptr [rbp - 0xb0]
    r11 = v10646;

    // 0x140a95cd3: mov r9, r11
    r9 = v20898;

    // 0x140a95cd6: shr r9, 0x26
    r9 = t103;

    // 0x140a95cda: lea r14, [r11 + 0x11]
    r14 = t104;

    // 0x140a95cde: and r14, r10
    r14 = t105;

    // 0x140a95ce5: adc r9d, 0
    r9 = t106;

    // 0x140a95cf3: mov r10, r11
    r10 = v20898;

    // 0x140a95cf6: xor r10, rax
    r10 = t107;

    // 0x140a95cf9: imul r10, rax
    r10 = t108;

    // 0x140a95d03: mov r8, r10
    r8 = v20946;

    // 0x140a95d08: shr r8, cl
    r8 = t109;

    // 0x140a95d0b: mov rcx, r10
    rcx = v20946;

    // 0x140a95d0e: shr rcx, 0x3c
    rcx = t110;

    // 0x140a95d12: shr r8, cl
    r8 = t111;

    // 0x140a95d1f: mov r15, r11
    r15 = v20898;

    // 0x140a95d22: xor r15, rax
    r15 = t112;

    // 0x140a95d25: imul r15, rax
    r15 = t113;

    // 0x140a95d29: mov r12, r15
    r12 = v21003;

    // 0x140a95d2e: shr r12, cl
    r12 = t114;

    // 0x140a95d31: mov rcx, r15
    rcx = v21003;

    // 0x140a95d34: shr rcx, 0x3c
    rcx = t115;

    // 0x140a95d38: shr r12, cl
    r12 = t116;

    // 0x140a95d45: mov rdi, r11
    rdi = v20898;

    // 0x140a95d48: xor rdi, rax
    rdi = t117;

    // 0x140a95d4b: imul rdi, rax
    rdi = t118;

    // 0x140a95d4f: mov rax, rdi
    rax = v21045;

    // 0x140a95d54: shr rax, cl
    rax = t119;

    // 0x140a95d57: mov rcx, rdi
    rcx = v21045;

    // 0x140a95d5a: shr rcx, 0x3c
    rcx = t120;

    // 0x140a95d5e: shr rax, cl
    rax = t121;

    // 0x140a95d6b: mov rsi, r11
    rsi = v20898;

    // 0x140a95d6e: xor rsi, rcx
    rsi = t122;

    // 0x140a95d71: imul rsi, rcx
    rsi = t123;

    // 0x140a95d75: mov rdx, rsi
    rdx = v21087;

    // 0x140a95d7a: shr rdx, cl
    rdx = t124;

    // 0x140a95d7d: mov rcx, rsi
    rcx = v21087;

    // 0x140a95d80: shr rcx, 0x3c
    rcx = t125;

    // 0x140a95d84: shr rdx, cl
    rdx = t126;

    // 0x140a95d87: mov rcx, r9
    rcx = v20927;

    // 0x140a95d8a: shl rcx, 0x26
    rcx = t127;

    // 0x140a95d8e: or rcx, r14
    rcx = t128;

    // 0x140a95d98: sub r9, rcx
    r9 = t129;

    // 0x140a95d9b: mov r14, rcx
    r14 = v21127;

    // 0x140a95da5: imul r9, qword ptr [rbp - 0x58]
    r9 = t130;

    // 0x140a95db8: sub rcx, r14
    rcx = t131;

    // 0x140a95dbb: sub rcx, r9
    rcx = t132;

    // 0x140a95dbe: imul rcx, r13
    rcx = v21182;

    // 0x140a95dc9: xor r8, r10
    r8 = t133;

    // 0x140a95dd6: imul r8, rcx
    r8 = t134;

    // 0x140a95dda: xor r12, r15
    r12 = t135;

    // 0x140a95de7: imul r12, rcx
    r12 = t136;

    // 0x140a95deb: xor r12, r8
    r12 = t137;

    // 0x140a95df8: add rcx, r12
    rcx = t138;

    // 0x140a95dff: xor rax, rdi
    rax = t139;

    // 0x140a95e0c: imul rax, rcx
    rax = t140;

    // 0x140a95e10: xor rax, r8
    rax = t141;

    // 0x140a95e1d: xor rcx, rax
    rcx = t142;

    // 0x140a95e20: xor rdx, rsi
    rdx = t143;

    // 0x140a95e2d: imul rdx, rax
    rdx = t144;

    // 0x140a95e31: xor rdx, r8
    rdx = t145;

    // 0x140a95e3e: xor rax, rdx
    rax = t146;

    // 0x140a95e43: or rax, rcx
    rax = t147;

    // 0x140a95e46: sete dl
    rdx = t148;

    // 0x140a95e56: xor r11, rax
    r11 = t149;

    // 0x140a95e59: imul r11, rax
    r11 = t150;

    // 0x140a95e5d: mov rdx, r11
    rdx = v21349;

    // 0x140a95e62: shr rdx, cl
    rdx = t151;

    // 0x140a95e65: mov rcx, r11
    rcx = v21349;

    // 0x140a95e68: shr rcx, 0x3c
    rcx = t152;

    // 0x140a95e6c: shr rdx, cl
    rdx = t153;

    // 0x140a95e6f: xor rdx, r11
    rdx = t154;

    // 0x140a95e72: imul rdx, rax
    rdx = t155;

    // 0x140a95e76: xor rdx, r8
    rdx = t156;

    // 0x140a95e89: sete r12b
    r12 = t157;

    // 0x140a95e97: mov rax, qword ptr [rbp - 0x38]
    rax = v14024;

    // 0x140a95e9b: xor rax, rcx
    rax = v21417;

    // 0x140a95ea6: mov rdx, rax
    rdx = v21428;

    // 0x140a95eb1: mov rcx, rax
    rcx = v21428;

    // 0x140a95ecc: mov rdx, qword ptr [rbp - 0x240]
    rdx = v12153;

    // 0x140a95ed3: xor rdx, rax
    rdx = v21483;

    // 0x140a95eda: mov r8, rdx
    r8 = v21494;

    // 0x140a95ee2: mov rcx, rdx
    rcx = v21494;

    // 0x140a95efa: mov rax, qword ptr [rbp - 0x30]
    rax = v10422;

    // 0x140a95f09: mov rax, r8
    rax = v21536;

    // 0x140a95f14: mov rdi, rax
    rdi = v21573;

    // 0x140a95f21: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v15755;

    // 0x140a95f28: xor r9, rax
    r9 = v21579;

    // 0x140a95f2f: mov r15, r9
    r15 = v21590;

    // 0x140a95f37: mov rcx, r9
    rcx = v21590;

    // 0x140a95f68: mov r10, qword ptr [rbp - 0x220]
    r10 = v10751;

    // 0x140a95f6f: mov r11, r10
    r11 = v21666;

    // 0x140a95f72: xor r11, rax
    r11 = t158;

    // 0x140a95f75: imul r11, rax
    r11 = t159;

    // 0x140a95f79: mov r13, r11
    r13 = v21677;

    // 0x140a95f7e: shr r13, cl
    r13 = t160;

    // 0x140a95f81: mov rcx, r11
    rcx = v21677;

    // 0x140a95f84: shr rcx, 0x3c
    rcx = t161;

    // 0x140a95f88: shr r13, cl
    r13 = t162;

    // 0x140a95f95: mov r14, r10
    r14 = v21666;

    // 0x140a95f98: xor r14, rcx
    r14 = t163;

    // 0x140a95f9b: imul r14, rcx
    r14 = t164;

    // 0x140a95f9f: mov rdi, r14
    rdi = v21719;

    // 0x140a95fa6: shr rdi, cl
    rdi = t165;

    // 0x140a95fa9: mov rcx, r14
    rcx = v21719;

    // 0x140a95fac: shr rcx, 0x3c
    rcx = t166;

    // 0x140a95fb0: shr rdi, cl
    rdi = t167;

    // 0x140a95fbd: mov rdx, r10
    rdx = v21666;

    // 0x140a95fc0: xor rdx, r9
    rdx = t168;

    // 0x140a95fc3: imul rdx, r9
    rdx = t169;

    // 0x140a95fc7: mov rbx, rdx
    rbx = v21763;

    // 0x140a95fcc: shr rbx, cl
    rbx = t170;

    // 0x140a95fcf: mov rcx, rdx
    rcx = v21763;

    // 0x140a95fd2: shr rcx, 0x3c
    rcx = t171;

    // 0x140a95fd6: shr rbx, cl
    rbx = t172;

    // 0x140a95fd9: and r12d, dword ptr [rbp - 0x48]
    r12 = t173;

    // 0x140a95fe4: mov rsi, qword ptr [rbp - 0x20]
    rsi = v21240;

    // 0x140a95fe8: imul rsi, r12
    rsi = t174;

    // 0x140a95ff6: sub rax, rsi
    rax = t175;

    // 0x140a95ff9: mov rcx, qword ptr [rbp - 0x30]
    rcx = v10422;

    // 0x140a95ffd: mov r12, qword ptr [rbp - 0x90]
    r12 = v10441;

    // 0x140a9600b: imul rax, rcx
    rax = v21821;

    // 0x140a9600f: add rax, rsi
    rax = t176;

    // 0x140a96016: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v21465;

    // 0x140a9603a: xor r13, r11
    r13 = t177;

    // 0x140a96047: imul r13, rcx
    r13 = t178;

    // 0x140a9604b: xor rdi, r14
    rdi = t179;

    // 0x140a96058: imul rdi, rcx
    rdi = t180;

    // 0x140a9605c: xor r13, rdi
    r13 = t181;

    // 0x140a96069: xor rcx, r13
    rcx = t182;

    // 0x140a9606c: mov r14, rcx
    r14 = v21942;

    // 0x140a96076: xor rbx, rdx
    rbx = t183;

    // 0x140a96079: imul rbx, r9
    rbx = t184;

    // 0x140a9607d: mov r13, rsi
    r13 = v21889;

    // 0x140a96080: sub r13, rax
    r13 = t185;

    // 0x140a9608d: add rax, r13
    rax = t186;

    // 0x140a96090: add rax, qword ptr [rbp - 0xe0]
    rax = t187;

    // 0x140a9609b: xor rbx, rdi
    rbx = t188;

    // 0x140a960aa: xor rax, rbx
    rax = t189;

    // 0x140a960ad: sete cl
    rcx = t190;

    // 0x140a960c0: mov r11, r10
    r11 = v21666;

    // 0x140a960c3: xor r11, r9
    r11 = t191;

    // 0x140a960c6: imul r11, r9
    r11 = t192;

    // 0x140a960ca: mov r10, r11
    r10 = v22055;

    // 0x140a960cd: mov dl, byte ptr [rbp - 1]
    rdx = t193;

    // 0x140a960d0: mov ecx, edx
    rcx = t194;

    // 0x140a960d2: shr r10, cl
    r10 = t195;

    // 0x140a960d5: mov rcx, r11
    rcx = v22055;

    // 0x140a960d8: shr rcx, 0x3c
    rcx = t196;

    // 0x140a960dc: shr r10, cl
    r10 = t197;

    // 0x140a960df: xor r10, r11
    r10 = t198;

    // 0x140a960e2: imul r10, r9
    r10 = t199;

    // 0x140a960e6: xor r10, rdi
    r10 = t200;

    // 0x140a960f3: xor rcx, r10
    rcx = t201;

    // 0x140a960fd: or rax, r14
    rax = t202;

    // 0x140a96102: or rax, rcx
    rax = t203;

    // 0x140a96105: setne sil
    rsi = t204;

    // 0x140a96109: mov ebx, esi
    rbx = t205;

    // 0x140a9611b: mov rdi, qword ptr [rbp - 0x110]
    rdi = v17083;

    // 0x140a96122: xor rdi, rax
    rdi = t206;

    // 0x140a96125: imul rdi, rax
    rdi = t207;

    // 0x140a96129: mov rsi, rdi
    rsi = v22171;

    // 0x140a9612c: mov ecx, edx
    rcx = t208;

    // 0x140a9612e: shr rsi, cl
    rsi = t209;

    // 0x140a96131: mov rcx, rdi
    rcx = v22171;

    // 0x140a96134: shr rcx, 0x3c
    rcx = t210;

    // 0x140a96138: shr rsi, cl
    rsi = t211;

    // 0x140a9613b: xor rsi, rdi
    rsi = t212;

    // 0x140a9613e: imul rsi, rax
    rsi = t213;

    // 0x140a96142: xor rsi, qword ptr [rbp - 0x1a0]
    rsi = t214;

    // 0x140a9614f: mov eax, ebx
    rax = t205;

    // 0x140a96151: and al, r12b
    rax = t215;

    // 0x140a9615b: and al, r10b
    rax = t216;

    // 0x140a96168: mov r14d, dword ptr [rbp - 0xf0]
    r14 = 0x0;

    // 0x140a96174: add rsi, r8
    rsi = t217;

    // 0x140a9617a: add rsi, r15
    rsi = t218;

    // 0x140a9619e: mov r9, qword ptr [rbp - 0xc0]
    r9 = v10633;

    // 0x140a961a5: mov rdx, r9
    rdx = v22318;

    // 0x140a961af: mov r15, rdx
    r15 = v22329;

    // 0x140a961ba: mov rsi, qword ptr [rbp - 0x60]
    rsi = v15854;

    // 0x140a961c4: mov rcx, rdx
    rcx = v22329;

    // 0x140a961df: mov rdi, r9
    rdi = v22382;

    // 0x140a9620b: mov r11, qword ptr [rbp - 0x50]
    r11 = v10503;

    // 0x140a9621c: mov rcx, r9
    rcx = v22382;

    // 0x140a9623e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v21993;

    // 0x140a96246: add r13, qword ptr [rbp - 0x80]
    r13 = t219;

    // 0x140a9624a: sub r13, rcx
    r13 = v22548;

    // 0x140a9624d: mov r8, rcx
    r8 = v22544;

    // 0x140a9625e: add rcx, r13
    rcx = t220;

    // 0x140a9626e: imul r15, rdx
    r15 = 0x82d6a85bb61f682;

    // 0x140a9628e: add rcx, r8
    rcx = v22564;

    // 0x140a96298: mov rax, qword ptr [rbp - 0x28]
    rax = v21855;

    // 0x140a9629c: add rax, rcx
    rax = v22647;

    // 0x140a962b0: sub r12, rax
    r12 = t221;

    // 0x140a962b3: imul r12, rsi
    r12 = v22670;

    // 0x140a962b7: xor rdi, r15
    rdi = 0xe735e4156bff88a9;

    // 0x140a962cc: mov r9d, ecx
    r9 = 0x0;

    // 0x140a962df: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v10633;

    // 0x140a962e6: mov rdx, rbx
    rdx = v22719;

    // 0x140a962f0: mov rsi, rdx
    rsi = v22730;

    // 0x140a962f3: mov r8b, byte ptr [rbp - 0x78]
    r8 = 0x20;

    // 0x140a962fd: mov rcx, rdx
    rcx = v22730;

    // 0x140a96323: mov r10d, ecx
    r10 = 0x0;

    // 0x140a96336: mov rdx, rbx
    rdx = v22719;

    // 0x140a9633c: imul rdx, rax
    rdx = 0x3bacbee43d46de39;

    // 0x140a96340: mov rsi, rdx
    rsi = v22820;

    // 0x140a96349: mov rcx, rdx
    rcx = v22820;

    // 0x140a96360: and r13b, r11b
    r13 = 0x0;

    // 0x140a96363: xor rsi, r15
    rsi = 0x44d92ee5d613f975;

    // 0x140a96375: sete cl
    rcx = 0x0;

    // 0x140a9637b: movabs rax, 0xd1c4ccdab6ed89cd
    rax = 0xd1c4ccdab6ed89cd;

    // 0x140457872: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x78;
    *(uint64_t*)0x7fff001fee38 = 0x140457877;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t222;
    *(uint8_t*)0x7fff001fee4e = t223;
    *(uint8_t*)0x7fff001fee4d = t224;
    *(uint8_t*)0x7fff001fee4c = t225;
    *(uint8_t*)0x7fff001fee4b = t226;
    *(uint8_t*)0x7fff001fee4a = t227;
    *(uint8_t*)0x7fff001fee49 = t228;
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
    *(uint8_t*)0x7fff001fee77 = t229;
    *(uint8_t*)0x7fff001fee76 = t230;
    *(uint8_t*)0x7fff001fee75 = t231;
    *(uint8_t*)0x7fff001fee74 = t232;
    *(uint8_t*)0x7fff001fee73 = t233;
    *(uint8_t*)0x7fff001fee72 = t234;
    *(uint8_t*)0x7fff001fee71 = t235;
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
    *(uint8_t*)0x7fff001fee97 = t236;
    *(uint8_t*)0x7fff001fee96 = t237;
    *(uint8_t*)0x7fff001fee95 = t238;
    *(uint8_t*)0x7fff001fee94 = t239;
    *(uint8_t*)0x7fff001fee93 = t240;
    *(uint8_t*)0x7fff001fee92 = t241;
    *(uint8_t*)0x7fff001fee91 = t242;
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
    *(uint8_t*)0x7fff001feecf = t243;
    *(uint8_t*)0x7fff001feece = t244;
    *(uint8_t*)0x7fff001feecd = t245;
    *(uint8_t*)0x7fff001feecc = t246;
    *(uint8_t*)0x7fff001feecb = t247;
    *(uint8_t*)0x7fff001feeca = t248;
    *(uint8_t*)0x7fff001feec9 = t249;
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
    *(uint8_t*)0x7fff001fee27 = t250;
    *(uint8_t*)0x7fff001fee26 = t251;
    *(uint8_t*)0x7fff001fee25 = t252;
    *(uint8_t*)0x7fff001fee24 = t253;
    *(uint8_t*)0x7fff001fee23 = t254;
    *(uint8_t*)0x7fff001fee22 = t255;
    *(uint8_t*)0x7fff001fee21 = t256;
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
    *(uint8_t*)0x7fff001fef2f = t257;
    *(uint8_t*)0x7fff001fef2e = t258;
    *(uint8_t*)0x7fff001fef2d = t259;
    *(uint8_t*)0x7fff001fef2c = t260;
    *(uint8_t*)0x7fff001fef2b = t261;
    *(uint8_t*)0x7fff001fef2a = t262;
    *(uint8_t*)0x7fff001fef29 = t263;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t264;
    *(uint8_t*)0x7fff001fef3e = t265;
    *(uint8_t*)0x7fff001fef3d = t266;
    *(uint8_t*)0x7fff001fef3c = t267;
    *(uint8_t*)0x7fff001fef3b = t268;
    *(uint8_t*)0x7fff001fef3a = t269;
    *(uint8_t*)0x7fff001fef39 = t270;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t271;
    *(uint8_t*)0x7fff001fef46 = t272;
    *(uint8_t*)0x7fff001fef45 = t273;
    *(uint8_t*)0x7fff001fef44 = t274;
    *(uint8_t*)0x7fff001fef43 = t275;
    *(uint8_t*)0x7fff001fef42 = t276;
    *(uint8_t*)0x7fff001fef41 = t277;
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
    *(uint8_t*)0x7fff001fef67 = t278;
    *(uint8_t*)0x7fff001fef66 = t279;
    *(uint8_t*)0x7fff001fef65 = t280;
    *(uint8_t*)0x7fff001fef64 = t281;
    *(uint8_t*)0x7fff001fef63 = t282;
    *(uint8_t*)0x7fff001fef62 = t283;
    *(uint8_t*)0x7fff001fef61 = t284;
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
    *(uint8_t*)0x7fff001fef97 = t285;
    *(uint8_t*)0x7fff001fef96 = t286;
    *(uint8_t*)0x7fff001fef95 = t287;
    *(uint8_t*)0x7fff001fef94 = t288;
    *(uint8_t*)0x7fff001fef93 = t289;
    *(uint8_t*)0x7fff001fef92 = t290;
    *(uint8_t*)0x7fff001fef91 = t291;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t292;
    *(uint8_t*)0x7fff001fef9e = t293;
    *(uint8_t*)0x7fff001fef9d = t294;
    *(uint8_t*)0x7fff001fef9c = t295;
    *(uint8_t*)0x7fff001fef9b = t296;
    *(uint8_t*)0x7fff001fef9a = t297;
    *(uint8_t*)0x7fff001fef99 = t298;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t299;
    *(uint8_t*)0x7fff001fefb6 = t300;
    *(uint8_t*)0x7fff001fefb5 = t301;
    *(uint8_t*)0x7fff001fefb4 = t302;
    *(uint8_t*)0x7fff001fefb3 = t303;
    *(uint8_t*)0x7fff001fefb2 = t304;
    *(uint8_t*)0x7fff001fefb1 = t305;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x140457881: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141958ae3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141958af4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14061f41c: push rbp
    *(uint8_t*)0x7fff001fee37 = t278;
    *(uint8_t*)0x7fff001fee36 = t279;
    *(uint8_t*)0x7fff001fee35 = t280;
    *(uint8_t*)0x7fff001fee34 = t281;
    *(uint8_t*)0x7fff001fee33 = t282;
    *(uint8_t*)0x7fff001fee32 = t283;
    *(uint8_t*)0x7fff001fee31 = t284;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14061f427: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x14061f43e: mov qword ptr [rbp - 0x190], rax
    *(uint64_t*)0x7fff001feca0 = v2805;

    // 0x14061f464: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2831;

    // 0x14061f4f1: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061f533: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v2930;

    // 0x14061f546: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061f596: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061f5a1: mov dword ptr [rbp - 0xe8], ecx
    *(uint32_t*)0x7fff001fed48 = 0x1;

    // 0x14061f5ac: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3211;

    // 0x14061f5c8: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb5fe42c9e8c347c6;

    // 0x14061f5d1: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3254;

    // 0x14061f5df: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3271;

    // 0x14061f5ec: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v2803;

    // 0x14061f5fa: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3337;

    // 0x14061f628: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v3385;

    // 0x14061f63f: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x14061f6d5: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v2850;

    // 0x14061f704: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v3567;

    // 0x14061f740: mov dword ptr [rbp - 0xe4], esi
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x14061f775: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v3787;

    // 0x14061f780: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t306;
    *(uint8_t*)0x7fff001fed7e = t307;
    *(uint8_t*)0x7fff001fed7d = t308;
    *(uint8_t*)0x7fff001fed7c = t309;
    *(uint8_t*)0x7fff001fed7b = t310;
    *(uint8_t*)0x7fff001fed7a = t311;
    *(uint8_t*)0x7fff001fed79 = t312;
    *(uint64_t*)0x7fff001fed78 = v3800;

    // 0x14061f78b: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t313;
    *(uint8_t*)0x7fff001fece6 = t314;
    *(uint8_t*)0x7fff001fece5 = t315;
    *(uint8_t*)0x7fff001fece4 = t316;
    *(uint8_t*)0x7fff001fece3 = t317;
    *(uint8_t*)0x7fff001fece2 = t318;
    *(uint8_t*)0x7fff001fece1 = t319;
    *(uint64_t*)0x7fff001fece0 = v3813;

    // 0x14061f799: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t320;
    *(uint8_t*)0x7fff001fecde = t321;
    *(uint8_t*)0x7fff001fecdd = t322;
    *(uint8_t*)0x7fff001fecdc = t323;
    *(uint8_t*)0x7fff001fecdb = t324;
    *(uint8_t*)0x7fff001fecda = t325;
    *(uint8_t*)0x7fff001fecd9 = t326;
    *(uint64_t*)0x7fff001fecd8 = v3826;

    // 0x14061f7a7: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint64_t*)0x7fff001fed10 = v3839;

    // 0x14061f7b5: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t327;
    *(uint8_t*)0x7fff001fecd6 = t328;
    *(uint8_t*)0x7fff001fecd5 = t329;
    *(uint8_t*)0x7fff001fecd4 = t330;
    *(uint8_t*)0x7fff001fecd3 = t331;
    *(uint8_t*)0x7fff001fecd2 = t332;
    *(uint8_t*)0x7fff001fecd1 = t333;
    *(uint64_t*)0x7fff001fecd0 = v3852;

    // 0x14061f7c3: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v3865;

    // 0x14061f7d1: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3878;

    // 0x14061f7df: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t334;
    *(uint8_t*)0x7fff001fecbe = t335;
    *(uint8_t*)0x7fff001fecbd = t336;
    *(uint8_t*)0x7fff001fecbc = t337;
    *(uint8_t*)0x7fff001fecbb = t338;
    *(uint8_t*)0x7fff001fecba = t339;
    *(uint8_t*)0x7fff001fecb9 = t340;
    *(uint64_t*)0x7fff001fecb8 = v3891;

    // 0x14061f7ed: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v3904;

    // 0x14061f7fb: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v3917;

    // 0x14061f814: mov qword ptr [r8 + r11], rcx
    *(uint64_t*)0x7fff001fec90 = v3934;

    // 0x14061f82e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xadb00c983e4e04d4;

    // 0x14061f835: mov dword ptr [rbp - 0xe0], esi
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x14061f84c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3997;

    // 0x14061f8f5: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x14061f906: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4210;

    // 0x14061f94d: mov qword ptr [rsi + rdx], rax
    *(uint64_t*)0x7fff001fec90 = v4210;

    // 0x14061fa63: movdqu xmmword ptr [rdi + r15], xmm1
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x14061faa8: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v4700;

    // 0x14061fb34: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v4764;

    // 0x14061fb77: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v4918;

    // 0x14061fc77: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v5208;

    // 0x14061fc84: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v5226;

    // 0x14061fc98: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v5045;

    // 0x14061fcc2: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v5197;

    // 0x14061fcda: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb13f7defb3f2f638;

    // 0x14061fce0: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5351;

    // 0x14061fceb: mov qword ptr [rbp - 0x140], rsi
    *(uint64_t*)0x7fff001fecf0 = v5364;

    // 0x14061fd34: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v5450;

    // 0x14061fd41: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v5468;

    // 0x14061fd84: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v5540;

    // 0x14061fd92: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v5565;

    // 0x14061fdde: mov qword ptr [rcx + rax], r11
    *(uint64_t*)0x7fff001fec90 = v5657;

    // 0x14061fe58: cmp dx, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061fe7c: cmp r15w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061fe83: test r9d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14062000e: mov dword ptr [rbp - 0xdc], esi
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x140620053: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf9a8c69247b1198;

    // 0x140620069: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6405;

    // 0x1406200af: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v6504;

    // 0x14062016e: mov qword ptr [rdx + rax], rsi
    *(uint64_t*)0x7fff001fec90 = v6702;

    // 0x1406201e3: mov dword ptr [rdi + rcx], r13d
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x1406202a4: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed93 = 0xe0;
    *(uint8_t*)0x7fff001fed92 = 0x9f;
    *(uint8_t*)0x7fff001fed91 = 0x86;
    *(uint64_t*)0x7fff001fed90 = v7051;

    // 0x1406202c3: mov dword ptr [rbp - 0xd4], edx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x140620309: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xc8c42747e9594017;

    // 0x140620314: mov dword ptr [rbp - 0xd0], ecx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x14062031f: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v7191;

    // 0x14062036b: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v7277;

    // 0x1406203c8: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v7386;

    // 0x140620406: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v7459;

    // 0x140620411: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v7479;

    // 0x14062043c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7524;

    // 0x140620443: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7542;

    // 0x1406204df: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7721;

    // 0x1406204e7: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v7739;

    // 0x1406204fb: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x479906cf44223e93;

    // 0x140620502: mov dword ptr [rbp - 0x90], r10d
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x140620548: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x846c979b6aa5db8c;

    // 0x1406205a3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x95576716d29bfbd;

    // 0x1406205aa: mov dword ptr [rbp - 0xcc], r10d
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x140620640: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v8140;

    // 0x140620654: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8170;

    // 0x1406206a2: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v8286;

    // 0x1406206a9: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v8308;

    // 0x140620785: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v8523;

    // 0x14062078d: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xffffffe1fb2605ae;

    // 0x1406207b9: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v8621;

    // 0x1406207c1: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v8639;

    // 0x1406207d6: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t341;
    *(uint8_t*)0x7fff001fed7e = t342;
    *(uint8_t*)0x7fff001fed7d = t343;
    *(uint8_t*)0x7fff001fed7c = t344;
    *(uint8_t*)0x7fff001fed7b = t345;
    *(uint8_t*)0x7fff001fed7a = t346;
    *(uint8_t*)0x7fff001fed79 = t347;
    *(uint64_t*)0x7fff001fed78 = v8677;

    // 0x140620857: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t348;
    *(uint8_t*)0x7fff001fedc6 = t349;
    *(uint8_t*)0x7fff001fedc5 = t350;
    *(uint8_t*)0x7fff001fedc4 = t351;
    *(uint8_t*)0x7fff001fedc3 = t352;
    *(uint8_t*)0x7fff001fedc2 = t353;
    *(uint8_t*)0x7fff001fedc1 = t354;
    *(uint64_t*)0x7fff001fedc0 = v8814;

    // 0x1406208da: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x1406208ff: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xffe00040;

    // 0x140620906: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x1fffc0;

    // 0x140620b40: cmp r8, r10
    *(bytes<0>*)<sym> = 0xffffffff001ff000;

    // 0x140620b4e: mov qword ptr [r10], r13
    *(uint8_t*)0x7fff001fee47 = 0x2;
    *(uint8_t*)0x7fff001fee46 = 0xb8;
    *(uint8_t*)0x7fff001fee45 = 0x89;
    *(uint8_t*)0x7fff001fee44 = 0x9f;
    *(uint8_t*)0x7fff001fee43 = 0x67;
    *(uint8_t*)0x7fff001fee42 = 0xd9;
    *(uint8_t*)0x7fff001fee41 = 0x50;
    *(uint64_t*)0x7fff001fee40 = v9719;

    // 0x140620b58: mov qword ptr [r10 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t355;
    *(uint8_t*)0x7fff001fee4e = t356;
    *(uint8_t*)0x7fff001fee4d = t357;
    *(uint8_t*)0x7fff001fee4c = t358;
    *(uint8_t*)0x7fff001fee4b = t359;
    *(uint8_t*)0x7fff001fee4a = t360;
    *(uint8_t*)0x7fff001fee49 = t361;
    *(uint64_t*)0x7fff001fee48 = v9732;

    // 0x140620b60: mov qword ptr [r10 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t362;
    *(uint8_t*)0x7fff001fee76 = t363;
    *(uint8_t*)0x7fff001fee75 = t364;
    *(uint8_t*)0x7fff001fee74 = t365;
    *(uint8_t*)0x7fff001fee73 = t366;
    *(uint8_t*)0x7fff001fee72 = t367;
    *(uint8_t*)0x7fff001fee71 = t368;
    *(uint64_t*)0x7fff001fee70 = v9745;

    // 0x140620b64: mov qword ptr [r10 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t369;
    *(uint8_t*)0x7fff001feece = t370;
    *(uint8_t*)0x7fff001feecd = t371;
    *(uint8_t*)0x7fff001feecc = t372;
    *(uint8_t*)0x7fff001feecb = t373;
    *(uint8_t*)0x7fff001feeca = t374;
    *(uint8_t*)0x7fff001feec9 = t375;
    *(uint64_t*)0x7fff001feec8 = v9154;

    // 0x140620b6b: mov qword ptr [r10 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t376;
    *(uint8_t*)0x7fff001fef2e = t377;
    *(uint8_t*)0x7fff001fef2d = t378;
    *(uint8_t*)0x7fff001fef2c = t379;
    *(uint8_t*)0x7fff001fef2b = t380;
    *(uint8_t*)0x7fff001fef2a = t381;
    *(uint8_t*)0x7fff001fef29 = t382;
    *(uint64_t*)0x7fff001fef28 = v9234;

    // 0x140620b72: mov qword ptr [r10 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9393;

    // 0x140620b79: mov qword ptr [r10 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9602;

    // 0x140620b80: mov qword ptr [r10 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9610;

    // 0x140620be8: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t383;
    *(uint8_t*)0x7fff001fefb6 = t384;
    *(uint8_t*)0x7fff001fefb5 = t385;
    *(uint8_t*)0x7fff001fefb4 = t386;
    *(uint8_t*)0x7fff001fefb3 = t387;
    *(uint8_t*)0x7fff001fefb2 = t388;
    *(uint8_t*)0x7fff001fefb1 = t389;
    *(uint64_t*)0x7fff001fefb0 = v9890;

    // 0x140620c02: mov qword ptr [r10 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v9954;

    // 0x140620c09: mov qword ptr [r10 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9962;

    // 0x140620cc2: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xf7;
    *(uint8_t*)0x7fff001fefde = 0x32;
    *(uint8_t*)0x7fff001fefdd = 0xa9;
    *(uint8_t*)0x7fff001fefdc = 0xa9;
    *(uint8_t*)0x7fff001fefdb = 0x69;
    *(uint8_t*)0x7fff001fefda = 0x5;
    *(uint8_t*)0x7fff001fefd9 = 0xdd;
    *(uint64_t*)0x7fff001fefd8 = v10168;

    // 0x140a93c14: push rbp
    *(uint8_t*)0x7fff001fee37 = t390;
    *(uint8_t*)0x7fff001fee36 = t391;
    *(uint8_t*)0x7fff001fee35 = t392;
    *(uint8_t*)0x7fff001fee34 = t393;
    *(uint8_t*)0x7fff001fee33 = t394;
    *(uint8_t*)0x7fff001fee32 = t395;
    *(uint8_t*)0x7fff001fee31 = t396;
    *(uint64_t*)0x7fff001fee30 = v10369;

    // 0x140a93c23: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0x2;
    *(uint8_t*)0x7fff001feb66 = 0xb8;
    *(uint8_t*)0x7fff001feb65 = 0x89;
    *(uint8_t*)0x7fff001feb64 = 0x9f;
    *(uint8_t*)0x7fff001feb63 = 0x67;
    *(uint8_t*)0x7fff001feb62 = 0xd9;
    *(uint8_t*)0x7fff001feb61 = 0x50;
    *(uint64_t*)0x7fff001feb60 = v10396;

    // 0x140a93c2f: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = t397;
    *(uint8_t*)0x7fff001febee = t398;
    *(uint8_t*)0x7fff001febed = t399;
    *(uint8_t*)0x7fff001febec = t400;
    *(uint8_t*)0x7fff001febeb = t401;
    *(uint8_t*)0x7fff001febea = t402;
    *(uint8_t*)0x7fff001febe9 = t403;
    *(uint64_t*)0x7fff001febe8 = v10409;

    // 0x140a93c4a: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb9af0e83337b2e76;

    // 0x140a93c53: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10441;

    // 0x140a93c66: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb9af0e83337b2e75;

    // 0x140a93c6e: mov dword ptr [rbp - 0x288], edx
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint8_t*)0x7fff001feba8 = 0x0;
    *(uint32_t*)0x7fff001feba8 = 0x0;

    // 0x140a93c80: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1dca24a279fbb2fe;

    // 0x140a93cc6: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10503;

    // 0x140a93cdf: mov qword ptr [rbp - 0x380], rcx
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v10594;

    // 0x140a93ceb: mov qword ptr [rbp - 0x378], rcx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v10607;

    // 0x140a93cf7: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = t404;
    *(uint8_t*)0x7fff001febde = t405;
    *(uint8_t*)0x7fff001febdd = t406;
    *(uint8_t*)0x7fff001febdc = t407;
    *(uint8_t*)0x7fff001febdb = t408;
    *(uint8_t*)0x7fff001febda = t409;
    *(uint8_t*)0x7fff001febd9 = t410;
    *(uint64_t*)0x7fff001febd8 = v10620;

    // 0x140a93d03: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v10633;

    // 0x140a93d0f: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t411;
    *(uint8_t*)0x7fff001fed86 = t412;
    *(uint8_t*)0x7fff001fed85 = t413;
    *(uint8_t*)0x7fff001fed84 = t414;
    *(uint8_t*)0x7fff001fed83 = t415;
    *(uint8_t*)0x7fff001fed82 = t416;
    *(uint8_t*)0x7fff001fed81 = t417;
    *(uint64_t*)0x7fff001fed80 = v10646;

    // 0x140a93d1e: mov qword ptr [rbp - 0x398], rcx
    *(uint8_t*)0x7fff001fea9f = t418;
    *(uint8_t*)0x7fff001fea9e = t419;
    *(uint8_t*)0x7fff001fea9d = t420;
    *(uint8_t*)0x7fff001fea9c = t421;
    *(uint8_t*)0x7fff001fea9b = t422;
    *(uint8_t*)0x7fff001fea9a = t423;
    *(uint8_t*)0x7fff001fea99 = t424;
    *(uint64_t*)0x7fff001fea98 = v10659;

    // 0x140a93d2d: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x1;
    *(uint8_t*)0x7fff001feb6b = 0x40;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x3d;
    *(uint64_t*)0x7fff001feb68 = v10672;

    // 0x140a93d3c: mov qword ptr [rbp - 0x390], rcx
    *(uint8_t*)0x7fff001feaa7 = t425;
    *(uint8_t*)0x7fff001feaa6 = t426;
    *(uint8_t*)0x7fff001feaa5 = t427;
    *(uint8_t*)0x7fff001feaa4 = t428;
    *(uint8_t*)0x7fff001feaa3 = t429;
    *(uint8_t*)0x7fff001feaa2 = t430;
    *(uint8_t*)0x7fff001feaa1 = t431;
    *(uint64_t*)0x7fff001feaa0 = v10685;

    // 0x140a93d4b: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v10698;

    // 0x140a93d5a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t432;
    *(uint8_t*)0x7fff001fee0e = t433;
    *(uint8_t*)0x7fff001fee0d = t434;
    *(uint8_t*)0x7fff001fee0c = t435;
    *(uint8_t*)0x7fff001fee0b = t436;
    *(uint8_t*)0x7fff001fee0a = t437;
    *(uint8_t*)0x7fff001fee09 = t438;
    *(uint64_t*)0x7fff001fee08 = v10711;

    // 0x140a93d5e: mov ecx, dword ptr [r12 + 0x100]
    *(bytes<0>*)<sym> = t439;

    // 0x140a93d66: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = t440;
    *(uint8_t*)0x7fff001feaae = t441;
    *(uint8_t*)0x7fff001feaad = t442;
    *(uint8_t*)0x7fff001feaac = t443;
    *(uint8_t*)0x7fff001feaab = t275;
    *(uint8_t*)0x7fff001feaaa = t276;
    *(uint8_t*)0x7fff001feaa9 = t277;
    *(uint64_t*)0x7fff001feaa8 = v10725;

    // 0x140a93d75: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v10738;

    // 0x140a93d84: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = t444;
    *(uint8_t*)0x7fff001fec16 = t445;
    *(uint8_t*)0x7fff001fec15 = t446;
    *(uint8_t*)0x7fff001fec14 = t447;
    *(uint8_t*)0x7fff001fec13 = t448;
    *(uint8_t*)0x7fff001fec12 = t449;
    *(uint8_t*)0x7fff001fec11 = t450;
    *(uint64_t*)0x7fff001fec10 = v10751;

    // 0x140a93d93: mov qword ptr [rbp - 0x3a8], rcx
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v10764;

    // 0x140a93da2: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t451;
    *(uint8_t*)0x7fff001fecfe = t452;
    *(uint8_t*)0x7fff001fecfd = t453;
    *(uint8_t*)0x7fff001fecfc = t454;
    *(uint8_t*)0x7fff001fecfb = t455;
    *(uint8_t*)0x7fff001fecfa = t456;
    *(uint8_t*)0x7fff001fecf9 = t457;
    *(uint64_t*)0x7fff001fecf8 = v10777;

    // 0x140a93db1: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t458;
    *(uint8_t*)0x7fff001fed4e = t459;
    *(uint8_t*)0x7fff001fed4d = t460;
    *(uint8_t*)0x7fff001fed4c = t461;
    *(uint8_t*)0x7fff001fed4b = t462;
    *(uint8_t*)0x7fff001fed4a = t463;
    *(uint8_t*)0x7fff001fed49 = t464;
    *(uint64_t*)0x7fff001fed48 = v10790;

    // 0x140a93dc0: mov qword ptr [rbp - 0x3d0], rcx
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v10803;

    // 0x140a93dcf: mov qword ptr [rbp - 0x3c8], rcx
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v10816;

    // 0x140a93dde: mov qword ptr [rbp - 0x3d8], rcx
    *(uint8_t*)0x7fff001fea5f = t465;
    *(uint8_t*)0x7fff001fea5e = t466;
    *(uint8_t*)0x7fff001fea5d = t467;
    *(uint8_t*)0x7fff001fea5c = t468;
    *(uint8_t*)0x7fff001fea5b = t469;
    *(uint8_t*)0x7fff001fea5a = t470;
    *(uint8_t*)0x7fff001fea59 = t471;
    *(uint64_t*)0x7fff001fea58 = v10829;

    // 0x140a93ded: mov qword ptr [rbp - 0x3e8], rcx
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v10842;

    // 0x140a93dfc: mov qword ptr [rbp - 0x3e0], rcx
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v10855;

    // 0x140a93e39: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v10576;

    // 0x140a93e7f: mov qword ptr [rbp - 0xe0], rbx
    *(uint64_t*)0x7fff001fed50 = v10528;

    // 0x140a93eb6: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11047;

    // 0x140a93f0d: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v10505;

    // 0x140a93f27: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v11157;

    // 0x140a93f45: mov qword ptr [rbp - 0x230], rax
    *(uint64_t*)0x7fff001fec00 = v11182;

    // 0x140a93f52: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v11202;

    // 0x140a93f65: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v11227;

    // 0x140a93f8e: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v11273;

    // 0x140a93fa6: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v11302;

    // 0x140a93fb6: mov qword ptr [rbp - 0x140], rdx
    *(uint64_t*)0x7fff001fecf0 = v11340;

    // 0x140a93fcb: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v11369;

    // 0x140a93fd9: mov qword ptr [rbp - 0x3c0], r12
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x7f;
    *(uint8_t*)0x7fff001fea74 = 0xff;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x1f;
    *(uint8_t*)0x7fff001fea71 = 0xee;
    *(uint64_t*)0x7fff001fea70 = v10359;

    // 0x140a93fe3: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0xf7;
    *(uint8_t*)0x7fff001fee06 = 0x32;
    *(uint8_t*)0x7fff001fee05 = 0xa9;
    *(uint8_t*)0x7fff001fee04 = 0xa9;
    *(uint8_t*)0x7fff001fee03 = 0x69;
    *(uint8_t*)0x7fff001fee02 = 0x5;
    *(uint8_t*)0x7fff001fee01 = 0xdd;
    *(uint64_t*)0x7fff001fee00 = v10422;

    // 0x140a93ff8: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a93ffe: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a94004: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11475;

    // 0x140a9402b: mov dword ptr [rbp - 0xc8], ecx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x140a94037: mov qword ptr [rbp - 0x3b0], rax
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v11571;

    // 0x140a9404e: cmp r12b, dl
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a94058: mov byte ptr [rbp - 0xd], cl
    *(uint8_t*)0x7fff001fee23 = 0x0;

    // 0x140a9405b: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a94062: mov dword ptr [rbp - 0x100], eax
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x140a94074: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v11291;

    // 0x140a94081: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v11249;

    // 0x140a94094: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v11736;

    // 0x140a940ad: mov dword ptr [rbp - 0x160], ecx
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x140a940b6: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v11225;

    // 0x140a940cd: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v11838;

    // 0x140a940d9: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11863;

    // 0x140a940e4: cmp r12b, al
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a940f3: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a940fd: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v11933;

    // 0x140a9412a: mov qword ptr [rbp - 0x250], rdx
    *(uint64_t*)0x7fff001febe0 = v11997;

    // 0x140a94155: mov byte ptr [rbp - 0x238], bl
    *(uint8_t*)0x7fff001febf8 = 0x0;

    // 0x140a9415b: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a94160: cmp r12b, al
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a94169: mov dword ptr [rbp - 0x120], eax
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x140a941fd: cmp r9, rax
    *(bytes<0>*)<sym> = 0xeaf17a86c72a03a2;

    // 0x140a94203: mov dword ptr [rbp - 0x284], ecx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x1;
    *(uint32_t*)0x7fff001febac = 0x1;

    // 0x140a94210: mov dword ptr [rbp - 0xf4], esi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x140a94223: mov qword ptr [rbp - 0x240], rdx
    *(uint64_t*)0x7fff001febf0 = v12153;

    // 0x140a9423e: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0x52;

    // 0x140a94254: mov qword ptr [rbp - 0x1f0], r10
    *(uint8_t*)0x7fff001fec47 = 0xa7;
    *(uint8_t*)0x7fff001fec46 = 0x2a;
    *(uint8_t*)0x7fff001fec45 = 0x96;
    *(uint8_t*)0x7fff001fec44 = 0x48;
    *(uint64_t*)0x7fff001fec40 = v12219;

    // 0x140a94269: cmp r9, rax
    *(bytes<0>*)<sym> = 0x263daeb7753d6ba6;

    // 0x140a9426f: mov dword ptr [rbp - 0x280], ecx
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint8_t*)0x7fff001febb0 = 0x1;
    *(uint32_t*)0x7fff001febb0 = 0x1;

    // 0x140a9427b: mov dword ptr [rbp - 0xf8], esi
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x140a942c4: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xab4a568cad1bf496;

    // 0x140a942ca: mov dword ptr [rbp - 0x27c], ecx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x1;
    *(uint32_t*)0x7fff001febb4 = 0x1;

    // 0x140a942d8: mov dword ptr [rbp - 0xf0], eax
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x140a94304: mov dword ptr [rbp - 0x210], edx
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x140a94320: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a94328: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a9432e: mov dword ptr [rbp - 0x218], edx
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x140a9434a: mov qword ptr [rbp - 0x2b8], r10
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v12600;

    // 0x140a94362: mov qword ptr [rbp - 0x1f8], rdx
    *(uint64_t*)0x7fff001fec38 = v12778;

    // 0x140a94379: mov dword ptr [rbp - 0x228], r9d
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x0;
    *(uint32_t*)0x7fff001fec08 = 0x0;

    // 0x140a94380: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a94387: cmp r12b, sil
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a94391: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x140a9439a: mov dword ptr [rbp - 0x200], ecx
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x140a943a3: mov qword ptr [rbp - 0x370], rax
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v12883;

    // 0x140a943d8: mov qword ptr [rbp - 0x208], rcx
    *(uint64_t*)0x7fff001fec28 = v12952;

    // 0x140a943ee: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11269;

    // 0x140a9442a: cmp r11b, r13b
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a94437: mov byte ptr [rbp - 9], r14b
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x140a9443b: cmp r14b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a94446: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v13126;

    // 0x140a9446d: mov qword ptr [rbp - 0x1e8], r8
    *(uint64_t*)0x7fff001fec48 = v13174;

    // 0x140a94490: mov byte ptr [rbp - 0xc], dil
    *(uint8_t*)0x7fff001fee24 = 0x0;

    // 0x140a94494: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a9449e: cmp r11b, al
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a944a8: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v13283;

    // 0x140a944d5: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v13347;

    // 0x140a94503: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x140a9451d: cmp r13b, bl
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a9452d: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140a94531: cmp r14b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a9453c: mov qword ptr [rbp - 0x2b0], r10
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v13507;

    // 0x140a945a4: cmp r12b, r13b
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a945b9: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v13664;

    // 0x140a945c0: cmp r9b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a945cb: mov qword ptr [rbp - 0x1c8], r10
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint64_t*)0x7fff001fec68 = v13698;

    // 0x140a945fe: mov qword ptr [rbp - 0x1e0], rdx
    *(uint64_t*)0x7fff001fec50 = v13750;

    // 0x140a9462d: mov byte ptr [rbp - 0xb], r10b
    *(uint8_t*)0x7fff001fee25 = 0x0;

    // 0x140a94631: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a9463e: cmp r12b, r9b
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a94647: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v13859;

    // 0x140a94688: mov qword ptr [rbp - 0x178], r9
    *(uint64_t*)0x7fff001fecb8 = v13945;

    // 0x140a9468f: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a94695: cmp r12b, al
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a9469e: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v13995;

    // 0x140a946fd: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v14024;

    // 0x140a94727: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v14152;

    // 0x140a94739: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x3c2f7bc0aaf59312;

    // 0x140a9473f: mov dword ptr [rbp - 0x278], ecx
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x1;
    *(uint32_t*)0x7fff001febb8 = 0x1;

    // 0x140a9474a: mov dword ptr [rbp - 0xec], edx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x140a94797: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9387a98fc93f5a75;

    // 0x140a9479d: mov dword ptr [rbp - 0x274], ecx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x1;
    *(uint32_t*)0x7fff001febbc = 0x1;

    // 0x140a947a6: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x140a947c3: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint64_t*)0x7fff001fec88 = v14351;

    // 0x140a947dc: cmp r12b, al
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a947e6: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a947eb: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v14438;

    // 0x140a9483b: mov qword ptr [rbp - 0x3b8], rcx
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v14558;

    // 0x140a9484b: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140a94860: cmp r12b, dil
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a9486a: mov dword ptr [rbp - 0x198], r14d
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x140a94871: cmp r14b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a9487c: mov dword ptr [rbp - 0x190], esi
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x140a948a6: mov qword ptr [rbp - 0x300], rax
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v14711;

    // 0x140a948c5: cmp r12b, sil
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a948db: mov byte ptr [rbp - 0xa], bl
    *(uint8_t*)0x7fff001fee26 = 0x0;

    // 0x140a948de: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a948e9: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v14813;

    // 0x140a94923: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v14881;

    // 0x140a94954: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140a94958: cmp r9b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a9495f: cmp r12b, sil
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a94969: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v15002;

    // 0x140a9499c: mov qword ptr [rbp - 0x308], rax
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v15068;

    // 0x140a949c9: mov byte ptr [rbp - 5], r14b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x140a949cd: cmp r14b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a949d4: cmp r12b, sil
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a949de: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v15182;

    // 0x140a94a02: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v15226;

    // 0x140a94a29: mov byte ptr [rbp - 7], dl
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x140a94a2c: cmp dl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a94a32: cmp r12b, r11b
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a94a3b: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v15324;

    // 0x140a94a6a: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v15374;

    // 0x140a94aa8: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140a94aab: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a94ab1: cmp r12b, dl
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a94abb: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v15510;

    // 0x140a94ae3: mov qword ptr [rbp - 0x2d8], rsi
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v15556;

    // 0x140a94b06: cmp r12b, dl
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a94b10: mov byte ptr [rbp - 6], cl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x140a94b13: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a94b1a: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v15658;

    // 0x140a94bb0: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x51dc0af78fcbaff5;

    // 0x140a94bb6: mov qword ptr [rbp - 0x368], rcx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v15841;

    // 0x140a94bc3: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v15854;

    // 0x140a94bd4: mov qword ptr [rbp - 0x1b8], r11
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint64_t*)0x7fff001fec78 = v15755;

    // 0x140a94c01: mov qword ptr [rbp - 0x1c0], r10
    *(uint64_t*)0x7fff001fec70 = v15815;

    // 0x140a94c16: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x5b5f35566d80e024;

    // 0x140a94c1c: mov dword ptr [rbp - 0x270], ecx
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint8_t*)0x7fff001febc0 = 0x1;
    *(uint32_t*)0x7fff001febc0 = 0x1;

    // 0x140a94c27: mov dword ptr [rbp - 0xa8], edx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x140a94c70: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x75b49a7c8c6a0601;

    // 0x140a94c76: mov dword ptr [rbp - 0x26c], ecx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x1;
    *(uint32_t*)0x7fff001febc4 = 0x1;

    // 0x140a94c82: mov dword ptr [rbp - 0x108], edx
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x140a94cc9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x5cbd92f887348274;

    // 0x140a94ccf: mov dword ptr [rbp - 0x268], ecx
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint8_t*)0x7fff001febc8 = 0x1;
    *(uint32_t*)0x7fff001febc8 = 0x1;

    // 0x140a94cda: mov dword ptr [rbp - 0xfc], edx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x140a94db2: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v16416;

    // 0x140a94de0: mov qword ptr [rbp - 0x188], rbx
    *(uint64_t*)0x7fff001feca8 = v16476;

    // 0x140a94e11: mov qword ptr [rbp - 0x180], rbx
    *(uint64_t*)0x7fff001fecb0 = v16536;

    // 0x140a94e57: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x7f;
    *(uint8_t*)0x7fff001feb1c = 0xff;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x1f;
    *(uint8_t*)0x7fff001feb19 = 0xec;
    *(uint64_t*)0x7fff001feb18 = v16616;

    // 0x140a94e63: mov qword ptr [rbp - 0x310], rdx
    *(uint8_t*)0x7fff001feb27 = 0xff;
    *(uint8_t*)0x7fff001feb26 = 0xff;
    *(uint8_t*)0x7fff001feb25 = 0xff;
    *(uint8_t*)0x7fff001feb24 = 0xff;
    *(uint8_t*)0x7fff001feb23 = 0xff;
    *(uint8_t*)0x7fff001feb22 = 0xff;
    *(uint8_t*)0x7fff001feb21 = 0xfe;
    *(uint64_t*)0x7fff001feb20 = v16635;

    // 0x140a94e90: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t472;
    *(uint8_t*)0x7fff001fee1e = t473;
    *(uint8_t*)0x7fff001fee1d = t474;
    *(uint8_t*)0x7fff001fee1c = t475;
    *(uint8_t*)0x7fff001fee1b = t476;
    *(uint8_t*)0x7fff001fee1a = t477;
    *(uint8_t*)0x7fff001fee19 = t478;
    *(uint64_t*)0x7fff001fee18 = v16662;

    // 0x140a94ea6: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v16371;

    // 0x140a94eb3: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t479;
    *(uint8_t*)0x7fff001fee0e = t480;
    *(uint8_t*)0x7fff001fee0d = t481;
    *(uint8_t*)0x7fff001fee0c = t482;
    *(uint8_t*)0x7fff001fee0b = t483;
    *(uint8_t*)0x7fff001fee0a = t484;
    *(uint8_t*)0x7fff001fee09 = t485;
    *(uint64_t*)0x7fff001fee08 = v16722;

    // 0x140a94ecf: mov qword ptr [rbp - 0x360], rax
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x16;
    *(uint8_t*)0x7fff001fead3 = 0x35;
    *(uint8_t*)0x7fff001fead2 = 0x38;
    *(uint8_t*)0x7fff001fead1 = 0x2c;
    *(uint64_t*)0x7fff001fead0 = v16748;

    // 0x140a94ee5: mov qword ptr [rbp - 0x358], rdx
    *(uint8_t*)0x7fff001feadf = 0xd6;
    *(uint8_t*)0x7fff001feade = 0x5a;
    *(uint8_t*)0x7fff001feadd = 0xa5;
    *(uint8_t*)0x7fff001feadc = 0xd6;
    *(uint8_t*)0x7fff001feadb = 0x35;
    *(uint8_t*)0x7fff001feada = 0x38;
    *(uint8_t*)0x7fff001fead9 = 0x2c;
    *(uint64_t*)0x7fff001fead8 = v16742;

    // 0x140a94f28: mov qword ptr [rbp - 0x340], r11
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v16861;

    // 0x140a94f39: mov qword ptr [rbp - 0x348], rax
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x3;
    *(uint8_t*)0x7fff001feaea = 0x59;
    *(uint8_t*)0x7fff001feae9 = 0x6a;
    *(uint64_t*)0x7fff001feae8 = v16883;

    // 0x140a94f42: cmp r12, r10
    *(bytes<0>*)<sym> = t486;

    // 0x140a94f73: cmp r13, rbx
    *(bytes<0>*)<sym> = v16836;

    // 0x140a94f7a: cmp r12, 1
    *(bytes<0>*)<sym> = 0x29cac7d3ff;

    // 0x140a94f8a: cmp rcx, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t487;

    // 0x140a94f8e: adc r15d, edi
    *(bytes<0>*)<sym> = t488;

    // 0x140a94f91: cmp r14, r10
    *(bytes<0>*)<sym> = t489;

    // 0x140a94f94: adc r15d, esi
    *(bytes<0>*)<sym> = t490;

    // 0x140a94f97: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x140a94f9b: adc r15d, -1
    *(bytes<0>*)<sym> = t491;

    // 0x140a94f9f: sub r15d, eax
    *(bytes<0>*)<sym> = t492;

    // 0x140a94fcf: mov ecx, eax
    *(bytes<0>*)<sym> = t493;

    // 0x140a94ffa: mov ecx, eax
    *(bytes<0>*)<sym> = t494;

    // 0x140a9501f: mov qword ptr [rbp - 0x350], rax
    *(uint8_t*)0x7fff001feae7 = t495;
    *(uint8_t*)0x7fff001feae6 = t496;
    *(uint8_t*)0x7fff001feae5 = t497;
    *(uint8_t*)0x7fff001feae4 = t498;
    *(uint8_t*)0x7fff001feae3 = t499;
    *(uint8_t*)0x7fff001feae2 = t500;
    *(uint8_t*)0x7fff001feae1 = t501;
    *(uint64_t*)0x7fff001feae0 = v17222;

    // 0x140a95029: mov ebx, ecx
    *(bytes<0>*)<sym> = t502;

    // 0x140a9502b: mov dword ptr [rbp - 0x264], ecx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = t503;
    *(uint32_t*)0x7fff001febcc = t502;

    // 0x140a9503b: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t504;
    *(uint8_t*)0x7fff001fed26 = t505;
    *(uint8_t*)0x7fff001fed25 = t506;
    *(uint8_t*)0x7fff001fed24 = t507;
    *(uint8_t*)0x7fff001fed23 = t508;
    *(uint8_t*)0x7fff001fed22 = t509;
    *(uint8_t*)0x7fff001fed21 = t510;
    *(uint64_t*)0x7fff001fed20 = v17083;

    // 0x140a9505c: mov ecx, eax
    *(bytes<0>*)<sym> = t511;

    // 0x140a95068: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = t512;
    *(uint8_t*)0x7fff001fec96 = t513;
    *(uint8_t*)0x7fff001fec95 = t514;
    *(uint8_t*)0x7fff001fec94 = t515;
    *(uint8_t*)0x7fff001fec93 = t516;
    *(uint8_t*)0x7fff001fec92 = t517;
    *(uint8_t*)0x7fff001fec91 = t518;
    *(uint64_t*)0x7fff001fec90 = v17191;

    // 0x140a95081: mov qword ptr [rbp - 0x338], rax
    *(uint8_t*)0x7fff001feaff = t519;
    *(uint8_t*)0x7fff001feafe = t520;
    *(uint8_t*)0x7fff001feafd = t521;
    *(uint8_t*)0x7fff001feafc = t522;
    *(uint8_t*)0x7fff001feafb = t523;
    *(uint8_t*)0x7fff001feafa = t524;
    *(uint8_t*)0x7fff001feaf9 = t525;
    *(uint64_t*)0x7fff001feaf8 = v17346;

    // 0x140a9508b: mov r8d, ecx
    *(bytes<0>*)<sym> = t526;

    // 0x140a950b5: mov ecx, eax
    *(bytes<0>*)<sym> = t527;

    // 0x140a950d3: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feb07 = t528;
    *(uint8_t*)0x7fff001feb06 = t529;
    *(uint8_t*)0x7fff001feb05 = t530;
    *(uint8_t*)0x7fff001feb04 = t531;
    *(uint8_t*)0x7fff001feb03 = t532;
    *(uint8_t*)0x7fff001feb02 = t533;
    *(uint8_t*)0x7fff001feb01 = t534;
    *(uint64_t*)0x7fff001feb00 = v17443;

    // 0x140a950dd: mov esi, ecx
    *(bytes<0>*)<sym> = t535;

    // 0x140a950df: mov dword ptr [rbp - 0x260], ecx
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint8_t*)0x7fff001febd0 = t536;
    *(uint32_t*)0x7fff001febd0 = t535;

    // 0x140a9511a: mov ecx, r9d
    *(bytes<0>*)<sym> = t537;

    // 0x140a95126: mov dword ptr [rbp - 0x25c], r8d
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = t538;
    *(uint32_t*)0x7fff001febd4 = v17366;

    // 0x140a95132: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x5;
    *(uint64_t*)0x7fff001feb40 = v17546;

    // 0x140a95146: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v17563;

    // 0x140a95161: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = t539;
    *(uint8_t*)0x7fff001feb16 = t540;
    *(uint8_t*)0x7fff001feb15 = t541;
    *(uint8_t*)0x7fff001feb14 = t542;
    *(uint8_t*)0x7fff001feb13 = t543;
    *(uint8_t*)0x7fff001feb12 = t544;
    *(uint8_t*)0x7fff001feb11 = t545;
    *(uint64_t*)0x7fff001feb10 = v17587;

    // 0x140a95176: mov qword ptr [rbp - 0x328], r13
    *(uint8_t*)0x7fff001feb0f = t546;
    *(uint8_t*)0x7fff001feb0e = t547;
    *(uint8_t*)0x7fff001feb0d = t548;
    *(uint8_t*)0x7fff001feb0c = t549;
    *(uint8_t*)0x7fff001feb0b = t550;
    *(uint8_t*)0x7fff001feb0a = t551;
    *(uint8_t*)0x7fff001feb09 = t552;
    *(uint64_t*)0x7fff001feb08 = v17616;

    // 0x140a9517d: cmp r10, rax
    *(bytes<0>*)<sym> = t553;

    // 0x140a95180: adc r13d, 0
    *(bytes<0>*)<sym> = t554;

    // 0x140a951a4: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v17679;

    // 0x140a9525b: movzx r9d, r9b
    *(bytes<0>*)<sym> = t555;
    *(bytes<0>*)<sym> = t556;

    // 0x140a9527e: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t557;
    *(uint8_t*)0x7fff001fecbe = t558;
    *(uint8_t*)0x7fff001fecbd = t559;
    *(uint8_t*)0x7fff001fecbc = t560;
    *(uint8_t*)0x7fff001fecbb = t561;
    *(uint8_t*)0x7fff001fecba = t562;
    *(uint8_t*)0x7fff001fecb9 = t563;
    *(uint64_t*)0x7fff001fecb8 = v17950;

    // 0x140a95285: and r9d, r11d
    *(bytes<0>*)<sym> = t564;

    // 0x140a95288: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t565;
    *(uint8_t*)0x7fff001fecc6 = t566;
    *(uint8_t*)0x7fff001fecc5 = t567;
    *(uint8_t*)0x7fff001fecc4 = t568;
    *(uint8_t*)0x7fff001fecc3 = t569;
    *(uint8_t*)0x7fff001fecc2 = t570;
    *(uint8_t*)0x7fff001fecc1 = t571;
    *(uint64_t*)0x7fff001fecc0 = v17970;

    // 0x140a9529e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7318135ae43e45e5;

    // 0x140a952e3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc26e906bba3e9bd2;

    // 0x140a95328: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xbe01e78011b6dc33;

    // 0x140a95342: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v18194;

    // 0x140a954e9: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x19f70cb374bf8a2d;

    // 0x140a9550e: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v18689;

    // 0x140a956ab: cmp r15, rax
    *(bytes<0>*)<sym> = 0x78e37f01c25c224;

    // 0x140a956f3: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfb146d0c1e49d70e;

    // 0x140a9573b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x689bf4544925d5f3;

    // 0x140a95780: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x90f19533c9f5df34;

    // 0x140a957c5: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x4866f453530726e5;

    // 0x140a9583d: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t572;
    *(uint8_t*)0x7fff001fedde = t573;
    *(uint8_t*)0x7fff001feddd = t574;
    *(uint8_t*)0x7fff001feddc = t575;
    *(uint8_t*)0x7fff001feddb = t576;
    *(uint8_t*)0x7fff001fedda = t577;
    *(uint8_t*)0x7fff001fedd9 = t578;
    *(uint64_t*)0x7fff001fedd8 = v19616;

    // 0x140a9584c: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v19638;

    // 0x140a95892: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v19710;

    // 0x140a958bc: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a95905: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a9594d: mov qword ptr [rcx + r12], r14
    *(uint8_t*)0x7fff001feb97 = t579;
    *(uint8_t*)0x7fff001feb96 = t580;
    *(uint8_t*)0x7fff001feb95 = t581;
    *(uint8_t*)0x7fff001feb94 = t582;
    *(uint8_t*)0x7fff001feb93 = t583;
    *(uint8_t*)0x7fff001feb92 = t584;
    *(uint8_t*)0x7fff001feb91 = t585;
    *(uint64_t*)0x7fff001feb90 = v19898;

    // 0x140a95962: mov qword ptr [rcx + r14], rbx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v19774;

    // 0x140a9597e: mov dword ptr [rcx + r14], ebx
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint32_t*)0x7fff001feb90 = 0x0;

    // 0x140a959b0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a959c7: mov dword ptr [rbp - 0x1c8], ebx
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x1;

    // 0x140a95a3d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2dcca90cea209bf3;

    // 0x140a95a82: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x80c54dc0cebe095e;

    // 0x140a95ab4: mov dword ptr [rbp - 0x1b0], ecx
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x140a95ace: cmp r14, rax
    *(bytes<0>*)<sym> = 0x765f270e52d74720;

    // 0x140a95ad9: mov dword ptr [rbp - 0x1a8], eax
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x140a95af6: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v20320;

    // 0x140a95ba6: mov qword ptr [rbp - 0x1e8], r9
    *(uint8_t*)0x7fff001fec4f = 0x28;
    *(uint8_t*)0x7fff001fec4e = 0x24;
    *(uint8_t*)0x7fff001fec4d = 0x4b;
    *(uint8_t*)0x7fff001fec4c = 0x93;
    *(uint8_t*)0x7fff001fec4b = 0x64;
    *(uint8_t*)0x7fff001fec4a = 0x11;
    *(uint8_t*)0x7fff001fec49 = 0x85;
    *(uint64_t*)0x7fff001fec48 = v20528;

    // 0x140a95bf5: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x1;
    *(uint8_t*)0x7fff001fec53 = 0x40;
    *(uint8_t*)0x7fff001fec52 = 0x1b;
    *(uint8_t*)0x7fff001fec51 = 0xd;
    *(uint64_t*)0x7fff001fec50 = v20607;

    // 0x140a95c41: cmp qword ptr [rbp - 0x320], rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a95c4c: cmp rcx, rdi
    *(bytes<0>*)<sym> = t586;

    // 0x140a95c4f: adc esi, dword ptr [rbp - 0x328]
    *(bytes<0>*)<sym> = t587;

    // 0x140a95c55: mov qword ptr [rbp - 0x198], r11
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v20404;

    // 0x140a95c82: cmp rdx, rax
    *(bytes<0>*)<sym> = v20656;

    // 0x140a95c93: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t588;
    *(uint8_t*)0x7fff001fed66 = t589;
    *(uint8_t*)0x7fff001fed65 = t590;
    *(uint8_t*)0x7fff001fed64 = t591;
    *(uint8_t*)0x7fff001fed63 = t592;
    *(uint8_t*)0x7fff001fed62 = t593;
    *(uint8_t*)0x7fff001fed61 = t594;
    *(uint64_t*)0x7fff001fed60 = v20820;

    // 0x140a95ca9: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t595;
    *(uint8_t*)0x7fff001fed6e = t596;
    *(uint8_t*)0x7fff001fed6d = t597;
    *(uint8_t*)0x7fff001fed6c = t598;
    *(uint8_t*)0x7fff001fed6b = t599;
    *(uint8_t*)0x7fff001fed6a = t600;
    *(uint8_t*)0x7fff001fed69 = t601;
    *(uint64_t*)0x7fff001fed68 = v20848;

    // 0x140a95cc5: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = t602;
    *(uint8_t*)0x7fff001fec1e = t603;
    *(uint8_t*)0x7fff001fec1d = t604;
    *(uint8_t*)0x7fff001fec1c = t605;
    *(uint8_t*)0x7fff001fec1b = t606;
    *(uint8_t*)0x7fff001fec1a = t607;
    *(uint8_t*)0x7fff001fec19 = t608;
    *(uint64_t*)0x7fff001fec18 = v20883;

    // 0x140a95ce1: cmp r14, 0x11
    *(bytes<0>*)<sym> = t609;

    // 0x140a95ce5: adc r9d, 0
    *(bytes<0>*)<sym> = t610;

    // 0x140a95d9e: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = t611;
    *(uint8_t*)0x7fff001fec36 = t612;
    *(uint8_t*)0x7fff001fec35 = t613;
    *(uint8_t*)0x7fff001fec34 = t614;
    *(uint8_t*)0x7fff001fec33 = t615;
    *(uint8_t*)0x7fff001fec32 = t616;
    *(uint8_t*)0x7fff001fec31 = t617;
    *(uint64_t*)0x7fff001fec30 = v21127;

    // 0x140a95daa: mov qword ptr [rbp - 0x1f8], r9
    *(uint8_t*)0x7fff001fec3f = t618;
    *(uint8_t*)0x7fff001fec3e = t619;
    *(uint8_t*)0x7fff001fec3d = t620;
    *(uint8_t*)0x7fff001fec3c = t621;
    *(uint8_t*)0x7fff001fec3b = t622;
    *(uint8_t*)0x7fff001fec3a = t623;
    *(uint8_t*)0x7fff001fec39 = t624;
    *(uint64_t*)0x7fff001fec38 = v21157;

    // 0x140a95dc2: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = t625;
    *(uint8_t*)0x7fff001fec2e = t626;
    *(uint8_t*)0x7fff001fec2d = t627;
    *(uint8_t*)0x7fff001fec2c = t628;
    *(uint8_t*)0x7fff001fec2b = t629;
    *(uint8_t*)0x7fff001fec2a = t630;
    *(uint8_t*)0x7fff001fec29 = t631;
    *(uint64_t*)0x7fff001fec28 = v21190;

    // 0x140a95dfb: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t632;
    *(uint8_t*)0x7fff001fee16 = t633;
    *(uint8_t*)0x7fff001fee15 = t634;
    *(uint8_t*)0x7fff001fee14 = t635;
    *(uint8_t*)0x7fff001fee13 = t636;
    *(uint8_t*)0x7fff001fee12 = t637;
    *(uint8_t*)0x7fff001fee11 = t638;
    *(uint64_t*)0x7fff001fee10 = v21240;

    // 0x140a95e49: mov dword ptr [rbp - 0x48], edx
    *(uint32_t*)0x7fff001fede8 = t639;

    // 0x140a95e86: cmp rdx, rax
    *(bytes<0>*)<sym> = t640;

    // 0x140a95ea2: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v21428;

    // 0x140a95ebb: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v21465;

    // 0x140a95f57: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0xa2;
    *(uint8_t*)0x7fff001fed56 = 0x60;
    *(uint8_t*)0x7fff001fed55 = 0xde;
    *(uint8_t*)0x7fff001fed54 = 0x51;
    *(uint8_t*)0x7fff001fed53 = 0xff;
    *(uint8_t*)0x7fff001fed52 = 0xe3;
    *(uint8_t*)0x7fff001fed51 = 0x3;
    *(uint64_t*)0x7fff001fed50 = v21649;

    // 0x140a95fd9: and r12d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t641;

    // 0x140a95fdd: mov qword ptr [rbp - 0x240], r12
    *(uint8_t*)0x7fff001febf7 = t642;
    *(uint8_t*)0x7fff001febf6 = t643;
    *(uint8_t*)0x7fff001febf5 = t644;
    *(uint8_t*)0x7fff001febf4 = t645;
    *(uint8_t*)0x7fff001febf3 = t646;
    *(uint8_t*)0x7fff001febf2 = t647;
    *(uint8_t*)0x7fff001febf1 = t648;
    *(uint64_t*)0x7fff001febf0 = v21795;

    // 0x140a96007: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v21833;

    // 0x140a96012: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t649;
    *(uint8_t*)0x7fff001fee0e = t650;
    *(uint8_t*)0x7fff001fee0d = t651;
    *(uint8_t*)0x7fff001fee0c = t652;
    *(uint8_t*)0x7fff001fee0b = t653;
    *(uint8_t*)0x7fff001fee0a = t654;
    *(uint8_t*)0x7fff001fee09 = t655;
    *(uint64_t*)0x7fff001fee08 = v21855;

    // 0x140a96033: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x55;
    *(uint8_t*)0x7fff001fed86 = 0x33;
    *(uint8_t*)0x7fff001fed85 = 0xaf;
    *(uint8_t*)0x7fff001fed84 = 0xfa;
    *(uint8_t*)0x7fff001fed83 = 0x22;
    *(uint8_t*)0x7fff001fed82 = 0x2f;
    *(uint8_t*)0x7fff001fed81 = 0x56;
    *(uint64_t*)0x7fff001fed80 = v21889;

    // 0x140a9606f: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t656;
    *(uint8_t*)0x7fff001fec76 = t657;
    *(uint8_t*)0x7fff001fec75 = t658;
    *(uint8_t*)0x7fff001fec74 = t659;
    *(uint8_t*)0x7fff001fec73 = t660;
    *(uint8_t*)0x7fff001fec72 = t661;
    *(uint8_t*)0x7fff001fec71 = t662;
    *(uint64_t*)0x7fff001fec70 = v21942;

    // 0x140a96097: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t663;
    *(uint8_t*)0x7fff001fedf6 = t664;
    *(uint8_t*)0x7fff001fedf5 = t665;
    *(uint8_t*)0x7fff001fedf4 = t666;
    *(uint8_t*)0x7fff001fedf3 = t667;
    *(uint8_t*)0x7fff001fedf2 = t668;
    *(uint8_t*)0x7fff001fedf1 = t669;
    *(uint64_t*)0x7fff001fedf0 = v21993;

    // 0x140a960b0: mov dword ptr [rbp - 0x1f0], ecx
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint32_t*)0x7fff001fec40 = t670;

    // 0x140a960d0: mov ecx, edx
    *(bytes<0>*)<sym> = t671;

    // 0x140a960f6: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = t672;
    *(uint8_t*)0x7fff001fec16 = t673;
    *(uint8_t*)0x7fff001fec15 = t674;
    *(uint8_t*)0x7fff001fec14 = t675;
    *(uint8_t*)0x7fff001fec13 = t676;
    *(uint8_t*)0x7fff001fec12 = t677;
    *(uint8_t*)0x7fff001fec11 = t678;
    *(uint64_t*)0x7fff001fec10 = v22109;

    // 0x140a96109: mov ebx, esi
    *(bytes<0>*)<sym> = t679;

    // 0x140a9610b: mov dword ptr [rbp - 0x1b8], esi
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint32_t*)0x7fff001fec78 = t679;

    // 0x140a9612c: mov ecx, edx
    *(bytes<0>*)<sym> = t671;

    // 0x140a96180: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t680;
    *(uint8_t*)0x7fff001fedb6 = t681;
    *(uint8_t*)0x7fff001fedb5 = t682;
    *(uint8_t*)0x7fff001fedb4 = t683;
    *(uint8_t*)0x7fff001fedb3 = t684;
    *(uint8_t*)0x7fff001fedb2 = t685;
    *(uint8_t*)0x7fff001fedb1 = t686;
    *(uint64_t*)0x7fff001fedb0 = v22285;

    // 0x140a96218: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v22468;

    // 0x140a96234: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v22506;

    // 0x140a9623a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v22524;

    // 0x140a96250: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v22544;

    // 0x140a96287: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v22613;

    // 0x140a96291: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v22628;

    // 0x140a9629f: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t687;
    *(uint8_t*)0x7fff001fecae = t688;
    *(uint8_t*)0x7fff001fecad = t689;
    *(uint8_t*)0x7fff001fecac = t690;
    *(uint8_t*)0x7fff001fecab = t691;
    *(uint8_t*)0x7fff001fecaa = t692;
    *(uint8_t*)0x7fff001feca9 = t693;
    *(uint64_t*)0x7fff001feca8 = v22649;

    // 0x140a962c6: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x93925f173e3818a8;

    // 0x140a962cf: mov dword ptr [rbp - 0x1a0], ecx
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x140a9631d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6d9a36f78fa0cc09;

    // 0x140a96326: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x140a96372: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x8f34615e1e676229;

    // 0x140a96378: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;
```
