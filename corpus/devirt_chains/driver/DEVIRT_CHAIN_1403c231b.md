# Devirtualized pseudocode — chain driver_1403c231b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c231b` |
| seed | `0x47f0f4e09062bc4e` |
| insns_emulated | `3686` |
| expected_insns | `1257` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x39842d116f5e26b0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1207 |
| raw mem_writes | 6082 |
| stmts after lifting | 2693 |
| constant-only writes before fold | 1177 |
| constant-only writes after fold  | 1177 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 649 |
| CSE duplicate RHS avoided | 103 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.77 |

## Final register state (meta.final_regs)

```
   rax = 0x88d1a351e9ebe200
   rcx = 0xad66780b39a806ac
   rdx = 0x39842d116f5e1468
   r12 = 0x600000000400
   r13 = 0x9f96dd5dcdc70781
   rsp = 0x7fff001fefb8
   rip = 0x39842d116f5e26b2
```

## CSE common sub-expressions

```
    t1 = (v3852 ^ v3848)
    t2 = (v3854 * v3848)
    t3 = (v3865 >> 0x3c)
    t4 = (v3874 >> 0x20)
    t5 = (v3876 >> (zext<64>(extract<7:0>(v3867)) & 0x3f))
    t6 = (v3892 ^ v3890)
    t7 = (v3894 * v3890)
    t8 = (v3905 >> 0x3c)
    t9 = (v3914 >> 0x20)
   t10 = (v3916 >> (zext<64>(extract<7:0>(v3907)) & 0x3f))
   t11 = (v3883 ^ v3861)
   t12 = (v3930 * v3848)
   t13 = (v3923 ^ v3901)
   t14 = (v3941 * v3890)
   t15 = (v3954 + v3984)
   t16 = (v3988 + v3992)
   t17 = (v3937 ^ v3952)
   t18 = (v4038 ^ v4031)
   t19 = concat(0x0, ((v4052 == 0) ? 0x1 : 0x0))
   t20 = (v4069 ^ v4067)
   t21 = (v4071 * v4067)
   t22 = (v4082 >> 0x3c)
   t23 = (v4091 >> 0x20)
   t24 = (v4093 >> (zext<64>(extract<7:0>(v4084)) & 0x3f))
   t25 = (v4100 ^ v4078)
   t26 = (v4120 * v4067)
   t27 = (v4127 ^ v3952)
   t28 = (v4149 ^ v4142)
   t29 = concat(0x0, ((v4163 == 0) ? 0x1 : 0x0))
   t30 = (v4158 | v4047)
   t31 = concat(0x0, ((v4190 == 1) ? 0x1 : 0x0))
   t32 = (v3850 ^ v4194)
   t33 = (v4196 * v4194)
   t34 = (v4207 >> 0x3c)
   t35 = (v4216 >> 0x20)
   t36 = (v4218 >> (zext<64>(extract<7:0>(v4209)) & 0x3f))
   t37 = (v4225 ^ v4203)
   t38 = (v4245 * v4194)
   t39 = (v4252 ^ v3952)
   t40 = concat(0x0, ((v4278 == 0) ? 0x1 : 0x0))
   t41 = concat(0x0, ((v4278 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v4297)
   t43 = (v4311 + v4318)
   t44 = -(v4320)
   t45 = (v4322 + v2782)
   t46 = (v4330 + 0xffffffffffffff00)
   t47 = (v4346 + v4338)
   t48 = zext<?>(v4358)
   t49 = (v4348 * v4359)
   t50 = (v4377 + v4311)
   t51 = (v4389 + v4381)
   t52 = (v4399 * v4305)
   t53 = (v4420 + v4401)
   t54 = (v4436 - v4428)
   t55 = (v4391 + v4438)
   t56 = (v4462 - v4456)
   t57 = (v4470 - v4401)
   t58 = (v4456 + v4428)
   t59 = (v4486 + v4496)
   t60 = (v4570 * v4405)
   t61 = (v4584 - v4578)
   t62 = (v4543 * v4359)
   t63 = (v4600 + v4514)
   t64 = (v4612 + v4604)
   t65 = (v4614 + v4592)
   t66 = (v4630 - v4638)
   t67 = (v4644 - v4578)
   t68 = (v4660 + v4578)
   t69 = (v4668 + v4638)
   t70 = (v4676 + v4684)
   t71 = (v4705 * v4305)
   t72 = (v5035 * v4717)
   t73 = (v4698 - v4925)
   t74 = (v5054 + v5046)
   t75 = (v5056 + v5042)
   t76 = (v5078 - v4925)
   t77 = (v5085 - v5072)
   t78 = (v5101 + v5093)
   t79 = (v4925 + v2844)
   t80 = (v5111 + v5072)
   t81 = (v5268 ^ v5264)
   t82 = (v5270 * v5264)
   t83 = (v5281 >> 0x3c)
   t84 = (v5290 >> 0x20)
   t85 = (v5292 >> (zext<64>(extract<7:0>(v5283)) & 0x3f))
   t86 = (v5299 ^ v5277)
   t87 = (v5315 ^ v5313)
   t88 = (v5319 * v5313)
   t89 = (v5330 >> 0x3c)
   t90 = (v5339 >> 0x20)
   t91 = (v5341 >> (zext<64>(extract<7:0>(v5332)) & 0x3f))
   t92 = (v5306 * v5264)
   t93 = (v5348 ^ v5326)
   t94 = (v5359 * v5313)
   t95 = (v5372 ^ v5370)
   t96 = (v5374 * v5370)
   t97 = (v5385 >> 0x3c)
   t98 = (v5394 >> 0x20)
   t99 = (v5396 >> (zext<64>(extract<7:0>(v5387)) & 0x3f))
  t100 = (v5403 ^ v5381)
  t101 = (v5410 * v5370)
  t102 = (v5417 ^ v5355)
  t103 = (v5428 ^ v5421)
  t104 = (v5439 ^ v5437)
  t105 = (v5443 * v5437)
  t106 = (v5454 >> 0x3c)
  t107 = (v5463 >> 0x20)
  t108 = (v5465 >> (zext<64>(extract<7:0>(v5456)) & 0x3f))
  t109 = (v5472 ^ v5450)
  t110 = (v5479 * v5437)
  t111 = (v5486 ^ v5355)
  t112 = (v5497 ^ v5490)
  t113 = (v5366 ^ v5355)
  t114 = (v5539 + v5521)
  t115 = (v5499 | v5430)
  t116 = concat(0x0, ((v5561 == 1) ? 0x1 : 0x0))
  t117 = (v5567 ^ v5565)
  t118 = (v5569 * v5565)
  t119 = (v5580 >> 0x3c)
  t120 = (v5589 >> 0x20)
  t121 = (v5591 >> (zext<64>(extract<7:0>(v5582)) & 0x3f))
  t122 = (v5598 ^ v5576)
  t123 = (v5605 * v5565)
  t124 = (v5612 ^ v5355)
  t125 = concat(0x0, ((v5631 == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v5641)
  t127 = (v5664 ^ v5662)
  t128 = (v5666 * v5662)
  t129 = (v5677 >> 0x3c)
  t130 = (v5686 >> 0x20)
  t131 = (v5688 >> (zext<64>(extract<7:0>(v5679)) & 0x3f))
  t132 = (v5695 ^ v5673)
  t133 = (v5702 * v5662)
  t134 = (v5709 ^ v3952)
  t135 = (v5541 * v5649)
  t136 = (v5735 - v5731)
  t137 = (v5745 + v5737)
  t138 = (v5747 * v4305)
  t139 = (v5755 + v5731)
  t140 = concat(extract<63:8>(v5860), (extract<7:0>(v4358) & 0x1))
  t141 = (v5878 - v5799)
  t142 = (v5825 - v5799)
  t143 = (v5905 - v5901)
  t144 = (v5961 + v5913)
  t145 = zext<?>(v6222)
  t146 = zext<?>(v6225)
  t147 = (v6244 + v5799)
  t148 = (v6248 - v6246)
  t149 = (v6250 * v6226)
  t150 = (v6246 + v6258)
  t151 = (v6274 ^ v6270)
  t152 = (v6276 * v6270)
  t153 = (v6287 >> 0x3c)
  t154 = (v6296 >> 0x20)
  t155 = (v6298 >> (zext<64>(extract<7:0>(v6289)) & 0x3f))
  t156 = (v6312 - v6262)
  t157 = (v6305 ^ v6283)
  t158 = (v6322 * v6270)
  t159 = (v6335 ^ v6333)
  t160 = (v6337 * v6333)
  t161 = (v6348 >> 0x3c)
  t162 = (v6357 >> 0x20)
  t163 = (v6359 >> (zext<64>(extract<7:0>(v6350)) & 0x3f))
  t164 = (v6366 ^ v6344)
  t165 = (v6373 * v6333)
  t166 = (v6329 ^ v6380)
  t167 = (v6391 ^ v6384)
  t168 = (v6402 ^ v6400)
  t169 = (v6404 * v6400)
  t170 = (v6415 >> 0x3c)
  t171 = (v6424 >> 0x20)
  t172 = (v6426 >> (zext<64>(extract<7:0>(v6417)) & 0x3f))
  t173 = (v6433 ^ v6411)
  t174 = (v6440 * v6400)
  t175 = (v6447 ^ v6380)
  t176 = (v6460 ^ v6458)
  t177 = (v6462 * v6458)
  t178 = (v6473 >> 0x3c)
  t179 = (v6482 >> 0x20)
  t180 = (v6484 >> (zext<64>(extract<7:0>(v6475)) & 0x3f))
  t181 = (v6498 ^ v6451)
  t182 = (v6500 | v6393)
  t183 = (v6491 ^ v6469)
  t184 = (v6514 * v6458)
  t185 = (v6521 ^ v6380)
  t186 = (v6532 ^ v6525)
  t187 = (v6534 | v6507)
  t188 = concat(0x0, ((v6576 == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v6582)
  t190 = (v6272 ^ v6592)
  t191 = (v6594 * v6592)
  t192 = (v6605 >> 0x3c)
  t193 = (v6614 >> 0x20)
  t194 = (v6616 >> (zext<64>(extract<7:0>(v6607)) & 0x3f))
  t195 = (v6623 ^ v6601)
  t196 = (v6630 * v6592)
  t197 = (v6637 ^ v6380)
  t198 = (v6659 - v5799)
  t199 = (v6661 - v5901)
  t200 = (v6677 - v6258)
  t201 = (v6685 - v6567)
  t202 = (v6701 + v6693)
  t203 = (v5799 + v2792)
  t204 = (v6711 + v6244)
  t205 = (v6719 + v6258)
  t206 = (v6727 + v6567)
  t207 = (v6743 + v6735)
  t208 = (v6703 * v6590)
  t209 = (v6753 + v6781)
  t210 = (v6847 - v6774)
  t211 = (v6857 | v5642)
  t212 = (v6877 * v6859)
  t213 = (v6774 + v6879)
  t214 = (v7021 - v6883)
  t215 = (v6879 + v7033)
  t216 = (v6849 - v7037)
  t217 = (v7059 * v7045)
  t218 = (v7081 - v6883)
  t219 = (v7083 - v7077)
  t220 = (v7091 - v7033)
  t221 = (v7033 + v6883)
  t222 = (v7045 - v7077)
  t223 = (v7107 + v7077)
  t224 = (v7115 - v7133)
  t225 = (v7123 + v7133)
  t226 = (v7137 * v6785)
  t227 = (v7145 + v7166)
  t228 = (v7182 & v7178)
  t229 = (v7184 + v7184)
  t230 = (v7178 + v6845)
  t231 = (v7199 - v7191)
  t232 = (v7201 & v7211)
  t233 = (v7220 >> 0x25)
  t234 = (v7180 >> 0x24)
  t235 = zext<?>(v7236)
  t236 = (v7203 & v7211)
  t237 = concat(0x0, (((~(v7260) & ~(v7264)) == 1) ? 0x1 : 0x0))
  t238 = zext<?>(v7268)
  t239 = zext<?>(v7310)
  t240 = zext<?>(v7319)
  t241 = zext<?>(v7328)
  t242 = (v7329 << 0x25)
  t243 = (v7337 | v7244)
  t244 = (v7351 - v7344)
  t245 = (v7053 | v7153)
  t246 = (v7363 | v7370)
  t247 = (v7397 | v7388)
  t248 = (v7353 * v7404)
  t249 = (v7411 + v7344)
  t250 = (v7434 - v7344)
  t251 = (v7436 * v7404)
  t252 = (v7444 + v7344)
  t253 = (v7480 - v7473)
  t254 = (v7490 + v7482)
  t255 = (v7492 * v7404)
  t256 = (v7502 + v7510)
  t257 = (v7537 ^ v7533)
  t258 = (v7539 * v7533)
  t259 = (v7550 >> 0x3c)
  t260 = (v7559 >> 0x20)
  t261 = (v7561 >> (zext<64>(extract<7:0>(v7552)) & 0x3f))
  t262 = (v7568 ^ v7546)
  t263 = (v7535 ^ v7582)
  t264 = (v7584 * v7582)
  t265 = (v7595 >> 0x3c)
  t266 = (v7604 >> 0x20)
  t267 = (v7606 >> (zext<64>(extract<7:0>(v7597)) & 0x3f))
  t268 = (v7575 * v7533)
  t269 = (v7613 ^ v7591)
  t270 = (v7624 * v7582)
  t271 = (v7631 ^ v7620)
  t272 = (v7642 ^ v7635)
  t273 = (v7651 + v7644)
  t274 = (v7672 & v7211)
  t275 = (v7653 + v7661)
  t276 = (v7681 & v7211)
  t277 = (v7653 >> 0x25)
  t278 = zext<?>(v7714)
  t279 = (v7715 << 0x25)
  t280 = (v7734 | v7683)
  t281 = (v7748 | v4165)
  t282 = (v7757 | v7750)
  t283 = (v7766 | v7388)
  t284 = (v7780 * v7741)
  t285 = (v7786 * v7741)
  t286 = (v7788 + v7661)
  t287 = (v7792 * v7773)
  t288 = (v7800 + v7782)
  t289 = (v7930 - v7923)
  t290 = (v7932 * v7404)
  t291 = (v7940 + v7923)
  t292 = (v7963 ^ v7635)
  t293 = (v7972 + v7965)
  t294 = (v7661 + v7974)
  t295 = (v7982 & v7211)
  t296 = (v8005 * v8001)
  t297 = (v7974 >> 0x25)
  t298 = zext<?>(v8026)
  t299 = (v8027 << 0x25)
  t300 = (v8035 | v7990)
  t301 = (v8049 * v8042)
  t302 = (v8055 - v8007)
  t303 = (v8057 + v8051)
  t304 = (v8065 * v8090)
  t305 = (v8082 - v8007)
  t306 = (v8107 - v8092)
  t307 = (v8123 + v8115)
  t308 = (v8165 - v8163)
  t309 = (v8175 + v8167)
  t310 = (v8177 * v8090)
  t311 = (v8185 + v8163)
  t312 = (v8197 - v8189)
  t313 = (v8207 + v8199)
  t314 = (v8219 * v8003)
  t315 = (v8225 + v8221)
  t316 = (v8227 * v8090)
  t317 = (v8155 ^ v8250)
  t318 = (v8250 - v8259)
  t319 = (v8280 * v8261)
  t320 = (v8259 + v8282)
  t321 = (v8307 - v8286)
  t322 = (v8309 - v8286)
  t323 = (v8327 - v8323)
  t324 = (v8364 * v8366)
  t325 = (v8221 - v8235)
  t326 = (v8380 + v8372)
  t327 = (v8372 - v8390)
  t328 = (v8366 + v8405)
  t329 = (v8449 | v6554)
  t330 = (v8001 - v8007)
  t331 = (v8458 - v8466)
  t332 = (v8468 - v8445)
  t333 = (v8476 * v8451)
  t334 = (v8007 + v3687)
  t335 = (v8488 + v8466)
  t336 = (v8496 + v8445)
  t337 = (v8504 + v8484)
  t338 = (v8564 - v8252)
  t339 = (v8585 * v8566)
  t340 = (v8592 + v8252)
  t341 = (v8615 - v8537)
  t342 = (v8625 + v8617)
  t343 = (v8627 * v8645)
  t344 = (v8637 + v8647)
  t345 = (v8672 - v8546)
  t346 = (v8682 + v8674)
  t347 = (v8684 * v8645)
  t348 = (v8694 + v8702)
  t349 = (v8282 + v8323)
  t350 = (v8735 - v8727)
  t351 = -(v8747)
  t352 = (v8747 + v8323)
  t353 = (v8749 - v8323)
  t354 = (v8797 * v8799)
  t355 = (v8773 + v8801)
  t356 = (v8789 - v8801)
  t357 = (v8781 - v8801)
  t358 = (v8805 + v8831)
  t359 = (v8821 - v8831)
  t360 = (v8843 * v8583)
  t361 = (v8851 + v8835)
  t362 = (v8878 - v8876)
  t363 = (v8880 * v8706)
  t364 = (v8888 + v8876)
  t365 = (v8876 - v8913)
  t366 = (v8923 * v8915)
  t367 = (v8913 + v8925)
  t368 = (v8937 - v8929)
  t369 = (v8925 + v8947)
  t370 = (v8915 - v8951)
  t371 = (v8252 - v8929)
  t372 = (v8929 + v8947)
  t373 = (v8967 - v8947)
  t374 = (v8991 * v8959)
  t375 = (v8975 + v8993)
  t376 = (v8983 - v8993)
  t377 = (v8959 - v8993)
  t378 = (v8997 + v9021)
  t379 = (v9013 - v9021)
  t380 = (v9033 * v8583)
  t381 = (v9041 + v9025)
  t382 = (v9064 - v8189)
  t383 = (v9086 - v9076)
  t384 = (v9088 * v8799)
  t385 = (v9078 - v9098)
  t386 = (v9112 + v9110)
  t387 = (v9076 + v2792)
  t388 = (v9122 + v9098)
  t389 = (v9138 + v9130)
  t390 = (v9114 * v8583)
  t391 = (v9140 + v9148)
  t392 = (v9181 + v9173)
  t393 = (v9183 * v9096)
  t394 = (v9173 - v9191)
  t395 = (v9203 + v9195)
  t396 = (v9195 - v9213)
  t397 = (v9225 + v9217)
  t398 = (v9227 * v8583)
  t399 = (v8368 + v2952)
  t400 = (v9239 + v8235)
  t401 = (v9247 + v8390)
  t402 = (v9263 + v9191)
  t403 = (v9271 + v9213)
  t404 = (v9279 + v9235)
  t405 = (v9295 + v9287)
  t406 = (v9297 + v6787)
  t407 = (v9455 * v9453)
  t408 = (v9461 >> 0x20)
  t409 = (v9470 >> 0x3c)
  t410 = (v9463 >> (zext<64>(extract<7:0>(v9472)) & 0x3f))
  t411 = (v9479 ^ v9457)
  t412 = (v9486 * v9453)
  t413 = (v9493 ^ v9397)
  t414 = concat(extract<63:8>(v9391), 0x0)
  t415 = (v9508 * v9497)
  t416 = (v9514 ^ v9397)
  t417 = (v9516 ^ v9510)
  t418 = (v9530 * v9497)
  t419 = (v9536 - v9532)
  t420 = extract<63:56>(v2048)
  t421 = extract<55:48>(v2048)
  t422 = extract<47:40>(v2048)
  t423 = extract<39:32>(v2048)
  t424 = extract<31:24>(v2048)
  t425 = extract<23:16>(v2048)
  t426 = extract<15:8>(v2048)
  t427 = extract<63:56>(v2050)
  t428 = extract<55:48>(v2050)
  t429 = extract<47:40>(v2050)
  t430 = extract<39:32>(v2050)
  t431 = extract<31:24>(v2050)
  t432 = extract<23:16>(v2050)
  t433 = extract<15:8>(v2050)
  t434 = extract<63:56>(v2054)
  t435 = extract<55:48>(v2054)
  t436 = extract<47:40>(v2054)
  t437 = extract<39:32>(v2054)
  t438 = extract<31:24>(v2054)
  t439 = extract<23:16>(v2054)
  t440 = extract<15:8>(v2054)
  t441 = extract<63:56>(v2058)
  t442 = extract<55:48>(v2058)
  t443 = extract<47:40>(v2058)
  t444 = extract<39:32>(v2058)
  t445 = extract<31:24>(v2058)
  t446 = extract<23:16>(v2058)
  t447 = extract<15:8>(v2058)
  t448 = extract<63:56>(v2056)
  t449 = extract<55:48>(v2056)
  t450 = extract<47:40>(v2056)
  t451 = extract<39:32>(v2056)
  t452 = extract<31:24>(v2056)
  t453 = extract<23:16>(v2056)
  t454 = extract<15:8>(v2056)
  t455 = extract<63:56>(v2051)
  t456 = extract<55:48>(v2051)
  t457 = extract<47:40>(v2051)
  t458 = extract<39:32>(v2051)
  t459 = extract<31:24>(v2051)
  t460 = extract<23:16>(v2051)
  t461 = extract<15:8>(v2051)
  t462 = extract<63:56>(v2053)
  t463 = extract<55:48>(v2053)
  t464 = extract<47:40>(v2053)
  t465 = extract<39:32>(v2053)
  t466 = extract<31:24>(v2053)
  t467 = extract<23:16>(v2053)
  t468 = extract<15:8>(v2053)
  t469 = extract<63:56>(v2055)
  t470 = extract<55:48>(v2055)
  t471 = extract<47:40>(v2055)
  t472 = extract<39:32>(v2055)
  t473 = extract<31:24>(v2055)
  t474 = extract<23:16>(v2055)
  t475 = extract<15:8>(v2055)
  t476 = extract<63:56>(v2057)
  t477 = extract<55:48>(v2057)
  t478 = extract<47:40>(v2057)
  t479 = extract<39:32>(v2057)
  t480 = extract<31:24>(v2057)
  t481 = extract<23:16>(v2057)
  t482 = extract<15:8>(v2057)
  t483 = extract<63:56>(v2403)
  t484 = extract<55:48>(v2403)
  t485 = extract<47:40>(v2403)
  t486 = extract<39:32>(v2403)
  t487 = extract<31:24>(v2403)
  t488 = extract<23:16>(v2403)
  t489 = extract<15:8>(v2403)
  t490 = extract<63:56>(v2059)
  t491 = extract<55:48>(v2059)
  t492 = extract<47:40>(v2059)
  t493 = extract<39:32>(v2059)
  t494 = extract<31:24>(v2059)
  t495 = extract<23:16>(v2059)
  t496 = extract<15:8>(v2059)
  t497 = extract<63:56>(v2049)
  t498 = extract<55:48>(v2049)
  t499 = extract<47:40>(v2049)
  t500 = extract<39:32>(v2049)
  t501 = extract<31:24>(v2049)
  t502 = extract<23:16>(v2049)
  t503 = extract<15:8>(v2049)
  t504 = extract<63:56>(v2805)
  t505 = extract<55:48>(v2805)
  t506 = extract<47:40>(v2805)
  t507 = extract<39:32>(v2805)
  t508 = extract<31:24>(v2805)
  t509 = extract<23:16>(v2805)
  t510 = extract<15:8>(v2805)
  t511 = extract<63:56>(v2818)
  t512 = extract<55:48>(v2818)
  t513 = extract<47:40>(v2818)
  t514 = extract<39:32>(v2818)
  t515 = extract<31:24>(v2818)
  t516 = extract<23:16>(v2818)
  t517 = extract<15:8>(v2818)
  t518 = extract<63:56>(v2906)
  t519 = extract<55:48>(v2906)
  t520 = extract<47:40>(v2906)
  t521 = extract<39:32>(v2906)
  t522 = extract<31:24>(v2906)
  t523 = extract<23:16>(v2906)
  t524 = extract<15:8>(v2906)
  t525 = extract<63:56>(v2939)
  t526 = extract<55:48>(v2939)
  t527 = extract<47:40>(v2939)
  t528 = extract<39:32>(v2939)
  t529 = extract<31:24>(v2939)
  t530 = extract<23:16>(v2939)
  t531 = extract<15:8>(v2939)
  t532 = extract<63:56>(v2965)
  t533 = extract<55:48>(v2965)
  t534 = extract<47:40>(v2965)
  t535 = extract<39:32>(v2965)
  t536 = extract<31:24>(v2965)
  t537 = extract<23:16>(v2965)
  t538 = extract<15:8>(v2965)
  t539 = extract<63:56>(v2991)
  t540 = extract<55:48>(v2991)
  t541 = extract<47:40>(v2991)
  t542 = extract<39:32>(v2991)
  t543 = extract<31:24>(v2991)
  t544 = extract<23:16>(v2991)
  t545 = extract<15:8>(v2991)
  t546 = extract<63:56>(v3004)
  t547 = extract<55:48>(v3004)
  t548 = extract<47:40>(v3004)
  t549 = extract<39:32>(v3004)
  t550 = extract<31:24>(v3004)
  t551 = extract<23:16>(v3004)
  t552 = extract<15:8>(v3004)
  t553 = extract<63:56>(v3017)
  t554 = extract<55:48>(v3017)
  t555 = extract<47:40>(v3017)
  t556 = extract<39:32>(v3017)
  t557 = extract<31:24>(v3017)
  t558 = extract<23:16>(v3017)
  t559 = extract<15:8>(v3017)
  t560 = extract<63:56>(v3030)
  t561 = extract<55:48>(v3030)
  t562 = extract<47:40>(v3030)
  t563 = extract<39:32>(v3030)
  t564 = extract<31:24>(v3030)
  t565 = extract<23:16>(v3030)
  t566 = extract<15:8>(v3030)
  t567 = extract<63:56>(v3043)
  t568 = extract<55:48>(v3043)
  t569 = extract<47:40>(v3043)
  t570 = extract<39:32>(v3043)
  t571 = extract<31:24>(v3043)
  t572 = extract<23:16>(v3043)
  t573 = extract<15:8>(v3043)
  t574 = extract<63:56>(v3056)
  t575 = extract<55:48>(v3056)
  t576 = extract<47:40>(v3056)
  t577 = extract<39:32>(v3056)
  t578 = extract<31:24>(v3056)
  t579 = extract<23:16>(v3056)
  t580 = extract<15:8>(v3056)
  t581 = extract<63:56>(v3952)
  t582 = extract<55:48>(v3952)
  t583 = extract<47:40>(v3952)
  t584 = extract<39:32>(v3952)
  t585 = extract<31:24>(v3952)
  t586 = extract<23:16>(v3952)
  t587 = extract<15:8>(v3952)
  t588 = extract<63:56>(v3994)
  t589 = extract<55:48>(v3994)
  t590 = extract<47:40>(v3994)
  t591 = extract<39:32>(v3994)
  t592 = extract<31:24>(v3994)
  t593 = extract<23:16>(v3994)
  t594 = extract<15:8>(v3994)
  t595 = (v4256 - v4263)
  t596 = (extract<31:0>(v4295) & extract<31:0>(v4192))
  t597 = (extract<31:0>(v4356) >> 0x1f)
  t598 = extract<63:56>(v4359)
  t599 = extract<55:48>(v4359)
  t600 = extract<47:40>(v4359)
  t601 = extract<39:32>(v4359)
  t602 = extract<31:24>(v4358)
  t603 = extract<23:16>(v4358)
  t604 = extract<15:8>(v4358)
  t605 = extract<63:56>(v4305)
  t606 = extract<55:48>(v4305)
  t607 = extract<47:40>(v4305)
  t608 = extract<39:32>(v4305)
  t609 = extract<31:24>(v4297)
  t610 = extract<23:16>(v4297)
  t611 = extract<15:8>(v4297)
  t612 = extract<63:56>(v5119)
  t613 = extract<55:48>(v5119)
  t614 = extract<47:40>(v5119)
  t615 = extract<39:32>(v5119)
  t616 = extract<31:24>(v5119)
  t617 = extract<23:16>(v5119)
  t618 = extract<15:8>(v5119)
  t619 = extract<63:56>(v5506)
  t620 = extract<55:48>(v5506)
  t621 = extract<47:40>(v5506)
  t622 = extract<39:32>(v5506)
  t623 = extract<31:24>(v5506)
  t624 = extract<23:16>(v5506)
  t625 = extract<15:8>(v5506)
  t626 = extract<63:56>(v5521)
  t627 = extract<55:48>(v5521)
  t628 = extract<47:40>(v5521)
  t629 = extract<39:32>(v5521)
  t630 = extract<31:24>(v5521)
  t631 = extract<23:16>(v5521)
  t632 = extract<15:8>(v5521)
  t633 = (v5616 - v5623)
  t634 = (extract<31:0>(v5639) & extract<31:0>(v5563))
  t635 = extract<63:56>(v5642)
  t636 = extract<55:48>(v5642)
  t637 = extract<47:40>(v5642)
  t638 = extract<39:32>(v5642)
  t639 = extract<31:24>(v5641)
  t640 = extract<23:16>(v5641)
  t641 = extract<15:8>(v5641)
  t642 = extract<63:56>(v5713)
  t643 = extract<55:48>(v5713)
  t644 = extract<47:40>(v5713)
  t645 = extract<39:32>(v5713)
  t646 = extract<31:24>(v5713)
  t647 = extract<23:16>(v5713)
  t648 = extract<15:8>(v5713)
  t649 = (extract<7:0>(v4358) & 0x1)
  t650 = zext<?>(v6221)
  t651 = (v6222 & 0x1)
  t652 = extract<63:56>(v6226)
  t653 = extract<55:48>(v6226)
  t654 = extract<47:40>(v6226)
  t655 = extract<39:32>(v6226)
  t656 = extract<31:24>(v6225)
  t657 = extract<23:16>(v6225)
  t658 = extract<15:8>(v6225)
  t659 = (extract<31:0>(v6580) & 0x1)
  t660 = extract<63:56>(v6641)
  t661 = extract<55:48>(v6641)
  t662 = extract<47:40>(v6641)
  t663 = extract<39:32>(v6641)
  t664 = extract<31:24>(v6641)
  t665 = extract<23:16>(v6641)
  t666 = extract<15:8>(v6641)
  t667 = extract<63:56>(v6787)
  t668 = extract<55:48>(v6787)
  t669 = extract<47:40>(v6787)
  t670 = extract<39:32>(v6787)
  t671 = extract<31:24>(v6787)
  t672 = extract<23:16>(v6787)
  t673 = extract<15:8>(v6787)
  t674 = extract<63:56>(v6859)
  t675 = extract<55:48>(v6859)
  t676 = extract<47:40>(v6859)
  t677 = extract<39:32>(v6859)
  t678 = extract<31:24>(v6859)
  t679 = extract<23:16>(v6859)
  t680 = extract<15:8>(v6859)
  t681 = extract<63:56>(v7059)
  t682 = extract<55:48>(v7059)
  t683 = extract<47:40>(v7059)
  t684 = extract<39:32>(v7059)
  t685 = extract<63:56>(v6785)
  t686 = extract<55:48>(v6785)
  t687 = extract<47:40>(v6785)
  t688 = extract<39:32>(v6785)
  t689 = extract<31:24>(v6582)
  t690 = extract<23:16>(v6582)
  t691 = extract<15:8>(v6582)
  t692 = (extract<31:0>(v7229) & 0x49799be)
  t693 = (v7244 - v7213)
  t694 = (extract<31:0>(v7266) | v7236)
  t695 = (v7213 - v7178)
  t696 = extract<63:56>(v7286)
  t697 = extract<55:48>(v7286)
  t698 = extract<47:40>(v7286)
  t699 = extract<39:32>(v7286)
  t700 = extract<31:24>(v7286)
  t701 = extract<23:16>(v7286)
  t702 = extract<15:8>(v7286)
  t703 = extract<63:56>(v7170)
  t704 = extract<55:48>(v7170)
  t705 = extract<47:40>(v7170)
  t706 = extract<39:32>(v7170)
  t707 = extract<31:24>(v7170)
  t708 = extract<23:16>(v7170)
  t709 = extract<15:8>(v7170)
  t710 = (extract<31:0>(v7222) + zext<?>(v7278))
  t711 = (v7310 - v7268)
  t712 = (v7319 + 0x64bccdf)
  t713 = extract<63:56>(v7370)
  t714 = extract<55:48>(v7370)
  t715 = extract<47:40>(v7370)
  t716 = extract<39:32>(v7370)
  t717 = extract<31:24>(v7370)
  t718 = extract<23:16>(v7370)
  t719 = extract<15:8>(v7370)
  t720 = extract<63:56>(v7415)
  t721 = extract<55:48>(v7415)
  t722 = extract<47:40>(v7415)
  t723 = extract<39:32>(v7415)
  t724 = extract<31:24>(v7415)
  t725 = extract<23:16>(v7415)
  t726 = extract<15:8>(v7415)
  t727 = extract<63:56>(v7448)
  t728 = extract<55:48>(v7448)
  t729 = extract<47:40>(v7448)
  t730 = extract<39:32>(v7448)
  t731 = extract<31:24>(v7448)
  t732 = extract<23:16>(v7448)
  t733 = extract<15:8>(v7448)
  t734 = extract<63:56>(v7404)
  t735 = extract<55:48>(v7404)
  t736 = extract<47:40>(v7404)
  t737 = extract<39:32>(v7404)
  t738 = extract<31:24>(v7404)
  t739 = extract<23:16>(v7404)
  t740 = extract<15:8>(v7404)
  t741 = (v7683 - v7674)
  t742 = ((extract<31:0>(v7699) + 0x3ff) + zext<?>(v7708))
  t743 = extract<63:56>(v7525)
  t744 = extract<55:48>(v7525)
  t745 = extract<47:40>(v7525)
  t746 = extract<39:32>(v7525)
  t747 = extract<31:24>(v7525)
  t748 = extract<23:16>(v7525)
  t749 = extract<15:8>(v7525)
  t750 = extract<63:56>(v7804)
  t751 = extract<55:48>(v7804)
  t752 = extract<47:40>(v7804)
  t753 = extract<39:32>(v7804)
  t754 = extract<31:24>(v7804)
  t755 = extract<23:16>(v7804)
  t756 = extract<15:8>(v7804)
  t757 = extract<63:56>(v7944)
  t758 = extract<55:48>(v7944)
  t759 = extract<47:40>(v7944)
  t760 = extract<39:32>(v7944)
  t761 = extract<31:24>(v7944)
  t762 = extract<23:16>(v7944)
  t763 = extract<15:8>(v7944)
  t764 = (v7990 - v7665)
  t765 = ((extract<31:0>(v8011) + 0x3ff) + zext<?>(v8020))
  t766 = extract<63:56>(v8092)
  t767 = extract<55:48>(v8092)
  t768 = extract<47:40>(v8092)
  t769 = extract<39:32>(v8092)
  t770 = extract<31:24>(v8092)
  t771 = extract<23:16>(v8092)
  t772 = extract<15:8>(v8092)
  t773 = extract<63:56>(v8125)
  t774 = extract<55:48>(v8125)
  t775 = extract<47:40>(v8125)
  t776 = extract<39:32>(v8125)
  t777 = extract<31:24>(v8125)
  t778 = extract<23:16>(v8125)
  t779 = extract<15:8>(v8125)
  t780 = extract<63:56>(v8235)
  t781 = extract<55:48>(v8235)
  t782 = extract<47:40>(v8235)
  t783 = extract<39:32>(v8235)
  t784 = extract<31:24>(v8235)
  t785 = extract<23:16>(v8235)
  t786 = extract<15:8>(v8235)
  t787 = extract<63:56>(v8261)
  t788 = extract<55:48>(v8261)
  t789 = extract<47:40>(v8261)
  t790 = extract<39:32>(v8261)
  t791 = extract<31:24>(v8261)
  t792 = extract<23:16>(v8261)
  t793 = extract<15:8>(v8261)
  t794 = extract<63:56>(v8286)
  t795 = extract<55:48>(v8286)
  t796 = extract<47:40>(v8286)
  t797 = extract<39:32>(v8286)
  t798 = extract<31:24>(v8286)
  t799 = extract<23:16>(v8286)
  t800 = extract<15:8>(v8286)
  t801 = extract<63:56>(v8390)
  t802 = extract<55:48>(v8390)
  t803 = extract<47:40>(v8390)
  t804 = extract<39:32>(v8390)
  t805 = extract<31:24>(v8390)
  t806 = extract<23:16>(v8390)
  t807 = extract<15:8>(v8390)
  t808 = extract<63:56>(v8512)
  t809 = extract<55:48>(v8512)
  t810 = extract<47:40>(v8512)
  t811 = extract<39:32>(v8512)
  t812 = extract<31:24>(v8512)
  t813 = extract<23:16>(v8512)
  t814 = extract<15:8>(v8512)
  t815 = extract<63:56>(v8596)
  t816 = extract<55:48>(v8596)
  t817 = extract<47:40>(v8596)
  t818 = extract<39:32>(v8596)
  t819 = extract<31:24>(v8596)
  t820 = extract<23:16>(v8596)
  t821 = extract<15:8>(v8596)
  t822 = extract<63:56>(v8651)
  t823 = extract<55:48>(v8651)
  t824 = extract<47:40>(v8651)
  t825 = extract<39:32>(v8651)
  t826 = extract<31:24>(v8651)
  t827 = extract<23:16>(v8651)
  t828 = extract<15:8>(v8651)
  t829 = extract<63:56>(v8708)
  t830 = extract<55:48>(v8708)
  t831 = extract<47:40>(v8708)
  t832 = extract<39:32>(v8708)
  t833 = extract<31:24>(v8708)
  t834 = extract<23:16>(v8708)
  t835 = extract<15:8>(v8708)
  t836 = extract<63:56>(v8855)
  t837 = extract<55:48>(v8855)
  t838 = extract<47:40>(v8855)
  t839 = extract<39:32>(v8855)
  t840 = extract<31:24>(v8855)
  t841 = extract<23:16>(v8855)
  t842 = extract<15:8>(v8855)
  t843 = extract<63:56>(v8892)
  t844 = extract<55:48>(v8892)
  t845 = extract<47:40>(v8892)
  t846 = extract<39:32>(v8892)
  t847 = extract<31:24>(v8892)
  t848 = extract<23:16>(v8892)
  t849 = extract<15:8>(v8892)
  t850 = extract<63:56>(v9045)
  t851 = extract<55:48>(v9045)
  t852 = extract<47:40>(v9045)
  t853 = extract<39:32>(v9045)
  t854 = extract<31:24>(v9045)
  t855 = extract<23:16>(v9045)
  t856 = extract<15:8>(v9045)
  t857 = extract<63:56>(v9152)
  t858 = extract<55:48>(v9152)
  t859 = extract<47:40>(v9152)
  t860 = extract<39:32>(v9152)
  t861 = extract<31:24>(v9152)
  t862 = extract<23:16>(v9152)
  t863 = extract<15:8>(v9152)
  t864 = extract<63:56>(v9361)
  t865 = extract<55:48>(v9361)
  t866 = extract<47:40>(v9361)
  t867 = extract<39:32>(v9361)
  t868 = extract<31:24>(v9361)
  t869 = extract<23:16>(v9361)
  t870 = extract<15:8>(v9361)
  t871 = extract<63:56>(v9391)
  t872 = extract<55:48>(v9391)
  t873 = extract<47:40>(v9391)
  t874 = extract<39:32>(v9391)
  t875 = extract<31:24>(v9391)
  t876 = extract<23:16>(v9391)
  t877 = extract<15:8>(v9391)
  t878 = extract<7:0>(v9532)
  t879 = (0x2 * extract<7:0>(v9532))
  t880 = (0x3 * extract<7:0>(v9532))
  t881 = (0x4 * extract<7:0>(v9532))
  t882 = (0x5 * extract<7:0>(v9532))
  t883 = (0x6 * extract<7:0>(v9532))
  t884 = (0x7 * extract<7:0>(v9532))
  t885 = (0x8 * extract<7:0>(v9532))
  t886 = (0x9 * extract<7:0>(v9532))
  t887 = (0xa * extract<7:0>(v9532))
  t888 = (0xb * extract<7:0>(v9532))
  t889 = (0xc * extract<7:0>(v9532))
  t890 = (0xd * extract<7:0>(v9532))
  t891 = (0xe * extract<7:0>(v9532))
  t892 = (0xf * extract<7:0>(v9532))
  t893 = (0x10 * extract<7:0>(v9532))
  t894 = (0x11 * extract<7:0>(v9532))
  t895 = (0x12 * extract<7:0>(v9532))
  t896 = (0x13 * extract<7:0>(v9532))
  t897 = (0x14 * extract<7:0>(v9532))
  t898 = (0x15 * extract<7:0>(v9532))
  t899 = (0x16 * extract<7:0>(v9532))
  t900 = (0x17 * extract<7:0>(v9532))
  t901 = (0x18 * extract<7:0>(v9532))
  t902 = (0x19 * extract<7:0>(v9532))
  t903 = (0x1a * extract<7:0>(v9532))
  t904 = (0x1b * extract<7:0>(v9532))
  t905 = (0x1c * extract<7:0>(v9532))
  t906 = (0x1d * extract<7:0>(v9532))
  t907 = (0x1e * extract<7:0>(v9532))
  t908 = (0x1f * extract<7:0>(v9532))
  t909 = (0x20 * extract<7:0>(v9532))
  t910 = (0x21 * extract<7:0>(v9532))
  t911 = (0x22 * extract<7:0>(v9532))
  t912 = (0x23 * extract<7:0>(v9532))
  t913 = (0x24 * extract<7:0>(v9532))
  t914 = (0x25 * extract<7:0>(v9532))
  t915 = (0x26 * extract<7:0>(v9532))
  t916 = (0x27 * extract<7:0>(v9532))
  t917 = (0x28 * extract<7:0>(v9532))
  t918 = (0x29 * extract<7:0>(v9532))
  t919 = (0x2a * extract<7:0>(v9532))
  t920 = (0x2b * extract<7:0>(v9532))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417446b0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1412e04c5: mov rbp, rsp
    rbp = v2770;

    // 0x1412e04cf: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1412e04da: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1412e04e6: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1412e04fb: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1412e0503: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1412e0535: mov rax, r9
    rax = v2878;

    // 0x1412e0548: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1412e0551: imul r8, rsi
    r8 = v2898;

    // 0x1412e055b: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x1412e056a: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1412e0576: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1412e0582: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1412e0591: mov r11, qword ptr [r12 + 0xf8]
    r11 = v2053;

    // 0x1412e05a0: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x1412e05af: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2057;

    // 0x1412e05be: mov r13, qword ptr [r12 + 0x150]
    r13 = v2403;

    // 0x1412e05cd: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1412e05dc: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1412e0603: mov rdi, r9
    rdi = v2878;

    // 0x1412e0616: imul r8, rsi
    r8 = v3103;

    // 0x1412e063b: mov rdi, r9
    rdi = v2878;

    // 0x1412e064e: imul r8, rsi
    r8 = v3165;

    // 0x1412e0673: mov rdi, r9
    rdi = v2878;

    // 0x1412e0686: imul r8, rsi
    r8 = v3227;

    // 0x1412e069a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2831;

    // 0x1412e06af: mov rcx, r9
    rcx = v2878;

    // 0x1412e06c2: imul rdi, rsi
    rdi = v3291;

    // 0x1412e06e7: mov rcx, r9
    rcx = v2878;

    // 0x1412e06fa: imul rdi, rsi
    rdi = v3353;

    // 0x1412e06fe: mov r8, rsi
    r8 = v2874;

    // 0x1412e0722: mov rcx, r9
    rcx = v2878;

    // 0x1412e0735: imul rdi, rsi
    rdi = v3417;

    // 0x1412e075a: mov rcx, r9
    rcx = v2878;

    // 0x1412e076d: imul rdi, rsi
    rdi = v3479;

    // 0x1412e0793: mov rsi, r10
    rsi = v2846;

    // 0x1412e07bb: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2952;

    // 0x1412e0805: imul r9, r8
    r9 = v3662;

    // 0x1412e081d: imul rcx, r8
    rcx = v3616;

    // 0x1412e0845: mov r8, rdi
    r8 = v3741;

    // 0x1412e0848: mov rdi, r14
    rdi = v2844;

    // 0x1412e087b: imul rdi, r8
    rdi = v3801;

    // 0x1412e0890: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3056;

    // 0x1412e0894: mov r11, rdi
    r11 = v3850;

    // 0x1412e0897: xor r11, rax
    r11 = t1;

    // 0x1412e089a: imul r11, rax
    r11 = t2;

    // 0x1412e089e: mov rcx, r11
    rcx = v3861;

    // 0x1412e08a1: shr rcx, 0x3c
    rcx = t3;

    // 0x1412e08a5: mov r13, r11
    r13 = v3861;

    // 0x1412e08a8: shr r13, 0x20
    r13 = t4;

    // 0x1412e08ac: shr r13, cl
    r13 = t5;

    // 0x1412e08b9: mov r14, rdi
    r14 = v3850;

    // 0x1412e08bc: xor r14, rbx
    r14 = t6;

    // 0x1412e08bf: imul r14, rbx
    r14 = t7;

    // 0x1412e08c3: mov rcx, r14
    rcx = v3901;

    // 0x1412e08c6: shr rcx, 0x3c
    rcx = t8;

    // 0x1412e08ca: mov rsi, r14
    rsi = v3901;

    // 0x1412e08cd: shr rsi, 0x20
    rsi = t9;

    // 0x1412e08d1: shr rsi, cl
    rsi = t10;

    // 0x1412e08d4: xor r13, r11
    r13 = t11;

    // 0x1412e08d7: imul r13, rax
    r13 = t12;

    // 0x1412e08db: xor rsi, r14
    rsi = t13;

    // 0x1412e08de: imul rsi, rbx
    rsi = t14;

    // 0x1412e08e2: mov rbx, rsi
    rbx = v3948;

    // 0x1412e08f7: mov rax, qword ptr [rbp - 0x90]
    rax = v3030;

    // 0x1412e08fe: lea r12, [r15 + rax]
    r12 = t15;

    // 0x1412e0902: imul r12, r8
    r12 = v3986;

    // 0x1412e0906: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3687;

    // 0x1412e090d: add r12, rsi
    r12 = t16;

    // 0x1412e0936: xor r13, rbx
    r13 = t17;

    // 0x1412e0945: xor r8, r13
    r8 = t18;

    // 0x1412e0948: setne al
    rax = t19;

    // 0x1412e095c: mov rdx, rdi
    rdx = v3850;

    // 0x1412e095f: xor rdx, r13
    rdx = t20;

    // 0x1412e0962: imul rdx, r13
    rdx = t21;

    // 0x1412e0966: mov rcx, rdx
    rcx = v4078;

    // 0x1412e0969: shr rcx, 0x3c
    rcx = t22;

    // 0x1412e096d: mov rax, rdx
    rax = v4078;

    // 0x1412e0970: shr rax, 0x20
    rax = t23;

    // 0x1412e0974: shr rax, cl
    rax = t24;

    // 0x1412e0977: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3555;

    // 0x1412e097f: xor rax, rdx
    rax = t25;

    // 0x1412e0982: imul rax, r13
    rax = t26;

    // 0x1412e098a: xor rax, rbx
    rax = t27;

    // 0x1412e0999: xor rcx, rax
    rcx = t28;

    // 0x1412e099c: setne dl
    rdx = t29;

    // 0x1412e09a8: or rcx, r8
    rcx = t30;

    // 0x1412e09ab: sete al
    rax = t31;

    // 0x1412e09b8: xor rdi, rdx
    rdi = t32;

    // 0x1412e09bb: imul rdi, rdx
    rdi = t33;

    // 0x1412e09bf: mov rcx, rdi
    rcx = v4203;

    // 0x1412e09c2: shr rcx, 0x3c
    rcx = t34;

    // 0x1412e09c6: mov r9, rdi
    r9 = v4203;

    // 0x1412e09c9: shr r9, 0x20
    r9 = t35;

    // 0x1412e09cd: shr r9, cl
    r9 = t36;

    // 0x1412e09de: xor r9, rdi
    r9 = t37;

    // 0x1412e09e1: imul r9, rdx
    r9 = t38;

    // 0x1412e09e5: xor r9, rbx
    r9 = t39;

    // 0x1412e09f7: setne dl
    rdx = t40;

    // 0x1412e0a06: sete cl
    rcx = t41;

    // 0x1412e0a09: and ecx, eax
    rcx = t42;

    // 0x1412e0a0b: mov rdi, rcx
    rdi = v4298;

    // 0x1412e0a18: mov r8, qword ptr [rbp - 0x30]
    r8 = v2846;

    // 0x1412e0a1f: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3043;

    // 0x1412e0a26: lea rcx, [rax + rsi]
    rcx = t43;

    // 0x1412e0a2a: neg rcx
    rcx = t44;

    // 0x1412e0a2d: add rcx, rbp
    rcx = t45;

    // 0x1412e0a30: add rcx, -0x100
    rcx = t46;

    // 0x1412e0a41: add rdx, rcx
    rdx = t47;

    // 0x1412e0a44: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3017;

    // 0x1412e0a4b: shr r13d, 0x1f
    r13 = t48;

    // 0x1412e0a53: imul rdx, r13
    rdx = t49;

    // 0x1412e0a57: add rdx, rax
    rdx = t50;

    // 0x1412e0a64: add rax, rdx
    rax = t51;

    // 0x1412e0a6b: imul rcx, rdi
    rcx = t52;

    // 0x1412e0a6f: mov r9, rdi
    r9 = v4305;

    // 0x1412e0a76: mov r12, qword ptr [rbp - 0x48]
    r12 = v2952;

    // 0x1412e0a7d: add r15, rcx
    r15 = t53;

    // 0x1412e0a80: mov rdx, rsi
    rdx = v4318;

    // 0x1412e0a83: sub rdx, r15
    rdx = t54;

    // 0x1412e0a86: add rax, rdx
    rax = t55;

    // 0x1412e0a89: mov r10, qword ptr [rbp - 0x50]
    r10 = v3365;

    // 0x1412e0a8d: imul rax, r10
    rax = v4446;

    // 0x1412e0a91: mov r13, qword ptr [rbp - 0x58]
    r13 = v3587;

    // 0x1412e0a98: sub r11, rax
    r11 = t56;

    // 0x1412e0a9b: sub r11, rcx
    r11 = t57;

    // 0x1412e0a9e: add rax, r15
    rax = t58;

    // 0x1412e0aa1: mov r15, qword ptr [rbp - 0x18]
    r15 = v3743;

    // 0x1412e0aa5: imul r11, r15
    r11 = v4478;

    // 0x1412e0aa9: add rax, r11
    rax = t59;

    // 0x1412e0ab6: mov r11, qword ptr [rcx + rax]
    r11 = v4107;

    // 0x1412e0ad2: mov rcx, rdi
    rcx = v4523;

    // 0x1412e0b02: imul r14, r9
    r14 = t60;

    // 0x1412e0b06: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3747;

    // 0x1412e0b0d: sub rsi, r14
    rsi = t61;

    // 0x1412e0b10: imul rdx, qword ptr [rbp - 0x20]
    rdx = t62;

    // 0x1412e0b15: add rdx, rax
    rdx = t63;

    // 0x1412e0b22: add rax, rdx
    rax = t64;

    // 0x1412e0b25: add rax, rsi
    rax = t65;

    // 0x1412e0b2b: imul rax, r10
    rax = v4622;

    // 0x1412e0b2f: mov r13, r10
    r13 = v4454;

    // 0x1412e0b32: sub rcx, rax
    rcx = t66;

    // 0x1412e0b35: sub rcx, r14
    rcx = t67;

    // 0x1412e0b3b: add rbx, r14
    rbx = t68;

    // 0x1412e0b3e: add rbx, rax
    rbx = t69;

    // 0x1412e0b41: imul rcx, r15
    rcx = v4652;

    // 0x1412e0b45: add rbx, rcx
    rbx = t70;

    // 0x1412e0b76: mov rax, r11
    rax = v4510;

    // 0x1412e0b79: mov rdx, r11
    rdx = v4510;

    // 0x1412e0b83: mov rcx, rdx
    rcx = v4738;

    // 0x1412e0b8a: mov r12, rdx
    r12 = v4738;

    // 0x1412e0ba1: mov r14, r11
    r14 = v4510;

    // 0x1412e0bab: mov rcx, r14
    rcx = v4785;

    // 0x1412e0bb2: mov r11, r14
    r11 = v4785;

    // 0x1412e0bd4: mov rdx, rax
    rdx = v4727;

    // 0x1412e0bd7: mov rsi, rax
    rsi = v4727;

    // 0x1412e0be5: mov rcx, rdx
    rcx = v4860;

    // 0x1412e0bec: mov r14, rdx
    r14 = v4860;

    // 0x1412e0c1a: imul r10, qword ptr [rbp - 0x10]
    r10 = t71;

    // 0x1412e0c38: mov rcx, rsi
    rcx = v4954;

    // 0x1412e0c3f: mov r14, rsi
    r14 = v4954;

    // 0x1412e0c6e: mov rax, qword ptr [rbp - 0x20]
    rax = v4359;

    // 0x1412e0c72: or eax, ecx
    rax = t48;

    // 0x1412e0c74: imul rax, r15
    rax = t72;

    // 0x1412e0c78: sub r9, r10
    r9 = t73;

    // 0x1412e0c85: add rcx, r9
    rcx = t74;

    // 0x1412e0c88: add rcx, rax
    rcx = t75;

    // 0x1412e0c8b: imul rcx, r13
    rcx = v5064;

    // 0x1412e0c9c: sub rax, r10
    rax = t76;

    // 0x1412e0c9f: sub rax, rcx
    rax = t77;

    // 0x1412e0cac: add rdi, rax
    rdi = t78;

    // 0x1412e0caf: add r10, qword ptr [rbp - 0x40]
    r10 = t79;

    // 0x1412e0cb3: add r10, rcx
    r10 = t80;

    // 0x1412e0ce7: imul rdx, r13
    rdx = v5166;

    // 0x1412e0d1f: mov r15, qword ptr [rbp - 0x18]
    r15 = v3743;

    // 0x1412e0d23: imul r9, r15
    r9 = v5205;

    // 0x1412e0d3b: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2965;

    // 0x1412e0d3f: mov rdx, rsi
    rdx = v5266;

    // 0x1412e0d42: xor rdx, rax
    rdx = t81;

    // 0x1412e0d45: imul rdx, rax
    rdx = t82;

    // 0x1412e0d49: mov rcx, rdx
    rcx = v5277;

    // 0x1412e0d4c: shr rcx, 0x3c
    rcx = t83;

    // 0x1412e0d50: mov r9, rdx
    r9 = v5277;

    // 0x1412e0d53: shr r9, 0x20
    r9 = t84;

    // 0x1412e0d57: shr r9, cl
    r9 = t85;

    // 0x1412e0d5a: xor r9, rdx
    r9 = t86;

    // 0x1412e0d67: mov r10, rsi
    r10 = v5266;

    // 0x1412e0d6a: mov r11, rsi
    r11 = v5266;

    // 0x1412e0d6d: xor r10, rdx
    r10 = t87;

    // 0x1412e0d70: imul r10, rdx
    r10 = t88;

    // 0x1412e0d74: mov rcx, r10
    rcx = v5326;

    // 0x1412e0d77: shr rcx, 0x3c
    rcx = t89;

    // 0x1412e0d7b: mov rsi, r10
    rsi = v5326;

    // 0x1412e0d7e: shr rsi, 0x20
    rsi = t90;

    // 0x1412e0d82: shr rsi, cl
    rsi = t91;

    // 0x1412e0d85: imul r9, rax
    r9 = t92;

    // 0x1412e0d89: xor rsi, r10
    rsi = t93;

    // 0x1412e0d8c: imul rsi, rdx
    rsi = t94;

    // 0x1412e0d9a: mov rdx, r11
    rdx = v5317;

    // 0x1412e0d9d: xor rdx, rax
    rdx = t95;

    // 0x1412e0da0: imul rdx, rax
    rdx = t96;

    // 0x1412e0da4: mov rcx, rdx
    rcx = v5381;

    // 0x1412e0da7: shr rcx, 0x3c
    rcx = t97;

    // 0x1412e0dab: mov r10, rdx
    r10 = v5381;

    // 0x1412e0dae: shr r10, 0x20
    r10 = t98;

    // 0x1412e0db2: shr r10, cl
    r10 = t99;

    // 0x1412e0db5: xor r10, rdx
    r10 = t100;

    // 0x1412e0db8: imul r10, rax
    r10 = t101;

    // 0x1412e0dbc: xor r10, r9
    r10 = t102;

    // 0x1412e0dc9: xor rax, r10
    rax = t103;

    // 0x1412e0dd6: mov r10, r11
    r10 = v5317;

    // 0x1412e0dd9: mov r14, r11
    r14 = v5317;

    // 0x1412e0ddc: xor r10, rdx
    r10 = t104;

    // 0x1412e0ddf: imul r10, rdx
    r10 = t105;

    // 0x1412e0de3: mov rcx, r10
    rcx = v5450;

    // 0x1412e0de6: shr rcx, 0x3c
    rcx = t106;

    // 0x1412e0dea: mov r11, r10
    r11 = v5450;

    // 0x1412e0ded: shr r11, 0x20
    r11 = t107;

    // 0x1412e0df1: shr r11, cl
    r11 = t108;

    // 0x1412e0df4: xor r11, r10
    r11 = t109;

    // 0x1412e0df7: imul r11, rdx
    r11 = t110;

    // 0x1412e0dfb: xor r11, r9
    r11 = t111;

    // 0x1412e0e08: xor rcx, r11
    rcx = t112;

    // 0x1412e0e0b: imul rdi, r15
    rdi = v5103;

    // 0x1412e0e16: xor rsi, r9
    rsi = t113;

    // 0x1412e0e2a: add r10, rsi
    r10 = t114;

    // 0x1412e0e30: or rcx, rax
    rcx = t115;

    // 0x1412e0e33: sete r11b
    r11 = t116;

    // 0x1412e0e41: mov rdx, r14
    rdx = v5441;

    // 0x1412e0e44: xor rdx, rax
    rdx = t117;

    // 0x1412e0e47: imul rdx, rax
    rdx = t118;

    // 0x1412e0e4b: mov rcx, rdx
    rcx = v5576;

    // 0x1412e0e4e: shr rcx, 0x3c
    rcx = t119;

    // 0x1412e0e52: mov r14, rdx
    r14 = v5576;

    // 0x1412e0e55: shr r14, 0x20
    r14 = t120;

    // 0x1412e0e59: shr r14, cl
    r14 = t121;

    // 0x1412e0e5c: xor r14, rdx
    r14 = t122;

    // 0x1412e0e5f: imul r14, rax
    r14 = t123;

    // 0x1412e0e63: xor r14, r9
    r14 = t124;

    // 0x1412e0e7d: mov r14, qword ptr [rax + rbx]
    r14 = v4107;

    // 0x1412e0e86: sete al
    rax = t125;

    // 0x1412e0e89: and eax, r11d
    rax = t126;

    // 0x1412e0e8c: mov rsi, rax
    rsi = v5642;

    // 0x1412e0ea0: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3056;

    // 0x1412e0ea4: xor rdx, rax
    rdx = t127;

    // 0x1412e0ea7: imul rdx, rax
    rdx = t128;

    // 0x1412e0eab: mov rcx, rdx
    rcx = v5673;

    // 0x1412e0eae: shr rcx, 0x3c
    rcx = t129;

    // 0x1412e0eb2: mov r8, rdx
    r8 = v5673;

    // 0x1412e0eb5: shr r8, 0x20
    r8 = t130;

    // 0x1412e0eb9: shr r8, cl
    r8 = t131;

    // 0x1412e0ebc: xor r8, rdx
    r8 = t132;

    // 0x1412e0ebf: imul r8, rax
    r8 = t133;

    // 0x1412e0ec3: xor r8, qword ptr [rbp - 0x38]
    r8 = t134;

    // 0x1412e0ece: imul r10, rsi
    r10 = t135;

    // 0x1412e0ed2: mov rax, r8
    rax = v5713;

    // 0x1412e0ed5: sub rax, r10
    rax = t136;

    // 0x1412e0ee2: add r15, rax
    r15 = t137;

    // 0x1412e0ee5: imul r15, qword ptr [rbp - 0x10]
    r15 = t138;

    // 0x1412e0ef4: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4727;

    // 0x1412e0eff: mov rcx, rdx
    rcx = v5770;

    // 0x1412e0f06: mov rsi, rdx
    rsi = v5770;

    // 0x1412e0f10: add r15, r10
    r15 = t139;

    // 0x1412e0f1d: mov rdx, rsi
    rdx = v5818;

    // 0x1412e0f27: mov rax, r13
    rax = v4642;

    // 0x1412e0f2a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5015;

    // 0x1412e0f34: mov r13, qword ptr [rbp - 0x20]
    r13 = v4359;

    // 0x1412e0f38: and r13b, al
    r13 = t140;

    // 0x1412e0f4a: sub rdi, r15
    rdi = t141;

    // 0x1412e0f54: imul rdi, rax
    rdi = v5880;

    // 0x1412e0f58: sub rdx, r15
    rdx = t142;

    // 0x1412e0f5b: sub rdx, rdi
    rdx = t143;

    // 0x1412e0f68: mov r10, r14
    r10 = v5635;

    // 0x1412e0f72: mov rcx, r10
    rcx = v5932;

    // 0x1412e0f79: mov r8, r10
    r8 = v5932;

    // 0x1412e0f8d: add r12, rdx
    r12 = t144;

    // 0x1412e0fa1: mov r9, r14
    r9 = v5635;

    // 0x1412e0fab: mov rcx, r9
    rcx = v5993;

    // 0x1412e0fb2: mov r10, r9
    r10 = v5993;

    // 0x1412e0fdd: mov r11, r14
    r11 = v5635;

    // 0x1412e0fee: mov rcx, r11
    rcx = v6071;

    // 0x1412e0ff5: mov rdx, r11
    rdx = v6071;

    // 0x1412e1013: mov r11, r14
    r11 = v5635;

    // 0x1412e101d: mov rcx, r11
    rcx = v6129;

    // 0x1412e1024: mov rbx, r11
    rbx = v6129;

    // 0x1412e1061: movzx eax, r13b
    rax = t145;

    // 0x1412e1065: and eax, ebx
    rax = t146;

    // 0x1412e106b: lea r14, [rdi + r12]
    r14 = v5901;

    // 0x1412e106f: lea rdx, [r14 + r15]
    rdx = t147;

    // 0x1412e107d: sub r9, rdx
    r9 = t148;

    // 0x1412e1080: imul r9, rax
    r9 = t149;

    // 0x1412e1084: add rdx, r9
    rdx = t150;

    // 0x1412e1091: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2906;

    // 0x1412e1095: mov r11, rsi
    r11 = v6272;

    // 0x1412e1098: xor r11, r10
    r11 = t151;

    // 0x1412e109b: imul r11, r10
    r11 = t152;

    // 0x1412e109f: mov rcx, r11
    rcx = v6283;

    // 0x1412e10a2: shr rcx, 0x3c
    rcx = t153;

    // 0x1412e10a6: mov rbx, r11
    rbx = v6283;

    // 0x1412e10a9: shr rbx, 0x20
    rbx = t154;

    // 0x1412e10ad: shr rbx, cl
    rbx = t155;

    // 0x1412e10ba: sub r8, rdx
    r8 = t156;

    // 0x1412e10bd: xor rbx, r11
    rbx = t157;

    // 0x1412e10c0: imul rbx, r10
    rbx = t158;

    // 0x1412e10ce: mov r11, rsi
    r11 = v6272;

    // 0x1412e10d1: xor r11, rdx
    r11 = t159;

    // 0x1412e10d4: imul r11, rdx
    r11 = t160;

    // 0x1412e10d8: mov rcx, r11
    rcx = v6344;

    // 0x1412e10db: shr rcx, 0x3c
    rcx = t161;

    // 0x1412e10df: mov r10, r11
    r10 = v6344;

    // 0x1412e10e2: shr r10, 0x20
    r10 = t162;

    // 0x1412e10e6: shr r10, cl
    r10 = t163;

    // 0x1412e10e9: xor r10, r11
    r10 = t164;

    // 0x1412e10ec: imul r10, rdx
    r10 = t165;

    // 0x1412e10f0: xor rbx, r10
    rbx = t166;

    // 0x1412e10fd: xor r11, rbx
    r11 = t167;

    // 0x1412e110a: mov r13, rsi
    r13 = v6272;

    // 0x1412e110d: xor r13, rbx
    r13 = t168;

    // 0x1412e1110: imul r13, rbx
    r13 = t169;

    // 0x1412e1114: mov rcx, r13
    rcx = v6411;

    // 0x1412e1117: shr rcx, 0x3c
    rcx = t170;

    // 0x1412e111b: mov rdx, r13
    rdx = v6411;

    // 0x1412e111e: shr rdx, 0x20
    rdx = t171;

    // 0x1412e1122: shr rdx, cl
    rdx = t172;

    // 0x1412e1125: xor rdx, r13
    rdx = t173;

    // 0x1412e1128: imul rdx, rbx
    rdx = t174;

    // 0x1412e112c: xor rdx, r10
    rdx = t175;

    // 0x1412e1139: mov rax, rsi
    rax = v6272;

    // 0x1412e113c: xor rax, rbx
    rax = t176;

    // 0x1412e113f: imul rax, rbx
    rax = t177;

    // 0x1412e1143: mov rcx, rax
    rcx = v6469;

    // 0x1412e1146: shr rcx, 0x3c
    rcx = t178;

    // 0x1412e114a: mov r13, rax
    r13 = v6469;

    // 0x1412e114d: shr r13, 0x20
    r13 = t179;

    // 0x1412e1151: shr r13, cl
    r13 = t180;

    // 0x1412e115e: xor rcx, rdx
    rcx = t181;

    // 0x1412e1161: or rcx, r11
    rcx = t182;

    // 0x1412e1164: xor r13, rax
    r13 = t183;

    // 0x1412e1167: imul r13, rbx
    r13 = t184;

    // 0x1412e116b: xor r13, r10
    r13 = t185;

    // 0x1412e1178: xor rax, r13
    rax = t186;

    // 0x1412e117b: mov r11, qword ptr [rbp - 0x18]
    r11 = v3743;

    // 0x1412e1182: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2846;

    // 0x1412e118f: imul r8, rdx
    r8 = v6314;

    // 0x1412e1193: or rax, rcx
    rax = t187;

    // 0x1412e119b: sete al
    rax = t188;

    // 0x1412e119e: and eax, r11d
    rax = t189;

    // 0x1412e11a1: mov r13, rax
    r13 = v6583;

    // 0x1412e11ae: xor rsi, rax
    rsi = t190;

    // 0x1412e11b1: imul rsi, rax
    rsi = t191;

    // 0x1412e11b5: mov rcx, rsi
    rcx = v6601;

    // 0x1412e11b8: shr rcx, 0x3c
    rcx = t192;

    // 0x1412e11bc: mov r11, rsi
    r11 = v6601;

    // 0x1412e11bf: shr r11, 0x20
    r11 = t193;

    // 0x1412e11c3: shr r11, cl
    r11 = t194;

    // 0x1412e11c6: xor r11, rsi
    r11 = t195;

    // 0x1412e11c9: imul r11, rax
    r11 = t196;

    // 0x1412e11cd: xor r11, r10
    r11 = t197;

    // 0x1412e11d7: mov rax, r11
    rax = v6641;

    // 0x1412e11da: sub rax, r15
    rax = t198;

    // 0x1412e11dd: sub rax, rdi
    rax = t199;

    // 0x1412e11e0: sub rax, r12
    rax = v6669;

    // 0x1412e11e3: sub rax, r9
    rax = t200;

    // 0x1412e11e6: sub rax, r8
    rax = t201;

    // 0x1412e11f3: add rdx, rax
    rdx = t202;

    // 0x1412e11f6: add r15, qword ptr [rbp - 0xf8]
    r15 = t203;

    // 0x1412e11fd: add r15, r14
    r15 = t204;

    // 0x1412e1200: add r15, r9
    r15 = t205;

    // 0x1412e1203: add r15, r8
    r15 = t206;

    // 0x1412e1210: add rax, r15
    rax = t207;

    // 0x1412e1213: mov rsi, rax
    rsi = v6745;

    // 0x1412e121e: mov rax, qword ptr [rbp - 0x78]
    rax = v4727;

    // 0x1412e1225: imul rdx, r13
    rdx = t208;

    // 0x1412e1229: mov rbx, r13
    rbx = v6590;

    // 0x1412e122c: add rsi, rdx
    rsi = t209;

    // 0x1412e123d: mov r10, qword ptr [rbp - 0xd0]
    r10 = v5635;

    // 0x1412e1257: mov rdx, rsi
    rdx = v6827;

    // 0x1412e125d: mov r13, qword ptr [rbp - 0x88]
    r13 = v2805;

    // 0x1412e1264: mov rcx, r13
    rcx = v6845;

    // 0x1412e1267: sub rcx, rax
    rcx = t210;

    // 0x1412e126a: mov r8, qword ptr [rbp - 0x10]
    r8 = v4305;

    // 0x1412e126e: or r8, qword ptr [rbp - 0xd8]
    r8 = t211;

    // 0x1412e1279: mov rdi, rcx
    rdi = v6849;

    // 0x1412e127c: imul rdi, r8
    rdi = t212;

    // 0x1412e1280: add rax, rdi
    rax = t213;

    // 0x1412e128d: mov r9, r10
    r9 = v6808;

    // 0x1412e1296: mov r11, r10
    r11 = v6808;

    // 0x1412e12b8: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5119;

    // 0x1412e12bf: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5245;

    // 0x1412e12c6: mov r9, qword ptr [rbp - 0x98]
    r9 = v5506;

    // 0x1412e12ea: mov rdx, r11
    rdx = v7003;

    // 0x1412e12ed: sub rdx, rax
    rdx = t214;

    // 0x1412e12f0: mov r12, qword ptr [rbp - 0x38]
    r12 = v5888;

    // 0x1412e12f4: imul rdx, r12
    rdx = v7023;

    // 0x1412e12f8: add rdi, rdx
    rdi = t215;

    // 0x1412e12fb: sub rcx, rdi
    rcx = t216;

    // 0x1412e12fe: mov r15, qword ptr [rbp - 0x50]
    r15 = v6226;

    // 0x1412e1302: mov rsi, r15
    rsi = v7053;

    // 0x1412e1305: mov r14, qword ptr [rbp - 0x28]
    r14 = v5842;

    // 0x1412e1309: or rsi, r14
    rsi = v7055;

    // 0x1412e1313: imul rsi, rcx
    rsi = t217;

    // 0x1412e1317: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3017;

    // 0x1412e131e: sub rdi, rax
    rdi = t218;

    // 0x1412e1321: sub rdi, rsi
    rdi = t219;

    // 0x1412e1324: sub rdi, rdx
    rdi = t220;

    // 0x1412e1327: add rdx, rax
    rdx = t221;

    // 0x1412e132a: sub rcx, rsi
    rcx = t222;

    // 0x1412e132d: add rdx, rsi
    rdx = t223;

    // 0x1412e1330: mov r11, qword ptr [rbp - 0x20]
    r11 = v6554;

    // 0x1412e1334: imul rdi, r11
    rdi = v7099;

    // 0x1412e1338: sub rcx, rdi
    rcx = t224;

    // 0x1412e133b: add rdx, rdi
    rdx = t225;

    // 0x1412e133e: mov r10, rbx
    r10 = v6785;

    // 0x1412e1348: imul rcx, rbx
    rcx = t226;

    // 0x1412e134c: add rdx, rcx
    rdx = t227;

    // 0x1412e1359: mov r9, r13
    r9 = v6845;

    // 0x1412e135c: mov rax, r13
    rax = v6845;

    // 0x1412e135f: and rax, rdi
    rax = t228;

    // 0x1412e1362: add rax, rax
    rax = t229;

    // 0x1412e1365: lea rsi, [rdi + r13]
    rsi = t230;

    // 0x1412e1369: mov r8, rsi
    r8 = v7199;

    // 0x1412e136c: sub rsi, rax
    rsi = t231;

    // 0x1412e1379: and r8, rax
    r8 = t232;

    // 0x1412e137c: mov rcx, r13
    rcx = v6845;

    // 0x1412e137f: shr rcx, 0x25
    rcx = t233;

    // 0x1412e1383: shr r9, 0x24
    r9 = t234;

    // 0x1412e1387: and r9d, 0x49799be
    r9 = t235;

    // 0x1412e138e: and rsi, rax
    rsi = t236;

    // 0x1412e1396: seta bl
    rbx = t237;

    // 0x1412e1399: or ebx, r9d
    rbx = t238;

    // 0x1412e139f: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2673;

    // 0x1412e13a6: mov r8, qword ptr [rbp - 0x58]
    r8 = v6787;

    // 0x1412e13b1: adc ecx, 0
    rcx = t239;

    // 0x1412e13b4: sub ecx, ebx
    rcx = t240;

    // 0x1412e13b6: add ecx, 0x64bccdf
    rcx = t241;

    // 0x1412e13bc: shl rcx, 0x25
    rcx = t242;

    // 0x1412e13c0: or rcx, rsi
    rcx = t243;

    // 0x1412e13c3: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2818;

    // 0x1412e13ca: sub rsi, rcx
    rsi = t244;

    // 0x1412e13cd: mov rdx, r12
    rdx = v7031;

    // 0x1412e13d3: or r15, r10
    r15 = t245;

    // 0x1412e13dd: or rdx, r15
    rdx = t246;

    // 0x1412e13e0: mov r11, qword ptr [rbp - 0x18]
    r11 = v6859;

    // 0x1412e13e4: or r11, r14
    r11 = v7395;

    // 0x1412e13e7: or r11, rdx
    r11 = t247;

    // 0x1412e13ea: imul rsi, r11
    rsi = t248;

    // 0x1412e13ee: add rsi, rcx
    rsi = t249;

    // 0x1412e13f5: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2906;

    // 0x1412e13f9: sub rsi, rcx
    rsi = t250;

    // 0x1412e13fc: imul rsi, r11
    rsi = t251;

    // 0x1412e1400: add rsi, rcx
    rsi = t252;

    // 0x1412e1407: mov r12, rdi
    r12 = v7284;

    // 0x1412e1414: mov r13, qword ptr [rbp - 0x30]
    r13 = v2846;

    // 0x1412e141b: mov rdi, qword ptr [rbp - 0x148]
    rdi = v2939;

    // 0x1412e1422: sub rdi, rcx
    rdi = t253;

    // 0x1412e142f: add rsi, rdi
    rsi = t254;

    // 0x1412e143f: imul rsi, r11
    rsi = t255;

    // 0x1412e144a: add r8, rsi
    r8 = t256;

    // 0x1412e1457: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3056;

    // 0x1412e145b: mov rsi, rbx
    rsi = v7535;

    // 0x1412e145e: xor rsi, rdi
    rsi = t257;

    // 0x1412e1461: imul rsi, rdi
    rsi = t258;

    // 0x1412e1465: mov rcx, rsi
    rcx = v7546;

    // 0x1412e1468: shr rcx, 0x3c
    rcx = t259;

    // 0x1412e146c: mov r9, rsi
    r9 = v7546;

    // 0x1412e146f: shr r9, 0x20
    r9 = t260;

    // 0x1412e1473: shr r9, cl
    r9 = t261;

    // 0x1412e1476: xor r9, rsi
    r9 = t262;

    // 0x1412e1483: xor rbx, r10
    rbx = t263;

    // 0x1412e1486: imul rbx, r10
    rbx = t264;

    // 0x1412e148a: mov rcx, rbx
    rcx = v7591;

    // 0x1412e148d: shr rcx, 0x3c
    rcx = t265;

    // 0x1412e1491: mov rsi, rbx
    rsi = v7591;

    // 0x1412e1494: shr rsi, 0x20
    rsi = t266;

    // 0x1412e1498: shr rsi, cl
    rsi = t267;

    // 0x1412e149b: imul r9, rdi
    r9 = t268;

    // 0x1412e149f: xor rsi, rbx
    rsi = t269;

    // 0x1412e14a2: imul rsi, r10
    rsi = t270;

    // 0x1412e14a6: xor rsi, r9
    rsi = t271;

    // 0x1412e14b3: xor rcx, rsi
    rcx = t272;

    // 0x1412e14c0: add r9, rcx
    r9 = t273;

    // 0x1412e14c3: mov r15, qword ptr [rbp - 0x40]
    r15 = v2844;

    // 0x1412e14c7: mov rcx, r15
    rcx = v7661;

    // 0x1412e14cd: mov r10, r9
    r10 = v7653;

    // 0x1412e14d0: and r10, rax
    r10 = t274;

    // 0x1412e14d3: lea rbx, [r9 + r15]
    rbx = t275;

    // 0x1412e14d7: and rbx, rax
    rbx = t276;

    // 0x1412e14da: mov rdi, r15
    rdi = v7661;

    // 0x1412e14e1: shr r9, 0x25
    r9 = t277;

    // 0x1412e14e8: adc r9d, edi
    r9 = t278;

    // 0x1412e14f3: shl r9, 0x25
    r9 = t279;

    // 0x1412e14f7: or r9, rbx
    r9 = t280;

    // 0x1412e14fa: mov r8, qword ptr [rbp - 0x140]
    r8 = v4054;

    // 0x1412e1501: or r8, qword ptr [rbp - 0x138]
    r8 = t281;

    // 0x1412e1508: mov r10, qword ptr [rbp - 0x130]
    r10 = v4280;

    // 0x1412e150f: or r10, r8
    r10 = t282;

    // 0x1412e1512: or r10, r14
    r10 = v7759;

    // 0x1412e1515: or r10, rdx
    r10 = t283;

    // 0x1412e1522: imul rdx, r9
    rdx = t284;

    // 0x1412e1530: imul r8, r9
    r8 = t285;

    // 0x1412e1534: add r8, r15
    r8 = t286;

    // 0x1412e1537: imul r8, r10
    r8 = t287;

    // 0x1412e153b: add r8, rdx
    r8 = t288;

    // 0x1412e1546: mov r14, r12
    r14 = v7467;

    // 0x1412e1549: mov r10, qword ptr [rbp - 0x78]
    r10 = v4727;

    // 0x1412e154d: mov rdx, r10
    rdx = v7825;

    // 0x1412e1563: mov r12, r10
    r12 = v7825;

    // 0x1412e1576: mov rdx, r12
    rdx = v7849;

    // 0x1412e158c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2965;

    // 0x1412e1590: sub rdx, r10
    rdx = t289;

    // 0x1412e1593: imul rdx, r11
    rdx = t290;

    // 0x1412e1597: add rdx, r10
    rdx = t291;

    // 0x1412e15ab: xor rdx, rsi
    rdx = t292;

    // 0x1412e15b8: add rsi, rdx
    rsi = t293;

    // 0x1412e15bb: add r15, rsi
    r15 = t294;

    // 0x1412e15be: and r15, rax
    r15 = t295;

    // 0x1412e15c1: mov rax, qword ptr [rbp - 0xf0]
    rax = v2978;

    // 0x1412e15c8: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3954;

    // 0x1412e15cf: lea r12, [rdx + rax]
    r12 = v7999;

    // 0x1412e15d3: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v5642;

    // 0x1412e15da: mov r10, rbx
    r10 = v8003;

    // 0x1412e15dd: imul r10, r12
    r10 = t296;

    // 0x1412e15e1: shr rsi, 0x25
    rsi = t297;

    // 0x1412e15e8: adc esi, edi
    rsi = t298;

    // 0x1412e15ea: shl rsi, 0x25
    rsi = t299;

    // 0x1412e15ee: or rsi, r15
    rsi = t300;

    // 0x1412e15fb: imul rax, rsi
    rax = t301;

    // 0x1412e15ff: mov rcx, rdx
    rcx = v7999;

    // 0x1412e1602: sub rcx, r10
    rcx = t302;

    // 0x1412e1605: add rcx, rax
    rcx = t303;

    // 0x1412e1619: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4305;

    // 0x1412e161d: imul rcx, rsi
    rcx = t304;

    // 0x1412e1628: sub rax, r10
    rax = t305;

    // 0x1412e162b: sub rax, rcx
    rax = t306;

    // 0x1412e1638: add rcx, rax
    rcx = t307;

    // 0x1412e1659: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5521;

    // 0x1412e1660: mov rax, qword ptr [rbp - 0x120]
    rax = v5713;

    // 0x1412e1667: sub rax, rcx
    rax = t308;

    // 0x1412e1674: add r15, rax
    r15 = t309;

    // 0x1412e1677: imul r15, rsi
    r15 = t310;

    // 0x1412e167b: add r15, rcx
    r15 = t311;

    // 0x1412e167e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5818;

    // 0x1412e1685: sub rcx, r15
    rcx = t312;

    // 0x1412e1692: add rdx, rcx
    rdx = t313;

    // 0x1412e1695: mov r11, rdx
    r11 = v8209;

    // 0x1412e16a2: imul rdx, rbx
    rdx = t314;

    // 0x1412e16b0: add r9, rdx
    r9 = t315;

    // 0x1412e16b3: imul r9, rsi
    r9 = t316;

    // 0x1412e16bb: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3030;

    // 0x1412e16c2: xor r14, rcx
    r14 = t317;

    // 0x1412e16c5: mov rax, qword ptr [rbp - 0x88]
    rax = v2805;

    // 0x1412e16cc: sub rcx, rax
    rcx = t318;

    // 0x1412e16d6: mov r8, qword ptr [rbp - 0x18]
    r8 = v6859;

    // 0x1412e16da: imul r8, rcx
    r8 = t319;

    // 0x1412e16de: add rax, r8
    rax = t320;

    // 0x1412e16f2: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v7003;

    // 0x1412e16fd: sub rsi, rax
    rsi = t321;

    // 0x1412e1700: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5888;

    // 0x1412e1704: imul rsi, rdi
    rsi = v8313;

    // 0x1412e1708: sub rcx, rax
    rcx = t322;

    // 0x1412e170b: sub rcx, rsi
    rcx = t323;

    // 0x1412e170e: mov r13, qword ptr [rbp - 0x28]
    r13 = v5842;

    // 0x1412e171e: mov r11, rbx
    r11 = v8003;

    // 0x1412e172b: imul r11, rbx
    r11 = t324;

    // 0x1412e172f: sub rdx, r9
    rdx = t325;

    // 0x1412e173c: add r9, rdx
    r9 = t326;

    // 0x1412e173f: imul r9, rdi
    r9 = v8382;

    // 0x1412e1747: sub rdx, r9
    rdx = t327;

    // 0x1412e174a: add rbx, rdx
    rbx = t328;

    // 0x1412e1755: or r13, rdi
    r13 = v8321;

    // 0x1412e1758: mov r9, qword ptr [rbp - 0x40]
    r9 = v8125;

    // 0x1412e175c: imul r9, r13
    r9 = v8443;

    // 0x1412e1760: mov rax, qword ptr [rbp - 0xb0]
    rax = v7370;

    // 0x1412e1767: or rax, qword ptr [rbp - 0x20]
    rax = t329;

    // 0x1412e176b: sub r12, r10
    r12 = t330;

    // 0x1412e176e: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v8092;

    // 0x1412e1775: sub r12, rdi
    r12 = t331;

    // 0x1412e1778: sub r12, r9
    r12 = t332;

    // 0x1412e177b: imul r12, rax
    r12 = t333;

    // 0x1412e177f: add r10, qword ptr [rbp - 0xe8]
    r10 = t334;

    // 0x1412e1786: add r10, rdi
    r10 = t335;

    // 0x1412e1789: add r10, r9
    r10 = t336;

    // 0x1412e178c: add r10, r12
    r10 = t337;

    // 0x1412e178f: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2673;

    // 0x1412e17a7: mov rax, qword ptr [rbp - 0x30]
    rax = v2846;

    // 0x1412e17c5: mov rax, qword ptr [rbp - 0x150]
    rax = v2991;

    // 0x1412e17cc: sub rax, r14
    rax = t338;

    // 0x1412e17d7: mov rbx, qword ptr [rbp - 0x108]
    rbx = v6785;

    // 0x1412e17de: or r13, rbx
    r13 = v8583;

    // 0x1412e17e1: imul r13, rax
    r13 = t339;

    // 0x1412e17e5: add r13, r14
    r13 = t340;

    // 0x1412e17ef: mov rax, qword ptr [rbp - 0x158]
    rax = v3004;

    // 0x1412e17f6: sub rax, r10
    rax = t341;

    // 0x1412e1803: add r13, rax
    r13 = t342;

    // 0x1412e1813: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7404;

    // 0x1412e181a: imul r13, rdi
    r13 = t343;

    // 0x1412e181e: add rax, r13
    rax = t344;

    // 0x1412e1821: mov r13, r9
    r13 = v8520;

    // 0x1412e182b: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3017;

    // 0x1412e1832: sub r10, r12
    r10 = t345;

    // 0x1412e183f: add rax, r10
    rax = t346;

    // 0x1412e184f: imul rax, rdi
    rax = t347;

    // 0x1412e1853: mov r9, rdi
    r9 = v8645;

    // 0x1412e1856: add r10, rax
    r10 = t348;

    // 0x1412e1860: add r8, rsi
    r8 = t349;

    // 0x1412e1863: mov r10, qword ptr [rbp - 0x90]
    r10 = v8261;

    // 0x1412e186a: sub r10, r8
    r10 = t350;

    // 0x1412e1873: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8286;

    // 0x1412e187a: sub rax, rdi
    rax = t351;

    // 0x1412e187d: add rdi, rsi
    rdi = t352;

    // 0x1412e1880: sub rax, rsi
    rax = t353;

    // 0x1412e1883: add rdi, rcx
    rdi = v8757;

    // 0x1412e1886: sub r10, rcx
    r10 = v8737;

    // 0x1412e1889: sub rax, rcx
    rax = v8765;

    // 0x1412e188c: mov rcx, r10
    rcx = v8781;

    // 0x1412e188f: mov r8, qword ptr [rbp - 0x50]
    r8 = v6226;

    // 0x1412e1893: imul rcx, r8
    rcx = t354;

    // 0x1412e1897: add rdi, rcx
    rdi = t355;

    // 0x1412e189a: sub rax, rcx
    rax = t356;

    // 0x1412e189d: sub r10, rcx
    r10 = t357;

    // 0x1412e18a0: mov r12, qword ptr [rbp - 0x20]
    r12 = v6554;

    // 0x1412e18a4: imul rax, r12
    rax = v8813;

    // 0x1412e18a8: add rdi, rax
    rdi = t358;

    // 0x1412e18ab: sub r10, rax
    r10 = t359;

    // 0x1412e18ae: imul r10, rbx
    r10 = t360;

    // 0x1412e18b2: add r10, rdi
    r10 = t361;

    // 0x1412e18b5: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2673;

    // 0x1412e18c3: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3056;

    // 0x1412e18c7: mov rax, qword ptr [rbp - 0xe0]
    rax = v3043;

    // 0x1412e18ce: sub rax, rcx
    rax = t362;

    // 0x1412e18d1: imul rax, r9
    rax = t363;

    // 0x1412e18d5: add rax, rcx
    rax = t364;

    // 0x1412e18df: mov r10, rsi
    r10 = v8863;

    // 0x1412e18e2: mov rax, qword ptr [rbp - 0xd0]
    rax = v5635;

    // 0x1412e18e9: sub rcx, rax
    rcx = t365;

    // 0x1412e18ec: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6859;

    // 0x1412e18f0: imul rdi, rcx
    rdi = t366;

    // 0x1412e18f4: add rax, rdi
    rax = t367;

    // 0x1412e18f7: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4727;

    // 0x1412e18fb: sub rsi, rax
    rsi = t368;

    // 0x1412e18fe: imul rsi, qword ptr [rbp - 0x38]
    rsi = v8939;

    // 0x1412e1903: add rdi, rsi
    rdi = t369;

    // 0x1412e1906: sub rcx, rdi
    rcx = t370;

    // 0x1412e1909: sub r14, rax
    r14 = t371;

    // 0x1412e190c: add rax, rsi
    rax = t372;

    // 0x1412e190f: sub r14, rsi
    r14 = t373;

    // 0x1412e1912: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v7059;

    // 0x1412e1919: imul rsi, rcx
    rsi = t374;

    // 0x1412e191d: add rax, rsi
    rax = t375;

    // 0x1412e1920: sub r14, rsi
    r14 = t376;

    // 0x1412e1923: sub rcx, rsi
    rcx = t377;

    // 0x1412e1926: imul r14, r12
    r14 = v9005;

    // 0x1412e192a: add rax, r14
    rax = t378;

    // 0x1412e192d: sub rcx, r14
    rcx = t379;

    // 0x1412e1930: imul rcx, rbx
    rcx = t380;

    // 0x1412e1934: add rcx, rax
    rcx = t381;

    // 0x1412e193e: mov rsi, qword ptr [rbp - 0x110]
    rsi = v6641;

    // 0x1412e1945: sub rsi, r15
    rsi = t382;

    // 0x1412e1948: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8349;

    // 0x1412e194c: lea rax, [r15 + rcx]
    rax = v8189;

    // 0x1412e1950: sub rsi, rcx
    rsi = v9066;

    // 0x1412e195d: sub rcx, rax
    rcx = t383;

    // 0x1412e1960: mov rdi, r8
    rdi = v8799;

    // 0x1412e1963: imul rcx, r8
    rcx = t384;

    // 0x1412e1967: sub rsi, rcx
    rsi = t385;

    // 0x1412e196a: mov r8, rsi
    r8 = v9102;

    // 0x1412e1977: add rsi, r8
    rsi = t386;

    // 0x1412e197a: add rax, qword ptr [rbp - 0xf8]
    rax = t387;

    // 0x1412e1981: add rax, rcx
    rax = t388;

    // 0x1412e198e: add rcx, rax
    rcx = t389;

    // 0x1412e1991: imul rsi, rbx
    rsi = t390;

    // 0x1412e1995: add rcx, rsi
    rcx = t391;

    // 0x1412e199f: mov r8, qword ptr [rbp - 0x60]
    r8 = v8421;

    // 0x1412e19a3: sub rdx, r8
    rdx = v8405;

    // 0x1412e19b0: add rax, rdx
    rax = t392;

    // 0x1412e19b3: imul rax, rdi
    rax = t393;

    // 0x1412e19b7: sub rdx, rax
    rdx = t394;

    // 0x1412e19c4: add rcx, rdx
    rcx = t395;

    // 0x1412e19c7: imul rcx, r12
    rcx = v9205;

    // 0x1412e19cb: sub rdx, rcx
    rdx = t396;

    // 0x1412e19d8: add rsi, rdx
    rsi = t397;

    // 0x1412e19db: imul rsi, rbx
    rsi = t398;

    // 0x1412e19df: add r11, qword ptr [rbp - 0x48]
    r11 = t399;

    // 0x1412e19e3: add r11, qword ptr [rbp - 0x10]
    r11 = t400;

    // 0x1412e19e7: add r11, qword ptr [rbp - 0x70]
    r11 = t401;

    // 0x1412e19eb: add r11, r8
    r11 = v9255;

    // 0x1412e19ee: add r11, rax
    r11 = t402;

    // 0x1412e19f1: add r11, rcx
    r11 = t403;

    // 0x1412e19f4: add r11, rsi
    r11 = t404;

    // 0x1412e1a01: add rax, r11
    rax = t405;

    // 0x1412e1a04: add rax, qword ptr [rbp - 0x58]
    rax = t406;

    // 0x1412e1a08: mov r12, r10
    r12 = v8911;

    // 0x1412e1a12: pop rbp
    rbp = v2057;

    // 0x1404376ea: mov rsp, r12
    rsp = v9313;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7170;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7415;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7448;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7525;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7944;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8512;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8596;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8651;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8708;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8855;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8892;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9045;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000b682: mov rax, rcx
    rax = v9341;

    // 0x14000b685: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000b68f: mov r9, rdx
    r9 = v9397;

    // 0x14000b692: imul r9, r8
    r9 = t407;

    // 0x14000b696: mov r10, r9
    r10 = v9457;

    // 0x14000b699: shr r10, 0x20
    r10 = t408;

    // 0x14000b69d: mov rcx, r9
    rcx = v9457;

    // 0x14000b6a0: shr rcx, 0x3c
    rcx = t409;

    // 0x14000b6a4: shr r10, cl
    r10 = t410;

    // 0x14000b6a7: xor r10, r9
    r10 = t411;

    // 0x14000b6aa: imul r10, r8
    r10 = t412;

    // 0x14000b6ae: xor r10, rdx
    r10 = t413;

    // 0x14000b6b1: mov bl, byte ptr [rax + 8]
    rbx = t414;

    // 0x14000b6b4: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000b6c7: imul rax, r10
    rax = t415;

    // 0x14000b6d5: xor rcx, rdx
    rcx = t416;

    // 0x14000b6d8: xor rcx, rax
    rcx = t417;

    // 0x14000b6e5: imul rax, r10
    rax = t418;

    // 0x14000b6f0: sub rdx, rax
    rdx = t419;

    // 0x14000b6f3: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t420;
    *(uint8_t*)0x7fff001fee4e = t421;
    *(uint8_t*)0x7fff001fee4d = t422;
    *(uint8_t*)0x7fff001fee4c = t423;
    *(uint8_t*)0x7fff001fee4b = t424;
    *(uint8_t*)0x7fff001fee4a = t425;
    *(uint8_t*)0x7fff001fee49 = t426;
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
    *(uint8_t*)0x7fff001fee77 = t427;
    *(uint8_t*)0x7fff001fee76 = t428;
    *(uint8_t*)0x7fff001fee75 = t429;
    *(uint8_t*)0x7fff001fee74 = t430;
    *(uint8_t*)0x7fff001fee73 = t431;
    *(uint8_t*)0x7fff001fee72 = t432;
    *(uint8_t*)0x7fff001fee71 = t433;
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
    *(uint8_t*)0x7fff001fee97 = t434;
    *(uint8_t*)0x7fff001fee96 = t435;
    *(uint8_t*)0x7fff001fee95 = t436;
    *(uint8_t*)0x7fff001fee94 = t437;
    *(uint8_t*)0x7fff001fee93 = t438;
    *(uint8_t*)0x7fff001fee92 = t439;
    *(uint8_t*)0x7fff001fee91 = t440;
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
    *(uint8_t*)0x7fff001feecf = t441;
    *(uint8_t*)0x7fff001feece = t442;
    *(uint8_t*)0x7fff001feecd = t443;
    *(uint8_t*)0x7fff001feecc = t444;
    *(uint8_t*)0x7fff001feecb = t445;
    *(uint8_t*)0x7fff001feeca = t446;
    *(uint8_t*)0x7fff001feec9 = t447;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t448;
    *(uint8_t*)0x7fff001fee26 = t449;
    *(uint8_t*)0x7fff001fee25 = t450;
    *(uint8_t*)0x7fff001fee24 = t451;
    *(uint8_t*)0x7fff001fee23 = t452;
    *(uint8_t*)0x7fff001fee22 = t453;
    *(uint8_t*)0x7fff001fee21 = t454;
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
    *(uint8_t*)0x7fff001fef2f = t455;
    *(uint8_t*)0x7fff001fef2e = t456;
    *(uint8_t*)0x7fff001fef2d = t457;
    *(uint8_t*)0x7fff001fef2c = t458;
    *(uint8_t*)0x7fff001fef2b = t459;
    *(uint8_t*)0x7fff001fef2a = t460;
    *(uint8_t*)0x7fff001fef29 = t461;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t462;
    *(uint8_t*)0x7fff001fef3e = t463;
    *(uint8_t*)0x7fff001fef3d = t464;
    *(uint8_t*)0x7fff001fef3c = t465;
    *(uint8_t*)0x7fff001fef3b = t466;
    *(uint8_t*)0x7fff001fef3a = t467;
    *(uint8_t*)0x7fff001fef39 = t468;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t469;
    *(uint8_t*)0x7fff001fef46 = t470;
    *(uint8_t*)0x7fff001fef45 = t471;
    *(uint8_t*)0x7fff001fef44 = t472;
    *(uint8_t*)0x7fff001fef43 = t473;
    *(uint8_t*)0x7fff001fef42 = t474;
    *(uint8_t*)0x7fff001fef41 = t475;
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
    *(uint8_t*)0x7fff001fef67 = t476;
    *(uint8_t*)0x7fff001fef66 = t477;
    *(uint8_t*)0x7fff001fef65 = t478;
    *(uint8_t*)0x7fff001fef64 = t479;
    *(uint8_t*)0x7fff001fef63 = t480;
    *(uint8_t*)0x7fff001fef62 = t481;
    *(uint8_t*)0x7fff001fef61 = t482;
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
    *(uint8_t*)0x7fff001fef97 = t483;
    *(uint8_t*)0x7fff001fef96 = t484;
    *(uint8_t*)0x7fff001fef95 = t485;
    *(uint8_t*)0x7fff001fef94 = t486;
    *(uint8_t*)0x7fff001fef93 = t487;
    *(uint8_t*)0x7fff001fef92 = t488;
    *(uint8_t*)0x7fff001fef91 = t489;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t490;
    *(uint8_t*)0x7fff001fef9e = t491;
    *(uint8_t*)0x7fff001fef9d = t492;
    *(uint8_t*)0x7fff001fef9c = t493;
    *(uint8_t*)0x7fff001fef9b = t494;
    *(uint8_t*)0x7fff001fef9a = t495;
    *(uint8_t*)0x7fff001fef99 = t496;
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
    *(uint8_t*)0x7fff001fefb7 = t497;
    *(uint8_t*)0x7fff001fefb6 = t498;
    *(uint8_t*)0x7fff001fefb5 = t499;
    *(uint8_t*)0x7fff001fefb4 = t500;
    *(uint8_t*)0x7fff001fefb3 = t501;
    *(uint8_t*)0x7fff001fefb2 = t502;
    *(uint8_t*)0x7fff001fefb1 = t503;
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

    // 0x1403c2332: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417446c1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417446d2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1412e04c4: push rbp
    *(uint8_t*)0x7fff001fee37 = t476;
    *(uint8_t*)0x7fff001fee36 = t477;
    *(uint8_t*)0x7fff001fee35 = t478;
    *(uint8_t*)0x7fff001fee34 = t479;
    *(uint8_t*)0x7fff001fee33 = t480;
    *(uint8_t*)0x7fff001fee32 = t481;
    *(uint8_t*)0x7fff001fee31 = t482;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1412e04d3: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xd8;
    *(uint8_t*)0x7fff001fed3e = 0x2b;
    *(uint8_t*)0x7fff001fed3d = 0x54;
    *(uint8_t*)0x7fff001fed3c = 0x1c;
    *(uint8_t*)0x7fff001fed3b = 0x25;
    *(uint8_t*)0x7fff001fed3a = 0x8d;
    *(uint8_t*)0x7fff001fed39 = 0x2f;
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x1412e04df: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t504;
    *(uint8_t*)0x7fff001fedae = t505;
    *(uint8_t*)0x7fff001fedad = t506;
    *(uint8_t*)0x7fff001fedac = t507;
    *(uint8_t*)0x7fff001fedab = t508;
    *(uint8_t*)0x7fff001fedaa = t509;
    *(uint8_t*)0x7fff001feda9 = t510;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x1412e04eb: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t511;
    *(uint8_t*)0x7fff001fed86 = t512;
    *(uint8_t*)0x7fff001fed85 = t513;
    *(uint8_t*)0x7fff001fed84 = t514;
    *(uint8_t*)0x7fff001fed83 = t515;
    *(uint8_t*)0x7fff001fed82 = t516;
    *(uint8_t*)0x7fff001fed81 = t517;
    *(uint64_t*)0x7fff001fed80 = v2818;

    // 0x1412e04f7: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2831;

    // 0x1412e0524: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4182bf13ad2af950;

    // 0x1412e054d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t518;
    *(uint8_t*)0x7fff001fedce = t519;
    *(uint8_t*)0x7fff001fedcd = t520;
    *(uint8_t*)0x7fff001fedcc = t521;
    *(uint8_t*)0x7fff001fedcb = t522;
    *(uint8_t*)0x7fff001fedca = t523;
    *(uint8_t*)0x7fff001fedc9 = t524;
    *(uint64_t*)0x7fff001fedc8 = v2906;

    // 0x1412e0563: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = t525;
    *(uint8_t*)0x7fff001fecee = t526;
    *(uint8_t*)0x7fff001feced = t527;
    *(uint8_t*)0x7fff001fecec = t528;
    *(uint8_t*)0x7fff001feceb = t529;
    *(uint8_t*)0x7fff001fecea = t530;
    *(uint8_t*)0x7fff001fece9 = t531;
    *(uint64_t*)0x7fff001fece8 = v2939;

    // 0x1412e0572: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v2952;

    // 0x1412e057e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t532;
    *(uint8_t*)0x7fff001fedd6 = t533;
    *(uint8_t*)0x7fff001fedd5 = t534;
    *(uint8_t*)0x7fff001fedd4 = t535;
    *(uint8_t*)0x7fff001fedd3 = t536;
    *(uint8_t*)0x7fff001fedd2 = t537;
    *(uint8_t*)0x7fff001fedd1 = t538;
    *(uint64_t*)0x7fff001fedd0 = v2965;

    // 0x1412e058a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2978;

    // 0x1412e0599: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = t539;
    *(uint8_t*)0x7fff001fece6 = t540;
    *(uint8_t*)0x7fff001fece5 = t541;
    *(uint8_t*)0x7fff001fece4 = t542;
    *(uint8_t*)0x7fff001fece3 = t543;
    *(uint8_t*)0x7fff001fece2 = t544;
    *(uint8_t*)0x7fff001fece1 = t545;
    *(uint64_t*)0x7fff001fece0 = v2991;

    // 0x1412e05a8: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t546;
    *(uint8_t*)0x7fff001fecde = t547;
    *(uint8_t*)0x7fff001fecdd = t548;
    *(uint8_t*)0x7fff001fecdc = t549;
    *(uint8_t*)0x7fff001fecdb = t550;
    *(uint8_t*)0x7fff001fecda = t551;
    *(uint8_t*)0x7fff001fecd9 = t552;
    *(uint64_t*)0x7fff001fecd8 = v3004;

    // 0x1412e05b7: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t553;
    *(uint8_t*)0x7fff001fed6e = t554;
    *(uint8_t*)0x7fff001fed6d = t555;
    *(uint8_t*)0x7fff001fed6c = t556;
    *(uint8_t*)0x7fff001fed6b = t557;
    *(uint8_t*)0x7fff001fed6a = t558;
    *(uint8_t*)0x7fff001fed69 = t559;
    *(uint64_t*)0x7fff001fed68 = v3017;

    // 0x1412e05c6: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t560;
    *(uint8_t*)0x7fff001feda6 = t561;
    *(uint8_t*)0x7fff001feda5 = t562;
    *(uint8_t*)0x7fff001feda4 = t563;
    *(uint8_t*)0x7fff001feda3 = t564;
    *(uint8_t*)0x7fff001feda2 = t565;
    *(uint8_t*)0x7fff001feda1 = t566;
    *(uint64_t*)0x7fff001feda0 = v3030;

    // 0x1412e05d5: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t567;
    *(uint8_t*)0x7fff001fed56 = t568;
    *(uint8_t*)0x7fff001fed55 = t569;
    *(uint8_t*)0x7fff001fed54 = t570;
    *(uint8_t*)0x7fff001fed53 = t571;
    *(uint8_t*)0x7fff001fed52 = t572;
    *(uint8_t*)0x7fff001fed51 = t573;
    *(uint64_t*)0x7fff001fed50 = v3043;

    // 0x1412e05e4: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t574;
    *(uint8_t*)0x7fff001fedb6 = t575;
    *(uint8_t*)0x7fff001fedb5 = t576;
    *(uint8_t*)0x7fff001fedb4 = t577;
    *(uint8_t*)0x7fff001fedb3 = t578;
    *(uint8_t*)0x7fff001fedb2 = t579;
    *(uint8_t*)0x7fff001fedb1 = t580;
    *(uint64_t*)0x7fff001fedb0 = v3056;

    // 0x1412e05f2: mov qword ptr [rax + rdi], r8
    *(uint8_t*)0x7fff001fecd7 = t546;
    *(uint8_t*)0x7fff001fecd6 = t547;
    *(uint8_t*)0x7fff001fecd5 = t548;
    *(uint8_t*)0x7fff001fecd4 = t549;
    *(uint8_t*)0x7fff001fecd3 = t550;
    *(uint8_t*)0x7fff001fecd2 = t551;
    *(uint8_t*)0x7fff001fecd1 = t552;
    *(uint64_t*)0x7fff001fecd0 = v3004;

    // 0x1412e062a: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0x7fff001fecd7 = t518;
    *(uint8_t*)0x7fff001fecd6 = t519;
    *(uint8_t*)0x7fff001fecd5 = t520;
    *(uint8_t*)0x7fff001fecd4 = t521;
    *(uint8_t*)0x7fff001fecd3 = t522;
    *(uint8_t*)0x7fff001fecd2 = t523;
    *(uint8_t*)0x7fff001fecd1 = t524;
    *(uint64_t*)0x7fff001fecd0 = v2906;

    // 0x1412e0662: mov qword ptr [rdi + rax], r11
    *(uint8_t*)0x7fff001fecd7 = t539;
    *(uint8_t*)0x7fff001fecd6 = t540;
    *(uint8_t*)0x7fff001fecd5 = t541;
    *(uint8_t*)0x7fff001fecd4 = t542;
    *(uint8_t*)0x7fff001fecd3 = t543;
    *(uint8_t*)0x7fff001fecd2 = t544;
    *(uint8_t*)0x7fff001fecd1 = t545;
    *(uint64_t*)0x7fff001fecd0 = v2991;

    // 0x1412e069e: mov qword ptr [rdi + rax], rcx
    *(uint64_t*)0x7fff001fecd0 = v3257;

    // 0x1412e06d6: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x7fff001fecd7 = t525;
    *(uint8_t*)0x7fff001fecd6 = t526;
    *(uint8_t*)0x7fff001fecd5 = t527;
    *(uint8_t*)0x7fff001fecd4 = t528;
    *(uint8_t*)0x7fff001fecd3 = t529;
    *(uint8_t*)0x7fff001fecd2 = t530;
    *(uint8_t*)0x7fff001fecd1 = t531;
    *(uint64_t*)0x7fff001fecd0 = v2939;

    // 0x1412e0711: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fecd7 = t567;
    *(uint8_t*)0x7fff001fecd6 = t568;
    *(uint8_t*)0x7fff001fecd5 = t569;
    *(uint8_t*)0x7fff001fecd4 = t570;
    *(uint8_t*)0x7fff001fecd3 = t571;
    *(uint8_t*)0x7fff001fecd2 = t572;
    *(uint8_t*)0x7fff001fecd1 = t573;
    *(uint64_t*)0x7fff001fecd0 = v3043;

    // 0x1412e0749: mov qword ptr [rcx + rax], rbx
    *(uint8_t*)0x7fff001fecd7 = t553;
    *(uint8_t*)0x7fff001fecd6 = t554;
    *(uint8_t*)0x7fff001fecd5 = t555;
    *(uint8_t*)0x7fff001fecd4 = t556;
    *(uint8_t*)0x7fff001fecd3 = t557;
    *(uint8_t*)0x7fff001fecd2 = t558;
    *(uint8_t*)0x7fff001fecd1 = t559;
    *(uint64_t*)0x7fff001fecd0 = v3017;

    // 0x1412e0774: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v2844;

    // 0x1412e0785: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001fecd7 = t560;
    *(uint8_t*)0x7fff001fecd6 = t561;
    *(uint8_t*)0x7fff001fecd5 = t562;
    *(uint8_t*)0x7fff001fecd4 = t563;
    *(uint8_t*)0x7fff001fecd3 = t564;
    *(uint8_t*)0x7fff001fecd2 = t565;
    *(uint8_t*)0x7fff001fecd1 = t566;
    *(uint64_t*)0x7fff001fecd0 = v3030;

    // 0x1412e0796: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0xe2;
    *(uint8_t*)0x7fff001fee06 = 0x36;
    *(uint8_t*)0x7fff001fee05 = 0xea;
    *(uint8_t*)0x7fff001fee04 = 0x8b;
    *(uint8_t*)0x7fff001fee03 = 0x99;
    *(uint8_t*)0x7fff001fee02 = 0x19;
    *(uint8_t*)0x7fff001fee01 = 0x30;
    *(uint64_t*)0x7fff001fee00 = v2846;

    // 0x1412e07aa: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3555;

    // 0x1412e07c9: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3587;

    // 0x1412e07f0: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3641;

    // 0x1412e0801: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3365;

    // 0x1412e0816: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x98;
    *(uint8_t*)0x7fff001fed4e = 0x27;
    *(uint8_t*)0x7fff001fed4d = 0x25;
    *(uint8_t*)0x7fff001fed4c = 0xc;
    *(uint8_t*)0x7fff001fed4b = 0x9d;
    *(uint8_t*)0x7fff001fed4a = 0x6f;
    *(uint8_t*)0x7fff001fed49 = 0x33;
    *(uint64_t*)0x7fff001fed48 = v3687;

    // 0x1412e082b: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x1cf422cceab11f47;

    // 0x1412e082e: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1412e083e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x1cf422cceab11f48;

    // 0x1412e084e: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3747;

    // 0x1412e087f: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3743;

    // 0x1412e08e9: mov qword ptr [rbp - 0xc0], r15
    *(uint64_t*)0x7fff001fed70 = v3954;

    // 0x1412e08f0: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x1412e094b: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4054;

    // 0x1412e097b: mov qword ptr [r9 + rsi], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x87;
    *(uint8_t*)0x7fff001fecd6 = 0xda;
    *(uint8_t*)0x7fff001fecd5 = 0x4d;
    *(uint8_t*)0x7fff001fecd4 = 0x6f;
    *(uint8_t*)0x7fff001fecd3 = 0xa7;
    *(uint8_t*)0x7fff001fecd2 = 0x5c;
    *(uint8_t*)0x7fff001fecd1 = 0xa8;
    *(uint64_t*)0x7fff001fecd0 = v4107;

    // 0x1412e0986: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t581;
    *(uint8_t*)0x7fff001fedfe = t582;
    *(uint8_t*)0x7fff001fedfd = t583;
    *(uint8_t*)0x7fff001fedfc = t584;
    *(uint8_t*)0x7fff001fedfb = t585;
    *(uint8_t*)0x7fff001fedfa = t586;
    *(uint8_t*)0x7fff001fedf9 = t587;
    *(uint64_t*)0x7fff001fedf8 = v3952;

    // 0x1412e099f: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4165;

    // 0x1412e09da: mov qword ptr [rcx + r10], r12
    *(uint8_t*)0x7fff001ff03f = t588;
    *(uint8_t*)0x7fff001ff03e = t589;
    *(uint8_t*)0x7fff001ff03d = t590;
    *(uint8_t*)0x7fff001ff03c = t591;
    *(uint8_t*)0x7fff001ff03b = t592;
    *(uint8_t*)0x7fff001ff03a = t593;
    *(uint8_t*)0x7fff001ff039 = t594;
    *(uint64_t*)0x7fff001ff038 = v3994;

    // 0x1412e09f4: cmp r9, rcx
    *(bytes<0>*)<sym> = t595;

    // 0x1412e09fa: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4280;

    // 0x1412e0a09: and ecx, eax
    *(bytes<0>*)<sym> = t596;

    // 0x1412e0a4b: shr r13d, 0x1f
    *(bytes<0>*)<sym> = t597;

    // 0x1412e0a4f: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t598;
    *(uint8_t*)0x7fff001fee16 = t599;
    *(uint8_t*)0x7fff001fee15 = t600;
    *(uint8_t*)0x7fff001fee14 = t601;
    *(uint8_t*)0x7fff001fee13 = t602;
    *(uint8_t*)0x7fff001fee12 = t603;
    *(uint8_t*)0x7fff001fee11 = t604;
    *(uint64_t*)0x7fff001fee10 = v4359;

    // 0x1412e0a72: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t605;
    *(uint8_t*)0x7fff001fee26 = t606;
    *(uint8_t*)0x7fff001fee25 = t607;
    *(uint8_t*)0x7fff001fee24 = t608;
    *(uint8_t*)0x7fff001fee23 = t609;
    *(uint8_t*)0x7fff001fee22 = t610;
    *(uint8_t*)0x7fff001fee21 = t611;
    *(uint64_t*)0x7fff001fee20 = v4305;

    // 0x1412e0bda: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x87;
    *(uint8_t*)0x7fff001fedbe = 0xda;
    *(uint8_t*)0x7fff001fedbd = 0x4d;
    *(uint8_t*)0x7fff001fedbc = 0x6f;
    *(uint8_t*)0x7fff001fedbb = 0xa7;
    *(uint8_t*)0x7fff001fedba = 0x5c;
    *(uint8_t*)0x7fff001fedb9 = 0xa8;
    *(uint64_t*)0x7fff001fedb8 = v4727;

    // 0x1412e0c5d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9f1882ec3e99dce7;

    // 0x1412e0c6a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5015;

    // 0x1412e0cb6: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t612;
    *(uint8_t*)0x7fff001fed8e = t613;
    *(uint8_t*)0x7fff001fed8d = t614;
    *(uint8_t*)0x7fff001fed8c = t615;
    *(uint8_t*)0x7fff001fed8b = t616;
    *(uint8_t*)0x7fff001fed8a = t617;
    *(uint8_t*)0x7fff001fed89 = t618;
    *(uint64_t*)0x7fff001fed88 = v5119;

    // 0x1412e0d2a: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v5245;

    // 0x1412e0e0f: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t619;
    *(uint8_t*)0x7fff001fed9e = t620;
    *(uint8_t*)0x7fff001fed9d = t621;
    *(uint8_t*)0x7fff001fed9c = t622;
    *(uint8_t*)0x7fff001fed9b = t623;
    *(uint8_t*)0x7fff001fed9a = t624;
    *(uint8_t*)0x7fff001fed99 = t625;
    *(uint64_t*)0x7fff001fed98 = v5506;

    // 0x1412e0e19: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t626;
    *(uint8_t*)0x7fff001fed0e = t627;
    *(uint8_t*)0x7fff001fed0d = t628;
    *(uint8_t*)0x7fff001fed0c = t629;
    *(uint8_t*)0x7fff001fed0b = t630;
    *(uint8_t*)0x7fff001fed0a = t631;
    *(uint8_t*)0x7fff001fed09 = t632;
    *(uint64_t*)0x7fff001fed08 = v5521;

    // 0x1412e0e70: cmp r14, rax
    *(bytes<0>*)<sym> = t633;

    // 0x1412e0e89: and eax, r11d
    *(bytes<0>*)<sym> = t634;

    // 0x1412e0e8f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t635;
    *(uint8_t*)0x7fff001fed5e = t636;
    *(uint8_t*)0x7fff001fed5d = t637;
    *(uint8_t*)0x7fff001fed5c = t638;
    *(uint8_t*)0x7fff001fed5b = t639;
    *(uint8_t*)0x7fff001fed5a = t640;
    *(uint8_t*)0x7fff001fed59 = t641;
    *(uint64_t*)0x7fff001fed58 = v5642;

    // 0x1412e0ec7: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t642;
    *(uint8_t*)0x7fff001fed16 = t643;
    *(uint8_t*)0x7fff001fed15 = t644;
    *(uint8_t*)0x7fff001fed14 = t645;
    *(uint8_t*)0x7fff001fed13 = t646;
    *(uint8_t*)0x7fff001fed12 = t647;
    *(uint8_t*)0x7fff001fed11 = t648;
    *(uint64_t*)0x7fff001fed10 = v5713;

    // 0x1412e0f20: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xe6;
    *(uint8_t*)0x7fff001fed1e = 0xd3;
    *(uint8_t*)0x7fff001fed1d = 0xa2;
    *(uint8_t*)0x7fff001fed1c = 0x58;
    *(uint8_t*)0x7fff001fed1b = 0xd1;
    *(uint8_t*)0x7fff001fed1a = 0xb6;
    *(uint8_t*)0x7fff001fed19 = 0x8e;
    *(uint64_t*)0x7fff001fed18 = v5818;

    // 0x1412e0f30: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5842;

    // 0x1412e0f50: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5888;

    // 0x1412e0fe0: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x87;
    *(uint8_t*)0x7fff001fed66 = 0xda;
    *(uint8_t*)0x7fff001fed65 = 0x4d;
    *(uint8_t*)0x7fff001fed64 = 0x6f;
    *(uint8_t*)0x7fff001fed63 = 0xa7;
    *(uint8_t*)0x7fff001fed62 = 0x5c;
    *(uint8_t*)0x7fff001fed61 = 0xa8;
    *(uint64_t*)0x7fff001fed60 = v5635;

    // 0x1412e1061: movzx eax, r13b
    *(bytes<0>*)<sym> = t649;
    *(bytes<0>*)<sym> = t650;

    // 0x1412e1065: and eax, ebx
    *(bytes<0>*)<sym> = t651;

    // 0x1412e1067: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t652;
    *(uint8_t*)0x7fff001fede6 = t653;
    *(uint8_t*)0x7fff001fede5 = t654;
    *(uint8_t*)0x7fff001fede4 = t655;
    *(uint8_t*)0x7fff001fede3 = t656;
    *(uint8_t*)0x7fff001fede2 = t657;
    *(uint8_t*)0x7fff001fede1 = t658;
    *(uint64_t*)0x7fff001fede0 = v6226;

    // 0x1412e118b: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6554;

    // 0x1412e119e: and eax, r11d
    *(bytes<0>*)<sym> = t659;

    // 0x1412e11d0: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t660;
    *(uint8_t*)0x7fff001fed26 = t661;
    *(uint8_t*)0x7fff001fed25 = t662;
    *(uint8_t*)0x7fff001fed24 = t663;
    *(uint8_t*)0x7fff001fed23 = t664;
    *(uint8_t*)0x7fff001fed22 = t665;
    *(uint8_t*)0x7fff001fed21 = t666;
    *(uint64_t*)0x7fff001fed20 = v6641;

    // 0x1412e122f: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t667;
    *(uint8_t*)0x7fff001fedde = t668;
    *(uint8_t*)0x7fff001feddd = t669;
    *(uint8_t*)0x7fff001feddc = t670;
    *(uint8_t*)0x7fff001feddb = t671;
    *(uint8_t*)0x7fff001fedda = t672;
    *(uint8_t*)0x7fff001fedd9 = t673;
    *(uint64_t*)0x7fff001fedd8 = v6787;

    // 0x1412e1275: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t674;
    *(uint8_t*)0x7fff001fee1e = t675;
    *(uint8_t*)0x7fff001fee1d = t676;
    *(uint8_t*)0x7fff001fee1c = t677;
    *(uint8_t*)0x7fff001fee1b = t678;
    *(uint8_t*)0x7fff001fee1a = t679;
    *(uint8_t*)0x7fff001fee19 = t680;
    *(uint64_t*)0x7fff001fee18 = v6859;

    // 0x1412e12a8: cmp rdx, r9
    *(bytes<0>*)<sym> = 0xffffffce43510f7e;

    // 0x1412e12b2: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x9c06a0109c;

    // 0x1412e12cd: mov qword ptr [r9 + rdx - 0xe0], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xb6;
    *(uint64_t*)0x7fff001ff008 = v6973;

    // 0x1412e12e3: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x4a;
    *(uint8_t*)0x7fff001fed96 = 0xc9;
    *(uint8_t*)0x7fff001fed95 = 0x32;
    *(uint8_t*)0x7fff001fed94 = 0xa1;
    *(uint8_t*)0x7fff001fed93 = 0xe4;
    *(uint8_t*)0x7fff001fed92 = 0xd;
    *(uint8_t*)0x7fff001fed91 = 0xa7;
    *(uint64_t*)0x7fff001fed90 = v7003;

    // 0x1412e130c: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t681;
    *(uint8_t*)0x7fff001fed8e = t682;
    *(uint8_t*)0x7fff001fed8d = t683;
    *(uint8_t*)0x7fff001fed8c = t684;
    *(uint8_t*)0x7fff001fed8b = t656;
    *(uint8_t*)0x7fff001fed8a = t657;
    *(uint8_t*)0x7fff001fed89 = t658;
    *(uint64_t*)0x7fff001fed88 = v7059;

    // 0x1412e1341: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t685;
    *(uint8_t*)0x7fff001fed2e = t686;
    *(uint8_t*)0x7fff001fed2d = t687;
    *(uint8_t*)0x7fff001fed2c = t688;
    *(uint8_t*)0x7fff001fed2b = t689;
    *(uint8_t*)0x7fff001fed2a = t690;
    *(uint8_t*)0x7fff001fed29 = t691;
    *(uint64_t*)0x7fff001fed28 = v6785;

    // 0x1412e1387: and r9d, 0x49799be
    *(bytes<0>*)<sym> = t692;

    // 0x1412e1393: cmp rsi, r8
    *(bytes<0>*)<sym> = t693;

    // 0x1412e1399: or ebx, r9d
    *(bytes<0>*)<sym> = t694;

    // 0x1412e139c: cmp r8, rdi
    *(bytes<0>*)<sym> = t695;

    // 0x1412e13aa: mov qword ptr [rdi], r8
    *(uint8_t*)0x7fff001fee47 = t696;
    *(uint8_t*)0x7fff001fee46 = t697;
    *(uint8_t*)0x7fff001fee45 = t698;
    *(uint8_t*)0x7fff001fee44 = t699;
    *(uint8_t*)0x7fff001fee43 = t700;
    *(uint8_t*)0x7fff001fee42 = t701;
    *(uint8_t*)0x7fff001fee41 = t702;
    *(uint64_t*)0x7fff001fee40 = v7286;

    // 0x1412e13ad: mov qword ptr [rdi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t703;
    *(uint8_t*)0x7fff001fee4e = t704;
    *(uint8_t*)0x7fff001fee4d = t705;
    *(uint8_t*)0x7fff001fee4c = t706;
    *(uint8_t*)0x7fff001fee4b = t707;
    *(uint8_t*)0x7fff001fee4a = t708;
    *(uint8_t*)0x7fff001fee49 = t709;
    *(uint64_t*)0x7fff001fee48 = v7170;

    // 0x1412e13b1: adc ecx, 0
    *(bytes<0>*)<sym> = t710;

    // 0x1412e13b4: sub ecx, ebx
    *(bytes<0>*)<sym> = t711;

    // 0x1412e13b6: add ecx, 0x64bccdf
    *(bytes<0>*)<sym> = t712;

    // 0x1412e13d6: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t713;
    *(uint8_t*)0x7fff001fed86 = t714;
    *(uint8_t*)0x7fff001fed85 = t715;
    *(uint8_t*)0x7fff001fed84 = t716;
    *(uint8_t*)0x7fff001fed83 = t717;
    *(uint8_t*)0x7fff001fed82 = t718;
    *(uint8_t*)0x7fff001fed81 = t719;
    *(uint64_t*)0x7fff001fed80 = v7370;

    // 0x1412e13f1: mov qword ptr [rdi + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t720;
    *(uint8_t*)0x7fff001fee76 = t721;
    *(uint8_t*)0x7fff001fee75 = t722;
    *(uint8_t*)0x7fff001fee74 = t723;
    *(uint8_t*)0x7fff001fee73 = t724;
    *(uint8_t*)0x7fff001fee72 = t725;
    *(uint8_t*)0x7fff001fee71 = t726;
    *(uint64_t*)0x7fff001fee70 = v7415;

    // 0x1412e1403: mov qword ptr [rdi + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t727;
    *(uint8_t*)0x7fff001fee96 = t728;
    *(uint8_t*)0x7fff001fee95 = t729;
    *(uint8_t*)0x7fff001fee94 = t730;
    *(uint8_t*)0x7fff001fee93 = t731;
    *(uint8_t*)0x7fff001fee92 = t732;
    *(uint8_t*)0x7fff001fee91 = t733;
    *(uint64_t*)0x7fff001fee90 = v7448;

    // 0x1412e1443: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t734;
    *(uint8_t*)0x7fff001fed9e = t735;
    *(uint8_t*)0x7fff001fed9d = t736;
    *(uint8_t*)0x7fff001fed9c = t737;
    *(uint8_t*)0x7fff001fed9b = t738;
    *(uint8_t*)0x7fff001fed9a = t739;
    *(uint8_t*)0x7fff001fed99 = t740;
    *(uint64_t*)0x7fff001fed98 = v7404;

    // 0x1412e14e5: cmp rbx, r10
    *(bytes<0>*)<sym> = t741;

    // 0x1412e14e8: adc r9d, edi
    *(bytes<0>*)<sym> = t742;

    // 0x1412e14eb: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t743;
    *(uint8_t*)0x7fff001feece = t744;
    *(uint8_t*)0x7fff001feecd = t745;
    *(uint8_t*)0x7fff001feecc = t746;
    *(uint8_t*)0x7fff001feecb = t747;
    *(uint8_t*)0x7fff001feeca = t748;
    *(uint8_t*)0x7fff001feec9 = t749;
    *(uint64_t*)0x7fff001feec8 = v7525;

    // 0x1412e153e: mov qword ptr [r12 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = t750;
    *(uint8_t*)0x7fff001feeee = t751;
    *(uint8_t*)0x7fff001feeed = t752;
    *(uint8_t*)0x7fff001feeec = t753;
    *(uint8_t*)0x7fff001feeeb = t754;
    *(uint8_t*)0x7fff001feeea = t755;
    *(uint8_t*)0x7fff001feee9 = t756;
    *(uint64_t*)0x7fff001feee8 = v7804;

    // 0x1412e156c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xffffffefa75ca8cf;

    // 0x1412e157c: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1412e159a: mov qword ptr [r14 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t757;
    *(uint8_t*)0x7fff001fef2e = t758;
    *(uint8_t*)0x7fff001fef2d = t759;
    *(uint8_t*)0x7fff001fef2c = t760;
    *(uint8_t*)0x7fff001fef2b = t761;
    *(uint8_t*)0x7fff001fef2a = t762;
    *(uint8_t*)0x7fff001fef29 = t763;
    *(uint64_t*)0x7fff001fef28 = v7944;

    // 0x1412e15e5: cmp r15, rcx
    *(bytes<0>*)<sym> = t764;

    // 0x1412e15e8: adc esi, edi
    *(bytes<0>*)<sym> = t765;

    // 0x1412e1621: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t766;
    *(uint8_t*)0x7fff001fed76 = t767;
    *(uint8_t*)0x7fff001fed75 = t768;
    *(uint8_t*)0x7fff001fed74 = t769;
    *(uint8_t*)0x7fff001fed73 = t770;
    *(uint8_t*)0x7fff001fed72 = t771;
    *(uint8_t*)0x7fff001fed71 = t772;
    *(uint64_t*)0x7fff001fed70 = v8092;

    // 0x1412e163b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t773;
    *(uint8_t*)0x7fff001fedf6 = t774;
    *(uint8_t*)0x7fff001fedf5 = t775;
    *(uint8_t*)0x7fff001fedf4 = t776;
    *(uint8_t*)0x7fff001fedf3 = t777;
    *(uint8_t*)0x7fff001fedf2 = t778;
    *(uint8_t*)0x7fff001fedf1 = t779;
    *(uint64_t*)0x7fff001fedf0 = v8125;

    // 0x1412e16b7: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t780;
    *(uint8_t*)0x7fff001fee26 = t781;
    *(uint8_t*)0x7fff001fee25 = t782;
    *(uint8_t*)0x7fff001fee24 = t783;
    *(uint8_t*)0x7fff001fee23 = t784;
    *(uint8_t*)0x7fff001fee22 = t785;
    *(uint8_t*)0x7fff001fee21 = t786;
    *(uint64_t*)0x7fff001fee20 = v8235;

    // 0x1412e16cf: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t787;
    *(uint8_t*)0x7fff001feda6 = t788;
    *(uint8_t*)0x7fff001feda5 = t789;
    *(uint8_t*)0x7fff001feda4 = t790;
    *(uint8_t*)0x7fff001feda3 = t791;
    *(uint8_t*)0x7fff001feda2 = t792;
    *(uint8_t*)0x7fff001feda1 = t793;
    *(uint64_t*)0x7fff001feda0 = v8261;

    // 0x1412e16e1: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t794;
    *(uint8_t*)0x7fff001fedae = t795;
    *(uint8_t*)0x7fff001fedad = t796;
    *(uint8_t*)0x7fff001fedac = t797;
    *(uint8_t*)0x7fff001fedab = t798;
    *(uint8_t*)0x7fff001fedaa = t799;
    *(uint8_t*)0x7fff001feda9 = t800;
    *(uint64_t*)0x7fff001feda8 = v8286;

    // 0x1412e171a: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8349;

    // 0x1412e1743: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t801;
    *(uint8_t*)0x7fff001fedc6 = t802;
    *(uint8_t*)0x7fff001fedc5 = t803;
    *(uint8_t*)0x7fff001fedc4 = t804;
    *(uint8_t*)0x7fff001fedc3 = t805;
    *(uint8_t*)0x7fff001fedc2 = t806;
    *(uint8_t*)0x7fff001fedc1 = t807;
    *(uint64_t*)0x7fff001fedc0 = v8390;

    // 0x1412e1751: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8421;

    // 0x1412e1796: mov qword ptr [r9 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t808;
    *(uint8_t*)0x7fff001fef36 = t809;
    *(uint8_t*)0x7fff001fef35 = t810;
    *(uint8_t*)0x7fff001fef34 = t811;
    *(uint8_t*)0x7fff001fef33 = t812;
    *(uint8_t*)0x7fff001fef32 = t813;
    *(uint8_t*)0x7fff001fef31 = t814;
    *(uint64_t*)0x7fff001fef30 = v8512;

    // 0x1412e17e8: mov qword ptr [r9 + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = t815;
    *(uint8_t*)0x7fff001fef3e = t816;
    *(uint8_t*)0x7fff001fef3d = t817;
    *(uint8_t*)0x7fff001fef3c = t818;
    *(uint8_t*)0x7fff001fef3b = t819;
    *(uint8_t*)0x7fff001fef3a = t820;
    *(uint8_t*)0x7fff001fef39 = t821;
    *(uint64_t*)0x7fff001fef38 = v8596;

    // 0x1412e1824: mov qword ptr [r9 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t822;
    *(uint8_t*)0x7fff001fef46 = t823;
    *(uint8_t*)0x7fff001fef45 = t824;
    *(uint8_t*)0x7fff001fef44 = t825;
    *(uint8_t*)0x7fff001fef43 = t826;
    *(uint8_t*)0x7fff001fef42 = t827;
    *(uint8_t*)0x7fff001fef41 = t828;
    *(uint64_t*)0x7fff001fef40 = v8651;

    // 0x1412e1859: mov qword ptr [r13 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t829;
    *(uint8_t*)0x7fff001fef66 = t830;
    *(uint8_t*)0x7fff001fef65 = t831;
    *(uint8_t*)0x7fff001fef64 = t832;
    *(uint8_t*)0x7fff001fef63 = t833;
    *(uint8_t*)0x7fff001fef62 = t834;
    *(uint8_t*)0x7fff001fef61 = t835;
    *(uint64_t*)0x7fff001fef60 = v8708;

    // 0x1412e18bc: mov qword ptr [rsi + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t836;
    *(uint8_t*)0x7fff001fef96 = t837;
    *(uint8_t*)0x7fff001fef95 = t838;
    *(uint8_t*)0x7fff001fef94 = t839;
    *(uint8_t*)0x7fff001fef93 = t840;
    *(uint8_t*)0x7fff001fef92 = t841;
    *(uint8_t*)0x7fff001fef91 = t842;
    *(uint64_t*)0x7fff001fef90 = v8855;

    // 0x1412e18d8: mov qword ptr [rsi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t843;
    *(uint8_t*)0x7fff001fef9e = t844;
    *(uint8_t*)0x7fff001fef9d = t845;
    *(uint8_t*)0x7fff001fef9c = t846;
    *(uint8_t*)0x7fff001fef9b = t847;
    *(uint8_t*)0x7fff001fef9a = t848;
    *(uint8_t*)0x7fff001fef99 = t849;
    *(uint64_t*)0x7fff001fef98 = v8892;

    // 0x1412e1937: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t850;
    *(uint8_t*)0x7fff001fefb6 = t851;
    *(uint8_t*)0x7fff001fefb5 = t852;
    *(uint8_t*)0x7fff001fefb4 = t853;
    *(uint8_t*)0x7fff001fefb3 = t854;
    *(uint8_t*)0x7fff001fefb2 = t855;
    *(uint8_t*)0x7fff001fefb1 = t856;
    *(uint64_t*)0x7fff001fefb0 = v9045;

    // 0x1412e1998: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t857;
    *(uint8_t*)0x7fff001fefde = t858;
    *(uint8_t*)0x7fff001fefdd = t859;
    *(uint8_t*)0x7fff001fefdc = t860;
    *(uint8_t*)0x7fff001fefdb = t861;
    *(uint8_t*)0x7fff001fefda = t862;
    *(uint8_t*)0x7fff001fefd9 = t863;
    *(uint64_t*)0x7fff001fefd8 = v9152;

    // 0x1404376ed: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x76;
    *(uint64_t*)0x7fff001fee38 = 0x1404376f2;

    // 0x1404376fa: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x76;
    *(uint64_t*)0x7fff001feff8 = 0x1404376fe;

    // 0x14000b67c: push rsi
    *(uint8_t*)0x7fff001feff7 = t864;
    *(uint8_t*)0x7fff001feff6 = t865;
    *(uint8_t*)0x7fff001feff5 = t866;
    *(uint8_t*)0x7fff001feff4 = t867;
    *(uint8_t*)0x7fff001feff3 = t868;
    *(uint8_t*)0x7fff001feff2 = t869;
    *(uint8_t*)0x7fff001feff1 = t870;
    *(uint64_t*)0x7fff001feff0 = v9361;

    // 0x14000b67d: push rbx
    *(uint8_t*)0x7fff001fefef = t871;
    *(uint8_t*)0x7fff001fefee = t872;
    *(uint8_t*)0x7fff001fefed = t873;
    *(uint8_t*)0x7fff001fefec = t874;
    *(uint8_t*)0x7fff001fefeb = t875;
    *(uint8_t*)0x7fff001fefea = t876;
    *(uint8_t*)0x7fff001fefe9 = t877;
    *(uint64_t*)0x7fff001fefe8 = v9391;

    // 0x14000b6f3: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xb6;
    *(uint64_t*)0x7fff001fefb8 = 0x14000b6f5;

    // 0x39842d116f5e1468: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t878;
    *(uint8_t*)0x88d1a351e9ebe200 = t878;

    // 0x39842d116f5e146a: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t879;
    *(uint8_t*)0x88d1a351e9ebe200 = t879;

    // 0x39842d116f5e146c: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t880;
    *(uint8_t*)0x88d1a351e9ebe200 = t880;

    // 0x39842d116f5e146e: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t881;
    *(uint8_t*)0x88d1a351e9ebe200 = t881;

    // 0x39842d116f5e1470: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t882;
    *(uint8_t*)0x88d1a351e9ebe200 = t882;

    // 0x39842d116f5e1472: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t883;
    *(uint8_t*)0x88d1a351e9ebe200 = t883;

    // 0x39842d116f5e1474: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t884;
    *(uint8_t*)0x88d1a351e9ebe200 = t884;

    // 0x39842d116f5e1476: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t885;
    *(uint8_t*)0x88d1a351e9ebe200 = t885;

    // 0x39842d116f5e1478: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t886;
    *(uint8_t*)0x88d1a351e9ebe200 = t886;

    // 0x39842d116f5e147a: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t887;
    *(uint8_t*)0x88d1a351e9ebe200 = t887;

    // 0x39842d116f5e147c: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t888;
    *(uint8_t*)0x88d1a351e9ebe200 = t888;

    // 0x39842d116f5e147e: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t889;
    *(uint8_t*)0x88d1a351e9ebe200 = t889;

    // 0x39842d116f5e1480: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t890;
    *(uint8_t*)0x88d1a351e9ebe200 = t890;

    // 0x39842d116f5e1482: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t891;
    *(uint8_t*)0x88d1a351e9ebe200 = t891;

    // 0x39842d116f5e1484: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t892;
    *(uint8_t*)0x88d1a351e9ebe200 = t892;

    // 0x39842d116f5e1486: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t893;
    *(uint8_t*)0x88d1a351e9ebe200 = t893;

    // 0x39842d116f5e1488: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t894;
    *(uint8_t*)0x88d1a351e9ebe200 = t894;

    // 0x39842d116f5e148a: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t895;
    *(uint8_t*)0x88d1a351e9ebe200 = t895;

    // 0x39842d116f5e148c: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t896;
    *(uint8_t*)0x88d1a351e9ebe200 = t896;

    // 0x39842d116f5e148e: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t897;
    *(uint8_t*)0x88d1a351e9ebe200 = t897;

    // 0x39842d116f5e1490: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t898;
    *(uint8_t*)0x88d1a351e9ebe200 = t898;

    // 0x39842d116f5e1492: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t899;
    *(uint8_t*)0x88d1a351e9ebe200 = t899;

    // 0x39842d116f5e1494: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t900;
    *(uint8_t*)0x88d1a351e9ebe200 = t900;

    // 0x39842d116f5e1496: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t901;
    *(uint8_t*)0x88d1a351e9ebe200 = t901;

    // 0x39842d116f5e1498: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t902;
    *(uint8_t*)0x88d1a351e9ebe200 = t902;

    // 0x39842d116f5e149a: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t903;
    *(uint8_t*)0x88d1a351e9ebe200 = t903;

    // 0x39842d116f5e149c: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t904;
    *(uint8_t*)0x88d1a351e9ebe200 = t904;

    // 0x39842d116f5e149e: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t905;
    *(uint8_t*)0x88d1a351e9ebe200 = t905;

    // 0x39842d116f5e14a0: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t906;
    *(uint8_t*)0x88d1a351e9ebe200 = t906;

    // 0x39842d116f5e14a2: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t907;
    *(uint8_t*)0x88d1a351e9ebe200 = t907;

    // 0x39842d116f5e14a4: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t908;
    *(uint8_t*)0x88d1a351e9ebe200 = t908;

    // 0x39842d116f5e14a6: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t909;
    *(uint8_t*)0x88d1a351e9ebe200 = t909;

    // 0x39842d116f5e14a8: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t910;
    *(uint8_t*)0x88d1a351e9ebe200 = t910;

    // 0x39842d116f5e14aa: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t911;
    *(uint8_t*)0x88d1a351e9ebe200 = t911;

    // 0x39842d116f5e14ac: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t912;
    *(uint8_t*)0x88d1a351e9ebe200 = t912;

    // 0x39842d116f5e14ae: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t913;
    *(uint8_t*)0x88d1a351e9ebe200 = t913;

    // 0x39842d116f5e14b0: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t914;
    *(uint8_t*)0x88d1a351e9ebe200 = t914;

    // 0x39842d116f5e14b2: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t915;
    *(uint8_t*)0x88d1a351e9ebe200 = t915;

    // 0x39842d116f5e14b4: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t916;
    *(uint8_t*)0x88d1a351e9ebe200 = t916;

    // 0x39842d116f5e14b6: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t917;
    *(uint8_t*)0x88d1a351e9ebe200 = t917;

    // 0x39842d116f5e14b8: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t918;
    *(uint8_t*)0x88d1a351e9ebe200 = t918;

    // 0x39842d116f5e14ba: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t919;
    *(uint8_t*)0x88d1a351e9ebe200 = t919;

    // 0x39842d116f5e14bc: add byte ptr [rax], al
    *(uint8_t*)0x88d1a351e9ebe200 = t920;
    *(uint8_t*)0x88d1a351e9ebe200 = t920;
```
