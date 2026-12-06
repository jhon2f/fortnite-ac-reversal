# Devirtualized pseudocode — chain bdll_1803fe0ff

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fe0ff` |
| seed | `0x2ebe604ae90833fb` |
| insns_emulated | `4000` |
| expected_insns | `1192` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf4c2ebc8ab3a60f7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2326 |
| raw mem_writes | 5557 |
| stmts after lifting | 7883 |
| constant-only writes before fold | 5918 |
| constant-only writes after fold  | 5918 |
| byte-stores coalesced | 273 |
| stmts killed by DCE | 5128 |
| CSE duplicate RHS avoided | 24 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xa919b7bece534cd5
   rdx = 0x7fff001ff080
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf4c2ebc8ab3a60f9
```

## CSE common sub-expressions

```
    t1 = (v3002 * v2989)
    t2 = (v3010 ^ v3008)
    t3 = (v3014 * v3008)
    t4 = (v3057 >> 0x20)
    t5 = zext<?>(v3066)
    t6 = (v3059 >> (zext<64>(extract<7:0>(v3046)) & 0x3f))
    t7 = (v3078 ^ v3076)
    t8 = (v3080 * v3076)
    t9 = (v3118 >> 0x20)
   t10 = zext<?>(v3127)
   t11 = (v3120 >> (zext<64>(extract<7:0>(v3095)) & 0x3f))
   t12 = (v3069 ^ v3021)
   t13 = (v3137 * v3008)
   t14 = (v3130 ^ v3087)
   t15 = (v3168 ^ v3155)
   t16 = (v3170 * v3155)
   t17 = (v3148 * v3076)
   t18 = (v3196 ^ v3144)
   t19 = (v3209 >> 0x20)
   t20 = zext<?>(v3218)
   t21 = (v3211 >> (zext<64>(extract<7:0>(v3189)) & 0x3f))
   t22 = (v3228 ^ v3202)
   t23 = (v3221 ^ v3177)
   t24 = (v3237 * v3155)
   t25 = (v3244 ^ v3200)
   t26 = (v3268 ^ v3248)
   t27 = (v3270 | v3230)
   t28 = concat(extract<63:8>(v3202), ((v3291 == 1) ? 0x1 : 0x0))
   t29 = (v3012 ^ v3295)
   t30 = (v3297 * v3295)
   t31 = (v3319 >> 0x20)
   t32 = zext<?>(v3328)
   t33 = (v3321 >> (zext<64>(extract<7:0>(v3312)) & 0x3f))
   t34 = (v3331 ^ v3304)
   t35 = (v3338 * v3295)
   t36 = concat(extract<63:8>(v3202), 0x0)
   t37 = (v3345 ^ v3255)
   t38 = concat(0x0, ((v3373 == 1) ? 0x1 : 0x0))
   t39 = concat(extract<63:8>(v3304), 0x1)
   t40 = concat(extract<63:8>(v3304), 0x81)
   t41 = zext<?>(v4388)
   t42 = zext<?>(v4391)
   t43 = zext<?>(v4401)
   t44 = zext<?>(v4404)
   t45 = zext<?>(v4430)
   t46 = zext<?>(v4433)
   t47 = zext<?>(v4442)
   t48 = zext<?>(v4450)
   t49 = zext<?>(v4459)
   t50 = zext<?>(v4468)
   t51 = zext<?>(v4477)
   t52 = (v4485 >> 0x19)
   t53 = zext<?>(v4494)
   t54 = zext<?>(v4497)
   t55 = (v4505 >> 0x18)
   t56 = zext<?>(v4516)
   t57 = concat(0x0, (((~(v4533) & ~(v4537)) == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v4549)
   t59 = zext<?>(v4573)
   t60 = zext<?>(v4582)
   t61 = (v4583 << 0x19)
   t62 = (v4478 | v4593)
   t63 = zext<?>(v4607)
   t64 = zext<?>(v4615)
   t65 = (v4625 >> 0x32)
   t66 = (v4623 >> 0x31)
   t67 = zext<?>(v4641)
   t68 = zext<?>(v4656)
   t69 = concat(0x0, ((v4662 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v4666)
   t71 = concat(0x0, (((~(v4683) & ~(v4687)) == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v4691)
   t73 = zext<?>(v4699)
   t74 = concat(extract<63:16>(v4627), (extract<15:0>(v4627) + zext<?>(v4710)))
   t75 = zext<?>(v4724)
   t76 = (v4733 & v4600)
   t77 = zext<?>(v4742)
   t78 = (v4743 << 0x32)
   t79 = (v4735 | v4751)
   t80 = (v5459 ^ v5455)
   t81 = (v5461 * v5455)
   t82 = (v5491 >> 0x2c)
   t83 = (v5502 >> 0x20)
   t84 = zext<?>(v5511)
   t85 = (v5504 >> (zext<64>(extract<7:0>(v5495)) & 0x3f))
   t86 = (v5514 ^ v5468)
   t87 = (v5548 ^ v5546)
   t88 = (v5552 * v5546)
   t89 = (v5563 >> 0x2c)
   t90 = (v5539 * v5455)
   t91 = (v5578 >> 0x20)
   t92 = zext<?>(v5587)
   t93 = (v5580 >> (zext<64>(extract<7:0>(v5567)) & 0x3f))
   t94 = (v5590 ^ v5559)
   t95 = (v5597 * v5546)
   t96 = (v5574 ^ v5604)
   t97 = (v5655 ^ v5648)
   t98 = (v5672 ^ v5668)
   t99 = (v5674 * v5668)
  t100 = (v5685 >> 0x2c)
  t101 = (v5696 >> 0x20)
  t102 = zext<?>(v5705)
  t103 = (v5698 >> (zext<64>(extract<7:0>(v5689)) & 0x3f))
  t104 = (v5708 ^ v5681)
  t105 = (v5715 * v5668)
  t106 = (v5722 ^ v5604)
  t107 = (v5733 ^ v5726)
  t108 = (v5735 | v5657)
  t109 = concat(extract<63:8>(v5657), ((v5751 == 1) ? 0x1 : 0x0))
  t110 = (v5757 ^ v5755)
  t111 = (v5759 * v5755)
  t112 = (v5770 >> 0x2c)
  t113 = (v5781 >> 0x20)
  t114 = zext<?>(v5790)
  t115 = (v5783 >> (zext<64>(extract<7:0>(v5774)) & 0x3f))
  t116 = (v5793 ^ v5766)
  t117 = (v5800 * v5755)
  t118 = (v5807 ^ v5604)
  t119 = concat(0x0, ((v5840 == 1) ? 0x1 : 0x0))
  t120 = (v5670 ^ v5850)
  t121 = (v5852 * v5850)
  t122 = (v5863 >> 0x2c)
  t123 = (v5874 >> 0x20)
  t124 = zext<?>(v5883)
  t125 = (v5876 >> (zext<64>(extract<7:0>(v5867)) & 0x3f))
  t126 = (v5886 ^ v5859)
  t127 = (v5913 * v5850)
  t128 = (v5920 ^ v5604)
  t129 = (v5964 ^ v5960)
  t130 = (v5966 * v5960)
  t131 = (v5996 >> 0x1c)
  t132 = (v6007 + v5952)
  t133 = (v6017 >> 0x20)
  t134 = zext<?>(v6026)
  t135 = (v6019 >> (zext<64>(extract<7:0>(v6000)) & 0x3f))
  t136 = (v6029 ^ v5973)
  t137 = (v6068 ^ v6066)
  t138 = (v6070 * v6066)
  t139 = (v6081 >> 0x1c)
  t140 = (v6059 * v5960)
  t141 = (v6096 >> 0x20)
  t142 = zext<?>(v6105)
  t143 = (v6098 >> (zext<64>(extract<7:0>(v6085)) & 0x3f))
  t144 = (v6108 ^ v6077)
  t145 = (v6115 * v6066)
  t146 = (v6122 ^ v6092)
  t147 = (v6182 ^ v6175)
  t148 = concat(extract<63:8>(v6175), ((v6189 == 0) ? 0x1 : 0x0))
  t149 = (v6195 ^ v6193)
  t150 = (v6197 * v6193)
  t151 = (v6208 >> 0x1c)
  t152 = (v6219 >> 0x20)
  t153 = zext<?>(v6228)
  t154 = (v6221 >> (zext<64>(extract<7:0>(v6212)) & 0x3f))
  t155 = (v6231 ^ v6204)
  t156 = (v6238 * v6193)
  t157 = (v6245 ^ v6092)
  t158 = (v6256 ^ v6249)
  t159 = concat(0x297498c466caed, ((v6263 == 0) ? 0x1 : 0x0))
  t160 = (v6258 | v6184)
  t161 = concat(0x0, ((v6272 == 1) ? 0x1 : 0x0))
  t162 = (v6278 ^ v6276)
  t163 = (v6280 * v6276)
  t164 = (v6291 >> 0x1c)
  t165 = (v6313 >> 0x20)
  t166 = zext<?>(v6322)
  t167 = (v6315 >> (zext<64>(extract<7:0>(v6295)) & 0x3f))
  t168 = (v6325 ^ v6287)
  t169 = (v6343 * v6276)
  t170 = (v6350 ^ v6092)
  t171 = concat(0x0, ((v6376 == 1) ? 0x1 : 0x0))
  t172 = concat(0xc75fa50ceed43a, ((v6376 == 0) ? 0x1 : 0x0))
  t173 = concat(0xc75fa50ceed43a, (((v6376 == 0) ? 0x1 : 0x0) | ((v6263 == 0) ? 0x1 : 0x0)))
  t174 = concat(extract<63:8>(v6175), (((v6189 == 0) ? 0x1 : 0x0) | 0x1))
  t175 = concat(0xc75fa50ceed43a, ((((v6376 == 0) ? 0x1 : 0x0) | ((v6263 == 0) ? 0x1 : 0x0)) | (((v6189 == 0) ? 0x1 : 0x0) | 0x1)))
  t176 = concat(0x0, (0x81 & ((((v6376 == 0) ? 0x1 : 0x0) | ((v6263 == 0) ? 0x1 : 0x0)) | (((v6189 == 0) ? 0x1 : 0x0) | 0x1))))
  t177 = zext<?>(v6432)
  t178 = (v6437 ^ v6435)
  t179 = (v6439 * v6435)
  t180 = (v6450 >> 0x1c)
  t181 = (v6470 - v6472)
  t182 = (v6472 - v5962)
  t183 = zext<?>(v6582)
  t184 = (v6527 * v6596)
  t185 = (v6614 + v6535)
  t186 = (v6637 >> 0x20)
  t187 = zext<?>(v6646)
  t188 = (v6639 >> (zext<64>(extract<7:0>(v6454)) & 0x3f))
  t189 = (v6649 ^ v6446)
  t190 = (v6678 * v6435)
  t191 = (v6685 ^ v6092)
  t192 = (v6721 ^ v6719)
  t193 = (v6723 * v6719)
  t194 = (v6755 >> 0x20)
  t195 = zext<?>(v6764)
  t196 = (v6757 >> (zext<64>(extract<7:0>(v6738)) & 0x3f))
  t197 = (v6774 + v6747)
  t198 = (v6767 ^ v6730)
  t199 = (v6784 * v6719)
  t200 = (v6791 ^ v3200)
  t201 = (v6875 + v6867)
  t202 = (v6936 * v6938)
  t203 = (v6990 - v6988)
  t204 = (v6992 - v6981)
  t205 = (v7008 + v7000)
  t206 = (v7212 * v7214)
  t207 = (v7220 * v7214)
  t208 = (v7226 * v7214)
  t209 = (v7232 * v7214)
  t210 = (v7465 * v7467)
  t211 = (v7467 - v7473)
  t212 = (v7469 - v7473)
  t213 = (v7568 - v7570)
  t214 = (v7572 * v7580)
  t215 = (v7582 + v7570)
  t216 = (v7570 - v7594)
  t217 = (v7631 - v7594)
  t218 = (v7730 * v7580)
  t219 = (v7734 + v3806)
  t220 = (v7757 * v7759)
  t221 = (v7765 * v7759)
  t222 = (v7886 - v7888)
  t223 = (v7898 + v7890)
  t224 = (v7900 * v7580)
  t225 = (v7914 + v7908)
  t226 = (v8245 * v8227)
  t227 = (v8256 + v4078)
  t228 = (v4097 + zext<?>(v8262))
  t229 = concat(0x0, (0x1 | ((v5740 == 0) ? 0x1 : 0x0)))
  t230 = concat(0x0, ((v5840 == 0) ? 0x1 : 0x0))
  t231 = concat(0x0, (((v5840 == 0) ? 0x1 : 0x0) | ((v5662 == 0) ? 0x1 : 0x0)))
  t232 = concat(0x0, ((((v5840 == 0) ? 0x1 : 0x0) | ((v5662 == 0) ? 0x1 : 0x0)) | (0x1 | ((v5740 == 0) ? 0x1 : 0x0))))
  t233 = zext<?>(v8398)
  t234 = zext<?>(v8412)
  t235 = (v8546 + v5924)
  t236 = (v8570 + v8562)
  t237 = (v8628 + v8626)
  t238 = zext<?>(v8917)
  t239 = zext<?>(v12055)
  t240 = (v12060 ^ v12058)
  t241 = (v12064 * v12058)
  t242 = (v12094 >> 0x3e)
  t243 = (v12123 >> 0x20)
  t244 = zext<?>(v12132)
  t245 = (v12125 >> (zext<64>(extract<7:0>(v12098)) & 0x3f))
  t246 = (v12177 ^ v12175)
  t247 = (v12179 * v12175)
  t248 = (v12190 >> 0x3e)
  t249 = (v12135 ^ v12071)
  t250 = (v12218 >> 0x20)
  t251 = zext<?>(v12227)
  t252 = (v12220 >> (zext<64>(extract<7:0>(v12194)) & 0x3f))
  t253 = (v12211 * v12058)
  t254 = (v12230 ^ v12186)
  t255 = (v12241 * v12175)
  t256 = (v12254 ^ v12252)
  t257 = (v12269 * v12252)
  t258 = (v12280 >> 0x3e)
  t259 = (v12237 ^ v12248)
  t260 = (v12298 >> 0x20)
  t261 = zext<?>(v12307)
  t262 = (v12300 >> (zext<64>(extract<7:0>(v12284)) & 0x3f))
  t263 = (v12317 ^ v12291)
  t264 = (v12310 ^ v12276)
  t265 = (v12326 * v12252)
  t266 = (v12333 ^ v12248)
  t267 = (v12344 ^ v12337)
  t268 = (v12346 | v12319)
  t269 = concat(0x28169c83a237ce, ((v12443 == 1) ? 0x1 : 0x0))
  t270 = (v12256 ^ v12447)
  t271 = (v12449 * v12447)
  t272 = (v12460 >> 0x3e)
  t273 = (v12471 >> 0x20)
  t274 = zext<?>(v12480)
  t275 = (v12473 >> (zext<64>(extract<7:0>(v12464)) & 0x3f))
  t276 = (v12483 ^ v12456)
  t277 = (v12490 * v12447)
  t278 = (v12497 ^ v12248)
  t279 = concat(0x0, ((v12516 == 1) ? 0x1 : 0x0))
  t280 = (v12842 ^ v12840)
  t281 = (v12844 * v12840)
  t282 = (v12855 >> 0x3e)
  t283 = (v12866 >> 0x20)
  t284 = zext<?>(v12875)
  t285 = (v12868 >> (zext<64>(extract<7:0>(v12859)) & 0x3f))
  t286 = (v12878 ^ v12851)
  t287 = (v12885 * v12840)
  t288 = (v12892 ^ v12248)
  t289 = (v12914 - v11654)
  t290 = (v12948 + v12940)
  t291 = (v13237 - v13239)
  t292 = (v13267 - v13257)
  t293 = (v13229 + v13273)
  t294 = (v13269 - v13257)
  t295 = (v13293 - v13289)
  t296 = (v13309 + v13301)
  t297 = (v13241 - v13319)
  t298 = -(v13257)
  t299 = (v13343 - v13289)
  t300 = (v13289 + v13257)
  t301 = (v13456 - v13589)
  t302 = zext<?>(v13635)
  t303 = zext<?>(v13645)
  t304 = zext<?>(v13648)
  t305 = zext<?>(v13656)
  t306 = zext<?>(v13665)
  t307 = zext<?>(v13673)
  t308 = zext<?>(v13682)
  t309 = zext<?>(v13685)
  t310 = zext<?>(v13694)
  t311 = concat(0x0, (((~(v13711) & ~(v13715)) == 1) ? 0x1 : 0x0))
  t312 = concat(0x0, (((~(v13728) & ~(v13732)) == 1) ? 0x1 : 0x0))
  t313 = zext<?>(v13736)
  t314 = zext<?>(v13739)
  t315 = (v13740 << 0x16)
  t316 = (v13695 | v13750)
  t317 = zext<?>(v13764)
  t318 = (v13633 >> 0x16)
  t319 = zext<?>(v13779)
  t320 = zext<?>(v13782)
  t321 = zext<?>(v13790)
  t322 = zext<?>(v13799)
  t323 = concat(0x0, (((~(v13816) & ~(v13820)) == 1) ? 0x1 : 0x0))
  t324 = zext<?>(v13824)
  t325 = zext<?>(v13833)
  t326 = concat(0x0, ((v13854 == 1) ? 0x1 : 0x0))
  t327 = zext<?>(v13858)
  t328 = zext<?>(v13866)
  t329 = zext<?>(v13882)
  t330 = (v13891 & v13757)
  t331 = zext<?>(v13900)
  t332 = (v13901 << 0x2c)
  t333 = (v13893 | v13909)
  t334 = (v13923 * v13916)
  t335 = (v13929 - v13522)
  t336 = (v14797 ^ v14793)
  t337 = (v14799 * v14793)
  t338 = (v14810 >> 0x3e)
  t339 = (v14829 >> 0x20)
  t340 = zext<?>(v14838)
  t341 = (v14831 >> (zext<64>(extract<7:0>(v14816)) & 0x3f))
  t342 = (v14795 ^ v14848)
  t343 = (v14850 * v14848)
  t344 = (v14861 >> 0x3e)
  t345 = (v14841 ^ v14806)
  t346 = (v14885 >> 0x20)
  t347 = zext<?>(v14894)
  t348 = (v14887 >> (zext<64>(extract<7:0>(v14865)) & 0x3f))
  t349 = (v14878 * v14904)
  t350 = (v14897 ^ v14857)
  t351 = (v14910 * v14848)
  t352 = (v14917 ^ v14906)
  t353 = (v14928 ^ v14921)
  t354 = (v14937 * v14930)
  t355 = (v14967 + v14939)
  t356 = (v15019 + v15011)
  t357 = extract<127:64>(zext<?>(v15131))
  t358 = (v15144 + v15139)
  t359 = (v15359 - v15347)
  t360 = (v15391 + v15389)
  t361 = zext<?>(v15804)
  t362 = extract<63:56>(v2059)
  t363 = extract<55:48>(v2059)
  t364 = extract<47:40>(v2059)
  t365 = extract<39:32>(v2059)
  t366 = extract<31:24>(v2059)
  t367 = extract<23:16>(v2059)
  t368 = extract<15:8>(v2059)
  t369 = extract<63:56>(v2050)
  t370 = extract<55:48>(v2050)
  t371 = extract<47:40>(v2050)
  t372 = extract<39:32>(v2050)
  t373 = extract<31:24>(v2050)
  t374 = extract<23:16>(v2050)
  t375 = extract<15:8>(v2050)
  t376 = extract<63:56>(v2056)
  t377 = extract<55:48>(v2056)
  t378 = extract<47:40>(v2056)
  t379 = extract<39:32>(v2056)
  t380 = extract<31:24>(v2056)
  t381 = extract<23:16>(v2056)
  t382 = extract<15:8>(v2056)
  t383 = extract<63:56>(v2048)
  t384 = extract<55:48>(v2048)
  t385 = extract<47:40>(v2048)
  t386 = extract<39:32>(v2048)
  t387 = extract<31:24>(v2048)
  t388 = extract<23:16>(v2048)
  t389 = extract<15:8>(v2048)
  t390 = extract<63:56>(v2049)
  t391 = extract<55:48>(v2049)
  t392 = extract<47:40>(v2049)
  t393 = extract<39:32>(v2049)
  t394 = extract<31:24>(v2049)
  t395 = extract<23:16>(v2049)
  t396 = extract<15:8>(v2049)
  t397 = extract<63:56>(v2055)
  t398 = extract<55:48>(v2055)
  t399 = extract<47:40>(v2055)
  t400 = extract<39:32>(v2055)
  t401 = extract<31:24>(v2055)
  t402 = extract<23:16>(v2055)
  t403 = extract<15:8>(v2055)
  t404 = extract<63:56>(v2054)
  t405 = extract<55:48>(v2054)
  t406 = extract<47:40>(v2054)
  t407 = extract<39:32>(v2054)
  t408 = extract<31:24>(v2054)
  t409 = extract<23:16>(v2054)
  t410 = extract<15:8>(v2054)
  t411 = extract<63:56>(v2051)
  t412 = extract<55:48>(v2051)
  t413 = extract<47:40>(v2051)
  t414 = extract<39:32>(v2051)
  t415 = extract<31:24>(v2051)
  t416 = extract<23:16>(v2051)
  t417 = extract<15:8>(v2051)
  t418 = extract<63:56>(v2247)
  t419 = extract<55:48>(v2247)
  t420 = extract<47:40>(v2247)
  t421 = extract<39:32>(v2247)
  t422 = extract<31:24>(v2247)
  t423 = extract<23:16>(v2247)
  t424 = extract<15:8>(v2247)
  t425 = extract<63:56>(v2058)
  t426 = extract<55:48>(v2058)
  t427 = extract<47:40>(v2058)
  t428 = extract<39:32>(v2058)
  t429 = extract<31:24>(v2058)
  t430 = extract<23:16>(v2058)
  t431 = extract<15:8>(v2058)
  t432 = extract<63:56>(v2053)
  t433 = extract<55:48>(v2053)
  t434 = extract<47:40>(v2053)
  t435 = extract<39:32>(v2053)
  t436 = extract<31:24>(v2053)
  t437 = extract<23:16>(v2053)
  t438 = extract<15:8>(v2053)
  t439 = extract<63:56>(v2057)
  t440 = extract<55:48>(v2057)
  t441 = extract<47:40>(v2057)
  t442 = extract<39:32>(v2057)
  t443 = extract<31:24>(v2057)
  t444 = extract<23:16>(v2057)
  t445 = extract<15:8>(v2057)
  t446 = extract<63:56>(v2989)
  t447 = extract<55:48>(v2989)
  t448 = extract<47:40>(v2989)
  t449 = extract<39:32>(v2989)
  t450 = extract<31:24>(v2989)
  t451 = extract<23:16>(v2989)
  t452 = extract<15:8>(v2989)
  t453 = extract<31:0>(v3046)
  t454 = extract<31:0>(v3095)
  t455 = extract<63:56>(v3012)
  t456 = extract<55:48>(v3012)
  t457 = extract<47:40>(v3012)
  t458 = extract<39:32>(v3012)
  t459 = extract<31:24>(v3012)
  t460 = extract<23:16>(v3012)
  t461 = extract<15:8>(v3012)
  t462 = extract<31:0>(v3189)
  t463 = extract<63:56>(v3200)
  t464 = extract<55:48>(v3200)
  t465 = extract<47:40>(v3200)
  t466 = extract<39:32>(v3200)
  t467 = extract<31:24>(v3200)
  t468 = extract<23:16>(v3200)
  t469 = extract<15:8>(v3200)
  t470 = extract<31:0>(v3312)
  t471 = (v3358 - v3365)
  t472 = extract<63:56>(v3472)
  t473 = extract<55:48>(v3472)
  t474 = extract<47:40>(v3472)
  t475 = extract<39:32>(v3472)
  t476 = extract<31:24>(v3472)
  t477 = extract<23:16>(v3472)
  t478 = extract<15:8>(v3472)
  t479 = extract<63:56>(v3485)
  t480 = extract<55:48>(v3485)
  t481 = extract<47:40>(v3485)
  t482 = extract<39:32>(v3485)
  t483 = extract<31:24>(v3485)
  t484 = extract<23:16>(v3485)
  t485 = extract<15:8>(v3485)
  t486 = extract<63:56>(v3511)
  t487 = extract<55:48>(v3511)
  t488 = extract<47:40>(v3511)
  t489 = extract<39:32>(v3511)
  t490 = extract<31:24>(v3511)
  t491 = extract<23:16>(v3511)
  t492 = extract<15:8>(v3511)
  t493 = extract<63:56>(v3524)
  t494 = extract<55:48>(v3524)
  t495 = extract<47:40>(v3524)
  t496 = extract<39:32>(v3524)
  t497 = extract<31:24>(v3524)
  t498 = extract<23:16>(v3524)
  t499 = extract<15:8>(v3524)
  t500 = extract<63:56>(v3537)
  t501 = extract<55:48>(v3537)
  t502 = extract<47:40>(v3537)
  t503 = extract<39:32>(v3537)
  t504 = extract<31:24>(v3537)
  t505 = extract<23:16>(v3537)
  t506 = extract<15:8>(v3537)
  t507 = extract<63:56>(v3550)
  t508 = extract<55:48>(v3550)
  t509 = extract<47:40>(v3550)
  t510 = extract<39:32>(v3550)
  t511 = extract<31:24>(v3550)
  t512 = extract<23:16>(v3550)
  t513 = extract<15:8>(v3550)
  t514 = extract<63:56>(v3563)
  t515 = extract<55:48>(v3563)
  t516 = extract<47:40>(v3563)
  t517 = extract<39:32>(v3563)
  t518 = extract<31:24>(v3563)
  t519 = extract<23:16>(v3563)
  t520 = extract<15:8>(v3563)
  t521 = extract<63:56>(v3576)
  t522 = extract<55:48>(v3576)
  t523 = extract<47:40>(v3576)
  t524 = extract<39:32>(v3576)
  t525 = extract<31:24>(v3576)
  t526 = extract<23:16>(v3576)
  t527 = extract<15:8>(v3576)
  t528 = extract<31:0>(v4386)
  t529 = (v4388 & 0x1ffffff)
  t530 = (v4401 & 0x6ecbb4)
  t531 = extract<31:0>((v4405 * 0x2))
  t532 = (0x6ecbb4 + extract<31:0>(v4386))
  t533 = (v4433 & 0x1ffffff)
  t534 = -(v4430)
  t535 = (v4450 + extract<31:0>(v4386))
  t536 = (v4459 + 0x6ecbb4)
  t537 = (v4468 & 0x1ffffff)
  t538 = extract<31:0>(v4487)
  t539 = (v4494 & 0x1ffffff)
  t540 = (extract<31:0>(v4509) & 0x2b016a)
  t541 = (v4477 - v4442)
  t542 = (v4442 - v4391)
  t543 = ((extract<31:0>(v4487) + 0x11580b5) + zext<?>(v4543))
  t544 = (v4549 - v4516)
  t545 = (v4573 - extract<31:0>(v4539))
  t546 = (v4582 & 0x1ffffff)
  t547 = (v4549 & 0x1ffffff)
  t548 = (extract<31:0>(v4634) & 0x1a9f)
  t549 = (v4516 | extract<31:0>(v4539))
  t550 = (extract<31:0>(v4664) & extract<31:0>(v4539))
  t551 = (v4607 - v4615)
  t552 = (extract<31:0>(v4689) | v4666)
  t553 = (v4691 + v4641)
  t554 = (v4615 - v4497)
  t555 = (extract<31:0>(v4716) - v4699)
  t556 = (v4724 + 0x2d4f)
  t557 = extract<63:56>(v4758)
  t558 = extract<55:48>(v4758)
  t559 = extract<47:40>(v4758)
  t560 = extract<39:32>(v4758)
  t561 = extract<31:24>(v4758)
  t562 = extract<23:16>(v4758)
  t563 = extract<15:8>(v4758)
  t564 = extract<31:0>(v5495)
  t565 = extract<31:0>(v5567)
  t566 = ((v5662 == 0) ? 0x1 : 0x0)
  t567 = extract<31:0>(v5689)
  t568 = ((v5740 == 0) ? 0x1 : 0x0)
  t569 = extract<31:0>(v5774)
  t570 = (v5818 - v5825)
  t571 = ((v5840 == 0) ? 0x1 : 0x0)
  t572 = extract<31:0>(v5867)
  t573 = extract<63:56>(v5924)
  t574 = extract<55:48>(v5924)
  t575 = extract<47:40>(v5924)
  t576 = extract<39:32>(v5924)
  t577 = extract<31:24>(v5924)
  t578 = extract<23:16>(v5924)
  t579 = extract<15:8>(v5924)
  t580 = extract<31:0>(v6000)
  t581 = extract<31:0>(v6085)
  t582 = extract<31:0>(v6212)
  t583 = extract<31:0>(v6295)
  t584 = (v6354 - v6361)
  t585 = extract<31:0>(v6425)
  t586 = extract<63:56>(v6508)
  t587 = extract<55:48>(v6508)
  t588 = extract<47:40>(v6508)
  t589 = extract<39:32>(v6508)
  t590 = extract<31:24>(v6508)
  t591 = extract<23:16>(v6508)
  t592 = extract<15:8>(v6508)
  t593 = (0x81 & ((((v6376 == 0) ? 0x1 : 0x0) | ((v6263 == 0) ? 0x1 : 0x0)) | (((v6189 == 0) ? 0x1 : 0x0) | 0x1)))
  t594 = zext<?>(v6581)
  t595 = extract<63:56>(v6583)
  t596 = extract<55:48>(v6583)
  t597 = extract<47:40>(v6583)
  t598 = extract<39:32>(v6583)
  t599 = extract<31:24>(v6582)
  t600 = extract<23:16>(v6582)
  t601 = extract<15:8>(v6582)
  t602 = extract<63:56>(v6596)
  t603 = extract<55:48>(v6596)
  t604 = extract<47:40>(v6596)
  t605 = extract<39:32>(v6596)
  t606 = extract<63:56>(v6618)
  t607 = extract<55:48>(v6618)
  t608 = extract<47:40>(v6618)
  t609 = extract<39:32>(v6618)
  t610 = extract<31:24>(v6618)
  t611 = extract<23:16>(v6618)
  t612 = extract<15:8>(v6618)
  t613 = extract<31:0>(v6454)
  t614 = extract<63:56>(v6689)
  t615 = extract<55:48>(v6689)
  t616 = extract<47:40>(v6689)
  t617 = extract<39:32>(v6689)
  t618 = extract<31:24>(v6689)
  t619 = extract<23:16>(v6689)
  t620 = extract<15:8>(v6689)
  t621 = extract<31:0>(v6738)
  t622 = extract<63:56>(v6795)
  t623 = extract<55:48>(v6795)
  t624 = extract<47:40>(v6795)
  t625 = extract<39:32>(v6795)
  t626 = extract<31:24>(v6795)
  t627 = extract<23:16>(v6795)
  t628 = extract<15:8>(v6795)
  t629 = extract<63:56>(v6948)
  t630 = extract<55:48>(v6948)
  t631 = extract<47:40>(v6948)
  t632 = extract<39:32>(v6948)
  t633 = extract<31:24>(v6948)
  t634 = extract<23:16>(v6948)
  t635 = extract<15:8>(v6948)
  t636 = extract<63:56>(v7549)
  t637 = extract<55:48>(v7549)
  t638 = extract<47:40>(v7549)
  t639 = extract<39:32>(v7549)
  t640 = extract<31:24>(v7549)
  t641 = extract<23:16>(v7549)
  t642 = extract<15:8>(v7549)
  t643 = extract<63:56>(v7695)
  t644 = extract<55:48>(v7695)
  t645 = extract<47:40>(v7695)
  t646 = extract<39:32>(v7695)
  t647 = extract<31:24>(v7695)
  t648 = extract<23:16>(v7695)
  t649 = extract<15:8>(v7695)
  t650 = extract<63:56>(v7586)
  t651 = extract<55:48>(v7586)
  t652 = extract<47:40>(v7586)
  t653 = extract<39:32>(v7586)
  t654 = extract<31:24>(v7586)
  t655 = extract<23:16>(v7586)
  t656 = extract<15:8>(v7586)
  t657 = extract<63:56>(v7738)
  t658 = extract<55:48>(v7738)
  t659 = extract<47:40>(v7738)
  t660 = extract<39:32>(v7738)
  t661 = extract<31:24>(v7738)
  t662 = extract<23:16>(v7738)
  t663 = extract<15:8>(v7738)
  t664 = extract<63:56>(v7922)
  t665 = extract<55:48>(v7922)
  t666 = extract<47:40>(v7922)
  t667 = extract<39:32>(v7922)
  t668 = extract<31:24>(v7922)
  t669 = extract<23:16>(v7922)
  t670 = extract<15:8>(v7922)
  t671 = extract<63:56>(v8268)
  t672 = extract<55:48>(v8268)
  t673 = extract<47:40>(v8268)
  t674 = extract<39:32>(v8268)
  t675 = extract<31:24>(v8268)
  t676 = extract<23:16>(v8268)
  t677 = extract<15:8>(v8268)
  t678 = extract<63:56>(v8260)
  t679 = extract<55:48>(v8260)
  t680 = extract<47:40>(v8260)
  t681 = extract<39:32>(v8260)
  t682 = extract<31:24>(v8260)
  t683 = extract<23:16>(v8260)
  t684 = extract<15:8>(v8260)
  t685 = extract<31:0>(v8391)
  t686 = ((((v5840 == 0) ? 0x1 : 0x0) | ((v5662 == 0) ? 0x1 : 0x0)) | (0x1 | ((v5740 == 0) ? 0x1 : 0x0)))
  t687 = zext<?>(v8411)
  t688 = concat(v8277, v8278, v8279, v8280, v8281, v8282, v8283, v8284, v8288, v8289, v8290, v8291, v8292, v8293, v8294, v8295)
  t689 = extract<63:56>(v8881)
  t690 = extract<55:48>(v8881)
  t691 = extract<47:40>(v8881)
  t692 = extract<39:32>(v8881)
  t693 = extract<31:24>(v8881)
  t694 = extract<23:16>(v8881)
  t695 = extract<15:8>(v8881)
  t696 = extract<63:56>(v8885)
  t697 = extract<55:48>(v8885)
  t698 = extract<47:40>(v8885)
  t699 = extract<39:32>(v8885)
  t700 = extract<31:24>(v8885)
  t701 = extract<23:16>(v8885)
  t702 = extract<15:8>(v8885)
  t703 = extract<63:56>(v8859)
  t704 = extract<55:48>(v8859)
  t705 = extract<47:40>(v8859)
  t706 = extract<39:32>(v8859)
  t707 = extract<31:24>(v8859)
  t708 = extract<23:16>(v8859)
  t709 = extract<15:8>(v8859)
  t710 = extract<63:56>(v8893)
  t711 = extract<55:48>(v8893)
  t712 = extract<47:40>(v8893)
  t713 = extract<39:32>(v8893)
  t714 = extract<31:24>(v8893)
  t715 = extract<23:16>(v8893)
  t716 = extract<15:8>(v8893)
  t717 = extract<63:56>(v9238)
  t718 = extract<55:48>(v9238)
  t719 = extract<47:40>(v9238)
  t720 = extract<39:32>(v9238)
  t721 = extract<31:24>(v9238)
  t722 = extract<23:16>(v9238)
  t723 = extract<15:8>(v9238)
  t724 = extract<63:56>(v9235)
  t725 = extract<55:48>(v9235)
  t726 = extract<47:40>(v9235)
  t727 = extract<39:32>(v9235)
  t728 = extract<31:24>(v9235)
  t729 = extract<23:16>(v9235)
  t730 = extract<15:8>(v9235)
  t731 = extract<63:56>(v9180)
  t732 = extract<55:48>(v9180)
  t733 = extract<47:40>(v9180)
  t734 = extract<39:32>(v9180)
  t735 = extract<31:24>(v9180)
  t736 = extract<23:16>(v9180)
  t737 = extract<15:8>(v9180)
  t738 = extract<63:56>(v9250)
  t739 = extract<55:48>(v9250)
  t740 = extract<47:40>(v9250)
  t741 = extract<39:32>(v9250)
  t742 = extract<31:24>(v9250)
  t743 = extract<23:16>(v9250)
  t744 = extract<15:8>(v9250)
  t745 = extract<63:56>(v9247)
  t746 = extract<55:48>(v9247)
  t747 = extract<47:40>(v9247)
  t748 = extract<39:32>(v9247)
  t749 = extract<31:24>(v9247)
  t750 = extract<23:16>(v9247)
  t751 = extract<15:8>(v9247)
  t752 = extract<63:56>(v9442)
  t753 = extract<55:48>(v9442)
  t754 = extract<47:40>(v9442)
  t755 = extract<39:32>(v9442)
  t756 = extract<31:24>(v9442)
  t757 = extract<23:16>(v9442)
  t758 = extract<15:8>(v9442)
  t759 = extract<63:56>(v8905)
  t760 = extract<55:48>(v8905)
  t761 = extract<47:40>(v8905)
  t762 = extract<39:32>(v8905)
  t763 = extract<31:24>(v8905)
  t764 = extract<23:16>(v8905)
  t765 = extract<15:8>(v8905)
  t766 = extract<63:56>(v8915)
  t767 = extract<55:48>(v8915)
  t768 = extract<47:40>(v8915)
  t769 = extract<39:32>(v8915)
  t770 = extract<31:24>(v8915)
  t771 = extract<23:16>(v8915)
  t772 = extract<15:8>(v8915)
  t773 = extract<63:56>(v10772)
  t774 = extract<55:48>(v10772)
  t775 = extract<47:40>(v10772)
  t776 = extract<39:32>(v10772)
  t777 = extract<31:24>(v10772)
  t778 = extract<23:16>(v10772)
  t779 = extract<15:8>(v10772)
  t780 = extract<63:56>(v10811)
  t781 = extract<55:48>(v10811)
  t782 = extract<47:40>(v10811)
  t783 = extract<39:32>(v10811)
  t784 = extract<31:24>(v10811)
  t785 = extract<23:16>(v10811)
  t786 = extract<15:8>(v10811)
  t787 = extract<63:56>(v10863)
  t788 = extract<55:48>(v10863)
  t789 = extract<47:40>(v10863)
  t790 = extract<39:32>(v10863)
  t791 = extract<31:24>(v10863)
  t792 = extract<23:16>(v10863)
  t793 = extract<15:8>(v10863)
  t794 = extract<63:56>(v10876)
  t795 = extract<55:48>(v10876)
  t796 = extract<47:40>(v10876)
  t797 = extract<39:32>(v10876)
  t798 = extract<31:24>(v10876)
  t799 = extract<23:16>(v10876)
  t800 = extract<15:8>(v10876)
  t801 = zext<?>(v10782)
  t802 = extract<31:0>(v12098)
  t803 = extract<31:0>(v12194)
  t804 = extract<63:56>(v12062)
  t805 = extract<55:48>(v12062)
  t806 = extract<47:40>(v12062)
  t807 = extract<39:32>(v12062)
  t808 = extract<31:24>(v12055)
  t809 = extract<23:16>(v12055)
  t810 = extract<15:8>(v12055)
  t811 = extract<31:0>(v12284)
  t812 = extract<31:0>(v12464)
  t813 = (v12501 - v12508)
  t814 = extract<31:0>(v12859)
  t815 = extract<63:56>(v12896)
  t816 = extract<55:48>(v12896)
  t817 = extract<47:40>(v12896)
  t818 = extract<39:32>(v12896)
  t819 = extract<31:24>(v12896)
  t820 = extract<23:16>(v12896)
  t821 = extract<15:8>(v12896)
  t822 = (extract<31:0>(v13450) & 0x3fffff)
  t823 = extract<31:0>(v13633)
  t824 = (v13645 | 0xff)
  t825 = (0xff + extract<31:0>(v13633))
  t826 = (v13656 & 0x3fffff)
  t827 = -(v13648)
  t828 = extract<31:0>((v13633 + v13674))
  t829 = (v13682 + 0xff)
  t830 = (v13685 & 0x3fffff)
  t831 = (v13635 - v13665)
  t832 = (v13694 - v13665)
  t833 = extract<31:0>(v13717)
  t834 = (v13736 - extract<31:0>(v13734))
  t835 = (v13739 & 0x3fffff)
  t836 = extract<31:0>(v13772)
  t837 = (v13779 & 0x3fffff)
  t838 = (extract<31:0>(v13717) + extract<31:0>(v13772))
  t839 = (v13790 & 0x3fffff)
  t840 = (v13764 - v13799)
  t841 = (extract<31:0>(v13772) + extract<31:0>(v13734))
  t842 = -(v13824)
  t843 = (v13833 & 0x3fffff)
  t844 = (extract<31:0>(v13856) & extract<31:0>(v13734))
  t845 = (v13858 | extract<31:0>(v13822))
  t846 = (v13799 - v13782)
  t847 = (v13866 - zext<?>(v13876))
  t848 = -(v13882)
  t849 = extract<63:56>(v13442)
  t850 = extract<55:48>(v13442)
  t851 = extract<47:40>(v13442)
  t852 = extract<39:32>(v13442)
  t853 = extract<31:24>(v13442)
  t854 = extract<23:16>(v13442)
  t855 = extract<15:8>(v13442)
  t856 = extract<31:0>(v14816)
  t857 = extract<31:0>(v14865)
  t858 = extract<63:56>(v15143)
  t859 = extract<55:48>(v15143)
  t860 = extract<47:40>(v15143)
  t861 = extract<39:32>(v15143)
  t862 = extract<31:24>(v15143)
  t863 = extract<23:16>(v15143)
  t864 = extract<15:8>(v15143)
  t865 = extract<63:56>(v15156)
  t866 = extract<55:48>(v15156)
  t867 = extract<47:40>(v15156)
  t868 = extract<39:32>(v15156)
  t869 = extract<31:24>(v15156)
  t870 = extract<23:16>(v15156)
  t871 = extract<15:8>(v15156)
  t872 = concat(v15176, v15177, v15178, v15179, v15180, v15181, v15182, v15183, v15165, v15166, v15167, v15168, v15169, v15170, v15171, v15172)
  t873 = extract<63:56>(v15768)
  t874 = extract<55:48>(v15768)
  t875 = extract<47:40>(v15768)
  t876 = extract<39:32>(v15768)
  t877 = extract<31:24>(v15768)
  t878 = extract<23:16>(v15768)
  t879 = extract<15:8>(v15768)
  t880 = extract<63:56>(v15772)
  t881 = extract<55:48>(v15772)
  t882 = extract<47:40>(v15772)
  t883 = extract<39:32>(v15772)
  t884 = extract<31:24>(v15772)
  t885 = extract<23:16>(v15772)
  t886 = extract<15:8>(v15772)
  t887 = extract<63:56>(v15746)
  t888 = extract<55:48>(v15746)
  t889 = extract<47:40>(v15746)
  t890 = extract<39:32>(v15746)
  t891 = extract<31:24>(v15746)
  t892 = extract<23:16>(v15746)
  t893 = extract<15:8>(v15746)
  t894 = extract<63:56>(v15802)
  t895 = extract<55:48>(v15802)
  t896 = extract<47:40>(v15802)
  t897 = extract<39:32>(v15802)
  t898 = extract<31:24>(v15802)
  t899 = extract<23:16>(v15802)
  t900 = extract<15:8>(v15802)
  t901 = extract<63:56>(v15780)
  t902 = extract<55:48>(v15780)
  t903 = extract<47:40>(v15780)
  t904 = extract<39:32>(v15780)
  t905 = extract<31:24>(v15780)
  t906 = extract<23:16>(v15780)
  t907 = extract<15:8>(v15780)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18096ac4c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807c38a5: mov rbp, rsp
    rbp = v2770;

    // 0x1807c38af: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1807c38b7: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1807c3930: mov rbx, rax
    rbx = v2915;

    // 0x1807c3966: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1807c397f: imul rcx, rax
    rcx = t1;

    // 0x1807c398d: mov r11, rcx
    r11 = v3004;

    // 0x1807c3990: mov rax, rcx
    rax = v3004;

    // 0x1807c3993: xor r11, r10
    r11 = t2;

    // 0x1807c3996: imul r11, r10
    r11 = t3;

    // 0x1807c39a5: mov rdx, r11
    rdx = v3021;

    // 0x1807c39ab: shr rdx, cl
    rdx = v3042;

    // 0x1807c39b2: mov rbx, r11
    rbx = v3021;

    // 0x1807c39b5: shr rbx, 0x20
    rbx = t4;

    // 0x1807c39b9: mov ecx, edx
    rcx = t5;

    // 0x1807c39bb: shr rbx, cl
    rbx = t6;

    // 0x1807c39c8: mov r14, rax
    r14 = v3012;

    // 0x1807c39cb: xor r14, r15
    r14 = t7;

    // 0x1807c39ce: imul r14, r15
    r14 = t8;

    // 0x1807c39d2: mov rdx, r14
    rdx = v3087;

    // 0x1807c39d8: shr rdx, cl
    rdx = v3091;

    // 0x1807c39de: add rdi, r9
    rdi = v3102;

    // 0x1807c39e1: mov r9, r14
    r9 = v3087;

    // 0x1807c39e4: shr r9, 0x20
    r9 = t9;

    // 0x1807c39e8: mov ecx, edx
    rcx = t10;

    // 0x1807c39ea: shr r9, cl
    r9 = t11;

    // 0x1807c39ed: xor rbx, r11
    rbx = t12;

    // 0x1807c39f0: imul rbx, r10
    rbx = t13;

    // 0x1807c39f4: xor r9, r14
    r9 = t14;

    // 0x1807c3a08: mov r11, rax
    r11 = v3012;

    // 0x1807c3a0b: xor r11, r10
    r11 = t15;

    // 0x1807c3a0e: imul r11, r10
    r11 = t16;

    // 0x1807c3a12: mov rdx, r11
    rdx = v3177;

    // 0x1807c3a1c: shr rdx, cl
    rdx = v3181;

    // 0x1807c3a1f: imul r9, r15
    r9 = t17;

    // 0x1807c3a23: mov r14, rbx
    r14 = v3144;

    // 0x1807c3a26: xor r9, rbx
    r9 = t18;

    // 0x1807c3a29: mov rbx, r11
    rbx = v3177;

    // 0x1807c3a2c: shr rbx, 0x20
    rbx = t19;

    // 0x1807c3a30: mov ecx, edx
    rcx = t20;

    // 0x1807c3a32: shr rbx, cl
    rbx = t21;

    // 0x1807c3a3f: xor rcx, r9
    rcx = t22;

    // 0x1807c3a42: xor rbx, r11
    rbx = t23;

    // 0x1807c3a45: imul rbx, r10
    rbx = t24;

    // 0x1807c3a49: xor rbx, r14
    rbx = t25;

    // 0x1807c3a4c: mov r15, r14
    r15 = v3200;

    // 0x1807c3a5d: xor rdx, rbx
    rdx = t26;

    // 0x1807c3a66: or rdx, rcx
    rdx = t27;

    // 0x1807c3a69: sete r9b
    r9 = t28;

    // 0x1807c3a77: xor rax, r10
    rax = t29;

    // 0x1807c3a7a: imul rax, r10
    rax = t30;

    // 0x1807c3a7e: mov rdx, rax
    rdx = v3304;

    // 0x1807c3a84: shr rdx, cl
    rdx = v3308;

    // 0x1807c3a87: mov r14, rax
    r14 = v3304;

    // 0x1807c3a8a: shr r14, 0x20
    r14 = t31;

    // 0x1807c3a8e: mov ecx, edx
    rcx = t32;

    // 0x1807c3a90: shr r14, cl
    r14 = t33;

    // 0x1807c3a93: xor r14, rax
    r14 = t34;

    // 0x1807c3a96: imul r14, r10
    r14 = t35;

    // 0x1807c3a9a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2885;

    // 0x1807c3a9e: and r9b, sil
    r9 = t36;

    // 0x1807c3aa1: xor r14, r15
    r14 = t37;

    // 0x1807c3ab6: sete dl
    rdx = t38;

    // 0x1807c3ac3: mov al, byte ptr [rbp - 0x38]
    rax = t39;

    // 0x1807c3ac6: or al, bl
    rax = t40;

    // 0x1807c3ace: or rcx, rdx
    rcx = v3410;

    // 0x1807c3adb: imul rdx, rcx
    rdx = v3424;

    // 0x1807c3b0b: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1807c3b16: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1807c3b1f: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1807c3b2b: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x1807c3b37: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1807c3b43: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1807c3b4f: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1807c3b5e: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1807c3b6d: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1807c3b7c: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1807c3b8b: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1807c3bf0: mov r10, qword ptr [rbp - 0x40]
    r10 = v2792;

    // 0x1807c3bf4: mov rdx, r10
    rdx = v3667;

    // 0x1807c3c05: mov r8, rdx
    r8 = v3677;

    // 0x1807c3c35: imul r9, r8
    r9 = v3697;

    // 0x1807c3c5b: mov r9, rdx
    r9 = v3677;

    // 0x1807c3c6e: imul r10, r8
    r10 = v3786;

    // 0x1807c3c75: mov r14, rax
    r14 = v3709;

    // 0x1807c3c97: mov r9, rdx
    r9 = v3677;

    // 0x1807c3cd1: imul r10, r8
    r10 = v3858;

    // 0x1807c3d03: imul r10, r8
    r10 = v3956;

    // 0x1807c3d25: mov r9, rdx
    r9 = v3677;

    // 0x1807c3d38: imul r10, r8
    r10 = v4010;

    // 0x1807c3db9: imul r9, r8
    r9 = v4162;

    // 0x1807c3dee: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2941;

    // 0x1807c3e02: mov rsi, r9
    rsi = v4241;

    // 0x1807c3e17: mov r13, qword ptr [rbp - 0x40]
    r13 = v2792;

    // 0x1807c3e2c: sub r10, rsi
    r10 = v4289;

    // 0x1807c3e3c: sub r9, rsi
    r9 = v4241;

    // 0x1807c3e42: add rdx, rsi
    rdx = v4323;

    // 0x1807c3e45: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2827;

    // 0x1807c3e4d: sub r9, r11
    r9 = v4315;

    // 0x1807c3e50: add rdx, r11
    rdx = v4331;

    // 0x1807c3e58: add rdx, r9
    rdx = v4353;

    // 0x1807c3e68: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2989;

    // 0x1807c3e6f: mov r12d, r15d
    r12 = t41;

    // 0x1807c3e72: and r12d, r10d
    r12 = t42;

    // 0x1807c3e7b: mov r9d, r15d
    r9 = t43;

    // 0x1807c3e7e: and r9d, r13d
    r9 = t44;

    // 0x1807c3e8c: lea r9d, [rsi + r9*2]
    r9 = t45;

    // 0x1807c3e90: add r13d, r15d
    r13 = t46;

    // 0x1807c3e93: and r13d, r10d
    r13 = t47;

    // 0x1807c3e96: neg r9d
    r9 = t48;

    // 0x1807c3e99: add r9d, r15d
    r9 = t49;

    // 0x1807c3e9c: add r9d, 0x6ecbb4
    r9 = t50;

    // 0x1807c3ea3: and r9d, r10d
    r9 = t51;

    // 0x1807c3ea6: mov r11, r15
    r11 = v4386;

    // 0x1807c3ea9: shr r11, 0x19
    r11 = t52;

    // 0x1807c3ead: mov ebx, r11d
    rbx = t53;

    // 0x1807c3eb0: and ebx, r10d
    rbx = t54;

    // 0x1807c3eb3: mov r14, r15
    r14 = v4386;

    // 0x1807c3eb6: mov rax, r15
    rax = v4386;

    // 0x1807c3eb9: shr r14, 0x18
    r14 = t55;

    // 0x1807c3ebd: and r14d, 0x2b016a
    r14 = t56;

    // 0x1807c3eca: seta r15b
    r15 = t57;

    // 0x1807c3ed1: adc r11d, 0x11580b5
    r11 = t58;

    // 0x1807c3ee6: mov edi, r11d
    rdi = t58;

    // 0x1807c3ee9: sub edi, r14d
    rdi = t59;

    // 0x1807c3eec: sub edi, r15d
    rdi = t60;

    // 0x1807c3eef: mov r8d, edi
    r8 = t60;

    // 0x1807c3ef2: shl rdi, 0x19
    rdi = t61;

    // 0x1807c3ef6: or r9, rdi
    r9 = t62;

    // 0x1807c3ef9: and r8d, r10d
    r8 = t63;

    // 0x1807c3efc: and r11d, r10d
    r11 = t64;

    // 0x1807c3eff: mov r10, rax
    r10 = v4507;

    // 0x1807c3f02: mov rdi, rax
    rdi = v4507;

    // 0x1807c3f05: shr rdi, 0x32
    rdi = t65;

    // 0x1807c3f09: shr r10, 0x31
    r10 = t66;

    // 0x1807c3f0d: and r10d, 0x1a9f
    r10 = t67;

    // 0x1807c3f17: or r14d, r15d
    r14 = t68;

    // 0x1807c3f1a: sete r12b
    r12 = t69;

    // 0x1807c3f1e: and r12d, r15d
    r12 = t70;

    // 0x1807c3f27: seta r14b
    r14 = t71;

    // 0x1807c3f2b: or r14d, r12d
    r14 = t72;

    // 0x1807c3f2e: add r14d, r10d
    r14 = t73;

    // 0x1807c3f34: adc di, 0
    rdi = t74;

    // 0x1807c3f38: sub edi, r14d
    rdi = t75;

    // 0x1807c3f45: and rax, r9
    rax = t76;

    // 0x1807c3f48: add edi, 0x2d4f
    rdi = t77;

    // 0x1807c3f4e: shl rdi, 0x32
    rdi = t78;

    // 0x1807c3f52: or rax, rdi
    rax = t79;

    // 0x1807c3f5c: mov rdi, rax
    rdi = v4758;

    // 0x1807c3f5f: mov rax, qword ptr [rbp - 0x50]
    rax = v3643;

    // 0x1807c3f63: sub rdi, rax
    rdi = v4776;

    // 0x1807c3f6a: add rdi, rax
    rdi = v4778;

    // 0x1807c3f77: mov r12, qword ptr [rbp - 0x30]
    r12 = v2794;

    // 0x1807c3f7e: mov r8, qword ptr [rbp - 0x40]
    r8 = v2792;

    // 0x1807c3fa6: mov rax, qword ptr [rbp - 0x98]
    rax = v3589;

    // 0x1807c3fad: mov r9, rax
    r9 = v4843;

    // 0x1807c3fba: mov r10, qword ptr [rbp - 0x10]
    r10 = v2885;

    // 0x1807c3fc2: mov r8, rax
    r8 = v4843;

    // 0x1807c3fe5: add rbx, r8
    rbx = v4914;

    // 0x1807c403a: mov rbx, rax
    rbx = v4843;

    // 0x1807c403d: xor rbx, r10
    rbx = v5050;

    // 0x1807c404d: mov rsi, rbx
    rsi = v5061;

    // 0x1807c4058: mov r9, rbx
    r9 = v5061;

    // 0x1807c4078: mov rbx, rax
    rbx = v4843;

    // 0x1807c407b: xor rbx, rdi
    rbx = v5140;

    // 0x1807c4082: mov rsi, rbx
    rsi = v5151;

    // 0x1807c408e: mov r8, rbx
    r8 = v5151;

    // 0x1807c4097: shr r8, cl
    r8 = v5172;

    // 0x1807c40ae: mov rbx, rax
    rbx = v4843;

    // 0x1807c40b1: xor rbx, r10
    rbx = v5206;

    // 0x1807c40b8: mov rsi, rbx
    rsi = v5217;

    // 0x1807c40cd: mov r9, rbx
    r9 = v5217;

    // 0x1807c40ed: mov rbx, rax
    rbx = v4843;

    // 0x1807c40f0: xor rbx, r10
    rbx = v5278;

    // 0x1807c40f7: mov rsi, rbx
    rsi = v5289;

    // 0x1807c410c: mov r9, rbx
    r9 = v5289;

    // 0x1807c4141: mov r10, rax
    r10 = v4843;

    // 0x1807c4144: xor r10, r9
    r10 = v5374;

    // 0x1807c414b: mov rsi, r10
    rsi = v5385;

    // 0x1807c4153: mov rdx, r10
    rdx = v5385;

    // 0x1807c4185: mov r13, qword ptr [rbp - 0x48]
    r13 = v3472;

    // 0x1807c4189: mov r9, r13
    r9 = v5457;

    // 0x1807c418c: xor r9, r8
    r9 = t80;

    // 0x1807c418f: imul r9, r8
    r9 = t81;

    // 0x1807c4193: mov rdi, r12
    rdi = v4802;

    // 0x1807c419e: mov rsi, r9
    rsi = v5468;

    // 0x1807c41a3: shr rsi, cl
    rsi = t82;

    // 0x1807c41a6: mov r10, r9
    r10 = v5468;

    // 0x1807c41a9: shr r10, 0x20
    r10 = t83;

    // 0x1807c41ad: mov ecx, esi
    rcx = t84;

    // 0x1807c41af: shr r10, cl
    r10 = t85;

    // 0x1807c41b8: xor r10, r9
    r10 = t86;

    // 0x1807c41c5: mov rbx, r13
    rbx = v5457;

    // 0x1807c41c8: mov r12, r13
    r12 = v5457;

    // 0x1807c41cb: xor rbx, r9
    rbx = t87;

    // 0x1807c41ce: imul rbx, r9
    rbx = t88;

    // 0x1807c41d2: mov rsi, rbx
    rsi = v5559;

    // 0x1807c41d7: shr rsi, cl
    rsi = t89;

    // 0x1807c41da: imul r10, r8
    r10 = t90;

    // 0x1807c41de: mov r8, rbx
    r8 = v5559;

    // 0x1807c41e1: shr r8, 0x20
    r8 = t91;

    // 0x1807c41e5: mov ecx, esi
    rcx = t92;

    // 0x1807c41e7: shr r8, cl
    r8 = t93;

    // 0x1807c41ea: xor r8, rbx
    r8 = t94;

    // 0x1807c41ed: imul r8, r9
    r8 = t95;

    // 0x1807c41f7: mov r13, qword ptr [rbp - 0x28]
    r13 = v2915;

    // 0x1807c420c: sub r9, r11
    r9 = v5634;

    // 0x1807c4213: xor r10, r8
    r10 = t96;

    // 0x1807c4220: xor rbx, r10
    rbx = t97;

    // 0x1807c4231: mov rdi, r12
    rdi = v5550;

    // 0x1807c4234: mov r14, r12
    r14 = v5550;

    // 0x1807c4237: xor r14, r10
    r14 = t98;

    // 0x1807c423a: imul r14, r10
    r14 = t99;

    // 0x1807c423e: mov rsi, r14
    rsi = v5681;

    // 0x1807c4243: shr rsi, cl
    rsi = t100;

    // 0x1807c4246: mov r12, r14
    r12 = v5681;

    // 0x1807c4249: shr r12, 0x20
    r12 = t101;

    // 0x1807c424d: mov ecx, esi
    rcx = t102;

    // 0x1807c424f: shr r12, cl
    r12 = t103;

    // 0x1807c4252: xor r12, r14
    r12 = t104;

    // 0x1807c4255: imul r12, r10
    r12 = t105;

    // 0x1807c4259: xor r12, r8
    r12 = t106;

    // 0x1807c4266: xor rcx, r12
    rcx = t107;

    // 0x1807c426d: or rcx, rbx
    rcx = t108;

    // 0x1807c4270: sete bl
    rbx = t109;

    // 0x1807c427d: mov r14, rdi
    r14 = v5670;

    // 0x1807c4280: xor r14, r10
    r14 = t110;

    // 0x1807c4283: imul r14, r10
    r14 = t111;

    // 0x1807c4287: mov rsi, r14
    rsi = v5766;

    // 0x1807c428c: shr rsi, cl
    rsi = t112;

    // 0x1807c428f: mov r12, r14
    r12 = v5766;

    // 0x1807c4292: shr r12, 0x20
    r12 = t113;

    // 0x1807c4296: mov ecx, esi
    rcx = t114;

    // 0x1807c4298: shr r12, cl
    r12 = t115;

    // 0x1807c429b: xor r12, r14
    r12 = t116;

    // 0x1807c429e: imul r12, r10
    r12 = t117;

    // 0x1807c42a5: xor r12, r8
    r12 = t118;

    // 0x1807c42b7: sete al
    rax = t119;

    // 0x1807c42ba: mov r14, rax
    r14 = v5842;

    // 0x1807c42cb: xor rdi, r10
    rdi = t120;

    // 0x1807c42ce: imul rdi, r10
    rdi = t121;

    // 0x1807c42d2: mov rsi, rdi
    rsi = v5859;

    // 0x1807c42d7: shr rsi, cl
    rsi = t122;

    // 0x1807c42da: mov rdx, rdi
    rdx = v5859;

    // 0x1807c42dd: shr rdx, 0x20
    rdx = t123;

    // 0x1807c42e1: mov ecx, esi
    rcx = t124;

    // 0x1807c42e3: shr rdx, cl
    rdx = t125;

    // 0x1807c42f1: xor rdx, rdi
    rdx = t126;

    // 0x1807c42f4: imul rdx, r10
    rdx = t127;

    // 0x1807c42f8: xor rdx, r8
    rdx = t128;

    // 0x1807c4302: add r9, r11
    r9 = v5608;

    // 0x1807c4305: mov rdi, rdx
    rdi = v5924;

    // 0x1807c4308: sub rdi, r9
    rdi = v5950;

    // 0x1807c4315: mov r13, qword ptr [rbp - 0x100]
    r13 = v3511;

    // 0x1807c431c: mov r10, r13
    r10 = v5962;

    // 0x1807c431f: xor r10, rax
    r10 = t129;

    // 0x1807c4322: imul r10, rax
    r10 = t130;

    // 0x1807c4326: mov r11, qword ptr [rbp - 0x30]
    r11 = v2794;

    // 0x1807c4333: mov rsi, r10
    rsi = v5973;

    // 0x1807c4338: shr rsi, cl
    rsi = t131;

    // 0x1807c4345: add r8, rdi
    r8 = t132;

    // 0x1807c4348: mov r12, r10
    r12 = v5973;

    // 0x1807c434b: shr r12, 0x20
    r12 = t133;

    // 0x1807c434f: mov ecx, esi
    rcx = t134;

    // 0x1807c4351: shr r12, cl
    r12 = t135;

    // 0x1807c4358: add r8, r9
    r8 = v5942;

    // 0x1807c4362: xor r12, r10
    r12 = t136;

    // 0x1807c436f: mov r9, r13
    r9 = v5962;

    // 0x1807c4372: xor r9, rdi
    r9 = t137;

    // 0x1807c4375: imul r9, rdi
    r9 = t138;

    // 0x1807c4379: mov rsi, r9
    rsi = v6077;

    // 0x1807c437e: shr rsi, cl
    rsi = t139;

    // 0x1807c4381: imul r12, rax
    r12 = t140;

    // 0x1807c4385: mov rax, r9
    rax = v6077;

    // 0x1807c4388: shr rax, 0x20
    rax = t141;

    // 0x1807c438c: mov ecx, esi
    rcx = t142;

    // 0x1807c438e: shr rax, cl
    rax = t143;

    // 0x1807c4391: xor rax, r9
    rax = t144;

    // 0x1807c4394: imul rax, rdi
    rax = t145;

    // 0x1807c439b: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2827;

    // 0x1807c43ab: sub rsi, r8
    rsi = v6137;

    // 0x1807c43c3: xor rax, r12
    rax = t146;

    // 0x1807c43d0: xor r9, rax
    r9 = t147;

    // 0x1807c43d3: setne al
    rax = t148;

    // 0x1807c43e0: mov r10, r13
    r10 = v5962;

    // 0x1807c43e3: xor r10, rdi
    r10 = t149;

    // 0x1807c43e6: imul r10, rdi
    r10 = t150;

    // 0x1807c43ea: mov rsi, r10
    rsi = v6204;

    // 0x1807c43ef: shr rsi, cl
    rsi = t151;

    // 0x1807c43f2: mov r14, r10
    r14 = v6204;

    // 0x1807c43f5: shr r14, 0x20
    r14 = t152;

    // 0x1807c43f9: mov ecx, esi
    rcx = t153;

    // 0x1807c43fb: shr r14, cl
    r14 = t154;

    // 0x1807c43fe: xor r14, r10
    r14 = t155;

    // 0x1807c4401: imul r14, rdi
    r14 = t156;

    // 0x1807c4405: xor r14, r12
    r14 = t157;

    // 0x1807c4412: xor rcx, r14
    rcx = t158;

    // 0x1807c4415: setne dil
    rdi = t159;

    // 0x1807c4419: or rcx, r9
    rcx = t160;

    // 0x1807c441c: sete r8b
    r8 = t161;

    // 0x1807c442a: mov r10, r13
    r10 = v5962;

    // 0x1807c442d: xor r10, r9
    r10 = t162;

    // 0x1807c4430: imul r10, r9
    r10 = t163;

    // 0x1807c4434: mov rsi, r10
    rsi = v6287;

    // 0x1807c4439: shr rsi, cl
    rsi = t164;

    // 0x1807c443c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4932;

    // 0x1807c444b: mov r11, r10
    r11 = v6287;

    // 0x1807c444e: shr r11, 0x20
    r11 = t165;

    // 0x1807c4452: mov ecx, esi
    rcx = t166;

    // 0x1807c4454: shr r11, cl
    r11 = t167;

    // 0x1807c445e: xor r11, r10
    r11 = t168;

    // 0x1807c4461: imul r11, r9
    r11 = t169;

    // 0x1807c4465: xor r11, r12
    r11 = t170;

    // 0x1807c4477: sete sil
    rsi = t171;

    // 0x1807c447f: setne cl
    rcx = t172;

    // 0x1807c4482: or cl, dil
    rcx = t173;

    // 0x1807c4488: or al, bl
    rax = t174;

    // 0x1807c448a: or cl, al
    rcx = t175;

    // 0x1807c4491: and al, cl
    rax = t176;

    // 0x1807c4493: mov r14d, eax
    r14 = t177;

    // 0x1807c44a0: mov r9, r13
    r9 = v5962;

    // 0x1807c44a3: xor r9, rax
    r9 = t178;

    // 0x1807c44a6: imul r9, rax
    r9 = t179;

    // 0x1807c44aa: mov rsi, r9
    rsi = v6446;

    // 0x1807c44af: shr rsi, cl
    rsi = t180;

    // 0x1807c44b2: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5521;

    // 0x1807c44b6: or rbx, qword ptr [rbp - 0x58]
    rbx = v5616;

    // 0x1807c44ba: mov r11, r13
    r11 = v5962;

    // 0x1807c44bd: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3524;

    // 0x1807c44c1: sub r11, rcx
    r11 = t181;

    // 0x1807c44c4: mov r15, qword ptr [rbp - 0x28]
    r15 = v5895;

    // 0x1807c44c8: or r15, rbx
    r15 = v6463;

    // 0x1807c44cb: mov rdx, r15
    rdx = v6484;

    // 0x1807c44d9: add rdx, rcx
    rdx = v6472;

    // 0x1807c44e3: sub rcx, r13
    rcx = t182;

    // 0x1807c44e6: mov r10, r13
    r10 = v5962;

    // 0x1807c44e9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2885;

    // 0x1807c44f4: mov r8, qword ptr [rbp - 0x60]
    r8 = v3381;

    // 0x1807c44f8: mov rdi, r8
    rdi = v6548;

    // 0x1807c44fb: or rdi, r13
    rdi = v6546;

    // 0x1807c4506: movzx edx, r14b
    rdx = t183;

    // 0x1807c450e: or rdx, rdi
    rdx = v6583;

    // 0x1807c4518: imul rcx, rdx
    rcx = t184;

    // 0x1807c451c: add rcx, r10
    rcx = t185;

    // 0x1807c4523: mov rdx, r9
    rdx = v6446;

    // 0x1807c4526: shr rdx, 0x20
    rdx = t186;

    // 0x1807c452a: mov ecx, esi
    rcx = t187;

    // 0x1807c452c: shr rdx, cl
    rdx = t188;

    // 0x1807c4533: mov r14, qword ptr [rbp - 0x20]
    r14 = v6378;

    // 0x1807c453e: xor rdx, r9
    rdx = t189;

    // 0x1807c4541: imul rdx, rax
    rdx = t190;

    // 0x1807c4545: xor rdx, r12
    rdx = t191;

    // 0x1807c454c: mov rax, rdx
    rax = v6689;

    // 0x1807c454f: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v6040;

    // 0x1807c4556: sub rax, rdi
    rax = v6707;

    // 0x1807c4563: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3012;

    // 0x1807c456a: xor r9, rsi
    r9 = t192;

    // 0x1807c456d: imul r9, rsi
    r9 = t193;

    // 0x1807c4571: mov rdx, r9
    rdx = v6730;

    // 0x1807c4577: shr rdx, cl
    rdx = v6734;

    // 0x1807c457a: mov r12, qword ptr [rbp - 0xf8]
    r12 = v6160;

    // 0x1807c4581: sub rax, r12
    rax = v6711;

    // 0x1807c4584: mov r10, r9
    r10 = v6730;

    // 0x1807c4587: shr r10, 0x20
    r10 = t194;

    // 0x1807c458b: mov ecx, edx
    rcx = t195;

    // 0x1807c458d: shr r10, cl
    r10 = t196;

    // 0x1807c459a: add rcx, rax
    rcx = t197;

    // 0x1807c459d: xor r10, r9
    r10 = t198;

    // 0x1807c45a0: imul r10, rsi
    r10 = t199;

    // 0x1807c45a4: xor r10, qword ptr [rbp - 0x78]
    r10 = t200;

    // 0x1807c45b4: add rax, rdi
    rax = v6709;

    // 0x1807c45b7: mov rdx, r10
    rdx = v6795;

    // 0x1807c45ba: sub rdx, rdi
    rdx = v6827;

    // 0x1807c45bd: sub rdx, r12
    rdx = v6829;

    // 0x1807c45c0: sub rdx, rcx
    rdx = v6837;

    // 0x1807c45cd: sub rcx, rax
    rcx = v6853;

    // 0x1807c45d4: sub rdx, rcx
    rdx = v6845;

    // 0x1807c45e1: add rsi, rdx
    rsi = t201;

    // 0x1807c45e4: add rax, qword ptr [rbp - 0xb8]
    rax = v3459;

    // 0x1807c45eb: add rax, rcx
    rax = v6885;

    // 0x1807c45ff: add rcx, rsi
    rcx = v6903;

    // 0x1807c4602: mov rsi, rcx
    rsi = v6915;

    // 0x1807c4613: mov rax, qword ptr [rbp - 0x48]
    rax = v3472;

    // 0x1807c4617: imul r8, rax
    r8 = t202;

    // 0x1807c4620: add r8, rax
    r8 = v6938;

    // 0x1807c462d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2794;

    // 0x1807c4641: mov r14, rdx
    r14 = v6969;

    // 0x1807c4651: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2792;

    // 0x1807c4655: mov rax, qword ptr [rbp - 0x88]
    rax = v3576;

    // 0x1807c465c: sub rax, rdx
    rax = t203;

    // 0x1807c465f: sub rax, rdi
    rax = t204;

    // 0x1807c466c: add r9, rax
    r9 = t205;

    // 0x1807c469d: add rdi, r15
    rdi = v6981;

    // 0x1807c46a4: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4266;

    // 0x1807c46c5: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2673;

    // 0x1807c46dc: mov r13, qword ptr [rbp - 0x90]
    r13 = v6147;

    // 0x1807c46e7: sub r9, r10
    r9 = v7010;

    // 0x1807c46ea: sub r9, r15
    r9 = v7168;

    // 0x1807c46ed: add r15, rax
    r15 = v7047;

    // 0x1807c46f0: mov rdi, rax
    rdi = v7047;

    // 0x1807c4704: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3485;

    // 0x1807c470b: imul rsi, rcx
    rsi = t206;

    // 0x1807c4719: imul r8, rcx
    r8 = t207;

    // 0x1807c4727: imul rdx, rcx
    rdx = t208;

    // 0x1807c4735: imul rax, rcx
    rax = t209;

    // 0x1807c4739: sub rcx, rdi
    rcx = v7214;

    // 0x1807c473c: mov r14, rbx
    r14 = v6463;

    // 0x1807c4743: add rdi, r14
    rdi = v7248;

    // 0x1807c4746: sub rsi, rdi
    rsi = v7216;

    // 0x1807c4749: mov r12, qword ptr [rbp - 0x28]
    r12 = v5895;

    // 0x1807c4751: add r14, rsi
    r14 = v7270;

    // 0x1807c4754: sub rcx, r14
    rcx = v7238;

    // 0x1807c4757: sub r8, rdi
    r8 = v7222;

    // 0x1807c475a: sub rdx, rdi
    rdx = v7228;

    // 0x1807c475d: sub rax, rdi
    rax = v7234;

    // 0x1807c4760: add rdi, rsi
    rdi = v7270;

    // 0x1807c4763: sub r8, rsi
    r8 = v7290;

    // 0x1807c4766: sub rdx, rsi
    rdx = v7298;

    // 0x1807c4769: sub rax, rsi
    rax = v7306;

    // 0x1807c4770: add rdi, rcx
    rdi = v7346;

    // 0x1807c4773: sub r8, rcx
    r8 = v7322;

    // 0x1807c4776: sub rdx, rcx
    rdx = v7330;

    // 0x1807c4779: sub rax, rcx
    rax = v7338;

    // 0x1807c477c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6660;

    // 0x1807c4784: add rdi, r8
    rdi = v7384;

    // 0x1807c4787: sub rdx, r8
    rdx = v7366;

    // 0x1807c478a: sub rax, r8
    rax = v7374;

    // 0x1807c4792: add rdi, rdx
    rdi = v7412;

    // 0x1807c4795: sub rax, rdx
    rax = v7404;

    // 0x1807c479d: add rax, rdi
    rax = v7416;

    // 0x1807c47a0: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2673;

    // 0x1807c47ab: sub r11, qword ptr [rbp - 0xd8]
    r11 = v6474;

    // 0x1807c47bc: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4758;

    // 0x1807c47c3: imul rax, rcx
    rax = t210;

    // 0x1807c47c7: mov r8, qword ptr [rbp - 0xe0]
    r8 = v6508;

    // 0x1807c47ce: sub rcx, r8
    rcx = t211;

    // 0x1807c47d1: mov rdx, r13
    rdx = v7162;

    // 0x1807c47d8: sub rax, r8
    rax = t212;

    // 0x1807c47db: add r8, rcx
    r8 = v7473;

    // 0x1807c47de: sub rax, rcx
    rax = v7489;

    // 0x1807c47e1: sub r11, rcx
    r11 = v7457;

    // 0x1807c47e8: mov r13, rsi
    r13 = v7382;

    // 0x1807c47eb: add r8, rax
    r8 = v7497;

    // 0x1807c47ee: sub r11, rax
    r11 = v7513;

    // 0x1807c47f1: mov r14, qword ptr [rbp - 0x10]
    r14 = v6552;

    // 0x1807c47f9: add r11, r8
    r11 = v7527;

    // 0x1807c4800: mov r11, qword ptr [rbp - 0x138]
    r11 = v3537;

    // 0x1807c4807: mov rax, qword ptr [rbp - 0xa8]
    rax = v2989;

    // 0x1807c480e: sub r11, rax
    r11 = t213;

    // 0x1807c4811: mov r8, qword ptr [rbp - 0xe8]
    r8 = v6596;

    // 0x1807c4818: imul r11, r8
    r11 = t214;

    // 0x1807c481c: add r11, rax
    r11 = t215;

    // 0x1807c481f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7144;

    // 0x1807c4823: sub rax, rsi
    rax = t216;

    // 0x1807c4826: or rbx, rdx
    rbx = v7483;

    // 0x1807c4829: or rbx, r12
    rbx = v7268;

    // 0x1807c482c: mov rcx, rbx
    rcx = v7611;

    // 0x1807c482f: or rcx, r13
    rcx = v7525;

    // 0x1807c4836: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3012;

    // 0x1807c483d: sub rdx, rsi
    rdx = t217;

    // 0x1807c4840: sub rdx, rcx
    rdx = v7633;

    // 0x1807c4847: add rdx, rcx
    rdx = v7627;

    // 0x1807c484a: add rdx, rsi
    rdx = v7594;

    // 0x1807c484d: mov r12, rdi
    r12 = v7444;

    // 0x1807c4857: mov rax, qword ptr [rbp - 0x158]
    rax = v3444;

    // 0x1807c4865: mov rax, qword ptr [rbp - 0x38]
    rax = v6618;

    // 0x1807c4884: mov r11, qword ptr [rbp - 0x40]
    r11 = v2792;

    // 0x1807c488c: imul rax, r8
    rax = t218;

    // 0x1807c4890: add rax, qword ptr [rbp - 0x120]
    rax = t219;

    // 0x1807c48a8: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3550;

    // 0x1807c48af: imul rax, rdx
    rax = t220;

    // 0x1807c48bd: imul rcx, rdx
    rcx = t221;

    // 0x1807c48c1: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3589;

    // 0x1807c48c8: sub rdx, rdi
    rdx = v7759;

    // 0x1807c48d3: sub rax, rsi
    rax = v7761;

    // 0x1807c48da: add rbx, rax
    rbx = v7795;

    // 0x1807c48dd: sub rdx, rbx
    rdx = v7773;

    // 0x1807c48e0: sub rcx, rsi
    rcx = v7767;

    // 0x1807c48e3: sub rcx, rax
    rcx = v7815;

    // 0x1807c48e6: add rax, rsi
    rax = v7785;

    // 0x1807c48e9: mov r14, qword ptr [rbp - 0x18]
    r14 = v6546;

    // 0x1807c48f1: sub rdx, rcx
    rdx = v7807;

    // 0x1807c48f4: add rax, rcx
    rax = v7841;

    // 0x1807c48f7: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3381;

    // 0x1807c48ff: add rax, rdx
    rax = v7863;

    // 0x1807c490a: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3563;

    // 0x1807c4911: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7098;

    // 0x1807c4918: sub rcx, rdx
    rcx = t222;

    // 0x1807c4925: add rax, rcx
    rax = t223;

    // 0x1807c4928: imul rax, r8
    rax = t224;

    // 0x1807c4939: add rcx, rax
    rcx = t225;

    // 0x1807c4956: sub rax, r10
    rax = v7947;

    // 0x1807c4966: add r15, r10
    r15 = v7184;

    // 0x1807c496d: sub r9, rcx
    r9 = v7176;

    // 0x1807c4970: add r15, rcx
    r15 = v7973;

    // 0x1807c4973: mov r10, qword ptr [rbp - 0x10]
    r10 = v6552;

    // 0x1807c497b: add r15, r9
    r15 = v7993;

    // 0x1807c4986: mov r15, qword ptr [rbp - 0x28]
    r15 = v5895;

    // 0x1807c498a: mov rdx, r15
    rdx = v8026;

    // 0x1807c49bb: add rax, rdi
    rax = v7771;

    // 0x1807c49be: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3899;

    // 0x1807c49c5: sub rsi, rdi
    rsi = v8060;

    // 0x1807c49c8: add rsi, rcx
    rsi = v8062;

    // 0x1807c49cb: mov r8, qword ptr [rbp - 0x90]
    r8 = v6147;

    // 0x1807c49d6: add rax, rsi
    rax = v8080;

    // 0x1807c49d9: sub rcx, rsi
    rcx = v8042;

    // 0x1807c49dc: add rdx, rcx
    rdx = v8048;

    // 0x1807c49df: sub rdx, rdi
    rdx = v8100;

    // 0x1807c4a01: add rax, rsi
    rax = v8132;

    // 0x1807c4a04: sub rcx, rsi
    rcx = v8092;

    // 0x1807c4a07: add rdx, rcx
    rdx = v8144;

    // 0x1807c4a0e: add rax, rdx
    rax = v8160;

    // 0x1807c4a11: sub rcx, rdx
    rcx = v8144;

    // 0x1807c4a18: add rcx, rax
    rcx = v8164;

    // 0x1807c4a23: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3615;

    // 0x1807c4a3b: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3602;

    // 0x1807c4a55: mov rax, qword ptr [rbp - 0x68]
    rax = v6583;

    // 0x1807c4a59: or rax, r10
    rax = v8243;

    // 0x1807c4a60: imul rax, rcx
    rax = t226;

    // 0x1807c4a64: add rax, qword ptr [rbp - 0x148]
    rax = t227;

    // 0x1807c4a6b: adc rdx, qword ptr [rbp - 0x150]
    rdx = t228;

    // 0x1807c4a8c: mov r14, qword ptr [rbp - 0x50]
    r14 = v5521;

    // 0x1807c4a9e: add rax, rcx
    rax = v8306;

    // 0x1807c4aa6: sub rcx, rax
    rcx = v8302;

    // 0x1807c4ab3: add rdx, rcx
    rdx = v8328;

    // 0x1807c4aba: sub rcx, rdx
    rcx = v8320;

    // 0x1807c4ac7: add rsi, rcx
    rsi = v8350;

    // 0x1807c4aca: mov rdi, r8
    rdi = v8078;

    // 0x1807c4ad6: or bl, byte ptr [rbp - 3]
    rbx = t229;

    // 0x1807c4ad9: mov dil, byte ptr [rbp - 2]
    rdi = t230;

    // 0x1807c4add: or dil, byte ptr [rbp - 4]
    rdi = t231;

    // 0x1807c4ae1: or dil, bl
    rdi = t232;

    // 0x1807c4ae4: mov ebx, edi
    rbx = t233;

    // 0x1807c4af4: mov r11, qword ptr [rbp - 0x188]
    r11 = v3628;

    // 0x1807c4aff: movzx r9d, bl
    r9 = t234;

    // 0x1807c4b15: add r10, r8
    r10 = v8407;

    // 0x1807c4b2a: add rdi, r9
    rdi = v8433;

    // 0x1807c4b31: add r10, rdi
    r10 = v8451;

    // 0x1807c4b34: sub r9, rdi
    r9 = v8433;

    // 0x1807c4b53: add rdi, r9
    rdi = v8463;

    // 0x1807c4b56: add r8, r9
    r8 = v8463;

    // 0x1807c4b59: mov r9, qword ptr [rbp - 0x18]
    r9 = v6546;

    // 0x1807c4b61: add r10, rdi
    r10 = v8501;

    // 0x1807c4b64: sub r8, rdi
    r8 = v8491;

    // 0x1807c4b67: mov r11, qword ptr [rbp - 0x60]
    r11 = v3381;

    // 0x1807c4b6f: add r8, r10
    r8 = v8505;

    // 0x1807c4b84: add rdi, qword ptr [rbp - 0x108]
    rdi = t235;

    // 0x1807c4b8f: mov r10, qword ptr [rbp - 0x70]
    r10 = v6689;

    // 0x1807c4b93: sub r10, rdi
    r10 = v8560;

    // 0x1807c4ba0: add r8, r10
    r8 = t236;

    // 0x1807c4ba7: add r8, rdi
    r8 = v8556;

    // 0x1807c4bb4: sub rdi, r8
    rdi = v8592;

    // 0x1807c4bbb: mov r10, r9
    r10 = v8499;

    // 0x1807c4bbe: mov r9, qword ptr [rbp - 0x80]
    r9 = v6795;

    // 0x1807c4bc2: sub r9, r8
    r9 = v8608;

    // 0x1807c4bc5: sub r9, rdi
    r9 = v8610;

    // 0x1807c4bc8: mov rbx, r9
    rbx = v8618;

    // 0x1807c4bd5: add r9, rbx
    r9 = t237;

    // 0x1807c4bd8: add r8, qword ptr [rbp - 0xb8]
    r8 = v3459;

    // 0x1807c4bdf: add r8, rdi
    r8 = v8638;

    // 0x1807c4bf3: add rdi, r9
    rdi = v8656;

    // 0x1807c4c0c: sub rcx, rsi
    rcx = v8342;

    // 0x1807c4c19: add r8, rcx
    r8 = v8701;

    // 0x1807c4c20: sub rcx, r8
    rcx = v8693;

    // 0x1807c4c2d: add r9, rcx
    r9 = v8723;

    // 0x1807c4c34: sub rcx, r9
    rcx = v8715;

    // 0x1807c4c41: add r10, rcx
    r10 = v8745;

    // 0x1807c4c48: add rdi, qword ptr [rbp - 0x180]
    rdi = v3498;

    // 0x1807c4c4f: add rdi, rax
    rdi = v8759;

    // 0x1807c4c52: add rdi, rdx
    rdi = v8767;

    // 0x1807c4c55: add rdi, rsi
    rdi = v8775;

    // 0x1807c4c58: add rdi, r8
    rdi = v8783;

    // 0x1807c4c5b: add rdi, r9
    rdi = v8791;

    // 0x1807c4c5e: add rdi, r10
    rdi = v8799;

    // 0x1807c4c79: pop rbp
    rbp = v2057;

    // 0x1803f45c0: mov rsp, r12
    rsp = v7669;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6948;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7436;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7549;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7661;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7682;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7695;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7586;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7867;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7922;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8007;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8184;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t238;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8527;

    // 0x1800117ed: mov rsi, r9
    rsi = v8887;

    // 0x1800117f0: mov rbx, r8
    rbx = v8865;

    // 0x1800117f3: mov rdi, rcx
    rdi = v8873;

    // 0x1800117f6: mov rax, qword ptr [rsp + 0x80]
    rax = v4792;

    // 0x18001181c: mov r15, rax
    r15 = v9024;

    // 0x180011823: mov r8, r15
    r8 = v9034;

    // 0x18001182a: mov rcx, r15
    rcx = v9034;

    // 0x180011848: xor r8, r15
    r8 = v9056;

    // 0x18001184f: xor r8, rax
    r8 = v9074;

    // 0x180011856: or rbx, rdx
    rbx = v8875;

    // 0x180011871: xor r11, rdx
    r11 = v9105;

    // 0x180011881: xor rcx, r10
    rcx = v9026;

    // 0x18001188f: mov r8, rsi
    r8 = v9018;

    // 0x180011898: mov rcx, rbx
    rcx = v9092;

    // 0x18001189b: mov rdx, rdi
    rdx = v9022;

    // 0x180291f30: mov rax, rcx
    rax = v9178;

    // 0x180011976: pop rbx
    rbx = v8893;

    // 0x180011977: pop rdi
    rdi = v8859;

    // 0x180011978: pop rsi
    rsi = v8901;

    // 0x180011979: pop r12
    r12 = v8895;

    // 0x18001197b: pop r14
    r14 = v8885;

    // 0x18001197d: pop r15
    r15 = v8881;

    // 0x180390143: pop rax
    rax = v9194;

    // 0x18039025e: pop rbx
    rbx = v9235;

    // 0x18039025f: pop rax
    rax = v9318;

    // 0x1803901b4: pop rax
    rax = v9445;

    // 0x1809fd886: mov rax, qword ptr [r12]
    rax = v9872;

    // 0x1811b3bab: mov rbp, rsp
    rbp = v9965;

    // 0x1811b3bb5: mov rsi, qword ptr [r12 + 0x50]
    rsi = v9429;

    // 0x1811b3bc1: mov r11, qword ptr [r12 + 0xc0]
    r11 = v9593;

    // 0x1811b3bc9: mov r9, qword ptr [r12 + 0x198]
    r9 = v9926;

    // 0x1811b3bd1: mov r13, r12
    r13 = v9868;

    // 0x1811b3bf7: mov rdi, rdx
    rdi = v10043;

    // 0x1811b3c0c: mov r14, rdx
    r14 = v10064;

    // 0x1811b3c2c: mov r15, rdi
    r15 = v10045;

    // 0x1811b3c43: mov rsi, rax
    rsi = v10125;

    // 0x1811b3c56: imul r10, rdx
    r10 = v10139;

    // 0x1811b3c6d: mov rcx, rax
    rcx = v10168;

    // 0x1811b3c80: imul rsi, rdx
    rsi = v10188;

    // 0x1811b3c87: mov r12, r11
    r12 = v10000;

    // 0x1811b3cd5: imul rbx, rsi
    rbx = v10287;

    // 0x1811b3ce9: mov rdx, r9
    rdx = v10002;

    // 0x1811b3d07: sub rax, rsi
    rax = v10351;

    // 0x1811b3d17: mov r13, qword ptr [r13 + 0x120]
    r13 = v9241;

    // 0x1811b3d28: mov r11, r13
    r11 = v10377;

    // 0x1811b3d38: mov rdx, r11
    rdx = v10390;

    // 0x1811b3d43: add rbx, rsi
    rbx = v10422;

    // 0x1811b3d46: mov rsi, r11
    rsi = v10390;

    // 0x1811b3d56: add rbx, rdi
    rbx = v10430;

    // 0x1811b3d59: xor rsi, r11
    rsi = v10390;

    // 0x1811b3d5c: mov r15, rsi
    r15 = v10468;

    // 0x1811b3d69: mov r11, r13
    r11 = v10377;

    // 0x1811b3d73: mov rdx, r11
    rdx = v10488;

    // 0x1811b3d7f: mov rsi, r11
    rsi = v10488;

    // 0x1811b3d95: mov r14, r13
    r14 = v10377;

    // 0x1811b3d9f: mov rdx, r14
    rdx = v10536;

    // 0x1811b3da7: xor rsi, r11
    rsi = v10488;

    // 0x1811b3dae: mov rdi, r14
    rdi = v10536;

    // 0x1811b3dba: xor rdi, r14
    rdi = v10536;

    // 0x1811b3dce: mov r11, r13
    r11 = v10377;

    // 0x1811b3ddf: mov rdx, r11
    rdx = v10620;

    // 0x1811b3df4: mov rdi, r11
    rdi = v10620;

    // 0x1811b3e00: xor rdi, r11
    rdi = v10620;

    // 0x1811b3e34: mov rdx, qword ptr [rbp - 0x68]
    rdx = v9868;

    // 0x1811b3e38: mov rcx, qword ptr [rdx]
    rcx = v9905;

    // 0x1811b3e42: mov rcx, qword ptr [rdx + 0x38]
    rcx = v9171;

    // 0x1811b3e4a: mov rcx, qword ptr [rdx + 0x78]
    rcx = v9178;

    // 0x1811b3e55: mov rcx, qword ptr [rdx + 0x80]
    rcx = v9180;

    // 0x1811b3e63: mov rcx, qword ptr [rdx + 0x88]
    rcx = v9107;

    // 0x1811b3e71: mov rcx, qword ptr [rdx + 0xc8]
    rcx = v9210;

    // 0x1811b3e7f: mov rcx, qword ptr [rdx + 0x138]
    rcx = v8905;

    // 0x1811b3ea9: mov rcx, qword ptr [rdx + 0x170]
    rcx = v9606;

    // 0x1811b3eb7: mov rcx, qword ptr [rdx + 0x188]
    rcx = v8268;

    // 0x1811b3ec5: mov rcx, qword ptr [rdx + 0x180]
    rcx = v8260;

    // 0x1811b3ed3: mov rcx, qword ptr [rdx + 0x190]
    rcx = v9196;

    // 0x1811b3eeb: mov r14, qword ptr [rcx + r10]
    r14 = v3615;

    // 0x1811b3f0b: mov rdx, r13
    rdx = v10928;

    // 0x1811b3f21: mov rax, r13
    rax = v10928;

    // 0x1811b3f57: mov rsi, rdx
    rsi = v11013;

    // 0x1811b3f64: mov r10, r13
    r10 = v11011;

    // 0x1811b3f67: xor r10, r8
    r10 = v11017;

    // 0x1811b3f6e: mov r12, qword ptr [rbp - 0x18]
    r12 = v10002;

    // 0x1811b3f79: mov rdx, r10
    rdx = v11028;

    // 0x1811b3f81: mov rdi, r10
    rdi = v11028;

    // 0x1811b3f97: mov r14, r13
    r14 = v11011;

    // 0x1811b3f9a: xor r14, rbx
    r14 = v11080;

    // 0x1811b3fa1: mov rdx, r14
    rdx = v11091;

    // 0x1811b3fa9: mov r15, rsi
    r15 = v11015;

    // 0x1811b3fb6: mov rsi, r14
    rsi = v11091;

    // 0x1811b3fd4: mov r14, qword ptr [rbp - 0xb8]
    r14 = v10255;

    // 0x1811b3feb: sub r10, r9
    r10 = v11181;

    // 0x1811b3ff5: imul r10, rcx
    r10 = v11183;

    // 0x1811b4019: mov r15, r13
    r15 = v11011;

    // 0x1811b401c: mov r8, r13
    r8 = v11011;

    // 0x1811b401f: xor r8, rdi
    r8 = v11231;

    // 0x1811b4026: mov rdx, r8
    rdx = v11244;

    // 0x1811b402e: mov r11, r8
    r11 = v11244;

    // 0x1811b4066: mov r8, r15
    r8 = v11233;

    // 0x1811b4070: xor r8, rdi
    r8 = v11323;

    // 0x1811b4077: mov rdx, r8
    rdx = v11345;

    // 0x1811b407f: mov r11, r8
    r11 = v11345;

    // 0x1811b40bd: xor r15, rdi
    r15 = v11438;

    // 0x1811b40c4: mov rdx, r15
    rdx = v11447;

    // 0x1811b40cc: mov rax, r15
    rax = v11447;

    // 0x1811b40e9: add r10, r9
    r10 = v11204;

    // 0x1811b4118: mov rdi, r11
    rdi = v11537;

    // 0x1811b4129: mov rdx, rdi
    rdx = v11552;

    // 0x1811b4137: mov r14, rcx
    r14 = v11586;

    // 0x1811b413e: mov r9, rdi
    r9 = v11552;

    // 0x1811b4154: mov rbx, r11
    rbx = v11537;

    // 0x1811b415e: mov rdx, rbx
    rdx = v11635;

    // 0x1811b416a: add r13, r10
    r13 = v11509;

    // 0x1811b4171: mov r10, rbx
    r10 = v11635;

    // 0x1811b4184: xor r10, rbx
    r10 = v11635;

    // 0x1811b418e: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v10064;

    // 0x1811b41af: mov r13, rdx
    r13 = v11747;

    // 0x1811b41dd: mov r8, r11
    r8 = v11537;

    // 0x1811b41e7: mov rdx, r8
    rdx = v11809;

    // 0x1811b41ef: mov r10, r8
    r10 = v11809;

    // 0x1811b41fb: xor r10, r8
    r10 = v11809;

    // 0x1811b422b: mov r8, r11
    r8 = v11537;

    // 0x1811b4235: mov rdx, r8
    rdx = v11897;

    // 0x1811b423d: mov r10, r8
    r10 = v11897;

    // 0x1811b4289: mov rdx, r11
    rdx = v12009;

    // 0x1811b4291: mov rax, r11
    rax = v12009;

    // 0x1811b429d: xor rax, r11
    rax = v12009;

    // 0x1811b42a4: mov rdx, rax
    rdx = v12049;

    // 0x1811b42a7: movzx eax, byte ptr [rbp - 0xa8]
    rax = t239;

    // 0x1811b42b8: mov r10, rax
    r10 = v12056;

    // 0x1811b42bb: mov rdi, rax
    rdi = v12056;

    // 0x1811b42be: xor r10, r12
    r10 = t240;

    // 0x1811b42c1: imul r10, r12
    r10 = t241;

    // 0x1811b42c5: mov rax, qword ptr [rbp - 0x18]
    rax = v10002;

    // 0x1811b42d4: mov rax, r10
    rax = v12071;

    // 0x1811b42da: shr rax, cl
    rax = t242;

    // 0x1811b42e7: mov rsi, r10
    rsi = v12071;

    // 0x1811b42ea: shr rsi, 0x20
    rsi = t243;

    // 0x1811b42ee: mov ecx, eax
    rcx = t244;

    // 0x1811b42f0: shr rsi, cl
    rsi = t245;

    // 0x1811b42f3: mov r9, rdx
    r9 = v12105;

    // 0x1811b42f6: mov r8, qword ptr [rbp - 0x10]
    r8 = v11654;

    // 0x1811b42fd: mov rdx, r13
    rdx = v11751;

    // 0x1811b4304: sub r9, r13
    r9 = v12146;

    // 0x1811b4311: mov rbx, rdi
    rbx = v12062;

    // 0x1811b4314: xor rbx, r11
    rbx = t246;

    // 0x1811b4317: imul rbx, r11
    rbx = t247;

    // 0x1811b431b: mov rax, rbx
    rax = v12186;

    // 0x1811b4321: shr rax, cl
    rax = t248;

    // 0x1811b4331: xor rsi, r10
    rsi = t249;

    // 0x1811b4334: mov r10, rbx
    r10 = v12186;

    // 0x1811b4337: shr r10, 0x20
    r10 = t250;

    // 0x1811b433b: mov ecx, eax
    rcx = t251;

    // 0x1811b433d: shr r10, cl
    r10 = t252;

    // 0x1811b4340: imul rsi, r12
    rsi = t253;

    // 0x1811b4344: xor r10, rbx
    r10 = t254;

    // 0x1811b4347: imul r10, r11
    r10 = t255;

    // 0x1811b4355: mov r9, rdi
    r9 = v12062;

    // 0x1811b4358: mov r12, rdi
    r12 = v12062;

    // 0x1811b4362: xor r9, rbx
    r9 = t256;

    // 0x1811b4365: imul r9, rbx
    r9 = t257;

    // 0x1811b4369: mov rax, r9
    rax = v12276;

    // 0x1811b436f: shr rax, cl
    rax = t258;

    // 0x1811b4372: xor rsi, r10
    rsi = t259;

    // 0x1811b4375: mov r11, r9
    r11 = v12276;

    // 0x1811b4378: shr r11, 0x20
    r11 = t260;

    // 0x1811b437c: mov ecx, eax
    rcx = t261;

    // 0x1811b437e: shr r11, cl
    r11 = t262;

    // 0x1811b438b: xor rax, rsi
    rax = t263;

    // 0x1811b438e: xor r11, r9
    r11 = t264;

    // 0x1811b4391: imul r11, rbx
    r11 = t265;

    // 0x1811b4395: xor r11, r10
    r11 = t266;

    // 0x1811b43a2: xor rcx, r11
    rcx = t267;

    // 0x1811b43b4: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10002;

    // 0x1811b43ba: mov rsi, qword ptr [rbp - 0x90]
    rsi = v10045;

    // 0x1811b43c8: add rdi, r8
    rdi = v12144;

    // 0x1811b43e7: or rcx, rax
    rcx = t268;

    // 0x1811b43ea: sete dil
    rdi = t269;

    // 0x1811b43f8: xor r12, r8
    r12 = t270;

    // 0x1811b43fb: imul r12, r8
    r12 = t271;

    // 0x1811b43ff: mov rax, r12
    rax = v12456;

    // 0x1811b4405: shr rax, cl
    rax = t272;

    // 0x1811b4408: mov rbx, r12
    rbx = v12456;

    // 0x1811b440b: shr rbx, 0x20
    rbx = t273;

    // 0x1811b440f: mov ecx, eax
    rcx = t274;

    // 0x1811b4411: shr rbx, cl
    rbx = t275;

    // 0x1811b4414: xor rbx, r12
    rbx = t276;

    // 0x1811b4417: imul rbx, r8
    rbx = t277;

    // 0x1811b441b: xor rbx, r10
    rbx = t278;

    // 0x1811b442b: sete r15b
    r15 = t279;

    // 0x1811b4439: mov rdx, qword ptr [rbp - 0x88]
    rdx = v10798;

    // 0x1811b4440: mov rbx, rdx
    rbx = v12522;

    // 0x1811b444a: mov rax, rbx
    rax = v12533;

    // 0x1811b4453: mov r8, rbx
    r8 = v12533;

    // 0x1811b446c: mov r12, rdx
    r12 = v12522;

    // 0x1811b4476: mov rax, r12
    rax = v12584;

    // 0x1811b4483: mov r9, r12
    r9 = v12584;

    // 0x1811b44be: mov rdi, rdx
    rdi = v12522;

    // 0x1811b44c1: mov r8, rdx
    r8 = v12522;

    // 0x1811b44cb: mov rax, r8
    rax = v12682;

    // 0x1811b44d4: mov rbx, r8
    rbx = v12682;

    // 0x1811b4507: mov r8, rdi
    r8 = v12671;

    // 0x1811b4511: mov rax, r8
    rax = v12760;

    // 0x1811b451e: mov rbx, r8
    rbx = v12760;

    // 0x1811b4556: mov r9, qword ptr [rbp - 0xa0]
    r9 = v12062;

    // 0x1811b455d: xor r9, r8
    r9 = t280;

    // 0x1811b4560: imul r9, r8
    r9 = t281;

    // 0x1811b4564: mov rax, r9
    rax = v12851;

    // 0x1811b456a: shr rax, cl
    rax = t282;

    // 0x1811b456d: mov rdi, r9
    rdi = v12851;

    // 0x1811b4570: shr rdi, 0x20
    rdi = t283;

    // 0x1811b4574: mov ecx, eax
    rcx = t284;

    // 0x1811b4576: shr rdi, cl
    rdi = t285;

    // 0x1811b4579: xor rdi, r9
    rdi = t286;

    // 0x1811b457c: imul rdi, r8
    rdi = t287;

    // 0x1811b4580: xor rdi, r10
    rdi = t288;

    // 0x1811b458a: mov rax, rdi
    rax = v12896;

    // 0x1811b458d: sub rax, qword ptr [rbp - 0x10]
    rax = t289;

    // 0x1811b4591: sub rax, qword ptr [rbp - 0x28]
    rax = v12916;

    // 0x1811b4595: sub rax, r13
    rax = v12924;

    // 0x1811b4598: sub rax, r11
    rax = v12932;

    // 0x1811b45a5: add rcx, rax
    rcx = t290;

    // 0x1811b45a8: mov r13, qword ptr [rbp - 0x40]
    r13 = v12392;

    // 0x1811b45b3: add r13, r11
    r13 = v12960;

    // 0x1811b45d7: add r13, rcx
    r13 = v13007;

    // 0x1811b45de: mov r15, qword ptr [rbp - 0xd8]
    r15 = v11233;

    // 0x1811b45e5: mov rax, r15
    rax = v13034;

    // 0x1811b45e8: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10746;

    // 0x1811b45ec: sub rax, rdx
    rax = v13036;

    // 0x1811b45ef: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11586;

    // 0x1811b45f3: mov rsi, qword ptr [rbp - 0x38]
    rsi = v11191;

    // 0x1811b45f7: or rcx, rsi
    rcx = v13050;

    // 0x1811b4605: mov r12, qword ptr [rbp - 0x80]
    r12 = v12355;

    // 0x1811b4609: mov r8, r12
    r8 = v13074;

    // 0x1811b460c: mov r9, qword ptr [rbp - 0x60]
    r9 = v11734;

    // 0x1811b4610: or r8, r9
    r8 = v13078;

    // 0x1811b4625: sub rcx, rax
    rcx = v13100;

    // 0x1811b462c: add rcx, rax
    rcx = v13070;

    // 0x1811b464b: add rdx, rcx
    rdx = v13116;

    // 0x1811b464e: sub rax, rcx
    rax = v13126;

    // 0x1811b4651: sub r8, rcx
    r8 = v13132;

    // 0x1811b4654: mov rbx, qword ptr [rbp - 0x58]
    rbx = v12421;

    // 0x1811b465c: add rdx, rax
    rdx = v13162;

    // 0x1811b465f: sub r8, rax
    r8 = v13152;

    // 0x1811b466a: add r8, rdx
    r8 = v13166;

    // 0x1811b467b: mov r13, qword ptr [rbp - 0x18]
    r13 = v10002;

    // 0x1811b468f: mov r10, qword ptr [rbp - 0xf0]
    r10 = v10759;

    // 0x1811b4696: mov r11, qword ptr [rbp - 0xe8]
    r11 = v10811;

    // 0x1811b469d: sub r10, r11
    r10 = t291;

    // 0x1811b46a0: mov r8, qword ptr [rbp - 0x98]
    r8 = v11108;

    // 0x1811b46a7: mov rcx, r8
    rcx = v13249;

    // 0x1811b46ae: add r11, rcx
    r11 = v13239;

    // 0x1811b46bb: mov rax, qword ptr [rbp - 0x50]
    rax = v10000;

    // 0x1811b46c3: sub rax, r11
    rax = t292;

    // 0x1811b46c6: add r14, rax
    r14 = t293;

    // 0x1811b46c9: imul r14, rsi
    r14 = v13281;

    // 0x1811b46cd: sub rdx, r11
    rdx = t294;

    // 0x1811b46d0: sub rdx, r14
    rdx = t295;

    // 0x1811b46dd: add rax, rdx
    rax = t296;

    // 0x1811b46e0: add rcx, r14
    rcx = v13289;

    // 0x1811b46e3: sub r10, rcx
    r10 = t297;

    // 0x1811b46e6: mov rsi, qword ptr [rbp - 0x30]
    rsi = v11586;

    // 0x1811b46ee: mov rcx, r15
    rcx = v13034;

    // 0x1811b46f1: sub rcx, r11
    rcx = t298;

    // 0x1811b46f4: sub rcx, r14
    rcx = t299;

    // 0x1811b46f7: sub rcx, rax
    rcx = v13351;

    // 0x1811b46fe: or rdi, rbx
    rdi = v13160;

    // 0x1811b4705: or rdi, r12
    rdi = v13074;

    // 0x1811b4708: mov rbx, r12
    rbx = v13074;

    // 0x1811b470b: sub r10, rax
    r10 = v13327;

    // 0x1811b470e: sub r10, rcx
    r10 = v13398;

    // 0x1811b4715: add r14, r11
    r14 = t300;

    // 0x1811b4718: add r14, rax
    r14 = v13418;

    // 0x1811b471b: add r14, rcx
    r14 = v13426;

    // 0x1811b471e: add r14, r10
    r14 = v13434;

    // 0x1811b4721: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v10772;

    // 0x1811b4728: mov r11, rdx
    r11 = v13450;

    // 0x1811b472b: mov r9, r15
    r9 = v13034;

    // 0x1811b472e: sub r11, r15
    r11 = v13452;

    // 0x1811b4731: mov r12, r13
    r12 = v13218;

    // 0x1811b473d: mov r10, qword ptr [rbp - 0xc8]
    r10 = v10377;

    // 0x1811b4747: mov rax, r8
    rax = v13249;

    // 0x1811b474e: add r9, rax
    r9 = v13494;

    // 0x1811b4751: mov r13, r9
    r13 = v13498;

    // 0x1811b4762: sub r10, r9
    r10 = v13485;

    // 0x1811b4765: imul r10, qword ptr [rbp - 0x38]
    r10 = v13514;

    // 0x1811b476a: sub r15, r9
    r15 = v13510;

    // 0x1811b4781: sub rcx, r9
    rcx = v13548;

    // 0x1811b4787: sub rcx, r15
    rcx = v13563;

    // 0x1811b4797: add rax, r10
    rax = v13522;

    // 0x1811b479a: sub r11, rax
    r11 = t301;

    // 0x1811b47a2: sub r11, r15
    r11 = v13597;

    // 0x1811b47a5: sub r11, r9
    r11 = v13609;

    // 0x1811b47a8: mov r12, r11
    r12 = v13617;

    // 0x1811b47b4: mov rsi, rdx
    rsi = v13450;

    // 0x1811b47b7: and edx, ebx
    rdx = t302;

    // 0x1811b47be: mov ecx, esi
    rcx = t303;

    // 0x1811b47c0: or ecx, eax
    rcx = t304;

    // 0x1811b47c2: add eax, esi
    rax = t305;

    // 0x1811b47c4: and eax, ebx
    rax = t306;

    // 0x1811b47c6: neg ecx
    rcx = t307;

    // 0x1811b47c8: lea r8d, [rsi + rcx]
    r8 = t308;

    // 0x1811b47cc: add r8d, 0xff
    r8 = t309;

    // 0x1811b47d3: and r8d, ebx
    r8 = t310;

    // 0x1811b47da: seta cl
    rcx = t311;

    // 0x1811b47e2: seta dil
    rdi = t312;

    // 0x1811b47e6: mov eax, ecx
    rax = t313;

    // 0x1811b47e8: sub eax, edi
    rax = t314;

    // 0x1811b47ea: mov edx, eax
    rdx = t314;

    // 0x1811b47ec: shl rax, 0x16
    rax = t315;

    // 0x1811b47f0: or r8, rax
    r8 = t316;

    // 0x1811b47f3: and edx, ebx
    rdx = t317;

    // 0x1811b47f5: shr rsi, 0x16
    rsi = t318;

    // 0x1811b47f9: mov eax, esi
    rax = t319;

    // 0x1811b47fb: and eax, ebx
    rax = t320;

    // 0x1811b47fd: add ecx, esi
    rcx = t321;

    // 0x1811b47ff: and ecx, ebx
    rcx = t322;

    // 0x1811b4805: seta bl
    rbx = t323;

    // 0x1811b4808: add esi, edi
    rsi = t324;

    // 0x1811b480a: neg esi
    rsi = t325;

    // 0x1811b4814: sete dl
    rdx = t326;

    // 0x1811b4817: and edx, edi
    rdx = t327;

    // 0x1811b4819: or edx, ebx
    rdx = t328;

    // 0x1811b481d: sbb edx, 0
    rdx = t329;

    // 0x1811b482a: and rcx, r8
    rcx = t330;

    // 0x1811b482d: neg edx
    rdx = t331;

    // 0x1811b482f: shl rdx, 0x2c
    rdx = t332;

    // 0x1811b4833: or rcx, rdx
    rcx = t333;

    // 0x1811b4840: imul rax, rcx
    rax = t334;

    // 0x1811b4844: sub rax, r13
    rax = v13925;

    // 0x1811b4847: sub rax, r10
    rax = t335;

    // 0x1811b484a: add r10, r13
    r10 = v13522;

    // 0x1811b484d: sub rax, r15
    rax = v13937;

    // 0x1811b4850: add r10, r15
    r10 = v13945;

    // 0x1811b4853: sub rax, r9
    rax = v13953;

    // 0x1811b4856: add r10, r9
    r10 = v13961;

    // 0x1811b4859: sub rax, r12
    rax = v13969;

    // 0x1811b485c: sub r11, r12
    r11 = v13617;

    // 0x1811b485f: add r10, r12
    r10 = v13977;

    // 0x1811b4862: mov r8, qword ptr [rbp - 0x58]
    r8 = v12421;

    // 0x1811b486a: sub r11, rax
    r11 = v13993;

    // 0x1811b486d: add r10, rax
    r10 = v14001;

    // 0x1811b4870: mov r12, qword ptr [rbp - 0x28]
    r12 = v12994;

    // 0x1811b4878: add r10, r11
    r10 = v14023;

    // 0x1811b487b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v13080;

    // 0x1811b487f: mov rax, rbx
    rax = v14045;

    // 0x1811b4882: mov rsi, qword ptr [rbp - 0x118]
    rsi = v10785;

    // 0x1811b48a9: mov rax, rsi
    rax = v14049;

    // 0x1811b48ac: add rcx, rsi
    rcx = v14049;

    // 0x1811b48bd: mov rdi, rax
    rdi = v14067;

    // 0x1811b48ce: add rsi, rdx
    rsi = v14079;

    // 0x1811b48d1: add rax, rdx
    rax = v14087;

    // 0x1811b48d8: add rcx, rsi
    rcx = v14069;

    // 0x1811b48db: sub rax, rsi
    rax = v14099;

    // 0x1811b48e2: add rax, rcx
    rax = v14111;

    // 0x1811b48ef: mov r13, qword ptr [rbp - 0x18]
    r13 = v10002;

    // 0x1811b4903: mov rcx, r15
    rcx = v14152;

    // 0x1811b4906: mov r11, qword ptr [rbp - 0xc8]
    r11 = v10377;

    // 0x1811b491e: mov r9, qword ptr [rbp - 0x88]
    r9 = v10798;

    // 0x1811b4928: imul rcx, qword ptr [rbp - 0x38]
    rcx = v14179;

    // 0x1811b4939: add rsi, rdx
    rsi = v14191;

    // 0x1811b493c: add rdx, rcx
    rdx = v14187;

    // 0x1811b4953: mov rdi, rdx
    rdi = v14235;

    // 0x1811b496d: sub rdi, rcx
    rdi = v14262;

    // 0x1811b497d: add rsi, rcx
    rsi = v14205;

    // 0x1811b4980: sub rdx, rcx
    rdx = v14235;

    // 0x1811b4987: add rsi, r9
    rsi = v14292;

    // 0x1811b498a: sub rdx, r9
    rdx = v14300;

    // 0x1811b4991: add rdx, rsi
    rdx = v14312;

    // 0x1811b4994: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v11973;

    // 0x1811b49b3: mov r8, qword ptr [rbp - 0x68]
    r8 = v9868;

    // 0x1811b49b7: mov rdi, qword ptr [rbp - 0x40]
    rdi = v13015;

    // 0x1811b49be: mov rdi, qword ptr [rbp - 0x48]
    rdi = v13197;

    // 0x1811b49e9: or rax, qword ptr [rbp - 0x50]
    rax = v14457;

    // 0x1811b49f7: imul rcx, rax
    rcx = v14466;

    // 0x1811b4a08: imul rax, r11
    rax = v14162;

    // 0x1811b4a19: mov rdx, r13
    rdx = v14141;

    // 0x1811b4a1f: mov rax, qword ptr [rbp - 0xb8]
    rax = v10255;

    // 0x1811b4a2c: mov rcx, qword ptr [rbp - 0x90]
    rcx = v10045;

    // 0x1811b4a37: mov rax, rcx
    rax = v14542;

    // 0x1811b4a3a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v10064;

    // 0x1811b4a81: imul rcx, r10
    rcx = v14651;

    // 0x1811b4a8f: mov rax, r10
    rax = v14644;

    // 0x1811b4a92: mul rdx
    rax = v14657;

    // 0x1811b4a95: add rdx, rcx
    rdx = v14653;

    // 0x1811b4ab2: mov rdx, qword ptr [rbp - 0x128]
    rdx = v10837;

    // 0x1811b4abd: mov rdi, qword ptr [rbp - 0x130]
    rdi = v10824;

    // 0x1811b4acb: add rdx, rdi
    rdx = v14702;

    // 0x1811b4ace: add rdx, rcx
    rdx = v14696;

    // 0x1811b4ae9: mov r12, qword ptr [rbp - 0xc0]
    r12 = v10850;

    // 0x1811b4af7: imul r15, qword ptr [rbp - 0xe0]
    r15 = v14757;

    // 0x1811b4aff: mov r8, rdx
    r8 = v14753;

    // 0x1811b4b05: add r8, qword ptr [rbp - 0x138]
    r8 = v14771;

    // 0x1811b4b24: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v12062;

    // 0x1811b4b2b: mov r13, rsi
    r13 = v14795;

    // 0x1811b4b2e: xor r13, rax
    r13 = t336;

    // 0x1811b4b31: imul r13, rax
    r13 = t337;

    // 0x1811b4b35: mov rax, r13
    rax = v14806;

    // 0x1811b4b3d: shr rax, cl
    rax = t338;

    // 0x1811b4b4e: mov r9, r13
    r9 = v14806;

    // 0x1811b4b51: shr r9, 0x20
    r9 = t339;

    // 0x1811b4b55: mov ecx, eax
    rcx = t340;

    // 0x1811b4b57: shr r9, cl
    r9 = t341;

    // 0x1811b4b64: xor rsi, r14
    rsi = t342;

    // 0x1811b4b67: imul rsi, r14
    rsi = t343;

    // 0x1811b4b6b: mov rax, rsi
    rax = v14857;

    // 0x1811b4b70: shr rax, cl
    rax = t344;

    // 0x1811b4b81: xor r9, r13
    r9 = t345;

    // 0x1811b4b84: mov r12, rsi
    r12 = v14857;

    // 0x1811b4b87: shr r12, 0x20
    r12 = t346;

    // 0x1811b4b8b: mov ecx, eax
    rcx = t347;

    // 0x1811b4b8d: shr r12, cl
    r12 = t348;

    // 0x1811b4b9a: imul r9, rax
    r9 = t349;

    // 0x1811b4b9e: xor r12, rsi
    r12 = t350;

    // 0x1811b4ba1: imul r12, r14
    r12 = t351;

    // 0x1811b4ba5: xor r12, r9
    r12 = t352;

    // 0x1811b4bb2: xor rax, r12
    rax = t353;

    // 0x1811b4bbf: imul rcx, rax
    rcx = t354;

    // 0x1811b4bc3: mov r13, qword ptr [rbp - 0x60]
    r13 = v11734;

    // 0x1811b4bcb: lea rax, [r15 + r8]
    rax = v14765;

    // 0x1811b4bd8: add rdx, rcx
    rdx = t355;

    // 0x1811b4bdb: mov r14, qword ptr [rbp - 0x80]
    r14 = v12355;

    // 0x1811b4be3: sub rbx, r11
    rbx = v14959;

    // 0x1811b4be6: mov r9, qword ptr [rbp - 0x58]
    r9 = v12421;

    // 0x1811b4bee: sub rdx, r11
    rdx = v14975;

    // 0x1811b4bf1: sub rdx, rbx
    rdx = v15003;

    // 0x1811b4bfe: add rax, rdx
    rax = t356;

    // 0x1811b4c04: add r15, r8
    r15 = v15029;

    // 0x1811b4c07: add r15, r11
    r15 = v15037;

    // 0x1811b4c0a: add r15, rbx
    r15 = v15045;

    // 0x1811b4c0d: mov r8, qword ptr [rbp - 0x28]
    r8 = v12994;

    // 0x1811b4c15: add r15, rax
    r15 = v15053;

    // 0x1811b4c18: mov r12, qword ptr [rbp - 0x68]
    r12 = v9868;

    // 0x1811b4c2e: imul rcx, r10
    rcx = v15088;

    // 0x1811b4c3c: mov rax, r10
    rax = v14644;

    // 0x1811b4c3f: mul rdx
    rax = v15094;

    // 0x1811b4c42: add rdx, rcx
    rdx = v15090;

    // 0x1811b4c5f: mov rdx, qword ptr [rbp - 0x148]
    rdx = v10876;

    // 0x1811b4c6a: mov rsi, qword ptr [rbp - 0x150]
    rsi = v10863;

    // 0x1811b4c71: imul rsi, rax
    rsi = v15137;

    // 0x1811b4c75: mul rdx
    rax = v15131;
    rdx = t357;

    // 0x1811b4c78: add rdx, rsi
    rdx = t358;

    // 0x1811b4c7b: add rdx, rcx
    rdx = v15148;

    // 0x1811b4c8e: mov rdi, qword ptr [rbp - 0x158]
    rdi = v10889;

    // 0x1811b4c95: mov rcx, qword ptr [rbp - 0x10]
    rcx = v13080;

    // 0x1811b4cab: mov rdx, rcx
    rdx = v15190;

    // 0x1811b4cbc: add rax, rdi
    rax = v15186;

    // 0x1811b4cdb: add rdx, rcx
    rdx = v15218;

    // 0x1811b4cde: add rsi, rcx
    rsi = v15224;

    // 0x1811b4ce1: mov r10, r9
    r10 = v14997;

    // 0x1811b4ce8: add rax, rdx
    rax = v15208;

    // 0x1811b4ceb: sub rsi, rdx
    rsi = v15236;

    // 0x1811b4cee: mov r15, r8
    r15 = v15061;

    // 0x1811b4cf5: add rsi, rax
    rsi = v15250;

    // 0x1811b4d00: mov rdi, qword ptr [rbp - 0x160]
    rdi = v10689;

    // 0x1811b4d07: mov r9, qword ptr [rbp - 0xd0]
    r9 = v10733;

    // 0x1811b4d1f: mov rbx, qword ptr [rbp - 0x30]
    rbx = v11586;

    // 0x1811b4d27: add rdi, rax
    rdi = v15291;

    // 0x1811b4d2a: mov rsi, qword ptr [rbp - 0x120]
    rsi = v12105;

    // 0x1811b4d45: lea rsi, [rdi + rdx]
    rsi = v15313;

    // 0x1811b4d49: mov r8, rdi
    r8 = v15313;

    // 0x1811b4d59: mov rsi, qword ptr [rbp - 0x100]
    rsi = v12896;

    // 0x1811b4d60: sub rsi, r8
    rsi = t359;

    // 0x1811b4d67: sub rsi, rdx
    rsi = v15361;

    // 0x1811b4d6a: sub rsi, rdi
    rsi = v15373;

    // 0x1811b4d6d: mov r8, rsi
    r8 = v15381;

    // 0x1811b4d7a: add rsi, r8
    rsi = t360;

    // 0x1811b4d7d: add rax, rcx
    rax = v15295;

    // 0x1811b4d80: add rax, rdx
    rax = v15401;

    // 0x1811b4d83: add rax, rdi
    rax = v15409;

    // 0x1811b4d97: add rcx, rsi
    rcx = v15427;

    // 0x1811b4dda: mov rcx, qword ptr [rbp - 0x98]
    rcx = v11108;

    // 0x1811b4dfd: add rcx, rdx
    rcx = v15514;

    // 0x1811b4e00: imul rcx, qword ptr [rbp - 0x38]
    rcx = v15516;

    // 0x1811b4e19: sub rdx, rsi
    rdx = v15528;

    // 0x1811b4e2d: sub rdx, rdi
    rdx = v15550;

    // 0x1811b4e48: sub rdx, r8
    rdx = v15572;

    // 0x1811b4e5c: sub rdx, r9
    rdx = v15602;

    // 0x1811b4e70: add rax, qword ptr [rbp - 0x168]
    rax = v9987;

    // 0x1811b4e7a: add rax, rsi
    rax = v15654;

    // 0x1811b4e7d: add rax, rdi
    rax = v15662;

    // 0x1811b4e80: add rax, r8
    rax = v15670;

    // 0x1811b4e83: add rax, r9
    rax = v15678;

    // 0x1811b4e86: add rax, r10
    rax = v15686;

    // 0x1811b4ea1: pop rbp
    rbp = v8915;

    // 0x1803f8412: mov rsp, r12
    rsp = v15075;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9238;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v14384;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13442;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v14037;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v14131;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9250;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9247;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v14332;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9442;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9244;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v14482;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8905;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v15067;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8915;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t361;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v15272;

    // 0x18012540a: mov rdi, r8
    rdi = v15752;

    // 0x18012540d: mov rsi, rcx
    rsi = v15760;

    // 0x18012541a: mov r10, r8
    r10 = v15752;

    // 0x18012541d: imul r10, rax
    r10 = 0x0;

    // 0x180125421: mov rbx, r10
    rbx = v15913;

    // 0x180125428: mov rcx, r10
    rcx = v15913;

    // 0x180125432: mov r8, rdx
    r8 = v15762;

    // 0x180125435: xor rbx, r10
    rbx = v15935;

    // 0x18012543c: xor rbx, rdi
    rbx = v15951;

    // 0x180125443: or r8, r9
    r8 = 0x7fff001ff170;

    // 0x18012545e: xor rcx, rdi
    rcx = v15982;

    // 0x180125461: xor rcx, rax
    rcx = v15984;

    // 0x18012546e: imul rax, rbx
    rax = 0x0;

    // 0x180125479: sub r9, rax
    r9 = v16004;

    // 0x18012547c: mov rdx, rsi
    rdx = v15907;

    // 0x18012547f: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t362;
    *(uint8_t*)0x7fff001fee4e = t363;
    *(uint8_t*)0x7fff001fee4d = t364;
    *(uint8_t*)0x7fff001fee4c = t365;
    *(uint8_t*)0x7fff001fee4b = t366;
    *(uint8_t*)0x7fff001fee4a = t367;
    *(uint8_t*)0x7fff001fee49 = t368;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t369;
    *(uint8_t*)0x7fff001fee7e = t370;
    *(uint8_t*)0x7fff001fee7d = t371;
    *(uint8_t*)0x7fff001fee7c = t372;
    *(uint8_t*)0x7fff001fee7b = t373;
    *(uint8_t*)0x7fff001fee7a = t374;
    *(uint8_t*)0x7fff001fee79 = t375;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t376;
    *(uint8_t*)0x7fff001fee26 = t377;
    *(uint8_t*)0x7fff001fee25 = t378;
    *(uint8_t*)0x7fff001fee24 = t379;
    *(uint8_t*)0x7fff001fee23 = t380;
    *(uint8_t*)0x7fff001fee22 = t381;
    *(uint8_t*)0x7fff001fee21 = t382;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t383;
    *(uint8_t*)0x7fff001feebe = t384;
    *(uint8_t*)0x7fff001feebd = t385;
    *(uint8_t*)0x7fff001feebc = t386;
    *(uint8_t*)0x7fff001feebb = t387;
    *(uint8_t*)0x7fff001feeba = t388;
    *(uint8_t*)0x7fff001feeb9 = t389;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t390;
    *(uint8_t*)0x7fff001feec6 = t391;
    *(uint8_t*)0x7fff001feec5 = t392;
    *(uint8_t*)0x7fff001feec4 = t393;
    *(uint8_t*)0x7fff001feec3 = t394;
    *(uint8_t*)0x7fff001feec2 = t395;
    *(uint8_t*)0x7fff001feec1 = t396;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t397;
    *(uint8_t*)0x7fff001feee6 = t398;
    *(uint8_t*)0x7fff001feee5 = t399;
    *(uint8_t*)0x7fff001feee4 = t400;
    *(uint8_t*)0x7fff001feee3 = t401;
    *(uint8_t*)0x7fff001feee2 = t402;
    *(uint8_t*)0x7fff001feee1 = t403;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t404;
    *(uint8_t*)0x7fff001feefe = t405;
    *(uint8_t*)0x7fff001feefd = t406;
    *(uint8_t*)0x7fff001feefc = t407;
    *(uint8_t*)0x7fff001feefb = t408;
    *(uint8_t*)0x7fff001feefa = t409;
    *(uint8_t*)0x7fff001feef9 = t410;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t411;
    *(uint8_t*)0x7fff001fef0e = t412;
    *(uint8_t*)0x7fff001fef0d = t413;
    *(uint8_t*)0x7fff001fef0c = t414;
    *(uint8_t*)0x7fff001fef0b = t415;
    *(uint8_t*)0x7fff001fef0a = t416;
    *(uint8_t*)0x7fff001fef09 = t417;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t418;
    *(uint8_t*)0x7fff001fef36 = t419;
    *(uint8_t*)0x7fff001fef35 = t420;
    *(uint8_t*)0x7fff001fef34 = t421;
    *(uint8_t*)0x7fff001fef33 = t422;
    *(uint8_t*)0x7fff001fef32 = t423;
    *(uint8_t*)0x7fff001fef31 = t424;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t425;
    *(uint8_t*)0x7fff001fef66 = t426;
    *(uint8_t*)0x7fff001fef65 = t427;
    *(uint8_t*)0x7fff001fef64 = t428;
    *(uint8_t*)0x7fff001fef63 = t429;
    *(uint8_t*)0x7fff001fef62 = t430;
    *(uint8_t*)0x7fff001fef61 = t431;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t432;
    *(uint8_t*)0x7fff001fef7e = t433;
    *(uint8_t*)0x7fff001fef7d = t434;
    *(uint8_t*)0x7fff001fef7c = t435;
    *(uint8_t*)0x7fff001fef7b = t436;
    *(uint8_t*)0x7fff001fef7a = t437;
    *(uint8_t*)0x7fff001fef79 = t438;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t439;
    *(uint8_t*)0x7fff001fefbe = t440;
    *(uint8_t*)0x7fff001fefbd = t441;
    *(uint8_t*)0x7fff001fefbc = t442;
    *(uint8_t*)0x7fff001fefbb = t443;
    *(uint8_t*)0x7fff001fefba = t444;
    *(uint8_t*)0x7fff001fefb9 = t445;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803fe116: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18096ac5d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18096ac6e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1807c38a4: push rbp
    *(uint8_t*)0x7fff001fee37 = t439;
    *(uint8_t*)0x7fff001fee36 = t440;
    *(uint8_t*)0x7fff001fee35 = t441;
    *(uint8_t*)0x7fff001fee34 = t442;
    *(uint8_t*)0x7fff001fee33 = t443;
    *(uint8_t*)0x7fff001fee32 = t444;
    *(uint8_t*)0x7fff001fee31 = t445;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807c38c9: cmp r13, rax
    *(bytes<0>*)<sym> = 0xad7515d62006d98d;

    // 0x1807c38dc: cmp r13, rax
    *(bytes<0>*)<sym> = 0x85e0bb9b76268fa6;

    // 0x1807c38e2: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2827;

    // 0x1807c38f0: cmp r13, rax
    *(bytes<0>*)<sym> = 0x85e0bb9b76268fa5;

    // 0x1807c3901: cmp r13, rax
    *(bytes<0>*)<sym> = 0x63b61140ee84edbd;

    // 0x1807c3914: cmp r13, rax
    *(bytes<0>*)<sym> = 0x63b61140ee84edbe;

    // 0x1807c391a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2885;

    // 0x1807c392a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xad7515d62006d98e;

    // 0x1807c3933: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2915;

    // 0x1807c394e: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x1807c3952: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2941;

    // 0x1807c396e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t446;
    *(uint8_t*)0x7fff001fed8e = t447;
    *(uint8_t*)0x7fff001fed8d = t448;
    *(uint8_t*)0x7fff001fed8c = t449;
    *(uint8_t*)0x7fff001fed8b = t450;
    *(uint8_t*)0x7fff001fed8a = t451;
    *(uint8_t*)0x7fff001fed89 = t452;
    *(uint64_t*)0x7fff001fed88 = v2989;

    // 0x1807c39b9: mov ecx, edx
    *(bytes<0>*)<sym> = t453;

    // 0x1807c39e8: mov ecx, edx
    *(bytes<0>*)<sym> = t454;

    // 0x1807c3a01: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t455;
    *(uint8_t*)0x7fff001fed86 = t456;
    *(uint8_t*)0x7fff001fed85 = t457;
    *(uint8_t*)0x7fff001fed84 = t458;
    *(uint8_t*)0x7fff001fed83 = t459;
    *(uint8_t*)0x7fff001fed82 = t460;
    *(uint8_t*)0x7fff001fed81 = t461;
    *(uint64_t*)0x7fff001fed80 = v3012;

    // 0x1807c3a30: mov ecx, edx
    *(bytes<0>*)<sym> = t462;

    // 0x1807c3a4f: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t463;
    *(uint8_t*)0x7fff001fedbe = t464;
    *(uint8_t*)0x7fff001fedbd = t465;
    *(uint8_t*)0x7fff001fedbc = t466;
    *(uint8_t*)0x7fff001fedbb = t467;
    *(uint8_t*)0x7fff001fedba = t468;
    *(uint8_t*)0x7fff001fedb9 = t469;
    *(uint64_t*)0x7fff001fedb8 = v3200;

    // 0x1807c3a8e: mov ecx, edx
    *(bytes<0>*)<sym> = t470;

    // 0x1807c3aae: cmp r14, rcx
    *(bytes<0>*)<sym> = t471;

    // 0x1807c3abf: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3381;

    // 0x1807c3b04: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v3444;

    // 0x1807c3b0f: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3459;

    // 0x1807c3b1b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t472;
    *(uint8_t*)0x7fff001fedee = t473;
    *(uint8_t*)0x7fff001feded = t474;
    *(uint8_t*)0x7fff001fedec = t475;
    *(uint8_t*)0x7fff001fedeb = t476;
    *(uint8_t*)0x7fff001fedea = t477;
    *(uint8_t*)0x7fff001fede9 = t478;
    *(uint64_t*)0x7fff001fede8 = v3472;

    // 0x1807c3b24: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t479;
    *(uint8_t*)0x7fff001fed0e = t480;
    *(uint8_t*)0x7fff001fed0d = t481;
    *(uint8_t*)0x7fff001fed0c = t482;
    *(uint8_t*)0x7fff001fed0b = t483;
    *(uint8_t*)0x7fff001fed0a = t484;
    *(uint8_t*)0x7fff001fed09 = t485;
    *(uint64_t*)0x7fff001fed08 = v3485;

    // 0x1807c3b30: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x7f;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xb6;
    *(uint64_t*)0x7fff001fecb0 = v3498;

    // 0x1807c3b3c: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t486;
    *(uint8_t*)0x7fff001fed36 = t487;
    *(uint8_t*)0x7fff001fed35 = t488;
    *(uint8_t*)0x7fff001fed34 = t489;
    *(uint8_t*)0x7fff001fed33 = t490;
    *(uint8_t*)0x7fff001fed32 = t491;
    *(uint8_t*)0x7fff001fed31 = t492;
    *(uint64_t*)0x7fff001fed30 = v3511;

    // 0x1807c3b4b: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t493;
    *(uint8_t*)0x7fff001fedfe = t494;
    *(uint8_t*)0x7fff001fedfd = t495;
    *(uint8_t*)0x7fff001fedfc = t496;
    *(uint8_t*)0x7fff001fedfb = t497;
    *(uint8_t*)0x7fff001fedfa = t498;
    *(uint8_t*)0x7fff001fedf9 = t499;
    *(uint64_t*)0x7fff001fedf8 = v3524;

    // 0x1807c3b57: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t500;
    *(uint8_t*)0x7fff001fecfe = t501;
    *(uint8_t*)0x7fff001fecfd = t502;
    *(uint8_t*)0x7fff001fecfc = t503;
    *(uint8_t*)0x7fff001fecfb = t504;
    *(uint8_t*)0x7fff001fecfa = t505;
    *(uint8_t*)0x7fff001fecf9 = t506;
    *(uint64_t*)0x7fff001fecf8 = v3537;

    // 0x1807c3b66: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t507;
    *(uint8_t*)0x7fff001fecd6 = t508;
    *(uint8_t*)0x7fff001fecd5 = t509;
    *(uint8_t*)0x7fff001fecd4 = t510;
    *(uint8_t*)0x7fff001fecd3 = t511;
    *(uint8_t*)0x7fff001fecd2 = t512;
    *(uint8_t*)0x7fff001fecd1 = t513;
    *(uint64_t*)0x7fff001fecd0 = v3550;

    // 0x1807c3b75: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t514;
    *(uint8_t*)0x7fff001fecce = t515;
    *(uint8_t*)0x7fff001feccd = t516;
    *(uint8_t*)0x7fff001feccc = t517;
    *(uint8_t*)0x7fff001feccb = t518;
    *(uint8_t*)0x7fff001fecca = t519;
    *(uint8_t*)0x7fff001fecc9 = t520;
    *(uint64_t*)0x7fff001fecc8 = v3563;

    // 0x1807c3b84: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t521;
    *(uint8_t*)0x7fff001fedae = t522;
    *(uint8_t*)0x7fff001fedad = t523;
    *(uint8_t*)0x7fff001fedac = t524;
    *(uint8_t*)0x7fff001fedab = t525;
    *(uint8_t*)0x7fff001fedaa = t526;
    *(uint8_t*)0x7fff001feda9 = t527;
    *(uint64_t*)0x7fff001feda8 = v3576;

    // 0x1807c3b93: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3589;

    // 0x1807c3ba2: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3602;

    // 0x1807c3bb1: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v3615;

    // 0x1807c3bc0: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3628;

    // 0x1807c3bd5: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3643;

    // 0x1807c3cd8: mov qword ptr [r10 + rax], r9
    *(uint64_t*)0x7fff001fed60 = v3887;

    // 0x1807c3cdc: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v3899;

    // 0x1807c3d14: mov qword ptr [rdi + r10], rax
    *(uint64_t*)0x7fff001fed60 = v3899;

    // 0x1807c3d3f: mov qword ptr [rbp - 0x120], r14
    *(uint64_t*)0x7fff001fed10 = v3806;

    // 0x1807c3d56: mov qword ptr [rbp - 0x140], r10
    *(uint64_t*)0x7fff001fecf0 = v4051;

    // 0x1807c3d6c: mov qword ptr [rbp - 0x148], r9
    *(uint64_t*)0x7fff001fece8 = v4078;

    // 0x1807c3d77: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v4097;

    // 0x1807c3d96: movdqu xmmword ptr [r9 + rdi], xmm0
    *(uint128_t*)0x7fff001fed60 = 0xffffffffffffffff790323e316e713e0;

    // 0x1807c3dea: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x1807c3e1f: mov qword ptr [rbp - 0x118], r15
    *(uint64_t*)0x7fff001fed18 = v4266;

    // 0x1807c3e61: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x1807c3e6f: mov r12d, r15d
    *(bytes<0>*)<sym> = t528;

    // 0x1807c3e72: and r12d, r10d
    *(bytes<0>*)<sym> = t529;

    // 0x1807c3e7b: mov r9d, r15d
    *(bytes<0>*)<sym> = t528;

    // 0x1807c3e7e: and r9d, r13d
    *(bytes<0>*)<sym> = t530;

    // 0x1807c3e8c: lea r9d, [rsi + r9*2]
    *(bytes<0>*)<sym> = t531;

    // 0x1807c3e90: add r13d, r15d
    *(bytes<0>*)<sym> = t532;

    // 0x1807c3e93: and r13d, r10d
    *(bytes<0>*)<sym> = t533;

    // 0x1807c3e96: neg r9d
    *(bytes<0>*)<sym> = t534;

    // 0x1807c3e99: add r9d, r15d
    *(bytes<0>*)<sym> = t535;

    // 0x1807c3e9c: add r9d, 0x6ecbb4
    *(bytes<0>*)<sym> = t536;

    // 0x1807c3ea3: and r9d, r10d
    *(bytes<0>*)<sym> = t537;

    // 0x1807c3ead: mov ebx, r11d
    *(bytes<0>*)<sym> = t538;

    // 0x1807c3eb0: and ebx, r10d
    *(bytes<0>*)<sym> = t539;

    // 0x1807c3ebd: and r14d, 0x2b016a
    *(bytes<0>*)<sym> = t540;

    // 0x1807c3ec7: cmp r9d, r13d
    *(bytes<0>*)<sym> = t541;

    // 0x1807c3ece: cmp r13d, r12d
    *(bytes<0>*)<sym> = t542;

    // 0x1807c3ed1: adc r11d, 0x11580b5
    *(bytes<0>*)<sym> = t543;

    // 0x1807c3ee2: mov qword ptr [r12 + rdi], r8
    *(uint64_t*)0x7fff001fed60 = v4201;

    // 0x1807c3ee9: sub edi, r14d
    *(bytes<0>*)<sym> = t544;

    // 0x1807c3eec: sub edi, r15d
    *(bytes<0>*)<sym> = t545;

    // 0x1807c3ef9: and r8d, r10d
    *(bytes<0>*)<sym> = t546;

    // 0x1807c3efc: and r11d, r10d
    *(bytes<0>*)<sym> = t547;

    // 0x1807c3f0d: and r10d, 0x1a9f
    *(bytes<0>*)<sym> = t548;

    // 0x1807c3f17: or r14d, r15d
    *(bytes<0>*)<sym> = t549;

    // 0x1807c3f1e: and r12d, r15d
    *(bytes<0>*)<sym> = t550;

    // 0x1807c3f24: cmp r8d, r11d
    *(bytes<0>*)<sym> = t551;

    // 0x1807c3f2b: or r14d, r12d
    *(bytes<0>*)<sym> = t552;

    // 0x1807c3f2e: add r14d, r10d
    *(bytes<0>*)<sym> = t553;

    // 0x1807c3f31: cmp r11d, ebx
    *(bytes<0>*)<sym> = t554;

    // 0x1807c3f38: sub edi, r14d
    *(bytes<0>*)<sym> = t555;

    // 0x1807c3f48: add edi, 0x2d4f
    *(bytes<0>*)<sym> = t556;

    // 0x1807c3f55: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t557;
    *(uint8_t*)0x7fff001fed26 = t558;
    *(uint8_t*)0x7fff001fed25 = t559;
    *(uint8_t*)0x7fff001fed24 = t560;
    *(uint8_t*)0x7fff001fed23 = t561;
    *(uint8_t*)0x7fff001fed22 = t562;
    *(uint8_t*)0x7fff001fed21 = t563;
    *(uint64_t*)0x7fff001fed20 = v4758;

    // 0x1807c3fc9: cmp rbx, r9
    *(bytes<0>*)<sym> = v4856;

    // 0x1807c3fda: mov qword ptr [r9 + rdx], rdi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v4792;

    // 0x1807c3ff0: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v4932;

    // 0x1807c4023: cmp esi, edi
    *(bytes<0>*)<sym> = 0xe3840;

    // 0x1807c402a: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x71c20;

    // 0x1807c4175: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x8274c2dbb82731b3;

    // 0x1807c41ad: mov ecx, esi
    *(bytes<0>*)<sym> = t564;

    // 0x1807c41b4: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5521;

    // 0x1807c41e5: mov ecx, esi
    *(bytes<0>*)<sym> = t565;

    // 0x1807c41fe: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5616;

    // 0x1807c4223: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = t566;
    *(uint8_t*)0x7fff001fee2c = t566;

    // 0x1807c424d: mov ecx, esi
    *(bytes<0>*)<sym> = t567;

    // 0x1807c4269: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t568;
    *(uint8_t*)0x7fff001fee2d = t568;

    // 0x1807c4296: mov ecx, esi
    *(bytes<0>*)<sym> = t569;

    // 0x1807c42b4: cmp r12, rcx
    *(bytes<0>*)<sym> = t570;

    // 0x1807c42bd: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t571;
    *(uint8_t*)0x7fff001fee2e = t571;

    // 0x1807c42e1: mov ecx, esi
    *(bytes<0>*)<sym> = t572;

    // 0x1807c42ed: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v5895;

    // 0x1807c42fb: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t573;
    *(uint8_t*)0x7fff001fed2e = t574;
    *(uint8_t*)0x7fff001fed2d = t575;
    *(uint8_t*)0x7fff001fed2c = t576;
    *(uint8_t*)0x7fff001fed2b = t577;
    *(uint8_t*)0x7fff001fed2a = t578;
    *(uint8_t*)0x7fff001fed29 = t579;
    *(uint64_t*)0x7fff001fed28 = v5924;

    // 0x1807c434f: mov ecx, esi
    *(bytes<0>*)<sym> = t580;

    // 0x1807c435b: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v6040;

    // 0x1807c438c: mov ecx, esi
    *(bytes<0>*)<sym> = t581;

    // 0x1807c43b1: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v6147;

    // 0x1807c43bc: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v6160;

    // 0x1807c43f9: mov ecx, esi
    *(bytes<0>*)<sym> = t582;

    // 0x1807c4447: mov dword ptr [rcx + r11], r15d
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1807c4452: mov ecx, esi
    *(bytes<0>*)<sym> = t583;

    // 0x1807c4474: cmp r11, rcx
    *(bytes<0>*)<sym> = t584;

    // 0x1807c447b: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6378;

    // 0x1807c4493: mov r14d, eax
    *(bytes<0>*)<sym> = t585;

    // 0x1807c44d2: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v6493;

    // 0x1807c44dc: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t586;
    *(uint8_t*)0x7fff001fed56 = t587;
    *(uint8_t*)0x7fff001fed55 = t588;
    *(uint8_t*)0x7fff001fed54 = t589;
    *(uint8_t*)0x7fff001fed53 = t590;
    *(uint8_t*)0x7fff001fed52 = t591;
    *(uint8_t*)0x7fff001fed51 = t592;
    *(uint64_t*)0x7fff001fed50 = v6508;

    // 0x1807c44fe: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6552;

    // 0x1807c4502: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v6546;

    // 0x1807c4506: movzx edx, r14b
    *(bytes<0>*)<sym> = t593;
    *(bytes<0>*)<sym> = t594;

    // 0x1807c450a: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t595;
    *(uint8_t*)0x7fff001fedce = t596;
    *(uint8_t*)0x7fff001fedcd = t597;
    *(uint8_t*)0x7fff001fedcc = t598;
    *(uint8_t*)0x7fff001fedcb = t599;
    *(uint8_t*)0x7fff001fedca = t600;
    *(uint8_t*)0x7fff001fedc9 = t601;
    *(uint64_t*)0x7fff001fedc8 = v6583;

    // 0x1807c4511: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t602;
    *(uint8_t*)0x7fff001fed4e = t603;
    *(uint8_t*)0x7fff001fed4d = t604;
    *(uint8_t*)0x7fff001fed4c = t605;
    *(uint8_t*)0x7fff001fed4b = t599;
    *(uint8_t*)0x7fff001fed4a = t600;
    *(uint8_t*)0x7fff001fed49 = t601;
    *(uint64_t*)0x7fff001fed48 = v6596;

    // 0x1807c451f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t606;
    *(uint8_t*)0x7fff001fedfe = t607;
    *(uint8_t*)0x7fff001fedfd = t608;
    *(uint8_t*)0x7fff001fedfc = t609;
    *(uint8_t*)0x7fff001fedfb = t610;
    *(uint8_t*)0x7fff001fedfa = t611;
    *(uint8_t*)0x7fff001fedf9 = t612;
    *(uint64_t*)0x7fff001fedf8 = v6618;

    // 0x1807c452a: mov ecx, esi
    *(bytes<0>*)<sym> = t613;

    // 0x1807c453a: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6660;

    // 0x1807c4548: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t614;
    *(uint8_t*)0x7fff001fedc6 = t615;
    *(uint8_t*)0x7fff001fedc5 = t616;
    *(uint8_t*)0x7fff001fedc4 = t617;
    *(uint8_t*)0x7fff001fedc3 = t618;
    *(uint8_t*)0x7fff001fedc2 = t619;
    *(uint8_t*)0x7fff001fedc1 = t620;
    *(uint64_t*)0x7fff001fedc0 = v6689;

    // 0x1807c458b: mov ecx, edx
    *(bytes<0>*)<sym> = t621;

    // 0x1807c45a8: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t622;
    *(uint8_t*)0x7fff001fedb6 = t623;
    *(uint8_t*)0x7fff001fedb5 = t624;
    *(uint8_t*)0x7fff001fedb4 = t625;
    *(uint8_t*)0x7fff001fedb3 = t626;
    *(uint8_t*)0x7fff001fedb2 = t627;
    *(uint8_t*)0x7fff001fedb1 = t628;
    *(uint64_t*)0x7fff001fedb0 = v6795;

    // 0x1807c4605: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v6915;

    // 0x1807c46a0: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v7059;

    // 0x1807c46be: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v7098;

    // 0x1807c46cc: mov qword ptr [rdx], rsi
    *(uint64_t*)0x7fff001fee40 = v6923;

    // 0x1807c46d8: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v7144;

    // 0x1807c46f6: mov qword ptr [rdx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t629;
    *(uint8_t*)0x7fff001fee4e = t630;
    *(uint8_t*)0x7fff001fee4d = t631;
    *(uint8_t*)0x7fff001fee4c = t632;
    *(uint8_t*)0x7fff001fee4b = t633;
    *(uint8_t*)0x7fff001fee4a = t634;
    *(uint8_t*)0x7fff001fee49 = t635;
    *(uint64_t*)0x7fff001fee48 = v6948;

    // 0x1807c47a7: mov qword ptr [rdi + 0x38], rax
    *(uint64_t*)0x7fff001fee78 = v7436;

    // 0x1807c47fc: mov qword ptr [rdi + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t636;
    *(uint8_t*)0x7fff001feebe = t637;
    *(uint8_t*)0x7fff001feebd = t638;
    *(uint8_t*)0x7fff001feebc = t639;
    *(uint8_t*)0x7fff001feebb = t640;
    *(uint8_t*)0x7fff001feeba = t641;
    *(uint8_t*)0x7fff001feeb9 = t642;
    *(uint64_t*)0x7fff001feeb8 = v7549;

    // 0x1807c4850: mov qword ptr [rdi + 0x80], rdx
    *(uint64_t*)0x7fff001feec0 = v7661;

    // 0x1807c485e: mov qword ptr [rdi + 0x88], rax
    *(uint64_t*)0x7fff001feec8 = v7682;

    // 0x1807c4869: mov qword ptr [rdi + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t643;
    *(uint8_t*)0x7fff001feee6 = t644;
    *(uint8_t*)0x7fff001feee5 = t645;
    *(uint8_t*)0x7fff001feee4 = t646;
    *(uint8_t*)0x7fff001feee3 = t647;
    *(uint8_t*)0x7fff001feee2 = t648;
    *(uint8_t*)0x7fff001feee1 = t649;
    *(uint64_t*)0x7fff001feee0 = v7695;

    // 0x1807c4870: mov qword ptr [rdi + 0xb8], r11
    *(uint8_t*)0x7fff001feeff = t650;
    *(uint8_t*)0x7fff001feefe = t651;
    *(uint8_t*)0x7fff001feefd = t652;
    *(uint8_t*)0x7fff001feefc = t653;
    *(uint8_t*)0x7fff001feefb = t654;
    *(uint8_t*)0x7fff001feefa = t655;
    *(uint8_t*)0x7fff001feef9 = t656;
    *(uint64_t*)0x7fff001feef8 = v7586;

    // 0x1807c4897: mov qword ptr [rdi + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = t657;
    *(uint8_t*)0x7fff001fef06 = t658;
    *(uint8_t*)0x7fff001fef05 = t659;
    *(uint8_t*)0x7fff001fef04 = t660;
    *(uint8_t*)0x7fff001fef03 = t661;
    *(uint8_t*)0x7fff001fef02 = t662;
    *(uint8_t*)0x7fff001fef01 = t663;
    *(uint64_t*)0x7fff001fef00 = v7738;

    // 0x1807c4902: mov qword ptr [r12 + 0xc8], rax
    *(uint64_t*)0x7fff001fef08 = v7867;

    // 0x1807c493c: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t664;
    *(uint8_t*)0x7fff001fef36 = t665;
    *(uint8_t*)0x7fff001fef35 = t666;
    *(uint8_t*)0x7fff001fef34 = t667;
    *(uint8_t*)0x7fff001fef33 = t668;
    *(uint8_t*)0x7fff001fef32 = t669;
    *(uint8_t*)0x7fff001fef31 = t670;
    *(uint64_t*)0x7fff001fef30 = v7922;

    // 0x1807c497e: mov qword ptr [r12 + 0x120], r15
    *(uint64_t*)0x7fff001fef60 = v8007;

    // 0x1807c4a1b: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v8184;

    // 0x1807c4a72: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t671;
    *(uint8_t*)0x7fff001fefce = t672;
    *(uint8_t*)0x7fff001fefcd = t673;
    *(uint8_t*)0x7fff001fefcc = t674;
    *(uint8_t*)0x7fff001fefcb = t675;
    *(uint8_t*)0x7fff001fefca = t676;
    *(uint8_t*)0x7fff001fefc9 = t677;
    *(uint64_t*)0x7fff001fefc8 = v8268;

    // 0x1807c4a7a: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t678;
    *(uint8_t*)0x7fff001fefc6 = t679;
    *(uint8_t*)0x7fff001fefc5 = t680;
    *(uint8_t*)0x7fff001fefc4 = t681;
    *(uint8_t*)0x7fff001fefc3 = t682;
    *(uint8_t*)0x7fff001fefc2 = t683;
    *(uint8_t*)0x7fff001fefc1 = t684;
    *(uint64_t*)0x7fff001fefc0 = v8260;

    // 0x1807c4ae4: mov ebx, edi
    *(bytes<0>*)<sym> = t685;

    // 0x1807c4aff: movzx r9d, bl
    *(bytes<0>*)<sym> = t686;
    *(bytes<0>*)<sym> = t687;

    // 0x1807c4b72: mov qword ptr [r12 + 0x190], r8
    *(uint64_t*)0x7fff001fefd0 = v8527;

    // 0x1807c4bf6: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v8668;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t688;

    // 0x1800117e0: push r15
    *(uint8_t*)0x7fff001feff7 = t689;
    *(uint8_t*)0x7fff001feff6 = t690;
    *(uint8_t*)0x7fff001feff5 = t691;
    *(uint8_t*)0x7fff001feff4 = t692;
    *(uint8_t*)0x7fff001feff3 = t693;
    *(uint8_t*)0x7fff001feff2 = t694;
    *(uint8_t*)0x7fff001feff1 = t695;
    *(uint64_t*)0x7fff001feff0 = v8881;

    // 0x1800117e2: push r14
    *(uint8_t*)0x7fff001fefef = t696;
    *(uint8_t*)0x7fff001fefee = t697;
    *(uint8_t*)0x7fff001fefed = t698;
    *(uint8_t*)0x7fff001fefec = t699;
    *(uint8_t*)0x7fff001fefeb = t700;
    *(uint8_t*)0x7fff001fefea = t701;
    *(uint8_t*)0x7fff001fefe9 = t702;
    *(uint64_t*)0x7fff001fefe8 = v8885;

    // 0x1800117e4: push r12
    *(uint64_t*)0x7fff001fefe0 = v8895;

    // 0x1800117e6: push rsi
    *(uint64_t*)0x7fff001fefd8 = v8901;

    // 0x1800117e7: push rdi
    *(uint8_t*)0x7fff001fefd7 = t703;
    *(uint8_t*)0x7fff001fefd6 = t704;
    *(uint8_t*)0x7fff001fefd5 = t705;
    *(uint8_t*)0x7fff001fefd4 = t706;
    *(uint8_t*)0x7fff001fefd3 = t707;
    *(uint8_t*)0x7fff001fefd2 = t708;
    *(uint8_t*)0x7fff001fefd1 = t709;
    *(uint64_t*)0x7fff001fefd0 = v8859;

    // 0x1800117e8: push rbx
    *(uint8_t*)0x7fff001fefcf = t710;
    *(uint8_t*)0x7fff001fefce = t711;
    *(uint8_t*)0x7fff001fefcd = t712;
    *(uint8_t*)0x7fff001fefcc = t713;
    *(uint8_t*)0x7fff001fefcb = t714;
    *(uint8_t*)0x7fff001fefca = t715;
    *(uint8_t*)0x7fff001fefc9 = t716;
    *(uint64_t*)0x7fff001fefc8 = v8893;

    // 0x180011874: cmp rsi, r11
    *(bytes<0>*)<sym> = 0x2e48bbe28f5e03db;

    // 0x180011879: mov qword ptr [rbx + 0x10], rsi
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint64_t*)0x7fff001ff180 = v9018;

    // 0x180011884: mov qword ptr [rbx + 0x18], rcx
    *(uint8_t*)0x7fff001ff18f = 0xf5;
    *(uint8_t*)0x7fff001ff18e = 0xfc;
    *(uint8_t*)0x7fff001ff18d = 0xf7;
    *(uint8_t*)0x7fff001ff18c = 0x3d;
    *(uint8_t*)0x7fff001ff18b = 0xcf;
    *(uint8_t*)0x7fff001ff18a = 0x12;
    *(uint8_t*)0x7fff001ff189 = 0xff;
    *(uint64_t*)0x7fff001ff188 = v9138;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x1800118a3: mov word ptr [rbx + rsi*2], 0
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint8_t*)0x7fff001ff170 = 0x0;
    *(uint16_t*)0x7fff001ff170 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t717;
    *(uint8_t*)0x7fff001fee4e = t718;
    *(uint8_t*)0x7fff001fee4d = t719;
    *(uint8_t*)0x7fff001fee4c = t720;
    *(uint8_t*)0x7fff001fee4b = t721;
    *(uint8_t*)0x7fff001fee4a = t722;
    *(uint8_t*)0x7fff001fee49 = t723;
    *(uint64_t*)0x7fff001fee48 = v9238;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v9194;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9304;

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
    *(uint64_t*)0x7fff001fee78 = v9171;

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
    *(uint64_t*)0x7fff001fee28 = v9318;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t724;
    *(uint8_t*)0x7fff001fee26 = t725;
    *(uint8_t*)0x7fff001fee25 = t726;
    *(uint8_t*)0x7fff001fee24 = t727;
    *(uint8_t*)0x7fff001fee23 = t728;
    *(uint8_t*)0x7fff001fee22 = t729;
    *(uint8_t*)0x7fff001fee21 = t730;
    *(uint64_t*)0x7fff001fee20 = v9235;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v9429;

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
    *(uint64_t*)0x7fff001feeb8 = v9178;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t731;
    *(uint8_t*)0x7fff001feec6 = t732;
    *(uint8_t*)0x7fff001feec5 = t733;
    *(uint8_t*)0x7fff001feec4 = t734;
    *(uint8_t*)0x7fff001feec3 = t735;
    *(uint8_t*)0x7fff001feec2 = t736;
    *(uint8_t*)0x7fff001feec1 = t737;
    *(uint64_t*)0x7fff001feec0 = v9180;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = v9107;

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
    *(uint8_t*)0x7fff001feee7 = t738;
    *(uint8_t*)0x7fff001feee6 = t739;
    *(uint8_t*)0x7fff001feee5 = t740;
    *(uint8_t*)0x7fff001feee4 = t741;
    *(uint8_t*)0x7fff001feee3 = t742;
    *(uint8_t*)0x7fff001feee2 = t743;
    *(uint8_t*)0x7fff001feee1 = t744;
    *(uint64_t*)0x7fff001feee0 = v9250;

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
    *(uint8_t*)0x7fff001feeff = t745;
    *(uint8_t*)0x7fff001feefe = t746;
    *(uint8_t*)0x7fff001feefd = t747;
    *(uint8_t*)0x7fff001feefc = t748;
    *(uint8_t*)0x7fff001feefb = t749;
    *(uint8_t*)0x7fff001feefa = t750;
    *(uint8_t*)0x7fff001feef9 = t751;
    *(uint64_t*)0x7fff001feef8 = v9247;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v9445;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v9593;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v9210;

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
    *(uint8_t*)0x7fff001fef37 = t752;
    *(uint8_t*)0x7fff001fef36 = t753;
    *(uint8_t*)0x7fff001fef35 = t754;
    *(uint8_t*)0x7fff001fef34 = t755;
    *(uint8_t*)0x7fff001fef33 = t756;
    *(uint8_t*)0x7fff001fef32 = t757;
    *(uint8_t*)0x7fff001fef31 = t758;
    *(uint64_t*)0x7fff001fef30 = v9442;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9244;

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
    *(uint64_t*)0x7fff001fef60 = v9241;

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
    *(uint8_t*)0x7fff001fef7f = t759;
    *(uint8_t*)0x7fff001fef7e = t760;
    *(uint8_t*)0x7fff001fef7d = t761;
    *(uint8_t*)0x7fff001fef7c = t762;
    *(uint8_t*)0x7fff001fef7b = t763;
    *(uint8_t*)0x7fff001fef7a = t764;
    *(uint8_t*)0x7fff001fef79 = t765;
    *(uint64_t*)0x7fff001fef78 = v8905;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint64_t*)0x7fff001fefb0 = v9606;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t766;
    *(uint8_t*)0x7fff001fefbe = t767;
    *(uint8_t*)0x7fff001fefbd = t768;
    *(uint8_t*)0x7fff001fefbc = t769;
    *(uint8_t*)0x7fff001fefbb = t770;
    *(uint8_t*)0x7fff001fefba = t771;
    *(uint8_t*)0x7fff001fefb9 = t772;
    *(uint64_t*)0x7fff001fefb8 = v8915;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = v8277;
    *(uint8_t*)0x7fff001fefce = v8278;
    *(uint8_t*)0x7fff001fefcd = v8279;
    *(uint8_t*)0x7fff001fefcc = v8280;
    *(uint8_t*)0x7fff001fefcb = v8281;
    *(uint8_t*)0x7fff001fefca = v8282;
    *(uint8_t*)0x7fff001fefc9 = v8283;
    *(uint8_t*)0x7fff001fefc7 = v8288;
    *(uint8_t*)0x7fff001fefc6 = v8289;
    *(uint8_t*)0x7fff001fefc5 = v8290;
    *(uint8_t*)0x7fff001fefc4 = v8291;
    *(uint8_t*)0x7fff001fefc3 = v8292;
    *(uint8_t*)0x7fff001fefc2 = v8293;
    *(uint8_t*)0x7fff001fefc1 = v8294;
    *(uint128_t*)0x7fff001fefc0 = v8917;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v9196;

    // 0x1803f45ec: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9872;

    // 0x1809fd897: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9905;

    // 0x1809fd8a8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9926;

    // 0x1811b3baa: push rbp
    *(uint8_t*)0x7fff001fee37 = t766;
    *(uint8_t*)0x7fff001fee36 = t767;
    *(uint8_t*)0x7fff001fee35 = t768;
    *(uint8_t*)0x7fff001fee34 = t769;
    *(uint8_t*)0x7fff001fee33 = t770;
    *(uint8_t*)0x7fff001fee32 = t771;
    *(uint8_t*)0x7fff001fee31 = t772;
    *(uint64_t*)0x7fff001fee30 = v8915;

    // 0x1811b3bba: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x7f;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xb6;
    *(uint64_t*)0x7fff001fecc8 = v9987;

    // 0x1811b3bd4: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v9868;

    // 0x1811b3bf1: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc427e8d5213034cc;

    // 0x1811b3c06: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf0ab18d4a0d5670e;

    // 0x1811b3c0f: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10064;

    // 0x1811b3c20: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf0ab18d4a0d5670d;

    // 0x1811b3c26: mov byte ptr [rbp - 7], al
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x1811b3c2f: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10045;

    // 0x1811b3c8a: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v10000;

    // 0x1811b3caa: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xb594787f7be8850;

    // 0x1811b3cb1: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10255;

    // 0x1811b3cec: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x6c;
    *(uint8_t*)0x7fff001fee1e = 0x5;
    *(uint8_t*)0x7fff001fee1d = 0xfa;
    *(uint8_t*)0x7fff001fee1c = 0x79;
    *(uint8_t*)0x7fff001fee1b = 0xd;
    *(uint8_t*)0x7fff001fee1a = 0xef;
    *(uint8_t*)0x7fff001fee19 = 0xa1;
    *(uint64_t*)0x7fff001fee18 = v10002;

    // 0x1811b3dd1: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf1;
    *(uint64_t*)0x7fff001fed68 = v10377;

    // 0x1811b3e1a: mov qword ptr [rbp - 0x160], r15
    *(uint8_t*)0x7fff001fecd7 = 0xf3;
    *(uint8_t*)0x7fff001fecd6 = 0x9;
    *(uint8_t*)0x7fff001fecd5 = 0x9;
    *(uint8_t*)0x7fff001fecd4 = 0x79;
    *(uint8_t*)0x7fff001fecd3 = 0x9b;
    *(uint8_t*)0x7fff001fecd2 = 0x6b;
    *(uint8_t*)0x7fff001fecd1 = 0x67;
    *(uint64_t*)0x7fff001fecd0 = v10689;

    // 0x1811b3e3b: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x1e;
    *(uint8_t*)0x7fff001fed66 = 0x70;
    *(uint8_t*)0x7fff001fed65 = 0x92;
    *(uint8_t*)0x7fff001fed64 = 0x2;
    *(uint8_t*)0x7fff001fed63 = 0x9a;
    *(uint8_t*)0x7fff001fed62 = 0x44;
    *(uint8_t*)0x7fff001fed61 = 0xb;
    *(uint64_t*)0x7fff001fed60 = v10733;

    // 0x1811b3e46: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v10746;

    // 0x1811b3e4e: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf1;
    *(uint64_t*)0x7fff001fed40 = v10759;

    // 0x1811b3e5c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t773;
    *(uint8_t*)0x7fff001fed8e = t774;
    *(uint8_t*)0x7fff001fed8d = t775;
    *(uint8_t*)0x7fff001fed8c = t776;
    *(uint8_t*)0x7fff001fed8b = t777;
    *(uint8_t*)0x7fff001fed8a = t778;
    *(uint8_t*)0x7fff001fed89 = t779;
    *(uint64_t*)0x7fff001fed88 = v10772;

    // 0x1811b3e6a: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xd1;
    *(uint8_t*)0x7fff001fed1e = 0xb7;
    *(uint8_t*)0x7fff001fed1d = 0x44;
    *(uint8_t*)0x7fff001fed1c = 0x1d;
    *(uint8_t*)0x7fff001fed1b = 0x70;
    *(uint8_t*)0x7fff001fed1a = 0xa1;
    *(uint8_t*)0x7fff001fed19 = 0xfc;
    *(uint64_t*)0x7fff001fed18 = v10785;

    // 0x1811b3e78: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x80;
    *(uint8_t*)0x7fff001fedaa = 0x29;
    *(uint8_t*)0x7fff001feda9 = 0x1f;
    *(uint64_t*)0x7fff001feda8 = v10798;

    // 0x1811b3e86: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t780;
    *(uint8_t*)0x7fff001fed4e = t781;
    *(uint8_t*)0x7fff001fed4d = t782;
    *(uint8_t*)0x7fff001fed4c = t783;
    *(uint8_t*)0x7fff001fed4b = t784;
    *(uint8_t*)0x7fff001fed4a = t785;
    *(uint8_t*)0x7fff001fed49 = t786;
    *(uint64_t*)0x7fff001fed48 = v10811;

    // 0x1811b3e94: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10824;

    // 0x1811b3ea2: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10837;

    // 0x1811b3eb0: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf1;
    *(uint64_t*)0x7fff001fed70 = v10850;

    // 0x1811b3ebe: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t787;
    *(uint8_t*)0x7fff001fece6 = t788;
    *(uint8_t*)0x7fff001fece5 = t789;
    *(uint8_t*)0x7fff001fece4 = t790;
    *(uint8_t*)0x7fff001fece3 = t791;
    *(uint8_t*)0x7fff001fece2 = t792;
    *(uint8_t*)0x7fff001fece1 = t793;
    *(uint64_t*)0x7fff001fece0 = v10863;

    // 0x1811b3ecc: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t794;
    *(uint8_t*)0x7fff001fecee = t795;
    *(uint8_t*)0x7fff001feced = t796;
    *(uint8_t*)0x7fff001fecec = t797;
    *(uint8_t*)0x7fff001feceb = t798;
    *(uint8_t*)0x7fff001fecea = t799;
    *(uint8_t*)0x7fff001fece9 = t800;
    *(uint64_t*)0x7fff001fece8 = v10876;

    // 0x1811b3eda: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x80;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v10889;

    // 0x1811b3eef: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v10904;

    // 0x1811b3f1d: mov qword ptr [rax + r8], r14
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v10904;

    // 0x1811b3f43: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xf88a6409dafa90fa;

    // 0x1811b3faf: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11108;

    // 0x1811b3ff1: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11191;

    // 0x1811b4006: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb798e8ac1419b4d4;

    // 0x1811b400c: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1811b4050: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd72ff50b70930957;

    // 0x1811b4059: mov dword ptr [rbp - 0x78], edx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1811b4069: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v11233;

    // 0x1811b40a7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x664e275f94b4ff18;

    // 0x1811b40b0: mov dword ptr [rbp - 0x74], edx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x1811b40e2: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xb;
    *(uint8_t*)0x7fff001fecf6 = 0xca;
    *(uint8_t*)0x7fff001fecf5 = 0xef;
    *(uint8_t*)0x7fff001fecf4 = 0x4b;
    *(uint8_t*)0x7fff001fecf3 = 0xe5;
    *(uint8_t*)0x7fff001fecf2 = 0x5d;
    *(uint8_t*)0x7fff001fecf1 = 0xec;
    *(uint64_t*)0x7fff001fecf0 = v11491;

    // 0x1811b413a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11586;

    // 0x1811b416d: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v11654;

    // 0x1811b41a7: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11734;

    // 0x1811b41c4: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x8f;
    *(uint8_t*)0x7fff001fed26 = 0x80;
    *(uint8_t*)0x7fff001fed25 = 0x2a;
    *(uint8_t*)0x7fff001fed24 = 0x39;
    *(uint8_t*)0x7fff001fed23 = 0xe7;
    *(uint8_t*)0x7fff001fed22 = 0xf9;
    *(uint8_t*)0x7fff001fed21 = 0x3c;
    *(uint64_t*)0x7fff001fed20 = v11769;

    // 0x1811b41d0: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1811b4212: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x21;
    *(uint8_t*)0x7fff001fed2e = 0x31;
    *(uint8_t*)0x7fff001fed2d = 0x23;
    *(uint8_t*)0x7fff001fed2c = 0x22;
    *(uint8_t*)0x7fff001fed2b = 0x8;
    *(uint8_t*)0x7fff001fed2a = 0x48;
    *(uint8_t*)0x7fff001fed29 = 0xed;
    *(uint64_t*)0x7fff001fed28 = v11862;

    // 0x1811b421d: mov byte ptr [rbp - 5], r14b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1811b426b: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x28;
    *(uint8_t*)0x7fff001fed3e = 0x6b;
    *(uint8_t*)0x7fff001fed3d = 0x5e;
    *(uint8_t*)0x7fff001fed3c = 0xbb;
    *(uint8_t*)0x7fff001fed3b = 0x9f;
    *(uint8_t*)0x7fff001fed3a = 0x1;
    *(uint8_t*)0x7fff001fed39 = 0xa2;
    *(uint64_t*)0x7fff001fed38 = v11973;

    // 0x1811b4275: mov dword ptr [rbp - 0x1c], ecx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x1811b42a7: movzx eax, byte ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t801;

    // 0x1811b42e0: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0xf4;
    *(uint8_t*)0x7fff001fed16 = 0xa1;
    *(uint8_t*)0x7fff001fed15 = 0xd6;
    *(uint8_t*)0x7fff001fed14 = 0x73;
    *(uint8_t*)0x7fff001fed13 = 0x5d;
    *(uint8_t*)0x7fff001fed12 = 0x69;
    *(uint8_t*)0x7fff001fed11 = 0xae;
    *(uint64_t*)0x7fff001fed10 = v12105;

    // 0x1811b42ee: mov ecx, eax
    *(bytes<0>*)<sym> = t802;

    // 0x1811b4300: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v11751;

    // 0x1811b433b: mov ecx, eax
    *(bytes<0>*)<sym> = t803;

    // 0x1811b435b: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t804;
    *(uint8_t*)0x7fff001fed96 = t805;
    *(uint8_t*)0x7fff001fed95 = t806;
    *(uint8_t*)0x7fff001fed94 = t807;
    *(uint8_t*)0x7fff001fed93 = t808;
    *(uint8_t*)0x7fff001fed92 = t809;
    *(uint8_t*)0x7fff001fed91 = t810;
    *(uint64_t*)0x7fff001fed90 = v12062;

    // 0x1811b437c: mov ecx, eax
    *(bytes<0>*)<sym> = t811;

    // 0x1811b43ac: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12355;

    // 0x1811b43cb: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v12392;

    // 0x1811b43df: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12421;

    // 0x1811b440f: mov ecx, eax
    *(bytes<0>*)<sym> = t812;

    // 0x1811b4428: cmp rbx, rax
    *(bytes<0>*)<sym> = t813;

    // 0x1811b44a9: cmp r8, rax
    *(bytes<0>*)<sym> = 0x270511a6e50dffa0;

    // 0x1811b44b0: mov byte ptr [rbp - 3], r12b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1811b44f4: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xbb3da81e015c38c7;

    // 0x1811b44fa: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1811b4517: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = 0xfe;

    // 0x1811b4543: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xa95b39141bedf788;

    // 0x1811b4549: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1811b4574: mov ecx, eax
    *(bytes<0>*)<sym> = t814;

    // 0x1811b4583: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t815;
    *(uint8_t*)0x7fff001fed36 = t816;
    *(uint8_t*)0x7fff001fed35 = t817;
    *(uint8_t*)0x7fff001fed34 = t818;
    *(uint8_t*)0x7fff001fed33 = t819;
    *(uint8_t*)0x7fff001fed32 = t820;
    *(uint8_t*)0x7fff001fed31 = t821;
    *(uint64_t*)0x7fff001fed30 = v12896;

    // 0x1811b45c1: mov dword ptr [rbp - 0x6c], edx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x1811b45da: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0xc6;
    *(uint8_t*)0x7fff001fedf6 = 0xe7;
    *(uint8_t*)0x7fff001fedf5 = 0x93;
    *(uint8_t*)0x7fff001fedf4 = 0x7d;
    *(uint8_t*)0x7fff001fedf3 = 0x1b;
    *(uint8_t*)0x7fff001fedf2 = 0xc8;
    *(uint8_t*)0x7fff001fedf1 = 0x96;
    *(uint64_t*)0x7fff001fedf0 = v13015;

    // 0x1811b45fa: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v13052;

    // 0x1811b4613: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13080;

    // 0x1811b4666: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12994;

    // 0x1811b466d: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v13197;

    // 0x1811b4701: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v13371;

    // 0x1811b47b7: and edx, ebx
    *(bytes<0>*)<sym> = t822;

    // 0x1811b47be: mov ecx, esi
    *(bytes<0>*)<sym> = t823;

    // 0x1811b47c0: or ecx, eax
    *(bytes<0>*)<sym> = t824;

    // 0x1811b47c2: add eax, esi
    *(bytes<0>*)<sym> = t825;

    // 0x1811b47c4: and eax, ebx
    *(bytes<0>*)<sym> = t826;

    // 0x1811b47c6: neg ecx
    *(bytes<0>*)<sym> = t827;

    // 0x1811b47c8: lea r8d, [rsi + rcx]
    *(bytes<0>*)<sym> = t828;

    // 0x1811b47cc: add r8d, 0xff
    *(bytes<0>*)<sym> = t829;

    // 0x1811b47d3: and r8d, ebx
    *(bytes<0>*)<sym> = t830;

    // 0x1811b47d8: cmp edx, eax
    *(bytes<0>*)<sym> = t831;

    // 0x1811b47df: cmp r8d, eax
    *(bytes<0>*)<sym> = t832;

    // 0x1811b47e6: mov eax, ecx
    *(bytes<0>*)<sym> = t833;

    // 0x1811b47e8: sub eax, edi
    *(bytes<0>*)<sym> = t834;

    // 0x1811b47f3: and edx, ebx
    *(bytes<0>*)<sym> = t835;

    // 0x1811b47f9: mov eax, esi
    *(bytes<0>*)<sym> = t836;

    // 0x1811b47fb: and eax, ebx
    *(bytes<0>*)<sym> = t837;

    // 0x1811b47fd: add ecx, esi
    *(bytes<0>*)<sym> = t838;

    // 0x1811b47ff: and ecx, ebx
    *(bytes<0>*)<sym> = t839;

    // 0x1811b4803: cmp edx, ecx
    *(bytes<0>*)<sym> = t840;

    // 0x1811b4808: add esi, edi
    *(bytes<0>*)<sym> = t841;

    // 0x1811b480a: neg esi
    *(bytes<0>*)<sym> = t842;

    // 0x1811b480e: test esi, 0x3fffff
    *(bytes<0>*)<sym> = t843;

    // 0x1811b4817: and edx, edi
    *(bytes<0>*)<sym> = t844;

    // 0x1811b4819: or edx, ebx
    *(bytes<0>*)<sym> = t845;

    // 0x1811b481b: cmp ecx, eax
    *(bytes<0>*)<sym> = t846;

    // 0x1811b481d: sbb edx, 0
    *(bytes<0>*)<sym> = t847;

    // 0x1811b482d: neg edx
    *(bytes<0>*)<sym> = t848;

    // 0x1811b49bb: mov qword ptr [r8], rdi
    *(uint8_t*)0x7fff001fee47 = 0xc6;
    *(uint8_t*)0x7fff001fee46 = 0xe7;
    *(uint8_t*)0x7fff001fee45 = 0x93;
    *(uint8_t*)0x7fff001fee44 = 0x7d;
    *(uint8_t*)0x7fff001fee43 = 0x1b;
    *(uint8_t*)0x7fff001fee42 = 0xc8;
    *(uint8_t*)0x7fff001fee41 = 0x96;
    *(uint64_t*)0x7fff001fee40 = v14371;

    // 0x1811b49c2: mov qword ptr [r8 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v14384;

    // 0x1811b49c6: mov qword ptr [r8 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t849;
    *(uint8_t*)0x7fff001feebe = t850;
    *(uint8_t*)0x7fff001feebd = t851;
    *(uint8_t*)0x7fff001feebc = t852;
    *(uint8_t*)0x7fff001feebb = t853;
    *(uint8_t*)0x7fff001feeba = t854;
    *(uint8_t*)0x7fff001feeb9 = t855;
    *(uint64_t*)0x7fff001feeb8 = v13442;

    // 0x1811b49ca: mov qword ptr [r8 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v14037;

    // 0x1811b49d1: mov qword ptr [r8 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0xd1;
    *(uint8_t*)0x7fff001feece = 0xb7;
    *(uint8_t*)0x7fff001feecd = 0x44;
    *(uint8_t*)0x7fff001feecc = 0x1d;
    *(uint8_t*)0x7fff001feecb = 0x70;
    *(uint8_t*)0x7fff001feeca = 0xa1;
    *(uint8_t*)0x7fff001feec9 = 0xfc;
    *(uint64_t*)0x7fff001feec8 = v14131;

    // 0x1811b49d8: mov qword ptr [r8 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x7f;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x1f;
    *(uint8_t*)0x7fff001fef09 = 0xf1;
    *(uint64_t*)0x7fff001fef08 = v14332;

    // 0x1811b4a0c: mov qword ptr [r8 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xf1;
    *(uint64_t*)0x7fff001fef60 = v14482;

    // 0x1811b4ad1: mov qword ptr [r8 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v14706;

    // 0x1811b4ad8: mov qword ptr [r8 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v14719;

    // 0x1811b4b55: mov ecx, eax
    *(bytes<0>*)<sym> = t856;

    // 0x1811b4b8b: mov ecx, eax
    *(bytes<0>*)<sym> = t857;

    // 0x1811b4c1c: mov qword ptr [r12 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x7f;
    *(uint8_t*)0x7fff001fefb3 = 0xff;
    *(uint8_t*)0x7fff001fefb2 = 0xff;
    *(uint8_t*)0x7fff001fefb1 = 0xff;
    *(uint64_t*)0x7fff001fefb0 = v15067;

    // 0x1811b4c7e: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t858;
    *(uint8_t*)0x7fff001fefc6 = t859;
    *(uint8_t*)0x7fff001fefc5 = t860;
    *(uint8_t*)0x7fff001fefc4 = t861;
    *(uint8_t*)0x7fff001fefc3 = t862;
    *(uint8_t*)0x7fff001fefc2 = t863;
    *(uint8_t*)0x7fff001fefc1 = t864;
    *(uint64_t*)0x7fff001fefc0 = v15143;

    // 0x1811b4c86: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t865;
    *(uint8_t*)0x7fff001fefce = t866;
    *(uint8_t*)0x7fff001fefcd = t867;
    *(uint8_t*)0x7fff001fefcc = t868;
    *(uint8_t*)0x7fff001fefcb = t869;
    *(uint8_t*)0x7fff001fefca = t870;
    *(uint8_t*)0x7fff001fefc9 = t871;
    *(uint64_t*)0x7fff001fefc8 = v15156;

    // 0x1811b4cf8: mov qword ptr [r12 + 0x190], rsi
    *(uint64_t*)0x7fff001fefd0 = v15272;

    // 0x1811b4d9a: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v15439;

    // 0x1811b4dac: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v15458;

    // 0x1811b4dc8: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v15481;

    // 0x1803f8415: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x84;
    *(uint64_t*)0x7fff001fee38 = 0x1803f841a;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t872;

    // 0x1803f8422: call 0x1801253fe
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x84;
    *(uint64_t*)0x7fff001feff8 = 0x1803f8427;

    // 0x1801253fe: push r15
    *(uint8_t*)0x7fff001feff7 = t873;
    *(uint8_t*)0x7fff001feff6 = t874;
    *(uint8_t*)0x7fff001feff5 = t875;
    *(uint8_t*)0x7fff001feff4 = t876;
    *(uint8_t*)0x7fff001feff3 = t877;
    *(uint8_t*)0x7fff001feff2 = t878;
    *(uint8_t*)0x7fff001feff1 = t879;
    *(uint64_t*)0x7fff001feff0 = v15768;

    // 0x180125400: push r14
    *(uint8_t*)0x7fff001fefef = t880;
    *(uint8_t*)0x7fff001fefee = t881;
    *(uint8_t*)0x7fff001fefed = t882;
    *(uint8_t*)0x7fff001fefec = t883;
    *(uint8_t*)0x7fff001fefeb = t884;
    *(uint8_t*)0x7fff001fefea = t885;
    *(uint8_t*)0x7fff001fefe9 = t886;
    *(uint64_t*)0x7fff001fefe8 = v15772;

    // 0x180125402: push rsi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x7f;
    *(uint8_t*)0x7fff001fefe4 = 0xff;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x1f;
    *(uint8_t*)0x7fff001fefe1 = 0xf1;
    *(uint64_t*)0x7fff001fefe0 = v15788;

    // 0x180125403: push rdi
    *(uint8_t*)0x7fff001fefdf = t887;
    *(uint8_t*)0x7fff001fefde = t888;
    *(uint8_t*)0x7fff001fefdd = t889;
    *(uint8_t*)0x7fff001fefdc = t890;
    *(uint8_t*)0x7fff001fefdb = t891;
    *(uint8_t*)0x7fff001fefda = t892;
    *(uint8_t*)0x7fff001fefd9 = t893;
    *(uint64_t*)0x7fff001fefd8 = v15746;

    // 0x180125404: push rbp
    *(uint8_t*)0x7fff001fefd7 = t894;
    *(uint8_t*)0x7fff001fefd6 = t895;
    *(uint8_t*)0x7fff001fefd5 = t896;
    *(uint8_t*)0x7fff001fefd4 = t897;
    *(uint8_t*)0x7fff001fefd3 = t898;
    *(uint8_t*)0x7fff001fefd2 = t899;
    *(uint8_t*)0x7fff001fefd1 = t900;
    *(uint64_t*)0x7fff001fefd0 = v15802;

    // 0x180125405: push rbx
    *(uint8_t*)0x7fff001fefcf = t901;
    *(uint8_t*)0x7fff001fefce = t902;
    *(uint8_t*)0x7fff001fefcd = t903;
    *(uint8_t*)0x7fff001fefcc = t904;
    *(uint8_t*)0x7fff001fefcb = t905;
    *(uint8_t*)0x7fff001fefca = t906;
    *(uint8_t*)0x7fff001fefc9 = t907;
    *(uint64_t*)0x7fff001fefc8 = v15780;

    // 0x18012547f: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x12;
    *(uint8_t*)0x7fff001fef99 = 0x54;
    *(uint64_t*)0x7fff001fef98 = 0x180125482;

    // 0xf4c2ebc8ab3a60f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
