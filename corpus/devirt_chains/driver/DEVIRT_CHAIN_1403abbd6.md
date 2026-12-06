# Devirtualized pseudocode — chain driver_1403abbd6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403abbd6` |
| seed | `0xf73c8213e8f4ab97` |
| insns_emulated | `3105` |
| expected_insns | `3044` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403bfbb9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2750 |
| raw mem_writes | 2726 |
| stmts after lifting | 5476 |
| constant-only writes before fold | 3605 |
| constant-only writes after fold  | 3605 |
| byte-stores coalesced | 271 |
| stmts killed by DCE | 2647 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff130
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v8347 - v8345)
    t2 = (v8536 - v8345)
    t3 = (v8538 - v8483)
    t4 = (v8349 - v8483)
    t5 = (v8483 + v8345)
    t6 = (v8562 + v8570)
    t7 = (v8554 - v8570)
    t8 = (v8610 + v8574)
    t9 = zext<?>(v8635)
   t10 = zext<?>(v8640)
   t11 = zext<?>(v8648)
   t12 = zext<?>(v8651)
   t13 = zext<?>(v8659)
   t14 = zext<?>(v8668)
   t15 = zext<?>(v8671)
   t16 = zext<?>(v8679)
   t17 = zext<?>(v8688)
   t18 = zext<?>(v8691)
   t19 = zext<?>(v8700)
   t20 = (v8708 >> 0x1b)
   t21 = zext<?>(v8717)
   t22 = zext<?>(v8720)
   t23 = (v8728 >> 0x1a)
   t24 = zext<?>(v8737)
   t25 = zext<?>(v8740)
   t26 = concat(0x0, (((~(v8757) & ~(v8761)) == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v8773)
   t28 = zext<?>(v8776)
   t29 = zext<?>(v8804)
   t30 = zext<?>(v8813)
   t31 = (v8814 << 0x1b)
   t32 = (v8701 | v8824)
   t33 = zext<?>(v8838)
   t34 = (v8846 >> 0x36)
   t35 = (v8855 >> 0x35)
   t36 = zext<?>(v8864)
   t37 = zext<?>(v8867)
   t38 = zext<?>(v8875)
   t39 = concat(0x0, (((~(v8892) & ~(v8896)) == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v8900)
   t41 = zext<?>(v8909)
   t42 = concat(0x0, ((v8930 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v8934)
   t44 = zext<?>(v8942)
   t45 = zext<?>(v8950)
   t46 = zext<?>(v8966)
   t47 = concat(extract<63:16>(v8967), (extract<15:0>(v8848) + zext<?>(v8960)))
   t48 = zext<?>(v8977)
   t49 = zext<?>(v8986)
   t50 = (v8987 << 0x36)
   t51 = (v8831 & v9002)
   t52 = (v9004 | v8995)
   t53 = (v9018 - v9011)
   t54 = zext<?>(v9034)
   t55 = zext<?>(v9037)
   t56 = zext<?>(v9045)
   t57 = zext<?>(v9054)
   t58 = zext<?>(v9063)
   t59 = zext<?>(v9066)
   t60 = zext<?>(v9075)
   t61 = zext<?>(v9080)
   t62 = zext<?>(v9088)
   t63 = zext<?>(v9098)
   t64 = concat(0x0, (((~(v9115) & ~(v9119)) == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v9131)
   t66 = zext<?>(v9142)
   t67 = zext<?>(v9151)
   t68 = (v9152 << 0x1b)
   t69 = (v9089 | v9162)
   t70 = zext<?>(v9176)
   t71 = zext<?>(v9184)
   t72 = zext<?>(v9192)
   t73 = concat(0x0, (((~(v9209) & ~(v9213)) == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v9217)
   t75 = zext<?>(v9226)
   t76 = concat(0x0, ((v9247 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v9251)
   t78 = zext<?>(v9259)
   t79 = zext<?>(v9267)
   t80 = concat(extract<63:16>(v8848), (extract<15:0>(v8848) + zext<?>(v9277)))
   t81 = zext<?>(v9319)
   t82 = (v9169 & v9328)
   t83 = zext<?>(v9337)
   t84 = (v9338 << 0x36)
   t85 = (v9330 | v9346)
   t86 = (v9407 - v9353)
   t87 = (v9417 + v9353)
   t88 = (v9353 - v9011)
   t89 = (v9011 + v9030)
   t90 = (v9431 - v9030)
   t91 = (v9439 + v9461)
   t92 = -(v9461)
   t93 = (v9481 + v9465)
   t94 = (v9574 - v9510)
   t95 = (v9576 - v9364)
   t96 = (v9592 + v9584)
   t97 = (v9604 - v9602)
   t98 = (v9373 - v9602)
   t99 = (v9642 - v9627)
  t100 = (v9658 + v9650)
  t101 = (v9759 + v9747)
  t102 = (v9983 + v9946)
  t103 = (v9987 - v9983)
  t104 = (v9985 + v9668)
  t105 = (v9989 - v9668)
  t106 = (v10013 + v9997)
  t107 = (v11964 ^ v11960)
  t108 = (v11966 * v11960)
  t109 = (v11977 >> 0x3c)
  t110 = (v11986 >> 0x20)
  t111 = (v11988 >> (zext<64>(extract<7:0>(v11979)) & 0x3f))
  t112 = (v11995 ^ v11973)
  t113 = (v12018 * v11960)
  t114 = (v12031 ^ v12029)
  t115 = (v12033 * v12029)
  t116 = (v12044 >> 0x3c)
  t117 = (v12053 >> 0x20)
  t118 = (v12055 >> (zext<64>(extract<7:0>(v12046)) & 0x3f))
  t119 = (v12062 ^ v12040)
  t120 = (v12069 * v12029)
  t121 = (v12025 ^ v12076)
  t122 = (v12089 ^ v12087)
  t123 = (v12091 * v12087)
  t124 = (v12102 >> 0x3c)
  t125 = (v12111 >> 0x20)
  t126 = (v12113 >> (zext<64>(extract<7:0>(v12104)) & 0x3f))
  t127 = (v12127 ^ v12080)
  t128 = (v12120 ^ v12098)
  t129 = (v12136 * v12087)
  t130 = (v12143 ^ v12076)
  t131 = (v12154 ^ v12147)
  t132 = (v12156 | v12129)
  t133 = concat(0x2bdf11, ((v12230 == 1) ? 0x1 : 0x0))
  t134 = (v12236 ^ v12234)
  t135 = (v12238 * v12234)
  t136 = (v12249 >> 0x3c)
  t137 = (v12258 >> 0x20)
  t138 = (v12260 >> (zext<64>(extract<7:0>(v12251)) & 0x3f))
  t139 = (v12267 ^ v12245)
  t140 = (v12281 * v12234)
  t141 = (v12288 ^ v12076)
  t142 = concat(0x0, ((v12307 == 1) ? 0x1 : 0x0))
  t143 = (v12337 ^ v12335)
  t144 = (v12339 * v12335)
  t145 = (v12350 >> 0x3c)
  t146 = (v12359 >> 0x20)
  t147 = (v12361 >> (zext<64>(extract<7:0>(v12352)) & 0x3f))
  t148 = (v12368 ^ v12346)
  t149 = (v12375 * v12335)
  t150 = (v12382 ^ v12076)
  t151 = (v12412 - v12002)
  t152 = (v12451 + v12459)
  t153 = (v12503 ^ v12501)
  t154 = (v12505 * v12501)
  t155 = (v12516 >> 0x3c)
  t156 = (v12525 >> 0x20)
  t157 = (v12527 >> (zext<64>(extract<7:0>(v12518)) & 0x3f))
  t158 = (v12554 ^ v12541)
  t159 = (v12556 * v12541)
  t160 = (v12567 >> 0x3c)
  t161 = (v12576 >> 0x20)
  t162 = (v12578 >> (zext<64>(extract<7:0>(v12569)) & 0x3f))
  t163 = (v12534 ^ v12512)
  t164 = (v12592 * v12501)
  t165 = (v12585 ^ v12563)
  t166 = (v12603 * v12541)
  t167 = (v12610 ^ v12599)
  t168 = (v12621 ^ v12614)
  t169 = (v12632 ^ v12630)
  t170 = (v12634 * v12630)
  t171 = (v12645 >> 0x3c)
  t172 = (v12654 >> 0x20)
  t173 = (v12656 >> (zext<64>(extract<7:0>(v12647)) & 0x3f))
  t174 = (v12663 ^ v12641)
  t175 = (v12670 * v12630)
  t176 = (v12677 ^ v12599)
  t177 = (v12688 ^ v12681)
  t178 = (v12690 | v12623)
  t179 = concat(extract<63:8>(v12623), ((v12738 == 1) ? 0x1 : 0x0))
  t180 = concat(extract<63:8>(v12623), 0x0)
  t181 = (v12751 ^ v12749)
  t182 = (v12753 * v12749)
  t183 = (v12764 >> 0x3c)
  t184 = (v12773 >> 0x20)
  t185 = (v12775 >> (zext<64>(extract<7:0>(v12766)) & 0x3f))
  t186 = (v12782 ^ v12760)
  t187 = (v12789 * v12749)
  t188 = (v12796 ^ v12599)
  t189 = concat(0x0, ((v12822 == 1) ? 0x1 : 0x0))
  t190 = (v12830 ^ v12828)
  t191 = (v12832 * v12828)
  t192 = (v12843 >> 0x3c)
  t193 = (v12852 >> 0x20)
  t194 = (v12854 >> (zext<64>(extract<7:0>(v12845)) & 0x3f))
  t195 = (v12861 ^ v12839)
  t196 = (v12888 * v12828)
  t197 = (v12895 ^ v12599)
  t198 = (v12899 - v12010)
  t199 = (v12938 + v12930)
  t200 = zext<?>(v12971)
  t201 = zext<?>(v12974)
  t202 = zext<?>(v12982)
  t203 = zext<?>(v12993)
  t204 = zext<?>(v12998)
  t205 = zext<?>(v13006)
  t206 = zext<?>(v13015)
  t207 = zext<?>(v13024)
  t208 = zext<?>(v13033)
  t209 = (v13041 >> 0x1d)
  t210 = (v13050 >> 0x1c)
  t211 = zext<?>(v13059)
  t212 = concat(0x0, ((v13076 == 1) ? 0x1 : 0x0))
  t213 = concat(0x0, (((~(v13093) & ~(v13097)) == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v13101)
  t215 = zext<?>(v13112)
  t216 = zext<?>(v13117)
  t217 = zext<?>(v13125)
  t218 = zext<?>(v13134)
  t219 = zext<?>(v13143)
  t220 = (v13135 << 0x1d)
  t221 = (v13034 | v13151)
  t222 = (v13165 >> 0x3a)
  t223 = (v11962 >> 0x39)
  t224 = concat(extract<63:8>(v13174), (extract<7:0>(v13174) & 0x1e))
  t225 = concat(0x6e43b, ((v13190 == 1) ? 0x1 : 0x0))
  t226 = concat(extract<63:8>(v13102), ((v13203 == 1) ? 0x1 : 0x0))
  t227 = concat(0x0, (((v13076 == 1) ? 0x1 : 0x0) & ((v13203 == 1) ? 0x1 : 0x0)))
  t228 = concat(0x0, ((((v13076 == 1) ? 0x1 : 0x0) & ((v13203 == 1) ? 0x1 : 0x0)) | ((v13190 == 1) ? 0x1 : 0x0)))
  t229 = zext<?>(v13221)
  t230 = zext<?>(v13230)
  t231 = concat(extract<63:8>(v13231), ((v13244 == 1) ? 0x1 : 0x0))
  t232 = concat(0x0, ((((~(v13093) & ~(v13097)) == 1) ? 0x1 : 0x0) & ((v13244 == 1) ? 0x1 : 0x0)))
  t233 = concat(0x4a1dd6a4168545, (((~(v13257) & ~(v13261)) == 1) ? 0x1 : 0x0))
  t234 = concat(0x4a1dd6a4168545, ((((~(v13257) & ~(v13261)) == 1) ? 0x1 : 0x0) | ((((~(v13093) & ~(v13097)) == 1) ? 0x1 : 0x0) & ((v13244 == 1) ? 0x1 : 0x0))))
  t235 = concat(0x4a1dd6a4168545, (((((~(v13257) & ~(v13261)) == 1) ? 0x1 : 0x0) | ((((~(v13093) & ~(v13097)) == 1) ? 0x1 : 0x0) & ((v13244 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v13174) & 0x1e)))
  t236 = concat(0x0, (((((v13076 == 1) ? 0x1 : 0x0) & ((v13203 == 1) ? 0x1 : 0x0)) | ((v13190 == 1) ? 0x1 : 0x0)) + extract<7:0>(v13167)))
  t237 = (v13338 & v13158)
  t238 = concat(0x0, ((((((v13076 == 1) ? 0x1 : 0x0) & ((v13203 == 1) ? 0x1 : 0x0)) | ((v13190 == 1) ? 0x1 : 0x0)) + extract<7:0>(v13167)) - (((((~(v13257) & ~(v13261)) == 1) ? 0x1 : 0x0) | ((((~(v13093) & ~(v13097)) == 1) ? 0x1 : 0x0) & ((v13244 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v13174) & 0x1e))))
  t239 = concat(0x0, (((((((v13076 == 1) ? 0x1 : 0x0) & ((v13203 == 1) ? 0x1 : 0x0)) | ((v13190 == 1) ? 0x1 : 0x0)) + extract<7:0>(v13167)) - (((((~(v13257) & ~(v13261)) == 1) ? 0x1 : 0x0) | ((((~(v13093) & ~(v13097)) == 1) ? 0x1 : 0x0) & ((v13244 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v13174) & 0x1e))) + 0xf))
  t240 = zext<?>(v13364)
  t241 = (v13365 << 0x3a)
  t242 = (v13340 | v13367)
  t243 = concat(extract<63:8>(v13367), 0x1)
  t244 = concat(extract<63:8>(v13367), 0x7f)
  t245 = (v13408 - v13374)
  t246 = (v13424 - v13374)
  t247 = (v13426 - v13418)
  t248 = (v13455 + v13374)
  t249 = (v13473 - v13475)
  t250 = concat(extract<63:8>(v13489), 0x1)
  t251 = concat(extract<63:8>(v13489), 0x0)
  t252 = (v13837 - v13800)
  t253 = (v13855 - v13800)
  t254 = (v13847 + v13800)
  t255 = (v13862 - v13847)
  t256 = (v13880 + v13872)
  t257 = (v12404 - v13941)
  t258 = (v13945 + v13953)
  t259 = zext<?>(v14319)
  t260 = zext<?>(v14470)
  t261 = zext<?>(v14531)
  t262 = zext<?>(v14562)
  t263 = zext<?>(v14593)
  t264 = zext<?>(v14924)
  t265 = zext<?>(v15015)
  t266 = (v17505 - v17821)
  t267 = (v17927 - v17876)
  t268 = (v17876 + v17821)
  t269 = (v17949 - v17947)
  t270 = (v17866 - v17975)
  t271 = (v18027 - v17908)
  t272 = (v18037 + v18029)
  t273 = concat(extract<63:8>(v18029), 0x1)
  t274 = (v18104 + v17917)
  t275 = (v18552 - v18125)
  t276 = (v18554 + v18217)
  t277 = (v18217 - v18564)
  t278 = (v18568 + v18576)
  t279 = (v18209 + v18576)
  t280 = (v18576 + v18554)
  t281 = (v18564 + v18303)
  t282 = extract<63:56>(v2048)
  t283 = extract<55:48>(v2048)
  t284 = extract<47:40>(v2048)
  t285 = extract<39:32>(v2048)
  t286 = extract<31:24>(v2048)
  t287 = extract<23:16>(v2048)
  t288 = extract<15:8>(v2048)
  t289 = extract<63:56>(v2050)
  t290 = extract<55:48>(v2050)
  t291 = extract<47:40>(v2050)
  t292 = extract<39:32>(v2050)
  t293 = extract<31:24>(v2050)
  t294 = extract<23:16>(v2050)
  t295 = extract<15:8>(v2050)
  t296 = extract<63:56>(v2054)
  t297 = extract<55:48>(v2054)
  t298 = extract<47:40>(v2054)
  t299 = extract<39:32>(v2054)
  t300 = extract<31:24>(v2054)
  t301 = extract<23:16>(v2054)
  t302 = extract<15:8>(v2054)
  t303 = extract<63:56>(v2058)
  t304 = extract<55:48>(v2058)
  t305 = extract<47:40>(v2058)
  t306 = extract<39:32>(v2058)
  t307 = extract<31:24>(v2058)
  t308 = extract<23:16>(v2058)
  t309 = extract<15:8>(v2058)
  t310 = extract<63:56>(v2056)
  t311 = extract<55:48>(v2056)
  t312 = extract<47:40>(v2056)
  t313 = extract<39:32>(v2056)
  t314 = extract<31:24>(v2056)
  t315 = extract<23:16>(v2056)
  t316 = extract<15:8>(v2056)
  t317 = extract<63:56>(v2051)
  t318 = extract<55:48>(v2051)
  t319 = extract<47:40>(v2051)
  t320 = extract<39:32>(v2051)
  t321 = extract<31:24>(v2051)
  t322 = extract<23:16>(v2051)
  t323 = extract<15:8>(v2051)
  t324 = extract<63:56>(v2053)
  t325 = extract<55:48>(v2053)
  t326 = extract<47:40>(v2053)
  t327 = extract<39:32>(v2053)
  t328 = extract<31:24>(v2053)
  t329 = extract<23:16>(v2053)
  t330 = extract<15:8>(v2053)
  t331 = extract<63:56>(v2055)
  t332 = extract<55:48>(v2055)
  t333 = extract<47:40>(v2055)
  t334 = extract<39:32>(v2055)
  t335 = extract<31:24>(v2055)
  t336 = extract<23:16>(v2055)
  t337 = extract<15:8>(v2055)
  t338 = extract<63:56>(v2057)
  t339 = extract<55:48>(v2057)
  t340 = extract<47:40>(v2057)
  t341 = extract<39:32>(v2057)
  t342 = extract<31:24>(v2057)
  t343 = extract<23:16>(v2057)
  t344 = extract<15:8>(v2057)
  t345 = extract<63:56>(v2403)
  t346 = extract<55:48>(v2403)
  t347 = extract<47:40>(v2403)
  t348 = extract<39:32>(v2403)
  t349 = extract<31:24>(v2403)
  t350 = extract<23:16>(v2403)
  t351 = extract<15:8>(v2403)
  t352 = extract<63:56>(v2059)
  t353 = extract<55:48>(v2059)
  t354 = extract<47:40>(v2059)
  t355 = extract<39:32>(v2059)
  t356 = extract<31:24>(v2059)
  t357 = extract<23:16>(v2059)
  t358 = extract<15:8>(v2059)
  t359 = extract<63:56>(v2049)
  t360 = extract<55:48>(v2049)
  t361 = extract<47:40>(v2049)
  t362 = extract<39:32>(v2049)
  t363 = extract<31:24>(v2049)
  t364 = extract<23:16>(v2049)
  t365 = extract<15:8>(v2049)
  t366 = extract<63:56>(v3373)
  t367 = extract<55:48>(v3373)
  t368 = extract<47:40>(v3373)
  t369 = extract<39:32>(v3373)
  t370 = extract<31:24>(v3373)
  t371 = extract<23:16>(v3373)
  t372 = extract<15:8>(v3373)
  t373 = extract<63:56>(v3386)
  t374 = extract<55:48>(v3386)
  t375 = extract<47:40>(v3386)
  t376 = extract<39:32>(v3386)
  t377 = extract<31:24>(v3386)
  t378 = extract<23:16>(v3386)
  t379 = extract<15:8>(v3386)
  t380 = extract<63:56>(v3412)
  t381 = extract<55:48>(v3412)
  t382 = extract<47:40>(v3412)
  t383 = extract<39:32>(v3412)
  t384 = extract<31:24>(v3412)
  t385 = extract<23:16>(v3412)
  t386 = extract<15:8>(v3412)
  t387 = extract<63:56>(v3425)
  t388 = extract<55:48>(v3425)
  t389 = extract<47:40>(v3425)
  t390 = extract<39:32>(v3425)
  t391 = extract<31:24>(v3425)
  t392 = extract<23:16>(v3425)
  t393 = extract<15:8>(v3425)
  t394 = extract<63:56>(v3451)
  t395 = extract<55:48>(v3451)
  t396 = extract<47:40>(v3451)
  t397 = extract<39:32>(v3451)
  t398 = extract<31:24>(v3451)
  t399 = extract<23:16>(v3451)
  t400 = extract<15:8>(v3451)
  t401 = extract<63:56>(v3464)
  t402 = extract<55:48>(v3464)
  t403 = extract<47:40>(v3464)
  t404 = extract<39:32>(v3464)
  t405 = extract<31:24>(v3464)
  t406 = extract<23:16>(v3464)
  t407 = extract<15:8>(v3464)
  t408 = extract<63:56>(v3477)
  t409 = extract<55:48>(v3477)
  t410 = extract<47:40>(v3477)
  t411 = extract<39:32>(v3477)
  t412 = extract<31:24>(v3477)
  t413 = extract<23:16>(v3477)
  t414 = extract<15:8>(v3477)
  t415 = extract<63:56>(v3490)
  t416 = extract<55:48>(v3490)
  t417 = extract<47:40>(v3490)
  t418 = extract<39:32>(v3490)
  t419 = extract<31:24>(v3490)
  t420 = extract<23:16>(v3490)
  t421 = extract<15:8>(v3490)
  t422 = extract<63:56>(v8614)
  t423 = extract<55:48>(v8614)
  t424 = extract<47:40>(v8614)
  t425 = extract<39:32>(v8614)
  t426 = extract<31:24>(v8614)
  t427 = extract<23:16>(v8614)
  t428 = extract<15:8>(v8614)
  t429 = extract<31:0>(v8633)
  t430 = (v8635 & 0x7ffffff)
  t431 = (v8648 & 0x1af23ea)
  t432 = (v8651 + v8651)
  t433 = extract<31:0>((0x5af23ea + v8633))
  t434 = (v8668 & 0x7ffffff)
  t435 = -(v8659)
  t436 = extract<31:0>((v8633 + v8680))
  t437 = (v8688 + 0x5af23ea)
  t438 = (v8691 & 0x7ffffff)
  t439 = extract<31:0>(v8710)
  t440 = (v8717 & 0x7ffffff)
  t441 = extract<31:0>(v8730)
  t442 = (v8737 & 0x7228063)
  t443 = (v8700 - v8671)
  t444 = (v8671 - v8640)
  t445 = ((v8773 + 0x3914031) + zext<?>(v8767))
  t446 = (v8776 - v8740)
  t447 = (v8804 - extract<31:0>(v8763))
  t448 = (v8813 & 0x7ffffff)
  t449 = extract<31:0>(v8857)
  t450 = (v8864 & 0x3ac)
  t451 = (v8776 & 0x7ffffff)
  t452 = (v8838 - v8875)
  t453 = (v8740 + extract<31:0>(v8763))
  t454 = -(v8900)
  t455 = (v8909 & 0x7ffffff)
  t456 = (extract<31:0>(v8932) & extract<31:0>(v8763))
  t457 = (v8934 | extract<31:0>(v8898))
  t458 = (v8942 | v8867)
  t459 = (v8875 - v8720)
  t460 = extract<31:0>(v8848)
  t461 = (extract<31:0>(v8969) - v8950)
  t462 = (v8977 + 0x1d6)
  t463 = (v9034 & 0x1b75cea)
  t464 = (v9037 + v9037)
  t465 = -(v9045)
  t466 = extract<31:0>((v8633 + v9055))
  t467 = (v9063 + 0x5b75cea)
  t468 = extract<31:0>((0x5b75cea + v8633))
  t469 = (v9075 & 0x7ffffff)
  t470 = (v9066 & 0x7ffffff)
  t471 = (extract<31:0>(v8730) & 0x2382d73)
  t472 = (v9088 - v9080)
  t473 = (v9080 - v8640)
  t474 = ((extract<31:0>(v8710) + 0x11c16b9) + zext<?>(v9125))
  t475 = (v9131 - v9098)
  t476 = (v9142 - extract<31:0>(v9121))
  t477 = (v9151 & 0x7ffffff)
  t478 = (v9131 & 0x7ffffff)
  t479 = (extract<31:0>(v8857) & 0x1ce)
  t480 = (v9176 - v9184)
  t481 = (v9098 + extract<31:0>(v9121))
  t482 = -(v9217)
  t483 = (v9226 & 0x7ffffff)
  t484 = (extract<31:0>(v9249) & extract<31:0>(v9121))
  t485 = (v9251 | extract<31:0>(v9215))
  t486 = (v9259 | v9192)
  t487 = (v9184 - v8720)
  t488 = extract<63:56>(v9306)
  t489 = extract<55:48>(v9306)
  t490 = extract<47:40>(v9306)
  t491 = extract<39:32>(v9306)
  t492 = extract<31:24>(v9306)
  t493 = extract<23:16>(v9306)
  t494 = extract<15:8>(v9306)
  t495 = (extract<31:0>(v9298) - v9267)
  t496 = (v9319 + 0xe7)
  t497 = extract<63:56>(v9487)
  t498 = extract<55:48>(v9487)
  t499 = extract<47:40>(v9487)
  t500 = extract<39:32>(v9487)
  t501 = extract<31:24>(v9487)
  t502 = extract<23:16>(v9487)
  t503 = extract<15:8>(v9487)
  t504 = extract<63:56>(v9429)
  t505 = extract<55:48>(v9429)
  t506 = extract<47:40>(v9429)
  t507 = extract<39:32>(v9429)
  t508 = extract<31:24>(v9429)
  t509 = extract<23:16>(v9429)
  t510 = extract<15:8>(v9429)
  t511 = extract<63:56>(v9606)
  t512 = extract<55:48>(v9606)
  t513 = extract<47:40>(v9606)
  t514 = extract<39:32>(v9606)
  t515 = extract<31:24>(v9606)
  t516 = extract<23:16>(v9606)
  t517 = extract<15:8>(v9606)
  t518 = extract<63:56>(v9627)
  t519 = extract<55:48>(v9627)
  t520 = extract<47:40>(v9627)
  t521 = extract<39:32>(v9627)
  t522 = extract<31:24>(v9627)
  t523 = extract<23:16>(v9627)
  t524 = extract<15:8>(v9627)
  t525 = extract<63:56>(v9767)
  t526 = extract<55:48>(v9767)
  t527 = extract<47:40>(v9767)
  t528 = extract<39:32>(v9767)
  t529 = extract<31:24>(v9767)
  t530 = extract<23:16>(v9767)
  t531 = extract<15:8>(v9767)
  t532 = extract<63:56>(v9927)
  t533 = extract<55:48>(v9927)
  t534 = extract<47:40>(v9927)
  t535 = extract<39:32>(v9927)
  t536 = extract<31:24>(v9927)
  t537 = extract<23:16>(v9927)
  t538 = extract<15:8>(v9927)
  t539 = extract<63:56>(v9964)
  t540 = extract<55:48>(v9964)
  t541 = extract<47:40>(v9964)
  t542 = extract<39:32>(v9964)
  t543 = extract<31:24>(v9964)
  t544 = extract<23:16>(v9964)
  t545 = extract<15:8>(v9964)
  t546 = extract<63:56>(v10017)
  t547 = extract<55:48>(v10017)
  t548 = extract<47:40>(v10017)
  t549 = extract<39:32>(v10017)
  t550 = extract<31:24>(v10017)
  t551 = extract<23:16>(v10017)
  t552 = extract<15:8>(v10017)
  t553 = extract<63:56>(v10236)
  t554 = extract<55:48>(v10236)
  t555 = extract<47:40>(v10236)
  t556 = extract<39:32>(v10236)
  t557 = extract<31:24>(v10236)
  t558 = extract<23:16>(v10236)
  t559 = extract<15:8>(v10236)
  t560 = extract<63:56>(v10648)
  t561 = extract<55:48>(v10648)
  t562 = extract<47:40>(v10648)
  t563 = extract<39:32>(v10648)
  t564 = extract<31:24>(v10648)
  t565 = extract<23:16>(v10648)
  t566 = extract<15:8>(v10648)
  t567 = extract<63:56>(v10661)
  t568 = extract<55:48>(v10661)
  t569 = extract<47:40>(v10661)
  t570 = extract<39:32>(v10661)
  t571 = extract<31:24>(v10661)
  t572 = extract<23:16>(v10661)
  t573 = extract<15:8>(v10661)
  t574 = extract<63:56>(v10687)
  t575 = extract<55:48>(v10687)
  t576 = extract<47:40>(v10687)
  t577 = extract<39:32>(v10687)
  t578 = extract<31:24>(v10687)
  t579 = extract<23:16>(v10687)
  t580 = extract<15:8>(v10687)
  t581 = extract<63:56>(v10700)
  t582 = extract<55:48>(v10700)
  t583 = extract<47:40>(v10700)
  t584 = extract<39:32>(v10700)
  t585 = extract<31:24>(v10700)
  t586 = extract<23:16>(v10700)
  t587 = extract<15:8>(v10700)
  t588 = extract<63:56>(v10715)
  t589 = extract<55:48>(v10715)
  t590 = extract<47:40>(v10715)
  t591 = extract<39:32>(v10715)
  t592 = extract<31:24>(v10715)
  t593 = extract<23:16>(v10715)
  t594 = extract<15:8>(v10715)
  t595 = extract<63:56>(v10728)
  t596 = extract<55:48>(v10728)
  t597 = extract<47:40>(v10728)
  t598 = extract<39:32>(v10728)
  t599 = extract<31:24>(v10728)
  t600 = extract<23:16>(v10728)
  t601 = extract<15:8>(v10728)
  t602 = extract<63:56>(v10741)
  t603 = extract<55:48>(v10741)
  t604 = extract<47:40>(v10741)
  t605 = extract<39:32>(v10741)
  t606 = extract<31:24>(v10741)
  t607 = extract<23:16>(v10741)
  t608 = extract<15:8>(v10741)
  t609 = (v12292 - v12299)
  t610 = (v12800 - v12807)
  t611 = extract<31:0>(v11962)
  t612 = (v12971 & 0x1790b8a)
  t613 = (v12974 + v12974)
  t614 = extract<31:0>((v12991 + v11962))
  t615 = (v12993 & 0x1fffffff)
  t616 = -(v12982)
  t617 = (v13006 + extract<31:0>(v11962))
  t618 = (v13015 + 0x11790b8a)
  t619 = (v13024 & 0x1fffffff)
  t620 = (extract<31:0>(v13052) & 0xdc876db)
  t621 = (v12998 - 0x11790b8a)
  t622 = (v13033 - v12998)
  t623 = (extract<31:0>(v13043) + extract<31:0>(v13082))
  t624 = extract<31:0>((v13102 + v13110))
  t625 = (v13112 & 0x1fffffff)
  t626 = (v13112 - v13059)
  t627 = (v13125 - extract<31:0>(v13099))
  t628 = (0x1fffffff & v13134)
  t629 = (v13117 - 0x6e43b6d)
  t630 = (v13101 & 0x1fffffff)
  t631 = (v13059 + extract<31:0>(v13099))
  t632 = -(v13221)
  t633 = (v13230 & 0x1fffffff)
  t634 = (v13143 - v13117)
  t635 = (((((((v13076 == 1) ? 0x1 : 0x0) & ((v13203 == 1) ? 0x1 : 0x0)) | ((v13190 == 1) ? 0x1 : 0x0)) + extract<7:0>(v13167)) - (((((~(v13257) & ~(v13261)) == 1) ? 0x1 : 0x0) | ((((~(v13093) & ~(v13097)) == 1) ? 0x1 : 0x0) & ((v13244 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v13174) & 0x1e))) + 0xf)
  t636 = zext<?>(v13363)
  t637 = extract<63:56>(v13463)
  t638 = extract<55:48>(v13463)
  t639 = extract<47:40>(v13463)
  t640 = extract<39:32>(v13463)
  t641 = extract<31:24>(v13463)
  t642 = extract<23:16>(v13463)
  t643 = extract<15:8>(v13463)
  t644 = extract<63:56>(v13489)
  t645 = extract<55:48>(v13489)
  t646 = extract<47:40>(v13489)
  t647 = extract<39:32>(v13489)
  t648 = extract<31:24>(v13489)
  t649 = extract<23:16>(v13489)
  t650 = extract<15:8>(v13489)
  t651 = extract<63:56>(v13894)
  t652 = extract<55:48>(v13894)
  t653 = extract<47:40>(v13894)
  t654 = extract<39:32>(v13894)
  t655 = extract<31:24>(v13894)
  t656 = extract<23:16>(v13894)
  t657 = extract<15:8>(v13894)
  t658 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v13903, v13904, v13905, v13906, v13907, v13908, v13909, v13910)
  t659 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t660 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t661 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v9901, v9902, v9903, v9904, v9905, v9906, v9907, v9908)
  t662 = concat(v9776, v9777, v9778, v9779, v9780, v9781, v9782, v9783, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t663 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v13580, v13581, v13582, v13583, v13584, v13585, v13586, v13587)
  t664 = concat(v13569, v13570, v13571, v13572, v13573, v13574, v13575, v13576, v13558, v13559, v13560, v13561, v13562, v13563, v13564, v13565)
  t665 = extract<63:56>(v14229)
  t666 = extract<55:48>(v14229)
  t667 = extract<47:40>(v14229)
  t668 = extract<39:32>(v14229)
  t669 = extract<31:24>(v14229)
  t670 = extract<23:16>(v14229)
  t671 = extract<15:8>(v14229)
  t672 = extract<63:56>(v17507)
  t673 = extract<55:48>(v17507)
  t674 = extract<47:40>(v17507)
  t675 = extract<39:32>(v17507)
  t676 = extract<31:24>(v17507)
  t677 = extract<23:16>(v17507)
  t678 = extract<15:8>(v17507)
  t679 = extract<63:56>(v17533)
  t680 = extract<55:48>(v17533)
  t681 = extract<47:40>(v17533)
  t682 = extract<39:32>(v17533)
  t683 = extract<31:24>(v17533)
  t684 = extract<23:16>(v17533)
  t685 = extract<15:8>(v17533)
  t686 = extract<63:56>(v17546)
  t687 = extract<55:48>(v17546)
  t688 = extract<47:40>(v17546)
  t689 = extract<39:32>(v17546)
  t690 = extract<31:24>(v17546)
  t691 = extract<23:16>(v17546)
  t692 = extract<15:8>(v17546)
  t693 = extract<63:56>(v17559)
  t694 = extract<55:48>(v17559)
  t695 = extract<47:40>(v17559)
  t696 = extract<39:32>(v17559)
  t697 = extract<31:24>(v17559)
  t698 = extract<23:16>(v17559)
  t699 = extract<15:8>(v17559)
  t700 = extract<63:56>(v18190)
  t701 = extract<55:48>(v18190)
  t702 = extract<47:40>(v18190)
  t703 = extract<39:32>(v18190)
  t704 = extract<31:24>(v18190)
  t705 = extract<23:16>(v18190)
  t706 = extract<15:8>(v18190)
  t707 = extract<63:56>(v18019)
  t708 = extract<55:48>(v18019)
  t709 = extract<47:40>(v18019)
  t710 = extract<39:32>(v18019)
  t711 = extract<31:24>(v18019)
  t712 = extract<23:16>(v18019)
  t713 = extract<15:8>(v18019)
  t714 = extract<63:56>(v18108)
  t715 = extract<55:48>(v18108)
  t716 = extract<47:40>(v18108)
  t717 = extract<39:32>(v18108)
  t718 = extract<31:24>(v18108)
  t719 = extract<23:16>(v18108)
  t720 = extract<15:8>(v18108)
  t721 = extract<63:56>(v18426)
  t722 = extract<55:48>(v18426)
  t723 = extract<47:40>(v18426)
  t724 = extract<39:32>(v18426)
  t725 = extract<31:24>(v18426)
  t726 = extract<23:16>(v18426)
  t727 = extract<15:8>(v18426)
  t728 = extract<63:56>(v18672)
  t729 = extract<55:48>(v18672)
  t730 = extract<47:40>(v18672)
  t731 = extract<39:32>(v18672)
  t732 = extract<31:24>(v18672)
  t733 = extract<23:16>(v18672)
  t734 = extract<15:8>(v18672)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14264f206: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a6219d: mov rbp, rsp
    rbp = v2770;

    // 0x141a621a7: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141a621af: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141a621be: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141a621dd: mov rdi, rcx
    rdi = v2811;

    // 0x141a621e0: mov r9, rcx
    r9 = v2811;

    // 0x141a621e3: xor rdi, rsi
    rdi = v2813;

    // 0x141a621ea: mov rcx, rdi
    rcx = v2826;

    // 0x141a621f1: mov rdx, rdi
    rdx = v2826;

    // 0x141a6220f: mov r8, r9
    r8 = v2817;

    // 0x141a62212: mov rbx, r9
    rbx = v2817;

    // 0x141a62215: xor r8, rdi
    r8 = v2871;

    // 0x141a6221c: mov rcx, r8
    rcx = v2884;

    // 0x141a62223: mov r9, r8
    r9 = v2884;

    // 0x141a62259: mov rsi, rbx
    rsi = v2875;

    // 0x141a62260: xor rsi, rdx
    rsi = v2963;

    // 0x141a62267: mov rcx, rsi
    rcx = v2985;

    // 0x141a6226e: mov r8, rsi
    r8 = v2985;

    // 0x141a6227b: mov rsi, r10
    rsi = v2913;

    // 0x141a62288: mov r10, r9
    r10 = v2943;

    // 0x141a622ac: mov r14, rsi
    r14 = v3066;

    // 0x141a622b5: or rcx, rdi
    rcx = v2956;

    // 0x141a622c6: mov r8, rbx
    r8 = v2875;

    // 0x141a622c9: xor r8, rdi
    r8 = v3103;

    // 0x141a622d0: mov rcx, r8
    rcx = v3114;

    // 0x141a622d7: mov r9, r8
    r9 = v3114;

    // 0x141a62305: mov rcx, r13
    rcx = v3175;

    // 0x141a6230c: imul rcx, r14
    rcx = v3074;

    // 0x141a62341: mov r8, rdi
    r8 = v3257;

    // 0x141a6236d: mov rax, rdi
    rax = v3290;

    // 0x141a62373: imul rax, r8
    rax = v3340;

    // 0x141a6237a: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x141a62385: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141a62391: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141a623a9: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141a623b5: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141a623c4: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141a623d3: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141a623e2: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141a623f1: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141a62400: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141a62468: mov rsi, r15
    rsi = v2792;

    // 0x141a6246f: mov rax, rsi
    rax = v3627;

    // 0x141a624a6: mov r9, rdi
    r9 = v3727;

    // 0x141a624b3: mov rax, r15
    rax = v2792;

    // 0x141a624f9: mov r8, r11
    r8 = v3503;

    // 0x141a624fc: xor r8, rdi
    r8 = v3871;

    // 0x141a62503: mov rcx, r8
    rcx = v3882;

    // 0x141a6250a: mov rsi, r8
    rsi = v3882;

    // 0x141a62521: or r10, rdx
    r10 = v3913;

    // 0x141a62535: mov r8, r11
    r8 = v3503;

    // 0x141a62538: xor r8, rdi
    r8 = v3938;

    // 0x141a6253f: mov rcx, r8
    rcx = v3949;

    // 0x141a62546: mov rdx, r8
    rdx = v3949;

    // 0x141a62564: mov r9, r11
    r9 = v3503;

    // 0x141a62567: xor r9, r8
    r9 = v3996;

    // 0x141a6256e: mov rcx, r9
    rcx = v4007;

    // 0x141a62575: mov rdi, r9
    rdi = v4007;

    // 0x141a6258c: mov rbx, rcx
    rbx = v4038;

    // 0x141a625aa: mov r8, r11
    r8 = v3503;

    // 0x141a625ad: xor r8, rsi
    r8 = v4076;

    // 0x141a625b4: mov rcx, r8
    rcx = v4087;

    // 0x141a625bb: mov r9, r8
    r9 = v4087;

    // 0x141a625f7: mov rdx, rcx
    rdx = v4118;

    // 0x141a62654: or rdx, r13
    rdx = v3175;

    // 0x141a6265e: imul rcx, rdx
    rcx = v4330;

    // 0x141a62662: mov r13, rdx
    r13 = v4321;

    // 0x141a62677: mov r14, qword ptr [rbp - 0x20]
    r14 = v3257;

    // 0x141a6267b: imul rdx, r14
    rdx = v4367;

    // 0x141a6267f: mov r8, qword ptr [rbp - 0x48]
    r8 = v2807;

    // 0x141a6269b: imul r13, qword ptr [rbp - 8]
    r13 = v3066;

    // 0x141a626a0: mov r11, qword ptr [rbp - 0x10]
    r11 = v3290;

    // 0x141a626a7: imul r11, r14
    r11 = v4427;

    // 0x141a62728: mov rax, qword ptr [rbp - 0x28]
    rax = v3627;

    // 0x141a62738: mov r15, r10
    r15 = v4664;

    // 0x141a62781: or r9, rcx
    r9 = v4790;

    // 0x141a6278b: imul rsi, qword ptr [rbp - 0x58]
    rsi = v4806;

    // 0x141a627a1: imul r12, qword ptr [rbp - 0x20]
    r12 = v4839;

    // 0x141a62816: mov r8, rdx
    r8 = v4933;

    // 0x141a62861: mov rax, qword ptr [rbp - 0x50]
    rax = v2792;

    // 0x141a628a2: mov rax, qword ptr [rbp - 0x28]
    rax = v3627;

    // 0x141a628cd: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3760;

    // 0x141a628fe: or rdi, rax
    rdi = v5380;

    // 0x141a62901: mov rax, r14
    rax = v4447;

    // 0x141a62915: mov rcx, rax
    rcx = v5405;

    // 0x141a6291c: mov r11, rax
    r11 = v5405;

    // 0x141a62929: mov rsi, r14
    rsi = v4447;

    // 0x141a6293d: mov rcx, rsi
    rcx = v5452;

    // 0x141a62944: mov rax, rsi
    rax = v5452;

    // 0x141a6295c: mov rdx, r14
    rdx = v4447;

    // 0x141a62970: mov rcx, rdx
    rcx = v5514;

    // 0x141a62977: mov rbx, rdx
    rbx = v5514;

    // 0x141a629a8: mov rdx, r14
    rdx = v4447;

    // 0x141a629bc: mov rcx, rdx
    rcx = v5597;

    // 0x141a629c3: mov rbx, rdx
    rbx = v5597;

    // 0x141a62a44: mov r12, qword ptr [rbp - 0x58]
    r12 = v4321;

    // 0x141a62a52: imul rax, r12
    rax = v5836;

    // 0x141a62a64: mov r11, qword ptr [rbp - 0x20]
    r11 = v3257;

    // 0x141a62a68: imul rcx, r11
    rcx = v5860;

    // 0x141a62a6c: mov r14, qword ptr [rbp - 0x48]
    r14 = v2807;

    // 0x141a62a80: mov rcx, qword ptr [rbp - 8]
    rcx = v3066;

    // 0x141a62a84: imul rcx, r12
    rcx = v5900;

    // 0x141a62a88: mov rax, qword ptr [rbp - 0x10]
    rax = v3290;

    // 0x141a62a97: imul rax, r11
    rax = v5908;

    // 0x141a62ad6: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2792;

    // 0x141a62af7: mov r13, qword ptr [rbp - 0x28]
    r13 = v3627;

    // 0x141a62b12: mov r9, r13
    r9 = v6093;

    // 0x141a62b34: mov r8, qword ptr [rbp - 0x18]
    r8 = v3760;

    // 0x141a62b68: or rcx, rdx
    rcx = v6275;

    // 0x141a62b72: imul rsi, r12
    rsi = v6291;

    // 0x141a62b80: mov r10, rsi
    r10 = v6299;

    // 0x141a62b83: imul rdx, r11
    rdx = v6313;

    // 0x141a62b87: mov r13, r14
    r13 = v5874;

    // 0x141a62be4: mov r15, r9
    r15 = v6469;

    // 0x141a62bf8: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2913;

    // 0x141a62bfc: mov rax, rbx
    rax = v6498;

    // 0x141a62c19: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2875;

    // 0x141a62c1d: mov r8, rdx
    r8 = v6522;

    // 0x141a62c20: xor r8, rax
    r8 = v6520;

    // 0x141a62c27: mov rcx, r8
    rcx = v6533;

    // 0x141a62c2e: mov r12, r8
    r12 = v6533;

    // 0x141a62c45: mov r10, rdx
    r10 = v6522;

    // 0x141a62c48: xor r10, r9
    r10 = v6569;

    // 0x141a62c4f: mov rcx, r10
    rcx = v6580;

    // 0x141a62c56: mov r8, r10
    r8 = v6580;

    // 0x141a62c78: mov r9, rdx
    r9 = v6522;

    // 0x141a62c7b: xor r9, rax
    r9 = v6631;

    // 0x141a62c82: mov rcx, r9
    rcx = v6642;

    // 0x141a62c89: mov r10, r9
    r10 = v6642;

    // 0x141a62cb7: mov r14, qword ptr [rbp - 0x50]
    r14 = v2792;

    // 0x141a62cbb: mov r8, r14
    r8 = v6707;

    // 0x141a62cc7: or r9, rcx
    r9 = v6673;

    // 0x141a62cd7: mov r10, rdx
    r10 = v6522;

    // 0x141a62cda: xor r10, r9
    r10 = v6737;

    // 0x141a62ce1: mov rcx, r10
    rcx = v6748;

    // 0x141a62ce8: mov r11, r10
    r11 = v6748;

    // 0x141a62cf2: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5935;

    // 0x141a62cf6: mov rdx, qword ptr [rbp - 8]
    rdx = v5916;

    // 0x141a62d2f: imul rdi, rcx
    rdi = v6512;

    // 0x141a62d33: mov r11, rcx
    r11 = v6820;

    // 0x141a62d46: mov rdx, rbx
    rdx = v6498;

    // 0x141a62d49: mov rsi, rbx
    rsi = v6498;

    // 0x141a62d6c: imul r9, r11
    r9 = v6882;

    // 0x141a62d70: mov rbx, r11
    rbx = v6849;

    // 0x141a62d87: mov rsi, rdx
    rsi = v6868;

    // 0x141a62db7: imul r8, rbx
    r8 = v6981;

    // 0x141a62dc1: imul rcx, qword ptr [rbp - 0x68]
    rcx = v6954;

    // 0x141a62ddc: mov r14, qword ptr [rbp - 0x20]
    r14 = v3257;

    // 0x141a62de4: add r11, r8
    r11 = v7039;

    // 0x141a62e2c: imul r8, r14
    r8 = v7100;

    // 0x141a62e44: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2794;

    // 0x141a62e4b: mov r8, rdx
    r8 = v7151;

    // 0x141a62e4e: xor r8, rsi
    r8 = v7149;

    // 0x141a62e55: mov rcx, r8
    rcx = v7162;

    // 0x141a62e5c: mov r9, r8
    r9 = v7162;

    // 0x141a62e73: mov r10, rdx
    r10 = v7151;

    // 0x141a62e76: xor r10, r8
    r10 = v7198;

    // 0x141a62e7d: mov rcx, r10
    rcx = v7209;

    // 0x141a62e84: mov rbx, r10
    rbx = v7209;

    // 0x141a62ea3: mov r8, rdx
    r8 = v7151;

    // 0x141a62ea6: mov r15, rdx
    r15 = v7151;

    // 0x141a62ea9: xor r8, rsi
    r8 = v7253;

    // 0x141a62eb0: mov rcx, r8
    rcx = v7266;

    // 0x141a62eb7: mov r10, r8
    r10 = v7266;

    // 0x141a62ec8: mov r8, r14
    r8 = v7047;

    // 0x141a62ecb: imul rax, r14
    rax = v6851;

    // 0x141a62ecf: imul rdi, r14
    rdi = v6925;

    // 0x141a62f12: mov r10, r15
    r10 = v7257;

    // 0x141a62f15: xor r10, rsi
    r10 = v7384;

    // 0x141a62f1c: mov rcx, r10
    rcx = v7395;

    // 0x141a62f23: mov rax, r10
    rax = v7395;

    // 0x141a62f45: mov r10, r15
    r10 = v7257;

    // 0x141a62f48: xor r10, rdi
    r10 = v7444;

    // 0x141a62f4f: mov rcx, r10
    rcx = v7455;

    // 0x141a62f56: mov r15, r10
    r15 = v7455;

    // 0x141a62fa5: mov r10, qword ptr [rbp - 0x40]
    r10 = v2875;

    // 0x141a62fa9: xor r10, rax
    r10 = v7565;

    // 0x141a62fb0: mov rcx, r10
    rcx = v7576;

    // 0x141a62fb7: mov rbx, r10
    rbx = v7576;

    // 0x141a62fcf: mov r14, rbx
    r14 = v7616;

    // 0x141a62fd9: or rsi, qword ptr [rbp - 0xc8]
    rsi = v7563;

    // 0x141a62fe8: imul r11, rsi
    r11 = v7325;

    // 0x141a62ffd: mov rsi, rdx
    rsi = v7424;

    // 0x141a63000: mov r15, rdx
    r15 = v7424;

    // 0x141a63003: xor r15, r10
    r15 = v7675;

    // 0x141a6300a: mov rcx, r15
    rcx = v7688;

    // 0x141a63011: mov rbx, r15
    rbx = v7688;

    // 0x141a63039: mov r15, rdx
    r15 = v7424;

    // 0x141a6303c: xor r15, r10
    r15 = v7738;

    // 0x141a63043: mov rcx, r15
    rcx = v7749;

    // 0x141a6304a: mov r14, r15
    r14 = v7749;

    // 0x141a63068: mov rax, rdx
    rax = v7424;

    // 0x141a6306b: xor rax, r10
    rax = v7796;

    // 0x141a63072: mov rcx, rax
    rcx = v7807;

    // 0x141a63079: mov r15, rax
    r15 = v7807;

    // 0x141a630a7: imul rdi, qword ptr [rbp - 0x68]
    rdi = v7719;

    // 0x141a630ac: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2807;

    // 0x141a630c7: imul rbx, rdx
    rbx = v7906;

    // 0x141a630db: mov rax, rsi
    rax = v7677;

    // 0x141a630e5: xor rax, r10
    rax = v7927;

    // 0x141a630ec: mov rcx, rax
    rcx = v7949;

    // 0x141a630f3: mov r15, rax
    r15 = v7949;

    // 0x141a6311e: mov r15, rdx
    r15 = v8022;

    // 0x141a6312b: mov r10, rsi
    r10 = v7677;

    // 0x141a6312e: xor r10, rdx
    r10 = v8026;

    // 0x141a63135: mov rcx, r10
    rcx = v8037;

    // 0x141a6313c: mov rsi, r10
    rsi = v8037;

    // 0x141a6315d: mov rax, rsi
    rax = v8086;

    // 0x141a63170: mov r10, qword ptr [rbp - 0x40]
    r10 = v2875;

    // 0x141a63174: xor r10, rdx
    r10 = v8122;

    // 0x141a6317b: mov rcx, r10
    rcx = v8133;

    // 0x141a63182: mov rsi, r10
    rsi = v8133;

    // 0x141a63199: mov r14, qword ptr [rbp - 0x18]
    r14 = v6849;

    // 0x141a631ae: mov rax, rsi
    rax = v8192;

    // 0x141a631c2: sub rax, rcx
    rax = v8235;

    // 0x141a631e2: add r9, rcx
    r9 = v8285;

    // 0x141a631f2: imul rdx, r14
    rdx = v8253;

    // 0x141a63201: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3464;

    // 0x141a63208: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3373;

    // 0x141a6320f: sub rsi, rdx
    rsi = t1;

    // 0x141a63214: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7524;

    // 0x141a63222: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7371;

    // 0x141a6322c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4156;

    // 0x141a6324b: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5812;

    // 0x141a6325e: mov rax, rcx
    rax = v8445;

    // 0x141a63261: or rax, qword ptr [rbp - 0x68]
    rax = v3175;

    // 0x141a63269: imul rax, rsi
    rax = v8349;

    // 0x141a6329a: mov rcx, rdi
    rcx = v8517;

    // 0x141a6329d: sub rcx, rdx
    rcx = t2;

    // 0x141a632a0: sub rcx, rax
    rcx = t3;

    // 0x141a632a3: sub rsi, rax
    rsi = t4;

    // 0x141a632a6: add rax, rdx
    rax = t5;

    // 0x141a632a9: imul rcx, qword ptr [rbp - 0x28]
    rcx = v8546;

    // 0x141a632ae: add rax, rcx
    rax = t6;

    // 0x141a632b1: sub rsi, rcx
    rsi = t7;

    // 0x141a632b4: mov rcx, rsi
    rcx = v8582;

    // 0x141a632b7: or r15, r14
    r15 = v8174;

    // 0x141a632be: imul rcx, r15
    rcx = v8590;

    // 0x141a632c2: add rcx, rax
    rcx = t8;

    // 0x141a632cc: mov r10, qword ptr [rbp - 0x128]
    r10 = v3425;

    // 0x141a632d3: mov r14d, r10d
    r14 = t9;

    // 0x141a632db: and r14d, ecx
    r14 = t10;

    // 0x141a632de: mov eax, r10d
    rax = t11;

    // 0x141a632e1: and eax, 0x1af23ea
    rax = t12;

    // 0x141a632e6: add eax, eax
    rax = t13;

    // 0x141a632e8: lea esi, [r10 + 0x5af23ea]
    rsi = t14;

    // 0x141a632ef: and esi, ecx
    rsi = t15;

    // 0x141a632f1: neg eax
    rax = t16;

    // 0x141a632f3: lea ebx, [r10 + rax]
    rbx = t17;

    // 0x141a632f7: add ebx, 0x5af23ea
    rbx = t18;

    // 0x141a632fd: and ebx, ecx
    rbx = t19;

    // 0x141a632ff: mov r9, r10
    r9 = v8633;

    // 0x141a63302: shr r9, 0x1b
    r9 = t20;

    // 0x141a63306: mov r15d, r9d
    r15 = t21;

    // 0x141a63309: and r15d, ecx
    r15 = t22;

    // 0x141a6330c: mov r8, r10
    r8 = v8633;

    // 0x141a6330f: shr r8, 0x1a
    r8 = t23;

    // 0x141a63313: mov eax, r8d
    rax = t24;

    // 0x141a63316: and eax, 0x7228063
    rax = t25;

    // 0x141a6331f: seta dil
    rdi = t26;

    // 0x141a63326: mov r13d, r9d
    r13 = t27;

    // 0x141a63329: adc r13d, 0x3914031
    r13 = t28;

    // 0x141a6333a: mov rdx, qword ptr [rbp - 0x100]
    rdx = v7130;

    // 0x141a63341: mov r11, qword ptr [rbp - 0xf0]
    r11 = v7053;

    // 0x141a6334c: mov esi, r13d
    rsi = t28;

    // 0x141a6334f: sub esi, eax
    rsi = t29;

    // 0x141a63351: sub esi, edi
    rsi = t30;

    // 0x141a63353: mov r12d, esi
    r12 = t30;

    // 0x141a63356: shl rsi, 0x1b
    rsi = t31;

    // 0x141a6335a: or rbx, rsi
    rbx = t32;

    // 0x141a6335d: and r12d, ecx
    r12 = t33;

    // 0x141a63360: mov r11, r10
    r11 = v8633;

    // 0x141a63363: shr r11, 0x36
    r11 = t34;

    // 0x141a63367: mov rsi, r10
    rsi = v8633;

    // 0x141a6336a: shr rsi, 0x35
    rsi = t35;

    // 0x141a6336e: mov edx, esi
    rdx = t36;

    // 0x141a63370: and edx, 0x3ac
    rdx = t37;

    // 0x141a63376: and r13d, ecx
    r13 = t38;

    // 0x141a6337e: seta cl
    rcx = t39;

    // 0x141a63381: add eax, edi
    rax = t40;

    // 0x141a63383: neg eax
    rax = t41;

    // 0x141a6338d: sete r12b
    r12 = t42;

    // 0x141a63391: and r12d, edi
    r12 = t43;

    // 0x141a63394: or r12d, ecx
    r12 = t44;

    // 0x141a63397: or r12d, edx
    r12 = t45;

    // 0x141a6339d: mov eax, r11d
    rax = t46;

    // 0x141a633a0: adc ax, 0
    rax = t47;

    // 0x141a633a4: sub eax, r12d
    rax = t48;

    // 0x141a633a7: add eax, 0x1d6
    rax = t49;

    // 0x141a633ac: shl rax, 0x36
    rax = t50;

    // 0x141a633ba: and rbx, rcx
    rbx = t51;

    // 0x141a633bd: or rbx, rax
    rbx = t52;

    // 0x141a633c0: mov r12, qword ptr [rbp - 0x130]
    r12 = v3386;

    // 0x141a633c7: sub r12, rbx
    r12 = t53;

    // 0x141a633ca: mov r13, qword ptr [rbp - 8]
    r13 = v8465;

    // 0x141a633ce: imul r13, r12
    r13 = v9020;

    // 0x141a633d2: mov eax, r10d
    rax = t54;

    // 0x141a633d5: and eax, 0x1b75cea
    rax = t55;

    // 0x141a633da: add eax, eax
    rax = t56;

    // 0x141a633dc: neg eax
    rax = t57;

    // 0x141a633de: lea edi, [r10 + rax]
    rdi = t58;

    // 0x141a633e2: add edi, 0x5b75cea
    rdi = t59;

    // 0x141a633e8: lea ecx, [r10 + 0x5b75cea]
    rcx = t60;

    // 0x141a633f4: and ecx, eax
    rcx = t61;

    // 0x141a633f6: and edi, eax
    rdi = t62;

    // 0x141a633fe: and r8d, 0x2382d73
    r8 = t63;

    // 0x141a63409: seta al
    rax = t64;

    // 0x141a6340f: adc r9d, 0x11c16b9
    r9 = t65;

    // 0x141a63416: mov ecx, r9d
    rcx = t65;

    // 0x141a63419: sub ecx, r8d
    rcx = t66;

    // 0x141a6341c: sub ecx, eax
    rcx = t67;

    // 0x141a6341e: mov edx, ecx
    rdx = t67;

    // 0x141a63420: shl rcx, 0x1b
    rcx = t68;

    // 0x141a63424: or rdi, rcx
    rdi = t69;

    // 0x141a63427: and edx, r10d
    rdx = t70;

    // 0x141a6342a: and r9d, r10d
    r9 = t71;

    // 0x141a6342d: and esi, 0x1ce
    rsi = t72;

    // 0x141a63438: seta cl
    rcx = t73;

    // 0x141a6343b: add r8d, eax
    r8 = t74;

    // 0x141a6343e: neg r8d
    r8 = t75;

    // 0x141a6344a: sete dl
    rdx = t76;

    // 0x141a6344d: and edx, eax
    rdx = t77;

    // 0x141a6344f: or edx, ecx
    rdx = t78;

    // 0x141a63451: or edx, esi
    rdx = t79;

    // 0x141a63456: mov r10, qword ptr [rbp - 0x118]
    r10 = v2673;

    // 0x141a6345d: mov rax, qword ptr [rbp - 0x20]
    rax = v8326;

    // 0x141a63464: adc r11w, 0
    r11 = t80;

    // 0x141a63469: mov rax, qword ptr [rbp - 0xa8]
    rax = v8614;

    // 0x141a63474: sub r11d, edx
    r11 = t81;

    // 0x141a63481: and rdi, rax
    rdi = t82;

    // 0x141a63484: add r11d, 0xe7
    r11 = t83;

    // 0x141a6348b: shl r11, 0x36
    r11 = t84;

    // 0x141a6348f: or rdi, r11
    rdi = t85;

    // 0x141a6349c: mov rax, qword ptr [rbp - 0x48]
    rax = v2807;

    // 0x141a634b8: or rax, qword ptr [rbp - 0x158]
    rax = v3227;

    // 0x141a634bf: mov r11, qword ptr [rbp - 0x80]
    r11 = v8592;

    // 0x141a634c3: or rax, r11
    rax = v9398;

    // 0x141a634c6: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3412;

    // 0x141a634cd: sub rdx, rdi
    rdx = t86;

    // 0x141a634d0: imul rdx, rax
    rdx = v9409;

    // 0x141a634d4: add rdx, rdi
    rdx = t87;

    // 0x141a634d7: mov r8, rdx
    r8 = v9421;

    // 0x141a634da: sub rdi, rbx
    rdi = t88;

    // 0x141a634dd: lea rdx, [rbx + r13]
    rdx = t89;

    // 0x141a634e1: sub rdi, r13
    rdi = t90;

    // 0x141a634e4: mov r9, r12
    r9 = v9020;

    // 0x141a634ea: mov r13, qword ptr [rbp - 0x28]
    r13 = v7878;

    // 0x141a634ee: imul rdi, r13
    rdi = v9441;

    // 0x141a634f2: add rdx, rdi
    rdx = t91;

    // 0x141a634f5: sub r9, rdi
    r9 = t92;

    // 0x141a634f8: imul r9, r11
    r9 = v9473;

    // 0x141a634fc: mov rbx, r11
    rbx = v9398;

    // 0x141a634ff: add r9, rdx
    r9 = t93;

    // 0x141a63502: mov r12, r10
    r12 = v9283;

    // 0x141a63509: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3399;

    // 0x141a63510: mov r15, qword ptr [rbp - 0x50]
    r15 = v2792;

    // 0x141a6351e: mov rdi, rdx
    rdi = v9520;

    // 0x141a6352e: imul rdx, rax
    rdx = v9532;

    // 0x141a63541: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3451;

    // 0x141a63548: sub rdx, r15
    rdx = t94;

    // 0x141a6354b: sub rdx, rcx
    rdx = t95;

    // 0x141a63558: add r11, rdx
    r11 = t96;

    // 0x141a6355b: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3477;

    // 0x141a63562: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3490;

    // 0x141a63569: sub rdi, r8
    rdi = t97;

    // 0x141a63573: mov rdx, qword ptr [rbp - 8]
    rdx = v8465;

    // 0x141a63577: imul rdx, rdi
    rdx = v9606;

    // 0x141a6357f: sub rsi, r8
    rsi = t98;

    // 0x141a63582: sub rsi, rdx
    rsi = t99;

    // 0x141a6358f: add rdx, rsi
    rdx = t100;

    // 0x141a63592: imul rdx, r13
    rdx = v9660;

    // 0x141a63596: mov r9, r13
    r9 = v9459;

    // 0x141a635a3: mov r14, qword ptr [rbp - 0x78]
    r14 = v7643;

    // 0x141a635a7: imul rdi, r14
    rdi = v9674;

    // 0x141a635b8: mov r10, qword ptr [rbp - 0x68]
    r10 = v3175;

    // 0x141a635bc: imul rsi, r10
    rsi = v9684;

    // 0x141a635d0: imul r8, r13
    r8 = v9708;

    // 0x141a635da: mov r10, qword ptr [rbp - 0x98]
    r10 = v8445;

    // 0x141a635e1: or r10, r9
    r10 = v9727;

    // 0x141a635e4: imul r10, r11
    r10 = v9594;

    // 0x141a635e8: mov r11, r10
    r11 = v9743;

    // 0x141a635fb: add r10, r11
    r10 = t101;

    // 0x141a63606: mov r10, qword ptr [rbp - 0xb8]
    r10 = v2794;

    // 0x141a6360d: mov r13, qword ptr [rbp - 0x60]
    r13 = v6469;

    // 0x141a63614: mov rcx, r10
    rcx = v9790;

    // 0x141a6361c: add r13, rcx
    r13 = v9788;

    // 0x141a6361f: mov r15, qword ptr [rbp - 0x120]
    r15 = v5014;

    // 0x141a63629: imul r15, qword ptr [rbp - 0x38]
    r15 = v9814;

    // 0x141a6362e: mov r11, qword ptr [rbp - 0x138]
    r11 = v3503;

    // 0x141a63646: add r15, rcx
    r15 = v9822;

    // 0x141a6364c: add r13, r11
    r13 = v9848;

    // 0x141a6364f: sub r10, r11
    r10 = v9864;

    // 0x141a63652: imul r10, r9
    r10 = v9880;

    // 0x141a63661: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3464;

    // 0x141a63668: mov r9, qword ptr [rbp - 0x58]
    r9 = v7358;

    // 0x141a6366c: sub rcx, r9
    rcx = v9911;

    // 0x141a6366f: imul rcx, rax
    rcx = v9915;

    // 0x141a63673: add rcx, r9
    rcx = v9923;

    // 0x141a6367e: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3477;

    // 0x141a63685: mov rcx, r10
    rcx = v9946;

    // 0x141a63688: mov r9, qword ptr [rbp - 0x110]
    r9 = v7677;

    // 0x141a6368f: sub rcx, r9
    rcx = v9948;

    // 0x141a63692: imul rcx, rax
    rcx = v9952;

    // 0x141a63696: add rcx, r9
    rcx = v9960;

    // 0x141a636a1: mov r9, qword ptr [rbp - 8]
    r9 = v9627;

    // 0x141a636a5: lea rax, [r9 + r10]
    rax = t102;

    // 0x141a636a9: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v9606;

    // 0x141a636b0: sub rcx, r9
    rcx = t103;

    // 0x141a636b3: add rax, rdx
    rax = t104;

    // 0x141a636b6: sub rcx, rdx
    rcx = t105;

    // 0x141a636b9: imul rcx, rbx
    rcx = v10005;

    // 0x141a636bd: add rcx, rax
    rcx = t106;

    // 0x141a636d2: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3360;

    // 0x141a636eb: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8192;

    // 0x141a636f2: sub rdx, rax
    rdx = v10062;

    // 0x141a63702: imul rcx, qword ptr [rbp - 0x18]
    rcx = v10080;

    // 0x141a63711: add rdx, rax
    rdx = v10092;

    // 0x141a63745: imul rax, r14
    rax = v10150;

    // 0x141a63759: imul rcx, rbx
    rcx = v10166;

    // 0x141a63785: pop rbp
    rbp = v2057;

    // 0x14075ebb6: mov rbp, rsp
    rbp = v10241;

    // 0x14075ebc0: mov r15, qword ptr [r12 + 0x198]
    r15 = v10102;

    // 0x14075ebef: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14075ebfe: mov rdi, rcx
    rdi = v10300;

    // 0x14075ec21: imul r9, rdx
    r9 = v10333;

    // 0x14075ec72: add rsi, r9
    rsi = v10345;

    // 0x14075ec87: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x14075eca6: sub r10, r9
    r10 = v10468;

    // 0x14075ecfb: sub rbx, r10
    rbx = v10547;

    // 0x14075ed0b: add r10, rdi
    r10 = v10515;

    // 0x14075ed1b: mov rdi, rax
    rdi = v10444;

    // 0x14075ed26: add rbx, r11
    rbx = v10619;

    // 0x14075ed29: mov rax, qword ptr [r12]
    rax = v9285;

    // 0x14075ed35: mov rdi, qword ptr [r12 + 8]
    rdi = v9306;

    // 0x14075ed41: mov rdi, qword ptr [r12 + 0x30]
    rdi = v9487;

    // 0x14075ed4d: mov rdi, qword ptr [r12 + 0x48]
    rdi = v9544;

    // 0x14075ed56: mov rdi, qword ptr [r12 + 0x50]
    rdi = v9429;

    // 0x14075ed62: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14075ed6e: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v9892;

    // 0x14075ed76: mov r10, qword ptr [r12 + 0x150]
    r10 = v9927;

    // 0x14075ed85: mov r10, qword ptr [r12 + 0x158]
    r10 = v9964;

    // 0x14075ed94: mov r10, qword ptr [r12 + 0x170]
    r10 = v10017;

    // 0x14075edb7: mov r9, r8
    r9 = v10774;

    // 0x14075eddb: add rsi, r10
    rsi = v10817;

    // 0x14075edeb: mov r10, r8
    r10 = v10774;

    // 0x14075ee05: add rbx, r11
    rbx = v10866;

    // 0x14075ee19: mov r10, r8
    r10 = v10774;

    // 0x14075ee33: add rax, r11
    rax = v10926;

    // 0x14075ee47: mov r10, r8
    r10 = v10774;

    // 0x14075ee61: add rax, r11
    rax = v10986;

    // 0x14075ee75: mov r10, r8
    r10 = v10774;

    // 0x14075ee8f: add rbx, r11
    rbx = v11046;

    // 0x14075eebd: mov rax, r11
    rax = v11104;

    // 0x14075eeca: mov r11, rdi
    r11 = v10713;

    // 0x14075eecd: xor r11, r9
    r11 = v11114;

    // 0x14075eed4: mov rcx, r11
    rcx = v11125;

    // 0x14075eedb: mov r8, r11
    r8 = v11125;

    // 0x14075eee5: add rax, r10
    rax = v11112;

    // 0x14075ef00: mov r10, rdi
    r10 = v10713;

    // 0x14075ef03: xor r10, r9
    r10 = v11184;

    // 0x14075ef0a: mov rcx, r10
    rcx = v11195;

    // 0x14075ef11: mov r11, r10
    r11 = v11195;

    // 0x14075ef3c: mov rbx, rdi
    rbx = v10713;

    // 0x14075ef3f: xor rbx, r11
    rbx = v11252;

    // 0x14075ef46: mov rcx, rbx
    rcx = v11263;

    // 0x14075ef4d: mov r10, rbx
    r10 = v11263;

    // 0x14075ef6b: mov rbx, rdi
    rbx = v10713;

    // 0x14075ef6e: xor rbx, r11
    rbx = v11310;

    // 0x14075ef75: mov rcx, rbx
    rcx = v11321;

    // 0x14075ef7c: mov r14, rbx
    r14 = v11321;

    // 0x14075efbc: xor rdi, r10
    rdi = v11402;

    // 0x14075efc3: mov rcx, rdi
    rcx = v11411;

    // 0x14075efca: mov r11, rdi
    r11 = v11411;

    // 0x14075f007: mov r14, rcx
    r14 = v11483;

    // 0x14075f014: mov rsi, rax
    rsi = v11470;

    // 0x14075f017: xor rsi, r8
    rsi = v11489;

    // 0x14075f01e: mov rcx, rsi
    rcx = v11500;

    // 0x14075f025: mov rdi, rsi
    rdi = v11500;

    // 0x14075f03c: mov r10, rax
    r10 = v11470;

    // 0x14075f03f: xor r10, r9
    r10 = v11536;

    // 0x14075f046: mov rcx, r10
    rcx = v11547;

    // 0x14075f04d: mov rsi, r10
    rsi = v11547;

    // 0x14075f06f: mov r9, rax
    r9 = v11470;

    // 0x14075f072: xor r9, r8
    r9 = v11598;

    // 0x14075f079: mov rcx, r9
    rcx = v11609;

    // 0x14075f080: mov r10, r9
    r10 = v11609;

    // 0x14075f097: mov rdi, rcx
    rdi = v11640;

    // 0x14075f0d5: sub r11, r14
    r11 = v11718;

    // 0x14075f0d8: imul r11, rcx
    r11 = v11720;

    // 0x14075f0dc: mov rcx, rdi
    rcx = v11647;

    // 0x14075f0f6: mov r8, rax
    r8 = v11470;

    // 0x14075f0f9: xor r8, rdi
    r8 = v11743;

    // 0x14075f100: mov rcx, r8
    rcx = v11765;

    // 0x14075f107: mov r9, r8
    r9 = v11765;

    // 0x14075f10e: shr r9, cl
    r9 = v11780;

    // 0x14075f13c: mov r9, rdi
    r9 = v11845;

    // 0x14075f150: mov rdi, rax
    rdi = v11470;

    // 0x14075f153: xor rdi, rdx
    rdi = v11865;

    // 0x14075f15a: mov rcx, rdi
    rcx = v11876;

    // 0x14075f161: mov rax, rdi
    rax = v11876;

    // 0x14075f17c: lea rdx, [r14 + r11]
    rdx = v11728;

    // 0x14075f180: mov rcx, rax
    rcx = v11916;

    // 0x14075f1a1: mov r13, qword ptr [rbp - 0x48]
    r13 = v10700;

    // 0x14075f1a5: mov r9, r13
    r9 = v11962;

    // 0x14075f1a8: xor r9, rdi
    r9 = t107;

    // 0x14075f1ab: imul r9, rdi
    r9 = t108;

    // 0x14075f1af: mov rcx, r9
    rcx = v11973;

    // 0x14075f1b2: shr rcx, 0x3c
    rcx = t109;

    // 0x14075f1b6: mov rsi, r9
    rsi = v11973;

    // 0x14075f1b9: shr rsi, 0x20
    rsi = t110;

    // 0x14075f1bd: shr rsi, cl
    rsi = t111;

    // 0x14075f1c0: add r11, r8
    r11 = v11728;

    // 0x14075f1c3: add r8, rdx
    r8 = v11934;

    // 0x14075f1c6: xor rsi, r9
    rsi = t112;

    // 0x14075f1c9: imul rsi, rdi
    rsi = t113;

    // 0x14075f1d7: mov r9, r13
    r9 = v11962;

    // 0x14075f1da: xor r9, rdi
    r9 = t114;

    // 0x14075f1dd: imul r9, rdi
    r9 = t115;

    // 0x14075f1e1: mov rcx, r9
    rcx = v12040;

    // 0x14075f1e4: shr rcx, 0x3c
    rcx = t116;

    // 0x14075f1e8: mov rdx, r9
    rdx = v12040;

    // 0x14075f1eb: shr rdx, 0x20
    rdx = t117;

    // 0x14075f1ef: shr rdx, cl
    rdx = t118;

    // 0x14075f1f2: xor rdx, r9
    rdx = t119;

    // 0x14075f1f5: imul rdx, rdi
    rdx = t120;

    // 0x14075f1f9: xor rsi, rdx
    rsi = t121;

    // 0x14075f206: mov r9, r13
    r9 = v11962;

    // 0x14075f209: xor r9, rdi
    r9 = t122;

    // 0x14075f20c: imul r9, rdi
    r9 = t123;

    // 0x14075f210: mov rcx, r9
    rcx = v12098;

    // 0x14075f213: shr rcx, 0x3c
    rcx = t124;

    // 0x14075f217: mov r10, r9
    r10 = v12098;

    // 0x14075f21a: shr r10, 0x20
    r10 = t125;

    // 0x14075f21e: shr r10, cl
    r10 = t126;

    // 0x14075f22b: xor rcx, rsi
    rcx = t127;

    // 0x14075f22e: xor r10, r9
    r10 = t128;

    // 0x14075f231: imul r10, rdi
    r10 = t129;

    // 0x14075f235: xor r10, rdx
    r10 = t130;

    // 0x14075f242: xor rsi, r10
    rsi = t131;

    // 0x14075f254: mov rax, qword ptr [rbp - 0x18]
    rax = v10378;

    // 0x14075f275: or rsi, rcx
    rsi = t132;

    // 0x14075f278: sete bl
    rbx = t133;

    // 0x14075f285: mov rdi, r13
    rdi = v11962;

    // 0x14075f288: xor rdi, rsi
    rdi = t134;

    // 0x14075f28b: imul rdi, rsi
    rdi = t135;

    // 0x14075f28f: mov rcx, rdi
    rcx = v12245;

    // 0x14075f292: shr rcx, 0x3c
    rcx = t136;

    // 0x14075f296: mov r10, rdi
    r10 = v12245;

    // 0x14075f299: shr r10, 0x20
    r10 = t137;

    // 0x14075f29d: shr r10, cl
    r10 = t138;

    // 0x14075f2a2: xor r10, rdi
    r10 = t139;

    // 0x14075f2a5: imul r10, rsi
    r10 = t140;

    // 0x14075f2a9: xor r10, rdx
    r10 = t141;

    // 0x14075f2be: sete cl
    rcx = t142;

    // 0x14075f2c6: mov rdi, rcx
    rdi = v12315;

    // 0x14075f2d7: mov rsi, r13
    rsi = v11962;

    // 0x14075f2da: xor rsi, rax
    rsi = t143;

    // 0x14075f2dd: imul rsi, rax
    rsi = t144;

    // 0x14075f2e1: mov rcx, rsi
    rcx = v12346;

    // 0x14075f2e4: shr rcx, 0x3c
    rcx = t145;

    // 0x14075f2e8: mov r10, rsi
    r10 = v12346;

    // 0x14075f2eb: shr r10, 0x20
    r10 = t146;

    // 0x14075f2ef: shr r10, cl
    r10 = t147;

    // 0x14075f2f2: xor r10, rsi
    r10 = t148;

    // 0x14075f2f5: imul r10, rax
    r10 = t149;

    // 0x14075f2f9: xor r10, rdx
    r10 = t150;

    // 0x14075f300: sub r10, r14
    r10 = v12386;

    // 0x14075f303: mov rsi, r10
    rsi = v12404;

    // 0x14075f306: sub rsi, r11
    rsi = t151;

    // 0x14075f309: mov rax, qword ptr [rbp - 0x60]
    rax = v10631;

    // 0x14075f30d: add rax, r14
    rax = v12422;

    // 0x14075f317: sub rsi, r9
    rsi = v12414;

    // 0x14075f324: add rsi, rax
    rsi = t152;

    // 0x14075f32f: add r11, rax
    r11 = v12443;

    // 0x14075f332: add rax, r8
    rax = v12010;

    // 0x14075f34c: mov rbx, r13
    rbx = v11962;

    // 0x14075f34f: xor rbx, rdx
    rbx = t153;

    // 0x14075f352: imul rbx, rdx
    rbx = t154;

    // 0x14075f356: mov rcx, rbx
    rcx = v12512;

    // 0x14075f359: shr rcx, 0x3c
    rcx = t155;

    // 0x14075f35d: mov rax, rbx
    rax = v12512;

    // 0x14075f360: shr rax, 0x20
    rax = t156;

    // 0x14075f364: shr rax, cl
    rax = t157;

    // 0x14075f375: mov r12, r13
    r12 = v11962;

    // 0x14075f378: xor r12, r14
    r12 = t158;

    // 0x14075f37b: imul r12, r14
    r12 = t159;

    // 0x14075f37f: mov rcx, r12
    rcx = v12563;

    // 0x14075f382: shr rcx, 0x3c
    rcx = t160;

    // 0x14075f386: mov r15, r12
    r15 = v12563;

    // 0x14075f389: shr r15, 0x20
    r15 = t161;

    // 0x14075f38d: shr r15, cl
    r15 = t162;

    // 0x14075f390: xor rax, rbx
    rax = t163;

    // 0x14075f393: imul rax, rdx
    rax = t164;

    // 0x14075f397: xor r15, r12
    r15 = t165;

    // 0x14075f39a: imul r15, r14
    r15 = t166;

    // 0x14075f39e: xor r15, rax
    r15 = t167;

    // 0x14075f3ab: xor rdx, r15
    rdx = t168;

    // 0x14075f3b8: mov r14, r13
    r14 = v11962;

    // 0x14075f3bb: xor r14, rbx
    r14 = t169;

    // 0x14075f3be: imul r14, rbx
    r14 = t170;

    // 0x14075f3c2: mov rcx, r14
    rcx = v12641;

    // 0x14075f3c5: shr rcx, 0x3c
    rcx = t171;

    // 0x14075f3c9: mov r15, r14
    r15 = v12641;

    // 0x14075f3cc: shr r15, 0x20
    r15 = t172;

    // 0x14075f3d0: shr r15, cl
    r15 = t173;

    // 0x14075f3d3: xor r15, r14
    r15 = t174;

    // 0x14075f3d6: imul r15, rbx
    r15 = t175;

    // 0x14075f3da: xor r15, rax
    r15 = t176;

    // 0x14075f3e7: xor rcx, r15
    rcx = t177;

    // 0x14075f3ea: mov rbx, qword ptr [rbp - 0x58]
    rbx = v10263;

    // 0x14075f3ee: mov r14, qword ptr [rbp - 0x10]
    r14 = v10444;

    // 0x14075f400: add r11, rdi
    r11 = v12475;

    // 0x14075f403: or rcx, rdx
    rcx = t178;

    // 0x14075f406: sete dl
    rdx = t179;

    // 0x14075f409: and dl, r14b
    rdx = t180;

    // 0x14075f416: mov r14, r13
    r14 = v11962;

    // 0x14075f419: xor r14, rbx
    r14 = t181;

    // 0x14075f41c: imul r14, rbx
    r14 = t182;

    // 0x14075f420: mov rcx, r14
    rcx = v12760;

    // 0x14075f423: shr rcx, 0x3c
    rcx = t183;

    // 0x14075f427: mov r15, r14
    r15 = v12760;

    // 0x14075f42a: shr r15, 0x20
    r15 = t184;

    // 0x14075f42e: shr r15, cl
    r15 = t185;

    // 0x14075f431: xor r15, r14
    r15 = t186;

    // 0x14075f434: imul r15, rbx
    r15 = t187;

    // 0x14075f438: xor r15, rax
    r15 = t188;

    // 0x14075f44a: sete bl
    rbx = t189;

    // 0x14075f44d: mov r12, rbx
    r12 = v12824;

    // 0x14075f45a: mov r14, r13
    r14 = v11962;

    // 0x14075f45d: xor r14, rbx
    r14 = t190;

    // 0x14075f460: imul r14, rbx
    r14 = t191;

    // 0x14075f464: mov rcx, r14
    rcx = v12839;

    // 0x14075f467: shr rcx, 0x3c
    rcx = t192;

    // 0x14075f46b: mov r15, r14
    r15 = v12839;

    // 0x14075f46e: shr r15, 0x20
    r15 = t193;

    // 0x14075f472: shr r15, cl
    r15 = t194;

    // 0x14075f47f: xor r15, r14
    r15 = t195;

    // 0x14075f482: imul r15, rbx
    r15 = t196;

    // 0x14075f486: xor r15, rax
    r15 = t197;

    // 0x14075f489: sub r15, r8
    r15 = t198;

    // 0x14075f48c: sub r15, r9
    r15 = v12906;

    // 0x14075f48f: sub r15, rsi
    r15 = v12914;

    // 0x14075f492: sub r15, rdi
    r15 = v12922;

    // 0x14075f49f: add rax, r15
    rax = t199;

    // 0x14075f4a6: add rax, r11
    rax = v12725;

    // 0x14075f4ad: mov eax, r13d
    rax = t200;

    // 0x14075f4b0: and eax, 0x1790b8a
    rax = t201;

    // 0x14075f4b5: add eax, eax
    rax = t202;

    // 0x14075f4bc: lea ebx, [rdi + r13]
    rbx = t203;

    // 0x14075f4c5: and ebx, esi
    rbx = t204;

    // 0x14075f4c7: neg eax
    rax = t205;

    // 0x14075f4c9: add eax, r13d
    rax = t206;

    // 0x14075f4cc: add eax, 0x11790b8a
    rax = t207;

    // 0x14075f4d1: and eax, esi
    rax = t208;

    // 0x14075f4d3: mov r11, r13
    r11 = v11962;

    // 0x14075f4d6: shr r11, 0x1d
    r11 = t209;

    // 0x14075f4da: mov r9, r13
    r9 = v11962;

    // 0x14075f4dd: shr r9, 0x1c
    r9 = t210;

    // 0x14075f4e1: and r9d, 0xdc876db
    r9 = t211;

    // 0x14075f4ec: setb cl
    rcx = t212;

    // 0x14075f4f4: seta r8b
    r8 = t213;

    // 0x14075f4f8: add r11d, ecx
    r11 = t214;

    // 0x14075f501: lea ebx, [r11 + r15]
    rbx = t215;

    // 0x14075f505: mov edi, ebx
    rdi = t215;

    // 0x14075f507: and edi, esi
    rdi = t216;

    // 0x14075f509: sub ebx, r9d
    rbx = t217;

    // 0x14075f50c: sub ebx, r8d
    rbx = t218;

    // 0x14075f50f: and esi, ebx
    rsi = t219;

    // 0x14075f511: shl rbx, 0x1d
    rbx = t220;

    // 0x14075f515: or rax, rbx
    rax = t221;

    // 0x14075f518: mov rbx, r13
    rbx = v11962;

    // 0x14075f51b: shr rbx, 0x3a
    rbx = t222;

    // 0x14075f51f: shr r13, 0x39
    r13 = t223;

    // 0x14075f523: and r13b, 0x1e
    r13 = t224;

    // 0x14075f52a: setb r15b
    r15 = t225;

    // 0x14075f535: sete r11b
    r11 = t226;

    // 0x14075f539: and cl, r11b
    rcx = t227;

    // 0x14075f53c: or cl, r15b
    rcx = t228;

    // 0x14075f53f: add r9d, r8d
    r9 = t229;

    // 0x14075f542: neg r9d
    r9 = t230;

    // 0x14075f54c: sete r9b
    r9 = t231;

    // 0x14075f550: and r8b, r9b
    r8 = t232;

    // 0x14075f55f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v10874;

    // 0x14075f575: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10934;

    // 0x14075f581: seta sil
    rsi = t233;

    // 0x14075f58f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10994;

    // 0x14075f59b: or sil, r8b
    rsi = t234;

    // 0x14075f59e: or sil, r13b
    rsi = t235;

    // 0x14075f5a1: add cl, bl
    rcx = t236;

    // 0x14075f5ad: and r8, rax
    r8 = t237;

    // 0x14075f5b0: sub cl, sil
    rcx = t238;

    // 0x14075f5b3: add cl, 0xf
    rcx = t239;

    // 0x14075f5b6: movzx eax, cl
    rax = t240;

    // 0x14075f5b9: shl rax, 0x3a
    rax = t241;

    // 0x14075f5bd: or r8, rax
    r8 = t242;

    // 0x14075f5c0: mov al, byte ptr [rbp - 3]
    rax = t243;

    // 0x14075f5c6: or al, dl
    rax = t244;

    // 0x14075f5ce: or rax, qword ptr [rbp - 0x18]
    rax = v13394;

    // 0x14075f5d2: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v10648;

    // 0x14075f5d9: sub rsi, r8
    rsi = t245;

    // 0x14075f5dc: imul rsi, rax
    rsi = v13410;

    // 0x14075f5e0: mov r14, qword ptr [rbp - 0x38]
    r14 = v10674;

    // 0x14075f5e4: mov rdi, r14
    rdi = v13422;

    // 0x14075f5e7: sub rdi, r8
    rdi = t246;

    // 0x14075f5ea: sub rdi, rsi
    rdi = t247;

    // 0x14075f5ed: mov r11, qword ptr [rbp - 0x40]
    r11 = v12870;

    // 0x14075f5f1: or r11, qword ptr [rbp - 0x50]
    r11 = v12708;

    // 0x14075f5f9: add rdi, rsi
    rdi = v13418;

    // 0x14075f5fc: add rdi, r8
    rdi = t248;

    // 0x14075f5ff: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v10687;

    // 0x14075f606: mov r8, rbx
    r8 = v13471;

    // 0x14075f609: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v10661;

    // 0x14075f610: sub r8, rcx
    r8 = t249;

    // 0x14075f617: add r8, rcx
    r8 = v13475;

    // 0x14075f61a: mov rcx, qword ptr [rbp - 0x80]
    rcx = v11821;

    // 0x14075f625: sub r14, r9
    r14 = v13422;

    // 0x14075f644: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v11054;

    // 0x14075f659: mov r15, qword ptr [rbp - 0xc0]
    r15 = v11154;

    // 0x14075f664: mov r12, qword ptr [rbp - 0x68]
    r12 = v9495;

    // 0x14075f668: mov r14, qword ptr [rbp - 0x10]
    r14 = v12952;

    // 0x14075f67a: setne r8b
    r8 = t250;

    // 0x14075f67e: or r8b, r9b
    r8 = t250;

    // 0x14075f681: and r8b, dl
    r8 = t251;

    // 0x14075f684: mov r14, qword ptr [rbp - 0xa8]
    r14 = v11700;

    // 0x14075f68b: mov r13, qword ptr [rbp - 0xa0]
    r13 = v11845;

    // 0x14075f692: or r14, r13
    r14 = v13606;

    // 0x14075f6a6: imul r15, r14
    r15 = v13619;

    // 0x14075f6b7: mov rdi, qword ptr [rbp - 0x88]
    rdi = v12208;

    // 0x14075f6c2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v12315;

    // 0x14075f6c6: or rdi, rdx
    rdi = v13647;

    // 0x14075f6c9: or rdi, r11
    rdi = v13444;

    // 0x14075f6d0: or rdi, r8
    rdi = v13663;

    // 0x14075f6d3: mov r8, qword ptr [rbp - 0x38]
    r8 = v13506;

    // 0x14075f6db: add r8, qword ptr [rbp - 0x20]
    r8 = v13303;

    // 0x14075f6e4: mov r8, rbx
    r8 = v13471;

    // 0x14075f6e7: sub r8, rsi
    r8 = v13697;

    // 0x14075f6ee: add r8, rsi
    r8 = v13545;

    // 0x14075f6f6: mov rsi, qword ptr [rbp - 0x48]
    rsi = v10700;

    // 0x14075f6fa: mov r8, qword ptr [rbp - 0x28]
    r8 = v13284;

    // 0x14075f6fe: sub rsi, r8
    rsi = v13730;

    // 0x14075f705: add rsi, r8
    rsi = v13732;

    // 0x14075f710: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v10715;

    // 0x14075f717: mov r8, qword ptr [rbp - 0xb0]
    r8 = v11470;

    // 0x14075f71e: sub rsi, r8
    rsi = v13765;

    // 0x14075f725: add rsi, r8
    rsi = v13767;

    // 0x14075f730: mov r8, qword ptr [rbp - 0xf0]
    r8 = v10728;

    // 0x14075f737: mov rsi, r8
    rsi = v13800;

    // 0x14075f73a: mov rbx, qword ptr [rbp - 0x30]
    rbx = v13267;

    // 0x14075f73e: sub rsi, rbx
    rsi = v13802;

    // 0x14075f745: add rsi, rbx
    rsi = v13804;

    // 0x14075f750: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v10741;

    // 0x14075f757: sub rdi, r8
    rdi = t252;

    // 0x14075f75a: imul rdi, rax
    rdi = v13839;

    // 0x14075f768: mov rbx, qword ptr [rbp - 0x58]
    rbx = v10263;

    // 0x14075f76f: sub rax, r8
    rax = t253;

    // 0x14075f772: lea rsi, [rdi + r8]
    rsi = t254;

    // 0x14075f776: sub rax, rdi
    rax = t255;

    // 0x14075f783: add rdi, rax
    rdi = t256;

    // 0x14075f78a: add rdi, rsi
    rdi = v13870;

    // 0x14075f795: mov rsi, qword ptr [rbp - 0x60]
    rsi = v10631;

    // 0x14075f79c: sub rcx, qword ptr [rbp - 0x70]
    rcx = v13915;

    // 0x14075f7ad: imul rax, r14
    rax = v13933;

    // 0x14075f7b1: sub r10, rax
    r10 = t257;

    // 0x14075f7be: add r10, rcx
    r10 = t258;

    // 0x14075f7d6: add rcx, r10
    rcx = v13981;

    // 0x14075f818: mov r8, qword ptr [rbp - 0x100]
    r8 = v10446;

    // 0x14075f81f: mov rcx, rsi
    rcx = v13913;

    // 0x14075f825: add rcx, rax
    rcx = v14052;

    // 0x14075f828: mov rax, rcx
    rax = v14060;

    // 0x14075f850: imul rax, r14
    rax = v14099;

    // 0x14075f854: mov rdi, r15
    rdi = v13627;

    // 0x14075f857: sub rdi, r9
    rdi = v14105;

    // 0x14075f85e: sub rdi, rdx
    rdi = v14107;

    // 0x14075f873: sub rdi, rsi
    rdi = v14119;

    // 0x14075f876: mov r10, rdi
    r10 = v14141;

    // 0x14075f88e: add rax, r9
    rax = v14165;

    // 0x14075f891: add rax, rdx
    rax = v14173;

    // 0x14075f894: add rax, rsi
    rax = v14181;

    // 0x14075f897: add rax, rdi
    rax = v14189;

    // 0x14075f8a8: pop rbp
    rbp = v10236;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v14015;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v14080;

    // 0x14038d65a: mov rsp, r12
    rsp = v13553;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t259;
    zmm0 = t260;
    zmm0 = t261;
    zmm0 = t262;
    zmm0 = t263;
    zmm0 = t264;
    zmm0 = t265;

    // 0x14038d691: mov r12, rsp
    r12 = v15038;

    // 0x142219893: mov rbp, rsp
    rbp = v15130;

    // 0x14221989d: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v15091;

    // 0x142219902: add rdi, rsi
    rdi = v15200;

    // 0x142219905: mov r9, rdi
    r9 = v15241;

    // 0x142219938: sub rcx, rsi
    rcx = v15202;

    // 0x14221994f: add r9, rsi
    r9 = v15249;

    // 0x14221997a: sub rdi, rsi
    rdi = v15370;

    // 0x14221998a: mov r14, rcx
    r14 = v15388;

    // 0x1422199cb: sub rsi, rdi
    rsi = v15447;

    // 0x1422199ed: add rcx, rdi
    rcx = v15486;

    // 0x142219a09: mov r13, r9
    r13 = v15359;

    // 0x142219a10: add rdi, r8
    rdi = v15504;

    // 0x142219a21: mov r10, rsi
    r10 = v15512;

    // 0x142219a24: xor r10, r8
    r10 = v15550;

    // 0x142219a2b: mov rcx, r10
    rcx = v15561;

    // 0x142219a32: mov r9, r10
    r9 = v15561;

    // 0x142219a46: mov rbx, rsi
    rbx = v15512;

    // 0x142219a49: xor rbx, r11
    rbx = v15590;

    // 0x142219a50: mov rcx, rbx
    rcx = v15601;

    // 0x142219a57: mov rdi, rbx
    rdi = v15601;

    // 0x142219a89: mov r10, rsi
    r10 = v15512;

    // 0x142219a8c: xor r10, r9
    r10 = v15669;

    // 0x142219a93: mov rcx, r10
    rcx = v15680;

    // 0x142219a9a: mov r11, r10
    r11 = v15680;

    // 0x142219ac5: mov r11, rsi
    r11 = v15512;

    // 0x142219ac8: xor r11, r10
    r11 = v15736;

    // 0x142219acf: mov rcx, r11
    rcx = v15747;

    // 0x142219ad6: mov rbx, r11
    rbx = v15747;

    // 0x142219b14: xor rsi, r9
    rsi = v15834;

    // 0x142219b1b: mov rcx, rsi
    rcx = v15843;

    // 0x142219b22: mov r10, rsi
    r10 = v15843;

    // 0x142219b61: mov r9, r13
    r9 = v15920;

    // 0x142219b64: xor r9, r8
    r9 = v15922;

    // 0x142219b6b: mov rcx, r9
    rcx = v15933;

    // 0x142219b72: mov rdi, r9
    rdi = v15933;

    // 0x142219b86: mov r11, r13
    r11 = v15920;

    // 0x142219b89: xor r11, r10
    r11 = v15962;

    // 0x142219b90: mov rcx, r11
    rcx = v15973;

    // 0x142219b97: mov rbx, r11
    rbx = v15973;

    // 0x142219bc9: mov r10, r13
    r10 = v15920;

    // 0x142219bcc: xor r10, r9
    r10 = v16040;

    // 0x142219bd3: mov rcx, r10
    rcx = v16051;

    // 0x142219bda: mov r11, r10
    r11 = v16051;

    // 0x142219c05: mov r11, r13
    r11 = v15920;

    // 0x142219c08: xor r11, r10
    r11 = v16107;

    // 0x142219c0f: mov rcx, r11
    rcx = v16118;

    // 0x142219c16: mov rbx, r11
    rbx = v16118;

    // 0x142219c49: sub r8, rsi
    r8 = v16190;

    // 0x142219c70: mov r10, rcx
    r10 = v16240;

    // 0x142219c81: mov r9, r13
    r9 = v15920;

    // 0x142219c84: xor r9, rdx
    r9 = v16260;

    // 0x142219c8b: mov rcx, r9
    rcx = v16271;

    // 0x142219c92: mov r11, r9
    r11 = v16271;

    // 0x142219cad: add r8, rsi
    r8 = v15916;

    // 0x142219cb0: mov rcx, r11
    rcx = v16311;

    // 0x142219cb3: sub rcx, r8
    rcx = v16337;

    // 0x142219cc3: mov r11, r12
    r11 = v15047;

    // 0x142219cdc: mov r9, rdx
    r9 = v16370;

    // 0x142219cdf: xor r9, rsi
    r9 = v16372;

    // 0x142219ce6: mov rcx, r9
    rcx = v16383;

    // 0x142219ced: mov rdi, r9
    rdi = v16383;

    // 0x142219cfb: add r14, r8
    r14 = v16329;

    // 0x142219d0f: mov r9, rdx
    r9 = v16370;

    // 0x142219d12: xor r9, r8
    r9 = v16435;

    // 0x142219d19: mov rcx, r9
    rcx = v16446;

    // 0x142219d20: mov rsi, r9
    rsi = v16446;

    // 0x142219d3e: mov r9, rdx
    r9 = v16370;

    // 0x142219d41: xor r9, r8
    r9 = v16493;

    // 0x142219d48: mov rcx, r9
    rcx = v16504;

    // 0x142219d4f: mov r10, r9
    r10 = v16504;

    // 0x142219d66: mov rdi, rcx
    rdi = v16535;

    // 0x142219d9d: sub r12, r14
    r12 = v16602;

    // 0x142219dab: mov rcx, rdi
    rcx = v16542;

    // 0x142219dc0: mov rdi, rdx
    rdi = v16370;

    // 0x142219dc3: xor rdi, rax
    rdi = v16647;

    // 0x142219dca: mov rcx, rdi
    rcx = v16658;

    // 0x142219dd1: mov r8, rdi
    r8 = v16658;

    // 0x142219e06: mov rdi, rcx
    rdi = v16731;

    // 0x142219e17: xor rdx, rax
    rdx = v16751;

    // 0x142219e1e: mov rcx, rdx
    rcx = v16760;

    // 0x142219e25: mov r8, rdx
    r8 = v16760;

    // 0x142219e40: mov rdx, r8
    rdx = v16800;

    // 0x142219e43: sub rdx, r14
    rdx = v16818;

    // 0x142219e46: sub rdx, r12
    rdx = v16820;

    // 0x142219e57: mov r10, rax
    r10 = v16836;

    // 0x142219e5a: xor r10, rsi
    r10 = v16838;

    // 0x142219e61: mov rcx, r10
    rcx = v16849;

    // 0x142219e68: mov r8, r10
    r8 = v16849;

    // 0x142219e90: mov rsi, rax
    rsi = v16836;

    // 0x142219e93: xor rsi, rdx
    rsi = v16899;

    // 0x142219e9a: mov rcx, rsi
    rcx = v16910;

    // 0x142219ea1: mov r10, rsi
    r10 = v16910;

    // 0x142219ecc: mov r11, rax
    r11 = v16836;

    // 0x142219ecf: xor r11, r10
    r11 = v16966;

    // 0x142219ed6: mov rcx, r11
    rcx = v16977;

    // 0x142219edd: mov rsi, r11
    rsi = v16977;

    // 0x142219efb: mov r11, rax
    r11 = v16836;

    // 0x142219efe: xor r11, r10
    r11 = v17024;

    // 0x142219f05: mov rcx, r11
    rcx = v17035;

    // 0x142219f0c: mov rbx, r11
    rbx = v17035;

    // 0x142219f4e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v15359;

    // 0x142219f5c: add rdx, r14
    rdx = v16416;

    // 0x142219f69: sub rsi, rdx
    rsi = v17152;

    // 0x142219f82: mov r15, r11
    r15 = v17193;

    // 0x142219f8f: xor rax, r10
    rax = v17197;

    // 0x142219f96: mov rcx, rax
    rcx = v17206;

    // 0x142219f9d: mov r11, rax
    r11 = v17206;

    // 0x142219fbf: mov rax, r11
    rax = v17264;

    // 0x142219fc2: sub rax, r14
    rax = v17282;

    // 0x142219fc5: sub rax, r12
    rax = v17284;

    // 0x142219fc8: sub rax, r9
    rax = v17292;

    // 0x142219fcb: sub rax, rsi
    rax = v17300;

    // 0x142219fdb: mov r8, qword ptr [rbp - 0x48]
    r8 = v15047;

    // 0x142219fdf: mov rax, qword ptr [r8]
    rax = v15070;

    // 0x142219fe9: add rdx, rax
    rdx = v17328;

    // 0x142219fec: add rdx, rsi
    rdx = v17341;

    // 0x14221a000: add rax, rcx
    rax = v17359;

    // 0x14221a035: mov rax, r13
    rax = v15920;

    // 0x14221a040: mov rdi, r13
    rdi = v15920;

    // 0x14221a043: mov r14, r13
    r14 = v15920;

    // 0x14221a05a: mov r13, qword ptr [r8 + 8]
    r13 = v13463;

    // 0x14221a05e: mov r9, qword ptr [r8 + 0x30]
    r9 = v13489;

    // 0x14221a071: mov r9, qword ptr [r8 + 0xe8]
    r9 = v9767;

    // 0x14221a07c: mov r9, qword ptr [r8 + 0x100]
    r9 = v2055;

    // 0x14221a087: mov r9, qword ptr [r8 + 0x170]
    r9 = v13894;

    // 0x14221a0a0: mov r8, qword ptr [rbp - 0x20]
    r8 = v15323;

    // 0x14221a0a4: mov r9, qword ptr [rbp - 0x18]
    r9 = v15531;

    // 0x14221a0a8: mov r10, qword ptr [rbp - 0xd0]
    r10 = v15803;

    // 0x14221a0d1: mov r8, r14
    r8 = v17472;

    // 0x14221a0d8: mov rdx, r14
    rdx = v17472;

    // 0x14221a13c: or rax, qword ptr [rbp - 0x28]
    rax = v17841;

    // 0x14221a144: sub r13, r10
    r13 = t266;

    // 0x14221a147: mov rsi, r13
    rsi = v17866;

    // 0x14221a14a: imul rsi, rax
    rsi = v17874;

    // 0x14221a14e: mov r14, qword ptr [rbp - 0x38]
    r14 = v16731;

    // 0x14221a152: mov rax, r14
    rax = v17880;

    // 0x14221a155: mov r12, qword ptr [rbp - 0x68]
    r12 = v16612;

    // 0x14221a159: or rax, r12
    rax = v17884;

    // 0x14221a16a: mov r15, qword ptr [rbp - 0x88]
    r15 = v15152;

    // 0x14221a181: mov r8, rcx
    r8 = v17917;

    // 0x14221a187: sub r8, rsi
    r8 = t267;

    // 0x14221a18e: lea r9, [rsi + r10]
    r9 = t268;

    // 0x14221a192: mov r11, qword ptr [rbp - 0x58]
    r11 = v17546;

    // 0x14221a196: sub r11, r9
    r11 = t269;

    // 0x14221a199: add r9, r8
    r9 = v17947;

    // 0x14221a19c: sub r11, r8
    r11 = v17951;

    // 0x14221a19f: add r8, rsi
    r8 = v17876;

    // 0x14221a1a2: sub r13, r8
    r13 = t270;

    // 0x14221a1a5: mov rax, qword ptr [rbp - 0x40]
    rax = v17162;

    // 0x14221a1ad: add r9, r11
    r9 = v17959;

    // 0x14221a1b0: sub r13, r11
    r13 = v17983;

    // 0x14221a1b3: mov r11, qword ptr [rbp - 0x30]
    r11 = v17235;

    // 0x14221a1bb: add r13, r9
    r13 = v17997;

    // 0x14221a1be: mov rsi, qword ptr [rbp - 0x78]
    rsi = v17507;

    // 0x14221a1c2: sub rsi, rdx
    rsi = t271;

    // 0x14221a1cf: add r8, rsi
    r8 = t272;

    // 0x14221a1d2: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v16707;

    // 0x14221a1e0: or r11, rax
    r11 = v17991;

    // 0x14221a1e3: mov sil, byte ptr [rbp - 3]
    rsi = t273;

    // 0x14221a1fc: or rdx, r11
    rdx = v18095;

    // 0x14221a1ff: imul r8, rdx
    r8 = v18039;

    // 0x14221a203: add r8, rcx
    r8 = t274;

    // 0x14221a227: mov rax, r11
    rax = v18056;

    // 0x14221a22a: or rax, r12
    rax = v17884;

    // 0x14221a22d: or rcx, r14
    rcx = v18149;

    // 0x14221a230: or rcx, rax
    rcx = v18160;

    // 0x14221a233: mov rax, qword ptr [rbp - 0x10]
    rax = v17533;

    // 0x14221a237: mov rdi, qword ptr [rbp - 0x90]
    rdi = v17520;

    // 0x14221a23e: sub rax, rdi
    rax = v18174;

    // 0x14221a241: imul rax, rdx
    rax = v18178;

    // 0x14221a245: add rax, rdi
    rax = v18186;

    // 0x14221a25d: imul rcx, rax
    rcx = v18219;

    // 0x14221a261: mov rax, qword ptr [rbp - 0x28]
    rax = v16240;

    // 0x14221a265: or rax, qword ptr [rbp - 0x70]
    rax = v16208;

    // 0x14221a269: sub r10, qword ptr [rbp - 0x50]
    r10 = v17821;

    // 0x14221a27b: mov rax, qword ptr [rbp - 0x80]
    rax = v17472;

    // 0x14221a27f: mov r9, rax
    r9 = v18248;

    // 0x14221a285: add r9, r9
    r9 = v18252;

    // 0x14221a288: add rdx, rax
    rdx = v18246;

    // 0x14221a28b: mov rsi, rdx
    rsi = v18267;

    // 0x14221a28e: sub rdx, r9
    rdx = v18267;

    // 0x14221a2b1: mov r15, rax
    r15 = v18248;

    // 0x14221a2c1: mov r12, rax
    r12 = v18335;

    // 0x14221a2dc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v15047;

    // 0x14221a2e0: mov r12, qword ptr [rbp - 0x60]
    r12 = v17371;

    // 0x14221a2f3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v18190;

    // 0x14221a2fe: mov r13, rsi
    r13 = v18378;

    // 0x14221a316: add r10, qword ptr [rbp - 0x50]
    r10 = v17572;

    // 0x14221a31a: mov rax, r15
    rax = v18472;

    // 0x14221a31d: sub rax, r10
    rax = v18487;

    // 0x14221a320: mov rdx, qword ptr [rbp - 0x18]
    rdx = v17886;

    // 0x14221a328: mov rcx, qword ptr [rbp - 0x58]
    rcx = v17546;

    // 0x14221a32c: sub rcx, r10
    rcx = v18503;

    // 0x14221a32f: sub rcx, rax
    rcx = v18505;

    // 0x14221a336: add rax, r10
    rax = v18479;

    // 0x14221a339: add rax, rcx
    rax = v18521;

    // 0x14221a343: mov rcx, qword ptr [rbp - 0x98]
    rcx = v17559;

    // 0x14221a34a: sub rcx, rbx
    rcx = t275;

    // 0x14221a34d: lea rax, [rcx + r14]
    rax = t276;

    // 0x14221a351: imul rax, qword ptr [rbp - 0x20]
    rax = v18562;

    // 0x14221a359: sub r14, rax
    r14 = t277;

    // 0x14221a35c: add r15, r14
    r15 = t278;

    // 0x14221a363: add rdi, r14
    rdi = t279;

    // 0x14221a366: add r14, rcx
    r14 = t280;

    // 0x14221a369: add rax, r9
    rax = t281;

    // 0x14221a36c: sub rdi, r15
    rdi = v18596;

    // 0x14221a36f: sub r14, r15
    r14 = v18604;

    // 0x14221a372: add rax, r15
    rax = v18612;

    // 0x14221a375: mov r9, qword ptr [rbp - 0x40]
    r9 = v17162;

    // 0x14221a37d: sub r14, rdi
    r14 = v18628;

    // 0x14221a380: add rax, rdi
    rax = v18636;

    // 0x14221a383: mov r10, qword ptr [rbp - 0x30]
    r10 = v17235;

    // 0x14221a38b: add rax, r14
    rax = v18658;

    // 0x14221a395: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v16311;

    // 0x14221a39c: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v16800;

    // 0x14221a3b3: mov rdi, qword ptr [rbp - 0x38]
    rdi = v16731;

    // 0x14221a3bb: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v17264;

    // 0x14221a3c5: sub rcx, rax
    rcx = v18721;

    // 0x14221a3c8: mov rsi, rcx
    rsi = v18729;

    // 0x14221a3df: add rdx, rax
    rdx = v18749;

    // 0x14221a3f3: add rax, rcx
    rax = v18767;

    // 0x14221a407: mov r8, qword ptr [rbp - 0x70]
    r8 = v16208;

    // 0x14221a427: add rcx, r8
    rcx = v18812;

    // 0x14221a42f: sub r8, rcx
    r8 = v18808;

    // 0x14221a43c: add rdx, r8
    rdx = v18834;

    // 0x14221a444: sub r8, rdx
    r8 = v18826;

    // 0x14221a451: add rsi, r8
    rsi = v18856;

    // 0x14221a458: sub r8, rsi
    r8 = v18848;

    // 0x14221a465: add rdi, r8
    rdi = v18878;

    // 0x14221a46c: sub r8, rdi
    r8 = v18870;

    // 0x14221a46f: mov r9, r8
    r9 = v18892;

    // 0x14221a47c: add r8, r9
    r8 = v18902;

    // 0x14221a483: add rax, qword ptr [rbp - 0xe8]
    rax = v15473;

    // 0x14221a48a: add rax, rcx
    rax = v18916;

    // 0x14221a48d: add rax, rdx
    rax = v18924;

    // 0x14221a490: add rax, rsi
    rax = v18932;

    // 0x14221a493: add rax, rdi
    rax = v18940;

    // 0x14221a496: add rax, r8
    rax = v18948;

    // 0x14221a4aa: mov r12, r13
    r12 = v18439;

    // 0x14221a4b4: pop rbp
    rbp = v14229;

    // 0x1403bfba9: mov rsp, r12
    rsp = v18982;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v18019;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v18108;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v18311;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v18426;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = 0x0;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v18533;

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
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v18672;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403bfbb9: ret
    rsp = 0x7fff001ff130;

    // 0x1403abbde: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xbb;
    *(uint64_t*)0x7fff001fee38 = 0x1403abbe3;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t282;
    *(uint8_t*)0x7fff001fee4e = t283;
    *(uint8_t*)0x7fff001fee4d = t284;
    *(uint8_t*)0x7fff001fee4c = t285;
    *(uint8_t*)0x7fff001fee4b = t286;
    *(uint8_t*)0x7fff001fee4a = t287;
    *(uint8_t*)0x7fff001fee49 = t288;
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
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t289;
    *(uint8_t*)0x7fff001fee76 = t290;
    *(uint8_t*)0x7fff001fee75 = t291;
    *(uint8_t*)0x7fff001fee74 = t292;
    *(uint8_t*)0x7fff001fee73 = t293;
    *(uint8_t*)0x7fff001fee72 = t294;
    *(uint8_t*)0x7fff001fee71 = t295;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t296;
    *(uint8_t*)0x7fff001fee96 = t297;
    *(uint8_t*)0x7fff001fee95 = t298;
    *(uint8_t*)0x7fff001fee94 = t299;
    *(uint8_t*)0x7fff001fee93 = t300;
    *(uint8_t*)0x7fff001fee92 = t301;
    *(uint8_t*)0x7fff001fee91 = t302;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t303;
    *(uint8_t*)0x7fff001feece = t304;
    *(uint8_t*)0x7fff001feecd = t305;
    *(uint8_t*)0x7fff001feecc = t306;
    *(uint8_t*)0x7fff001feecb = t307;
    *(uint8_t*)0x7fff001feeca = t308;
    *(uint8_t*)0x7fff001feec9 = t309;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t310;
    *(uint8_t*)0x7fff001fee26 = t311;
    *(uint8_t*)0x7fff001fee25 = t312;
    *(uint8_t*)0x7fff001fee24 = t313;
    *(uint8_t*)0x7fff001fee23 = t314;
    *(uint8_t*)0x7fff001fee22 = t315;
    *(uint8_t*)0x7fff001fee21 = t316;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t317;
    *(uint8_t*)0x7fff001fef2e = t318;
    *(uint8_t*)0x7fff001fef2d = t319;
    *(uint8_t*)0x7fff001fef2c = t320;
    *(uint8_t*)0x7fff001fef2b = t321;
    *(uint8_t*)0x7fff001fef2a = t322;
    *(uint8_t*)0x7fff001fef29 = t323;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t324;
    *(uint8_t*)0x7fff001fef3e = t325;
    *(uint8_t*)0x7fff001fef3d = t326;
    *(uint8_t*)0x7fff001fef3c = t327;
    *(uint8_t*)0x7fff001fef3b = t328;
    *(uint8_t*)0x7fff001fef3a = t329;
    *(uint8_t*)0x7fff001fef39 = t330;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t331;
    *(uint8_t*)0x7fff001fef46 = t332;
    *(uint8_t*)0x7fff001fef45 = t333;
    *(uint8_t*)0x7fff001fef44 = t334;
    *(uint8_t*)0x7fff001fef43 = t335;
    *(uint8_t*)0x7fff001fef42 = t336;
    *(uint8_t*)0x7fff001fef41 = t337;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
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
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t338;
    *(uint8_t*)0x7fff001fef66 = t339;
    *(uint8_t*)0x7fff001fef65 = t340;
    *(uint8_t*)0x7fff001fef64 = t341;
    *(uint8_t*)0x7fff001fef63 = t342;
    *(uint8_t*)0x7fff001fef62 = t343;
    *(uint8_t*)0x7fff001fef61 = t344;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t345;
    *(uint8_t*)0x7fff001fef96 = t346;
    *(uint8_t*)0x7fff001fef95 = t347;
    *(uint8_t*)0x7fff001fef94 = t348;
    *(uint8_t*)0x7fff001fef93 = t349;
    *(uint8_t*)0x7fff001fef92 = t350;
    *(uint8_t*)0x7fff001fef91 = t351;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t352;
    *(uint8_t*)0x7fff001fef9e = t353;
    *(uint8_t*)0x7fff001fef9d = t354;
    *(uint8_t*)0x7fff001fef9c = t355;
    *(uint8_t*)0x7fff001fef9b = t356;
    *(uint8_t*)0x7fff001fef9a = t357;
    *(uint8_t*)0x7fff001fef99 = t358;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t359;
    *(uint8_t*)0x7fff001fefb6 = t360;
    *(uint8_t*)0x7fff001fefb5 = t361;
    *(uint8_t*)0x7fff001fefb4 = t362;
    *(uint8_t*)0x7fff001fefb3 = t363;
    *(uint8_t*)0x7fff001fefb2 = t364;
    *(uint8_t*)0x7fff001fefb1 = t365;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403abbed: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14264f217: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14264f228: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141a6219c: push rbp
    *(uint8_t*)0x7fff001fee37 = t338;
    *(uint8_t*)0x7fff001fee36 = t339;
    *(uint8_t*)0x7fff001fee35 = t340;
    *(uint8_t*)0x7fff001fee34 = t341;
    *(uint8_t*)0x7fff001fee33 = t342;
    *(uint8_t*)0x7fff001fee32 = t343;
    *(uint8_t*)0x7fff001fee31 = t344;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a621b7: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v2794;

    // 0x141a62230: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v2913;

    // 0x141a6225c: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v2875;

    // 0x141a6228b: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v2943;

    // 0x141a622af: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3066;

    // 0x141a622f5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a62308: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v3175;

    // 0x141a6231c: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x141a62320: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x32e14049426e9831;

    // 0x141a62327: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3227;

    // 0x141a6233a: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x32e14049426e9832;

    // 0x141a62344: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3257;

    // 0x141a62355: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3290;

    // 0x141a62369: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3319;

    // 0x141a6237e: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v3360;

    // 0x141a6238a: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t366;
    *(uint8_t*)0x7fff001fed8e = t367;
    *(uint8_t*)0x7fff001fed8d = t368;
    *(uint8_t*)0x7fff001fed8c = t369;
    *(uint8_t*)0x7fff001fed8b = t370;
    *(uint8_t*)0x7fff001fed8a = t371;
    *(uint8_t*)0x7fff001fed89 = t372;
    *(uint64_t*)0x7fff001fed88 = v3373;

    // 0x141a62396: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t373;
    *(uint8_t*)0x7fff001fed06 = t374;
    *(uint8_t*)0x7fff001fed05 = t375;
    *(uint8_t*)0x7fff001fed04 = t376;
    *(uint8_t*)0x7fff001fed03 = t377;
    *(uint8_t*)0x7fff001fed02 = t378;
    *(uint8_t*)0x7fff001fed01 = t379;
    *(uint64_t*)0x7fff001fed00 = v3386;

    // 0x141a623a2: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v3399;

    // 0x141a623ae: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t380;
    *(uint8_t*)0x7fff001fecf6 = t381;
    *(uint8_t*)0x7fff001fecf5 = t382;
    *(uint8_t*)0x7fff001fecf4 = t383;
    *(uint8_t*)0x7fff001fecf3 = t384;
    *(uint8_t*)0x7fff001fecf2 = t385;
    *(uint8_t*)0x7fff001fecf1 = t386;
    *(uint64_t*)0x7fff001fecf0 = v3412;

    // 0x141a623bd: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t387;
    *(uint8_t*)0x7fff001fed0e = t388;
    *(uint8_t*)0x7fff001fed0d = t389;
    *(uint8_t*)0x7fff001fed0c = t390;
    *(uint8_t*)0x7fff001fed0b = t391;
    *(uint8_t*)0x7fff001fed0a = t392;
    *(uint8_t*)0x7fff001fed09 = t393;
    *(uint64_t*)0x7fff001fed08 = v3425;

    // 0x141a623cc: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v3438;

    // 0x141a623db: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t394;
    *(uint8_t*)0x7fff001fece6 = t395;
    *(uint8_t*)0x7fff001fece5 = t396;
    *(uint8_t*)0x7fff001fece4 = t397;
    *(uint8_t*)0x7fff001fece3 = t398;
    *(uint8_t*)0x7fff001fece2 = t399;
    *(uint8_t*)0x7fff001fece1 = t400;
    *(uint64_t*)0x7fff001fece0 = v3451;

    // 0x141a623ea: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t401;
    *(uint8_t*)0x7fff001fed76 = t402;
    *(uint8_t*)0x7fff001fed75 = t403;
    *(uint8_t*)0x7fff001fed74 = t404;
    *(uint8_t*)0x7fff001fed73 = t405;
    *(uint8_t*)0x7fff001fed72 = t406;
    *(uint8_t*)0x7fff001fed71 = t407;
    *(uint64_t*)0x7fff001fed70 = v3464;

    // 0x141a623f9: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t408;
    *(uint8_t*)0x7fff001fed66 = t409;
    *(uint8_t*)0x7fff001fed65 = t410;
    *(uint8_t*)0x7fff001fed64 = t411;
    *(uint8_t*)0x7fff001fed63 = t412;
    *(uint8_t*)0x7fff001fed62 = t413;
    *(uint8_t*)0x7fff001fed61 = t414;
    *(uint64_t*)0x7fff001fed60 = v3477;

    // 0x141a62408: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t415;
    *(uint8_t*)0x7fff001fed86 = t416;
    *(uint8_t*)0x7fff001fed85 = t417;
    *(uint8_t*)0x7fff001fed84 = t418;
    *(uint8_t*)0x7fff001fed83 = t419;
    *(uint8_t*)0x7fff001fed82 = t420;
    *(uint8_t*)0x7fff001fed81 = t421;
    *(uint64_t*)0x7fff001fed80 = v3490;

    // 0x141a62437: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a62472: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3627;

    // 0x141a62478: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x141a62480: cmp r10d, 0x58
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x141a6248e: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a624ba: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3760;

    // 0x141a624c1: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0xfffe0;

    // 0x141a624d0: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0xfff00020;

    // 0x141a624dc: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0xfffe0;

    // 0x141a6258f: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4038;

    // 0x141a625d2: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4118;

    // 0x141a625f0: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4156;

    // 0x141a62605: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3503;

    // 0x141a6261e: cmp edx, esi
    *(bytes<0>*)<sym> = 0xf8000009;

    // 0x141a62632: cmp edx, esi
    *(bytes<0>*)<sym> = 0xf8000001;

    // 0x141a6264d: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v4303;

    // 0x141a62665: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4321;

    // 0x141a62698: mov dword ptr [rbp - 0x80], esi
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x141a626d6: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x3710000;

    // 0x141a626e2: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x141a62705: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x141a6270d: cmp r9d, 0x5c
    *(bytes<0>*)<sym> = 0x39194f8;

    // 0x141a6271d: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xfffffffa;

    // 0x141a62747: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0xfffe0;

    // 0x141a62755: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0xfff00020;

    // 0x141a6275f: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x10006b;

    // 0x141a62790: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x141a627d5: cmp di, ax
    *(bytes<0>*)<sym> = 0x1;

    // 0x141a627f2: mov dword ptr [rbp - 0x38], r8d
    *(uint32_t*)0x7fff001fedf8 = 0x8b;

    // 0x141a627f6: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a62842: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x8b;
    *(uint8_t*)0x7fff001fed12 = 0x6e;
    *(uint8_t*)0x7fff001fed11 = 0x34;
    *(uint64_t*)0x7fff001fed10 = v5014;

    // 0x141a6284f: cmp edi, eax
    *(bytes<0>*)<sym> = 0x3710000;

    // 0x141a62881: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x141a62894: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xfffffffa;

    // 0x141a628b9: cmp edi, esi
    *(bytes<0>*)<sym> = 0x58;

    // 0x141a628cb: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a628d7: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0xfffe0;

    // 0x141a628e4: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xfff00020;

    // 0x141a629f8: cmp edx, eax
    *(bytes<0>*)<sym> = 0xfffff49f;

    // 0x141a62a01: test r10d, 0xfff
    *(bytes<0>*)<sym> = 0x6e4;

    // 0x141a62a40: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5812;

    // 0x141a62a93: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5916;

    // 0x141a62a9b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5935;

    // 0x141a62ac1: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x2400000;

    // 0x141a62af1: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x141a62b06: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xfffffffd;

    // 0x141a62b1c: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x5c;

    // 0x141a62b32: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a62b3f: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0xfffe0;

    // 0x141a62b4d: cmp esi, edi
    *(bytes<0>*)<sym> = 0xfff00020;

    // 0x141a62bb1: cmp bx, di
    *(bytes<0>*)<sym> = 0x1;

    // 0x141a62bc6: cmp r15w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a62be7: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v6469;

    // 0x141a62cfa: mov dword ptr [rcx + rdx], r15d
    *(uint32_t*)0x7fff001fee00 = 0x51c808a1;

    // 0x141a62d12: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a62d73: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v6849;

    // 0x141a62de7: mov qword ptr [rbp - 0xf0], r11
    *(uint64_t*)0x7fff001fed40 = v7053;

    // 0x141a62e33: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v7130;

    // 0x141a62efd: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v7358;

    // 0x141a62f04: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7371;

    // 0x141a62f6d: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v7486;

    // 0x141a62f88: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v7524;

    // 0x141a62fd2: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v7616;

    // 0x141a62fe4: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v7643;

    // 0x141a630b3: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v7878;

    // 0x141a630de: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7677;

    // 0x141a63118: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xaab6a5346ee50c4a;

    // 0x141a63156: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x7e;
    *(uint8_t*)0x7fff001fed2e = 0x3;
    *(uint8_t*)0x7fff001fed2d = 0xf4;
    *(uint8_t*)0x7fff001fed2c = 0x8d;
    *(uint8_t*)0x7fff001fed2b = 0xdd;
    *(uint8_t*)0x7fff001fed2a = 0x74;
    *(uint8_t*)0x7fff001fed29 = 0xb4;
    *(uint64_t*)0x7fff001fed28 = v8086;

    // 0x141a631aa: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v8192;

    // 0x141a631b8: mov qword ptr [rbp - 0xf8], r15
    *(uint64_t*)0x7fff001fed38 = v8068;

    // 0x141a631f6: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v8174;

    // 0x141a631fd: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8326;

    // 0x141a63228: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v8377;

    // 0x141a63257: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v8445;

    // 0x141a63265: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v8465;

    // 0x141a6327b: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v8489;

    // 0x141a63293: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v8517;

    // 0x141a632ba: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v8592;

    // 0x141a632c5: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t422;
    *(uint8_t*)0x7fff001fed8e = t423;
    *(uint8_t*)0x7fff001fed8d = t424;
    *(uint8_t*)0x7fff001fed8c = t425;
    *(uint8_t*)0x7fff001fed8b = t426;
    *(uint8_t*)0x7fff001fed8a = t427;
    *(uint8_t*)0x7fff001fed89 = t428;
    *(uint64_t*)0x7fff001fed88 = v8614;

    // 0x141a632d3: mov r14d, r10d
    *(bytes<0>*)<sym> = t429;

    // 0x141a632db: and r14d, ecx
    *(bytes<0>*)<sym> = t430;

    // 0x141a632de: mov eax, r10d
    *(bytes<0>*)<sym> = t429;

    // 0x141a632e1: and eax, 0x1af23ea
    *(bytes<0>*)<sym> = t431;

    // 0x141a632e6: add eax, eax
    *(bytes<0>*)<sym> = t432;

    // 0x141a632e8: lea esi, [r10 + 0x5af23ea]
    *(bytes<0>*)<sym> = t433;

    // 0x141a632ef: and esi, ecx
    *(bytes<0>*)<sym> = t434;

    // 0x141a632f1: neg eax
    *(bytes<0>*)<sym> = t435;

    // 0x141a632f3: lea ebx, [r10 + rax]
    *(bytes<0>*)<sym> = t436;

    // 0x141a632f7: add ebx, 0x5af23ea
    *(bytes<0>*)<sym> = t437;

    // 0x141a632fd: and ebx, ecx
    *(bytes<0>*)<sym> = t438;

    // 0x141a63306: mov r15d, r9d
    *(bytes<0>*)<sym> = t439;

    // 0x141a63309: and r15d, ecx
    *(bytes<0>*)<sym> = t440;

    // 0x141a63313: mov eax, r8d
    *(bytes<0>*)<sym> = t441;

    // 0x141a63316: and eax, 0x7228063
    *(bytes<0>*)<sym> = t442;

    // 0x141a6331d: cmp ebx, esi
    *(bytes<0>*)<sym> = t443;

    // 0x141a63323: cmp esi, r14d
    *(bytes<0>*)<sym> = t444;

    // 0x141a63326: mov r13d, r9d
    *(bytes<0>*)<sym> = t439;

    // 0x141a63329: adc r13d, 0x3914031
    *(bytes<0>*)<sym> = t445;

    // 0x141a63348: mov qword ptr [rsi + r11], rdx
    *(uint64_t*)0x7fff001fedc0 = v8787;

    // 0x141a6334f: sub esi, eax
    *(bytes<0>*)<sym> = t446;

    // 0x141a63351: sub esi, edi
    *(bytes<0>*)<sym> = t447;

    // 0x141a6335d: and r12d, ecx
    *(bytes<0>*)<sym> = t448;

    // 0x141a6336e: mov edx, esi
    *(bytes<0>*)<sym> = t449;

    // 0x141a63370: and edx, 0x3ac
    *(bytes<0>*)<sym> = t450;

    // 0x141a63376: and r13d, ecx
    *(bytes<0>*)<sym> = t451;

    // 0x141a6337b: cmp r12d, r13d
    *(bytes<0>*)<sym> = t452;

    // 0x141a63381: add eax, edi
    *(bytes<0>*)<sym> = t453;

    // 0x141a63383: neg eax
    *(bytes<0>*)<sym> = t454;

    // 0x141a63388: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = t455;

    // 0x141a63391: and r12d, edi
    *(bytes<0>*)<sym> = t456;

    // 0x141a63394: or r12d, ecx
    *(bytes<0>*)<sym> = t457;

    // 0x141a63397: or r12d, edx
    *(bytes<0>*)<sym> = t458;

    // 0x141a6339a: cmp r13d, r15d
    *(bytes<0>*)<sym> = t459;

    // 0x141a6339d: mov eax, r11d
    *(bytes<0>*)<sym> = t460;

    // 0x141a633a4: sub eax, r12d
    *(bytes<0>*)<sym> = t461;

    // 0x141a633a7: add eax, 0x1d6
    *(bytes<0>*)<sym> = t462;

    // 0x141a633d2: mov eax, r10d
    *(bytes<0>*)<sym> = t429;

    // 0x141a633d5: and eax, 0x1b75cea
    *(bytes<0>*)<sym> = t463;

    // 0x141a633da: add eax, eax
    *(bytes<0>*)<sym> = t464;

    // 0x141a633dc: neg eax
    *(bytes<0>*)<sym> = t465;

    // 0x141a633de: lea edi, [r10 + rax]
    *(bytes<0>*)<sym> = t466;

    // 0x141a633e2: add edi, 0x5b75cea
    *(bytes<0>*)<sym> = t467;

    // 0x141a633e8: lea ecx, [r10 + 0x5b75cea]
    *(bytes<0>*)<sym> = t468;

    // 0x141a633f4: and ecx, eax
    *(bytes<0>*)<sym> = t469;

    // 0x141a633f6: and edi, eax
    *(bytes<0>*)<sym> = t470;

    // 0x141a633fe: and r8d, 0x2382d73
    *(bytes<0>*)<sym> = t471;

    // 0x141a63407: cmp edi, ecx
    *(bytes<0>*)<sym> = t472;

    // 0x141a6340c: cmp ecx, r14d
    *(bytes<0>*)<sym> = t473;

    // 0x141a6340f: adc r9d, 0x11c16b9
    *(bytes<0>*)<sym> = t474;

    // 0x141a63419: sub ecx, r8d
    *(bytes<0>*)<sym> = t475;

    // 0x141a6341c: sub ecx, eax
    *(bytes<0>*)<sym> = t476;

    // 0x141a63427: and edx, r10d
    *(bytes<0>*)<sym> = t477;

    // 0x141a6342a: and r9d, r10d
    *(bytes<0>*)<sym> = t478;

    // 0x141a6342d: and esi, 0x1ce
    *(bytes<0>*)<sym> = t479;

    // 0x141a63435: cmp edx, r9d
    *(bytes<0>*)<sym> = t480;

    // 0x141a6343b: add r8d, eax
    *(bytes<0>*)<sym> = t481;

    // 0x141a6343e: neg r8d
    *(bytes<0>*)<sym> = t482;

    // 0x141a63443: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t483;

    // 0x141a6344d: and edx, eax
    *(bytes<0>*)<sym> = t484;

    // 0x141a6344f: or edx, ecx
    *(bytes<0>*)<sym> = t485;

    // 0x141a63451: or edx, esi
    *(bytes<0>*)<sym> = t486;

    // 0x141a63453: cmp r9d, r15d
    *(bytes<0>*)<sym> = t487;

    // 0x141a63461: mov qword ptr [r10], rax
    *(uint64_t*)0x7fff001fee40 = v9285;

    // 0x141a63470: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t488;
    *(uint8_t*)0x7fff001fee4e = t489;
    *(uint8_t*)0x7fff001fee4d = t490;
    *(uint8_t*)0x7fff001fee4c = t491;
    *(uint8_t*)0x7fff001fee4b = t492;
    *(uint8_t*)0x7fff001fee4a = t493;
    *(uint8_t*)0x7fff001fee49 = t494;
    *(uint64_t*)0x7fff001fee48 = v9306;

    // 0x141a63474: sub r11d, edx
    *(bytes<0>*)<sym> = t495;

    // 0x141a63484: add r11d, 0xe7
    *(bytes<0>*)<sym> = t496;

    // 0x141a63505: mov qword ptr [r10 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t497;
    *(uint8_t*)0x7fff001fee76 = t498;
    *(uint8_t*)0x7fff001fee75 = t499;
    *(uint8_t*)0x7fff001fee74 = t500;
    *(uint8_t*)0x7fff001fee73 = t501;
    *(uint8_t*)0x7fff001fee72 = t502;
    *(uint8_t*)0x7fff001fee71 = t503;
    *(uint64_t*)0x7fff001fee70 = v9487;

    // 0x141a63539: mov qword ptr [r10 + 0x48], rdx
    *(uint64_t*)0x7fff001fee88 = v9544;

    // 0x141a6353d: mov qword ptr [r10 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t504;
    *(uint8_t*)0x7fff001fee96 = t505;
    *(uint8_t*)0x7fff001fee95 = t506;
    *(uint8_t*)0x7fff001fee94 = t507;
    *(uint8_t*)0x7fff001fee93 = t508;
    *(uint8_t*)0x7fff001fee92 = t509;
    *(uint8_t*)0x7fff001fee91 = t510;
    *(uint64_t*)0x7fff001fee90 = v9429;

    // 0x141a6356c: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t511;
    *(uint8_t*)0x7fff001fed86 = t512;
    *(uint8_t*)0x7fff001fed85 = t513;
    *(uint8_t*)0x7fff001fed84 = t514;
    *(uint8_t*)0x7fff001fed83 = t515;
    *(uint8_t*)0x7fff001fed82 = t516;
    *(uint8_t*)0x7fff001fed81 = t517;
    *(uint64_t*)0x7fff001fed80 = v9606;

    // 0x141a6357b: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t518;
    *(uint8_t*)0x7fff001fee2e = t519;
    *(uint8_t*)0x7fff001fee2d = t520;
    *(uint8_t*)0x7fff001fee2c = t521;
    *(uint8_t*)0x7fff001fee2b = t522;
    *(uint8_t*)0x7fff001fee2a = t523;
    *(uint8_t*)0x7fff001fee29 = t524;
    *(uint64_t*)0x7fff001fee28 = v9627;

    // 0x141a635fe: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t525;
    *(uint8_t*)0x7fff001fef2e = t526;
    *(uint8_t*)0x7fff001fef2d = t527;
    *(uint8_t*)0x7fff001fef2c = t528;
    *(uint8_t*)0x7fff001fef2b = t529;
    *(uint8_t*)0x7fff001fef2a = t530;
    *(uint8_t*)0x7fff001fef29 = t531;
    *(uint64_t*)0x7fff001fef28 = v9767;

    // 0x141a63659: mov qword ptr [r12 + 0xf0], r10
    *(uint64_t*)0x7fff001fef30 = v9892;

    // 0x141a63676: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t532;
    *(uint8_t*)0x7fff001fef96 = t533;
    *(uint8_t*)0x7fff001fef95 = t534;
    *(uint8_t*)0x7fff001fef94 = t535;
    *(uint8_t*)0x7fff001fef93 = t536;
    *(uint8_t*)0x7fff001fef92 = t537;
    *(uint8_t*)0x7fff001fef91 = t538;
    *(uint64_t*)0x7fff001fef90 = v9927;

    // 0x141a63699: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t539;
    *(uint8_t*)0x7fff001fef9e = t540;
    *(uint8_t*)0x7fff001fef9d = t541;
    *(uint8_t*)0x7fff001fef9c = t542;
    *(uint8_t*)0x7fff001fef9b = t543;
    *(uint8_t*)0x7fff001fef9a = t544;
    *(uint8_t*)0x7fff001fef99 = t545;
    *(uint64_t*)0x7fff001fef98 = v9964;

    // 0x141a636c0: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t546;
    *(uint8_t*)0x7fff001fefb6 = t547;
    *(uint8_t*)0x7fff001fefb5 = t548;
    *(uint8_t*)0x7fff001fefb4 = t549;
    *(uint8_t*)0x7fff001fefb3 = t550;
    *(uint8_t*)0x7fff001fefb2 = t551;
    *(uint8_t*)0x7fff001fefb1 = t552;
    *(uint64_t*)0x7fff001fefb0 = v10017;

    // 0x141a63717: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v10102;

    // 0x141a63733: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10131;

    // 0x14075ebb5: push rbp
    *(uint8_t*)0x7fff001fee37 = t553;
    *(uint8_t*)0x7fff001fee36 = t554;
    *(uint8_t*)0x7fff001fee35 = t555;
    *(uint8_t*)0x7fff001fee34 = t556;
    *(uint8_t*)0x7fff001fee33 = t557;
    *(uint8_t*)0x7fff001fee32 = t558;
    *(uint8_t*)0x7fff001fee31 = t559;
    *(uint64_t*)0x7fff001fee30 = v10236;

    // 0x14075ebd2: cmp r15, rax
    *(bytes<0>*)<sym> = 0x279ec674d2013a85;

    // 0x14075ebd9: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14075ebe9: cmp r15, rax
    *(bytes<0>*)<sym> = 0x279ec674d2013a86;

    // 0x14075ec33: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf9ca261e3e451ebf;

    // 0x14075ec36: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14075ec47: cmp r15, r10
    *(bytes<0>*)<sym> = 0xf9ca261e3e451ec0;

    // 0x14075ec81: cmp r15, r10
    *(bytes<0>*)<sym> = 0xcf186c8846c0269e;

    // 0x14075ec8f: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v10446;

    // 0x14075ecf7: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v10378;

    // 0x14075ed1e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v10444;

    // 0x14075ed2d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xac;
    *(uint8_t*)0x7fff001fedd6 = 0x5f;
    *(uint8_t*)0x7fff001fedd5 = 0xa9;
    *(uint8_t*)0x7fff001fedd4 = 0x80;
    *(uint8_t*)0x7fff001fedd3 = 0x82;
    *(uint8_t*)0x7fff001fedd2 = 0x3c;
    *(uint8_t*)0x7fff001fedd1 = 0x40;
    *(uint64_t*)0x7fff001fedd0 = v10631;

    // 0x14075ed3a: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t560;
    *(uint8_t*)0x7fff001fed66 = t561;
    *(uint8_t*)0x7fff001fed65 = t562;
    *(uint8_t*)0x7fff001fed64 = t563;
    *(uint8_t*)0x7fff001fed63 = t564;
    *(uint8_t*)0x7fff001fed62 = t565;
    *(uint8_t*)0x7fff001fed61 = t566;
    *(uint64_t*)0x7fff001fed60 = v10648;

    // 0x14075ed46: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t567;
    *(uint8_t*)0x7fff001fed56 = t568;
    *(uint8_t*)0x7fff001fed55 = t569;
    *(uint8_t*)0x7fff001fed54 = t570;
    *(uint8_t*)0x7fff001fed53 = t571;
    *(uint8_t*)0x7fff001fed52 = t572;
    *(uint8_t*)0x7fff001fed51 = t573;
    *(uint64_t*)0x7fff001fed50 = v10661;

    // 0x14075ed52: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v10674;

    // 0x14075ed5b: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t574;
    *(uint8_t*)0x7fff001fed5e = t575;
    *(uint8_t*)0x7fff001fed5d = t576;
    *(uint8_t*)0x7fff001fed5c = t577;
    *(uint8_t*)0x7fff001fed5b = t578;
    *(uint8_t*)0x7fff001fed5a = t579;
    *(uint8_t*)0x7fff001fed59 = t580;
    *(uint64_t*)0x7fff001fed58 = v10687;

    // 0x14075ed6a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t581;
    *(uint8_t*)0x7fff001fedee = t582;
    *(uint8_t*)0x7fff001feded = t583;
    *(uint8_t*)0x7fff001fedec = t584;
    *(uint8_t*)0x7fff001fedeb = t585;
    *(uint8_t*)0x7fff001fedea = t586;
    *(uint8_t*)0x7fff001fede9 = t587;
    *(uint64_t*)0x7fff001fede8 = v10700;

    // 0x14075ed7e: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t588;
    *(uint8_t*)0x7fff001fed4e = t589;
    *(uint8_t*)0x7fff001fed4d = t590;
    *(uint8_t*)0x7fff001fed4c = t591;
    *(uint8_t*)0x7fff001fed4b = t592;
    *(uint8_t*)0x7fff001fed4a = t593;
    *(uint8_t*)0x7fff001fed49 = t594;
    *(uint64_t*)0x7fff001fed48 = v10715;

    // 0x14075ed8d: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t595;
    *(uint8_t*)0x7fff001fed46 = t596;
    *(uint8_t*)0x7fff001fed45 = t597;
    *(uint8_t*)0x7fff001fed44 = t598;
    *(uint8_t*)0x7fff001fed43 = t599;
    *(uint8_t*)0x7fff001fed42 = t600;
    *(uint8_t*)0x7fff001fed41 = t601;
    *(uint64_t*)0x7fff001fed40 = v10728;

    // 0x14075ed9c: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t602;
    *(uint8_t*)0x7fff001fed3e = t603;
    *(uint8_t*)0x7fff001fed3d = t604;
    *(uint8_t*)0x7fff001fed3c = t605;
    *(uint8_t*)0x7fff001fed3b = t606;
    *(uint8_t*)0x7fff001fed3a = t607;
    *(uint8_t*)0x7fff001fed39 = t608;
    *(uint64_t*)0x7fff001fed38 = v10741;

    // 0x14075eda3: mov qword ptr [r9 + rsi], rbx
    *(uint64_t*)0x7fff001ff0f0 = v10623;

    // 0x14075ee08: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v10874;

    // 0x14075ee36: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v10934;

    // 0x14075ee64: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v10994;

    // 0x14075ee92: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x7c;
    *(uint8_t*)0x7fff001fed6e = 0x7e;
    *(uint8_t*)0x7fff001fed6d = 0x5c;
    *(uint8_t*)0x7fff001fed6c = 0x43;
    *(uint8_t*)0x7fff001fed6b = 0x9e;
    *(uint8_t*)0x7fff001fed6a = 0x1;
    *(uint8_t*)0x7fff001fed69 = 0x88;
    *(uint64_t*)0x7fff001fed68 = v11054;

    // 0x14075eee8: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xff;
    *(uint8_t*)0x7fff001fed76 = 0x4a;
    *(uint8_t*)0x7fff001fed75 = 0x5a;
    *(uint8_t*)0x7fff001fed74 = 0xb8;
    *(uint8_t*)0x7fff001fed73 = 0x76;
    *(uint8_t*)0x7fff001fed72 = 0x3;
    *(uint8_t*)0x7fff001fed71 = 0xc7;
    *(uint64_t*)0x7fff001fed70 = v11154;

    // 0x14075efe8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc5a1a95403190f2d;

    // 0x14075f09a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x62;
    *(uint8_t*)0x7fff001fed9e = 0x48;
    *(uint8_t*)0x7fff001fed9d = 0x88;
    *(uint8_t*)0x7fff001fed9c = 0x64;
    *(uint8_t*)0x7fff001fed9b = 0x97;
    *(uint8_t*)0x7fff001fed9a = 0x62;
    *(uint8_t*)0x7fff001fed99 = 0x51;
    *(uint64_t*)0x7fff001fed98 = v11640;

    // 0x14075f0b8: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x36;
    *(uint8_t*)0x7fff001feda6 = 0xe7;
    *(uint8_t*)0x7fff001feda5 = 0x2e;
    *(uint8_t*)0x7fff001feda4 = 0x85;
    *(uint8_t*)0x7fff001feda3 = 0x9;
    *(uint8_t*)0x7fff001feda2 = 0x7d;
    *(uint8_t*)0x7fff001feda1 = 0xd3;
    *(uint64_t*)0x7fff001feda0 = v11680;

    // 0x14075f0c4: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11700;

    // 0x14075f0ef: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11470;

    // 0x14075f12a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x53;
    *(uint8_t*)0x7fff001fedb6 = 0xd8;
    *(uint8_t*)0x7fff001fedb5 = 0x8f;
    *(uint8_t*)0x7fff001fedb4 = 0x20;
    *(uint8_t*)0x7fff001fedb3 = 0x5;
    *(uint8_t*)0x7fff001fedb2 = 0x97;
    *(uint8_t*)0x7fff001fedb1 = 0x16;
    *(uint64_t*)0x7fff001fedb0 = v11821;

    // 0x14075f13f: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11845;

    // 0x14075f175: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x59;
    *(uint8_t*)0x7fff001fed7e = 0x3b;
    *(uint8_t*)0x7fff001fed7d = 0xad;
    *(uint8_t*)0x7fff001fed7c = 0x36;
    *(uint8_t*)0x7fff001fed7b = 0x8c;
    *(uint8_t*)0x7fff001fed7a = 0xc7;
    *(uint8_t*)0x7fff001fed79 = 0x5;
    *(uint64_t*)0x7fff001fed78 = v11916;

    // 0x14075f245: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x72;
    *(uint8_t*)0x7fff001fedde = 0x2e;
    *(uint8_t*)0x7fff001feddd = 0xdf;
    *(uint8_t*)0x7fff001feddc = 0xb6;
    *(uint8_t*)0x7fff001feddb = 0x2b;
    *(uint8_t*)0x7fff001fedda = 0xdf;
    *(uint8_t*)0x7fff001fedd9 = 0x11;
    *(uint64_t*)0x7fff001fedd8 = v10263;

    // 0x14075f24e: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x7e;

    // 0x14075f26a: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12208;

    // 0x14075f2b6: cmp r10, rax
    *(bytes<0>*)<sym> = t609;

    // 0x14075f2c9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12315;

    // 0x14075f2fc: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11487;

    // 0x14075f310: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xac;
    *(uint8_t*)0x7fff001fedbe = 0x5f;
    *(uint8_t*)0x7fff001fedbd = 0xa9;
    *(uint8_t*)0x7fff001fedbc = 0x80;
    *(uint8_t*)0x7fff001fedbb = 0x82;
    *(uint8_t*)0x7fff001fedba = 0x3c;
    *(uint8_t*)0x7fff001fedb9 = 0x40;
    *(uint64_t*)0x7fff001fedb8 = v12424;

    // 0x14075f371: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v9495;

    // 0x14075f3f8: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12708;

    // 0x14075f447: cmp r15, rcx
    *(bytes<0>*)<sym> = t610;

    // 0x14075f47b: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12870;

    // 0x14075f4a9: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x7c;
    *(uint8_t*)0x7fff001fee26 = 0x3d;
    *(uint8_t*)0x7fff001fee25 = 0x2d;
    *(uint8_t*)0x7fff001fee24 = 0x5c;
    *(uint8_t*)0x7fff001fee23 = 0x64;
    *(uint8_t*)0x7fff001fee22 = 0xa8;
    *(uint8_t*)0x7fff001fee21 = 0xc5;
    *(uint64_t*)0x7fff001fee20 = v12952;

    // 0x14075f4ad: mov eax, r13d
    *(bytes<0>*)<sym> = t611;

    // 0x14075f4b0: and eax, 0x1790b8a
    *(bytes<0>*)<sym> = t612;

    // 0x14075f4b5: add eax, eax
    *(bytes<0>*)<sym> = t613;

    // 0x14075f4bc: lea ebx, [rdi + r13]
    *(bytes<0>*)<sym> = t614;

    // 0x14075f4c5: and ebx, esi
    *(bytes<0>*)<sym> = t615;

    // 0x14075f4c7: neg eax
    *(bytes<0>*)<sym> = t616;

    // 0x14075f4c9: add eax, r13d
    *(bytes<0>*)<sym> = t617;

    // 0x14075f4cc: add eax, 0x11790b8a
    *(bytes<0>*)<sym> = t618;

    // 0x14075f4d1: and eax, esi
    *(bytes<0>*)<sym> = t619;

    // 0x14075f4e1: and r9d, 0xdc876db
    *(bytes<0>*)<sym> = t620;

    // 0x14075f4ea: cmp ebx, edi
    *(bytes<0>*)<sym> = t621;

    // 0x14075f4f2: cmp eax, ebx
    *(bytes<0>*)<sym> = t622;

    // 0x14075f4f8: add r11d, ecx
    *(bytes<0>*)<sym> = t623;

    // 0x14075f501: lea ebx, [r11 + r15]
    *(bytes<0>*)<sym> = t624;

    // 0x14075f507: and edi, esi
    *(bytes<0>*)<sym> = t625;

    // 0x14075f509: sub ebx, r9d
    *(bytes<0>*)<sym> = t626;

    // 0x14075f50c: sub ebx, r8d
    *(bytes<0>*)<sym> = t627;

    // 0x14075f50f: and esi, ebx
    *(bytes<0>*)<sym> = t628;

    // 0x14075f527: cmp edi, r15d
    *(bytes<0>*)<sym> = t629;

    // 0x14075f52e: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = t630;

    // 0x14075f53f: add r9d, r8d
    *(bytes<0>*)<sym> = t631;

    // 0x14075f542: neg r9d
    *(bytes<0>*)<sym> = t632;

    // 0x14075f545: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = t633;

    // 0x14075f553: cmp esi, edi
    *(bytes<0>*)<sym> = t634;

    // 0x14075f567: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v13267;

    // 0x14075f57d: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13284;

    // 0x14075f597: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13303;

    // 0x14075f5b6: movzx eax, cl
    *(bytes<0>*)<sym> = t635;
    *(bytes<0>*)<sym> = t636;

    // 0x14075f628: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x60;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x4;
    *(uint64_t*)0x7fff001fedf8 = v13506;

    // 0x14075f66c: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0x7c;
    *(uint8_t*)0x7fff001fee46 = 0x3d;
    *(uint8_t*)0x7fff001fee45 = 0x2d;
    *(uint8_t*)0x7fff001fee44 = 0x5c;
    *(uint8_t*)0x7fff001fee43 = 0x64;
    *(uint8_t*)0x7fff001fee42 = 0xa8;
    *(uint8_t*)0x7fff001fee41 = 0xc5;
    *(uint64_t*)0x7fff001fee40 = v13555;

    // 0x14075f670: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t637;
    *(uint8_t*)0x7fff001fee4e = t638;
    *(uint8_t*)0x7fff001fee4d = t639;
    *(uint8_t*)0x7fff001fee4c = t640;
    *(uint8_t*)0x7fff001fee4b = t641;
    *(uint8_t*)0x7fff001fee4a = t642;
    *(uint8_t*)0x7fff001fee49 = t643;
    *(uint64_t*)0x7fff001fee48 = v13463;

    // 0x14075f675: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t644;
    *(uint8_t*)0x7fff001fee76 = t645;
    *(uint8_t*)0x7fff001fee75 = t646;
    *(uint8_t*)0x7fff001fee74 = t647;
    *(uint8_t*)0x7fff001fee73 = t648;
    *(uint8_t*)0x7fff001fee72 = t649;
    *(uint8_t*)0x7fff001fee71 = t650;
    *(uint64_t*)0x7fff001fee70 = v13489;

    // 0x14075f6df: mov qword ptr [r12 + 0x48], r8
    *(uint64_t*)0x7fff001fee88 = v13678;

    // 0x14075f6f1: mov qword ptr [r12 + 0x50], r8
    *(uint64_t*)0x7fff001fee90 = v13711;

    // 0x14075f708: mov qword ptr [r12 + 0x88], rsi
    *(uint64_t*)0x7fff001feec8 = v13746;

    // 0x14075f728: mov qword ptr [r12 + 0x150], rsi
    *(uint64_t*)0x7fff001fef90 = v13781;

    // 0x14075f748: mov qword ptr [r12 + 0x158], rsi
    *(uint64_t*)0x7fff001fef98 = v13818;

    // 0x14075f78d: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t651;
    *(uint8_t*)0x7fff001fefb6 = t652;
    *(uint8_t*)0x7fff001fefb5 = t653;
    *(uint8_t*)0x7fff001fefb4 = t654;
    *(uint8_t*)0x7fff001fefb3 = t655;
    *(uint8_t*)0x7fff001fefb2 = t656;
    *(uint8_t*)0x7fff001fefb1 = t657;
    *(uint64_t*)0x7fff001fefb0 = v13894;

    // 0x14075f7d9: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v13985;

    // 0x14075f7fb: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v14015;

    // 0x14075f83e: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v14080;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v14233;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x0;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint128_t*)0x7fff001ff0e8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t658;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0e7 = v2644;
    *(uint8_t*)0x7fff001ff0e6 = v2645;
    *(uint8_t*)0x7fff001ff0e5 = v2646;
    *(uint8_t*)0x7fff001ff0e4 = v2647;
    *(uint8_t*)0x7fff001ff0e3 = v2648;
    *(uint8_t*)0x7fff001ff0e2 = v2649;
    *(uint8_t*)0x7fff001ff0e1 = v2650;
    *(uint8_t*)0x7fff001ff0e0 = v2651;
    *(uint8_t*)0x7fff001ff0df = v13903;
    *(uint8_t*)0x7fff001ff0de = v13904;
    *(uint8_t*)0x7fff001ff0dd = v13905;
    *(uint8_t*)0x7fff001ff0dc = v13906;
    *(uint8_t*)0x7fff001ff0db = v13907;
    *(uint8_t*)0x7fff001ff0da = v13908;
    *(uint8_t*)0x7fff001ff0d9 = v13909;
    *(uint128_t*)0x7fff001ff0d8 = v14319;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint8_t*)0x7fff001ff0d0 = 0x0;
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint8_t*)0x7fff001ff0c0 = 0x0;
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t659;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff097 = v2535;
    *(uint8_t*)0x7fff001ff096 = v2536;
    *(uint8_t*)0x7fff001ff095 = v2537;
    *(uint8_t*)0x7fff001ff094 = v2538;
    *(uint8_t*)0x7fff001ff093 = v2539;
    *(uint8_t*)0x7fff001ff092 = v2540;
    *(uint8_t*)0x7fff001ff091 = v2541;
    *(uint8_t*)0x7fff001ff090 = v2542;
    *(uint8_t*)0x7fff001ff08f = v2524;
    *(uint8_t*)0x7fff001ff08e = v2525;
    *(uint8_t*)0x7fff001ff08d = v2526;
    *(uint8_t*)0x7fff001ff08c = v2527;
    *(uint8_t*)0x7fff001ff08b = v2528;
    *(uint8_t*)0x7fff001ff08a = v2529;
    *(uint8_t*)0x7fff001ff089 = v2530;
    *(uint128_t*)0x7fff001ff088 = v14470;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t660;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff077 = v2494;
    *(uint8_t*)0x7fff001ff076 = v2495;
    *(uint8_t*)0x7fff001ff075 = v2496;
    *(uint8_t*)0x7fff001ff074 = v2497;
    *(uint8_t*)0x7fff001ff073 = v2498;
    *(uint8_t*)0x7fff001ff072 = v2499;
    *(uint8_t*)0x7fff001ff071 = v2500;
    *(uint8_t*)0x7fff001ff070 = v2501;
    *(uint8_t*)0x7fff001ff06f = v2483;
    *(uint8_t*)0x7fff001ff06e = v2484;
    *(uint8_t*)0x7fff001ff06d = v2485;
    *(uint8_t*)0x7fff001ff06c = v2486;
    *(uint8_t*)0x7fff001ff06b = v2487;
    *(uint8_t*)0x7fff001ff06a = v2488;
    *(uint8_t*)0x7fff001ff069 = v2489;
    *(uint128_t*)0x7fff001ff068 = v14531;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t661;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v2472;
    *(uint8_t*)0x7fff001ff066 = v2473;
    *(uint8_t*)0x7fff001ff065 = v2474;
    *(uint8_t*)0x7fff001ff064 = v2475;
    *(uint8_t*)0x7fff001ff063 = v2476;
    *(uint8_t*)0x7fff001ff062 = v2477;
    *(uint8_t*)0x7fff001ff061 = v2478;
    *(uint8_t*)0x7fff001ff060 = v2479;
    *(uint8_t*)0x7fff001ff05f = v9901;
    *(uint8_t*)0x7fff001ff05e = v9902;
    *(uint8_t*)0x7fff001ff05d = v9903;
    *(uint8_t*)0x7fff001ff05c = v9904;
    *(uint8_t*)0x7fff001ff05b = v9905;
    *(uint8_t*)0x7fff001ff05a = v9906;
    *(uint8_t*)0x7fff001ff059 = v9907;
    *(uint128_t*)0x7fff001ff058 = v14562;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t662;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff057 = v9776;
    *(uint8_t*)0x7fff001ff056 = v9777;
    *(uint8_t*)0x7fff001ff055 = v9778;
    *(uint8_t*)0x7fff001ff054 = v9779;
    *(uint8_t*)0x7fff001ff053 = v9780;
    *(uint8_t*)0x7fff001ff052 = v9781;
    *(uint8_t*)0x7fff001ff051 = v9782;
    *(uint8_t*)0x7fff001ff04f = v2431;
    *(uint8_t*)0x7fff001ff04e = v2432;
    *(uint8_t*)0x7fff001ff04d = v2433;
    *(uint8_t*)0x7fff001ff04c = v2434;
    *(uint8_t*)0x7fff001ff04b = v2435;
    *(uint8_t*)0x7fff001ff04a = v2436;
    *(uint8_t*)0x7fff001ff049 = v2437;
    *(uint128_t*)0x7fff001ff048 = v14593;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x1;
    *(uint8_t*)0x7fff001ff02b = 0x40;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x3d;
    *(uint128_t*)0x7fff001ff028 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x7f;
    *(uint8_t*)0x7fff001ff014 = 0xff;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x1f;
    *(uint8_t*)0x7fff001ff011 = 0xf0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x2;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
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
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t663;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2143;
    *(uint8_t*)0x7fff001fefa6 = v2144;
    *(uint8_t*)0x7fff001fefa5 = v2145;
    *(uint8_t*)0x7fff001fefa4 = v2146;
    *(uint8_t*)0x7fff001fefa3 = v2147;
    *(uint8_t*)0x7fff001fefa2 = v2148;
    *(uint8_t*)0x7fff001fefa1 = v2149;
    *(uint8_t*)0x7fff001fef9f = v13580;
    *(uint8_t*)0x7fff001fef9e = v13581;
    *(uint8_t*)0x7fff001fef9d = v13582;
    *(uint8_t*)0x7fff001fef9c = v13583;
    *(uint8_t*)0x7fff001fef9b = v13584;
    *(uint8_t*)0x7fff001fef9a = v13585;
    *(uint8_t*)0x7fff001fef99 = v13586;
    *(uint128_t*)0x7fff001fef98 = v14924;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t664;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v13569;
    *(uint8_t*)0x7fff001fef76 = v13570;
    *(uint8_t*)0x7fff001fef75 = v13571;
    *(uint8_t*)0x7fff001fef74 = v13572;
    *(uint8_t*)0x7fff001fef73 = v13573;
    *(uint8_t*)0x7fff001fef72 = v13574;
    *(uint8_t*)0x7fff001fef71 = v13575;
    *(uint8_t*)0x7fff001fef6f = v13558;
    *(uint8_t*)0x7fff001fef6e = v13559;
    *(uint8_t*)0x7fff001fef6d = v13560;
    *(uint8_t*)0x7fff001fef6c = v13561;
    *(uint8_t*)0x7fff001fef6b = v13562;
    *(uint8_t*)0x7fff001fef6a = v13563;
    *(uint8_t*)0x7fff001fef69 = v13564;
    *(uint128_t*)0x7fff001fef68 = v15015;

    // 0x141958aa2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fef68 = v15070;

    // 0x141958ab3: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff10f = 0x5f;
    *(uint8_t*)0x7fff001ff10e = 0x9a;
    *(uint8_t*)0x7fff001ff10d = 0x5a;
    *(uint8_t*)0x7fff001ff10c = 0x19;
    *(uint8_t*)0x7fff001ff10b = 0xe0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x19;
    *(uint64_t*)0x7fff001ff108 = v15091;

    // 0x142219892: push rbp
    *(uint8_t*)0x7fff001fef57 = t665;
    *(uint8_t*)0x7fff001fef56 = t666;
    *(uint8_t*)0x7fff001fef55 = t667;
    *(uint8_t*)0x7fff001fef54 = t668;
    *(uint8_t*)0x7fff001fef53 = t669;
    *(uint8_t*)0x7fff001fef52 = t670;
    *(uint8_t*)0x7fff001fef51 = t671;
    *(uint64_t*)0x7fff001fef50 = v14229;

    // 0x1422198af: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf6bd4f7b81259ea7;

    // 0x1422198b2: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fef4f = 0x1;

    // 0x1422198c2: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf6bd4f7b81259ea8;

    // 0x1422198d0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xf0;
    *(uint64_t*)0x7fff001fee70 = v15187;

    // 0x142219912: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb1752dbf7fd3c429;

    // 0x142219915: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fef4d = 0x1;

    // 0x142219925: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xb1752dbf7fd3c42a;

    // 0x142219952: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fef30 = v15323;

    // 0x142219963: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x9b2cac9299bd9954;

    // 0x1422199e3: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x1;
    *(uint8_t*)0x7fff001fee6b = 0x40;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x3d;
    *(uint64_t*)0x7fff001fee68 = v15473;

    // 0x142219a0c: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fef40 = v15359;

    // 0x142219a13: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fef38 = v15531;

    // 0x142219afb: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v15803;

    // 0x142219b42: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd50f5b678116fa26;

    // 0x142219c57: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v16208;

    // 0x142219c6a: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fef4e = 0x1;

    // 0x142219c73: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v16240;

    // 0x142219ca6: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fee7f = 0x40;
    *(uint8_t*)0x7fff001fee7e = 0x16;
    *(uint8_t*)0x7fff001fee7d = 0xb9;
    *(uint8_t*)0x7fff001fee7c = 0x5a;
    *(uint8_t*)0x7fff001fee7b = 0xd3;
    *(uint8_t*)0x7fff001fee7a = 0x5c;
    *(uint8_t*)0x7fff001fee79 = 0x67;
    *(uint64_t*)0x7fff001fee78 = v16311;

    // 0x142219cc6: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x7f;
    *(uint8_t*)0x7fff001fef0c = 0xff;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x1f;
    *(uint8_t*)0x7fff001fef09 = 0xef;
    *(uint64_t*)0x7fff001fef08 = v15047;

    // 0x142219d69: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fee97 = 0xe2;
    *(uint8_t*)0x7fff001fee96 = 0x90;
    *(uint8_t*)0x7fff001fee95 = 0x2d;
    *(uint8_t*)0x7fff001fee94 = 0xcc;
    *(uint8_t*)0x7fff001fee93 = 0x75;
    *(uint8_t*)0x7fff001fee92 = 0x74;
    *(uint8_t*)0x7fff001fee91 = 0x30;
    *(uint64_t*)0x7fff001fee90 = v16535;

    // 0x142219d87: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fee9f = 0x32;
    *(uint8_t*)0x7fff001fee9e = 0x3d;
    *(uint8_t*)0x7fff001fee9d = 0xb4;
    *(uint8_t*)0x7fff001fee9c = 0x9;
    *(uint8_t*)0x7fff001fee9b = 0x36;
    *(uint8_t*)0x7fff001fee9a = 0x78;
    *(uint8_t*)0x7fff001fee99 = 0xc8;
    *(uint64_t*)0x7fff001fee98 = v16575;

    // 0x142219da3: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v16612;

    // 0x142219df2: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001feeb7 = 0x72;
    *(uint8_t*)0x7fff001feeb6 = 0xc9;
    *(uint8_t*)0x7fff001feeb5 = 0xba;
    *(uint8_t*)0x7fff001feeb4 = 0xa6;
    *(uint8_t*)0x7fff001feeb3 = 0x23;
    *(uint8_t*)0x7fff001feeb2 = 0x54;
    *(uint8_t*)0x7fff001feeb1 = 0x22;
    *(uint64_t*)0x7fff001feeb0 = v16707;

    // 0x142219e09: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v16731;

    // 0x142219e39: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fee8f = 0x37;
    *(uint8_t*)0x7fff001fee8e = 0xdf;
    *(uint8_t*)0x7fff001fee8d = 0x81;
    *(uint8_t*)0x7fff001fee8c = 0x47;
    *(uint8_t*)0x7fff001fee8b = 0x42;
    *(uint8_t*)0x7fff001fee8a = 0xd0;
    *(uint8_t*)0x7fff001fee89 = 0xfa;
    *(uint64_t*)0x7fff001fee88 = v16800;

    // 0x142219f41: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001feecf = 0x5f;
    *(uint8_t*)0x7fff001feece = 0x9a;
    *(uint8_t*)0x7fff001feecd = 0x5a;
    *(uint8_t*)0x7fff001feecc = 0x19;
    *(uint8_t*)0x7fff001feecb = 0xe0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x19;
    *(uint64_t*)0x7fff001feec8 = v15152;

    // 0x142219f70: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v17162;

    // 0x142219faa: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v17235;

    // 0x142219fb8: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001feea7 = 0x38;
    *(uint8_t*)0x7fff001feea6 = 0x68;
    *(uint8_t*)0x7fff001feea5 = 0x17;
    *(uint8_t*)0x7fff001feea4 = 0xea;
    *(uint8_t*)0x7fff001feea3 = 0xeb;
    *(uint8_t*)0x7fff001feea2 = 0xbb;
    *(uint8_t*)0x7fff001feea1 = 0xf8;
    *(uint64_t*)0x7fff001feea0 = v17264;

    // 0x142219fe2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001feeaf = 0x28;
    *(uint8_t*)0x7fff001feeae = 0x56;
    *(uint8_t*)0x7fff001feead = 0x59;
    *(uint8_t*)0x7fff001feeac = 0xfa;
    *(uint8_t*)0x7fff001feeab = 0xbb;
    *(uint8_t*)0x7fff001feeaa = 0x1d;
    *(uint8_t*)0x7fff001feea9 = 0x9d;
    *(uint64_t*)0x7fff001feea8 = v17328;

    // 0x14221a003: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001feef7 = 0xde;
    *(uint8_t*)0x7fff001feef6 = 0x89;
    *(uint8_t*)0x7fff001feef5 = 0x7e;
    *(uint8_t*)0x7fff001feef4 = 0xb3;
    *(uint8_t*)0x7fff001feef3 = 0x3b;
    *(uint8_t*)0x7fff001feef2 = 0xd2;
    *(uint8_t*)0x7fff001feef1 = 0x1;
    *(uint64_t*)0x7fff001feef0 = v17371;

    // 0x14221a053: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14221a062: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001feedf = t672;
    *(uint8_t*)0x7fff001feede = t673;
    *(uint8_t*)0x7fff001feedd = t674;
    *(uint8_t*)0x7fff001feedc = t675;
    *(uint8_t*)0x7fff001feedb = t676;
    *(uint8_t*)0x7fff001feeda = t677;
    *(uint8_t*)0x7fff001feed9 = t678;
    *(uint64_t*)0x7fff001feed8 = v17507;

    // 0x14221a06a: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v17520;

    // 0x14221a078: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fef47 = t679;
    *(uint8_t*)0x7fff001fef46 = t680;
    *(uint8_t*)0x7fff001fef45 = t681;
    *(uint8_t*)0x7fff001fef44 = t682;
    *(uint8_t*)0x7fff001fef43 = t683;
    *(uint8_t*)0x7fff001fef42 = t684;
    *(uint8_t*)0x7fff001fef41 = t685;
    *(uint64_t*)0x7fff001fef40 = v17533;

    // 0x14221a083: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feeff = t686;
    *(uint8_t*)0x7fff001feefe = t687;
    *(uint8_t*)0x7fff001feefd = t688;
    *(uint8_t*)0x7fff001feefc = t689;
    *(uint8_t*)0x7fff001feefb = t690;
    *(uint8_t*)0x7fff001feefa = t691;
    *(uint8_t*)0x7fff001feef9 = t692;
    *(uint64_t*)0x7fff001feef8 = v17546;

    // 0x14221a08e: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001feebf = t693;
    *(uint8_t*)0x7fff001feebe = t694;
    *(uint8_t*)0x7fff001feebd = t695;
    *(uint8_t*)0x7fff001feebc = t696;
    *(uint8_t*)0x7fff001feebb = t697;
    *(uint8_t*)0x7fff001feeba = t698;
    *(uint8_t*)0x7fff001feeb9 = t699;
    *(uint64_t*)0x7fff001feeb8 = v17559;

    // 0x14221a09c: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint64_t*)0x7fff001fef00 = v17572;

    // 0x14221a0af: mov qword ptr [r10 + r8], r9
    *(uint8_t*)0x7fff001fee67 = 0x1d;
    *(uint8_t*)0x7fff001fee66 = 0x50;
    *(uint8_t*)0x7fff001fee65 = 0xee;
    *(uint8_t*)0x7fff001fee64 = 0x7a;
    *(uint8_t*)0x7fff001fee63 = 0x27;
    *(uint8_t*)0x7fff001fee62 = 0x95;
    *(uint8_t*)0x7fff001fee61 = 0x2a;
    *(uint64_t*)0x7fff001fee60 = v17587;

    // 0x14221a0b3: cmp r12d, esi
    *(bytes<0>*)<sym> = 0x344918;

    // 0x14221a0d4: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v17472;

    // 0x14221a0f2: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14221a101: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14221a10e: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x39abaf;

    // 0x14221a140: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v17848;

    // 0x14221a15c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v17886;

    // 0x14221a248: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fef47 = t700;
    *(uint8_t*)0x7fff001fef46 = t701;
    *(uint8_t*)0x7fff001fef45 = t702;
    *(uint8_t*)0x7fff001fef44 = t703;
    *(uint8_t*)0x7fff001fef43 = t704;
    *(uint8_t*)0x7fff001fef42 = t705;
    *(uint8_t*)0x7fff001fef41 = t706;
    *(uint64_t*)0x7fff001fef40 = v18190;

    // 0x14221a2c6: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14221a2d9: cmp rsi, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x14221a2e4: mov qword ptr [rsi], r12
    *(uint8_t*)0x7fff001fef6f = 0xde;
    *(uint8_t*)0x7fff001fef6e = 0x89;
    *(uint8_t*)0x7fff001fef6d = 0x7e;
    *(uint8_t*)0x7fff001fef6c = 0xb3;
    *(uint8_t*)0x7fff001fef6b = 0x3b;
    *(uint8_t*)0x7fff001fef6a = 0xd2;
    *(uint8_t*)0x7fff001fef69 = 0x1;
    *(uint64_t*)0x7fff001fef68 = v18380;

    // 0x14221a2e7: mov qword ptr [rsi + 8], r13
    *(uint8_t*)0x7fff001fef77 = t707;
    *(uint8_t*)0x7fff001fef76 = t708;
    *(uint8_t*)0x7fff001fef75 = t709;
    *(uint8_t*)0x7fff001fef74 = t710;
    *(uint8_t*)0x7fff001fef73 = t711;
    *(uint8_t*)0x7fff001fef72 = t712;
    *(uint8_t*)0x7fff001fef71 = t713;
    *(uint64_t*)0x7fff001fef70 = v18019;

    // 0x14221a2eb: mov qword ptr [rsi + 0x30], r8
    *(uint8_t*)0x7fff001fef9f = t714;
    *(uint8_t*)0x7fff001fef9e = t715;
    *(uint8_t*)0x7fff001fef9d = t716;
    *(uint8_t*)0x7fff001fef9c = t717;
    *(uint8_t*)0x7fff001fef9b = t718;
    *(uint8_t*)0x7fff001fef9a = t719;
    *(uint8_t*)0x7fff001fef99 = t720;
    *(uint64_t*)0x7fff001fef98 = v18108;

    // 0x14221a2ef: mov qword ptr [rsi + 0x48], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v18311;

    // 0x14221a2f7: mov qword ptr [rsi + 0xe8], rcx
    *(uint8_t*)0x7fff001ff057 = t721;
    *(uint8_t*)0x7fff001ff056 = t722;
    *(uint8_t*)0x7fff001ff055 = t723;
    *(uint8_t*)0x7fff001ff054 = t724;
    *(uint8_t*)0x7fff001ff053 = t725;
    *(uint8_t*)0x7fff001ff052 = t726;
    *(uint8_t*)0x7fff001ff051 = t727;
    *(uint64_t*)0x7fff001ff050 = v18426;

    // 0x14221a33c: mov qword ptr [rsi + 0x100], rax
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint64_t*)0x7fff001ff068 = v18533;

    // 0x14221a38e: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001ff0df = t728;
    *(uint8_t*)0x7fff001ff0de = t729;
    *(uint8_t*)0x7fff001ff0dd = t730;
    *(uint8_t*)0x7fff001ff0dc = t731;
    *(uint8_t*)0x7fff001ff0db = t732;
    *(uint8_t*)0x7fff001ff0da = t733;
    *(uint8_t*)0x7fff001ff0d9 = t734;
    *(uint64_t*)0x7fff001ff0d8 = v18672;

    // 0x14221a3f6: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001ff107 = 0x13;
    *(uint8_t*)0x7fff001ff106 = 0x23;
    *(uint8_t*)0x7fff001ff105 = 0xe9;
    *(uint8_t*)0x7fff001ff104 = 0x1;
    *(uint8_t*)0x7fff001ff103 = 0x33;
    *(uint8_t*)0x7fff001ff102 = 0x52;
    *(uint8_t*)0x7fff001ff101 = 0x23;
    *(uint64_t*)0x7fff001ff100 = v18779;

    // 0x1403bfbac: call 0x14038d18e
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x1;
    *(uint8_t*)0x7fff001fef63 = 0x40;
    *(uint8_t*)0x7fff001fef62 = 0x3b;
    *(uint8_t*)0x7fff001fef61 = 0xfb;
    *(uint64_t*)0x7fff001fef60 = 0x1403bfbb1;
```
