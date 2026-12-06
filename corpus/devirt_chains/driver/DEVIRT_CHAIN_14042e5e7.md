# Devirtualized pseudocode — chain driver_14042e5e7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042e5e7` |
| seed | `0x66695607b6af7819` |
| insns_emulated | `4000` |
| expected_insns | `884` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x92e408184cadad88` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1291 |
| raw mem_writes | 8944 |
| stmts after lifting | 5909 |
| constant-only writes before fold | 3879 |
| constant-only writes after fold  | 3879 |
| byte-stores coalesced | 495 |
| stmts killed by DCE | 3030 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0xfc8c3c40595f3ee0
   rcx = 0x39fa634db6cf634a
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fedd8
   rip = 0x92e408184cadad8a
```

## CSE common sub-expressions

```
    t1 = (v3076 - v3072)
    t2 = (v3078 - v3116)
    t3 = (v3131 + v3123)
    t4 = (v3116 + v3072)
    t5 = (v3331 + v3323)
    t6 = (v3323 + v2057)
    t7 = (v3392 + v3373)
    t8 = (v4130 ^ v4126)
    t9 = (v4132 * v4126)
   t10 = (v4143 >> 0x3c)
   t11 = (v4152 >> 0x20)
   t12 = (v4154 >> (zext<64>(extract<7:0>(v4145)) & 0x3f))
   t13 = (v4161 ^ v4139)
   t14 = (v4187 * v4126)
   t15 = (v4200 ^ v4198)
   t16 = (v4204 * v4198)
   t17 = (v4215 >> 0x3c)
   t18 = (v4224 >> 0x20)
   t19 = (v4226 >> (zext<64>(extract<7:0>(v4217)) & 0x3f))
   t20 = (v4233 ^ v4211)
   t21 = (v4240 * v4198)
   t22 = (v4194 ^ v4247)
   t23 = (v4258 + v4251)
   t24 = (v4128 ^ v4268)
   t25 = (v4270 * v4268)
   t26 = (v4281 >> 0x3c)
   t27 = (v4290 >> 0x20)
   t28 = (v4292 >> (zext<64>(extract<7:0>(v4283)) & 0x3f))
   t29 = (v4299 ^ v4277)
   t30 = (v4306 * v4268)
   t31 = (v4313 ^ v4247)
   t32 = (v4326 ^ v4324)
   t33 = (v4330 * v4324)
   t34 = (v4341 >> 0x3c)
   t35 = (v4350 >> 0x20)
   t36 = (v4352 >> (zext<64>(extract<7:0>(v4343)) & 0x3f))
   t37 = (v4366 ^ v4317)
   t38 = (v4359 ^ v4337)
   t39 = (v4375 * v4324)
   t40 = (v4382 ^ v4247)
   t41 = (v4393 ^ v4386)
   t42 = (v4395 | v4368)
   t43 = concat(0x0, ((v4435 == 1) ? 0x1 : 0x0))
   t44 = (v4441 ^ v4439)
   t45 = (v4443 * v4439)
   t46 = (v4454 >> 0x3c)
   t47 = (v4463 >> 0x20)
   t48 = (v4465 >> (zext<64>(extract<7:0>(v4456)) & 0x3f))
   t49 = (v4472 ^ v4450)
   t50 = (v4479 * v4439)
   t51 = (v4486 ^ v4247)
   t52 = concat(0x0, ((v4512 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4516)
   t54 = (v4517 * v4260)
   t55 = (v4534 ^ v4532)
   t56 = (v4536 * v4532)
   t57 = (v4547 >> 0x3c)
   t58 = (v4556 >> 0x20)
   t59 = (v4558 >> (zext<64>(extract<7:0>(v4549)) & 0x3f))
   t60 = (v4565 ^ v4543)
   t61 = (v4581 ^ v4579)
   t62 = (v4583 * v4579)
   t63 = (v4594 >> 0x3c)
   t64 = (v4603 >> 0x20)
   t65 = (v4605 >> (zext<64>(extract<7:0>(v4596)) & 0x3f))
   t66 = (v4572 * v4532)
   t67 = (v4612 ^ v4590)
   t68 = (v4623 * v4579)
   t69 = (v4671 - v4524)
   t70 = (v4673 + 0x27b19)
   t71 = (v4630 ^ v4619)
   t72 = (v4700 ^ v4693)
   t73 = (v4715 ^ v4713)
   t74 = (v4717 * v4713)
   t75 = (v4728 >> 0x3c)
   t76 = (v4737 >> 0x20)
   t77 = (v4739 >> (zext<64>(extract<7:0>(v4730)) & 0x3f))
   t78 = (v4746 ^ v4724)
   t79 = (v4852 * v4713)
   t80 = (v4859 ^ v4619)
   t81 = (v4870 ^ v4863)
   t82 = (v4885 ^ v4883)
   t83 = (v4887 * v4883)
   t84 = (v4898 >> 0x3c)
   t85 = (v4907 >> 0x20)
   t86 = (v4909 >> (zext<64>(extract<7:0>(v4900)) & 0x3f))
   t87 = (v4916 ^ v4894)
   t88 = (v4929 * v4883)
   t89 = (v4936 ^ v4619)
   t90 = (v4947 ^ v4940)
   t91 = (v4872 | v4702)
   t92 = (v4960 | v4949)
   t93 = concat(0x0, ((v4972 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v4978)
   t95 = (v4530 ^ v4999)
   t96 = (v5001 * v4999)
   t97 = (v5012 >> 0x3c)
   t98 = (v5021 >> 0x20)
   t99 = (v5023 >> (zext<64>(extract<7:0>(v5014)) & 0x3f))
  t100 = (v5030 ^ v5008)
  t101 = (v5037 * v4999)
  t102 = (v5044 ^ v4619)
  t103 = (v4689 + v4524)
  t104 = (v5048 - v5055)
  t105 = (v5071 + v5063)
  t106 = (v5073 * v4986)
  t107 = (v5085 + v5055)
  t108 = (v5378 - v5135)
  t109 = (v5490 - v5135)
  t110 = (v5519 + v5511)
  t111 = (v5672 - v5664)
  t112 = (v5984 - v5135)
  t113 = (v6023 + v6015)
  t114 = (v5664 + v4755)
  t115 = (v6049 + v6041)
  t116 = concat(0x85532e4e5826f0, ((v4877 == 0) ? 0x1 : 0x0))
  t117 = concat(0x85532e4e5826f0, (((v4877 == 0) ? 0x1 : 0x0) | ((v4707 == 0) ? 0x1 : 0x0)))
  t118 = concat(0x0, ((v4954 == 0) ? 0x1 : 0x0))
  t119 = concat(0x0, (((v4954 == 0) ? 0x1 : 0x0) | (((v4877 == 0) ? 0x1 : 0x0) | ((v4707 == 0) ? 0x1 : 0x0))))
  t120 = (v6159 - v5747)
  t121 = concat(0x0, ((((v4954 == 0) ? 0x1 : 0x0) | (((v4877 == 0) ? 0x1 : 0x0) | ((v4707 == 0) ? 0x1 : 0x0))) & 0x4))
  t122 = (v6222 | v4979)
  t123 = zext<?>(v6239)
  t124 = (v6263 * v6161)
  t125 = (v6124 - v6267)
  t126 = (v6279 + v6271)
  t127 = (v6267 + v6169)
  t128 = (v6265 - v6267)
  t129 = (v6405 + v6359)
  t130 = (v6560 - v6562)
  t131 = (v6231 * v6564)
  t132 = (v6572 + v6562)
  t133 = (v6595 + v6359)
  t134 = (v6620 + v3072)
  t135 = (v6242 * v6622)
  t136 = (v6630 + v6638)
  t137 = concat(extract<63:8>(v6622), 0x0)
  t138 = concat(0x7fff001fee, ((v4954 == 0) ? 0x1 : 0x0))
  t139 = concat(0x7fff001fee, (((v4954 == 0) ? 0x1 : 0x0) | ((v4877 == 0) ? 0x1 : 0x0)))
  t140 = concat(0x0, ((v4707 == 0) ? 0x1 : 0x0))
  t141 = concat(0x0, (((v4707 == 0) ? 0x1 : 0x0) | (((v4954 == 0) ? 0x1 : 0x0) | ((v4877 == 0) ? 0x1 : 0x0))))
  t142 = concat(0x0, ((((v4707 == 0) ? 0x1 : 0x0) | (((v4954 == 0) ? 0x1 : 0x0) | ((v4877 == 0) ? 0x1 : 0x0))) & 0x4))
  t143 = zext<?>(v6783)
  t144 = (v6683 * v6786)
  t145 = (v6786 * v6671)
  t146 = extract<127:64>((zext<?>(v6786) * 0xe3ad223999606194))
  t147 = (v6798 + v6793)
  t148 = (v6797 + v6667)
  t149 = ((v6802 + v6679) + zext<?>(v6812))
  t150 = (v6256 * v6865)
  t151 = (v6857 - v6867)
  t152 = (v6879 + v6871)
  t153 = (v6889 - v6867)
  t154 = (v6867 + v6638)
  t155 = (v7013 * v4979)
  t156 = (v7007 - v7021)
  t157 = (v7033 + v7025)
  t158 = (v7055 + v7047)
  t159 = (v7077 + v7069)
  t160 = (v7101 + v7099)
  t161 = (v7115 + v7021)
  t162 = (v7163 + v7155)
  t163 = (v7165 + v6086)
  t164 = zext<?>(v7261)
  t165 = zext<?>(v7988)
  t166 = zext<?>(v8065)
  t167 = zext<?>(v8142)
  t168 = zext<?>(v8295)
  t169 = zext<?>(v8524)
  t170 = zext<?>(v8563)
  t171 = zext<?>(v8640)
  t172 = zext<?>(v8755)
  t173 = zext<?>(v8794)
  t174 = zext<?>(v8833)
  t175 = (v9090 ^ v8967)
  t176 = (v9099 & v9092)
  t177 = (v9092 >> 0x2a)
  t178 = zext<?>(v9247)
  t179 = zext<?>(v9974)
  t180 = zext<?>(v10051)
  t181 = zext<?>(v10128)
  t182 = zext<?>(v10281)
  t183 = zext<?>(v10510)
  t184 = zext<?>(v10549)
  t185 = zext<?>(v10626)
  t186 = zext<?>(v10741)
  t187 = zext<?>(v10780)
  t188 = zext<?>(v10819)
  t189 = (v10961 << 0x2a)
  t190 = (v10963 | v9193)
  t191 = (v11067 ^ v10970)
  t192 = zext<?>(v11227)
  t193 = zext<?>(v12030)
  t194 = zext<?>(v12107)
  t195 = zext<?>(v12526)
  t196 = zext<?>(v12603)
  t197 = zext<?>(v12718)
  t198 = zext<?>(v12757)
  t199 = zext<?>(v12796)
  t200 = (v13110 ^ v12944)
  t201 = zext<?>(v13254)
  t202 = (v13329 * v13327)
  t203 = (v13335 >> 0x20)
  t204 = (v13344 >> 0x3c)
  t205 = (v13337 >> (zext<64>(extract<7:0>(v13346)) & 0x3f))
  t206 = (v13353 ^ v13331)
  t207 = (v13360 * v13327)
  t208 = (v13367 ^ v13325)
  t209 = (v13378 * v13371)
  t210 = (v13384 ^ v13325)
  t211 = (v13386 ^ v13380)
  t212 = (v13400 * v13371)
  t213 = (v13406 ^ v13402)
  t214 = (v13415 * v13371)
  t215 = (v13421 - v13417)
  t216 = extract<63:56>(v2048)
  t217 = extract<55:48>(v2048)
  t218 = extract<47:40>(v2048)
  t219 = extract<39:32>(v2048)
  t220 = extract<31:24>(v2048)
  t221 = extract<23:16>(v2048)
  t222 = extract<15:8>(v2048)
  t223 = extract<63:56>(v2050)
  t224 = extract<55:48>(v2050)
  t225 = extract<47:40>(v2050)
  t226 = extract<39:32>(v2050)
  t227 = extract<31:24>(v2050)
  t228 = extract<23:16>(v2050)
  t229 = extract<15:8>(v2050)
  t230 = extract<63:56>(v2054)
  t231 = extract<55:48>(v2054)
  t232 = extract<47:40>(v2054)
  t233 = extract<39:32>(v2054)
  t234 = extract<31:24>(v2054)
  t235 = extract<23:16>(v2054)
  t236 = extract<15:8>(v2054)
  t237 = extract<63:56>(v2058)
  t238 = extract<55:48>(v2058)
  t239 = extract<47:40>(v2058)
  t240 = extract<39:32>(v2058)
  t241 = extract<31:24>(v2058)
  t242 = extract<23:16>(v2058)
  t243 = extract<15:8>(v2058)
  t244 = extract<63:56>(v2056)
  t245 = extract<55:48>(v2056)
  t246 = extract<47:40>(v2056)
  t247 = extract<39:32>(v2056)
  t248 = extract<31:24>(v2056)
  t249 = extract<23:16>(v2056)
  t250 = extract<15:8>(v2056)
  t251 = extract<63:56>(v2051)
  t252 = extract<55:48>(v2051)
  t253 = extract<47:40>(v2051)
  t254 = extract<39:32>(v2051)
  t255 = extract<31:24>(v2051)
  t256 = extract<23:16>(v2051)
  t257 = extract<15:8>(v2051)
  t258 = extract<63:56>(v2053)
  t259 = extract<55:48>(v2053)
  t260 = extract<47:40>(v2053)
  t261 = extract<39:32>(v2053)
  t262 = extract<31:24>(v2053)
  t263 = extract<23:16>(v2053)
  t264 = extract<15:8>(v2053)
  t265 = extract<63:56>(v2055)
  t266 = extract<55:48>(v2055)
  t267 = extract<47:40>(v2055)
  t268 = extract<39:32>(v2055)
  t269 = extract<31:24>(v2055)
  t270 = extract<23:16>(v2055)
  t271 = extract<15:8>(v2055)
  t272 = extract<63:56>(v2057)
  t273 = extract<55:48>(v2057)
  t274 = extract<47:40>(v2057)
  t275 = extract<39:32>(v2057)
  t276 = extract<31:24>(v2057)
  t277 = extract<23:16>(v2057)
  t278 = extract<15:8>(v2057)
  t279 = extract<63:56>(v2403)
  t280 = extract<55:48>(v2403)
  t281 = extract<47:40>(v2403)
  t282 = extract<39:32>(v2403)
  t283 = extract<31:24>(v2403)
  t284 = extract<23:16>(v2403)
  t285 = extract<15:8>(v2403)
  t286 = extract<63:56>(v2059)
  t287 = extract<55:48>(v2059)
  t288 = extract<47:40>(v2059)
  t289 = extract<39:32>(v2059)
  t290 = extract<31:24>(v2059)
  t291 = extract<23:16>(v2059)
  t292 = extract<15:8>(v2059)
  t293 = extract<63:56>(v2049)
  t294 = extract<55:48>(v2049)
  t295 = extract<47:40>(v2049)
  t296 = extract<39:32>(v2049)
  t297 = extract<31:24>(v2049)
  t298 = extract<23:16>(v2049)
  t299 = extract<15:8>(v2049)
  t300 = extract<63:56>(v3072)
  t301 = extract<55:48>(v3072)
  t302 = extract<47:40>(v3072)
  t303 = extract<39:32>(v3072)
  t304 = extract<31:24>(v3072)
  t305 = extract<23:16>(v3072)
  t306 = extract<15:8>(v3072)
  t307 = extract<63:56>(v3153)
  t308 = extract<55:48>(v3153)
  t309 = extract<47:40>(v3153)
  t310 = extract<39:32>(v3153)
  t311 = extract<31:24>(v3153)
  t312 = extract<23:16>(v3153)
  t313 = extract<15:8>(v3153)
  t314 = extract<63:56>(v3333)
  t315 = extract<55:48>(v3333)
  t316 = extract<47:40>(v3333)
  t317 = extract<39:32>(v3333)
  t318 = extract<31:24>(v3333)
  t319 = extract<23:16>(v3333)
  t320 = extract<15:8>(v3333)
  t321 = extract<63:56>(v3352)
  t322 = extract<55:48>(v3352)
  t323 = extract<47:40>(v3352)
  t324 = extract<39:32>(v3352)
  t325 = extract<31:24>(v3352)
  t326 = extract<23:16>(v3352)
  t327 = extract<15:8>(v3352)
  t328 = extract<63:56>(v3394)
  t329 = extract<55:48>(v3394)
  t330 = extract<47:40>(v3394)
  t331 = extract<39:32>(v3394)
  t332 = extract<31:24>(v3394)
  t333 = extract<23:16>(v3394)
  t334 = extract<15:8>(v3394)
  t335 = (v4490 - v4497)
  t336 = (extract<31:0>(v4514) & extract<31:0>(v4437))
  t337 = ((v4707 == 0) ? 0x1 : 0x0)
  t338 = extract<63:56>(v4768)
  t339 = extract<55:48>(v4768)
  t340 = extract<47:40>(v4768)
  t341 = extract<39:32>(v4768)
  t342 = extract<31:24>(v4768)
  t343 = extract<23:16>(v4768)
  t344 = extract<15:8>(v4768)
  t345 = extract<63:56>(v4783)
  t346 = extract<55:48>(v4783)
  t347 = extract<47:40>(v4783)
  t348 = extract<39:32>(v4783)
  t349 = extract<31:24>(v4783)
  t350 = extract<23:16>(v4783)
  t351 = extract<15:8>(v4783)
  t352 = ((v4877 == 0) ? 0x1 : 0x0)
  t353 = ((v4954 == 0) ? 0x1 : 0x0)
  t354 = (extract<31:0>(v4976) & 0x1)
  t355 = extract<63:56>(v4979)
  t356 = extract<55:48>(v4979)
  t357 = extract<47:40>(v4979)
  t358 = extract<39:32>(v4979)
  t359 = extract<31:24>(v4978)
  t360 = extract<23:16>(v4978)
  t361 = extract<15:8>(v4978)
  t362 = extract<63:56>(v5135)
  t363 = extract<55:48>(v5135)
  t364 = extract<47:40>(v5135)
  t365 = extract<39:32>(v5135)
  t366 = extract<31:24>(v5135)
  t367 = extract<23:16>(v5135)
  t368 = extract<15:8>(v5135)
  t369 = extract<63:56>(v6086)
  t370 = extract<55:48>(v6086)
  t371 = extract<47:40>(v6086)
  t372 = extract<39:32>(v6086)
  t373 = extract<31:24>(v6086)
  t374 = extract<23:16>(v6086)
  t375 = extract<15:8>(v6086)
  t376 = ((((v4954 == 0) ? 0x1 : 0x0) | (((v4877 == 0) ? 0x1 : 0x0) | ((v4707 == 0) ? 0x1 : 0x0))) & 0x4)
  t377 = zext<?>(v6238)
  t378 = extract<63:56>(v6333)
  t379 = extract<55:48>(v6333)
  t380 = extract<47:40>(v6333)
  t381 = extract<39:32>(v6333)
  t382 = extract<31:24>(v6333)
  t383 = extract<23:16>(v6333)
  t384 = extract<15:8>(v6333)
  t385 = extract<63:56>(v6323)
  t386 = extract<55:48>(v6323)
  t387 = extract<47:40>(v6323)
  t388 = extract<39:32>(v6323)
  t389 = extract<31:24>(v6323)
  t390 = extract<23:16>(v6323)
  t391 = extract<15:8>(v6323)
  t392 = extract<63:56>(v6409)
  t393 = extract<55:48>(v6409)
  t394 = extract<47:40>(v6409)
  t395 = extract<39:32>(v6409)
  t396 = extract<31:24>(v6409)
  t397 = extract<23:16>(v6409)
  t398 = extract<15:8>(v6409)
  t399 = extract<63:56>(v6576)
  t400 = extract<55:48>(v6576)
  t401 = extract<47:40>(v6576)
  t402 = extract<39:32>(v6576)
  t403 = extract<31:24>(v6576)
  t404 = extract<23:16>(v6576)
  t405 = extract<15:8>(v6576)
  t406 = extract<63:56>(v6599)
  t407 = extract<55:48>(v6599)
  t408 = extract<47:40>(v6599)
  t409 = extract<39:32>(v6599)
  t410 = extract<31:24>(v6599)
  t411 = extract<23:16>(v6599)
  t412 = extract<15:8>(v6599)
  t413 = extract<63:56>(v6646)
  t414 = extract<55:48>(v6646)
  t415 = extract<47:40>(v6646)
  t416 = extract<39:32>(v6646)
  t417 = extract<31:24>(v6646)
  t418 = extract<23:16>(v6646)
  t419 = extract<15:8>(v6646)
  t420 = ((((v4707 == 0) ? 0x1 : 0x0) | (((v4954 == 0) ? 0x1 : 0x0) | ((v4877 == 0) ? 0x1 : 0x0))) & 0x4)
  t421 = zext<?>(v6782)
  t422 = extract<63:56>(v6818)
  t423 = extract<55:48>(v6818)
  t424 = extract<47:40>(v6818)
  t425 = extract<39:32>(v6818)
  t426 = extract<31:24>(v6818)
  t427 = extract<23:16>(v6818)
  t428 = extract<15:8>(v6818)
  t429 = extract<63:56>(v6810)
  t430 = extract<55:48>(v6810)
  t431 = extract<47:40>(v6810)
  t432 = extract<39:32>(v6810)
  t433 = extract<31:24>(v6810)
  t434 = extract<23:16>(v6810)
  t435 = extract<15:8>(v6810)
  t436 = extract<63:56>(v6935)
  t437 = extract<55:48>(v6935)
  t438 = extract<47:40>(v6935)
  t439 = extract<39:32>(v6935)
  t440 = extract<31:24>(v6935)
  t441 = extract<23:16>(v6935)
  t442 = extract<15:8>(v6935)
  t443 = concat(v6827, v6828, v6829, v6830, v6831, v6832, v6833, v6834, v6838, v6839, v6840, v6841, v6842, v6843, v6844, v6845)
  t444 = extract<63:56>(v7207)
  t445 = extract<55:48>(v7207)
  t446 = extract<47:40>(v7207)
  t447 = extract<39:32>(v7207)
  t448 = extract<31:24>(v7207)
  t449 = extract<23:16>(v7207)
  t450 = extract<15:8>(v7207)
  t451 = extract<63:56>(v7213)
  t452 = extract<55:48>(v7213)
  t453 = extract<47:40>(v7213)
  t454 = extract<39:32>(v7213)
  t455 = extract<31:24>(v7213)
  t456 = extract<23:16>(v7213)
  t457 = extract<15:8>(v7213)
  t458 = extract<63:56>(v7219)
  t459 = extract<55:48>(v7219)
  t460 = extract<47:40>(v7219)
  t461 = extract<39:32>(v7219)
  t462 = extract<31:24>(v7219)
  t463 = extract<23:16>(v7219)
  t464 = extract<15:8>(v7219)
  t465 = extract<63:56>(v7227)
  t466 = extract<55:48>(v7227)
  t467 = extract<47:40>(v7227)
  t468 = extract<39:32>(v7227)
  t469 = extract<31:24>(v7227)
  t470 = extract<23:16>(v7227)
  t471 = extract<15:8>(v7227)
  t472 = extract<63:56>(v7257)
  t473 = extract<55:48>(v7257)
  t474 = extract<47:40>(v7257)
  t475 = extract<39:32>(v7257)
  t476 = extract<31:24>(v7257)
  t477 = extract<23:16>(v7257)
  t478 = extract<15:8>(v7257)
  t479 = extract<63:56>(v7237)
  t480 = extract<55:48>(v7237)
  t481 = extract<47:40>(v7237)
  t482 = extract<39:32>(v7237)
  t483 = extract<31:24>(v7237)
  t484 = extract<23:16>(v7237)
  t485 = extract<15:8>(v7237)
  t486 = extract<63:56>(v7241)
  t487 = extract<55:48>(v7241)
  t488 = extract<47:40>(v7241)
  t489 = extract<39:32>(v7241)
  t490 = extract<31:24>(v7241)
  t491 = extract<23:16>(v7241)
  t492 = extract<15:8>(v7241)
  t493 = extract<63:56>(v7243)
  t494 = extract<55:48>(v7243)
  t495 = extract<47:40>(v7243)
  t496 = extract<39:32>(v7243)
  t497 = extract<31:24>(v7243)
  t498 = extract<23:16>(v7243)
  t499 = extract<15:8>(v7243)
  t500 = extract<63:56>(v7249)
  t501 = extract<55:48>(v7249)
  t502 = extract<47:40>(v7249)
  t503 = extract<39:32>(v7249)
  t504 = extract<31:24>(v7249)
  t505 = extract<23:16>(v7249)
  t506 = extract<15:8>(v7249)
  t507 = extract<63:56>(v7630)
  t508 = extract<55:48>(v7630)
  t509 = extract<47:40>(v7630)
  t510 = extract<39:32>(v7630)
  t511 = extract<31:24>(v7630)
  t512 = extract<23:16>(v7630)
  t513 = extract<15:8>(v7630)
  t514 = extract<63:56>(v7259)
  t515 = extract<55:48>(v7259)
  t516 = extract<47:40>(v7259)
  t517 = extract<39:32>(v7259)
  t518 = extract<31:24>(v7259)
  t519 = extract<23:16>(v7259)
  t520 = extract<15:8>(v7259)
  t521 = extract<63:56>(v7264)
  t522 = extract<55:48>(v7264)
  t523 = extract<47:40>(v7264)
  t524 = extract<39:32>(v7264)
  t525 = extract<31:24>(v7264)
  t526 = extract<23:16>(v7264)
  t527 = extract<15:8>(v7264)
  t528 = concat(v7321, v7322, v7323, v7324, v7325, v7326, v7327, v7328, v7302, v7303, v7304, v7305, v7306, v7307, v7308, v7309)
  t529 = concat(v7351, v7352, v7353, v7354, v7355, v7356, v7357, v7358, v7332, v7333, v7334, v7335, v7336, v7337, v7338, v7339)
  t530 = concat(v7392, v7393, v7394, v7395, v7396, v7397, v7398, v7399, v7381, v7382, v7383, v7384, v7385, v7386, v7387, v7388)
  t531 = concat(v7498, v7499, v7500, v7501, v7502, v7503, v7504, v7505, v7460, v7461, v7462, v7463, v7464, v7465, v7466, v7467)
  t532 = concat(v7688, v7689, v7690, v7691, v7692, v7693, v7694, v7695, v7677, v7678, v7679, v7680, v7681, v7682, v7683, v7684)
  t533 = concat(v7710, v7711, v7712, v7713, v7714, v7715, v7716, v7717, v7699, v7700, v7701, v7702, v7703, v7704, v7705, v7706)
  t534 = concat(v7751, v7752, v7753, v7754, v7755, v7756, v7757, v7758, v7732, v7733, v7734, v7735, v7736, v7737, v7738, v7739)
  t535 = concat(v7811, v7812, v7813, v7814, v7815, v7816, v7817, v7818, v7792, v7793, v7794, v7795, v7796, v7797, v7798, v7799)
  t536 = concat(v7841, v7842, v7843, v7844, v7845, v7846, v7847, v7848, v7822, v7823, v7824, v7825, v7826, v7827, v7828, v7829)
  t537 = concat(v7852, v7853, v7854, v7855, v7856, v7857, v7858, v7859, v7833, v7834, v7835, v7836, v7837, v7838, v7839, v7840)
  t538 = extract<63:56>(v8979)
  t539 = extract<55:48>(v8979)
  t540 = extract<47:40>(v8979)
  t541 = extract<39:32>(v8979)
  t542 = extract<31:24>(v8979)
  t543 = extract<23:16>(v8979)
  t544 = extract<15:8>(v8979)
  t545 = extract<63:56>(v8971)
  t546 = extract<55:48>(v8971)
  t547 = extract<47:40>(v8971)
  t548 = extract<39:32>(v8971)
  t549 = extract<31:24>(v8971)
  t550 = extract<23:16>(v8971)
  t551 = extract<15:8>(v8971)
  t552 = extract<63:56>(v8973)
  t553 = extract<55:48>(v8973)
  t554 = extract<47:40>(v8973)
  t555 = extract<39:32>(v8973)
  t556 = extract<31:24>(v8973)
  t557 = extract<23:16>(v8973)
  t558 = extract<15:8>(v8973)
  t559 = extract<63:56>(v8983)
  t560 = extract<55:48>(v8983)
  t561 = extract<47:40>(v8983)
  t562 = extract<39:32>(v8983)
  t563 = extract<31:24>(v8983)
  t564 = extract<23:16>(v8983)
  t565 = extract<15:8>(v8983)
  t566 = extract<63:56>(v8981)
  t567 = extract<55:48>(v8981)
  t568 = extract<47:40>(v8981)
  t569 = extract<39:32>(v8981)
  t570 = extract<31:24>(v8981)
  t571 = extract<23:16>(v8981)
  t572 = extract<15:8>(v8981)
  t573 = extract<63:56>(v9101)
  t574 = extract<55:48>(v9101)
  t575 = extract<47:40>(v9101)
  t576 = extract<39:32>(v9101)
  t577 = extract<31:24>(v9101)
  t578 = extract<23:16>(v9101)
  t579 = extract<15:8>(v9101)
  t580 = extract<63:56>(v8985)
  t581 = extract<55:48>(v8985)
  t582 = extract<47:40>(v8985)
  t583 = extract<39:32>(v8985)
  t584 = extract<31:24>(v8985)
  t585 = extract<23:16>(v8985)
  t586 = extract<15:8>(v8985)
  t587 = extract<63:56>(v8967)
  t588 = extract<55:48>(v8967)
  t589 = extract<47:40>(v8967)
  t590 = extract<39:32>(v8967)
  t591 = extract<31:24>(v8967)
  t592 = extract<23:16>(v8967)
  t593 = extract<15:8>(v8967)
  t594 = extract<63:56>(v9152)
  t595 = extract<55:48>(v9152)
  t596 = extract<47:40>(v9152)
  t597 = extract<39:32>(v9152)
  t598 = extract<31:24>(v9152)
  t599 = extract<23:16>(v9152)
  t600 = extract<15:8>(v9152)
  t601 = concat(v8845, v8846, v8847, v8848, v8849, v8850, v8851, v8852, v8798, v8799, v8800, v8801, v8802, v8803, v8804, v8805)
  t602 = extract<63:56>(v9193)
  t603 = extract<55:48>(v9193)
  t604 = extract<47:40>(v9193)
  t605 = extract<39:32>(v9193)
  t606 = extract<31:24>(v9193)
  t607 = extract<23:16>(v9193)
  t608 = extract<15:8>(v9193)
  t609 = extract<63:56>(v9199)
  t610 = extract<55:48>(v9199)
  t611 = extract<47:40>(v9199)
  t612 = extract<39:32>(v9199)
  t613 = extract<31:24>(v9199)
  t614 = extract<23:16>(v9199)
  t615 = extract<15:8>(v9199)
  t616 = extract<63:56>(v9205)
  t617 = extract<55:48>(v9205)
  t618 = extract<47:40>(v9205)
  t619 = extract<39:32>(v9205)
  t620 = extract<31:24>(v9205)
  t621 = extract<23:16>(v9205)
  t622 = extract<15:8>(v9205)
  t623 = extract<63:56>(v9213)
  t624 = extract<55:48>(v9213)
  t625 = extract<47:40>(v9213)
  t626 = extract<39:32>(v9213)
  t627 = extract<31:24>(v9213)
  t628 = extract<23:16>(v9213)
  t629 = extract<15:8>(v9213)
  t630 = extract<63:56>(v9243)
  t631 = extract<55:48>(v9243)
  t632 = extract<47:40>(v9243)
  t633 = extract<39:32>(v9243)
  t634 = extract<31:24>(v9243)
  t635 = extract<23:16>(v9243)
  t636 = extract<15:8>(v9243)
  t637 = extract<63:56>(v9223)
  t638 = extract<55:48>(v9223)
  t639 = extract<47:40>(v9223)
  t640 = extract<39:32>(v9223)
  t641 = extract<31:24>(v9223)
  t642 = extract<23:16>(v9223)
  t643 = extract<15:8>(v9223)
  t644 = extract<63:56>(v9227)
  t645 = extract<55:48>(v9227)
  t646 = extract<47:40>(v9227)
  t647 = extract<39:32>(v9227)
  t648 = extract<31:24>(v9227)
  t649 = extract<23:16>(v9227)
  t650 = extract<15:8>(v9227)
  t651 = extract<63:56>(v9229)
  t652 = extract<55:48>(v9229)
  t653 = extract<47:40>(v9229)
  t654 = extract<39:32>(v9229)
  t655 = extract<31:24>(v9229)
  t656 = extract<23:16>(v9229)
  t657 = extract<15:8>(v9229)
  t658 = extract<63:56>(v9235)
  t659 = extract<55:48>(v9235)
  t660 = extract<47:40>(v9235)
  t661 = extract<39:32>(v9235)
  t662 = extract<31:24>(v9235)
  t663 = extract<23:16>(v9235)
  t664 = extract<15:8>(v9235)
  t665 = extract<63:56>(v9616)
  t666 = extract<55:48>(v9616)
  t667 = extract<47:40>(v9616)
  t668 = extract<39:32>(v9616)
  t669 = extract<31:24>(v9616)
  t670 = extract<23:16>(v9616)
  t671 = extract<15:8>(v9616)
  t672 = extract<63:56>(v9245)
  t673 = extract<55:48>(v9245)
  t674 = extract<47:40>(v9245)
  t675 = extract<39:32>(v9245)
  t676 = extract<31:24>(v9245)
  t677 = extract<23:16>(v9245)
  t678 = extract<15:8>(v9245)
  t679 = extract<63:56>(v9250)
  t680 = extract<55:48>(v9250)
  t681 = extract<47:40>(v9250)
  t682 = extract<39:32>(v9250)
  t683 = extract<31:24>(v9250)
  t684 = extract<23:16>(v9250)
  t685 = extract<15:8>(v9250)
  t686 = concat(v9307, v9308, v9309, v9310, v9311, v9312, v9313, v9314, v9288, v9289, v9290, v9291, v9292, v9293, v9294, v9295)
  t687 = concat(v9337, v9338, v9339, v9340, v9341, v9342, v9343, v9344, v9318, v9319, v9320, v9321, v9322, v9323, v9324, v9325)
  t688 = concat(v9378, v9379, v9380, v9381, v9382, v9383, v9384, v9385, v9367, v9368, v9369, v9370, v9371, v9372, v9373, v9374)
  t689 = concat(v9484, v9485, v9486, v9487, v9488, v9489, v9490, v9491, v9446, v9447, v9448, v9449, v9450, v9451, v9452, v9453)
  t690 = concat(v9674, v9675, v9676, v9677, v9678, v9679, v9680, v9681, v9663, v9664, v9665, v9666, v9667, v9668, v9669, v9670)
  t691 = concat(v9696, v9697, v9698, v9699, v9700, v9701, v9702, v9703, v9685, v9686, v9687, v9688, v9689, v9690, v9691, v9692)
  t692 = concat(v9737, v9738, v9739, v9740, v9741, v9742, v9743, v9744, v9718, v9719, v9720, v9721, v9722, v9723, v9724, v9725)
  t693 = concat(v9797, v9798, v9799, v9800, v9801, v9802, v9803, v9804, v9778, v9779, v9780, v9781, v9782, v9783, v9784, v9785)
  t694 = concat(v9827, v9828, v9829, v9830, v9831, v9832, v9833, v9834, v9808, v9809, v9810, v9811, v9812, v9813, v9814, v9815)
  t695 = concat(v9838, v9839, v9840, v9841, v9842, v9843, v9844, v9845, v9819, v9820, v9821, v9822, v9823, v9824, v9825, v9826)
  t696 = extract<63:56>(v10953)
  t697 = extract<55:48>(v10953)
  t698 = extract<47:40>(v10953)
  t699 = extract<39:32>(v10953)
  t700 = extract<31:24>(v10953)
  t701 = extract<23:16>(v10953)
  t702 = extract<15:8>(v10953)
  t703 = extract<63:56>(v10959)
  t704 = extract<55:48>(v10959)
  t705 = extract<47:40>(v10959)
  t706 = extract<39:32>(v10959)
  t707 = extract<31:24>(v10959)
  t708 = extract<23:16>(v10959)
  t709 = extract<15:8>(v10959)
  t710 = extract<63:56>(v11069)
  t711 = extract<55:48>(v11069)
  t712 = extract<47:40>(v11069)
  t713 = extract<39:32>(v11069)
  t714 = extract<31:24>(v11069)
  t715 = extract<23:16>(v11069)
  t716 = extract<15:8>(v11069)
  t717 = concat(v10831, v10832, v10833, v10834, v10835, v10836, v10837, v10838, v10784, v10785, v10786, v10787, v10788, v10789, v10790, v10791)
  t718 = extract<63:56>(v11179)
  t719 = extract<55:48>(v11179)
  t720 = extract<47:40>(v11179)
  t721 = extract<39:32>(v11179)
  t722 = extract<31:24>(v11179)
  t723 = extract<23:16>(v11179)
  t724 = extract<15:8>(v11179)
  t725 = extract<63:56>(v11185)
  t726 = extract<55:48>(v11185)
  t727 = extract<47:40>(v11185)
  t728 = extract<39:32>(v11185)
  t729 = extract<31:24>(v11185)
  t730 = extract<23:16>(v11185)
  t731 = extract<15:8>(v11185)
  t732 = extract<63:56>(v11223)
  t733 = extract<55:48>(v11223)
  t734 = extract<47:40>(v11223)
  t735 = extract<39:32>(v11223)
  t736 = extract<31:24>(v11223)
  t737 = extract<23:16>(v11223)
  t738 = extract<15:8>(v11223)
  t739 = extract<63:56>(v11207)
  t740 = extract<55:48>(v11207)
  t741 = extract<47:40>(v11207)
  t742 = extract<39:32>(v11207)
  t743 = extract<31:24>(v11207)
  t744 = extract<23:16>(v11207)
  t745 = extract<15:8>(v11207)
  t746 = extract<63:56>(v11209)
  t747 = extract<55:48>(v11209)
  t748 = extract<47:40>(v11209)
  t749 = extract<39:32>(v11209)
  t750 = extract<31:24>(v11209)
  t751 = extract<23:16>(v11209)
  t752 = extract<15:8>(v11209)
  t753 = extract<63:56>(v11215)
  t754 = extract<55:48>(v11215)
  t755 = extract<47:40>(v11215)
  t756 = extract<39:32>(v11215)
  t757 = extract<31:24>(v11215)
  t758 = extract<23:16>(v11215)
  t759 = extract<15:8>(v11215)
  t760 = extract<63:56>(v11596)
  t761 = extract<55:48>(v11596)
  t762 = extract<47:40>(v11596)
  t763 = extract<39:32>(v11596)
  t764 = extract<31:24>(v11596)
  t765 = extract<23:16>(v11596)
  t766 = extract<15:8>(v11596)
  t767 = concat(v11317, v11318, v11319, v11320, v11321, v11322, v11323, v11324, v11298, v11299, v11300, v11301, v11302, v11303, v11304, v11305)
  t768 = concat(v11358, v11359, v11360, v11361, v11362, v11363, v11364, v11365, v11347, v11348, v11349, v11350, v11351, v11352, v11353, v11354)
  t769 = concat(v11676, v11677, v11678, v11679, v11680, v11681, v11682, v11683, v11665, v11666, v11667, v11668, v11669, v11670, v11671, v11672)
  t770 = concat(v11717, v11718, v11719, v11720, v11721, v11722, v11723, v11724, v11698, v11699, v11700, v11701, v11702, v11703, v11704, v11705)
  t771 = concat(v11777, v11778, v11779, v11780, v11781, v11782, v11783, v11784, v11758, v11759, v11760, v11761, v11762, v11763, v11764, v11765)
  t772 = concat(v11807, v11808, v11809, v11810, v11811, v11812, v11813, v11814, v11788, v11789, v11790, v11791, v11792, v11793, v11794, v11795)
  t773 = concat(v11818, v11819, v11820, v11821, v11822, v11823, v11824, v11825, v11799, v11800, v11801, v11802, v11803, v11804, v11805, v11806)
  t774 = extract<63:56>(v12960)
  t775 = extract<55:48>(v12960)
  t776 = extract<47:40>(v12960)
  t777 = extract<39:32>(v12960)
  t778 = extract<31:24>(v12960)
  t779 = extract<23:16>(v12960)
  t780 = extract<15:8>(v12960)
  t781 = extract<63:56>(v12948)
  t782 = extract<55:48>(v12948)
  t783 = extract<47:40>(v12948)
  t784 = extract<39:32>(v12948)
  t785 = extract<31:24>(v12948)
  t786 = extract<23:16>(v12948)
  t787 = extract<15:8>(v12948)
  t788 = extract<63:56>(v12958)
  t789 = extract<55:48>(v12958)
  t790 = extract<47:40>(v12958)
  t791 = extract<39:32>(v12958)
  t792 = extract<31:24>(v12958)
  t793 = extract<23:16>(v12958)
  t794 = extract<15:8>(v12958)
  t795 = extract<63:56>(v12962)
  t796 = extract<55:48>(v12962)
  t797 = extract<47:40>(v12962)
  t798 = extract<39:32>(v12962)
  t799 = extract<31:24>(v12962)
  t800 = extract<23:16>(v12962)
  t801 = extract<15:8>(v12962)
  t802 = extract<63:56>(v12964)
  t803 = extract<55:48>(v12964)
  t804 = extract<47:40>(v12964)
  t805 = extract<39:32>(v12964)
  t806 = extract<31:24>(v12964)
  t807 = extract<23:16>(v12964)
  t808 = extract<15:8>(v12964)
  t809 = extract<63:56>(v13112)
  t810 = extract<55:48>(v13112)
  t811 = extract<47:40>(v13112)
  t812 = extract<39:32>(v13112)
  t813 = extract<31:24>(v13112)
  t814 = extract<23:16>(v13112)
  t815 = extract<15:8>(v13112)
  t816 = extract<63:56>(v12944)
  t817 = extract<55:48>(v12944)
  t818 = extract<47:40>(v12944)
  t819 = extract<39:32>(v12944)
  t820 = extract<31:24>(v12944)
  t821 = extract<23:16>(v12944)
  t822 = extract<15:8>(v12944)
  t823 = concat(v12808, v12809, v12810, v12811, v12812, v12813, v12814, v12815, v12761, v12762, v12763, v12764, v12765, v12766, v12767, v12768)
  t824 = extract<63:56>(v13220)
  t825 = extract<55:48>(v13220)
  t826 = extract<47:40>(v13220)
  t827 = extract<39:32>(v13220)
  t828 = extract<31:24>(v13220)
  t829 = extract<23:16>(v13220)
  t830 = extract<15:8>(v13220)
  t831 = extract<63:56>(v13250)
  t832 = extract<55:48>(v13250)
  t833 = extract<47:40>(v13250)
  t834 = extract<39:32>(v13250)
  t835 = extract<31:24>(v13250)
  t836 = extract<23:16>(v13250)
  t837 = extract<15:8>(v13250)
  t838 = extract<7:0>(v13417)
  t839 = (0x2 * extract<7:0>(v13417))
  t840 = (0x3 * extract<7:0>(v13417))
  t841 = (0x4 * extract<7:0>(v13417))
  t842 = (0x5 * extract<7:0>(v13417))
  t843 = (0x6 * extract<7:0>(v13417))
  t844 = (0x7 * extract<7:0>(v13417))
  t845 = (0x8 * extract<7:0>(v13417))
  t846 = (0x9 * extract<7:0>(v13417))
  t847 = (0xa * extract<7:0>(v13417))
  t848 = (0xb * extract<7:0>(v13417))
  t849 = (0xc * extract<7:0>(v13417))
  t850 = (0xd * extract<7:0>(v13417))
  t851 = (0xe * extract<7:0>(v13417))
  t852 = (0xf * extract<7:0>(v13417))
  t853 = (0x10 * extract<7:0>(v13417))
  t854 = (0x11 * extract<7:0>(v13417))
  t855 = (0x12 * extract<7:0>(v13417))
  t856 = (0x13 * extract<7:0>(v13417))
  t857 = (0x14 * extract<7:0>(v13417))
  t858 = (0x15 * extract<7:0>(v13417))
  t859 = (0x16 * extract<7:0>(v13417))
  t860 = (0x17 * extract<7:0>(v13417))
  t861 = (0x18 * extract<7:0>(v13417))
  t862 = (0x19 * extract<7:0>(v13417))
  t863 = (0x1a * extract<7:0>(v13417))
  t864 = (0x1b * extract<7:0>(v13417))
  t865 = (0x1c * extract<7:0>(v13417))
  t866 = (0x1d * extract<7:0>(v13417))
  t867 = (0x1e * extract<7:0>(v13417))
  t868 = (0x1f * extract<7:0>(v13417))
  t869 = (0x20 * extract<7:0>(v13417))
  t870 = (0x21 * extract<7:0>(v13417))
  t871 = (0x22 * extract<7:0>(v13417))
  t872 = (0x23 * extract<7:0>(v13417))
  t873 = (0x24 * extract<7:0>(v13417))
  t874 = (0x25 * extract<7:0>(v13417))
  t875 = (0x26 * extract<7:0>(v13417))
  t876 = (0x27 * extract<7:0>(v13417))
  t877 = (0x28 * extract<7:0>(v13417))
  t878 = (0x29 * extract<7:0>(v13417))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a62f8e: mov rax, qword ptr [r12]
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

    // 0x141c3cb41: add r10, rsi
    r10 = v2964;

    // 0x141c3cb55: mov rcx, r9
    rcx = v2932;

    // 0x141c3cb76: mov r8, rdi
    r8 = v2867;

    // 0x141c3cb79: add r10, rsi
    r10 = v3043;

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

    // 0x141c3cbad: sub rcx, r9
    rcx = t2;

    // 0x141c3cbba: add rsi, rcx
    rsi = t3;

    // 0x141c3cbc1: add r9, r10
    r9 = t4;

    // 0x141c3cbc4: add r9, rsi
    r9 = v3145;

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
    r8 = t5;

    // 0x141c3cc69: add rcx, qword ptr [r12 + 0x120]
    rcx = t6;

    // 0x141c3cc8c: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141c3cc94: add rcx, r8
    rcx = t7;

    // 0x141c3ccb8: add r10, rdi
    r10 = v3262;

    // 0x141c3cce3: mov r10, rsi
    r10 = v3502;

    // 0x141c3ccfd: sub rcx, rdi
    rcx = v3534;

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

    // 0x141c3cdac: mov r13, r8
    r13 = v3605;

    // 0x141c3cdba: mov r12, r8
    r12 = v3605;

    // 0x141c3cdfc: mov rdx, r8
    rdx = v3605;

    // 0x141c3ce69: sub rcx, rdi
    rcx = v3647;

    // 0x141c3ce6c: add rdi, rsi
    rdi = v3637;

    // 0x141c3ce7f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3502;

    // 0x141c3ce87: add rax, rcx
    rax = v4035;

    // 0x141c3ce9b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3002;

    // 0x141c3ceaf: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2835;

    // 0x141c3ceb6: or rdx, rsi
    rdx = v4105;

    // 0x141c3ceb9: imul rdx, rax
    rdx = v4097;

    // 0x141c3cecb: mov r8, qword ptr [rbp - 0x68]
    r8 = v3072;

    // 0x141c3cecf: mov rdi, r8
    rdi = v4128;

    // 0x141c3ced2: xor rdi, rax
    rdi = t8;

    // 0x141c3ced5: imul rdi, rax
    rdi = t9;

    // 0x141c3ced9: mov rcx, rdi
    rcx = v4139;

    // 0x141c3cedc: shr rcx, 0x3c
    rcx = t10;

    // 0x141c3cee0: mov rsi, rdi
    rsi = v4139;

    // 0x141c3cee3: shr rsi, 0x20
    rsi = t11;

    // 0x141c3cee7: shr rsi, cl
    rsi = t12;

    // 0x141c3cef4: xor rsi, rdi
    rsi = t13;

    // 0x141c3cef7: imul rsi, rax
    rsi = t14;

    // 0x141c3cf05: mov rdi, r8
    rdi = v4128;

    // 0x141c3cf08: mov r9, r8
    r9 = v4128;

    // 0x141c3cf0b: xor rdi, rax
    rdi = t15;

    // 0x141c3cf0e: imul rdi, rax
    rdi = t16;

    // 0x141c3cf12: mov rcx, rdi
    rcx = v4211;

    // 0x141c3cf15: shr rcx, 0x3c
    rcx = t17;

    // 0x141c3cf19: mov rdx, rdi
    rdx = v4211;

    // 0x141c3cf1c: shr rdx, 0x20
    rdx = t18;

    // 0x141c3cf20: shr rdx, cl
    rdx = t19;

    // 0x141c3cf23: xor rdx, rdi
    rdx = t20;

    // 0x141c3cf26: imul rdx, rax
    rdx = t21;

    // 0x141c3cf2a: xor rsi, rdx
    rsi = t22;

    // 0x141c3cf37: add rax, rsi
    rax = t23;

    // 0x141c3cf44: xor r8, rdi
    r8 = t24;

    // 0x141c3cf47: imul r8, rdi
    r8 = t25;

    // 0x141c3cf4b: mov rcx, r8
    rcx = v4277;

    // 0x141c3cf4e: shr rcx, 0x3c
    rcx = t26;

    // 0x141c3cf52: mov rsi, r8
    rsi = v4277;

    // 0x141c3cf55: shr rsi, 0x20
    rsi = t27;

    // 0x141c3cf59: shr rsi, cl
    rsi = t28;

    // 0x141c3cf5c: xor rsi, r8
    rsi = t29;

    // 0x141c3cf5f: imul rsi, rdi
    rsi = t30;

    // 0x141c3cf63: xor rsi, rdx
    rsi = t31;

    // 0x141c3cf70: mov r8, r9
    r8 = v4202;

    // 0x141c3cf73: mov r10, r9
    r10 = v4202;

    // 0x141c3cf76: xor r8, rdi
    r8 = t32;

    // 0x141c3cf79: imul r8, rdi
    r8 = t33;

    // 0x141c3cf7d: mov rcx, r8
    rcx = v4337;

    // 0x141c3cf80: shr rcx, 0x3c
    rcx = t34;

    // 0x141c3cf84: mov r9, r8
    r9 = v4337;

    // 0x141c3cf87: shr r9, 0x20
    r9 = t35;

    // 0x141c3cf8b: shr r9, cl
    r9 = t36;

    // 0x141c3cf98: xor rcx, rsi
    rcx = t37;

    // 0x141c3cf9b: xor r9, r8
    r9 = t38;

    // 0x141c3cf9e: imul r9, rdi
    r9 = t39;

    // 0x141c3cfa2: xor r9, rdx
    r9 = t40;

    // 0x141c3cfaf: xor rdi, r9
    rdi = t41;

    // 0x141c3cfc0: or rdi, rcx
    rdi = t42;

    // 0x141c3cfc3: sete sil
    rsi = t43;

    // 0x141c3cfd1: mov r8, r10
    r8 = v4328;

    // 0x141c3cfd4: xor r8, rdi
    r8 = t44;

    // 0x141c3cfd7: imul r8, rdi
    r8 = t45;

    // 0x141c3cfdb: mov rcx, r8
    rcx = v4450;

    // 0x141c3cfde: shr rcx, 0x3c
    rcx = t46;

    // 0x141c3cfe2: mov r9, r8
    r9 = v4450;

    // 0x141c3cfe5: shr r9, 0x20
    r9 = t47;

    // 0x141c3cfe9: shr r9, cl
    r9 = t48;

    // 0x141c3cfec: xor r9, r8
    r9 = t49;

    // 0x141c3cfef: imul r9, rdi
    r9 = t50;

    // 0x141c3cff3: xor r9, rdx
    r9 = t51;

    // 0x141c3d006: sete r8b
    r8 = t52;

    // 0x141c3d00a: and r8d, esi
    r8 = t53;

    // 0x141c3d00d: imul r8, rax
    r8 = t54;

    // 0x141c3d011: mov r11, qword ptr [rbp - 0x88]
    r11 = v2673;

    // 0x141c3d018: mov r14, qword ptr [r11 + 0x50]
    r14 = v2054;

    // 0x141c3d026: mov rsi, r14
    rsi = v4530;

    // 0x141c3d029: xor rsi, rdx
    rsi = t55;

    // 0x141c3d02c: imul rsi, rdx
    rsi = t56;

    // 0x141c3d030: mov rcx, rsi
    rcx = v4543;

    // 0x141c3d033: shr rcx, 0x3c
    rcx = t57;

    // 0x141c3d037: mov rax, rsi
    rax = v4543;

    // 0x141c3d03a: shr rax, 0x20
    rax = t58;

    // 0x141c3d03e: shr rax, cl
    rax = t59;

    // 0x141c3d041: xor rax, rsi
    rax = t60;

    // 0x141c3d04e: mov rdi, r14
    rdi = v4530;

    // 0x141c3d051: xor rdi, rsi
    rdi = t61;

    // 0x141c3d054: imul rdi, rsi
    rdi = t62;

    // 0x141c3d058: mov rcx, rdi
    rcx = v4590;

    // 0x141c3d05b: shr rcx, 0x3c
    rcx = t63;

    // 0x141c3d05f: mov r9, rdi
    r9 = v4590;

    // 0x141c3d062: shr r9, 0x20
    r9 = t64;

    // 0x141c3d066: shr r9, cl
    r9 = t65;

    // 0x141c3d069: imul rax, rdx
    rax = t66;

    // 0x141c3d06d: xor r9, rdi
    r9 = t67;

    // 0x141c3d070: imul r9, rsi
    r9 = t68;

    // 0x141c3d080: mov r12, r15
    r12 = v2807;

    // 0x141c3d083: mov r10, qword ptr [rbp - 0x20]
    r10 = v2886;

    // 0x141c3d09b: sub rdx, r8
    rdx = t69;

    // 0x141c3d09e: add rdx, 0x27b19
    rdx = t70;

    // 0x141c3d0a5: imul rdx, rcx
    rdx = v4681;

    // 0x141c3d0a9: xor r9, rax
    r9 = t71;

    // 0x141c3d0b6: xor rdi, r9
    rdi = t72;

    // 0x141c3d0c7: mov r9, r14
    r9 = v4530;

    // 0x141c3d0ca: xor r9, rsi
    r9 = t73;

    // 0x141c3d0cd: imul r9, rsi
    r9 = t74;

    // 0x141c3d0d1: mov rcx, r9
    rcx = v4724;

    // 0x141c3d0d4: shr rcx, 0x3c
    rcx = t75;

    // 0x141c3d0d8: mov r13, r9
    r13 = v4724;

    // 0x141c3d0db: shr r13, 0x20
    r13 = t76;

    // 0x141c3d0df: shr r13, cl
    r13 = t77;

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
    r13 = t78;

    // 0x141c3d14f: imul r13, rsi
    r13 = t79;

    // 0x141c3d153: xor r13, rax
    r13 = t80;

    // 0x141c3d160: xor r15, r13
    r15 = t81;

    // 0x141c3d171: mov r9, r14
    r9 = v4530;

    // 0x141c3d174: xor r9, rsi
    r9 = t82;

    // 0x141c3d177: imul r9, rsi
    r9 = t83;

    // 0x141c3d17b: mov rcx, r9
    rcx = v4894;

    // 0x141c3d17e: shr rcx, 0x3c
    rcx = t84;

    // 0x141c3d182: mov r13, r9
    r13 = v4894;

    // 0x141c3d185: shr r13, 0x20
    r13 = t85;

    // 0x141c3d189: shr r13, cl
    r13 = t86;

    // 0x141c3d196: mov r11, qword ptr [rbp - 0x38]
    r11 = v3053;

    // 0x141c3d1a0: xor r13, r9
    r13 = t87;

    // 0x141c3d1a3: imul r13, rsi
    r13 = t88;

    // 0x141c3d1a7: xor r13, rax
    r13 = t89;

    // 0x141c3d1b4: xor rcx, r13
    rcx = t90;

    // 0x141c3d1bb: or r15, rdi
    r15 = t91;

    // 0x141c3d1be: or r15, rcx
    r15 = t92;

    // 0x141c3d1c6: sete cl
    rcx = t93;

    // 0x141c3d1c9: and ecx, r10d
    rcx = t94;

    // 0x141c3d1cc: mov r9, rcx
    r9 = v4979;

    // 0x141c3d1dd: xor r14, rsi
    r14 = t95;

    // 0x141c3d1e0: imul r14, rsi
    r14 = t96;

    // 0x141c3d1e4: mov rcx, r14
    rcx = v5008;

    // 0x141c3d1e7: shr rcx, 0x3c
    rcx = t97;

    // 0x141c3d1eb: mov rdi, r14
    rdi = v5008;

    // 0x141c3d1ee: shr rdi, 0x20
    rdi = t98;

    // 0x141c3d1f2: shr rdi, cl
    rdi = t99;

    // 0x141c3d1f5: xor rdi, r14
    rdi = t100;

    // 0x141c3d1f8: imul rdi, rsi
    rdi = t101;

    // 0x141c3d1fc: xor rdi, rax
    rdi = t102;

    // 0x141c3d1ff: add rdx, r8
    rdx = t103;

    // 0x141c3d202: sub rdi, rdx
    rdi = t104;

    // 0x141c3d20f: add rax, rdi
    rax = t105;

    // 0x141c3d212: imul rax, r9
    rax = t106;

    // 0x141c3d216: mov rdi, rax
    rdi = v5081;

    // 0x141c3d223: mov rsi, rbx
    rsi = v4781;

    // 0x141c3d22d: mov rcx, rsi
    rcx = v5098;

    // 0x141c3d234: mov r14, rsi
    r14 = v5098;

    // 0x141c3d23e: add rdi, rdx
    rdi = t107;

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
    rdi = t108;

    // 0x141c3d33c: mov rdx, rbx
    rdx = v4781;

    // 0x141c3d346: mov rcx, rdx
    rcx = v5432;

    // 0x141c3d34d: mov rsi, rdx
    rsi = v5432;

    // 0x141c3d368: mov rax, rsi
    rax = v5472;

    // 0x141c3d36b: sub rax, r8
    rax = t109;

    // 0x141c3d375: sub rax, rdi
    rax = v5492;

    // 0x141c3d382: add r14, rax
    r14 = t110;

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

    // 0x141c3d3f6: add rdx, r8
    rdx = v5135;

    // 0x141c3d403: sub rsi, rdx
    rsi = t111;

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
    r13 = t112;

    // 0x141c3d531: sub r13, rdi
    r13 = v5991;

    // 0x141c3d534: sub r13, r14
    r13 = v5999;

    // 0x141c3d537: sub r13, rsi
    r13 = v6007;

    // 0x141c3d544: add rax, r13
    rax = t113;

    // 0x141c3d547: add rdx, qword ptr [rbp - 0x40]
    rdx = t114;

    // 0x141c3d54b: add rdx, rsi
    rdx = v6033;

    // 0x141c3d558: add rsi, rdx
    rsi = t115;

    // 0x141c3d56e: add rsi, rax
    rsi = v6051;

    // 0x141c3d575: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3051;

    // 0x141c3d58d: mov al, byte ptr [rbp - 2]
    rax = t116;

    // 0x141c3d590: or al, byte ptr [rbp - 3]
    rax = t117;

    // 0x141c3d593: mov cl, byte ptr [rbp - 1]
    rcx = t118;

    // 0x141c3d59a: or cl, dil
    rcx = t118;

    // 0x141c3d59d: or cl, al
    rcx = t119;

    // 0x141c3d59f: mov r15, qword ptr [rbp - 0xb8]
    r15 = v4768;

    // 0x141c3d5a6: sub r15, r8
    r15 = t120;

    // 0x141c3d5a9: mov rax, r8
    rax = v5747;

    // 0x141c3d5b8: and cl, bl
    rcx = t121;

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
    rdi = v6206;

    // 0x141c3d5d2: or rdi, r10
    rdi = v6075;

    // 0x141c3d5d5: mov r8, qword ptr [rbp - 0x90]
    r8 = v4653;

    // 0x141c3d5dc: or r8, qword ptr [rbp - 0x38]
    r8 = t122;

    // 0x141c3d5e0: or r8, rdi
    r8 = v6224;

    // 0x141c3d5e3: movzx r9d, cl
    r9 = t123;

    // 0x141c3d5e7: or rdi, r9
    rdi = v6240;

    // 0x141c3d5ea: or r9, r14
    r9 = v6240;

    // 0x141c3d5ed: or r9, r11
    r9 = v6249;

    // 0x141c3d5f0: mov r11, r9
    r11 = v6256;

    // 0x141c3d5f3: mov rbx, r15
    rbx = v6161;

    // 0x141c3d5f6: imul r11, r15
    r11 = t124;

    // 0x141c3d5fa: sub rsi, r11
    rsi = t125;

    // 0x141c3d607: add r13, rsi
    r13 = t126;

    // 0x141c3d60a: lea rsi, [r11 + rax]
    rsi = t127;

    // 0x141c3d60e: sub rbx, r11
    rbx = t128;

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
    rax = t129;

    // 0x141c3d66e: or rdx, qword ptr [rbp - 0xa0]
    rdx = v2835;

    // 0x141c3d684: mov rax, qword ptr [rbp - 0x98]
    rax = v3562;

    // 0x141c3d68f: or rdx, r14
    rdx = v6435;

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
    rax = t130;

    // 0x141c3d6f1: imul r8, rax
    r8 = t131;

    // 0x141c3d6f5: add r8, rcx
    r8 = t132;

    // 0x141c3d6ff: imul r11, qword ptr [rbp - 0x110]
    r11 = v3352;

    // 0x141c3d707: add r11, rsi
    r11 = t133;

    // 0x141c3d711: mov r12, r15
    r12 = v6331;

    // 0x141c3d714: mov rax, qword ptr [rbp - 0x108]
    rax = v3373;

    // 0x141c3d71b: add rax, qword ptr [rbp - 0x68]
    rax = t134;

    // 0x141c3d71f: imul rdi, rax
    rdi = t135;

    // 0x141c3d72d: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3181;

    // 0x141c3d737: add rdi, rsi
    rdi = t136;

    // 0x141c3d74b: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4809;

    // 0x141c3d75a: mov r11, qword ptr [rbp - 0xe8]
    r11 = v4796;

    // 0x141c3d764: mov al, byte ptr [rbp - 0x58]
    rax = t137;

    // 0x141c3d767: and al, byte ptr [rbp - 0xc]
    rax = t137;

    // 0x141c3d76a: and al, byte ptr [rbp - 0x28]
    rax = t137;

    // 0x141c3d770: mov rax, qword ptr [rbp - 0x48]
    rax = v3502;

    // 0x141c3d77c: mov r10, qword ptr [rbp - 0x78]
    r10 = v4649;

    // 0x141c3d785: mov r15b, byte ptr [rbp - 1]
    r15 = t138;

    // 0x141c3d789: or r15b, byte ptr [rbp - 2]
    r15 = t139;

    // 0x141c3d78d: mov al, byte ptr [rbp - 3]
    rax = t140;

    // 0x141c3d790: or al, byte ptr [rbp - 4]
    rax = t140;

    // 0x141c3d793: or al, r15b
    rax = t141;

    // 0x141c3d796: and al, byte ptr [rbp - 0x60]
    rax = t142;

    // 0x141c3d79c: movzx eax, al
    rax = t143;

    // 0x141c3d79f: or rax, rdx
    rax = v6784;

    // 0x141c3d7a2: imul r11, rax
    r11 = t144;

    // 0x141c3d7a6: mul r13
    rax = t145;
    rdx = t146;

    // 0x141c3d7a9: add rdx, r11
    rdx = t147;

    // 0x141c3d7ac: add rax, rdi
    rax = t148;

    // 0x141c3d7af: adc rdx, r8
    rdx = t149;

    // 0x141c3d7d2: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3394;

    // 0x141c3d7d9: imul r9, rdi
    r9 = t150;

    // 0x141c3d7dd: sub rax, r9
    rax = t151;

    // 0x141c3d7ea: add rdx, rax
    rdx = t152;

    // 0x141c3d7ed: mov rax, rdi
    rax = v6865;

    // 0x141c3d7f0: sub rax, r9
    rax = t153;

    // 0x141c3d7f3: add r9, rsi
    r9 = t154;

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
    rcx = t155;

    // 0x141c3d87a: sub r8, rcx
    r8 = t156;

    // 0x141c3d887: add rdx, r8
    rdx = t157;

    // 0x141c3d88f: sub r8, rdx
    r8 = v7025;

    // 0x141c3d89c: add rsi, r8
    rsi = t158;

    // 0x141c3d8a3: sub r8, rsi
    r8 = v7047;

    // 0x141c3d8b0: add rdi, r8
    rdi = t159;

    // 0x141c3d8b7: sub r8, rdi
    r8 = v7069;

    // 0x141c3d8ba: mov r9, r8
    r9 = v7091;

    // 0x141c3d8c7: add r8, r9
    r8 = t160;

    // 0x141c3d8d2: add rax, rcx
    rax = t161;

    // 0x141c3d8d5: add rax, rdx
    rax = v7123;

    // 0x141c3d8d8: add rax, rsi
    rax = v7131;

    // 0x141c3d8db: add rax, rdi
    rax = v7139;

    // 0x141c3d8de: add rax, r8
    rax = v7147;

    // 0x141c3d8eb: add rcx, rax
    rcx = t162;

    // 0x141c3d8ee: add rcx, qword ptr [rbp - 0x30]
    rcx = t163;

    // 0x141c3d8f9: pop rbp
    rbp = v2057;

    // 0x1403c68b6: mov rsp, r12
    rsp = v6618;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6323;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6409;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6541;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6576;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6599;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6646;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t164;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6935;

    // 0x14038d2f8: pop rax
    rax = v7239;

    // 0x14038d313: pop rax
    rax = v7508;

    // 0x14038d3d5: pop rbx
    rbx = v7257;

    // 0x14038d3d6: pop rax
    rax = v7555;

    // 0x1414e58c8: mov rax, qword ptr [r12 + 0xb8]
    rax = v7617;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v7933;

    // 0x14038efcd: mov rsp, r12
    rsp = v7900;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t165;
    zmm0 = t166;
    zmm0 = t167;
    zmm0 = t168;
    zmm0 = t169;
    zmm0 = t170;
    zmm0 = t171;
    zmm0 = t172;
    zmm0 = t173;
    zmm0 = t174;

    // 0x14038f004: mov r12, rsp
    r12 = v7973;

    // 0x14274adb4: mov rcx, qword ptr [r12]
    rcx = v7207;

    // 0x14274adbd: mov rsi, qword ptr [r12 + 0x48]
    rsi = v7219;

    // 0x14274adc2: mov rdi, qword ptr [r12 + 0x80]
    rdi = v7227;

    // 0x14274adda: mov r9, qword ptr [r12 + 0xf8]
    r9 = v7243;

    // 0x14274ade2: mov r10, qword ptr [r12 + 0x148]
    r10 = v7630;

    // 0x14274adea: mov r11, qword ptr [r12 + 0x150]
    r11 = v7259;

    // 0x14274adf2: mov rbx, qword ptr [r12 + 0x168]
    rbx = v7264;

    // 0x14274ae3d: xor rsi, rcx
    rsi = t175;

    // 0x14274ae4a: and rdi, rsi
    rdi = t176;

    // 0x14274ae66: shr rsi, 0x2a
    rsi = t177;

    // 0x14049046e: mov rsp, r12
    rsp = v8948;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v9101;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v7213;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v8985;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v7227;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v7237;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v9053;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v7241;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v8967;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v7249;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v7630;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v7259;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = t178;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v9152;

    // 0x14038d2f8: pop rax
    rax = v9225;

    // 0x14038d313: pop rax
    rax = v9494;

    // 0x14038d3d5: pop rbx
    rbx = v9243;

    // 0x14038d3d6: pop rax
    rax = v9541;

    // 0x141f44a01: mov rax, qword ptr [r12 + 0xb8]
    rax = v9603;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9919;

    // 0x14038efcd: mov rsp, r12
    rsp = v9886;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t179;
    zmm0 = t180;
    zmm0 = t181;
    zmm0 = t182;
    zmm0 = t183;
    zmm0 = t184;
    zmm0 = t185;
    zmm0 = t186;
    zmm0 = t187;
    zmm0 = t188;

    // 0x14038f004: mov r12, rsp
    r12 = v9959;

    // 0x140063504: mov rcx, qword ptr [r12 + 0x80]
    rcx = v9213;

    // 0x14006351c: mov rsi, qword ptr [r12 + 0x150]
    rsi = v9245;

    // 0x140063524: mov rdi, qword ptr [r12 + 0x168]
    rdi = v9250;

    // 0x14006352c: shl rdi, 0x2a
    rdi = t189;

    // 0x140063530: or rdi, qword ptr [r12]
    rdi = t190;

    // 0x140063577: xor r9, rdi
    r9 = t191;

    // 0x140394d5d: mov rsp, r12
    rsp = v10934;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v11069;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v9205;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v11023;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v11025;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v11109;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v9227;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v9229;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v9235;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v9616;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v10999;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = t192;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v11023;

    // 0x14038d2f8: pop rax
    rax = v11205;

    // 0x14038d313: pop rax
    rax = v11474;

    // 0x14038d3d5: pop rbx
    rbx = v11223;

    // 0x14038d3d6: pop rax
    rax = v11521;

    // 0x1400df799: mov rax, qword ptr [r12 + 0xb8]
    rax = v11583;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v11899;

    // 0x14038efcd: mov rsp, r12
    rsp = v11866;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t193;
    zmm0 = t194;
    zmm0 = t195;
    zmm0 = t196;
    zmm0 = t197;
    zmm0 = t198;
    zmm0 = t199;

    // 0x14038f004: mov r12, rsp
    r12 = v11939;

    // 0x1417c318e: mov rdx, qword ptr [r12 + 0x28]
    rdx = v11179;

    // 0x1417c3198: mov rdi, qword ptr [r12 + 0x48]
    rdi = v11185;

    // 0x1417c31bd: mov r10, qword ptr [r12 + 0xf0]
    r10 = v11207;

    // 0x1417c31c5: mov r11, qword ptr [r12 + 0xf8]
    r11 = v11209;

    // 0x1417c31cd: mov r14, qword ptr [r12 + 0x118]
    r14 = v11215;

    // 0x1417c31d5: mov r15, qword ptr [r12 + 0x148]
    r15 = v11596;

    // 0x1417c3243: xor rdi, rdx
    rdi = t200;

    // 0x1417c3275: pop rbp
    rbp = v11215;

    // 0x14044baf9: mov rsp, r12
    rsp = v12911;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v13112;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v11179;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x600000000400;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v11185;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v12944;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v13073;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v11207;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v11209;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v12942;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v11596;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = t201;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v13257;

    // 0x1401b0888: mov rdi, rcx
    rdi = v13200;

    // 0x1401b0895: mov rdx, rcx
    rdx = v13200;

    // 0x1401b0898: imul rdx, rax
    rdx = t202;

    // 0x1401b089c: mov rbx, rdx
    rbx = v13331;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t203;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v13331;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t204;

    // 0x1401b08aa: shr rbx, cl
    rbx = t205;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t206;

    // 0x1401b08b0: imul rbx, rax
    rbx = t207;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t208;

    // 0x1401b08c1: imul rax, rbx
    rax = t209;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t210;

    // 0x1401b08d2: xor rcx, rax
    rcx = t211;

    // 0x1401b08df: imul rax, rbx
    rax = t212;

    // 0x1401b08ed: xor r8, rax
    r8 = t213;

    // 0x1401b08fa: imul rax, rbx
    rax = t214;

    // 0x1401b0905: sub r9, rax
    r9 = t215;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fedd8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t216;
    *(uint8_t*)0x7fff001fee4e = t217;
    *(uint8_t*)0x7fff001fee4d = t218;
    *(uint8_t*)0x7fff001fee4c = t219;
    *(uint8_t*)0x7fff001fee4b = t220;
    *(uint8_t*)0x7fff001fee4a = t221;
    *(uint8_t*)0x7fff001fee49 = t222;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t223;
    *(uint8_t*)0x7fff001fee76 = t224;
    *(uint8_t*)0x7fff001fee75 = t225;
    *(uint8_t*)0x7fff001fee74 = t226;
    *(uint8_t*)0x7fff001fee73 = t227;
    *(uint8_t*)0x7fff001fee72 = t228;
    *(uint8_t*)0x7fff001fee71 = t229;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t230;
    *(uint8_t*)0x7fff001fee96 = t231;
    *(uint8_t*)0x7fff001fee95 = t232;
    *(uint8_t*)0x7fff001fee94 = t233;
    *(uint8_t*)0x7fff001fee93 = t234;
    *(uint8_t*)0x7fff001fee92 = t235;
    *(uint8_t*)0x7fff001fee91 = t236;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t237;
    *(uint8_t*)0x7fff001feece = t238;
    *(uint8_t*)0x7fff001feecd = t239;
    *(uint8_t*)0x7fff001feecc = t240;
    *(uint8_t*)0x7fff001feecb = t241;
    *(uint8_t*)0x7fff001feeca = t242;
    *(uint8_t*)0x7fff001feec9 = t243;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t244;
    *(uint8_t*)0x7fff001fee26 = t245;
    *(uint8_t*)0x7fff001fee25 = t246;
    *(uint8_t*)0x7fff001fee24 = t247;
    *(uint8_t*)0x7fff001fee23 = t248;
    *(uint8_t*)0x7fff001fee22 = t249;
    *(uint8_t*)0x7fff001fee21 = t250;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t251;
    *(uint8_t*)0x7fff001fef2e = t252;
    *(uint8_t*)0x7fff001fef2d = t253;
    *(uint8_t*)0x7fff001fef2c = t254;
    *(uint8_t*)0x7fff001fef2b = t255;
    *(uint8_t*)0x7fff001fef2a = t256;
    *(uint8_t*)0x7fff001fef29 = t257;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t258;
    *(uint8_t*)0x7fff001fef3e = t259;
    *(uint8_t*)0x7fff001fef3d = t260;
    *(uint8_t*)0x7fff001fef3c = t261;
    *(uint8_t*)0x7fff001fef3b = t262;
    *(uint8_t*)0x7fff001fef3a = t263;
    *(uint8_t*)0x7fff001fef39 = t264;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t265;
    *(uint8_t*)0x7fff001fef46 = t266;
    *(uint8_t*)0x7fff001fef45 = t267;
    *(uint8_t*)0x7fff001fef44 = t268;
    *(uint8_t*)0x7fff001fef43 = t269;
    *(uint8_t*)0x7fff001fef42 = t270;
    *(uint8_t*)0x7fff001fef41 = t271;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t272;
    *(uint8_t*)0x7fff001fef66 = t273;
    *(uint8_t*)0x7fff001fef65 = t274;
    *(uint8_t*)0x7fff001fef64 = t275;
    *(uint8_t*)0x7fff001fef63 = t276;
    *(uint8_t*)0x7fff001fef62 = t277;
    *(uint8_t*)0x7fff001fef61 = t278;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t279;
    *(uint8_t*)0x7fff001fef96 = t280;
    *(uint8_t*)0x7fff001fef95 = t281;
    *(uint8_t*)0x7fff001fef94 = t282;
    *(uint8_t*)0x7fff001fef93 = t283;
    *(uint8_t*)0x7fff001fef92 = t284;
    *(uint8_t*)0x7fff001fef91 = t285;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t286;
    *(uint8_t*)0x7fff001fef9e = t287;
    *(uint8_t*)0x7fff001fef9d = t288;
    *(uint8_t*)0x7fff001fef9c = t289;
    *(uint8_t*)0x7fff001fef9b = t290;
    *(uint8_t*)0x7fff001fef9a = t291;
    *(uint8_t*)0x7fff001fef99 = t292;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t293;
    *(uint8_t*)0x7fff001fefb6 = t294;
    *(uint8_t*)0x7fff001fefb5 = t295;
    *(uint8_t*)0x7fff001fefb4 = t296;
    *(uint8_t*)0x7fff001fefb3 = t297;
    *(uint8_t*)0x7fff001fefb2 = t298;
    *(uint8_t*)0x7fff001fefb1 = t299;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14042e5fe: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a62f9f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a62fad: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142a62fc2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141c3ca86: push rbp
    *(uint8_t*)0x7fff001fee37 = t272;
    *(uint8_t*)0x7fff001fee36 = t273;
    *(uint8_t*)0x7fff001fee35 = t274;
    *(uint8_t*)0x7fff001fee34 = t275;
    *(uint8_t*)0x7fff001fee33 = t276;
    *(uint8_t*)0x7fff001fee32 = t277;
    *(uint8_t*)0x7fff001fee31 = t278;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c3caba: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe1e67f5c7b972571;

    // 0x141c3cac1: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v2835;

    // 0x141c3cad4: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe1e67f5c7b972572;

    // 0x141c3caf0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2160b5de603aad08;

    // 0x141c3cafa: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2886;

    // 0x141c3cb08: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2160b5de603aad07;

    // 0x141c3cb44: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2972;

    // 0x141c3cb5b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3002;

    // 0x141c3cb7c: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3053;

    // 0x141c3cb91: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t300;
    *(uint8_t*)0x7fff001fedce = t301;
    *(uint8_t*)0x7fff001fedcd = t302;
    *(uint8_t*)0x7fff001fedcc = t303;
    *(uint8_t*)0x7fff001fedcb = t304;
    *(uint8_t*)0x7fff001fedca = t305;
    *(uint8_t*)0x7fff001fedc9 = t306;
    *(uint64_t*)0x7fff001fedc8 = v3072;

    // 0x141c3cb9c: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3099;

    // 0x141c3cbc7: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t307;
    *(uint8_t*)0x7fff001fee06 = t308;
    *(uint8_t*)0x7fff001fee05 = t309;
    *(uint8_t*)0x7fff001fee04 = t310;
    *(uint8_t*)0x7fff001fee03 = t311;
    *(uint8_t*)0x7fff001fee02 = t312;
    *(uint8_t*)0x7fff001fee01 = t313;
    *(uint64_t*)0x7fff001fee00 = v3153;

    // 0x141c3cbde: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v3181;

    // 0x141c3cc2f: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v3051;

    // 0x141c3cc46: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v3303;

    // 0x141c3cc62: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t314;
    *(uint8_t*)0x7fff001fed36 = t315;
    *(uint8_t*)0x7fff001fed35 = t316;
    *(uint8_t*)0x7fff001fed34 = t317;
    *(uint8_t*)0x7fff001fed33 = t318;
    *(uint8_t*)0x7fff001fed32 = t319;
    *(uint8_t*)0x7fff001fed31 = t320;
    *(uint64_t*)0x7fff001fed30 = v3333;

    // 0x141c3cc71: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t321;
    *(uint8_t*)0x7fff001fed26 = t322;
    *(uint8_t*)0x7fff001fed25 = t323;
    *(uint8_t*)0x7fff001fed24 = t324;
    *(uint8_t*)0x7fff001fed23 = t325;
    *(uint8_t*)0x7fff001fed22 = t326;
    *(uint8_t*)0x7fff001fed21 = t327;
    *(uint64_t*)0x7fff001fed20 = v3352;

    // 0x141c3cc85: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v3373;

    // 0x141c3cc97: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t328;
    *(uint8_t*)0x7fff001fed16 = t329;
    *(uint8_t*)0x7fff001fed15 = t330;
    *(uint8_t*)0x7fff001fed14 = t331;
    *(uint8_t*)0x7fff001fed13 = t332;
    *(uint8_t*)0x7fff001fed12 = t333;
    *(uint8_t*)0x7fff001fed11 = t334;
    *(uint64_t*)0x7fff001fed10 = v3394;

    // 0x141c3ccad: mov dword ptr [rbp - 0xc], ecx
    *(uint32_t*)0x7fff001fee24 = 0x5f4d4041;

    // 0x141c3ccb4: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v2924;

    // 0x141c3ccbb: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3452;

    // 0x141c3ccc9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8815180c143b63a3;

    // 0x141c3ccdc: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8815180c143b63a4;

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
    *(bytes<0>*)<sym> = t335;

    // 0x141c3d00a: and r8d, esi
    *(bytes<0>*)<sym> = t336;

    // 0x141c3d08a: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4653;

    // 0x141c3d0b9: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t337;
    *(uint8_t*)0x7fff001fee2d = t337;

    // 0x141c3d0e8: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v4755;

    // 0x141c3d0f0: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t338;
    *(uint8_t*)0x7fff001fed7e = t339;
    *(uint8_t*)0x7fff001fed7d = t340;
    *(uint8_t*)0x7fff001fed7c = t341;
    *(uint8_t*)0x7fff001fed7b = t342;
    *(uint8_t*)0x7fff001fed7a = t343;
    *(uint8_t*)0x7fff001fed79 = t344;
    *(uint64_t*)0x7fff001fed78 = v4768;

    // 0x141c3d102: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t345;
    *(uint8_t*)0x7fff001fed5e = t346;
    *(uint8_t*)0x7fff001fed5d = t347;
    *(uint8_t*)0x7fff001fed5c = t348;
    *(uint8_t*)0x7fff001fed5b = t349;
    *(uint8_t*)0x7fff001fed5a = t350;
    *(uint8_t*)0x7fff001fed59 = t351;
    *(uint64_t*)0x7fff001fed58 = v4783;

    // 0x141c3d110: mov qword ptr [rbp - 0xe8], r11
    *(uint64_t*)0x7fff001fed48 = v4796;

    // 0x141c3d11e: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v4809;

    // 0x141c3d12c: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v4822;

    // 0x141c3d148: mov qword ptr [rcx + r15], r11
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v4837;

    // 0x141c3d163: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t352;
    *(uint8_t*)0x7fff001fee2e = t352;

    // 0x141c3d1b7: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t353;
    *(uint8_t*)0x7fff001fee2f = t353;

    // 0x141c3d1c9: and ecx, r10d
    *(bytes<0>*)<sym> = t354;

    // 0x141c3d1cf: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t355;
    *(uint8_t*)0x7fff001fedfe = t356;
    *(uint8_t*)0x7fff001fedfd = t357;
    *(uint8_t*)0x7fff001fedfc = t358;
    *(uint8_t*)0x7fff001fedfb = t359;
    *(uint8_t*)0x7fff001fedfa = t360;
    *(uint8_t*)0x7fff001fedf9 = t361;
    *(uint64_t*)0x7fff001fedf8 = v4979;

    // 0x141c3d30c: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v4649;

    // 0x141c3d320: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5388;

    // 0x141c3d361: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v5472;

    // 0x141c3d36e: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t362;
    *(uint8_t*)0x7fff001fed8e = t363;
    *(uint8_t*)0x7fff001fed8d = t364;
    *(uint8_t*)0x7fff001fed8c = t365;
    *(uint8_t*)0x7fff001fed8b = t366;
    *(uint8_t*)0x7fff001fed8a = t367;
    *(uint8_t*)0x7fff001fed89 = t368;
    *(uint64_t*)0x7fff001fed88 = v5135;

    // 0x141c3d3e0: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v5631;

    // 0x141c3d409: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5682;

    // 0x141c3d41e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2d9f3616f65992d;

    // 0x141c3d429: movdqu xmmword ptr [rcx + r10], xmm0
    *(uint8_t*)0xf = 0xf0;
    *(uint8_t*)0xe = 0xf3;
    *(uint8_t*)0xd = 0xa2;
    *(uint8_t*)0xc = 0xeb;
    *(uint8_t*)0xb = 0x5c;
    *(uint8_t*)0xa = 0x80;
    *(uint8_t*)0x9 = 0x55;
    *(uint8_t*)0x8 = 0x50;
    *(uint8_t*)0x7 = 0x1c;
    *(uint8_t*)0x6 = 0x52;
    *(uint8_t*)0x5 = 0xdd;
    *(uint8_t*)0x4 = 0xc6;
    *(uint8_t*)0x3 = 0x66;
    *(uint8_t*)0x2 = 0x9f;
    *(uint8_t*)0x1 = 0x9e;
    *(uint128_t*)0x0 = 0xf0f3a2eb5c8055501c52ddc6669f9e6c;

    // 0x141c3d46d: mov dword ptr [rcx + r10], r12d
    *(uint8_t*)0x13 = 0x5f;
    *(uint8_t*)0x12 = 0x4d;
    *(uint8_t*)0x11 = 0x40;
    *(uint8_t*)0x10 = 0x41;
    *(uint32_t*)0x10 = 0x5f4d4041;

    // 0x141c3d47d: mov qword ptr [r10 + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x23;
    *(uint8_t*)0x7fff001ff009 = 0x70;
    *(uint64_t*)0x7fff001ff008 = v5802;

    // 0x141c3d495: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6c24fd6880abd8b0;

    // 0x141c3d4f2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa055b0ea3fdd1d98;

    // 0x141c3d571: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t369;
    *(uint8_t*)0x7fff001fee06 = t370;
    *(uint8_t*)0x7fff001fee05 = t371;
    *(uint8_t*)0x7fff001fee04 = t372;
    *(uint8_t*)0x7fff001fee03 = t373;
    *(uint8_t*)0x7fff001fee02 = t374;
    *(uint8_t*)0x7fff001fee01 = t375;
    *(uint64_t*)0x7fff001fee00 = v6086;

    // 0x141c3d5e3: movzx r9d, cl
    *(bytes<0>*)<sym> = t376;
    *(bytes<0>*)<sym> = t377;

    // 0x141c3d62d: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = t378;
    *(uint8_t*)0x7fff001fee46 = t379;
    *(uint8_t*)0x7fff001fee45 = t380;
    *(uint8_t*)0x7fff001fee44 = t381;
    *(uint8_t*)0x7fff001fee43 = t382;
    *(uint8_t*)0x7fff001fee42 = t383;
    *(uint8_t*)0x7fff001fee41 = t384;
    *(uint64_t*)0x7fff001fee40 = v6333;

    // 0x141c3d630: mov qword ptr [r15 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t385;
    *(uint8_t*)0x7fff001fee4e = t386;
    *(uint8_t*)0x7fff001fee4d = t387;
    *(uint8_t*)0x7fff001fee4c = t388;
    *(uint8_t*)0x7fff001fee4b = t389;
    *(uint8_t*)0x7fff001fee4a = t390;
    *(uint8_t*)0x7fff001fee49 = t391;
    *(uint64_t*)0x7fff001fee48 = v6323;

    // 0x141c3d655: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v6075;

    // 0x141c3d667: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t392;
    *(uint8_t*)0x7fff001fee76 = t393;
    *(uint8_t*)0x7fff001fee75 = t394;
    *(uint8_t*)0x7fff001fee74 = t395;
    *(uint8_t*)0x7fff001fee73 = t396;
    *(uint8_t*)0x7fff001fee72 = t397;
    *(uint8_t*)0x7fff001fee71 = t398;
    *(uint64_t*)0x7fff001fee70 = v6409;

    // 0x141c3d6d9: mov qword ptr [r15 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v6541;

    // 0x141c3d6f8: mov qword ptr [r15 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t399;
    *(uint8_t*)0x7fff001fef46 = t400;
    *(uint8_t*)0x7fff001fef45 = t401;
    *(uint8_t*)0x7fff001fef44 = t402;
    *(uint8_t*)0x7fff001fef43 = t403;
    *(uint8_t*)0x7fff001fef42 = t404;
    *(uint8_t*)0x7fff001fef41 = t405;
    *(uint64_t*)0x7fff001fef40 = v6576;

    // 0x141c3d70a: mov qword ptr [r15 + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t406;
    *(uint8_t*)0x7fff001fef66 = t407;
    *(uint8_t*)0x7fff001fef65 = t408;
    *(uint8_t*)0x7fff001fef64 = t409;
    *(uint8_t*)0x7fff001fef63 = t410;
    *(uint8_t*)0x7fff001fef62 = t411;
    *(uint8_t*)0x7fff001fef61 = t412;
    *(uint64_t*)0x7fff001fef60 = v6599;

    // 0x141c3d73a: mov qword ptr [r15 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t413;
    *(uint8_t*)0x7fff001fef9e = t414;
    *(uint8_t*)0x7fff001fef9d = t415;
    *(uint8_t*)0x7fff001fef9c = t416;
    *(uint8_t*)0x7fff001fef9b = t417;
    *(uint8_t*)0x7fff001fef9a = t418;
    *(uint8_t*)0x7fff001fef99 = t419;
    *(uint64_t*)0x7fff001fef98 = v6646;

    // 0x141c3d79c: movzx eax, al
    *(bytes<0>*)<sym> = t420;
    *(bytes<0>*)<sym> = t421;

    // 0x141c3d7b2: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t422;
    *(uint8_t*)0x7fff001fefae = t423;
    *(uint8_t*)0x7fff001fefad = t424;
    *(uint8_t*)0x7fff001fefac = t425;
    *(uint8_t*)0x7fff001fefab = t426;
    *(uint8_t*)0x7fff001fefaa = t427;
    *(uint8_t*)0x7fff001fefa9 = t428;
    *(uint64_t*)0x7fff001fefa8 = v6818;

    // 0x141c3d7ba: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t429;
    *(uint8_t*)0x7fff001fefa6 = t430;
    *(uint8_t*)0x7fff001fefa5 = t431;
    *(uint8_t*)0x7fff001fefa4 = t432;
    *(uint8_t*)0x7fff001fefa3 = t433;
    *(uint8_t*)0x7fff001fefa2 = t434;
    *(uint8_t*)0x7fff001fefa1 = t435;
    *(uint64_t*)0x7fff001fefa0 = v6810;

    // 0x141c3d80f: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t436;
    *(uint8_t*)0x7fff001fefb6 = t437;
    *(uint8_t*)0x7fff001fefb5 = t438;
    *(uint8_t*)0x7fff001fefb4 = t439;
    *(uint8_t*)0x7fff001fefb3 = t440;
    *(uint8_t*)0x7fff001fefb2 = t441;
    *(uint8_t*)0x7fff001fefb1 = t442;
    *(uint64_t*)0x7fff001fefb0 = v6935;

    // 0x141c3d83d: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6978;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t443;

    // 0x1403c68c6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x68;
    *(uint64_t*)0x7fff001feff8 = 0x1403c68ca;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t444;
    *(uint8_t*)0x7fff001fee3e = t445;
    *(uint8_t*)0x7fff001fee3d = t446;
    *(uint8_t*)0x7fff001fee3c = t447;
    *(uint8_t*)0x7fff001fee3b = t448;
    *(uint8_t*)0x7fff001fee3a = t449;
    *(uint8_t*)0x7fff001fee39 = t450;
    *(uint64_t*)0x7fff001fee38 = v7207;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t451;
    *(uint8_t*)0x7fff001fee66 = t452;
    *(uint8_t*)0x7fff001fee65 = t453;
    *(uint8_t*)0x7fff001fee64 = t454;
    *(uint8_t*)0x7fff001fee63 = t455;
    *(uint8_t*)0x7fff001fee62 = t456;
    *(uint8_t*)0x7fff001fee61 = t457;
    *(uint64_t*)0x7fff001fee60 = v7213;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v7217;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t458;
    *(uint8_t*)0x7fff001fee86 = t459;
    *(uint8_t*)0x7fff001fee85 = t460;
    *(uint8_t*)0x7fff001fee84 = t461;
    *(uint8_t*)0x7fff001fee83 = t462;
    *(uint8_t*)0x7fff001fee82 = t463;
    *(uint8_t*)0x7fff001fee81 = t464;
    *(uint64_t*)0x7fff001fee80 = v7219;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t465;
    *(uint8_t*)0x7fff001feebe = t466;
    *(uint8_t*)0x7fff001feebd = t467;
    *(uint8_t*)0x7fff001feebc = t468;
    *(uint8_t*)0x7fff001feebb = t469;
    *(uint8_t*)0x7fff001feeba = t470;
    *(uint8_t*)0x7fff001feeb9 = t471;
    *(uint64_t*)0x7fff001feeb8 = v7227;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v7239;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v7494;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v7508;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v7542;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v7555;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t472;
    *(uint8_t*)0x7fff001fee1e = t473;
    *(uint8_t*)0x7fff001fee1d = t474;
    *(uint8_t*)0x7fff001fee1c = t475;
    *(uint8_t*)0x7fff001fee1b = t476;
    *(uint8_t*)0x7fff001fee1a = t477;
    *(uint8_t*)0x7fff001fee19 = t478;
    *(uint64_t*)0x7fff001fee18 = v7257;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v7617;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t479;
    *(uint8_t*)0x7fff001fef1e = t480;
    *(uint8_t*)0x7fff001fef1d = t481;
    *(uint8_t*)0x7fff001fef1c = t482;
    *(uint8_t*)0x7fff001fef1b = t483;
    *(uint8_t*)0x7fff001fef1a = t484;
    *(uint8_t*)0x7fff001fef19 = t485;
    *(uint64_t*)0x7fff001fef18 = v7237;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v7633;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t486;
    *(uint8_t*)0x7fff001fef2e = t487;
    *(uint8_t*)0x7fff001fef2d = t488;
    *(uint8_t*)0x7fff001fef2c = t489;
    *(uint8_t*)0x7fff001fef2b = t490;
    *(uint8_t*)0x7fff001fef2a = t491;
    *(uint8_t*)0x7fff001fef29 = t492;
    *(uint64_t*)0x7fff001fef28 = v7241;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t493;
    *(uint8_t*)0x7fff001fef36 = t494;
    *(uint8_t*)0x7fff001fef35 = t495;
    *(uint8_t*)0x7fff001fef34 = t496;
    *(uint8_t*)0x7fff001fef33 = t497;
    *(uint8_t*)0x7fff001fef32 = t498;
    *(uint8_t*)0x7fff001fef31 = t499;
    *(uint64_t*)0x7fff001fef30 = v7243;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v7245;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t500;
    *(uint8_t*)0x7fff001fef56 = t501;
    *(uint8_t*)0x7fff001fef55 = t502;
    *(uint8_t*)0x7fff001fef54 = t503;
    *(uint8_t*)0x7fff001fef53 = t504;
    *(uint8_t*)0x7fff001fef52 = t505;
    *(uint8_t*)0x7fff001fef51 = t506;
    *(uint64_t*)0x7fff001fef50 = v7249;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v7251;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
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

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t507;
    *(uint8_t*)0x7fff001fef86 = t508;
    *(uint8_t*)0x7fff001fef85 = t509;
    *(uint8_t*)0x7fff001fef84 = t510;
    *(uint8_t*)0x7fff001fef83 = t511;
    *(uint8_t*)0x7fff001fef82 = t512;
    *(uint8_t*)0x7fff001fef81 = t513;
    *(uint64_t*)0x7fff001fef80 = v7630;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t514;
    *(uint8_t*)0x7fff001fef8e = t515;
    *(uint8_t*)0x7fff001fef8d = t516;
    *(uint8_t*)0x7fff001fef8c = t517;
    *(uint8_t*)0x7fff001fef8b = t518;
    *(uint8_t*)0x7fff001fef8a = t519;
    *(uint8_t*)0x7fff001fef89 = t520;
    *(uint64_t*)0x7fff001fef88 = v7259;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = v6827;
    *(uint8_t*)0x7fff001fef9e = v6828;
    *(uint8_t*)0x7fff001fef9d = v6829;
    *(uint8_t*)0x7fff001fef9c = v6830;
    *(uint8_t*)0x7fff001fef9b = v6831;
    *(uint8_t*)0x7fff001fef9a = v6832;
    *(uint8_t*)0x7fff001fef99 = v6833;
    *(uint8_t*)0x7fff001fef97 = v6838;
    *(uint8_t*)0x7fff001fef96 = v6839;
    *(uint8_t*)0x7fff001fef95 = v6840;
    *(uint8_t*)0x7fff001fef94 = v6841;
    *(uint8_t*)0x7fff001fef93 = v6842;
    *(uint8_t*)0x7fff001fef92 = v6843;
    *(uint8_t*)0x7fff001fef91 = v6844;
    *(uint128_t*)0x7fff001fef90 = v7261;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t521;
    *(uint8_t*)0x7fff001fefa6 = t522;
    *(uint8_t*)0x7fff001fefa5 = t523;
    *(uint8_t*)0x7fff001fefa4 = t524;
    *(uint8_t*)0x7fff001fefa3 = t525;
    *(uint8_t*)0x7fff001fefa2 = t526;
    *(uint8_t*)0x7fff001fefa1 = t527;
    *(uint64_t*)0x7fff001fefa0 = v7264;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x1414e58e3: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v7933;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v7955;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t528;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = v7321;
    *(uint8_t*)0x7fff001fed9e = v7322;
    *(uint8_t*)0x7fff001fed9d = v7323;
    *(uint8_t*)0x7fff001fed9c = v7324;
    *(uint8_t*)0x7fff001fed9b = v7325;
    *(uint8_t*)0x7fff001fed9a = v7326;
    *(uint8_t*)0x7fff001fed99 = v7327;
    *(uint8_t*)0x7fff001fed97 = v7302;
    *(uint8_t*)0x7fff001fed96 = v7303;
    *(uint8_t*)0x7fff001fed95 = v7304;
    *(uint8_t*)0x7fff001fed94 = v7305;
    *(uint8_t*)0x7fff001fed93 = v7306;
    *(uint8_t*)0x7fff001fed92 = v7307;
    *(uint8_t*)0x7fff001fed91 = v7308;
    *(uint128_t*)0x7fff001fed90 = v7988;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t529;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = v7351;
    *(uint8_t*)0x7fff001fedbe = v7352;
    *(uint8_t*)0x7fff001fedbd = v7353;
    *(uint8_t*)0x7fff001fedbc = v7354;
    *(uint8_t*)0x7fff001fedbb = v7355;
    *(uint8_t*)0x7fff001fedba = v7356;
    *(uint8_t*)0x7fff001fedb9 = v7357;
    *(uint8_t*)0x7fff001fedb7 = v7332;
    *(uint8_t*)0x7fff001fedb6 = v7333;
    *(uint8_t*)0x7fff001fedb5 = v7334;
    *(uint8_t*)0x7fff001fedb4 = v7335;
    *(uint8_t*)0x7fff001fedb3 = v7336;
    *(uint8_t*)0x7fff001fedb2 = v7337;
    *(uint8_t*)0x7fff001fedb1 = v7338;
    *(uint128_t*)0x7fff001fedb0 = v8065;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t530;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v7392;
    *(uint8_t*)0x7fff001fedde = v7393;
    *(uint8_t*)0x7fff001feddd = v7394;
    *(uint8_t*)0x7fff001feddc = v7395;
    *(uint8_t*)0x7fff001feddb = v7396;
    *(uint8_t*)0x7fff001fedda = v7397;
    *(uint8_t*)0x7fff001fedd9 = v7398;
    *(uint8_t*)0x7fff001fedd7 = v7381;
    *(uint8_t*)0x7fff001fedd6 = v7382;
    *(uint8_t*)0x7fff001fedd5 = v7383;
    *(uint8_t*)0x7fff001fedd4 = v7384;
    *(uint8_t*)0x7fff001fedd3 = v7385;
    *(uint8_t*)0x7fff001fedd2 = v7386;
    *(uint8_t*)0x7fff001fedd1 = v7387;
    *(uint128_t*)0x7fff001fedd0 = v8142;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t531;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v7498;
    *(uint8_t*)0x7fff001fee1e = v7499;
    *(uint8_t*)0x7fff001fee1d = v7500;
    *(uint8_t*)0x7fff001fee1c = v7501;
    *(uint8_t*)0x7fff001fee1b = v7502;
    *(uint8_t*)0x7fff001fee1a = v7503;
    *(uint8_t*)0x7fff001fee19 = v7504;
    *(uint8_t*)0x7fff001fee17 = v7460;
    *(uint8_t*)0x7fff001fee16 = v7461;
    *(uint8_t*)0x7fff001fee15 = v7462;
    *(uint8_t*)0x7fff001fee14 = v7463;
    *(uint8_t*)0x7fff001fee13 = v7464;
    *(uint8_t*)0x7fff001fee12 = v7465;
    *(uint8_t*)0x7fff001fee11 = v7466;
    *(uint128_t*)0x7fff001fee10 = v8295;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t532;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = v7688;
    *(uint8_t*)0x7fff001fee7e = v7689;
    *(uint8_t*)0x7fff001fee7d = v7690;
    *(uint8_t*)0x7fff001fee7c = v7691;
    *(uint8_t*)0x7fff001fee7b = v7692;
    *(uint8_t*)0x7fff001fee7a = v7693;
    *(uint8_t*)0x7fff001fee79 = v7694;
    *(uint8_t*)0x7fff001fee77 = v7677;
    *(uint8_t*)0x7fff001fee76 = v7678;
    *(uint8_t*)0x7fff001fee75 = v7679;
    *(uint8_t*)0x7fff001fee74 = v7680;
    *(uint8_t*)0x7fff001fee73 = v7681;
    *(uint8_t*)0x7fff001fee72 = v7682;
    *(uint8_t*)0x7fff001fee71 = v7683;
    *(uint128_t*)0x7fff001fee70 = v8524;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t533;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = v7710;
    *(uint8_t*)0x7fff001fee8e = v7711;
    *(uint8_t*)0x7fff001fee8d = v7712;
    *(uint8_t*)0x7fff001fee8c = v7713;
    *(uint8_t*)0x7fff001fee8b = v7714;
    *(uint8_t*)0x7fff001fee8a = v7715;
    *(uint8_t*)0x7fff001fee89 = v7716;
    *(uint8_t*)0x7fff001fee87 = v7699;
    *(uint8_t*)0x7fff001fee86 = v7700;
    *(uint8_t*)0x7fff001fee85 = v7701;
    *(uint8_t*)0x7fff001fee84 = v7702;
    *(uint8_t*)0x7fff001fee83 = v7703;
    *(uint8_t*)0x7fff001fee82 = v7704;
    *(uint8_t*)0x7fff001fee81 = v7705;
    *(uint128_t*)0x7fff001fee80 = v8563;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t534;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v7751;
    *(uint8_t*)0x7fff001feeae = v7752;
    *(uint8_t*)0x7fff001feead = v7753;
    *(uint8_t*)0x7fff001feeac = v7754;
    *(uint8_t*)0x7fff001feeab = v7755;
    *(uint8_t*)0x7fff001feeaa = v7756;
    *(uint8_t*)0x7fff001feea9 = v7757;
    *(uint8_t*)0x7fff001feea7 = v7732;
    *(uint8_t*)0x7fff001feea6 = v7733;
    *(uint8_t*)0x7fff001feea5 = v7734;
    *(uint8_t*)0x7fff001feea4 = v7735;
    *(uint8_t*)0x7fff001feea3 = v7736;
    *(uint8_t*)0x7fff001feea2 = v7737;
    *(uint8_t*)0x7fff001feea1 = v7738;
    *(uint128_t*)0x7fff001feea0 = v8640;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t535;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = v7811;
    *(uint8_t*)0x7fff001feede = v7812;
    *(uint8_t*)0x7fff001feedd = v7813;
    *(uint8_t*)0x7fff001feedc = v7814;
    *(uint8_t*)0x7fff001feedb = v7815;
    *(uint8_t*)0x7fff001feeda = v7816;
    *(uint8_t*)0x7fff001feed9 = v7817;
    *(uint8_t*)0x7fff001feed7 = v7792;
    *(uint8_t*)0x7fff001feed6 = v7793;
    *(uint8_t*)0x7fff001feed5 = v7794;
    *(uint8_t*)0x7fff001feed4 = v7795;
    *(uint8_t*)0x7fff001feed3 = v7796;
    *(uint8_t*)0x7fff001feed2 = v7797;
    *(uint8_t*)0x7fff001feed1 = v7798;
    *(uint128_t*)0x7fff001feed0 = v8755;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t536;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v7841;
    *(uint8_t*)0x7fff001feeee = v7842;
    *(uint8_t*)0x7fff001feeed = v7843;
    *(uint8_t*)0x7fff001feeec = v7844;
    *(uint8_t*)0x7fff001feeeb = v7845;
    *(uint8_t*)0x7fff001feeea = v7846;
    *(uint8_t*)0x7fff001feee9 = v7847;
    *(uint8_t*)0x7fff001feee7 = v7822;
    *(uint8_t*)0x7fff001feee6 = v7823;
    *(uint8_t*)0x7fff001feee5 = v7824;
    *(uint8_t*)0x7fff001feee4 = v7825;
    *(uint8_t*)0x7fff001feee3 = v7826;
    *(uint8_t*)0x7fff001feee2 = v7827;
    *(uint8_t*)0x7fff001feee1 = v7828;
    *(uint128_t*)0x7fff001feee0 = v8794;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t537;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = v7852;
    *(uint8_t*)0x7fff001feefe = v7853;
    *(uint8_t*)0x7fff001feefd = v7854;
    *(uint8_t*)0x7fff001feefc = v7855;
    *(uint8_t*)0x7fff001feefb = v7856;
    *(uint8_t*)0x7fff001feefa = v7857;
    *(uint8_t*)0x7fff001feef9 = v7858;
    *(uint8_t*)0x7fff001feef7 = v7833;
    *(uint8_t*)0x7fff001feef6 = v7834;
    *(uint8_t*)0x7fff001feef5 = v7835;
    *(uint8_t*)0x7fff001feef4 = v7836;
    *(uint8_t*)0x7fff001feef3 = v7837;
    *(uint8_t*)0x7fff001feef2 = v7838;
    *(uint8_t*)0x7fff001feef1 = v7839;
    *(uint128_t*)0x7fff001feef0 = v8833;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14274adfa: mov qword ptr [r8 - 8], r9
    *(uint8_t*)0x7fff001feff7 = t538;
    *(uint8_t*)0x7fff001feff6 = t539;
    *(uint8_t*)0x7fff001feff5 = t540;
    *(uint8_t*)0x7fff001feff4 = t541;
    *(uint8_t*)0x7fff001feff3 = t542;
    *(uint8_t*)0x7fff001feff2 = t543;
    *(uint8_t*)0x7fff001feff1 = t544;
    *(uint64_t*)0x7fff001feff0 = v8979;

    // 0x14274adfe: mov qword ptr [r8 - 0x10], rsi
    *(uint8_t*)0x7fff001fefef = t545;
    *(uint8_t*)0x7fff001fefee = t546;
    *(uint8_t*)0x7fff001fefed = t547;
    *(uint8_t*)0x7fff001fefec = t548;
    *(uint8_t*)0x7fff001fefeb = t549;
    *(uint8_t*)0x7fff001fefea = t550;
    *(uint8_t*)0x7fff001fefe9 = t551;
    *(uint64_t*)0x7fff001fefe8 = v8971;

    // 0x14274ae02: mov qword ptr [r8 - 0x18], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v8969;

    // 0x14274ae06: mov qword ptr [r8 - 0x20], rdi
    *(uint8_t*)0x7fff001fefdf = t552;
    *(uint8_t*)0x7fff001fefde = t553;
    *(uint8_t*)0x7fff001fefdd = t554;
    *(uint8_t*)0x7fff001fefdc = t555;
    *(uint8_t*)0x7fff001fefdb = t556;
    *(uint8_t*)0x7fff001fefda = t557;
    *(uint8_t*)0x7fff001fefd9 = t558;
    *(uint64_t*)0x7fff001fefd8 = v8973;

    // 0x14274ae0a: mov qword ptr [r8 - 0x28], r11
    *(uint8_t*)0x7fff001fefd7 = t559;
    *(uint8_t*)0x7fff001fefd6 = t560;
    *(uint8_t*)0x7fff001fefd5 = t561;
    *(uint8_t*)0x7fff001fefd4 = t562;
    *(uint8_t*)0x7fff001fefd3 = t563;
    *(uint8_t*)0x7fff001fefd2 = t564;
    *(uint8_t*)0x7fff001fefd1 = t565;
    *(uint64_t*)0x7fff001fefd0 = v8983;

    // 0x14274ae0e: mov qword ptr [r8 - 0x30], r10
    *(uint8_t*)0x7fff001fefcf = t566;
    *(uint8_t*)0x7fff001fefce = t567;
    *(uint8_t*)0x7fff001fefcd = t568;
    *(uint8_t*)0x7fff001fefcc = t569;
    *(uint8_t*)0x7fff001fefcb = t570;
    *(uint8_t*)0x7fff001fefca = t571;
    *(uint8_t*)0x7fff001fefc9 = t572;
    *(uint64_t*)0x7fff001fefc8 = v8981;

    // 0x14274ae16: mov qword ptr [r8 - 0x68], 0xeacd96e
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0xe;
    *(uint8_t*)0x7fff001fef92 = 0xac;
    *(uint8_t*)0x7fff001fef91 = 0xd9;
    *(uint64_t*)0x7fff001fef90 = 0xeacd96e;

    // 0x14274ae1e: mov qword ptr [rax + 0x373f55], rdx
    *(uint64_t*)0x140377d18 = v9053;

    // 0x14274ae2c: mov qword ptr [r8 - 0xa0], rsi
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0xd;
    *(uint8_t*)0x7fff001fef59 = 0x21;
    *(uint64_t*)0x7fff001fef58 = v9077;

    // 0x14274ae4d: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fed97 = t573;
    *(uint8_t*)0x7fff001fed96 = t574;
    *(uint8_t*)0x7fff001fed95 = t575;
    *(uint8_t*)0x7fff001fed94 = t576;
    *(uint8_t*)0x7fff001fed93 = t577;
    *(uint8_t*)0x7fff001fed92 = t578;
    *(uint8_t*)0x7fff001fed91 = t579;
    *(uint64_t*)0x7fff001fed90 = v9101;

    // 0x14274ae51: mov qword ptr [r12 + 0x48], rbx
    *(uint8_t*)0x7fff001feddf = t580;
    *(uint8_t*)0x7fff001fedde = t581;
    *(uint8_t*)0x7fff001feddd = t582;
    *(uint8_t*)0x7fff001feddc = t583;
    *(uint8_t*)0x7fff001feddb = t584;
    *(uint8_t*)0x7fff001fedda = t585;
    *(uint8_t*)0x7fff001fedd9 = t586;
    *(uint64_t*)0x7fff001fedd8 = v8985;

    // 0x14274ae56: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee78 = v9053;

    // 0x14274ae5e: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fee8f = t587;
    *(uint8_t*)0x7fff001fee8e = t588;
    *(uint8_t*)0x7fff001fee8d = t589;
    *(uint8_t*)0x7fff001fee8c = t590;
    *(uint8_t*)0x7fff001fee8b = t591;
    *(uint8_t*)0x7fff001fee8a = t592;
    *(uint8_t*)0x7fff001fee89 = t593;
    *(uint64_t*)0x7fff001fee88 = v8967;

    // 0x14274ae6a: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001feeff = t594;
    *(uint8_t*)0x7fff001feefe = t595;
    *(uint8_t*)0x7fff001feefd = t596;
    *(uint8_t*)0x7fff001feefc = t597;
    *(uint8_t*)0x7fff001feefb = t598;
    *(uint8_t*)0x7fff001feefa = t599;
    *(uint8_t*)0x7fff001feef9 = t600;
    *(uint64_t*)0x7fff001feef8 = v9152;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    *(bytes<0>*)<sym> = t601;

    // 0x14049047e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x40;
    *(uint8_t*)0x7fff001fef4a = 0x49;
    *(uint8_t*)0x7fff001fef49 = 0x4;
    *(uint64_t*)0x7fff001fef48 = 0x140490482;

    // 0x140449044: call 0x14038d2b0
    *(uint64_t*)0x7fff001fed80 = 0x140449049;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fed8f = t602;
    *(uint8_t*)0x7fff001fed8e = t603;
    *(uint8_t*)0x7fff001fed8d = t604;
    *(uint8_t*)0x7fff001fed8c = t605;
    *(uint8_t*)0x7fff001fed8b = t606;
    *(uint8_t*)0x7fff001fed8a = t607;
    *(uint8_t*)0x7fff001fed89 = t608;
    *(uint64_t*)0x7fff001fed88 = v9193;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fedb7 = t609;
    *(uint8_t*)0x7fff001fedb6 = t610;
    *(uint8_t*)0x7fff001fedb5 = t611;
    *(uint8_t*)0x7fff001fedb4 = t612;
    *(uint8_t*)0x7fff001fedb3 = t613;
    *(uint8_t*)0x7fff001fedb2 = t614;
    *(uint8_t*)0x7fff001fedb1 = t615;
    *(uint64_t*)0x7fff001fedb0 = v9199;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fedb8 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fedc8 = v9203;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fedd7 = t616;
    *(uint8_t*)0x7fff001fedd6 = t617;
    *(uint8_t*)0x7fff001fedd5 = t618;
    *(uint8_t*)0x7fff001fedd4 = t619;
    *(uint8_t*)0x7fff001fedd3 = t620;
    *(uint8_t*)0x7fff001fedd2 = t621;
    *(uint8_t*)0x7fff001fedd1 = t622;
    *(uint64_t*)0x7fff001fedd0 = v9205;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fedf8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fee0f = t623;
    *(uint8_t*)0x7fff001fee0e = t624;
    *(uint8_t*)0x7fff001fee0d = t625;
    *(uint8_t*)0x7fff001fee0c = t626;
    *(uint8_t*)0x7fff001fee0b = t627;
    *(uint8_t*)0x7fff001fee0a = t628;
    *(uint8_t*)0x7fff001fee09 = t629;
    *(uint64_t*)0x7fff001fee08 = v9213;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fed78 = v9225;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fee10 = v9480;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fed78 = v9494;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fee28 = v9528;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fed70 = v9541;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fed6f = t630;
    *(uint8_t*)0x7fff001fed6e = t631;
    *(uint8_t*)0x7fff001fed6d = t632;
    *(uint8_t*)0x7fff001fed6c = t633;
    *(uint8_t*)0x7fff001fed6b = t634;
    *(uint8_t*)0x7fff001fed6a = t635;
    *(uint8_t*)0x7fff001fed69 = t636;
    *(uint64_t*)0x7fff001fed68 = v9243;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fee40 = v9603;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fee6f = t637;
    *(uint8_t*)0x7fff001fee6e = t638;
    *(uint8_t*)0x7fff001fee6d = t639;
    *(uint8_t*)0x7fff001fee6c = t640;
    *(uint8_t*)0x7fff001fee6b = t641;
    *(uint8_t*)0x7fff001fee6a = t642;
    *(uint8_t*)0x7fff001fee69 = t643;
    *(uint64_t*)0x7fff001fee68 = v9223;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fee70 = v9619;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fee7f = t644;
    *(uint8_t*)0x7fff001fee7e = t645;
    *(uint8_t*)0x7fff001fee7d = t646;
    *(uint8_t*)0x7fff001fee7c = t647;
    *(uint8_t*)0x7fff001fee7b = t648;
    *(uint8_t*)0x7fff001fee7a = t649;
    *(uint8_t*)0x7fff001fee79 = t650;
    *(uint64_t*)0x7fff001fee78 = v9227;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fee87 = t651;
    *(uint8_t*)0x7fff001fee86 = t652;
    *(uint8_t*)0x7fff001fee85 = t653;
    *(uint8_t*)0x7fff001fee84 = t654;
    *(uint8_t*)0x7fff001fee83 = t655;
    *(uint8_t*)0x7fff001fee82 = t656;
    *(uint8_t*)0x7fff001fee81 = t657;
    *(uint64_t*)0x7fff001fee80 = v9229;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fee88 = v9231;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001feea7 = t658;
    *(uint8_t*)0x7fff001feea6 = t659;
    *(uint8_t*)0x7fff001feea5 = t660;
    *(uint8_t*)0x7fff001feea4 = t661;
    *(uint8_t*)0x7fff001feea3 = t662;
    *(uint8_t*)0x7fff001feea2 = t663;
    *(uint8_t*)0x7fff001feea1 = t664;
    *(uint64_t*)0x7fff001feea0 = v9235;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001feea8 = v9237;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001feed7 = t665;
    *(uint8_t*)0x7fff001feed6 = t666;
    *(uint8_t*)0x7fff001feed5 = t667;
    *(uint8_t*)0x7fff001feed4 = t668;
    *(uint8_t*)0x7fff001feed3 = t669;
    *(uint8_t*)0x7fff001feed2 = t670;
    *(uint8_t*)0x7fff001feed1 = t671;
    *(uint64_t*)0x7fff001feed0 = v9616;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001feedf = t672;
    *(uint8_t*)0x7fff001feede = t673;
    *(uint8_t*)0x7fff001feedd = t674;
    *(uint8_t*)0x7fff001feedc = t675;
    *(uint8_t*)0x7fff001feedb = t676;
    *(uint8_t*)0x7fff001feeda = t677;
    *(uint8_t*)0x7fff001feed9 = t678;
    *(uint64_t*)0x7fff001feed8 = v9245;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001feeef = v8845;
    *(uint8_t*)0x7fff001feeee = v8846;
    *(uint8_t*)0x7fff001feeed = v8847;
    *(uint8_t*)0x7fff001feeec = v8848;
    *(uint8_t*)0x7fff001feeeb = v8849;
    *(uint8_t*)0x7fff001feeea = v8850;
    *(uint8_t*)0x7fff001feee9 = v8851;
    *(uint8_t*)0x7fff001feee7 = v8798;
    *(uint8_t*)0x7fff001feee6 = v8799;
    *(uint8_t*)0x7fff001feee5 = v8800;
    *(uint8_t*)0x7fff001feee4 = v8801;
    *(uint8_t*)0x7fff001feee3 = v8802;
    *(uint8_t*)0x7fff001feee2 = v8803;
    *(uint8_t*)0x7fff001feee1 = v8804;
    *(uint128_t*)0x7fff001feee0 = v9247;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001feef7 = t679;
    *(uint8_t*)0x7fff001feef6 = t680;
    *(uint8_t*)0x7fff001feef5 = t681;
    *(uint8_t*)0x7fff001feef4 = t682;
    *(uint8_t*)0x7fff001feef3 = t683;
    *(uint8_t*)0x7fff001feef2 = t684;
    *(uint8_t*)0x7fff001feef1 = t685;
    *(uint64_t*)0x7fff001feef0 = v9250;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x141f44a09: mov qword ptr [r12 + 0x190], 0xffffffffffffff98
    *(uint8_t*)0x7fff001fef1f = 0xff;
    *(uint8_t*)0x7fff001fef1e = 0xff;
    *(uint8_t*)0x7fff001fef1d = 0xff;
    *(uint8_t*)0x7fff001fef1c = 0xff;
    *(uint8_t*)0x7fff001fef1b = 0xff;
    *(uint8_t*)0x7fff001fef1a = 0xff;
    *(uint8_t*)0x7fff001fef19 = 0xff;
    *(uint64_t*)0x7fff001fef18 = 0xffffffffffffff98;

    // 0x141f44a1c: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x1;
    *(uint8_t*)0x7fff001fef23 = 0x40;
    *(uint8_t*)0x7fff001fef22 = 0x39;
    *(uint8_t*)0x7fff001fef21 = 0x89;
    *(uint64_t*)0x7fff001fef20 = v9919;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v9941;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t686;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = v9307;
    *(uint8_t*)0x7fff001fed2e = v9308;
    *(uint8_t*)0x7fff001fed2d = v9309;
    *(uint8_t*)0x7fff001fed2c = v9310;
    *(uint8_t*)0x7fff001fed2b = v9311;
    *(uint8_t*)0x7fff001fed2a = v9312;
    *(uint8_t*)0x7fff001fed29 = v9313;
    *(uint8_t*)0x7fff001fed27 = v9288;
    *(uint8_t*)0x7fff001fed26 = v9289;
    *(uint8_t*)0x7fff001fed25 = v9290;
    *(uint8_t*)0x7fff001fed24 = v9291;
    *(uint8_t*)0x7fff001fed23 = v9292;
    *(uint8_t*)0x7fff001fed22 = v9293;
    *(uint8_t*)0x7fff001fed21 = v9294;
    *(uint128_t*)0x7fff001fed20 = v9974;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t687;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = v9337;
    *(uint8_t*)0x7fff001fed4e = v9338;
    *(uint8_t*)0x7fff001fed4d = v9339;
    *(uint8_t*)0x7fff001fed4c = v9340;
    *(uint8_t*)0x7fff001fed4b = v9341;
    *(uint8_t*)0x7fff001fed4a = v9342;
    *(uint8_t*)0x7fff001fed49 = v9343;
    *(uint8_t*)0x7fff001fed47 = v9318;
    *(uint8_t*)0x7fff001fed46 = v9319;
    *(uint8_t*)0x7fff001fed45 = v9320;
    *(uint8_t*)0x7fff001fed44 = v9321;
    *(uint8_t*)0x7fff001fed43 = v9322;
    *(uint8_t*)0x7fff001fed42 = v9323;
    *(uint8_t*)0x7fff001fed41 = v9324;
    *(uint128_t*)0x7fff001fed40 = v10051;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t688;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = v9378;
    *(uint8_t*)0x7fff001fed6e = v9379;
    *(uint8_t*)0x7fff001fed6d = v9380;
    *(uint8_t*)0x7fff001fed6c = v9381;
    *(uint8_t*)0x7fff001fed6b = v9382;
    *(uint8_t*)0x7fff001fed6a = v9383;
    *(uint8_t*)0x7fff001fed69 = v9384;
    *(uint8_t*)0x7fff001fed67 = v9367;
    *(uint8_t*)0x7fff001fed66 = v9368;
    *(uint8_t*)0x7fff001fed65 = v9369;
    *(uint8_t*)0x7fff001fed64 = v9370;
    *(uint8_t*)0x7fff001fed63 = v9371;
    *(uint8_t*)0x7fff001fed62 = v9372;
    *(uint8_t*)0x7fff001fed61 = v9373;
    *(uint128_t*)0x7fff001fed60 = v10128;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t689;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = v9484;
    *(uint8_t*)0x7fff001fedae = v9485;
    *(uint8_t*)0x7fff001fedad = v9486;
    *(uint8_t*)0x7fff001fedac = v9487;
    *(uint8_t*)0x7fff001fedab = v9488;
    *(uint8_t*)0x7fff001fedaa = v9489;
    *(uint8_t*)0x7fff001feda9 = v9490;
    *(uint8_t*)0x7fff001feda7 = v9446;
    *(uint8_t*)0x7fff001feda6 = v9447;
    *(uint8_t*)0x7fff001feda5 = v9448;
    *(uint8_t*)0x7fff001feda4 = v9449;
    *(uint8_t*)0x7fff001feda3 = v9450;
    *(uint8_t*)0x7fff001feda2 = v9451;
    *(uint8_t*)0x7fff001feda1 = v9452;
    *(uint128_t*)0x7fff001feda0 = v10281;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t690;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = v9674;
    *(uint8_t*)0x7fff001fee0e = v9675;
    *(uint8_t*)0x7fff001fee0d = v9676;
    *(uint8_t*)0x7fff001fee0c = v9677;
    *(uint8_t*)0x7fff001fee0b = v9678;
    *(uint8_t*)0x7fff001fee0a = v9679;
    *(uint8_t*)0x7fff001fee09 = v9680;
    *(uint8_t*)0x7fff001fee07 = v9663;
    *(uint8_t*)0x7fff001fee06 = v9664;
    *(uint8_t*)0x7fff001fee05 = v9665;
    *(uint8_t*)0x7fff001fee04 = v9666;
    *(uint8_t*)0x7fff001fee03 = v9667;
    *(uint8_t*)0x7fff001fee02 = v9668;
    *(uint8_t*)0x7fff001fee01 = v9669;
    *(uint128_t*)0x7fff001fee00 = v10510;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t691;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v9696;
    *(uint8_t*)0x7fff001fee1e = v9697;
    *(uint8_t*)0x7fff001fee1d = v9698;
    *(uint8_t*)0x7fff001fee1c = v9699;
    *(uint8_t*)0x7fff001fee1b = v9700;
    *(uint8_t*)0x7fff001fee1a = v9701;
    *(uint8_t*)0x7fff001fee19 = v9702;
    *(uint8_t*)0x7fff001fee17 = v9685;
    *(uint8_t*)0x7fff001fee16 = v9686;
    *(uint8_t*)0x7fff001fee15 = v9687;
    *(uint8_t*)0x7fff001fee14 = v9688;
    *(uint8_t*)0x7fff001fee13 = v9689;
    *(uint8_t*)0x7fff001fee12 = v9690;
    *(uint8_t*)0x7fff001fee11 = v9691;
    *(uint128_t*)0x7fff001fee10 = v10549;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t692;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = v9737;
    *(uint8_t*)0x7fff001fee3e = v9738;
    *(uint8_t*)0x7fff001fee3d = v9739;
    *(uint8_t*)0x7fff001fee3c = v9740;
    *(uint8_t*)0x7fff001fee3b = v9741;
    *(uint8_t*)0x7fff001fee3a = v9742;
    *(uint8_t*)0x7fff001fee39 = v9743;
    *(uint8_t*)0x7fff001fee37 = v9718;
    *(uint8_t*)0x7fff001fee36 = v9719;
    *(uint8_t*)0x7fff001fee35 = v9720;
    *(uint8_t*)0x7fff001fee34 = v9721;
    *(uint8_t*)0x7fff001fee33 = v9722;
    *(uint8_t*)0x7fff001fee32 = v9723;
    *(uint8_t*)0x7fff001fee31 = v9724;
    *(uint128_t*)0x7fff001fee30 = v10626;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t693;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v9797;
    *(uint8_t*)0x7fff001fee6e = v9798;
    *(uint8_t*)0x7fff001fee6d = v9799;
    *(uint8_t*)0x7fff001fee6c = v9800;
    *(uint8_t*)0x7fff001fee6b = v9801;
    *(uint8_t*)0x7fff001fee6a = v9802;
    *(uint8_t*)0x7fff001fee69 = v9803;
    *(uint8_t*)0x7fff001fee67 = v9778;
    *(uint8_t*)0x7fff001fee66 = v9779;
    *(uint8_t*)0x7fff001fee65 = v9780;
    *(uint8_t*)0x7fff001fee64 = v9781;
    *(uint8_t*)0x7fff001fee63 = v9782;
    *(uint8_t*)0x7fff001fee62 = v9783;
    *(uint8_t*)0x7fff001fee61 = v9784;
    *(uint128_t*)0x7fff001fee60 = v10741;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t694;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = v9827;
    *(uint8_t*)0x7fff001fee7e = v9828;
    *(uint8_t*)0x7fff001fee7d = v9829;
    *(uint8_t*)0x7fff001fee7c = v9830;
    *(uint8_t*)0x7fff001fee7b = v9831;
    *(uint8_t*)0x7fff001fee7a = v9832;
    *(uint8_t*)0x7fff001fee79 = v9833;
    *(uint8_t*)0x7fff001fee77 = v9808;
    *(uint8_t*)0x7fff001fee76 = v9809;
    *(uint8_t*)0x7fff001fee75 = v9810;
    *(uint8_t*)0x7fff001fee74 = v9811;
    *(uint8_t*)0x7fff001fee73 = v9812;
    *(uint8_t*)0x7fff001fee72 = v9813;
    *(uint8_t*)0x7fff001fee71 = v9814;
    *(uint128_t*)0x7fff001fee70 = v10780;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t695;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = v9838;
    *(uint8_t*)0x7fff001fee8e = v9839;
    *(uint8_t*)0x7fff001fee8d = v9840;
    *(uint8_t*)0x7fff001fee8c = v9841;
    *(uint8_t*)0x7fff001fee8b = v9842;
    *(uint8_t*)0x7fff001fee8a = v9843;
    *(uint8_t*)0x7fff001fee89 = v9844;
    *(uint8_t*)0x7fff001fee87 = v9819;
    *(uint8_t*)0x7fff001fee86 = v9820;
    *(uint8_t*)0x7fff001fee85 = v9821;
    *(uint8_t*)0x7fff001fee84 = v9822;
    *(uint8_t*)0x7fff001fee83 = v9823;
    *(uint8_t*)0x7fff001fee82 = v9824;
    *(uint8_t*)0x7fff001fee81 = v9825;
    *(uint128_t*)0x7fff001fee80 = v10819;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140063534: mov qword ptr [rdx - 8], rcx
    *(uint8_t*)0x7fff001fef47 = t696;
    *(uint8_t*)0x7fff001fef46 = t697;
    *(uint8_t*)0x7fff001fef45 = t698;
    *(uint8_t*)0x7fff001fef44 = t699;
    *(uint8_t*)0x7fff001fef43 = t700;
    *(uint8_t*)0x7fff001fef42 = t701;
    *(uint8_t*)0x7fff001fef41 = t702;
    *(uint64_t*)0x7fff001fef40 = v10953;

    // 0x140063538: mov qword ptr [rdx - 0x10], rsi
    *(uint8_t*)0x7fff001fef3f = t703;
    *(uint8_t*)0x7fff001fef3e = t704;
    *(uint8_t*)0x7fff001fef3d = t705;
    *(uint8_t*)0x7fff001fef3c = t706;
    *(uint8_t*)0x7fff001fef3b = t707;
    *(uint8_t*)0x7fff001fef3a = t708;
    *(uint8_t*)0x7fff001fef39 = t709;
    *(uint64_t*)0x7fff001fef38 = v10959;

    // 0x140063540: mov qword ptr [rdx - 0x18], 0xeacd857
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0xe;
    *(uint8_t*)0x7fff001fef32 = 0xac;
    *(uint8_t*)0x7fff001fef31 = 0xd8;
    *(uint64_t*)0x7fff001fef30 = 0xeacd857;

    // 0x140063548: mov qword ptr [rax + 0x373f55], rcx
    *(uint64_t*)0x140377d18 = v10999;

    // 0x140063556: mov qword ptr [rdx - 0x40], r8
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v11025;

    // 0x140063561: mov qword ptr [rdx - 0x60], r9
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x1;
    *(uint8_t*)0x7fff001feeeb = 0x40;
    *(uint8_t*)0x7fff001feeea = 0xd;
    *(uint8_t*)0x7fff001feee9 = 0x1f;
    *(uint64_t*)0x7fff001feee8 = v11043;

    // 0x140063565: mov qword ptr [r12], 1
    *(uint64_t*)0x7fff001fed20 = 0x1;

    // 0x14006357a: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fed4f = t710;
    *(uint8_t*)0x7fff001fed4e = t711;
    *(uint8_t*)0x7fff001fed4d = t712;
    *(uint8_t*)0x7fff001fed4c = t713;
    *(uint8_t*)0x7fff001fed4b = t714;
    *(uint8_t*)0x7fff001fed4a = t715;
    *(uint8_t*)0x7fff001fed49 = t716;
    *(uint64_t*)0x7fff001fed48 = v11069;

    // 0x14006357f: mov qword ptr [r12 + 0x80], rsi
    *(uint64_t*)0x7fff001feda0 = v11023;

    // 0x140063587: mov qword ptr [r12 + 0xe0], r8
    *(uint64_t*)0x7fff001fee00 = v11025;

    // 0x140063593: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee08 = v11109;

    // 0x14006359b: mov qword ptr [r12 + 0x150], rcx
    *(uint64_t*)0x7fff001fee70 = v10999;

    // 0x1400635a3: mov qword ptr [r12 + 0x168], rsi
    *(uint64_t*)0x7fff001fee88 = v11023;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    *(bytes<0>*)<sym> = t717;

    // 0x140394d6d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x39;
    *(uint8_t*)0x7fff001feed9 = 0x4d;
    *(uint64_t*)0x7fff001feed8 = 0x140394d71;

    // 0x1403b050f: call 0x14038d2b0
    *(uint64_t*)0x7fff001fed10 = 0x1403b0514;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed18 = v11173;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fed47 = t718;
    *(uint8_t*)0x7fff001fed46 = t719;
    *(uint8_t*)0x7fff001fed45 = t720;
    *(uint8_t*)0x7fff001fed44 = t721;
    *(uint8_t*)0x7fff001fed43 = t722;
    *(uint8_t*)0x7fff001fed42 = t723;
    *(uint8_t*)0x7fff001fed41 = t724;
    *(uint64_t*)0x7fff001fed40 = v11179;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fed48 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fed58 = v11183;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fed67 = t725;
    *(uint8_t*)0x7fff001fed66 = t726;
    *(uint8_t*)0x7fff001fed65 = t727;
    *(uint8_t*)0x7fff001fed64 = t728;
    *(uint8_t*)0x7fff001fed63 = t729;
    *(uint8_t*)0x7fff001fed62 = t730;
    *(uint8_t*)0x7fff001fed61 = t731;
    *(uint64_t*)0x7fff001fed60 = v11185;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fed68 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fed78 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fed88 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint64_t*)0x7fff001fed98 = v11193;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fed08 = v11205;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feda0 = v11460;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feda8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fed08 = v11474;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fedb8 = v11508;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fed08 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fed00 = v11521;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fecff = t732;
    *(uint8_t*)0x7fff001fecfe = t733;
    *(uint8_t*)0x7fff001fecfd = t734;
    *(uint8_t*)0x7fff001fecfc = t735;
    *(uint8_t*)0x7fff001fecfb = t736;
    *(uint8_t*)0x7fff001fecfa = t737;
    *(uint8_t*)0x7fff001fecf9 = t738;
    *(uint64_t*)0x7fff001fecf8 = v11223;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fedd0 = v11583;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001fedd8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fede8 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11203;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fee00 = v11599;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fee0f = t739;
    *(uint8_t*)0x7fff001fee0e = t740;
    *(uint8_t*)0x7fff001fee0d = t741;
    *(uint8_t*)0x7fff001fee0c = t742;
    *(uint8_t*)0x7fff001fee0b = t743;
    *(uint8_t*)0x7fff001fee0a = t744;
    *(uint8_t*)0x7fff001fee09 = t745;
    *(uint64_t*)0x7fff001fee08 = v11207;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fee17 = t746;
    *(uint8_t*)0x7fff001fee16 = t747;
    *(uint8_t*)0x7fff001fee15 = t748;
    *(uint8_t*)0x7fff001fee14 = t749;
    *(uint8_t*)0x7fff001fee13 = t750;
    *(uint8_t*)0x7fff001fee12 = t751;
    *(uint8_t*)0x7fff001fee11 = t752;
    *(uint64_t*)0x7fff001fee10 = v11209;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fee18 = v11211;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fee37 = t753;
    *(uint8_t*)0x7fff001fee36 = t754;
    *(uint8_t*)0x7fff001fee35 = t755;
    *(uint8_t*)0x7fff001fee34 = t756;
    *(uint8_t*)0x7fff001fee33 = t757;
    *(uint8_t*)0x7fff001fee32 = t758;
    *(uint8_t*)0x7fff001fee31 = t759;
    *(uint64_t*)0x7fff001fee30 = v11215;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v11217;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fee67 = t760;
    *(uint8_t*)0x7fff001fee66 = t761;
    *(uint8_t*)0x7fff001fee65 = t762;
    *(uint8_t*)0x7fff001fee64 = t763;
    *(uint8_t*)0x7fff001fee63 = t764;
    *(uint8_t*)0x7fff001fee62 = t765;
    *(uint8_t*)0x7fff001fee61 = t766;
    *(uint64_t*)0x7fff001fee60 = v11596;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint64_t*)0x7fff001fee68 = v11225;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fee7f = v10831;
    *(uint8_t*)0x7fff001fee7e = v10832;
    *(uint8_t*)0x7fff001fee7d = v10833;
    *(uint8_t*)0x7fff001fee7c = v10834;
    *(uint8_t*)0x7fff001fee7b = v10835;
    *(uint8_t*)0x7fff001fee7a = v10836;
    *(uint8_t*)0x7fff001fee79 = v10837;
    *(uint8_t*)0x7fff001fee77 = v10784;
    *(uint8_t*)0x7fff001fee76 = v10785;
    *(uint8_t*)0x7fff001fee75 = v10786;
    *(uint8_t*)0x7fff001fee74 = v10787;
    *(uint8_t*)0x7fff001fee73 = v10788;
    *(uint8_t*)0x7fff001fee72 = v10789;
    *(uint8_t*)0x7fff001fee71 = v10790;
    *(uint128_t*)0x7fff001fee70 = v11227;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x7f;
    *(uint8_t*)0x7fff001fee84 = 0xff;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x1f;
    *(uint8_t*)0x7fff001fee81 = 0xef;
    *(uint64_t*)0x7fff001fee80 = v11230;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x1400df7b4: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001feeb0 = v11899;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v11921;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint128_t*)0x7fff001fec60 = 0x1;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint128_t*)0x7fff001fec70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t767;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec8f = v11317;
    *(uint8_t*)0x7fff001fec8e = v11318;
    *(uint8_t*)0x7fff001fec8d = v11319;
    *(uint8_t*)0x7fff001fec8c = v11320;
    *(uint8_t*)0x7fff001fec8b = v11321;
    *(uint8_t*)0x7fff001fec8a = v11322;
    *(uint8_t*)0x7fff001fec89 = v11323;
    *(uint8_t*)0x7fff001fec88 = v11324;
    *(uint8_t*)0x7fff001fec87 = v11298;
    *(uint8_t*)0x7fff001fec86 = v11299;
    *(uint8_t*)0x7fff001fec85 = v11300;
    *(uint8_t*)0x7fff001fec84 = v11301;
    *(uint8_t*)0x7fff001fec83 = v11302;
    *(uint8_t*)0x7fff001fec82 = v11303;
    *(uint8_t*)0x7fff001fec81 = v11304;
    *(uint128_t*)0x7fff001fec80 = v12030;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t768;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecaf = v11358;
    *(uint8_t*)0x7fff001fecae = v11359;
    *(uint8_t*)0x7fff001fecad = v11360;
    *(uint8_t*)0x7fff001fecac = v11361;
    *(uint8_t*)0x7fff001fecab = v11362;
    *(uint8_t*)0x7fff001fecaa = v11363;
    *(uint8_t*)0x7fff001feca9 = v11364;
    *(uint8_t*)0x7fff001feca8 = v11365;
    *(uint8_t*)0x7fff001feca7 = v11347;
    *(uint8_t*)0x7fff001feca6 = v11348;
    *(uint8_t*)0x7fff001feca5 = v11349;
    *(uint8_t*)0x7fff001feca4 = v11350;
    *(uint8_t*)0x7fff001feca3 = v11351;
    *(uint8_t*)0x7fff001feca2 = v11352;
    *(uint8_t*)0x7fff001feca1 = v11353;
    *(uint128_t*)0x7fff001feca0 = v12107;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x2;
    *(uint128_t*)0x7fff001fece0 = 0x200007fff001fef08;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint128_t*)0x7fff001fed00 = 0x7fff001feed8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x7fff001fef100000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t769;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = v11676;
    *(uint8_t*)0x7fff001fed5e = v11677;
    *(uint8_t*)0x7fff001fed5d = v11678;
    *(uint8_t*)0x7fff001fed5c = v11679;
    *(uint8_t*)0x7fff001fed5b = v11680;
    *(uint8_t*)0x7fff001fed5a = v11681;
    *(uint8_t*)0x7fff001fed59 = v11682;
    *(uint8_t*)0x7fff001fed57 = v11665;
    *(uint8_t*)0x7fff001fed56 = v11666;
    *(uint8_t*)0x7fff001fed55 = v11667;
    *(uint8_t*)0x7fff001fed54 = v11668;
    *(uint8_t*)0x7fff001fed53 = v11669;
    *(uint8_t*)0x7fff001fed52 = v11670;
    *(uint8_t*)0x7fff001fed51 = v11671;
    *(uint128_t*)0x7fff001fed50 = v12526;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t770;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v11717;
    *(uint8_t*)0x7fff001fed7e = v11718;
    *(uint8_t*)0x7fff001fed7d = v11719;
    *(uint8_t*)0x7fff001fed7c = v11720;
    *(uint8_t*)0x7fff001fed7b = v11721;
    *(uint8_t*)0x7fff001fed7a = v11722;
    *(uint8_t*)0x7fff001fed79 = v11723;
    *(uint8_t*)0x7fff001fed77 = v11698;
    *(uint8_t*)0x7fff001fed76 = v11699;
    *(uint8_t*)0x7fff001fed75 = v11700;
    *(uint8_t*)0x7fff001fed74 = v11701;
    *(uint8_t*)0x7fff001fed73 = v11702;
    *(uint8_t*)0x7fff001fed72 = v11703;
    *(uint8_t*)0x7fff001fed71 = v11704;
    *(uint128_t*)0x7fff001fed70 = v12603;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t771;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = v11777;
    *(uint8_t*)0x7fff001fedae = v11778;
    *(uint8_t*)0x7fff001fedad = v11779;
    *(uint8_t*)0x7fff001fedac = v11780;
    *(uint8_t*)0x7fff001fedab = v11781;
    *(uint8_t*)0x7fff001fedaa = v11782;
    *(uint8_t*)0x7fff001feda9 = v11783;
    *(uint8_t*)0x7fff001feda7 = v11758;
    *(uint8_t*)0x7fff001feda6 = v11759;
    *(uint8_t*)0x7fff001feda5 = v11760;
    *(uint8_t*)0x7fff001feda4 = v11761;
    *(uint8_t*)0x7fff001feda3 = v11762;
    *(uint8_t*)0x7fff001feda2 = v11763;
    *(uint8_t*)0x7fff001feda1 = v11764;
    *(uint128_t*)0x7fff001feda0 = v12718;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t772;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = v11807;
    *(uint8_t*)0x7fff001fedbe = v11808;
    *(uint8_t*)0x7fff001fedbd = v11809;
    *(uint8_t*)0x7fff001fedbc = v11810;
    *(uint8_t*)0x7fff001fedbb = v11811;
    *(uint8_t*)0x7fff001fedba = v11812;
    *(uint8_t*)0x7fff001fedb9 = v11813;
    *(uint8_t*)0x7fff001fedb7 = v11788;
    *(uint8_t*)0x7fff001fedb6 = v11789;
    *(uint8_t*)0x7fff001fedb5 = v11790;
    *(uint8_t*)0x7fff001fedb4 = v11791;
    *(uint8_t*)0x7fff001fedb3 = v11792;
    *(uint8_t*)0x7fff001fedb2 = v11793;
    *(uint8_t*)0x7fff001fedb1 = v11794;
    *(uint128_t*)0x7fff001fedb0 = v12757;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t773;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v11818;
    *(uint8_t*)0x7fff001fedce = v11819;
    *(uint8_t*)0x7fff001fedcd = v11820;
    *(uint8_t*)0x7fff001fedcc = v11821;
    *(uint8_t*)0x7fff001fedcb = v11822;
    *(uint8_t*)0x7fff001fedca = v11823;
    *(uint8_t*)0x7fff001fedc9 = v11824;
    *(uint8_t*)0x7fff001fedc7 = v11799;
    *(uint8_t*)0x7fff001fedc6 = v11800;
    *(uint8_t*)0x7fff001fedc5 = v11801;
    *(uint8_t*)0x7fff001fedc4 = v11802;
    *(uint8_t*)0x7fff001fedc3 = v11803;
    *(uint8_t*)0x7fff001fedc2 = v11804;
    *(uint8_t*)0x7fff001fedc1 = v11805;
    *(uint128_t*)0x7fff001fedc0 = v12796;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417c3189: push rbp
    *(uint8_t*)0x7fff001fec57 = t753;
    *(uint8_t*)0x7fff001fec56 = t754;
    *(uint8_t*)0x7fff001fec55 = t755;
    *(uint8_t*)0x7fff001fec54 = t756;
    *(uint8_t*)0x7fff001fec53 = t757;
    *(uint8_t*)0x7fff001fec52 = t758;
    *(uint8_t*)0x7fff001fec51 = t759;
    *(uint64_t*)0x7fff001fec50 = v11215;

    // 0x1417c31ed: mov qword ptr [r9 - 8], r11
    *(uint8_t*)0x7fff001feed7 = t774;
    *(uint8_t*)0x7fff001feed6 = t775;
    *(uint8_t*)0x7fff001feed5 = t776;
    *(uint8_t*)0x7fff001feed4 = t777;
    *(uint8_t*)0x7fff001feed3 = t778;
    *(uint8_t*)0x7fff001feed2 = t779;
    *(uint8_t*)0x7fff001feed1 = t780;
    *(uint64_t*)0x7fff001feed0 = v12960;

    // 0x1417c31f1: mov qword ptr [r9 - 0x10], rdi
    *(uint8_t*)0x7fff001feecf = t781;
    *(uint8_t*)0x7fff001feece = t782;
    *(uint8_t*)0x7fff001feecd = t783;
    *(uint8_t*)0x7fff001feecc = t784;
    *(uint8_t*)0x7fff001feecb = t785;
    *(uint8_t*)0x7fff001feeca = t786;
    *(uint8_t*)0x7fff001feec9 = t787;
    *(uint64_t*)0x7fff001feec8 = v12948;

    // 0x1417c31f5: mov qword ptr [r9 - 0x18], r10
    *(uint8_t*)0x7fff001feec7 = t788;
    *(uint8_t*)0x7fff001feec6 = t789;
    *(uint8_t*)0x7fff001feec5 = t790;
    *(uint8_t*)0x7fff001feec4 = t791;
    *(uint8_t*)0x7fff001feec3 = t792;
    *(uint8_t*)0x7fff001feec2 = t793;
    *(uint8_t*)0x7fff001feec1 = t794;
    *(uint64_t*)0x7fff001feec0 = v12958;

    // 0x1417c31f9: mov qword ptr [r9 - 0x20], rsi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x60;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x4;
    *(uint64_t*)0x7fff001feeb8 = v12946;

    // 0x1417c31fd: mov qword ptr [r9 - 0x28], r8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x7f;
    *(uint8_t*)0x7fff001feeb4 = 0xff;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x1f;
    *(uint8_t*)0x7fff001feeb1 = 0xef;
    *(uint64_t*)0x7fff001feeb0 = v12950;

    // 0x1417c3201: mov qword ptr [r9 - 0x30], r13
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x7f;
    *(uint8_t*)0x7fff001feeac = 0xff;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x1f;
    *(uint8_t*)0x7fff001feea9 = 0xef;
    *(uint64_t*)0x7fff001feea8 = v12966;

    // 0x1417c3205: mov qword ptr [r9 - 0x38], r14
    *(uint8_t*)0x7fff001feea7 = t795;
    *(uint8_t*)0x7fff001feea6 = t796;
    *(uint8_t*)0x7fff001feea5 = t797;
    *(uint8_t*)0x7fff001feea4 = t798;
    *(uint8_t*)0x7fff001feea3 = t799;
    *(uint8_t*)0x7fff001feea2 = t800;
    *(uint8_t*)0x7fff001feea1 = t801;
    *(uint64_t*)0x7fff001feea0 = v12962;

    // 0x1417c3209: mov qword ptr [r9 - 0x40], r15
    *(uint8_t*)0x7fff001fee9f = t802;
    *(uint8_t*)0x7fff001fee9e = t803;
    *(uint8_t*)0x7fff001fee9d = t804;
    *(uint8_t*)0x7fff001fee9c = t805;
    *(uint8_t*)0x7fff001fee9b = t806;
    *(uint8_t*)0x7fff001fee9a = t807;
    *(uint8_t*)0x7fff001fee99 = t808;
    *(uint64_t*)0x7fff001fee98 = v12964;

    // 0x1417c320d: mov byte ptr [r9 - 0x81], bl
    *(uint8_t*)0x7fff001fee57 = 0x0;

    // 0x1417c3214: mov qword ptr [r9 - 0x70], rbp
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xef;
    *(uint64_t*)0x7fff001fee68 = v12968;

    // 0x1417c321c: mov qword ptr [r9 - 0x48], 0xeacc8e7
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0xe;
    *(uint8_t*)0x7fff001fee92 = 0xac;
    *(uint8_t*)0x7fff001fee91 = 0xc8;
    *(uint64_t*)0x7fff001fee90 = 0xeacc8e7;

    // 0x1417c3224: mov qword ptr [rcx + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xee;
    *(uint64_t*)0x140377d18 = v13073;

    // 0x1417c3232: mov qword ptr [r9 - 0xb0], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x1b;
    *(uint8_t*)0x7fff001fee29 = 0x8;
    *(uint64_t*)0x7fff001fee28 = v13097;

    // 0x1417c3246: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fec67 = t809;
    *(uint8_t*)0x7fff001fec66 = t810;
    *(uint8_t*)0x7fff001fec65 = t811;
    *(uint8_t*)0x7fff001fec64 = t812;
    *(uint8_t*)0x7fff001fec63 = t813;
    *(uint8_t*)0x7fff001fec62 = t814;
    *(uint8_t*)0x7fff001fec61 = t815;
    *(uint64_t*)0x7fff001fec60 = v13112;

    // 0x1417c324a: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001fece7 = t816;
    *(uint8_t*)0x7fff001fece6 = t817;
    *(uint8_t*)0x7fff001fece5 = t818;
    *(uint8_t*)0x7fff001fece4 = t819;
    *(uint8_t*)0x7fff001fece3 = t820;
    *(uint8_t*)0x7fff001fece2 = t821;
    *(uint8_t*)0x7fff001fece1 = t822;
    *(uint64_t*)0x7fff001fece0 = v12944;

    // 0x1417c3252: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v13073;

    // 0x1417c325a: mov qword ptr [r12 + 0x118], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v12942;

    // 0x1417c3262: mov qword ptr [r12 + 0x168], 0x13880
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1;
    *(uint8_t*)0x7fff001fedc9 = 0x38;
    *(uint64_t*)0x7fff001fedc8 = 0x13880;

    // 0x14044bafc: call 0x14038d3d8
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x1;
    *(uint8_t*)0x7fff001fec5b = 0x40;
    *(uint8_t*)0x7fff001fec5a = 0x44;
    *(uint8_t*)0x7fff001fec59 = 0xbb;
    *(uint64_t*)0x7fff001fec58 = 0x14044bb01;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    *(bytes<0>*)<sym> = t823;

    // 0x14044bb09: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x44;
    *(uint8_t*)0x7fff001fee19 = 0xbb;
    *(uint64_t*)0x7fff001fee18 = 0x14044bb0d;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001fee17 = t824;
    *(uint8_t*)0x7fff001fee16 = t825;
    *(uint8_t*)0x7fff001fee15 = t826;
    *(uint8_t*)0x7fff001fee14 = t827;
    *(uint8_t*)0x7fff001fee13 = t828;
    *(uint8_t*)0x7fff001fee12 = t829;
    *(uint8_t*)0x7fff001fee11 = t830;
    *(uint64_t*)0x7fff001fee10 = v13220;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xef;
    *(uint64_t*)0x7fff001fee08 = v13252;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fee07 = t831;
    *(uint8_t*)0x7fff001fee06 = t832;
    *(uint8_t*)0x7fff001fee05 = t833;
    *(uint8_t*)0x7fff001fee04 = t834;
    *(uint8_t*)0x7fff001fee03 = t835;
    *(uint8_t*)0x7fff001fee02 = t836;
    *(uint8_t*)0x7fff001fee01 = t837;
    *(uint64_t*)0x7fff001fee00 = v13250;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x1b;
    *(uint8_t*)0x7fff001fedd9 = 0x9;
    *(uint64_t*)0x7fff001fedd8 = 0x1401b090d;

    // 0x92e408184cad9c52: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t838;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t838;

    // 0x92e408184cad9c54: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t839;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t839;

    // 0x92e408184cad9c56: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t840;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t840;

    // 0x92e408184cad9c58: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t841;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t841;

    // 0x92e408184cad9c5a: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t842;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t842;

    // 0x92e408184cad9c5c: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t843;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t843;

    // 0x92e408184cad9c5e: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t844;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t844;

    // 0x92e408184cad9c60: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t845;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t845;

    // 0x92e408184cad9c62: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t846;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t846;

    // 0x92e408184cad9c64: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t847;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t847;

    // 0x92e408184cad9c66: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t848;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t848;

    // 0x92e408184cad9c68: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t849;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t849;

    // 0x92e408184cad9c6a: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t850;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t850;

    // 0x92e408184cad9c6c: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t851;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t851;

    // 0x92e408184cad9c6e: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t852;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t852;

    // 0x92e408184cad9c70: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t853;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t853;

    // 0x92e408184cad9c72: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t854;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t854;

    // 0x92e408184cad9c74: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t855;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t855;

    // 0x92e408184cad9c76: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t856;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t856;

    // 0x92e408184cad9c78: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t857;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t857;

    // 0x92e408184cad9c7a: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t858;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t858;

    // 0x92e408184cad9c7c: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t859;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t859;

    // 0x92e408184cad9c7e: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t860;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t860;

    // 0x92e408184cad9c80: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t861;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t861;

    // 0x92e408184cad9c82: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t862;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t862;

    // 0x92e408184cad9c84: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t863;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t863;

    // 0x92e408184cad9c86: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t864;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t864;

    // 0x92e408184cad9c88: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t865;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t865;

    // 0x92e408184cad9c8a: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t866;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t866;

    // 0x92e408184cad9c8c: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t867;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t867;

    // 0x92e408184cad9c8e: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t868;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t868;

    // 0x92e408184cad9c90: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t869;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t869;

    // 0x92e408184cad9c92: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t870;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t870;

    // 0x92e408184cad9c94: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t871;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t871;

    // 0x92e408184cad9c96: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t872;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t872;

    // 0x92e408184cad9c98: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t873;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t873;

    // 0x92e408184cad9c9a: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t874;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t874;

    // 0x92e408184cad9c9c: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t875;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t875;

    // 0x92e408184cad9c9e: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t876;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t876;

    // 0x92e408184cad9ca0: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t877;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t877;

    // 0x92e408184cad9ca2: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t878;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t878;
```
