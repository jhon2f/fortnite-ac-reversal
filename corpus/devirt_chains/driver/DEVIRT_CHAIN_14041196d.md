# Devirtualized pseudocode — chain driver_14041196d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041196d` |
| seed | `0x33c6a4a6a1e1366f` |
| insns_emulated | `4000` |
| expected_insns | `2511` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xad437f52cea46436` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2357 |
| raw mem_writes | 4987 |
| stmts after lifting | 4644 |
| constant-only writes before fold | 2518 |
| constant-only writes after fold  | 2518 |
| byte-stores coalesced | 220 |
| stmts killed by DCE | 1840 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.96 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xaecb2b2da0a5bb45
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xad437f52cea46438
```

## CSE common sub-expressions

```
    t1 = (v4637 ^ v4635)
    t2 = (v4639 * v4635)
    t3 = (v4650 >> 0x3c)
    t4 = (v4659 >> 0x20)
    t5 = (v4661 >> (zext<64>(extract<7:0>(v4652)) & 0x3f))
    t6 = (v4668 ^ v4646)
    t7 = (v4699 * v4635)
    t8 = (v4712 ^ v4710)
    t9 = (v4714 * v4710)
   t10 = (v4725 >> 0x3c)
   t11 = (v4734 >> 0x20)
   t12 = (v4736 >> (zext<64>(extract<7:0>(v4727)) & 0x3f))
   t13 = (v4743 ^ v4721)
   t14 = (v4750 * v4710)
   t15 = (v4757 ^ v4706)
   t16 = (v4770 ^ v4768)
   t17 = (v4772 * v4768)
   t18 = (v4783 >> 0x3c)
   t19 = (v4792 >> 0x20)
   t20 = (v4794 >> (zext<64>(extract<7:0>(v4785)) & 0x3f))
   t21 = (v4808 ^ v4761)
   t22 = (v4801 ^ v4779)
   t23 = (v4817 * v4768)
   t24 = (v4824 ^ v4706)
   t25 = (v4835 ^ v4828)
   t26 = (v4837 | v4810)
   t27 = concat(0x0, ((v4866 == 1) ? 0x1 : 0x0))
   t28 = (v4872 ^ v4870)
   t29 = (v4874 * v4870)
   t30 = (v4885 >> 0x3c)
   t31 = (v4894 >> 0x20)
   t32 = (v4896 >> (zext<64>(extract<7:0>(v4887)) & 0x3f))
   t33 = (v4903 ^ v4881)
   t34 = (v5046 * v4870)
   t35 = (v5053 ^ v4706)
   t36 = concat(0x0, ((v5072 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v5158)
   t38 = zext<?>(v5208)
   t39 = (v4846 * v5216)
   t40 = (v5441 - v5398)
   t41 = (v5667 - v5659)
   t42 = (v5677 + v5669)
   t43 = (v5921 - v5731)
   t44 = (v6152 - v5731)
   t45 = (v6170 + v6162)
   t46 = (v6182 ^ v6180)
   t47 = (v6184 * v6180)
   t48 = (v6195 >> 0x3c)
   t49 = (v6204 >> 0x20)
   t50 = (v6206 >> (zext<64>(extract<7:0>(v6197)) & 0x3f))
   t51 = (v6222 ^ v6220)
   t52 = (v6224 * v6220)
   t53 = (v6235 >> 0x3c)
   t54 = (v6244 >> 0x20)
   t55 = (v6246 >> (zext<64>(extract<7:0>(v6237)) & 0x3f))
   t56 = (v6213 ^ v6191)
   t57 = (v6260 * v6180)
   t58 = (v6253 ^ v6231)
   t59 = (v6271 * v6220)
   t60 = (v6278 ^ v6267)
   t61 = (v6289 ^ v6282)
   t62 = (v6300 ^ v6298)
   t63 = (v6302 * v6298)
   t64 = (v6313 >> 0x3c)
   t65 = (v6322 >> 0x20)
   t66 = (v6324 >> (zext<64>(extract<7:0>(v6315)) & 0x3f))
   t67 = (v6331 ^ v6309)
   t68 = (v6338 * v6298)
   t69 = (v6345 ^ v6267)
   t70 = (v6356 ^ v6349)
   t71 = (v6367 ^ v6365)
   t72 = (v6369 * v6365)
   t73 = (v6380 >> 0x3c)
   t74 = (v6389 >> 0x20)
   t75 = (v6391 >> (zext<64>(extract<7:0>(v6382)) & 0x3f))
   t76 = (v6358 | v6291)
   t77 = (v6398 ^ v6376)
   t78 = (v6412 * v6365)
   t79 = (v6419 ^ v6267)
   t80 = (v6430 ^ v6423)
   t81 = (v6466 - v6458)
   t82 = (v6432 | v6405)
   t83 = concat(0x0, ((v6498 == 1) ? 0x1 : 0x0))
   t84 = (v6526 ^ v6524)
   t85 = (v6528 * v6524)
   t86 = (v6539 >> 0x3c)
   t87 = (v6548 >> 0x20)
   t88 = (v6550 >> (zext<64>(extract<7:0>(v6541)) & 0x3f))
   t89 = (v6557 ^ v6535)
   t90 = (v6564 * v6524)
   t91 = (v6571 ^ v6267)
   t92 = (v6593 - v5731)
   t93 = (v6627 + v6619)
   t94 = (v6458 + v4912)
   t95 = zext<?>(v6678)
   t96 = zext<?>(v6681)
   t97 = zext<?>(v6689)
   t98 = zext<?>(v6698)
   t99 = zext<?>(v6703)
  t100 = zext<?>(v6711)
  t101 = zext<?>(v6720)
  t102 = zext<?>(v6723)
  t103 = zext<?>(v6732)
  t104 = (v6740 >> 0x17)
  t105 = (v6749 >> 0x16)
  t106 = zext<?>(v6758)
  t107 = concat(0x0, ((v6775 == 1) ? 0x1 : 0x0))
  t108 = concat(0x0, (((~(v6792) & ~(v6796)) == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v6815)
  t110 = zext<?>(v6826)
  t111 = zext<?>(v6831)
  t112 = zext<?>(v6839)
  t113 = zext<?>(v6848)
  t114 = zext<?>(v6857)
  t115 = (v6849 << 0x17)
  t116 = (v6733 | v6865)
  t117 = (v6890 >> 0x2e)
  t118 = (v4633 >> 0x2d)
  t119 = zext<?>(v6906)
  t120 = concat(0x0, ((v6923 == 1) ? 0x1 : 0x0))
  t121 = concat(0x0, ((v6943 == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v6947)
  t123 = zext<?>(v6955)
  t124 = zext<?>(v6963)
  t125 = zext<?>(v6971)
  t126 = concat(0x0, ((v6992 == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v6996)
  t128 = concat(0x0, (((~(v7013) & ~(v7017)) == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v7021)
  t130 = zext<?>(v7029)
  t131 = zext<?>(v7037)
  t132 = zext<?>(v7046)
  t133 = (v6872 & v7055)
  t134 = zext<?>(v7064)
  t135 = (v7065 << 0x2e)
  t136 = (v7057 | v7073)
  t137 = (v7087 - v7080)
  t138 = (v7097 * v5209)
  t139 = (v7080 + v7101)
  t140 = (v7154 - v7105)
  t141 = (v7099 - v7173)
  t142 = (v7213 - v7105)
  t143 = zext<?>(v7280)
  t144 = zext<?>(v7283)
  t145 = zext<?>(v7291)
  t146 = zext<?>(v7300)
  t147 = zext<?>(v7305)
  t148 = zext<?>(v7313)
  t149 = zext<?>(v7322)
  t150 = zext<?>(v7325)
  t151 = zext<?>(v7334)
  t152 = (v7342 >> 0x1a)
  t153 = (v7351 >> 0x19)
  t154 = zext<?>(v7360)
  t155 = concat(0x0, ((v7377 == 1) ? 0x1 : 0x0))
  t156 = concat(0x0, (((~(v7394) & ~(v7398)) == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v7402)
  t158 = zext<?>(v7413)
  t159 = zext<?>(v7418)
  t160 = zext<?>(v7427)
  t161 = (v7428 << 0x1a)
  t162 = (v7335 | v7438)
  t163 = zext<?>(v7452)
  t164 = zext<?>(v7460)
  t165 = (v7468 >> 0x34)
  t166 = (v7477 >> 0x33)
  t167 = zext<?>(v7486)
  t168 = concat(0x0, ((v7506 == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v7510)
  t170 = concat(0x0, ((v7527 == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v7535)
  t172 = zext<?>(v7550)
  t173 = concat(0x0, ((v7556 == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v7560)
  t175 = concat(0x0, (((~(v7577) & ~(v7581)) == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v7585)
  t177 = zext<?>(v7593)
  t178 = zext<?>(v7601)
  t179 = zext<?>(v7610)
  t180 = zext<?>(v7619)
  t181 = (v7620 << 0x34)
  t182 = (v7445 & v7635)
  t183 = (v7637 | v7628)
  t184 = concat(extract<63:8>(v7628), 0xd8)
  t185 = zext<?>(v7689)
  t186 = concat(extract<63:8>(v7690), 0xd9)
  t187 = concat(extract<63:8>(v7690), 0x1)
  t188 = (v7753 - v7644)
  t189 = (v7763 + v7644)
  t190 = concat(extract<63:8>(v7628), 0xd9)
  t191 = concat(extract<63:8>(v7767), 0x1)
  t192 = (v7644 - v7278)
  t193 = (v7889 - v7278)
  t194 = (v8012 - v7996)
  t195 = (v8022 + v7996)
  t196 = (0xfffffffffffde951 + (v8167 + v8169))
  t197 = (v8295 - v8288)
  t198 = (v8305 + v8288)
  t199 = zext<?>(v8386)
  t200 = (v8632 - v8384)
  t201 = (v8644 + v8636)
  t202 = (v8646 * v8654)
  t203 = (v8660 * v8384)
  t204 = (v8662 - v8656)
  t205 = (v8656 + v8384)
  t206 = -(v8682)
  t207 = (v8698 - v8384)
  t208 = (v8700 + v5078)
  t209 = (v8716 * v8384)
  t210 = (v8718 + v8734)
  t211 = (v8803 - v8805)
  t212 = (v8815 + v8805)
  t213 = (v8866 & 0xffffffffffffff00)
  t214 = (v8875 | v8868)
  t215 = (v8864 - v8877)
  t216 = (v8892 * v8884)
  t217 = (v8902 - v8877)
  t218 = (v8904 - v8896)
  t219 = (v8877 + v8896)
  t220 = (v8884 - v8896)
  t221 = (v9037 - v9029)
  t222 = (v9059 + v9051)
  t223 = (v9231 * v8894)
  t224 = (v9250 + v9235)
  t225 = (v9272 + v9264)
  t226 = (v9294 + v9286)
  t227 = (v9316 + v9308)
  t228 = (v9233 * v9330)
  t229 = (v9336 + v9330)
  t230 = (v9332 + v9203)
  t231 = (v9404 + v9396)
  t232 = (v9406 + v8171)
  t233 = (v11302 ^ v11300)
  t234 = (v11304 * v11300)
  t235 = (v11315 >> 0x3c)
  t236 = (v11324 >> 0x20)
  t237 = (v11326 >> (zext<64>(extract<7:0>(v11317)) & 0x3f))
  t238 = (v11333 ^ v11311)
  t239 = (v11364 * v11300)
  t240 = (v11377 ^ v11375)
  t241 = (v11379 * v11375)
  t242 = (v11390 >> 0x3c)
  t243 = (v11399 >> 0x20)
  t244 = (v11401 >> (zext<64>(extract<7:0>(v11392)) & 0x3f))
  t245 = (v11408 ^ v11386)
  t246 = (v11415 * v11375)
  t247 = (v11422 ^ v11371)
  t248 = (v11435 ^ v11433)
  t249 = (v11437 * v11433)
  t250 = (v11448 >> 0x3c)
  t251 = (v11457 >> 0x20)
  t252 = (v11459 >> (zext<64>(extract<7:0>(v11450)) & 0x3f))
  t253 = (v11473 ^ v11426)
  t254 = (v11466 ^ v11444)
  t255 = (v11482 * v11433)
  t256 = (v11489 ^ v11371)
  t257 = (v11500 ^ v11493)
  t258 = (v11502 | v11475)
  t259 = concat(0x0, ((v11531 == 1) ? 0x1 : 0x0))
  t260 = (v11537 ^ v11535)
  t261 = (v11539 * v11535)
  t262 = (v11550 >> 0x3c)
  t263 = (v11559 >> 0x20)
  t264 = (v11561 >> (zext<64>(extract<7:0>(v11552)) & 0x3f))
  t265 = (v11568 ^ v11546)
  t266 = (v11711 * v11535)
  t267 = (v11718 ^ v11371)
  t268 = concat(0x0, ((v11737 == 1) ? 0x1 : 0x0))
  t269 = zext<?>(v11823)
  t270 = zext<?>(v11873)
  t271 = (v11511 * v11881)
  t272 = (v12106 - v12063)
  t273 = (v12116 + v12063)
  t274 = (v12332 - v12324)
  t275 = (v12342 + v12334)
  t276 = (v12586 - v12396)
  t277 = (v12817 - v12396)
  t278 = (v12835 + v12827)
  t279 = (v12847 ^ v12845)
  t280 = (v12849 * v12845)
  t281 = (v12860 >> 0x3c)
  t282 = (v12869 >> 0x20)
  t283 = (v12871 >> (zext<64>(extract<7:0>(v12862)) & 0x3f))
  t284 = (v12887 ^ v12885)
  t285 = (v12889 * v12885)
  t286 = (v12900 >> 0x3c)
  t287 = (v12909 >> 0x20)
  t288 = (v12911 >> (zext<64>(extract<7:0>(v12902)) & 0x3f))
  t289 = (v12878 ^ v12856)
  t290 = (v12925 * v12845)
  t291 = (v12918 ^ v12896)
  t292 = (v12936 * v12885)
  t293 = (v12943 ^ v12932)
  t294 = (v12954 ^ v12947)
  t295 = (v12965 ^ v12963)
  t296 = (v12967 * v12963)
  t297 = (v12978 >> 0x3c)
  t298 = (v12987 >> 0x20)
  t299 = (v12989 >> (zext<64>(extract<7:0>(v12980)) & 0x3f))
  t300 = (v12996 ^ v12974)
  t301 = (v13003 * v12963)
  t302 = (v13010 ^ v12932)
  t303 = (v13021 ^ v13014)
  t304 = (v13032 ^ v13030)
  t305 = (v13034 * v13030)
  t306 = (v13045 >> 0x3c)
  t307 = (v13054 >> 0x20)
  t308 = (v13056 >> (zext<64>(extract<7:0>(v13047)) & 0x3f))
  t309 = (v13023 | v12956)
  t310 = (v13063 ^ v13041)
  t311 = (v13077 * v13030)
  t312 = (v13084 ^ v12932)
  t313 = (v13095 ^ v13088)
  t314 = (v13131 - v13123)
  t315 = (v13097 | v13070)
  t316 = concat(0x0, ((v13163 == 1) ? 0x1 : 0x0))
  t317 = (v13191 ^ v13189)
  t318 = (v13193 * v13189)
  t319 = (v13204 >> 0x3c)
  t320 = (v13213 >> 0x20)
  t321 = (v13215 >> (zext<64>(extract<7:0>(v13206)) & 0x3f))
  t322 = (v13222 ^ v13200)
  t323 = (v13229 * v13189)
  t324 = (v13236 ^ v12932)
  t325 = (v13258 - v12396)
  t326 = (v13292 + v13284)
  t327 = (v13123 + v11577)
  t328 = zext<?>(v13343)
  t329 = zext<?>(v13346)
  t330 = zext<?>(v13354)
  t331 = zext<?>(v13363)
  t332 = zext<?>(v13368)
  t333 = zext<?>(v13376)
  t334 = zext<?>(v13385)
  t335 = zext<?>(v13388)
  t336 = zext<?>(v13397)
  t337 = (v13405 >> 0x17)
  t338 = (v13414 >> 0x16)
  t339 = zext<?>(v13423)
  t340 = concat(0x0, ((v13440 == 1) ? 0x1 : 0x0))
  t341 = concat(0x0, (((~(v13457) & ~(v13461)) == 1) ? 0x1 : 0x0))
  t342 = zext<?>(v13480)
  t343 = zext<?>(v13491)
  t344 = zext<?>(v13496)
  t345 = zext<?>(v13504)
  t346 = zext<?>(v13513)
  t347 = zext<?>(v13522)
  t348 = (v13514 << 0x17)
  t349 = (v13398 | v13530)
  t350 = (v13555 >> 0x2e)
  t351 = (v11298 >> 0x2d)
  t352 = zext<?>(v13571)
  t353 = concat(0x0, ((v13588 == 1) ? 0x1 : 0x0))
  t354 = concat(0x0, ((v13608 == 1) ? 0x1 : 0x0))
  t355 = zext<?>(v13612)
  t356 = zext<?>(v13620)
  t357 = zext<?>(v13628)
  t358 = zext<?>(v13636)
  t359 = concat(0x0, ((v13657 == 1) ? 0x1 : 0x0))
  t360 = zext<?>(v13661)
  t361 = concat(0x0, (((~(v13678) & ~(v13682)) == 1) ? 0x1 : 0x0))
  t362 = zext<?>(v13686)
  t363 = zext<?>(v13694)
  t364 = zext<?>(v13702)
  t365 = zext<?>(v13711)
  t366 = (v13537 & v13720)
  t367 = zext<?>(v13729)
  t368 = (v13730 << 0x2e)
  t369 = (v13722 | v13738)
  t370 = (v13752 - v13745)
  t371 = (v13762 * v11874)
  t372 = (v13745 + v13766)
  t373 = -(v13770)
  t374 = (v13766 + v13834)
  t375 = (v13764 - v13838)
  t376 = (v13878 - v13770)
  t377 = (v13888 - v13834)
  t378 = (v13834 + v13770)
  t379 = zext<?>(v13945)
  t380 = zext<?>(v13948)
  t381 = zext<?>(v13956)
  t382 = zext<?>(v13965)
  t383 = zext<?>(v13970)
  t384 = zext<?>(v13978)
  t385 = zext<?>(v13987)
  t386 = zext<?>(v13990)
  t387 = zext<?>(v13999)
  t388 = (v14007 >> 0x1a)
  t389 = (v14016 >> 0x19)
  t390 = zext<?>(v14025)
  t391 = concat(0x0, ((v14042 == 1) ? 0x1 : 0x0))
  t392 = concat(0x0, (((~(v14059) & ~(v14063)) == 1) ? 0x1 : 0x0))
  t393 = zext<?>(v14067)
  t394 = zext<?>(v14078)
  t395 = zext<?>(v14083)
  t396 = zext<?>(v14092)
  t397 = (v14093 << 0x1a)
  t398 = (v14000 | v14103)
  t399 = zext<?>(v14117)
  t400 = zext<?>(v14125)
  t401 = (v14133 >> 0x34)
  t402 = (v14142 >> 0x33)
  t403 = zext<?>(v14151)
  t404 = concat(0x0, ((v14171 == 1) ? 0x1 : 0x0))
  t405 = zext<?>(v14175)
  t406 = concat(0x0, ((v14192 == 1) ? 0x1 : 0x0))
  t407 = zext<?>(v14200)
  t408 = zext<?>(v14215)
  t409 = concat(0x0, ((v14221 == 1) ? 0x1 : 0x0))
  t410 = zext<?>(v14225)
  t411 = concat(0x0, (((~(v14242) & ~(v14246)) == 1) ? 0x1 : 0x0))
  t412 = zext<?>(v14250)
  t413 = zext<?>(v14258)
  t414 = zext<?>(v14266)
  t415 = zext<?>(v14275)
  t416 = zext<?>(v14284)
  t417 = (v14285 << 0x34)
  t418 = (v14110 & v14300)
  t419 = (v14302 | v14293)
  t420 = concat(extract<63:8>(v14293), 0x4)
  t421 = zext<?>(v14354)
  t422 = concat(extract<63:8>(v14355), 0x4)
  t423 = concat(extract<63:8>(v14355), 0x1)
  t424 = (v14418 - v14309)
  t425 = concat(extract<63:8>(v14293), 0x5)
  t426 = concat(extract<63:8>(v14432), 0x1)
  t427 = (v14309 - v13943)
  t428 = (v14554 - v13943)
  t429 = (v14556 - v14550)
  t430 = (v13943 + v14576)
  t431 = -(v14576)
  t432 = (0xfffffffffffde951 + (v14832 + v14834))
  t433 = zext<?>(v15051)
  t434 = (v15052 + v15041)
  t435 = (v15297 - v15049)
  t436 = (v15309 + v15301)
  t437 = (v15311 * v15319)
  t438 = (v15325 * v15049)
  t439 = (v15327 - v15321)
  t440 = (v15321 + v15049)
  t441 = (v15321 + v15341)
  t442 = -(v15347)
  t443 = (v15363 - v15049)
  t444 = (v15365 + v11743)
  t445 = (v15381 * v15049)
  t446 = (v15341 + v15345)
  t447 = (v15383 + v15399)
  t448 = (v15468 - v15470)
  t449 = (v15480 + v15470)
  t450 = (v15531 & 0xffffffffffffff00)
  t451 = (v15540 | v15533)
  t452 = (v15529 - v15542)
  t453 = (v15557 * v15549)
  t454 = -(v15542)
  t455 = (v15569 - v15561)
  t456 = (v15542 + v15561)
  t457 = (v15549 - v15561)
  t458 = (v15589 + v15585)
  t459 = (v15597 - v15585)
  t460 = (v15646 + v15644)
  t461 = (v15650 - v15648)
  t462 = -(v15648)
  t463 = (v15684 + v15682)
  t464 = (v15702 - v15694)
  t465 = (v15724 + v15716)
  t466 = (v15750 + v15742)
  t467 = (v15507 - v15646)
  t468 = (v15785 - v15793)
  t469 = (v15803 + v15795)
  t470 = (v15793 + v15646)
  t471 = (v15821 + v15813)
  t472 = (v15783 + v15868)
  t473 = (v15878 + v15870)
  t474 = (v15896 * v15559)
  t475 = (v15915 + v15900)
  t476 = (v15900 - v15925)
  t477 = (v15937 + v15929)
  t478 = (v15959 + v15951)
  t479 = (v15981 + v15973)
  t480 = (v15898 * v15995)
  t481 = (v16001 + v15995)
  t482 = (v15997 + v15868)
  t483 = (v16021 + v15925)
  t484 = (v16069 + v16061)
  t485 = (v16071 + v14836)
  t486 = (v16253 * v16251)
  t487 = (v16259 >> 0x20)
  t488 = (v16268 >> 0x3c)
  t489 = (v16261 >> (zext<64>(extract<7:0>(v16270)) & 0x3f))
  t490 = (v16277 ^ v16255)
  t491 = (v16286 * v16251)
  t492 = (v16293 ^ v16247)
  t493 = (v16249 << 0x30)
  t494 = (v16318 * v16297)
  t495 = -(v16320)
  t496 = (v16336 * v16297)
  t497 = (v16342 ^ v16247)
  t498 = (v16344 ^ v16338)
  t499 = (v16358 * v16297)
  t500 = (v16364 - v16360)
  t501 = extract<63:56>(v2048)
  t502 = extract<55:48>(v2048)
  t503 = extract<47:40>(v2048)
  t504 = extract<39:32>(v2048)
  t505 = extract<31:24>(v2048)
  t506 = extract<23:16>(v2048)
  t507 = extract<15:8>(v2048)
  t508 = extract<63:56>(v2050)
  t509 = extract<55:48>(v2050)
  t510 = extract<47:40>(v2050)
  t511 = extract<39:32>(v2050)
  t512 = extract<31:24>(v2050)
  t513 = extract<23:16>(v2050)
  t514 = extract<15:8>(v2050)
  t515 = extract<63:56>(v2054)
  t516 = extract<55:48>(v2054)
  t517 = extract<47:40>(v2054)
  t518 = extract<39:32>(v2054)
  t519 = extract<31:24>(v2054)
  t520 = extract<23:16>(v2054)
  t521 = extract<15:8>(v2054)
  t522 = extract<63:56>(v2058)
  t523 = extract<55:48>(v2058)
  t524 = extract<47:40>(v2058)
  t525 = extract<39:32>(v2058)
  t526 = extract<31:24>(v2058)
  t527 = extract<23:16>(v2058)
  t528 = extract<15:8>(v2058)
  t529 = extract<63:56>(v2056)
  t530 = extract<55:48>(v2056)
  t531 = extract<47:40>(v2056)
  t532 = extract<39:32>(v2056)
  t533 = extract<31:24>(v2056)
  t534 = extract<23:16>(v2056)
  t535 = extract<15:8>(v2056)
  t536 = extract<63:56>(v2051)
  t537 = extract<55:48>(v2051)
  t538 = extract<47:40>(v2051)
  t539 = extract<39:32>(v2051)
  t540 = extract<31:24>(v2051)
  t541 = extract<23:16>(v2051)
  t542 = extract<15:8>(v2051)
  t543 = extract<63:56>(v2053)
  t544 = extract<55:48>(v2053)
  t545 = extract<47:40>(v2053)
  t546 = extract<39:32>(v2053)
  t547 = extract<31:24>(v2053)
  t548 = extract<23:16>(v2053)
  t549 = extract<15:8>(v2053)
  t550 = extract<63:56>(v2055)
  t551 = extract<55:48>(v2055)
  t552 = extract<47:40>(v2055)
  t553 = extract<39:32>(v2055)
  t554 = extract<31:24>(v2055)
  t555 = extract<23:16>(v2055)
  t556 = extract<15:8>(v2055)
  t557 = extract<63:56>(v2057)
  t558 = extract<55:48>(v2057)
  t559 = extract<47:40>(v2057)
  t560 = extract<39:32>(v2057)
  t561 = extract<31:24>(v2057)
  t562 = extract<23:16>(v2057)
  t563 = extract<15:8>(v2057)
  t564 = extract<63:56>(v2403)
  t565 = extract<55:48>(v2403)
  t566 = extract<47:40>(v2403)
  t567 = extract<39:32>(v2403)
  t568 = extract<31:24>(v2403)
  t569 = extract<23:16>(v2403)
  t570 = extract<15:8>(v2403)
  t571 = extract<63:56>(v2059)
  t572 = extract<55:48>(v2059)
  t573 = extract<47:40>(v2059)
  t574 = extract<39:32>(v2059)
  t575 = extract<31:24>(v2059)
  t576 = extract<23:16>(v2059)
  t577 = extract<15:8>(v2059)
  t578 = extract<63:56>(v2049)
  t579 = extract<55:48>(v2049)
  t580 = extract<47:40>(v2049)
  t581 = extract<39:32>(v2049)
  t582 = extract<31:24>(v2049)
  t583 = extract<23:16>(v2049)
  t584 = extract<15:8>(v2049)
  t585 = extract<63:56>(v4925)
  t586 = extract<55:48>(v4925)
  t587 = extract<47:40>(v4925)
  t588 = extract<39:32>(v4925)
  t589 = extract<31:24>(v4925)
  t590 = extract<23:16>(v4925)
  t591 = extract<15:8>(v4925)
  t592 = extract<63:56>(v4938)
  t593 = extract<55:48>(v4938)
  t594 = extract<47:40>(v4938)
  t595 = extract<39:32>(v4938)
  t596 = extract<31:24>(v4938)
  t597 = extract<23:16>(v4938)
  t598 = extract<15:8>(v4938)
  t599 = extract<63:56>(v4964)
  t600 = extract<55:48>(v4964)
  t601 = extract<47:40>(v4964)
  t602 = extract<39:32>(v4964)
  t603 = extract<31:24>(v4964)
  t604 = extract<23:16>(v4964)
  t605 = extract<15:8>(v4964)
  t606 = extract<63:56>(v4977)
  t607 = extract<55:48>(v4977)
  t608 = extract<47:40>(v4977)
  t609 = extract<39:32>(v4977)
  t610 = extract<31:24>(v4977)
  t611 = extract<23:16>(v4977)
  t612 = extract<15:8>(v4977)
  t613 = extract<63:56>(v4990)
  t614 = extract<55:48>(v4990)
  t615 = extract<47:40>(v4990)
  t616 = extract<39:32>(v4990)
  t617 = extract<31:24>(v4990)
  t618 = extract<23:16>(v4990)
  t619 = extract<15:8>(v4990)
  t620 = extract<63:56>(v5003)
  t621 = extract<55:48>(v5003)
  t622 = extract<47:40>(v5003)
  t623 = extract<39:32>(v5003)
  t624 = extract<31:24>(v5003)
  t625 = extract<23:16>(v5003)
  t626 = extract<15:8>(v5003)
  t627 = extract<63:56>(v5016)
  t628 = extract<55:48>(v5016)
  t629 = extract<47:40>(v5016)
  t630 = extract<39:32>(v5016)
  t631 = extract<31:24>(v5016)
  t632 = extract<23:16>(v5016)
  t633 = extract<15:8>(v5016)
  t634 = (v5057 - v5064)
  t635 = (extract<31:0>(v5156) & extract<31:0>(v4868))
  t636 = (v5158 | 0x1)
  t637 = extract<63:56>(v5209)
  t638 = extract<55:48>(v5209)
  t639 = extract<47:40>(v5209)
  t640 = extract<39:32>(v5209)
  t641 = extract<31:24>(v5208)
  t642 = extract<23:16>(v5208)
  t643 = extract<15:8>(v5208)
  t644 = extract<63:56>(v6575)
  t645 = extract<55:48>(v6575)
  t646 = extract<47:40>(v6575)
  t647 = extract<39:32>(v6575)
  t648 = extract<31:24>(v6575)
  t649 = extract<23:16>(v6575)
  t650 = extract<15:8>(v6575)
  t651 = extract<63:56>(v6657)
  t652 = extract<55:48>(v6657)
  t653 = extract<47:40>(v6657)
  t654 = extract<39:32>(v6657)
  t655 = extract<31:24>(v6657)
  t656 = extract<23:16>(v6657)
  t657 = extract<15:8>(v6657)
  t658 = extract<31:0>(v4633)
  t659 = (v6678 & 0x457c7)
  t660 = (v6681 + v6681)
  t661 = extract<31:0>((v4633 + v6676))
  t662 = (v6698 & 0x7fffff)
  t663 = -(v6689)
  t664 = extract<31:0>((v4633 + v6712))
  t665 = (v6720 + 0x457c7)
  t666 = (v6723 & 0x7fffff)
  t667 = (extract<31:0>(v6751) & 0x3481c0)
  t668 = (v6703 - 0x457c7)
  t669 = (v6732 - v6703)
  t670 = (extract<31:0>(v6742) + extract<31:0>(v6781))
  t671 = extract<31:0>((v6816 + v6824))
  t672 = (v6826 & 0x7fffff)
  t673 = (v6826 - v6758)
  t674 = (v6839 - extract<31:0>(v6798))
  t675 = (0x7fffff & v6848)
  t676 = extract<63:56>(v4633)
  t677 = extract<55:48>(v4633)
  t678 = extract<47:40>(v4633)
  t679 = extract<39:32>(v4633)
  t680 = extract<31:24>(v4633)
  t681 = extract<23:16>(v4633)
  t682 = extract<15:8>(v4633)
  t683 = (extract<31:0>(v6899) & 0x22c24)
  t684 = (v6831 - 0x1a40e0)
  t685 = (v6815 & 0x7fffff)
  t686 = (extract<31:0>(v6945) & extract<31:0>(v6781))
  t687 = (v6947 | extract<31:0>(v6929))
  t688 = (v6758 | extract<31:0>(v6798))
  t689 = -(v6963)
  t690 = (v6971 & 0x7fffff)
  t691 = (extract<31:0>(v6994) & extract<31:0>(v6798))
  t692 = (v6857 - v6831)
  t693 = (extract<31:0>(v7019) | v6996)
  t694 = (v7021 | v6906)
  t695 = (v6955 + extract<31:0>(v6892))
  t696 = (v7037 - v7029)
  t697 = (v7046 + 0x11612)
  t698 = extract<31:0>(v7278)
  t699 = (v7280 & 0x82a8c)
  t700 = (v7283 + v7283)
  t701 = extract<31:0>((v7278 + v7276))
  t702 = (v7300 & 0x3ffffff)
  t703 = -(v7291)
  t704 = extract<31:0>((v7278 + v7314))
  t705 = (v7322 + 0x82a8c)
  t706 = (v7325 & 0x3ffffff)
  t707 = (extract<31:0>(v7353) & 0x8860ba)
  t708 = (v7305 - 0x82a8c)
  t709 = (v7334 - v7305)
  t710 = (extract<31:0>(v7344) + extract<31:0>(v7383))
  t711 = extract<31:0>((v7403 + v7411))
  t712 = (v7413 - v7360)
  t713 = (v7418 - extract<31:0>(v7400))
  t714 = (v7413 & 0x3ffffff)
  t715 = (v7427 & 0x3ffffff)
  t716 = (extract<31:0>(v7479) & 0x7c8)
  t717 = (v7402 & 0x3ffffff)
  t718 = (extract<31:0>(v7508) & extract<31:0>(v7383))
  t719 = (v7452 - 0x44305d)
  t720 = (extract<31:0>(v7533) | v7510)
  t721 = (v7360 | extract<31:0>(v7400))
  t722 = (extract<31:0>(v7558) & extract<31:0>(v7400))
  t723 = (v7460 - v7452)
  t724 = (extract<31:0>(v7583) | v7560)
  t725 = (v7585 | v7486)
  t726 = (v7535 + extract<31:0>(v7470))
  t727 = (v7601 - v7593)
  t728 = (v7610 + 0x3e4)
  t729 = extract<31:0>(v7687)
  t730 = extract<63:56>(v7767)
  t731 = extract<55:48>(v7767)
  t732 = extract<47:40>(v7767)
  t733 = extract<39:32>(v7767)
  t734 = extract<31:24>(v7767)
  t735 = extract<23:16>(v7767)
  t736 = extract<15:8>(v7767)
  t737 = extract<63:56>(v8171)
  t738 = extract<55:48>(v8171)
  t739 = extract<47:40>(v8171)
  t740 = extract<39:32>(v8171)
  t741 = extract<31:24>(v8171)
  t742 = extract<23:16>(v8171)
  t743 = extract<15:8>(v8171)
  t744 = extract<63:56>(v7268)
  t745 = extract<55:48>(v7268)
  t746 = extract<47:40>(v7268)
  t747 = extract<39:32>(v7268)
  t748 = extract<31:24>(v7268)
  t749 = extract<23:16>(v7268)
  t750 = extract<15:8>(v7268)
  t751 = extract<63:56>(v8208)
  t752 = extract<55:48>(v8208)
  t753 = extract<47:40>(v8208)
  t754 = extract<39:32>(v8208)
  t755 = extract<31:24>(v8208)
  t756 = extract<23:16>(v8208)
  t757 = extract<15:8>(v8208)
  t758 = extract<63:56>(v8026)
  t759 = extract<55:48>(v8026)
  t760 = extract<47:40>(v8026)
  t761 = extract<39:32>(v8026)
  t762 = extract<31:24>(v8026)
  t763 = extract<23:16>(v8026)
  t764 = extract<15:8>(v8026)
  t765 = extract<63:56>(v7939)
  t766 = extract<55:48>(v7939)
  t767 = extract<47:40>(v7939)
  t768 = extract<39:32>(v7939)
  t769 = extract<31:24>(v7939)
  t770 = extract<23:16>(v7939)
  t771 = extract<15:8>(v7939)
  t772 = extract<63:56>(v8309)
  t773 = extract<55:48>(v8309)
  t774 = extract<47:40>(v8309)
  t775 = extract<39:32>(v8309)
  t776 = extract<31:24>(v8309)
  t777 = extract<23:16>(v8309)
  t778 = extract<15:8>(v8309)
  t779 = (extract<31:0>(v8384) * 0xd3cde8f7)
  t780 = extract<63:56>(v8784)
  t781 = extract<55:48>(v8784)
  t782 = extract<47:40>(v8784)
  t783 = extract<39:32>(v8784)
  t784 = extract<31:24>(v8784)
  t785 = extract<23:16>(v8784)
  t786 = extract<15:8>(v8784)
  t787 = extract<63:56>(v8819)
  t788 = extract<55:48>(v8819)
  t789 = extract<47:40>(v8819)
  t790 = extract<39:32>(v8819)
  t791 = extract<31:24>(v8819)
  t792 = extract<23:16>(v8819)
  t793 = extract<15:8>(v8819)
  t794 = extract<63:56>(v8960)
  t795 = extract<55:48>(v8960)
  t796 = extract<47:40>(v8960)
  t797 = extract<39:32>(v8960)
  t798 = extract<31:24>(v8960)
  t799 = extract<23:16>(v8960)
  t800 = extract<15:8>(v8960)
  t801 = extract<63:56>(v9430)
  t802 = extract<55:48>(v9430)
  t803 = extract<47:40>(v9430)
  t804 = extract<39:32>(v9430)
  t805 = extract<31:24>(v9430)
  t806 = extract<23:16>(v9430)
  t807 = extract<15:8>(v9430)
  t808 = extract<63:56>(v11577)
  t809 = extract<55:48>(v11577)
  t810 = extract<47:40>(v11577)
  t811 = extract<39:32>(v11577)
  t812 = extract<31:24>(v11577)
  t813 = extract<23:16>(v11577)
  t814 = extract<15:8>(v11577)
  t815 = extract<63:56>(v11590)
  t816 = extract<55:48>(v11590)
  t817 = extract<47:40>(v11590)
  t818 = extract<39:32>(v11590)
  t819 = extract<31:24>(v11590)
  t820 = extract<23:16>(v11590)
  t821 = extract<15:8>(v11590)
  t822 = extract<63:56>(v11603)
  t823 = extract<55:48>(v11603)
  t824 = extract<47:40>(v11603)
  t825 = extract<39:32>(v11603)
  t826 = extract<31:24>(v11603)
  t827 = extract<23:16>(v11603)
  t828 = extract<15:8>(v11603)
  t829 = extract<63:56>(v11629)
  t830 = extract<55:48>(v11629)
  t831 = extract<47:40>(v11629)
  t832 = extract<39:32>(v11629)
  t833 = extract<31:24>(v11629)
  t834 = extract<23:16>(v11629)
  t835 = extract<15:8>(v11629)
  t836 = extract<63:56>(v11642)
  t837 = extract<55:48>(v11642)
  t838 = extract<47:40>(v11642)
  t839 = extract<39:32>(v11642)
  t840 = extract<31:24>(v11642)
  t841 = extract<23:16>(v11642)
  t842 = extract<15:8>(v11642)
  t843 = extract<63:56>(v11655)
  t844 = extract<55:48>(v11655)
  t845 = extract<47:40>(v11655)
  t846 = extract<39:32>(v11655)
  t847 = extract<31:24>(v11655)
  t848 = extract<23:16>(v11655)
  t849 = extract<15:8>(v11655)
  t850 = extract<63:56>(v11668)
  t851 = extract<55:48>(v11668)
  t852 = extract<47:40>(v11668)
  t853 = extract<39:32>(v11668)
  t854 = extract<31:24>(v11668)
  t855 = extract<23:16>(v11668)
  t856 = extract<15:8>(v11668)
  t857 = extract<63:56>(v11681)
  t858 = extract<55:48>(v11681)
  t859 = extract<47:40>(v11681)
  t860 = extract<39:32>(v11681)
  t861 = extract<31:24>(v11681)
  t862 = extract<23:16>(v11681)
  t863 = extract<15:8>(v11681)
  t864 = (v11722 - v11729)
  t865 = (extract<31:0>(v11821) & extract<31:0>(v11533))
  t866 = (v11823 | 0x1)
  t867 = extract<63:56>(v11874)
  t868 = extract<55:48>(v11874)
  t869 = extract<47:40>(v11874)
  t870 = extract<39:32>(v11874)
  t871 = extract<31:24>(v11873)
  t872 = extract<23:16>(v11873)
  t873 = extract<15:8>(v11873)
  t874 = extract<63:56>(v13240)
  t875 = extract<55:48>(v13240)
  t876 = extract<47:40>(v13240)
  t877 = extract<39:32>(v13240)
  t878 = extract<31:24>(v13240)
  t879 = extract<23:16>(v13240)
  t880 = extract<15:8>(v13240)
  t881 = extract<63:56>(v13322)
  t882 = extract<55:48>(v13322)
  t883 = extract<47:40>(v13322)
  t884 = extract<39:32>(v13322)
  t885 = extract<31:24>(v13322)
  t886 = extract<23:16>(v13322)
  t887 = extract<15:8>(v13322)
  t888 = extract<31:0>(v11298)
  t889 = (v13343 & 0x457c7)
  t890 = (v13346 + v13346)
  t891 = extract<31:0>((v11298 + v13341))
  t892 = (v13363 & 0x7fffff)
  t893 = -(v13354)
  t894 = extract<31:0>((v11298 + v13377))
  t895 = (v13385 + 0x457c7)
  t896 = (v13388 & 0x7fffff)
  t897 = (extract<31:0>(v13416) & 0x3481c0)
  t898 = (v13368 - 0x457c7)
  t899 = (v13397 - v13368)
  t900 = (extract<31:0>(v13407) + extract<31:0>(v13446))
  t901 = extract<31:0>((v13481 + v13489))
  t902 = (v13491 & 0x7fffff)
  t903 = (v13491 - v13423)
  t904 = (v13504 - extract<31:0>(v13463))
  t905 = (0x7fffff & v13513)
  t906 = extract<63:56>(v11298)
  t907 = extract<55:48>(v11298)
  t908 = extract<47:40>(v11298)
  t909 = extract<39:32>(v11298)
  t910 = extract<31:24>(v11298)
  t911 = extract<23:16>(v11298)
  t912 = extract<15:8>(v11298)
  t913 = (extract<31:0>(v13564) & 0x22c24)
  t914 = (v13496 - 0x1a40e0)
  t915 = (v13480 & 0x7fffff)
  t916 = (extract<31:0>(v13610) & extract<31:0>(v13446))
  t917 = (v13612 | extract<31:0>(v13594))
  t918 = (v13423 | extract<31:0>(v13463))
  t919 = -(v13628)
  t920 = (v13636 & 0x7fffff)
  t921 = (extract<31:0>(v13659) & extract<31:0>(v13463))
  t922 = (v13522 - v13496)
  t923 = (extract<31:0>(v13684) | v13661)
  t924 = (v13686 | v13571)
  t925 = (v13620 + extract<31:0>(v13557))
  t926 = (v13702 - v13694)
  t927 = (v13711 + 0x11612)
  t928 = extract<31:0>(v13943)
  t929 = (v13945 & 0x82a8c)
  t930 = (v13948 + v13948)
  t931 = extract<31:0>((v13943 + v13941))
  t932 = (v13965 & 0x3ffffff)
  t933 = -(v13956)
  t934 = extract<31:0>((v13943 + v13979))
  t935 = (v13987 + 0x82a8c)
  t936 = (v13990 & 0x3ffffff)
  t937 = (extract<31:0>(v14018) & 0x8860ba)
  t938 = (v13970 - 0x82a8c)
  t939 = (v13999 - v13970)
  t940 = (extract<31:0>(v14009) + extract<31:0>(v14048))
  t941 = extract<31:0>((v14068 + v14076))
  t942 = (v14078 - v14025)
  t943 = (v14083 - extract<31:0>(v14065))
  t944 = (v14078 & 0x3ffffff)
  t945 = (v14092 & 0x3ffffff)
  t946 = (extract<31:0>(v14144) & 0x7c8)
  t947 = (v14067 & 0x3ffffff)
  t948 = (extract<31:0>(v14173) & extract<31:0>(v14048))
  t949 = (v14117 - 0x44305d)
  t950 = (extract<31:0>(v14198) | v14175)
  t951 = (v14025 | extract<31:0>(v14065))
  t952 = (extract<31:0>(v14223) & extract<31:0>(v14065))
  t953 = (v14125 - v14117)
  t954 = (extract<31:0>(v14248) | v14225)
  t955 = (v14250 | v14151)
  t956 = (v14200 + extract<31:0>(v14135))
  t957 = (v14266 - v14258)
  t958 = (v14275 + 0x3e4)
  t959 = extract<31:0>(v14352)
  t960 = extract<63:56>(v14432)
  t961 = extract<55:48>(v14432)
  t962 = extract<47:40>(v14432)
  t963 = extract<39:32>(v14432)
  t964 = extract<31:24>(v14432)
  t965 = extract<23:16>(v14432)
  t966 = extract<15:8>(v14432)
  t967 = extract<63:56>(v14836)
  t968 = extract<55:48>(v14836)
  t969 = extract<47:40>(v14836)
  t970 = extract<39:32>(v14836)
  t971 = extract<31:24>(v14836)
  t972 = extract<23:16>(v14836)
  t973 = extract<15:8>(v14836)
  t974 = extract<63:56>(v13933)
  t975 = extract<55:48>(v13933)
  t976 = extract<47:40>(v13933)
  t977 = extract<39:32>(v13933)
  t978 = extract<31:24>(v13933)
  t979 = extract<23:16>(v13933)
  t980 = extract<15:8>(v13933)
  t981 = extract<63:56>(v14873)
  t982 = extract<55:48>(v14873)
  t983 = extract<47:40>(v14873)
  t984 = extract<39:32>(v14873)
  t985 = extract<31:24>(v14873)
  t986 = extract<23:16>(v14873)
  t987 = extract<15:8>(v14873)
  t988 = extract<63:56>(v14691)
  t989 = extract<55:48>(v14691)
  t990 = extract<47:40>(v14691)
  t991 = extract<39:32>(v14691)
  t992 = extract<31:24>(v14691)
  t993 = extract<23:16>(v14691)
  t994 = extract<15:8>(v14691)
  t995 = extract<63:56>(v14604)
  t996 = extract<55:48>(v14604)
  t997 = extract<47:40>(v14604)
  t998 = extract<39:32>(v14604)
  t999 = extract<31:24>(v14604)
  t1000 = extract<23:16>(v14604)
  t1001 = extract<15:8>(v14604)
  t1002 = (extract<31:0>(v15049) * 0xd3cde8f7)
  t1003 = extract<63:56>(v15449)
  t1004 = extract<55:48>(v15449)
  t1005 = extract<47:40>(v15449)
  t1006 = extract<39:32>(v15449)
  t1007 = extract<31:24>(v15449)
  t1008 = extract<23:16>(v15449)
  t1009 = extract<15:8>(v15449)
  t1010 = extract<63:56>(v15484)
  t1011 = extract<55:48>(v15484)
  t1012 = extract<47:40>(v15484)
  t1013 = extract<39:32>(v15484)
  t1014 = extract<31:24>(v15484)
  t1015 = extract<23:16>(v15484)
  t1016 = extract<15:8>(v15484)
  t1017 = extract<63:56>(v15625)
  t1018 = extract<55:48>(v15625)
  t1019 = extract<47:40>(v15625)
  t1020 = extract<39:32>(v15625)
  t1021 = extract<31:24>(v15625)
  t1022 = extract<23:16>(v15625)
  t1023 = extract<15:8>(v15625)
  t1024 = extract<63:56>(v15764)
  t1025 = extract<55:48>(v15764)
  t1026 = extract<47:40>(v15764)
  t1027 = extract<39:32>(v15764)
  t1028 = extract<31:24>(v15764)
  t1029 = extract<23:16>(v15764)
  t1030 = extract<15:8>(v15764)
  t1031 = extract<63:56>(v15835)
  t1032 = extract<55:48>(v15835)
  t1033 = extract<47:40>(v15835)
  t1034 = extract<39:32>(v15835)
  t1035 = extract<31:24>(v15835)
  t1036 = extract<23:16>(v15835)
  t1037 = extract<15:8>(v15835)
  t1038 = extract<63:56>(v15888)
  t1039 = extract<55:48>(v15888)
  t1040 = extract<47:40>(v15888)
  t1041 = extract<39:32>(v15888)
  t1042 = extract<31:24>(v15888)
  t1043 = extract<23:16>(v15888)
  t1044 = extract<15:8>(v15888)
  t1045 = extract<63:56>(v16125)
  t1046 = extract<55:48>(v16125)
  t1047 = extract<47:40>(v16125)
  t1048 = extract<39:32>(v16125)
  t1049 = extract<31:24>(v16125)
  t1050 = extract<23:16>(v16125)
  t1051 = extract<15:8>(v16125)
  t1052 = extract<63:56>(v16133)
  t1053 = extract<55:48>(v16133)
  t1054 = extract<47:40>(v16133)
  t1055 = extract<39:32>(v16133)
  t1056 = extract<31:24>(v16133)
  t1057 = extract<23:16>(v16133)
  t1058 = extract<15:8>(v16133)
  t1059 = extract<63:56>(v16165)
  t1060 = extract<55:48>(v16165)
  t1061 = extract<47:40>(v16165)
  t1062 = extract<39:32>(v16165)
  t1063 = extract<31:24>(v16165)
  t1064 = extract<23:16>(v16165)
  t1065 = extract<15:8>(v16165)
  t1066 = extract<63:56>(v16163)
  t1067 = extract<55:48>(v16163)
  t1068 = extract<47:40>(v16163)
  t1069 = extract<39:32>(v16163)
  t1070 = extract<31:24>(v16163)
  t1071 = extract<23:16>(v16163)
  t1072 = extract<15:8>(v16163)
  t1073 = extract<7:0>(v16311)
  t1074 = (0x2 * extract<7:0>(v16311))
  t1075 = (0x3 * extract<7:0>(v16311))
  t1076 = (0x4 * extract<7:0>(v16311))
  t1077 = (0x5 * extract<7:0>(v16311))
  t1078 = (0x6 * extract<7:0>(v16311))
  t1079 = (0x7 * extract<7:0>(v16311))
  t1080 = (0x8 * extract<7:0>(v16311))
  t1081 = (0x9 * extract<7:0>(v16311))
  t1082 = (0xa * extract<7:0>(v16311))
  t1083 = (0xb * extract<7:0>(v16311))
  t1084 = (0xc * extract<7:0>(v16311))
  t1085 = (0xd * extract<7:0>(v16311))
  t1086 = (0xe * extract<7:0>(v16311))
  t1087 = (0xf * extract<7:0>(v16311))
  t1088 = (0x10 * extract<7:0>(v16311))
  t1089 = (0x11 * extract<7:0>(v16311))
  t1090 = (0x12 * extract<7:0>(v16311))
  t1091 = (0x13 * extract<7:0>(v16311))
  t1092 = (0x14 * extract<7:0>(v16311))
  t1093 = (0x15 * extract<7:0>(v16311))
  t1094 = (0x16 * extract<7:0>(v16311))
  t1095 = (0x17 * extract<7:0>(v16311))
  t1096 = (0x18 * extract<7:0>(v16311))
  t1097 = (0x19 * extract<7:0>(v16311))
  t1098 = (0x1a * extract<7:0>(v16311))
  t1099 = (0x1b * extract<7:0>(v16311))
  t1100 = (0x1c * extract<7:0>(v16311))
  t1101 = (0x1d * extract<7:0>(v16311))
  t1102 = (0x1e * extract<7:0>(v16311))
  t1103 = (0x1f * extract<7:0>(v16311))
  t1104 = (0x20 * extract<7:0>(v16311))
  t1105 = (0x21 * extract<7:0>(v16311))
  t1106 = (0x22 * extract<7:0>(v16311))
  t1107 = (0x23 * extract<7:0>(v16311))
  t1108 = (0x24 * extract<7:0>(v16311))
  t1109 = (0x25 * extract<7:0>(v16311))
  t1110 = (0x26 * extract<7:0>(v16311))
  t1111 = (0x27 * extract<7:0>(v16311))
  t1112 = (0x28 * extract<7:0>(v16311))
  t1113 = (0x29 * extract<7:0>(v16311))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14184eb47: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e370c8: mov rbp, rsp
    rbp = v2770;

    // 0x140e370d2: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x140e370da: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x140e37116: mov r8, rsi
    r8 = v2841;

    // 0x140e3713c: mov r13, rax
    r13 = v2870;

    // 0x140e37142: mov rsi, r13
    rsi = v2874;

    // 0x140e37155: imul rdi, rcx
    rdi = v2894;

    // 0x140e3718e: mov rsi, r13
    rsi = v2874;

    // 0x140e371a1: imul rdi, rcx
    rdi = v2984;

    // 0x140e371bc: mov rsi, r13
    rsi = v2874;

    // 0x140e371cf: imul rdi, rcx
    rdi = v3044;

    // 0x140e371ea: mov rsi, r13
    rsi = v2874;

    // 0x140e371fd: imul rdi, rcx
    rdi = v3104;

    // 0x140e37218: mov rsi, r13
    rsi = v2874;

    // 0x140e3722b: imul rdi, rcx
    rdi = v3164;

    // 0x140e37260: mov r9, rsi
    r9 = v3234;

    // 0x140e37263: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140e37299: mov rsi, r11
    rsi = v2792;

    // 0x140e372b7: sub rax, rdi
    rax = v3331;

    // 0x140e372cf: add r15, rdi
    r15 = v3307;

    // 0x140e37303: sub rax, rcx
    rax = v3416;

    // 0x140e37317: add rdx, rcx
    rdx = v3424;

    // 0x140e3731a: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140e37336: mov rdi, rax
    rdi = v3471;

    // 0x140e37339: mov r9, rax
    r9 = v3471;

    // 0x140e3733c: xor rdi, rsi
    rdi = v3473;

    // 0x140e37343: mov rcx, rdi
    rcx = v3486;

    // 0x140e3734a: mov rax, rdi
    rax = v3486;

    // 0x140e37361: mov r8, r9
    r8 = v3477;

    // 0x140e37364: xor r8, rdi
    r8 = v3522;

    // 0x140e3736b: mov rcx, r8
    rcx = v3533;

    // 0x140e37372: mov r12, r8
    r12 = v3533;

    // 0x140e37394: mov rdi, r9
    rdi = v3477;

    // 0x140e37397: mov r10, r9
    r10 = v3477;

    // 0x140e373a1: xor rdi, rsi
    rdi = v3584;

    // 0x140e373a8: mov rcx, rdi
    rcx = v3608;

    // 0x140e373af: mov r8, rdi
    r8 = v3608;

    // 0x140e373dd: lea rax, [r15 + rbp]
    rax = v2782;

    // 0x140e373f9: lea rax, [rdx + rbp]
    rax = v2782;

    // 0x140e37412: mov r15, r14
    r15 = v2822;

    // 0x140e37442: or r9, rcx
    r9 = v3639;

    // 0x140e37453: mov r9, r10
    r9 = v3588;

    // 0x140e37456: xor r9, r8
    r9 = v3827;

    // 0x140e3745d: mov rcx, r9
    rcx = v3838;

    // 0x140e37464: mov r10, r9
    r10 = v3838;

    // 0x140e37493: imul rax, rcx
    rax = v3803;

    // 0x140e374c0: sub r13, rcx
    r13 = v3954;

    // 0x140e374db: sub rsi, rcx
    rsi = v3987;

    // 0x140e374de: sub rsi, r13
    rsi = v3999;

    // 0x140e374f4: add r14, rcx
    r14 = v4033;

    // 0x140e374f7: add r14, r13
    r14 = v4041;

    // 0x140e374fe: add r14, rdi
    r14 = v4049;

    // 0x140e3753b: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3458;

    // 0x140e37542: mov rsi, r14
    rsi = v4129;

    // 0x140e37548: mov rcx, r14
    rcx = v4129;

    // 0x140e37559: mov rax, rdi
    rax = v4156;

    // 0x140e37567: mov r9, rdx
    r9 = v4169;

    // 0x140e37579: add r9, r10
    r9 = v4182;

    // 0x140e3757c: mov r10, r9
    r10 = v4197;

    // 0x140e3757f: add r9, rax
    r9 = v4162;

    // 0x140e3758c: mov r13, r9
    r13 = v4207;

    // 0x140e37592: mov rax, r9
    rax = v4207;

    // 0x140e37595: mov rbx, r9
    rbx = v4207;

    // 0x140e37598: add r9, r11
    r9 = v4215;

    // 0x140e3759b: add r13, r13
    r13 = v4219;

    // 0x140e3759e: mov r11, r9
    r11 = v4230;

    // 0x140e375a1: sub r9, r13
    r9 = v4230;

    // 0x140e375f0: mov rdi, rax
    rdi = v4334;

    // 0x140e37648: add r8, r15
    r8 = v4524;

    // 0x140e3764b: mov rax, rdi
    rax = v4506;

    // 0x140e37675: mov rax, qword ptr [rbp - 0xd0]
    rax = v3477;

    // 0x140e3767c: xor rax, rdx
    rax = v4570;

    // 0x140e37683: mov rcx, rax
    rcx = v4581;

    // 0x140e3768a: mov rdi, rax
    rdi = v4581;

    // 0x140e37699: add r13, rsi
    r13 = v4562;

    // 0x140e3769f: mov r8, rdi
    r8 = v4622;

    // 0x140e376a2: mov r10, qword ptr [rbp - 0xb8]
    r10 = v2673;

    // 0x140e376a9: mov r11, qword ptr [r10 + 0x88]
    r11 = v2058;

    // 0x140e376ba: mov rdi, r11
    rdi = v4633;

    // 0x140e376bd: xor rdi, rsi
    rdi = t1;

    // 0x140e376c0: imul rdi, rsi
    rdi = t2;

    // 0x140e376c4: mov rcx, rdi
    rcx = v4646;

    // 0x140e376c7: shr rcx, 0x3c
    rcx = t3;

    // 0x140e376cb: mov rax, rdi
    rax = v4646;

    // 0x140e376ce: shr rax, 0x20
    rax = t4;

    // 0x140e376d2: shr rax, cl
    rax = t5;

    // 0x140e376dc: mov r9, r8
    r9 = v4679;

    // 0x140e376e6: xor rax, rdi
    rax = t6;

    // 0x140e376e9: imul rax, rsi
    rax = t7;

    // 0x140e376f7: mov rdi, r11
    rdi = v4633;

    // 0x140e376fa: xor rdi, rsi
    rdi = t8;

    // 0x140e376fd: imul rdi, rsi
    rdi = t9;

    // 0x140e37701: mov rcx, rdi
    rcx = v4721;

    // 0x140e37704: shr rcx, 0x3c
    rcx = t10;

    // 0x140e37708: mov rdx, rdi
    rdx = v4721;

    // 0x140e3770b: shr rdx, 0x20
    rdx = t11;

    // 0x140e3770f: shr rdx, cl
    rdx = t12;

    // 0x140e37712: xor rdx, rdi
    rdx = t13;

    // 0x140e37715: imul rdx, rsi
    rdx = t14;

    // 0x140e37719: xor rdx, rax
    rdx = t15;

    // 0x140e37726: mov rdi, r11
    rdi = v4633;

    // 0x140e37729: xor rdi, rsi
    rdi = t16;

    // 0x140e3772c: imul rdi, rsi
    rdi = t17;

    // 0x140e37730: mov rcx, rdi
    rcx = v4779;

    // 0x140e37733: shr rcx, 0x3c
    rcx = t18;

    // 0x140e37737: mov r8, rdi
    r8 = v4779;

    // 0x140e3773a: shr r8, 0x20
    r8 = t19;

    // 0x140e3773e: shr r8, cl
    r8 = t20;

    // 0x140e3774b: xor rcx, rdx
    rcx = t21;

    // 0x140e3774e: xor r8, rdi
    r8 = t22;

    // 0x140e37751: imul r8, rsi
    r8 = t23;

    // 0x140e37755: xor r8, rax
    r8 = t24;

    // 0x140e37762: xor rdi, r8
    rdi = t25;

    // 0x140e37774: or rdi, rcx
    rdi = t26;

    // 0x140e37777: sete sil
    rsi = t27;

    // 0x140e37785: mov r8, r11
    r8 = v4633;

    // 0x140e37788: xor r8, rdi
    r8 = t28;

    // 0x140e3778b: imul r8, rdi
    r8 = t29;

    // 0x140e3778f: mov rcx, r8
    rcx = v4881;

    // 0x140e37792: shr rcx, 0x3c
    rcx = t30;

    // 0x140e37796: mov r9, r8
    r9 = v4881;

    // 0x140e37799: shr r9, 0x20
    r9 = t31;

    // 0x140e3779d: shr r9, cl
    r9 = t32;

    // 0x140e377a0: mov rcx, r10
    rcx = v4631;

    // 0x140e377a3: mov r10, qword ptr [r10]
    r10 = v2710;

    // 0x140e377ad: mov r10, qword ptr [rcx + 8]
    r10 = v2048;

    // 0x140e377b5: mov r10, qword ptr [rcx + 0x30]
    r10 = v2050;

    // 0x140e377c8: mov r10, qword ptr [rcx + 0x50]
    r10 = v2054;

    // 0x140e377d3: mov r10, qword ptr [rcx + 0xe8]
    r10 = v2051;

    // 0x140e377e1: mov r10, qword ptr [rcx + 0x150]
    r10 = v2403;

    // 0x140e377ef: mov r10, qword ptr [rcx + 0x158]
    r10 = v2059;

    // 0x140e377fd: mov r10, qword ptr [rcx + 0x170]
    r10 = v2049;

    // 0x140e37815: mov r10, qword ptr [rbp - 0x60]
    r10 = v2914;

    // 0x140e37819: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2944;

    // 0x140e37821: xor r9, r8
    r9 = t33;

    // 0x140e37824: imul r9, rdi
    r9 = t34;

    // 0x140e37828: xor r9, rax
    r9 = t35;

    // 0x140e37842: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3004;

    // 0x140e37846: mov rax, qword ptr [rax + rcx]
    rax = v5033;

    // 0x140e3785b: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3064;

    // 0x140e3785f: mov rax, qword ptr [rax + rcx]
    rax = v5033;

    // 0x140e37874: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3124;

    // 0x140e37878: mov r15, qword ptr [rax + rcx]
    r15 = v5033;

    // 0x140e37886: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3184;

    // 0x140e3788d: mov rax, qword ptr [rax + rcx]
    rax = v5033;

    // 0x140e37898: mov rax, qword ptr [rbp - 0x88]
    rax = v3675;

    // 0x140e3789f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3702;

    // 0x140e378a3: mov rax, qword ptr [rcx + rax]
    rax = v5033;

    // 0x140e378ab: mov rax, qword ptr [rbp - 0x80]
    rax = v3719;

    // 0x140e378af: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3746;

    // 0x140e378b3: mov r10, qword ptr [rcx + rax]
    r10 = v5033;

    // 0x140e378bc: sete al
    rax = t36;

    // 0x140e378bf: and eax, esi
    rax = t37;

    // 0x140e378c1: mov r8, rax
    r8 = v5159;

    // 0x140e378ce: mov rdi, r10
    rdi = v5152;

    // 0x140e378d8: mov rcx, rdi
    rcx = v5179;

    // 0x140e378df: mov rsi, rdi
    rsi = v5179;

    // 0x140e378e9: or r8d, dword ptr [rbp - 0x68]
    r8 = t38;

    // 0x140e378ed: mov r9, r8
    r9 = v5209;

    // 0x140e37905: mov rdi, r10
    rdi = v5152;

    // 0x140e3790f: mov rcx, rdi
    rcx = v5251;

    // 0x140e37916: mov r8, rdi
    r8 = v5251;

    // 0x140e37937: mov rbx, rax
    rbx = v5300;

    // 0x140e3794b: mov rdi, r10
    rdi = v5152;

    // 0x140e37955: mov rcx, rdi
    rcx = v5331;

    // 0x140e3795c: mov r8, rdi
    r8 = v5331;

    // 0x140e37981: imul rdx, r9
    rdx = t39;

    // 0x140e37985: mov rax, qword ptr [rbp - 0xa0]
    rax = v2794;

    // 0x140e37996: mov r14, rax
    r14 = v5402;

    // 0x140e37999: mov r12, qword ptr [rbp - 0x10]
    r12 = v3236;

    // 0x140e379ae: sub rax, rdx
    rax = t40;

    // 0x140e379b5: mov rcx, rbx
    rcx = v5307;

    // 0x140e379c8: mov r8, r10
    r8 = v5152;

    // 0x140e379d9: mov rcx, r8
    rcx = v5488;

    // 0x140e379e0: mov r9, r8
    r9 = v5488;

    // 0x140e379f1: mov rcx, r12
    rcx = v5421;

    // 0x140e37a1b: mov r9, rdi
    r9 = v5570;

    // 0x140e37a2c: mov r8, r10
    r8 = v5152;

    // 0x140e37a36: mov rcx, r8
    rcx = v5601;

    // 0x140e37a3d: mov r10, r8
    r10 = v5601;

    // 0x140e37a58: add rax, rdx
    rax = v5398;

    // 0x140e37a5b: mov rcx, r10
    rcx = v5641;

    // 0x140e37a5e: sub rcx, rax
    rcx = t41;

    // 0x140e37a6b: add rdi, rcx
    rdi = t42;

    // 0x140e37a7c: mov r8, r15
    r8 = v5112;

    // 0x140e37a86: mov rcx, r8
    rcx = v5702;

    // 0x140e37a8d: mov rdx, r8
    rdx = v5702;

    // 0x140e37a97: add rdi, rax
    rdi = v5659;

    // 0x140e37aab: mov r8, r15
    r8 = v5112;

    // 0x140e37ab5: mov rcx, r8
    rcx = v5761;

    // 0x140e37abc: mov rsi, r8
    rsi = v5761;

    // 0x140e37add: mov rbx, rax
    rbx = v5810;

    // 0x140e37af1: mov rdx, r15
    rdx = v5112;

    // 0x140e37afb: mov rcx, rdx
    rcx = v5841;

    // 0x140e37b02: mov r8, rdx
    r8 = v5841;

    // 0x140e37b2d: mov r12, r14
    r12 = v5419;

    // 0x140e37b30: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2843;

    // 0x140e37b40: sub rdx, rdi
    rdx = t43;

    // 0x140e37b4e: mov rax, rbx
    rax = v5817;

    // 0x140e37b63: mov r9, r15
    r9 = v5112;

    // 0x140e37b66: mov rbx, r15
    rbx = v5112;

    // 0x140e37b77: mov rcx, r9
    rcx = v5990;

    // 0x140e37b7e: mov r10, r9
    r10 = v5990;

    // 0x140e37bb3: mov r15, rcx
    r15 = v6063;

    // 0x140e37bc4: mov r8, rbx
    r8 = v5970;

    // 0x140e37bce: mov rcx, r8
    rcx = v6094;

    // 0x140e37bd5: mov r9, r8
    r9 = v6094;

    // 0x140e37bed: mov rax, r9
    rax = v6134;

    // 0x140e37bf0: sub rax, rdi
    rax = t44;

    // 0x140e37bf3: sub rax, rdx
    rax = v6154;

    // 0x140e37c00: add r9, rax
    r9 = t45;

    // 0x140e37c0d: mov r8, r11
    r8 = v4633;

    // 0x140e37c10: xor r8, rax
    r8 = t46;

    // 0x140e37c13: imul r8, rax
    r8 = t47;

    // 0x140e37c17: mov rcx, r8
    rcx = v6191;

    // 0x140e37c1a: shr rcx, 0x3c
    rcx = t48;

    // 0x140e37c1e: mov rsi, r8
    rsi = v6191;

    // 0x140e37c21: shr rsi, 0x20
    rsi = t49;

    // 0x140e37c25: shr rsi, cl
    rsi = t50;

    // 0x140e37c32: mov rbx, r11
    rbx = v4633;

    // 0x140e37c35: xor rbx, r10
    rbx = t51;

    // 0x140e37c38: imul rbx, r10
    rbx = t52;

    // 0x140e37c3c: mov rcx, rbx
    rcx = v6231;

    // 0x140e37c3f: shr rcx, 0x3c
    rcx = t53;

    // 0x140e37c43: mov r14, rbx
    r14 = v6231;

    // 0x140e37c46: shr r14, 0x20
    r14 = t54;

    // 0x140e37c4a: shr r14, cl
    r14 = t55;

    // 0x140e37c4d: xor rsi, r8
    rsi = t56;

    // 0x140e37c50: imul rsi, rax
    rsi = t57;

    // 0x140e37c54: xor r14, rbx
    r14 = t58;

    // 0x140e37c57: imul r14, r10
    r14 = t59;

    // 0x140e37c5b: xor r14, rsi
    r14 = t60;

    // 0x140e37c68: xor rax, r14
    rax = t61;

    // 0x140e37c75: mov r10, r11
    r10 = v4633;

    // 0x140e37c78: xor r10, r8
    r10 = t62;

    // 0x140e37c7b: imul r10, r8
    r10 = t63;

    // 0x140e37c7f: mov rcx, r10
    rcx = v6309;

    // 0x140e37c82: shr rcx, 0x3c
    rcx = t64;

    // 0x140e37c86: mov rbx, r10
    rbx = v6309;

    // 0x140e37c89: shr rbx, 0x20
    rbx = t65;

    // 0x140e37c8d: shr rbx, cl
    rbx = t66;

    // 0x140e37c90: xor rbx, r10
    rbx = t67;

    // 0x140e37c93: imul rbx, r8
    rbx = t68;

    // 0x140e37c97: xor rbx, rsi
    rbx = t69;

    // 0x140e37ca4: xor r8, rbx
    r8 = t70;

    // 0x140e37cb1: mov rbx, r11
    rbx = v4633;

    // 0x140e37cb4: xor rbx, r10
    rbx = t71;

    // 0x140e37cb7: imul rbx, r10
    rbx = t72;

    // 0x140e37cbb: mov rcx, rbx
    rcx = v6376;

    // 0x140e37cbe: shr rcx, 0x3c
    rcx = t73;

    // 0x140e37cc2: mov r14, rbx
    r14 = v6376;

    // 0x140e37cc5: shr r14, 0x20
    r14 = t74;

    // 0x140e37cc9: shr r14, cl
    r14 = t75;

    // 0x140e37ccc: or r8, rax
    r8 = t76;

    // 0x140e37ccf: xor r14, rbx
    r14 = t77;

    // 0x140e37cd2: imul r14, r10
    r14 = t78;

    // 0x140e37cd6: xor r14, rsi
    r14 = t79;

    // 0x140e37ce3: xor rcx, r14
    rcx = t80;

    // 0x140e37cea: mov r15, r12
    r15 = v5910;

    // 0x140e37cf0: mov r14, qword ptr [rbp - 0x28]
    r14 = v2822;

    // 0x140e37cfb: add r12, rdi
    r12 = v5731;

    // 0x140e37d08: sub rax, r12
    rax = t81;

    // 0x140e37d17: or rcx, r8
    rcx = t82;

    // 0x140e37d1f: sete cl
    rcx = t83;

    // 0x140e37d25: mov rbx, rcx
    rbx = v6504;

    // 0x140e37d36: mov r10, r11
    r10 = v4633;

    // 0x140e37d39: xor r10, r8
    r10 = t84;

    // 0x140e37d3c: imul r10, r8
    r10 = t85;

    // 0x140e37d40: mov rcx, r10
    rcx = v6535;

    // 0x140e37d43: shr rcx, 0x3c
    rcx = t86;

    // 0x140e37d47: mov r14, r10
    r14 = v6535;

    // 0x140e37d4a: shr r14, 0x20
    r14 = t87;

    // 0x140e37d4e: shr r14, cl
    r14 = t88;

    // 0x140e37d51: xor r14, r10
    r14 = t89;

    // 0x140e37d54: imul r14, r8
    r14 = t90;

    // 0x140e37d58: xor r14, rsi
    r14 = t91;

    // 0x140e37d5f: mov rcx, r14
    rcx = v6575;

    // 0x140e37d62: sub rcx, rdi
    rcx = t92;

    // 0x140e37d65: sub rcx, rdx
    rcx = v6595;

    // 0x140e37d68: sub rcx, r9
    rcx = v6603;

    // 0x140e37d6b: sub rcx, rax
    rcx = v6611;

    // 0x140e37d78: add rdx, rcx
    rdx = t93;

    // 0x140e37d7b: add r12, qword ptr [rbp - 0xb0]
    r12 = t94;

    // 0x140e37d82: add r12, rax
    r12 = v6637;

    // 0x140e37d89: add r12, rdx
    r12 = v6645;

    // 0x140e37d98: mov ecx, r11d
    rcx = t95;

    // 0x140e37d9b: and ecx, esi
    rcx = t96;

    // 0x140e37d9d: add ecx, ecx
    rcx = t97;

    // 0x140e37d9f: lea r8d, [r11 + rsi]
    r8 = t98;

    // 0x140e37da8: and r8d, eax
    r8 = t99;

    // 0x140e37dab: neg ecx
    rcx = t100;

    // 0x140e37dad: lea edx, [r11 + rcx]
    rdx = t101;

    // 0x140e37db1: add edx, 0x457c7
    rdx = t102;

    // 0x140e37db7: and edx, eax
    rdx = t103;

    // 0x140e37db9: mov rdi, r11
    rdi = v4633;

    // 0x140e37dbc: shr rdi, 0x17
    rdi = t104;

    // 0x140e37dc0: mov rcx, r11
    rcx = v4633;

    // 0x140e37dc3: shr rcx, 0x16
    rcx = t105;

    // 0x140e37dc7: and ecx, 0x3481c0
    rcx = t106;

    // 0x140e37dd2: setb bl
    rbx = t107;

    // 0x140e37dda: seta sil
    rsi = t108;

    // 0x140e37de8: mov r9, qword ptr [rbp - 0x40]
    r9 = v4061;

    // 0x140e37df0: add edi, ebx
    rdi = t109;

    // 0x140e37df8: lea r9d, [rdi + r10]
    r9 = t110;

    // 0x140e37dfc: mov r8d, r9d
    r8 = t110;

    // 0x140e37dff: and r8d, eax
    r8 = t111;

    // 0x140e37e02: sub r9d, ecx
    r9 = t112;

    // 0x140e37e05: sub r9d, esi
    r9 = t113;

    // 0x140e37e08: and eax, r9d
    rax = t114;

    // 0x140e37e0b: shl r9, 0x17
    r9 = t115;

    // 0x140e37e0f: or rdx, r9
    rdx = t116;

    // 0x140e37e19: mov r9, r11
    r9 = v4633;

    // 0x140e37e1c: shr r9, 0x2e
    r9 = t117;

    // 0x140e37e20: shr r11, 0x2d
    r11 = t118;

    // 0x140e37e24: and r11d, 0x22c24
    r11 = t119;

    // 0x140e37e31: setb r13b
    r13 = t120;

    // 0x140e37e3e: sete r14b
    r14 = t121;

    // 0x140e37e42: and r14d, ebx
    r14 = t122;

    // 0x140e37e45: or r14d, r13d
    r14 = t123;

    // 0x140e37e48: or ecx, esi
    rcx = t124;

    // 0x140e37e4a: neg ecx
    rcx = t125;

    // 0x140e37e54: sete dil
    rdi = t126;

    // 0x140e37e58: and edi, esi
    rdi = t127;

    // 0x140e37e5f: seta cl
    rcx = t128;

    // 0x140e37e62: or ecx, edi
    rcx = t129;

    // 0x140e37e64: or ecx, r11d
    rcx = t130;

    // 0x140e37e67: add r14d, r9d
    r14 = t131;

    // 0x140e37e6a: sub r14d, ecx
    r14 = t132;

    // 0x140e37e77: and rdx, rax
    rdx = t133;

    // 0x140e37e7a: add r14d, 0x11612
    r14 = t134;

    // 0x140e37e81: shl r14, 0x2e
    r14 = t135;

    // 0x140e37e85: or rdx, r14
    rdx = t136;

    // 0x140e37e88: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4925;

    // 0x140e37e8c: sub rcx, rdx
    rcx = t137;

    // 0x140e37e8f: mov rax, rcx
    rax = v7089;

    // 0x140e37e92: mov rsi, rcx
    rsi = v7089;

    // 0x140e37e95: imul rax, qword ptr [rbp - 0x58]
    rax = t138;

    // 0x140e37e9a: add rdx, rax
    rdx = t139;

    // 0x140e37e9d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5570;

    // 0x140e37ea1: or rcx, qword ptr [rbp - 0x60]
    rcx = v5423;

    // 0x140e37ea5: mov rdi, rcx
    rdi = v7115;

    // 0x140e37eb5: mov r11, qword ptr [rbp - 0x18]
    r11 = v5135;

    // 0x140e37ebc: sub r11, rdx
    r11 = t140;

    // 0x140e37ec3: add rax, r11
    rax = v7101;

    // 0x140e37ec6: sub rsi, rax
    rsi = t141;

    // 0x140e37ec9: mov rax, qword ptr [rbp - 0x20]
    rax = v6063;

    // 0x140e37ecd: or rax, qword ptr [rbp - 0x10]
    rax = v5931;

    // 0x140e37ed9: mov rax, qword ptr [rbp - 0xc0]
    rax = v5003;

    // 0x140e37ee0: sub rax, rdx
    rax = t142;

    // 0x140e37ee3: sub rax, rsi
    rax = v7215;

    // 0x140e37ee6: sub rax, r11
    rax = v7223;

    // 0x140e37ee9: add r11, rdx
    r11 = v7105;

    // 0x140e37eec: add r11, rsi
    r11 = v7239;

    // 0x140e37eef: mov r15, qword ptr [rbp - 0x28]
    r15 = v6504;

    // 0x140e37ef3: or r15, qword ptr [rbp - 0x48]
    r15 = v6476;

    // 0x140e37efb: add r11, rax
    r11 = v7247;

    // 0x140e37f03: mov r9, qword ptr [rbp - 0xe8]
    r9 = v4633;

    // 0x140e37f0a: mov eax, r9d
    rax = t143;

    // 0x140e37f0d: and eax, edx
    rax = t144;

    // 0x140e37f0f: add eax, eax
    rax = t145;

    // 0x140e37f11: lea esi, [r9 + rdx]
    rsi = t146;

    // 0x140e37f1b: and esi, r13d
    rsi = t147;

    // 0x140e37f1e: neg eax
    rax = t148;

    // 0x140e37f20: lea r8d, [r9 + rax]
    r8 = t149;

    // 0x140e37f24: add r8d, 0x82a8c
    r8 = t150;

    // 0x140e37f2b: and r8d, r13d
    r8 = t151;

    // 0x140e37f2e: mov rdi, r9
    rdi = v7278;

    // 0x140e37f31: shr rdi, 0x1a
    rdi = t152;

    // 0x140e37f35: mov rcx, r9
    rcx = v7278;

    // 0x140e37f38: shr rcx, 0x19
    rcx = t153;

    // 0x140e37f3c: and ecx, 0x8860ba
    rcx = t154;

    // 0x140e37f47: setb r12b
    r12 = t155;

    // 0x140e37f50: seta dl
    rdx = t156;

    // 0x140e37f53: add edi, r12d
    rdi = t157;

    // 0x140e37f5b: lea r10d, [rdi + rbx]
    r10 = t158;

    // 0x140e37f5f: mov r14d, r10d
    r14 = t158;

    // 0x140e37f62: sub r10d, ecx
    r10 = t159;

    // 0x140e37f65: sub r10d, edx
    r10 = t160;

    // 0x140e37f68: mov esi, r10d
    rsi = t160;

    // 0x140e37f6b: shl r10, 0x1a
    r10 = t161;

    // 0x140e37f6f: or r8, r10
    r8 = t162;

    // 0x140e37f72: and r14d, r13d
    r14 = t163;

    // 0x140e37f75: and esi, r13d
    rsi = t164;

    // 0x140e37f78: mov r13, r9
    r13 = v7278;

    // 0x140e37f7b: shr r13, 0x34
    r13 = t165;

    // 0x140e37f7f: mov r10, r9
    r10 = v7278;

    // 0x140e37f82: shr r10, 0x33
    r10 = t166;

    // 0x140e37f86: and r10d, 0x7c8
    r10 = t167;

    // 0x140e37f95: sete al
    rax = t168;

    // 0x140e37f98: and eax, r12d
    rax = t169;

    // 0x140e37fa0: setb dil
    rdi = t170;

    // 0x140e37fa4: or edi, eax
    rdi = t171;

    // 0x140e37fa8: or ecx, edx
    rcx = t172;

    // 0x140e37faa: sete al
    rax = t173;

    // 0x140e37fad: and eax, edx
    rax = t174;

    // 0x140e37fb4: seta cl
    rcx = t175;

    // 0x140e37fb7: or ecx, eax
    rcx = t176;

    // 0x140e37fb9: or ecx, r10d
    rcx = t177;

    // 0x140e37fbc: add edi, r13d
    rdi = t178;

    // 0x140e37fbf: sub edi, ecx
    rdi = t179;

    // 0x140e37fc1: add edi, 0x3e4
    rdi = t180;

    // 0x140e37fc7: shl rdi, 0x34
    rdi = t181;

    // 0x140e37fd5: and r8, rax
    r8 = t182;

    // 0x140e37fd8: or r8, rdi
    r8 = t183;

    // 0x140e37fdb: mov rsi, qword ptr [rbp - 0x118]
    rsi = v5546;

    // 0x140e37fe9: mov r13, qword ptr [rbp - 0x10]
    r13 = v5931;

    // 0x140e37fed: or r13, r15
    r13 = v7257;

    // 0x140e37ff0: or r13, qword ptr [rbp - 0x20]
    r13 = v6063;

    // 0x140e37ff8: mov dil, byte ptr [rbp - 0x70]
    rdi = t184;

    // 0x140e37ffc: mov eax, edi
    rax = t185;

    // 0x140e38001: or al, bl
    rax = t186;

    // 0x140e3800f: setne al
    rax = t187;

    // 0x140e38012: mov r10, qword ptr [rbp - 0xf8]
    r10 = v6039;

    // 0x140e38020: or al, bl
    rax = t187;

    // 0x140e38027: or rdx, r13
    rdx = v7744;

    // 0x140e3802a: mov rax, qword ptr [rbp - 0xa8]
    rax = v4938;

    // 0x140e38031: sub rax, r8
    rax = t188;

    // 0x140e38034: imul rax, rdx
    rax = v7755;

    // 0x140e38038: add rax, r8
    rax = t189;

    // 0x140e38042: mov r13, qword ptr [rbp - 0x30]
    r13 = v4951;

    // 0x140e38046: mov rsi, qword ptr [rbp - 0x128]
    rsi = v5118;

    // 0x140e38056: or dil, bl
    rdi = t190;

    // 0x140e38060: setne al
    rax = t191;

    // 0x140e38063: or al, bl
    rax = t191;

    // 0x140e38065: and al, dil
    rax = t191;

    // 0x140e3806b: or rax, r15
    rax = v7830;

    // 0x140e3806e: mov rdi, r13
    rdi = v7790;

    // 0x140e38071: imul rdi, rax
    rdi = v7839;

    // 0x140e38075: mov r10, rax
    r10 = v7832;

    // 0x140e38086: sub r8, r9
    r8 = t192;

    // 0x140e3808e: mov r13, qword ptr [rbp - 0x108]
    r13 = v5112;

    // 0x140e38095: sub r13, r9
    r13 = t193;

    // 0x140e38098: sub r13, r8
    r13 = v7891;

    // 0x140e380a0: add r13, r8
    r13 = v7885;

    // 0x140e380a3: add r9, r13
    r9 = v7278;

    // 0x140e380ad: add r13, r9
    r13 = v7919;

    // 0x140e380b0: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5135;

    // 0x140e380b4: mov r14, rdi
    r14 = v7947;

    // 0x140e380d6: mov r9, rdi
    r9 = v7947;

    // 0x140e380e2: mov rdi, qword ptr [rbp - 0x130]
    rdi = v4964;

    // 0x140e380e9: sub rdi, r9
    rdi = t194;

    // 0x140e380ec: imul rdi, r10
    rdi = v8014;

    // 0x140e380f0: add rdi, r9
    rdi = t195;

    // 0x140e38156: mov rax, qword ptr [rbp - 0xf0]
    rax = v6657;

    // 0x140e3815d: lea rax, [r8 + rax - 0x216af]
    rax = t196;

    // 0x140e38169: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2673;

    // 0x140e38179: mov rax, qword ptr [rbp - 0xa8]
    rax = v7767;

    // 0x140e38185: mov rax, qword ptr [rbp - 0x30]
    rax = v7858;

    // 0x140e381b4: or rsi, r9
    rsi = v8266;

    // 0x140e381b7: mov r8, qword ptr [rbp - 0x138]
    r8 = v4977;

    // 0x140e381be: sub r8, rsi
    r8 = t197;

    // 0x140e381c1: imul r8, rdx
    r8 = v8297;

    // 0x140e381c5: add r8, rsi
    r8 = t198;

    // 0x140e381e1: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3458;

    // 0x140e381eb: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5570;

    // 0x140e381ef: or rcx, rbx
    rcx = v7705;

    // 0x140e38200: mov r10, r9
    r10 = v8339;

    // 0x140e38203: imul rcx, r8
    rcx = v8358;

    // 0x140e3820a: mov r8, rdx
    r8 = v8366;

    // 0x140e38210: mov r14, qword ptr [rbp - 0x140]
    r14 = v4990;

    // 0x140e38217: imul r9d, r14d, 0xd3cde8f7
    r9 = t199;

    // 0x140e3821e: add r9, r8
    r9 = v8387;

    // 0x140e38221: add r8, qword ptr [rbp - 0x158]
    r8 = v4506;

    // 0x140e3822e: mov r13, qword ptr [rbp - 0x38]
    r13 = v7191;

    // 0x140e38236: sub r8, r9
    r8 = v8399;

    // 0x140e38239: sub rdx, r9
    rdx = v8407;

    // 0x140e3823c: add rcx, r9
    rcx = v8415;

    // 0x140e3823f: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6476;

    // 0x140e38247: sub rdx, r8
    rdx = v8437;

    // 0x140e3824a: add rcx, r8
    rcx = v8445;

    // 0x140e3825a: mov r15, qword ptr [rbp - 0x28]
    r15 = v6504;

    // 0x140e3826c: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3477;

    // 0x140e38273: mov r10, r11
    r10 = v8493;

    // 0x140e38276: xor r10, r9
    r10 = v8491;

    // 0x140e3827d: mov rcx, r10
    rcx = v8504;

    // 0x140e38284: mov rsi, r10
    rsi = v8504;

    // 0x140e3828b: shr rsi, cl
    rsi = v8519;

    // 0x140e3828e: add r8, rdx
    r8 = v8487;

    // 0x140e382aa: mov r9, r11
    r9 = v8493;

    // 0x140e382ad: xor r9, rdx
    r9 = v8563;

    // 0x140e382b4: mov rcx, r9
    rcx = v8574;

    // 0x140e382bb: mov r8, r9
    r8 = v8574;

    // 0x140e382c2: shr r8, cl
    r8 = v8589;

    // 0x140e382ea: sub rsi, r14
    rsi = t200;

    // 0x140e382f7: add rdx, rsi
    rdx = t201;

    // 0x140e382fa: mov r10, qword ptr [rbp - 0x58]
    r10 = v5209;

    // 0x140e382fe: imul rdx, r10
    rdx = t202;

    // 0x140e3830c: imul rcx, r14
    rcx = t203;

    // 0x140e38310: sub rcx, rdx
    rcx = t204;

    // 0x140e38313: mov rax, qword ptr [rbp - 0x40]
    rax = v7115;

    // 0x140e3831b: lea rsi, [rdx + r14]
    rsi = t205;

    // 0x140e3831f: add rdx, rcx
    rdx = v8656;

    // 0x140e38322: neg rdx
    rdx = t206;

    // 0x140e38325: mov r8, rdx
    r8 = v8690;

    // 0x140e38328: sub r8, r14
    r8 = t207;

    // 0x140e3832b: add r8, qword ptr [rbp - 0x148]
    r8 = t208;

    // 0x140e3833c: imul r9, r14
    r9 = t209;

    // 0x140e38340: add rcx, rsi
    rcx = v8680;

    // 0x140e38347: sub rdx, r8
    rdx = v8690;

    // 0x140e3834a: add rcx, r8
    rcx = v8722;

    // 0x140e3834d: add r9, rdx
    r9 = t210;

    // 0x140e38354: mov r14, rdi
    r14 = v8453;

    // 0x140e38357: sub r9, rdx
    r9 = v8750;

    // 0x140e3835a: add rcx, rdx
    rcx = v8742;

    // 0x140e38361: add rcx, r9
    rcx = v8772;

    // 0x140e3836c: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5003;

    // 0x140e38373: mov rdx, qword ptr [rbp - 0x150]
    rdx = v5095;

    // 0x140e3837a: sub rcx, rdx
    rcx = t211;

    // 0x140e3837d: imul rcx, qword ptr [rbp - 0x98]
    rcx = v8807;

    // 0x140e38385: add rcx, rdx
    rcx = t212;

    // 0x140e3839a: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2794;

    // 0x140e383aa: mov r8, qword ptr [rbp - 0x160]
    r8 = v5016;

    // 0x140e383b1: mov rsi, r8
    rsi = v8864;

    // 0x140e383b4: and rsi, 0xffffffffffffff00
    rsi = t213;

    // 0x140e383be: or rdx, rsi
    rdx = t214;

    // 0x140e383c1: sub r8, rdx
    r8 = t215;

    // 0x140e383c4: mov rsi, r10
    rsi = v8654;

    // 0x140e383c7: mov r11, r10
    r11 = v8654;

    // 0x140e383ca: imul rsi, r8
    rsi = t216;

    // 0x140e383ce: mov r10, qword ptr [rbp - 0x88]
    r10 = v5152;

    // 0x140e383d5: mov rdi, r10
    rdi = v8900;

    // 0x140e383d8: sub rdi, rdx
    rdi = t217;

    // 0x140e383db: sub rdi, rsi
    rdi = t218;

    // 0x140e383e2: add rdx, rsi
    rdx = t219;

    // 0x140e383e5: sub r8, rsi
    r8 = t220;

    // 0x140e383e8: add rdx, rdi
    rdx = v8924;

    // 0x140e383eb: sub r8, rdi
    r8 = v8932;

    // 0x140e383f3: add r8, rdx
    r8 = v8940;

    // 0x140e383fe: mov r8, qword ptr [rbp - 0x168]
    r8 = v4679;

    // 0x140e38405: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4912;

    // 0x140e38421: mov rdi, r10
    rdi = v8900;

    // 0x140e38427: sub rdi, rsi
    rdi = v9001;

    // 0x140e3842a: mov r10, rdi
    r10 = v9009;

    // 0x140e3843a: add r8, rsi
    r8 = v8979;

    // 0x140e3843d: mov r10, qword ptr [rbp - 0x78]
    r10 = v6575;

    // 0x140e38441: sub r10, r8
    r10 = t221;

    // 0x140e38448: sub r10, rdi
    r10 = v9039;

    // 0x140e38455: add r8, r10
    r8 = t222;

    // 0x140e38458: add rsi, rdx
    rsi = v8983;

    // 0x140e3845b: add rsi, rdi
    rsi = v9069;

    // 0x140e3846f: add rdx, r8
    rdx = v9087;

    // 0x140e3847a: mov rsi, r9
    rsi = v8981;

    // 0x140e38480: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5641;

    // 0x140e384ab: add rcx, rdx
    rcx = v9158;

    // 0x140e384c9: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3238;

    // 0x140e384e0: add rdx, rcx
    rdx = v9215;

    // 0x140e384ed: mov r9, r11
    r9 = v8894;

    // 0x140e384f0: imul rcx, r11
    rcx = t223;

    // 0x140e38506: add rdx, rcx
    rdx = t224;

    // 0x140e3850e: sub rcx, rdx
    rcx = v9235;

    // 0x140e3851b: add rsi, rcx
    rsi = t225;

    // 0x140e38522: sub rcx, rsi
    rcx = v9264;

    // 0x140e3852f: add rdi, rcx
    rdi = t226;

    // 0x140e38536: sub rcx, rdi
    rcx = v9286;

    // 0x140e38543: add r8, rcx
    r8 = t227;

    // 0x140e38554: imul r9, rax
    r9 = t228;

    // 0x140e38558: sub rcx, r8
    rcx = v9308;

    // 0x140e3855b: add rcx, rax
    rcx = t229;

    // 0x140e38562: add r9, r10
    r9 = t230;

    // 0x140e38565: add r9, rdx
    r9 = v9356;

    // 0x140e38568: add r9, rsi
    r9 = v9364;

    // 0x140e3856b: add r9, rdi
    r9 = v9372;

    // 0x140e3856e: add r9, r8
    r9 = v9380;

    // 0x140e38571: add r9, rcx
    r9 = v9388;

    // 0x140e3857e: add rcx, r9
    rcx = t231;

    // 0x140e38581: add rcx, qword ptr [rbp - 0x18]
    rcx = t232;

    // 0x140e3858c: pop rbp
    rbp = v2057;

    // 0x140e370c8: mov rbp, rsp
    rbp = v9435;

    // 0x140e370d2: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x140e370da: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9099;

    // 0x140e37116: mov r8, rsi
    r8 = v9506;

    // 0x140e3713c: mov r13, rax
    r13 = v9535;

    // 0x140e37142: mov rsi, r13
    rsi = v9539;

    // 0x140e37155: imul rdi, rcx
    rdi = v9559;

    // 0x140e3718e: mov rsi, r13
    rsi = v9539;

    // 0x140e371a1: imul rdi, rcx
    rdi = v9649;

    // 0x140e371bc: mov rsi, r13
    rsi = v9539;

    // 0x140e371cf: imul rdi, rcx
    rdi = v9709;

    // 0x140e371ea: mov rsi, r13
    rsi = v9539;

    // 0x140e371fd: imul rdi, rcx
    rdi = v9769;

    // 0x140e37218: mov rsi, r13
    rsi = v9539;

    // 0x140e3722b: imul rdi, rcx
    rdi = v9829;

    // 0x140e37260: mov r9, rsi
    r9 = v9899;

    // 0x140e37263: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140e37299: mov rsi, r11
    rsi = v9457;

    // 0x140e3729f: imul rdi, r9
    rdi = v9954;

    // 0x140e372cf: add r15, rdi
    r15 = v9972;

    // 0x140e372ff: imul rcx, r9
    rcx = v10064;

    // 0x140e37317: add rdx, rcx
    rdx = v10089;

    // 0x140e3731a: mov rax, qword ptr [r12 + 0xf0]
    rax = v8533;

    // 0x140e37336: mov rdi, rax
    rdi = v10136;

    // 0x140e37339: mov r9, rax
    r9 = v10136;

    // 0x140e3733c: xor rdi, rsi
    rdi = v10138;

    // 0x140e37343: mov rcx, rdi
    rcx = v10151;

    // 0x140e3734a: mov rax, rdi
    rax = v10151;

    // 0x140e37361: mov r8, r9
    r8 = v10142;

    // 0x140e37364: xor r8, rdi
    r8 = v10187;

    // 0x140e3736b: mov rcx, r8
    rcx = v10198;

    // 0x140e37372: mov r12, r8
    r12 = v10198;

    // 0x140e37394: mov rdi, r9
    rdi = v10142;

    // 0x140e37397: mov r10, r9
    r10 = v10142;

    // 0x140e373a1: xor rdi, rsi
    rdi = v10249;

    // 0x140e373a8: mov rcx, rdi
    rcx = v10273;

    // 0x140e373af: mov r8, rdi
    r8 = v10273;

    // 0x140e37412: mov r15, r14
    r15 = v9487;

    // 0x140e37442: or r9, rcx
    r9 = v10304;

    // 0x140e37453: mov r9, r10
    r9 = v10253;

    // 0x140e37456: xor r9, r8
    r9 = v10492;

    // 0x140e3745d: mov rcx, r9
    rcx = v10503;

    // 0x140e37464: mov r10, r9
    r10 = v10503;

    // 0x140e37493: imul rax, rcx
    rax = v10468;

    // 0x140e374b8: imul rcx, qword ptr [rbp - 0x10]
    rcx = v10607;

    // 0x140e374de: sub rsi, r13
    rsi = v10664;

    // 0x140e374f7: add r14, r13
    r14 = v10706;

    // 0x140e374fe: add r14, rdi
    r14 = v10714;

    // 0x140e3753b: mov r14, qword ptr [rbp - 0xc8]
    r14 = v10123;

    // 0x140e37542: mov rsi, r14
    rsi = v10794;

    // 0x140e37548: mov rcx, r14
    rcx = v10794;

    // 0x140e37559: mov rax, rdi
    rax = v10821;

    // 0x140e37567: mov r9, rdx
    r9 = v10834;

    // 0x140e37579: add r9, r10
    r9 = v10847;

    // 0x140e3757c: mov r10, r9
    r10 = v10862;

    // 0x140e3757f: add r9, rax
    r9 = v10827;

    // 0x140e3758c: mov r13, r9
    r13 = v10872;

    // 0x140e37592: mov rax, r9
    rax = v10872;

    // 0x140e37595: mov rbx, r9
    rbx = v10872;

    // 0x140e37598: add r9, r11
    r9 = v10880;

    // 0x140e3759b: add r13, r13
    r13 = v10884;

    // 0x140e3759e: mov r11, r9
    r11 = v10895;

    // 0x140e375a1: sub r9, r13
    r9 = v10895;

    // 0x140e375cb: imul r15, qword ptr [rbp - 0x10]
    r15 = v10784;

    // 0x140e375f0: mov rdi, rax
    rdi = v10999;

    // 0x140e3764b: mov rax, rdi
    rax = v11171;

    // 0x140e37675: mov rax, qword ptr [rbp - 0xd0]
    rax = v10142;

    // 0x140e3767c: xor rax, rdx
    rax = v11235;

    // 0x140e37683: mov rcx, rax
    rcx = v11246;

    // 0x140e3768a: mov rdi, rax
    rdi = v11246;

    // 0x140e37699: add r13, rsi
    r13 = v11227;

    // 0x140e3769f: mov r8, rdi
    r8 = v11287;

    // 0x140e376a2: mov r10, qword ptr [rbp - 0xb8]
    r10 = v8184;

    // 0x140e376a9: mov r11, qword ptr [r10 + 0x88]
    r11 = v7939;

    // 0x140e376ba: mov rdi, r11
    rdi = v11298;

    // 0x140e376bd: xor rdi, rsi
    rdi = t233;

    // 0x140e376c0: imul rdi, rsi
    rdi = t234;

    // 0x140e376c4: mov rcx, rdi
    rcx = v11311;

    // 0x140e376c7: shr rcx, 0x3c
    rcx = t235;

    // 0x140e376cb: mov rax, rdi
    rax = v11311;

    // 0x140e376ce: shr rax, 0x20
    rax = t236;

    // 0x140e376d2: shr rax, cl
    rax = t237;

    // 0x140e376dc: mov r9, r8
    r9 = v11344;

    // 0x140e376e6: xor rax, rdi
    rax = t238;

    // 0x140e376e9: imul rax, rsi
    rax = t239;

    // 0x140e376f7: mov rdi, r11
    rdi = v11298;

    // 0x140e376fa: xor rdi, rsi
    rdi = t240;

    // 0x140e376fd: imul rdi, rsi
    rdi = t241;

    // 0x140e37701: mov rcx, rdi
    rcx = v11386;

    // 0x140e37704: shr rcx, 0x3c
    rcx = t242;

    // 0x140e37708: mov rdx, rdi
    rdx = v11386;

    // 0x140e3770b: shr rdx, 0x20
    rdx = t243;

    // 0x140e3770f: shr rdx, cl
    rdx = t244;

    // 0x140e37712: xor rdx, rdi
    rdx = t245;

    // 0x140e37715: imul rdx, rsi
    rdx = t246;

    // 0x140e37719: xor rdx, rax
    rdx = t247;

    // 0x140e37726: mov rdi, r11
    rdi = v11298;

    // 0x140e37729: xor rdi, rsi
    rdi = t248;

    // 0x140e3772c: imul rdi, rsi
    rdi = t249;

    // 0x140e37730: mov rcx, rdi
    rcx = v11444;

    // 0x140e37733: shr rcx, 0x3c
    rcx = t250;

    // 0x140e37737: mov r8, rdi
    r8 = v11444;

    // 0x140e3773a: shr r8, 0x20
    r8 = t251;

    // 0x140e3773e: shr r8, cl
    r8 = t252;

    // 0x140e3774b: xor rcx, rdx
    rcx = t253;

    // 0x140e3774e: xor r8, rdi
    r8 = t254;

    // 0x140e37751: imul r8, rsi
    r8 = t255;

    // 0x140e37755: xor r8, rax
    r8 = t256;

    // 0x140e37762: xor rdi, r8
    rdi = t257;

    // 0x140e37774: or rdi, rcx
    rdi = t258;

    // 0x140e37777: sete sil
    rsi = t259;

    // 0x140e37785: mov r8, r11
    r8 = v11298;

    // 0x140e37788: xor r8, rdi
    r8 = t260;

    // 0x140e3778b: imul r8, rdi
    r8 = t261;

    // 0x140e3778f: mov rcx, r8
    rcx = v11546;

    // 0x140e37792: shr rcx, 0x3c
    rcx = t262;

    // 0x140e37796: mov r9, r8
    r9 = v11546;

    // 0x140e37799: shr r9, 0x20
    r9 = t263;

    // 0x140e3779d: shr r9, cl
    r9 = t264;

    // 0x140e377a0: mov rcx, r10
    rcx = v11296;

    // 0x140e377a3: mov r10, qword ptr [r10]
    r10 = v8171;

    // 0x140e377ad: mov r10, qword ptr [rcx + 8]
    r10 = v7268;

    // 0x140e377b5: mov r10, qword ptr [rcx + 0x30]
    r10 = v8208;

    // 0x140e377c0: mov r10, qword ptr [rcx + 0x48]
    r10 = v8221;

    // 0x140e377c8: mov r10, qword ptr [rcx + 0x50]
    r10 = v8026;

    // 0x140e377d3: mov r10, qword ptr [rcx + 0xe8]
    r10 = v8309;

    // 0x140e377e1: mov r10, qword ptr [rcx + 0x150]
    r10 = v8784;

    // 0x140e377ef: mov r10, qword ptr [rcx + 0x158]
    r10 = v8819;

    // 0x140e377fd: mov r10, qword ptr [rcx + 0x170]
    r10 = v8960;

    // 0x140e37815: mov r10, qword ptr [rbp - 0x60]
    r10 = v9579;

    // 0x140e37819: mov rbx, qword ptr [rbp - 0x58]
    rbx = v9609;

    // 0x140e37821: xor r9, r8
    r9 = t265;

    // 0x140e37824: imul r9, rdi
    r9 = t266;

    // 0x140e37828: xor r9, rax
    r9 = t267;

    // 0x140e37842: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9669;

    // 0x140e37846: mov rax, qword ptr [rax + rcx]
    rax = v11698;

    // 0x140e3785b: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9729;

    // 0x140e3785f: mov rax, qword ptr [rax + rcx]
    rax = v11698;

    // 0x140e37874: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9789;

    // 0x140e37878: mov r15, qword ptr [rax + rcx]
    r15 = v11698;

    // 0x140e37886: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9849;

    // 0x140e3788d: mov rax, qword ptr [rax + rcx]
    rax = v11698;

    // 0x140e37898: mov rax, qword ptr [rbp - 0x88]
    rax = v10340;

    // 0x140e3789f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v10367;

    // 0x140e378ab: mov rax, qword ptr [rbp - 0x80]
    rax = v10384;

    // 0x140e378af: mov rcx, qword ptr [rbp - 0x70]
    rcx = v10411;

    // 0x140e378bc: sete al
    rax = t268;

    // 0x140e378bf: and eax, esi
    rax = t269;

    // 0x140e378c1: mov r8, rax
    r8 = v11824;

    // 0x140e378ce: mov rdi, r10
    rdi = v11817;

    // 0x140e378d1: xor rdi, rax
    rdi = v11833;

    // 0x140e378d8: mov rcx, rdi
    rcx = v11844;

    // 0x140e378df: mov rsi, rdi
    rsi = v11844;

    // 0x140e378e9: or r8d, dword ptr [rbp - 0x68]
    r8 = t270;

    // 0x140e378ed: mov r9, r8
    r9 = v11874;

    // 0x140e37905: mov rdi, r10
    rdi = v11817;

    // 0x140e37908: xor rdi, rax
    rdi = v11905;

    // 0x140e3790f: mov rcx, rdi
    rcx = v11916;

    // 0x140e37916: mov r8, rdi
    r8 = v11916;

    // 0x140e37937: mov rbx, rax
    rbx = v11965;

    // 0x140e3794b: mov rdi, r10
    rdi = v11817;

    // 0x140e3794e: xor rdi, rax
    rdi = v11985;

    // 0x140e37955: mov rcx, rdi
    rcx = v11996;

    // 0x140e3795c: mov r8, rdi
    r8 = v11996;

    // 0x140e37981: imul rdx, r9
    rdx = t271;

    // 0x140e37985: mov rax, qword ptr [rbp - 0xa0]
    rax = v9459;

    // 0x140e37996: mov r14, rax
    r14 = v12067;

    // 0x140e37999: mov r12, qword ptr [rbp - 0x10]
    r12 = v9901;

    // 0x140e379ae: sub rax, rdx
    rax = t272;

    // 0x140e379b1: imul rax, rcx
    rax = v12108;

    // 0x140e379b5: mov rcx, rbx
    rcx = v11972;

    // 0x140e379c8: mov r8, r10
    r8 = v11817;

    // 0x140e379d2: xor r8, rdi
    r8 = v12131;

    // 0x140e379d9: mov rcx, r8
    rcx = v12153;

    // 0x140e379e0: mov r9, r8
    r9 = v12153;

    // 0x140e379f1: mov rcx, r12
    rcx = v12086;

    // 0x140e37a1b: mov r9, rdi
    r9 = v12235;

    // 0x140e37a2c: mov r8, r10
    r8 = v11817;

    // 0x140e37a2f: xor r8, rdi
    r8 = v12255;

    // 0x140e37a36: mov rcx, r8
    rcx = v12266;

    // 0x140e37a3d: mov r10, r8
    r10 = v12266;

    // 0x140e37a58: add rax, rdx
    rax = t273;

    // 0x140e37a5b: mov rcx, r10
    rcx = v12306;

    // 0x140e37a5e: sub rcx, rax
    rcx = t274;

    // 0x140e37a6b: add rdi, rcx
    rdi = t275;

    // 0x140e37a7c: mov r8, r15
    r8 = v11777;

    // 0x140e37a86: mov rcx, r8
    rcx = v12367;

    // 0x140e37a8d: mov rdx, r8
    rdx = v12367;

    // 0x140e37a97: add rdi, rax
    rdi = v12324;

    // 0x140e37aab: mov r8, r15
    r8 = v11777;

    // 0x140e37ab5: mov rcx, r8
    rcx = v12426;

    // 0x140e37abc: mov rsi, r8
    rsi = v12426;

    // 0x140e37add: mov rbx, rax
    rbx = v12475;

    // 0x140e37af1: mov rdx, r15
    rdx = v11777;

    // 0x140e37afb: mov rcx, rdx
    rcx = v12506;

    // 0x140e37b02: mov r8, rdx
    r8 = v12506;

    // 0x140e37b09: shr r8, cl
    r8 = v12521;

    // 0x140e37b2d: mov r12, r14
    r12 = v12084;

    // 0x140e37b30: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9508;

    // 0x140e37b40: sub rdx, rdi
    rdx = t276;

    // 0x140e37b4e: mov rax, rbx
    rax = v12482;

    // 0x140e37b63: mov r9, r15
    r9 = v11777;

    // 0x140e37b66: mov rbx, r15
    rbx = v11777;

    // 0x140e37b77: mov rcx, r9
    rcx = v12655;

    // 0x140e37b7e: mov r10, r9
    r10 = v12655;

    // 0x140e37bb3: mov r15, rcx
    r15 = v12728;

    // 0x140e37bc4: mov r8, rbx
    r8 = v12635;

    // 0x140e37bce: mov rcx, r8
    rcx = v12759;

    // 0x140e37bd5: mov r9, r8
    r9 = v12759;

    // 0x140e37bdc: shr r9, cl
    r9 = v12774;

    // 0x140e37bed: mov rax, r9
    rax = v12799;

    // 0x140e37bf0: sub rax, rdi
    rax = t277;

    // 0x140e37bf3: sub rax, rdx
    rax = v12819;

    // 0x140e37c00: add r9, rax
    r9 = t278;

    // 0x140e37c0d: mov r8, r11
    r8 = v11298;

    // 0x140e37c10: xor r8, rax
    r8 = t279;

    // 0x140e37c13: imul r8, rax
    r8 = t280;

    // 0x140e37c17: mov rcx, r8
    rcx = v12856;

    // 0x140e37c1a: shr rcx, 0x3c
    rcx = t281;

    // 0x140e37c1e: mov rsi, r8
    rsi = v12856;

    // 0x140e37c21: shr rsi, 0x20
    rsi = t282;

    // 0x140e37c25: shr rsi, cl
    rsi = t283;

    // 0x140e37c32: mov rbx, r11
    rbx = v11298;

    // 0x140e37c35: xor rbx, r10
    rbx = t284;

    // 0x140e37c38: imul rbx, r10
    rbx = t285;

    // 0x140e37c3c: mov rcx, rbx
    rcx = v12896;

    // 0x140e37c3f: shr rcx, 0x3c
    rcx = t286;

    // 0x140e37c43: mov r14, rbx
    r14 = v12896;

    // 0x140e37c46: shr r14, 0x20
    r14 = t287;

    // 0x140e37c4a: shr r14, cl
    r14 = t288;

    // 0x140e37c4d: xor rsi, r8
    rsi = t289;

    // 0x140e37c50: imul rsi, rax
    rsi = t290;

    // 0x140e37c54: xor r14, rbx
    r14 = t291;

    // 0x140e37c57: imul r14, r10
    r14 = t292;

    // 0x140e37c5b: xor r14, rsi
    r14 = t293;

    // 0x140e37c68: xor rax, r14
    rax = t294;

    // 0x140e37c75: mov r10, r11
    r10 = v11298;

    // 0x140e37c78: xor r10, r8
    r10 = t295;

    // 0x140e37c7b: imul r10, r8
    r10 = t296;

    // 0x140e37c7f: mov rcx, r10
    rcx = v12974;

    // 0x140e37c82: shr rcx, 0x3c
    rcx = t297;

    // 0x140e37c86: mov rbx, r10
    rbx = v12974;

    // 0x140e37c89: shr rbx, 0x20
    rbx = t298;

    // 0x140e37c8d: shr rbx, cl
    rbx = t299;

    // 0x140e37c90: xor rbx, r10
    rbx = t300;

    // 0x140e37c93: imul rbx, r8
    rbx = t301;

    // 0x140e37c97: xor rbx, rsi
    rbx = t302;

    // 0x140e37ca4: xor r8, rbx
    r8 = t303;

    // 0x140e37cb1: mov rbx, r11
    rbx = v11298;

    // 0x140e37cb4: xor rbx, r10
    rbx = t304;

    // 0x140e37cb7: imul rbx, r10
    rbx = t305;

    // 0x140e37cbb: mov rcx, rbx
    rcx = v13041;

    // 0x140e37cbe: shr rcx, 0x3c
    rcx = t306;

    // 0x140e37cc2: mov r14, rbx
    r14 = v13041;

    // 0x140e37cc5: shr r14, 0x20
    r14 = t307;

    // 0x140e37cc9: shr r14, cl
    r14 = t308;

    // 0x140e37ccc: or r8, rax
    r8 = t309;

    // 0x140e37ccf: xor r14, rbx
    r14 = t310;

    // 0x140e37cd2: imul r14, r10
    r14 = t311;

    // 0x140e37cd6: xor r14, rsi
    r14 = t312;

    // 0x140e37ce3: xor rcx, r14
    rcx = t313;

    // 0x140e37cea: mov r15, r12
    r15 = v12575;

    // 0x140e37cf0: mov r14, qword ptr [rbp - 0x28]
    r14 = v9487;

    // 0x140e37cfb: add r12, rdi
    r12 = v12396;

    // 0x140e37d08: sub rax, r12
    rax = t314;

    // 0x140e37d17: or rcx, r8
    rcx = t315;

    // 0x140e37d1f: sete cl
    rcx = t316;

    // 0x140e37d25: mov rbx, rcx
    rbx = v13169;

    // 0x140e37d36: mov r10, r11
    r10 = v11298;

    // 0x140e37d39: xor r10, r8
    r10 = t317;

    // 0x140e37d3c: imul r10, r8
    r10 = t318;

    // 0x140e37d40: mov rcx, r10
    rcx = v13200;

    // 0x140e37d43: shr rcx, 0x3c
    rcx = t319;

    // 0x140e37d47: mov r14, r10
    r14 = v13200;

    // 0x140e37d4a: shr r14, 0x20
    r14 = t320;

    // 0x140e37d4e: shr r14, cl
    r14 = t321;

    // 0x140e37d51: xor r14, r10
    r14 = t322;

    // 0x140e37d54: imul r14, r8
    r14 = t323;

    // 0x140e37d58: xor r14, rsi
    r14 = t324;

    // 0x140e37d5f: mov rcx, r14
    rcx = v13240;

    // 0x140e37d62: sub rcx, rdi
    rcx = t325;

    // 0x140e37d65: sub rcx, rdx
    rcx = v13260;

    // 0x140e37d68: sub rcx, r9
    rcx = v13268;

    // 0x140e37d6b: sub rcx, rax
    rcx = v13276;

    // 0x140e37d78: add rdx, rcx
    rdx = t326;

    // 0x140e37d7b: add r12, qword ptr [rbp - 0xb0]
    r12 = t327;

    // 0x140e37d82: add r12, rax
    r12 = v13302;

    // 0x140e37d89: add r12, rdx
    r12 = v13310;

    // 0x140e37d98: mov ecx, r11d
    rcx = t328;

    // 0x140e37d9b: and ecx, esi
    rcx = t329;

    // 0x140e37d9d: add ecx, ecx
    rcx = t330;

    // 0x140e37d9f: lea r8d, [r11 + rsi]
    r8 = t331;

    // 0x140e37da8: and r8d, eax
    r8 = t332;

    // 0x140e37dab: neg ecx
    rcx = t333;

    // 0x140e37dad: lea edx, [r11 + rcx]
    rdx = t334;

    // 0x140e37db1: add edx, 0x457c7
    rdx = t335;

    // 0x140e37db7: and edx, eax
    rdx = t336;

    // 0x140e37db9: mov rdi, r11
    rdi = v11298;

    // 0x140e37dbc: shr rdi, 0x17
    rdi = t337;

    // 0x140e37dc0: mov rcx, r11
    rcx = v11298;

    // 0x140e37dc3: shr rcx, 0x16
    rcx = t338;

    // 0x140e37dc7: and ecx, 0x3481c0
    rcx = t339;

    // 0x140e37dd2: setb bl
    rbx = t340;

    // 0x140e37dda: seta sil
    rsi = t341;

    // 0x140e37de8: mov r9, qword ptr [rbp - 0x40]
    r9 = v10726;

    // 0x140e37df0: add edi, ebx
    rdi = t342;

    // 0x140e37df8: lea r9d, [rdi + r10]
    r9 = t343;

    // 0x140e37dfc: mov r8d, r9d
    r8 = t343;

    // 0x140e37dff: and r8d, eax
    r8 = t344;

    // 0x140e37e02: sub r9d, ecx
    r9 = t345;

    // 0x140e37e05: sub r9d, esi
    r9 = t346;

    // 0x140e37e08: and eax, r9d
    rax = t347;

    // 0x140e37e0b: shl r9, 0x17
    r9 = t348;

    // 0x140e37e0f: or rdx, r9
    rdx = t349;

    // 0x140e37e19: mov r9, r11
    r9 = v11298;

    // 0x140e37e1c: shr r9, 0x2e
    r9 = t350;

    // 0x140e37e20: shr r11, 0x2d
    r11 = t351;

    // 0x140e37e24: and r11d, 0x22c24
    r11 = t352;

    // 0x140e37e31: setb r13b
    r13 = t353;

    // 0x140e37e3e: sete r14b
    r14 = t354;

    // 0x140e37e42: and r14d, ebx
    r14 = t355;

    // 0x140e37e45: or r14d, r13d
    r14 = t356;

    // 0x140e37e48: or ecx, esi
    rcx = t357;

    // 0x140e37e4a: neg ecx
    rcx = t358;

    // 0x140e37e54: sete dil
    rdi = t359;

    // 0x140e37e58: and edi, esi
    rdi = t360;

    // 0x140e37e5f: seta cl
    rcx = t361;

    // 0x140e37e62: or ecx, edi
    rcx = t362;

    // 0x140e37e64: or ecx, r11d
    rcx = t363;

    // 0x140e37e67: add r14d, r9d
    r14 = t364;

    // 0x140e37e6a: sub r14d, ecx
    r14 = t365;

    // 0x140e37e77: and rdx, rax
    rdx = t366;

    // 0x140e37e7a: add r14d, 0x11612
    r14 = t367;

    // 0x140e37e81: shl r14, 0x2e
    r14 = t368;

    // 0x140e37e85: or rdx, r14
    rdx = t369;

    // 0x140e37e88: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11590;

    // 0x140e37e8c: sub rcx, rdx
    rcx = t370;

    // 0x140e37e8f: mov rax, rcx
    rax = v13754;

    // 0x140e37e92: mov rsi, rcx
    rsi = v13754;

    // 0x140e37e95: imul rax, qword ptr [rbp - 0x58]
    rax = t371;

    // 0x140e37e9a: add rdx, rax
    rdx = t372;

    // 0x140e37e9d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v12235;

    // 0x140e37ea1: or rcx, qword ptr [rbp - 0x60]
    rcx = v12088;

    // 0x140e37ea5: mov rdi, rcx
    rdi = v13780;

    // 0x140e37eb5: mov r11, qword ptr [rbp - 0x18]
    r11 = v11800;

    // 0x140e37ebc: sub r11, rdx
    r11 = t373;

    // 0x140e37ebf: imul r11, rdi
    r11 = v13826;

    // 0x140e37ec3: add rax, r11
    rax = t374;

    // 0x140e37ec6: sub rsi, rax
    rsi = t375;

    // 0x140e37ec9: mov rax, qword ptr [rbp - 0x20]
    rax = v12728;

    // 0x140e37ecd: or rax, qword ptr [rbp - 0x10]
    rax = v12596;

    // 0x140e37ed9: mov rax, qword ptr [rbp - 0xc0]
    rax = v11668;

    // 0x140e37ee0: sub rax, rdx
    rax = t376;

    // 0x140e37ee3: sub rax, rsi
    rax = v13880;

    // 0x140e37ee6: sub rax, r11
    rax = t377;

    // 0x140e37ee9: add r11, rdx
    r11 = t378;

    // 0x140e37eec: add r11, rsi
    r11 = v13904;

    // 0x140e37eef: mov r15, qword ptr [rbp - 0x28]
    r15 = v13169;

    // 0x140e37ef3: or r15, qword ptr [rbp - 0x48]
    r15 = v13141;

    // 0x140e37efb: add r11, rax
    r11 = v13912;

    // 0x140e37f03: mov r9, qword ptr [rbp - 0xe8]
    r9 = v11298;

    // 0x140e37f0a: mov eax, r9d
    rax = t379;

    // 0x140e37f0d: and eax, edx
    rax = t380;

    // 0x140e37f0f: add eax, eax
    rax = t381;

    // 0x140e37f11: lea esi, [r9 + rdx]
    rsi = t382;

    // 0x140e37f1b: and esi, r13d
    rsi = t383;

    // 0x140e37f1e: neg eax
    rax = t384;

    // 0x140e37f20: lea r8d, [r9 + rax]
    r8 = t385;

    // 0x140e37f24: add r8d, 0x82a8c
    r8 = t386;

    // 0x140e37f2b: and r8d, r13d
    r8 = t387;

    // 0x140e37f2e: mov rdi, r9
    rdi = v13943;

    // 0x140e37f31: shr rdi, 0x1a
    rdi = t388;

    // 0x140e37f35: mov rcx, r9
    rcx = v13943;

    // 0x140e37f38: shr rcx, 0x19
    rcx = t389;

    // 0x140e37f3c: and ecx, 0x8860ba
    rcx = t390;

    // 0x140e37f47: setb r12b
    r12 = t391;

    // 0x140e37f50: seta dl
    rdx = t392;

    // 0x140e37f53: add edi, r12d
    rdi = t393;

    // 0x140e37f5b: lea r10d, [rdi + rbx]
    r10 = t394;

    // 0x140e37f5f: mov r14d, r10d
    r14 = t394;

    // 0x140e37f62: sub r10d, ecx
    r10 = t395;

    // 0x140e37f65: sub r10d, edx
    r10 = t396;

    // 0x140e37f68: mov esi, r10d
    rsi = t396;

    // 0x140e37f6b: shl r10, 0x1a
    r10 = t397;

    // 0x140e37f6f: or r8, r10
    r8 = t398;

    // 0x140e37f72: and r14d, r13d
    r14 = t399;

    // 0x140e37f75: and esi, r13d
    rsi = t400;

    // 0x140e37f78: mov r13, r9
    r13 = v13943;

    // 0x140e37f7b: shr r13, 0x34
    r13 = t401;

    // 0x140e37f7f: mov r10, r9
    r10 = v13943;

    // 0x140e37f82: shr r10, 0x33
    r10 = t402;

    // 0x140e37f86: and r10d, 0x7c8
    r10 = t403;

    // 0x140e37f95: sete al
    rax = t404;

    // 0x140e37f98: and eax, r12d
    rax = t405;

    // 0x140e37fa0: setb dil
    rdi = t406;

    // 0x140e37fa4: or edi, eax
    rdi = t407;

    // 0x140e37fa8: or ecx, edx
    rcx = t408;

    // 0x140e37faa: sete al
    rax = t409;

    // 0x140e37fad: and eax, edx
    rax = t410;

    // 0x140e37fb4: seta cl
    rcx = t411;

    // 0x140e37fb7: or ecx, eax
    rcx = t412;

    // 0x140e37fb9: or ecx, r10d
    rcx = t413;

    // 0x140e37fbc: add edi, r13d
    rdi = t414;

    // 0x140e37fbf: sub edi, ecx
    rdi = t415;

    // 0x140e37fc1: add edi, 0x3e4
    rdi = t416;

    // 0x140e37fc7: shl rdi, 0x34
    rdi = t417;

    // 0x140e37fd5: and r8, rax
    r8 = t418;

    // 0x140e37fd8: or r8, rdi
    r8 = t419;

    // 0x140e37fdb: mov rsi, qword ptr [rbp - 0x118]
    rsi = v12211;

    // 0x140e37fe9: mov r13, qword ptr [rbp - 0x10]
    r13 = v12596;

    // 0x140e37fed: or r13, r15
    r13 = v13922;

    // 0x140e37ff0: or r13, qword ptr [rbp - 0x20]
    r13 = v12728;

    // 0x140e37ff8: mov dil, byte ptr [rbp - 0x70]
    rdi = t420;

    // 0x140e37ffc: mov eax, edi
    rax = t421;

    // 0x140e38001: or al, bl
    rax = t422;

    // 0x140e3800f: setne al
    rax = t423;

    // 0x140e38012: mov r10, qword ptr [rbp - 0xf8]
    r10 = v12704;

    // 0x140e38020: or al, bl
    rax = t423;

    // 0x140e38027: or rdx, r13
    rdx = v14334;

    // 0x140e3802a: mov rax, qword ptr [rbp - 0xa8]
    rax = v11603;

    // 0x140e38031: sub rax, r8
    rax = t424;

    // 0x140e38038: add rax, r8
    rax = v14309;

    // 0x140e38042: mov r13, qword ptr [rbp - 0x30]
    r13 = v11616;

    // 0x140e38046: mov rsi, qword ptr [rbp - 0x128]
    rsi = v11783;

    // 0x140e38056: or dil, bl
    rdi = t425;

    // 0x140e38060: setne al
    rax = t426;

    // 0x140e38063: or al, bl
    rax = t426;

    // 0x140e38065: and al, dil
    rax = t426;

    // 0x140e3806b: or rax, r15
    rax = v14495;

    // 0x140e3806e: mov rdi, r13
    rdi = v14455;

    // 0x140e38071: imul rdi, rax
    rdi = v14504;

    // 0x140e38075: mov r10, rax
    r10 = v14497;

    // 0x140e38086: sub r8, r9
    r8 = t427;

    // 0x140e38089: imul r8, qword ptr [rbp - 0x40]
    r8 = v14542;

    // 0x140e3808e: mov r13, qword ptr [rbp - 0x108]
    r13 = v11777;

    // 0x140e38095: sub r13, r9
    r13 = t428;

    // 0x140e38098: sub r13, r8
    r13 = t429;

    // 0x140e380a0: add r13, r8
    r13 = v14550;

    // 0x140e380a3: add r9, r13
    r9 = t430;

    // 0x140e380a6: neg r13
    r13 = t431;

    // 0x140e380ad: add r13, r9
    r13 = v14584;

    // 0x140e380b0: mov rdi, qword ptr [rbp - 0x18]
    rdi = v11800;

    // 0x140e380b4: mov r14, rdi
    r14 = v14612;

    // 0x140e380d6: mov r9, rdi
    r9 = v14612;

    // 0x140e380df: or rsi, r8
    rsi = v14652;

    // 0x140e380e2: mov rdi, qword ptr [rbp - 0x130]
    rdi = v11629;

    // 0x140e380e9: sub rdi, r9
    rdi = v14677;

    // 0x140e380ec: imul rdi, r10
    rdi = v14679;

    // 0x140e380f0: add rdi, r9
    rdi = v14687;

    // 0x140e38156: mov rax, qword ptr [rbp - 0xf0]
    rax = v13322;

    // 0x140e3815d: lea rax, [r8 + rax - 0x216af]
    rax = t432;

    // 0x140e38169: mov r12, qword ptr [rbp - 0xb8]
    r12 = v8184;

    // 0x140e38179: mov rax, qword ptr [rbp - 0xa8]
    rax = v14432;

    // 0x140e38185: mov rax, qword ptr [rbp - 0x30]
    rax = v14523;

    // 0x140e381b4: or rsi, r9
    rsi = v14946;

    // 0x140e381b7: mov r8, qword ptr [rbp - 0x138]
    r8 = v11642;

    // 0x140e381be: sub r8, rsi
    r8 = v14960;

    // 0x140e381c5: add r8, rsi
    r8 = v14953;

    // 0x140e381e1: mov r9, qword ptr [rbp - 0xc8]
    r9 = v10123;

    // 0x140e381eb: mov rbx, qword ptr [rbp - 0x50]
    rbx = v12235;

    // 0x140e381ef: or rcx, rbx
    rcx = v15012;

    // 0x140e38200: mov r10, r9
    r10 = v15004;

    // 0x140e38207: sub rdx, rcx
    rdx = v15021;

    // 0x140e3820a: mov r8, rdx
    r8 = v15031;

    // 0x140e38210: mov r14, qword ptr [rbp - 0x140]
    r14 = v11655;

    // 0x140e38217: imul r9d, r14d, 0xd3cde8f7
    r9 = t433;

    // 0x140e3821e: add r9, r8
    r9 = t434;

    // 0x140e3822b: add rcx, rsi
    rcx = v14995;

    // 0x140e3822e: mov r13, qword ptr [rbp - 0x38]
    r13 = v13856;

    // 0x140e38236: sub r8, r9
    r8 = v15064;

    // 0x140e38239: sub rdx, r9
    rdx = v15072;

    // 0x140e3823c: add rcx, r9
    rcx = v15080;

    // 0x140e3823f: mov rdi, qword ptr [rbp - 0x48]
    rdi = v13141;

    // 0x140e38247: sub rdx, r8
    rdx = v15102;

    // 0x140e3824a: add rcx, r8
    rcx = v15110;

    // 0x140e3825a: mov r15, qword ptr [rbp - 0x28]
    r15 = v13169;

    // 0x140e3826c: mov r11, qword ptr [rbp - 0xd0]
    r11 = v10142;

    // 0x140e38273: mov r10, r11
    r10 = v15158;

    // 0x140e38276: xor r10, r9
    r10 = v15156;

    // 0x140e3827d: mov rcx, r10
    rcx = v15169;

    // 0x140e38284: mov rsi, r10
    rsi = v15169;

    // 0x140e3828b: shr rsi, cl
    rsi = v15184;

    // 0x140e3828e: add r8, rdx
    r8 = v15142;

    // 0x140e382aa: mov r9, r11
    r9 = v15158;

    // 0x140e382ad: xor r9, rdx
    r9 = v15228;

    // 0x140e382b4: mov rcx, r9
    rcx = v15239;

    // 0x140e382bb: mov r8, r9
    r8 = v15239;

    // 0x140e382c2: shr r8, cl
    r8 = v15254;

    // 0x140e382ea: sub rsi, r14
    rsi = t435;

    // 0x140e382f7: add rdx, rsi
    rdx = t436;

    // 0x140e382fa: mov r10, qword ptr [rbp - 0x58]
    r10 = v11874;

    // 0x140e382fe: imul rdx, r10
    rdx = t437;

    // 0x140e3830c: imul rcx, r14
    rcx = t438;

    // 0x140e38310: sub rcx, rdx
    rcx = t439;

    // 0x140e38313: mov rax, qword ptr [rbp - 0x40]
    rax = v13780;

    // 0x140e38317: imul rcx, rax
    rcx = v15331;

    // 0x140e3831b: lea rsi, [rdx + r14]
    rsi = t440;

    // 0x140e3831f: add rdx, rcx
    rdx = t441;

    // 0x140e38322: neg rdx
    rdx = t442;

    // 0x140e38325: mov r8, rdx
    r8 = v15355;

    // 0x140e38328: sub r8, r14
    r8 = t443;

    // 0x140e3832b: add r8, qword ptr [rbp - 0x148]
    r8 = t444;

    // 0x140e3833c: imul r9, r14
    r9 = t445;

    // 0x140e38340: add rcx, rsi
    rcx = t446;

    // 0x140e38347: sub rdx, r8
    rdx = v15355;

    // 0x140e3834a: add rcx, r8
    rcx = v15387;

    // 0x140e3834d: add r9, rdx
    r9 = t447;

    // 0x140e38354: mov r14, rdi
    r14 = v15118;

    // 0x140e38357: sub r9, rdx
    r9 = v15415;

    // 0x140e3835a: add rcx, rdx
    rcx = v15407;

    // 0x140e38361: add rcx, r9
    rcx = v15437;

    // 0x140e3836c: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v11668;

    // 0x140e38373: mov rdx, qword ptr [rbp - 0x150]
    rdx = v11760;

    // 0x140e3837a: sub rcx, rdx
    rcx = t448;

    // 0x140e3837d: imul rcx, qword ptr [rbp - 0x98]
    rcx = v15472;

    // 0x140e38385: add rcx, rdx
    rcx = t449;

    // 0x140e3839a: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v9459;

    // 0x140e383aa: mov r8, qword ptr [rbp - 0x160]
    r8 = v11681;

    // 0x140e383b1: mov rsi, r8
    rsi = v15529;

    // 0x140e383b4: and rsi, 0xffffffffffffff00
    rsi = t450;

    // 0x140e383be: or rdx, rsi
    rdx = t451;

    // 0x140e383c1: sub r8, rdx
    r8 = t452;

    // 0x140e383c4: mov rsi, r10
    rsi = v15319;

    // 0x140e383c7: mov r11, r10
    r11 = v15319;

    // 0x140e383ca: imul rsi, r8
    rsi = t453;

    // 0x140e383ce: mov r10, qword ptr [rbp - 0x88]
    r10 = v11817;

    // 0x140e383d5: mov rdi, r10
    rdi = v15565;

    // 0x140e383d8: sub rdi, rdx
    rdi = t454;

    // 0x140e383db: sub rdi, rsi
    rdi = t455;

    // 0x140e383de: imul rdi, rax
    rdi = v15577;

    // 0x140e383e2: add rdx, rsi
    rdx = t456;

    // 0x140e383e5: sub r8, rsi
    r8 = t457;

    // 0x140e383e8: add rdx, rdi
    rdx = t458;

    // 0x140e383eb: sub r8, rdi
    r8 = t459;

    // 0x140e383f3: add r8, rdx
    r8 = v15605;

    // 0x140e383fe: mov r8, qword ptr [rbp - 0x168]
    r8 = v11344;

    // 0x140e38405: mov r9, qword ptr [rbp - 0xb0]
    r9 = v11577;

    // 0x140e3840c: lea rdx, [r9 + r8]
    rdx = t460;

    // 0x140e3841a: sub rsi, rdx
    rsi = t461;

    // 0x140e38421: mov rdi, r10
    rdi = v15565;

    // 0x140e38424: sub rdi, rdx
    rdi = t462;

    // 0x140e38427: sub rdi, rsi
    rdi = v15666;

    // 0x140e3842a: mov r10, rdi
    r10 = v15674;

    // 0x140e38437: add rdi, r10
    rdi = t463;

    // 0x140e3843a: add r8, rsi
    r8 = v15644;

    // 0x140e3843d: mov r10, qword ptr [rbp - 0x78]
    r10 = v13240;

    // 0x140e38441: sub r10, r8
    r10 = t464;

    // 0x140e38448: sub r10, rdi
    r10 = v15704;

    // 0x140e38455: add r8, r10
    r8 = t465;

    // 0x140e38458: add rsi, rdx
    rsi = v15648;

    // 0x140e3845b: add rsi, rdi
    rsi = v15734;

    // 0x140e38468: add rdx, rsi
    rdx = t466;

    // 0x140e3846f: add rdx, r8
    rdx = v15752;

    // 0x140e3847a: mov rsi, r9
    rsi = v15646;

    // 0x140e3847d: sub rcx, r9
    rcx = t467;

    // 0x140e38480: mov rdi, qword ptr [rbp - 0x90]
    rdi = v12306;

    // 0x140e38487: sub rcx, rdi
    rcx = t468;

    // 0x140e38494: add rdx, rcx
    rdx = t469;

    // 0x140e38497: add rdi, r9
    rdi = t470;

    // 0x140e384a4: add rcx, rdi
    rcx = t471;

    // 0x140e384ab: add rcx, rdx
    rcx = v15823;

    // 0x140e384c9: mov r10, qword ptr [rbp - 0xd8]
    r10 = v9903;

    // 0x140e384d0: add rsi, r10
    rsi = t472;

    // 0x140e384dd: add rdx, rsi
    rdx = t473;

    // 0x140e384e0: add rdx, rcx
    rdx = v15880;

    // 0x140e384ed: mov r9, r11
    r9 = v15559;

    // 0x140e384f0: imul rcx, r11
    rcx = t474;

    // 0x140e38506: add rdx, rcx
    rdx = t475;

    // 0x140e38509: imul rdx, qword ptr [rbp - 0x60]
    rdx = v15917;

    // 0x140e3850e: sub rcx, rdx
    rcx = t476;

    // 0x140e3851b: add rsi, rcx
    rsi = t477;

    // 0x140e38522: sub rcx, rsi
    rcx = v15929;

    // 0x140e3852f: add rdi, rcx
    rdi = t478;

    // 0x140e38536: sub rcx, rdi
    rcx = v15951;

    // 0x140e38543: add r8, rcx
    r8 = t479;

    // 0x140e38554: imul r9, rax
    r9 = t480;

    // 0x140e38558: sub rcx, r8
    rcx = v15973;

    // 0x140e3855b: add rcx, rax
    rcx = t481;

    // 0x140e38562: add r9, r10
    r9 = t482;

    // 0x140e38565: add r9, rdx
    r9 = t483;

    // 0x140e38568: add r9, rsi
    r9 = v16029;

    // 0x140e3856b: add r9, rdi
    r9 = v16037;

    // 0x140e3856e: add r9, r8
    r9 = v16045;

    // 0x140e38571: add r9, rcx
    r9 = v16053;

    // 0x140e3857e: add rcx, r9
    rcx = t484;

    // 0x140e38581: add rcx, qword ptr [rbp - 0x18]
    rcx = t485;

    // 0x140e3858c: pop rbp
    rbp = v9430;

    // 0x1403998ba: mov rsp, r12
    rsp = v14849;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13933;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14873;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v14886;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v14691;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v14604;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v14974;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15198;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v15449;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v15484;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v15625;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v16119;

    // 0x14014ff7b: mov rax, rcx
    rax = v16113;

    // 0x14014ff88: mov r10, rsi
    r10 = v16247;

    // 0x14014ff8b: imul r10, r8
    r10 = t486;

    // 0x14014ff8f: mov rbx, r10
    rbx = v16255;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t487;

    // 0x14014ff96: mov rcx, r10
    rcx = v16255;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t488;

    // 0x14014ff9d: shr rbx, cl
    rbx = t489;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v16169;

    // 0x14014ffa3: xor rbx, r10
    rbx = t490;

    // 0x14014ffa6: imul rbx, r8
    rbx = t491;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t492;

    // 0x14014ffad: shl rax, 0x30
    rax = t493;

    // 0x14014ffb1: or rax, r9
    rax = v16304;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t494;

    // 0x14014ffc9: neg rcx
    rcx = t495;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t496;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t497;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t498;

    // 0x14014fff8: imul rdx, rbx
    rdx = t499;

    // 0x140150003: sub r9, rdx
    r9 = t500;

    // 0x140150006: mov rdx, rax
    rdx = v16311;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t501;
    *(uint8_t*)0x7fff001fee4e = t502;
    *(uint8_t*)0x7fff001fee4d = t503;
    *(uint8_t*)0x7fff001fee4c = t504;
    *(uint8_t*)0x7fff001fee4b = t505;
    *(uint8_t*)0x7fff001fee4a = t506;
    *(uint8_t*)0x7fff001fee49 = t507;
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
    *(uint8_t*)0x7fff001fee77 = t508;
    *(uint8_t*)0x7fff001fee76 = t509;
    *(uint8_t*)0x7fff001fee75 = t510;
    *(uint8_t*)0x7fff001fee74 = t511;
    *(uint8_t*)0x7fff001fee73 = t512;
    *(uint8_t*)0x7fff001fee72 = t513;
    *(uint8_t*)0x7fff001fee71 = t514;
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
    *(uint8_t*)0x7fff001fee97 = t515;
    *(uint8_t*)0x7fff001fee96 = t516;
    *(uint8_t*)0x7fff001fee95 = t517;
    *(uint8_t*)0x7fff001fee94 = t518;
    *(uint8_t*)0x7fff001fee93 = t519;
    *(uint8_t*)0x7fff001fee92 = t520;
    *(uint8_t*)0x7fff001fee91 = t521;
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
    *(uint8_t*)0x7fff001feecf = t522;
    *(uint8_t*)0x7fff001feece = t523;
    *(uint8_t*)0x7fff001feecd = t524;
    *(uint8_t*)0x7fff001feecc = t525;
    *(uint8_t*)0x7fff001feecb = t526;
    *(uint8_t*)0x7fff001feeca = t527;
    *(uint8_t*)0x7fff001feec9 = t528;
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
    *(uint8_t*)0x7fff001fee27 = t529;
    *(uint8_t*)0x7fff001fee26 = t530;
    *(uint8_t*)0x7fff001fee25 = t531;
    *(uint8_t*)0x7fff001fee24 = t532;
    *(uint8_t*)0x7fff001fee23 = t533;
    *(uint8_t*)0x7fff001fee22 = t534;
    *(uint8_t*)0x7fff001fee21 = t535;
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
    *(uint8_t*)0x7fff001fef2f = t536;
    *(uint8_t*)0x7fff001fef2e = t537;
    *(uint8_t*)0x7fff001fef2d = t538;
    *(uint8_t*)0x7fff001fef2c = t539;
    *(uint8_t*)0x7fff001fef2b = t540;
    *(uint8_t*)0x7fff001fef2a = t541;
    *(uint8_t*)0x7fff001fef29 = t542;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t543;
    *(uint8_t*)0x7fff001fef3e = t544;
    *(uint8_t*)0x7fff001fef3d = t545;
    *(uint8_t*)0x7fff001fef3c = t546;
    *(uint8_t*)0x7fff001fef3b = t547;
    *(uint8_t*)0x7fff001fef3a = t548;
    *(uint8_t*)0x7fff001fef39 = t549;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t550;
    *(uint8_t*)0x7fff001fef46 = t551;
    *(uint8_t*)0x7fff001fef45 = t552;
    *(uint8_t*)0x7fff001fef44 = t553;
    *(uint8_t*)0x7fff001fef43 = t554;
    *(uint8_t*)0x7fff001fef42 = t555;
    *(uint8_t*)0x7fff001fef41 = t556;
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
    *(uint8_t*)0x7fff001fef67 = t557;
    *(uint8_t*)0x7fff001fef66 = t558;
    *(uint8_t*)0x7fff001fef65 = t559;
    *(uint8_t*)0x7fff001fef64 = t560;
    *(uint8_t*)0x7fff001fef63 = t561;
    *(uint8_t*)0x7fff001fef62 = t562;
    *(uint8_t*)0x7fff001fef61 = t563;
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
    *(uint8_t*)0x7fff001fef97 = t564;
    *(uint8_t*)0x7fff001fef96 = t565;
    *(uint8_t*)0x7fff001fef95 = t566;
    *(uint8_t*)0x7fff001fef94 = t567;
    *(uint8_t*)0x7fff001fef93 = t568;
    *(uint8_t*)0x7fff001fef92 = t569;
    *(uint8_t*)0x7fff001fef91 = t570;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t571;
    *(uint8_t*)0x7fff001fef9e = t572;
    *(uint8_t*)0x7fff001fef9d = t573;
    *(uint8_t*)0x7fff001fef9c = t574;
    *(uint8_t*)0x7fff001fef9b = t575;
    *(uint8_t*)0x7fff001fef9a = t576;
    *(uint8_t*)0x7fff001fef99 = t577;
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
    *(uint8_t*)0x7fff001fefb7 = t578;
    *(uint8_t*)0x7fff001fefb6 = t579;
    *(uint8_t*)0x7fff001fefb5 = t580;
    *(uint8_t*)0x7fff001fefb4 = t581;
    *(uint8_t*)0x7fff001fefb3 = t582;
    *(uint8_t*)0x7fff001fefb2 = t583;
    *(uint8_t*)0x7fff001fefb1 = t584;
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

    // 0x140411984: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14184eb58: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14184eb69: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e370c7: push rbp
    *(uint8_t*)0x7fff001fee37 = t557;
    *(uint8_t*)0x7fff001fee36 = t558;
    *(uint8_t*)0x7fff001fee35 = t559;
    *(uint8_t*)0x7fff001fee34 = t560;
    *(uint8_t*)0x7fff001fee33 = t561;
    *(uint8_t*)0x7fff001fee32 = t562;
    *(uint8_t*)0x7fff001fee31 = t563;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e370fc: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x9a16a243dc9e382e;

    // 0x140e3710f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xbb66e516aae20788;

    // 0x140e37123: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xbb66e516aae20787;

    // 0x140e3715f: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v2914;

    // 0x140e3717d: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v2944;

    // 0x140e371ab: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3004;

    // 0x140e371d9: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3064;

    // 0x140e37207: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3124;

    // 0x140e37235: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v3184;

    // 0x140e37246: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xff2b06f8551d10cf;

    // 0x140e37259: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xff2b06f8551d10d0;

    // 0x140e3726b: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x140e37272: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3238;

    // 0x140e372a3: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3236;

    // 0x140e372c7: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2843;

    // 0x140e37322: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3458;

    // 0x140e3739a: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v3477;

    // 0x140e373e7: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3675;

    // 0x140e373f5: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v3702;

    // 0x140e37403: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3719;

    // 0x140e3740e: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3746;

    // 0x140e37415: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2822;

    // 0x140e37482: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e3748f: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3899;

    // 0x140e37501: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v4061;

    // 0x140e3750f: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x140e37575: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4182;

    // 0x140e375f9: cmp qword ptr [rbp - 0x30], r10
    *(bytes<0>*)<sym> = v4182;

    // 0x140e37601: cmp rax, r10
    *(bytes<0>*)<sym> = v4334;

    // 0x140e37610: cmp r9, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e37626: cmp r11, rbx
    *(bytes<0>*)<sym> = v4350;

    // 0x140e3763a: mov qword ptr [rbp - 0x158], rdi
    *(uint64_t*)0x7fff001fecd8 = v4506;

    // 0x140e376df: mov qword ptr [rbp - 0x168], r8
    *(uint64_t*)0x7fff001fecc8 = v4679;

    // 0x140e377a6: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v4912;

    // 0x140e377b1: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t585;
    *(uint8_t*)0x7fff001fedfe = t586;
    *(uint8_t*)0x7fff001fedfd = t587;
    *(uint8_t*)0x7fff001fedfc = t588;
    *(uint8_t*)0x7fff001fedfb = t589;
    *(uint8_t*)0x7fff001fedfa = t590;
    *(uint8_t*)0x7fff001fedf9 = t591;
    *(uint64_t*)0x7fff001fedf8 = v4925;

    // 0x140e377b9: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t592;
    *(uint8_t*)0x7fff001fed8e = t593;
    *(uint8_t*)0x7fff001fed8d = t594;
    *(uint8_t*)0x7fff001fed8c = t595;
    *(uint8_t*)0x7fff001fed8b = t596;
    *(uint8_t*)0x7fff001fed8a = t597;
    *(uint8_t*)0x7fff001fed89 = t598;
    *(uint64_t*)0x7fff001fed88 = v4938;

    // 0x140e377c4: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4951;

    // 0x140e377cc: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t599;
    *(uint8_t*)0x7fff001fed06 = t600;
    *(uint8_t*)0x7fff001fed05 = t601;
    *(uint8_t*)0x7fff001fed04 = t602;
    *(uint8_t*)0x7fff001fed03 = t603;
    *(uint8_t*)0x7fff001fed02 = t604;
    *(uint8_t*)0x7fff001fed01 = t605;
    *(uint64_t*)0x7fff001fed00 = v4964;

    // 0x140e377da: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t606;
    *(uint8_t*)0x7fff001fecfe = t607;
    *(uint8_t*)0x7fff001fecfd = t608;
    *(uint8_t*)0x7fff001fecfc = t609;
    *(uint8_t*)0x7fff001fecfb = t610;
    *(uint8_t*)0x7fff001fecfa = t611;
    *(uint8_t*)0x7fff001fecf9 = t612;
    *(uint64_t*)0x7fff001fecf8 = v4977;

    // 0x140e377e8: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t613;
    *(uint8_t*)0x7fff001fecf6 = t614;
    *(uint8_t*)0x7fff001fecf5 = t615;
    *(uint8_t*)0x7fff001fecf4 = t616;
    *(uint8_t*)0x7fff001fecf3 = t617;
    *(uint8_t*)0x7fff001fecf2 = t618;
    *(uint8_t*)0x7fff001fecf1 = t619;
    *(uint64_t*)0x7fff001fecf0 = v4990;

    // 0x140e377f6: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t620;
    *(uint8_t*)0x7fff001fed76 = t621;
    *(uint8_t*)0x7fff001fed75 = t622;
    *(uint8_t*)0x7fff001fed74 = t623;
    *(uint8_t*)0x7fff001fed73 = t624;
    *(uint8_t*)0x7fff001fed72 = t625;
    *(uint8_t*)0x7fff001fed71 = t626;
    *(uint64_t*)0x7fff001fed70 = v5003;

    // 0x140e37804: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t627;
    *(uint8_t*)0x7fff001fecd6 = t628;
    *(uint8_t*)0x7fff001fecd5 = t629;
    *(uint8_t*)0x7fff001fecd4 = t630;
    *(uint8_t*)0x7fff001fecd3 = t631;
    *(uint8_t*)0x7fff001fecd2 = t632;
    *(uint8_t*)0x7fff001fecd1 = t633;
    *(uint64_t*)0x7fff001fecd0 = v5016;

    // 0x140e3781d: mov qword ptr [rcx + r10], rbx
    *(uint64_t*)0x7fff001fed50 = v5033;

    // 0x140e37835: cmp r9, rax
    *(bytes<0>*)<sym> = t634;

    // 0x140e3784a: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v5078;

    // 0x140e37863: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v5095;

    // 0x140e37891: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v5118;

    // 0x140e378a7: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5135;

    // 0x140e378bf: and eax, esi
    *(bytes<0>*)<sym> = t635;

    // 0x140e378e9: or r8d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t636;

    // 0x140e378f0: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t637;
    *(uint8_t*)0x7fff001fedde = t638;
    *(uint8_t*)0x7fff001feddd = t639;
    *(uint8_t*)0x7fff001feddc = t640;
    *(uint8_t*)0x7fff001feddb = t641;
    *(uint8_t*)0x7fff001fedda = t642;
    *(uint8_t*)0x7fff001fedd9 = t643;
    *(uint64_t*)0x7fff001fedd8 = v5209;

    // 0x140e3793a: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v5300;

    // 0x140e3797d: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v5380;

    // 0x140e379a0: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5423;

    // 0x140e379cb: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v5152;

    // 0x140e37a06: mov qword ptr [rbp - 0x118], rdi
    *(uint64_t*)0x7fff001fed18 = v5546;

    // 0x140e37a1e: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v5570;

    // 0x140e37a51: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v5641;

    // 0x140e37ae0: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v5810;

    // 0x140e37b23: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v5890;

    // 0x140e37b46: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5931;

    // 0x140e37b69: mov qword ptr [rbp - 0x108], r15
    *(uint64_t*)0x7fff001fed28 = v5112;

    // 0x140e37b9f: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v6039;

    // 0x140e37bb6: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6063;

    // 0x140e37be9: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v6134;

    // 0x140e37d0f: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v6476;

    // 0x140e37d28: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6504;

    // 0x140e37d5b: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t644;
    *(uint8_t*)0x7fff001fedbe = t645;
    *(uint8_t*)0x7fff001fedbd = t646;
    *(uint8_t*)0x7fff001fedbc = t647;
    *(uint8_t*)0x7fff001fedbb = t648;
    *(uint8_t*)0x7fff001fedba = t649;
    *(uint8_t*)0x7fff001fedb9 = t650;
    *(uint64_t*)0x7fff001fedb8 = v6575;

    // 0x140e37d8c: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = t651;
    *(uint8_t*)0x7fff001fed46 = t652;
    *(uint8_t*)0x7fff001fed45 = t653;
    *(uint8_t*)0x7fff001fed44 = t654;
    *(uint8_t*)0x7fff001fed43 = t655;
    *(uint8_t*)0x7fff001fed42 = t656;
    *(uint8_t*)0x7fff001fed41 = t657;
    *(uint64_t*)0x7fff001fed40 = v6657;

    // 0x140e37d98: mov ecx, r11d
    *(bytes<0>*)<sym> = t658;

    // 0x140e37d9b: and ecx, esi
    *(bytes<0>*)<sym> = t659;

    // 0x140e37d9d: add ecx, ecx
    *(bytes<0>*)<sym> = t660;

    // 0x140e37d9f: lea r8d, [r11 + rsi]
    *(bytes<0>*)<sym> = t661;

    // 0x140e37da8: and r8d, eax
    *(bytes<0>*)<sym> = t662;

    // 0x140e37dab: neg ecx
    *(bytes<0>*)<sym> = t663;

    // 0x140e37dad: lea edx, [r11 + rcx]
    *(bytes<0>*)<sym> = t664;

    // 0x140e37db1: add edx, 0x457c7
    *(bytes<0>*)<sym> = t665;

    // 0x140e37db7: and edx, eax
    *(bytes<0>*)<sym> = t666;

    // 0x140e37dc7: and ecx, 0x3481c0
    *(bytes<0>*)<sym> = t667;

    // 0x140e37dcf: cmp r8d, esi
    *(bytes<0>*)<sym> = t668;

    // 0x140e37dd7: cmp edx, r8d
    *(bytes<0>*)<sym> = t669;

    // 0x140e37dec: mov qword ptr [r8 + r9], r13
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x40;
    *(uint8_t*)0x7fff001fecc2 = 0x4;
    *(uint8_t*)0x7fff001fecc1 = 0xeb;
    *(uint64_t*)0x7fff001fecc0 = v4614;

    // 0x140e37df0: add edi, ebx
    *(bytes<0>*)<sym> = t670;

    // 0x140e37df8: lea r9d, [rdi + r10]
    *(bytes<0>*)<sym> = t671;

    // 0x140e37dff: and r8d, eax
    *(bytes<0>*)<sym> = t672;

    // 0x140e37e02: sub r9d, ecx
    *(bytes<0>*)<sym> = t673;

    // 0x140e37e05: sub r9d, esi
    *(bytes<0>*)<sym> = t674;

    // 0x140e37e08: and eax, r9d
    *(bytes<0>*)<sym> = t675;

    // 0x140e37e12: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t676;
    *(uint8_t*)0x7fff001fed4e = t677;
    *(uint8_t*)0x7fff001fed4d = t678;
    *(uint8_t*)0x7fff001fed4c = t679;
    *(uint8_t*)0x7fff001fed4b = t680;
    *(uint8_t*)0x7fff001fed4a = t681;
    *(uint8_t*)0x7fff001fed49 = t682;
    *(uint64_t*)0x7fff001fed48 = v4633;

    // 0x140e37e24: and r11d, 0x22c24
    *(bytes<0>*)<sym> = t683;

    // 0x140e37e2e: cmp r8d, r10d
    *(bytes<0>*)<sym> = t684;

    // 0x140e37e38: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t685;

    // 0x140e37e42: and r14d, ebx
    *(bytes<0>*)<sym> = t686;

    // 0x140e37e45: or r14d, r13d
    *(bytes<0>*)<sym> = t687;

    // 0x140e37e48: or ecx, esi
    *(bytes<0>*)<sym> = t688;

    // 0x140e37e4a: neg ecx
    *(bytes<0>*)<sym> = t689;

    // 0x140e37e4e: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t690;

    // 0x140e37e58: and edi, esi
    *(bytes<0>*)<sym> = t691;

    // 0x140e37e5c: cmp eax, r8d
    *(bytes<0>*)<sym> = t692;

    // 0x140e37e62: or ecx, edi
    *(bytes<0>*)<sym> = t693;

    // 0x140e37e64: or ecx, r11d
    *(bytes<0>*)<sym> = t694;

    // 0x140e37e67: add r14d, r9d
    *(bytes<0>*)<sym> = t695;

    // 0x140e37e6a: sub r14d, ecx
    *(bytes<0>*)<sym> = t696;

    // 0x140e37e7a: add r14d, 0x11612
    *(bytes<0>*)<sym> = t697;

    // 0x140e37ea8: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7115;

    // 0x140e37ed1: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7191;

    // 0x140e37f0a: mov eax, r9d
    *(bytes<0>*)<sym> = t698;

    // 0x140e37f0d: and eax, edx
    *(bytes<0>*)<sym> = t699;

    // 0x140e37f0f: add eax, eax
    *(bytes<0>*)<sym> = t700;

    // 0x140e37f11: lea esi, [r9 + rdx]
    *(bytes<0>*)<sym> = t701;

    // 0x140e37f1b: and esi, r13d
    *(bytes<0>*)<sym> = t702;

    // 0x140e37f1e: neg eax
    *(bytes<0>*)<sym> = t703;

    // 0x140e37f20: lea r8d, [r9 + rax]
    *(bytes<0>*)<sym> = t704;

    // 0x140e37f24: add r8d, 0x82a8c
    *(bytes<0>*)<sym> = t705;

    // 0x140e37f2b: and r8d, r13d
    *(bytes<0>*)<sym> = t706;

    // 0x140e37f3c: and ecx, 0x8860ba
    *(bytes<0>*)<sym> = t707;

    // 0x140e37f45: cmp esi, edx
    *(bytes<0>*)<sym> = t708;

    // 0x140e37f4d: cmp r8d, esi
    *(bytes<0>*)<sym> = t709;

    // 0x140e37f53: add edi, r12d
    *(bytes<0>*)<sym> = t710;

    // 0x140e37f5b: lea r10d, [rdi + rbx]
    *(bytes<0>*)<sym> = t711;

    // 0x140e37f62: sub r10d, ecx
    *(bytes<0>*)<sym> = t712;

    // 0x140e37f65: sub r10d, edx
    *(bytes<0>*)<sym> = t713;

    // 0x140e37f72: and r14d, r13d
    *(bytes<0>*)<sym> = t714;

    // 0x140e37f75: and esi, r13d
    *(bytes<0>*)<sym> = t715;

    // 0x140e37f86: and r10d, 0x7c8
    *(bytes<0>*)<sym> = t716;

    // 0x140e37f8f: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = t717;

    // 0x140e37f98: and eax, r12d
    *(bytes<0>*)<sym> = t718;

    // 0x140e37f9d: cmp r14d, ebx
    *(bytes<0>*)<sym> = t719;

    // 0x140e37fa4: or edi, eax
    *(bytes<0>*)<sym> = t720;

    // 0x140e37fa8: or ecx, edx
    *(bytes<0>*)<sym> = t721;

    // 0x140e37fad: and eax, edx
    *(bytes<0>*)<sym> = t722;

    // 0x140e37fb1: cmp esi, r14d
    *(bytes<0>*)<sym> = t723;

    // 0x140e37fb7: or ecx, eax
    *(bytes<0>*)<sym> = t724;

    // 0x140e37fb9: or ecx, r10d
    *(bytes<0>*)<sym> = t725;

    // 0x140e37fbc: add edi, r13d
    *(bytes<0>*)<sym> = t726;

    // 0x140e37fbf: sub edi, ecx
    *(bytes<0>*)<sym> = t727;

    // 0x140e37fc1: add edi, 0x3e4
    *(bytes<0>*)<sym> = t728;

    // 0x140e37ff4: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v7669;

    // 0x140e37ffc: mov eax, edi
    *(bytes<0>*)<sym> = t729;

    // 0x140e3803b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t730;
    *(uint8_t*)0x7fff001fed8e = t731;
    *(uint8_t*)0x7fff001fed8d = t732;
    *(uint8_t*)0x7fff001fed8c = t733;
    *(uint8_t*)0x7fff001fed8b = t734;
    *(uint8_t*)0x7fff001fed8a = t735;
    *(uint8_t*)0x7fff001fed89 = t736;
    *(uint64_t*)0x7fff001fed88 = v7767;

    // 0x140e38078: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v7832;

    // 0x140e38082: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v7858;

    // 0x140e38115: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x1;

    // 0x140e3812d: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e3813a: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e38149: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0xfc400000;

    // 0x140e38165: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t737;
    *(uint8_t*)0x7fff001fee1e = t738;
    *(uint8_t*)0x7fff001fee1d = t739;
    *(uint8_t*)0x7fff001fee1c = t740;
    *(uint8_t*)0x7fff001fee1b = t741;
    *(uint8_t*)0x7fff001fee1a = t742;
    *(uint8_t*)0x7fff001fee19 = t743;
    *(uint64_t*)0x7fff001fee18 = v8171;

    // 0x140e38170: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t737;
    *(uint8_t*)0x7fff001fee46 = t738;
    *(uint8_t*)0x7fff001fee45 = t739;
    *(uint8_t*)0x7fff001fee44 = t740;
    *(uint8_t*)0x7fff001fee43 = t741;
    *(uint8_t*)0x7fff001fee42 = t742;
    *(uint8_t*)0x7fff001fee41 = t743;
    *(uint64_t*)0x7fff001fee40 = v8171;

    // 0x140e38174: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t744;
    *(uint8_t*)0x7fff001fee4e = t745;
    *(uint8_t*)0x7fff001fee4d = t746;
    *(uint8_t*)0x7fff001fee4c = t747;
    *(uint8_t*)0x7fff001fee4b = t748;
    *(uint8_t*)0x7fff001fee4a = t749;
    *(uint8_t*)0x7fff001fee49 = t750;
    *(uint64_t*)0x7fff001fee48 = v7268;

    // 0x140e38180: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t751;
    *(uint8_t*)0x7fff001fee76 = t752;
    *(uint8_t*)0x7fff001fee75 = t753;
    *(uint8_t*)0x7fff001fee74 = t754;
    *(uint8_t*)0x7fff001fee73 = t755;
    *(uint8_t*)0x7fff001fee72 = t756;
    *(uint8_t*)0x7fff001fee71 = t757;
    *(uint64_t*)0x7fff001fee70 = v8208;

    // 0x140e38189: mov qword ptr [r12 + 0x48], rax
    *(uint64_t*)0x7fff001fee88 = v8221;

    // 0x140e3818e: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t758;
    *(uint8_t*)0x7fff001fee96 = t759;
    *(uint8_t*)0x7fff001fee95 = t760;
    *(uint8_t*)0x7fff001fee94 = t761;
    *(uint8_t*)0x7fff001fee93 = t762;
    *(uint8_t*)0x7fff001fee92 = t763;
    *(uint8_t*)0x7fff001fee91 = t764;
    *(uint64_t*)0x7fff001fee90 = v8026;

    // 0x140e38193: mov qword ptr [r12 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t765;
    *(uint8_t*)0x7fff001feece = t766;
    *(uint8_t*)0x7fff001feecd = t767;
    *(uint8_t*)0x7fff001feecc = t768;
    *(uint8_t*)0x7fff001feecb = t769;
    *(uint8_t*)0x7fff001feeca = t770;
    *(uint8_t*)0x7fff001feec9 = t771;
    *(uint64_t*)0x7fff001feec8 = v7939;

    // 0x140e381c8: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t772;
    *(uint8_t*)0x7fff001fef2e = t773;
    *(uint8_t*)0x7fff001fef2d = t774;
    *(uint8_t*)0x7fff001fef2c = t775;
    *(uint8_t*)0x7fff001fef2b = t776;
    *(uint8_t*)0x7fff001fef2a = t777;
    *(uint8_t*)0x7fff001fef29 = t778;
    *(uint64_t*)0x7fff001fef28 = v8309;

    // 0x140e38217: imul r9d, r14d, 0xd3cde8f7
    *(bytes<0>*)<sym> = t779;

    // 0x140e38291: mov qword ptr [r12 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v8533;

    // 0x140e38364: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t780;
    *(uint8_t*)0x7fff001fef96 = t781;
    *(uint8_t*)0x7fff001fef95 = t782;
    *(uint8_t*)0x7fff001fef94 = t783;
    *(uint8_t*)0x7fff001fef93 = t784;
    *(uint8_t*)0x7fff001fef92 = t785;
    *(uint8_t*)0x7fff001fef91 = t786;
    *(uint64_t*)0x7fff001fef90 = v8784;

    // 0x140e38388: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t787;
    *(uint8_t*)0x7fff001fef9e = t788;
    *(uint8_t*)0x7fff001fef9d = t789;
    *(uint8_t*)0x7fff001fef9c = t790;
    *(uint8_t*)0x7fff001fef9b = t791;
    *(uint8_t*)0x7fff001fef9a = t792;
    *(uint8_t*)0x7fff001fef99 = t793;
    *(uint64_t*)0x7fff001fef98 = v8819;

    // 0x140e383f6: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t794;
    *(uint8_t*)0x7fff001fefb6 = t795;
    *(uint8_t*)0x7fff001fefb5 = t796;
    *(uint8_t*)0x7fff001fefb4 = t797;
    *(uint8_t*)0x7fff001fefb3 = t798;
    *(uint8_t*)0x7fff001fefb2 = t799;
    *(uint8_t*)0x7fff001fefb1 = t800;
    *(uint64_t*)0x7fff001fefb0 = v8960;

    // 0x140e38472: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9099;

    // 0x140e384ae: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9170;

    // 0x140e384f4: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v9223;

    // 0x140e370c7: push rbp
    *(uint8_t*)0x7fff001fee37 = t801;
    *(uint8_t*)0x7fff001fee36 = t802;
    *(uint8_t*)0x7fff001fee35 = t803;
    *(uint8_t*)0x7fff001fee34 = t804;
    *(uint8_t*)0x7fff001fee33 = t805;
    *(uint8_t*)0x7fff001fee32 = t806;
    *(uint8_t*)0x7fff001fee31 = t807;
    *(uint64_t*)0x7fff001fee30 = v9430;

    // 0x140e370fc: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd1f0842b4b3a9c5a;

    // 0x140e3710f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf340c6fe197e6bb4;

    // 0x140e37123: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf340c6fe197e6bb3;

    // 0x140e3715f: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v9579;

    // 0x140e3717d: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v9609;

    // 0x140e371ab: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v9669;

    // 0x140e371d9: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v9729;

    // 0x140e37207: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v9789;

    // 0x140e37235: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v9849;

    // 0x140e37246: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x3704e8dfc3b974fb;

    // 0x140e37249: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140e37259: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x3704e8dfc3b974fc;

    // 0x140e3726b: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v8184;

    // 0x140e37272: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v9903;

    // 0x140e372a3: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v9901;

    // 0x140e372c7: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v9508;

    // 0x140e37322: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10123;

    // 0x140e3739a: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10142;

    // 0x140e373e7: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v10340;

    // 0x140e373f5: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v10367;

    // 0x140e37403: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v10384;

    // 0x140e3740e: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10411;

    // 0x140e37415: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v9487;

    // 0x140e37482: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e3748f: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v10564;

    // 0x140e37501: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v10726;

    // 0x140e3750f: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x83;
    *(uint8_t*)0x7fff001fed96 = 0x40;
    *(uint8_t*)0x7fff001fed95 = 0x15;
    *(uint8_t*)0x7fff001fed94 = 0xef;
    *(uint8_t*)0x7fff001fed93 = 0x6f;
    *(uint8_t*)0x7fff001fed92 = 0x57;
    *(uint8_t*)0x7fff001fed91 = 0xb6;
    *(uint64_t*)0x7fff001fed90 = v9459;

    // 0x140e37575: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v10847;

    // 0x140e375f9: cmp qword ptr [rbp - 0x30], r10
    *(bytes<0>*)<sym> = v10847;

    // 0x140e37601: cmp rax, r10
    *(bytes<0>*)<sym> = v10999;

    // 0x140e37610: cmp r9, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e37626: cmp r11, rbx
    *(bytes<0>*)<sym> = v11015;

    // 0x140e3763a: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0xb4;
    *(uint8_t*)0x7fff001fecde = 0x73;
    *(uint8_t*)0x7fff001fecdd = 0xee;
    *(uint8_t*)0x7fff001fecdc = 0x7a;
    *(uint8_t*)0x7fff001fecdb = 0xc7;
    *(uint8_t*)0x7fff001fecda = 0xc8;
    *(uint8_t*)0x7fff001fecd9 = 0xba;
    *(uint64_t*)0x7fff001fecd8 = v11171;

    // 0x140e376df: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x51;
    *(uint8_t*)0x7fff001fecce = 0x27;
    *(uint8_t*)0x7fff001feccd = 0x8c;
    *(uint8_t*)0x7fff001feccc = 0x1b;
    *(uint8_t*)0x7fff001feccb = 0xe7;
    *(uint8_t*)0x7fff001fecca = 0x62;
    *(uint8_t*)0x7fff001fecc9 = 0xb2;
    *(uint64_t*)0x7fff001fecc8 = v11344;

    // 0x140e377a6: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t808;
    *(uint8_t*)0x7fff001fed86 = t809;
    *(uint8_t*)0x7fff001fed85 = t810;
    *(uint8_t*)0x7fff001fed84 = t811;
    *(uint8_t*)0x7fff001fed83 = t812;
    *(uint8_t*)0x7fff001fed82 = t813;
    *(uint8_t*)0x7fff001fed81 = t814;
    *(uint64_t*)0x7fff001fed80 = v11577;

    // 0x140e377b1: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t815;
    *(uint8_t*)0x7fff001fedfe = t816;
    *(uint8_t*)0x7fff001fedfd = t817;
    *(uint8_t*)0x7fff001fedfc = t818;
    *(uint8_t*)0x7fff001fedfb = t819;
    *(uint8_t*)0x7fff001fedfa = t820;
    *(uint8_t*)0x7fff001fedf9 = t821;
    *(uint64_t*)0x7fff001fedf8 = v11590;

    // 0x140e377b9: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t822;
    *(uint8_t*)0x7fff001fed8e = t823;
    *(uint8_t*)0x7fff001fed8d = t824;
    *(uint8_t*)0x7fff001fed8c = t825;
    *(uint8_t*)0x7fff001fed8b = t826;
    *(uint8_t*)0x7fff001fed8a = t827;
    *(uint8_t*)0x7fff001fed89 = t828;
    *(uint64_t*)0x7fff001fed88 = v11603;

    // 0x140e377c4: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v11616;

    // 0x140e377cc: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t829;
    *(uint8_t*)0x7fff001fed06 = t830;
    *(uint8_t*)0x7fff001fed05 = t831;
    *(uint8_t*)0x7fff001fed04 = t832;
    *(uint8_t*)0x7fff001fed03 = t833;
    *(uint8_t*)0x7fff001fed02 = t834;
    *(uint8_t*)0x7fff001fed01 = t835;
    *(uint64_t*)0x7fff001fed00 = v11629;

    // 0x140e377da: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t836;
    *(uint8_t*)0x7fff001fecfe = t837;
    *(uint8_t*)0x7fff001fecfd = t838;
    *(uint8_t*)0x7fff001fecfc = t839;
    *(uint8_t*)0x7fff001fecfb = t840;
    *(uint8_t*)0x7fff001fecfa = t841;
    *(uint8_t*)0x7fff001fecf9 = t842;
    *(uint64_t*)0x7fff001fecf8 = v11642;

    // 0x140e377e8: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t843;
    *(uint8_t*)0x7fff001fecf6 = t844;
    *(uint8_t*)0x7fff001fecf5 = t845;
    *(uint8_t*)0x7fff001fecf4 = t846;
    *(uint8_t*)0x7fff001fecf3 = t847;
    *(uint8_t*)0x7fff001fecf2 = t848;
    *(uint8_t*)0x7fff001fecf1 = t849;
    *(uint64_t*)0x7fff001fecf0 = v11655;

    // 0x140e377f6: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t850;
    *(uint8_t*)0x7fff001fed76 = t851;
    *(uint8_t*)0x7fff001fed75 = t852;
    *(uint8_t*)0x7fff001fed74 = t853;
    *(uint8_t*)0x7fff001fed73 = t854;
    *(uint8_t*)0x7fff001fed72 = t855;
    *(uint8_t*)0x7fff001fed71 = t856;
    *(uint64_t*)0x7fff001fed70 = v11668;

    // 0x140e37804: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t857;
    *(uint8_t*)0x7fff001fecd6 = t858;
    *(uint8_t*)0x7fff001fecd5 = t859;
    *(uint8_t*)0x7fff001fecd4 = t860;
    *(uint8_t*)0x7fff001fecd3 = t861;
    *(uint8_t*)0x7fff001fecd2 = t862;
    *(uint8_t*)0x7fff001fecd1 = t863;
    *(uint64_t*)0x7fff001fecd0 = v11681;

    // 0x140e3781d: mov qword ptr [rcx + r10], rbx
    *(uint8_t*)0x7fff001fed57 = 0xf1;
    *(uint8_t*)0x7fff001fed56 = 0xbd;
    *(uint8_t*)0x7fff001fed55 = 0x6c;
    *(uint8_t*)0x7fff001fed54 = 0x48;
    *(uint8_t*)0x7fff001fed53 = 0xd8;
    *(uint8_t*)0x7fff001fed52 = 0xb2;
    *(uint8_t*)0x7fff001fed51 = 0xed;
    *(uint64_t*)0x7fff001fed50 = v11698;

    // 0x140e37835: cmp r9, rax
    *(bytes<0>*)<sym> = t864;

    // 0x140e3784a: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xf1;
    *(uint8_t*)0x7fff001fecee = 0xbd;
    *(uint8_t*)0x7fff001feced = 0x6c;
    *(uint8_t*)0x7fff001fecec = 0x48;
    *(uint8_t*)0x7fff001feceb = 0xd8;
    *(uint8_t*)0x7fff001fecea = 0xb2;
    *(uint8_t*)0x7fff001fece9 = 0xed;
    *(uint64_t*)0x7fff001fece8 = v11743;

    // 0x140e37863: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xf1;
    *(uint8_t*)0x7fff001fece6 = 0xbd;
    *(uint8_t*)0x7fff001fece5 = 0x6c;
    *(uint8_t*)0x7fff001fece4 = 0x48;
    *(uint8_t*)0x7fff001fece3 = 0xd8;
    *(uint8_t*)0x7fff001fece2 = 0xb2;
    *(uint8_t*)0x7fff001fece1 = 0xed;
    *(uint64_t*)0x7fff001fece0 = v11760;

    // 0x140e37891: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xf1;
    *(uint8_t*)0x7fff001fed0e = 0xbd;
    *(uint8_t*)0x7fff001fed0d = 0x6c;
    *(uint8_t*)0x7fff001fed0c = 0x48;
    *(uint8_t*)0x7fff001fed0b = 0xd8;
    *(uint8_t*)0x7fff001fed0a = 0xb2;
    *(uint8_t*)0x7fff001fed09 = 0xed;
    *(uint64_t*)0x7fff001fed08 = v11783;

    // 0x140e378a7: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v11800;

    // 0x140e378bf: and eax, esi
    *(bytes<0>*)<sym> = t865;

    // 0x140e378e9: or r8d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t866;

    // 0x140e378f0: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t867;
    *(uint8_t*)0x7fff001fedde = t868;
    *(uint8_t*)0x7fff001feddd = t869;
    *(uint8_t*)0x7fff001feddc = t870;
    *(uint8_t*)0x7fff001feddb = t871;
    *(uint8_t*)0x7fff001fedda = t872;
    *(uint8_t*)0x7fff001fedd9 = t873;
    *(uint64_t*)0x7fff001fedd8 = v11874;

    // 0x140e3793a: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x12;
    *(uint8_t*)0x7fff001fed16 = 0x52;
    *(uint8_t*)0x7fff001fed15 = 0x6;
    *(uint8_t*)0x7fff001fed14 = 0x5b;
    *(uint8_t*)0x7fff001fed13 = 0xea;
    *(uint8_t*)0x7fff001fed12 = 0xdc;
    *(uint8_t*)0x7fff001fed11 = 0xf5;
    *(uint64_t*)0x7fff001fed10 = v11965;

    // 0x140e3797d: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x9c;
    *(uint8_t*)0x7fff001fedce = 0x8c;
    *(uint8_t*)0x7fff001fedcd = 0x8c;
    *(uint8_t*)0x7fff001fedcc = 0x5e;
    *(uint8_t*)0x7fff001fedcb = 0x6f;
    *(uint8_t*)0x7fff001fedca = 0xcc;
    *(uint8_t*)0x7fff001fedc9 = 0x39;
    *(uint64_t*)0x7fff001fedc8 = v12045;

    // 0x140e379a0: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12088;

    // 0x140e379cb: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11817;

    // 0x140e37a06: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0xff;
    *(uint8_t*)0x7fff001fed1e = 0xd6;
    *(uint8_t*)0x7fff001fed1d = 0xb6;
    *(uint8_t*)0x7fff001fed1c = 0x3;
    *(uint8_t*)0x7fff001fed1b = 0xe2;
    *(uint8_t*)0x7fff001fed1a = 0x7e;
    *(uint8_t*)0x7fff001fed19 = 0x1;
    *(uint64_t*)0x7fff001fed18 = v12211;

    // 0x140e37a1e: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12235;

    // 0x140e37a51: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x95;
    *(uint8_t*)0x7fff001feda6 = 0xb7;
    *(uint8_t*)0x7fff001feda5 = 0xab;
    *(uint8_t*)0x7fff001feda4 = 0xde;
    *(uint8_t*)0x7fff001feda3 = 0xfd;
    *(uint8_t*)0x7fff001feda2 = 0xfe;
    *(uint8_t*)0x7fff001feda1 = 0xdd;
    *(uint64_t*)0x7fff001feda0 = v12306;

    // 0x140e37ae0: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xfc;
    *(uint8_t*)0x7fff001fed26 = 0xa1;
    *(uint8_t*)0x7fff001fed25 = 0x89;
    *(uint8_t*)0x7fff001fed24 = 0x14;
    *(uint8_t*)0x7fff001fed23 = 0xee;
    *(uint8_t*)0x7fff001fed22 = 0xd9;
    *(uint8_t*)0x7fff001fed21 = 0xeb;
    *(uint64_t*)0x7fff001fed20 = v12475;

    // 0x140e37b23: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x81;
    *(uint8_t*)0x7fff001fed36 = 0xc4;
    *(uint8_t*)0x7fff001fed35 = 0x22;
    *(uint8_t*)0x7fff001fed34 = 0x94;
    *(uint8_t*)0x7fff001fed33 = 0x9;
    *(uint8_t*)0x7fff001fed32 = 0xbf;
    *(uint8_t*)0x7fff001fed31 = 0x4c;
    *(uint64_t*)0x7fff001fed30 = v12555;

    // 0x140e37b46: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v12596;

    // 0x140e37b69: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0xf1;
    *(uint8_t*)0x7fff001fed2e = 0xbd;
    *(uint8_t*)0x7fff001fed2d = 0x6c;
    *(uint8_t*)0x7fff001fed2c = 0x48;
    *(uint8_t*)0x7fff001fed2b = 0xd8;
    *(uint8_t*)0x7fff001fed2a = 0xb2;
    *(uint8_t*)0x7fff001fed29 = 0xed;
    *(uint64_t*)0x7fff001fed28 = v11777;

    // 0x140e37b9f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x5;
    *(uint8_t*)0x7fff001fed3e = 0xf6;
    *(uint8_t*)0x7fff001fed3d = 0xdd;
    *(uint8_t*)0x7fff001fed3c = 0xa7;
    *(uint8_t*)0x7fff001fed3b = 0xd4;
    *(uint8_t*)0x7fff001fed3a = 0xd0;
    *(uint8_t*)0x7fff001fed39 = 0xe2;
    *(uint64_t*)0x7fff001fed38 = v12704;

    // 0x140e37bb6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12728;

    // 0x140e37be9: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x6c;
    *(uint8_t*)0x7fff001fedb6 = 0x80;
    *(uint8_t*)0x7fff001fedb5 = 0xf5;
    *(uint8_t*)0x7fff001fedb4 = 0x31;
    *(uint8_t*)0x7fff001fedb3 = 0x99;
    *(uint8_t*)0x7fff001fedb2 = 0x65;
    *(uint8_t*)0x7fff001fedb1 = 0xef;
    *(uint64_t*)0x7fff001fedb0 = v12799;

    // 0x140e37d0f: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v13141;

    // 0x140e37d28: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13169;

    // 0x140e37d5b: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t874;
    *(uint8_t*)0x7fff001fedbe = t875;
    *(uint8_t*)0x7fff001fedbd = t876;
    *(uint8_t*)0x7fff001fedbc = t877;
    *(uint8_t*)0x7fff001fedbb = t878;
    *(uint8_t*)0x7fff001fedba = t879;
    *(uint8_t*)0x7fff001fedb9 = t880;
    *(uint64_t*)0x7fff001fedb8 = v13240;

    // 0x140e37d8c: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = t881;
    *(uint8_t*)0x7fff001fed46 = t882;
    *(uint8_t*)0x7fff001fed45 = t883;
    *(uint8_t*)0x7fff001fed44 = t884;
    *(uint8_t*)0x7fff001fed43 = t885;
    *(uint8_t*)0x7fff001fed42 = t886;
    *(uint8_t*)0x7fff001fed41 = t887;
    *(uint64_t*)0x7fff001fed40 = v13322;

    // 0x140e37d98: mov ecx, r11d
    *(bytes<0>*)<sym> = t888;

    // 0x140e37d9b: and ecx, esi
    *(bytes<0>*)<sym> = t889;

    // 0x140e37d9d: add ecx, ecx
    *(bytes<0>*)<sym> = t890;

    // 0x140e37d9f: lea r8d, [r11 + rsi]
    *(bytes<0>*)<sym> = t891;

    // 0x140e37da8: and r8d, eax
    *(bytes<0>*)<sym> = t892;

    // 0x140e37dab: neg ecx
    *(bytes<0>*)<sym> = t893;

    // 0x140e37dad: lea edx, [r11 + rcx]
    *(bytes<0>*)<sym> = t894;

    // 0x140e37db1: add edx, 0x457c7
    *(bytes<0>*)<sym> = t895;

    // 0x140e37db7: and edx, eax
    *(bytes<0>*)<sym> = t896;

    // 0x140e37dc7: and ecx, 0x3481c0
    *(bytes<0>*)<sym> = t897;

    // 0x140e37dcf: cmp r8d, esi
    *(bytes<0>*)<sym> = t898;

    // 0x140e37dd7: cmp edx, r8d
    *(bytes<0>*)<sym> = t899;

    // 0x140e37dec: mov qword ptr [r8 + r9], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11279;

    // 0x140e37df0: add edi, ebx
    *(bytes<0>*)<sym> = t900;

    // 0x140e37df8: lea r9d, [rdi + r10]
    *(bytes<0>*)<sym> = t901;

    // 0x140e37dff: and r8d, eax
    *(bytes<0>*)<sym> = t902;

    // 0x140e37e02: sub r9d, ecx
    *(bytes<0>*)<sym> = t903;

    // 0x140e37e05: sub r9d, esi
    *(bytes<0>*)<sym> = t904;

    // 0x140e37e08: and eax, r9d
    *(bytes<0>*)<sym> = t905;

    // 0x140e37e12: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t906;
    *(uint8_t*)0x7fff001fed4e = t907;
    *(uint8_t*)0x7fff001fed4d = t908;
    *(uint8_t*)0x7fff001fed4c = t909;
    *(uint8_t*)0x7fff001fed4b = t910;
    *(uint8_t*)0x7fff001fed4a = t911;
    *(uint8_t*)0x7fff001fed49 = t912;
    *(uint64_t*)0x7fff001fed48 = v11298;

    // 0x140e37e24: and r11d, 0x22c24
    *(bytes<0>*)<sym> = t913;

    // 0x140e37e2e: cmp r8d, r10d
    *(bytes<0>*)<sym> = t914;

    // 0x140e37e38: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t915;

    // 0x140e37e42: and r14d, ebx
    *(bytes<0>*)<sym> = t916;

    // 0x140e37e45: or r14d, r13d
    *(bytes<0>*)<sym> = t917;

    // 0x140e37e48: or ecx, esi
    *(bytes<0>*)<sym> = t918;

    // 0x140e37e4a: neg ecx
    *(bytes<0>*)<sym> = t919;

    // 0x140e37e4e: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t920;

    // 0x140e37e58: and edi, esi
    *(bytes<0>*)<sym> = t921;

    // 0x140e37e5c: cmp eax, r8d
    *(bytes<0>*)<sym> = t922;

    // 0x140e37e62: or ecx, edi
    *(bytes<0>*)<sym> = t923;

    // 0x140e37e64: or ecx, r11d
    *(bytes<0>*)<sym> = t924;

    // 0x140e37e67: add r14d, r9d
    *(bytes<0>*)<sym> = t925;

    // 0x140e37e6a: sub r14d, ecx
    *(bytes<0>*)<sym> = t926;

    // 0x140e37e7a: add r14d, 0x11612
    *(bytes<0>*)<sym> = t927;

    // 0x140e37ea8: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v13780;

    // 0x140e37ed1: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13856;

    // 0x140e37f0a: mov eax, r9d
    *(bytes<0>*)<sym> = t928;

    // 0x140e37f0d: and eax, edx
    *(bytes<0>*)<sym> = t929;

    // 0x140e37f0f: add eax, eax
    *(bytes<0>*)<sym> = t930;

    // 0x140e37f11: lea esi, [r9 + rdx]
    *(bytes<0>*)<sym> = t931;

    // 0x140e37f1b: and esi, r13d
    *(bytes<0>*)<sym> = t932;

    // 0x140e37f1e: neg eax
    *(bytes<0>*)<sym> = t933;

    // 0x140e37f20: lea r8d, [r9 + rax]
    *(bytes<0>*)<sym> = t934;

    // 0x140e37f24: add r8d, 0x82a8c
    *(bytes<0>*)<sym> = t935;

    // 0x140e37f2b: and r8d, r13d
    *(bytes<0>*)<sym> = t936;

    // 0x140e37f3c: and ecx, 0x8860ba
    *(bytes<0>*)<sym> = t937;

    // 0x140e37f45: cmp esi, edx
    *(bytes<0>*)<sym> = t938;

    // 0x140e37f4d: cmp r8d, esi
    *(bytes<0>*)<sym> = t939;

    // 0x140e37f53: add edi, r12d
    *(bytes<0>*)<sym> = t940;

    // 0x140e37f5b: lea r10d, [rdi + rbx]
    *(bytes<0>*)<sym> = t941;

    // 0x140e37f62: sub r10d, ecx
    *(bytes<0>*)<sym> = t942;

    // 0x140e37f65: sub r10d, edx
    *(bytes<0>*)<sym> = t943;

    // 0x140e37f72: and r14d, r13d
    *(bytes<0>*)<sym> = t944;

    // 0x140e37f75: and esi, r13d
    *(bytes<0>*)<sym> = t945;

    // 0x140e37f86: and r10d, 0x7c8
    *(bytes<0>*)<sym> = t946;

    // 0x140e37f8f: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = t947;

    // 0x140e37f98: and eax, r12d
    *(bytes<0>*)<sym> = t948;

    // 0x140e37f9d: cmp r14d, ebx
    *(bytes<0>*)<sym> = t949;

    // 0x140e37fa4: or edi, eax
    *(bytes<0>*)<sym> = t950;

    // 0x140e37fa8: or ecx, edx
    *(bytes<0>*)<sym> = t951;

    // 0x140e37fad: and eax, edx
    *(bytes<0>*)<sym> = t952;

    // 0x140e37fb1: cmp esi, r14d
    *(bytes<0>*)<sym> = t953;

    // 0x140e37fb7: or ecx, eax
    *(bytes<0>*)<sym> = t954;

    // 0x140e37fb9: or ecx, r10d
    *(bytes<0>*)<sym> = t955;

    // 0x140e37fbc: add edi, r13d
    *(bytes<0>*)<sym> = t956;

    // 0x140e37fbf: sub edi, ecx
    *(bytes<0>*)<sym> = t957;

    // 0x140e37fc1: add edi, 0x3e4
    *(bytes<0>*)<sym> = t958;

    // 0x140e37ff4: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14334;

    // 0x140e37ffc: mov eax, edi
    *(bytes<0>*)<sym> = t959;

    // 0x140e3803b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t960;
    *(uint8_t*)0x7fff001fed8e = t961;
    *(uint8_t*)0x7fff001fed8d = t962;
    *(uint8_t*)0x7fff001fed8c = t963;
    *(uint8_t*)0x7fff001fed8b = t964;
    *(uint8_t*)0x7fff001fed8a = t965;
    *(uint8_t*)0x7fff001fed89 = t966;
    *(uint64_t*)0x7fff001fed88 = v14432;

    // 0x140e38078: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v14497;

    // 0x140e38082: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x60;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x4;
    *(uint64_t*)0x7fff001fee00 = v14523;

    // 0x140e38115: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0xfc000001;

    // 0x140e3812d: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x140e3813a: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3fffff;

    // 0x140e38149: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x3fffff;

    // 0x140e38165: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t967;
    *(uint8_t*)0x7fff001fee1e = t968;
    *(uint8_t*)0x7fff001fee1d = t969;
    *(uint8_t*)0x7fff001fee1c = t970;
    *(uint8_t*)0x7fff001fee1b = t971;
    *(uint8_t*)0x7fff001fee1a = t972;
    *(uint8_t*)0x7fff001fee19 = t973;
    *(uint64_t*)0x7fff001fee18 = v14836;

    // 0x140e38170: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t967;
    *(uint8_t*)0x7fff001fee46 = t968;
    *(uint8_t*)0x7fff001fee45 = t969;
    *(uint8_t*)0x7fff001fee44 = t970;
    *(uint8_t*)0x7fff001fee43 = t971;
    *(uint8_t*)0x7fff001fee42 = t972;
    *(uint8_t*)0x7fff001fee41 = t973;
    *(uint64_t*)0x7fff001fee40 = v14836;

    // 0x140e38174: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t974;
    *(uint8_t*)0x7fff001fee4e = t975;
    *(uint8_t*)0x7fff001fee4d = t976;
    *(uint8_t*)0x7fff001fee4c = t977;
    *(uint8_t*)0x7fff001fee4b = t978;
    *(uint8_t*)0x7fff001fee4a = t979;
    *(uint8_t*)0x7fff001fee49 = t980;
    *(uint64_t*)0x7fff001fee48 = v13933;

    // 0x140e38180: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t981;
    *(uint8_t*)0x7fff001fee76 = t982;
    *(uint8_t*)0x7fff001fee75 = t983;
    *(uint8_t*)0x7fff001fee74 = t984;
    *(uint8_t*)0x7fff001fee73 = t985;
    *(uint8_t*)0x7fff001fee72 = t986;
    *(uint8_t*)0x7fff001fee71 = t987;
    *(uint64_t*)0x7fff001fee70 = v14873;

    // 0x140e38189: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v14886;

    // 0x140e3818e: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t988;
    *(uint8_t*)0x7fff001fee96 = t989;
    *(uint8_t*)0x7fff001fee95 = t990;
    *(uint8_t*)0x7fff001fee94 = t991;
    *(uint8_t*)0x7fff001fee93 = t992;
    *(uint8_t*)0x7fff001fee92 = t993;
    *(uint8_t*)0x7fff001fee91 = t994;
    *(uint64_t*)0x7fff001fee90 = v14691;

    // 0x140e38193: mov qword ptr [r12 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t995;
    *(uint8_t*)0x7fff001feece = t996;
    *(uint8_t*)0x7fff001feecd = t997;
    *(uint8_t*)0x7fff001feecc = t998;
    *(uint8_t*)0x7fff001feecb = t999;
    *(uint8_t*)0x7fff001feeca = t1000;
    *(uint8_t*)0x7fff001feec9 = t1001;
    *(uint64_t*)0x7fff001feec8 = v14604;

    // 0x140e381c8: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v14974;

    // 0x140e38217: imul r9d, r14d, 0xd3cde8f7
    *(bytes<0>*)<sym> = t1002;

    // 0x140e38291: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x3e;
    *(uint8_t*)0x7fff001fef36 = 0x41;
    *(uint8_t*)0x7fff001fef35 = 0x10;
    *(uint8_t*)0x7fff001fef34 = 0xc1;
    *(uint8_t*)0x7fff001fef33 = 0x74;
    *(uint8_t*)0x7fff001fef32 = 0x8;
    *(uint8_t*)0x7fff001fef31 = 0x2a;
    *(uint64_t*)0x7fff001fef30 = v15198;

    // 0x140e38364: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t1003;
    *(uint8_t*)0x7fff001fef96 = t1004;
    *(uint8_t*)0x7fff001fef95 = t1005;
    *(uint8_t*)0x7fff001fef94 = t1006;
    *(uint8_t*)0x7fff001fef93 = t1007;
    *(uint8_t*)0x7fff001fef92 = t1008;
    *(uint8_t*)0x7fff001fef91 = t1009;
    *(uint64_t*)0x7fff001fef90 = v15449;

    // 0x140e38388: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t1010;
    *(uint8_t*)0x7fff001fef9e = t1011;
    *(uint8_t*)0x7fff001fef9d = t1012;
    *(uint8_t*)0x7fff001fef9c = t1013;
    *(uint8_t*)0x7fff001fef9b = t1014;
    *(uint8_t*)0x7fff001fef9a = t1015;
    *(uint8_t*)0x7fff001fef99 = t1016;
    *(uint64_t*)0x7fff001fef98 = v15484;

    // 0x140e383f6: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t1017;
    *(uint8_t*)0x7fff001fefb6 = t1018;
    *(uint8_t*)0x7fff001fefb5 = t1019;
    *(uint8_t*)0x7fff001fefb4 = t1020;
    *(uint8_t*)0x7fff001fefb3 = t1021;
    *(uint8_t*)0x7fff001fefb2 = t1022;
    *(uint8_t*)0x7fff001fefb1 = t1023;
    *(uint64_t*)0x7fff001fefb0 = v15625;

    // 0x140e38472: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1024;
    *(uint8_t*)0x7fff001fefde = t1025;
    *(uint8_t*)0x7fff001fefdd = t1026;
    *(uint8_t*)0x7fff001fefdc = t1027;
    *(uint8_t*)0x7fff001fefdb = t1028;
    *(uint8_t*)0x7fff001fefda = t1029;
    *(uint8_t*)0x7fff001fefd9 = t1030;
    *(uint64_t*)0x7fff001fefd8 = v15764;

    // 0x140e384ae: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t1031;
    *(uint8_t*)0x7fff001fefe6 = t1032;
    *(uint8_t*)0x7fff001fefe5 = t1033;
    *(uint8_t*)0x7fff001fefe4 = t1034;
    *(uint8_t*)0x7fff001fefe3 = t1035;
    *(uint8_t*)0x7fff001fefe2 = t1036;
    *(uint8_t*)0x7fff001fefe1 = t1037;
    *(uint64_t*)0x7fff001fefe0 = v15835;

    // 0x140e384f4: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t1038;
    *(uint8_t*)0x7fff001fefee = t1039;
    *(uint8_t*)0x7fff001fefed = t1040;
    *(uint8_t*)0x7fff001fefec = t1041;
    *(uint8_t*)0x7fff001fefeb = t1042;
    *(uint8_t*)0x7fff001fefea = t1043;
    *(uint8_t*)0x7fff001fefe9 = t1044;
    *(uint64_t*)0x7fff001fefe8 = v15888;

    // 0x1403998bd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x98;
    *(uint64_t*)0x7fff001fee38 = 0x1403998c2;

    // 0x1403998ca: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x98;
    *(uint64_t*)0x7fff001feff8 = 0x1403998ce;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1045;
    *(uint8_t*)0x7fff001feff6 = t1046;
    *(uint8_t*)0x7fff001feff5 = t1047;
    *(uint8_t*)0x7fff001feff4 = t1048;
    *(uint8_t*)0x7fff001feff3 = t1049;
    *(uint8_t*)0x7fff001feff2 = t1050;
    *(uint8_t*)0x7fff001feff1 = t1051;
    *(uint64_t*)0x7fff001feff0 = v16125;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1052;
    *(uint8_t*)0x7fff001fefee = t1053;
    *(uint8_t*)0x7fff001fefed = t1054;
    *(uint8_t*)0x7fff001fefec = t1055;
    *(uint8_t*)0x7fff001fefeb = t1056;
    *(uint8_t*)0x7fff001fefea = t1057;
    *(uint8_t*)0x7fff001fefe9 = t1058;
    *(uint64_t*)0x7fff001fefe8 = v16133;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1059;
    *(uint8_t*)0x7fff001fefe6 = t1060;
    *(uint8_t*)0x7fff001fefe5 = t1061;
    *(uint8_t*)0x7fff001fefe4 = t1062;
    *(uint8_t*)0x7fff001fefe3 = t1063;
    *(uint8_t*)0x7fff001fefe2 = t1064;
    *(uint8_t*)0x7fff001fefe1 = t1065;
    *(uint64_t*)0x7fff001fefe0 = v16165;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1066;
    *(uint8_t*)0x7fff001fefde = t1067;
    *(uint8_t*)0x7fff001fefdd = t1068;
    *(uint8_t*)0x7fff001fefdc = t1069;
    *(uint8_t*)0x7fff001fefdb = t1070;
    *(uint8_t*)0x7fff001fefda = t1071;
    *(uint8_t*)0x7fff001fefd9 = t1072;
    *(uint64_t*)0x7fff001fefd8 = v16163;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0xad437f52cea4595a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1073;
    *(uint8_t*)0x0 = t1073;

    // 0xad437f52cea4595c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1074;
    *(uint8_t*)0x0 = t1074;

    // 0xad437f52cea4595e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1075;
    *(uint8_t*)0x0 = t1075;

    // 0xad437f52cea45960: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1076;
    *(uint8_t*)0x0 = t1076;

    // 0xad437f52cea45962: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1077;
    *(uint8_t*)0x0 = t1077;

    // 0xad437f52cea45964: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1078;
    *(uint8_t*)0x0 = t1078;

    // 0xad437f52cea45966: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1079;
    *(uint8_t*)0x0 = t1079;

    // 0xad437f52cea45968: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1080;
    *(uint8_t*)0x0 = t1080;

    // 0xad437f52cea4596a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1081;
    *(uint8_t*)0x0 = t1081;

    // 0xad437f52cea4596c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0xad437f52cea4596e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;

    // 0xad437f52cea45970: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1084;
    *(uint8_t*)0x0 = t1084;

    // 0xad437f52cea45972: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0xad437f52cea45974: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0xad437f52cea45976: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;

    // 0xad437f52cea45978: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1088;
    *(uint8_t*)0x0 = t1088;

    // 0xad437f52cea4597a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1089;
    *(uint8_t*)0x0 = t1089;

    // 0xad437f52cea4597c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1090;
    *(uint8_t*)0x0 = t1090;

    // 0xad437f52cea4597e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1091;
    *(uint8_t*)0x0 = t1091;

    // 0xad437f52cea45980: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1092;
    *(uint8_t*)0x0 = t1092;

    // 0xad437f52cea45982: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1093;
    *(uint8_t*)0x0 = t1093;

    // 0xad437f52cea45984: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1094;
    *(uint8_t*)0x0 = t1094;

    // 0xad437f52cea45986: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1095;
    *(uint8_t*)0x0 = t1095;

    // 0xad437f52cea45988: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1096;
    *(uint8_t*)0x0 = t1096;

    // 0xad437f52cea4598a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1097;
    *(uint8_t*)0x0 = t1097;

    // 0xad437f52cea4598c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1098;
    *(uint8_t*)0x0 = t1098;

    // 0xad437f52cea4598e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1099;
    *(uint8_t*)0x0 = t1099;

    // 0xad437f52cea45990: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1100;
    *(uint8_t*)0x0 = t1100;

    // 0xad437f52cea45992: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1101;
    *(uint8_t*)0x0 = t1101;

    // 0xad437f52cea45994: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1102;
    *(uint8_t*)0x0 = t1102;

    // 0xad437f52cea45996: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1103;
    *(uint8_t*)0x0 = t1103;

    // 0xad437f52cea45998: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1104;
    *(uint8_t*)0x0 = t1104;

    // 0xad437f52cea4599a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1105;
    *(uint8_t*)0x0 = t1105;

    // 0xad437f52cea4599c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1106;
    *(uint8_t*)0x0 = t1106;

    // 0xad437f52cea4599e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1107;
    *(uint8_t*)0x0 = t1107;

    // 0xad437f52cea459a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1108;
    *(uint8_t*)0x0 = t1108;

    // 0xad437f52cea459a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1109;
    *(uint8_t*)0x0 = t1109;

    // 0xad437f52cea459a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1110;
    *(uint8_t*)0x0 = t1110;

    // 0xad437f52cea459a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1111;
    *(uint8_t*)0x0 = t1111;

    // 0xad437f52cea459a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1112;
    *(uint8_t*)0x0 = t1112;

    // 0xad437f52cea459aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1113;
    *(uint8_t*)0x0 = t1113;
```
