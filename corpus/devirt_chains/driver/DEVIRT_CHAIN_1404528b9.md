# Devirtualized pseudocode — chain driver_1404528b9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404528b9` |
| seed | `0x50657ea1166211e4` |
| insns_emulated | `3876` |
| expected_insns | `1201` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a32` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1173 |
| raw mem_writes | 6460 |
| stmts after lifting | 2565 |
| constant-only writes before fold | 1263 |
| constant-only writes after fold  | 1263 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 698 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a34
```

## CSE common sub-expressions

```
    t1 = (v3900 * v3605)
    t2 = zext<?>(v3906)
    t3 = zext<?>(v3909)
    t4 = zext<?>(v3926)
    t5 = zext<?>(v3931)
    t6 = (v3961 >> 0x18)
    t7 = zext<?>(v3970)
    t8 = zext<?>(v3973)
    t9 = concat(0x0, (((~(v4001) & ~(v4005)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v4009)
   t11 = zext<?>(v4018)
   t12 = (v4019 << 0x18)
   t13 = (v3932 | v4023)
   t14 = zext<?>(v4037)
   t15 = (v4065 >> 0x30)
   t16 = zext<?>(v4074)
   t17 = concat(0x0, (((~(v4092) & ~(v4096)) == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, ((v4112 == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v4116)
   t20 = zext<?>(v4124)
   t21 = zext<?>(v4132)
   t22 = (v4133 << 0x30)
   t23 = (v4030 & v4148)
   t24 = (v4150 | v4141)
   t25 = (v4249 - v4157)
   t26 = zext<?>(v4271)
   t27 = zext<?>(v4274)
   t28 = zext<?>(v4282)
   t29 = zext<?>(v4285)
   t30 = (v4293 >> 0x15)
   t31 = zext<?>(v4302)
   t32 = zext<?>(v4305)
   t33 = zext<?>(v4321)
   t34 = (v4322 << 0x15)
   t35 = (v4286 | v4332)
   t36 = zext<?>(v4346)
   t37 = (v4354 >> 0x2a)
   t38 = zext<?>(v4363)
   t39 = zext<?>(v4366)
   t40 = zext<?>(v4382)
   t41 = (v4391 & v4339)
   t42 = zext<?>(v4400)
   t43 = (v4383 << 0x2a)
   t44 = (v4393 | v4408)
   t45 = (v4269 >> 0x3f)
   t46 = concat(extract<63:8>(v4306), (((~(v4431) & ~(v4435)) == 1) ? 0x1 : 0x0))
   t47 = concat(extract<63:8>(v4306), ((((~(v4431) & ~(v4435)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v4422)))
   t48 = ((extract<0:0>((v4415 >> 0x3f)) == 0) ? v4415 : (v4415 & (v4415 - 0x8000000000000000)))
   t49 = (v4467 - v4458)
   t50 = (v4477 + v4469)
   t51 = zext<?>(v4488)
   t52 = (v4489 << 0x3f)
   t53 = (v4479 + v4491)
   t54 = zext<?>(v4522)
   t55 = zext<?>(v4527)
   t56 = concat(0x0, (((~(v4564) & ~(v4568)) == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v4572)
   t58 = zext<?>(v4581)
   t59 = zext<?>(v4590)
   t60 = (v4582 << 0x18)
   t61 = (v4528 | v4600)
   t62 = zext<?>(v4621)
   t63 = concat(0x0, (((~(v4639) & ~(v4643)) == 1) ? 0x1 : 0x0))
   t64 = concat(0x0, ((v4659 == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v4663)
   t66 = zext<?>(v4671)
   t67 = zext<?>(v4679)
   t68 = (v4607 & v4688)
   t69 = (v4680 << 0x30)
   t70 = (v4690 | v4697)
   t71 = zext<?>(v4711)
   t72 = zext<?>(v4769)
   t73 = zext<?>(v4777)
   t74 = (v4785 - v4704)
   t75 = zext<?>(v4819)
   t76 = concat(extract<63:16>(v4820), (extract<15:0>(v4819) + zext<?>(v4852)))
   t77 = zext<?>(v4866)
   t78 = zext<?>(v4875)
   t79 = zext<?>(v4883)
   t80 = (v4945 * v3605)
   t81 = (v4953 ^ v4951)
   t82 = (v4955 * v4951)
   t83 = (v4966 >> 0x3c)
   t84 = (v4992 >> 0x20)
   t85 = zext<?>(v5003)
   t86 = (v4996 >> (zext<64>(extract<7:0>(v4968)) & 0x3f))
   t87 = (v5006 ^ v4962)
   t88 = (v5013 * v4951)
   t89 = (v5026 ^ v5024)
   t90 = (v5028 * v5024)
   t91 = (v5039 >> 0x3c)
   t92 = (v5048 >> 0x20)
   t93 = zext<?>(v5059)
   t94 = (v5052 >> (zext<64>(extract<7:0>(v5041)) & 0x3f))
   t95 = (v5062 ^ v5035)
   t96 = (v5069 * v5024)
   t97 = (v5020 ^ v5076)
   t98 = (v5087 ^ v5080)
   t99 = (v5109 ^ v5107)
  t100 = (v5122 * v5107)
  t101 = (v5133 >> 0x3c)
  t102 = (v5142 >> 0x20)
  t103 = zext<?>(v5155)
  t104 = (v5148 >> (zext<64>(extract<7:0>(v5135)) & 0x3f))
  t105 = (v5158 ^ v5129)
  t106 = (v5165 * v5107)
  t107 = (v5172 ^ v5076)
  t108 = (v5194 ^ v5187)
  t109 = (v5196 | v5089)
  t110 = concat(0x0, ((v5226 == 1) ? 0x1 : 0x0))
  t111 = (v4947 ^ v5230)
  t112 = (v5232 * v5230)
  t113 = (v5243 >> 0x3c)
  t114 = (v5252 >> 0x20)
  t115 = zext<?>(v5265)
  t116 = (v5258 >> (zext<64>(extract<7:0>(v5245)) & 0x3f))
  t117 = (v5268 ^ v5239)
  t118 = (v5284 * v5230)
  t119 = (v5291 ^ v5076)
  t120 = (v5302 ^ v5295)
  t121 = concat(0x0, ((v5309 == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v5326)
  t123 = (v4935 * v5334)
  t124 = (v5383 - v5367)
  t125 = (v5367 + v5371)
  t126 = (v5439 * v5334)
  t127 = (v5488 - v5496)
  t128 = (v5519 + v5511)
  t129 = (v5371 + v5496)
  t130 = (v5375 - v5496)
  t131 = (v5529 + v5547)
  t132 = (v5537 - v5547)
  t133 = (v5598 * v5605)
  t134 = (v5588 + v5607)
  t135 = (v5625 * v5605)
  t136 = (v5655 ^ v5653)
  t137 = (v5657 * v5653)
  t138 = (v5668 >> 0x3c)
  t139 = (v5677 >> 0x20)
  t140 = zext<?>(v5690)
  t141 = (v5683 >> (zext<64>(extract<7:0>(v5670)) & 0x3f))
  t142 = (v5649 + v5636)
  t143 = (v5693 ^ v5664)
  t144 = (v5719 * v5653)
  t145 = (v5726 ^ v5076)
  t146 = (v5754 ^ v5750)
  t147 = (v5756 * v5750)
  t148 = (v5767 >> 0x3c)
  t149 = (v5776 >> 0x20)
  t150 = zext<?>(v5787)
  t151 = (v5780 >> (zext<64>(extract<7:0>(v5769)) & 0x3f))
  t152 = (v5790 ^ v5763)
  t153 = (v5806 ^ v5804)
  t154 = (v5808 * v5804)
  t155 = (v5819 >> 0x3c)
  t156 = (v5828 >> 0x20)
  t157 = zext<?>(v5839)
  t158 = (v5832 >> (zext<64>(extract<7:0>(v5821)) & 0x3f))
  t159 = (v5797 * v5750)
  t160 = (v5842 ^ v5815)
  t161 = (v5853 * v5804)
  t162 = (v5860 ^ v5849)
  t163 = (v5873 ^ v5871)
  t164 = (v5875 * v5871)
  t165 = (v5886 >> 0x3c)
  t166 = (v5895 >> 0x20)
  t167 = zext<?>(v5906)
  t168 = (v5899 >> (zext<64>(extract<7:0>(v5888)) & 0x3f))
  t169 = (v5916 ^ v5864)
  t170 = (v5909 ^ v5882)
  t171 = (v5925 * v5871)
  t172 = (v5932 ^ v5849)
  t173 = (v5943 ^ v5936)
  t174 = (v5952 + v5737)
  t175 = (v5954 * v5334)
  t176 = (v5945 | v5918)
  t177 = concat(0x0, ((v5978 == 1) ? 0x1 : 0x0))
  t178 = (v5995 ^ v5993)
  t179 = (v5997 * v5993)
  t180 = (v6008 >> 0x3c)
  t181 = (v6017 >> 0x20)
  t182 = zext<?>(v6028)
  t183 = (v6021 >> (zext<64>(extract<7:0>(v6010)) & 0x3f))
  t184 = (v6031 ^ v6004)
  t185 = (v6038 * v5993)
  t186 = (v6045 ^ v5849)
  t187 = (v6056 ^ v6049)
  t188 = concat(0x0, ((v6070 == 1) ? 0x1 : 0x0))
  t189 = (v6089 ^ v6087)
  t190 = (v6091 * v6087)
  t191 = (v6102 >> 0x3c)
  t192 = (v6111 >> 0x20)
  t193 = zext<?>(v6124)
  t194 = (v6117 >> (zext<64>(extract<7:0>(v6104)) & 0x3f))
  t195 = zext<?>(v6134)
  t196 = (v6127 ^ v6113)
  t197 = (v6153 * v6087)
  t198 = (v6160 ^ v5849)
  t199 = (v6171 - v5962)
  t200 = (v6181 + v6173)
  t201 = (v6183 * v6135)
  t202 = (v6191 + v5962)
  t203 = (v6454 - v6195)
  t204 = (v6195 + v6464)
  t205 = (v6470 - v6468)
  t206 = (v6673 - v6195)
  t207 = (v6675 - v6464)
  t208 = (v6699 + v6691)
  t209 = (v6468 + v6713)
  t210 = (v6735 - v6727)
  t211 = (v6818 - v6195)
  t212 = (v6820 - v6464)
  t213 = (v6896 + v6888)
  t214 = (v6944 * v6942)
  t215 = (v6946 + v6935)
  t216 = (v6958 - v6942)
  t217 = (v6960 * v5334)
  t218 = (v6950 - v6968)
  t219 = (v7008 + v6980)
  t220 = (v7018 - v6968)
  t221 = (v7028 - v6942)
  t222 = (v6968 + v6942)
  t223 = (v7010 * v6135)
  t224 = (v7050 - v7082)
  t225 = (v7058 - v7082)
  t226 = (v7066 - v7082)
  t227 = (v7020 - v7082)
  t228 = (v7074 + v7082)
  t229 = (v7094 - v7128)
  t230 = (v7102 - v7128)
  t231 = (v7110 - v7128)
  t232 = (v7118 + v7128)
  t233 = (v7216 + v7208)
  t234 = (v7253 - v7251)
  t235 = (v7298 * v7251)
  t236 = (v7300 - v7294)
  t237 = (v7251 + v7316)
  t238 = -(v7316)
  t239 = (v7381 | v5973)
  t240 = concat(0x0, ((v7388 == 0) ? 0x1 : 0x0))
  t241 = (v7392 | v5089)
  t242 = (v7394 | v5196)
  t243 = concat(0x0, ((v7413 == 0) ? 0x1 : 0x0))
  t244 = zext<?>(v7465)
  t245 = (v7265 | v7466)
  t246 = (v7473 * v7480)
  t247 = (v7486 * v7488)
  t248 = (v7490 + v5632)
  t249 = (v7482 * v7502)
  t250 = (v7508 * v7480)
  t251 = (v7480 * v7488)
  t252 = (v7510 + v7504)
  t253 = (v7514 + v7504)
  t254 = -(v7708)
  t255 = (v7708 + v7718)
  t256 = -(v7722)
  t257 = -(v7788)
  t258 = (v7466 | v7276)
  t259 = zext<?>(v8076)
  t260 = zext<?>(v8090)
  t261 = zext<?>(v8093)
  t262 = zext<?>(v8130)
  t263 = zext<?>(v8138)
  t264 = zext<?>(v8146)
  t265 = (v8164 * v8147)
  t266 = (v8172 * v8170)
  t267 = (v8178 * v8147)
  t268 = (v8156 + v8174)
  t269 = (v8189 * v8197)
  t270 = (v8166 + v8199)
  t271 = (v8185 - v8199)
  t272 = (v8174 - v8199)
  t273 = (v8211 * v8227)
  t274 = (v8233 - v8229)
  t275 = (v8253 * v8255)
  t276 = (v8257 + v8219)
  t277 = (v8219 + v8255)
  t278 = (v8203 + v8229)
  t279 = (v8261 - v8229)
  t280 = (v8269 - v8229)
  t281 = (v8277 + v8249)
  t282 = (v8285 - v8249)
  t283 = (v8293 - v8249)
  t284 = (v8370 + v5730)
  t285 = (v8372 * v8197)
  t286 = (v6164 - v8380)
  t287 = (v8392 + v8384)
  t288 = (v8394 * v8227)
  t289 = (v8402 + v8380)
  t290 = (v8414 - v8406)
  t291 = (v6666 - v8430)
  t292 = (v8440 + v8432)
  t293 = (v8466 - v8406)
  t294 = (v8496 + v8494)
  t295 = (v8512 - v8504)
  t296 = (v8406 + v8494)
  t297 = (v8546 + v8538)
  t298 = (v8610 * v8197)
  t299 = (v8618 * v8612)
  t300 = (v8624 + v8620)
  t301 = (v8626 * v8227)
  t302 = (v8620 - v8634)
  t303 = (v8646 + v8638)
  t304 = (v8638 - v8656)
  t305 = (v8668 + v8660)
  t306 = (v8690 + v8682)
  t307 = (v8712 + v8704)
  t308 = (v8734 + v8726)
  t309 = (v8614 + v3657)
  t310 = (v8748 + v8634)
  t311 = (v8756 + v8656)
  t312 = (v8804 + v8796)
  t313 = (v8806 + v6912)
  t314 = (v8988 * v8986)
  t315 = (v8994 >> 0x20)
  t316 = (v9003 >> 0x3c)
  t317 = (v8996 >> (zext<64>(extract<7:0>(v9005)) & 0x3f))
  t318 = (v9012 ^ v8990)
  t319 = (v9021 * v8986)
  t320 = (v9028 ^ v8982)
  t321 = (v8984 << 0x30)
  t322 = (v9039 | v8878)
  t323 = (v9053 * v9032)
  t324 = -(v9055)
  t325 = (v9071 * v9032)
  t326 = (v9077 ^ v8982)
  t327 = (v9079 ^ v9073)
  t328 = (v9093 * v9032)
  t329 = (v9099 - v9095)
  t330 = extract<63:56>(v2048)
  t331 = extract<55:48>(v2048)
  t332 = extract<47:40>(v2048)
  t333 = extract<39:32>(v2048)
  t334 = extract<31:24>(v2048)
  t335 = extract<23:16>(v2048)
  t336 = extract<15:8>(v2048)
  t337 = extract<63:56>(v2050)
  t338 = extract<55:48>(v2050)
  t339 = extract<47:40>(v2050)
  t340 = extract<39:32>(v2050)
  t341 = extract<31:24>(v2050)
  t342 = extract<23:16>(v2050)
  t343 = extract<15:8>(v2050)
  t344 = extract<63:56>(v2054)
  t345 = extract<55:48>(v2054)
  t346 = extract<47:40>(v2054)
  t347 = extract<39:32>(v2054)
  t348 = extract<31:24>(v2054)
  t349 = extract<23:16>(v2054)
  t350 = extract<15:8>(v2054)
  t351 = extract<63:56>(v2058)
  t352 = extract<55:48>(v2058)
  t353 = extract<47:40>(v2058)
  t354 = extract<39:32>(v2058)
  t355 = extract<31:24>(v2058)
  t356 = extract<23:16>(v2058)
  t357 = extract<15:8>(v2058)
  t358 = extract<63:56>(v2056)
  t359 = extract<55:48>(v2056)
  t360 = extract<47:40>(v2056)
  t361 = extract<39:32>(v2056)
  t362 = extract<31:24>(v2056)
  t363 = extract<23:16>(v2056)
  t364 = extract<15:8>(v2056)
  t365 = extract<63:56>(v2051)
  t366 = extract<55:48>(v2051)
  t367 = extract<47:40>(v2051)
  t368 = extract<39:32>(v2051)
  t369 = extract<31:24>(v2051)
  t370 = extract<23:16>(v2051)
  t371 = extract<15:8>(v2051)
  t372 = extract<63:56>(v2053)
  t373 = extract<55:48>(v2053)
  t374 = extract<47:40>(v2053)
  t375 = extract<39:32>(v2053)
  t376 = extract<31:24>(v2053)
  t377 = extract<23:16>(v2053)
  t378 = extract<15:8>(v2053)
  t379 = extract<63:56>(v2055)
  t380 = extract<55:48>(v2055)
  t381 = extract<47:40>(v2055)
  t382 = extract<39:32>(v2055)
  t383 = extract<31:24>(v2055)
  t384 = extract<23:16>(v2055)
  t385 = extract<15:8>(v2055)
  t386 = extract<63:56>(v2057)
  t387 = extract<55:48>(v2057)
  t388 = extract<47:40>(v2057)
  t389 = extract<39:32>(v2057)
  t390 = extract<31:24>(v2057)
  t391 = extract<23:16>(v2057)
  t392 = extract<15:8>(v2057)
  t393 = extract<63:56>(v2403)
  t394 = extract<55:48>(v2403)
  t395 = extract<47:40>(v2403)
  t396 = extract<39:32>(v2403)
  t397 = extract<31:24>(v2403)
  t398 = extract<23:16>(v2403)
  t399 = extract<15:8>(v2403)
  t400 = extract<63:56>(v2059)
  t401 = extract<55:48>(v2059)
  t402 = extract<47:40>(v2059)
  t403 = extract<39:32>(v2059)
  t404 = extract<31:24>(v2059)
  t405 = extract<23:16>(v2059)
  t406 = extract<15:8>(v2059)
  t407 = extract<63:56>(v2049)
  t408 = extract<55:48>(v2049)
  t409 = extract<47:40>(v2049)
  t410 = extract<39:32>(v2049)
  t411 = extract<31:24>(v2049)
  t412 = extract<23:16>(v2049)
  t413 = extract<15:8>(v2049)
  t414 = extract<63:56>(v3577)
  t415 = extract<55:48>(v3577)
  t416 = extract<47:40>(v3577)
  t417 = extract<39:32>(v3577)
  t418 = extract<31:24>(v3577)
  t419 = extract<23:16>(v3577)
  t420 = extract<15:8>(v3577)
  t421 = extract<63:56>(v3605)
  t422 = extract<55:48>(v3605)
  t423 = extract<47:40>(v3605)
  t424 = extract<39:32>(v3605)
  t425 = extract<31:24>(v3605)
  t426 = extract<23:16>(v3605)
  t427 = extract<15:8>(v3605)
  t428 = extract<63:56>(v3618)
  t429 = extract<55:48>(v3618)
  t430 = extract<47:40>(v3618)
  t431 = extract<39:32>(v3618)
  t432 = extract<31:24>(v3618)
  t433 = extract<23:16>(v3618)
  t434 = extract<15:8>(v3618)
  t435 = extract<63:56>(v3631)
  t436 = extract<55:48>(v3631)
  t437 = extract<47:40>(v3631)
  t438 = extract<39:32>(v3631)
  t439 = extract<31:24>(v3631)
  t440 = extract<23:16>(v3631)
  t441 = extract<15:8>(v3631)
  t442 = extract<63:56>(v3644)
  t443 = extract<55:48>(v3644)
  t444 = extract<47:40>(v3644)
  t445 = extract<39:32>(v3644)
  t446 = extract<31:24>(v3644)
  t447 = extract<23:16>(v3644)
  t448 = extract<15:8>(v3644)
  t449 = extract<63:56>(v3670)
  t450 = extract<55:48>(v3670)
  t451 = extract<47:40>(v3670)
  t452 = extract<39:32>(v3670)
  t453 = extract<31:24>(v3670)
  t454 = extract<23:16>(v3670)
  t455 = extract<15:8>(v3670)
  t456 = extract<63:56>(v3683)
  t457 = extract<55:48>(v3683)
  t458 = extract<47:40>(v3683)
  t459 = extract<39:32>(v3683)
  t460 = extract<31:24>(v3683)
  t461 = extract<23:16>(v3683)
  t462 = extract<15:8>(v3683)
  t463 = extract<63:56>(v3696)
  t464 = extract<55:48>(v3696)
  t465 = extract<47:40>(v3696)
  t466 = extract<39:32>(v3696)
  t467 = extract<31:24>(v3696)
  t468 = extract<23:16>(v3696)
  t469 = extract<15:8>(v3696)
  t470 = extract<63:56>(v3709)
  t471 = extract<55:48>(v3709)
  t472 = extract<47:40>(v3709)
  t473 = extract<39:32>(v3709)
  t474 = extract<31:24>(v3709)
  t475 = extract<23:16>(v3709)
  t476 = extract<15:8>(v3709)
  t477 = extract<31:0>(v3902)
  t478 = (v3906 & 0xfffffc)
  t479 = extract<31:24>(v3909)
  t480 = extract<23:16>(v3909)
  t481 = extract<15:8>(v3909)
  t482 = (v3926 & 0xffffff)
  t483 = extract<31:0>(v3963)
  t484 = (v3970 & 0xffffff)
  t485 = extract<31:24>(v3973)
  t486 = extract<23:16>(v3973)
  t487 = extract<15:8>(v3973)
  t488 = (v3909 - v3931)
  t489 = extract<31:0>(v4007)
  t490 = extract<31:0>((v4010 + v3963))
  t491 = (v4018 & 0xffffff)
  t492 = extract<31:0>(v4067)
  t493 = (v3973 - v4037)
  t494 = (v4009 & 0xffffff)
  t495 = (extract<31:0>(v4114) & extract<31:0>(v4007))
  t496 = (v4116 | extract<31:0>(v4098))
  t497 = (v4124 + v4074)
  t498 = extract<31:0>(v4269)
  t499 = (v4271 & 0x1fffff)
  t500 = extract<31:0>((0x10 + v4269))
  t501 = (v4282 & 0x1fffff)
  t502 = extract<31:0>(v4295)
  t503 = (v4302 & 0x1fffff)
  t504 = (v4285 - v4274)
  t505 = (extract<31:0>(v4295) + zext<?>(v4315))
  t506 = (v4321 & 0x1fffff)
  t507 = extract<31:0>(v4356)
  t508 = (v4363 & 0x1fffff)
  t509 = (v4346 - v4305)
  t510 = (extract<31:0>(v4356) + zext<?>(v4376))
  t511 = (0x1fffff & v4382)
  t512 = (v4366 - v4400)
  t513 = ((((~(v4431) & ~(v4435)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v4422))
  t514 = zext<?>(v4487)
  t515 = (v4522 & 0xffffff)
  t516 = (v3909 - v4527)
  t517 = extract<31:0>(v4570)
  t518 = (extract<31:0>(v3963) + v4572)
  t519 = (0xffffff & v4581)
  t520 = (v3973 - v4590)
  t521 = (v4572 & 0xffffff)
  t522 = (extract<31:0>(v4661) & extract<31:0>(v4570))
  t523 = (v4663 | extract<31:0>(v4645))
  t524 = (v4671 + v4621)
  t525 = (extract<31:0>(v3709) * 0xc88a6f23)
  t526 = extract<63:56>(v4712)
  t527 = extract<55:48>(v4712)
  t528 = extract<47:40>(v4712)
  t529 = extract<39:32>(v4712)
  t530 = extract<31:24>(v4711)
  t531 = extract<23:16>(v4711)
  t532 = extract<15:8>(v4711)
  t533 = (v4711 & 0xfffff)
  t534 = extract<63:56>(v4795)
  t535 = extract<55:48>(v4795)
  t536 = extract<47:40>(v4795)
  t537 = extract<39:32>(v4795)
  t538 = extract<31:24>(v4795)
  t539 = extract<23:16>(v4795)
  t540 = extract<15:8>(v4795)
  t541 = (v4711 >> 0x14)
  t542 = extract<31:0>(v4858)
  t543 = (v4866 << 0x14)
  t544 = (v4875 | v4777)
  t545 = extract<31:0>(v4968)
  t546 = extract<31:0>(v5041)
  t547 = extract<63:56>(v5089)
  t548 = extract<55:48>(v5089)
  t549 = extract<47:40>(v5089)
  t550 = extract<39:32>(v5089)
  t551 = extract<31:24>(v5089)
  t552 = extract<23:16>(v5089)
  t553 = extract<15:8>(v5089)
  t554 = extract<63:56>(v4947)
  t555 = extract<55:48>(v4947)
  t556 = extract<47:40>(v4947)
  t557 = extract<39:32>(v4947)
  t558 = extract<31:24>(v4947)
  t559 = extract<23:16>(v4947)
  t560 = extract<15:8>(v4947)
  t561 = extract<31:0>(v5135)
  t562 = extract<63:56>(v5076)
  t563 = extract<55:48>(v5076)
  t564 = extract<47:40>(v5076)
  t565 = extract<39:32>(v5076)
  t566 = extract<31:24>(v5076)
  t567 = extract<23:16>(v5076)
  t568 = extract<15:8>(v5076)
  t569 = extract<63:56>(v5196)
  t570 = extract<55:48>(v5196)
  t571 = extract<47:40>(v5196)
  t572 = extract<39:32>(v5196)
  t573 = extract<31:24>(v5196)
  t574 = extract<23:16>(v5196)
  t575 = extract<15:8>(v5196)
  t576 = extract<31:0>(v5245)
  t577 = extract<31:24>(v4883)
  t578 = extract<23:16>(v4883)
  t579 = extract<15:8>(v4883)
  t580 = extract<63:56>(v5304)
  t581 = extract<55:48>(v5304)
  t582 = extract<47:40>(v5304)
  t583 = extract<39:32>(v5304)
  t584 = extract<31:24>(v5304)
  t585 = extract<23:16>(v5304)
  t586 = extract<15:8>(v5304)
  t587 = (extract<31:0>(v5324) & extract<31:0>(v5228))
  t588 = extract<63:56>(v5334)
  t589 = extract<55:48>(v5334)
  t590 = extract<47:40>(v5334)
  t591 = extract<39:32>(v5334)
  t592 = extract<31:24>(v5326)
  t593 = extract<23:16>(v5326)
  t594 = extract<15:8>(v5326)
  t595 = extract<63:56>(v5632)
  t596 = extract<55:48>(v5632)
  t597 = extract<47:40>(v5632)
  t598 = extract<39:32>(v5632)
  t599 = extract<31:24>(v5632)
  t600 = extract<23:16>(v5632)
  t601 = extract<15:8>(v5632)
  t602 = extract<31:0>(v5670)
  t603 = extract<63:56>(v5700)
  t604 = extract<55:48>(v5700)
  t605 = extract<47:40>(v5700)
  t606 = extract<39:32>(v5700)
  t607 = extract<31:24>(v5700)
  t608 = extract<23:16>(v5700)
  t609 = extract<15:8>(v5700)
  t610 = extract<63:56>(v5730)
  t611 = extract<55:48>(v5730)
  t612 = extract<47:40>(v5730)
  t613 = extract<39:32>(v5730)
  t614 = extract<31:24>(v5730)
  t615 = extract<23:16>(v5730)
  t616 = extract<15:8>(v5730)
  t617 = extract<31:0>(v5769)
  t618 = extract<31:0>(v5821)
  t619 = extract<31:0>(v5888)
  t620 = extract<63:56>(v5973)
  t621 = extract<55:48>(v5973)
  t622 = extract<47:40>(v5973)
  t623 = extract<39:32>(v5973)
  t624 = extract<31:24>(v5973)
  t625 = extract<23:16>(v5973)
  t626 = extract<15:8>(v5973)
  t627 = extract<31:0>(v6010)
  t628 = extract<63:56>(v6065)
  t629 = extract<55:48>(v6065)
  t630 = extract<47:40>(v6065)
  t631 = extract<39:32>(v6065)
  t632 = extract<31:24>(v6065)
  t633 = extract<23:16>(v6065)
  t634 = extract<15:8>(v6065)
  t635 = extract<31:0>(v6104)
  t636 = (extract<31:0>(v6085) & extract<31:0>(v5991))
  t637 = extract<63:56>(v6135)
  t638 = extract<55:48>(v6135)
  t639 = extract<47:40>(v6135)
  t640 = extract<39:32>(v6135)
  t641 = extract<31:24>(v6134)
  t642 = extract<23:16>(v6134)
  t643 = extract<15:8>(v6134)
  t644 = extract<63:56>(v6912)
  t645 = extract<55:48>(v6912)
  t646 = extract<47:40>(v6912)
  t647 = extract<39:32>(v6912)
  t648 = extract<31:24>(v6912)
  t649 = extract<23:16>(v6912)
  t650 = extract<15:8>(v6912)
  t651 = extract<63:56>(v7417)
  t652 = extract<55:48>(v7417)
  t653 = extract<47:40>(v7417)
  t654 = extract<39:32>(v7417)
  t655 = extract<31:24>(v7417)
  t656 = extract<23:16>(v7417)
  t657 = extract<15:8>(v7417)
  t658 = extract<63:56>(v7243)
  t659 = extract<55:48>(v7243)
  t660 = extract<47:40>(v7243)
  t661 = extract<39:32>(v7243)
  t662 = extract<31:24>(v7243)
  t663 = extract<23:16>(v7243)
  t664 = extract<15:8>(v7243)
  t665 = extract<63:56>(v7344)
  t666 = extract<55:48>(v7344)
  t667 = extract<47:40>(v7344)
  t668 = extract<39:32>(v7344)
  t669 = extract<31:24>(v7344)
  t670 = extract<23:16>(v7344)
  t671 = extract<15:8>(v7344)
  t672 = (extract<31:0>(v7463) & extract<31:0>(v7390))
  t673 = extract<63:56>(v7558)
  t674 = extract<55:48>(v7558)
  t675 = extract<47:40>(v7558)
  t676 = extract<39:32>(v7558)
  t677 = extract<31:24>(v7558)
  t678 = extract<23:16>(v7558)
  t679 = extract<15:8>(v7558)
  t680 = extract<63:56>(v7808)
  t681 = extract<55:48>(v7808)
  t682 = extract<47:40>(v7808)
  t683 = extract<39:32>(v7808)
  t684 = extract<31:24>(v7808)
  t685 = extract<23:16>(v7808)
  t686 = extract<15:8>(v7808)
  t687 = extract<63:56>(v7975)
  t688 = extract<55:48>(v7975)
  t689 = extract<47:40>(v7975)
  t690 = extract<39:32>(v7975)
  t691 = extract<31:24>(v7975)
  t692 = extract<23:16>(v7975)
  t693 = extract<15:8>(v7975)
  t694 = (0x11ad12d * v4711)
  t695 = extract<31:0>((v8083 + v8077))
  t696 = (v8090 + 0x87ad1b04)
  t697 = (v8093 << 0x1)
  t698 = (v8093 >> 0x1f)
  t699 = (v8130 | v8138)
  t700 = extract<63:56>(v8351)
  t701 = extract<55:48>(v8351)
  t702 = extract<47:40>(v8351)
  t703 = extract<39:32>(v8351)
  t704 = extract<31:24>(v8351)
  t705 = extract<23:16>(v8351)
  t706 = extract<15:8>(v8351)
  t707 = extract<63:56>(v8562)
  t708 = extract<55:48>(v8562)
  t709 = extract<47:40>(v8562)
  t710 = extract<39:32>(v8562)
  t711 = extract<31:24>(v8562)
  t712 = extract<23:16>(v8562)
  t713 = extract<15:8>(v8562)
  t714 = extract<63:56>(v8860)
  t715 = extract<55:48>(v8860)
  t716 = extract<47:40>(v8860)
  t717 = extract<39:32>(v8860)
  t718 = extract<31:24>(v8860)
  t719 = extract<23:16>(v8860)
  t720 = extract<15:8>(v8860)
  t721 = extract<63:56>(v8868)
  t722 = extract<55:48>(v8868)
  t723 = extract<47:40>(v8868)
  t724 = extract<39:32>(v8868)
  t725 = extract<31:24>(v8868)
  t726 = extract<23:16>(v8868)
  t727 = extract<15:8>(v8868)
  t728 = extract<63:56>(v8898)
  t729 = extract<55:48>(v8898)
  t730 = extract<47:40>(v8898)
  t731 = extract<39:32>(v8898)
  t732 = extract<31:24>(v8898)
  t733 = extract<23:16>(v8898)
  t734 = extract<15:8>(v8898)
  t735 = extract<7:0>(v9046)
  t736 = (0x2 * extract<7:0>(v9046))
  t737 = (0x3 * extract<7:0>(v9046))
  t738 = (0x4 * extract<7:0>(v9046))
  t739 = (0x5 * extract<7:0>(v9046))
  t740 = (0x6 * extract<7:0>(v9046))
  t741 = (0x7 * extract<7:0>(v9046))
  t742 = (0x8 * extract<7:0>(v9046))
  t743 = (0x9 * extract<7:0>(v9046))
  t744 = (0xa * extract<7:0>(v9046))
  t745 = (0xb * extract<7:0>(v9046))
  t746 = (0xc * extract<7:0>(v9046))
  t747 = (0xd * extract<7:0>(v9046))
  t748 = (0xe * extract<7:0>(v9046))
  t749 = (0xf * extract<7:0>(v9046))
  t750 = (0x10 * extract<7:0>(v9046))
  t751 = (0x11 * extract<7:0>(v9046))
  t752 = (0x12 * extract<7:0>(v9046))
  t753 = (0x13 * extract<7:0>(v9046))
  t754 = (0x14 * extract<7:0>(v9046))
  t755 = (0x15 * extract<7:0>(v9046))
  t756 = (0x16 * extract<7:0>(v9046))
  t757 = (0x17 * extract<7:0>(v9046))
  t758 = (0x18 * extract<7:0>(v9046))
  t759 = (0x19 * extract<7:0>(v9046))
  t760 = (0x1a * extract<7:0>(v9046))
  t761 = (0x1b * extract<7:0>(v9046))
  t762 = (0x1c * extract<7:0>(v9046))
  t763 = (0x1d * extract<7:0>(v9046))
  t764 = (0x1e * extract<7:0>(v9046))
  t765 = (0x1f * extract<7:0>(v9046))
  t766 = (0x20 * extract<7:0>(v9046))
  t767 = (0x21 * extract<7:0>(v9046))
  t768 = (0x22 * extract<7:0>(v9046))
  t769 = (0x23 * extract<7:0>(v9046))
  t770 = (0x24 * extract<7:0>(v9046))
  t771 = (0x25 * extract<7:0>(v9046))
  t772 = (0x26 * extract<7:0>(v9046))
  t773 = (0x27 * extract<7:0>(v9046))
  t774 = (0x28 * extract<7:0>(v9046))
  t775 = (0x29 * extract<7:0>(v9046))
  t776 = (0x2a * extract<7:0>(v9046))
  t777 = (0x2b * extract<7:0>(v9046))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142804d2e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1426d1293: mov rbp, rsp
    rbp = v2770;

    // 0x1426d129d: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1426d12a5: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1426d12b4: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1426d12cc: mov rax, rcx
    rax = v2818;

    // 0x1426d131c: mov r8, rsi
    r8 = v2917;

    // 0x1426d1357: mov rdx, rsi
    rdx = v2990;

    // 0x1426d135a: or rdx, r8
    rdx = v2919;

    // 0x1426d136f: sub rdi, rcx
    rdi = v3044;

    // 0x1426d1379: add r15, rcx
    r15 = v3064;

    // 0x1426d138b: mov r10, rcx
    r10 = v3080;

    // 0x1426d138e: mov rbx, rcx
    rbx = v3080;

    // 0x1426d1398: mov rdx, r10
    rdx = v3095;

    // 0x1426d13aa: mov r9, r10
    r9 = v3095;

    // 0x1426d13b8: add r15, rdi
    r15 = v3072;

    // 0x1426d13c5: mov rdx, rbx
    rdx = v3086;

    // 0x1426d13cf: mov rax, rdx
    rax = v3164;

    // 0x1426d13d6: mov rsi, rdx
    rsi = v3164;

    // 0x1426d13ff: mov r11, rbx
    r11 = v3086;

    // 0x1426d1409: mov r8, rbx
    r8 = v3086;

    // 0x1426d1413: mov rdx, r8
    rdx = v3250;

    // 0x1426d141a: mov r10, r8
    r10 = v3250;

    // 0x1426d1464: mov r8, r11
    r8 = v3228;

    // 0x1426d146e: mov rdx, r8
    rdx = v3354;

    // 0x1426d1475: mov r9, r8
    r9 = v3354;

    // 0x1426d148a: mov r10, qword ptr [rbp - 0x20]
    r10 = v2917;

    // 0x1426d14b2: mov r8, qword ptr [rbp - 0x30]
    r8 = v2807;

    // 0x1426d14c1: or rcx, rdx
    rcx = v3430;

    // 0x1426d14cb: or r14, rcx
    r14 = v2898;

    // 0x1426d14d8: imul rcx, r14
    rcx = v3488;

    // 0x1426d14f3: imul rcx, r14
    rcx = v3504;

    // 0x1426d1535: imul rcx, r14
    rcx = v3561;

    // 0x1426d1546: imul rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1426d1556: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1426d1561: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1426d156d: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1426d1579: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1426d1582: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1426d1591: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1426d15a0: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1426d15af: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1426d15be: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1426d15cd: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1426d1628: mov r11, qword ptr [rbp - 8]
    r11 = v2792;

    // 0x1426d1642: mov r9, qword ptr [rbp - 0x10]
    r9 = v2818;

    // 0x1426d164a: add r8, rdx
    r8 = v3810;

    // 0x1426d164d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2949;

    // 0x1426d1651: imul r8, rdx
    r8 = v3824;

    // 0x1426d1655: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3025;

    // 0x1426d165f: mov rbx, rcx
    rbx = v3848;

    // 0x1426d1679: add rax, rcx
    rax = v3876;

    // 0x1426d1694: imul r15, rsi
    r15 = t1;

    // 0x1426d1698: mov ecx, r15d
    rcx = t2;

    // 0x1426d169b: and ecx, 0xfffffc
    rcx = t3;

    // 0x1426d16a1: mov r11d, ecx
    r11 = t3;

    // 0x1426d16a7: lea r14d, [rax + r15]
    r14 = t4;

    // 0x1426d16b0: and r14d, esi
    r14 = t5;

    // 0x1426d16b3: mov r8, rax
    r8 = v3898;

    // 0x1426d16b6: mov rcx, rax
    rcx = v3898;

    // 0x1426d16c1: mov rbx, r15
    rbx = v3902;

    // 0x1426d16c4: shr rbx, 0x18
    rbx = t6;

    // 0x1426d16c8: mov eax, ebx
    rax = t7;

    // 0x1426d16ca: and eax, esi
    rax = t8;

    // 0x1426d16cc: mov esi, eax
    rsi = t8;

    // 0x1426d16dd: seta r10b
    r10 = t9;

    // 0x1426d16e1: add r8d, r10d
    r8 = t10;

    // 0x1426d16e4: lea eax, [r8 + rbx]
    rax = t11;

    // 0x1426d16e8: mov r11d, eax
    r11 = t11;

    // 0x1426d16eb: shl rax, 0x18
    rax = t12;

    // 0x1426d16ef: or r14, rax
    r14 = t13;

    // 0x1426d16f2: and r11d, r13d
    r11 = t14;

    // 0x1426d16f5: mov rax, rcx
    rax = v3941;

    // 0x1426d1703: mov r12, r15
    r12 = v3902;

    // 0x1426d1706: shr r12, 0x30
    r12 = t15;

    // 0x1426d170a: add eax, r12d
    rax = t16;

    // 0x1426d1713: seta r13b
    r13 = t17;

    // 0x1426d1721: sete r11b
    r11 = t18;

    // 0x1426d1725: and r11d, r10d
    r11 = t19;

    // 0x1426d1728: or r11d, r13d
    r11 = t20;

    // 0x1426d172b: add r11d, eax
    r11 = t21;

    // 0x1426d172e: shl r11, 0x30
    r11 = t22;

    // 0x1426d173c: and r14, rax
    r14 = t23;

    // 0x1426d173f: or r14, r11
    r14 = t24;

    // 0x1426d174c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2807;

    // 0x1426d1794: add r11, r13
    r11 = v4229;

    // 0x1426d179b: sub rdi, r14
    rdi = t25;

    // 0x1426d179e: imul rdi, rdx
    rdi = v4251;

    // 0x1426d17a2: imul r11, rdx
    r11 = v4241;

    // 0x1426d17ac: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3696;

    // 0x1426d17b3: mov ecx, r9d
    rcx = t26;

    // 0x1426d17b6: and ecx, r8d
    rcx = t27;

    // 0x1426d17b9: lea r13d, [r9 + 0x10]
    r13 = t28;

    // 0x1426d17bd: and r13d, r8d
    r13 = t29;

    // 0x1426d17c0: mov rax, r9
    rax = v4269;

    // 0x1426d17c3: shr rax, 0x15
    rax = t30;

    // 0x1426d17c7: mov edx, eax
    rdx = t31;

    // 0x1426d17c9: and edx, r8d
    rdx = t32;

    // 0x1426d17cf: adc eax, 0
    rax = t33;

    // 0x1426d17d2: mov ecx, eax
    rcx = t33;

    // 0x1426d17d4: shl rax, 0x15
    rax = t34;

    // 0x1426d17d8: or r13, rax
    r13 = t35;

    // 0x1426d17db: and ecx, r8d
    rcx = t36;

    // 0x1426d17de: mov rax, r9
    rax = v4269;

    // 0x1426d17e1: shr rax, 0x2a
    rax = t37;

    // 0x1426d17e5: mov esi, eax
    rsi = t38;

    // 0x1426d17e7: and esi, r8d
    rsi = t39;

    // 0x1426d17ec: adc eax, 0
    rax = t40;

    // 0x1426d17f9: and rcx, r13
    rcx = t41;

    // 0x1426d17fc: and r8d, eax
    r8 = t42;

    // 0x1426d17ff: shl rax, 0x2a
    rax = t43;

    // 0x1426d1803: or rcx, rax
    rcx = t44;

    // 0x1426d1806: shr r9, 0x3f
    r9 = t45;

    // 0x1426d1811: seta dl
    rdx = t46;

    // 0x1426d1814: xor dl, r9b
    rdx = t47;

    // 0x1426d1817: mov r13, qword ptr [rbp - 8]
    r13 = v2792;

    // 0x1426d1821: btr rcx, 0x3f
    rcx = t48;

    // 0x1426d1826: sub rcx, r10
    rcx = t49;

    // 0x1426d1833: add rax, rcx
    rax = t50;

    // 0x1426d1836: movzx ecx, dl
    rcx = t51;

    // 0x1426d1839: shl rcx, 0x3f
    rcx = t52;

    // 0x1426d183d: add rax, rcx
    rax = t53;

    // 0x1426d1845: add rax, r10
    rax = v4458;

    // 0x1426d1856: lea r14d, [rax + r15]
    r14 = t54;

    // 0x1426d185f: and r14d, ecx
    r14 = t55;

    // 0x1426d1862: mov r10, rax
    r10 = v4520;

    // 0x1426d1877: seta r8b
    r8 = t56;

    // 0x1426d187b: add r10d, r8d
    r10 = t57;

    // 0x1426d187e: add ebx, r10d
    rbx = t58;

    // 0x1426d1881: and ecx, ebx
    rcx = t59;

    // 0x1426d1883: mov edx, ecx
    rdx = t59;

    // 0x1426d1885: shl rbx, 0x18
    rbx = t60;

    // 0x1426d1889: or r14, rbx
    r14 = t61;

    // 0x1426d1890: add eax, r12d
    rax = t62;

    // 0x1426d1898: seta cl
    rcx = t63;

    // 0x1426d18a4: sete dl
    rdx = t64;

    // 0x1426d18a7: and edx, r8d
    rdx = t65;

    // 0x1426d18aa: or edx, ecx
    rdx = t66;

    // 0x1426d18ac: add edx, eax
    rdx = t67;

    // 0x1426d18b8: and r14, rax
    r14 = t68;

    // 0x1426d18bb: shl rdx, 0x30
    rdx = t69;

    // 0x1426d18bf: or r14, rdx
    r14 = t70;

    // 0x1426d18c2: imul edx, dword ptr [rbp - 0xb8], 0xc88a6f23
    rdx = t71;

    // 0x1426d18d0: lea eax, [rdi + rdx]
    rax = t71;

    // 0x1426d18d3: mov r8, rdx
    r8 = v4712;

    // 0x1426d18da: mov edx, eax
    rdx = t71;

    // 0x1426d18dc: sub eax, ecx
    rax = t71;

    // 0x1426d18de: sub eax, ecx
    rax = t71;

    // 0x1426d18e9: and edx, esi
    rdx = t72;

    // 0x1426d18eb: and eax, esi
    rax = t73;

    // 0x1426d18f1: sub r10, r14
    r10 = t74;

    // 0x1426d18f4: imul r10, qword ptr [rbp - 0x18]
    r10 = v4787;

    // 0x1426d1900: mov r11d, r8d
    r11 = t71;

    // 0x1426d1903: shr r11d, 0x14
    r11 = t75;

    // 0x1426d1912: adc r11w, di
    r11 = t76;

    // 0x1426d1916: sub r11d, ecx
    r11 = t77;

    // 0x1426d1919: shl r11d, 0x14
    r11 = t78;

    // 0x1426d191d: or r11d, eax
    r11 = t79;

    // 0x1426d1920: mov rcx, r13
    rcx = v4448;

    // 0x1426d193b: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2807;

    // 0x1426d1960: imul rdi, qword ptr [rbp - 0x98]
    rdi = t80;

    // 0x1426d1972: mov r9, rdi
    r9 = v4947;

    // 0x1426d1975: xor r9, rdx
    r9 = t81;

    // 0x1426d1978: imul r9, rdx
    r9 = t82;

    // 0x1426d197c: mov rsi, r9
    rsi = v4962;

    // 0x1426d197f: shr rsi, 0x3c
    rsi = t83;

    // 0x1426d198e: mov r8, r9
    r8 = v4962;

    // 0x1426d1994: shr r8, cl
    r8 = t84;

    // 0x1426d1997: mov ecx, esi
    rcx = t85;

    // 0x1426d1999: shr r8, cl
    r8 = t86;

    // 0x1426d199c: xor r8, r9
    r8 = t87;

    // 0x1426d199f: imul r8, rdx
    r8 = t88;

    // 0x1426d19ad: mov r15, rdi
    r15 = v4947;

    // 0x1426d19b0: xor r15, r9
    r15 = t89;

    // 0x1426d19b3: imul r15, r9
    r15 = t90;

    // 0x1426d19b7: mov rsi, r15
    rsi = v5035;

    // 0x1426d19ba: shr rsi, 0x3c
    rsi = t91;

    // 0x1426d19be: mov r10, r15
    r10 = v5035;

    // 0x1426d19c4: shr r10, cl
    r10 = t92;

    // 0x1426d19c7: mov ecx, esi
    rcx = t93;

    // 0x1426d19c9: shr r10, cl
    r10 = t94;

    // 0x1426d19cc: xor r10, r15
    r10 = t95;

    // 0x1426d19cf: imul r10, r9
    r10 = t96;

    // 0x1426d19d3: xor r8, r10
    r8 = t97;

    // 0x1426d19e0: xor rdx, r8
    rdx = t98;

    // 0x1426d19f4: mov r9, rdi
    r9 = v4947;

    // 0x1426d19fb: xor r9, r8
    r9 = t99;

    // 0x1426d19fe: imul r9, r8
    r9 = t100;

    // 0x1426d1a02: mov rsi, r9
    rsi = v5129;

    // 0x1426d1a05: shr rsi, 0x3c
    rsi = t101;

    // 0x1426d1a09: mov r15, r9
    r15 = v5129;

    // 0x1426d1a12: shr r15, cl
    r15 = t102;

    // 0x1426d1a15: mov ecx, esi
    rcx = t103;

    // 0x1426d1a17: shr r15, cl
    r15 = t104;

    // 0x1426d1a1a: xor r15, r9
    r15 = t105;

    // 0x1426d1a1d: imul r15, r8
    r15 = t106;

    // 0x1426d1a25: xor r15, r10
    r15 = t107;

    // 0x1426d1a32: xor rcx, r15
    rcx = t108;

    // 0x1426d1a3f: or rcx, rdx
    rcx = t109;

    // 0x1426d1a42: sete r8b
    r8 = t110;

    // 0x1426d1a50: xor rdi, r9
    rdi = t111;

    // 0x1426d1a53: imul rdi, r9
    rdi = t112;

    // 0x1426d1a57: mov rsi, rdi
    rsi = v5239;

    // 0x1426d1a5a: shr rsi, 0x3c
    rsi = t113;

    // 0x1426d1a5e: mov r12, rdi
    r12 = v5239;

    // 0x1426d1a65: shr r12, cl
    r12 = t114;

    // 0x1426d1a68: mov ecx, esi
    rcx = t115;

    // 0x1426d1a6a: shr r12, cl
    r12 = t116;

    // 0x1426d1a6d: mov rax, qword ptr [rbp - 0x28]
    rax = v4795;

    // 0x1426d1a75: xor r12, rdi
    r12 = t117;

    // 0x1426d1a78: imul r12, r9
    r12 = t118;

    // 0x1426d1a7c: xor r12, r10
    r12 = t119;

    // 0x1426d1a89: xor rcx, r12
    rcx = t120;

    // 0x1426d1a98: sete cl
    rcx = t121;

    // 0x1426d1a9b: and ecx, r8d
    rcx = t122;

    // 0x1426d1a9e: mov r10, rcx
    r10 = v5327;

    // 0x1426d1aab: mov r8, rbx
    r8 = v4916;

    // 0x1426d1abb: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3657;

    // 0x1426d1ac8: imul r13, r10
    r13 = t123;

    // 0x1426d1ada: mov rcx, r14
    rcx = v5375;

    // 0x1426d1add: sub rcx, r13
    rcx = t124;

    // 0x1426d1ae0: add r13, r11
    r13 = t125;

    // 0x1426d1ae3: mov r15, qword ptr [rbp - 0x18]
    r15 = v2949;

    // 0x1426d1ae7: imul rcx, r15
    rcx = v5385;

    // 0x1426d1afc: mov rax, qword ptr [rbp - 8]
    rax = v4895;

    // 0x1426d1b1d: mov r9, qword ptr [rbp - 0x40]
    r9 = v2840;

    // 0x1426d1b39: add rsi, rdi
    rsi = v5476;

    // 0x1426d1b3c: imul rcx, r10
    rcx = t126;

    // 0x1426d1b44: sub rsi, rcx
    rsi = t127;

    // 0x1426d1b51: add rdi, rsi
    rdi = t128;

    // 0x1426d1b54: add r11, rcx
    r11 = t129;

    // 0x1426d1b57: sub r14, rcx
    r14 = t130;

    // 0x1426d1b5a: mov r9, r15
    r9 = v5401;

    // 0x1426d1b5d: imul rdi, r15
    rdi = v5521;

    // 0x1426d1b61: add r11, rdi
    r11 = t131;

    // 0x1426d1b64: sub r14, rdi
    r14 = t132;

    // 0x1426d1b74: mov r15, r8
    r15 = v5338;

    // 0x1426d1b94: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3644;

    // 0x1426d1b9b: imul rcx, rsi
    rcx = t133;

    // 0x1426d1b9f: add rdi, rcx
    rdi = t134;

    // 0x1426d1bb4: imul rcx, rsi
    rcx = t135;

    // 0x1426d1bb8: mov r13, rcx
    r13 = v5632;

    // 0x1426d1bc2: imul rdi, r9
    rdi = v5611;

    // 0x1426d1bd0: mov rax, qword ptr [rbp - 0x50]
    rax = v4947;

    // 0x1426d1bd4: xor rax, r8
    rax = t136;

    // 0x1426d1bd7: imul rax, r8
    rax = t137;

    // 0x1426d1bdb: mov rsi, rax
    rsi = v5664;

    // 0x1426d1bde: shr rsi, 0x3c
    rsi = t138;

    // 0x1426d1be2: mov r9, rax
    r9 = v5664;

    // 0x1426d1be9: shr r9, cl
    r9 = t139;

    // 0x1426d1bec: mov ecx, esi
    rcx = t140;

    // 0x1426d1bee: shr r9, cl
    r9 = t141;

    // 0x1426d1bf1: add rdi, r13
    rdi = t142;

    // 0x1426d1bf8: xor r9, rax
    r9 = t143;

    // 0x1426d1bfb: imul r9, r8
    r9 = t144;

    // 0x1426d1bff: xor r9, qword ptr [rbp - 0x58]
    r9 = t145;

    // 0x1426d1c03: mov r11, r9
    r11 = v5730;

    // 0x1426d1c14: mov r14, qword ptr [rbp - 0x38]
    r14 = v3631;

    // 0x1426d1c18: mov rdi, r14
    rdi = v5752;

    // 0x1426d1c1b: xor rdi, rdx
    rdi = t146;

    // 0x1426d1c1e: imul rdi, rdx
    rdi = t147;

    // 0x1426d1c22: mov rsi, rdi
    rsi = v5763;

    // 0x1426d1c25: shr rsi, 0x3c
    rsi = t148;

    // 0x1426d1c29: mov rax, rdi
    rax = v5763;

    // 0x1426d1c2e: shr rax, cl
    rax = t149;

    // 0x1426d1c31: mov ecx, esi
    rcx = t150;

    // 0x1426d1c33: shr rax, cl
    rax = t151;

    // 0x1426d1c36: xor rax, rdi
    rax = t152;

    // 0x1426d1c43: mov r9, r14
    r9 = v5752;

    // 0x1426d1c46: xor r9, r8
    r9 = t153;

    // 0x1426d1c49: imul r9, r8
    r9 = t154;

    // 0x1426d1c4d: mov rsi, r9
    rsi = v5815;

    // 0x1426d1c50: shr rsi, 0x3c
    rsi = t155;

    // 0x1426d1c54: mov rdi, r9
    rdi = v5815;

    // 0x1426d1c59: shr rdi, cl
    rdi = t156;

    // 0x1426d1c5c: mov ecx, esi
    rcx = t157;

    // 0x1426d1c5e: shr rdi, cl
    rdi = t158;

    // 0x1426d1c61: imul rax, rdx
    rax = t159;

    // 0x1426d1c65: xor rdi, r9
    rdi = t160;

    // 0x1426d1c68: imul rdi, r8
    rdi = t161;

    // 0x1426d1c6c: xor rdi, rax
    rdi = t162;

    // 0x1426d1c79: mov r8, r14
    r8 = v5752;

    // 0x1426d1c7c: xor r8, rdx
    r8 = t163;

    // 0x1426d1c7f: imul r8, rdx
    r8 = t164;

    // 0x1426d1c83: mov rsi, r8
    rsi = v5882;

    // 0x1426d1c86: shr rsi, 0x3c
    rsi = t165;

    // 0x1426d1c8a: mov r9, r8
    r9 = v5882;

    // 0x1426d1c8f: shr r9, cl
    r9 = t166;

    // 0x1426d1c92: mov ecx, esi
    rcx = t167;

    // 0x1426d1c94: shr r9, cl
    r9 = t168;

    // 0x1426d1ca1: xor rcx, rdi
    rcx = t169;

    // 0x1426d1ca4: xor r9, r8
    r9 = t170;

    // 0x1426d1ca7: imul r9, rdx
    r9 = t171;

    // 0x1426d1cab: xor r9, rax
    r9 = t172;

    // 0x1426d1cb8: xor rsi, r9
    rsi = t173;

    // 0x1426d1cc5: add rdx, r11
    rdx = t174;

    // 0x1426d1cc8: imul rdx, r10
    rdx = t175;

    // 0x1426d1cce: or rsi, rcx
    rsi = t176;

    // 0x1426d1cd5: sete dil
    rdi = t177;

    // 0x1426d1ce3: mov r9, r14
    r9 = v5752;

    // 0x1426d1ce6: xor r9, r8
    r9 = t178;

    // 0x1426d1ce9: imul r9, r8
    r9 = t179;

    // 0x1426d1ced: mov rsi, r9
    rsi = v6004;

    // 0x1426d1cf0: shr rsi, 0x3c
    rsi = t180;

    // 0x1426d1cf4: mov r10, r9
    r10 = v6004;

    // 0x1426d1cf9: shr r10, cl
    r10 = t181;

    // 0x1426d1cfc: mov ecx, esi
    rcx = t182;

    // 0x1426d1cfe: shr r10, cl
    r10 = t183;

    // 0x1426d1d01: xor r10, r9
    r10 = t184;

    // 0x1426d1d04: imul r10, r8
    r10 = t185;

    // 0x1426d1d08: xor r10, rax
    r10 = t186;

    // 0x1426d1d17: xor rsi, r10
    rsi = t187;

    // 0x1426d1d21: sete cl
    rcx = t188;

    // 0x1426d1d24: mov r9, rcx
    r9 = v6083;

    // 0x1426d1d31: mov rcx, r14
    rcx = v5752;

    // 0x1426d1d34: xor rcx, r8
    rcx = t189;

    // 0x1426d1d37: imul rcx, r8
    rcx = t190;

    // 0x1426d1d3b: mov rsi, rcx
    rsi = v6098;

    // 0x1426d1d3e: shr rsi, 0x3c
    rsi = t191;

    // 0x1426d1d42: mov r13, rcx
    r13 = v6098;

    // 0x1426d1d45: mov r10, rcx
    r10 = v6098;

    // 0x1426d1d4a: shr r13, cl
    r13 = t192;

    // 0x1426d1d4d: mov ecx, esi
    rcx = t193;

    // 0x1426d1d4f: shr r13, cl
    r13 = t194;

    // 0x1426d1d52: and r9d, edi
    r9 = t195;

    // 0x1426d1d59: xor r13, r10
    r13 = t196;

    // 0x1426d1d5c: imul r13, r8
    r13 = t197;

    // 0x1426d1d60: xor r13, rax
    r13 = t198;

    // 0x1426d1d63: mov rax, r13
    rax = v6164;

    // 0x1426d1d66: sub rax, rdx
    rax = t199;

    // 0x1426d1d73: add r11, rax
    r11 = t200;

    // 0x1426d1d76: imul r11, r9
    r11 = t201;

    // 0x1426d1d7a: add r11, rdx
    r11 = t202;

    // 0x1426d1d87: mov r9, qword ptr [rbp - 0x88]
    r9 = v4520;

    // 0x1426d1d8e: mov r8, r9
    r8 = v6205;

    // 0x1426d1d91: xor r8, rax
    r8 = v6203;

    // 0x1426d1d98: mov rsi, r8
    rsi = v6216;

    // 0x1426d1da8: mov r10, r8
    r10 = v6216;

    // 0x1426d1db5: mov r12, qword ptr [rbp - 0x18]
    r12 = v2949;

    // 0x1426d1dd1: mov r8, r9
    r8 = v6205;

    // 0x1426d1dd4: mov rbx, r9
    rbx = v6205;

    // 0x1426d1dd7: xor r8, rax
    r8 = v6288;

    // 0x1426d1dde: mov rsi, r8
    rsi = v6301;

    // 0x1426d1de5: mov r9, r8
    r9 = v6301;

    // 0x1426d1e13: mov r9, rbx
    r9 = v6292;

    // 0x1426d1e16: mov r14, rbx
    r14 = v6292;

    // 0x1426d1e19: xor r9, rax
    r9 = v6361;

    // 0x1426d1e20: mov rsi, r9
    rsi = v6374;

    // 0x1426d1e27: mov rbx, r9
    rbx = v6374;

    // 0x1426d1e5f: sub rbx, r11
    rbx = t203;

    // 0x1426d1e62: imul rbx, rax
    rbx = v6456;

    // 0x1426d1e66: lea rax, [r11 + rbx]
    rax = t204;

    // 0x1426d1e74: sub r15, rax
    r15 = t205;

    // 0x1426d1e97: mov r9, r14
    r9 = v6365;

    // 0x1426d1e9a: xor r9, r8
    r9 = v6513;

    // 0x1426d1ea1: mov rsi, r9
    rsi = v6524;

    // 0x1426d1ea8: mov r12, r9
    r12 = v6524;

    // 0x1426d1edb: mov rdi, rsi
    rdi = v6591;

    // 0x1426d1eec: mov r9, r14
    r9 = v6365;

    // 0x1426d1eef: xor r9, r8
    r9 = v6611;

    // 0x1426d1ef6: mov rsi, r9
    rsi = v6622;

    // 0x1426d1efd: mov r14, r9
    r14 = v6622;

    // 0x1426d1f14: mov rcx, r14
    rcx = v6666;

    // 0x1426d1f17: sub rcx, r11
    rcx = t206;

    // 0x1426d1f1a: sub rcx, rbx
    rcx = t207;

    // 0x1426d1f1d: sub rcx, r15
    rcx = v6683;

    // 0x1426d1f2a: add r9, rcx
    r9 = t208;

    // 0x1426d1f31: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3592;

    // 0x1426d1f38: lea r10, [rax + rcx]
    r10 = t209;

    // 0x1426d1f40: add r10, rcx
    r10 = v6715;

    // 0x1426d1f43: add rax, rcx
    rax = v6468;

    // 0x1426d1f50: sub r8, rax
    r8 = t210;

    // 0x1426d1f5d: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3086;

    // 0x1426d1f6b: mov rdx, r12
    rdx = v6756;

    // 0x1426d1f72: mov rsi, r12
    rsi = v6756;

    // 0x1426d1f8f: mov rax, rsi
    rax = v6800;

    // 0x1426d1f92: sub rax, r11
    rax = t211;

    // 0x1426d1f95: sub rax, rbx
    rax = t212;

    // 0x1426d1f98: sub rax, r15
    rax = v6828;

    // 0x1426d1f9b: sub rax, r9
    rax = v6836;

    // 0x1426d1f9e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2917;

    // 0x1426d1fa2: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2807;

    // 0x1426d1fb4: add r10, r8
    r10 = v6719;

    // 0x1426d1fb7: sub rax, r8
    rax = v6844;

    // 0x1426d1fc4: add rcx, rax
    rcx = t213;

    // 0x1426d1fc7: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3430;

    // 0x1426d1fcf: add rcx, r10
    rcx = v6880;

    // 0x1426d1fe0: mov rdi, rsi
    rdi = v6854;

    // 0x1426d1fe6: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3605;

    // 0x1426d1ff7: imul rcx, rsi
    rcx = t214;

    // 0x1426d1ffb: add rcx, rax
    rcx = t215;

    // 0x1426d2008: sub r10, rsi
    r10 = t216;

    // 0x1426d200b: imul r10, qword ptr [rbp - 0x28]
    r10 = t217;

    // 0x1426d2010: sub rcx, r10
    rcx = t218;

    // 0x1426d2013: mov rax, rcx
    rax = v6972;

    // 0x1426d201e: mov r11, qword ptr [rbp - 0x48]
    r11 = v3898;

    // 0x1426d202f: add rcx, rax
    rcx = t219;

    // 0x1426d203c: sub rax, r10
    rax = t220;

    // 0x1426d203f: mov r15, rax
    r15 = v7020;

    // 0x1426d2042: sub r15, rsi
    r15 = t221;

    // 0x1426d2061: add r11, r15
    r11 = v7030;

    // 0x1426d2064: add rbx, r15
    rbx = v7030;

    // 0x1426d2067: add r8, r15
    r8 = v7030;

    // 0x1426d206a: add r10, rsi
    r10 = t222;

    // 0x1426d206d: imul rcx, qword ptr [rbp - 0x40]
    rcx = t223;

    // 0x1426d2072: sub r11, rcx
    r11 = t224;

    // 0x1426d2075: sub rbx, rcx
    rbx = t225;

    // 0x1426d2078: sub r8, rcx
    r8 = t226;

    // 0x1426d207b: sub rax, rcx
    rax = t227;

    // 0x1426d207e: add r10, rcx
    r10 = t228;

    // 0x1426d2081: mov r12, qword ptr [rbp - 8]
    r12 = v6436;

    // 0x1426d2085: imul r11, r12
    r11 = v7086;

    // 0x1426d2089: sub rbx, r11
    rbx = t229;

    // 0x1426d208c: sub r8, r11
    r8 = t230;

    // 0x1426d208f: sub rax, r11
    rax = t231;

    // 0x1426d2092: add r10, r11
    r10 = t232;

    // 0x1426d2095: mov r9, qword ptr [rbp - 0x10]
    r9 = v6480;

    // 0x1426d209d: sub r8, rbx
    r8 = v7140;

    // 0x1426d20a0: sub rax, rbx
    rax = v7148;

    // 0x1426d20a3: add r10, rbx
    r10 = v7156;

    // 0x1426d20a6: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6591;

    // 0x1426d20ae: sub rax, r8
    rax = v7178;

    // 0x1426d20b1: add r10, r8
    r10 = v7186;

    // 0x1426d20be: add r15, r10
    r15 = t233;

    // 0x1426d20c1: mov r11, rdx
    r11 = v6906;

    // 0x1426d20c4: mov rdi, rdx
    rdi = v6906;

    // 0x1426d20c7: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6863;

    // 0x1426d20cb: or rdi, rsi
    rdi = v7230;

    // 0x1426d20d2: add r15, rax
    r15 = v7218;

    // 0x1426d20d5: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3618;

    // 0x1426d20dc: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3683;

    // 0x1426d20e3: sub rdx, rcx
    rdx = t234;

    // 0x1426d20e6: mov rax, r12
    rax = v7126;

    // 0x1426d20e9: or rax, r9
    rax = v7263;

    // 0x1426d20ec: mov r8, rbx
    r8 = v7194;

    // 0x1426d20ef: mov r10, rbx
    r10 = v7194;

    // 0x1426d20f2: or r8, rax
    r8 = v7265;

    // 0x1426d20f9: imul rdx, r8
    rdx = v7255;

    // 0x1426d2107: imul r8, rcx
    r8 = t235;

    // 0x1426d210b: sub r8, rdx
    r8 = t236;

    // 0x1426d2112: add r8, rdx
    r8 = v7294;

    // 0x1426d2115: add rcx, r8
    rcx = t237;

    // 0x1426d2118: neg r8
    r8 = t238;

    // 0x1426d211f: add r8, rcx
    r8 = v7324;

    // 0x1426d212c: imul r11, qword ptr [rbp - 0x110]
    r11 = v7352;

    // 0x1426d2141: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3086;

    // 0x1426d2148: imul r12, rcx
    r12 = v7368;

    // 0x1426d214f: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6065;

    // 0x1426d2156: or rdx, qword ptr [rbp - 0x50]
    rdx = t239;

    // 0x1426d215a: setne r11b
    r11 = t240;

    // 0x1426d215e: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5304;

    // 0x1426d2165: or rdx, qword ptr [rbp - 0xe8]
    rdx = t241;

    // 0x1426d216e: or rdx, qword ptr [rbp - 0xf0]
    rdx = t242;

    // 0x1426d2175: mov r9, qword ptr [rbp - 0xf8]
    r9 = v2673;

    // 0x1426d217c: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6912;

    // 0x1426d218f: setne bl
    rbx = t243;

    // 0x1426d2192: and ebx, r11d
    rbx = t244;

    // 0x1426d2195: or rax, rbx
    rax = t245;

    // 0x1426d2198: mov r15, qword ptr [rbp - 0x90]
    r15 = v3644;

    // 0x1426d219f: imul rax, r15
    rax = t246;

    // 0x1426d21a3: mov r8, rax
    r8 = v7482;

    // 0x1426d21b0: imul r8, rdx
    r8 = t247;

    // 0x1426d21b4: add r8, qword ptr [rbp - 0xd8]
    r8 = t248;

    // 0x1426d21c5: imul rax, r11
    rax = t249;

    // 0x1426d21d3: imul r11, r15
    r11 = t250;

    // 0x1426d21d7: imul r15, rdx
    r15 = t251;

    // 0x1426d21db: add r11, rax
    r11 = t252;

    // 0x1426d21de: add r15, rax
    r15 = t253;

    // 0x1426d21e5: add r8, r11
    r8 = v7494;

    // 0x1426d21e8: sub r15, r11
    r15 = v7526;

    // 0x1426d21ef: add r15, r8
    r15 = v7538;

    // 0x1426d21f9: mov rax, qword ptr [rbp - 0x48]
    rax = v3898;

    // 0x1426d21fd: mov r15, rax
    r15 = v7577;

    // 0x1426d2200: or r15, rcx
    r15 = v7368;

    // 0x1426d2203: lea r8, [rax + rcx]
    r8 = v7368;

    // 0x1426d2207: mov r11, r8
    r11 = v7588;

    // 0x1426d2217: mov r15, rcx
    r15 = v7368;

    // 0x1426d2240: or rax, r8
    rax = v7657;

    // 0x1426d2243: mov r11, rax
    r11 = v7687;

    // 0x1426d2262: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3670;

    // 0x1426d2269: sub r11, rcx
    r11 = t254;

    // 0x1426d226c: imul r11, qword ptr [rbp - 8]
    r11 = v7710;

    // 0x1426d2271: add rcx, r11
    rcx = t255;

    // 0x1426d2274: sub rax, rcx
    rax = t256;

    // 0x1426d2277: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6480;

    // 0x1426d227f: sub r8, rcx
    r8 = t256;

    // 0x1426d2282: add rcx, rax
    rcx = v7722;

    // 0x1426d2285: sub r8, rax
    r8 = v7744;

    // 0x1426d2288: add rax, r11
    rax = v7718;

    // 0x1426d228f: add rcx, r8
    rcx = v7752;

    // 0x1426d2292: add rax, r8
    rax = v7768;

    // 0x1426d2295: neg rax
    rax = t257;

    // 0x1426d229c: add rax, rcx
    rax = v7780;

    // 0x1426d22b4: mov r15, qword ptr [rbp - 0x148]
    r15 = v2794;

    // 0x1426d22bf: or rbx, qword ptr [rbp - 0x18]
    rbx = t258;

    // 0x1426d22d1: mov rax, rbx
    rax = v7844;

    // 0x1426d22d8: add rax, r8
    rax = v7833;

    // 0x1426d22e3: mov r8, r15
    r8 = v7831;

    // 0x1426d22ee: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4520;

    // 0x1426d22f5: add rcx, rdi
    rcx = v7880;

    // 0x1426d22f8: add rcx, rbx
    rcx = v7864;

    // 0x1426d22fb: add r8, rbx
    r8 = v7864;

    // 0x1426d2302: add rax, rcx
    rax = v7906;

    // 0x1426d2305: sub r8, rcx
    r8 = v7898;

    // 0x1426d230d: add r8, rax
    r8 = v7910;

    // 0x1426d2317: mov rax, qword ptr [rbp - 0x138]
    rax = v3531;

    // 0x1426d2325: mov rax, qword ptr [rbp - 0x130]
    rax = v3546;

    // 0x1426d2333: mov rax, qword ptr [rbp - 0x128]
    rax = v3577;

    // 0x1426d2341: mov r12, r9
    r12 = v7415;

    // 0x1426d2344: mov rax, qword ptr [rbp - 0x150]
    rax = v2990;

    // 0x1426d234b: or rax, rdx
    rax = v7738;

    // 0x1426d234e: or rax, rsi
    rax = v7230;

    // 0x1426d2351: mov r15, rsi
    r15 = v7230;

    // 0x1426d2354: or rax, qword ptr [rbp - 0x140]
    rax = v3463;

    // 0x1426d235b: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3724;

    // 0x1426d2362: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3696;

    // 0x1426d2369: sub rdx, rcx
    rdx = v8017;

    // 0x1426d236c: or rax, r10
    rax = v7274;

    // 0x1426d2373: add rax, rcx
    rax = v8015;

    // 0x1426d237d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2807;

    // 0x1426d238d: imul eax, dword ptr [rbp - 0x60]
    rax = t259;

    // 0x1426d2399: lea ebx, [rcx + rax]
    rbx = t260;

    // 0x1426d239c: add ebx, 0x87ad1b04
    rbx = t261;

    // 0x1426d23b7: mov r8d, ebx
    r8 = t261;

    // 0x1426d23ba: shl ebx, cl
    rbx = t262;

    // 0x1426d23bc: shr r8d, 0x1f
    r8 = t263;

    // 0x1426d23c0: or ebx, r8d
    rbx = t264;

    // 0x1426d23da: imul rax, rbx
    rax = t265;

    // 0x1426d23e8: mov rcx, rbx
    rcx = v8147;

    // 0x1426d23eb: imul rcx, r8
    rcx = t266;

    // 0x1426d23f2: imul r8, rbx
    r8 = t267;

    // 0x1426d23f6: add r11, rcx
    r11 = t268;

    // 0x1426d23f9: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5334;

    // 0x1426d23fd: imul r11, rsi
    r11 = t269;

    // 0x1426d2401: add rax, r11
    rax = t270;

    // 0x1426d2404: sub r8, r11
    r8 = t271;

    // 0x1426d2407: sub rcx, r11
    rcx = t272;

    // 0x1426d240a: mov r9, qword ptr [rbp - 0x40]
    r9 = v6135;

    // 0x1426d240e: imul r8, r9
    r8 = t273;

    // 0x1426d2412: add rdi, rcx
    rdi = v8219;

    // 0x1426d2415: sub rdi, r8
    rdi = t274;

    // 0x1426d2418: imul rdi, qword ptr [rbp - 0x18]
    rdi = v8241;

    // 0x1426d2427: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3709;

    // 0x1426d242e: imul r10, r11
    r10 = t275;

    // 0x1426d2432: add r10, rcx
    r10 = t276;

    // 0x1426d2435: add rcx, r11
    rcx = t277;

    // 0x1426d2438: add rax, r8
    rax = t278;

    // 0x1426d243b: sub r10, r8
    r10 = t279;

    // 0x1426d243e: sub rcx, r8
    rcx = t280;

    // 0x1426d2441: add rax, rdi
    rax = t281;

    // 0x1426d2444: sub r10, rdi
    r10 = t282;

    // 0x1426d2447: sub rcx, rdi
    rcx = t283;

    // 0x1426d244e: add rax, r10
    rax = v8301;

    // 0x1426d2451: sub rcx, r10
    rcx = v8317;

    // 0x1426d2454: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3430;

    // 0x1426d245c: add rcx, rax
    rcx = v8329;

    // 0x1426d2471: add rcx, qword ptr [rbp - 0x58]
    rcx = t284;

    // 0x1426d2475: imul rcx, rsi
    rcx = t285;

    // 0x1426d2479: sub r13, rcx
    r13 = t286;

    // 0x1426d2486: add rax, r13
    rax = t287;

    // 0x1426d2489: imul rax, r9
    rax = t288;

    // 0x1426d248d: add rax, rcx
    rax = t289;

    // 0x1426d249a: sub rcx, rax
    rcx = t290;

    // 0x1426d249d: mov r13, qword ptr [rbp - 0x10]
    r13 = v6480;

    // 0x1426d24a5: lea r8, [rax + rcx]
    r8 = v8406;

    // 0x1426d24a9: sub r14, r8
    r14 = t291;

    // 0x1426d24b6: add r10, r14
    r10 = t292;

    // 0x1426d24b9: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6591;

    // 0x1426d24c1: add rcx, r10
    rcx = v8452;

    // 0x1426d24ce: sub r11, rcx
    r11 = v8464;

    // 0x1426d24d1: sub r11, rax
    r11 = t293;

    // 0x1426d24d4: add r10, r8
    r10 = v8430;

    // 0x1426d24db: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3592;

    // 0x1426d24e2: add r10, r11
    r10 = v8482;

    // 0x1426d24e5: add r10, r8
    r10 = t294;

    // 0x1426d24f2: sub rdi, r10
    rdi = t295;

    // 0x1426d24f5: add rax, r8
    rax = t296;

    // 0x1426d24f8: add rax, rcx
    rax = v8522;

    // 0x1426d24fb: add rax, r11
    rax = v8530;

    // 0x1426d2508: add rcx, rax
    rcx = t297;

    // 0x1426d250f: mov r14, rdx
    r14 = v8345;

    // 0x1426d2512: add rcx, rdi
    rcx = v8548;

    // 0x1426d2540: mov rcx, rsi
    rcx = v8197;

    // 0x1426d2543: imul rax, rsi
    rax = t298;

    // 0x1426d2551: imul rsi, rcx
    rsi = t299;

    // 0x1426d255f: add rcx, rsi
    rcx = t300;

    // 0x1426d2562: imul rcx, r9
    rcx = t301;

    // 0x1426d2566: sub rsi, rcx
    rsi = t302;

    // 0x1426d2573: add rdi, rsi
    rdi = t303;

    // 0x1426d2576: imul rdi, qword ptr [rbp - 8]
    rdi = v8648;

    // 0x1426d257b: sub rsi, rdi
    rsi = t304;

    // 0x1426d2588: add r8, rsi
    r8 = t305;

    // 0x1426d258f: sub rsi, r8
    rsi = v8660;

    // 0x1426d259c: add r10, rsi
    r10 = t306;

    // 0x1426d25a3: sub rsi, r10
    rsi = v8682;

    // 0x1426d25b0: add r11, rsi
    r11 = t307;

    // 0x1426d25b7: sub rsi, r11
    rsi = v8704;

    // 0x1426d25c4: add rdx, rsi
    rdx = t308;

    // 0x1426d25cb: add rax, qword ptr [rbp - 0xa0]
    rax = t309;

    // 0x1426d25d2: add rax, rcx
    rax = t310;

    // 0x1426d25d5: add rax, rdi
    rax = t311;

    // 0x1426d25d8: add rax, r8
    rax = v8764;

    // 0x1426d25db: add rax, r10
    rax = v8772;

    // 0x1426d25de: add rax, r11
    rax = v8780;

    // 0x1426d25e1: add rax, rdx
    rax = v8788;

    // 0x1426d25ee: add rcx, rax
    rcx = t312;

    // 0x1426d25f1: add rcx, qword ptr [rbp - 0x20]
    rcx = t313;

    // 0x1426d25fc: pop rbp
    rbp = v2057;

    // 0x1403b744a: mov rsp, r12
    rsp = v7988;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7243;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7344;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7370;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7558;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7808;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7930;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7949;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7962;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7975;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8038;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8351;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8854;

    // 0x14014ff7b: mov rax, rcx
    rax = v8848;

    // 0x14014ff88: mov r10, rsi
    r10 = v8982;

    // 0x14014ff8b: imul r10, r8
    r10 = t314;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8990;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t315;

    // 0x14014ff96: mov rcx, r10
    rcx = v8990;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t316;

    // 0x14014ff9d: shr rbx, cl
    rbx = t317;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8904;

    // 0x14014ffa3: xor rbx, r10
    rbx = t318;

    // 0x14014ffa6: imul rbx, r8
    rbx = t319;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t320;

    // 0x14014ffad: shl rax, 0x30
    rax = t321;

    // 0x14014ffb1: or rax, r9
    rax = t322;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t323;

    // 0x14014ffc9: neg rcx
    rcx = t324;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t325;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t326;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t327;

    // 0x14014fff8: imul rdx, rbx
    rdx = t328;

    // 0x140150003: sub r9, rdx
    r9 = t329;

    // 0x140150006: mov rdx, rax
    rdx = v9046;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t330;
    *(uint8_t*)0x7fff001fee4e = t331;
    *(uint8_t*)0x7fff001fee4d = t332;
    *(uint8_t*)0x7fff001fee4c = t333;
    *(uint8_t*)0x7fff001fee4b = t334;
    *(uint8_t*)0x7fff001fee4a = t335;
    *(uint8_t*)0x7fff001fee49 = t336;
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
    *(uint8_t*)0x7fff001fee77 = t337;
    *(uint8_t*)0x7fff001fee76 = t338;
    *(uint8_t*)0x7fff001fee75 = t339;
    *(uint8_t*)0x7fff001fee74 = t340;
    *(uint8_t*)0x7fff001fee73 = t341;
    *(uint8_t*)0x7fff001fee72 = t342;
    *(uint8_t*)0x7fff001fee71 = t343;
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
    *(uint8_t*)0x7fff001fee97 = t344;
    *(uint8_t*)0x7fff001fee96 = t345;
    *(uint8_t*)0x7fff001fee95 = t346;
    *(uint8_t*)0x7fff001fee94 = t347;
    *(uint8_t*)0x7fff001fee93 = t348;
    *(uint8_t*)0x7fff001fee92 = t349;
    *(uint8_t*)0x7fff001fee91 = t350;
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
    *(uint8_t*)0x7fff001feecf = t351;
    *(uint8_t*)0x7fff001feece = t352;
    *(uint8_t*)0x7fff001feecd = t353;
    *(uint8_t*)0x7fff001feecc = t354;
    *(uint8_t*)0x7fff001feecb = t355;
    *(uint8_t*)0x7fff001feeca = t356;
    *(uint8_t*)0x7fff001feec9 = t357;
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
    *(uint8_t*)0x7fff001fee27 = t358;
    *(uint8_t*)0x7fff001fee26 = t359;
    *(uint8_t*)0x7fff001fee25 = t360;
    *(uint8_t*)0x7fff001fee24 = t361;
    *(uint8_t*)0x7fff001fee23 = t362;
    *(uint8_t*)0x7fff001fee22 = t363;
    *(uint8_t*)0x7fff001fee21 = t364;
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
    *(uint8_t*)0x7fff001fef2f = t365;
    *(uint8_t*)0x7fff001fef2e = t366;
    *(uint8_t*)0x7fff001fef2d = t367;
    *(uint8_t*)0x7fff001fef2c = t368;
    *(uint8_t*)0x7fff001fef2b = t369;
    *(uint8_t*)0x7fff001fef2a = t370;
    *(uint8_t*)0x7fff001fef29 = t371;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t372;
    *(uint8_t*)0x7fff001fef3e = t373;
    *(uint8_t*)0x7fff001fef3d = t374;
    *(uint8_t*)0x7fff001fef3c = t375;
    *(uint8_t*)0x7fff001fef3b = t376;
    *(uint8_t*)0x7fff001fef3a = t377;
    *(uint8_t*)0x7fff001fef39 = t378;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t379;
    *(uint8_t*)0x7fff001fef46 = t380;
    *(uint8_t*)0x7fff001fef45 = t381;
    *(uint8_t*)0x7fff001fef44 = t382;
    *(uint8_t*)0x7fff001fef43 = t383;
    *(uint8_t*)0x7fff001fef42 = t384;
    *(uint8_t*)0x7fff001fef41 = t385;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t386;
    *(uint8_t*)0x7fff001fef66 = t387;
    *(uint8_t*)0x7fff001fef65 = t388;
    *(uint8_t*)0x7fff001fef64 = t389;
    *(uint8_t*)0x7fff001fef63 = t390;
    *(uint8_t*)0x7fff001fef62 = t391;
    *(uint8_t*)0x7fff001fef61 = t392;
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
    *(uint8_t*)0x7fff001fef97 = t393;
    *(uint8_t*)0x7fff001fef96 = t394;
    *(uint8_t*)0x7fff001fef95 = t395;
    *(uint8_t*)0x7fff001fef94 = t396;
    *(uint8_t*)0x7fff001fef93 = t397;
    *(uint8_t*)0x7fff001fef92 = t398;
    *(uint8_t*)0x7fff001fef91 = t399;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t400;
    *(uint8_t*)0x7fff001fef9e = t401;
    *(uint8_t*)0x7fff001fef9d = t402;
    *(uint8_t*)0x7fff001fef9c = t403;
    *(uint8_t*)0x7fff001fef9b = t404;
    *(uint8_t*)0x7fff001fef9a = t405;
    *(uint8_t*)0x7fff001fef99 = t406;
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
    *(uint8_t*)0x7fff001fefb7 = t407;
    *(uint8_t*)0x7fff001fefb6 = t408;
    *(uint8_t*)0x7fff001fefb5 = t409;
    *(uint8_t*)0x7fff001fefb4 = t410;
    *(uint8_t*)0x7fff001fefb3 = t411;
    *(uint8_t*)0x7fff001fefb2 = t412;
    *(uint8_t*)0x7fff001fefb1 = t413;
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

    // 0x1404528d0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142804d3f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142804d50: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1426d1292: push rbp
    *(uint8_t*)0x7fff001fee37 = t386;
    *(uint8_t*)0x7fff001fee36 = t387;
    *(uint8_t*)0x7fff001fee35 = t388;
    *(uint8_t*)0x7fff001fee34 = t389;
    *(uint8_t*)0x7fff001fee33 = t390;
    *(uint8_t*)0x7fff001fee32 = t391;
    *(uint8_t*)0x7fff001fee31 = t392;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426d12ad: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v2794;

    // 0x1426d12cf: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x1426d12dd: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2840;

    // 0x1426d1302: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xe66082e7e2a07383;

    // 0x1426d1315: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xe66082e7e2a07384;

    // 0x1426d131f: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2917;

    // 0x1426d132f: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x33746513be91d07a;

    // 0x1426d1335: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2949;

    // 0x1426d1345: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x33746513be91d079;

    // 0x1426d1348: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x59;
    *(uint8_t*)0x7fff001fee06 = 0x8c;
    *(uint8_t*)0x7fff001fee05 = 0x79;
    *(uint8_t*)0x7fff001fee04 = 0xf8;
    *(uint8_t*)0x7fff001fee03 = 0x4e;
    *(uint8_t*)0x7fff001fee02 = 0xa8;
    *(uint8_t*)0x7fff001fee01 = 0x55;
    *(uint64_t*)0x7fff001fee00 = v2807;

    // 0x1426d1350: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2990;

    // 0x1426d1361: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v2792;

    // 0x1426d1368: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3025;

    // 0x1426d1402: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v3086;

    // 0x1426d1443: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3215;

    // 0x1426d149e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2dba42afa487be76;

    // 0x1426d14ae: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3430;

    // 0x1426d14c4: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3463;

    // 0x1426d14f7: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3481;

    // 0x1426d1514: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3531;

    // 0x1426d1524: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3546;

    // 0x1426d154f: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t414;
    *(uint8_t*)0x7fff001fed0e = t415;
    *(uint8_t*)0x7fff001fed0d = t416;
    *(uint8_t*)0x7fff001fed0c = t417;
    *(uint8_t*)0x7fff001fed0b = t418;
    *(uint8_t*)0x7fff001fed0a = t419;
    *(uint8_t*)0x7fff001fed09 = t420;
    *(uint64_t*)0x7fff001fed08 = v3577;

    // 0x1426d155a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x1c;
    *(uint8_t*)0x7fff001fed76 = 0x33;
    *(uint8_t*)0x7fff001fed75 = 0x6e;
    *(uint8_t*)0x7fff001fed74 = 0x89;
    *(uint8_t*)0x7fff001fed73 = 0xdd;
    *(uint8_t*)0x7fff001fed72 = 0x54;
    *(uint8_t*)0x7fff001fed71 = 0x6;
    *(uint64_t*)0x7fff001fed70 = v3592;

    // 0x1426d1566: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t421;
    *(uint8_t*)0x7fff001fed9e = t422;
    *(uint8_t*)0x7fff001fed9d = t423;
    *(uint8_t*)0x7fff001fed9c = t424;
    *(uint8_t*)0x7fff001fed9b = t425;
    *(uint8_t*)0x7fff001fed9a = t426;
    *(uint8_t*)0x7fff001fed99 = t427;
    *(uint64_t*)0x7fff001fed98 = v3605;

    // 0x1426d1572: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t428;
    *(uint8_t*)0x7fff001fed2e = t429;
    *(uint8_t*)0x7fff001fed2d = t430;
    *(uint8_t*)0x7fff001fed2c = t431;
    *(uint8_t*)0x7fff001fed2b = t432;
    *(uint8_t*)0x7fff001fed2a = t433;
    *(uint8_t*)0x7fff001fed29 = t434;
    *(uint64_t*)0x7fff001fed28 = v3618;

    // 0x1426d157e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t435;
    *(uint8_t*)0x7fff001fedfe = t436;
    *(uint8_t*)0x7fff001fedfd = t437;
    *(uint8_t*)0x7fff001fedfc = t438;
    *(uint8_t*)0x7fff001fedfb = t439;
    *(uint8_t*)0x7fff001fedfa = t440;
    *(uint8_t*)0x7fff001fedf9 = t441;
    *(uint64_t*)0x7fff001fedf8 = v3631;

    // 0x1426d158a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t442;
    *(uint8_t*)0x7fff001feda6 = t443;
    *(uint8_t*)0x7fff001feda5 = t444;
    *(uint8_t*)0x7fff001feda4 = t445;
    *(uint8_t*)0x7fff001feda3 = t446;
    *(uint8_t*)0x7fff001feda2 = t447;
    *(uint8_t*)0x7fff001feda1 = t448;
    *(uint64_t*)0x7fff001feda0 = v3644;

    // 0x1426d1599: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3657;

    // 0x1426d15a8: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t449;
    *(uint8_t*)0x7fff001fed1e = t450;
    *(uint8_t*)0x7fff001fed1d = t451;
    *(uint8_t*)0x7fff001fed1c = t452;
    *(uint8_t*)0x7fff001fed1b = t453;
    *(uint8_t*)0x7fff001fed1a = t454;
    *(uint8_t*)0x7fff001fed19 = t455;
    *(uint64_t*)0x7fff001fed18 = v3670;

    // 0x1426d15b7: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t456;
    *(uint8_t*)0x7fff001fed36 = t457;
    *(uint8_t*)0x7fff001fed35 = t458;
    *(uint8_t*)0x7fff001fed34 = t459;
    *(uint8_t*)0x7fff001fed33 = t460;
    *(uint8_t*)0x7fff001fed32 = t461;
    *(uint8_t*)0x7fff001fed31 = t462;
    *(uint64_t*)0x7fff001fed30 = v3683;

    // 0x1426d15c6: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t463;
    *(uint8_t*)0x7fff001fed8e = t464;
    *(uint8_t*)0x7fff001fed8d = t465;
    *(uint8_t*)0x7fff001fed8c = t466;
    *(uint8_t*)0x7fff001fed8b = t467;
    *(uint8_t*)0x7fff001fed8a = t468;
    *(uint8_t*)0x7fff001fed89 = t469;
    *(uint64_t*)0x7fff001fed88 = v3696;

    // 0x1426d15d5: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t470;
    *(uint8_t*)0x7fff001fed7e = t471;
    *(uint8_t*)0x7fff001fed7d = t472;
    *(uint8_t*)0x7fff001fed7c = t473;
    *(uint8_t*)0x7fff001fed7b = t474;
    *(uint8_t*)0x7fff001fed7a = t475;
    *(uint8_t*)0x7fff001fed79 = t476;
    *(uint64_t*)0x7fff001fed78 = v3709;

    // 0x1426d15ea: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3724;

    // 0x1426d1698: mov ecx, r15d
    *(bytes<0>*)<sym> = t477;

    // 0x1426d169b: and ecx, 0xfffffc
    *(bytes<0>*)<sym> = t478;

    // 0x1426d16a4: mov dword ptr [rbp - 0x28], ecx
    *(uint8_t*)0x7fff001fee0b = t479;
    *(uint8_t*)0x7fff001fee0a = t480;
    *(uint8_t*)0x7fff001fee09 = t481;
    *(uint32_t*)0x7fff001fee08 = v3909;

    // 0x1426d16a7: lea r14d, [rax + r15]
    *(bytes<0>*)<sym> = t477;

    // 0x1426d16b0: and r14d, esi
    *(bytes<0>*)<sym> = t482;

    // 0x1426d16b9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3898;

    // 0x1426d16c8: mov eax, ebx
    *(bytes<0>*)<sym> = t483;

    // 0x1426d16ca: and eax, esi
    *(bytes<0>*)<sym> = t484;

    // 0x1426d16ce: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = t485;
    *(uint8_t*)0x7fff001fedd2 = t486;
    *(uint8_t*)0x7fff001fedd1 = t487;
    *(uint32_t*)0x7fff001fedd0 = v3973;

    // 0x1426d16da: cmp r11d, r14d
    *(bytes<0>*)<sym> = t488;

    // 0x1426d16e1: add r8d, r10d
    *(bytes<0>*)<sym> = t489;

    // 0x1426d16e4: lea eax, [r8 + rbx]
    *(bytes<0>*)<sym> = t490;

    // 0x1426d16f2: and r11d, r13d
    *(bytes<0>*)<sym> = t491;

    // 0x1426d16fc: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x1426d170a: add eax, r12d
    *(bytes<0>*)<sym> = t492;

    // 0x1426d1710: cmp esi, r11d
    *(bytes<0>*)<sym> = t493;

    // 0x1426d171a: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t494;

    // 0x1426d1725: and r11d, r10d
    *(bytes<0>*)<sym> = t495;

    // 0x1426d1728: or r11d, r13d
    *(bytes<0>*)<sym> = t496;

    // 0x1426d172b: add r11d, eax
    *(bytes<0>*)<sym> = t497;

    // 0x1426d17b3: mov ecx, r9d
    *(bytes<0>*)<sym> = t498;

    // 0x1426d17b6: and ecx, r8d
    *(bytes<0>*)<sym> = t499;

    // 0x1426d17b9: lea r13d, [r9 + 0x10]
    *(bytes<0>*)<sym> = t500;

    // 0x1426d17bd: and r13d, r8d
    *(bytes<0>*)<sym> = t501;

    // 0x1426d17c7: mov edx, eax
    *(bytes<0>*)<sym> = t502;

    // 0x1426d17c9: and edx, r8d
    *(bytes<0>*)<sym> = t503;

    // 0x1426d17cc: cmp r13d, ecx
    *(bytes<0>*)<sym> = t504;

    // 0x1426d17cf: adc eax, 0
    *(bytes<0>*)<sym> = t505;

    // 0x1426d17db: and ecx, r8d
    *(bytes<0>*)<sym> = t506;

    // 0x1426d17e5: mov esi, eax
    *(bytes<0>*)<sym> = t507;

    // 0x1426d17e7: and esi, r8d
    *(bytes<0>*)<sym> = t508;

    // 0x1426d17ea: cmp ecx, edx
    *(bytes<0>*)<sym> = t509;

    // 0x1426d17ec: adc eax, 0
    *(bytes<0>*)<sym> = t510;

    // 0x1426d17fc: and r8d, eax
    *(bytes<0>*)<sym> = t511;

    // 0x1426d180a: cmp esi, r8d
    *(bytes<0>*)<sym> = t512;

    // 0x1426d1836: movzx ecx, dl
    *(bytes<0>*)<sym> = t513;
    *(bytes<0>*)<sym> = t514;

    // 0x1426d1856: lea r14d, [rax + r15]
    *(bytes<0>*)<sym> = t477;

    // 0x1426d185f: and r14d, ecx
    *(bytes<0>*)<sym> = t515;

    // 0x1426d1865: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4520;

    // 0x1426d1873: cmp dword ptr [rbp - 0x28], r14d
    *(bytes<0>*)<sym> = t516;

    // 0x1426d187b: add r10d, r8d
    *(bytes<0>*)<sym> = t517;

    // 0x1426d187e: add ebx, r10d
    *(bytes<0>*)<sym> = t518;

    // 0x1426d1881: and ecx, ebx
    *(bytes<0>*)<sym> = t519;

    // 0x1426d1890: add eax, r12d
    *(bytes<0>*)<sym> = t492;

    // 0x1426d1895: cmp dword ptr [rbp - 0x60], edx
    *(bytes<0>*)<sym> = t520;

    // 0x1426d189d: test r10d, 0xffffff
    *(bytes<0>*)<sym> = t521;

    // 0x1426d18a7: and edx, r8d
    *(bytes<0>*)<sym> = t522;

    // 0x1426d18aa: or edx, ecx
    *(bytes<0>*)<sym> = t523;

    // 0x1426d18ac: add edx, eax
    *(bytes<0>*)<sym> = t524;

    // 0x1426d18c2: imul edx, dword ptr [rbp - 0xb8], 0xc88a6f23
    *(bytes<0>*)<sym> = t525;

    // 0x1426d18d6: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t526;
    *(uint8_t*)0x7fff001fedd6 = t527;
    *(uint8_t*)0x7fff001fedd5 = t528;
    *(uint8_t*)0x7fff001fedd4 = t529;
    *(uint8_t*)0x7fff001fedd3 = t530;
    *(uint8_t*)0x7fff001fedd2 = t531;
    *(uint8_t*)0x7fff001fedd1 = t532;
    *(uint64_t*)0x7fff001fedd0 = v4712;

    // 0x1426d18e9: and edx, esi
    *(bytes<0>*)<sym> = t533;

    // 0x1426d18eb: and eax, esi
    *(bytes<0>*)<sym> = t533;

    // 0x1426d18f9: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t534;
    *(uint8_t*)0x7fff001fee0e = t535;
    *(uint8_t*)0x7fff001fee0d = t536;
    *(uint8_t*)0x7fff001fee0c = t537;
    *(uint8_t*)0x7fff001fee0b = t538;
    *(uint8_t*)0x7fff001fee0a = t539;
    *(uint8_t*)0x7fff001fee09 = t540;
    *(uint64_t*)0x7fff001fee08 = v4795;

    // 0x1426d1903: shr r11d, 0x14
    *(bytes<0>*)<sym> = t541;

    // 0x1426d190a: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d1910: cmp edx, ebx
    *(bytes<0>*)<sym> = v4769;

    // 0x1426d1916: sub r11d, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x1426d1919: shl r11d, 0x14
    *(bytes<0>*)<sym> = t543;

    // 0x1426d191d: or r11d, eax
    *(bytes<0>*)<sym> = t544;

    // 0x1426d192d: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4895;

    // 0x1426d1997: mov ecx, esi
    *(bytes<0>*)<sym> = t545;

    // 0x1426d19c7: mov ecx, esi
    *(bytes<0>*)<sym> = t546;

    // 0x1426d19e3: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t547;
    *(uint8_t*)0x7fff001fed4e = t548;
    *(uint8_t*)0x7fff001fed4d = t549;
    *(uint8_t*)0x7fff001fed4c = t550;
    *(uint8_t*)0x7fff001fed4b = t551;
    *(uint8_t*)0x7fff001fed4a = t552;
    *(uint8_t*)0x7fff001fed49 = t553;
    *(uint64_t*)0x7fff001fed48 = v5089;

    // 0x1426d19f7: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t554;
    *(uint8_t*)0x7fff001fede6 = t555;
    *(uint8_t*)0x7fff001fede5 = t556;
    *(uint8_t*)0x7fff001fede4 = t557;
    *(uint8_t*)0x7fff001fede3 = t558;
    *(uint8_t*)0x7fff001fede2 = t559;
    *(uint8_t*)0x7fff001fede1 = t560;
    *(uint64_t*)0x7fff001fede0 = v4947;

    // 0x1426d1a15: mov ecx, esi
    *(bytes<0>*)<sym> = t561;

    // 0x1426d1a21: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t562;
    *(uint8_t*)0x7fff001fedde = t563;
    *(uint8_t*)0x7fff001feddd = t564;
    *(uint8_t*)0x7fff001feddc = t565;
    *(uint8_t*)0x7fff001feddb = t566;
    *(uint8_t*)0x7fff001fedda = t567;
    *(uint8_t*)0x7fff001fedd9 = t568;
    *(uint64_t*)0x7fff001fedd8 = v5076;

    // 0x1426d1a35: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t569;
    *(uint8_t*)0x7fff001fed46 = t570;
    *(uint8_t*)0x7fff001fed45 = t571;
    *(uint8_t*)0x7fff001fed44 = t572;
    *(uint8_t*)0x7fff001fed43 = t573;
    *(uint8_t*)0x7fff001fed42 = t574;
    *(uint8_t*)0x7fff001fed41 = t575;
    *(uint64_t*)0x7fff001fed40 = v5196;

    // 0x1426d1a68: mov ecx, esi
    *(bytes<0>*)<sym> = t576;

    // 0x1426d1a71: mov dword ptr [rax + r14], r11d
    *(uint8_t*)0x7fff001fedb3 = t577;
    *(uint8_t*)0x7fff001fedb2 = t578;
    *(uint8_t*)0x7fff001fedb1 = t579;
    *(uint32_t*)0x7fff001fedb0 = v4883;

    // 0x1426d1a8c: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t580;
    *(uint8_t*)0x7fff001fed56 = t581;
    *(uint8_t*)0x7fff001fed55 = t582;
    *(uint8_t*)0x7fff001fed54 = t583;
    *(uint8_t*)0x7fff001fed53 = t584;
    *(uint8_t*)0x7fff001fed52 = t585;
    *(uint8_t*)0x7fff001fed51 = t586;
    *(uint64_t*)0x7fff001fed50 = v5304;

    // 0x1426d1a9b: and ecx, r8d
    *(bytes<0>*)<sym> = t587;

    // 0x1426d1aeb: mov qword ptr [rcx + r13], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x9a;
    *(uint8_t*)0x7fff001fedb6 = 0xcc;
    *(uint8_t*)0x7fff001fedb5 = 0xc1;
    *(uint8_t*)0x7fff001fedb4 = 0xc5;
    *(uint8_t*)0x7fff001fedb3 = 0xff;
    *(uint8_t*)0x7fff001fedb2 = 0x52;
    *(uint8_t*)0x7fff001fedb1 = 0x84;
    *(uint64_t*)0x7fff001fedb0 = v5359;

    // 0x1426d1b40: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t588;
    *(uint8_t*)0x7fff001fee0e = t589;
    *(uint8_t*)0x7fff001fee0d = t590;
    *(uint8_t*)0x7fff001fee0c = t591;
    *(uint8_t*)0x7fff001fee0b = t592;
    *(uint8_t*)0x7fff001fee0a = t593;
    *(uint8_t*)0x7fff001fee09 = t594;
    *(uint64_t*)0x7fff001fee08 = v5334;

    // 0x1426d1bbb: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t595;
    *(uint8_t*)0x7fff001fed5e = t596;
    *(uint8_t*)0x7fff001fed5d = t597;
    *(uint8_t*)0x7fff001fed5c = t598;
    *(uint8_t*)0x7fff001fed5b = t599;
    *(uint8_t*)0x7fff001fed5a = t600;
    *(uint8_t*)0x7fff001fed59 = t601;
    *(uint64_t*)0x7fff001fed58 = v5632;

    // 0x1426d1bec: mov ecx, esi
    *(bytes<0>*)<sym> = t602;

    // 0x1426d1bf4: mov qword ptr [r14 + r11], rdi
    *(uint8_t*)0x7fff001ff00f = t603;
    *(uint8_t*)0x7fff001ff00e = t604;
    *(uint8_t*)0x7fff001ff00d = t605;
    *(uint8_t*)0x7fff001ff00c = t606;
    *(uint8_t*)0x7fff001ff00b = t607;
    *(uint8_t*)0x7fff001ff00a = t608;
    *(uint8_t*)0x7fff001ff009 = t609;
    *(uint64_t*)0x7fff001ff008 = v5700;

    // 0x1426d1c06: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t610;
    *(uint8_t*)0x7fff001fedde = t611;
    *(uint8_t*)0x7fff001feddd = t612;
    *(uint8_t*)0x7fff001feddc = t613;
    *(uint8_t*)0x7fff001feddb = t614;
    *(uint8_t*)0x7fff001fedda = t615;
    *(uint8_t*)0x7fff001fedd9 = t616;
    *(uint64_t*)0x7fff001fedd8 = v5730;

    // 0x1426d1c31: mov ecx, esi
    *(bytes<0>*)<sym> = t617;

    // 0x1426d1c5c: mov ecx, esi
    *(bytes<0>*)<sym> = t618;

    // 0x1426d1c92: mov ecx, esi
    *(bytes<0>*)<sym> = t619;

    // 0x1426d1cd1: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t620;
    *(uint8_t*)0x7fff001fede6 = t621;
    *(uint8_t*)0x7fff001fede5 = t622;
    *(uint8_t*)0x7fff001fede4 = t623;
    *(uint8_t*)0x7fff001fede3 = t624;
    *(uint8_t*)0x7fff001fede2 = t625;
    *(uint8_t*)0x7fff001fede1 = t626;
    *(uint64_t*)0x7fff001fede0 = v5973;

    // 0x1426d1cfc: mov ecx, esi
    *(bytes<0>*)<sym> = t627;

    // 0x1426d1d1a: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t628;
    *(uint8_t*)0x7fff001fed66 = t629;
    *(uint8_t*)0x7fff001fed65 = t630;
    *(uint8_t*)0x7fff001fed64 = t631;
    *(uint8_t*)0x7fff001fed63 = t632;
    *(uint8_t*)0x7fff001fed62 = t633;
    *(uint8_t*)0x7fff001fed61 = t634;
    *(uint64_t*)0x7fff001fed60 = v6065;

    // 0x1426d1d4d: mov ecx, esi
    *(bytes<0>*)<sym> = t635;

    // 0x1426d1d52: and r9d, edi
    *(bytes<0>*)<sym> = t636;

    // 0x1426d1d55: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t637;
    *(uint8_t*)0x7fff001fedf6 = t638;
    *(uint8_t*)0x7fff001fedf5 = t639;
    *(uint8_t*)0x7fff001fedf4 = t640;
    *(uint8_t*)0x7fff001fedf3 = t641;
    *(uint8_t*)0x7fff001fedf2 = t642;
    *(uint8_t*)0x7fff001fedf1 = t643;
    *(uint64_t*)0x7fff001fedf0 = v6135;

    // 0x1426d1e51: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6436;

    // 0x1426d1e7b: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6480;

    // 0x1426d1ec9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x3c3934a0079c2db5;

    // 0x1426d1ede: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6591;

    // 0x1426d1f8b: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x6;
    *(uint8_t*)0x7fff001fedc6 = 0x9d;
    *(uint8_t*)0x7fff001fedc5 = 0x7b;
    *(uint8_t*)0x7fff001fedc4 = 0x91;
    *(uint8_t*)0x7fff001fedc3 = 0xb1;
    *(uint8_t*)0x7fff001fedc2 = 0x3;
    *(uint8_t*)0x7fff001fedc1 = 0xde;
    *(uint64_t*)0x7fff001fedc0 = v6800;

    // 0x1426d1fac: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6863;

    // 0x1426d1fd2: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t644;
    *(uint8_t*)0x7fff001fee16 = t645;
    *(uint8_t*)0x7fff001fee15 = t646;
    *(uint8_t*)0x7fff001fee14 = t647;
    *(uint8_t*)0x7fff001fee13 = t648;
    *(uint8_t*)0x7fff001fee12 = t649;
    *(uint8_t*)0x7fff001fee11 = t650;
    *(uint64_t*)0x7fff001fee10 = v6912;

    // 0x1426d20f5: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7276;

    // 0x1426d2180: mov qword ptr [r9], rdx
    *(uint8_t*)0x7fff001fee47 = t651;
    *(uint8_t*)0x7fff001fee46 = t652;
    *(uint8_t*)0x7fff001fee45 = t653;
    *(uint8_t*)0x7fff001fee44 = t654;
    *(uint8_t*)0x7fff001fee43 = t655;
    *(uint8_t*)0x7fff001fee42 = t656;
    *(uint8_t*)0x7fff001fee41 = t657;
    *(uint64_t*)0x7fff001fee40 = v7417;

    // 0x1426d2183: mov qword ptr [r9 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t658;
    *(uint8_t*)0x7fff001fee4e = t659;
    *(uint8_t*)0x7fff001fee4d = t660;
    *(uint8_t*)0x7fff001fee4c = t661;
    *(uint8_t*)0x7fff001fee4b = t662;
    *(uint8_t*)0x7fff001fee4a = t663;
    *(uint8_t*)0x7fff001fee49 = t664;
    *(uint64_t*)0x7fff001fee48 = v7243;

    // 0x1426d2187: mov qword ptr [r9 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t665;
    *(uint8_t*)0x7fff001fee76 = t666;
    *(uint8_t*)0x7fff001fee75 = t667;
    *(uint8_t*)0x7fff001fee74 = t668;
    *(uint8_t*)0x7fff001fee73 = t669;
    *(uint8_t*)0x7fff001fee72 = t670;
    *(uint8_t*)0x7fff001fee71 = t671;
    *(uint64_t*)0x7fff001fee70 = v7344;

    // 0x1426d218b: mov qword ptr [r9 + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7370;

    // 0x1426d2192: and ebx, r11d
    *(bytes<0>*)<sym> = t672;

    // 0x1426d21f2: mov qword ptr [r9 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t673;
    *(uint8_t*)0x7fff001feece = t674;
    *(uint8_t*)0x7fff001feecd = t675;
    *(uint8_t*)0x7fff001feecc = t676;
    *(uint8_t*)0x7fff001feecb = t677;
    *(uint8_t*)0x7fff001feeca = t678;
    *(uint8_t*)0x7fff001feec9 = t679;
    *(uint64_t*)0x7fff001feec8 = v7558;

    // 0x1426d222e: cmp r11, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426d2236: cmp r11, r8
    *(bytes<0>*)<sym> = v7611;

    // 0x1426d229f: mov qword ptr [r9 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t680;
    *(uint8_t*)0x7fff001fef2e = t681;
    *(uint8_t*)0x7fff001fef2d = t682;
    *(uint8_t*)0x7fff001fef2c = t683;
    *(uint8_t*)0x7fff001fef2b = t684;
    *(uint8_t*)0x7fff001fef2a = t685;
    *(uint8_t*)0x7fff001fef29 = t686;
    *(uint64_t*)0x7fff001fef28 = v7808;

    // 0x1426d2310: mov qword ptr [r9 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7930;

    // 0x1426d231e: mov qword ptr [r9 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7949;

    // 0x1426d232c: mov qword ptr [r9 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7962;

    // 0x1426d233a: mov qword ptr [r9 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t687;
    *(uint8_t*)0x7fff001fef96 = t688;
    *(uint8_t*)0x7fff001fef95 = t689;
    *(uint8_t*)0x7fff001fef94 = t690;
    *(uint8_t*)0x7fff001fef93 = t691;
    *(uint8_t*)0x7fff001fef92 = t692;
    *(uint8_t*)0x7fff001fef91 = t693;
    *(uint64_t*)0x7fff001fef90 = v7975;

    // 0x1426d2376: mov qword ptr [r9 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8038;

    // 0x1426d238d: imul eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t694;

    // 0x1426d2399: lea ebx, [rcx + rax]
    *(bytes<0>*)<sym> = t695;

    // 0x1426d239c: add ebx, 0x87ad1b04
    *(bytes<0>*)<sym> = t696;

    // 0x1426d23ba: shl ebx, cl
    *(bytes<0>*)<sym> = t697;

    // 0x1426d23bc: shr r8d, 0x1f
    *(bytes<0>*)<sym> = t698;

    // 0x1426d23c0: or ebx, r8d
    *(bytes<0>*)<sym> = t699;

    // 0x1426d245f: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t700;
    *(uint8_t*)0x7fff001fefb6 = t701;
    *(uint8_t*)0x7fff001fefb5 = t702;
    *(uint8_t*)0x7fff001fefb4 = t703;
    *(uint8_t*)0x7fff001fefb3 = t704;
    *(uint8_t*)0x7fff001fefb2 = t705;
    *(uint8_t*)0x7fff001fefb1 = t706;
    *(uint64_t*)0x7fff001fefb0 = v8351;

    // 0x1426d2515: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t707;
    *(uint8_t*)0x7fff001fefde = t708;
    *(uint8_t*)0x7fff001fefdd = t709;
    *(uint8_t*)0x7fff001fefdc = t710;
    *(uint8_t*)0x7fff001fefdb = t711;
    *(uint8_t*)0x7fff001fefda = t712;
    *(uint8_t*)0x7fff001fefd9 = t713;
    *(uint64_t*)0x7fff001fefd8 = v8562;

    // 0x1426d252e: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8591;

    // 0x1403b744d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x74;
    *(uint64_t*)0x7fff001fee38 = 0x1403b7452;

    // 0x1403b745a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x74;
    *(uint64_t*)0x7fff001feff8 = 0x1403b745e;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t714;
    *(uint8_t*)0x7fff001feff6 = t715;
    *(uint8_t*)0x7fff001feff5 = t716;
    *(uint8_t*)0x7fff001feff4 = t717;
    *(uint8_t*)0x7fff001feff3 = t718;
    *(uint8_t*)0x7fff001feff2 = t719;
    *(uint8_t*)0x7fff001feff1 = t720;
    *(uint64_t*)0x7fff001feff0 = v8860;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t721;
    *(uint8_t*)0x7fff001fefee = t722;
    *(uint8_t*)0x7fff001fefed = t723;
    *(uint8_t*)0x7fff001fefec = t724;
    *(uint8_t*)0x7fff001fefeb = t725;
    *(uint8_t*)0x7fff001fefea = t726;
    *(uint8_t*)0x7fff001fefe9 = t727;
    *(uint64_t*)0x7fff001fefe8 = v8868;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v8900;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t728;
    *(uint8_t*)0x7fff001fefde = t729;
    *(uint8_t*)0x7fff001fefdd = t730;
    *(uint8_t*)0x7fff001fefdc = t731;
    *(uint8_t*)0x7fff001fefdb = t732;
    *(uint8_t*)0x7fff001fefda = t733;
    *(uint8_t*)0x7fff001fefd9 = t734;
    *(uint64_t*)0x7fff001fefd8 = v8898;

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
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;
```
