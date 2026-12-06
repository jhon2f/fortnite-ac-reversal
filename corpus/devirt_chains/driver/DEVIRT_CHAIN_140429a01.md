# Devirtualized pseudocode — chain driver_140429a01

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140429a01` |
| seed | `0xda337d8f81f8b3f0` |
| insns_emulated | `4000` |
| expected_insns | `1295` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6300898e4c103a7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1247 |
| raw mem_writes | 6649 |
| stmts after lifting | 7896 |
| constant-only writes before fold | 6719 |
| constant-only writes after fold  | 6719 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 5958 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x400
   rcx = 0x7854dd1105230ddb
   rdx = 0x600
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef18
   rip = 0x6300898e4c103a9
```

## CSE common sub-expressions

```
    t1 = (v3191 - v3176)
    t2 = (v3203 + v3193)
    t3 = (v3689 - v3697)
    t4 = (v3699 - v3649)
    t5 = (v3169 + v3697)
    t6 = (v3715 + v3649)
    t7 = (v3723 + v3753)
    t8 = (v3861 ^ v3859)
    t9 = (v3863 * v3859)
   t10 = (v3874 >> 0x3c)
   t11 = (v3883 >> 0x20)
   t12 = (v3885 >> (zext<64>(extract<7:0>(v3876)) & 0x3f))
   t13 = (v3892 ^ v3870)
   t14 = (v3908 ^ v3906)
   t15 = (v3910 * v3906)
   t16 = (v3921 >> 0x3c)
   t17 = (v3930 >> 0x20)
   t18 = (v3932 >> (zext<64>(extract<7:0>(v3923)) & 0x3f))
   t19 = (v3899 * v3859)
   t20 = (v3939 ^ v3917)
   t21 = (v3950 * v3906)
   t22 = (v3946 ^ v3957)
   t23 = (v3972 ^ v3970)
   t24 = (v3985 * v3970)
   t25 = (v3996 >> 0x3c)
   t26 = (v4005 >> 0x20)
   t27 = (v4007 >> (zext<64>(extract<7:0>(v3998)) & 0x3f))
   t28 = (v4021 ^ v3961)
   t29 = (v4014 ^ v3992)
   t30 = (v4030 * v3970)
   t31 = (v4041 - v4043)
   t32 = (v4037 ^ v3968)
   t33 = (v4077 ^ v4057)
   t34 = concat(0x0, ((v4091 == 1) ? 0x1 : 0x0))
   t35 = (v3500 ^ v4095)
   t36 = (v4097 * v4095)
   t37 = (v4108 >> 0x3c)
   t38 = (v4117 >> 0x20)
   t39 = (v4119 >> (zext<64>(extract<7:0>(v4110)) & 0x3f))
   t40 = (v4126 ^ v4104)
   t41 = (v4148 * v4095)
   t42 = (v4155 ^ v4064)
   t43 = (v4166 ^ v4159)
   t44 = (v4086 | v4023)
   t45 = (v4175 | v4168)
   t46 = (v3193 - v4199)
   t47 = (v4214 + v4206)
   t48 = (v4168 | v4023)
   t49 = concat(0x0, ((v4236 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v4240)
   t51 = (v4248 - v4189)
   t52 = (v4250 + v4199)
   t53 = (v4268 + v4260)
   t54 = (v4216 * v4241)
   t55 = (v4270 + v4278)
   t56 = (v4395 * v4241)
   t57 = (v4403 + v4411)
   t58 = zext<?>(v4432)
   t59 = (v4468 + v4460)
   t60 = concat(0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, v4192)
   t61 = zext<?>(v4555)
   t62 = zext<?>(v4558)
   t63 = zext<?>(v4566)
   t64 = zext<?>(v4575)
   t65 = (v4576 - v4567)
   t66 = (0x3c6a682a + v4578)
   t67 = (v4588 | 0x3fffffff)
   t68 = -(v4590)
   t69 = (v4578 + v4597)
   t70 = (v4605 + 0x7c6a6829)
   t71 = (v4578 + 0x7c6a6829)
   t72 = concat(0x0, (((~(v4632) & ~(v4636)) == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v4648)
   t74 = (v4649 << 0x27)
   t75 = (v4607 & v4664)
   t76 = (v4666 | v4657)
   t77 = (v5919 + v5921)
   t78 = (v5923 & v5931)
   t79 = concat(0x0, (((~(v5942) & ~(v5946)) == 1) ? 0x1 : 0x0))
   t80 = (v5952 ^ v5950)
   t81 = (v5956 * v5950)
   t82 = (v5967 >> 0x3c)
   t83 = (v5976 >> 0x20)
   t84 = (v5978 >> (zext<64>(extract<7:0>(v5969)) & 0x3f))
   t85 = (v5985 ^ v5963)
   t86 = (v6001 ^ v5999)
   t87 = (v6003 * v5999)
   t88 = (v6014 >> 0x3c)
   t89 = (v6023 >> 0x20)
   t90 = (v6025 >> (zext<64>(extract<7:0>(v6016)) & 0x3f))
   t91 = (v5992 * v5950)
   t92 = (v6032 ^ v6010)
   t93 = (v6043 * v5999)
   t94 = (v6039 ^ v6050)
   t95 = concat(extract<63:8>(v6010), ((v6076 == 0) ? 0x1 : 0x0))
   t96 = (v6086 ^ v6084)
   t97 = (v6090 * v6084)
   t98 = (v6101 >> 0x3c)
   t99 = (v6110 >> 0x20)
  t100 = (v6112 >> (zext<64>(extract<7:0>(v6103)) & 0x3f))
  t101 = (v6119 ^ v6097)
  t102 = (v6141 * v6084)
  t103 = (v6148 ^ v6050)
  t104 = concat(extract<63:8>(v6152), ((v6167 == 0) ? 0x1 : 0x0))
  t105 = (v6177 ^ v6175)
  t106 = (v6179 * v6175)
  t107 = (v6190 >> 0x3c)
  t108 = (v6199 >> 0x20)
  t109 = (v6201 >> (zext<64>(extract<7:0>(v6192)) & 0x3f))
  t110 = (v6208 ^ v6186)
  t111 = (v6215 * v6175)
  t112 = (v6222 ^ v6050)
  t113 = zext<?>(v6233)
  t114 = concat(extract<63:8>(v6234), (((v6167 == 0) ? 0x1 : 0x0) | ((v6076 == 0) ? 0x1 : 0x0)))
  t115 = concat(extract<63:8>(v6088), ((v6251 == 0) ? 0x1 : 0x0))
  t116 = (v6281 ^ v6277)
  t117 = (v6283 * v6277)
  t118 = (v6294 >> 0x3c)
  t119 = (v6303 >> 0x20)
  t120 = (v6305 >> (zext<64>(extract<7:0>(v6296)) & 0x3f))
  t121 = (v6312 ^ v6290)
  t122 = (v6328 ^ v6326)
  t123 = (v6330 * v6326)
  t124 = (v6341 >> 0x3c)
  t125 = (v6350 >> 0x20)
  t126 = (v6352 >> (zext<64>(extract<7:0>(v6343)) & 0x3f))
  t127 = (v6319 * v6277)
  t128 = (v6359 ^ v6337)
  t129 = (v6370 * v6326)
  t130 = concat(extract<63:8>(v6234), ((((v6167 == 0) ? 0x1 : 0x0) | ((v6076 == 0) ? 0x1 : 0x0)) | ((v6251 == 0) ? 0x1 : 0x0)))
  t131 = zext<?>(v6389)
  t132 = (v6377 ^ v6366)
  t133 = concat(0x0, ((v6438 == 1) ? 0x1 : 0x0))
  t134 = (v6448 ^ v6446)
  t135 = (v6450 * v6446)
  t136 = (v6461 >> 0x3c)
  t137 = (v6470 >> 0x20)
  t138 = (v6472 >> (zext<64>(extract<7:0>(v6463)) & 0x3f))
  t139 = (v6479 ^ v6457)
  t140 = (v6486 * v6446)
  t141 = (v6493 ^ v6366)
  t142 = concat(0x0, ((v6519 == 1) ? 0x1 : 0x0))
  t143 = (v6532 ^ v6530)
  t144 = (v6534 * v6530)
  t145 = (v6545 >> 0x3c)
  t146 = (v6554 >> 0x20)
  t147 = (v6556 >> (zext<64>(extract<7:0>(v6547)) & 0x3f))
  t148 = (v6563 ^ v6541)
  t149 = (v6570 * v6530)
  t150 = (v6577 ^ v6366)
  t151 = zext<?>(v6588)
  t152 = concat(extract<63:8>(v6589), (((v6519 == 1) ? 0x1 : 0x0) & ((v6438 == 1) ? 0x1 : 0x0)))
  t153 = concat(0x0, ((v6613 == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v6617)
  t155 = (v6629 ^ v6627)
  t156 = (v6631 * v6627)
  t157 = (v6642 >> 0x3c)
  t158 = (v6651 >> 0x20)
  t159 = (v6653 >> (zext<64>(extract<7:0>(v6644)) & 0x3f))
  t160 = (v6660 ^ v6638)
  t161 = (v6667 * v6627)
  t162 = (v6674 ^ v3968)
  t163 = (v6722 + v6714)
  t164 = zext<?>(v6757)
  t165 = zext<?>(v6760)
  t166 = zext<?>(v6768)
  t167 = (v6827 & v4482)
  t168 = (v6829 + v6829)
  t169 = (v6844 + v4482)
  t170 = (v6846 - v6836)
  t171 = (v6819 ^ v3528)
  t172 = (v6888 & v6890)
  t173 = (v6854 & v6890)
  t174 = (v6906 >> 0x27)
  t175 = (v6915 >> 0x26)
  t176 = zext<?>(v6924)
  t177 = zext<?>(v6940)
  t178 = (v6856 & v6890)
  t179 = zext<?>(v6964)
  t180 = zext<?>(v6973)
  t181 = (v6974 << 0x27)
  t182 = (v6982 | v6949)
  t183 = (v6989 >> 0x38)
  t184 = (v6996 - v6864)
  t185 = (v7025 * v7027)
  t186 = (v7029 - v7017)
  t187 = (v7027 - v7047)
  t188 = (v7071 - v7073)
  t189 = concat(0x0, ((v7094 == 1) ? 0x1 : 0x0))
  t190 = zext<?>(v7110)
  t191 = (v7111 << 0x22)
  t192 = (v7075 & v7126)
  t193 = (v7128 | v7119)
  t194 = (v7142 * v7135)
  t195 = (v7144 - v7047)
  t196 = (v7322 - v7301)
  t197 = (v7427 + v7453)
  t198 = (v4482 + v7427)
  t199 = (v7573 & v7575)
  t200 = zext<?>(v7613)
  t201 = (v7618 | v7616)
  t202 = (v7616 + v7614)
  t203 = -(v7620)
  t204 = (v7635 + v7614)
  t205 = (v7643 + 0x7ffffff)
  t206 = concat(0x0, (((~(v7668) & ~(v7672)) == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v7684)
  t208 = (v7685 << 0x27)
  t209 = (v7651 & v7575)
  t210 = (v7726 + v7710)
  t211 = (v7605 & v7724)
  t212 = (v7978 >> 0x27)
  t213 = zext<?>(v8002)
  t214 = zext<?>(v8019)
  t215 = (v8028 << 0x27)
  t216 = (v8036 | v7952)
  t217 = (v8043 >> 0x1)
  t218 = (v7571 - v8056)
  t219 = (v8125 ^ v8121)
  t220 = (v8127 * v8121)
  t221 = (v8138 >> 0x3c)
  t222 = (v8147 >> 0x20)
  t223 = (v8149 >> (zext<64>(extract<7:0>(v8140)) & 0x3f))
  t224 = (v8156 ^ v8134)
  t225 = (v8123 ^ v8170)
  t226 = (v8172 * v8170)
  t227 = (v8183 >> 0x3c)
  t228 = (v8192 >> 0x20)
  t229 = (v8194 >> (zext<64>(extract<7:0>(v8185)) & 0x3f))
  t230 = (v8163 * v8121)
  t231 = (v8201 ^ v8179)
  t232 = (v8212 * v8170)
  t233 = (v8219 ^ v8208)
  t234 = (v8230 ^ v8223)
  t235 = (v8239 * v8232)
  t236 = (v8241 - v8245)
  t237 = (v8255 + v8247)
  t238 = (v8288 * v8290)
  t239 = (v8117 + v8056)
  t240 = zext<?>(v8419)
  t241 = concat(extract<63:8>(v8420), (((v6613 == 1) ? 0x1 : 0x0) & ((v6438 == 1) ? 0x1 : 0x0)))
  t242 = zext<?>(v8430)
  t243 = zext<?>(v8433)
  t244 = zext<?>(v8436)
  t245 = zext<?>(v8444)
  t246 = concat(extract<63:8>(v8431), ((v6076 == 0) ? 0x1 : 0x0))
  t247 = concat(extract<63:8>(v8431), (((v6076 == 0) ? 0x1 : 0x0) | ((v6251 == 0) ? 0x1 : 0x0)))
  t248 = concat(extract<63:8>(v8431), ((((v6076 == 0) ? 0x1 : 0x0) | ((v6251 == 0) ? 0x1 : 0x0)) | ((v6167 == 0) ? 0x1 : 0x0)))
  t249 = zext<?>(v8478)
  t250 = (v8564 * v8566)
  t251 = (v8566 - v2818)
  t252 = (v8056 + v8580)
  t253 = (v8568 + v8580)
  t254 = (v8622 + v8630)
  t255 = (v8648 & v8650)
  t256 = (v8659 + v8646)
  t257 = (v8661 & v8650)
  t258 = (v8670 + 0x70)
  t259 = (v8646 >> 0x22)
  t260 = concat(0x0, (((~(v8713) & ~(v8717)) == 1) ? 0x1 : 0x0))
  t261 = (v8678 & v8873)
  t262 = zext<?>(v8890)
  t263 = (v8891 << 0x22)
  t264 = (v8899 | v8875)
  t265 = (v8913 * v8906)
  t266 = (v8915 + v7427)
  t267 = (v9136 - v9090)
  t268 = (v9164 + v9162)
  t269 = (v9655 * v9653)
  t270 = (v9661 >> 0x20)
  t271 = (v9670 >> 0x3c)
  t272 = (v9663 >> (zext<64>(extract<7:0>(v9672)) & 0x3f))
  t273 = concat(extract<63:8>(v9672), 0x0)
  t274 = (v9657 ^ v9679)
  t275 = (v9728 * v9653)
  t276 = (v9735 ^ v9651)
  t277 = (v9746 * v9739)
  t278 = (v9752 ^ v9651)
  t279 = (v9754 ^ v9748)
  t280 = zext<?>(v9768)
  t281 = zext<?>(v9773)
  t282 = (v9797 * v9739)
  t283 = (v9803 - v9799)
  t284 = extract<63:56>(v2048)
  t285 = extract<55:48>(v2048)
  t286 = extract<47:40>(v2048)
  t287 = extract<39:32>(v2048)
  t288 = extract<31:24>(v2048)
  t289 = extract<23:16>(v2048)
  t290 = extract<15:8>(v2048)
  t291 = extract<63:56>(v2050)
  t292 = extract<55:48>(v2050)
  t293 = extract<47:40>(v2050)
  t294 = extract<39:32>(v2050)
  t295 = extract<31:24>(v2050)
  t296 = extract<23:16>(v2050)
  t297 = extract<15:8>(v2050)
  t298 = extract<63:56>(v2054)
  t299 = extract<55:48>(v2054)
  t300 = extract<47:40>(v2054)
  t301 = extract<39:32>(v2054)
  t302 = extract<31:24>(v2054)
  t303 = extract<23:16>(v2054)
  t304 = extract<15:8>(v2054)
  t305 = extract<63:56>(v2058)
  t306 = extract<55:48>(v2058)
  t307 = extract<47:40>(v2058)
  t308 = extract<39:32>(v2058)
  t309 = extract<31:24>(v2058)
  t310 = extract<23:16>(v2058)
  t311 = extract<15:8>(v2058)
  t312 = extract<63:56>(v2056)
  t313 = extract<55:48>(v2056)
  t314 = extract<47:40>(v2056)
  t315 = extract<39:32>(v2056)
  t316 = extract<31:24>(v2056)
  t317 = extract<23:16>(v2056)
  t318 = extract<15:8>(v2056)
  t319 = extract<63:56>(v2051)
  t320 = extract<55:48>(v2051)
  t321 = extract<47:40>(v2051)
  t322 = extract<39:32>(v2051)
  t323 = extract<31:24>(v2051)
  t324 = extract<23:16>(v2051)
  t325 = extract<15:8>(v2051)
  t326 = extract<63:56>(v2053)
  t327 = extract<55:48>(v2053)
  t328 = extract<47:40>(v2053)
  t329 = extract<39:32>(v2053)
  t330 = extract<31:24>(v2053)
  t331 = extract<23:16>(v2053)
  t332 = extract<15:8>(v2053)
  t333 = extract<63:56>(v2055)
  t334 = extract<55:48>(v2055)
  t335 = extract<47:40>(v2055)
  t336 = extract<39:32>(v2055)
  t337 = extract<31:24>(v2055)
  t338 = extract<23:16>(v2055)
  t339 = extract<15:8>(v2055)
  t340 = extract<63:56>(v2057)
  t341 = extract<55:48>(v2057)
  t342 = extract<47:40>(v2057)
  t343 = extract<39:32>(v2057)
  t344 = extract<31:24>(v2057)
  t345 = extract<23:16>(v2057)
  t346 = extract<15:8>(v2057)
  t347 = extract<63:56>(v2403)
  t348 = extract<55:48>(v2403)
  t349 = extract<47:40>(v2403)
  t350 = extract<39:32>(v2403)
  t351 = extract<31:24>(v2403)
  t352 = extract<23:16>(v2403)
  t353 = extract<15:8>(v2403)
  t354 = extract<63:56>(v2059)
  t355 = extract<55:48>(v2059)
  t356 = extract<47:40>(v2059)
  t357 = extract<39:32>(v2059)
  t358 = extract<31:24>(v2059)
  t359 = extract<23:16>(v2059)
  t360 = extract<15:8>(v2059)
  t361 = extract<63:56>(v2049)
  t362 = extract<55:48>(v2049)
  t363 = extract<47:40>(v2049)
  t364 = extract<39:32>(v2049)
  t365 = extract<31:24>(v2049)
  t366 = extract<23:16>(v2049)
  t367 = extract<15:8>(v2049)
  t368 = extract<63:56>(v3176)
  t369 = extract<55:48>(v3176)
  t370 = extract<47:40>(v3176)
  t371 = extract<39:32>(v3176)
  t372 = extract<31:24>(v3176)
  t373 = extract<23:16>(v3176)
  t374 = extract<15:8>(v3176)
  t375 = extract<63:56>(v3461)
  t376 = extract<55:48>(v3461)
  t377 = extract<47:40>(v3461)
  t378 = extract<39:32>(v3461)
  t379 = extract<31:24>(v3461)
  t380 = extract<23:16>(v3461)
  t381 = extract<15:8>(v3461)
  t382 = extract<63:56>(v3474)
  t383 = extract<55:48>(v3474)
  t384 = extract<47:40>(v3474)
  t385 = extract<39:32>(v3474)
  t386 = extract<31:24>(v3474)
  t387 = extract<23:16>(v3474)
  t388 = extract<15:8>(v3474)
  t389 = extract<63:56>(v3515)
  t390 = extract<55:48>(v3515)
  t391 = extract<47:40>(v3515)
  t392 = extract<39:32>(v3515)
  t393 = extract<31:24>(v3515)
  t394 = extract<23:16>(v3515)
  t395 = extract<15:8>(v3515)
  t396 = extract<63:56>(v3528)
  t397 = extract<55:48>(v3528)
  t398 = extract<47:40>(v3528)
  t399 = extract<39:32>(v3528)
  t400 = extract<31:24>(v3528)
  t401 = extract<23:16>(v3528)
  t402 = extract<15:8>(v3528)
  t403 = extract<63:56>(v3541)
  t404 = extract<55:48>(v3541)
  t405 = extract<47:40>(v3541)
  t406 = extract<39:32>(v3541)
  t407 = extract<31:24>(v3541)
  t408 = extract<23:16>(v3541)
  t409 = extract<15:8>(v3541)
  t410 = extract<63:56>(v3554)
  t411 = extract<55:48>(v3554)
  t412 = extract<47:40>(v3554)
  t413 = extract<39:32>(v3554)
  t414 = extract<31:24>(v3554)
  t415 = extract<23:16>(v3554)
  t416 = extract<15:8>(v3554)
  t417 = extract<63:56>(v3593)
  t418 = extract<55:48>(v3593)
  t419 = extract<47:40>(v3593)
  t420 = extract<39:32>(v3593)
  t421 = extract<31:24>(v3593)
  t422 = extract<23:16>(v3593)
  t423 = extract<15:8>(v3593)
  t424 = extract<63:56>(v3500)
  t425 = extract<55:48>(v3500)
  t426 = extract<47:40>(v3500)
  t427 = extract<39:32>(v3500)
  t428 = extract<31:24>(v3500)
  t429 = extract<23:16>(v3500)
  t430 = extract<15:8>(v3500)
  t431 = extract<63:56>(v3968)
  t432 = extract<55:48>(v3968)
  t433 = extract<47:40>(v3968)
  t434 = extract<39:32>(v3968)
  t435 = extract<31:24>(v3968)
  t436 = extract<23:16>(v3968)
  t437 = extract<15:8>(v3968)
  t438 = (extract<31:0>(v4093) & extract<31:0>(v4238))
  t439 = extract<63:56>(v4241)
  t440 = extract<55:48>(v4241)
  t441 = extract<47:40>(v4241)
  t442 = extract<39:32>(v4241)
  t443 = extract<31:24>(v4240)
  t444 = extract<23:16>(v4240)
  t445 = extract<15:8>(v4240)
  t446 = concat(0x0, v4192)
  t447 = zext<?>(v4431)
  t448 = extract<63:56>(v4433)
  t449 = extract<55:48>(v4433)
  t450 = extract<47:40>(v4433)
  t451 = extract<39:32>(v4433)
  t452 = extract<31:24>(v4432)
  t453 = extract<23:16>(v4432)
  t454 = extract<31:0>(v4482)
  t455 = (v4555 & 0x3c6a682a)
  t456 = (v4558 + v4558)
  t457 = (v4586 - v4615)
  t458 = (v4615 - v4607)
  t459 = (extract<31:0>(v4638) - zext<?>(v4642))
  t460 = extract<63:56>(v4673)
  t461 = extract<55:48>(v4673)
  t462 = extract<47:40>(v4673)
  t463 = extract<39:32>(v4673)
  t464 = extract<31:24>(v4673)
  t465 = extract<23:16>(v4673)
  t466 = extract<15:8>(v4673)
  t467 = (v5921 - v5933)
  t468 = (v6061 - v6068)
  t469 = ((v6076 == 0) ? 0x1 : 0x0)
  t470 = extract<63:56>(v6128)
  t471 = extract<55:48>(v6128)
  t472 = extract<47:40>(v6128)
  t473 = extract<39:32>(v6128)
  t474 = extract<31:24>(v6128)
  t475 = extract<23:16>(v6128)
  t476 = extract<15:8>(v6128)
  t477 = (v6152 - v6159)
  t478 = ((v6167 == 0) ? 0x1 : 0x0)
  t479 = extract<31:0>(v6169)
  t480 = (v6226 - v6243)
  t481 = ((v6251 == 0) ? 0x1 : 0x0)
  t482 = ((((v6167 == 0) ? 0x1 : 0x0) | ((v6076 == 0) ? 0x1 : 0x0)) | ((v6251 == 0) ? 0x1 : 0x0))
  t483 = zext<?>(v6388)
  t484 = (v6423 - v6430)
  t485 = ((v6438 == 1) ? 0x1 : 0x0)
  t486 = (v6497 - v6504)
  t487 = ((v6519 == 1) ? 0x1 : 0x0)
  t488 = extract<31:0>(v6521)
  t489 = (v6581 - v6598)
  t490 = extract<31:0>(v6615)
  t491 = ((v6613 == 1) ? 0x1 : 0x0)
  t492 = extract<63:56>(v6678)
  t493 = extract<55:48>(v6678)
  t494 = extract<47:40>(v6678)
  t495 = extract<39:32>(v6678)
  t496 = extract<31:24>(v6678)
  t497 = extract<23:16>(v6678)
  t498 = extract<15:8>(v6678)
  t499 = (((v6519 == 1) ? 0x1 : 0x0) & ((v6438 == 1) ? 0x1 : 0x0))
  t500 = zext<?>(v6756)
  t501 = (v6757 & v6617)
  t502 = (v6760 | v4240)
  t503 = (extract<31:0>(v6917) & 0x13e3fcd)
  t504 = (v6899 - v6892)
  t505 = (extract<31:0>(v6908) + zext<?>(v6934))
  t506 = (v6899 - v6949)
  t507 = (v6940 - (v6924 + zext<?>(v6958)))
  t508 = (v6964 + 0x9f1fe6)
  t509 = (v7075 - v7090)
  t510 = (v7073 - 0x1)
  t511 = ((extract<31:0>(v7100) + 0xffffffff) + zext<?>(v7104))
  t512 = extract<63:56>(v7228)
  t513 = extract<55:48>(v7228)
  t514 = extract<47:40>(v7228)
  t515 = extract<39:32>(v7228)
  t516 = extract<31:24>(v7228)
  t517 = extract<23:16>(v7228)
  t518 = extract<15:8>(v7228)
  t519 = extract<31:0>(v7605)
  t520 = (v7614 - v7627)
  t521 = (v7627 - v7651)
  t522 = (extract<31:0>(v7674) - zext<?>(v7678))
  t523 = (v7952 - v7577)
  t524 = (extract<31:0>(v7980) + zext<?>(v7996))
  t525 = ((v8002 + 0xffffffff) + 0x1)
  t526 = extract<63:56>(v8269)
  t527 = extract<55:48>(v8269)
  t528 = extract<47:40>(v8269)
  t529 = extract<39:32>(v8269)
  t530 = extract<31:24>(v8269)
  t531 = extract<23:16>(v8269)
  t532 = extract<15:8>(v8269)
  t533 = (((v6613 == 1) ? 0x1 : 0x0) & ((v6438 == 1) ? 0x1 : 0x0))
  t534 = zext<?>(v8429)
  t535 = (v8433 & v8430)
  t536 = (v8436 | v4240)
  t537 = ((((v6076 == 0) ? 0x1 : 0x0) | ((v6251 == 0) ? 0x1 : 0x0)) | ((v6167 == 0) ? 0x1 : 0x0))
  t538 = zext<?>(v8477)
  t539 = extract<63:56>(v8686)
  t540 = extract<55:48>(v8686)
  t541 = extract<47:40>(v8686)
  t542 = extract<39:32>(v8686)
  t543 = extract<31:24>(v8686)
  t544 = extract<23:16>(v8686)
  t545 = extract<15:8>(v8686)
  t546 = (v8652 - v8663)
  t547 = extract<63:56>(v8749)
  t548 = extract<55:48>(v8749)
  t549 = extract<47:40>(v8749)
  t550 = extract<39:32>(v8749)
  t551 = extract<31:24>(v8749)
  t552 = extract<23:16>(v8749)
  t553 = extract<15:8>(v8749)
  t554 = extract<63:56>(v8308)
  t555 = extract<55:48>(v8308)
  t556 = extract<47:40>(v8308)
  t557 = extract<39:32>(v8308)
  t558 = extract<31:24>(v8308)
  t559 = extract<23:16>(v8308)
  t560 = extract<15:8>(v8308)
  t561 = extract<63:56>(v8823)
  t562 = extract<55:48>(v8823)
  t563 = extract<47:40>(v8823)
  t564 = extract<39:32>(v8823)
  t565 = extract<31:24>(v8823)
  t566 = extract<23:16>(v8823)
  t567 = extract<15:8>(v8823)
  t568 = extract<63:56>(v8300)
  t569 = extract<55:48>(v8300)
  t570 = extract<47:40>(v8300)
  t571 = extract<39:32>(v8300)
  t572 = extract<31:24>(v8300)
  t573 = extract<23:16>(v8300)
  t574 = extract<15:8>(v8300)
  t575 = (v8875 - 0x70)
  t576 = ((extract<31:0>(v8871) + extract<31:0>(v8686)) + zext<?>(v8884))
  t577 = extract<63:56>(v9505)
  t578 = extract<55:48>(v9505)
  t579 = extract<47:40>(v9505)
  t580 = extract<39:32>(v9505)
  t581 = extract<31:24>(v9505)
  t582 = extract<23:16>(v9505)
  t583 = extract<15:8>(v9505)
  t584 = extract<63:56>(v9481)
  t585 = extract<55:48>(v9481)
  t586 = extract<47:40>(v9481)
  t587 = extract<39:32>(v9481)
  t588 = extract<31:24>(v9481)
  t589 = extract<23:16>(v9481)
  t590 = extract<15:8>(v9481)
  t591 = extract<63:56>(v9503)
  t592 = extract<55:48>(v9503)
  t593 = extract<47:40>(v9503)
  t594 = extract<39:32>(v9503)
  t595 = extract<31:24>(v9503)
  t596 = extract<23:16>(v9503)
  t597 = extract<15:8>(v9503)
  t598 = extract<63:56>(v9521)
  t599 = extract<55:48>(v9521)
  t600 = extract<47:40>(v9521)
  t601 = extract<39:32>(v9521)
  t602 = extract<31:24>(v9521)
  t603 = extract<23:16>(v9521)
  t604 = extract<15:8>(v9521)
  t605 = extract<63:56>(v9511)
  t606 = extract<55:48>(v9511)
  t607 = extract<47:40>(v9511)
  t608 = extract<39:32>(v9511)
  t609 = extract<31:24>(v9511)
  t610 = extract<23:16>(v9511)
  t611 = extract<15:8>(v9511)
  t612 = extract<63:56>(v9519)
  t613 = extract<55:48>(v9519)
  t614 = extract<47:40>(v9519)
  t615 = extract<39:32>(v9519)
  t616 = extract<31:24>(v9519)
  t617 = extract<23:16>(v9519)
  t618 = extract<15:8>(v9519)
  t619 = (extract<31:0>(v9739) * 0xb1054a4c)
  t620 = (v9768 ^ 0x8be61da8)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142326d8b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1405fd674: mov rbp, rsp
    rbp = v2770;

    // 0x1405fd67e: mov r11, r12
    r11 = v2673;

    // 0x1405fd681: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1405fd68d: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1405fd6da: mov rsi, rdi
    rsi = v2878;

    // 0x1405fd727: mov rsi, r9
    rsi = v2807;

    // 0x1405fd756: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1405fd777: mov r10, rcx
    r10 = v3052;

    // 0x1405fd77a: mov rax, rcx
    rax = v3052;

    // 0x1405fd77d: xor r10, rdx
    r10 = v3059;

    // 0x1405fd784: mov rcx, r10
    rcx = v3072;

    // 0x1405fd78b: mov r9, r10
    r9 = v3072;

    // 0x1405fd7a2: mov rbx, rax
    rbx = v3063;

    // 0x1405fd7a5: mov r8, rax
    r8 = v3063;

    // 0x1405fd7a8: xor rbx, r10
    rbx = v3108;

    // 0x1405fd7af: mov rcx, rbx
    rcx = v3121;

    // 0x1405fd7b6: mov rax, rbx
    rax = v3121;

    // 0x1405fd7cb: mov rdx, rax
    rdx = v3161;

    // 0x1405fd7db: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1405fd7ee: mov r15, r10
    r15 = v3189;

    // 0x1405fd7f1: sub r15, rcx
    r15 = t1;

    // 0x1405fd827: mov r12, r8
    r12 = v3112;

    // 0x1405fd82e: xor r12, r9
    r12 = v3244;

    // 0x1405fd835: mov rcx, r12
    rcx = v3266;

    // 0x1405fd83c: mov r13, r12
    r13 = v3266;

    // 0x1405fd879: mov r12, r8
    r12 = v3112;

    // 0x1405fd87c: xor r12, rax
    r12 = v3354;

    // 0x1405fd883: mov rcx, r12
    rcx = v3365;

    // 0x1405fd88a: mov r13, r12
    r13 = v3365;

    // 0x1405fd8cb: mov rdx, qword ptr [r11]
    rdx = v2710;

    // 0x1405fd8d5: mov rdx, qword ptr [r11 + 8]
    rdx = v2048;

    // 0x1405fd8dd: mov rdx, qword ptr [r11 + 0x30]
    rdx = v2050;

    // 0x1405fd8ed: mov r8, qword ptr [r11 + 0x88]
    r8 = v2058;

    // 0x1405fd8f4: mov rdx, qword ptr [r11 + 0xc0]
    rdx = v2390;

    // 0x1405fd902: mov rdx, qword ptr [r11 + 0xe8]
    rdx = v2051;

    // 0x1405fd910: mov rdx, qword ptr [r11 + 0xf8]
    rdx = v2053;

    // 0x1405fd91e: mov rdx, qword ptr [r11 + 0x120]
    rdx = v2057;

    // 0x1405fd92c: mov r9, qword ptr [r11 + 0x158]
    r9 = v2059;

    // 0x1405fd956: mov rax, qword ptr [r11 + 0x170]
    rax = v2049;

    // 0x1405fd964: mov rax, qword ptr [rbp - 0x90]
    rax = v2938;

    // 0x1405fd982: lea rcx, [r14 + r15]
    rcx = t2;

    // 0x1405fd986: imul rcx, rdx
    rcx = v3647;

    // 0x1405fd98a: mov r12, rdx
    r12 = v3640;

    // 0x1405fd99d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2807;

    // 0x1405fd9b1: mov r11, qword ptr [rbp - 0x48]
    r11 = v3176;

    // 0x1405fd9b5: sub r14, r11
    r14 = t3;

    // 0x1405fd9b8: sub r14, rcx
    r14 = t4;

    // 0x1405fd9bb: add rbx, r11
    rbx = t5;

    // 0x1405fd9be: add rbx, rcx
    rbx = t6;

    // 0x1405fd9c1: mov r11, qword ptr [rbp - 0xe0]
    r11 = v2848;

    // 0x1405fd9c8: or r11, rax
    r11 = v3731;

    // 0x1405fd9cb: mov rsi, rax
    rsi = v3685;

    // 0x1405fd9d2: imul r14, r11
    r14 = v3707;

    // 0x1405fd9d6: add rbx, r14
    rbx = t7;

    // 0x1405fd9fb: mov rax, qword ptr [rbp - 0x10]
    rax = v2794;

    // 0x1405fda13: imul rbx, r12
    rbx = v3809;

    // 0x1405fda24: imul rcx, r11
    rcx = v3823;

    // 0x1405fda35: mov rbx, r8
    rbx = v3500;

    // 0x1405fda38: xor rbx, r14
    rbx = t8;

    // 0x1405fda3b: imul rbx, r14
    rbx = t9;

    // 0x1405fda3f: mov rcx, rbx
    rcx = v3870;

    // 0x1405fda42: shr rcx, 0x3c
    rcx = t10;

    // 0x1405fda46: mov r12, rbx
    r12 = v3870;

    // 0x1405fda49: shr r12, 0x20
    r12 = t11;

    // 0x1405fda4d: shr r12, cl
    r12 = t12;

    // 0x1405fda50: xor r12, rbx
    r12 = t13;

    // 0x1405fda5d: mov rbx, r8
    rbx = v3500;

    // 0x1405fda60: xor rbx, r13
    rbx = t14;

    // 0x1405fda63: imul rbx, r13
    rbx = t15;

    // 0x1405fda67: mov rcx, rbx
    rcx = v3917;

    // 0x1405fda6a: shr rcx, 0x3c
    rcx = t16;

    // 0x1405fda6e: mov rax, rbx
    rax = v3917;

    // 0x1405fda71: shr rax, 0x20
    rax = t17;

    // 0x1405fda75: shr rax, cl
    rax = t18;

    // 0x1405fda78: imul r12, r14
    r12 = t19;

    // 0x1405fda7c: xor rax, rbx
    rax = t20;

    // 0x1405fda7f: imul rax, r13
    rax = t21;

    // 0x1405fda83: xor r12, rax
    r12 = t22;

    // 0x1405fda86: mov rdx, rax
    rdx = v3957;

    // 0x1405fda93: mov rax, r8
    rax = v3500;

    // 0x1405fda9a: xor rax, rbx
    rax = t23;

    // 0x1405fda9d: imul rax, rbx
    rax = t24;

    // 0x1405fdaa1: mov rcx, rax
    rcx = v3992;

    // 0x1405fdaa4: shr rcx, 0x3c
    rcx = t25;

    // 0x1405fdaa8: mov r13, rax
    r13 = v3992;

    // 0x1405fdaab: shr r13, 0x20
    r13 = t26;

    // 0x1405fdaaf: shr r13, cl
    r13 = t27;

    // 0x1405fdabc: xor r14, r12
    r14 = t28;

    // 0x1405fdabf: xor r13, rax
    r13 = t29;

    // 0x1405fdac2: imul r13, rbx
    r13 = t30;

    // 0x1405fdac6: mov r12, r9
    r12 = v3554;

    // 0x1405fdad0: sub r12, rax
    r12 = t31;

    // 0x1405fdad7: xor r13, rdx
    r13 = t32;

    // 0x1405fdada: mov rsi, rdx
    rsi = v3968;

    // 0x1405fdaee: xor rdx, r13
    rdx = t33;

    // 0x1405fdaf1: sete r9b
    r9 = t34;

    // 0x1405fdaff: xor r8, rbx
    r8 = t35;

    // 0x1405fdb02: imul r8, rbx
    r8 = t36;

    // 0x1405fdb06: mov rcx, r8
    rcx = v4104;

    // 0x1405fdb09: shr rcx, 0x3c
    rcx = t37;

    // 0x1405fdb0d: mov r13, r8
    r13 = v4104;

    // 0x1405fdb10: shr r13, 0x20
    r13 = t38;

    // 0x1405fdb14: shr r13, cl
    r13 = t39;

    // 0x1405fdb29: xor r13, r8
    r13 = t40;

    // 0x1405fdb2c: imul r13, rbx
    r13 = t41;

    // 0x1405fdb30: xor r13, rsi
    r13 = t42;

    // 0x1405fdb3d: xor rax, r13
    rax = t43;

    // 0x1405fdb40: or rdx, r14
    rdx = t44;

    // 0x1405fdb43: or rdx, rax
    rdx = t45;

    // 0x1405fdb5c: mov r12, qword ptr [rbp - 0x20]
    r12 = v2807;

    // 0x1405fdb63: sub r15, rcx
    r15 = t46;

    // 0x1405fdb70: add rdx, r15
    rdx = t47;

    // 0x1405fdb75: or rax, r14
    rax = t48;

    // 0x1405fdb78: sete sil
    rsi = t49;

    // 0x1405fdb7c: and r9d, esi
    r9 = t50;

    // 0x1405fdb7f: mov rax, qword ptr [rbp - 0x48]
    rax = v3176;

    // 0x1405fdb83: sub rax, rdi
    rax = t51;

    // 0x1405fdb86: mov r14, rdi
    r14 = v4189;

    // 0x1405fdb89: add rax, rcx
    rax = t52;

    // 0x1405fdb96: add rcx, rax
    rcx = t53;

    // 0x1405fdb99: imul rdx, r9
    rdx = t54;

    // 0x1405fdba4: add rcx, rdx
    rcx = t55;

    // 0x1405fdbb4: mov rdx, r10
    rdx = v3791;

    // 0x1405fdbc7: mov r8, qword ptr [rbp - 0x10]
    r8 = v2794;

    // 0x1405fdbcb: mov rdi, r8
    rdi = v4330;

    // 0x1405fdbe1: mov r15, qword ptr [rbp - 0x28]
    r15 = v3640;

    // 0x1405fdbe5: imul rsi, r15
    rsi = v4322;

    // 0x1405fdbf9: mov rsi, r10
    rsi = v3791;

    // 0x1405fdc0f: imul rbx, r9
    rbx = t56;

    // 0x1405fdc13: add rax, rbx
    rax = t57;

    // 0x1405fdc16: mov r9, qword ptr [rbp - 0x60]
    r9 = v3685;

    // 0x1405fdc1e: mov rsi, r14
    rsi = v4258;

    // 0x1405fdc21: movzx ecx, word ptr [rcx + r14]
    rcx = t58;

    // 0x1405fdc2a: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2878;

    // 0x1405fdc35: add rsi, rdx
    rsi = v4429;

    // 0x1405fdc38: sub rax, rdx
    rax = v4415;

    // 0x1405fdc45: add rcx, rax
    rcx = t59;

    // 0x1405fdc4c: mov r13, qword ptr [rcx + rsi]
    r13 = t60;

    // 0x1405fdc6e: imul rdx, r15
    rdx = v4503;

    // 0x1405fdc72: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2895;

    // 0x1405fdc7c: imul rcx, r11
    rcx = v4519;

    // 0x1405fdc89: mov ecx, r13d
    rcx = t61;

    // 0x1405fdc8c: and ecx, 0x3c6a682a
    rcx = t62;

    // 0x1405fdc92: add ecx, ecx
    rcx = t63;

    // 0x1405fdc94: mov edx, r13d
    rdx = t64;

    // 0x1405fdc97: sub rdx, rcx
    rdx = t65;

    // 0x1405fdc9a: lea rcx, [rdx + 0x3c6a682a]
    rcx = t66;

    // 0x1405fdca1: mov rsi, rcx
    rsi = v4586;

    // 0x1405fdca4: or rsi, 0x3fffffff
    rsi = t67;

    // 0x1405fdcab: neg rsi
    rsi = t68;

    // 0x1405fdcae: lea rax, [rdx + rsi]
    rax = t69;

    // 0x1405fdcb2: add rax, 0x7c6a6829
    rax = t70;

    // 0x1405fdcb8: add rdx, 0x7c6a6829
    rdx = t71;

    // 0x1405fdcc4: seta sil
    rsi = t72;

    // 0x1405fdccb: sbb esi, 0
    rsi = t73;

    // 0x1405fdcce: shl rsi, 0x27
    rsi = t74;

    // 0x1405fdcdc: and rax, rcx
    rax = t75;

    // 0x1405fdcdf: or rax, rsi
    rax = t76;

    // 0x1405fdd23: imul rdx, r15
    rdx = v4710;

    // 0x1405fdd2e: mov rcx, rbx
    rcx = v4509;

    // 0x1405fdd34: sub rcx, rsi
    rcx = v4763;

    // 0x1405fdd37: mov rdx, rcx
    rdx = v4771;

    // 0x1405fdd4a: add rax, rsi
    rax = v4791;

    // 0x1405fdd51: add rax, rcx
    rax = v4799;

    // 0x1405fdd65: mov r15, r12
    r15 = v4197;

    // 0x1405fdda0: add rax, rsi
    rax = v4878;

    // 0x1405fddb4: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3037;

    // 0x1405fddbb: mov r9, r12
    r9 = v4911;

    // 0x1405fddbe: xor r9, rdx
    r9 = v4909;

    // 0x1405fddc5: mov rcx, r9
    rcx = v4922;

    // 0x1405fddcc: mov r8, r9
    r8 = v4922;

    // 0x1405fdde0: mov r10, r12
    r10 = v4911;

    // 0x1405fdde3: xor r10, rsi
    r10 = v4951;

    // 0x1405fddea: mov rcx, r10
    rcx = v4962;

    // 0x1405fddf1: mov r11, r10
    r11 = v4962;

    // 0x1405fde13: mov r9, r12
    r9 = v4911;

    // 0x1405fde16: xor r9, rsi
    r9 = v5013;

    // 0x1405fde1d: mov rcx, r9
    rcx = v5024;

    // 0x1405fde24: mov rdx, r9
    rdx = v5024;

    // 0x1405fde42: mov r9, r12
    r9 = v4911;

    // 0x1405fde45: xor r9, rsi
    r9 = v5071;

    // 0x1405fde4c: mov rcx, r9
    rcx = v5082;

    // 0x1405fde53: mov r10, r9
    r10 = v5082;

    // 0x1405fdeac: mov r10, r12
    r10 = v4911;

    // 0x1405fdeaf: xor r10, rsi
    r10 = v5191;

    // 0x1405fdeb6: mov rcx, r10
    rcx = v5202;

    // 0x1405fdebd: mov r11, r10
    r11 = v5202;

    // 0x1405fdefa: mov r11, r12
    r11 = v4911;

    // 0x1405fdefd: xor r11, r8
    r11 = v5281;

    // 0x1405fdf04: mov rcx, r11
    rcx = v5292;

    // 0x1405fdf0b: mov r10, r11
    r10 = v5292;

    // 0x1405fdf1f: mov rbx, r12
    rbx = v4911;

    // 0x1405fdf22: xor rbx, rsi
    rbx = v5321;

    // 0x1405fdf29: mov rcx, rbx
    rcx = v5332;

    // 0x1405fdf30: mov r9, rbx
    r9 = v5332;

    // 0x1405fdf5f: sub r8, rdx
    r8 = v5407;

    // 0x1405fdf8b: mov r10, r12
    r10 = v4911;

    // 0x1405fdf8e: xor r10, rsi
    r10 = v5454;

    // 0x1405fdf95: mov rcx, r10
    rcx = v5465;

    // 0x1405fdf9c: mov r11, r10
    r11 = v5465;

    // 0x1405fdfd8: mov r11, r12
    r11 = v4911;

    // 0x1405fdfdb: xor r11, rsi
    r11 = v5547;

    // 0x1405fdfe2: mov rcx, r11
    rcx = v5558;

    // 0x1405fdfe9: mov rbx, r11
    rbx = v5558;

    // 0x1405fe02b: mov r10, r12
    r10 = v4911;

    // 0x1405fe02e: xor r10, rsi
    r10 = v5651;

    // 0x1405fe035: mov rcx, r10
    rcx = v5662;

    // 0x1405fe03c: mov r11, r10
    r11 = v5662;

    // 0x1405fe057: add r8, rdx
    r8 = v5383;

    // 0x1405fe05a: mov rdx, r11
    rdx = v5702;

    // 0x1405fe05d: sub rdx, r8
    rdx = v5728;

    // 0x1405fe06a: mov r10, qword ptr [rbp - 0x38]
    r10 = v3112;

    // 0x1405fe06e: xor r10, rsi
    r10 = v5738;

    // 0x1405fe075: mov rcx, r10
    rcx = v5749;

    // 0x1405fe07c: mov r9, r10
    r9 = v5749;

    // 0x1405fe0a9: add rcx, r8
    rcx = v5720;

    // 0x1405fe0ac: mov rdx, r9
    rdx = v5799;

    // 0x1405fe0af: sub rdx, rcx
    rdx = v5829;

    // 0x1405fe0bf: mov rax, qword ptr [rbp - 0x28]
    rax = v3640;

    // 0x1405fe0cd: add r12, rcx
    r12 = v5821;

    // 0x1405fe0d3: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3685;

    // 0x1405fe0e3: sub rsi, r12
    rsi = v5892;

    // 0x1405fe0fb: mov r9, qword ptr [rbp - 0x78]
    r9 = v4433;

    // 0x1405fe0ff: add rcx, r9
    rcx = t77;

    // 0x1405fe10c: and rcx, rax
    rcx = t78;

    // 0x1405fe112: seta dil
    rdi = t79;

    // 0x1405fe120: mov r8, r9
    r8 = v5921;

    // 0x1405fe123: mov rax, r9
    rax = v5921;

    // 0x1405fe126: xor r8, r10
    r8 = t80;

    // 0x1405fe129: imul r8, r10
    r8 = t81;

    // 0x1405fe12d: mov rcx, r8
    rcx = v5963;

    // 0x1405fe130: shr rcx, 0x3c
    rcx = t82;

    // 0x1405fe134: mov r9, r8
    r9 = v5963;

    // 0x1405fe137: shr r9, 0x20
    r9 = t83;

    // 0x1405fe13b: shr r9, cl
    r9 = t84;

    // 0x1405fe13e: xor r9, r8
    r9 = t85;

    // 0x1405fe14b: mov rbx, rax
    rbx = v5954;

    // 0x1405fe14e: xor rbx, r11
    rbx = t86;

    // 0x1405fe151: imul rbx, r11
    rbx = t87;

    // 0x1405fe155: mov rcx, rbx
    rcx = v6010;

    // 0x1405fe158: shr rcx, 0x3c
    rcx = t88;

    // 0x1405fe15c: mov r8, rbx
    r8 = v6010;

    // 0x1405fe15f: shr r8, 0x20
    r8 = t89;

    // 0x1405fe163: shr r8, cl
    r8 = t90;

    // 0x1405fe166: imul r9, r10
    r9 = t91;

    // 0x1405fe16a: xor r8, rbx
    r8 = t92;

    // 0x1405fe16d: imul r8, r11
    r8 = t93;

    // 0x1405fe174: xor r9, r8
    r9 = t94;

    // 0x1405fe184: setne bl
    rbx = t95;

    // 0x1405fe194: mov r10, rax
    r10 = v5954;

    // 0x1405fe197: mov rdx, rax
    rdx = v5954;

    // 0x1405fe19a: xor r10, r9
    r10 = t96;

    // 0x1405fe19d: imul r10, r9
    r10 = t97;

    // 0x1405fe1a1: mov rcx, r10
    rcx = v6097;

    // 0x1405fe1a4: shr rcx, 0x3c
    rcx = t98;

    // 0x1405fe1a8: mov r11, r10
    r11 = v6097;

    // 0x1405fe1ab: shr r11, 0x20
    r11 = t99;

    // 0x1405fe1af: shr r11, cl
    r11 = t100;

    // 0x1405fe1bc: mov rax, qword ptr [rbp - 0xc8]
    rax = v4673;

    // 0x1405fe1c7: xor r11, r10
    r11 = t101;

    // 0x1405fe1ca: imul r11, r9
    r11 = t102;

    // 0x1405fe1ce: xor r11, r8
    r11 = t103;

    // 0x1405fe1de: setne r11b
    r11 = t104;

    // 0x1405fe1f0: mov r9, rdx
    r9 = v6088;

    // 0x1405fe1f3: xor r9, rax
    r9 = t105;

    // 0x1405fe1f6: imul r9, rax
    r9 = t106;

    // 0x1405fe1fa: mov rcx, r9
    rcx = v6186;

    // 0x1405fe1fd: shr rcx, 0x3c
    rcx = t107;

    // 0x1405fe201: mov r10, r9
    r10 = v6186;

    // 0x1405fe204: shr r10, 0x20
    r10 = t108;

    // 0x1405fe208: shr r10, cl
    r10 = t109;

    // 0x1405fe20b: xor r10, r9
    r10 = t110;

    // 0x1405fe20e: imul r10, rax
    r10 = t111;

    // 0x1405fe212: xor r10, r8
    r10 = t112;

    // 0x1405fe215: mov r9d, r11d
    r9 = t113;

    // 0x1405fe218: or r9b, bl
    r9 = t114;

    // 0x1405fe228: setne dl
    rdx = t115;

    // 0x1405fe238: sub rax, r12
    rax = v6259;

    // 0x1405fe23b: sub rax, rsi
    rax = v6261;

    // 0x1405fe248: mov r15, qword ptr [rbp - 0x40]
    r15 = v3500;

    // 0x1405fe24c: mov r11, r15
    r11 = v6279;

    // 0x1405fe24f: xor r11, r10
    r11 = t116;

    // 0x1405fe252: imul r11, r10
    r11 = t117;

    // 0x1405fe256: mov rcx, r11
    rcx = v6290;

    // 0x1405fe259: shr rcx, 0x3c
    rcx = t118;

    // 0x1405fe25d: mov r8, r11
    r8 = v6290;

    // 0x1405fe260: shr r8, 0x20
    r8 = t119;

    // 0x1405fe264: shr r8, cl
    r8 = t120;

    // 0x1405fe267: xor r8, r11
    r8 = t121;

    // 0x1405fe274: mov rbx, r15
    rbx = v6279;

    // 0x1405fe277: xor rbx, r11
    rbx = t122;

    // 0x1405fe27a: imul rbx, r11
    rbx = t123;

    // 0x1405fe27e: mov rcx, rbx
    rcx = v6337;

    // 0x1405fe281: shr rcx, 0x3c
    rcx = t124;

    // 0x1405fe285: mov r14, rbx
    r14 = v6337;

    // 0x1405fe288: shr r14, 0x20
    r14 = t125;

    // 0x1405fe28c: shr r14, cl
    r14 = t126;

    // 0x1405fe28f: imul r8, r10
    r8 = t127;

    // 0x1405fe293: xor r14, rbx
    r14 = t128;

    // 0x1405fe296: imul r14, r11
    r14 = t129;

    // 0x1405fe29a: or r9b, dl
    r9 = t130;

    // 0x1405fe29d: movzx ecx, r9b
    rcx = t131;

    // 0x1405fe2b5: xor r14, r8
    r14 = t132;

    // 0x1405fe2c5: sete dil
    rdi = t133;

    // 0x1405fe2d7: mov r9, r15
    r9 = v6279;

    // 0x1405fe2da: xor r9, rdx
    r9 = t134;

    // 0x1405fe2dd: imul r9, rdx
    r9 = t135;

    // 0x1405fe2e1: mov rcx, r9
    rcx = v6457;

    // 0x1405fe2e4: shr rcx, 0x3c
    rcx = t136;

    // 0x1405fe2e8: mov r10, r9
    r10 = v6457;

    // 0x1405fe2eb: shr r10, 0x20
    r10 = t137;

    // 0x1405fe2ef: shr r10, cl
    r10 = t138;

    // 0x1405fe2f2: xor r10, r9
    r10 = t139;

    // 0x1405fe2f5: imul r10, rdx
    r10 = t140;

    // 0x1405fe2f9: xor r10, r8
    r10 = t141;

    // 0x1405fe30b: sete dl
    rdx = t142;

    // 0x1405fe31e: mov r10, r15
    r10 = v6279;

    // 0x1405fe321: xor r10, r9
    r10 = t143;

    // 0x1405fe324: imul r10, r9
    r10 = t144;

    // 0x1405fe328: mov rcx, r10
    rcx = v6541;

    // 0x1405fe32b: shr rcx, 0x3c
    rcx = t145;

    // 0x1405fe32f: mov r11, r10
    r11 = v6541;

    // 0x1405fe332: shr r11, 0x20
    r11 = t146;

    // 0x1405fe336: shr r11, cl
    r11 = t147;

    // 0x1405fe339: xor r11, r10
    r11 = t148;

    // 0x1405fe33c: imul r11, r9
    r11 = t149;

    // 0x1405fe340: xor r11, r8
    r11 = t150;

    // 0x1405fe343: mov r8d, edx
    r8 = t151;

    // 0x1405fe346: and r8b, dil
    r8 = t152;

    // 0x1405fe358: sete dl
    rdx = t153;

    // 0x1405fe35b: mov edi, edx
    rdi = t154;

    // 0x1405fe36d: mov r10, r15
    r10 = v6279;

    // 0x1405fe370: xor r10, r9
    r10 = t155;

    // 0x1405fe373: imul r10, r9
    r10 = t156;

    // 0x1405fe377: mov rcx, r10
    rcx = v6638;

    // 0x1405fe37a: shr rcx, 0x3c
    rcx = t157;

    // 0x1405fe37e: mov rdx, r10
    rdx = v6638;

    // 0x1405fe381: shr rdx, 0x20
    rdx = t158;

    // 0x1405fe385: shr rdx, cl
    rdx = t159;

    // 0x1405fe388: xor rdx, r10
    rdx = t160;

    // 0x1405fe38b: imul rdx, r9
    rdx = t161;

    // 0x1405fe38f: xor rdx, qword ptr [rbp - 0x50]
    rdx = t162;

    // 0x1405fe39a: mov rcx, rdx
    rcx = v6678;

    // 0x1405fe39d: sub rcx, r12
    rcx = v6696;

    // 0x1405fe3a0: sub rcx, rsi
    rcx = v6698;

    // 0x1405fe3a3: sub rcx, rax
    rcx = v6706;

    // 0x1405fe3b0: add r9, rcx
    r9 = t163;

    // 0x1405fe3b3: add r12, qword ptr [rbp - 0xf8]
    r12 = v3448;

    // 0x1405fe3ba: add r12, rsi
    r12 = v6732;

    // 0x1405fe3bd: add r12, rax
    r12 = v6740;

    // 0x1405fe3c0: movzx ebx, r8b
    rbx = t164;

    // 0x1405fe3c4: and ebx, edi
    rbx = t165;

    // 0x1405fe3c6: or ebx, dword ptr [rbp - 0xd8]
    rbx = t166;

    // 0x1405fe3d3: add r12, r9
    r12 = v6748;

    // 0x1405fe3e7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2807;

    // 0x1405fe405: and rcx, r13
    rcx = t167;

    // 0x1405fe408: add rcx, rcx
    rcx = t168;

    // 0x1405fe415: add r8, r13
    r8 = t169;

    // 0x1405fe418: mov r9, r8
    r9 = v6846;

    // 0x1405fe41b: sub r8, rcx
    r8 = t170;

    // 0x1405fe41e: xor rax, qword ptr [rbp - 0xd0]
    rax = t171;

    // 0x1405fe42d: mov r10, r13
    r10 = v4482;

    // 0x1405fe43a: and r10, rdx
    r10 = t172;

    // 0x1405fe43d: and r9, rdx
    r9 = t173;

    // 0x1405fe440: mov rsi, r13
    rsi = v4482;

    // 0x1405fe443: shr rsi, 0x27
    rsi = t174;

    // 0x1405fe447: mov r11, r13
    r11 = v4482;

    // 0x1405fe44a: shr r11, 0x26
    r11 = t175;

    // 0x1405fe44e: and r11d, 0x13e3fcd
    r11 = t176;

    // 0x1405fe458: adc esi, 0
    rsi = t177;

    // 0x1405fe45b: and r8, rdx
    r8 = t178;

    // 0x1405fe461: sbb esi, r11d
    rsi = t179;

    // 0x1405fe464: add esi, 0x9f1fe6
    rsi = t180;

    // 0x1405fe46a: shl rsi, 0x27
    rsi = t181;

    // 0x1405fe46e: or rsi, r8
    rsi = t182;

    // 0x1405fe471: shr rsi, cl
    rsi = t183;

    // 0x1405fe474: sub rsi, rax
    rsi = t184;

    // 0x1405fe477: mov r12, qword ptr [rbp - 0x18]
    r12 = v5389;

    // 0x1405fe47f: add rsi, rax
    rsi = v6864;

    // 0x1405fe48c: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3461;

    // 0x1405fe490: imul rax, rdi
    rax = t185;

    // 0x1405fe494: sub rax, rsi
    rax = t186;

    // 0x1405fe497: mov r9, qword ptr [rbp - 0x10]
    r9 = v5633;

    // 0x1405fe49f: add rax, rsi
    rax = v7017;

    // 0x1405fe4a2: sub rdi, rax
    rdi = t187;

    // 0x1405fe4a5: mov r14, rdi
    r14 = v7055;

    // 0x1405fe4a8: mov r10, qword ptr [rbp - 0x28]
    r10 = v5851;

    // 0x1405fe4b5: mov r11, qword ptr [rbp - 0x78]
    r11 = v4433;

    // 0x1405fe4b9: sub rcx, r11
    rcx = t188;

    // 0x1405fe4c7: setb sil
    rsi = t189;

    // 0x1405fe4cf: adc esi, -1
    rsi = t190;

    // 0x1405fe4d2: shl rsi, 0x22
    rsi = t191;

    // 0x1405fe4e0: and rcx, r8
    rcx = t192;

    // 0x1405fe4e3: or rcx, rsi
    rcx = t193;

    // 0x1405fe4f0: imul rsi, rcx
    rsi = t194;

    // 0x1405fe4f4: sub rsi, rax
    rsi = t195;

    // 0x1405fe4f7: sub rsi, r14
    rsi = v7148;

    // 0x1405fe4fa: sub rdi, r14
    rdi = v7055;

    // 0x1405fe4fd: add r14, rax
    r14 = v7047;

    // 0x1405fe500: mov r8, qword ptr [rbp - 0x30]
    r8 = v5902;

    // 0x1405fe508: sub rdi, rsi
    rdi = v7164;

    // 0x1405fe50b: add r14, rsi
    r14 = v7172;

    // 0x1405fe50e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6401;

    // 0x1405fe512: mov rax, rdx
    rax = v7202;

    // 0x1405fe515: or rax, rbx
    rax = v6776;

    // 0x1405fe523: add r14, rdi
    r14 = v7194;

    // 0x1405fe52d: mov r15, qword ptr [rbp - 0x70]
    r15 = v3487;

    // 0x1405fe531: mov rax, r15
    rax = v7247;

    // 0x1405fe559: mov rax, qword ptr [rbp - 0x68]
    rax = v4135;

    // 0x1405fe564: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3474;

    // 0x1405fe568: sub rsi, rcx
    rsi = t196;

    // 0x1405fe56b: add rcx, rax
    rcx = v7301;

    // 0x1405fe56e: sub rsi, rax
    rsi = v7324;

    // 0x1405fe571: or r10, r9
    r10 = v7041;

    // 0x1405fe574: mov rax, r8
    rax = v7180;

    // 0x1405fe577: or r8, rbx
    r8 = v6776;

    // 0x1405fe57e: or r8, r10
    r8 = v7348;

    // 0x1405fe581: mov rdi, r10
    rdi = v7348;

    // 0x1405fe588: or r8, rdx
    r8 = v7202;

    // 0x1405fe58f: add rsi, rcx
    rsi = v7332;

    // 0x1405fe5ab: or rdi, r12
    rdi = v7011;

    // 0x1405fe5ae: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3500;

    // 0x1405fe5b2: lea r9, [r10 + rcx]
    r9 = t197;

    // 0x1405fe5ba: mov rsi, rdx
    rsi = v7202;

    // 0x1405fe5bd: or rsi, rax
    rsi = v7355;

    // 0x1405fe5c0: add r13, r10
    r13 = t198;

    // 0x1405fe5c3: sub r13, rdi
    r13 = v7470;

    // 0x1405fe5ca: sub r9, rdi
    r9 = v7455;

    // 0x1405fe5cd: sub r9, r13
    r9 = v7490;

    // 0x1405fe5d0: add rdi, qword ptr [rbp - 0x90]
    rdi = v2938;

    // 0x1405fe5d7: add rdi, r13
    rdi = v7506;

    // 0x1405fe5da: mov rax, qword ptr [rbp - 0x20]
    rax = v2807;

    // 0x1405fe5ed: add rdi, r9
    rdi = v7514;

    // 0x1405fe5f4: mov rax, qword ptr [rbp - 0xd0]
    rax = v3528;

    // 0x1405fe5fb: mov r13, rax
    r13 = v7571;

    // 0x1405fe608: and r13, r14
    r13 = t199;

    // 0x1405fe60b: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3767;

    // 0x1405fe612: mov r10, rdx
    r10 = v7584;

    // 0x1405fe61b: mov rdi, rax
    rdi = v7571;

    // 0x1405fe61e: sub rdi, rdx
    rdi = v7603;

    // 0x1405fe621: mov ecx, edi
    rcx = t200;

    // 0x1405fe629: mov r11, rcx
    r11 = v7614;

    // 0x1405fe62c: or r11, r9
    r11 = t201;

    // 0x1405fe62f: add r9, rcx
    r9 = t202;

    // 0x1405fe632: neg r11
    r11 = t203;

    // 0x1405fe635: add r11, rcx
    r11 = t204;

    // 0x1405fe638: add r11, 0x7ffffff
    r11 = t205;

    // 0x1405fe644: seta bl
    rbx = t206;

    // 0x1405fe64a: sbb ebx, 0
    rbx = t207;

    // 0x1405fe657: mov r9, qword ptr [rbp - 0x150]
    r9 = v4811;

    // 0x1405fe65e: mov r12, qword ptr [rbp - 0x148]
    r12 = v4890;

    // 0x1405fe669: shl rbx, 0x27
    rbx = t208;

    // 0x1405fe66d: and r11, r14
    r11 = t209;

    // 0x1405fe670: mov r12, r14
    r12 = v7575;

    // 0x1405fe673: sub r11, r15
    r11 = v7717;

    // 0x1405fe676: add r11, rbx
    r11 = t210;

    // 0x1405fe679: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5389;

    // 0x1405fe681: mov r9, qword ptr [rbp - 0x88]
    r9 = v3515;

    // 0x1405fe688: sub r9, r15
    r9 = v7748;

    // 0x1405fe68b: sub r9, r11
    r9 = v7750;

    // 0x1405fe692: add r9, r11
    r9 = v7744;

    // 0x1405fe695: add r9, r15
    r9 = v7541;

    // 0x1405fe69f: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3037;

    // 0x1405fe6a6: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4673;

    // 0x1405fe6ad: sub rcx, r9
    rcx = v7799;

    // 0x1405fe6c2: sub r14, rcx
    r14 = v7815;

    // 0x1405fe6ca: add r14, rcx
    r14 = v7809;

    // 0x1405fe6d4: mov r8, r14
    r8 = v7841;

    // 0x1405fe6d7: sub r8, r9
    r8 = v7849;

    // 0x1405fe6e4: mov r9, qword ptr [rbp - 0x20]
    r9 = v2807;

    // 0x1405fe6eb: add r8, r11
    r8 = v7863;

    // 0x1405fe6ee: mov r11, r14
    r11 = v7841;

    // 0x1405fe6f6: sub r8, r11
    r8 = v7870;

    // 0x1405fe70a: add rcx, r11
    rcx = v7880;

    // 0x1405fe70d: sub r14, r11
    r14 = v7841;

    // 0x1405fe710: add rcx, rbx
    rcx = v7902;

    // 0x1405fe713: sub r14, rbx
    r14 = v7914;

    // 0x1405fe716: mov r11, qword ptr [rbp - 0x50]
    r11 = v6776;

    // 0x1405fe71e: add r14, rcx
    r14 = v7922;

    // 0x1405fe721: and rdi, r12
    rdi = t211;

    // 0x1405fe724: mov r8, r9
    r8 = v7861;

    // 0x1405fe730: mov rsi, rax
    rsi = v7571;

    // 0x1405fe733: shr rsi, 0x27
    rsi = t212;

    // 0x1405fe73e: adc esi, 0
    rsi = t213;

    // 0x1405fe745: adc esi, -1
    rsi = t214;

    // 0x1405fe748: sub esi, edx
    rsi = t214;

    // 0x1405fe74a: shl rsi, 0x27
    rsi = t215;

    // 0x1405fe74e: or rsi, rdi
    rsi = t216;

    // 0x1405fe754: mov r15, r9
    r15 = v7861;

    // 0x1405fe759: shr rsi, cl
    rsi = t217;

    // 0x1405fe762: or rbx, qword ptr [rbp - 0xe0]
    rbx = v2848;

    // 0x1405fe769: or rbx, qword ptr [rbp - 0x30]
    rbx = v8072;

    // 0x1405fe76d: or rbx, r11
    rbx = v8079;

    // 0x1405fe770: mov rdx, r11
    rdx = v7938;

    // 0x1405fe773: or rbx, qword ptr [rbp - 0x68]
    rbx = v8086;

    // 0x1405fe777: sub rax, rsi
    rax = t218;

    // 0x1405fe77a: or rbx, qword ptr [rbp - 0x38]
    rbx = v8095;

    // 0x1405fe77e: imul rbx, rax
    rbx = v8102;

    // 0x1405fe78c: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3500;

    // 0x1405fe790: mov r10, rdi
    r10 = v8123;

    // 0x1405fe793: xor r10, rax
    r10 = t219;

    // 0x1405fe796: imul r10, rax
    r10 = t220;

    // 0x1405fe79a: mov rcx, r10
    rcx = v8134;

    // 0x1405fe79d: shr rcx, 0x3c
    rcx = t221;

    // 0x1405fe7a1: mov r8, r10
    r8 = v8134;

    // 0x1405fe7a4: shr r8, 0x20
    r8 = t222;

    // 0x1405fe7a8: shr r8, cl
    r8 = t223;

    // 0x1405fe7ab: xor r8, r10
    r8 = t224;

    // 0x1405fe7b8: xor rdi, r10
    rdi = t225;

    // 0x1405fe7bb: imul rdi, r10
    rdi = t226;

    // 0x1405fe7bf: mov rcx, rdi
    rcx = v8179;

    // 0x1405fe7c2: shr rcx, 0x3c
    rcx = t227;

    // 0x1405fe7c6: mov r11, rdi
    r11 = v8179;

    // 0x1405fe7c9: shr r11, 0x20
    r11 = t228;

    // 0x1405fe7cd: shr r11, cl
    r11 = t229;

    // 0x1405fe7d0: imul r8, rax
    r8 = t230;

    // 0x1405fe7d4: xor r11, rdi
    r11 = t231;

    // 0x1405fe7d7: imul r11, r10
    r11 = t232;

    // 0x1405fe7db: xor r11, r8
    r11 = t233;

    // 0x1405fe7e8: xor rax, r11
    rax = t234;

    // 0x1405fe7f5: imul rcx, rax
    rcx = t235;

    // 0x1405fe7f9: mov rax, qword ptr [rbp - 0x188]
    rax = v3541;

    // 0x1405fe800: sub rcx, rax
    rcx = t236;

    // 0x1405fe80d: add rdi, rcx
    rdi = t237;

    // 0x1405fe814: add rdi, rax
    rdi = v8245;

    // 0x1405fe825: mov rax, qword ptr [rbp - 0x180]
    rax = v3554;

    // 0x1405fe82c: imul r13, rax
    r13 = t238;

    // 0x1405fe834: add r13, rax
    r13 = v8290;

    // 0x1405fe837: add rbx, rsi
    rbx = t239;

    // 0x1405fe83a: mov rdi, qword ptr [rbp - 0x190]
    rdi = v3580;

    // 0x1405fe852: mov r8, qword ptr [rbp - 0x198]
    r8 = v3567;

    // 0x1405fe86c: mov rax, qword ptr [rbp - 0xc0]
    rax = v2878;

    // 0x1405fe887: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3685;

    // 0x1405fe8a7: mov eax, dword ptr [rbp - 0x94]
    rax = t240;

    // 0x1405fe8ad: and al, byte ptr [rbp - 1]
    rax = t241;

    // 0x1405fe8b0: movzx eax, al
    rax = t242;

    // 0x1405fe8b3: mov edi, dword ptr [rbp - 0x98]
    rdi = t243;

    // 0x1405fe8b9: and edi, eax
    rdi = t244;

    // 0x1405fe8bb: or edi, dword ptr [rbp - 0xd8]
    rdi = t245;

    // 0x1405fe8c5: mov al, byte ptr [rbp - 3]
    rax = t246;

    // 0x1405fe8c8: or al, byte ptr [rbp - 2]
    rax = t247;

    // 0x1405fe8cb: or al, byte ptr [rbp - 4]
    rax = t248;

    // 0x1405fe8ce: movzx edi, al
    rdi = t249;

    // 0x1405fe8d7: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3341;

    // 0x1405fe8ee: mov rdi, rax
    rdi = v8518;

    // 0x1405fe8f4: mov r12, rax
    r12 = v8527;

    // 0x1405fe8f7: mov r15, rdx
    r15 = v8528;

    // 0x1405fe8fe: add r15, r8
    r15 = v8536;

    // 0x1405fe901: add r12, qword ptr [rbp - 0xe8]
    r12 = v2999;

    // 0x1405fe919: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v3593;

    // 0x1405fe920: imul rdx, r9
    rdx = t250;

    // 0x1405fe924: sub r9, qword ptr [rbp - 0x100]
    r9 = t251;

    // 0x1405fe92b: mov rax, qword ptr [rbp - 0x58]
    rax = v7427;

    // 0x1405fe92f: add rsi, rax
    rsi = t252;

    // 0x1405fe937: add rdx, rax
    rdx = t253;

    // 0x1405fe93a: sub rdx, rsi
    rdx = v8594;

    // 0x1405fe942: sub r9, rsi
    r9 = v8572;

    // 0x1405fe945: sub r9, rdx
    r9 = v8614;

    // 0x1405fe952: add r9, rax
    r9 = t254;

    // 0x1405fe955: mov r11, r9
    r11 = v8632;

    // 0x1405fe95d: mov rax, qword ptr [rbp - 0x48]
    rax = v3176;

    // 0x1405fe961: mov r8, rax
    r8 = v8646;

    // 0x1405fe96e: and r8, r10
    r8 = t255;

    // 0x1405fe971: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4433;

    // 0x1405fe975: lea rcx, [rdi + rax]
    rcx = t256;

    // 0x1405fe979: and rcx, r10
    rcx = t257;

    // 0x1405fe97c: add rdi, rax
    rdi = t256;

    // 0x1405fe97f: add rdi, 0x70
    rdi = t258;

    // 0x1405fe983: shr rax, 0x22
    rax = t259;

    // 0x1405fe99a: mov rcx, qword ptr [rbp - 0x138]
    rcx = v6787;

    // 0x1405fe9ad: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v2792;

    // 0x1405fe9b7: mov r10, qword ptr [rbp - 0x128]
    r10 = v7228;

    // 0x1405fe9c2: mov r10, qword ptr [rbp - 0x80]
    r10 = v7406;

    // 0x1405fe9ca: mov r10, qword ptr [rbp - 0x70]
    r10 = v7552;

    // 0x1405fe9d5: mov r10, qword ptr [rbp - 0x88]
    r10 = v7778;

    // 0x1405fe9f1: mov r10, qword ptr [rbp - 0x40]
    r10 = v8269;

    // 0x1405fea11: mov r12, rcx
    r12 = v8736;

    // 0x1405fea14: seta al
    rax = t260;

    // 0x1405fea21: and rdi, rcx
    rdi = t261;

    // 0x1405fea28: adc eax, dword ptr [rbp - 0x48]
    rax = t262;

    // 0x1405fea2b: shl rax, 0x22
    rax = t263;

    // 0x1405fea2f: or rax, rdi
    rax = t264;

    // 0x1405fea3c: imul rcx, rax
    rcx = t265;

    // 0x1405fea40: add rcx, qword ptr [rbp - 0x58]
    rcx = t266;

    // 0x1405fea44: sub rcx, rsi
    rcx = v8919;

    // 0x1405fea47: sub rcx, rdx
    rcx = v8927;

    // 0x1405fea4a: sub rcx, r11
    rcx = v8935;

    // 0x1405fea4d: mov r14, qword ptr [rbp - 0x30]
    r14 = v5902;

    // 0x1405fea55: sub r9, r11
    r9 = v8632;

    // 0x1405fea58: sub r9, rcx
    r9 = v8957;

    // 0x1405fea63: add rsi, qword ptr [rbp - 0x90]
    rsi = v2938;

    // 0x1405fea6a: add rsi, rdx
    rsi = v8977;

    // 0x1405fea6d: add rsi, r11
    rsi = v8985;

    // 0x1405fea70: add rsi, rcx
    rsi = v8993;

    // 0x1405fea73: add rsi, r9
    rsi = v9001;

    // 0x1405fea7e: mov rax, qword ptr [rbp - 0x170]
    rax = v5147;

    // 0x1405fea85: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5702;

    // 0x1405fea9c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5633;

    // 0x1405feaa4: add rcx, rax
    rcx = v9028;

    // 0x1405feaa7: mov rdx, qword ptr [rbp - 0x158]
    rdx = v5799;

    // 0x1405feabe: mov r9, qword ptr [rbp - 0x28]
    r9 = v5851;

    // 0x1405feac6: add rax, rcx
    rax = v9056;

    // 0x1405feae7: sub rsi, rcx
    rsi = v9114;

    // 0x1405feaea: mov r10, qword ptr [rbp - 0x38]
    r10 = v6401;

    // 0x1405feaf2: mov rdx, qword ptr [rbp - 0x140]
    rdx = v6678;

    // 0x1405feaf9: sub rdx, rax
    rdx = t267;

    // 0x1405feafc: sub rdx, rcx
    rdx = v9138;

    // 0x1405feaff: sub rdx, rsi
    rdx = v9146;

    // 0x1405feb02: mov rdi, rdx
    rdi = v9154;

    // 0x1405feb0f: add rdx, rdi
    rdx = t268;

    // 0x1405feb19: add rax, rcx
    rax = v9174;

    // 0x1405feb1c: add rax, rsi
    rax = v9182;

    // 0x1405feb2c: mov r11, qword ptr [rbp - 0x50]
    r11 = v6776;

    // 0x1405feb34: add rcx, rdx
    rcx = v9200;

    // 0x1405feb3f: mov rax, qword ptr [rbp - 0x168]
    rax = v5263;

    // 0x1405feb62: add rax, rdx
    rax = v9245;

    // 0x1405feb6a: sub rdx, rax
    rdx = v9241;

    // 0x1405feb77: add rsi, rdx
    rsi = v9267;

    // 0x1405feb7e: sub rdx, rsi
    rdx = v9259;

    // 0x1405feb8b: add rdi, rdx
    rdi = v9289;

    // 0x1405feb92: sub rdx, rdi
    rdx = v9281;

    // 0x1405feb9f: add rcx, rdx
    rcx = v9311;

    // 0x1405feba6: sub rdx, rcx
    rdx = v9303;

    // 0x1405febb3: add r9, rdx
    r9 = v9333;

    // 0x1405febba: sub rdx, r9
    rdx = v9325;

    // 0x1405febc7: add r10, rdx
    r10 = v9355;

    // 0x1405febce: add r8, qword ptr [rbp - 0x108]
    r8 = v3502;

    // 0x1405febd5: add r8, rax
    r8 = v9369;

    // 0x1405febd8: add r8, rsi
    r8 = v9377;

    // 0x1405febdb: add r8, rdi
    r8 = v9385;

    // 0x1405febde: add r8, rcx
    r8 = v9393;

    // 0x1405febe1: add r8, r9
    r8 = v9401;

    // 0x1405febe4: add r8, r10
    r8 = v9409;

    // 0x1405febff: pop rbp
    rbp = v2057;

    // 0x14039e7ef: mov rsp, r12
    rsp = v8869;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8749;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8762;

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
    rsi = v8775;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8788;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7944;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8308;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8823;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8300;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9009;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b97c7: mov rdi, rcx
    rdi = v9469;

    // 0x1401b97d4: mov rsi, rcx
    rsi = v9469;

    // 0x1401b97d7: imul rsi, rax
    rsi = t269;

    // 0x1401b97db: mov r10, rsi
    r10 = v9657;

    // 0x1401b97de: shr r10, 0x20
    r10 = t270;

    // 0x1401b97e2: mov rcx, rsi
    rcx = v9657;

    // 0x1401b97e5: shr rcx, 0x3c
    rcx = t271;

    // 0x1401b97e9: shr r10, cl
    r10 = t272;

    // 0x1401b97ec: mov rbx, rdx
    rbx = v9525;

    // 0x1401b97f3: or r9, r8
    r9 = v9475;

    // 0x1401b97fe: sete cl
    rcx = t273;

    // 0x1401b980f: xor rsi, r10
    rsi = t274;

    // 0x1401b9812: imul rsi, rax
    rsi = t275;

    // 0x1401b9816: xor rsi, rdi
    rsi = t276;

    // 0x1401b9823: imul rax, rsi
    rax = t277;

    // 0x1401b9831: xor rcx, rdi
    rcx = t278;

    // 0x1401b9834: xor rcx, rax
    rcx = t279;

    // 0x1401b9837: imul r8d, esi, 0xb1054a4c
    r8 = t280;

    // 0x1401b983e: xor r8d, 0x8be61da8
    r8 = t281;

    // 0x1401b984f: and rax, r9
    rax = 0x400;

    // 0x1401b9860: imul rdx, rsi
    rdx = t282;

    // 0x1401b986b: sub r10, rdx
    r10 = t283;

    // 0x1401b986e: mov rdx, r9
    rdx = v9790;

    // 0x1401b9871: mov r9, rax
    r9 = v9783;

    // 0x1401b9874: call r10
    rsp = 0x7fff001fef18;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t284;
    *(uint8_t*)0x7fff001fee4e = t285;
    *(uint8_t*)0x7fff001fee4d = t286;
    *(uint8_t*)0x7fff001fee4c = t287;
    *(uint8_t*)0x7fff001fee4b = t288;
    *(uint8_t*)0x7fff001fee4a = t289;
    *(uint8_t*)0x7fff001fee49 = t290;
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
    *(uint8_t*)0x7fff001fee77 = t291;
    *(uint8_t*)0x7fff001fee76 = t292;
    *(uint8_t*)0x7fff001fee75 = t293;
    *(uint8_t*)0x7fff001fee74 = t294;
    *(uint8_t*)0x7fff001fee73 = t295;
    *(uint8_t*)0x7fff001fee72 = t296;
    *(uint8_t*)0x7fff001fee71 = t297;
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
    *(uint8_t*)0x7fff001fee97 = t298;
    *(uint8_t*)0x7fff001fee96 = t299;
    *(uint8_t*)0x7fff001fee95 = t300;
    *(uint8_t*)0x7fff001fee94 = t301;
    *(uint8_t*)0x7fff001fee93 = t302;
    *(uint8_t*)0x7fff001fee92 = t303;
    *(uint8_t*)0x7fff001fee91 = t304;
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
    *(uint8_t*)0x7fff001feecf = t305;
    *(uint8_t*)0x7fff001feece = t306;
    *(uint8_t*)0x7fff001feecd = t307;
    *(uint8_t*)0x7fff001feecc = t308;
    *(uint8_t*)0x7fff001feecb = t309;
    *(uint8_t*)0x7fff001feeca = t310;
    *(uint8_t*)0x7fff001feec9 = t311;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t312;
    *(uint8_t*)0x7fff001fee26 = t313;
    *(uint8_t*)0x7fff001fee25 = t314;
    *(uint8_t*)0x7fff001fee24 = t315;
    *(uint8_t*)0x7fff001fee23 = t316;
    *(uint8_t*)0x7fff001fee22 = t317;
    *(uint8_t*)0x7fff001fee21 = t318;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t319;
    *(uint8_t*)0x7fff001fef2e = t320;
    *(uint8_t*)0x7fff001fef2d = t321;
    *(uint8_t*)0x7fff001fef2c = t322;
    *(uint8_t*)0x7fff001fef2b = t323;
    *(uint8_t*)0x7fff001fef2a = t324;
    *(uint8_t*)0x7fff001fef29 = t325;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t326;
    *(uint8_t*)0x7fff001fef3e = t327;
    *(uint8_t*)0x7fff001fef3d = t328;
    *(uint8_t*)0x7fff001fef3c = t329;
    *(uint8_t*)0x7fff001fef3b = t330;
    *(uint8_t*)0x7fff001fef3a = t331;
    *(uint8_t*)0x7fff001fef39 = t332;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t333;
    *(uint8_t*)0x7fff001fef46 = t334;
    *(uint8_t*)0x7fff001fef45 = t335;
    *(uint8_t*)0x7fff001fef44 = t336;
    *(uint8_t*)0x7fff001fef43 = t337;
    *(uint8_t*)0x7fff001fef42 = t338;
    *(uint8_t*)0x7fff001fef41 = t339;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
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
    *(uint8_t*)0x7fff001fef67 = t340;
    *(uint8_t*)0x7fff001fef66 = t341;
    *(uint8_t*)0x7fff001fef65 = t342;
    *(uint8_t*)0x7fff001fef64 = t343;
    *(uint8_t*)0x7fff001fef63 = t344;
    *(uint8_t*)0x7fff001fef62 = t345;
    *(uint8_t*)0x7fff001fef61 = t346;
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
    *(uint8_t*)0x7fff001fef97 = t347;
    *(uint8_t*)0x7fff001fef96 = t348;
    *(uint8_t*)0x7fff001fef95 = t349;
    *(uint8_t*)0x7fff001fef94 = t350;
    *(uint8_t*)0x7fff001fef93 = t351;
    *(uint8_t*)0x7fff001fef92 = t352;
    *(uint8_t*)0x7fff001fef91 = t353;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t354;
    *(uint8_t*)0x7fff001fef9e = t355;
    *(uint8_t*)0x7fff001fef9d = t356;
    *(uint8_t*)0x7fff001fef9c = t357;
    *(uint8_t*)0x7fff001fef9b = t358;
    *(uint8_t*)0x7fff001fef9a = t359;
    *(uint8_t*)0x7fff001fef99 = t360;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t361;
    *(uint8_t*)0x7fff001fefb6 = t362;
    *(uint8_t*)0x7fff001fefb5 = t363;
    *(uint8_t*)0x7fff001fefb4 = t364;
    *(uint8_t*)0x7fff001fefb3 = t365;
    *(uint8_t*)0x7fff001fefb2 = t366;
    *(uint8_t*)0x7fff001fefb1 = t367;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140429a18: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142326d9c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142326dad: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1405fd673: push rbp
    *(uint8_t*)0x7fff001fee37 = t340;
    *(uint8_t*)0x7fff001fee36 = t341;
    *(uint8_t*)0x7fff001fee35 = t342;
    *(uint8_t*)0x7fff001fee34 = t343;
    *(uint8_t*)0x7fff001fee33 = t344;
    *(uint8_t*)0x7fff001fee32 = t345;
    *(uint8_t*)0x7fff001fee31 = t346;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1405fd689: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x1405fd6a6: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x59;
    *(uint8_t*)0x7fff001fed36 = 0xcb;
    *(uint8_t*)0x7fff001fed35 = 0x66;
    *(uint8_t*)0x7fff001fed34 = 0xd3;
    *(uint8_t*)0x7fff001fed33 = 0xf5;
    *(uint8_t*)0x7fff001fed32 = 0xe1;
    *(uint8_t*)0x7fff001fed31 = 0x7;
    *(uint64_t*)0x7fff001fed30 = v2818;

    // 0x1405fd6b9: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfb9869d30d8bed69;

    // 0x1405fd6c0: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2848;

    // 0x1405fd6d3: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfb9869d30d8bed6a;

    // 0x1405fd6dd: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2878;

    // 0x1405fd6ee: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2895;

    // 0x1405fd713: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v2938;

    // 0x1405fd72a: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x1405fd72e: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0xcf;
    *(uint8_t*)0x7fff001fec7e = 0x64;
    *(uint8_t*)0x7fff001fec7d = 0x97;
    *(uint8_t*)0x7fff001fec7c = 0xea;
    *(uint8_t*)0x7fff001fec7b = 0x56;
    *(uint8_t*)0x7fff001fec7a = 0x52;
    *(uint8_t*)0x7fff001fec79 = 0x34;
    *(uint64_t*)0x7fff001fec78 = v2959;

    // 0x1405fd744: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2999;

    // 0x1405fd74f: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3018;

    // 0x1405fd75e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3037;

    // 0x1405fd7e3: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t368;
    *(uint8_t*)0x7fff001fedee = t369;
    *(uint8_t*)0x7fff001feded = t370;
    *(uint8_t*)0x7fff001fedec = t371;
    *(uint8_t*)0x7fff001fedeb = t372;
    *(uint8_t*)0x7fff001fedea = t373;
    *(uint8_t*)0x7fff001fede9 = t374;
    *(uint64_t*)0x7fff001fede8 = v3176;

    // 0x1405fd810: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405fd817: mov dword ptr [rbp - 0xb0], esi
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = 0x1;
    *(uint32_t*)0x7fff001fed80 = 0x1;

    // 0x1405fd82a: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3112;

    // 0x1405fd84d: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3161;

    // 0x1405fd861: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405fd868: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3341;

    // 0x1405fd8ae: cmp r13, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405fd8c4: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x7f;
    *(uint8_t*)0x7fff001fec84 = 0xff;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x1f;
    *(uint8_t*)0x7fff001fec81 = 0xee;
    *(uint64_t*)0x7fff001fec80 = v2792;

    // 0x1405fd8ce: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x6f;
    *(uint8_t*)0x7fff001fed3e = 0xfc;
    *(uint8_t*)0x7fff001fed3d = 0x6;
    *(uint8_t*)0x7fff001fed3c = 0x1a;
    *(uint8_t*)0x7fff001fed3b = 0xcb;
    *(uint8_t*)0x7fff001fed3a = 0xed;
    *(uint8_t*)0x7fff001fed39 = 0xdd;
    *(uint64_t*)0x7fff001fed38 = v3448;

    // 0x1405fd8d9: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t375;
    *(uint8_t*)0x7fff001fedde = t376;
    *(uint8_t*)0x7fff001feddd = t377;
    *(uint8_t*)0x7fff001feddc = t378;
    *(uint8_t*)0x7fff001feddb = t379;
    *(uint8_t*)0x7fff001fedda = t380;
    *(uint8_t*)0x7fff001fedd9 = t381;
    *(uint64_t*)0x7fff001fedd8 = v3461;

    // 0x1405fd8e1: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t382;
    *(uint8_t*)0x7fff001fedb6 = t383;
    *(uint8_t*)0x7fff001fedb5 = t384;
    *(uint8_t*)0x7fff001fedb4 = t385;
    *(uint8_t*)0x7fff001fedb3 = t386;
    *(uint8_t*)0x7fff001fedb2 = t387;
    *(uint8_t*)0x7fff001fedb1 = t388;
    *(uint64_t*)0x7fff001fedb0 = v3474;

    // 0x1405fd8e9: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3487;

    // 0x1405fd8fb: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3502;

    // 0x1405fd909: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t389;
    *(uint8_t*)0x7fff001fedae = t390;
    *(uint8_t*)0x7fff001fedad = t391;
    *(uint8_t*)0x7fff001fedac = t392;
    *(uint8_t*)0x7fff001fedab = t393;
    *(uint8_t*)0x7fff001fedaa = t394;
    *(uint8_t*)0x7fff001feda9 = t395;
    *(uint64_t*)0x7fff001feda8 = v3515;

    // 0x1405fd917: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t396;
    *(uint8_t*)0x7fff001fed66 = t397;
    *(uint8_t*)0x7fff001fed65 = t398;
    *(uint8_t*)0x7fff001fed64 = t399;
    *(uint8_t*)0x7fff001fed63 = t400;
    *(uint8_t*)0x7fff001fed62 = t401;
    *(uint8_t*)0x7fff001fed61 = t402;
    *(uint64_t*)0x7fff001fed60 = v3528;

    // 0x1405fd925: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t403;
    *(uint8_t*)0x7fff001fecae = t404;
    *(uint8_t*)0x7fff001fecad = t405;
    *(uint8_t*)0x7fff001fecac = t406;
    *(uint8_t*)0x7fff001fecab = t407;
    *(uint8_t*)0x7fff001fecaa = t408;
    *(uint8_t*)0x7fff001feca9 = t409;
    *(uint64_t*)0x7fff001feca8 = v3541;

    // 0x1405fd933: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = t410;
    *(uint8_t*)0x7fff001fecb6 = t411;
    *(uint8_t*)0x7fff001fecb5 = t412;
    *(uint8_t*)0x7fff001fecb4 = t413;
    *(uint8_t*)0x7fff001fecb3 = t414;
    *(uint8_t*)0x7fff001fecb2 = t415;
    *(uint8_t*)0x7fff001fecb1 = t416;
    *(uint64_t*)0x7fff001fecb0 = v3554;

    // 0x1405fd941: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3567;

    // 0x1405fd94f: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3580;

    // 0x1405fd95d: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t417;
    *(uint8_t*)0x7fff001fec8e = t418;
    *(uint8_t*)0x7fff001fec8d = t419;
    *(uint8_t*)0x7fff001fec8c = t420;
    *(uint8_t*)0x7fff001fec8b = t421;
    *(uint8_t*)0x7fff001fec8a = t422;
    *(uint8_t*)0x7fff001fec89 = t423;
    *(uint64_t*)0x7fff001fec88 = v3593;

    // 0x1405fd96b: movups xmmword ptr [rdi + rax], xmm0
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint8_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint128_t*)0x7fff001ff080 = 0x0;

    // 0x1405fd977: mov dword ptr [rbp - 0xac], eax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint32_t*)0x7fff001fed84 = 0x1;

    // 0x1405fd98d: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3640;

    // 0x1405fd9a1: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x6815359885443766;

    // 0x1405fd9ce: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3685;

    // 0x1405fd9e7: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3767;

    // 0x1405fda96: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t424;
    *(uint8_t*)0x7fff001fedf6 = t425;
    *(uint8_t*)0x7fff001fedf5 = t426;
    *(uint8_t*)0x7fff001fedf4 = t427;
    *(uint8_t*)0x7fff001fedf3 = t428;
    *(uint8_t*)0x7fff001fedf2 = t429;
    *(uint8_t*)0x7fff001fedf1 = t430;
    *(uint64_t*)0x7fff001fedf0 = v3500;

    // 0x1405fdadd: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t431;
    *(uint8_t*)0x7fff001fede6 = t432;
    *(uint8_t*)0x7fff001fede5 = t433;
    *(uint8_t*)0x7fff001fede4 = t434;
    *(uint8_t*)0x7fff001fede3 = t435;
    *(uint8_t*)0x7fff001fede2 = t436;
    *(uint8_t*)0x7fff001fede1 = t437;
    *(uint64_t*)0x7fff001fede0 = v3968;

    // 0x1405fdb25: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4135;

    // 0x1405fdb7c: and r9d, esi
    *(bytes<0>*)<sym> = t438;

    // 0x1405fdb9d: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t439;
    *(uint8_t*)0x7fff001fed5e = t440;
    *(uint8_t*)0x7fff001fed5d = t441;
    *(uint8_t*)0x7fff001fed5c = t442;
    *(uint8_t*)0x7fff001fed5b = t443;
    *(uint8_t*)0x7fff001fed5a = t444;
    *(uint8_t*)0x7fff001fed59 = t445;
    *(uint64_t*)0x7fff001fed58 = v4241;

    // 0x1405fdc21: movzx ecx, word ptr [rcx + r14]
    *(bytes<0>*)<sym> = t446;
    *(bytes<0>*)<sym> = t447;

    // 0x1405fdc26: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t448;
    *(uint8_t*)0x7fff001fedbe = t449;
    *(uint8_t*)0x7fff001fedbd = t450;
    *(uint8_t*)0x7fff001fedbc = t451;
    *(uint8_t*)0x7fff001fedbb = t452;
    *(uint8_t*)0x7fff001fedba = t453;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4433;

    // 0x1405fdc89: mov ecx, r13d
    *(bytes<0>*)<sym> = t454;

    // 0x1405fdc8c: and ecx, 0x3c6a682a
    *(bytes<0>*)<sym> = t455;

    // 0x1405fdc92: add ecx, ecx
    *(bytes<0>*)<sym> = t456;

    // 0x1405fdc94: mov edx, r13d
    *(bytes<0>*)<sym> = t454;

    // 0x1405fdcc1: cmp rcx, rdx
    *(bytes<0>*)<sym> = t457;

    // 0x1405fdcc8: cmp rdx, rax
    *(bytes<0>*)<sym> = t458;

    // 0x1405fdccb: sbb esi, 0
    *(bytes<0>*)<sym> = t459;

    // 0x1405fdce2: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t460;
    *(uint8_t*)0x7fff001fed6e = t461;
    *(uint8_t*)0x7fff001fed6d = t462;
    *(uint8_t*)0x7fff001fed6c = t463;
    *(uint8_t*)0x7fff001fed6b = t464;
    *(uint8_t*)0x7fff001fed6a = t465;
    *(uint8_t*)0x7fff001fed69 = t466;
    *(uint64_t*)0x7fff001fed68 = v4673;

    // 0x1405fdd54: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xb;
    *(uint8_t*)0x7fff001fece6 = 0xd2;
    *(uint8_t*)0x7fff001fece5 = 0x7b;
    *(uint8_t*)0x7fff001fece4 = 0xac;
    *(uint8_t*)0x7fff001fece3 = 0xbc;
    *(uint8_t*)0x7fff001fece2 = 0xb4;
    *(uint8_t*)0x7fff001fece1 = 0xc1;
    *(uint64_t*)0x7fff001fece0 = v4811;

    // 0x1405fdda3: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x1b;
    *(uint8_t*)0x7fff001fece9 = 0x97;
    *(uint64_t*)0x7fff001fece8 = v4890;

    // 0x1405fde84: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = 0x52;
    *(uint8_t*)0x7fff001fecc6 = 0xb;
    *(uint8_t*)0x7fff001fecc5 = 0x7c;
    *(uint8_t*)0x7fff001fecc4 = 0x3a;
    *(uint8_t*)0x7fff001fecc3 = 0xd1;
    *(uint8_t*)0x7fff001fecc2 = 0x84;
    *(uint8_t*)0x7fff001fecc1 = 0x8b;
    *(uint64_t*)0x7fff001fecc0 = v5147;

    // 0x1405fdedb: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xde0d217787c667b7;

    // 0x1405fdee9: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5263;

    // 0x1405fdf51: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5389;

    // 0x1405fdf75: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x70314daf5f7a7b0e;

    // 0x1405fdf7b: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1405fdfc2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x81cfe756119b0515;

    // 0x1405fdfc8: mov dword ptr [rbp - 0xa4], eax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x1405fe007: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x8d8cce7176cc6923;

    // 0x1405fe012: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1405fe01d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5633;

    // 0x1405fe050: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0xc1;
    *(uint8_t*)0x7fff001fecd6 = 0xfd;
    *(uint8_t*)0x7fff001fecd5 = 0x8a;
    *(uint8_t*)0x7fff001fecd4 = 0x4b;
    *(uint8_t*)0x7fff001fecd3 = 0xe1;
    *(uint8_t*)0x7fff001fecd2 = 0x3;
    *(uint8_t*)0x7fff001fecd1 = 0x7e;
    *(uint64_t*)0x7fff001fecd0 = v5702;

    // 0x1405fe09e: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x78;
    *(uint8_t*)0x7fff001fecde = 0x7a;
    *(uint8_t*)0x7fff001fecdd = 0x87;
    *(uint8_t*)0x7fff001fecdc = 0xc0;
    *(uint8_t*)0x7fff001fecdb = 0x34;
    *(uint8_t*)0x7fff001fecda = 0x6d;
    *(uint8_t*)0x7fff001fecd9 = 0x4e;
    *(uint64_t*)0x7fff001fecd8 = v5799;

    // 0x1405fe0c5: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5851;

    // 0x1405fe0e9: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5902;

    // 0x1405fe10f: cmp r9, rcx
    *(bytes<0>*)<sym> = t467;

    // 0x1405fe181: cmp r9, rcx
    *(bytes<0>*)<sym> = t468;

    // 0x1405fe187: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t469;
    *(uint8_t*)0x7fff001fee2d = t469;

    // 0x1405fe1c3: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001fed17 = t470;
    *(uint8_t*)0x7fff001fed16 = t471;
    *(uint8_t*)0x7fff001fed15 = t472;
    *(uint8_t*)0x7fff001fed14 = t473;
    *(uint8_t*)0x7fff001fed13 = t474;
    *(uint8_t*)0x7fff001fed12 = t475;
    *(uint8_t*)0x7fff001fed11 = t476;
    *(uint64_t*)0x7fff001fed10 = v6128;

    // 0x1405fe1db: cmp r11, rax
    *(bytes<0>*)<sym> = t477;

    // 0x1405fe1e2: mov byte ptr [rbp - 4], r11b
    *(uint8_t*)0x7fff001fee2c = t478;
    *(uint8_t*)0x7fff001fee2c = t478;

    // 0x1405fe215: mov r9d, r11d
    *(bytes<0>*)<sym> = t479;

    // 0x1405fe225: cmp r10, rax
    *(bytes<0>*)<sym> = t480;

    // 0x1405fe22b: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = t481;
    *(uint8_t*)0x7fff001fee2e = t481;

    // 0x1405fe29d: movzx ecx, r9b
    *(bytes<0>*)<sym> = t482;
    *(bytes<0>*)<sym> = t483;

    // 0x1405fe2a5: mov dword ptr [rbp - 0x9c], edx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1405fe2ad: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6401;

    // 0x1405fe2c2: cmp r14, rcx
    *(bytes<0>*)<sym> = t484;

    // 0x1405fe2c9: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = t485;
    *(uint8_t*)0x7fff001fee2f = t485;

    // 0x1405fe308: cmp r10, rcx
    *(bytes<0>*)<sym> = t486;

    // 0x1405fe30e: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = t487;
    *(uint32_t*)0x7fff001fed98 = t488;

    // 0x1405fe343: mov r8d, edx
    *(bytes<0>*)<sym> = t488;

    // 0x1405fe355: cmp r11, rcx
    *(bytes<0>*)<sym> = t489;

    // 0x1405fe35b: mov edi, edx
    *(bytes<0>*)<sym> = t490;

    // 0x1405fe35d: mov dword ptr [rbp - 0x94], edx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = t491;
    *(uint32_t*)0x7fff001fed9c = t490;

    // 0x1405fe393: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t492;
    *(uint8_t*)0x7fff001fecf6 = t493;
    *(uint8_t*)0x7fff001fecf5 = t494;
    *(uint8_t*)0x7fff001fecf4 = t495;
    *(uint8_t*)0x7fff001fecf3 = t496;
    *(uint8_t*)0x7fff001fecf2 = t497;
    *(uint8_t*)0x7fff001fecf1 = t498;
    *(uint64_t*)0x7fff001fecf0 = v6678;

    // 0x1405fe3c0: movzx ebx, r8b
    *(bytes<0>*)<sym> = t499;
    *(bytes<0>*)<sym> = t500;

    // 0x1405fe3c4: and ebx, edi
    *(bytes<0>*)<sym> = t501;

    // 0x1405fe3c6: or ebx, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t502;

    // 0x1405fe3d6: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x6f;
    *(uint8_t*)0x7fff001fecfe = 0xfc;
    *(uint8_t*)0x7fff001fecfd = 0x6;
    *(uint8_t*)0x7fff001fecfc = 0x1a;
    *(uint8_t*)0x7fff001fecfb = 0xcb;
    *(uint8_t*)0x7fff001fecfa = 0xed;
    *(uint8_t*)0x7fff001fecf9 = 0xdd;
    *(uint64_t*)0x7fff001fecf8 = v6787;

    // 0x1405fe44e: and r11d, 0x13e3fcd
    *(bytes<0>*)<sym> = t503;

    // 0x1405fe455: cmp r9, r10
    *(bytes<0>*)<sym> = t504;

    // 0x1405fe458: adc esi, 0
    *(bytes<0>*)<sym> = t505;

    // 0x1405fe45e: cmp r9, r8
    *(bytes<0>*)<sym> = t506;

    // 0x1405fe461: sbb esi, r11d
    *(bytes<0>*)<sym> = t507;

    // 0x1405fe464: add esi, 0x9f1fe6
    *(bytes<0>*)<sym> = t508;

    // 0x1405fe4c4: cmp rcx, r8
    *(bytes<0>*)<sym> = t509;

    // 0x1405fe4cb: cmp r11, 1
    *(bytes<0>*)<sym> = t510;

    // 0x1405fe4cf: adc esi, -1
    *(bytes<0>*)<sym> = t511;

    // 0x1405fe518: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7206;

    // 0x1405fe526: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = t512;
    *(uint8_t*)0x7fff001fed0e = t513;
    *(uint8_t*)0x7fff001fed0d = t514;
    *(uint8_t*)0x7fff001fed0c = t515;
    *(uint8_t*)0x7fff001fed0b = t516;
    *(uint8_t*)0x7fff001fed0a = t517;
    *(uint8_t*)0x7fff001fed09 = t518;
    *(uint64_t*)0x7fff001fed08 = v7228;

    // 0x1405fe57a: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6776;

    // 0x1405fe584: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7348;

    // 0x1405fe592: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
    *(uint64_t*)0x7fff001fedb0 = v7406;

    // 0x1405fe5a7: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0xff;
    *(uint8_t*)0x7fff001fedde = 0xff;
    *(uint8_t*)0x7fff001feddd = 0x80;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0xff;
    *(uint8_t*)0x7fff001fedda = 0xe0;
    *(uint8_t*)0x7fff001fedd9 = 0xf;
    *(uint64_t*)0x7fff001fedd8 = v7427;

    // 0x1405fe5f0: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v7552;

    // 0x1405fe621: mov ecx, edi
    *(bytes<0>*)<sym> = t519;

    // 0x1405fe641: cmp rcx, r9
    *(bytes<0>*)<sym> = t520;

    // 0x1405fe647: cmp r9, r11
    *(bytes<0>*)<sym> = t521;

    // 0x1405fe64a: sbb ebx, 0
    *(bytes<0>*)<sym> = t522;

    // 0x1405fe665: mov qword ptr [rcx + r9], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x97;
    *(uint64_t*)0x7fff001ff008 = v7697;

    // 0x1405fe698: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7778;

    // 0x1405fe73b: cmp rdi, r13
    *(bytes<0>*)<sym> = t523;

    // 0x1405fe73e: adc esi, 0
    *(bytes<0>*)<sym> = t524;

    // 0x1405fe741: cmp r10, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1405fe745: adc esi, -1
    *(bytes<0>*)<sym> = t525;

    // 0x1405fe817: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t526;
    *(uint8_t*)0x7fff001fedf6 = t527;
    *(uint8_t*)0x7fff001fedf5 = t528;
    *(uint8_t*)0x7fff001fedf4 = t529;
    *(uint8_t*)0x7fff001fedf3 = t530;
    *(uint8_t*)0x7fff001fedf2 = t531;
    *(uint8_t*)0x7fff001fedf1 = t532;
    *(uint64_t*)0x7fff001fedf0 = v8269;

    // 0x1405fe8a7: mov eax, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t490;

    // 0x1405fe8b0: movzx eax, al
    *(bytes<0>*)<sym> = t533;
    *(bytes<0>*)<sym> = t534;

    // 0x1405fe8b3: mov edi, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t488;

    // 0x1405fe8b9: and edi, eax
    *(bytes<0>*)<sym> = t535;

    // 0x1405fe8bb: or edi, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t536;

    // 0x1405fe8ce: movzx edi, al
    *(bytes<0>*)<sym> = t537;
    *(bytes<0>*)<sym> = t538;

    // 0x1405fe987: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t539;
    *(uint8_t*)0x7fff001fedee = t540;
    *(uint8_t*)0x7fff001feded = t541;
    *(uint8_t*)0x7fff001fedec = t542;
    *(uint8_t*)0x7fff001fedeb = t543;
    *(uint8_t*)0x7fff001fedea = t544;
    *(uint8_t*)0x7fff001fede9 = t545;
    *(uint64_t*)0x7fff001fede8 = v8686;

    // 0x1405fe98d: cmp r8, rcx
    *(bytes<0>*)<sym> = t546;

    // 0x1405fe9a9: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0xfc;
    *(uint8_t*)0x7fff001fee16 = 0x91;
    *(uint8_t*)0x7fff001fee15 = 0xe2;
    *(uint8_t*)0x7fff001fee14 = 0x13;
    *(uint8_t*)0x7fff001fee13 = 0xd9;
    *(uint8_t*)0x7fff001fee12 = 0x4;
    *(uint8_t*)0x7fff001fee11 = 0xd1;
    *(uint64_t*)0x7fff001fee10 = v8723;

    // 0x1405fe9b4: mov qword ptr [rcx], r10
    *(uint8_t*)0x7fff001fee47 = 0xfc;
    *(uint8_t*)0x7fff001fee46 = 0x91;
    *(uint8_t*)0x7fff001fee45 = 0xe2;
    *(uint8_t*)0x7fff001fee44 = 0x13;
    *(uint8_t*)0x7fff001fee43 = 0xd9;
    *(uint8_t*)0x7fff001fee42 = 0x4;
    *(uint8_t*)0x7fff001fee41 = 0xd1;
    *(uint64_t*)0x7fff001fee40 = v8723;

    // 0x1405fe9be: mov qword ptr [rcx + 8], r10
    *(uint8_t*)0x7fff001fee4f = t547;
    *(uint8_t*)0x7fff001fee4e = t548;
    *(uint8_t*)0x7fff001fee4d = t549;
    *(uint8_t*)0x7fff001fee4c = t550;
    *(uint8_t*)0x7fff001fee4b = t551;
    *(uint8_t*)0x7fff001fee4a = t552;
    *(uint8_t*)0x7fff001fee49 = t553;
    *(uint64_t*)0x7fff001fee48 = v8749;

    // 0x1405fe9c6: mov qword ptr [rcx + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v8762;

    // 0x1405fe9ce: mov qword ptr [rcx + 0x88], r10
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x7f;
    *(uint8_t*)0x7fff001feecc = 0xff;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x1f;
    *(uint8_t*)0x7fff001feec9 = 0xf0;
    *(uint64_t*)0x7fff001feec8 = v8775;

    // 0x1405fe9dc: mov qword ptr [rcx + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8788;

    // 0x1405fe9e3: mov qword ptr [rcx + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7944;

    // 0x1405fe9ea: mov qword ptr [rcx + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = t554;
    *(uint8_t*)0x7fff001fef3e = t555;
    *(uint8_t*)0x7fff001fef3d = t556;
    *(uint8_t*)0x7fff001fef3c = t557;
    *(uint8_t*)0x7fff001fef3b = t558;
    *(uint8_t*)0x7fff001fef3a = t559;
    *(uint8_t*)0x7fff001fef39 = t560;
    *(uint64_t*)0x7fff001fef38 = v8308;

    // 0x1405fe9f5: mov qword ptr [rcx + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t561;
    *(uint8_t*)0x7fff001fef66 = t562;
    *(uint8_t*)0x7fff001fef65 = t563;
    *(uint8_t*)0x7fff001fef64 = t564;
    *(uint8_t*)0x7fff001fef63 = t565;
    *(uint8_t*)0x7fff001fef62 = t566;
    *(uint8_t*)0x7fff001fef61 = t567;
    *(uint64_t*)0x7fff001fef60 = v8823;

    // 0x1405fe9fc: mov qword ptr [rcx + 0x158], r13
    *(uint8_t*)0x7fff001fef9f = t568;
    *(uint8_t*)0x7fff001fef9e = t569;
    *(uint8_t*)0x7fff001fef9d = t570;
    *(uint8_t*)0x7fff001fef9c = t571;
    *(uint8_t*)0x7fff001fef9b = t572;
    *(uint8_t*)0x7fff001fef9a = t573;
    *(uint8_t*)0x7fff001fef99 = t574;
    *(uint64_t*)0x7fff001fef98 = v8300;

    // 0x1405fea03: mov qword ptr [rcx + 0x160], r12
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8548;

    // 0x1405fea0a: mov qword ptr [rcx + 0x168], r15
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8556;

    // 0x1405fea24: cmp rdi, 0x70
    *(bytes<0>*)<sym> = t575;

    // 0x1405fea28: adc eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t576;

    // 0x1405fea76: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v9009;

    // 0x1405feb37: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9214;

    // 0x14039e7f2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xe7;
    *(uint64_t*)0x7fff001fee38 = 0x14039e7f7;

    // 0x14039e7ff: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xe8;
    *(uint64_t*)0x7fff001feff8 = 0x14039e803;

    // 0x1401b97b4: push r15
    *(uint8_t*)0x7fff001feff7 = t577;
    *(uint8_t*)0x7fff001feff6 = t578;
    *(uint8_t*)0x7fff001feff5 = t579;
    *(uint8_t*)0x7fff001feff4 = t580;
    *(uint8_t*)0x7fff001feff3 = t581;
    *(uint8_t*)0x7fff001feff2 = t582;
    *(uint8_t*)0x7fff001feff1 = t583;
    *(uint64_t*)0x7fff001feff0 = v9505;

    // 0x1401b97b6: push r14
    *(uint8_t*)0x7fff001fefef = t584;
    *(uint8_t*)0x7fff001fefee = t585;
    *(uint8_t*)0x7fff001fefed = t586;
    *(uint8_t*)0x7fff001fefec = t587;
    *(uint8_t*)0x7fff001fefeb = t588;
    *(uint8_t*)0x7fff001fefea = t589;
    *(uint8_t*)0x7fff001fefe9 = t590;
    *(uint64_t*)0x7fff001fefe8 = v9481;

    // 0x1401b97b8: push r13
    *(uint8_t*)0x7fff001fefe7 = t591;
    *(uint8_t*)0x7fff001fefe6 = t592;
    *(uint8_t*)0x7fff001fefe5 = t593;
    *(uint8_t*)0x7fff001fefe4 = t594;
    *(uint8_t*)0x7fff001fefe3 = t595;
    *(uint8_t*)0x7fff001fefe2 = t596;
    *(uint8_t*)0x7fff001fefe1 = t597;
    *(uint64_t*)0x7fff001fefe0 = v9503;

    // 0x1401b97ba: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9479;

    // 0x1401b97bc: push rsi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x7f;
    *(uint8_t*)0x7fff001fefd4 = 0xff;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x1f;
    *(uint8_t*)0x7fff001fefd1 = 0xf0;
    *(uint64_t*)0x7fff001fefd0 = v9489;

    // 0x1401b97bd: push rdi
    *(uint8_t*)0x7fff001fefcf = t598;
    *(uint8_t*)0x7fff001fefce = t599;
    *(uint8_t*)0x7fff001fefcd = t600;
    *(uint8_t*)0x7fff001fefcc = t601;
    *(uint8_t*)0x7fff001fefcb = t602;
    *(uint8_t*)0x7fff001fefca = t603;
    *(uint8_t*)0x7fff001fefc9 = t604;
    *(uint64_t*)0x7fff001fefc8 = v9521;

    // 0x1401b97be: push rbp
    *(uint8_t*)0x7fff001fefc7 = t605;
    *(uint8_t*)0x7fff001fefc6 = t606;
    *(uint8_t*)0x7fff001fefc5 = t607;
    *(uint8_t*)0x7fff001fefc4 = t608;
    *(uint8_t*)0x7fff001fefc3 = t609;
    *(uint8_t*)0x7fff001fefc2 = t610;
    *(uint8_t*)0x7fff001fefc1 = t611;
    *(uint64_t*)0x7fff001fefc0 = v9511;

    // 0x1401b97bf: push rbx
    *(uint8_t*)0x7fff001fefbf = t612;
    *(uint8_t*)0x7fff001fefbe = t613;
    *(uint8_t*)0x7fff001fefbd = t614;
    *(uint8_t*)0x7fff001fefbc = t615;
    *(uint8_t*)0x7fff001fefbb = t616;
    *(uint8_t*)0x7fff001fefba = t617;
    *(uint8_t*)0x7fff001fefb9 = t618;
    *(uint64_t*)0x7fff001fefb8 = v9519;

    // 0x1401b97f6: mov dword ptr [rsp + 0x28], 0
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint32_t*)0x7fff001fef48 = 0x0;

    // 0x1401b9801: test rdx, rdx
    *(bytes<0>*)<sym> = v9525;

    // 0x1401b9837: imul r8d, esi, 0xb1054a4c
    *(bytes<0>*)<sym> = t619;

    // 0x1401b983e: xor r8d, 0x8be61da8
    *(bytes<0>*)<sym> = t620;

    // 0x1401b9874: call r10
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0x1b;
    *(uint8_t*)0x7fff001fef19 = 0x98;
    *(uint64_t*)0x7fff001fef18 = 0x1401b9877;

    // 0x6300898e4c103a7: add byte ptr [rax], al
    *(uint8_t*)0x400 = 0x0;
```
