# Devirtualized pseudocode — chain driver_14041858f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041858f` |
| seed | `0x48fe2a6f341f8809` |
| insns_emulated | `3564` |
| expected_insns | `851` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xacb141101a6bce0c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 863 |
| raw mem_writes | 6303 |
| stmts after lifting | 2074 |
| constant-only writes before fold | 1037 |
| constant-only writes after fold  | 1037 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 523 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0xb8bf5c6d055c350d
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0xacb141101a6bce0e
```

## CSE common sub-expressions

```
    t1 = (v3762 + v3743)
    t2 = (v3923 ^ v3921)
    t3 = (v3927 * v3921)
    t4 = (v3938 >> 0x3c)
    t5 = (v3947 >> 0x20)
    t6 = (v3949 >> (zext<64>(extract<7:0>(v3940)) & 0x3f))
    t7 = (v3956 ^ v3934)
    t8 = (v3972 ^ v3970)
    t9 = (v3974 * v3970)
   t10 = (v3985 >> 0x3c)
   t11 = (v3994 >> 0x20)
   t12 = (v3996 >> (zext<64>(extract<7:0>(v3987)) & 0x3f))
   t13 = (v3963 * v3921)
   t14 = (v4003 ^ v3981)
   t15 = (v4014 * v3970)
   t16 = (v4010 ^ v4021)
   t17 = (v4034 ^ v4032)
   t18 = (v4036 * v4032)
   t19 = (v4047 >> 0x3c)
   t20 = (v4056 >> 0x20)
   t21 = (v4058 >> (zext<64>(extract<7:0>(v4049)) & 0x3f))
   t22 = (v4072 ^ v4025)
   t23 = (v4065 ^ v4043)
   t24 = (v4081 * v4032)
   t25 = (v4088 ^ v4021)
   t26 = (v4099 ^ v4092)
   t27 = (v4101 | v4074)
   t28 = (v4117 ^ v4115)
   t29 = (v4130 * v4115)
   t30 = (v4141 >> 0x3c)
   t31 = (v4150 >> 0x20)
   t32 = (v4152 >> (zext<64>(extract<7:0>(v4143)) & 0x3f))
   t33 = (v4159 ^ v4137)
   t34 = (v4166 * v4115)
   t35 = (v4173 ^ v4021)
   t36 = (v4184 ^ v4177)
   t37 = (v4186 | v4108)
   t38 = concat(0x0, ((v4236 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v4369)
   t40 = (v4392 ^ v4390)
   t41 = (v4394 * v4390)
   t42 = (v4405 >> 0x3c)
   t43 = (v4414 >> 0x20)
   t44 = (v4416 >> (zext<64>(extract<7:0>(v4407)) & 0x3f))
   t45 = (v4423 ^ v4401)
   t46 = (v4430 * v4390)
   t47 = (v4437 ^ v4021)
   t48 = (v4467 - v4459)
   t49 = (v4477 + v4469)
   t50 = (v4479 * v4377)
   t51 = (v4527 + v4459)
   t52 = (v4719 - v4531)
   t53 = (v4923 - v4531)
   t54 = (v4930 - v4742)
   t55 = (v4948 ^ v4946)
   t56 = (v4950 * v4946)
   t57 = (v4961 >> 0x3c)
   t58 = (v4970 >> 0x20)
   t59 = (v4972 >> (zext<64>(extract<7:0>(v4963)) & 0x3f))
   t60 = (v4986 + v4938)
   t61 = (v4979 ^ v4957)
   t62 = (v4996 * v4946)
   t63 = (v5009 ^ v5007)
   t64 = (v5011 * v5007)
   t65 = (v5022 >> 0x3c)
   t66 = (v5031 >> 0x20)
   t67 = (v5033 >> (zext<64>(extract<7:0>(v5024)) & 0x3f))
   t68 = (v5040 ^ v5018)
   t69 = (v5047 * v5007)
   t70 = (v5054 ^ v5003)
   t71 = (v5065 ^ v5058)
   t72 = (v5076 ^ v5074)
   t73 = (v5078 * v5074)
   t74 = (v5089 >> 0x3c)
   t75 = (v5098 >> 0x20)
   t76 = (v5100 >> (zext<64>(extract<7:0>(v5091)) & 0x3f))
   t77 = (v5107 ^ v5085)
   t78 = (v5114 * v5074)
   t79 = (v5121 ^ v5003)
   t80 = (v5132 ^ v5125)
   t81 = (v5156 + v4531)
   t82 = (v5166 - v5158)
   t83 = (v5134 | v5067)
   t84 = concat(0xb6a0f6, ((v5198 == 1) ? 0x1 : 0x0))
   t85 = (v5204 ^ v5202)
   t86 = (v5206 * v5202)
   t87 = (v5217 >> 0x3c)
   t88 = (v5226 >> 0x20)
   t89 = (v5228 >> (zext<64>(extract<7:0>(v5219)) & 0x3f))
   t90 = (v5235 ^ v5213)
   t91 = (v5249 * v5202)
   t92 = (v5256 ^ v5003)
   t93 = concat(0x0, ((v5282 == 1) ? 0x1 : 0x0))
   t94 = (v4327 ^ v5286)
   t95 = (v5288 * v5286)
   t96 = (v5299 >> 0x3c)
   t97 = (v5308 >> 0x20)
   t98 = (v5310 >> (zext<64>(extract<7:0>(v5301)) & 0x3f))
   t99 = (v5317 ^ v5295)
  t100 = (v5333 * v5286)
  t101 = (v5340 ^ v5003)
  t102 = (v5344 - v4531)
  t103 = (v5351 - v4742)
  t104 = (v5383 + v5375)
  t105 = (v5158 + v4249)
  t106 = (v5409 + v5401)
  t107 = (v5475 | v5477)
  t108 = concat(extract<63:8>(v5423), 0x0)
  t109 = concat(extract<63:8>(v5423), 0x7c)
  t110 = zext<?>(v5511)
  t111 = zext<?>(v5519)
  t112 = (v5529 * v5490)
  t113 = (v5542 * v5544)
  t114 = (v5615 * v5473)
  t115 = (v5552 - v5635)
  t116 = -(v5635)
  t117 = (v5651 - v5669)
  t118 = (v5643 + v5669)
  t119 = (v5733 * v5735)
  t120 = (v5737 + v5741)
  t121 = (v5743 - v5716)
  t122 = (v5763 * v5735)
  t123 = (v5765 + v5741)
  t124 = (v5769 - v5716)
  t125 = (v5777 - v5759)
  t126 = (v5785 * v5473)
  t127 = (v5797 - v5716)
  t128 = (v5799 - v5759)
  t129 = (v5807 - v5793)
  t130 = (v5735 + v5741)
  t131 = (v5823 - v5716)
  t132 = (v5831 - v5759)
  t133 = (v5839 - v5793)
  t134 = (v5759 + v5855)
  t135 = (v5863 + v5793)
  t136 = (v5847 - v5879)
  t137 = (v5871 + v5879)
  t138 = (v5927 * v5479)
  t139 = (v5947 - v5935)
  t140 = (v5935 + v5855)
  t141 = (v5963 + v5980)
  t142 = concat(extract<63:8>(v5479), 0x1)
  t143 = concat(extract<63:8>(v5479), 0x7d)
  t144 = concat(0x1a1b4f23f40ea6, ((v4236 == 0) ? 0x1 : 0x0))
  t145 = concat(0x1a1b4f23f40ea6, (((v4236 == 0) ? 0x1 : 0x0) & 0x7c))
  t146 = zext<?>(v6061)
  t147 = (v6062 | v5973)
  t148 = (v6071 * v6064)
  t149 = (v6077 + v6073)
  t150 = zext<?>(v6150)
  t151 = zext<?>(v6153)
  t152 = zext<?>(v6161)
  t153 = zext<?>(v6172)
  t154 = zext<?>(v6177)
  t155 = zext<?>(v6185)
  t156 = zext<?>(v6194)
  t157 = zext<?>(v6197)
  t158 = zext<?>(v6206)
  t159 = (v6214 >> 0x16)
  t160 = (v6223 >> 0x15)
  t161 = zext<?>(v6234)
  t162 = concat(0x0, ((v6251 == 1) ? 0x1 : 0x0))
  t163 = concat(0x0, (((~(v6268) & ~(v6272)) == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v6293)
  t165 = zext<?>(v6304)
  t166 = zext<?>(v6309)
  t167 = zext<?>(v6317)
  t168 = zext<?>(v6326)
  t169 = zext<?>(v6335)
  t170 = (v6327 << 0x16)
  t171 = (v6207 | v6343)
  t172 = (v6225 >> 0x2c)
  t173 = (v6357 >> 0x2b)
  t174 = zext<?>(v6373)
  t175 = concat(0x0, ((v6390 == 1) ? 0x1 : 0x0))
  t176 = concat(0x0, ((v6410 == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v6414)
  t178 = zext<?>(v6422)
  t179 = concat(0x0, (((~(v6439) & ~(v6443)) == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v6547)
  t181 = zext<?>(v6556)
  t182 = concat(0x0, ((v6577 == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v6581)
  t184 = zext<?>(v6589)
  t185 = zext<?>(v6597)
  t186 = zext<?>(v6605)
  t187 = zext<?>(v6614)
  t188 = (v6623 & v6350)
  t189 = zext<?>(v6632)
  t190 = (v6633 << 0x2c)
  t191 = (v6625 - v6648)
  t192 = (v6650 + v6641)
  t193 = (v6668 + v6648)
  t194 = (v6680 * v6682)
  t195 = (v6684 - v6672)
  t196 = (v6688 * v6696)
  t197 = (v6702 - v6672)
  t198 = (v6704 - v6698)
  t199 = (v6682 - v6672)
  t200 = (v6726 - v6698)
  t201 = (v6734 - v6722)
  t202 = (v6698 + v6672)
  t203 = (v6754 + v6722)
  t204 = (v6791 - v6789)
  t205 = (v6801 + v6793)
  t206 = (v6803 * v6696)
  t207 = (v6811 + v6789)
  t208 = (v6823 - v6815)
  t209 = (v6815 + v4249)
  t210 = (v6841 + v6833)
  t211 = (v6914 * v6696)
  t212 = (v6904 - v6922)
  t213 = (v6934 + v6926)
  t214 = (v6926 - v6944)
  t215 = (v6956 + v6948)
  t216 = (v6978 + v6970)
  t217 = (v7000 + v6992)
  t218 = (v7022 + v6922)
  t219 = (v7030 + v6944)
  t220 = (v7070 + v7062)
  t221 = (v7072 + v6447)
  t222 = (v7144 << 0x2)
  t223 = (v7300 | v7114)
  t224 = (v7316 * v7314)
  t225 = (v7322 >> 0x20)
  t226 = (v7331 >> 0x3c)
  t227 = (v7324 >> (zext<64>(extract<7:0>(v7333)) & 0x3f))
  t228 = (v7340 ^ v7318)
  t229 = (v7347 * v7314)
  t230 = (v7354 ^ v7307)
  t231 = zext<?>(v7367)
  t232 = zext<?>(v7382)
  t233 = zext<?>(v7394)
  t234 = zext<?>(v7409)
  t235 = zext<?>(v7453)
  t236 = (v7469 * v7358)
  t237 = (v7307 ^ v7475)
  t238 = (v7477 ^ v7471)
  t239 = (v7491 * v7358)
  t240 = (v7497 - v7493)
  t241 = extract<63:56>(v2048)
  t242 = extract<55:48>(v2048)
  t243 = extract<47:40>(v2048)
  t244 = extract<39:32>(v2048)
  t245 = extract<31:24>(v2048)
  t246 = extract<23:16>(v2048)
  t247 = extract<15:8>(v2048)
  t248 = extract<63:56>(v2050)
  t249 = extract<55:48>(v2050)
  t250 = extract<47:40>(v2050)
  t251 = extract<39:32>(v2050)
  t252 = extract<31:24>(v2050)
  t253 = extract<23:16>(v2050)
  t254 = extract<15:8>(v2050)
  t255 = extract<63:56>(v2054)
  t256 = extract<55:48>(v2054)
  t257 = extract<47:40>(v2054)
  t258 = extract<39:32>(v2054)
  t259 = extract<31:24>(v2054)
  t260 = extract<23:16>(v2054)
  t261 = extract<15:8>(v2054)
  t262 = extract<63:56>(v2058)
  t263 = extract<55:48>(v2058)
  t264 = extract<47:40>(v2058)
  t265 = extract<39:32>(v2058)
  t266 = extract<31:24>(v2058)
  t267 = extract<23:16>(v2058)
  t268 = extract<15:8>(v2058)
  t269 = extract<63:56>(v2056)
  t270 = extract<55:48>(v2056)
  t271 = extract<47:40>(v2056)
  t272 = extract<39:32>(v2056)
  t273 = extract<31:24>(v2056)
  t274 = extract<23:16>(v2056)
  t275 = extract<15:8>(v2056)
  t276 = extract<63:56>(v2051)
  t277 = extract<55:48>(v2051)
  t278 = extract<47:40>(v2051)
  t279 = extract<39:32>(v2051)
  t280 = extract<31:24>(v2051)
  t281 = extract<23:16>(v2051)
  t282 = extract<15:8>(v2051)
  t283 = extract<63:56>(v2053)
  t284 = extract<55:48>(v2053)
  t285 = extract<47:40>(v2053)
  t286 = extract<39:32>(v2053)
  t287 = extract<31:24>(v2053)
  t288 = extract<23:16>(v2053)
  t289 = extract<15:8>(v2053)
  t290 = extract<63:56>(v2055)
  t291 = extract<55:48>(v2055)
  t292 = extract<47:40>(v2055)
  t293 = extract<39:32>(v2055)
  t294 = extract<31:24>(v2055)
  t295 = extract<23:16>(v2055)
  t296 = extract<15:8>(v2055)
  t297 = extract<63:56>(v2057)
  t298 = extract<55:48>(v2057)
  t299 = extract<47:40>(v2057)
  t300 = extract<39:32>(v2057)
  t301 = extract<31:24>(v2057)
  t302 = extract<23:16>(v2057)
  t303 = extract<15:8>(v2057)
  t304 = extract<63:56>(v2403)
  t305 = extract<55:48>(v2403)
  t306 = extract<47:40>(v2403)
  t307 = extract<39:32>(v2403)
  t308 = extract<31:24>(v2403)
  t309 = extract<23:16>(v2403)
  t310 = extract<15:8>(v2403)
  t311 = extract<63:56>(v2059)
  t312 = extract<55:48>(v2059)
  t313 = extract<47:40>(v2059)
  t314 = extract<39:32>(v2059)
  t315 = extract<31:24>(v2059)
  t316 = extract<23:16>(v2059)
  t317 = extract<15:8>(v2059)
  t318 = extract<63:56>(v2049)
  t319 = extract<55:48>(v2049)
  t320 = extract<47:40>(v2049)
  t321 = extract<39:32>(v2049)
  t322 = extract<31:24>(v2049)
  t323 = extract<23:16>(v2049)
  t324 = extract<15:8>(v2049)
  t325 = extract<63:56>(v3764)
  t326 = extract<55:48>(v3764)
  t327 = extract<47:40>(v3764)
  t328 = extract<39:32>(v3764)
  t329 = extract<31:24>(v3764)
  t330 = extract<23:16>(v3764)
  t331 = extract<15:8>(v3764)
  t332 = extract<63:56>(v3925)
  t333 = extract<55:48>(v3925)
  t334 = extract<47:40>(v3925)
  t335 = extract<39:32>(v3925)
  t336 = extract<31:24>(v3925)
  t337 = extract<23:16>(v3925)
  t338 = extract<15:8>(v3925)
  t339 = extract<63:56>(v4262)
  t340 = extract<55:48>(v4262)
  t341 = extract<47:40>(v4262)
  t342 = extract<39:32>(v4262)
  t343 = extract<31:24>(v4262)
  t344 = extract<23:16>(v4262)
  t345 = extract<15:8>(v4262)
  t346 = extract<63:56>(v4275)
  t347 = extract<55:48>(v4275)
  t348 = extract<47:40>(v4275)
  t349 = extract<39:32>(v4275)
  t350 = extract<31:24>(v4275)
  t351 = extract<23:16>(v4275)
  t352 = extract<15:8>(v4275)
  t353 = extract<63:56>(v4301)
  t354 = extract<55:48>(v4301)
  t355 = extract<47:40>(v4301)
  t356 = extract<39:32>(v4301)
  t357 = extract<31:24>(v4301)
  t358 = extract<23:16>(v4301)
  t359 = extract<15:8>(v4301)
  t360 = extract<63:56>(v4314)
  t361 = extract<55:48>(v4314)
  t362 = extract<47:40>(v4314)
  t363 = extract<39:32>(v4314)
  t364 = extract<31:24>(v4314)
  t365 = extract<23:16>(v4314)
  t366 = extract<15:8>(v4314)
  t367 = extract<63:56>(v4329)
  t368 = extract<55:48>(v4329)
  t369 = extract<47:40>(v4329)
  t370 = extract<39:32>(v4329)
  t371 = extract<31:24>(v4329)
  t372 = extract<23:16>(v4329)
  t373 = extract<15:8>(v4329)
  t374 = ((v4236 == 0) ? 0x1 : 0x0)
  t375 = (extract<31:0>(v4363) & 0x1)
  t376 = extract<63:56>(v4370)
  t377 = extract<55:48>(v4370)
  t378 = extract<47:40>(v4370)
  t379 = extract<39:32>(v4370)
  t380 = extract<31:24>(v4369)
  t381 = extract<23:16>(v4369)
  t382 = extract<15:8>(v4369)
  t383 = extract<63:56>(v4441)
  t384 = extract<55:48>(v4441)
  t385 = extract<47:40>(v4441)
  t386 = extract<39:32>(v4441)
  t387 = extract<31:24>(v4441)
  t388 = extract<23:16>(v4441)
  t389 = extract<15:8>(v4441)
  t390 = (v5260 - v5267)
  t391 = extract<63:56>(v5423)
  t392 = extract<55:48>(v5423)
  t393 = extract<47:40>(v5423)
  t394 = extract<39:32>(v5423)
  t395 = extract<31:24>(v5423)
  t396 = extract<23:16>(v5423)
  t397 = extract<15:8>(v5423)
  t398 = (0x7c & extract<31:0>(v5479))
  t399 = (v5511 & 0x1)
  t400 = extract<63:56>(v5566)
  t401 = extract<55:48>(v5566)
  t402 = extract<47:40>(v5566)
  t403 = extract<39:32>(v5566)
  t404 = extract<31:24>(v5566)
  t405 = extract<23:16>(v5566)
  t406 = extract<15:8>(v5566)
  t407 = (((v4236 == 0) ? 0x1 : 0x0) & 0x7c)
  t408 = zext<?>(v6060)
  t409 = extract<63:56>(v6120)
  t410 = extract<55:48>(v6120)
  t411 = extract<47:40>(v6120)
  t412 = extract<39:32>(v6120)
  t413 = extract<31:24>(v6120)
  t414 = extract<23:16>(v6120)
  t415 = extract<15:8>(v6120)
  t416 = extract<63:56>(v6135)
  t417 = extract<55:48>(v6135)
  t418 = extract<47:40>(v6135)
  t419 = extract<39:32>(v6135)
  t420 = extract<31:24>(v6135)
  t421 = extract<23:16>(v6135)
  t422 = extract<15:8>(v6135)
  t423 = extract<31:0>(v6118)
  t424 = (v6150 & 0x14fdc2)
  t425 = (v6153 + v6153)
  t426 = extract<31:0>((v6118 + v6170))
  t427 = (v6172 & 0x3fffff)
  t428 = -(v6161)
  t429 = extract<31:0>((v6118 + v6186))
  t430 = (v6194 + 0x34fdc2)
  t431 = (v6197 & 0x3fffff)
  t432 = (extract<31:0>(v6227) & 0x1e2913)
  t433 = (v6177 - 0x34fdc2)
  t434 = (v6206 - v6177)
  t435 = (extract<31:0>(v6216) + extract<31:0>(v6257))
  t436 = extract<31:0>((v6294 + v6302))
  t437 = (v6304 & 0x3fffff)
  t438 = (v6304 - v6234)
  t439 = (v6317 - extract<31:0>(v6274))
  t440 = (0x3fffff & v6326)
  t441 = (extract<31:0>(v6366) & 0xc542a)
  t442 = (v6309 - 0xf1489)
  t443 = (v6293 & 0x3fffff)
  t444 = (extract<31:0>(v6412) & extract<31:0>(v6257))
  t445 = (v6414 | extract<31:0>(v6396))
  t446 = (v6335 - v6309)
  t447 = extract<63:56>(v6447)
  t448 = extract<55:48>(v6447)
  t449 = extract<47:40>(v6447)
  t450 = extract<39:32>(v6447)
  t451 = extract<31:24>(v6447)
  t452 = extract<23:16>(v6447)
  t453 = extract<15:8>(v6447)
  t454 = extract<63:56>(v5706)
  t455 = extract<55:48>(v5706)
  t456 = extract<47:40>(v5706)
  t457 = extract<39:32>(v5706)
  t458 = extract<31:24>(v5706)
  t459 = extract<23:16>(v5706)
  t460 = extract<15:8>(v5706)
  t461 = extract<63:56>(v5903)
  t462 = extract<55:48>(v5903)
  t463 = extract<47:40>(v5903)
  t464 = extract<39:32>(v5903)
  t465 = extract<31:24>(v5903)
  t466 = extract<23:16>(v5903)
  t467 = extract<15:8>(v5903)
  t468 = extract<63:56>(v5984)
  t469 = extract<55:48>(v5984)
  t470 = extract<47:40>(v5984)
  t471 = extract<39:32>(v5984)
  t472 = extract<31:24>(v5984)
  t473 = extract<23:16>(v5984)
  t474 = extract<15:8>(v5984)
  t475 = extract<63:56>(v6493)
  t476 = extract<55:48>(v6493)
  t477 = extract<47:40>(v6493)
  t478 = extract<39:32>(v6493)
  t479 = extract<31:24>(v6493)
  t480 = extract<23:16>(v6493)
  t481 = extract<15:8>(v6493)
  t482 = extract<63:56>(v6506)
  t483 = extract<55:48>(v6506)
  t484 = extract<47:40>(v6506)
  t485 = extract<39:32>(v6506)
  t486 = extract<31:24>(v6506)
  t487 = extract<23:16>(v6506)
  t488 = extract<15:8>(v6506)
  t489 = extract<63:56>(v6532)
  t490 = extract<55:48>(v6532)
  t491 = extract<47:40>(v6532)
  t492 = extract<39:32>(v6532)
  t493 = extract<31:24>(v6532)
  t494 = extract<23:16>(v6532)
  t495 = extract<15:8>(v6532)
  t496 = (v6234 + extract<31:0>(v6274))
  t497 = -(v6547)
  t498 = (v6556 & 0x3fffff)
  t499 = (extract<31:0>(v6579) & extract<31:0>(v6274))
  t500 = (v6581 | extract<31:0>(v6545))
  t501 = (v6589 | v6373)
  t502 = (v6422 + extract<31:0>(v6359))
  t503 = (v6605 - v6597)
  t504 = (v6614 + 0xe2a15)
  t505 = extract<63:56>(v6770)
  t506 = extract<55:48>(v6770)
  t507 = extract<47:40>(v6770)
  t508 = extract<39:32>(v6770)
  t509 = extract<31:24>(v6770)
  t510 = extract<23:16>(v6770)
  t511 = extract<15:8>(v6770)
  t512 = extract<63:56>(v6857)
  t513 = extract<55:48>(v6857)
  t514 = extract<47:40>(v6857)
  t515 = extract<39:32>(v6857)
  t516 = extract<31:24>(v6857)
  t517 = extract<23:16>(v6857)
  t518 = extract<15:8>(v6857)
  t519 = extract<63:56>(v7150)
  t520 = extract<55:48>(v7150)
  t521 = extract<47:40>(v7150)
  t522 = extract<39:32>(v7150)
  t523 = extract<31:24>(v7150)
  t524 = extract<23:16>(v7150)
  t525 = extract<15:8>(v7150)
  t526 = extract<63:56>(v7126)
  t527 = extract<55:48>(v7126)
  t528 = extract<47:40>(v7126)
  t529 = extract<39:32>(v7126)
  t530 = extract<31:24>(v7126)
  t531 = extract<23:16>(v7126)
  t532 = extract<15:8>(v7126)
  t533 = extract<63:56>(v7148)
  t534 = extract<55:48>(v7148)
  t535 = extract<47:40>(v7148)
  t536 = extract<39:32>(v7148)
  t537 = extract<31:24>(v7148)
  t538 = extract<23:16>(v7148)
  t539 = extract<15:8>(v7148)
  t540 = extract<63:56>(v7124)
  t541 = extract<55:48>(v7124)
  t542 = extract<47:40>(v7124)
  t543 = extract<39:32>(v7124)
  t544 = extract<31:24>(v7124)
  t545 = extract<23:16>(v7124)
  t546 = extract<15:8>(v7124)
  t547 = extract<63:56>(v7134)
  t548 = extract<55:48>(v7134)
  t549 = extract<47:40>(v7134)
  t550 = extract<39:32>(v7134)
  t551 = extract<31:24>(v7134)
  t552 = extract<23:16>(v7134)
  t553 = extract<15:8>(v7134)
  t554 = extract<63:56>(v7166)
  t555 = extract<55:48>(v7166)
  t556 = extract<47:40>(v7166)
  t557 = extract<39:32>(v7166)
  t558 = extract<31:24>(v7166)
  t559 = extract<23:16>(v7166)
  t560 = extract<15:8>(v7166)
  t561 = extract<63:56>(v7156)
  t562 = extract<55:48>(v7156)
  t563 = extract<47:40>(v7156)
  t564 = extract<39:32>(v7156)
  t565 = extract<31:24>(v7156)
  t566 = extract<23:16>(v7156)
  t567 = extract<15:8>(v7156)
  t568 = extract<63:56>(v7164)
  t569 = extract<55:48>(v7164)
  t570 = extract<47:40>(v7164)
  t571 = extract<39:32>(v7164)
  t572 = extract<31:24>(v7164)
  t573 = extract<23:16>(v7164)
  t574 = extract<15:8>(v7164)
  t575 = (extract<31:0>(v7358) * 0x3f7e)
  t576 = extract<15:0>(v7367)
  t577 = zext<?>(v7381)
  t578 = (v7382 - 0x9f12)
  t579 = (extract<31:0>(v7358) * 0xffffeb8d)
  t580 = extract<15:0>(v7394)
  t581 = zext<?>(v7408)
  t582 = (v7409 - 0xe37d)
  t583 = zext<?>(v7452)
  t584 = (v7453 - 0xe37d)
  t585 = extract<7:0>(v7493)
  t586 = (0x2 * extract<7:0>(v7493))
  t587 = (0x3 * extract<7:0>(v7493))
  t588 = (0x4 * extract<7:0>(v7493))
  t589 = (0x5 * extract<7:0>(v7493))
  t590 = (0x6 * extract<7:0>(v7493))
  t591 = (0x7 * extract<7:0>(v7493))
  t592 = (0x8 * extract<7:0>(v7493))
  t593 = (0x9 * extract<7:0>(v7493))
  t594 = (0xa * extract<7:0>(v7493))
  t595 = (0xb * extract<7:0>(v7493))
  t596 = (0xc * extract<7:0>(v7493))
  t597 = (0xd * extract<7:0>(v7493))
  t598 = (0xe * extract<7:0>(v7493))
  t599 = (0xf * extract<7:0>(v7493))
  t600 = (0x10 * extract<7:0>(v7493))
  t601 = (0x11 * extract<7:0>(v7493))
  t602 = (0x12 * extract<7:0>(v7493))
  t603 = (0x13 * extract<7:0>(v7493))
  t604 = (0x14 * extract<7:0>(v7493))
  t605 = (0x15 * extract<7:0>(v7493))
  t606 = (0x16 * extract<7:0>(v7493))
  t607 = (0x17 * extract<7:0>(v7493))
  t608 = (0x18 * extract<7:0>(v7493))
  t609 = (0x19 * extract<7:0>(v7493))
  t610 = (0x1a * extract<7:0>(v7493))
  t611 = (0x1b * extract<7:0>(v7493))
  t612 = (0x1c * extract<7:0>(v7493))
  t613 = (0x1d * extract<7:0>(v7493))
  t614 = (0x1e * extract<7:0>(v7493))
  t615 = (0x1f * extract<7:0>(v7493))
  t616 = (0x20 * extract<7:0>(v7493))
  t617 = (0x21 * extract<7:0>(v7493))
  t618 = (0x22 * extract<7:0>(v7493))
  t619 = (0x23 * extract<7:0>(v7493))
  t620 = (0x24 * extract<7:0>(v7493))
  t621 = (0x25 * extract<7:0>(v7493))
  t622 = (0x26 * extract<7:0>(v7493))
  t623 = (0x27 * extract<7:0>(v7493))
  t624 = (0x28 * extract<7:0>(v7493))
  t625 = (0x29 * extract<7:0>(v7493))
  t626 = (0x2a * extract<7:0>(v7493))
  t627 = (0x2b * extract<7:0>(v7493))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f59b2f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ba8831: mov rbp, rsp
    rbp = v2770;

    // 0x141ba883b: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141ba8843: mov r9, r12
    r9 = v2673;

    // 0x141ba8846: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x141ba8889: mov rdx, rax
    rdx = v2842;

    // 0x141ba889c: mov rdx, rcx
    rdx = v2862;

    // 0x141ba889f: imul rdx, rsi
    rdx = v2870;

    // 0x141ba88c8: mov r11, r8
    r11 = v2907;

    // 0x141ba88eb: imul r8, r11
    r8 = v2938;

    // 0x141ba88ef: mov r15, r11
    r15 = v2909;

    // 0x141ba8921: mov r14, r11
    r14 = v2983;

    // 0x141ba892d: add rbx, rcx
    rbx = v3023;

    // 0x141ba895a: imul r11, rsi
    r11 = v3067;

    // 0x141ba897e: imul rcx, r15
    rcx = v3106;

    // 0x141ba8982: mov rdx, rax
    rdx = v2842;

    // 0x141ba89a6: add r11, rdi
    r11 = v3169;

    // 0x141ba89d3: imul rdi, rsi
    rdi = v3213;

    // 0x141ba89f7: imul rdx, r15
    rdx = v3252;

    // 0x141ba8a19: mov r13, r10
    r13 = v2792;

    // 0x141ba8a26: add rdi, rcx
    rdi = v3326;

    // 0x141ba8a5a: imul rdx, rsi
    rdx = v3381;

    // 0x141ba8a7e: mov rcx, qword ptr [r9 + 0xc0]
    rcx = v2390;

    // 0x141ba8a9f: imul rdi, r15
    rdi = v3420;

    // 0x141ba8aad: mov rax, qword ptr [r9 + 0xf0]
    rax = v2406;

    // 0x141ba8abe: mov rdi, rax
    rdi = v3490;

    // 0x141ba8ac1: mov r15, rax
    r15 = v3490;

    // 0x141ba8ac4: xor rdi, rdx
    rdi = v3492;

    // 0x141ba8acb: mov rcx, rdi
    rcx = v3505;

    // 0x141ba8ad2: mov r14, rdi
    r14 = v3505;

    // 0x141ba8ae6: mov r10, rax
    r10 = v3490;

    // 0x141ba8ae9: xor r10, r8
    r10 = v3534;

    // 0x141ba8af0: mov rcx, r10
    rcx = v3545;

    // 0x141ba8af7: mov rax, r10
    rax = v3545;

    // 0x141ba8b19: mov r8, r15
    r8 = v3496;

    // 0x141ba8b1c: xor r8, rdi
    r8 = v3596;

    // 0x141ba8b23: mov rcx, r8
    rcx = v3607;

    // 0x141ba8b2a: mov rdx, r8
    rdx = v3607;

    // 0x141ba8b48: mov r8, r15
    r8 = v3496;

    // 0x141ba8b4f: xor r8, rdi
    r8 = v3654;

    // 0x141ba8b56: mov rcx, r8
    rcx = v3676;

    // 0x141ba8b5d: mov r10, r8
    r10 = v3676;

    // 0x141ba8b9f: mov rdx, qword ptr [r9 + 0x50]
    rdx = v2054;

    // 0x141ba8ba3: add rdx, r8
    rdx = t1;

    // 0x141ba8bd6: mov r8, r15
    r8 = v3496;

    // 0x141ba8bd9: xor r8, rdi
    r8 = v3827;

    // 0x141ba8be0: mov rcx, r8
    rcx = v3838;

    // 0x141ba8be7: mov r10, r8
    r10 = v3838;

    // 0x141ba8c12: mov r14, rax
    r14 = v3899;

    // 0x141ba8c19: mov rcx, qword ptr [r9 + 0x88]
    rcx = v2058;

    // 0x141ba8c2a: mov rax, rcx
    rax = v3919;

    // 0x141ba8c2d: mov r15, rcx
    r15 = v3919;

    // 0x141ba8c30: xor rax, rdi
    rax = t2;

    // 0x141ba8c33: imul rax, rdi
    rax = t3;

    // 0x141ba8c37: mov rcx, rax
    rcx = v3934;

    // 0x141ba8c3a: shr rcx, 0x3c
    rcx = t4;

    // 0x141ba8c3e: mov rdx, rax
    rdx = v3934;

    // 0x141ba8c41: shr rdx, 0x20
    rdx = t5;

    // 0x141ba8c45: shr rdx, cl
    rdx = t6;

    // 0x141ba8c48: xor rdx, rax
    rdx = t7;

    // 0x141ba8c55: mov r10, r15
    r10 = v3925;

    // 0x141ba8c58: xor r10, r8
    r10 = t8;

    // 0x141ba8c5b: imul r10, r8
    r10 = t9;

    // 0x141ba8c5f: mov rcx, r10
    rcx = v3981;

    // 0x141ba8c62: shr rcx, 0x3c
    rcx = t10;

    // 0x141ba8c66: mov rax, r10
    rax = v3981;

    // 0x141ba8c69: shr rax, 0x20
    rax = t11;

    // 0x141ba8c6d: shr rax, cl
    rax = t12;

    // 0x141ba8c70: imul rdx, rdi
    rdx = t13;

    // 0x141ba8c74: xor rax, r10
    rax = t14;

    // 0x141ba8c77: imul rax, r8
    rax = t15;

    // 0x141ba8c7b: xor rdx, rax
    rdx = t16;

    // 0x141ba8c88: mov r8, r15
    r8 = v3925;

    // 0x141ba8c8b: xor r8, rdi
    r8 = t17;

    // 0x141ba8c8e: imul r8, rdi
    r8 = t18;

    // 0x141ba8c92: mov rcx, r8
    rcx = v4043;

    // 0x141ba8c95: shr rcx, 0x3c
    rcx = t19;

    // 0x141ba8c99: mov r10, r8
    r10 = v4043;

    // 0x141ba8c9c: shr r10, 0x20
    r10 = t20;

    // 0x141ba8ca0: shr r10, cl
    r10 = t21;

    // 0x141ba8cad: xor rcx, rdx
    rcx = t22;

    // 0x141ba8cb0: xor r10, r8
    r10 = t23;

    // 0x141ba8cb3: imul r10, rdi
    r10 = t24;

    // 0x141ba8cb7: xor r10, rax
    r10 = t25;

    // 0x141ba8cc4: xor rdi, r10
    rdi = t26;

    // 0x141ba8cc7: or rdi, rcx
    rdi = t27;

    // 0x141ba8cd4: mov r8, r15
    r8 = v3925;

    // 0x141ba8cdb: xor r8, rdx
    r8 = t28;

    // 0x141ba8cde: imul r8, rdx
    r8 = t29;

    // 0x141ba8ce2: mov rcx, r8
    rcx = v4137;

    // 0x141ba8ce5: shr rcx, 0x3c
    rcx = t30;

    // 0x141ba8ce9: mov r10, r8
    r10 = v4137;

    // 0x141ba8cec: shr r10, 0x20
    r10 = t31;

    // 0x141ba8cf0: shr r10, cl
    r10 = t32;

    // 0x141ba8cf3: xor r10, r8
    r10 = t33;

    // 0x141ba8cf6: imul r10, rdx
    r10 = t34;

    // 0x141ba8cfa: xor r10, rax
    r10 = t35;

    // 0x141ba8d07: xor rcx, r10
    rcx = t36;

    // 0x141ba8d22: sub rdx, r13
    rdx = v4217;

    // 0x141ba8d25: imul rdx, r8
    rdx = v4219;

    // 0x141ba8d29: or rcx, rdi
    rcx = t37;

    // 0x141ba8d33: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x141ba8d3a: mov rcx, qword ptr [r9 + 8]
    rcx = v2048;

    // 0x141ba8d45: mov rcx, qword ptr [r9 + 0x30]
    rcx = v2050;

    // 0x141ba8d5b: mov rcx, qword ptr [r9 + 0xe8]
    rcx = v2051;

    // 0x141ba8d69: mov rcx, qword ptr [r9 + 0x150]
    rcx = v2403;

    // 0x141ba8d74: mov r14, qword ptr [r9 + 0x158]
    r14 = v2059;

    // 0x141ba8d7b: mov rcx, qword ptr [r9 + 0x170]
    rcx = v2049;

    // 0x141ba8db1: sete cl
    rcx = t38;

    // 0x141ba8db8: and ecx, esi
    rcx = t39;

    // 0x141ba8dba: mov r10, rcx
    r10 = v4370;

    // 0x141ba8dcb: mov rdi, r15
    rdi = v3925;

    // 0x141ba8dce: xor rdi, rsi
    rdi = t40;

    // 0x141ba8dd1: imul rdi, rsi
    rdi = t41;

    // 0x141ba8dd5: mov rcx, rdi
    rcx = v4401;

    // 0x141ba8dd8: shr rcx, 0x3c
    rcx = t42;

    // 0x141ba8ddc: mov r8, rdi
    r8 = v4401;

    // 0x141ba8ddf: shr r8, 0x20
    r8 = t43;

    // 0x141ba8de3: shr r8, cl
    r8 = t44;

    // 0x141ba8de6: xor r8, rdi
    r8 = t45;

    // 0x141ba8de9: imul r8, rsi
    r8 = t46;

    // 0x141ba8ded: xor r8, rax
    r8 = t47;

    // 0x141ba8df7: add rdx, r13
    rdx = v4227;

    // 0x141ba8dfa: mov rax, r8
    rax = v4441;

    // 0x141ba8dfd: sub rax, rdx
    rax = t48;

    // 0x141ba8e0a: add r11, rax
    r11 = t49;

    // 0x141ba8e17: mov rdi, r9
    rdi = v4359;

    // 0x141ba8e1a: xor rdi, rsi
    rdi = v4487;

    // 0x141ba8e21: mov rcx, rdi
    rcx = v4498;

    // 0x141ba8e28: mov rax, rdi
    rax = v4498;

    // 0x141ba8e32: imul r11, r10
    r11 = t50;

    // 0x141ba8e36: add r11, rdx
    r11 = t51;

    // 0x141ba8e4a: mov rsi, r9
    rsi = v4359;

    // 0x141ba8e4d: xor rsi, rdx
    rsi = v4550;

    // 0x141ba8e54: mov rcx, rsi
    rcx = v4561;

    // 0x141ba8e5b: mov rdi, rsi
    rdi = v4561;

    // 0x141ba8e62: shr rdi, cl
    rdi = v4576;

    // 0x141ba8e79: mov rsi, r9
    rsi = v4359;

    // 0x141ba8e7c: xor rsi, rdx
    rsi = v4608;

    // 0x141ba8e83: mov rcx, rsi
    rcx = v4619;

    // 0x141ba8e8a: mov rbx, rsi
    rbx = v4619;

    // 0x141ba8ecb: mov r8, qword ptr [rbp - 0x10]
    r8 = v2950;

    // 0x141ba8edc: sub r13, r11
    r13 = t52;

    // 0x141ba8ee6: imul r13, rsi
    r13 = v4721;

    // 0x141ba8f02: mov rdi, r9
    rdi = v4359;

    // 0x141ba8f05: xor rdi, rdx
    rdi = v4755;

    // 0x141ba8f0c: mov rcx, rdi
    rcx = v4777;

    // 0x141ba8f13: mov rbx, rdi
    rbx = v4777;

    // 0x141ba8f3c: mov r8, rdx
    r8 = v4848;

    // 0x141ba8f49: mov rbx, r9
    rbx = v4359;

    // 0x141ba8f4c: xor rbx, rdi
    rbx = v4852;

    // 0x141ba8f53: mov rcx, rbx
    rcx = v4863;

    // 0x141ba8f5a: mov rdx, rbx
    rdx = v4863;

    // 0x141ba8f79: sub rdx, r11
    rdx = t53;

    // 0x141ba8f7c: sub rdx, r13
    rdx = t54;

    // 0x141ba8f89: mov rbx, r14
    rbx = v4327;

    // 0x141ba8f8c: xor rbx, rsi
    rbx = t55;

    // 0x141ba8f8f: imul rbx, rsi
    rbx = t56;

    // 0x141ba8f93: mov rcx, rbx
    rcx = v4957;

    // 0x141ba8f96: shr rcx, 0x3c
    rcx = t57;

    // 0x141ba8f9a: mov rax, rbx
    rax = v4957;

    // 0x141ba8f9d: shr rax, 0x20
    rax = t58;

    // 0x141ba8fa1: shr rax, cl
    rax = t59;

    // 0x141ba8fae: add r10, rdx
    r10 = t60;

    // 0x141ba8fb1: xor rax, rbx
    rax = t61;

    // 0x141ba8fb4: imul rax, rsi
    rax = t62;

    // 0x141ba8fc2: mov rsi, r14
    rsi = v4327;

    // 0x141ba8fc5: xor rsi, rdx
    rsi = t63;

    // 0x141ba8fc8: imul rsi, rdx
    rsi = t64;

    // 0x141ba8fcc: mov rcx, rsi
    rcx = v5018;

    // 0x141ba8fcf: shr rcx, 0x3c
    rcx = t65;

    // 0x141ba8fd3: mov r15, rsi
    r15 = v5018;

    // 0x141ba8fd6: shr r15, 0x20
    r15 = t66;

    // 0x141ba8fda: shr r15, cl
    r15 = t67;

    // 0x141ba8fdd: xor r15, rsi
    r15 = t68;

    // 0x141ba8fe0: imul r15, rdx
    r15 = t69;

    // 0x141ba8fe4: xor r15, rax
    r15 = t70;

    // 0x141ba8ff1: xor rbx, r15
    rbx = t71;

    // 0x141ba8ffe: mov rsi, r14
    rsi = v4327;

    // 0x141ba9001: xor rsi, rdx
    rsi = t72;

    // 0x141ba9004: imul rsi, rdx
    rsi = t73;

    // 0x141ba9008: mov rcx, rsi
    rcx = v5085;

    // 0x141ba900b: shr rcx, 0x3c
    rcx = t74;

    // 0x141ba900f: mov r15, rsi
    r15 = v5085;

    // 0x141ba9012: shr r15, 0x20
    r15 = t75;

    // 0x141ba9016: shr r15, cl
    r15 = t76;

    // 0x141ba9019: xor r15, rsi
    r15 = t77;

    // 0x141ba901c: imul r15, rdx
    r15 = t78;

    // 0x141ba9020: xor r15, rax
    r15 = t79;

    // 0x141ba902d: xor rcx, r15
    rcx = t80;

    // 0x141ba9037: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3005;

    // 0x141ba903e: lea rdx, [r10 + r13]
    rdx = v4742;

    // 0x141ba9042: add rdx, r11
    rdx = t81;

    // 0x141ba904f: sub rsi, rdx
    rsi = t82;

    // 0x141ba9061: or rcx, rbx
    rcx = t83;

    // 0x141ba9064: sete r15b
    r15 = t84;

    // 0x141ba9072: mov r9, r14
    r9 = v4327;

    // 0x141ba9075: xor r9, rbx
    r9 = t85;

    // 0x141ba9078: imul r9, rbx
    r9 = t86;

    // 0x141ba907c: mov rcx, r9
    rcx = v5213;

    // 0x141ba907f: shr rcx, 0x3c
    rcx = t87;

    // 0x141ba9083: mov r8, r9
    r8 = v5213;

    // 0x141ba9086: shr r8, 0x20
    r8 = t88;

    // 0x141ba908a: shr r8, cl
    r8 = t89;

    // 0x141ba9090: xor r8, r9
    r8 = t90;

    // 0x141ba9093: imul r8, rbx
    r8 = t91;

    // 0x141ba9097: xor r8, rax
    r8 = t92;

    // 0x141ba90a9: sete dil
    rdi = t93;

    // 0x141ba90b7: xor r14, r8
    r14 = t94;

    // 0x141ba90ba: imul r14, r8
    r14 = t95;

    // 0x141ba90be: mov rcx, r14
    rcx = v5295;

    // 0x141ba90c1: shr rcx, 0x3c
    rcx = t96;

    // 0x141ba90c5: mov r9, r14
    r9 = v5295;

    // 0x141ba90c8: shr r9, 0x20
    r9 = t97;

    // 0x141ba90cc: shr r9, cl
    r9 = t98;

    // 0x141ba90d5: xor r9, r14
    r9 = t99;

    // 0x141ba90d8: imul r9, r8
    r9 = t100;

    // 0x141ba90dc: xor r9, rax
    r9 = t101;

    // 0x141ba90df: sub r9, r11
    r9 = t102;

    // 0x141ba90e2: sub r9, r13
    r9 = t103;

    // 0x141ba90e5: sub r9, r10
    r9 = v5359;

    // 0x141ba90e8: sub r9, rsi
    r9 = v5367;

    // 0x141ba90f5: add rax, r9
    rax = t104;

    // 0x141ba90f8: add rdx, qword ptr [rbp - 0x68]
    rdx = t105;

    // 0x141ba90fc: add rdx, rsi
    rdx = v5393;

    // 0x141ba9109: add rcx, rdx
    rcx = t106;

    // 0x141ba9110: add rcx, rax
    rcx = v5411;

    // 0x141ba9117: mov rax, rdi
    rax = v5326;

    // 0x141ba911a: mov r15, rdi
    r15 = v5326;

    // 0x141ba9121: or rax, r12
    rax = v5176;

    // 0x141ba9124: or rax, qword ptr [rbp - 0x10]
    rax = v4894;

    // 0x141ba9128: mov rsi, rax
    rsi = v5464;

    // 0x141ba912b: mov r9, qword ptr [rbp - 0x40]
    r9 = v4370;

    // 0x141ba912f: mov rax, r9
    rax = v5473;

    // 0x141ba9132: mov r8, qword ptr [rbp - 0x50]
    r8 = v4199;

    // 0x141ba9136: or rax, r8
    rax = t107;

    // 0x141ba9139: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4301;

    // 0x141ba9140: mov r11, qword ptr [rbp - 0x90]
    r11 = v4359;

    // 0x141ba9147: sub rdx, r11
    rdx = v5486;

    // 0x141ba914a: mov cl, byte ptr [rbp - 0x28]
    rcx = t108;

    // 0x141ba9151: or cl, r12b
    rcx = t109;

    // 0x141ba9157: and ecx, eax
    rcx = t110;

    // 0x141ba9159: and ecx, 1
    rcx = t111;

    // 0x141ba915c: mov r14, rsi
    r14 = v5471;

    // 0x141ba915f: or rcx, rsi
    rcx = v5520;

    // 0x141ba9162: imul rcx, rdx
    rcx = t112;

    // 0x141ba9166: mov rdi, rcx
    rdi = v5536;

    // 0x141ba9173: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4262;

    // 0x141ba917a: imul rcx, rdx
    rcx = t113;

    // 0x141ba917e: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4344;

    // 0x141ba9185: sub rdx, r10
    rdx = v5544;

    // 0x141ba9188: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3899;

    // 0x141ba9190: add rdi, r11
    rdi = v5540;

    // 0x141ba919b: sub r11, rdi
    r11 = v5488;

    // 0x141ba91a2: add rsi, r11
    rsi = v5595;

    // 0x141ba91a5: sub rcx, rsi
    rcx = v5546;

    // 0x141ba91a8: sub rcx, r10
    rcx = v5607;

    // 0x141ba91ab: add r11, rdi
    r11 = v5585;

    // 0x141ba91ae: imul rcx, r9
    rcx = t114;

    // 0x141ba91b2: add rsi, rcx
    rsi = v5631;

    // 0x141ba91b5: add r11, rcx
    r11 = v5631;

    // 0x141ba91b8: sub rdx, rsi
    rdx = t115;

    // 0x141ba91bb: neg rsi
    rsi = t116;

    // 0x141ba91be: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4729;

    // 0x141ba91c2: imul rsi, rbx
    rsi = v5659;

    // 0x141ba91c6: sub rdx, rsi
    rdx = t117;

    // 0x141ba91c9: add r11, rsi
    r11 = t118;

    // 0x141ba91d0: mov r13, r14
    r13 = v5527;

    // 0x141ba91d7: add r11, rdx
    r11 = v5681;

    // 0x141ba9206: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4275;

    // 0x141ba920d: imul rdx, r14
    rdx = t119;

    // 0x141ba9211: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3743;

    // 0x141ba9218: add rdx, r10
    rdx = t120;

    // 0x141ba921b: sub rdx, rcx
    rdx = t121;

    // 0x141ba921e: imul rdx, r8
    rdx = v5751;

    // 0x141ba922c: imul rsi, r14
    rsi = t122;

    // 0x141ba9230: add rsi, r10
    rsi = t123;

    // 0x141ba9233: sub rsi, rcx
    rsi = t124;

    // 0x141ba9236: sub rsi, rdx
    rsi = t125;

    // 0x141ba9239: imul rsi, r9
    rsi = t126;

    // 0x141ba923d: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3764;

    // 0x141ba9244: sub r8, rcx
    r8 = t127;

    // 0x141ba9247: sub r8, rdx
    r8 = t128;

    // 0x141ba924a: sub r8, rsi
    r8 = t129;

    // 0x141ba924d: add r14, r10
    r14 = t130;

    // 0x141ba9250: sub r14, rcx
    r14 = t131;

    // 0x141ba9253: sub r14, rdx
    r14 = t132;

    // 0x141ba9256: sub r14, rsi
    r14 = t133;

    // 0x141ba925c: add rdx, rdi
    rdx = t134;

    // 0x141ba925f: add rdx, rsi
    rdx = t135;

    // 0x141ba9262: imul r8, rbx
    r8 = v5815;

    // 0x141ba9266: sub r14, r8
    r14 = t136;

    // 0x141ba9269: add rdx, r8
    rdx = t137;

    // 0x141ba9270: add rdx, r14
    rdx = v5891;

    // 0x141ba927d: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4288;

    // 0x141ba928e: imul rsi, rax
    rsi = t138;

    // 0x141ba9298: sub r10, rsi
    r10 = t139;

    // 0x141ba929b: add rsi, rdi
    rsi = t140;

    // 0x141ba929e: mov rcx, r13
    rcx = v5693;

    // 0x141ba92a1: or rcx, rbx
    rcx = v5667;

    // 0x141ba92a4: imul r10, rcx
    r10 = v5955;

    // 0x141ba92a8: add rsi, r10
    rsi = t141;

    // 0x141ba92ab: mov al, byte ptr [rbp - 0x30]
    rax = t142;

    // 0x141ba92b1: or al, r12b
    rax = t143;

    // 0x141ba92ba: or rax, r15
    rax = v6005;

    // 0x141ba92c7: imul rdi, rax
    rdi = v6019;

    // 0x141ba92de: mov dil, byte ptr [rbp - 2]
    rdi = t144;

    // 0x141ba92e2: or dil, bl
    rdi = t144;

    // 0x141ba92e5: and dil, r8b
    rdi = t145;

    // 0x141ba92e8: movzx edi, dil
    rdi = t146;

    // 0x141ba92ec: or rdi, rcx
    rdi = t147;

    // 0x141ba92f9: imul rcx, rdi
    rcx = t148;

    // 0x141ba9307: add rdi, rcx
    rdi = t149;

    // 0x141ba931d: imul rcx, rax
    rcx = v6102;

    // 0x141ba932e: mov r8, qword ptr [rbp - 0x58]
    r8 = v3925;

    // 0x141ba9332: imul r9, r8
    r9 = v6118;

    // 0x141ba933a: imul rax, qword ptr [rbp - 0x60]
    rax = v4314;

    // 0x141ba9343: mov eax, r8d
    rax = t150;

    // 0x141ba9346: and eax, 0x14fdc2
    rax = t151;

    // 0x141ba934b: add eax, eax
    rax = t152;

    // 0x141ba9352: lea edi, [r8 + rcx]
    rdi = t153;

    // 0x141ba935c: and edi, r12d
    rdi = t154;

    // 0x141ba935f: neg eax
    rax = t155;

    // 0x141ba9361: lea r10d, [r8 + rax]
    r10 = t156;

    // 0x141ba9365: add r10d, 0x34fdc2
    r10 = t157;

    // 0x141ba936c: and r10d, r12d
    r10 = t158;

    // 0x141ba936f: mov r15, r8
    r15 = v6118;

    // 0x141ba9372: shr r15, 0x16
    r15 = t159;

    // 0x141ba9376: mov r14, r8
    r14 = v6118;

    // 0x141ba9379: mov r13, r8
    r13 = v6118;

    // 0x141ba937c: shr r14, 0x15
    r14 = t160;

    // 0x141ba9380: and r14d, 0x1e2913
    r14 = t161;

    // 0x141ba938c: setb r8b
    r8 = t162;

    // 0x141ba9396: seta r9b
    r9 = t163;

    // 0x141ba93a4: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3334;

    // 0x141ba93ab: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3471;

    // 0x141ba93b6: add r15d, r8d
    r15 = t164;

    // 0x141ba93be: lea ecx, [r15 + rax]
    rcx = t165;

    // 0x141ba93c2: mov ebx, ecx
    rbx = t165;

    // 0x141ba93c4: and ebx, r12d
    rbx = t166;

    // 0x141ba93c7: sub ecx, r14d
    rcx = t167;

    // 0x141ba93ca: sub ecx, r9d
    rcx = t168;

    // 0x141ba93cd: and r12d, ecx
    r12 = t169;

    // 0x141ba93d0: shl rcx, 0x16
    rcx = t170;

    // 0x141ba93d4: or r10, rcx
    r10 = t171;

    // 0x141ba93d7: mov rdi, r13
    rdi = v6225;

    // 0x141ba93da: shr r13, 0x2c
    r13 = t172;

    // 0x141ba93de: shr rdi, 0x2b
    rdi = t173;

    // 0x141ba93e2: and edi, 0xc542a
    rdi = t174;

    // 0x141ba93ec: setb cl
    rcx = t175;

    // 0x141ba93f8: sete al
    rax = t176;

    // 0x141ba93fb: and eax, r8d
    rax = t177;

    // 0x141ba93fe: or eax, ecx
    rax = t178;

    // 0x141ba9405: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2794;

    // 0x141ba940c: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5423;

    // 0x141ba9423: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6120;

    // 0x141ba942f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5566;

    // 0x141ba943b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6087;

    // 0x141ba9447: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6135;

    // 0x141ba9453: seta cl
    rcx = t179;

    // 0x141ba9456: add r14d, r9d
    r14 = t180;

    // 0x141ba9459: neg r14d
    r14 = t181;

    // 0x141ba9465: sete dl
    rdx = t182;

    // 0x141ba9468: and edx, r9d
    rdx = t183;

    // 0x141ba946b: or edx, ecx
    rdx = t184;

    // 0x141ba946d: or edx, edi
    rdx = t185;

    // 0x141ba946f: add eax, r13d
    rax = t186;

    // 0x141ba9472: sub eax, edx
    rax = t187;

    // 0x141ba947e: and rcx, r10
    rcx = t188;

    // 0x141ba9481: add eax, 0xe2a15
    rax = t189;

    // 0x141ba9486: shl rax, 0x2c
    rax = t190;

    // 0x141ba948a: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4314;

    // 0x141ba948e: sub rcx, rdx
    rcx = t191;

    // 0x141ba9491: add rcx, rax
    rcx = t192;

    // 0x141ba9494: mov r8, qword ptr [rbp - 0x50]
    r8 = v4199;

    // 0x141ba9498: imul rcx, r8
    rcx = v6658;

    // 0x141ba949c: add rcx, rdx
    rcx = t193;

    // 0x141ba94a9: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4329;

    // 0x141ba94b0: imul rax, rsi
    rax = t194;

    // 0x141ba94b4: sub rax, rcx
    rax = t195;

    // 0x141ba94b7: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4370;

    // 0x141ba94bb: imul rax, rdi
    rax = t196;

    // 0x141ba94bf: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3925;

    // 0x141ba94c3: sub rdx, rcx
    rdx = t197;

    // 0x141ba94c6: sub rdx, rax
    rdx = t198;

    // 0x141ba94c9: mov r9, qword ptr [rbp - 0x48]
    r9 = v4729;

    // 0x141ba94cd: imul rdx, r9
    rdx = v6712;

    // 0x141ba94d1: sub rsi, rcx
    rsi = t199;

    // 0x141ba94d4: sub rsi, rax
    rsi = t200;

    // 0x141ba94d7: sub rsi, rdx
    rsi = t201;

    // 0x141ba94df: add rax, rcx
    rax = t202;

    // 0x141ba94e2: add rax, rdx
    rax = t203;

    // 0x141ba94e5: add rax, rsi
    rax = v6762;

    // 0x141ba94f0: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3783;

    // 0x141ba94f7: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4441;

    // 0x141ba94fe: sub rdx, rcx
    rdx = t204;

    // 0x141ba950b: add rax, rdx
    rax = t205;

    // 0x141ba950e: imul rax, rdi
    rax = t206;

    // 0x141ba9512: add rax, rcx
    rax = t207;

    // 0x141ba951f: sub rcx, rax
    rcx = t208;

    // 0x141ba9522: add rax, qword ptr [rbp - 0x68]
    rax = t209;

    // 0x141ba9530: add rdx, rax
    rdx = t210;

    // 0x141ba9533: mov r10, qword ptr [rbp - 0x98]
    r10 = v5176;

    // 0x141ba953e: add rdx, rcx
    rdx = v6843;

    // 0x141ba9553: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3899;

    // 0x141ba9573: add rcx, rdx
    rcx = v6890;

    // 0x141ba9576: imul rcx, r8
    rcx = v6892;

    // 0x141ba958a: imul rsi, rdi
    rsi = t211;

    // 0x141ba958e: sub rdx, rsi
    rdx = t212;

    // 0x141ba959b: add rdi, rdx
    rdi = t213;

    // 0x141ba959e: imul rdi, r9
    rdi = v6936;

    // 0x141ba95a2: sub rdx, rdi
    rdx = t214;

    // 0x141ba95af: add r8, rdx
    r8 = t215;

    // 0x141ba95b7: sub rdx, r8
    rdx = v6948;

    // 0x141ba95c4: add r9, rdx
    r9 = t216;

    // 0x141ba95cb: sub rdx, r9
    rdx = v6970;

    // 0x141ba95d8: add r10, rdx
    r10 = t217;

    // 0x141ba95e0: add rax, qword ptr [rbp - 0x110]
    rax = v3428;

    // 0x141ba95ea: add rax, rsi
    rax = t218;

    // 0x141ba95ed: add rax, rdi
    rax = t219;

    // 0x141ba95f0: add rax, r8
    rax = v7038;

    // 0x141ba95f3: add rax, r9
    rax = v7046;

    // 0x141ba95f6: add rax, r10
    rax = v7054;

    // 0x141ba9603: add rcx, rax
    rcx = t220;

    // 0x141ba9606: add rcx, rbx
    rcx = t221;

    // 0x141ba9610: pop rbp
    rbp = v2057;

    // 0x1403c9b3a: mov rsp, r12
    rsp = v6445;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5706;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5903;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5984;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6493;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6506;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6519;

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
    rbx = v6532;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6770;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140146684: mov rsi, r8
    rsi = v7120;

    // 0x140146687: mov rdi, rdx
    rdi = v7170;

    // 0x14014668a: shl r9, 2
    r9 = t222;

    // 0x14014668e: or r9, rcx
    r9 = t223;

    // 0x14014669b: mov rdx, r9
    rdx = v7307;

    // 0x14014669e: imul rdx, rax
    rdx = t224;

    // 0x1401466a2: mov r15, rdx
    r15 = v7318;

    // 0x1401466a5: shr r15, 0x20
    r15 = t225;

    // 0x1401466a9: mov rcx, rdx
    rcx = v7318;

    // 0x1401466ac: shr rcx, 0x3c
    rcx = t226;

    // 0x1401466b0: shr r15, cl
    r15 = t227;

    // 0x1401466b3: xor r15, rdx
    r15 = t228;

    // 0x1401466b6: imul r15, rax
    r15 = t229;

    // 0x1401466ba: xor r15, r9
    r15 = t230;

    // 0x1401466bd: movzx ebx, word ptr [rdi + 0x3e]
    rbx = 0x0;

    // 0x1401466c1: imul ebp, r15d, 0x3f7e
    rbp = t231;

    // 0x1401466c8: mov eax, ebp
    rax = t231;

    // 0x1401466ca: xor eax, ebx
    rax = t231;

    // 0x1401466cc: movzx eax, ax
    rax = t232;

    // 0x14014673f: imul ebp, r15d, 0xffffeb8d
    rbp = t233;

    // 0x140146746: mov eax, ebp
    rax = t233;

    // 0x140146748: xor eax, ebx
    rax = t233;

    // 0x14014674a: movzx eax, ax
    rax = t234;

    // 0x140146779: mov r12, rax
    r12 = v7421;

    // 0x14014677c: mov ecx, ebp
    rcx = t233;

    // 0x14014677e: xor ecx, eax
    rcx = t233;

    // 0x140146780: movzx eax, cx
    rax = t235;

    // 0x140146783: mov r13, rsi
    r13 = v7296;

    // 0x140146791: lea r14, [rbx + r12]
    r14 = 0x0;

    // 0x14014679f: imul rax, r15
    rax = t236;

    // 0x1401467ad: xor r9, rcx
    r9 = t237;

    // 0x1401467b0: xor r9, rax
    r9 = t238;

    // 0x1401467bd: imul rax, r15
    rax = t239;

    // 0x1401467c8: sub r10, rax
    r10 = t240;

    // 0x1401467cb: mov rcx, rsi
    rcx = v7296;

    // 0x1401467ce: mov rdx, r9
    rdx = v7484;

    // 0x1401467d1: mov r8, r14
    r8 = v7467;

    // 0x1401467d4: call r10
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t241;
    *(uint8_t*)0x7fff001fee4e = t242;
    *(uint8_t*)0x7fff001fee4d = t243;
    *(uint8_t*)0x7fff001fee4c = t244;
    *(uint8_t*)0x7fff001fee4b = t245;
    *(uint8_t*)0x7fff001fee4a = t246;
    *(uint8_t*)0x7fff001fee49 = t247;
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
    *(uint8_t*)0x7fff001fee77 = t248;
    *(uint8_t*)0x7fff001fee76 = t249;
    *(uint8_t*)0x7fff001fee75 = t250;
    *(uint8_t*)0x7fff001fee74 = t251;
    *(uint8_t*)0x7fff001fee73 = t252;
    *(uint8_t*)0x7fff001fee72 = t253;
    *(uint8_t*)0x7fff001fee71 = t254;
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
    *(uint8_t*)0x7fff001fee97 = t255;
    *(uint8_t*)0x7fff001fee96 = t256;
    *(uint8_t*)0x7fff001fee95 = t257;
    *(uint8_t*)0x7fff001fee94 = t258;
    *(uint8_t*)0x7fff001fee93 = t259;
    *(uint8_t*)0x7fff001fee92 = t260;
    *(uint8_t*)0x7fff001fee91 = t261;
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
    *(uint8_t*)0x7fff001feecf = t262;
    *(uint8_t*)0x7fff001feece = t263;
    *(uint8_t*)0x7fff001feecd = t264;
    *(uint8_t*)0x7fff001feecc = t265;
    *(uint8_t*)0x7fff001feecb = t266;
    *(uint8_t*)0x7fff001feeca = t267;
    *(uint8_t*)0x7fff001feec9 = t268;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t269;
    *(uint8_t*)0x7fff001fee26 = t270;
    *(uint8_t*)0x7fff001fee25 = t271;
    *(uint8_t*)0x7fff001fee24 = t272;
    *(uint8_t*)0x7fff001fee23 = t273;
    *(uint8_t*)0x7fff001fee22 = t274;
    *(uint8_t*)0x7fff001fee21 = t275;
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
    *(uint8_t*)0x7fff001fef2f = t276;
    *(uint8_t*)0x7fff001fef2e = t277;
    *(uint8_t*)0x7fff001fef2d = t278;
    *(uint8_t*)0x7fff001fef2c = t279;
    *(uint8_t*)0x7fff001fef2b = t280;
    *(uint8_t*)0x7fff001fef2a = t281;
    *(uint8_t*)0x7fff001fef29 = t282;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t283;
    *(uint8_t*)0x7fff001fef3e = t284;
    *(uint8_t*)0x7fff001fef3d = t285;
    *(uint8_t*)0x7fff001fef3c = t286;
    *(uint8_t*)0x7fff001fef3b = t287;
    *(uint8_t*)0x7fff001fef3a = t288;
    *(uint8_t*)0x7fff001fef39 = t289;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t290;
    *(uint8_t*)0x7fff001fef46 = t291;
    *(uint8_t*)0x7fff001fef45 = t292;
    *(uint8_t*)0x7fff001fef44 = t293;
    *(uint8_t*)0x7fff001fef43 = t294;
    *(uint8_t*)0x7fff001fef42 = t295;
    *(uint8_t*)0x7fff001fef41 = t296;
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
    *(uint8_t*)0x7fff001fef67 = t297;
    *(uint8_t*)0x7fff001fef66 = t298;
    *(uint8_t*)0x7fff001fef65 = t299;
    *(uint8_t*)0x7fff001fef64 = t300;
    *(uint8_t*)0x7fff001fef63 = t301;
    *(uint8_t*)0x7fff001fef62 = t302;
    *(uint8_t*)0x7fff001fef61 = t303;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t304;
    *(uint8_t*)0x7fff001fef96 = t305;
    *(uint8_t*)0x7fff001fef95 = t306;
    *(uint8_t*)0x7fff001fef94 = t307;
    *(uint8_t*)0x7fff001fef93 = t308;
    *(uint8_t*)0x7fff001fef92 = t309;
    *(uint8_t*)0x7fff001fef91 = t310;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t311;
    *(uint8_t*)0x7fff001fef9e = t312;
    *(uint8_t*)0x7fff001fef9d = t313;
    *(uint8_t*)0x7fff001fef9c = t314;
    *(uint8_t*)0x7fff001fef9b = t315;
    *(uint8_t*)0x7fff001fef9a = t316;
    *(uint8_t*)0x7fff001fef99 = t317;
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
    *(uint8_t*)0x7fff001fefb7 = t318;
    *(uint8_t*)0x7fff001fefb6 = t319;
    *(uint8_t*)0x7fff001fefb5 = t320;
    *(uint8_t*)0x7fff001fefb4 = t321;
    *(uint8_t*)0x7fff001fefb3 = t322;
    *(uint8_t*)0x7fff001fefb2 = t323;
    *(uint8_t*)0x7fff001fefb1 = t324;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404185a6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f59b40: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f59b51: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ba8830: push rbp
    *(uint8_t*)0x7fff001fee37 = t297;
    *(uint8_t*)0x7fff001fee36 = t298;
    *(uint8_t*)0x7fff001fee35 = t299;
    *(uint8_t*)0x7fff001fee34 = t300;
    *(uint8_t*)0x7fff001fee33 = t301;
    *(uint8_t*)0x7fff001fee32 = t302;
    *(uint8_t*)0x7fff001fee31 = t303;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ba8865: cmp r12, rax
    *(bytes<0>*)<sym> = 0x537700da8c6f022d;

    // 0x141ba8878: cmp r12, rax
    *(bytes<0>*)<sym> = 0x537700da8c6f022e;

    // 0x141ba88ad: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x1382609d9abf7a85;

    // 0x141ba88c1: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x1382609d9abf7a86;

    // 0x141ba88fc: cmp r12, rdi
    *(bytes<0>*)<sym> = 0xf431160ff7f29c11;

    // 0x141ba8910: cmp r12, rdi
    *(bytes<0>*)<sym> = 0xf431160ff7f29c12;

    // 0x141ba8998: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3005;

    // 0x141ba89fb: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2950;

    // 0x141ba8a1c: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x141ba8a29: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x8a;
    *(uint8_t*)0x7fff001fed2e = 0xce;
    *(uint8_t*)0x7fff001fed2d = 0x77;
    *(uint8_t*)0x7fff001fed2c = 0x17;
    *(uint8_t*)0x7fff001fed2b = 0xc0;
    *(uint8_t*)0x7fff001fed2a = 0xb9;
    *(uint8_t*)0x7fff001fed29 = 0x8a;
    *(uint64_t*)0x7fff001fed28 = v3334;

    // 0x141ba8a85: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v3428;

    // 0x141ba8aa6: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x14;
    *(uint8_t*)0x7fff001fed39 = 0x66;
    *(uint64_t*)0x7fff001fed38 = v3471;

    // 0x141ba8b4b: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3496;

    // 0x141ba8b98: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0xb9;
    *(uint8_t*)0x7fff001fed66 = 0xb1;
    *(uint8_t*)0x7fff001fed65 = 0x86;
    *(uint8_t*)0x7fff001fed64 = 0xef;
    *(uint8_t*)0x7fff001fed63 = 0x5e;
    *(uint8_t*)0x7fff001fed62 = 0xe6;
    *(uint8_t*)0x7fff001fed61 = 0x1d;
    *(uint64_t*)0x7fff001fed60 = v3743;

    // 0x141ba8ba6: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t325;
    *(uint8_t*)0x7fff001fed56 = t326;
    *(uint8_t*)0x7fff001fed55 = t327;
    *(uint8_t*)0x7fff001fed54 = t328;
    *(uint8_t*)0x7fff001fed53 = t329;
    *(uint8_t*)0x7fff001fed52 = t330;
    *(uint8_t*)0x7fff001fed51 = t331;
    *(uint64_t*)0x7fff001fed50 = v3764;

    // 0x141ba8bb0: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x44;
    *(uint8_t*)0x7fff001fed36 = 0x3;
    *(uint8_t*)0x7fff001fed35 = 0x7b;
    *(uint8_t*)0x7fff001fed34 = 0xea;
    *(uint8_t*)0x7fff001fed33 = 0x65;
    *(uint8_t*)0x7fff001fed32 = 0xe3;
    *(uint8_t*)0x7fff001fed31 = 0xfc;
    *(uint64_t*)0x7fff001fed30 = v3783;

    // 0x141ba8c05: cmp r10, rax
    *(bytes<0>*)<sym> = 0x39d08281f371e0ca;

    // 0x141ba8c15: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3899;

    // 0x141ba8cd7: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t332;
    *(uint8_t*)0x7fff001fedde = t333;
    *(uint8_t*)0x7fff001feddd = t334;
    *(uint8_t*)0x7fff001feddc = t335;
    *(uint8_t*)0x7fff001feddb = t336;
    *(uint8_t*)0x7fff001fedda = t337;
    *(uint8_t*)0x7fff001fedd9 = t338;
    *(uint64_t*)0x7fff001fedd8 = v3925;

    // 0x141ba8d14: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4199;

    // 0x141ba8d2c: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2794;

    // 0x141ba8d36: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x56;
    *(uint8_t*)0x7fff001fedce = 0x43;
    *(uint8_t*)0x7fff001fedcd = 0xa3;
    *(uint8_t*)0x7fff001fedcc = 0x4e;
    *(uint8_t*)0x7fff001fedcb = 0xc8;
    *(uint8_t*)0x7fff001fedca = 0x94;
    *(uint8_t*)0x7fff001fedc9 = 0x84;
    *(uint64_t*)0x7fff001fedc8 = v4249;

    // 0x141ba8d3e: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t339;
    *(uint8_t*)0x7fff001fed86 = t340;
    *(uint8_t*)0x7fff001fed85 = t341;
    *(uint8_t*)0x7fff001fed84 = t342;
    *(uint8_t*)0x7fff001fed83 = t343;
    *(uint8_t*)0x7fff001fed82 = t344;
    *(uint8_t*)0x7fff001fed81 = t345;
    *(uint64_t*)0x7fff001fed80 = v4262;

    // 0x141ba8d49: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t346;
    *(uint8_t*)0x7fff001fed7e = t347;
    *(uint8_t*)0x7fff001fed7d = t348;
    *(uint8_t*)0x7fff001fed7c = t349;
    *(uint8_t*)0x7fff001fed7b = t350;
    *(uint8_t*)0x7fff001fed7a = t351;
    *(uint8_t*)0x7fff001fed79 = t352;
    *(uint64_t*)0x7fff001fed78 = v4275;

    // 0x141ba8d54: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v4288;

    // 0x141ba8d62: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t353;
    *(uint8_t*)0x7fff001fed96 = t354;
    *(uint8_t*)0x7fff001fed95 = t355;
    *(uint8_t*)0x7fff001fed94 = t356;
    *(uint8_t*)0x7fff001fed93 = t357;
    *(uint8_t*)0x7fff001fed92 = t358;
    *(uint8_t*)0x7fff001fed91 = t359;
    *(uint64_t*)0x7fff001fed90 = v4301;

    // 0x141ba8d70: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t360;
    *(uint8_t*)0x7fff001fedd6 = t361;
    *(uint8_t*)0x7fff001fedd5 = t362;
    *(uint8_t*)0x7fff001fedd4 = t363;
    *(uint8_t*)0x7fff001fedd3 = t364;
    *(uint8_t*)0x7fff001fedd2 = t365;
    *(uint8_t*)0x7fff001fedd1 = t366;
    *(uint64_t*)0x7fff001fedd0 = v4314;

    // 0x141ba8d82: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t367;
    *(uint8_t*)0x7fff001fed46 = t368;
    *(uint8_t*)0x7fff001fed45 = t369;
    *(uint8_t*)0x7fff001fed44 = t370;
    *(uint8_t*)0x7fff001fed43 = t371;
    *(uint8_t*)0x7fff001fed42 = t372;
    *(uint8_t*)0x7fff001fed41 = t373;
    *(uint64_t*)0x7fff001fed40 = v4329;

    // 0x141ba8d97: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4344;

    // 0x141ba8db4: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t374;
    *(uint8_t*)0x7fff001fee2e = t374;

    // 0x141ba8db8: and ecx, esi
    *(bytes<0>*)<sym> = t375;

    // 0x141ba8dbd: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t376;
    *(uint8_t*)0x7fff001fedf6 = t377;
    *(uint8_t*)0x7fff001fedf5 = t378;
    *(uint8_t*)0x7fff001fedf4 = t379;
    *(uint8_t*)0x7fff001fedf3 = t380;
    *(uint8_t*)0x7fff001fedf2 = t381;
    *(uint8_t*)0x7fff001fedf1 = t382;
    *(uint64_t*)0x7fff001fedf0 = v4370;

    // 0x141ba8df0: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t383;
    *(uint8_t*)0x7fff001fed4e = t384;
    *(uint8_t*)0x7fff001fed4d = t385;
    *(uint8_t*)0x7fff001fed4c = t386;
    *(uint8_t*)0x7fff001fed4b = t387;
    *(uint8_t*)0x7fff001fed4a = t388;
    *(uint8_t*)0x7fff001fed49 = t389;
    *(uint64_t*)0x7fff001fed48 = v4441;

    // 0x141ba8ebe: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x7c;

    // 0x141ba8ec4: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0xce;
    *(uint8_t*)0x7fff001fedae = 0x82;
    *(uint8_t*)0x7fff001fedad = 0x94;
    *(uint8_t*)0x7fff001fedac = 0x63;
    *(uint8_t*)0x7fff001fedab = 0xb6;
    *(uint8_t*)0x7fff001fedaa = 0xa0;
    *(uint8_t*)0x7fff001feda9 = 0xf6;
    *(uint64_t*)0x7fff001feda8 = v2796;

    // 0x141ba8ee2: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4729;

    // 0x141ba8efb: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4359;

    // 0x141ba8f36: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb28b0b0c4c6b1626;

    // 0x141ba8f6b: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4894;

    // 0x141ba905a: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5176;

    // 0x141ba90a6: cmp r8, rcx
    *(bytes<0>*)<sym> = t390;

    // 0x141ba9113: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t391;
    *(uint8_t*)0x7fff001fee1e = t392;
    *(uint8_t*)0x7fff001fee1d = t393;
    *(uint8_t*)0x7fff001fee1c = t394;
    *(uint8_t*)0x7fff001fee1b = t395;
    *(uint8_t*)0x7fff001fee1a = t396;
    *(uint8_t*)0x7fff001fee19 = t397;
    *(uint64_t*)0x7fff001fee18 = v5423;

    // 0x141ba911d: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5326;

    // 0x141ba9157: and ecx, eax
    *(bytes<0>*)<sym> = t398;

    // 0x141ba9159: and ecx, 1
    *(bytes<0>*)<sym> = t399;

    // 0x141ba9193: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t400;
    *(uint8_t*)0x7fff001fee0e = t401;
    *(uint8_t*)0x7fff001fee0d = t402;
    *(uint8_t*)0x7fff001fee0c = t403;
    *(uint8_t*)0x7fff001fee0b = t404;
    *(uint8_t*)0x7fff001fee0a = t405;
    *(uint8_t*)0x7fff001fee09 = t406;
    *(uint64_t*)0x7fff001fee08 = v5566;

    // 0x141ba91d3: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5527;

    // 0x141ba92e8: movzx edi, dil
    *(bytes<0>*)<sym> = t407;
    *(bytes<0>*)<sym> = t408;

    // 0x141ba930f: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6087;

    // 0x141ba9336: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t409;
    *(uint8_t*)0x7fff001fee16 = t410;
    *(uint8_t*)0x7fff001fee15 = t411;
    *(uint8_t*)0x7fff001fee14 = t412;
    *(uint8_t*)0x7fff001fee13 = t413;
    *(uint8_t*)0x7fff001fee12 = t414;
    *(uint8_t*)0x7fff001fee11 = t415;
    *(uint64_t*)0x7fff001fee10 = v6120;

    // 0x141ba933f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t416;
    *(uint8_t*)0x7fff001fee06 = t417;
    *(uint8_t*)0x7fff001fee05 = t418;
    *(uint8_t*)0x7fff001fee04 = t419;
    *(uint8_t*)0x7fff001fee03 = t420;
    *(uint8_t*)0x7fff001fee02 = t421;
    *(uint8_t*)0x7fff001fee01 = t422;
    *(uint64_t*)0x7fff001fee00 = v6135;

    // 0x141ba9343: mov eax, r8d
    *(bytes<0>*)<sym> = t423;

    // 0x141ba9346: and eax, 0x14fdc2
    *(bytes<0>*)<sym> = t424;

    // 0x141ba934b: add eax, eax
    *(bytes<0>*)<sym> = t425;

    // 0x141ba9352: lea edi, [r8 + rcx]
    *(bytes<0>*)<sym> = t426;

    // 0x141ba935c: and edi, r12d
    *(bytes<0>*)<sym> = t427;

    // 0x141ba935f: neg eax
    *(bytes<0>*)<sym> = t428;

    // 0x141ba9361: lea r10d, [r8 + rax]
    *(bytes<0>*)<sym> = t429;

    // 0x141ba9365: add r10d, 0x34fdc2
    *(bytes<0>*)<sym> = t430;

    // 0x141ba936c: and r10d, r12d
    *(bytes<0>*)<sym> = t431;

    // 0x141ba9380: and r14d, 0x1e2913
    *(bytes<0>*)<sym> = t432;

    // 0x141ba938a: cmp edi, ecx
    *(bytes<0>*)<sym> = t433;

    // 0x141ba9393: cmp r10d, edi
    *(bytes<0>*)<sym> = t434;

    // 0x141ba93b2: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0x66;
    *(uint64_t*)0x7fff001ff008 = v6280;

    // 0x141ba93b6: add r15d, r8d
    *(bytes<0>*)<sym> = t435;

    // 0x141ba93be: lea ecx, [r15 + rax]
    *(bytes<0>*)<sym> = t436;

    // 0x141ba93c4: and ebx, r12d
    *(bytes<0>*)<sym> = t437;

    // 0x141ba93c7: sub ecx, r14d
    *(bytes<0>*)<sym> = t438;

    // 0x141ba93ca: sub ecx, r9d
    *(bytes<0>*)<sym> = t439;

    // 0x141ba93cd: and r12d, ecx
    *(bytes<0>*)<sym> = t440;

    // 0x141ba93e2: and edi, 0xc542a
    *(bytes<0>*)<sym> = t441;

    // 0x141ba93ea: cmp ebx, eax
    *(bytes<0>*)<sym> = t442;

    // 0x141ba93f1: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = t443;

    // 0x141ba93fb: and eax, r8d
    *(bytes<0>*)<sym> = t444;

    // 0x141ba93fe: or eax, ecx
    *(bytes<0>*)<sym> = t445;

    // 0x141ba9402: cmp r12d, ebx
    *(bytes<0>*)<sym> = t446;

    // 0x141ba9410: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t447;
    *(uint8_t*)0x7fff001fee46 = t448;
    *(uint8_t*)0x7fff001fee45 = t449;
    *(uint8_t*)0x7fff001fee44 = t450;
    *(uint8_t*)0x7fff001fee43 = t451;
    *(uint8_t*)0x7fff001fee42 = t452;
    *(uint8_t*)0x7fff001fee41 = t453;
    *(uint64_t*)0x7fff001fee40 = v6447;

    // 0x141ba9414: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t454;
    *(uint8_t*)0x7fff001fee4e = t455;
    *(uint8_t*)0x7fff001fee4d = t456;
    *(uint8_t*)0x7fff001fee4c = t457;
    *(uint8_t*)0x7fff001fee4b = t458;
    *(uint8_t*)0x7fff001fee4a = t459;
    *(uint8_t*)0x7fff001fee49 = t460;
    *(uint64_t*)0x7fff001fee48 = v5706;

    // 0x141ba9419: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t461;
    *(uint8_t*)0x7fff001fee76 = t462;
    *(uint8_t*)0x7fff001fee75 = t463;
    *(uint8_t*)0x7fff001fee74 = t464;
    *(uint8_t*)0x7fff001fee73 = t465;
    *(uint8_t*)0x7fff001fee72 = t466;
    *(uint8_t*)0x7fff001fee71 = t467;
    *(uint64_t*)0x7fff001fee70 = v5903;

    // 0x141ba941e: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t468;
    *(uint8_t*)0x7fff001fee8e = t469;
    *(uint8_t*)0x7fff001fee8d = t470;
    *(uint8_t*)0x7fff001fee8c = t471;
    *(uint8_t*)0x7fff001fee8b = t472;
    *(uint8_t*)0x7fff001fee8a = t473;
    *(uint8_t*)0x7fff001fee89 = t474;
    *(uint64_t*)0x7fff001fee88 = v5984;

    // 0x141ba9427: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t475;
    *(uint8_t*)0x7fff001feece = t476;
    *(uint8_t*)0x7fff001feecd = t477;
    *(uint8_t*)0x7fff001feecc = t478;
    *(uint8_t*)0x7fff001feecb = t479;
    *(uint8_t*)0x7fff001feeca = t480;
    *(uint8_t*)0x7fff001feec9 = t481;
    *(uint64_t*)0x7fff001feec8 = v6493;

    // 0x141ba9433: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t482;
    *(uint8_t*)0x7fff001fef2e = t483;
    *(uint8_t*)0x7fff001fef2d = t484;
    *(uint8_t*)0x7fff001fef2c = t485;
    *(uint8_t*)0x7fff001fef2b = t486;
    *(uint8_t*)0x7fff001fef2a = t487;
    *(uint8_t*)0x7fff001fef29 = t488;
    *(uint64_t*)0x7fff001fef28 = v6506;

    // 0x141ba943f: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6519;

    // 0x141ba944b: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t489;
    *(uint8_t*)0x7fff001fef96 = t490;
    *(uint8_t*)0x7fff001fef95 = t491;
    *(uint8_t*)0x7fff001fef94 = t492;
    *(uint8_t*)0x7fff001fef93 = t493;
    *(uint8_t*)0x7fff001fef92 = t494;
    *(uint8_t*)0x7fff001fef91 = t495;
    *(uint64_t*)0x7fff001fef90 = v6532;

    // 0x141ba9456: add r14d, r9d
    *(bytes<0>*)<sym> = t496;

    // 0x141ba9459: neg r14d
    *(bytes<0>*)<sym> = t497;

    // 0x141ba945e: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = t498;

    // 0x141ba9468: and edx, r9d
    *(bytes<0>*)<sym> = t499;

    // 0x141ba946b: or edx, ecx
    *(bytes<0>*)<sym> = t500;

    // 0x141ba946d: or edx, edi
    *(bytes<0>*)<sym> = t501;

    // 0x141ba946f: add eax, r13d
    *(bytes<0>*)<sym> = t502;

    // 0x141ba9472: sub eax, edx
    *(bytes<0>*)<sym> = t503;

    // 0x141ba9481: add eax, 0xe2a15
    *(bytes<0>*)<sym> = t504;

    // 0x141ba94e8: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t505;
    *(uint8_t*)0x7fff001fefb6 = t506;
    *(uint8_t*)0x7fff001fefb5 = t507;
    *(uint8_t*)0x7fff001fefb4 = t508;
    *(uint8_t*)0x7fff001fefb3 = t509;
    *(uint8_t*)0x7fff001fefb2 = t510;
    *(uint8_t*)0x7fff001fefb1 = t511;
    *(uint64_t*)0x7fff001fefb0 = v6770;

    // 0x141ba9541: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t512;
    *(uint8_t*)0x7fff001fefde = t513;
    *(uint8_t*)0x7fff001fefdd = t514;
    *(uint8_t*)0x7fff001fefdc = t515;
    *(uint8_t*)0x7fff001fefdb = t516;
    *(uint8_t*)0x7fff001fefda = t517;
    *(uint8_t*)0x7fff001fefd9 = t518;
    *(uint64_t*)0x7fff001fefd8 = v6857;

    // 0x1403c9b3d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x9b;
    *(uint64_t*)0x7fff001fee38 = 0x1403c9b42;

    // 0x1403c9b4a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x9b;
    *(uint64_t*)0x7fff001feff8 = 0x1403c9b4e;

    // 0x140146674: push r15
    *(uint8_t*)0x7fff001feff7 = t519;
    *(uint8_t*)0x7fff001feff6 = t520;
    *(uint8_t*)0x7fff001feff5 = t521;
    *(uint8_t*)0x7fff001feff4 = t522;
    *(uint8_t*)0x7fff001feff3 = t523;
    *(uint8_t*)0x7fff001feff2 = t524;
    *(uint8_t*)0x7fff001feff1 = t525;
    *(uint64_t*)0x7fff001feff0 = v7150;

    // 0x140146676: push r14
    *(uint8_t*)0x7fff001fefef = t526;
    *(uint8_t*)0x7fff001fefee = t527;
    *(uint8_t*)0x7fff001fefed = t528;
    *(uint8_t*)0x7fff001fefec = t529;
    *(uint8_t*)0x7fff001fefeb = t530;
    *(uint8_t*)0x7fff001fefea = t531;
    *(uint8_t*)0x7fff001fefe9 = t532;
    *(uint64_t*)0x7fff001fefe8 = v7126;

    // 0x140146678: push r13
    *(uint8_t*)0x7fff001fefe7 = t533;
    *(uint8_t*)0x7fff001fefe6 = t534;
    *(uint8_t*)0x7fff001fefe5 = t535;
    *(uint8_t*)0x7fff001fefe4 = t536;
    *(uint8_t*)0x7fff001fefe3 = t537;
    *(uint8_t*)0x7fff001fefe2 = t538;
    *(uint8_t*)0x7fff001fefe1 = t539;
    *(uint64_t*)0x7fff001fefe0 = v7148;

    // 0x14014667a: push r12
    *(uint8_t*)0x7fff001fefdf = t540;
    *(uint8_t*)0x7fff001fefde = t541;
    *(uint8_t*)0x7fff001fefdd = t542;
    *(uint8_t*)0x7fff001fefdc = t543;
    *(uint8_t*)0x7fff001fefdb = t544;
    *(uint8_t*)0x7fff001fefda = t545;
    *(uint8_t*)0x7fff001fefd9 = t546;
    *(uint64_t*)0x7fff001fefd8 = v7124;

    // 0x14014667c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t547;
    *(uint8_t*)0x7fff001fefd6 = t548;
    *(uint8_t*)0x7fff001fefd5 = t549;
    *(uint8_t*)0x7fff001fefd4 = t550;
    *(uint8_t*)0x7fff001fefd3 = t551;
    *(uint8_t*)0x7fff001fefd2 = t552;
    *(uint8_t*)0x7fff001fefd1 = t553;
    *(uint64_t*)0x7fff001fefd0 = v7134;

    // 0x14014667d: push rdi
    *(uint8_t*)0x7fff001fefcf = t554;
    *(uint8_t*)0x7fff001fefce = t555;
    *(uint8_t*)0x7fff001fefcd = t556;
    *(uint8_t*)0x7fff001fefcc = t557;
    *(uint8_t*)0x7fff001fefcb = t558;
    *(uint8_t*)0x7fff001fefca = t559;
    *(uint8_t*)0x7fff001fefc9 = t560;
    *(uint64_t*)0x7fff001fefc8 = v7166;

    // 0x14014667e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t561;
    *(uint8_t*)0x7fff001fefc6 = t562;
    *(uint8_t*)0x7fff001fefc5 = t563;
    *(uint8_t*)0x7fff001fefc4 = t564;
    *(uint8_t*)0x7fff001fefc3 = t565;
    *(uint8_t*)0x7fff001fefc2 = t566;
    *(uint8_t*)0x7fff001fefc1 = t567;
    *(uint64_t*)0x7fff001fefc0 = v7156;

    // 0x14014667f: push rbx
    *(uint8_t*)0x7fff001fefbf = t568;
    *(uint8_t*)0x7fff001fefbe = t569;
    *(uint8_t*)0x7fff001fefbd = t570;
    *(uint8_t*)0x7fff001fefbc = t571;
    *(uint8_t*)0x7fff001fefbb = t572;
    *(uint8_t*)0x7fff001fefba = t573;
    *(uint8_t*)0x7fff001fefb9 = t574;
    *(uint64_t*)0x7fff001fefb8 = v7164;

    // 0x1401466c1: imul ebp, r15d, 0x3f7e
    *(bytes<0>*)<sym> = t575;

    // 0x1401466cc: movzx eax, ax
    *(bytes<0>*)<sym> = t576;
    *(bytes<0>*)<sym> = t577;

    // 0x1401466cf: cmp eax, 0x9f12
    *(bytes<0>*)<sym> = t578;

    // 0x14014673f: imul ebp, r15d, 0xffffeb8d
    *(bytes<0>*)<sym> = t579;

    // 0x14014674a: movzx eax, ax
    *(bytes<0>*)<sym> = t580;
    *(bytes<0>*)<sym> = t581;

    // 0x14014674d: cmp eax, 0xe37d
    *(bytes<0>*)<sym> = t582;

    // 0x140146760: cmp eax, 0xfffe
    *(bytes<0>*)<sym> = 0xffff0002;

    // 0x140146767: cmp eax, 0xffff
    *(bytes<0>*)<sym> = 0xffff0001;

    // 0x140146780: movzx eax, cx
    *(bytes<0>*)<sym> = t580;
    *(bytes<0>*)<sym> = t583;

    // 0x140146786: cmp eax, 0xe37d
    *(bytes<0>*)<sym> = t584;

    // 0x1401467d4: call r10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x14;
    *(uint8_t*)0x7fff001fef89 = 0x67;
    *(uint64_t*)0x7fff001fef88 = 0x1401467d7;

    // 0xacb141101a6bb9d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0xacb141101a6bb9d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0xacb141101a6bb9d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0xacb141101a6bb9da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0xacb141101a6bb9dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0xacb141101a6bb9de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0xacb141101a6bb9e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0xacb141101a6bb9e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0xacb141101a6bb9e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0xacb141101a6bb9e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0xacb141101a6bb9e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0xacb141101a6bb9ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0xacb141101a6bb9ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0xacb141101a6bb9ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0xacb141101a6bb9f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0xacb141101a6bb9f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0xacb141101a6bb9f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0xacb141101a6bb9f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0xacb141101a6bb9f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0xacb141101a6bb9fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0xacb141101a6bb9fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0xacb141101a6bb9fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0xacb141101a6bba00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0xacb141101a6bba02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0xacb141101a6bba04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0xacb141101a6bba06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0xacb141101a6bba08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0xacb141101a6bba0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0xacb141101a6bba0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0xacb141101a6bba0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0xacb141101a6bba10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0xacb141101a6bba12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0xacb141101a6bba14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0xacb141101a6bba16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0xacb141101a6bba18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0xacb141101a6bba1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0xacb141101a6bba1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0xacb141101a6bba1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0xacb141101a6bba20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0xacb141101a6bba22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0xacb141101a6bba24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0xacb141101a6bba26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0xacb141101a6bba28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;
```
