# Devirtualized pseudocode — chain bdll_1803b3682

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b3682` |
| seed | `0xdb5811b48f6b0e1d` |
| insns_emulated | `1045` |
| expected_insns | `905` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 929 |
| raw mem_writes | 1281 |
| stmts after lifting | 2210 |
| constant-only writes before fold | 1157 |
| constant-only writes after fold  | 1157 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 642 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x1)
    t2 = (v3227 + v3362)
    t3 = (v3375 - v3245)
    t4 = (v3406 - v3391)
    t5 = (v3422 + v3414)
    t6 = (v3440 + v3391)
    t7 = (v3448 + v3458)
    t8 = (v3656 ^ v3654)
    t9 = (v3660 * v3654)
   t10 = (v3671 >> 0x3c)
   t11 = (v3680 >> 0x20)
   t12 = (v3682 >> (zext<64>(extract<7:0>(v3673)) & 0x3f))
   t13 = (v3689 ^ v3667)
   t14 = (v3705 ^ v3703)
   t15 = (v3709 * v3703)
   t16 = (v3720 >> 0x3c)
   t17 = (v3729 >> 0x20)
   t18 = (v3731 >> (zext<64>(extract<7:0>(v3722)) & 0x3f))
   t19 = (v3696 * v3654)
   t20 = (v3738 ^ v3716)
   t21 = (v3749 * v3703)
   t22 = (v3745 ^ v3756)
   t23 = (v3769 ^ v3767)
   t24 = (v3771 * v3767)
   t25 = (v3782 >> 0x3c)
   t26 = (v3791 >> 0x20)
   t27 = (v3793 >> (zext<64>(extract<7:0>(v3784)) & 0x3f))
   t28 = (v3807 + v3760)
   t29 = (v3800 ^ v3778)
   t30 = (v3817 * v3767)
   t31 = (v3824 ^ v3756)
   t32 = (v3835 ^ v3828)
   t33 = (v3846 ^ v3844)
   t34 = (v3859 * v3844)
   t35 = (v3870 >> 0x3c)
   t36 = (v3879 >> 0x20)
   t37 = (v3881 >> (zext<64>(extract<7:0>(v3872)) & 0x3f))
   t38 = (v3888 ^ v3866)
   t39 = (v3895 * v3844)
   t40 = (v3902 ^ v3756)
   t41 = (v3913 ^ v3906)
   t42 = (v3915 | v3837)
   t43 = concat(0x0, ((v3934 == 1) ? 0x1 : 0x0))
   t44 = (v3940 ^ v3938)
   t45 = (v3942 * v3938)
   t46 = (v3953 >> 0x3c)
   t47 = (v3962 >> 0x20)
   t48 = (v3964 >> (zext<64>(extract<7:0>(v3955)) & 0x3f))
   t49 = (v3971 ^ v3949)
   t50 = (v4049 * v3938)
   t51 = (v4056 ^ v3756)
   t52 = concat(0x0, ((v4075 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4081)
   t54 = (v4082 * v3809)
   t55 = (v4097 ^ v4095)
   t56 = (v4099 * v4095)
   t57 = (v4110 >> 0x3c)
   t58 = (v4119 >> 0x20)
   t59 = (v4121 >> (zext<64>(extract<7:0>(v4112)) & 0x3f))
   t60 = (v4128 ^ v4106)
   t61 = (v4144 ^ v4142)
   t62 = (v4146 * v4142)
   t63 = (v4157 >> 0x3c)
   t64 = (v4166 >> 0x20)
   t65 = (v4168 >> (zext<64>(extract<7:0>(v4159)) & 0x3f))
   t66 = (v4135 * v4095)
   t67 = (v4175 ^ v4153)
   t68 = (v4186 * v4142)
   t69 = (v4182 ^ v4193)
   t70 = (v4206 ^ v4204)
   t71 = (v4210 * v4204)
   t72 = (v4221 >> 0x3c)
   t73 = (v4230 >> 0x20)
   t74 = (v4232 >> (zext<64>(extract<7:0>(v4223)) & 0x3f))
   t75 = (v4246 ^ v4197)
   t76 = (v4239 ^ v4217)
   t77 = (v4255 * v4204)
   t78 = (v4262 ^ v4193)
   t79 = (v4273 ^ v4266)
   t80 = (v4306 - v4093)
   t81 = (v4308 + 0x230e5)
   t82 = (v4275 | v4248)
   t83 = concat(extract<63:8>(v4339), ((v4344 == 1) ? 0x1 : 0x0))
   t84 = (v4350 ^ v4348)
   t85 = (v4363 * v4348)
   t86 = (v4374 >> 0x3c)
   t87 = (v4383 >> 0x20)
   t88 = (v4385 >> (zext<64>(extract<7:0>(v4376)) & 0x3f))
   t89 = (v4392 ^ v4370)
   t90 = (v4416 * v4348)
   t91 = concat(0x0, (0x1 & ((v4344 == 1) ? 0x1 : 0x0)))
   t92 = (v4423 ^ v4193)
   t93 = concat(0x0, ((v4451 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v4458)
   t95 = zext<?>(v4461)
   t96 = (v4484 ^ v4482)
   t97 = (v4486 * v4482)
   t98 = (v4497 >> 0x3c)
   t99 = (v4506 >> 0x20)
  t100 = (v4508 >> (zext<64>(extract<7:0>(v4499)) & 0x3f))
  t101 = (v4515 ^ v4493)
  t102 = (v4522 * v4482)
  t103 = (v4529 ^ v4193)
  t104 = (v4335 + v4093)
  t105 = (v4533 - v4540)
  t106 = (v4556 + v4548)
  t107 = (v4558 * v4469)
  t108 = (v4566 + v4540)
  t109 = concat(extract<63:8>(v4193), 0x1)
  t110 = zext<?>(v4765)
  t111 = concat(extract<63:8>(v4766), 0x1)
  t112 = (v4775 - v4570)
  t113 = (v5004 - v4570)
  t114 = (v5011 - v4802)
  t115 = (v5031 ^ v5029)
  t116 = (v5033 * v5029)
  t117 = (v5044 >> 0x3c)
  t118 = (v5053 >> 0x20)
  t119 = (v5055 >> (zext<64>(extract<7:0>(v5046)) & 0x3f))
  t120 = (v5069 + v5021)
  t121 = (v5062 ^ v5040)
  t122 = (v5079 * v5029)
  t123 = (v5092 ^ v5090)
  t124 = (v5094 * v5090)
  t125 = (v5105 >> 0x3c)
  t126 = (v5114 >> 0x20)
  t127 = (v5116 >> (zext<64>(extract<7:0>(v5107)) & 0x3f))
  t128 = (v5123 ^ v5101)
  t129 = (v5130 * v5090)
  t130 = (v5137 ^ v5086)
  t131 = (v5148 ^ v5141)
  t132 = (v5159 ^ v5157)
  t133 = (v5161 * v5157)
  t134 = (v5172 >> 0x3c)
  t135 = (v5181 >> 0x20)
  t136 = (v5183 >> (zext<64>(extract<7:0>(v5174)) & 0x3f))
  t137 = (v5190 ^ v5168)
  t138 = (v5197 * v5157)
  t139 = (v5204 ^ v5086)
  t140 = (v5215 ^ v5208)
  t141 = (v5239 + v4570)
  t142 = (v5293 - v5274)
  t143 = (v5217 | v5150)
  t144 = concat(0x6f4be7, ((v5325 == 1) ? 0x1 : 0x0))
  t145 = (v5342 ^ v5329)
  t146 = (v5344 * v5329)
  t147 = (v5355 >> 0x3c)
  t148 = (v5364 >> 0x20)
  t149 = (v5366 >> (zext<64>(extract<7:0>(v5357)) & 0x3f))
  t150 = concat(0x6f4be7, (((v5325 == 1) ? 0x1 : 0x0) & 0x1))
  t151 = (v5373 ^ v5351)
  t152 = (v5387 * v5329)
  t153 = (v5394 ^ v5086)
  t154 = concat(0x0, ((v5413 == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v5420)
  t156 = zext<?>(v5423)
  t157 = (v4929 ^ v5444)
  t158 = (v5446 * v5444)
  t159 = (v5457 >> 0x3c)
  t160 = (v5466 >> 0x20)
  t161 = (v5468 >> (zext<64>(extract<7:0>(v5459)) & 0x3f))
  t162 = (v5475 ^ v5453)
  t163 = (v5482 * v5444)
  t164 = (v5489 ^ v5086)
  t165 = (v5511 - v4570)
  t166 = (v5513 - v5019)
  t167 = (v5529 - v5316)
  t168 = (v5547 + v5539)
  t169 = (v5549 * v5431)
  t170 = (v5557 + v5316)
  t171 = (v5274 + v5561)
  t172 = (v5624 - v5574)
  t173 = (v5984 - v4093)
  t174 = (v6005 + v5977)
  t175 = (v5977 - v6015)
  t176 = (v6017 - v5019)
  t177 = (v6033 - v5537)
  t178 = (v6041 - v5557)
  t179 = (v6049 - v5807)
  t180 = (v6065 + v6057)
  t181 = (v6015 + v6075)
  t182 = (v6077 + v5239)
  t183 = (v6085 + v5561)
  t184 = (v6093 + v5807)
  t185 = (v6101 + v6113)
  t186 = (v6142 - v4002)
  t187 = (v6152 + v6144)
  t188 = (v6211 - v6204)
  t189 = (v6221 + v6213)
  t190 = (v6175 | v6333)
  t191 = (v6347 | v6349)
  t192 = (v6349 | v5424)
  t193 = (v6223 * v6358)
  t194 = (v6365 + v6204)
  t195 = (v6400 - v6075)
  t196 = (v6392 + v6402)
  t197 = (v6410 * v6358)
  t198 = (v6007 - v6418)
  t199 = (v6454 + v6446)
  t200 = (v6331 | v4288)
  t201 = (v6473 * v6466)
  t202 = (v6466 * v6479)
  t203 = (v6485 + v6481)
  t204 = (v6481 - v6495)
  t205 = (v6518 + v6510)
  t206 = (v6520 * v6433)
  t207 = (v6510 - v6528)
  t208 = (v6551 + v6543)
  t209 = (v6543 - v6563)
  t210 = (v6575 + v6567)
  t211 = (v6577 + 0x24592)
  t212 = (v6593 - v6377)
  t213 = (v6646 + v4002)
  t214 = (v6684 - v6686)
  t215 = (v6696 + v6688)
  t216 = (v6351 | v5424)
  t217 = (v6698 * v6706)
  t218 = (v6717 - v6713)
  t219 = (v6733 + v6725)
  t220 = (v6713 + v6686)
  t221 = (v6751 + v6743)
  t222 = (v6753 + v6761)
  t223 = (v6784 - v6786)
  t224 = (v6796 + v6788)
  t225 = (v6798 * v6706)
  t226 = (v6812 - v6806)
  t227 = (v6830 + v6828)
  t228 = (v6806 + v6786)
  t229 = (v6848 + v6840)
  t230 = (v6850 + v6858)
  t231 = (v6890 - v6888)
  t232 = (v6892 + v6910)
  t233 = (v6881 * v6912)
  t234 = (v6902 - v6920)
  t235 = (v6924 + v6910)
  t236 = (v6340 * v6968)
  t237 = (v6982 - v6976)
  t238 = (v7000 + v6998)
  t239 = (v7002 * v7010)
  t240 = (v7010 | v6639)
  t241 = (v6912 - v6920)
  t242 = (v7023 - v6940)
  t243 = (v7031 * v7016)
  t244 = (v6920 + v3276)
  t245 = (v7043 + v6940)
  t246 = (v7051 + v7039)
  t247 = (v6968 - v6976)
  t248 = (v7078 - v7012)
  t249 = (v7098 + v6976)
  t250 = (v7106 + v7012)
  t251 = (v7122 + v7114)
  t252 = (v7124 + v7094)
  t253 = (v7151 + v6369)
  t254 = (v7192 + v7184)
  t255 = (v7194 + v6418)
  t256 = (v7218 + v7220)
  t257 = (v7222 + 0x1c4a0)
  t258 = (v7249 + v5493)
  t259 = (v7251 * v5424)
  t260 = (v7263 + v7259)
  t261 = (v6475 + v7180)
  t262 = (v7290 + v6495)
  t263 = (v7298 + v6528)
  t264 = (v7306 + v6563)
  t265 = (v7330 + v7322)
  t266 = (v7332 + v6123)
  t267 = (v7390 << 0x38)
  t268 = (v7522 | v7524)
  t269 = (v7540 * v7538)
  t270 = (v7546 >> 0x20)
  t271 = (v7555 >> 0x3c)
  t272 = (v7548 >> (zext<64>(extract<7:0>(v7557)) & 0x3f))
  t273 = zext<?>(v7571)
  t274 = (v7564 ^ v7542)
  t275 = (v7574 * v7538)
  t276 = (v7581 ^ v7531)
  t277 = (v7592 * v7585)
  t278 = -(v7594)
  t279 = (v7610 * v7585)
  t280 = -(v7612)
  t281 = (v7628 * v7585)
  t282 = -(v7630)
  t283 = (v7646 * v7585)
  t284 = (v7652 ^ v7531)
  t285 = (v7654 ^ v7648)
  t286 = (v7668 * v7585)
  t287 = (v7674 - v7670)
  t288 = (v7738 * v7736)
  t289 = (v7744 >> 0x20)
  t290 = (v7753 >> 0x3c)
  t291 = (v7746 >> (zext<64>(extract<7:0>(v7755)) & 0x3f))
  t292 = (v7762 ^ v7740)
  t293 = (v7769 * v7736)
  t294 = (v7776 ^ v7661)
  t295 = (v7787 * v7780)
  t296 = (v7793 ^ v7789)
  t297 = (v7802 * v7780)
  t298 = (v7808 ^ v7804)
  t299 = (v7817 * v7780)
  t300 = (v7823 ^ v7819)
  t301 = extract<63:56>(v2059)
  t302 = extract<55:48>(v2059)
  t303 = extract<47:40>(v2059)
  t304 = extract<39:32>(v2059)
  t305 = extract<31:24>(v2059)
  t306 = extract<23:16>(v2059)
  t307 = extract<15:8>(v2059)
  t308 = extract<63:56>(v2050)
  t309 = extract<55:48>(v2050)
  t310 = extract<47:40>(v2050)
  t311 = extract<39:32>(v2050)
  t312 = extract<31:24>(v2050)
  t313 = extract<23:16>(v2050)
  t314 = extract<15:8>(v2050)
  t315 = extract<63:56>(v2056)
  t316 = extract<55:48>(v2056)
  t317 = extract<47:40>(v2056)
  t318 = extract<39:32>(v2056)
  t319 = extract<31:24>(v2056)
  t320 = extract<23:16>(v2056)
  t321 = extract<15:8>(v2056)
  t322 = extract<63:56>(v2048)
  t323 = extract<55:48>(v2048)
  t324 = extract<47:40>(v2048)
  t325 = extract<39:32>(v2048)
  t326 = extract<31:24>(v2048)
  t327 = extract<23:16>(v2048)
  t328 = extract<15:8>(v2048)
  t329 = extract<63:56>(v2049)
  t330 = extract<55:48>(v2049)
  t331 = extract<47:40>(v2049)
  t332 = extract<39:32>(v2049)
  t333 = extract<31:24>(v2049)
  t334 = extract<23:16>(v2049)
  t335 = extract<15:8>(v2049)
  t336 = extract<63:56>(v2055)
  t337 = extract<55:48>(v2055)
  t338 = extract<47:40>(v2055)
  t339 = extract<39:32>(v2055)
  t340 = extract<31:24>(v2055)
  t341 = extract<23:16>(v2055)
  t342 = extract<15:8>(v2055)
  t343 = extract<63:56>(v2054)
  t344 = extract<55:48>(v2054)
  t345 = extract<47:40>(v2054)
  t346 = extract<39:32>(v2054)
  t347 = extract<31:24>(v2054)
  t348 = extract<23:16>(v2054)
  t349 = extract<15:8>(v2054)
  t350 = extract<63:56>(v2051)
  t351 = extract<55:48>(v2051)
  t352 = extract<47:40>(v2051)
  t353 = extract<39:32>(v2051)
  t354 = extract<31:24>(v2051)
  t355 = extract<23:16>(v2051)
  t356 = extract<15:8>(v2051)
  t357 = extract<63:56>(v2247)
  t358 = extract<55:48>(v2247)
  t359 = extract<47:40>(v2247)
  t360 = extract<39:32>(v2247)
  t361 = extract<31:24>(v2247)
  t362 = extract<23:16>(v2247)
  t363 = extract<15:8>(v2247)
  t364 = extract<63:56>(v2058)
  t365 = extract<55:48>(v2058)
  t366 = extract<47:40>(v2058)
  t367 = extract<39:32>(v2058)
  t368 = extract<31:24>(v2058)
  t369 = extract<23:16>(v2058)
  t370 = extract<15:8>(v2058)
  t371 = extract<63:56>(v2053)
  t372 = extract<55:48>(v2053)
  t373 = extract<47:40>(v2053)
  t374 = extract<39:32>(v2053)
  t375 = extract<31:24>(v2053)
  t376 = extract<23:16>(v2053)
  t377 = extract<15:8>(v2053)
  t378 = extract<63:56>(v2057)
  t379 = extract<55:48>(v2057)
  t380 = extract<47:40>(v2057)
  t381 = extract<39:32>(v2057)
  t382 = extract<31:24>(v2057)
  t383 = extract<23:16>(v2057)
  t384 = extract<15:8>(v2057)
  t385 = extract<63:56>(v3362)
  t386 = extract<55:48>(v3362)
  t387 = extract<47:40>(v3362)
  t388 = extract<39:32>(v3362)
  t389 = extract<31:24>(v3362)
  t390 = extract<23:16>(v3362)
  t391 = extract<15:8>(v3362)
  t392 = extract<63:56>(v3462)
  t393 = extract<55:48>(v3462)
  t394 = extract<47:40>(v3462)
  t395 = extract<39:32>(v3462)
  t396 = extract<31:24>(v3462)
  t397 = extract<23:16>(v3462)
  t398 = extract<15:8>(v3462)
  t399 = extract<63:56>(v3707)
  t400 = extract<55:48>(v3707)
  t401 = extract<47:40>(v3707)
  t402 = extract<39:32>(v3707)
  t403 = extract<31:24>(v3707)
  t404 = extract<23:16>(v3707)
  t405 = extract<15:8>(v3707)
  t406 = extract<63:56>(v4002)
  t407 = extract<55:48>(v4002)
  t408 = extract<47:40>(v4002)
  t409 = extract<39:32>(v4002)
  t410 = extract<31:24>(v4002)
  t411 = extract<23:16>(v4002)
  t412 = extract<15:8>(v4002)
  t413 = extract<63:56>(v4034)
  t414 = extract<55:48>(v4034)
  t415 = extract<47:40>(v4034)
  t416 = extract<39:32>(v4034)
  t417 = extract<31:24>(v4034)
  t418 = extract<23:16>(v4034)
  t419 = extract<15:8>(v4034)
  t420 = (v4060 - v4067)
  t421 = (extract<31:0>(v4079) & extract<31:0>(v3936))
  t422 = extract<63:56>(v4093)
  t423 = extract<55:48>(v4093)
  t424 = extract<47:40>(v4093)
  t425 = extract<39:32>(v4093)
  t426 = extract<31:24>(v4093)
  t427 = extract<23:16>(v4093)
  t428 = extract<15:8>(v4093)
  t429 = extract<63:56>(v4208)
  t430 = extract<55:48>(v4208)
  t431 = extract<47:40>(v4208)
  t432 = extract<39:32>(v4208)
  t433 = extract<31:24>(v4208)
  t434 = extract<23:16>(v4208)
  t435 = extract<15:8>(v4208)
  t436 = (v4436 - v4443)
  t437 = (0x1 & ((v4344 == 1) ? 0x1 : 0x0))
  t438 = zext<?>(v4457)
  t439 = (extract<31:0>(v4455) & v4458)
  t440 = extract<63:56>(v4462)
  t441 = extract<55:48>(v4462)
  t442 = extract<47:40>(v4462)
  t443 = extract<39:32>(v4462)
  t444 = extract<31:24>(v4461)
  t445 = extract<23:16>(v4461)
  t446 = extract<15:8>(v4461)
  t447 = extract<31:0>(v4763)
  t448 = extract<63:56>(v5239)
  t449 = extract<55:48>(v5239)
  t450 = extract<47:40>(v5239)
  t451 = extract<39:32>(v5239)
  t452 = extract<31:24>(v5239)
  t453 = extract<23:16>(v5239)
  t454 = extract<15:8>(v5239)
  t455 = extract<63:56>(v5019)
  t456 = extract<55:48>(v5019)
  t457 = extract<47:40>(v5019)
  t458 = extract<39:32>(v5019)
  t459 = extract<31:24>(v5019)
  t460 = extract<23:16>(v5019)
  t461 = extract<15:8>(v5019)
  t462 = extract<63:56>(v4570)
  t463 = extract<55:48>(v4570)
  t464 = extract<47:40>(v4570)
  t465 = extract<39:32>(v4570)
  t466 = extract<31:24>(v4570)
  t467 = extract<23:16>(v4570)
  t468 = extract<15:8>(v4570)
  t469 = extract<63:56>(v4929)
  t470 = extract<55:48>(v4929)
  t471 = extract<47:40>(v4929)
  t472 = extract<39:32>(v4929)
  t473 = extract<31:24>(v4929)
  t474 = extract<23:16>(v4929)
  t475 = extract<15:8>(v4929)
  t476 = (v5398 - v5405)
  t477 = (((v5325 == 1) ? 0x1 : 0x0) & 0x1)
  t478 = zext<?>(v5419)
  t479 = (extract<31:0>(v5417) & v5420)
  t480 = extract<63:56>(v5424)
  t481 = extract<55:48>(v5424)
  t482 = extract<47:40>(v5424)
  t483 = extract<39:32>(v5424)
  t484 = extract<31:24>(v5423)
  t485 = extract<23:16>(v5423)
  t486 = extract<15:8>(v5423)
  t487 = extract<63:56>(v5493)
  t488 = extract<55:48>(v5493)
  t489 = extract<47:40>(v5493)
  t490 = extract<39:32>(v5493)
  t491 = extract<31:24>(v5493)
  t492 = extract<23:16>(v5493)
  t493 = extract<15:8>(v5493)
  t494 = extract<63:56>(v5561)
  t495 = extract<55:48>(v5561)
  t496 = extract<47:40>(v5561)
  t497 = extract<39:32>(v5561)
  t498 = extract<31:24>(v5561)
  t499 = extract<23:16>(v5561)
  t500 = extract<15:8>(v5561)
  t501 = extract<63:56>(v5986)
  t502 = extract<55:48>(v5986)
  t503 = extract<47:40>(v5986)
  t504 = extract<39:32>(v5986)
  t505 = extract<31:24>(v5986)
  t506 = extract<23:16>(v5986)
  t507 = extract<15:8>(v5986)
  t508 = extract<63:56>(v6123)
  t509 = extract<55:48>(v6123)
  t510 = extract<47:40>(v6123)
  t511 = extract<39:32>(v6123)
  t512 = extract<31:24>(v6123)
  t513 = extract<23:16>(v6123)
  t514 = extract<15:8>(v6123)
  t515 = extract<63:56>(v6369)
  t516 = extract<55:48>(v6369)
  t517 = extract<47:40>(v6369)
  t518 = extract<39:32>(v6369)
  t519 = extract<31:24>(v6369)
  t520 = extract<23:16>(v6369)
  t521 = extract<15:8>(v6369)
  t522 = extract<63:56>(v6418)
  t523 = extract<55:48>(v6418)
  t524 = extract<47:40>(v6418)
  t525 = extract<39:32>(v6418)
  t526 = extract<31:24>(v6418)
  t527 = extract<23:16>(v6418)
  t528 = extract<15:8>(v6418)
  t529 = extract<63:56>(v6358)
  t530 = extract<55:48>(v6358)
  t531 = extract<47:40>(v6358)
  t532 = extract<39:32>(v6358)
  t533 = extract<31:24>(v6358)
  t534 = extract<23:16>(v6358)
  t535 = extract<15:8>(v6358)
  t536 = extract<63:56>(v6495)
  t537 = extract<55:48>(v6495)
  t538 = extract<47:40>(v6495)
  t539 = extract<39:32>(v6495)
  t540 = extract<31:24>(v6495)
  t541 = extract<23:16>(v6495)
  t542 = extract<15:8>(v6495)
  t543 = extract<63:56>(v6528)
  t544 = extract<55:48>(v6528)
  t545 = extract<47:40>(v6528)
  t546 = extract<39:32>(v6528)
  t547 = extract<31:24>(v6528)
  t548 = extract<23:16>(v6528)
  t549 = extract<15:8>(v6528)
  t550 = extract<63:56>(v6660)
  t551 = extract<55:48>(v6660)
  t552 = extract<47:40>(v6660)
  t553 = extract<39:32>(v6660)
  t554 = extract<31:24>(v6660)
  t555 = extract<23:16>(v6660)
  t556 = extract<15:8>(v6660)
  t557 = extract<63:56>(v6650)
  t558 = extract<55:48>(v6650)
  t559 = extract<47:40>(v6650)
  t560 = extract<39:32>(v6650)
  t561 = extract<31:24>(v6650)
  t562 = extract<23:16>(v6650)
  t563 = extract<15:8>(v6650)
  t564 = extract<63:56>(v6765)
  t565 = extract<55:48>(v6765)
  t566 = extract<47:40>(v6765)
  t567 = extract<39:32>(v6765)
  t568 = extract<31:24>(v6765)
  t569 = extract<23:16>(v6765)
  t570 = extract<15:8>(v6765)
  t571 = extract<63:56>(v6862)
  t572 = extract<55:48>(v6862)
  t573 = extract<47:40>(v6862)
  t574 = extract<39:32>(v6862)
  t575 = extract<31:24>(v6862)
  t576 = extract<23:16>(v6862)
  t577 = extract<15:8>(v6862)
  t578 = extract<63:56>(v7059)
  t579 = extract<55:48>(v7059)
  t580 = extract<47:40>(v7059)
  t581 = extract<39:32>(v7059)
  t582 = extract<31:24>(v7059)
  t583 = extract<23:16>(v7059)
  t584 = extract<15:8>(v7059)
  t585 = extract<63:56>(v7132)
  t586 = extract<55:48>(v7132)
  t587 = extract<47:40>(v7132)
  t588 = extract<39:32>(v7132)
  t589 = extract<31:24>(v7132)
  t590 = extract<23:16>(v7132)
  t591 = extract<15:8>(v7132)
  t592 = extract<63:56>(v7161)
  t593 = extract<55:48>(v7161)
  t594 = extract<47:40>(v7161)
  t595 = extract<39:32>(v7161)
  t596 = extract<31:24>(v7161)
  t597 = extract<23:16>(v7161)
  t598 = extract<15:8>(v7161)
  t599 = extract<63:56>(v7230)
  t600 = extract<55:48>(v7230)
  t601 = extract<47:40>(v7230)
  t602 = extract<39:32>(v7230)
  t603 = extract<31:24>(v7230)
  t604 = extract<23:16>(v7230)
  t605 = extract<15:8>(v7230)
  t606 = extract<63:56>(v7271)
  t607 = extract<55:48>(v7271)
  t608 = extract<47:40>(v7271)
  t609 = extract<39:32>(v7271)
  t610 = extract<31:24>(v7271)
  t611 = extract<23:16>(v7271)
  t612 = extract<15:8>(v7271)
  t613 = extract<63:56>(v7398)
  t614 = extract<55:48>(v7398)
  t615 = extract<47:40>(v7398)
  t616 = extract<39:32>(v7398)
  t617 = extract<31:24>(v7398)
  t618 = extract<23:16>(v7398)
  t619 = extract<15:8>(v7398)
  t620 = extract<63:56>(v7402)
  t621 = extract<55:48>(v7402)
  t622 = extract<47:40>(v7402)
  t623 = extract<39:32>(v7402)
  t624 = extract<31:24>(v7402)
  t625 = extract<23:16>(v7402)
  t626 = extract<15:8>(v7402)
  t627 = extract<63:56>(v7418)
  t628 = extract<55:48>(v7418)
  t629 = extract<47:40>(v7418)
  t630 = extract<39:32>(v7418)
  t631 = extract<31:24>(v7418)
  t632 = extract<23:16>(v7418)
  t633 = extract<15:8>(v7418)
  t634 = extract<63:56>(v7376)
  t635 = extract<55:48>(v7376)
  t636 = extract<47:40>(v7376)
  t637 = extract<39:32>(v7376)
  t638 = extract<31:24>(v7376)
  t639 = extract<23:16>(v7376)
  t640 = extract<15:8>(v7376)
  t641 = extract<63:56>(v7410)
  t642 = extract<55:48>(v7410)
  t643 = extract<47:40>(v7410)
  t644 = extract<39:32>(v7410)
  t645 = extract<31:24>(v7410)
  t646 = extract<23:16>(v7410)
  t647 = extract<15:8>(v7410)
  t648 = extract<31:0>(v7382)
  t649 = extract<63:56>(v7572)
  t650 = extract<55:48>(v7572)
  t651 = extract<47:40>(v7572)
  t652 = extract<39:32>(v7572)
  t653 = extract<31:24>(v7382)
  t654 = extract<23:16>(v7382)
  t655 = extract<15:8>(v7382)
  t656 = extract<63:56>(v7531)
  t657 = extract<55:48>(v7531)
  t658 = extract<47:40>(v7531)
  t659 = extract<39:32>(v7531)
  t660 = extract<31:24>(v7531)
  t661 = extract<23:16>(v7531)
  t662 = extract<15:8>(v7531)
  t663 = (v7810 & v7795)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181657882: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180987062: mov rbp, rsp
    rbp = v2783;

    // 0x18098706c: mov r13, r12
    r13 = v2673;

    // 0x18098706f: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x180987077: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x180987096: mov rax, rcx
    rax = v2822;

    // 0x180987099: mov r9, rcx
    r9 = v2822;

    // 0x1809870bd: seta bl
    rbx = t1;

    // 0x1809870fb: imul rcx, r15
    rcx = v2855;

    // 0x18098711d: mov rcx, r9
    rcx = v2832;

    // 0x180987130: imul rcx, r15
    rcx = v3009;

    // 0x180987134: mov rdi, rcx
    rdi = v3017;

    // 0x18098715b: mov rax, rsi
    rax = v3044;

    // 0x180987186: mov rcx, rsi
    rcx = v3044;

    // 0x1809871a6: imul rsi, r9
    rsi = v3122;

    // 0x1809871c2: mov rbx, qword ptr [r13 + 0x50]
    rbx = v2234;

    // 0x1809871c6: mov rdx, rbx
    rdx = v3183;

    // 0x1809871f2: imul rsi, r15
    rsi = v3237;

    // 0x1809871f6: mov rcx, r14
    rcx = v3093;

    // 0x1809871fc: imul rcx, r9
    rcx = v3251;

    // 0x180987253: mov rcx, qword ptr [r13 + 0x120]
    rcx = v2058;

    // 0x180987261: add rax, rcx
    rax = t2;

    // 0x180987264: sub rax, rsi
    rax = t3;

    // 0x180987267: imul rax, rdi
    rax = v3383;

    // 0x180987272: sub r8, rax
    r8 = t4;

    // 0x18098727f: add rcx, r8
    rcx = t5;

    // 0x180987288: add r10, rax
    r10 = t6;

    // 0x18098728b: mov rbx, qword ptr [rbp - 8]
    rbx = v3040;

    // 0x18098728f: imul rcx, rbx
    rcx = v3424;

    // 0x180987293: add r10, rcx
    r10 = t7;

    // 0x1809872ab: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2807;

    // 0x1809872cc: imul rsi, rdi
    rsi = v3532;

    // 0x1809872d3: imul r14, rbx
    r14 = v3544;

    // 0x1809872f2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2822;

    // 0x18098730d: imul rcx, rax
    rcx = v3604;

    // 0x18098731b: mov rcx, qword ptr [r13 + 0x78]
    rcx = v2048;

    // 0x180987329: mov r8, rcx
    r8 = v3652;

    // 0x18098732c: mov rsi, rcx
    rsi = v3652;

    // 0x18098732f: xor r8, rax
    r8 = t8;

    // 0x180987332: imul r8, rax
    r8 = t9;

    // 0x180987336: mov rcx, r8
    rcx = v3667;

    // 0x180987339: shr rcx, 0x3c
    rcx = t10;

    // 0x18098733d: mov rdx, r8
    rdx = v3667;

    // 0x180987340: shr rdx, 0x20
    rdx = t11;

    // 0x180987344: shr rdx, cl
    rdx = t12;

    // 0x180987347: xor rdx, r8
    rdx = t13;

    // 0x180987354: mov r15, rsi
    r15 = v3658;

    // 0x180987357: mov r9, rsi
    r9 = v3658;

    // 0x18098735a: xor r15, r8
    r15 = t14;

    // 0x18098735d: imul r15, r8
    r15 = t15;

    // 0x180987361: mov rcx, r15
    rcx = v3716;

    // 0x180987364: shr rcx, 0x3c
    rcx = t16;

    // 0x180987368: mov r14, r15
    r14 = v3716;

    // 0x18098736b: shr r14, 0x20
    r14 = t17;

    // 0x18098736f: shr r14, cl
    r14 = t18;

    // 0x180987372: imul rdx, rax
    rdx = t19;

    // 0x180987376: xor r14, r15
    r14 = t20;

    // 0x180987379: imul r14, r8
    r14 = t21;

    // 0x18098737d: xor rdx, r14
    rdx = t22;

    // 0x18098738a: mov rax, r9
    rax = v3707;

    // 0x18098738d: xor rax, rsi
    rax = t23;

    // 0x180987390: imul rax, rsi
    rax = t24;

    // 0x180987394: mov rcx, rax
    rcx = v3778;

    // 0x180987397: shr rcx, 0x3c
    rcx = t25;

    // 0x18098739b: mov r8, rax
    r8 = v3778;

    // 0x18098739e: shr r8, 0x20
    r8 = t26;

    // 0x1809873a2: shr r8, cl
    r8 = t27;

    // 0x1809873af: add r15, rdx
    r15 = t28;

    // 0x1809873b2: xor r8, rax
    r8 = t29;

    // 0x1809873b5: imul r8, rsi
    r8 = t30;

    // 0x1809873b9: xor r8, r14
    r8 = t31;

    // 0x1809873c6: xor rdx, r8
    rdx = t32;

    // 0x1809873d3: mov rsi, r9
    rsi = v3707;

    // 0x1809873dd: xor rsi, rax
    rsi = t33;

    // 0x1809873e0: imul rsi, rax
    rsi = t34;

    // 0x1809873e4: mov rcx, rsi
    rcx = v3866;

    // 0x1809873e7: shr rcx, 0x3c
    rcx = t35;

    // 0x1809873eb: mov r8, rsi
    r8 = v3866;

    // 0x1809873ee: shr r8, 0x20
    r8 = t36;

    // 0x1809873f2: shr r8, cl
    r8 = t37;

    // 0x1809873f5: xor r8, rsi
    r8 = t38;

    // 0x1809873f8: imul r8, rax
    r8 = t39;

    // 0x1809873fc: xor r8, r14
    r8 = t40;

    // 0x180987409: xor rcx, r8
    rcx = t41;

    // 0x18098740e: or rcx, rdx
    rcx = t42;

    // 0x180987411: sete al
    rax = t43;

    // 0x18098741e: mov rsi, r9
    rsi = v3707;

    // 0x180987421: xor rsi, rdx
    rsi = t44;

    // 0x180987424: imul rsi, rdx
    rsi = t45;

    // 0x180987428: mov rcx, rsi
    rcx = v3949;

    // 0x18098742b: shr rcx, 0x3c
    rcx = t46;

    // 0x18098742f: mov r8, rsi
    r8 = v3949;

    // 0x180987432: shr r8, 0x20
    r8 = t47;

    // 0x180987436: shr r8, cl
    r8 = t48;

    // 0x180987440: mov rdi, qword ptr [r13]
    rdi = v2710;

    // 0x18098744b: mov rdi, qword ptr [r13 + 0x38]
    rdi = v2050;

    // 0x180987453: mov rdi, qword ptr [r13 + 0x80]
    rdi = v2049;

    // 0x18098745a: mov r9, qword ptr [r13 + 0x170]
    r9 = v2411;

    // 0x180987468: mov r11, qword ptr [r13 + 0x198]
    r11 = v2729;

    // 0x180987479: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3362;

    // 0x180987480: mov r10, qword ptr [rbp - 0x58]
    r10 = v2969;

    // 0x180987488: xor r8, rsi
    r8 = t49;

    // 0x18098748b: imul r8, rdx
    r8 = t50;

    // 0x18098748f: xor r8, r14
    r8 = t51;

    // 0x1809874a4: sete cl
    rcx = t52;

    // 0x1809874a7: and ecx, eax
    rcx = t53;

    // 0x1809874a9: imul rcx, r15
    rcx = t54;

    // 0x1809874ad: mov r9, rcx
    r9 = v4089;

    // 0x1809874ba: mov rsi, rdi
    rsi = v4015;

    // 0x1809874bd: xor rsi, rdx
    rsi = t55;

    // 0x1809874c0: imul rsi, rdx
    rsi = t56;

    // 0x1809874c4: mov rcx, rsi
    rcx = v4106;

    // 0x1809874c7: shr rcx, 0x3c
    rcx = t57;

    // 0x1809874cb: mov rax, rsi
    rax = v4106;

    // 0x1809874ce: shr rax, 0x20
    rax = t58;

    // 0x1809874d2: shr rax, cl
    rax = t59;

    // 0x1809874d5: xor rax, rsi
    rax = t60;

    // 0x1809874e2: mov r8, rdi
    r8 = v4015;

    // 0x1809874e5: xor r8, rsi
    r8 = t61;

    // 0x1809874e8: imul r8, rsi
    r8 = t62;

    // 0x1809874ec: mov rcx, r8
    rcx = v4153;

    // 0x1809874ef: shr rcx, 0x3c
    rcx = t63;

    // 0x1809874f3: mov rbx, r8
    rbx = v4153;

    // 0x1809874f6: shr rbx, 0x20
    rbx = t64;

    // 0x1809874fa: shr rbx, cl
    rbx = t65;

    // 0x1809874fd: imul rax, rdx
    rax = t66;

    // 0x180987501: xor rbx, r8
    rbx = t67;

    // 0x180987504: imul rbx, rsi
    rbx = t68;

    // 0x180987508: xor rax, rbx
    rax = t69;

    // 0x180987515: mov rsi, rdi
    rsi = v4015;

    // 0x180987518: mov r10, rdi
    r10 = v4015;

    // 0x18098751b: xor rsi, rdx
    rsi = t70;

    // 0x18098751e: imul rsi, rdx
    rsi = t71;

    // 0x180987522: mov rcx, rsi
    rcx = v4217;

    // 0x180987525: shr rcx, 0x3c
    rcx = t72;

    // 0x180987529: mov r8, rsi
    r8 = v4217;

    // 0x18098752c: shr r8, 0x20
    r8 = t73;

    // 0x180987530: shr r8, cl
    r8 = t74;

    // 0x18098753d: xor rcx, rax
    rcx = t75;

    // 0x180987540: xor r8, rsi
    r8 = t76;

    // 0x180987543: imul r8, rdx
    r8 = t77;

    // 0x180987547: xor r8, rbx
    r8 = t78;

    // 0x180987554: xor rax, r8
    rax = t79;

    // 0x180987557: mov r13, qword ptr [rbp - 0x50]
    r13 = v2809;

    // 0x180987571: sub r14, r9
    r14 = t80;

    // 0x180987578: add r14, 0x230e5
    r14 = t81;

    // 0x18098757f: imul r14, rdx
    r14 = v4327;

    // 0x180987583: or rax, rcx
    rax = t82;

    // 0x180987586: sete al
    rax = t83;

    // 0x180987593: mov rsi, r10
    rsi = v4208;

    // 0x18098759d: xor rsi, rdx
    rsi = t84;

    // 0x1809875a0: imul rsi, rdx
    rsi = t85;

    // 0x1809875a4: mov rcx, rsi
    rcx = v4370;

    // 0x1809875a7: shr rcx, 0x3c
    rcx = t86;

    // 0x1809875ab: mov r8, rsi
    r8 = v4370;

    // 0x1809875ae: shr r8, 0x20
    r8 = t87;

    // 0x1809875b2: shr r8, cl
    r8 = t88;

    // 0x1809875b5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3155;

    // 0x1809875b9: mov r15, qword ptr [rbp - 0x30]
    r15 = v3259;

    // 0x1809875bd: mov r12, qword ptr [rbp - 0x28]
    r12 = v3295;

    // 0x1809875c5: xor r8, rsi
    r8 = t89;

    // 0x1809875c8: imul r8, rdx
    r8 = t90;

    // 0x1809875ce: and dl, al
    rdx = t91;

    // 0x1809875d0: xor r8, rbx
    r8 = t92;

    // 0x1809875e5: sete cl
    rcx = t93;

    // 0x1809875e8: movzx eax, dl
    rax = t94;

    // 0x1809875eb: and ecx, eax
    rcx = t95;

    // 0x1809875ed: mov rdi, rcx
    rdi = v4462;

    // 0x1809875fe: mov rdx, r10
    rdx = v4208;

    // 0x180987601: xor rdx, rax
    rdx = t96;

    // 0x180987604: imul rdx, rax
    rdx = t97;

    // 0x180987608: mov rcx, rdx
    rcx = v4493;

    // 0x18098760b: shr rcx, 0x3c
    rcx = t98;

    // 0x18098760f: mov rsi, rdx
    rsi = v4493;

    // 0x180987612: shr rsi, 0x20
    rsi = t99;

    // 0x180987616: shr rsi, cl
    rsi = t100;

    // 0x180987619: xor rsi, rdx
    rsi = t101;

    // 0x18098761c: imul rsi, rax
    rsi = t102;

    // 0x180987620: xor rsi, rbx
    rsi = t103;

    // 0x180987623: add r14, r9
    r14 = t104;

    // 0x180987626: sub rsi, r14
    rsi = t105;

    // 0x180987633: add r12, rsi
    r12 = t106;

    // 0x180987636: imul r12, rdi
    r12 = t107;

    // 0x18098763a: add r12, r14
    r12 = t108;

    // 0x180987647: mov rdx, r11
    rdx = v4030;

    // 0x180987651: mov rcx, rdx
    rcx = v4589;

    // 0x180987658: mov r10, rdx
    r10 = v4589;

    // 0x18098766c: mov r8, r11
    r8 = v4030;

    // 0x180987676: mov rcx, r8
    rcx = v4629;

    // 0x18098767d: mov r9, r8
    r9 = v4629;

    // 0x1809876af: mov rsi, r11
    rsi = v4030;

    // 0x1809876b9: mov rcx, rsi
    rcx = v4707;

    // 0x1809876c0: mov r8, rsi
    r8 = v4707;

    // 0x1809876e1: mov bl, byte ptr [rbp - 0x18]
    rbx = t109;

    // 0x1809876e4: mov edx, ebx
    rdx = t110;

    // 0x1809876e6: and dl, r13b
    rdx = t111;

    // 0x1809876f3: sub rsi, r12
    rsi = t112;

    // 0x1809876fd: imul rsi, rdx
    rsi = v4777;

    // 0x180987701: mov r9, rsi
    r9 = v4798;

    // 0x180987714: mov rsi, r11
    rsi = v4030;

    // 0x180987717: mov rdi, r11
    rdi = v4030;

    // 0x180987728: mov rcx, rsi
    rcx = v4837;

    // 0x18098772f: mov r8, rsi
    r8 = v4837;

    // 0x180987743: mov r11, qword ptr [rbp - 0x40]
    r11 = v3462;

    // 0x180987747: mov r15, qword ptr [rbp - 0x68]
    r15 = v3564;

    // 0x180987774: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3633;

    // 0x180987778: mov r14, qword ptr [rax + rsi]
    r14 = v4034;

    // 0x18098777f: mov r11, rcx
    r11 = v4931;

    // 0x180987793: mov rcx, rdi
    rcx = v4944;

    // 0x18098779a: mov rsi, rdi
    rsi = v4944;

    // 0x1809877b8: sub rsi, r12
    rsi = t113;

    // 0x1809877bb: mov r10, r9
    r10 = v4802;

    // 0x1809877be: sub rsi, r9
    rsi = t114;

    // 0x1809877cb: mov r8, r14
    r8 = v4929;

    // 0x1809877ce: xor r8, rdx
    r8 = t115;

    // 0x1809877d1: imul r8, rdx
    r8 = t116;

    // 0x1809877d5: mov rcx, r8
    rcx = v5040;

    // 0x1809877d8: shr rcx, 0x3c
    rcx = t117;

    // 0x1809877dc: mov rax, r8
    rax = v5040;

    // 0x1809877df: shr rax, 0x20
    rax = t118;

    // 0x1809877e3: shr rax, cl
    rax = t119;

    // 0x1809877f0: add r15, rsi
    r15 = t120;

    // 0x1809877f3: xor rax, r8
    rax = t121;

    // 0x1809877f6: imul rax, rdx
    rax = t122;

    // 0x180987804: mov rsi, r14
    rsi = v4929;

    // 0x180987807: xor rsi, rdx
    rsi = t123;

    // 0x18098780a: imul rsi, rdx
    rsi = t124;

    // 0x18098780e: mov rcx, rsi
    rcx = v5101;

    // 0x180987811: shr rcx, 0x3c
    rcx = t125;

    // 0x180987815: mov r8, rsi
    r8 = v5101;

    // 0x180987818: shr r8, 0x20
    r8 = t126;

    // 0x18098781c: shr r8, cl
    r8 = t127;

    // 0x18098781f: xor r8, rsi
    r8 = t128;

    // 0x180987822: imul r8, rdx
    r8 = t129;

    // 0x180987826: xor r8, rax
    r8 = t130;

    // 0x180987833: xor rsi, r8
    rsi = t131;

    // 0x180987840: mov r8, r14
    r8 = v4929;

    // 0x180987843: xor r8, rdx
    r8 = t132;

    // 0x180987846: imul r8, rdx
    r8 = t133;

    // 0x18098784a: mov rcx, r8
    rcx = v5168;

    // 0x18098784d: shr rcx, 0x3c
    rcx = t134;

    // 0x180987851: mov r9, r8
    r9 = v5168;

    // 0x180987854: shr r9, 0x20
    r9 = t135;

    // 0x180987858: shr r9, cl
    r9 = t136;

    // 0x18098785b: xor r9, r8
    r9 = t137;

    // 0x18098785e: imul r9, rdx
    r9 = t138;

    // 0x180987862: xor r9, rax
    r9 = t139;

    // 0x18098786f: xor rcx, r9
    rcx = t140;

    // 0x180987879: mov r11, qword ptr [rbp - 0x48]
    r11 = v3343;

    // 0x180987880: lea rdx, [r10 + r15]
    rdx = v5019;

    // 0x180987896: add rdx, r12
    rdx = t141;

    // 0x1809878a7: sub r13, rdx
    r13 = t142;

    // 0x1809878b1: imul r13, rdi
    r13 = v5295;

    // 0x1809878b5: or rcx, rsi
    rcx = t143;

    // 0x1809878b8: sete bl
    rbx = t144;

    // 0x1809878c9: mov r8, r14
    r8 = v4929;

    // 0x1809878cc: xor r8, rsi
    r8 = t145;

    // 0x1809878cf: imul r8, rsi
    r8 = t146;

    // 0x1809878d3: mov rcx, r8
    rcx = v5351;

    // 0x1809878d6: shr rcx, 0x3c
    rcx = t147;

    // 0x1809878da: mov r9, r8
    r9 = v5351;

    // 0x1809878dd: shr r9, 0x20
    r9 = t148;

    // 0x1809878e1: shr r9, cl
    r9 = t149;

    // 0x1809878e4: and bl, r11b
    rbx = t150;

    // 0x1809878e7: xor r9, r8
    r9 = t151;

    // 0x1809878ea: imul r9, rsi
    r9 = t152;

    // 0x1809878ee: xor r9, rax
    r9 = t153;

    // 0x180987903: sete sil
    rsi = t154;

    // 0x180987907: movzx ecx, bl
    rcx = t155;

    // 0x18098790a: and esi, ecx
    rsi = t156;

    // 0x18098790c: mov rdi, rsi
    rdi = v5424;

    // 0x18098791d: xor r14, rsi
    r14 = t157;

    // 0x180987920: imul r14, rsi
    r14 = t158;

    // 0x180987924: mov rcx, r14
    rcx = v5453;

    // 0x180987927: shr rcx, 0x3c
    rcx = t159;

    // 0x18098792b: mov r9, r14
    r9 = v5453;

    // 0x18098792e: shr r9, 0x20
    r9 = t160;

    // 0x180987932: shr r9, cl
    r9 = t161;

    // 0x180987935: xor r9, r14
    r9 = t162;

    // 0x180987938: imul r9, rsi
    r9 = t163;

    // 0x18098793c: xor r9, rax
    r9 = t164;

    // 0x180987943: mov rax, r9
    rax = v5493;

    // 0x180987946: sub rax, r12
    rax = t165;

    // 0x180987949: sub rax, r10
    rax = t166;

    // 0x18098794c: sub rax, r15
    rax = v5521;

    // 0x18098794f: mov r10, r13
    r10 = v5316;

    // 0x180987952: sub rax, r13
    rax = t167;

    // 0x18098795f: add r9, rax
    r9 = t168;

    // 0x180987962: imul r9, rdi
    r9 = t169;

    // 0x180987966: lea rax, [r9 + r13]
    rax = t170;

    // 0x180987971: add rdx, rax
    rdx = t171;

    // 0x18098797e: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4017;

    // 0x180987985: mov r11, rbx
    r11 = v5584;

    // 0x180987988: xor r11, rsi
    r11 = v5582;

    // 0x18098798f: mov rcx, r11
    rcx = v5595;

    // 0x180987996: mov rax, r11
    rax = v5595;

    // 0x1809879aa: sub rdi, rdx
    rdi = t172;

    // 0x1809879be: mov r11, rbx
    r11 = v5584;

    // 0x1809879c1: xor r11, rsi
    r11 = v5645;

    // 0x1809879c8: mov rcx, r11
    rcx = v5656;

    // 0x1809879cf: mov rdx, r11
    rdx = v5656;

    // 0x1809879ed: mov r11, rbx
    r11 = v5584;

    // 0x1809879f0: mov r8, rbx
    r8 = v5584;

    // 0x1809879f3: xor r11, rsi
    r11 = v5703;

    // 0x1809879fa: mov rcx, r11
    rcx = v5716;

    // 0x180987a01: mov rbx, r11
    rbx = v5716;

    // 0x180987a2f: mov r14, qword ptr [rbp - 0x50]
    r14 = v2809;

    // 0x180987a36: mov r13, qword ptr [rbp - 8]
    r13 = v3040;

    // 0x180987a47: imul rdi, rsi
    rdi = v5626;

    // 0x180987a5b: mov r11, r8
    r11 = v5707;

    // 0x180987a5e: xor r11, rsi
    r11 = v5820;

    // 0x180987a65: mov rcx, r11
    rcx = v5831;

    // 0x180987a6c: mov rbx, r11
    rbx = v5831;

    // 0x180987a96: mov rbx, rsi
    rbx = v5902;

    // 0x180987aa3: mov r11, r8
    r11 = v5707;

    // 0x180987aa6: xor r11, rsi
    r11 = v5906;

    // 0x180987aad: mov rcx, r11
    rcx = v5917;

    // 0x180987ab4: mov r13, r11
    r13 = v5917;

    // 0x180987ad4: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3198;

    // 0x180987ad8: sub rcx, qword ptr [rbp - 0x58]
    rcx = t173;

    // 0x180987ae0: mov r15, rcx
    r15 = v5986;

    // 0x180987ae3: add r15, r13
    r15 = t174;

    // 0x180987ae6: mov rax, qword ptr [rbp - 0x10]
    rax = v4570;

    // 0x180987aea: sub r13, rax
    r13 = t175;

    // 0x180987aed: sub r13, qword ptr [rbp - 0xd0]
    r13 = t176;

    // 0x180987af4: sub r13, qword ptr [rbp - 0xc8]
    r13 = v6025;

    // 0x180987afb: sub r13, r10
    r13 = t177;

    // 0x180987afe: sub r13, r9
    r13 = t178;

    // 0x180987b01: sub r13, rdi
    r13 = t179;

    // 0x180987b0e: add rcx, r13
    rcx = t180;

    // 0x180987b11: mov r13, qword ptr [rbp - 0x90]
    r13 = v3989;

    // 0x180987b18: add rax, r13
    rax = t181;

    // 0x180987b1b: add rax, qword ptr [rbp - 0x28]
    rax = t182;

    // 0x180987b1f: add rax, qword ptr [rbp - 0xc0]
    rax = t183;

    // 0x180987b26: add rax, rdi
    rax = t184;

    // 0x180987b37: add rax, rdx
    rax = t185;

    // 0x180987b3a: add rax, rcx
    rax = v6115;

    // 0x180987b41: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3044;

    // 0x180987b45: sub rcx, qword ptr [rbp - 0x60]
    rcx = t186;

    // 0x180987b53: add r9, rcx
    r9 = t187;

    // 0x180987b56: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4785;

    // 0x180987b5a: mov r11, rsi
    r11 = v6162;

    // 0x180987b5d: or r11, qword ptr [rbp - 0xb0]
    r11 = v6164;

    // 0x180987b64: mov rax, qword ptr [rbp - 0x18]
    rax = v4975;

    // 0x180987b68: or r11, rax
    r11 = v6166;

    // 0x180987b6b: or rax, rsi
    rax = v6162;

    // 0x180987b7c: mov rcx, r14
    rcx = v5781;

    // 0x180987b82: mov rax, qword ptr [rbp - 0x20]
    rax = v4929;

    // 0x180987b86: sub rax, r10
    rax = t188;

    // 0x180987b93: add r8, rax
    r8 = t189;

    // 0x180987bfd: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4462;

    // 0x180987c01: or r12, rcx
    r12 = v6331;

    // 0x180987c04: or r11, r12
    r11 = t190;

    // 0x180987c07: mov rsi, r11
    rsi = v6340;

    // 0x180987c0a: mov rax, qword ptr [rbp - 0x40]
    rax = v5303;

    // 0x180987c0e: or rsi, rax
    rsi = t191;

    // 0x180987c11: or rax, qword ptr [rbp - 0x48]
    rax = t192;

    // 0x180987c15: imul r8, rax
    r8 = t193;

    // 0x180987c19: add r8, r10
    r8 = t194;

    // 0x180987c1c: mov r10, r8
    r10 = v6369;

    // 0x180987c30: mov rdx, qword ptr [rbp - 8]
    rdx = v5986;

    // 0x180987c34: sub rdx, r13
    rdx = t195;

    // 0x180987c37: add r8, rdx
    r8 = t196;

    // 0x180987c3a: imul r8, rax
    r8 = t197;

    // 0x180987c42: mov rdx, rax
    rdx = v6358;

    // 0x180987c49: sub r15, r8
    r15 = t198;

    // 0x180987c56: add rax, r15
    rax = t199;

    // 0x180987c59: mov r8, rax
    r8 = v6456;

    // 0x180987c5c: or rcx, qword ptr [rbp - 0x70]
    rcx = t200;

    // 0x180987c6a: imul r13, rcx
    r13 = t201;

    // 0x180987c78: imul rcx, rax
    rcx = t202;

    // 0x180987c86: add rax, rcx
    rax = t203;

    // 0x180987c89: imul rax, qword ptr [rbp - 0x18]
    rax = v6487;

    // 0x180987c92: sub rcx, rax
    rcx = t204;

    // 0x180987c9f: add rax, rcx
    rax = t205;

    // 0x180987ca2: imul rax, rdx
    rax = t206;

    // 0x180987caa: sub rcx, rax
    rcx = t207;

    // 0x180987cb7: add r15, rcx
    r15 = t208;

    // 0x180987cba: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5794;

    // 0x180987cc1: imul r15, rdx
    r15 = v6553;

    // 0x180987cc5: sub rcx, r15
    rcx = t209;

    // 0x180987cd2: add rax, rcx
    rax = t210;

    // 0x180987cd5: add rax, 0x24592
    rax = t211;

    // 0x180987ce5: sub rbx, r10
    rbx = t212;

    // 0x180987ce8: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5948;

    // 0x180987d03: or rcx, rdx
    rcx = v6561;

    // 0x180987d06: imul r9, rcx
    r9 = v6154;

    // 0x180987d0a: add r9, qword ptr [rbp - 0x60]
    r9 = t213;

    // 0x180987d0e: mov r8, qword ptr [rbp - 0xf0]
    r8 = v2805;

    // 0x180987d15: mov rax, qword ptr [rbp - 0x10]
    rax = v6123;

    // 0x180987d20: mov rax, qword ptr [rbp - 0xf8]
    rax = v3707;

    // 0x180987d27: mov r9, qword ptr [rbp - 0x28]
    r9 = v6233;

    // 0x180987d2b: sub rax, r9
    rax = t214;

    // 0x180987d38: add rdx, rax
    rdx = t215;

    // 0x180987d3b: or rsi, qword ptr [rbp - 0x48]
    rsi = t216;

    // 0x180987d3f: imul rdx, rsi
    rdx = t217;

    // 0x180987d46: sub rdi, rdx
    rdi = t218;

    // 0x180987d53: add rax, rdi
    rax = t219;

    // 0x180987d56: add rdx, r9
    rdx = t220;

    // 0x180987d63: add rdi, rdx
    rdi = t221;

    // 0x180987d66: imul rax, rcx
    rax = v6735;

    // 0x180987d6a: add rdi, rax
    rdi = t222;

    // 0x180987d71: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4208;

    // 0x180987d78: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6262;

    // 0x180987d7c: sub rdx, rdi
    rdx = t223;

    // 0x180987d89: add rax, rdx
    rax = t224;

    // 0x180987d8c: imul rax, rsi
    rax = t225;

    // 0x180987d90: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6282;

    // 0x180987d97: sub rdx, rax
    rdx = t226;

    // 0x180987d9a: mov rsi, rdx
    rsi = v6820;

    // 0x180987da7: add rdx, rsi
    rdx = t227;

    // 0x180987daa: add rax, rdi
    rax = t228;

    // 0x180987db7: add rsi, rax
    rsi = t229;

    // 0x180987dba: imul rdx, rcx
    rdx = v6832;

    // 0x180987dbe: add rsi, rdx
    rsi = t230;

    // 0x180987dc8: or r12, qword ptr [rbp - 0xb0]
    r12 = v6333;

    // 0x180987dcf: mov rax, qword ptr [rbp - 0x108]
    rax = v3051;

    // 0x180987dd6: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3362;

    // 0x180987ddd: sub rdi, rax
    rdi = t231;

    // 0x180987de0: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4030;

    // 0x180987df4: add rdi, rax
    rdi = t232;

    // 0x180987df7: imul r12, rdi
    r12 = t233;

    // 0x180987dfb: sub r9, r12
    r9 = t234;

    // 0x180987dfe: add r9, rax
    r9 = t235;

    // 0x180987e01: imul r9, qword ptr [rbp - 0x18]
    r9 = v6932;

    // 0x180987e06: mov r10, qword ptr [rbp - 0x98]
    r10 = v2807;

    // 0x180987e0d: mov rax, qword ptr [rbp - 0x88]
    rax = v4017;

    // 0x180987e1a: mov rdx, rax
    rdx = v6956;

    // 0x180987e2a: imul r11, rax
    r11 = t236;

    // 0x180987e2e: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3503;

    // 0x180987e38: sub rdx, r11
    rdx = t237;

    // 0x180987e3b: mov rsi, rdx
    rsi = v6990;

    // 0x180987e48: add rdx, rsi
    rdx = t238;

    // 0x180987e4b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6358;

    // 0x180987e4f: imul rdx, rsi
    rdx = t239;

    // 0x180987e53: or rsi, rcx
    rsi = t240;

    // 0x180987e56: sub rdi, r12
    rdi = t241;

    // 0x180987e59: sub rdi, r9
    rdi = t242;

    // 0x180987e5c: imul rdi, rsi
    rdi = t243;

    // 0x180987e60: add r12, qword ptr [rbp - 0xa0]
    r12 = t244;

    // 0x180987e67: add r12, r9
    r12 = t245;

    // 0x180987e6a: add r12, rdi
    r12 = t246;

    // 0x180987e74: sub rax, r11
    rax = t247;

    // 0x180987e77: sub rax, rdx
    rax = t248;

    // 0x180987e7a: imul rax, rcx
    rax = v7086;

    // 0x180987e81: add r14, r11
    r14 = t249;

    // 0x180987e84: add r14, rdx
    r14 = t250;

    // 0x180987e91: add rcx, r14
    rcx = t251;

    // 0x180987e94: add rcx, rax
    rcx = t252;

    // 0x180987ea8: add rax, qword ptr [rbp - 0x20]
    rax = t253;

    // 0x180987eac: add rax, rbx
    rax = v7153;

    // 0x180987eb6: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3183;

    // 0x180987ebd: mov rax, qword ptr [rbp - 0x90]
    rax = v3989;

    // 0x180987ec7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4093;

    // 0x180987ecb: add rcx, rax
    rcx = t254;

    // 0x180987ece: add rcx, qword ptr [rbp - 8]
    rcx = t255;

    // 0x180987ed2: add rcx, qword ptr [rbp - 0x38]
    rcx = v7202;

    // 0x180987ed6: mov rdx, rcx
    rdx = v7210;

    // 0x180987ee3: add rdx, rcx
    rdx = t256;

    // 0x180987ee6: add rdx, 0x1c4a0
    rdx = t257;

    // 0x180987efe: add rdx, qword ptr [rbp - 0x68]
    rdx = t258;

    // 0x180987f02: imul rdx, qword ptr [rbp - 0x48]
    rdx = t259;

    // 0x180987f0a: add rax, rdx
    rax = t260;

    // 0x180987f14: add r13, rsi
    r13 = t261;

    // 0x180987f17: add r13, qword ptr [rbp - 0x50]
    r13 = t262;

    // 0x180987f1b: add r13, qword ptr [rbp - 0x80]
    r13 = t263;

    // 0x180987f1f: add r13, r15
    r13 = t264;

    // 0x180987f22: add r13, qword ptr [rbp - 0x70]
    r13 = v7314;

    // 0x180987f30: add rax, r13
    rax = t265;

    // 0x180987f33: add rax, qword ptr [rbp - 0x10]
    rax = t266;

    // 0x180987f37: mov r12, r8
    r12 = v6658;

    // 0x180987f41: pop rbp
    rbp = v2057;

    // 0x180398f99: mov rsp, r12
    rsp = v7348;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6650;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6765;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6862;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7059;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7132;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18019b1e8: mov rdi, rdx
    rdi = v7392;

    // 0x18019b1eb: shl rcx, 0x38
    rcx = t267;

    // 0x18019b1ef: or rdi, rcx
    rdi = t268;

    // 0x18019b1fc: mov rdx, rdi
    rdx = v7531;

    // 0x18019b1ff: imul rdx, rax
    rdx = t269;

    // 0x18019b203: mov r14, rdx
    r14 = v7542;

    // 0x18019b206: shr r14, 0x20
    r14 = t270;

    // 0x18019b20a: mov rcx, rdx
    rcx = v7542;

    // 0x18019b20d: shr rcx, 0x3c
    rcx = t271;

    // 0x18019b211: shr r14, cl
    r14 = t272;

    // 0x18019b214: mov esi, r8d
    rsi = t273;

    // 0x18019b217: xor r14, rdx
    r14 = t274;

    // 0x18019b21a: imul r14, rax
    r14 = t275;

    // 0x18019b21e: xor r14, rdi
    r14 = t276;

    // 0x18019b22b: imul rax, r14
    rax = t277;

    // 0x18019b236: neg rax
    rax = t278;

    // 0x18019b247: imul rax, r14
    rax = t279;

    // 0x18019b252: neg rax
    rax = t280;

    // 0x18019b255: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019b263: imul rax, r14
    rax = t281;

    // 0x18019b26e: neg rax
    rax = t282;

    // 0x18019b27f: imul rax, r14
    rax = t283;

    // 0x18019b28d: xor r8, rdi
    r8 = t284;

    // 0x18019b290: xor r8, rax
    r8 = t285;

    // 0x18019b29d: imul rax, r14
    rax = t286;

    // 0x18019b2a8: sub r9, rax
    r9 = t287;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef90;

    // 0x18000fb79: mov r11, rdx
    r11 = v7644;

    // 0x18000fb7c: mov r9, rcx
    r9 = v7608;

    // 0x18000fb89: mov rdx, r8
    rdx = v7661;

    // 0x18000fb8c: imul rdx, rax
    rdx = t288;

    // 0x18000fb90: mov r10, rdx
    r10 = v7740;

    // 0x18000fb93: shr r10, 0x20
    r10 = t289;

    // 0x18000fb97: mov rcx, rdx
    rcx = v7740;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t290;

    // 0x18000fb9e: shr r10, cl
    r10 = t291;

    // 0x18000fba1: xor r10, rdx
    r10 = t292;

    // 0x18000fba4: imul r10, rax
    r10 = t293;

    // 0x18000fba8: xor r10, r8
    r10 = t294;

    // 0x18000fbb5: imul rax, r10
    rax = t295;

    // 0x18000fbc3: xor rcx, rax
    rcx = t296;

    // 0x18000fbd0: imul rax, r10
    rax = t297;

    // 0x18000fbde: xor r8, rax
    r8 = t298;

    // 0x18000fbeb: imul rax, r10
    rax = t299;

    // 0x18000fbf9: xor rsi, rax
    rsi = t300;

    // 0x18000fbfc: mov r10, rcx
    r10 = v7795;

    // 0x18000fc04: mov rax, r10
    rax = v7832;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t301;
    *(uint8_t*)0x7fff001fee4e = t302;
    *(uint8_t*)0x7fff001fee4d = t303;
    *(uint8_t*)0x7fff001fee4c = t304;
    *(uint8_t*)0x7fff001fee4b = t305;
    *(uint8_t*)0x7fff001fee4a = t306;
    *(uint8_t*)0x7fff001fee49 = t307;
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
    *(uint8_t*)0x7fff001fee7f = t308;
    *(uint8_t*)0x7fff001fee7e = t309;
    *(uint8_t*)0x7fff001fee7d = t310;
    *(uint8_t*)0x7fff001fee7c = t311;
    *(uint8_t*)0x7fff001fee7b = t312;
    *(uint8_t*)0x7fff001fee7a = t313;
    *(uint8_t*)0x7fff001fee79 = t314;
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
    *(uint8_t*)0x7fff001fee27 = t315;
    *(uint8_t*)0x7fff001fee26 = t316;
    *(uint8_t*)0x7fff001fee25 = t317;
    *(uint8_t*)0x7fff001fee24 = t318;
    *(uint8_t*)0x7fff001fee23 = t319;
    *(uint8_t*)0x7fff001fee22 = t320;
    *(uint8_t*)0x7fff001fee21 = t321;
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
    *(uint8_t*)0x7fff001feebf = t322;
    *(uint8_t*)0x7fff001feebe = t323;
    *(uint8_t*)0x7fff001feebd = t324;
    *(uint8_t*)0x7fff001feebc = t325;
    *(uint8_t*)0x7fff001feebb = t326;
    *(uint8_t*)0x7fff001feeba = t327;
    *(uint8_t*)0x7fff001feeb9 = t328;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t329;
    *(uint8_t*)0x7fff001feec6 = t330;
    *(uint8_t*)0x7fff001feec5 = t331;
    *(uint8_t*)0x7fff001feec4 = t332;
    *(uint8_t*)0x7fff001feec3 = t333;
    *(uint8_t*)0x7fff001feec2 = t334;
    *(uint8_t*)0x7fff001feec1 = t335;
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
    *(uint8_t*)0x7fff001feee7 = t336;
    *(uint8_t*)0x7fff001feee6 = t337;
    *(uint8_t*)0x7fff001feee5 = t338;
    *(uint8_t*)0x7fff001feee4 = t339;
    *(uint8_t*)0x7fff001feee3 = t340;
    *(uint8_t*)0x7fff001feee2 = t341;
    *(uint8_t*)0x7fff001feee1 = t342;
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
    *(uint8_t*)0x7fff001feeff = t343;
    *(uint8_t*)0x7fff001feefe = t344;
    *(uint8_t*)0x7fff001feefd = t345;
    *(uint8_t*)0x7fff001feefc = t346;
    *(uint8_t*)0x7fff001feefb = t347;
    *(uint8_t*)0x7fff001feefa = t348;
    *(uint8_t*)0x7fff001feef9 = t349;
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
    *(uint8_t*)0x7fff001fef0f = t350;
    *(uint8_t*)0x7fff001fef0e = t351;
    *(uint8_t*)0x7fff001fef0d = t352;
    *(uint8_t*)0x7fff001fef0c = t353;
    *(uint8_t*)0x7fff001fef0b = t354;
    *(uint8_t*)0x7fff001fef0a = t355;
    *(uint8_t*)0x7fff001fef09 = t356;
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
    *(uint8_t*)0x7fff001fef37 = t357;
    *(uint8_t*)0x7fff001fef36 = t358;
    *(uint8_t*)0x7fff001fef35 = t359;
    *(uint8_t*)0x7fff001fef34 = t360;
    *(uint8_t*)0x7fff001fef33 = t361;
    *(uint8_t*)0x7fff001fef32 = t362;
    *(uint8_t*)0x7fff001fef31 = t363;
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
    *(uint8_t*)0x7fff001fef67 = t364;
    *(uint8_t*)0x7fff001fef66 = t365;
    *(uint8_t*)0x7fff001fef65 = t366;
    *(uint8_t*)0x7fff001fef64 = t367;
    *(uint8_t*)0x7fff001fef63 = t368;
    *(uint8_t*)0x7fff001fef62 = t369;
    *(uint8_t*)0x7fff001fef61 = t370;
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
    *(uint8_t*)0x7fff001fef7f = t371;
    *(uint8_t*)0x7fff001fef7e = t372;
    *(uint8_t*)0x7fff001fef7d = t373;
    *(uint8_t*)0x7fff001fef7c = t374;
    *(uint8_t*)0x7fff001fef7b = t375;
    *(uint8_t*)0x7fff001fef7a = t376;
    *(uint8_t*)0x7fff001fef79 = t377;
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
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t378;
    *(uint8_t*)0x7fff001fefbe = t379;
    *(uint8_t*)0x7fff001fefbd = t380;
    *(uint8_t*)0x7fff001fefbc = t381;
    *(uint8_t*)0x7fff001fefbb = t382;
    *(uint8_t*)0x7fff001fefba = t383;
    *(uint8_t*)0x7fff001fefb9 = t384;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b3699: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181657893: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816578a1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1816578b6: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180987061: push rbp
    *(uint8_t*)0x7fff001fee37 = t378;
    *(uint8_t*)0x7fff001fee36 = t379;
    *(uint8_t*)0x7fff001fee35 = t380;
    *(uint8_t*)0x7fff001fee34 = t381;
    *(uint8_t*)0x7fff001fee33 = t382;
    *(uint8_t*)0x7fff001fee32 = t383;
    *(uint8_t*)0x7fff001fee31 = t384;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18098709c: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2822;

    // 0x1809870ba: cmp r11, rax
    *(bytes<0>*)<sym> = 0x76549dce743db912;

    // 0x1809870cf: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb4263dac4123ef14;

    // 0x1809870d6: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x1809870e5: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb4263dac4123ef13;

    // 0x1809870ec: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2922;

    // 0x1809870ff: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v2807;

    // 0x18098710c: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v2969;

    // 0x180987144: cmp r11, rax
    *(bytes<0>*)<sym> = 0xbb8183f13c4a578;

    // 0x18098715e: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v3044;

    // 0x180987165: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x41;
    *(uint8_t*)0x7fff001fed2e = 0x32;
    *(uint8_t*)0x7fff001fed2d = 0x80;
    *(uint8_t*)0x7fff001fed2c = 0x63;
    *(uint8_t*)0x7fff001fed2b = 0x46;
    *(uint8_t*)0x7fff001fed2a = 0x35;
    *(uint8_t*)0x7fff001fed29 = 0x15;
    *(uint64_t*)0x7fff001fed28 = v3051;

    // 0x1809871aa: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v3040;

    // 0x1809871b1: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3155;

    // 0x1809871c9: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v3183;

    // 0x1809871d3: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3198;

    // 0x180987200: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3259;

    // 0x180987211: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x79;
    *(uint8_t*)0x7fff001fed96 = 0xe3;
    *(uint8_t*)0x7fff001fed95 = 0xb6;
    *(uint8_t*)0x7fff001fed94 = 0xe7;
    *(uint8_t*)0x7fff001fed93 = 0x5d;
    *(uint8_t*)0x7fff001fed92 = 0x16;
    *(uint8_t*)0x7fff001fed91 = 0xfe;
    *(uint64_t*)0x7fff001fed90 = v3276;

    // 0x18098721b: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3295;

    // 0x180987229: cmp r11, r15
    *(bytes<0>*)<sym> = 0x488a02e7cc508763;

    // 0x18098723c: cmp r11, r8
    *(bytes<0>*)<sym> = 0x488a02e7cc508764;

    // 0x18098725a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t385;
    *(uint8_t*)0x7fff001fed8e = t386;
    *(uint8_t*)0x7fff001fed8d = t387;
    *(uint8_t*)0x7fff001fed8c = t388;
    *(uint8_t*)0x7fff001fed8b = t389;
    *(uint8_t*)0x7fff001fed8a = t390;
    *(uint8_t*)0x7fff001fed89 = t391;
    *(uint64_t*)0x7fff001fed88 = v3362;

    // 0x18098726b: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3343;

    // 0x180987296: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t392;
    *(uint8_t*)0x7fff001fedf6 = t393;
    *(uint8_t*)0x7fff001fedf5 = t394;
    *(uint8_t*)0x7fff001fedf4 = t395;
    *(uint8_t*)0x7fff001fedf3 = t396;
    *(uint8_t*)0x7fff001fedf2 = t397;
    *(uint8_t*)0x7fff001fedf1 = t398;
    *(uint64_t*)0x7fff001fedf0 = v3462;

    // 0x1809872a4: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v2809;

    // 0x1809872b5: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xf3;
    *(uint8_t*)0x7fff001fed36 = 0xce;
    *(uint8_t*)0x7fff001fed35 = 0xb9;
    *(uint8_t*)0x7fff001fed34 = 0xbd;
    *(uint8_t*)0x7fff001fed33 = 0xb7;
    *(uint8_t*)0x7fff001fed32 = 0x4a;
    *(uint8_t*)0x7fff001fed31 = 0x41;
    *(uint64_t*)0x7fff001fed30 = v3503;

    // 0x1809872e1: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3564;

    // 0x180987317: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3633;

    // 0x1809873d6: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t399;
    *(uint8_t*)0x7fff001fed3e = t400;
    *(uint8_t*)0x7fff001fed3d = t401;
    *(uint8_t*)0x7fff001fed3c = t402;
    *(uint8_t*)0x7fff001fed3b = t403;
    *(uint8_t*)0x7fff001fed3a = t404;
    *(uint8_t*)0x7fff001fed39 = t405;
    *(uint64_t*)0x7fff001fed38 = v3707;

    // 0x180987439: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x180987444: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0xad;
    *(uint8_t*)0x7fff001feda6 = 0xfa;
    *(uint8_t*)0x7fff001feda5 = 0x45;
    *(uint8_t*)0x7fff001feda4 = 0x9;
    *(uint8_t*)0x7fff001feda3 = 0x96;
    *(uint8_t*)0x7fff001feda2 = 0x55;
    *(uint8_t*)0x7fff001feda1 = 0xa5;
    *(uint64_t*)0x7fff001feda0 = v3989;

    // 0x18098744f: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t406;
    *(uint8_t*)0x7fff001fedd6 = t407;
    *(uint8_t*)0x7fff001fedd5 = t408;
    *(uint8_t*)0x7fff001fedd4 = t409;
    *(uint8_t*)0x7fff001fedd3 = t410;
    *(uint8_t*)0x7fff001fedd2 = t411;
    *(uint8_t*)0x7fff001fedd1 = t412;
    *(uint64_t*)0x7fff001fedd0 = v4002;

    // 0x180987461: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4017;

    // 0x180987484: mov qword ptr [rcx + r10], r9
    *(uint8_t*)0x7fff001fed1f = t413;
    *(uint8_t*)0x7fff001fed1e = t414;
    *(uint8_t*)0x7fff001fed1d = t415;
    *(uint8_t*)0x7fff001fed1c = t416;
    *(uint8_t*)0x7fff001fed1b = t417;
    *(uint8_t*)0x7fff001fed1a = t418;
    *(uint8_t*)0x7fff001fed19 = t419;
    *(uint64_t*)0x7fff001fed18 = v4034;

    // 0x18098749c: cmp r8, rcx
    *(bytes<0>*)<sym> = t420;

    // 0x1809874a7: and ecx, eax
    *(bytes<0>*)<sym> = t421;

    // 0x180987563: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4288;

    // 0x180987574: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t422;
    *(uint8_t*)0x7fff001fedde = t423;
    *(uint8_t*)0x7fff001feddd = t424;
    *(uint8_t*)0x7fff001feddc = t425;
    *(uint8_t*)0x7fff001feddb = t426;
    *(uint8_t*)0x7fff001fedda = t427;
    *(uint8_t*)0x7fff001fedd9 = t428;
    *(uint64_t*)0x7fff001fedd8 = v4093;

    // 0x180987596: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t429;
    *(uint8_t*)0x7fff001fed4e = t430;
    *(uint8_t*)0x7fff001fed4d = t431;
    *(uint8_t*)0x7fff001fed4c = t432;
    *(uint8_t*)0x7fff001fed4b = t433;
    *(uint8_t*)0x7fff001fed4a = t434;
    *(uint8_t*)0x7fff001fed49 = t435;
    *(uint64_t*)0x7fff001fed48 = v4208;

    // 0x1809875c1: mov qword ptr [r15 + r12], rcx
    *(uint8_t*)0xeb3 = 0x0;
    *(uint8_t*)0xeb2 = 0x0;
    *(uint8_t*)0xeb1 = 0x0;
    *(uint8_t*)0xeb0 = 0x0;
    *(uint8_t*)0xeaf = 0x0;
    *(uint8_t*)0xeae = 0x0;
    *(uint8_t*)0xead = 0xe;
    *(uint64_t*)0xeac = v4399;

    // 0x1809875dd: cmp r8, rax
    *(bytes<0>*)<sym> = t436;

    // 0x1809875e8: movzx eax, dl
    *(bytes<0>*)<sym> = t437;
    *(bytes<0>*)<sym> = t438;

    // 0x1809875eb: and ecx, eax
    *(bytes<0>*)<sym> = t439;

    // 0x1809875f0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t440;
    *(uint8_t*)0x7fff001fedfe = t441;
    *(uint8_t*)0x7fff001fedfd = t442;
    *(uint8_t*)0x7fff001fedfc = t443;
    *(uint8_t*)0x7fff001fedfb = t444;
    *(uint8_t*)0x7fff001fedfa = t445;
    *(uint8_t*)0x7fff001fedf9 = t446;
    *(uint64_t*)0x7fff001fedf8 = v4462;

    // 0x1809876e4: mov edx, ebx
    *(bytes<0>*)<sym> = t447;

    // 0x1809876f9: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4785;

    // 0x18098771a: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0xc2;
    *(uint8_t*)0x7fff001fed56 = 0xcb;
    *(uint8_t*)0x7fff001fed55 = 0xc;
    *(uint8_t*)0x7fff001fed54 = 0x15;
    *(uint8_t*)0x7fff001fed53 = 0x64;
    *(uint8_t*)0x7fff001fed52 = 0xad;
    *(uint8_t*)0x7fff001fed51 = 0x2c;
    *(uint64_t*)0x7fff001fed50 = v4030;

    // 0x18098774b: mov qword ptr [rcx + r11], r15
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0xe;
    *(uint64_t*)0x0 = v4870;

    // 0x180987767: cmp r8, rax
    *(bytes<0>*)<sym> = 0x23a588bae329df34;

    // 0x1809877aa: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v4975;

    // 0x180987884: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t448;
    *(uint8_t*)0x7fff001fee0e = t449;
    *(uint8_t*)0x7fff001fee0d = t450;
    *(uint8_t*)0x7fff001fee0c = t451;
    *(uint8_t*)0x7fff001fee0b = t452;
    *(uint8_t*)0x7fff001fee0a = t453;
    *(uint8_t*)0x7fff001fee09 = t454;
    *(uint64_t*)0x7fff001fee08 = v5239;

    // 0x180987888: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5224;

    // 0x18098788f: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t455;
    *(uint8_t*)0x7fff001fed66 = t456;
    *(uint8_t*)0x7fff001fed65 = t457;
    *(uint8_t*)0x7fff001fed64 = t458;
    *(uint8_t*)0x7fff001fed63 = t459;
    *(uint8_t*)0x7fff001fed62 = t460;
    *(uint8_t*)0x7fff001fed61 = t461;
    *(uint64_t*)0x7fff001fed60 = v5019;

    // 0x180987899: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t462;
    *(uint8_t*)0x7fff001fee26 = t463;
    *(uint8_t*)0x7fff001fee25 = t464;
    *(uint8_t*)0x7fff001fee24 = t465;
    *(uint8_t*)0x7fff001fee23 = t466;
    *(uint8_t*)0x7fff001fee22 = t467;
    *(uint8_t*)0x7fff001fee21 = t468;
    *(uint64_t*)0x7fff001fee20 = v4570;

    // 0x1809878ad: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v5303;

    // 0x1809878c5: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t469;
    *(uint8_t*)0x7fff001fee16 = t470;
    *(uint8_t*)0x7fff001fee15 = t471;
    *(uint8_t*)0x7fff001fee14 = t472;
    *(uint8_t*)0x7fff001fee13 = t473;
    *(uint8_t*)0x7fff001fee12 = t474;
    *(uint8_t*)0x7fff001fee11 = t475;
    *(uint64_t*)0x7fff001fee10 = v4929;

    // 0x1809878fb: cmp r9, rcx
    *(bytes<0>*)<sym> = t476;

    // 0x180987907: movzx ecx, bl
    *(bytes<0>*)<sym> = t477;
    *(bytes<0>*)<sym> = t478;

    // 0x18098790a: and esi, ecx
    *(bytes<0>*)<sym> = t479;

    // 0x18098790f: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t480;
    *(uint8_t*)0x7fff001fedee = t481;
    *(uint8_t*)0x7fff001feded = t482;
    *(uint8_t*)0x7fff001fedec = t483;
    *(uint8_t*)0x7fff001fedeb = t484;
    *(uint8_t*)0x7fff001fedea = t485;
    *(uint8_t*)0x7fff001fede9 = t486;
    *(uint64_t*)0x7fff001fede8 = v5424;

    // 0x18098793f: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t487;
    *(uint8_t*)0x7fff001fedce = t488;
    *(uint8_t*)0x7fff001fedcd = t489;
    *(uint8_t*)0x7fff001fedcc = t490;
    *(uint8_t*)0x7fff001fedcb = t491;
    *(uint8_t*)0x7fff001fedca = t492;
    *(uint8_t*)0x7fff001fedc9 = t493;
    *(uint64_t*)0x7fff001fedc8 = v5493;

    // 0x18098796a: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t494;
    *(uint8_t*)0x7fff001fed76 = t495;
    *(uint8_t*)0x7fff001fed75 = t496;
    *(uint8_t*)0x7fff001fed74 = t497;
    *(uint8_t*)0x7fff001fed73 = t498;
    *(uint8_t*)0x7fff001fed72 = t499;
    *(uint8_t*)0x7fff001fed71 = t500;
    *(uint64_t*)0x7fff001fed70 = v5561;

    // 0x180987a40: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5794;

    // 0x180987a8f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xded2cfce545014ac;

    // 0x180987ac3: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5948;

    // 0x180987adc: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t501;
    *(uint8_t*)0x7fff001fee2e = t502;
    *(uint8_t*)0x7fff001fee2d = t503;
    *(uint8_t*)0x7fff001fee2c = t504;
    *(uint8_t*)0x7fff001fee2b = t505;
    *(uint8_t*)0x7fff001fee2a = t506;
    *(uint8_t*)0x7fff001fee29 = t507;
    *(uint64_t*)0x7fff001fee28 = v5986;

    // 0x180987b3d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t508;
    *(uint8_t*)0x7fff001fee26 = t509;
    *(uint8_t*)0x7fff001fee25 = t510;
    *(uint8_t*)0x7fff001fee24 = t511;
    *(uint8_t*)0x7fff001fee23 = t512;
    *(uint8_t*)0x7fff001fee22 = t513;
    *(uint8_t*)0x7fff001fee21 = t514;
    *(uint64_t*)0x7fff001fee20 = v6123;

    // 0x180987b6e: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6182;

    // 0x180987ba3: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xfa;
    *(uint8_t*)0x7fff001fee0e = 0x61;
    *(uint8_t*)0x7fff001fee0d = 0xb0;
    *(uint8_t*)0x7fff001fee0c = 0xb9;
    *(uint8_t*)0x7fff001fee0b = 0xcd;
    *(uint8_t*)0x7fff001fee0a = 0xfe;
    *(uint8_t*)0x7fff001fee09 = 0x71;
    *(uint64_t*)0x7fff001fee08 = v6233;

    // 0x180987bc1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xcf;
    *(uint8_t*)0x7fff001fee06 = 0xba;
    *(uint8_t*)0x7fff001fee05 = 0x3b;
    *(uint8_t*)0x7fff001fee04 = 0x55;
    *(uint8_t*)0x7fff001fee03 = 0x75;
    *(uint8_t*)0x7fff001fee02 = 0x9a;
    *(uint8_t*)0x7fff001fee01 = 0x24;
    *(uint64_t*)0x7fff001fee00 = v6262;

    // 0x180987bd2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xd4;
    *(uint8_t*)0x7fff001fedbe = 0x8;
    *(uint8_t*)0x7fff001fedbd = 0x85;
    *(uint8_t*)0x7fff001fedbc = 0x39;
    *(uint8_t*)0x7fff001fedbb = 0xa6;
    *(uint8_t*)0x7fff001fedba = 0x40;
    *(uint8_t*)0x7fff001fedb9 = 0x16;
    *(uint64_t*)0x7fff001fedb8 = v6282;

    // 0x180987c1f: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t515;
    *(uint8_t*)0x7fff001fee16 = t516;
    *(uint8_t*)0x7fff001fee15 = t517;
    *(uint8_t*)0x7fff001fee14 = t518;
    *(uint8_t*)0x7fff001fee13 = t519;
    *(uint8_t*)0x7fff001fee12 = t520;
    *(uint8_t*)0x7fff001fee11 = t521;
    *(uint64_t*)0x7fff001fee10 = v6369;

    // 0x180987c3e: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t522;
    *(uint8_t*)0x7fff001fee2e = t523;
    *(uint8_t*)0x7fff001fee2d = t524;
    *(uint8_t*)0x7fff001fee2c = t525;
    *(uint8_t*)0x7fff001fee2b = t526;
    *(uint8_t*)0x7fff001fee2a = t527;
    *(uint8_t*)0x7fff001fee29 = t528;
    *(uint64_t*)0x7fff001fee28 = v6418;

    // 0x180987c45: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t529;
    *(uint8_t*)0x7fff001fedf6 = t530;
    *(uint8_t*)0x7fff001fedf5 = t531;
    *(uint8_t*)0x7fff001fedf4 = t532;
    *(uint8_t*)0x7fff001fedf3 = t533;
    *(uint8_t*)0x7fff001fedf2 = t534;
    *(uint8_t*)0x7fff001fedf1 = t535;
    *(uint64_t*)0x7fff001fedf0 = v6358;

    // 0x180987c8e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t536;
    *(uint8_t*)0x7fff001fede6 = t537;
    *(uint8_t*)0x7fff001fede5 = t538;
    *(uint8_t*)0x7fff001fede4 = t539;
    *(uint8_t*)0x7fff001fede3 = t540;
    *(uint8_t*)0x7fff001fede2 = t541;
    *(uint8_t*)0x7fff001fede1 = t542;
    *(uint64_t*)0x7fff001fede0 = v6495;

    // 0x180987ca6: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t543;
    *(uint8_t*)0x7fff001fedb6 = t544;
    *(uint8_t*)0x7fff001fedb5 = t545;
    *(uint8_t*)0x7fff001fedb4 = t546;
    *(uint8_t*)0x7fff001fedb3 = t547;
    *(uint8_t*)0x7fff001fedb2 = t548;
    *(uint8_t*)0x7fff001fedb1 = t549;
    *(uint64_t*)0x7fff001fedb0 = v6528;

    // 0x180987cf7: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6609;

    // 0x180987cff: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6624;

    // 0x180987d19: mov qword ptr [r8], rax
    *(uint8_t*)0x7fff001fee47 = t550;
    *(uint8_t*)0x7fff001fee46 = t551;
    *(uint8_t*)0x7fff001fee45 = t552;
    *(uint8_t*)0x7fff001fee44 = t553;
    *(uint8_t*)0x7fff001fee43 = t554;
    *(uint8_t*)0x7fff001fee42 = t555;
    *(uint8_t*)0x7fff001fee41 = t556;
    *(uint64_t*)0x7fff001fee40 = v6660;

    // 0x180987d1c: mov qword ptr [r8 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t557;
    *(uint8_t*)0x7fff001fee7e = t558;
    *(uint8_t*)0x7fff001fee7d = t559;
    *(uint8_t*)0x7fff001fee7c = t560;
    *(uint8_t*)0x7fff001fee7b = t561;
    *(uint8_t*)0x7fff001fee7a = t562;
    *(uint8_t*)0x7fff001fee79 = t563;
    *(uint64_t*)0x7fff001fee78 = v6650;

    // 0x180987d6d: mov qword ptr [r8 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t564;
    *(uint8_t*)0x7fff001feebe = t565;
    *(uint8_t*)0x7fff001feebd = t566;
    *(uint8_t*)0x7fff001feebc = t567;
    *(uint8_t*)0x7fff001feebb = t568;
    *(uint8_t*)0x7fff001feeba = t569;
    *(uint8_t*)0x7fff001feeb9 = t570;
    *(uint64_t*)0x7fff001feeb8 = v6765;

    // 0x180987dc1: mov qword ptr [r8 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t571;
    *(uint8_t*)0x7fff001feec6 = t572;
    *(uint8_t*)0x7fff001feec5 = t573;
    *(uint8_t*)0x7fff001feec4 = t574;
    *(uint8_t*)0x7fff001feec3 = t575;
    *(uint8_t*)0x7fff001feec2 = t576;
    *(uint8_t*)0x7fff001feec1 = t577;
    *(uint64_t*)0x7fff001feec0 = v6862;

    // 0x180987e6d: mov qword ptr [r8 + 0x120], r12
    *(uint8_t*)0x7fff001fef67 = t578;
    *(uint8_t*)0x7fff001fef66 = t579;
    *(uint8_t*)0x7fff001fef65 = t580;
    *(uint8_t*)0x7fff001fef64 = t581;
    *(uint8_t*)0x7fff001fef63 = t582;
    *(uint8_t*)0x7fff001fef62 = t583;
    *(uint8_t*)0x7fff001fef61 = t584;
    *(uint64_t*)0x7fff001fef60 = v7059;

    // 0x180987e97: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t585;
    *(uint8_t*)0x7fff001fefb6 = t586;
    *(uint8_t*)0x7fff001fefb5 = t587;
    *(uint8_t*)0x7fff001fefb4 = t588;
    *(uint8_t*)0x7fff001fefb3 = t589;
    *(uint8_t*)0x7fff001fefb2 = t590;
    *(uint8_t*)0x7fff001fefb1 = t591;
    *(uint64_t*)0x7fff001fefb0 = v7132;

    // 0x180987eaf: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t592;
    *(uint8_t*)0x7fff001fefde = t593;
    *(uint8_t*)0x7fff001fefdd = t594;
    *(uint8_t*)0x7fff001fefdc = t595;
    *(uint8_t*)0x7fff001fefdb = t596;
    *(uint8_t*)0x7fff001fefda = t597;
    *(uint8_t*)0x7fff001fefd9 = t598;
    *(uint64_t*)0x7fff001fefd8 = v7161;

    // 0x180987eed: mov qword ptr [r8 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t599;
    *(uint8_t*)0x7fff001fefe6 = t600;
    *(uint8_t*)0x7fff001fefe5 = t601;
    *(uint8_t*)0x7fff001fefe4 = t602;
    *(uint8_t*)0x7fff001fefe3 = t603;
    *(uint8_t*)0x7fff001fefe2 = t604;
    *(uint8_t*)0x7fff001fefe1 = t605;
    *(uint64_t*)0x7fff001fefe0 = v7230;

    // 0x180987f0d: mov qword ptr [r8 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t606;
    *(uint8_t*)0x7fff001fefee = t607;
    *(uint8_t*)0x7fff001fefed = t608;
    *(uint8_t*)0x7fff001fefec = t609;
    *(uint8_t*)0x7fff001fefeb = t610;
    *(uint8_t*)0x7fff001fefea = t611;
    *(uint8_t*)0x7fff001fefe9 = t612;
    *(uint64_t*)0x7fff001fefe8 = v7271;

    // 0x180398f9c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x8f;
    *(uint64_t*)0x7fff001fee38 = 0x180398fa1;

    // 0x180398fa9: call 0x18019b1dd
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x8f;
    *(uint64_t*)0x7fff001feff8 = 0x180398fae;

    // 0x18019b1dd: push r15
    *(uint8_t*)0x7fff001feff7 = t613;
    *(uint8_t*)0x7fff001feff6 = t614;
    *(uint8_t*)0x7fff001feff5 = t615;
    *(uint8_t*)0x7fff001feff4 = t616;
    *(uint8_t*)0x7fff001feff3 = t617;
    *(uint8_t*)0x7fff001feff2 = t618;
    *(uint8_t*)0x7fff001feff1 = t619;
    *(uint64_t*)0x7fff001feff0 = v7398;

    // 0x18019b1df: push r14
    *(uint8_t*)0x7fff001fefef = t620;
    *(uint8_t*)0x7fff001fefee = t621;
    *(uint8_t*)0x7fff001fefed = t622;
    *(uint8_t*)0x7fff001fefec = t623;
    *(uint8_t*)0x7fff001fefeb = t624;
    *(uint8_t*)0x7fff001fefea = t625;
    *(uint8_t*)0x7fff001fefe9 = t626;
    *(uint64_t*)0x7fff001fefe8 = v7402;

    // 0x18019b1e1: push rsi
    *(uint8_t*)0x7fff001fefe7 = t627;
    *(uint8_t*)0x7fff001fefe6 = t628;
    *(uint8_t*)0x7fff001fefe5 = t629;
    *(uint8_t*)0x7fff001fefe4 = t630;
    *(uint8_t*)0x7fff001fefe3 = t631;
    *(uint8_t*)0x7fff001fefe2 = t632;
    *(uint8_t*)0x7fff001fefe1 = t633;
    *(uint64_t*)0x7fff001fefe0 = v7418;

    // 0x18019b1e2: push rdi
    *(uint8_t*)0x7fff001fefdf = t634;
    *(uint8_t*)0x7fff001fefde = t635;
    *(uint8_t*)0x7fff001fefdd = t636;
    *(uint8_t*)0x7fff001fefdc = t637;
    *(uint8_t*)0x7fff001fefdb = t638;
    *(uint8_t*)0x7fff001fefda = t639;
    *(uint8_t*)0x7fff001fefd9 = t640;
    *(uint64_t*)0x7fff001fefd8 = v7376;

    // 0x18019b1e3: push rbx
    *(uint8_t*)0x7fff001fefd7 = t641;
    *(uint8_t*)0x7fff001fefd6 = t642;
    *(uint8_t*)0x7fff001fefd5 = t643;
    *(uint8_t*)0x7fff001fefd4 = t644;
    *(uint8_t*)0x7fff001fefd3 = t645;
    *(uint8_t*)0x7fff001fefd2 = t646;
    *(uint8_t*)0x7fff001fefd1 = t647;
    *(uint64_t*)0x7fff001fefd0 = v7410;

    // 0x18019b214: mov esi, r8d
    *(bytes<0>*)<sym> = t648;

    // 0x18019b2ab: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0xb2;
    *(uint64_t*)0x7fff001fefa8 = 0x18019b2ae;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fefa7 = t649;
    *(uint8_t*)0x7fff001fefa6 = t650;
    *(uint8_t*)0x7fff001fefa5 = t651;
    *(uint8_t*)0x7fff001fefa4 = t652;
    *(uint8_t*)0x7fff001fefa3 = t653;
    *(uint8_t*)0x7fff001fefa2 = t654;
    *(uint8_t*)0x7fff001fefa1 = t655;
    *(uint64_t*)0x7fff001fefa0 = v7572;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef9f = t656;
    *(uint8_t*)0x7fff001fef9e = t657;
    *(uint8_t*)0x7fff001fef9d = t658;
    *(uint8_t*)0x7fff001fef9c = t659;
    *(uint8_t*)0x7fff001fef9b = t660;
    *(uint8_t*)0x7fff001fef9a = t661;
    *(uint8_t*)0x7fff001fef99 = t662;
    *(uint64_t*)0x7fff001fef98 = v7531;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7626;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t663;
```
