# Devirtualized pseudocode — chain driver_1404916b9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404916b9` |
| seed | `0x2e8dab1986407716` |
| insns_emulated | `4000` |
| expected_insns | `1417` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2964be8cffc68380` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1297 |
| raw mem_writes | 6565 |
| stmts after lifting | 2900 |
| constant-only writes before fold | 1572 |
| constant-only writes after fold  | 1572 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 847 |
| CSE duplicate RHS avoided | 75 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.97 |

## Final register state (meta.final_regs)

```
   rax = 0x2964be8cffc66fce
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2964be8cffc68382
```

## CSE common sub-expressions

```
    t1 = (v3447 + v3434)
    t2 = (v3449 + v3425)
    t3 = (v3480 ^ v3478)
    t4 = (v3482 * v3478)
    t5 = (v3493 >> 0x3c)
    t6 = (v3502 >> 0x20)
    t7 = (v3504 >> (zext<64>(extract<7:0>(v3495)) & 0x3f))
    t8 = (v3511 ^ v3489)
    t9 = (v3527 ^ v3525)
   t10 = (v3529 * v3525)
   t11 = (v3540 >> 0x3c)
   t12 = (v3549 >> 0x20)
   t13 = (v3551 >> (zext<64>(extract<7:0>(v3542)) & 0x3f))
   t14 = (v3518 * v3478)
   t15 = (v3558 ^ v3536)
   t16 = (v3569 * v3525)
   t17 = (v3576 ^ v3565)
   t18 = (v3587 ^ v3580)
   t19 = concat(0x0, ((v3601 == 0) ? 0x1 : 0x0))
   t20 = (v3629 ^ v3627)
   t21 = (v3642 * v3627)
   t22 = (v3653 >> 0x3c)
   t23 = (v3662 >> 0x20)
   t24 = (v3664 >> (zext<64>(extract<7:0>(v3655)) & 0x3f))
   t25 = (v3671 ^ v3649)
   t26 = (v3678 * v3627)
   t27 = (v3685 ^ v3565)
   t28 = (v3707 ^ v3689)
   t29 = concat(0x0, ((v3721 == 0) ? 0x1 : 0x0))
   t30 = (v3738 ^ v3736)
   t31 = (v3740 * v3736)
   t32 = (v3751 >> 0x3c)
   t33 = (v3760 >> 0x20)
   t34 = (v3762 >> (zext<64>(extract<7:0>(v3753)) & 0x3f))
   t35 = (v3769 ^ v3747)
   t36 = (v3776 * v3736)
   t37 = (v3783 ^ v3565)
   t38 = concat(0x0, ((v3816 == 1) ? 0x1 : 0x0))
   t39 = concat(0x0, ((v3816 == 0) ? 0x1 : 0x0))
   t40 = (v3837 ^ v3835)
   t41 = (v3839 * v3835)
   t42 = (v3850 >> 0x3c)
   t43 = (v3859 >> 0x20)
   t44 = (v3861 >> (zext<64>(extract<7:0>(v3852)) & 0x3f))
   t45 = (v3868 ^ v3846)
   t46 = (v3875 * v3835)
   t47 = (v3888 ^ v3886)
   t48 = (v3890 * v3886)
   t49 = (v3901 >> 0x3c)
   t50 = (v3910 >> 0x20)
   t51 = (v3912 >> (zext<64>(extract<7:0>(v3903)) & 0x3f))
   t52 = (v3919 ^ v3897)
   t53 = (v3926 * v3886)
   t54 = (v3933 ^ v3882)
   t55 = (v3975 ^ v3968)
   t56 = concat(0x0, ((v3989 == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v4004)
   t58 = (v4016 ^ v4014)
   t59 = (v4029 * v4014)
   t60 = (v4040 >> 0x3c)
   t61 = (v4049 >> 0x20)
   t62 = (v4051 >> (zext<64>(extract<7:0>(v4042)) & 0x3f))
   t63 = (v4058 ^ v4036)
   t64 = (v4065 * v4014)
   t65 = (v4072 ^ v3882)
   t66 = (v4083 ^ v4076)
   t67 = concat(0x0, ((v4097 == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v4112)
   t69 = (v3833 ^ v4122)
   t70 = (v4124 * v4122)
   t71 = (v4135 >> 0x3c)
   t72 = (v4144 >> 0x20)
   t73 = (v4146 >> (zext<64>(extract<7:0>(v4137)) & 0x3f))
   t74 = (v4153 ^ v4131)
   t75 = (v4160 * v4122)
   t76 = (v4167 ^ v3882)
   t77 = concat(extract<63:8>(v4178), (((v4097 == 1) ? 0x1 : 0x0) & ((v3989 == 1) ? 0x1 : 0x0)))
   t78 = (v4187 ^ v4171)
   t79 = concat(0x0, ((v4201 == 1) ? 0x1 : 0x0))
   t80 = (v4227 ^ v4225)
   t81 = (v4231 * v4225)
   t82 = (v4242 >> 0x3c)
   t83 = (v4251 >> 0x20)
   t84 = (v4253 >> (zext<64>(extract<7:0>(v4244)) & 0x3f))
   t85 = (v4260 ^ v4238)
   t86 = (v4267 * v4225)
   t87 = (v4293 ^ v4278)
   t88 = (v4295 * v4278)
   t89 = (v4306 >> 0x3c)
   t90 = (v4315 >> 0x20)
   t91 = (v4317 >> (zext<64>(extract<7:0>(v4308)) & 0x3f))
   t92 = (v4324 ^ v4302)
   t93 = (v4331 * v4278)
   t94 = zext<?>(v4345)
   t95 = zext<?>(v4355)
   t96 = zext<?>(v4363)
   t97 = (v4274 ^ v4342)
   t98 = concat(0x0, ((v4417 == 1) ? 0x1 : 0x0))
   t99 = (v4427 ^ v4425)
  t100 = (v4440 * v4425)
  t101 = (v4451 >> 0x3c)
  t102 = (v4460 >> 0x20)
  t103 = (v4462 >> (zext<64>(extract<7:0>(v4453)) & 0x3f))
  t104 = (v4469 ^ v4447)
  t105 = (v4476 * v4425)
  t106 = (v4483 ^ v4342)
  t107 = concat(extract<63:8>(v4342), ((v4515 == 1) ? 0x1 : 0x0))
  t108 = (v4525 ^ v4523)
  t109 = (v4527 * v4523)
  t110 = (v4538 >> 0x3c)
  t111 = (v4547 >> 0x20)
  t112 = (v4549 >> (zext<64>(extract<7:0>(v4540)) & 0x3f))
  t113 = (v4556 ^ v4534)
  t114 = (v4563 * v4523)
  t115 = (v4570 ^ v4494)
  t116 = concat(0x48a3118b194999, ((v4589 == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v4597)
  t118 = concat(extract<63:8>(v4598), (((v4515 == 1) ? 0x1 : 0x0) & ((v4417 == 1) ? 0x1 : 0x0)))
  t119 = concat(extract<63:8>(v4598), ((((v4515 == 1) ? 0x1 : 0x0) & ((v4417 == 1) ? 0x1 : 0x0)) & ((v4589 == 1) ? 0x1 : 0x0)))
  t120 = zext<?>(v4615)
  t121 = (v4661 ^ v4659)
  t122 = (v4663 * v4659)
  t123 = (v4674 >> 0x3c)
  t124 = (v4683 >> 0x20)
  t125 = (v4685 >> (zext<64>(extract<7:0>(v4676)) & 0x3f))
  t126 = (v4692 ^ v4670)
  t127 = (v4699 * v4659)
  t128 = (v4712 ^ v4710)
  t129 = (v4716 * v4710)
  t130 = (v4727 >> 0x3c)
  t131 = (v4736 >> 0x20)
  t132 = (v4738 >> (zext<64>(extract<7:0>(v4729)) & 0x3f))
  t133 = (v4745 ^ v4723)
  t134 = (v4752 * v4710)
  t135 = (v4759 ^ v4706)
  t136 = concat(0x0, ((v4805 == 1) ? 0x1 : 0x0))
  t137 = (v4818 ^ v4816)
  t138 = (v4831 * v4816)
  t139 = (v4842 >> 0x3c)
  t140 = (v4851 >> 0x20)
  t141 = (v4853 >> (zext<64>(extract<7:0>(v4844)) & 0x3f))
  t142 = (v4860 ^ v4838)
  t143 = (v4867 * v4816)
  t144 = zext<?>(v4878)
  t145 = (v4874 ^ v4706)
  t146 = concat(0x0, ((v4910 == 1) ? 0x1 : 0x0))
  t147 = (v4923 ^ v4921)
  t148 = (v4925 * v4921)
  t149 = (v4936 >> 0x3c)
  t150 = (v4945 >> 0x20)
  t151 = (v4947 >> (zext<64>(extract<7:0>(v4938)) & 0x3f))
  t152 = (v4954 ^ v4932)
  t153 = (v4961 * v4921)
  t154 = (v4968 ^ v4706)
  t155 = concat(0x0, ((v4987 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v5000)
  t157 = zext<?>(v5003)
  t158 = (v3831 | v3614)
  t159 = (v3734 | v5029)
  t160 = (v5133 * v5126)
  t161 = (v5139 + v5135)
  t162 = (v5848 ^ v5846)
  t163 = (v5850 * v5846)
  t164 = (v5861 >> 0x3c)
  t165 = (v5870 >> 0x20)
  t166 = (v5872 >> (zext<64>(extract<7:0>(v5863)) & 0x3f))
  t167 = (v5879 ^ v5857)
  t168 = (v5896 * v5846)
  t169 = (v5903 ^ v3565)
  t170 = (v5948 + v5907)
  t171 = (v5965 | v3596)
  t172 = concat(0x0, ((v5972 == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v5978)
  t174 = (v5950 * v5979)
  t175 = (v6072 - v6057)
  t176 = (v6096 - v6088)
  t177 = (v6106 + v6098)
  t178 = (v6120 ^ v6116)
  t179 = (v6122 * v6116)
  t180 = (v6133 >> 0x3c)
  t181 = (v6142 >> 0x20)
  t182 = (v6144 >> (zext<64>(extract<7:0>(v6135)) & 0x3f))
  t183 = (v6151 ^ v6129)
  t184 = (v6170 * v6116)
  t185 = (v6177 ^ v4342)
  t186 = (v6199 - v6162)
  t187 = (v6213 - v6162)
  t188 = (v6231 + v6223)
  t189 = (v6243 ^ v6241)
  t190 = (v6245 * v6241)
  t191 = (v6256 >> 0x3c)
  t192 = (v6265 >> 0x20)
  t193 = (v6267 >> (zext<64>(extract<7:0>(v6258)) & 0x3f))
  t194 = (v6274 ^ v6252)
  t195 = (v6281 * v6241)
  t196 = (v6288 ^ v4706)
  t197 = (v6326 - v6162)
  t198 = (v6352 - v6318)
  t199 = (v6374 + v6366)
  t200 = (v6318 + v6384)
  t201 = (v6413 + v6405)
  t202 = (v6446 * v6118)
  t203 = (v6448 - v6454)
  t204 = (v6456 * v5979)
  t205 = (v6464 + v6454)
  t206 = zext<?>(v6478)
  t207 = zext<?>(v6481)
  t208 = zext<?>(v6489)
  t209 = zext<?>(v6498)
  t210 = (0x37fa912c + v6499)
  t211 = (v6503 - v6490)
  t212 = concat(0x0, (((~(v6522) & ~(v6526)) == 1) ? 0x1 : 0x0))
  t213 = zext<?>(v6538)
  t214 = (v6539 << 0x29)
  t215 = (v6505 & v6554)
  t216 = (v6556 - v6468)
  t217 = (v6563 + v6547)
  t218 = (v6734 - v6583)
  t219 = -(v6583)
  t220 = (v6791 + v7077)
  t221 = (v6958 - v7613)
  t222 = (v7628 + v7620)
  t223 = (v7648 + v7697)
  t224 = (v7720 | v3984)
  t225 = (v7722 | v4196)
  t226 = concat(0x0, ((v7741 == 0) ? 0x1 : 0x0))
  t227 = (v7817 + v3434)
  t228 = (v6960 - v7824)
  t229 = (v7840 + v7832)
  t230 = (v7854 + v7824)
  t231 = (v7856 + v7850)
  t232 = (v7882 * v7890)
  t233 = (v7892 + v7880)
  t234 = (v8030 - v7938)
  t235 = (v8026 - v7938)
  t236 = (v8062 + v8052)
  t237 = -(v7938)
  t238 = (v8168 * v8170)
  t239 = (v8176 * v8172)
  t240 = (v8182 * v8172)
  t241 = (v8192 & v8188)
  t242 = (v8194 + v8194)
  t243 = (v8188 + v8190)
  t244 = (v8209 - v8201)
  t245 = (v8227 & v8229)
  t246 = (v8217 & v8229)
  t247 = (v8219 & v8229)
  t248 = (v8178 + v8170)
  t249 = (v8260 - v8170)
  t250 = (v8289 >> 0x29)
  t251 = (v8190 >> 0x28)
  t252 = zext<?>(v8305)
  t253 = concat(0x0, (((~(v8324) & ~(v8328)) == 1) ? 0x1 : 0x0))
  t254 = zext<?>(v8332)
  t255 = zext<?>(v8450)
  t256 = zext<?>(v8459)
  t257 = zext<?>(v8468)
  t258 = (v8469 << 0x29)
  t259 = (v8477 | v8245)
  t260 = (v8484 >> 0x22)
  t261 = (v8491 + v8262)
  t262 = (v7097 - v8170)
  t263 = (v8506 + v8184)
  t264 = zext<?>(v8656)
  t265 = zext<?>(v8661)
  t266 = concat(extract<63:8>(v8659), (((v4097 == 1) ? 0x1 : 0x0) & ((v4201 == 1) ? 0x1 : 0x0)))
  t267 = zext<?>(v8671)
  t268 = concat(extract<63:8>(v8659), ((((v4097 == 1) ? 0x1 : 0x0) & ((v4201 == 1) ? 0x1 : 0x0)) & ((v3989 == 1) ? 0x1 : 0x0)))
  t269 = concat(extract<63:8>(v8681), (v4344 & ((v4201 == 1) ? 0x1 : 0x0)))
  t270 = zext<?>(v8690)
  t271 = zext<?>(v8698)
  t272 = concat(extract<63:8>(v8681), ((v4344 & ((v4201 == 1) ? 0x1 : 0x0)) | 0x1))
  t273 = zext<?>(v8740)
  t274 = concat(0x0, (0x1 | ((((v4097 == 1) ? 0x1 : 0x0) & ((v4201 == 1) ? 0x1 : 0x0)) & ((v3989 == 1) ? 0x1 : 0x0))))
  t275 = zext<?>(v8756)
  t276 = concat(0x19142c, ((v4589 == 1) ? 0x1 : 0x0))
  t277 = concat(0x19142c, (((v4589 == 1) ? 0x1 : 0x0) & ((v4417 == 1) ? 0x1 : 0x0)))
  t278 = concat(0x0, ((v4515 == 1) ? 0x1 : 0x0))
  t279 = (v8924 + v6292)
  t280 = zext<?>(v8994)
  t281 = zext<?>(v8997)
  t282 = concat(extract<63:8>(v8995), (((v4910 == 1) ? 0x1 : 0x0) & ((v4805 == 1) ? 0x1 : 0x0)))
  t283 = zext<?>(v9007)
  t284 = zext<?>(v9010)
  t285 = concat(extract<63:8>(v9025), 0x0)
  t286 = zext<?>(v9041)
  t287 = concat(extract<63:8>(v9042), extract<7:0>((v8932 + v8902)))
  t288 = concat(extract<63:16>(v9042), 0x0)
  t289 = (v9113 + v6181)
  t290 = zext<?>(v9230)
  t291 = zext<?>(v9240)
  t292 = (v9121 >> 0x20)
  t293 = zext<?>(v9250)
  t294 = zext<?>(v9259)
  t295 = zext<?>(v9291)
  t296 = zext<?>(v9307)
  t297 = zext<?>(v9357)
  t298 = zext<?>(v9420)
  t299 = zext<?>(v9423)
  t300 = zext<?>(v9431)
  t301 = (v8932 >> 0x20)
  t302 = zext<?>(v9629)
  t303 = concat(extract<63:16>(v9709), 0x0)
  t304 = zext<?>(v9715)
  t305 = (v9871 + v5907)
  t306 = (v9902 * v9904)
  t307 = (v9910 * v9904)
  t308 = (v9916 + v9912)
  t309 = (v9938 + v9930)
  t310 = (v9960 + v9952)
  t311 = (v9982 + v9974)
  t312 = (v10004 + v9996)
  t313 = (v9906 + v5802)
  t314 = (v10066 + v10058)
  t315 = (v10068 + v6427)
  t316 = extract<63:56>(v2048)
  t317 = extract<55:48>(v2048)
  t318 = extract<47:40>(v2048)
  t319 = extract<39:32>(v2048)
  t320 = extract<31:24>(v2048)
  t321 = extract<23:16>(v2048)
  t322 = extract<15:8>(v2048)
  t323 = extract<63:56>(v2050)
  t324 = extract<55:48>(v2050)
  t325 = extract<47:40>(v2050)
  t326 = extract<39:32>(v2050)
  t327 = extract<31:24>(v2050)
  t328 = extract<23:16>(v2050)
  t329 = extract<15:8>(v2050)
  t330 = extract<63:56>(v2054)
  t331 = extract<55:48>(v2054)
  t332 = extract<47:40>(v2054)
  t333 = extract<39:32>(v2054)
  t334 = extract<31:24>(v2054)
  t335 = extract<23:16>(v2054)
  t336 = extract<15:8>(v2054)
  t337 = extract<63:56>(v2058)
  t338 = extract<55:48>(v2058)
  t339 = extract<47:40>(v2058)
  t340 = extract<39:32>(v2058)
  t341 = extract<31:24>(v2058)
  t342 = extract<23:16>(v2058)
  t343 = extract<15:8>(v2058)
  t344 = extract<63:56>(v2056)
  t345 = extract<55:48>(v2056)
  t346 = extract<47:40>(v2056)
  t347 = extract<39:32>(v2056)
  t348 = extract<31:24>(v2056)
  t349 = extract<23:16>(v2056)
  t350 = extract<15:8>(v2056)
  t351 = extract<63:56>(v2051)
  t352 = extract<55:48>(v2051)
  t353 = extract<47:40>(v2051)
  t354 = extract<39:32>(v2051)
  t355 = extract<31:24>(v2051)
  t356 = extract<23:16>(v2051)
  t357 = extract<15:8>(v2051)
  t358 = extract<63:56>(v2053)
  t359 = extract<55:48>(v2053)
  t360 = extract<47:40>(v2053)
  t361 = extract<39:32>(v2053)
  t362 = extract<31:24>(v2053)
  t363 = extract<23:16>(v2053)
  t364 = extract<15:8>(v2053)
  t365 = extract<63:56>(v2055)
  t366 = extract<55:48>(v2055)
  t367 = extract<47:40>(v2055)
  t368 = extract<39:32>(v2055)
  t369 = extract<31:24>(v2055)
  t370 = extract<23:16>(v2055)
  t371 = extract<15:8>(v2055)
  t372 = extract<63:56>(v2057)
  t373 = extract<55:48>(v2057)
  t374 = extract<47:40>(v2057)
  t375 = extract<39:32>(v2057)
  t376 = extract<31:24>(v2057)
  t377 = extract<23:16>(v2057)
  t378 = extract<15:8>(v2057)
  t379 = extract<63:56>(v2403)
  t380 = extract<55:48>(v2403)
  t381 = extract<47:40>(v2403)
  t382 = extract<39:32>(v2403)
  t383 = extract<31:24>(v2403)
  t384 = extract<23:16>(v2403)
  t385 = extract<15:8>(v2403)
  t386 = extract<63:56>(v2059)
  t387 = extract<55:48>(v2059)
  t388 = extract<47:40>(v2059)
  t389 = extract<39:32>(v2059)
  t390 = extract<31:24>(v2059)
  t391 = extract<23:16>(v2059)
  t392 = extract<15:8>(v2059)
  t393 = extract<63:56>(v2049)
  t394 = extract<55:48>(v2049)
  t395 = extract<47:40>(v2049)
  t396 = extract<39:32>(v2049)
  t397 = extract<31:24>(v2049)
  t398 = extract<23:16>(v2049)
  t399 = extract<15:8>(v2049)
  t400 = extract<63:56>(v3434)
  t401 = extract<55:48>(v3434)
  t402 = extract<47:40>(v3434)
  t403 = extract<39:32>(v3434)
  t404 = extract<31:24>(v3434)
  t405 = extract<23:16>(v3434)
  t406 = extract<15:8>(v3434)
  t407 = extract<63:56>(v3457)
  t408 = extract<55:48>(v3457)
  t409 = extract<47:40>(v3457)
  t410 = extract<39:32>(v3457)
  t411 = extract<31:24>(v3457)
  t412 = extract<23:16>(v3457)
  t413 = extract<15:8>(v3457)
  t414 = extract<63:56>(v3596)
  t415 = extract<55:48>(v3596)
  t416 = extract<47:40>(v3596)
  t417 = extract<39:32>(v3596)
  t418 = extract<31:24>(v3596)
  t419 = extract<23:16>(v3596)
  t420 = extract<15:8>(v3596)
  t421 = extract<63:56>(v3476)
  t422 = extract<55:48>(v3476)
  t423 = extract<47:40>(v3476)
  t424 = extract<39:32>(v3476)
  t425 = extract<31:24>(v3476)
  t426 = extract<23:16>(v3476)
  t427 = extract<15:8>(v3476)
  t428 = extract<63:56>(v3565)
  t429 = extract<55:48>(v3565)
  t430 = extract<47:40>(v3565)
  t431 = extract<39:32>(v3565)
  t432 = extract<31:24>(v3565)
  t433 = extract<23:16>(v3565)
  t434 = extract<15:8>(v3565)
  t435 = extract<63:56>(v3716)
  t436 = extract<55:48>(v3716)
  t437 = extract<47:40>(v3716)
  t438 = extract<39:32>(v3716)
  t439 = extract<31:24>(v3716)
  t440 = extract<23:16>(v3716)
  t441 = extract<15:8>(v3716)
  t442 = (v3787 - v3794)
  t443 = extract<63:56>(v3984)
  t444 = extract<55:48>(v3984)
  t445 = extract<47:40>(v3984)
  t446 = extract<39:32>(v3984)
  t447 = extract<31:24>(v3984)
  t448 = extract<23:16>(v3984)
  t449 = extract<15:8>(v3984)
  t450 = extract<31:0>(v4002)
  t451 = ((v3989 == 1) ? 0x1 : 0x0)
  t452 = extract<63:56>(v3833)
  t453 = extract<55:48>(v3833)
  t454 = extract<47:40>(v3833)
  t455 = extract<39:32>(v3833)
  t456 = extract<31:24>(v3833)
  t457 = extract<23:16>(v3833)
  t458 = extract<15:8>(v3833)
  t459 = extract<63:56>(v4092)
  t460 = extract<55:48>(v4092)
  t461 = extract<47:40>(v4092)
  t462 = extract<39:32>(v4092)
  t463 = extract<31:24>(v4092)
  t464 = extract<23:16>(v4092)
  t465 = extract<15:8>(v4092)
  t466 = extract<31:0>(v4110)
  t467 = ((v4097 == 1) ? 0x1 : 0x0)
  t468 = extract<63:56>(v4196)
  t469 = extract<55:48>(v4196)
  t470 = extract<47:40>(v4196)
  t471 = extract<39:32>(v4196)
  t472 = extract<31:24>(v4196)
  t473 = extract<23:16>(v4196)
  t474 = extract<15:8>(v4196)
  t475 = ((v4201 == 1) ? 0x1 : 0x0)
  t476 = extract<31:0>(v4214)
  t477 = (((v4097 == 1) ? 0x1 : 0x0) & ((v3989 == 1) ? 0x1 : 0x0))
  t478 = zext<?>(v4344)
  t479 = extract<31:24>(v4345)
  t480 = extract<23:16>(v4345)
  t481 = extract<15:8>(v4345)
  t482 = (v4345 & extract<31:0>(v4214))
  t483 = (v4355 | 0x1)
  t484 = (v4402 - v4409)
  t485 = ((v4417 == 1) ? 0x1 : 0x0)
  t486 = extract<63:56>(v4229)
  t487 = extract<55:48>(v4229)
  t488 = extract<47:40>(v4229)
  t489 = extract<39:32>(v4229)
  t490 = extract<31:24>(v4229)
  t491 = extract<23:16>(v4229)
  t492 = extract<15:8>(v4229)
  t493 = extract<63:56>(v4342)
  t494 = extract<55:48>(v4342)
  t495 = extract<47:40>(v4342)
  t496 = extract<39:32>(v4342)
  t497 = extract<31:24>(v4342)
  t498 = extract<23:16>(v4342)
  t499 = extract<15:8>(v4342)
  t500 = (v4487 - v4507)
  t501 = ((v4515 == 1) ? 0x1 : 0x0)
  t502 = (v4574 - v4581)
  t503 = ((v4589 == 1) ? 0x1 : 0x0)
  t504 = extract<31:0>(v4517)
  t505 = ((((v4515 == 1) ? 0x1 : 0x0) & ((v4417 == 1) ? 0x1 : 0x0)) & ((v4589 == 1) ? 0x1 : 0x0))
  t506 = zext<?>(v4614)
  t507 = (v4783 - v4790)
  t508 = ((v4805 == 1) ? 0x1 : 0x0)
  t509 = extract<31:0>(v4807)
  t510 = extract<63:56>(v4714)
  t511 = extract<55:48>(v4714)
  t512 = extract<47:40>(v4714)
  t513 = extract<39:32>(v4714)
  t514 = extract<31:24>(v4714)
  t515 = extract<23:16>(v4714)
  t516 = extract<15:8>(v4714)
  t517 = (v4888 - v4895)
  t518 = ((v4910 == 1) ? 0x1 : 0x0)
  t519 = extract<31:0>(v4912)
  t520 = (v4972 - v4979)
  t521 = ((v4987 == 1) ? 0x1 : 0x0)
  t522 = extract<31:0>(v4991)
  t523 = (v5000 & extract<31:0>(v4991))
  t524 = extract<63:56>(v5907)
  t525 = extract<55:48>(v5907)
  t526 = extract<47:40>(v5907)
  t527 = extract<39:32>(v5907)
  t528 = extract<31:24>(v5907)
  t529 = extract<23:16>(v5907)
  t530 = extract<15:8>(v5907)
  t531 = (extract<31:0>(v5976) & extract<31:0>(v5974))
  t532 = extract<63:56>(v5979)
  t533 = extract<55:48>(v5979)
  t534 = extract<47:40>(v5979)
  t535 = extract<39:32>(v5979)
  t536 = extract<31:24>(v5978)
  t537 = extract<23:16>(v5978)
  t538 = extract<15:8>(v5978)
  t539 = extract<63:56>(v6181)
  t540 = extract<55:48>(v6181)
  t541 = extract<47:40>(v6181)
  t542 = extract<39:32>(v6181)
  t543 = extract<31:24>(v6181)
  t544 = extract<23:16>(v6181)
  t545 = extract<15:8>(v6181)
  t546 = extract<63:56>(v6292)
  t547 = extract<55:48>(v6292)
  t548 = extract<47:40>(v6292)
  t549 = extract<39:32>(v6292)
  t550 = extract<31:24>(v6292)
  t551 = extract<23:16>(v6292)
  t552 = extract<15:8>(v6292)
  t553 = extract<63:56>(v6427)
  t554 = extract<55:48>(v6427)
  t555 = extract<47:40>(v6427)
  t556 = extract<39:32>(v6427)
  t557 = extract<31:24>(v6427)
  t558 = extract<23:16>(v6427)
  t559 = extract<15:8>(v6427)
  t560 = extract<31:0>(v6476)
  t561 = (v6478 & 0x37fa912c)
  t562 = (v6481 + v6481)
  t563 = (v6499 - v6501)
  t564 = (v6501 - v6505)
  t565 = (extract<31:0>(v6528) - zext<?>(v6532))
  t566 = extract<63:56>(v6736)
  t567 = extract<55:48>(v6736)
  t568 = extract<47:40>(v6736)
  t569 = extract<39:32>(v6736)
  t570 = extract<31:24>(v6736)
  t571 = extract<23:16>(v6736)
  t572 = extract<15:8>(v6736)
  t573 = extract<63:56>(v6770)
  t574 = extract<55:48>(v6770)
  t575 = extract<47:40>(v6770)
  t576 = extract<39:32>(v6770)
  t577 = extract<31:24>(v6770)
  t578 = extract<23:16>(v6770)
  t579 = extract<15:8>(v6770)
  t580 = extract<63:56>(v6962)
  t581 = extract<55:48>(v6962)
  t582 = extract<47:40>(v6962)
  t583 = extract<39:32>(v6962)
  t584 = extract<31:24>(v6962)
  t585 = extract<23:16>(v6962)
  t586 = extract<15:8>(v6962)
  t587 = extract<63:56>(v6977)
  t588 = extract<55:48>(v6977)
  t589 = extract<47:40>(v6977)
  t590 = extract<39:32>(v6977)
  t591 = extract<31:24>(v6977)
  t592 = extract<23:16>(v6977)
  t593 = extract<15:8>(v6977)
  t594 = extract<63:56>(v7590)
  t595 = extract<55:48>(v7590)
  t596 = extract<47:40>(v7590)
  t597 = extract<39:32>(v7590)
  t598 = extract<31:24>(v7590)
  t599 = extract<23:16>(v7590)
  t600 = extract<15:8>(v7590)
  t601 = extract<63:56>(v7701)
  t602 = extract<55:48>(v7701)
  t603 = extract<47:40>(v7701)
  t604 = extract<39:32>(v7701)
  t605 = extract<31:24>(v7701)
  t606 = extract<23:16>(v7701)
  t607 = extract<15:8>(v7701)
  t608 = extract<63:56>(v8129)
  t609 = extract<55:48>(v8129)
  t610 = extract<47:40>(v8129)
  t611 = extract<39:32>(v8129)
  t612 = extract<31:24>(v8129)
  t613 = extract<23:16>(v8129)
  t614 = extract<15:8>(v8129)
  t615 = (extract<31:0>(v8298) & 0x3395fe)
  t616 = (v8245 - v8238)
  t617 = (extract<31:0>(v8330) | v8305)
  t618 = (v8238 - v8231)
  t619 = extract<63:56>(v8350)
  t620 = extract<55:48>(v8350)
  t621 = extract<47:40>(v8350)
  t622 = extract<39:32>(v8350)
  t623 = extract<31:24>(v8350)
  t624 = extract<23:16>(v8350)
  t625 = extract<15:8>(v8350)
  t626 = extract<63:56>(v8363)
  t627 = extract<55:48>(v8363)
  t628 = extract<47:40>(v8363)
  t629 = extract<39:32>(v8363)
  t630 = extract<31:24>(v8363)
  t631 = extract<23:16>(v8363)
  t632 = extract<15:8>(v8363)
  t633 = extract<63:56>(v8376)
  t634 = extract<55:48>(v8376)
  t635 = extract<47:40>(v8376)
  t636 = extract<39:32>(v8376)
  t637 = extract<31:24>(v8376)
  t638 = extract<23:16>(v8376)
  t639 = extract<15:8>(v8376)
  t640 = extract<63:56>(v7864)
  t641 = extract<55:48>(v7864)
  t642 = extract<47:40>(v7864)
  t643 = extract<39:32>(v7864)
  t644 = extract<31:24>(v7864)
  t645 = extract<23:16>(v7864)
  t646 = extract<15:8>(v7864)
  t647 = extract<63:56>(v8413)
  t648 = extract<55:48>(v8413)
  t649 = extract<47:40>(v8413)
  t650 = extract<39:32>(v8413)
  t651 = extract<31:24>(v8413)
  t652 = extract<23:16>(v8413)
  t653 = extract<15:8>(v8413)
  t654 = extract<63:56>(v8164)
  t655 = extract<55:48>(v8164)
  t656 = extract<47:40>(v8164)
  t657 = extract<39:32>(v8164)
  t658 = extract<31:24>(v8164)
  t659 = extract<23:16>(v8164)
  t660 = extract<15:8>(v8164)
  t661 = (extract<31:0>(v8291) + zext<?>(v8342))
  t662 = (v8450 - v8332)
  t663 = (v8459 + 0x59caff)
  t664 = extract<63:56>(v8604)
  t665 = extract<55:48>(v8604)
  t666 = extract<47:40>(v8604)
  t667 = extract<39:32>(v8604)
  t668 = extract<31:24>(v8604)
  t669 = extract<23:16>(v8604)
  t670 = extract<15:8>(v8604)
  t671 = (v8671 & v8661)
  t672 = (v8656 & v8690)
  t673 = (0x1 | v8698)
  t674 = ((v4344 & ((v4201 == 1) ? 0x1 : 0x0)) | 0x1)
  t675 = zext<?>(v8755)
  t676 = (v8997 & v9007)
  t677 = extract<31:24>(v9010)
  t678 = extract<23:16>(v9010)
  t679 = extract<15:8>(v9010)
  t680 = extract<7:0>(v9010)
  t681 = extract<31:0>((v8932 + v8902))
  t682 = extract<31:0>((v9179 + v9121))
  t683 = extract<31:24>((v9179 + v9121))
  t684 = extract<23:16>((v9179 + v9121))
  t685 = extract<15:8>((v9179 + v9121))
  t686 = extract<7:0>((v9179 + v9121))
  t687 = extract<31:0>(v9121)
  t688 = extract<31:0>(v9243)
  t689 = (v9250 + 0x8cf1e7c9)
  t690 = (v9240 >> 0x8)
  t691 = (v9291 + 0x2c5712)
  t692 = extract<31:0>(v8932)
  t693 = (v9420 >> 0x8)
  t694 = (v9423 + 0x203f1d)
  t695 = (extract<31:0>(v9622) + 0x33ced55e)
  t696 = extract<31:0>(v9711)
  t697 = extract<63:56>(v9883)
  t698 = extract<55:48>(v9883)
  t699 = extract<47:40>(v9883)
  t700 = extract<39:32>(v9883)
  t701 = extract<31:24>(v9883)
  t702 = extract<23:16>(v9883)
  t703 = extract<15:8>(v9883)
  t704 = extract<7:0>(v10142)
  t705 = (0x2 * extract<7:0>(v10142))
  t706 = (0x3 * extract<7:0>(v10142))
  t707 = (0x4 * extract<7:0>(v10142))
  t708 = (0x5 * extract<7:0>(v10142))
  t709 = (0x6 * extract<7:0>(v10142))
  t710 = (0x7 * extract<7:0>(v10142))
  t711 = (0x8 * extract<7:0>(v10142))
  t712 = (0x9 * extract<7:0>(v10142))
  t713 = (0xa * extract<7:0>(v10142))
  t714 = (0xb * extract<7:0>(v10142))
  t715 = (0xc * extract<7:0>(v10142))
  t716 = (0xd * extract<7:0>(v10142))
  t717 = (0xe * extract<7:0>(v10142))
  t718 = (0xf * extract<7:0>(v10142))
  t719 = (0x10 * extract<7:0>(v10142))
  t720 = (0x11 * extract<7:0>(v10142))
  t721 = (0x12 * extract<7:0>(v10142))
  t722 = (0x13 * extract<7:0>(v10142))
  t723 = (0x14 * extract<7:0>(v10142))
  t724 = (0x15 * extract<7:0>(v10142))
  t725 = (0x16 * extract<7:0>(v10142))
  t726 = (0x17 * extract<7:0>(v10142))
  t727 = (0x18 * extract<7:0>(v10142))
  t728 = (0x19 * extract<7:0>(v10142))
  t729 = (0x1a * extract<7:0>(v10142))
  t730 = (0x1b * extract<7:0>(v10142))
  t731 = (0x1c * extract<7:0>(v10142))
  t732 = (0x1d * extract<7:0>(v10142))
  t733 = (0x1e * extract<7:0>(v10142))
  t734 = (0x1f * extract<7:0>(v10142))
  t735 = (0x20 * extract<7:0>(v10142))
  t736 = (0x21 * extract<7:0>(v10142))
  t737 = (0x22 * extract<7:0>(v10142))
  t738 = (0x23 * extract<7:0>(v10142))
  t739 = (0x24 * extract<7:0>(v10142))
  t740 = (0x25 * extract<7:0>(v10142))
  t741 = (0x26 * extract<7:0>(v10142))
  t742 = (0x27 * extract<7:0>(v10142))
  t743 = (0x28 * extract<7:0>(v10142))
  t744 = (0x29 * extract<7:0>(v10142))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140169c59: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c1365a: mov rbp, rsp
    rbp = v2770;

    // 0x140c13664: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140c1366c: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140c13678: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140c1369a: mov rdx, rcx
    rdx = v2818;

    // 0x140c1369d: mov r8, rcx
    r8 = v2818;

    // 0x140c136a0: xor rdx, rax
    rdx = v2820;

    // 0x140c136a7: mov rcx, rdx
    rcx = v2833;

    // 0x140c136ae: mov rsi, rdx
    rsi = v2833;

    // 0x140c136c2: mov r13, rcx
    r13 = v2864;

    // 0x140c136cf: mov rbx, rsi
    rbx = v2885;

    // 0x140c136dc: mov rdi, r8
    rdi = v2824;

    // 0x140c136df: mov r11, r8
    r11 = v2824;

    // 0x140c136e2: xor rdi, rsi
    rdi = v2894;

    // 0x140c136e9: mov rcx, rdi
    rcx = v2907;

    // 0x140c136f0: mov r8, rdi
    r8 = v2907;

    // 0x140c13715: mov r14, rbx
    r14 = v2946;

    // 0x140c1373c: mov rsi, r11
    rsi = v2898;

    // 0x140c13746: xor rsi, rax
    rsi = v2996;

    // 0x140c1374d: mov rcx, rsi
    rcx = v3018;

    // 0x140c13754: mov rdi, rsi
    rdi = v3018;

    // 0x140c13795: mov rsi, r11
    rsi = v2898;

    // 0x140c13798: xor rsi, rax
    rsi = v3102;

    // 0x140c1379f: mov rcx, rsi
    rcx = v3113;

    // 0x140c137a6: mov rdi, rsi
    rdi = v3113;

    // 0x140c137f6: imul rax, rsi
    rax = v3229;

    // 0x140c13824: mov r13, rdi
    r13 = v3282;

    // 0x140c1383a: mov rcx, rdi
    rcx = v3303;

    // 0x140c13865: or rcx, rsi
    rcx = v3305;

    // 0x140c1386f: imul rdx, rcx
    rdx = v3358;

    // 0x140c1388a: mov rdi, r9
    rdi = v2807;

    // 0x140c1388d: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140c138a6: add rdx, rcx
    rdx = t1;

    // 0x140c138a9: add rdx, rax
    rdx = t2;

    // 0x140c138b3: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140c138c2: mov r8, rax
    r8 = v3476;

    // 0x140c138c5: xor r8, rdx
    r8 = t3;

    // 0x140c138c8: imul r8, rdx
    r8 = t4;

    // 0x140c138cc: mov rcx, r8
    rcx = v3489;

    // 0x140c138cf: shr rcx, 0x3c
    rcx = t5;

    // 0x140c138d3: mov rsi, r8
    rsi = v3489;

    // 0x140c138d6: shr rsi, 0x20
    rsi = t6;

    // 0x140c138da: shr rsi, cl
    rsi = t7;

    // 0x140c138dd: xor rsi, r8
    rsi = t8;

    // 0x140c138ea: mov r9, rax
    r9 = v3476;

    // 0x140c138ed: xor r9, r8
    r9 = t9;

    // 0x140c138f0: imul r9, r8
    r9 = t10;

    // 0x140c138f4: mov rcx, r9
    rcx = v3536;

    // 0x140c138f7: shr rcx, 0x3c
    rcx = t11;

    // 0x140c138fb: mov r10, r9
    r10 = v3536;

    // 0x140c138fe: shr r10, 0x20
    r10 = t12;

    // 0x140c13902: shr r10, cl
    r10 = t13;

    // 0x140c13905: imul rsi, rdx
    rsi = t14;

    // 0x140c13909: xor r10, r9
    r10 = t15;

    // 0x140c1390c: imul r10, r8
    r10 = t16;

    // 0x140c13910: xor r10, rsi
    r10 = t17;

    // 0x140c1391f: xor rcx, r10
    rcx = t18;

    // 0x140c13926: setne dl
    rdx = t19;

    // 0x140c13937: mov r9, rax
    r9 = v3476;

    // 0x140c1393e: xor r9, r8
    r9 = t20;

    // 0x140c13941: imul r9, r8
    r9 = t21;

    // 0x140c13945: mov rcx, r9
    rcx = v3649;

    // 0x140c13948: shr rcx, 0x3c
    rcx = t22;

    // 0x140c1394c: mov r10, r9
    r10 = v3649;

    // 0x140c1394f: shr r10, 0x20
    r10 = t23;

    // 0x140c13953: shr r10, cl
    r10 = t24;

    // 0x140c13956: xor r10, r9
    r10 = t25;

    // 0x140c13959: imul r10, r8
    r10 = t26;

    // 0x140c1395d: xor r10, rsi
    r10 = t27;

    // 0x140c13974: xor rcx, r10
    rcx = t28;

    // 0x140c1397e: setne r9b
    r9 = t29;

    // 0x140c1398c: mov r10, rax
    r10 = v3476;

    // 0x140c1398f: xor r10, r8
    r10 = t30;

    // 0x140c13992: imul r10, r8
    r10 = t31;

    // 0x140c13996: mov rcx, r10
    rcx = v3747;

    // 0x140c13999: shr rcx, 0x3c
    rcx = t32;

    // 0x140c1399d: mov r11, r10
    r11 = v3747;

    // 0x140c139a0: shr r11, 0x20
    r11 = t33;

    // 0x140c139a4: shr r11, cl
    r11 = t34;

    // 0x140c139a7: xor r11, r10
    r11 = t35;

    // 0x140c139aa: imul r11, r8
    r11 = t36;

    // 0x140c139ae: xor r11, rsi
    r11 = t37;

    // 0x140c139c3: sete al
    rax = t38;

    // 0x140c139cd: setne r14b
    r14 = t39;

    // 0x140c139d1: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140c139e3: mov rbx, rdx
    rbx = v3833;

    // 0x140c139e6: xor rbx, r11
    rbx = t40;

    // 0x140c139e9: imul rbx, r11
    rbx = t41;

    // 0x140c139ed: mov rcx, rbx
    rcx = v3846;

    // 0x140c139f0: shr rcx, 0x3c
    rcx = t42;

    // 0x140c139f4: mov r8, rbx
    r8 = v3846;

    // 0x140c139f7: shr r8, 0x20
    r8 = t43;

    // 0x140c139fb: shr r8, cl
    r8 = t44;

    // 0x140c139fe: xor r8, rbx
    r8 = t45;

    // 0x140c13a01: imul r8, r11
    r8 = t46;

    // 0x140c13a0f: mov rbx, rdx
    rbx = v3833;

    // 0x140c13a12: xor rbx, r11
    rbx = t47;

    // 0x140c13a15: imul rbx, r11
    rbx = t48;

    // 0x140c13a19: mov rcx, rbx
    rcx = v3897;

    // 0x140c13a1c: shr rcx, 0x3c
    rcx = t49;

    // 0x140c13a20: mov r15, rbx
    r15 = v3897;

    // 0x140c13a23: shr r15, 0x20
    r15 = t50;

    // 0x140c13a27: shr r15, cl
    r15 = t51;

    // 0x140c13a2a: xor r15, rbx
    r15 = t52;

    // 0x140c13a2d: imul r15, r11
    r15 = t53;

    // 0x140c13a3e: xor r15, r8
    r15 = t54;

    // 0x140c13a4d: xor rax, r15
    rax = t55;

    // 0x140c13a57: sete cl
    rcx = t56;

    // 0x140c13a5a: mov esi, ecx
    rsi = t57;

    // 0x140c13a6c: mov rbx, rdx
    rbx = v3833;

    // 0x140c13a73: xor rbx, r11
    rbx = t58;

    // 0x140c13a76: imul rbx, r11
    rbx = t59;

    // 0x140c13a7a: mov rcx, rbx
    rcx = v4036;

    // 0x140c13a7d: shr rcx, 0x3c
    rcx = t60;

    // 0x140c13a81: mov r15, rbx
    r15 = v4036;

    // 0x140c13a84: shr r15, 0x20
    r15 = t61;

    // 0x140c13a88: shr r15, cl
    r15 = t62;

    // 0x140c13a8b: xor r15, rbx
    r15 = t63;

    // 0x140c13a8e: imul r15, r11
    r15 = t64;

    // 0x140c13a92: xor r15, r8
    r15 = t65;

    // 0x140c13aa1: xor rax, r15
    rax = t66;

    // 0x140c13aab: sete cl
    rcx = t67;

    // 0x140c13aae: mov eax, ecx
    rax = t68;

    // 0x140c13ac0: xor rdx, r11
    rdx = t69;

    // 0x140c13ac3: imul rdx, r11
    rdx = t70;

    // 0x140c13ac7: mov rcx, rdx
    rcx = v4131;

    // 0x140c13aca: shr rcx, 0x3c
    rcx = t71;

    // 0x140c13ace: mov r15, rdx
    r15 = v4131;

    // 0x140c13ad1: shr r15, 0x20
    r15 = t72;

    // 0x140c13ad5: shr r15, cl
    r15 = t73;

    // 0x140c13ad8: xor r15, rdx
    r15 = t74;

    // 0x140c13adb: imul r15, r11
    r15 = t75;

    // 0x140c13adf: xor r15, r8
    r15 = t76;

    // 0x140c13ae2: mov ebx, eax
    rbx = t68;

    // 0x140c13ae4: and bl, sil
    rbx = t77;

    // 0x140c13af3: xor rcx, r15
    rcx = t78;

    // 0x140c13afd: sete al
    rax = t79;

    // 0x140c13b06: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140c13b15: mov r15, rcx
    r15 = v4223;

    // 0x140c13b18: mov rdx, rcx
    rdx = v4223;

    // 0x140c13b1b: xor r15, r8
    r15 = t80;

    // 0x140c13b1e: imul r15, r8
    r15 = t81;

    // 0x140c13b22: mov rcx, r15
    rcx = v4238;

    // 0x140c13b25: shr rcx, 0x3c
    rcx = t82;

    // 0x140c13b29: mov r11, r15
    r11 = v4238;

    // 0x140c13b2c: shr r11, 0x20
    r11 = t83;

    // 0x140c13b30: shr r11, cl
    r11 = t84;

    // 0x140c13b33: xor r11, r15
    r11 = t85;

    // 0x140c13b36: imul r11, r8
    r11 = t86;

    // 0x140c13b44: mov r10, r12
    r10 = v2673;

    // 0x140c13b4e: mov r12, rdx
    r12 = v4229;

    // 0x140c13b51: xor r12, r15
    r12 = t87;

    // 0x140c13b54: imul r12, r15
    r12 = t88;

    // 0x140c13b58: mov rcx, r12
    rcx = v4302;

    // 0x140c13b5b: shr rcx, 0x3c
    rcx = t89;

    // 0x140c13b5f: mov rsi, r12
    rsi = v4302;

    // 0x140c13b62: shr rsi, 0x20
    rsi = t90;

    // 0x140c13b66: shr rsi, cl
    rsi = t91;

    // 0x140c13b69: xor rsi, r12
    rsi = t92;

    // 0x140c13b6c: imul rsi, r15
    rsi = t93;

    // 0x140c13b70: mov r8, rsi
    r8 = v4338;

    // 0x140c13b73: movzx ecx, bl
    rcx = t94;

    // 0x140c13b7c: and ecx, eax
    rcx = t95;

    // 0x140c13b7e: or ecx, dword ptr [rbp - 0x40]
    rcx = t96;

    // 0x140c13b88: mov r13, rdi
    r13 = v3432;

    // 0x140c13b8e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3252;

    // 0x140c13b95: xor r11, r8
    r11 = t97;

    // 0x140c13ba5: sete al
    rax = t98;

    // 0x140c13bb5: mov r15, rdx
    r15 = v4229;

    // 0x140c13bbc: xor r15, r11
    r15 = t99;

    // 0x140c13bbf: imul r15, r11
    r15 = t100;

    // 0x140c13bc3: mov rcx, r15
    rcx = v4447;

    // 0x140c13bc6: shr rcx, 0x3c
    rcx = t101;

    // 0x140c13bca: mov r12, r15
    r12 = v4447;

    // 0x140c13bcd: shr r12, 0x20
    r12 = t102;

    // 0x140c13bd1: shr r12, cl
    r12 = t103;

    // 0x140c13bd4: xor r12, r15
    r12 = t104;

    // 0x140c13bd7: imul r12, r11
    r12 = t105;

    // 0x140c13bdb: xor r12, r8
    r12 = t106;

    // 0x140c13bde: mov rdi, r8
    rdi = v4342;

    // 0x140c13bf5: sete r8b
    r8 = t107;

    // 0x140c13c07: mov r15, rdx
    r15 = v4229;

    // 0x140c13c0a: xor r15, r11
    r15 = t108;

    // 0x140c13c0d: imul r15, r11
    r15 = t109;

    // 0x140c13c11: mov rcx, r15
    rcx = v4534;

    // 0x140c13c14: shr rcx, 0x3c
    rcx = t110;

    // 0x140c13c18: mov r12, r15
    r12 = v4534;

    // 0x140c13c1b: shr r12, 0x20
    r12 = t111;

    // 0x140c13c1f: shr r12, cl
    r12 = t112;

    // 0x140c13c22: xor r12, r15
    r12 = t113;

    // 0x140c13c25: imul r12, r11
    r12 = t114;

    // 0x140c13c29: xor r12, rdi
    r12 = t115;

    // 0x140c13c39: sete r11b
    r11 = t116;

    // 0x140c13c41: mov ecx, r8d
    rcx = t117;

    // 0x140c13c44: and cl, al
    rcx = t118;

    // 0x140c13c46: and cl, r11b
    rcx = t119;

    // 0x140c13c49: movzx edi, cl
    rdi = t120;

    // 0x140c13c61: mov r8, r13
    r8 = v4389;

    // 0x140c13c6b: mov rax, qword ptr [r10 + 0x158]
    rax = v2059;

    // 0x140c13c7c: mov r12, rax
    r12 = v4657;

    // 0x140c13c7f: xor r12, r15
    r12 = t121;

    // 0x140c13c82: imul r12, r15
    r12 = t122;

    // 0x140c13c86: mov rcx, r12
    rcx = v4670;

    // 0x140c13c89: shr rcx, 0x3c
    rcx = t123;

    // 0x140c13c8d: mov r13, r12
    r13 = v4670;

    // 0x140c13c90: shr r13, 0x20
    r13 = t124;

    // 0x140c13c94: shr r13, cl
    r13 = t125;

    // 0x140c13c97: xor r13, r12
    r13 = t126;

    // 0x140c13c9a: imul r13, r15
    r13 = t127;

    // 0x140c13ca8: mov r11, rax
    r11 = v4657;

    // 0x140c13cab: mov rdx, rax
    rdx = v4657;

    // 0x140c13cae: xor r11, r15
    r11 = t128;

    // 0x140c13cb1: imul r11, r15
    r11 = t129;

    // 0x140c13cb5: mov rcx, r11
    rcx = v4723;

    // 0x140c13cb8: shr rcx, 0x3c
    rcx = t130;

    // 0x140c13cbc: mov r12, r11
    r12 = v4723;

    // 0x140c13cbf: shr r12, 0x20
    r12 = t131;

    // 0x140c13cc3: shr r12, cl
    r12 = t132;

    // 0x140c13cc6: xor r12, r11
    r12 = t133;

    // 0x140c13cc9: imul r12, r15
    r12 = t134;

    // 0x140c13cd0: mov r10, r8
    r10 = v4645;

    // 0x140c13cdf: xor r12, r13
    r12 = t135;

    // 0x140c13cf1: sete al
    rax = t136;

    // 0x140c13d01: mov rsi, rdx
    rsi = v4714;

    // 0x140c13d0b: xor rsi, r11
    rsi = t137;

    // 0x140c13d0e: imul rsi, r11
    rsi = t138;

    // 0x140c13d12: mov rcx, rsi
    rcx = v4838;

    // 0x140c13d15: shr rcx, 0x3c
    rcx = t139;

    // 0x140c13d19: mov r12, rsi
    r12 = v4838;

    // 0x140c13d1c: shr r12, 0x20
    r12 = t140;

    // 0x140c13d20: shr r12, cl
    r12 = t141;

    // 0x140c13d23: xor r12, rsi
    r12 = t142;

    // 0x140c13d26: imul r12, r11
    r12 = t143;

    // 0x140c13d2a: mov esi, eax
    rsi = t144;

    // 0x140c13d2f: xor r12, r13
    r12 = t145;

    // 0x140c13d41: sete al
    rax = t146;

    // 0x140c13d51: mov r8, rdx
    r8 = v4714;

    // 0x140c13d54: xor r8, r11
    r8 = t147;

    // 0x140c13d57: imul r8, r11
    r8 = t148;

    // 0x140c13d5b: mov rcx, r8
    rcx = v4932;

    // 0x140c13d5e: shr rcx, 0x3c
    rcx = t149;

    // 0x140c13d62: mov r12, r8
    r12 = v4932;

    // 0x140c13d65: shr r12, 0x20
    r12 = t150;

    // 0x140c13d69: shr r12, cl
    r12 = t151;

    // 0x140c13d6c: xor r12, r8
    r12 = t152;

    // 0x140c13d6f: imul r12, r11
    r12 = t153;

    // 0x140c13d73: xor r12, r13
    r12 = t154;

    // 0x140c13d89: sete r8b
    r8 = t155;

    // 0x140c13d94: mov ecx, eax
    rcx = t156;

    // 0x140c13d96: and ecx, r8d
    rcx = t157;

    // 0x140c13da2: or r14, qword ptr [rbp - 0x50]
    r14 = t158;

    // 0x140c13da6: or r9, r14
    r9 = t159;

    // 0x140c13dbb: or rax, rdx
    rax = v5056;

    // 0x140c13dc5: or rcx, rdi
    rcx = v4618;

    // 0x140c13dcf: or r9, qword ptr [rbp - 0x68]
    r9 = v5036;

    // 0x140c13dd3: or r9, rax
    r9 = v5105;

    // 0x140c13dd6: or r9, rcx
    r9 = v5112;

    // 0x140c13dd9: or r9, qword ptr [rbp - 0x60]
    r9 = v5119;

    // 0x140c13de7: imul rcx, r9
    rcx = t160;

    // 0x140c13df5: add rax, rcx
    rax = t161;

    // 0x140c13df8: mov r11, rax
    r11 = v5141;

    // 0x140c13e15: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2864;

    // 0x140c13e20: mov r9, qword ptr [rbp - 0x40]
    r9 = v3211;

    // 0x140c13e24: imul rdx, r9
    rdx = v5172;

    // 0x140c13e28: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3331;

    // 0x140c13e35: imul rcx, qword ptr [rbp - 0xf0]
    rcx = v5190;

    // 0x140c13e3d: mov rax, qword ptr [rbp - 0x38]
    rax = v2792;

    // 0x140c13e93: imul rdx, r9
    rdx = v5299;

    // 0x140c13ebc: mov rcx, rdi
    rcx = v5180;

    // 0x140c13ec2: sub rcx, rsi
    rcx = v5352;

    // 0x140c13ec5: mov rdx, rcx
    rdx = v5360;

    // 0x140c13ed8: add r8, rsi
    r8 = v5380;

    // 0x140c13ee0: add r8, rcx
    r8 = v5388;

    // 0x140c13eef: mov rax, qword ptr [rbp - 0x18]
    rax = v2794;

    // 0x140c13ef3: mov rsi, rax
    rsi = v5421;

    // 0x140c13ef9: mov rdx, rax
    rdx = v5421;

    // 0x140c13f0a: mov r8, rdx
    r8 = v5441;

    // 0x140c13f14: mov r10, r14
    r10 = v5448;

    // 0x140c13f29: add r10, rdi
    r10 = v5485;

    // 0x140c13f33: mov rcx, r9
    rcx = v5497;

    // 0x140c13f3a: add rcx, r10
    rcx = v5489;

    // 0x140c13f4a: add rsi, rsi
    rsi = v5520;

    // 0x140c13f57: add rdx, rcx
    rdx = v5535;

    // 0x140c13f5a: mov rbx, rdx
    rbx = v5537;

    // 0x140c13f5d: sub rdx, rsi
    rdx = v5537;

    // 0x140c13f8a: mov r14, qword ptr [rbp - 0xb8]
    r14 = v2673;

    // 0x140c13fa0: mov rsi, r10
    rsi = v5489;

    // 0x140c13fb0: mov r8, rcx
    r8 = v5510;

    // 0x140c13fc3: mov rax, r8
    rax = v5649;

    // 0x140c1400c: mov rcx, rax
    rcx = v5784;

    // 0x140c1401d: mov rax, qword ptr [r14 + 0xc0]
    rax = v2390;

    // 0x140c14024: mov r10, r14
    r10 = v5619;

    // 0x140c14031: mov r9, rcx
    r9 = v5791;

    // 0x140c14045: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3476;

    // 0x140c14049: xor rdi, rsi
    rdi = t162;

    // 0x140c1404c: imul rdi, rsi
    rdi = t163;

    // 0x140c14050: mov rcx, rdi
    rcx = v5857;

    // 0x140c14053: shr rcx, 0x3c
    rcx = t164;

    // 0x140c14057: mov r8, rdi
    r8 = v5857;

    // 0x140c1405a: shr r8, 0x20
    r8 = t165;

    // 0x140c1405e: shr r8, cl
    r8 = t166;

    // 0x140c1406e: xor r8, rdi
    r8 = t167;

    // 0x140c14071: imul r8, rsi
    r8 = t168;

    // 0x140c14075: xor r8, qword ptr [rbp - 0x110]
    r8 = t169;

    // 0x140c14088: add rax, r9
    rax = v5833;

    // 0x140c1409c: add rax, r8
    rax = t170;

    // 0x140c140a1: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3716;

    // 0x140c140a8: or rdx, qword ptr [rbp - 0x78]
    rdx = t171;

    // 0x140c140ac: sete cl
    rcx = t172;

    // 0x140c140af: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3818;

    // 0x140c140b6: and r11d, ecx
    r11 = t173;

    // 0x140c140c3: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2898;

    // 0x140c140ca: xor rsi, rdx
    rsi = v5986;

    // 0x140c140d1: mov rcx, rsi
    rcx = v5997;

    // 0x140c140d8: mov r8, rsi
    r8 = v5997;

    // 0x140c140df: shr r8, cl
    r8 = v6012;

    // 0x140c140f0: mov rcx, r8
    rcx = v6037;

    // 0x140c140fa: imul rax, r11
    rax = t174;

    // 0x140c1410f: sub rdi, rax
    rdi = t175;

    // 0x140c14112: mov r8, qword ptr [rbp - 0x68]
    r8 = v3950;

    // 0x140c1411a: add rdi, rax
    rdi = v6057;

    // 0x140c1411d: mov rax, rcx
    rax = v6044;

    // 0x140c14120: sub rax, rdi
    rax = t176;

    // 0x140c1412d: add rdx, rax
    rdx = t177;

    // 0x140c1413a: mov r14, qword ptr [rbp - 0x10]
    r14 = v4229;

    // 0x140c1413e: mov rsi, r14
    rsi = v6118;

    // 0x140c14141: xor rsi, rax
    rsi = t178;

    // 0x140c14144: imul rsi, rax
    rsi = t179;

    // 0x140c14148: mov rcx, rsi
    rcx = v6129;

    // 0x140c1414b: shr rcx, 0x3c
    rcx = t180;

    // 0x140c1414f: mov r9, rsi
    r9 = v6129;

    // 0x140c14152: shr r9, 0x20
    r9 = t181;

    // 0x140c14156: shr r9, cl
    r9 = t182;

    // 0x140c1415e: add rdx, rdi
    rdx = v6088;

    // 0x140c14161: xor r9, rsi
    r9 = t183;

    // 0x140c14164: imul r9, rax
    r9 = t184;

    // 0x140c14168: xor r9, qword ptr [rbp - 0xe0]
    r9 = t185;

    // 0x140c14180: sub rax, rdx
    rax = t186;

    // 0x140c1418b: mov rcx, r9
    rcx = v6181;

    // 0x140c1418e: sub rcx, rdx
    rcx = t187;

    // 0x140c14191: sub rcx, rax
    rcx = v6215;

    // 0x140c1419e: add rdi, rcx
    rdi = t188;

    // 0x140c141ab: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v4714;

    // 0x140c141b2: xor rbx, rsi
    rbx = t189;

    // 0x140c141b5: imul rbx, rsi
    rbx = t190;

    // 0x140c141b9: mov rcx, rbx
    rcx = v6252;

    // 0x140c141bc: shr rcx, 0x3c
    rcx = t191;

    // 0x140c141c0: mov r9, rbx
    r9 = v6252;

    // 0x140c141c3: shr r9, 0x20
    r9 = t192;

    // 0x140c141c7: shr r9, cl
    r9 = t193;

    // 0x140c141ca: xor r9, rbx
    r9 = t194;

    // 0x140c141cd: imul r9, rsi
    r9 = t195;

    // 0x140c141d1: xor r9, r13
    r9 = t196;

    // 0x140c141db: mov rbx, qword ptr [rbp - 0x138]
    rbx = v4618;

    // 0x140c141ea: add rcx, rdx
    rcx = v6162;

    // 0x140c141ed: mov rsi, r9
    rsi = v6292;

    // 0x140c141f0: sub rsi, rdx
    rsi = t197;

    // 0x140c141f3: sub rsi, rax
    rsi = v6328;

    // 0x140c141f6: sub rsi, rdi
    rsi = v6336;

    // 0x140c14203: sub rax, rcx
    rax = t198;

    // 0x140c1420b: sub rsi, rax
    rsi = v6344;

    // 0x140c14218: add rdx, rsi
    rdx = t199;

    // 0x140c1421b: mov rsi, qword ptr [r10]
    rsi = v2710;

    // 0x140c14222: add rcx, rsi
    rcx = t200;

    // 0x140c14225: add rcx, rax
    rcx = v6397;

    // 0x140c14232: add rax, rcx
    rax = t201;

    // 0x140c1423d: add rax, rdx
    rax = v6415;

    // 0x140c14251: imul rax, r14
    rax = t202;

    // 0x140c14255: mov rdi, r14
    rdi = v6118;

    // 0x140c14258: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3476;

    // 0x140c1425c: sub rax, rcx
    rax = t203;

    // 0x140c1425f: imul rax, r11
    rax = t204;

    // 0x140c14263: add rax, rcx
    rax = t205;

    // 0x140c14266: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3833;

    // 0x140c1426a: mov ecx, edx
    rcx = t206;

    // 0x140c1426c: and ecx, 0x37fa912c
    rcx = t207;

    // 0x140c14272: add ecx, ecx
    rcx = t208;

    // 0x140c14274: mov edx, edx
    rdx = t209;

    // 0x140c14276: lea rsi, [rdx + 0x37fa912c]
    rsi = t210;

    // 0x140c1427d: mov r11, rsi
    r11 = v6501;

    // 0x140c14280: sub r11, rcx
    r11 = t211;

    // 0x140c14288: seta cl
    rcx = t212;

    // 0x140c1428e: sbb ecx, 0
    rcx = t213;

    // 0x140c14291: shl rcx, 0x29
    rcx = t214;

    // 0x140c1429f: and r11, rdx
    r11 = t215;

    // 0x140c142a2: sub r11, rax
    r11 = t216;

    // 0x140c142a5: add r11, rcx
    r11 = t217;

    // 0x140c142ac: add r11, rax
    r11 = v6468;

    // 0x140c142af: mov r14, qword ptr [rbp - 0x148]
    r14 = v5441;

    // 0x140c142bd: mov rdx, r9
    rdx = v6593;

    // 0x140c142c4: mov r10, qword ptr [rbp - 0x150]
    r10 = v5425;

    // 0x140c142d2: mov rcx, rax
    rcx = v6608;

    // 0x140c142e0: add rcx, r15
    rcx = v6621;

    // 0x140c142e3: mov r13, rcx
    r13 = v6625;

    // 0x140c142e6: add rcx, rdx
    rcx = v6599;

    // 0x140c142f9: mov rsi, rcx
    rsi = v6635;

    // 0x140c142ff: add rcx, rdx
    rcx = v6657;

    // 0x140c14302: add rsi, rsi
    rsi = v6661;

    // 0x140c14305: mov rdx, rcx
    rdx = v6668;

    // 0x140c14308: sub rcx, rsi
    rcx = v6668;

    // 0x140c1430b: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5043;

    // 0x140c14312: or rsi, rbx
    rsi = v6310;

    // 0x140c1431c: mov r8, qword ptr [rbp - 0x60]
    r8 = v4371;

    // 0x140c14320: or r8, rsi
    r8 = v6696;

    // 0x140c14327: mov rsi, rdi
    rsi = v6452;

    // 0x140c1432a: sub rsi, r11
    rsi = t218;

    // 0x140c1433c: lea rsi, [r11 + r8]
    rsi = v6583;

    // 0x140c14347: neg r11
    r11 = t219;

    // 0x140c1434a: sub r11, r8
    r11 = v6783;

    // 0x140c1435a: mov rdi, rdx
    rdi = v6801;

    // 0x140c14361: mov r8, rcx
    r8 = v6686;

    // 0x140c1439b: mov rsi, r12
    rsi = v6650;

    // 0x140c143af: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2673;

    // 0x140c143b6: mov r13, qword ptr [rdx + 0x30]
    r13 = v2050;

    // 0x140c143ba: mov r15, qword ptr [rdx + 0xe8]
    r15 = v2051;

    // 0x140c143c1: mov rdx, qword ptr [rdx + 0x170]
    rdx = v2049;

    // 0x140c143d9: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3457;

    // 0x140c143e0: mov r14, qword ptr [rbp - 0x188]
    r14 = v3404;

    // 0x140c14427: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4765;

    // 0x140c1443b: add r11, rax
    r11 = t220;

    // 0x140c1443e: mov r9, r8
    r9 = v7097;

    // 0x140c14463: mov rdx, rax
    rdx = v7142;

    // 0x140c14498: mov rdi, rax
    rdi = v7218;

    // 0x140c144a2: mov rcx, rdi
    rcx = v7236;

    // 0x140c144a9: mov rdx, rdi
    rdx = v7236;

    // 0x140c144bd: mov r10, qword ptr [rbp - 0x178]
    r10 = v5220;

    // 0x140c144c4: mov rbx, qword ptr [rbp - 0x170]
    rbx = v5250;

    // 0x140c144e0: mov r10, rax
    r10 = v7218;

    // 0x140c144ea: mov rcx, r10
    rcx = v7304;

    // 0x140c144f1: mov rsi, r10
    rsi = v7304;

    // 0x140c1450f: mov r10, rax
    r10 = v7218;

    // 0x140c14519: mov rcx, r10
    rcx = v7362;

    // 0x140c14520: mov rbx, r10
    rbx = v7362;

    // 0x140c14568: mov rcx, rax
    rcx = v7452;

    // 0x140c1456f: mov r10, rax
    r10 = v7452;

    // 0x140c14583: mov rbx, qword ptr [rbp - 0x180]
    rbx = v5400;

    // 0x140c1458a: mov r14, qword ptr [rbp - 0x168]
    r14 = v5929;

    // 0x140c145b7: add rcx, r11
    rcx = v7105;

    // 0x140c145ba: mov rax, qword ptr [rbp - 0x10]
    rax = v6736;

    // 0x140c145be: sub rax, qword ptr [rbp - 0x140]
    rax = v7554;

    // 0x140c145ca: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6770;

    // 0x140c145d1: add rdx, rcx
    rdx = v7568;

    // 0x140c145d4: sub rax, rcx
    rax = v7556;

    // 0x140c145df: add rax, rdx
    rax = v7570;

    // 0x140c145f0: mov r14, qword ptr [rbp - 0x20]
    r14 = v4765;

    // 0x140c145f7: sub r13, rcx
    r13 = t221;

    // 0x140c14604: add rdx, r13
    rdx = t222;

    // 0x140c14614: mov rsi, rax
    rsi = v7640;

    // 0x140c1461c: mov rax, qword ptr [rbp - 0x108]
    rax = v3303;

    // 0x140c14623: or rax, qword ptr [rbp - 0x90]
    rax = v7654;

    // 0x140c14630: or rax, qword ptr [rbp - 0x88]
    rax = v7656;

    // 0x140c14637: or rcx, rax
    rcx = v7672;

    // 0x140c1463a: mov rdi, rax
    rdi = v7672;

    // 0x140c1463d: mov r13, qword ptr [rbp - 0x60]
    r13 = v4371;

    // 0x140c14641: or rcx, r13
    rcx = v7679;

    // 0x140c14644: imul rdx, rcx
    rdx = v7630;

    // 0x140c14648: add rsi, rdx
    rsi = t223;

    // 0x140c14652: mov rax, qword ptr [rbp - 0x198]
    rax = v4092;

    // 0x140c14659: or rax, qword ptr [rbp - 0x1a0]
    rax = t224;

    // 0x140c14662: or rax, qword ptr [rbp - 0x190]
    rax = t225;

    // 0x140c14669: setne dl
    rdx = t226;

    // 0x140c1466c: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3078;

    // 0x140c14673: or rax, qword ptr [rbp - 0x1b8]
    rax = v2972;

    // 0x140c1467c: or rax, qword ptr [rbp - 0x1a8]
    rax = v3171;

    // 0x140c14689: or rsi, rdi
    rsi = v7686;

    // 0x140c14696: imul rdx, rsi
    rdx = v7784;

    // 0x140c146a7: imul rax, qword ptr [rbp - 0x38]
    rax = v2792;

    // 0x140c146bd: add rdx, qword ptr [rbp - 0xb0]
    rdx = t227;

    // 0x140c146c4: sub r15, rdx
    r15 = t228;

    // 0x140c146d1: add r10, r15
    r10 = t229;

    // 0x140c146d4: imul r10, rcx
    r10 = v7842;

    // 0x140c146e2: add r9, rdx
    r9 = t230;

    // 0x140c146e5: add r9, r10
    r9 = t231;

    // 0x140c146f2: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2794;

    // 0x140c146fa: mov r14, qword ptr [rbp - 0x160]
    r14 = v5791;

    // 0x140c14704: mov rax, qword ptr [rbp - 0xc0]
    rax = v5979;

    // 0x140c1470b: imul rdx, rax
    rdx = t232;

    // 0x140c14719: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2898;

    // 0x140c14720: mov rbx, r15
    rbx = v7898;

    // 0x140c14723: xor rbx, r10
    rbx = v7896;

    // 0x140c1472a: mov rcx, rbx
    rcx = v7909;

    // 0x140c14731: mov r11, rbx
    r11 = v7909;

    // 0x140c1473b: add rdx, r14
    rdx = t233;

    // 0x140c14748: mov r12, r15
    r12 = v7898;

    // 0x140c1474b: xor r12, r14
    r12 = v7946;

    // 0x140c14752: mov rcx, r12
    rcx = v7957;

    // 0x140c14759: mov r15, r12
    r15 = v7957;

    // 0x140c1478f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3457;

    // 0x140c14796: sub rcx, rdx
    rcx = t234;

    // 0x140c1479e: sub r10, rdx
    r10 = t235;

    // 0x140c147a1: sub r10, rcx
    r10 = v8044;

    // 0x140c147a4: mov r11, rcx
    r11 = v8040;

    // 0x140c147b1: add rcx, r10
    rcx = t236;

    // 0x140c147b4: mov rbx, qword ptr [rbp - 0x88]
    rbx = v5087;

    // 0x140c147bb: or rbx, qword ptr [rbp - 0x90]
    rbx = v5069;

    // 0x140c147c2: sub rdi, rdx
    rdi = t237;

    // 0x140c147c5: add rdx, r11
    rdx = v7938;

    // 0x140c147c8: sub rdi, r11
    rdi = v8081;

    // 0x140c147cf: add rdx, rcx
    rdx = v8089;

    // 0x140c147d2: sub rdi, rcx
    rdi = v8097;

    // 0x140c147d9: add rdi, rdx
    rdi = v8109;

    // 0x140c147ea: imul rcx, rsi
    rcx = v8148;

    // 0x140c147fb: imul r10, qword ptr [rbp - 0xb0]
    r10 = v3434;

    // 0x140c14803: mov rcx, rax
    rcx = v7890;

    // 0x140c14806: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v6962;

    // 0x140c1480d: imul rcx, rdi
    rcx = t238;

    // 0x140c1481b: imul rsi, rcx
    rsi = t239;

    // 0x140c14829: imul rdx, rcx
    rdx = t240;

    // 0x140c14837: mov r13, qword ptr [rbp - 0x80]
    r13 = v3833;

    // 0x140c1483b: mov rcx, r13
    rcx = v8190;

    // 0x140c1483e: and rcx, r11
    rcx = t241;

    // 0x140c14841: add rcx, rcx
    rcx = t242;

    // 0x140c14844: add r11, r13
    r11 = t243;

    // 0x140c14847: mov r15, r11
    r15 = v8209;

    // 0x140c1484a: sub r11, rcx
    r11 = t244;

    // 0x140c1484d: mov r12, r13
    r12 = v8190;

    // 0x140c1485a: and r12, rax
    r12 = t245;

    // 0x140c1485d: and r15, rax
    r15 = t246;

    // 0x140c14860: and r11, rax
    r11 = t247;

    // 0x140c14863: add rsi, rdi
    rsi = t248;

    // 0x140c14866: mov r14, rdx
    r14 = v8184;

    // 0x140c14869: sub r14, rdi
    r14 = t249;

    // 0x140c1486c: mov rax, qword ptr [rbp - 0x20]
    rax = v4765;

    // 0x140c14878: mov rbx, r13
    rbx = v8190;

    // 0x140c1487b: shr rbx, 0x29
    rbx = t250;

    // 0x140c1487f: shr r13, 0x28
    r13 = t251;

    // 0x140c14883: and r13d, 0x3395fe
    r13 = t252;

    // 0x140c1488a: mov rax, r13
    rax = v8306;

    // 0x140c14893: seta r13b
    r13 = t253;

    // 0x140c14897: or r13d, eax
    r13 = t254;

    // 0x140c1489d: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2673;

    // 0x140c148a4: mov rax, qword ptr [rbp - 0x98]
    rax = v6427;

    // 0x140c148ae: mov rax, qword ptr [rbp - 0x10]
    rax = v7590;

    // 0x140c148b6: mov rax, qword ptr [rbp - 0x108]
    rax = v7701;

    // 0x140c148c1: mov rax, qword ptr [rbp - 0x38]
    rax = v7800;

    // 0x140c148d3: mov rax, qword ptr [rbp - 0x18]
    rax = v8129;

    // 0x140c148e5: mov rax, qword ptr [rbp - 0xf0]
    rax = v5621;

    // 0x140c148f3: adc ebx, 0
    rbx = t255;

    // 0x140c148f6: sub ebx, r13d
    rbx = t256;

    // 0x140c148f9: add ebx, 0x59caff
    rbx = t257;

    // 0x140c148ff: shl rbx, 0x29
    rbx = t258;

    // 0x140c14903: or rbx, r11
    rbx = t259;

    // 0x140c14906: shr rbx, cl
    rbx = t260;

    // 0x140c14909: add rbx, r14
    rbx = t261;

    // 0x140c1490c: sub r8, rdi
    r8 = t262;

    // 0x140c14914: add rsi, rbx
    rsi = v8252;

    // 0x140c14917: add r8, rdx
    r8 = t263;

    // 0x140c1491a: sub rdx, rbx
    rdx = v8184;

    // 0x140c1491d: sub r8, rbx
    r8 = v8526;

    // 0x140c14920: mov rax, qword ptr [rbp - 0x30]
    rax = v6716;

    // 0x140c14928: add rsi, rax
    rsi = v8518;

    // 0x140c1492b: sub r8, rax
    r8 = v8542;

    // 0x140c1492e: sub rdx, rax
    rdx = v8534;

    // 0x140c14936: add rsi, r8
    rsi = v8556;

    // 0x140c14939: sub rdx, r8
    rdx = v8572;

    // 0x140c14944: add rdx, rsi
    rdx = v8584;

    // 0x140c14958: mov r8, qword ptr [rbp - 0x78]
    r8 = v6384;

    // 0x140c1496d: mov r9, rax
    r9 = v8635;

    // 0x140c14970: mov esi, dword ptr [rbp - 0x118]
    rsi = t264;

    // 0x140c14976: mov eax, esi
    rax = t264;

    // 0x140c14978: mov edx, dword ptr [rbp - 0x114]
    rdx = t265;

    // 0x140c1497e: and al, dl
    rax = t266;

    // 0x140c14980: mov ecx, dword ptr [rbp - 0x11c]
    rcx = t267;

    // 0x140c14986: and al, cl
    rax = t268;

    // 0x140c14988: mov edi, dword ptr [rbp - 0x128]
    rdi = t94;

    // 0x140c1498e: and dil, dl
    rdi = t269;

    // 0x140c14991: and ecx, edx
    rcx = t270;

    // 0x140c14993: and esi, ecx
    rsi = t271;

    // 0x140c149a9: or dil, dl
    rdi = t272;

    // 0x140c149af: or edx, esi
    rdx = t273;

    // 0x140c149b1: or cl, al
    rcx = t274;

    // 0x140c149b3: movzx esi, dil
    rsi = t275;

    // 0x140c149b7: mov rax, qword ptr [rbp - 0x58]
    rax = v3284;

    // 0x140c149d4: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4765;

    // 0x140c149e8: mov r15, rsi
    r15 = v8809;

    // 0x140c149ef: mov rdi, r9
    rdi = v8654;

    // 0x140c149fb: mov cl, byte ptr [rbp - 2]
    rcx = t276;

    // 0x140c149fe: and cl, byte ptr [rbp - 3]
    rcx = t277;

    // 0x140c14a01: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3252;

    // 0x140c14a05: mov al, byte ptr [rbp - 1]
    rax = t278;

    // 0x140c14a31: mov rax, qword ptr [rbp - 0x40]
    rax = v5802;

    // 0x140c14a46: add r9, qword ptr [rbp - 0xf8]
    r9 = t279;

    // 0x140c14a84: mov eax, dword ptr [rbp - 0x6c]
    rax = t280;

    // 0x140c14a87: mov edx, dword ptr [rbp - 0x28]
    rdx = t281;

    // 0x140c14a8a: and al, dl
    rax = t282;

    // 0x140c14a8c: mov r8d, dword ptr [rbp - 0x120]
    r8 = t283;

    // 0x140c14a93: and edx, r8d
    rdx = t284;

    // 0x140c14a99: mov edx, r8d
    rdx = t283;

    // 0x140c14a9c: and dl, r15b
    rdx = t285;

    // 0x140c14a9f: and dl, al
    rdx = t285;

    // 0x140c14aa1: lea eax, [r9 + rsi]
    rax = t286;

    // 0x140c14aa5: sub al, cl
    rax = t287;

    // 0x140c14aa7: sub al, r14b
    rax = t287;

    // 0x140c14aaa: mul dl
    rax = t288;

    // 0x140c14ad8: add rdi, qword ptr [rbp - 0x100]
    rdi = t289;

    // 0x140c14b02: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3252;

    // 0x140c14b0e: mov r8, rsi
    r8 = v9171;

    // 0x140c14b15: mov rsi, rcx
    rsi = v9133;

    // 0x140c14b26: mov rcx, rdx
    rcx = v9162;

    // 0x140c14b30: lea edx, [r8 + rdi]
    rdx = t290;

    // 0x140c14b37: mov edx, edi
    rdx = t291;

    // 0x140c14b39: shr rdi, 0x20
    rdi = t292;

    // 0x140c14b3d: sub edi, esi
    rdi = t293;

    // 0x140c14b3f: add edi, eax
    rdi = t294;

    // 0x140c14b52: mov r11, rcx
    r11 = v9213;

    // 0x140c14b55: shr edx, 8
    rdx = t295;

    // 0x140c14b5b: add edx, r8d
    rdx = t296;

    // 0x140c14b5e: mov rax, qword ptr [rbp - 0x138]
    rax = v4618;

    // 0x140c14b73: mov r12, rbx
    r12 = v9153;

    // 0x140c14b7d: mov r15d, dword ptr [rbp - 0x6c]
    r15 = t297;

    // 0x140c14b84: mov eax, dword ptr [rbp - 0x28]
    rax = t284;

    // 0x140c14b8a: mov r11, qword ptr [rbp - 0x18]
    r11 = v8809;

    // 0x140c14ba6: mov r15d, r9d
    r15 = t298;

    // 0x140c14ba9: shr r15d, 8
    r15 = t299;

    // 0x140c14bad: add r15d, ebx
    r15 = t300;

    // 0x140c14bbb: sub r15d, r11d
    r15 = t300;

    // 0x140c14bbe: sub r15d, r13d
    r15 = t300;

    // 0x140c14bee: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2673;

    // 0x140c14c12: mov r10, qword ptr [rbp - 0xa8]
    r10 = v8635;

    // 0x140c14c31: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8809;

    // 0x140c14c4c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8920;

    // 0x140c14c54: shr r9, 0x20
    r9 = t301;

    // 0x140c14c58: add r9d, r11d
    r9 = t302;

    // 0x140c14c61: sub r9d, ebx
    r9 = t302;

    // 0x140c14c67: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9339;

    // 0x140c14c6e: sub r9d, eax
    r9 = t302;

    // 0x140c14c73: mov r11, qword ptr [rbp - 0xd0]
    r11 = v5011;

    // 0x140c14c8f: mov eax, dword ptr [rbp - 0x24]
    rax = t290;

    // 0x140c14c92: mul byte ptr [rbp - 1]
    rax = t303;

    // 0x140c14c95: mov ecx, eax
    rcx = t304;

    // 0x140c14c97: mov rax, r10
    rax = v9620;

    // 0x140c14ce6: mov rax, qword ptr [rbp - 0x48]
    rax = v9215;

    // 0x140c14d10: add rax, qword ptr [rbp - 0x110]
    rax = t305;

    // 0x140c14d29: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5979;

    // 0x140c14d30: imul rax, rcx
    rax = t306;

    // 0x140c14d3e: imul rdx, rcx
    rdx = t307;

    // 0x140c14d4c: add rcx, rdx
    rcx = t308;

    // 0x140c14d54: sub rdx, rcx
    rdx = v9912;

    // 0x140c14d61: add rsi, rdx
    rsi = t309;

    // 0x140c14d69: sub rdx, rsi
    rdx = v9930;

    // 0x140c14d76: add rdi, rdx
    rdi = t310;

    // 0x140c14d81: sub rdx, rdi
    rdx = v9952;

    // 0x140c14d8e: add r8, rdx
    r8 = t311;

    // 0x140c14d96: sub rdx, r8
    rdx = v9974;

    // 0x140c14da3: add r9, rdx
    r9 = t312;

    // 0x140c14daa: add rax, qword ptr [rbp - 0x40]
    rax = t313;

    // 0x140c14dae: add rax, rcx
    rax = v10018;

    // 0x140c14db1: add rax, rsi
    rax = v10026;

    // 0x140c14db4: add rax, rdi
    rax = v10034;

    // 0x140c14db7: add rax, r8
    rax = v10042;

    // 0x140c14dba: add rax, r9
    rax = v10050;

    // 0x140c14dc7: add rcx, rax
    rcx = t314;

    // 0x140c14dca: add rcx, qword ptr [rbp - 0x98]
    rcx = t315;

    // 0x140c14dd8: pop rbp
    rbp = v2057;

    // 0x1404000a4: mov rsp, r12
    rsp = v9540;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8363;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8376;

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
    r9 = v7864;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8413;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8164;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8437;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8604;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404000b4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t316;
    *(uint8_t*)0x7fff001fee4e = t317;
    *(uint8_t*)0x7fff001fee4d = t318;
    *(uint8_t*)0x7fff001fee4c = t319;
    *(uint8_t*)0x7fff001fee4b = t320;
    *(uint8_t*)0x7fff001fee4a = t321;
    *(uint8_t*)0x7fff001fee49 = t322;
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
    *(uint8_t*)0x7fff001fee77 = t323;
    *(uint8_t*)0x7fff001fee76 = t324;
    *(uint8_t*)0x7fff001fee75 = t325;
    *(uint8_t*)0x7fff001fee74 = t326;
    *(uint8_t*)0x7fff001fee73 = t327;
    *(uint8_t*)0x7fff001fee72 = t328;
    *(uint8_t*)0x7fff001fee71 = t329;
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
    *(uint8_t*)0x7fff001fee97 = t330;
    *(uint8_t*)0x7fff001fee96 = t331;
    *(uint8_t*)0x7fff001fee95 = t332;
    *(uint8_t*)0x7fff001fee94 = t333;
    *(uint8_t*)0x7fff001fee93 = t334;
    *(uint8_t*)0x7fff001fee92 = t335;
    *(uint8_t*)0x7fff001fee91 = t336;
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
    *(uint8_t*)0x7fff001feecf = t337;
    *(uint8_t*)0x7fff001feece = t338;
    *(uint8_t*)0x7fff001feecd = t339;
    *(uint8_t*)0x7fff001feecc = t340;
    *(uint8_t*)0x7fff001feecb = t341;
    *(uint8_t*)0x7fff001feeca = t342;
    *(uint8_t*)0x7fff001feec9 = t343;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t344;
    *(uint8_t*)0x7fff001fee26 = t345;
    *(uint8_t*)0x7fff001fee25 = t346;
    *(uint8_t*)0x7fff001fee24 = t347;
    *(uint8_t*)0x7fff001fee23 = t348;
    *(uint8_t*)0x7fff001fee22 = t349;
    *(uint8_t*)0x7fff001fee21 = t350;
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
    *(uint8_t*)0x7fff001fef2f = t351;
    *(uint8_t*)0x7fff001fef2e = t352;
    *(uint8_t*)0x7fff001fef2d = t353;
    *(uint8_t*)0x7fff001fef2c = t354;
    *(uint8_t*)0x7fff001fef2b = t355;
    *(uint8_t*)0x7fff001fef2a = t356;
    *(uint8_t*)0x7fff001fef29 = t357;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t358;
    *(uint8_t*)0x7fff001fef3e = t359;
    *(uint8_t*)0x7fff001fef3d = t360;
    *(uint8_t*)0x7fff001fef3c = t361;
    *(uint8_t*)0x7fff001fef3b = t362;
    *(uint8_t*)0x7fff001fef3a = t363;
    *(uint8_t*)0x7fff001fef39 = t364;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t365;
    *(uint8_t*)0x7fff001fef46 = t366;
    *(uint8_t*)0x7fff001fef45 = t367;
    *(uint8_t*)0x7fff001fef44 = t368;
    *(uint8_t*)0x7fff001fef43 = t369;
    *(uint8_t*)0x7fff001fef42 = t370;
    *(uint8_t*)0x7fff001fef41 = t371;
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
    *(uint8_t*)0x7fff001fef67 = t372;
    *(uint8_t*)0x7fff001fef66 = t373;
    *(uint8_t*)0x7fff001fef65 = t374;
    *(uint8_t*)0x7fff001fef64 = t375;
    *(uint8_t*)0x7fff001fef63 = t376;
    *(uint8_t*)0x7fff001fef62 = t377;
    *(uint8_t*)0x7fff001fef61 = t378;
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
    *(uint8_t*)0x7fff001fef97 = t379;
    *(uint8_t*)0x7fff001fef96 = t380;
    *(uint8_t*)0x7fff001fef95 = t381;
    *(uint8_t*)0x7fff001fef94 = t382;
    *(uint8_t*)0x7fff001fef93 = t383;
    *(uint8_t*)0x7fff001fef92 = t384;
    *(uint8_t*)0x7fff001fef91 = t385;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t386;
    *(uint8_t*)0x7fff001fef9e = t387;
    *(uint8_t*)0x7fff001fef9d = t388;
    *(uint8_t*)0x7fff001fef9c = t389;
    *(uint8_t*)0x7fff001fef9b = t390;
    *(uint8_t*)0x7fff001fef9a = t391;
    *(uint8_t*)0x7fff001fef99 = t392;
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
    *(uint8_t*)0x7fff001fefb7 = t393;
    *(uint8_t*)0x7fff001fefb6 = t394;
    *(uint8_t*)0x7fff001fefb5 = t395;
    *(uint8_t*)0x7fff001fefb4 = t396;
    *(uint8_t*)0x7fff001fefb3 = t397;
    *(uint8_t*)0x7fff001fefb2 = t398;
    *(uint8_t*)0x7fff001fefb1 = t399;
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

    // 0x1404916d0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140169c6a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140169c7b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c13659: push rbp
    *(uint8_t*)0x7fff001fee37 = t372;
    *(uint8_t*)0x7fff001fee36 = t373;
    *(uint8_t*)0x7fff001fee35 = t374;
    *(uint8_t*)0x7fff001fee34 = t375;
    *(uint8_t*)0x7fff001fee33 = t376;
    *(uint8_t*)0x7fff001fee32 = t377;
    *(uint8_t*)0x7fff001fee31 = t378;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c13674: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x140c136c5: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v2864;

    // 0x140c13725: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v2972;

    // 0x140c1372f: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x140c1373f: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v2898;

    // 0x140c13768: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v2968;

    // 0x140c1377c: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3078;

    // 0x140c137cc: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3171;

    // 0x140c137db: mov dword ptr [rbp - 0x12c], ecx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint32_t*)0x7fff001fed04 = 0x1;

    // 0x140c137e4: mov dword ptr [rbp - 0x130], eax
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint8_t*)0x7fff001fed00 = 0x1;
    *(uint32_t*)0x7fff001fed00 = 0x1;

    // 0x140c137ee: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3211;

    // 0x140c13806: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb6abd2efa6e28cd2;

    // 0x140c1380d: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3252;

    // 0x140c1381d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe46aff08693e4fce;

    // 0x140c13833: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe46aff08693e4fcd;

    // 0x140c1383d: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v3303;

    // 0x140c1384b: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x140c13852: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v3331;

    // 0x140c13868: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3382;

    // 0x140c13876: mov qword ptr [rbp - 0x188], r15
    *(uint8_t*)0x7fff001fecaf = 0xef;
    *(uint8_t*)0x7fff001fecae = 0xa1;
    *(uint8_t*)0x7fff001fecad = 0x2f;
    *(uint8_t*)0x7fff001fecac = 0x7;
    *(uint8_t*)0x7fff001fecab = 0x13;
    *(uint8_t*)0x7fff001fecaa = 0x61;
    *(uint8_t*)0x7fff001feca9 = 0xca;
    *(uint64_t*)0x7fff001feca8 = v3404;

    // 0x140c13895: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t400;
    *(uint8_t*)0x7fff001fed86 = t401;
    *(uint8_t*)0x7fff001fed85 = t402;
    *(uint8_t*)0x7fff001fed84 = t403;
    *(uint8_t*)0x7fff001fed83 = t404;
    *(uint8_t*)0x7fff001fed82 = t405;
    *(uint8_t*)0x7fff001fed81 = t406;
    *(uint64_t*)0x7fff001fed80 = v3434;

    // 0x140c138ac: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t407;
    *(uint8_t*)0x7fff001fed96 = t408;
    *(uint8_t*)0x7fff001fed95 = t409;
    *(uint8_t*)0x7fff001fed94 = t410;
    *(uint8_t*)0x7fff001fed93 = t411;
    *(uint8_t*)0x7fff001fed92 = t412;
    *(uint8_t*)0x7fff001fed91 = t413;
    *(uint64_t*)0x7fff001fed90 = v3457;

    // 0x140c13922: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t414;
    *(uint8_t*)0x7fff001fedbe = t415;
    *(uint8_t*)0x7fff001fedbd = t416;
    *(uint8_t*)0x7fff001fedbc = t417;
    *(uint8_t*)0x7fff001fedbb = t418;
    *(uint8_t*)0x7fff001fedba = t419;
    *(uint8_t*)0x7fff001fedb9 = t420;
    *(uint64_t*)0x7fff001fedb8 = v3596;

    // 0x140c13929: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3614;

    // 0x140c1393a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t421;
    *(uint8_t*)0x7fff001fee06 = t422;
    *(uint8_t*)0x7fff001fee05 = t423;
    *(uint8_t*)0x7fff001fee04 = t424;
    *(uint8_t*)0x7fff001fee03 = t425;
    *(uint8_t*)0x7fff001fee02 = t426;
    *(uint8_t*)0x7fff001fee01 = t427;
    *(uint64_t*)0x7fff001fee00 = v3476;

    // 0x140c13960: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t428;
    *(uint8_t*)0x7fff001fed26 = t429;
    *(uint8_t*)0x7fff001fed25 = t430;
    *(uint8_t*)0x7fff001fed24 = t431;
    *(uint8_t*)0x7fff001fed23 = t432;
    *(uint8_t*)0x7fff001fed22 = t433;
    *(uint8_t*)0x7fff001fed21 = t434;
    *(uint64_t*)0x7fff001fed20 = v3565;

    // 0x140c13977: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t435;
    *(uint8_t*)0x7fff001fed36 = t436;
    *(uint8_t*)0x7fff001fed35 = t437;
    *(uint8_t*)0x7fff001fed34 = t438;
    *(uint8_t*)0x7fff001fed33 = t439;
    *(uint8_t*)0x7fff001fed32 = t440;
    *(uint8_t*)0x7fff001fed31 = t441;
    *(uint64_t*)0x7fff001fed30 = v3716;

    // 0x140c139c0: cmp r11, rcx
    *(bytes<0>*)<sym> = t442;

    // 0x140c139c6: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3818;

    // 0x140c13a33: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3284;

    // 0x140c13a3a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3950;

    // 0x140c13a50: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t443;
    *(uint8_t*)0x7fff001fec96 = t444;
    *(uint8_t*)0x7fff001fec95 = t445;
    *(uint8_t*)0x7fff001fec94 = t446;
    *(uint8_t*)0x7fff001fec93 = t447;
    *(uint8_t*)0x7fff001fec92 = t448;
    *(uint8_t*)0x7fff001fec91 = t449;
    *(uint64_t*)0x7fff001fec90 = v3984;

    // 0x140c13a5a: mov esi, ecx
    *(bytes<0>*)<sym> = t450;

    // 0x140c13a5c: mov dword ptr [rbp - 0x11c], ecx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = t451;
    *(uint32_t*)0x7fff001fed14 = t450;

    // 0x140c13a6f: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t452;
    *(uint8_t*)0x7fff001fedb6 = t453;
    *(uint8_t*)0x7fff001fedb5 = t454;
    *(uint8_t*)0x7fff001fedb4 = t455;
    *(uint8_t*)0x7fff001fedb3 = t456;
    *(uint8_t*)0x7fff001fedb2 = t457;
    *(uint8_t*)0x7fff001fedb1 = t458;
    *(uint64_t*)0x7fff001fedb0 = v3833;

    // 0x140c13aa4: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t459;
    *(uint8_t*)0x7fff001fec9e = t460;
    *(uint8_t*)0x7fff001fec9d = t461;
    *(uint8_t*)0x7fff001fec9c = t462;
    *(uint8_t*)0x7fff001fec9b = t463;
    *(uint8_t*)0x7fff001fec9a = t464;
    *(uint8_t*)0x7fff001fec99 = t465;
    *(uint64_t*)0x7fff001fec98 = v4092;

    // 0x140c13aae: mov eax, ecx
    *(bytes<0>*)<sym> = t466;

    // 0x140c13ab0: mov dword ptr [rbp - 0x118], ecx
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = t467;
    *(uint32_t*)0x7fff001fed18 = t466;

    // 0x140c13af6: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t468;
    *(uint8_t*)0x7fff001feca6 = t469;
    *(uint8_t*)0x7fff001feca5 = t470;
    *(uint8_t*)0x7fff001feca4 = t471;
    *(uint8_t*)0x7fff001feca3 = t472;
    *(uint8_t*)0x7fff001feca2 = t473;
    *(uint8_t*)0x7fff001feca1 = t474;
    *(uint64_t*)0x7fff001feca0 = v4196;

    // 0x140c13b00: mov dword ptr [rbp - 0x114], eax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = t475;
    *(uint32_t*)0x7fff001fed1c = t476;

    // 0x140c13b47: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x140c13b73: movzx ecx, bl
    *(bytes<0>*)<sym> = t477;
    *(bytes<0>*)<sym> = t478;

    // 0x140c13b76: mov dword ptr [rbp - 0x128], ecx
    *(uint8_t*)0x7fff001fed0b = t479;
    *(uint8_t*)0x7fff001fed0a = t480;
    *(uint8_t*)0x7fff001fed09 = t481;
    *(uint8_t*)0x7fff001fed08 = v4344;
    *(uint32_t*)0x7fff001fed08 = v4345;

    // 0x140c13b7c: and ecx, eax
    *(bytes<0>*)<sym> = t482;

    // 0x140c13b7e: or ecx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t483;

    // 0x140c13b84: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4371;

    // 0x140c13ba2: cmp r11, rcx
    *(bytes<0>*)<sym> = t484;

    // 0x140c13ba8: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = t485;
    *(uint8_t*)0x7fff001fee2d = t485;

    // 0x140c13bb8: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t486;
    *(uint8_t*)0x7fff001fee26 = t487;
    *(uint8_t*)0x7fff001fee25 = t488;
    *(uint8_t*)0x7fff001fee24 = t489;
    *(uint8_t*)0x7fff001fee23 = t490;
    *(uint8_t*)0x7fff001fee22 = t491;
    *(uint8_t*)0x7fff001fee21 = t492;
    *(uint64_t*)0x7fff001fee20 = v4229;

    // 0x140c13be1: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t493;
    *(uint8_t*)0x7fff001fed56 = t494;
    *(uint8_t*)0x7fff001fed55 = t495;
    *(uint8_t*)0x7fff001fed54 = t496;
    *(uint8_t*)0x7fff001fed53 = t497;
    *(uint8_t*)0x7fff001fed52 = t498;
    *(uint8_t*)0x7fff001fed51 = t499;
    *(uint64_t*)0x7fff001fed50 = v4342;

    // 0x140c13bf2: cmp r12, rcx
    *(bytes<0>*)<sym> = t500;

    // 0x140c13bf9: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = t501;
    *(uint8_t*)0x7fff001fee2f = t501;

    // 0x140c13c36: cmp r12, rcx
    *(bytes<0>*)<sym> = t502;

    // 0x140c13c3d: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = t503;
    *(uint8_t*)0x7fff001fee2e = t503;

    // 0x140c13c41: mov ecx, r8d
    *(bytes<0>*)<sym> = t504;

    // 0x140c13c49: movzx edi, cl
    *(bytes<0>*)<sym> = t505;
    *(bytes<0>*)<sym> = t506;

    // 0x140c13c4e: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4618;

    // 0x140c13c64: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x774095b692d7e682;

    // 0x140c13cd9: mov dword ptr [rbp - 0x124], esi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint32_t*)0x7fff001fed0c = 0x0;

    // 0x140c13cee: cmp r12, rcx
    *(bytes<0>*)<sym> = t507;

    // 0x140c13cf4: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee08 = t508;
    *(uint32_t*)0x7fff001fee08 = t509;

    // 0x140c13d04: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t510;
    *(uint8_t*)0x7fff001fed5e = t511;
    *(uint8_t*)0x7fff001fed5d = t512;
    *(uint8_t*)0x7fff001fed5c = t513;
    *(uint8_t*)0x7fff001fed5b = t514;
    *(uint8_t*)0x7fff001fed5a = t515;
    *(uint8_t*)0x7fff001fed59 = t516;
    *(uint64_t*)0x7fff001fed58 = v4714;

    // 0x140c13d2a: mov esi, eax
    *(bytes<0>*)<sym> = t509;

    // 0x140c13d3e: cmp r12, rcx
    *(bytes<0>*)<sym> = t517;

    // 0x140c13d44: mov dword ptr [rbp - 0x6c], eax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = t518;
    *(uint32_t*)0x7fff001fedc4 = t519;

    // 0x140c13d80: cmp r12, rcx
    *(bytes<0>*)<sym> = t520;

    // 0x140c13d8d: mov dword ptr [rbp - 0x120], r8d
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint8_t*)0x7fff001fed10 = t521;
    *(uint32_t*)0x7fff001fed10 = t522;

    // 0x140c13d94: mov ecx, eax
    *(bytes<0>*)<sym> = t519;

    // 0x140c13d96: and ecx, r8d
    *(bytes<0>*)<sym> = t523;

    // 0x140c13d9b: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5011;

    // 0x140c13dac: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v5043;

    // 0x140c13db7: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5056;

    // 0x140c13dbe: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5069;

    // 0x140c13dc8: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5087;

    // 0x140c13e4a: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x99;
    *(uint8_t*)0x7fff001fecbe = 0x47;
    *(uint8_t*)0x7fff001fecbd = 0x9f;
    *(uint8_t*)0x7fff001fecbc = 0xbe;
    *(uint8_t*)0x7fff001fecbb = 0x2c;
    *(uint8_t*)0x7fff001fecba = 0x40;
    *(uint8_t*)0x7fff001fecb9 = 0xc9;
    *(uint64_t*)0x7fff001fecb8 = v5220;

    // 0x140c13e6b: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0xd7;
    *(uint8_t*)0x7fff001fecc6 = 0x88;
    *(uint8_t*)0x7fff001fecc5 = 0x6e;
    *(uint8_t*)0x7fff001fecc4 = 0x1c;
    *(uint8_t*)0x7fff001fecc3 = 0xc9;
    *(uint8_t*)0x7fff001fecc2 = 0xe;
    *(uint8_t*)0x7fff001fecc1 = 0x1b;
    *(uint64_t*)0x7fff001fecc0 = v5250;

    // 0x140c13e7f: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v4765;

    // 0x140c13ee3: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0x93;
    *(uint8_t*)0x7fff001fecb6 = 0xf1;
    *(uint8_t*)0x7fff001fecb5 = 0x96;
    *(uint8_t*)0x7fff001fecb4 = 0xc;
    *(uint8_t*)0x7fff001fecb3 = 0x73;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0x43;
    *(uint64_t*)0x7fff001fecb0 = v5400;

    // 0x140c13f0d: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5441;

    // 0x140c13f1b: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5425;

    // 0x140c13f64: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5555;

    // 0x140c13f99: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5621;

    // 0x140c13fcd: cmp rdi, rsi
    *(bytes<0>*)<sym> = v5485;

    // 0x140c13fd4: cmp r8, rsi
    *(bytes<0>*)<sym> = v5649;

    // 0x140c13ff2: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c13ffb: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c14027: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x3d;
    *(uint64_t*)0x7fff001fedf0 = v5802;

    // 0x140c14034: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x29;
    *(uint8_t*)0x7fff001fecd6 = 0x64;
    *(uint8_t*)0x7fff001fecd5 = 0xbe;
    *(uint8_t*)0x7fff001fecd4 = 0x8c;
    *(uint8_t*)0x7fff001fecd3 = 0xff;
    *(uint8_t*)0x7fff001fecd2 = 0xc6;
    *(uint8_t*)0x7fff001fecd1 = 0x6f;
    *(uint64_t*)0x7fff001fecd0 = v5791;

    // 0x140c1407c: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t524;
    *(uint8_t*)0x7fff001fed26 = t525;
    *(uint8_t*)0x7fff001fed25 = t526;
    *(uint8_t*)0x7fff001fed24 = t527;
    *(uint8_t*)0x7fff001fed23 = t528;
    *(uint8_t*)0x7fff001fed22 = t529;
    *(uint8_t*)0x7fff001fed21 = t530;
    *(uint64_t*)0x7fff001fed20 = v5907;

    // 0x140c1408b: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x29;
    *(uint8_t*)0x7fff001fecce = 0x64;
    *(uint8_t*)0x7fff001feccd = 0xbe;
    *(uint8_t*)0x7fff001feccc = 0x8c;
    *(uint8_t*)0x7fff001feccb = 0xff;
    *(uint8_t*)0x7fff001fecca = 0xc6;
    *(uint8_t*)0x7fff001fecc9 = 0x6f;
    *(uint64_t*)0x7fff001fecc8 = v5929;

    // 0x140c140b6: and r11d, ecx
    *(bytes<0>*)<sym> = t531;

    // 0x140c140f3: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x84;
    *(uint8_t*)0x7fff001fed4e = 0xda;
    *(uint8_t*)0x7fff001fed4d = 0x4;
    *(uint8_t*)0x7fff001fed4c = 0x9b;
    *(uint8_t*)0x7fff001fed4b = 0xf4;
    *(uint8_t*)0x7fff001fed4a = 0xeb;
    *(uint8_t*)0x7fff001fed49 = 0x37;
    *(uint64_t*)0x7fff001fed48 = v6037;

    // 0x140c140fe: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t532;
    *(uint8_t*)0x7fff001fed76 = t533;
    *(uint8_t*)0x7fff001fed75 = t534;
    *(uint8_t*)0x7fff001fed74 = t535;
    *(uint8_t*)0x7fff001fed73 = t536;
    *(uint8_t*)0x7fff001fed72 = t537;
    *(uint8_t*)0x7fff001fed71 = t538;
    *(uint64_t*)0x7fff001fed70 = v5979;

    // 0x140c1416f: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t539;
    *(uint8_t*)0x7fff001fed36 = t540;
    *(uint8_t*)0x7fff001fed35 = t541;
    *(uint8_t*)0x7fff001fed34 = t542;
    *(uint8_t*)0x7fff001fed33 = t543;
    *(uint8_t*)0x7fff001fed32 = t544;
    *(uint8_t*)0x7fff001fed31 = t545;
    *(uint64_t*)0x7fff001fed30 = v6181;

    // 0x140c141d4: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t546;
    *(uint8_t*)0x7fff001fed3e = t547;
    *(uint8_t*)0x7fff001fed3d = t548;
    *(uint8_t*)0x7fff001fed3c = t549;
    *(uint8_t*)0x7fff001fed3b = t550;
    *(uint8_t*)0x7fff001fed3a = t551;
    *(uint8_t*)0x7fff001fed39 = t552;
    *(uint64_t*)0x7fff001fed38 = v6292;

    // 0x140c1421e: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0xca;
    *(uint8_t*)0x7fff001fedbe = 0x7f;
    *(uint8_t*)0x7fff001fedbd = 0x7d;
    *(uint8_t*)0x7fff001fedbc = 0x8e;
    *(uint8_t*)0x7fff001fedbb = 0x19;
    *(uint8_t*)0x7fff001fedba = 0x77;
    *(uint8_t*)0x7fff001fedb9 = 0x61;
    *(uint64_t*)0x7fff001fedb8 = v6384;

    // 0x140c14240: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t553;
    *(uint8_t*)0x7fff001fed9e = t554;
    *(uint8_t*)0x7fff001fed9d = t555;
    *(uint8_t*)0x7fff001fed9c = t556;
    *(uint8_t*)0x7fff001fed9b = t557;
    *(uint8_t*)0x7fff001fed9a = t558;
    *(uint8_t*)0x7fff001fed99 = t559;
    *(uint64_t*)0x7fff001fed98 = v6427;

    // 0x140c1426a: mov ecx, edx
    *(bytes<0>*)<sym> = t560;

    // 0x140c1426c: and ecx, 0x37fa912c
    *(bytes<0>*)<sym> = t561;

    // 0x140c14272: add ecx, ecx
    *(bytes<0>*)<sym> = t562;

    // 0x140c14274: mov edx, edx
    *(bytes<0>*)<sym> = t560;

    // 0x140c14285: cmp rdx, rsi
    *(bytes<0>*)<sym> = t563;

    // 0x140c1428b: cmp rsi, r11
    *(bytes<0>*)<sym> = t564;

    // 0x140c1428e: sbb ecx, 0
    *(bytes<0>*)<sym> = t565;

    // 0x140c14315: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6696;

    // 0x140c14323: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v6716;

    // 0x140c1432d: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t566;
    *(uint8_t*)0x7fff001fee26 = t567;
    *(uint8_t*)0x7fff001fee25 = t568;
    *(uint8_t*)0x7fff001fee24 = t569;
    *(uint8_t*)0x7fff001fee23 = t570;
    *(uint8_t*)0x7fff001fee22 = t571;
    *(uint8_t*)0x7fff001fee21 = t572;
    *(uint64_t*)0x7fff001fee20 = v6736;

    // 0x140c14335: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6755;

    // 0x140c14340: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t573;
    *(uint8_t*)0x7fff001fed5e = t574;
    *(uint8_t*)0x7fff001fed5d = t575;
    *(uint8_t*)0x7fff001fed5c = t576;
    *(uint8_t*)0x7fff001fed5b = t577;
    *(uint8_t*)0x7fff001fed5a = t578;
    *(uint8_t*)0x7fff001fed59 = t579;
    *(uint64_t*)0x7fff001fed58 = v6770;

    // 0x140c14369: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c143a4: cmp r15, r13
    *(bytes<0>*)<sym> = v6621;

    // 0x140c143aa: cmp r12, r13
    *(bytes<0>*)<sym> = v6650;

    // 0x140c143c8: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t580;
    *(uint8_t*)0x7fff001fed56 = t581;
    *(uint8_t*)0x7fff001fed55 = t582;
    *(uint8_t*)0x7fff001fed54 = t583;
    *(uint8_t*)0x7fff001fed53 = t584;
    *(uint8_t*)0x7fff001fed52 = t585;
    *(uint8_t*)0x7fff001fed51 = t586;
    *(uint64_t*)0x7fff001fed50 = v6962;

    // 0x140c143e7: mov qword ptr [rdx + r14], r9
    *(uint8_t*)0x7fff001fec6f = t587;
    *(uint8_t*)0x7fff001fec6e = t588;
    *(uint8_t*)0x7fff001fec6d = t589;
    *(uint8_t*)0x7fff001fec6c = t590;
    *(uint8_t*)0x7fff001fec6b = t591;
    *(uint8_t*)0x7fff001fec6a = t592;
    *(uint8_t*)0x7fff001fec69 = t593;
    *(uint64_t*)0x7fff001fec68 = v6977;

    // 0x140c14403: cmp edi, 0x3d1d60dd
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c1447d: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x1e8eb06e8;

    // 0x140c144cb: mov qword ptr [rcx + r10], rbx
    *(uint8_t*)0x7fff001fec6f = 0xd7;
    *(uint8_t*)0x7fff001fec6e = 0x88;
    *(uint8_t*)0x7fff001fec6d = 0x6e;
    *(uint8_t*)0x7fff001fec6c = 0x1c;
    *(uint8_t*)0x7fff001fec6b = 0xc9;
    *(uint8_t*)0x7fff001fec6a = 0xe;
    *(uint8_t*)0x7fff001fec69 = 0x1b;
    *(uint64_t*)0x7fff001fec68 = v7269;

    // 0x140c14591: mov qword ptr [rcx + rbx], r14
    *(uint8_t*)0x7fff001ff00f = 0x29;
    *(uint8_t*)0x7fff001ff00e = 0x64;
    *(uint8_t*)0x7fff001ff00d = 0xbe;
    *(uint8_t*)0x7fff001ff00c = 0x8c;
    *(uint8_t*)0x7fff001ff00b = 0xff;
    *(uint8_t*)0x7fff001ff00a = 0xc6;
    *(uint8_t*)0x7fff001ff009 = 0x6f;
    *(uint64_t*)0x7fff001ff008 = v7485;

    // 0x140c145ab: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc06292403ca8502a;

    // 0x140c145e2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t594;
    *(uint8_t*)0x7fff001fee26 = t595;
    *(uint8_t*)0x7fff001fee25 = t596;
    *(uint8_t*)0x7fff001fee24 = t597;
    *(uint8_t*)0x7fff001fee23 = t598;
    *(uint8_t*)0x7fff001fee22 = t599;
    *(uint8_t*)0x7fff001fee21 = t600;
    *(uint64_t*)0x7fff001fee20 = v7590;

    // 0x140c1464b: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t601;
    *(uint8_t*)0x7fff001fed2e = t602;
    *(uint8_t*)0x7fff001fed2d = t603;
    *(uint8_t*)0x7fff001fed2c = t604;
    *(uint8_t*)0x7fff001fed2b = t605;
    *(uint8_t*)0x7fff001fed2a = t606;
    *(uint8_t*)0x7fff001fed29 = t607;
    *(uint64_t*)0x7fff001fed28 = v7701;

    // 0x140c146ac: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v7800;

    // 0x140c147dc: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t608;
    *(uint8_t*)0x7fff001fee1e = t609;
    *(uint8_t*)0x7fff001fee1d = t610;
    *(uint8_t*)0x7fff001fee1c = t611;
    *(uint8_t*)0x7fff001fee1b = t612;
    *(uint8_t*)0x7fff001fee1a = t613;
    *(uint8_t*)0x7fff001fee19 = t614;
    *(uint64_t*)0x7fff001fee18 = v8129;

    // 0x140c14883: and r13d, 0x3395fe
    *(bytes<0>*)<sym> = t615;

    // 0x140c14890: cmp r11, r15
    *(bytes<0>*)<sym> = t616;

    // 0x140c14897: or r13d, eax
    *(bytes<0>*)<sym> = t617;

    // 0x140c1489a: cmp r15, r12
    *(bytes<0>*)<sym> = t618;

    // 0x140c148ab: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = t619;
    *(uint8_t*)0x7fff001fee46 = t620;
    *(uint8_t*)0x7fff001fee45 = t621;
    *(uint8_t*)0x7fff001fee44 = t622;
    *(uint8_t*)0x7fff001fee43 = t623;
    *(uint8_t*)0x7fff001fee42 = t624;
    *(uint8_t*)0x7fff001fee41 = t625;
    *(uint64_t*)0x7fff001fee40 = v8350;

    // 0x140c148b2: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t626;
    *(uint8_t*)0x7fff001fee4e = t627;
    *(uint8_t*)0x7fff001fee4d = t628;
    *(uint8_t*)0x7fff001fee4c = t629;
    *(uint8_t*)0x7fff001fee4b = t630;
    *(uint8_t*)0x7fff001fee4a = t631;
    *(uint8_t*)0x7fff001fee49 = t632;
    *(uint64_t*)0x7fff001fee48 = v8363;

    // 0x140c148bd: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t633;
    *(uint8_t*)0x7fff001fee76 = t634;
    *(uint8_t*)0x7fff001fee75 = t635;
    *(uint8_t*)0x7fff001fee74 = t636;
    *(uint8_t*)0x7fff001fee73 = t637;
    *(uint8_t*)0x7fff001fee72 = t638;
    *(uint8_t*)0x7fff001fee71 = t639;
    *(uint64_t*)0x7fff001fee70 = v8376;

    // 0x140c148c5: mov qword ptr [r15 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8389;

    // 0x140c148cc: mov qword ptr [r15 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t640;
    *(uint8_t*)0x7fff001fef2e = t641;
    *(uint8_t*)0x7fff001fef2d = t642;
    *(uint8_t*)0x7fff001fef2c = t643;
    *(uint8_t*)0x7fff001fef2b = t644;
    *(uint8_t*)0x7fff001fef2a = t645;
    *(uint8_t*)0x7fff001fef29 = t646;
    *(uint64_t*)0x7fff001fef28 = v7864;

    // 0x140c148d7: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t647;
    *(uint8_t*)0x7fff001fef36 = t648;
    *(uint8_t*)0x7fff001fef35 = t649;
    *(uint8_t*)0x7fff001fef34 = t650;
    *(uint8_t*)0x7fff001fef33 = t651;
    *(uint8_t*)0x7fff001fef32 = t652;
    *(uint8_t*)0x7fff001fef31 = t653;
    *(uint64_t*)0x7fff001fef30 = v8413;

    // 0x140c148de: mov qword ptr [r15 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t654;
    *(uint8_t*)0x7fff001fef66 = t655;
    *(uint8_t*)0x7fff001fef65 = t656;
    *(uint8_t*)0x7fff001fef64 = t657;
    *(uint8_t*)0x7fff001fef63 = t658;
    *(uint8_t*)0x7fff001fef62 = t659;
    *(uint8_t*)0x7fff001fef61 = t660;
    *(uint64_t*)0x7fff001fef60 = v8164;

    // 0x140c148ec: mov qword ptr [r15 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8437;

    // 0x140c148f3: adc ebx, 0
    *(bytes<0>*)<sym> = t661;

    // 0x140c148f6: sub ebx, r13d
    *(bytes<0>*)<sym> = t662;

    // 0x140c148f9: add ebx, 0x59caff
    *(bytes<0>*)<sym> = t663;

    // 0x140c14947: mov qword ptr [r15 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t664;
    *(uint8_t*)0x7fff001fefb6 = t665;
    *(uint8_t*)0x7fff001fefb5 = t666;
    *(uint8_t*)0x7fff001fefb4 = t667;
    *(uint8_t*)0x7fff001fefb3 = t668;
    *(uint8_t*)0x7fff001fefb2 = t669;
    *(uint8_t*)0x7fff001fefb1 = t670;
    *(uint64_t*)0x7fff001fefb0 = v8604;

    // 0x140c14966: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xb4;
    *(uint8_t*)0x7fff001fed8e = 0xb0;
    *(uint8_t*)0x7fff001fed8d = 0x4;
    *(uint8_t*)0x7fff001fed8c = 0x3e;
    *(uint8_t*)0x7fff001fed8b = 0x19;
    *(uint8_t*)0x7fff001fed8a = 0x14;
    *(uint8_t*)0x7fff001fed89 = 0x2c;
    *(uint64_t*)0x7fff001fed88 = v8635;

    // 0x140c14970: mov esi, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t466;

    // 0x140c14978: mov edx, dword ptr [rbp - 0x114]
    *(bytes<0>*)<sym> = t476;

    // 0x140c14980: mov ecx, dword ptr [rbp - 0x11c]
    *(bytes<0>*)<sym> = t450;

    // 0x140c14991: and ecx, edx
    *(bytes<0>*)<sym> = t671;

    // 0x140c14993: and esi, ecx
    *(bytes<0>*)<sym> = t672;

    // 0x140c149af: or edx, esi
    *(bytes<0>*)<sym> = t673;

    // 0x140c149b3: movzx esi, dil
    *(bytes<0>*)<sym> = t674;
    *(bytes<0>*)<sym> = t675;

    // 0x140c149c2: mov dword ptr [rbp - 0xb0], edx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x140c149eb: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0xa1;
    *(uint8_t*)0x7fff001fee1e = 0xdc;
    *(uint8_t*)0x7fff001fee1d = 0x68;
    *(uint8_t*)0x7fff001fee1c = 0x3e;
    *(uint8_t*)0x7fff001fee1b = 0x27;
    *(uint8_t*)0x7fff001fee1a = 0x31;
    *(uint8_t*)0x7fff001fee19 = 0x35;
    *(uint64_t*)0x7fff001fee18 = v8809;

    // 0x140c14a0d: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140c14a84: mov eax, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t519;

    // 0x140c14a87: mov edx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t509;

    // 0x140c14a8c: mov r8d, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = t522;

    // 0x140c14a93: and edx, r8d
    *(bytes<0>*)<sym> = t676;

    // 0x140c14a96: mov dword ptr [rbp - 0x28], edx
    *(uint8_t*)0x7fff001fee0b = t677;
    *(uint8_t*)0x7fff001fee0a = t678;
    *(uint8_t*)0x7fff001fee09 = t679;
    *(uint8_t*)0x7fff001fee08 = t680;
    *(uint32_t*)0x7fff001fee08 = v9010;

    // 0x140c14aa1: lea eax, [r9 + rsi]
    *(bytes<0>*)<sym> = t681;

    // 0x140c14ac4: mov dword ptr [rbp - 0x10], edx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x140c14ad1: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0xca;
    *(uint8_t*)0x7fff001fedb6 = 0x7f;
    *(uint8_t*)0x7fff001fedb5 = 0x7d;
    *(uint8_t*)0x7fff001fedb4 = 0x8f;
    *(uint8_t*)0x7fff001fedb3 = 0x59;
    *(uint8_t*)0x7fff001fedb2 = 0x77;
    *(uint8_t*)0x7fff001fedb1 = 0x9e;
    *(uint64_t*)0x7fff001fedb0 = v8920;

    // 0x140c14b11: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9171;

    // 0x140c14b2c: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9215;

    // 0x140c14b30: lea edx, [r8 + rdi]
    *(bytes<0>*)<sym> = t682;

    // 0x140c14b34: mov dword ptr [rbp - 0x24], edx
    *(uint8_t*)0x7fff001fee0f = t683;
    *(uint8_t*)0x7fff001fee0e = t684;
    *(uint8_t*)0x7fff001fee0d = t685;
    *(uint8_t*)0x7fff001fee0c = t686;
    *(uint32_t*)0x7fff001fee0c = v9230;

    // 0x140c14b37: mov edx, edi
    *(bytes<0>*)<sym> = t687;

    // 0x140c14b3d: sub edi, esi
    *(bytes<0>*)<sym> = t688;

    // 0x140c14b3f: add edi, eax
    *(bytes<0>*)<sym> = t689;

    // 0x140c14b55: shr edx, 8
    *(bytes<0>*)<sym> = t690;

    // 0x140c14b5b: add edx, r8d
    *(bytes<0>*)<sym> = t691;

    // 0x140c14b79: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9339;

    // 0x140c14b7d: mov r15d, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t519;

    // 0x140c14ba6: mov r15d, r9d
    *(bytes<0>*)<sym> = t692;

    // 0x140c14ba9: shr r15d, 8
    *(bytes<0>*)<sym> = t693;

    // 0x140c14bad: add r15d, ebx
    *(bytes<0>*)<sym> = t694;

    // 0x140c14bfd: mov word ptr [r12 + 0x199], r11w
    *(uint8_t*)0x7fff001fefda = 0xc0;
    *(uint8_t*)0x7fff001fefd9 = 0xe3;
    *(uint16_t*)0x7fff001fefd9 = 0xc0e3;

    // 0x140c14c0a: mov byte ptr [r12 + 0x19b], r11b
    *(uint8_t*)0x7fff001fefdb = 0xdf;

    // 0x140c14c58: add r9d, r11d
    *(bytes<0>*)<sym> = t695;

    // 0x140c14c87: mov dword ptr [r12 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = 0xcc;
    *(uint8_t*)0x7fff001fefde = 0x31;
    *(uint8_t*)0x7fff001fefdd = 0x2a;
    *(uint8_t*)0x7fff001fefdc = 0xa2;
    *(uint32_t*)0x7fff001fefdc = 0xcc312aa2;

    // 0x140c14c95: mov ecx, eax
    *(bytes<0>*)<sym> = t696;

    // 0x140c14cca: mov byte ptr [r12 + 0x1a0], bl
    *(uint8_t*)0x7fff001fefe0 = 0x75;

    // 0x140c14cd2: mov word ptr [r12 + 0x1a1], dx
    *(uint8_t*)0x7fff001fefe2 = 0xa8;
    *(uint8_t*)0x7fff001fefe1 = 0xee;
    *(uint16_t*)0x7fff001fefe1 = 0xa8ee;

    // 0x140c14cde: mov byte ptr [r12 + 0x1a3], dl
    *(uint8_t*)0x7fff001fefe3 = 0xd3;

    // 0x140c14cf1: mov dword ptr [r12 + 0x1a4], eax
    *(uint8_t*)0x7fff001fefe7 = 0x73;
    *(uint8_t*)0x7fff001fefe6 = 0xe;
    *(uint8_t*)0x7fff001fefe5 = 0x18;
    *(uint8_t*)0x7fff001fefe4 = 0x37;
    *(uint32_t*)0x7fff001fefe4 = 0x730e1837;

    // 0x140c14d07: mov byte ptr [r12 + 0x1a8], 0x7a
    *(uint8_t*)0x7fff001fefe8 = 0x7a;

    // 0x140c14d17: mov qword ptr [r12 + 0x1a9], rax
    *(uint8_t*)0x7fff001feff0 = t697;
    *(uint8_t*)0x7fff001fefef = t698;
    *(uint8_t*)0x7fff001fefee = t699;
    *(uint8_t*)0x7fff001fefed = t700;
    *(uint8_t*)0x7fff001fefec = t701;
    *(uint8_t*)0x7fff001fefeb = t702;
    *(uint8_t*)0x7fff001fefea = t703;
    *(uint64_t*)0x7fff001fefe9 = v9883;

    // 0x1404000a7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = 0x1404000ac;

    // 0x1404000b4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint64_t*)0x7fff001feff8 = 0x1404000b8;

    // 0x2964be8cffc66fce: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t704;
    *(uint8_t*)0x2964be8cffc66fce = t704;

    // 0x2964be8cffc66fd0: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t705;
    *(uint8_t*)0x2964be8cffc66fce = t705;

    // 0x2964be8cffc66fd2: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t706;
    *(uint8_t*)0x2964be8cffc66fce = t706;

    // 0x2964be8cffc66fd4: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t707;
    *(uint8_t*)0x2964be8cffc66fce = t707;

    // 0x2964be8cffc66fd6: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t708;
    *(uint8_t*)0x2964be8cffc66fce = t708;

    // 0x2964be8cffc66fd8: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t709;
    *(uint8_t*)0x2964be8cffc66fce = t709;

    // 0x2964be8cffc66fda: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t710;
    *(uint8_t*)0x2964be8cffc66fce = t710;

    // 0x2964be8cffc66fdc: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t711;
    *(uint8_t*)0x2964be8cffc66fce = t711;

    // 0x2964be8cffc66fde: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t712;
    *(uint8_t*)0x2964be8cffc66fce = t712;

    // 0x2964be8cffc66fe0: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t713;
    *(uint8_t*)0x2964be8cffc66fce = t713;

    // 0x2964be8cffc66fe2: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t714;
    *(uint8_t*)0x2964be8cffc66fce = t714;

    // 0x2964be8cffc66fe4: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t715;
    *(uint8_t*)0x2964be8cffc66fce = t715;

    // 0x2964be8cffc66fe6: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t716;
    *(uint8_t*)0x2964be8cffc66fce = t716;

    // 0x2964be8cffc66fe8: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t717;
    *(uint8_t*)0x2964be8cffc66fce = t717;

    // 0x2964be8cffc66fea: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t718;
    *(uint8_t*)0x2964be8cffc66fce = t718;

    // 0x2964be8cffc66fec: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t719;
    *(uint8_t*)0x2964be8cffc66fce = t719;

    // 0x2964be8cffc66fee: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t720;
    *(uint8_t*)0x2964be8cffc66fce = t720;

    // 0x2964be8cffc66ff0: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t721;
    *(uint8_t*)0x2964be8cffc66fce = t721;

    // 0x2964be8cffc66ff2: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t722;
    *(uint8_t*)0x2964be8cffc66fce = t722;

    // 0x2964be8cffc66ff4: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t723;
    *(uint8_t*)0x2964be8cffc66fce = t723;

    // 0x2964be8cffc66ff6: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t724;
    *(uint8_t*)0x2964be8cffc66fce = t724;

    // 0x2964be8cffc66ff8: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t725;
    *(uint8_t*)0x2964be8cffc66fce = t725;

    // 0x2964be8cffc66ffa: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t726;
    *(uint8_t*)0x2964be8cffc66fce = t726;

    // 0x2964be8cffc66ffc: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t727;
    *(uint8_t*)0x2964be8cffc66fce = t727;

    // 0x2964be8cffc66ffe: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t728;
    *(uint8_t*)0x2964be8cffc66fce = t728;

    // 0x2964be8cffc67000: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t729;
    *(uint8_t*)0x2964be8cffc66fce = t729;

    // 0x2964be8cffc67002: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t730;
    *(uint8_t*)0x2964be8cffc66fce = t730;

    // 0x2964be8cffc67004: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t731;
    *(uint8_t*)0x2964be8cffc66fce = t731;

    // 0x2964be8cffc67006: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t732;
    *(uint8_t*)0x2964be8cffc66fce = t732;

    // 0x2964be8cffc67008: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t733;
    *(uint8_t*)0x2964be8cffc66fce = t733;

    // 0x2964be8cffc6700a: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t734;
    *(uint8_t*)0x2964be8cffc66fce = t734;

    // 0x2964be8cffc6700c: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t735;
    *(uint8_t*)0x2964be8cffc66fce = t735;

    // 0x2964be8cffc6700e: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t736;
    *(uint8_t*)0x2964be8cffc66fce = t736;

    // 0x2964be8cffc67010: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t737;
    *(uint8_t*)0x2964be8cffc66fce = t737;

    // 0x2964be8cffc67012: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t738;
    *(uint8_t*)0x2964be8cffc66fce = t738;

    // 0x2964be8cffc67014: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t739;
    *(uint8_t*)0x2964be8cffc66fce = t739;

    // 0x2964be8cffc67016: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t740;
    *(uint8_t*)0x2964be8cffc66fce = t740;

    // 0x2964be8cffc67018: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t741;
    *(uint8_t*)0x2964be8cffc66fce = t741;

    // 0x2964be8cffc6701a: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t742;
    *(uint8_t*)0x2964be8cffc66fce = t742;

    // 0x2964be8cffc6701c: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t743;
    *(uint8_t*)0x2964be8cffc66fce = t743;

    // 0x2964be8cffc6701e: add byte ptr [rax], al
    *(uint8_t*)0x2964be8cffc66fce = t744;
    *(uint8_t*)0x2964be8cffc66fce = t744;
```
