# Devirtualized pseudocode — chain driver_14046f3ae

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046f3ae` |
| seed | `0x38dcacf8e3530208` |
| insns_emulated | `3824` |
| expected_insns | `1117` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaea2c399aebe6466` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1089 |
| raw mem_writes | 6416 |
| stmts after lifting | 2353 |
| constant-only writes before fold | 1057 |
| constant-only writes after fold  | 1057 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 519 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x924e6ee55ca3286
   rcx = 0xfacda11cc29494a5
   rdx = 0xaea2c399aebe4ff2
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xaea2c399aebe6468
```

## CSE common sub-expressions

```
    t1 = (v2917 & v2915)
    t2 = (v3034 & v2915)
    t3 = (v3050 >> 0x24)
    t4 = zext<?>(v3067)
    t5 = (v3068 << 0x24)
    t6 = (v3076 | v3036)
    t7 = (v3179 - v3083)
    t8 = (0x8 + v3204)
    t9 = (v3204 >> 0x24)
   t10 = (v3206 & v3215)
   t11 = zext<?>(v3232)
   t12 = (v3233 << 0x24)
   t13 = (v3241 | v3217)
   t14 = concat(0xc951bb9864f506, v3312)
   t15 = (v3319 - v3248)
   t16 = (v3360 & v3356)
   t17 = (v3369 >> 0x21)
   t18 = (0x38 + v3358)
   t19 = (v3389 & v3356)
   t20 = zext<?>(v3406)
   t21 = (v3407 << 0x21)
   t22 = (v3415 | v3391)
   t23 = (v3422 - v3431)
   t24 = (v3458 >> 0x24)
   t25 = (0x1 + v3433)
   t26 = (v3467 & v3469)
   t27 = zext<?>(v3486)
   t28 = (v3487 << 0x24)
   t29 = (v3495 | v3471)
   t30 = -(v3502)
   t31 = (v3542 - v3502)
   t32 = concat(v3532, v3533, v3534, v3535, v3536, v3537, v3538, v3559)
   t33 = (0x48 + v3358)
   t34 = (v3677 & v3679)
   t35 = zext<?>(v3698)
   t36 = (v3699 << 0x21)
   t37 = (v3707 | v3681)
   t38 = (v3714 - v3431)
   t39 = (v3733 & v3735)
   t40 = (0x1 + v3664)
   t41 = (v3744 & v3735)
   t42 = (v3753 >> 0x24)
   t43 = zext<?>(v3781)
   t44 = zext<?>(v3784)
   t45 = (v3785 << 0x24)
   t46 = (v3793 | v3746)
   t47 = (v3890 - v3800)
   t48 = zext<?>(v3976)
   t49 = (0x40 + v4035)
   t50 = (v4037 & v3815)
   t51 = zext<?>(v4056)
   t52 = (v4057 << 0x21)
   t53 = (v4039 - v4003)
   t54 = (v4072 + v4065)
   t55 = (v4130 ^ v4115)
   t56 = (v4132 * v4115)
   t57 = (v4143 >> 0x3c)
   t58 = (v4152 >> 0x20)
   t59 = (v4154 >> (zext<64>(extract<7:0>(v4145)) & 0x3f))
   t60 = (v4161 ^ v4139)
   t61 = (v4178 * v4115)
   t62 = (v4191 ^ v4189)
   t63 = (v4195 * v4189)
   t64 = (v4206 >> 0x3c)
   t65 = (v4215 >> 0x20)
   t66 = (v4217 >> (zext<64>(extract<7:0>(v4208)) & 0x3f))
   t67 = (v4224 ^ v4202)
   t68 = (v4231 * v4189)
   t69 = (v4080 - v4031)
   t70 = zext<?>(v4258)
   t71 = (v4238 ^ v4185)
   t72 = (v4286 ^ v4279)
   t73 = concat(0x0, ((v4300 == 0) ? 0x1 : 0x0))
   t74 = (v4193 ^ v4315)
   t75 = (v4319 * v4315)
   t76 = (v4330 >> 0x3c)
   t77 = (v4339 >> 0x20)
   t78 = (v4341 >> (zext<64>(extract<7:0>(v4332)) & 0x3f))
   t79 = (v4348 ^ v4326)
   t80 = (v4355 * v4315)
   t81 = (v4362 ^ v4185)
   t82 = (v4373 ^ v4366)
   t83 = concat(0x0, ((v4387 == 0) ? 0x1 : 0x0))
   t84 = (v4382 | v4295)
   t85 = concat(0x0, ((v4414 == 1) ? 0x1 : 0x0))
   t86 = (v4422 ^ v4420)
   t87 = (v4435 * v4420)
   t88 = (v4446 >> 0x3c)
   t89 = (v4455 >> 0x20)
   t90 = (v4457 >> (zext<64>(extract<7:0>(v4448)) & 0x3f))
   t91 = (v4464 ^ v4442)
   t92 = (v4478 * v4420)
   t93 = (v4485 ^ v4185)
   t94 = concat(0x0, ((v4511 == 0) ? 0x1 : 0x0))
   t95 = concat(0x0, ((v4511 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v4530)
   t97 = (v4170 * v4531)
   t98 = (v4574 + v4568)
   t99 = (v4576 - v4568)
  t100 = (v4560 - v4568)
  t101 = (v4600 - v4610)
  t102 = (v4622 + v4614)
  t103 = (v4584 + v4610)
  t104 = (v4592 - v4610)
  t105 = (v4632 + v4650)
  t106 = (v4640 - v4650)
  t107 = (v4736 + 0x58)
  t108 = (v4738 & v4746)
  t109 = zext<?>(v4780)
  t110 = (v4781 << 0x21)
  t111 = (v4748 - v4003)
  t112 = (v4796 + v4789)
  t113 = (v4816 ^ v4814)
  t114 = (v4818 * v4814)
  t115 = (v4829 >> 0x3c)
  t116 = (v4838 >> 0x20)
  t117 = (v4840 >> (zext<64>(extract<7:0>(v4831)) & 0x3f))
  t118 = (v4847 ^ v4825)
  t119 = (v4854 * v4814)
  t120 = (v4861 ^ v4185)
  t121 = (v4872 + v4865)
  t122 = (v4886 ^ v4882)
  t123 = (v4888 * v4882)
  t124 = (v4899 >> 0x3c)
  t125 = (v4908 >> 0x20)
  t126 = (v4910 >> (zext<64>(extract<7:0>(v4901)) & 0x3f))
  t127 = (v4926 ^ v4924)
  t128 = (v4930 * v4924)
  t129 = (v4941 >> 0x3c)
  t130 = (v4950 >> 0x20)
  t131 = (v4952 >> (zext<64>(extract<7:0>(v4943)) & 0x3f))
  t132 = (v4917 ^ v4895)
  t133 = (v4966 * v4882)
  t134 = (v4959 ^ v4937)
  t135 = (v4977 * v4924)
  t136 = (v4973 ^ v4984)
  t137 = (v4995 ^ v4988)
  t138 = (v5019 ^ v5017)
  t139 = (v5021 * v5017)
  t140 = (v5032 >> 0x3c)
  t141 = (v5041 >> 0x20)
  t142 = (v5043 >> (zext<64>(extract<7:0>(v5034)) & 0x3f))
  t143 = (v5050 ^ v5028)
  t144 = (v5057 * v5017)
  t145 = (v5064 ^ v4984)
  t146 = (v5075 ^ v5068)
  t147 = (v4874 * v4531)
  t148 = (v5153 - v5112)
  t149 = (v5167 | v5084)
  t150 = concat(extract<63:8>(v5084), ((v5174 == 1) ? 0x1 : 0x0))
  t151 = (v5180 ^ v5178)
  t152 = (v5182 * v5178)
  t153 = (v5193 >> 0x3c)
  t154 = (v5202 >> 0x20)
  t155 = (v5204 >> (zext<64>(extract<7:0>(v5195)) & 0x3f))
  t156 = (v5211 ^ v5189)
  t157 = (v5229 * v5178)
  t158 = concat(0x0, (0x1 & ((v5174 == 1) ? 0x1 : 0x0)))
  t159 = (v5236 ^ v4984)
  t160 = (v5256 ^ v5249)
  t161 = concat(0x0, ((v5263 == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v5281)
  t163 = zext<?>(v5284)
  t164 = (v5307 ^ v5305)
  t165 = (v5309 * v5305)
  t166 = (v5320 >> 0x3c)
  t167 = (v5329 >> 0x20)
  t168 = (v5331 >> (zext<64>(extract<7:0>(v5322)) & 0x3f))
  t169 = (v5338 ^ v5316)
  t170 = (v5345 * v5305)
  t171 = (v5352 ^ v4984)
  t172 = (v5163 + v5112)
  t173 = (v5356 - v5363)
  t174 = (v5379 + v5371)
  t175 = (v5381 * v5292)
  t176 = (v5389 + v5363)
  t177 = (v5675 - v5393)
  t178 = (v5802 - v5393)
  t179 = (v5804 - v5698)
  t180 = (v5820 + v5812)
  t181 = (v5834 ^ v5830)
  t182 = (v5836 * v5830)
  t183 = (v5847 >> 0x3c)
  t184 = (v5856 >> 0x20)
  t185 = (v5858 >> (zext<64>(extract<7:0>(v5849)) & 0x3f))
  t186 = (v5874 ^ v5872)
  t187 = (v5876 * v5872)
  t188 = (v5887 >> 0x3c)
  t189 = (v5896 >> 0x20)
  t190 = (v5898 >> (zext<64>(extract<7:0>(v5889)) & 0x3f))
  t191 = (v5865 ^ v5843)
  t192 = (v5912 * v5830)
  t193 = (v5905 ^ v5883)
  t194 = (v5923 * v5872)
  t195 = (v5919 ^ v5930)
  t196 = (v5941 ^ v5934)
  t197 = (v5952 ^ v5950)
  t198 = (v5954 * v5950)
  t199 = (v5965 >> 0x3c)
  t200 = (v5974 >> 0x20)
  t201 = (v5976 >> (zext<64>(extract<7:0>(v5967)) & 0x3f))
  t202 = (v5983 ^ v5961)
  t203 = (v5990 * v5950)
  t204 = (v5997 ^ v5930)
  t205 = (v6008 ^ v6001)
  t206 = (v6019 ^ v6017)
  t207 = (v6021 * v6017)
  t208 = (v6032 >> 0x3c)
  t209 = (v6041 >> 0x20)
  t210 = (v6043 >> (zext<64>(extract<7:0>(v6034)) & 0x3f))
  t211 = (v6010 | v5943)
  t212 = (v6050 ^ v6028)
  t213 = (v6064 * v6017)
  t214 = (v6071 ^ v5930)
  t215 = (v6082 ^ v6075)
  t216 = (v6106 + v5393)
  t217 = (v6116 - v6108)
  t218 = (v6084 | v6057)
  t219 = concat(0x0, ((v6146 == 1) ? 0x1 : 0x0))
  t220 = (v6159 ^ v6157)
  t221 = (v6161 * v6157)
  t222 = (v6172 >> 0x3c)
  t223 = (v6181 >> 0x20)
  t224 = (v6183 >> (zext<64>(extract<7:0>(v6174)) & 0x3f))
  t225 = (v6190 ^ v6168)
  t226 = (v6197 * v6157)
  t227 = (v6204 ^ v5930)
  t228 = (v6226 - v5393)
  t229 = (v6228 - v5698)
  t230 = (v6260 + v6252)
  t231 = (v6108 + v2792)
  t232 = (v6286 + v6278)
  t233 = (v6323 ^ v6319)
  t234 = (v6325 * v6319)
  t235 = (v6336 >> 0x3c)
  t236 = (v6345 >> 0x20)
  t237 = (v6347 >> (zext<64>(extract<7:0>(v6338)) & 0x3f))
  t238 = (v6354 ^ v6332)
  t239 = (v6361 * v6319)
  t240 = (v6374 ^ v6372)
  t241 = (v6376 * v6372)
  t242 = (v6387 >> 0x3c)
  t243 = (v6383 >> 0x20)
  t244 = (v6398 >> (zext<64>(extract<7:0>(v6391)) & 0x3f))
  t245 = (v6405 ^ v6389)
  t246 = (v6412 * v6372)
  t247 = (v6419 ^ v6368)
  t248 = (v6430 ^ v6423)
  t249 = (v6439 + v6432)
  t250 = (v6449 & v6451)
  t251 = (v6460 + v6441)
  t252 = (v6462 & v6451)
  t253 = (v6441 >> 0x24)
  t254 = zext<?>(v6492)
  t255 = (v6493 << 0x24)
  t256 = (v6501 | v6470)
  t257 = (v6515 | v4302)
  t258 = (v6578 | v6585)
  t259 = (v6585 | v6558)
  t260 = (v6594 | v6517)
  t261 = (v6601 | v6610)
  t262 = (v6619 - v6508)
  t263 = (v6629 * v6612)
  t264 = (v6537 ^ v3006)
  t265 = (v6635 - v6508)
  t266 = (v6508 + v6631)
  t267 = (v6642 - v6631)
  t268 = (v6621 - v6631)
  t269 = (v6650 + v6674)
  t270 = (v6666 - v6674)
  t271 = (v6764 - v6757)
  t272 = (v6774 + v6766)
  t273 = (v6587 | v6608)
  t274 = (v6784 | v6610)
  t275 = (v6791 * v6776)
  t276 = (v6804 + v6798)
  t277 = (v6902 * v6904)
  t278 = (v6910 * v6904)
  t279 = (v6918 * v6916)
  t280 = (v6920 + v6906)
  t281 = (v6912 * v6900)
  t282 = (v7195 * v7197)
  t283 = (v7199 + v6974)
  t284 = concat(0x7fff001fed, v3922)
  t285 = (v7233 & 0xffffffffffffff00)
  t286 = (v7231 | v7237)
  t287 = (v7251 * v7244)
  t288 = (v7253 + v7203)
  t289 = (v7244 + v7203)
  t290 = (v6924 + v7275)
  t291 = (v7265 - v7275)
  t292 = (v6974 - v7275)
  t293 = (v6916 * v7235)
  t294 = (v7303 + v7295)
  t295 = (v7315 * v7235)
  t296 = (v7317 + v7295)
  t297 = (v7287 * v7329)
  t298 = (v7279 + v7331)
  t299 = (v7307 - v7331)
  t300 = (v7321 - v7331)
  t301 = (v7335 + v7361)
  t302 = (v7351 - v7361)
  t303 = (v7343 - v7361)
  t304 = -(v7429)
  t305 = (v7439 + v7429)
  t306 = -(v7443)
  t307 = (v7463 | v7329)
  t308 = (v7465 * v7461)
  t309 = concat(0x0, v3922)
  t310 = (v7478 * v7476)
  t311 = (v7480 - v7443)
  t312 = (v7476 - v7443)
  t313 = (v7443 + v7472)
  t314 = (v7484 - v7472)
  t315 = (v7492 - v7472)
  t316 = (v7590 | v7329)
  t317 = (v7604 * v7597)
  t318 = (v7610 + v7606)
  t319 = (v7612 * v2993)
  t320 = (v7624 | v5077)
  t321 = (v7635 - v7637)
  t322 = (v7626 | v4997)
  t323 = concat(extract<63:8>(v7548), ((v7661 == 0) ? 0x1 : 0x0))
  t324 = concat(extract<63:8>(v7548), 0x0)
  t325 = (v7777 * v7633)
  t326 = (v7779 - v7637)
  t327 = (v7783 + v7637)
  t328 = (v7787 - v7783)
  t329 = (v7639 - v7783)
  t330 = (v7856 * v7858)
  t331 = (v7904 - v7896)
  t332 = (v7906 + v7914)
  t333 = (v6612 * v7916)
  t334 = (v7928 - v7896)
  t335 = (v7930 - v7924)
  t336 = (v7938 + v7914)
  t337 = (v7916 - v7924)
  t338 = (v7960 - v7956)
  t339 = (v7924 + v7896)
  t340 = (v7980 + v7956)
  t341 = (v7996 + v7988)
  t342 = (v8057 + v6208)
  t343 = (v8095 + v8087)
  t344 = (v8168 * v8170)
  t345 = (v8176 * v8170)
  t346 = (v8182 + v8178)
  t347 = (v8178 - v8192)
  t348 = (v8204 + v8196)
  t349 = (v8206 * v5285)
  t350 = (v8196 - v8214)
  t351 = (v8226 + v8218)
  t352 = (v8218 - v8236)
  t353 = (v8248 + v8240)
  t354 = (v8270 + v8262)
  t355 = (v8292 + v8284)
  t356 = (v8172 + v2967)
  t357 = (v8306 + v8192)
  t358 = (v8314 + v8214)
  t359 = (v8322 + v8236)
  t360 = (v8362 + v8354)
  t361 = (v8364 + v6300)
  t362 = (v8522 * v8520)
  t363 = (v8528 >> 0x20)
  t364 = (v8537 >> 0x3c)
  t365 = (v8530 >> (zext<64>(extract<7:0>(v8539)) & 0x3f))
  t366 = (v8546 ^ v8524)
  t367 = (v8553 * v8520)
  t368 = (v8560 ^ v8518)
  t369 = concat(extract<63:8>(v8458), 0x0)
  t370 = (v8575 * v8564)
  t371 = (v8581 ^ v8518)
  t372 = (v8583 ^ v8577)
  t373 = (v8597 * v8564)
  t374 = (v8603 - v8599)
  t375 = extract<63:56>(v2048)
  t376 = extract<55:48>(v2048)
  t377 = extract<47:40>(v2048)
  t378 = extract<39:32>(v2048)
  t379 = extract<31:24>(v2048)
  t380 = extract<23:16>(v2048)
  t381 = extract<15:8>(v2048)
  t382 = extract<63:56>(v2050)
  t383 = extract<55:48>(v2050)
  t384 = extract<47:40>(v2050)
  t385 = extract<39:32>(v2050)
  t386 = extract<31:24>(v2050)
  t387 = extract<23:16>(v2050)
  t388 = extract<15:8>(v2050)
  t389 = extract<63:56>(v2054)
  t390 = extract<55:48>(v2054)
  t391 = extract<47:40>(v2054)
  t392 = extract<39:32>(v2054)
  t393 = extract<31:24>(v2054)
  t394 = extract<23:16>(v2054)
  t395 = extract<15:8>(v2054)
  t396 = extract<63:56>(v2058)
  t397 = extract<55:48>(v2058)
  t398 = extract<47:40>(v2058)
  t399 = extract<39:32>(v2058)
  t400 = extract<31:24>(v2058)
  t401 = extract<23:16>(v2058)
  t402 = extract<15:8>(v2058)
  t403 = extract<63:56>(v2056)
  t404 = extract<55:48>(v2056)
  t405 = extract<47:40>(v2056)
  t406 = extract<39:32>(v2056)
  t407 = extract<31:24>(v2056)
  t408 = extract<23:16>(v2056)
  t409 = extract<15:8>(v2056)
  t410 = extract<63:56>(v2051)
  t411 = extract<55:48>(v2051)
  t412 = extract<47:40>(v2051)
  t413 = extract<39:32>(v2051)
  t414 = extract<31:24>(v2051)
  t415 = extract<23:16>(v2051)
  t416 = extract<15:8>(v2051)
  t417 = extract<63:56>(v2053)
  t418 = extract<55:48>(v2053)
  t419 = extract<47:40>(v2053)
  t420 = extract<39:32>(v2053)
  t421 = extract<31:24>(v2053)
  t422 = extract<23:16>(v2053)
  t423 = extract<15:8>(v2053)
  t424 = extract<63:56>(v2055)
  t425 = extract<55:48>(v2055)
  t426 = extract<47:40>(v2055)
  t427 = extract<39:32>(v2055)
  t428 = extract<31:24>(v2055)
  t429 = extract<23:16>(v2055)
  t430 = extract<15:8>(v2055)
  t431 = extract<63:56>(v2057)
  t432 = extract<55:48>(v2057)
  t433 = extract<47:40>(v2057)
  t434 = extract<39:32>(v2057)
  t435 = extract<31:24>(v2057)
  t436 = extract<23:16>(v2057)
  t437 = extract<15:8>(v2057)
  t438 = extract<63:56>(v2403)
  t439 = extract<55:48>(v2403)
  t440 = extract<47:40>(v2403)
  t441 = extract<39:32>(v2403)
  t442 = extract<31:24>(v2403)
  t443 = extract<23:16>(v2403)
  t444 = extract<15:8>(v2403)
  t445 = extract<63:56>(v2059)
  t446 = extract<55:48>(v2059)
  t447 = extract<47:40>(v2059)
  t448 = extract<39:32>(v2059)
  t449 = extract<31:24>(v2059)
  t450 = extract<23:16>(v2059)
  t451 = extract<15:8>(v2059)
  t452 = extract<63:56>(v2049)
  t453 = extract<55:48>(v2049)
  t454 = extract<47:40>(v2049)
  t455 = extract<39:32>(v2049)
  t456 = extract<31:24>(v2049)
  t457 = extract<23:16>(v2049)
  t458 = extract<15:8>(v2049)
  t459 = extract<63:56>(v2805)
  t460 = extract<55:48>(v2805)
  t461 = extract<47:40>(v2805)
  t462 = extract<39:32>(v2805)
  t463 = extract<31:24>(v2805)
  t464 = extract<23:16>(v2805)
  t465 = extract<15:8>(v2805)
  t466 = extract<63:56>(v2820)
  t467 = extract<55:48>(v2820)
  t468 = extract<47:40>(v2820)
  t469 = extract<39:32>(v2820)
  t470 = extract<31:24>(v2820)
  t471 = extract<23:16>(v2820)
  t472 = extract<15:8>(v2820)
  t473 = extract<63:56>(v2926)
  t474 = extract<55:48>(v2926)
  t475 = extract<47:40>(v2926)
  t476 = extract<39:32>(v2926)
  t477 = extract<31:24>(v2926)
  t478 = extract<23:16>(v2926)
  t479 = extract<15:8>(v2926)
  t480 = extract<63:56>(v2939)
  t481 = extract<55:48>(v2939)
  t482 = extract<47:40>(v2939)
  t483 = extract<39:32>(v2939)
  t484 = extract<31:24>(v2939)
  t485 = extract<23:16>(v2939)
  t486 = extract<15:8>(v2939)
  t487 = extract<63:56>(v2952)
  t488 = extract<55:48>(v2952)
  t489 = extract<47:40>(v2952)
  t490 = extract<39:32>(v2952)
  t491 = extract<31:24>(v2952)
  t492 = extract<23:16>(v2952)
  t493 = extract<15:8>(v2952)
  t494 = extract<63:56>(v2993)
  t495 = extract<55:48>(v2993)
  t496 = extract<47:40>(v2993)
  t497 = extract<39:32>(v2993)
  t498 = extract<31:24>(v2993)
  t499 = extract<23:16>(v2993)
  t500 = extract<15:8>(v2993)
  t501 = extract<63:56>(v3006)
  t502 = extract<55:48>(v3006)
  t503 = extract<47:40>(v3006)
  t504 = extract<39:32>(v3006)
  t505 = extract<31:24>(v3006)
  t506 = extract<23:16>(v3006)
  t507 = extract<15:8>(v3006)
  t508 = extract<63:56>(v3019)
  t509 = extract<55:48>(v3019)
  t510 = extract<47:40>(v3019)
  t511 = extract<39:32>(v3019)
  t512 = extract<31:24>(v3019)
  t513 = extract<23:16>(v3019)
  t514 = extract<15:8>(v3019)
  t515 = extract<31:0>(v3052)
  t516 = extract<63:56>(v3083)
  t517 = extract<55:48>(v3083)
  t518 = extract<47:40>(v3083)
  t519 = extract<39:32>(v3083)
  t520 = extract<31:24>(v3083)
  t521 = extract<23:16>(v3083)
  t522 = extract<15:8>(v3083)
  t523 = extract<63:56>(v3177)
  t524 = extract<55:48>(v3177)
  t525 = extract<47:40>(v3177)
  t526 = extract<39:32>(v3177)
  t527 = extract<31:24>(v3177)
  t528 = extract<23:16>(v3177)
  t529 = extract<15:8>(v3177)
  t530 = (v3217 - 0x8)
  t531 = (extract<31:0>(v3208) + zext<?>(v3226))
  t532 = extract<63:56>(v3248)
  t533 = extract<55:48>(v3248)
  t534 = extract<47:40>(v3248)
  t535 = extract<39:32>(v3248)
  t536 = extract<31:24>(v3248)
  t537 = extract<23:16>(v3248)
  t538 = extract<15:8>(v3248)
  t539 = extract<63:56>(v3371)
  t540 = extract<55:48>(v3371)
  t541 = extract<47:40>(v3371)
  t542 = extract<39:32>(v3371)
  t543 = extract<31:24>(v3371)
  t544 = extract<23:16>(v3371)
  t545 = extract<15:8>(v3371)
  t546 = (v3391 - 0x38)
  t547 = (extract<31:0>(v3371) + zext<?>(v3400))
  t548 = extract<63:56>(v3433)
  t549 = extract<55:48>(v3433)
  t550 = extract<47:40>(v3433)
  t551 = extract<39:32>(v3433)
  t552 = extract<31:24>(v3433)
  t553 = extract<23:16>(v3433)
  t554 = extract<15:8>(v3433)
  t555 = (v3471 - 0x1)
  t556 = (extract<31:0>(v3460) + zext<?>(v3480))
  t557 = extract<63:56>(v3523)
  t558 = extract<55:48>(v3523)
  t559 = extract<47:40>(v3523)
  t560 = extract<39:32>(v3523)
  t561 = extract<31:24>(v3523)
  t562 = extract<23:16>(v3523)
  t563 = extract<15:8>(v3523)
  t564 = (v3681 - v3362)
  t565 = (extract<31:0>(v3696) + zext<?>(v3690))
  t566 = extract<63:56>(v3755)
  t567 = extract<55:48>(v3755)
  t568 = extract<47:40>(v3755)
  t569 = extract<39:32>(v3755)
  t570 = extract<31:24>(v3755)
  t571 = extract<23:16>(v3755)
  t572 = extract<15:8>(v3755)
  t573 = (v3746 - v3737)
  t574 = extract<31:0>(v3755)
  t575 = (v3781 + zext<?>(v3775))
  t576 = extract<63:56>(v3906)
  t577 = extract<55:48>(v3906)
  t578 = extract<47:40>(v3906)
  t579 = extract<39:32>(v3906)
  t580 = extract<31:24>(v3906)
  t581 = extract<23:16>(v3906)
  t582 = extract<15:8>(v3906)
  t583 = zext<?>(v3922)
  t584 = (v4039 - 0x40)
  t585 = (extract<31:0>(v4054) + zext<?>(v4048))
  t586 = extract<31:0>(v4254)
  t587 = extract<63:56>(v4317)
  t588 = extract<55:48>(v4317)
  t589 = extract<47:40>(v4317)
  t590 = extract<39:32>(v4317)
  t591 = extract<31:24>(v3976)
  t592 = extract<23:16>(v3976)
  t593 = extract<15:8>(v3976)
  t594 = (v4489 - v4496)
  t595 = (extract<31:0>(v4528) & extract<31:0>(v4418))
  t596 = extract<63:56>(v4531)
  t597 = extract<55:48>(v4531)
  t598 = extract<47:40>(v4531)
  t599 = extract<39:32>(v4531)
  t600 = extract<31:24>(v4530)
  t601 = extract<23:16>(v4530)
  t602 = extract<15:8>(v4530)
  t603 = (v4748 - 0x58)
  t604 = (extract<31:0>(v4778) + zext<?>(v4772))
  t605 = extract<63:56>(v4997)
  t606 = extract<55:48>(v4997)
  t607 = extract<47:40>(v4997)
  t608 = extract<39:32>(v4997)
  t609 = extract<31:24>(v4997)
  t610 = extract<23:16>(v4997)
  t611 = extract<15:8>(v4997)
  t612 = extract<63:56>(v5077)
  t613 = extract<55:48>(v5077)
  t614 = extract<47:40>(v5077)
  t615 = extract<39:32>(v5077)
  t616 = extract<31:24>(v5077)
  t617 = extract<23:16>(v5077)
  t618 = extract<15:8>(v5077)
  t619 = extract<63:56>(v5258)
  t620 = extract<55:48>(v5258)
  t621 = extract<47:40>(v5258)
  t622 = extract<39:32>(v5258)
  t623 = extract<31:24>(v5258)
  t624 = extract<23:16>(v5258)
  t625 = extract<15:8>(v5258)
  t626 = (0x1 & ((v5174 == 1) ? 0x1 : 0x0))
  t627 = zext<?>(v5280)
  t628 = (extract<31:0>(v5278) & v5281)
  t629 = extract<63:56>(v5285)
  t630 = extract<55:48>(v5285)
  t631 = extract<47:40>(v5285)
  t632 = extract<39:32>(v5285)
  t633 = extract<31:24>(v5284)
  t634 = extract<23:16>(v5284)
  t635 = extract<15:8>(v5284)
  t636 = extract<63:56>(v6208)
  t637 = extract<55:48>(v6208)
  t638 = extract<47:40>(v6208)
  t639 = extract<39:32>(v6208)
  t640 = extract<31:24>(v6208)
  t641 = extract<23:16>(v6208)
  t642 = extract<15:8>(v6208)
  t643 = extract<63:56>(v6300)
  t644 = extract<55:48>(v6300)
  t645 = extract<47:40>(v6300)
  t646 = extract<39:32>(v6300)
  t647 = extract<31:24>(v6300)
  t648 = extract<23:16>(v6300)
  t649 = extract<15:8>(v6300)
  t650 = (v6470 - v6453)
  t651 = ((extract<31:0>(v6477) + extract<31:0>(v3755)) + zext<?>(v6486))
  t652 = extract<63:56>(v6736)
  t653 = extract<55:48>(v6736)
  t654 = extract<47:40>(v6736)
  t655 = extract<39:32>(v6736)
  t656 = extract<31:24>(v6736)
  t657 = extract<23:16>(v6736)
  t658 = extract<15:8>(v6736)
  t659 = extract<63:56>(v6812)
  t660 = extract<55:48>(v6812)
  t661 = extract<47:40>(v6812)
  t662 = extract<39:32>(v6812)
  t663 = extract<31:24>(v6812)
  t664 = extract<23:16>(v6812)
  t665 = extract<15:8>(v6812)
  t666 = extract<63:56>(v7665)
  t667 = extract<55:48>(v7665)
  t668 = extract<47:40>(v7665)
  t669 = extract<39:32>(v7665)
  t670 = extract<31:24>(v7665)
  t671 = extract<23:16>(v7665)
  t672 = extract<15:8>(v7665)
  t673 = extract<63:56>(v7678)
  t674 = extract<55:48>(v7678)
  t675 = extract<47:40>(v7678)
  t676 = extract<39:32>(v7678)
  t677 = extract<31:24>(v7678)
  t678 = extract<23:16>(v7678)
  t679 = extract<15:8>(v7678)
  t680 = extract<63:56>(v7691)
  t681 = extract<55:48>(v7691)
  t682 = extract<47:40>(v7691)
  t683 = extract<39:32>(v7691)
  t684 = extract<31:24>(v7691)
  t685 = extract<23:16>(v7691)
  t686 = extract<15:8>(v7691)
  t687 = extract<63:56>(v7413)
  t688 = extract<55:48>(v7413)
  t689 = extract<47:40>(v7413)
  t690 = extract<39:32>(v7413)
  t691 = extract<31:24>(v7413)
  t692 = extract<23:16>(v7413)
  t693 = extract<15:8>(v7413)
  t694 = extract<63:56>(v7548)
  t695 = extract<55:48>(v7548)
  t696 = extract<47:40>(v7548)
  t697 = extract<39:32>(v7548)
  t698 = extract<31:24>(v7548)
  t699 = extract<23:16>(v7548)
  t700 = extract<15:8>(v7548)
  t701 = extract<63:56>(v7620)
  t702 = extract<55:48>(v7620)
  t703 = extract<47:40>(v7620)
  t704 = extract<39:32>(v7620)
  t705 = extract<31:24>(v7620)
  t706 = extract<23:16>(v7620)
  t707 = extract<15:8>(v7620)
  t708 = extract<63:56>(v7837)
  t709 = extract<55:48>(v7837)
  t710 = extract<47:40>(v7837)
  t711 = extract<39:32>(v7837)
  t712 = extract<31:24>(v7837)
  t713 = extract<23:16>(v7837)
  t714 = extract<15:8>(v7837)
  t715 = extract<63:56>(v7868)
  t716 = extract<55:48>(v7868)
  t717 = extract<47:40>(v7868)
  t718 = extract<39:32>(v7868)
  t719 = extract<31:24>(v7868)
  t720 = extract<23:16>(v7868)
  t721 = extract<15:8>(v7868)
  t722 = extract<63:56>(v8006)
  t723 = extract<55:48>(v8006)
  t724 = extract<47:40>(v8006)
  t725 = extract<39:32>(v8006)
  t726 = extract<31:24>(v8006)
  t727 = extract<23:16>(v8006)
  t728 = extract<15:8>(v8006)
  t729 = extract<63:56>(v8428)
  t730 = extract<55:48>(v8428)
  t731 = extract<47:40>(v8428)
  t732 = extract<39:32>(v8428)
  t733 = extract<31:24>(v8428)
  t734 = extract<23:16>(v8428)
  t735 = extract<15:8>(v8428)
  t736 = extract<63:56>(v8458)
  t737 = extract<55:48>(v8458)
  t738 = extract<47:40>(v8458)
  t739 = extract<39:32>(v8458)
  t740 = extract<31:24>(v8458)
  t741 = extract<23:16>(v8458)
  t742 = extract<15:8>(v8458)
  t743 = extract<7:0>(v8599)
  t744 = (0x2 * extract<7:0>(v8599))
  t745 = (0x3 * extract<7:0>(v8599))
  t746 = (0x4 * extract<7:0>(v8599))
  t747 = (0x5 * extract<7:0>(v8599))
  t748 = (0x6 * extract<7:0>(v8599))
  t749 = (0x7 * extract<7:0>(v8599))
  t750 = (0x8 * extract<7:0>(v8599))
  t751 = (0x9 * extract<7:0>(v8599))
  t752 = (0xa * extract<7:0>(v8599))
  t753 = (0xb * extract<7:0>(v8599))
  t754 = (0xc * extract<7:0>(v8599))
  t755 = (0xd * extract<7:0>(v8599))
  t756 = (0xe * extract<7:0>(v8599))
  t757 = (0xf * extract<7:0>(v8599))
  t758 = (0x10 * extract<7:0>(v8599))
  t759 = (0x11 * extract<7:0>(v8599))
  t760 = (0x12 * extract<7:0>(v8599))
  t761 = (0x13 * extract<7:0>(v8599))
  t762 = (0x14 * extract<7:0>(v8599))
  t763 = (0x15 * extract<7:0>(v8599))
  t764 = (0x16 * extract<7:0>(v8599))
  t765 = (0x17 * extract<7:0>(v8599))
  t766 = (0x18 * extract<7:0>(v8599))
  t767 = (0x19 * extract<7:0>(v8599))
  t768 = (0x1a * extract<7:0>(v8599))
  t769 = (0x1b * extract<7:0>(v8599))
  t770 = (0x1c * extract<7:0>(v8599))
  t771 = (0x1d * extract<7:0>(v8599))
  t772 = (0x1e * extract<7:0>(v8599))
  t773 = (0x1f * extract<7:0>(v8599))
  t774 = (0x20 * extract<7:0>(v8599))
  t775 = (0x21 * extract<7:0>(v8599))
  t776 = (0x22 * extract<7:0>(v8599))
  t777 = (0x23 * extract<7:0>(v8599))
  t778 = (0x24 * extract<7:0>(v8599))
  t779 = (0x25 * extract<7:0>(v8599))
  t780 = (0x26 * extract<7:0>(v8599))
  t781 = (0x27 * extract<7:0>(v8599))
  t782 = (0x28 * extract<7:0>(v8599))
  t783 = (0x29 * extract<7:0>(v8599))
  t784 = (0x2a * extract<7:0>(v8599))
  t785 = (0x2b * extract<7:0>(v8599))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14009bac6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141502189: mov rbp, rsp
    rbp = v2770;

    // 0x141502193: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14150219e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1415021ac: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x1415021bb: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1415021fa: mov rdi, rcx
    rdi = v2895;

    // 0x1415021fd: mov r15, rcx
    r15 = v2895;

    // 0x141502203: mov rdx, rsi
    rdx = v2882;

    // 0x141502206: imul rdx, rdi
    rdx = v2901;

    // 0x141502214: mov rcx, r10
    rcx = v2820;

    // 0x141502217: and rcx, r13
    rcx = t1;

    // 0x14150221a: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141502223: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14150222c: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141502238: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x141502240: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14150224f: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14150225b: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14150226a: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x141502279: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x14150228c: lea r9, [r8 + r10]
    r9 = v2820;

    // 0x141502290: and r9, r13
    r9 = t2;

    // 0x141502297: mov rsi, r10
    rsi = v2820;

    // 0x14150229a: shr rsi, 0x24
    rsi = t3;

    // 0x1415022a1: adc esi, r8d
    rsi = t4;

    // 0x1415022a4: shl rsi, 0x24
    rsi = t5;

    // 0x1415022a8: or rsi, r9
    rsi = t6;

    // 0x1415022b8: mov r13, r15
    r13 = v2899;

    // 0x1415022bb: mov rax, rbx
    rax = v2965;

    // 0x1415022c1: mov r9, r13
    r9 = v3103;

    // 0x1415022d4: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2882;

    // 0x1415022d8: imul r10, rbx
    r10 = v3123;

    // 0x1415022f7: mov r8, qword ptr [r9 + r8]
    r8 = v3083;

    // 0x1415022fb: mov r9, r15
    r9 = v2899;

    // 0x1415022fe: sub r9, rsi
    r9 = t7;

    // 0x141502301: imul r9, rbx
    r9 = v3181;

    // 0x141502309: mov rsi, qword ptr [rdx + r11]
    rsi = v3177;

    // 0x14150230d: lea r8, [rsi + 8]
    r8 = t8;

    // 0x141502311: shr rsi, 0x24
    rsi = t9;

    // 0x14150231f: and r8, rcx
    r8 = t10;

    // 0x141502326: adc esi, 0
    rsi = t11;

    // 0x141502329: shl rsi, 0x24
    rsi = t12;

    // 0x14150232d: or rsi, r8
    rsi = t13;

    // 0x14150233d: mov r9, r13
    r9 = v3103;

    // 0x141502350: imul r10, rbx
    r10 = v3276;

    // 0x141502368: mov r8b, byte ptr [r9 + r8]
    r8 = t14;

    // 0x14150236c: mov r9, r15
    r9 = v2899;

    // 0x14150236f: sub r9, rsi
    r9 = t15;

    // 0x141502372: imul r9, rbx
    r9 = v3321;

    // 0x141502396: mov r15, qword ptr [rbp - 0x28]
    r15 = v2939;

    // 0x14150239a: mov r9, r15
    r9 = v3358;

    // 0x14150239d: and r9, r10
    r9 = t16;

    // 0x1415023a0: mov r8, r15
    r8 = v3358;

    // 0x1415023a3: shr r8, 0x21
    r8 = t17;

    // 0x1415023ab: lea rsi, [r15 + 0x38]
    rsi = t18;

    // 0x1415023af: and rsi, r10
    rsi = t19;

    // 0x1415023b6: adc r8d, 0
    r8 = t20;

    // 0x1415023ba: shl r8, 0x21
    r8 = t21;

    // 0x1415023be: or r8, rsi
    r8 = t22;

    // 0x1415023c1: mov r10, r11
    r10 = v2818;

    // 0x1415023c8: mov rax, qword ptr [rdx + r11]
    rax = v3248;

    // 0x1415023d3: sub r8, rsi
    r8 = t23;

    // 0x1415023da: mov rdx, rax
    rdx = v3433;

    // 0x1415023dd: shr rdx, 0x24
    rdx = t24;

    // 0x1415023e1: lea r11, [rax + 1]
    r11 = t25;

    // 0x1415023ef: and r11, rax
    r11 = t26;

    // 0x1415023f6: adc edx, 0
    rdx = t27;

    // 0x1415023f9: shl rdx, 0x24
    rdx = t28;

    // 0x1415023fd: or rdx, r11
    rdx = t29;

    // 0x141502400: mov r11, qword ptr [rbp - 0x30]
    r11 = v2980;

    // 0x141502404: sub r11, rdx
    r11 = t30;

    // 0x14150240b: add r11, rdx
    r11 = v3502;

    // 0x141502419: sub r8, rdx
    r8 = t31;

    // 0x14150241c: imul r8, rbx
    r8 = v3544;

    // 0x141502420: mov rax, qword ptr [rbp - 0xb0]
    rax = v2993;

    // 0x141502438: mov r8, qword ptr [rbp - 0x88]
    r8 = v3101;

    // 0x141502452: imul rdx, rbx
    rdx = v3591;

    // 0x141502479: imul rdi, rax
    rdi = v3633;

    // 0x14150247d: mov r11, qword ptr [rdi + rdx]
    r11 = t32;

    // 0x141502485: lea rdx, [r15 + 0x48]
    rdx = t33;

    // 0x141502493: and rdx, r15
    rdx = t34;

    // 0x141502499: mov rax, qword ptr [rbp - 0x18]
    rax = v3371;

    // 0x14150249d: adc eax, 0
    rax = t35;

    // 0x1415024a0: shl rax, 0x21
    rax = t36;

    // 0x1415024a4: or rax, rdx
    rax = t37;

    // 0x1415024a7: sub rax, rsi
    rax = t38;

    // 0x1415024ae: mov rdx, r11
    rdx = v3664;

    // 0x1415024bb: and rdx, rdi
    rdx = t39;

    // 0x1415024be: lea r8, [r11 + 1]
    r8 = t40;

    // 0x1415024c2: and r8, rdi
    r8 = t41;

    // 0x1415024c5: mov rdi, r11
    rdi = v3664;

    // 0x1415024c8: shr rdi, 0x24
    rdi = t42;

    // 0x1415024d3: mov edx, edi
    rdx = t43;

    // 0x1415024d5: adc edx, 0
    rdx = t44;

    // 0x1415024d8: shl rdx, 0x24
    rdx = t45;

    // 0x1415024dc: or rdx, r8
    rdx = t46;

    // 0x1415024ed: mov r8, rdi
    r8 = v3809;

    // 0x1415024f0: mov r10, r15
    r10 = v3679;

    // 0x1415024f6: mov r11, qword ptr [rbp - 0x30]
    r11 = v2980;

    // 0x1415024fa: lea r9, [r11 + rdi]
    r9 = v3809;

    // 0x14150251a: mov r8, rdi
    r8 = v3872;

    // 0x14150251d: sub r8, rdx
    r8 = t47;

    // 0x141502524: mov r15, rcx
    r15 = v3354;

    // 0x141502527: add r8, rdx
    r8 = v3800;

    // 0x14150254b: imul rdx, rbx
    rdx = v3944;

    // 0x14150254f: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3101;

    // 0x141502566: movzx edx, byte ptr [rcx + rax]
    rdx = t48;

    // 0x141502577: mov r9, r14
    r9 = v2833;

    // 0x14150257e: mov rcx, rdi
    rcx = v3956;

    // 0x14150259b: imul rsi, qword ptr [rbp - 0x20]
    rsi = v4023;

    // 0x1415025a0: mov rax, qword ptr [rbp - 0x28]
    rax = v2939;

    // 0x1415025a4: lea r14, [rax + 0x40]
    r14 = t49;

    // 0x1415025a8: and r14, r10
    r14 = t50;

    // 0x1415025af: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3371;

    // 0x1415025b3: adc ecx, 0
    rcx = t51;

    // 0x1415025b6: shl rcx, 0x21
    rcx = t52;

    // 0x1415025ba: sub r14, rbx
    r14 = t53;

    // 0x1415025bd: add r14, rcx
    r14 = t54;

    // 0x1415025eb: mov rax, rdx
    rax = v3977;

    // 0x1415025ee: mov r12, rdx
    r12 = v3977;

    // 0x1415025f1: xor r12, r9
    r12 = t55;

    // 0x1415025f4: imul r12, r9
    r12 = t56;

    // 0x1415025f8: mov rcx, r12
    rcx = v4139;

    // 0x1415025fb: shr rcx, 0x3c
    rcx = t57;

    // 0x1415025ff: mov r13, r12
    r13 = v4139;

    // 0x141502602: shr r13, 0x20
    r13 = t58;

    // 0x141502606: shr r13, cl
    r13 = t59;

    // 0x141502616: xor r13, r12
    r13 = t60;

    // 0x141502619: imul r13, r9
    r13 = t61;

    // 0x141502627: mov r12, rax
    r12 = v4128;

    // 0x14150262a: mov r11, rax
    r11 = v4128;

    // 0x14150262d: xor r12, r8
    r12 = t62;

    // 0x141502630: imul r12, r8
    r12 = t63;

    // 0x141502634: mov rcx, r12
    rcx = v4202;

    // 0x141502637: shr rcx, 0x3c
    rcx = t64;

    // 0x14150263b: mov r9, r12
    r9 = v4202;

    // 0x14150263e: shr r9, 0x20
    r9 = t65;

    // 0x141502642: shr r9, cl
    r9 = t66;

    // 0x141502645: xor r9, r12
    r9 = t67;

    // 0x141502648: imul r9, r8
    r9 = t68;

    // 0x14150264c: sub r14, rsi
    r14 = t69;

    // 0x141502653: mov rax, qword ptr [rbp - 0xb8]
    rax = v2820;

    // 0x14150265a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2980;

    // 0x14150265e: sub eax, ecx
    rax = t70;

    // 0x141502666: xor r9, r13
    r9 = t71;

    // 0x141502675: xor r12, r9
    r12 = t72;

    // 0x141502678: setne cl
    rcx = t73;

    // 0x14150268c: mov r10, r11
    r10 = v4193;

    // 0x14150268f: xor r11, r8
    r11 = t74;

    // 0x141502692: imul r11, r8
    r11 = t75;

    // 0x141502696: mov rcx, r11
    rcx = v4326;

    // 0x141502699: shr rcx, 0x3c
    rcx = t76;

    // 0x14150269d: mov r9, r11
    r9 = v4326;

    // 0x1415026a0: shr r9, 0x20
    r9 = t77;

    // 0x1415026a4: shr r9, cl
    r9 = t78;

    // 0x1415026a7: xor r9, r11
    r9 = t79;

    // 0x1415026aa: imul r9, r8
    r9 = t80;

    // 0x1415026ae: xor r9, r13
    r9 = t81;

    // 0x1415026be: xor rcx, r9
    rcx = t82;

    // 0x1415026c1: setne r8b
    r8 = t83;

    // 0x1415026cc: or rcx, r12
    rcx = t84;

    // 0x1415026d3: sete r8b
    r8 = t85;

    // 0x1415026e1: mov r11, r10
    r11 = v4317;

    // 0x1415026eb: xor r11, r9
    r11 = t86;

    // 0x1415026ee: imul r11, r9
    r11 = t87;

    // 0x1415026f2: mov rcx, r11
    rcx = v4442;

    // 0x1415026f5: shr rcx, 0x3c
    rcx = t88;

    // 0x1415026f9: mov r12, r11
    r12 = v4442;

    // 0x1415026fc: shr r12, 0x20
    r12 = t89;

    // 0x141502700: shr r12, cl
    r12 = t90;

    // 0x141502707: xor r12, r11
    r12 = t91;

    // 0x14150270a: imul r12, r9
    r12 = t92;

    // 0x14150270e: xor r12, r13
    r12 = t93;

    // 0x141502720: setne cl
    rcx = t94;

    // 0x14150272f: sete al
    rax = t95;

    // 0x141502732: and eax, r8d
    rax = t96;

    // 0x141502743: mov r11, qword ptr [rbp - 0x60]
    r11 = v2833;

    // 0x14150274d: imul rdx, rax
    rdx = t97;

    // 0x141502751: mov rax, rbx
    rax = v4003;

    // 0x14150275e: add rsi, rdx
    rsi = t98;

    // 0x141502761: sub rax, rdx
    rax = t99;

    // 0x141502764: sub rcx, rdx
    rcx = t100;

    // 0x141502767: mov rdx, rax
    rdx = v4592;

    // 0x14150276a: imul rdx, qword ptr [rbp - 0x10]
    rdx = v4608;

    // 0x14150276f: sub rcx, rdx
    rcx = t101;

    // 0x14150277c: add rdi, rcx
    rdi = t102;

    // 0x14150277f: add rsi, rdx
    rsi = t103;

    // 0x141502782: sub rax, rdx
    rax = t104;

    // 0x141502785: mov r9, qword ptr [rbp - 0x20]
    r9 = v3620;

    // 0x141502789: imul rdi, r9
    rdi = v4624;

    // 0x14150278d: add rsi, rdi
    rsi = t105;

    // 0x141502790: sub rax, rdi
    rax = t106;

    // 0x1415027d1: imul rdi, r9
    rdi = v4698;

    // 0x1415027d8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2939;

    // 0x1415027dc: add rcx, 0x58
    rcx = t107;

    // 0x1415027ea: and rcx, rdx
    rcx = t108;

    // 0x1415027f9: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3371;

    // 0x1415027fd: adc edx, 0
    rdx = t109;

    // 0x141502800: shl rdx, 0x21
    rdx = t110;

    // 0x141502804: sub rcx, rbx
    rcx = t111;

    // 0x141502807: add rcx, rdx
    rcx = t112;

    // 0x14150280a: mov rbx, rcx
    rbx = v4804;

    // 0x141502817: mov rdi, r10
    rdi = v4317;

    // 0x14150281a: xor rdi, rdx
    rdi = t113;

    // 0x14150281d: imul rdi, rdx
    rdi = t114;

    // 0x141502821: mov rcx, rdi
    rcx = v4825;

    // 0x141502824: shr rcx, 0x3c
    rcx = t115;

    // 0x141502828: mov r8, rdi
    r8 = v4825;

    // 0x14150282b: shr r8, 0x20
    r8 = t116;

    // 0x14150282f: shr r8, cl
    r8 = t117;

    // 0x141502832: xor r8, rdi
    r8 = t118;

    // 0x141502835: imul r8, rdx
    r8 = t119;

    // 0x141502839: xor r8, r13
    r8 = t120;

    // 0x141502846: add r10, r8
    r10 = t121;

    // 0x141502853: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3664;

    // 0x141502857: mov r12, rdx
    r12 = v4884;

    // 0x14150285a: xor r12, r9
    r12 = t122;

    // 0x14150285d: imul r12, r9
    r12 = t123;

    // 0x141502861: mov rcx, r12
    rcx = v4895;

    // 0x141502864: shr rcx, 0x3c
    rcx = t124;

    // 0x141502868: mov r8, r12
    r8 = v4895;

    // 0x14150286b: shr r8, 0x20
    r8 = t125;

    // 0x14150286f: shr r8, cl
    r8 = t126;

    // 0x14150287c: mov r11, rdx
    r11 = v4884;

    // 0x14150287f: mov r13, rdx
    r13 = v4884;

    // 0x141502882: xor r11, rdi
    r11 = t127;

    // 0x141502885: imul r11, rdi
    r11 = t128;

    // 0x141502889: mov rcx, r11
    rcx = v4937;

    // 0x14150288c: shr rcx, 0x3c
    rcx = t129;

    // 0x141502890: mov rdx, r11
    rdx = v4937;

    // 0x141502893: shr rdx, 0x20
    rdx = t130;

    // 0x141502897: shr rdx, cl
    rdx = t131;

    // 0x14150289a: xor r8, r12
    r8 = t132;

    // 0x14150289d: imul r8, r9
    r8 = t133;

    // 0x1415028a1: xor rdx, r11
    rdx = t134;

    // 0x1415028a4: imul rdx, rdi
    rdx = t135;

    // 0x1415028a8: xor r8, rdx
    r8 = t136;

    // 0x1415028b5: xor rcx, r8
    rcx = t137;

    // 0x1415028b8: mov r11, rcx
    r11 = v4997;

    // 0x1415028cc: mov r8, r13
    r8 = v4928;

    // 0x1415028cf: xor r8, rdi
    r8 = t138;

    // 0x1415028d2: imul r8, rdi
    r8 = t139;

    // 0x1415028d6: mov rcx, r8
    rcx = v5028;

    // 0x1415028d9: shr rcx, 0x3c
    rcx = t140;

    // 0x1415028dd: mov r9, r8
    r9 = v5028;

    // 0x1415028e0: shr r9, 0x20
    r9 = t141;

    // 0x1415028e4: shr r9, cl
    r9 = t142;

    // 0x1415028e7: xor r9, r8
    r9 = t143;

    // 0x1415028ea: imul r9, rdi
    r9 = t144;

    // 0x1415028ee: xor r9, rdx
    r9 = t145;

    // 0x1415028fb: xor rcx, r9
    rcx = t146;

    // 0x1415028fe: mov rdi, rcx
    rdi = v5077;

    // 0x141502910: imul r10, qword ptr [rbp - 0x78]
    r10 = t147;

    // 0x141502915: mov r15, qword ptr [rbp - 0x60]
    r15 = v2833;

    // 0x141502925: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2882;

    // 0x141502939: sub r9, r10
    r9 = t148;

    // 0x14150293c: imul r9, rcx
    r9 = v5155;

    // 0x141502940: mov rcx, r11
    rcx = v5004;

    // 0x141502943: or rcx, rdi
    rcx = t149;

    // 0x141502946: sete dil
    rdi = t150;

    // 0x141502954: mov r11, r13
    r11 = v4928;

    // 0x141502957: xor r11, r8
    r11 = t151;

    // 0x14150295a: imul r11, r8
    r11 = t152;

    // 0x14150295e: mov rcx, r11
    rcx = v5189;

    // 0x141502961: shr rcx, 0x3c
    rcx = t153;

    // 0x141502965: mov r12, r11
    r12 = v5189;

    // 0x141502968: shr r12, 0x20
    r12 = t154;

    // 0x14150296c: shr r12, cl
    r12 = t155;

    // 0x141502973: xor r12, r11
    r12 = t156;

    // 0x141502976: imul r12, r8
    r12 = t157;

    // 0x14150297a: mov rsi, rbx
    rsi = v5133;

    // 0x14150297d: and sil, dil
    rsi = t158;

    // 0x141502980: xor r12, rdx
    r12 = t159;

    // 0x14150298d: xor rax, r12
    rax = t160;

    // 0x14150299c: sete cl
    rcx = t161;

    // 0x14150299f: movzx eax, sil
    rax = t162;

    // 0x1415029a3: and ecx, eax
    rcx = t163;

    // 0x1415029a5: mov r11, rcx
    r11 = v5285;

    // 0x1415029b6: mov rsi, r13
    rsi = v4928;

    // 0x1415029b9: xor rsi, rax
    rsi = t164;

    // 0x1415029bc: imul rsi, rax
    rsi = t165;

    // 0x1415029c0: mov rcx, rsi
    rcx = v5316;

    // 0x1415029c3: shr rcx, 0x3c
    rcx = t166;

    // 0x1415029c7: mov rdi, rsi
    rdi = v5316;

    // 0x1415029ca: shr rdi, 0x20
    rdi = t167;

    // 0x1415029ce: shr rdi, cl
    rdi = t168;

    // 0x1415029d1: xor rdi, rsi
    rdi = t169;

    // 0x1415029d4: imul rdi, rax
    rdi = t170;

    // 0x1415029d8: xor rdi, rdx
    rdi = t171;

    // 0x1415029db: add r9, r10
    r9 = t172;

    // 0x1415029de: sub rdi, r9
    rdi = t173;

    // 0x1415029eb: add r14, rdi
    r14 = t174;

    // 0x1415029ee: imul r14, r11
    r14 = t175;

    // 0x1415029f2: add r14, r9
    r14 = t176;

    // 0x1415029ff: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3429;

    // 0x141502a06: mov rdi, rdx
    rdi = v5403;

    // 0x141502a10: mov rcx, rdi
    rcx = v5414;

    // 0x141502a17: mov rsi, rdi
    rsi = v5414;

    // 0x141502a2b: mov r10, rdx
    r10 = v5403;

    // 0x141502a2e: mov r11, rdx
    r11 = v5403;

    // 0x141502a38: mov rcx, r10
    rcx = v5456;

    // 0x141502a3f: mov rdx, r10
    rdx = v5456;

    // 0x141502a71: mov rdi, r11
    rdi = v5447;

    // 0x141502a7b: mov rcx, rdi
    rcx = v5534;

    // 0x141502a82: mov r9, rdi
    r9 = v5534;

    // 0x141502aad: mov r9, r11
    r9 = v5447;

    // 0x141502ab7: mov rcx, r9
    rcx = v5601;

    // 0x141502abe: mov r10, r9
    r10 = v5601;

    // 0x141502ae2: mov r9, qword ptr [rbp - 0x20]
    r9 = v3620;

    // 0x141502af6: sub r8, r14
    r8 = t177;

    // 0x141502b03: imul r8, rcx
    r8 = v5677;

    // 0x141502b15: mov r13, rax
    r13 = v5713;

    // 0x141502b29: mov rdi, r11
    rdi = v5447;

    // 0x141502b33: mov rcx, rdi
    rcx = v5744;

    // 0x141502b3a: mov r9, rdi
    r9 = v5744;

    // 0x141502b55: mov rax, r9
    rax = v5784;

    // 0x141502b58: sub rax, r14
    rax = t178;

    // 0x141502b5b: sub rax, r8
    rax = t179;

    // 0x141502b68: add rsi, rax
    rsi = t180;

    // 0x141502b75: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2952;

    // 0x141502b79: mov r10, rdx
    r10 = v5832;

    // 0x141502b7c: xor r10, rax
    r10 = t181;

    // 0x141502b7f: imul r10, rax
    r10 = t182;

    // 0x141502b83: mov rcx, r10
    rcx = v5843;

    // 0x141502b86: shr rcx, 0x3c
    rcx = t183;

    // 0x141502b8a: mov r9, r10
    r9 = v5843;

    // 0x141502b8d: shr r9, 0x20
    r9 = t184;

    // 0x141502b91: shr r9, cl
    r9 = t185;

    // 0x141502b9e: mov rbx, rdx
    rbx = v5832;

    // 0x141502ba1: xor rbx, r11
    rbx = t186;

    // 0x141502ba4: imul rbx, r11
    rbx = t187;

    // 0x141502ba8: mov rcx, rbx
    rcx = v5883;

    // 0x141502bab: shr rcx, 0x3c
    rcx = t188;

    // 0x141502baf: mov rdi, rbx
    rdi = v5883;

    // 0x141502bb2: shr rdi, 0x20
    rdi = t189;

    // 0x141502bb6: shr rdi, cl
    rdi = t190;

    // 0x141502bb9: xor r9, r10
    r9 = t191;

    // 0x141502bbc: imul r9, rax
    r9 = t192;

    // 0x141502bc0: xor rdi, rbx
    rdi = t193;

    // 0x141502bc3: imul rdi, r11
    rdi = t194;

    // 0x141502bc7: xor r9, rdi
    r9 = t195;

    // 0x141502bd4: xor rax, r9
    rax = t196;

    // 0x141502be1: mov r10, rdx
    r10 = v5832;

    // 0x141502be4: xor r10, r9
    r10 = t197;

    // 0x141502be7: imul r10, r9
    r10 = t198;

    // 0x141502beb: mov rcx, r10
    rcx = v5961;

    // 0x141502bee: shr rcx, 0x3c
    rcx = t199;

    // 0x141502bf2: mov r11, r10
    r11 = v5961;

    // 0x141502bf5: shr r11, 0x20
    r11 = t200;

    // 0x141502bf9: shr r11, cl
    r11 = t201;

    // 0x141502bfc: xor r11, r10
    r11 = t202;

    // 0x141502bff: imul r11, r9
    r11 = t203;

    // 0x141502c03: xor r11, rdi
    r11 = t204;

    // 0x141502c10: xor r9, r11
    r9 = t205;

    // 0x141502c1d: mov r11, rdx
    r11 = v5832;

    // 0x141502c20: xor r11, r10
    r11 = t206;

    // 0x141502c23: imul r11, r10
    r11 = t207;

    // 0x141502c27: mov rcx, r11
    rcx = v6028;

    // 0x141502c2a: shr rcx, 0x3c
    rcx = t208;

    // 0x141502c2e: mov rbx, r11
    rbx = v6028;

    // 0x141502c31: shr rbx, 0x20
    rbx = t209;

    // 0x141502c35: shr rbx, cl
    rbx = t210;

    // 0x141502c38: or r9, rax
    r9 = t211;

    // 0x141502c3b: xor rbx, r11
    rbx = t212;

    // 0x141502c3e: imul rbx, r10
    rbx = t213;

    // 0x141502c42: xor rbx, rdi
    rbx = t214;

    // 0x141502c4f: xor rcx, rbx
    rcx = t215;

    // 0x141502c56: mov r12, qword ptr [rbp - 0x40]
    r12 = v3904;

    // 0x141502c60: lea r10, [r8 + rsi]
    r10 = v5698;

    // 0x141502c64: add r10, r14
    r10 = t216;

    // 0x141502c71: sub rax, r10
    rax = t217;

    // 0x141502c7c: mov rbx, r11
    rbx = v6126;

    // 0x141502c82: or rcx, r9
    rcx = t218;

    // 0x141502c85: sete r13b
    r13 = t219;

    // 0x141502c96: mov r11, rdx
    r11 = v5832;

    // 0x141502c99: xor r11, r9
    r11 = t220;

    // 0x141502c9c: imul r11, r9
    r11 = t221;

    // 0x141502ca0: mov rcx, r11
    rcx = v6168;

    // 0x141502ca3: shr rcx, 0x3c
    rcx = t222;

    // 0x141502ca7: mov rdx, r11
    rdx = v6168;

    // 0x141502caa: shr rdx, 0x20
    rdx = t223;

    // 0x141502cae: shr rdx, cl
    rdx = t224;

    // 0x141502cb1: xor rdx, r11
    rdx = t225;

    // 0x141502cb4: imul rdx, r9
    rdx = t226;

    // 0x141502cb8: xor rdx, rdi
    rdx = t227;

    // 0x141502cbf: mov rcx, rdx
    rcx = v6208;

    // 0x141502cc2: sub rcx, r14
    rcx = t228;

    // 0x141502cc5: sub rcx, r8
    rcx = t229;

    // 0x141502cc8: sub rcx, rsi
    rcx = v6236;

    // 0x141502ccb: sub rcx, rax
    rcx = v6244;

    // 0x141502cd8: add rdx, rcx
    rdx = t230;

    // 0x141502cdb: add r10, qword ptr [rbp - 0xd0]
    r10 = t231;

    // 0x141502ce2: add r10, rax
    r10 = v6270;

    // 0x141502cef: add rax, r10
    rax = t232;

    // 0x141502cf6: add rax, rdx
    rax = v6288;

    // 0x141502d07: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4317;

    // 0x141502d0e: mov rdx, rdi
    rdx = v6321;

    // 0x141502d11: xor rdx, rax
    rdx = t233;

    // 0x141502d14: imul rdx, rax
    rdx = t234;

    // 0x141502d18: mov rcx, rdx
    rcx = v6332;

    // 0x141502d1b: shr rcx, 0x3c
    rcx = t235;

    // 0x141502d1f: mov rsi, rdx
    rsi = v6332;

    // 0x141502d22: shr rsi, 0x20
    rsi = t236;

    // 0x141502d26: shr rsi, cl
    rsi = t237;

    // 0x141502d29: xor rsi, rdx
    rsi = t238;

    // 0x141502d2c: imul rsi, rax
    rsi = t239;

    // 0x141502d3a: mov rdx, rdi
    rdx = v6321;

    // 0x141502d3d: xor rdx, rax
    rdx = t240;

    // 0x141502d40: imul rdx, rax
    rdx = t241;

    // 0x141502d44: mov rcx, rdx
    rcx = v6383;

    // 0x141502d47: mov rdi, rdx
    rdi = v6383;

    // 0x141502d4a: shr rcx, 0x3c
    rcx = t242;

    // 0x141502d4e: shr rdx, 0x20
    rdx = t243;

    // 0x141502d52: shr rdx, cl
    rdx = t244;

    // 0x141502d55: xor rdx, rdi
    rdx = t245;

    // 0x141502d58: imul rdx, rax
    rdx = t246;

    // 0x141502d5c: xor rdx, rsi
    rdx = t247;

    // 0x141502d69: xor rcx, rdx
    rcx = t248;

    // 0x141502d76: add rax, rcx
    rax = t249;

    // 0x141502d79: mov rcx, rax
    rcx = v6441;

    // 0x141502d86: and rcx, rsi
    rcx = t250;

    // 0x141502d89: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3664;

    // 0x141502d8d: add rdx, rax
    rdx = t251;

    // 0x141502d90: and rdx, rsi
    rdx = t252;

    // 0x141502d93: shr rax, 0x24
    rax = t253;

    // 0x141502d9a: adc eax, dword ptr [rbp - 0x50]
    rax = t254;

    // 0x141502d9d: shl rax, 0x24
    rax = t255;

    // 0x141502da1: or rax, rdx
    rax = t256;

    // 0x141502da4: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4513;

    // 0x141502dab: or rdi, qword ptr [rbp - 0xe8]
    rdi = t257;

    // 0x141502dbc: mov r9, r15
    r9 = v5116;

    // 0x141502dcf: mov r11, qword ptr [rbp - 0xa0]
    r11 = v5713;

    // 0x141502dd6: mov r12, r11
    r12 = v6545;

    // 0x141502dd9: mov r10, qword ptr [rbp - 0x98]
    r10 = v5685;

    // 0x141502de0: or r12, r10
    r12 = v6549;

    // 0x141502de3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5135;

    // 0x141502de7: mov rdx, rsi
    rdx = v6558;

    // 0x141502dea: mov r15, rbx
    r15 = v6132;

    // 0x141502ded: or rdx, rbx
    rdx = v6560;

    // 0x141502df0: or rdx, r13
    rdx = v6564;

    // 0x141502df6: mov r14, qword ptr [rbp - 0x48]
    r14 = v4389;

    // 0x141502dfa: or rdx, r14
    rdx = t258;

    // 0x141502dfd: or r14, rsi
    r14 = t259;

    // 0x141502e00: or r14, rdi
    r14 = t260;

    // 0x141502e03: mov rbx, rdi
    rbx = v6517;

    // 0x141502e06: mov r8, qword ptr [rbp - 0x10]
    r8 = v5285;

    // 0x141502e0a: or r14, r8
    r14 = t261;

    // 0x141502e0d: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2805;

    // 0x141502e11: sub rdi, rax
    rdi = t262;

    // 0x141502e14: mov rsi, rdi
    rsi = v6621;

    // 0x141502e17: imul rsi, r14
    rsi = t263;

    // 0x141502e1b: xor rcx, qword ptr [rbp - 0xc0]
    rcx = t264;

    // 0x141502e22: sub rcx, rax
    rcx = t265;

    // 0x141502e25: add rax, rsi
    rax = t266;

    // 0x141502e28: sub rcx, rsi
    rcx = t267;

    // 0x141502e2b: sub rdi, rsi
    rdi = t268;

    // 0x141502e2e: imul rcx, r10
    rcx = v6658;

    // 0x141502e32: add rax, rcx
    rax = t269;

    // 0x141502e35: sub rdi, rcx
    rdi = t270;

    // 0x141502e38: mov rcx, r13
    rcx = v6150;

    // 0x141502e3b: or rcx, r15
    rcx = v6562;

    // 0x141502e42: or rcx, r11
    rcx = v6545;

    // 0x141502e4d: add rdi, rax
    rdi = v6678;

    // 0x141502e61: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2926;

    // 0x141502e65: sub rsi, rax
    rsi = t271;

    // 0x141502e72: add rcx, rsi
    rcx = t272;

    // 0x141502e75: or rdx, rbx
    rdx = t273;

    // 0x141502e78: or rdx, r8
    rdx = t274;

    // 0x141502e7b: imul rdx, rcx
    rdx = t275;

    // 0x141502e8c: add rcx, rdx
    rcx = t276;

    // 0x141502e9d: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3872;

    // 0x141502ea5: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3429;

    // 0x141502eb6: add rcx, rax
    rcx = v6839;

    // 0x141502eb9: sub rdx, rax
    rdx = v6853;

    // 0x141502ec0: add rdx, rcx
    rdx = v6861;

    // 0x141502ed5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2952;

    // 0x141502ed9: imul rax, rcx
    rax = t277;

    // 0x141502edd: mov r9, qword ptr [rbp - 0x78]
    r9 = v4531;

    // 0x141502ee1: imul r9, rcx
    r9 = t278;

    // 0x141502eef: mov rbx, r9
    rbx = v6912;

    // 0x141502ef2: imul rbx, r11
    rbx = t279;

    // 0x141502ef6: add rbx, rax
    rbx = t280;

    // 0x141502f07: mov rax, rdi
    rax = v6932;

    // 0x141502f0a: xor rax, r8
    rax = v6934;

    // 0x141502f11: mov rcx, rax
    rcx = v6945;

    // 0x141502f18: mov rdx, rax
    rdx = v6945;

    // 0x141502f22: imul r9, r10
    r9 = t281;

    // 0x141502f37: mov r8, rdi
    r8 = v6932;

    // 0x141502f3a: xor r8, rax
    r8 = v6989;

    // 0x141502f41: mov rcx, r8
    rcx = v7000;

    // 0x141502f48: mov r10, r8
    r10 = v7000;

    // 0x141502f73: mov rsi, rdi
    rsi = v6932;

    // 0x141502f76: xor rsi, rax
    rsi = v7056;

    // 0x141502f7d: mov rcx, rsi
    rcx = v7067;

    // 0x141502f84: mov r10, rsi
    r10 = v7067;

    // 0x141502faf: xor rdi, rax
    rdi = v7123;

    // 0x141502fb6: mov rcx, rdi
    rcx = v7132;

    // 0x141502fbd: mov r10, rdi
    r10 = v7132;

    // 0x141502fc7: or rsi, r8
    rsi = v7049;

    // 0x141502fe5: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2952;

    // 0x141502fe9: imul rdx, rdi
    rdx = t282;

    // 0x141502fed: add rdx, r9
    rdx = t283;

    // 0x141502ff2: or rcx, rsi
    rcx = v7161;

    // 0x141502ffc: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5097;

    // 0x141503000: mov cl, byte ptr [rsi + rcx]
    rcx = t284;

    // 0x141503006: mov rsi, rdi
    rsi = v7197;

    // 0x141503009: mov r8, rdi
    r8 = v7197;

    // 0x14150300c: and rsi, 0xffffffffffffff00
    rsi = t285;

    // 0x141503013: or rax, rsi
    rax = t286;

    // 0x141503020: imul rsi, rax
    rsi = t287;

    // 0x141503024: add rsi, rdx
    rsi = t288;

    // 0x141503027: add rax, rdx
    rax = t289;

    // 0x14150302a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5135;

    // 0x14150302e: imul rsi, rdi
    rsi = v7257;

    // 0x141503032: add rbx, rsi
    rbx = t290;

    // 0x141503035: sub rax, rsi
    rax = t291;

    // 0x141503038: sub r9, rsi
    r9 = t292;

    // 0x14150303b: imul r11, r8
    r11 = t293;

    // 0x14150303f: add r11, r9
    r11 = t294;

    // 0x14150304c: imul rdx, r8
    rdx = t295;

    // 0x141503050: add rdx, r9
    rdx = t296;

    // 0x141503053: mov r10, qword ptr [rbp - 0x10]
    r10 = v5285;

    // 0x141503057: imul rax, r10
    rax = t297;

    // 0x14150305b: add rbx, rax
    rbx = t298;

    // 0x14150305e: sub r11, rax
    r11 = t299;

    // 0x141503061: sub rdx, rax
    rdx = t300;

    // 0x141503064: mov rax, r11
    rax = v7343;

    // 0x141503067: imul rax, r12
    rax = v7359;

    // 0x14150306b: add rbx, rax
    rbx = t301;

    // 0x14150306e: sub rdx, rax
    rdx = t302;

    // 0x141503071: sub r11, rax
    r11 = t303;

    // 0x141503078: add rbx, rdx
    rbx = v7365;

    // 0x14150307b: sub r11, rdx
    r11 = v7381;

    // 0x141503082: add r11, rbx
    r11 = v7393;

    // 0x14150308f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2980;

    // 0x141503097: mov rax, qword ptr [rbp - 0x118]
    rax = v3433;

    // 0x14150309e: sub rdx, rax
    rdx = t304;

    // 0x1415030a1: imul rdx, rdi
    rdx = v7431;

    // 0x1415030a5: add rdx, rax
    rdx = t305;

    // 0x1415030a8: mov rax, rsi
    rax = v7423;

    // 0x1415030ab: sub rsi, rdx
    rsi = t306;

    // 0x1415030ae: mov rdi, rsi
    rdi = v7453;

    // 0x1415030b1: mov rsi, r12
    rsi = v6551;

    // 0x1415030b4: or rsi, r10
    rsi = t307;

    // 0x1415030b7: imul rsi, rdi
    rsi = t308;

    // 0x1415030bb: mov al, cl
    rax = t309;

    // 0x1415030c7: imul rcx, rax
    rcx = t310;

    // 0x1415030cb: sub rcx, rdx
    rcx = t311;

    // 0x1415030ce: sub rax, rdx
    rax = t312;

    // 0x1415030d1: add rdx, rsi
    rdx = t313;

    // 0x1415030d4: sub rcx, rsi
    rcx = t314;

    // 0x1415030d7: sub rax, rsi
    rax = t315;

    // 0x1415030de: add rdx, rcx
    rdx = v7500;

    // 0x1415030e1: sub rax, rcx
    rax = v7516;

    // 0x1415030e8: add rax, rdx
    rax = v7528;

    // 0x1415030f4: mov r8, qword ptr [rbp - 0x120]
    r8 = v2852;

    // 0x1415030fb: or rdx, r8
    rdx = v7567;

    // 0x1415030fe: or rdx, r15
    rdx = v6562;

    // 0x141503101: or rdx, r13
    rdx = v6150;

    // 0x141503104: or rdx, r12
    rdx = v6551;

    // 0x141503107: or rdx, r10
    rdx = t316;

    // 0x141503114: imul rsi, rdx
    rsi = t317;

    // 0x141503122: add rdi, rsi
    rdi = t318;

    // 0x141503125: imul rdi, qword ptr [rbp - 0xb0]
    rdi = t319;

    // 0x14150312d: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v5258;

    // 0x141503134: or rbx, qword ptr [rbp - 0x100]
    rbx = t320;

    // 0x14150313b: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2820;

    // 0x141503142: mov rdx, r9
    rdx = v7633;

    // 0x141503145: mov r10, qword ptr [rbp - 0x68]
    r10 = v3664;

    // 0x141503149: sub rdx, r10
    rdx = t321;

    // 0x14150314c: mov rsi, r8
    rsi = v7567;

    // 0x141503152: or rbx, qword ptr [rbp - 0x108]
    rbx = t322;

    // 0x141503159: mov r8, qword ptr [rbp - 0x110]
    r8 = v2673;

    // 0x141503160: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6300;

    // 0x141503167: mov rbx, qword ptr [rbp - 0x80]
    rbx = v6736;

    // 0x14150316f: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6812;

    // 0x141503177: mov rbx, qword ptr [rbp - 0x70]
    rbx = v6881;

    // 0x141503194: mov r11, r8
    r11 = v7663;

    // 0x141503197: setne al
    rax = t323;

    // 0x14150319a: or al, sil
    rax = t323;

    // 0x14150319d: and al, cl
    rax = t324;

    // 0x1415031a2: or rax, r12
    rax = v6551;

    // 0x1415031af: imul rcx, r9
    rcx = t325;

    // 0x1415031b3: imul rax, rdx
    rax = v7639;

    // 0x1415031b7: sub rcx, r10
    rcx = t326;

    // 0x1415031ba: lea rsi, [rax + r10]
    rsi = t327;

    // 0x1415031be: sub rcx, rax
    rcx = t328;

    // 0x1415031c1: sub rdx, rax
    rdx = t329;

    // 0x1415031c8: add rsi, rcx
    rsi = v7795;

    // 0x1415031cb: sub rdx, rcx
    rdx = v7805;

    // 0x1415031d2: add rdx, rsi
    rdx = v7817;

    // 0x1415031e6: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3006;

    // 0x1415031ed: imul rax, rcx
    rax = t330;

    // 0x1415031f6: add rax, rcx
    rax = v7858;

    // 0x141503215: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3019;

    // 0x14150321c: sub rsi, rax
    rsi = t331;

    // 0x141503229: add rsi, rcx
    rsi = t332;

    // 0x14150322c: imul r14, rsi
    r14 = t333;

    // 0x141503230: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2952;

    // 0x141503234: sub rdx, rax
    rdx = t334;

    // 0x141503237: sub rdx, r14
    rdx = t335;

    // 0x14150323a: add rdx, rcx
    rdx = t336;

    // 0x14150323d: mov r8, qword ptr [rbp - 0x98]
    r8 = v5685;

    // 0x141503244: imul rdx, r8
    rdx = v7946;

    // 0x141503248: sub rsi, r14
    rsi = t337;

    // 0x14150324b: sub rsi, rdx
    rsi = t338;

    // 0x141503253: add r14, rax
    r14 = t339;

    // 0x141503256: add r14, rdx
    r14 = t340;

    // 0x141503263: add rax, r14
    rax = t341;

    // 0x141503266: add rax, rsi
    rax = v7998;

    // 0x14150327a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5135;

    // 0x14150327e: imul rcx, rdi
    rcx = v8025;

    // 0x141503296: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5713;

    // 0x1415032a1: sub rcx, rax
    rcx = v8029;

    // 0x1415032b1: add rcx, qword ptr [rbp - 0x40]
    rcx = t342;

    // 0x1415032b9: sub rcx, rdx
    rcx = v8075;

    // 0x1415032c6: add rsi, rcx
    rsi = t343;

    // 0x1415032d3: imul rcx, rdi
    rcx = v8105;

    // 0x1415032de: add rcx, rax
    rcx = v8111;

    // 0x1415032e1: add rcx, rdx
    rcx = v8119;

    // 0x1415032f5: add rax, rsi
    rax = v8137;

    // 0x141503309: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4531;

    // 0x14150330d: imul rax, rcx
    rax = t344;

    // 0x14150331b: imul rdx, rcx
    rdx = t345;

    // 0x141503329: add rcx, rdx
    rcx = t346;

    // 0x14150332c: imul rcx, rdi
    rcx = v8184;

    // 0x141503330: sub rdx, rcx
    rdx = t347;

    // 0x14150333d: add rsi, rdx
    rsi = t348;

    // 0x141503340: imul rsi, qword ptr [rbp - 0x10]
    rsi = t349;

    // 0x141503345: sub rdx, rsi
    rdx = t350;

    // 0x141503352: add rdi, rdx
    rdi = t351;

    // 0x141503355: imul rdi, r8
    rdi = v8228;

    // 0x141503359: sub rdx, rdi
    rdx = t352;

    // 0x141503366: add r8, rdx
    r8 = t353;

    // 0x14150336d: sub rdx, r8
    rdx = v8240;

    // 0x14150337a: add r9, rdx
    r9 = t354;

    // 0x141503381: sub rdx, r9
    rdx = v8262;

    // 0x14150338e: add r10, rdx
    r10 = t355;

    // 0x141503395: add rax, qword ptr [rbp - 0xc8]
    rax = t356;

    // 0x14150339c: add rax, rcx
    rax = t357;

    // 0x14150339f: add rax, rsi
    rax = t358;

    // 0x1415033a2: add rax, rdi
    rax = t359;

    // 0x1415033a5: add rax, r8
    rax = v8330;

    // 0x1415033a8: add rax, r9
    rax = v8338;

    // 0x1415033ab: add rax, r10
    rax = v8346;

    // 0x1415033b8: add rcx, rax
    rcx = t360;

    // 0x1415033bb: add rcx, qword ptr [rbp - 0x20]
    rcx = t361;

    // 0x1415033bf: mov r12, r11
    r12 = v7750;

    // 0x1415033c9: pop rbp
    rbp = v2057;

    // 0x1403c5d35: mov rsp, r12
    rsp = v8380;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7678;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7691;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7704;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7413;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7548;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7620;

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
    rbx = v7837;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7868;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8006;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140026e88: mov rax, rcx
    rax = v8408;

    // 0x140026e8b: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140026e95: mov r9, rcx
    r9 = v8408;

    // 0x140026e98: imul r9, r8
    r9 = t362;

    // 0x140026e9c: mov r10, r9
    r10 = v8524;

    // 0x140026e9f: shr r10, 0x20
    r10 = t363;

    // 0x140026ea3: mov rcx, r9
    rcx = v8524;

    // 0x140026ea6: shr rcx, 0x3c
    rcx = t364;

    // 0x140026eaa: shr r10, cl
    r10 = t365;

    // 0x140026ead: xor r10, r9
    r10 = t366;

    // 0x140026eb0: imul r10, r8
    r10 = t367;

    // 0x140026eb4: xor r10, rax
    r10 = t368;

    // 0x140026eb7: mov bl, byte ptr [rdx + 8]
    rbx = t369;

    // 0x140026eba: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140026ecd: imul rdx, r10
    rdx = t370;

    // 0x140026edb: xor rcx, rax
    rcx = t371;

    // 0x140026ede: xor rcx, rdx
    rcx = t372;

    // 0x140026eeb: imul rax, r10
    rax = t373;

    // 0x140026ef6: sub rdx, rax
    rdx = t374;

    // 0x140026ef9: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t375;
    *(uint8_t*)0x7fff001fee4e = t376;
    *(uint8_t*)0x7fff001fee4d = t377;
    *(uint8_t*)0x7fff001fee4c = t378;
    *(uint8_t*)0x7fff001fee4b = t379;
    *(uint8_t*)0x7fff001fee4a = t380;
    *(uint8_t*)0x7fff001fee49 = t381;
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
    *(uint8_t*)0x7fff001fee77 = t382;
    *(uint8_t*)0x7fff001fee76 = t383;
    *(uint8_t*)0x7fff001fee75 = t384;
    *(uint8_t*)0x7fff001fee74 = t385;
    *(uint8_t*)0x7fff001fee73 = t386;
    *(uint8_t*)0x7fff001fee72 = t387;
    *(uint8_t*)0x7fff001fee71 = t388;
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
    *(uint8_t*)0x7fff001fee97 = t389;
    *(uint8_t*)0x7fff001fee96 = t390;
    *(uint8_t*)0x7fff001fee95 = t391;
    *(uint8_t*)0x7fff001fee94 = t392;
    *(uint8_t*)0x7fff001fee93 = t393;
    *(uint8_t*)0x7fff001fee92 = t394;
    *(uint8_t*)0x7fff001fee91 = t395;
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
    *(uint8_t*)0x7fff001feecf = t396;
    *(uint8_t*)0x7fff001feece = t397;
    *(uint8_t*)0x7fff001feecd = t398;
    *(uint8_t*)0x7fff001feecc = t399;
    *(uint8_t*)0x7fff001feecb = t400;
    *(uint8_t*)0x7fff001feeca = t401;
    *(uint8_t*)0x7fff001feec9 = t402;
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
    *(uint8_t*)0x7fff001fee27 = t403;
    *(uint8_t*)0x7fff001fee26 = t404;
    *(uint8_t*)0x7fff001fee25 = t405;
    *(uint8_t*)0x7fff001fee24 = t406;
    *(uint8_t*)0x7fff001fee23 = t407;
    *(uint8_t*)0x7fff001fee22 = t408;
    *(uint8_t*)0x7fff001fee21 = t409;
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
    *(uint8_t*)0x7fff001fef2f = t410;
    *(uint8_t*)0x7fff001fef2e = t411;
    *(uint8_t*)0x7fff001fef2d = t412;
    *(uint8_t*)0x7fff001fef2c = t413;
    *(uint8_t*)0x7fff001fef2b = t414;
    *(uint8_t*)0x7fff001fef2a = t415;
    *(uint8_t*)0x7fff001fef29 = t416;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t417;
    *(uint8_t*)0x7fff001fef3e = t418;
    *(uint8_t*)0x7fff001fef3d = t419;
    *(uint8_t*)0x7fff001fef3c = t420;
    *(uint8_t*)0x7fff001fef3b = t421;
    *(uint8_t*)0x7fff001fef3a = t422;
    *(uint8_t*)0x7fff001fef39 = t423;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t424;
    *(uint8_t*)0x7fff001fef46 = t425;
    *(uint8_t*)0x7fff001fef45 = t426;
    *(uint8_t*)0x7fff001fef44 = t427;
    *(uint8_t*)0x7fff001fef43 = t428;
    *(uint8_t*)0x7fff001fef42 = t429;
    *(uint8_t*)0x7fff001fef41 = t430;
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
    *(uint8_t*)0x7fff001fef67 = t431;
    *(uint8_t*)0x7fff001fef66 = t432;
    *(uint8_t*)0x7fff001fef65 = t433;
    *(uint8_t*)0x7fff001fef64 = t434;
    *(uint8_t*)0x7fff001fef63 = t435;
    *(uint8_t*)0x7fff001fef62 = t436;
    *(uint8_t*)0x7fff001fef61 = t437;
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
    *(uint8_t*)0x7fff001fef97 = t438;
    *(uint8_t*)0x7fff001fef96 = t439;
    *(uint8_t*)0x7fff001fef95 = t440;
    *(uint8_t*)0x7fff001fef94 = t441;
    *(uint8_t*)0x7fff001fef93 = t442;
    *(uint8_t*)0x7fff001fef92 = t443;
    *(uint8_t*)0x7fff001fef91 = t444;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t445;
    *(uint8_t*)0x7fff001fef9e = t446;
    *(uint8_t*)0x7fff001fef9d = t447;
    *(uint8_t*)0x7fff001fef9c = t448;
    *(uint8_t*)0x7fff001fef9b = t449;
    *(uint8_t*)0x7fff001fef9a = t450;
    *(uint8_t*)0x7fff001fef99 = t451;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t452;
    *(uint8_t*)0x7fff001fefb6 = t453;
    *(uint8_t*)0x7fff001fefb5 = t454;
    *(uint8_t*)0x7fff001fefb4 = t455;
    *(uint8_t*)0x7fff001fefb3 = t456;
    *(uint8_t*)0x7fff001fefb2 = t457;
    *(uint8_t*)0x7fff001fefb1 = t458;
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

    // 0x14046f3c5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14009bad7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14009bae8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141502188: push rbp
    *(uint8_t*)0x7fff001fee37 = t431;
    *(uint8_t*)0x7fff001fee36 = t432;
    *(uint8_t*)0x7fff001fee35 = t433;
    *(uint8_t*)0x7fff001fee34 = t434;
    *(uint8_t*)0x7fff001fee33 = t435;
    *(uint8_t*)0x7fff001fee32 = t436;
    *(uint8_t*)0x7fff001fee31 = t437;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141502197: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x29;
    *(uint8_t*)0x7fff001fed66 = 0x4c;
    *(uint8_t*)0x7fff001fed65 = 0xa6;
    *(uint8_t*)0x7fff001fed64 = 0x71;
    *(uint8_t*)0x7fff001fed63 = 0x1f;
    *(uint8_t*)0x7fff001fed62 = 0xaf;
    *(uint8_t*)0x7fff001fed61 = 0x65;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x1415021a3: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t459;
    *(uint8_t*)0x7fff001fedb6 = t460;
    *(uint8_t*)0x7fff001fedb5 = t461;
    *(uint8_t*)0x7fff001fedb4 = t462;
    *(uint8_t*)0x7fff001fedb3 = t463;
    *(uint8_t*)0x7fff001fedb2 = t464;
    *(uint8_t*)0x7fff001fedb1 = t465;
    *(uint64_t*)0x7fff001fedb0 = v2805;

    // 0x1415021b4: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t466;
    *(uint8_t*)0x7fff001fed7e = t467;
    *(uint8_t*)0x7fff001fed7d = t468;
    *(uint8_t*)0x7fff001fed7c = t469;
    *(uint8_t*)0x7fff001fed7b = t470;
    *(uint8_t*)0x7fff001fed7a = t471;
    *(uint8_t*)0x7fff001fed79 = t472;
    *(uint64_t*)0x7fff001fed78 = v2820;

    // 0x1415021cf: cmp r14, rax
    *(bytes<0>*)<sym> = 0x35e9d35719388cff;

    // 0x1415021d5: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2852;

    // 0x1415021e8: cmp r14, rax
    *(bytes<0>*)<sym> = 0x35e9d35719388d00;

    // 0x1415021ef: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2882;

    // 0x14150221f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t473;
    *(uint8_t*)0x7fff001fedde = t474;
    *(uint8_t*)0x7fff001feddd = t475;
    *(uint8_t*)0x7fff001feddc = t476;
    *(uint8_t*)0x7fff001feddb = t477;
    *(uint8_t*)0x7fff001fedda = t478;
    *(uint8_t*)0x7fff001fedd9 = t479;
    *(uint64_t*)0x7fff001fedd8 = v2926;

    // 0x141502228: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t480;
    *(uint8_t*)0x7fff001fee0e = t481;
    *(uint8_t*)0x7fff001fee0d = t482;
    *(uint8_t*)0x7fff001fee0c = t483;
    *(uint8_t*)0x7fff001fee0b = t484;
    *(uint8_t*)0x7fff001fee0a = t485;
    *(uint8_t*)0x7fff001fee09 = t486;
    *(uint64_t*)0x7fff001fee08 = v2939;

    // 0x141502234: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t487;
    *(uint8_t*)0x7fff001fedfe = t488;
    *(uint8_t*)0x7fff001fedfd = t489;
    *(uint8_t*)0x7fff001fedfc = t490;
    *(uint8_t*)0x7fff001fedfb = t491;
    *(uint8_t*)0x7fff001fedfa = t492;
    *(uint8_t*)0x7fff001fedf9 = t493;
    *(uint64_t*)0x7fff001fedf8 = v2952;

    // 0x141502248: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v2967;

    // 0x141502257: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2980;

    // 0x141502263: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t494;
    *(uint8_t*)0x7fff001fed86 = t495;
    *(uint8_t*)0x7fff001fed85 = t496;
    *(uint8_t*)0x7fff001fed84 = t497;
    *(uint8_t*)0x7fff001fed83 = t498;
    *(uint8_t*)0x7fff001fed82 = t499;
    *(uint8_t*)0x7fff001fed81 = t500;
    *(uint64_t*)0x7fff001fed80 = v2993;

    // 0x141502272: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t501;
    *(uint8_t*)0x7fff001fed76 = t502;
    *(uint8_t*)0x7fff001fed75 = t503;
    *(uint8_t*)0x7fff001fed74 = t504;
    *(uint8_t*)0x7fff001fed73 = t505;
    *(uint8_t*)0x7fff001fed72 = t506;
    *(uint8_t*)0x7fff001fed71 = t507;
    *(uint64_t*)0x7fff001fed70 = v3006;

    // 0x141502281: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t508;
    *(uint8_t*)0x7fff001fed0e = t509;
    *(uint8_t*)0x7fff001fed0d = t510;
    *(uint8_t*)0x7fff001fed0c = t511;
    *(uint8_t*)0x7fff001fed0b = t512;
    *(uint8_t*)0x7fff001fed0a = t513;
    *(uint8_t*)0x7fff001fed09 = t514;
    *(uint64_t*)0x7fff001fed08 = v3019;

    // 0x14150229e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415022a1: adc esi, r8d
    *(bytes<0>*)<sym> = t515;

    // 0x1415022df: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v3101;

    // 0x1415022e9: mov qword ptr [rdx + r11], rsi
    *(uint8_t*)0x7fff001feda7 = t516;
    *(uint8_t*)0x7fff001feda6 = t517;
    *(uint8_t*)0x7fff001feda5 = t518;
    *(uint8_t*)0x7fff001feda4 = t519;
    *(uint8_t*)0x7fff001feda3 = t520;
    *(uint8_t*)0x7fff001feda2 = t521;
    *(uint8_t*)0x7fff001feda1 = t522;
    *(uint64_t*)0x7fff001feda0 = v3083;

    // 0x141502305: mov qword ptr [r9 + rsi], r8
    *(uint8_t*)0x7fff001feda7 = t523;
    *(uint8_t*)0x7fff001feda6 = t524;
    *(uint8_t*)0x7fff001feda5 = t525;
    *(uint8_t*)0x7fff001feda4 = t526;
    *(uint8_t*)0x7fff001feda3 = t527;
    *(uint8_t*)0x7fff001feda2 = t528;
    *(uint8_t*)0x7fff001feda1 = t529;
    *(uint64_t*)0x7fff001feda0 = v3177;

    // 0x141502322: cmp r8, 8
    *(bytes<0>*)<sym> = t530;

    // 0x141502326: adc esi, 0
    *(bytes<0>*)<sym> = t531;

    // 0x14150235a: mov qword ptr [rdx + r11], rsi
    *(uint8_t*)0x7fff001feda7 = t532;
    *(uint8_t*)0x7fff001feda6 = t533;
    *(uint8_t*)0x7fff001feda5 = t534;
    *(uint8_t*)0x7fff001feda4 = t535;
    *(uint8_t*)0x7fff001feda3 = t536;
    *(uint8_t*)0x7fff001feda2 = t537;
    *(uint8_t*)0x7fff001feda1 = t538;
    *(uint64_t*)0x7fff001feda0 = v3248;

    // 0x141502386: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xf55af6ad6905fe4a;

    // 0x1415023a7: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t539;
    *(uint8_t*)0x7fff001fee1e = t540;
    *(uint8_t*)0x7fff001fee1d = t541;
    *(uint8_t*)0x7fff001fee1c = t542;
    *(uint8_t*)0x7fff001fee1b = t543;
    *(uint8_t*)0x7fff001fee1a = t544;
    *(uint8_t*)0x7fff001fee19 = t545;
    *(uint64_t*)0x7fff001fee18 = v3371;

    // 0x1415023b2: cmp rsi, 0x38
    *(bytes<0>*)<sym> = t546;

    // 0x1415023b6: adc r8d, 0
    *(bytes<0>*)<sym> = t547;

    // 0x1415023cc: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t548;
    *(uint8_t*)0x7fff001fed1e = t549;
    *(uint8_t*)0x7fff001fed1d = t550;
    *(uint8_t*)0x7fff001fed1c = t551;
    *(uint8_t*)0x7fff001fed1b = t552;
    *(uint8_t*)0x7fff001fed1a = t553;
    *(uint8_t*)0x7fff001fed19 = t554;
    *(uint64_t*)0x7fff001fed18 = v3433;

    // 0x1415023f2: cmp r11, 1
    *(bytes<0>*)<sym> = t555;

    // 0x1415023f6: adc edx, 0
    *(bytes<0>*)<sym> = t556;

    // 0x14150240e: mov qword ptr [r8 + rsi], r11
    *(uint8_t*)0x7fff001feda7 = t557;
    *(uint8_t*)0x7fff001feda6 = t558;
    *(uint8_t*)0x7fff001feda5 = t559;
    *(uint8_t*)0x7fff001feda4 = t560;
    *(uint8_t*)0x7fff001feda3 = t561;
    *(uint8_t*)0x7fff001feda2 = t562;
    *(uint8_t*)0x7fff001feda1 = t563;
    *(uint64_t*)0x7fff001feda0 = v3523;

    // 0x141502462: cmp r14, r8
    *(bytes<0>*)<sym> = 0xcd29e2438ac004a;

    // 0x141502468: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3620;

    // 0x141502472: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v3429;

    // 0x141502481: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = v3532;
    *(uint8_t*)0x7fff001fedce = v3533;
    *(uint8_t*)0x7fff001fedcd = v3534;
    *(uint8_t*)0x7fff001fedcc = v3535;
    *(uint8_t*)0x7fff001fedcb = v3536;
    *(uint8_t*)0x7fff001fedca = v3537;
    *(uint8_t*)0x7fff001fedc9 = v3538;
    *(uint64_t*)0x7fff001fedc8 = v3664;

    // 0x141502496: cmp rdx, r9
    *(bytes<0>*)<sym> = t564;

    // 0x14150249d: adc eax, 0
    *(bytes<0>*)<sym> = t565;

    // 0x1415024cc: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t566;
    *(uint8_t*)0x7fff001fede6 = t567;
    *(uint8_t*)0x7fff001fede5 = t568;
    *(uint8_t*)0x7fff001fede4 = t569;
    *(uint8_t*)0x7fff001fede3 = t570;
    *(uint8_t*)0x7fff001fede2 = t571;
    *(uint8_t*)0x7fff001fede1 = t572;
    *(uint64_t*)0x7fff001fede0 = v3755;

    // 0x1415024d0: cmp r8, rdx
    *(bytes<0>*)<sym> = t573;

    // 0x1415024d3: mov edx, edi
    *(bytes<0>*)<sym> = t574;

    // 0x1415024d5: adc edx, 0
    *(bytes<0>*)<sym> = t575;

    // 0x141502509: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141502516: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3872;

    // 0x14150252a: mov qword ptr [rax + rsi], r8
    *(uint8_t*)0x7fff001feda7 = t576;
    *(uint8_t*)0x7fff001feda6 = t577;
    *(uint8_t*)0x7fff001feda5 = t578;
    *(uint8_t*)0x7fff001feda4 = t579;
    *(uint8_t*)0x7fff001feda3 = t580;
    *(uint8_t*)0x7fff001feda2 = t581;
    *(uint8_t*)0x7fff001feda1 = t582;
    *(uint64_t*)0x7fff001feda0 = v3906;

    // 0x141502566: movzx edx, byte ptr [rcx + rax]
    *(bytes<0>*)<sym> = t583;

    // 0x14150257a: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x9b;
    *(uint8_t*)0x7fff001fedd6 = 0x1d;
    *(uint8_t*)0x7fff001fedd5 = 0x64;
    *(uint8_t*)0x7fff001fedd4 = 0x9b;
    *(uint8_t*)0x7fff001fedd3 = 0x34;
    *(uint8_t*)0x7fff001fedd2 = 0x29;
    *(uint8_t*)0x7fff001fedd1 = 0x68;
    *(uint64_t*)0x7fff001fedd0 = v2833;

    // 0x1415025ab: cmp r14, 0x40
    *(bytes<0>*)<sym> = t584;

    // 0x1415025b3: adc ecx, 0
    *(bytes<0>*)<sym> = t585;

    // 0x1415025e4: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x14150265e: sub eax, ecx
    *(bytes<0>*)<sym> = t586;

    // 0x14150267b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4302;

    // 0x1415026c5: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4389;

    // 0x1415026e4: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t587;
    *(uint8_t*)0x7fff001fed5e = t588;
    *(uint8_t*)0x7fff001fed5d = t589;
    *(uint8_t*)0x7fff001fed5c = t590;
    *(uint8_t*)0x7fff001fed5b = t591;
    *(uint8_t*)0x7fff001fed5a = t592;
    *(uint8_t*)0x7fff001fed59 = t593;
    *(uint64_t*)0x7fff001fed58 = v4317;

    // 0x141502703: mov dword ptr [r14 + rsi], eax
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint32_t*)0x7fff001ff0cc = 0x0;

    // 0x14150271d: cmp r12, rax
    *(bytes<0>*)<sym> = t594;

    // 0x141502723: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4513;

    // 0x141502732: and eax, r8d
    *(bytes<0>*)<sym> = t595;

    // 0x141502735: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t596;
    *(uint8_t*)0x7fff001fedbe = t597;
    *(uint8_t*)0x7fff001fedbd = t598;
    *(uint8_t*)0x7fff001fedbc = t599;
    *(uint8_t*)0x7fff001fedbb = t600;
    *(uint8_t*)0x7fff001fedba = t601;
    *(uint8_t*)0x7fff001fedb9 = t602;
    *(uint64_t*)0x7fff001fedb8 = v4531;

    // 0x1415027f1: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3904;

    // 0x1415027f5: cmp rcx, 0x58
    *(bytes<0>*)<sym> = t603;

    // 0x1415027fd: adc edx, 0
    *(bytes<0>*)<sym> = t604;

    // 0x1415028bb: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t605;
    *(uint8_t*)0x7fff001fed2e = t606;
    *(uint8_t*)0x7fff001fed2d = t607;
    *(uint8_t*)0x7fff001fed2c = t608;
    *(uint8_t*)0x7fff001fed2b = t609;
    *(uint8_t*)0x7fff001fed2a = t610;
    *(uint8_t*)0x7fff001fed29 = t611;
    *(uint64_t*)0x7fff001fed28 = v4997;

    // 0x141502901: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t612;
    *(uint8_t*)0x7fff001fed36 = t613;
    *(uint8_t*)0x7fff001fed35 = t614;
    *(uint8_t*)0x7fff001fed34 = t615;
    *(uint8_t*)0x7fff001fed33 = t616;
    *(uint8_t*)0x7fff001fed32 = t617;
    *(uint8_t*)0x7fff001fed31 = t618;
    *(uint64_t*)0x7fff001fed30 = v5077;

    // 0x14150290c: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5097;

    // 0x14150291f: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14150292b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5135;

    // 0x14150296f: mov qword ptr [rax + rsi], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x6e;
    *(uint64_t*)0x7fff001ff008 = v4728;

    // 0x141502990: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t619;
    *(uint8_t*)0x7fff001fed3e = t620;
    *(uint8_t*)0x7fff001fed3d = t621;
    *(uint8_t*)0x7fff001fed3c = t622;
    *(uint8_t*)0x7fff001fed3b = t623;
    *(uint8_t*)0x7fff001fed3a = t624;
    *(uint8_t*)0x7fff001fed39 = t625;
    *(uint64_t*)0x7fff001fed38 = v5258;

    // 0x14150299f: movzx eax, sil
    *(bytes<0>*)<sym> = t626;
    *(bytes<0>*)<sym> = t627;

    // 0x1415029a3: and ecx, eax
    *(bytes<0>*)<sym> = t628;

    // 0x1415029a8: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t629;
    *(uint8_t*)0x7fff001fee26 = t630;
    *(uint8_t*)0x7fff001fee25 = t631;
    *(uint8_t*)0x7fff001fee24 = t632;
    *(uint8_t*)0x7fff001fee23 = t633;
    *(uint8_t*)0x7fff001fee22 = t634;
    *(uint8_t*)0x7fff001fee21 = t635;
    *(uint64_t*)0x7fff001fee20 = v5285;

    // 0x141502afc: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5685;

    // 0x141502b18: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5713;

    // 0x141502b4e: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x1f;
    *(uint8_t*)0x7fff001fed46 = 0x40;
    *(uint8_t*)0x7fff001fed45 = 0x2d;
    *(uint8_t*)0x7fff001fed44 = 0x5c;
    *(uint8_t*)0x7fff001fed43 = 0x90;
    *(uint8_t*)0x7fff001fed42 = 0x71;
    *(uint8_t*)0x7fff001fed41 = 0x90;
    *(uint64_t*)0x7fff001fed40 = v5784;

    // 0x141502cbb: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t636;
    *(uint8_t*)0x7fff001fedf6 = t637;
    *(uint8_t*)0x7fff001fedf5 = t638;
    *(uint8_t*)0x7fff001fedf4 = t639;
    *(uint8_t*)0x7fff001fedf3 = t640;
    *(uint8_t*)0x7fff001fedf2 = t641;
    *(uint8_t*)0x7fff001fedf1 = t642;
    *(uint64_t*)0x7fff001fedf0 = v6208;

    // 0x141502cf9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t643;
    *(uint8_t*)0x7fff001fee16 = t644;
    *(uint8_t*)0x7fff001fee15 = t645;
    *(uint8_t*)0x7fff001fee14 = t646;
    *(uint8_t*)0x7fff001fee13 = t647;
    *(uint8_t*)0x7fff001fee12 = t648;
    *(uint8_t*)0x7fff001fee11 = t649;
    *(uint64_t*)0x7fff001fee10 = v6300;

    // 0x141502d97: cmp rdx, rcx
    *(bytes<0>*)<sym> = t650;

    // 0x141502d9a: adc eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t651;

    // 0x141502e3e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6696;

    // 0x141502e45: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6714;

    // 0x141502e50: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t652;
    *(uint8_t*)0x7fff001fedb6 = t653;
    *(uint8_t*)0x7fff001fedb5 = t654;
    *(uint8_t*)0x7fff001fedb4 = t655;
    *(uint8_t*)0x7fff001fedb3 = t656;
    *(uint8_t*)0x7fff001fedb2 = t657;
    *(uint8_t*)0x7fff001fedb1 = t658;
    *(uint64_t*)0x7fff001fedb0 = v6736;

    // 0x141502e8f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t659;
    *(uint8_t*)0x7fff001fedde = t660;
    *(uint8_t*)0x7fff001feddd = t661;
    *(uint8_t*)0x7fff001feddc = t662;
    *(uint8_t*)0x7fff001feddb = t663;
    *(uint8_t*)0x7fff001fedda = t664;
    *(uint8_t*)0x7fff001fedd9 = t665;
    *(uint64_t*)0x7fff001fedd8 = v6812;

    // 0x141502ec3: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v6881;

    // 0x141503164: mov qword ptr [r8], rbx
    *(uint8_t*)0x7fff001fee47 = t666;
    *(uint8_t*)0x7fff001fee46 = t667;
    *(uint8_t*)0x7fff001fee45 = t668;
    *(uint8_t*)0x7fff001fee44 = t669;
    *(uint8_t*)0x7fff001fee43 = t670;
    *(uint8_t*)0x7fff001fee42 = t671;
    *(uint8_t*)0x7fff001fee41 = t672;
    *(uint64_t*)0x7fff001fee40 = v7665;

    // 0x14150316b: mov qword ptr [r8 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t673;
    *(uint8_t*)0x7fff001fee4e = t674;
    *(uint8_t*)0x7fff001fee4d = t675;
    *(uint8_t*)0x7fff001fee4c = t676;
    *(uint8_t*)0x7fff001fee4b = t677;
    *(uint8_t*)0x7fff001fee4a = t678;
    *(uint8_t*)0x7fff001fee49 = t679;
    *(uint64_t*)0x7fff001fee48 = v7678;

    // 0x141503173: mov qword ptr [r8 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t680;
    *(uint8_t*)0x7fff001fee76 = t681;
    *(uint8_t*)0x7fff001fee75 = t682;
    *(uint8_t*)0x7fff001fee74 = t683;
    *(uint8_t*)0x7fff001fee73 = t684;
    *(uint8_t*)0x7fff001fee72 = t685;
    *(uint8_t*)0x7fff001fee71 = t686;
    *(uint64_t*)0x7fff001fee70 = v7691;

    // 0x14150317b: mov qword ptr [r8 + 0x48], rbx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7704;

    // 0x14150317f: mov qword ptr [r8 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t687;
    *(uint8_t*)0x7fff001feece = t688;
    *(uint8_t*)0x7fff001feecd = t689;
    *(uint8_t*)0x7fff001feecc = t690;
    *(uint8_t*)0x7fff001feecb = t691;
    *(uint8_t*)0x7fff001feeca = t692;
    *(uint8_t*)0x7fff001feec9 = t693;
    *(uint64_t*)0x7fff001feec8 = v7413;

    // 0x141503186: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t694;
    *(uint8_t*)0x7fff001fef36 = t695;
    *(uint8_t*)0x7fff001fef35 = t696;
    *(uint8_t*)0x7fff001fef34 = t697;
    *(uint8_t*)0x7fff001fef33 = t698;
    *(uint8_t*)0x7fff001fef32 = t699;
    *(uint8_t*)0x7fff001fef31 = t700;
    *(uint64_t*)0x7fff001fef30 = v7548;

    // 0x14150318d: mov qword ptr [r8 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t701;
    *(uint8_t*)0x7fff001fef3e = t702;
    *(uint8_t*)0x7fff001fef3d = t703;
    *(uint8_t*)0x7fff001fef3c = t704;
    *(uint8_t*)0x7fff001fef3b = t705;
    *(uint8_t*)0x7fff001fef3a = t706;
    *(uint8_t*)0x7fff001fef39 = t707;
    *(uint64_t*)0x7fff001fef38 = v7620;

    // 0x1415031d5: mov qword ptr [r8 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t708;
    *(uint8_t*)0x7fff001fef96 = t709;
    *(uint8_t*)0x7fff001fef95 = t710;
    *(uint8_t*)0x7fff001fef94 = t711;
    *(uint8_t*)0x7fff001fef93 = t712;
    *(uint8_t*)0x7fff001fef92 = t713;
    *(uint8_t*)0x7fff001fef91 = t714;
    *(uint64_t*)0x7fff001fef90 = v7837;

    // 0x1415031f9: mov qword ptr [r8 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t715;
    *(uint8_t*)0x7fff001fef9e = t716;
    *(uint8_t*)0x7fff001fef9d = t717;
    *(uint8_t*)0x7fff001fef9c = t718;
    *(uint8_t*)0x7fff001fef9b = t719;
    *(uint8_t*)0x7fff001fef9a = t720;
    *(uint8_t*)0x7fff001fef99 = t721;
    *(uint64_t*)0x7fff001fef98 = v7868;

    // 0x141503269: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t722;
    *(uint8_t*)0x7fff001fefb6 = t723;
    *(uint8_t*)0x7fff001fefb5 = t724;
    *(uint8_t*)0x7fff001fefb4 = t725;
    *(uint8_t*)0x7fff001fefb3 = t726;
    *(uint8_t*)0x7fff001fefb2 = t727;
    *(uint8_t*)0x7fff001fefb1 = t728;
    *(uint64_t*)0x7fff001fefb0 = v8006;

    // 0x1415032f8: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xd9;
    *(uint8_t*)0x7fff001fefde = 0xe3;
    *(uint8_t*)0x7fff001fefdd = 0x69;
    *(uint8_t*)0x7fff001fefdc = 0xaa;
    *(uint8_t*)0x7fff001fefdb = 0xd5;
    *(uint8_t*)0x7fff001fefda = 0xe1;
    *(uint8_t*)0x7fff001fefd9 = 0xbc;
    *(uint64_t*)0x7fff001fefd8 = v8149;

    // 0x1403c5d38: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x5d;
    *(uint64_t*)0x7fff001fee38 = 0x1403c5d3d;

    // 0x1403c5d45: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x5d;
    *(uint64_t*)0x7fff001feff8 = 0x1403c5d49;

    // 0x140026e82: push rsi
    *(uint8_t*)0x7fff001feff7 = t729;
    *(uint8_t*)0x7fff001feff6 = t730;
    *(uint8_t*)0x7fff001feff5 = t731;
    *(uint8_t*)0x7fff001feff4 = t732;
    *(uint8_t*)0x7fff001feff3 = t733;
    *(uint8_t*)0x7fff001feff2 = t734;
    *(uint8_t*)0x7fff001feff1 = t735;
    *(uint64_t*)0x7fff001feff0 = v8428;

    // 0x140026e83: push rbx
    *(uint8_t*)0x7fff001fefef = t736;
    *(uint8_t*)0x7fff001fefee = t737;
    *(uint8_t*)0x7fff001fefed = t738;
    *(uint8_t*)0x7fff001fefec = t739;
    *(uint8_t*)0x7fff001fefeb = t740;
    *(uint8_t*)0x7fff001fefea = t741;
    *(uint8_t*)0x7fff001fefe9 = t742;
    *(uint64_t*)0x7fff001fefe8 = v8458;

    // 0x140026ef9: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x6e;
    *(uint64_t*)0x7fff001fefb8 = 0x140026efb;

    // 0xaea2c399aebe4ff2: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t743;
    *(uint8_t*)0x924e6ee55ca3286 = t743;

    // 0xaea2c399aebe4ff4: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t744;
    *(uint8_t*)0x924e6ee55ca3286 = t744;

    // 0xaea2c399aebe4ff6: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t745;
    *(uint8_t*)0x924e6ee55ca3286 = t745;

    // 0xaea2c399aebe4ff8: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t746;
    *(uint8_t*)0x924e6ee55ca3286 = t746;

    // 0xaea2c399aebe4ffa: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t747;
    *(uint8_t*)0x924e6ee55ca3286 = t747;

    // 0xaea2c399aebe4ffc: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t748;
    *(uint8_t*)0x924e6ee55ca3286 = t748;

    // 0xaea2c399aebe4ffe: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t749;
    *(uint8_t*)0x924e6ee55ca3286 = t749;

    // 0xaea2c399aebe5000: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t750;
    *(uint8_t*)0x924e6ee55ca3286 = t750;

    // 0xaea2c399aebe5002: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t751;
    *(uint8_t*)0x924e6ee55ca3286 = t751;

    // 0xaea2c399aebe5004: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t752;
    *(uint8_t*)0x924e6ee55ca3286 = t752;

    // 0xaea2c399aebe5006: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t753;
    *(uint8_t*)0x924e6ee55ca3286 = t753;

    // 0xaea2c399aebe5008: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t754;
    *(uint8_t*)0x924e6ee55ca3286 = t754;

    // 0xaea2c399aebe500a: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t755;
    *(uint8_t*)0x924e6ee55ca3286 = t755;

    // 0xaea2c399aebe500c: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t756;
    *(uint8_t*)0x924e6ee55ca3286 = t756;

    // 0xaea2c399aebe500e: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t757;
    *(uint8_t*)0x924e6ee55ca3286 = t757;

    // 0xaea2c399aebe5010: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t758;
    *(uint8_t*)0x924e6ee55ca3286 = t758;

    // 0xaea2c399aebe5012: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t759;
    *(uint8_t*)0x924e6ee55ca3286 = t759;

    // 0xaea2c399aebe5014: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t760;
    *(uint8_t*)0x924e6ee55ca3286 = t760;

    // 0xaea2c399aebe5016: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t761;
    *(uint8_t*)0x924e6ee55ca3286 = t761;

    // 0xaea2c399aebe5018: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t762;
    *(uint8_t*)0x924e6ee55ca3286 = t762;

    // 0xaea2c399aebe501a: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t763;
    *(uint8_t*)0x924e6ee55ca3286 = t763;

    // 0xaea2c399aebe501c: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t764;
    *(uint8_t*)0x924e6ee55ca3286 = t764;

    // 0xaea2c399aebe501e: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t765;
    *(uint8_t*)0x924e6ee55ca3286 = t765;

    // 0xaea2c399aebe5020: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t766;
    *(uint8_t*)0x924e6ee55ca3286 = t766;

    // 0xaea2c399aebe5022: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t767;
    *(uint8_t*)0x924e6ee55ca3286 = t767;

    // 0xaea2c399aebe5024: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t768;
    *(uint8_t*)0x924e6ee55ca3286 = t768;

    // 0xaea2c399aebe5026: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t769;
    *(uint8_t*)0x924e6ee55ca3286 = t769;

    // 0xaea2c399aebe5028: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t770;
    *(uint8_t*)0x924e6ee55ca3286 = t770;

    // 0xaea2c399aebe502a: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t771;
    *(uint8_t*)0x924e6ee55ca3286 = t771;

    // 0xaea2c399aebe502c: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t772;
    *(uint8_t*)0x924e6ee55ca3286 = t772;

    // 0xaea2c399aebe502e: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t773;
    *(uint8_t*)0x924e6ee55ca3286 = t773;

    // 0xaea2c399aebe5030: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t774;
    *(uint8_t*)0x924e6ee55ca3286 = t774;

    // 0xaea2c399aebe5032: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t775;
    *(uint8_t*)0x924e6ee55ca3286 = t775;

    // 0xaea2c399aebe5034: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t776;
    *(uint8_t*)0x924e6ee55ca3286 = t776;

    // 0xaea2c399aebe5036: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t777;
    *(uint8_t*)0x924e6ee55ca3286 = t777;

    // 0xaea2c399aebe5038: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t778;
    *(uint8_t*)0x924e6ee55ca3286 = t778;

    // 0xaea2c399aebe503a: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t779;
    *(uint8_t*)0x924e6ee55ca3286 = t779;

    // 0xaea2c399aebe503c: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t780;
    *(uint8_t*)0x924e6ee55ca3286 = t780;

    // 0xaea2c399aebe503e: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t781;
    *(uint8_t*)0x924e6ee55ca3286 = t781;

    // 0xaea2c399aebe5040: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t782;
    *(uint8_t*)0x924e6ee55ca3286 = t782;

    // 0xaea2c399aebe5042: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t783;
    *(uint8_t*)0x924e6ee55ca3286 = t783;

    // 0xaea2c399aebe5044: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t784;
    *(uint8_t*)0x924e6ee55ca3286 = t784;

    // 0xaea2c399aebe5046: add byte ptr [rax], al
    *(uint8_t*)0x924e6ee55ca3286 = t785;
    *(uint8_t*)0x924e6ee55ca3286 = t785;
```
