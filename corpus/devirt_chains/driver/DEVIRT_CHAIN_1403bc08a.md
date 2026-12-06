# Devirtualized pseudocode — chain driver_1403bc08a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bc08a` |
| seed | `0x308ef064dcb386dd` |
| insns_emulated | `4000` |
| expected_insns | `2029` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd254b2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1894 |
| raw mem_writes | 5644 |
| stmts after lifting | 3874 |
| constant-only writes before fold | 2283 |
| constant-only writes after fold  | 2283 |
| byte-stores coalesced | 201 |
| stmts killed by DCE | 1568 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd254b4
```

## CSE common sub-expressions

```
    t1 = (v3076 - v3072)
    t2 = (v3078 - v3116)
    t3 = (v3131 + v3123)
    t4 = (v3116 + v3072)
    t5 = (v3145 + v3141)
    t6 = (v3331 + v3323)
    t7 = (v3323 + v2057)
    t8 = (v3392 + v3373)
    t9 = (v4130 ^ v4126)
   t10 = (v4132 * v4126)
   t11 = (v4143 >> 0x3c)
   t12 = (v4152 >> 0x20)
   t13 = (v4154 >> (zext<64>(extract<7:0>(v4145)) & 0x3f))
   t14 = (v4161 ^ v4139)
   t15 = (v4187 * v4126)
   t16 = (v4200 ^ v4198)
   t17 = (v4204 * v4198)
   t18 = (v4215 >> 0x3c)
   t19 = (v4224 >> 0x20)
   t20 = (v4226 >> (zext<64>(extract<7:0>(v4217)) & 0x3f))
   t21 = (v4233 ^ v4211)
   t22 = (v4240 * v4198)
   t23 = (v4194 ^ v4247)
   t24 = (v4258 + v4251)
   t25 = (v4128 ^ v4268)
   t26 = (v4270 * v4268)
   t27 = (v4281 >> 0x3c)
   t28 = (v4290 >> 0x20)
   t29 = (v4292 >> (zext<64>(extract<7:0>(v4283)) & 0x3f))
   t30 = (v4299 ^ v4277)
   t31 = (v4306 * v4268)
   t32 = (v4313 ^ v4247)
   t33 = (v4326 ^ v4324)
   t34 = (v4330 * v4324)
   t35 = (v4341 >> 0x3c)
   t36 = (v4350 >> 0x20)
   t37 = (v4352 >> (zext<64>(extract<7:0>(v4343)) & 0x3f))
   t38 = (v4366 ^ v4317)
   t39 = (v4359 ^ v4337)
   t40 = (v4375 * v4324)
   t41 = (v4382 ^ v4247)
   t42 = (v4393 ^ v4386)
   t43 = (v4395 | v4368)
   t44 = concat(0x0, ((v4435 == 1) ? 0x1 : 0x0))
   t45 = (v4441 ^ v4439)
   t46 = (v4443 * v4439)
   t47 = (v4454 >> 0x3c)
   t48 = (v4463 >> 0x20)
   t49 = (v4465 >> (zext<64>(extract<7:0>(v4456)) & 0x3f))
   t50 = (v4472 ^ v4450)
   t51 = (v4479 * v4439)
   t52 = (v4486 ^ v4247)
   t53 = concat(0x0, ((v4512 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v4516)
   t55 = (v4517 * v4260)
   t56 = (v4534 ^ v4532)
   t57 = (v4536 * v4532)
   t58 = (v4547 >> 0x3c)
   t59 = (v4556 >> 0x20)
   t60 = (v4558 >> (zext<64>(extract<7:0>(v4549)) & 0x3f))
   t61 = (v4565 ^ v4543)
   t62 = (v4581 ^ v4579)
   t63 = (v4583 * v4579)
   t64 = (v4594 >> 0x3c)
   t65 = (v4603 >> 0x20)
   t66 = (v4605 >> (zext<64>(extract<7:0>(v4596)) & 0x3f))
   t67 = (v4572 * v4532)
   t68 = (v4612 ^ v4590)
   t69 = (v4623 * v4579)
   t70 = (v4671 - v4524)
   t71 = (v4673 + 0x27b19)
   t72 = (v4630 ^ v4619)
   t73 = (v4700 ^ v4693)
   t74 = (v4715 ^ v4713)
   t75 = (v4717 * v4713)
   t76 = (v4728 >> 0x3c)
   t77 = (v4737 >> 0x20)
   t78 = (v4739 >> (zext<64>(extract<7:0>(v4730)) & 0x3f))
   t79 = (v4746 ^ v4724)
   t80 = (v4852 * v4713)
   t81 = (v4859 ^ v4619)
   t82 = (v4870 ^ v4863)
   t83 = (v4885 ^ v4883)
   t84 = (v4887 * v4883)
   t85 = (v4898 >> 0x3c)
   t86 = (v4907 >> 0x20)
   t87 = (v4909 >> (zext<64>(extract<7:0>(v4900)) & 0x3f))
   t88 = (v4916 ^ v4894)
   t89 = (v4929 * v4883)
   t90 = (v4936 ^ v4619)
   t91 = (v4947 ^ v4940)
   t92 = (v4872 | v4702)
   t93 = (v4960 | v4949)
   t94 = concat(0x0, ((v4972 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v4978)
   t96 = (v4530 ^ v4999)
   t97 = (v5001 * v4999)
   t98 = (v5012 >> 0x3c)
   t99 = (v5021 >> 0x20)
  t100 = (v5023 >> (zext<64>(extract<7:0>(v5014)) & 0x3f))
  t101 = (v5030 ^ v5008)
  t102 = (v5037 * v4999)
  t103 = (v5044 ^ v4619)
  t104 = (v4689 + v4524)
  t105 = (v5048 - v5055)
  t106 = (v5071 + v5063)
  t107 = (v5073 * v4986)
  t108 = (v5085 + v5055)
  t109 = (v5378 - v5135)
  t110 = (v5490 - v5135)
  t111 = (v5492 - v5401)
  t112 = (v5519 + v5511)
  t113 = (v5662 + v5135)
  t114 = (v5672 - v5664)
  t115 = (v5984 - v5135)
  t116 = (v5991 - v5401)
  t117 = (v6023 + v6015)
  t118 = (v5664 + v4755)
  t119 = (v6049 + v6041)
  t120 = concat(0x700051d3dca30c, ((v4877 == 0) ? 0x1 : 0x0))
  t121 = concat(0x700051d3dca30c, (((v4877 == 0) ? 0x1 : 0x0) | ((v4707 == 0) ? 0x1 : 0x0)))
  t122 = concat(0x0, ((v4954 == 0) ? 0x1 : 0x0))
  t123 = concat(extract<63:8>(v5401), 0x0)
  t124 = concat(0x0, (((v4954 == 0) ? 0x1 : 0x0) | (((v4877 == 0) ? 0x1 : 0x0) | ((v4707 == 0) ? 0x1 : 0x0))))
  t125 = (v6159 - v5747)
  t126 = concat(0x0, ((((v4954 == 0) ? 0x1 : 0x0) | (((v4877 == 0) ? 0x1 : 0x0) | ((v4707 == 0) ? 0x1 : 0x0))) & 0x7a))
  t127 = (v6222 | v4979)
  t128 = (v6224 | v6215)
  t129 = zext<?>(v6239)
  t130 = (v6215 | v6240)
  t131 = (v6249 | v6197)
  t132 = (v6263 * v6161)
  t133 = (v6124 - v6267)
  t134 = (v6279 + v6271)
  t135 = (v6267 + v6169)
  t136 = (v6265 - v6267)
  t137 = (v6405 + v6359)
  t138 = (v6560 - v6562)
  t139 = (v6231 * v6564)
  t140 = (v6572 + v6562)
  t141 = (v6595 + v6359)
  t142 = (v6620 + v3072)
  t143 = (v6242 * v6622)
  t144 = (v6630 + v6638)
  t145 = concat(extract<63:8>(v6622), 0x0)
  t146 = concat(0x7fff001fee, ((v4954 == 0) ? 0x1 : 0x0))
  t147 = concat(0x7fff001fee, (((v4954 == 0) ? 0x1 : 0x0) | ((v4877 == 0) ? 0x1 : 0x0)))
  t148 = concat(0x0, ((v4707 == 0) ? 0x1 : 0x0))
  t149 = concat(0x0, (((v4707 == 0) ? 0x1 : 0x0) | (((v4954 == 0) ? 0x1 : 0x0) | ((v4877 == 0) ? 0x1 : 0x0))))
  t150 = concat(0x0, ((((v4707 == 0) ? 0x1 : 0x0) | (((v4954 == 0) ? 0x1 : 0x0) | ((v4877 == 0) ? 0x1 : 0x0))) & 0x7a))
  t151 = zext<?>(v6783)
  t152 = (v6784 | v6775)
  t153 = (v6256 * v6865)
  t154 = (v6857 - v6867)
  t155 = (v6879 + v6871)
  t156 = (v6889 - v6867)
  t157 = (v6867 + v6638)
  t158 = (v7013 * v4979)
  t159 = (v7007 - v7021)
  t160 = (v7033 + v7025)
  t161 = (v7025 - v7043)
  t162 = (v7055 + v7047)
  t163 = (v7077 + v7069)
  t164 = (v7101 + v7099)
  t165 = (v7115 + v7021)
  t166 = (v7123 + v7043)
  t167 = (v7163 + v7155)
  t168 = (v7165 + v6086)
  t169 = (v7509 + v7459)
  t170 = (v7250 - v8348)
  t171 = (v8350 - v8388)
  t172 = (v8403 + v8395)
  t173 = (v8388 + v8348)
  t174 = (v8417 + v8413)
  t175 = (v9819 ^ v9817)
  t176 = (v9823 * v9817)
  t177 = (v9834 >> 0x3c)
  t178 = (v9843 >> 0x20)
  t179 = (v9845 >> (zext<64>(extract<7:0>(v9836)) & 0x3f))
  t180 = (v9852 ^ v9830)
  t181 = (v9879 * v9817)
  t182 = (v9892 ^ v9890)
  t183 = (v9894 * v9890)
  t184 = (v9905 >> 0x3c)
  t185 = (v9914 >> 0x20)
  t186 = (v9916 >> (zext<64>(extract<7:0>(v9907)) & 0x3f))
  t187 = (v9923 ^ v9901)
  t188 = (v9930 * v9890)
  t189 = (v9937 ^ v9886)
  t190 = (v9948 ^ v9941)
  t191 = (v9959 ^ v9957)
  t192 = (v9961 * v9957)
  t193 = (v9972 >> 0x3c)
  t194 = (v9981 >> 0x20)
  t195 = (v9983 >> (zext<64>(extract<7:0>(v9974)) & 0x3f))
  t196 = (v9990 ^ v9968)
  t197 = (v9997 * v9957)
  t198 = (v10004 ^ v9886)
  t199 = (v10017 ^ v10015)
  t200 = (v10030 * v10015)
  t201 = (v10041 >> 0x3c)
  t202 = (v10050 >> 0x20)
  t203 = (v10052 >> (zext<64>(extract<7:0>(v10043)) & 0x3f))
  t204 = (v10066 ^ v10008)
  t205 = (v10068 | v9950)
  t206 = (v10059 ^ v10037)
  t207 = (v10082 * v10015)
  t208 = (v10089 ^ v9886)
  t209 = (v10100 ^ v10093)
  t210 = (v10102 | v10075)
  t211 = concat(0x0, ((v10163 == 1) ? 0x1 : 0x0))
  t212 = (v10171 ^ v10169)
  t213 = (v10173 * v10169)
  t214 = (v10184 >> 0x3c)
  t215 = (v10193 >> 0x20)
  t216 = (v10195 >> (zext<64>(extract<7:0>(v10186)) & 0x3f))
  t217 = (v10202 ^ v10180)
  t218 = (v10227 * v10169)
  t219 = (v10234 ^ v9886)
  t220 = (v10261 + v10253)
  t221 = concat(extract<63:8>(v10253), 0x0)
  t222 = (v11796 - v11798)
  t223 = (v11800 + v11789)
  t224 = (v11816 - v11798)
  t225 = (v11881 + v11873)
  t226 = zext<?>(v11952)
  t227 = zext<?>(v11960)
  t228 = zext<?>(v11975)
  t229 = zext<?>(v11978)
  t230 = zext<?>(v11986)
  t231 = (v12001 >> 0x16)
  t232 = zext<?>(v12010)
  t233 = zext<?>(v12013)
  t234 = zext<?>(v12030)
  t235 = zext<?>(v12033)
  t236 = concat(0x0, (((~(v12067) & ~(v12071)) == 1) ? 0x1 : 0x0))
  t237 = zext<?>(v12085)
  t238 = zext<?>(v12101)
  t239 = zext<?>(v12110)
  t240 = (v12102 << 0x16)
  t241 = (v11950 >> 0x2c)
  t242 = zext<?>(v12148)
  t243 = (0x95a35 + (v12226 + v12228))
  t244 = concat(0x0, (((~(v12220) & ~(v12224)) == 1) ? 0x1 : 0x0))
  t245 = zext<?>(v12284)
  t246 = zext<?>(v12293)
  t247 = concat(0x0, ((v12314 == 1) ? 0x1 : 0x0))
  t248 = zext<?>(v12318)
  t249 = zext<?>(v12326)
  t250 = zext<?>(v12334)
  t251 = zext<?>(v12343)
  t252 = zext<?>(v12360)
  t253 = (v12369 & v12125)
  t254 = (v12361 << 0x2c)
  t255 = (v12371 | v12378)
  t256 = (v12412 - v12385)
  t257 = concat(extract<63:8>(v12615), 0x1)
  t258 = (v12613 - v12619)
  t259 = (v13034 + v10516)
  t260 = (v13106 + v13098)
  t261 = (v13333 + v12230)
  t262 = (v13515 * v13513)
  t263 = (v13521 >> 0x20)
  t264 = (v13530 >> 0x3c)
  t265 = (v13523 >> (zext<64>(extract<7:0>(v13532)) & 0x3f))
  t266 = (v13539 ^ v13517)
  t267 = (v13548 * v13513)
  t268 = (v13555 ^ v13509)
  t269 = (v13580 * v13559)
  t270 = -(v13582)
  t271 = (v13598 * v13559)
  t272 = (v13604 ^ v13509)
  t273 = (v13606 ^ v13600)
  t274 = (v13620 * v13559)
  t275 = (v13626 - v13622)
  t276 = extract<63:56>(v2048)
  t277 = extract<55:48>(v2048)
  t278 = extract<47:40>(v2048)
  t279 = extract<39:32>(v2048)
  t280 = extract<31:24>(v2048)
  t281 = extract<23:16>(v2048)
  t282 = extract<15:8>(v2048)
  t283 = extract<63:56>(v2050)
  t284 = extract<55:48>(v2050)
  t285 = extract<47:40>(v2050)
  t286 = extract<39:32>(v2050)
  t287 = extract<31:24>(v2050)
  t288 = extract<23:16>(v2050)
  t289 = extract<15:8>(v2050)
  t290 = extract<63:56>(v2054)
  t291 = extract<55:48>(v2054)
  t292 = extract<47:40>(v2054)
  t293 = extract<39:32>(v2054)
  t294 = extract<31:24>(v2054)
  t295 = extract<23:16>(v2054)
  t296 = extract<15:8>(v2054)
  t297 = extract<63:56>(v2058)
  t298 = extract<55:48>(v2058)
  t299 = extract<47:40>(v2058)
  t300 = extract<39:32>(v2058)
  t301 = extract<31:24>(v2058)
  t302 = extract<23:16>(v2058)
  t303 = extract<15:8>(v2058)
  t304 = extract<63:56>(v2056)
  t305 = extract<55:48>(v2056)
  t306 = extract<47:40>(v2056)
  t307 = extract<39:32>(v2056)
  t308 = extract<31:24>(v2056)
  t309 = extract<23:16>(v2056)
  t310 = extract<15:8>(v2056)
  t311 = extract<63:56>(v2051)
  t312 = extract<55:48>(v2051)
  t313 = extract<47:40>(v2051)
  t314 = extract<39:32>(v2051)
  t315 = extract<31:24>(v2051)
  t316 = extract<23:16>(v2051)
  t317 = extract<15:8>(v2051)
  t318 = extract<63:56>(v2053)
  t319 = extract<55:48>(v2053)
  t320 = extract<47:40>(v2053)
  t321 = extract<39:32>(v2053)
  t322 = extract<31:24>(v2053)
  t323 = extract<23:16>(v2053)
  t324 = extract<15:8>(v2053)
  t325 = extract<63:56>(v2055)
  t326 = extract<55:48>(v2055)
  t327 = extract<47:40>(v2055)
  t328 = extract<39:32>(v2055)
  t329 = extract<31:24>(v2055)
  t330 = extract<23:16>(v2055)
  t331 = extract<15:8>(v2055)
  t332 = extract<63:56>(v2057)
  t333 = extract<55:48>(v2057)
  t334 = extract<47:40>(v2057)
  t335 = extract<39:32>(v2057)
  t336 = extract<31:24>(v2057)
  t337 = extract<23:16>(v2057)
  t338 = extract<15:8>(v2057)
  t339 = extract<63:56>(v2403)
  t340 = extract<55:48>(v2403)
  t341 = extract<47:40>(v2403)
  t342 = extract<39:32>(v2403)
  t343 = extract<31:24>(v2403)
  t344 = extract<23:16>(v2403)
  t345 = extract<15:8>(v2403)
  t346 = extract<63:56>(v2059)
  t347 = extract<55:48>(v2059)
  t348 = extract<47:40>(v2059)
  t349 = extract<39:32>(v2059)
  t350 = extract<31:24>(v2059)
  t351 = extract<23:16>(v2059)
  t352 = extract<15:8>(v2059)
  t353 = extract<63:56>(v2049)
  t354 = extract<55:48>(v2049)
  t355 = extract<47:40>(v2049)
  t356 = extract<39:32>(v2049)
  t357 = extract<31:24>(v2049)
  t358 = extract<23:16>(v2049)
  t359 = extract<15:8>(v2049)
  t360 = extract<63:56>(v3072)
  t361 = extract<55:48>(v3072)
  t362 = extract<47:40>(v3072)
  t363 = extract<39:32>(v3072)
  t364 = extract<31:24>(v3072)
  t365 = extract<23:16>(v3072)
  t366 = extract<15:8>(v3072)
  t367 = extract<63:56>(v3099)
  t368 = extract<55:48>(v3099)
  t369 = extract<47:40>(v3099)
  t370 = extract<39:32>(v3099)
  t371 = extract<31:24>(v3099)
  t372 = extract<23:16>(v3099)
  t373 = extract<15:8>(v3099)
  t374 = extract<63:56>(v3153)
  t375 = extract<55:48>(v3153)
  t376 = extract<47:40>(v3153)
  t377 = extract<39:32>(v3153)
  t378 = extract<31:24>(v3153)
  t379 = extract<23:16>(v3153)
  t380 = extract<15:8>(v3153)
  t381 = extract<63:56>(v3333)
  t382 = extract<55:48>(v3333)
  t383 = extract<47:40>(v3333)
  t384 = extract<39:32>(v3333)
  t385 = extract<31:24>(v3333)
  t386 = extract<23:16>(v3333)
  t387 = extract<15:8>(v3333)
  t388 = extract<63:56>(v3352)
  t389 = extract<55:48>(v3352)
  t390 = extract<47:40>(v3352)
  t391 = extract<39:32>(v3352)
  t392 = extract<31:24>(v3352)
  t393 = extract<23:16>(v3352)
  t394 = extract<15:8>(v3352)
  t395 = extract<63:56>(v3394)
  t396 = extract<55:48>(v3394)
  t397 = extract<47:40>(v3394)
  t398 = extract<39:32>(v3394)
  t399 = extract<31:24>(v3394)
  t400 = extract<23:16>(v3394)
  t401 = extract<15:8>(v3394)
  t402 = (v4490 - v4497)
  t403 = (extract<31:0>(v4514) & extract<31:0>(v4437))
  t404 = ((v4707 == 0) ? 0x1 : 0x0)
  t405 = extract<63:56>(v4768)
  t406 = extract<55:48>(v4768)
  t407 = extract<47:40>(v4768)
  t408 = extract<39:32>(v4768)
  t409 = extract<31:24>(v4768)
  t410 = extract<23:16>(v4768)
  t411 = extract<15:8>(v4768)
  t412 = extract<63:56>(v4783)
  t413 = extract<55:48>(v4783)
  t414 = extract<47:40>(v4783)
  t415 = extract<39:32>(v4783)
  t416 = extract<31:24>(v4783)
  t417 = extract<23:16>(v4783)
  t418 = extract<15:8>(v4783)
  t419 = ((v4877 == 0) ? 0x1 : 0x0)
  t420 = ((v4954 == 0) ? 0x1 : 0x0)
  t421 = (extract<31:0>(v4976) & 0x1)
  t422 = extract<63:56>(v4979)
  t423 = extract<55:48>(v4979)
  t424 = extract<47:40>(v4979)
  t425 = extract<39:32>(v4979)
  t426 = extract<31:24>(v4978)
  t427 = extract<23:16>(v4978)
  t428 = extract<15:8>(v4978)
  t429 = extract<63:56>(v5135)
  t430 = extract<55:48>(v5135)
  t431 = extract<47:40>(v5135)
  t432 = extract<39:32>(v5135)
  t433 = extract<31:24>(v5135)
  t434 = extract<23:16>(v5135)
  t435 = extract<15:8>(v5135)
  t436 = extract<63:56>(v6086)
  t437 = extract<55:48>(v6086)
  t438 = extract<47:40>(v6086)
  t439 = extract<39:32>(v6086)
  t440 = extract<31:24>(v6086)
  t441 = extract<23:16>(v6086)
  t442 = extract<15:8>(v6086)
  t443 = ((((v4954 == 0) ? 0x1 : 0x0) | (((v4877 == 0) ? 0x1 : 0x0) | ((v4707 == 0) ? 0x1 : 0x0))) & 0x7a)
  t444 = zext<?>(v6238)
  t445 = extract<63:56>(v6333)
  t446 = extract<55:48>(v6333)
  t447 = extract<47:40>(v6333)
  t448 = extract<39:32>(v6333)
  t449 = extract<31:24>(v6333)
  t450 = extract<23:16>(v6333)
  t451 = extract<15:8>(v6333)
  t452 = extract<63:56>(v6323)
  t453 = extract<55:48>(v6323)
  t454 = extract<47:40>(v6323)
  t455 = extract<39:32>(v6323)
  t456 = extract<31:24>(v6323)
  t457 = extract<23:16>(v6323)
  t458 = extract<15:8>(v6323)
  t459 = extract<63:56>(v6409)
  t460 = extract<55:48>(v6409)
  t461 = extract<47:40>(v6409)
  t462 = extract<39:32>(v6409)
  t463 = extract<31:24>(v6409)
  t464 = extract<23:16>(v6409)
  t465 = extract<15:8>(v6409)
  t466 = extract<63:56>(v6576)
  t467 = extract<55:48>(v6576)
  t468 = extract<47:40>(v6576)
  t469 = extract<39:32>(v6576)
  t470 = extract<31:24>(v6576)
  t471 = extract<23:16>(v6576)
  t472 = extract<15:8>(v6576)
  t473 = extract<63:56>(v6599)
  t474 = extract<55:48>(v6599)
  t475 = extract<47:40>(v6599)
  t476 = extract<39:32>(v6599)
  t477 = extract<31:24>(v6599)
  t478 = extract<23:16>(v6599)
  t479 = extract<15:8>(v6599)
  t480 = extract<63:56>(v6646)
  t481 = extract<55:48>(v6646)
  t482 = extract<47:40>(v6646)
  t483 = extract<39:32>(v6646)
  t484 = extract<31:24>(v6646)
  t485 = extract<23:16>(v6646)
  t486 = extract<15:8>(v6646)
  t487 = ((((v4707 == 0) ? 0x1 : 0x0) | (((v4954 == 0) ? 0x1 : 0x0) | ((v4877 == 0) ? 0x1 : 0x0))) & 0x7a)
  t488 = zext<?>(v6782)
  t489 = extract<63:56>(v6935)
  t490 = extract<55:48>(v6935)
  t491 = extract<47:40>(v6935)
  t492 = extract<39:32>(v6935)
  t493 = extract<31:24>(v6935)
  t494 = extract<23:16>(v6935)
  t495 = extract<15:8>(v6935)
  t496 = extract<63:56>(v7189)
  t497 = extract<55:48>(v7189)
  t498 = extract<47:40>(v7189)
  t499 = extract<39:32>(v7189)
  t500 = extract<31:24>(v7189)
  t501 = extract<23:16>(v7189)
  t502 = extract<15:8>(v7189)
  t503 = extract<63:56>(v7511)
  t504 = extract<55:48>(v7511)
  t505 = extract<47:40>(v7511)
  t506 = extract<39:32>(v7511)
  t507 = extract<31:24>(v7511)
  t508 = extract<23:16>(v7511)
  t509 = extract<15:8>(v7511)
  t510 = extract<63:56>(v8348)
  t511 = extract<55:48>(v8348)
  t512 = extract<47:40>(v8348)
  t513 = extract<39:32>(v8348)
  t514 = extract<31:24>(v8348)
  t515 = extract<23:16>(v8348)
  t516 = extract<15:8>(v8348)
  t517 = extract<63:56>(v8371)
  t518 = extract<55:48>(v8371)
  t519 = extract<47:40>(v8371)
  t520 = extract<39:32>(v8371)
  t521 = extract<31:24>(v8371)
  t522 = extract<23:16>(v8371)
  t523 = extract<15:8>(v8371)
  t524 = extract<63:56>(v8425)
  t525 = extract<55:48>(v8425)
  t526 = extract<47:40>(v8425)
  t527 = extract<39:32>(v8425)
  t528 = extract<31:24>(v8425)
  t529 = extract<23:16>(v8425)
  t530 = extract<15:8>(v8425)
  t531 = extract<63:56>(v9821)
  t532 = extract<55:48>(v9821)
  t533 = extract<47:40>(v9821)
  t534 = extract<39:32>(v9821)
  t535 = extract<31:24>(v9821)
  t536 = extract<23:16>(v9821)
  t537 = extract<15:8>(v9821)
  t538 = extract<63:56>(v10516)
  t539 = extract<55:48>(v10516)
  t540 = extract<47:40>(v10516)
  t541 = extract<39:32>(v10516)
  t542 = extract<31:24>(v10516)
  t543 = extract<23:16>(v10516)
  t544 = extract<15:8>(v10516)
  t545 = extract<63:56>(v10531)
  t546 = extract<55:48>(v10531)
  t547 = extract<47:40>(v10531)
  t548 = extract<39:32>(v10531)
  t549 = extract<31:24>(v10531)
  t550 = extract<23:16>(v10531)
  t551 = extract<15:8>(v10531)
  t552 = extract<63:56>(v10544)
  t553 = extract<55:48>(v10544)
  t554 = extract<47:40>(v10544)
  t555 = extract<39:32>(v10544)
  t556 = extract<31:24>(v10544)
  t557 = extract<23:16>(v10544)
  t558 = extract<15:8>(v10544)
  t559 = extract<63:56>(v10557)
  t560 = extract<55:48>(v10557)
  t561 = extract<47:40>(v10557)
  t562 = extract<39:32>(v10557)
  t563 = extract<31:24>(v10557)
  t564 = extract<23:16>(v10557)
  t565 = extract<15:8>(v10557)
  t566 = extract<63:56>(v10570)
  t567 = extract<55:48>(v10570)
  t568 = extract<47:40>(v10570)
  t569 = extract<39:32>(v10570)
  t570 = extract<31:24>(v10570)
  t571 = extract<23:16>(v10570)
  t572 = extract<15:8>(v10570)
  t573 = extract<63:56>(v10583)
  t574 = extract<55:48>(v10583)
  t575 = extract<47:40>(v10583)
  t576 = extract<39:32>(v10583)
  t577 = extract<31:24>(v10583)
  t578 = extract<23:16>(v10583)
  t579 = extract<15:8>(v10583)
  t580 = extract<63:56>(v10596)
  t581 = extract<55:48>(v10596)
  t582 = extract<47:40>(v10596)
  t583 = extract<39:32>(v10596)
  t584 = extract<31:24>(v10596)
  t585 = extract<23:16>(v10596)
  t586 = extract<15:8>(v10596)
  t587 = extract<63:56>(v10635)
  t588 = extract<55:48>(v10635)
  t589 = extract<47:40>(v10635)
  t590 = extract<39:32>(v10635)
  t591 = extract<31:24>(v10635)
  t592 = extract<23:16>(v10635)
  t593 = extract<15:8>(v10635)
  t594 = extract<63:56>(v11482)
  t595 = extract<55:48>(v11482)
  t596 = extract<47:40>(v11482)
  t597 = extract<39:32>(v11482)
  t598 = extract<31:24>(v11482)
  t599 = extract<23:16>(v11482)
  t600 = extract<15:8>(v11482)
  t601 = extract<63:56>(v11927)
  t602 = extract<55:48>(v11927)
  t603 = extract<47:40>(v11927)
  t604 = extract<39:32>(v11927)
  t605 = extract<31:24>(v11927)
  t606 = extract<23:16>(v11927)
  t607 = extract<15:8>(v11927)
  t608 = extract<31:0>(v11950)
  t609 = (v11975 & 0x3fffff)
  t610 = (v11960 & 0x3fffff)
  t611 = extract<31:0>(v12003)
  t612 = (v12010 & 0x3fffff)
  t613 = -(v11986)
  t614 = (v12030 & 0x3fffff)
  t615 = -(extract<31:0>(v12073))
  t616 = (0x3fffff & v12101)
  t617 = extract<31:0>(v12139)
  t618 = (v12110 - v12085)
  t619 = extract<63:56>(v12230)
  t620 = extract<55:48>(v12230)
  t621 = extract<47:40>(v12230)
  t622 = extract<39:32>(v12230)
  t623 = extract<31:24>(v12230)
  t624 = extract<23:16>(v12230)
  t625 = extract<15:8>(v12230)
  t626 = extract<63:56>(v12267)
  t627 = extract<55:48>(v12267)
  t628 = extract<47:40>(v12267)
  t629 = extract<39:32>(v12267)
  t630 = extract<31:24>(v12267)
  t631 = extract<23:16>(v12267)
  t632 = extract<15:8>(v12267)
  t633 = (v12033 + extract<31:0>(v12073))
  t634 = -(v12284)
  t635 = (v12293 & 0x3fffff)
  t636 = (extract<31:0>(v12316) & extract<31:0>(v12073))
  t637 = (v12318 | extract<31:0>(v12282))
  t638 = (v12326 + v12148)
  t639 = (v12343 - v12334)
  t640 = extract<63:56>(v12426)
  t641 = extract<55:48>(v12426)
  t642 = extract<47:40>(v12426)
  t643 = extract<39:32>(v12426)
  t644 = extract<31:24>(v12426)
  t645 = extract<23:16>(v12426)
  t646 = extract<15:8>(v12426)
  t647 = extract<63:56>(v12615)
  t648 = extract<55:48>(v12615)
  t649 = extract<47:40>(v12615)
  t650 = extract<39:32>(v12615)
  t651 = extract<31:24>(v12615)
  t652 = extract<23:16>(v12615)
  t653 = extract<15:8>(v12615)
  t654 = extract<63:56>(v13120)
  t655 = extract<55:48>(v13120)
  t656 = extract<47:40>(v13120)
  t657 = extract<39:32>(v13120)
  t658 = extract<31:24>(v13120)
  t659 = extract<23:16>(v13120)
  t660 = extract<15:8>(v13120)
  t661 = extract<63:56>(v13387)
  t662 = extract<55:48>(v13387)
  t663 = extract<47:40>(v13387)
  t664 = extract<39:32>(v13387)
  t665 = extract<31:24>(v13387)
  t666 = extract<23:16>(v13387)
  t667 = extract<15:8>(v13387)
  t668 = extract<63:56>(v13395)
  t669 = extract<55:48>(v13395)
  t670 = extract<47:40>(v13395)
  t671 = extract<39:32>(v13395)
  t672 = extract<31:24>(v13395)
  t673 = extract<23:16>(v13395)
  t674 = extract<15:8>(v13395)
  t675 = extract<63:56>(v13427)
  t676 = extract<55:48>(v13427)
  t677 = extract<47:40>(v13427)
  t678 = extract<39:32>(v13427)
  t679 = extract<31:24>(v13427)
  t680 = extract<23:16>(v13427)
  t681 = extract<15:8>(v13427)
  t682 = extract<63:56>(v13425)
  t683 = extract<55:48>(v13425)
  t684 = extract<47:40>(v13425)
  t685 = extract<39:32>(v13425)
  t686 = extract<31:24>(v13425)
  t687 = extract<23:16>(v13425)
  t688 = extract<15:8>(v13425)
  t689 = extract<7:0>(v13573)
  t690 = (0x2 * extract<7:0>(v13573))
  t691 = (0x3 * extract<7:0>(v13573))
  t692 = (0x4 * extract<7:0>(v13573))
  t693 = (0x5 * extract<7:0>(v13573))
  t694 = (0x6 * extract<7:0>(v13573))
  t695 = (0x7 * extract<7:0>(v13573))
  t696 = (0x8 * extract<7:0>(v13573))
  t697 = (0x9 * extract<7:0>(v13573))
  t698 = (0xa * extract<7:0>(v13573))
  t699 = (0xb * extract<7:0>(v13573))
  t700 = (0xc * extract<7:0>(v13573))
  t701 = (0xd * extract<7:0>(v13573))
  t702 = (0xe * extract<7:0>(v13573))
  t703 = (0xf * extract<7:0>(v13573))
  t704 = (0x10 * extract<7:0>(v13573))
  t705 = (0x11 * extract<7:0>(v13573))
  t706 = (0x12 * extract<7:0>(v13573))
  t707 = (0x13 * extract<7:0>(v13573))
  t708 = (0x14 * extract<7:0>(v13573))
  t709 = (0x15 * extract<7:0>(v13573))
  t710 = (0x16 * extract<7:0>(v13573))
  t711 = (0x17 * extract<7:0>(v13573))
  t712 = (0x18 * extract<7:0>(v13573))
  t713 = (0x19 * extract<7:0>(v13573))
  t714 = (0x1a * extract<7:0>(v13573))
  t715 = (0x1b * extract<7:0>(v13573))
  t716 = (0x1c * extract<7:0>(v13573))
  t717 = (0x1d * extract<7:0>(v13573))
  t718 = (0x1e * extract<7:0>(v13573))
  t719 = (0x1f * extract<7:0>(v13573))
  t720 = (0x20 * extract<7:0>(v13573))
  t721 = (0x21 * extract<7:0>(v13573))
  t722 = (0x22 * extract<7:0>(v13573))
  t723 = (0x23 * extract<7:0>(v13573))
  t724 = (0x24 * extract<7:0>(v13573))
  t725 = (0x25 * extract<7:0>(v13573))
  t726 = (0x26 * extract<7:0>(v13573))
  t727 = (0x27 * extract<7:0>(v13573))
  t728 = (0x28 * extract<7:0>(v13573))
  t729 = (0x29 * extract<7:0>(v13573))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1418f99a9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c3ca87: mov rbp, rsp
    rbp = v2783;

    // 0x141c3ca91: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141c3ca99: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x141c3cadb: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141c3caf7: mov rbx, r8
    rbx = v2886;

    // 0x141c3cb14: mov r11, rsi
    r11 = v2865;

    // 0x141c3cb21: mov rcx, rsi
    rcx = v2928;

    // 0x141c3cb24: mov r9, rsi
    r9 = v2928;

    // 0x141c3cb3a: imul rsi, rax
    rsi = v2952;

    // 0x141c3cb55: mov rcx, r9
    rcx = v2932;

    // 0x141c3cb6f: imul rsi, rax
    rsi = v3031;

    // 0x141c3cb76: mov r8, rdi
    r8 = v2867;

    // 0x141c3cb80: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x141c3cb88: mov rdi, r9
    rdi = v2932;

    // 0x141c3cb8b: mov rcx, r9
    rcx = v2932;

    // 0x141c3cb8e: sub rcx, r10
    rcx = t1;

    // 0x141c3cb95: mov rsi, rax
    rsi = v2926;

    // 0x141c3cb98: imul rsi, rcx
    rsi = v3078;

    // 0x141c3cbad: sub rcx, r9
    rcx = t2;

    // 0x141c3cbba: add rsi, rcx
    rsi = t3;

    // 0x141c3cbbd: imul rsi, rax
    rsi = v3133;

    // 0x141c3cbc1: add r9, r10
    r9 = t4;

    // 0x141c3cbc4: add r9, rsi
    r9 = t5;

    // 0x141c3cbdb: mov rsi, rax
    rsi = v3181;

    // 0x141c3cbe8: mov r10, rdi
    r10 = v3074;

    // 0x141c3cc22: imul rax, rbx
    rax = v3231;

    // 0x141c3cc29: mov rcx, r8
    rcx = v3051;

    // 0x141c3cc2c: mov r9, r8
    r9 = v3051;

    // 0x141c3cc5a: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x141c3cc5f: add r8, rcx
    r8 = t6;

    // 0x141c3cc69: add rcx, qword ptr [r12 + 0x120]
    rcx = t7;

    // 0x141c3cc8c: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141c3cc94: add rcx, r8
    rcx = t8;

    // 0x141c3ccb0: imul rdi, r11
    rdi = v3293;

    // 0x141c3cce3: mov r10, rsi
    r10 = v3502;

    // 0x141c3cd0d: mov rsi, rax
    rsi = v3552;

    // 0x141c3cd10: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141c3cd1f: mov rax, rdx
    rax = v3562;

    // 0x141c3cd4f: add r8, rcx
    r8 = v3586;

    // 0x141c3cd77: lea rdi, [rcx + rdx]
    rdi = v3647;

    // 0x141c3cd7b: imul rdi, r11
    rdi = v3655;

    // 0x141c3cdac: mov r13, r8
    r13 = v3605;

    // 0x141c3cdba: mov r12, r8
    r12 = v3605;

    // 0x141c3cdfc: mov rdx, r8
    rdx = v3605;

    // 0x141c3ce7c: add rcx, rdx
    rcx = v3999;

    // 0x141c3ce7f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3502;

    // 0x141c3ce87: add rax, rcx
    rax = v4053;

    // 0x141c3ce9b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3002;

    // 0x141c3ceaf: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2835;

    // 0x141c3ceb6: or rdx, rsi
    rdx = v4051;

    // 0x141c3cecb: mov r8, qword ptr [rbp - 0x68]
    r8 = v3072;

    // 0x141c3cecf: mov rdi, r8
    rdi = v4128;

    // 0x141c3ced2: xor rdi, rax
    rdi = t9;

    // 0x141c3ced5: imul rdi, rax
    rdi = t10;

    // 0x141c3ced9: mov rcx, rdi
    rcx = v4139;

    // 0x141c3cedc: shr rcx, 0x3c
    rcx = t11;

    // 0x141c3cee0: mov rsi, rdi
    rsi = v4139;

    // 0x141c3cee3: shr rsi, 0x20
    rsi = t12;

    // 0x141c3cee7: shr rsi, cl
    rsi = t13;

    // 0x141c3ceea: add rbx, rdx
    rbx = v4118;

    // 0x141c3cef4: xor rsi, rdi
    rsi = t14;

    // 0x141c3cef7: imul rsi, rax
    rsi = t15;

    // 0x141c3cf05: mov rdi, r8
    rdi = v4128;

    // 0x141c3cf08: mov r9, r8
    r9 = v4128;

    // 0x141c3cf0b: xor rdi, rax
    rdi = t16;

    // 0x141c3cf0e: imul rdi, rax
    rdi = t17;

    // 0x141c3cf12: mov rcx, rdi
    rcx = v4211;

    // 0x141c3cf15: shr rcx, 0x3c
    rcx = t18;

    // 0x141c3cf19: mov rdx, rdi
    rdx = v4211;

    // 0x141c3cf1c: shr rdx, 0x20
    rdx = t19;

    // 0x141c3cf20: shr rdx, cl
    rdx = t20;

    // 0x141c3cf23: xor rdx, rdi
    rdx = t21;

    // 0x141c3cf26: imul rdx, rax
    rdx = t22;

    // 0x141c3cf2a: xor rsi, rdx
    rsi = t23;

    // 0x141c3cf37: add rax, rsi
    rax = t24;

    // 0x141c3cf44: xor r8, rdi
    r8 = t25;

    // 0x141c3cf47: imul r8, rdi
    r8 = t26;

    // 0x141c3cf4b: mov rcx, r8
    rcx = v4277;

    // 0x141c3cf4e: shr rcx, 0x3c
    rcx = t27;

    // 0x141c3cf52: mov rsi, r8
    rsi = v4277;

    // 0x141c3cf55: shr rsi, 0x20
    rsi = t28;

    // 0x141c3cf59: shr rsi, cl
    rsi = t29;

    // 0x141c3cf5c: xor rsi, r8
    rsi = t30;

    // 0x141c3cf5f: imul rsi, rdi
    rsi = t31;

    // 0x141c3cf63: xor rsi, rdx
    rsi = t32;

    // 0x141c3cf70: mov r8, r9
    r8 = v4202;

    // 0x141c3cf73: mov r10, r9
    r10 = v4202;

    // 0x141c3cf76: xor r8, rdi
    r8 = t33;

    // 0x141c3cf79: imul r8, rdi
    r8 = t34;

    // 0x141c3cf7d: mov rcx, r8
    rcx = v4337;

    // 0x141c3cf80: shr rcx, 0x3c
    rcx = t35;

    // 0x141c3cf84: mov r9, r8
    r9 = v4337;

    // 0x141c3cf87: shr r9, 0x20
    r9 = t36;

    // 0x141c3cf8b: shr r9, cl
    r9 = t37;

    // 0x141c3cf98: xor rcx, rsi
    rcx = t38;

    // 0x141c3cf9b: xor r9, r8
    r9 = t39;

    // 0x141c3cf9e: imul r9, rdi
    r9 = t40;

    // 0x141c3cfa2: xor r9, rdx
    r9 = t41;

    // 0x141c3cfaf: xor rdi, r9
    rdi = t42;

    // 0x141c3cfc0: or rdi, rcx
    rdi = t43;

    // 0x141c3cfc3: sete sil
    rsi = t44;

    // 0x141c3cfd1: mov r8, r10
    r8 = v4328;

    // 0x141c3cfd4: xor r8, rdi
    r8 = t45;

    // 0x141c3cfd7: imul r8, rdi
    r8 = t46;

    // 0x141c3cfdb: mov rcx, r8
    rcx = v4450;

    // 0x141c3cfde: shr rcx, 0x3c
    rcx = t47;

    // 0x141c3cfe2: mov r9, r8
    r9 = v4450;

    // 0x141c3cfe5: shr r9, 0x20
    r9 = t48;

    // 0x141c3cfe9: shr r9, cl
    r9 = t49;

    // 0x141c3cfec: xor r9, r8
    r9 = t50;

    // 0x141c3cfef: imul r9, rdi
    r9 = t51;

    // 0x141c3cff3: xor r9, rdx
    r9 = t52;

    // 0x141c3d006: sete r8b
    r8 = t53;

    // 0x141c3d00a: and r8d, esi
    r8 = t54;

    // 0x141c3d00d: imul r8, rax
    r8 = t55;

    // 0x141c3d011: mov r11, qword ptr [rbp - 0x88]
    r11 = v2673;

    // 0x141c3d018: mov r14, qword ptr [r11 + 0x50]
    r14 = v2054;

    // 0x141c3d026: mov rsi, r14
    rsi = v4530;

    // 0x141c3d029: xor rsi, rdx
    rsi = t56;

    // 0x141c3d02c: imul rsi, rdx
    rsi = t57;

    // 0x141c3d030: mov rcx, rsi
    rcx = v4543;

    // 0x141c3d033: shr rcx, 0x3c
    rcx = t58;

    // 0x141c3d037: mov rax, rsi
    rax = v4543;

    // 0x141c3d03a: shr rax, 0x20
    rax = t59;

    // 0x141c3d03e: shr rax, cl
    rax = t60;

    // 0x141c3d041: xor rax, rsi
    rax = t61;

    // 0x141c3d04e: mov rdi, r14
    rdi = v4530;

    // 0x141c3d051: xor rdi, rsi
    rdi = t62;

    // 0x141c3d054: imul rdi, rsi
    rdi = t63;

    // 0x141c3d058: mov rcx, rdi
    rcx = v4590;

    // 0x141c3d05b: shr rcx, 0x3c
    rcx = t64;

    // 0x141c3d05f: mov r9, rdi
    r9 = v4590;

    // 0x141c3d062: shr r9, 0x20
    r9 = t65;

    // 0x141c3d066: shr r9, cl
    r9 = t66;

    // 0x141c3d069: imul rax, rdx
    rax = t67;

    // 0x141c3d06d: xor r9, rdi
    r9 = t68;

    // 0x141c3d070: imul r9, rsi
    r9 = t69;

    // 0x141c3d080: mov r12, r15
    r12 = v2807;

    // 0x141c3d083: mov r10, qword ptr [rbp - 0x20]
    r10 = v2886;

    // 0x141c3d09b: sub rdx, r8
    rdx = t70;

    // 0x141c3d09e: add rdx, 0x27b19
    rdx = t71;

    // 0x141c3d0a5: imul rdx, rcx
    rdx = v4681;

    // 0x141c3d0a9: xor r9, rax
    r9 = t72;

    // 0x141c3d0b6: xor rdi, r9
    rdi = t73;

    // 0x141c3d0c7: mov r9, r14
    r9 = v4530;

    // 0x141c3d0ca: xor r9, rsi
    r9 = t74;

    // 0x141c3d0cd: imul r9, rsi
    r9 = t75;

    // 0x141c3d0d1: mov rcx, r9
    rcx = v4724;

    // 0x141c3d0d4: shr rcx, 0x3c
    rcx = t76;

    // 0x141c3d0d8: mov r13, r9
    r13 = v4724;

    // 0x141c3d0db: shr r13, 0x20
    r13 = t77;

    // 0x141c3d0df: shr r13, cl
    r13 = t78;

    // 0x141c3d0e2: mov rcx, r11
    rcx = v4528;

    // 0x141c3d0e5: mov r11, qword ptr [r11]
    r11 = v2710;

    // 0x141c3d0ec: mov r11, qword ptr [rcx + 8]
    r11 = v2048;

    // 0x141c3d0fb: mov r11, qword ptr [rcx + 0x100]
    r11 = v2055;

    // 0x141c3d125: mov r11, qword ptr [rcx + 0x198]
    r11 = v2729;

    // 0x141c3d13d: mov r11, qword ptr [rbp - 0x98]
    r11 = v3562;

    // 0x141c3d144: mov r15, qword ptr [rbp - 0x18]
    r15 = v2972;

    // 0x141c3d14c: xor r13, r9
    r13 = t79;

    // 0x141c3d14f: imul r13, rsi
    r13 = t80;

    // 0x141c3d153: xor r13, rax
    r13 = t81;

    // 0x141c3d160: xor r15, r13
    r15 = t82;

    // 0x141c3d171: mov r9, r14
    r9 = v4530;

    // 0x141c3d174: xor r9, rsi
    r9 = t83;

    // 0x141c3d177: imul r9, rsi
    r9 = t84;

    // 0x141c3d17b: mov rcx, r9
    rcx = v4894;

    // 0x141c3d17e: shr rcx, 0x3c
    rcx = t85;

    // 0x141c3d182: mov r13, r9
    r13 = v4894;

    // 0x141c3d185: shr r13, 0x20
    r13 = t86;

    // 0x141c3d189: shr r13, cl
    r13 = t87;

    // 0x141c3d196: mov r11, qword ptr [rbp - 0x38]
    r11 = v3053;

    // 0x141c3d1a0: xor r13, r9
    r13 = t88;

    // 0x141c3d1a3: imul r13, rsi
    r13 = t89;

    // 0x141c3d1a7: xor r13, rax
    r13 = t90;

    // 0x141c3d1b4: xor rcx, r13
    rcx = t91;

    // 0x141c3d1bb: or r15, rdi
    r15 = t92;

    // 0x141c3d1be: or r15, rcx
    r15 = t93;

    // 0x141c3d1c6: sete cl
    rcx = t94;

    // 0x141c3d1c9: and ecx, r10d
    rcx = t95;

    // 0x141c3d1cc: mov r9, rcx
    r9 = v4979;

    // 0x141c3d1dd: xor r14, rsi
    r14 = t96;

    // 0x141c3d1e0: imul r14, rsi
    r14 = t97;

    // 0x141c3d1e4: mov rcx, r14
    rcx = v5008;

    // 0x141c3d1e7: shr rcx, 0x3c
    rcx = t98;

    // 0x141c3d1eb: mov rdi, r14
    rdi = v5008;

    // 0x141c3d1ee: shr rdi, 0x20
    rdi = t99;

    // 0x141c3d1f2: shr rdi, cl
    rdi = t100;

    // 0x141c3d1f5: xor rdi, r14
    rdi = t101;

    // 0x141c3d1f8: imul rdi, rsi
    rdi = t102;

    // 0x141c3d1fc: xor rdi, rax
    rdi = t103;

    // 0x141c3d1ff: add rdx, r8
    rdx = t104;

    // 0x141c3d202: sub rdi, rdx
    rdi = t105;

    // 0x141c3d20f: add rax, rdi
    rax = t106;

    // 0x141c3d212: imul rax, r9
    rax = t107;

    // 0x141c3d216: mov rdi, rax
    rdi = v5081;

    // 0x141c3d223: mov rsi, rbx
    rsi = v4781;

    // 0x141c3d22d: mov rcx, rsi
    rcx = v5098;

    // 0x141c3d234: mov r14, rsi
    r14 = v5098;

    // 0x141c3d23e: add rdi, rdx
    rdi = t108;

    // 0x141c3d241: mov r8, rdi
    r8 = v5127;

    // 0x141c3d255: mov rdx, rbx
    rdx = v4781;

    // 0x141c3d25f: mov rcx, rdx
    rcx = v5159;

    // 0x141c3d266: mov rsi, rdx
    rsi = v5159;

    // 0x141c3d291: mov rdi, rbx
    rdi = v4781;

    // 0x141c3d29b: mov rcx, rdi
    rcx = v5226;

    // 0x141c3d2a2: mov rdx, rdi
    rdx = v5226;

    // 0x141c3d2c0: mov rdi, rbx
    rdi = v4781;

    // 0x141c3d2ca: mov rcx, rdi
    rcx = v5284;

    // 0x141c3d2d1: mov r9, rdi
    r9 = v5284;

    // 0x141c3d302: mov r9, qword ptr [rbp - 0x80]
    r9 = v2924;

    // 0x141c3d31a: sub rdi, r8
    rdi = t109;

    // 0x141c3d324: imul rdi, rdx
    rdi = v5380;

    // 0x141c3d33c: mov rdx, rbx
    rdx = v4781;

    // 0x141c3d346: mov rcx, rdx
    rcx = v5432;

    // 0x141c3d34d: mov rsi, rdx
    rsi = v5432;

    // 0x141c3d368: mov rax, rsi
    rax = v5472;

    // 0x141c3d36b: sub rax, r8
    rax = t110;

    // 0x141c3d375: sub rax, rdi
    rax = t111;

    // 0x141c3d382: add r14, rax
    r14 = t112;

    // 0x141c3d38f: mov rsi, rbx
    rsi = v4781;

    // 0x141c3d399: mov rcx, rsi
    rcx = v5540;

    // 0x141c3d3a0: mov r15, rsi
    r15 = v5540;

    // 0x141c3d3b4: mov r11, rbx
    r11 = v4781;

    // 0x141c3d3be: mov rcx, r11
    rcx = v5580;

    // 0x141c3d3c5: mov rax, r11
    rax = v5580;

    // 0x141c3d3eb: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3502;

    // 0x141c3d3f2: lea rdx, [rdi + r14]
    rdx = v5401;

    // 0x141c3d3f6: add rdx, r8
    rdx = t113;

    // 0x141c3d403: sub rsi, rdx
    rsi = t114;

    // 0x141c3d421: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3099;

    // 0x141c3d425: mov r10, qword ptr [rbp - 0x68]
    r10 = v3072;

    // 0x141c3d43d: mov r15, rbx
    r15 = v4781;

    // 0x141c3d440: mov r8, rbx
    r8 = v4781;

    // 0x141c3d44a: mov rcx, r15
    rcx = v5756;

    // 0x141c3d451: mov r13, r15
    r13 = v5756;

    // 0x141c3d458: shr r13, cl
    r13 = v5771;

    // 0x141c3d465: mov r10, qword ptr [rbp - 0x30]
    r10 = v3153;

    // 0x141c3d471: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3452;

    // 0x141c3d475: mov r10, qword ptr [rbp - 0x58]
    r10 = v3613;

    // 0x141c3d479: mov r12, qword ptr [rbp - 0x50]
    r12 = v4057;

    // 0x141c3d4aa: mov r15, rbx
    r15 = v4781;

    // 0x141c3d4b4: mov rcx, r15
    rcx = v5860;

    // 0x141c3d4bb: mov r13, r15
    r13 = v5860;

    // 0x141c3d4cf: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4168;

    // 0x141c3d505: mov r11, r8
    r11 = v5747;

    // 0x141c3d50f: mov rcx, r11
    rcx = v5944;

    // 0x141c3d516: mov r13, r11
    r13 = v5944;

    // 0x141c3d52a: sub r13, qword ptr [rbp - 0xa8]
    r13 = t115;

    // 0x141c3d531: sub r13, rdi
    r13 = t116;

    // 0x141c3d534: sub r13, r14
    r13 = v5999;

    // 0x141c3d537: sub r13, rsi
    r13 = v6007;

    // 0x141c3d544: add rax, r13
    rax = t117;

    // 0x141c3d547: add rdx, qword ptr [rbp - 0x40]
    rdx = t118;

    // 0x141c3d54b: add rdx, rsi
    rdx = v6033;

    // 0x141c3d558: add rsi, rdx
    rsi = t119;

    // 0x141c3d56e: add rsi, rax
    rsi = v6051;

    // 0x141c3d575: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3051;

    // 0x141c3d58d: mov al, byte ptr [rbp - 2]
    rax = t120;

    // 0x141c3d590: or al, byte ptr [rbp - 3]
    rax = t121;

    // 0x141c3d593: mov cl, byte ptr [rbp - 1]
    rcx = t122;

    // 0x141c3d596: mov dil, byte ptr [rbp - 4]
    rdi = t123;

    // 0x141c3d59a: or cl, dil
    rcx = t122;

    // 0x141c3d59d: or cl, al
    rcx = t124;

    // 0x141c3d59f: mov r15, qword ptr [rbp - 0xb8]
    r15 = v4768;

    // 0x141c3d5a6: sub r15, r8
    r15 = t125;

    // 0x141c3d5a9: mov rax, r8
    rax = v5747;

    // 0x141c3d5b8: and cl, bl
    rcx = t126;

    // 0x141c3d5ba: mov r12, qword ptr [rbp - 0x18]
    r12 = v5682;

    // 0x141c3d5be: mov rdi, r12
    rdi = v6193;

    // 0x141c3d5c1: mov r11, qword ptr [rbp - 0x20]
    r11 = v5388;

    // 0x141c3d5c5: or rdi, r11
    rdi = v6197;

    // 0x141c3d5c8: mov r14, qword ptr [rbp - 0xb0]
    r14 = v5631;

    // 0x141c3d5cf: or rdi, r14
    rdi = v6199;

    // 0x141c3d5d2: or rdi, r10
    rdi = v6208;

    // 0x141c3d5d5: mov r8, qword ptr [rbp - 0x90]
    r8 = v4653;

    // 0x141c3d5dc: or r8, qword ptr [rbp - 0x38]
    r8 = t127;

    // 0x141c3d5e0: or r8, rdi
    r8 = t128;

    // 0x141c3d5e3: movzx r9d, cl
    r9 = t129;

    // 0x141c3d5e7: or rdi, r9
    rdi = t130;

    // 0x141c3d5ea: or r9, r14
    r9 = v6240;

    // 0x141c3d5ed: or r9, r11
    r9 = t131;

    // 0x141c3d5f0: mov r11, r9
    r11 = v6256;

    // 0x141c3d5f3: mov rbx, r15
    rbx = v6161;

    // 0x141c3d5f6: imul r11, r15
    r11 = t132;

    // 0x141c3d5fa: sub rsi, r11
    rsi = t133;

    // 0x141c3d607: add r13, rsi
    r13 = t134;

    // 0x141c3d60a: lea rsi, [r11 + rax]
    rsi = t135;

    // 0x141c3d60e: sub rbx, r11
    rbx = t136;

    // 0x141c3d615: add rsi, r13
    rsi = v6289;

    // 0x141c3d618: sub rbx, r13
    rbx = v6291;

    // 0x141c3d61f: add rbx, rsi
    rbx = v6303;

    // 0x141c3d622: mov r15, qword ptr [rbp - 0x88]
    r15 = v2673;

    // 0x141c3d629: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6086;

    // 0x141c3d652: or r11, r10
    r11 = v6378;

    // 0x141c3d659: mov rax, qword ptr [rbp - 0x100]
    rax = v3333;

    // 0x141c3d660: imul rax, r11
    rax = v6403;

    // 0x141c3d664: add rax, rsi
    rax = t137;

    // 0x141c3d66e: or rdx, qword ptr [rbp - 0xa0]
    rdx = v2835;

    // 0x141c3d684: mov rax, qword ptr [rbp - 0x98]
    rax = v3562;

    // 0x141c3d68f: or rdx, r14
    rdx = v6206;

    // 0x141c3d6a0: mov rcx, rdx
    rcx = v6459;

    // 0x141c3d6a7: add rcx, r13
    rcx = v6448;

    // 0x141c3d6b6: add r12, rdx
    r12 = v6479;

    // 0x141c3d6b9: add r12, qword ptr [rbp - 0xf0]
    r12 = v3999;

    // 0x141c3d6c4: add rax, rdx
    rax = v6479;

    // 0x141c3d6cc: add rcx, r12
    rcx = v6517;

    // 0x141c3d6cf: sub rax, r12
    rax = v6509;

    // 0x141c3d6d6: add rax, rcx
    rax = v6521;

    // 0x141c3d6e0: mov rax, qword ptr [rbp - 0xd8]
    rax = v4783;

    // 0x141c3d6e7: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4822;

    // 0x141c3d6ee: sub rax, rcx
    rax = t138;

    // 0x141c3d6f1: imul r8, rax
    r8 = t139;

    // 0x141c3d6f5: add r8, rcx
    r8 = t140;

    // 0x141c3d6ff: imul r11, qword ptr [rbp - 0x110]
    r11 = v3352;

    // 0x141c3d707: add r11, rsi
    r11 = t141;

    // 0x141c3d711: mov r12, r15
    r12 = v6331;

    // 0x141c3d714: mov rax, qword ptr [rbp - 0x108]
    rax = v3373;

    // 0x141c3d71b: add rax, qword ptr [rbp - 0x68]
    rax = t142;

    // 0x141c3d71f: imul rdi, rax
    rdi = t143;

    // 0x141c3d72d: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3181;

    // 0x141c3d737: add rdi, rsi
    rdi = t144;

    // 0x141c3d74b: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4809;

    // 0x141c3d752: sub r13, rdi
    r13 = v6669;

    // 0x141c3d75a: mov r11, qword ptr [rbp - 0xe8]
    r11 = v4796;

    // 0x141c3d761: sbb r11, r8
    r11 = v6681;

    // 0x141c3d764: mov al, byte ptr [rbp - 0x58]
    rax = t145;

    // 0x141c3d767: and al, byte ptr [rbp - 0xc]
    rax = t145;

    // 0x141c3d76a: and al, byte ptr [rbp - 0x28]
    rax = t145;

    // 0x141c3d770: mov rax, qword ptr [rbp - 0x48]
    rax = v3502;

    // 0x141c3d77c: mov r10, qword ptr [rbp - 0x78]
    r10 = v4649;

    // 0x141c3d785: mov r15b, byte ptr [rbp - 1]
    r15 = t146;

    // 0x141c3d789: or r15b, byte ptr [rbp - 2]
    r15 = t147;

    // 0x141c3d78d: mov al, byte ptr [rbp - 3]
    rax = t148;

    // 0x141c3d790: or al, byte ptr [rbp - 4]
    rax = t148;

    // 0x141c3d793: or al, r15b
    rax = t149;

    // 0x141c3d796: and al, byte ptr [rbp - 0x60]
    rax = t150;

    // 0x141c3d79c: movzx eax, al
    rax = t151;

    // 0x141c3d79f: or rax, rdx
    rax = t152;

    // 0x141c3d7a9: add rdx, r11
    rdx = v6793;

    // 0x141c3d7ac: add rax, rdi
    rax = v6667;

    // 0x141c3d7d2: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3394;

    // 0x141c3d7d9: imul r9, rdi
    r9 = t153;

    // 0x141c3d7dd: sub rax, r9
    rax = t154;

    // 0x141c3d7ea: add rdx, rax
    rdx = t155;

    // 0x141c3d7ed: mov rax, rdi
    rax = v6865;

    // 0x141c3d7f0: sub rax, r9
    rax = t156;

    // 0x141c3d7f3: add r9, rsi
    r9 = t157;

    // 0x141c3d7f6: mov r10, qword ptr [rbp - 0x18]
    r10 = v5682;

    // 0x141c3d7fe: sub rax, rdx
    rax = v6891;

    // 0x141c3d801: add r9, rdx
    r9 = v6899;

    // 0x141c3d804: mov r11, qword ptr [rbp - 0x50]
    r11 = v6075;

    // 0x141c3d80c: add r9, rax
    r9 = v6921;

    // 0x141c3d83a: add rcx, rax
    rcx = v6966;

    // 0x141c3d84f: mov r8, qword ptr [rbp - 0x90]
    r8 = v4653;

    // 0x141c3d856: imul rax, r8
    rax = v6997;

    // 0x141c3d864: imul r8, rcx
    r8 = v7005;

    // 0x141c3d875: imul rcx, qword ptr [rbp - 0x38]
    rcx = t158;

    // 0x141c3d87a: sub r8, rcx
    r8 = t159;

    // 0x141c3d887: add rdx, r8
    rdx = t160;

    // 0x141c3d88a: imul rdx, qword ptr [rbp - 0x20]
    rdx = v7035;

    // 0x141c3d88f: sub r8, rdx
    r8 = t161;

    // 0x141c3d89c: add rsi, r8
    rsi = t162;

    // 0x141c3d8a3: sub r8, rsi
    r8 = v7047;

    // 0x141c3d8b0: add rdi, r8
    rdi = t163;

    // 0x141c3d8b7: sub r8, rdi
    r8 = v7069;

    // 0x141c3d8ba: mov r9, r8
    r9 = v7091;

    // 0x141c3d8c7: add r8, r9
    r8 = t164;

    // 0x141c3d8d2: add rax, rcx
    rax = t165;

    // 0x141c3d8d5: add rax, rdx
    rax = t166;

    // 0x141c3d8d8: add rax, rsi
    rax = v7131;

    // 0x141c3d8db: add rax, rdi
    rax = v7139;

    // 0x141c3d8de: add rax, r8
    rax = v7147;

    // 0x141c3d8eb: add rcx, rax
    rcx = t167;

    // 0x141c3d8ee: add rcx, qword ptr [rbp - 0x30]
    rcx = t168;

    // 0x141c3d8f9: pop rbp
    rbp = v2057;

    // 0x141051c4d: mov rbp, rsp
    rbp = v7194;

    // 0x141051c57: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141051c5f: mov rsi, qword ptr [r12 + 0x198]
    rsi = v6978;

    // 0x141051c86: mov r8, rcx
    r8 = v7246;

    // 0x141051c90: mov r10, r9
    r10 = v7250;

    // 0x141051c96: mov rax, r10
    rax = v7254;

    // 0x141051cb0: add rdi, rcx
    rdi = v7286;

    // 0x141051cc4: mov rax, r10
    rax = v7254;

    // 0x141051ce2: add rdi, rcx
    rdi = v7357;

    // 0x141051d16: mov rax, r10
    rax = v7254;

    // 0x141051d41: add rdi, rcx
    rdi = v7482;

    // 0x141051d48: mov rax, qword ptr [r12 + 0x100]
    rax = v6576;

    // 0x141051d50: add rax, rbx
    rax = t169;

    // 0x141051d77: mov rdi, rsi
    rdi = v7218;

    // 0x141051d81: mov rsi, rcx
    rsi = v7574;

    // 0x141051d8b: mov rax, rdx
    rax = v7216;

    // 0x141051db2: mov rsi, rdx
    rsi = v7626;

    // 0x141051dcb: mov r8, rdx
    r8 = v7660;

    // 0x141051de2: sub rcx, rsi
    rcx = v7684;

    // 0x141051df2: mov rdi, rax
    rdi = v7702;

    // 0x141051df5: mov rax, qword ptr [r12 + 0xf0]
    rax = v6541;

    // 0x141051e10: mov r12, rax
    r12 = v7712;

    // 0x141051e24: mov rsi, rdx
    rsi = v7761;

    // 0x141051e32: mov rcx, r14
    rcx = v7774;

    // 0x141051e40: add rcx, r11
    rcx = v7787;

    // 0x141051e43: mov rbx, rcx
    rbx = v7791;

    // 0x141051e46: add rcx, rsi
    rcx = v7767;

    // 0x141051ead: mov r12, qword ptr [rbp - 0x98]
    r12 = v7712;

    // 0x141051eb4: mov rax, r12
    rax = v7950;

    // 0x141051eca: mov rax, r8
    rax = v7833;

    // 0x141051f58: or rdi, rax
    rdi = v8238;

    // 0x141051f65: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7218;

    // 0x141051f7f: mov rbx, qword ptr [rbp - 0x30]
    rbx = v7660;

    // 0x141051f88: imul rax, rcx
    rax = v8273;

    // 0x141051f9d: mov rax, qword ptr [rbp - 0x78]
    rax = v7626;

    // 0x141051fa1: add rax, r9
    rax = v7250;

    // 0x141051fab: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6618;

    // 0x141051fb2: mov r10, qword ptr [rsi + 0x158]
    r10 = v6646;

    // 0x141051fb9: sub r9, r10
    r9 = t170;

    // 0x141051fc3: mov rax, rcx
    rax = v8292;

    // 0x141051fc6: imul rax, r9
    rax = v8350;

    // 0x141051fde: sub r9, r8
    r9 = t171;

    // 0x141051feb: add rax, r9
    rax = t172;

    // 0x141051fee: imul rax, rcx
    rax = v8405;

    // 0x141051ff2: add r8, r10
    r8 = t173;

    // 0x141051ff5: add r8, rax
    r8 = t174;

    // 0x14105202e: add r8, rax
    r8 = v8446;

    // 0x141052063: mov r9, rdx
    r9 = v8254;

    // 0x141052069: sub rax, rcx
    rax = v8534;

    // 0x141052079: mov rax, qword ptr [rsi + 0xa8]
    rax = v2315;

    // 0x141052087: add r8, rcx
    r8 = v8573;

    // 0x14105208a: mov rcx, rbx
    rcx = v8283;

    // 0x141052091: add r8, rdx
    r8 = v8581;

    // 0x1410520a0: mov r13, r12
    r13 = v7950;

    // 0x1410520a6: mov rdx, r12
    rdx = v7950;

    // 0x1410520a9: mov r10, r12
    r10 = v7950;

    // 0x1410520ba: mov rax, r8
    rax = v8643;

    // 0x1410520c8: mov rsi, r14
    rsi = v8656;

    // 0x1410520da: add rsi, rbx
    rsi = v8669;

    // 0x1410520dd: mov rbx, rsi
    rbx = v8684;

    // 0x1410520e0: add rsi, rax
    rsi = v8649;

    // 0x1410520f1: add r10, rdi
    r10 = v8245;

    // 0x141052144: mov r9, rsi
    r9 = v8694;

    // 0x14105214b: mov rdi, rsi
    rdi = v8694;

    // 0x1410521bb: mov rax, qword ptr [rbp - 0x98]
    rax = v7712;

    // 0x1410521d6: mov r9, qword ptr [rbp - 0x48]
    r9 = v8786;

    // 0x1410521da: mov rdx, r9
    rdx = v9103;

    // 0x1410521e3: mov r8, qword ptr [rbp - 0x10]
    r8 = v8768;

    // 0x141052249: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7459;

    // 0x141052250: mov r12, qword ptr [rbp - 0x18]
    r12 = v7248;

    // 0x141052262: mov r15, qword ptr [rbp - 0x80]
    r15 = v7218;

    // 0x141052269: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7386;

    // 0x14105226d: add rcx, rdx
    rcx = v9349;

    // 0x141052280: mov r11, qword ptr [rbp - 0x90]
    r11 = v7574;

    // 0x14105228b: mov rax, qword ptr [rbp - 0x68]
    rax = v7511;

    // 0x14105228f: sub rax, rcx
    rax = v9383;

    // 0x141052292: sub rax, rdx
    rax = v9385;

    // 0x141052295: mov rsi, rax
    rsi = v9393;

    // 0x141052298: add rdx, qword ptr [rbp - 0x70]
    rdx = v7404;

    // 0x14105229c: add rdx, rcx
    rdx = v9403;

    // 0x1410522b1: add rax, rsi
    rax = v9421;

    // 0x1410522bb: mov rbx, qword ptr [rbp - 0x88]
    rbx = v6618;

    // 0x1410522d0: mov rsi, r14
    rsi = v9454;

    // 0x1410522da: mov rcx, rsi
    rcx = v9467;

    // 0x1410522e1: mov rdx, rsi
    rdx = v9467;

    // 0x1410522f5: mov r8, r14
    r8 = v9454;

    // 0x1410522ff: mov rcx, r8
    rcx = v9507;

    // 0x141052306: mov r9, r8
    r9 = v9507;

    // 0x141052328: mov rdi, r14
    rdi = v9454;

    // 0x141052332: mov rcx, rdi
    rcx = v9569;

    // 0x141052339: mov rax, rdi
    rax = v9569;

    // 0x141052357: mov rdi, r14
    rdi = v9454;

    // 0x141052361: mov rcx, rdi
    rcx = v9627;

    // 0x141052368: mov r8, rdi
    r8 = v9627;

    // 0x1410523c0: mov r8, r14
    r8 = v9454;

    // 0x1410523ca: mov rcx, r8
    rcx = v9747;

    // 0x1410523d1: mov r9, r8
    r9 = v9747;

    // 0x1410523f7: mov r10, rdx
    r10 = v9811;

    // 0x1410523fa: mov rcx, qword ptr [rbx + 0x50]
    rcx = v2054;

    // 0x141052408: mov r9, rcx
    r9 = v9815;

    // 0x14105240b: mov r8, rcx
    r8 = v9815;

    // 0x14105240e: xor r9, rdi
    r9 = t175;

    // 0x141052411: imul r9, rdi
    r9 = t176;

    // 0x141052415: mov rcx, r9
    rcx = v9830;

    // 0x141052418: shr rcx, 0x3c
    rcx = t177;

    // 0x14105241c: mov rdx, r9
    rdx = v9830;

    // 0x14105241f: shr rdx, 0x20
    rdx = t178;

    // 0x141052423: shr rdx, cl
    rdx = t179;

    // 0x141052429: mov r13, r10
    r13 = v9859;

    // 0x141052430: xor rdx, r9
    rdx = t180;

    // 0x141052433: imul rdx, rdi
    rdx = t181;

    // 0x141052441: mov rdi, r8
    rdi = v9821;

    // 0x141052444: xor rdi, rsi
    rdi = t182;

    // 0x141052447: imul rdi, rsi
    rdi = t183;

    // 0x14105244b: mov rcx, rdi
    rcx = v9901;

    // 0x14105244e: shr rcx, 0x3c
    rcx = t184;

    // 0x141052452: mov r9, rdi
    r9 = v9901;

    // 0x141052455: shr r9, 0x20
    r9 = t185;

    // 0x141052459: shr r9, cl
    r9 = t186;

    // 0x14105245c: xor r9, rdi
    r9 = t187;

    // 0x14105245f: imul r9, rsi
    r9 = t188;

    // 0x141052463: xor r9, rdx
    r9 = t189;

    // 0x141052470: xor rsi, r9
    rsi = t190;

    // 0x14105247d: mov r10, r8
    r10 = v9821;

    // 0x141052480: xor r10, r9
    r10 = t191;

    // 0x141052483: imul r10, r9
    r10 = t192;

    // 0x141052487: mov rcx, r10
    rcx = v9968;

    // 0x14105248a: shr rcx, 0x3c
    rcx = t193;

    // 0x14105248e: mov rdi, r10
    rdi = v9968;

    // 0x141052491: shr rdi, 0x20
    rdi = t194;

    // 0x141052495: shr rdi, cl
    rdi = t195;

    // 0x141052498: xor rdi, r10
    rdi = t196;

    // 0x14105249b: imul rdi, r9
    rdi = t197;

    // 0x14105249f: xor rdi, rdx
    rdi = t198;

    // 0x1410524ac: mov r10, r8
    r10 = v9821;

    // 0x1410524b6: xor r10, r9
    r10 = t199;

    // 0x1410524b9: imul r10, r9
    r10 = t200;

    // 0x1410524bd: mov rcx, r10
    rcx = v10037;

    // 0x1410524c0: shr rcx, 0x3c
    rcx = t201;

    // 0x1410524c4: mov rbx, r10
    rbx = v10037;

    // 0x1410524c7: shr rbx, 0x20
    rbx = t202;

    // 0x1410524cb: shr rbx, cl
    rbx = t203;

    // 0x1410524d8: xor rcx, rdi
    rcx = t204;

    // 0x1410524db: or rcx, rsi
    rcx = t205;

    // 0x1410524de: xor rbx, r10
    rbx = t206;

    // 0x1410524e1: imul rbx, r9
    rbx = t207;

    // 0x1410524e5: xor rbx, rdx
    rbx = t208;

    // 0x1410524f2: xor rdi, rbx
    rdi = t209;

    // 0x1410524fc: mov r13, r15
    r13 = v9340;

    // 0x1410524ff: mov r15, r12
    r15 = v9332;

    // 0x141052513: sub rsi, rax
    rsi = v10137;

    // 0x14105251d: or rdi, rcx
    rdi = t210;

    // 0x141052520: sete r9b
    r9 = t211;

    // 0x141052524: mov rbx, r9
    rbx = v10165;

    // 0x141052531: mov r9, r8
    r9 = v9821;

    // 0x141052534: xor r9, rdi
    r9 = t212;

    // 0x141052537: imul r9, rdi
    r9 = t213;

    // 0x14105253b: mov rcx, r9
    rcx = v10180;

    // 0x14105253e: shr rcx, 0x3c
    rcx = t214;

    // 0x141052542: mov r10, r9
    r10 = v10180;

    // 0x141052545: shr r10, 0x20
    r10 = t215;

    // 0x141052549: shr r10, cl
    r10 = t216;

    // 0x141052553: xor r10, r9
    r10 = t217;

    // 0x141052556: imul r10, rdi
    r10 = t218;

    // 0x14105255a: xor r10, rdx
    r10 = t219;

    // 0x14105255d: add rsi, rax
    rsi = v10109;

    // 0x141052560: sub r10, rsi
    r10 = v10238;

    // 0x14105256d: add r15, r10
    r15 = t220;

    // 0x14105257a: mov rdi, r14
    rdi = v9454;

    // 0x141052584: mov rcx, rdi
    rcx = v10282;

    // 0x14105258b: mov rdx, rdi
    rdx = v10282;

    // 0x141052599: add r15, rsi
    r15 = v10245;

    // 0x1410525ad: mov rdi, r14
    rdi = v9454;

    // 0x1410525b7: mov rcx, rdi
    rcx = v10345;

    // 0x1410525be: mov rax, rdi
    rax = v10345;

    // 0x1410525d5: mov r11, r13
    r11 = v10115;

    // 0x1410525e2: sub rsi, r15
    rsi = v10396;

    // 0x1410525f0: mov r8, rsi
    r8 = v10419;

    // 0x141052611: mov rsi, r14
    rsi = v9454;

    // 0x14105261b: mov rcx, rsi
    rcx = v10457;

    // 0x141052622: mov rdi, rsi
    rdi = v10457;

    // 0x141052643: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6618;

    // 0x14105264a: mov rdx, qword ptr [rcx]
    rdx = v6333;

    // 0x141052651: mov r12, qword ptr [rcx + 8]
    r12 = v6323;

    // 0x141052655: mov rdx, qword ptr [rcx + 0x30]
    rdx = v6409;

    // 0x14105265d: mov rdx, qword ptr [rcx + 0x88]
    rdx = v2058;

    // 0x14105266b: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v2051;

    // 0x141052679: mov rdx, qword ptr [rcx + 0xf8]
    rdx = v2053;

    // 0x141052687: mov rdx, qword ptr [rcx + 0x120]
    rdx = v6599;

    // 0x141052695: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x1410526a3: mov rdx, qword ptr [rcx + 0x168]
    rdx = v6818;

    // 0x1410526b1: mov rdx, qword ptr [rcx + 0x160]
    rdx = v6810;

    // 0x1410526bf: mov rdx, qword ptr [rcx + 0x170]
    rdx = v6935;

    // 0x1410526d7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7294;

    // 0x1410526eb: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7365;

    // 0x141052701: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7490;

    // 0x141052722: mov rsi, r14
    rsi = v9454;

    // 0x141052733: mov rcx, rsi
    rcx = v10720;

    // 0x14105273a: mov rdi, rsi
    rdi = v10720;

    // 0x141052744: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7809;

    // 0x141052748: mov r9, qword ptr [rbp - 0xa0]
    r9 = v8327;

    // 0x14105274f: mov rbx, qword ptr [rbp - 0x118]
    rbx = v8725;

    // 0x141052771: sete r10b
    r10 = t221;

    // 0x14105278d: mov rcx, r14
    rcx = v10809;

    // 0x141052794: mov r9, r14
    r9 = v10809;

    // 0x1410527a8: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v8306;

    // 0x1410527b4: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8371;

    // 0x1410527bb: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v8348;

    // 0x1410527d8: mov rdx, r9
    rdx = v10878;

    // 0x1410527db: sub rdx, r15
    rdx = v10896;

    // 0x1410527de: mov rsi, r8
    rsi = v10423;

    // 0x1410527e8: sub rdx, r8
    rdx = v10898;

    // 0x1410527f5: mov rbx, qword ptr [rbp - 0x98]
    rbx = v7712;

    // 0x1410527fc: mov r9, rbx
    r9 = v10929;

    // 0x1410527ff: xor r9, rdi
    r9 = v10927;

    // 0x141052806: mov rcx, r9
    rcx = v10940;

    // 0x14105280d: mov rax, r9
    rax = v10940;

    // 0x141052835: mov rdi, rbx
    rdi = v10929;

    // 0x141052838: xor rdi, rdx
    rdi = v10990;

    // 0x14105283f: mov rcx, rdi
    rcx = v11001;

    // 0x141052846: mov r9, rdi
    r9 = v11001;

    // 0x14105287a: add r11, r15
    r11 = v10315;

    // 0x141052887: sub rsi, r11
    rsi = v11098;

    // 0x1410528b3: mov r9, rbx
    r9 = v10929;

    // 0x1410528b6: mov rdx, rbx
    rdx = v10929;

    // 0x1410528b9: xor r9, rdi
    r9 = v11146;

    // 0x1410528c0: mov rcx, r9
    rcx = v11159;

    // 0x1410528c7: mov rbx, r9
    rbx = v11159;

    // 0x1410528db: mov r13, qword ptr [rbp - 0xc8]
    r13 = v8425;

    // 0x141052913: mov r9, rdx
    r9 = v11150;

    // 0x141052916: xor r9, rdi
    r9 = v11235;

    // 0x14105291d: mov rcx, r9
    rcx = v11246;

    // 0x141052924: mov rbx, r9
    rbx = v11246;

    // 0x141052938: mov r13, qword ptr [rbp - 0xc0]
    r13 = v8595;

    // 0x14105293f: mov r10, qword ptr [rbp - 0x108]
    r10 = v9433;

    // 0x141052974: xor rdx, rdi
    rdx = v11326;

    // 0x14105297b: mov rcx, rdx
    rcx = v11335;

    // 0x141052982: mov r10, rdx
    r10 = v11335;

    // 0x14105299d: mov rax, r10
    rax = v11375;

    // 0x1410529a0: sub rax, r15
    rax = v11393;

    // 0x1410529a3: sub rax, qword ptr [rbp - 0xd8]
    rax = v11395;

    // 0x1410529aa: sub rax, r8
    rax = v11403;

    // 0x1410529ad: sub rax, rsi
    rax = v11411;

    // 0x1410529bd: add r11, qword ptr [rbp - 0x70]
    r11 = v10516;

    // 0x1410529c1: add r11, rsi
    r11 = v11437;

    // 0x1410529d6: mov r10, rax
    r10 = v11469;

    // 0x1410529d9: add r11, rcx
    r11 = v11445;

    // 0x1410529ed: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7218;

    // 0x141052a03: mov r11, rdx
    r11 = v11503;

    // 0x141052a0c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10662;

    // 0x141052a13: sub r12, rdx
    r12 = v10529;

    // 0x141052a16: mov rcx, r12
    rcx = v11550;

    // 0x141052a19: mov r9, qword ptr [rbp - 0x50]
    r9 = v9859;

    // 0x141052a21: add rdx, rcx
    rdx = v11562;

    // 0x141052a24: mov rsi, qword ptr [rbp - 0x78]
    rsi = v8560;

    // 0x141052a28: sub rsi, rdx
    rsi = v11574;

    // 0x141052a2e: mov rbx, qword ptr [rbp - 0x58]
    rbx = v10119;

    // 0x141052a36: add rcx, rax
    rcx = v11594;

    // 0x141052a39: sub r12, rcx
    r12 = v11550;

    // 0x141052a3c: mov rsi, r12
    rsi = v11606;

    // 0x141052a3f: mov r14, qword ptr [rbp - 0x28]
    r14 = v10209;

    // 0x141052a47: mov r8, qword ptr [rbp - 0xe0]
    r8 = v9454;

    // 0x141052a4e: sub r8, rdx
    r8 = v11622;

    // 0x141052a51: sub r8, rax
    r8 = v11624;

    // 0x141052a54: sub r8, rsi
    r8 = v11632;

    // 0x141052a57: mov r15, qword ptr [rbp - 0x48]
    r15 = v10406;

    // 0x141052a67: add rcx, rdi
    rcx = v11656;

    // 0x141052a6a: sub r12, rdi
    r12 = v11606;

    // 0x141052a6d: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v9821;

    // 0x141052a74: sub rdi, rdx
    rdi = v11674;

    // 0x141052a77: sub rdi, rax
    rdi = v11676;

    // 0x141052a7a: sub rdi, rsi
    rdi = v11684;

    // 0x141052a7d: sub rdi, r8
    rdi = v11692;

    // 0x141052a80: mov rax, r12
    rax = v11666;

    // 0x141052a83: mov rdx, qword ptr [rbp - 0x40]
    rdx = v11057;

    // 0x141052a8b: add rcx, rax
    rcx = v11712;

    // 0x141052a8e: sub rdi, rax
    rdi = v11700;

    // 0x141052a91: sub r12, rax
    r12 = v11666;

    // 0x141052a94: mov rsi, qword ptr [rbp - 0x20]
    rsi = v11108;

    // 0x141052a9c: add rcx, rdi
    rcx = v11742;

    // 0x141052a9f: sub r12, rdi
    r12 = v11732;

    // 0x141052aa2: mov rdi, r10
    rdi = v11480;

    // 0x141052aad: add r12, rcx
    r12 = v11746;

    // 0x141052abd: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7216;

    // 0x141052ac4: mov r11, qword ptr [rbp - 0xf0]
    r11 = v10596;

    // 0x141052acb: sub rcx, r11
    rcx = t222;

    // 0x141052ace: add rcx, rax
    rcx = t223;

    // 0x141052ad1: mov r8, qword ptr [rbp - 0x18]
    r8 = v10531;

    // 0x141052ad5: sub r8, r11
    r8 = t224;

    // 0x141052ad8: mov r10, rbx
    r10 = v11592;

    // 0x141052adb: or r10, r15
    r10 = v11648;

    // 0x141052ade: or r14, r9
    r14 = v11560;

    // 0x141052ae8: or r10, rdx
    r10 = v11710;

    // 0x141052aeb: or r10, r14
    r10 = v11835;

    // 0x141052aee: mov rax, r10
    rax = v11860;

    // 0x141052af5: sub rcx, rax
    rcx = v11808;

    // 0x141052b02: add rdx, rcx
    rdx = t225;

    // 0x141052b05: lea rcx, [rax + r11]
    rcx = v11798;

    // 0x141052b09: sub r8, rax
    r8 = v11818;

    // 0x141052b10: add rcx, rdx
    rcx = v11891;

    // 0x141052b13: mov rax, r8
    rax = v11893;

    // 0x141052b16: sub rax, rdx
    rax = v11913;

    // 0x141052b1d: add rax, rcx
    rax = v11905;

    // 0x141052b24: mov r14, qword ptr [rbp - 0x10]
    r14 = v10662;

    // 0x141052b2b: mov r15, qword ptr [rbp - 0xf8]
    r15 = v10544;

    // 0x141052b32: or eax, r15d
    rax = t226;

    // 0x141052b35: lea r9d, [r14 + r15]
    r9 = t227;

    // 0x141052b39: mov ecx, r9d
    rcx = t227;

    // 0x141052b44: mov edi, r15d
    rdi = t228;

    // 0x141052b47: and edi, esi
    rdi = t229;

    // 0x141052b49: and ecx, esi
    rcx = t230;

    // 0x141052b4e: mov r11, r15
    r11 = v11950;

    // 0x141052b51: shr r11, 0x16
    r11 = t231;

    // 0x141052b55: mov ebx, r11d
    rbx = t232;

    // 0x141052b58: and ebx, esi
    rbx = t233;

    // 0x141052b5a: mov r8, r14
    r8 = v11946;

    // 0x141052b61: lea eax, [r8 + r11]
    rax = t234;

    // 0x141052b65: or r11d, r8d
    r11 = t235;

    // 0x141052b75: seta r13b
    r13 = t236;

    // 0x141052b79: add eax, edx
    rax = t234;

    // 0x141052b7b: mov ecx, eax
    rcx = t234;

    // 0x141052b7d: and ecx, esi
    rcx = t237;

    // 0x141052b82: sub eax, r13d
    rax = t238;

    // 0x141052b85: and esi, eax
    rsi = t239;

    // 0x141052b87: shl rax, 0x16
    rax = t240;

    // 0x141052b8b: or r9, rax
    r9 = v12118;

    // 0x141052b92: shr r15, 0x2c
    r15 = t241;

    // 0x141052b99: or edi, r15d
    rdi = t242;

    // 0x141052bc4: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v11482;

    // 0x141052bcb: lea rdx, [r8 + rcx + 0x95a35]
    rdx = t243;

    // 0x141052bd7: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6618;

    // 0x141052be5: mov rdx, qword ptr [rbp - 0x18]
    rdx = v11927;

    // 0x141052bed: mov r12, rcx
    r12 = v12243;

    // 0x141052bf0: seta al
    rax = t244;

    // 0x141052bf3: add r11d, r13d
    r11 = t245;

    // 0x141052bf6: neg r11d
    r11 = t246;

    // 0x141052c02: sete cl
    rcx = t247;

    // 0x141052c05: and ecx, r13d
    rcx = t248;

    // 0x141052c08: or ecx, eax
    rcx = t249;

    // 0x141052c0a: add ecx, edi
    rcx = t250;

    // 0x141052c0c: add r14d, r15d
    r14 = t251;

    // 0x141052c0f: add r14d, ebx
    r14 = t251;

    // 0x141052c12: sub r14d, ecx
    r14 = t252;

    // 0x141052c1f: and rcx, r9
    rcx = t253;

    // 0x141052c22: shl r14, 0x2c
    r14 = t254;

    // 0x141052c26: or rcx, r14
    rcx = t255;

    // 0x141052c29: mov r11, qword ptr [rbp - 0x20]
    r11 = v11108;

    // 0x141052c2d: mov rax, r11
    rax = v12392;

    // 0x141052c30: mov rbx, qword ptr [rbp - 0x38]
    rbx = v11480;

    // 0x141052c34: or rax, rbx
    rax = v12396;

    // 0x141052c37: or rax, r10
    rax = v11860;

    // 0x141052c3a: mov rdx, qword ptr [rbp - 0x100]
    rdx = v10557;

    // 0x141052c41: sub rdx, rcx
    rdx = t256;

    // 0x141052c48: add rdx, rcx
    rdx = v12385;

    // 0x141052c5d: mov r9, qword ptr [rbp - 0x98]
    r9 = v7712;

    // 0x141052c72: mov rcx, r9
    rcx = v12447;

    // 0x141052c80: mov r9, qword ptr [rbp - 0x148]
    r9 = v9304;

    // 0x141052c87: add r9, rcx
    r9 = v12472;

    // 0x141052c8a: add rcx, qword ptr [rbp - 0x158]
    rcx = v8245;

    // 0x141052c91: mov r15, qword ptr [rbp - 0x58]
    r15 = v10119;

    // 0x141052c99: add rdx, r9
    rdx = v12492;

    // 0x141052c9c: sub rdi, r9
    rdi = v12468;

    // 0x141052c9f: sub rcx, r9
    rcx = v12482;

    // 0x141052ca2: mov r9, rdi
    r9 = v12504;

    // 0x141052caa: add rdx, r9
    rdx = v12522;

    // 0x141052cad: sub rcx, r9
    rcx = v12512;

    // 0x141052cb0: sub rdi, r9
    rdi = v12504;

    // 0x141052cb3: mov r14, qword ptr [rbp - 0x48]
    r14 = v10406;

    // 0x141052cbb: add rdx, rcx
    rdx = v12552;

    // 0x141052cbe: sub rdi, rcx
    rdi = v12542;

    // 0x141052cc1: mov rsi, qword ptr [rbp - 0x40]
    rsi = v11057;

    // 0x141052cc5: mov rcx, rsi
    rcx = v12572;

    // 0x141052cc8: or rcx, r11
    rcx = v12392;

    // 0x141052ccb: or rcx, rbx
    rcx = v12396;

    // 0x141052cd2: add rdi, rdx
    rdi = v12556;

    // 0x141052cdd: mov rdx, qword ptr [rbp - 0x110]
    rdx = v10583;

    // 0x141052ce4: mov rcx, rdx
    rcx = v12613;

    // 0x141052cea: mov cl, bl
    rcx = t257;

    // 0x141052cec: sub rdx, rcx
    rdx = t258;

    // 0x141052cf3: add rdx, rcx
    rdx = v12619;

    // 0x141052d08: mov rax, qword ptr [rbp - 0x120]
    rax = v10622;

    // 0x141052d17: mov r10, qword ptr [rbp - 0x128]
    r10 = v10609;

    // 0x141052d21: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7218;

    // 0x141052d36: mov r13, rdx
    r13 = v12678;

    // 0x141052d39: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7660;

    // 0x141052d3f: or rcx, r11
    rcx = v12693;

    // 0x141052d59: or r11, rcx
    r11 = v12713;

    // 0x141052d6d: or rcx, r11
    rcx = v12745;

    // 0x141052d70: mul rcx
    rax = v12658;

    // 0x141052d73: imul rcx, r10
    rcx = v12670;

    // 0x141052d77: add rcx, rdx
    rcx = v12789;

    // 0x141052daa: mov rdi, qword ptr [rbp - 0x138]
    rdi = v10635;

    // 0x141052db1: mov rdx, qword ptr [rbp - 0x130]
    rdx = v10679;

    // 0x141052db8: sub rdi, rdx
    rdi = v12858;

    // 0x141052dbb: mov rax, qword ptr [rbp - 0xb0]
    rax = v11835;

    // 0x141052dc2: or rax, r15
    rax = v12490;

    // 0x141052dc9: add rdx, rax
    rdx = v12879;

    // 0x141052dcc: mov r10, rax
    r10 = v12879;

    // 0x141052dcf: mov rax, qword ptr [rbp - 0x78]
    rax = v8560;

    // 0x141052dd3: sub rax, rdx
    rax = v12893;

    // 0x141052dd6: mov r9, rdx
    r9 = v12883;

    // 0x141052de0: add r10, rcx
    r10 = v12913;

    // 0x141052de3: sub rdi, r10
    rdi = v12862;

    // 0x141052de6: mov rdx, qword ptr [rbp - 0x140]
    rdx = v10570;

    // 0x141052ded: sub rdx, r9
    rdx = v12933;

    // 0x141052df4: sub rdx, rcx
    rdx = v12935;

    // 0x141052df7: mov rcx, rdi
    rcx = v12925;

    // 0x141052dfa: mov r10, rsi
    r10 = v12572;

    // 0x141052e01: add rax, rcx
    rax = v12957;

    // 0x141052e04: sub rdx, rcx
    rdx = v12945;

    // 0x141052e07: sub rdi, rcx
    rdi = v12925;

    // 0x141052e0a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v11108;

    // 0x141052e12: add rax, rdx
    rax = v12987;

    // 0x141052e15: mov rcx, rdi
    rcx = v12977;

    // 0x141052e18: sub rcx, rdx
    rcx = v12999;

    // 0x141052e1b: mov rbx, qword ptr [rbp - 0x38]
    rbx = v11480;

    // 0x141052e23: add rcx, rax
    rcx = v12991;

    // 0x141052e2e: mov rdx, qword ptr [rbp - 0x150]
    rdx = v9692;

    // 0x141052e35: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10878;

    // 0x141052e50: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v11375;

    // 0x141052e5a: sub rcx, rax
    rcx = v13062;

    // 0x141052e5d: mov rdi, rcx
    rdi = v13070;

    // 0x141052e6d: add rdx, qword ptr [rbp - 0x70]
    rdx = t259;

    // 0x141052e71: add rdx, rax
    rdx = v13090;

    // 0x141052e7e: add rax, rdx
    rax = t260;

    // 0x141052e85: add rax, rcx
    rax = v13108;

    // 0x141052e90: mov rax, qword ptr [rbp - 0x50]
    rax = v9859;

    // 0x141052eb0: add rax, rcx
    rax = v13151;

    // 0x141052eb7: sub rcx, rax
    rcx = v13147;

    // 0x141052ec4: add rdx, rcx
    rdx = v13173;

    // 0x141052ecc: sub rcx, rdx
    rcx = v13165;

    // 0x141052ed9: add rdi, rcx
    rdi = v13195;

    // 0x141052ee0: sub rcx, rdi
    rcx = v13187;

    // 0x141052eed: add r9, rcx
    r9 = v13217;

    // 0x141052ef4: sub rcx, r9
    rcx = v13209;

    // 0x141052f01: add r10, rcx
    r10 = v13239;

    // 0x141052f08: sub rcx, r10
    rcx = v13231;

    // 0x141052f15: add r11, rcx
    r11 = v13261;

    // 0x141052f1c: add r8, qword ptr [rbp - 0xd0]
    r8 = v7216;

    // 0x141052f23: add r8, rax
    r8 = v13275;

    // 0x141052f26: add r8, rdx
    r8 = v13283;

    // 0x141052f29: add r8, rdi
    r8 = v13291;

    // 0x141052f2c: add r8, r9
    r8 = v13299;

    // 0x141052f2f: add r8, r10
    r8 = v13307;

    // 0x141052f32: add r8, r11
    r8 = v13315;

    // 0x141052f42: add rax, qword ptr [rbp - 0x10]
    rax = t261;

    // 0x141052f4d: pop rbp
    rbp = v7189;

    // 0x14047b8c0: mov rsp, r12
    rsp = v12280;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11779;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12267;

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
    r9 = v12426;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12594;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6576;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12633;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6646;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13015;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13381;

    // 0x14014ff7b: mov rax, rcx
    rax = v13375;

    // 0x14014ff88: mov r10, rsi
    r10 = v13509;

    // 0x14014ff8b: imul r10, r8
    r10 = t262;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13517;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t263;

    // 0x14014ff96: mov rcx, r10
    rcx = v13517;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t264;

    // 0x14014ff9d: shr rbx, cl
    rbx = t265;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13431;

    // 0x14014ffa3: xor rbx, r10
    rbx = t266;

    // 0x14014ffa6: imul rbx, r8
    rbx = t267;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t268;

    // 0x14014ffb1: or rax, r9
    rax = v13405;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t269;

    // 0x14014ffc9: neg rcx
    rcx = t270;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t271;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t272;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t273;

    // 0x14014fff8: imul rdx, rbx
    rdx = t274;

    // 0x140150003: sub r9, rdx
    r9 = t275;

    // 0x140150006: mov rdx, rax
    rdx = v13573;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t276;
    *(uint8_t*)0x7fff001fee4e = t277;
    *(uint8_t*)0x7fff001fee4d = t278;
    *(uint8_t*)0x7fff001fee4c = t279;
    *(uint8_t*)0x7fff001fee4b = t280;
    *(uint8_t*)0x7fff001fee4a = t281;
    *(uint8_t*)0x7fff001fee49 = t282;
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
    *(uint8_t*)0x7fff001fee77 = t283;
    *(uint8_t*)0x7fff001fee76 = t284;
    *(uint8_t*)0x7fff001fee75 = t285;
    *(uint8_t*)0x7fff001fee74 = t286;
    *(uint8_t*)0x7fff001fee73 = t287;
    *(uint8_t*)0x7fff001fee72 = t288;
    *(uint8_t*)0x7fff001fee71 = t289;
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
    *(uint8_t*)0x7fff001fee97 = t290;
    *(uint8_t*)0x7fff001fee96 = t291;
    *(uint8_t*)0x7fff001fee95 = t292;
    *(uint8_t*)0x7fff001fee94 = t293;
    *(uint8_t*)0x7fff001fee93 = t294;
    *(uint8_t*)0x7fff001fee92 = t295;
    *(uint8_t*)0x7fff001fee91 = t296;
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
    *(uint8_t*)0x7fff001feecf = t297;
    *(uint8_t*)0x7fff001feece = t298;
    *(uint8_t*)0x7fff001feecd = t299;
    *(uint8_t*)0x7fff001feecc = t300;
    *(uint8_t*)0x7fff001feecb = t301;
    *(uint8_t*)0x7fff001feeca = t302;
    *(uint8_t*)0x7fff001feec9 = t303;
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
    *(uint8_t*)0x7fff001fee27 = t304;
    *(uint8_t*)0x7fff001fee26 = t305;
    *(uint8_t*)0x7fff001fee25 = t306;
    *(uint8_t*)0x7fff001fee24 = t307;
    *(uint8_t*)0x7fff001fee23 = t308;
    *(uint8_t*)0x7fff001fee22 = t309;
    *(uint8_t*)0x7fff001fee21 = t310;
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
    *(uint8_t*)0x7fff001fef2f = t311;
    *(uint8_t*)0x7fff001fef2e = t312;
    *(uint8_t*)0x7fff001fef2d = t313;
    *(uint8_t*)0x7fff001fef2c = t314;
    *(uint8_t*)0x7fff001fef2b = t315;
    *(uint8_t*)0x7fff001fef2a = t316;
    *(uint8_t*)0x7fff001fef29 = t317;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t318;
    *(uint8_t*)0x7fff001fef3e = t319;
    *(uint8_t*)0x7fff001fef3d = t320;
    *(uint8_t*)0x7fff001fef3c = t321;
    *(uint8_t*)0x7fff001fef3b = t322;
    *(uint8_t*)0x7fff001fef3a = t323;
    *(uint8_t*)0x7fff001fef39 = t324;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t325;
    *(uint8_t*)0x7fff001fef46 = t326;
    *(uint8_t*)0x7fff001fef45 = t327;
    *(uint8_t*)0x7fff001fef44 = t328;
    *(uint8_t*)0x7fff001fef43 = t329;
    *(uint8_t*)0x7fff001fef42 = t330;
    *(uint8_t*)0x7fff001fef41 = t331;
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
    *(uint8_t*)0x7fff001fef67 = t332;
    *(uint8_t*)0x7fff001fef66 = t333;
    *(uint8_t*)0x7fff001fef65 = t334;
    *(uint8_t*)0x7fff001fef64 = t335;
    *(uint8_t*)0x7fff001fef63 = t336;
    *(uint8_t*)0x7fff001fef62 = t337;
    *(uint8_t*)0x7fff001fef61 = t338;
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
    *(uint8_t*)0x7fff001fef97 = t339;
    *(uint8_t*)0x7fff001fef96 = t340;
    *(uint8_t*)0x7fff001fef95 = t341;
    *(uint8_t*)0x7fff001fef94 = t342;
    *(uint8_t*)0x7fff001fef93 = t343;
    *(uint8_t*)0x7fff001fef92 = t344;
    *(uint8_t*)0x7fff001fef91 = t345;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t346;
    *(uint8_t*)0x7fff001fef9e = t347;
    *(uint8_t*)0x7fff001fef9d = t348;
    *(uint8_t*)0x7fff001fef9c = t349;
    *(uint8_t*)0x7fff001fef9b = t350;
    *(uint8_t*)0x7fff001fef9a = t351;
    *(uint8_t*)0x7fff001fef99 = t352;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t353;
    *(uint8_t*)0x7fff001fefb6 = t354;
    *(uint8_t*)0x7fff001fefb5 = t355;
    *(uint8_t*)0x7fff001fefb4 = t356;
    *(uint8_t*)0x7fff001fefb3 = t357;
    *(uint8_t*)0x7fff001fefb2 = t358;
    *(uint8_t*)0x7fff001fefb1 = t359;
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

    // 0x1403bc0a1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1418f99ba: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1418f99c8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1418f99dd: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141c3ca86: push rbp
    *(uint8_t*)0x7fff001fee37 = t332;
    *(uint8_t*)0x7fff001fee36 = t333;
    *(uint8_t*)0x7fff001fee35 = t334;
    *(uint8_t*)0x7fff001fee34 = t335;
    *(uint8_t*)0x7fff001fee33 = t336;
    *(uint8_t*)0x7fff001fee32 = t337;
    *(uint8_t*)0x7fff001fee31 = t338;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c3caba: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc95f3f7f81411e7;

    // 0x141c3cac1: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v2835;

    // 0x141c3cad4: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc95f3f7f81411e8;

    // 0x141c3caf0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4c102a79dcb7997e;

    // 0x141c3cafa: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2886;

    // 0x141c3cb08: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4c102a79dcb7997d;

    // 0x141c3cb0e: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x141c3cb44: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2972;

    // 0x141c3cb5b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3002;

    // 0x141c3cb7c: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3053;

    // 0x141c3cb91: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t360;
    *(uint8_t*)0x7fff001fedce = t361;
    *(uint8_t*)0x7fff001fedcd = t362;
    *(uint8_t*)0x7fff001fedcc = t363;
    *(uint8_t*)0x7fff001fedcb = t364;
    *(uint8_t*)0x7fff001fedca = t365;
    *(uint8_t*)0x7fff001fedc9 = t366;
    *(uint64_t*)0x7fff001fedc8 = v3072;

    // 0x141c3cb9c: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t367;
    *(uint8_t*)0x7fff001fee0e = t368;
    *(uint8_t*)0x7fff001fee0d = t369;
    *(uint8_t*)0x7fff001fee0c = t370;
    *(uint8_t*)0x7fff001fee0b = t371;
    *(uint8_t*)0x7fff001fee0a = t372;
    *(uint8_t*)0x7fff001fee09 = t373;
    *(uint64_t*)0x7fff001fee08 = v3099;

    // 0x141c3cbc7: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t374;
    *(uint8_t*)0x7fff001fee06 = t375;
    *(uint8_t*)0x7fff001fee05 = t376;
    *(uint8_t*)0x7fff001fee04 = t377;
    *(uint8_t*)0x7fff001fee03 = t378;
    *(uint8_t*)0x7fff001fee02 = t379;
    *(uint8_t*)0x7fff001fee01 = t380;
    *(uint64_t*)0x7fff001fee00 = v3153;

    // 0x141c3cbde: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v3181;

    // 0x141c3cc2f: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v3051;

    // 0x141c3cc46: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v3303;

    // 0x141c3cc62: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t381;
    *(uint8_t*)0x7fff001fed36 = t382;
    *(uint8_t*)0x7fff001fed35 = t383;
    *(uint8_t*)0x7fff001fed34 = t384;
    *(uint8_t*)0x7fff001fed33 = t385;
    *(uint8_t*)0x7fff001fed32 = t386;
    *(uint8_t*)0x7fff001fed31 = t387;
    *(uint64_t*)0x7fff001fed30 = v3333;

    // 0x141c3cc71: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t388;
    *(uint8_t*)0x7fff001fed26 = t389;
    *(uint8_t*)0x7fff001fed25 = t390;
    *(uint8_t*)0x7fff001fed24 = t391;
    *(uint8_t*)0x7fff001fed23 = t392;
    *(uint8_t*)0x7fff001fed22 = t393;
    *(uint8_t*)0x7fff001fed21 = t394;
    *(uint64_t*)0x7fff001fed20 = v3352;

    // 0x141c3cc85: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v3373;

    // 0x141c3cc97: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t395;
    *(uint8_t*)0x7fff001fed16 = t396;
    *(uint8_t*)0x7fff001fed15 = t397;
    *(uint8_t*)0x7fff001fed14 = t398;
    *(uint8_t*)0x7fff001fed13 = t399;
    *(uint8_t*)0x7fff001fed12 = t400;
    *(uint8_t*)0x7fff001fed11 = t401;
    *(uint64_t*)0x7fff001fed10 = v3394;

    // 0x141c3ccad: mov dword ptr [rbp - 0xc], ecx
    *(uint32_t*)0x7fff001fee24 = 0xdad2fbcb;

    // 0x141c3ccb4: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v2924;

    // 0x141c3ccbb: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3452;

    // 0x141c3ccc9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb2c48ca790b85019;

    // 0x141c3ccdc: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb2c48ca790b8501a;

    // 0x141c3cce6: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3502;

    // 0x141c3cd18: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3562;

    // 0x141c3cd56: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3613;

    // 0x141c3cdb3: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x141c3cdca: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3cdd3: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3ce0b: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3ce12: test r13d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3ce23: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3ce2f: test r12d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3ce62: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v3999;

    // 0x141c3ce8a: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4057;

    // 0x141c3ceed: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v4168;

    // 0x141c3d003: cmp r9, rcx
    *(bytes<0>*)<sym> = t402;

    // 0x141c3d00a: and r8d, esi
    *(bytes<0>*)<sym> = t403;

    // 0x141c3d08a: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4653;

    // 0x141c3d0b9: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t404;
    *(uint8_t*)0x7fff001fee2d = t404;

    // 0x141c3d0e8: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v4755;

    // 0x141c3d0f0: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t405;
    *(uint8_t*)0x7fff001fed7e = t406;
    *(uint8_t*)0x7fff001fed7d = t407;
    *(uint8_t*)0x7fff001fed7c = t408;
    *(uint8_t*)0x7fff001fed7b = t409;
    *(uint8_t*)0x7fff001fed7a = t410;
    *(uint8_t*)0x7fff001fed79 = t411;
    *(uint64_t*)0x7fff001fed78 = v4768;

    // 0x141c3d102: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t412;
    *(uint8_t*)0x7fff001fed5e = t413;
    *(uint8_t*)0x7fff001fed5d = t414;
    *(uint8_t*)0x7fff001fed5c = t415;
    *(uint8_t*)0x7fff001fed5b = t416;
    *(uint8_t*)0x7fff001fed5a = t417;
    *(uint8_t*)0x7fff001fed59 = t418;
    *(uint64_t*)0x7fff001fed58 = v4783;

    // 0x141c3d110: mov qword ptr [rbp - 0xe8], r11
    *(uint64_t*)0x7fff001fed48 = v4796;

    // 0x141c3d11e: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v4809;

    // 0x141c3d12c: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v4822;

    // 0x141c3d148: mov qword ptr [rcx + r15], r11
    *(uint64_t*)0x7fff001fed00 = v4837;

    // 0x141c3d163: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t419;
    *(uint8_t*)0x7fff001fee2e = t419;

    // 0x141c3d1b7: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t420;
    *(uint8_t*)0x7fff001fee2f = t420;

    // 0x141c3d1c9: and ecx, r10d
    *(bytes<0>*)<sym> = t421;

    // 0x141c3d1cf: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t422;
    *(uint8_t*)0x7fff001fedfe = t423;
    *(uint8_t*)0x7fff001fedfd = t424;
    *(uint8_t*)0x7fff001fedfc = t425;
    *(uint8_t*)0x7fff001fedfb = t426;
    *(uint8_t*)0x7fff001fedfa = t427;
    *(uint8_t*)0x7fff001fedf9 = t428;
    *(uint64_t*)0x7fff001fedf8 = v4979;

    // 0x141c3d30c: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v4649;

    // 0x141c3d320: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5388;

    // 0x141c3d361: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v5472;

    // 0x141c3d36e: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t429;
    *(uint8_t*)0x7fff001fed8e = t430;
    *(uint8_t*)0x7fff001fed8d = t431;
    *(uint8_t*)0x7fff001fed8c = t432;
    *(uint8_t*)0x7fff001fed8b = t433;
    *(uint8_t*)0x7fff001fed8a = t434;
    *(uint8_t*)0x7fff001fed89 = t435;
    *(uint64_t*)0x7fff001fed88 = v5135;

    // 0x141c3d3e0: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v5631;

    // 0x141c3d409: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5682;

    // 0x141c3d41e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2d9f3616f65992d;

    // 0x141c3d429: movdqu xmmword ptr [rcx + r10], xmm0
    *(uint128_t*)0x7fff001fed00 = 0x0;

    // 0x141c3d46d: mov dword ptr [rcx + r10], r12d
    *(uint32_t*)0x7fff001fed00 = 0xdad2fbcb;

    // 0x141c3d47d: mov qword ptr [r10 + rcx], r12
    *(uint8_t*)0x1403375b7 = 0x0;
    *(uint8_t*)0x1403375b6 = 0x0;
    *(uint8_t*)0x1403375b5 = 0x0;
    *(uint8_t*)0x1403375b4 = 0x0;
    *(uint8_t*)0x1403375b3 = 0x0;
    *(uint8_t*)0x1403375b2 = 0x0;
    *(uint8_t*)0x1403375b1 = 0x0;
    *(uint64_t*)0x1403375b0 = v5802;

    // 0x141c3d495: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6c24fd6880abd8b0;

    // 0x141c3d4da: mov byte ptr [rcx + r10], r12b
    *(uint8_t*)0x140337590 = 0x1;

    // 0x141c3d4f2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa055b0ea3fdd1d98;

    // 0x141c3d571: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t436;
    *(uint8_t*)0x7fff001fee06 = t437;
    *(uint8_t*)0x7fff001fee05 = t438;
    *(uint8_t*)0x7fff001fee04 = t439;
    *(uint8_t*)0x7fff001fee03 = t440;
    *(uint8_t*)0x7fff001fee02 = t441;
    *(uint8_t*)0x7fff001fee01 = t442;
    *(uint64_t*)0x7fff001fee00 = v6086;

    // 0x141c3d5e3: movzx r9d, cl
    *(bytes<0>*)<sym> = t443;
    *(bytes<0>*)<sym> = t444;

    // 0x141c3d62d: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = t445;
    *(uint8_t*)0x7fff001fee46 = t446;
    *(uint8_t*)0x7fff001fee45 = t447;
    *(uint8_t*)0x7fff001fee44 = t448;
    *(uint8_t*)0x7fff001fee43 = t449;
    *(uint8_t*)0x7fff001fee42 = t450;
    *(uint8_t*)0x7fff001fee41 = t451;
    *(uint64_t*)0x7fff001fee40 = v6333;

    // 0x141c3d630: mov qword ptr [r15 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t452;
    *(uint8_t*)0x7fff001fee4e = t453;
    *(uint8_t*)0x7fff001fee4d = t454;
    *(uint8_t*)0x7fff001fee4c = t455;
    *(uint8_t*)0x7fff001fee4b = t456;
    *(uint8_t*)0x7fff001fee4a = t457;
    *(uint8_t*)0x7fff001fee49 = t458;
    *(uint64_t*)0x7fff001fee48 = v6323;

    // 0x141c3d655: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v6075;

    // 0x141c3d667: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t459;
    *(uint8_t*)0x7fff001fee76 = t460;
    *(uint8_t*)0x7fff001fee75 = t461;
    *(uint8_t*)0x7fff001fee74 = t462;
    *(uint8_t*)0x7fff001fee73 = t463;
    *(uint8_t*)0x7fff001fee72 = t464;
    *(uint8_t*)0x7fff001fee71 = t465;
    *(uint64_t*)0x7fff001fee70 = v6409;

    // 0x141c3d6d9: mov qword ptr [r15 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v6541;

    // 0x141c3d6f8: mov qword ptr [r15 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t466;
    *(uint8_t*)0x7fff001fef46 = t467;
    *(uint8_t*)0x7fff001fef45 = t468;
    *(uint8_t*)0x7fff001fef44 = t469;
    *(uint8_t*)0x7fff001fef43 = t470;
    *(uint8_t*)0x7fff001fef42 = t471;
    *(uint8_t*)0x7fff001fef41 = t472;
    *(uint64_t*)0x7fff001fef40 = v6576;

    // 0x141c3d70a: mov qword ptr [r15 + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t473;
    *(uint8_t*)0x7fff001fef66 = t474;
    *(uint8_t*)0x7fff001fef65 = t475;
    *(uint8_t*)0x7fff001fef64 = t476;
    *(uint8_t*)0x7fff001fef63 = t477;
    *(uint8_t*)0x7fff001fef62 = t478;
    *(uint8_t*)0x7fff001fef61 = t479;
    *(uint64_t*)0x7fff001fef60 = v6599;

    // 0x141c3d73a: mov qword ptr [r15 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t480;
    *(uint8_t*)0x7fff001fef9e = t481;
    *(uint8_t*)0x7fff001fef9d = t482;
    *(uint8_t*)0x7fff001fef9c = t483;
    *(uint8_t*)0x7fff001fef9b = t484;
    *(uint8_t*)0x7fff001fef9a = t485;
    *(uint8_t*)0x7fff001fef99 = t486;
    *(uint64_t*)0x7fff001fef98 = v6646;

    // 0x141c3d79c: movzx eax, al
    *(bytes<0>*)<sym> = t487;
    *(bytes<0>*)<sym> = t488;

    // 0x141c3d7b2: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v6818;

    // 0x141c3d7ba: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v6810;

    // 0x141c3d80f: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t489;
    *(uint8_t*)0x7fff001fefb6 = t490;
    *(uint8_t*)0x7fff001fefb5 = t491;
    *(uint8_t*)0x7fff001fefb4 = t492;
    *(uint8_t*)0x7fff001fefb3 = t493;
    *(uint8_t*)0x7fff001fefb2 = t494;
    *(uint8_t*)0x7fff001fefb1 = t495;
    *(uint64_t*)0x7fff001fefb0 = v6935;

    // 0x141c3d83d: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6978;

    // 0x141051c4c: push rbp
    *(uint8_t*)0x7fff001fee37 = t496;
    *(uint8_t*)0x7fff001fee36 = t497;
    *(uint8_t*)0x7fff001fee35 = t498;
    *(uint8_t*)0x7fff001fee34 = t499;
    *(uint8_t*)0x7fff001fee33 = t500;
    *(uint8_t*)0x7fff001fee32 = t501;
    *(uint8_t*)0x7fff001fee31 = t502;
    *(uint64_t*)0x7fff001fee30 = v7189;

    // 0x141051c80: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf125f43d69f4e9da;

    // 0x141051cb3: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v7294;

    // 0x141051cdb: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v7248;

    // 0x141051ce5: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x3f;
    *(uint8_t*)0x7fff001fedd6 = 0x9a;
    *(uint8_t*)0x7fff001fedd5 = 0x4d;
    *(uint8_t*)0x7fff001fedd4 = 0xb3;
    *(uint8_t*)0x7fff001fedd3 = 0xb0;
    *(uint8_t*)0x7fff001fedd2 = 0x5f;
    *(uint8_t*)0x7fff001fedd1 = 0x8d;
    *(uint64_t*)0x7fff001fedd0 = v7365;

    // 0x141051cf6: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7386;

    // 0x141051cfe: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v7404;

    // 0x141051d02: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v7216;

    // 0x141051d36: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v7459;

    // 0x141051d44: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v7490;

    // 0x141051d53: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t503;
    *(uint8_t*)0x7fff001fedce = t504;
    *(uint8_t*)0x7fff001fedcd = t505;
    *(uint8_t*)0x7fff001fedcc = t506;
    *(uint8_t*)0x7fff001fedcb = t507;
    *(uint8_t*)0x7fff001fedca = t508;
    *(uint8_t*)0x7fff001fedc9 = t509;
    *(uint64_t*)0x7fff001fedc8 = v7511;

    // 0x141051d61: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x83d8926c4213eb45;

    // 0x141051d64: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141051d74: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x83d8926c4213eb46;

    // 0x141051d7a: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x12;
    *(uint8_t*)0x7fff001fedb6 = 0xa8;
    *(uint8_t*)0x7fff001fedb5 = 0x47;
    *(uint8_t*)0x7fff001fedb4 = 0x11;
    *(uint8_t*)0x7fff001fedb3 = 0x89;
    *(uint8_t*)0x7fff001fedb2 = 0xdf;
    *(uint8_t*)0x7fff001fedb1 = 0xbc;
    *(uint64_t*)0x7fff001fedb0 = v7218;

    // 0x141051d84: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7574;

    // 0x141051db5: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v7626;

    // 0x141051dc5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x4dc7e5af2b809658;

    // 0x141051dce: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7660;

    // 0x141051dfd: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7712;

    // 0x141051e09: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v6618;

    // 0x141051e4d: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v7809;

    // 0x141051e8f: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141051ed4: cmp r11, rbx
    *(bytes<0>*)<sym> = v7787;

    // 0x141051edb: cmp r8, rbx
    *(bytes<0>*)<sym> = v7833;

    // 0x141051f01: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x72c34f59;

    // 0x141051f1f: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x32136e45;

    // 0x141051f2b: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141051f38: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141051f96: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v8306;

    // 0x141051fa4: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xec;
    *(uint64_t*)0x7fff001fed90 = v8327;

    // 0x141051fbc: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t510;
    *(uint8_t*)0x7fff001fed8e = t511;
    *(uint8_t*)0x7fff001fed8d = t512;
    *(uint8_t*)0x7fff001fed8c = t513;
    *(uint8_t*)0x7fff001fed8b = t514;
    *(uint8_t*)0x7fff001fed8a = t515;
    *(uint8_t*)0x7fff001fed89 = t516;
    *(uint64_t*)0x7fff001fed88 = v8348;

    // 0x141051fca: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t517;
    *(uint8_t*)0x7fff001fed86 = t518;
    *(uint8_t*)0x7fff001fed85 = t519;
    *(uint8_t*)0x7fff001fed84 = t520;
    *(uint8_t*)0x7fff001fed83 = t521;
    *(uint8_t*)0x7fff001fed82 = t522;
    *(uint8_t*)0x7fff001fed81 = t523;
    *(uint64_t*)0x7fff001fed80 = v8371;

    // 0x141051ff8: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t524;
    *(uint8_t*)0x7fff001fed6e = t525;
    *(uint8_t*)0x7fff001fed6d = t526;
    *(uint8_t*)0x7fff001fed6c = t527;
    *(uint8_t*)0x7fff001fed6b = t528;
    *(uint8_t*)0x7fff001fed6a = t529;
    *(uint8_t*)0x7fff001fed69 = t530;
    *(uint64_t*)0x7fff001fed68 = v8425;

    // 0x141052080: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v8560;

    // 0x141052094: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0xbb;
    *(uint8_t*)0x7fff001fed76 = 0x7f;
    *(uint8_t*)0x7fff001fed75 = 0x96;
    *(uint8_t*)0x7fff001fed74 = 0xa4;
    *(uint8_t*)0x7fff001fed73 = 0xfb;
    *(uint8_t*)0x7fff001fed72 = 0x5;
    *(uint8_t*)0x7fff001fed71 = 0xae;
    *(uint64_t*)0x7fff001fed70 = v8595;

    // 0x1410520d6: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v8669;

    // 0x1410520e3: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x19;
    *(uint8_t*)0x7fff001fecde = 0x9;
    *(uint8_t*)0x7fff001fecdd = 0xb7;
    *(uint8_t*)0x7fff001fecdc = 0x22;
    *(uint8_t*)0x7fff001fecdb = 0xf2;
    *(uint8_t*)0x7fff001fecda = 0xc3;
    *(uint8_t*)0x7fff001fecd9 = 0x4f;
    *(uint64_t*)0x7fff001fecd8 = v8245;

    // 0x1410520f4: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x19;
    *(uint8_t*)0x7fff001fed1e = 0x9;
    *(uint8_t*)0x7fff001fed1d = 0xb7;
    *(uint8_t*)0x7fff001fed1c = 0x22;
    *(uint8_t*)0x7fff001fed1b = 0xf2;
    *(uint8_t*)0x7fff001fed1a = 0xc3;
    *(uint8_t*)0x7fff001fed19 = 0x4f;
    *(uint64_t*)0x7fff001fed18 = v8725;

    // 0x141052108: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = 0xc1;
    *(uint8_t*)0x7fff001fee2a = 0xd5;
    *(uint8_t*)0x7fff001fee29 = 0xe;
    *(uint32_t*)0x7fff001fee28 = 0xc1d50e9f;

    // 0x14105210e: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v8768;

    // 0x141052115: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v8786;

    // 0x14105215a: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141052163: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14105218d: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141052195: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410521e7: cmp qword ptr [rbp - 0x50], r8
    *(bytes<0>*)<sym> = v8669;

    // 0x1410521f3: cmp r8, r9
    *(bytes<0>*)<sym> = v9121;

    // 0x14105220c: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14105221a: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141052242: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x2;
    *(uint8_t*)0x7fff001fecee = 0x10;
    *(uint8_t*)0x7fff001feced = 0x1b;
    *(uint8_t*)0x7fff001fecec = 0x73;
    *(uint8_t*)0x7fff001feceb = 0xc4;
    *(uint8_t*)0x7fff001fecea = 0x9d;
    *(uint8_t*)0x7fff001fece9 = 0x53;
    *(uint64_t*)0x7fff001fece8 = v9304;

    // 0x1410522b4: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v9433;

    // 0x141052399: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0xc7;
    *(uint8_t*)0x7fff001fece6 = 0x5c;
    *(uint8_t*)0x7fff001fece5 = 0x48;
    *(uint8_t*)0x7fff001fece4 = 0xb0;
    *(uint8_t*)0x7fff001fece3 = 0xed;
    *(uint8_t*)0x7fff001fece2 = 0x6a;
    *(uint8_t*)0x7fff001fece1 = 0xde;
    *(uint64_t*)0x7fff001fece0 = v9692;

    // 0x1410523f1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1abe104a6dfaafa7;

    // 0x14105242c: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9859;

    // 0x1410524af: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t531;
    *(uint8_t*)0x7fff001fed4e = t532;
    *(uint8_t*)0x7fff001fed4d = t533;
    *(uint8_t*)0x7fff001fed4c = t534;
    *(uint8_t*)0x7fff001fed4b = t535;
    *(uint8_t*)0x7fff001fed4a = t536;
    *(uint8_t*)0x7fff001fed49 = t537;
    *(uint64_t*)0x7fff001fed48 = v9821;

    // 0x141052505: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10119;

    // 0x14105254f: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10209;

    // 0x1410525e8: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10406;

    // 0x141052600: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x3a6ac19fb2526be5;

    // 0x141052640: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x570824b81c290d5f;

    // 0x14105264d: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t538;
    *(uint8_t*)0x7fff001fedc6 = t539;
    *(uint8_t*)0x7fff001fedc5 = t540;
    *(uint8_t*)0x7fff001fedc4 = t541;
    *(uint8_t*)0x7fff001fedc3 = t542;
    *(uint8_t*)0x7fff001fedc2 = t543;
    *(uint8_t*)0x7fff001fedc1 = t544;
    *(uint64_t*)0x7fff001fedc0 = v10516;

    // 0x141052659: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t545;
    *(uint8_t*)0x7fff001fee1e = t546;
    *(uint8_t*)0x7fff001fee1d = t547;
    *(uint8_t*)0x7fff001fee1c = t548;
    *(uint8_t*)0x7fff001fee1b = t549;
    *(uint8_t*)0x7fff001fee1a = t550;
    *(uint8_t*)0x7fff001fee19 = t551;
    *(uint64_t*)0x7fff001fee18 = v10531;

    // 0x141052664: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t552;
    *(uint8_t*)0x7fff001fed3e = t553;
    *(uint8_t*)0x7fff001fed3d = t554;
    *(uint8_t*)0x7fff001fed3c = t555;
    *(uint8_t*)0x7fff001fed3b = t556;
    *(uint8_t*)0x7fff001fed3a = t557;
    *(uint8_t*)0x7fff001fed39 = t558;
    *(uint64_t*)0x7fff001fed38 = v10544;

    // 0x141052672: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t559;
    *(uint8_t*)0x7fff001fed36 = t560;
    *(uint8_t*)0x7fff001fed35 = t561;
    *(uint8_t*)0x7fff001fed34 = t562;
    *(uint8_t*)0x7fff001fed33 = t563;
    *(uint8_t*)0x7fff001fed32 = t564;
    *(uint8_t*)0x7fff001fed31 = t565;
    *(uint64_t*)0x7fff001fed30 = v10557;

    // 0x141052680: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t566;
    *(uint8_t*)0x7fff001fecf6 = t567;
    *(uint8_t*)0x7fff001fecf5 = t568;
    *(uint8_t*)0x7fff001fecf4 = t569;
    *(uint8_t*)0x7fff001fecf3 = t570;
    *(uint8_t*)0x7fff001fecf2 = t571;
    *(uint8_t*)0x7fff001fecf1 = t572;
    *(uint64_t*)0x7fff001fecf0 = v10570;

    // 0x14105268e: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t573;
    *(uint8_t*)0x7fff001fed26 = t574;
    *(uint8_t*)0x7fff001fed25 = t575;
    *(uint8_t*)0x7fff001fed24 = t576;
    *(uint8_t*)0x7fff001fed23 = t577;
    *(uint8_t*)0x7fff001fed22 = t578;
    *(uint8_t*)0x7fff001fed21 = t579;
    *(uint64_t*)0x7fff001fed20 = v10583;

    // 0x14105269c: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t580;
    *(uint8_t*)0x7fff001fed46 = t581;
    *(uint8_t*)0x7fff001fed45 = t582;
    *(uint8_t*)0x7fff001fed44 = t583;
    *(uint8_t*)0x7fff001fed43 = t584;
    *(uint8_t*)0x7fff001fed42 = t585;
    *(uint8_t*)0x7fff001fed41 = t586;
    *(uint64_t*)0x7fff001fed40 = v10596;

    // 0x1410526aa: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10609;

    // 0x1410526b8: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v10622;

    // 0x1410526c6: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t587;
    *(uint8_t*)0x7fff001fecfe = t588;
    *(uint8_t*)0x7fff001fecfd = t589;
    *(uint8_t*)0x7fff001fecfc = t590;
    *(uint8_t*)0x7fff001fecfb = t591;
    *(uint8_t*)0x7fff001fecfa = t592;
    *(uint8_t*)0x7fff001fecf9 = t593;
    *(uint64_t*)0x7fff001fecf8 = v10635;

    // 0x1410526de: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1410526f3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v10662;

    // 0x141052709: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10679;

    // 0x141052714: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141052725: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v9454;

    // 0x141052756: mov qword ptr [rcx + r9], rbx
    *(uint64_t*)0x7fff001fecc0 = v10753;

    // 0x14105276e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc642ece38f2566f8;

    // 0x1410527c2: movdqu xmmword ptr [rcx + rdi], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint8_t*)0x7fff001fecc7 = 0x19;
    *(uint8_t*)0x7fff001fecc6 = 0x9;
    *(uint8_t*)0x7fff001fecc5 = 0xb7;
    *(uint8_t*)0x7fff001fecc4 = 0x22;
    *(uint128_t*)0x7fff001fecc0 = 0x1909b722f2c34f59;

    // 0x1410527d1: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0xee;
    *(uint8_t*)0x7fff001fed7e = 0xc;
    *(uint8_t*)0x7fff001fed7d = 0x42;
    *(uint8_t*)0x7fff001fed7c = 0x48;
    *(uint8_t*)0x7fff001fed7b = 0xd6;
    *(uint8_t*)0x7fff001fed7a = 0x21;
    *(uint8_t*)0x7fff001fed79 = 0xac;
    *(uint64_t*)0x7fff001fed78 = v10878;

    // 0x1410527e1: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10423;

    // 0x141052868: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11057;

    // 0x14105288d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11108;

    // 0x1410528a2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x790eb61aef2f2f49;

    // 0x1410528e6: mov dword ptr [rcx + r13], r10d
    *(uint8_t*)0x7fff001fecc3 = 0xc1;
    *(uint8_t*)0x7fff001fecc2 = 0xd5;
    *(uint8_t*)0x7fff001fecc1 = 0xe;
    *(uint32_t*)0x7fff001fecc0 = 0xc1d50e9f;

    // 0x1410528fe: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x3aef20a4762497c3;

    // 0x141052946: mov qword ptr [rcx + r13], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11279;

    // 0x14105295e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd6c1b3e14d561ace;

    // 0x141052996: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x68;
    *(uint8_t*)0x7fff001fed6e = 0xf5;
    *(uint8_t*)0x7fff001fed6d = 0x4c;
    *(uint8_t*)0x7fff001fed6c = 0x99;
    *(uint8_t*)0x7fff001fed6b = 0xad;
    *(uint8_t*)0x7fff001fed6a = 0xaf;
    *(uint8_t*)0x7fff001fed69 = 0xa8;
    *(uint64_t*)0x7fff001fed68 = v11375;

    // 0x1410529dc: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t594;
    *(uint8_t*)0x7fff001fed8e = t595;
    *(uint8_t*)0x7fff001fed8d = t596;
    *(uint8_t*)0x7fff001fed8c = t597;
    *(uint8_t*)0x7fff001fed8b = t598;
    *(uint8_t*)0x7fff001fed8a = t599;
    *(uint8_t*)0x7fff001fed89 = t600;
    *(uint64_t*)0x7fff001fed88 = v11482;

    // 0x141052aa5: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11480;

    // 0x141052ae1: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11835;

    // 0x141052b20: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t601;
    *(uint8_t*)0x7fff001fee1e = t602;
    *(uint8_t*)0x7fff001fee1d = t603;
    *(uint8_t*)0x7fff001fee1c = t604;
    *(uint8_t*)0x7fff001fee1b = t605;
    *(uint8_t*)0x7fff001fee1a = t606;
    *(uint8_t*)0x7fff001fee19 = t607;
    *(uint64_t*)0x7fff001fee18 = v11927;

    // 0x141052b32: or eax, r15d
    *(bytes<0>*)<sym> = t608;

    // 0x141052b35: lea r9d, [r14 + r15]
    *(bytes<0>*)<sym> = t608;

    // 0x141052b44: mov edi, r15d
    *(bytes<0>*)<sym> = t608;

    // 0x141052b47: and edi, esi
    *(bytes<0>*)<sym> = t609;

    // 0x141052b49: and ecx, esi
    *(bytes<0>*)<sym> = t610;

    // 0x141052b55: mov ebx, r11d
    *(bytes<0>*)<sym> = t611;

    // 0x141052b58: and ebx, esi
    *(bytes<0>*)<sym> = t612;

    // 0x141052b61: lea eax, [r8 + r11]
    *(bytes<0>*)<sym> = t611;

    // 0x141052b65: or r11d, r8d
    *(bytes<0>*)<sym> = t611;

    // 0x141052b6a: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141052b72: cmp r9d, ecx
    *(bytes<0>*)<sym> = t613;

    // 0x141052b7d: and ecx, esi
    *(bytes<0>*)<sym> = t614;

    // 0x141052b82: sub eax, r13d
    *(bytes<0>*)<sym> = t615;

    // 0x141052b85: and esi, eax
    *(bytes<0>*)<sym> = t616;

    // 0x141052b99: or edi, r15d
    *(bytes<0>*)<sym> = t617;

    // 0x141052b9e: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141052ba8: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141052bb8: cmp esi, ecx
    *(bytes<0>*)<sym> = t618;

    // 0x141052bd3: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t619;
    *(uint8_t*)0x7fff001fee26 = t620;
    *(uint8_t*)0x7fff001fee25 = t621;
    *(uint8_t*)0x7fff001fee24 = t622;
    *(uint8_t*)0x7fff001fee23 = t623;
    *(uint8_t*)0x7fff001fee22 = t624;
    *(uint8_t*)0x7fff001fee21 = t625;
    *(uint64_t*)0x7fff001fee20 = v12230;

    // 0x141052bde: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t619;
    *(uint8_t*)0x7fff001fee46 = t620;
    *(uint8_t*)0x7fff001fee45 = t621;
    *(uint8_t*)0x7fff001fee44 = t622;
    *(uint8_t*)0x7fff001fee43 = t623;
    *(uint8_t*)0x7fff001fee42 = t624;
    *(uint8_t*)0x7fff001fee41 = t625;
    *(uint64_t*)0x7fff001fee40 = v12230;

    // 0x141052be1: mov qword ptr [rcx + 8], r12
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v11779;

    // 0x141052be9: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t626;
    *(uint8_t*)0x7fff001fee76 = t627;
    *(uint8_t*)0x7fff001fee75 = t628;
    *(uint8_t*)0x7fff001fee74 = t629;
    *(uint8_t*)0x7fff001fee73 = t630;
    *(uint8_t*)0x7fff001fee72 = t631;
    *(uint8_t*)0x7fff001fee71 = t632;
    *(uint64_t*)0x7fff001fee70 = v12267;

    // 0x141052bf3: add r11d, r13d
    *(bytes<0>*)<sym> = t633;

    // 0x141052bf6: neg r11d
    *(bytes<0>*)<sym> = t634;

    // 0x141052bfb: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = t635;

    // 0x141052c05: and ecx, r13d
    *(bytes<0>*)<sym> = t636;

    // 0x141052c08: or ecx, eax
    *(bytes<0>*)<sym> = t637;

    // 0x141052c0a: add ecx, edi
    *(bytes<0>*)<sym> = t638;

    // 0x141052c0c: add r14d, r15d
    *(bytes<0>*)<sym> = t617;

    // 0x141052c12: sub r14d, ecx
    *(bytes<0>*)<sym> = t639;

    // 0x141052c4b: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t640;
    *(uint8_t*)0x7fff001fef2e = t641;
    *(uint8_t*)0x7fff001fef2d = t642;
    *(uint8_t*)0x7fff001fef2c = t643;
    *(uint8_t*)0x7fff001fef2b = t644;
    *(uint8_t*)0x7fff001fef2a = t645;
    *(uint8_t*)0x7fff001fef29 = t646;
    *(uint64_t*)0x7fff001fef28 = v12426;

    // 0x141052cd5: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12594;

    // 0x141052cf6: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t647;
    *(uint8_t*)0x7fff001fef66 = t648;
    *(uint8_t*)0x7fff001fef65 = t649;
    *(uint8_t*)0x7fff001fef64 = t650;
    *(uint8_t*)0x7fff001fef63 = t651;
    *(uint8_t*)0x7fff001fef62 = t652;
    *(uint8_t*)0x7fff001fef61 = t653;
    *(uint64_t*)0x7fff001fef60 = v12633;

    // 0x141052d80: mov qword ptr [r12 + 0x168], rcx
    *(uint64_t*)0x7fff001fefa8 = v12809;

    // 0x141052d88: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v12801;

    // 0x141052e26: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13015;

    // 0x141052e88: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t654;
    *(uint8_t*)0x7fff001fefde = t655;
    *(uint8_t*)0x7fff001fefdd = t656;
    *(uint8_t*)0x7fff001fefdc = t657;
    *(uint8_t*)0x7fff001fefdb = t658;
    *(uint8_t*)0x7fff001fefda = t659;
    *(uint8_t*)0x7fff001fefd9 = t660;
    *(uint64_t*)0x7fff001fefd8 = v13120;

    // 0x14047b8c3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xb8;
    *(uint64_t*)0x7fff001fee38 = 0x14047b8c8;

    // 0x14047b8d0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xb8;
    *(uint64_t*)0x7fff001feff8 = 0x14047b8d4;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t661;
    *(uint8_t*)0x7fff001feff6 = t662;
    *(uint8_t*)0x7fff001feff5 = t663;
    *(uint8_t*)0x7fff001feff4 = t664;
    *(uint8_t*)0x7fff001feff3 = t665;
    *(uint8_t*)0x7fff001feff2 = t666;
    *(uint8_t*)0x7fff001feff1 = t667;
    *(uint64_t*)0x7fff001feff0 = v13387;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t668;
    *(uint8_t*)0x7fff001fefee = t669;
    *(uint8_t*)0x7fff001fefed = t670;
    *(uint8_t*)0x7fff001fefec = t671;
    *(uint8_t*)0x7fff001fefeb = t672;
    *(uint8_t*)0x7fff001fefea = t673;
    *(uint8_t*)0x7fff001fefe9 = t674;
    *(uint64_t*)0x7fff001fefe8 = v13395;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t675;
    *(uint8_t*)0x7fff001fefe6 = t676;
    *(uint8_t*)0x7fff001fefe5 = t677;
    *(uint8_t*)0x7fff001fefe4 = t678;
    *(uint8_t*)0x7fff001fefe3 = t679;
    *(uint8_t*)0x7fff001fefe2 = t680;
    *(uint8_t*)0x7fff001fefe1 = t681;
    *(uint64_t*)0x7fff001fefe0 = v13427;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t682;
    *(uint8_t*)0x7fff001fefde = t683;
    *(uint8_t*)0x7fff001fefdd = t684;
    *(uint8_t*)0x7fff001fefdc = t685;
    *(uint8_t*)0x7fff001fefdb = t686;
    *(uint8_t*)0x7fff001fefda = t687;
    *(uint8_t*)0x7fff001fefd9 = t688;
    *(uint64_t*)0x7fff001fefd8 = v13425;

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
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;
```
