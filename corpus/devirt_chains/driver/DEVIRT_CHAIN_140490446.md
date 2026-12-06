# Devirtualized pseudocode — chain driver_140490446

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140490446` |
| seed | `0x4fa695130e3ca8f4` |
| insns_emulated | `4000` |
| expected_insns | `1072` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfaa4459c31b2ffb3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1010 |
| raw mem_writes | 6916 |
| stmts after lifting | 2278 |
| constant-only writes before fold | 1104 |
| constant-only writes after fold  | 1104 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 541 |
| CSE duplicate RHS avoided | 72 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.90 |

## Final register state (meta.final_regs)

```
   rax = 0xfaa4459c31b2e94f
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xfaa4459c31b2ffb5
```

## CSE common sub-expressions

```
    t1 = (v4421 ^ v4417)
    t2 = (v4423 * v4417)
    t3 = (v4434 >> 0x3c)
    t4 = (v4443 >> 0x20)
    t5 = (v4445 >> (zext<64>(extract<7:0>(v4436)) & 0x3f))
    t6 = (v4461 ^ v4459)
    t7 = (v4465 * v4459)
    t8 = (v4476 >> 0x3c)
    t9 = (v4485 >> 0x20)
   t10 = (v4487 >> (zext<64>(extract<7:0>(v4478)) & 0x3f))
   t11 = (v4452 ^ v4430)
   t12 = (v4501 * v4417)
   t13 = (v4494 ^ v4472)
   t14 = (v4512 * v4459)
   t15 = (v4519 ^ v4508)
   t16 = (v4530 + v4523)
   t17 = (v4542 ^ v4540)
   t18 = (v4544 * v4540)
   t19 = (v4555 >> 0x3c)
   t20 = (v4564 >> 0x20)
   t21 = (v4566 >> (zext<64>(extract<7:0>(v4557)) & 0x3f))
   t22 = (v4573 ^ v4551)
   t23 = (v4580 * v4540)
   t24 = (v4587 ^ v4508)
   t25 = (v4598 ^ v4591)
   t26 = (v4609 ^ v4607)
   t27 = (v4611 * v4607)
   t28 = (v4622 >> 0x3c)
   t29 = (v4631 >> 0x20)
   t30 = (v4633 >> (zext<64>(extract<7:0>(v4624)) & 0x3f))
   t31 = (v4640 ^ v4618)
   t32 = (v4647 * v4607)
   t33 = (v4654 ^ v4508)
   t34 = (v4665 ^ v4658)
   t35 = (v4667 | v4600)
   t36 = concat(0x0, ((v4686 == 1) ? 0x1 : 0x0))
   t37 = (v4692 ^ v4690)
   t38 = (v4694 * v4690)
   t39 = (v4705 >> 0x3c)
   t40 = (v4714 >> 0x20)
   t41 = (v4716 >> (zext<64>(extract<7:0>(v4707)) & 0x3f))
   t42 = (v4723 ^ v4701)
   t43 = (v4747 * v4690)
   t44 = (v4754 ^ v4508)
   t45 = concat(0x0, ((v4780 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4784)
   t47 = (v4785 * v4532)
   t48 = (v4798 ^ v4796)
   t49 = (v4800 * v4796)
   t50 = (v4811 >> 0x3c)
   t51 = (v4820 >> 0x20)
   t52 = (v4822 >> (zext<64>(extract<7:0>(v4813)) & 0x3f))
   t53 = (v4829 ^ v4807)
   t54 = (v4845 ^ v4843)
   t55 = (v4847 * v4843)
   t56 = (v4858 >> 0x3c)
   t57 = (v4867 >> 0x20)
   t58 = (v4869 >> (zext<64>(extract<7:0>(v4860)) & 0x3f))
   t59 = (v4836 * v4796)
   t60 = (v4876 ^ v4854)
   t61 = (v4887 * v4843)
   t62 = (v4894 ^ v4883)
   t63 = (v4907 ^ v4905)
   t64 = (v4909 * v4905)
   t65 = (v4920 >> 0x3c)
   t66 = (v4929 >> 0x20)
   t67 = (v4931 >> (zext<64>(extract<7:0>(v4922)) & 0x3f))
   t68 = (v4945 ^ v4898)
   t69 = (v4938 ^ v4916)
   t70 = (v4954 * v4905)
   t71 = (v4961 ^ v4883)
   t72 = (v4972 ^ v4965)
   t73 = (v4974 | v4947)
   t74 = (v4990 ^ v4988)
   t75 = (v4992 * v4988)
   t76 = (v5003 >> 0x3c)
   t77 = (v5012 >> 0x20)
   t78 = (v5014 >> (zext<64>(extract<7:0>(v5005)) & 0x3f))
   t79 = (v5021 ^ v4999)
   t80 = (v5028 * v4988)
   t81 = (v5035 ^ v4883)
   t82 = (v5046 ^ v5039)
   t83 = (v5079 - v4792)
   t84 = (v5081 + 0x1a852)
   t85 = (v5048 | v4981)
   t86 = concat(0x0, ((v5106 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v5112)
   t88 = (v5135 ^ v5133)
   t89 = (v5137 * v5133)
   t90 = (v5148 >> 0x3c)
   t91 = (v5157 >> 0x20)
   t92 = (v5159 >> (zext<64>(extract<7:0>(v5150)) & 0x3f))
   t93 = (v5166 ^ v5144)
   t94 = (v5173 * v5133)
   t95 = (v5180 ^ v4883)
   t96 = (v5097 + v4792)
   t97 = (v5210 - v5202)
   t98 = (v5220 + v5212)
   t99 = (v5232 ^ v5230)
  t100 = (v5234 * v5230)
  t101 = (v5245 >> 0x3c)
  t102 = (v5254 >> 0x20)
  t103 = (v5256 >> (zext<64>(extract<7:0>(v5247)) & 0x3f))
  t104 = (v5222 * v5120)
  t105 = (v5270 + v5202)
  t106 = (v5263 ^ v5241)
  t107 = (v5282 * v5230)
  t108 = (v5295 ^ v5293)
  t109 = (v5297 * v5293)
  t110 = (v5308 >> 0x3c)
  t111 = (v5317 >> 0x20)
  t112 = (v5319 >> (zext<64>(extract<7:0>(v5310)) & 0x3f))
  t113 = (v5326 ^ v5304)
  t114 = (v5333 * v5293)
  t115 = (v5289 ^ v5340)
  t116 = (v5353 ^ v5351)
  t117 = (v5355 * v5351)
  t118 = (v5366 >> 0x3c)
  t119 = (v5375 >> 0x20)
  t120 = (v5377 >> (zext<64>(extract<7:0>(v5368)) & 0x3f))
  t121 = (v5391 ^ v5344)
  t122 = (v5384 ^ v5362)
  t123 = (v5413 * v5351)
  t124 = (v5420 ^ v5340)
  t125 = (v5433 ^ v5431)
  t126 = (v5435 * v5431)
  t127 = (v5446 >> 0x3c)
  t128 = (v5455 >> 0x20)
  t129 = (v5457 >> (zext<64>(extract<7:0>(v5448)) & 0x3f))
  t130 = (v5471 ^ v5424)
  t131 = (v5464 ^ v5442)
  t132 = (v5491 * v5431)
  t133 = (v5498 ^ v5340)
  t134 = (v5509 ^ v5502)
  t135 = (v5542 - v5274)
  t136 = (v5473 | v5400)
  t137 = (v5569 | v5518)
  t138 = concat(0x0, ((v5581 == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v5587)
  t140 = (v5610 ^ v5608)
  t141 = (v5612 * v5608)
  t142 = (v5623 >> 0x3c)
  t143 = (v5632 >> 0x20)
  t144 = (v5634 >> (zext<64>(extract<7:0>(v5625)) & 0x3f))
  t145 = (v5641 ^ v5619)
  t146 = (v5648 * v5608)
  t147 = (v5655 ^ v5340)
  t148 = (v5677 - v5274)
  t149 = (v5679 - v5565)
  t150 = (v5695 + v5687)
  t151 = (v5697 * v5595)
  t152 = (v5565 + v5890)
  t153 = (v5918 + v5274)
  t154 = (v5928 - v5920)
  t155 = (v6112 - v5274)
  t156 = (v6119 - v5565)
  t157 = (v6127 - v5890)
  t158 = (v6135 - v5951)
  t159 = (v6151 + v6143)
  t160 = (v5920 + v3715)
  t161 = (v6161 + v5951)
  t162 = (v6254 * v6256)
  t163 = (v6256 - v6246)
  t164 = (v6270 * v6274)
  t165 = (v6280 | v5552)
  t166 = (v6258 - v6246)
  t167 = (v6289 - v6276)
  t168 = (v6297 * v6282)
  t169 = (v6322 - v6246)
  t170 = (v6324 - v6276)
  t171 = (v6276 + v6305)
  t172 = (v6332 - v6305)
  t173 = (v6340 + v6246)
  t174 = (v6272 - v6340)
  t175 = (v6356 + v6368)
  t176 = (v6358 - v6368)
  t177 = (v6448 - v6467)
  t178 = (v6477 + v6467)
  t179 = (v6489 * v6491)
  t180 = (v6491 - v6481)
  t181 = (v6505 * v6497)
  t182 = (v6493 - v6481)
  t183 = (v6511 - v6507)
  t184 = (v6519 * v6309)
  t185 = (v6533 - v6481)
  t186 = (v6540 - v6507)
  t187 = (v6507 + v6527)
  t188 = (v6548 - v6527)
  t189 = (v6572 + v6564)
  t190 = (v6481 + v6556)
  t191 = (v6497 - v6556)
  t192 = (v6582 + v6598)
  t193 = (v6590 - v6598)
  t194 = zext<?>(v6645)
  t195 = zext<?>(v6653)
  t196 = zext<?>(v6668)
  t197 = zext<?>(v6673)
  t198 = zext<?>(v6681)
  t199 = (v6705 >> 0x15)
  t200 = zext<?>(v6716)
  t201 = zext<?>(v6719)
  t202 = zext<?>(v6727)
  t203 = zext<?>(v6730)
  t204 = concat(0x0, (((~(v6764) & ~(v6768)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v6797)
  t206 = (v6798 << 0x15)
  t207 = zext<?>(v6822)
  t208 = zext<?>(v6830)
  t209 = (v6838 >> 0x2a)
  t210 = zext<?>(v6847)
  t211 = zext<?>(v6850)
  t212 = zext<?>(v6872)
  t213 = zext<?>(v6875)
  t214 = concat(extract<63:8>(v6707), 0xa0)
  t215 = concat(0x0, (((~(v6966) & ~(v6970)) == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v6974)
  t217 = zext<?>(v6977)
  t218 = zext<?>(v6986)
  t219 = concat(0x0, ((v7007 == 1) ? 0x1 : 0x0))
  t220 = (v7011 & v6815)
  t221 = zext<?>(v7020)
  t222 = zext<?>(v7023)
  t223 = zext<?>(v7031)
  t224 = zext<?>(v7049)
  t225 = zext<?>(v7065)
  t226 = zext<?>(v7074)
  t227 = (v7066 << 0x2a)
  t228 = (v7013 | v7082)
  t229 = (v7096 >> 0x3f)
  t230 = zext<?>(v7114)
  t231 = concat(extract<63:8>(v7115), extract<7:0>(v7098))
  t232 = concat(extract<63:8>(v7124), (extract<7:0>(v7124) ^ extract<7:0>(v7098)))
  t233 = concat(extract<63:8>(v7115), 0x1)
  t234 = concat(extract<63:8>(v7115), 0x0)
  t235 = concat(extract<63:8>(v7115), (extract<7:0>(v7124) ^ extract<7:0>(v7098)))
  t236 = concat(extract<63:8>(v7124), (((~(v7202) & ~(v7206)) == 1) ? 0x1 : 0x0))
  t237 = concat(0x0, (((v7007 == 1) ? 0x1 : 0x0) & v6776))
  t238 = concat(0x0, ((((~(v6966) & ~(v6970)) == 1) ? 0x1 : 0x0) | (((v7007 == 1) ? 0x1 : 0x0) & v6776)))
  t239 = zext<?>(v7241)
  t240 = zext<?>(v7250)
  t241 = concat(extract<63:8>(v7251), ((v7264 == 1) ? 0x1 : 0x0))
  t242 = concat(extract<63:8>(v7251), (((v7264 == 1) ? 0x1 : 0x0) & ((((~(v6966) & ~(v6970)) == 1) ? 0x1 : 0x0) | (((v7007 == 1) ? 0x1 : 0x0) & v6776))))
  t243 = concat(extract<63:8>(v7251), ((((v7264 == 1) ? 0x1 : 0x0) & ((((~(v6966) & ~(v6970)) == 1) ? 0x1 : 0x0) | (((v7007 == 1) ? 0x1 : 0x0) & v6776))) | (((~(v7202) & ~(v7206)) == 1) ? 0x1 : 0x0)))
  t244 = concat(extract<63:8>(v7251), (((((v7264 == 1) ? 0x1 : 0x0) & ((((~(v6966) & ~(v6970)) == 1) ? 0x1 : 0x0) | (((v7007 == 1) ? 0x1 : 0x0) & v6776))) | (((~(v7202) & ~(v7206)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7124) ^ extract<7:0>(v7098))))
  t245 = zext<?>(v7290)
  t246 = (v7291 << 0x3f)
  t247 = ((extract<0:0>((v7089 >> 0x3f)) == 0) ? v7089 : (v7089 & (v7089 - 0x8000000000000000)))
  t248 = (v7301 | v7293)
  t249 = (v7312 | v7314)
  t250 = (v7316 | v7323)
  t251 = (v7341 | v7343)
  t252 = (v7352 - v7303)
  t253 = (v7354 * v7345)
  t254 = (v7366 | v5393)
  t255 = (v7362 + v7303)
  t256 = concat(extract<63:8>(v6876), 0x0)
  t257 = (v7368 | v5473)
  t258 = (0x60fec + (v7417 + v7419))
  t259 = concat(extract<63:8>(v7375), ((v7415 == 0) ? 0x1 : 0x0))
  t260 = concat(extract<63:8>(v7375), (((v7415 == 0) ? 0x1 : 0x0) & 0x24))
  t261 = zext<?>(v7501)
  t262 = (v7502 | v7383)
  t263 = (v7511 * v7504)
  t264 = (v7517 + v7513)
  t265 = (v7519 * v2792)
  t266 = (v7542 - v7303)
  t267 = (v7552 + v7544)
  t268 = (v7566 - v7303)
  t269 = (v7568 - v7562)
  t270 = (v7576 * v7334)
  t271 = (v7584 + v7562)
  t272 = (v7588 + v7303)
  t273 = (v7631 | v7622)
  t274 = (v7633 * v7644)
  t275 = (v7642 + v7652)
  t276 = (v7658 - v7652)
  t277 = (v7644 - v7652)
  t278 = (v7666 + v7690)
  t279 = (v7682 - v7690)
  t280 = (v7737 * v7739)
  t281 = (v7739 - v7745)
  t282 = (v7747 + v7755)
  t283 = (v7622 * v7757)
  t284 = (v7741 - v7765)
  t285 = (v7769 - v7745)
  t286 = (v7777 + v7755)
  t287 = (v7785 * v7629)
  t288 = (v7757 - v7765)
  t289 = (v7799 - v7793)
  t290 = (v7765 + v6448)
  t291 = (v7819 + v7793)
  t292 = (v7827 + v7815)
  t293 = (v7909 * v7911)
  t294 = (v7911 - v7887)
  t295 = (v7925 * v7933)
  t296 = (v7933 * v7917)
  t297 = (v7913 - v7887)
  t298 = (v7943 - v7939)
  t299 = (v7951 * v7797)
  t300 = (v7963 - v7887)
  t301 = (v7965 - v7939)
  t302 = (v7939 + v7959)
  t303 = (v7973 - v7959)
  t304 = (v7887 + v7981)
  t305 = (v7917 - v7981)
  t306 = (v7997 + v8013)
  t307 = (v8005 - v8013)
  t308 = (v8056 - v8058)
  t309 = (v8072 - v8058)
  t310 = (v8074 - v8068)
  t311 = (v8092 + v8090)
  t312 = (v8094 * v5588)
  t313 = (v8058 + v3715)
  t314 = (v8106 + v8068)
  t315 = (v8122 + v8114)
  t316 = (v8124 + v8102)
  t317 = (v8151 - v7935)
  t318 = (v8161 + v8153)
  t319 = (v8163 * v7797)
  t320 = (v8153 - v8171)
  t321 = (v8183 + v8175)
  t322 = (v8175 - v8193)
  t323 = (v8207 + v8205)
  t324 = (v8221 + v7935)
  t325 = (v8229 + v8171)
  t326 = (v8237 + v8193)
  t327 = (v8261 + v8253)
  t328 = (v8263 + v7421)
  t329 = extract<63:56>(v2048)
  t330 = extract<55:48>(v2048)
  t331 = extract<47:40>(v2048)
  t332 = extract<39:32>(v2048)
  t333 = extract<31:24>(v2048)
  t334 = extract<23:16>(v2048)
  t335 = extract<15:8>(v2048)
  t336 = extract<63:56>(v2050)
  t337 = extract<55:48>(v2050)
  t338 = extract<47:40>(v2050)
  t339 = extract<39:32>(v2050)
  t340 = extract<31:24>(v2050)
  t341 = extract<23:16>(v2050)
  t342 = extract<15:8>(v2050)
  t343 = extract<63:56>(v2054)
  t344 = extract<55:48>(v2054)
  t345 = extract<47:40>(v2054)
  t346 = extract<39:32>(v2054)
  t347 = extract<31:24>(v2054)
  t348 = extract<23:16>(v2054)
  t349 = extract<15:8>(v2054)
  t350 = extract<63:56>(v2058)
  t351 = extract<55:48>(v2058)
  t352 = extract<47:40>(v2058)
  t353 = extract<39:32>(v2058)
  t354 = extract<31:24>(v2058)
  t355 = extract<23:16>(v2058)
  t356 = extract<15:8>(v2058)
  t357 = extract<63:56>(v2056)
  t358 = extract<55:48>(v2056)
  t359 = extract<47:40>(v2056)
  t360 = extract<39:32>(v2056)
  t361 = extract<31:24>(v2056)
  t362 = extract<23:16>(v2056)
  t363 = extract<15:8>(v2056)
  t364 = extract<63:56>(v2051)
  t365 = extract<55:48>(v2051)
  t366 = extract<47:40>(v2051)
  t367 = extract<39:32>(v2051)
  t368 = extract<31:24>(v2051)
  t369 = extract<23:16>(v2051)
  t370 = extract<15:8>(v2051)
  t371 = extract<63:56>(v2053)
  t372 = extract<55:48>(v2053)
  t373 = extract<47:40>(v2053)
  t374 = extract<39:32>(v2053)
  t375 = extract<31:24>(v2053)
  t376 = extract<23:16>(v2053)
  t377 = extract<15:8>(v2053)
  t378 = extract<63:56>(v2055)
  t379 = extract<55:48>(v2055)
  t380 = extract<47:40>(v2055)
  t381 = extract<39:32>(v2055)
  t382 = extract<31:24>(v2055)
  t383 = extract<23:16>(v2055)
  t384 = extract<15:8>(v2055)
  t385 = extract<63:56>(v2057)
  t386 = extract<55:48>(v2057)
  t387 = extract<47:40>(v2057)
  t388 = extract<39:32>(v2057)
  t389 = extract<31:24>(v2057)
  t390 = extract<23:16>(v2057)
  t391 = extract<15:8>(v2057)
  t392 = extract<63:56>(v2403)
  t393 = extract<55:48>(v2403)
  t394 = extract<47:40>(v2403)
  t395 = extract<39:32>(v2403)
  t396 = extract<31:24>(v2403)
  t397 = extract<23:16>(v2403)
  t398 = extract<15:8>(v2403)
  t399 = extract<63:56>(v2059)
  t400 = extract<55:48>(v2059)
  t401 = extract<47:40>(v2059)
  t402 = extract<39:32>(v2059)
  t403 = extract<31:24>(v2059)
  t404 = extract<23:16>(v2059)
  t405 = extract<15:8>(v2059)
  t406 = extract<63:56>(v2049)
  t407 = extract<55:48>(v2049)
  t408 = extract<47:40>(v2049)
  t409 = extract<39:32>(v2049)
  t410 = extract<31:24>(v2049)
  t411 = extract<23:16>(v2049)
  t412 = extract<15:8>(v2049)
  t413 = extract<63:56>(v3728)
  t414 = extract<55:48>(v3728)
  t415 = extract<47:40>(v3728)
  t416 = extract<39:32>(v3728)
  t417 = extract<31:24>(v3728)
  t418 = extract<23:16>(v3728)
  t419 = extract<15:8>(v3728)
  t420 = extract<63:56>(v3741)
  t421 = extract<55:48>(v3741)
  t422 = extract<47:40>(v3741)
  t423 = extract<39:32>(v3741)
  t424 = extract<31:24>(v3741)
  t425 = extract<23:16>(v3741)
  t426 = extract<15:8>(v3741)
  t427 = extract<63:56>(v3756)
  t428 = extract<55:48>(v3756)
  t429 = extract<47:40>(v3756)
  t430 = extract<39:32>(v3756)
  t431 = extract<31:24>(v3756)
  t432 = extract<23:16>(v3756)
  t433 = extract<15:8>(v3756)
  t434 = extract<63:56>(v3769)
  t435 = extract<55:48>(v3769)
  t436 = extract<47:40>(v3769)
  t437 = extract<39:32>(v3769)
  t438 = extract<31:24>(v3769)
  t439 = extract<23:16>(v3769)
  t440 = extract<15:8>(v3769)
  t441 = extract<63:56>(v3782)
  t442 = extract<55:48>(v3782)
  t443 = extract<47:40>(v3782)
  t444 = extract<39:32>(v3782)
  t445 = extract<31:24>(v3782)
  t446 = extract<23:16>(v3782)
  t447 = extract<15:8>(v3782)
  t448 = extract<63:56>(v3795)
  t449 = extract<55:48>(v3795)
  t450 = extract<47:40>(v3795)
  t451 = extract<39:32>(v3795)
  t452 = extract<31:24>(v3795)
  t453 = extract<23:16>(v3795)
  t454 = extract<15:8>(v3795)
  t455 = extract<63:56>(v3808)
  t456 = extract<55:48>(v3808)
  t457 = extract<47:40>(v3808)
  t458 = extract<39:32>(v3808)
  t459 = extract<31:24>(v3808)
  t460 = extract<23:16>(v3808)
  t461 = extract<15:8>(v3808)
  t462 = extract<63:56>(v3821)
  t463 = extract<55:48>(v3821)
  t464 = extract<47:40>(v3821)
  t465 = extract<39:32>(v3821)
  t466 = extract<31:24>(v3821)
  t467 = extract<23:16>(v3821)
  t468 = extract<15:8>(v3821)
  t469 = extract<63:56>(v3834)
  t470 = extract<55:48>(v3834)
  t471 = extract<47:40>(v3834)
  t472 = extract<39:32>(v3834)
  t473 = extract<31:24>(v3834)
  t474 = extract<23:16>(v3834)
  t475 = extract<15:8>(v3834)
  t476 = extract<63:56>(v4732)
  t477 = extract<55:48>(v4732)
  t478 = extract<47:40>(v4732)
  t479 = extract<39:32>(v4732)
  t480 = extract<31:24>(v4732)
  t481 = extract<23:16>(v4732)
  t482 = extract<15:8>(v4732)
  t483 = (v4758 - v4765)
  t484 = (extract<31:0>(v4782) & extract<31:0>(v4688))
  t485 = (extract<31:0>(v5110) & 0x1)
  t486 = extract<63:56>(v5113)
  t487 = extract<55:48>(v5113)
  t488 = extract<47:40>(v5113)
  t489 = extract<39:32>(v5113)
  t490 = extract<31:24>(v5112)
  t491 = extract<23:16>(v5112)
  t492 = extract<15:8>(v5112)
  t493 = extract<63:56>(v5184)
  t494 = extract<55:48>(v5184)
  t495 = extract<47:40>(v5184)
  t496 = extract<39:32>(v5184)
  t497 = extract<31:24>(v5184)
  t498 = extract<23:16>(v5184)
  t499 = extract<15:8>(v5184)
  t500 = extract<63:56>(v5393)
  t501 = extract<55:48>(v5393)
  t502 = extract<47:40>(v5393)
  t503 = extract<39:32>(v5393)
  t504 = extract<31:24>(v5393)
  t505 = extract<23:16>(v5393)
  t506 = extract<15:8>(v5393)
  t507 = extract<63:56>(v5473)
  t508 = extract<55:48>(v5473)
  t509 = extract<47:40>(v5473)
  t510 = extract<39:32>(v5473)
  t511 = extract<31:24>(v5473)
  t512 = extract<23:16>(v5473)
  t513 = extract<15:8>(v5473)
  t514 = extract<63:56>(v5511)
  t515 = extract<55:48>(v5511)
  t516 = extract<47:40>(v5511)
  t517 = extract<39:32>(v5511)
  t518 = extract<31:24>(v5511)
  t519 = extract<23:16>(v5511)
  t520 = extract<15:8>(v5511)
  t521 = (extract<31:0>(v5585) & 0x1)
  t522 = extract<63:56>(v5588)
  t523 = extract<55:48>(v5588)
  t524 = extract<47:40>(v5588)
  t525 = extract<39:32>(v5588)
  t526 = extract<31:24>(v5587)
  t527 = extract<23:16>(v5587)
  t528 = extract<15:8>(v5587)
  t529 = extract<63:56>(v5659)
  t530 = extract<55:48>(v5659)
  t531 = extract<47:40>(v5659)
  t532 = extract<39:32>(v5659)
  t533 = extract<31:24>(v5659)
  t534 = extract<23:16>(v5659)
  t535 = extract<15:8>(v5659)
  t536 = extract<63:56>(v6183)
  t537 = extract<55:48>(v6183)
  t538 = extract<47:40>(v6183)
  t539 = extract<39:32>(v6183)
  t540 = extract<31:24>(v6183)
  t541 = extract<23:16>(v6183)
  t542 = extract<15:8>(v6183)
  t543 = extract<63:56>(v6282)
  t544 = extract<55:48>(v6282)
  t545 = extract<47:40>(v6282)
  t546 = extract<39:32>(v6282)
  t547 = extract<31:24>(v6282)
  t548 = extract<23:16>(v6282)
  t549 = extract<15:8>(v6282)
  t550 = extract<63:56>(v6405)
  t551 = extract<55:48>(v6405)
  t552 = extract<47:40>(v6405)
  t553 = extract<39:32>(v6405)
  t554 = extract<31:24>(v6405)
  t555 = extract<23:16>(v6405)
  t556 = extract<15:8>(v6405)
  t557 = extract<63:56>(v6622)
  t558 = extract<55:48>(v6622)
  t559 = extract<47:40>(v6622)
  t560 = extract<39:32>(v6622)
  t561 = extract<31:24>(v6622)
  t562 = extract<23:16>(v6622)
  t563 = extract<15:8>(v6622)
  t564 = extract<31:0>(v6643)
  t565 = (v6668 & 0x1fffff)
  t566 = (v6653 & 0x1fffff)
  t567 = extract<31:0>(v6709)
  t568 = (v6716 & 0x1fffff)
  t569 = -(v6681)
  t570 = extract<31:0>(v6770)
  t571 = -(extract<31:0>(v6770))
  t572 = (v6727 & 0x1fffff)
  t573 = (v6797 & 0x1fffff)
  t574 = extract<31:0>(v6840)
  t575 = (v6847 & 0x1fffff)
  t576 = extract<31:24>(v6850)
  t577 = extract<23:16>(v6850)
  t578 = extract<15:8>(v6850)
  t579 = extract<7:0>(v6850)
  t580 = (v6830 - v6822)
  t581 = (v6730 + v6974)
  t582 = -(v6977)
  t583 = (v6986 & 0x1fffff)
  t584 = extract<31:0>(v7009)
  t585 = (v7020 & v6974)
  t586 = (v7023 | extract<31:0>(v6972))
  t587 = (v6872 & 0x1fffff)
  t588 = -(v7031)
  t589 = (0x1fffff & v7065)
  t590 = extract<31:0>(v7098)
  t591 = (v7074 - v7049)
  t592 = (v7031 + v6875)
  t593 = -(v7241)
  t594 = (v7250 & 0x1fffff)
  t595 = (((((v7264 == 1) ? 0x1 : 0x0) & ((((~(v6966) & ~(v6970)) == 1) ? 0x1 : 0x0) | (((v7007 == 1) ? 0x1 : 0x0) & v6776))) | (((~(v7202) & ~(v7206)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7124) ^ extract<7:0>(v7098)))
  t596 = zext<?>(v7289)
  t597 = extract<63:56>(v7421)
  t598 = extract<55:48>(v7421)
  t599 = extract<47:40>(v7421)
  t600 = extract<39:32>(v7421)
  t601 = extract<31:24>(v7421)
  t602 = extract<23:16>(v7421)
  t603 = extract<15:8>(v7421)
  t604 = extract<63:56>(v7447)
  t605 = extract<55:48>(v7447)
  t606 = extract<47:40>(v7447)
  t607 = extract<39:32>(v7447)
  t608 = extract<31:24>(v7447)
  t609 = extract<23:16>(v7447)
  t610 = extract<15:8>(v7447)
  t611 = extract<63:56>(v7460)
  t612 = extract<55:48>(v7460)
  t613 = extract<47:40>(v7460)
  t614 = extract<39:32>(v7460)
  t615 = extract<31:24>(v7460)
  t616 = extract<23:16>(v7460)
  t617 = extract<15:8>(v7460)
  t618 = extract<63:56>(v7375)
  t619 = extract<55:48>(v7375)
  t620 = extract<47:40>(v7375)
  t621 = extract<39:32>(v7375)
  t622 = extract<31:24>(v7375)
  t623 = extract<23:16>(v7375)
  t624 = extract<15:8>(v7375)
  t625 = (((v7415 == 0) ? 0x1 : 0x0) & 0x24)
  t626 = zext<?>(v7500)
  t627 = extract<63:56>(v7527)
  t628 = extract<55:48>(v7527)
  t629 = extract<47:40>(v7527)
  t630 = extract<39:32>(v7527)
  t631 = extract<31:24>(v7527)
  t632 = extract<23:16>(v7527)
  t633 = extract<15:8>(v7527)
  t634 = extract<63:56>(v7596)
  t635 = extract<55:48>(v7596)
  t636 = extract<47:40>(v7596)
  t637 = extract<39:32>(v7596)
  t638 = extract<31:24>(v7596)
  t639 = extract<23:16>(v7596)
  t640 = extract<15:8>(v7596)
  t641 = extract<63:56>(v7718)
  t642 = extract<55:48>(v7718)
  t643 = extract<47:40>(v7718)
  t644 = extract<39:32>(v7718)
  t645 = extract<31:24>(v7718)
  t646 = extract<23:16>(v7718)
  t647 = extract<15:8>(v7718)
  t648 = extract<63:56>(v7835)
  t649 = extract<55:48>(v7835)
  t650 = extract<47:40>(v7835)
  t651 = extract<39:32>(v7835)
  t652 = extract<31:24>(v7835)
  t653 = extract<23:16>(v7835)
  t654 = extract<15:8>(v7835)
  t655 = extract<63:56>(v8037)
  t656 = extract<55:48>(v8037)
  t657 = extract<47:40>(v8037)
  t658 = extract<39:32>(v8037)
  t659 = extract<31:24>(v8037)
  t660 = extract<23:16>(v8037)
  t661 = extract<15:8>(v8037)
  t662 = extract<63:56>(v8132)
  t663 = extract<55:48>(v8132)
  t664 = extract<47:40>(v8132)
  t665 = extract<39:32>(v8132)
  t666 = extract<31:24>(v8132)
  t667 = extract<23:16>(v8132)
  t668 = extract<15:8>(v8132)
  t669 = extract<7:0>(v8339)
  t670 = (0x2 * extract<7:0>(v8339))
  t671 = (0x3 * extract<7:0>(v8339))
  t672 = (0x4 * extract<7:0>(v8339))
  t673 = (0x5 * extract<7:0>(v8339))
  t674 = (0x6 * extract<7:0>(v8339))
  t675 = (0x7 * extract<7:0>(v8339))
  t676 = (0x8 * extract<7:0>(v8339))
  t677 = (0x9 * extract<7:0>(v8339))
  t678 = (0xa * extract<7:0>(v8339))
  t679 = (0xb * extract<7:0>(v8339))
  t680 = (0xc * extract<7:0>(v8339))
  t681 = (0xd * extract<7:0>(v8339))
  t682 = (0xe * extract<7:0>(v8339))
  t683 = (0xf * extract<7:0>(v8339))
  t684 = (0x10 * extract<7:0>(v8339))
  t685 = (0x11 * extract<7:0>(v8339))
  t686 = (0x12 * extract<7:0>(v8339))
  t687 = (0x13 * extract<7:0>(v8339))
  t688 = (0x14 * extract<7:0>(v8339))
  t689 = (0x15 * extract<7:0>(v8339))
  t690 = (0x16 * extract<7:0>(v8339))
  t691 = (0x17 * extract<7:0>(v8339))
  t692 = (0x18 * extract<7:0>(v8339))
  t693 = (0x19 * extract<7:0>(v8339))
  t694 = (0x1a * extract<7:0>(v8339))
  t695 = (0x1b * extract<7:0>(v8339))
  t696 = (0x1c * extract<7:0>(v8339))
  t697 = (0x1d * extract<7:0>(v8339))
  t698 = (0x1e * extract<7:0>(v8339))
  t699 = (0x1f * extract<7:0>(v8339))
  t700 = (0x20 * extract<7:0>(v8339))
  t701 = (0x21 * extract<7:0>(v8339))
  t702 = (0x22 * extract<7:0>(v8339))
  t703 = (0x23 * extract<7:0>(v8339))
  t704 = (0x24 * extract<7:0>(v8339))
  t705 = (0x25 * extract<7:0>(v8339))
  t706 = (0x26 * extract<7:0>(v8339))
  t707 = (0x27 * extract<7:0>(v8339))
  t708 = (0x28 * extract<7:0>(v8339))
  t709 = (0x29 * extract<7:0>(v8339))
  t710 = (0x2a * extract<7:0>(v8339))
  t711 = (0x2b * extract<7:0>(v8339))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14187f24d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14078cbdb: mov rbp, rsp
    rbp = v2770;

    // 0x14078cbe5: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14078cbed: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14078cbfc: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x14078cc23: mov r8, rdx
    r8 = v2835;

    // 0x14078cc3f: mov r10, rdx
    r10 = v2867;

    // 0x14078cc49: mov rcx, rax
    rcx = v2871;

    // 0x14078cc4f: mov rdx, rcx
    rdx = v2875;

    // 0x14078cc62: imul rsi, r10
    rsi = v2895;

    // 0x14078cc66: mov r14, r10
    r14 = v2869;

    // 0x14078cc8c: imul rdx, r14
    rdx = v2944;

    // 0x14078ccaa: mov rcx, rax
    rcx = v2992;

    // 0x14078cce1: mov rcx, r8
    rcx = v2837;

    // 0x14078cce4: or rcx, rsi
    rcx = v3051;

    // 0x14078cce7: mov r8, rsi
    r8 = v3051;

    // 0x14078ccee: imul rdx, rcx
    rdx = v3012;

    // 0x14078cd26: mov rdx, rax
    rdx = v2992;

    // 0x14078cd39: imul rsi, rcx
    rsi = v3154;

    // 0x14078cd54: mov rdx, rax
    rdx = v2992;

    // 0x14078cd67: imul rsi, rcx
    rsi = v3214;

    // 0x14078cdb0: imul rsi, r14
    rsi = v3303;

    // 0x14078cdd0: imul rcx, r8
    rcx = v3333;

    // 0x14078cde6: mov rdi, rdx
    rdi = v3383;

    // 0x14078ce17: imul rdx, rdi
    rdx = v3436;

    // 0x14078ce25: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14078ce2d: mov rcx, rax
    rcx = v3483;

    // 0x14078ce30: mov rdi, rax
    rdi = v3483;

    // 0x14078ce45: mov rax, rcx
    rax = v3500;

    // 0x14078ce4b: mov rsi, rax
    rsi = v3511;

    // 0x14078ce7c: mov rdi, rdx
    rdi = v3552;

    // 0x14078ce7f: add rax, rsi
    rax = v3516;

    // 0x14078ce8d: mov r9, r12
    r9 = v2673;

    // 0x14078ceb9: mov rsi, rax
    rsi = v3558;

    // 0x14078cec6: mov rcx, rax
    rcx = v3558;

    // 0x14078cee5: mov rdx, qword ptr [r9]
    rdx = v2710;

    // 0x14078ceef: mov rdx, qword ptr [r9 + 8]
    rdx = v2048;

    // 0x14078cef7: mov rdx, qword ptr [r9 + 0x30]
    rdx = v2050;

    // 0x14078ceff: mov r12, qword ptr [r9 + 0x50]
    r12 = v2054;

    // 0x14078cf03: mov rdx, qword ptr [r9 + 0x88]
    rdx = v2058;

    // 0x14078cf0e: mov rdx, qword ptr [r9 + 0xe8]
    rdx = v2051;

    // 0x14078cf1c: mov rdx, qword ptr [r9 + 0xf8]
    rdx = v2053;

    // 0x14078cf2a: mov rdx, qword ptr [r9 + 0x100]
    rdx = v2055;

    // 0x14078cf38: mov rdx, qword ptr [r9 + 0x120]
    rdx = v2057;

    // 0x14078cf43: mov rdx, qword ptr [r9 + 0x158]
    rdx = v2059;

    // 0x14078cf4e: mov rdx, qword ptr [r9 + 0x170]
    rdx = v2049;

    // 0x14078cf93: mov r9, qword ptr [rbp - 0x38]
    r9 = v3114;

    // 0x14078cff8: mov rdi, rcx
    rdi = v4080;

    // 0x14078d002: mov r9, qword ptr [rbp - 0x78]
    r9 = v3483;

    // 0x14078d006: mov rcx, r9
    rcx = v4100;

    // 0x14078d017: mov rax, rcx
    rax = v4104;

    // 0x14078d01d: mov rsi, rax
    rsi = v4115;

    // 0x14078d028: mov r14, qword ptr [rbp - 0x30]
    r14 = v3522;

    // 0x14078d043: mov r13, qword ptr [rbp - 0x48]
    r13 = v2907;

    // 0x14078d047: imul rdi, r13
    rdi = v4154;

    // 0x14078d055: mov rax, r9
    rax = v4100;

    // 0x14078d058: mov r11, r9
    r11 = v4100;

    // 0x14078d06b: add rax, rsi
    rax = v4120;

    // 0x14078d07a: lea r10, [rax + rsi]
    r10 = v4204;

    // 0x14078d08b: add rsi, rsi
    rsi = v4210;

    // 0x14078d08e: mov r9, r10
    r9 = v4206;

    // 0x14078d091: sub r10, rsi
    r10 = v4206;

    // 0x14078d094: mov rsi, rax
    rsi = v4188;

    // 0x14078d0a0: mov rsi, rax
    rsi = v4188;

    // 0x14078d0ea: imul rcx, qword ptr [rbp - 0x10]
    rcx = v4368;

    // 0x14078d103: mov r9, qword ptr [rbp - 0x88]
    r9 = v3782;

    // 0x14078d10a: mov rsi, r9
    rsi = v4419;

    // 0x14078d10d: xor rsi, rdx
    rsi = t1;

    // 0x14078d110: imul rsi, rdx
    rsi = t2;

    // 0x14078d114: mov rcx, rsi
    rcx = v4430;

    // 0x14078d117: shr rcx, 0x3c
    rcx = t3;

    // 0x14078d11b: mov rax, rsi
    rax = v4430;

    // 0x14078d11e: shr rax, 0x20
    rax = t4;

    // 0x14078d122: shr rax, cl
    rax = t5;

    // 0x14078d12f: mov r8, r9
    r8 = v4419;

    // 0x14078d132: mov r10, r9
    r10 = v4419;

    // 0x14078d135: xor r8, rdi
    r8 = t6;

    // 0x14078d138: imul r8, rdi
    r8 = t7;

    // 0x14078d13c: mov rcx, r8
    rcx = v4472;

    // 0x14078d13f: shr rcx, 0x3c
    rcx = t8;

    // 0x14078d143: mov r9, r8
    r9 = v4472;

    // 0x14078d146: shr r9, 0x20
    r9 = t9;

    // 0x14078d14a: shr r9, cl
    r9 = t10;

    // 0x14078d14d: xor rax, rsi
    rax = t11;

    // 0x14078d150: imul rax, rdx
    rax = t12;

    // 0x14078d154: xor r9, r8
    r9 = t13;

    // 0x14078d157: imul r9, rdi
    r9 = t14;

    // 0x14078d15b: xor r9, rax
    r9 = t15;

    // 0x14078d168: add rdx, r9
    rdx = t16;

    // 0x14078d175: mov rdi, r10
    rdi = v4463;

    // 0x14078d178: xor rdi, rsi
    rdi = t17;

    // 0x14078d17b: imul rdi, rsi
    rdi = t18;

    // 0x14078d17f: mov rcx, rdi
    rcx = v4551;

    // 0x14078d182: shr rcx, 0x3c
    rcx = t19;

    // 0x14078d186: mov r8, rdi
    r8 = v4551;

    // 0x14078d189: shr r8, 0x20
    r8 = t20;

    // 0x14078d18d: shr r8, cl
    r8 = t21;

    // 0x14078d190: xor r8, rdi
    r8 = t22;

    // 0x14078d193: imul r8, rsi
    r8 = t23;

    // 0x14078d197: xor r8, rax
    r8 = t24;

    // 0x14078d1a4: xor rdi, r8
    rdi = t25;

    // 0x14078d1b1: mov r8, r10
    r8 = v4463;

    // 0x14078d1b4: xor r8, rsi
    r8 = t26;

    // 0x14078d1b7: imul r8, rsi
    r8 = t27;

    // 0x14078d1bb: mov rcx, r8
    rcx = v4618;

    // 0x14078d1be: shr rcx, 0x3c
    rcx = t28;

    // 0x14078d1c2: mov r9, r8
    r9 = v4618;

    // 0x14078d1c5: shr r9, 0x20
    r9 = t29;

    // 0x14078d1c9: shr r9, cl
    r9 = t30;

    // 0x14078d1cc: xor r9, r8
    r9 = t31;

    // 0x14078d1cf: imul r9, rsi
    r9 = t32;

    // 0x14078d1d3: xor r9, rax
    r9 = t33;

    // 0x14078d1e0: xor rcx, r9
    rcx = t34;

    // 0x14078d1e5: or rcx, rdi
    rcx = t35;

    // 0x14078d1e8: sete sil
    rsi = t36;

    // 0x14078d1f6: mov r8, r10
    r8 = v4463;

    // 0x14078d1f9: xor r8, rdi
    r8 = t37;

    // 0x14078d1fc: imul r8, rdi
    r8 = t38;

    // 0x14078d200: mov rcx, r8
    rcx = v4701;

    // 0x14078d203: shr rcx, 0x3c
    rcx = t39;

    // 0x14078d207: mov r9, r8
    r9 = v4701;

    // 0x14078d20a: shr r9, 0x20
    r9 = t40;

    // 0x14078d20e: shr r9, cl
    r9 = t41;

    // 0x14078d21b: mov r10, qword ptr [rbp - 0x90]
    r10 = v3795;

    // 0x14078d222: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3174;

    // 0x14078d22a: xor r9, r8
    r9 = t42;

    // 0x14078d22d: imul r9, rdi
    r9 = t43;

    // 0x14078d231: xor r9, rax
    r9 = t44;

    // 0x14078d243: sete al
    rax = t45;

    // 0x14078d246: and eax, esi
    rax = t46;

    // 0x14078d248: imul rax, rdx
    rax = t47;

    // 0x14078d256: mov rdi, r12
    rdi = v3754;

    // 0x14078d259: xor rdi, rsi
    rdi = t48;

    // 0x14078d25c: imul rdi, rsi
    rdi = t49;

    // 0x14078d260: mov rcx, rdi
    rcx = v4807;

    // 0x14078d263: shr rcx, 0x3c
    rcx = t50;

    // 0x14078d267: mov rdx, rdi
    rdx = v4807;

    // 0x14078d26a: shr rdx, 0x20
    rdx = t51;

    // 0x14078d26e: shr rdx, cl
    rdx = t52;

    // 0x14078d271: xor rdx, rdi
    rdx = t53;

    // 0x14078d27e: mov r9, r12
    r9 = v3754;

    // 0x14078d281: xor r9, r8
    r9 = t54;

    // 0x14078d284: imul r9, r8
    r9 = t55;

    // 0x14078d288: mov rcx, r9
    rcx = v4854;

    // 0x14078d28b: shr rcx, 0x3c
    rcx = t56;

    // 0x14078d28f: mov rdi, r9
    rdi = v4854;

    // 0x14078d292: shr rdi, 0x20
    rdi = t57;

    // 0x14078d296: shr rdi, cl
    rdi = t58;

    // 0x14078d299: imul rdx, rsi
    rdx = t59;

    // 0x14078d29d: xor rdi, r9
    rdi = t60;

    // 0x14078d2a0: imul rdi, r8
    rdi = t61;

    // 0x14078d2a4: xor rdi, rdx
    rdi = t62;

    // 0x14078d2b1: mov r8, r12
    r8 = v3754;

    // 0x14078d2b4: xor r8, rsi
    r8 = t63;

    // 0x14078d2b7: imul r8, rsi
    r8 = t64;

    // 0x14078d2bb: mov rcx, r8
    rcx = v4916;

    // 0x14078d2be: shr rcx, 0x3c
    rcx = t65;

    // 0x14078d2c2: mov r9, r8
    r9 = v4916;

    // 0x14078d2c5: shr r9, 0x20
    r9 = t66;

    // 0x14078d2c9: shr r9, cl
    r9 = t67;

    // 0x14078d2d6: xor rcx, rdi
    rcx = t68;

    // 0x14078d2d9: xor r9, r8
    r9 = t69;

    // 0x14078d2dc: imul r9, rsi
    r9 = t70;

    // 0x14078d2e0: xor r9, rdx
    r9 = t71;

    // 0x14078d2ed: xor rdi, r9
    rdi = t72;

    // 0x14078d2f0: or rdi, rcx
    rdi = t73;

    // 0x14078d2fd: mov r8, r12
    r8 = v3754;

    // 0x14078d300: xor r8, rsi
    r8 = t74;

    // 0x14078d303: imul r8, rsi
    r8 = t75;

    // 0x14078d307: mov rcx, r8
    rcx = v4999;

    // 0x14078d30a: shr rcx, 0x3c
    rcx = t76;

    // 0x14078d30e: mov r9, r8
    r9 = v4999;

    // 0x14078d311: shr r9, 0x20
    r9 = t77;

    // 0x14078d315: shr r9, cl
    r9 = t78;

    // 0x14078d318: xor r9, r8
    r9 = t79;

    // 0x14078d31b: imul r9, rsi
    r9 = t80;

    // 0x14078d31f: xor r9, rdx
    r9 = t81;

    // 0x14078d32c: xor rcx, r9
    rcx = t82;

    // 0x14078d32f: mov r15, qword ptr [rbp - 0x68]
    r15 = v2807;

    // 0x14078d336: mov r8, r13
    r8 = v4162;

    // 0x14078d34a: sub rsi, rax
    rsi = t83;

    // 0x14078d34d: add rsi, 0x1a852
    rsi = t84;

    // 0x14078d354: imul rsi, r9
    rsi = v5089;

    // 0x14078d358: or rcx, rdi
    rcx = t85;

    // 0x14078d360: sete cl
    rcx = t86;

    // 0x14078d363: and ecx, r8d
    rcx = t87;

    // 0x14078d366: mov r10, rcx
    r10 = v5113;

    // 0x14078d377: mov r8, r12
    r8 = v3754;

    // 0x14078d37a: xor r8, rdi
    r8 = t88;

    // 0x14078d37d: imul r8, rdi
    r8 = t89;

    // 0x14078d381: mov rcx, r8
    rcx = v5144;

    // 0x14078d384: shr rcx, 0x3c
    rcx = t90;

    // 0x14078d388: mov r9, r8
    r9 = v5144;

    // 0x14078d38b: shr r9, 0x20
    r9 = t91;

    // 0x14078d38f: shr r9, cl
    r9 = t92;

    // 0x14078d392: xor r9, r8
    r9 = t93;

    // 0x14078d395: imul r9, rdi
    r9 = t94;

    // 0x14078d399: xor r9, rdx
    r9 = t95;

    // 0x14078d3a3: add rsi, rax
    rsi = t96;

    // 0x14078d3a6: mov rcx, r9
    rcx = v5184;

    // 0x14078d3a9: sub rcx, rsi
    rcx = t97;

    // 0x14078d3b6: add r14, rcx
    r14 = t98;

    // 0x14078d3c3: mov r8, r12
    r8 = v3754;

    // 0x14078d3c6: xor r8, rdx
    r8 = t99;

    // 0x14078d3c9: imul r8, rdx
    r8 = t100;

    // 0x14078d3cd: mov rcx, r8
    rcx = v5241;

    // 0x14078d3d0: shr rcx, 0x3c
    rcx = t101;

    // 0x14078d3d4: mov rdi, r8
    rdi = v5241;

    // 0x14078d3d7: shr rdi, 0x20
    rdi = t102;

    // 0x14078d3db: shr rdi, cl
    rdi = t103;

    // 0x14078d3de: imul r14, r10
    r14 = t104;

    // 0x14078d3e2: add r14, rsi
    r14 = t105;

    // 0x14078d3e5: xor rdi, r8
    rdi = t106;

    // 0x14078d3e8: imul rdi, rdx
    rdi = t107;

    // 0x14078d3f6: mov r8, r12
    r8 = v3754;

    // 0x14078d3f9: xor r8, rsi
    r8 = t108;

    // 0x14078d3fc: imul r8, rsi
    r8 = t109;

    // 0x14078d400: mov rcx, r8
    rcx = v5304;

    // 0x14078d403: shr rcx, 0x3c
    rcx = t110;

    // 0x14078d407: mov rdx, r8
    rdx = v5304;

    // 0x14078d40a: shr rdx, 0x20
    rdx = t111;

    // 0x14078d40e: shr rdx, cl
    rdx = t112;

    // 0x14078d411: xor rdx, r8
    rdx = t113;

    // 0x14078d414: imul rdx, rsi
    rdx = t114;

    // 0x14078d418: xor rdi, rdx
    rdi = t115;

    // 0x14078d425: mov r9, r12
    r9 = v3754;

    // 0x14078d428: xor r9, r8
    r9 = t116;

    // 0x14078d42b: imul r9, r8
    r9 = t117;

    // 0x14078d42f: mov rcx, r9
    rcx = v5362;

    // 0x14078d432: shr rcx, 0x3c
    rcx = t118;

    // 0x14078d436: mov rsi, r9
    rsi = v5362;

    // 0x14078d439: shr rsi, 0x20
    rsi = t119;

    // 0x14078d43d: shr rsi, cl
    rsi = t120;

    // 0x14078d44a: xor rcx, rdi
    rcx = t121;

    // 0x14078d44d: mov r13, rcx
    r13 = v5393;

    // 0x14078d457: xor rsi, r9
    rsi = t122;

    // 0x14078d45a: imul rsi, r8
    rsi = t123;

    // 0x14078d45e: xor rsi, rdx
    rsi = t124;

    // 0x14078d46b: mov r8, r12
    r8 = v3754;

    // 0x14078d46e: xor r8, rdi
    r8 = t125;

    // 0x14078d471: imul r8, rdi
    r8 = t126;

    // 0x14078d475: mov rcx, r8
    rcx = v5442;

    // 0x14078d478: shr rcx, 0x3c
    rcx = t127;

    // 0x14078d47c: mov r9, r8
    r9 = v5442;

    // 0x14078d47f: shr r9, 0x20
    r9 = t128;

    // 0x14078d483: shr r9, cl
    r9 = t129;

    // 0x14078d490: xor r10, rsi
    r10 = t130;

    // 0x14078d49a: xor r9, r8
    r9 = t131;

    // 0x14078d49d: imul r9, rdi
    r9 = t132;

    // 0x14078d4a1: xor r9, rdx
    r9 = t133;

    // 0x14078d4ae: xor rcx, r9
    rcx = t134;

    // 0x14078d4b1: mov rdi, rcx
    rdi = v5511;

    // 0x14078d4bb: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3051;

    // 0x14078d4ce: sub rbx, r14
    rbx = t135;

    // 0x14078d4d8: imul rbx, rcx
    rbx = v5544;

    // 0x14078d4dc: or r10, r13
    r10 = t136;

    // 0x14078d4df: or r10, rdi
    r10 = t137;

    // 0x14078d4e7: sete cl
    rcx = t138;

    // 0x14078d4ea: and ecx, esi
    rcx = t139;

    // 0x14078d4ec: mov r13, rcx
    r13 = v5588;

    // 0x14078d4fd: mov rdi, r12
    rdi = v3754;

    // 0x14078d500: xor rdi, rsi
    rdi = t140;

    // 0x14078d503: imul rdi, rsi
    rdi = t141;

    // 0x14078d507: mov rcx, rdi
    rcx = v5619;

    // 0x14078d50a: shr rcx, 0x3c
    rcx = t142;

    // 0x14078d50e: mov r8, rdi
    r8 = v5619;

    // 0x14078d511: shr r8, 0x20
    r8 = t143;

    // 0x14078d515: shr r8, cl
    r8 = t144;

    // 0x14078d518: xor r8, rdi
    r8 = t145;

    // 0x14078d51b: imul r8, rsi
    r8 = t146;

    // 0x14078d51f: xor r8, rdx
    r8 = t147;

    // 0x14078d529: mov rcx, r8
    rcx = v5659;

    // 0x14078d52c: sub rcx, r14
    rcx = t148;

    // 0x14078d52f: sub rcx, rbx
    rcx = t149;

    // 0x14078d53c: add rax, rcx
    rax = t150;

    // 0x14078d549: mov r8, r11
    r8 = v4172;

    // 0x14078d54c: xor r8, rsi
    r8 = v5705;

    // 0x14078d553: mov rcx, r8
    rcx = v5716;

    // 0x14078d55a: mov rdx, r8
    rdx = v5716;

    // 0x14078d571: mov r10, r11
    r10 = v4172;

    // 0x14078d574: xor r10, r9
    r10 = v5752;

    // 0x14078d57b: mov rcx, r10
    rcx = v5763;

    // 0x14078d582: mov r8, r10
    r8 = v5763;

    // 0x14078d5a4: mov r9, r11
    r9 = v4172;

    // 0x14078d5a7: xor r9, rsi
    r9 = v5814;

    // 0x14078d5ae: mov rcx, r9
    rcx = v5825;

    // 0x14078d5b5: mov r10, r9
    r10 = v5825;

    // 0x14078d5e3: imul rax, r13
    rax = t151;

    // 0x14078d5f5: mov r13, qword ptr [rbp - 0x10]
    r13 = v3383;

    // 0x14078d5fc: lea rdi, [rbx + rax]
    rdi = t152;

    // 0x14078d600: add rdi, r14
    rdi = t153;

    // 0x14078d60d: sub rsi, rdi
    rsi = t154;

    // 0x14078d618: imul rsi, r9
    rsi = v5930;

    // 0x14078d62d: mov r10, r11
    r10 = v4172;

    // 0x14078d630: mov r15, r11
    r15 = v4172;

    // 0x14078d633: xor r10, r9
    r10 = v5964;

    // 0x14078d63a: mov rcx, r10
    rcx = v5977;

    // 0x14078d641: mov r11, r10
    r11 = v5977;

    // 0x14078d66c: mov r13, r9
    r13 = v6048;

    // 0x14078d679: mov r10, r15
    r10 = v5968;

    // 0x14078d67c: xor r10, r9
    r10 = v6052;

    // 0x14078d683: mov rcx, r10
    rcx = v6063;

    // 0x14078d68a: mov r11, r10
    r11 = v6063;

    // 0x14078d6a5: sub r11, r14
    r11 = t155;

    // 0x14078d6a8: sub r11, rbx
    r11 = t156;

    // 0x14078d6ab: sub r11, rax
    r11 = t157;

    // 0x14078d6ae: sub r11, rsi
    r11 = t158;

    // 0x14078d6bb: add rax, r11
    rax = t159;

    // 0x14078d6be: add rdi, qword ptr [rbp - 0x98]
    rdi = t160;

    // 0x14078d6c5: add rdi, rsi
    rdi = t161;

    // 0x14078d6cc: mov r10, r13
    r10 = v6094;

    // 0x14078d6cf: add rdi, rax
    rdi = v6169;

    // 0x14078d6d9: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2807;

    // 0x14078d6e5: mov r13, qword ptr [rbp - 0x80]
    r13 = v3849;

    // 0x14078d6e9: mov rax, r13
    rax = v6221;

    // 0x14078d6ef: sub r12, rax
    r12 = v3754;

    // 0x14078d6f2: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5061;

    // 0x14078d6f6: imul r12, rbx
    r12 = v6232;

    // 0x14078d6fa: add r12, rax
    r12 = v6242;

    // 0x14078d707: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3728;

    // 0x14078d70b: imul rax, rdx
    rax = t162;

    // 0x14078d70f: sub rdx, r12
    rdx = t163;

    // 0x14078d712: mov rcx, rdx
    rcx = v6262;

    // 0x14078d715: mov rdi, rdx
    rdi = v6262;

    // 0x14078d718: mov r14, qword ptr [rbp - 0x18]
    r14 = v5113;

    // 0x14078d71c: imul rcx, r14
    rcx = t164;

    // 0x14078d720: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5588;

    // 0x14078d724: or rdx, qword ptr [rbp - 0x48]
    rdx = t165;

    // 0x14078d728: sub rax, r12
    rax = t166;

    // 0x14078d72b: sub rax, rcx
    rax = t167;

    // 0x14078d72e: imul rax, rdx
    rax = t168;

    // 0x14078d732: mov r9, rdx
    r9 = v6282;

    // 0x14078d73c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3808;

    // 0x14078d740: sub rdx, r12
    rdx = t169;

    // 0x14078d743: sub rdx, rcx
    rdx = t170;

    // 0x14078d746: add rcx, rax
    rcx = t171;

    // 0x14078d749: sub rdx, rax
    rdx = t172;

    // 0x14078d74c: lea rax, [rcx + r12]
    rax = t173;

    // 0x14078d750: sub rdi, rcx
    rdi = t174;

    // 0x14078d753: mov r8, qword ptr [rbp - 0x30]
    r8 = v5938;

    // 0x14078d757: imul rdx, r8
    rdx = v6348;

    // 0x14078d75b: add rax, rdx
    rax = t175;

    // 0x14078d75e: sub rdi, rdx
    rdi = t176;

    // 0x14078d765: mov r11, r10
    r11 = v6181;

    // 0x14078d76c: add rdi, rax
    rdi = v6372;

    // 0x14078d787: mov rdi, rsi
    rdi = v6202;

    // 0x14078d79b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3821;

    // 0x14078d79f: sub rax, rcx
    rax = t177;

    // 0x14078d7a2: imul rax, rbx
    rax = v6469;

    // 0x14078d7a6: add rax, rcx
    rax = t178;

    // 0x14078d7b3: mov r10, qword ptr [rbp - 0x28]
    r10 = v3741;

    // 0x14078d7b7: imul rcx, r10
    rcx = t179;

    // 0x14078d7bb: sub r10, rax
    r10 = t180;

    // 0x14078d7be: mov rdx, r14
    rdx = v6274;

    // 0x14078d7c1: imul rdx, r10
    rdx = t181;

    // 0x14078d7c5: sub rcx, rax
    rcx = t182;

    // 0x14078d7c8: sub rcx, rdx
    rcx = t183;

    // 0x14078d7cb: imul rcx, r9
    rcx = t184;

    // 0x14078d7dc: sub rsi, rax
    rsi = t185;

    // 0x14078d7df: sub rsi, rdx
    rsi = t186;

    // 0x14078d7e2: add rdx, rcx
    rdx = t187;

    // 0x14078d7e5: sub rsi, rcx
    rsi = t188;

    // 0x14078d7f2: add rcx, rsi
    rcx = t189;

    // 0x14078d7f5: add rax, rdx
    rax = t190;

    // 0x14078d7f8: sub r10, rdx
    r10 = t191;

    // 0x14078d7fb: imul rcx, r8
    rcx = v6574;

    // 0x14078d7ff: add rax, rcx
    rax = t192;

    // 0x14078d802: sub r10, rcx
    r10 = t193;

    // 0x14078d809: add r10, rax
    r10 = v6602;

    // 0x14078d813: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3756;

    // 0x14078d817: or eax, ecx
    rax = t194;

    // 0x14078d819: lea edx, [rcx + r13]
    rdx = t195;

    // 0x14078d81d: mov edi, edx
    rdi = t195;

    // 0x14078d827: mov eax, ecx
    rax = t196;

    // 0x14078d829: mov rsi, rcx
    rsi = v6643;

    // 0x14078d82c: and eax, r11d
    rax = t197;

    // 0x14078d82f: and edi, r11d
    rdi = t198;

    // 0x14078d835: mov rcx, r13
    rcx = v6221;

    // 0x14078d83c: mov r12, rsi
    r12 = v6671;

    // 0x14078d83f: mov r14, rsi
    r14 = v6671;

    // 0x14078d842: shr r12, 0x15
    r12 = t199;

    // 0x14078d846: mov esi, r12d
    rsi = t200;

    // 0x14078d849: and esi, r11d
    rsi = t201;

    // 0x14078d84c: lea r9d, [rcx + r12]
    r9 = t202;

    // 0x14078d850: or r12d, ecx
    r12 = t203;

    // 0x14078d85e: seta al
    rax = t204;

    // 0x14078d864: add r9d, ebx
    r9 = t202;

    // 0x14078d867: mov r8d, r9d
    r8 = t202;

    // 0x14078d86d: sub r9d, eax
    r9 = t205;

    // 0x14078d870: mov r10d, r9d
    r10 = t205;

    // 0x14078d873: shl r9, 0x15
    r9 = t206;

    // 0x14078d877: or rdx, r9
    rdx = v6808;

    // 0x14078d87a: and r8d, r11d
    r8 = t207;

    // 0x14078d87d: and r10d, r11d
    r10 = t208;

    // 0x14078d880: mov r9, r14
    r9 = v6707;

    // 0x14078d883: shr r9, 0x2a
    r9 = t209;

    // 0x14078d887: mov eax, r9d
    rax = t210;

    // 0x14078d88a: and eax, r11d
    rax = t211;

    // 0x14078d894: lea eax, [r9 + r13]
    rax = t212;

    // 0x14078d898: or r9d, r13d
    r9 = t213;

    // 0x14078d8af: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3245;

    // 0x14078d8b6: mov r14b, byte ptr [rbp - 2]
    r14 = t214;

    // 0x14078d8dc: seta r14b
    r14 = t215;

    // 0x14078d8e0: mov ecx, dword ptr [rbp - 0x28]
    rcx = t216;

    // 0x14078d8e3: add r12d, ecx
    r12 = t217;

    // 0x14078d8e6: neg r12d
    r12 = t218;

    // 0x14078d8f2: sete bl
    rbx = t219;

    // 0x14078d8ff: and r12, rdx
    r12 = t220;

    // 0x14078d902: mov edx, ebx
    rdx = t221;

    // 0x14078d904: and edx, ecx
    rdx = t222;

    // 0x14078d906: or edx, r14d
    rdx = t223;

    // 0x14078d909: add eax, esi
    rax = t212;

    // 0x14078d90b: mov r10d, eax
    r10 = t212;

    // 0x14078d90e: and r10d, r11d
    r10 = t224;

    // 0x14078d914: sub eax, edx
    rax = t225;

    // 0x14078d916: and r11d, eax
    r11 = t226;

    // 0x14078d919: shl rax, 0x2a
    rax = t227;

    // 0x14078d91d: or r12, rax
    r12 = t228;

    // 0x14078d920: mov rax, qword ptr [rbp - 0x20]
    rax = v3756;

    // 0x14078d924: shr rax, 0x3f
    rax = t229;

    // 0x14078d928: mov r8, qword ptr [rbp - 0x80]
    r8 = v3849;

    // 0x14078d930: mov ecx, eax
    rcx = t230;

    // 0x14078d932: xor cl, r8b
    rcx = t231;

    // 0x14078d935: or al, r8b
    rax = v7098;

    // 0x14078d938: xor al, cl
    rax = t232;

    // 0x14078d952: sete cl
    rcx = t233;

    // 0x14078d955: and cl, r15b
    rcx = t234;

    // 0x14078d958: or cl, r8b
    rcx = t234;

    // 0x14078d95b: xor cl, al
    rcx = t235;

    // 0x14078d960: seta al
    rax = t236;

    // 0x14078d96d: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3464;

    // 0x14078d974: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4398;

    // 0x14078d97f: and bl, byte ptr [rbp - 0x28]
    rbx = t237;

    // 0x14078d982: or r14b, bl
    r14 = t238;

    // 0x14078d985: add edx, r9d
    rdx = t239;

    // 0x14078d988: neg edx
    rdx = t240;

    // 0x14078d990: sete dl
    rdx = t241;

    // 0x14078d993: and dl, r14b
    rdx = t242;

    // 0x14078d996: or dl, al
    rdx = t243;

    // 0x14078d998: xor dl, cl
    rdx = t244;

    // 0x14078d99a: movzx eax, dl
    rax = t245;

    // 0x14078d99d: shl rax, 0x3f
    rax = t246;

    // 0x14078d9a1: btr r12, 0x3f
    r12 = t247;

    // 0x14078d9a6: or r12, rax
    r12 = t248;

    // 0x14078d9a9: mov r14, qword ptr [rbp - 0x30]
    r14 = v5938;

    // 0x14078d9ad: mov rsi, r14
    rsi = v7310;

    // 0x14078d9b0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5113;

    // 0x14078d9b4: or rsi, rdx
    rsi = t249;

    // 0x14078d9b7: mov r15, qword ptr [rbp - 0xa8]
    r15 = v6282;

    // 0x14078d9be: or rsi, r15
    rsi = t250;

    // 0x14078d9c1: mov r8, qword ptr [rbp - 0x10]
    r8 = v6181;

    // 0x14078d9c5: or rsi, r8
    rsi = v7325;

    // 0x14078d9c8: mov rax, rsi
    rax = v7334;

    // 0x14078d9cb: mov r13, qword ptr [rbp - 0x38]
    r13 = v5061;

    // 0x14078d9cf: or rax, r13
    rax = t251;

    // 0x14078d9d2: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3756;

    // 0x14078d9d6: sub rbx, r12
    rbx = t252;

    // 0x14078d9d9: imul rbx, rax
    rbx = t253;

    // 0x14078d9dd: mov rax, qword ptr [rbp - 0xc0]
    rax = v5511;

    // 0x14078d9e4: or rax, qword ptr [rbp - 0xc8]
    rax = t254;

    // 0x14078d9eb: add rbx, r12
    rbx = t255;

    // 0x14078d9ee: or r8, r14
    r8 = v7310;

    // 0x14078d9fa: mov r9b, byte ptr [rbp - 3]
    r9 = t256;

    // 0x14078da01: or rax, qword ptr [rbp - 0xd0]
    rax = t257;

    // 0x14078da12: mov r10, qword ptr [rbp - 0xb8]
    r10 = v6183;

    // 0x14078da19: lea r11, [rax + r10 + 0x60fec]
    r11 = t258;

    // 0x14078da25: mov r10, qword ptr [rbp - 0x108]
    r10 = v3583;

    // 0x14078da2f: mov r11, qword ptr [rbp - 0xb0]
    r11 = v6405;

    // 0x14078da3a: mov r11, qword ptr [rbp - 0x60]
    r11 = v6622;

    // 0x14078da49: setne bl
    rbx = t259;

    // 0x14078da4c: or bl, r9b
    rbx = t259;

    // 0x14078da4f: and bl, dil
    rbx = t260;

    // 0x14078da52: movzx edi, bl
    rdi = t261;

    // 0x14078da55: or rdi, r8
    rdi = t262;

    // 0x14078da62: imul r9, rdi
    r9 = t263;

    // 0x14078da70: add rdi, r9
    rdi = t264;

    // 0x14078da73: imul rdi, qword ptr [rbp - 0x128]
    rdi = t265;

    // 0x14078da82: mov r9, qword ptr [rbp - 0x130]
    r9 = v3275;

    // 0x14078da89: sub r9, r12
    r9 = t266;

    // 0x14078da96: add rdi, r9
    rdi = t267;

    // 0x14078da99: imul rdi, r13
    rdi = v7554;

    // 0x14078da9d: mov r11, qword ptr [rbp - 0x118]
    r11 = v3769;

    // 0x14078daa4: sub r11, r12
    r11 = t268;

    // 0x14078daa7: sub r11, rdi
    r11 = t269;

    // 0x14078daaa: imul r11, rsi
    r11 = t270;

    // 0x14078daae: add r11, rdi
    r11 = t271;

    // 0x14078dab1: add r11, r12
    r11 = t272;

    // 0x14078dabb: or rcx, qword ptr [rbp - 0x140]
    rcx = v2835;

    // 0x14078dac2: or rcx, rdx
    rcx = v7314;

    // 0x14078dac5: mov rbx, r15
    rbx = v7323;

    // 0x14078dac8: mov rsi, r15
    rsi = v7323;

    // 0x14078dacb: or rsi, rcx
    rsi = t273;

    // 0x14078dace: mov r9, qword ptr [rbp - 0x78]
    r9 = v3483;

    // 0x14078dad2: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4080;

    // 0x14078dadc: imul rsi, r9
    rsi = t274;

    // 0x14078dae0: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4342;

    // 0x14078daea: add rdi, rsi
    rdi = t275;

    // 0x14078daed: sub r11, rsi
    r11 = t276;

    // 0x14078daf0: sub r9, rsi
    r9 = t277;

    // 0x14078daf3: imul r11, r14
    r11 = v7674;

    // 0x14078daf7: mov r15, r14
    r15 = v7310;

    // 0x14078dafa: add rdi, r11
    rdi = t278;

    // 0x14078dafd: sub r9, r11
    r9 = t279;

    // 0x14078db00: mov r14, qword ptr [rbp - 0x10]
    r14 = v6181;

    // 0x14078db08: add r9, rdi
    r9 = v7696;

    // 0x14078db1c: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3782;

    // 0x14078db23: imul rsi, rdi
    rsi = t280;

    // 0x14078db27: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6426;

    // 0x14078db2b: sub rdi, rdx
    rdi = t281;

    // 0x14078db38: add rdi, r9
    rdi = t282;

    // 0x14078db3b: imul rcx, rdi
    rcx = t283;

    // 0x14078db3f: sub rsi, rcx
    rsi = t284;

    // 0x14078db42: sub rsi, rdx
    rsi = t285;

    // 0x14078db45: add rsi, r9
    rsi = t286;

    // 0x14078db48: imul rsi, rbx
    rsi = t287;

    // 0x14078db4c: mov r12, rbx
    r12 = v7629;

    // 0x14078db4f: sub rdi, rcx
    rdi = t288;

    // 0x14078db52: sub rdi, rsi
    rdi = t289;

    // 0x14078db55: imul rdi, r8
    rdi = v7807;

    // 0x14078db59: add rcx, qword ptr [rbp - 0x58]
    rcx = t290;

    // 0x14078db5d: add rcx, rsi
    rcx = t291;

    // 0x14078db60: add rcx, rdi
    rcx = t292;

    // 0x14078db78: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3864;

    // 0x14078db7f: sub rdx, rsi
    rdx = v7856;

    // 0x14078db8f: imul rcx, r13
    rcx = v7875;

    // 0x14078db93: add rcx, rsi
    rcx = v7883;

    // 0x14078dba0: mov rbx, r13
    rbx = v7343;

    // 0x14078dba3: imul rdx, r13
    rdx = v7895;

    // 0x14078dbb1: imul rbx, rsi
    rbx = v7903;

    // 0x14078dbbf: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3834;

    // 0x14078dbc6: imul rsi, rdi
    rsi = t293;

    // 0x14078dbca: sub rdi, rcx
    rdi = t294;

    // 0x14078dbd0: mov r9, qword ptr [rbp - 0x18]
    r9 = v5113;

    // 0x14078dbd4: imul rax, r9
    rax = t295;

    // 0x14078dbd8: imul r9, rdi
    r9 = t296;

    // 0x14078dbdc: sub rsi, rcx
    rsi = t297;

    // 0x14078dbdf: sub rsi, r9
    rsi = t298;

    // 0x14078dbe2: imul rsi, r12
    rsi = t299;

    // 0x14078dbe6: mov r11, qword ptr [rbp - 0x90]
    r11 = v3795;

    // 0x14078dbed: sub r11, rcx
    r11 = t300;

    // 0x14078dbf0: sub r11, r9
    r11 = t301;

    // 0x14078dbf3: add r9, rsi
    r9 = t302;

    // 0x14078dbf6: sub r11, rsi
    r11 = t303;

    // 0x14078dbf9: add rcx, r9
    rcx = t304;

    // 0x14078dbfc: sub rdi, r9
    rdi = t305;

    // 0x14078dbff: imul r11, r15
    r11 = v7989;

    // 0x14078dc03: add rcx, r11
    rcx = t306;

    // 0x14078dc06: sub rdi, r11
    rdi = t307;

    // 0x14078dc0d: add rdi, rcx
    rdi = v8017;

    // 0x14078dc21: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5184;

    // 0x14078dc28: sub rcx, rdi
    rcx = t308;

    // 0x14078dc2b: imul rcx, qword ptr [rbp - 0x48]
    rcx = v8060;

    // 0x14078dc30: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5659;

    // 0x14078dc37: sub rsi, rdi
    rsi = t309;

    // 0x14078dc3a: sub rsi, rcx
    rsi = t310;

    // 0x14078dc3d: mov r9, rsi
    r9 = v8082;

    // 0x14078dc4a: add rsi, r9
    rsi = t311;

    // 0x14078dc4d: imul rsi, qword ptr [rbp - 0x40]
    rsi = t312;

    // 0x14078dc52: add rdi, qword ptr [rbp - 0x98]
    rdi = t313;

    // 0x14078dc59: add rdi, rcx
    rdi = t314;

    // 0x14078dc66: add rcx, rdi
    rcx = t315;

    // 0x14078dc69: add rcx, rsi
    rcx = t316;

    // 0x14078dc73: mov rdi, rbx
    rdi = v7905;

    // 0x14078dc76: sub rdi, rax
    rdi = t317;

    // 0x14078dc83: add rcx, rdi
    rcx = t318;

    // 0x14078dc86: imul rcx, r12
    rcx = t319;

    // 0x14078dc8a: sub rdi, rcx
    rdi = t320;

    // 0x14078dc97: add rsi, rdi
    rsi = t321;

    // 0x14078dc9a: imul rsi, r15
    rsi = v8185;

    // 0x14078dc9e: sub rdi, rsi
    rdi = t322;

    // 0x14078dca1: mov r9, rdi
    r9 = v8197;

    // 0x14078dcae: add rdi, r9
    rdi = t323;

    // 0x14078dcbc: add rdx, rax
    rdx = t324;

    // 0x14078dcbf: add rdx, rcx
    rdx = t325;

    // 0x14078dcc2: add rdx, rsi
    rdx = t326;

    // 0x14078dcc5: add rdx, rdi
    rdx = v8245;

    // 0x14078dcd2: add rcx, rdx
    rcx = t327;

    // 0x14078dcd5: add rcx, qword ptr [rbp - 0x20]
    rcx = t328;

    // 0x14078dcd9: mov r12, r10
    r12 = v7434;

    // 0x14078dce3: pop rbp
    rbp = v2057;

    // 0x14044f6c1: mov rsp, r12
    rsp = v8279;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7447;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7460;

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
    rsi = v7375;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7596;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7718;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7835;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v8037;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044f6d1: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t329;
    *(uint8_t*)0x7fff001fee4e = t330;
    *(uint8_t*)0x7fff001fee4d = t331;
    *(uint8_t*)0x7fff001fee4c = t332;
    *(uint8_t*)0x7fff001fee4b = t333;
    *(uint8_t*)0x7fff001fee4a = t334;
    *(uint8_t*)0x7fff001fee49 = t335;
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
    *(uint8_t*)0x7fff001fee77 = t336;
    *(uint8_t*)0x7fff001fee76 = t337;
    *(uint8_t*)0x7fff001fee75 = t338;
    *(uint8_t*)0x7fff001fee74 = t339;
    *(uint8_t*)0x7fff001fee73 = t340;
    *(uint8_t*)0x7fff001fee72 = t341;
    *(uint8_t*)0x7fff001fee71 = t342;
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
    *(uint8_t*)0x7fff001fee97 = t343;
    *(uint8_t*)0x7fff001fee96 = t344;
    *(uint8_t*)0x7fff001fee95 = t345;
    *(uint8_t*)0x7fff001fee94 = t346;
    *(uint8_t*)0x7fff001fee93 = t347;
    *(uint8_t*)0x7fff001fee92 = t348;
    *(uint8_t*)0x7fff001fee91 = t349;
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
    *(uint8_t*)0x7fff001feecf = t350;
    *(uint8_t*)0x7fff001feece = t351;
    *(uint8_t*)0x7fff001feecd = t352;
    *(uint8_t*)0x7fff001feecc = t353;
    *(uint8_t*)0x7fff001feecb = t354;
    *(uint8_t*)0x7fff001feeca = t355;
    *(uint8_t*)0x7fff001feec9 = t356;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t357;
    *(uint8_t*)0x7fff001fee26 = t358;
    *(uint8_t*)0x7fff001fee25 = t359;
    *(uint8_t*)0x7fff001fee24 = t360;
    *(uint8_t*)0x7fff001fee23 = t361;
    *(uint8_t*)0x7fff001fee22 = t362;
    *(uint8_t*)0x7fff001fee21 = t363;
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
    *(uint8_t*)0x7fff001fef2f = t364;
    *(uint8_t*)0x7fff001fef2e = t365;
    *(uint8_t*)0x7fff001fef2d = t366;
    *(uint8_t*)0x7fff001fef2c = t367;
    *(uint8_t*)0x7fff001fef2b = t368;
    *(uint8_t*)0x7fff001fef2a = t369;
    *(uint8_t*)0x7fff001fef29 = t370;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t371;
    *(uint8_t*)0x7fff001fef3e = t372;
    *(uint8_t*)0x7fff001fef3d = t373;
    *(uint8_t*)0x7fff001fef3c = t374;
    *(uint8_t*)0x7fff001fef3b = t375;
    *(uint8_t*)0x7fff001fef3a = t376;
    *(uint8_t*)0x7fff001fef39 = t377;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t378;
    *(uint8_t*)0x7fff001fef46 = t379;
    *(uint8_t*)0x7fff001fef45 = t380;
    *(uint8_t*)0x7fff001fef44 = t381;
    *(uint8_t*)0x7fff001fef43 = t382;
    *(uint8_t*)0x7fff001fef42 = t383;
    *(uint8_t*)0x7fff001fef41 = t384;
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
    *(uint8_t*)0x7fff001fef67 = t385;
    *(uint8_t*)0x7fff001fef66 = t386;
    *(uint8_t*)0x7fff001fef65 = t387;
    *(uint8_t*)0x7fff001fef64 = t388;
    *(uint8_t*)0x7fff001fef63 = t389;
    *(uint8_t*)0x7fff001fef62 = t390;
    *(uint8_t*)0x7fff001fef61 = t391;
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
    *(uint8_t*)0x7fff001fef97 = t392;
    *(uint8_t*)0x7fff001fef96 = t393;
    *(uint8_t*)0x7fff001fef95 = t394;
    *(uint8_t*)0x7fff001fef94 = t395;
    *(uint8_t*)0x7fff001fef93 = t396;
    *(uint8_t*)0x7fff001fef92 = t397;
    *(uint8_t*)0x7fff001fef91 = t398;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t399;
    *(uint8_t*)0x7fff001fef9e = t400;
    *(uint8_t*)0x7fff001fef9d = t401;
    *(uint8_t*)0x7fff001fef9c = t402;
    *(uint8_t*)0x7fff001fef9b = t403;
    *(uint8_t*)0x7fff001fef9a = t404;
    *(uint8_t*)0x7fff001fef99 = t405;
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
    *(uint8_t*)0x7fff001fefb7 = t406;
    *(uint8_t*)0x7fff001fefb6 = t407;
    *(uint8_t*)0x7fff001fefb5 = t408;
    *(uint8_t*)0x7fff001fefb4 = t409;
    *(uint8_t*)0x7fff001fefb3 = t410;
    *(uint8_t*)0x7fff001fefb2 = t411;
    *(uint8_t*)0x7fff001fefb1 = t412;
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

    // 0x14049045d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14187f25e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14187f26f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14078cbda: push rbp
    *(uint8_t*)0x7fff001fee37 = t385;
    *(uint8_t*)0x7fff001fee36 = t386;
    *(uint8_t*)0x7fff001fee35 = t387;
    *(uint8_t*)0x7fff001fee34 = t388;
    *(uint8_t*)0x7fff001fee33 = t389;
    *(uint8_t*)0x7fff001fee32 = t390;
    *(uint8_t*)0x7fff001fee31 = t391;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14078cbf5: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x14078cc1d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x9a0d0b80cebf074d;

    // 0x14078cc26: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2835;

    // 0x14078cc39: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x9a0d0b80cebf074e;

    // 0x14078cc90: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v2907;

    // 0x14078ccc7: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x6e4b06848e8a11eb;

    // 0x14078ccca: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14078ccda: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x6e4b06848e8a11ec;

    // 0x14078ccea: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3051;

    // 0x14078cd15: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3114;

    // 0x14078cd43: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3174;

    // 0x14078cd6e: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x14078cd78: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x1d;
    *(uint8_t*)0x7fff001fed36 = 0x82;
    *(uint8_t*)0x7fff001fed35 = 0xa8;
    *(uint8_t*)0x7fff001fed34 = 0x2a;
    *(uint8_t*)0x7fff001fed33 = 0xb;
    *(uint8_t*)0x7fff001fed32 = 0x74;
    *(uint8_t*)0x7fff001fed31 = 0xe7;
    *(uint64_t*)0x7fff001fed30 = v3245;

    // 0x14078cd99: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x75;
    *(uint8_t*)0x7fff001fed06 = 0x46;
    *(uint8_t*)0x7fff001fed05 = 0x58;
    *(uint8_t*)0x7fff001fed04 = 0xb8;
    *(uint8_t*)0x7fff001fed03 = 0xf1;
    *(uint8_t*)0x7fff001fed02 = 0x3f;
    *(uint8_t*)0x7fff001fed01 = 0x1c;
    *(uint64_t*)0x7fff001fed00 = v3275;

    // 0x14078cdcd: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0xa0;

    // 0x14078cde0: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x3bf3941db9b4bc68;

    // 0x14078cde9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3383;

    // 0x14078cdfa: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0xd7;
    *(uint8_t*)0x7fff001fedce = 0xe5;
    *(uint8_t*)0x7fff001fedcd = 0x26;
    *(uint8_t*)0x7fff001fedcc = 0x8f;
    *(uint8_t*)0x7fff001fedcb = 0xf6;
    *(uint8_t*)0x7fff001fedca = 0xbf;
    *(uint8_t*)0x7fff001fedc9 = 0x2a;
    *(uint64_t*)0x7fff001fedc8 = v2807;

    // 0x14078ce1e: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0xaf;
    *(uint8_t*)0x7fff001fed26 = 0xba;
    *(uint8_t*)0x7fff001fed25 = 0x3e;
    *(uint8_t*)0x7fff001fed24 = 0xdb;
    *(uint8_t*)0x7fff001fed23 = 0x47;
    *(uint8_t*)0x7fff001fed22 = 0xc8;
    *(uint8_t*)0x7fff001fed21 = 0x57;
    *(uint64_t*)0x7fff001fed20 = v3464;

    // 0x14078ce33: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3483;

    // 0x14078ce5e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3522;

    // 0x14078ced5: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078cedb: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x471b131;

    // 0x14078cede: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v3583;

    // 0x14078cee8: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xe;
    *(uint8_t*)0x7fff001fed9e = 0xe4;
    *(uint8_t*)0x7fff001fed9d = 0xd8;
    *(uint8_t*)0x7fff001fed9c = 0xf2;
    *(uint8_t*)0x7fff001fed9b = 0x8c;
    *(uint8_t*)0x7fff001fed9a = 0x94;
    *(uint8_t*)0x7fff001fed99 = 0x4f;
    *(uint64_t*)0x7fff001fed98 = v3715;

    // 0x14078cef3: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t413;
    *(uint8_t*)0x7fff001fede6 = t414;
    *(uint8_t*)0x7fff001fede5 = t415;
    *(uint8_t*)0x7fff001fede4 = t416;
    *(uint8_t*)0x7fff001fede3 = t417;
    *(uint8_t*)0x7fff001fede2 = t418;
    *(uint8_t*)0x7fff001fede1 = t419;
    *(uint64_t*)0x7fff001fede0 = v3728;

    // 0x14078cefb: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t420;
    *(uint8_t*)0x7fff001fee0e = t421;
    *(uint8_t*)0x7fff001fee0d = t422;
    *(uint8_t*)0x7fff001fee0c = t423;
    *(uint8_t*)0x7fff001fee0b = t424;
    *(uint8_t*)0x7fff001fee0a = t425;
    *(uint8_t*)0x7fff001fee09 = t426;
    *(uint64_t*)0x7fff001fee08 = v3741;

    // 0x14078cf0a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t427;
    *(uint8_t*)0x7fff001fee16 = t428;
    *(uint8_t*)0x7fff001fee15 = t429;
    *(uint8_t*)0x7fff001fee14 = t430;
    *(uint8_t*)0x7fff001fee13 = t431;
    *(uint8_t*)0x7fff001fee12 = t432;
    *(uint8_t*)0x7fff001fee11 = t433;
    *(uint64_t*)0x7fff001fee10 = v3756;

    // 0x14078cf15: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t434;
    *(uint8_t*)0x7fff001fed1e = t435;
    *(uint8_t*)0x7fff001fed1d = t436;
    *(uint8_t*)0x7fff001fed1c = t437;
    *(uint8_t*)0x7fff001fed1b = t438;
    *(uint8_t*)0x7fff001fed1a = t439;
    *(uint8_t*)0x7fff001fed19 = t440;
    *(uint64_t*)0x7fff001fed18 = v3769;

    // 0x14078cf23: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t441;
    *(uint8_t*)0x7fff001fedae = t442;
    *(uint8_t*)0x7fff001fedad = t443;
    *(uint8_t*)0x7fff001fedac = t444;
    *(uint8_t*)0x7fff001fedab = t445;
    *(uint8_t*)0x7fff001fedaa = t446;
    *(uint8_t*)0x7fff001feda9 = t447;
    *(uint64_t*)0x7fff001feda8 = v3782;

    // 0x14078cf31: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t448;
    *(uint8_t*)0x7fff001feda6 = t449;
    *(uint8_t*)0x7fff001feda5 = t450;
    *(uint8_t*)0x7fff001feda4 = t451;
    *(uint8_t*)0x7fff001feda3 = t452;
    *(uint8_t*)0x7fff001feda2 = t453;
    *(uint8_t*)0x7fff001feda1 = t454;
    *(uint64_t*)0x7fff001feda0 = v3795;

    // 0x14078cf3f: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t455;
    *(uint8_t*)0x7fff001fedde = t456;
    *(uint8_t*)0x7fff001feddd = t457;
    *(uint8_t*)0x7fff001feddc = t458;
    *(uint8_t*)0x7fff001feddb = t459;
    *(uint8_t*)0x7fff001fedda = t460;
    *(uint8_t*)0x7fff001fedd9 = t461;
    *(uint64_t*)0x7fff001fedd8 = v3808;

    // 0x14078cf4a: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t462;
    *(uint8_t*)0x7fff001fedd6 = t463;
    *(uint8_t*)0x7fff001fedd5 = t464;
    *(uint8_t*)0x7fff001fedd4 = t465;
    *(uint8_t*)0x7fff001fedd3 = t466;
    *(uint8_t*)0x7fff001fedd2 = t467;
    *(uint8_t*)0x7fff001fedd1 = t468;
    *(uint64_t*)0x7fff001fedd0 = v3821;

    // 0x14078cf55: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t469;
    *(uint8_t*)0x7fff001fecfe = t470;
    *(uint8_t*)0x7fff001fecfd = t471;
    *(uint8_t*)0x7fff001fecfc = t472;
    *(uint8_t*)0x7fff001fecfb = t473;
    *(uint8_t*)0x7fff001fecfa = t474;
    *(uint8_t*)0x7fff001fecf9 = t475;
    *(uint64_t*)0x7fff001fecf8 = v3834;

    // 0x14078cf6a: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3849;

    // 0x14078cf7c: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3864;

    // 0x14078cf97: mov qword ptr [rdx + r13], r9
    *(uint64_t*)0x7fff001fece8 = v3887;

    // 0x14078cfbc: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078cfc8: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078cfd6: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x3ba0818;

    // 0x14078cffb: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x80;
    *(uint8_t*)0x7fff001fed3e = 0x1d;
    *(uint8_t*)0x7fff001fed3d = 0xd0;
    *(uint8_t*)0x7fff001fed3c = 0x40;
    *(uint8_t*)0x7fff001fed3b = 0xc4;
    *(uint8_t*)0x7fff001fed3a = 0x71;
    *(uint8_t*)0x7fff001fed39 = 0xb1;
    *(uint64_t*)0x7fff001fed38 = v4080;

    // 0x14078d0b2: cmp r9, rsi
    *(bytes<0>*)<sym> = v4267;

    // 0x14078d0bb: cmp r9, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078d0cd: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xfa;
    *(uint8_t*)0x7fff001fed46 = 0xa4;
    *(uint8_t*)0x7fff001fed45 = 0x45;
    *(uint8_t*)0x7fff001fed44 = 0x9c;
    *(uint8_t*)0x7fff001fed43 = 0x31;
    *(uint8_t*)0x7fff001fed42 = 0xb2;
    *(uint8_t*)0x7fff001fed41 = 0xe9;
    *(uint64_t*)0x7fff001fed40 = v4342;

    // 0x14078d0f2: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xfa;
    *(uint8_t*)0x7fff001fed56 = 0xa4;
    *(uint8_t*)0x7fff001fed55 = 0x45;
    *(uint8_t*)0x7fff001fed54 = 0x9c;
    *(uint8_t*)0x7fff001fed53 = 0x31;
    *(uint8_t*)0x7fff001fed52 = 0xb2;
    *(uint8_t*)0x7fff001fed51 = 0xe9;
    *(uint64_t*)0x7fff001fed50 = v4398;

    // 0x14078d226: mov qword ptr [rcx + rbx], r10
    *(uint8_t*)0x7fff001fecef = t476;
    *(uint8_t*)0x7fff001fecee = t477;
    *(uint8_t*)0x7fff001feced = t478;
    *(uint8_t*)0x7fff001fecec = t479;
    *(uint8_t*)0x7fff001feceb = t480;
    *(uint8_t*)0x7fff001fecea = t481;
    *(uint8_t*)0x7fff001fece9 = t482;
    *(uint64_t*)0x7fff001fece8 = v4732;

    // 0x14078d240: cmp r9, rcx
    *(bytes<0>*)<sym> = t483;

    // 0x14078d246: and eax, esi
    *(bytes<0>*)<sym> = t484;

    // 0x14078d33c: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5061;

    // 0x14078d363: and ecx, r8d
    *(bytes<0>*)<sym> = t485;

    // 0x14078d369: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t486;
    *(uint8_t*)0x7fff001fee1e = t487;
    *(uint8_t*)0x7fff001fee1d = t488;
    *(uint8_t*)0x7fff001fee1c = t489;
    *(uint8_t*)0x7fff001fee1b = t490;
    *(uint8_t*)0x7fff001fee1a = t491;
    *(uint8_t*)0x7fff001fee19 = t492;
    *(uint64_t*)0x7fff001fee18 = v5113;

    // 0x14078d39c: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t493;
    *(uint8_t*)0x7fff001fed4e = t494;
    *(uint8_t*)0x7fff001fed4d = t495;
    *(uint8_t*)0x7fff001fed4c = t496;
    *(uint8_t*)0x7fff001fed4b = t497;
    *(uint8_t*)0x7fff001fed4a = t498;
    *(uint8_t*)0x7fff001fed49 = t499;
    *(uint64_t*)0x7fff001fed48 = v5184;

    // 0x14078d450: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t500;
    *(uint8_t*)0x7fff001fed6e = t501;
    *(uint8_t*)0x7fff001fed6d = t502;
    *(uint8_t*)0x7fff001fed6c = t503;
    *(uint8_t*)0x7fff001fed6b = t504;
    *(uint8_t*)0x7fff001fed6a = t505;
    *(uint8_t*)0x7fff001fed69 = t506;
    *(uint64_t*)0x7fff001fed68 = v5393;

    // 0x14078d493: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t507;
    *(uint8_t*)0x7fff001fed66 = t508;
    *(uint8_t*)0x7fff001fed65 = t509;
    *(uint8_t*)0x7fff001fed64 = t510;
    *(uint8_t*)0x7fff001fed63 = t511;
    *(uint8_t*)0x7fff001fed62 = t512;
    *(uint8_t*)0x7fff001fed61 = t513;
    *(uint64_t*)0x7fff001fed60 = v5473;

    // 0x14078d4b4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t514;
    *(uint8_t*)0x7fff001fed76 = t515;
    *(uint8_t*)0x7fff001fed75 = t516;
    *(uint8_t*)0x7fff001fed74 = t517;
    *(uint8_t*)0x7fff001fed73 = t518;
    *(uint8_t*)0x7fff001fed72 = t519;
    *(uint8_t*)0x7fff001fed71 = t520;
    *(uint64_t*)0x7fff001fed70 = v5511;

    // 0x14078d4d4: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5552;

    // 0x14078d4ea: and ecx, esi
    *(bytes<0>*)<sym> = t521;

    // 0x14078d4ef: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t522;
    *(uint8_t*)0x7fff001fedf6 = t523;
    *(uint8_t*)0x7fff001fedf5 = t524;
    *(uint8_t*)0x7fff001fedf4 = t525;
    *(uint8_t*)0x7fff001fedf3 = t526;
    *(uint8_t*)0x7fff001fedf2 = t527;
    *(uint8_t*)0x7fff001fedf1 = t528;
    *(uint64_t*)0x7fff001fedf0 = v5588;

    // 0x14078d522: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t529;
    *(uint8_t*)0x7fff001fed5e = t530;
    *(uint8_t*)0x7fff001fed5d = t531;
    *(uint8_t*)0x7fff001fed5c = t532;
    *(uint8_t*)0x7fff001fed5b = t533;
    *(uint8_t*)0x7fff001fed5a = t534;
    *(uint8_t*)0x7fff001fed59 = t535;
    *(uint64_t*)0x7fff001fed58 = v5659;

    // 0x14078d5ee: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0x24;

    // 0x14078d614: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5938;

    // 0x14078d665: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x529a6f0882512b52;

    // 0x14078d6d2: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t536;
    *(uint8_t*)0x7fff001fed7e = t537;
    *(uint8_t*)0x7fff001fed7d = t538;
    *(uint8_t*)0x7fff001fed7c = t539;
    *(uint8_t*)0x7fff001fed7b = t540;
    *(uint8_t*)0x7fff001fed7a = t541;
    *(uint8_t*)0x7fff001fed79 = t542;
    *(uint64_t*)0x7fff001fed78 = v6183;

    // 0x14078d735: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t543;
    *(uint8_t*)0x7fff001fed8e = t544;
    *(uint8_t*)0x7fff001fed8d = t545;
    *(uint8_t*)0x7fff001fed8c = t546;
    *(uint8_t*)0x7fff001fed8b = t547;
    *(uint8_t*)0x7fff001fed8a = t548;
    *(uint8_t*)0x7fff001fed89 = t549;
    *(uint64_t*)0x7fff001fed88 = v6282;

    // 0x14078d768: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6181;

    // 0x14078d76f: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t550;
    *(uint8_t*)0x7fff001fed86 = t551;
    *(uint8_t*)0x7fff001fed85 = t552;
    *(uint8_t*)0x7fff001fed84 = t553;
    *(uint8_t*)0x7fff001fed83 = t554;
    *(uint8_t*)0x7fff001fed82 = t555;
    *(uint8_t*)0x7fff001fed81 = t556;
    *(uint64_t*)0x7fff001fed80 = v6405;

    // 0x14078d783: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x6d;
    *(uint8_t*)0x7fff001fede6 = 0x88;
    *(uint8_t*)0x7fff001fede5 = 0x2f;
    *(uint8_t*)0x7fff001fede4 = 0xa5;
    *(uint8_t*)0x7fff001fede3 = 0x3f;
    *(uint8_t*)0x7fff001fede2 = 0x5c;
    *(uint8_t*)0x7fff001fede1 = 0x43;
    *(uint64_t*)0x7fff001fede0 = v6426;

    // 0x14078d797: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x86;
    *(uint8_t*)0x7fff001fedde = 0x76;
    *(uint8_t*)0x7fff001feddd = 0xaf;
    *(uint8_t*)0x7fff001feddc = 0x6c;
    *(uint8_t*)0x7fff001feddb = 0xbe;
    *(uint8_t*)0x7fff001fedda = 0xef;
    *(uint8_t*)0x7fff001fedd9 = 0x15;
    *(uint64_t*)0x7fff001fedd8 = v6448;

    // 0x14078d80c: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t557;
    *(uint8_t*)0x7fff001fedd6 = t558;
    *(uint8_t*)0x7fff001fedd5 = t559;
    *(uint8_t*)0x7fff001fedd4 = t560;
    *(uint8_t*)0x7fff001fedd3 = t561;
    *(uint8_t*)0x7fff001fedd2 = t562;
    *(uint8_t*)0x7fff001fedd1 = t563;
    *(uint64_t*)0x7fff001fedd0 = v6622;

    // 0x14078d817: or eax, ecx
    *(bytes<0>*)<sym> = t564;

    // 0x14078d819: lea edx, [rcx + r13]
    *(bytes<0>*)<sym> = t564;

    // 0x14078d827: mov eax, ecx
    *(bytes<0>*)<sym> = t564;

    // 0x14078d82c: and eax, r11d
    *(bytes<0>*)<sym> = t565;

    // 0x14078d82f: and edi, r11d
    *(bytes<0>*)<sym> = t566;

    // 0x14078d846: mov esi, r12d
    *(bytes<0>*)<sym> = t567;

    // 0x14078d849: and esi, r11d
    *(bytes<0>*)<sym> = t568;

    // 0x14078d84c: lea r9d, [rcx + r12]
    *(bytes<0>*)<sym> = t567;

    // 0x14078d850: or r12d, ecx
    *(bytes<0>*)<sym> = t567;

    // 0x14078d855: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078d85c: cmp edx, edi
    *(bytes<0>*)<sym> = t569;

    // 0x14078d861: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = t570;

    // 0x14078d86d: sub r9d, eax
    *(bytes<0>*)<sym> = t571;

    // 0x14078d87a: and r8d, r11d
    *(bytes<0>*)<sym> = t572;

    // 0x14078d87d: and r10d, r11d
    *(bytes<0>*)<sym> = t573;

    // 0x14078d887: mov eax, r9d
    *(bytes<0>*)<sym> = t574;

    // 0x14078d88a: and eax, r11d
    *(bytes<0>*)<sym> = t575;

    // 0x14078d88d: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = t576;
    *(uint8_t*)0x7fff001fedc2 = t577;
    *(uint8_t*)0x7fff001fedc1 = t578;
    *(uint8_t*)0x7fff001fedc0 = t579;
    *(uint32_t*)0x7fff001fedc0 = v6850;

    // 0x14078d894: lea eax, [r9 + r13]
    *(bytes<0>*)<sym> = t574;

    // 0x14078d898: or r9d, r13d
    *(bytes<0>*)<sym> = t574;

    // 0x14078d89e: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078d8be: mov dword ptr [rbp - 0x6c], ebx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x14078d8c5: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078d8d9: cmp r10d, r8d
    *(bytes<0>*)<sym> = t580;

    // 0x14078d8e0: mov ecx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t570;

    // 0x14078d8e3: add r12d, ecx
    *(bytes<0>*)<sym> = t581;

    // 0x14078d8e6: neg r12d
    *(bytes<0>*)<sym> = t582;

    // 0x14078d8eb: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t583;

    // 0x14078d902: mov edx, ebx
    *(bytes<0>*)<sym> = t584;

    // 0x14078d904: and edx, ecx
    *(bytes<0>*)<sym> = t585;

    // 0x14078d906: or edx, r14d
    *(bytes<0>*)<sym> = t586;

    // 0x14078d90e: and r10d, r11d
    *(bytes<0>*)<sym> = t587;

    // 0x14078d914: sub eax, edx
    *(bytes<0>*)<sym> = t588;

    // 0x14078d916: and r11d, eax
    *(bytes<0>*)<sym> = t589;

    // 0x14078d930: mov ecx, eax
    *(bytes<0>*)<sym> = t590;

    // 0x14078d93a: cmp dword ptr [rbp - 0x70], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078d94c: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078d95d: cmp r11d, r10d
    *(bytes<0>*)<sym> = t591;

    // 0x14078d97b: mov qword ptr [rsi + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0xfa;
    *(uint8_t*)0x7fff001ff00e = 0xa4;
    *(uint8_t*)0x7fff001ff00d = 0x45;
    *(uint8_t*)0x7fff001ff00c = 0x9c;
    *(uint8_t*)0x7fff001ff00b = 0x31;
    *(uint8_t*)0x7fff001ff00a = 0xb2;
    *(uint8_t*)0x7fff001ff009 = 0xe9;
    *(uint64_t*)0x7fff001ff008 = v7214;

    // 0x14078d985: add edx, r9d
    *(bytes<0>*)<sym> = t592;

    // 0x14078d988: neg edx
    *(bytes<0>*)<sym> = t593;

    // 0x14078d98a: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t594;

    // 0x14078d99a: movzx eax, dl
    *(bytes<0>*)<sym> = t595;
    *(bytes<0>*)<sym> = t596;

    // 0x14078da21: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t597;
    *(uint8_t*)0x7fff001fee16 = t598;
    *(uint8_t*)0x7fff001fee15 = t599;
    *(uint8_t*)0x7fff001fee14 = t600;
    *(uint8_t*)0x7fff001fee13 = t601;
    *(uint8_t*)0x7fff001fee12 = t602;
    *(uint8_t*)0x7fff001fee11 = t603;
    *(uint64_t*)0x7fff001fee10 = v7421;

    // 0x14078da2c: mov qword ptr [r10], r11
    *(uint8_t*)0x7fff001fee47 = t597;
    *(uint8_t*)0x7fff001fee46 = t598;
    *(uint8_t*)0x7fff001fee45 = t599;
    *(uint8_t*)0x7fff001fee44 = t600;
    *(uint8_t*)0x7fff001fee43 = t601;
    *(uint8_t*)0x7fff001fee42 = t602;
    *(uint8_t*)0x7fff001fee41 = t603;
    *(uint64_t*)0x7fff001fee40 = v7421;

    // 0x14078da36: mov qword ptr [r10 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t604;
    *(uint8_t*)0x7fff001fee4e = t605;
    *(uint8_t*)0x7fff001fee4d = t606;
    *(uint8_t*)0x7fff001fee4c = t607;
    *(uint8_t*)0x7fff001fee4b = t608;
    *(uint8_t*)0x7fff001fee4a = t609;
    *(uint8_t*)0x7fff001fee49 = t610;
    *(uint64_t*)0x7fff001fee48 = v7447;

    // 0x14078da3e: mov qword ptr [r10 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t611;
    *(uint8_t*)0x7fff001fee76 = t612;
    *(uint8_t*)0x7fff001fee75 = t613;
    *(uint8_t*)0x7fff001fee74 = t614;
    *(uint8_t*)0x7fff001fee73 = t615;
    *(uint8_t*)0x7fff001fee72 = t616;
    *(uint8_t*)0x7fff001fee71 = t617;
    *(uint64_t*)0x7fff001fee70 = v7460;

    // 0x14078da42: mov qword ptr [r10 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t618;
    *(uint8_t*)0x7fff001feece = t619;
    *(uint8_t*)0x7fff001feecd = t620;
    *(uint8_t*)0x7fff001feecc = t621;
    *(uint8_t*)0x7fff001feecb = t622;
    *(uint8_t*)0x7fff001feeca = t623;
    *(uint8_t*)0x7fff001feec9 = t624;
    *(uint64_t*)0x7fff001feec8 = v7375;

    // 0x14078da52: movzx edi, bl
    *(bytes<0>*)<sym> = t625;
    *(bytes<0>*)<sym> = t626;

    // 0x14078da7b: mov qword ptr [r10 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = t627;
    *(uint8_t*)0x7fff001feeee = t628;
    *(uint8_t*)0x7fff001feeed = t629;
    *(uint8_t*)0x7fff001feeec = t630;
    *(uint8_t*)0x7fff001feeeb = t631;
    *(uint8_t*)0x7fff001feeea = t632;
    *(uint8_t*)0x7fff001feee9 = t633;
    *(uint64_t*)0x7fff001feee8 = v7527;

    // 0x14078dab4: mov qword ptr [r10 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t634;
    *(uint8_t*)0x7fff001fef2e = t635;
    *(uint8_t*)0x7fff001fef2d = t636;
    *(uint8_t*)0x7fff001fef2c = t637;
    *(uint8_t*)0x7fff001fef2b = t638;
    *(uint8_t*)0x7fff001fef2a = t639;
    *(uint8_t*)0x7fff001fef29 = t640;
    *(uint64_t*)0x7fff001fef28 = v7596;

    // 0x14078db0b: mov qword ptr [r10 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t641;
    *(uint8_t*)0x7fff001fef36 = t642;
    *(uint8_t*)0x7fff001fef35 = t643;
    *(uint8_t*)0x7fff001fef34 = t644;
    *(uint8_t*)0x7fff001fef33 = t645;
    *(uint8_t*)0x7fff001fef32 = t646;
    *(uint8_t*)0x7fff001fef31 = t647;
    *(uint64_t*)0x7fff001fef30 = v7718;

    // 0x14078db63: mov qword ptr [r10 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t648;
    *(uint8_t*)0x7fff001fef3e = t649;
    *(uint8_t*)0x7fff001fef3d = t650;
    *(uint8_t*)0x7fff001fef3c = t651;
    *(uint8_t*)0x7fff001fef3b = t652;
    *(uint8_t*)0x7fff001fef3a = t653;
    *(uint8_t*)0x7fff001fef39 = t654;
    *(uint64_t*)0x7fff001fef38 = v7835;

    // 0x14078dc10: mov qword ptr [r10 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t655;
    *(uint8_t*)0x7fff001fefb6 = t656;
    *(uint8_t*)0x7fff001fefb5 = t657;
    *(uint8_t*)0x7fff001fefb4 = t658;
    *(uint8_t*)0x7fff001fefb3 = t659;
    *(uint8_t*)0x7fff001fefb2 = t660;
    *(uint8_t*)0x7fff001fefb1 = t661;
    *(uint64_t*)0x7fff001fefb0 = v8037;

    // 0x14078dc6c: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t662;
    *(uint8_t*)0x7fff001fefde = t663;
    *(uint8_t*)0x7fff001fefdd = t664;
    *(uint8_t*)0x7fff001fefdc = t665;
    *(uint8_t*)0x7fff001fefdb = t666;
    *(uint8_t*)0x7fff001fefda = t667;
    *(uint8_t*)0x7fff001fefd9 = t668;
    *(uint64_t*)0x7fff001fefd8 = v8132;

    // 0x14044f6c4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xf6;
    *(uint64_t*)0x7fff001fee38 = 0x14044f6c9;

    // 0x14044f6d1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xf6;
    *(uint64_t*)0x7fff001feff8 = 0x14044f6d5;

    // 0xfaa4459c31b2e94f: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t669;
    *(uint8_t*)0xfaa4459c31b2e94f = t669;

    // 0xfaa4459c31b2e951: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t670;
    *(uint8_t*)0xfaa4459c31b2e94f = t670;

    // 0xfaa4459c31b2e953: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t671;
    *(uint8_t*)0xfaa4459c31b2e94f = t671;

    // 0xfaa4459c31b2e955: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t672;
    *(uint8_t*)0xfaa4459c31b2e94f = t672;

    // 0xfaa4459c31b2e957: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t673;
    *(uint8_t*)0xfaa4459c31b2e94f = t673;

    // 0xfaa4459c31b2e959: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t674;
    *(uint8_t*)0xfaa4459c31b2e94f = t674;

    // 0xfaa4459c31b2e95b: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t675;
    *(uint8_t*)0xfaa4459c31b2e94f = t675;

    // 0xfaa4459c31b2e95d: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t676;
    *(uint8_t*)0xfaa4459c31b2e94f = t676;

    // 0xfaa4459c31b2e95f: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t677;
    *(uint8_t*)0xfaa4459c31b2e94f = t677;

    // 0xfaa4459c31b2e961: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t678;
    *(uint8_t*)0xfaa4459c31b2e94f = t678;

    // 0xfaa4459c31b2e963: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t679;
    *(uint8_t*)0xfaa4459c31b2e94f = t679;

    // 0xfaa4459c31b2e965: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t680;
    *(uint8_t*)0xfaa4459c31b2e94f = t680;

    // 0xfaa4459c31b2e967: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t681;
    *(uint8_t*)0xfaa4459c31b2e94f = t681;

    // 0xfaa4459c31b2e969: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t682;
    *(uint8_t*)0xfaa4459c31b2e94f = t682;

    // 0xfaa4459c31b2e96b: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t683;
    *(uint8_t*)0xfaa4459c31b2e94f = t683;

    // 0xfaa4459c31b2e96d: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t684;
    *(uint8_t*)0xfaa4459c31b2e94f = t684;

    // 0xfaa4459c31b2e96f: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t685;
    *(uint8_t*)0xfaa4459c31b2e94f = t685;

    // 0xfaa4459c31b2e971: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t686;
    *(uint8_t*)0xfaa4459c31b2e94f = t686;

    // 0xfaa4459c31b2e973: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t687;
    *(uint8_t*)0xfaa4459c31b2e94f = t687;

    // 0xfaa4459c31b2e975: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t688;
    *(uint8_t*)0xfaa4459c31b2e94f = t688;

    // 0xfaa4459c31b2e977: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t689;
    *(uint8_t*)0xfaa4459c31b2e94f = t689;

    // 0xfaa4459c31b2e979: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t690;
    *(uint8_t*)0xfaa4459c31b2e94f = t690;

    // 0xfaa4459c31b2e97b: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t691;
    *(uint8_t*)0xfaa4459c31b2e94f = t691;

    // 0xfaa4459c31b2e97d: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t692;
    *(uint8_t*)0xfaa4459c31b2e94f = t692;

    // 0xfaa4459c31b2e97f: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t693;
    *(uint8_t*)0xfaa4459c31b2e94f = t693;

    // 0xfaa4459c31b2e981: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t694;
    *(uint8_t*)0xfaa4459c31b2e94f = t694;

    // 0xfaa4459c31b2e983: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t695;
    *(uint8_t*)0xfaa4459c31b2e94f = t695;

    // 0xfaa4459c31b2e985: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t696;
    *(uint8_t*)0xfaa4459c31b2e94f = t696;

    // 0xfaa4459c31b2e987: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t697;
    *(uint8_t*)0xfaa4459c31b2e94f = t697;

    // 0xfaa4459c31b2e989: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t698;
    *(uint8_t*)0xfaa4459c31b2e94f = t698;

    // 0xfaa4459c31b2e98b: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t699;
    *(uint8_t*)0xfaa4459c31b2e94f = t699;

    // 0xfaa4459c31b2e98d: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t700;
    *(uint8_t*)0xfaa4459c31b2e94f = t700;

    // 0xfaa4459c31b2e98f: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t701;
    *(uint8_t*)0xfaa4459c31b2e94f = t701;

    // 0xfaa4459c31b2e991: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t702;
    *(uint8_t*)0xfaa4459c31b2e94f = t702;

    // 0xfaa4459c31b2e993: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t703;
    *(uint8_t*)0xfaa4459c31b2e94f = t703;

    // 0xfaa4459c31b2e995: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t704;
    *(uint8_t*)0xfaa4459c31b2e94f = t704;

    // 0xfaa4459c31b2e997: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t705;
    *(uint8_t*)0xfaa4459c31b2e94f = t705;

    // 0xfaa4459c31b2e999: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t706;
    *(uint8_t*)0xfaa4459c31b2e94f = t706;

    // 0xfaa4459c31b2e99b: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t707;
    *(uint8_t*)0xfaa4459c31b2e94f = t707;

    // 0xfaa4459c31b2e99d: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t708;
    *(uint8_t*)0xfaa4459c31b2e94f = t708;

    // 0xfaa4459c31b2e99f: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t709;
    *(uint8_t*)0xfaa4459c31b2e94f = t709;

    // 0xfaa4459c31b2e9a1: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t710;
    *(uint8_t*)0xfaa4459c31b2e94f = t710;

    // 0xfaa4459c31b2e9a3: add byte ptr [rax], al
    *(uint8_t*)0xfaa4459c31b2e94f = t711;
    *(uint8_t*)0xfaa4459c31b2e94f = t711;
```
