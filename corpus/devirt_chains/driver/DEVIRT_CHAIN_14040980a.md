# Devirtualized pseudocode — chain driver_14040980a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040980a` |
| seed | `0xe2a7b776ab20cca2` |
| insns_emulated | `3957` |
| expected_insns | `1332` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1c18dc8517cfb0f1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1244 |
| raw mem_writes | 6464 |
| stmts after lifting | 2666 |
| constant-only writes before fold | 1320 |
| constant-only writes after fold  | 1320 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 733 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.37 |

## Final register state (meta.final_regs)

```
   rax = 0x1c18dc8517cf9ceb
   rcx = 0x7fff001ff078
   rdx = 0x7fff001ff060
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1c18dc8517cfb0f3
```

## CSE common sub-expressions

```
    t1 = (v3089 * v3076)
    t2 = (v3119 * v3106)
    t3 = (v3700 ^ v3698)
    t4 = (v3702 * v3698)
    t5 = (v3713 >> 0x3c)
    t6 = (v3722 >> 0x20)
    t7 = (v3724 >> (zext<64>(extract<7:0>(v3715)) & 0x3f))
    t8 = (v3731 ^ v3709)
    t9 = (v3738 * v3698)
   t10 = (v3751 ^ v3749)
   t11 = (v3753 * v3749)
   t12 = (v3764 >> 0x3c)
   t13 = (v3773 >> 0x20)
   t14 = (v3775 >> (zext<64>(extract<7:0>(v3766)) & 0x3f))
   t15 = (v3782 ^ v3760)
   t16 = (v3789 * v3749)
   t17 = (v3745 ^ v3796)
   t18 = concat(0xe56ae145a8c979, ((v3828 == 1) ? 0x1 : 0x0))
   t19 = (v3849 ^ v3836)
   t20 = (v3851 * v3836)
   t21 = (v3862 >> 0x3c)
   t22 = (v3871 >> 0x20)
   t23 = (v3873 >> (zext<64>(extract<7:0>(v3864)) & 0x3f))
   t24 = (v3880 ^ v3858)
   t25 = (v3887 * v3836)
   t26 = (v3894 ^ v3796)
   t27 = concat(extract<63:8>(v2403), ((v3924 == 1) ? 0x1 : 0x0))
   t28 = (v3696 ^ v3932)
   t29 = (v3934 * v3932)
   t30 = (v3945 >> 0x3c)
   t31 = (v3954 >> 0x20)
   t32 = (v3956 >> (zext<64>(extract<7:0>(v3947)) & 0x3f))
   t33 = (v3963 ^ v3941)
   t34 = (v3970 * v3932)
   t35 = (v3977 ^ v3796)
   t36 = concat(extract<63:8>(v3796), ((v3996 == 1) ? 0x1 : 0x0))
   t37 = (v4008 ^ v4004)
   t38 = (v4010 * v4004)
   t39 = (v4021 >> 0x3c)
   t40 = (v4030 >> 0x20)
   t41 = (v4032 >> (zext<64>(extract<7:0>(v4023)) & 0x3f))
   t42 = zext<?>(v4046)
   t43 = zext<?>(v4054)
   t44 = (v4061 ^ v4059)
   t45 = (v4063 * v4059)
   t46 = (v4074 >> 0x3c)
   t47 = (v4083 >> 0x20)
   t48 = (v4085 >> (zext<64>(extract<7:0>(v4076)) & 0x3f))
   t49 = zext<?>(v4099)
   t50 = zext<?>(v4107)
   t51 = zext<?>(v4112)
   t52 = zext<?>(v4122)
   t53 = zext<?>(v4130)
   t54 = zext<?>(v4138)
   t55 = zext<?>(v4147)
   t56 = zext<?>(v4152)
   t57 = zext<?>(v4155)
   t58 = zext<?>(v4197)
   t59 = concat(extract<63:8>(v4198), (((v3996 == 1) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)))
   t60 = concat(extract<63:8>(v4198), ((((v3996 == 1) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) & ((v3924 == 1) ? 0x1 : 0x0)))
   t61 = zext<?>(v4215)
   t62 = zext<?>(v4218)
   t63 = zext<?>(v4226)
   t64 = concat(extract<63:8>(v2403), 0x0)
   t65 = zext<?>(v4279)
   t66 = concat(extract<63:8>(v4280), 0x1)
   t67 = concat(extract<63:8>(v4280), 0x0)
   t68 = (v4323 * v4316)
   t69 = (v4316 * v4329)
   t70 = extract<127:64>((zext<?>(v4316) * 0xc8c461fc9cb90888))
   t71 = (v4332 + v4325)
   t72 = (v4344 * v4156)
   t73 = (v4371 + v4369)
   t74 = ((v4392 + v4336) + zext<?>(v4375))
   t75 = (v4523 * v3106)
   t76 = (v4529 & v4512)
   t77 = (v4545 >> 0x23)
   t78 = zext<?>(v4562)
   t79 = (v4563 << 0x23)
   t80 = (v4571 | v4531)
   t81 = (v4587 - v4578)
   t82 = (v4747 & v4512)
   t83 = zext<?>(v4779)
   t84 = (v4780 << 0x23)
   t85 = (v4788 | v4755)
   t86 = (v4802 - v4795)
   t87 = (v4829 - v4795)
   t88 = (v4837 - v4814)
   t89 = (v4853 + v4845)
   t90 = (v4795 + v4814)
   t91 = (v4804 - v4814)
   t92 = (v4863 + v4879)
   t93 = (v4871 - v4879)
   t94 = zext<?>(v4910)
   t95 = zext<?>(v4942)
   t96 = zext<?>(v4950)
   t97 = zext<?>(v4969)
   t98 = zext<?>(v4972)
   t99 = concat(extract<63:16>(v4973), (extract<15:0>(v4972) + zext<?>(v5005)))
  t100 = zext<?>(v5019)
  t101 = zext<?>(v5028)
  t102 = zext<?>(v5036)
  t103 = zext<?>(v5087)
  t104 = zext<?>(v5100)
  t105 = (v5159 ^ v5155)
  t106 = (v5161 * v5155)
  t107 = (v5172 >> 0x3c)
  t108 = (v5181 >> 0x20)
  t109 = (v5183 >> (zext<64>(extract<7:0>(v5174)) & 0x3f))
  t110 = (v5199 ^ v5197)
  t111 = (v5203 * v5197)
  t112 = (v5214 >> 0x3c)
  t113 = (v5223 >> 0x20)
  t114 = (v5225 >> (zext<64>(extract<7:0>(v5216)) & 0x3f))
  t115 = (v5190 ^ v5168)
  t116 = (v5239 * v5155)
  t117 = (v5232 ^ v5210)
  t118 = (v5250 * v5197)
  t119 = (v5257 ^ v5246)
  t120 = (v5268 ^ v5261)
  t121 = (v5279 ^ v5277)
  t122 = (v5281 * v5277)
  t123 = (v5292 >> 0x3c)
  t124 = (v5301 >> 0x20)
  t125 = (v5303 >> (zext<64>(extract<7:0>(v5294)) & 0x3f))
  t126 = (v5310 ^ v5288)
  t127 = (v5317 * v5277)
  t128 = (v5324 ^ v5246)
  t129 = (v5346 ^ v5339)
  t130 = (v5348 | v5270)
  t131 = concat(0x0, ((v5367 == 1) ? 0x1 : 0x0))
  t132 = (v5384 ^ v5382)
  t133 = (v5386 * v5382)
  t134 = (v5397 >> 0x3c)
  t135 = (v5406 >> 0x20)
  t136 = (v5408 >> (zext<64>(extract<7:0>(v5399)) & 0x3f))
  t137 = (v5415 ^ v5393)
  t138 = (v5422 * v5382)
  t139 = (v5429 ^ v5246)
  t140 = (v5440 ^ v5433)
  t141 = concat(0x0, ((v5447 == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v5464)
  t143 = (v5147 * v5465)
  t144 = (v5499 - v5472)
  t145 = (v5472 + v5116)
  t146 = (v5525 * v4478)
  t147 = (v5577 * v5476)
  t148 = (v5116 + v5602)
  t149 = (v5491 - v5602)
  t150 = (v5594 - v5602)
  t151 = (v5606 + v5630)
  t152 = (v5622 - v5630)
  t153 = (v5661 + v5653)
  t154 = (v6503 ^ v6501)
  t155 = (v6505 * v6501)
  t156 = (v6516 >> 0x3c)
  t157 = (v6525 >> 0x20)
  t158 = (v6527 >> (zext<64>(extract<7:0>(v6518)) & 0x3f))
  t159 = (v6534 ^ v6512)
  t160 = (v6548 * v6501)
  t161 = (v6590 ^ v5246)
  t162 = (v6785 + v6601)
  t163 = (v6787 * v6900)
  t164 = (v6935 - v6907)
  t165 = (v6945 + v6907)
  t166 = (v7055 - v7047)
  t167 = (v7065 + v7057)
  t168 = (v7205 - v7092)
  t169 = (v7189 - v7092)
  t170 = (v7232 - v7228)
  t171 = (v7248 + v7240)
  t172 = concat(0x0, ((v3924 == 1) ? 0x1 : 0x0))
  t173 = concat(0x0, (((v3924 == 1) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)))
  t174 = concat(0x0, ((((v3924 == 1) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) & ((v3996 == 1) ? 0x1 : 0x0)))
  t175 = zext<?>(v7274)
  t176 = (v7290 ^ v7288)
  t177 = (v7292 * v7288)
  t178 = (v7303 >> 0x3c)
  t179 = (v7312 >> 0x20)
  t180 = (v7314 >> (zext<64>(extract<7:0>(v7305)) & 0x3f))
  t181 = zext<?>(v7329)
  t182 = zext<?>(v7332)
  t183 = (v7321 ^ v7299)
  t184 = (v7342 * v7288)
  t185 = (v7349 ^ v3796)
  t186 = (v7375 + v7092)
  t187 = (v7385 - v7092)
  t188 = (v7387 - v7228)
  t189 = (v7411 - v7377)
  t190 = (v7377 + v4413)
  t191 = (v7421 + v7431)
  t192 = (v7403 - v7431)
  t193 = (v7464 + v7456)
  t194 = (v7466 * v7340)
  t195 = (v7474 + v7448)
  t196 = (v7512 - v7519)
  t197 = (v7529 + v7521)
  t198 = (v7531 * v6900)
  t199 = (v7565 * v7519)
  t200 = (v7571 - v7550)
  t201 = (v7567 + v7573)
  t202 = (v7573 - v7589)
  t203 = (v7550 + v7519)
  t204 = (v7614 + v7589)
  t205 = (v7641 - v7622)
  t206 = (v7643 + v7632)
  t207 = (v7659 * v7519)
  t208 = (v7665 * v7519)
  t209 = (v7661 + v7606)
  t210 = (v7606 - v7681)
  t211 = (v7667 + v7685)
  t212 = (v7651 - v7681)
  t213 = (v7723 + v7715)
  t214 = (v7622 + v7681)
  t215 = (v7741 - v7757)
  t216 = (v7749 + v7757)
  t217 = (v7777 + v7769)
  t218 = (v7761 * v7478)
  t219 = (v7779 + v7787)
  t220 = zext<?>(v7840)
  t221 = zext<?>(v7845)
  t222 = zext<?>(v7854)
  t223 = (v7863 * v7855)
  t224 = (v7869 * v7855)
  t225 = (v7838 + v7871)
  t226 = (v7875 * v6900)
  t227 = (v7887 * v7889)
  t228 = (v7871 - v7883)
  t229 = (v7891 + v7895)
  t230 = (v7915 * v7889)
  t231 = (v7917 + v7895)
  t232 = (v7921 - v7911)
  t233 = (v7895 + v7889)
  t234 = (v7943 - v7911)
  t235 = (v7947 - v7937)
  t236 = (v7978 + v7895)
  t237 = (v7986 - v7911)
  t238 = (v7994 - v7937)
  t239 = (v8018 + v8010)
  t240 = (v8028 * v7945)
  t241 = (v8030 + v7895)
  t242 = (v7883 + v7865)
  t243 = (v8034 - v7911)
  t244 = (v8042 + v7911)
  t245 = (v8050 - v7937)
  t246 = (v8058 + v7937)
  t247 = (v8082 - v8100)
  t248 = (v8090 + v8100)
  t249 = (v8104 * v8120)
  t250 = (v8112 + v8122)
  t251 = concat(extract<63:8>(v7911), 0x1)
  t252 = concat(extract<63:8>(v7865), 0x0)
  t253 = concat(extract<63:8>(v7865), 0x1)
  t254 = (v8190 | v8120)
  t255 = (v8215 * v8208)
  t256 = (v8221 + v8217)
  t257 = concat(extract<63:8>(v8208), 0x0)
  t258 = concat(extract<63:8>(v8208), 0x30)
  t259 = (v8242 * v8244)
  t260 = (v8288 * v8244)
  t261 = (v8296 + v8290)
  t262 = (v8315 + v8303)
  t263 = (v8244 * v8272)
  t264 = (v8280 + v8345)
  t265 = (v8337 - v8345)
  t266 = (v8359 * v8204)
  t267 = (v8367 + v8351)
  t268 = (v8419 * v6900)
  t269 = -(v8443)
  t270 = (v8439 + v8453)
  t271 = (v8469 - v8465)
  t272 = (v8409 - v8465)
  t273 = (v8489 - v8465)
  t274 = -(v8457)
  t275 = (v8453 + v8443)
  t276 = (v8535 - v8569)
  t277 = (v8545 - v8569)
  t278 = (v8553 - v8569)
  t279 = (v8561 + v8569)
  t280 = (v8617 - v8633)
  t281 = (v8625 + v8633)
  t282 = (v8637 * v8371)
  t283 = (v8645 + v8655)
  t284 = (v8667 * v4156)
  t285 = (v8223 * v8682)
  t286 = (v8711 | v5362)
  t287 = concat(0x0, ((v8718 == 0) ? 0x1 : 0x0))
  t288 = zext<?>(v8798)
  t289 = (v8197 | v8806)
  t290 = (v8808 | v8799)
  t291 = (v8815 * v4350)
  t292 = (v8822 + v8669)
  t293 = (v8847 * v8849)
  t294 = (v8898 * v8849)
  t295 = (v8900 + v8890)
  t296 = (v8904 + v8877)
  t297 = (v8920 * v8859)
  t298 = (v8867 + v8942)
  t299 = (v8934 - v8942)
  t300 = (v8956 * v8653)
  t301 = (v8964 + v8948)
  t302 = (v9042 + v6594)
  t303 = (v9044 * v9052)
  t304 = (v9058 * v9052)
  t305 = (v9064 * v9052)
  t306 = (v9052 * v9070)
  t307 = (v9076 * v9072)
  t308 = (v9082 * v9072)
  t309 = (v9078 + v9070)
  t310 = (v9096 * v9070)
  t311 = (v9098 + v9084)
  t312 = (v9088 + v9110)
  t313 = (v9084 - v9110)
  t314 = (v9130 * v9070)
  t315 = (v8890 + v9122)
  t316 = (v9136 - v9070)
  t317 = (v9144 + v8877)
  t318 = (v9132 + v9122)
  t319 = (v9114 + v9170)
  t320 = (v9122 - v9170)
  t321 = (v9152 - v9170)
  t322 = (v9206 + v9230)
  t323 = (v9222 - v9230)
  t324 = (v9242 * v8968)
  t325 = (v9252 + v9234)
  t326 = (v9275 - v9054)
  t327 = (v9285 + v9054)
  t328 = (v9297 - v9289)
  t329 = (v9307 + v9299)
  t330 = (v9321 - v9289)
  t331 = (v9343 - v9289)
  t332 = (v9353 - v9339)
  t333 = (v9371 + v9369)
  t334 = (v9289 + v4413)
  t335 = (v9389 + v9339)
  t336 = (v9405 + v9397)
  t337 = (v9373 * v9250)
  t338 = (v9407 + v9415)
  t339 = (v9060 + v4426)
  t340 = (v9448 + v9066)
  t341 = (v9066 - v9458)
  t342 = (v9470 + v9462)
  t343 = (v9462 - v9480)
  t344 = (v9492 + v9484)
  t345 = (v9514 + v9506)
  t346 = (v9506 - v9524)
  t347 = (v9536 + v9528)
  t348 = (v9538 * v9419)
  t349 = (v9458 + v9440)
  t350 = (v9550 + v9480)
  t351 = (v9566 + v9524)
  t352 = (v9574 + v9546)
  t353 = (v9590 + v9582)
  t354 = (v9592 + v7491)
  t355 = extract<63:56>(v2048)
  t356 = extract<55:48>(v2048)
  t357 = extract<47:40>(v2048)
  t358 = extract<39:32>(v2048)
  t359 = extract<31:24>(v2048)
  t360 = extract<23:16>(v2048)
  t361 = extract<15:8>(v2048)
  t362 = extract<63:56>(v2050)
  t363 = extract<55:48>(v2050)
  t364 = extract<47:40>(v2050)
  t365 = extract<39:32>(v2050)
  t366 = extract<31:24>(v2050)
  t367 = extract<23:16>(v2050)
  t368 = extract<15:8>(v2050)
  t369 = extract<63:56>(v2054)
  t370 = extract<55:48>(v2054)
  t371 = extract<47:40>(v2054)
  t372 = extract<39:32>(v2054)
  t373 = extract<31:24>(v2054)
  t374 = extract<23:16>(v2054)
  t375 = extract<15:8>(v2054)
  t376 = extract<63:56>(v2058)
  t377 = extract<55:48>(v2058)
  t378 = extract<47:40>(v2058)
  t379 = extract<39:32>(v2058)
  t380 = extract<31:24>(v2058)
  t381 = extract<23:16>(v2058)
  t382 = extract<15:8>(v2058)
  t383 = extract<63:56>(v2056)
  t384 = extract<55:48>(v2056)
  t385 = extract<47:40>(v2056)
  t386 = extract<39:32>(v2056)
  t387 = extract<31:24>(v2056)
  t388 = extract<23:16>(v2056)
  t389 = extract<15:8>(v2056)
  t390 = extract<63:56>(v2051)
  t391 = extract<55:48>(v2051)
  t392 = extract<47:40>(v2051)
  t393 = extract<39:32>(v2051)
  t394 = extract<31:24>(v2051)
  t395 = extract<23:16>(v2051)
  t396 = extract<15:8>(v2051)
  t397 = extract<63:56>(v2053)
  t398 = extract<55:48>(v2053)
  t399 = extract<47:40>(v2053)
  t400 = extract<39:32>(v2053)
  t401 = extract<31:24>(v2053)
  t402 = extract<23:16>(v2053)
  t403 = extract<15:8>(v2053)
  t404 = extract<63:56>(v2055)
  t405 = extract<55:48>(v2055)
  t406 = extract<47:40>(v2055)
  t407 = extract<39:32>(v2055)
  t408 = extract<31:24>(v2055)
  t409 = extract<23:16>(v2055)
  t410 = extract<15:8>(v2055)
  t411 = extract<63:56>(v2057)
  t412 = extract<55:48>(v2057)
  t413 = extract<47:40>(v2057)
  t414 = extract<39:32>(v2057)
  t415 = extract<31:24>(v2057)
  t416 = extract<23:16>(v2057)
  t417 = extract<15:8>(v2057)
  t418 = extract<63:56>(v2403)
  t419 = extract<55:48>(v2403)
  t420 = extract<47:40>(v2403)
  t421 = extract<39:32>(v2403)
  t422 = extract<31:24>(v2403)
  t423 = extract<23:16>(v2403)
  t424 = extract<15:8>(v2403)
  t425 = extract<63:56>(v2059)
  t426 = extract<55:48>(v2059)
  t427 = extract<47:40>(v2059)
  t428 = extract<39:32>(v2059)
  t429 = extract<31:24>(v2059)
  t430 = extract<23:16>(v2059)
  t431 = extract<15:8>(v2059)
  t432 = extract<63:56>(v2049)
  t433 = extract<55:48>(v2049)
  t434 = extract<47:40>(v2049)
  t435 = extract<39:32>(v2049)
  t436 = extract<31:24>(v2049)
  t437 = extract<23:16>(v2049)
  t438 = extract<15:8>(v2049)
  t439 = extract<63:56>(v3076)
  t440 = extract<55:48>(v3076)
  t441 = extract<47:40>(v3076)
  t442 = extract<39:32>(v3076)
  t443 = extract<31:24>(v3076)
  t444 = extract<23:16>(v3076)
  t445 = extract<15:8>(v3076)
  t446 = extract<63:56>(v3091)
  t447 = extract<55:48>(v3091)
  t448 = extract<47:40>(v3091)
  t449 = extract<39:32>(v3091)
  t450 = extract<31:24>(v3091)
  t451 = extract<23:16>(v3091)
  t452 = extract<15:8>(v3091)
  t453 = extract<63:56>(v3106)
  t454 = extract<55:48>(v3106)
  t455 = extract<47:40>(v3106)
  t456 = extract<39:32>(v3106)
  t457 = extract<31:24>(v3106)
  t458 = extract<23:16>(v3106)
  t459 = extract<15:8>(v3106)
  t460 = extract<63:56>(v3121)
  t461 = extract<55:48>(v3121)
  t462 = extract<47:40>(v3121)
  t463 = extract<39:32>(v3121)
  t464 = extract<31:24>(v3121)
  t465 = extract<23:16>(v3121)
  t466 = extract<15:8>(v3121)
  t467 = (v3813 - v3820)
  t468 = ((v3828 == 1) ? 0x1 : 0x0)
  t469 = extract<63:56>(v3696)
  t470 = extract<55:48>(v3696)
  t471 = extract<47:40>(v3696)
  t472 = extract<39:32>(v3696)
  t473 = extract<31:24>(v3696)
  t474 = extract<23:16>(v3696)
  t475 = extract<15:8>(v3696)
  t476 = extract<63:56>(v3796)
  t477 = extract<55:48>(v3796)
  t478 = extract<47:40>(v3796)
  t479 = extract<39:32>(v3796)
  t480 = extract<31:24>(v3796)
  t481 = extract<23:16>(v3796)
  t482 = extract<15:8>(v3796)
  t483 = (v3898 - v3916)
  t484 = ((v3924 == 1) ? 0x1 : 0x0)
  t485 = (v3981 - v3988)
  t486 = ((v3996 == 1) ? 0x1 : 0x0)
  t487 = (extract<31:0>(v4017) ^ extract<31:0>(v4039))
  t488 = (0x38ac58e3 * v4046)
  t489 = (extract<31:0>(v4070) ^ extract<31:0>(v4092))
  t490 = (0xcee729ad * v4099)
  t491 = (v4107 ^ v4054)
  t492 = (v4112 ^ 0xf1fe51d7)
  t493 = (v4112 ^ 0xaa2a986a)
  t494 = (v4130 + 0xe0d3995)
  t495 = (v4138 * extract<31:0>(v3091))
  t496 = extract<31:0>((v4123 + v4148))
  t497 = (v4152 + 0x14071183)
  t498 = extract<63:56>(v4156)
  t499 = extract<55:48>(v4156)
  t500 = extract<47:40>(v4156)
  t501 = extract<39:32>(v4156)
  t502 = extract<31:24>(v4155)
  t503 = extract<23:16>(v4155)
  t504 = extract<15:8>(v4155)
  t505 = extract<31:0>(v3998)
  t506 = ((((v3996 == 1) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) & ((v3924 == 1) ? 0x1 : 0x0))
  t507 = zext<?>(v4214)
  t508 = (v4215 & 0x1)
  t509 = (v4218 | 0x1)
  t510 = extract<31:0>(v4277)
  t511 = extract<63:56>(v4350)
  t512 = extract<55:48>(v4350)
  t513 = extract<47:40>(v4350)
  t514 = extract<39:32>(v4350)
  t515 = extract<31:24>(v4350)
  t516 = extract<23:16>(v4350)
  t517 = extract<15:8>(v4350)
  t518 = extract<63:56>(v4373)
  t519 = extract<55:48>(v4373)
  t520 = extract<47:40>(v4373)
  t521 = extract<39:32>(v4373)
  t522 = extract<31:24>(v4373)
  t523 = extract<23:16>(v4373)
  t524 = extract<15:8>(v4373)
  t525 = extract<63:56>(v4394)
  t526 = extract<55:48>(v4394)
  t527 = extract<47:40>(v4394)
  t528 = extract<39:32>(v4394)
  t529 = extract<31:24>(v4394)
  t530 = extract<23:16>(v4394)
  t531 = extract<15:8>(v4394)
  t532 = extract<63:56>(v4439)
  t533 = extract<55:48>(v4439)
  t534 = extract<47:40>(v4439)
  t535 = extract<39:32>(v4439)
  t536 = extract<31:24>(v4439)
  t537 = extract<23:16>(v4439)
  t538 = extract<15:8>(v4439)
  t539 = extract<63:56>(v4452)
  t540 = extract<55:48>(v4452)
  t541 = extract<47:40>(v4452)
  t542 = extract<39:32>(v4452)
  t543 = extract<31:24>(v4452)
  t544 = extract<23:16>(v4452)
  t545 = extract<15:8>(v4452)
  t546 = extract<63:56>(v4478)
  t547 = extract<55:48>(v4478)
  t548 = extract<47:40>(v4478)
  t549 = extract<39:32>(v4478)
  t550 = extract<31:24>(v4478)
  t551 = extract<23:16>(v4478)
  t552 = extract<15:8>(v4478)
  t553 = (extract<31:0>(v4547) + zext<?>(v4556))
  t554 = (extract<31:0>(v4547) + zext<?>(v4773))
  t555 = extract<31:0>(v4901)
  t556 = (v4910 & 0xfffff)
  t557 = (v4969 >> 0x14)
  t558 = extract<31:0>(v5011)
  t559 = (v5019 << 0x14)
  t560 = (v5028 | v4950)
  t561 = (0x1 - v5036)
  t562 = (v5087 + v5036)
  t563 = extract<31:24>(v5100)
  t564 = extract<23:16>(v5100)
  t565 = extract<15:8>(v5100)
  t566 = extract<63:56>(v5246)
  t567 = extract<55:48>(v5246)
  t568 = extract<47:40>(v5246)
  t569 = extract<39:32>(v5246)
  t570 = extract<31:24>(v5246)
  t571 = extract<23:16>(v5246)
  t572 = extract<15:8>(v5246)
  t573 = extract<63:56>(v5362)
  t574 = extract<55:48>(v5362)
  t575 = extract<47:40>(v5362)
  t576 = extract<39:32>(v5362)
  t577 = extract<31:24>(v5362)
  t578 = extract<23:16>(v5362)
  t579 = extract<15:8>(v5362)
  t580 = extract<63:56>(v5442)
  t581 = extract<55:48>(v5442)
  t582 = extract<47:40>(v5442)
  t583 = extract<39:32>(v5442)
  t584 = extract<31:24>(v5442)
  t585 = extract<23:16>(v5442)
  t586 = extract<15:8>(v5442)
  t587 = (extract<31:0>(v5462) & extract<31:0>(v5380))
  t588 = extract<63:56>(v5465)
  t589 = extract<55:48>(v5465)
  t590 = extract<47:40>(v5465)
  t591 = extract<39:32>(v5465)
  t592 = extract<31:24>(v5464)
  t593 = extract<23:16>(v5464)
  t594 = extract<15:8>(v5464)
  t595 = extract<63:56>(v5532)
  t596 = extract<55:48>(v5532)
  t597 = extract<47:40>(v5532)
  t598 = extract<39:32>(v5532)
  t599 = extract<31:24>(v5532)
  t600 = extract<23:16>(v5532)
  t601 = extract<15:8>(v5532)
  t602 = extract<63:56>(v5634)
  t603 = extract<55:48>(v5634)
  t604 = extract<47:40>(v5634)
  t605 = extract<39:32>(v5634)
  t606 = extract<31:24>(v5634)
  t607 = extract<23:16>(v5634)
  t608 = extract<15:8>(v5634)
  t609 = extract<63:56>(v5702)
  t610 = extract<55:48>(v5702)
  t611 = extract<47:40>(v5702)
  t612 = extract<39:32>(v5702)
  t613 = extract<31:24>(v5702)
  t614 = extract<23:16>(v5702)
  t615 = extract<15:8>(v5702)
  t616 = extract<63:56>(v6594)
  t617 = extract<55:48>(v6594)
  t618 = extract<47:40>(v6594)
  t619 = extract<39:32>(v6594)
  t620 = extract<31:24>(v6594)
  t621 = extract<23:16>(v6594)
  t622 = extract<15:8>(v6594)
  t623 = extract<31:0>(v7267)
  t624 = ((((v3924 == 1) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)) & ((v3996 == 1) ? 0x1 : 0x0))
  t625 = zext<?>(v7328)
  t626 = (v7329 & 0x1)
  t627 = extract<63:56>(v7353)
  t628 = extract<55:48>(v7353)
  t629 = extract<47:40>(v7353)
  t630 = extract<39:32>(v7353)
  t631 = extract<31:24>(v7353)
  t632 = extract<23:16>(v7353)
  t633 = extract<15:8>(v7353)
  t634 = extract<63:56>(v7340)
  t635 = extract<55:48>(v7340)
  t636 = extract<47:40>(v7340)
  t637 = extract<39:32>(v7340)
  t638 = extract<31:24>(v7332)
  t639 = extract<23:16>(v7332)
  t640 = extract<15:8>(v7332)
  t641 = extract<63:56>(v7491)
  t642 = extract<55:48>(v7491)
  t643 = extract<47:40>(v7491)
  t644 = extract<39:32>(v7491)
  t645 = extract<31:24>(v7491)
  t646 = extract<23:16>(v7491)
  t647 = extract<15:8>(v7491)
  t648 = extract<63:56>(v6900)
  t649 = extract<55:48>(v6900)
  t650 = extract<47:40>(v6900)
  t651 = extract<39:32>(v6900)
  t652 = extract<63:56>(v7791)
  t653 = extract<55:48>(v7791)
  t654 = extract<47:40>(v7791)
  t655 = extract<39:32>(v7791)
  t656 = extract<31:24>(v7791)
  t657 = extract<23:16>(v7791)
  t658 = extract<15:8>(v7791)
  t659 = (0x59d17fa7 * extract<31:0>(v7838))
  t660 = (v7840 + 0xdaa44c27)
  t661 = (v7845 + 0x48b3b17b)
  t662 = extract<63:56>(v8126)
  t663 = extract<55:48>(v8126)
  t664 = extract<47:40>(v8126)
  t665 = extract<39:32>(v8126)
  t666 = extract<31:24>(v8126)
  t667 = extract<23:16>(v8126)
  t668 = extract<15:8>(v8126)
  t669 = extract<63:56>(v8373)
  t670 = extract<55:48>(v8373)
  t671 = extract<47:40>(v8373)
  t672 = extract<39:32>(v8373)
  t673 = extract<31:24>(v8373)
  t674 = extract<23:16>(v8373)
  t675 = extract<15:8>(v8373)
  t676 = extract<63:56>(v8722)
  t677 = extract<55:48>(v8722)
  t678 = extract<47:40>(v8722)
  t679 = extract<39:32>(v8722)
  t680 = extract<31:24>(v8722)
  t681 = extract<23:16>(v8722)
  t682 = extract<15:8>(v8722)
  t683 = extract<63:56>(v8735)
  t684 = extract<55:48>(v8735)
  t685 = extract<47:40>(v8735)
  t686 = extract<39:32>(v8735)
  t687 = extract<31:24>(v8735)
  t688 = extract<23:16>(v8735)
  t689 = extract<15:8>(v8735)
  t690 = extract<63:56>(v8748)
  t691 = extract<55:48>(v8748)
  t692 = extract<47:40>(v8748)
  t693 = extract<39:32>(v8748)
  t694 = extract<31:24>(v8748)
  t695 = extract<23:16>(v8748)
  t696 = extract<15:8>(v8748)
  t697 = extract<63:56>(v8684)
  t698 = extract<55:48>(v8684)
  t699 = extract<47:40>(v8684)
  t700 = extract<39:32>(v8684)
  t701 = extract<31:24>(v8684)
  t702 = extract<23:16>(v8684)
  t703 = extract<15:8>(v8684)
  t704 = extract<63:56>(v8772)
  t705 = extract<55:48>(v8772)
  t706 = extract<47:40>(v8772)
  t707 = extract<39:32>(v8772)
  t708 = extract<31:24>(v8772)
  t709 = extract<23:16>(v8772)
  t710 = extract<15:8>(v8772)
  t711 = extract<63:56>(v8659)
  t712 = extract<55:48>(v8659)
  t713 = extract<47:40>(v8659)
  t714 = extract<39:32>(v8659)
  t715 = extract<31:24>(v8659)
  t716 = extract<23:16>(v8659)
  t717 = extract<15:8>(v8659)
  t718 = (extract<31:0>(v8796) & 0x1)
  t719 = extract<63:56>(v8826)
  t720 = extract<55:48>(v8826)
  t721 = extract<47:40>(v8826)
  t722 = extract<39:32>(v8826)
  t723 = extract<31:24>(v8826)
  t724 = extract<23:16>(v8826)
  t725 = extract<15:8>(v8826)
  t726 = extract<63:56>(v8970)
  t727 = extract<55:48>(v8970)
  t728 = extract<47:40>(v8970)
  t729 = extract<39:32>(v8970)
  t730 = extract<31:24>(v8970)
  t731 = extract<23:16>(v8970)
  t732 = extract<15:8>(v8970)
  t733 = extract<63:56>(v9256)
  t734 = extract<55:48>(v9256)
  t735 = extract<47:40>(v9256)
  t736 = extract<39:32>(v9256)
  t737 = extract<31:24>(v9256)
  t738 = extract<23:16>(v9256)
  t739 = extract<15:8>(v9256)
  t740 = extract<63:56>(v9421)
  t741 = extract<55:48>(v9421)
  t742 = extract<47:40>(v9421)
  t743 = extract<39:32>(v9421)
  t744 = extract<31:24>(v9421)
  t745 = extract<23:16>(v9421)
  t746 = extract<15:8>(v9421)
  t747 = extract<7:0>(v9666)
  t748 = (0x2 * extract<7:0>(v9666))
  t749 = (0x3 * extract<7:0>(v9666))
  t750 = (0x4 * extract<7:0>(v9666))
  t751 = (0x5 * extract<7:0>(v9666))
  t752 = (0x6 * extract<7:0>(v9666))
  t753 = (0x7 * extract<7:0>(v9666))
  t754 = (0x8 * extract<7:0>(v9666))
  t755 = (0x9 * extract<7:0>(v9666))
  t756 = (0xa * extract<7:0>(v9666))
  t757 = (0xb * extract<7:0>(v9666))
  t758 = (0xc * extract<7:0>(v9666))
  t759 = (0xd * extract<7:0>(v9666))
  t760 = (0xe * extract<7:0>(v9666))
  t761 = (0xf * extract<7:0>(v9666))
  t762 = (0x10 * extract<7:0>(v9666))
  t763 = (0x11 * extract<7:0>(v9666))
  t764 = (0x12 * extract<7:0>(v9666))
  t765 = (0x13 * extract<7:0>(v9666))
  t766 = (0x14 * extract<7:0>(v9666))
  t767 = (0x15 * extract<7:0>(v9666))
  t768 = (0x16 * extract<7:0>(v9666))
  t769 = (0x17 * extract<7:0>(v9666))
  t770 = (0x18 * extract<7:0>(v9666))
  t771 = (0x19 * extract<7:0>(v9666))
  t772 = (0x1a * extract<7:0>(v9666))
  t773 = (0x1b * extract<7:0>(v9666))
  t774 = (0x1c * extract<7:0>(v9666))
  t775 = (0x1d * extract<7:0>(v9666))
  t776 = (0x1e * extract<7:0>(v9666))
  t777 = (0x1f * extract<7:0>(v9666))
  t778 = (0x20 * extract<7:0>(v9666))
  t779 = (0x21 * extract<7:0>(v9666))
  t780 = (0x22 * extract<7:0>(v9666))
  t781 = (0x23 * extract<7:0>(v9666))
  t782 = (0x24 * extract<7:0>(v9666))
  t783 = (0x25 * extract<7:0>(v9666))
  t784 = (0x26 * extract<7:0>(v9666))
  t785 = (0x27 * extract<7:0>(v9666))
  t786 = (0x28 * extract<7:0>(v9666))
  t787 = (0x29 * extract<7:0>(v9666))
  t788 = (0x2a * extract<7:0>(v9666))
  t789 = (0x2b * extract<7:0>(v9666))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141cc5a8e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141dd9498: mov rbp, rsp
    rbp = v2770;

    // 0x141dd94a2: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141dd94b9: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141dd9500: mov rax, r14
    rax = v2864;

    // 0x141dd9513: imul rcx, rsi
    rcx = v2884;

    // 0x141dd9553: mov rsi, r9
    rsi = v2805;

    // 0x141dd9556: xor rsi, rdx
    rsi = v2972;

    // 0x141dd955d: mov rcx, rsi
    rcx = v2983;

    // 0x141dd9564: mov rax, rsi
    rax = v2983;

    // 0x141dd957f: mov rsi, r9
    rsi = v2805;

    // 0x141dd9582: mov r10, r9
    r10 = v2805;

    // 0x141dd9585: xor rsi, rdx
    rsi = v3023;

    // 0x141dd958c: mov rcx, rsi
    rcx = v3036;

    // 0x141dd9593: mov r9, rsi
    r9 = v3036;

    // 0x141dd95a4: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141dd95ba: imul rdx, rcx
    rdx = t1;

    // 0x141dd95c2: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141dd95d5: imul rdx, rcx
    rdx = t2;

    // 0x141dd9609: mov rdx, r10
    rdx = v3027;

    // 0x141dd960c: xor rdx, rax
    rdx = v3167;

    // 0x141dd9613: mov rcx, rdx
    rcx = v3189;

    // 0x141dd961a: mov rsi, rdx
    rsi = v3189;

    // 0x141dd9657: mov rdx, r10
    rdx = v3027;

    // 0x141dd965a: xor rdx, rax
    rdx = v3271;

    // 0x141dd9661: mov rcx, rdx
    rcx = v3282;

    // 0x141dd9668: mov rsi, rdx
    rsi = v3282;

    // 0x141dd9696: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141dd96a8: mov rsi, rax
    rsi = v3363;

    // 0x141dd96ab: mov rdi, rax
    rdi = v3363;

    // 0x141dd96ae: xor rsi, rdx
    rsi = v3365;

    // 0x141dd96b5: mov rcx, rsi
    rcx = v3378;

    // 0x141dd96bc: mov rax, rsi
    rax = v3378;

    // 0x141dd96d3: mov r9, rdi
    r9 = v3369;

    // 0x141dd96d6: xor r9, rsi
    r9 = v3414;

    // 0x141dd96dd: mov rcx, r9
    rcx = v3425;

    // 0x141dd96e4: mov r10, r9
    r10 = v3425;

    // 0x141dd971f: mov rdx, rdi
    rdx = v3369;

    // 0x141dd9722: xor rdx, rax
    rdx = v3502;

    // 0x141dd9729: mov rcx, rdx
    rcx = v3524;

    // 0x141dd9730: mov rsi, rdx
    rsi = v3524;

    // 0x141dd976b: mov rdx, rdi
    rdx = v3369;

    // 0x141dd976e: xor rdx, rax
    rdx = v3612;

    // 0x141dd9775: mov rcx, rdx
    rcx = v3623;

    // 0x141dd977c: mov rsi, rdx
    rsi = v3623;

    // 0x141dd97a5: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x141dd97b7: mov rsi, r8
    rsi = v3696;

    // 0x141dd97ba: xor rsi, rdx
    rsi = t3;

    // 0x141dd97bd: imul rsi, rdx
    rsi = t4;

    // 0x141dd97c1: mov rcx, rsi
    rcx = v3709;

    // 0x141dd97c4: shr rcx, 0x3c
    rcx = t5;

    // 0x141dd97c8: mov rax, rsi
    rax = v3709;

    // 0x141dd97cb: shr rax, 0x20
    rax = t6;

    // 0x141dd97cf: shr rax, cl
    rax = t7;

    // 0x141dd97d2: xor rax, rsi
    rax = t8;

    // 0x141dd97d5: imul rax, rdx
    rax = t9;

    // 0x141dd97e3: mov rsi, r8
    rsi = v3696;

    // 0x141dd97e6: xor rsi, rdx
    rsi = t10;

    // 0x141dd97e9: imul rsi, rdx
    rsi = t11;

    // 0x141dd97ed: mov rcx, rsi
    rcx = v3760;

    // 0x141dd97f0: shr rcx, 0x3c
    rcx = t12;

    // 0x141dd97f4: mov rdi, rsi
    rdi = v3760;

    // 0x141dd97f7: shr rdi, 0x20
    rdi = t13;

    // 0x141dd97fb: shr rdi, cl
    rdi = t14;

    // 0x141dd97fe: xor rdi, rsi
    rdi = t15;

    // 0x141dd9801: imul rdi, rdx
    rdi = t16;

    // 0x141dd9810: xor rax, rdi
    rax = t17;

    // 0x141dd9820: sete r10b
    r10 = t18;

    // 0x141dd9839: mov rdx, r8
    rdx = v3696;

    // 0x141dd983c: xor rdx, rax
    rdx = t19;

    // 0x141dd983f: imul rdx, rax
    rdx = t20;

    // 0x141dd9843: mov rcx, rdx
    rcx = v3858;

    // 0x141dd9846: shr rcx, 0x3c
    rcx = t21;

    // 0x141dd984a: mov rsi, rdx
    rsi = v3858;

    // 0x141dd984d: shr rsi, 0x20
    rsi = t22;

    // 0x141dd9851: shr rsi, cl
    rsi = t23;

    // 0x141dd9854: xor rsi, rdx
    rsi = t24;

    // 0x141dd9857: imul rsi, rax
    rsi = t25;

    // 0x141dd985b: xor rsi, rdi
    rsi = t26;

    // 0x141dd9872: sete bl
    rbx = t27;

    // 0x141dd9882: xor r8, rax
    r8 = t28;

    // 0x141dd9885: imul r8, rax
    r8 = t29;

    // 0x141dd9889: mov rcx, r8
    rcx = v3941;

    // 0x141dd988c: shr rcx, 0x3c
    rcx = t30;

    // 0x141dd9890: mov rsi, r8
    rsi = v3941;

    // 0x141dd9893: shr rsi, 0x20
    rsi = t31;

    // 0x141dd9897: shr rsi, cl
    rsi = t32;

    // 0x141dd989a: xor rsi, r8
    rsi = t33;

    // 0x141dd989d: imul rsi, rax
    rsi = t34;

    // 0x141dd98a1: xor rsi, rdi
    rsi = t35;

    // 0x141dd98b1: sete dil
    rdi = t36;

    // 0x141dd98c3: mov r8, qword ptr [rbp - 0x28]
    r8 = v3121;

    // 0x141dd98c7: mov rdx, r8
    rdx = v4006;

    // 0x141dd98ca: xor rdx, rax
    rdx = t37;

    // 0x141dd98cd: imul rdx, rax
    rdx = t38;

    // 0x141dd98d1: mov rcx, rdx
    rcx = v4017;

    // 0x141dd98d4: shr rcx, 0x3c
    rcx = t39;

    // 0x141dd98d8: mov rsi, rdx
    rsi = v4017;

    // 0x141dd98db: shr rsi, 0x20
    rsi = t40;

    // 0x141dd98df: shr rsi, cl
    rsi = t41;

    // 0x141dd98e2: xor edx, esi
    rdx = t42;

    // 0x141dd98e4: imul eax, edx
    rax = t43;

    // 0x141dd98f1: mov rsi, r8
    rsi = v4006;

    // 0x141dd98f4: xor rsi, rdx
    rsi = t44;

    // 0x141dd98f7: imul rsi, rdx
    rsi = t45;

    // 0x141dd98fb: mov rcx, rsi
    rcx = v4070;

    // 0x141dd98fe: shr rcx, 0x3c
    rcx = t46;

    // 0x141dd9902: mov r9, rsi
    r9 = v4070;

    // 0x141dd9905: shr r9, 0x20
    r9 = t47;

    // 0x141dd9909: shr r9, cl
    r9 = t48;

    // 0x141dd990c: xor esi, r9d
    rsi = t49;

    // 0x141dd990f: imul edx, esi
    rdx = t50;

    // 0x141dd9912: xor edx, eax
    rdx = t51;

    // 0x141dd9914: mov eax, edx
    rax = t51;

    // 0x141dd9916: xor eax, 0xf1fe51d7
    rax = t52;

    // 0x141dd991b: xor edx, 0xaa2a986a
    rdx = t53;

    // 0x141dd9921: add edx, 0xe0d3995
    rdx = t54;

    // 0x141dd9927: imul edx, dword ptr [rbp - 0x38]
    rdx = t55;

    // 0x141dd992b: lea esi, [rax + rdx]
    rsi = t56;

    // 0x141dd992e: add esi, 0x14071183
    rsi = t57;

    // 0x141dd993b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2959;

    // 0x141dd9941: mov r9, qword ptr [rbp - 0x40]
    r9 = v2929;

    // 0x141dd994e: mov eax, edi
    rax = t58;

    // 0x141dd9950: and al, r10b
    rax = t59;

    // 0x141dd9953: and al, bl
    rax = t60;

    // 0x141dd9955: movzx eax, al
    rax = t61;

    // 0x141dd9958: and eax, edx
    rax = t62;

    // 0x141dd995a: or eax, ecx
    rax = t63;

    // 0x141dd995c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3599;

    // 0x141dd9963: mov rdi, r9
    rdi = v4179;

    // 0x141dd996f: or eax, ecx
    rax = t63;

    // 0x141dd9977: mov bl, byte ptr [rbp - 1]
    rbx = t64;

    // 0x141dd997a: mov edx, ebx
    rdx = t65;

    // 0x141dd997c: or dl, byte ptr [rbp - 4]
    rdx = t66;

    // 0x141dd997f: or dl, cl
    rdx = t66;

    // 0x141dd9988: and dl, r15b
    rdx = t67;

    // 0x141dd998e: or rax, rcx
    rax = v4261;

    // 0x141dd999b: imul rcx, rax
    rcx = t68;

    // 0x141dd99a9: mul rdx
    rax = t69;
    rdx = t70;

    // 0x141dd99ac: add rdx, rcx
    rdx = t71;

    // 0x141dd99b9: imul rcx, rsi
    rcx = t72;

    // 0x141dd99bd: add rcx, qword ptr [r12 + 0x128]
    rcx = v4346;

    // 0x141dd99d6: mov rcx, rax
    rcx = v4331;

    // 0x141dd99d9: add rcx, rsi
    rcx = t73;

    // 0x141dd99ed: adc rax, rdx
    rax = t74;

    // 0x141dd99f7: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141dd9a02: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141dd9a11: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141dd9a20: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141dd9a3e: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141dd9a78: mov r8, rax
    r8 = v4495;

    // 0x141dd9a88: imul rcx, qword ptr [rbp - 0x60]
    rcx = t75;

    // 0x141dd9a8d: lea r9, [rax + rcx]
    r9 = v4525;

    // 0x141dd9a91: and r9, rdx
    r9 = t76;

    // 0x141dd9a98: mov rsi, rcx
    rsi = v4525;

    // 0x141dd9a9b: shr rsi, 0x23
    rsi = t77;

    // 0x141dd9aa2: adc eax, esi
    rax = t78;

    // 0x141dd9aa4: shl rax, 0x23
    rax = t79;

    // 0x141dd9aa8: or rax, r9
    rax = t80;

    // 0x141dd9ab2: mov r8, r15
    r8 = v4585;

    // 0x141dd9ab5: sub r8, rax
    r8 = t81;

    // 0x141dd9ab8: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2849;

    // 0x141dd9abc: imul r8, rbx
    r8 = v4589;

    // 0x141dd9ade: mov r11, r13
    r11 = v2807;

    // 0x141dd9af1: imul r10, rbx
    r10 = v4635;

    // 0x141dd9af5: mov r13, rbx
    r13 = v4597;

    // 0x141dd9b05: mov rbx, r11
    rbx = v4623;

    // 0x141dd9b1f: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2792;

    // 0x141dd9b2c: mov r10, rdi
    r10 = v4243;

    // 0x141dd9b2f: imul r9, rdi
    r9 = v4683;

    // 0x141dd9b4b: mov rdi, r8
    rdi = v4725;

    // 0x141dd9b51: add rcx, r8
    rcx = v4525;

    // 0x141dd9b54: and rcx, rdx
    rcx = t82;

    // 0x141dd9b57: mov rdx, r8
    rdx = v4725;

    // 0x141dd9b61: adc edx, esi
    rdx = t83;

    // 0x141dd9b63: shl rdx, 0x23
    rdx = t84;

    // 0x141dd9b67: or rdx, rcx
    rdx = t85;

    // 0x141dd9b6a: mov rcx, r15
    rcx = v4585;

    // 0x141dd9b6d: sub rcx, rdx
    rcx = t86;

    // 0x141dd9b70: mov rsi, rcx
    rsi = v4804;

    // 0x141dd9b73: imul rsi, r13
    rsi = v4812;

    // 0x141dd9b84: mov r14, rbx
    r14 = v4659;

    // 0x141dd9b8a: sub rdi, rdx
    rdi = t87;

    // 0x141dd9b8d: sub rdi, rsi
    rdi = t88;

    // 0x141dd9b9a: add r8, rdi
    r8 = t89;

    // 0x141dd9b9d: add rdx, rsi
    rdx = t90;

    // 0x141dd9ba0: sub rcx, rsi
    rcx = t91;

    // 0x141dd9ba3: imul r8, r10
    r8 = v4855;

    // 0x141dd9ba7: add rdx, r8
    rdx = t92;

    // 0x141dd9baa: sub rcx, r8
    rcx = t93;

    // 0x141dd9baf: mov r13, qword ptr [rbp - 0x38]
    r13 = v3091;

    // 0x141dd9bb6: lea esi, [rax + r13]
    rsi = t94;

    // 0x141dd9bba: mov r8d, esi
    r8 = t94;

    // 0x141dd9bbd: sub esi, edi
    rsi = t94;

    // 0x141dd9bbf: sub esi, edi
    rsi = t94;

    // 0x141dd9bcc: and r8d, ebx
    r8 = t95;

    // 0x141dd9bcf: and esi, ebx
    rsi = t96;

    // 0x141dd9bd1: imul rcx, qword ptr [rbp - 0x18]
    rcx = v4891;

    // 0x141dd9bd9: mov ebx, r13d
    rbx = t97;

    // 0x141dd9bdc: shr ebx, 0x14
    rbx = t98;

    // 0x141dd9bec: adc bx, ax
    rbx = t99;

    // 0x141dd9bef: sub ebx, edi
    rbx = t100;

    // 0x141dd9bf1: shl ebx, 0x14
    rbx = t101;

    // 0x141dd9bf4: or ebx, esi
    rbx = t102;

    // 0x141dd9bf8: mov rax, qword ptr [rbp - 0x68]
    rax = v3369;

    // 0x141dd9c10: sub eax, ebx
    rax = t103;

    // 0x141dd9c12: imul eax, r10d
    rax = t103;

    // 0x141dd9c16: add eax, ebx
    rax = t104;

    // 0x141dd9c22: mov rdi, r11
    rdi = v4691;

    // 0x141dd9c4f: mov r10, qword ptr [rbp - 0x28]
    r10 = v3121;

    // 0x141dd9c53: mov rdx, r10
    rdx = v5157;

    // 0x141dd9c56: xor rdx, rax
    rdx = t105;

    // 0x141dd9c59: imul rdx, rax
    rdx = t106;

    // 0x141dd9c5d: mov rcx, rdx
    rcx = v5168;

    // 0x141dd9c60: shr rcx, 0x3c
    rcx = t107;

    // 0x141dd9c64: mov r11, rdx
    r11 = v5168;

    // 0x141dd9c67: shr r11, 0x20
    r11 = t108;

    // 0x141dd9c6b: shr r11, cl
    r11 = t109;

    // 0x141dd9c78: mov r8, r10
    r8 = v5157;

    // 0x141dd9c7b: mov r13, r10
    r13 = v5157;

    // 0x141dd9c7e: xor r8, rsi
    r8 = t110;

    // 0x141dd9c81: imul r8, rsi
    r8 = t111;

    // 0x141dd9c85: mov rcx, r8
    rcx = v5210;

    // 0x141dd9c88: shr rcx, 0x3c
    rcx = t112;

    // 0x141dd9c8c: mov r10, r8
    r10 = v5210;

    // 0x141dd9c8f: shr r10, 0x20
    r10 = t113;

    // 0x141dd9c93: shr r10, cl
    r10 = t114;

    // 0x141dd9c96: xor r11, rdx
    r11 = t115;

    // 0x141dd9c99: imul r11, rax
    r11 = t116;

    // 0x141dd9c9d: xor r10, r8
    r10 = t117;

    // 0x141dd9ca0: imul r10, rsi
    r10 = t118;

    // 0x141dd9ca4: xor r10, r11
    r10 = t119;

    // 0x141dd9cb1: xor rdx, r10
    rdx = t120;

    // 0x141dd9cbe: mov rsi, r13
    rsi = v5201;

    // 0x141dd9cc1: xor rsi, rax
    rsi = t121;

    // 0x141dd9cc4: imul rsi, rax
    rsi = t122;

    // 0x141dd9cc8: mov rcx, rsi
    rcx = v5288;

    // 0x141dd9ccb: shr rcx, 0x3c
    rcx = t123;

    // 0x141dd9ccf: mov r8, rsi
    r8 = v5288;

    // 0x141dd9cd2: shr r8, 0x20
    r8 = t124;

    // 0x141dd9cd6: shr r8, cl
    r8 = t125;

    // 0x141dd9cd9: xor r8, rsi
    r8 = t126;

    // 0x141dd9cdc: imul r8, rax
    r8 = t127;

    // 0x141dd9ce7: xor r8, r11
    r8 = t128;

    // 0x141dd9cf4: xor rcx, r8
    rcx = t129;

    // 0x141dd9cf9: or rcx, rdx
    rcx = t130;

    // 0x141dd9d03: sete al
    rax = t131;

    // 0x141dd9d10: mov rsi, r13
    rsi = v5201;

    // 0x141dd9d13: xor rsi, rdx
    rsi = t132;

    // 0x141dd9d16: imul rsi, rdx
    rsi = t133;

    // 0x141dd9d1a: mov rcx, rsi
    rcx = v5393;

    // 0x141dd9d1d: shr rcx, 0x3c
    rcx = t134;

    // 0x141dd9d21: mov r8, rsi
    r8 = v5393;

    // 0x141dd9d24: shr r8, 0x20
    r8 = t135;

    // 0x141dd9d28: shr r8, cl
    r8 = t136;

    // 0x141dd9d2b: xor r8, rsi
    r8 = t137;

    // 0x141dd9d2e: imul r8, rdx
    r8 = t138;

    // 0x141dd9d32: xor r8, r11
    r8 = t139;

    // 0x141dd9d3f: xor rcx, r8
    rcx = t140;

    // 0x141dd9d4e: sete cl
    rcx = t141;

    // 0x141dd9d51: and ecx, eax
    rcx = t142;

    // 0x141dd9d53: imul r9, rcx
    r9 = t143;

    // 0x141dd9d57: mov r10, rcx
    r10 = v5465;

    // 0x141dd9d68: mov rcx, rax
    rcx = v5491;

    // 0x141dd9d6b: sub rcx, r9
    rcx = t144;

    // 0x141dd9d6e: add r9, rbx
    r9 = t145;

    // 0x141dd9d71: mov r8, qword ptr [rbp - 0x20]
    r8 = v2849;

    // 0x141dd9d75: imul rcx, r8
    rcx = v5501;

    // 0x141dd9d86: imul rdx, qword ptr [rbp - 0xd8]
    rdx = t146;

    // 0x141dd9dc6: imul rdx, r10
    rdx = t147;

    // 0x141dd9dca: add rbx, rdx
    rbx = t148;

    // 0x141dd9dcd: sub rax, rdx
    rax = t149;

    // 0x141dd9dd0: sub rcx, rdx
    rcx = t150;

    // 0x141dd9dd3: imul rax, r8
    rax = v5614;

    // 0x141dd9dd7: add rbx, rax
    rbx = t151;

    // 0x141dd9de1: sub rcx, rax
    rcx = t152;

    // 0x141dd9dee: add rax, rcx
    rax = t153;

    // 0x141dd9df1: mov rcx, rax
    rcx = v5663;

    // 0x141dd9df9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3369;

    // 0x141dd9dfd: mov r11, rdx
    r11 = v5675;

    // 0x141dd9e03: mov r8, rdx
    r8 = v5675;

    // 0x141dd9e0d: imul rcx, qword ptr [rbp - 0x18]
    rcx = v5671;

    // 0x141dd9e3d: mov r13, r9
    r13 = v5740;

    // 0x141dd9e52: add r13, rax
    r13 = v5753;

    // 0x141dd9e6e: add rdi, r13
    rdi = v5768;

    // 0x141dd9eb5: mov rax, rdi
    rax = v5809;

    // 0x141dd9f2f: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5787;

    // 0x141dd9f3a: mov r11, qword ptr [rbp - 0x68]
    r11 = v3369;

    // 0x141dd9f3e: mov rdx, r11
    rdx = v6115;

    // 0x141dd9f50: mov rsi, r14
    rsi = v5837;

    // 0x141dd9f5a: mov r9, qword ptr [rbp - 0xe8]
    r9 = v5819;

    // 0x141dd9fd4: add r10, rax
    r10 = v6344;

    // 0x141dd9fd7: imul r10, qword ptr [rbp - 0x18]
    r10 = v6362;

    // 0x141dd9fdc: add r10, qword ptr [rbp - 0x78]
    r10 = v6370;

    // 0x141dd9fe0: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4725;

    // 0x141dd9ff8: mov rax, rdx
    rax = v6382;

    // 0x141dd9ffb: mov rdi, rdx
    rdi = v6382;

    // 0x141dda009: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5634;

    // 0x141dda010: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5702;

    // 0x141dda01c: or rax, rcx
    rax = v6388;

    // 0x141dda022: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2929;

    // 0x141dda035: imul rdx, rcx
    rdx = v6464;

    // 0x141dda039: mov r15, qword ptr [rbp - 0xc8]
    r15 = v4827;

    // 0x141dda056: mov rax, qword ptr [rbp - 0x28]
    rax = v3121;

    // 0x141dda05a: xor rax, rdx
    rax = t154;

    // 0x141dda05d: imul rax, rdx
    rax = t155;

    // 0x141dda061: mov rcx, rax
    rcx = v6512;

    // 0x141dda064: shr rcx, 0x3c
    rcx = t156;

    // 0x141dda068: mov rsi, rax
    rsi = v6512;

    // 0x141dda06b: shr rsi, 0x20
    rsi = t157;

    // 0x141dda06f: shr rsi, cl
    rsi = t158;

    // 0x141dda072: xor rsi, rax
    rsi = t159;

    // 0x141dda075: mov r8, rsi
    r8 = v6541;

    // 0x141dda082: mov r10, rdi
    r10 = v6397;

    // 0x141dda085: xor rdi, rsi
    rdi = v6550;

    // 0x141dda08c: mov rcx, rdi
    rcx = v6561;

    // 0x141dda093: mov rax, rdi
    rax = v6561;

    // 0x141dda09d: imul r8, rdx
    r8 = t160;

    // 0x141dda0a1: xor r8, qword ptr [rbp - 0x98]
    r8 = t161;

    // 0x141dda0a8: mov r9, r8
    r9 = v6594;

    // 0x141dda0c3: mov rdi, r10
    rdi = v6552;

    // 0x141dda0c6: xor rdi, rsi
    rdi = v6625;

    // 0x141dda0cd: mov rcx, rdi
    rcx = v6636;

    // 0x141dda0d4: mov rdx, rdi
    rdx = v6636;

    // 0x141dda0f2: mov rdi, r10
    rdi = v6552;

    // 0x141dda0f5: mov r14, r10
    r14 = v6552;

    // 0x141dda0f8: xor rdi, rsi
    rdi = v6683;

    // 0x141dda0ff: mov rcx, rdi
    rcx = v6696;

    // 0x141dda106: mov r8, rdi
    r8 = v6696;

    // 0x141dda11d: mov r10, rcx
    r10 = v6727;

    // 0x141dda14c: add rax, r9
    rax = t162;

    // 0x141dda162: mov r8, r14
    r8 = v6687;

    // 0x141dda165: xor r8, rdi
    r8 = v6811;

    // 0x141dda16c: mov rcx, r8
    rcx = v6822;

    // 0x141dda173: mov r10, r8
    r10 = v6822;

    // 0x141dda1a5: or r13d, dword ptr [rbp - 0x48]
    r13 = t142;

    // 0x141dda1a9: imul rax, r13
    rax = t163;

    // 0x141dda1ad: mov r14, r15
    r14 = v6478;

    // 0x141dda1b3: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2849;

    // 0x141dda1c7: sub rdx, rax
    rdx = t164;

    // 0x141dda1ca: imul rdx, rcx
    rdx = v6937;

    // 0x141dda1ce: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3249;

    // 0x141dda1e6: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3346;

    // 0x141dda1f6: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3027;

    // 0x141dda1fd: xor r8, rsi
    r8 = v6978;

    // 0x141dda204: mov rcx, r8
    rcx = v6989;

    // 0x141dda20b: mov r9, r8
    r9 = v6989;

    // 0x141dda22a: add rdx, rax
    rdx = t165;

    // 0x141dda22d: mov rcx, r9
    rcx = v7029;

    // 0x141dda230: sub rcx, rdx
    rcx = t166;

    // 0x141dda23d: add rax, rcx
    rax = t167;

    // 0x141dda244: mov r12, rdi
    r12 = v6971;

    // 0x141dda24b: add rax, rdx
    rax = v7047;

    // 0x141dda24e: mov r15, qword ptr [rbp - 0x30]
    r15 = v3599;

    // 0x141dda259: mov r8, rbx
    r8 = v6453;

    // 0x141dda270: mov rsi, r11
    rsi = v6115;

    // 0x141dda273: xor rsi, rdx
    rsi = v7138;

    // 0x141dda27a: mov rcx, rsi
    rcx = v7149;

    // 0x141dda281: mov rdi, rsi
    rdi = v7149;

    // 0x141dda2a9: sub rdx, rax
    rdx = t168;

    // 0x141dda2b3: imul rdx, rcx
    rdx = v7207;

    // 0x141dda2b7: sub rdi, rax
    rdi = t169;

    // 0x141dda2ba: sub rdi, rdx
    rdi = t170;

    // 0x141dda2c7: add r10, rdi
    r10 = t171;

    // 0x141dda2ca: mov cl, byte ptr [rbp - 5]
    rcx = t172;

    // 0x141dda2cd: and cl, byte ptr [rbp - 6]
    rcx = t173;

    // 0x141dda2d0: and cl, byte ptr [rbp - 7]
    rcx = t174;

    // 0x141dda2d3: mov r8d, ecx
    r8 = t175;

    // 0x141dda2d9: mov r9, qword ptr [rbp - 0x18]
    r9 = v2959;

    // 0x141dda2ea: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3696;

    // 0x141dda2f1: xor rdi, rsi
    rdi = t176;

    // 0x141dda2f4: imul rdi, rsi
    rdi = t177;

    // 0x141dda2f8: mov rcx, rdi
    rcx = v7299;

    // 0x141dda2fb: shr rcx, 0x3c
    rcx = t178;

    // 0x141dda2ff: mov r11, rdi
    r11 = v7299;

    // 0x141dda302: shr r11, 0x20
    r11 = t179;

    // 0x141dda306: shr r11, cl
    r11 = t180;

    // 0x141dda309: movzx ecx, r8b
    rcx = t181;

    // 0x141dda30d: and ecx, r9d
    rcx = t182;

    // 0x141dda310: mov r8, rcx
    r8 = v7333;

    // 0x141dda313: xor r11, rdi
    r11 = t183;

    // 0x141dda316: imul r11, rsi
    r11 = t184;

    // 0x141dda31a: xor r11, qword ptr [rbp - 0x108]
    r11 = t185;

    // 0x141dda329: lea rcx, [rdx + r10]
    rcx = v7228;

    // 0x141dda32d: add rcx, rax
    rcx = t186;

    // 0x141dda330: mov rsi, r11
    rsi = v7353;

    // 0x141dda333: sub rsi, rax
    rsi = t187;

    // 0x141dda336: sub rsi, rdx
    rsi = t188;

    // 0x141dda339: sub rsi, r10
    rsi = v7395;

    // 0x141dda346: sub rax, rcx
    rax = t189;

    // 0x141dda349: add rcx, qword ptr [rbp - 0xe0]
    rcx = t190;

    // 0x141dda353: imul rax, rdx
    rax = v7413;

    // 0x141dda357: mov r9, rdx
    r9 = v7429;

    // 0x141dda35e: add rcx, rax
    rcx = t191;

    // 0x141dda361: sub rsi, rax
    rsi = t192;

    // 0x141dda36e: add rax, rsi
    rax = t193;

    // 0x141dda371: imul rax, r8
    rax = t194;

    // 0x141dda375: mov rbx, r8
    rbx = v7340;

    // 0x141dda37f: add rax, rcx
    rax = t195;

    // 0x141dda393: mov r8, qword ptr [rbp - 0x60]
    r8 = v3106;

    // 0x141dda397: sub rcx, r8
    rcx = t196;

    // 0x141dda3a4: add rax, rcx
    rax = t197;

    // 0x141dda3ab: imul rax, r13
    rax = t198;

    // 0x141dda3af: mov rcx, r12
    rcx = v7079;

    // 0x141dda3b2: or rcx, qword ptr [rbp - 0x28]
    rcx = v6917;

    // 0x141dda3b6: mov rsi, rcx
    rsi = v7556;

    // 0x141dda3c3: imul rdx, r8
    rdx = t199;

    // 0x141dda3d1: sub rcx, rax
    rcx = t200;

    // 0x141dda3d4: add rdx, rcx
    rdx = t201;

    // 0x141dda3d7: imul rdx, rsi
    rdx = v7581;

    // 0x141dda3db: mov r15, rsi
    r15 = v7563;

    // 0x141dda3e2: sub rcx, rdx
    rcx = t202;

    // 0x141dda3e5: add rax, r8
    rax = t203;

    // 0x141dda3e8: add rax, rdx
    rax = t204;

    // 0x141dda3f8: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2792;

    // 0x141dda3ff: mov rdi, r12
    rdi = v7639;

    // 0x141dda402: sub rdi, rax
    rdi = t205;

    // 0x141dda405: add rdi, rdx
    rdi = t206;

    // 0x141dda412: imul rsi, r8
    rsi = t207;

    // 0x141dda420: imul rdx, r8
    rdx = t208;

    // 0x141dda424: add rsi, rcx
    rsi = t209;

    // 0x141dda427: mov r8, qword ptr [rbp - 0x20]
    r8 = v7215;

    // 0x141dda42b: imul rsi, r8
    rsi = v7671;

    // 0x141dda42f: sub rcx, rsi
    rcx = t210;

    // 0x141dda432: add rdx, rcx
    rdx = t211;

    // 0x141dda435: mov r11, qword ptr [rbp - 0x30]
    r11 = v7120;

    // 0x141dda43d: sub rdi, rsi
    rdi = t212;

    // 0x141dda440: sub rdi, rcx
    rdi = v7707;

    // 0x141dda44d: add r10, rdi
    r10 = t213;

    // 0x141dda450: add rax, rsi
    rax = t214;

    // 0x141dda453: sub rdx, rcx
    rdx = v7693;

    // 0x141dda456: add rax, rcx
    rax = v7733;

    // 0x141dda459: imul r10, r9
    r10 = v7725;

    // 0x141dda45d: sub rdx, r10
    rdx = t215;

    // 0x141dda460: add rax, r10
    rax = t216;

    // 0x141dda46d: add rcx, rax
    rcx = t217;

    // 0x141dda470: imul rdx, rbx
    rdx = t218;

    // 0x141dda474: add rcx, rdx
    rcx = t219;

    // 0x141dda486: mov r10, r14
    r10 = v6911;

    // 0x141dda495: mov r9, qword ptr [rbp - 0x38]
    r9 = v3091;

    // 0x141dda499: imul ecx, r9d
    rcx = t220;

    // 0x141dda49d: add ecx, eax
    rcx = t221;

    // 0x141dda49f: add ecx, 0x48b3b17b
    rcx = t222;

    // 0x141dda4af: imul rax, rcx
    rax = t223;

    // 0x141dda4bd: imul rbx, rcx
    rbx = t224;

    // 0x141dda4c1: add r9, rbx
    r9 = t225;

    // 0x141dda4c4: imul r9, r13
    r9 = t226;

    // 0x141dda4d2: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3076;

    // 0x141dda4d9: imul rcx, rsi
    rcx = t227;

    // 0x141dda4dd: sub rbx, r9
    rbx = t228;

    // 0x141dda4e0: add rcx, rbx
    rcx = t229;

    // 0x141dda4e3: imul rcx, r15
    rcx = v7903;

    // 0x141dda4f1: imul rdx, rsi
    rdx = t230;

    // 0x141dda4f5: add rdx, rbx
    rdx = t231;

    // 0x141dda4f8: sub rdx, rcx
    rdx = t232;

    // 0x141dda4fb: imul rdx, r8
    rdx = v7929;

    // 0x141dda4ff: mov r14, r8
    r14 = v7679;

    // 0x141dda502: lea r15, [rbx + rsi]
    r15 = t233;

    // 0x141dda506: mov r8, rsi
    r8 = v7889;

    // 0x141dda509: sub r15, rcx
    r15 = t234;

    // 0x141dda50c: sub r15, rdx
    r15 = t235;

    // 0x141dda520: mov r11, r10
    r11 = v7821;

    // 0x141dda526: add rdi, rbx
    rdi = t236;

    // 0x141dda529: sub rdi, rcx
    rdi = t237;

    // 0x141dda52c: sub rdi, rdx
    rdi = t238;

    // 0x141dda52f: sub rdi, r15
    rdi = v8002;

    // 0x141dda53c: add rsi, rdi
    rsi = t239;

    // 0x141dda549: imul r12, r8
    r12 = t240;

    // 0x141dda54d: add r12, rbx
    r12 = t241;

    // 0x141dda550: add r9, rax
    r9 = t242;

    // 0x141dda553: sub r12, rcx
    r12 = t243;

    // 0x141dda556: add r9, rcx
    r9 = t244;

    // 0x141dda559: sub r12, rdx
    r12 = t245;

    // 0x141dda55c: add r9, rdx
    r9 = t246;

    // 0x141dda55f: sub r12, r15
    r12 = v8066;

    // 0x141dda562: add r9, r15
    r9 = v8074;

    // 0x141dda565: mov r8, qword ptr [rbp - 0x40]
    r8 = v7429;

    // 0x141dda569: imul rsi, r8
    rsi = v8020;

    // 0x141dda56d: sub r12, rsi
    r12 = t247;

    // 0x141dda570: add r9, rsi
    r9 = t248;

    // 0x141dda573: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7340;

    // 0x141dda57a: imul r12, rdx
    r12 = t249;

    // 0x141dda57e: add r9, r12
    r9 = t250;

    // 0x141dda585: mov cl, byte ptr [rbp - 4]
    rcx = t251;

    // 0x141dda588: or cl, byte ptr [rbp - 2]
    rcx = t251;

    // 0x141dda58b: mov al, byte ptr [rbp - 1]
    rax = t252;

    // 0x141dda58e: or al, byte ptr [rbp - 3]
    rax = t253;

    // 0x141dda591: or al, cl
    rax = t253;

    // 0x141dda593: and al, byte ptr [rbp - 9]
    rax = t252;

    // 0x141dda596: mov r13, r8
    r13 = v8098;

    // 0x141dda599: mov r9, r8
    r9 = v8098;

    // 0x141dda59c: or r13, r14
    r13 = v8177;

    // 0x141dda59f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7120;

    // 0x141dda5a3: or r13, rdi
    r13 = v8181;

    // 0x141dda5a6: or r13, rdx
    r13 = t254;

    // 0x141dda5a9: mov r14, rdx
    r14 = v8120;

    // 0x141dda5af: or rax, r13
    rax = v8197;

    // 0x141dda5bc: imul rcx, rax
    rcx = t255;

    // 0x141dda5ca: add r10, rcx
    r10 = t256;

    // 0x141dda5cd: mov al, byte ptr [rbp - 8]
    rax = t257;

    // 0x141dda5d0: or al, byte ptr [rbp - 0xa]
    rax = t258;

    // 0x141dda5e1: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4439;

    // 0x141dda5e8: imul rbx, rsi
    rbx = t259;

    // 0x141dda5f4: or r8, rdi
    r8 = v8188;

    // 0x141dda5f7: mov rcx, r8
    rcx = v8259;

    // 0x141dda608: mov rax, rcx
    rax = v8268;

    // 0x141dda60f: add rax, rbx
    rax = v8246;

    // 0x141dda616: imul rbx, rsi
    rbx = t260;

    // 0x141dda627: add r12, rbx
    r12 = t261;

    // 0x141dda638: add rdx, r12
    rdx = t262;

    // 0x141dda63b: imul rsi, r15
    rsi = t263;

    // 0x141dda63f: add rdx, rcx
    rdx = v8317;

    // 0x141dda642: add rsi, rcx
    rsi = v8325;

    // 0x141dda645: imul rdx, r9
    rdx = v8329;

    // 0x141dda649: mov r11, r9
    r11 = v8179;

    // 0x141dda64c: add rax, rdx
    rax = t264;

    // 0x141dda64f: sub rsi, rdx
    rsi = t265;

    // 0x141dda652: imul rsi, r14
    rsi = t266;

    // 0x141dda656: mov r9, r14
    r9 = v8204;

    // 0x141dda659: add rsi, rax
    rsi = t267;

    // 0x141dda675: mov rax, qword ptr [rbp - 0x68]
    rax = v3369;

    // 0x141dda679: mov rbx, rax
    rbx = v8398;

    // 0x141dda683: add rbx, qword ptr [rbp - 0x118]
    rbx = v5060;

    // 0x141dda694: sub rcx, rax
    rcx = v8417;

    // 0x141dda6b3: imul rcx, qword ptr [rbp - 0x48]
    rcx = t268;

    // 0x141dda6b8: lea rdi, [rax + rcx]
    rdi = v8439;

    // 0x141dda6bc: sub rdx, rdi
    rdx = t269;

    // 0x141dda6bf: imul rdx, qword ptr [rbp - 0x28]
    rdx = v8445;

    // 0x141dda6c4: add rcx, rdx
    rcx = t270;

    // 0x141dda6c7: lea rsi, [rcx + rax]
    rsi = v8457;

    // 0x141dda6d5: imul rax, rbx
    rax = v8467;

    // 0x141dda6d9: sub rax, rsi
    rax = t271;

    // 0x141dda6dc: sub rbx, rsi
    rbx = t272;

    // 0x141dda6df: mov r14, qword ptr [rbp - 0x90]
    r14 = v6344;

    // 0x141dda6e6: sub r14, rsi
    r14 = t273;

    // 0x141dda6e9: sub r15, rcx
    r15 = t274;

    // 0x141dda6ec: sub r12, rcx
    r12 = t274;

    // 0x141dda6ef: add rdx, rdi
    rdx = t275;

    // 0x141dda6f7: sub rax, r15
    rax = v8473;

    // 0x141dda6fa: sub rbx, r15
    rbx = v8481;

    // 0x141dda6fd: mov rcx, r14
    rcx = v8491;

    // 0x141dda700: sub rcx, r15
    rcx = v8543;

    // 0x141dda703: sub r12, r15
    r12 = v8507;

    // 0x141dda706: add rdx, r15
    rdx = v8515;

    // 0x141dda709: imul rax, qword ptr [rbp - 0x20]
    rax = v8527;

    // 0x141dda70e: sub rbx, rax
    rbx = t276;

    // 0x141dda711: sub rcx, rax
    rcx = t277;

    // 0x141dda714: sub r12, rax
    r12 = t278;

    // 0x141dda717: add rdx, rax
    rdx = t279;

    // 0x141dda71f: sub rcx, rbx
    rcx = v8581;

    // 0x141dda722: sub r12, rbx
    r12 = v8589;

    // 0x141dda725: add rdx, rbx
    rdx = v8597;

    // 0x141dda728: imul rcx, r11
    rcx = v8609;

    // 0x141dda72c: sub r12, rcx
    r12 = t280;

    // 0x141dda72f: add rdx, rcx
    rdx = t281;

    // 0x141dda732: mov r14, r9
    r14 = v8371;

    // 0x141dda735: imul r12, r9
    r12 = t282;

    // 0x141dda739: add rdx, r12
    rdx = t283;

    // 0x141dda746: imul rax, qword ptr [rbp - 0x140]
    rax = t284;

    // 0x141dda74e: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6871;

    // 0x141dda756: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2792;

    // 0x141dda75d: imul r10, rbx
    r10 = t285;

    // 0x141dda76f: mov rdi, qword ptr [rbp - 0x110]
    rdi = v5442;

    // 0x141dda776: or rdi, qword ptr [rbp - 0x128]
    rdi = t286;

    // 0x141dda77d: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2673;

    // 0x141dda784: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7491;

    // 0x141dda78c: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7791;

    // 0x141dda795: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8126;

    // 0x141dda7a6: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v8373;

    // 0x141dda7bd: setne sil
    rsi = t287;

    // 0x141dda7c1: and esi, ecx
    rsi = t288;

    // 0x141dda7c3: mov r15, qword ptr [rbp - 0x50]
    r15 = v7563;

    // 0x141dda7c7: or r13, r15
    r13 = t289;

    // 0x141dda7ca: or r13, rsi
    r13 = t290;

    // 0x141dda7cd: imul r13, qword ptr [rbp - 0x150]
    r13 = t291;

    // 0x141dda7d5: add r13, rax
    r13 = t292;

    // 0x141dda7ee: mov r10, qword ptr [rbp - 0x148]
    r10 = v4452;

    // 0x141dda7f5: imul rdx, r10
    rdx = t293;

    // 0x141dda807: mov rax, r8
    rax = v8855;

    // 0x141dda80e: add rax, rdx
    rax = v8851;

    // 0x141dda837: imul rdx, r10
    rdx = t294;

    // 0x141dda83b: add rdx, rcx
    rdx = t295;

    // 0x141dda83e: add rdx, rdi
    rdx = t296;

    // 0x141dda841: mov r9, r10
    r9 = v8849;

    // 0x141dda844: imul r9, rsi
    r9 = t297;

    // 0x141dda848: add rdx, r8
    rdx = v8912;

    // 0x141dda84b: add r9, r8
    r9 = v8922;

    // 0x141dda84e: imul rdx, r11
    rdx = v8926;

    // 0x141dda852: mov r13, r11
    r13 = v8349;

    // 0x141dda855: add rax, rdx
    rax = t298;

    // 0x141dda858: sub r9, rdx
    r9 = t299;

    // 0x141dda85b: imul r9, r14
    r9 = t300;

    // 0x141dda85f: mov r11, r14
    r11 = v8653;

    // 0x141dda862: add r9, rax
    r9 = t301;

    // 0x141dda86d: mov rsi, qword ptr [rbp - 0x170]
    rsi = v4394;

    // 0x141dda874: mov rdx, qword ptr [rbp - 0x160]
    rdx = v4465;

    // 0x141dda87f: mov rax, qword ptr [rbp - 0x158]
    rax = v4373;

    // 0x141dda889: add rdx, rsi
    rdx = v8993;

    // 0x141dda88c: add rdx, qword ptr [rbp - 0x168]
    rdx = v4497;

    // 0x141dda8ad: add rdx, qword ptr [rbp - 0x98]
    rdx = t302;

    // 0x141dda8b4: mov r8, qword ptr [rbp - 0x48]
    r8 = v6900;

    // 0x141dda8b8: imul rdx, r8
    rdx = t303;

    // 0x141dda8c6: imul rax, r8
    rax = t304;

    // 0x141dda8d4: imul r10, r8
    r10 = t305;

    // 0x141dda8d8: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4478;

    // 0x141dda8df: imul r8, r9
    r8 = t306;

    // 0x141dda8ed: imul rbx, r8
    rbx = t307;

    // 0x141dda8fb: imul rsi, r8
    rsi = t308;

    // 0x141dda8ff: add rbx, r9
    rbx = t309;

    // 0x141dda90c: imul r8, r9
    r8 = t310;

    // 0x141dda910: add r8, rsi
    r8 = t311;

    // 0x141dda913: imul r8, r15
    r8 = v9102;

    // 0x141dda917: add rbx, r8
    rbx = t312;

    // 0x141dda91a: sub rsi, r8
    rsi = t313;

    // 0x141dda927: imul r8, r9
    r8 = t314;

    // 0x141dda92b: add rcx, rsi
    rcx = t315;

    // 0x141dda92e: sub rcx, r9
    rcx = t316;

    // 0x141dda931: add rcx, rdi
    rcx = t317;

    // 0x141dda934: add r8, rsi
    r8 = t318;

    // 0x141dda937: mov r9, qword ptr [rbp - 0x20]
    r9 = v7215;

    // 0x141dda93b: imul r8, r9
    r8 = v9160;

    // 0x141dda93f: add rbx, r8
    rbx = t319;

    // 0x141dda942: sub rsi, r8
    rsi = t320;

    // 0x141dda945: sub rcx, r8
    rcx = t321;

    // 0x141dda948: mov rdi, rsi
    rdi = v9182;

    // 0x141dda94b: mov r14, qword ptr [rbp - 0x30]
    r14 = v7120;

    // 0x141dda953: add rbx, rdi
    rbx = v9174;

    // 0x141dda956: sub rcx, rdi
    rcx = v9190;

    // 0x141dda959: sub rsi, rdi
    rsi = v9182;

    // 0x141dda95c: imul rcx, r13
    rcx = v9214;

    // 0x141dda960: add rbx, rcx
    rbx = t322;

    // 0x141dda963: sub rsi, rcx
    rsi = t323;

    // 0x141dda966: mov r8, r11
    r8 = v8968;

    // 0x141dda969: imul rsi, r11
    rsi = t324;

    // 0x141dda96d: add rsi, rbx
    rsi = t325;

    // 0x141dda982: sub rcx, rdx
    rcx = t326;

    // 0x141dda985: imul rcx, qword ptr [rbp - 0x28]
    rcx = v9277;

    // 0x141dda98a: add rcx, rdx
    rcx = t327;

    // 0x141dda98d: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v7029;

    // 0x141dda994: sub rsi, rcx
    rsi = t328;

    // 0x141dda9a1: add rdx, rsi
    rdx = t329;

    // 0x141dda9b3: sub rdi, rcx
    rdi = t330;

    // 0x141dda9b6: sub rdi, rdx
    rdi = v9323;

    // 0x141dda9b9: imul rdi, r9
    rdi = v9331;

    // 0x141dda9bd: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7353;

    // 0x141dda9c1: sub rsi, rcx
    rsi = t331;

    // 0x141dda9c4: sub rsi, rdx
    rsi = v9345;

    // 0x141dda9c7: sub rsi, rdi
    rsi = t332;

    // 0x141dda9ca: mov r11, rsi
    r11 = v9361;

    // 0x141dda9d7: add rsi, r11
    rsi = t333;

    // 0x141dda9da: add rcx, qword ptr [rbp - 0xe0]
    rcx = t334;

    // 0x141dda9e1: add rcx, rdx
    rcx = v9381;

    // 0x141dda9e4: add rcx, rdi
    rcx = t335;

    // 0x141dda9f1: add rdx, rcx
    rdx = t336;

    // 0x141dda9f4: imul rsi, r8
    rsi = t337;

    // 0x141dda9f8: mov r11, r8
    r11 = v9250;

    // 0x141dda9fb: add rdx, rsi
    rdx = t338;

    // 0x141ddaa06: add rax, qword ptr [rbp - 0x180]
    rax = t339;

    // 0x141ddaa17: add rcx, r10
    rcx = t340;

    // 0x141ddaa1a: imul rcx, r15
    rcx = v9450;

    // 0x141ddaa1e: sub r10, rcx
    r10 = t341;

    // 0x141ddaa2b: add rdx, r10
    rdx = t342;

    // 0x141ddaa2e: imul rdx, r9
    rdx = v9472;

    // 0x141ddaa32: sub r10, rdx
    r10 = t343;

    // 0x141ddaa3f: add rsi, r10
    rsi = t344;

    // 0x141ddaa46: sub r10, rsi
    r10 = v9484;

    // 0x141ddaa53: add rdi, r10
    rdi = t345;

    // 0x141ddaa56: imul rdi, r13
    rdi = v9516;

    // 0x141ddaa5a: sub r10, rdi
    r10 = t346;

    // 0x141ddaa67: add r8, r10
    r8 = t347;

    // 0x141ddaa6a: imul r8, r11
    r8 = t348;

    // 0x141ddaa6e: add rcx, rax
    rcx = t349;

    // 0x141ddaa71: add rcx, rdx
    rcx = t350;

    // 0x141ddaa74: add rcx, rsi
    rcx = v9558;

    // 0x141ddaa77: add rcx, rdi
    rcx = t351;

    // 0x141ddaa7a: add rcx, r8
    rcx = t352;

    // 0x141ddaa87: add rax, rcx
    rax = t353;

    // 0x141ddaa8a: add rax, qword ptr [rbp - 0x18]
    rax = t354;

    // 0x141ddaa95: pop rbp
    rbp = v2057;

    // 0x1403d2133: mov rsp, r12
    rsp = v8720;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8735;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8748;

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
    r9 = v8772;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8659;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8826;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8970;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9256;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d2143: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t355;
    *(uint8_t*)0x7fff001fee4e = t356;
    *(uint8_t*)0x7fff001fee4d = t357;
    *(uint8_t*)0x7fff001fee4c = t358;
    *(uint8_t*)0x7fff001fee4b = t359;
    *(uint8_t*)0x7fff001fee4a = t360;
    *(uint8_t*)0x7fff001fee49 = t361;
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
    *(uint8_t*)0x7fff001fee77 = t362;
    *(uint8_t*)0x7fff001fee76 = t363;
    *(uint8_t*)0x7fff001fee75 = t364;
    *(uint8_t*)0x7fff001fee74 = t365;
    *(uint8_t*)0x7fff001fee73 = t366;
    *(uint8_t*)0x7fff001fee72 = t367;
    *(uint8_t*)0x7fff001fee71 = t368;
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
    *(uint8_t*)0x7fff001fee97 = t369;
    *(uint8_t*)0x7fff001fee96 = t370;
    *(uint8_t*)0x7fff001fee95 = t371;
    *(uint8_t*)0x7fff001fee94 = t372;
    *(uint8_t*)0x7fff001fee93 = t373;
    *(uint8_t*)0x7fff001fee92 = t374;
    *(uint8_t*)0x7fff001fee91 = t375;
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
    *(uint8_t*)0x7fff001feecf = t376;
    *(uint8_t*)0x7fff001feece = t377;
    *(uint8_t*)0x7fff001feecd = t378;
    *(uint8_t*)0x7fff001feecc = t379;
    *(uint8_t*)0x7fff001feecb = t380;
    *(uint8_t*)0x7fff001feeca = t381;
    *(uint8_t*)0x7fff001feec9 = t382;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t383;
    *(uint8_t*)0x7fff001fee26 = t384;
    *(uint8_t*)0x7fff001fee25 = t385;
    *(uint8_t*)0x7fff001fee24 = t386;
    *(uint8_t*)0x7fff001fee23 = t387;
    *(uint8_t*)0x7fff001fee22 = t388;
    *(uint8_t*)0x7fff001fee21 = t389;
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
    *(uint8_t*)0x7fff001fef2f = t390;
    *(uint8_t*)0x7fff001fef2e = t391;
    *(uint8_t*)0x7fff001fef2d = t392;
    *(uint8_t*)0x7fff001fef2c = t393;
    *(uint8_t*)0x7fff001fef2b = t394;
    *(uint8_t*)0x7fff001fef2a = t395;
    *(uint8_t*)0x7fff001fef29 = t396;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t397;
    *(uint8_t*)0x7fff001fef3e = t398;
    *(uint8_t*)0x7fff001fef3d = t399;
    *(uint8_t*)0x7fff001fef3c = t400;
    *(uint8_t*)0x7fff001fef3b = t401;
    *(uint8_t*)0x7fff001fef3a = t402;
    *(uint8_t*)0x7fff001fef39 = t403;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t404;
    *(uint8_t*)0x7fff001fef46 = t405;
    *(uint8_t*)0x7fff001fef45 = t406;
    *(uint8_t*)0x7fff001fef44 = t407;
    *(uint8_t*)0x7fff001fef43 = t408;
    *(uint8_t*)0x7fff001fef42 = t409;
    *(uint8_t*)0x7fff001fef41 = t410;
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
    *(uint8_t*)0x7fff001fef67 = t411;
    *(uint8_t*)0x7fff001fef66 = t412;
    *(uint8_t*)0x7fff001fef65 = t413;
    *(uint8_t*)0x7fff001fef64 = t414;
    *(uint8_t*)0x7fff001fef63 = t415;
    *(uint8_t*)0x7fff001fef62 = t416;
    *(uint8_t*)0x7fff001fef61 = t417;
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
    *(uint8_t*)0x7fff001fef97 = t418;
    *(uint8_t*)0x7fff001fef96 = t419;
    *(uint8_t*)0x7fff001fef95 = t420;
    *(uint8_t*)0x7fff001fef94 = t421;
    *(uint8_t*)0x7fff001fef93 = t422;
    *(uint8_t*)0x7fff001fef92 = t423;
    *(uint8_t*)0x7fff001fef91 = t424;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t425;
    *(uint8_t*)0x7fff001fef9e = t426;
    *(uint8_t*)0x7fff001fef9d = t427;
    *(uint8_t*)0x7fff001fef9c = t428;
    *(uint8_t*)0x7fff001fef9b = t429;
    *(uint8_t*)0x7fff001fef9a = t430;
    *(uint8_t*)0x7fff001fef99 = t431;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t432;
    *(uint8_t*)0x7fff001fefb6 = t433;
    *(uint8_t*)0x7fff001fefb5 = t434;
    *(uint8_t*)0x7fff001fefb4 = t435;
    *(uint8_t*)0x7fff001fefb3 = t436;
    *(uint8_t*)0x7fff001fefb2 = t437;
    *(uint8_t*)0x7fff001fefb1 = t438;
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

    // 0x140409821: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141cc5a9f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141cc5ab0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141dd9497: push rbp
    *(uint8_t*)0x7fff001fee37 = t411;
    *(uint8_t*)0x7fff001fee36 = t412;
    *(uint8_t*)0x7fff001fee35 = t413;
    *(uint8_t*)0x7fff001fee34 = t414;
    *(uint8_t*)0x7fff001fee33 = t415;
    *(uint8_t*)0x7fff001fee32 = t416;
    *(uint8_t*)0x7fff001fee31 = t417;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141dd94aa: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x141dd94d8: cmp r13, rax
    *(bytes<0>*)<sym> = 0x684f9534e815c62d;

    // 0x141dd94db: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141dd94eb: cmp r13, rax
    *(bytes<0>*)<sym> = 0x684f9534e815c62e;

    // 0x141dd94f2: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2849;

    // 0x141dd9529: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2448ac65137a5b0a;

    // 0x141dd952f: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2929;

    // 0x141dd953f: cmp r13, rax
    *(bytes<0>*)<sym> = 0xbff1b34e93bfeaa;

    // 0x141dd9545: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2959;

    // 0x141dd95a9: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t439;
    *(uint8_t*)0x7fff001fecbe = t440;
    *(uint8_t*)0x7fff001fecbd = t441;
    *(uint8_t*)0x7fff001fecbc = t442;
    *(uint8_t*)0x7fff001fecbb = t443;
    *(uint8_t*)0x7fff001fecba = t444;
    *(uint8_t*)0x7fff001fecb9 = t445;
    *(uint64_t*)0x7fff001fecb8 = v3076;

    // 0x141dd95be: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t446;
    *(uint8_t*)0x7fff001fedfe = t447;
    *(uint8_t*)0x7fff001fedfd = t448;
    *(uint8_t*)0x7fff001fedfc = t449;
    *(uint8_t*)0x7fff001fedfb = t450;
    *(uint8_t*)0x7fff001fedfa = t451;
    *(uint8_t*)0x7fff001fedf9 = t452;
    *(uint64_t*)0x7fff001fedf8 = v3091;

    // 0x141dd95c7: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t453;
    *(uint8_t*)0x7fff001fedd6 = t454;
    *(uint8_t*)0x7fff001fedd5 = t455;
    *(uint8_t*)0x7fff001fedd4 = t456;
    *(uint8_t*)0x7fff001fedd3 = t457;
    *(uint8_t*)0x7fff001fedd2 = t458;
    *(uint8_t*)0x7fff001fedd1 = t459;
    *(uint64_t*)0x7fff001fedd0 = v3106;

    // 0x141dd95d9: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t460;
    *(uint8_t*)0x7fff001fee0e = t461;
    *(uint8_t*)0x7fff001fee0d = t462;
    *(uint8_t*)0x7fff001fee0c = t463;
    *(uint8_t*)0x7fff001fee0b = t464;
    *(uint8_t*)0x7fff001fee0a = t465;
    *(uint8_t*)0x7fff001fee09 = t466;
    *(uint64_t*)0x7fff001fee08 = v3121;

    // 0x141dd95ed: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3145;

    // 0x141dd95f4: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x141dd9602: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v3027;

    // 0x141dd962e: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0xdc;
    *(uint8_t*)0x7fff001fecfe = 0xd;
    *(uint8_t*)0x7fff001fecfd = 0x5;
    *(uint8_t*)0x7fff001fecfc = 0x7a;
    *(uint8_t*)0x7fff001fecfb = 0xfb;
    *(uint8_t*)0x7fff001fecfa = 0x3a;
    *(uint8_t*)0x7fff001fecf9 = 0xd2;
    *(uint64_t*)0x7fff001fecf8 = v3072;

    // 0x141dd9642: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x3c;
    *(uint8_t*)0x7fff001fed06 = 0xe1;
    *(uint8_t*)0x7fff001fed05 = 0x4d;
    *(uint8_t*)0x7fff001fed04 = 0xa;
    *(uint8_t*)0x7fff001fed03 = 0x35;
    *(uint8_t*)0x7fff001fed02 = 0x3d;
    *(uint8_t*)0x7fff001fed01 = 0xd8;
    *(uint64_t*)0x7fff001fed00 = v3249;

    // 0x141dd9649: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x141dd9688: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x7acf6d09439010fe;

    // 0x141dd968e: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3346;

    // 0x141dd9692: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141dd9708: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x13333430f5b87033;

    // 0x141dd970e: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x141dd971b: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3369;

    // 0x141dd9744: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xe5;
    *(uint8_t*)0x7fff001fed16 = 0x6a;
    *(uint8_t*)0x7fff001fed15 = 0xe1;
    *(uint8_t*)0x7fff001fed14 = 0x45;
    *(uint8_t*)0x7fff001fed13 = 0xa8;
    *(uint8_t*)0x7fff001fed12 = 0xc9;
    *(uint8_t*)0x7fff001fed11 = 0x79;
    *(uint64_t*)0x7fff001fed10 = v3465;

    // 0x141dd9757: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6f02fa15fc99b11e;

    // 0x141dd975d: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3599;

    // 0x141dd979c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xb3b8832b8821e019;

    // 0x141dd97a2: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x141dd980c: mov byte ptr [rbp - 0xa], r15b
    *(uint8_t*)0x7fff001fee26 = 0x30;

    // 0x141dd981d: cmp rax, rcx
    *(bytes<0>*)<sym> = t467;

    // 0x141dd9824: mov byte ptr [rbp - 6], r10b
    *(uint8_t*)0x7fff001fee2a = t468;
    *(uint8_t*)0x7fff001fee2a = t468;

    // 0x141dd9832: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t469;
    *(uint8_t*)0x7fff001fed36 = t470;
    *(uint8_t*)0x7fff001fed35 = t471;
    *(uint8_t*)0x7fff001fed34 = t472;
    *(uint8_t*)0x7fff001fed33 = t473;
    *(uint8_t*)0x7fff001fed32 = t474;
    *(uint8_t*)0x7fff001fed31 = t475;
    *(uint64_t*)0x7fff001fed30 = v3696;

    // 0x141dd985e: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t476;
    *(uint8_t*)0x7fff001fed2e = t477;
    *(uint8_t*)0x7fff001fed2d = t478;
    *(uint8_t*)0x7fff001fed2c = t479;
    *(uint8_t*)0x7fff001fed2b = t480;
    *(uint8_t*)0x7fff001fed2a = t481;
    *(uint8_t*)0x7fff001fed29 = t482;
    *(uint64_t*)0x7fff001fed28 = v3796;

    // 0x141dd986f: cmp rsi, rax
    *(bytes<0>*)<sym> = t483;

    // 0x141dd9875: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = t484;
    *(uint8_t*)0x7fff001fee2b = t484;

    // 0x141dd98ae: cmp rsi, rax
    *(bytes<0>*)<sym> = t485;

    // 0x141dd98b5: mov byte ptr [rbp - 7], dil
    *(uint8_t*)0x7fff001fee29 = t486;
    *(uint8_t*)0x7fff001fee29 = t486;

    // 0x141dd98e2: xor edx, esi
    *(bytes<0>*)<sym> = t487;

    // 0x141dd98e4: imul eax, edx
    *(bytes<0>*)<sym> = t488;

    // 0x141dd990c: xor esi, r9d
    *(bytes<0>*)<sym> = t489;

    // 0x141dd990f: imul edx, esi
    *(bytes<0>*)<sym> = t490;

    // 0x141dd9912: xor edx, eax
    *(bytes<0>*)<sym> = t491;

    // 0x141dd9916: xor eax, 0xf1fe51d7
    *(bytes<0>*)<sym> = t492;

    // 0x141dd991b: xor edx, 0xaa2a986a
    *(bytes<0>*)<sym> = t493;

    // 0x141dd9921: add edx, 0xe0d3995
    *(bytes<0>*)<sym> = t494;

    // 0x141dd9927: imul edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t495;

    // 0x141dd992b: lea esi, [rax + rdx]
    *(bytes<0>*)<sym> = t496;

    // 0x141dd992e: add esi, 0x14071183
    *(bytes<0>*)<sym> = t497;

    // 0x141dd9934: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t498;
    *(uint8_t*)0x7fff001fecf6 = t499;
    *(uint8_t*)0x7fff001fecf5 = t500;
    *(uint8_t*)0x7fff001fecf4 = t501;
    *(uint8_t*)0x7fff001fecf3 = t502;
    *(uint8_t*)0x7fff001fecf2 = t503;
    *(uint8_t*)0x7fff001fecf1 = t504;
    *(uint64_t*)0x7fff001fecf0 = v4156;

    // 0x141dd994e: mov eax, edi
    *(bytes<0>*)<sym> = t505;

    // 0x141dd9955: movzx eax, al
    *(bytes<0>*)<sym> = t506;
    *(bytes<0>*)<sym> = t507;

    // 0x141dd9958: and eax, edx
    *(bytes<0>*)<sym> = t508;

    // 0x141dd995a: or eax, ecx
    *(bytes<0>*)<sym> = t509;

    // 0x141dd997a: mov edx, ebx
    *(bytes<0>*)<sym> = t510;

    // 0x141dd9984: mov byte ptr [rbp - 9], r15b
    *(uint8_t*)0x7fff001fee27 = 0x30;

    // 0x141dd99c5: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t511;
    *(uint8_t*)0x7fff001fece6 = t512;
    *(uint8_t*)0x7fff001fece5 = t513;
    *(uint8_t*)0x7fff001fece4 = t514;
    *(uint8_t*)0x7fff001fece3 = t515;
    *(uint8_t*)0x7fff001fece2 = t516;
    *(uint8_t*)0x7fff001fece1 = t517;
    *(uint64_t*)0x7fff001fece0 = v4350;

    // 0x141dd99dc: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t518;
    *(uint8_t*)0x7fff001fecde = t519;
    *(uint8_t*)0x7fff001fecdd = t520;
    *(uint8_t*)0x7fff001fecdc = t521;
    *(uint8_t*)0x7fff001fecdb = t522;
    *(uint8_t*)0x7fff001fecda = t523;
    *(uint8_t*)0x7fff001fecd9 = t524;
    *(uint64_t*)0x7fff001fecd8 = v4373;

    // 0x141dd99f0: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t525;
    *(uint8_t*)0x7fff001fecc6 = t526;
    *(uint8_t*)0x7fff001fecc5 = t527;
    *(uint8_t*)0x7fff001fecc4 = t528;
    *(uint8_t*)0x7fff001fecc3 = t529;
    *(uint8_t*)0x7fff001fecc2 = t530;
    *(uint8_t*)0x7fff001fecc1 = t531;
    *(uint64_t*)0x7fff001fecc0 = v4394;

    // 0x141dd99fb: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x45;
    *(uint8_t*)0x7fff001fed56 = 0xa9;
    *(uint8_t*)0x7fff001fed55 = 0x17;
    *(uint8_t*)0x7fff001fed54 = 0xf5;
    *(uint8_t*)0x7fff001fed53 = 0x96;
    *(uint8_t*)0x7fff001fed52 = 0x82;
    *(uint8_t*)0x7fff001fed51 = 0xa9;
    *(uint64_t*)0x7fff001fed50 = v4413;

    // 0x141dd9a0a: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x40;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x3d;
    *(uint64_t*)0x7fff001fecb0 = v4426;

    // 0x141dd9a19: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t532;
    *(uint8_t*)0x7fff001fed7e = t533;
    *(uint8_t*)0x7fff001fed7d = t534;
    *(uint8_t*)0x7fff001fed7c = t535;
    *(uint8_t*)0x7fff001fed7b = t536;
    *(uint8_t*)0x7fff001fed7a = t537;
    *(uint8_t*)0x7fff001fed79 = t538;
    *(uint64_t*)0x7fff001fed78 = v4439;

    // 0x141dd9a28: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t539;
    *(uint8_t*)0x7fff001fecee = t540;
    *(uint8_t*)0x7fff001feced = t541;
    *(uint8_t*)0x7fff001fecec = t542;
    *(uint8_t*)0x7fff001feceb = t543;
    *(uint8_t*)0x7fff001fecea = t544;
    *(uint8_t*)0x7fff001fece9 = t545;
    *(uint64_t*)0x7fff001fece8 = v4452;

    // 0x141dd9a37: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4465;

    // 0x141dd9a46: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t546;
    *(uint8_t*)0x7fff001fed5e = t547;
    *(uint8_t*)0x7fff001fed5d = t548;
    *(uint8_t*)0x7fff001fed5c = t549;
    *(uint8_t*)0x7fff001fed5b = t550;
    *(uint8_t*)0x7fff001fed5a = t551;
    *(uint8_t*)0x7fff001fed59 = t552;
    *(uint64_t*)0x7fff001fed58 = v4478;

    // 0x141dd9a67: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4497;

    // 0x141dd9a9f: cmp r9, r8
    *(bytes<0>*)<sym> = v4531;

    // 0x141dd9aa2: adc eax, esi
    *(bytes<0>*)<sym> = t553;

    // 0x141dd9b02: cmp r11, r9
    *(bytes<0>*)<sym> = 0x2448ac65137a5b09;

    // 0x141dd9b44: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4725;

    // 0x141dd9b5e: cmp rcx, rdi
    *(bytes<0>*)<sym> = v4755;

    // 0x141dd9b61: adc edx, esi
    *(bytes<0>*)<sym> = t554;

    // 0x141dd9bb6: lea esi, [rax + r13]
    *(bytes<0>*)<sym> = t555;

    // 0x141dd9bcc: and r8d, ebx
    *(bytes<0>*)<sym> = t556;

    // 0x141dd9bcf: and esi, ebx
    *(bytes<0>*)<sym> = t556;

    // 0x141dd9bd9: mov ebx, r13d
    *(bytes<0>*)<sym> = t555;

    // 0x141dd9bdc: shr ebx, 0x14
    *(bytes<0>*)<sym> = t557;

    // 0x141dd9be2: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dd9be9: cmp r8d, r9d
    *(bytes<0>*)<sym> = v4942;

    // 0x141dd9bef: sub ebx, edi
    *(bytes<0>*)<sym> = t558;

    // 0x141dd9bf1: shl ebx, 0x14
    *(bytes<0>*)<sym> = t559;

    // 0x141dd9bf4: or ebx, esi
    *(bytes<0>*)<sym> = t560;

    // 0x141dd9bfc: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dd9c02: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5060;

    // 0x141dd9c10: sub eax, ebx
    *(bytes<0>*)<sym> = t561;

    // 0x141dd9c16: add eax, ebx
    *(bytes<0>*)<sym> = t562;

    // 0x141dd9c18: mov dword ptr [rcx + rdx], eax
    *(uint8_t*)0x7fff001fed73 = t563;
    *(uint8_t*)0x7fff001fed72 = t564;
    *(uint8_t*)0x7fff001fed71 = t565;
    *(uint32_t*)0x7fff001fed70 = v5100;

    // 0x141dd9ce0: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t566;
    *(uint8_t*)0x7fff001fed9e = t567;
    *(uint8_t*)0x7fff001fed9d = t568;
    *(uint8_t*)0x7fff001fed9c = t569;
    *(uint8_t*)0x7fff001fed9b = t570;
    *(uint8_t*)0x7fff001fed9a = t571;
    *(uint8_t*)0x7fff001fed99 = t572;
    *(uint64_t*)0x7fff001fed98 = v5246;

    // 0x141dd9cfc: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t573;
    *(uint8_t*)0x7fff001fed0e = t574;
    *(uint8_t*)0x7fff001fed0d = t575;
    *(uint8_t*)0x7fff001fed0c = t576;
    *(uint8_t*)0x7fff001fed0b = t577;
    *(uint8_t*)0x7fff001fed0a = t578;
    *(uint8_t*)0x7fff001fed09 = t579;
    *(uint64_t*)0x7fff001fed08 = v5362;

    // 0x141dd9d42: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t580;
    *(uint8_t*)0x7fff001fed26 = t581;
    *(uint8_t*)0x7fff001fed25 = t582;
    *(uint8_t*)0x7fff001fed24 = t583;
    *(uint8_t*)0x7fff001fed23 = t584;
    *(uint8_t*)0x7fff001fed22 = t585;
    *(uint8_t*)0x7fff001fed21 = t586;
    *(uint64_t*)0x7fff001fed20 = v5442;

    // 0x141dd9d51: and ecx, eax
    *(bytes<0>*)<sym> = t587;

    // 0x141dd9d5a: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t588;
    *(uint8_t*)0x7fff001fedee = t589;
    *(uint8_t*)0x7fff001feded = t590;
    *(uint8_t*)0x7fff001fedec = t591;
    *(uint8_t*)0x7fff001fedeb = t592;
    *(uint8_t*)0x7fff001fedea = t593;
    *(uint8_t*)0x7fff001fede9 = t594;
    *(uint64_t*)0x7fff001fede8 = v5465;

    // 0x141dd9d8e: mov qword ptr [rcx + r9], rdx
    *(uint8_t*)0x7fff001fed77 = t595;
    *(uint8_t*)0x7fff001fed76 = t596;
    *(uint8_t*)0x7fff001fed75 = t597;
    *(uint8_t*)0x7fff001fed74 = t598;
    *(uint8_t*)0x7fff001fed73 = t599;
    *(uint8_t*)0x7fff001fed72 = t600;
    *(uint8_t*)0x7fff001fed71 = t601;
    *(uint64_t*)0x7fff001fed70 = v5532;

    // 0x141dd9d9c: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0xfa;
    *(uint8_t*)0x7fff001fed6e = 0xf9;
    *(uint8_t*)0x7fff001fed6d = 0xd;
    *(uint8_t*)0x7fff001fed6c = 0xd5;
    *(uint8_t*)0x7fff001fed6b = 0x99;
    *(uint8_t*)0x7fff001fed6a = 0x75;
    *(uint8_t*)0x7fff001fed69 = 0xe;
    *(uint64_t*)0x7fff001fed68 = v4827;

    // 0x141dd9dda: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t602;
    *(uint8_t*)0x7fff001fedae = t603;
    *(uint8_t*)0x7fff001fedad = t604;
    *(uint8_t*)0x7fff001fedac = t605;
    *(uint8_t*)0x7fff001fedab = t606;
    *(uint8_t*)0x7fff001fedaa = t607;
    *(uint8_t*)0x7fff001feda9 = t608;
    *(uint64_t*)0x7fff001feda8 = v5634;

    // 0x141dd9e12: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t609;
    *(uint8_t*)0x7fff001fedb6 = t610;
    *(uint8_t*)0x7fff001fedb5 = t611;
    *(uint8_t*)0x7fff001fedb4 = t612;
    *(uint8_t*)0x7fff001fedb3 = t613;
    *(uint8_t*)0x7fff001fedb2 = t614;
    *(uint8_t*)0x7fff001fedb1 = t615;
    *(uint64_t*)0x7fff001fedb0 = v5702;

    // 0x141dd9e24: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v5719;

    // 0x141dd9e4b: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5753;

    // 0x141dd9e55: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x141dd9e63: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5787;

    // 0x141dd9e7e: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5819;

    // 0x141dd9ec8: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dd9ed0: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dd9efe: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dd9f10: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dd9f61: cmp qword ptr [rbp - 0x90], r9
    *(bytes<0>*)<sym> = v5753;

    // 0x141dd9f6c: cmp r14, r9
    *(bytes<0>*)<sym> = v5837;

    // 0x141dd9f91: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dd9fa0: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dd9fcd: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x1c;
    *(uint8_t*)0x7fff001feda6 = 0x18;
    *(uint8_t*)0x7fff001feda5 = 0xdc;
    *(uint8_t*)0x7fff001feda4 = 0x85;
    *(uint8_t*)0x7fff001feda3 = 0x17;
    *(uint8_t*)0x7fff001feda2 = 0xcf;
    *(uint8_t*)0x7fff001feda1 = 0x9c;
    *(uint64_t*)0x7fff001feda0 = v6344;

    // 0x141dda002: cmp rcx, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dda014: mov qword ptr [rsi + rdx], r10
    *(uint8_t*)0x7fff001ff00f = 0x1c;
    *(uint8_t*)0x7fff001ff00e = 0x18;
    *(uint8_t*)0x7fff001ff00d = 0xdc;
    *(uint8_t*)0x7fff001ff00c = 0x85;
    *(uint8_t*)0x7fff001ff00b = 0x17;
    *(uint8_t*)0x7fff001ff00a = 0xcf;
    *(uint8_t*)0x7fff001ff009 = 0x9c;
    *(uint64_t*)0x7fff001ff008 = v6374;

    // 0x141dda0ab: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t616;
    *(uint8_t*)0x7fff001fed9e = t617;
    *(uint8_t*)0x7fff001fed9d = t618;
    *(uint8_t*)0x7fff001fed9c = t619;
    *(uint8_t*)0x7fff001fed9b = t620;
    *(uint8_t*)0x7fff001fed9a = t621;
    *(uint8_t*)0x7fff001fed99 = t622;
    *(uint64_t*)0x7fff001fed98 = v6594;

    // 0x141dda120: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x36;
    *(uint8_t*)0x7fff001fedb6 = 0xd6;
    *(uint8_t*)0x7fff001fedb5 = 0xe5;
    *(uint8_t*)0x7fff001fedb4 = 0x60;
    *(uint8_t*)0x7fff001fedb3 = 0x3;
    *(uint8_t*)0x7fff001fedb2 = 0x77;
    *(uint8_t*)0x7fff001fedb1 = 0xbc;
    *(uint64_t*)0x7fff001fedb0 = v6727;

    // 0x141dda13b: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x4f;
    *(uint8_t*)0x7fff001fedae = 0x46;
    *(uint8_t*)0x7fff001fedad = 0x7e;
    *(uint8_t*)0x7fff001fedac = 0x4;
    *(uint8_t*)0x7fff001fedab = 0x32;
    *(uint8_t*)0x7fff001fedaa = 0x21;
    *(uint8_t*)0x7fff001feda9 = 0xbb;
    *(uint64_t*)0x7fff001feda8 = v6767;

    // 0x141dda194: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x9e;
    *(uint8_t*)0x7fff001fedbe = 0x5e;
    *(uint8_t*)0x7fff001fedbd = 0xf8;
    *(uint8_t*)0x7fff001fedbc = 0x5f;
    *(uint8_t*)0x7fff001fedbb = 0x77;
    *(uint8_t*)0x7fff001fedba = 0x8f;
    *(uint8_t*)0x7fff001fedb9 = 0x15;
    *(uint64_t*)0x7fff001fedb8 = v6871;

    // 0x141dda1b9: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6917;

    // 0x141dda223: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x6f;
    *(uint8_t*)0x7fff001fed8e = 0x53;
    *(uint8_t*)0x7fff001fed8d = 0x30;
    *(uint8_t*)0x7fff001fed8c = 0xa1;
    *(uint8_t*)0x7fff001fed8b = 0x52;
    *(uint8_t*)0x7fff001fed8a = 0xf1;
    *(uint8_t*)0x7fff001fed89 = 0x23;
    *(uint64_t*)0x7fff001fed88 = v7029;

    // 0x141dda247: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6971;

    // 0x141dda262: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7120;

    // 0x141dda2af: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7215;

    // 0x141dda2d3: mov r8d, ecx
    *(bytes<0>*)<sym> = t623;

    // 0x141dda309: movzx ecx, r8b
    *(bytes<0>*)<sym> = t624;
    *(bytes<0>*)<sym> = t625;

    // 0x141dda30d: and ecx, r9d
    *(bytes<0>*)<sym> = t626;

    // 0x141dda321: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t627;
    *(uint8_t*)0x7fff001fedde = t628;
    *(uint8_t*)0x7fff001feddd = t629;
    *(uint8_t*)0x7fff001feddc = t630;
    *(uint8_t*)0x7fff001feddb = t631;
    *(uint8_t*)0x7fff001fedda = t632;
    *(uint8_t*)0x7fff001fedd9 = t633;
    *(uint64_t*)0x7fff001fedd8 = v7353;

    // 0x141dda35a: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7429;

    // 0x141dda378: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t634;
    *(uint8_t*)0x7fff001fed96 = t635;
    *(uint8_t*)0x7fff001fed95 = t636;
    *(uint8_t*)0x7fff001fed94 = t637;
    *(uint8_t*)0x7fff001fed93 = t638;
    *(uint8_t*)0x7fff001fed92 = t639;
    *(uint8_t*)0x7fff001fed91 = t640;
    *(uint64_t*)0x7fff001fed90 = v7340;

    // 0x141dda382: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t641;
    *(uint8_t*)0x7fff001fee1e = t642;
    *(uint8_t*)0x7fff001fee1d = t643;
    *(uint8_t*)0x7fff001fee1c = t644;
    *(uint8_t*)0x7fff001fee1b = t645;
    *(uint8_t*)0x7fff001fee1a = t646;
    *(uint8_t*)0x7fff001fee19 = t647;
    *(uint64_t*)0x7fff001fee18 = v7491;

    // 0x141dda3a7: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t648;
    *(uint8_t*)0x7fff001fedee = t649;
    *(uint8_t*)0x7fff001feded = t650;
    *(uint8_t*)0x7fff001fedec = t651;
    *(uint8_t*)0x7fff001fedeb = t592;
    *(uint8_t*)0x7fff001fedea = t593;
    *(uint8_t*)0x7fff001fede9 = t594;
    *(uint64_t*)0x7fff001fede8 = v6900;

    // 0x141dda3de: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7563;

    // 0x141dda477: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t652;
    *(uint8_t*)0x7fff001fedd6 = t653;
    *(uint8_t*)0x7fff001fedd5 = t654;
    *(uint8_t*)0x7fff001fedd4 = t655;
    *(uint8_t*)0x7fff001fedd3 = t656;
    *(uint8_t*)0x7fff001fedd2 = t657;
    *(uint8_t*)0x7fff001fedd1 = t658;
    *(uint64_t*)0x7fff001fedd0 = v7791;

    // 0x141dda499: imul ecx, r9d
    *(bytes<0>*)<sym> = t659;

    // 0x141dda49d: add ecx, eax
    *(bytes<0>*)<sym> = t660;

    // 0x141dda49f: add ecx, 0x48b3b17b
    *(bytes<0>*)<sym> = t661;

    // 0x141dda581: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t662;
    *(uint8_t*)0x7fff001fedfe = t663;
    *(uint8_t*)0x7fff001fedfd = t664;
    *(uint8_t*)0x7fff001fedfc = t665;
    *(uint8_t*)0x7fff001fedfb = t666;
    *(uint8_t*)0x7fff001fedfa = t667;
    *(uint8_t*)0x7fff001fedf9 = t668;
    *(uint64_t*)0x7fff001fedf8 = v8126;

    // 0x141dda65c: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t669;
    *(uint8_t*)0x7fff001fed7e = t670;
    *(uint8_t*)0x7fff001fed7d = t671;
    *(uint8_t*)0x7fff001fed7c = t672;
    *(uint8_t*)0x7fff001fed7b = t673;
    *(uint8_t*)0x7fff001fed7a = t674;
    *(uint8_t*)0x7fff001fed79 = t675;
    *(uint64_t*)0x7fff001fed78 = v8373;

    // 0x141dda788: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t676;
    *(uint8_t*)0x7fff001fee46 = t677;
    *(uint8_t*)0x7fff001fee45 = t678;
    *(uint8_t*)0x7fff001fee44 = t679;
    *(uint8_t*)0x7fff001fee43 = t680;
    *(uint8_t*)0x7fff001fee42 = t681;
    *(uint8_t*)0x7fff001fee41 = t682;
    *(uint64_t*)0x7fff001fee40 = v8722;

    // 0x141dda790: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t683;
    *(uint8_t*)0x7fff001fee4e = t684;
    *(uint8_t*)0x7fff001fee4d = t685;
    *(uint8_t*)0x7fff001fee4c = t686;
    *(uint8_t*)0x7fff001fee4b = t687;
    *(uint8_t*)0x7fff001fee4a = t688;
    *(uint8_t*)0x7fff001fee49 = t689;
    *(uint64_t*)0x7fff001fee48 = v8735;

    // 0x141dda799: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t690;
    *(uint8_t*)0x7fff001fee76 = t691;
    *(uint8_t*)0x7fff001fee75 = t692;
    *(uint8_t*)0x7fff001fee74 = t693;
    *(uint8_t*)0x7fff001fee73 = t694;
    *(uint8_t*)0x7fff001fee72 = t695;
    *(uint8_t*)0x7fff001fee71 = t696;
    *(uint64_t*)0x7fff001fee70 = v8748;

    // 0x141dda79e: mov qword ptr [r12 + 0xa8], r10
    *(uint8_t*)0x7fff001feeef = t697;
    *(uint8_t*)0x7fff001feeee = t698;
    *(uint8_t*)0x7fff001feeed = t699;
    *(uint8_t*)0x7fff001feeec = t700;
    *(uint8_t*)0x7fff001feeeb = t701;
    *(uint8_t*)0x7fff001feeea = t702;
    *(uint8_t*)0x7fff001feee9 = t703;
    *(uint64_t*)0x7fff001feee8 = v8684;

    // 0x141dda7ad: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t704;
    *(uint8_t*)0x7fff001fef2e = t705;
    *(uint8_t*)0x7fff001fef2d = t706;
    *(uint8_t*)0x7fff001fef2c = t707;
    *(uint8_t*)0x7fff001fef2b = t708;
    *(uint8_t*)0x7fff001fef2a = t709;
    *(uint8_t*)0x7fff001fef29 = t710;
    *(uint64_t*)0x7fff001fef28 = v8772;

    // 0x141dda7b5: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t711;
    *(uint8_t*)0x7fff001fef36 = t712;
    *(uint8_t*)0x7fff001fef35 = t713;
    *(uint8_t*)0x7fff001fef34 = t714;
    *(uint8_t*)0x7fff001fef33 = t715;
    *(uint8_t*)0x7fff001fef32 = t716;
    *(uint8_t*)0x7fff001fef31 = t717;
    *(uint64_t*)0x7fff001fef30 = v8659;

    // 0x141dda7c1: and esi, ecx
    *(bytes<0>*)<sym> = t718;

    // 0x141dda7d8: mov qword ptr [r12 + 0x128], r13
    *(uint8_t*)0x7fff001fef6f = t719;
    *(uint8_t*)0x7fff001fef6e = t720;
    *(uint8_t*)0x7fff001fef6d = t721;
    *(uint8_t*)0x7fff001fef6c = t722;
    *(uint8_t*)0x7fff001fef6b = t723;
    *(uint8_t*)0x7fff001fef6a = t724;
    *(uint8_t*)0x7fff001fef69 = t725;
    *(uint64_t*)0x7fff001fef68 = v8826;

    // 0x141dda865: mov qword ptr [r12 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t726;
    *(uint8_t*)0x7fff001fef96 = t727;
    *(uint8_t*)0x7fff001fef95 = t728;
    *(uint8_t*)0x7fff001fef94 = t729;
    *(uint8_t*)0x7fff001fef93 = t730;
    *(uint8_t*)0x7fff001fef92 = t731;
    *(uint8_t*)0x7fff001fef91 = t732;
    *(uint64_t*)0x7fff001fef90 = v8970;

    // 0x141dda893: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9012;

    // 0x141dda89b: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8999;

    // 0x141dda970: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t733;
    *(uint8_t*)0x7fff001fefb6 = t734;
    *(uint8_t*)0x7fff001fefb5 = t735;
    *(uint8_t*)0x7fff001fefb4 = t736;
    *(uint8_t*)0x7fff001fefb3 = t737;
    *(uint8_t*)0x7fff001fefb2 = t738;
    *(uint8_t*)0x7fff001fefb1 = t739;
    *(uint64_t*)0x7fff001fefb0 = v9256;

    // 0x141dda9fe: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t740;
    *(uint8_t*)0x7fff001fefde = t741;
    *(uint8_t*)0x7fff001fefdd = t742;
    *(uint8_t*)0x7fff001fefdc = t743;
    *(uint8_t*)0x7fff001fefdb = t744;
    *(uint8_t*)0x7fff001fefda = t745;
    *(uint8_t*)0x7fff001fefd9 = t746;
    *(uint64_t*)0x7fff001fefd8 = v9421;

    // 0x1403d2136: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x21;
    *(uint64_t*)0x7fff001fee38 = 0x1403d213b;

    // 0x1403d2143: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x21;
    *(uint64_t*)0x7fff001feff8 = 0x1403d2147;

    // 0x1c18dc8517cf9ceb: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t747;
    *(uint8_t*)0x1c18dc8517cf9ceb = t747;

    // 0x1c18dc8517cf9ced: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t748;
    *(uint8_t*)0x1c18dc8517cf9ceb = t748;

    // 0x1c18dc8517cf9cef: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t749;
    *(uint8_t*)0x1c18dc8517cf9ceb = t749;

    // 0x1c18dc8517cf9cf1: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t750;
    *(uint8_t*)0x1c18dc8517cf9ceb = t750;

    // 0x1c18dc8517cf9cf3: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t751;
    *(uint8_t*)0x1c18dc8517cf9ceb = t751;

    // 0x1c18dc8517cf9cf5: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t752;
    *(uint8_t*)0x1c18dc8517cf9ceb = t752;

    // 0x1c18dc8517cf9cf7: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t753;
    *(uint8_t*)0x1c18dc8517cf9ceb = t753;

    // 0x1c18dc8517cf9cf9: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t754;
    *(uint8_t*)0x1c18dc8517cf9ceb = t754;

    // 0x1c18dc8517cf9cfb: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t755;
    *(uint8_t*)0x1c18dc8517cf9ceb = t755;

    // 0x1c18dc8517cf9cfd: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t756;
    *(uint8_t*)0x1c18dc8517cf9ceb = t756;

    // 0x1c18dc8517cf9cff: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t757;
    *(uint8_t*)0x1c18dc8517cf9ceb = t757;

    // 0x1c18dc8517cf9d01: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t758;
    *(uint8_t*)0x1c18dc8517cf9ceb = t758;

    // 0x1c18dc8517cf9d03: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t759;
    *(uint8_t*)0x1c18dc8517cf9ceb = t759;

    // 0x1c18dc8517cf9d05: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t760;
    *(uint8_t*)0x1c18dc8517cf9ceb = t760;

    // 0x1c18dc8517cf9d07: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t761;
    *(uint8_t*)0x1c18dc8517cf9ceb = t761;

    // 0x1c18dc8517cf9d09: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t762;
    *(uint8_t*)0x1c18dc8517cf9ceb = t762;

    // 0x1c18dc8517cf9d0b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t763;
    *(uint8_t*)0x1c18dc8517cf9ceb = t763;

    // 0x1c18dc8517cf9d0d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t764;
    *(uint8_t*)0x1c18dc8517cf9ceb = t764;

    // 0x1c18dc8517cf9d0f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t765;
    *(uint8_t*)0x1c18dc8517cf9ceb = t765;

    // 0x1c18dc8517cf9d11: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t766;
    *(uint8_t*)0x1c18dc8517cf9ceb = t766;

    // 0x1c18dc8517cf9d13: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t767;
    *(uint8_t*)0x1c18dc8517cf9ceb = t767;

    // 0x1c18dc8517cf9d15: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t768;
    *(uint8_t*)0x1c18dc8517cf9ceb = t768;

    // 0x1c18dc8517cf9d17: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t769;
    *(uint8_t*)0x1c18dc8517cf9ceb = t769;

    // 0x1c18dc8517cf9d19: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t770;
    *(uint8_t*)0x1c18dc8517cf9ceb = t770;

    // 0x1c18dc8517cf9d1b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t771;
    *(uint8_t*)0x1c18dc8517cf9ceb = t771;

    // 0x1c18dc8517cf9d1d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t772;
    *(uint8_t*)0x1c18dc8517cf9ceb = t772;

    // 0x1c18dc8517cf9d1f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t773;
    *(uint8_t*)0x1c18dc8517cf9ceb = t773;

    // 0x1c18dc8517cf9d21: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t774;
    *(uint8_t*)0x1c18dc8517cf9ceb = t774;

    // 0x1c18dc8517cf9d23: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t775;
    *(uint8_t*)0x1c18dc8517cf9ceb = t775;

    // 0x1c18dc8517cf9d25: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t776;
    *(uint8_t*)0x1c18dc8517cf9ceb = t776;

    // 0x1c18dc8517cf9d27: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t777;
    *(uint8_t*)0x1c18dc8517cf9ceb = t777;

    // 0x1c18dc8517cf9d29: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t778;
    *(uint8_t*)0x1c18dc8517cf9ceb = t778;

    // 0x1c18dc8517cf9d2b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t779;
    *(uint8_t*)0x1c18dc8517cf9ceb = t779;

    // 0x1c18dc8517cf9d2d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t780;
    *(uint8_t*)0x1c18dc8517cf9ceb = t780;

    // 0x1c18dc8517cf9d2f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t781;
    *(uint8_t*)0x1c18dc8517cf9ceb = t781;

    // 0x1c18dc8517cf9d31: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t782;
    *(uint8_t*)0x1c18dc8517cf9ceb = t782;

    // 0x1c18dc8517cf9d33: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t783;
    *(uint8_t*)0x1c18dc8517cf9ceb = t783;

    // 0x1c18dc8517cf9d35: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t784;
    *(uint8_t*)0x1c18dc8517cf9ceb = t784;

    // 0x1c18dc8517cf9d37: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t785;
    *(uint8_t*)0x1c18dc8517cf9ceb = t785;

    // 0x1c18dc8517cf9d39: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t786;
    *(uint8_t*)0x1c18dc8517cf9ceb = t786;

    // 0x1c18dc8517cf9d3b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t787;
    *(uint8_t*)0x1c18dc8517cf9ceb = t787;

    // 0x1c18dc8517cf9d3d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t788;
    *(uint8_t*)0x1c18dc8517cf9ceb = t788;

    // 0x1c18dc8517cf9d3f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t789;
    *(uint8_t*)0x1c18dc8517cf9ceb = t789;
```
