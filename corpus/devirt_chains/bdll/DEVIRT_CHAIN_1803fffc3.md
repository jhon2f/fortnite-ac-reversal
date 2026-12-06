# Devirtualized pseudocode — chain bdll_1803fffc3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fffc3` |
| seed | `0x5dd24dcdf0f7350b` |
| insns_emulated | `3561` |
| expected_insns | `852` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4479e4c53d69a2f2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 840 |
| raw mem_writes | 6506 |
| stmts after lifting | 2214 |
| constant-only writes before fold | 943 |
| constant-only writes after fold  | 943 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 458 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x4da020c25b6e0c79
   rcx = 0xa75a9cc8de5a8988
   rdx = 0x5f78c389133649f6
   r12 = 0x7fff001ff038
   r13 = 0x0
   rsp = 0x7fff001fef78
   rip = 0x4479e4c53d69a2f4
```

## CSE common sub-expressions

```
    t1 = (v2948 ^ v2946)
    t2 = (v2950 * v2946)
    t3 = (v2961 >> 0x3c)
    t4 = (v2970 >> 0x20)
    t5 = (v2972 >> (zext<64>(extract<7:0>(v2963)) & 0x3f))
    t6 = (v2979 ^ v2957)
    t7 = (v3024 * v2946)
    t8 = (v3037 ^ v3035)
    t9 = (v3039 * v3035)
   t10 = (v3050 >> 0x3c)
   t11 = (v3059 >> 0x20)
   t12 = (v3061 >> (zext<64>(extract<7:0>(v3052)) & 0x3f))
   t13 = (v3077 ^ v3075)
   t14 = (v3079 * v3075)
   t15 = (v3090 >> 0x3c)
   t16 = (v3099 >> 0x20)
   t17 = (v3101 >> (zext<64>(extract<7:0>(v3092)) & 0x3f))
   t18 = (v3068 ^ v3046)
   t19 = (v3115 * v3035)
   t20 = (v3108 ^ v3086)
   t21 = (v3126 * v3075)
   t22 = (v3139 ^ v3137)
   t23 = (v3152 * v3137)
   t24 = (v3163 >> 0x3c)
   t25 = (v3172 >> 0x20)
   t26 = (v3174 >> (zext<64>(extract<7:0>(v3165)) & 0x3f))
   t27 = (v3181 ^ v3159)
   t28 = (v3188 * v3137)
   t29 = (v3122 ^ v3031)
   t30 = (v3133 ^ v3031)
   t31 = (v3195 ^ v3031)
   t32 = (v3411 ^ v3368)
   t33 = concat(0x0, ((v3425 == 0) ? 0x1 : 0x0))
   t34 = (v3440 ^ v3361)
   t35 = concat(0x0, ((v3454 == 0) ? 0x1 : 0x0))
   t36 = (v3469 ^ v3354)
   t37 = concat(0x0, ((v3483 == 0) ? 0x1 : 0x0))
   t38 = (v3478 | v3449)
   t39 = (v3498 | v3420)
   t40 = concat(0x0, ((v3517 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v3700)
   t42 = (v2792 ^ v3708)
   t43 = (v3710 * v3708)
   t44 = (v3721 >> 0x3c)
   t45 = (v3730 >> 0x20)
   t46 = (v3732 >> (zext<64>(extract<7:0>(v3723)) & 0x3f))
   t47 = (v3739 ^ v3717)
   t48 = (v3746 * v3708)
   t49 = (v3753 ^ v3031)
   t50 = (v3764 * v3701)
   t51 = (v3777 + v2234)
   t52 = (v3802 + v3757)
   t53 = (v3804 * v3701)
   t54 = (v3839 ^ v3837)
   t55 = (v3841 * v3837)
   t56 = (v3852 >> 0x3c)
   t57 = (v3861 >> 0x20)
   t58 = (v3863 >> (zext<64>(extract<7:0>(v3854)) & 0x3f))
   t59 = (v3870 ^ v3848)
   t60 = (v3877 * v3837)
   t61 = (v3890 ^ v3888)
   t62 = (v3892 * v3888)
   t63 = (v3903 >> 0x3c)
   t64 = (v3912 >> 0x20)
   t65 = (v3914 >> (zext<64>(extract<7:0>(v3905)) & 0x3f))
   t66 = (v3921 ^ v3899)
   t67 = (v3928 * v3888)
   t68 = (v3884 ^ v3935)
   t69 = (v3948 ^ v3946)
   t70 = (v3950 * v3946)
   t71 = (v3961 >> 0x3c)
   t72 = (v3970 >> 0x20)
   t73 = (v3972 >> (zext<64>(extract<7:0>(v3963)) & 0x3f))
   t74 = (v3986 ^ v3939)
   t75 = (v3979 ^ v3957)
   t76 = (v3995 * v3946)
   t77 = (v4002 ^ v3935)
   t78 = (v4013 ^ v4006)
   t79 = (v4015 | v3988)
   t80 = (v4031 ^ v4029)
   t81 = (v4033 * v4029)
   t82 = (v4044 >> 0x3c)
   t83 = (v4053 >> 0x20)
   t84 = (v4055 >> (zext<64>(extract<7:0>(v4046)) & 0x3f))
   t85 = (v4062 ^ v4040)
   t86 = (v4069 * v4029)
   t87 = (v4076 ^ v3935)
   t88 = (v4087 ^ v4080)
   t89 = (v4116 - v3812)
   t90 = (v4089 | v4022)
   t91 = concat(0x0, ((v4142 == 1) ? 0x1 : 0x0))
   t92 = (v4148 ^ v4146)
   t93 = (v4150 * v4146)
   t94 = (v4161 >> 0x3c)
   t95 = (v4170 >> 0x20)
   t96 = (v4172 >> (zext<64>(extract<7:0>(v4163)) & 0x3f))
   t97 = zext<?>(v4188)
   t98 = (v4179 ^ v4157)
   t99 = (v4207 * v4146)
  t100 = (v4214 ^ v3935)
  t101 = (v4126 + v3812)
  t102 = (v4244 - v4236)
  t103 = (v4254 + v4246)
  t104 = (v4256 * v4189)
  t105 = (v4264 + v4236)
  t106 = (v4280 ^ v4278)
  t107 = (v4282 * v4278)
  t108 = (v4293 >> 0x3c)
  t109 = (v4302 >> 0x20)
  t110 = (v4304 >> (zext<64>(extract<7:0>(v4295)) & 0x3f))
  t111 = (v4311 ^ v4289)
  t112 = (v4327 ^ v4325)
  t113 = (v4329 * v4325)
  t114 = (v4340 >> 0x3c)
  t115 = (v4349 >> 0x20)
  t116 = (v4351 >> (zext<64>(extract<7:0>(v4342)) & 0x3f))
  t117 = (v4318 * v4278)
  t118 = (v4358 ^ v4336)
  t119 = (v4369 * v4325)
  t120 = (v4365 ^ v4376)
  t121 = (v4389 ^ v4387)
  t122 = (v4391 * v4387)
  t123 = (v4402 >> 0x3c)
  t124 = (v4411 >> 0x20)
  t125 = (v4413 >> (zext<64>(extract<7:0>(v4404)) & 0x3f))
  t126 = (v4427 ^ v4380)
  t127 = (v4420 ^ v4398)
  t128 = (v4436 * v4387)
  t129 = (v4443 ^ v4376)
  t130 = (v4454 ^ v4447)
  t131 = (v4456 | v4429)
  t132 = (v4472 ^ v4470)
  t133 = (v4474 * v4470)
  t134 = (v4485 >> 0x3c)
  t135 = (v4494 >> 0x20)
  t136 = (v4496 >> (zext<64>(extract<7:0>(v4487)) & 0x3f))
  t137 = (v4503 ^ v4481)
  t138 = (v4510 * v4470)
  t139 = (v4517 ^ v4376)
  t140 = (v4528 ^ v4521)
  t141 = (v4561 - v4276)
  t142 = (v4530 | v4463)
  t143 = concat(0x0, ((v4602 == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v4606)
  t145 = (v4629 ^ v4627)
  t146 = (v4631 * v4627)
  t147 = (v4642 >> 0x3c)
  t148 = (v4651 >> 0x20)
  t149 = (v4653 >> (zext<64>(extract<7:0>(v4644)) & 0x3f))
  t150 = (v4660 ^ v4638)
  t151 = (v4667 * v4627)
  t152 = (v4674 ^ v4376)
  t153 = (v4696 - v4563)
  t154 = (v4698 - v4586)
  t155 = (v4727 + v4719)
  t156 = (v4739 ^ v4737)
  t157 = (v4741 * v4737)
  t158 = (v4752 >> 0x3c)
  t159 = (v4761 >> 0x20)
  t160 = (v4763 >> (zext<64>(extract<7:0>(v4754)) & 0x3f))
  t161 = (v4770 ^ v4748)
  t162 = (v4786 ^ v4784)
  t163 = (v4788 * v4784)
  t164 = (v4799 >> 0x3c)
  t165 = (v4808 >> 0x20)
  t166 = (v4810 >> (zext<64>(extract<7:0>(v4801)) & 0x3f))
  t167 = (v4777 * v4737)
  t168 = (v4817 ^ v4795)
  t169 = (v4828 * v4784)
  t170 = (v4824 ^ v4835)
  t171 = (v4848 ^ v4846)
  t172 = (v4850 * v4846)
  t173 = (v4861 >> 0x3c)
  t174 = (v4870 >> 0x20)
  t175 = (v4872 >> (zext<64>(extract<7:0>(v4863)) & 0x3f))
  t176 = (v4886 ^ v4839)
  t177 = (v4879 ^ v4857)
  t178 = (v4895 * v4846)
  t179 = (v4902 ^ v4835)
  t180 = (v4913 ^ v4906)
  t181 = (v4915 | v4888)
  t182 = (v4931 ^ v4929)
  t183 = (v4933 * v4929)
  t184 = (v4944 >> 0x3c)
  t185 = (v4953 >> 0x20)
  t186 = (v4955 >> (zext<64>(extract<7:0>(v4946)) & 0x3f))
  t187 = (v4962 ^ v4940)
  t188 = (v4969 * v4929)
  t189 = (v4976 ^ v4835)
  t190 = (v4987 ^ v4980)
  t191 = (v4729 * v4614)
  t192 = (v4586 + v4996)
  t193 = (v5011 + v4706)
  t194 = (v5021 - v5013)
  t195 = (v4989 | v4922)
  t196 = concat(0x0, ((v5060 == 1) ? 0x1 : 0x0))
  t197 = (v5066 ^ v5064)
  t198 = (v5068 * v5064)
  t199 = (v5079 >> 0x3c)
  t200 = (v5088 >> 0x20)
  t201 = (v5090 >> (zext<64>(extract<7:0>(v5081)) & 0x3f))
  t202 = (v5097 ^ v5075)
  t203 = (v5256 * v5064)
  t204 = (v5263 ^ v4835)
  t205 = (v5285 - v4563)
  t206 = (v5287 - v4586)
  t207 = (v5295 - v4996)
  t208 = (v5319 + v5311)
  t209 = (v5013 + v5104)
  t210 = (v5345 + v5337)
  t211 = (v5361 ^ v5357)
  t212 = (v5363 * v5357)
  t213 = (v5374 >> 0x3c)
  t214 = (v5383 >> 0x20)
  t215 = (v5385 >> (zext<64>(extract<7:0>(v5376)) & 0x3f))
  t216 = (v5392 ^ v5370)
  t217 = (v5422 * v5357)
  t218 = (v5435 ^ v5433)
  t219 = (v5437 * v5433)
  t220 = (v5448 >> 0x3c)
  t221 = (v5457 >> 0x20)
  t222 = (v5459 >> (zext<64>(extract<7:0>(v5450)) & 0x3f))
  t223 = (v5466 ^ v5444)
  t224 = (v5473 * v5433)
  t225 = (v5480 ^ v5429)
  t226 = (v5491 ^ v5484)
  t227 = (v5493 + v5513)
  t228 = (v5534 - v5515)
  t229 = (v5544 + v5536)
  t230 = (v5593 + v4218)
  t231 = (v5595 * v5603)
  t232 = (v5609 * v5611)
  t233 = (v5617 + v5613)
  t234 = (v5613 - v5629)
  t235 = (v5641 + v5633)
  t236 = (v5643 * v5603)
  t237 = (v5666 | v5627)
  t238 = (v5675 | v3456)
  t239 = (v5677 | v3485)
  t240 = (v5691 | v5668)
  t241 = (v5698 * v5554)
  t242 = (v5735 - v5515)
  t243 = (v5742 - v5716)
  t244 = (v5758 + v5750)
  t245 = (v5768 ^ v5500)
  t246 = (v5788 + v5781)
  t247 = (v5818 ^ v5500)
  t248 = (v5800 + v5827)
  t249 = (v5820 - v5829)
  t250 = (v5839 + v5831)
  t251 = (v5841 * v5611)
  t252 = (v5853 - v5829)
  t253 = (v5855 - v5849)
  t254 = (v5874 + v5882)
  t255 = (v5903 * v5668)
  t256 = (v5931 - v5829)
  t257 = (v5922 + v5950)
  t258 = (v5969 - v5849)
  t259 = (v5977 - v5905)
  t260 = (v5993 + v5985)
  t261 = (v6014 - v5605)
  t262 = (v6024 + v6016)
  t263 = (v6026 * v6034)
  t264 = (v6036 + v5605)
  t265 = (v6048 - v6040)
  t266 = (v6075 - v6040)
  t267 = (v6093 + v6085)
  t268 = (v5633 - v5651)
  t269 = (v6111 + v6103)
  t270 = (v6103 - v6123)
  t271 = (v6138 + v6146)
  t272 = (v6148 * v6034)
  t273 = (v6138 - v6150)
  t274 = (v6173 + v6165)
  t275 = (v6198 + v6146)
  t276 = (v5790 ^ v5182)
  t277 = (v6218 - v6225)
  t278 = (v6227 * v3701)
  t279 = (v6239 - v6225)
  t280 = (v6241 - v6235)
  t281 = (v6249 * v5668)
  t282 = (v6235 + v6268)
  t283 = (v6225 + v6272)
  t284 = -(v6272)
  t285 = (v6363 - v6365)
  t286 = (v6365 + v5515)
  t287 = (v6367 - v6214)
  t288 = (v6375 + v6214)
  t289 = (v6401 + v6393)
  t290 = (v6391 * v6496)
  t291 = (v6403 + v6503)
  t292 = (v6541 - v6268)
  t293 = (v6280 + v6296)
  t294 = (v6543 - v6296)
  t295 = (v6559 * v6496)
  t296 = (v6567 + v6551)
  t297 = (v6592 - v6594)
  t298 = (v6596 - v6604)
  t299 = (v6606 * v6496)
  t300 = (v6620 + v5829)
  t301 = (v5849 + v6622)
  t302 = (v6630 + v6594)
  t303 = (v6638 + v6604)
  t304 = (v6646 + v6618)
  t305 = (v6673 ^ v5500)
  t306 = (v6675 - v6415)
  t307 = (v6690 + v6682)
  t308 = (v6330 | v5668)
  t309 = (v6700 | v4607)
  t310 = (v6692 * v6714)
  t311 = (v6716 + v6415)
  t312 = (v6728 - v6720)
  t313 = (v6720 + v2792)
  t314 = (v6746 + v6738)
  t315 = (v6730 * v6707)
  t316 = (v6748 + v6756)
  t317 = (v6781 ^ v5182)
  t318 = (v6796 - v6789)
  t319 = (v6798 * v6489)
  t320 = (v6806 + v6789)
  t321 = (v6829 + v5950)
  t322 = (v6831 + v5493)
  t323 = (v6839 * v6714)
  t324 = (v6851 + v6847)
  t325 = (v6861 - v6853)
  t326 = (v6847 + v6622)
  t327 = (v6863 * v6707)
  t328 = (v6871 + v6879)
  t329 = (v6914 * v6489)
  t330 = (v6922 + v3335)
  t331 = (v6947 - v6945)
  t332 = (v6949 - v6957)
  t333 = (v6969 + v6967)
  t334 = (v6707 | v6714)
  t335 = (v6979 * v6971)
  t336 = (v6957 + v6945)
  t337 = (v6998 + v6990)
  t338 = (v7000 + v6986)
  t339 = (v6040 + v5104)
  t340 = (v7043 + v7035)
  t341 = (v5629 + v3783)
  t342 = (v7072 + v5651)
  t343 = (v7080 + v6123)
  t344 = (v7088 + v6150)
  t345 = (v7120 + v7112)
  t346 = (v7122 + v5403)
  t347 = (v7356 * v7354)
  t348 = (v7362 >> 0x20)
  t349 = (v7371 >> 0x3c)
  t350 = (v7364 >> (zext<64>(extract<7:0>(v7373)) & 0x3f))
  t351 = (v7380 ^ v7358)
  t352 = (v7387 * v7354)
  t353 = (v7394 ^ v7192)
  t354 = (v7405 * v7398)
  t355 = (v7411 ^ v7407)
  t356 = (v7413 * v7170)
  t357 = (v7424 * v7398)
  t358 = (v7430 ^ v7192)
  t359 = (v7432 ^ v7426)
  t360 = (v7446 * v7398)
  t361 = (v7452 - v7448)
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
  t446 = extract<63:56>(v2792)
  t447 = extract<55:48>(v2792)
  t448 = extract<47:40>(v2792)
  t449 = extract<39:32>(v2792)
  t450 = extract<31:24>(v2792)
  t451 = extract<23:16>(v2792)
  t452 = extract<15:8>(v2792)
  t453 = (extract<31:0>(v3519) & 0x1)
  t454 = extract<63:56>(v3701)
  t455 = extract<55:48>(v3701)
  t456 = extract<47:40>(v3701)
  t457 = extract<39:32>(v3701)
  t458 = extract<31:24>(v3700)
  t459 = extract<23:16>(v3700)
  t460 = extract<15:8>(v3700)
  t461 = extract<63:56>(v3783)
  t462 = extract<55:48>(v3783)
  t463 = extract<47:40>(v3783)
  t464 = extract<39:32>(v3783)
  t465 = extract<31:24>(v3783)
  t466 = extract<23:16>(v3783)
  t467 = extract<15:8>(v3783)
  t468 = (extract<31:0>(v4186) & 0x1)
  t469 = extract<63:56>(v4189)
  t470 = extract<55:48>(v4189)
  t471 = extract<47:40>(v4189)
  t472 = extract<39:32>(v4189)
  t473 = extract<31:24>(v4188)
  t474 = extract<23:16>(v4188)
  t475 = extract<15:8>(v4188)
  t476 = extract<63:56>(v4218)
  t477 = extract<55:48>(v4218)
  t478 = extract<47:40>(v4218)
  t479 = extract<39:32>(v4218)
  t480 = extract<31:24>(v4218)
  t481 = extract<23:16>(v4218)
  t482 = extract<15:8>(v4218)
  t483 = (0x1 & extract<31:0>(v4604))
  t484 = extract<63:56>(v4607)
  t485 = extract<55:48>(v4607)
  t486 = extract<47:40>(v4607)
  t487 = extract<39:32>(v4607)
  t488 = extract<31:24>(v4606)
  t489 = extract<23:16>(v4606)
  t490 = extract<15:8>(v4606)
  t491 = extract<63:56>(v4678)
  t492 = extract<55:48>(v4678)
  t493 = extract<47:40>(v4678)
  t494 = extract<39:32>(v4678)
  t495 = extract<31:24>(v4678)
  t496 = extract<23:16>(v4678)
  t497 = extract<15:8>(v4678)
  t498 = extract<63:56>(v4563)
  t499 = extract<55:48>(v4563)
  t500 = extract<47:40>(v4563)
  t501 = extract<39:32>(v4563)
  t502 = extract<31:24>(v4563)
  t503 = extract<23:16>(v4563)
  t504 = extract<15:8>(v4563)
  t505 = extract<63:56>(v5117)
  t506 = extract<55:48>(v5117)
  t507 = extract<47:40>(v5117)
  t508 = extract<39:32>(v5117)
  t509 = extract<31:24>(v5117)
  t510 = extract<23:16>(v5117)
  t511 = extract<15:8>(v5117)
  t512 = extract<63:56>(v5130)
  t513 = extract<55:48>(v5130)
  t514 = extract<47:40>(v5130)
  t515 = extract<39:32>(v5130)
  t516 = extract<31:24>(v5130)
  t517 = extract<23:16>(v5130)
  t518 = extract<15:8>(v5130)
  t519 = extract<63:56>(v5143)
  t520 = extract<55:48>(v5143)
  t521 = extract<47:40>(v5143)
  t522 = extract<39:32>(v5143)
  t523 = extract<31:24>(v5143)
  t524 = extract<23:16>(v5143)
  t525 = extract<15:8>(v5143)
  t526 = extract<63:56>(v5156)
  t527 = extract<55:48>(v5156)
  t528 = extract<47:40>(v5156)
  t529 = extract<39:32>(v5156)
  t530 = extract<31:24>(v5156)
  t531 = extract<23:16>(v5156)
  t532 = extract<15:8>(v5156)
  t533 = extract<63:56>(v5182)
  t534 = extract<55:48>(v5182)
  t535 = extract<47:40>(v5182)
  t536 = extract<39:32>(v5182)
  t537 = extract<31:24>(v5182)
  t538 = extract<23:16>(v5182)
  t539 = extract<15:8>(v5182)
  t540 = extract<63:56>(v5195)
  t541 = extract<55:48>(v5195)
  t542 = extract<47:40>(v5195)
  t543 = extract<39:32>(v5195)
  t544 = extract<31:24>(v5195)
  t545 = extract<23:16>(v5195)
  t546 = extract<15:8>(v5195)
  t547 = extract<63:56>(v5208)
  t548 = extract<55:48>(v5208)
  t549 = extract<47:40>(v5208)
  t550 = extract<39:32>(v5208)
  t551 = extract<31:24>(v5208)
  t552 = extract<23:16>(v5208)
  t553 = extract<15:8>(v5208)
  t554 = extract<63:56>(v5267)
  t555 = extract<55:48>(v5267)
  t556 = extract<47:40>(v5267)
  t557 = extract<39:32>(v5267)
  t558 = extract<31:24>(v5267)
  t559 = extract<23:16>(v5267)
  t560 = extract<15:8>(v5267)
  t561 = extract<63:56>(v5403)
  t562 = extract<55:48>(v5403)
  t563 = extract<47:40>(v5403)
  t564 = extract<39:32>(v5403)
  t565 = extract<31:24>(v5403)
  t566 = extract<23:16>(v5403)
  t567 = extract<15:8>(v5403)
  t568 = extract<63:56>(v5493)
  t569 = extract<55:48>(v5493)
  t570 = extract<47:40>(v5493)
  t571 = extract<39:32>(v5493)
  t572 = extract<31:24>(v5493)
  t573 = extract<23:16>(v5493)
  t574 = extract<15:8>(v5493)
  t575 = extract<63:56>(v5515)
  t576 = extract<55:48>(v5515)
  t577 = extract<47:40>(v5515)
  t578 = extract<39:32>(v5515)
  t579 = extract<31:24>(v5515)
  t580 = extract<23:16>(v5515)
  t581 = extract<15:8>(v5515)
  t582 = extract<63:56>(v5546)
  t583 = extract<55:48>(v5546)
  t584 = extract<47:40>(v5546)
  t585 = extract<39:32>(v5546)
  t586 = extract<31:24>(v5546)
  t587 = extract<23:16>(v5546)
  t588 = extract<15:8>(v5546)
  t589 = extract<63:56>(v5651)
  t590 = extract<55:48>(v5651)
  t591 = extract<47:40>(v5651)
  t592 = extract<39:32>(v5651)
  t593 = extract<31:24>(v5651)
  t594 = extract<23:16>(v5651)
  t595 = extract<15:8>(v5651)
  t596 = extract<63:56>(v5668)
  t597 = extract<55:48>(v5668)
  t598 = extract<47:40>(v5668)
  t599 = extract<39:32>(v5668)
  t600 = extract<31:24>(v5668)
  t601 = extract<23:16>(v5668)
  t602 = extract<15:8>(v5668)
  t603 = extract<63:56>(v5716)
  t604 = extract<55:48>(v5716)
  t605 = extract<47:40>(v5716)
  t606 = extract<39:32>(v5716)
  t607 = extract<31:24>(v5716)
  t608 = extract<23:16>(v5716)
  t609 = extract<15:8>(v5716)
  t610 = extract<63:56>(v5500)
  t611 = extract<55:48>(v5500)
  t612 = extract<47:40>(v5500)
  t613 = extract<39:32>(v5500)
  t614 = extract<31:24>(v5500)
  t615 = extract<23:16>(v5500)
  t616 = extract<15:8>(v5500)
  t617 = extract<63:56>(v5829)
  t618 = extract<55:48>(v5829)
  t619 = extract<47:40>(v5829)
  t620 = extract<39:32>(v5829)
  t621 = extract<31:24>(v5829)
  t622 = extract<23:16>(v5829)
  t623 = extract<15:8>(v5829)
  t624 = extract<63:56>(v5884)
  t625 = extract<55:48>(v5884)
  t626 = extract<47:40>(v5884)
  t627 = extract<39:32>(v5884)
  t628 = extract<31:24>(v5884)
  t629 = extract<23:16>(v5884)
  t630 = extract<15:8>(v5884)
  t631 = extract<63:56>(v5905)
  t632 = extract<55:48>(v5905)
  t633 = extract<47:40>(v5905)
  t634 = extract<39:32>(v5905)
  t635 = extract<31:24>(v5905)
  t636 = extract<23:16>(v5905)
  t637 = extract<15:8>(v5905)
  t638 = extract<63:56>(v5950)
  t639 = extract<55:48>(v5950)
  t640 = extract<47:40>(v5950)
  t641 = extract<39:32>(v5950)
  t642 = extract<31:24>(v5950)
  t643 = extract<23:16>(v5950)
  t644 = extract<15:8>(v5950)
  t645 = extract<63:56>(v5995)
  t646 = extract<55:48>(v5995)
  t647 = extract<47:40>(v5995)
  t648 = extract<39:32>(v5995)
  t649 = extract<31:24>(v5995)
  t650 = extract<23:16>(v5995)
  t651 = extract<15:8>(v5995)
  t652 = extract<63:56>(v6123)
  t653 = extract<55:48>(v6123)
  t654 = extract<47:40>(v6123)
  t655 = extract<39:32>(v6123)
  t656 = extract<31:24>(v6123)
  t657 = extract<23:16>(v6123)
  t658 = extract<15:8>(v6123)
  t659 = extract<63:56>(v6150)
  t660 = extract<55:48>(v6150)
  t661 = extract<47:40>(v6150)
  t662 = extract<39:32>(v6150)
  t663 = extract<31:24>(v6150)
  t664 = extract<23:16>(v6150)
  t665 = extract<15:8>(v6150)
  t666 = extract<63:56>(v6249)
  t667 = extract<55:48>(v6249)
  t668 = extract<47:40>(v6249)
  t669 = extract<39:32>(v6249)
  t670 = extract<31:24>(v6249)
  t671 = extract<23:16>(v6249)
  t672 = extract<15:8>(v6249)
  t673 = extract<63:56>(v6302)
  t674 = extract<55:48>(v6302)
  t675 = extract<47:40>(v6302)
  t676 = extract<39:32>(v6302)
  t677 = extract<31:24>(v6302)
  t678 = extract<23:16>(v6302)
  t679 = extract<15:8>(v6302)
  t680 = extract<63:56>(v6515)
  t681 = extract<55:48>(v6515)
  t682 = extract<47:40>(v6515)
  t683 = extract<39:32>(v6515)
  t684 = extract<31:24>(v6515)
  t685 = extract<23:16>(v6515)
  t686 = extract<15:8>(v6515)
  t687 = extract<63:56>(v6507)
  t688 = extract<55:48>(v6507)
  t689 = extract<47:40>(v6507)
  t690 = extract<39:32>(v6507)
  t691 = extract<31:24>(v6507)
  t692 = extract<23:16>(v6507)
  t693 = extract<15:8>(v6507)
  t694 = extract<63:56>(v6571)
  t695 = extract<55:48>(v6571)
  t696 = extract<47:40>(v6571)
  t697 = extract<39:32>(v6571)
  t698 = extract<31:24>(v6571)
  t699 = extract<23:16>(v6571)
  t700 = extract<15:8>(v6571)
  t701 = extract<63:56>(v6654)
  t702 = extract<55:48>(v6654)
  t703 = extract<47:40>(v6654)
  t704 = extract<39:32>(v6654)
  t705 = extract<31:24>(v6654)
  t706 = extract<23:16>(v6654)
  t707 = extract<15:8>(v6654)
  t708 = extract<63:56>(v6760)
  t709 = extract<55:48>(v6760)
  t710 = extract<47:40>(v6760)
  t711 = extract<39:32>(v6760)
  t712 = extract<31:24>(v6760)
  t713 = extract<23:16>(v6760)
  t714 = extract<15:8>(v6760)
  t715 = extract<63:56>(v6810)
  t716 = extract<55:48>(v6810)
  t717 = extract<47:40>(v6810)
  t718 = extract<39:32>(v6810)
  t719 = extract<31:24>(v6810)
  t720 = extract<23:16>(v6810)
  t721 = extract<15:8>(v6810)
  t722 = extract<63:56>(v6883)
  t723 = extract<55:48>(v6883)
  t724 = extract<47:40>(v6883)
  t725 = extract<39:32>(v6883)
  t726 = extract<31:24>(v6883)
  t727 = extract<23:16>(v6883)
  t728 = extract<15:8>(v6883)
  t729 = extract<63:56>(v6926)
  t730 = extract<55:48>(v6926)
  t731 = extract<47:40>(v6926)
  t732 = extract<39:32>(v6926)
  t733 = extract<31:24>(v6926)
  t734 = extract<23:16>(v6926)
  t735 = extract<15:8>(v6926)
  t736 = extract<63:56>(v7008)
  t737 = extract<55:48>(v7008)
  t738 = extract<47:40>(v7008)
  t739 = extract<39:32>(v7008)
  t740 = extract<31:24>(v7008)
  t741 = extract<23:16>(v7008)
  t742 = extract<15:8>(v7008)
  t743 = extract<63:56>(v7053)
  t744 = extract<55:48>(v7053)
  t745 = extract<47:40>(v7053)
  t746 = extract<39:32>(v7053)
  t747 = extract<31:24>(v7053)
  t748 = extract<23:16>(v7053)
  t749 = extract<15:8>(v7053)
  t750 = extract<63:56>(v7186)
  t751 = extract<55:48>(v7186)
  t752 = extract<47:40>(v7186)
  t753 = extract<39:32>(v7186)
  t754 = extract<31:24>(v7186)
  t755 = extract<23:16>(v7186)
  t756 = extract<15:8>(v7186)
  t757 = extract<63:56>(v7190)
  t758 = extract<55:48>(v7190)
  t759 = extract<47:40>(v7190)
  t760 = extract<39:32>(v7190)
  t761 = extract<31:24>(v7190)
  t762 = extract<23:16>(v7190)
  t763 = extract<15:8>(v7190)
  t764 = extract<63:56>(v7210)
  t765 = extract<55:48>(v7210)
  t766 = extract<47:40>(v7210)
  t767 = extract<39:32>(v7210)
  t768 = extract<31:24>(v7210)
  t769 = extract<23:16>(v7210)
  t770 = extract<15:8>(v7210)
  t771 = extract<63:56>(v7206)
  t772 = extract<55:48>(v7206)
  t773 = extract<47:40>(v7206)
  t774 = extract<39:32>(v7206)
  t775 = extract<31:24>(v7206)
  t776 = extract<23:16>(v7206)
  t777 = extract<15:8>(v7206)
  t778 = extract<63:56>(v7164)
  t779 = extract<55:48>(v7164)
  t780 = extract<47:40>(v7164)
  t781 = extract<39:32>(v7164)
  t782 = extract<31:24>(v7164)
  t783 = extract<23:16>(v7164)
  t784 = extract<15:8>(v7164)
  t785 = extract<63:56>(v7220)
  t786 = extract<55:48>(v7220)
  t787 = extract<47:40>(v7220)
  t788 = extract<39:32>(v7220)
  t789 = extract<31:24>(v7220)
  t790 = extract<23:16>(v7220)
  t791 = extract<15:8>(v7220)
  t792 = extract<63:56>(v7198)
  t793 = extract<55:48>(v7198)
  t794 = extract<47:40>(v7198)
  t795 = extract<39:32>(v7198)
  t796 = extract<31:24>(v7198)
  t797 = extract<23:16>(v7198)
  t798 = extract<15:8>(v7198)
  t799 = extract<7:0>(v7448)
  t800 = (0x2 * extract<7:0>(v7448))
  t801 = (0x3 * extract<7:0>(v7448))
  t802 = (0x4 * extract<7:0>(v7448))
  t803 = (0x5 * extract<7:0>(v7448))
  t804 = (0x6 * extract<7:0>(v7448))
  t805 = (0x7 * extract<7:0>(v7448))
  t806 = (0x8 * extract<7:0>(v7448))
  t807 = (0x9 * extract<7:0>(v7448))
  t808 = (0xa * extract<7:0>(v7448))
  t809 = (0xb * extract<7:0>(v7448))
  t810 = (0xc * extract<7:0>(v7448))
  t811 = (0xd * extract<7:0>(v7448))
  t812 = (0xe * extract<7:0>(v7448))
  t813 = (0xf * extract<7:0>(v7448))
  t814 = (0x10 * extract<7:0>(v7448))
  t815 = (0x11 * extract<7:0>(v7448))
  t816 = (0x12 * extract<7:0>(v7448))
  t817 = (0x13 * extract<7:0>(v7448))
  t818 = (0x14 * extract<7:0>(v7448))
  t819 = (0x15 * extract<7:0>(v7448))
  t820 = (0x16 * extract<7:0>(v7448))
  t821 = (0x17 * extract<7:0>(v7448))
  t822 = (0x18 * extract<7:0>(v7448))
  t823 = (0x19 * extract<7:0>(v7448))
  t824 = (0x1a * extract<7:0>(v7448))
  t825 = (0x1b * extract<7:0>(v7448))
  t826 = (0x1c * extract<7:0>(v7448))
  t827 = (0x1d * extract<7:0>(v7448))
  t828 = (0x1e * extract<7:0>(v7448))
  t829 = (0x1f * extract<7:0>(v7448))
  t830 = (0x20 * extract<7:0>(v7448))
  t831 = (0x21 * extract<7:0>(v7448))
  t832 = (0x22 * extract<7:0>(v7448))
  t833 = (0x23 * extract<7:0>(v7448))
  t834 = (0x24 * extract<7:0>(v7448))
  t835 = (0x25 * extract<7:0>(v7448))
  t836 = (0x26 * extract<7:0>(v7448))
  t837 = (0x27 * extract<7:0>(v7448))
  t838 = (0x28 * extract<7:0>(v7448))
  t839 = (0x29 * extract<7:0>(v7448))
  t840 = (0x2a * extract<7:0>(v7448))
  t841 = (0x2b * extract<7:0>(v7448))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812bab64: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ee8265: mov rbp, rsp
    rbp = v2770;

    // 0x180ee826f: mov r13, qword ptr [r12 + 0xa0]
    r13 = v2055;

    // 0x180ee8277: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x180ee827f: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180ee82c7: mov rdi, rdx
    rdi = v2863;

    // 0x180ee8314: mov rdi, r13
    rdi = v2792;

    // 0x180ee8317: xor rdi, rsi
    rdi = t1;

    // 0x180ee831a: imul rdi, rsi
    rdi = t2;

    // 0x180ee831e: mov rcx, rdi
    rcx = v2957;

    // 0x180ee8321: shr rcx, 0x3c
    rcx = t3;

    // 0x180ee8325: mov rax, rdi
    rax = v2957;

    // 0x180ee8328: shr rax, 0x20
    rax = t4;

    // 0x180ee832c: shr rax, cl
    rax = t5;

    // 0x180ee8336: add r10, rdx
    r10 = v2986;

    // 0x180ee833d: xor rax, rdi
    rax = t6;

    // 0x180ee8340: imul rax, rsi
    rax = t7;

    // 0x180ee834e: mov r8, r13
    r8 = v2792;

    // 0x180ee8351: xor r8, rsi
    r8 = t8;

    // 0x180ee8354: imul r8, rsi
    r8 = t9;

    // 0x180ee8358: mov rcx, r8
    rcx = v3046;

    // 0x180ee835b: shr rcx, 0x3c
    rcx = t10;

    // 0x180ee835f: mov rdx, r8
    rdx = v3046;

    // 0x180ee8362: shr rdx, 0x20
    rdx = t11;

    // 0x180ee8366: shr rdx, cl
    rdx = t12;

    // 0x180ee8373: mov r10, r13
    r10 = v2792;

    // 0x180ee8376: xor r10, r9
    r10 = t13;

    // 0x180ee8379: imul r10, r9
    r10 = t14;

    // 0x180ee837d: mov rcx, r10
    rcx = v3086;

    // 0x180ee8380: shr rcx, 0x3c
    rcx = t15;

    // 0x180ee8384: mov rdi, r10
    rdi = v3086;

    // 0x180ee8387: shr rdi, 0x20
    rdi = t16;

    // 0x180ee838b: shr rdi, cl
    rdi = t17;

    // 0x180ee838e: xor rdx, r8
    rdx = t18;

    // 0x180ee8391: imul rdx, rsi
    rdx = t19;

    // 0x180ee8395: xor rdi, r10
    rdi = t20;

    // 0x180ee8398: imul rdi, r9
    rdi = t21;

    // 0x180ee83a6: mov r8, r13
    r8 = v2792;

    // 0x180ee83b0: xor r8, rsi
    r8 = t22;

    // 0x180ee83b3: imul r8, rsi
    r8 = t23;

    // 0x180ee83b7: mov rcx, r8
    rcx = v3159;

    // 0x180ee83ba: shr rcx, 0x3c
    rcx = t24;

    // 0x180ee83be: mov r9, r8
    r9 = v3159;

    // 0x180ee83c1: shr r9, 0x20
    r9 = t25;

    // 0x180ee83c5: shr r9, cl
    r9 = t26;

    // 0x180ee83c8: xor r9, r8
    r9 = t27;

    // 0x180ee83cb: imul r9, rsi
    r9 = t28;

    // 0x180ee83cf: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180ee83e1: mov r10, rcx
    r10 = v3199;

    // 0x180ee83e4: mov r12, rcx
    r12 = v3199;

    // 0x180ee83e7: xor r10, r8
    r10 = v3201;

    // 0x180ee83ee: mov rcx, r10
    rcx = v3214;

    // 0x180ee83f5: mov rsi, r10
    rsi = v3214;

    // 0x180ee840c: mov r11, r12
    r11 = v3205;

    // 0x180ee840f: xor r11, r10
    r11 = v3250;

    // 0x180ee8416: mov rcx, r11
    rcx = v3261;

    // 0x180ee841d: mov rbx, r11
    rbx = v3261;

    // 0x180ee845d: xor rdx, rax
    rdx = t29;

    // 0x180ee8460: xor rdi, rax
    rdi = t30;

    // 0x180ee8463: xor r9, rax
    r9 = t31;

    // 0x180ee848c: xor rcx, r9
    rcx = t32;

    // 0x180ee848f: setne r10b
    r10 = t33;

    // 0x180ee84a4: xor r9, rdi
    r9 = t34;

    // 0x180ee84a7: setne r10b
    r10 = t35;

    // 0x180ee84bc: xor rdi, rdx
    rdi = t36;

    // 0x180ee84bf: setne r10b
    r10 = t37;

    // 0x180ee84c7: or rdi, r9
    rdi = t38;

    // 0x180ee84cd: or rdi, rcx
    rdi = t39;

    // 0x180ee84d0: sete r11b
    r11 = t40;

    // 0x180ee84e5: mov r9, r12
    r9 = v3205;

    // 0x180ee84e8: xor r9, rdi
    r9 = v3521;

    // 0x180ee84ef: mov rcx, r9
    rcx = v3543;

    // 0x180ee84f6: mov rdx, r9
    rdx = v3543;

    // 0x180ee84fd: shr rdx, cl
    rdx = v3558;

    // 0x180ee8514: mov r9, r12
    r9 = v3205;

    // 0x180ee8517: xor r9, rdi
    r9 = v3590;

    // 0x180ee851e: mov rcx, r9
    rcx = v3601;

    // 0x180ee8525: mov r10, r9
    r10 = v3601;

    // 0x180ee852c: shr r10, cl
    r10 = v3616;

    // 0x180ee8562: and r11d, ecx
    r11 = t41;

    // 0x180ee856f: xor r13, rdx
    r13 = t42;

    // 0x180ee8572: imul r13, rdx
    r13 = t43;

    // 0x180ee8576: mov rcx, r13
    rcx = v3717;

    // 0x180ee8579: shr rcx, 0x3c
    rcx = t44;

    // 0x180ee857d: mov rdi, r13
    rdi = v3717;

    // 0x180ee8580: shr rdi, 0x20
    rdi = t45;

    // 0x180ee8584: shr rdi, cl
    rdi = t46;

    // 0x180ee8587: xor rdi, r13
    rdi = t47;

    // 0x180ee858a: imul rdi, rdx
    rdi = t48;

    // 0x180ee858e: xor rdi, rax
    rdi = t49;

    // 0x180ee85a2: imul rax, r11
    rax = t50;

    // 0x180ee85a6: mov r13, qword ptr [rbp - 0xa0]
    r13 = v2673;

    // 0x180ee85ad: add rax, qword ptr [r13 + 0x50]
    rax = t51;

    // 0x180ee85c2: add rax, rdi
    rax = t52;

    // 0x180ee85c5: imul rax, r11
    rax = t53;

    // 0x180ee85dc: mov r12, qword ptr [r13 + 8]
    r12 = v2059;

    // 0x180ee85ea: mov r9, r12
    r9 = v3835;

    // 0x180ee85ed: xor r9, rdi
    r9 = t54;

    // 0x180ee85f0: imul r9, rdi
    r9 = t55;

    // 0x180ee85f4: mov rcx, r9
    rcx = v3848;

    // 0x180ee85f7: shr rcx, 0x3c
    rcx = t56;

    // 0x180ee85fb: mov r8, r9
    r8 = v3848;

    // 0x180ee85fe: shr r8, 0x20
    r8 = t57;

    // 0x180ee8602: shr r8, cl
    r8 = t58;

    // 0x180ee8605: xor r8, r9
    r8 = t59;

    // 0x180ee8608: imul r8, rdi
    r8 = t60;

    // 0x180ee8616: mov r10, r12
    r10 = v3835;

    // 0x180ee8619: xor r10, r9
    r10 = t61;

    // 0x180ee861c: imul r10, r9
    r10 = t62;

    // 0x180ee8620: mov rcx, r10
    rcx = v3899;

    // 0x180ee8623: shr rcx, 0x3c
    rcx = t63;

    // 0x180ee8627: mov rdi, r10
    rdi = v3899;

    // 0x180ee862a: shr rdi, 0x20
    rdi = t64;

    // 0x180ee862e: shr rdi, cl
    rdi = t65;

    // 0x180ee8631: xor rdi, r10
    rdi = t66;

    // 0x180ee8634: imul rdi, r9
    rdi = t67;

    // 0x180ee8638: xor r8, rdi
    r8 = t68;

    // 0x180ee8645: mov r10, r12
    r10 = v3835;

    // 0x180ee8648: xor r10, r9
    r10 = t69;

    // 0x180ee864b: imul r10, r9
    r10 = t70;

    // 0x180ee864f: mov rcx, r10
    rcx = v3957;

    // 0x180ee8652: shr rcx, 0x3c
    rcx = t71;

    // 0x180ee8656: mov r11, r10
    r11 = v3957;

    // 0x180ee8659: shr r11, 0x20
    r11 = t72;

    // 0x180ee865d: shr r11, cl
    r11 = t73;

    // 0x180ee866a: xor rcx, r8
    rcx = t74;

    // 0x180ee866d: xor r11, r10
    r11 = t75;

    // 0x180ee8670: imul r11, r9
    r11 = t76;

    // 0x180ee8674: xor r11, rdi
    r11 = t77;

    // 0x180ee8681: xor r9, r11
    r9 = t78;

    // 0x180ee8684: or r9, rcx
    r9 = t79;

    // 0x180ee8691: mov r10, r12
    r10 = v3835;

    // 0x180ee8694: xor r10, r8
    r10 = t80;

    // 0x180ee8697: imul r10, r8
    r10 = t81;

    // 0x180ee869b: mov rcx, r10
    rcx = v4040;

    // 0x180ee869e: shr rcx, 0x3c
    rcx = t82;

    // 0x180ee86a2: mov r11, r10
    r11 = v4040;

    // 0x180ee86a5: shr r11, 0x20
    r11 = t83;

    // 0x180ee86a9: shr r11, cl
    r11 = t84;

    // 0x180ee86ac: xor r11, r10
    r11 = t85;

    // 0x180ee86af: imul r11, r8
    r11 = t86;

    // 0x180ee86b3: xor r11, rdi
    r11 = t87;

    // 0x180ee86c0: xor rcx, r11
    rcx = t88;

    // 0x180ee86d7: sub r8, rax
    r8 = t89;

    // 0x180ee86da: imul r8, r10
    r8 = v4118;

    // 0x180ee86e1: or rcx, r9
    rcx = t90;

    // 0x180ee86e4: sete r10b
    r10 = t91;

    // 0x180ee86f2: mov r11, r12
    r11 = v3835;

    // 0x180ee86f5: xor r11, r9
    r11 = t92;

    // 0x180ee86f8: imul r11, r9
    r11 = t93;

    // 0x180ee86fc: mov rcx, r11
    rcx = v4157;

    // 0x180ee86ff: shr rcx, 0x3c
    rcx = t94;

    // 0x180ee8703: mov rbx, r11
    rbx = v4157;

    // 0x180ee8706: shr rbx, 0x20
    rbx = t95;

    // 0x180ee870a: shr rbx, cl
    rbx = t96;

    // 0x180ee870d: mov rcx, r10
    rcx = v4144;

    // 0x180ee8710: and ecx, esi
    rcx = t97;

    // 0x180ee8716: xor rbx, r11
    rbx = t98;

    // 0x180ee8719: imul rbx, r9
    rbx = t99;

    // 0x180ee871d: xor rbx, rdi
    rbx = t100;

    // 0x180ee8724: add r8, rax
    r8 = t101;

    // 0x180ee8727: mov rax, rbx
    rax = v4218;

    // 0x180ee872a: sub rax, r8
    rax = t102;

    // 0x180ee8737: add rdx, rax
    rdx = t103;

    // 0x180ee873a: imul rdx, rcx
    rdx = t104;

    // 0x180ee873e: add rdx, r8
    rdx = t105;

    // 0x180ee8741: mov rdi, rdx
    rdi = v4268;

    // 0x180ee874e: mov rax, r12
    rax = v3835;

    // 0x180ee8751: xor rax, r8
    rax = t106;

    // 0x180ee8754: imul rax, r8
    rax = t107;

    // 0x180ee8758: mov rcx, rax
    rcx = v4289;

    // 0x180ee875b: shr rcx, 0x3c
    rcx = t108;

    // 0x180ee875f: mov rsi, rax
    rsi = v4289;

    // 0x180ee8762: shr rsi, 0x20
    rsi = t109;

    // 0x180ee8766: shr rsi, cl
    rsi = t110;

    // 0x180ee8769: xor rsi, rax
    rsi = t111;

    // 0x180ee8776: mov r11, r12
    r11 = v3835;

    // 0x180ee8779: xor r11, r9
    r11 = t112;

    // 0x180ee877c: imul r11, r9
    r11 = t113;

    // 0x180ee8780: mov rcx, r11
    rcx = v4336;

    // 0x180ee8783: shr rcx, 0x3c
    rcx = t114;

    // 0x180ee8787: mov rax, r11
    rax = v4336;

    // 0x180ee878a: shr rax, 0x20
    rax = t115;

    // 0x180ee878e: shr rax, cl
    rax = t116;

    // 0x180ee8791: imul rsi, r8
    rsi = t117;

    // 0x180ee8795: xor rax, r11
    rax = t118;

    // 0x180ee8798: imul rax, r9
    rax = t119;

    // 0x180ee879c: xor rsi, rax
    rsi = t120;

    // 0x180ee87a9: mov r9, r12
    r9 = v3835;

    // 0x180ee87ac: xor r9, r8
    r9 = t121;

    // 0x180ee87af: imul r9, r8
    r9 = t122;

    // 0x180ee87b3: mov rcx, r9
    rcx = v4398;

    // 0x180ee87b6: shr rcx, 0x3c
    rcx = t123;

    // 0x180ee87ba: mov r11, r9
    r11 = v4398;

    // 0x180ee87bd: shr r11, 0x20
    r11 = t124;

    // 0x180ee87c1: shr r11, cl
    r11 = t125;

    // 0x180ee87ce: xor rcx, rsi
    rcx = t126;

    // 0x180ee87d1: xor r11, r9
    r11 = t127;

    // 0x180ee87d4: imul r11, r8
    r11 = t128;

    // 0x180ee87d8: xor r11, rax
    r11 = t129;

    // 0x180ee87e5: xor rsi, r11
    rsi = t130;

    // 0x180ee87e8: or rsi, rcx
    rsi = t131;

    // 0x180ee87f5: mov r9, r12
    r9 = v3835;

    // 0x180ee87f8: xor r9, r8
    r9 = t132;

    // 0x180ee87fb: imul r9, r8
    r9 = t133;

    // 0x180ee87ff: mov rcx, r9
    rcx = v4481;

    // 0x180ee8802: shr rcx, 0x3c
    rcx = t134;

    // 0x180ee8806: mov r11, r9
    r11 = v4481;

    // 0x180ee8809: shr r11, 0x20
    r11 = t135;

    // 0x180ee880d: shr r11, cl
    r11 = t136;

    // 0x180ee8810: xor r11, r9
    r11 = t137;

    // 0x180ee8813: imul r11, r8
    r11 = t138;

    // 0x180ee8817: xor r11, rax
    r11 = t139;

    // 0x180ee8824: xor rcx, r11
    rcx = t140;

    // 0x180ee882a: mov rdx, r15
    rdx = v2796;

    // 0x180ee8834: mov r14, qword ptr [rbp - 0x20]
    r14 = v2895;

    // 0x180ee8845: mov r9, rdi
    r9 = v4276;

    // 0x180ee8848: sub r11, rdi
    r11 = t141;

    // 0x180ee8852: imul r11, rdi
    r11 = v4565;

    // 0x180ee8858: or rcx, rsi
    rcx = t142;

    // 0x180ee885b: sete bl
    rbx = t143;

    // 0x180ee885e: and r14d, ebx
    r14 = t144;

    // 0x180ee8861: mov r15, r14
    r15 = v4607;

    // 0x180ee8872: mov r8, r12
    r8 = v3835;

    // 0x180ee8875: xor r8, rsi
    r8 = t145;

    // 0x180ee8878: imul r8, rsi
    r8 = t146;

    // 0x180ee887c: mov rcx, r8
    rcx = v4638;

    // 0x180ee887f: shr rcx, 0x3c
    rcx = t147;

    // 0x180ee8883: mov rdi, r8
    rdi = v4638;

    // 0x180ee8886: shr rdi, 0x20
    rdi = t148;

    // 0x180ee888a: shr rdi, cl
    rdi = t149;

    // 0x180ee888d: xor rdi, r8
    rdi = t150;

    // 0x180ee8890: imul rdi, rsi
    rdi = t151;

    // 0x180ee8894: xor rdi, rax
    rdi = t152;

    // 0x180ee889b: mov rcx, rdi
    rcx = v4678;

    // 0x180ee889e: sub rcx, r9
    rcx = t153;

    // 0x180ee88a1: mov rax, r9
    rax = v4563;

    // 0x180ee88a8: sub rcx, r11
    rcx = t154;

    // 0x180ee88b5: add r10, rcx
    r10 = t155;

    // 0x180ee88c2: mov r8, r12
    r8 = v3835;

    // 0x180ee88c5: xor r8, r9
    r8 = t156;

    // 0x180ee88c8: imul r8, r9
    r8 = t157;

    // 0x180ee88cc: mov rcx, r8
    rcx = v4748;

    // 0x180ee88cf: shr rcx, 0x3c
    rcx = t158;

    // 0x180ee88d3: mov rsi, r8
    rsi = v4748;

    // 0x180ee88d6: shr rsi, 0x20
    rsi = t159;

    // 0x180ee88da: shr rsi, cl
    rsi = t160;

    // 0x180ee88dd: xor rsi, r8
    rsi = t161;

    // 0x180ee88ea: mov r14, r12
    r14 = v3835;

    // 0x180ee88ed: xor r14, rbx
    r14 = t162;

    // 0x180ee88f0: imul r14, rbx
    r14 = t163;

    // 0x180ee88f4: mov rcx, r14
    rcx = v4795;

    // 0x180ee88f7: shr rcx, 0x3c
    rcx = t164;

    // 0x180ee88fb: mov r8, r14
    r8 = v4795;

    // 0x180ee88fe: shr r8, 0x20
    r8 = t165;

    // 0x180ee8902: shr r8, cl
    r8 = t166;

    // 0x180ee8905: imul rsi, r9
    rsi = t167;

    // 0x180ee8909: xor r8, r14
    r8 = t168;

    // 0x180ee890c: imul r8, rbx
    r8 = t169;

    // 0x180ee8910: xor rsi, r8
    rsi = t170;

    // 0x180ee891d: mov rbx, r12
    rbx = v3835;

    // 0x180ee8920: xor rbx, r9
    rbx = t171;

    // 0x180ee8923: imul rbx, r9
    rbx = t172;

    // 0x180ee8927: mov rcx, rbx
    rcx = v4857;

    // 0x180ee892a: shr rcx, 0x3c
    rcx = t173;

    // 0x180ee892e: mov r14, rbx
    r14 = v4857;

    // 0x180ee8931: shr r14, 0x20
    r14 = t174;

    // 0x180ee8935: shr r14, cl
    r14 = t175;

    // 0x180ee8942: xor rcx, rsi
    rcx = t176;

    // 0x180ee8945: xor r14, rbx
    r14 = t177;

    // 0x180ee8948: imul r14, r9
    r14 = t178;

    // 0x180ee894c: xor r14, r8
    r14 = t179;

    // 0x180ee8959: xor rsi, r14
    rsi = t180;

    // 0x180ee895c: or rsi, rcx
    rsi = t181;

    // 0x180ee8969: mov rbx, r12
    rbx = v3835;

    // 0x180ee896c: xor rbx, r9
    rbx = t182;

    // 0x180ee896f: imul rbx, r9
    rbx = t183;

    // 0x180ee8973: mov rcx, rbx
    rcx = v4940;

    // 0x180ee8976: shr rcx, 0x3c
    rcx = t184;

    // 0x180ee897a: mov r14, rbx
    r14 = v4940;

    // 0x180ee897d: shr r14, 0x20
    r14 = t185;

    // 0x180ee8981: shr r14, cl
    r14 = t186;

    // 0x180ee8984: xor r14, rbx
    r14 = t187;

    // 0x180ee8987: imul r14, r9
    r14 = t188;

    // 0x180ee898b: xor r14, r8
    r14 = t189;

    // 0x180ee8998: xor rcx, r14
    rcx = t190;

    // 0x180ee899b: imul r10, r15
    r10 = t191;

    // 0x180ee89a2: mov r15, qword ptr [rbp - 0x10]
    r15 = v2863;

    // 0x180ee89a9: lea r9, [r11 + r10]
    r9 = t192;

    // 0x180ee89ad: add r9, rax
    r9 = t193;

    // 0x180ee89ba: sub rbx, r9
    rbx = t194;

    // 0x180ee89cf: or rcx, rsi
    rcx = t195;

    // 0x180ee89d2: sete r14b
    r14 = t196;

    // 0x180ee89e0: mov rsi, r12
    rsi = v3835;

    // 0x180ee89e3: xor rsi, rdi
    rsi = t197;

    // 0x180ee89e6: imul rsi, rdi
    rsi = t198;

    // 0x180ee89ea: mov rcx, rsi
    rcx = v5075;

    // 0x180ee89ed: shr rcx, 0x3c
    rcx = t199;

    // 0x180ee89f1: mov rdx, rsi
    rdx = v5075;

    // 0x180ee89f4: shr rdx, 0x20
    rdx = t200;

    // 0x180ee89f8: shr rdx, cl
    rdx = t201;

    // 0x180ee89fb: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x180ee8a06: mov rcx, qword ptr [r13 + 0x38]
    rcx = v2050;

    // 0x180ee8a0e: mov rcx, qword ptr [r13 + 0x78]
    rcx = v2048;

    // 0x180ee8a19: mov rcx, qword ptr [r13 + 0x80]
    rcx = v2049;

    // 0x180ee8a27: mov rcx, qword ptr [r13 + 0xc8]
    rcx = v2051;

    // 0x180ee8a43: mov rcx, qword ptr [r13 + 0x120]
    rcx = v2058;

    // 0x180ee8a51: mov rcx, qword ptr [r13 + 0x138]
    rcx = v2053;

    // 0x180ee8a5f: mov rcx, qword ptr [r13 + 0x178]
    rcx = v2057;

    // 0x180ee8a77: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3335;

    // 0x180ee8a7e: mov r12, qword ptr [rbp - 0x40]
    r12 = v3005;

    // 0x180ee8a8d: xor rdx, rsi
    rdx = t202;

    // 0x180ee8a90: imul rdx, rdi
    rdx = t203;

    // 0x180ee8a94: xor rdx, r8
    rdx = t204;

    // 0x180ee8a9e: mov rcx, rdx
    rcx = v5267;

    // 0x180ee8aa1: sub rcx, qword ptr [rbp - 0x38]
    rcx = t205;

    // 0x180ee8aa5: sub rcx, r11
    rcx = t206;

    // 0x180ee8aa8: sub rcx, r10
    rcx = t207;

    // 0x180ee8aab: sub rcx, rbx
    rcx = v5303;

    // 0x180ee8ab8: add rdx, rcx
    rdx = t208;

    // 0x180ee8abb: add r9, rax
    r9 = t209;

    // 0x180ee8abe: add r9, rbx
    r9 = v5329;

    // 0x180ee8acb: add rax, r9
    rax = t210;

    // 0x180ee8ace: mov rsi, rax
    rsi = v5347;

    // 0x180ee8adb: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2792;

    // 0x180ee8ae2: mov r8, r9
    r8 = v5359;

    // 0x180ee8ae5: xor r8, rdi
    r8 = t211;

    // 0x180ee8ae8: imul r8, rdi
    r8 = t212;

    // 0x180ee8aec: mov rcx, r8
    rcx = v5370;

    // 0x180ee8aef: shr rcx, 0x3c
    rcx = t213;

    // 0x180ee8af3: mov rax, r8
    rax = v5370;

    // 0x180ee8af6: shr rax, 0x20
    rax = t214;

    // 0x180ee8afa: shr rax, cl
    rax = t215;

    // 0x180ee8b01: add rsi, rdx
    rsi = v5355;

    // 0x180ee8b08: xor rax, r8
    rax = t216;

    // 0x180ee8b0b: imul rax, rdi
    rax = t217;

    // 0x180ee8b19: mov rdi, r9
    rdi = v5359;

    // 0x180ee8b1c: xor rdi, rdx
    rdi = t218;

    // 0x180ee8b1f: imul rdi, rdx
    rdi = t219;

    // 0x180ee8b23: mov rcx, rdi
    rcx = v5444;

    // 0x180ee8b26: shr rcx, 0x3c
    rcx = t220;

    // 0x180ee8b2a: mov rsi, rdi
    rsi = v5444;

    // 0x180ee8b2d: shr rsi, 0x20
    rsi = t221;

    // 0x180ee8b31: shr rsi, cl
    rsi = t222;

    // 0x180ee8b34: xor rsi, rdi
    rsi = t223;

    // 0x180ee8b37: imul rsi, rdx
    rsi = t224;

    // 0x180ee8b3b: xor rsi, rax
    rsi = t225;

    // 0x180ee8b48: xor rax, rsi
    rax = t226;

    // 0x180ee8b4b: mov rdi, rsi
    rdi = v5484;

    // 0x180ee8b55: mov rcx, qword ptr [rbp - 8]
    rcx = v2794;

    // 0x180ee8b59: add rax, rcx
    rax = t227;

    // 0x180ee8b60: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5117;

    // 0x180ee8b64: sub rcx, rax
    rcx = t228;

    // 0x180ee8b71: add rax, rcx
    rax = t229;

    // 0x180ee8b74: mov r8, rax
    r8 = v5546;

    // 0x180ee8b88: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3398;

    // 0x180ee8b98: add r13, qword ptr [rbp - 0x30]
    r13 = t230;

    // 0x180ee8b9c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4189;

    // 0x180ee8ba0: imul r13, rsi
    r13 = t231;

    // 0x180ee8bae: mov r11, qword ptr [rbp - 0x98]
    r11 = v3701;

    // 0x180ee8bb5: imul rbx, r11
    rbx = t232;

    // 0x180ee8bc3: add r14, rbx
    r14 = t233;

    // 0x180ee8bc6: mov rax, qword ptr [rbp - 0x28]
    rax = v4098;

    // 0x180ee8bca: imul r14, rax
    r14 = v5619;

    // 0x180ee8bce: sub rbx, r14
    rbx = t234;

    // 0x180ee8bdb: add rcx, rbx
    rcx = t235;

    // 0x180ee8bde: imul rcx, rsi
    rcx = t236;

    // 0x180ee8be6: mov rcx, rsi
    rcx = v5603;

    // 0x180ee8be9: or rcx, rax
    rcx = t237;

    // 0x180ee8bec: mov r9, qword ptr [rbp - 0x18]
    r9 = v3427;

    // 0x180ee8bf0: or r9, qword ptr [rbp - 0x80]
    r9 = t238;

    // 0x180ee8bf4: or r9, qword ptr [rbp - 0x78]
    r9 = t239;

    // 0x180ee8bf8: or r9, rdx
    r9 = v5684;

    // 0x180ee8bfb: or r9, rcx
    r9 = t240;

    // 0x180ee8c02: imul r9, r8
    r9 = t241;

    // 0x180ee8c14: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2796;

    // 0x180ee8c1e: sub rax, qword ptr [rbp - 0x38]
    rax = t242;

    // 0x180ee8c22: sub rax, r9
    rax = t243;

    // 0x180ee8c2f: add r15, rax
    r15 = t244;

    // 0x180ee8c43: xor rsi, rdi
    rsi = t245;

    // 0x180ee8c50: add rax, rsi
    rax = t246;

    // 0x180ee8c6e: xor r8, rdi
    r8 = t247;

    // 0x180ee8c71: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5195;

    // 0x180ee8c78: lea rsi, [r10 + rdx]
    rsi = t248;

    // 0x180ee8c7c: sub r8, rsi
    r8 = t249;

    // 0x180ee8c89: add r9, r8
    r9 = t250;

    // 0x180ee8c8c: imul r9, r11
    r9 = t251;

    // 0x180ee8c90: mov r8, qword ptr [rbp - 0x88]
    r8 = v5143;

    // 0x180ee8c97: sub r8, rsi
    r8 = t252;

    // 0x180ee8c9e: sub r8, r9
    r8 = t253;

    // 0x180ee8cab: add r8, rdx
    r8 = t254;

    // 0x180ee8cb5: mov r10, r8
    r10 = v5884;

    // 0x180ee8cb8: imul r10, rcx
    r10 = t255;

    // 0x180ee8cd0: mov rdi, r12
    rdi = v5733;

    // 0x180ee8cd3: mov rdx, qword ptr [rbp - 8]
    rdx = v2794;

    // 0x180ee8cde: sub rdx, rsi
    rdx = t256;

    // 0x180ee8ce5: add r8, rdx
    r8 = t257;

    // 0x180ee8ce8: sub r8, r9
    r8 = t258;

    // 0x180ee8ceb: sub r8, r10
    r8 = t259;

    // 0x180ee8cf8: add rcx, r8
    rcx = t260;

    // 0x180ee8cff: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4678;

    // 0x180ee8d03: sub rdx, r13
    rdx = t261;

    // 0x180ee8d10: add r10, rdx
    r10 = t262;

    // 0x180ee8d13: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4607;

    // 0x180ee8d17: imul r10, rdx
    r10 = t263;

    // 0x180ee8d1b: add r10, r13
    r10 = t264;

    // 0x180ee8d28: sub rsi, r10
    rsi = t265;

    // 0x180ee8d2b: mov r8, qword ptr [rbp - 0xf8]
    r8 = v5031;

    // 0x180ee8d3a: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5267;

    // 0x180ee8d41: sub rcx, r10
    rcx = t266;

    // 0x180ee8d44: sub rcx, rsi
    rcx = v6077;

    // 0x180ee8d51: add rsi, rcx
    rsi = t267;

    // 0x180ee8d54: sub rbx, qword ptr [rbp - 0x30]
    rbx = t268;

    // 0x180ee8d62: add r11, rbx
    r11 = t269;

    // 0x180ee8d65: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4573;

    // 0x180ee8d69: imul r11, rcx
    r11 = v6113;

    // 0x180ee8d71: sub rbx, r11
    rbx = t270;

    // 0x180ee8d7e: lea r11, [rbx + r12]
    r11 = t271;

    // 0x180ee8d82: imul r11, rdx
    r11 = t272;

    // 0x180ee8d8a: sub rbx, r11
    rbx = t273;

    // 0x180ee8d97: add rdx, rbx
    rdx = t274;

    // 0x180ee8da2: sub rbx, rdx
    rbx = v6165;

    // 0x180ee8da5: add rbx, r12
    rbx = t275;

    // 0x180ee8da8: imul r15, rcx
    r15 = v5760;

    // 0x180ee8dac: xor rax, qword ptr [rbp - 0xb0]
    rax = t276;

    // 0x180ee8db3: mov r12, qword ptr [rbp - 0x100]
    r12 = v5169;

    // 0x180ee8dba: sub rax, r12
    rax = t277;

    // 0x180ee8dbd: imul rax, qword ptr [rbp - 0x98]
    rax = t278;

    // 0x180ee8dc5: mov r11, qword ptr [rbp - 0x90]
    r11 = v5130;

    // 0x180ee8dcc: sub r11, r12
    r11 = t279;

    // 0x180ee8dcf: sub r11, rax
    r11 = t280;

    // 0x180ee8dd9: imul r11, qword ptr [rbp - 0x28]
    r11 = t281;

    // 0x180ee8dde: add rax, r11
    rax = t282;

    // 0x180ee8de1: add r12, rax
    r12 = t283;

    // 0x180ee8de4: neg rax
    rax = t284;

    // 0x180ee8de7: imul rax, rcx
    rax = v6288;

    // 0x180ee8deb: mov rdx, qword ptr [rbp - 8]
    rdx = v5995;

    // 0x180ee8def: imul rdx, rcx
    rdx = v6300;

    // 0x180ee8df7: mov rdx, rcx
    rdx = v6121;

    // 0x180ee8dfa: mov rcx, r8
    rcx = v6058;

    // 0x180ee8dfd: or rdx, r8
    rdx = v6317;

    // 0x180ee8e00: mov r8, qword ptr [rbp - 0x10]
    r8 = v5238;

    // 0x180ee8e04: or rdx, r8
    rdx = v6321;

    // 0x180ee8e13: or r8, rcx
    r8 = v6319;

    // 0x180ee8e16: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5546;

    // 0x180ee8e1d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5716;

    // 0x180ee8e21: sub rcx, rsi
    rcx = t285;

    // 0x180ee8e24: add rsi, qword ptr [rbp - 0x38]
    rsi = t286;

    // 0x180ee8e28: sub rcx, r15
    rcx = t287;

    // 0x180ee8e2b: mov r13, rcx
    r13 = v6383;

    // 0x180ee8e2e: add rsi, r15
    rsi = t288;

    // 0x180ee8e3b: add rcx, rsi
    rcx = t289;

    // 0x180ee8e48: mov rsi, rdi
    rsi = v5929;

    // 0x180ee8e7a: or rsi, qword ptr [rbp - 0x138]
    rsi = v2920;

    // 0x180ee8e81: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4607;

    // 0x180ee8e85: or rsi, rdi
    rsi = v6480;

    // 0x180ee8e88: or rsi, r8
    rsi = v6482;

    // 0x180ee8e8b: or r8, rdi
    r8 = v6480;

    // 0x180ee8e8e: imul r13, r8
    r13 = t290;

    // 0x180ee8e92: add rcx, r13
    rcx = t291;

    // 0x180ee8e95: mov r13, qword ptr [rbp - 0x40]
    r13 = v5403;

    // 0x180ee8e99: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2673;

    // 0x180ee8ea7: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6249;

    // 0x180ee8eae: sub rcx, r11
    rcx = t292;

    // 0x180ee8eb1: add r12, rax
    r12 = t293;

    // 0x180ee8eb4: sub rcx, rax
    rcx = t294;

    // 0x180ee8eb7: imul rcx, r8
    rcx = t295;

    // 0x180ee8ebb: add rcx, r12
    rcx = t296;

    // 0x180ee8ec2: mov r12, rdi
    r12 = v6517;

    // 0x180ee8ec5: mov rax, qword ptr [rbp - 0x88]
    rax = v5884;

    // 0x180ee8ecc: mov r11, qword ptr [rbp - 0xd0]
    r11 = v5905;

    // 0x180ee8ed3: sub rax, r11
    rax = t297;

    // 0x180ee8ed6: mov r13, qword ptr [rbp - 8]
    r13 = v6302;

    // 0x180ee8eda: sub rax, r13
    rax = t298;

    // 0x180ee8edd: imul rax, r8
    rax = t299;

    // 0x180ee8ee1: mov rcx, rax
    rcx = v6614;

    // 0x180ee8eee: add rax, qword ptr [rbp - 0x48]
    rax = t300;

    // 0x180ee8ef2: add r9, rax
    r9 = t301;

    // 0x180ee8ef5: add r9, r11
    r9 = t302;

    // 0x180ee8ef8: add r9, r13
    r9 = t303;

    // 0x180ee8efb: add r9, rcx
    r9 = t304;

    // 0x180ee8f0f: xor rcx, qword ptr [rbp - 0xe0]
    rcx = t305;

    // 0x180ee8f16: sub rcx, r15
    rcx = t306;

    // 0x180ee8f23: add rdi, rcx
    rdi = t307;

    // 0x180ee8f26: or rdx, qword ptr [rbp - 0x28]
    rdx = t308;

    // 0x180ee8f2a: or rdx, qword ptr [rbp - 0x20]
    rdx = t309;

    // 0x180ee8f2e: mov r11, qword ptr [rbp - 0x98]
    r11 = v3701;

    // 0x180ee8f35: imul rdi, r11
    rdi = t310;

    // 0x180ee8f39: add rdi, r15
    rdi = t311;

    // 0x180ee8f46: sub rcx, rdi
    rcx = t312;

    // 0x180ee8f49: add rdi, qword ptr [rbp - 0xa8]
    rdi = t313;

    // 0x180ee8f5a: add r8, rdi
    r8 = t314;

    // 0x180ee8f5d: imul rcx, rdx
    rcx = t315;

    // 0x180ee8f61: add r8, rcx
    r8 = t316;

    // 0x180ee8f7a: xor rcx, qword ptr [rbp - 0xb0]
    rcx = t317;

    // 0x180ee8f81: mov rdi, qword ptr [rbp - 0x110]
    rdi = v5156;

    // 0x180ee8f88: sub rdi, rcx
    rdi = t318;

    // 0x180ee8f8b: imul rdi, rsi
    rdi = t319;

    // 0x180ee8f8f: add rdi, rcx
    rdi = t320;

    // 0x180ee8fa4: add rcx, qword ptr [rbp - 0x50]
    rcx = t321;

    // 0x180ee8fa8: add rcx, qword ptr [rbp - 0x108]
    rcx = t322;

    // 0x180ee8faf: imul rcx, r11
    rcx = t323;

    // 0x180ee8fb3: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5800;

    // 0x180ee8fb7: add rdi, rcx
    rdi = t324;

    // 0x180ee8fc4: sub r8, rdi
    r8 = t325;

    // 0x180ee8fc7: add rcx, rax
    rcx = t326;

    // 0x180ee8fca: imul r8, rdx
    r8 = t327;

    // 0x180ee8fce: add rcx, r8
    rcx = t328;

    // 0x180ee8ff4: imul rax, rsi
    rax = t329;

    // 0x180ee8ff8: add rax, qword ptr [rbp - 0xc8]
    rax = t330;

    // 0x180ee9007: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5195;

    // 0x180ee900e: mov rax, qword ptr [rbp - 0x120]
    rax = v5208;

    // 0x180ee9015: sub rax, rcx
    rax = t331;

    // 0x180ee9018: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6444;

    // 0x180ee901c: sub rax, rdi
    rax = t332;

    // 0x180ee901f: mov rsi, rax
    rsi = v6959;

    // 0x180ee902c: add rax, rsi
    rax = t333;

    // 0x180ee902f: or rdx, r11
    rdx = t334;

    // 0x180ee9032: imul rdx, rax
    rdx = t335;

    // 0x180ee9036: add rdi, rcx
    rdi = t336;

    // 0x180ee9043: add rax, rdi
    rax = t337;

    // 0x180ee9046: add rax, rdx
    rax = t338;

    // 0x180ee9051: add r10, qword ptr [rbp - 0x118]
    r10 = t339;

    // 0x180ee9058: add r10, qword ptr [rbp - 0x78]
    r10 = v7027;

    // 0x180ee9066: add rax, r10
    rax = t340;

    // 0x180ee9069: add rax, qword ptr [rbp - 0x68]
    rax = v7045;

    // 0x180ee9075: add r14, qword ptr [rbp - 0x128]
    r14 = t341;

    // 0x180ee907c: add r14, qword ptr [rbp - 0x30]
    r14 = t342;

    // 0x180ee9080: add r14, qword ptr [rbp - 0x70]
    r14 = t343;

    // 0x180ee9084: add r14, qword ptr [rbp - 0x60]
    r14 = t344;

    // 0x180ee9088: add r14, qword ptr [rbp - 0x58]
    r14 = v7096;

    // 0x180ee908c: add r14, rbx
    r14 = v7104;

    // 0x180ee9099: add rax, r14
    rax = t345;

    // 0x180ee909c: add rax, qword ptr [rbp - 0x40]
    rax = t346;

    // 0x180ee90a7: pop rbp
    rbp = v2057;

    // 0x1803cb976: mov rsp, r12
    rsp = v6590;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6507;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6571;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6654;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6760;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6810;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6883;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6926;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7008;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1800fd21c: mov rdi, r9
    rdi = v7192;

    // 0x1800fd21f: mov r15, r8
    r15 = v7170;

    // 0x1800fd222: mov r12, rdx
    r12 = v7180;

    // 0x1800fd225: mov rbx, rcx
    rbx = v7178;

    // 0x1800fd232: mov rdx, r9
    rdx = v7192;

    // 0x1800fd235: imul rdx, rax
    rdx = t347;

    // 0x1800fd239: mov rsi, rdx
    rsi = v7358;

    // 0x1800fd23c: shr rsi, 0x20
    rsi = t348;

    // 0x1800fd240: mov rcx, rdx
    rcx = v7358;

    // 0x1800fd243: shr rcx, 0x3c
    rcx = t349;

    // 0x1800fd247: shr rsi, cl
    rsi = t350;

    // 0x1800fd24a: xor rsi, rdx
    rsi = t351;

    // 0x1800fd24d: imul rsi, rax
    rsi = t352;

    // 0x1800fd251: xor rsi, r9
    rsi = t353;

    // 0x1800fd25e: imul rax, rsi
    rax = t354;

    // 0x1800fd26c: xor rdx, rax
    rdx = t355;

    // 0x1800fd26f: imul rdx, r8
    rdx = t356;

    // 0x1800fd27d: imul rax, rsi
    rax = t357;

    // 0x1800fd28b: xor rcx, r9
    rcx = t358;

    // 0x1800fd28e: xor rcx, rax
    rcx = t359;

    // 0x1800fd29b: imul rax, rsi
    rax = t360;

    // 0x1800fd2a6: sub r8, rax
    r8 = t361;

    // 0x1800fd2a9: call r8
    rsp = 0x7fff001fef78;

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
    *(uint8_t*)0x7fff001fee7f = t369;
    *(uint8_t*)0x7fff001fee7e = t370;
    *(uint8_t*)0x7fff001fee7d = t371;
    *(uint8_t*)0x7fff001fee7c = t372;
    *(uint8_t*)0x7fff001fee7b = t373;
    *(uint8_t*)0x7fff001fee7a = t374;
    *(uint8_t*)0x7fff001fee79 = t375;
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

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t397;
    *(uint8_t*)0x7fff001feee6 = t398;
    *(uint8_t*)0x7fff001feee5 = t399;
    *(uint8_t*)0x7fff001feee4 = t400;
    *(uint8_t*)0x7fff001feee3 = t401;
    *(uint8_t*)0x7fff001feee2 = t402;
    *(uint8_t*)0x7fff001feee1 = t403;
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
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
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
    *(uint8_t*)0x7fff001fef37 = t418;
    *(uint8_t*)0x7fff001fef36 = t419;
    *(uint8_t*)0x7fff001fef35 = t420;
    *(uint8_t*)0x7fff001fef34 = t421;
    *(uint8_t*)0x7fff001fef33 = t422;
    *(uint8_t*)0x7fff001fef32 = t423;
    *(uint8_t*)0x7fff001fef31 = t424;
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
    *(uint8_t*)0x7fff001fef67 = t425;
    *(uint8_t*)0x7fff001fef66 = t426;
    *(uint8_t*)0x7fff001fef65 = t427;
    *(uint8_t*)0x7fff001fef64 = t428;
    *(uint8_t*)0x7fff001fef63 = t429;
    *(uint8_t*)0x7fff001fef62 = t430;
    *(uint8_t*)0x7fff001fef61 = t431;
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
    *(uint8_t*)0x7fff001fef7f = t432;
    *(uint8_t*)0x7fff001fef7e = t433;
    *(uint8_t*)0x7fff001fef7d = t434;
    *(uint8_t*)0x7fff001fef7c = t435;
    *(uint8_t*)0x7fff001fef7b = t436;
    *(uint8_t*)0x7fff001fef7a = t437;
    *(uint8_t*)0x7fff001fef79 = t438;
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

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803fffda: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812bab75: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812bab86: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ee8264: push rbp
    *(uint8_t*)0x7fff001fee37 = t439;
    *(uint8_t*)0x7fff001fee36 = t440;
    *(uint8_t*)0x7fff001fee35 = t441;
    *(uint8_t*)0x7fff001fee34 = t442;
    *(uint8_t*)0x7fff001fee33 = t443;
    *(uint8_t*)0x7fff001fee32 = t444;
    *(uint8_t*)0x7fff001fee31 = t445;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ee8287: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x180ee82c1: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdeb2d22a561c6e82;

    // 0x180ee82ca: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2863;

    // 0x180ee82da: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf8dc6d3c60cc5e8;

    // 0x180ee82e0: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2895;

    // 0x180ee82ee: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf8dc6d3c60cc5e7;

    // 0x180ee82f9: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v2920;

    // 0x180ee8332: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v2794;

    // 0x180ee8339: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3005;

    // 0x180ee83a9: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = t446;
    *(uint8_t*)0x7fff001fed8e = t447;
    *(uint8_t*)0x7fff001fed8d = t448;
    *(uint8_t*)0x7fff001fed8c = t449;
    *(uint8_t*)0x7fff001fed8b = t450;
    *(uint8_t*)0x7fff001fed8a = t451;
    *(uint8_t*)0x7fff001fed89 = t452;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x180ee843f: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x58;
    *(uint8_t*)0x7fff001fed06 = 0xa7;
    *(uint8_t*)0x7fff001fed05 = 0xe4;
    *(uint8_t*)0x7fff001fed04 = 0x32;
    *(uint8_t*)0x7fff001fed03 = 0xa0;
    *(uint8_t*)0x7fff001fed02 = 0x39;
    *(uint8_t*)0x7fff001fed01 = 0x6;
    *(uint64_t*)0x7fff001fed00 = v3307;

    // 0x180ee8456: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf1;
    *(uint64_t*)0x7fff001fed68 = v3335;

    // 0x180ee847b: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3398;

    // 0x180ee8493: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3427;

    // 0x180ee84ab: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v3456;

    // 0x180ee84c3: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v3485;

    // 0x180ee84de: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v3205;

    // 0x180ee8556: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3666;

    // 0x180ee8562: and r11d, ecx
    *(bytes<0>*)<sym> = t453;

    // 0x180ee859b: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t454;
    *(uint8_t*)0x7fff001fed9e = t455;
    *(uint8_t*)0x7fff001fed9d = t456;
    *(uint8_t*)0x7fff001fed9c = t457;
    *(uint8_t*)0x7fff001fed9b = t458;
    *(uint8_t*)0x7fff001fed9a = t459;
    *(uint8_t*)0x7fff001fed99 = t460;
    *(uint64_t*)0x7fff001fed98 = v3701;

    // 0x180ee85b1: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t461;
    *(uint8_t*)0x7fff001fed0e = t462;
    *(uint8_t*)0x7fff001fed0d = t463;
    *(uint8_t*)0x7fff001fed0c = t464;
    *(uint8_t*)0x7fff001fed0b = t465;
    *(uint8_t*)0x7fff001fed0a = t466;
    *(uint8_t*)0x7fff001fed09 = t467;
    *(uint64_t*)0x7fff001fed08 = v3783;

    // 0x180ee85d5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4db5f8e77227b26a;

    // 0x180ee86c9: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v4098;

    // 0x180ee8710: and ecx, esi
    *(bytes<0>*)<sym> = t468;

    // 0x180ee8712: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t469;
    *(uint8_t*)0x7fff001fedd6 = t470;
    *(uint8_t*)0x7fff001fedd5 = t471;
    *(uint8_t*)0x7fff001fedd4 = t472;
    *(uint8_t*)0x7fff001fedd3 = t473;
    *(uint8_t*)0x7fff001fedd2 = t474;
    *(uint8_t*)0x7fff001fedd1 = t475;
    *(uint64_t*)0x7fff001fedd0 = v4189;

    // 0x180ee8720: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t476;
    *(uint8_t*)0x7fff001fee06 = t477;
    *(uint8_t*)0x7fff001fee05 = t478;
    *(uint8_t*)0x7fff001fee04 = t479;
    *(uint8_t*)0x7fff001fee03 = t480;
    *(uint8_t*)0x7fff001fee02 = t481;
    *(uint8_t*)0x7fff001fee01 = t482;
    *(uint64_t*)0x7fff001fee00 = v4218;

    // 0x180ee882d: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0xae;
    *(uint8_t*)0x7fff001fed46 = 0x18;
    *(uint8_t*)0x7fff001fed45 = 0x41;
    *(uint8_t*)0x7fff001fed44 = 0x59;
    *(uint8_t*)0x7fff001fed43 = 0xb4;
    *(uint8_t*)0x7fff001fed42 = 0xbc;
    *(uint8_t*)0x7fff001fed41 = 0xaa;
    *(uint64_t*)0x7fff001fed40 = v2796;

    // 0x180ee884e: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v4573;

    // 0x180ee885e: and r14d, ebx
    *(bytes<0>*)<sym> = t483;

    // 0x180ee8864: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t484;
    *(uint8_t*)0x7fff001fee16 = t485;
    *(uint8_t*)0x7fff001fee15 = t486;
    *(uint8_t*)0x7fff001fee14 = t487;
    *(uint8_t*)0x7fff001fee13 = t488;
    *(uint8_t*)0x7fff001fee12 = t489;
    *(uint8_t*)0x7fff001fee11 = t490;
    *(uint64_t*)0x7fff001fee10 = v4607;

    // 0x180ee8897: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t491;
    *(uint8_t*)0x7fff001fedde = t492;
    *(uint8_t*)0x7fff001feddd = t493;
    *(uint8_t*)0x7fff001feddc = t494;
    *(uint8_t*)0x7fff001feddb = t495;
    *(uint8_t*)0x7fff001fedda = t496;
    *(uint8_t*)0x7fff001fedd9 = t497;
    *(uint64_t*)0x7fff001fedd8 = v4678;

    // 0x180ee88a4: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t498;
    *(uint8_t*)0x7fff001fedfe = t499;
    *(uint8_t*)0x7fff001fedfd = t500;
    *(uint8_t*)0x7fff001fedfc = t501;
    *(uint8_t*)0x7fff001fedfb = t502;
    *(uint8_t*)0x7fff001fedfa = t503;
    *(uint8_t*)0x7fff001fedf9 = t504;
    *(uint64_t*)0x7fff001fedf8 = v4563;

    // 0x180ee89c1: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5031;

    // 0x180ee89ff: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x3;
    *(uint8_t*)0x7fff001fed1e = 0xf8;
    *(uint8_t*)0x7fff001fed1d = 0xab;
    *(uint8_t*)0x7fff001fed1c = 0xc5;
    *(uint8_t*)0x7fff001fed1b = 0xe3;
    *(uint8_t*)0x7fff001fed1a = 0x26;
    *(uint8_t*)0x7fff001fed19 = 0x98;
    *(uint64_t*)0x7fff001fed18 = v5104;

    // 0x180ee8a0a: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t505;
    *(uint8_t*)0x7fff001fedee = t506;
    *(uint8_t*)0x7fff001feded = t507;
    *(uint8_t*)0x7fff001fedec = t508;
    *(uint8_t*)0x7fff001fedeb = t509;
    *(uint8_t*)0x7fff001fedea = t510;
    *(uint8_t*)0x7fff001fede9 = t511;
    *(uint64_t*)0x7fff001fede8 = v5117;

    // 0x180ee8a12: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t512;
    *(uint8_t*)0x7fff001feda6 = t513;
    *(uint8_t*)0x7fff001feda5 = t514;
    *(uint8_t*)0x7fff001feda4 = t515;
    *(uint8_t*)0x7fff001feda3 = t516;
    *(uint8_t*)0x7fff001feda2 = t517;
    *(uint8_t*)0x7fff001feda1 = t518;
    *(uint64_t*)0x7fff001feda0 = v5130;

    // 0x180ee8a20: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t519;
    *(uint8_t*)0x7fff001fedae = t520;
    *(uint8_t*)0x7fff001fedad = t521;
    *(uint8_t*)0x7fff001fedac = t522;
    *(uint8_t*)0x7fff001fedab = t523;
    *(uint8_t*)0x7fff001fedaa = t524;
    *(uint8_t*)0x7fff001feda9 = t525;
    *(uint64_t*)0x7fff001feda8 = v5143;

    // 0x180ee8a2e: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t526;
    *(uint8_t*)0x7fff001fed26 = t527;
    *(uint8_t*)0x7fff001fed25 = t528;
    *(uint8_t*)0x7fff001fed24 = t529;
    *(uint8_t*)0x7fff001fed23 = t530;
    *(uint8_t*)0x7fff001fed22 = t531;
    *(uint8_t*)0x7fff001fed21 = t532;
    *(uint64_t*)0x7fff001fed20 = v5156;

    // 0x180ee8a3c: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x60;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x4;
    *(uint64_t*)0x7fff001fed30 = v5169;

    // 0x180ee8a4a: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t533;
    *(uint8_t*)0x7fff001fed86 = t534;
    *(uint8_t*)0x7fff001fed85 = t535;
    *(uint8_t*)0x7fff001fed84 = t536;
    *(uint8_t*)0x7fff001fed83 = t537;
    *(uint8_t*)0x7fff001fed82 = t538;
    *(uint8_t*)0x7fff001fed81 = t539;
    *(uint64_t*)0x7fff001fed80 = v5182;

    // 0x180ee8a58: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t540;
    *(uint8_t*)0x7fff001fed7e = t541;
    *(uint8_t*)0x7fff001fed7d = t542;
    *(uint8_t*)0x7fff001fed7c = t543;
    *(uint8_t*)0x7fff001fed7b = t544;
    *(uint8_t*)0x7fff001fed7a = t545;
    *(uint8_t*)0x7fff001fed79 = t546;
    *(uint64_t*)0x7fff001fed78 = v5195;

    // 0x180ee8a66: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t547;
    *(uint8_t*)0x7fff001fed16 = t548;
    *(uint8_t*)0x7fff001fed15 = t549;
    *(uint8_t*)0x7fff001fed14 = t550;
    *(uint8_t*)0x7fff001fed13 = t551;
    *(uint8_t*)0x7fff001fed12 = t552;
    *(uint8_t*)0x7fff001fed11 = t553;
    *(uint64_t*)0x7fff001fed10 = v5208;

    // 0x180ee8a82: mov qword ptr [rcx + r12], r13
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf1;
    *(uint64_t*)0x7fff001ff020 = v5223;

    // 0x180ee8a89: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v5238;

    // 0x180ee8a97: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t554;
    *(uint8_t*)0x7fff001fed4e = t555;
    *(uint8_t*)0x7fff001fed4d = t556;
    *(uint8_t*)0x7fff001fed4c = t557;
    *(uint8_t*)0x7fff001fed4b = t558;
    *(uint8_t*)0x7fff001fed4a = t559;
    *(uint8_t*)0x7fff001fed49 = t560;
    *(uint64_t*)0x7fff001fed48 = v5267;

    // 0x180ee8b04: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t561;
    *(uint8_t*)0x7fff001fedf6 = t562;
    *(uint8_t*)0x7fff001fedf5 = t563;
    *(uint8_t*)0x7fff001fedf4 = t564;
    *(uint8_t*)0x7fff001fedf3 = t565;
    *(uint8_t*)0x7fff001fedf2 = t566;
    *(uint8_t*)0x7fff001fedf1 = t567;
    *(uint64_t*)0x7fff001fedf0 = v5403;

    // 0x180ee8b4e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t568;
    *(uint8_t*)0x7fff001fed2e = t569;
    *(uint8_t*)0x7fff001fed2d = t570;
    *(uint8_t*)0x7fff001fed2c = t571;
    *(uint8_t*)0x7fff001fed2b = t572;
    *(uint8_t*)0x7fff001fed2a = t573;
    *(uint8_t*)0x7fff001fed29 = t574;
    *(uint64_t*)0x7fff001fed28 = v5493;

    // 0x180ee8b5c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t575;
    *(uint8_t*)0x7fff001fedfe = t576;
    *(uint8_t*)0x7fff001fedfd = t577;
    *(uint8_t*)0x7fff001fedfc = t578;
    *(uint8_t*)0x7fff001fedfb = t579;
    *(uint8_t*)0x7fff001fedfa = t580;
    *(uint8_t*)0x7fff001fedf9 = t581;
    *(uint64_t*)0x7fff001fedf8 = v5515;

    // 0x180ee8b77: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t582;
    *(uint8_t*)0x7fff001fed5e = t583;
    *(uint8_t*)0x7fff001fed5d = t584;
    *(uint8_t*)0x7fff001fed5c = t585;
    *(uint8_t*)0x7fff001fed5b = t586;
    *(uint8_t*)0x7fff001fed5a = t587;
    *(uint8_t*)0x7fff001fed59 = t588;
    *(uint64_t*)0x7fff001fed58 = v5546;

    // 0x180ee8b80: cmp qword ptr [rbp - 0x50], 0
    *(bytes<0>*)<sym> = v3666;

    // 0x180ee8be2: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t589;
    *(uint8_t*)0x7fff001fee06 = t590;
    *(uint8_t*)0x7fff001fee05 = t591;
    *(uint8_t*)0x7fff001fee04 = t592;
    *(uint8_t*)0x7fff001fee03 = t593;
    *(uint8_t*)0x7fff001fee02 = t594;
    *(uint8_t*)0x7fff001fee01 = t595;
    *(uint64_t*)0x7fff001fee00 = v5651;

    // 0x180ee8bfe: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t596;
    *(uint8_t*)0x7fff001fee0e = t597;
    *(uint8_t*)0x7fff001fee0d = t598;
    *(uint8_t*)0x7fff001fee0c = t599;
    *(uint8_t*)0x7fff001fee0b = t600;
    *(uint8_t*)0x7fff001fee0a = t601;
    *(uint8_t*)0x7fff001fee09 = t602;
    *(uint64_t*)0x7fff001fee08 = v5668;

    // 0x180ee8c06: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t603;
    *(uint8_t*)0x7fff001fee1e = t604;
    *(uint8_t*)0x7fff001fee1d = t605;
    *(uint8_t*)0x7fff001fee1c = t606;
    *(uint8_t*)0x7fff001fee1b = t607;
    *(uint8_t*)0x7fff001fee1a = t608;
    *(uint8_t*)0x7fff001fee19 = t609;
    *(uint64_t*)0x7fff001fee18 = v5716;

    // 0x180ee8c3c: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t610;
    *(uint8_t*)0x7fff001fed56 = t611;
    *(uint8_t*)0x7fff001fed55 = t612;
    *(uint8_t*)0x7fff001fed54 = t613;
    *(uint8_t*)0x7fff001fed53 = t614;
    *(uint8_t*)0x7fff001fed52 = t615;
    *(uint8_t*)0x7fff001fed51 = t616;
    *(uint64_t*)0x7fff001fed50 = v5500;

    // 0x180ee8c60: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x79;
    *(uint8_t*)0x7fff001fedb6 = 0x7d;
    *(uint8_t*)0x7fff001fedb5 = 0xaf;
    *(uint8_t*)0x7fff001fedb4 = 0x5a;
    *(uint8_t*)0x7fff001fedb3 = 0xd3;
    *(uint8_t*)0x7fff001fedb2 = 0x86;
    *(uint8_t*)0x7fff001fedb1 = 0xa6;
    *(uint64_t*)0x7fff001fedb0 = v5800;

    // 0x180ee8c9a: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t617;
    *(uint8_t*)0x7fff001fedee = t618;
    *(uint8_t*)0x7fff001feded = t619;
    *(uint8_t*)0x7fff001fedec = t620;
    *(uint8_t*)0x7fff001fedeb = t621;
    *(uint8_t*)0x7fff001fedea = t622;
    *(uint8_t*)0x7fff001fede9 = t623;
    *(uint64_t*)0x7fff001fede8 = v5829;

    // 0x180ee8cae: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t624;
    *(uint8_t*)0x7fff001fedae = t625;
    *(uint8_t*)0x7fff001fedad = t626;
    *(uint8_t*)0x7fff001fedac = t627;
    *(uint8_t*)0x7fff001fedab = t628;
    *(uint8_t*)0x7fff001fedaa = t629;
    *(uint8_t*)0x7fff001feda9 = t630;
    *(uint64_t*)0x7fff001feda8 = v5884;

    // 0x180ee8cbc: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t631;
    *(uint8_t*)0x7fff001fed66 = t632;
    *(uint8_t*)0x7fff001fed65 = t633;
    *(uint8_t*)0x7fff001fed64 = t634;
    *(uint8_t*)0x7fff001fed63 = t635;
    *(uint8_t*)0x7fff001fed62 = t636;
    *(uint8_t*)0x7fff001fed61 = t637;
    *(uint64_t*)0x7fff001fed60 = v5905;

    // 0x180ee8cd7: sub qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xff;
    *(uint8_t*)0x7fff001fed76 = 0xff;
    *(uint8_t*)0x7fff001fed75 = 0x80;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0xff;
    *(uint8_t*)0x7fff001fed72 = 0xe0;
    *(uint8_t*)0x7fff001fed71 = 0x10;
    *(uint64_t*)0x7fff001fed70 = 0xffff8000ffe01000;

    // 0x180ee8ce1: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t638;
    *(uint8_t*)0x7fff001fede6 = t639;
    *(uint8_t*)0x7fff001fede5 = t640;
    *(uint8_t*)0x7fff001fede4 = t641;
    *(uint8_t*)0x7fff001fede3 = t642;
    *(uint8_t*)0x7fff001fede2 = t643;
    *(uint8_t*)0x7fff001fede1 = t644;
    *(uint64_t*)0x7fff001fede0 = v5950;

    // 0x180ee8cfb: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t645;
    *(uint8_t*)0x7fff001fee2e = t646;
    *(uint8_t*)0x7fff001fee2d = t647;
    *(uint8_t*)0x7fff001fee2c = t648;
    *(uint8_t*)0x7fff001fee2b = t649;
    *(uint8_t*)0x7fff001fee2a = t650;
    *(uint8_t*)0x7fff001fee29 = t651;
    *(uint64_t*)0x7fff001fee28 = v5995;

    // 0x180ee8d36: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6060;

    // 0x180ee8d6d: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t652;
    *(uint8_t*)0x7fff001fedc6 = t653;
    *(uint8_t*)0x7fff001fedc5 = t654;
    *(uint8_t*)0x7fff001fedc4 = t655;
    *(uint8_t*)0x7fff001fedc3 = t656;
    *(uint8_t*)0x7fff001fedc2 = t657;
    *(uint8_t*)0x7fff001fedc1 = t658;
    *(uint64_t*)0x7fff001fedc0 = v6123;

    // 0x180ee8d86: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t659;
    *(uint8_t*)0x7fff001fedd6 = t660;
    *(uint8_t*)0x7fff001fedd5 = t661;
    *(uint8_t*)0x7fff001fedd4 = t662;
    *(uint8_t*)0x7fff001fedd3 = t663;
    *(uint8_t*)0x7fff001fedd2 = t664;
    *(uint8_t*)0x7fff001fedd1 = t665;
    *(uint64_t*)0x7fff001fedd0 = v6150;

    // 0x180ee8d9e: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6183;

    // 0x180ee8dd2: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t666;
    *(uint8_t*)0x7fff001feda6 = t667;
    *(uint8_t*)0x7fff001feda5 = t668;
    *(uint8_t*)0x7fff001feda4 = t669;
    *(uint8_t*)0x7fff001feda3 = t670;
    *(uint8_t*)0x7fff001feda2 = t671;
    *(uint8_t*)0x7fff001feda1 = t672;
    *(uint64_t*)0x7fff001feda0 = v6249;

    // 0x180ee8df3: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t673;
    *(uint8_t*)0x7fff001fee2e = t674;
    *(uint8_t*)0x7fff001fee2d = t675;
    *(uint8_t*)0x7fff001fee2c = t676;
    *(uint8_t*)0x7fff001fee2b = t677;
    *(uint8_t*)0x7fff001fee2a = t678;
    *(uint8_t*)0x7fff001fee29 = t679;
    *(uint64_t*)0x7fff001fee28 = v6302;

    // 0x180ee8e0b: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6337;

    // 0x180ee8e5b: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0xb9;
    *(uint8_t*)0x7fff001fee26 = 0x68;
    *(uint8_t*)0x7fff001fee25 = 0x8b;
    *(uint8_t*)0x7fff001fee24 = 0x9b;
    *(uint8_t*)0x7fff001fee23 = 0xfd;
    *(uint8_t*)0x7fff001fee22 = 0x7c;
    *(uint8_t*)0x7fff001fee21 = 0x3;
    *(uint64_t*)0x7fff001fee20 = v6424;

    // 0x180ee8e6c: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0xc6;
    *(uint8_t*)0x7fff001fee1e = 0x72;
    *(uint8_t*)0x7fff001fee1d = 0xc0;
    *(uint8_t*)0x7fff001fee1c = 0xc2;
    *(uint8_t*)0x7fff001fee1b = 0x2b;
    *(uint8_t*)0x7fff001fee1a = 0x4c;
    *(uint8_t*)0x7fff001fee19 = 0x97;
    *(uint64_t*)0x7fff001fee18 = v6444;

    // 0x180ee8ea0: mov qword ptr [rdi], r13
    *(uint8_t*)0x7fff001fee47 = t680;
    *(uint8_t*)0x7fff001fee46 = t681;
    *(uint8_t*)0x7fff001fee45 = t682;
    *(uint8_t*)0x7fff001fee44 = t683;
    *(uint8_t*)0x7fff001fee43 = t684;
    *(uint8_t*)0x7fff001fee42 = t685;
    *(uint8_t*)0x7fff001fee41 = t686;
    *(uint64_t*)0x7fff001fee40 = v6515;

    // 0x180ee8ea3: mov qword ptr [rdi + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t687;
    *(uint8_t*)0x7fff001fee7e = t688;
    *(uint8_t*)0x7fff001fee7d = t689;
    *(uint8_t*)0x7fff001fee7c = t690;
    *(uint8_t*)0x7fff001fee7b = t691;
    *(uint8_t*)0x7fff001fee7a = t692;
    *(uint8_t*)0x7fff001fee79 = t693;
    *(uint64_t*)0x7fff001fee78 = v6507;

    // 0x180ee8ebe: mov qword ptr [rdi + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t694;
    *(uint8_t*)0x7fff001feebe = t695;
    *(uint8_t*)0x7fff001feebd = t696;
    *(uint8_t*)0x7fff001feebc = t697;
    *(uint8_t*)0x7fff001feebb = t698;
    *(uint8_t*)0x7fff001feeba = t699;
    *(uint8_t*)0x7fff001feeb9 = t700;
    *(uint64_t*)0x7fff001feeb8 = v6571;

    // 0x180ee8efe: mov qword ptr [rdi + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t701;
    *(uint8_t*)0x7fff001feec6 = t702;
    *(uint8_t*)0x7fff001feec5 = t703;
    *(uint8_t*)0x7fff001feec4 = t704;
    *(uint8_t*)0x7fff001feec3 = t705;
    *(uint8_t*)0x7fff001feec2 = t706;
    *(uint8_t*)0x7fff001feec1 = t707;
    *(uint64_t*)0x7fff001feec0 = v6654;

    // 0x180ee8f64: mov qword ptr [r12 + 0xa0], r8
    *(uint8_t*)0x7fff001feee7 = t708;
    *(uint8_t*)0x7fff001feee6 = t709;
    *(uint8_t*)0x7fff001feee5 = t710;
    *(uint8_t*)0x7fff001feee4 = t711;
    *(uint8_t*)0x7fff001feee3 = t712;
    *(uint8_t*)0x7fff001feee2 = t713;
    *(uint8_t*)0x7fff001feee1 = t714;
    *(uint64_t*)0x7fff001feee0 = v6760;

    // 0x180ee8f92: mov qword ptr [r12 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t715;
    *(uint8_t*)0x7fff001fef0e = t716;
    *(uint8_t*)0x7fff001fef0d = t717;
    *(uint8_t*)0x7fff001fef0c = t718;
    *(uint8_t*)0x7fff001fef0b = t719;
    *(uint8_t*)0x7fff001fef0a = t720;
    *(uint8_t*)0x7fff001fef09 = t721;
    *(uint64_t*)0x7fff001fef08 = v6810;

    // 0x180ee8fd1: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t722;
    *(uint8_t*)0x7fff001fef7e = t723;
    *(uint8_t*)0x7fff001fef7d = t724;
    *(uint8_t*)0x7fff001fef7c = t725;
    *(uint8_t*)0x7fff001fef7b = t726;
    *(uint8_t*)0x7fff001fef7a = t727;
    *(uint8_t*)0x7fff001fef79 = t728;
    *(uint64_t*)0x7fff001fef78 = v6883;

    // 0x180ee8fff: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t729;
    *(uint8_t*)0x7fff001fefb6 = t730;
    *(uint8_t*)0x7fff001fefb5 = t731;
    *(uint8_t*)0x7fff001fefb4 = t732;
    *(uint8_t*)0x7fff001fefb3 = t733;
    *(uint8_t*)0x7fff001fefb2 = t734;
    *(uint8_t*)0x7fff001fefb1 = t735;
    *(uint64_t*)0x7fff001fefb0 = v6926;

    // 0x180ee9049: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t736;
    *(uint8_t*)0x7fff001fefbe = t737;
    *(uint8_t*)0x7fff001fefbd = t738;
    *(uint8_t*)0x7fff001fefbc = t739;
    *(uint8_t*)0x7fff001fefbb = t740;
    *(uint8_t*)0x7fff001fefba = t741;
    *(uint8_t*)0x7fff001fefb9 = t742;
    *(uint64_t*)0x7fff001fefb8 = v7008;

    // 0x180ee906d: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t743;
    *(uint8_t*)0x7fff001fefde = t744;
    *(uint8_t*)0x7fff001fefdd = t745;
    *(uint8_t*)0x7fff001fefdc = t746;
    *(uint8_t*)0x7fff001fefdb = t747;
    *(uint8_t*)0x7fff001fefda = t748;
    *(uint8_t*)0x7fff001fefd9 = t749;
    *(uint64_t*)0x7fff001fefd8 = v7053;

    // 0x1803cb979: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xb9;
    *(uint64_t*)0x7fff001fee38 = 0x1803cb97e;

    // 0x1803cb986: call 0x1800fd20c
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xb9;
    *(uint64_t*)0x7fff001feff8 = 0x1803cb98b;

    // 0x1800fd20c: push r15
    *(uint8_t*)0x7fff001feff7 = t750;
    *(uint8_t*)0x7fff001feff6 = t751;
    *(uint8_t*)0x7fff001feff5 = t752;
    *(uint8_t*)0x7fff001feff4 = t753;
    *(uint8_t*)0x7fff001feff3 = t754;
    *(uint8_t*)0x7fff001feff2 = t755;
    *(uint8_t*)0x7fff001feff1 = t756;
    *(uint64_t*)0x7fff001feff0 = v7186;

    // 0x1800fd20e: push r14
    *(uint8_t*)0x7fff001fefef = t757;
    *(uint8_t*)0x7fff001fefee = t758;
    *(uint8_t*)0x7fff001fefed = t759;
    *(uint8_t*)0x7fff001fefec = t760;
    *(uint8_t*)0x7fff001fefeb = t761;
    *(uint8_t*)0x7fff001fefea = t762;
    *(uint8_t*)0x7fff001fefe9 = t763;
    *(uint64_t*)0x7fff001fefe8 = v7190;

    // 0x1800fd210: push r13
    *(uint8_t*)0x7fff001fefe7 = t764;
    *(uint8_t*)0x7fff001fefe6 = t765;
    *(uint8_t*)0x7fff001fefe5 = t766;
    *(uint8_t*)0x7fff001fefe4 = t767;
    *(uint8_t*)0x7fff001fefe3 = t768;
    *(uint8_t*)0x7fff001fefe2 = t769;
    *(uint8_t*)0x7fff001fefe1 = t770;
    *(uint64_t*)0x7fff001fefe0 = v7210;

    // 0x1800fd212: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7200;

    // 0x1800fd214: push rsi
    *(uint8_t*)0x7fff001fefd7 = t771;
    *(uint8_t*)0x7fff001fefd6 = t772;
    *(uint8_t*)0x7fff001fefd5 = t773;
    *(uint8_t*)0x7fff001fefd4 = t774;
    *(uint8_t*)0x7fff001fefd3 = t775;
    *(uint8_t*)0x7fff001fefd2 = t776;
    *(uint8_t*)0x7fff001fefd1 = t777;
    *(uint64_t*)0x7fff001fefd0 = v7206;

    // 0x1800fd215: push rdi
    *(uint8_t*)0x7fff001fefcf = t778;
    *(uint8_t*)0x7fff001fefce = t779;
    *(uint8_t*)0x7fff001fefcd = t780;
    *(uint8_t*)0x7fff001fefcc = t781;
    *(uint8_t*)0x7fff001fefcb = t782;
    *(uint8_t*)0x7fff001fefca = t783;
    *(uint8_t*)0x7fff001fefc9 = t784;
    *(uint64_t*)0x7fff001fefc8 = v7164;

    // 0x1800fd216: push rbp
    *(uint8_t*)0x7fff001fefc7 = t785;
    *(uint8_t*)0x7fff001fefc6 = t786;
    *(uint8_t*)0x7fff001fefc5 = t787;
    *(uint8_t*)0x7fff001fefc4 = t788;
    *(uint8_t*)0x7fff001fefc3 = t789;
    *(uint8_t*)0x7fff001fefc2 = t790;
    *(uint8_t*)0x7fff001fefc1 = t791;
    *(uint64_t*)0x7fff001fefc0 = v7220;

    // 0x1800fd217: push rbx
    *(uint8_t*)0x7fff001fefbf = t792;
    *(uint8_t*)0x7fff001fefbe = t793;
    *(uint8_t*)0x7fff001fefbd = t794;
    *(uint8_t*)0x7fff001fefbc = t795;
    *(uint8_t*)0x7fff001fefbb = t796;
    *(uint8_t*)0x7fff001fefba = t797;
    *(uint8_t*)0x7fff001fefb9 = t798;
    *(uint64_t*)0x7fff001fefb8 = v7198;

    // 0x1800fd2a9: call r8
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x80;
    *(uint8_t*)0x7fff001fef7a = 0xf;
    *(uint8_t*)0x7fff001fef79 = 0xd2;
    *(uint64_t*)0x7fff001fef78 = 0x1800fd2ac;

    // 0x4479e4c53d698e92: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t799;
    *(uint8_t*)0x4da020c25b6e0c79 = t799;

    // 0x4479e4c53d698e94: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t800;
    *(uint8_t*)0x4da020c25b6e0c79 = t800;

    // 0x4479e4c53d698e96: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t801;
    *(uint8_t*)0x4da020c25b6e0c79 = t801;

    // 0x4479e4c53d698e98: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t802;
    *(uint8_t*)0x4da020c25b6e0c79 = t802;

    // 0x4479e4c53d698e9a: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t803;
    *(uint8_t*)0x4da020c25b6e0c79 = t803;

    // 0x4479e4c53d698e9c: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t804;
    *(uint8_t*)0x4da020c25b6e0c79 = t804;

    // 0x4479e4c53d698e9e: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t805;
    *(uint8_t*)0x4da020c25b6e0c79 = t805;

    // 0x4479e4c53d698ea0: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t806;
    *(uint8_t*)0x4da020c25b6e0c79 = t806;

    // 0x4479e4c53d698ea2: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t807;
    *(uint8_t*)0x4da020c25b6e0c79 = t807;

    // 0x4479e4c53d698ea4: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t808;
    *(uint8_t*)0x4da020c25b6e0c79 = t808;

    // 0x4479e4c53d698ea6: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t809;
    *(uint8_t*)0x4da020c25b6e0c79 = t809;

    // 0x4479e4c53d698ea8: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t810;
    *(uint8_t*)0x4da020c25b6e0c79 = t810;

    // 0x4479e4c53d698eaa: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t811;
    *(uint8_t*)0x4da020c25b6e0c79 = t811;

    // 0x4479e4c53d698eac: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t812;
    *(uint8_t*)0x4da020c25b6e0c79 = t812;

    // 0x4479e4c53d698eae: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t813;
    *(uint8_t*)0x4da020c25b6e0c79 = t813;

    // 0x4479e4c53d698eb0: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t814;
    *(uint8_t*)0x4da020c25b6e0c79 = t814;

    // 0x4479e4c53d698eb2: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t815;
    *(uint8_t*)0x4da020c25b6e0c79 = t815;

    // 0x4479e4c53d698eb4: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t816;
    *(uint8_t*)0x4da020c25b6e0c79 = t816;

    // 0x4479e4c53d698eb6: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t817;
    *(uint8_t*)0x4da020c25b6e0c79 = t817;

    // 0x4479e4c53d698eb8: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t818;
    *(uint8_t*)0x4da020c25b6e0c79 = t818;

    // 0x4479e4c53d698eba: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t819;
    *(uint8_t*)0x4da020c25b6e0c79 = t819;

    // 0x4479e4c53d698ebc: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t820;
    *(uint8_t*)0x4da020c25b6e0c79 = t820;

    // 0x4479e4c53d698ebe: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t821;
    *(uint8_t*)0x4da020c25b6e0c79 = t821;

    // 0x4479e4c53d698ec0: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t822;
    *(uint8_t*)0x4da020c25b6e0c79 = t822;

    // 0x4479e4c53d698ec2: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t823;
    *(uint8_t*)0x4da020c25b6e0c79 = t823;

    // 0x4479e4c53d698ec4: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t824;
    *(uint8_t*)0x4da020c25b6e0c79 = t824;

    // 0x4479e4c53d698ec6: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t825;
    *(uint8_t*)0x4da020c25b6e0c79 = t825;

    // 0x4479e4c53d698ec8: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t826;
    *(uint8_t*)0x4da020c25b6e0c79 = t826;

    // 0x4479e4c53d698eca: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t827;
    *(uint8_t*)0x4da020c25b6e0c79 = t827;

    // 0x4479e4c53d698ecc: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t828;
    *(uint8_t*)0x4da020c25b6e0c79 = t828;

    // 0x4479e4c53d698ece: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t829;
    *(uint8_t*)0x4da020c25b6e0c79 = t829;

    // 0x4479e4c53d698ed0: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t830;
    *(uint8_t*)0x4da020c25b6e0c79 = t830;

    // 0x4479e4c53d698ed2: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t831;
    *(uint8_t*)0x4da020c25b6e0c79 = t831;

    // 0x4479e4c53d698ed4: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t832;
    *(uint8_t*)0x4da020c25b6e0c79 = t832;

    // 0x4479e4c53d698ed6: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t833;
    *(uint8_t*)0x4da020c25b6e0c79 = t833;

    // 0x4479e4c53d698ed8: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t834;
    *(uint8_t*)0x4da020c25b6e0c79 = t834;

    // 0x4479e4c53d698eda: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t835;
    *(uint8_t*)0x4da020c25b6e0c79 = t835;

    // 0x4479e4c53d698edc: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t836;
    *(uint8_t*)0x4da020c25b6e0c79 = t836;

    // 0x4479e4c53d698ede: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t837;
    *(uint8_t*)0x4da020c25b6e0c79 = t837;

    // 0x4479e4c53d698ee0: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t838;
    *(uint8_t*)0x4da020c25b6e0c79 = t838;

    // 0x4479e4c53d698ee2: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t839;
    *(uint8_t*)0x4da020c25b6e0c79 = t839;

    // 0x4479e4c53d698ee4: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t840;
    *(uint8_t*)0x4da020c25b6e0c79 = t840;

    // 0x4479e4c53d698ee6: add byte ptr [rax], al
    *(uint8_t*)0x4da020c25b6e0c79 = t841;
    *(uint8_t*)0x4da020c25b6e0c79 = t841;
```
