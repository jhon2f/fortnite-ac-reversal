# Devirtualized pseudocode — chain driver_1403c55be

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c55be` |
| seed | `0x6dfd016c862021b1` |
| insns_emulated | `2975` |
| expected_insns | `2914` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403a3d5f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2633 |
| raw mem_writes | 2858 |
| stmts after lifting | 5491 |
| constant-only writes before fold | 3402 |
| constant-only writes after fold  | 3402 |
| byte-stores coalesced | 279 |
| stmts killed by DCE | 2213 |
| CSE duplicate RHS avoided | 43 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff1c0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3968 ^ v3966)
    t2 = (v3970 * v3966)
    t3 = (v3981 >> 0x3c)
    t4 = (v3990 >> 0x20)
    t5 = (v3992 >> (zext<64>(extract<7:0>(v3983)) & 0x3f))
    t6 = (v4008 ^ v4006)
    t7 = (v4010 * v4006)
    t8 = (v4021 >> 0x3c)
    t9 = (v4030 >> 0x20)
   t10 = (v4032 >> (zext<64>(extract<7:0>(v4023)) & 0x3f))
   t11 = (v3999 ^ v3977)
   t12 = (v4046 * v3966)
   t13 = (v4039 ^ v4017)
   t14 = (v4057 * v4006)
   t15 = (v4064 ^ v4053)
   t16 = (v4075 ^ v4068)
   t17 = (v4086 ^ v4084)
   t18 = (v4099 * v4084)
   t19 = (v4110 >> 0x3c)
   t20 = (v4119 >> 0x20)
   t21 = (v4121 >> (zext<64>(extract<7:0>(v4112)) & 0x3f))
   t22 = (v4128 ^ v4106)
   t23 = (v4135 * v4084)
   t24 = (v4142 ^ v4053)
   t25 = (v4153 ^ v4146)
   t26 = (v4155 | v4077)
   t27 = concat(extract<63:8>(v4068), ((v4178 == 1) ? 0x1 : 0x0))
   t28 = (v4184 ^ v4182)
   t29 = (v4186 * v4182)
   t30 = (v4197 >> 0x3c)
   t31 = (v4206 >> 0x20)
   t32 = (v4208 >> (zext<64>(extract<7:0>(v4199)) & 0x3f))
   t33 = concat(extract<63:8>(v4068), 0x0)
   t34 = (v4215 ^ v4193)
   t35 = (v4229 * v4182)
   t36 = (v4236 ^ v4053)
   t37 = concat(0x0, ((v4255 == 1) ? 0x1 : 0x0))
   t38 = (v4905 ^ v4903)
   t39 = (v4907 * v4903)
   t40 = (v4918 >> 0x3c)
   t41 = (v4927 >> 0x20)
   t42 = (v4929 >> (zext<64>(extract<7:0>(v4920)) & 0x3f))
   t43 = (v4936 ^ v4914)
   t44 = (v4961 * v4903)
   t45 = (v4968 ^ v4053)
   t46 = (v4972 - v4871)
   t47 = (v5007 + v4999)
   t48 = zext<?>(v5076)
   t49 = zext<?>(v5079)
   t50 = zext<?>(v5087)
   t51 = (0x2d3264de + v4719)
   t52 = (v5096 - v5088)
   t53 = (v5110 & v5108)
   t54 = (v5098 & v5108)
   t55 = (v5100 & v5108)
   t56 = (v5133 >> 0x22)
   t57 = (v5142 >> 0x21)
   t58 = zext<?>(v5151)
   t59 = concat(0x0, (((~(v5168) & ~(v5172)) == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v5176)
   t61 = zext<?>(v5192)
   t62 = zext<?>(v5201)
   t63 = zext<?>(v5210)
   t64 = (v5211 << 0x22)
   t65 = (v5219 | v5126)
   t66 = (v5334 * v5341)
   t67 = -(v5226)
   t68 = (v5343 + v5347)
   t69 = (v5347 + v5341)
   t70 = (v5379 + v5387)
   t71 = (v5363 - v5387)
   t72 = (v5371 - v5387)
   t73 = (v4719 - v5226)
   t74 = (v5487 - v5485)
   t75 = (v5510 + v5226)
   t76 = (v5499 + v5485)
   t77 = (v6903 - v5866)
   t78 = (v6905 - v6845)
   t79 = (v6921 + v6913)
   t80 = (v8581 ^ v8577)
   t81 = (v8583 * v8577)
   t82 = (v8594 >> 0x3c)
   t83 = (v8603 >> 0x20)
   t84 = (v8605 >> (zext<64>(extract<7:0>(v8596)) & 0x3f))
   t85 = (v8612 ^ v8590)
   t86 = (v8627 * v8577)
   t87 = (v8640 ^ v8638)
   t88 = (v8642 * v8638)
   t89 = (v8653 >> 0x3c)
   t90 = (v8662 >> 0x20)
   t91 = (v8664 >> (zext<64>(extract<7:0>(v8655)) & 0x3f))
   t92 = (v8671 ^ v8649)
   t93 = (v8678 * v8638)
   t94 = (v8685 ^ v8634)
   t95 = (v8696 ^ v8689)
   t96 = (v8707 ^ v8705)
   t97 = (v8709 * v8705)
   t98 = (v8720 >> 0x3c)
   t99 = (v8729 >> 0x20)
  t100 = (v8731 >> (zext<64>(extract<7:0>(v8722)) & 0x3f))
  t101 = (v8738 ^ v8716)
  t102 = (v8745 * v8705)
  t103 = (v8752 ^ v8634)
  t104 = (v8765 ^ v8763)
  t105 = (v8769 * v8763)
  t106 = (v8780 >> 0x3c)
  t107 = (v8789 >> 0x20)
  t108 = (v8791 >> (zext<64>(extract<7:0>(v8782)) & 0x3f))
  t109 = (v8805 ^ v8756)
  t110 = (v8807 | v8698)
  t111 = (v8798 ^ v8776)
  t112 = (v8821 * v8763)
  t113 = (v8828 ^ v8634)
  t114 = (v8839 ^ v8832)
  t115 = (v8841 | v8814)
  t116 = concat(0x0, ((v8913 == 1) ? 0x1 : 0x0))
  t117 = (v8921 ^ v8919)
  t118 = (v8923 * v8919)
  t119 = (v8934 >> 0x3c)
  t120 = (v8943 >> 0x20)
  t121 = (v8945 >> (zext<64>(extract<7:0>(v8936)) & 0x3f))
  t122 = (v8952 ^ v8930)
  t123 = (v8979 * v8919)
  t124 = (v8986 ^ v8634)
  t125 = (v9068 + v9018)
  t126 = (v9563 * v6224)
  t127 = (v9574 | v9576)
  t128 = (v9570 + v9576)
  t129 = (v9585 - v9578)
  t130 = zext<?>(v9599)
  t131 = (v9600 + v9589)
  t132 = zext<?>(v9615)
  t133 = (v9613 - v9616)
  t134 = (v9633 * v9635)
  t135 = (v9643 * v9641)
  t136 = (v9651 & v9649)
  t137 = (v9587 & v9649)
  t138 = (v9597 & v9649)
  t139 = (v9623 & v9649)
  t140 = (v9576 >> 0x24)
  t141 = (v9570 >> 0x24)
  t142 = zext<?>(v9695)
  t143 = zext<?>(v9698)
  t144 = concat(0x0, (((~(v9715) & ~(v9719)) == 1) ? 0x1 : 0x0))
  t145 = concat(0x0, (((~(v9732) & ~(v9736)) == 1) ? 0x1 : 0x0))
  t146 = (v9625 & v9649)
  t147 = zext<?>(v9755)
  t148 = zext<?>(v9764)
  t149 = zext<?>(v9781)
  t150 = zext<?>(v9790)
  t151 = (v9791 << 0x24)
  t152 = (v9740 + v9645)
  t153 = (v9806 + v9799)
  t154 = (v9834 * v9635)
  t155 = zext<?>(v9891)
  t156 = zext<?>(v9894)
  t157 = zext<?>(v9904)
  t158 = zext<?>(v9907)
  t159 = zext<?>(v9915)
  t160 = zext<?>(v9924)
  t161 = zext<?>(v9933)
  t162 = zext<?>(v9941)
  t163 = zext<?>(v9950)
  t164 = zext<?>(v9953)
  t165 = zext<?>(v9962)
  t166 = (v9970 >> 0x15)
  t167 = zext<?>(v9979)
  t168 = zext<?>(v9982)
  t169 = (v9990 >> 0x14)
  t170 = zext<?>(v10001)
  t171 = concat(0x0, (((~(v10018) & ~(v10022)) == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v10051)
  t173 = zext<?>(v10079)
  t174 = zext<?>(v10088)
  t175 = (v10089 << 0x15)
  t176 = (v9963 | v10099)
  t177 = zext<?>(v10115)
  t178 = (v10125 >> 0x2a)
  t179 = zext<?>(v10134)
  t180 = zext<?>(v10137)
  t181 = (v10123 >> 0x29)
  t182 = zext<?>(v10152)
  t183 = zext<?>(v10160)
  t184 = concat(0x0, (((~(v10177) & ~(v10181)) == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v10185)
  t186 = zext<?>(v10193)
  t187 = concat(0x0, ((v10214 == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v10218)
  t189 = zext<?>(v10221)
  t190 = zext<?>(v10229)
  t191 = zext<?>(v10245)
  t192 = (v10269 & v10106)
  t193 = zext<?>(v10280)
  t194 = zext<?>(v10289)
  t195 = (v10290 << 0x2a)
  t196 = (v10271 | v10300)
  t197 = (v10316 >> 0x3e)
  t198 = (v10314 >> 0x3f)
  t199 = zext<?>(v10332)
  t200 = zext<?>(v10342)
  t201 = zext<?>(v10350)
  t202 = concat(0x1fff, (((~(v10360) & ~(v10364)) == 1) ? 0x1 : 0x0))
  t203 = concat(0x1fff, ((((~(v10360) & ~(v10364)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v10332)))
  t204 = concat(extract<63:8>(v10351), (((~(v10377) & ~(v10381)) == 1) ? 0x1 : 0x0))
  t205 = concat(0x0, (((v10214 == 1) ? 0x1 : 0x0) & (((~(v10018) & ~(v10022)) == 1) ? 0x1 : 0x0)))
  t206 = concat(0x0, ((((~(v10177) & ~(v10181)) == 1) ? 0x1 : 0x0) | (((v10214 == 1) ? 0x1 : 0x0) & (((~(v10018) & ~(v10022)) == 1) ? 0x1 : 0x0))))
  t207 = zext<?>(v10416)
  t208 = concat(0x0, ((v10422 == 1) ? 0x1 : 0x0))
  t209 = concat(0x0, (((v10422 == 1) ? 0x1 : 0x0) & ((((~(v10177) & ~(v10181)) == 1) ? 0x1 : 0x0) | (((v10214 == 1) ? 0x1 : 0x0) & (((~(v10018) & ~(v10022)) == 1) ? 0x1 : 0x0)))))
  t210 = concat(0x0, ((((v10422 == 1) ? 0x1 : 0x0) & ((((~(v10177) & ~(v10181)) == 1) ? 0x1 : 0x0) | (((v10214 == 1) ? 0x1 : 0x0) & (((~(v10018) & ~(v10022)) == 1) ? 0x1 : 0x0)))) | (((~(v10377) & ~(v10381)) == 1) ? 0x1 : 0x0)))
  t211 = concat(0x0, (((((v10422 == 1) ? 0x1 : 0x0) & ((((~(v10177) & ~(v10181)) == 1) ? 0x1 : 0x0) | (((v10214 == 1) ? 0x1 : 0x0) & (((~(v10018) & ~(v10022)) == 1) ? 0x1 : 0x0)))) | (((~(v10377) & ~(v10381)) == 1) ? 0x1 : 0x0)) ^ ((((~(v10360) & ~(v10364)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v10332))))
  t212 = zext<?>(v10556)
  t213 = (v10557 << 0x3f)
  t214 = ((extract<0:0>((v10307 >> 0x3f)) == 0) ? v10307 : (v10307 & (v10307 - 0x8000000000000000)))
  t215 = (v10567 + v9864)
  t216 = (v10569 + v10559)
  t217 = (v10778 - v10780)
  t218 = (v10782 - v10769)
  t219 = (v10798 + v10790)
  t220 = (v10864 + v10850)
  t221 = (v11295 - v11297)
  t222 = -(v11297)
  t223 = (v11339 + v11297)
  t224 = (v11486 - v11339)
  t225 = (v11299 - v11339)
  t226 = (v11802 - v11804)
  t227 = (v11814 + v11804)
  t228 = -(v12024)
  t229 = (v12068 + v12078)
  t230 = zext<?>(v12136)
  t231 = zext<?>(v12141)
  t232 = zext<?>(v12149)
  t233 = zext<?>(v12152)
  t234 = zext<?>(v12160)
  t235 = zext<?>(v12169)
  t236 = zext<?>(v12172)
  t237 = zext<?>(v12180)
  t238 = zext<?>(v12189)
  t239 = zext<?>(v12192)
  t240 = zext<?>(v12201)
  t241 = (v12209 >> 0x18)
  t242 = zext<?>(v12218)
  t243 = zext<?>(v12221)
  t244 = (v12231 >> 0x17)
  t245 = zext<?>(v12240)
  t246 = concat(0x0, (((~(v12257) & ~(v12261)) == 1) ? 0x1 : 0x0))
  t247 = zext<?>(v12273)
  t248 = zext<?>(v12284)
  t249 = zext<?>(v12293)
  t250 = (v12294 << 0x18)
  t251 = (v12202 | v12304)
  t252 = zext<?>(v12318)
  t253 = zext<?>(v12326)
  t254 = (v12336 >> 0x30)
  t255 = (v12334 >> 0x2f)
  t256 = zext<?>(v12352)
  t257 = concat(0x0, (((~(v12369) & ~(v12373)) == 1) ? 0x1 : 0x0))
  t258 = zext<?>(v12384)
  t259 = concat(0x0, ((v12391 == 1) ? 0x1 : 0x0))
  t260 = zext<?>(v12395)
  t261 = zext<?>(v12403)
  t262 = zext<?>(v12411)
  t263 = concat(extract<63:16>(v12338), (extract<15:0>(v12338) + zext<?>(v12421)))
  t264 = zext<?>(v12608)
  t265 = (v12311 & v12617)
  t266 = (v12619 + v12078)
  t267 = zext<?>(v12634)
  t268 = (v12635 << 0x30)
  t269 = (v12650 + v12643)
  t270 = (v12824 + v8990)
  t271 = (v12862 + v12854)
  t272 = zext<?>(v13342)
  t273 = zext<?>(v13553)
  t274 = zext<?>(v13614)
  t275 = zext<?>(v13945)
  t276 = zext<?>(v14036)
  t277 = -(v17108)
  t278 = (v17246 - v17340)
  t279 = (v17342 + v17333)
  t280 = (v17366 - v17375)
  t281 = (v17393 + v17383)
  t282 = (v17417 - v17391)
  t283 = (v17599 - v17592)
  t284 = (v17613 + v17592)
  t285 = (v17642 - v17613)
  t286 = (v17660 + v17652)
  t287 = (v17828 * v17830)
  t288 = (v17844 - v17846)
  t289 = (v17940 - v17944)
  t290 = (v17954 + v17944)
  t291 = (v17968 * v17966)
  t292 = -(v17942)
  t293 = (v18018 + v18008)
  t294 = (v17970 - v17942)
  t295 = (v18102 + v18094)
  t296 = extract<63:56>(v2048)
  t297 = extract<55:48>(v2048)
  t298 = extract<47:40>(v2048)
  t299 = extract<39:32>(v2048)
  t300 = extract<31:24>(v2048)
  t301 = extract<23:16>(v2048)
  t302 = extract<15:8>(v2048)
  t303 = extract<63:56>(v2050)
  t304 = extract<55:48>(v2050)
  t305 = extract<47:40>(v2050)
  t306 = extract<39:32>(v2050)
  t307 = extract<31:24>(v2050)
  t308 = extract<23:16>(v2050)
  t309 = extract<15:8>(v2050)
  t310 = extract<63:56>(v2054)
  t311 = extract<55:48>(v2054)
  t312 = extract<47:40>(v2054)
  t313 = extract<39:32>(v2054)
  t314 = extract<31:24>(v2054)
  t315 = extract<23:16>(v2054)
  t316 = extract<15:8>(v2054)
  t317 = extract<63:56>(v2058)
  t318 = extract<55:48>(v2058)
  t319 = extract<47:40>(v2058)
  t320 = extract<39:32>(v2058)
  t321 = extract<31:24>(v2058)
  t322 = extract<23:16>(v2058)
  t323 = extract<15:8>(v2058)
  t324 = extract<63:56>(v2056)
  t325 = extract<55:48>(v2056)
  t326 = extract<47:40>(v2056)
  t327 = extract<39:32>(v2056)
  t328 = extract<31:24>(v2056)
  t329 = extract<23:16>(v2056)
  t330 = extract<15:8>(v2056)
  t331 = extract<63:56>(v2051)
  t332 = extract<55:48>(v2051)
  t333 = extract<47:40>(v2051)
  t334 = extract<39:32>(v2051)
  t335 = extract<31:24>(v2051)
  t336 = extract<23:16>(v2051)
  t337 = extract<15:8>(v2051)
  t338 = extract<63:56>(v2053)
  t339 = extract<55:48>(v2053)
  t340 = extract<47:40>(v2053)
  t341 = extract<39:32>(v2053)
  t342 = extract<31:24>(v2053)
  t343 = extract<23:16>(v2053)
  t344 = extract<15:8>(v2053)
  t345 = extract<63:56>(v2055)
  t346 = extract<55:48>(v2055)
  t347 = extract<47:40>(v2055)
  t348 = extract<39:32>(v2055)
  t349 = extract<31:24>(v2055)
  t350 = extract<23:16>(v2055)
  t351 = extract<15:8>(v2055)
  t352 = extract<63:56>(v2057)
  t353 = extract<55:48>(v2057)
  t354 = extract<47:40>(v2057)
  t355 = extract<39:32>(v2057)
  t356 = extract<31:24>(v2057)
  t357 = extract<23:16>(v2057)
  t358 = extract<15:8>(v2057)
  t359 = extract<63:56>(v2403)
  t360 = extract<55:48>(v2403)
  t361 = extract<47:40>(v2403)
  t362 = extract<39:32>(v2403)
  t363 = extract<31:24>(v2403)
  t364 = extract<23:16>(v2403)
  t365 = extract<15:8>(v2403)
  t366 = extract<63:56>(v2059)
  t367 = extract<55:48>(v2059)
  t368 = extract<47:40>(v2059)
  t369 = extract<39:32>(v2059)
  t370 = extract<31:24>(v2059)
  t371 = extract<23:16>(v2059)
  t372 = extract<15:8>(v2059)
  t373 = extract<63:56>(v2049)
  t374 = extract<55:48>(v2049)
  t375 = extract<47:40>(v2049)
  t376 = extract<39:32>(v2049)
  t377 = extract<31:24>(v2049)
  t378 = extract<23:16>(v2049)
  t379 = extract<15:8>(v2049)
  t380 = extract<63:56>(v3964)
  t381 = extract<55:48>(v3964)
  t382 = extract<47:40>(v3964)
  t383 = extract<39:32>(v3964)
  t384 = extract<31:24>(v3964)
  t385 = extract<23:16>(v3964)
  t386 = extract<15:8>(v3964)
  t387 = (v4240 - v4247)
  t388 = extract<63:56>(v4607)
  t389 = extract<55:48>(v4607)
  t390 = extract<47:40>(v4607)
  t391 = extract<39:32>(v4607)
  t392 = extract<31:24>(v4607)
  t393 = extract<23:16>(v4607)
  t394 = extract<15:8>(v4607)
  t395 = extract<63:56>(v4706)
  t396 = extract<55:48>(v4706)
  t397 = extract<47:40>(v4706)
  t398 = extract<39:32>(v4706)
  t399 = extract<31:24>(v4706)
  t400 = extract<23:16>(v4706)
  t401 = extract<15:8>(v4706)
  t402 = extract<63:56>(v4721)
  t403 = extract<55:48>(v4721)
  t404 = extract<47:40>(v4721)
  t405 = extract<39:32>(v4721)
  t406 = extract<31:24>(v4721)
  t407 = extract<23:16>(v4721)
  t408 = extract<15:8>(v4721)
  t409 = extract<31:0>(v4719)
  t410 = (v5076 & 0x2d3264de)
  t411 = (v5079 + v5079)
  t412 = (extract<31:0>(v5144) & 0x20d88802)
  t413 = (v5126 - v5119)
  t414 = (extract<31:0>(v5174) | v5151)
  t415 = (v5119 - v5112)
  t416 = (extract<31:0>(v5135) + zext<?>(v5186))
  t417 = (v5192 - v5176)
  t418 = (v5201 + 0x106c4401)
  t419 = extract<63:56>(v5443)
  t420 = extract<55:48>(v5443)
  t421 = extract<47:40>(v5443)
  t422 = extract<39:32>(v5443)
  t423 = extract<31:24>(v5443)
  t424 = extract<23:16>(v5443)
  t425 = extract<15:8>(v5443)
  t426 = extract<63:56>(v5514)
  t427 = extract<55:48>(v5514)
  t428 = extract<47:40>(v5514)
  t429 = extract<39:32>(v5514)
  t430 = extract<31:24>(v5514)
  t431 = extract<23:16>(v5514)
  t432 = extract<15:8>(v5514)
  t433 = extract<63:56>(v5655)
  t434 = extract<55:48>(v5655)
  t435 = extract<47:40>(v5655)
  t436 = extract<39:32>(v5655)
  t437 = extract<31:24>(v5655)
  t438 = extract<23:16>(v5655)
  t439 = extract<15:8>(v5655)
  t440 = extract<63:56>(v5668)
  t441 = extract<55:48>(v5668)
  t442 = extract<47:40>(v5668)
  t443 = extract<39:32>(v5668)
  t444 = extract<31:24>(v5668)
  t445 = extract<23:16>(v5668)
  t446 = extract<15:8>(v5668)
  t447 = extract<63:56>(v5839)
  t448 = extract<55:48>(v5839)
  t449 = extract<47:40>(v5839)
  t450 = extract<39:32>(v5839)
  t451 = extract<31:24>(v5839)
  t452 = extract<23:16>(v5839)
  t453 = extract<15:8>(v5839)
  t454 = extract<63:56>(v6066)
  t455 = extract<55:48>(v6066)
  t456 = extract<47:40>(v6066)
  t457 = extract<39:32>(v6066)
  t458 = extract<31:24>(v6066)
  t459 = extract<23:16>(v6066)
  t460 = extract<15:8>(v6066)
  t461 = extract<63:56>(v6079)
  t462 = extract<55:48>(v6079)
  t463 = extract<47:40>(v6079)
  t464 = extract<39:32>(v6079)
  t465 = extract<31:24>(v6079)
  t466 = extract<23:16>(v6079)
  t467 = extract<15:8>(v6079)
  t468 = extract<63:56>(v6107)
  t469 = extract<55:48>(v6107)
  t470 = extract<47:40>(v6107)
  t471 = extract<39:32>(v6107)
  t472 = extract<31:24>(v6107)
  t473 = extract<23:16>(v6107)
  t474 = extract<15:8>(v6107)
  t475 = extract<63:56>(v6133)
  t476 = extract<55:48>(v6133)
  t477 = extract<47:40>(v6133)
  t478 = extract<39:32>(v6133)
  t479 = extract<31:24>(v6133)
  t480 = extract<23:16>(v6133)
  t481 = extract<15:8>(v6133)
  t482 = extract<63:56>(v6159)
  t483 = extract<55:48>(v6159)
  t484 = extract<47:40>(v6159)
  t485 = extract<39:32>(v6159)
  t486 = extract<31:24>(v6159)
  t487 = extract<23:16>(v6159)
  t488 = extract<15:8>(v6159)
  t489 = extract<63:56>(v6172)
  t490 = extract<55:48>(v6172)
  t491 = extract<47:40>(v6172)
  t492 = extract<39:32>(v6172)
  t493 = extract<31:24>(v6172)
  t494 = extract<23:16>(v6172)
  t495 = extract<15:8>(v6172)
  t496 = extract<63:56>(v6185)
  t497 = extract<55:48>(v6185)
  t498 = extract<47:40>(v6185)
  t499 = extract<39:32>(v6185)
  t500 = extract<31:24>(v6185)
  t501 = extract<23:16>(v6185)
  t502 = extract<15:8>(v6185)
  t503 = extract<63:56>(v6198)
  t504 = extract<55:48>(v6198)
  t505 = extract<47:40>(v6198)
  t506 = extract<39:32>(v6198)
  t507 = extract<31:24>(v6198)
  t508 = extract<23:16>(v6198)
  t509 = extract<15:8>(v6198)
  t510 = extract<63:56>(v6211)
  t511 = extract<55:48>(v6211)
  t512 = extract<47:40>(v6211)
  t513 = extract<39:32>(v6211)
  t514 = extract<31:24>(v6211)
  t515 = extract<23:16>(v6211)
  t516 = extract<15:8>(v6211)
  t517 = extract<63:56>(v6224)
  t518 = extract<55:48>(v6224)
  t519 = extract<47:40>(v6224)
  t520 = extract<39:32>(v6224)
  t521 = extract<31:24>(v6224)
  t522 = extract<23:16>(v6224)
  t523 = extract<15:8>(v6224)
  t524 = extract<63:56>(v6105)
  t525 = extract<55:48>(v6105)
  t526 = extract<47:40>(v6105)
  t527 = extract<39:32>(v6105)
  t528 = extract<31:24>(v6105)
  t529 = extract<23:16>(v6105)
  t530 = extract<15:8>(v6105)
  t531 = extract<63:56>(v8053)
  t532 = extract<55:48>(v8053)
  t533 = extract<47:40>(v8053)
  t534 = extract<39:32>(v8053)
  t535 = extract<31:24>(v8053)
  t536 = extract<23:16>(v8053)
  t537 = extract<15:8>(v8053)
  t538 = extract<63:56>(v8402)
  t539 = extract<55:48>(v8402)
  t540 = extract<47:40>(v8402)
  t541 = extract<39:32>(v8402)
  t542 = extract<31:24>(v8402)
  t543 = extract<23:16>(v8402)
  t544 = extract<15:8>(v8402)
  t545 = extract<63:56>(v8990)
  t546 = extract<55:48>(v8990)
  t547 = extract<47:40>(v8990)
  t548 = extract<39:32>(v8990)
  t549 = extract<31:24>(v8990)
  t550 = extract<23:16>(v8990)
  t551 = extract<15:8>(v8990)
  t552 = extract<31:0>((0x1 + v9570))
  t553 = extract<63:56>(v9600)
  t554 = extract<55:48>(v9600)
  t555 = extract<47:40>(v9600)
  t556 = extract<39:32>(v9600)
  t557 = extract<31:24>((0x1 + v9570))
  t558 = extract<23:16>((0x1 + v9570))
  t559 = extract<15:8>((0x1 + v9570))
  t560 = (extract<31:0>(v9589) & v9599)
  t561 = extract<31:0>(v9688)
  t562 = (v9695 | extract<31:0>(v9681))
  t563 = (v9653 - v9660)
  t564 = (v9667 - v9660)
  t565 = (v9674 - v9740)
  t566 = ((extract<31:0>(v9738) + v9698) + zext<?>(v9749))
  t567 = (extract<31:0>(v9688) + extract<31:0>(v9681))
  t568 = (v9674 - v9667)
  t569 = ((v9764 + extract<31:0>(v9721)) + zext<?>(v9775))
  t570 = (v9781 - v9755)
  t571 = extract<63:56>(v9845)
  t572 = extract<55:48>(v9845)
  t573 = extract<47:40>(v9845)
  t574 = extract<39:32>(v9845)
  t575 = extract<31:24>(v9845)
  t576 = extract<23:16>(v9845)
  t577 = extract<15:8>(v9845)
  t578 = extract<31:0>(v9889)
  t579 = (v9891 & 0x1fffff)
  t580 = (v9904 & 0x4cc6c)
  t581 = (v9907 + v9907)
  t582 = (0x4cc6c + extract<31:0>(v9889))
  t583 = (v9924 & 0x1fffff)
  t584 = -(v9915)
  t585 = extract<31:0>((v9889 + v9942))
  t586 = (v9950 + 0x4cc6c)
  t587 = (v9953 & 0x1fffff)
  t588 = extract<31:0>(v9972)
  t589 = (v9979 & 0x1fffff)
  t590 = (extract<31:0>(v9994) & 0x902ea)
  t591 = (v9962 - v9933)
  t592 = extract<63:56>(v10028)
  t593 = extract<55:48>(v10028)
  t594 = extract<47:40>(v10028)
  t595 = extract<39:32>(v10028)
  t596 = extract<31:24>(v10028)
  t597 = extract<23:16>(v10028)
  t598 = extract<15:8>(v10028)
  t599 = (v9933 - v9894)
  t600 = ((extract<31:0>(v9972) + 0x48175) + zext<?>(v10045))
  t601 = (v10051 - v10001)
  t602 = (v10079 - extract<31:0>(v10024))
  t603 = (v10088 & 0x1fffff)
  t604 = extract<31:0>(v10127)
  t605 = (v10134 & 0x1fffff)
  t606 = (extract<31:0>(v10145) & 0x3ef8)
  t607 = (v10051 & 0x1fffff)
  t608 = (v10115 - v10160)
  t609 = (v10001 | extract<31:0>(v10024))
  t610 = -(v10185)
  t611 = (v10193 & 0x1fffff)
  t612 = extract<31:0>(v10216)
  t613 = (v10218 & extract<31:0>(v10024))
  t614 = (v10221 | extract<31:0>(v10183))
  t615 = (v10160 - v9982)
  t616 = ((extract<31:0>(v10127) + 0x101f7c) + zext<?>(v10239))
  t617 = (v10245 - v10152)
  t618 = (v10280 - v10229)
  t619 = (extract<31:0>(v10325) ^ extract<31:0>(v10318))
  t620 = (v10289 & 0x1fffff)
  t621 = (v10245 & 0x1fffff)
  t622 = (v10137 - v10350)
  t623 = (v10342 - v10350)
  t624 = (v10229 | v10152)
  t625 = (((((v10422 == 1) ? 0x1 : 0x0) & ((((~(v10177) & ~(v10181)) == 1) ? 0x1 : 0x0) | (((v10214 == 1) ? 0x1 : 0x0) & (((~(v10018) & ~(v10022)) == 1) ? 0x1 : 0x0)))) | (((~(v10377) & ~(v10381)) == 1) ? 0x1 : 0x0)) ^ ((((~(v10360) & ~(v10364)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v10332)))
  t626 = zext<?>(v10555)
  t627 = extract<63:56>(v10748)
  t628 = extract<55:48>(v10748)
  t629 = extract<47:40>(v10748)
  t630 = extract<39:32>(v10748)
  t631 = extract<31:24>(v10748)
  t632 = extract<23:16>(v10748)
  t633 = extract<15:8>(v10748)
  t634 = extract<63:56>(v10872)
  t635 = extract<55:48>(v10872)
  t636 = extract<47:40>(v10872)
  t637 = extract<39:32>(v10872)
  t638 = extract<31:24>(v10872)
  t639 = extract<23:16>(v10872)
  t640 = extract<15:8>(v10872)
  t641 = extract<63:56>(v11818)
  t642 = extract<55:48>(v11818)
  t643 = extract<47:40>(v11818)
  t644 = extract<39:32>(v11818)
  t645 = extract<31:24>(v11818)
  t646 = extract<23:16>(v11818)
  t647 = extract<15:8>(v11818)
  t648 = extract<63:56>(v12078)
  t649 = extract<55:48>(v12078)
  t650 = extract<47:40>(v12078)
  t651 = extract<39:32>(v12078)
  t652 = extract<31:24>(v12078)
  t653 = extract<23:16>(v12078)
  t654 = extract<15:8>(v12078)
  t655 = extract<31:0>(v12134)
  t656 = (v12136 & 0xffffff)
  t657 = (v12149 & 0x37d401)
  t658 = (v12152 + v12152)
  t659 = extract<31:0>((0xffffffffffb7d401 + v12134))
  t660 = (v12169 & 0xffffff)
  t661 = -(v12160)
  t662 = extract<31:0>((v12134 + v12181))
  t663 = (v12189 + 0xffb7d401)
  t664 = (v12192 & 0xffffff)
  t665 = extract<31:0>(v12211)
  t666 = (v12218 & 0xffffff)
  t667 = (extract<31:0>(v12233) & 0x1c24a1)
  t668 = (v12201 - v12172)
  t669 = (v12172 - v12141)
  t670 = ((extract<31:0>(v12211) + 0xe1250) + zext<?>(v12267))
  t671 = (v12273 - v12240)
  t672 = (v12284 - extract<31:0>(v12263))
  t673 = (v12293 & 0xffffff)
  t674 = (v12273 & 0xffffff)
  t675 = (extract<31:0>(v12345) & 0x1b308)
  t676 = (v12318 - v12326)
  t677 = (v12240 + extract<31:0>(v12263))
  t678 = (extract<31:0>(v12393) & extract<31:0>(v12263))
  t679 = (v12395 | extract<31:0>(v12375))
  t680 = (v12403 | v12352)
  t681 = (v12326 - v12221)
  t682 = extract<63:56>(v12448)
  t683 = extract<55:48>(v12448)
  t684 = extract<47:40>(v12448)
  t685 = extract<39:32>(v12448)
  t686 = extract<31:24>(v12448)
  t687 = extract<23:16>(v12448)
  t688 = extract<15:8>(v12448)
  t689 = extract<63:56>(v12461)
  t690 = extract<55:48>(v12461)
  t691 = extract<47:40>(v12461)
  t692 = extract<39:32>(v12461)
  t693 = extract<31:24>(v12461)
  t694 = extract<23:16>(v12461)
  t695 = extract<15:8>(v12461)
  t696 = extract<63:56>(v11540)
  t697 = extract<55:48>(v11540)
  t698 = extract<47:40>(v11540)
  t699 = extract<39:32>(v11540)
  t700 = extract<31:24>(v11540)
  t701 = extract<23:16>(v11540)
  t702 = extract<15:8>(v11540)
  t703 = extract<63:56>(v12548)
  t704 = extract<55:48>(v12548)
  t705 = extract<47:40>(v12548)
  t706 = extract<39:32>(v12548)
  t707 = extract<31:24>(v12548)
  t708 = extract<23:16>(v12548)
  t709 = extract<15:8>(v12548)
  t710 = (extract<31:0>(v12600) - v12411)
  t711 = (v12608 + 0xffffd984)
  t712 = extract<63:56>(v12738)
  t713 = extract<55:48>(v12738)
  t714 = extract<47:40>(v12738)
  t715 = extract<39:32>(v12738)
  t716 = extract<31:24>(v12738)
  t717 = extract<23:16>(v12738)
  t718 = extract<15:8>(v12738)
  t719 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v12747, v12748, v12749, v12750, v12751, v12752, v12753, v12754)
  t720 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v12551, v12552, v12553, v12554, v12555, v12556, v12557, v12558)
  t721 = concat(v12514, v12515, v12516, v12517, v12518, v12519, v12520, v12521, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t722 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v12464, v12465, v12466, v12467, v12468, v12469, v12470, v12471)
  t723 = concat(v12451, v12452, v12453, v12454, v12455, v12456, v12457, v12458, v12438, v12439, v12440, v12441, v12442, v12443, v12444, v12445)
  t724 = extract<63:56>(v13252)
  t725 = extract<55:48>(v13252)
  t726 = extract<47:40>(v13252)
  t727 = extract<39:32>(v13252)
  t728 = extract<31:24>(v13252)
  t729 = extract<23:16>(v13252)
  t730 = extract<15:8>(v13252)
  t731 = extract<63:56>(v14688)
  t732 = extract<55:48>(v14688)
  t733 = extract<47:40>(v14688)
  t734 = extract<39:32>(v14688)
  t735 = extract<31:24>(v14688)
  t736 = extract<23:16>(v14688)
  t737 = extract<15:8>(v14688)
  t738 = extract<63:56>(v14701)
  t739 = extract<55:48>(v14701)
  t740 = extract<47:40>(v14701)
  t741 = extract<39:32>(v14701)
  t742 = extract<31:24>(v14701)
  t743 = extract<23:16>(v14701)
  t744 = extract<15:8>(v14701)
  t745 = extract<63:56>(v14727)
  t746 = extract<55:48>(v14727)
  t747 = extract<47:40>(v14727)
  t748 = extract<39:32>(v14727)
  t749 = extract<31:24>(v14727)
  t750 = extract<23:16>(v14727)
  t751 = extract<15:8>(v14727)
  t752 = extract<63:56>(v14755)
  t753 = extract<55:48>(v14755)
  t754 = extract<47:40>(v14755)
  t755 = extract<39:32>(v14755)
  t756 = extract<31:24>(v14755)
  t757 = extract<23:16>(v14755)
  t758 = extract<15:8>(v14755)
  t759 = extract<63:56>(v14796)
  t760 = extract<55:48>(v14796)
  t761 = extract<47:40>(v14796)
  t762 = extract<39:32>(v14796)
  t763 = extract<31:24>(v14796)
  t764 = extract<23:16>(v14796)
  t765 = extract<15:8>(v14796)
  t766 = extract<63:56>(v17149)
  t767 = extract<55:48>(v17149)
  t768 = extract<47:40>(v17149)
  t769 = extract<39:32>(v17149)
  t770 = extract<31:24>(v17149)
  t771 = extract<23:16>(v17149)
  t772 = extract<15:8>(v17149)
  t773 = extract<63:56>(v17477)
  t774 = extract<55:48>(v17477)
  t775 = extract<47:40>(v17477)
  t776 = extract<39:32>(v17477)
  t777 = extract<31:24>(v17477)
  t778 = extract<23:16>(v17477)
  t779 = extract<15:8>(v17477)
  t780 = extract<63:56>(v17674)
  t781 = extract<55:48>(v17674)
  t782 = extract<47:40>(v17674)
  t783 = extract<39:32>(v17674)
  t784 = extract<31:24>(v17674)
  t785 = extract<23:16>(v17674)
  t786 = extract<15:8>(v17674)
  t787 = extract<63:56>(v18116)
  t788 = extract<55:48>(v18116)
  t789 = extract<47:40>(v18116)
  t790 = extract<39:32>(v18116)
  t791 = extract<31:24>(v18116)
  t792 = extract<23:16>(v18116)
  t793 = extract<15:8>(v18116)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421f99f9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140deb8bc: mov rbp, rsp
    rbp = v2770;

    // 0x140deb8c6: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x140deb8ed: mov rdi, rdx
    rdi = v2820;

    // 0x140deb8f4: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140deb91a: imul rdx, rdi
    rdx = v2868;

    // 0x140deb931: mov r9, rdi
    r9 = v2897;

    // 0x140deb938: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140deb94d: mov r11, rsi
    r11 = v2792;

    // 0x140deb971: add r8, rsi
    r8 = v2974;

    // 0x140deb97d: mov r8, rdi
    r8 = v2912;

    // 0x140deb984: mov r9, rdi
    r9 = v2912;

    // 0x140deb9a3: mov rax, r10
    rax = v3054;

    // 0x140deb9b1: mov rdi, rbx
    rdi = v3067;

    // 0x140deb9b8: add rdi, rcx
    rdi = v3025;

    // 0x140deb9bb: mov r13, rdi
    r13 = v3080;

    // 0x140deb9be: add rdi, rax
    rdi = v3060;

    // 0x140deb9db: mov r15, rdi
    r15 = v3090;

    // 0x140deba0c: mov r14, r15
    r14 = v3118;

    // 0x140deba57: add r8, rax
    r8 = v3295;

    // 0x140deba5e: mov rax, qword ptr [rbp - 0x28]
    rax = v2912;

    // 0x140deba6d: add rax, rbx
    rax = v3311;

    // 0x140deba70: add rax, r8
    rax = v3303;

    // 0x140deba77: add r10, rax
    r10 = v3339;

    // 0x140deba7a: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2673;

    // 0x140deba9e: mov r9, r8
    r9 = v3400;

    // 0x140debad8: mov rdx, qword ptr [rbx + 0xc0]
    rdx = v2390;

    // 0x140debb19: mov r13, qword ptr [rbp - 0x18]
    r13 = v2897;

    // 0x140debb2e: add rax, rcx
    rax = v3623;

    // 0x140debb3f: mov r8, qword ptr [rbp - 0x28]
    r8 = v2912;

    // 0x140debb43: mov rsi, r8
    rsi = v3652;

    // 0x140debb46: xor rsi, rdx
    rsi = v3650;

    // 0x140debb4d: mov rcx, rsi
    rcx = v3663;

    // 0x140debb54: mov rax, rsi
    rax = v3663;

    // 0x140debb68: mov r9, r8
    r9 = v3652;

    // 0x140debb6b: xor r9, rdi
    r9 = v3692;

    // 0x140debb72: mov rcx, r9
    rcx = v3703;

    // 0x140debb79: mov r15, r9
    r15 = v3703;

    // 0x140debbab: mov r9, r8
    r9 = v3652;

    // 0x140debbae: mov rsi, r8
    rsi = v3652;

    // 0x140debbb1: xor rsi, rax
    rsi = v3770;

    // 0x140debbb8: mov rcx, rsi
    rcx = v3783;

    // 0x140debbbf: mov rdi, rsi
    rdi = v3783;

    // 0x140debbe0: mov r10, qword ptr [rbp - 0x20]
    r10 = v2820;

    // 0x140debbe7: mov r8, qword ptr [rbp - 0x48]
    r8 = v2792;

    // 0x140debbfe: mov rdi, r9
    rdi = v3772;

    // 0x140debc01: mov r14, r9
    r14 = v3772;

    // 0x140debc04: xor rdi, rsi
    rdi = v3861;

    // 0x140debc0b: mov rcx, rdi
    rcx = v3874;

    // 0x140debc12: mov r9, rdi
    r9 = v3874;

    // 0x140debc44: mov rdi, rsi
    rdi = v3944;

    // 0x140debc4b: mov r12, qword ptr [rbx + 0x158]
    r12 = v2059;

    // 0x140debc5c: mov rsi, r12
    rsi = v3964;

    // 0x140debc5f: xor rsi, rdx
    rsi = t1;

    // 0x140debc62: imul rsi, rdx
    rsi = t2;

    // 0x140debc66: mov rcx, rsi
    rcx = v3977;

    // 0x140debc69: shr rcx, 0x3c
    rcx = t3;

    // 0x140debc6d: mov r11, rsi
    r11 = v3977;

    // 0x140debc70: shr r11, 0x20
    r11 = t4;

    // 0x140debc74: shr r11, cl
    r11 = t5;

    // 0x140debc81: mov r10, r12
    r10 = v3964;

    // 0x140debc84: xor r10, r9
    r10 = t6;

    // 0x140debc87: imul r10, r9
    r10 = t7;

    // 0x140debc8b: mov rcx, r10
    rcx = v4017;

    // 0x140debc8e: shr rcx, 0x3c
    rcx = t8;

    // 0x140debc92: mov rbx, r10
    rbx = v4017;

    // 0x140debc95: shr rbx, 0x20
    rbx = t9;

    // 0x140debc99: shr rbx, cl
    rbx = t10;

    // 0x140debc9c: xor r11, rsi
    r11 = t11;

    // 0x140debc9f: imul r11, rdx
    r11 = t12;

    // 0x140debca3: xor rbx, r10
    rbx = t13;

    // 0x140debca6: imul rbx, r9
    rbx = t14;

    // 0x140debcaa: xor rbx, r11
    rbx = t15;

    // 0x140debcb7: xor rsi, rbx
    rsi = t16;

    // 0x140debcc4: mov r9, r12
    r9 = v3964;

    // 0x140debccb: xor r9, rdx
    r9 = t17;

    // 0x140debcce: imul r9, rdx
    r9 = t18;

    // 0x140debcd2: mov rcx, r9
    rcx = v4106;

    // 0x140debcd5: shr rcx, 0x3c
    rcx = t19;

    // 0x140debcd9: mov r10, r9
    r10 = v4106;

    // 0x140debcdc: shr r10, 0x20
    r10 = t20;

    // 0x140debce0: shr r10, cl
    r10 = t21;

    // 0x140debce3: xor r10, r9
    r10 = t22;

    // 0x140debce6: imul r10, rdx
    r10 = t23;

    // 0x140debcea: xor r10, r11
    r10 = t24;

    // 0x140debcf7: xor rcx, r10
    rcx = t25;

    // 0x140debcfd: mov r8, r13
    r8 = v3615;

    // 0x140debd03: or rcx, rsi
    rcx = t26;

    // 0x140debd06: sete bl
    rbx = t27;

    // 0x140debd13: mov r9, r12
    r9 = v3964;

    // 0x140debd16: xor r9, rsi
    r9 = t28;

    // 0x140debd19: imul r9, rsi
    r9 = t29;

    // 0x140debd1d: mov rcx, r9
    rcx = v4193;

    // 0x140debd20: shr rcx, 0x3c
    rcx = t30;

    // 0x140debd24: mov r10, r9
    r10 = v4193;

    // 0x140debd27: shr r10, 0x20
    r10 = t31;

    // 0x140debd2b: shr r10, cl
    r10 = t32;

    // 0x140debd2e: and bl, r8b
    rbx = t33;

    // 0x140debd31: xor r10, r9
    r10 = t34;

    // 0x140debd34: imul r10, rsi
    r10 = t35;

    // 0x140debd38: xor r10, r11
    r10 = t36;

    // 0x140debd4d: sete sil
    rsi = t37;

    // 0x140debd69: mov rcx, rax
    rcx = v4294;

    // 0x140debd6c: or rcx, r8
    rcx = v4281;

    // 0x140debd6f: or rcx, rdi
    rcx = v4309;

    // 0x140debd72: or rcx, rsi
    rcx = v4316;

    // 0x140debd83: imul rax, rcx
    rax = v4341;

    // 0x140debd91: mov rdi, r14
    rdi = v3865;

    // 0x140debda2: mov rsi, r10
    rsi = v4351;

    // 0x140debda5: xor rsi, rdx
    rsi = v4355;

    // 0x140debdac: mov rcx, rsi
    rcx = v4366;

    // 0x140debdb3: mov r9, rsi
    r9 = v4366;

    // 0x140debdca: mov r8, rcx
    r8 = v4397;

    // 0x140debdd4: mov r13, r9
    r13 = v4414;

    // 0x140debde1: mov rsi, r10
    rsi = v4351;

    // 0x140debde4: xor rsi, rdx
    rsi = v4420;

    // 0x140debdeb: mov rcx, rsi
    rcx = v4431;

    // 0x140debdf2: mov rax, rsi
    rax = v4431;

    // 0x140debe06: mov rbx, r10
    rbx = v4351;

    // 0x140debe09: xor rbx, r9
    rbx = v4460;

    // 0x140debe10: mov rcx, rbx
    rcx = v4471;

    // 0x140debe17: mov r14, rbx
    r14 = v4471;

    // 0x140debe49: mov rsi, r10
    rsi = v4351;

    // 0x140debe4c: xor rsi, rdx
    rsi = v4538;

    // 0x140debe53: mov rcx, rsi
    rcx = v4549;

    // 0x140debe5a: mov rbx, rsi
    rbx = v4549;

    // 0x140debe7b: mov r12, qword ptr [rbp - 0x30]
    r12 = v2673;

    // 0x140debe7f: imul r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x140debeaf: xor r10, rbx
    r10 = v4655;

    // 0x140debeb6: mov rcx, r10
    rcx = v4664;

    // 0x140debebd: mov r14, r10
    r14 = v4664;

    // 0x140debec7: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x140debecf: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x140debed8: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x140debee0: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x140debef6: mov r8, qword ptr [rbp - 8]
    r8 = v2982;

    // 0x140debefa: mov r12, qword ptr [rbp - 0x70]
    r12 = v3631;

    // 0x140debf2a: mov r14, rdi
    r14 = v4349;

    // 0x140debf2d: xor r14, rbx
    r14 = v4788;

    // 0x140debf34: mov rcx, r14
    rcx = v4799;

    // 0x140debf3b: mov r8, r14
    r8 = v4799;

    // 0x140debf60: sub rsi, rdx
    rsi = v4857;

    // 0x140debf63: imul rsi, qword ptr [rbp - 0x40]
    rsi = v4859;

    // 0x140debf68: add rsi, rdx
    rsi = v4867;

    // 0x140debf6b: mov rcx, r8
    rcx = v4846;

    // 0x140debf8d: mov rax, qword ptr [rbp - 0x20]
    rax = v3964;

    // 0x140debf91: xor rax, rbx
    rax = t38;

    // 0x140debf94: imul rax, rbx
    rax = t39;

    // 0x140debf98: mov rcx, rax
    rcx = v4914;

    // 0x140debf9b: shr rcx, 0x3c
    rcx = t40;

    // 0x140debf9f: mov r14, rax
    r14 = v4914;

    // 0x140debfa2: shr r14, 0x20
    r14 = t41;

    // 0x140debfa6: shr r14, cl
    r14 = t42;

    // 0x140debfb6: sub rcx, rdx
    rcx = v4945;

    // 0x140debfb9: xor r14, rax
    r14 = t43;

    // 0x140debfbc: imul r14, rbx
    r14 = t44;

    // 0x140debfc0: xor r14, r11
    r14 = t45;

    // 0x140debfc8: sub r14, rsi
    r14 = t46;

    // 0x140debfcb: sub r14, rdx
    r14 = v4983;

    // 0x140debfce: sub r14, rcx
    r14 = v4991;

    // 0x140debfdb: add rax, r14
    rax = t47;

    // 0x140debfe2: add rsi, rdx
    rsi = v5017;

    // 0x140debfe5: add rsi, rcx
    rsi = v5025;

    // 0x140debff5: mov r10, qword ptr [rbp - 0x58]
    r10 = v4263;

    // 0x140debffd: add rcx, rax
    rcx = v5043;

    // 0x140dec004: mov eax, r9d
    rax = t48;

    // 0x140dec007: and eax, 0x2d3264de
    rax = t49;

    // 0x140dec00c: add eax, eax
    rax = t50;

    // 0x140dec00e: lea rsi, [r9 + 0x2d3264de]
    rsi = t51;

    // 0x140dec015: mov rdi, rsi
    rdi = v5096;

    // 0x140dec018: sub rsi, rax
    rsi = t52;

    // 0x140dec025: mov r11, r9
    r11 = v4719;

    // 0x140dec028: and r11, rax
    r11 = t53;

    // 0x140dec02b: and rdi, rax
    rdi = t54;

    // 0x140dec02e: and rsi, rax
    rsi = t55;

    // 0x140dec031: mov rdx, r9
    rdx = v4719;

    // 0x140dec034: shr rdx, 0x22
    rdx = t56;

    // 0x140dec038: mov rax, r9
    rax = v4719;

    // 0x140dec03b: shr rax, 0x21
    rax = t57;

    // 0x140dec03f: and eax, 0x20d88802
    rax = t58;

    // 0x140dec049: seta bl
    rbx = t59;

    // 0x140dec04c: or ebx, eax
    rbx = t60;

    // 0x140dec051: adc edx, 0
    rdx = t61;

    // 0x140dec054: sub edx, ebx
    rdx = t62;

    // 0x140dec056: add edx, 0x106c4401
    rdx = t63;

    // 0x140dec05c: shl rdx, 0x22
    rdx = t64;

    // 0x140dec060: or rdx, rsi
    rdx = t65;

    // 0x140dec074: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4281;

    // 0x140dec078: imul r14, rcx
    r14 = v5246;

    // 0x140dec08f: mov rax, qword ptr [rbp - 0x10]
    rax = v3944;

    // 0x140dec097: or rax, rcx
    rax = v5254;

    // 0x140dec09a: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3400;

    // 0x140dec0a5: add rbx, qword ptr [rbp - 0x98]
    rbx = v3118;

    // 0x140dec0ac: mov rdi, r12
    rdi = v4828;

    // 0x140dec0d2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4706;

    // 0x140dec0d6: imul r11, rcx
    r11 = t66;

    // 0x140dec0da: sub r8, rdx
    r8 = t67;

    // 0x140dec0dd: add r11, r8
    r11 = t68;

    // 0x140dec0e0: add rbx, r8
    rbx = v5347;

    // 0x140dec0e3: add r8, rcx
    r8 = t69;

    // 0x140dec0e6: add rdi, rdx
    rdi = v5226;

    // 0x140dec0e9: imul r11, rax
    r11 = v5355;

    // 0x140dec0ed: add rdi, r11
    rdi = t70;

    // 0x140dec0f0: sub rbx, r11
    rbx = t71;

    // 0x140dec0f3: sub r8, r11
    r8 = t72;

    // 0x140dec0f6: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4294;

    // 0x140dec0fe: add rdi, rbx
    rdi = v5391;

    // 0x140dec101: sub r8, rbx
    r8 = v5407;

    // 0x140dec104: mov r13, r10
    r13 = v5051;

    // 0x140dec10b: add r8, rdi
    r8 = v5421;

    // 0x140dec10e: mov r10, qword ptr [rbp - 0x30]
    r10 = v2673;

    // 0x140dec112: mov rcx, qword ptr [rbp - 8]
    rcx = v5057;

    // 0x140dec11d: sub r9, rdx
    r9 = t73;

    // 0x140dec120: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3964;

    // 0x140dec124: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4721;

    // 0x140dec128: sub rcx, rbx
    rcx = t74;

    // 0x140dec12b: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4323;

    // 0x140dec12f: imul rcx, rdi
    rcx = v5489;

    // 0x140dec133: or rdi, r12
    rdi = v5497;

    // 0x140dec136: imul rdi, r9
    rdi = v5477;

    // 0x140dec13a: add rdi, rdx
    rdi = t75;

    // 0x140dec152: mov r9, qword ptr [rbp - 0x28]
    r9 = v2912;

    // 0x140dec166: mov r8, rax
    r8 = v5292;

    // 0x140dec169: imul r8, r9
    r8 = v5554;

    // 0x140dec170: mov r11, qword ptr [rbp - 0x90]
    r11 = v3571;

    // 0x140dec184: sub r9, r11
    r9 = v5594;

    // 0x140dec187: add r11, rdx
    r11 = v5568;

    // 0x140dec19b: add rdx, r9
    rdx = v5632;

    // 0x140dec1a5: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4607;

    // 0x140dec1b0: add rcx, rbx
    rcx = t76;

    // 0x140dec1ba: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4622;

    // 0x140dec1d2: add rdx, r15
    rdx = v5707;

    // 0x140dec1dc: or rax, r12
    rax = v5292;

    // 0x140dec1e9: imul rdx, rax
    rdx = v5741;

    // 0x140dec1fe: imul rcx, rax
    rcx = v5749;

    // 0x140dec213: sub rcx, rax
    rcx = v5757;

    // 0x140dec221: add rdx, rax
    rdx = v5787;

    // 0x140dec224: add rdx, rcx
    rdx = v5795;

    // 0x140dec238: mov r12, r10
    r12 = v5451;

    // 0x140dec242: pop rbp
    rbp = v2057;

    // 0x140a3356d: mov rbp, rsp
    rbp = v5844;

    // 0x140a33577: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140a3357f: mov rbx, qword ptr [r12 + 0x198]
    rbx = v5715;

    // 0x140a3359b: mov r11, r13
    r11 = v5879;

    // 0x140a335a1: mov rdx, r11
    rdx = v5883;

    // 0x140a335f9: mov r9, qword ptr [r12]
    r9 = v5453;

    // 0x140a33622: or r9, rcx
    r9 = v6026;

    // 0x140a33625: imul r8, r9
    r8 = v5903;

    // 0x140a3362f: mov rax, qword ptr [r12 + 8]
    rax = v5443;

    // 0x140a3363b: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140a3364d: mov r14, qword ptr [r12 + 0x50]
    r14 = v2054;

    // 0x140a33652: mov r15, qword ptr [r12 + 0x88]
    r15 = v5514;

    // 0x140a33661: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140a33670: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x140a3367c: mov rax, qword ptr [r12 + 0xf0]
    rax = v5636;

    // 0x140a33688: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140a33697: mov r10, qword ptr [r12 + 0x100]
    r10 = v5655;

    // 0x140a336a6: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x140a336b2: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x140a336be: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x140a336ca: mov rdx, qword ptr [r12 + 0x170]
    rdx = v5668;

    // 0x140a336f1: mov r8, r11
    r8 = v5883;

    // 0x140a33704: imul r10, r9
    r10 = v6271;

    // 0x140a33730: mov r8, r11
    r8 = v5883;

    // 0x140a33743: imul r10, r9
    r10 = v6344;

    // 0x140a33768: mov r8, r11
    r8 = v5883;

    // 0x140a3377b: imul r10, r9
    r10 = v6406;

    // 0x140a337a0: mov r8, r11
    r8 = v5883;

    // 0x140a337b3: imul r10, r9
    r10 = v6468;

    // 0x140a337d8: mov r8, r11
    r8 = v5883;

    // 0x140a337eb: imul r10, r9
    r10 = v6530;

    // 0x140a33802: mov r8, r11
    r8 = v5883;

    // 0x140a33815: imul r10, r9
    r10 = v6579;

    // 0x140a33830: mov r8, r11
    r8 = v5883;

    // 0x140a33843: imul r10, r9
    r10 = v6639;

    // 0x140a33861: mov r10, r11
    r10 = v5883;

    // 0x140a33895: mov r10, rbx
    r10 = v5868;

    // 0x140a338bc: mov r15, qword ptr [rbp - 0x110]
    r15 = v6120;

    // 0x140a338d6: imul rcx, r9
    rcx = v6699;

    // 0x140a338e1: imul rax, r9
    rax = v6797;

    // 0x140a33923: mov r13, r10
    r13 = v6738;

    // 0x140a33929: mov r8, r14
    r8 = v6105;

    // 0x140a3392c: sub r8, rsi
    r8 = t77;

    // 0x140a3392f: sub r8, rax
    r8 = t78;

    // 0x140a3393c: add r10, r8
    r10 = t79;

    // 0x140a33943: add r10, rax
    r10 = v6845;

    // 0x140a33963: mov rdx, qword ptr [rbp - 8]
    rdx = v5988;

    // 0x140a3397b: sub rax, r8
    rax = v6985;

    // 0x140a3398e: add r10, r8
    r10 = v7011;

    // 0x140a33991: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5958;

    // 0x140a33999: add r10, r9
    r10 = v7019;

    // 0x140a339c3: mov r9, r14
    r9 = v7065;

    // 0x140a339e7: mov r10, r15
    r10 = v6777;

    // 0x140a339f0: sub r9, r8
    r9 = v7112;

    // 0x140a33a14: sub r9, r8
    r9 = v7147;

    // 0x140a33a17: sub r9, r15
    r9 = v7159;

    // 0x140a33a27: add r8, rax
    r8 = v7054;

    // 0x140a33a2a: add r8, r15
    r8 = v7185;

    // 0x140a33a3e: add rax, r10
    rax = v7211;

    // 0x140a33a52: mov rax, r11
    rax = v5883;

    // 0x140a33a6c: add rcx, r8
    rcx = v7267;

    // 0x140a33a83: mov rax, r11
    rax = v5883;

    // 0x140a33a9d: add rcx, r8
    rcx = v7327;

    // 0x140a33ab4: mov rax, r11
    rax = v5883;

    // 0x140a33ace: add rcx, r8
    rcx = v7387;

    // 0x140a33ae2: mov rax, r11
    rax = v5883;

    // 0x140a33afc: add rcx, r8
    rcx = v7447;

    // 0x140a33b10: mov rax, r11
    rax = v5883;

    // 0x140a33b2a: add rcx, r8
    rcx = v7507;

    // 0x140a33b41: mov rax, r11
    rax = v5883;

    // 0x140a33b5b: add rcx, r8
    rcx = v7567;

    // 0x140a33b72: mov rax, r11
    rax = v5883;

    // 0x140a33b89: mov rcx, rsi
    rcx = v5866;

    // 0x140a33b96: add r9, r8
    r9 = v7640;

    // 0x140a33bad: mov rdx, r13
    rdx = v6899;

    // 0x140a33bc7: add rsi, rax
    rsi = v7700;

    // 0x140a33bdb: mov rax, qword ptr [rbp - 0x50]
    rax = v6092;

    // 0x140a33bdf: mov r10, rax
    r10 = v7729;

    // 0x140a33be9: mov rcx, r10
    rcx = v7740;

    // 0x140a33bf0: mov r8, r10
    r8 = v7740;

    // 0x140a33c0b: mov r12, rax
    r12 = v7729;

    // 0x140a33c0e: mov rsi, rax
    rsi = v7729;

    // 0x140a33c18: mov rcx, r12
    rcx = v7793;

    // 0x140a33c1f: mov rax, r12
    rax = v7793;

    // 0x140a33c51: mov r10, rsi
    r10 = v7784;

    // 0x140a33c5b: mov rcx, r10
    rcx = v7872;

    // 0x140a33c62: mov r15, r10
    r15 = v7872;

    // 0x140a33c8d: mov r15, rsi
    r15 = v7784;

    // 0x140a33c97: mov rcx, r15
    rcx = v7939;

    // 0x140a33c9e: mov r12, r15
    r12 = v7939;

    // 0x140a33cd3: mov r15, rsi
    r15 = v7784;

    // 0x140a33cdd: mov rcx, r15
    rcx = v8022;

    // 0x140a33ce4: mov r12, r15
    r12 = v8022;

    // 0x140a33cf8: mov r13, qword ptr [rbp - 0x60]
    r13 = v6211;

    // 0x140a33d26: mov rsi, rax
    rsi = v8105;

    // 0x140a33d33: mov r8, r14
    r8 = v7065;

    // 0x140a33d36: xor r8, rax
    r8 = v8111;

    // 0x140a33d3d: mov rcx, r8
    rcx = v8122;

    // 0x140a33d44: mov rdi, r8
    rdi = v8122;

    // 0x140a33d5b: mov r10, r14
    r10 = v7065;

    // 0x140a33d5e: xor r10, r9
    r10 = v8158;

    // 0x140a33d65: mov rcx, r10
    rcx = v8169;

    // 0x140a33d6c: mov r8, r10
    r8 = v8169;

    // 0x140a33d8e: mov r9, r14
    r9 = v7065;

    // 0x140a33d91: xor r9, rax
    r9 = v8220;

    // 0x140a33d98: mov rcx, r9
    rcx = v8231;

    // 0x140a33d9f: mov r10, r9
    r10 = v8231;

    // 0x140a33dcd: mov r11, rdx
    r11 = v7676;

    // 0x140a33de4: sub rax, rsi
    rax = v8318;

    // 0x140a33e09: mov r10, r14
    r10 = v7065;

    // 0x140a33e0c: xor r10, r9
    r10 = v8360;

    // 0x140a33e13: mov rcx, r10
    rcx = v8371;

    // 0x140a33e1a: mov r15, r10
    r15 = v8371;

    // 0x140a33e2e: mov r12, qword ptr [rbp - 0x68]
    r12 = v6185;

    // 0x140a33e32: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6599;

    // 0x140a33e64: mov rdx, r8
    rdx = v8458;

    // 0x140a33e75: xor r14, r8
    r14 = v8478;

    // 0x140a33e7c: mov rcx, r14
    rcx = v8487;

    // 0x140a33e83: mov r9, r14
    r9 = v8487;

    // 0x140a33e9e: add rax, rsi
    rax = v8109;

    // 0x140a33ea1: mov rcx, r9
    rcx = v8527;

    // 0x140a33ea4: sub rcx, rax
    rcx = v8553;

    // 0x140a33ec2: mov r12, qword ptr [rbp - 0x38]
    r12 = v6079;

    // 0x140a33ec6: mov r8, r12
    r8 = v8579;

    // 0x140a33ec9: xor r8, rdi
    r8 = t80;

    // 0x140a33ecc: imul r8, rdi
    r8 = t81;

    // 0x140a33ed0: mov rcx, r8
    rcx = v8590;

    // 0x140a33ed3: shr rcx, 0x3c
    rcx = t82;

    // 0x140a33ed7: mov r9, r8
    r9 = v8590;

    // 0x140a33eda: shr r9, 0x20
    r9 = t83;

    // 0x140a33ede: shr r9, cl
    r9 = t84;

    // 0x140a33ee1: add rsi, rax
    rsi = v8545;

    // 0x140a33ee4: xor r9, r8
    r9 = t85;

    // 0x140a33ee7: imul r9, rdi
    r9 = t86;

    // 0x140a33ef5: mov rdi, r12
    rdi = v8579;

    // 0x140a33ef8: xor rdi, rax
    rdi = t87;

    // 0x140a33efb: imul rdi, rax
    rdi = t88;

    // 0x140a33eff: mov rcx, rdi
    rcx = v8649;

    // 0x140a33f02: shr rcx, 0x3c
    rcx = t89;

    // 0x140a33f06: mov r8, rdi
    r8 = v8649;

    // 0x140a33f09: shr r8, 0x20
    r8 = t90;

    // 0x140a33f0d: shr r8, cl
    r8 = t91;

    // 0x140a33f10: xor r8, rdi
    r8 = t92;

    // 0x140a33f13: imul r8, rax
    r8 = t93;

    // 0x140a33f17: xor r8, r9
    r8 = t94;

    // 0x140a33f24: xor rax, r8
    rax = t95;

    // 0x140a33f31: mov r10, r12
    r10 = v8579;

    // 0x140a33f34: xor r10, r8
    r10 = t96;

    // 0x140a33f37: imul r10, r8
    r10 = t97;

    // 0x140a33f3b: mov rcx, r10
    rcx = v8716;

    // 0x140a33f3e: shr rcx, 0x3c
    rcx = t98;

    // 0x140a33f42: mov rdi, r10
    rdi = v8716;

    // 0x140a33f45: shr rdi, 0x20
    rdi = t99;

    // 0x140a33f49: shr rdi, cl
    rdi = t100;

    // 0x140a33f4c: xor rdi, r10
    rdi = t101;

    // 0x140a33f4f: imul rdi, r8
    rdi = t102;

    // 0x140a33f53: xor rdi, r9
    rdi = t103;

    // 0x140a33f60: mov r10, r12
    r10 = v8579;

    // 0x140a33f63: mov r14, r12
    r14 = v8579;

    // 0x140a33f66: xor r10, r8
    r10 = t104;

    // 0x140a33f69: imul r10, r8
    r10 = t105;

    // 0x140a33f6d: mov rcx, r10
    rcx = v8776;

    // 0x140a33f70: shr rcx, 0x3c
    rcx = t106;

    // 0x140a33f74: mov rbx, r10
    rbx = v8776;

    // 0x140a33f77: shr rbx, 0x20
    rbx = t107;

    // 0x140a33f7b: shr rbx, cl
    rbx = t108;

    // 0x140a33f88: xor rcx, rdi
    rcx = t109;

    // 0x140a33f8b: or rcx, rax
    rcx = t110;

    // 0x140a33f8e: xor rbx, r10
    rbx = t111;

    // 0x140a33f91: imul rbx, r8
    rbx = t112;

    // 0x140a33f95: xor rbx, r9
    rbx = t113;

    // 0x140a33fa2: xor rax, rbx
    rax = t114;

    // 0x140a33fa5: mov r10, qword ptr [rbp - 8]
    r10 = v5988;

    // 0x140a33fac: mov rdx, r11
    rdx = v8296;

    // 0x140a33fc2: mov r12, rsi
    r12 = v8619;

    // 0x140a33fc5: sub r11, rsi
    r11 = v8872;

    // 0x140a33fd8: or rax, rcx
    rax = t115;

    // 0x140a33fdb: sete sil
    rsi = t116;

    // 0x140a33fdf: mov rbx, rsi
    rbx = v8915;

    // 0x140a33fec: mov r8, r14
    r8 = v8767;

    // 0x140a33fef: xor r8, rax
    r8 = t117;

    // 0x140a33ff2: imul r8, rax
    r8 = t118;

    // 0x140a33ff6: mov rcx, r8
    rcx = v8930;

    // 0x140a33ff9: shr rcx, 0x3c
    rcx = t119;

    // 0x140a33ffd: mov rsi, r8
    rsi = v8930;

    // 0x140a34000: shr rsi, 0x20
    rsi = t120;

    // 0x140a34004: shr rsi, cl
    rsi = t121;

    // 0x140a3400a: mov r14, rbx
    r14 = v8959;

    // 0x140a34014: xor rsi, r8
    rsi = t122;

    // 0x140a34017: imul rsi, rax
    rsi = t123;

    // 0x140a3401b: xor rsi, r9
    rsi = t124;

    // 0x140a34025: mov rax, rsi
    rax = v8990;

    // 0x140a34028: sub rax, r12
    rax = v9008;

    // 0x140a3402b: sub rax, r11
    rax = v9010;

    // 0x140a34038: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6146;

    // 0x140a3403c: mov r9, rsi
    r9 = v9028;

    // 0x140a3403f: xor r9, r8
    r9 = v9026;

    // 0x140a34046: mov rcx, r9
    rcx = v9039;

    // 0x140a3404d: mov r10, r9
    r10 = v9039;

    // 0x140a34061: add rdi, rax
    rdi = t125;

    // 0x140a34075: mov r8, rsi
    r8 = v9028;

    // 0x140a34078: xor r8, rax
    r8 = v9089;

    // 0x140a3407f: mov rcx, r8
    rcx = v9100;

    // 0x140a34086: mov r9, r8
    r9 = v9100;

    // 0x140a340b1: mov r10, rsi
    r10 = v9028;

    // 0x140a340b4: xor r10, rax
    r10 = v9156;

    // 0x140a340bb: mov rcx, r10
    rcx = v9167;

    // 0x140a340c2: mov rbx, r10
    rbx = v9167;

    // 0x140a340e7: mov r13, qword ptr [rbp - 0x10]
    r13 = v5958;

    // 0x140a340f5: add rax, r12
    rax = v8874;

    // 0x140a34102: sub rbx, rax
    rbx = v9248;

    // 0x140a34125: mov r14, rsi
    r14 = v9028;

    // 0x140a34128: xor r14, r10
    r14 = v9284;

    // 0x140a3412f: mov rcx, r14
    rcx = v9295;

    // 0x140a34136: mov r15, r14
    r15 = v9295;

    // 0x140a3415f: mov r15, rdx
    r15 = v9366;

    // 0x140a3416c: xor rsi, rdx
    rsi = v9370;

    // 0x140a34173: mov rcx, rsi
    rcx = v9379;

    // 0x140a3417a: mov r14, rsi
    r14 = v9379;

    // 0x140a341a3: mov rcx, r14
    rcx = v9439;

    // 0x140a341a6: sub rcx, r12
    rcx = v9457;

    // 0x140a341a9: sub rcx, r11
    rcx = v9459;

    // 0x140a341ac: sub rcx, rdi
    rcx = v9467;

    // 0x140a341af: sub rcx, rbx
    rcx = v9475;

    // 0x140a341bf: add rax, qword ptr [rbp - 0x120]
    rax = v6001;

    // 0x140a341c6: add rax, rbx
    rax = v9501;

    // 0x140a341da: add rcx, rdx
    rcx = v9519;

    // 0x140a341f5: imul rax, qword ptr [rbp - 0x28]
    rax = t126;

    // 0x140a341fa: mov rcx, rax
    rcx = v9570;

    // 0x140a341fd: mov r10, qword ptr [rbp - 0x38]
    r10 = v6079;

    // 0x140a34201: or rcx, r10
    rcx = t127;

    // 0x140a34204: lea r8, [rax + r10]
    r8 = t128;

    // 0x140a34208: mov rsi, r8
    rsi = v9585;

    // 0x140a3420b: sub r8, rcx
    r8 = t129;

    // 0x140a3420e: mov rdx, r8
    rdx = v9589;

    // 0x140a34211: lea edi, [rax + 1]
    rdi = t130;

    // 0x140a3421b: lea rcx, [rdi + r8]
    rcx = t131;

    // 0x140a3421f: and r8d, edi
    r8 = t132;

    // 0x140a34222: mov rdi, rcx
    rdi = v9613;

    // 0x140a34225: sub rcx, r8
    rcx = t133;

    // 0x140a34232: mov r15, qword ptr [rbp - 0x100]
    r15 = v6066;

    // 0x140a34239: imul r13, r15
    r13 = t134;

    // 0x140a34247: mov r11, r15
    r11 = v9635;

    // 0x140a3424a: imul r11, r12
    r11 = t135;

    // 0x140a34258: mov r9, r10
    r9 = v9576;

    // 0x140a3425b: and r9, r8
    r9 = t136;

    // 0x140a3425e: and rsi, r8
    rsi = t137;

    // 0x140a34261: and rdx, r8
    rdx = t138;

    // 0x140a34264: and rdi, r8
    rdi = t139;

    // 0x140a34267: shr r10, 0x24
    r10 = t140;

    // 0x140a3426b: shr rax, 0x24
    rax = t141;

    // 0x140a3426f: mov ebx, eax
    rbx = t142;

    // 0x140a34271: or ebx, r10d
    rbx = t143;

    // 0x140a3427a: seta r14b
    r14 = t144;

    // 0x140a34284: seta r9b
    r9 = t145;

    // 0x140a34288: and rcx, r8
    rcx = t146;

    // 0x140a3428e: adc r9d, ebx
    r9 = t147;

    // 0x140a34291: add eax, r10d
    rax = t148;

    // 0x140a34297: adc eax, r14d
    rax = t149;

    // 0x140a3429a: sub eax, r9d
    rax = t150;

    // 0x140a3429d: shl rax, 0x24
    rax = t151;

    // 0x140a342a1: add rcx, r11
    rcx = t152;

    // 0x140a342a4: add rcx, rax
    rcx = t153;

    // 0x140a342ac: add r13, rcx
    r13 = v9637;

    // 0x140a342b2: imul r12, r15
    r12 = t154;

    // 0x140a342b6: sub r12, rcx
    r12 = v9841;

    // 0x140a342bd: sub r11, rcx
    r11 = v9645;

    // 0x140a342d1: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6224;

    // 0x140a342d5: mov ecx, edi
    rcx = t155;

    // 0x140a342d7: and ecx, edx
    rcx = t156;

    // 0x140a342de: mov eax, edi
    rax = t157;

    // 0x140a342e0: and eax, esi
    rax = t158;

    // 0x140a342e2: add eax, eax
    rax = t159;

    // 0x140a342e4: add esi, edi
    rsi = t160;

    // 0x140a342e6: and esi, edx
    rsi = t161;

    // 0x140a342e8: neg eax
    rax = t162;

    // 0x140a342ea: lea ebx, [rdi + rax]
    rbx = t163;

    // 0x140a342ed: add ebx, 0x4cc6c
    rbx = t164;

    // 0x140a342f3: and ebx, edx
    rbx = t165;

    // 0x140a342f5: mov rax, rdi
    rax = v9889;

    // 0x140a342f8: shr rax, 0x15
    rax = t166;

    // 0x140a342fc: mov r15d, eax
    r15 = t167;

    // 0x140a342ff: and r15d, edx
    r15 = t168;

    // 0x140a34302: mov rdx, rdi
    rdx = v9889;

    // 0x140a34305: mov r14, rdi
    r14 = v9889;

    // 0x140a34308: shr rdx, 0x14
    rdx = t169;

    // 0x140a3430c: and edx, 0x902ea
    rdx = t170;

    // 0x140a34317: seta r10b
    r10 = t171;

    // 0x140a34325: mov r9, qword ptr [rbp - 0x70]
    r9 = v6198;

    // 0x140a34329: mov r8, qword ptr [rbp - 0xb0]
    r8 = v6659;

    // 0x140a34336: adc eax, 0x48175
    rax = t172;

    // 0x140a3433b: mov r8, qword ptr [rbp - 0xf8]
    r8 = v6717;

    // 0x140a34342: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6749;

    // 0x140a34349: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6805;

    // 0x140a34354: mov ecx, eax
    rcx = t172;

    // 0x140a34356: sub ecx, edx
    rcx = t173;

    // 0x140a34358: sub ecx, r10d
    rcx = t174;

    // 0x140a3435b: mov esi, ecx
    rsi = t174;

    // 0x140a3435d: shl rcx, 0x15
    rcx = t175;

    // 0x140a34361: or rbx, rcx
    rbx = t176;

    // 0x140a34369: and esi, edi
    rsi = t177;

    // 0x140a3436b: mov r9, r14
    r9 = v9992;

    // 0x140a3436e: mov rcx, r14
    rcx = v9992;

    // 0x140a34371: shr rcx, 0x2a
    rcx = t178;

    // 0x140a34375: mov r12d, ecx
    r12 = t179;

    // 0x140a34378: and r12d, edi
    r12 = t180;

    // 0x140a3437b: shr r9, 0x29
    r9 = t181;

    // 0x140a3437f: and r9d, 0x3ef8
    r9 = t182;

    // 0x140a34386: and eax, edi
    rax = t183;

    // 0x140a3438d: seta r14b
    r14 = t184;

    // 0x140a34391: or edx, r10d
    rdx = t185;

    // 0x140a34394: neg edx
    rdx = t186;

    // 0x140a3439e: sete dil
    rdi = t187;

    // 0x140a343a2: mov esi, edi
    rsi = t188;

    // 0x140a343a4: and esi, r10d
    rsi = t189;

    // 0x140a343a7: or esi, r14d
    rsi = t190;

    // 0x140a343ad: adc ecx, 0x101f7c
    rcx = t191;

    // 0x140a343bd: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6824;

    // 0x140a343cf: and rdx, rbx
    rdx = t192;

    // 0x140a343d2: mov r8d, ecx
    r8 = t191;

    // 0x140a343d5: sub r8d, r9d
    r8 = t193;

    // 0x140a343d8: sub r8d, esi
    r8 = t194;

    // 0x140a343db: mov ebx, r8d
    rbx = t194;

    // 0x140a343de: shl r8, 0x2a
    r8 = t195;

    // 0x140a343e2: or rdx, r8
    rdx = t196;

    // 0x140a343e5: mov rax, qword ptr [rbp - 0x28]
    rax = v6224;

    // 0x140a343e9: mov r8, rax
    r8 = v10314;

    // 0x140a343ec: shr r8, 0x3e
    r8 = t197;

    // 0x140a343f0: shr rax, 0x3f
    rax = t198;

    // 0x140a343f4: xor eax, r8d
    rax = t199;

    // 0x140a343fd: and ebx, r8d
    rbx = t200;

    // 0x140a34400: and ecx, r8d
    rcx = t201;

    // 0x140a34406: seta r8b
    r8 = t202;

    // 0x140a3440a: xor r8b, al
    r8 = t203;

    // 0x140a3440f: seta cl
    rcx = t204;

    // 0x140a3441c: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v7033;

    // 0x140a34423: mov r15, qword ptr [rbp - 0x30]
    r15 = v7215;

    // 0x140a3442b: and dil, r10b
    rdi = t205;

    // 0x140a3442e: or r14b, dil
    r14 = t206;

    // 0x140a34431: or esi, r9d
    rsi = t207;

    // 0x140a3443e: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7275;

    // 0x140a3445a: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7335;

    // 0x140a34476: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7395;

    // 0x140a3448f: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7455;

    // 0x140a344a5: mov rsi, qword ptr [rbp - 0x150]
    rsi = v7515;

    // 0x140a344ba: mov rsi, qword ptr [rbp - 0x148]
    rsi = v7575;

    // 0x140a344d6: mov rsi, qword ptr [rbp - 0x140]
    rsi = v7648;

    // 0x140a344e5: sete al
    rax = t208;

    // 0x140a344e8: and al, r14b
    rax = t209;

    // 0x140a344eb: or al, cl
    rax = t210;

    // 0x140a344ed: xor al, r8b
    rax = t211;

    // 0x140a344f0: movzx eax, al
    rax = t212;

    // 0x140a344f3: shl rax, 0x3f
    rax = t213;

    // 0x140a344f7: btr rdx, 0x3f
    rdx = t214;

    // 0x140a344fc: add rdx, r11
    rdx = t215;

    // 0x140a344ff: add rdx, rax
    rdx = t216;

    // 0x140a34502: mov r8, qword ptr [rbp - 0x128]
    r8 = v9872;

    // 0x140a34509: sub rdx, r8
    rdx = v10577;

    // 0x140a3450c: mov r10, qword ptr [rbp - 0xf0]
    r10 = v8884;

    // 0x140a3451b: add r13, rax
    r13 = v9826;

    // 0x140a3451e: mov rdi, qword ptr [rbp - 8]
    rdi = v9845;

    // 0x140a34522: sub rdi, rax
    rdi = v10611;

    // 0x140a34525: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v8296;

    // 0x140a34534: mov rax, qword ptr [rbp - 0x20]
    rax = v6146;

    // 0x140a34542: add r11, rax
    r11 = v9864;

    // 0x140a34545: sub r11, r8
    r11 = v10660;

    // 0x140a34548: sub r11, rdx
    r11 = v10668;

    // 0x140a3454b: mov rcx, rdi
    rcx = v10613;

    // 0x140a3454e: mov rax, rdi
    rax = v10613;

    // 0x140a34551: mov r14, qword ptr [rbp - 0xc8]
    r14 = v8959;

    // 0x140a3455c: add r13, rax
    r13 = v10603;

    // 0x140a3455f: sub r11, rax
    r11 = v10676;

    // 0x140a34562: sub rcx, rax
    rcx = v10684;

    // 0x140a34565: mov rax, rcx
    rax = v10710;

    // 0x140a34568: mov r15, qword ptr [rbp - 0xd0]
    r15 = v9258;

    // 0x140a34573: add r13, r11
    r13 = v10694;

    // 0x140a34576: sub rax, r11
    rax = v10718;

    // 0x140a34579: mov r11, qword ptr [rbp - 0xc0]
    r11 = v9410;

    // 0x140a34584: add rax, r13
    rax = v10726;

    // 0x140a34598: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6079;

    // 0x140a3459c: mov rcx, rdi
    rcx = v10776;

    // 0x140a3459f: mov rbx, qword ptr [rbp - 0x158]
    rbx = v5866;

    // 0x140a345a6: sub rcx, rbx
    rcx = t217;

    // 0x140a345a9: sub rcx, rax
    rcx = t218;

    // 0x140a345b6: add rdx, rcx
    rdx = t219;

    // 0x140a345bb: mov r13, rsi
    r13 = v10621;

    // 0x140a345ca: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5928;

    // 0x140a345d1: or rcx, rsi
    rcx = v10834;

    // 0x140a345d4: or rcx, r11
    rcx = v10836;

    // 0x140a345d7: imul rcx, rdx
    rcx = v10800;

    // 0x140a345eb: add rdx, rcx
    rdx = t220;

    // 0x140a345f5: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6092;

    // 0x140a345f9: sub rcx, r9
    rcx = v10891;

    // 0x140a345fc: mov r12, qword ptr [rbp - 0x18]
    r12 = v8458;

    // 0x140a34600: mov r8, r12
    r8 = v10901;

    // 0x140a34603: or r8, qword ptr [rbp - 0x58]
    r8 = v8300;

    // 0x140a34607: mov rax, rcx
    rax = v10893;

    // 0x140a3460a: mov rsi, rcx
    rsi = v10893;

    // 0x140a34611: sub rdi, r9
    rdi = v10776;

    // 0x140a34618: sub rdi, rax
    rdi = v10920;

    // 0x140a3461b: sub rsi, rax
    rsi = v10914;

    // 0x140a34622: add rcx, rdi
    rcx = v10946;

    // 0x140a34625: mov rax, rsi
    rax = v10938;

    // 0x140a34628: sub rax, rdi
    rax = v10958;

    // 0x140a3462b: or r11, r15
    r11 = v10720;

    // 0x140a34635: or r11, r14
    r11 = v10688;

    // 0x140a3463c: mov rsi, r11
    rsi = v10986;

    // 0x140a3463f: add rax, rcx
    rax = v10950;

    // 0x140a34656: mov rdx, qword ptr [rbp - 0x108]
    rdx = v6105;

    // 0x140a3465d: mov rdi, qword ptr [rbp - 0x78]
    rdi = v10519;

    // 0x140a34661: sub rdx, rdi
    rdx = v11035;

    // 0x140a34664: mov rcx, rdx
    rcx = v11039;

    // 0x140a34667: mov r11, r8
    r11 = v10905;

    // 0x140a3466e: sub rax, rdi
    rax = v11027;

    // 0x140a34671: sub rax, rcx
    rax = v11055;

    // 0x140a34685: sub rdx, rcx
    rdx = v11039;

    // 0x140a3468c: add rax, r8
    rax = v11091;

    // 0x140a3468f: sub rdx, r8
    rdx = v11083;

    // 0x140a3469a: add rdx, rax
    rdx = v11095;

    // 0x140a346a1: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6107;

    // 0x140a346a8: mov rdi, qword ptr [rbp - 0x30]
    rdi = v10479;

    // 0x140a346ac: sub rdx, rdi
    rdx = v11145;

    // 0x140a346af: mov rax, rdx
    rax = v11149;

    // 0x140a346b6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6224;

    // 0x140a346ba: sub rcx, rdi
    rcx = v11163;

    // 0x140a346bd: add rdi, rax
    rdi = v11159;

    // 0x140a346c0: sub rcx, rax
    rcx = v11165;

    // 0x140a346c3: sub rdx, rax
    rdx = v11149;

    // 0x140a346ca: add rdi, rcx
    rdi = v11197;

    // 0x140a346cd: sub rdx, rcx
    rdx = v11189;

    // 0x140a346d4: add rdx, rdi
    rdx = v11201;

    // 0x140a346db: mov r8, qword ptr [rbp - 0x20]
    r8 = v6146;

    // 0x140a346f1: mov rcx, r15
    rcx = v11262;

    // 0x140a34700: or rax, rcx
    rax = v11272;

    // 0x140a34703: mov r14, qword ptr [rbp - 0x48]
    r14 = v6133;

    // 0x140a34707: mov rdx, qword ptr [rbp - 0x130]
    rdx = v9600;

    // 0x140a3470e: sub r14, rdx
    r14 = t221;

    // 0x140a34711: mov r9, qword ptr [rbp - 0x180]
    r9 = v6869;

    // 0x140a34718: or r9, qword ptr [rbp - 0x40]
    r9 = v11307;

    // 0x140a3471c: or r9, r10
    r9 = v11309;

    // 0x140a3471f: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v8959;

    // 0x140a34726: or r9, rsi
    r9 = v11316;

    // 0x140a34729: or r9, r12
    r9 = v11325;

    // 0x140a3472c: imul r9, r14
    r9 = v11299;

    // 0x140a34789: sub rax, rdx
    rax = t222;

    // 0x140a3478c: add rax, r15
    rax = v11478;

    // 0x140a3478f: lea rcx, [r9 + rdx]
    rcx = t223;

    // 0x140a34793: sub rax, r9
    rax = t224;

    // 0x140a34796: sub r14, r9
    r14 = t225;

    // 0x140a34799: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v9258;

    // 0x140a347a4: add rcx, rax
    rcx = v11494;

    // 0x140a347a7: sub r14, rax
    r14 = v11504;

    // 0x140a347aa: mov r15, qword ptr [rbp - 0xc0]
    r15 = v9410;

    // 0x140a347b5: add r14, rcx
    r14 = v11518;

    // 0x140a347b8: mov rax, r11
    rax = v11049;

    // 0x140a347db: mov rax, r8
    rax = v11240;

    // 0x140a347de: add rcx, r8
    rcx = v11240;

    // 0x140a347e1: mov r8, rcx
    r8 = v11568;

    // 0x140a347e4: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6717;

    // 0x140a347eb: sub rcx, rax
    rcx = v11578;

    // 0x140a347ee: add rcx, rdi
    rcx = v11580;

    // 0x140a347f1: mov r9, rdi
    r9 = v11562;

    // 0x140a347f4: sub rdi, rax
    rdi = v11562;

    // 0x140a347f7: add rdi, qword ptr [rbp - 0x90]
    rdi = v10642;

    // 0x140a34802: add r8, rcx
    r8 = v11614;

    // 0x140a34805: sub r9, rcx
    r9 = v11596;

    // 0x140a34808: sub rdi, rcx
    rdi = v11606;

    // 0x140a3480b: mov rax, r9
    rax = v11626;

    // 0x140a34812: add r8, rax
    r8 = v11644;

    // 0x140a34815: sub rdi, rax
    rdi = v11634;

    // 0x140a34818: sub r9, rax
    r9 = v11626;

    // 0x140a3481f: add r8, rdi
    r8 = v11672;

    // 0x140a34822: sub r9, rdi
    r9 = v11664;

    // 0x140a34829: add r9, r8
    r9 = v11676;

    // 0x140a3482c: mov rax, qword ptr [rbp - 0xe0]
    rax = v6159;

    // 0x140a34833: mov rdx, qword ptr [rbp - 0x98]
    rdx = v10502;

    // 0x140a3483a: sub rax, rdx
    rax = v11704;

    // 0x140a3483d: mov rdi, r10
    rdi = v10595;

    // 0x140a34840: mov r12, r10
    r12 = v10595;

    // 0x140a34843: mov rbx, qword ptr [rbp - 0x58]
    rbx = v8300;

    // 0x140a34847: or rdi, rbx
    rdi = v11720;

    // 0x140a3484a: or rdi, rsi
    rdi = v11323;

    // 0x140a3484d: mov r8, qword ptr [rbp - 0x88]
    r8 = v10968;

    // 0x140a34854: or rdi, r8
    rdi = v11736;

    // 0x140a34857: mov r10, qword ptr [rbp - 0x18]
    r10 = v8458;

    // 0x140a3485b: or rdi, r10
    rdi = v11745;

    // 0x140a34862: add rax, rdx
    rax = v11706;

    // 0x140a3486c: mov rax, qword ptr [rbp - 0xe8]
    rax = v6026;

    // 0x140a34873: or rax, qword ptr [rbp - 0x40]
    rax = v11777;

    // 0x140a34877: or rax, rsi
    rax = v11779;

    // 0x140a3487a: mov rdx, rsi
    rdx = v11323;

    // 0x140a3487d: or rax, r8
    rax = v11786;

    // 0x140a34880: mov rcx, qword ptr [rbp - 0x198]
    rcx = v6172;

    // 0x140a34887: mov r8, qword ptr [rbp - 0x100]
    r8 = v6066;

    // 0x140a3488e: sub rcx, r8
    rcx = t226;

    // 0x140a34891: imul rax, rcx
    rax = v11806;

    // 0x140a34895: add rax, r8
    rax = t227;

    // 0x140a3489f: mov rax, qword ptr [rbp - 0x68]
    rax = v6185;

    // 0x140a348a3: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v10445;

    // 0x140a348aa: sub rax, rcx
    rax = v11837;

    // 0x140a348b1: add rax, rcx
    rax = v11839;

    // 0x140a348b8: mov r8, qword ptr [rbp - 0x108]
    r8 = v6105;

    // 0x140a348bf: mov rax, qword ptr [rbp - 0xa8]
    rax = v10428;

    // 0x140a348c6: sub r8, rax
    r8 = v11872;

    // 0x140a348cd: add r8, rax
    r8 = v11874;

    // 0x140a348d0: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6198;

    // 0x140a348d4: sub rcx, r8
    rcx = v11896;

    // 0x140a348d7: mov rax, rcx
    rax = v11898;

    // 0x140a348de: mov r10, qword ptr [rbp - 0x48]
    r10 = v6133;

    // 0x140a348e2: sub r10, r8
    r10 = v11912;

    // 0x140a348e5: add r8, rax
    r8 = v11908;

    // 0x140a348e8: sub r10, rax
    r10 = v11914;

    // 0x140a348eb: sub rcx, rax
    rcx = v11898;

    // 0x140a348f2: add r8, r10
    r8 = v11946;

    // 0x140a348f5: sub rcx, r10
    rcx = v11938;

    // 0x140a348fd: add rcx, r8
    rcx = v11950;

    // 0x140a34904: mov rax, qword ptr [rbp - 0x60]
    rax = v6211;

    // 0x140a34908: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v10462;

    // 0x140a3490f: sub rax, rcx
    rax = v11989;

    // 0x140a34916: add rax, rcx
    rax = v11991;

    // 0x140a3491d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6224;

    // 0x140a34921: mov rsi, r11
    rsi = v11049;

    // 0x140a34928: mov rax, qword ptr [rbp - 0x10]
    rax = v9550;

    // 0x140a34930: mov rdi, rsi
    rdi = v12028;

    // 0x140a34963: mov rax, rsi
    rax = v12053;

    // 0x140a34966: sub rax, rcx
    rax = t228;

    // 0x140a3496d: add r8, rax
    r8 = t229;

    // 0x140a34974: sub rsi, r8
    rsi = v12053;

    // 0x140a34977: mov rax, rsi
    rax = v12109;

    // 0x140a34982: mov rcx, qword ptr [rbp - 0x118]
    rcx = v6107;

    // 0x140a34989: mov eax, ecx
    rax = t230;

    // 0x140a34990: and eax, edx
    rax = t231;

    // 0x140a34992: mov edi, ecx
    rdi = t232;

    // 0x140a34994: and edi, 0x37d401
    rdi = t233;

    // 0x140a3499a: add edi, edi
    rdi = t234;

    // 0x140a3499c: lea r15d, [rcx - 0x482bff]
    r15 = t235;

    // 0x140a349a3: and r15d, edx
    r15 = t236;

    // 0x140a349a6: neg edi
    rdi = t237;

    // 0x140a349a8: lea r11d, [rcx + rdi]
    r11 = t238;

    // 0x140a349ac: add r11d, 0xffb7d401
    r11 = t239;

    // 0x140a349b3: and r11d, edx
    r11 = t240;

    // 0x140a349b6: mov rdi, rcx
    rdi = v12134;

    // 0x140a349b9: shr rdi, 0x18
    rdi = t241;

    // 0x140a349bd: mov ebx, edi
    rbx = t242;

    // 0x140a349bf: and ebx, edx
    rbx = t243;

    // 0x140a349c7: mov r12, rcx
    r12 = v12134;

    // 0x140a349ca: shr r12, 0x17
    r12 = t244;

    // 0x140a349ce: and r12d, 0x1c24a1
    r12 = t245;

    // 0x140a349db: seta r13b
    r13 = t246;

    // 0x140a349e2: adc edi, 0xe1250
    rdi = t247;

    // 0x140a349e8: mov eax, edi
    rax = t247;

    // 0x140a349ea: sub eax, r12d
    rax = t248;

    // 0x140a349ed: sub eax, r13d
    rax = t249;

    // 0x140a349f0: mov edx, eax
    rdx = t249;

    // 0x140a349f2: shl rax, 0x18
    rax = t250;

    // 0x140a349f6: or r11, rax
    r11 = t251;

    // 0x140a349f9: and edx, r10d
    rdx = t252;

    // 0x140a349fc: and edi, r10d
    rdi = t253;

    // 0x140a349ff: mov r10, rcx
    r10 = v12134;

    // 0x140a34a02: mov r15, rcx
    r15 = v12134;

    // 0x140a34a05: shr r15, 0x30
    r15 = t254;

    // 0x140a34a09: shr r10, 0x2f
    r10 = t255;

    // 0x140a34a0d: and r10d, 0x1b308
    r10 = t256;

    // 0x140a34a18: seta cl
    rcx = t257;

    // 0x140a34a1d: add r12d, r13d
    r12 = t258;

    // 0x140a34a20: sete al
    rax = t259;

    // 0x140a34a23: and eax, r13d
    rax = t260;

    // 0x140a34a26: or eax, ecx
    rax = t261;

    // 0x140a34a28: or eax, r10d
    rax = t262;

    // 0x140a34a37: mov rdx, qword ptr [rbp - 0x190]
    rdx = v7708;

    // 0x140a34a42: mov r12, qword ptr [rbp - 0x188]
    r12 = v5829;

    // 0x140a34a49: mov rbx, qword ptr [rbp - 0x138]
    rbx = v9531;

    // 0x140a34a54: mov rcx, qword ptr [rbp - 8]
    rcx = v10748;

    // 0x140a34a5d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10872;

    // 0x140a34a69: mov rcx, qword ptr [rbp - 0x50]
    rcx = v10999;

    // 0x140a34a72: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11126;

    // 0x140a34a7b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11221;

    // 0x140a34a97: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v11758;

    // 0x140a34aa6: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v11818;

    // 0x140a34ab5: mov rcx, qword ptr [rbp - 0x68]
    rcx = v11853;

    // 0x140a34ac1: mov rcx, qword ptr [rbp - 0x70]
    rcx = v11970;

    // 0x140a34acd: mov rcx, qword ptr [rbp - 0x60]
    rcx = v12005;

    // 0x140a34ad9: adc r15w, 0
    r15 = t263;

    // 0x140a34ade: sub r15d, eax
    r15 = t264;

    // 0x140a34aeb: and r11, rax
    r11 = t265;

    // 0x140a34aee: add r11, qword ptr [rbp - 0x48]
    r11 = t266;

    // 0x140a34af2: add r15d, 0xffffd984
    r15 = t267;

    // 0x140a34af9: shl r15, 0x30
    r15 = t268;

    // 0x140a34afd: sub r11, r8
    r11 = v12626;

    // 0x140a34b00: add r11, r15
    r11 = t269;

    // 0x140a34b03: mov rax, qword ptr [rbp - 0x10]
    rax = v12034;

    // 0x140a34b07: add rax, qword ptr [rbp - 0x28]
    rax = v6224;

    // 0x140a34b0b: add rax, r8
    rax = v12668;

    // 0x140a34b0e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12119;

    // 0x140a34b12: sub r11, rcx
    r11 = v12658;

    // 0x140a34b15: sub rsi, rcx
    rsi = v12109;

    // 0x140a34b18: add rax, rcx
    rax = v12676;

    // 0x140a34b1b: mov r14, qword ptr [rbp - 0xd0]
    r14 = v9258;

    // 0x140a34b26: sub rsi, r11
    rsi = v12694;

    // 0x140a34b29: add rax, r11
    rax = v12702;

    // 0x140a34b2c: mov r11, qword ptr [rbp - 0xc0]
    r11 = v9410;

    // 0x140a34b37: add rax, rsi
    rax = v12724;

    // 0x140a34b4c: mov r8, qword ptr [rbp - 0xd8]
    r8 = v8296;

    // 0x140a34b56: mov r9, qword ptr [rbp - 0x110]
    r9 = v6120;

    // 0x140a34b60: sub rcx, rdi
    rcx = v12770;

    // 0x140a34b70: mov r13, qword ptr [rbp - 0x58]
    r13 = v8300;

    // 0x140a34b78: add rax, rdi
    rax = v12431;

    // 0x140a34b8c: mov rdi, qword ptr [rbp - 0x120]
    rdi = v6001;

    // 0x140a34b93: mov rdx, rdi
    rdx = v12820;

    // 0x140a34b96: sub rdx, rax
    rdx = v12822;

    // 0x140a34b9c: add rdx, qword ptr [rbp - 0x168]
    rdx = t270;

    // 0x140a34ba3: mov r15, qword ptr [rbp - 0x18]
    r15 = v8458;

    // 0x140a34bab: sub rdx, rcx
    rdx = v12840;

    // 0x140a34bb8: add rsi, rdx
    rsi = t271;

    // 0x140a34bbe: mov rdx, rdi
    rdx = v12872;

    // 0x140a34bc1: sub rdx, rax
    rdx = v12880;

    // 0x140a34bcb: add rax, rcx
    rax = v12850;

    // 0x140a34bce: sub rdx, rcx
    rdx = v12890;

    // 0x140a34bd1: mov r10, qword ptr [rbp - 0xc8]
    r10 = v8959;

    // 0x140a34bdc: add rax, rsi
    rax = v12916;

    // 0x140a34bdf: sub rdx, rsi
    rdx = v12906;

    // 0x140a34bf3: add rcx, rax
    rcx = v12920;

    // 0x140a34c15: mov rdx, rdi
    rdx = v12872;

    // 0x140a34c38: mov rdi, r13
    rdi = v12796;

    // 0x140a34c3f: add rdx, rsi
    rdx = v13010;

    // 0x140a34c4a: add rcx, qword ptr [rbp - 0x178]
    rcx = v12982;

    // 0x140a34c7f: add rcx, rdi
    rcx = v13074;

    // 0x140a34c86: sub rdi, rcx
    rdi = v13070;

    // 0x140a34c93: add rdx, rdi
    rdx = v13096;

    // 0x140a34c9e: sub rdi, rdx
    rdi = v13088;

    // 0x140a34cab: add rsi, rdi
    rsi = v13118;

    // 0x140a34cb2: sub rdi, rsi
    rdi = v13110;

    // 0x140a34cb5: mov r10, rdi
    r10 = v13132;

    // 0x140a34cc2: add rdi, r10
    rdi = v13142;

    // 0x140a34cc9: sub r10, rdi
    r10 = v13140;

    // 0x140a34cd6: add r8, r10
    r8 = v13164;

    // 0x140a34cdd: add rax, r9
    rax = v12768;

    // 0x140a34ce0: add rax, rcx
    rax = v13178;

    // 0x140a34ce3: add rax, rdx
    rax = v13186;

    // 0x140a34ce6: add rax, rsi
    rax = v13194;

    // 0x140a34ce9: add rax, rdi
    rax = v13202;

    // 0x140a34cec: add rax, r8
    rax = v13210;

    // 0x140a34d06: pop rbp
    rbp = v5839;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v13024;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v13043;

    // 0x14038d65a: mov rsp, r12
    rsp = v12433;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t272;
    zmm0 = t273;
    zmm0 = t274;
    zmm0 = t275;
    zmm0 = t276;

    // 0x14038d691: mov r12, rsp
    r12 = v14059;

    // 0x1410680d9: mov rbp, rsp
    rbp = v14177;

    // 0x1410680fb: mov r9, qword ptr [r12 + 0x1b0]
    r9 = v14138;

    // 0x14106815a: mov rax, r10
    rax = v14313;

    // 0x141068160: mov rcx, rax
    rcx = v14317;

    // 0x141068173: imul rdx, rsi
    rdx = v14337;

    // 0x141068177: mov rbx, rsi
    rbx = v14311;

    // 0x1410681a1: imul rcx, rbx
    rcx = v14397;

    // 0x1410681bd: mov rdx, rcx
    rdx = v14442;

    // 0x1410681d1: mov rdi, r9
    rdi = v14225;

    // 0x141068200: add rax, rax
    rax = v14509;

    // 0x141068203: mov r15, rcx
    r15 = v14505;

    // 0x141068206: sub r15, rax
    r15 = v14524;

    // 0x14106821f: lea r8, [r15 + r14]
    r8 = v14555;

    // 0x141068234: mov rax, rcx
    rax = v14505;

    // 0x14106823b: mov rdi, r12
    rdi = v14068;

    // 0x14106823e: mov r12, rax
    r12 = v14579;

    // 0x141068250: add rax, r14
    rax = v14555;

    // 0x141068269: mov rax, qword ptr [rdi]
    rax = v14091;

    // 0x141068270: mov rax, qword ptr [rdi + 8]
    rax = v12448;

    // 0x14106827b: mov rax, qword ptr [rdi + 0x30]
    rax = v12461;

    // 0x14106828e: mov rax, qword ptr [rdi + 0xe8]
    rax = v11540;

    // 0x1410682b1: mov rax, qword ptr [rdi + 0x100]
    rax = v12548;

    // 0x1410682df: mov rax, qword ptr [rdi + 0x170]
    rax = v12738;

    // 0x1410682fb: mov rax, qword ptr [rdi + 0x1a0]
    rax = v14110;

    // 0x14106831c: mov rax, qword ptr [rax + r11]
    rax = v2267;

    // 0x141068324: mov rdi, rcx
    rdi = v14656;

    // 0x14106834a: mov rax, qword ptr [rax + rsi]
    rax = v2267;

    // 0x141068363: mov r11, qword ptr [rbp - 0x48]
    r11 = v14225;

    // 0x141068392: add rdx, r15
    rdx = v14967;

    // 0x141068395: mov rdi, rdx
    rdi = v14969;

    // 0x14106839b: mov r9, qword ptr [rbp - 0x38]
    r9 = v14442;

    // 0x1410683c5: or rax, rdx
    rax = v15019;

    // 0x1410683d6: mov r13, r11
    r13 = v14931;

    // 0x1410683dc: mov rdi, qword ptr [rbp - 0x18]
    rdi = v14199;

    // 0x1410683f3: imul rax, qword ptr [rbp - 0x30]
    rax = v15098;

    // 0x141068418: mov rcx, rsi
    rcx = v15071;

    // 0x141068425: add rcx, rdx
    rcx = v15155;

    // 0x14106846b: add rcx, rdx
    rcx = v15232;

    // 0x14106847f: mov rdi, r12
    rdi = v14768;

    // 0x141068482: xor rdi, rsi
    rdi = v15263;

    // 0x141068489: mov rcx, rdi
    rcx = v15274;

    // 0x141068490: mov rax, rdi
    rax = v15274;

    // 0x1410684a4: mov r10, r12
    r10 = v14768;

    // 0x1410684a7: xor r10, r9
    r10 = v15303;

    // 0x1410684ae: mov rcx, r10
    rcx = v15314;

    // 0x1410684b5: mov rdx, r10
    rdx = v15314;

    // 0x1410684e7: mov rdi, r12
    rdi = v14768;

    // 0x1410684ea: xor rdi, rax
    rdi = v15382;

    // 0x1410684f1: mov rcx, rdi
    rcx = v15393;

    // 0x1410684f8: mov r9, rdi
    r9 = v15393;

    // 0x141068523: mov r9, r12
    r9 = v14768;

    // 0x14106852d: xor r9, rax
    r9 = v15449;

    // 0x141068534: mov rcx, r9
    rcx = v15471;

    // 0x14106853b: mov r10, r9
    r10 = v15471;

    // 0x14106856e: xor r12, rdi
    r12 = v15543;

    // 0x141068575: mov rcx, r12
    rcx = v15552;

    // 0x14106857c: mov r10, r12
    r10 = v15552;

    // 0x1410685b2: mov r8, qword ptr [rbp - 0x50]
    r8 = v14714;

    // 0x1410685b6: mov rdi, r8
    rdi = v15631;

    // 0x1410685b9: xor rdi, rsi
    rdi = v15629;

    // 0x1410685c0: mov rcx, rdi
    rcx = v15642;

    // 0x1410685c7: mov rax, rdi
    rax = v15642;

    // 0x1410685ce: shr rax, cl
    rax = v15657;

    // 0x1410685de: mov r10, r8
    r10 = v15631;

    // 0x1410685e1: xor r10, rdi
    r10 = v15678;

    // 0x1410685e8: mov rcx, r10
    rcx = v15689;

    // 0x1410685ef: mov r9, r10
    r9 = v15689;

    // 0x141068611: mov rdi, r8
    rdi = v15631;

    // 0x141068614: xor rdi, rsi
    rdi = v15740;

    // 0x14106861b: mov rcx, rdi
    rcx = v15751;

    // 0x141068622: mov r10, rdi
    r10 = v15751;

    // 0x141068629: shr r10, cl
    r10 = v15766;

    // 0x141068639: mov r15, rcx
    r15 = v15782;

    // 0x14106865a: mov r11, rax
    r11 = v15822;

    // 0x14106866e: mov rsi, r8
    rsi = v15631;

    // 0x141068671: mov r10, r8
    r10 = v15631;

    // 0x141068674: xor rsi, rax
    rsi = v15842;

    // 0x14106867b: mov rcx, rsi
    rcx = v15855;

    // 0x141068682: mov rdi, rsi
    rdi = v15855;

    // 0x1410686a3: mov rdi, rax
    rdi = v15904;

    // 0x1410686c3: sub rsi, rdx
    rsi = v15946;

    // 0x1410686d1: mov rax, r11
    rax = v15829;

    // 0x1410686df: mov r8, rcx
    r8 = v15991;

    // 0x1410686ec: mov rdi, r10
    rdi = v15846;

    // 0x1410686ef: xor rdi, rax
    rdi = v15995;

    // 0x1410686f6: mov rcx, rdi
    rcx = v16006;

    // 0x1410686fd: mov r15, rdi
    r15 = v16006;

    // 0x14106870a: mov r10, r8
    r10 = v16035;

    // 0x14106871b: add rsi, rdx
    rsi = v15625;

    // 0x14106871e: sub r15, rsi
    r15 = v16066;

    // 0x141068738: mov r9, r14
    r9 = v14753;

    // 0x14106873b: xor r9, rdi
    r9 = v16099;

    // 0x141068742: mov rcx, r9
    rcx = v16110;

    // 0x141068749: mov rax, r9
    rax = v16110;

    // 0x14106875d: mov r12, r14
    r12 = v14753;

    // 0x141068760: xor r12, r15
    r12 = v16139;

    // 0x141068767: mov rcx, r12
    rcx = v16150;

    // 0x14106876e: mov r13, r12
    r13 = v16150;

    // 0x1410687a0: mov r15, r14
    r15 = v14753;

    // 0x1410687a3: xor r15, rdi
    r15 = v16217;

    // 0x1410687aa: mov rcx, r15
    rcx = v16228;

    // 0x1410687b1: mov r12, r15
    r12 = v16228;

    // 0x1410687df: xor r14, r9
    r14 = v16291;

    // 0x1410687e6: mov rcx, r14
    rcx = v16300;

    // 0x1410687ed: mov r15, r14
    r15 = v16300;

    // 0x14106881d: add r8, rsi
    r8 = v16073;

    // 0x141068833: sub r11, r8
    r11 = v16399;

    // 0x14106885a: sub rdi, rax
    rdi = v16444;

    // 0x141068861: add rax, rdi
    rax = v16454;

    // 0x14106886e: sub r10, rax
    r10 = v16466;

    // 0x14106887b: mov r13, qword ptr [rbp - 0x58]
    r13 = v14579;

    // 0x14106887f: mov r12, r13
    r12 = v16478;

    // 0x141068882: xor r12, r9
    r12 = v16476;

    // 0x141068889: mov rcx, r12
    rcx = v16489;

    // 0x141068890: mov r15, r12
    r15 = v16489;

    // 0x1410688a4: mov rax, r13
    rax = v16478;

    // 0x1410688a7: xor rax, rsi
    rax = v16518;

    // 0x1410688ae: mov rcx, rax
    rcx = v16529;

    // 0x1410688b5: mov rdx, rax
    rdx = v16529;

    // 0x1410688bc: shr rdx, cl
    rdx = v16544;

    // 0x1410688e7: mov rsi, r13
    rsi = v16478;

    // 0x1410688ea: xor rsi, rax
    rsi = v16596;

    // 0x1410688f1: mov rcx, rsi
    rcx = v16607;

    // 0x1410688f8: mov r12, rsi
    r12 = v16607;

    // 0x141068923: mov rsi, r13
    rsi = v16478;

    // 0x141068926: xor rsi, rax
    rsi = v16663;

    // 0x14106892d: mov rcx, rsi
    rcx = v16674;

    // 0x141068934: mov r12, rsi
    r12 = v16674;

    // 0x141068962: mov r12, qword ptr [rbp - 0x38]
    r12 = v14442;

    // 0x141068969: mov r14, qword ptr [rbp - 0x48]
    r14 = v14225;

    // 0x14106898d: mov rsi, r13
    rsi = v16478;

    // 0x141068990: xor rsi, rax
    rsi = v16803;

    // 0x141068997: mov rcx, rsi
    rcx = v16814;

    // 0x14106899e: mov r9, rsi
    r9 = v16814;

    // 0x1410689b2: mov r15, qword ptr [rbp - 0x10]
    r15 = v15167;

    // 0x1410689b6: mov r13, qword ptr [rbp - 0xa0]
    r13 = v15244;

    // 0x1410689ce: mov rax, r9
    rax = v16878;

    // 0x1410689d1: sub rax, r8
    rax = v16885;

    // 0x1410689d4: sub rax, r11
    rax = v16887;

    // 0x1410689d7: sub rax, rdi
    rax = v16895;

    // 0x1410689da: sub rax, r10
    rax = v16903;

    // 0x1410689ea: add r8, qword ptr [rbp - 0x70]
    r8 = v14675;

    // 0x1410689ee: add r8, r11
    r8 = v16929;

    // 0x1410689f1: add r8, rdi
    r8 = v16937;

    // 0x1410689f4: add r8, r10
    r8 = v16945;

    // 0x141068a0c: add rax, rcx
    rax = v16963;

    // 0x141068a0f: mov r13, rax
    r13 = v16986;

    // 0x141068a16: mov rsi, qword ptr [rbp - 0x88]
    rsi = v15904;

    // 0x141068a24: mov rcx, r14
    rcx = v16761;

    // 0x141068a31: mov rdx, qword ptr [rbp - 0x68]
    rdx = v14846;

    // 0x141068a38: mov r8, qword ptr [rbp - 0xb0]
    r8 = v14688;

    // 0x141068a3f: sub r8, rdx
    r8 = v17046;

    // 0x141068a42: mov rcx, qword ptr [rbp - 0x18]
    rcx = v16381;

    // 0x141068a46: or rcx, qword ptr [rbp - 0x20]
    rcx = v16429;

    // 0x141068a66: or rsi, rcx
    rsi = v17097;

    // 0x141068a69: mov rcx, r8
    rcx = v17048;

    // 0x141068a6c: imul rcx, rsi
    rcx = v17106;

    // 0x141068a70: mov r14, qword ptr [rbp - 0xb8]
    r14 = v14770;

    // 0x141068a77: sub r14, rdx
    r14 = v17112;

    // 0x141068a7a: sub r14, rcx
    r14 = t277;

    // 0x141068a7d: or rbx, qword ptr [rbp - 0x28]
    rbx = v16770;

    // 0x141068a85: add r14, rcx
    r14 = v17108;

    // 0x141068a88: add r14, rdx
    r14 = v17141;

    // 0x141068a95: mov rdi, qword ptr [rbp - 0x58]
    rdi = v14579;

    // 0x141068a99: mov rax, rdi
    rax = v17159;

    // 0x141068a9f: add rax, rax
    rax = v17163;

    // 0x141068aa2: add r8, rdi
    r8 = v17157;

    // 0x141068aa5: mov r10, r8
    r10 = v17178;

    // 0x141068aa8: sub r8, rax
    r8 = v17178;

    // 0x141068aab: mov rax, qword ptr [rbp - 0x40]
    rax = v16035;

    // 0x141068aaf: or rax, qword ptr [rbp - 0x30]
    rax = v15928;

    // 0x141068abd: mov r15, rdi
    r15 = v17159;

    // 0x141068ac6: mov r11, rdi
    r11 = v17159;

    // 0x141068aea: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v14588;

    // 0x141068b0a: mov r14, qword ptr [rbp - 0xc8]
    r14 = v14701;

    // 0x141068b11: sub r8, r14
    r8 = t278;

    // 0x141068b14: add r8, r11
    r8 = t279;

    // 0x141068b25: mov rcx, qword ptr [rbp - 0x48]
    rcx = v14225;

    // 0x141068b2c: mov r11, r14
    r11 = v17340;

    // 0x141068b2f: add r11, r8
    r11 = v17373;

    // 0x141068b32: sub r10, r11
    r10 = t280;

    // 0x141068b35: mov r15, r11
    r15 = v17375;

    // 0x141068b42: add r11, r10
    r11 = t281;

    // 0x141068b45: mov r14, qword ptr [rbp - 0x18]
    r14 = v16381;

    // 0x141068b4d: add r8, r11
    r8 = v17405;

    // 0x141068b50: mov r10, qword ptr [rbp - 0x60]
    r10 = v14755;

    // 0x141068b54: sub r10, r15
    r10 = t282;

    // 0x141068b57: sub r10, r11
    r10 = v17419;

    // 0x141068b5a: add r11, r15
    r11 = v17391;

    // 0x141068b60: mov r13, qword ptr [rbp - 0x20]
    r13 = v16429;

    // 0x141068b68: sub r10, r8
    r10 = v17427;

    // 0x141068b6b: add r11, r8
    r11 = v17435;

    // 0x141068b72: add r11, r10
    r11 = v17465;

    // 0x141068b79: mov r8, qword ptr [rbp - 0x68]
    r8 = v14846;

    // 0x141068b7d: mov r10, r8
    r10 = v17496;

    // 0x141068b8f: mov r12, r8
    r12 = v17496;

    // 0x141068ba2: mov r10, r12
    r10 = v17518;

    // 0x141068bb6: or r8, r10
    r8 = v17554;

    // 0x141068bb9: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v14727;

    // 0x141068bc0: sub rdx, r8
    rdx = t283;

    // 0x141068bc3: imul rdx, rsi
    rdx = v17601;

    // 0x141068bc7: mov r10, rdx
    r10 = v17609;

    // 0x141068bca: mov r11, qword ptr [rbp - 0xa8]
    r11 = v14768;

    // 0x141068bd1: add r11, qword ptr [rbp - 0x50]
    r11 = v14714;

    // 0x141068be2: add rdx, r11
    rdx = v17627;

    // 0x141068be8: lea rsi, [r10 + r8]
    rsi = t284;

    // 0x141068bec: sub rdx, r10
    rdx = t285;

    // 0x141068bf9: add r8, rdx
    r8 = t286;

    // 0x141068c00: add r8, rsi
    r8 = v17650;

    // 0x141068c03: mov r15, rdi
    r15 = v17285;

    // 0x141068c0d: mov r8, qword ptr [rbp - 0xe8]
    r8 = v14740;

    // 0x141068c14: mov rdx, r8
    rdx = v17695;

    // 0x141068c17: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v14809;

    // 0x141068c1e: sub rdx, rcx
    rdx = v17697;

    // 0x141068c21: mov rdi, qword ptr [rbp - 0x80]
    rdi = v16739;

    // 0x141068c29: add rdx, rcx
    rdx = v17699;

    // 0x141068c3a: sub rsi, r8
    rsi = v17725;

    // 0x141068c4f: mov r10, qword ptr [rbp - 0xe0]
    r10 = v14885;

    // 0x141068c56: sub r10, r8
    r10 = v17747;

    // 0x141068c59: add r8, rsi
    r8 = v17737;

    // 0x141068c5c: sub rdx, rsi
    rdx = v17743;

    // 0x141068c5f: sub r10, rsi
    r10 = v17749;

    // 0x141068c62: mov r12, r13
    r12 = v17451;

    // 0x141068c69: add r8, rdx
    r8 = v17783;

    // 0x141068c6c: sub r10, rdx
    r10 = v17773;

    // 0x141068c73: add r10, r8
    r10 = v17787;

    // 0x141068c7d: mov r13, r15
    r13 = v17682;

    // 0x141068c8a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v14755;

    // 0x141068c8e: imul rdx, rsi
    rdx = t287;

    // 0x141068c92: sub rsi, rcx
    rsi = v17830;

    // 0x141068c95: mov r15, qword ptr [rbp - 0xf0]
    r15 = v14905;

    // 0x141068c9c: mov r10, qword ptr [rbp - 0xf8]
    r10 = v14796;

    // 0x141068ca3: sub r15, r10
    r15 = t288;

    // 0x141068caa: or rax, r14
    rax = v17403;

    // 0x141068cb1: sub rdx, rcx
    rdx = v17832;

    // 0x141068cb8: sub rdx, rax
    rdx = v17871;

    // 0x141068cbb: sub rsi, rax
    rsi = v17836;

    // 0x141068cc2: add r8, rdx
    r8 = v17897;

    // 0x141068cc5: sub rsi, rdx
    rsi = v17889;

    // 0x141068ccc: add rsi, r8
    rsi = v17901;

    // 0x141068cd6: mov rdx, r10
    rdx = v17846;

    // 0x141068cd9: lea rax, [r15 + r10]
    rax = v17846;

    // 0x141068cdd: mov rsi, qword ptr [rbp - 0x100]
    rsi = v14822;

    // 0x141068ce4: sub rdx, rsi
    rdx = t289;

    // 0x141068ce7: imul rdx, rdi
    rdx = v17946;

    // 0x141068ceb: add rdx, rsi
    rdx = t290;

    // 0x141068cee: mov rsi, rdx
    rsi = v17958;

    // 0x141068cfb: imul rdx, rsi
    rdx = t291;

    // 0x141068d09: mov rcx, qword ptr [rbp - 0x48]
    rcx = v14225;

    // 0x141068d2e: add r10, rsi
    r10 = v17978;

    // 0x141068d31: mov rsi, qword ptr [rbp - 0x108]
    rsi = v14783;

    // 0x141068d38: sub rsi, rax
    rsi = t292;

    // 0x141068d3b: add rsi, r10
    rsi = t293;

    // 0x141068d3e: sub rdx, rax
    rdx = t294;

    // 0x141068d45: add rax, rdx
    rax = v17942;

    // 0x141068d48: mov r8, r15
    r8 = v17856;

    // 0x141068d4b: add r8, rdx
    r8 = v18042;

    // 0x141068d4e: sub rsi, rdx
    rsi = v18026;

    // 0x141068d54: mov r10, r12
    r10 = v17781;

    // 0x141068d5b: add rax, r8
    rax = v18046;

    // 0x141068d5e: sub rsi, r8
    rsi = v18064;

    // 0x141068d6b: add rdx, rsi
    rdx = t295;

    // 0x141068d72: add rdx, rax
    rdx = v18086;

    // 0x141068d75: mov r12, r13
    r12 = v17826;

    // 0x141068d89: mov r8, r10
    r8 = v18080;

    // 0x141068d90: mov r10, qword ptr [rbp - 0x78]
    r10 = v14212;

    // 0x141068d94: add rax, r10
    rax = v18145;

    // 0x141068db5: add rax, qword ptr [rbp - 0x70]
    rax = v14675;

    // 0x141068dc6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v16860;

    // 0x141068dce: add rdx, rcx
    rdx = v18189;

    // 0x141068de2: mov r9, qword ptr [rbp - 0x30]
    r9 = v15928;

    // 0x141068e02: add rcx, r9
    rcx = v18236;

    // 0x141068e0a: sub r9, rcx
    r9 = v18232;

    // 0x141068e17: add rdx, r9
    rdx = v18258;

    // 0x141068e1e: sub r9, rdx
    r9 = v18250;

    // 0x141068e2b: add rsi, r9
    rsi = v18280;

    // 0x141068e32: sub r9, rsi
    r9 = v18272;

    // 0x141068e3f: add r8, r9
    r8 = v18302;

    // 0x141068e47: sub r9, r8
    r9 = v18294;

    // 0x141068e4a: mov r11, r9
    r11 = v18316;

    // 0x141068e57: add r9, r11
    r9 = v18326;

    // 0x141068e5e: add rax, r10
    rax = v18145;

    // 0x141068e61: add rax, rcx
    rax = v18340;

    // 0x141068e64: add rax, rdx
    rax = v18348;

    // 0x141068e67: add rax, rsi
    rax = v18356;

    // 0x141068e6a: add rax, r8
    rax = v18364;

    // 0x141068e6d: add rax, r9
    rax = v18372;

    // 0x141068e88: pop rbp
    rbp = v13252;

    // 0x1403a3d4f: mov rsp, r12
    rsp = v18124;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v17149;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v17477;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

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
    r9 = v17674;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v17807;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = 0x0;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v17921;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = 0x0;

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
    rdx = v18116;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a3d5f: ret
    rsp = 0x7fff001ff1c0;

    // 0x1403c55c6: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x55;
    *(uint64_t*)0x7fff001fee38 = 0x1403c55cb;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t296;
    *(uint8_t*)0x7fff001fee4e = t297;
    *(uint8_t*)0x7fff001fee4d = t298;
    *(uint8_t*)0x7fff001fee4c = t299;
    *(uint8_t*)0x7fff001fee4b = t300;
    *(uint8_t*)0x7fff001fee4a = t301;
    *(uint8_t*)0x7fff001fee49 = t302;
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
    *(uint8_t*)0x7fff001fee77 = t303;
    *(uint8_t*)0x7fff001fee76 = t304;
    *(uint8_t*)0x7fff001fee75 = t305;
    *(uint8_t*)0x7fff001fee74 = t306;
    *(uint8_t*)0x7fff001fee73 = t307;
    *(uint8_t*)0x7fff001fee72 = t308;
    *(uint8_t*)0x7fff001fee71 = t309;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t310;
    *(uint8_t*)0x7fff001fee96 = t311;
    *(uint8_t*)0x7fff001fee95 = t312;
    *(uint8_t*)0x7fff001fee94 = t313;
    *(uint8_t*)0x7fff001fee93 = t314;
    *(uint8_t*)0x7fff001fee92 = t315;
    *(uint8_t*)0x7fff001fee91 = t316;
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
    *(uint8_t*)0x7fff001feecf = t317;
    *(uint8_t*)0x7fff001feece = t318;
    *(uint8_t*)0x7fff001feecd = t319;
    *(uint8_t*)0x7fff001feecc = t320;
    *(uint8_t*)0x7fff001feecb = t321;
    *(uint8_t*)0x7fff001feeca = t322;
    *(uint8_t*)0x7fff001feec9 = t323;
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
    *(uint8_t*)0x7fff001fee27 = t324;
    *(uint8_t*)0x7fff001fee26 = t325;
    *(uint8_t*)0x7fff001fee25 = t326;
    *(uint8_t*)0x7fff001fee24 = t327;
    *(uint8_t*)0x7fff001fee23 = t328;
    *(uint8_t*)0x7fff001fee22 = t329;
    *(uint8_t*)0x7fff001fee21 = t330;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t331;
    *(uint8_t*)0x7fff001fef2e = t332;
    *(uint8_t*)0x7fff001fef2d = t333;
    *(uint8_t*)0x7fff001fef2c = t334;
    *(uint8_t*)0x7fff001fef2b = t335;
    *(uint8_t*)0x7fff001fef2a = t336;
    *(uint8_t*)0x7fff001fef29 = t337;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t338;
    *(uint8_t*)0x7fff001fef3e = t339;
    *(uint8_t*)0x7fff001fef3d = t340;
    *(uint8_t*)0x7fff001fef3c = t341;
    *(uint8_t*)0x7fff001fef3b = t342;
    *(uint8_t*)0x7fff001fef3a = t343;
    *(uint8_t*)0x7fff001fef39 = t344;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t345;
    *(uint8_t*)0x7fff001fef46 = t346;
    *(uint8_t*)0x7fff001fef45 = t347;
    *(uint8_t*)0x7fff001fef44 = t348;
    *(uint8_t*)0x7fff001fef43 = t349;
    *(uint8_t*)0x7fff001fef42 = t350;
    *(uint8_t*)0x7fff001fef41 = t351;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t352;
    *(uint8_t*)0x7fff001fef66 = t353;
    *(uint8_t*)0x7fff001fef65 = t354;
    *(uint8_t*)0x7fff001fef64 = t355;
    *(uint8_t*)0x7fff001fef63 = t356;
    *(uint8_t*)0x7fff001fef62 = t357;
    *(uint8_t*)0x7fff001fef61 = t358;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t359;
    *(uint8_t*)0x7fff001fef96 = t360;
    *(uint8_t*)0x7fff001fef95 = t361;
    *(uint8_t*)0x7fff001fef94 = t362;
    *(uint8_t*)0x7fff001fef93 = t363;
    *(uint8_t*)0x7fff001fef92 = t364;
    *(uint8_t*)0x7fff001fef91 = t365;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t366;
    *(uint8_t*)0x7fff001fef9e = t367;
    *(uint8_t*)0x7fff001fef9d = t368;
    *(uint8_t*)0x7fff001fef9c = t369;
    *(uint8_t*)0x7fff001fef9b = t370;
    *(uint8_t*)0x7fff001fef9a = t371;
    *(uint8_t*)0x7fff001fef99 = t372;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t373;
    *(uint8_t*)0x7fff001fefb6 = t374;
    *(uint8_t*)0x7fff001fefb5 = t375;
    *(uint8_t*)0x7fff001fefb4 = t376;
    *(uint8_t*)0x7fff001fefb3 = t377;
    *(uint8_t*)0x7fff001fefb2 = t378;
    *(uint8_t*)0x7fff001fefb1 = t379;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403c55d5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421f9a0a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421f9a1b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140deb8bb: push rbp
    *(uint8_t*)0x7fff001fee37 = t352;
    *(uint8_t*)0x7fff001fee36 = t353;
    *(uint8_t*)0x7fff001fee35 = t354;
    *(uint8_t*)0x7fff001fee34 = t355;
    *(uint8_t*)0x7fff001fee33 = t356;
    *(uint8_t*)0x7fff001fee32 = t357;
    *(uint8_t*)0x7fff001fee31 = t358;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140deb8e7: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6049f0be6a90c0ce;

    // 0x140deb8f0: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2820;

    // 0x140deb8fc: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x140deb92a: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xeb19562e7eb91e6e;

    // 0x140deb934: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2897;

    // 0x140deb950: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x140deb974: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2982;

    // 0x140deb980: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2912;

    // 0x140deb991: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3025;

    // 0x140deba1f: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deba26: cmp edx, eax
    *(bytes<0>*)<sym> = 0x3325fd7;

    // 0x140deba81: cmp qword ptr [rbp - 0x10], r13
    *(bytes<0>*)<sym> = v3025;

    // 0x140deba89: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v3118;

    // 0x140deba90: cmp r15, r13
    *(bytes<0>*)<sym> = v3118;

    // 0x140debaa1: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v3400;

    // 0x140debab0: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140debabc: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140debacc: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x2d0190b;

    // 0x140debadf: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3534;

    // 0x140debaff: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v3571;

    // 0x140debb31: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3631;

    // 0x140debc33: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2021d8b4b4a26fcb;

    // 0x140debc47: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3944;

    // 0x140debcc7: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t380;
    *(uint8_t*)0x7fff001fee16 = t381;
    *(uint8_t*)0x7fff001fee15 = t382;
    *(uint8_t*)0x7fff001fee14 = t383;
    *(uint8_t*)0x7fff001fee13 = t384;
    *(uint8_t*)0x7fff001fee12 = t385;
    *(uint8_t*)0x7fff001fee11 = t386;
    *(uint64_t*)0x7fff001fee10 = v3964;

    // 0x140debd45: cmp r10, rcx
    *(bytes<0>*)<sym> = t387;

    // 0x140debd56: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4263;

    // 0x140debd5e: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v4281;

    // 0x140debd65: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4294;

    // 0x140debd75: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4323;

    // 0x140debe88: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t388;
    *(uint8_t*)0x7fff001fedbe = t389;
    *(uint8_t*)0x7fff001fedbd = t390;
    *(uint8_t*)0x7fff001fedbc = t391;
    *(uint8_t*)0x7fff001fedbb = t392;
    *(uint8_t*)0x7fff001fedba = t393;
    *(uint8_t*)0x7fff001fedb9 = t394;
    *(uint64_t*)0x7fff001fedb8 = v4607;

    // 0x140debecb: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4693;

    // 0x140debed4: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t395;
    *(uint8_t*)0x7fff001fedd6 = t396;
    *(uint8_t*)0x7fff001fedd5 = t397;
    *(uint8_t*)0x7fff001fedd4 = t398;
    *(uint8_t*)0x7fff001fedd3 = t399;
    *(uint8_t*)0x7fff001fedd2 = t400;
    *(uint8_t*)0x7fff001fedd1 = t401;
    *(uint64_t*)0x7fff001fedd0 = v4706;

    // 0x140debee8: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t402;
    *(uint8_t*)0x7fff001fedce = t403;
    *(uint8_t*)0x7fff001fedcd = t404;
    *(uint8_t*)0x7fff001fedcc = t405;
    *(uint8_t*)0x7fff001fedcb = t406;
    *(uint8_t*)0x7fff001fedca = t407;
    *(uint8_t*)0x7fff001fedc9 = t408;
    *(uint64_t*)0x7fff001fedc8 = v4721;

    // 0x140debefe: mov qword ptr [rcx + r8], r12
    *(uint64_t*)0x7fff001fed88 = v4738;

    // 0x140debf19: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2d2f58a926b03a8;

    // 0x140dec000: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5057;

    // 0x140dec004: mov eax, r9d
    *(bytes<0>*)<sym> = t409;

    // 0x140dec007: and eax, 0x2d3264de
    *(bytes<0>*)<sym> = t410;

    // 0x140dec00c: add eax, eax
    *(bytes<0>*)<sym> = t411;

    // 0x140dec03f: and eax, 0x20d88802
    *(bytes<0>*)<sym> = t412;

    // 0x140dec046: cmp rsi, rdi
    *(bytes<0>*)<sym> = t413;

    // 0x140dec04c: or ebx, eax
    *(bytes<0>*)<sym> = t414;

    // 0x140dec04e: cmp rdi, r11
    *(bytes<0>*)<sym> = t415;

    // 0x140dec051: adc edx, 0
    *(bytes<0>*)<sym> = t416;

    // 0x140dec054: sub edx, ebx
    *(bytes<0>*)<sym> = t417;

    // 0x140dec056: add edx, 0x106c4401
    *(bytes<0>*)<sym> = t418;

    // 0x140dec06d: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v4622;

    // 0x140dec116: mov qword ptr [r10], rcx
    *(uint64_t*)0x7fff001fee40 = v5453;

    // 0x140dec119: mov qword ptr [r10 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t419;
    *(uint8_t*)0x7fff001fee4e = t420;
    *(uint8_t*)0x7fff001fee4d = t421;
    *(uint8_t*)0x7fff001fee4c = t422;
    *(uint8_t*)0x7fff001fee4b = t423;
    *(uint8_t*)0x7fff001fee4a = t424;
    *(uint8_t*)0x7fff001fee49 = t425;
    *(uint64_t*)0x7fff001fee48 = v5443;

    // 0x140dec13d: mov qword ptr [r10 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t426;
    *(uint8_t*)0x7fff001feece = t427;
    *(uint8_t*)0x7fff001feecd = t428;
    *(uint8_t*)0x7fff001feecc = t429;
    *(uint8_t*)0x7fff001feecb = t430;
    *(uint8_t*)0x7fff001feeca = t431;
    *(uint8_t*)0x7fff001feec9 = t432;
    *(uint64_t*)0x7fff001feec8 = v5514;

    // 0x140dec19e: mov qword ptr [r10 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v5636;

    // 0x140dec1a9: mov qword ptr [r10 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t433;
    *(uint8_t*)0x7fff001fef46 = t434;
    *(uint8_t*)0x7fff001fef45 = t435;
    *(uint8_t*)0x7fff001fef44 = t436;
    *(uint8_t*)0x7fff001fef43 = t437;
    *(uint8_t*)0x7fff001fef42 = t438;
    *(uint8_t*)0x7fff001fef41 = t439;
    *(uint64_t*)0x7fff001fef40 = v5655;

    // 0x140dec1b3: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t440;
    *(uint8_t*)0x7fff001fefb6 = t441;
    *(uint8_t*)0x7fff001fefb5 = t442;
    *(uint8_t*)0x7fff001fefb4 = t443;
    *(uint8_t*)0x7fff001fefb3 = t444;
    *(uint8_t*)0x7fff001fefb2 = t445;
    *(uint8_t*)0x7fff001fefb1 = t446;
    *(uint64_t*)0x7fff001fefb0 = v5668;

    // 0x140dec1d5: mov qword ptr [r10 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v5715;

    // 0x140a3356c: push rbp
    *(uint8_t*)0x7fff001fee37 = t447;
    *(uint8_t*)0x7fff001fee36 = t448;
    *(uint8_t*)0x7fff001fee35 = t449;
    *(uint8_t*)0x7fff001fee34 = t450;
    *(uint8_t*)0x7fff001fee33 = t451;
    *(uint8_t*)0x7fff001fee32 = t452;
    *(uint8_t*)0x7fff001fee31 = t453;
    *(uint64_t*)0x7fff001fee30 = v5839;

    // 0x140a335c0: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x128eea5fbeb6cbcb;

    // 0x140a335c6: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v5928;

    // 0x140a335d9: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x128eea5fbeb6cbcc;

    // 0x140a335df: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5958;

    // 0x140a335ef: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x56aace5989611c0e;

    // 0x140a335f5: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5988;

    // 0x140a335fd: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0xc8;
    *(uint8_t*)0x7fff001fed16 = 0x21;
    *(uint8_t*)0x7fff001fed15 = 0x83;
    *(uint8_t*)0x7fff001fed14 = 0x3d;
    *(uint8_t*)0x7fff001fed13 = 0x88;
    *(uint8_t*)0x7fff001fed12 = 0xb4;
    *(uint8_t*)0x7fff001fed11 = 0x7c;
    *(uint64_t*)0x7fff001fed10 = v6001;

    // 0x140a3360e: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x56aace5989611c0d;

    // 0x140a3361b: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v6026;

    // 0x140a33634: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t454;
    *(uint8_t*)0x7fff001fed36 = t455;
    *(uint8_t*)0x7fff001fed35 = t456;
    *(uint8_t*)0x7fff001fed34 = t457;
    *(uint8_t*)0x7fff001fed33 = t458;
    *(uint8_t*)0x7fff001fed32 = t459;
    *(uint8_t*)0x7fff001fed31 = t460;
    *(uint64_t*)0x7fff001fed30 = v6066;

    // 0x140a33640: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t461;
    *(uint8_t*)0x7fff001fedfe = t462;
    *(uint8_t*)0x7fff001fedfd = t463;
    *(uint8_t*)0x7fff001fedfc = t464;
    *(uint8_t*)0x7fff001fedfb = t465;
    *(uint8_t*)0x7fff001fedfa = t466;
    *(uint8_t*)0x7fff001fedf9 = t467;
    *(uint64_t*)0x7fff001fedf8 = v6079;

    // 0x140a33649: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6092;

    // 0x140a3365a: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = t468;
    *(uint8_t*)0x7fff001fed1e = t469;
    *(uint8_t*)0x7fff001fed1d = t470;
    *(uint8_t*)0x7fff001fed1c = t471;
    *(uint8_t*)0x7fff001fed1b = t472;
    *(uint8_t*)0x7fff001fed1a = t473;
    *(uint8_t*)0x7fff001fed19 = t474;
    *(uint64_t*)0x7fff001fed18 = v6107;

    // 0x140a33669: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v6120;

    // 0x140a33678: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t475;
    *(uint8_t*)0x7fff001fedee = t476;
    *(uint8_t*)0x7fff001feded = t477;
    *(uint8_t*)0x7fff001fedec = t478;
    *(uint8_t*)0x7fff001fedeb = t479;
    *(uint8_t*)0x7fff001fedea = t480;
    *(uint8_t*)0x7fff001fede9 = t481;
    *(uint64_t*)0x7fff001fede8 = v6133;

    // 0x140a33684: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6146;

    // 0x140a33690: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t482;
    *(uint8_t*)0x7fff001fed56 = t483;
    *(uint8_t*)0x7fff001fed55 = t484;
    *(uint8_t*)0x7fff001fed54 = t485;
    *(uint8_t*)0x7fff001fed53 = t486;
    *(uint8_t*)0x7fff001fed52 = t487;
    *(uint8_t*)0x7fff001fed51 = t488;
    *(uint64_t*)0x7fff001fed50 = v6159;

    // 0x140a3369f: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = t489;
    *(uint8_t*)0x7fff001fec9e = t490;
    *(uint8_t*)0x7fff001fec9d = t491;
    *(uint8_t*)0x7fff001fec9c = t492;
    *(uint8_t*)0x7fff001fec9b = t493;
    *(uint8_t*)0x7fff001fec9a = t494;
    *(uint8_t*)0x7fff001fec99 = t495;
    *(uint64_t*)0x7fff001fec98 = v6172;

    // 0x140a336ae: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t496;
    *(uint8_t*)0x7fff001fedce = t497;
    *(uint8_t*)0x7fff001fedcd = t498;
    *(uint8_t*)0x7fff001fedcc = t499;
    *(uint8_t*)0x7fff001fedcb = t500;
    *(uint8_t*)0x7fff001fedca = t501;
    *(uint8_t*)0x7fff001fedc9 = t502;
    *(uint64_t*)0x7fff001fedc8 = v6185;

    // 0x140a336ba: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t503;
    *(uint8_t*)0x7fff001fedc6 = t504;
    *(uint8_t*)0x7fff001fedc5 = t505;
    *(uint8_t*)0x7fff001fedc4 = t506;
    *(uint8_t*)0x7fff001fedc3 = t507;
    *(uint8_t*)0x7fff001fedc2 = t508;
    *(uint8_t*)0x7fff001fedc1 = t509;
    *(uint64_t*)0x7fff001fedc0 = v6198;

    // 0x140a336c6: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t510;
    *(uint8_t*)0x7fff001fedd6 = t511;
    *(uint8_t*)0x7fff001fedd5 = t512;
    *(uint8_t*)0x7fff001fedd4 = t513;
    *(uint8_t*)0x7fff001fedd3 = t514;
    *(uint8_t*)0x7fff001fedd2 = t515;
    *(uint8_t*)0x7fff001fedd1 = t516;
    *(uint64_t*)0x7fff001fedd0 = v6211;

    // 0x140a336d2: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t517;
    *(uint8_t*)0x7fff001fee0e = t518;
    *(uint8_t*)0x7fff001fee0d = t519;
    *(uint8_t*)0x7fff001fee0c = t520;
    *(uint8_t*)0x7fff001fee0b = t521;
    *(uint8_t*)0x7fff001fee0a = t522;
    *(uint8_t*)0x7fff001fee09 = t523;
    *(uint64_t*)0x7fff001fee08 = v6224;

    // 0x140a336e0: mov qword ptr [r8 + rdi], r10
    *(uint8_t*)0x7fff001fec97 = t489;
    *(uint8_t*)0x7fff001fec96 = t490;
    *(uint8_t*)0x7fff001fec95 = t491;
    *(uint8_t*)0x7fff001fec94 = t492;
    *(uint8_t*)0x7fff001fec93 = t493;
    *(uint8_t*)0x7fff001fec92 = t494;
    *(uint8_t*)0x7fff001fec91 = t495;
    *(uint64_t*)0x7fff001fec90 = v6172;

    // 0x140a33718: mov qword ptr [r8 + rdi], r14
    *(uint8_t*)0x7fff001fec97 = t524;
    *(uint8_t*)0x7fff001fec96 = t525;
    *(uint8_t*)0x7fff001fec95 = t526;
    *(uint8_t*)0x7fff001fec94 = t527;
    *(uint8_t*)0x7fff001fec93 = t528;
    *(uint8_t*)0x7fff001fec92 = t529;
    *(uint8_t*)0x7fff001fec91 = t530;
    *(uint64_t*)0x7fff001fec90 = v6105;

    // 0x140a3371c: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t524;
    *(uint8_t*)0x7fff001fed2e = t525;
    *(uint8_t*)0x7fff001fed2d = t526;
    *(uint8_t*)0x7fff001fed2c = t527;
    *(uint8_t*)0x7fff001fed2b = t528;
    *(uint8_t*)0x7fff001fed2a = t529;
    *(uint8_t*)0x7fff001fed29 = t530;
    *(uint64_t*)0x7fff001fed28 = v6105;

    // 0x140a33757: mov qword ptr [r8 + rdi], rax
    *(uint8_t*)0x7fff001fec97 = t482;
    *(uint8_t*)0x7fff001fec96 = t483;
    *(uint8_t*)0x7fff001fec95 = t484;
    *(uint8_t*)0x7fff001fec94 = t485;
    *(uint8_t*)0x7fff001fec93 = t486;
    *(uint8_t*)0x7fff001fec92 = t487;
    *(uint8_t*)0x7fff001fec91 = t488;
    *(uint64_t*)0x7fff001fec90 = v6159;

    // 0x140a3378f: mov qword ptr [r8 + rdi], rcx
    *(uint64_t*)0x7fff001fec90 = v6092;

    // 0x140a337c7: mov qword ptr [r8 + rdi], r15
    *(uint8_t*)0x7fff001fec97 = t468;
    *(uint8_t*)0x7fff001fec96 = t469;
    *(uint8_t*)0x7fff001fec95 = t470;
    *(uint8_t*)0x7fff001fec94 = t471;
    *(uint8_t*)0x7fff001fec93 = t472;
    *(uint8_t*)0x7fff001fec92 = t473;
    *(uint8_t*)0x7fff001fec91 = t474;
    *(uint64_t*)0x7fff001fec90 = v6107;

    // 0x140a3381f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6599;

    // 0x140a3384d: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v6659;

    // 0x140a33884: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xcf;
    *(uint8_t*)0x7fff001fed3e = 0xd2;
    *(uint8_t*)0x7fff001fed3d = 0x7d;
    *(uint8_t*)0x7fff001fed3c = 0x17;
    *(uint8_t*)0x7fff001fed3b = 0x91;
    *(uint8_t*)0x7fff001fed3a = 0x3e;
    *(uint8_t*)0x7fff001fed39 = 0x2e;
    *(uint64_t*)0x7fff001fed38 = v6717;

    // 0x140a338a8: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v6749;

    // 0x140a338da: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v6805;

    // 0x140a338e8: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6824;

    // 0x140a33906: cmp rbx, r8
    *(bytes<0>*)<sym> = 0xe08162f344ed54a5;

    // 0x140a3390d: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6869;

    // 0x140a33920: cmp r10, r8
    *(bytes<0>*)<sym> = 0xe08162f344ed54a6;

    // 0x140a3399c: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v7033;

    // 0x140a33a41: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7215;

    // 0x140a33a6f: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v7275;

    // 0x140a33aa0: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v7335;

    // 0x140a33ad1: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v7395;

    // 0x140a33aff: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v7455;

    // 0x140a33b2d: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0xce;
    *(uint8_t*)0x7fff001fece6 = 0x44;
    *(uint8_t*)0x7fff001fece5 = 0xcf;
    *(uint8_t*)0x7fff001fece4 = 0x52;
    *(uint8_t*)0x7fff001fece3 = 0x20;
    *(uint8_t*)0x7fff001fece2 = 0x21;
    *(uint8_t*)0x7fff001fece1 = 0x8a;
    *(uint64_t*)0x7fff001fece0 = v7515;

    // 0x140a33b5e: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x6e;
    *(uint8_t*)0x7fff001fecee = 0x63;
    *(uint8_t*)0x7fff001feced = 0x98;
    *(uint8_t*)0x7fff001fecec = 0x6b;
    *(uint8_t*)0x7fff001feceb = 0xd5;
    *(uint8_t*)0x7fff001fecea = 0xfd;
    *(uint8_t*)0x7fff001fece9 = 0x40;
    *(uint64_t*)0x7fff001fece8 = v7575;

    // 0x140a33b8c: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xf0;
    *(uint64_t*)0x7fff001fecd8 = v5866;

    // 0x140a33b99: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0xb1;
    *(uint8_t*)0x7fff001fecf6 = 0x8d;
    *(uint8_t*)0x7fff001fecf5 = 0xc4;
    *(uint8_t*)0x7fff001fecf4 = 0xaf;
    *(uint8_t*)0x7fff001fecf3 = 0x8e;
    *(uint8_t*)0x7fff001fecf2 = 0xb7;
    *(uint8_t*)0x7fff001fecf1 = 0x8b;
    *(uint64_t*)0x7fff001fecf0 = v7648;

    // 0x140a33bca: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x11;
    *(uint8_t*)0x7fff001feca6 = 0xd3;
    *(uint8_t*)0x7fff001feca5 = 0x7a;
    *(uint8_t*)0x7fff001feca4 = 0xe;
    *(uint8_t*)0x7fff001feca3 = 0xd0;
    *(uint8_t*)0x7fff001feca2 = 0xa0;
    *(uint8_t*)0x7fff001feca1 = 0x40;
    *(uint64_t*)0x7fff001feca0 = v7708;

    // 0x140a33c04: mov qword ptr [rbp - 0x188], r12
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xee;
    *(uint64_t*)0x7fff001feca8 = v5829;

    // 0x140a33cfc: mov qword ptr [rcx + rdi], r13
    *(uint8_t*)0x7fff001fec97 = t531;
    *(uint8_t*)0x7fff001fec96 = t532;
    *(uint8_t*)0x7fff001fec95 = t533;
    *(uint8_t*)0x7fff001fec94 = t534;
    *(uint8_t*)0x7fff001fec93 = t535;
    *(uint8_t*)0x7fff001fec92 = t536;
    *(uint8_t*)0x7fff001fec91 = t537;
    *(uint64_t*)0x7fff001fec90 = v8053;

    // 0x140a33d14: cmp r12, rax
    *(bytes<0>*)<sym> = 0xdad0b29978125b3f;

    // 0x140a33dd6: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8300;

    // 0x140a33de7: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v8109;

    // 0x140a33e36: mov qword ptr [rcx + rdx], r12
    *(uint8_t*)0x7fff001fec97 = t538;
    *(uint8_t*)0x7fff001fec96 = t539;
    *(uint8_t*)0x7fff001fec95 = t540;
    *(uint8_t*)0x7fff001fec94 = t541;
    *(uint8_t*)0x7fff001fec93 = t542;
    *(uint8_t*)0x7fff001fec92 = t543;
    *(uint8_t*)0x7fff001fec91 = t544;
    *(uint64_t*)0x7fff001fec90 = v8402;

    // 0x140a33e51: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x689784f8fd87afa3;

    // 0x140a33e67: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8458;

    // 0x140a33e97: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x19;
    *(uint8_t*)0x7fff001fecc6 = 0x65;
    *(uint8_t*)0x7fff001fecc5 = 0xd4;
    *(uint8_t*)0x7fff001fecc4 = 0xbe;
    *(uint8_t*)0x7fff001fecc3 = 0xb5;
    *(uint8_t*)0x7fff001fecc2 = 0xb6;
    *(uint8_t*)0x7fff001fecc1 = 0x1e;
    *(uint64_t*)0x7fff001fecc0 = v8527;

    // 0x140a33faf: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xa;
    *(uint8_t*)0x7fff001fed5e = 0xad;
    *(uint8_t*)0x7fff001fed5d = 0x85;
    *(uint8_t*)0x7fff001fed5c = 0x9f;
    *(uint8_t*)0x7fff001fed5b = 0xe7;
    *(uint8_t*)0x7fff001fed5a = 0x47;
    *(uint8_t*)0x7fff001fed59 = 0x37;
    *(uint64_t*)0x7fff001fed58 = v8296;

    // 0x140a33fcb: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8884;

    // 0x140a3400d: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8959;

    // 0x140a3401e: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t545;
    *(uint8_t*)0x7fff001fecce = t546;
    *(uint8_t*)0x7fff001feccd = t547;
    *(uint8_t*)0x7fff001feccc = t548;
    *(uint8_t*)0x7fff001feccb = t549;
    *(uint8_t*)0x7fff001fecca = t550;
    *(uint8_t*)0x7fff001fecc9 = t551;
    *(uint64_t*)0x7fff001fecc8 = v8990;

    // 0x140a34109: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9258;

    // 0x140a34159: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x56a30fc54d118ac2;

    // 0x140a3418b: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9410;

    // 0x140a3419c: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = 0x9e;
    *(uint8_t*)0x7fff001fecd6 = 0x9f;
    *(uint8_t*)0x7fff001fecd5 = 0xef;
    *(uint8_t*)0x7fff001fecd4 = 0xa;
    *(uint8_t*)0x7fff001fecd3 = 0x6c;
    *(uint8_t*)0x7fff001fecd2 = 0x30;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v9439;

    // 0x140a341dd: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0xb0;
    *(uint8_t*)0x7fff001fecfe = 0xa1;
    *(uint8_t*)0x7fff001fecfd = 0xbc;
    *(uint8_t*)0x7fff001fecfc = 0x4e;
    *(uint8_t*)0x7fff001fecfb = 0xd9;
    *(uint8_t*)0x7fff001fecfa = 0x62;
    *(uint8_t*)0x7fff001fecf9 = 0x14;
    *(uint64_t*)0x7fff001fecf8 = v9531;

    // 0x140a341ee: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9550;

    // 0x140a34211: lea edi, [rax + 1]
    *(bytes<0>*)<sym> = t552;

    // 0x140a34214: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t553;
    *(uint8_t*)0x7fff001fed06 = t554;
    *(uint8_t*)0x7fff001fed05 = t555;
    *(uint8_t*)0x7fff001fed04 = t556;
    *(uint8_t*)0x7fff001fed03 = t557;
    *(uint8_t*)0x7fff001fed02 = t558;
    *(uint8_t*)0x7fff001fed01 = t559;
    *(uint64_t*)0x7fff001fed00 = v9600;

    // 0x140a3421f: and r8d, edi
    *(bytes<0>*)<sym> = t560;

    // 0x140a3426f: mov ebx, eax
    *(bytes<0>*)<sym> = t561;

    // 0x140a34271: or ebx, r10d
    *(bytes<0>*)<sym> = t562;

    // 0x140a34277: cmp r9, rsi
    *(bytes<0>*)<sym> = t563;

    // 0x140a34281: cmp rdx, rsi
    *(bytes<0>*)<sym> = t564;

    // 0x140a3428b: cmp rdi, rcx
    *(bytes<0>*)<sym> = t565;

    // 0x140a3428e: adc r9d, ebx
    *(bytes<0>*)<sym> = t566;

    // 0x140a34291: add eax, r10d
    *(bytes<0>*)<sym> = t567;

    // 0x140a34294: cmp rdi, rdx
    *(bytes<0>*)<sym> = t568;

    // 0x140a34297: adc eax, r14d
    *(bytes<0>*)<sym> = t569;

    // 0x140a3429a: sub eax, r9d
    *(bytes<0>*)<sym> = t570;

    // 0x140a342b9: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = t571;
    *(uint8_t*)0x7fff001fee2e = t572;
    *(uint8_t*)0x7fff001fee2d = t573;
    *(uint8_t*)0x7fff001fee2c = t574;
    *(uint8_t*)0x7fff001fee2b = t575;
    *(uint8_t*)0x7fff001fee2a = t576;
    *(uint8_t*)0x7fff001fee29 = t577;
    *(uint64_t*)0x7fff001fee28 = v9845;

    // 0x140a342c5: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v9872;

    // 0x140a342d5: mov ecx, edi
    *(bytes<0>*)<sym> = t578;

    // 0x140a342d7: and ecx, edx
    *(bytes<0>*)<sym> = t579;

    // 0x140a342de: mov eax, edi
    *(bytes<0>*)<sym> = t578;

    // 0x140a342e0: and eax, esi
    *(bytes<0>*)<sym> = t580;

    // 0x140a342e2: add eax, eax
    *(bytes<0>*)<sym> = t581;

    // 0x140a342e4: add esi, edi
    *(bytes<0>*)<sym> = t582;

    // 0x140a342e6: and esi, edx
    *(bytes<0>*)<sym> = t583;

    // 0x140a342e8: neg eax
    *(bytes<0>*)<sym> = t584;

    // 0x140a342ea: lea ebx, [rdi + rax]
    *(bytes<0>*)<sym> = t585;

    // 0x140a342ed: add ebx, 0x4cc6c
    *(bytes<0>*)<sym> = t586;

    // 0x140a342f3: and ebx, edx
    *(bytes<0>*)<sym> = t587;

    // 0x140a342fc: mov r15d, eax
    *(bytes<0>*)<sym> = t588;

    // 0x140a342ff: and r15d, edx
    *(bytes<0>*)<sym> = t589;

    // 0x140a3430c: and edx, 0x902ea
    *(bytes<0>*)<sym> = t590;

    // 0x140a34315: cmp ebx, esi
    *(bytes<0>*)<sym> = t591;

    // 0x140a34330: mov qword ptr [rdi + r8], r9
    *(uint8_t*)0x7fff001fec97 = t592;
    *(uint8_t*)0x7fff001fec96 = t593;
    *(uint8_t*)0x7fff001fec95 = t594;
    *(uint8_t*)0x7fff001fec94 = t595;
    *(uint8_t*)0x7fff001fec93 = t596;
    *(uint8_t*)0x7fff001fec92 = t597;
    *(uint8_t*)0x7fff001fec91 = t598;
    *(uint64_t*)0x7fff001fec90 = v10028;

    // 0x140a34334: cmp esi, ecx
    *(bytes<0>*)<sym> = t599;

    // 0x140a34336: adc eax, 0x48175
    *(bytes<0>*)<sym> = t600;

    // 0x140a34350: mov qword ptr [rsi + r8], rcx
    *(uint64_t*)0x7fff001fec90 = v10062;

    // 0x140a34356: sub ecx, edx
    *(bytes<0>*)<sym> = t601;

    // 0x140a34358: sub ecx, r10d
    *(bytes<0>*)<sym> = t602;

    // 0x140a34369: and esi, edi
    *(bytes<0>*)<sym> = t603;

    // 0x140a34375: mov r12d, ecx
    *(bytes<0>*)<sym> = t604;

    // 0x140a34378: and r12d, edi
    *(bytes<0>*)<sym> = t605;

    // 0x140a3437f: and r9d, 0x3ef8
    *(bytes<0>*)<sym> = t606;

    // 0x140a34386: and eax, edi
    *(bytes<0>*)<sym> = t607;

    // 0x140a3438b: cmp esi, eax
    *(bytes<0>*)<sym> = t608;

    // 0x140a34391: or edx, r10d
    *(bytes<0>*)<sym> = t609;

    // 0x140a34394: neg edx
    *(bytes<0>*)<sym> = t610;

    // 0x140a34398: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t611;

    // 0x140a343a2: mov esi, edi
    *(bytes<0>*)<sym> = t612;

    // 0x140a343a4: and esi, r10d
    *(bytes<0>*)<sym> = t613;

    // 0x140a343a7: or esi, r14d
    *(bytes<0>*)<sym> = t614;

    // 0x140a343aa: cmp eax, r15d
    *(bytes<0>*)<sym> = t615;

    // 0x140a343ad: adc ecx, 0x101f7c
    *(bytes<0>*)<sym> = t616;

    // 0x140a343c1: mov qword ptr [rax + rdx], r8
    *(uint8_t*)0x7fff001fec97 = 0xcf;
    *(uint8_t*)0x7fff001fec96 = 0xd2;
    *(uint8_t*)0x7fff001fec95 = 0x7d;
    *(uint8_t*)0x7fff001fec94 = 0x17;
    *(uint8_t*)0x7fff001fec93 = 0x91;
    *(uint8_t*)0x7fff001fec92 = 0x3e;
    *(uint8_t*)0x7fff001fec91 = 0x2e;
    *(uint64_t*)0x7fff001fec90 = v10060;

    // 0x140a343d5: sub r8d, r9d
    *(bytes<0>*)<sym> = t617;

    // 0x140a343d8: sub r8d, esi
    *(bytes<0>*)<sym> = t618;

    // 0x140a343f4: xor eax, r8d
    *(bytes<0>*)<sym> = t619;

    // 0x140a343fd: and ebx, r8d
    *(bytes<0>*)<sym> = t620;

    // 0x140a34400: and ecx, r8d
    *(bytes<0>*)<sym> = t621;

    // 0x140a34403: cmp r12d, ecx
    *(bytes<0>*)<sym> = t622;

    // 0x140a3440d: cmp ebx, ecx
    *(bytes<0>*)<sym> = t623;

    // 0x140a34427: mov qword ptr [rax + rbx], r15
    *(uint64_t*)0x7fff001ff068 = v10389;

    // 0x140a34431: or esi, r9d
    *(bytes<0>*)<sym> = t624;

    // 0x140a34449: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10428;

    // 0x140a34465: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10445;

    // 0x140a3447e: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10462;

    // 0x140a34497: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v10479;

    // 0x140a344c5: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10502;

    // 0x140a344e1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10519;

    // 0x140a344f0: movzx eax, al
    *(bytes<0>*)<sym> = t625;
    *(bytes<0>*)<sym> = t626;

    // 0x140a3453b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10642;

    // 0x140a34587: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t627;
    *(uint8_t*)0x7fff001fee2e = t628;
    *(uint8_t*)0x7fff001fee2d = t629;
    *(uint8_t*)0x7fff001fee2c = t630;
    *(uint8_t*)0x7fff001fee2b = t631;
    *(uint8_t*)0x7fff001fee2a = t632;
    *(uint8_t*)0x7fff001fee29 = t633;
    *(uint64_t*)0x7fff001fee28 = v10748;

    // 0x140a345c6: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10816;

    // 0x140a345ee: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t634;
    *(uint8_t*)0x7fff001fed7e = t635;
    *(uint8_t*)0x7fff001fed7d = t636;
    *(uint8_t*)0x7fff001fed7c = t637;
    *(uint8_t*)0x7fff001fed7b = t638;
    *(uint8_t*)0x7fff001fed7a = t639;
    *(uint8_t*)0x7fff001fed79 = t640;
    *(uint64_t*)0x7fff001fed78 = v10872;

    // 0x140a3462e: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10968;

    // 0x140a34642: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10999;

    // 0x140a34692: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10997;

    // 0x140a3469d: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11126;

    // 0x140a346d7: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11221;

    // 0x140a34746: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x140a34757: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0xfffffff9;

    // 0x140a3476e: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x7;

    // 0x140a34865: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11758;

    // 0x140a34898: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t641;
    *(uint8_t*)0x7fff001fed4e = t642;
    *(uint8_t*)0x7fff001fed4d = t643;
    *(uint8_t*)0x7fff001fed4c = t644;
    *(uint8_t*)0x7fff001fed4b = t645;
    *(uint8_t*)0x7fff001fed4a = t646;
    *(uint8_t*)0x7fff001fed49 = t647;
    *(uint64_t*)0x7fff001fed48 = v11818;

    // 0x140a348b4: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11853;

    // 0x140a34900: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11970;

    // 0x140a34919: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12005;

    // 0x140a34933: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12034;

    // 0x140a34969: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t648;
    *(uint8_t*)0x7fff001fedee = t649;
    *(uint8_t*)0x7fff001feded = t650;
    *(uint8_t*)0x7fff001fedec = t651;
    *(uint8_t*)0x7fff001fedeb = t652;
    *(uint8_t*)0x7fff001fedea = t653;
    *(uint8_t*)0x7fff001fede9 = t654;
    *(uint64_t*)0x7fff001fede8 = v12078;

    // 0x140a3497e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12119;

    // 0x140a34989: mov eax, ecx
    *(bytes<0>*)<sym> = t655;

    // 0x140a34990: and eax, edx
    *(bytes<0>*)<sym> = t656;

    // 0x140a34992: mov edi, ecx
    *(bytes<0>*)<sym> = t655;

    // 0x140a34994: and edi, 0x37d401
    *(bytes<0>*)<sym> = t657;

    // 0x140a3499a: add edi, edi
    *(bytes<0>*)<sym> = t658;

    // 0x140a3499c: lea r15d, [rcx - 0x482bff]
    *(bytes<0>*)<sym> = t659;

    // 0x140a349a3: and r15d, edx
    *(bytes<0>*)<sym> = t660;

    // 0x140a349a6: neg edi
    *(bytes<0>*)<sym> = t661;

    // 0x140a349a8: lea r11d, [rcx + rdi]
    *(bytes<0>*)<sym> = t662;

    // 0x140a349ac: add r11d, 0xffb7d401
    *(bytes<0>*)<sym> = t663;

    // 0x140a349b3: and r11d, edx
    *(bytes<0>*)<sym> = t664;

    // 0x140a349bd: mov ebx, edi
    *(bytes<0>*)<sym> = t665;

    // 0x140a349bf: and ebx, edx
    *(bytes<0>*)<sym> = t666;

    // 0x140a349ce: and r12d, 0x1c24a1
    *(bytes<0>*)<sym> = t667;

    // 0x140a349d8: cmp r11d, r15d
    *(bytes<0>*)<sym> = t668;

    // 0x140a349df: cmp r15d, eax
    *(bytes<0>*)<sym> = t669;

    // 0x140a349e2: adc edi, 0xe1250
    *(bytes<0>*)<sym> = t670;

    // 0x140a349ea: sub eax, r12d
    *(bytes<0>*)<sym> = t671;

    // 0x140a349ed: sub eax, r13d
    *(bytes<0>*)<sym> = t672;

    // 0x140a349f9: and edx, r10d
    *(bytes<0>*)<sym> = t673;

    // 0x140a349fc: and edi, r10d
    *(bytes<0>*)<sym> = t674;

    // 0x140a34a0d: and r10d, 0x1b308
    *(bytes<0>*)<sym> = t675;

    // 0x140a34a16: cmp edx, edi
    *(bytes<0>*)<sym> = t676;

    // 0x140a34a1d: add r12d, r13d
    *(bytes<0>*)<sym> = t677;

    // 0x140a34a23: and eax, r13d
    *(bytes<0>*)<sym> = t678;

    // 0x140a34a26: or eax, ecx
    *(bytes<0>*)<sym> = t679;

    // 0x140a34a28: or eax, r10d
    *(bytes<0>*)<sym> = t680;

    // 0x140a34a2b: cmp edi, ebx
    *(bytes<0>*)<sym> = t681;

    // 0x140a34a50: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = 0xb0;
    *(uint8_t*)0x7fff001fee46 = 0xa1;
    *(uint8_t*)0x7fff001fee45 = 0xbc;
    *(uint8_t*)0x7fff001fee44 = 0x4e;
    *(uint8_t*)0x7fff001fee43 = 0xd9;
    *(uint8_t*)0x7fff001fee42 = 0x62;
    *(uint8_t*)0x7fff001fee41 = 0x14;
    *(uint64_t*)0x7fff001fee40 = v12435;

    // 0x140a34a58: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t682;
    *(uint8_t*)0x7fff001fee4e = t683;
    *(uint8_t*)0x7fff001fee4d = t684;
    *(uint8_t*)0x7fff001fee4c = t685;
    *(uint8_t*)0x7fff001fee4b = t686;
    *(uint8_t*)0x7fff001fee4a = t687;
    *(uint8_t*)0x7fff001fee49 = t688;
    *(uint64_t*)0x7fff001fee48 = v12448;

    // 0x140a34a64: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t689;
    *(uint8_t*)0x7fff001fee76 = t690;
    *(uint8_t*)0x7fff001fee75 = t691;
    *(uint8_t*)0x7fff001fee74 = t692;
    *(uint8_t*)0x7fff001fee73 = t693;
    *(uint8_t*)0x7fff001fee72 = t694;
    *(uint8_t*)0x7fff001fee71 = t695;
    *(uint64_t*)0x7fff001fee70 = v12461;

    // 0x140a34a6d: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v12474;

    // 0x140a34a76: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v12487;

    // 0x140a34a7f: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v12500;

    // 0x140a34a87: mov qword ptr [r12 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t696;
    *(uint8_t*)0x7fff001fef2e = t697;
    *(uint8_t*)0x7fff001fef2d = t698;
    *(uint8_t*)0x7fff001fef2c = t699;
    *(uint8_t*)0x7fff001fef2b = t700;
    *(uint8_t*)0x7fff001fef2a = t701;
    *(uint8_t*)0x7fff001fef29 = t702;
    *(uint64_t*)0x7fff001fef28 = v11540;

    // 0x140a34a8f: mov qword ptr [r12 + 0xf0], r9
    *(uint64_t*)0x7fff001fef30 = v11696;

    // 0x140a34a9e: mov qword ptr [r12 + 0xf8], rcx
    *(uint64_t*)0x7fff001fef38 = v12535;

    // 0x140a34aad: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t703;
    *(uint8_t*)0x7fff001fef46 = t704;
    *(uint8_t*)0x7fff001fef45 = t705;
    *(uint8_t*)0x7fff001fef44 = t706;
    *(uint8_t*)0x7fff001fef43 = t707;
    *(uint8_t*)0x7fff001fef42 = t708;
    *(uint8_t*)0x7fff001fef41 = t709;
    *(uint64_t*)0x7fff001fef40 = v12548;

    // 0x140a34ab9: mov qword ptr [r12 + 0x120], rcx
    *(uint64_t*)0x7fff001fef60 = v12561;

    // 0x140a34ac5: mov qword ptr [r12 + 0x150], rcx
    *(uint64_t*)0x7fff001fef90 = v12574;

    // 0x140a34ad1: mov qword ptr [r12 + 0x158], rcx
    *(uint64_t*)0x7fff001fef98 = v12587;

    // 0x140a34ade: sub r15d, eax
    *(bytes<0>*)<sym> = t710;

    // 0x140a34af2: add r15d, 0xffffd984
    *(bytes<0>*)<sym> = t711;

    // 0x140a34b3a: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t712;
    *(uint8_t*)0x7fff001fefb6 = t713;
    *(uint8_t*)0x7fff001fefb5 = t714;
    *(uint8_t*)0x7fff001fefb4 = t715;
    *(uint8_t*)0x7fff001fefb3 = t716;
    *(uint8_t*)0x7fff001fefb2 = t717;
    *(uint8_t*)0x7fff001fefb1 = t718;
    *(uint64_t*)0x7fff001fefb0 = v12738;

    // 0x140a34bf6: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v12950;

    // 0x140a34c42: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v13024;

    // 0x140a34c51: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x49;
    *(uint8_t*)0x7fff001fefe9 = 0xbb;
    *(uint64_t*)0x7fff001fefe8 = v13043;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v13256;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff18f = 0x0;
    *(uint8_t*)0x7fff001ff18e = 0x0;
    *(uint8_t*)0x7fff001ff18d = 0x0;
    *(uint8_t*)0x7fff001ff18c = 0x0;
    *(uint8_t*)0x7fff001ff18b = 0x0;
    *(uint8_t*)0x7fff001ff18a = 0x0;
    *(uint8_t*)0x7fff001ff189 = 0x0;
    *(uint128_t*)0x7fff001ff188 = 0x0;
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint8_t*)0x7fff001ff180 = 0x0;
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint128_t*)0x7fff001ff178 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t719;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff177 = v2644;
    *(uint8_t*)0x7fff001ff176 = v2645;
    *(uint8_t*)0x7fff001ff175 = v2646;
    *(uint8_t*)0x7fff001ff174 = v2647;
    *(uint8_t*)0x7fff001ff173 = v2648;
    *(uint8_t*)0x7fff001ff172 = v2649;
    *(uint8_t*)0x7fff001ff171 = v2650;
    *(uint8_t*)0x7fff001ff170 = v2651;
    *(uint8_t*)0x7fff001ff16f = v12747;
    *(uint8_t*)0x7fff001ff16e = v12748;
    *(uint8_t*)0x7fff001ff16d = v12749;
    *(uint8_t*)0x7fff001ff16c = v12750;
    *(uint8_t*)0x7fff001ff16b = v12751;
    *(uint8_t*)0x7fff001ff16a = v12752;
    *(uint8_t*)0x7fff001ff169 = v12753;
    *(uint128_t*)0x7fff001ff168 = v13342;
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint8_t*)0x7fff001ff160 = 0x0;
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint128_t*)0x7fff001ff158 = 0x0;
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint8_t*)0x7fff001ff150 = 0x0;
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint128_t*)0x7fff001ff148 = 0x0;
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint8_t*)0x7fff001ff140 = 0x0;
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint128_t*)0x7fff001ff138 = 0x0;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint8_t*)0x7fff001ff130 = 0x0;
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint128_t*)0x7fff001ff128 = 0x0;
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint8_t*)0x7fff001ff120 = 0x0;
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint128_t*)0x7fff001ff118 = 0x0;
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint8_t*)0x7fff001ff110 = 0x0;
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint128_t*)0x7fff001ff108 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t720;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff107 = v2494;
    *(uint8_t*)0x7fff001ff106 = v2495;
    *(uint8_t*)0x7fff001ff105 = v2496;
    *(uint8_t*)0x7fff001ff104 = v2497;
    *(uint8_t*)0x7fff001ff103 = v2498;
    *(uint8_t*)0x7fff001ff102 = v2499;
    *(uint8_t*)0x7fff001ff101 = v2500;
    *(uint8_t*)0x7fff001ff100 = v2501;
    *(uint8_t*)0x7fff001ff0ff = v12551;
    *(uint8_t*)0x7fff001ff0fe = v12552;
    *(uint8_t*)0x7fff001ff0fd = v12553;
    *(uint8_t*)0x7fff001ff0fc = v12554;
    *(uint8_t*)0x7fff001ff0fb = v12555;
    *(uint8_t*)0x7fff001ff0fa = v12556;
    *(uint8_t*)0x7fff001ff0f9 = v12557;
    *(uint128_t*)0x7fff001ff0f8 = v13553;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint8_t*)0x7fff001ff0f0 = 0x0;
    *(uint128_t*)0x7fff001ff0e8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t721;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0e7 = v12514;
    *(uint8_t*)0x7fff001ff0e6 = v12515;
    *(uint8_t*)0x7fff001ff0e5 = v12516;
    *(uint8_t*)0x7fff001ff0e4 = v12517;
    *(uint8_t*)0x7fff001ff0e3 = v12518;
    *(uint8_t*)0x7fff001ff0e2 = v12519;
    *(uint8_t*)0x7fff001ff0e1 = v12520;
    *(uint8_t*)0x7fff001ff0df = v2431;
    *(uint8_t*)0x7fff001ff0de = v2432;
    *(uint8_t*)0x7fff001ff0dd = v2433;
    *(uint8_t*)0x7fff001ff0dc = v2434;
    *(uint8_t*)0x7fff001ff0db = v2435;
    *(uint8_t*)0x7fff001ff0da = v2436;
    *(uint8_t*)0x7fff001ff0d9 = v2437;
    *(uint128_t*)0x7fff001ff0d8 = v13614;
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
    *(uint8_t*)0x7fff001ff0bc = 0x1;
    *(uint8_t*)0x7fff001ff0bb = 0x40;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x3d;
    *(uint128_t*)0x7fff001ff0b8 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001ff0a5 = 0x7f;
    *(uint8_t*)0x7fff001ff0a4 = 0xff;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x1f;
    *(uint8_t*)0x7fff001ff0a1 = 0xf0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x2;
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
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t722;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v2143;
    *(uint8_t*)0x7fff001ff036 = v2144;
    *(uint8_t*)0x7fff001ff035 = v2145;
    *(uint8_t*)0x7fff001ff034 = v2146;
    *(uint8_t*)0x7fff001ff033 = v2147;
    *(uint8_t*)0x7fff001ff032 = v2148;
    *(uint8_t*)0x7fff001ff031 = v2149;
    *(uint8_t*)0x7fff001ff030 = v2150;
    *(uint8_t*)0x7fff001ff02f = v12464;
    *(uint8_t*)0x7fff001ff02e = v12465;
    *(uint8_t*)0x7fff001ff02d = v12466;
    *(uint8_t*)0x7fff001ff02c = v12467;
    *(uint8_t*)0x7fff001ff02b = v12468;
    *(uint8_t*)0x7fff001ff02a = v12469;
    *(uint8_t*)0x7fff001ff029 = v12470;
    *(uint128_t*)0x7fff001ff028 = v13945;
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
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t723;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v12451;
    *(uint8_t*)0x7fff001ff006 = v12452;
    *(uint8_t*)0x7fff001ff005 = v12453;
    *(uint8_t*)0x7fff001ff004 = v12454;
    *(uint8_t*)0x7fff001ff003 = v12455;
    *(uint8_t*)0x7fff001ff002 = v12456;
    *(uint8_t*)0x7fff001ff001 = v12457;
    *(uint8_t*)0x7fff001fefff = v12438;
    *(uint8_t*)0x7fff001feffe = v12439;
    *(uint8_t*)0x7fff001feffd = v12440;
    *(uint8_t*)0x7fff001feffc = v12441;
    *(uint8_t*)0x7fff001feffb = v12442;
    *(uint8_t*)0x7fff001feffa = v12443;
    *(uint8_t*)0x7fff001feff9 = v12444;
    *(uint128_t*)0x7fff001feff8 = v14036;

    // 0x142b8d6f3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001feff8 = v14091;

    // 0x142b8d701: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff19f = 0xf2;
    *(uint8_t*)0x7fff001ff19e = 0xd1;
    *(uint8_t*)0x7fff001ff19d = 0xb7;
    *(uint8_t*)0x7fff001ff19c = 0xf7;
    *(uint8_t*)0x7fff001ff19b = 0x2b;
    *(uint8_t*)0x7fff001ff19a = 0x46;
    *(uint8_t*)0x7fff001ff199 = 0xac;
    *(uint64_t*)0x7fff001ff198 = v14110;

    // 0x142b8d713: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001ff1a7 = 0xee;
    *(uint8_t*)0x7fff001ff1a6 = 0x78;
    *(uint8_t*)0x7fff001ff1a5 = 0x53;
    *(uint8_t*)0x7fff001ff1a4 = 0xa3;
    *(uint8_t*)0x7fff001ff1a3 = 0x4c;
    *(uint8_t*)0x7fff001ff1a2 = 0xb9;
    *(uint8_t*)0x7fff001ff1a1 = 0xf9;
    *(uint64_t*)0x7fff001ff1a0 = v14123;

    // 0x142b8d728: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001ff1af = 0x3a;
    *(uint8_t*)0x7fff001ff1ae = 0xb4;
    *(uint8_t*)0x7fff001ff1ad = 0x67;
    *(uint8_t*)0x7fff001ff1ac = 0xc6;
    *(uint8_t*)0x7fff001ff1ab = 0xd8;
    *(uint8_t*)0x7fff001ff1aa = 0xae;
    *(uint8_t*)0x7fff001ff1a9 = 0xd8;
    *(uint64_t*)0x7fff001ff1a8 = v14138;

    // 0x1410680d8: push rbp
    *(uint8_t*)0x7fff001fefe7 = t724;
    *(uint8_t*)0x7fff001fefe6 = t725;
    *(uint8_t*)0x7fff001fefe5 = t726;
    *(uint8_t*)0x7fff001fefe4 = t727;
    *(uint8_t*)0x7fff001fefe3 = t728;
    *(uint8_t*)0x7fff001fefe2 = t729;
    *(uint8_t*)0x7fff001fefe1 = t730;
    *(uint64_t*)0x7fff001fefe0 = v13252;

    // 0x1410680eb: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fefc8 = v14199;

    // 0x1410680f7: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x3d;
    *(uint64_t*)0x7fff001fef68 = v14212;

    // 0x14106811c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe484f97d70798140;

    // 0x141068122: mov dword ptr [rbp - 0x28], edx
    *(uint32_t*)0x7fff001fefb8 = 0x0;

    // 0x141068131: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf0edd87e07f14e04;

    // 0x141068138: mov dword ptr [rbp - 0x40], esi
    *(uint32_t*)0x7fff001fefa0 = 0x0;

    // 0x141068145: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf0edd87e07f14e03;

    // 0x14106814b: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fefdf = 0x1;

    // 0x14106817a: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fefb0 = v14311;

    // 0x1410681b7: cmp r9, rax
    *(bytes<0>*)<sym> = 0x729242892f81af7a;

    // 0x1410681c0: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fefa8 = v14442;

    // 0x1410681d4: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fef9f = 0x3a;
    *(uint8_t*)0x7fff001fef9e = 0xb4;
    *(uint8_t*)0x7fff001fef9d = 0x67;
    *(uint8_t*)0x7fff001fef9c = 0xc6;
    *(uint8_t*)0x7fff001fef9b = 0xd8;
    *(uint8_t*)0x7fff001fef9a = 0xae;
    *(uint8_t*)0x7fff001fef99 = 0xd8;
    *(uint64_t*)0x7fff001fef98 = v14225;

    // 0x141068223: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fefd0 = v14557;

    // 0x141068241: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v14579;

    // 0x141068256: cmp rax, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x14106825c: cmp rax, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141068262: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x7f;
    *(uint8_t*)0x7fff001fef24 = 0xff;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x1f;
    *(uint8_t*)0x7fff001fef21 = 0xef;
    *(uint64_t*)0x7fff001fef20 = v14588;

    // 0x14106826c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fef77 = 0xb1;
    *(uint8_t*)0x7fff001fef76 = 0x2f;
    *(uint8_t*)0x7fff001fef75 = 0xb;
    *(uint8_t*)0x7fff001fef74 = 0xe4;
    *(uint8_t*)0x7fff001fef73 = 0x52;
    *(uint8_t*)0x7fff001fef72 = 0x80;
    *(uint8_t*)0x7fff001fef71 = 0x9c;
    *(uint64_t*)0x7fff001fef70 = v14675;

    // 0x141068274: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fef37 = t731;
    *(uint8_t*)0x7fff001fef36 = t732;
    *(uint8_t*)0x7fff001fef35 = t733;
    *(uint8_t*)0x7fff001fef34 = t734;
    *(uint8_t*)0x7fff001fef33 = t735;
    *(uint8_t*)0x7fff001fef32 = t736;
    *(uint8_t*)0x7fff001fef31 = t737;
    *(uint64_t*)0x7fff001fef30 = v14688;

    // 0x14106827f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fef1f = t738;
    *(uint8_t*)0x7fff001fef1e = t739;
    *(uint8_t*)0x7fff001fef1d = t740;
    *(uint8_t*)0x7fff001fef1c = t741;
    *(uint8_t*)0x7fff001fef1b = t742;
    *(uint8_t*)0x7fff001fef1a = t743;
    *(uint8_t*)0x7fff001fef19 = t744;
    *(uint64_t*)0x7fff001fef18 = v14701;

    // 0x14106828a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v14714;

    // 0x141068295: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fef17 = t745;
    *(uint8_t*)0x7fff001fef16 = t746;
    *(uint8_t*)0x7fff001fef15 = t747;
    *(uint8_t*)0x7fff001fef14 = t748;
    *(uint8_t*)0x7fff001fef13 = t749;
    *(uint8_t*)0x7fff001fef12 = t750;
    *(uint8_t*)0x7fff001fef11 = t751;
    *(uint64_t*)0x7fff001fef10 = v14727;

    // 0x1410682a3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v14740;

    // 0x1410682b8: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fef87 = t752;
    *(uint8_t*)0x7fff001fef86 = t753;
    *(uint8_t*)0x7fff001fef85 = t754;
    *(uint8_t*)0x7fff001fef84 = t755;
    *(uint8_t*)0x7fff001fef83 = t756;
    *(uint8_t*)0x7fff001fef82 = t757;
    *(uint8_t*)0x7fff001fef81 = t758;
    *(uint64_t*)0x7fff001fef80 = v14755;

    // 0x1410682ca: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v14770;

    // 0x1410682d8: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint64_t*)0x7fff001feed8 = v14783;

    // 0x1410682e6: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001feeef = t759;
    *(uint8_t*)0x7fff001feeee = t760;
    *(uint8_t*)0x7fff001feeed = t761;
    *(uint8_t*)0x7fff001feeec = t762;
    *(uint8_t*)0x7fff001feeeb = t763;
    *(uint8_t*)0x7fff001feeea = t764;
    *(uint8_t*)0x7fff001feee9 = t765;
    *(uint64_t*)0x7fff001feee8 = v14796;

    // 0x1410682f4: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v14809;

    // 0x141068302: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001feee7 = 0xf2;
    *(uint8_t*)0x7fff001feee6 = 0xd1;
    *(uint8_t*)0x7fff001feee5 = 0xb7;
    *(uint8_t*)0x7fff001feee4 = 0xf7;
    *(uint8_t*)0x7fff001feee3 = 0x2b;
    *(uint8_t*)0x7fff001feee2 = 0x46;
    *(uint8_t*)0x7fff001feee1 = 0xac;
    *(uint64_t*)0x7fff001feee0 = v14822;

    // 0x14106830f: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fefc0 = 0x4cb9f94c;

    // 0x141068320: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v14846;

    // 0x141068339: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x69;
    *(uint64_t*)0x7fff001fef00 = v14885;

    // 0x14106834e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v14905;

    // 0x141068355: mov qword ptr [r9 + r10], rdi
    *(uint64_t*)0x7fff001feed0 = v14885;

    // 0x1410683b2: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x2000000001;

    // 0x1410683bb: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1410683c8: mov qword ptr [rcx + r10], rax
    *(uint64_t*)0x7fff001feed0 = v15049;

    // 0x141068428: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fefd0 = v15167;

    // 0x14106846e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fef47 = 0xa7;
    *(uint8_t*)0x7fff001fef46 = 0x43;
    *(uint8_t*)0x7fff001fef45 = 0x82;
    *(uint8_t*)0x7fff001fef44 = 0x8c;
    *(uint8_t*)0x7fff001fef43 = 0xb3;
    *(uint8_t*)0x7fff001fef42 = 0x77;
    *(uint8_t*)0x7fff001fef41 = 0xb6;
    *(uint64_t*)0x7fff001fef40 = v15244;

    // 0x141068526: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v14768;

    // 0x14106859c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe3f4ae435b39ec95;

    // 0x14106863c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fef57 = 0x79;
    *(uint8_t*)0x7fff001fef56 = 0xf;
    *(uint8_t*)0x7fff001fef55 = 0x49;
    *(uint8_t*)0x7fff001fef54 = 0x74;
    *(uint8_t*)0x7fff001fef53 = 0x5a;
    *(uint8_t*)0x7fff001fef52 = 0xae;
    *(uint8_t*)0x7fff001fef51 = 0x8b;
    *(uint64_t*)0x7fff001fef50 = v15782;

    // 0x14106865d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fef4f = 0xf;
    *(uint8_t*)0x7fff001fef4e = 0x14;
    *(uint8_t*)0x7fff001fef4d = 0xfe;
    *(uint8_t*)0x7fff001fef4c = 0x42;
    *(uint8_t*)0x7fff001fef4b = 0x2b;
    *(uint8_t*)0x7fff001fef4a = 0x68;
    *(uint8_t*)0x7fff001fef49 = 0x97;
    *(uint64_t*)0x7fff001fef48 = v15822;

    // 0x1410686a6: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fef5f = 0xd6;
    *(uint8_t*)0x7fff001fef5e = 0x1c;
    *(uint8_t*)0x7fff001fef5d = 0x42;
    *(uint8_t*)0x7fff001fef5c = 0x75;
    *(uint8_t*)0x7fff001fef5b = 0x69;
    *(uint8_t*)0x7fff001fef5a = 0xd3;
    *(uint8_t*)0x7fff001fef59 = 0x39;
    *(uint64_t*)0x7fff001fef58 = v15904;

    // 0x1410686b5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v15928;

    // 0x14106870d: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v16035;

    // 0x141068825: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v16381;

    // 0x141068848: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v16429;

    // 0x14106895e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v16739;

    // 0x141068973: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v16770;

    // 0x1410689bd: mov qword ptr [rcx + r15], r13
    *(uint8_t*)0x7fff001feed7 = 0xa7;
    *(uint8_t*)0x7fff001feed6 = 0x43;
    *(uint8_t*)0x7fff001feed5 = 0x82;
    *(uint8_t*)0x7fff001feed4 = 0x8c;
    *(uint8_t*)0x7fff001feed3 = 0xb3;
    *(uint8_t*)0x7fff001feed2 = 0x77;
    *(uint8_t*)0x7fff001feed1 = 0xb6;
    *(uint64_t*)0x7fff001feed0 = v16847;

    // 0x141068a08: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v16860;

    // 0x141068a12: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fefaf = 0xed;
    *(uint8_t*)0x7fff001fefae = 0x37;
    *(uint8_t*)0x7fff001fefad = 0x82;
    *(uint8_t*)0x7fff001fefac = 0xda;
    *(uint8_t*)0x7fff001fefab = 0x6;
    *(uint8_t*)0x7fff001fefaa = 0x1a;
    *(uint8_t*)0x7fff001fefa9 = 0x91;
    *(uint64_t*)0x7fff001fefa8 = v16986;

    // 0x141068add: cmp r8, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141068ae7: cmp r10, r15
    *(bytes<0>*)<sym> = v17216;

    // 0x141068af1: mov qword ptr [rdi], r13
    *(uint8_t*)0x7fff001fefff = 0xed;
    *(uint8_t*)0x7fff001feffe = 0x37;
    *(uint8_t*)0x7fff001feffd = 0x82;
    *(uint8_t*)0x7fff001feffc = 0xda;
    *(uint8_t*)0x7fff001feffb = 0x6;
    *(uint8_t*)0x7fff001feffa = 0x1a;
    *(uint8_t*)0x7fff001feff9 = 0x91;
    *(uint64_t*)0x7fff001feff8 = v16994;

    // 0x141068af8: mov qword ptr [rdi + 8], r14
    *(uint8_t*)0x7fff001ff007 = t766;
    *(uint8_t*)0x7fff001ff006 = t767;
    *(uint8_t*)0x7fff001ff005 = t768;
    *(uint8_t*)0x7fff001ff004 = t769;
    *(uint8_t*)0x7fff001ff003 = t770;
    *(uint8_t*)0x7fff001ff002 = t771;
    *(uint8_t*)0x7fff001ff001 = t772;
    *(uint64_t*)0x7fff001ff000 = v17149;

    // 0x141068b75: mov qword ptr [rdi + 0x30], r11
    *(uint8_t*)0x7fff001ff02f = t773;
    *(uint8_t*)0x7fff001ff02e = t774;
    *(uint8_t*)0x7fff001ff02d = t775;
    *(uint8_t*)0x7fff001ff02c = t776;
    *(uint8_t*)0x7fff001ff02b = t777;
    *(uint8_t*)0x7fff001ff02a = t778;
    *(uint8_t*)0x7fff001ff029 = t779;
    *(uint64_t*)0x7fff001ff028 = v17477;

    // 0x141068b98: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xfffffc0000000002;

    // 0x141068ba8: cmp r15, r10
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141068c06: mov qword ptr [rdi + 0xe8], r8
    *(uint8_t*)0x7fff001ff0e7 = t780;
    *(uint8_t*)0x7fff001ff0e6 = t781;
    *(uint8_t*)0x7fff001ff0e5 = t782;
    *(uint8_t*)0x7fff001ff0e4 = t783;
    *(uint8_t*)0x7fff001ff0e3 = t784;
    *(uint8_t*)0x7fff001ff0e2 = t785;
    *(uint8_t*)0x7fff001ff0e1 = t786;
    *(uint64_t*)0x7fff001ff0e0 = v17674;

    // 0x141068c76: mov qword ptr [r15 + 0xf0], r10
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint64_t*)0x7fff001ff0e8 = v17807;

    // 0x141068ccf: mov qword ptr [r13 + 0x100], rsi
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint64_t*)0x7fff001ff0f8 = v17921;

    // 0x141068d78: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001ff16f = t787;
    *(uint8_t*)0x7fff001ff16e = t788;
    *(uint8_t*)0x7fff001ff16d = t789;
    *(uint8_t*)0x7fff001ff16c = t790;
    *(uint8_t*)0x7fff001ff16b = t791;
    *(uint8_t*)0x7fff001ff16a = t792;
    *(uint8_t*)0x7fff001ff169 = t793;
    *(uint64_t*)0x7fff001ff168 = v18116;

    // 0x141068dd1: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001ff197 = 0x4b;
    *(uint8_t*)0x7fff001ff196 = 0x22;
    *(uint8_t*)0x7fff001ff195 = 0x2a;
    *(uint8_t*)0x7fff001ff194 = 0x54;
    *(uint8_t*)0x7fff001ff193 = 0xa2;
    *(uint8_t*)0x7fff001ff192 = 0x7;
    *(uint8_t*)0x7fff001ff191 = 0x11;
    *(uint64_t*)0x7fff001ff190 = v18203;

    // 0x1403a3d52: call 0x14038d18e
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x1;
    *(uint8_t*)0x7fff001feff3 = 0x40;
    *(uint8_t*)0x7fff001feff2 = 0x3a;
    *(uint8_t*)0x7fff001feff1 = 0x3d;
    *(uint64_t*)0x7fff001feff0 = 0x1403a3d57;
```
