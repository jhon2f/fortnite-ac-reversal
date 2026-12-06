# Devirtualized pseudocode — chain driver_14048c2bf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048c2bf` |
| seed | `0x55d77ffcd781bdca` |
| insns_emulated | `4000` |
| expected_insns | `2080` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2544c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1952 |
| raw mem_writes | 5642 |
| stmts after lifting | 4032 |
| constant-only writes before fold | 2055 |
| constant-only writes after fold  | 2055 |
| byte-stores coalesced | 199 |
| stmts killed by DCE | 1446 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.77 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2544e
```

## CSE common sub-expressions

```
    t1 = (v3574 - v3589)
    t2 = (v3591 + v3565)
    t3 = (v3607 + v3599)
    t4 = (v3576 - v3626)
    t5 = (v3628 + v3619)
    t6 = (v3644 + v3636)
    t7 = (v4051 ^ v4049)
    t8 = (v4053 * v4049)
    t9 = (v4064 >> 0x3c)
   t10 = (v4073 >> 0x20)
   t11 = (v4075 >> (zext<64>(extract<7:0>(v4066)) & 0x3f))
   t12 = (v4082 ^ v4060)
   t13 = (v4114 * v4049)
   t14 = (v4127 ^ v4125)
   t15 = (v4131 * v4125)
   t16 = (v4142 >> 0x3c)
   t17 = (v4151 >> 0x20)
   t18 = (v4153 >> (zext<64>(extract<7:0>(v4144)) & 0x3f))
   t19 = (v4160 ^ v4138)
   t20 = (v4167 * v4125)
   t21 = (v4174 ^ v4121)
   t22 = (v3810 ^ v4185)
   t23 = (v4187 * v4185)
   t24 = (v4198 >> 0x3c)
   t25 = (v4207 >> 0x20)
   t26 = (v4209 >> (zext<64>(extract<7:0>(v4200)) & 0x3f))
   t27 = (v4223 + v4178)
   t28 = (v4216 ^ v4194)
   t29 = (v4233 * v4185)
   t30 = (v4240 ^ v4121)
   t31 = (v4253 ^ v4251)
   t32 = (v4266 * v4251)
   t33 = (v4277 >> 0x3c)
   t34 = (v4286 >> 0x20)
   t35 = (v4288 >> (zext<64>(extract<7:0>(v4279)) & 0x3f))
   t36 = (v4302 ^ v4244)
   t37 = (v4295 ^ v4273)
   t38 = (v4311 * v4251)
   t39 = (v4318 ^ v4121)
   t40 = (v4329 ^ v4322)
   t41 = (v4331 | v4304)
   t42 = concat(0x0, ((v4380 == 1) ? 0x1 : 0x0))
   t43 = (v4386 ^ v4384)
   t44 = (v4388 * v4384)
   t45 = (v4399 >> 0x3c)
   t46 = (v4408 >> 0x20)
   t47 = (v4410 >> (zext<64>(extract<7:0>(v4401)) & 0x3f))
   t48 = (v4417 ^ v4395)
   t49 = (v4424 * v4384)
   t50 = (v4431 ^ v4121)
   t51 = concat(0x0, ((v4457 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v4505)
   t53 = (v4225 * v4506)
   t54 = (v4908 - v4586)
   t55 = (v4918 + v4910)
   t56 = (v4936 ^ v4932)
   t57 = (v4938 * v4932)
   t58 = (v4949 >> 0x3c)
   t59 = (v4958 >> 0x20)
   t60 = (v4960 >> (zext<64>(extract<7:0>(v4951)) & 0x3f))
   t61 = (v4928 + v4586)
   t62 = (v4967 ^ v4945)
   t63 = (v4982 * v4932)
   t64 = (v4995 ^ v4993)
   t65 = (v4997 * v4993)
   t66 = (v5008 >> 0x3c)
   t67 = (v5017 >> 0x20)
   t68 = (v5019 >> (zext<64>(extract<7:0>(v5010)) & 0x3f))
   t69 = (v5026 ^ v5004)
   t70 = (v5033 * v4993)
   t71 = (v5057 - v4974)
   t72 = (v5040 ^ v4989)
   t73 = (v5091 ^ v5084)
   t74 = concat(0x0, ((v5105 == 0) ? 0x1 : 0x0))
   t75 = (v5122 ^ v5120)
   t76 = (v5124 * v5120)
   t77 = (v5135 >> 0x3c)
   t78 = (v5144 >> 0x20)
   t79 = (v5146 >> (zext<64>(extract<7:0>(v5137)) & 0x3f))
   t80 = (v5153 ^ v5131)
   t81 = (v5160 * v5120)
   t82 = (v5167 ^ v4989)
   t83 = (v5178 ^ v5171)
   t84 = concat(0x0, ((v5192 == 0) ? 0x1 : 0x0))
   t85 = (v5209 ^ v5207)
   t86 = (v5211 * v5207)
   t87 = (v5222 >> 0x3c)
   t88 = (v5231 >> 0x20)
   t89 = (v5233 >> (zext<64>(extract<7:0>(v5224)) & 0x3f))
   t90 = (v5240 ^ v5218)
   t91 = (v5247 * v5207)
   t92 = (v5254 ^ v4989)
   t93 = (v5265 ^ v5258)
   t94 = concat(0x0, ((v5279 == 0) ? 0x1 : 0x0))
   t95 = (v5187 | v5100)
   t96 = (v5294 | v5274)
   t97 = concat(0x0, ((v5313 == 1) ? 0x1 : 0x0))
   t98 = (v5321 ^ v5319)
   t99 = (v5323 * v5319)
  t100 = (v5334 >> 0x3c)
  t101 = (v5343 >> 0x20)
  t102 = (v5345 >> (zext<64>(extract<7:0>(v5336)) & 0x3f))
  t103 = (v5352 ^ v5330)
  t104 = (v5377 * v5319)
  t105 = (v5384 ^ v4989)
  t106 = (v5406 - v4974)
  t107 = (v5424 + v5416)
  t108 = (v5462 - v5460)
  t109 = (v5539 - v5489)
  t110 = (v5905 - v4974)
  t111 = (v5947 + v5939)
  t112 = (v4974 + v3758)
  t113 = (v5989 + v5981)
  t114 = (v6033 + v6035)
  t115 = (v6045 - v6047)
  t116 = (v6049 + v6026)
  t117 = (v6081 * v6035)
  t118 = (v6083 - v6071)
  t119 = (v6097 + v6087)
  t120 = -(v6095)
  t121 = (v6261 - v6263)
  t122 = (v6265 + v6254)
  t123 = (v6281 + v6273)
  t124 = (v6305 * v6035)
  t125 = (v6307 - v6297)
  t126 = (v6321 + v6311)
  t127 = -(v6319)
  t128 = (v6037 - v6463)
  t129 = (v6465 + v6026)
  t130 = (v6487 * v6035)
  t131 = (v6489 - v6463)
  t132 = (v6509 + v6501)
  t133 = (v6531 * v6463)
  t134 = (v7186 * v3572)
  t135 = (v7211 | v7213)
  t136 = (v7224 | v7215)
  t137 = (v7226 | v7233)
  t138 = (v7256 * v7249)
  t139 = (v7262 + v7258)
  t140 = concat(0x0, (((v5105 == 0) ? 0x1 : 0x0) | ((v5279 == 0) ? 0x1 : 0x0)))
  t141 = concat(0x0, (((v5192 == 0) ? 0x1 : 0x0) | 0x1))
  t142 = concat(0x0, ((((v5192 == 0) ? 0x1 : 0x0) | 0x1) | (((v5105 == 0) ? 0x1 : 0x0) | ((v5279 == 0) ? 0x1 : 0x0))))
  t143 = concat(0x0, (((((v5192 == 0) ? 0x1 : 0x0) | 0x1) | (((v5105 == 0) ? 0x1 : 0x0) | ((v5279 == 0) ? 0x1 : 0x0))) & 0xd9))
  t144 = zext<?>(v7329)
  t145 = (v7339 * v7332)
  t146 = (v7345 + v7341)
  t147 = (v7347 * v3838)
  t148 = (v7838 - v7840)
  t149 = (v7834 - v7856)
  t150 = -(v7856)
  t151 = (v8017 - v8013)
  t152 = (v8027 + v8019)
  t153 = (v8218 * v8220)
  t154 = (v8226 * v8220)
  t155 = (v8232 + v8228)
  t156 = (v8228 - v8242)
  t157 = (v8254 + v8246)
  t158 = (v8276 + v8268)
  t159 = (v8298 + v8290)
  t160 = (v8320 + v8312)
  t161 = (v8342 + v8334)
  t162 = (v8222 + v2794)
  t163 = (v8356 + v8242)
  t164 = (v8404 + v7657)
  t165 = (v8420 + v8412)
  t166 = (v8655 ^ v8651)
  t167 = (v8657 * v8651)
  t168 = (v8668 >> 0x3c)
  t169 = (v8677 >> 0x20)
  t170 = (v8679 >> (zext<64>(extract<7:0>(v8670)) & 0x3f))
  t171 = (v8686 ^ v8664)
  t172 = (v8704 ^ v8702)
  t173 = (v8708 * v8702)
  t174 = (v8719 >> 0x3c)
  t175 = (v8728 >> 0x20)
  t176 = (v8730 >> (zext<64>(extract<7:0>(v8721)) & 0x3f))
  t177 = (v8700 * v8651)
  t178 = (v8737 ^ v8715)
  t179 = (v8748 * v8702)
  t180 = (v8755 ^ v8744)
  t181 = (v8766 ^ v8759)
  t182 = concat(0x0, ((v8780 == 0) ? 0x1 : 0x0))
  t183 = (v8819 ^ v8806)
  t184 = (v8821 * v8806)
  t185 = (v8832 >> 0x3c)
  t186 = (v8841 >> 0x20)
  t187 = (v8843 >> (zext<64>(extract<7:0>(v8834)) & 0x3f))
  t188 = (v8850 ^ v8828)
  t189 = (v8857 * v8806)
  t190 = (v8864 ^ v8744)
  t191 = (v8886 ^ v8868)
  t192 = concat(0x0, ((v8900 == 0) ? 0x1 : 0x0))
  t193 = (v8928 ^ v8926)
  t194 = (v8930 * v8926)
  t195 = (v8941 >> 0x3c)
  t196 = (v8950 >> 0x20)
  t197 = (v8952 >> (zext<64>(extract<7:0>(v8943)) & 0x3f))
  t198 = (v8959 ^ v8937)
  t199 = (v8966 * v8926)
  t200 = (v8973 ^ v8744)
  t201 = concat(0x0, ((v9006 == 1) ? 0x1 : 0x0))
  t202 = concat(0x0, ((v9006 == 0) ? 0x1 : 0x0))
  t203 = (v9027 ^ v9025)
  t204 = (v9031 * v9025)
  t205 = (v9042 >> 0x3c)
  t206 = (v9051 >> 0x20)
  t207 = (v9053 >> (zext<64>(extract<7:0>(v9044)) & 0x3f))
  t208 = (v9071 ^ v9067)
  t209 = (v9073 * v9067)
  t210 = (v9084 >> 0x3c)
  t211 = (v9093 >> 0x20)
  t212 = (v9095 >> (zext<64>(extract<7:0>(v9086)) & 0x3f))
  t213 = (v9060 ^ v9038)
  t214 = (v9109 * v9025)
  t215 = (v9102 ^ v9080)
  t216 = (v9120 * v9067)
  t217 = (v9127 ^ v9116)
  t218 = (v9173 ^ v9166)
  t219 = concat(0x0, ((v9187 == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v9202)
  t221 = (v9225 ^ v9212)
  t222 = (v9227 * v9212)
  t223 = (v9238 >> 0x3c)
  t224 = (v9247 >> 0x20)
  t225 = (v9249 >> (zext<64>(extract<7:0>(v9240)) & 0x3f))
  t226 = (v9256 ^ v9234)
  t227 = (v9263 * v9212)
  t228 = zext<?>(v9276)
  t229 = (v9270 ^ v9116)
  t230 = (v9291 ^ v9284)
  t231 = concat(0x0, ((v9305 == 1) ? 0x1 : 0x0))
  t232 = (v9329 ^ v9327)
  t233 = (v9331 * v9327)
  t234 = (v9342 >> 0x3c)
  t235 = (v9351 >> 0x20)
  t236 = (v9353 >> (zext<64>(extract<7:0>(v9344)) & 0x3f))
  t237 = (v9360 ^ v9338)
  t238 = (v9367 * v9327)
  t239 = (v9374 ^ v9116)
  t240 = (v9385 ^ v9378)
  t241 = concat(0x0, ((v9392 == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v9416)
  t243 = (v9428 ^ v9426)
  t244 = (v9432 * v9426)
  t245 = (v9443 >> 0x3c)
  t246 = (v9452 >> 0x20)
  t247 = (v9454 >> (zext<64>(extract<7:0>(v9445)) & 0x3f))
  t248 = zext<?>(v9468)
  t249 = (v9461 ^ v9439)
  t250 = (v9487 * v9426)
  t251 = (v9502 ^ v9498)
  t252 = (v9504 * v9498)
  t253 = (v9515 >> 0x3c)
  t254 = (v9524 >> 0x20)
  t255 = (v9526 >> (zext<64>(extract<7:0>(v9517)) & 0x3f))
  t256 = (v9533 ^ v9511)
  t257 = (v9540 * v9498)
  t258 = (v9494 ^ v9547)
  t259 = concat(0x0, ((v9584 == 1) ? 0x1 : 0x0))
  t260 = zext<?>(v9588)
  t261 = (v9600 ^ v9598)
  t262 = (v9613 * v9598)
  t263 = (v9624 >> 0x3c)
  t264 = (v9633 >> 0x20)
  t265 = (v9635 >> (zext<64>(extract<7:0>(v9626)) & 0x3f))
  t266 = (v9642 ^ v9620)
  t267 = (v9649 * v9598)
  t268 = (v9656 ^ v9547)
  t269 = concat(0x0, ((v9693 == 1) ? 0x1 : 0x0))
  t270 = zext<?>(v9697)
  t271 = (v9709 ^ v9707)
  t272 = (v9711 * v9707)
  t273 = (v9722 >> 0x3c)
  t274 = (v9731 >> 0x20)
  t275 = (v9733 >> (zext<64>(extract<7:0>(v9724)) & 0x3f))
  t276 = (v9740 ^ v9718)
  t277 = (v9747 * v9707)
  t278 = (v9754 ^ v9547)
  t279 = concat(0x0, ((v9780 == 1) ? 0x1 : 0x0))
  t280 = zext<?>(v9793)
  t281 = zext<?>(v9845)
  t282 = (v10186 | v8793)
  t283 = (v9021 | v10188)
  t284 = (v10195 | v9148)
  t285 = (v10249 | v10240)
  t286 = (v10263 * v10256)
  t287 = (v10269 + v10265)
  t288 = (v10362 * v10360)
  t289 = (v10364 + v8455)
  t290 = (v10368 + 0xfffffffffffffee0)
  t291 = (v10376 - v10338)
  t292 = (v10392 + v10384)
  t293 = (v10402 * v10347)
  t294 = (v10338 + v10404)
  t295 = (v10606 | v8775)
  t296 = concat(0x0, ((v10613 == 1) ? 0x1 : 0x0))
  t297 = zext<?>(v10729)
  t298 = (v10737 * v10752)
  t299 = (v10769 * v10754)
  t300 = (v10775 - v10752)
  t301 = (v11231 ^ v11229)
  t302 = (v11233 * v11229)
  t303 = (v11244 >> 0x3c)
  t304 = (v11253 >> 0x20)
  t305 = (v11255 >> (zext<64>(extract<7:0>(v11246)) & 0x3f))
  t306 = (v11262 ^ v11240)
  t307 = (v11269 * v11229)
  t308 = (v11276 ^ v8744)
  t309 = (v11319 + v11311)
  t310 = (v11321 * v10739)
  t311 = (v11335 ^ v11333)
  t312 = (v11337 * v11333)
  t313 = (v11348 >> 0x3c)
  t314 = (v11357 >> 0x20)
  t315 = (v11359 >> (zext<64>(extract<7:0>(v11350)) & 0x3f))
  t316 = (v11366 ^ v11344)
  t317 = (v11381 * v11333)
  t318 = (v11388 ^ v9116)
  t319 = (v11410 - v11373)
  t320 = (v11424 - v11373)
  t321 = (v11426 - v11420)
  t322 = (v11442 + v11434)
  t323 = (v11444 * v9469)
  t324 = (v11420 + v11452)
  t325 = (v11458 - v11456)
  t326 = (v11460 - v11373)
  t327 = (v11476 * v10754)
  t328 = (v11478 + v11482)
  t329 = (v11482 ^ v11492)
  t330 = (v11494 * v11492)
  t331 = (v11505 >> 0x3c)
  t332 = (v11514 >> 0x20)
  t333 = (v11516 >> (zext<64>(extract<7:0>(v11507)) & 0x3f))
  t334 = (v11523 ^ v11501)
  t335 = (v11530 * v11492)
  t336 = (v11537 ^ v9547)
  t337 = (v11563 - v11373)
  t338 = (v11565 - v11420)
  t339 = (v11573 - v11452)
  t340 = (v11597 + v11589)
  t341 = (v11665 - v11373)
  t342 = (v11667 - v11420)
  t343 = (v11675 - v11452)
  t344 = (v11711 + v11703)
  t345 = (v11373 + v10615)
  t346 = (v11721 + v11456)
  t347 = (v11745 + v11759)
  t348 = (v11875 * v11822)
  t349 = (v11857 | v9148)
  t350 = (v11912 * v11894)
  t351 = (v11484 + v11914)
  t352 = (v10771 - v11914)
  t353 = (v11953 | v9300)
  t354 = (v11955 | v9182)
  t355 = concat(extract<63:8>(v11886), ((v11967 == 0) ? 0x1 : 0x0))
  t356 = concat(0x0, (0x42 & ((v11967 == 0) ? 0x1 : 0x0)))
  t357 = zext<?>(v12036)
  t358 = (v12017 * v12039)
  t359 = (v12068 + v10515)
  t360 = (v12091 * v12093)
  t361 = (v12099 * v12095)
  t362 = (v12101 + v12093)
  t363 = (v12196 * v12095)
  t364 = (v12202 - v12093)
  t365 = (v12235 * v11894)
  t366 = (v12105 + v12243)
  t367 = (v12198 - v12243)
  t368 = (v12304 + v12306)
  t369 = (v12308 + v10974)
  t370 = (v12324 + v12306)
  t371 = (v12326 + v11280)
  t372 = zext<?>(v12383)
  t373 = (v12316 >> 0x20)
  t374 = zext<?>(v12425)
  t375 = zext<?>(v12445)
  t376 = zext<?>(v12458)
  t377 = (v12334 >> 0x20)
  t378 = zext<?>(v12477)
  t379 = zext<?>(v12494)
  t380 = (v12507 * v12456)
  t381 = (v12574 * v11894)
  t382 = -(v12582)
  t383 = (v12627 * v10347)
  t384 = (v12634 * v12638)
  t385 = (v12640 + v10404)
  t386 = (v12680 * v12638)
  t387 = zext<?>(v12711)
  t388 = zext<?>(v12714)
  t389 = zext<?>(v12722)
  t390 = zext<?>(v12725)
  t391 = zext<?>(v12733)
  t392 = (v12743 + v12745)
  t393 = (v12747 + v11392)
  t394 = zext<?>(v12763)
  t395 = zext<?>(v12766)
  t396 = zext<?>(v12776)
  t397 = (v12825 + v12745)
  t398 = (v12827 + v11658)
  t399 = zext<?>(v12856)
  t400 = zext<?>(v12869)
  t401 = zext<?>(v12890)
  t402 = zext<?>(v12899)
  t403 = zext<?>(v12910)
  t404 = zext<?>(v12937)
  t405 = zext<?>(v12948)
  t406 = zext<?>(v12953)
  t407 = zext<?>(v12962)
  t408 = zext<?>(v12971)
  t409 = (v12755 >> 0x20)
  t410 = zext<?>(v13032)
  t411 = zext<?>(v13049)
  t412 = zext<?>(v13058)
  t413 = (v12835 >> 0x20)
  t414 = zext<?>(v13085)
  t415 = zext<?>(v13102)
  t416 = zext<?>(v13111)
  t417 = zext<?>(v13132)
  t418 = zext<?>(v13141)
  t419 = zext<?>(v13170)
  t420 = zext<?>(v13179)
  t421 = zext<?>(v13198)
  t422 = (v13259 + v13257)
  t423 = (v13261 + v13255)
  t424 = zext<?>(v13286)
  t425 = zext<?>(v13299)
  t426 = (v13315 + v13257)
  t427 = (v13317 + v11541)
  t428 = (v13269 >> 0x20)
  t429 = zext<?>(v13340)
  t430 = zext<?>(v13343)
  t431 = zext<?>(v13356)
  t432 = (v13325 >> 0x20)
  t433 = -(v13392)
  t434 = (v13402 + v13394)
  t435 = (v13394 - v13412)
  t436 = (v13424 + v13416)
  t437 = (v13426 * v9469)
  t438 = (v13416 - v13434)
  t439 = (v13446 + v13438)
  t440 = (v13468 + v13460)
  t441 = (v13470 + 0x8d813)
  t442 = (v13498 + v13490)
  t443 = (v13512 + v13392)
  t444 = (v13520 + v13412)
  t445 = (v13528 + v13434)
  t446 = (v13568 + v13560)
  t447 = (v13570 + v11769)
  t448 = (v13752 * v13750)
  t449 = (v13758 >> 0x20)
  t450 = (v13767 >> 0x3c)
  t451 = (v13760 >> (zext<64>(extract<7:0>(v13769)) & 0x3f))
  t452 = (v13776 ^ v13754)
  t453 = (v13785 * v13750)
  t454 = (v13792 ^ v13746)
  t455 = (v13748 << 0x30)
  t456 = (v13803 | v13642)
  t457 = (v13817 * v13796)
  t458 = -(v13819)
  t459 = (v13835 * v13796)
  t460 = (v13841 ^ v13746)
  t461 = (v13843 ^ v13837)
  t462 = (v13857 * v13796)
  t463 = (v13863 - v13859)
  t464 = extract<63:56>(v2048)
  t465 = extract<55:48>(v2048)
  t466 = extract<47:40>(v2048)
  t467 = extract<39:32>(v2048)
  t468 = extract<31:24>(v2048)
  t469 = extract<23:16>(v2048)
  t470 = extract<15:8>(v2048)
  t471 = extract<63:56>(v2050)
  t472 = extract<55:48>(v2050)
  t473 = extract<47:40>(v2050)
  t474 = extract<39:32>(v2050)
  t475 = extract<31:24>(v2050)
  t476 = extract<23:16>(v2050)
  t477 = extract<15:8>(v2050)
  t478 = extract<63:56>(v2054)
  t479 = extract<55:48>(v2054)
  t480 = extract<47:40>(v2054)
  t481 = extract<39:32>(v2054)
  t482 = extract<31:24>(v2054)
  t483 = extract<23:16>(v2054)
  t484 = extract<15:8>(v2054)
  t485 = extract<63:56>(v2058)
  t486 = extract<55:48>(v2058)
  t487 = extract<47:40>(v2058)
  t488 = extract<39:32>(v2058)
  t489 = extract<31:24>(v2058)
  t490 = extract<23:16>(v2058)
  t491 = extract<15:8>(v2058)
  t492 = extract<63:56>(v2056)
  t493 = extract<55:48>(v2056)
  t494 = extract<47:40>(v2056)
  t495 = extract<39:32>(v2056)
  t496 = extract<31:24>(v2056)
  t497 = extract<23:16>(v2056)
  t498 = extract<15:8>(v2056)
  t499 = extract<63:56>(v2051)
  t500 = extract<55:48>(v2051)
  t501 = extract<47:40>(v2051)
  t502 = extract<39:32>(v2051)
  t503 = extract<31:24>(v2051)
  t504 = extract<23:16>(v2051)
  t505 = extract<15:8>(v2051)
  t506 = extract<63:56>(v2053)
  t507 = extract<55:48>(v2053)
  t508 = extract<47:40>(v2053)
  t509 = extract<39:32>(v2053)
  t510 = extract<31:24>(v2053)
  t511 = extract<23:16>(v2053)
  t512 = extract<15:8>(v2053)
  t513 = extract<63:56>(v2055)
  t514 = extract<55:48>(v2055)
  t515 = extract<47:40>(v2055)
  t516 = extract<39:32>(v2055)
  t517 = extract<31:24>(v2055)
  t518 = extract<23:16>(v2055)
  t519 = extract<15:8>(v2055)
  t520 = extract<63:56>(v2057)
  t521 = extract<55:48>(v2057)
  t522 = extract<47:40>(v2057)
  t523 = extract<39:32>(v2057)
  t524 = extract<31:24>(v2057)
  t525 = extract<23:16>(v2057)
  t526 = extract<15:8>(v2057)
  t527 = extract<63:56>(v2403)
  t528 = extract<55:48>(v2403)
  t529 = extract<47:40>(v2403)
  t530 = extract<39:32>(v2403)
  t531 = extract<31:24>(v2403)
  t532 = extract<23:16>(v2403)
  t533 = extract<15:8>(v2403)
  t534 = extract<63:56>(v2059)
  t535 = extract<55:48>(v2059)
  t536 = extract<47:40>(v2059)
  t537 = extract<39:32>(v2059)
  t538 = extract<31:24>(v2059)
  t539 = extract<23:16>(v2059)
  t540 = extract<15:8>(v2059)
  t541 = extract<63:56>(v2049)
  t542 = extract<55:48>(v2049)
  t543 = extract<47:40>(v2049)
  t544 = extract<39:32>(v2049)
  t545 = extract<31:24>(v2049)
  t546 = extract<23:16>(v2049)
  t547 = extract<15:8>(v2049)
  t548 = extract<63:56>(v3572)
  t549 = extract<55:48>(v3572)
  t550 = extract<47:40>(v3572)
  t551 = extract<39:32>(v3572)
  t552 = extract<31:24>(v3572)
  t553 = extract<23:16>(v3572)
  t554 = extract<15:8>(v3572)
  t555 = extract<63:56>(v3771)
  t556 = extract<55:48>(v3771)
  t557 = extract<47:40>(v3771)
  t558 = extract<39:32>(v3771)
  t559 = extract<31:24>(v3771)
  t560 = extract<23:16>(v3771)
  t561 = extract<15:8>(v3771)
  t562 = extract<63:56>(v3784)
  t563 = extract<55:48>(v3784)
  t564 = extract<47:40>(v3784)
  t565 = extract<39:32>(v3784)
  t566 = extract<31:24>(v3784)
  t567 = extract<23:16>(v3784)
  t568 = extract<15:8>(v3784)
  t569 = extract<63:56>(v3797)
  t570 = extract<55:48>(v3797)
  t571 = extract<47:40>(v3797)
  t572 = extract<39:32>(v3797)
  t573 = extract<31:24>(v3797)
  t574 = extract<23:16>(v3797)
  t575 = extract<15:8>(v3797)
  t576 = extract<63:56>(v3812)
  t577 = extract<55:48>(v3812)
  t578 = extract<47:40>(v3812)
  t579 = extract<39:32>(v3812)
  t580 = extract<31:24>(v3812)
  t581 = extract<23:16>(v3812)
  t582 = extract<15:8>(v3812)
  t583 = extract<63:56>(v3838)
  t584 = extract<55:48>(v3838)
  t585 = extract<47:40>(v3838)
  t586 = extract<39:32>(v3838)
  t587 = extract<31:24>(v3838)
  t588 = extract<23:16>(v3838)
  t589 = extract<15:8>(v3838)
  t590 = extract<63:56>(v3851)
  t591 = extract<55:48>(v3851)
  t592 = extract<47:40>(v3851)
  t593 = extract<39:32>(v3851)
  t594 = extract<31:24>(v3851)
  t595 = extract<23:16>(v3851)
  t596 = extract<15:8>(v3851)
  t597 = extract<63:56>(v4129)
  t598 = extract<55:48>(v4129)
  t599 = extract<47:40>(v4129)
  t600 = extract<39:32>(v4129)
  t601 = extract<31:24>(v4129)
  t602 = extract<23:16>(v4129)
  t603 = extract<15:8>(v4129)
  t604 = (v4435 - v4442)
  t605 = (extract<31:0>(v4461) & extract<31:0>(v4382))
  t606 = extract<63:56>(v4506)
  t607 = extract<55:48>(v4506)
  t608 = extract<47:40>(v4506)
  t609 = extract<39:32>(v4506)
  t610 = extract<31:24>(v4505)
  t611 = extract<23:16>(v4505)
  t612 = extract<15:8>(v4505)
  t613 = extract<63:56>(v5388)
  t614 = extract<55:48>(v5388)
  t615 = extract<47:40>(v5388)
  t616 = extract<39:32>(v5388)
  t617 = extract<31:24>(v5388)
  t618 = extract<23:16>(v5388)
  t619 = extract<15:8>(v5388)
  t620 = extract<63:56>(v6003)
  t621 = extract<55:48>(v6003)
  t622 = extract<47:40>(v6003)
  t623 = extract<39:32>(v6003)
  t624 = extract<31:24>(v6003)
  t625 = extract<23:16>(v6003)
  t626 = extract<15:8>(v6003)
  t627 = extract<63:56>(v6233)
  t628 = extract<55:48>(v6233)
  t629 = extract<47:40>(v6233)
  t630 = extract<39:32>(v6233)
  t631 = extract<31:24>(v6233)
  t632 = extract<23:16>(v6233)
  t633 = extract<15:8>(v6233)
  t634 = extract<63:56>(v6444)
  t635 = extract<55:48>(v6444)
  t636 = extract<47:40>(v6444)
  t637 = extract<39:32>(v6444)
  t638 = extract<31:24>(v6444)
  t639 = extract<23:16>(v6444)
  t640 = extract<15:8>(v6444)
  t641 = extract<63:56>(v6584)
  t642 = extract<55:48>(v6584)
  t643 = extract<47:40>(v6584)
  t644 = extract<39:32>(v6584)
  t645 = extract<31:24>(v6584)
  t646 = extract<23:16>(v6584)
  t647 = extract<15:8>(v6584)
  t648 = extract<63:56>(v7194)
  t649 = extract<55:48>(v7194)
  t650 = extract<47:40>(v7194)
  t651 = extract<39:32>(v7194)
  t652 = extract<31:24>(v7194)
  t653 = extract<23:16>(v7194)
  t654 = extract<15:8>(v7194)
  t655 = (((((v5192 == 0) ? 0x1 : 0x0) | 0x1) | (((v5105 == 0) ? 0x1 : 0x0) | ((v5279 == 0) ? 0x1 : 0x0))) & 0xd9)
  t656 = zext<?>(v7328)
  t657 = extract<63:56>(v7657)
  t658 = extract<55:48>(v7657)
  t659 = extract<47:40>(v7657)
  t660 = extract<39:32>(v7657)
  t661 = extract<31:24>(v7657)
  t662 = extract<23:16>(v7657)
  t663 = extract<15:8>(v7657)
  t664 = extract<63:56>(v7670)
  t665 = extract<55:48>(v7670)
  t666 = extract<47:40>(v7670)
  t667 = extract<39:32>(v7670)
  t668 = extract<31:24>(v7670)
  t669 = extract<23:16>(v7670)
  t670 = extract<15:8>(v7670)
  t671 = extract<63:56>(v7683)
  t672 = extract<55:48>(v7683)
  t673 = extract<47:40>(v7683)
  t674 = extract<39:32>(v7683)
  t675 = extract<31:24>(v7683)
  t676 = extract<23:16>(v7683)
  t677 = extract<15:8>(v7683)
  t678 = extract<63:56>(v7696)
  t679 = extract<55:48>(v7696)
  t680 = extract<47:40>(v7696)
  t681 = extract<39:32>(v7696)
  t682 = extract<31:24>(v7696)
  t683 = extract<23:16>(v7696)
  t684 = extract<15:8>(v7696)
  t685 = extract<63:56>(v7005)
  t686 = extract<55:48>(v7005)
  t687 = extract<47:40>(v7005)
  t688 = extract<39:32>(v7005)
  t689 = extract<31:24>(v7005)
  t690 = extract<23:16>(v7005)
  t691 = extract<15:8>(v7005)
  t692 = extract<63:56>(v7744)
  t693 = extract<55:48>(v7744)
  t694 = extract<47:40>(v7744)
  t695 = extract<39:32>(v7744)
  t696 = extract<31:24>(v7744)
  t697 = extract<23:16>(v7744)
  t698 = extract<15:8>(v7744)
  t699 = extract<63:56>(v7355)
  t700 = extract<55:48>(v7355)
  t701 = extract<47:40>(v7355)
  t702 = extract<39:32>(v7355)
  t703 = extract<31:24>(v7355)
  t704 = extract<23:16>(v7355)
  t705 = extract<15:8>(v7355)
  t706 = extract<63:56>(v7980)
  t707 = extract<55:48>(v7980)
  t708 = extract<47:40>(v7980)
  t709 = extract<39:32>(v7980)
  t710 = extract<31:24>(v7980)
  t711 = extract<23:16>(v7980)
  t712 = extract<15:8>(v7980)
  t713 = extract<63:56>(v8438)
  t714 = extract<55:48>(v8438)
  t715 = extract<47:40>(v8438)
  t716 = extract<39:32>(v8438)
  t717 = extract<31:24>(v8438)
  t718 = extract<23:16>(v8438)
  t719 = extract<15:8>(v8438)
  t720 = extract<63:56>(v8775)
  t721 = extract<55:48>(v8775)
  t722 = extract<47:40>(v8775)
  t723 = extract<39:32>(v8775)
  t724 = extract<31:24>(v8775)
  t725 = extract<23:16>(v8775)
  t726 = extract<15:8>(v8775)
  t727 = extract<63:56>(v8706)
  t728 = extract<55:48>(v8706)
  t729 = extract<47:40>(v8706)
  t730 = extract<39:32>(v8706)
  t731 = extract<31:24>(v8706)
  t732 = extract<23:16>(v8706)
  t733 = extract<15:8>(v8706)
  t734 = extract<63:56>(v8744)
  t735 = extract<55:48>(v8744)
  t736 = extract<47:40>(v8744)
  t737 = extract<39:32>(v8744)
  t738 = extract<31:24>(v8744)
  t739 = extract<23:16>(v8744)
  t740 = extract<15:8>(v8744)
  t741 = extract<63:56>(v8895)
  t742 = extract<55:48>(v8895)
  t743 = extract<47:40>(v8895)
  t744 = extract<39:32>(v8895)
  t745 = extract<31:24>(v8895)
  t746 = extract<23:16>(v8895)
  t747 = extract<15:8>(v8895)
  t748 = (v8977 - v8984)
  t749 = extract<63:56>(v9182)
  t750 = extract<55:48>(v9182)
  t751 = extract<47:40>(v9182)
  t752 = extract<39:32>(v9182)
  t753 = extract<31:24>(v9182)
  t754 = extract<23:16>(v9182)
  t755 = extract<15:8>(v9182)
  t756 = extract<31:0>(v9200)
  t757 = ((v9187 == 1) ? 0x1 : 0x0)
  t758 = extract<63:56>(v9029)
  t759 = extract<55:48>(v9029)
  t760 = extract<47:40>(v9029)
  t761 = extract<39:32>(v9029)
  t762 = extract<31:24>(v9029)
  t763 = extract<23:16>(v9029)
  t764 = extract<15:8>(v9029)
  t765 = (v9202 & 0x1)
  t766 = extract<63:56>(v9300)
  t767 = extract<55:48>(v9300)
  t768 = extract<47:40>(v9300)
  t769 = extract<39:32>(v9300)
  t770 = extract<31:24>(v9300)
  t771 = extract<23:16>(v9300)
  t772 = extract<15:8>(v9300)
  t773 = extract<31:0>(v9318)
  t774 = extract<63:56>(v9387)
  t775 = extract<55:48>(v9387)
  t776 = extract<47:40>(v9387)
  t777 = extract<39:32>(v9387)
  t778 = extract<31:24>(v9387)
  t779 = extract<23:16>(v9387)
  t780 = extract<15:8>(v9387)
  t781 = ((v9392 == 1) ? 0x1 : 0x0)
  t782 = extract<31:0>(v9407)
  t783 = (extract<31:0>(v9318) & extract<31:0>(v9407))
  t784 = (v9416 & v9276)
  t785 = extract<63:56>(v9469)
  t786 = extract<55:48>(v9469)
  t787 = extract<47:40>(v9469)
  t788 = extract<39:32>(v9469)
  t789 = extract<31:24>(v9468)
  t790 = extract<23:16>(v9468)
  t791 = extract<15:8>(v9468)
  t792 = (v9562 - v9569)
  t793 = extract<31:0>(v9586)
  t794 = extract<63:56>(v9500)
  t795 = extract<55:48>(v9500)
  t796 = extract<47:40>(v9500)
  t797 = extract<39:32>(v9500)
  t798 = extract<31:24>(v9500)
  t799 = extract<23:16>(v9500)
  t800 = extract<15:8>(v9500)
  t801 = extract<63:56>(v9547)
  t802 = extract<55:48>(v9547)
  t803 = extract<47:40>(v9547)
  t804 = extract<39:32>(v9547)
  t805 = extract<31:24>(v9547)
  t806 = extract<23:16>(v9547)
  t807 = extract<15:8>(v9547)
  t808 = (v9660 - v9678)
  t809 = extract<31:0>(v9695)
  t810 = ((v9693 == 1) ? 0x1 : 0x0)
  t811 = (v9758 - v9765)
  t812 = extract<31:0>(v9782)
  t813 = (v9697 & v9588)
  t814 = extract<63:56>(v10347)
  t815 = extract<55:48>(v10347)
  t816 = extract<47:40>(v10347)
  t817 = extract<39:32>(v10347)
  t818 = extract<31:24>(v10347)
  t819 = extract<23:16>(v10347)
  t820 = extract<15:8>(v10347)
  t821 = extract<63:56>(v10404)
  t822 = extract<55:48>(v10404)
  t823 = extract<47:40>(v10404)
  t824 = extract<39:32>(v10404)
  t825 = extract<31:24>(v10404)
  t826 = extract<23:16>(v10404)
  t827 = extract<15:8>(v10404)
  t828 = extract<63:56>(v10615)
  t829 = extract<55:48>(v10615)
  t830 = extract<47:40>(v10615)
  t831 = extract<39:32>(v10615)
  t832 = extract<31:24>(v10615)
  t833 = extract<23:16>(v10615)
  t834 = extract<15:8>(v10615)
  t835 = extract<63:56>(v10628)
  t836 = extract<55:48>(v10628)
  t837 = extract<47:40>(v10628)
  t838 = extract<39:32>(v10628)
  t839 = extract<31:24>(v10628)
  t840 = extract<23:16>(v10628)
  t841 = extract<15:8>(v10628)
  t842 = extract<63:56>(v10641)
  t843 = extract<55:48>(v10641)
  t844 = extract<47:40>(v10641)
  t845 = extract<39:32>(v10641)
  t846 = extract<31:24>(v10641)
  t847 = extract<23:16>(v10641)
  t848 = extract<15:8>(v10641)
  t849 = extract<63:56>(v10667)
  t850 = extract<55:48>(v10667)
  t851 = extract<47:40>(v10667)
  t852 = extract<39:32>(v10667)
  t853 = extract<31:24>(v10667)
  t854 = extract<23:16>(v10667)
  t855 = extract<15:8>(v10667)
  t856 = (extract<31:0>(v10727) & extract<31:0>(v10725))
  t857 = extract<63:56>(v10730)
  t858 = extract<55:48>(v10730)
  t859 = extract<47:40>(v10730)
  t860 = extract<39:32>(v10730)
  t861 = extract<31:24>(v10729)
  t862 = extract<23:16>(v10729)
  t863 = extract<15:8>(v10729)
  t864 = extract<63:56>(v10754)
  t865 = extract<55:48>(v10754)
  t866 = extract<47:40>(v10754)
  t867 = extract<39:32>(v10754)
  t868 = extract<31:24>(v10754)
  t869 = extract<23:16>(v10754)
  t870 = extract<15:8>(v10754)
  t871 = extract<63:56>(v10787)
  t872 = extract<55:48>(v10787)
  t873 = extract<47:40>(v10787)
  t874 = extract<39:32>(v10787)
  t875 = extract<31:24>(v10787)
  t876 = extract<23:16>(v10787)
  t877 = extract<15:8>(v10787)
  t878 = extract<63:56>(v11392)
  t879 = extract<55:48>(v11392)
  t880 = extract<47:40>(v11392)
  t881 = extract<39:32>(v11392)
  t882 = extract<31:24>(v11392)
  t883 = extract<23:16>(v11392)
  t884 = extract<15:8>(v11392)
  t885 = extract<63:56>(v11541)
  t886 = extract<55:48>(v11541)
  t887 = extract<47:40>(v11541)
  t888 = extract<39:32>(v11541)
  t889 = extract<31:24>(v11541)
  t890 = extract<23:16>(v11541)
  t891 = extract<15:8>(v11541)
  t892 = extract<63:56>(v11769)
  t893 = extract<55:48>(v11769)
  t894 = extract<47:40>(v11769)
  t895 = extract<39:32>(v11769)
  t896 = extract<31:24>(v11769)
  t897 = extract<23:16>(v11769)
  t898 = extract<15:8>(v11769)
  t899 = extract<63:56>(v11894)
  t900 = extract<55:48>(v11894)
  t901 = extract<47:40>(v11894)
  t902 = extract<39:32>(v11894)
  t903 = extract<31:24>(v11894)
  t904 = extract<23:16>(v11894)
  t905 = extract<15:8>(v11894)
  t906 = extract<63:56>(v11777)
  t907 = extract<55:48>(v11777)
  t908 = extract<47:40>(v11777)
  t909 = extract<39:32>(v11777)
  t910 = extract<31:24>(v11777)
  t911 = extract<23:16>(v11777)
  t912 = extract<15:8>(v11777)
  t913 = extract<63:56>(v11886)
  t914 = extract<55:48>(v11886)
  t915 = extract<47:40>(v11886)
  t916 = extract<39:32>(v11886)
  t917 = extract<31:24>(v11886)
  t918 = extract<23:16>(v11886)
  t919 = extract<15:8>(v11886)
  t920 = extract<63:56>(v11945)
  t921 = extract<55:48>(v11945)
  t922 = extract<47:40>(v11945)
  t923 = extract<39:32>(v11945)
  t924 = extract<31:24>(v11945)
  t925 = extract<23:16>(v11945)
  t926 = extract<15:8>(v11945)
  t927 = (0x42 & ((v11967 == 0) ? 0x1 : 0x0))
  t928 = zext<?>(v12035)
  t929 = extract<63:56>(v12039)
  t930 = extract<55:48>(v12039)
  t931 = extract<47:40>(v12039)
  t932 = extract<39:32>(v12039)
  t933 = extract<31:24>(v12036)
  t934 = extract<23:16>(v12036)
  t935 = extract<15:8>(v12036)
  t936 = extract<63:56>(v12072)
  t937 = extract<55:48>(v12072)
  t938 = extract<47:40>(v12072)
  t939 = extract<39:32>(v12072)
  t940 = extract<31:24>(v12072)
  t941 = extract<23:16>(v12072)
  t942 = extract<15:8>(v12072)
  t943 = extract<63:56>(v12267)
  t944 = extract<55:48>(v12267)
  t945 = extract<47:40>(v12267)
  t946 = extract<39:32>(v12267)
  t947 = extract<31:24>(v12267)
  t948 = extract<23:16>(v12267)
  t949 = extract<15:8>(v12267)
  t950 = extract<31:0>((v12375 + v12316))
  t951 = (extract<31:0>(v12408) + 0xf9effef7)
  t952 = extract<31:0>((v12334 + v12375))
  t953 = (v12445 * v10729)
  t954 = extract<31:24>(v12458)
  t955 = extract<23:16>(v12458)
  t956 = extract<15:8>(v12458)
  t957 = (extract<31:0>(v12470) + 0xf9effef7)
  t958 = (v12477 * v10729)
  t959 = extract<63:56>(v12515)
  t960 = extract<55:48>(v12515)
  t961 = extract<47:40>(v12515)
  t962 = extract<39:32>(v12515)
  t963 = extract<31:24>(v12515)
  t964 = extract<23:16>(v12515)
  t965 = extract<15:8>(v12515)
  t966 = extract<63:56>(v12606)
  t967 = extract<55:48>(v12606)
  t968 = extract<47:40>(v12606)
  t969 = extract<39:32>(v12606)
  t970 = extract<31:24>(v12606)
  t971 = extract<23:16>(v12606)
  t972 = extract<15:8>(v12606)
  t973 = extract<63:56>(v12644)
  t974 = extract<55:48>(v12644)
  t975 = extract<47:40>(v12644)
  t976 = extract<39:32>(v12644)
  t977 = extract<31:24>(v12644)
  t978 = extract<23:16>(v12644)
  t979 = extract<15:8>(v12644)
  t980 = extract<63:56>(v12692)
  t981 = extract<55:48>(v12692)
  t982 = extract<47:40>(v12692)
  t983 = extract<39:32>(v12692)
  t984 = extract<31:24>(v12692)
  t985 = extract<23:16>(v12692)
  t986 = extract<15:8>(v12692)
  t987 = (v12711 & 0x1)
  t988 = (v12722 & extract<31:0>(v9200))
  t989 = (v12725 & v12714)
  t990 = (v12763 & extract<31:0>(v9782))
  t991 = extract<31:0>((v12755 + v12375))
  t992 = (v12856 - v12458)
  t993 = (0x7b6a3c34 - v12458)
  t994 = extract<31:0>((v12835 + v12843))
  t995 = (v12899 - v12458)
  t996 = (0xfe300448 + v12458)
  t997 = (v12869 * v12733)
  t998 = (v12890 - v12948)
  t999 = (v12910 - v12948)
  t1000 = (v12937 + v12948)
  t1001 = extract<31:24>(v12971)
  t1002 = extract<23:16>(v12971)
  t1003 = extract<15:8>(v12971)
  t1004 = (extract<31:0>(v13023) + 0xf9effef7)
  t1005 = (v13032 - v12494)
  t1006 = (v13049 * v12733)
  t1007 = (extract<31:0>(v13078) + 0xf9effef7)
  t1008 = (0xafd178e3 - v12494)
  t1009 = (v13102 - v13058)
  t1010 = (v13085 - v12494)
  t1011 = (v13132 - v13058)
  t1012 = (0x67c7e3ef + v12494)
  t1013 = (v13170 + v13058)
  t1014 = (v13179 + 0x9e481d1a)
  t1015 = extract<31:24>(v13198)
  t1016 = extract<23:16>(v13198)
  t1017 = extract<15:8>(v13198)
  t1018 = extract<7:0>(v13198)
  t1019 = (0xf3de09ef - extract<31:0>(v13269))
  t1020 = extract<31:0>(v13269)
  t1021 = extract<31:24>(v13269)
  t1022 = extract<23:16>(v13269)
  t1023 = extract<15:8>(v13269)
  t1024 = extract<7:0>(v13269)
  t1025 = extract<31:0>(v13325)
  t1026 = (v13340 - extract<31:0>(v13333))
  t1027 = extract<31:0>(v13333)
  t1028 = extract<31:24>(v13333)
  t1029 = extract<23:16>(v13333)
  t1030 = extract<15:8>(v13333)
  t1031 = extract<31:24>(v13372)
  t1032 = extract<23:16>(v13372)
  t1033 = extract<15:8>(v13372)
  t1034 = extract<7:0>(v13372)
  t1035 = extract<31:0>(v13372)
  t1036 = extract<63:56>(v13624)
  t1037 = extract<55:48>(v13624)
  t1038 = extract<47:40>(v13624)
  t1039 = extract<39:32>(v13624)
  t1040 = extract<31:24>(v13624)
  t1041 = extract<23:16>(v13624)
  t1042 = extract<15:8>(v13624)
  t1043 = extract<63:56>(v13632)
  t1044 = extract<55:48>(v13632)
  t1045 = extract<47:40>(v13632)
  t1046 = extract<39:32>(v13632)
  t1047 = extract<31:24>(v13632)
  t1048 = extract<23:16>(v13632)
  t1049 = extract<15:8>(v13632)
  t1050 = extract<63:56>(v13664)
  t1051 = extract<55:48>(v13664)
  t1052 = extract<47:40>(v13664)
  t1053 = extract<39:32>(v13664)
  t1054 = extract<31:24>(v13664)
  t1055 = extract<23:16>(v13664)
  t1056 = extract<15:8>(v13664)
  t1057 = extract<63:56>(v13662)
  t1058 = extract<55:48>(v13662)
  t1059 = extract<47:40>(v13662)
  t1060 = extract<39:32>(v13662)
  t1061 = extract<31:24>(v13662)
  t1062 = extract<23:16>(v13662)
  t1063 = extract<15:8>(v13662)
  t1064 = extract<7:0>(v13810)
  t1065 = (0x2 * extract<7:0>(v13810))
  t1066 = (0x3 * extract<7:0>(v13810))
  t1067 = (0x4 * extract<7:0>(v13810))
  t1068 = (0x5 * extract<7:0>(v13810))
  t1069 = (0x6 * extract<7:0>(v13810))
  t1070 = (0x7 * extract<7:0>(v13810))
  t1071 = (0x8 * extract<7:0>(v13810))
  t1072 = (0x9 * extract<7:0>(v13810))
  t1073 = (0xa * extract<7:0>(v13810))
  t1074 = (0xb * extract<7:0>(v13810))
  t1075 = (0xc * extract<7:0>(v13810))
  t1076 = (0xd * extract<7:0>(v13810))
  t1077 = (0xe * extract<7:0>(v13810))
  t1078 = (0xf * extract<7:0>(v13810))
  t1079 = (0x10 * extract<7:0>(v13810))
  t1080 = (0x11 * extract<7:0>(v13810))
  t1081 = (0x12 * extract<7:0>(v13810))
  t1082 = (0x13 * extract<7:0>(v13810))
  t1083 = (0x14 * extract<7:0>(v13810))
  t1084 = (0x15 * extract<7:0>(v13810))
  t1085 = (0x16 * extract<7:0>(v13810))
  t1086 = (0x17 * extract<7:0>(v13810))
  t1087 = (0x18 * extract<7:0>(v13810))
  t1088 = (0x19 * extract<7:0>(v13810))
  t1089 = (0x1a * extract<7:0>(v13810))
  t1090 = (0x1b * extract<7:0>(v13810))
  t1091 = (0x1c * extract<7:0>(v13810))
  t1092 = (0x1d * extract<7:0>(v13810))
  t1093 = (0x1e * extract<7:0>(v13810))
  t1094 = (0x1f * extract<7:0>(v13810))
  t1095 = (0x20 * extract<7:0>(v13810))
  t1096 = (0x21 * extract<7:0>(v13810))
  t1097 = (0x22 * extract<7:0>(v13810))
  t1098 = (0x23 * extract<7:0>(v13810))
  t1099 = (0x24 * extract<7:0>(v13810))
  t1100 = (0x25 * extract<7:0>(v13810))
  t1101 = (0x26 * extract<7:0>(v13810))
  t1102 = (0x27 * extract<7:0>(v13810))
  t1103 = (0x28 * extract<7:0>(v13810))
  t1104 = (0x29 * extract<7:0>(v13810))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142729bfc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1420f827e: mov rbp, rsp
    rbp = v2770;

    // 0x1420f828d: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1420f829c: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1420f82d9: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1420f82ef: mov r8, rax
    r8 = v2884;

    // 0x1420f838c: mov r15, r10
    r15 = v3123;

    // 0x1420f8396: mov rcx, r15
    rcx = v3136;

    // 0x1420f839d: mov r11, r15
    r11 = v3136;

    // 0x1420f83aa: mov rsi, r12
    rsi = v2673;

    // 0x1420f83b7: mov r13, r10
    r13 = v3123;

    // 0x1420f83c1: mov rcx, r13
    rcx = v3185;

    // 0x1420f83c8: mov r15, r13
    r15 = v3185;

    // 0x1420f83cf: shr r15, cl
    r15 = v3200;

    // 0x1420f83ea: mov r12, r10
    r12 = v3123;

    // 0x1420f83f4: mov rcx, r12
    rcx = v3247;

    // 0x1420f83fb: mov r13, r12
    r13 = v3247;

    // 0x1420f843d: mov rcx, r10
    rcx = v3328;

    // 0x1420f8444: mov r12, r10
    r12 = v3328;

    // 0x1420f848c: mov r10, qword ptr [rbp - 0x20]
    r10 = v2807;

    // 0x1420f84ac: mov rbx, r8
    rbx = v2888;

    // 0x1420f84af: add rax, r8
    rax = v2888;

    // 0x1420f84b2: mov rdi, qword ptr [rbp - 8]
    rdi = v2867;

    // 0x1420f84be: add rdx, r8
    rdx = v2888;

    // 0x1420f84d2: mov r8, r10
    r8 = v3438;

    // 0x1420f84f6: mov r14, rdi
    r14 = v3559;

    // 0x1420f8506: mov rdi, qword ptr [rsi + 0x120]
    rdi = v2057;

    // 0x1420f850d: mov r10, rdi
    r10 = v3572;

    // 0x1420f8510: mov r11, rdi
    r11 = v3572;

    // 0x1420f8521: sub r10, r15
    r10 = t1;

    // 0x1420f8524: add r10, r9
    r10 = t2;

    // 0x1420f8531: add rdi, r10
    rdi = t3;

    // 0x1420f8548: sub r11, r10
    r11 = t4;

    // 0x1420f854b: add r11, r9
    r11 = t5;

    // 0x1420f8558: add r13, r11
    r13 = t6;

    // 0x1420f855f: mov r12, r14
    r12 = v3561;

    // 0x1420f8566: mov r9, rbx
    r9 = v3478;

    // 0x1420f8569: sub r9, rdi
    r9 = v3671;

    // 0x1420f856c: mov r14, rdi
    r14 = v3654;

    // 0x1420f8573: add r13, r9
    r13 = v3673;

    // 0x1420f8583: mov rdi, qword ptr [rsi + 0xa8]
    rdi = v2315;

    // 0x1420f858a: mov r11, rdi
    r11 = v3704;

    // 0x1420f858d: mov r10, rdi
    r10 = v3704;

    // 0x1420f85ae: mov rdi, qword ptr [rsi]
    rdi = v2710;

    // 0x1420f85b8: mov rdi, qword ptr [rsi + 8]
    rdi = v2048;

    // 0x1420f85c0: mov rdi, qword ptr [rsi + 0x30]
    rdi = v2050;

    // 0x1420f85c8: mov rdi, qword ptr [rsi + 0x50]
    rdi = v2054;

    // 0x1420f85d0: mov r11, qword ptr [rsi + 0x88]
    r11 = v2058;

    // 0x1420f85d7: mov rdi, qword ptr [rsi + 0xe8]
    rdi = v2051;

    // 0x1420f85f3: mov rdi, qword ptr [rsi + 0x150]
    rdi = v2403;

    // 0x1420f8601: mov rdi, qword ptr [rsi + 0x170]
    rdi = v2049;

    // 0x1420f8622: add r14, r15
    r14 = v3589;

    // 0x1420f862d: add r15, r9
    r15 = v3589;

    // 0x1420f8637: sub rbx, r9
    rbx = v3478;

    // 0x1420f863a: mov rdx, r10
    rdx = v3708;

    // 0x1420f8668: add rax, rbx
    rax = v3932;

    // 0x1420f866b: mov r10, rax
    r10 = v3983;

    // 0x1420f86ac: mov rdi, rcx
    rdi = v4039;

    // 0x1420f86b9: mov r8, r11
    r8 = v3810;

    // 0x1420f86bc: xor r8, rax
    r8 = t7;

    // 0x1420f86bf: imul r8, rax
    r8 = t8;

    // 0x1420f86c3: mov rcx, r8
    rcx = v4060;

    // 0x1420f86c6: shr rcx, 0x3c
    rcx = t9;

    // 0x1420f86ca: mov rdx, r8
    rdx = v4060;

    // 0x1420f86cd: shr rdx, 0x20
    rdx = t10;

    // 0x1420f86d1: shr rdx, cl
    rdx = t11;

    // 0x1420f86d4: mov rbx, qword ptr [rbp - 8]
    rbx = v2867;

    // 0x1420f86dc: add rdi, rsi
    rdi = v4047;

    // 0x1420f86e6: xor rdx, r8
    rdx = t12;

    // 0x1420f86e9: imul rdx, rax
    rdx = t13;

    // 0x1420f86f7: mov rsi, r11
    rsi = v3810;

    // 0x1420f86fa: mov rdi, r11
    rdi = v3810;

    // 0x1420f86fd: xor rsi, rax
    rsi = t14;

    // 0x1420f8700: imul rsi, rax
    rsi = t15;

    // 0x1420f8704: mov rcx, rsi
    rcx = v4138;

    // 0x1420f8707: shr rcx, 0x3c
    rcx = t16;

    // 0x1420f870b: mov r8, rsi
    r8 = v4138;

    // 0x1420f870e: shr r8, 0x20
    r8 = t17;

    // 0x1420f8712: shr r8, cl
    r8 = t18;

    // 0x1420f8715: xor r8, rsi
    r8 = t19;

    // 0x1420f8718: imul r8, rax
    r8 = t20;

    // 0x1420f871c: xor r8, rdx
    r8 = t21;

    // 0x1420f8729: xor r11, r9
    r11 = t22;

    // 0x1420f872c: imul r11, r9
    r11 = t23;

    // 0x1420f8730: mov rcx, r11
    rcx = v4194;

    // 0x1420f8733: shr rcx, 0x3c
    rcx = t24;

    // 0x1420f8737: mov rsi, r11
    rsi = v4194;

    // 0x1420f873a: shr rsi, 0x20
    rsi = t25;

    // 0x1420f873e: shr rsi, cl
    rsi = t26;

    // 0x1420f874b: add rax, r8
    rax = t27;

    // 0x1420f874e: xor rsi, r11
    rsi = t28;

    // 0x1420f8751: imul rsi, r9
    rsi = t29;

    // 0x1420f8755: xor rsi, rdx
    rsi = t30;

    // 0x1420f8762: mov r9, rdi
    r9 = v4129;

    // 0x1420f8769: xor r9, r8
    r9 = t31;

    // 0x1420f876c: imul r9, r8
    r9 = t32;

    // 0x1420f8770: mov rcx, r9
    rcx = v4273;

    // 0x1420f8773: shr rcx, 0x3c
    rcx = t33;

    // 0x1420f8777: mov r11, r9
    r11 = v4273;

    // 0x1420f877a: shr r11, 0x20
    r11 = t34;

    // 0x1420f877e: shr r11, cl
    r11 = t35;

    // 0x1420f878b: xor rcx, rsi
    rcx = t36;

    // 0x1420f878e: xor r11, r9
    r11 = t37;

    // 0x1420f8791: imul r11, r8
    r11 = t38;

    // 0x1420f8795: xor r11, rdx
    r11 = t39;

    // 0x1420f87a2: xor rsi, r11
    rsi = t40;

    // 0x1420f87bb: or rsi, rcx
    rsi = t41;

    // 0x1420f87be: sete r8b
    r8 = t42;

    // 0x1420f87cc: mov r9, rdi
    r9 = v4129;

    // 0x1420f87cf: xor r9, rsi
    r9 = t43;

    // 0x1420f87d2: imul r9, rsi
    r9 = t44;

    // 0x1420f87d6: mov rcx, r9
    rcx = v4395;

    // 0x1420f87d9: shr rcx, 0x3c
    rcx = t45;

    // 0x1420f87dd: mov r11, r9
    r11 = v4395;

    // 0x1420f87e0: shr r11, 0x20
    r11 = t46;

    // 0x1420f87e4: shr r11, cl
    r11 = t47;

    // 0x1420f87e7: xor r11, r9
    r11 = t48;

    // 0x1420f87ea: imul r11, rsi
    r11 = t49;

    // 0x1420f87ee: xor r11, rdx
    r11 = t50;

    // 0x1420f8800: sete dl
    rdx = t51;

    // 0x1420f8803: mov rdi, rdx
    rdi = v4459;

    // 0x1420f8814: mov r11, rsi
    r11 = v4463;

    // 0x1420f8817: xor r11, r9
    r11 = v4465;

    // 0x1420f881e: mov rcx, r11
    rcx = v4476;

    // 0x1420f8825: mov rdx, r11
    rdx = v4476;

    // 0x1420f882f: and edi, r8d
    rdi = t52;

    // 0x1420f884a: mov r9, rsi
    r9 = v4463;

    // 0x1420f884d: xor r9, r8
    r9 = v4535;

    // 0x1420f8854: mov rcx, r9
    rcx = v4546;

    // 0x1420f885b: mov r11, r9
    r11 = v4546;

    // 0x1420f886c: imul rax, rdi
    rax = t53;

    // 0x1420f8896: mov r11, rsi
    r11 = v4463;

    // 0x1420f8899: xor r11, r8
    r11 = v4626;

    // 0x1420f88a0: mov rcx, r11
    rcx = v4637;

    // 0x1420f88a7: mov r12, r11
    r12 = v4637;

    // 0x1420f88d8: or rcx, r9
    rcx = v4606;

    // 0x1420f88e9: mov r11, rsi
    r11 = v4463;

    // 0x1420f88ec: xor r11, r9
    r11 = v4729;

    // 0x1420f88f3: mov rcx, r11
    rcx = v4740;

    // 0x1420f88fa: mov r12, r11
    r12 = v4740;

    // 0x1420f8933: mov rdi, rcx
    rdi = v4821;

    // 0x1420f8947: xor rsi, r8
    rsi = v4841;

    // 0x1420f894e: mov rcx, rsi
    rcx = v4850;

    // 0x1420f8955: mov r9, rsi
    r9 = v4850;

    // 0x1420f8970: mov rcx, r9
    rcx = v4890;

    // 0x1420f8973: sub rcx, rax
    rcx = t54;

    // 0x1420f8980: add r10, rcx
    r10 = t55;

    // 0x1420f8983: imul r10, rdi
    r10 = v4920;

    // 0x1420f8991: mov r15, qword ptr [rbp - 0x10]
    r15 = v3797;

    // 0x1420f8995: mov r9, r15
    r9 = v4934;

    // 0x1420f8998: xor r9, rdx
    r9 = t56;

    // 0x1420f899b: imul r9, rdx
    r9 = t57;

    // 0x1420f899f: mov rcx, r9
    rcx = v4945;

    // 0x1420f89a2: shr rcx, 0x3c
    rcx = t58;

    // 0x1420f89a6: mov r8, r9
    r8 = v4945;

    // 0x1420f89a9: shr r8, 0x20
    r8 = t59;

    // 0x1420f89ad: shr r8, cl
    r8 = t60;

    // 0x1420f89b0: add r10, rax
    r10 = t61;

    // 0x1420f89b3: xor r8, r9
    r8 = t62;

    // 0x1420f89b6: imul r8, rdx
    r8 = t63;

    // 0x1420f89c4: mov rdx, r15
    rdx = v4934;

    // 0x1420f89c7: xor rdx, rax
    rdx = t64;

    // 0x1420f89ca: imul rdx, rax
    rdx = t65;

    // 0x1420f89ce: mov rcx, rdx
    rcx = v5004;

    // 0x1420f89d1: shr rcx, 0x3c
    rcx = t66;

    // 0x1420f89d5: mov r9, rdx
    r9 = v5004;

    // 0x1420f89d8: shr r9, 0x20
    r9 = t67;

    // 0x1420f89dc: shr r9, cl
    r9 = t68;

    // 0x1420f89df: xor r9, rdx
    r9 = t69;

    // 0x1420f89e2: imul r9, rax
    r9 = t70;

    // 0x1420f89e6: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3561;

    // 0x1420f89ec: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2807;

    // 0x1420f89fd: sub r14, r10
    r14 = t71;

    // 0x1420f8a0b: xor r9, r8
    r9 = t72;

    // 0x1420f8a1a: xor rax, r9
    rax = t73;

    // 0x1420f8a1d: setne cl
    rcx = t74;

    // 0x1420f8a31: mov r11, r15
    r11 = v4934;

    // 0x1420f8a34: xor r11, r9
    r11 = t75;

    // 0x1420f8a37: imul r11, r9
    r11 = t76;

    // 0x1420f8a3b: mov rcx, r11
    rcx = v5131;

    // 0x1420f8a3e: shr rcx, 0x3c
    rcx = t77;

    // 0x1420f8a42: mov r12, r11
    r12 = v5131;

    // 0x1420f8a45: shr r12, 0x20
    r12 = t78;

    // 0x1420f8a49: shr r12, cl
    r12 = t79;

    // 0x1420f8a4c: xor r12, r11
    r12 = t80;

    // 0x1420f8a4f: imul r12, r9
    r12 = t81;

    // 0x1420f8a53: xor r12, r8
    r12 = t82;

    // 0x1420f8a62: xor r9, r12
    r9 = t83;

    // 0x1420f8a65: setne cl
    rcx = t84;

    // 0x1420f8a79: mov r12, r15
    r12 = v4934;

    // 0x1420f8a7c: xor r12, r11
    r12 = t85;

    // 0x1420f8a7f: imul r12, r11
    r12 = t86;

    // 0x1420f8a83: mov rcx, r12
    rcx = v5218;

    // 0x1420f8a86: shr rcx, 0x3c
    rcx = t87;

    // 0x1420f8a8a: mov r13, r12
    r13 = v5218;

    // 0x1420f8a8d: shr r13, 0x20
    r13 = t88;

    // 0x1420f8a91: shr r13, cl
    r13 = t89;

    // 0x1420f8a94: xor r13, r12
    r13 = t90;

    // 0x1420f8a97: imul r13, r11
    r13 = t91;

    // 0x1420f8a9b: xor r13, r8
    r13 = t92;

    // 0x1420f8aaa: xor rcx, r13
    rcx = t93;

    // 0x1420f8aad: setne dl
    rdx = t94;

    // 0x1420f8ab7: or r9, rax
    r9 = t95;

    // 0x1420f8abc: or r9, rcx
    r9 = t96;

    // 0x1420f8abf: sete al
    rax = t97;

    // 0x1420f8ac2: mov rdx, rax
    rdx = v5315;

    // 0x1420f8acf: mov r11, r15
    r11 = v4934;

    // 0x1420f8ad2: xor r11, rax
    r11 = t98;

    // 0x1420f8ad5: imul r11, rax
    r11 = t99;

    // 0x1420f8ad9: mov rcx, r11
    rcx = v5330;

    // 0x1420f8adc: shr rcx, 0x3c
    rcx = t100;

    // 0x1420f8ae0: mov r9, r11
    r9 = v5330;

    // 0x1420f8ae3: shr r9, 0x20
    r9 = t101;

    // 0x1420f8ae7: shr r9, cl
    r9 = t102;

    // 0x1420f8af0: xor r9, r11
    r9 = t103;

    // 0x1420f8af3: imul r9, rax
    r9 = t104;

    // 0x1420f8af7: xor r9, r8
    r9 = t105;

    // 0x1420f8b01: mov rax, r9
    rax = v5388;

    // 0x1420f8b04: sub rax, r10
    rax = t106;

    // 0x1420f8b07: sub rax, r14
    rax = v5408;

    // 0x1420f8b14: add r11, rax
    r11 = t107;

    // 0x1420f8b27: lea r15, [rcx + r10]
    r15 = v4974;

    // 0x1420f8b35: sub r8, r15
    r8 = t108;

    // 0x1420f8b43: add r15, r8
    r15 = v5460;

    // 0x1420f8b50: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3877;

    // 0x1420f8b54: mov r13, rdi
    r13 = v5499;

    // 0x1420f8b57: xor r13, r12
    r13 = v5497;

    // 0x1420f8b5e: mov rcx, r13
    rcx = v5510;

    // 0x1420f8b65: mov rdx, r13
    rdx = v5510;

    // 0x1420f8b79: sub r9, r15
    r9 = t109;

    // 0x1420f8b8d: mov r13, rdi
    r13 = v5499;

    // 0x1420f8b90: xor r13, r12
    r13 = v5560;

    // 0x1420f8b97: mov rcx, r13
    rcx = v5571;

    // 0x1420f8b9e: mov r15, r13
    r15 = v5571;

    // 0x1420f8bbc: mov rax, rdi
    rax = v5499;

    // 0x1420f8bbf: xor rax, r12
    rax = v5618;

    // 0x1420f8bc6: mov rcx, rax
    rcx = v5629;

    // 0x1420f8bcd: mov r13, rax
    r13 = v5629;

    // 0x1420f8bfb: mov r15, qword ptr [rbp - 0x30]
    r15 = v3423;

    // 0x1420f8bff: mov rsi, rbx
    rsi = v4089;

    // 0x1420f8c21: mov r12, rdi
    r12 = v5499;

    // 0x1420f8c24: xor r12, r15
    r12 = v5731;

    // 0x1420f8c2b: mov rcx, r12
    rcx = v5742;

    // 0x1420f8c32: mov r13, r12
    r13 = v5742;

    // 0x1420f8c56: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3890;

    // 0x1420f8c5a: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4338;

    // 0x1420f8c73: mov r15, rcx
    r15 = v5829;

    // 0x1420f8c80: xor rdi, rax
    rdi = v5838;

    // 0x1420f8c87: mov rcx, rdi
    rcx = v5847;

    // 0x1420f8c8e: mov rsi, rdi
    rsi = v5847;

    // 0x1420f8ca6: mov rax, rsi
    rax = v5887;

    // 0x1420f8ca9: sub rax, r10
    rax = t110;

    // 0x1420f8cac: sub rax, r14
    rax = v5907;

    // 0x1420f8caf: sub rax, r11
    rax = v5915;

    // 0x1420f8cb2: sub rax, r8
    rax = v5923;

    // 0x1420f8cb5: sub rax, r9
    rax = v5931;

    // 0x1420f8cc2: add rcx, rax
    rcx = t111;

    // 0x1420f8cc5: add r10, qword ptr [rbp - 0x90]
    r10 = t112;

    // 0x1420f8ccc: add r10, qword ptr [rbp - 0x40]
    r10 = v5957;

    // 0x1420f8cd0: add r10, r8
    r10 = v5965;

    // 0x1420f8cd3: add r10, r9
    r10 = v5973;

    // 0x1420f8ce0: add rax, r10
    rax = t113;

    // 0x1420f8ce7: add rax, rcx
    rax = v5991;

    // 0x1420f8cf8: mov r10, qword ptr [rbp - 0x20]
    r10 = v2807;

    // 0x1420f8d09: mov r14, qword ptr [rbp - 0x88]
    r14 = v3572;

    // 0x1420f8d10: add rax, r14
    rax = t114;

    // 0x1420f8d13: mov rcx, rax
    rcx = v6037;

    // 0x1420f8d16: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3771;

    // 0x1420f8d1a: sub rcx, rdi
    rcx = t115;

    // 0x1420f8d1d: add rcx, rdx
    rcx = t116;

    // 0x1420f8d20: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5067;

    // 0x1420f8d28: add rdi, rcx
    rdi = v6047;

    // 0x1420f8d2b: mov r11, rcx
    r11 = v6067;

    // 0x1420f8d38: imul rcx, r14
    rcx = t117;

    // 0x1420f8d3c: sub rcx, rdi
    rcx = t118;

    // 0x1420f8d3f: mov r9, rdi
    r9 = v6071;

    // 0x1420f8d4c: add rsi, rcx
    rsi = t119;

    // 0x1420f8d58: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3864;

    // 0x1420f8d5f: mov rdi, r8
    rdi = v6124;

    // 0x1420f8d65: mov r13, qword ptr [rbp - 0x10]
    r13 = v5359;

    // 0x1420f8d6d: sub rdi, r9
    rdi = t120;

    // 0x1420f8d70: lea rcx, [r9 + rsi]
    rcx = v6095;

    // 0x1420f8d74: add r11, rsi
    r11 = v6137;

    // 0x1420f8d77: sub rdi, rsi
    rdi = v6141;

    // 0x1420f8d7d: mov rsi, r11
    rsi = v6167;

    // 0x1420f8d80: mov r12, qword ptr [rbp - 0x70]
    r12 = v5472;

    // 0x1420f8d88: add rcx, rsi
    rcx = v6149;

    // 0x1420f8d8b: sub rdi, rsi
    rdi = v6159;

    // 0x1420f8d8e: sub r11, rsi
    r11 = v6167;

    // 0x1420f8d91: mov r9, qword ptr [rbp - 0x18]
    r9 = v5705;

    // 0x1420f8d99: add rcx, rdi
    rcx = v6183;

    // 0x1420f8d9c: sub r11, rdi
    r11 = v6199;

    // 0x1420f8da3: add r11, rcx
    r11 = v6213;

    // 0x1420f8db7: mov rsi, r14
    rsi = v6035;

    // 0x1420f8dba: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3784;

    // 0x1420f8dbe: sub rsi, rdi
    rsi = t121;

    // 0x1420f8dc1: add rsi, rcx
    rsi = t122;

    // 0x1420f8dce: add r10, rsi
    r10 = t123;

    // 0x1420f8dd5: mov rsi, rdi
    rsi = v6263;

    // 0x1420f8dd8: add rsi, r10
    rsi = v6295;

    // 0x1420f8de5: imul rcx, r14
    rcx = t124;

    // 0x1420f8de9: sub rcx, rsi
    rcx = t125;

    // 0x1420f8dec: mov rdi, rsi
    rdi = v6297;

    // 0x1420f8df9: add rsi, rcx
    rsi = t126;

    // 0x1420f8e00: mov rcx, qword ptr [rbp - 8]
    rcx = v5810;

    // 0x1420f8e04: sub rcx, rdi
    rcx = t127;

    // 0x1420f8e07: add rdi, rsi
    rdi = v6319;

    // 0x1420f8e0a: add r10, rsi
    r10 = v6331;

    // 0x1420f8e0d: sub rcx, rsi
    rcx = v6337;

    // 0x1420f8e13: mov rsi, r10
    rsi = v6369;

    // 0x1420f8e1a: add rdi, rsi
    rdi = v6345;

    // 0x1420f8e1d: sub rcx, rsi
    rcx = v6361;

    // 0x1420f8e20: sub r10, rsi
    r10 = v6369;

    // 0x1420f8e27: mov r11, r9
    r11 = v6207;

    // 0x1420f8e2a: add rdi, rcx
    rdi = v6383;

    // 0x1420f8e2d: sub r10, rcx
    r10 = v6399;

    // 0x1420f8e38: add r10, rdi
    r10 = v6413;

    // 0x1420f8e3f: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4129;

    // 0x1420f8e43: sub rax, rdi
    rax = t128;

    // 0x1420f8e46: add rax, rdx
    rax = t129;

    // 0x1420f8e49: mov r10, rbx
    r10 = v6065;

    // 0x1420f8e5a: imul rcx, r14
    rcx = t130;

    // 0x1420f8e5e: sub rcx, rdi
    rcx = t131;

    // 0x1420f8e61: sub rcx, rax
    rcx = v6493;

    // 0x1420f8e6e: add rdx, rcx
    rdx = t132;

    // 0x1420f8e75: add rdx, rax
    rdx = v6483;

    // 0x1420f8e82: imul rsi, rdi
    rsi = t133;

    // 0x1420f8e86: sub rsi, rdx
    rsi = v6533;

    // 0x1420f8e8d: add rsi, rdx
    rsi = v6523;

    // 0x1420f8e90: add rdi, rsi
    rdi = v6463;

    // 0x1420f8e96: or r11, r15
    r11 = v5836;

    // 0x1420f8e9d: add rsi, rdi
    rsi = v6557;

    // 0x1420f8ea4: or r10, r13
    r10 = v6135;

    // 0x1420f8ea7: or r10, qword ptr [rbp - 0xa8]
    r10 = v4804;

    // 0x1420f8eae: or r10, qword ptr [rbp - 0xb8]
    r10 = v4613;

    // 0x1420f8eb5: or r10, qword ptr [rbp - 0xb0]
    r10 = v4700;

    // 0x1420f8ebc: mov rbx, r11
    rbx = v6573;

    // 0x1420f8ebf: or rbx, r12
    rbx = v6177;

    // 0x1420f8ec2: or r10, rbx
    r10 = v6633;

    // 0x1420f8edd: add rax, rcx
    rax = v6653;

    // 0x1420f8eee: mov rax, r8
    rax = v6124;

    // 0x1420f8ef5: mov rdi, r8
    rdi = v6124;

    // 0x1420f8f14: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3913;

    // 0x1420f8f1b: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4095;

    // 0x1420f8f22: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4353;

    // 0x1420f8f46: or rsi, r15
    rsi = v6779;

    // 0x1420f8fa4: or rcx, rdi
    rcx = v6948;

    // 0x1420f8fa7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3423;

    // 0x1420f8fb5: or r12, qword ptr [rbp - 0x148]
    r12 = v6968;

    // 0x1420f8fbc: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3812;

    // 0x1420f8fc3: sub rdx, rcx
    rdx = v6982;

    // 0x1420f8fc6: mov rax, qword ptr [rbp - 0x28]
    rax = v5836;

    // 0x1420f8fca: or r12, rax
    r12 = v6975;

    // 0x1420f8fcd: imul r12, rdx
    r12 = v6984;

    // 0x1420f8fd1: add r12, rcx
    r12 = v7001;

    // 0x1420f8fd4: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5067;

    // 0x1420f8fd8: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2880;

    // 0x1420f8ffc: add rcx, rdi
    rcx = v7015;

    // 0x1420f900d: add rsi, r9
    rsi = v7029;

    // 0x1420f9015: add rcx, rsi
    rcx = v7055;

    // 0x1420f9018: sub r9, rsi
    r9 = v7029;

    // 0x1420f901b: mov rsi, r9
    rsi = v7067;

    // 0x1420f901e: sub rsi, rdi
    rsi = v7075;

    // 0x1420f902b: mov r15, qword ptr [rbp - 0x20]
    r15 = v2807;

    // 0x1420f9032: add rsi, rdi
    rsi = v7089;

    // 0x1420f9035: mov rdi, r9
    rdi = v7067;

    // 0x1420f9038: mov r14, qword ptr [rbp - 0x70]
    r14 = v5472;

    // 0x1420f9040: sub rsi, rdi
    rsi = v7096;

    // 0x1420f9050: add rcx, rdi
    rcx = v7108;

    // 0x1420f9053: sub r9, rdi
    r9 = v7067;

    // 0x1420f905b: add rcx, r8
    rcx = v7146;

    // 0x1420f905e: sub r9, r8
    r9 = v7138;

    // 0x1420f9065: add r9, rcx
    r9 = v7150;

    // 0x1420f9080: add rax, rcx
    rax = v7184;

    // 0x1420f9083: imul rax, qword ptr [rbp - 0x88]
    rax = t134;

    // 0x1420f908f: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5107;

    // 0x1420f9096: mov rax, rsi
    rax = v7209;

    // 0x1420f9099: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5281;

    // 0x1420f90a0: or rax, r8
    rax = t135;

    // 0x1420f90a3: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5194;

    // 0x1420f90aa: mov rcx, rdi
    rcx = v7222;

    // 0x1420f90ad: or rcx, rax
    rcx = t136;

    // 0x1420f90b0: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3529;

    // 0x1420f90b7: or rcx, rdx
    rcx = t137;

    // 0x1420f90ba: or rcx, r14
    rcx = v7235;

    // 0x1420f90bd: or rcx, r11
    rcx = v7242;

    // 0x1420f90ca: imul rax, rcx
    rax = t138;

    // 0x1420f90d8: add rcx, rax
    rcx = t139;

    // 0x1420f90e7: or sil, r8b
    rsi = t140;

    // 0x1420f90ef: mov rcx, rdx
    rcx = v7233;

    // 0x1420f90f4: or dil, cl
    rdi = t141;

    // 0x1420f90f7: or dil, sil
    rdi = t142;

    // 0x1420f90fa: and dil, al
    rdi = t143;

    // 0x1420f90fd: movzx eax, dil
    rax = t144;

    // 0x1420f9101: or rax, rbx
    rax = v7330;

    // 0x1420f910e: imul rcx, rax
    rcx = t145;

    // 0x1420f911c: add r14, rcx
    r14 = t146;

    // 0x1420f911f: imul r14, qword ptr [rbp - 0x120]
    r14 = t147;

    // 0x1420f912d: mov r8, qword ptr [rbp - 8]
    r8 = v5810;

    // 0x1420f915b: mov r15, r8
    r15 = v7361;

    // 0x1420f9168: mov rcx, r8
    rcx = v7361;

    // 0x1420f919c: mov rsi, r8
    rsi = v7361;

    // 0x1420f91a3: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2807;

    // 0x1420f91db: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3172;

    // 0x1420f91e2: mov r15, qword ptr [rbp - 0x40]
    r15 = v6003;

    // 0x1420f91e9: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6233;

    // 0x1420f91f1: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6444;

    // 0x1420f91f9: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6584;

    // 0x1420f9204: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6663;

    // 0x1420f921d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7194;

    // 0x1420f9228: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7272;

    // 0x1420f923a: mov r12, rcx
    r12 = v7655;

    // 0x1420f926d: mov rax, rcx
    rax = v7825;

    // 0x1420f9270: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3851;

    // 0x1420f9277: sub rax, rcx
    rax = t148;

    // 0x1420f927a: mov r14, qword ptr [rbp - 0x78]
    r14 = v5067;

    // 0x1420f9282: add rcx, rax
    rcx = v7840;

    // 0x1420f9285: sub rdx, rcx
    rdx = t149;

    // 0x1420f9288: mov r9, qword ptr [rbp - 0x10]
    r9 = v5359;

    // 0x1420f9290: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3877;

    // 0x1420f9294: sub rsi, rcx
    rsi = t150;

    // 0x1420f9297: add rcx, rdx
    rcx = v7856;

    // 0x1420f929a: add rax, rdx
    rax = v7874;

    // 0x1420f929d: sub rsi, rdx
    rsi = v7880;

    // 0x1420f92a3: mov rdx, rax
    rdx = v7912;

    // 0x1420f92a6: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5472;

    // 0x1420f92ae: add rcx, rdx
    rcx = v7888;

    // 0x1420f92b1: sub rsi, rdx
    rsi = v7904;

    // 0x1420f92b4: sub rax, rdx
    rax = v7912;

    // 0x1420f92b7: mov r10, qword ptr [rbp - 0x18]
    r10 = v5705;

    // 0x1420f92bf: add rcx, rsi
    rcx = v7928;

    // 0x1420f92c2: sub rax, rsi
    rax = v7944;

    // 0x1420f92c5: mov r11, qword ptr [rbp - 0x28]
    r11 = v5836;

    // 0x1420f92cd: add rax, rcx
    rax = v7958;

    // 0x1420f92e2: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3758;

    // 0x1420f92ec: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4821;

    // 0x1420f92f3: imul rax, rdi
    rax = v8003;

    // 0x1420f92f7: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5388;

    // 0x1420f92fe: sub rdx, rax
    rdx = t151;

    // 0x1420f930b: add rcx, rdx
    rcx = t152;

    // 0x1420f9312: add rcx, rax
    rcx = v8013;

    // 0x1420f9315: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5887;

    // 0x1420f9331: sub rdx, rcx
    rdx = v8051;

    // 0x1420f9334: mov r8, rdx
    r8 = v8075;

    // 0x1420f9344: add rcx, rax
    rcx = v8059;

    // 0x1420f9358: add rax, rdx
    rax = v8105;

    // 0x1420f937b: add rcx, rax
    rcx = v8142;

    // 0x1420f9390: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4890;

    // 0x1420f939d: mov rdx, rcx
    rdx = v8175;

    // 0x1420f93b1: add rcx, rax
    rcx = v8187;

    // 0x1420f93c6: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4506;

    // 0x1420f93cd: imul rax, rcx
    rax = t153;

    // 0x1420f93db: imul rdx, rcx
    rdx = t154;

    // 0x1420f93e9: add rcx, rdx
    rcx = t155;

    // 0x1420f93ec: imul rcx, rdi
    rcx = v8234;

    // 0x1420f93f0: sub rdx, rcx
    rdx = t156;

    // 0x1420f93fd: add rsi, rdx
    rsi = t157;

    // 0x1420f9404: sub rdx, rsi
    rdx = v8246;

    // 0x1420f9411: add rdi, rdx
    rdi = t158;

    // 0x1420f9418: sub rdx, rdi
    rdx = v8268;

    // 0x1420f9425: add r8, rdx
    r8 = t159;

    // 0x1420f942c: sub rdx, r8
    rdx = v8290;

    // 0x1420f9439: add r9, rdx
    r9 = t160;

    // 0x1420f9440: sub rdx, r9
    rdx = v8312;

    // 0x1420f944d: add r10, rdx
    r10 = t161;

    // 0x1420f9454: add rax, qword ptr [rbp - 0x98]
    rax = t162;

    // 0x1420f945b: add rax, rcx
    rax = t163;

    // 0x1420f945e: add rax, rsi
    rax = v8364;

    // 0x1420f9461: add rax, rdi
    rax = v8372;

    // 0x1420f9464: add rax, r8
    rax = v8380;

    // 0x1420f9467: add rax, r9
    rax = v8388;

    // 0x1420f946a: add rax, r10
    rax = v8396;

    // 0x1420f946d: add rax, r15
    rax = t164;

    // 0x1420f947a: add rcx, rax
    rcx = t165;

    // 0x1420f9484: pop rbp
    rbp = v2057;

    // 0x141fbed01: mov rbp, rsp
    rbp = v8443;

    // 0x141fbed0b: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141fbed13: mov r11, qword ptr [r12 + 0x1a8]
    r11 = v8199;

    // 0x141fbed40: mov rax, rcx
    rax = v8480;

    // 0x141fbed69: mov r9, qword ptr [r12 + 0x88]
    r9 = v7696;

    // 0x141fbedb1: add r10, rcx
    r10 = v8624;

    // 0x141fbedc5: mov r8, r9
    r8 = v8556;

    // 0x141fbedc8: mov rdx, r9
    rdx = v8556;

    // 0x141fbedcb: xor rdx, rax
    rdx = t166;

    // 0x141fbedce: imul rdx, rax
    rdx = t167;

    // 0x141fbedd2: mov rcx, rdx
    rcx = v8664;

    // 0x141fbedd5: shr rcx, 0x3c
    rcx = t168;

    // 0x141fbedd9: mov rsi, rdx
    rsi = v8664;

    // 0x141fbeddc: shr rsi, 0x20
    rsi = t169;

    // 0x141fbede0: shr rsi, cl
    rsi = t170;

    // 0x141fbede3: xor rsi, rdx
    rsi = t171;

    // 0x141fbede6: mov r9, rsi
    r9 = v8693;

    // 0x141fbedf3: mov rsi, r8
    rsi = v8653;

    // 0x141fbedf6: mov r10, r8
    r10 = v8653;

    // 0x141fbedf9: xor rsi, rdx
    rsi = t172;

    // 0x141fbedfc: imul rsi, rdx
    rsi = t173;

    // 0x141fbee00: mov rcx, rsi
    rcx = v8715;

    // 0x141fbee03: shr rcx, 0x3c
    rcx = t174;

    // 0x141fbee07: mov r8, rsi
    r8 = v8715;

    // 0x141fbee0a: shr r8, 0x20
    r8 = t175;

    // 0x141fbee0e: shr r8, cl
    r8 = t176;

    // 0x141fbee11: imul r9, rax
    r9 = t177;

    // 0x141fbee15: xor r8, rsi
    r8 = t178;

    // 0x141fbee18: imul r8, rdx
    r8 = t179;

    // 0x141fbee1c: xor r8, r9
    r8 = t180;

    // 0x141fbee2b: xor rax, r8
    rax = t181;

    // 0x141fbee32: setne cl
    rcx = t182;

    // 0x141fbee47: mov rdx, r10
    rdx = v8706;

    // 0x141fbee4a: xor rdx, rax
    rdx = t183;

    // 0x141fbee4d: imul rdx, rax
    rdx = t184;

    // 0x141fbee51: mov rcx, rdx
    rcx = v8828;

    // 0x141fbee54: shr rcx, 0x3c
    rcx = t185;

    // 0x141fbee58: mov r8, rdx
    r8 = v8828;

    // 0x141fbee5b: shr r8, 0x20
    r8 = t186;

    // 0x141fbee5f: shr r8, cl
    r8 = t187;

    // 0x141fbee62: xor r8, rdx
    r8 = t188;

    // 0x141fbee65: imul r8, rax
    r8 = t189;

    // 0x141fbee69: xor r8, r9
    r8 = t190;

    // 0x141fbee7c: xor rax, r8
    rax = t191;

    // 0x141fbee86: setne cl
    rcx = t192;

    // 0x141fbee97: mov rdx, r10
    rdx = v8706;

    // 0x141fbee9a: xor rdx, rax
    rdx = t193;

    // 0x141fbee9d: imul rdx, rax
    rdx = t194;

    // 0x141fbeea1: mov rcx, rdx
    rcx = v8937;

    // 0x141fbeea4: shr rcx, 0x3c
    rcx = t195;

    // 0x141fbeea8: mov r8, rdx
    r8 = v8937;

    // 0x141fbeeab: shr r8, 0x20
    r8 = t196;

    // 0x141fbeeaf: shr r8, cl
    r8 = t197;

    // 0x141fbeeb2: xor r8, rdx
    r8 = t198;

    // 0x141fbeeb5: imul r8, rax
    r8 = t199;

    // 0x141fbeeb9: xor r8, r9
    r8 = t200;

    // 0x141fbeecd: sete al
    rax = t201;

    // 0x141fbeed4: setne dil
    rdi = t202;

    // 0x141fbeed8: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141fbeeea: mov r8, rax
    r8 = v9023;

    // 0x141fbeeed: mov r10, rax
    r10 = v9023;

    // 0x141fbeef0: xor r8, rdx
    r8 = t203;

    // 0x141fbeef3: imul r8, rdx
    r8 = t204;

    // 0x141fbeef7: mov rcx, r8
    rcx = v9038;

    // 0x141fbeefa: shr rcx, 0x3c
    rcx = t205;

    // 0x141fbeefe: mov r15, r8
    r15 = v9038;

    // 0x141fbef01: shr r15, 0x20
    r15 = t206;

    // 0x141fbef05: shr r15, cl
    r15 = t207;

    // 0x141fbef12: mov r9, r12
    r9 = v7781;

    // 0x141fbef15: mov r12, rax
    r12 = v9023;

    // 0x141fbef18: xor r12, r14
    r12 = t208;

    // 0x141fbef1b: imul r12, r14
    r12 = t209;

    // 0x141fbef1f: mov rcx, r12
    rcx = v9080;

    // 0x141fbef22: shr rcx, 0x3c
    rcx = t210;

    // 0x141fbef26: mov r13, r12
    r13 = v9080;

    // 0x141fbef29: shr r13, 0x20
    r13 = t211;

    // 0x141fbef2d: shr r13, cl
    r13 = t212;

    // 0x141fbef30: xor r15, r8
    r15 = t213;

    // 0x141fbef33: imul r15, rdx
    r15 = t214;

    // 0x141fbef37: xor r13, r12
    r13 = t215;

    // 0x141fbef3a: imul r13, r14
    r13 = t216;

    // 0x141fbef3e: mov rsi, r11
    rsi = v8467;

    // 0x141fbef50: xor r13, r15
    r13 = t217;

    // 0x141fbef5f: xor rdx, r13
    rdx = t218;

    // 0x141fbef69: sete cl
    rcx = t219;

    // 0x141fbef6c: mov r12d, ecx
    r12 = t220;

    // 0x141fbef83: mov r8, r10
    r8 = v9029;

    // 0x141fbef86: xor r8, rdx
    r8 = t221;

    // 0x141fbef89: imul r8, rdx
    r8 = t222;

    // 0x141fbef8d: mov rcx, r8
    rcx = v9234;

    // 0x141fbef90: shr rcx, 0x3c
    rcx = t223;

    // 0x141fbef94: mov r14, r8
    r14 = v9234;

    // 0x141fbef97: shr r14, 0x20
    r14 = t224;

    // 0x141fbef9b: shr r14, cl
    r14 = t225;

    // 0x141fbef9e: xor r14, r8
    r14 = t226;

    // 0x141fbefa1: imul r14, rdx
    r14 = t227;

    // 0x141fbefa5: mov edx, r12d
    rdx = t220;

    // 0x141fbefa8: and edx, eax
    rdx = t228;

    // 0x141fbefaa: xor r14, r15
    r14 = t229;

    // 0x141fbefb9: xor rcx, r14
    rcx = t230;

    // 0x141fbefc3: sete al
    rax = t231;

    // 0x141fbefd6: mov r14, r10
    r14 = v9029;

    // 0x141fbefd9: xor r14, r8
    r14 = t232;

    // 0x141fbefdc: imul r14, r8
    r14 = t233;

    // 0x141fbefe0: mov rcx, r14
    rcx = v9338;

    // 0x141fbefe3: shr rcx, 0x3c
    rcx = t234;

    // 0x141fbefe7: mov r12, r14
    r12 = v9338;

    // 0x141fbefea: shr r12, 0x20
    r12 = t235;

    // 0x141fbefee: shr r12, cl
    r12 = t236;

    // 0x141fbeff1: xor r12, r14
    r12 = t237;

    // 0x141fbeff4: imul r12, r8
    r12 = t238;

    // 0x141fbeff8: xor r12, r15
    r12 = t239;

    // 0x141fbf005: xor rcx, r12
    rcx = t240;

    // 0x141fbf014: sete cl
    rcx = t241;

    // 0x141fbf01d: and eax, ecx
    rax = t242;

    // 0x141fbf01f: mov rcx, qword ptr [r9 + 0x30]
    rcx = v7683;

    // 0x141fbf02d: mov r12, rcx
    r12 = v9424;

    // 0x141fbf030: mov r10, rcx
    r10 = v9424;

    // 0x141fbf033: xor r12, r14
    r12 = t243;

    // 0x141fbf036: imul r12, r14
    r12 = t244;

    // 0x141fbf03a: mov rcx, r12
    rcx = v9439;

    // 0x141fbf03d: shr rcx, 0x3c
    rcx = t245;

    // 0x141fbf041: mov r8, r12
    r8 = v9439;

    // 0x141fbf044: shr r8, 0x20
    r8 = t246;

    // 0x141fbf048: shr r8, cl
    r8 = t247;

    // 0x141fbf04b: and eax, edx
    rax = t248;

    // 0x141fbf051: xor r8, r12
    r8 = t249;

    // 0x141fbf054: imul r8, r14
    r8 = t250;

    // 0x141fbf062: mov r11, r10
    r11 = v9430;

    // 0x141fbf065: mov r14, r10
    r14 = v9430;

    // 0x141fbf068: xor r14, rdx
    r14 = t251;

    // 0x141fbf06b: imul r14, rdx
    r14 = t252;

    // 0x141fbf06f: mov rcx, r14
    rcx = v9511;

    // 0x141fbf072: shr rcx, 0x3c
    rcx = t253;

    // 0x141fbf076: mov rax, r14
    rax = v9511;

    // 0x141fbf079: shr rax, 0x20
    rax = t254;

    // 0x141fbf07d: shr rax, cl
    rax = t255;

    // 0x141fbf080: xor rax, r14
    rax = t256;

    // 0x141fbf083: imul rax, rdx
    rax = t257;

    // 0x141fbf08f: xor r8, rax
    r8 = t258;

    // 0x141fbf0a2: sete r14b
    r14 = t259;

    // 0x141fbf0a6: mov r10d, r14d
    r10 = t260;

    // 0x141fbf0ba: mov r14, r11
    r14 = v9500;

    // 0x141fbf0c1: xor r14, r8
    r14 = t261;

    // 0x141fbf0c4: imul r14, r8
    r14 = t262;

    // 0x141fbf0c8: mov rcx, r14
    rcx = v9620;

    // 0x141fbf0cb: shr rcx, 0x3c
    rcx = t263;

    // 0x141fbf0cf: mov r12, r14
    r12 = v9620;

    // 0x141fbf0d2: shr r12, 0x20
    r12 = t264;

    // 0x141fbf0d6: shr r12, cl
    r12 = t265;

    // 0x141fbf0d9: xor r12, r14
    r12 = t266;

    // 0x141fbf0dc: imul r12, r8
    r12 = t267;

    // 0x141fbf0e0: xor r12, rax
    r12 = t268;

    // 0x141fbf0f7: sete r8b
    r8 = t269;

    // 0x141fbf0fb: mov r13d, r8d
    r13 = t270;

    // 0x141fbf10f: mov r14, r11
    r14 = v9500;

    // 0x141fbf112: xor r14, r8
    r14 = t271;

    // 0x141fbf115: imul r14, r8
    r14 = t272;

    // 0x141fbf119: mov rcx, r14
    rcx = v9718;

    // 0x141fbf11c: shr rcx, 0x3c
    rcx = t273;

    // 0x141fbf120: mov r12, r14
    r12 = v9718;

    // 0x141fbf123: shr r12, 0x20
    r12 = t274;

    // 0x141fbf127: shr r12, cl
    r12 = t275;

    // 0x141fbf12a: xor r12, r14
    r12 = t276;

    // 0x141fbf12d: imul r12, r8
    r12 = t277;

    // 0x141fbf131: xor r12, rax
    r12 = t278;

    // 0x141fbf143: sete al
    rax = t279;

    // 0x141fbf14c: mov r8d, r13d
    r8 = t270;

    // 0x141fbf14f: and r8d, r10d
    r8 = t280;

    // 0x141fbf152: mov r10, r9
    r10 = v9069;

    // 0x141fbf155: mov r11, qword ptr [r9 + 0x1a0]
    r11 = v8144;

    // 0x141fbf166: mov r13, r11
    r13 = v9803;

    // 0x141fbf170: mov rcx, r13
    rcx = v9816;

    // 0x141fbf177: mov r14, r13
    r14 = v9816;

    // 0x141fbf181: mov ecx, eax
    rcx = t281;

    // 0x141fbf188: mov r8, rcx
    r8 = v9855;

    // 0x141fbf1a3: mov r13, r11
    r13 = v9803;

    // 0x141fbf1ad: mov rcx, r13
    rcx = v9897;

    // 0x141fbf1b4: mov rdx, r13
    rdx = v9897;

    // 0x141fbf1ea: mov r12, r11
    r12 = v9803;

    // 0x141fbf1f4: mov rcx, r12
    rcx = v9981;

    // 0x141fbf1fb: mov r13, r12
    r13 = v9981;

    // 0x141fbf215: mov rsi, rdx
    rsi = v9933;

    // 0x141fbf23d: mov rax, r11
    rax = v9803;

    // 0x141fbf247: mov rcx, rax
    rcx = v10089;

    // 0x141fbf24e: mov r13, rax
    r13 = v10089;

    // 0x141fbf284: mov rcx, rax
    rcx = v10166;

    // 0x141fbf28e: mov rax, qword ptr [rbp - 0x40]
    rax = v8913;

    // 0x141fbf292: or rax, qword ptr [rbp - 0x20]
    rax = t282;

    // 0x141fbf296: or rdi, rax
    rdi = t283;

    // 0x141fbf2a0: or r8, rax
    r8 = v10202;

    // 0x141fbf2a7: or rdi, qword ptr [rbp - 0x58]
    rdi = t284;

    // 0x141fbf2ab: or rdi, r8
    rdi = v10233;

    // 0x141fbf2ae: mov rax, qword ptr [rbp - 0x50]
    rax = v9469;

    // 0x141fbf2b2: or rax, rcx
    rax = v10247;

    // 0x141fbf2b5: or rax, rdi
    rax = t285;

    // 0x141fbf2c2: imul rcx, rax
    rcx = t286;

    // 0x141fbf2d0: add rax, rcx
    rax = t287;

    // 0x141fbf2d3: mov rbx, rax
    rbx = v10271;

    // 0x141fbf2e0: mov r13, qword ptr [rbp - 0x28]
    r13 = v8467;

    // 0x141fbf2e7: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v8480;

    // 0x141fbf2fe: mov r9, qword ptr [rbp - 0xb0]
    r9 = v8607;

    // 0x141fbf309: mov rdi, qword ptr [rbp - 0x110]
    rdi = v8465;

    // 0x141fbf313: add rax, rcx
    rax = v10320;

    // 0x141fbf323: mov r12, r10
    r12 = v9801;

    // 0x141fbf326: mov r8, qword ptr [r10 + 0x120]
    r8 = v7744;

    // 0x141fbf33e: mov rdx, r8
    rdx = v10347;

    // 0x141fbf341: imul rdx, rsi
    rdx = t288;

    // 0x141fbf345: add rdx, rbp
    rdx = t289;

    // 0x141fbf348: add rdx, -0x120
    rdx = t290;

    // 0x141fbf34f: sub rdx, rcx
    rdx = t291;

    // 0x141fbf35c: add rsi, rdx
    rsi = t292;

    // 0x141fbf369: imul rdx, r8
    rdx = t293;

    // 0x141fbf378: mov r10, r9
    r10 = v10312;

    // 0x141fbf37b: add rcx, rdx
    rcx = t294;

    // 0x141fbf37e: add rcx, rsi
    rcx = v10425;

    // 0x141fbf38e: mov r9, qword ptr [r12 + 0xa8]
    r9 = v7709;

    // 0x141fbf396: mov r8, r12
    r8 = v10345;

    // 0x141fbf3a3: mov rdx, r9
    rdx = v10450;

    // 0x141fbf3a6: mov r14, r9
    r14 = v10450;

    // 0x141fbf3e7: add rsi, r9
    rsi = v10530;

    // 0x141fbf41f: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v8895;

    // 0x141fbf426: or rdi, qword ptr [rbp - 0x10]
    rdi = t295;

    // 0x141fbf42a: mov rdi, qword ptr [r8]
    rdi = v7657;

    // 0x141fbf431: mov rdi, qword ptr [r8 + 8]
    rdi = v7670;

    // 0x141fbf43c: mov rdi, qword ptr [r8 + 0xe8]
    rdi = v7005;

    // 0x141fbf44a: mov rdi, qword ptr [r8 + 0xf0]
    rdi = v7170;

    // 0x141fbf458: mov rdi, qword ptr [r8 + 0x170]
    rdi = v7980;

    // 0x141fbf466: mov rdi, qword ptr [r8 + 0x198]
    rdi = v8117;

    // 0x141fbf47e: mov rdi, qword ptr [rbp - 0x98]
    rdi = v8632;

    // 0x141fbf4a5: sete dl
    rdx = t296;

    // 0x141fbf4a8: mov rax, qword ptr [rbp - 0x48]
    rax = v9008;

    // 0x141fbf4ac: and eax, edx
    rax = t297;

    // 0x141fbf4ae: mov rdx, rax
    rdx = v10730;

    // 0x141fbf4b1: mov r8, rax
    r8 = v10730;

    // 0x141fbf4b8: mov rax, qword ptr [rbp - 0x18]
    rax = v9500;

    // 0x141fbf4bc: imul rdx, rax
    rdx = t298;

    // 0x141fbf4d1: imul r12, rdx
    r12 = t299;

    // 0x141fbf4d5: mov rdx, r12
    rdx = v10771;

    // 0x141fbf4d8: sub rdx, rax
    rdx = t300;

    // 0x141fbf4e5: add rdx, qword ptr [rax + rcx]
    rdx = v10777;

    // 0x141fbf4fa: mov r9, r11
    r9 = v9803;

    // 0x141fbf504: mov rcx, r9
    rcx = v10817;

    // 0x141fbf50b: mov rdx, r9
    rdx = v10817;

    // 0x141fbf534: mov rsi, r11
    rsi = v9803;

    // 0x141fbf537: mov r10, r11
    r10 = v9803;

    // 0x141fbf541: mov rcx, rsi
    rcx = v10883;

    // 0x141fbf548: mov r11, rsi
    r11 = v10883;

    // 0x141fbf55c: mov rax, r10
    rax = v10874;

    // 0x141fbf566: mov rcx, rax
    rcx = v10923;

    // 0x141fbf56d: mov r13, rax
    r13 = v10923;

    // 0x141fbf5cb: mov rdi, r10
    rdi = v10874;

    // 0x141fbf5d5: mov rcx, rdi
    rcx = v11059;

    // 0x141fbf5dc: mov r9, rdi
    r9 = v11059;

    // 0x141fbf616: mov rdi, r10
    rdi = v10874;

    // 0x141fbf620: mov rcx, rdi
    rcx = v11145;

    // 0x141fbf627: mov r9, rdi
    r9 = v11145;

    // 0x141fbf664: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8706;

    // 0x141fbf668: xor rdi, rdx
    rdi = t301;

    // 0x141fbf66b: imul rdi, rdx
    rdi = t302;

    // 0x141fbf66f: mov rcx, rdi
    rcx = v11240;

    // 0x141fbf672: shr rcx, 0x3c
    rcx = t303;

    // 0x141fbf676: mov r14, rdi
    r14 = v11240;

    // 0x141fbf679: shr r14, 0x20
    r14 = t304;

    // 0x141fbf67d: shr r14, cl
    r14 = t305;

    // 0x141fbf680: xor r14, rdi
    r14 = t306;

    // 0x141fbf683: imul r14, rdx
    r14 = t307;

    // 0x141fbf687: xor r14, qword ptr [rbp - 0x80]
    r14 = t308;

    // 0x141fbf695: mov rcx, r14
    rcx = v11280;

    // 0x141fbf698: sub rcx, rax
    rcx = v11309;

    // 0x141fbf6a5: add r9, rcx
    r9 = t309;

    // 0x141fbf6a8: imul r9, r8
    r9 = t310;

    // 0x141fbf6b6: mov rsi, qword ptr [rbp - 0x70]
    rsi = v9029;

    // 0x141fbf6ba: xor rsi, rdx
    rsi = t311;

    // 0x141fbf6bd: imul rsi, rdx
    rsi = t312;

    // 0x141fbf6c1: mov rcx, rsi
    rcx = v11344;

    // 0x141fbf6c4: shr rcx, 0x3c
    rcx = t313;

    // 0x141fbf6c8: mov rdi, rsi
    rdi = v11344;

    // 0x141fbf6cb: shr rdi, 0x20
    rdi = t314;

    // 0x141fbf6cf: shr rdi, cl
    rdi = t315;

    // 0x141fbf6d2: add r9, rax
    r9 = v11329;

    // 0x141fbf6d5: xor rdi, rsi
    rdi = t316;

    // 0x141fbf6d8: imul rdi, rdx
    rdi = t317;

    // 0x141fbf6dc: xor rdi, r15
    rdi = t318;

    // 0x141fbf6ed: sub rsi, r9
    rsi = t319;

    // 0x141fbf6f0: imul rsi, qword ptr [rbp - 0x58]
    rsi = v11412;

    // 0x141fbf6f5: mov rcx, rdi
    rcx = v11392;

    // 0x141fbf6f8: sub rcx, r9
    rcx = t320;

    // 0x141fbf6fb: sub rcx, rsi
    rcx = t321;

    // 0x141fbf708: add rdi, rcx
    rdi = t322;

    // 0x141fbf70b: imul rdi, qword ptr [rbp - 0x50]
    rdi = t323;

    // 0x141fbf710: lea r11, [rsi + rdi]
    r11 = t324;

    // 0x141fbf71e: sub r8, r11
    r8 = t325;

    // 0x141fbf721: sub r8, r9
    r8 = t326;

    // 0x141fbf72e: imul r13, qword ptr [rbp - 0x128]
    r13 = t327;

    // 0x141fbf736: mov r10, qword ptr [rbp - 0x18]
    r10 = v9500;

    // 0x141fbf73a: add r13, r10
    r13 = t328;

    // 0x141fbf747: xor r10, rax
    r10 = t329;

    // 0x141fbf74a: imul r10, rax
    r10 = t330;

    // 0x141fbf74e: mov rcx, r10
    rcx = v11501;

    // 0x141fbf751: shr rcx, 0x3c
    rcx = t331;

    // 0x141fbf755: mov rdx, r10
    rdx = v11501;

    // 0x141fbf758: shr rdx, 0x20
    rdx = t332;

    // 0x141fbf75c: shr rdx, cl
    rdx = t333;

    // 0x141fbf75f: xor rdx, r10
    rdx = t334;

    // 0x141fbf762: imul rdx, rax
    rdx = t335;

    // 0x141fbf766: xor rdx, qword ptr [rbp - 0x78]
    rdx = t336;

    // 0x141fbf773: mov rax, rdx
    rax = v11541;

    // 0x141fbf776: sub rax, r9
    rax = t337;

    // 0x141fbf779: sub rax, rsi
    rax = t338;

    // 0x141fbf77c: sub rax, rdi
    rax = t339;

    // 0x141fbf77f: sub rax, r8
    rax = v11581;

    // 0x141fbf78c: add rdx, rax
    rdx = t340;

    // 0x141fbf799: mov r10, qword ptr [rbp - 0x108]
    r10 = v10874;

    // 0x141fbf7a7: mov rcx, r10
    rcx = v11618;

    // 0x141fbf7ae: mov r15, r10
    r15 = v11618;

    // 0x141fbf7c3: mov rax, r15
    rax = v11658;

    // 0x141fbf7c6: sub rax, r9
    rax = t341;

    // 0x141fbf7c9: sub rax, rsi
    rax = t342;

    // 0x141fbf7cc: sub rax, rdi
    rax = t343;

    // 0x141fbf7d7: sub rax, r8
    rax = v11683;

    // 0x141fbf7da: sub rax, rdx
    rax = v11695;

    // 0x141fbf7e7: add rcx, rax
    rcx = t344;

    // 0x141fbf7ea: add r9, qword ptr [rbp - 0x10]
    r9 = t345;

    // 0x141fbf7ee: add r9, r11
    r9 = t346;

    // 0x141fbf7f1: add r9, r8
    r9 = v11729;

    // 0x141fbf7f4: add r9, rdx
    r9 = v11737;

    // 0x141fbf7f7: mov r8, qword ptr [rbp - 0x100]
    r8 = v10166;

    // 0x141fbf80c: add r9, rax
    r9 = t347;

    // 0x141fbf80f: add r9, rcx
    r9 = v11761;

    // 0x141fbf812: mov r10, r9
    r10 = v11769;

    // 0x141fbf819: mov rax, qword ptr [rbp - 0x28]
    rax = v8467;

    // 0x141fbf825: mov r11, qword ptr [rbp - 0x138]
    r11 = v10697;

    // 0x141fbf82c: mov rdx, r11
    rdx = v11809;

    // 0x141fbf832: mov rdi, qword ptr [rbp - 0x140]
    rdi = v10628;

    // 0x141fbf839: sub rdi, rdx
    rdi = v11820;

    // 0x141fbf84e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v9469;

    // 0x141fbf852: or rcx, rsi
    rcx = v11857;

    // 0x141fbf855: mov r9, qword ptr [rbp - 0x20]
    r9 = v10215;

    // 0x141fbf859: or rcx, r9
    rcx = v11859;

    // 0x141fbf85c: or rcx, r8
    rcx = v11868;

    // 0x141fbf85f: imul rcx, rdi
    rcx = t348;

    // 0x141fbf863: add rcx, rdx
    rcx = v11882;

    // 0x141fbf866: or rsi, qword ptr [rbp - 0x58]
    rsi = t349;

    // 0x141fbf86e: mov rdx, qword ptr [rbp - 0x130]
    rdx = v10787;

    // 0x141fbf875: imul rdx, rsi
    rdx = t350;

    // 0x141fbf879: add r13, rdx
    r13 = t351;

    // 0x141fbf87c: sub r12, rdx
    r12 = t352;

    // 0x141fbf87f: or r9, r8
    r9 = v11753;

    // 0x141fbf886: add r12, r13
    r12 = v11918;

    // 0x141fbf889: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9387;

    // 0x141fbf890: or rdx, qword ptr [rbp - 0x90]
    rdx = t353;

    // 0x141fbf897: or rdx, qword ptr [rbp - 0xa0]
    rdx = t354;

    // 0x141fbf89e: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v10452;

    // 0x141fbf8b0: mov r12, rdx
    r12 = v11969;

    // 0x141fbf8b3: setne cl
    rcx = t355;

    // 0x141fbf8cb: or cl, bl
    rcx = t355;

    // 0x141fbf8cd: and al, cl
    rax = t356;

    // 0x141fbf8cf: movzx eax, al
    rax = t357;

    // 0x141fbf8d2: or rax, r9
    rax = v12037;

    // 0x141fbf8e0: imul rdx, rax
    rdx = t358;

    // 0x141fbf8e4: add rdx, qword ptr [rbp - 0x60]
    rdx = t359;

    // 0x141fbf8f0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10730;

    // 0x141fbf8f4: mov rdx, qword ptr [rbp - 0x150]
    rdx = v10641;

    // 0x141fbf8fb: imul rcx, rdx
    rcx = t360;

    // 0x141fbf909: imul rax, rcx
    rax = t361;

    // 0x141fbf90d: add rax, rdx
    rax = t362;

    // 0x141fbf910: mov rdi, r11
    rdi = v11809;

    // 0x141fbf922: mov r13, r11
    r13 = v11809;

    // 0x141fbf92f: and r10, r11
    r10 = v12135;

    // 0x141fbf93d: mov rdi, r13
    rdi = v12133;

    // 0x141fbf946: mov r10, rdi
    r10 = v12171;

    // 0x141fbf956: imul rdi, rcx
    rdi = t363;

    // 0x141fbf95a: mov rcx, rdi
    rcx = v12198;

    // 0x141fbf95d: sub rcx, rdx
    rcx = t364;

    // 0x141fbf967: add rsi, r10
    rsi = v12186;

    // 0x141fbf96a: add rsi, rcx
    rsi = v12204;

    // 0x141fbf96d: imul rsi, qword ptr [rbp - 0x18]
    rsi = t365;

    // 0x141fbf972: add rax, rsi
    rax = t366;

    // 0x141fbf975: sub rdi, rsi
    rdi = t367;

    // 0x141fbf97c: add rdi, rax
    rdi = v12247;

    // 0x141fbf987: mov r9, r12
    r9 = v12004;

    // 0x141fbf9a6: mov rax, qword ptr [rbp - 0x10]
    rax = v10615;

    // 0x141fbf9aa: add r8, rax
    r8 = t368;

    // 0x141fbf9ad: add r8, qword ptr [rbp - 0x148]
    r8 = t369;

    // 0x141fbf9be: add r12, rax
    r12 = t370;

    // 0x141fbf9c1: add r12, r14
    r12 = t371;

    // 0x141fbf9ce: mov rax, qword ptr [rbp - 0x28]
    rax = v8467;

    // 0x141fbf9ed: lea r14d, [r11 + r8]
    r14 = t372;

    // 0x141fbf9fe: shr r8, 0x20
    r8 = t373;

    // 0x141fbfa09: add r8d, esi
    r8 = t374;

    // 0x141fbfa16: lea eax, [r12 + r11]
    rax = t375;

    // 0x141fbfa1a: sub eax, r14d
    rax = t375;

    // 0x141fbfa1d: mov r10, qword ptr [rbp - 0x48]
    r10 = v10730;

    // 0x141fbfa21: imul eax, r10d
    rax = t376;

    // 0x141fbfa2b: shr r12, 0x20
    r12 = t377;

    // 0x141fbfa2f: add r12d, esi
    r12 = t378;

    // 0x141fbfa32: sub r12d, r8d
    r12 = t378;

    // 0x141fbfa35: imul r12d, r10d
    r12 = t379;

    // 0x141fbfa52: add rax, r13
    rax = v12505;

    // 0x141fbfa55: imul rax, r10
    rax = t380;

    // 0x141fbfa5d: mov rsi, qword ptr [rbp - 0x160]
    rsi = v10654;

    // 0x141fbfa84: add rcx, rsi
    rcx = v12530;

    // 0x141fbfa87: sub rdx, rsi
    rdx = v12346;

    // 0x141fbfa97: add r10, rax
    r10 = v12566;

    // 0x141fbfa9a: imul r10, qword ptr [rbp - 0x18]
    r10 = t381;

    // 0x141fbfa9f: add rcx, r10
    rcx = v12582;

    // 0x141fbfaa2: sub rax, r10
    rax = t382;

    // 0x141fbfaaa: add rax, rcx
    rax = v12586;

    // 0x141fbfac1: imul rax, qword ptr [rbp - 0xb8]
    rax = t383;

    // 0x141fbfac9: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v12039;

    // 0x141fbfad0: imul rax, rdx
    rax = t384;

    // 0x141fbfad4: add rax, qword ptr [rbp - 0x170]
    rax = t385;

    // 0x141fbfae2: mov rax, qword ptr [rbp - 0x168]
    rax = v10557;

    // 0x141fbfaf0: mov rax, qword ptr [rbp - 0xa8]
    rax = v10667;

    // 0x141fbfaf7: mov rcx, qword ptr [rbp - 0x98]
    rcx = v10712;

    // 0x141fbfafe: sub rax, rcx
    rax = v12676;

    // 0x141fbfb01: imul rax, rdx
    rax = t386;

    // 0x141fbfb05: add rax, rcx
    rax = v12688;

    // 0x141fbfb0f: mov eax, dword ptr [rbp - 0xe4]
    rax = t387;

    // 0x141fbfb15: and eax, dword ptr [rbp - 0x30]
    rax = t388;

    // 0x141fbfb18: mov esi, dword ptr [rbp - 0xe8]
    rsi = t389;

    // 0x141fbfb1e: and esi, dword ptr [rbp - 0xec]
    rsi = t390;

    // 0x141fbfb24: and esi, eax
    rsi = t391;

    // 0x141fbfb26: mov edi, esi
    rdi = t391;

    // 0x141fbfb32: mov r10, qword ptr [rbp - 0x10]
    r10 = v10615;

    // 0x141fbfb36: add rcx, r10
    rcx = t392;

    // 0x141fbfb39: add rcx, qword ptr [rbp - 0x80]
    rcx = t393;

    // 0x141fbfb3d: mov edx, dword ptr [rbp - 0xdc]
    rdx = t394;

    // 0x141fbfb43: and edx, dword ptr [rbp - 0xd8]
    rdx = t395;

    // 0x141fbfb4c: mov ebx, dword ptr [rbp - 0xe0]
    rbx = t396;

    // 0x141fbfb76: add rdx, r10
    rdx = t397;

    // 0x141fbfb79: add rdx, r15
    rdx = t398;

    // 0x141fbfb7c: mov r9, r11
    r9 = v12375;

    // 0x141fbfb83: lea eax, [rcx + r11]
    rax = t399;

    // 0x141fbfb87: sub eax, r14d
    rax = t399;

    // 0x141fbfb8a: mov esi, dword ptr [rbp - 0x88]
    rsi = t376;

    // 0x141fbfb90: sub eax, esi
    rax = t400;

    // 0x141fbfb92: mov r11, qword ptr [rbp - 0xb0]
    r11 = v10680;

    // 0x141fbfba0: sub r10d, esi
    r10 = t401;

    // 0x141fbfba3: lea r15d, [rdx + r9]
    r15 = t402;

    // 0x141fbfba7: sub r15d, r14d
    r15 = t402;

    // 0x141fbfbaa: sub r15d, esi
    r15 = t403;

    // 0x141fbfbad: mov r9, qword ptr [rbp - 0xa0]
    r9 = v12355;

    // 0x141fbfbbe: add r14d, esi
    r14 = t404;

    // 0x141fbfbc1: mov esi, edi
    rsi = t391;

    // 0x141fbfbc3: imul eax, edi
    rax = t405;

    // 0x141fbfbc6: sub r10d, eax
    r10 = t406;

    // 0x141fbfbc9: sub r15d, eax
    r15 = t407;

    // 0x141fbfbcc: add r14d, eax
    r14 = t408;

    // 0x141fbfbd3: sub r15d, r10d
    r15 = t407;

    // 0x141fbfbd6: add r14d, r10d
    r14 = t408;

    // 0x141fbfbe0: add r14d, r15d
    r14 = t408;

    // 0x141fbfbe3: mov r15, qword ptr [rbp - 0xf8]
    r15 = v10452;

    // 0x141fbfbf1: shr rcx, 0x20
    rcx = t409;

    // 0x141fbfbfc: add ecx, r10d
    rcx = t410;

    // 0x141fbfbff: sub ecx, r8d
    rcx = t410;

    // 0x141fbfc02: sub ecx, r12d
    rcx = t411;

    // 0x141fbfc05: imul ecx, esi
    rcx = t412;

    // 0x141fbfc0f: shr rdx, 0x20
    rdx = t413;

    // 0x141fbfc13: add edx, r10d
    rdx = t414;

    // 0x141fbfc19: sub r11d, r12d
    r11 = t415;

    // 0x141fbfc1c: sub r11d, ecx
    r11 = t416;

    // 0x141fbfc23: sub edx, r8d
    rdx = t414;

    // 0x141fbfc26: sub edx, r12d
    rdx = t417;

    // 0x141fbfc29: sub edx, ecx
    rdx = t418;

    // 0x141fbfc2b: sub edx, r11d
    rdx = t418;

    // 0x141fbfc35: add r8d, r12d
    r8 = t419;

    // 0x141fbfc38: add r8d, ecx
    r8 = t420;

    // 0x141fbfc3b: add r8d, r11d
    r8 = t420;

    // 0x141fbfc3e: lea eax, [rdx + r8]
    rax = t420;

    // 0x141fbfc42: add eax, 0x9e481d1a
    rax = t421;

    // 0x141fbfc47: mov r12, r15
    r12 = v13014;

    // 0x141fbfc51: mov rdx, qword ptr [rbp - 0x108]
    rdx = v10874;

    // 0x141fbfc58: mov rax, qword ptr [rbp - 0x60]
    rax = v12375;

    // 0x141fbfc70: mov r9, qword ptr [rbp - 0x110]
    r9 = v8465;

    // 0x141fbfc77: mov rsi, qword ptr [rbp - 0x10]
    rsi = v10615;

    // 0x141fbfc85: add rcx, rsi
    rcx = t422;

    // 0x141fbfc88: add rcx, r9
    rcx = t423;

    // 0x141fbfc8b: mov rax, rdx
    rax = v13216;

    // 0x141fbfc92: sub eax, ecx
    rax = t424;

    // 0x141fbfc97: add eax, ecx
    rax = t425;

    // 0x141fbfcaa: add rax, rsi
    rax = t426;

    // 0x141fbfcad: add rax, qword ptr [rbp - 0x78]
    rax = t427;

    // 0x141fbfcb1: shr rcx, 0x20
    rcx = t428;

    // 0x141fbfcb5: mov edx, eax
    rdx = t429;

    // 0x141fbfcb7: sub edx, ecx
    rdx = t430;

    // 0x141fbfcbc: add edx, ecx
    rdx = t431;

    // 0x141fbfcc5: shr rax, 0x20
    rax = t432;

    // 0x141fbfcdf: mov r10, qword ptr [rbp - 0x68]
    r10 = v12515;

    // 0x141fbfce3: sub r13, r10
    r13 = t433;

    // 0x141fbfcf0: add rcx, r13
    rcx = t434;

    // 0x141fbfcf3: imul rcx, qword ptr [rbp - 0x58]
    rcx = v13404;

    // 0x141fbfcf8: sub r13, rcx
    r13 = t435;

    // 0x141fbfd05: add rdx, r13
    rdx = t436;

    // 0x141fbfd08: imul rdx, qword ptr [rbp - 0x50]
    rdx = t437;

    // 0x141fbfd0d: sub r13, rdx
    r13 = t438;

    // 0x141fbfd1a: add rsi, r13
    rsi = t439;

    // 0x141fbfd22: sub r13, rsi
    r13 = v13438;

    // 0x141fbfd2f: add rdi, r13
    rdi = t440;

    // 0x141fbfd32: add rdi, 0x8d813
    rdi = t441;

    // 0x141fbfd41: sub r13, rdi
    r13 = v13460;

    // 0x141fbfd4e: add r8, r13
    r8 = t442;

    // 0x141fbfd59: add rax, r9
    rax = v13255;

    // 0x141fbfd5c: add rax, r10
    rax = t443;

    // 0x141fbfd5f: add rax, rcx
    rax = t444;

    // 0x141fbfd62: add rax, rdx
    rax = t445;

    // 0x141fbfd65: add rax, rsi
    rax = v13536;

    // 0x141fbfd68: add rax, rdi
    rax = v13544;

    // 0x141fbfd6b: add rax, r8
    rax = v13552;

    // 0x141fbfd78: add rcx, rax
    rcx = t446;

    // 0x141fbfd7b: add rcx, qword ptr [rbp - 0x70]
    rcx = t447;

    // 0x141fbfd86: pop rbp
    rbp = v8438;

    // 0x140494924: mov rsp, r12
    rsp = v13207;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11886;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11945;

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
    rsi = v7696;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12267;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12606;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12644;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v12663;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7355;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12692;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13618;

    // 0x14014ff7b: mov rax, rcx
    rax = v13612;

    // 0x14014ff88: mov r10, rsi
    r10 = v13746;

    // 0x14014ff8b: imul r10, r8
    r10 = t448;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13754;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t449;

    // 0x14014ff96: mov rcx, r10
    rcx = v13754;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t450;

    // 0x14014ff9d: shr rbx, cl
    rbx = t451;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13668;

    // 0x14014ffa3: xor rbx, r10
    rbx = t452;

    // 0x14014ffa6: imul rbx, r8
    rbx = t453;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t454;

    // 0x14014ffad: shl rax, 0x30
    rax = t455;

    // 0x14014ffb1: or rax, r9
    rax = t456;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t457;

    // 0x14014ffc9: neg rcx
    rcx = t458;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t459;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t460;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t461;

    // 0x14014fff8: imul rdx, rbx
    rdx = t462;

    // 0x140150003: sub r9, rdx
    r9 = t463;

    // 0x140150006: mov rdx, rax
    rdx = v13810;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t464;
    *(uint8_t*)0x7fff001fee4e = t465;
    *(uint8_t*)0x7fff001fee4d = t466;
    *(uint8_t*)0x7fff001fee4c = t467;
    *(uint8_t*)0x7fff001fee4b = t468;
    *(uint8_t*)0x7fff001fee4a = t469;
    *(uint8_t*)0x7fff001fee49 = t470;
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
    *(uint8_t*)0x7fff001fee77 = t471;
    *(uint8_t*)0x7fff001fee76 = t472;
    *(uint8_t*)0x7fff001fee75 = t473;
    *(uint8_t*)0x7fff001fee74 = t474;
    *(uint8_t*)0x7fff001fee73 = t475;
    *(uint8_t*)0x7fff001fee72 = t476;
    *(uint8_t*)0x7fff001fee71 = t477;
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
    *(uint8_t*)0x7fff001fee97 = t478;
    *(uint8_t*)0x7fff001fee96 = t479;
    *(uint8_t*)0x7fff001fee95 = t480;
    *(uint8_t*)0x7fff001fee94 = t481;
    *(uint8_t*)0x7fff001fee93 = t482;
    *(uint8_t*)0x7fff001fee92 = t483;
    *(uint8_t*)0x7fff001fee91 = t484;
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
    *(uint8_t*)0x7fff001feecf = t485;
    *(uint8_t*)0x7fff001feece = t486;
    *(uint8_t*)0x7fff001feecd = t487;
    *(uint8_t*)0x7fff001feecc = t488;
    *(uint8_t*)0x7fff001feecb = t489;
    *(uint8_t*)0x7fff001feeca = t490;
    *(uint8_t*)0x7fff001feec9 = t491;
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
    *(uint8_t*)0x7fff001fee27 = t492;
    *(uint8_t*)0x7fff001fee26 = t493;
    *(uint8_t*)0x7fff001fee25 = t494;
    *(uint8_t*)0x7fff001fee24 = t495;
    *(uint8_t*)0x7fff001fee23 = t496;
    *(uint8_t*)0x7fff001fee22 = t497;
    *(uint8_t*)0x7fff001fee21 = t498;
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
    *(uint8_t*)0x7fff001fef2f = t499;
    *(uint8_t*)0x7fff001fef2e = t500;
    *(uint8_t*)0x7fff001fef2d = t501;
    *(uint8_t*)0x7fff001fef2c = t502;
    *(uint8_t*)0x7fff001fef2b = t503;
    *(uint8_t*)0x7fff001fef2a = t504;
    *(uint8_t*)0x7fff001fef29 = t505;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t506;
    *(uint8_t*)0x7fff001fef3e = t507;
    *(uint8_t*)0x7fff001fef3d = t508;
    *(uint8_t*)0x7fff001fef3c = t509;
    *(uint8_t*)0x7fff001fef3b = t510;
    *(uint8_t*)0x7fff001fef3a = t511;
    *(uint8_t*)0x7fff001fef39 = t512;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t513;
    *(uint8_t*)0x7fff001fef46 = t514;
    *(uint8_t*)0x7fff001fef45 = t515;
    *(uint8_t*)0x7fff001fef44 = t516;
    *(uint8_t*)0x7fff001fef43 = t517;
    *(uint8_t*)0x7fff001fef42 = t518;
    *(uint8_t*)0x7fff001fef41 = t519;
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
    *(uint8_t*)0x7fff001fef67 = t520;
    *(uint8_t*)0x7fff001fef66 = t521;
    *(uint8_t*)0x7fff001fef65 = t522;
    *(uint8_t*)0x7fff001fef64 = t523;
    *(uint8_t*)0x7fff001fef63 = t524;
    *(uint8_t*)0x7fff001fef62 = t525;
    *(uint8_t*)0x7fff001fef61 = t526;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t527;
    *(uint8_t*)0x7fff001fef96 = t528;
    *(uint8_t*)0x7fff001fef95 = t529;
    *(uint8_t*)0x7fff001fef94 = t530;
    *(uint8_t*)0x7fff001fef93 = t531;
    *(uint8_t*)0x7fff001fef92 = t532;
    *(uint8_t*)0x7fff001fef91 = t533;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t534;
    *(uint8_t*)0x7fff001fef9e = t535;
    *(uint8_t*)0x7fff001fef9d = t536;
    *(uint8_t*)0x7fff001fef9c = t537;
    *(uint8_t*)0x7fff001fef9b = t538;
    *(uint8_t*)0x7fff001fef9a = t539;
    *(uint8_t*)0x7fff001fef99 = t540;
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
    *(uint8_t*)0x7fff001fefb7 = t541;
    *(uint8_t*)0x7fff001fefb6 = t542;
    *(uint8_t*)0x7fff001fefb5 = t543;
    *(uint8_t*)0x7fff001fefb4 = t544;
    *(uint8_t*)0x7fff001fefb3 = t545;
    *(uint8_t*)0x7fff001fefb2 = t546;
    *(uint8_t*)0x7fff001fefb1 = t547;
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

    // 0x14048c2d6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142729c0d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142729c1e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1420f827d: push rbp
    *(uint8_t*)0x7fff001fee37 = t520;
    *(uint8_t*)0x7fff001fee36 = t521;
    *(uint8_t*)0x7fff001fee35 = t522;
    *(uint8_t*)0x7fff001fee34 = t523;
    *(uint8_t*)0x7fff001fee33 = t524;
    *(uint8_t*)0x7fff001fee32 = t525;
    *(uint8_t*)0x7fff001fee31 = t526;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1420f8295: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x1420f82b0: cmp r9, rax
    *(bytes<0>*)<sym> = 0x5752ebffdbe06eeb;

    // 0x1420f82b7: mov qword ptr [rbp - 0x148], rsi
    *(uint64_t*)0x7fff001fece8 = v2826;

    // 0x1420f82ca: cmp r9, rax
    *(bytes<0>*)<sym> = 0x5752ebffdbe06eec;

    // 0x1420f82cd: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x1420f82d5: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2867;

    // 0x1420f8337: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2880;

    // 0x1420f833e: cmp bx, 1
    *(bytes<0>*)<sym> = 0xffff;

    // 0x1420f834c: cmp r11w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420f847e: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3423;

    // 0x1420f84d5: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x805d08a6a62e5cf9;

    // 0x1420f84dc: mov qword ptr [rbp - 0x128], r9
    *(uint64_t*)0x7fff001fed08 = v3529;

    // 0x1420f84ef: cmp r10, r9
    *(bytes<0>*)<sym> = 0x805d08a6a62e5cfa;

    // 0x1420f8513: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t548;
    *(uint8_t*)0x7fff001fedae = t549;
    *(uint8_t*)0x7fff001fedad = t550;
    *(uint8_t*)0x7fff001fedac = t551;
    *(uint8_t*)0x7fff001fedab = t552;
    *(uint8_t*)0x7fff001fedaa = t553;
    *(uint8_t*)0x7fff001feda9 = t554;
    *(uint64_t*)0x7fff001feda8 = v3572;

    // 0x1420f8562: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3561;

    // 0x1420f8590: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3704;

    // 0x1420f85a7: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v3172;

    // 0x1420f85b1: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v3758;

    // 0x1420f85bc: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t555;
    *(uint8_t*)0x7fff001fede6 = t556;
    *(uint8_t*)0x7fff001fede5 = t557;
    *(uint8_t*)0x7fff001fede4 = t558;
    *(uint8_t*)0x7fff001fede3 = t559;
    *(uint8_t*)0x7fff001fede2 = t560;
    *(uint8_t*)0x7fff001fede1 = t561;
    *(uint64_t*)0x7fff001fede0 = v3771;

    // 0x1420f85c4: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t562;
    *(uint8_t*)0x7fff001fedd6 = t563;
    *(uint8_t*)0x7fff001fedd5 = t564;
    *(uint8_t*)0x7fff001fedd4 = t565;
    *(uint8_t*)0x7fff001fedd3 = t566;
    *(uint8_t*)0x7fff001fedd2 = t567;
    *(uint8_t*)0x7fff001fedd1 = t568;
    *(uint64_t*)0x7fff001fedd0 = v3784;

    // 0x1420f85cc: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t569;
    *(uint8_t*)0x7fff001fee26 = t570;
    *(uint8_t*)0x7fff001fee25 = t571;
    *(uint8_t*)0x7fff001fee24 = t572;
    *(uint8_t*)0x7fff001fee23 = t573;
    *(uint8_t*)0x7fff001fee22 = t574;
    *(uint8_t*)0x7fff001fee21 = t575;
    *(uint64_t*)0x7fff001fee20 = v3797;

    // 0x1420f85de: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t576;
    *(uint8_t*)0x7fff001fed36 = t577;
    *(uint8_t*)0x7fff001fed35 = t578;
    *(uint8_t*)0x7fff001fed34 = t579;
    *(uint8_t*)0x7fff001fed33 = t580;
    *(uint8_t*)0x7fff001fed32 = t581;
    *(uint8_t*)0x7fff001fed31 = t582;
    *(uint64_t*)0x7fff001fed30 = v3812;

    // 0x1420f85ec: mov qword ptr [rbp - 0x118], rdi
    *(uint64_t*)0x7fff001fed18 = v3825;

    // 0x1420f85fa: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t583;
    *(uint8_t*)0x7fff001fed16 = t584;
    *(uint8_t*)0x7fff001fed15 = t585;
    *(uint8_t*)0x7fff001fed14 = t586;
    *(uint8_t*)0x7fff001fed13 = t587;
    *(uint8_t*)0x7fff001fed12 = t588;
    *(uint8_t*)0x7fff001fed11 = t589;
    *(uint64_t*)0x7fff001fed10 = v3838;

    // 0x1420f8608: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t590;
    *(uint8_t*)0x7fff001fecf6 = t591;
    *(uint8_t*)0x7fff001fecf5 = t592;
    *(uint8_t*)0x7fff001fecf4 = t593;
    *(uint8_t*)0x7fff001fecf3 = t594;
    *(uint8_t*)0x7fff001fecf2 = t595;
    *(uint8_t*)0x7fff001fecf1 = t596;
    *(uint64_t*)0x7fff001fecf0 = v3851;

    // 0x1420f8613: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3864;

    // 0x1420f861e: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3877;

    // 0x1420f8625: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3890;

    // 0x1420f8630: mov qword ptr [rbp - 0xf8], r15
    *(uint64_t*)0x7fff001fed38 = v3913;

    // 0x1420f86df: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v4095;

    // 0x1420f8765: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t597;
    *(uint8_t*)0x7fff001fedee = t598;
    *(uint8_t*)0x7fff001feded = t599;
    *(uint8_t*)0x7fff001fedec = t600;
    *(uint8_t*)0x7fff001fedeb = t601;
    *(uint8_t*)0x7fff001fedea = t602;
    *(uint8_t*)0x7fff001fede9 = t603;
    *(uint64_t*)0x7fff001fede8 = v4129;

    // 0x1420f87a9: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v4338;

    // 0x1420f87b1: mov qword ptr [rbp - 0xe0], r10
    *(uint64_t*)0x7fff001fed50 = v4353;

    // 0x1420f87fd: cmp r11, rcx
    *(bytes<0>*)<sym> = t604;

    // 0x1420f882f: and edi, r8d
    *(bytes<0>*)<sym> = t605;

    // 0x1420f8832: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t606;
    *(uint8_t*)0x7fff001fed06 = t607;
    *(uint8_t*)0x7fff001fed05 = t608;
    *(uint8_t*)0x7fff001fed04 = t609;
    *(uint8_t*)0x7fff001fed03 = t610;
    *(uint8_t*)0x7fff001fed02 = t611;
    *(uint8_t*)0x7fff001fed01 = t612;
    *(uint64_t*)0x7fff001fed00 = v4506;

    // 0x1420f8885: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4613;

    // 0x1420f88ce: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v4700;

    // 0x1420f891a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420f8921: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v4804;

    // 0x1420f8936: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v4821;

    // 0x1420f8969: mov qword ptr [rbp - 0x110], r9
    *(uint64_t*)0x7fff001fed20 = v4890;

    // 0x1420f8a03: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v5067;

    // 0x1420f8a20: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v5107;

    // 0x1420f8a68: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v5194;

    // 0x1420f8ab0: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v5281;

    // 0x1420f8aec: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5359;

    // 0x1420f8afa: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t613;
    *(uint8_t*)0x7fff001fed46 = t614;
    *(uint8_t*)0x7fff001fed45 = t615;
    *(uint8_t*)0x7fff001fed44 = t616;
    *(uint8_t*)0x7fff001fed43 = t617;
    *(uint8_t*)0x7fff001fed42 = t618;
    *(uint8_t*)0x7fff001fed41 = t619;
    *(uint64_t*)0x7fff001fed40 = v5388;

    // 0x1420f8b23: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5447;

    // 0x1420f8b3b: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5472;

    // 0x1420f8c09: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v5705;

    // 0x1420f8c53: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb63001f8eb382163;

    // 0x1420f8c62: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5810;

    // 0x1420f8ca2: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5887;

    // 0x1420f8cea: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t620;
    *(uint8_t*)0x7fff001fedf6 = t621;
    *(uint8_t*)0x7fff001fedf5 = t622;
    *(uint8_t*)0x7fff001fedf4 = t623;
    *(uint8_t*)0x7fff001fedf3 = t624;
    *(uint8_t*)0x7fff001fedf2 = t625;
    *(uint8_t*)0x7fff001fedf1 = t626;
    *(uint64_t*)0x7fff001fedf0 = v6003;

    // 0x1420f8da6: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t627;
    *(uint8_t*)0x7fff001fede6 = t628;
    *(uint8_t*)0x7fff001fede5 = t629;
    *(uint8_t*)0x7fff001fede4 = t630;
    *(uint8_t*)0x7fff001fede3 = t631;
    *(uint8_t*)0x7fff001fede2 = t632;
    *(uint8_t*)0x7fff001fede1 = t633;
    *(uint64_t*)0x7fff001fede0 = v6233;

    // 0x1420f8e30: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v5836;

    // 0x1420f8e3b: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t634;
    *(uint8_t*)0x7fff001fedd6 = t635;
    *(uint8_t*)0x7fff001fedd5 = t636;
    *(uint8_t*)0x7fff001fedd4 = t637;
    *(uint8_t*)0x7fff001fedd3 = t638;
    *(uint8_t*)0x7fff001fedd2 = t639;
    *(uint8_t*)0x7fff001fedd1 = t640;
    *(uint64_t*)0x7fff001fedd0 = v6444;

    // 0x1420f8ea0: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t641;
    *(uint8_t*)0x7fff001fedee = t642;
    *(uint8_t*)0x7fff001feded = t643;
    *(uint8_t*)0x7fff001fedec = t644;
    *(uint8_t*)0x7fff001fedeb = t645;
    *(uint8_t*)0x7fff001fedea = t646;
    *(uint8_t*)0x7fff001fede9 = t647;
    *(uint64_t*)0x7fff001fede8 = v6584;

    // 0x1420f8ee5: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v6663;

    // 0x1420f8f05: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420f8f0e: cmp esi, r8d
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x1420f8f29: mov qword ptr [r9 + rsi], r8
    *(uint64_t*)0x7fff001fece0 = v6750;

    // 0x1420f8f5a: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420f8f74: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420f8f7e: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x1420f908b: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t648;
    *(uint8_t*)0x7fff001fedfe = t649;
    *(uint8_t*)0x7fff001fedfd = t650;
    *(uint8_t*)0x7fff001fedfc = t651;
    *(uint8_t*)0x7fff001fedfb = t652;
    *(uint8_t*)0x7fff001fedfa = t653;
    *(uint8_t*)0x7fff001fedf9 = t654;
    *(uint64_t*)0x7fff001fedf8 = v7194;

    // 0x1420f90e3: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7272;

    // 0x1420f90fd: movzx eax, dil
    *(bytes<0>*)<sym> = t655;
    *(bytes<0>*)<sym> = t656;

    // 0x1420f9177: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420f917d: cmp edi, esi
    *(bytes<0>*)<sym> = 0x82ce3ab;

    // 0x1420f91c0: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420f91cb: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420f91d8: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x78093b5;

    // 0x1420f91e6: mov qword ptr [rcx], r15
    *(uint8_t*)0x7fff001fee47 = t657;
    *(uint8_t*)0x7fff001fee46 = t658;
    *(uint8_t*)0x7fff001fee45 = t659;
    *(uint8_t*)0x7fff001fee44 = t660;
    *(uint8_t*)0x7fff001fee43 = t661;
    *(uint8_t*)0x7fff001fee42 = t662;
    *(uint8_t*)0x7fff001fee41 = t663;
    *(uint64_t*)0x7fff001fee40 = v7657;

    // 0x1420f91ed: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t664;
    *(uint8_t*)0x7fff001fee4e = t665;
    *(uint8_t*)0x7fff001fee4d = t666;
    *(uint8_t*)0x7fff001fee4c = t667;
    *(uint8_t*)0x7fff001fee4b = t668;
    *(uint8_t*)0x7fff001fee4a = t669;
    *(uint8_t*)0x7fff001fee49 = t670;
    *(uint64_t*)0x7fff001fee48 = v7670;

    // 0x1420f91f5: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t671;
    *(uint8_t*)0x7fff001fee76 = t672;
    *(uint8_t*)0x7fff001fee75 = t673;
    *(uint8_t*)0x7fff001fee74 = t674;
    *(uint8_t*)0x7fff001fee73 = t675;
    *(uint8_t*)0x7fff001fee72 = t676;
    *(uint8_t*)0x7fff001fee71 = t677;
    *(uint64_t*)0x7fff001fee70 = v7683;

    // 0x1420f91fd: mov qword ptr [rcx + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t678;
    *(uint8_t*)0x7fff001feece = t679;
    *(uint8_t*)0x7fff001feecd = t680;
    *(uint8_t*)0x7fff001feecc = t681;
    *(uint8_t*)0x7fff001feecb = t682;
    *(uint8_t*)0x7fff001feeca = t683;
    *(uint8_t*)0x7fff001feec9 = t684;
    *(uint64_t*)0x7fff001feec8 = v7696;

    // 0x1420f9208: mov qword ptr [rcx + 0xa8], rdx
    *(uint64_t*)0x7fff001feee8 = v7709;

    // 0x1420f920f: mov qword ptr [rcx + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t685;
    *(uint8_t*)0x7fff001fef2e = t686;
    *(uint8_t*)0x7fff001fef2d = t687;
    *(uint8_t*)0x7fff001fef2c = t688;
    *(uint8_t*)0x7fff001fef2b = t689;
    *(uint8_t*)0x7fff001fef2a = t690;
    *(uint8_t*)0x7fff001fef29 = t691;
    *(uint64_t*)0x7fff001fef28 = v7005;

    // 0x1420f9216: mov qword ptr [rcx + 0xf0], r9
    *(uint64_t*)0x7fff001fef30 = v7170;

    // 0x1420f9221: mov qword ptr [rcx + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t692;
    *(uint8_t*)0x7fff001fef66 = t693;
    *(uint8_t*)0x7fff001fef65 = t694;
    *(uint8_t*)0x7fff001fef64 = t695;
    *(uint8_t*)0x7fff001fef63 = t696;
    *(uint8_t*)0x7fff001fef62 = t697;
    *(uint8_t*)0x7fff001fef61 = t698;
    *(uint64_t*)0x7fff001fef60 = v7744;

    // 0x1420f922c: mov qword ptr [rcx + 0x128], rdx
    *(uint64_t*)0x7fff001fef68 = v7757;

    // 0x1420f9233: mov qword ptr [rcx + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = t699;
    *(uint8_t*)0x7fff001fef96 = t700;
    *(uint8_t*)0x7fff001fef95 = t701;
    *(uint8_t*)0x7fff001fef94 = t702;
    *(uint8_t*)0x7fff001fef93 = t703;
    *(uint8_t*)0x7fff001fef92 = t704;
    *(uint8_t*)0x7fff001fef91 = t705;
    *(uint64_t*)0x7fff001fef90 = v7355;

    // 0x1420f92d0: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t706;
    *(uint8_t*)0x7fff001fefb6 = t707;
    *(uint8_t*)0x7fff001fefb5 = t708;
    *(uint8_t*)0x7fff001fefb4 = t709;
    *(uint8_t*)0x7fff001fefb3 = t710;
    *(uint8_t*)0x7fff001fefb2 = t711;
    *(uint8_t*)0x7fff001fefb1 = t712;
    *(uint64_t*)0x7fff001fefb0 = v7980;

    // 0x1420f935b: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8117;

    // 0x1420f937e: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8144;

    // 0x1420f93b4: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8199;

    // 0x141fbed00: push rbp
    *(uint8_t*)0x7fff001fee37 = t713;
    *(uint8_t*)0x7fff001fee36 = t714;
    *(uint8_t*)0x7fff001fee35 = t715;
    *(uint8_t*)0x7fff001fee34 = t716;
    *(uint8_t*)0x7fff001fee33 = t717;
    *(uint8_t*)0x7fff001fee32 = t718;
    *(uint8_t*)0x7fff001fee31 = t719;
    *(uint64_t*)0x7fff001fee30 = v8438;

    // 0x141fbed32: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v8480;

    // 0x141fbed39: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v8465;

    // 0x141fbed5f: cmp r11, rax
    *(bytes<0>*)<sym> = 0xbd1614a1a3c7cce8;

    // 0x141fbed66: mov dword ptr [rbp - 0x2c], esi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x141fbed7d: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa031898f38d91e4;

    // 0x141fbed84: mov dword ptr [rbp - 0x30], edi
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x141fbed91: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa031898f38d91e3;

    // 0x141fbeda3: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v8607;

    // 0x141fbedb4: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v8632;

    // 0x141fbee2e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t720;
    *(uint8_t*)0x7fff001fee26 = t721;
    *(uint8_t*)0x7fff001fee25 = t722;
    *(uint8_t*)0x7fff001fee24 = t723;
    *(uint8_t*)0x7fff001fee23 = t724;
    *(uint8_t*)0x7fff001fee22 = t725;
    *(uint8_t*)0x7fff001fee21 = t726;
    *(uint64_t*)0x7fff001fee20 = v8775;

    // 0x141fbee35: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8793;

    // 0x141fbee43: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t727;
    *(uint8_t*)0x7fff001fedfe = t728;
    *(uint8_t*)0x7fff001fedfd = t729;
    *(uint8_t*)0x7fff001fedfc = t730;
    *(uint8_t*)0x7fff001fedfb = t731;
    *(uint8_t*)0x7fff001fedfa = t732;
    *(uint8_t*)0x7fff001fedf9 = t733;
    *(uint64_t*)0x7fff001fedf8 = v8706;

    // 0x141fbee6c: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t734;
    *(uint8_t*)0x7fff001fedb6 = t735;
    *(uint8_t*)0x7fff001fedb5 = t736;
    *(uint8_t*)0x7fff001fedb4 = t737;
    *(uint8_t*)0x7fff001fedb3 = t738;
    *(uint8_t*)0x7fff001fedb2 = t739;
    *(uint8_t*)0x7fff001fedb1 = t740;
    *(uint64_t*)0x7fff001fedb0 = v8744;

    // 0x141fbee7f: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t741;
    *(uint8_t*)0x7fff001fed8e = t742;
    *(uint8_t*)0x7fff001fed8d = t743;
    *(uint8_t*)0x7fff001fed8c = t744;
    *(uint8_t*)0x7fff001fed8b = t745;
    *(uint8_t*)0x7fff001fed8a = t746;
    *(uint8_t*)0x7fff001fed89 = t747;
    *(uint64_t*)0x7fff001fed88 = v8895;

    // 0x141fbee89: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v8913;

    // 0x141fbeeca: cmp r8, rcx
    *(bytes<0>*)<sym> = t748;

    // 0x141fbeed0: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v9008;

    // 0x141fbef41: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v8467;

    // 0x141fbef4c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9148;

    // 0x141fbef62: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t749;
    *(uint8_t*)0x7fff001fed96 = t750;
    *(uint8_t*)0x7fff001fed95 = t751;
    *(uint8_t*)0x7fff001fed94 = t752;
    *(uint8_t*)0x7fff001fed93 = t753;
    *(uint8_t*)0x7fff001fed92 = t754;
    *(uint8_t*)0x7fff001fed91 = t755;
    *(uint64_t*)0x7fff001fed90 = v9182;

    // 0x141fbef6c: mov r12d, ecx
    *(bytes<0>*)<sym> = t756;

    // 0x141fbef6f: mov dword ptr [rbp - 0xec], ecx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = t757;
    *(uint32_t*)0x7fff001fed44 = t756;

    // 0x141fbef7f: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t758;
    *(uint8_t*)0x7fff001fedc6 = t759;
    *(uint8_t*)0x7fff001fedc5 = t760;
    *(uint8_t*)0x7fff001fedc4 = t761;
    *(uint8_t*)0x7fff001fedc3 = t762;
    *(uint8_t*)0x7fff001fedc2 = t763;
    *(uint8_t*)0x7fff001fedc1 = t764;
    *(uint64_t*)0x7fff001fedc0 = v9029;

    // 0x141fbefa8: and edx, eax
    *(bytes<0>*)<sym> = t765;

    // 0x141fbefbc: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t766;
    *(uint8_t*)0x7fff001feda6 = t767;
    *(uint8_t*)0x7fff001feda5 = t768;
    *(uint8_t*)0x7fff001feda4 = t769;
    *(uint8_t*)0x7fff001feda3 = t770;
    *(uint8_t*)0x7fff001feda2 = t771;
    *(uint8_t*)0x7fff001feda1 = t772;
    *(uint64_t*)0x7fff001feda0 = v9300;

    // 0x141fbefc6: mov dword ptr [rbp - 0xe8], eax
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = t773;

    // 0x141fbf008: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t774;
    *(uint8_t*)0x7fff001fedae = t775;
    *(uint8_t*)0x7fff001fedad = t776;
    *(uint8_t*)0x7fff001fedac = t777;
    *(uint8_t*)0x7fff001fedab = t778;
    *(uint8_t*)0x7fff001fedaa = t779;
    *(uint8_t*)0x7fff001feda9 = t780;
    *(uint64_t*)0x7fff001feda8 = v9387;

    // 0x141fbf017: mov dword ptr [rbp - 0xe4], ecx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = t781;
    *(uint32_t*)0x7fff001fed4c = t782;

    // 0x141fbf01d: and eax, ecx
    *(bytes<0>*)<sym> = t783;

    // 0x141fbf04b: and eax, edx
    *(bytes<0>*)<sym> = t784;

    // 0x141fbf04d: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t785;
    *(uint8_t*)0x7fff001fede6 = t786;
    *(uint8_t*)0x7fff001fede5 = t787;
    *(uint8_t*)0x7fff001fede4 = t788;
    *(uint8_t*)0x7fff001fede3 = t789;
    *(uint8_t*)0x7fff001fede2 = t790;
    *(uint8_t*)0x7fff001fede1 = t791;
    *(uint64_t*)0x7fff001fede0 = v9469;

    // 0x141fbf09f: cmp r8, rcx
    *(bytes<0>*)<sym> = t792;

    // 0x141fbf0a6: mov r10d, r14d
    *(bytes<0>*)<sym> = t793;

    // 0x141fbf0a9: mov dword ptr [rbp - 0xe0], r14d
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = t793;

    // 0x141fbf0bd: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t794;
    *(uint8_t*)0x7fff001fee1e = t795;
    *(uint8_t*)0x7fff001fee1d = t796;
    *(uint8_t*)0x7fff001fee1c = t797;
    *(uint8_t*)0x7fff001fee1b = t798;
    *(uint8_t*)0x7fff001fee1a = t799;
    *(uint8_t*)0x7fff001fee19 = t800;
    *(uint64_t*)0x7fff001fee18 = v9500;

    // 0x141fbf0e3: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t801;
    *(uint8_t*)0x7fff001fedbe = t802;
    *(uint8_t*)0x7fff001fedbd = t803;
    *(uint8_t*)0x7fff001fedbc = t804;
    *(uint8_t*)0x7fff001fedbb = t805;
    *(uint8_t*)0x7fff001fedba = t806;
    *(uint8_t*)0x7fff001fedb9 = t807;
    *(uint64_t*)0x7fff001fedb8 = v9547;

    // 0x141fbf0f4: cmp r12, rcx
    *(bytes<0>*)<sym> = t808;

    // 0x141fbf0fb: mov r13d, r8d
    *(bytes<0>*)<sym> = t809;

    // 0x141fbf0fe: mov dword ptr [rbp - 0xdc], r8d
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = t810;
    *(uint32_t*)0x7fff001fed54 = t809;

    // 0x141fbf140: cmp r12, rcx
    *(bytes<0>*)<sym> = t811;

    // 0x141fbf146: mov dword ptr [rbp - 0xd8], eax
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = t812;

    // 0x141fbf14f: and r8d, r10d
    *(bytes<0>*)<sym> = t813;

    // 0x141fbf181: mov ecx, eax
    *(bytes<0>*)<sym> = t812;

    // 0x141fbf18b: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v9855;

    // 0x141fbf1d4: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4869cf82e0602541;

    // 0x141fbf1da: mov dword ptr [rbp - 0xd4], eax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x141fbf218: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v9933;

    // 0x141fbf228: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x1929c72f1a4482ee;

    // 0x141fbf26c: cmp r13, rax
    *(bytes<0>*)<sym> = 0x10ca4bd905f4b0d9;

    // 0x141fbf277: mov dword ptr [rbp - 0xd0], ecx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x141fbf287: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10166;

    // 0x141fbf29c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10202;

    // 0x141fbf2a3: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v10215;

    // 0x141fbf32d: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t814;
    *(uint8_t*)0x7fff001fed7e = t815;
    *(uint8_t*)0x7fff001fed7d = t816;
    *(uint8_t*)0x7fff001fed7c = t817;
    *(uint8_t*)0x7fff001fed7b = t818;
    *(uint8_t*)0x7fff001fed7a = t819;
    *(uint8_t*)0x7fff001fed79 = t820;
    *(uint64_t*)0x7fff001fed78 = v10347;

    // 0x141fbf36d: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t821;
    *(uint8_t*)0x7fff001fecc6 = t822;
    *(uint8_t*)0x7fff001fecc5 = t823;
    *(uint8_t*)0x7fff001fecc4 = t824;
    *(uint8_t*)0x7fff001fecc3 = t825;
    *(uint8_t*)0x7fff001fecc2 = t826;
    *(uint8_t*)0x7fff001fecc1 = t827;
    *(uint64_t*)0x7fff001fecc0 = v10404;

    // 0x141fbf3a9: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x3b;
    *(uint8_t*)0x7fff001fecde = 0xd9;
    *(uint8_t*)0x7fff001fecdd = 0x6;
    *(uint8_t*)0x7fff001fecdc = 0xb5;
    *(uint8_t*)0x7fff001fecdb = 0x62;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xb0;
    *(uint64_t*)0x7fff001fecd8 = v10450;

    // 0x141fbf3e0: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v10515;

    // 0x141fbf3ea: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v10452;

    // 0x141fbf3f9: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v10557;

    // 0x141fbf42d: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t828;
    *(uint8_t*)0x7fff001fee26 = t829;
    *(uint8_t*)0x7fff001fee25 = t830;
    *(uint8_t*)0x7fff001fee24 = t831;
    *(uint8_t*)0x7fff001fee23 = t832;
    *(uint8_t*)0x7fff001fee22 = t833;
    *(uint8_t*)0x7fff001fee21 = t834;
    *(uint64_t*)0x7fff001fee20 = v10615;

    // 0x141fbf435: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t835;
    *(uint8_t*)0x7fff001fecf6 = t836;
    *(uint8_t*)0x7fff001fecf5 = t837;
    *(uint8_t*)0x7fff001fecf4 = t838;
    *(uint8_t*)0x7fff001fecf3 = t839;
    *(uint8_t*)0x7fff001fecf2 = t840;
    *(uint8_t*)0x7fff001fecf1 = t841;
    *(uint64_t*)0x7fff001fecf0 = v10628;

    // 0x141fbf443: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t842;
    *(uint8_t*)0x7fff001fece6 = t843;
    *(uint8_t*)0x7fff001fece5 = t844;
    *(uint8_t*)0x7fff001fece4 = t845;
    *(uint8_t*)0x7fff001fece3 = t846;
    *(uint8_t*)0x7fff001fece2 = t847;
    *(uint8_t*)0x7fff001fece1 = t848;
    *(uint64_t*)0x7fff001fece0 = v10641;

    // 0x141fbf451: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v10654;

    // 0x141fbf45f: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t849;
    *(uint8_t*)0x7fff001fed8e = t850;
    *(uint8_t*)0x7fff001fed8d = t851;
    *(uint8_t*)0x7fff001fed8c = t852;
    *(uint8_t*)0x7fff001fed8b = t853;
    *(uint8_t*)0x7fff001fed8a = t854;
    *(uint8_t*)0x7fff001fed89 = t855;
    *(uint64_t*)0x7fff001fed88 = v10667;

    // 0x141fbf46d: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0xb5;
    *(uint8_t*)0x7fff001fed86 = 0xe1;
    *(uint8_t*)0x7fff001fed85 = 0x79;
    *(uint8_t*)0x7fff001fed84 = 0xec;
    *(uint8_t*)0x7fff001fed83 = 0x79;
    *(uint8_t*)0x7fff001fed82 = 0x9a;
    *(uint8_t*)0x7fff001fed81 = 0x40;
    *(uint64_t*)0x7fff001fed80 = v10680;

    // 0x141fbf489: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v10697;

    // 0x141fbf49e: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10712;

    // 0x141fbf4ac: and eax, edx
    *(bytes<0>*)<sym> = t856;

    // 0x141fbf4b4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t857;
    *(uint8_t*)0x7fff001fedee = t858;
    *(uint8_t*)0x7fff001feded = t859;
    *(uint8_t*)0x7fff001fedec = t860;
    *(uint8_t*)0x7fff001fedeb = t861;
    *(uint8_t*)0x7fff001fedea = t862;
    *(uint8_t*)0x7fff001fede9 = t863;
    *(uint64_t*)0x7fff001fede8 = v10730;

    // 0x141fbf4c0: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t864;
    *(uint8_t*)0x7fff001fed0e = t865;
    *(uint8_t*)0x7fff001fed0d = t866;
    *(uint8_t*)0x7fff001fed0c = t867;
    *(uint8_t*)0x7fff001fed0b = t868;
    *(uint8_t*)0x7fff001fed0a = t869;
    *(uint8_t*)0x7fff001fed09 = t870;
    *(uint64_t*)0x7fff001fed08 = v10754;

    // 0x141fbf4e9: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t871;
    *(uint8_t*)0x7fff001fed06 = t872;
    *(uint8_t*)0x7fff001fed05 = t873;
    *(uint8_t*)0x7fff001fed04 = t874;
    *(uint8_t*)0x7fff001fed03 = t875;
    *(uint8_t*)0x7fff001fed02 = t876;
    *(uint8_t*)0x7fff001fed01 = t877;
    *(uint64_t*)0x7fff001fed00 = v10787;

    // 0x141fbf51f: mov qword ptr [rcx + rsi], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10591;

    // 0x141fbf588: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x31;
    *(uint8_t*)0x7fff001fecee = 0x8f;
    *(uint8_t*)0x7fff001feced = 0x36;
    *(uint8_t*)0x7fff001fecec = 0x29;
    *(uint8_t*)0x7fff001feceb = 0xa;
    *(uint8_t*)0x7fff001fecea = 0xeb;
    *(uint8_t*)0x7fff001fece9 = 0x9a;
    *(uint64_t*)0x7fff001fece8 = v10974;

    // 0x141fbf5ab: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x28af9255efb374a2;

    // 0x141fbf5b4: mov dword ptr [rbp - 0xc8], esi
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x141fbf5c4: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0xf3;
    *(uint8_t*)0x7fff001fed2e = 0xde;
    *(uint8_t*)0x7fff001fed2d = 0x9;
    *(uint8_t*)0x7fff001fed2c = 0xef;
    *(uint8_t*)0x7fff001fed2b = 0xf6;
    *(uint8_t*)0x7fff001fed2a = 0xe8;
    *(uint8_t*)0x7fff001fed29 = 0xc0;
    *(uint64_t*)0x7fff001fed28 = v10874;

    // 0x141fbf5fc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x945d4428c7b61004;

    // 0x141fbf606: mov dword ptr [rbp - 0xcc], esi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x141fbf64c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa3e8fafe53c11286;

    // 0x141fbf654: mov dword ptr [rbp - 0xc4], edx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x141fbf68d: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11287;

    // 0x141fbf6df: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t878;
    *(uint8_t*)0x7fff001fedb6 = t879;
    *(uint8_t*)0x7fff001fedb5 = t880;
    *(uint8_t*)0x7fff001fedb4 = t881;
    *(uint8_t*)0x7fff001fedb3 = t882;
    *(uint8_t*)0x7fff001fedb2 = t883;
    *(uint8_t*)0x7fff001fedb1 = t884;
    *(uint64_t*)0x7fff001fedb0 = v11392;

    // 0x141fbf76a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t885;
    *(uint8_t*)0x7fff001fedbe = t886;
    *(uint8_t*)0x7fff001fedbd = t887;
    *(uint8_t*)0x7fff001fedbc = t888;
    *(uint8_t*)0x7fff001fedbb = t889;
    *(uint8_t*)0x7fff001fedba = t890;
    *(uint8_t*)0x7fff001fedb9 = t891;
    *(uint64_t*)0x7fff001fedb8 = v11541;

    // 0x141fbf815: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t892;
    *(uint8_t*)0x7fff001fedc6 = t893;
    *(uint8_t*)0x7fff001fedc5 = t894;
    *(uint8_t*)0x7fff001fedc4 = t895;
    *(uint8_t*)0x7fff001fedc3 = t896;
    *(uint8_t*)0x7fff001fedc2 = t897;
    *(uint8_t*)0x7fff001fedc1 = t898;
    *(uint64_t*)0x7fff001fedc0 = v11769;

    // 0x141fbf86a: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t899;
    *(uint8_t*)0x7fff001fee1e = t900;
    *(uint8_t*)0x7fff001fee1d = t901;
    *(uint8_t*)0x7fff001fee1c = t902;
    *(uint8_t*)0x7fff001fee1b = t903;
    *(uint8_t*)0x7fff001fee1a = t904;
    *(uint8_t*)0x7fff001fee19 = t905;
    *(uint64_t*)0x7fff001fee18 = v11894;

    // 0x141fbf8a5: mov qword ptr [rdx], r10
    *(uint8_t*)0x7fff001fee47 = t906;
    *(uint8_t*)0x7fff001fee46 = t907;
    *(uint8_t*)0x7fff001fee45 = t908;
    *(uint8_t*)0x7fff001fee44 = t909;
    *(uint8_t*)0x7fff001fee43 = t910;
    *(uint8_t*)0x7fff001fee42 = t911;
    *(uint8_t*)0x7fff001fee41 = t912;
    *(uint64_t*)0x7fff001fee40 = v11777;

    // 0x141fbf8a8: mov qword ptr [rdx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t913;
    *(uint8_t*)0x7fff001fee4e = t914;
    *(uint8_t*)0x7fff001fee4d = t915;
    *(uint8_t*)0x7fff001fee4c = t916;
    *(uint8_t*)0x7fff001fee4b = t917;
    *(uint8_t*)0x7fff001fee4a = t918;
    *(uint8_t*)0x7fff001fee49 = t919;
    *(uint64_t*)0x7fff001fee48 = v11886;

    // 0x141fbf8ac: mov qword ptr [rdx + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t920;
    *(uint8_t*)0x7fff001fee76 = t921;
    *(uint8_t*)0x7fff001fee75 = t922;
    *(uint8_t*)0x7fff001fee74 = t923;
    *(uint8_t*)0x7fff001fee73 = t924;
    *(uint8_t*)0x7fff001fee72 = t925;
    *(uint8_t*)0x7fff001fee71 = t926;
    *(uint64_t*)0x7fff001fee70 = v11945;

    // 0x141fbf8cf: movzx eax, al
    *(bytes<0>*)<sym> = t927;
    *(bytes<0>*)<sym> = t928;

    // 0x141fbf8d5: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t929;
    *(uint8_t*)0x7fff001fed76 = t930;
    *(uint8_t*)0x7fff001fed75 = t931;
    *(uint8_t*)0x7fff001fed74 = t932;
    *(uint8_t*)0x7fff001fed73 = t933;
    *(uint8_t*)0x7fff001fed72 = t934;
    *(uint8_t*)0x7fff001fed71 = t935;
    *(uint64_t*)0x7fff001fed70 = v12039;

    // 0x141fbf8dc: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11934;

    // 0x141fbf8e8: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t936;
    *(uint8_t*)0x7fff001feeee = t937;
    *(uint8_t*)0x7fff001feeed = t938;
    *(uint8_t*)0x7fff001feeec = t939;
    *(uint8_t*)0x7fff001feeeb = t940;
    *(uint8_t*)0x7fff001feeea = t941;
    *(uint8_t*)0x7fff001feee9 = t942;
    *(uint64_t*)0x7fff001feee8 = v12072;

    // 0x141fbf934: cmp r10, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fbf943: cmp r10, rdi
    *(bytes<0>*)<sym> = v12137;

    // 0x141fbf97f: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t943;
    *(uint8_t*)0x7fff001fef2e = t944;
    *(uint8_t*)0x7fff001fef2d = t945;
    *(uint8_t*)0x7fff001fef2c = t946;
    *(uint8_t*)0x7fff001fef2b = t947;
    *(uint8_t*)0x7fff001fef2a = t948;
    *(uint8_t*)0x7fff001fef29 = t949;
    *(uint64_t*)0x7fff001fef28 = v12267;

    // 0x141fbf9dd: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x5a;
    *(uint8_t*)0x7fff001fed92 = 0xda;
    *(uint8_t*)0x7fff001fed91 = 0x38;
    *(uint64_t*)0x7fff001fed90 = v12355;

    // 0x141fbf9ed: lea r14d, [r11 + r8]
    *(bytes<0>*)<sym> = t950;

    // 0x141fbf9fa: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x67;
    *(uint8_t*)0x7fff001fee0a = 0xc7;
    *(uint8_t*)0x7fff001fee09 = 0xe3;
    *(uint64_t*)0x7fff001fee08 = v12390;

    // 0x141fbfa09: add r8d, esi
    *(bytes<0>*)<sym> = t951;

    // 0x141fbfa0c: mov dword ptr [rbp - 0x90], esi
    *(uint8_t*)0x7fff001feda3 = 0xf9;
    *(uint8_t*)0x7fff001feda2 = 0xef;
    *(uint8_t*)0x7fff001feda1 = 0xfe;
    *(uint32_t*)0x7fff001feda0 = 0xf9effef7;

    // 0x141fbfa16: lea eax, [r12 + r11]
    *(bytes<0>*)<sym> = t952;

    // 0x141fbfa21: imul eax, r10d
    *(bytes<0>*)<sym> = t953;

    // 0x141fbfa25: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = t954;
    *(uint8_t*)0x7fff001fedaa = t955;
    *(uint8_t*)0x7fff001feda9 = t956;
    *(uint32_t*)0x7fff001feda8 = v12458;

    // 0x141fbfa2f: add r12d, esi
    *(bytes<0>*)<sym> = t957;

    // 0x141fbfa35: imul r12d, r10d
    *(bytes<0>*)<sym> = t958;

    // 0x141fbfa59: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t959;
    *(uint8_t*)0x7fff001fedce = t960;
    *(uint8_t*)0x7fff001fedcd = t961;
    *(uint8_t*)0x7fff001fedcc = t962;
    *(uint8_t*)0x7fff001fedcb = t963;
    *(uint8_t*)0x7fff001fedca = t964;
    *(uint8_t*)0x7fff001fedc9 = t965;
    *(uint64_t*)0x7fff001fedc8 = v12515;

    // 0x141fbfaad: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t966;
    *(uint8_t*)0x7fff001fef36 = t967;
    *(uint8_t*)0x7fff001fef35 = t968;
    *(uint8_t*)0x7fff001fef34 = t969;
    *(uint8_t*)0x7fff001fef33 = t970;
    *(uint8_t*)0x7fff001fef32 = t971;
    *(uint8_t*)0x7fff001fef31 = t972;
    *(uint64_t*)0x7fff001fef30 = v12606;

    // 0x141fbfadb: mov qword ptr [r9 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t973;
    *(uint8_t*)0x7fff001fef66 = t974;
    *(uint8_t*)0x7fff001fef65 = t975;
    *(uint8_t*)0x7fff001fef64 = t976;
    *(uint8_t*)0x7fff001fef63 = t977;
    *(uint8_t*)0x7fff001fef62 = t978;
    *(uint8_t*)0x7fff001fef61 = t979;
    *(uint64_t*)0x7fff001fef60 = v12644;

    // 0x141fbfae9: mov qword ptr [r9 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v12663;

    // 0x141fbfb08: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t980;
    *(uint8_t*)0x7fff001fefb6 = t981;
    *(uint8_t*)0x7fff001fefb5 = t982;
    *(uint8_t*)0x7fff001fefb4 = t983;
    *(uint8_t*)0x7fff001fefb3 = t984;
    *(uint8_t*)0x7fff001fefb2 = t985;
    *(uint8_t*)0x7fff001fefb1 = t986;
    *(uint64_t*)0x7fff001fefb0 = v12692;

    // 0x141fbfb0f: mov eax, dword ptr [rbp - 0xe4]
    *(bytes<0>*)<sym> = t782;

    // 0x141fbfb15: and eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t987;

    // 0x141fbfb18: mov esi, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t773;

    // 0x141fbfb1e: and esi, dword ptr [rbp - 0xec]
    *(bytes<0>*)<sym> = t988;

    // 0x141fbfb24: and esi, eax
    *(bytes<0>*)<sym> = t989;

    // 0x141fbfb3d: mov edx, dword ptr [rbp - 0xdc]
    *(bytes<0>*)<sym> = t809;

    // 0x141fbfb43: and edx, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t990;

    // 0x141fbfb4c: mov ebx, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t793;

    // 0x141fbfb69: mov dword ptr [rbp - 4], eax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x141fbfb7f: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x1;
    *(uint8_t*)0x7fff001fedd2 = 0xcf;
    *(uint8_t*)0x7fff001fedd1 = 0xfb;
    *(uint64_t*)0x7fff001fedd0 = v12375;

    // 0x141fbfb83: lea eax, [rcx + r11]
    *(bytes<0>*)<sym> = t991;

    // 0x141fbfb90: sub eax, esi
    *(bytes<0>*)<sym> = t992;

    // 0x141fbfba0: sub r10d, esi
    *(bytes<0>*)<sym> = t993;

    // 0x141fbfba3: lea r15d, [rdx + r9]
    *(bytes<0>*)<sym> = t994;

    // 0x141fbfbaa: sub r15d, esi
    *(bytes<0>*)<sym> = t995;

    // 0x141fbfbbe: add r14d, esi
    *(bytes<0>*)<sym> = t996;

    // 0x141fbfbc3: imul eax, edi
    *(bytes<0>*)<sym> = t997;

    // 0x141fbfbc6: sub r10d, eax
    *(bytes<0>*)<sym> = t998;

    // 0x141fbfbc9: sub r15d, eax
    *(bytes<0>*)<sym> = t999;

    // 0x141fbfbcc: add r14d, eax
    *(bytes<0>*)<sym> = t1000;

    // 0x141fbfbea: mov dword ptr [r15 + 0x198], r14d
    *(uint8_t*)0x7fff001fefdb = t1001;
    *(uint8_t*)0x7fff001fefda = t1002;
    *(uint8_t*)0x7fff001fefd9 = t1003;
    *(uint32_t*)0x7fff001fefd8 = v12971;

    // 0x141fbfbfc: add ecx, r10d
    *(bytes<0>*)<sym> = t1004;

    // 0x141fbfc02: sub ecx, r12d
    *(bytes<0>*)<sym> = t1005;

    // 0x141fbfc05: imul ecx, esi
    *(bytes<0>*)<sym> = t1006;

    // 0x141fbfc13: add edx, r10d
    *(bytes<0>*)<sym> = t1007;

    // 0x141fbfc19: sub r11d, r12d
    *(bytes<0>*)<sym> = t1008;

    // 0x141fbfc1c: sub r11d, ecx
    *(bytes<0>*)<sym> = t1009;

    // 0x141fbfc26: sub edx, r12d
    *(bytes<0>*)<sym> = t1010;

    // 0x141fbfc29: sub edx, ecx
    *(bytes<0>*)<sym> = t1011;

    // 0x141fbfc35: add r8d, r12d
    *(bytes<0>*)<sym> = t1012;

    // 0x141fbfc38: add r8d, ecx
    *(bytes<0>*)<sym> = t1013;

    // 0x141fbfc42: add eax, 0x9e481d1a
    *(bytes<0>*)<sym> = t1014;

    // 0x141fbfc4a: mov dword ptr [r15 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = t1015;
    *(uint8_t*)0x7fff001fefde = t1016;
    *(uint8_t*)0x7fff001fefdd = t1017;
    *(uint8_t*)0x7fff001fefdc = t1018;
    *(uint32_t*)0x7fff001fefdc = v13198;

    // 0x141fbfc69: mov dword ptr [r15 + 0x1a0], eax
    *(uint32_t*)0x7fff001fefe0 = 0xfe300448;

    // 0x141fbfc92: sub eax, ecx
    *(bytes<0>*)<sym> = t1019;

    // 0x141fbfc97: add eax, ecx
    *(bytes<0>*)<sym> = t1020;

    // 0x141fbfc99: mov dword ptr [r15 + 0x1a4], eax
    *(uint8_t*)0x7fff001fefe7 = t1021;
    *(uint8_t*)0x7fff001fefe6 = t1022;
    *(uint8_t*)0x7fff001fefe5 = t1023;
    *(uint8_t*)0x7fff001fefe4 = t1024;
    *(uint32_t*)0x7fff001fefe4 = v13299;

    // 0x141fbfcb5: mov edx, eax
    *(bytes<0>*)<sym> = t1025;

    // 0x141fbfcb7: sub edx, ecx
    *(bytes<0>*)<sym> = t1026;

    // 0x141fbfcbc: add edx, ecx
    *(bytes<0>*)<sym> = t1027;

    // 0x141fbfcbe: mov dword ptr [r15 + 0x1a8], edx
    *(uint8_t*)0x7fff001fefeb = t1028;
    *(uint8_t*)0x7fff001fefea = t1029;
    *(uint8_t*)0x7fff001fefe9 = t1030;
    *(uint32_t*)0x7fff001fefe8 = v13356;

    // 0x141fbfcc9: mov dword ptr [r15 + 0x1ac], eax
    *(uint8_t*)0x7fff001fefef = t1031;
    *(uint8_t*)0x7fff001fefee = t1032;
    *(uint8_t*)0x7fff001fefed = t1033;
    *(uint8_t*)0x7fff001fefec = t1034;
    *(uint32_t*)0x7fff001fefec = t1035;

    // 0x140494927: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x49;
    *(uint64_t*)0x7fff001fee38 = 0x14049492c;

    // 0x140494934: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x49;
    *(uint64_t*)0x7fff001feff8 = 0x140494938;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1036;
    *(uint8_t*)0x7fff001feff6 = t1037;
    *(uint8_t*)0x7fff001feff5 = t1038;
    *(uint8_t*)0x7fff001feff4 = t1039;
    *(uint8_t*)0x7fff001feff3 = t1040;
    *(uint8_t*)0x7fff001feff2 = t1041;
    *(uint8_t*)0x7fff001feff1 = t1042;
    *(uint64_t*)0x7fff001feff0 = v13624;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1043;
    *(uint8_t*)0x7fff001fefee = t1044;
    *(uint8_t*)0x7fff001fefed = t1045;
    *(uint8_t*)0x7fff001fefec = t1046;
    *(uint8_t*)0x7fff001fefeb = t1047;
    *(uint8_t*)0x7fff001fefea = t1048;
    *(uint8_t*)0x7fff001fefe9 = t1049;
    *(uint64_t*)0x7fff001fefe8 = v13632;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1050;
    *(uint8_t*)0x7fff001fefe6 = t1051;
    *(uint8_t*)0x7fff001fefe5 = t1052;
    *(uint8_t*)0x7fff001fefe4 = t1053;
    *(uint8_t*)0x7fff001fefe3 = t1054;
    *(uint8_t*)0x7fff001fefe2 = t1055;
    *(uint8_t*)0x7fff001fefe1 = t1056;
    *(uint64_t*)0x7fff001fefe0 = v13664;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1057;
    *(uint8_t*)0x7fff001fefde = t1058;
    *(uint8_t*)0x7fff001fefdd = t1059;
    *(uint8_t*)0x7fff001fefdc = t1060;
    *(uint8_t*)0x7fff001fefdb = t1061;
    *(uint8_t*)0x7fff001fefda = t1062;
    *(uint8_t*)0x7fff001fefd9 = t1063;
    *(uint64_t*)0x7fff001fefd8 = v13662;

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
    *(uint8_t*)0x0 = t1064;
    *(uint8_t*)0x0 = t1064;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1065;
    *(uint8_t*)0x0 = t1065;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1066;
    *(uint8_t*)0x0 = t1066;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1067;
    *(uint8_t*)0x0 = t1067;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1068;
    *(uint8_t*)0x0 = t1068;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1069;
    *(uint8_t*)0x0 = t1069;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1070;
    *(uint8_t*)0x0 = t1070;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1071;
    *(uint8_t*)0x0 = t1071;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1072;
    *(uint8_t*)0x0 = t1072;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1073;
    *(uint8_t*)0x0 = t1073;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1074;
    *(uint8_t*)0x0 = t1074;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1075;
    *(uint8_t*)0x0 = t1075;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1076;
    *(uint8_t*)0x0 = t1076;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1077;
    *(uint8_t*)0x0 = t1077;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1078;
    *(uint8_t*)0x0 = t1078;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1079;
    *(uint8_t*)0x0 = t1079;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1080;
    *(uint8_t*)0x0 = t1080;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1081;
    *(uint8_t*)0x0 = t1081;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1084;
    *(uint8_t*)0x0 = t1084;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1088;
    *(uint8_t*)0x0 = t1088;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1089;
    *(uint8_t*)0x0 = t1089;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1090;
    *(uint8_t*)0x0 = t1090;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1091;
    *(uint8_t*)0x0 = t1091;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1092;
    *(uint8_t*)0x0 = t1092;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1093;
    *(uint8_t*)0x0 = t1093;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1094;
    *(uint8_t*)0x0 = t1094;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1095;
    *(uint8_t*)0x0 = t1095;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1096;
    *(uint8_t*)0x0 = t1096;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1097;
    *(uint8_t*)0x0 = t1097;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1098;
    *(uint8_t*)0x0 = t1098;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1099;
    *(uint8_t*)0x0 = t1099;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1100;
    *(uint8_t*)0x0 = t1100;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1101;
    *(uint8_t*)0x0 = t1101;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1102;
    *(uint8_t*)0x0 = t1102;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1103;
    *(uint8_t*)0x0 = t1103;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1104;
    *(uint8_t*)0x0 = t1104;
```
