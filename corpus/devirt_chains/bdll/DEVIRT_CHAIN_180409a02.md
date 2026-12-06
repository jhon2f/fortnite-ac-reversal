# Devirtualized pseudocode — chain bdll_180409a02

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180409a02` |
| seed | `0x4c62106ef5c154cd` |
| insns_emulated | `4000` |
| expected_insns | `1896` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x53a4eff2cd5b1dc2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1828 |
| raw mem_writes | 5703 |
| stmts after lifting | 3615 |
| constant-only writes before fold | 1698 |
| constant-only writes after fold  | 1698 |
| byte-stores coalesced | 175 |
| stmts killed by DCE | 1130 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.84 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x53a4eff2cd5b1dc4
```

## CSE common sub-expressions

```
    t1 = (v2935 * v2846)
    t2 = (v2937 + v2053)
    t3 = (v3160 ^ v2973)
    t4 = (v3228 ^ v2973)
    t5 = (v3296 ^ v2973)
    t6 = (v3364 ^ v2973)
    t7 = (v3432 ^ v2973)
    t8 = (v3500 ^ v2973)
    t9 = (v3561 ^ v2973)
   t10 = (v3619 ^ v2973)
   t11 = (v3687 ^ v2973)
   t12 = (v3748 ^ v2973)
   t13 = (v3806 ^ v2973)
   t14 = (v3916 ^ v2973)
   t15 = (v3982 + v2846)
   t16 = (v3995 + v3975)
   t17 = (v4003 >> 0x2)
   t18 = zext<?>(v4035)
   t19 = (v4114 + v2846)
   t20 = (v4116 + v4107)
   t21 = (v4124 >> 0x2)
   t22 = zext<?>(v4167)
   t23 = zext<?>(v4461)
   t24 = (v4618 ^ v4614)
   t25 = (v4620 * v4614)
   t26 = (v4631 >> 0x3c)
   t27 = (v4640 >> 0x20)
   t28 = (v4642 >> (zext<64>(extract<7:0>(v4633)) & 0x3f))
   t29 = (v4649 ^ v4627)
   t30 = (v4674 * v4614)
   t31 = (v4687 ^ v4685)
   t32 = (v4689 * v4685)
   t33 = (v4700 >> 0x3c)
   t34 = (v4709 >> 0x20)
   t35 = (v4711 >> (zext<64>(extract<7:0>(v4702)) & 0x3f))
   t36 = (v4718 ^ v4696)
   t37 = (v4725 * v4685)
   t38 = (v4681 ^ v4732)
   t39 = (v4743 ^ v4736)
   t40 = (v4754 ^ v4752)
   t41 = (v4756 * v4752)
   t42 = (v4767 >> 0x3c)
   t43 = (v4776 >> 0x20)
   t44 = (v4778 >> (zext<64>(extract<7:0>(v4769)) & 0x3f))
   t45 = (v4785 ^ v4763)
   t46 = (v4792 * v4752)
   t47 = (v4799 ^ v4732)
   t48 = (v4812 ^ v4810)
   t49 = (v4814 * v4810)
   t50 = (v4825 >> 0x3c)
   t51 = (v4834 >> 0x20)
   t52 = (v4836 >> (zext<64>(extract<7:0>(v4827)) & 0x3f))
   t53 = (v4850 ^ v4803)
   t54 = (v4852 | v4745)
   t55 = (v4843 ^ v4821)
   t56 = (v4866 * v4810)
   t57 = (v4873 ^ v4732)
   t58 = (v4884 ^ v4877)
   t59 = (v4886 | v4859)
   t60 = concat(0x0, ((v4947 == 1) ? 0x1 : 0x0))
   t61 = (v4953 ^ v4951)
   t62 = (v4955 * v4951)
   t63 = (v4966 >> 0x3c)
   t64 = (v4975 >> 0x20)
   t65 = (v4977 >> (zext<64>(extract<7:0>(v4968)) & 0x3f))
   t66 = zext<?>(v5000)
   t67 = (v4984 ^ v4962)
   t68 = (v5019 * v4951)
   t69 = (v5026 ^ v4732)
   t70 = (v5030 - v5037)
   t71 = (v5053 + v5045)
   t72 = (v5055 * v5001)
   t73 = (v5063 + v5037)
   t74 = (v5098 ^ v5096)
   t75 = (v5100 * v5096)
   t76 = (v5111 >> 0x3c)
   t77 = (v5120 >> 0x20)
   t78 = (v5122 >> (zext<64>(extract<7:0>(v5113)) & 0x3f))
   t79 = (v5138 ^ v5136)
   t80 = (v5140 * v5136)
   t81 = (v5151 >> 0x3c)
   t82 = (v5160 >> 0x20)
   t83 = (v5162 >> (zext<64>(extract<7:0>(v5153)) & 0x3f))
   t84 = (v5129 ^ v5107)
   t85 = (v5176 * v5096)
   t86 = (v5169 ^ v5147)
   t87 = (v5187 * v5136)
   t88 = (v5194 ^ v5183)
   t89 = (v5205 ^ v5198)
   t90 = (v5216 ^ v5214)
   t91 = (v5218 * v5214)
   t92 = (v5229 >> 0x3c)
   t93 = (v5238 >> 0x20)
   t94 = (v5240 >> (zext<64>(extract<7:0>(v5231)) & 0x3f))
   t95 = (v5247 ^ v5225)
   t96 = (v5254 * v5214)
   t97 = (v5261 ^ v5183)
   t98 = (v5272 ^ v5265)
   t99 = (v5283 ^ v5281)
  t100 = (v5285 * v5281)
  t101 = (v5296 >> 0x3c)
  t102 = (v5305 >> 0x20)
  t103 = (v5307 >> (zext<64>(extract<7:0>(v5298)) & 0x3f))
  t104 = (v5274 | v5207)
  t105 = (v5314 ^ v5292)
  t106 = (v5328 * v5281)
  t107 = (v5335 ^ v5183)
  t108 = (v5346 ^ v5339)
  t109 = (v5364 - v5088)
  t110 = (v5348 | v5321)
  t111 = concat(0x0, ((v5403 == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v5407)
  t113 = (v5428 ^ v5426)
  t114 = (v5430 * v5426)
  t115 = (v5441 >> 0x3c)
  t116 = (v5450 >> 0x20)
  t117 = (v5452 >> (zext<64>(extract<7:0>(v5443)) & 0x3f))
  t118 = (v5459 ^ v5437)
  t119 = (v5466 * v5426)
  t120 = (v5473 ^ v5183)
  t121 = (v5495 - v5088)
  t122 = (v5497 - v5387)
  t123 = (v5513 + v5505)
  t124 = (v5515 * v5408)
  t125 = (v5387 + v5712)
  t126 = (v5725 + v5088)
  t127 = (v5735 - v5727)
  t128 = (v5946 - v5088)
  t129 = (v5948 - v5387)
  t130 = (v5956 - v5712)
  t131 = (v5980 + v5972)
  t132 = (v5727 + v2792)
  t133 = (v6006 + v5998)
  t134 = (v6039 * v6041)
  t135 = (v6047 * v6041)
  t136 = (v6101 | v5001)
  t137 = (v6121 | v6108)
  t138 = (v6055 * v6135)
  t139 = (v6173 ^ v6165)
  t140 = (v6182 * v6175)
  t141 = (v6043 - v6146)
  t142 = (v6188 * v6119)
  t143 = (v6198 + v6146)
  t144 = (v6184 - v6202)
  t145 = (v6049 - v6202)
  t146 = (v6286 - v6288)
  t147 = (v6307 * v6290)
  t148 = (v6314 + v6288)
  t149 = (v6337 * v6339)
  t150 = (v6345 * v6339)
  t151 = (v6361 * v6353)
  t152 = (v6341 - v6367)
  t153 = (v6375 * v6196)
  t154 = (v6363 + v6383)
  t155 = (v6353 - v6389)
  t156 = (v6347 - v6367)
  t157 = (v6405 - v6383)
  t158 = (v6383 + v6367)
  t159 = (v6472 + v2975)
  t160 = (v6482 * v6484)
  t161 = (v6474 + v6486)
  t162 = (v6498 * v6484)
  t163 = (v6504 + v6500)
  t164 = (v6506 + v6552)
  t165 = (v6575 * v6577)
  t166 = (v6577 - v6583)
  t167 = (v6135 | v6387)
  t168 = (v6593 * v6585)
  t169 = (v6614 ^ v6606)
  t170 = (v6623 * v6616)
  t171 = (v6600 + v6583)
  t172 = (v6625 - v6629)
  t173 = (v6579 - v6629)
  t174 = (v6700 * v6583)
  t175 = (v6729 * v6484)
  t176 = (v6735 + v2941)
  t177 = (v6749 + v6731)
  t178 = (v6751 + v6745)
  t179 = (v6778 * v6780)
  t180 = (v6864 - v6840)
  t181 = (v6866 - v6860)
  t182 = (v6884 + v6882)
  t183 = (v6886 * v6894)
  t184 = (v6860 + v6896)
  t185 = (v6900 + v6840)
  t186 = (v6920 - v6896)
  t187 = (v6936 - v6902)
  t188 = (v6960 + v6958)
  t189 = (v6902 + v2792)
  t190 = (v6986 + v6978)
  t191 = (v7043 * v5001)
  t192 = (v7033 - v7051)
  t193 = (v7063 + v7055)
  t194 = (v7055 - v7073)
  t195 = (v7085 + v7077)
  t196 = (v7087 * v6894)
  t197 = (v7077 - v7095)
  t198 = (v7107 + v7099)
  t199 = (v7129 + v7121)
  t200 = (v7143 + v7051)
  t201 = (v7151 + v7073)
  t202 = (v7159 + v7095)
  t203 = (v7191 + v7183)
  t204 = (v7193 + v6020)
  t205 = concat(0x0, (((~(v7364) & ~(v7368)) == 1) ? 0x1 : 0x0))
  t206 = (v7391 * v7370)
  t207 = (v7644 * v7403)
  t208 = (v7869 - v7298)
  t209 = (v7992 - v7298)
  t210 = (v8005 - v7984)
  t211 = (v7984 + v7298)
  t212 = (v8013 * v7403)
  t213 = (v8057 ^ v8059)
  t214 = (v8080 - v8061)
  t215 = (v8096 - v8061)
  t216 = (v8104 - v8090)
  t217 = (v8061 + v8070)
  t218 = (v8120 + v8090)
  t219 = (v8112 * v7403)
  t220 = (v8128 + v8136)
  t221 = concat(0x0, ((v8163 == 1) ? 0x1 : 0x0))
  t222 = concat(0x0, (((~(v8193) & ~(v8197)) == 1) ? 0x1 : 0x0))
  t223 = (v8214 ^ v8059)
  t224 = (v8225 - v7990)
  t225 = (v8227 + v8216)
  t226 = (v8243 + v8235)
  t227 = (v8245 * v8201)
  t228 = zext<?>(v8257)
  t229 = zext<?>(v8260)
  t230 = zext<?>(v8268)
  t231 = (v8446 ^ v8223)
  t232 = (v8455 + v8448)
  t233 = (v8457 + v8467)
  t234 = (v8483 ^ v8223)
  t235 = (v7470 - v8438)
  t236 = (v8492 + v8485)
  t237 = (v8475 * v7403)
  t238 = (v8438 + v8508)
  t239 = (v8500 - v8508)
  t240 = (v8568 + v8520)
  t241 = (v8570 * v8199)
  t242 = zext<?>(v9254)
  t243 = concat(extract<63:8>(v9255), (extract<7:0>(v9252) ^ 0x1))
  t244 = zext<?>(v9268)
  t245 = zext<?>(v9275)
  t246 = (v9296 * v9276)
  t247 = concat(extract<63:8>(v9276), 0x0)
  t248 = (v9495 - v9304)
  t249 = (v9511 + v9503)
  t250 = (v9525 + v9073)
  t251 = (v9546 - v9538)
  t252 = zext<?>(v9662)
  t253 = concat(extract<63:8>(v9663), ((((~(v8193) & ~(v8197)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9271)))
  t254 = zext<?>(v9673)
  t255 = (v9548 * v9674)
  t256 = concat(0x0, (0x1 & (((~(v8193) & ~(v8197)) == 1) ? 0x1 : 0x0)))
  t257 = zext<?>(v9936)
  t258 = zext<?>(v9939)
  t259 = (v10029 - v9304)
  t260 = (v10045 - v9687)
  t261 = (v10065 ^ v10061)
  t262 = (v10067 * v10061)
  t263 = (v10078 >> 0x3c)
  t264 = (v10087 >> 0x20)
  t265 = (v10089 >> (zext<64>(extract<7:0>(v10080)) & 0x3f))
  t266 = (v10103 + v10053)
  t267 = (v10096 ^ v10074)
  t268 = (v10113 * v10061)
  t269 = (v10126 ^ v10124)
  t270 = (v10128 * v10124)
  t271 = (v10139 >> 0x3c)
  t272 = (v10148 >> 0x20)
  t273 = (v10150 >> (zext<64>(extract<7:0>(v10141)) & 0x3f))
  t274 = (v10157 ^ v10135)
  t275 = (v10164 * v10124)
  t276 = (v10171 ^ v10120)
  t277 = (v10182 ^ v10175)
  t278 = (v10193 ^ v10191)
  t279 = (v10195 * v10191)
  t280 = (v10206 >> 0x3c)
  t281 = (v10215 >> 0x20)
  t282 = (v10217 >> (zext<64>(extract<7:0>(v10208)) & 0x3f))
  t283 = (v10224 ^ v10202)
  t284 = (v10231 * v10191)
  t285 = (v10238 ^ v10120)
  t286 = (v10251 ^ v10249)
  t287 = (v10253 * v10249)
  t288 = (v10264 >> 0x3c)
  t289 = (v10273 >> 0x20)
  t290 = (v10275 >> (zext<64>(extract<7:0>(v10266)) & 0x3f))
  t291 = (v10289 ^ v10242)
  t292 = (v10291 | v10184)
  t293 = (v10282 ^ v10260)
  t294 = (v10305 * v10249)
  t295 = (v10312 ^ v10120)
  t296 = (v10323 ^ v10316)
  t297 = (v10105 * v10332)
  t298 = (v10325 | v10298)
  t299 = concat(0x0, ((v10343 == 1) ? 0x1 : 0x0))
  t300 = zext<?>(v10349)
  t301 = (v10361 ^ v10359)
  t302 = (v10363 * v10359)
  t303 = (v10374 >> 0x3c)
  t304 = (v10383 >> 0x20)
  t305 = (v10385 >> (zext<64>(extract<7:0>(v10376)) & 0x3f))
  t306 = (v10392 ^ v10370)
  t307 = (v10399 * v10359)
  t308 = (v10406 ^ v10120)
  t309 = (v10428 - v9073)
  t310 = (v10430 - v9304)
  t311 = (v10446 - v9687)
  t312 = (v10454 - v10334)
  t313 = (v10470 + v10462)
  t314 = (v9073 + v7246)
  t315 = (v10480 + v9525)
  t316 = (v10488 + v9687)
  t317 = (v10496 + v10334)
  t318 = (v10472 * v10357)
  t319 = (v10504 + v10518)
  t320 = (v10520 + v10514)
  t321 = (v10547 - v10549)
  t322 = (v10551 * v10559)
  t323 = (v10565 * v10549)
  t324 = (v10567 - v10561)
  t325 = (v10571 * v10332)
  t326 = (v10581 + v10561)
  t327 = (v10549 + v10585)
  t328 = -(v10585)
  t329 = (v10601 * v10512)
  t330 = (v10609 + v10593)
  t331 = zext<?>(v10643)
  t332 = zext<?>(v10648)
  t333 = concat(extract<63:8>(v10334), ((v7330 == 1) ? 0x1 : 0x0))
  t334 = concat(extract<63:8>(v10644), (v10642 | ((v7330 == 1) ? 0x1 : 0x0)))
  t335 = concat(extract<63:8>(v10512), 0x1)
  t336 = concat(extract<63:8>(v10512), (0x1 | ((v7330 == 1) ? 0x1 : 0x0)))
  t337 = concat(extract<63:8>(v10512), ((0x1 | ((v7330 == 1) ? 0x1 : 0x0)) & (v10642 | ((v7330 == 1) ? 0x1 : 0x0))))
  t338 = (v10688 | v10559)
  t339 = zext<?>(v10700)
  t340 = (v10692 | v10701)
  t341 = (v10703 | v10579)
  t342 = (v10710 * v10634)
  t343 = -(v10742)
  t344 = (v10803 | v10690)
  t345 = (v10649 | v10818)
  t346 = (v10836 | v10579)
  t347 = (v10850 * v10843)
  t348 = (v10856 + v10852)
  t349 = (v10888 * v10890)
  t350 = (v10858 * v10890)
  t351 = (v10890 - v10900)
  t352 = (v10902 * v9276)
  t353 = (v10892 - v10914)
  t354 = (v10922 - v10742)
  t355 = (v10938 * v10742)
  t356 = (v10944 * v10742)
  t357 = (v10950 * v10742)
  t358 = (v10940 - v10914)
  t359 = (v10946 - v10914)
  t360 = (v10952 - v10914)
  t361 = (v10910 + v10900)
  t362 = (v10994 * v9674)
  t363 = (v11002 - v11026)
  t364 = (v11010 - v11026)
  t365 = (v11018 + v11026)
  t366 = (v11030 * v10579)
  t367 = (v11038 - v11054)
  t368 = (v11046 + v11054)
  t369 = (v11058 * v10805)
  t370 = (v11066 + v11074)
  t371 = (v11099 ^ v7313)
  t372 = (v11126 + v11101)
  t373 = (v11270 * v11278)
  t374 = -(v11280)
  t375 = (v11298 + v11290)
  t376 = (v11300 + v11286)
  t377 = (v11318 + v11290)
  t378 = (v11308 * v11330)
  t379 = (v11322 - v11332)
  t380 = (v11344 + v11336)
  t381 = (v11362 + v11332)
  t382 = (v11346 * v11378)
  t383 = (v11370 + v11380)
  t384 = (v11442 * v11416)
  t385 = (v11448 * v11278)
  t386 = (v11434 + v11456)
  t387 = -(v11456)
  t388 = (v11476 * v11416)
  t389 = (v11482 * v11416)
  t390 = (v11478 + v11468)
  t391 = (v11484 + v11468)
  t392 = (v11488 * v11330)
  t393 = (v11460 + v11504)
  t394 = (v11496 - v11504)
  t395 = (v11518 * v11378)
  t396 = (v11526 + v11510)
  t397 = (v11576 * v11574)
  t398 = (v11582 + v11578)
  t399 = (v11584 * v7457)
  t400 = (v11816 * v11818)
  t401 = (v11820 * v11378)
  t402 = (v11824 + v11818)
  t403 = (v11947 * v11661)
  t404 = (v11937 - v11955)
  t405 = (v11971 + v11963)
  t406 = (v12128 * v12025)
  t407 = (v12152 - v12136)
  t408 = (v12170 + v12168)
  t409 = (v12180 - v11889)
  t410 = (v12172 * v12077)
  t411 = (v12190 - v12136)
  t412 = (v12202 - v12198)
  t413 = (v12218 + v12210)
  t414 = (v12124 + v7246)
  t415 = (v12228 + v12136)
  t416 = (v12236 + v12198)
  t417 = (v12252 + v12244)
  t418 = (v12220 * v12262)
  t419 = (v12254 + v12264)
  t420 = (v12319 + v12311)
  t421 = (v12321 * v12140)
  t422 = (v12311 - v12329)
  t423 = (v12341 + v12333)
  t424 = (v12343 * v12077)
  t425 = (v12333 - v12351)
  t426 = (v12363 + v12355)
  t427 = (v12365 * v12262)
  t428 = (v12377 + v11955)
  t429 = (v12393 + v12329)
  t430 = (v12401 + v12351)
  t431 = (v12409 + v12373)
  t432 = (v12417 + v10528)
  t433 = (v12433 + v12425)
  t434 = (v12621 * v12619)
  t435 = (v12627 >> 0x20)
  t436 = (v12636 >> 0x3c)
  t437 = (v12629 >> (zext<64>(extract<7:0>(v12638)) & 0x3f))
  t438 = (v12645 ^ v12623)
  t439 = (v12654 * v12619)
  t440 = (v12661 ^ v12617)
  t441 = (v12672 * v12665)
  t442 = -(v12674)
  t443 = (v12690 * v12665)
  t444 = -(v12692)
  t445 = (v12708 * v12665)
  t446 = -(v12710)
  t447 = (v12726 * v12665)
  t448 = (v12732 ^ v12617)
  t449 = (v12734 ^ v12728)
  t450 = (v12748 * v12665)
  t451 = (v12754 - v12750)
  t452 = extract<63:56>(v2059)
  t453 = extract<55:48>(v2059)
  t454 = extract<47:40>(v2059)
  t455 = extract<39:32>(v2059)
  t456 = extract<31:24>(v2059)
  t457 = extract<23:16>(v2059)
  t458 = extract<15:8>(v2059)
  t459 = extract<63:56>(v2050)
  t460 = extract<55:48>(v2050)
  t461 = extract<47:40>(v2050)
  t462 = extract<39:32>(v2050)
  t463 = extract<31:24>(v2050)
  t464 = extract<23:16>(v2050)
  t465 = extract<15:8>(v2050)
  t466 = extract<63:56>(v2056)
  t467 = extract<55:48>(v2056)
  t468 = extract<47:40>(v2056)
  t469 = extract<39:32>(v2056)
  t470 = extract<31:24>(v2056)
  t471 = extract<23:16>(v2056)
  t472 = extract<15:8>(v2056)
  t473 = extract<63:56>(v2048)
  t474 = extract<55:48>(v2048)
  t475 = extract<47:40>(v2048)
  t476 = extract<39:32>(v2048)
  t477 = extract<31:24>(v2048)
  t478 = extract<23:16>(v2048)
  t479 = extract<15:8>(v2048)
  t480 = extract<63:56>(v2049)
  t481 = extract<55:48>(v2049)
  t482 = extract<47:40>(v2049)
  t483 = extract<39:32>(v2049)
  t484 = extract<31:24>(v2049)
  t485 = extract<23:16>(v2049)
  t486 = extract<15:8>(v2049)
  t487 = extract<63:56>(v2055)
  t488 = extract<55:48>(v2055)
  t489 = extract<47:40>(v2055)
  t490 = extract<39:32>(v2055)
  t491 = extract<31:24>(v2055)
  t492 = extract<23:16>(v2055)
  t493 = extract<15:8>(v2055)
  t494 = extract<63:56>(v2054)
  t495 = extract<55:48>(v2054)
  t496 = extract<47:40>(v2054)
  t497 = extract<39:32>(v2054)
  t498 = extract<31:24>(v2054)
  t499 = extract<23:16>(v2054)
  t500 = extract<15:8>(v2054)
  t501 = extract<63:56>(v2051)
  t502 = extract<55:48>(v2051)
  t503 = extract<47:40>(v2051)
  t504 = extract<39:32>(v2051)
  t505 = extract<31:24>(v2051)
  t506 = extract<23:16>(v2051)
  t507 = extract<15:8>(v2051)
  t508 = extract<63:56>(v2247)
  t509 = extract<55:48>(v2247)
  t510 = extract<47:40>(v2247)
  t511 = extract<39:32>(v2247)
  t512 = extract<31:24>(v2247)
  t513 = extract<23:16>(v2247)
  t514 = extract<15:8>(v2247)
  t515 = extract<63:56>(v2058)
  t516 = extract<55:48>(v2058)
  t517 = extract<47:40>(v2058)
  t518 = extract<39:32>(v2058)
  t519 = extract<31:24>(v2058)
  t520 = extract<23:16>(v2058)
  t521 = extract<15:8>(v2058)
  t522 = extract<63:56>(v2053)
  t523 = extract<55:48>(v2053)
  t524 = extract<47:40>(v2053)
  t525 = extract<39:32>(v2053)
  t526 = extract<31:24>(v2053)
  t527 = extract<23:16>(v2053)
  t528 = extract<15:8>(v2053)
  t529 = extract<63:56>(v2057)
  t530 = extract<55:48>(v2057)
  t531 = extract<47:40>(v2057)
  t532 = extract<39:32>(v2057)
  t533 = extract<31:24>(v2057)
  t534 = extract<23:16>(v2057)
  t535 = extract<15:8>(v2057)
  t536 = extract<63:56>(v2805)
  t537 = extract<55:48>(v2805)
  t538 = extract<47:40>(v2805)
  t539 = extract<39:32>(v2805)
  t540 = extract<31:24>(v2805)
  t541 = extract<23:16>(v2805)
  t542 = extract<15:8>(v2805)
  t543 = extract<63:56>(v2831)
  t544 = extract<55:48>(v2831)
  t545 = extract<47:40>(v2831)
  t546 = extract<39:32>(v2831)
  t547 = extract<31:24>(v2831)
  t548 = extract<23:16>(v2831)
  t549 = extract<15:8>(v2831)
  t550 = extract<63:56>(v2941)
  t551 = extract<55:48>(v2941)
  t552 = extract<47:40>(v2941)
  t553 = extract<39:32>(v2941)
  t554 = extract<31:24>(v2941)
  t555 = extract<23:16>(v2941)
  t556 = extract<15:8>(v2941)
  t557 = extract<63:56>(v2960)
  t558 = extract<55:48>(v2960)
  t559 = extract<47:40>(v2960)
  t560 = extract<39:32>(v2960)
  t561 = extract<31:24>(v2960)
  t562 = extract<23:16>(v2960)
  t563 = extract<15:8>(v2960)
  t564 = extract<63:56>(v2975)
  t565 = extract<55:48>(v2975)
  t566 = extract<47:40>(v2975)
  t567 = extract<39:32>(v2975)
  t568 = extract<31:24>(v2975)
  t569 = extract<23:16>(v2975)
  t570 = extract<15:8>(v2975)
  t571 = extract<63:56>(v2988)
  t572 = extract<55:48>(v2988)
  t573 = extract<47:40>(v2988)
  t574 = extract<39:32>(v2988)
  t575 = extract<31:24>(v2988)
  t576 = extract<23:16>(v2988)
  t577 = extract<15:8>(v2988)
  t578 = extract<63:56>(v3001)
  t579 = extract<55:48>(v3001)
  t580 = extract<47:40>(v3001)
  t581 = extract<39:32>(v3001)
  t582 = extract<31:24>(v3001)
  t583 = extract<23:16>(v3001)
  t584 = extract<15:8>(v3001)
  t585 = extract<63:56>(v3040)
  t586 = extract<55:48>(v3040)
  t587 = extract<47:40>(v3040)
  t588 = extract<39:32>(v3040)
  t589 = extract<31:24>(v3040)
  t590 = extract<23:16>(v3040)
  t591 = extract<15:8>(v3040)
  t592 = extract<63:56>(v3172)
  t593 = extract<55:48>(v3172)
  t594 = extract<47:40>(v3172)
  t595 = extract<39:32>(v3172)
  t596 = extract<31:24>(v3172)
  t597 = extract<23:16>(v3172)
  t598 = extract<15:8>(v3172)
  t599 = extract<63:56>(v3240)
  t600 = extract<55:48>(v3240)
  t601 = extract<47:40>(v3240)
  t602 = extract<39:32>(v3240)
  t603 = extract<31:24>(v3240)
  t604 = extract<23:16>(v3240)
  t605 = extract<15:8>(v3240)
  t606 = extract<63:56>(v3308)
  t607 = extract<55:48>(v3308)
  t608 = extract<47:40>(v3308)
  t609 = extract<39:32>(v3308)
  t610 = extract<31:24>(v3308)
  t611 = extract<23:16>(v3308)
  t612 = extract<15:8>(v3308)
  t613 = extract<63:56>(v3376)
  t614 = extract<55:48>(v3376)
  t615 = extract<47:40>(v3376)
  t616 = extract<39:32>(v3376)
  t617 = extract<31:24>(v3376)
  t618 = extract<23:16>(v3376)
  t619 = extract<15:8>(v3376)
  t620 = extract<63:56>(v3444)
  t621 = extract<55:48>(v3444)
  t622 = extract<47:40>(v3444)
  t623 = extract<39:32>(v3444)
  t624 = extract<31:24>(v3444)
  t625 = extract<23:16>(v3444)
  t626 = extract<15:8>(v3444)
  t627 = extract<63:56>(v3512)
  t628 = extract<55:48>(v3512)
  t629 = extract<47:40>(v3512)
  t630 = extract<39:32>(v3512)
  t631 = extract<31:24>(v3512)
  t632 = extract<23:16>(v3512)
  t633 = extract<15:8>(v3512)
  t634 = extract<63:56>(v3563)
  t635 = extract<55:48>(v3563)
  t636 = extract<47:40>(v3563)
  t637 = extract<39:32>(v3563)
  t638 = extract<31:24>(v3563)
  t639 = extract<23:16>(v3563)
  t640 = extract<15:8>(v3563)
  t641 = extract<63:56>(v3631)
  t642 = extract<55:48>(v3631)
  t643 = extract<47:40>(v3631)
  t644 = extract<39:32>(v3631)
  t645 = extract<31:24>(v3631)
  t646 = extract<23:16>(v3631)
  t647 = extract<15:8>(v3631)
  t648 = extract<63:56>(v3699)
  t649 = extract<55:48>(v3699)
  t650 = extract<47:40>(v3699)
  t651 = extract<39:32>(v3699)
  t652 = extract<31:24>(v3699)
  t653 = extract<23:16>(v3699)
  t654 = extract<15:8>(v3699)
  t655 = extract<63:56>(v3750)
  t656 = extract<55:48>(v3750)
  t657 = extract<47:40>(v3750)
  t658 = extract<39:32>(v3750)
  t659 = extract<31:24>(v3750)
  t660 = extract<23:16>(v3750)
  t661 = extract<15:8>(v3750)
  t662 = extract<63:56>(v3818)
  t663 = extract<55:48>(v3818)
  t664 = extract<47:40>(v3818)
  t665 = extract<39:32>(v3818)
  t666 = extract<31:24>(v3818)
  t667 = extract<23:16>(v3818)
  t668 = extract<15:8>(v3818)
  t669 = extract<63:56>(v2973)
  t670 = extract<55:48>(v2973)
  t671 = extract<47:40>(v2973)
  t672 = extract<39:32>(v2973)
  t673 = extract<31:24>(v2973)
  t674 = extract<23:16>(v2973)
  t675 = extract<15:8>(v2973)
  t676 = extract<63:56>(v3924)
  t677 = extract<55:48>(v3924)
  t678 = extract<47:40>(v3924)
  t679 = extract<39:32>(v3924)
  t680 = extract<31:24>(v3924)
  t681 = extract<23:16>(v3924)
  t682 = extract<15:8>(v3924)
  t683 = extract<63:56>(v2846)
  t684 = extract<55:48>(v2846)
  t685 = extract<47:40>(v2846)
  t686 = extract<39:32>(v2846)
  t687 = extract<31:24>(v2846)
  t688 = extract<23:16>(v2846)
  t689 = extract<15:8>(v2846)
  t690 = (extract<31:0>(v4028) * 0x17c710d1)
  t691 = extract<63:56>(v4036)
  t692 = extract<55:48>(v4036)
  t693 = extract<47:40>(v4036)
  t694 = extract<39:32>(v4036)
  t695 = extract<31:24>(v4035)
  t696 = extract<23:16>(v4035)
  t697 = extract<15:8>(v4035)
  t698 = (extract<31:0>(v4160) * 0xb60a1407)
  t699 = extract<63:56>(v4168)
  t700 = extract<55:48>(v4168)
  t701 = extract<47:40>(v4168)
  t702 = extract<39:32>(v4168)
  t703 = extract<31:24>(v4167)
  t704 = extract<23:16>(v4167)
  t705 = extract<15:8>(v4167)
  t706 = (0xb4827162 ^ v4035)
  t707 = extract<31:24>(v4461)
  t708 = extract<23:16>(v4461)
  t709 = extract<15:8>(v4461)
  t710 = (extract<31:0>(v4949) & 0x1)
  t711 = extract<63:56>(v5001)
  t712 = extract<55:48>(v5001)
  t713 = extract<47:40>(v5001)
  t714 = extract<39:32>(v5001)
  t715 = extract<31:24>(v5000)
  t716 = extract<23:16>(v5000)
  t717 = extract<15:8>(v5000)
  t718 = (0x1 & extract<31:0>(v5405))
  t719 = extract<63:56>(v5408)
  t720 = extract<55:48>(v5408)
  t721 = extract<47:40>(v5408)
  t722 = extract<39:32>(v5408)
  t723 = extract<31:24>(v5407)
  t724 = extract<23:16>(v5407)
  t725 = extract<15:8>(v5407)
  t726 = extract<63:56>(v5477)
  t727 = extract<55:48>(v5477)
  t728 = extract<47:40>(v5477)
  t729 = extract<39:32>(v5477)
  t730 = extract<31:24>(v5477)
  t731 = extract<23:16>(v5477)
  t732 = extract<15:8>(v5477)
  t733 = extract<63:56>(v6020)
  t734 = extract<55:48>(v6020)
  t735 = extract<47:40>(v6020)
  t736 = extract<39:32>(v6020)
  t737 = extract<31:24>(v6020)
  t738 = extract<23:16>(v6020)
  t739 = extract<15:8>(v6020)
  t740 = extract<63:56>(v6262)
  t741 = extract<55:48>(v6262)
  t742 = extract<47:40>(v6262)
  t743 = extract<39:32>(v6262)
  t744 = extract<31:24>(v6262)
  t745 = extract<23:16>(v6262)
  t746 = extract<15:8>(v6262)
  t747 = extract<63:56>(v6252)
  t748 = extract<55:48>(v6252)
  t749 = extract<47:40>(v6252)
  t750 = extract<39:32>(v6252)
  t751 = extract<31:24>(v6252)
  t752 = extract<23:16>(v6252)
  t753 = extract<15:8>(v6252)
  t754 = extract<63:56>(v6318)
  t755 = extract<55:48>(v6318)
  t756 = extract<47:40>(v6318)
  t757 = extract<39:32>(v6318)
  t758 = extract<31:24>(v6318)
  t759 = extract<23:16>(v6318)
  t760 = extract<15:8>(v6318)
  t761 = extract<63:56>(v6453)
  t762 = extract<55:48>(v6453)
  t763 = extract<47:40>(v6453)
  t764 = extract<39:32>(v6453)
  t765 = extract<31:24>(v6453)
  t766 = extract<23:16>(v6453)
  t767 = extract<15:8>(v6453)
  t768 = extract<63:56>(v6556)
  t769 = extract<55:48>(v6556)
  t770 = extract<47:40>(v6556)
  t771 = extract<39:32>(v6556)
  t772 = extract<31:24>(v6556)
  t773 = extract<23:16>(v6556)
  t774 = extract<15:8>(v6556)
  t775 = extract<63:56>(v6681)
  t776 = extract<55:48>(v6681)
  t777 = extract<47:40>(v6681)
  t778 = extract<39:32>(v6681)
  t779 = extract<31:24>(v6681)
  t780 = extract<23:16>(v6681)
  t781 = extract<15:8>(v6681)
  t782 = extract<63:56>(v6710)
  t783 = extract<55:48>(v6710)
  t784 = extract<47:40>(v6710)
  t785 = extract<39:32>(v6710)
  t786 = extract<31:24>(v6710)
  t787 = extract<23:16>(v6710)
  t788 = extract<15:8>(v6710)
  t789 = extract<63:56>(v6759)
  t790 = extract<55:48>(v6759)
  t791 = extract<47:40>(v6759)
  t792 = extract<39:32>(v6759)
  t793 = extract<31:24>(v6759)
  t794 = extract<23:16>(v6759)
  t795 = extract<15:8>(v6759)
  t796 = extract<63:56>(v6790)
  t797 = extract<55:48>(v6790)
  t798 = extract<47:40>(v6790)
  t799 = extract<39:32>(v6790)
  t800 = extract<31:24>(v6790)
  t801 = extract<23:16>(v6790)
  t802 = extract<15:8>(v6790)
  t803 = extract<63:56>(v7000)
  t804 = extract<55:48>(v7000)
  t805 = extract<47:40>(v7000)
  t806 = extract<39:32>(v7000)
  t807 = extract<31:24>(v7000)
  t808 = extract<23:16>(v7000)
  t809 = extract<15:8>(v7000)
  t810 = extract<63:56>(v7219)
  t811 = extract<55:48>(v7219)
  t812 = extract<47:40>(v7219)
  t813 = extract<39:32>(v7219)
  t814 = extract<31:24>(v7219)
  t815 = extract<23:16>(v7219)
  t816 = extract<15:8>(v7219)
  t817 = extract<63:56>(v7246)
  t818 = extract<55:48>(v7246)
  t819 = extract<47:40>(v7246)
  t820 = extract<39:32>(v7246)
  t821 = extract<31:24>(v7246)
  t822 = extract<23:16>(v7246)
  t823 = extract<15:8>(v7246)
  t824 = extract<63:56>(v7259)
  t825 = extract<55:48>(v7259)
  t826 = extract<47:40>(v7259)
  t827 = extract<39:32>(v7259)
  t828 = extract<31:24>(v7259)
  t829 = extract<23:16>(v7259)
  t830 = extract<15:8>(v7259)
  t831 = extract<63:56>(v7272)
  t832 = extract<55:48>(v7272)
  t833 = extract<47:40>(v7272)
  t834 = extract<39:32>(v7272)
  t835 = extract<31:24>(v7272)
  t836 = extract<23:16>(v7272)
  t837 = extract<15:8>(v7272)
  t838 = extract<63:56>(v7300)
  t839 = extract<55:48>(v7300)
  t840 = extract<47:40>(v7300)
  t841 = extract<39:32>(v7300)
  t842 = extract<31:24>(v7300)
  t843 = extract<23:16>(v7300)
  t844 = extract<15:8>(v7300)
  t845 = extract<63:56>(v7313)
  t846 = extract<55:48>(v7313)
  t847 = extract<47:40>(v7313)
  t848 = extract<39:32>(v7313)
  t849 = extract<31:24>(v7313)
  t850 = extract<23:16>(v7313)
  t851 = extract<15:8>(v7313)
  t852 = (v7313 - v7326)
  t853 = (v7313 - v7340)
  t854 = extract<63:56>(v7418)
  t855 = extract<55:48>(v7418)
  t856 = extract<47:40>(v7418)
  t857 = extract<39:32>(v7418)
  t858 = extract<31:24>(v7418)
  t859 = extract<23:16>(v7418)
  t860 = extract<15:8>(v7418)
  t861 = extract<63:56>(v7444)
  t862 = extract<55:48>(v7444)
  t863 = extract<47:40>(v7444)
  t864 = extract<39:32>(v7444)
  t865 = extract<31:24>(v7444)
  t866 = extract<23:16>(v7444)
  t867 = extract<15:8>(v7444)
  t868 = extract<63:56>(v7457)
  t869 = extract<55:48>(v7457)
  t870 = extract<47:40>(v7457)
  t871 = extract<39:32>(v7457)
  t872 = extract<31:24>(v7457)
  t873 = extract<23:16>(v7457)
  t874 = extract<15:8>(v7457)
  t875 = extract<63:56>(v7472)
  t876 = extract<55:48>(v7472)
  t877 = extract<47:40>(v7472)
  t878 = extract<39:32>(v7472)
  t879 = extract<31:24>(v7472)
  t880 = extract<23:16>(v7472)
  t881 = extract<15:8>(v7472)
  t882 = extract<63:56>(v7298)
  t883 = extract<55:48>(v7298)
  t884 = extract<47:40>(v7298)
  t885 = extract<39:32>(v7298)
  t886 = extract<31:24>(v7298)
  t887 = extract<23:16>(v7298)
  t888 = extract<15:8>(v7298)
  t889 = (v8059 - v8152)
  t890 = (v8059 - v8182)
  t891 = extract<31:0>(v8223)
  t892 = (v8257 ^ 0xa090beb7)
  t893 = (v8260 + 0x25397ee4)
  t894 = extract<31:24>(v8268)
  t895 = extract<23:16>(v8268)
  t896 = extract<15:8>(v8268)
  t897 = extract<31:0>(v9252)
  t898 = (extract<7:0>(v9252) ^ 0x1)
  t899 = (v9268 & extract<31:0>(v9273))
  t900 = extract<63:56>(v9276)
  t901 = extract<55:48>(v9276)
  t902 = extract<47:40>(v9276)
  t903 = extract<39:32>(v9276)
  t904 = extract<31:24>(v9275)
  t905 = extract<23:16>(v9275)
  t906 = extract<15:8>(v9275)
  t907 = extract<63:56>(v9525)
  t908 = extract<55:48>(v9525)
  t909 = extract<47:40>(v9525)
  t910 = extract<39:32>(v9525)
  t911 = extract<31:24>(v9525)
  t912 = extract<23:16>(v9525)
  t913 = extract<15:8>(v9525)
  t914 = extract<31:0>(v9660)
  t915 = ((((~(v8193) & ~(v8197)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9271))
  t916 = zext<?>(v9672)
  t917 = extract<63:56>(v9674)
  t918 = extract<55:48>(v9674)
  t919 = extract<47:40>(v9674)
  t920 = extract<39:32>(v9674)
  t921 = extract<31:24>(v9673)
  t922 = extract<23:16>(v9673)
  t923 = extract<15:8>(v9673)
  t924 = (0x1 & (((~(v8193) & ~(v8197)) == 1) ? 0x1 : 0x0))
  t925 = zext<?>(v9935)
  t926 = (0x1 & v9936)
  t927 = extract<63:56>(v9940)
  t928 = extract<55:48>(v9940)
  t929 = extract<47:40>(v9940)
  t930 = extract<39:32>(v9940)
  t931 = extract<31:24>(v9939)
  t932 = extract<23:16>(v9939)
  t933 = extract<15:8>(v9939)
  t934 = (extract<31:0>(v10347) & concat(v8208, v8209, v8210, v8211))
  t935 = extract<63:56>(v10410)
  t936 = extract<55:48>(v10410)
  t937 = extract<47:40>(v10410)
  t938 = extract<39:32>(v10410)
  t939 = extract<31:24>(v10410)
  t940 = extract<23:16>(v10410)
  t941 = extract<15:8>(v10410)
  t942 = extract<63:56>(v10528)
  t943 = extract<55:48>(v10528)
  t944 = extract<47:40>(v10528)
  t945 = extract<39:32>(v10528)
  t946 = extract<31:24>(v10528)
  t947 = extract<23:16>(v10528)
  t948 = extract<15:8>(v10528)
  t949 = zext<?>(v10642)
  t950 = (v10643 & 0x1)
  t951 = ((0x1 | ((v7330 == 1) ? 0x1 : 0x0)) & (v10642 | ((v7330 == 1) ? 0x1 : 0x0)))
  t952 = zext<?>(v10699)
  t953 = extract<63:56>(v10615)
  t954 = extract<55:48>(v10615)
  t955 = extract<47:40>(v10615)
  t956 = extract<39:32>(v10615)
  t957 = extract<31:24>(v10615)
  t958 = extract<23:16>(v10615)
  t959 = extract<15:8>(v10615)
  t960 = extract<63:56>(v10732)
  t961 = extract<55:48>(v10732)
  t962 = extract<47:40>(v10732)
  t963 = extract<39:32>(v10732)
  t964 = extract<31:24>(v10732)
  t965 = extract<23:16>(v10732)
  t966 = extract<15:8>(v10732)
  t967 = extract<63:56>(v10690)
  t968 = extract<55:48>(v10690)
  t969 = extract<47:40>(v10690)
  t970 = extract<39:32>(v10690)
  t971 = extract<31:24>(v10349)
  t972 = extract<23:16>(v10349)
  t973 = extract<15:8>(v10349)
  t974 = extract<63:56>(v10818)
  t975 = extract<55:48>(v10818)
  t976 = extract<47:40>(v10818)
  t977 = extract<39:32>(v10818)
  t978 = extract<31:24>(v10818)
  t979 = extract<23:16>(v10818)
  t980 = extract<15:8>(v10818)
  t981 = extract<63:56>(v11078)
  t982 = extract<55:48>(v11078)
  t983 = extract<47:40>(v11078)
  t984 = extract<39:32>(v11078)
  t985 = extract<31:24>(v11078)
  t986 = extract<23:16>(v11078)
  t987 = extract<15:8>(v11078)
  t988 = extract<63:56>(v11384)
  t989 = extract<55:48>(v11384)
  t990 = extract<47:40>(v11384)
  t991 = extract<39:32>(v11384)
  t992 = extract<31:24>(v11384)
  t993 = extract<23:16>(v11384)
  t994 = extract<15:8>(v11384)
  t995 = extract<63:56>(v10896)
  t996 = extract<55:48>(v10896)
  t997 = extract<47:40>(v10896)
  t998 = extract<39:32>(v10896)
  t999 = extract<31:24>(v10896)
  t1000 = extract<23:16>(v10896)
  t1001 = extract<15:8>(v10896)
  t1002 = extract<63:56>(v11530)
  t1003 = extract<55:48>(v11530)
  t1004 = extract<47:40>(v11530)
  t1005 = extract<39:32>(v11530)
  t1006 = extract<31:24>(v11530)
  t1007 = extract<23:16>(v11530)
  t1008 = extract<15:8>(v11530)
  t1009 = extract<63:56>(v11592)
  t1010 = extract<55:48>(v11592)
  t1011 = extract<47:40>(v11592)
  t1012 = extract<39:32>(v11592)
  t1013 = extract<31:24>(v11592)
  t1014 = extract<23:16>(v11592)
  t1015 = extract<15:8>(v11592)
  t1016 = extract<63:56>(v11828)
  t1017 = extract<55:48>(v11828)
  t1018 = extract<47:40>(v11828)
  t1019 = extract<39:32>(v11828)
  t1020 = extract<31:24>(v11828)
  t1021 = extract<23:16>(v11828)
  t1022 = extract<15:8>(v11828)
  t1023 = extract<63:56>(v12268)
  t1024 = extract<55:48>(v12268)
  t1025 = extract<47:40>(v12268)
  t1026 = extract<39:32>(v12268)
  t1027 = extract<31:24>(v12268)
  t1028 = extract<23:16>(v12268)
  t1029 = extract<15:8>(v12268)
  t1030 = extract<63:56>(v12493)
  t1031 = extract<55:48>(v12493)
  t1032 = extract<47:40>(v12493)
  t1033 = extract<39:32>(v12493)
  t1034 = extract<31:24>(v12493)
  t1035 = extract<23:16>(v12493)
  t1036 = extract<15:8>(v12493)
  t1037 = extract<63:56>(v12497)
  t1038 = extract<55:48>(v12497)
  t1039 = extract<47:40>(v12497)
  t1040 = extract<39:32>(v12497)
  t1041 = extract<31:24>(v12497)
  t1042 = extract<23:16>(v12497)
  t1043 = extract<15:8>(v12497)
  t1044 = extract<63:56>(v12513)
  t1045 = extract<55:48>(v12513)
  t1046 = extract<47:40>(v12513)
  t1047 = extract<39:32>(v12513)
  t1048 = extract<31:24>(v12513)
  t1049 = extract<23:16>(v12513)
  t1050 = extract<15:8>(v12513)
  t1051 = extract<63:56>(v12471)
  t1052 = extract<55:48>(v12471)
  t1053 = extract<47:40>(v12471)
  t1054 = extract<39:32>(v12471)
  t1055 = extract<31:24>(v12471)
  t1056 = extract<23:16>(v12471)
  t1057 = extract<15:8>(v12471)
  t1058 = extract<63:56>(v12505)
  t1059 = extract<55:48>(v12505)
  t1060 = extract<47:40>(v12505)
  t1061 = extract<39:32>(v12505)
  t1062 = extract<31:24>(v12505)
  t1063 = extract<23:16>(v12505)
  t1064 = extract<15:8>(v12505)
  t1065 = extract<7:0>(v12750)
  t1066 = (0x2 * extract<7:0>(v12750))
  t1067 = (0x3 * extract<7:0>(v12750))
  t1068 = (0x4 * extract<7:0>(v12750))
  t1069 = (0x5 * extract<7:0>(v12750))
  t1070 = (0x6 * extract<7:0>(v12750))
  t1071 = (0x7 * extract<7:0>(v12750))
  t1072 = (0x8 * extract<7:0>(v12750))
  t1073 = (0x9 * extract<7:0>(v12750))
  t1074 = (0xa * extract<7:0>(v12750))
  t1075 = (0xb * extract<7:0>(v12750))
  t1076 = (0xc * extract<7:0>(v12750))
  t1077 = (0xd * extract<7:0>(v12750))
  t1078 = (0xe * extract<7:0>(v12750))
  t1079 = (0xf * extract<7:0>(v12750))
  t1080 = (0x10 * extract<7:0>(v12750))
  t1081 = (0x11 * extract<7:0>(v12750))
  t1082 = (0x12 * extract<7:0>(v12750))
  t1083 = (0x13 * extract<7:0>(v12750))
  t1084 = (0x14 * extract<7:0>(v12750))
  t1085 = (0x15 * extract<7:0>(v12750))
  t1086 = (0x16 * extract<7:0>(v12750))
  t1087 = (0x17 * extract<7:0>(v12750))
  t1088 = (0x18 * extract<7:0>(v12750))
  t1089 = (0x19 * extract<7:0>(v12750))
  t1090 = (0x1a * extract<7:0>(v12750))
  t1091 = (0x1b * extract<7:0>(v12750))
  t1092 = (0x1c * extract<7:0>(v12750))
  t1093 = (0x1d * extract<7:0>(v12750))
  t1094 = (0x1e * extract<7:0>(v12750))
  t1095 = (0x1f * extract<7:0>(v12750))
  t1096 = (0x20 * extract<7:0>(v12750))
  t1097 = (0x21 * extract<7:0>(v12750))
  t1098 = (0x22 * extract<7:0>(v12750))
  t1099 = (0x23 * extract<7:0>(v12750))
  t1100 = (0x24 * extract<7:0>(v12750))
  t1101 = (0x25 * extract<7:0>(v12750))
  t1102 = (0x26 * extract<7:0>(v12750))
  t1103 = (0x27 * extract<7:0>(v12750))
  t1104 = (0x28 * extract<7:0>(v12750))
  t1105 = (0x29 * extract<7:0>(v12750))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1816a6d75: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18116fb15: mov rbp, rsp
    rbp = v2770;

    // 0x18116fb1f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18116fb27: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18116fb33: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18116fb3f: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18116fb4b: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x18116fb53: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x18116fb5b: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x18116fb83: mov r8, rdi
    r8 = v2876;

    // 0x18116fb94: mov rsi, rdi
    rsi = v2899;

    // 0x18116fb97: mov r11, rdi
    r11 = v2899;

    // 0x18116fbaa: imul rdi, r8
    rdi = v2915;

    // 0x18116fbbb: imul rax, rdx
    rax = t1;

    // 0x18116fbbf: add rax, qword ptr [r12 + 0x138]
    rax = t2;

    // 0x18116fbce: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18116fbdd: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x18116fbe5: mov r14, qword ptr [r12 + 0xb8]
    r14 = v2054;

    // 0x18116fbf1: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18116fc00: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x18116fc1e: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18116fc2a: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x18116fcc0: xor r8, rsi
    r8 = t3;

    // 0x18116fd02: xor r8, rsi
    r8 = t4;

    // 0x18116fd44: xor r8, rsi
    r8 = t5;

    // 0x18116fd86: xor r8, rsi
    r8 = t6;

    // 0x18116fdc8: xor r8, rsi
    r8 = t7;

    // 0x18116fe0a: xor r8, rsi
    r8 = t8;

    // 0x18116fe32: mov rax, r9
    rax = v3014;

    // 0x18116fe35: xor rax, rsi
    rax = t9;

    // 0x18116fe77: xor r8, rsi
    r8 = t10;

    // 0x18116feb9: xor r8, rsi
    r8 = t11;

    // 0x18116fee1: mov rax, r14
    rax = v2975;

    // 0x18116fee4: xor rax, rsi
    rax = t12;

    // 0x18116ff26: xor r8, rsi
    r8 = t13;

    // 0x18116ff89: xor r8, rsi
    r8 = t14;

    // 0x18116ffb1: mov rax, rbx
    rax = v2848;

    // 0x18116ffcb: add rsi, rdx
    rsi = t15;

    // 0x18116ffce: add rsi, rax
    rsi = t16;

    // 0x18116ffdd: shr rsi, 2
    rsi = t17;

    // 0x18116ffe1: imul esi, eax
    rsi = t18;

    // 0x181170039: add rcx, rdx
    rcx = t19;

    // 0x18117003c: add rcx, rax
    rcx = t20;

    // 0x18117004f: shr rcx, 2
    rcx = t21;

    // 0x181170053: imul ecx, eax
    rcx = t22;

    // 0x181170064: mov rdx, r10
    rdx = v3068;

    // 0x181170067: mov rdi, r10
    rdi = v3068;

    // 0x18117006a: xor rdi, rsi
    rdi = v4183;

    // 0x181170071: mov rcx, rdi
    rcx = v4196;

    // 0x181170078: mov r15, rdi
    r15 = v4196;

    // 0x18117008c: mov r13, r10
    r13 = v3068;

    // 0x18117008f: xor r13, r14
    r13 = v4225;

    // 0x181170096: mov rcx, r13
    rcx = v4236;

    // 0x18117009d: mov r10, r13
    r10 = v4236;

    // 0x1811700bf: mov rsi, rdx
    rsi = v4185;

    // 0x1811700c2: mov r14, rdx
    r14 = v4185;

    // 0x1811700c5: xor r14, rdi
    r14 = v4287;

    // 0x1811700cc: mov rcx, r14
    rcx = v4300;

    // 0x1811700d3: mov rax, r14
    rax = v4300;

    // 0x1811700da: shr rax, cl
    rax = v4315;

    // 0x1811700f1: mov r14, rdx
    r14 = v4185;

    // 0x1811700fb: xor r14, rdi
    r14 = v4347;

    // 0x181170102: mov rcx, r14
    rcx = v4369;

    // 0x181170109: mov r13, r14
    r13 = v4369;

    // 0x181170150: mov rax, qword ptr [rbp - 0x50]
    rax = v4036;

    // 0x181170154: xor r13d, eax
    r13 = t23;

    // 0x18117015b: mov rbx, r11
    rbx = v4469;

    // 0x18117018f: xor rsi, r8
    rsi = v4528;

    // 0x181170196: mov rcx, rsi
    rcx = v4537;

    // 0x18117019d: mov r14, rsi
    r14 = v4537;

    // 0x1811701ab: mov r13, r15
    r13 = v4517;

    // 0x1811701ca: mov rsi, rcx
    rsi = v4610;

    // 0x1811701d7: mov r11, qword ptr [rbp - 0x30]
    r11 = v2975;

    // 0x1811701db: mov r8, r11
    r8 = v4616;

    // 0x1811701de: xor r8, rax
    r8 = t24;

    // 0x1811701e1: imul r8, rax
    r8 = t25;

    // 0x1811701e5: mov rcx, r8
    rcx = v4627;

    // 0x1811701e8: shr rcx, 0x3c
    rcx = t26;

    // 0x1811701ec: mov r9, r8
    r9 = v4627;

    // 0x1811701ef: shr r9, 0x20
    r9 = t27;

    // 0x1811701f3: shr r9, cl
    r9 = t28;

    // 0x1811701fc: xor r9, r8
    r9 = t29;

    // 0x1811701ff: imul r9, rax
    r9 = t30;

    // 0x18117020d: mov rdx, r11
    rdx = v4616;

    // 0x181170210: xor rdx, rax
    rdx = t31;

    // 0x181170213: imul rdx, rax
    rdx = t32;

    // 0x181170217: mov rcx, rdx
    rcx = v4696;

    // 0x18117021a: shr rcx, 0x3c
    rcx = t33;

    // 0x18117021e: mov r8, rdx
    r8 = v4696;

    // 0x181170221: shr r8, 0x20
    r8 = t34;

    // 0x181170225: shr r8, cl
    r8 = t35;

    // 0x181170228: xor r8, rdx
    r8 = t36;

    // 0x18117022b: imul r8, rax
    r8 = t37;

    // 0x18117022f: xor r9, r8
    r9 = t38;

    // 0x18117023c: xor rax, r9
    rax = t39;

    // 0x181170249: mov r10, r11
    r10 = v4616;

    // 0x18117024c: xor r10, rdx
    r10 = t40;

    // 0x18117024f: imul r10, rdx
    r10 = t41;

    // 0x181170253: mov rcx, r10
    rcx = v4763;

    // 0x181170256: shr rcx, 0x3c
    rcx = t42;

    // 0x18117025a: mov r9, r10
    r9 = v4763;

    // 0x18117025d: shr r9, 0x20
    r9 = t43;

    // 0x181170261: shr r9, cl
    r9 = t44;

    // 0x181170264: xor r9, r10
    r9 = t45;

    // 0x181170267: imul r9, rdx
    r9 = t46;

    // 0x18117026b: xor r9, r8
    r9 = t47;

    // 0x181170278: mov r10, r11
    r10 = v4616;

    // 0x18117027b: xor r10, rdx
    r10 = t48;

    // 0x18117027e: imul r10, rdx
    r10 = t49;

    // 0x181170282: mov rcx, r10
    rcx = v4821;

    // 0x181170285: shr rcx, 0x3c
    rcx = t50;

    // 0x181170289: mov r14, r10
    r14 = v4821;

    // 0x18117028c: shr r14, 0x20
    r14 = t51;

    // 0x181170290: shr r14, cl
    r14 = t52;

    // 0x18117029d: xor rcx, r9
    rcx = t53;

    // 0x1811702a0: or rcx, rax
    rcx = t54;

    // 0x1811702a3: xor r14, r10
    r14 = t55;

    // 0x1811702a6: imul r14, rdx
    r14 = t56;

    // 0x1811702aa: xor r14, r8
    r14 = t57;

    // 0x1811702b7: xor rdx, r14
    rdx = t58;

    // 0x1811702be: mov r15, qword ptr [rbp - 0x18]
    r15 = v2848;

    // 0x1811702c5: mov r14, qword ptr [rbp - 0x10]
    r14 = v2876;

    // 0x1811702dd: sub rax, rdi
    rax = v4921;

    // 0x1811702e0: imul rax, rsi
    rax = v4923;

    // 0x1811702e6: or rdx, rcx
    rdx = t59;

    // 0x1811702e9: sete sil
    rsi = t60;

    // 0x1811702f7: mov r9, r11
    r9 = v4616;

    // 0x1811702fa: xor r9, rdx
    r9 = t61;

    // 0x1811702fd: imul r9, rdx
    r9 = t62;

    // 0x181170301: mov rcx, r9
    rcx = v4962;

    // 0x181170304: shr rcx, 0x3c
    rcx = t63;

    // 0x181170308: mov r10, r9
    r10 = v4962;

    // 0x18117030b: shr r10, 0x20
    r10 = t64;

    // 0x18117030f: shr r10, cl
    r10 = t65;

    // 0x181170312: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4168;

    // 0x18117031a: and esi, r14d
    rsi = t66;

    // 0x181170321: xor r10, r9
    r10 = t67;

    // 0x181170324: imul r10, rdx
    r10 = t68;

    // 0x181170328: xor r10, r8
    r10 = t69;

    // 0x18117032b: add rax, rdi
    rax = v4931;

    // 0x18117032e: sub r10, rax
    r10 = t70;

    // 0x18117033b: add r14, r10
    r14 = t71;

    // 0x18117033e: imul r14, rsi
    r14 = t72;

    // 0x181170354: mov r10, rdx
    r10 = v5084;

    // 0x181170357: add r14, rax
    r14 = t73;

    // 0x181170364: mov rdx, r11
    rdx = v4616;

    // 0x181170367: xor rdx, rax
    rdx = t74;

    // 0x18117036a: imul rdx, rax
    rdx = t75;

    // 0x18117036e: mov rcx, rdx
    rcx = v5107;

    // 0x181170371: shr rcx, 0x3c
    rcx = t76;

    // 0x181170375: mov rsi, rdx
    rsi = v5107;

    // 0x181170378: shr rsi, 0x20
    rsi = t77;

    // 0x18117037c: shr rsi, cl
    rsi = t78;

    // 0x181170389: mov r8, r11
    r8 = v4616;

    // 0x18117038c: xor r8, rdi
    r8 = t79;

    // 0x18117038f: imul r8, rdi
    r8 = t80;

    // 0x181170393: mov rcx, r8
    rcx = v5147;

    // 0x181170396: shr rcx, 0x3c
    rcx = t81;

    // 0x18117039a: mov r9, r8
    r9 = v5147;

    // 0x18117039d: shr r9, 0x20
    r9 = t82;

    // 0x1811703a1: shr r9, cl
    r9 = t83;

    // 0x1811703a4: xor rsi, rdx
    rsi = t84;

    // 0x1811703a7: imul rsi, rax
    rsi = t85;

    // 0x1811703ab: xor r9, r8
    r9 = t86;

    // 0x1811703ae: imul r9, rdi
    r9 = t87;

    // 0x1811703b2: xor r9, rsi
    r9 = t88;

    // 0x1811703bf: xor rax, r9
    rax = t89;

    // 0x1811703cc: mov rdi, r11
    rdi = v4616;

    // 0x1811703cf: xor rdi, rdx
    rdi = t90;

    // 0x1811703d2: imul rdi, rdx
    rdi = t91;

    // 0x1811703d6: mov rcx, rdi
    rcx = v5225;

    // 0x1811703d9: shr rcx, 0x3c
    rcx = t92;

    // 0x1811703dd: mov r8, rdi
    r8 = v5225;

    // 0x1811703e0: shr r8, 0x20
    r8 = t93;

    // 0x1811703e4: shr r8, cl
    r8 = t94;

    // 0x1811703e7: xor r8, rdi
    r8 = t95;

    // 0x1811703ea: imul r8, rdx
    r8 = t96;

    // 0x1811703ee: xor r8, rsi
    r8 = t97;

    // 0x1811703fb: xor rdx, r8
    rdx = t98;

    // 0x181170408: mov r8, r11
    r8 = v4616;

    // 0x18117040b: xor r8, rdi
    r8 = t99;

    // 0x18117040e: imul r8, rdi
    r8 = t100;

    // 0x181170412: mov rcx, r8
    rcx = v5292;

    // 0x181170415: shr rcx, 0x3c
    rcx = t101;

    // 0x181170419: mov r9, r8
    r9 = v5292;

    // 0x18117041c: shr r9, 0x20
    r9 = t102;

    // 0x181170420: shr r9, cl
    r9 = t103;

    // 0x181170423: or rdx, rax
    rdx = t104;

    // 0x181170426: xor r9, r8
    r9 = t105;

    // 0x181170429: imul r9, rdi
    r9 = t106;

    // 0x18117042d: xor r9, rsi
    r9 = t107;

    // 0x18117043a: xor rax, r9
    rax = t108;

    // 0x18117044d: sub rbx, r14
    rbx = t109;

    // 0x181170457: imul rbx, rcx
    rbx = v5366;

    // 0x18117045d: or rax, rdx
    rax = t110;

    // 0x181170460: sete cl
    rcx = t111;

    // 0x181170463: and r10d, ecx
    r10 = t112;

    // 0x181170474: mov rdx, r11
    rdx = v4616;

    // 0x181170477: xor rdx, rax
    rdx = t113;

    // 0x18117047a: imul rdx, rax
    rdx = t114;

    // 0x18117047e: mov rcx, rdx
    rcx = v5437;

    // 0x181170481: shr rcx, 0x3c
    rcx = t115;

    // 0x181170485: mov rdi, rdx
    rdi = v5437;

    // 0x181170488: shr rdi, 0x20
    rdi = t116;

    // 0x18117048c: shr rdi, cl
    rdi = t117;

    // 0x18117048f: xor rdi, rdx
    rdi = t118;

    // 0x181170492: imul rdi, rax
    rdi = t119;

    // 0x181170496: xor rdi, rsi
    rdi = t120;

    // 0x1811704a0: mov rax, rdi
    rax = v5477;

    // 0x1811704a3: sub rax, r14
    rax = t121;

    // 0x1811704a6: sub rax, rbx
    rax = t122;

    // 0x1811704b3: add r8, rax
    r8 = t123;

    // 0x1811704c0: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3027;

    // 0x1811704c4: mov rdx, rdi
    rdx = v5525;

    // 0x1811704c7: xor rdx, r11
    rdx = v5523;

    // 0x1811704ce: mov rcx, rdx
    rcx = v5536;

    // 0x1811704d5: mov r9, rdx
    r9 = v5536;

    // 0x1811704e9: mov rax, rdi
    rax = v5525;

    // 0x1811704ec: mov r13, rdi
    r13 = v5525;

    // 0x1811704ef: xor rax, rsi
    rax = v5565;

    // 0x1811704f6: mov rcx, rax
    rcx = v5578;

    // 0x1811704fd: mov rdi, rax
    rdi = v5578;

    // 0x18117052f: mov rsi, r13
    rsi = v5569;

    // 0x181170532: xor rsi, rax
    rsi = v5645;

    // 0x181170539: mov rcx, rsi
    rcx = v5656;

    // 0x181170540: mov rdi, rsi
    rdi = v5656;

    // 0x181170561: imul r8, r10
    r8 = t124;

    // 0x18117056b: lea rsi, [rbx + r8]
    rsi = t125;

    // 0x18117056f: add rsi, r14
    rsi = t126;

    // 0x18117057c: sub rax, rsi
    rax = t127;

    // 0x18117059e: mov r12, r13
    r12 = v5569;

    // 0x1811705a1: xor r12, rdi
    r12 = v5778;

    // 0x1811705a8: mov rcx, r12
    rcx = v5789;

    // 0x1811705af: mov r11, r12
    r11 = v5789;

    // 0x1811705b6: shr r11, cl
    r11 = v5804;

    // 0x1811705d6: mov r10, rdi
    r10 = v5853;

    // 0x1811705e3: mov rdi, r13
    rdi = v5569;

    // 0x1811705e6: xor rdi, r11
    rdi = v5857;

    // 0x1811705ed: mov rcx, rdi
    rcx = v5868;

    // 0x1811705f4: mov r15, rdi
    r15 = v5868;

    // 0x181170616: mov rcx, r15
    rcx = v5928;

    // 0x181170619: sub rcx, r14
    rcx = t128;

    // 0x18117061c: sub rcx, rbx
    rcx = t129;

    // 0x18117061f: sub rcx, r8
    rcx = t130;

    // 0x181170622: sub rcx, rax
    rcx = v5964;

    // 0x18117062f: add rdx, rcx
    rdx = t131;

    // 0x181170632: add rsi, qword ptr [rbp - 0x68]
    rsi = t132;

    // 0x181170636: add rsi, rax
    rsi = v5990;

    // 0x181170643: add rax, rsi
    rax = t133;

    // 0x18117064a: add rax, rdx
    rax = v6008;

    // 0x18117065b: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2805;

    // 0x181170662: imul r8, rdi
    r8 = t134;

    // 0x181170670: imul r9, rdi
    r9 = t135;

    // 0x181170674: mov r14, qword ptr [rbp - 0x88]
    r14 = v4185;

    // 0x18117067b: sub rdi, r14
    rdi = v6041;

    // 0x18117068c: mov rax, qword ptr [rbp - 0x90]
    rax = v4903;

    // 0x181170693: imul r13, rax
    r13 = v6065;

    // 0x1811706a1: mov r10, qword ptr [rbp - 0x40]
    r10 = v4656;

    // 0x1811706b3: add r15, rdx
    r15 = v6087;

    // 0x1811706b6: imul r15, rax
    r15 = v6089;

    // 0x1811706be: or rax, qword ptr [rbp - 0x10]
    rax = t136;

    // 0x1811706c2: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5745;

    // 0x1811706c6: mov r11, rcx
    r11 = v6115;

    // 0x1811706c9: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5408;

    // 0x1811706cd: or r11, rsi
    r11 = v6119;

    // 0x1811706d0: or r11, rax
    r11 = t137;

    // 0x1811706d3: or rax, r10
    rax = v6108;

    // 0x1811706d6: imul rdi, rax
    rdi = t138;

    // 0x1811706da: add rdi, r14
    rdi = v6142;

    // 0x1811706f8: mov r12, qword ptr [rbp - 0x50]
    r12 = v4036;

    // 0x1811706fc: xor r12, r14
    r12 = t139;

    // 0x181170709: imul rbx, r12
    rbx = t140;

    // 0x18117070d: sub r8, rdi
    r8 = t141;

    // 0x181170710: mov r12, rsi
    r12 = v6119;

    // 0x181170713: imul r8, rsi
    r8 = t142;

    // 0x181170717: add r8, rdi
    r8 = t143;

    // 0x18117071a: sub rbx, r8
    rbx = t144;

    // 0x181170721: sub r9, r8
    r9 = t145;

    // 0x181170724: sub r9, rbx
    r9 = v6222;

    // 0x181170727: add rbx, r8
    rbx = v6202;

    // 0x18117072a: mov r8, qword ptr [rbp - 0x78]
    r8 = v5899;

    // 0x181170732: add rbx, r9
    rbx = v6238;

    // 0x181170735: mov r14, qword ptr [rbp - 0xb8]
    r14 = v2673;

    // 0x18117073c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6020;

    // 0x181170747: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2831;

    // 0x18117074e: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3014;

    // 0x181170755: sub rdi, r9
    rdi = t146;

    // 0x181170758: or r11, r8
    r11 = v6128;

    // 0x18117075b: mov rsi, r8
    rsi = v6246;

    // 0x18117075e: or r11, r10
    r11 = v6298;

    // 0x181170761: imul r11, rdi
    r11 = t147;

    // 0x181170765: add r11, r9
    r11 = t148;

    // 0x181170776: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2960;

    // 0x18117077d: imul rdi, r9
    rdi = t149;

    // 0x18117078b: imul r8, r9
    r8 = t150;

    // 0x18117078f: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3027;

    // 0x181170793: sub r9, rbx
    r9 = v6339;

    // 0x181170796: mov r11, rax
    r11 = v6135;

    // 0x181170799: imul r11, r9
    r11 = t151;

    // 0x18117079d: add rbx, r11
    rbx = v6363;

    // 0x1811707a0: sub rdi, rbx
    rdi = t152;

    // 0x1811707a3: imul rdi, r12
    rdi = t153;

    // 0x1811707a7: mov r10, r12
    r10 = v6196;

    // 0x1811707aa: add r11, rdi
    r11 = t154;

    // 0x1811707ad: sub r9, r11
    r9 = t155;

    // 0x1811707b0: sub r8, rbx
    r8 = t156;

    // 0x1811707b3: sub r8, rdi
    r8 = t157;

    // 0x1811707b6: add rdi, rbx
    rdi = t158;

    // 0x1811707bd: sub r8, r9
    r8 = v6413;

    // 0x1811707c0: add rdi, r9
    rdi = v6421;

    // 0x1811707c7: add rdi, r8
    rdi = v6441;

    // 0x1811707db: add rdi, qword ptr [rbp - 0x30]
    rdi = t159;

    // 0x1811707e9: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2846;

    // 0x1811707f0: imul r8, r12
    r8 = t160;

    // 0x1811707f4: add rdi, r8
    rdi = t161;

    // 0x181170801: imul r8, r12
    r8 = t162;

    // 0x18117080f: add r9, r8
    r9 = t163;

    // 0x18117081c: mov r8, qword ptr [rbp - 0x18]
    r8 = v2848;

    // 0x181170833: or r8, rsi
    r8 = v6538;

    // 0x181170836: imul rdi, r8
    rdi = v6490;

    // 0x18117083a: add r9, rdi
    r9 = t164;

    // 0x18117084e: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2988;

    // 0x181170855: imul rdi, r9
    rdi = t165;

    // 0x181170859: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3001;

    // 0x181170860: sub r9, rbx
    r9 = t166;

    // 0x181170863: or rax, r10
    rax = t167;

    // 0x181170866: imul rax, r9
    rax = t168;

    // 0x181170877: mov r11, qword ptr [rbp - 0x60]
    r11 = v4168;

    // 0x18117087b: xor r11, r9
    r11 = t169;

    // 0x181170888: imul r9, r11
    r9 = t170;

    // 0x18117088c: add rax, rbx
    rax = t171;

    // 0x18117088f: sub r9, rax
    r9 = t172;

    // 0x181170896: mov r10, rcx
    r10 = v6115;

    // 0x181170899: sub rdi, rax
    rdi = t173;

    // 0x18117089c: sub rdi, r9
    rdi = v6651;

    // 0x18117089f: add r9, rax
    r9 = v6629;

    // 0x1811708a2: mov r11, rsi
    r11 = v6305;

    // 0x1811708a9: add r9, rdi
    r9 = v6667;

    // 0x1811708bd: imul rax, rbx
    rax = t174;

    // 0x1811708c5: add rax, rbx
    rax = v6583;

    // 0x1811708d9: imul rax, r12
    rax = t175;

    // 0x1811708e7: add rdi, qword ptr [rbp - 0xe8]
    rdi = t176;

    // 0x1811708ee: imul rdi, r8
    rdi = v6737;

    // 0x1811708fc: add r8, rax
    r8 = t177;

    // 0x1811708ff: add r8, rdi
    r8 = t178;

    // 0x181170913: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3040;

    // 0x18117091a: imul rax, rdi
    rax = t179;

    // 0x181170922: add rax, rdi
    rax = v6780;

    // 0x181170936: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3053;

    // 0x181170945: add rax, rdi
    rax = v6811;

    // 0x181170960: mov r9, qword ptr [rbp - 0x38]
    r9 = v5374;

    // 0x181170964: imul rax, r9
    rax = v6850;

    // 0x181170968: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5477;

    // 0x18117096f: sub rdi, r13
    rdi = t180;

    // 0x181170972: sub rdi, rax
    rdi = t181;

    // 0x181170975: mov r8, rdi
    r8 = v6874;

    // 0x181170982: add rdi, r8
    rdi = t182;

    // 0x181170985: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5408;

    // 0x181170989: imul rdi, rcx
    rdi = t183;

    // 0x18117098d: lea r8, [rax + rdi]
    r8 = t184;

    // 0x181170991: add r8, r13
    r8 = t185;

    // 0x181170994: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5928;

    // 0x18117099e: sub rsi, rdi
    rsi = t186;

    // 0x1811709ab: sub rax, r8
    rax = t187;

    // 0x1811709b2: sub rsi, rax
    rsi = v6928;

    // 0x1811709b5: mov rdi, rsi
    rdi = v6950;

    // 0x1811709c2: add rsi, rdi
    rsi = t188;

    // 0x1811709c5: add r8, qword ptr [rbp - 0x68]
    r8 = t189;

    // 0x1811709c9: add r8, rax
    r8 = v6970;

    // 0x1811709d6: add rax, r8
    rax = t190;

    // 0x1811709dd: add rax, rsi
    rax = v6988;

    // 0x1811709f6: add rax, qword ptr [rbp - 0xf8]
    rax = v2818;

    // 0x181170a0d: imul rsi, qword ptr [rbp - 0x10]
    rsi = t191;

    // 0x181170a12: sub rdx, rsi
    rdx = t192;

    // 0x181170a1f: add rdi, rdx
    rdi = t193;

    // 0x181170a22: imul rdi, r9
    rdi = v7065;

    // 0x181170a26: sub rdx, rdi
    rdx = t194;

    // 0x181170a33: add r8, rdx
    r8 = t195;

    // 0x181170a36: imul r8, rcx
    r8 = t196;

    // 0x181170a3a: sub rdx, r8
    rdx = t197;

    // 0x181170a47: add r9, rdx
    r9 = t198;

    // 0x181170a4e: sub rdx, r9
    rdx = v7099;

    // 0x181170a5b: add r10, rdx
    r10 = t199;

    // 0x181170a65: add r15, rsi
    r15 = t200;

    // 0x181170a68: add r15, rdi
    r15 = t201;

    // 0x181170a6b: add r15, r8
    r15 = t202;

    // 0x181170a6e: add r15, r9
    r15 = v7167;

    // 0x181170a71: add r15, r10
    r15 = v7175;

    // 0x181170a7e: add rax, r15
    rax = t203;

    // 0x181170a81: add rax, qword ptr [rbp - 0x28]
    rax = t204;

    // 0x181170a85: mov r12, r14
    r12 = v6260;

    // 0x181170a8f: pop rbp
    rbp = v2057;

    // 0x1815393c0: mov rbp, rsp
    rbp = v7224;

    // 0x1815393ca: mov rax, qword ptr [r12]
    rax = v6262;

    // 0x1815393d2: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1815393db: mov rax, qword ptr [r12 + 0x38]
    rax = v6252;

    // 0x1815393e7: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1815393f3: mov r9, qword ptr [r12 + 0x78]
    r9 = v6318;

    // 0x1815393f8: mov rax, qword ptr [r12 + 0x80]
    rax = v6453;

    // 0x181539407: mov rsi, qword ptr [r12 + 0x198]
    rsi = v7000;

    // 0x18153942e: mov rcx, r12
    rcx = v7209;

    // 0x18153943a: seta dl
    rdx = t205;

    // 0x18153943d: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x181539450: mov rax, rsi
    rax = v7385;

    // 0x181539453: mov r10, rsi
    r10 = v7385;

    // 0x181539456: sub rax, rdi
    rax = v7387;

    // 0x181539459: imul rax, rdx
    rax = t206;

    // 0x18153945d: mov r15, rdx
    r15 = v7370;

    // 0x18153946c: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x18153947b: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x181539487: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v6681;

    // 0x181539496: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v6710;

    // 0x1815394a5: mov r12, qword ptr [r12 + 0x120]
    r12 = v2058;

    // 0x1815394ad: mov rsi, qword ptr [rcx + 0x178]
    rsi = v6790;

    // 0x1815394bb: mov rsi, qword ptr [rcx + 0x190]
    rsi = v6821;

    // 0x1815394dd: mov rsi, r8
    rsi = v7498;

    // 0x1815394e0: mov rdi, r8
    rdi = v7498;

    // 0x1815394ff: or rax, rsi
    rax = v7513;

    // 0x181539504: mov rsi, rdi
    rsi = v7522;

    // 0x181539526: or rax, rcx
    rax = v7626;

    // 0x181539529: mov rcx, r10
    rcx = v7389;

    // 0x18153952c: mov rdx, r10
    rdx = v7389;

    // 0x181539532: imul rcx, r15
    rcx = t207;

    // 0x181539544: mov r10, rdi
    r10 = v7656;

    // 0x181539547: xor r10, r8
    r10 = v7658;

    // 0x18153954e: mov rcx, r10
    rcx = v7669;

    // 0x181539555: mov rax, r10
    rax = v7669;

    // 0x181539570: mov r10, rdi
    r10 = v7656;

    // 0x181539573: xor r10, r8
    r10 = v7709;

    // 0x18153957a: mov rcx, r10
    rcx = v7720;

    // 0x181539581: mov r11, r10
    r11 = v7720;

    // 0x1815395a2: mov rsi, rcx
    rsi = v7769;

    // 0x1815395b6: mov r8, rdi
    r8 = v7656;

    // 0x1815395b9: xor r8, rax
    r8 = v7789;

    // 0x1815395c0: mov rcx, r8
    rcx = v7800;

    // 0x1815395c7: mov r10, r8
    r10 = v7800;

    // 0x1815395f6: mov rax, r8
    rax = v7867;

    // 0x1815395f9: sub rax, r9
    rax = t208;

    // 0x1815395ff: or rcx, rsi
    rcx = v7776;

    // 0x181539610: mov rsi, rdi
    rsi = v7656;

    // 0x181539613: xor rsi, r14
    rsi = v7895;

    // 0x18153961a: mov rcx, rsi
    rcx = v7906;

    // 0x181539621: mov r13, rsi
    r13 = v7906;

    // 0x181539654: imul rax, rcx
    rax = v7871;

    // 0x181539658: mov r10, rcx
    r10 = v7977;

    // 0x18153965b: mov r13, rdx
    r13 = v7642;

    // 0x18153965e: mov rcx, rdx
    rcx = v7642;

    // 0x181539668: sub rcx, r9
    rcx = t209;

    // 0x18153966b: sub rcx, rax
    rcx = t210;

    // 0x18153966e: add rax, r9
    rax = t211;

    // 0x181539675: imul rcx, r15
    rcx = t212;

    // 0x181539679: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7372;

    // 0x18153968b: mov r14, qword ptr [rbp - 0x38]
    r14 = v7313;

    // 0x18153968f: xor rax, r14
    rax = t213;

    // 0x18153969c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7431;

    // 0x1815396a7: sub rsi, rax
    rsi = t214;

    // 0x1815396aa: imul rsi, r10
    rsi = v8082;

    // 0x1815396ae: mov r9, r10
    r9 = v7988;

    // 0x1815396b4: sub rcx, rax
    rcx = t215;

    // 0x1815396b7: sub rcx, rsi
    rcx = t216;

    // 0x1815396ba: add rax, rdx
    rax = t217;

    // 0x1815396bd: add rax, rsi
    rax = t218;

    // 0x1815396c0: imul rcx, r15
    rcx = t219;

    // 0x1815396c4: add rax, rcx
    rax = t220;

    // 0x1815396d1: mov rsi, qword ptr [rcx + rax]
    rsi = v8044;

    // 0x1815396e4: setb cl
    rcx = t221;

    // 0x1815396fa: seta cl
    rcx = t222;

    // 0x1815396fd: mov r10, rcx
    r10 = v8199;

    // 0x18153970e: xor rax, r14
    rax = t223;

    // 0x181539711: mov rdx, r14
    rdx = v8059;

    // 0x181539714: mov rcx, r12
    rcx = v7470;

    // 0x181539717: sub rcx, r13
    rcx = t224;

    // 0x18153971a: add rcx, rax
    rcx = t225;

    // 0x181539727: add r13, rcx
    r13 = t226;

    // 0x18153972a: imul r13, r10
    r13 = t227;

    // 0x18153972e: mov r10d, edx
    r10 = t228;

    // 0x181539731: xor r10d, 0xa090beb7
    r10 = t229;

    // 0x181539738: add r10d, 0x25397ee4
    r10 = t230;

    // 0x18153973f: mov rax, rsi
    rax = v8150;

    // 0x181539749: mov r14, rax
    r14 = v8277;

    // 0x18153974c: mov r15, rax
    r15 = v8277;

    // 0x18153976c: or rcx, r14
    rcx = v8288;

    // 0x18153976f: mov rsi, r15
    rsi = v8297;

    // 0x181539790: or rcx, rax
    rcx = v8390;

    // 0x181539796: imul r8, r9
    r8 = v8413;

    // 0x18153979a: mov r15, r9
    r15 = v8094;

    // 0x1815397ae: xor rax, rdx
    rax = t231;

    // 0x1815397bb: add rcx, rax
    rcx = t232;

    // 0x1815397be: mov rax, qword ptr [rbp - 0x10]
    rax = v7431;

    // 0x1815397c5: add rcx, rax
    rcx = t233;

    // 0x1815397d2: xor rax, rdx
    rax = t234;

    // 0x1815397d5: sub r12, r8
    r12 = t235;

    // 0x1815397d8: add r12, rax
    r12 = t236;

    // 0x1815397db: imul rcx, qword ptr [rbp - 0x18]
    rcx = t237;

    // 0x1815397e0: add r8, rcx
    r8 = t238;

    // 0x1815397e3: sub r12, rcx
    r12 = t239;

    // 0x1815397f0: mov rsi, rdi
    rsi = v7656;

    // 0x1815397f3: xor rsi, rax
    rsi = v8528;

    // 0x1815397fa: mov rcx, rsi
    rcx = v8539;

    // 0x181539801: mov rbx, rsi
    rbx = v8539;

    // 0x181539808: shr rbx, cl
    rbx = v8554;

    // 0x181539815: add r9, r12
    r9 = t240;

    // 0x18153981f: mov rsi, rbx
    rsi = v8585;

    // 0x18153982c: mov rdx, rdi
    rdx = v7656;

    // 0x18153982f: xor rdx, rax
    rdx = v8591;

    // 0x181539836: mov rcx, rdx
    rcx = v8602;

    // 0x18153983d: mov rbx, rdx
    rbx = v8602;

    // 0x18153984a: mov r12, rsi
    r12 = v8631;

    // 0x181539865: mov rsi, rdi
    rsi = v7656;

    // 0x181539868: xor rsi, rax
    rsi = v8662;

    // 0x18153986f: mov rcx, rsi
    rcx = v8673;

    // 0x181539876: mov rdx, rsi
    rdx = v8673;

    // 0x1815398a1: mov rsi, rdi
    rsi = v7656;

    // 0x1815398a4: xor rsi, rax
    rsi = v8729;

    // 0x1815398ab: mov rcx, rsi
    rcx = v8740;

    // 0x1815398b2: mov r11, rsi
    r11 = v8740;

    // 0x1815398d3: imul r9, qword ptr [rbp - 0x20]
    r9 = t241;

    // 0x1815398e5: imul r11, r15
    r11 = v8802;

    // 0x1815398fb: mov rsi, rdi
    rsi = v7656;

    // 0x1815398fe: xor rsi, rax
    rsi = v8830;

    // 0x181539905: mov rcx, rsi
    rcx = v8841;

    // 0x18153990c: mov r14, rsi
    r14 = v8841;

    // 0x181539942: mov rsi, rcx
    rsi = v8916;

    // 0x18153994f: xor rdi, rax
    rdi = v8920;

    // 0x181539956: mov rcx, rdi
    rcx = v8929;

    // 0x18153995d: mov r8, rdi
    r8 = v8929;

    // 0x181539969: mov r10, rsi
    r10 = v8958;

    // 0x181539981: mov rax, r8
    rax = v8989;

    // 0x18153999e: mov r8, qword ptr [rbp - 0x40]
    r8 = v7372;

    // 0x1815399a2: mov rsi, r8
    rsi = v9029;

    // 0x1815399a5: xor rsi, rax
    rsi = v9027;

    // 0x1815399ac: mov rcx, rsi
    rcx = v9040;

    // 0x1815399b3: mov rdx, rsi
    rdx = v9040;

    // 0x1815399c1: add r9, r11
    r9 = v8810;

    // 0x1815399d5: mov rdi, r8
    rdi = v9029;

    // 0x1815399d8: xor rdi, rsi
    rdi = v9092;

    // 0x1815399df: mov rcx, rdi
    rcx = v9103;

    // 0x1815399e6: mov rax, rdi
    rax = v9103;

    // 0x181539a04: mov rdi, r8
    rdi = v9029;

    // 0x181539a07: mov r10, r8
    r10 = v9029;

    // 0x181539a0a: xor rdi, rsi
    rdi = v9150;

    // 0x181539a11: mov rcx, rdi
    rcx = v9163;

    // 0x181539a18: mov r8, rdi
    r8 = v9163;

    // 0x181539a2f: mov r11, rcx
    r11 = v9194;

    // 0x181539a57: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7313;

    // 0x181539a5b: mov edx, ecx
    rdx = t242;

    // 0x181539a5d: xor dl, 1
    rdx = t243;

    // 0x181539a63: mov edx, ecx
    rdx = t244;

    // 0x181539a65: mov rbx, rcx
    rbx = v9252;

    // 0x181539a68: mov r14, qword ptr [rbp - 0x18]
    r14 = v7403;

    // 0x181539a6c: and edx, r14d
    rdx = t245;

    // 0x181539a80: imul r15, rdx
    r15 = t246;

    // 0x181539a84: mov rcx, r11
    rcx = v9201;

    // 0x181539a8a: sete dl
    rdx = t247;

    // 0x181539a97: mov rdi, r10
    rdi = v9154;

    // 0x181539a9a: xor rdi, rsi
    rdi = v9319;

    // 0x181539aa1: mov rcx, rdi
    rcx = v9330;

    // 0x181539aa8: mov r8, rdi
    r8 = v9330;

    // 0x181539ad1: mov r11, rcx
    r11 = v9400;

    // 0x181539ade: mov rsi, r10
    rsi = v9154;

    // 0x181539ae1: xor rsi, rdx
    rsi = v9404;

    // 0x181539ae8: mov rcx, rsi
    rcx = v9415;

    // 0x181539aef: mov rdi, rsi
    rdi = v9415;

    // 0x181539b18: mov rax, rdi
    rax = v9475;

    // 0x181539b1e: sub rax, r15
    rax = t248;

    // 0x181539b2b: add r8, rax
    r8 = t249;

    // 0x181539b32: lea rax, [r15 + r8]
    rax = v9304;

    // 0x181539b3d: add rax, r9
    rax = t250;

    // 0x181539b4a: sub r14, rax
    r14 = t251;

    // 0x181539b57: mov rsi, r12
    rsi = v8914;

    // 0x181539b5a: mov rax, r12
    rax = v8914;

    // 0x181539b5d: xor rax, rdx
    rax = v9556;

    // 0x181539b64: mov rcx, rax
    rcx = v9569;

    // 0x181539b6b: mov rdi, rax
    rdi = v9569;

    // 0x181539b82: mov r11, r12
    r11 = v8914;

    // 0x181539b85: xor r11, r10
    r11 = v9605;

    // 0x181539b8c: mov rcx, r11
    rcx = v9616;

    // 0x181539b93: mov rax, r11
    rax = v9616;

    // 0x181539ba8: mov r12, qword ptr [rbp - 0x20]
    r12 = v8199;

    // 0x181539bac: mov ecx, r12d
    rcx = t252;

    // 0x181539baf: and cl, bl
    rcx = t253;

    // 0x181539bb1: movzx ecx, cl
    rcx = t254;

    // 0x181539bb8: imul r14, rcx
    r14 = t255;

    // 0x181539be2: mov r10, rsi
    r10 = v9558;

    // 0x181539be5: mov rbx, rsi
    rbx = v9558;

    // 0x181539be8: xor r10, rdi
    r10 = v9727;

    // 0x181539bef: mov rcx, r10
    rcx = v9740;

    // 0x181539bf6: mov r11, r10
    r11 = v9740;

    // 0x181539c24: or rcx, rdx
    rcx = v9707;

    // 0x181539c34: mov r10, rbx
    r10 = v9731;

    // 0x181539c3b: xor r10, rdi
    r10 = v9825;

    // 0x181539c42: mov rcx, r10
    rcx = v9847;

    // 0x181539c49: mov r11, r10
    r11 = v9847;

    // 0x181539c5a: and dl, r12b
    rdx = t256;

    // 0x181539c83: movzx ecx, dl
    rcx = t257;

    // 0x181539c86: and esi, ecx
    rsi = t258;

    // 0x181539c96: mov rdi, rbx
    rdi = v9731;

    // 0x181539c99: xor rdi, rdx
    rdi = v9958;

    // 0x181539ca0: mov rcx, rdi
    rcx = v9969;

    // 0x181539ca7: mov rsi, rdi
    rsi = v9969;

    // 0x181539cc2: mov rax, rsi
    rax = v10009;

    // 0x181539cc8: sub rax, r15
    rax = t259;

    // 0x181539ccb: sub rax, r8
    rax = v10037;

    // 0x181539cce: sub rax, r14
    rax = t260;

    // 0x181539cdb: mov r11, qword ptr [rbp - 0x28]
    r11 = v7259;

    // 0x181539cdf: mov rbx, r11
    rbx = v10063;

    // 0x181539ce2: xor rbx, r10
    rbx = t261;

    // 0x181539ce5: imul rbx, r10
    rbx = t262;

    // 0x181539ce9: mov rcx, rbx
    rcx = v10074;

    // 0x181539cec: shr rcx, 0x3c
    rcx = t263;

    // 0x181539cf0: mov rsi, rbx
    rsi = v10074;

    // 0x181539cf3: shr rsi, 0x20
    rsi = t264;

    // 0x181539cf7: shr rsi, cl
    rsi = t265;

    // 0x181539d04: add rdi, rax
    rdi = t266;

    // 0x181539d07: xor rsi, rbx
    rsi = t267;

    // 0x181539d0a: imul rsi, r10
    rsi = t268;

    // 0x181539d18: mov r10, r11
    r10 = v10063;

    // 0x181539d1b: xor r10, rax
    r10 = t269;

    // 0x181539d1e: imul r10, rax
    r10 = t270;

    // 0x181539d22: mov rcx, r10
    rcx = v10135;

    // 0x181539d25: shr rcx, 0x3c
    rcx = t271;

    // 0x181539d29: mov r12, r10
    r12 = v10135;

    // 0x181539d2c: shr r12, 0x20
    r12 = t272;

    // 0x181539d30: shr r12, cl
    r12 = t273;

    // 0x181539d33: xor r12, r10
    r12 = t274;

    // 0x181539d36: imul r12, rax
    r12 = t275;

    // 0x181539d3a: xor r12, rsi
    r12 = t276;

    // 0x181539d47: xor rbx, r12
    rbx = t277;

    // 0x181539d54: mov r12, r11
    r12 = v10063;

    // 0x181539d57: xor r12, r10
    r12 = t278;

    // 0x181539d5a: imul r12, r10
    r12 = t279;

    // 0x181539d5e: mov rcx, r12
    rcx = v10202;

    // 0x181539d61: shr rcx, 0x3c
    rcx = t280;

    // 0x181539d65: mov rax, r12
    rax = v10202;

    // 0x181539d68: shr rax, 0x20
    rax = t281;

    // 0x181539d6c: shr rax, cl
    rax = t282;

    // 0x181539d6f: xor rax, r12
    rax = t283;

    // 0x181539d72: imul rax, r10
    rax = t284;

    // 0x181539d76: xor rax, rsi
    rax = t285;

    // 0x181539d83: mov rdx, r11
    rdx = v10063;

    // 0x181539d86: xor rdx, r10
    rdx = t286;

    // 0x181539d89: imul rdx, r10
    rdx = t287;

    // 0x181539d8d: mov rcx, rdx
    rcx = v10260;

    // 0x181539d90: shr rcx, 0x3c
    rcx = t288;

    // 0x181539d94: mov r12, rdx
    r12 = v10260;

    // 0x181539d97: shr r12, 0x20
    r12 = t289;

    // 0x181539d9b: shr r12, cl
    r12 = t290;

    // 0x181539da8: xor rcx, rax
    rcx = t291;

    // 0x181539dab: or rcx, rbx
    rcx = t292;

    // 0x181539dae: xor r12, rdx
    r12 = t293;

    // 0x181539db1: imul r12, r10
    r12 = t294;

    // 0x181539db5: xor r12, rsi
    r12 = t295;

    // 0x181539dc2: xor rax, r12
    rax = t296;

    // 0x181539dc5: mov rbx, qword ptr [rbp - 0x10]
    rbx = v9940;

    // 0x181539dc9: imul rdi, rbx
    rdi = t297;

    // 0x181539dcd: or rax, rcx
    rax = t298;

    // 0x181539dd5: sete al
    rax = t299;

    // 0x181539dd8: and eax, dword ptr [rbp - 0x20]
    rax = t300;

    // 0x181539ddb: mov r10, rax
    r10 = v10350;

    // 0x181539de8: mov rdx, r11
    rdx = v10063;

    // 0x181539deb: xor rdx, rax
    rdx = t301;

    // 0x181539dee: imul rdx, rax
    rdx = t302;

    // 0x181539df2: mov rcx, rdx
    rcx = v10370;

    // 0x181539df5: shr rcx, 0x3c
    rcx = t303;

    // 0x181539df9: mov r11, rdx
    r11 = v10370;

    // 0x181539dfc: shr r11, 0x20
    r11 = t304;

    // 0x181539e00: shr r11, cl
    r11 = t305;

    // 0x181539e03: xor r11, rdx
    r11 = t306;

    // 0x181539e06: imul r11, rax
    r11 = t307;

    // 0x181539e0a: xor r11, rsi
    r11 = t308;

    // 0x181539e14: mov rax, r11
    rax = v10410;

    // 0x181539e17: sub rax, r9
    rax = t309;

    // 0x181539e1a: sub rax, r15
    rax = t310;

    // 0x181539e1d: sub rax, r8
    rax = v10438;

    // 0x181539e20: sub rax, r14
    rax = t311;

    // 0x181539e23: sub rax, rdi
    rax = t312;

    // 0x181539e30: add rcx, rax
    rcx = t313;

    // 0x181539e33: add r9, qword ptr [rbp - 0x78]
    r9 = t314;

    // 0x181539e37: add r9, qword ptr [rbp - 0x88]
    r9 = t315;

    // 0x181539e3e: add r9, r14
    r9 = t316;

    // 0x181539e41: add r9, rdi
    r9 = t317;

    // 0x181539e44: mov rsi, r10
    rsi = v10357;

    // 0x181539e47: imul rcx, r10
    rcx = t318;

    // 0x181539e55: add r9, rax
    r9 = t319;

    // 0x181539e58: add r9, rcx
    r9 = t320;

    // 0x181539e69: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v7272;

    // 0x181539e70: sub rcx, rdx
    rcx = t321;

    // 0x181539e73: mov r10, qword ptr [rbp - 0x18]
    r10 = v9674;

    // 0x181539e77: imul rcx, r10
    rcx = t322;

    // 0x181539e85: imul rax, rdx
    rax = t323;

    // 0x181539e89: sub rax, rcx
    rax = t324;

    // 0x181539e8c: mov r11, rbx
    r11 = v10332;

    // 0x181539e8f: imul rax, rbx
    rax = t325;

    // 0x181539e93: add rax, rcx
    rax = t326;

    // 0x181539e96: add rdx, rax
    rdx = t327;

    // 0x181539e99: neg rax
    rax = t328;

    // 0x181539e9c: imul rax, rsi
    rax = t329;

    // 0x181539ea0: mov r14, rsi
    r14 = v10512;

    // 0x181539ea3: add rax, rdx
    rax = t330;

    // 0x181539ead: mov r8, qword ptr [rbp - 0xc8]
    r8 = v7298;

    // 0x181539eb4: mov rbx, qword ptr [rbp - 0x80]
    rbx = v9731;

    // 0x181539eb8: sub r8, rbx
    r8 = v10630;

    // 0x181539ebb: movzx edx, byte ptr [rbp - 1]
    rdx = t331;

    // 0x181539ebf: mov ecx, edx
    rcx = t331;

    // 0x181539ec1: and ecx, 1
    rcx = t332;

    // 0x181539ec4: mov dil, byte ptr [rbp - 0x30]
    rdi = t333;

    // 0x181539ec8: or dl, dil
    rdx = t334;

    // 0x181539ed2: setne sil
    rsi = t335;

    // 0x181539ed6: or sil, dil
    rsi = t336;

    // 0x181539ed9: and sil, dl
    rsi = t337;

    // 0x181539edc: mov rdi, r14
    rdi = v10613;

    // 0x181539edf: mov r12, r14
    r12 = v10613;

    // 0x181539ee2: or rdi, r10
    rdi = t338;

    // 0x181539ee5: movzx edx, sil
    rdx = t339;

    // 0x181539ee9: or rdi, rdx
    rdi = t340;

    // 0x181539eec: or rdi, r11
    rdi = t341;

    // 0x181539eef: imul rdi, r8
    rdi = t342;

    // 0x181539ef3: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v7955;

    // 0x181539efa: or rsi, qword ptr [rbp - 0xd8]
    rsi = v7769;

    // 0x181539f01: mov r10, rbx
    r10 = v10632;

    // 0x181539f04: add rdi, rbx
    rdi = v10717;

    // 0x181539f07: mov rdx, rbx
    rdx = v10632;

    // 0x181539f0a: mov r8, qword ptr [rbp - 0x100]
    r8 = v7300;

    // 0x181539f11: sub rdx, r8
    rdx = t343;

    // 0x181539f17: or rsi, qword ptr [rbp - 0xe0]
    rsi = v7849;

    // 0x181539f1e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7209;

    // 0x181539f31: mov rax, qword ptr [rbp - 0x48]
    rax = v8169;

    // 0x181539f35: mov r13, r12
    r13 = v10690;

    // 0x181539f3c: or rax, r12
    rax = t344;

    // 0x181539f43: or rcx, rax
    rcx = t345;

    // 0x181539f46: or rcx, r11
    rcx = t346;

    // 0x181539f53: imul rax, rcx
    rax = t347;

    // 0x181539f61: add rbx, rax
    rbx = t348;

    // 0x181539f64: or r14, qword ptr [rbp - 0x60]
    r14 = v8958;

    // 0x181539f7a: mov rax, qword ptr [rbp - 0x120]
    rax = v7418;

    // 0x181539f81: imul rcx, rax
    rcx = t349;

    // 0x181539f85: imul rbx, rax
    rbx = t350;

    // 0x181539f89: lea rsi, [r8 + rdx]
    rsi = v10742;

    // 0x181539f8d: sub rax, rsi
    rax = t351;

    // 0x181539f90: imul rax, qword ptr [rbp - 0x58]
    rax = t352;

    // 0x181539f95: add rdx, rax
    rdx = v10910;

    // 0x181539f98: sub rcx, rdx
    rcx = t353;

    // 0x181539f9b: sub rcx, r8
    rcx = t354;

    // 0x181539fa8: imul r9, r8
    r9 = t355;

    // 0x181539fb6: imul r14, r8
    r14 = t356;

    // 0x181539fc4: imul r12, r8
    r12 = t357;

    // 0x181539fc8: sub r9, rdx
    r9 = t358;

    // 0x181539fcb: sub r14, rdx
    r14 = t359;

    // 0x181539fce: sub r12, rdx
    r12 = t360;

    // 0x181539fd1: add rax, rsi
    rax = t361;

    // 0x181539fd4: mov r15, qword ptr [rbp - 0xa8]
    r15 = v9446;

    // 0x181539fdf: sub r9, rcx
    r9 = v10956;

    // 0x181539fe2: sub r14, rcx
    r14 = v10964;

    // 0x181539fe5: sub r12, rcx
    r12 = v10972;

    // 0x181539fe8: add rax, rcx
    rax = v10980;

    // 0x181539feb: imul r9, qword ptr [rbp - 0x18]
    r9 = t362;

    // 0x181539ff0: sub r14, r9
    r14 = t363;

    // 0x181539ff3: sub r12, r9
    r12 = t364;

    // 0x181539ff6: add rax, r9
    rax = t365;

    // 0x181539ff9: imul r14, r11
    r14 = t366;

    // 0x181539ffd: sub r12, r14
    r12 = t367;

    // 0x18153a000: add rax, r14
    rax = t368;

    // 0x18153a003: imul r12, r13
    r12 = t369;

    // 0x18153a007: add rax, r12
    rax = t370;

    // 0x18153a00a: mov r11, qword ptr [rbp - 0x50]
    r11 = v7209;

    // 0x18153a01f: xor rcx, qword ptr [rbp - 0x38]
    rcx = t371;

    // 0x18153a023: mov rsi, r15
    rsi = v10988;

    // 0x18153a051: add rsi, rcx
    rsi = t372;

    // 0x18153a06c: mov r12, r10
    r12 = v10730;

    // 0x18153a06f: xor r12, r14
    r12 = v11142;

    // 0x18153a076: mov rcx, r12
    rcx = v11153;

    // 0x18153a07d: mov r13, r12
    r13 = v11153;

    // 0x18153a087: mov rdx, r10
    rdx = v10730;

    // 0x18153a094: xor rdx, r10
    rdx = v11184;

    // 0x18153a09b: mov rcx, rdx
    rcx = v11193;

    // 0x18153a0a2: mov rax, rdx
    rax = v11193;

    // 0x18153a0ca: mov r10, qword ptr [rbp - 0x70]
    r10 = v7405;

    // 0x18153a0ce: sub r8, r10
    r8 = v11122;

    // 0x18153a0d1: add rsi, r8
    rsi = v11128;

    // 0x18153a0d4: mov r12, qword ptr [rbp - 0x18]
    r12 = v9674;

    // 0x18153a0d8: imul rsi, r12
    rsi = t373;

    // 0x18153a0ea: sub r8, rsi
    r8 = t374;

    // 0x18153a0f7: add rdx, r8
    rdx = t375;

    // 0x18153a0fa: add rdx, rax
    rdx = t376;

    // 0x18153a10b: add rax, r8
    rax = t377;

    // 0x18153a10e: mov r8, qword ptr [rbp - 0x10]
    r8 = v9940;

    // 0x18153a112: imul rdx, r8
    rdx = t378;

    // 0x18153a116: sub rax, rdx
    rax = t379;

    // 0x18153a123: add rcx, rax
    rcx = t380;

    // 0x18153a126: add rdi, r10
    rdi = v11260;

    // 0x18153a129: add rdi, rsi
    rdi = v11280;

    // 0x18153a12c: add rdi, rdx
    rdi = t381;

    // 0x18153a12f: mov r10, qword ptr [rbp - 0x20]
    r10 = v10690;

    // 0x18153a133: imul rcx, r10
    rcx = t382;

    // 0x18153a137: add rdi, rcx
    rdi = t383;

    // 0x18153a148: mov rax, r15
    rax = v10988;

    // 0x18153a14b: mov rdi, qword ptr [rbp - 0x128]
    rdi = v7444;

    // 0x18153a172: add rcx, rdi
    rcx = v11416;

    // 0x18153a17f: imul rax, rdi
    rax = t384;

    // 0x18153a183: add rax, rdx
    rax = v11444;

    // 0x18153a186: imul rax, r12
    rax = t385;

    // 0x18153a18a: add rcx, rax
    rcx = t386;

    // 0x18153a18d: sub rdx, rax
    rdx = t387;

    // 0x18153a19a: imul rax, rdi
    rax = t388;

    // 0x18153a1a8: imul rsi, rdi
    rsi = t389;

    // 0x18153a1ac: add rax, rdx
    rax = t390;

    // 0x18153a1af: add rsi, rdx
    rsi = t391;

    // 0x18153a1b2: imul rax, r8
    rax = t392;

    // 0x18153a1b6: mov rbx, r8
    rbx = v11330;

    // 0x18153a1b9: add rcx, rax
    rcx = t393;

    // 0x18153a1bc: sub rsi, rax
    rsi = t394;

    // 0x18153a1bf: imul rsi, r10
    rsi = t395;

    // 0x18153a1c3: add rsi, rcx
    rsi = t396;

    // 0x18153a1cd: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v9918;

    // 0x18153a1d4: or rcx, qword ptr [rbp - 0xb8]
    rcx = v9803;

    // 0x18153a1db: mov rax, qword ptr [rbp - 0xc0]
    rax = v9714;

    // 0x18153a1e2: or rax, qword ptr [rbp - 0x48]
    rax = v10818;

    // 0x18153a1e6: or rax, rcx
    rax = v11560;

    // 0x18153a1e9: mov rcx, rax
    rcx = v11567;

    // 0x18153a1f6: imul rax, rcx
    rax = t397;

    // 0x18153a204: add rcx, rax
    rcx = t398;

    // 0x18153a207: imul rcx, qword ptr [rbp - 0x138]
    rcx = t399;

    // 0x18153a216: mov rax, qword ptr [rbp - 0x130]
    rax = v7498;

    // 0x18153a21d: mov rcx, qword ptr [rbp - 0x118]
    rcx = v8277;

    // 0x18153a224: sub rcx, rax
    rcx = v11609;

    // 0x18153a22c: add rcx, rax
    rcx = v11607;

    // 0x18153a22f: mov rdi, rcx
    rdi = v11623;

    // 0x18153a23c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7372;

    // 0x18153a260: sub rsi, rdi
    rsi = v11635;

    // 0x18153a263: mov r8, qword ptr [rbp - 0x58]
    r8 = v9276;

    // 0x18153a26b: add rsi, rdi
    rsi = v11631;

    // 0x18153a26e: sub rax, rsi
    rax = v11637;

    // 0x18153a275: sub r9, rsi
    r9 = v11138;

    // 0x18153a278: sub r9, rax
    r9 = v11687;

    // 0x18153a27b: sub rcx, rsi
    rcx = v11643;

    // 0x18153a27e: sub rcx, rax
    rcx = v11703;

    // 0x18153a281: sub rdx, rsi
    rdx = v11649;

    // 0x18153a284: sub rdx, rax
    rdx = v11719;

    // 0x18153a287: add rax, rsi
    rax = v11667;

    // 0x18153a28e: sub rcx, r9
    rcx = v11711;

    // 0x18153a291: sub rdx, r9
    rdx = v11727;

    // 0x18153a294: add rax, r9
    rax = v11743;

    // 0x18153a29b: sub rdx, rcx
    rdx = v11755;

    // 0x18153a29e: add rax, rcx
    rax = v11771;

    // 0x18153a2a1: mov rbx, r10
    rbx = v11378;

    // 0x18153a2a8: add rax, rdx
    rax = v11793;

    // 0x18153a2bc: mov rcx, qword ptr [rbp - 0x140]
    rcx = v7472;

    // 0x18153a2c3: imul rax, rcx
    rax = t400;

    // 0x18153a2c7: imul rax, r10
    rax = t401;

    // 0x18153a2cb: add rax, rcx
    rax = t402;

    // 0x18153a2e6: mov r9, qword ptr [rbp - 0x68]
    r9 = v8094;

    // 0x18153a2ea: imul rcx, r9
    rcx = v11849;

    // 0x18153a2ee: mov rdx, qword ptr [rbp - 0x108]
    rdx = v8989;

    // 0x18153a305: mov rdi, qword ptr [rbp - 0x60]
    rdi = v8958;

    // 0x18153a30d: add rax, rcx
    rax = v11859;

    // 0x18153a310: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v9475;

    // 0x18153a331: imul rsi, r9
    rsi = v11917;

    // 0x18153a346: sub rsi, rdx
    rsi = v11919;

    // 0x18153a356: imul r13, r8
    r13 = t403;

    // 0x18153a35e: sub rsi, r13
    rsi = t404;

    // 0x18153a36b: add r8, rsi
    r8 = t405;

    // 0x18153a372: mov r14, qword ptr [rbp - 0x148]
    r14 = v7485;

    // 0x18153a399: add r10, r14
    r10 = v11985;

    // 0x18153a3aa: add r9, r11
    r9 = v11999;

    // 0x18153a3ad: mov r15, r12
    r15 = v11278;

    // 0x18153a3b4: add r10, r9
    r10 = v12027;

    // 0x18153a3b7: sub r11, r9
    r11 = v11999;

    // 0x18153a3c8: mov r12, r14
    r12 = v11985;

    // 0x18153a3d9: add r9, r11
    r9 = v12039;

    // 0x18153a3dc: add r14, r11
    r14 = v12039;

    // 0x18153a3df: mov r12, qword ptr [rbp - 0x10]
    r12 = v9940;

    // 0x18153a3e7: add r10, r9
    r10 = v12079;

    // 0x18153a3ea: sub r14, r9
    r14 = v12069;

    // 0x18153a3f1: add r14, r10
    r14 = v12083;

    // 0x18153a3f4: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7209;

    // 0x18153a3ff: lea r9, [rax + rcx]
    r9 = v11889;

    // 0x18153a410: imul r10, r15
    r10 = t406;

    // 0x18153a414: mov r14, r15
    r14 = v12025;

    // 0x18153a417: mov r11, qword ptr [rbp - 0xe8]
    r11 = v10009;

    // 0x18153a421: sub r11, rcx
    r11 = v12144;

    // 0x18153a424: sub r11, r10
    r11 = t407;

    // 0x18153a427: mov r15, r11
    r15 = v12160;

    // 0x18153a434: add r11, r15
    r11 = t408;

    // 0x18153a437: mov rbx, qword ptr [rbp - 0x90]
    rbx = v10410;

    // 0x18153a43e: sub rbx, rax
    rbx = t409;

    // 0x18153a441: sub rbx, rcx
    rbx = v12182;

    // 0x18153a444: imul r11, r12
    r11 = t410;

    // 0x18153a448: sub rbx, r10
    rbx = t411;

    // 0x18153a44b: sub rbx, r11
    rbx = t412;

    // 0x18153a458: add rax, rbx
    rax = t413;

    // 0x18153a45b: add r9, qword ptr [rbp - 0x78]
    r9 = t414;

    // 0x18153a45f: add r9, r10
    r9 = t415;

    // 0x18153a462: add r9, r11
    r9 = t416;

    // 0x18153a46f: add rcx, r9
    rcx = t417;

    // 0x18153a472: mov rbx, qword ptr [rbp - 0x20]
    rbx = v10690;

    // 0x18153a476: imul rax, rbx
    rax = t418;

    // 0x18153a47a: add rcx, rax
    rcx = t419;

    // 0x18153a494: imul rax, qword ptr [rbp - 0x68]
    rax = v12289;

    // 0x18153a4a0: mov r10, rax
    r10 = v12301;

    // 0x18153a4a3: sub rsi, r8
    rsi = v11963;

    // 0x18153a4b0: add rax, rsi
    rax = t420;

    // 0x18153a4b3: imul rax, r14
    rax = t421;

    // 0x18153a4b7: sub rsi, rax
    rsi = t422;

    // 0x18153a4c4: add rcx, rsi
    rcx = t423;

    // 0x18153a4c7: imul rcx, r12
    rcx = t424;

    // 0x18153a4cb: sub rsi, rcx
    rsi = t425;

    // 0x18153a4d8: add r9, rsi
    r9 = t426;

    // 0x18153a4db: imul r9, rbx
    r9 = t427;

    // 0x18153a4df: add rdx, r10
    rdx = v12309;

    // 0x18153a4e2: add rdx, r13
    rdx = t428;

    // 0x18153a4e5: add rdx, r8
    rdx = v12385;

    // 0x18153a4e8: add rdx, rax
    rdx = t429;

    // 0x18153a4eb: add rdx, rcx
    rdx = t430;

    // 0x18153a4ee: add rdx, r9
    rdx = t431;

    // 0x18153a4f1: add rdx, qword ptr [rbp - 0x28]
    rdx = t432;

    // 0x18153a4ff: add rax, rdx
    rax = t433;

    // 0x18153a502: mov r12, rdi
    r12 = v12111;

    // 0x18153a50c: pop rbp
    rbp = v7219;

    // 0x1803c36dd: mov rsp, r12
    rsp = v12443;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10615;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10732;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11078;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v11384;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10896;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6556;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11530;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v11592;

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
    r13 = v6759;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11797;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v11828;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v12103;

    // 0x180198963: mov rdi, rcx
    rdi = v12485;

    // 0x180198970: mov r8, rcx
    r8 = v12485;

    // 0x180198973: imul r8, rax
    r8 = t434;

    // 0x180198977: mov r14, r8
    r14 = v12623;

    // 0x18019897a: shr r14, 0x20
    r14 = t435;

    // 0x18019897e: mov rcx, r8
    rcx = v12623;

    // 0x180198981: shr rcx, 0x3c
    rcx = t436;

    // 0x180198985: shr r14, cl
    r14 = t437;

    // 0x180198988: mov rsi, rdx
    rsi = v12487;

    // 0x18019898b: xor r14, r8
    r14 = t438;

    // 0x18019898e: imul r14, rax
    r14 = t439;

    // 0x180198992: xor r14, rdi
    r14 = t440;

    // 0x18019899f: imul rax, r14
    rax = t441;

    // 0x1801989aa: neg rax
    rax = t442;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t443;

    // 0x1801989c6: neg rax
    rax = t444;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t445;

    // 0x1801989e2: neg rax
    rax = t446;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t447;

    // 0x180198a01: xor r8, rdi
    r8 = t448;

    // 0x180198a04: xor r8, rax
    r8 = t449;

    // 0x180198a11: imul rax, r14
    rax = t450;

    // 0x180198a1c: sub r9, rax
    r9 = t451;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t452;
    *(uint8_t*)0x7fff001fee4e = t453;
    *(uint8_t*)0x7fff001fee4d = t454;
    *(uint8_t*)0x7fff001fee4c = t455;
    *(uint8_t*)0x7fff001fee4b = t456;
    *(uint8_t*)0x7fff001fee4a = t457;
    *(uint8_t*)0x7fff001fee49 = t458;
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
    *(uint8_t*)0x7fff001fee7f = t459;
    *(uint8_t*)0x7fff001fee7e = t460;
    *(uint8_t*)0x7fff001fee7d = t461;
    *(uint8_t*)0x7fff001fee7c = t462;
    *(uint8_t*)0x7fff001fee7b = t463;
    *(uint8_t*)0x7fff001fee7a = t464;
    *(uint8_t*)0x7fff001fee79 = t465;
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
    *(uint8_t*)0x7fff001fee27 = t466;
    *(uint8_t*)0x7fff001fee26 = t467;
    *(uint8_t*)0x7fff001fee25 = t468;
    *(uint8_t*)0x7fff001fee24 = t469;
    *(uint8_t*)0x7fff001fee23 = t470;
    *(uint8_t*)0x7fff001fee22 = t471;
    *(uint8_t*)0x7fff001fee21 = t472;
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
    *(uint8_t*)0x7fff001feebf = t473;
    *(uint8_t*)0x7fff001feebe = t474;
    *(uint8_t*)0x7fff001feebd = t475;
    *(uint8_t*)0x7fff001feebc = t476;
    *(uint8_t*)0x7fff001feebb = t477;
    *(uint8_t*)0x7fff001feeba = t478;
    *(uint8_t*)0x7fff001feeb9 = t479;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t480;
    *(uint8_t*)0x7fff001feec6 = t481;
    *(uint8_t*)0x7fff001feec5 = t482;
    *(uint8_t*)0x7fff001feec4 = t483;
    *(uint8_t*)0x7fff001feec3 = t484;
    *(uint8_t*)0x7fff001feec2 = t485;
    *(uint8_t*)0x7fff001feec1 = t486;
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
    *(uint8_t*)0x7fff001feee7 = t487;
    *(uint8_t*)0x7fff001feee6 = t488;
    *(uint8_t*)0x7fff001feee5 = t489;
    *(uint8_t*)0x7fff001feee4 = t490;
    *(uint8_t*)0x7fff001feee3 = t491;
    *(uint8_t*)0x7fff001feee2 = t492;
    *(uint8_t*)0x7fff001feee1 = t493;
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
    *(uint8_t*)0x7fff001feeff = t494;
    *(uint8_t*)0x7fff001feefe = t495;
    *(uint8_t*)0x7fff001feefd = t496;
    *(uint8_t*)0x7fff001feefc = t497;
    *(uint8_t*)0x7fff001feefb = t498;
    *(uint8_t*)0x7fff001feefa = t499;
    *(uint8_t*)0x7fff001feef9 = t500;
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
    *(uint8_t*)0x7fff001fef0f = t501;
    *(uint8_t*)0x7fff001fef0e = t502;
    *(uint8_t*)0x7fff001fef0d = t503;
    *(uint8_t*)0x7fff001fef0c = t504;
    *(uint8_t*)0x7fff001fef0b = t505;
    *(uint8_t*)0x7fff001fef0a = t506;
    *(uint8_t*)0x7fff001fef09 = t507;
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
    *(uint8_t*)0x7fff001fef37 = t508;
    *(uint8_t*)0x7fff001fef36 = t509;
    *(uint8_t*)0x7fff001fef35 = t510;
    *(uint8_t*)0x7fff001fef34 = t511;
    *(uint8_t*)0x7fff001fef33 = t512;
    *(uint8_t*)0x7fff001fef32 = t513;
    *(uint8_t*)0x7fff001fef31 = t514;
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
    *(uint8_t*)0x7fff001fef67 = t515;
    *(uint8_t*)0x7fff001fef66 = t516;
    *(uint8_t*)0x7fff001fef65 = t517;
    *(uint8_t*)0x7fff001fef64 = t518;
    *(uint8_t*)0x7fff001fef63 = t519;
    *(uint8_t*)0x7fff001fef62 = t520;
    *(uint8_t*)0x7fff001fef61 = t521;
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
    *(uint8_t*)0x7fff001fef7f = t522;
    *(uint8_t*)0x7fff001fef7e = t523;
    *(uint8_t*)0x7fff001fef7d = t524;
    *(uint8_t*)0x7fff001fef7c = t525;
    *(uint8_t*)0x7fff001fef7b = t526;
    *(uint8_t*)0x7fff001fef7a = t527;
    *(uint8_t*)0x7fff001fef79 = t528;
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
    *(uint8_t*)0x7fff001fefbf = t529;
    *(uint8_t*)0x7fff001fefbe = t530;
    *(uint8_t*)0x7fff001fefbd = t531;
    *(uint8_t*)0x7fff001fefbc = t532;
    *(uint8_t*)0x7fff001fefbb = t533;
    *(uint8_t*)0x7fff001fefba = t534;
    *(uint8_t*)0x7fff001fefb9 = t535;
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

    // 0x180409a19: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1816a6d86: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816a6d97: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18116fb14: push rbp
    *(uint8_t*)0x7fff001fee37 = t529;
    *(uint8_t*)0x7fff001fee36 = t530;
    *(uint8_t*)0x7fff001fee35 = t531;
    *(uint8_t*)0x7fff001fee34 = t532;
    *(uint8_t*)0x7fff001fee33 = t533;
    *(uint8_t*)0x7fff001fee32 = t534;
    *(uint8_t*)0x7fff001fee31 = t535;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18116fb23: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x18116fb2c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t536;
    *(uint8_t*)0x7fff001fed8e = t537;
    *(uint8_t*)0x7fff001fed8d = t538;
    *(uint8_t*)0x7fff001fed8c = t539;
    *(uint8_t*)0x7fff001fed8b = t540;
    *(uint8_t*)0x7fff001fed8a = t541;
    *(uint8_t*)0x7fff001fed89 = t542;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x18116fb38: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v2818;

    // 0x18116fb44: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t543;
    *(uint8_t*)0x7fff001fed6e = t544;
    *(uint8_t*)0x7fff001fed6d = t545;
    *(uint8_t*)0x7fff001fed6c = t546;
    *(uint8_t*)0x7fff001fed6b = t547;
    *(uint8_t*)0x7fff001fed6a = t548;
    *(uint8_t*)0x7fff001fed69 = t549;
    *(uint64_t*)0x7fff001fed68 = v2831;

    // 0x18116fb7c: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x221727d6bf6dd838;

    // 0x18116fb86: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2876;

    // 0x18116fbc7: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t550;
    *(uint8_t*)0x7fff001fed4e = t551;
    *(uint8_t*)0x7fff001fed4d = t552;
    *(uint8_t*)0x7fff001fed4c = t553;
    *(uint8_t*)0x7fff001fed4b = t554;
    *(uint8_t*)0x7fff001fed4a = t555;
    *(uint8_t*)0x7fff001fed49 = t556;
    *(uint64_t*)0x7fff001fed48 = v2941;

    // 0x18116fbd6: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t557;
    *(uint8_t*)0x7fff001fed76 = t558;
    *(uint8_t*)0x7fff001fed75 = t559;
    *(uint8_t*)0x7fff001fed74 = t560;
    *(uint8_t*)0x7fff001fed73 = t561;
    *(uint8_t*)0x7fff001fed72 = t562;
    *(uint8_t*)0x7fff001fed71 = t563;
    *(uint64_t*)0x7fff001fed70 = v2960;

    // 0x18116fbed: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t564;
    *(uint8_t*)0x7fff001fee06 = t565;
    *(uint8_t*)0x7fff001fee05 = t566;
    *(uint8_t*)0x7fff001fee04 = t567;
    *(uint8_t*)0x7fff001fee03 = t568;
    *(uint8_t*)0x7fff001fee02 = t569;
    *(uint8_t*)0x7fff001fee01 = t570;
    *(uint64_t*)0x7fff001fee00 = v2975;

    // 0x18116fbf9: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t571;
    *(uint8_t*)0x7fff001fed66 = t572;
    *(uint8_t*)0x7fff001fed65 = t573;
    *(uint8_t*)0x7fff001fed64 = t574;
    *(uint8_t*)0x7fff001fed63 = t575;
    *(uint8_t*)0x7fff001fed62 = t576;
    *(uint8_t*)0x7fff001fed61 = t577;
    *(uint64_t*)0x7fff001fed60 = v2988;

    // 0x18116fc08: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t578;
    *(uint8_t*)0x7fff001fed5e = t579;
    *(uint8_t*)0x7fff001fed5d = t580;
    *(uint8_t*)0x7fff001fed5c = t581;
    *(uint8_t*)0x7fff001fed5b = t582;
    *(uint8_t*)0x7fff001fed5a = t583;
    *(uint8_t*)0x7fff001fed59 = t584;
    *(uint64_t*)0x7fff001fed58 = v3001;

    // 0x18116fc17: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v3014;

    // 0x18116fc26: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3027;

    // 0x18116fc32: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t585;
    *(uint8_t*)0x7fff001fed56 = t586;
    *(uint8_t*)0x7fff001fed55 = t587;
    *(uint8_t*)0x7fff001fed54 = t588;
    *(uint8_t*)0x7fff001fed53 = t589;
    *(uint8_t*)0x7fff001fed52 = t590;
    *(uint8_t*)0x7fff001fed51 = t591;
    *(uint64_t*)0x7fff001fed50 = v3040;

    // 0x18116fc41: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v3053;

    // 0x18116fc60: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf3770e777a72d79f;

    // 0x18116fc71: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x18116fc7b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf3770e777a72d7a0;

    // 0x18116fcc3: mov qword ptr [rdi + r11], r8
    *(uint8_t*)0x7fff001fed37 = t592;
    *(uint8_t*)0x7fff001fed36 = t593;
    *(uint8_t*)0x7fff001fed35 = t594;
    *(uint8_t*)0x7fff001fed34 = t595;
    *(uint8_t*)0x7fff001fed33 = t596;
    *(uint8_t*)0x7fff001fed32 = t597;
    *(uint8_t*)0x7fff001fed31 = t598;
    *(uint64_t*)0x7fff001fed30 = v3172;

    // 0x18116fd05: mov qword ptr [rdi + r11], r8
    *(uint8_t*)0x7fff001fed37 = t599;
    *(uint8_t*)0x7fff001fed36 = t600;
    *(uint8_t*)0x7fff001fed35 = t601;
    *(uint8_t*)0x7fff001fed34 = t602;
    *(uint8_t*)0x7fff001fed33 = t603;
    *(uint8_t*)0x7fff001fed32 = t604;
    *(uint8_t*)0x7fff001fed31 = t605;
    *(uint64_t*)0x7fff001fed30 = v3240;

    // 0x18116fd47: mov qword ptr [rdi + r11], r8
    *(uint8_t*)0x7fff001fed37 = t606;
    *(uint8_t*)0x7fff001fed36 = t607;
    *(uint8_t*)0x7fff001fed35 = t608;
    *(uint8_t*)0x7fff001fed34 = t609;
    *(uint8_t*)0x7fff001fed33 = t610;
    *(uint8_t*)0x7fff001fed32 = t611;
    *(uint8_t*)0x7fff001fed31 = t612;
    *(uint64_t*)0x7fff001fed30 = v3308;

    // 0x18116fd89: mov qword ptr [rdi + r11], r8
    *(uint8_t*)0x7fff001fed37 = t613;
    *(uint8_t*)0x7fff001fed36 = t614;
    *(uint8_t*)0x7fff001fed35 = t615;
    *(uint8_t*)0x7fff001fed34 = t616;
    *(uint8_t*)0x7fff001fed33 = t617;
    *(uint8_t*)0x7fff001fed32 = t618;
    *(uint8_t*)0x7fff001fed31 = t619;
    *(uint64_t*)0x7fff001fed30 = v3376;

    // 0x18116fdcb: mov qword ptr [rdi + r11], r8
    *(uint8_t*)0x7fff001fed37 = t620;
    *(uint8_t*)0x7fff001fed36 = t621;
    *(uint8_t*)0x7fff001fed35 = t622;
    *(uint8_t*)0x7fff001fed34 = t623;
    *(uint8_t*)0x7fff001fed33 = t624;
    *(uint8_t*)0x7fff001fed32 = t625;
    *(uint8_t*)0x7fff001fed31 = t626;
    *(uint64_t*)0x7fff001fed30 = v3444;

    // 0x18116fe0d: mov qword ptr [rdi + r11], r8
    *(uint8_t*)0x7fff001fed37 = t627;
    *(uint8_t*)0x7fff001fed36 = t628;
    *(uint8_t*)0x7fff001fed35 = t629;
    *(uint8_t*)0x7fff001fed34 = t630;
    *(uint8_t*)0x7fff001fed33 = t631;
    *(uint8_t*)0x7fff001fed32 = t632;
    *(uint8_t*)0x7fff001fed31 = t633;
    *(uint64_t*)0x7fff001fed30 = v3512;

    // 0x18116fe38: mov qword ptr [rdi + r11], rax
    *(uint8_t*)0x7fff001fed37 = t634;
    *(uint8_t*)0x7fff001fed36 = t635;
    *(uint8_t*)0x7fff001fed35 = t636;
    *(uint8_t*)0x7fff001fed34 = t637;
    *(uint8_t*)0x7fff001fed33 = t638;
    *(uint8_t*)0x7fff001fed32 = t639;
    *(uint8_t*)0x7fff001fed31 = t640;
    *(uint64_t*)0x7fff001fed30 = v3563;

    // 0x18116fe7a: mov qword ptr [rdi + r11], r8
    *(uint8_t*)0x7fff001fed37 = t641;
    *(uint8_t*)0x7fff001fed36 = t642;
    *(uint8_t*)0x7fff001fed35 = t643;
    *(uint8_t*)0x7fff001fed34 = t644;
    *(uint8_t*)0x7fff001fed33 = t645;
    *(uint8_t*)0x7fff001fed32 = t646;
    *(uint8_t*)0x7fff001fed31 = t647;
    *(uint64_t*)0x7fff001fed30 = v3631;

    // 0x18116febc: mov qword ptr [rdi + r11], r8
    *(uint8_t*)0x7fff001fed37 = t648;
    *(uint8_t*)0x7fff001fed36 = t649;
    *(uint8_t*)0x7fff001fed35 = t650;
    *(uint8_t*)0x7fff001fed34 = t651;
    *(uint8_t*)0x7fff001fed33 = t652;
    *(uint8_t*)0x7fff001fed32 = t653;
    *(uint8_t*)0x7fff001fed31 = t654;
    *(uint64_t*)0x7fff001fed30 = v3699;

    // 0x18116fee7: mov qword ptr [rdi + r11], rax
    *(uint8_t*)0x7fff001fed37 = t655;
    *(uint8_t*)0x7fff001fed36 = t656;
    *(uint8_t*)0x7fff001fed35 = t657;
    *(uint8_t*)0x7fff001fed34 = t658;
    *(uint8_t*)0x7fff001fed33 = t659;
    *(uint8_t*)0x7fff001fed32 = t660;
    *(uint8_t*)0x7fff001fed31 = t661;
    *(uint64_t*)0x7fff001fed30 = v3750;

    // 0x18116ff29: mov qword ptr [rdi + r11], r8
    *(uint8_t*)0x7fff001fed37 = t662;
    *(uint8_t*)0x7fff001fed36 = t663;
    *(uint8_t*)0x7fff001fed35 = t664;
    *(uint8_t*)0x7fff001fed34 = t665;
    *(uint8_t*)0x7fff001fed33 = t666;
    *(uint8_t*)0x7fff001fed32 = t667;
    *(uint8_t*)0x7fff001fed31 = t668;
    *(uint64_t*)0x7fff001fed30 = v3818;

    // 0x18116ff4e: mov qword ptr [rdi + r11], rsi
    *(uint8_t*)0x7fff001fed37 = t669;
    *(uint8_t*)0x7fff001fed36 = t670;
    *(uint8_t*)0x7fff001fed35 = t671;
    *(uint8_t*)0x7fff001fed34 = t672;
    *(uint8_t*)0x7fff001fed33 = t673;
    *(uint8_t*)0x7fff001fed32 = t674;
    *(uint8_t*)0x7fff001fed31 = t675;
    *(uint64_t*)0x7fff001fed30 = v2973;

    // 0x18116ff90: mov qword ptr [rdi + r11], r8
    *(uint8_t*)0x7fff001fed37 = t676;
    *(uint8_t*)0x7fff001fed36 = t677;
    *(uint8_t*)0x7fff001fed35 = t678;
    *(uint8_t*)0x7fff001fed34 = t679;
    *(uint8_t*)0x7fff001fed33 = t680;
    *(uint8_t*)0x7fff001fed32 = t681;
    *(uint8_t*)0x7fff001fed31 = t682;
    *(uint64_t*)0x7fff001fed30 = v3924;

    // 0x18116ffc4: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t683;
    *(uint8_t*)0x7fff001fed96 = t684;
    *(uint8_t*)0x7fff001fed95 = t685;
    *(uint8_t*)0x7fff001fed94 = t686;
    *(uint8_t*)0x7fff001fed93 = t687;
    *(uint8_t*)0x7fff001fed92 = t688;
    *(uint8_t*)0x7fff001fed91 = t689;
    *(uint64_t*)0x7fff001fed90 = v2846;

    // 0x18116ffe1: imul esi, eax
    *(bytes<0>*)<sym> = t690;

    // 0x18116ffe4: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t691;
    *(uint8_t*)0x7fff001fede6 = t692;
    *(uint8_t*)0x7fff001fede5 = t693;
    *(uint8_t*)0x7fff001fede4 = t694;
    *(uint8_t*)0x7fff001fede3 = t695;
    *(uint8_t*)0x7fff001fede2 = t696;
    *(uint8_t*)0x7fff001fede1 = t697;
    *(uint64_t*)0x7fff001fede0 = v4036;

    // 0x181170041: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2848;

    // 0x181170053: imul ecx, eax
    *(bytes<0>*)<sym> = t698;

    // 0x181170056: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t699;
    *(uint8_t*)0x7fff001fedd6 = t700;
    *(uint8_t*)0x7fff001fedd5 = t701;
    *(uint8_t*)0x7fff001fedd4 = t702;
    *(uint8_t*)0x7fff001fedd3 = t703;
    *(uint8_t*)0x7fff001fedd2 = t704;
    *(uint8_t*)0x7fff001fedd1 = t705;
    *(uint64_t*)0x7fff001fedd0 = v4168;

    // 0x1811700f4: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4185;

    // 0x181170154: xor r13d, eax
    *(bytes<0>*)<sym> = t706;

    // 0x181170161: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v4475;

    // 0x18117017e: mov dword ptr [r8 + r15], eax
    *(uint8_t*)0x7fff001fed33 = t695;
    *(uint8_t*)0x7fff001fed32 = t696;
    *(uint8_t*)0x7fff001fed31 = t697;
    *(uint32_t*)0x7fff001fed30 = v4035;

    // 0x1811701a7: mov dword ptr [r9 + r15], r13d
    *(uint8_t*)0x7fff001fed33 = t707;
    *(uint8_t*)0x7fff001fed32 = t708;
    *(uint8_t*)0x7fff001fed31 = t709;
    *(uint32_t*)0x7fff001fed30 = v4461;

    // 0x1811701c4: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa886f9ae8fe46d08;

    // 0x1811701f8: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4656;

    // 0x1811702cc: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4903;

    // 0x181170316: mov dword ptr [rbx + r13], ecx
    *(uint8_t*)0x7fff001fed33 = t703;
    *(uint8_t*)0x7fff001fed32 = t704;
    *(uint8_t*)0x7fff001fed31 = t705;
    *(uint32_t*)0x7fff001fed30 = v4167;

    // 0x18117031a: and esi, r14d
    *(bytes<0>*)<sym> = t710;

    // 0x18117031d: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t711;
    *(uint8_t*)0x7fff001fee26 = t712;
    *(uint8_t*)0x7fff001fee25 = t713;
    *(uint8_t*)0x7fff001fee24 = t714;
    *(uint8_t*)0x7fff001fee23 = t715;
    *(uint8_t*)0x7fff001fee22 = t716;
    *(uint8_t*)0x7fff001fee21 = t717;
    *(uint64_t*)0x7fff001fee20 = v5001;

    // 0x18117034e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x351ac4d05785852;

    // 0x181170453: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5374;

    // 0x181170463: and r10d, ecx
    *(bytes<0>*)<sym> = t718;

    // 0x181170466: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t719;
    *(uint8_t*)0x7fff001fee16 = t720;
    *(uint8_t*)0x7fff001fee15 = t721;
    *(uint8_t*)0x7fff001fee14 = t722;
    *(uint8_t*)0x7fff001fee13 = t723;
    *(uint8_t*)0x7fff001fee12 = t724;
    *(uint8_t*)0x7fff001fee11 = t725;
    *(uint64_t*)0x7fff001fee10 = v5408;

    // 0x181170499: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t726;
    *(uint8_t*)0x7fff001fed9e = t727;
    *(uint8_t*)0x7fff001fed9d = t728;
    *(uint8_t*)0x7fff001fed9c = t729;
    *(uint8_t*)0x7fff001fed9b = t730;
    *(uint8_t*)0x7fff001fed9a = t731;
    *(uint8_t*)0x7fff001fed99 = t732;
    *(uint64_t*)0x7fff001fed98 = v5477;

    // 0x181170583: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v5745;

    // 0x1811705cf: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf4e994548b3735a6;

    // 0x181170604: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v5899;

    // 0x181170612: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v5928;

    // 0x18117064d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t733;
    *(uint8_t*)0x7fff001fee0e = t734;
    *(uint8_t*)0x7fff001fee0d = t735;
    *(uint8_t*)0x7fff001fee0c = t736;
    *(uint8_t*)0x7fff001fee0b = t737;
    *(uint8_t*)0x7fff001fee0a = t738;
    *(uint8_t*)0x7fff001fee09 = t739;
    *(uint64_t*)0x7fff001fee08 = v6020;

    // 0x181170740: mov qword ptr [r14], rsi
    *(uint8_t*)0x7fff001fee47 = t740;
    *(uint8_t*)0x7fff001fee46 = t741;
    *(uint8_t*)0x7fff001fee45 = t742;
    *(uint8_t*)0x7fff001fee44 = t743;
    *(uint8_t*)0x7fff001fee43 = t744;
    *(uint8_t*)0x7fff001fee42 = t745;
    *(uint8_t*)0x7fff001fee41 = t746;
    *(uint64_t*)0x7fff001fee40 = v6262;

    // 0x181170743: mov qword ptr [r14 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t747;
    *(uint8_t*)0x7fff001fee7e = t748;
    *(uint8_t*)0x7fff001fee7d = t749;
    *(uint8_t*)0x7fff001fee7c = t750;
    *(uint8_t*)0x7fff001fee7b = t751;
    *(uint8_t*)0x7fff001fee7a = t752;
    *(uint8_t*)0x7fff001fee79 = t753;
    *(uint64_t*)0x7fff001fee78 = v6252;

    // 0x181170768: mov qword ptr [r14 + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t754;
    *(uint8_t*)0x7fff001feebe = t755;
    *(uint8_t*)0x7fff001feebd = t756;
    *(uint8_t*)0x7fff001feebc = t757;
    *(uint8_t*)0x7fff001feebb = t758;
    *(uint8_t*)0x7fff001feeba = t759;
    *(uint8_t*)0x7fff001feeb9 = t760;
    *(uint64_t*)0x7fff001feeb8 = v6318;

    // 0x1811707ca: mov qword ptr [r14 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t761;
    *(uint8_t*)0x7fff001feec6 = t762;
    *(uint8_t*)0x7fff001feec5 = t763;
    *(uint8_t*)0x7fff001feec4 = t764;
    *(uint8_t*)0x7fff001feec3 = t765;
    *(uint8_t*)0x7fff001feec2 = t766;
    *(uint8_t*)0x7fff001feec1 = t767;
    *(uint64_t*)0x7fff001feec0 = v6453;

    // 0x18117083d: mov qword ptr [r14 + 0xb8], r9
    *(uint8_t*)0x7fff001feeff = t768;
    *(uint8_t*)0x7fff001feefe = t769;
    *(uint8_t*)0x7fff001feefd = t770;
    *(uint8_t*)0x7fff001feefc = t771;
    *(uint8_t*)0x7fff001feefb = t772;
    *(uint8_t*)0x7fff001feefa = t773;
    *(uint8_t*)0x7fff001feef9 = t774;
    *(uint64_t*)0x7fff001feef8 = v6556;

    // 0x1811708ac: mov qword ptr [r14 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t775;
    *(uint8_t*)0x7fff001fef0e = t776;
    *(uint8_t*)0x7fff001fef0d = t777;
    *(uint8_t*)0x7fff001fef0c = t778;
    *(uint8_t*)0x7fff001fef0b = t779;
    *(uint8_t*)0x7fff001fef0a = t780;
    *(uint8_t*)0x7fff001fef09 = t781;
    *(uint64_t*)0x7fff001fef08 = v6681;

    // 0x1811708c8: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t782;
    *(uint8_t*)0x7fff001fef36 = t783;
    *(uint8_t*)0x7fff001fef35 = t784;
    *(uint8_t*)0x7fff001fef34 = t785;
    *(uint8_t*)0x7fff001fef33 = t786;
    *(uint8_t*)0x7fff001fef32 = t787;
    *(uint8_t*)0x7fff001fef31 = t788;
    *(uint64_t*)0x7fff001fef30 = v6710;

    // 0x181170902: mov qword ptr [r14 + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = t789;
    *(uint8_t*)0x7fff001fef7e = t790;
    *(uint8_t*)0x7fff001fef7d = t791;
    *(uint8_t*)0x7fff001fef7c = t792;
    *(uint8_t*)0x7fff001fef7b = t793;
    *(uint8_t*)0x7fff001fef7a = t794;
    *(uint8_t*)0x7fff001fef79 = t795;
    *(uint64_t*)0x7fff001fef78 = v6759;

    // 0x181170925: mov qword ptr [r14 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t796;
    *(uint8_t*)0x7fff001fefbe = t797;
    *(uint8_t*)0x7fff001fefbd = t798;
    *(uint8_t*)0x7fff001fefbc = t799;
    *(uint8_t*)0x7fff001fefbb = t800;
    *(uint8_t*)0x7fff001fefba = t801;
    *(uint8_t*)0x7fff001fefb9 = t802;
    *(uint64_t*)0x7fff001fefb8 = v6790;

    // 0x181170948: mov qword ptr [r14 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v6821;

    // 0x1811709e0: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t803;
    *(uint8_t*)0x7fff001fefde = t804;
    *(uint8_t*)0x7fff001fefdd = t805;
    *(uint8_t*)0x7fff001fefdc = t806;
    *(uint8_t*)0x7fff001fefdb = t807;
    *(uint8_t*)0x7fff001fefda = t808;
    *(uint8_t*)0x7fff001fefd9 = t809;
    *(uint64_t*)0x7fff001fefd8 = v7000;

    // 0x1815393bf: push rbp
    *(uint8_t*)0x7fff001fee37 = t810;
    *(uint8_t*)0x7fff001fee36 = t811;
    *(uint8_t*)0x7fff001fee35 = t812;
    *(uint8_t*)0x7fff001fee34 = t813;
    *(uint8_t*)0x7fff001fee33 = t814;
    *(uint8_t*)0x7fff001fee32 = t815;
    *(uint8_t*)0x7fff001fee31 = t816;
    *(uint64_t*)0x7fff001fee30 = v7219;

    // 0x1815393ce: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t817;
    *(uint8_t*)0x7fff001fedbe = t818;
    *(uint8_t*)0x7fff001fedbd = t819;
    *(uint8_t*)0x7fff001fedbc = t820;
    *(uint8_t*)0x7fff001fedbb = t821;
    *(uint8_t*)0x7fff001fedba = t822;
    *(uint8_t*)0x7fff001fedb9 = t823;
    *(uint64_t*)0x7fff001fedb8 = v7246;

    // 0x1815393d7: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t824;
    *(uint8_t*)0x7fff001fee0e = t825;
    *(uint8_t*)0x7fff001fee0d = t826;
    *(uint8_t*)0x7fff001fee0c = t827;
    *(uint8_t*)0x7fff001fee0b = t828;
    *(uint8_t*)0x7fff001fee0a = t829;
    *(uint8_t*)0x7fff001fee09 = t830;
    *(uint64_t*)0x7fff001fee08 = v7259;

    // 0x1815393e0: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t831;
    *(uint8_t*)0x7fff001fed3e = t832;
    *(uint8_t*)0x7fff001fed3d = t833;
    *(uint8_t*)0x7fff001fed3c = t834;
    *(uint8_t*)0x7fff001fed3b = t835;
    *(uint8_t*)0x7fff001fed3a = t836;
    *(uint8_t*)0x7fff001fed39 = t837;
    *(uint64_t*)0x7fff001fed38 = v7272;

    // 0x1815393ec: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x7f;
    *(uint8_t*)0x7fff001fece2 = 0xff;
    *(uint8_t*)0x7fff001fece1 = 0xb6;
    *(uint64_t*)0x7fff001fece0 = v7285;

    // 0x181539400: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t838;
    *(uint8_t*)0x7fff001fed36 = t839;
    *(uint8_t*)0x7fff001fed35 = t840;
    *(uint8_t*)0x7fff001fed34 = t841;
    *(uint8_t*)0x7fff001fed33 = t842;
    *(uint8_t*)0x7fff001fed32 = t843;
    *(uint8_t*)0x7fff001fed31 = t844;
    *(uint64_t*)0x7fff001fed30 = v7300;

    // 0x18153940f: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t845;
    *(uint8_t*)0x7fff001fedfe = t846;
    *(uint8_t*)0x7fff001fedfd = t847;
    *(uint8_t*)0x7fff001fedfc = t848;
    *(uint8_t*)0x7fff001fedfb = t849;
    *(uint8_t*)0x7fff001fedfa = t850;
    *(uint8_t*)0x7fff001fedf9 = t851;
    *(uint64_t*)0x7fff001fedf8 = v7313;

    // 0x18153941d: cmp rsi, rax
    *(bytes<0>*)<sym> = t852;

    // 0x181539431: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v7209;

    // 0x181539437: cmp rsi, rax
    *(bytes<0>*)<sym> = t853;

    // 0x181539445: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7372;

    // 0x181539468: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7405;

    // 0x181539474: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t854;
    *(uint8_t*)0x7fff001fed16 = t855;
    *(uint8_t*)0x7fff001fed15 = t856;
    *(uint8_t*)0x7fff001fed14 = t857;
    *(uint8_t*)0x7fff001fed13 = t858;
    *(uint8_t*)0x7fff001fed12 = t859;
    *(uint8_t*)0x7fff001fed11 = t860;
    *(uint64_t*)0x7fff001fed10 = v7418;

    // 0x181539483: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7431;

    // 0x18153948f: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t861;
    *(uint8_t*)0x7fff001fed0e = t862;
    *(uint8_t*)0x7fff001fed0d = t863;
    *(uint8_t*)0x7fff001fed0c = t864;
    *(uint8_t*)0x7fff001fed0b = t865;
    *(uint8_t*)0x7fff001fed0a = t866;
    *(uint8_t*)0x7fff001fed09 = t867;
    *(uint64_t*)0x7fff001fed08 = v7444;

    // 0x18153949e: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t868;
    *(uint8_t*)0x7fff001fecfe = t869;
    *(uint8_t*)0x7fff001fecfd = t870;
    *(uint8_t*)0x7fff001fecfc = t871;
    *(uint8_t*)0x7fff001fecfb = t872;
    *(uint8_t*)0x7fff001fecfa = t873;
    *(uint8_t*)0x7fff001fecf9 = t874;
    *(uint64_t*)0x7fff001fecf8 = v7457;

    // 0x1815394b4: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t875;
    *(uint8_t*)0x7fff001fecf6 = t876;
    *(uint8_t*)0x7fff001fecf5 = t877;
    *(uint8_t*)0x7fff001fecf4 = t878;
    *(uint8_t*)0x7fff001fecf3 = t879;
    *(uint8_t*)0x7fff001fecf2 = t880;
    *(uint8_t*)0x7fff001fecf1 = t881;
    *(uint64_t*)0x7fff001fecf0 = v7472;

    // 0x1815394c2: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v7485;

    // 0x1815394e3: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7498;

    // 0x1815394f4: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x19;

    // 0x18153950b: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815395a5: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7769;

    // 0x1815395e8: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7849;

    // 0x181539642: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7955;

    // 0x181539661: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t882;
    *(uint8_t*)0x7fff001fed6e = t883;
    *(uint8_t*)0x7fff001fed6d = t884;
    *(uint8_t*)0x7fff001fed6c = t885;
    *(uint8_t*)0x7fff001fed6b = t886;
    *(uint8_t*)0x7fff001fed6a = t887;
    *(uint8_t*)0x7fff001fed69 = t888;
    *(uint64_t*)0x7fff001fed68 = v7298;

    // 0x181539671: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v7403;

    // 0x18153967d: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8044;

    // 0x1815396e1: cmp r14, rax
    *(bytes<0>*)<sym> = t889;

    // 0x1815396e7: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v8169;

    // 0x1815396f7: cmp r14, rax
    *(bytes<0>*)<sym> = t890;

    // 0x181539700: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8199;

    // 0x18153972e: mov r10d, edx
    *(bytes<0>*)<sym> = t891;

    // 0x181539731: xor r10d, 0xa090beb7
    *(bytes<0>*)<sym> = t892;

    // 0x181539738: add r10d, 0x25397ee4
    *(bytes<0>*)<sym> = t893;

    // 0x18153974f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v8277;

    // 0x18153975f: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x8;

    // 0x181539776: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18153979d: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8094;

    // 0x18153984d: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x4e;
    *(uint8_t*)0x7fff001fed26 = 0xe3;
    *(uint8_t*)0x7fff001fed25 = 0x21;
    *(uint8_t*)0x7fff001fed24 = 0x69;
    *(uint8_t*)0x7fff001fed23 = 0x6f;
    *(uint8_t*)0x7fff001fed22 = 0xe;
    *(uint8_t*)0x7fff001fed21 = 0x32;
    *(uint64_t*)0x7fff001fed20 = v8631;

    // 0x18153991d: mov dword ptr [r13 + rcx], r10d
    *(uint8_t*)0x7fff001fecdb = t894;
    *(uint8_t*)0x7fff001fecda = t895;
    *(uint8_t*)0x7fff001fecd9 = t896;
    *(uint32_t*)0x7fff001fecd8 = v8268;

    // 0x181539938: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe60988dee36ad0ba;

    // 0x18153996c: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8958;

    // 0x18153997a: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x7;
    *(uint8_t*)0x7fff001fed2e = 0x62;
    *(uint8_t*)0x7fff001fed2d = 0x85;
    *(uint8_t*)0x7fff001fed2c = 0xf5;
    *(uint8_t*)0x7fff001fed2b = 0x63;
    *(uint8_t*)0x7fff001fed2a = 0x50;
    *(uint8_t*)0x7fff001fed29 = 0xe4;
    *(uint64_t*)0x7fff001fed28 = v8989;

    // 0x181539a32: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x83;
    *(uint8_t*)0x7fff001fed9e = 0x75;
    *(uint8_t*)0x7fff001fed9d = 0x9e;
    *(uint8_t*)0x7fff001fed9c = 0x41;
    *(uint8_t*)0x7fff001fed9b = 0x17;
    *(uint8_t*)0x7fff001fed9a = 0xd3;
    *(uint8_t*)0x7fff001fed99 = 0x21;
    *(uint64_t*)0x7fff001fed98 = v9194;

    // 0x181539a50: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0xdd;
    *(uint8_t*)0x7fff001fed96 = 0x11;
    *(uint8_t*)0x7fff001fed95 = 0x4e;
    *(uint8_t*)0x7fff001fed94 = 0xaf;
    *(uint8_t*)0x7fff001fed93 = 0x16;
    *(uint8_t*)0x7fff001fed92 = 0xd6;
    *(uint8_t*)0x7fff001fed91 = 0x73;
    *(uint64_t*)0x7fff001fed90 = v9234;

    // 0x181539a5b: mov edx, ecx
    *(bytes<0>*)<sym> = t897;

    // 0x181539a60: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = t898;
    *(uint8_t*)0x7fff001fee2f = t898;

    // 0x181539a63: mov edx, ecx
    *(bytes<0>*)<sym> = t897;

    // 0x181539a6c: and edx, r14d
    *(bytes<0>*)<sym> = t899;

    // 0x181539a6f: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t900;
    *(uint8_t*)0x7fff001fedde = t901;
    *(uint8_t*)0x7fff001feddd = t902;
    *(uint8_t*)0x7fff001feddc = t903;
    *(uint8_t*)0x7fff001feddb = t904;
    *(uint8_t*)0x7fff001fedda = t905;
    *(uint8_t*)0x7fff001fedd9 = t906;
    *(uint64_t*)0x7fff001fedd8 = v9276;

    // 0x181539b00: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9446;

    // 0x181539b11: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0xca;
    *(uint8_t*)0x7fff001fed46 = 0x1e;
    *(uint8_t*)0x7fff001fed45 = 0xa1;
    *(uint8_t*)0x7fff001fed44 = 0x12;
    *(uint8_t*)0x7fff001fed43 = 0xc3;
    *(uint8_t*)0x7fff001fed42 = 0x6a;
    *(uint8_t*)0x7fff001fed41 = 0xca;
    *(uint64_t*)0x7fff001fed40 = v9475;

    // 0x181539b36: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t907;
    *(uint8_t*)0x7fff001fedae = t908;
    *(uint8_t*)0x7fff001fedad = t909;
    *(uint8_t*)0x7fff001fedac = t910;
    *(uint8_t*)0x7fff001fedab = t911;
    *(uint8_t*)0x7fff001fedaa = t912;
    *(uint8_t*)0x7fff001feda9 = t913;
    *(uint64_t*)0x7fff001feda8 = v9525;

    // 0x181539bac: mov ecx, r12d
    *(bytes<0>*)<sym> = t914;

    // 0x181539bb1: movzx ecx, cl
    *(bytes<0>*)<sym> = t915;
    *(bytes<0>*)<sym> = t916;

    // 0x181539bb4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t917;
    *(uint8_t*)0x7fff001fee1e = t918;
    *(uint8_t*)0x7fff001fee1d = t919;
    *(uint8_t*)0x7fff001fee1c = t920;
    *(uint8_t*)0x7fff001fee1b = t921;
    *(uint8_t*)0x7fff001fee1a = t922;
    *(uint8_t*)0x7fff001fee19 = t923;
    *(uint64_t*)0x7fff001fee18 = v9674;

    // 0x181539bd1: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9714;

    // 0x181539c1d: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9803;

    // 0x181539c37: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9731;

    // 0x181539c6c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181539c73: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9918;

    // 0x181539c83: movzx ecx, dl
    *(bytes<0>*)<sym> = t924;
    *(bytes<0>*)<sym> = t925;

    // 0x181539c86: and esi, ecx
    *(bytes<0>*)<sym> = t926;

    // 0x181539c88: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t927;
    *(uint8_t*)0x7fff001fee26 = t928;
    *(uint8_t*)0x7fff001fee25 = t929;
    *(uint8_t*)0x7fff001fee24 = t930;
    *(uint8_t*)0x7fff001fee23 = t931;
    *(uint8_t*)0x7fff001fee22 = t932;
    *(uint8_t*)0x7fff001fee21 = t933;
    *(uint64_t*)0x7fff001fee20 = v9940;

    // 0x181539cbb: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x1e;
    *(uint8_t*)0x7fff001fed4e = 0xf4;
    *(uint8_t*)0x7fff001fed4d = 0x3;
    *(uint8_t*)0x7fff001fed4c = 0x53;
    *(uint8_t*)0x7fff001fed4b = 0x68;
    *(uint8_t*)0x7fff001fed4a = 0x69;
    *(uint8_t*)0x7fff001fed49 = 0x96;
    *(uint64_t*)0x7fff001fed48 = v10009;

    // 0x181539dd8: and eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t934;

    // 0x181539e0d: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t935;
    *(uint8_t*)0x7fff001feda6 = t936;
    *(uint8_t*)0x7fff001feda5 = t937;
    *(uint8_t*)0x7fff001feda4 = t938;
    *(uint8_t*)0x7fff001feda3 = t939;
    *(uint8_t*)0x7fff001feda2 = t940;
    *(uint8_t*)0x7fff001feda1 = t941;
    *(uint64_t*)0x7fff001feda0 = v10410;

    // 0x181539e5b: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t942;
    *(uint8_t*)0x7fff001fee0e = t943;
    *(uint8_t*)0x7fff001fee0d = t944;
    *(uint8_t*)0x7fff001fee0c = t945;
    *(uint8_t*)0x7fff001fee0b = t946;
    *(uint8_t*)0x7fff001fee0a = t947;
    *(uint8_t*)0x7fff001fee09 = t948;
    *(uint64_t*)0x7fff001fee08 = v10528;

    // 0x181539ebb: movzx edx, byte ptr [rbp - 1]
    *(bytes<0>*)<sym> = t898;
    *(bytes<0>*)<sym> = t949;

    // 0x181539ec1: and ecx, 1
    *(bytes<0>*)<sym> = t950;

    // 0x181539ee5: movzx edx, sil
    *(bytes<0>*)<sym> = t951;
    *(bytes<0>*)<sym> = t952;

    // 0x181539f22: mov qword ptr [rsi], r9
    *(uint8_t*)0x7fff001fee47 = t942;
    *(uint8_t*)0x7fff001fee46 = t943;
    *(uint8_t*)0x7fff001fee45 = t944;
    *(uint8_t*)0x7fff001fee44 = t945;
    *(uint8_t*)0x7fff001fee43 = t946;
    *(uint8_t*)0x7fff001fee42 = t947;
    *(uint8_t*)0x7fff001fee41 = t948;
    *(uint64_t*)0x7fff001fee40 = v10528;

    // 0x181539f25: mov qword ptr [rsi + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t953;
    *(uint8_t*)0x7fff001fee7e = t954;
    *(uint8_t*)0x7fff001fee7d = t955;
    *(uint8_t*)0x7fff001fee7c = t956;
    *(uint8_t*)0x7fff001fee7b = t957;
    *(uint8_t*)0x7fff001fee7a = t958;
    *(uint8_t*)0x7fff001fee79 = t959;
    *(uint64_t*)0x7fff001fee78 = v10615;

    // 0x181539f29: mov qword ptr [rsi + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t960;
    *(uint8_t*)0x7fff001feebe = t961;
    *(uint8_t*)0x7fff001feebd = t962;
    *(uint8_t*)0x7fff001feebc = t963;
    *(uint8_t*)0x7fff001feebb = t964;
    *(uint8_t*)0x7fff001feeba = t965;
    *(uint8_t*)0x7fff001feeb9 = t966;
    *(uint64_t*)0x7fff001feeb8 = v10732;

    // 0x181539f38: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t967;
    *(uint8_t*)0x7fff001fee16 = t968;
    *(uint8_t*)0x7fff001fee15 = t969;
    *(uint8_t*)0x7fff001fee14 = t970;
    *(uint8_t*)0x7fff001fee13 = t971;
    *(uint8_t*)0x7fff001fee12 = t972;
    *(uint8_t*)0x7fff001fee11 = t973;
    *(uint64_t*)0x7fff001fee10 = v10690;

    // 0x181539f3f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t974;
    *(uint8_t*)0x7fff001fedee = t975;
    *(uint8_t*)0x7fff001feded = t976;
    *(uint8_t*)0x7fff001fedec = t977;
    *(uint8_t*)0x7fff001fedeb = t978;
    *(uint8_t*)0x7fff001fedea = t979;
    *(uint8_t*)0x7fff001fede9 = t980;
    *(uint64_t*)0x7fff001fede8 = v10818;

    // 0x181539f68: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10866;

    // 0x18153a00e: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t981;
    *(uint8_t*)0x7fff001feec6 = t982;
    *(uint8_t*)0x7fff001feec5 = t983;
    *(uint8_t*)0x7fff001feec4 = t984;
    *(uint8_t*)0x7fff001feec3 = t985;
    *(uint8_t*)0x7fff001feec2 = t986;
    *(uint8_t*)0x7fff001feec1 = t987;
    *(uint64_t*)0x7fff001feec0 = v11078;

    // 0x18153a13a: mov qword ptr [r11 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t988;
    *(uint8_t*)0x7fff001feece = t989;
    *(uint8_t*)0x7fff001feecd = t990;
    *(uint8_t*)0x7fff001feecc = t991;
    *(uint8_t*)0x7fff001feecb = t992;
    *(uint8_t*)0x7fff001feeca = t993;
    *(uint8_t*)0x7fff001feec9 = t994;
    *(uint64_t*)0x7fff001feec8 = v11384;

    // 0x18153a141: mov qword ptr [r11 + 0xa0], rbx
    *(uint8_t*)0x7fff001feee7 = t995;
    *(uint8_t*)0x7fff001feee6 = t996;
    *(uint8_t*)0x7fff001feee5 = t997;
    *(uint8_t*)0x7fff001feee4 = t998;
    *(uint8_t*)0x7fff001feee3 = t999;
    *(uint8_t*)0x7fff001feee2 = t1000;
    *(uint8_t*)0x7fff001feee1 = t1001;
    *(uint64_t*)0x7fff001feee0 = v10896;

    // 0x18153a1c6: mov qword ptr [r11 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t1002;
    *(uint8_t*)0x7fff001fef0e = t1003;
    *(uint8_t*)0x7fff001fef0d = t1004;
    *(uint8_t*)0x7fff001fef0c = t1005;
    *(uint8_t*)0x7fff001fef0b = t1006;
    *(uint8_t*)0x7fff001fef0a = t1007;
    *(uint8_t*)0x7fff001fef09 = t1008;
    *(uint64_t*)0x7fff001fef08 = v11530;

    // 0x18153a20f: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t1009;
    *(uint8_t*)0x7fff001fef36 = t1010;
    *(uint8_t*)0x7fff001fef35 = t1011;
    *(uint8_t*)0x7fff001fef34 = t1012;
    *(uint8_t*)0x7fff001fef33 = t1013;
    *(uint8_t*)0x7fff001fef32 = t1014;
    *(uint8_t*)0x7fff001fef31 = t1015;
    *(uint64_t*)0x7fff001fef30 = v11592;

    // 0x18153a2ab: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11797;

    // 0x18153a2ce: mov qword ptr [r11 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t1016;
    *(uint8_t*)0x7fff001fefbe = t1017;
    *(uint8_t*)0x7fff001fefbd = t1018;
    *(uint8_t*)0x7fff001fefbc = t1019;
    *(uint8_t*)0x7fff001fefbb = t1020;
    *(uint8_t*)0x7fff001fefba = t1021;
    *(uint8_t*)0x7fff001fefb9 = t1022;
    *(uint64_t*)0x7fff001fefb8 = v11828;

    // 0x18153a3f8: mov qword ptr [rdi + 0x190], r14
    *(uint64_t*)0x7fff001fefd0 = v12103;

    // 0x18153a47d: mov qword ptr [rdi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1023;
    *(uint8_t*)0x7fff001fefde = t1024;
    *(uint8_t*)0x7fff001fefdd = t1025;
    *(uint8_t*)0x7fff001fefdc = t1026;
    *(uint8_t*)0x7fff001fefdb = t1027;
    *(uint8_t*)0x7fff001fefda = t1028;
    *(uint8_t*)0x7fff001fefd9 = t1029;
    *(uint64_t*)0x7fff001fefd8 = v12268;

    // 0x1803c36e0: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x36;
    *(uint64_t*)0x7fff001fee38 = 0x1803c36e5;

    // 0x1803c36ed: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x36;
    *(uint64_t*)0x7fff001feff8 = 0x1803c36f2;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t1030;
    *(uint8_t*)0x7fff001feff6 = t1031;
    *(uint8_t*)0x7fff001feff5 = t1032;
    *(uint8_t*)0x7fff001feff4 = t1033;
    *(uint8_t*)0x7fff001feff3 = t1034;
    *(uint8_t*)0x7fff001feff2 = t1035;
    *(uint8_t*)0x7fff001feff1 = t1036;
    *(uint64_t*)0x7fff001feff0 = v12493;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t1037;
    *(uint8_t*)0x7fff001fefee = t1038;
    *(uint8_t*)0x7fff001fefed = t1039;
    *(uint8_t*)0x7fff001fefec = t1040;
    *(uint8_t*)0x7fff001fefeb = t1041;
    *(uint8_t*)0x7fff001fefea = t1042;
    *(uint8_t*)0x7fff001fefe9 = t1043;
    *(uint64_t*)0x7fff001fefe8 = v12497;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t1044;
    *(uint8_t*)0x7fff001fefe6 = t1045;
    *(uint8_t*)0x7fff001fefe5 = t1046;
    *(uint8_t*)0x7fff001fefe4 = t1047;
    *(uint8_t*)0x7fff001fefe3 = t1048;
    *(uint8_t*)0x7fff001fefe2 = t1049;
    *(uint8_t*)0x7fff001fefe1 = t1050;
    *(uint64_t*)0x7fff001fefe0 = v12513;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t1051;
    *(uint8_t*)0x7fff001fefde = t1052;
    *(uint8_t*)0x7fff001fefdd = t1053;
    *(uint8_t*)0x7fff001fefdc = t1054;
    *(uint8_t*)0x7fff001fefdb = t1055;
    *(uint8_t*)0x7fff001fefda = t1056;
    *(uint8_t*)0x7fff001fefd9 = t1057;
    *(uint64_t*)0x7fff001fefd8 = v12471;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t1058;
    *(uint8_t*)0x7fff001fefd6 = t1059;
    *(uint8_t*)0x7fff001fefd5 = t1060;
    *(uint8_t*)0x7fff001fefd4 = t1061;
    *(uint8_t*)0x7fff001fefd3 = t1062;
    *(uint8_t*)0x7fff001fefd2 = t1063;
    *(uint8_t*)0x7fff001fefd1 = t1064;
    *(uint64_t*)0x7fff001fefd0 = v12505;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x53a4eff2cd5b0e26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1065;
    *(uint8_t*)0x0 = t1065;

    // 0x53a4eff2cd5b0e28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1066;
    *(uint8_t*)0x0 = t1066;

    // 0x53a4eff2cd5b0e2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1067;
    *(uint8_t*)0x0 = t1067;

    // 0x53a4eff2cd5b0e2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1068;
    *(uint8_t*)0x0 = t1068;

    // 0x53a4eff2cd5b0e2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1069;
    *(uint8_t*)0x0 = t1069;

    // 0x53a4eff2cd5b0e30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1070;
    *(uint8_t*)0x0 = t1070;

    // 0x53a4eff2cd5b0e32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1071;
    *(uint8_t*)0x0 = t1071;

    // 0x53a4eff2cd5b0e34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1072;
    *(uint8_t*)0x0 = t1072;

    // 0x53a4eff2cd5b0e36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1073;
    *(uint8_t*)0x0 = t1073;

    // 0x53a4eff2cd5b0e38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1074;
    *(uint8_t*)0x0 = t1074;

    // 0x53a4eff2cd5b0e3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1075;
    *(uint8_t*)0x0 = t1075;

    // 0x53a4eff2cd5b0e3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1076;
    *(uint8_t*)0x0 = t1076;

    // 0x53a4eff2cd5b0e3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1077;
    *(uint8_t*)0x0 = t1077;

    // 0x53a4eff2cd5b0e40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1078;
    *(uint8_t*)0x0 = t1078;

    // 0x53a4eff2cd5b0e42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1079;
    *(uint8_t*)0x0 = t1079;

    // 0x53a4eff2cd5b0e44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1080;
    *(uint8_t*)0x0 = t1080;

    // 0x53a4eff2cd5b0e46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1081;
    *(uint8_t*)0x0 = t1081;

    // 0x53a4eff2cd5b0e48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0x53a4eff2cd5b0e4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;

    // 0x53a4eff2cd5b0e4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1084;
    *(uint8_t*)0x0 = t1084;

    // 0x53a4eff2cd5b0e4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0x53a4eff2cd5b0e50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0x53a4eff2cd5b0e52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;

    // 0x53a4eff2cd5b0e54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1088;
    *(uint8_t*)0x0 = t1088;

    // 0x53a4eff2cd5b0e56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1089;
    *(uint8_t*)0x0 = t1089;

    // 0x53a4eff2cd5b0e58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1090;
    *(uint8_t*)0x0 = t1090;

    // 0x53a4eff2cd5b0e5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1091;
    *(uint8_t*)0x0 = t1091;

    // 0x53a4eff2cd5b0e5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1092;
    *(uint8_t*)0x0 = t1092;

    // 0x53a4eff2cd5b0e5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1093;
    *(uint8_t*)0x0 = t1093;

    // 0x53a4eff2cd5b0e60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1094;
    *(uint8_t*)0x0 = t1094;

    // 0x53a4eff2cd5b0e62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1095;
    *(uint8_t*)0x0 = t1095;

    // 0x53a4eff2cd5b0e64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1096;
    *(uint8_t*)0x0 = t1096;

    // 0x53a4eff2cd5b0e66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1097;
    *(uint8_t*)0x0 = t1097;

    // 0x53a4eff2cd5b0e68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1098;
    *(uint8_t*)0x0 = t1098;

    // 0x53a4eff2cd5b0e6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1099;
    *(uint8_t*)0x0 = t1099;

    // 0x53a4eff2cd5b0e6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1100;
    *(uint8_t*)0x0 = t1100;

    // 0x53a4eff2cd5b0e6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1101;
    *(uint8_t*)0x0 = t1101;

    // 0x53a4eff2cd5b0e70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1102;
    *(uint8_t*)0x0 = t1102;

    // 0x53a4eff2cd5b0e72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1103;
    *(uint8_t*)0x0 = t1103;

    // 0x53a4eff2cd5b0e74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1104;
    *(uint8_t*)0x0 = t1104;

    // 0x53a4eff2cd5b0e76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1105;
    *(uint8_t*)0x0 = t1105;
```
