# Devirtualized pseudocode — chain bdll_1803ca65e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ca65e` |
| seed | `0xebb3a8975eecd123` |
| insns_emulated | `4000` |
| expected_insns | `1910` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd24e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1785 |
| raw mem_writes | 6057 |
| stmts after lifting | 3966 |
| constant-only writes before fold | 2032 |
| constant-only writes after fold  | 2032 |
| byte-stores coalesced | 289 |
| stmts killed by DCE | 1346 |
| CSE duplicate RHS avoided | 26 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.67 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd250
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3527)
    t2 = zext<?>(v3530)
    t3 = zext<?>(v3547)
    t4 = zext<?>(v3550)
    t5 = (v3558 >> 0x1a)
    t6 = zext<?>(v3567)
    t7 = zext<?>(v3570)
    t8 = zext<?>(v3595)
    t9 = zext<?>(v3611)
   t10 = (v3612 << 0x1a)
   t11 = (v3551 | v3622)
   t12 = zext<?>(v3636)
   t13 = (v3644 >> 0x34)
   t14 = zext<?>(v3672)
   t15 = concat(extract<63:16>(v3673), (extract<15:0>(v3657) + zext<?>(v3666)))
   t16 = zext<?>(v3695)
   t17 = (v3696 << 0x34)
   t18 = (v3629 & v3705)
   t19 = (v3707 | v3698)
   t20 = (v3788 - v3714)
   t21 = zext<?>(v3806)
   t22 = zext<?>(v3809)
   t23 = concat(0x0, ((v3826 == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v3834)
   t25 = (v3837 << 0x1a)
   t26 = (v3810 | v3839)
   t27 = concat(0x0, ((v3865 == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v3869)
   t29 = zext<?>(v3877)
   t30 = (v3878 << 0x34)
   t31 = (v3846 & v3705)
   t32 = (v3895 | v3886)
   t33 = (v3909 - v3902)
   t34 = zext<?>(v4247)
   t35 = zext<?>(v4250)
   t36 = concat(0x0, (((~(v4267) & ~(v4271)) == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v4296)
   t38 = zext<?>(v4305)
   t39 = (v4306 << 0x1a)
   t40 = (v4251 | v4316)
   t41 = zext<?>(v4330)
   t42 = concat(extract<63:8>(v4316), (((~(v4340) & ~(v4344)) == 1) ? 0x1 : 0x0))
   t43 = concat(0x0, ((((~(v4267) & ~(v4271)) == 1) ? 0x1 : 0x0) | (((~(v4340) & ~(v4344)) == 1) ? 0x1 : 0x0)))
   t44 = zext<?>(v4356)
   t45 = zext<?>(v4361)
   t46 = zext<?>(v4370)
   t47 = (v4371 << 0x34)
   t48 = (v4323 & v4211)
   t49 = (v4238 + v4245)
   t50 = (v4400 - v4392)
   t51 = (v4385 + v4402)
   t52 = (v4410 + v4378)
   t53 = (v4402 + v4220)
   t54 = zext<?>(v4481)
   t55 = zext<?>(v4484)
   t56 = zext<?>(v4492)
   t57 = zext<?>(v4495)
   t58 = (v4503 >> 0x1a)
   t59 = zext<?>(v4512)
   t60 = zext<?>(v4515)
   t61 = zext<?>(v4531)
   t62 = (v4532 << 0x1a)
   t63 = (v4496 | v4542)
   t64 = zext<?>(v4556)
   t65 = (v4479 >> 0x34)
   t66 = concat(extract<63:16>(v4564), (extract<15:0>(v4564) + zext<?>(v4573)))
   t67 = zext<?>(v4607)
   t68 = (v4608 << 0x34)
   t69 = (v4549 & v4617)
   t70 = (v4619 | v4610)
   t71 = (v4626 - v4472)
   t72 = (v4652 + v4644)
   t73 = (v4762 - v4760)
   t74 = (v4778 + v4770)
   t75 = (v4710 + v4760)
   t76 = zext<?>(v5060)
   t77 = zext<?>(v5063)
   t78 = concat(0x0, ((v5080 == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v5090)
   t80 = (v5093 << 0x1a)
   t81 = (v5064 | v5095)
   t82 = concat(0x0, ((v5121 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v5125)
   t84 = zext<?>(v5135)
   t85 = (v5136 << 0x34)
   t86 = (v5102 & v4617)
   t87 = (v5151 | v5144)
   t88 = (v5167 - v5160)
   t89 = zext<?>(v5183)
   t90 = zext<?>(v5186)
   t91 = zext<?>(v5204)
   t92 = zext<?>(v5213)
   t93 = (v5205 << 0x1a)
   t94 = (v5187 | v5221)
   t95 = concat(extract<63:16>(v5243), (extract<15:0>(v5243) + zext<?>(v5237)))
   t96 = (v5228 & v5158)
   t97 = zext<?>(v5261)
   t98 = (v5262 << 0x34)
   t99 = (v5253 | v5264)
  t100 = (v5289 - v5271)
  t101 = (v6241 ^ v6237)
  t102 = (v6243 * v6237)
  t103 = (v6254 >> 0x3c)
  t104 = (v6263 >> 0x20)
  t105 = (v6265 >> (zext<64>(extract<7:0>(v6256)) & 0x3f))
  t106 = (v6272 ^ v6250)
  t107 = (v6300 ^ v6298)
  t108 = (v6302 * v6298)
  t109 = (v6313 >> 0x3c)
  t110 = (v6322 >> 0x20)
  t111 = (v6324 >> (zext<64>(extract<7:0>(v6315)) & 0x3f))
  t112 = (v6331 ^ v6309)
  t113 = (v6338 * v6298)
  t114 = (v6291 * v6237)
  t115 = (v6389 ^ v6345)
  t116 = concat(0x7fff001fec, ((v6408 == 1) ? 0x1 : 0x0))
  t117 = (v6418 ^ v6416)
  t118 = (v6420 * v6416)
  t119 = (v6431 >> 0x3c)
  t120 = (v6440 >> 0x20)
  t121 = (v6442 >> (zext<64>(extract<7:0>(v6433)) & 0x3f))
  t122 = (v6449 ^ v6427)
  t123 = (v6456 * v6416)
  t124 = (v6463 ^ v6345)
  t125 = concat(0x0, ((v6482 == 1) ? 0x1 : 0x0))
  t126 = (v6492 ^ v6490)
  t127 = (v6494 * v6490)
  t128 = (v6505 >> 0x3c)
  t129 = (v6514 >> 0x20)
  t130 = (v6516 >> (zext<64>(extract<7:0>(v6507)) & 0x3f))
  t131 = (v6523 ^ v6501)
  t132 = (v6530 * v6490)
  t133 = (v6537 ^ v6345)
  t134 = concat(0x0, ((v6556 == 1) ? 0x1 : 0x0))
  t135 = (v6566 ^ v6564)
  t136 = (v6568 * v6564)
  t137 = (v6579 >> 0x3c)
  t138 = (v6588 >> 0x20)
  t139 = (v6590 >> (zext<64>(extract<7:0>(v6581)) & 0x3f))
  t140 = (v6597 ^ v6575)
  t141 = (v6604 * v6564)
  t142 = (v6611 ^ v6345)
  t143 = (v6651 + v6643)
  t144 = zext<?>(v6661)
  t145 = concat(extract<63:8>(v6662), (((v6482 == 1) ? 0x1 : 0x0) & ((v6408 == 1) ? 0x1 : 0x0)))
  t146 = concat(extract<63:8>(v6662), ((((v6482 == 1) ? 0x1 : 0x0) & ((v6408 == 1) ? 0x1 : 0x0)) & ((v6556 == 1) ? 0x1 : 0x0)))
  t147 = zext<?>(v6679)
  t148 = concat(0x881ebc19740ae9, ((v6556 == 1) ? 0x1 : 0x0))
  t149 = concat(0x881ebc19740ae9, (((v6556 == 1) ? 0x1 : 0x0) & ((v6408 == 1) ? 0x1 : 0x0)))
  t150 = concat(0x881ebc19740ae9, ((((v6556 == 1) ? 0x1 : 0x0) & ((v6408 == 1) ? 0x1 : 0x0)) & ((v6482 == 1) ? 0x1 : 0x0)))
  t151 = zext<?>(v7505)
  t152 = zext<?>(v7529)
  t153 = (v7816 * v4626)
  t154 = (v7818 - v7822)
  t155 = (v7838 * v7822)
  t156 = (v8597 + v6615)
  t157 = (v9092 & v9090)
  t158 = (0x298 + v9051)
  t159 = (v9101 & v9090)
  t160 = (v9110 >> 0x25)
  t161 = zext<?>(v9127)
  t162 = zext<?>(v9130)
  t163 = (v9131 << 0x25)
  t164 = (v9103 - v9146)
  t165 = (v9148 + v9139)
  t166 = (v9051 + v9179)
  t167 = (v9181 & v9090)
  t168 = zext<?>(v9198)
  t169 = zext<?>(v9201)
  t170 = (v9202 << 0x25)
  t171 = (v9183 - v9146)
  t172 = (v9217 + v9210)
  t173 = (v9051 + 0x2c8)
  t174 = (v9261 & v9090)
  t175 = zext<?>(v9284)
  t176 = (v9285 << 0x25)
  t177 = (v9269 - v9146)
  t178 = (v9300 + v9293)
  t179 = (v9320 ^ v9318)
  t180 = (v9322 * v9318)
  t181 = (v9333 >> 0x3c)
  t182 = (v9342 >> 0x20)
  t183 = (v9344 >> (zext<64>(extract<7:0>(v9335)) & 0x3f))
  t184 = (v9351 ^ v9329)
  t185 = (v9369 ^ v9367)
  t186 = (v9371 * v9367)
  t187 = (v9382 >> 0x3c)
  t188 = (v9391 >> 0x20)
  t189 = (v9393 >> (zext<64>(extract<7:0>(v9384)) & 0x3f))
  t190 = (v9365 * v9318)
  t191 = (v9400 ^ v9378)
  t192 = (v9411 * v9367)
  t193 = (v9424 ^ v9422)
  t194 = (v9428 * v9422)
  t195 = (v9439 >> 0x3c)
  t196 = (v9448 >> 0x20)
  t197 = (v9450 >> (zext<64>(extract<7:0>(v9441)) & 0x3f))
  t198 = (v9457 ^ v9435)
  t199 = (v9464 * v9422)
  t200 = (v9471 ^ v9418)
  t201 = (v9482 ^ v9475)
  t202 = (v9493 ^ v9491)
  t203 = (v9506 * v9491)
  t204 = (v9517 >> 0x3c)
  t205 = (v9526 >> 0x20)
  t206 = (v9528 >> (zext<64>(extract<7:0>(v9519)) & 0x3f))
  t207 = (v9535 ^ v9513)
  t208 = (v9542 * v9491)
  t209 = (v9549 ^ v9418)
  t210 = (v9560 ^ v9553)
  t211 = (v9407 ^ v9418)
  t212 = (v9602 + v9584)
  t213 = (v9562 | v9484)
  t214 = concat(0x0, ((v9624 == 1) ? 0x1 : 0x0))
  t215 = (v9630 ^ v9628)
  t216 = (v9632 * v9628)
  t217 = (v9643 >> 0x3c)
  t218 = (v9652 >> 0x20)
  t219 = (v9654 >> (zext<64>(extract<7:0>(v9645)) & 0x3f))
  t220 = (v9661 ^ v9639)
  t221 = (v9668 * v9628)
  t222 = (v9675 ^ v9418)
  t223 = concat(0x0, ((v9694 == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v9700)
  t225 = (v9604 * v9701)
  t226 = (v9996 - v9719)
  t227 = (v10006 + v9719)
  t228 = (v10208 - v10200)
  t229 = (v10218 + v10210)
  t230 = (v10270 ^ v10268)
  t231 = (v10272 * v10268)
  t232 = (v10283 >> 0x3c)
  t233 = (v10292 >> 0x20)
  t234 = (v10294 >> (zext<64>(extract<7:0>(v10285)) & 0x3f))
  t235 = (v10301 ^ v10279)
  t236 = (v10317 ^ v10315)
  t237 = (v10319 * v10315)
  t238 = (v10330 >> 0x3c)
  t239 = (v10339 >> 0x20)
  t240 = (v10341 >> (zext<64>(extract<7:0>(v10332)) & 0x3f))
  t241 = (v10308 * v10268)
  t242 = (v10348 ^ v10326)
  t243 = (v10359 * v10315)
  t244 = (v10355 ^ v10366)
  t245 = (v10379 ^ v10377)
  t246 = (v10381 * v10377)
  t247 = (v10392 >> 0x3c)
  t248 = (v10401 >> 0x20)
  t249 = (v10403 >> (zext<64>(extract<7:0>(v10394)) & 0x3f))
  t250 = (v10417 ^ v10370)
  t251 = (v10410 ^ v10388)
  t252 = (v10439 * v10377)
  t253 = (v10446 ^ v10366)
  t254 = (v10457 ^ v10450)
  t255 = (v10497 - v10258)
  t256 = (v10524 | v10459)
  t257 = concat(extract<63:8>(v10426), ((v10531 == 1) ? 0x1 : 0x0))
  t258 = (v10537 ^ v10535)
  t259 = (v10539 * v10535)
  t260 = (v10550 >> 0x3c)
  t261 = (v10559 >> 0x20)
  t262 = (v10561 >> (zext<64>(extract<7:0>(v10552)) & 0x3f))
  t263 = (v10568 ^ v10546)
  t264 = (v10575 * v10535)
  t265 = concat(extract<63:8>(v10426), (((v10531 == 1) ? 0x1 : 0x0) & 0x1))
  t266 = (v10582 ^ v10366)
  t267 = (v10600 ^ v10593)
  t268 = concat(0x0, ((v10614 == 1) ? 0x1 : 0x0))
  t269 = (v10266 ^ v10631)
  t270 = (v10633 * v10631)
  t271 = (v10644 >> 0x3c)
  t272 = (v10653 >> 0x20)
  t273 = (v10655 >> (zext<64>(extract<7:0>(v10646)) & 0x3f))
  t274 = zext<?>(v10670)
  t275 = zext<?>(v10673)
  t276 = (v10662 ^ v10640)
  t277 = (v10705 ^ v10703)
  t278 = (v10707 * v10703)
  t279 = (v10718 >> 0x3c)
  t280 = (v10727 >> 0x20)
  t281 = (v10729 >> (zext<64>(extract<7:0>(v10720)) & 0x3f))
  t282 = (v10694 * v10631)
  t283 = (v10743 ^ v10366)
  t284 = (v10736 ^ v10714)
  t285 = (v10765 * v10703)
  t286 = (v10778 ^ v10776)
  t287 = (v10780 * v10776)
  t288 = (v10791 >> 0x3c)
  t289 = (v10800 >> 0x20)
  t290 = (v10802 >> (zext<64>(extract<7:0>(v10793)) & 0x3f))
  t291 = (v10809 ^ v10787)
  t292 = (v10816 * v10776)
  t293 = (v10747 - v10258)
  t294 = (v10838 - v10520)
  t295 = (v10857 + v10865)
  t296 = (v10867 * v10681)
  t297 = (v10520 + v10875)
  t298 = (v10890 + v10258)
  t299 = (v10900 - v10892)
  t300 = (v10823 ^ v10772)
  t301 = concat(extract<63:8>(v10681), ((v10942 == 1) ? 0x1 : 0x0))
  t302 = (v10952 ^ v10950)
  t303 = (v10954 * v10950)
  t304 = (v10965 >> 0x3c)
  t305 = (v10974 >> 0x20)
  t306 = (v10976 >> (zext<64>(extract<7:0>(v10967)) & 0x3f))
  t307 = (v10983 ^ v10961)
  t308 = (v10990 * v10950)
  t309 = (v10997 ^ v10772)
  t310 = concat(0x0, ((v11023 == 1) ? 0x1 : 0x0))
  t311 = (v11029 ^ v11027)
  t312 = (v11031 * v11027)
  t313 = (v11042 >> 0x3c)
  t314 = (v11051 >> 0x20)
  t315 = (v11053 >> (zext<64>(extract<7:0>(v11044)) & 0x3f))
  t316 = (v11060 ^ v11038)
  t317 = (v11067 * v11027)
  t318 = concat(extract<63:8>(v10681), (((v10942 == 1) ? 0x1 : 0x0) & ((v11023 == 1) ? 0x1 : 0x0)))
  t319 = concat(extract<63:8>(v10681), ((((v10942 == 1) ? 0x1 : 0x0) & ((v11023 == 1) ? 0x1 : 0x0)) & 0x1))
  t320 = (v11074 ^ v10772)
  t321 = concat(0x0, ((v11114 == 1) ? 0x1 : 0x0))
  t322 = (v10701 ^ v11280)
  t323 = (v11282 * v11280)
  t324 = (v11293 >> 0x3c)
  t325 = (v11302 >> 0x20)
  t326 = (v11304 >> (zext<64>(extract<7:0>(v11295)) & 0x3f))
  t327 = (v11311 ^ v11289)
  t328 = (v11337 * v11344)
  t329 = (v11346 ^ v10772)
  t330 = (v11350 - v10258)
  t331 = (v11368 - v10520)
  t332 = (v11376 - v10875)
  t333 = (v11384 - v10923)
  t334 = (v11400 + v11392)
  t335 = (v10892 + v11116)
  t336 = (v11410 + v10923)
  t337 = (v11426 + v11418)
  t338 = zext<?>(v11437)
  t339 = zext<?>(v11440)
  t340 = (v11402 * v11441)
  t341 = (v11428 + v11448)
  t342 = (v11484 * v11532)
  t343 = concat(0x0, (((v11114 == 1) ? 0x1 : 0x0) & ((v10942 == 1) ? 0x1 : 0x0)))
  t344 = concat(0x0, ((((v11114 == 1) ? 0x1 : 0x0) & ((v10942 == 1) ? 0x1 : 0x0)) & 0x1))
  t345 = zext<?>(v11592)
  t346 = zext<?>(v11595)
  t347 = zext<?>(v11614)
  t348 = (v11622 | v10459)
  t349 = (v11624 | v10419)
  t350 = concat(extract<63:8>(v11640), ((v11645 == 0) ? 0x1 : 0x0))
  t351 = concat(extract<63:8>(v11640), (((v11645 == 0) ? 0x1 : 0x0) & 0xb8))
  t352 = zext<?>(v11664)
  t353 = (v11665 | v11615)
  t354 = (v11674 * v11555)
  t355 = extract<127:64>((zext<?>(v11674) * 0xab4edd3425e12e53))
  t356 = (v11567 * v11667)
  t357 = (v11677 | v11681)
  t358 = (v11676 + v11551)
  t359 = (v11685 + zext<?>(v11696))
  t360 = -(v11754)
  t361 = (v11768 * v11754)
  t362 = (v11754 + v11764)
  t363 = (v11770 - v11764)
  t364 = (v11782 * v11790)
  t365 = (v11792 + v11774)
  t366 = (v11824 - v11817)
  t367 = (v11834 + v11826)
  t368 = (v11836 * v11532)
  t369 = (v11846 + v11854)
  t370 = (v11877 * v11879)
  t371 = (v11881 * v11790)
  t372 = (v11885 + v11879)
  t373 = (v11992 * v11965)
  t374 = extract<127:64>((zext<?>(v11992) * 0x93377bda710b20d2))
  t375 = (v11973 * v11667)
  t376 = (v11995 | v11999)
  t377 = (v11994 + v11934)
  t378 = ((v12003 + v11951) + zext<?>(v12012))
  t379 = (v12026 + v12010)
  t380 = ((v12036 + v12018) + zext<?>(v12030))
  t381 = (v12138 | v12140)
  t382 = (v12151 * v12142)
  t383 = (v12159 + v12128)
  t384 = (v12171 - v12163)
  t385 = (v12173 * v11790)
  t386 = (v12181 + v12163)
  t387 = (v12220 * v12213)
  t388 = (v12213 * v12226)
  t389 = (v12234 + v12232)
  t390 = (v12222 + v12226)
  t391 = (v12236 * v11790)
  t392 = (v12244 + v12252)
  t393 = (v12311 * v12142)
  t394 = (v12279 + v11350)
  t395 = (v12323 - v12297)
  t396 = (v12331 + v12319)
  t397 = (v12339 - v12319)
  t398 = (v12363 + v12355)
  t399 = (v12365 * v11790)
  t400 = (v12373 + v12347)
  t401 = (v12396 + v9584)
  t402 = (v12398 * v12406)
  t403 = (v12412 - v12408)
  t404 = (v12428 - v12408)
  t405 = (v12430 - v12424)
  t406 = (v12438 + v12446)
  t407 = (v12458 + v12408)
  t408 = (v12466 + v12424)
  t409 = (v12482 + v12474)
  t410 = (v12448 * v12136)
  t411 = (v12484 + v12505)
  t412 = (v12528 * v12406)
  t413 = (v12536 * v12530)
  t414 = (v12542 + v12538)
  t415 = (v12538 - v12552)
  t416 = (v12564 + v12556)
  t417 = (v12586 + v12578)
  t418 = (v12578 - v12596)
  t419 = (v12503 * v12600)
  t420 = (v12600 - v12608)
  t421 = (v12620 + v12612)
  t422 = (v12612 - v12630)
  t423 = (v12642 + v12634)
  t424 = (v12644 * v11790)
  t425 = (v12532 + v12456)
  t426 = (v12656 + v12552)
  t427 = (v12672 + v12596)
  t428 = (v12680 + v12608)
  t429 = (v12688 + v12630)
  t430 = (v12696 + v12652)
  t431 = (v12712 + v12704)
  t432 = (v12714 + v11465)
  t433 = zext<?>(v12758)
  t434 = zext<?>(v12815)
  t435 = (v12922 * v12920)
  t436 = (v12928 >> 0x20)
  t437 = (v12937 >> 0x3c)
  t438 = (v12930 >> (zext<64>(extract<7:0>(v12939)) & 0x3f))
  t439 = (v12946 ^ v12924)
  t440 = (v12953 * v12920)
  t441 = (v12960 ^ v12918)
  t442 = (v12971 * v12964)
  t443 = -(v12973)
  t444 = (v12989 * v12964)
  t445 = -(v12991)
  t446 = (v13007 * v12964)
  t447 = -(v13009)
  t448 = (v13025 * v12964)
  t449 = -(v13027)
  t450 = (v13043 * v12964)
  t451 = (v13049 ^ v12918)
  t452 = (v13051 ^ v13045)
  t453 = (v13065 * v12964)
  t454 = (v13071 - v13067)
  t455 = extract<63:56>(v2059)
  t456 = extract<55:48>(v2059)
  t457 = extract<47:40>(v2059)
  t458 = extract<39:32>(v2059)
  t459 = extract<31:24>(v2059)
  t460 = extract<23:16>(v2059)
  t461 = extract<15:8>(v2059)
  t462 = extract<63:56>(v2050)
  t463 = extract<55:48>(v2050)
  t464 = extract<47:40>(v2050)
  t465 = extract<39:32>(v2050)
  t466 = extract<31:24>(v2050)
  t467 = extract<23:16>(v2050)
  t468 = extract<15:8>(v2050)
  t469 = extract<63:56>(v2056)
  t470 = extract<55:48>(v2056)
  t471 = extract<47:40>(v2056)
  t472 = extract<39:32>(v2056)
  t473 = extract<31:24>(v2056)
  t474 = extract<23:16>(v2056)
  t475 = extract<15:8>(v2056)
  t476 = extract<63:56>(v2048)
  t477 = extract<55:48>(v2048)
  t478 = extract<47:40>(v2048)
  t479 = extract<39:32>(v2048)
  t480 = extract<31:24>(v2048)
  t481 = extract<23:16>(v2048)
  t482 = extract<15:8>(v2048)
  t483 = extract<63:56>(v2049)
  t484 = extract<55:48>(v2049)
  t485 = extract<47:40>(v2049)
  t486 = extract<39:32>(v2049)
  t487 = extract<31:24>(v2049)
  t488 = extract<23:16>(v2049)
  t489 = extract<15:8>(v2049)
  t490 = extract<63:56>(v2055)
  t491 = extract<55:48>(v2055)
  t492 = extract<47:40>(v2055)
  t493 = extract<39:32>(v2055)
  t494 = extract<31:24>(v2055)
  t495 = extract<23:16>(v2055)
  t496 = extract<15:8>(v2055)
  t497 = extract<63:56>(v2054)
  t498 = extract<55:48>(v2054)
  t499 = extract<47:40>(v2054)
  t500 = extract<39:32>(v2054)
  t501 = extract<31:24>(v2054)
  t502 = extract<23:16>(v2054)
  t503 = extract<15:8>(v2054)
  t504 = extract<63:56>(v2051)
  t505 = extract<55:48>(v2051)
  t506 = extract<47:40>(v2051)
  t507 = extract<39:32>(v2051)
  t508 = extract<31:24>(v2051)
  t509 = extract<23:16>(v2051)
  t510 = extract<15:8>(v2051)
  t511 = extract<63:56>(v2247)
  t512 = extract<55:48>(v2247)
  t513 = extract<47:40>(v2247)
  t514 = extract<39:32>(v2247)
  t515 = extract<31:24>(v2247)
  t516 = extract<23:16>(v2247)
  t517 = extract<15:8>(v2247)
  t518 = extract<63:56>(v2058)
  t519 = extract<55:48>(v2058)
  t520 = extract<47:40>(v2058)
  t521 = extract<39:32>(v2058)
  t522 = extract<31:24>(v2058)
  t523 = extract<23:16>(v2058)
  t524 = extract<15:8>(v2058)
  t525 = extract<63:56>(v2053)
  t526 = extract<55:48>(v2053)
  t527 = extract<47:40>(v2053)
  t528 = extract<39:32>(v2053)
  t529 = extract<31:24>(v2053)
  t530 = extract<23:16>(v2053)
  t531 = extract<15:8>(v2053)
  t532 = extract<63:56>(v2057)
  t533 = extract<55:48>(v2057)
  t534 = extract<47:40>(v2057)
  t535 = extract<39:32>(v2057)
  t536 = extract<31:24>(v2057)
  t537 = extract<23:16>(v2057)
  t538 = extract<15:8>(v2057)
  t539 = extract<63:56>(v2996)
  t540 = extract<55:48>(v2996)
  t541 = extract<47:40>(v2996)
  t542 = extract<39:32>(v2996)
  t543 = extract<31:24>(v2996)
  t544 = extract<23:16>(v2996)
  t545 = extract<15:8>(v2996)
  t546 = extract<63:56>(v3048)
  t547 = extract<55:48>(v3048)
  t548 = extract<47:40>(v3048)
  t549 = extract<39:32>(v3048)
  t550 = extract<31:24>(v3048)
  t551 = extract<23:16>(v3048)
  t552 = extract<15:8>(v3048)
  t553 = extract<63:56>(v3061)
  t554 = extract<55:48>(v3061)
  t555 = extract<47:40>(v3061)
  t556 = extract<39:32>(v3061)
  t557 = extract<31:24>(v3061)
  t558 = extract<23:16>(v3061)
  t559 = extract<15:8>(v3061)
  t560 = extract<63:56>(v3087)
  t561 = extract<55:48>(v3087)
  t562 = extract<47:40>(v3087)
  t563 = extract<39:32>(v3087)
  t564 = extract<31:24>(v3087)
  t565 = extract<23:16>(v3087)
  t566 = extract<15:8>(v3087)
  t567 = extract<63:56>(v3100)
  t568 = extract<55:48>(v3100)
  t569 = extract<47:40>(v3100)
  t570 = extract<39:32>(v3100)
  t571 = extract<31:24>(v3100)
  t572 = extract<23:16>(v3100)
  t573 = extract<15:8>(v3100)
  t574 = extract<63:56>(v3113)
  t575 = extract<55:48>(v3113)
  t576 = extract<47:40>(v3113)
  t577 = extract<39:32>(v3113)
  t578 = extract<31:24>(v3113)
  t579 = extract<23:16>(v3113)
  t580 = extract<15:8>(v3113)
  t581 = extract<63:56>(v3126)
  t582 = extract<55:48>(v3126)
  t583 = extract<47:40>(v3126)
  t584 = extract<39:32>(v3126)
  t585 = extract<31:24>(v3126)
  t586 = extract<23:16>(v3126)
  t587 = extract<15:8>(v3126)
  t588 = extract<31:0>(v3165)
  t589 = (v3527 & 0x3ffffff)
  t590 = extract<31:24>(v3530)
  t591 = extract<23:16>(v3530)
  t592 = extract<15:8>(v3530)
  t593 = extract<31:0>((0x270 + v3165))
  t594 = (v3547 & 0x3ffffff)
  t595 = extract<31:0>(v3560)
  t596 = (v3567 & 0x3ffffff)
  t597 = extract<31:24>(v3570)
  t598 = extract<23:16>(v3570)
  t599 = extract<15:8>(v3570)
  t600 = (v3550 - v3530)
  t601 = extract<63:56>(v3560)
  t602 = extract<55:48>(v3560)
  t603 = extract<47:40>(v3560)
  t604 = extract<39:32>(v3560)
  t605 = extract<31:24>(v3560)
  t606 = extract<23:16>(v3560)
  t607 = extract<15:8>(v3560)
  t608 = (v3595 + zext<?>(v3589))
  t609 = (v3611 & 0x3ffffff)
  t610 = extract<63:56>(v3165)
  t611 = extract<55:48>(v3165)
  t612 = extract<47:40>(v3165)
  t613 = extract<39:32>(v3165)
  t614 = extract<31:24>(v3165)
  t615 = extract<23:16>(v3165)
  t616 = extract<15:8>(v3165)
  t617 = (v3636 - v3570)
  t618 = extract<31:0>(v3657)
  t619 = extract<63:56>(v3657)
  t620 = extract<55:48>(v3657)
  t621 = extract<47:40>(v3657)
  t622 = extract<39:32>(v3657)
  t623 = extract<31:24>(v3657)
  t624 = extract<23:16>(v3657)
  t625 = extract<15:8>(v3657)
  t626 = (extract<15:0>(v3657) + zext<?>(v3666))
  t627 = zext<?>(v3694)
  t628 = extract<31:0>((v3165 + v3804))
  t629 = (v3806 & 0x3ffffff)
  t630 = (v3809 - 0x280)
  t631 = extract<31:0>((v3832 + v3598))
  t632 = (v3834 & 0x3ffffff)
  t633 = (extract<31:0>(v3867) & extract<31:0>(v3832))
  t634 = (v3869 + extract<31:0>(v3657))
  t635 = extract<31:0>((0x3ffffd0 + v4245))
  t636 = (v4247 & 0x3ffffff)
  t637 = (v3530 - v4250)
  t638 = (extract<31:0>(v4294) + 0x3ffffff)
  t639 = (v4296 + extract<31:0>(v4273))
  t640 = (v4305 & 0x3ffffff)
  t641 = (v3570 - v4330)
  t642 = ((((~(v4267) & ~(v4271)) == 1) ? 0x1 : 0x0) | (((~(v4340) & ~(v4344)) == 1) ? 0x1 : 0x0))
  t643 = zext<?>(v4355)
  t644 = (v4356 + extract<31:0>(v4359))
  t645 = (v4361 - 0x1)
  t646 = extract<31:0>(v4479)
  t647 = (v4481 & 0x3ffffff)
  t648 = extract<31:0>((0x1 + v4479))
  t649 = (v4492 & 0x3ffffff)
  t650 = extract<31:0>(v4505)
  t651 = (v4512 & 0x3ffffff)
  t652 = (v4495 - v4484)
  t653 = (extract<31:0>(v4505) + zext<?>(v4525))
  t654 = (v4531 & 0x3ffffff)
  t655 = (v4556 - v4515)
  t656 = (extract<15:0>(v4564) + zext<?>(v4573))
  t657 = zext<?>(v4606)
  t658 = extract<63:56>(v4626)
  t659 = extract<55:48>(v4626)
  t660 = extract<47:40>(v4626)
  t661 = extract<39:32>(v4626)
  t662 = extract<31:24>(v4626)
  t663 = extract<23:16>(v4626)
  t664 = extract<15:8>(v4626)
  t665 = extract<63:56>(v4760)
  t666 = extract<55:48>(v4760)
  t667 = extract<47:40>(v4760)
  t668 = extract<39:32>(v4760)
  t669 = extract<31:24>(v4760)
  t670 = extract<23:16>(v4760)
  t671 = extract<15:8>(v4760)
  t672 = extract<31:0>((v5058 + v5056))
  t673 = (v5060 & 0x3ffffff)
  t674 = (v5063 - 0x240)
  t675 = extract<31:0>((v5086 + v5088))
  t676 = (v5090 & 0x3ffffff)
  t677 = (extract<31:0>(v5123) & extract<31:0>(v5086))
  t678 = (v5125 + extract<31:0>(v5133))
  t679 = extract<31:0>((0x248 + v5058))
  t680 = (v5183 & 0x3ffffff)
  t681 = (v5186 - v3530)
  t682 = (extract<31:0>(v5202) + zext<?>(v5196))
  t683 = (0x3ffffff & v5204)
  t684 = (v5213 - v3570)
  t685 = (extract<15:0>(v5243) + zext<?>(v5237))
  t686 = zext<?>(v5260)
  t687 = extract<63:56>(v5271)
  t688 = extract<55:48>(v5271)
  t689 = extract<47:40>(v5271)
  t690 = extract<39:32>(v5271)
  t691 = extract<31:24>(v5271)
  t692 = extract<23:16>(v5271)
  t693 = extract<15:8>(v5271)
  t694 = extract<63:56>(v5299)
  t695 = extract<55:48>(v5299)
  t696 = extract<47:40>(v5299)
  t697 = extract<39:32>(v5299)
  t698 = extract<31:24>(v5299)
  t699 = extract<23:16>(v5299)
  t700 = extract<15:8>(v5299)
  t701 = (v6393 - v6400)
  t702 = ((v6408 == 1) ? 0x1 : 0x0)
  t703 = (v6467 - v6474)
  t704 = ((v6482 == 1) ? 0x1 : 0x0)
  t705 = (v6541 - v6548)
  t706 = ((v6556 == 1) ? 0x1 : 0x0)
  t707 = extract<63:56>(v6615)
  t708 = extract<55:48>(v6615)
  t709 = extract<47:40>(v6615)
  t710 = extract<39:32>(v6615)
  t711 = extract<31:24>(v6615)
  t712 = extract<23:16>(v6615)
  t713 = extract<15:8>(v6615)
  t714 = extract<31:0>(v6484)
  t715 = ((((v6482 == 1) ? 0x1 : 0x0) & ((v6408 == 1) ? 0x1 : 0x0)) & ((v6556 == 1) ? 0x1 : 0x0))
  t716 = zext<?>(v6678)
  t717 = extract<31:0>(v7498)
  t718 = ((((v6556 == 1) ? 0x1 : 0x0) & ((v6408 == 1) ? 0x1 : 0x0)) & ((v6482 == 1) ? 0x1 : 0x0))
  t719 = zext<?>(v7528)
  t720 = extract<63:56>(v7404)
  t721 = extract<55:48>(v7404)
  t722 = extract<47:40>(v7404)
  t723 = extract<39:32>(v7404)
  t724 = extract<31:24>(v7404)
  t725 = extract<23:16>(v7404)
  t726 = extract<15:8>(v7404)
  t727 = extract<63:56>(v7677)
  t728 = extract<55:48>(v7677)
  t729 = extract<47:40>(v7677)
  t730 = extract<39:32>(v7677)
  t731 = extract<31:24>(v7677)
  t732 = extract<23:16>(v7677)
  t733 = extract<15:8>(v7677)
  t734 = extract<63:56>(v7739)
  t735 = extract<55:48>(v7739)
  t736 = extract<47:40>(v7739)
  t737 = extract<39:32>(v7739)
  t738 = extract<31:24>(v7739)
  t739 = extract<23:16>(v7739)
  t740 = extract<15:8>(v7739)
  t741 = extract<63:56>(v7801)
  t742 = extract<55:48>(v7801)
  t743 = extract<47:40>(v7801)
  t744 = extract<39:32>(v7801)
  t745 = extract<31:24>(v7801)
  t746 = extract<23:16>(v7801)
  t747 = extract<15:8>(v7801)
  t748 = extract<63:56>(v7906)
  t749 = extract<55:48>(v7906)
  t750 = extract<47:40>(v7906)
  t751 = extract<39:32>(v7906)
  t752 = extract<31:24>(v7906)
  t753 = extract<23:16>(v7906)
  t754 = extract<15:8>(v7906)
  t755 = extract<63:56>(v9022)
  t756 = extract<55:48>(v9022)
  t757 = extract<47:40>(v9022)
  t758 = extract<39:32>(v9022)
  t759 = extract<31:24>(v9022)
  t760 = extract<23:16>(v9022)
  t761 = extract<15:8>(v9022)
  t762 = (v9103 - v9094)
  t763 = extract<31:0>(v9112)
  t764 = (v9127 + zext<?>(v9121))
  t765 = extract<63:56>(v9164)
  t766 = extract<55:48>(v9164)
  t767 = extract<47:40>(v9164)
  t768 = extract<39:32>(v9164)
  t769 = extract<31:24>(v9164)
  t770 = extract<23:16>(v9164)
  t771 = extract<15:8>(v9164)
  t772 = (v9183 - v9179)
  t773 = (v9198 + zext<?>(v9192))
  t774 = extract<63:56>(v9233)
  t775 = extract<55:48>(v9233)
  t776 = extract<47:40>(v9233)
  t777 = extract<39:32>(v9233)
  t778 = extract<31:24>(v9233)
  t779 = extract<23:16>(v9233)
  t780 = extract<15:8>(v9233)
  t781 = (v9269 - v9094)
  t782 = (extract<31:0>(v9112) + zext<?>(v9278))
  t783 = extract<63:56>(v9426)
  t784 = extract<55:48>(v9426)
  t785 = extract<47:40>(v9426)
  t786 = extract<39:32>(v9426)
  t787 = extract<31:24>(v9426)
  t788 = extract<23:16>(v9426)
  t789 = extract<15:8>(v9426)
  t790 = extract<63:56>(v9569)
  t791 = extract<55:48>(v9569)
  t792 = extract<47:40>(v9569)
  t793 = extract<39:32>(v9569)
  t794 = extract<31:24>(v9569)
  t795 = extract<23:16>(v9569)
  t796 = extract<15:8>(v9569)
  t797 = extract<63:56>(v9584)
  t798 = extract<55:48>(v9584)
  t799 = extract<47:40>(v9584)
  t800 = extract<39:32>(v9584)
  t801 = extract<31:24>(v9584)
  t802 = extract<23:16>(v9584)
  t803 = extract<15:8>(v9584)
  t804 = (v9679 - v9686)
  t805 = (extract<31:0>(v9698) & extract<31:0>(v9626))
  t806 = extract<63:56>(v9701)
  t807 = extract<55:48>(v9701)
  t808 = extract<47:40>(v9701)
  t809 = extract<39:32>(v9701)
  t810 = extract<31:24>(v9700)
  t811 = extract<23:16>(v9700)
  t812 = extract<15:8>(v9700)
  t813 = extract<63:56>(v10419)
  t814 = extract<55:48>(v10419)
  t815 = extract<47:40>(v10419)
  t816 = extract<39:32>(v10419)
  t817 = extract<31:24>(v10419)
  t818 = extract<23:16>(v10419)
  t819 = extract<15:8>(v10419)
  t820 = extract<63:56>(v10459)
  t821 = extract<55:48>(v10459)
  t822 = extract<47:40>(v10459)
  t823 = extract<39:32>(v10459)
  t824 = extract<31:24>(v10459)
  t825 = extract<23:16>(v10459)
  t826 = extract<15:8>(v10459)
  t827 = extract<63:56>(v10609)
  t828 = extract<55:48>(v10609)
  t829 = extract<47:40>(v10609)
  t830 = extract<39:32>(v10609)
  t831 = extract<31:24>(v10609)
  t832 = extract<23:16>(v10609)
  t833 = extract<15:8>(v10609)
  t834 = (((v10531 == 1) ? 0x1 : 0x0) & 0x1)
  t835 = zext<?>(v10669)
  t836 = (extract<31:0>(v10629) & v10670)
  t837 = extract<63:56>(v10674)
  t838 = extract<55:48>(v10674)
  t839 = extract<47:40>(v10674)
  t840 = extract<39:32>(v10674)
  t841 = extract<31:24>(v10673)
  t842 = extract<23:16>(v10673)
  t843 = extract<15:8>(v10673)
  t844 = extract<63:56>(v10747)
  t845 = extract<55:48>(v10747)
  t846 = extract<47:40>(v10747)
  t847 = extract<39:32>(v10747)
  t848 = extract<31:24>(v10747)
  t849 = extract<23:16>(v10747)
  t850 = extract<15:8>(v10747)
  t851 = extract<63:56>(v10258)
  t852 = extract<55:48>(v10258)
  t853 = extract<47:40>(v10258)
  t854 = extract<39:32>(v10258)
  t855 = extract<31:24>(v10258)
  t856 = extract<23:16>(v10258)
  t857 = extract<15:8>(v10258)
  t858 = extract<63:56>(v10520)
  t859 = extract<55:48>(v10520)
  t860 = extract<47:40>(v10520)
  t861 = extract<39:32>(v10520)
  t862 = extract<31:24>(v10520)
  t863 = extract<23:16>(v10520)
  t864 = extract<15:8>(v10520)
  t865 = (v10927 - v10934)
  t866 = ((v10942 == 1) ? 0x1 : 0x0)
  t867 = (v11001 - v11008)
  t868 = (v11092 - v11099)
  t869 = extract<63:56>(v11170)
  t870 = extract<55:48>(v11170)
  t871 = extract<47:40>(v11170)
  t872 = extract<39:32>(v11170)
  t873 = extract<31:24>(v11170)
  t874 = extract<23:16>(v11170)
  t875 = extract<15:8>(v11170)
  t876 = extract<63:56>(v11183)
  t877 = extract<55:48>(v11183)
  t878 = extract<47:40>(v11183)
  t879 = extract<39:32>(v11183)
  t880 = extract<31:24>(v11183)
  t881 = extract<23:16>(v11183)
  t882 = extract<15:8>(v11183)
  t883 = extract<63:56>(v11350)
  t884 = extract<55:48>(v11350)
  t885 = extract<47:40>(v11350)
  t886 = extract<39:32>(v11350)
  t887 = extract<31:24>(v11350)
  t888 = extract<23:16>(v11350)
  t889 = extract<15:8>(v11350)
  t890 = ((((v10942 == 1) ? 0x1 : 0x0) & ((v11023 == 1) ? 0x1 : 0x0)) & 0x1)
  t891 = zext<?>(v11436)
  t892 = (v11437 & extract<31:0>(v11278))
  t893 = extract<63:56>(v11441)
  t894 = extract<55:48>(v11441)
  t895 = extract<47:40>(v11441)
  t896 = extract<39:32>(v11441)
  t897 = extract<31:24>(v11440)
  t898 = extract<23:16>(v11440)
  t899 = extract<15:8>(v11440)
  t900 = extract<63:56>(v11465)
  t901 = extract<55:48>(v11465)
  t902 = extract<47:40>(v11465)
  t903 = extract<39:32>(v11465)
  t904 = extract<31:24>(v11465)
  t905 = extract<23:16>(v11465)
  t906 = extract<15:8>(v11465)
  t907 = ((((v11114 == 1) ? 0x1 : 0x0) & ((v10942 == 1) ? 0x1 : 0x0)) & 0x1)
  t908 = zext<?>(v11591)
  t909 = (extract<31:0>(v11025) & v11592)
  t910 = (v11595 | 0x1)
  t911 = (((v11645 == 0) ? 0x1 : 0x0) & 0xb8)
  t912 = zext<?>(v11663)
  t913 = extract<63:56>(v11543)
  t914 = extract<55:48>(v11543)
  t915 = extract<47:40>(v11543)
  t916 = extract<39:32>(v11543)
  t917 = extract<31:24>(v11543)
  t918 = extract<23:16>(v11543)
  t919 = extract<15:8>(v11543)
  t920 = extract<63:56>(v11694)
  t921 = extract<55:48>(v11694)
  t922 = extract<47:40>(v11694)
  t923 = extract<39:32>(v11694)
  t924 = extract<31:24>(v11694)
  t925 = extract<23:16>(v11694)
  t926 = extract<15:8>(v11694)
  t927 = extract<63:56>(v11702)
  t928 = extract<55:48>(v11702)
  t929 = extract<47:40>(v11702)
  t930 = extract<39:32>(v11702)
  t931 = extract<31:24>(v11702)
  t932 = extract<23:16>(v11702)
  t933 = extract<15:8>(v11702)
  t934 = extract<63:56>(v11796)
  t935 = extract<55:48>(v11796)
  t936 = extract<47:40>(v11796)
  t937 = extract<39:32>(v11796)
  t938 = extract<31:24>(v11796)
  t939 = extract<23:16>(v11796)
  t940 = extract<15:8>(v11796)
  t941 = extract<63:56>(v11858)
  t942 = extract<55:48>(v11858)
  t943 = extract<47:40>(v11858)
  t944 = extract<39:32>(v11858)
  t945 = extract<31:24>(v11858)
  t946 = extract<23:16>(v11858)
  t947 = extract<15:8>(v11858)
  t948 = extract<63:56>(v11889)
  t949 = extract<55:48>(v11889)
  t950 = extract<47:40>(v11889)
  t951 = extract<39:32>(v11889)
  t952 = extract<31:24>(v11889)
  t953 = extract<23:16>(v11889)
  t954 = extract<15:8>(v11889)
  t955 = extract<63:56>(v12028)
  t956 = extract<55:48>(v12028)
  t957 = extract<47:40>(v12028)
  t958 = extract<39:32>(v12028)
  t959 = extract<31:24>(v12028)
  t960 = extract<23:16>(v12028)
  t961 = extract<15:8>(v12028)
  t962 = extract<63:56>(v12038)
  t963 = extract<55:48>(v12038)
  t964 = extract<47:40>(v12038)
  t965 = extract<39:32>(v12038)
  t966 = extract<31:24>(v12038)
  t967 = extract<23:16>(v12038)
  t968 = extract<15:8>(v12038)
  t969 = extract<63:56>(v12185)
  t970 = extract<55:48>(v12185)
  t971 = extract<47:40>(v12185)
  t972 = extract<39:32>(v12185)
  t973 = extract<31:24>(v12185)
  t974 = extract<23:16>(v12185)
  t975 = extract<15:8>(v12185)
  t976 = extract<63:56>(v12256)
  t977 = extract<55:48>(v12256)
  t978 = extract<47:40>(v12256)
  t979 = extract<39:32>(v12256)
  t980 = extract<31:24>(v12256)
  t981 = extract<23:16>(v12256)
  t982 = extract<15:8>(v12256)
  t983 = extract<63:56>(v12377)
  t984 = extract<55:48>(v12377)
  t985 = extract<47:40>(v12377)
  t986 = extract<39:32>(v12377)
  t987 = extract<31:24>(v12377)
  t988 = extract<23:16>(v12377)
  t989 = extract<15:8>(v12377)
  t990 = extract<63:56>(v12509)
  t991 = extract<55:48>(v12509)
  t992 = extract<47:40>(v12509)
  t993 = extract<39:32>(v12509)
  t994 = extract<31:24>(v12509)
  t995 = extract<23:16>(v12509)
  t996 = extract<15:8>(v12509)
  t997 = concat(v11744, v11745, v11746, v11747, v11748, v11749, v11750, v11751, v11733, v11734, v11735, v11736, v11737, v11738, v11739, v11740)
  t998 = concat(v12058, v12059, v12060, v12061, v12062, v12063, v12064, v12065, v12047, v12048, v12049, v12050, v12051, v12052, v12053, v12054)
  t999 = extract<63:56>(v12779)
  t1000 = extract<55:48>(v12779)
  t1001 = extract<47:40>(v12779)
  t1002 = extract<39:32>(v12779)
  t1003 = extract<31:24>(v12779)
  t1004 = extract<23:16>(v12779)
  t1005 = extract<15:8>(v12779)
  t1006 = extract<63:56>(v12783)
  t1007 = extract<55:48>(v12783)
  t1008 = extract<47:40>(v12783)
  t1009 = extract<39:32>(v12783)
  t1010 = extract<31:24>(v12783)
  t1011 = extract<23:16>(v12783)
  t1012 = extract<15:8>(v12783)
  t1013 = extract<63:56>(v12799)
  t1014 = extract<55:48>(v12799)
  t1015 = extract<47:40>(v12799)
  t1016 = extract<39:32>(v12799)
  t1017 = extract<31:24>(v12799)
  t1018 = extract<23:16>(v12799)
  t1019 = extract<15:8>(v12799)
  t1020 = extract<63:56>(v12756)
  t1021 = extract<55:48>(v12756)
  t1022 = extract<47:40>(v12756)
  t1023 = extract<39:32>(v12756)
  t1024 = extract<31:24>(v12756)
  t1025 = extract<23:16>(v12756)
  t1026 = extract<15:8>(v12756)
  t1027 = extract<63:56>(v12791)
  t1028 = extract<55:48>(v12791)
  t1029 = extract<47:40>(v12791)
  t1030 = extract<39:32>(v12791)
  t1031 = extract<31:24>(v12791)
  t1032 = extract<23:16>(v12791)
  t1033 = extract<15:8>(v12791)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180bc15b1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1815d0e74: mov rbp, rsp
    rbp = v2791;

    // 0x1815d0e7e: mov rdi, r12
    rdi = v2673;

    // 0x1815d0e81: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1815d0e8c: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x1815d0e9e: mov rax, r12
    rax = v2828;

    // 0x1815d0eac: mov rsi, r12
    rsi = v2828;

    // 0x1815d0eb8: mov r14, rsi
    r14 = v2852;

    // 0x1815d0ec2: or rcx, rdx
    rcx = v2843;

    // 0x1815d0ec5: mov r13, qword ptr [rdi + 0x1a8]
    r13 = v2752;

    // 0x1815d0edf: mov r8, rsi
    r8 = v2912;

    // 0x1815d0f03: mov rdx, r9
    rdx = v2946;

    // 0x1815d0f06: mov r11, r9
    r11 = v2946;

    // 0x1815d0f10: mov r9, rsi
    r9 = v2944;

    // 0x1815d0f22: mov r10, rdi
    r10 = v2813;

    // 0x1815d0f2c: mov rdi, qword ptr [rdi + 0x38]
    rdi = v2050;

    // 0x1815d0f37: mov rdi, qword ptr [r10 + 0x50]
    rdi = v2234;

    // 0x1815d0f58: mov rdi, qword ptr [r10 + 0x78]
    rdi = v2048;

    // 0x1815d0f63: mov rdi, qword ptr [r10 + 0x80]
    rdi = v2049;

    // 0x1815d0f7f: mov rdi, qword ptr [r10 + 0xb8]
    rdi = v2054;

    // 0x1815d0f8a: mov rdi, qword ptr [r10 + 0xc8]
    rdi = v2051;

    // 0x1815d0f98: mov rdi, qword ptr [r10 + 0xf0]
    rdi = v2247;

    // 0x1815d0fa3: mov rdi, qword ptr [r10 + 0x120]
    rdi = v2058;

    // 0x1815d0fcd: mov rbx, qword ptr [r10 + 0x178]
    rbx = v2057;

    // 0x1815d1041: or rdx, rcx
    rdx = v3254;

    // 0x1815d105e: mov rcx, r11
    rcx = v2950;

    // 0x1815d1085: or rdx, rcx
    rdx = v3339;

    // 0x1815d1088: mov rcx, r11
    rcx = v2950;

    // 0x1815d10c0: or rax, rdi
    rax = v3433;

    // 0x1815d10dd: mov rcx, r11
    rcx = v2950;

    // 0x1815d10e0: mov r14, r11
    r14 = v2950;

    // 0x1815d10f4: mov eax, ebx
    rax = t1;

    // 0x1815d10f6: and eax, r11d
    rax = t2;

    // 0x1815d10f9: mov edi, eax
    rdi = t2;

    // 0x1815d10fe: lea eax, [rbx + 0x270]
    rax = t3;

    // 0x1815d1104: and eax, r11d
    rax = t4;

    // 0x1815d1107: mov rdx, rbx
    rdx = v3165;

    // 0x1815d110a: shr rdx, 0x1a
    rdx = t5;

    // 0x1815d110e: mov ecx, edx
    rcx = t6;

    // 0x1815d1110: and ecx, r11d
    rcx = t7;

    // 0x1815d1113: mov esi, ecx
    rsi = t7;

    // 0x1815d111a: mov ecx, edx
    rcx = t8;

    // 0x1815d111c: mov r9, rdx
    r9 = v3560;

    // 0x1815d1123: adc ecx, 0
    rcx = t9;

    // 0x1815d1126: mov edx, ecx
    rdx = t9;

    // 0x1815d1128: shl rcx, 0x1a
    rcx = t10;

    // 0x1815d112c: or rax, rcx
    rax = t11;

    // 0x1815d112f: and edx, r11d
    rdx = t12;

    // 0x1815d1132: mov rdi, rbx
    rdi = v3165;

    // 0x1815d1139: shr rdi, 0x34
    rdi = t13;

    // 0x1815d113f: mov ecx, edi
    rcx = t14;

    // 0x1815d1145: adc cx, 0
    rcx = t15;

    // 0x1815d1149: movzx ecx, cx
    rcx = t16;

    // 0x1815d114c: shl rcx, 0x34
    rcx = t17;

    // 0x1815d115a: and rax, r15
    rax = t18;

    // 0x1815d115d: or rax, rcx
    rax = t19;

    // 0x1815d118f: or r8, rdx
    r8 = v2914;

    // 0x1815d1192: mov rcx, r14
    rcx = v3500;

    // 0x1815d1195: sub rcx, rax
    rcx = t20;

    // 0x1815d1198: imul rcx, r8
    rcx = v3790;

    // 0x1815d11a6: lea eax, [rbx + rcx]
    rax = t21;

    // 0x1815d11a9: and eax, r11d
    rax = t22;

    // 0x1815d11b0: setb dl
    rdx = t23;

    // 0x1815d11b3: lea ecx, [rdx + r9]
    rcx = t24;

    // 0x1815d11b7: mov rsi, rcx
    rsi = v3835;

    // 0x1815d11ba: shl rsi, 0x1a
    rsi = t25;

    // 0x1815d11be: or rax, rsi
    rax = t26;

    // 0x1815d11c9: sete sil
    rsi = t27;

    // 0x1815d11cd: and esi, edx
    rsi = t28;

    // 0x1815d11cf: add esi, edi
    rsi = t29;

    // 0x1815d11d1: shl rsi, 0x34
    rsi = t30;

    // 0x1815d11d5: mov rdi, r15
    rdi = v3705;

    // 0x1815d11d8: and rax, r15
    rax = t31;

    // 0x1815d11db: or rax, rsi
    rax = t32;

    // 0x1815d11de: mov rcx, r14
    rcx = v3500;

    // 0x1815d11e1: sub rcx, rax
    rcx = t33;

    // 0x1815d11e4: imul rcx, r8
    rcx = v3911;

    // 0x1815d11fe: mov r15, r12
    r15 = v2828;

    // 0x1815d121a: mov rsi, rcx
    rsi = v3992;

    // 0x1815d1221: or rdx, rsi
    rdx = v3943;

    // 0x1815d1224: mov r10, r12
    r10 = v2828;

    // 0x1815d124b: mov rbx, rdi
    rbx = v3893;

    // 0x1815d124e: or rdx, rsi
    rdx = v4079;

    // 0x1815d1251: mov rdi, r14
    rdi = v3500;

    // 0x1815d1257: mov rsi, r8
    rsi = v3781;

    // 0x1815d125e: imul rdi, r8
    rdi = v4097;

    // 0x1815d1277: mov r8, rcx
    r8 = v4148;

    // 0x1815d127e: or r9, r8
    r9 = v4124;

    // 0x1815d129b: mov r10, rbx
    r10 = v4086;

    // 0x1815d129e: or r9, r8
    r9 = v4204;

    // 0x1815d12a1: mov r8, r14
    r8 = v3500;

    // 0x1815d12a4: mov rbx, r14
    rbx = v3500;

    // 0x1815d12aa: imul rbx, rsi
    rbx = v4224;

    // 0x1815d12bb: mov r14, qword ptr [rbp - 0x30]
    r14 = v3165;

    // 0x1815d12bf: lea eax, [r14 + 0x3ffffd0]
    rax = t34;

    // 0x1815d12c6: and eax, r11d
    rax = t35;

    // 0x1815d12ce: seta cl
    rcx = t36;

    // 0x1815d12d6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3560;

    // 0x1815d12da: add edx, r11d
    rdx = t37;

    // 0x1815d12dd: add edx, ecx
    rdx = t38;

    // 0x1815d12df: mov edi, edx
    rdi = t38;

    // 0x1815d12e1: shl rdx, 0x1a
    rdx = t39;

    // 0x1815d12e5: or rax, rdx
    rax = t40;

    // 0x1815d12e8: and edi, r11d
    rdi = t41;

    // 0x1815d12ee: seta dl
    rdx = t42;

    // 0x1815d12f1: or cl, dl
    rcx = t43;

    // 0x1815d12f3: movzx ecx, cl
    rcx = t44;

    // 0x1815d12f6: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3657;

    // 0x1815d12fa: add ecx, edx
    rcx = t45;

    // 0x1815d12fc: dec ecx
    rcx = t46;

    // 0x1815d12fe: shl rcx, 0x34
    rcx = t47;

    // 0x1815d1302: and rax, r10
    rax = t48;

    // 0x1815d1305: add rsi, r14
    rsi = t49;

    // 0x1815d1312: sub rdx, rsi
    rdx = t50;

    // 0x1815d1315: add rax, rdx
    rax = t51;

    // 0x1815d1318: add rax, rcx
    rax = t52;

    // 0x1815d131b: mov r14, qword ptr [rbp - 0x88]
    r14 = v2964;

    // 0x1815d1326: add rdx, r8
    rdx = t53;

    // 0x1815d1329: sub rdx, rax
    rdx = v4432;

    // 0x1815d132c: add rax, rsi
    rax = v4392;

    // 0x1815d132f: mov r12, qword ptr [rbp - 0x80]
    r12 = v3768;

    // 0x1815d1337: add rax, rdx
    rax = v4448;

    // 0x1815d1347: mov r8, qword ptr [rbp - 0x98]
    r8 = v3126;

    // 0x1815d134e: mov edx, r8d
    rdx = t54;

    // 0x1815d1351: and edx, r11d
    rdx = t55;

    // 0x1815d1354: lea ecx, [r8 + 1]
    rcx = t56;

    // 0x1815d1358: and ecx, r11d
    rcx = t57;

    // 0x1815d135b: mov rsi, r8
    rsi = v4479;

    // 0x1815d135e: shr rsi, 0x1a
    rsi = t58;

    // 0x1815d1362: mov edi, esi
    rdi = t59;

    // 0x1815d1364: and edi, r11d
    rdi = t60;

    // 0x1815d1369: adc esi, 0
    rsi = t61;

    // 0x1815d136c: mov edx, esi
    rdx = t61;

    // 0x1815d136e: shl rsi, 0x1a
    rsi = t62;

    // 0x1815d1372: or rcx, rsi
    rcx = t63;

    // 0x1815d1375: and edx, r11d
    rdx = t64;

    // 0x1815d1378: shr r8, 0x34
    r8 = t65;

    // 0x1815d137e: adc r8w, 0
    r8 = t66;

    // 0x1815d1389: movzx edx, r8w
    rdx = t67;

    // 0x1815d138d: shl rdx, 0x34
    rdx = t68;

    // 0x1815d139b: and rcx, rbx
    rcx = t69;

    // 0x1815d139e: or rcx, rdx
    rcx = t70;

    // 0x1815d13a8: sub rcx, r10
    rcx = t71;

    // 0x1815d13b5: add rsi, rcx
    rsi = t72;

    // 0x1815d13c9: add rdx, rsi
    rdx = v4664;

    // 0x1815d1413: mov rax, r8
    rax = v4748;

    // 0x1815d1419: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3113;

    // 0x1815d141d: sub rax, rdx
    rax = v4752;

    // 0x1815d1420: sub rax, rdi
    rax = t73;

    // 0x1815d142d: add rsi, rax
    rsi = t74;

    // 0x1815d1430: add rcx, rdi
    rcx = t75;

    // 0x1815d1433: add rcx, rdx
    rcx = v4788;

    // 0x1815d143a: add rcx, rsi
    rcx = v4796;

    // 0x1815d143d: mov rsi, r8
    rsi = v4748;

    // 0x1815d1440: mov r13, qword ptr [rbp - 0x70]
    r13 = v2828;

    // 0x1815d1444: sub rsi, r13
    rsi = v4816;

    // 0x1815d1472: mov r10, qword ptr [rbp - 0x18]
    r10 = v2869;

    // 0x1815d147e: or r10, rsi
    r10 = v4851;

    // 0x1815d1496: or rsi, r15
    rsi = v4892;

    // 0x1815d149f: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4023;

    // 0x1815d14b4: add rsi, rdi
    rsi = v4958;

    // 0x1815d14bb: mov r15, r8
    r15 = v4748;

    // 0x1815d14be: mov rdi, r8
    rdi = v4748;

    // 0x1815d14c4: lea r8, [rsi + r10]
    r8 = v4883;

    // 0x1815d14c8: sub rdi, rsi
    rdi = v4996;

    // 0x1815d14cb: mov rsi, r12
    rsi = v4456;

    // 0x1815d14da: mov r12, r15
    r12 = v4992;

    // 0x1815d14dd: sub r12, rax
    r12 = v5042;

    // 0x1815d14e9: mov r9, qword ptr [rbp - 0x30]
    r9 = v3165;

    // 0x1815d14ed: lea esi, [r9 + rcx]
    rsi = t76;

    // 0x1815d14f1: and esi, r11d
    rsi = t77;

    // 0x1815d14f8: setb dl
    rdx = t78;

    // 0x1815d14fb: mov r8, qword ptr [rbp - 0x10]
    r8 = v3560;

    // 0x1815d14ff: lea ecx, [rdx + r8]
    rcx = t79;

    // 0x1815d1503: mov rdi, rcx
    rdi = v5091;

    // 0x1815d1506: shl rdi, 0x1a
    rdi = t80;

    // 0x1815d150a: or rsi, rdi
    rsi = t81;

    // 0x1815d1515: sete dil
    rdi = t82;

    // 0x1815d1519: and edi, edx
    rdi = t83;

    // 0x1815d151b: mov r10, qword ptr [rbp - 0x38]
    r10 = v3657;

    // 0x1815d151f: add edi, r10d
    rdi = t84;

    // 0x1815d1522: shl rdi, 0x34
    rdi = t85;

    // 0x1815d1526: and rsi, rbx
    rsi = t86;

    // 0x1815d1529: mov r14, rbx
    r14 = v4617;

    // 0x1815d152c: or rsi, rdi
    rsi = t87;

    // 0x1815d152f: mov rbx, r15
    rbx = v4992;

    // 0x1815d1532: sub rbx, rsi
    rbx = t88;

    // 0x1815d1535: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3781;

    // 0x1815d1539: imul rbx, rdi
    rbx = v5169;

    // 0x1815d153d: lea edx, [r9 + 0x248]
    rdx = t89;

    // 0x1815d1544: and edx, r11d
    rdx = t90;

    // 0x1815d154a: mov rcx, r8
    rcx = v5088;

    // 0x1815d154d: adc ecx, 0
    rcx = t91;

    // 0x1815d1550: and r11d, ecx
    r11 = t92;

    // 0x1815d1553: shl rcx, 0x1a
    rcx = t93;

    // 0x1815d1557: or rdx, rcx
    rdx = t94;

    // 0x1815d155e: mov rcx, r10
    rcx = v5133;

    // 0x1815d1561: adc cx, 0
    rcx = t95;

    // 0x1815d1565: and rdx, r14
    rdx = t96;

    // 0x1815d1568: movzx ecx, cx
    rcx = t97;

    // 0x1815d156b: shl rcx, 0x34
    rcx = t98;

    // 0x1815d156f: or rdx, rcx
    rdx = t99;

    // 0x1815d1576: mov rcx, r15
    rcx = v4992;

    // 0x1815d1579: sub rcx, rdx
    rcx = t100;

    // 0x1815d157c: imul rcx, rdi
    rcx = v5291;

    // 0x1815d158e: mov r8, rax
    r8 = v4834;

    // 0x1815d1591: xor r8, rdx
    r8 = v5314;

    // 0x1815d1598: mov rcx, r8
    rcx = v5325;

    // 0x1815d159f: mov rdi, r8
    rdi = v5325;

    // 0x1815d15b3: mov r11, rax
    r11 = v4834;

    // 0x1815d15b6: xor r11, r10
    r11 = v5354;

    // 0x1815d15bd: mov rcx, r11
    rcx = v5365;

    // 0x1815d15c4: mov r14, r11
    r14 = v5365;

    // 0x1815d15f6: mov r10, rax
    r10 = v4834;

    // 0x1815d15f9: xor r10, r8
    r10 = v5433;

    // 0x1815d1600: mov rcx, r10
    rcx = v5444;

    // 0x1815d1607: mov r11, r10
    r11 = v5444;

    // 0x1815d1632: mov r11, rax
    r11 = v4834;

    // 0x1815d1635: xor r11, r8
    r11 = v5500;

    // 0x1815d163c: mov rcx, r11
    rcx = v5511;

    // 0x1815d1643: mov r14, r11
    r14 = v5511;

    // 0x1815d167c: xor rax, r9
    rax = v5594;

    // 0x1815d1683: mov rcx, rax
    rcx = v5603;

    // 0x1815d168a: mov r10, rax
    r10 = v5603;

    // 0x1815d16ba: mov r10, rax
    r10 = v5666;

    // 0x1815d16cb: mov rax, rcx
    rax = v5660;

    // 0x1815d16ce: mov r11, rcx
    r11 = v5660;

    // 0x1815d16d1: xor rax, rdi
    rax = v5686;

    // 0x1815d16d8: mov rcx, rax
    rcx = v5699;

    // 0x1815d16df: mov rsi, rax
    rsi = v5699;

    // 0x1815d16f6: mov r9, r11
    r9 = v5690;

    // 0x1815d16f9: xor r9, r8
    r9 = v5735;

    // 0x1815d1700: mov rcx, r9
    rcx = v5746;

    // 0x1815d1707: mov rax, r9
    rax = v5746;

    // 0x1815d1720: mov r14, qword ptr [rbp - 0x78]
    r14 = v2893;

    // 0x1815d1727: mov r13, qword ptr [rbp - 0x88]
    r13 = v2964;

    // 0x1815d173f: sub r9, rdx
    r9 = v5818;

    // 0x1815d176a: mov rbx, rdi
    rbx = v5876;

    // 0x1815d177e: mov r10, r11
    r10 = v5690;

    // 0x1815d1788: mov rdi, r11
    rdi = v5690;

    // 0x1815d178b: xor rdi, rsi
    rdi = v5891;

    // 0x1815d1792: mov rcx, rdi
    rcx = v5915;

    // 0x1815d1799: mov r8, rdi
    r8 = v5915;

    // 0x1815d17d9: mov rdi, r10
    rdi = v5893;

    // 0x1815d17dc: xor rdi, rsi
    rdi = v5998;

    // 0x1815d17e3: mov rcx, rdi
    rcx = v6009;

    // 0x1815d17ea: mov r8, rdi
    r8 = v6009;

    // 0x1815d1837: mov rdi, r10
    rdi = v5893;

    // 0x1815d183a: xor rdi, rsi
    rdi = v6118;

    // 0x1815d1841: mov rcx, rdi
    rcx = v6129;

    // 0x1815d1848: mov r8, rdi
    r8 = v6129;

    // 0x1815d1860: add r9, rdx
    r9 = v5790;

    // 0x1815d1863: mov rcx, r8
    rcx = v6169;

    // 0x1815d1866: sub rcx, r9
    rcx = v6195;

    // 0x1815d187c: mov rax, rcx
    rax = v6217;

    // 0x1815d188d: mov r11, qword ptr [rbp - 0x40]
    r11 = v3087;

    // 0x1815d1891: mov rdx, r11
    rdx = v6239;

    // 0x1815d1894: xor rdx, r10
    rdx = t101;

    // 0x1815d1897: imul rdx, r10
    rdx = t102;

    // 0x1815d189b: mov rcx, rdx
    rcx = v6250;

    // 0x1815d189e: shr rcx, 0x3c
    rcx = t103;

    // 0x1815d18a2: mov r8, rdx
    r8 = v6250;

    // 0x1815d18a5: shr r8, 0x20
    r8 = t104;

    // 0x1815d18a9: shr r8, cl
    r8 = t105;

    // 0x1815d18b0: add rsi, r9
    rsi = v6187;

    // 0x1815d18b3: xor r8, rdx
    r8 = t106;

    // 0x1815d18c0: mov r9, r11
    r9 = v6239;

    // 0x1815d18c3: xor r9, rdx
    r9 = t107;

    // 0x1815d18c6: imul r9, rdx
    r9 = t108;

    // 0x1815d18ca: mov rcx, r9
    rcx = v6309;

    // 0x1815d18cd: shr rcx, 0x3c
    rcx = t109;

    // 0x1815d18d1: mov rdi, r9
    rdi = v6309;

    // 0x1815d18d4: shr rdi, 0x20
    rdi = t110;

    // 0x1815d18d8: shr rdi, cl
    rdi = t111;

    // 0x1815d18db: xor rdi, r9
    rdi = t112;

    // 0x1815d18de: imul rdi, rdx
    rdi = t113;

    // 0x1815d18e2: mov r12, qword ptr [rbp - 0x80]
    r12 = v3768;

    // 0x1815d18e9: mov rbx, r14
    rbx = v5794;

    // 0x1815d18f8: sub rdx, rsi
    rdx = v6362;

    // 0x1815d1906: imul r8, r10
    r8 = t114;

    // 0x1815d190a: xor r8, rdi
    r8 = t115;

    // 0x1815d191a: sete r15b
    r15 = t116;

    // 0x1815d192c: mov r9, r11
    r9 = v6239;

    // 0x1815d192f: xor r9, r8
    r9 = t117;

    // 0x1815d1932: imul r9, r8
    r9 = t118;

    // 0x1815d1936: mov rcx, r9
    rcx = v6427;

    // 0x1815d1939: shr rcx, 0x3c
    rcx = t119;

    // 0x1815d193d: mov r10, r9
    r10 = v6427;

    // 0x1815d1940: shr r10, 0x20
    r10 = t120;

    // 0x1815d1944: shr r10, cl
    r10 = t121;

    // 0x1815d1947: xor r10, r9
    r10 = t122;

    // 0x1815d194a: imul r10, r8
    r10 = t123;

    // 0x1815d194e: xor r10, rdi
    r10 = t124;

    // 0x1815d195e: sete r13b
    r13 = t125;

    // 0x1815d1970: mov r9, r11
    r9 = v6239;

    // 0x1815d1973: xor r9, r8
    r9 = t126;

    // 0x1815d1976: imul r9, r8
    r9 = t127;

    // 0x1815d197a: mov rcx, r9
    rcx = v6501;

    // 0x1815d197d: shr rcx, 0x3c
    rcx = t128;

    // 0x1815d1981: mov r10, r9
    r10 = v6501;

    // 0x1815d1984: shr r10, 0x20
    r10 = t129;

    // 0x1815d1988: shr r10, cl
    r10 = t130;

    // 0x1815d198b: xor r10, r9
    r10 = t131;

    // 0x1815d198e: imul r10, r8
    r10 = t132;

    // 0x1815d1992: xor r10, rdi
    r10 = t133;

    // 0x1815d19a2: sete al
    rax = t134;

    // 0x1815d19b2: mov r9, r11
    r9 = v6239;

    // 0x1815d19b5: xor r9, r8
    r9 = t135;

    // 0x1815d19b8: imul r9, r8
    r9 = t136;

    // 0x1815d19bc: mov rcx, r9
    rcx = v6575;

    // 0x1815d19bf: shr rcx, 0x3c
    rcx = t137;

    // 0x1815d19c3: mov r10, r9
    r10 = v6575;

    // 0x1815d19c6: shr r10, 0x20
    r10 = t138;

    // 0x1815d19ca: shr r10, cl
    r10 = t139;

    // 0x1815d19cd: xor r10, r9
    r10 = t140;

    // 0x1815d19d0: imul r10, r8
    r10 = t141;

    // 0x1815d19d4: xor r10, rdi
    r10 = t142;

    // 0x1815d19db: mov rcx, r10
    rcx = v6615;

    // 0x1815d19de: sub rcx, rsi
    rcx = v6633;

    // 0x1815d19e1: sub rcx, rdx
    rcx = v6635;

    // 0x1815d19ee: add r14, rcx
    r14 = t143;

    // 0x1815d19f1: mov ecx, r13d
    rcx = t144;

    // 0x1815d19f4: and cl, r15b
    rcx = t145;

    // 0x1815d19f7: and cl, al
    rcx = t146;

    // 0x1815d19f9: movzx eax, cl
    rax = t147;

    // 0x1815d1a11: mov r12, qword ptr [rbp - 0x108]
    r12 = v2813;

    // 0x1815d1a2a: mov r13, qword ptr [rbp - 0x70]
    r13 = v2828;

    // 0x1815d1a2e: mov r9, r13
    r9 = v6727;

    // 0x1815d1a31: xor r9, r8
    r9 = v6725;

    // 0x1815d1a38: mov rcx, r9
    rcx = v6738;

    // 0x1815d1a3f: mov rdi, r9
    rdi = v6738;

    // 0x1815d1a5a: mov r10, r13
    r10 = v6727;

    // 0x1815d1a5d: xor r10, r9
    r10 = v6778;

    // 0x1815d1a64: mov rcx, r10
    rcx = v6789;

    // 0x1815d1a6b: mov r8, r10
    r8 = v6789;

    // 0x1815d1a89: mov r10, r13
    r10 = v6727;

    // 0x1815d1a8c: xor r10, r9
    r10 = v6836;

    // 0x1815d1a93: mov rcx, r10
    rcx = v6847;

    // 0x1815d1a9a: mov r11, r10
    r11 = v6847;

    // 0x1815d1acb: mov r15, rax
    r15 = v6723;

    // 0x1815d1ad9: add rbx, rsi
    rbx = v6283;

    // 0x1815d1ae6: sub r8, rbx
    r8 = v6944;

    // 0x1815d1b06: mov r11, r13
    r11 = v6727;

    // 0x1815d1b09: mov rax, r13
    rax = v6727;

    // 0x1815d1b0c: xor r11, r10
    r11 = v6980;

    // 0x1815d1b13: mov rcx, r11
    rcx = v6993;

    // 0x1815d1b1a: mov r13, r11
    r13 = v6993;

    // 0x1815d1b45: mov r10, rax
    r10 = v6984;

    // 0x1815d1b52: xor r10, r15
    r10 = v7068;

    // 0x1815d1b59: mov rcx, r10
    rcx = v7077;

    // 0x1815d1b60: mov rax, r10
    rax = v7077;

    // 0x1815d1b6a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5271;

    // 0x1815d1b6e: mov r13, qword ptr [rbp - 0x18]
    r13 = v5299;

    // 0x1815d1b8f: mov rcx, rax
    rcx = v7134;

    // 0x1815d1b92: sub rcx, rsi
    rcx = v7152;

    // 0x1815d1b95: sub rcx, rdx
    rcx = v7154;

    // 0x1815d1b98: sub rcx, r14
    rcx = v7162;

    // 0x1815d1b9b: sub rcx, r8
    rcx = v7170;

    // 0x1815d1bb2: add rbx, qword ptr [rbp - 0xb0]
    rbx = v2815;

    // 0x1815d1bb9: add rbx, r8
    rbx = v7205;

    // 0x1815d1bd1: add rbx, rax
    rbx = v7238;

    // 0x1815d1bd8: mov rax, qword ptr [rbp - 0x78]
    rax = v2893;

    // 0x1815d1bde: mov r14, qword ptr [rbp - 0x48]
    r14 = v6372;

    // 0x1815d1be2: or r14, qword ptr [rbp - 0xa0]
    r14 = v2912;

    // 0x1815d1bef: mov rax, r11
    rax = v7198;

    // 0x1815d1bf2: or rax, qword ptr [rbp - 0x38]
    rax = v6954;

    // 0x1815d1bfa: or r14, qword ptr [rbp - 0x28]
    r14 = v7271;

    // 0x1815d1bfe: or r14, rax
    r14 = v7307;

    // 0x1815d1c01: mov r13, r14
    r13 = v7314;

    // 0x1815d1c04: or r13, rbx
    r13 = v7321;

    // 0x1815d1c07: or r13, qword ptr [rbp - 0x30]
    r13 = v7323;

    // 0x1815d1c15: imul rax, r13
    rax = v7337;

    // 0x1815d1c30: mov r15, qword ptr [rbp - 0x118]
    r15 = v3035;

    // 0x1815d1c47: or rcx, rax
    rcx = v7364;

    // 0x1815d1c54: mov rax, rcx
    rax = v7377;

    // 0x1815d1c61: imul r11, qword ptr [rbp - 0x120]
    r11 = v2996;

    // 0x1815d1c69: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3022;

    // 0x1815d1c74: add r9, rdx
    r9 = v7389;

    // 0x1815d1ca0: mov rax, rcx
    rax = v7377;

    // 0x1815d1ca6: mov r8, rax
    r8 = v7446;

    // 0x1815d1cad: add r10, rdx
    r10 = v7447;

    // 0x1815d1cb3: add r8, r15
    r8 = v7451;

    // 0x1815d1cb6: adc r10, rdi
    r10 = v7465;

    // 0x1815d1cb9: mov al, byte ptr [rbp - 1]
    rax = t148;

    // 0x1815d1cbc: and al, byte ptr [rbp - 2]
    rax = t149;

    // 0x1815d1cbf: and al, byte ptr [rbp - 3]
    rax = t150;

    // 0x1815d1cc2: mov esi, eax
    rsi = t151;

    // 0x1815d1cc4: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2893;

    // 0x1815d1cc8: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6723;

    // 0x1815d1cce: mov rax, qword ptr [rbp - 0x80]
    rax = v3768;

    // 0x1815d1cd4: movzx r15d, sil
    r15 = t152;

    // 0x1815d1cdb: or rdx, rbx
    rdx = v7280;

    // 0x1815d1ce2: mov rax, qword ptr [rbp - 0x110]
    rax = v3738;

    // 0x1815d1ce9: or rax, rdx
    rax = v7557;

    // 0x1815d1cec: or rax, r15
    rax = v7559;

    // 0x1815d1cef: or rax, qword ptr [rbp - 0x18]
    rax = v7566;

    // 0x1815d1cf3: mov rsi, rax
    rsi = v7573;

    // 0x1815d1cf6: mul r8
    rax = v7473;

    // 0x1815d1cf9: imul r10, rsi
    r10 = v7481;

    // 0x1815d1cfd: add rdx, r10
    rdx = v7587;

    // 0x1815d1d0a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7246;

    // 0x1815d1d21: mov rax, qword ptr [rbp - 0x130]
    rax = v3048;

    // 0x1815d1d28: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7110;

    // 0x1815d1d2f: sub rax, rdx
    rax = v7661;

    // 0x1815d1d32: imul rax, r13
    rax = v7665;

    // 0x1815d1d36: add rax, rdx
    rax = v7673;

    // 0x1815d1d3e: mov rax, qword ptr [rbp - 0xd8]
    rax = v6094;

    // 0x1815d1d4c: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5979;

    // 0x1815d1d56: or rdx, rax
    rdx = v7707;

    // 0x1815d1d63: imul rax, rdx
    rax = v7721;

    // 0x1815d1d67: mov rsi, rdx
    rsi = v7714;

    // 0x1815d1d77: imul rdx, qword ptr [rbp - 0x138]
    rdx = v3061;

    // 0x1815d1d91: imul rax, rsi
    rax = v7754;

    // 0x1815d1dbc: imul rax, r13
    rax = v7785;

    // 0x1815d1dcd: imul rdx, qword ptr [rbp - 0x148]
    rdx = v3100;

    // 0x1815d1de7: imul rax, qword ptr [rbp - 0x100]
    rax = t153;

    // 0x1815d1def: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3126;

    // 0x1815d1df6: sub rax, rsi
    rax = t154;

    // 0x1815d1df9: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5800;

    // 0x1815d1e0b: imul rdx, rsi
    rdx = t155;

    // 0x1815d1e0f: sub rdx, rax
    rdx = v7840;

    // 0x1815d1e12: mov r14, qword ptr [rbp - 0x30]
    r14 = v6217;

    // 0x1815d1e1a: add rdx, rax
    rdx = v7834;

    // 0x1815d1e1d: add rsi, rdx
    rsi = v7822;

    // 0x1815d1e20: mov rax, rsi
    rax = v7866;

    // 0x1815d1e23: mov r11, qword ptr [rbp - 0x48]
    r11 = v6372;

    // 0x1815d1e27: mov rsi, r11
    rsi = v7876;

    // 0x1815d1e2a: or rsi, qword ptr [rbp - 0x28]
    rsi = v6682;

    // 0x1815d1e2e: or rsi, qword ptr [rbp - 0x40]
    rsi = v7289;

    // 0x1815d1e39: add rdx, rax
    rdx = v7874;

    // 0x1815d1e4e: mov r10, qword ptr [rbp - 0x150]
    r10 = v3152;

    // 0x1815d1e55: sub r10, rdi
    r10 = v7929;

    // 0x1815d1e5d: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3139;

    // 0x1815d1e64: sbb rdx, r8
    rdx = v7941;

    // 0x1815d1e79: mov r9, qword ptr [rbp - 0xf0]
    r9 = v5876;

    // 0x1815d1e83: or rcx, qword ptr [rbp - 0xa0]
    rcx = v2912;

    // 0x1815d1e8a: or rcx, qword ptr [rbp - 0x20]
    rcx = v7978;

    // 0x1815d1e8e: or rcx, r15
    rcx = v7985;

    // 0x1815d1e91: mov r15, qword ptr [rbp - 0x18]
    r15 = v7198;

    // 0x1815d1e95: or rcx, r15
    rcx = v7992;

    // 0x1815d1e98: or rcx, r9
    rcx = v8001;

    // 0x1815d1e9f: mov r9, rdx
    r9 = v8015;

    // 0x1815d1ea2: mov rax, rcx
    rax = v8008;

    // 0x1815d1ea8: add rdx, r9
    rdx = v8019;

    // 0x1815d1eab: add rax, rdi
    rax = v7927;

    // 0x1815d1ec1: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2828;

    // 0x1815d1ec5: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v5690;

    // 0x1815d1ecc: sub rdi, rdx
    rdi = v8076;

    // 0x1815d1ed3: mov r9, rbx
    r9 = v7832;

    // 0x1815d1ee4: sub rax, rdi
    rax = v8094;

    // 0x1815d1eeb: add rax, rdi
    rax = v8086;

    // 0x1815d1eee: add rdx, rax
    rdx = v8110;

    // 0x1815d1ef8: add rax, rdx
    rax = v8118;

    // 0x1815d1f0d: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3180;

    // 0x1815d1f14: sub rdx, rsi
    rdx = v8161;

    // 0x1815d1f1c: mov rax, qword ptr [rbp - 0x168]
    rax = v3167;

    // 0x1815d1f23: sbb rax, rdi
    rax = v8173;

    // 0x1815d1f2a: mov r8, rax
    r8 = v8183;

    // 0x1815d1f2d: mov rax, rcx
    rax = v8008;

    // 0x1815d1f33: add rdx, r8
    rdx = v8187;

    // 0x1815d1f36: add rax, rsi
    rax = v8159;

    // 0x1815d1f56: imul rax, r13
    rax = v8242;

    // 0x1815d1f8f: add rax, rsi
    rax = v8279;

    // 0x1815d1f96: sub rsi, rax
    rsi = v8275;

    // 0x1815d1fa3: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2815;

    // 0x1815d1fad: add rdx, rsi
    rdx = v8305;

    // 0x1815d1fba: add rcx, rsi
    rcx = v8321;

    // 0x1815d1fbd: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3219;

    // 0x1815d1fdc: add rax, rsi
    rax = v8351;

    // 0x1815d1fe3: mov r10, r11
    r10 = v7876;

    // 0x1815d1fe6: mov rsi, r8
    rsi = v8333;

    // 0x1815d1fe9: sub rsi, rdx
    rsi = v8369;

    // 0x1815d1fec: sub rcx, rdx
    rcx = v8341;

    // 0x1815d1fef: add rax, rdx
    rax = v8363;

    // 0x1815d1ff2: mov r11, qword ptr [rbp - 0x28]
    r11 = v6682;

    // 0x1815d1ffa: sub rcx, rsi
    rcx = v8379;

    // 0x1815d1ffd: add rax, rsi
    rax = v8397;

    // 0x1815d200a: add rdx, rax
    rdx = v8417;

    // 0x1815d200d: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7289;

    // 0x1815d2015: add rdx, rcx
    rdx = v8419;

    // 0x1815d202a: mov r8, rbx
    r8 = v7832;

    // 0x1815d203b: add rax, rcx
    rax = v8460;

    // 0x1815d2042: sub rcx, rax
    rcx = v8456;

    // 0x1815d204f: add rdx, rcx
    rdx = v8482;

    // 0x1815d2060: add rax, rcx
    rax = v8494;

    // 0x1815d2063: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3206;

    // 0x1815d206d: mov rbx, r11
    rbx = v8395;

    // 0x1815d2074: sub rdx, rcx
    rdx = v8484;

    // 0x1815d2077: add rax, rcx
    rax = v8518;

    // 0x1815d2084: add rcx, rax
    rcx = v8538;

    // 0x1815d208b: mov r11, rsi
    r11 = v8427;

    // 0x1815d208e: add rcx, rdx
    rcx = v8540;

    // 0x1815d20b1: add rax, rcx
    rax = v8579;

    // 0x1815d20c2: add rdx, qword ptr [rbp - 0x58]
    rdx = t156;

    // 0x1815d20ca: sub rcx, rax
    rcx = v8575;

    // 0x1815d20cd: add rdx, rcx
    rdx = v8599;

    // 0x1815d20d0: add rcx, qword ptr [rbp - 0x180]
    rcx = v3232;

    // 0x1815d20db: sub rcx, rdx
    rcx = v8627;

    // 0x1815d2100: add rcx, rdi
    rcx = v8303;

    // 0x1815d2103: add rcx, rax
    rcx = v8675;

    // 0x1815d2106: add rcx, rdx
    rcx = v8683;

    // 0x1815d2116: add rax, rsi
    rax = v8701;

    // 0x1815d2132: mov rdx, rdi
    rdx = v8303;

    // 0x1815d2135: mov r11, qword ptr [rbp - 0x188]
    r11 = v3009;

    // 0x1815d215c: add rcx, rax
    rcx = v8752;

    // 0x1815d2171: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5666;

    // 0x1815d2191: add rcx, rdx
    rcx = v8808;

    // 0x1815d2198: sub rdx, rcx
    rdx = v8804;

    // 0x1815d21a5: add rsi, rdx
    rsi = v8830;

    // 0x1815d21ac: sub rdx, rsi
    rdx = v8822;

    // 0x1815d21b9: add rdi, rdx
    rdi = v8852;

    // 0x1815d21c0: sub rdx, rdi
    rdx = v8844;

    // 0x1815d21cd: add r8, rdx
    r8 = v8874;

    // 0x1815d21db: sub rdx, r8
    rdx = v8866;

    // 0x1815d21e8: add r9, rdx
    r9 = v8904;

    // 0x1815d21f0: sub rdx, r9
    rdx = v8896;

    // 0x1815d21fd: add r10, rdx
    r10 = v8926;

    // 0x1815d2204: add rax, r11
    rax = v8740;

    // 0x1815d2207: add rax, rcx
    rax = v8940;

    // 0x1815d220a: add rax, rsi
    rax = v8948;

    // 0x1815d220d: add rax, rdi
    rax = v8956;

    // 0x1815d2210: add rax, r8
    rax = v8964;

    // 0x1815d2213: add rax, r9
    rax = v8972;

    // 0x1815d2216: add rax, r10
    rax = v8980;

    // 0x1815d2231: pop rbp
    rbp = v2057;

    // 0x1809ecba0: mov rbp, rsp
    rbp = v9027;

    // 0x1809ecbaa: mov r8, qword ptr [r12 + 0x78]
    r8 = v7677;

    // 0x1809ecbaf: mov r9, qword ptr [r12 + 0x178]
    r9 = v2057;

    // 0x1809ecbb7: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v8709;

    // 0x1809ecbe2: mov rdi, rcx
    rdi = v9086;

    // 0x1809ecbef: mov rdx, r9
    rdx = v9051;

    // 0x1809ecbf2: and rdx, rcx
    rdx = t157;

    // 0x1809ecbf5: lea r11, [r9 + 0x298]
    r11 = t158;

    // 0x1809ecbfc: and r11, rcx
    r11 = t159;

    // 0x1809ecbff: mov rax, r9
    rax = v9051;

    // 0x1809ecc02: shr rax, 0x25
    rax = t160;

    // 0x1809ecc09: mov esi, eax
    rsi = t161;

    // 0x1809ecc0b: adc esi, 0
    rsi = t162;

    // 0x1809ecc0e: shl rsi, 0x25
    rsi = t163;

    // 0x1809ecc19: sub r11, r10
    r11 = t164;

    // 0x1809ecc1c: add r11, rsi
    r11 = t165;

    // 0x1809ecc1f: imul r11, rdi
    r11 = v9156;

    // 0x1809ecc2c: lea r14, [r9 + rsi]
    r14 = t166;

    // 0x1809ecc30: and r14, rcx
    r14 = t167;

    // 0x1809ecc36: mov esi, eax
    rsi = t168;

    // 0x1809ecc38: adc esi, 0
    rsi = t169;

    // 0x1809ecc3b: shl rsi, 0x25
    rsi = t170;

    // 0x1809ecc3f: sub r14, r10
    r14 = t171;

    // 0x1809ecc42: add r14, rsi
    r14 = t172;

    // 0x1809ecc45: imul r14, rdi
    r14 = v9225;

    // 0x1809ecc4d: mov r14, rdi
    r14 = v9088;

    // 0x1809ecc54: add r9, 0x2c8
    r9 = t173;

    // 0x1809ecc5b: and r9, rcx
    r9 = t174;

    // 0x1809ecc61: adc eax, 0
    rax = t175;

    // 0x1809ecc64: shl rax, 0x25
    rax = t176;

    // 0x1809ecc68: sub r9, r10
    r9 = t177;

    // 0x1809ecc6b: add r9, rax
    r9 = t178;

    // 0x1809ecc6e: mov r15, r9
    r15 = v9308;

    // 0x1809ecc7b: mov rdx, r8
    rdx = v9049;

    // 0x1809ecc7e: xor rdx, rax
    rdx = t179;

    // 0x1809ecc81: imul rdx, rax
    rdx = t180;

    // 0x1809ecc85: mov rcx, rdx
    rcx = v9329;

    // 0x1809ecc88: shr rcx, 0x3c
    rcx = t181;

    // 0x1809ecc8c: mov rsi, rdx
    rsi = v9329;

    // 0x1809ecc8f: shr rsi, 0x20
    rsi = t182;

    // 0x1809ecc93: shr rsi, cl
    rsi = t183;

    // 0x1809ecc96: xor rsi, rdx
    rsi = t184;

    // 0x1809ecc99: mov r9, rsi
    r9 = v9358;

    // 0x1809ecca6: mov rdi, r8
    rdi = v9049;

    // 0x1809ecca9: xor rdi, rsi
    rdi = t185;

    // 0x1809eccac: imul rdi, rsi
    rdi = t186;

    // 0x1809eccb0: mov rcx, rdi
    rcx = v9378;

    // 0x1809eccb3: shr rcx, 0x3c
    rcx = t187;

    // 0x1809eccb7: mov rdx, rdi
    rdx = v9378;

    // 0x1809eccba: shr rdx, 0x20
    rdx = t188;

    // 0x1809eccbe: shr rdx, cl
    rdx = t189;

    // 0x1809eccc1: imul r9, rax
    r9 = t190;

    // 0x1809eccc5: xor rdx, rdi
    rdx = t191;

    // 0x1809eccc8: imul rdx, rsi
    rdx = t192;

    // 0x1809eccd6: mov rsi, r8
    rsi = v9049;

    // 0x1809eccd9: mov r10, r8
    r10 = v9049;

    // 0x1809eccdc: xor rsi, rax
    rsi = t193;

    // 0x1809eccdf: imul rsi, rax
    rsi = t194;

    // 0x1809ecce3: mov rcx, rsi
    rcx = v9435;

    // 0x1809ecce6: shr rcx, 0x3c
    rcx = t195;

    // 0x1809eccea: mov r8, rsi
    r8 = v9435;

    // 0x1809ecced: shr r8, 0x20
    r8 = t196;

    // 0x1809eccf1: shr r8, cl
    r8 = t197;

    // 0x1809eccf4: xor r8, rsi
    r8 = t198;

    // 0x1809eccf7: imul r8, rax
    r8 = t199;

    // 0x1809eccfb: xor r8, rdx
    r8 = t200;

    // 0x1809ecd08: xor rdi, r8
    rdi = t201;

    // 0x1809ecd15: mov rsi, r10
    rsi = v9426;

    // 0x1809ecd1f: xor rsi, rax
    rsi = t202;

    // 0x1809ecd22: imul rsi, rax
    rsi = t203;

    // 0x1809ecd26: mov rcx, rsi
    rcx = v9513;

    // 0x1809ecd29: shr rcx, 0x3c
    rcx = t204;

    // 0x1809ecd2d: mov r8, rsi
    r8 = v9513;

    // 0x1809ecd30: shr r8, 0x20
    r8 = t205;

    // 0x1809ecd34: shr r8, cl
    r8 = t206;

    // 0x1809ecd37: xor r8, rsi
    r8 = t207;

    // 0x1809ecd3a: imul r8, rax
    r8 = t208;

    // 0x1809ecd3e: xor r8, rdx
    r8 = t209;

    // 0x1809ecd4b: xor rcx, r8
    rcx = t210;

    // 0x1809ecd4e: imul r15, r14
    r15 = v9316;

    // 0x1809ecd56: xor r9, rdx
    r9 = t211;

    // 0x1809ecd6a: add rax, r9
    rax = t212;

    // 0x1809ecd6f: or rcx, rdi
    rcx = t213;

    // 0x1809ecd72: sete sil
    rsi = t214;

    // 0x1809ecd80: mov r8, r10
    r8 = v9426;

    // 0x1809ecd83: xor r8, rdi
    r8 = t215;

    // 0x1809ecd86: imul r8, rdi
    r8 = t216;

    // 0x1809ecd8a: mov rcx, r8
    rcx = v9639;

    // 0x1809ecd8d: shr rcx, 0x3c
    rcx = t217;

    // 0x1809ecd91: mov r9, r8
    r9 = v9639;

    // 0x1809ecd94: shr r9, 0x20
    r9 = t218;

    // 0x1809ecd98: shr r9, cl
    r9 = t219;

    // 0x1809ecd9b: xor r9, r8
    r9 = t220;

    // 0x1809ecd9e: imul r9, rdi
    r9 = t221;

    // 0x1809ecda2: xor r9, rdx
    r9 = t222;

    // 0x1809ecdb7: sete cl
    rcx = t223;

    // 0x1809ecdba: and ecx, esi
    rcx = t224;

    // 0x1809ecdc3: imul rax, rcx
    rax = t225;

    // 0x1809ecdf2: mov rcx, qword ptr [r12 + 0x170]
    rcx = v8138;

    // 0x1809ece04: mov rsi, rcx
    rsi = v9772;

    // 0x1809ece07: mov r15, rcx
    r15 = v9772;

    // 0x1809ece0a: xor rsi, r8
    rsi = v9774;

    // 0x1809ece11: mov rcx, rsi
    rcx = v9787;

    // 0x1809ece18: mov rdi, rsi
    rdi = v9787;

    // 0x1809ece2f: mov r10, r15
    r10 = v9778;

    // 0x1809ece32: xor r10, r9
    r10 = v9823;

    // 0x1809ece39: mov rcx, r10
    rcx = v9834;

    // 0x1809ece40: mov rsi, r10
    rsi = v9834;

    // 0x1809ece62: mov r9, r15
    r9 = v9778;

    // 0x1809ece65: xor r9, r8
    r9 = v9885;

    // 0x1809ece6c: mov rcx, r9
    rcx = v9896;

    // 0x1809ece73: mov r10, r9
    r10 = v9896;

    // 0x1809eceaf: mov r13, rbx
    r13 = v9053;

    // 0x1809ecec6: sub r8, rax
    r8 = t226;

    // 0x1809ecec9: imul r8, r9
    r8 = v9998;

    // 0x1809ecedd: mov r9, r15
    r9 = v9778;

    // 0x1809ecee7: xor r9, rdi
    r9 = v10019;

    // 0x1809eceee: mov rcx, r9
    rcx = v10041;

    // 0x1809ecef5: mov r10, r9
    r10 = v10041;

    // 0x1809ecf26: mov r9, rdi
    r9 = v10111;

    // 0x1809ecf37: mov rdi, r15
    rdi = v9778;

    // 0x1809ecf3a: xor rdi, rdx
    rdi = v10131;

    // 0x1809ecf41: mov rcx, rdi
    rcx = v10142;

    // 0x1809ecf48: mov r10, rdi
    r10 = v10142;

    // 0x1809ecf63: add r8, rax
    r8 = t227;

    // 0x1809ecf66: mov rax, r10
    rax = v10182;

    // 0x1809ecf69: sub rax, r8
    rax = t228;

    // 0x1809ecf76: add r11, rax
    r11 = t229;

    // 0x1809ecf9e: add r11, r8
    r11 = v10200;

    // 0x1809ecfa1: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1809ecfb3: mov rax, rdx
    rax = v10266;

    // 0x1809ecfb6: xor rax, rdi
    rax = t230;

    // 0x1809ecfb9: imul rax, rdi
    rax = t231;

    // 0x1809ecfbd: mov rcx, rax
    rcx = v10279;

    // 0x1809ecfc0: shr rcx, 0x3c
    rcx = t232;

    // 0x1809ecfc4: mov rsi, rax
    rsi = v10279;

    // 0x1809ecfc7: shr rsi, 0x20
    rsi = t233;

    // 0x1809ecfcb: shr rsi, cl
    rsi = t234;

    // 0x1809ecfce: xor rsi, rax
    rsi = t235;

    // 0x1809ecfdb: mov r9, rdx
    r9 = v10266;

    // 0x1809ecfde: xor r9, r8
    r9 = t236;

    // 0x1809ecfe1: imul r9, r8
    r9 = t237;

    // 0x1809ecfe5: mov rcx, r9
    rcx = v10326;

    // 0x1809ecfe8: shr rcx, 0x3c
    rcx = t238;

    // 0x1809ecfec: mov rax, r9
    rax = v10326;

    // 0x1809ecfef: shr rax, 0x20
    rax = t239;

    // 0x1809ecff3: shr rax, cl
    rax = t240;

    // 0x1809ecff6: imul rsi, rdi
    rsi = t241;

    // 0x1809ecffa: xor rax, r9
    rax = t242;

    // 0x1809ecffd: imul rax, r8
    rax = t243;

    // 0x1809ed001: xor rsi, rax
    rsi = t244;

    // 0x1809ed00e: mov r8, rdx
    r8 = v10266;

    // 0x1809ed011: xor r8, rdi
    r8 = t245;

    // 0x1809ed014: imul r8, rdi
    r8 = t246;

    // 0x1809ed018: mov rcx, r8
    rcx = v10388;

    // 0x1809ed01b: shr rcx, 0x3c
    rcx = t247;

    // 0x1809ed01f: mov r9, r8
    r9 = v10388;

    // 0x1809ed022: shr r9, 0x20
    r9 = t248;

    // 0x1809ed026: shr r9, cl
    r9 = t249;

    // 0x1809ed033: xor rcx, rsi
    rcx = t250;

    // 0x1809ed036: mov rsi, rcx
    rsi = v10419;

    // 0x1809ed040: xor r9, r8
    r9 = t251;

    // 0x1809ed043: imul r9, rdi
    r9 = t252;

    // 0x1809ed047: xor r9, rax
    r9 = t253;

    // 0x1809ed054: xor rdi, r9
    rdi = t254;

    // 0x1809ed071: sub r14, r11
    r14 = t255;

    // 0x1809ed07e: imul r14, rcx
    r14 = v10499;

    // 0x1809ed082: mov rcx, rsi
    rcx = v10426;

    // 0x1809ed085: or rcx, rdi
    rcx = t256;

    // 0x1809ed088: sete sil
    rsi = t257;

    // 0x1809ed096: mov r8, rdx
    r8 = v10266;

    // 0x1809ed099: xor r8, rdi
    r8 = t258;

    // 0x1809ed09c: imul r8, rdi
    r8 = t259;

    // 0x1809ed0a0: mov rcx, r8
    rcx = v10546;

    // 0x1809ed0a3: shr rcx, 0x3c
    rcx = t260;

    // 0x1809ed0a7: mov r9, r8
    r9 = v10546;

    // 0x1809ed0aa: shr r9, 0x20
    r9 = t261;

    // 0x1809ed0ae: shr r9, cl
    r9 = t262;

    // 0x1809ed0b1: xor r9, r8
    r9 = t263;

    // 0x1809ed0b4: imul r9, rdi
    r9 = t264;

    // 0x1809ed0b8: and sil, bl
    rsi = t265;

    // 0x1809ed0bb: xor r9, rax
    r9 = t266;

    // 0x1809ed0ca: xor rdi, r9
    rdi = t267;

    // 0x1809ed0d4: sete cl
    rcx = t268;

    // 0x1809ed0d7: mov r8, rcx
    r8 = v10627;

    // 0x1809ed0e4: xor rdx, rdi
    rdx = t269;

    // 0x1809ed0e7: imul rdx, rdi
    rdx = t270;

    // 0x1809ed0eb: mov rcx, rdx
    rcx = v10640;

    // 0x1809ed0ee: shr rcx, 0x3c
    rcx = t271;

    // 0x1809ed0f2: mov rbx, rdx
    rbx = v10640;

    // 0x1809ed0f5: shr rbx, 0x20
    rbx = t272;

    // 0x1809ed0f9: shr rbx, cl
    rbx = t273;

    // 0x1809ed0fc: movzx ecx, sil
    rcx = t274;

    // 0x1809ed100: and r8d, ecx
    r8 = t275;

    // 0x1809ed103: mov rsi, r8
    rsi = v10674;

    // 0x1809ed10d: xor rbx, rdx
    rbx = t276;

    // 0x1809ed110: mov r10, qword ptr [r12 + 0xc8]
    r10 = v7801;

    // 0x1809ed122: mov r9, r10
    r9 = v10701;

    // 0x1809ed125: xor r9, r8
    r9 = t277;

    // 0x1809ed128: imul r9, r8
    r9 = t278;

    // 0x1809ed12c: mov rcx, r9
    rcx = v10714;

    // 0x1809ed12f: shr rcx, 0x3c
    rcx = t279;

    // 0x1809ed133: mov rdx, r9
    rdx = v10714;

    // 0x1809ed136: shr rdx, 0x20
    rdx = t280;

    // 0x1809ed13a: shr rdx, cl
    rdx = t281;

    // 0x1809ed13d: imul rbx, rdi
    rbx = t282;

    // 0x1809ed141: xor rbx, rax
    rbx = t283;

    // 0x1809ed14b: xor rdx, r9
    rdx = t284;

    // 0x1809ed14e: imul rdx, r8
    rdx = t285;

    // 0x1809ed15c: mov rdi, r10
    rdi = v10701;

    // 0x1809ed15f: xor rdi, rax
    rdi = t286;

    // 0x1809ed162: imul rdi, rax
    rdi = t287;

    // 0x1809ed166: mov rcx, rdi
    rcx = v10787;

    // 0x1809ed169: shr rcx, 0x3c
    rcx = t288;

    // 0x1809ed16d: mov r8, rdi
    r8 = v10787;

    // 0x1809ed170: shr r8, 0x20
    r8 = t289;

    // 0x1809ed174: shr r8, cl
    r8 = t290;

    // 0x1809ed177: xor r8, rdi
    r8 = t291;

    // 0x1809ed17a: imul r8, rax
    r8 = t292;

    // 0x1809ed182: sub rbx, r11
    rbx = t293;

    // 0x1809ed189: sub rbx, r14
    rbx = t294;

    // 0x1809ed196: add rbx, rax
    rbx = t295;

    // 0x1809ed199: imul rbx, rsi
    rbx = t296;

    // 0x1809ed1a0: mov r15, qword ptr [rbp - 0x30]
    r15 = v9088;

    // 0x1809ed1a7: lea rdi, [r14 + rbx]
    rdi = t297;

    // 0x1809ed1ab: add rdi, r11
    rdi = t298;

    // 0x1809ed1b8: sub r9, rdi
    r9 = t299;

    // 0x1809ed1c2: imul r9, rax
    r9 = v10902;

    // 0x1809ed1c6: xor r8, rdx
    r8 = t300;

    // 0x1809ed1d6: sete sil
    rsi = t301;

    // 0x1809ed1e8: mov r8, r10
    r8 = v10701;

    // 0x1809ed1eb: xor r8, rax
    r8 = t302;

    // 0x1809ed1ee: imul r8, rax
    r8 = t303;

    // 0x1809ed1f2: mov rcx, r8
    rcx = v10961;

    // 0x1809ed1f5: shr rcx, 0x3c
    rcx = t304;

    // 0x1809ed1f9: mov r14, r8
    r14 = v10961;

    // 0x1809ed1fc: shr r14, 0x20
    r14 = t305;

    // 0x1809ed200: shr r14, cl
    r14 = t306;

    // 0x1809ed203: xor r14, r8
    r14 = t307;

    // 0x1809ed206: imul r14, rax
    r14 = t308;

    // 0x1809ed20a: xor r14, rdx
    r14 = t309;

    // 0x1809ed21d: sete r11b
    r11 = t310;

    // 0x1809ed22b: mov r8, r10
    r8 = v10701;

    // 0x1809ed22e: xor r8, rax
    r8 = t311;

    // 0x1809ed231: imul r8, rax
    r8 = t312;

    // 0x1809ed235: mov rcx, r8
    rcx = v11038;

    // 0x1809ed238: shr rcx, 0x3c
    rcx = t313;

    // 0x1809ed23c: mov r14, r8
    r14 = v11038;

    // 0x1809ed23f: shr r14, 0x20
    r14 = t314;

    // 0x1809ed243: shr r14, cl
    r14 = t315;

    // 0x1809ed246: xor r14, r8
    r14 = t316;

    // 0x1809ed249: imul r14, rax
    r14 = t317;

    // 0x1809ed24d: and sil, r11b
    rsi = t318;

    // 0x1809ed250: and sil, r15b
    rsi = t319;

    // 0x1809ed253: xor r14, rdx
    r14 = t320;

    // 0x1809ed266: mov rcx, qword ptr [r12]
    rcx = v7615;

    // 0x1809ed26e: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x1809ed285: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1809ed291: mov rax, qword ptr [r12 + 0x80]
    rax = v7739;

    // 0x1809ed29d: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1809ed2ac: mov rcx, qword ptr [r12 + 0x188]
    rcx = v8212;

    // 0x1809ed2bb: mov rcx, qword ptr [r12 + 0x180]
    rcx = v8204;

    // 0x1809ed2ca: mov rax, qword ptr [r12 + 0x198]
    rax = v8433;

    // 0x1809ed2f8: mov rax, qword ptr [rbp - 0x18]
    rax = v9164;

    // 0x1809ed304: sete r13b
    r13 = t321;

    // 0x1809ed312: xor r10, rcx
    r10 = t322;

    // 0x1809ed315: imul r10, rcx
    r10 = t323;

    // 0x1809ed319: mov rcx, r10
    rcx = v11289;

    // 0x1809ed31c: shr rcx, 0x3c
    rcx = t324;

    // 0x1809ed320: mov r15, r10
    r15 = v11289;

    // 0x1809ed323: shr r15, 0x20
    r15 = t325;

    // 0x1809ed327: shr r15, cl
    r15 = t326;

    // 0x1809ed32a: mov rcx, r8
    rcx = v11261;

    // 0x1809ed32d: mov r8, qword ptr [rbp - 0x28]
    r8 = v9233;

    // 0x1809ed335: mov r8, qword ptr [rbp - 0x20]
    r8 = v9569;

    // 0x1809ed33d: xor r15, r10
    r15 = t327;

    // 0x1809ed34a: imul r15, rax
    r15 = t328;

    // 0x1809ed34e: xor r15, rdx
    r15 = t329;

    // 0x1809ed355: sub r15, qword ptr [rbp - 0x68]
    r15 = t330;

    // 0x1809ed359: sub r15, qword ptr [rbp - 0x10]
    r15 = t331;

    // 0x1809ed35d: sub r15, rbx
    r15 = t332;

    // 0x1809ed360: sub r15, r9
    r15 = t333;

    // 0x1809ed36d: add rdx, r15
    rdx = t334;

    // 0x1809ed370: add rdi, qword ptr [rbp - 0x38]
    rdi = t335;

    // 0x1809ed374: add rdi, r9
    rdi = t336;

    // 0x1809ed381: add r15, rdi
    r15 = t337;

    // 0x1809ed384: movzx eax, sil
    rax = t338;

    // 0x1809ed388: and eax, r13d
    rax = t339;

    // 0x1809ed38b: imul rdx, rax
    rdx = t340;

    // 0x1809ed38f: mov rsi, rax
    rsi = v11441;

    // 0x1809ed396: add r15, rdx
    r15 = t341;

    // 0x1809ed39d: sub r14, r8
    r14 = v11129;

    // 0x1809ed3b8: or rbx, rsi
    rbx = v11452;

    // 0x1809ed3bb: imul r14, rbx
    r14 = t342;

    // 0x1809ed3bf: add r14, r8
    r14 = v11539;

    // 0x1809ed3c2: mov r10, qword ptr [rbp - 0x50]
    r10 = v11222;

    // 0x1809ed3c6: mov rsi, qword ptr [rbp - 0x58]
    rsi = v11144;

    // 0x1809ed3cd: mov rdi, qword ptr [rbp - 0x60]
    rdi = v11131;

    // 0x1809ed3d1: mov r9, rdi
    r9 = v11563;

    // 0x1809ed3d7: and r13b, byte ptr [rbp - 1]
    r13 = t343;

    // 0x1809ed3db: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9088;

    // 0x1809ed3df: and r13b, dl
    r13 = t344;

    // 0x1809ed3e2: movzx ecx, r13b
    rcx = t345;

    // 0x1809ed3e6: and r11d, ecx
    r11 = t346;

    // 0x1809ed3eb: mov r13, qword ptr [rbp - 0x80]
    r13 = v9976;

    // 0x1809ed3f2: or r11d, ecx
    r11 = t347;

    // 0x1809ed3f5: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v10609;

    // 0x1809ed3fc: or rcx, qword ptr [rbp - 0xb8]
    rcx = t348;

    // 0x1809ed408: or rcx, qword ptr [rbp - 0xc0]
    rcx = t349;

    // 0x1809ed40f: setne cl
    rcx = t350;

    // 0x1809ed412: or cl, dl
    rcx = t350;

    // 0x1809ed414: and cl, al
    rcx = t351;

    // 0x1809ed416: movzx ecx, cl
    rcx = t352;

    // 0x1809ed419: or rcx, r11
    rcx = t353;

    // 0x1809ed41c: mov rax, rcx
    rax = v11667;

    // 0x1809ed41f: mul rsi
    rax = t354;
    rdx = t355;

    // 0x1809ed422: imul r9, rcx
    r9 = t356;

    // 0x1809ed426: or rdx, r9
    rdx = t357;

    // 0x1809ed429: mov r11, r10
    r11 = v11551;

    // 0x1809ed42c: add rax, r10
    rax = t358;

    // 0x1809ed42f: adc rdx, rdi
    rdx = t359;

    // 0x1809ed445: mov rdx, qword ptr [rbp - 0x100]
    rdx = v9426;

    // 0x1809ed44c: sub r8, rdx
    r8 = t360;

    // 0x1809ed44f: imul r8, qword ptr [rbp - 0x40]
    r8 = v11756;

    // 0x1809ed45e: imul rax, rdx
    rax = t361;

    // 0x1809ed462: add rdx, r8
    rdx = t362;

    // 0x1809ed465: sub rax, r8
    rax = t363;

    // 0x1809ed468: mov r14, qword ptr [rbp - 0x10]
    r14 = v11441;

    // 0x1809ed46c: imul rax, r14
    rax = t364;

    // 0x1809ed470: add rax, rdx
    rax = t365;

    // 0x1809ed485: mov rsi, qword ptr [rbp - 0x78]
    rsi = v11170;

    // 0x1809ed489: sub rsi, rax
    rsi = t366;

    // 0x1809ed496: add rdx, rsi
    rdx = t367;

    // 0x1809ed4a6: imul rdx, rbx
    rdx = t368;

    // 0x1809ed4aa: add r8, rdx
    r8 = t369;

    // 0x1809ed4bf: mov rdx, qword ptr [rbp - 0x88]
    rdx = v11183;

    // 0x1809ed4c6: imul rax, rdx
    rax = t370;

    // 0x1809ed4ca: imul rax, r14
    rax = t371;

    // 0x1809ed4ce: add rax, rdx
    rax = t372;

    // 0x1809ed4d9: mov rax, qword ptr [rbp - 0xe8]
    rax = v9778;

    // 0x1809ed4e0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v11265;

    // 0x1809ed4e4: sub rax, rdx
    rax = v11908;

    // 0x1809ed4eb: add rax, rdx
    rax = v11910;

    // 0x1809ed4fb: mov rdi, qword ptr [rbp - 0x90]
    rdi = v11209;

    // 0x1809ed50f: mov rsi, qword ptr [rbp - 0x98]
    rsi = v11196;

    // 0x1809ed531: mov rax, rcx
    rax = v11667;

    // 0x1809ed534: mul rdx
    rax = t373;
    rdx = t374;

    // 0x1809ed537: imul rsi, rcx
    rsi = t375;

    // 0x1809ed53b: or rdx, rsi
    rdx = t376;

    // 0x1809ed53e: add rax, r8
    rax = t377;

    // 0x1809ed541: adc rdx, r9
    rdx = t378;

    // 0x1809ed54e: add rcx, rax
    rcx = t379;

    // 0x1809ed55b: adc rax, rdx
    rax = t380;

    // 0x1809ed57e: mov r10, qword ptr [rbp - 0xf8]
    r10 = v9978;

    // 0x1809ed585: imul rcx, r10
    rcx = v12072;

    // 0x1809ed58c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v11116;

    // 0x1809ed590: mov rax, rdi
    rax = v12094;

    // 0x1809ed5af: add rdx, rcx
    rdx = v12086;

    // 0x1809ed5b2: mov r13, qword ptr [rbp - 0xc8]
    r13 = v10674;

    // 0x1809ed5b9: mov rsi, r13
    rsi = v12136;

    // 0x1809ed5bc: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v10507;

    // 0x1809ed5c3: or rsi, rbx
    rsi = t381;

    // 0x1809ed5c6: mov rax, qword ptr [rbp - 0xa0]
    rax = v11235;

    // 0x1809ed5d0: imul rax, rsi
    rax = t382;

    // 0x1809ed5d4: add rax, rdx
    rax = t383;

    // 0x1809ed5e1: sub rcx, rax
    rcx = t384;

    // 0x1809ed5e4: imul rcx, r14
    rcx = t385;

    // 0x1809ed5e8: add rcx, rax
    rcx = t386;

    // 0x1809ed5f3: mov r8, qword ptr [rbp - 0x108]
    r8 = v9740;

    // 0x1809ed5fa: or r8, qword ptr [rbp - 0x20]
    r8 = v11496;

    // 0x1809ed5fe: or r8, rsi
    r8 = v12142;

    // 0x1809ed60b: imul rcx, r8
    rcx = t387;

    // 0x1809ed619: imul r8, rdx
    r8 = t388;

    // 0x1809ed61d: mov r9, r8
    r9 = v12228;

    // 0x1809ed62a: add r8, r9
    r8 = t389;

    // 0x1809ed62d: add rcx, rdx
    rcx = t390;

    // 0x1809ed630: imul r8, r14
    r8 = t391;

    // 0x1809ed634: add rcx, r8
    rcx = t392;

    // 0x1809ed63f: mov rcx, rdi
    rcx = v12094;

    // 0x1809ed642: mov rax, qword ptr [rbp - 0xb0]
    rax = v11248;

    // 0x1809ed649: sub rcx, rax
    rcx = v12275;

    // 0x1809ed659: imul rdx, r10
    rdx = v12289;

    // 0x1809ed65d: mov r8, r10
    r8 = v12080;

    // 0x1809ed660: sub r11, rax
    r11 = v11692;

    // 0x1809ed666: imul r11, rsi
    r11 = t393;

    // 0x1809ed66a: add rcx, qword ptr [rbp - 0x70]
    rcx = t394;

    // 0x1809ed66e: add rax, rdx
    rax = v12297;

    // 0x1809ed671: sub rcx, rdx
    rcx = t395;

    // 0x1809ed674: add rax, r11
    rax = t396;

    // 0x1809ed677: sub rcx, r11
    rcx = t397;

    // 0x1809ed684: add rdx, rcx
    rdx = t398;

    // 0x1809ed687: imul rdx, r14
    rdx = t399;

    // 0x1809ed68b: add rdx, rax
    rdx = t400;

    // 0x1809ed6a0: add rax, qword ptr [rbp - 0x118]
    rax = t401;

    // 0x1809ed6a7: mov rdx, qword ptr [rbp - 0x110]
    rdx = v9701;

    // 0x1809ed6ae: imul rax, rdx
    rax = t402;

    // 0x1809ed6b9: sub rcx, rax
    rcx = t403;

    // 0x1809ed6bc: mov r10, rbx
    r10 = v12140;

    // 0x1809ed6bf: imul rcx, rbx
    rcx = v12414;

    // 0x1809ed6c3: mov r9, qword ptr [rbp - 0xd8]
    r9 = v10747;

    // 0x1809ed6ca: sub r9, rax
    r9 = t404;

    // 0x1809ed6cd: sub r9, rcx
    r9 = t405;

    // 0x1809ed6da: add r9, rbx
    r9 = t406;

    // 0x1809ed6dd: mov r15, qword ptr [rbp - 0xd0]
    r15 = v11157;

    // 0x1809ed6e7: add rdi, rax
    rdi = t407;

    // 0x1809ed6ea: add rdi, rcx
    rdi = t408;

    // 0x1809ed6f7: add rax, rdi
    rax = t409;

    // 0x1809ed706: mov rbx, r13
    rbx = v12136;

    // 0x1809ed709: imul r9, r13
    r9 = t410;

    // 0x1809ed70d: add rax, r9
    rax = t411;

    // 0x1809ed722: mov rcx, rdx
    rcx = v12406;

    // 0x1809ed725: imul rax, rdx
    rax = t412;

    // 0x1809ed733: imul rdx, rcx
    rdx = t413;

    // 0x1809ed741: add rcx, rdx
    rcx = t414;

    // 0x1809ed744: imul rcx, r8
    rcx = v12544;

    // 0x1809ed748: sub rdx, rcx
    rdx = t415;

    // 0x1809ed755: add r8, rdx
    r8 = t416;

    // 0x1809ed75d: sub rdx, r8
    rdx = v12556;

    // 0x1809ed76a: add r9, rdx
    r9 = t417;

    // 0x1809ed76d: imul r9, r10
    r9 = v12588;

    // 0x1809ed771: sub rdx, r9
    rdx = t418;

    // 0x1809ed774: imul rbx, rdx
    rbx = t419;

    // 0x1809ed778: sub rdx, rbx
    rdx = t420;

    // 0x1809ed785: add r10, rdx
    r10 = t421;

    // 0x1809ed788: imul r10, qword ptr [rbp - 0x40]
    r10 = v12622;

    // 0x1809ed78d: sub rdx, r10
    rdx = t422;

    // 0x1809ed79a: add r11, rdx
    r11 = t423;

    // 0x1809ed79d: imul r11, r14
    r11 = t424;

    // 0x1809ed7a1: add rax, r15
    rax = t425;

    // 0x1809ed7a4: add rax, rcx
    rax = t426;

    // 0x1809ed7a7: add rax, r8
    rax = v12664;

    // 0x1809ed7aa: add rax, r9
    rax = t427;

    // 0x1809ed7ad: add rax, rbx
    rax = t428;

    // 0x1809ed7b0: add rax, r10
    rax = t429;

    // 0x1809ed7b3: add rax, r11
    rax = t430;

    // 0x1809ed7c0: add rcx, rax
    rcx = t431;

    // 0x1809ed7c3: add rcx, qword ptr [rbp - 0x28]
    rcx = t432;

    // 0x1809ed7ce: pop rbp
    rbp = v9022;

    // 0x1803daacd: mov rsp, r12
    rsp = v6706;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v11543;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = t433;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7404;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11796;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11858;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7770;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7801;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v11889;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7906;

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
    rax = v11924;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t434;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8258;

    // 0x180185a9d: mov rsi, rdx
    rsi = v12773;

    // 0x180185aa0: mov rbx, rcx
    rbx = v12771;

    // 0x180185aad: mov rdx, rcx
    rdx = v12771;

    // 0x180185ab0: imul rdx, rax
    rdx = t435;

    // 0x180185ab4: mov r15, rdx
    r15 = v12924;

    // 0x180185ab7: shr r15, 0x20
    r15 = t436;

    // 0x180185abb: mov rcx, rdx
    rcx = v12924;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t437;

    // 0x180185ac2: shr r15, cl
    r15 = t438;

    // 0x180185ac5: xor r15, rdx
    r15 = t439;

    // 0x180185ac8: imul r15, rax
    r15 = t440;

    // 0x180185acc: xor r15, rbx
    r15 = t441;

    // 0x180185ad9: imul rax, r15
    rax = t442;

    // 0x180185ae4: neg rax
    rax = t443;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t444;

    // 0x180185b00: neg rax
    rax = t445;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t446;

    // 0x180185b1c: neg rax
    rax = t447;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t448;

    // 0x180185b38: neg rax
    rax = t449;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t450;

    // 0x180185b57: xor r8, rbx
    r8 = t451;

    // 0x180185b5a: xor r8, rax
    r8 = t452;

    // 0x180185b67: imul rax, r15
    rax = t453;

    // 0x180185b72: sub r9, rax
    r9 = t454;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t455;
    *(uint8_t*)0x7fff001fee4e = t456;
    *(uint8_t*)0x7fff001fee4d = t457;
    *(uint8_t*)0x7fff001fee4c = t458;
    *(uint8_t*)0x7fff001fee4b = t459;
    *(uint8_t*)0x7fff001fee4a = t460;
    *(uint8_t*)0x7fff001fee49 = t461;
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
    *(uint8_t*)0x7fff001fee7f = t462;
    *(uint8_t*)0x7fff001fee7e = t463;
    *(uint8_t*)0x7fff001fee7d = t464;
    *(uint8_t*)0x7fff001fee7c = t465;
    *(uint8_t*)0x7fff001fee7b = t466;
    *(uint8_t*)0x7fff001fee7a = t467;
    *(uint8_t*)0x7fff001fee79 = t468;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t469;
    *(uint8_t*)0x7fff001fee26 = t470;
    *(uint8_t*)0x7fff001fee25 = t471;
    *(uint8_t*)0x7fff001fee24 = t472;
    *(uint8_t*)0x7fff001fee23 = t473;
    *(uint8_t*)0x7fff001fee22 = t474;
    *(uint8_t*)0x7fff001fee21 = t475;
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
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t476;
    *(uint8_t*)0x7fff001feebe = t477;
    *(uint8_t*)0x7fff001feebd = t478;
    *(uint8_t*)0x7fff001feebc = t479;
    *(uint8_t*)0x7fff001feebb = t480;
    *(uint8_t*)0x7fff001feeba = t481;
    *(uint8_t*)0x7fff001feeb9 = t482;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t483;
    *(uint8_t*)0x7fff001feec6 = t484;
    *(uint8_t*)0x7fff001feec5 = t485;
    *(uint8_t*)0x7fff001feec4 = t486;
    *(uint8_t*)0x7fff001feec3 = t487;
    *(uint8_t*)0x7fff001feec2 = t488;
    *(uint8_t*)0x7fff001feec1 = t489;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t490;
    *(uint8_t*)0x7fff001feee6 = t491;
    *(uint8_t*)0x7fff001feee5 = t492;
    *(uint8_t*)0x7fff001feee4 = t493;
    *(uint8_t*)0x7fff001feee3 = t494;
    *(uint8_t*)0x7fff001feee2 = t495;
    *(uint8_t*)0x7fff001feee1 = t496;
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
    *(uint8_t*)0x7fff001feeff = t497;
    *(uint8_t*)0x7fff001feefe = t498;
    *(uint8_t*)0x7fff001feefd = t499;
    *(uint8_t*)0x7fff001feefc = t500;
    *(uint8_t*)0x7fff001feefb = t501;
    *(uint8_t*)0x7fff001feefa = t502;
    *(uint8_t*)0x7fff001feef9 = t503;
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
    *(uint8_t*)0x7fff001fef0f = t504;
    *(uint8_t*)0x7fff001fef0e = t505;
    *(uint8_t*)0x7fff001fef0d = t506;
    *(uint8_t*)0x7fff001fef0c = t507;
    *(uint8_t*)0x7fff001fef0b = t508;
    *(uint8_t*)0x7fff001fef0a = t509;
    *(uint8_t*)0x7fff001fef09 = t510;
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
    *(uint8_t*)0x7fff001fef37 = t511;
    *(uint8_t*)0x7fff001fef36 = t512;
    *(uint8_t*)0x7fff001fef35 = t513;
    *(uint8_t*)0x7fff001fef34 = t514;
    *(uint8_t*)0x7fff001fef33 = t515;
    *(uint8_t*)0x7fff001fef32 = t516;
    *(uint8_t*)0x7fff001fef31 = t517;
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
    *(uint8_t*)0x7fff001fef67 = t518;
    *(uint8_t*)0x7fff001fef66 = t519;
    *(uint8_t*)0x7fff001fef65 = t520;
    *(uint8_t*)0x7fff001fef64 = t521;
    *(uint8_t*)0x7fff001fef63 = t522;
    *(uint8_t*)0x7fff001fef62 = t523;
    *(uint8_t*)0x7fff001fef61 = t524;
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
    *(uint8_t*)0x7fff001fef7f = t525;
    *(uint8_t*)0x7fff001fef7e = t526;
    *(uint8_t*)0x7fff001fef7d = t527;
    *(uint8_t*)0x7fff001fef7c = t528;
    *(uint8_t*)0x7fff001fef7b = t529;
    *(uint8_t*)0x7fff001fef7a = t530;
    *(uint8_t*)0x7fff001fef79 = t531;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t532;
    *(uint8_t*)0x7fff001fefbe = t533;
    *(uint8_t*)0x7fff001fefbd = t534;
    *(uint8_t*)0x7fff001fefbc = t535;
    *(uint8_t*)0x7fff001fefbb = t536;
    *(uint8_t*)0x7fff001fefba = t537;
    *(uint8_t*)0x7fff001fefb9 = t538;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ca675: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180bc15c2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180bc15cd: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0xbfde53cd9561bb730fcf55c38a682651;

    // 0x180bc15e3: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x1815d0e73: push rbp
    *(uint8_t*)0x7fff001fee37 = t532;
    *(uint8_t*)0x7fff001fee36 = t533;
    *(uint8_t*)0x7fff001fee35 = t534;
    *(uint8_t*)0x7fff001fee34 = t535;
    *(uint8_t*)0x7fff001fee33 = t536;
    *(uint8_t*)0x7fff001fee32 = t537;
    *(uint8_t*)0x7fff001fee31 = t538;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1815d0e85: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v2815;

    // 0x1815d0eb3: cmp rdx, rax
    *(bytes<0>*)<sym> = v2843;

    // 0x1815d0ed8: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xdad7535682c516fb;

    // 0x1815d0ee2: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v2912;

    // 0x1815d0ef5: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xdad7535682c516fc;

    // 0x1815d0f25: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v2813;

    // 0x1815d0f30: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t539;
    *(uint8_t*)0x7fff001fed16 = t540;
    *(uint8_t*)0x7fff001fed15 = t541;
    *(uint8_t*)0x7fff001fed14 = t542;
    *(uint8_t*)0x7fff001fed13 = t543;
    *(uint8_t*)0x7fff001fed12 = t544;
    *(uint8_t*)0x7fff001fed11 = t545;
    *(uint64_t*)0x7fff001fed10 = v2996;

    // 0x1815d0f3b: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x7f;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xb6;
    *(uint64_t*)0x7fff001feca8 = v3009;

    // 0x1815d0f46: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3022;

    // 0x1815d0f51: mov qword ptr [rbp - 0x118], rdi
    *(uint64_t*)0x7fff001fed18 = v3035;

    // 0x1815d0f5c: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t546;
    *(uint8_t*)0x7fff001fed06 = t547;
    *(uint8_t*)0x7fff001fed05 = t548;
    *(uint8_t*)0x7fff001fed04 = t549;
    *(uint8_t*)0x7fff001fed03 = t550;
    *(uint8_t*)0x7fff001fed02 = t551;
    *(uint8_t*)0x7fff001fed01 = t552;
    *(uint64_t*)0x7fff001fed00 = v3048;

    // 0x1815d0f6a: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t553;
    *(uint8_t*)0x7fff001fecfe = t554;
    *(uint8_t*)0x7fff001fecfd = t555;
    *(uint8_t*)0x7fff001fecfc = t556;
    *(uint8_t*)0x7fff001fecfb = t557;
    *(uint8_t*)0x7fff001fecfa = t558;
    *(uint8_t*)0x7fff001fecf9 = t559;
    *(uint64_t*)0x7fff001fecf8 = v3061;

    // 0x1815d0f78: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3074;

    // 0x1815d0f86: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t560;
    *(uint8_t*)0x7fff001fedf6 = t561;
    *(uint8_t*)0x7fff001fedf5 = t562;
    *(uint8_t*)0x7fff001fedf4 = t563;
    *(uint8_t*)0x7fff001fedf3 = t564;
    *(uint8_t*)0x7fff001fedf2 = t565;
    *(uint8_t*)0x7fff001fedf1 = t566;
    *(uint64_t*)0x7fff001fedf0 = v3087;

    // 0x1815d0f91: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t567;
    *(uint8_t*)0x7fff001fecee = t568;
    *(uint8_t*)0x7fff001feced = t569;
    *(uint8_t*)0x7fff001fecec = t570;
    *(uint8_t*)0x7fff001feceb = t571;
    *(uint8_t*)0x7fff001fecea = t572;
    *(uint8_t*)0x7fff001fece9 = t573;
    *(uint64_t*)0x7fff001fece8 = v3100;

    // 0x1815d0f9f: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t574;
    *(uint8_t*)0x7fff001fedee = t575;
    *(uint8_t*)0x7fff001feded = t576;
    *(uint8_t*)0x7fff001fedec = t577;
    *(uint8_t*)0x7fff001fedeb = t578;
    *(uint8_t*)0x7fff001fedea = t579;
    *(uint8_t*)0x7fff001fede9 = t580;
    *(uint64_t*)0x7fff001fede8 = v3113;

    // 0x1815d0faa: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t581;
    *(uint8_t*)0x7fff001fed9e = t582;
    *(uint8_t*)0x7fff001fed9d = t583;
    *(uint8_t*)0x7fff001fed9c = t584;
    *(uint8_t*)0x7fff001fed9b = t585;
    *(uint8_t*)0x7fff001fed9a = t586;
    *(uint8_t*)0x7fff001fed99 = t587;
    *(uint64_t*)0x7fff001fed98 = v3126;

    // 0x1815d0fb8: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3139;

    // 0x1815d0fc6: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3152;

    // 0x1815d0fdb: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3167;

    // 0x1815d0fe9: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3180;

    // 0x1815d0ff7: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3193;

    // 0x1815d1005: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0xbf;
    *(uint8_t*)0x7fff001fecbe = 0xde;
    *(uint8_t*)0x7fff001fecbd = 0x53;
    *(uint8_t*)0x7fff001fecbc = 0xcd;
    *(uint8_t*)0x7fff001fecbb = 0x95;
    *(uint8_t*)0x7fff001fecba = 0x61;
    *(uint8_t*)0x7fff001fecb9 = 0xbb;
    *(uint64_t*)0x7fff001fecb8 = v3206;

    // 0x1815d1013: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v3219;

    // 0x1815d1021: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3232;

    // 0x1815d1028: mov dword ptr [rdx + rcx], esi
    *(uint8_t*)0x13 = 0x1;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint8_t*)0x10 = 0x0;
    *(uint32_t*)0x10 = 0x1000000;

    // 0x1815d1033: cmp rcx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d1068: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0xf;
    *(uint64_t*)0x18 = v3304;

    // 0x1815d1074: cmp rcx, rax
    *(bytes<0>*)<sym> = v3339;

    // 0x1815d107a: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2869;

    // 0x1815d1092: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v2964;

    // 0x1815d10b0: cmp rdi, rax
    *(bytes<0>*)<sym> = v3433;

    // 0x1815d10b9: mov dword ptr [rcx + rdx], esi
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint8_t*)0x20 = 0x0;
    *(uint32_t*)0x20 = 0x0;

    // 0x1815d10ea: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x2f = 0x0;
    *(uint8_t*)0x2e = 0x0;
    *(uint8_t*)0x2d = 0x0;
    *(uint8_t*)0x2c = 0x0;
    *(uint8_t*)0x2b = 0x0;
    *(uint8_t*)0x2a = 0x0;
    *(uint8_t*)0x29 = 0x0;
    *(uint64_t*)0x28 = v3490;

    // 0x1815d10f4: mov eax, ebx
    *(bytes<0>*)<sym> = t588;

    // 0x1815d10f6: and eax, r11d
    *(bytes<0>*)<sym> = t589;

    // 0x1815d10fb: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = t590;
    *(uint8_t*)0x7fff001fee12 = t591;
    *(uint8_t*)0x7fff001fee11 = t592;
    *(uint32_t*)0x7fff001fee10 = v3530;

    // 0x1815d10fe: lea eax, [rbx + 0x270]
    *(bytes<0>*)<sym> = t593;

    // 0x1815d1104: and eax, r11d
    *(bytes<0>*)<sym> = t594;

    // 0x1815d110e: mov ecx, edx
    *(bytes<0>*)<sym> = t595;

    // 0x1815d1110: and ecx, r11d
    *(bytes<0>*)<sym> = t596;

    // 0x1815d1115: mov dword ptr [rbp - 0x28], ecx
    *(uint8_t*)0x7fff001fee0b = t597;
    *(uint8_t*)0x7fff001fee0a = t598;
    *(uint8_t*)0x7fff001fee09 = t599;
    *(uint32_t*)0x7fff001fee08 = v3570;

    // 0x1815d1118: cmp eax, edi
    *(bytes<0>*)<sym> = t600;

    // 0x1815d111a: mov ecx, edx
    *(bytes<0>*)<sym> = t595;

    // 0x1815d111f: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t601;
    *(uint8_t*)0x7fff001fee26 = t602;
    *(uint8_t*)0x7fff001fee25 = t603;
    *(uint8_t*)0x7fff001fee24 = t604;
    *(uint8_t*)0x7fff001fee23 = t605;
    *(uint8_t*)0x7fff001fee22 = t606;
    *(uint8_t*)0x7fff001fee21 = t607;
    *(uint64_t*)0x7fff001fee20 = v3560;

    // 0x1815d1123: adc ecx, 0
    *(bytes<0>*)<sym> = t608;

    // 0x1815d112f: and edx, r11d
    *(bytes<0>*)<sym> = t609;

    // 0x1815d1135: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t610;
    *(uint8_t*)0x7fff001fee06 = t611;
    *(uint8_t*)0x7fff001fee05 = t612;
    *(uint8_t*)0x7fff001fee04 = t613;
    *(uint8_t*)0x7fff001fee03 = t614;
    *(uint8_t*)0x7fff001fee02 = t615;
    *(uint8_t*)0x7fff001fee01 = t616;
    *(uint64_t*)0x7fff001fee00 = v3165;

    // 0x1815d113d: cmp edx, esi
    *(bytes<0>*)<sym> = t617;

    // 0x1815d113f: mov ecx, edi
    *(bytes<0>*)<sym> = t618;

    // 0x1815d1141: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t619;
    *(uint8_t*)0x7fff001fedfe = t620;
    *(uint8_t*)0x7fff001fedfd = t621;
    *(uint8_t*)0x7fff001fedfc = t622;
    *(uint8_t*)0x7fff001fedfb = t623;
    *(uint8_t*)0x7fff001fedfa = t624;
    *(uint8_t*)0x7fff001fedf9 = t625;
    *(uint64_t*)0x7fff001fedf8 = v3657;

    // 0x1815d1149: movzx ecx, cx
    *(bytes<0>*)<sym> = t626;
    *(bytes<0>*)<sym> = t627;

    // 0x1815d116c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x9ad7fe63f4b56f2d;

    // 0x1815d1172: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v3738;

    // 0x1815d1185: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x9ad7fe63f4b56f2e;

    // 0x1815d118b: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3768;

    // 0x1815d11a6: lea eax, [rbx + rcx]
    *(bytes<0>*)<sym> = t628;

    // 0x1815d11a9: and eax, r11d
    *(bytes<0>*)<sym> = t629;

    // 0x1815d11ae: cmp eax, ecx
    *(bytes<0>*)<sym> = t630;

    // 0x1815d11b3: lea ecx, [rdx + r9]
    *(bytes<0>*)<sym> = t631;

    // 0x1815d11c3: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t632;

    // 0x1815d11cd: and esi, edx
    *(bytes<0>*)<sym> = t633;

    // 0x1815d11cf: add esi, edi
    *(bytes<0>*)<sym> = t634;

    // 0x1815d11f3: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1815d120b: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1815d1210: cmp edx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d1227: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v2828;

    // 0x1815d1231: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d1240: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v4023;

    // 0x1815d125a: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3781;

    // 0x1815d126c: cmp r9d, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d1284: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d12bf: lea eax, [r14 + 0x3ffffd0]
    *(bytes<0>*)<sym> = t635;

    // 0x1815d12c6: and eax, r11d
    *(bytes<0>*)<sym> = t636;

    // 0x1815d12cb: cmp dword ptr [rbp - 0x20], eax
    *(bytes<0>*)<sym> = t637;

    // 0x1815d12da: add edx, r11d
    *(bytes<0>*)<sym> = t638;

    // 0x1815d12dd: add edx, ecx
    *(bytes<0>*)<sym> = t639;

    // 0x1815d12e8: and edi, r11d
    *(bytes<0>*)<sym> = t640;

    // 0x1815d12eb: cmp dword ptr [rbp - 0x28], edi
    *(bytes<0>*)<sym> = t641;

    // 0x1815d12f3: movzx ecx, cl
    *(bytes<0>*)<sym> = t642;
    *(bytes<0>*)<sym> = t643;

    // 0x1815d12fa: add ecx, edx
    *(bytes<0>*)<sym> = t644;

    // 0x1815d12fc: dec ecx
    *(bytes<0>*)<sym> = t645;

    // 0x1815d134e: mov edx, r8d
    *(bytes<0>*)<sym> = t646;

    // 0x1815d1351: and edx, r11d
    *(bytes<0>*)<sym> = t647;

    // 0x1815d1354: lea ecx, [r8 + 1]
    *(bytes<0>*)<sym> = t648;

    // 0x1815d1358: and ecx, r11d
    *(bytes<0>*)<sym> = t649;

    // 0x1815d1362: mov edi, esi
    *(bytes<0>*)<sym> = t650;

    // 0x1815d1364: and edi, r11d
    *(bytes<0>*)<sym> = t651;

    // 0x1815d1367: cmp ecx, edx
    *(bytes<0>*)<sym> = t652;

    // 0x1815d1369: adc esi, 0
    *(bytes<0>*)<sym> = t653;

    // 0x1815d1375: and edx, r11d
    *(bytes<0>*)<sym> = t654;

    // 0x1815d137c: cmp edx, edi
    *(bytes<0>*)<sym> = t655;

    // 0x1815d1383: movdqu xmmword ptr [rbx + r9], xmm1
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

    // 0x1815d1389: movzx edx, r8w
    *(bytes<0>*)<sym> = t656;
    *(bytes<0>*)<sym> = t657;

    // 0x1815d13a1: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t658;
    *(uint8_t*)0x7fff001fed36 = t659;
    *(uint8_t*)0x7fff001fed35 = t660;
    *(uint8_t*)0x7fff001fed34 = t661;
    *(uint8_t*)0x7fff001fed33 = t662;
    *(uint8_t*)0x7fff001fed32 = t663;
    *(uint8_t*)0x7fff001fed31 = t664;
    *(uint64_t*)0x7fff001fed30 = v4626;

    // 0x1815d13d6: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0xffffffffffffffd7 = 0x0;
    *(uint8_t*)0xffffffffffffffd6 = 0x0;
    *(uint8_t*)0xffffffffffffffd5 = 0x0;
    *(uint8_t*)0xffffffffffffffd4 = 0x0;
    *(uint8_t*)0xffffffffffffffd3 = 0x0;
    *(uint8_t*)0xffffffffffffffd2 = 0x0;
    *(uint8_t*)0xffffffffffffffd1 = 0x0;
    *(uint64_t*)0xffffffffffffffd0 = v4676;

    // 0x1815d13e4: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v2893;

    // 0x1815d1459: mov qword ptr [rsi + r13], rdi
    *(uint8_t*)0x7 = t665;
    *(uint8_t*)0x6 = t666;
    *(uint8_t*)0x5 = t667;
    *(uint8_t*)0x4 = t668;
    *(uint8_t*)0x3 = t669;
    *(uint8_t*)0x2 = t670;
    *(uint8_t*)0x1 = t671;
    *(uint64_t*)0x0 = v4760;

    // 0x1815d146e: cmp rsi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d1488: cmp esi, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x8;

    // 0x1815d149c: cmp edi, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d14d2: mov qword ptr [rdi + r8], rax
    *(uint64_t*)0x8 = v4834;

    // 0x1815d14d6: mov qword ptr [rdx + rcx], r13
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v4818;

    // 0x1815d14ed: lea esi, [r9 + rcx]
    *(bytes<0>*)<sym> = t672;

    // 0x1815d14f1: and esi, r11d
    *(bytes<0>*)<sym> = t673;

    // 0x1815d14f6: cmp esi, ecx
    *(bytes<0>*)<sym> = t674;

    // 0x1815d14ff: lea ecx, [rdx + r8]
    *(bytes<0>*)<sym> = t675;

    // 0x1815d150f: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t676;

    // 0x1815d1519: and edi, edx
    *(bytes<0>*)<sym> = t677;

    // 0x1815d151f: add edi, r10d
    *(bytes<0>*)<sym> = t678;

    // 0x1815d153d: lea edx, [r9 + 0x248]
    *(bytes<0>*)<sym> = t679;

    // 0x1815d1544: and edx, r11d
    *(bytes<0>*)<sym> = t680;

    // 0x1815d1547: cmp edx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t681;

    // 0x1815d154d: adc ecx, 0
    *(bytes<0>*)<sym> = t682;

    // 0x1815d1550: and r11d, ecx
    *(bytes<0>*)<sym> = t683;

    // 0x1815d155a: cmp r11d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t684;

    // 0x1815d1568: movzx ecx, cx
    *(bytes<0>*)<sym> = t685;
    *(bytes<0>*)<sym> = t686;

    // 0x1815d1572: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t687;
    *(uint8_t*)0x7fff001fee26 = t688;
    *(uint8_t*)0x7fff001fee25 = t689;
    *(uint8_t*)0x7fff001fee24 = t690;
    *(uint8_t*)0x7fff001fee23 = t691;
    *(uint8_t*)0x7fff001fee22 = t692;
    *(uint8_t*)0x7fff001fee21 = t693;
    *(uint64_t*)0x7fff001fee20 = v5271;

    // 0x1815d1580: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t694;
    *(uint8_t*)0x7fff001fee1e = t695;
    *(uint8_t*)0x7fff001fee1d = t696;
    *(uint8_t*)0x7fff001fee1c = t697;
    *(uint8_t*)0x7fff001fee1b = t698;
    *(uint8_t*)0x7fff001fee1a = t699;
    *(uint8_t*)0x7fff001fee19 = t700;
    *(uint64_t*)0x7fff001fee18 = v5299;

    // 0x1815d166a: mov qword ptr [r12 + rax], r13
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v4818;

    // 0x1815d16a8: cmp r10, rax
    *(bytes<0>*)<sym> = 0x505df79c79603f80;

    // 0x1815d16bd: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5666;

    // 0x1815d1731: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5800;

    // 0x1815d1758: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xce18ffbaf3b368b2;

    // 0x1815d175f: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v5863;

    // 0x1815d176d: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v5876;

    // 0x1815d1781: mov qword ptr [rbp - 0xf8], r11
    *(uint64_t*)0x7fff001fed38 = v5690;

    // 0x1815d17b9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xdc0cf48d16fc98b;

    // 0x1815d17c0: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v5979;

    // 0x1815d1812: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x746b5b39fd51fddf;

    // 0x1815d1819: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v6094;

    // 0x1815d1827: mov dword ptr [rbp - 0x8c], esi
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x1815d185c: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v6169;

    // 0x1815d187f: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6217;

    // 0x1815d18fe: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6372;

    // 0x1815d1917: cmp r8, rcx
    *(bytes<0>*)<sym> = t701;

    // 0x1815d191e: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = t702;
    *(uint8_t*)0x7fff001fee2e = t702;

    // 0x1815d195b: cmp r10, rcx
    *(bytes<0>*)<sym> = t703;

    // 0x1815d1962: mov byte ptr [rbp - 3], r13b
    *(uint8_t*)0x7fff001fee2d = t704;
    *(uint8_t*)0x7fff001fee2d = t704;

    // 0x1815d199f: cmp r10, rcx
    *(bytes<0>*)<sym> = t705;

    // 0x1815d19a5: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = t706;
    *(uint8_t*)0x7fff001fee2f = t706;

    // 0x1815d19d7: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t707;
    *(uint8_t*)0x7fff001fedde = t708;
    *(uint8_t*)0x7fff001feddd = t709;
    *(uint8_t*)0x7fff001feddc = t710;
    *(uint8_t*)0x7fff001feddb = t711;
    *(uint8_t*)0x7fff001fedda = t712;
    *(uint8_t*)0x7fff001fedd9 = t713;
    *(uint64_t*)0x7fff001fedd8 = v6615;

    // 0x1815d19f1: mov ecx, r13d
    *(bytes<0>*)<sym> = t714;

    // 0x1815d19f9: movzx eax, cl
    *(bytes<0>*)<sym> = t715;
    *(bytes<0>*)<sym> = t716;

    // 0x1815d19ff: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6682;

    // 0x1815d1a1a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x57a3f8a0a0f1740a;

    // 0x1815d1ace: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6723;

    // 0x1815d1aed: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6954;

    // 0x1815d1b3e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdad78947badb498c;

    // 0x1815d1b77: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v7110;

    // 0x1815d1b88: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v7134;

    // 0x1815d1bc0: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v7198;

    // 0x1815d1bd4: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v7246;

    // 0x1815d1bf6: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7289;

    // 0x1815d1c40: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v7364;

    // 0x1815d1c5a: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v7388;

    // 0x1815d1cc2: mov esi, eax
    *(bytes<0>*)<sym> = t717;

    // 0x1815d1cd4: movzx r15d, sil
    *(bytes<0>*)<sym> = t718;
    *(bytes<0>*)<sym> = t719;

    // 0x1815d1cde: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7539;

    // 0x1815d1d0e: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fee40 = v7615;

    // 0x1815d1d12: mov qword ptr [r12 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t720;
    *(uint8_t*)0x7fff001fee7e = t721;
    *(uint8_t*)0x7fff001fee7d = t722;
    *(uint8_t*)0x7fff001fee7c = t723;
    *(uint8_t*)0x7fff001fee7b = t724;
    *(uint8_t*)0x7fff001fee7a = t725;
    *(uint8_t*)0x7fff001fee79 = t726;
    *(uint64_t*)0x7fff001fee78 = v7404;

    // 0x1815d1d17: mov qword ptr [r12 + 0x70], rdx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v7607;

    // 0x1815d1d1c: mov qword ptr [r12 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v7599;

    // 0x1815d1d39: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t727;
    *(uint8_t*)0x7fff001feebe = t728;
    *(uint8_t*)0x7fff001feebd = t729;
    *(uint8_t*)0x7fff001feebc = t730;
    *(uint8_t*)0x7fff001feebb = t731;
    *(uint8_t*)0x7fff001feeba = t732;
    *(uint8_t*)0x7fff001feeb9 = t733;
    *(uint64_t*)0x7fff001feeb8 = v7677;

    // 0x1815d1d7f: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t734;
    *(uint8_t*)0x7fff001feec6 = t735;
    *(uint8_t*)0x7fff001feec5 = t736;
    *(uint8_t*)0x7fff001feec4 = t737;
    *(uint8_t*)0x7fff001feec3 = t738;
    *(uint8_t*)0x7fff001feec2 = t739;
    *(uint8_t*)0x7fff001feec1 = t740;
    *(uint64_t*)0x7fff001feec0 = v7739;

    // 0x1815d1daa: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7770;

    // 0x1815d1dd5: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t741;
    *(uint8_t*)0x7fff001fef0e = t742;
    *(uint8_t*)0x7fff001fef0d = t743;
    *(uint8_t*)0x7fff001fef0c = t744;
    *(uint8_t*)0x7fff001fef0b = t745;
    *(uint8_t*)0x7fff001fef0a = t746;
    *(uint8_t*)0x7fff001fef09 = t747;
    *(uint64_t*)0x7fff001fef08 = v7801;

    // 0x1815d1e3c: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t748;
    *(uint8_t*)0x7fff001fef66 = t749;
    *(uint8_t*)0x7fff001fef65 = t750;
    *(uint8_t*)0x7fff001fef64 = t751;
    *(uint8_t*)0x7fff001fef63 = t752;
    *(uint8_t*)0x7fff001fef62 = t753;
    *(uint8_t*)0x7fff001fef61 = t754;
    *(uint64_t*)0x7fff001fef60 = v7906;

    // 0x1815d1eb1: mov qword ptr [r12 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v8036;

    // 0x1815d1eb9: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v8044;

    // 0x1815d1efb: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v8138;

    // 0x1815d1f3c: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v8204;

    // 0x1815d1f44: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v8212;

    // 0x1815d1f6f: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v8258;

    // 0x1815d2018: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8433;

    // 0x1815d2091: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8554;

    // 0x1815d2119: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8709;

    // 0x1815d215f: mov qword ptr [r12 + 0x1b8], rcx
    *(uint64_t*)0x7fff001feff8 = v8775;

    // 0x1809ecb9f: push rbp
    *(uint8_t*)0x7fff001fee37 = t755;
    *(uint8_t*)0x7fff001fee36 = t756;
    *(uint8_t*)0x7fff001fee35 = t757;
    *(uint8_t*)0x7fff001fee34 = t758;
    *(uint8_t*)0x7fff001fee33 = t759;
    *(uint8_t*)0x7fff001fee32 = t760;
    *(uint8_t*)0x7fff001fee31 = t761;
    *(uint64_t*)0x7fff001fee30 = v9022;

    // 0x1809ecbc9: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x139c2092ef85333;

    // 0x1809ecbcc: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1809ecbdc: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x139c2092ef85334;

    // 0x1809ecc06: cmp r11, rdx
    *(bytes<0>*)<sym> = t762;

    // 0x1809ecc09: mov esi, eax
    *(bytes<0>*)<sym> = t763;

    // 0x1809ecc0b: adc esi, 0
    *(bytes<0>*)<sym> = t764;

    // 0x1809ecc23: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t765;
    *(uint8_t*)0x7fff001fee1e = t766;
    *(uint8_t*)0x7fff001fee1d = t767;
    *(uint8_t*)0x7fff001fee1c = t768;
    *(uint8_t*)0x7fff001fee1b = t769;
    *(uint8_t*)0x7fff001fee1a = t770;
    *(uint8_t*)0x7fff001fee19 = t771;
    *(uint64_t*)0x7fff001fee18 = v9164;

    // 0x1809ecc33: cmp r14, rsi
    *(bytes<0>*)<sym> = t772;

    // 0x1809ecc36: mov esi, eax
    *(bytes<0>*)<sym> = t763;

    // 0x1809ecc38: adc esi, 0
    *(bytes<0>*)<sym> = t773;

    // 0x1809ecc49: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t774;
    *(uint8_t*)0x7fff001fee0e = t775;
    *(uint8_t*)0x7fff001fee0d = t776;
    *(uint8_t*)0x7fff001fee0c = t777;
    *(uint8_t*)0x7fff001fee0b = t778;
    *(uint8_t*)0x7fff001fee0a = t779;
    *(uint8_t*)0x7fff001fee09 = t780;
    *(uint64_t*)0x7fff001fee08 = v9233;

    // 0x1809ecc50: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9088;

    // 0x1809ecc5e: cmp r9, rdx
    *(bytes<0>*)<sym> = t781;

    // 0x1809ecc61: adc eax, 0
    *(bytes<0>*)<sym> = t782;

    // 0x1809ecd18: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t783;
    *(uint8_t*)0x7fff001fed36 = t784;
    *(uint8_t*)0x7fff001fed35 = t785;
    *(uint8_t*)0x7fff001fed34 = t786;
    *(uint8_t*)0x7fff001fed33 = t787;
    *(uint8_t*)0x7fff001fed32 = t788;
    *(uint8_t*)0x7fff001fed31 = t789;
    *(uint64_t*)0x7fff001fed30 = v9426;

    // 0x1809ecd52: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t790;
    *(uint8_t*)0x7fff001fee16 = t791;
    *(uint8_t*)0x7fff001fee15 = t792;
    *(uint8_t*)0x7fff001fee14 = t793;
    *(uint8_t*)0x7fff001fee13 = t794;
    *(uint8_t*)0x7fff001fee12 = t795;
    *(uint8_t*)0x7fff001fee11 = t796;
    *(uint64_t*)0x7fff001fee10 = v9569;

    // 0x1809ecd59: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t797;
    *(uint8_t*)0x7fff001fed1e = t798;
    *(uint8_t*)0x7fff001fed1d = t799;
    *(uint8_t*)0x7fff001fed1c = t800;
    *(uint8_t*)0x7fff001fed1b = t801;
    *(uint8_t*)0x7fff001fed1a = t802;
    *(uint8_t*)0x7fff001fed19 = t803;
    *(uint64_t*)0x7fff001fed18 = v9584;

    // 0x1809ecdaf: cmp r9, rcx
    *(bytes<0>*)<sym> = t804;

    // 0x1809ecdba: and ecx, esi
    *(bytes<0>*)<sym> = t805;

    // 0x1809ecdbc: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t806;
    *(uint8_t*)0x7fff001fed26 = t807;
    *(uint8_t*)0x7fff001fed25 = t808;
    *(uint8_t*)0x7fff001fed24 = t809;
    *(uint8_t*)0x7fff001fed23 = t810;
    *(uint8_t*)0x7fff001fed22 = t811;
    *(uint8_t*)0x7fff001fed21 = t812;
    *(uint64_t*)0x7fff001fed20 = v9701;

    // 0x1809ecdd3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x72db0db66cff62df;

    // 0x1809ecdd9: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9740;

    // 0x1809ecdec: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x72db0db66cff62e0;

    // 0x1809ecea8: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = 0xb8;

    // 0x1809eceb5: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9978;

    // 0x1809ecee0: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9778;

    // 0x1809ecf15: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa3282f4aac422f8d;

    // 0x1809ecf29: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10111;

    // 0x1809ecf5c: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x7;
    *(uint8_t*)0x7fff001fed46 = 0xb8;
    *(uint8_t*)0x7fff001fed45 = 0x6;
    *(uint8_t*)0x7fff001fed44 = 0x16;
    *(uint8_t*)0x7fff001fed43 = 0x3d;
    *(uint8_t*)0x7fff001fed42 = 0x1b;
    *(uint8_t*)0x7fff001fed41 = 0x1e;
    *(uint64_t*)0x7fff001fed40 = v10182;

    // 0x1809ecf87: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5d527755abc1fab7;

    // 0x1809ecf8a: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1809ecf98: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5d527755abc1fab8;

    // 0x1809ed039: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t813;
    *(uint8_t*)0x7fff001fed76 = t814;
    *(uint8_t*)0x7fff001fed75 = t815;
    *(uint8_t*)0x7fff001fed74 = t816;
    *(uint8_t*)0x7fff001fed73 = t817;
    *(uint8_t*)0x7fff001fed72 = t818;
    *(uint8_t*)0x7fff001fed71 = t819;
    *(uint64_t*)0x7fff001fed70 = v10419;

    // 0x1809ed057: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t820;
    *(uint8_t*)0x7fff001fed7e = t821;
    *(uint8_t*)0x7fff001fed7d = t822;
    *(uint8_t*)0x7fff001fed7c = t823;
    *(uint8_t*)0x7fff001fed7b = t824;
    *(uint8_t*)0x7fff001fed7a = t825;
    *(uint8_t*)0x7fff001fed79 = t826;
    *(uint64_t*)0x7fff001fed78 = v10459;

    // 0x1809ed061: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0xeb;
    *(uint8_t*)0x7fff001fedb6 = 0x98;
    *(uint8_t*)0x7fff001fedb5 = 0xfc;
    *(uint8_t*)0x7fff001fedb4 = 0x6a;
    *(uint8_t*)0x7fff001fedb3 = 0xe0;
    *(uint8_t*)0x7fff001fedb2 = 0x30;
    *(uint8_t*)0x7fff001fedb1 = 0xe9;
    *(uint64_t*)0x7fff001fedb0 = v9976;

    // 0x1809ed077: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10507;

    // 0x1809ed0cd: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t827;
    *(uint8_t*)0x7fff001fed8e = t828;
    *(uint8_t*)0x7fff001fed8d = t829;
    *(uint8_t*)0x7fff001fed8c = t830;
    *(uint8_t*)0x7fff001fed8b = t831;
    *(uint8_t*)0x7fff001fed8a = t832;
    *(uint8_t*)0x7fff001fed89 = t833;
    *(uint64_t*)0x7fff001fed88 = v10609;

    // 0x1809ed0fc: movzx ecx, sil
    *(bytes<0>*)<sym> = t834;
    *(bytes<0>*)<sym> = t835;

    // 0x1809ed100: and r8d, ecx
    *(bytes<0>*)<sym> = t836;

    // 0x1809ed106: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t837;
    *(uint8_t*)0x7fff001fed6e = t838;
    *(uint8_t*)0x7fff001fed6d = t839;
    *(uint8_t*)0x7fff001fed6c = t840;
    *(uint8_t*)0x7fff001fed6b = t841;
    *(uint8_t*)0x7fff001fed6a = t842;
    *(uint8_t*)0x7fff001fed69 = t843;
    *(uint64_t*)0x7fff001fed68 = v10674;

    // 0x1809ed144: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t844;
    *(uint8_t*)0x7fff001fed5e = t845;
    *(uint8_t*)0x7fff001fed5d = t846;
    *(uint8_t*)0x7fff001fed5c = t847;
    *(uint8_t*)0x7fff001fed5b = t848;
    *(uint8_t*)0x7fff001fed5a = t849;
    *(uint8_t*)0x7fff001fed59 = t850;
    *(uint64_t*)0x7fff001fed58 = v10747;

    // 0x1809ed17e: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t851;
    *(uint8_t*)0x7fff001fedce = t852;
    *(uint8_t*)0x7fff001fedcd = t853;
    *(uint8_t*)0x7fff001fedcc = t854;
    *(uint8_t*)0x7fff001fedcb = t855;
    *(uint8_t*)0x7fff001fedca = t856;
    *(uint8_t*)0x7fff001fedc9 = t857;
    *(uint64_t*)0x7fff001fedc8 = v10258;

    // 0x1809ed185: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t858;
    *(uint8_t*)0x7fff001fee26 = t859;
    *(uint8_t*)0x7fff001fee25 = t860;
    *(uint8_t*)0x7fff001fee24 = t861;
    *(uint8_t*)0x7fff001fee23 = t862;
    *(uint8_t*)0x7fff001fee22 = t863;
    *(uint8_t*)0x7fff001fee21 = t864;
    *(uint64_t*)0x7fff001fee20 = v10520;

    // 0x1809ed1be: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10910;

    // 0x1809ed1d3: cmp r8, rax
    *(bytes<0>*)<sym> = t865;

    // 0x1809ed1da: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = t866;
    *(uint8_t*)0x7fff001fee2f = t866;

    // 0x1809ed21a: cmp r14, rax
    *(bytes<0>*)<sym> = t867;

    // 0x1809ed263: cmp r14, rcx
    *(bytes<0>*)<sym> = t868;

    // 0x1809ed26a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x71;
    *(uint8_t*)0x7fff001fedfe = 0x1b;
    *(uint8_t*)0x7fff001fedfd = 0x4e;
    *(uint8_t*)0x7fff001fedfc = 0xc;
    *(uint8_t*)0x7fff001fedfb = 0xb7;
    *(uint8_t*)0x7fff001fedfa = 0xdc;
    *(uint8_t*)0x7fff001fedf9 = 0xde;
    *(uint64_t*)0x7fff001fedf8 = v11116;

    // 0x1809ed278: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11131;

    // 0x1809ed281: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11144;

    // 0x1809ed28a: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v11157;

    // 0x1809ed299: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t869;
    *(uint8_t*)0x7fff001fedbe = t870;
    *(uint8_t*)0x7fff001fedbd = t871;
    *(uint8_t*)0x7fff001fedbc = t872;
    *(uint8_t*)0x7fff001fedbb = t873;
    *(uint8_t*)0x7fff001fedba = t874;
    *(uint8_t*)0x7fff001fedb9 = t875;
    *(uint64_t*)0x7fff001fedb8 = v11170;

    // 0x1809ed2a5: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t876;
    *(uint8_t*)0x7fff001fedae = t877;
    *(uint8_t*)0x7fff001fedad = t878;
    *(uint8_t*)0x7fff001fedac = t879;
    *(uint8_t*)0x7fff001fedab = t880;
    *(uint8_t*)0x7fff001fedaa = t881;
    *(uint8_t*)0x7fff001feda9 = t882;
    *(uint64_t*)0x7fff001feda8 = v11183;

    // 0x1809ed2b4: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11196;

    // 0x1809ed2c3: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11209;

    // 0x1809ed2d2: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x54;
    *(uint8_t*)0x7fff001fede6 = 0xb1;
    *(uint8_t*)0x7fff001fede5 = 0x22;
    *(uint8_t*)0x7fff001fede4 = 0xcb;
    *(uint8_t*)0x7fff001fede3 = 0xda;
    *(uint8_t*)0x7fff001fede2 = 0x1e;
    *(uint8_t*)0x7fff001fede1 = 0xd1;
    *(uint64_t*)0x7fff001fede0 = v11222;

    // 0x1809ed2db: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11235;

    // 0x1809ed2ea: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11248;

    // 0x1809ed300: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11265;

    // 0x1809ed331: mov qword ptr [r8 + rcx], rax
    *(uint8_t*)0x1ff = 0x0;
    *(uint8_t*)0x1fe = 0x0;
    *(uint8_t*)0x1fd = 0x0;
    *(uint8_t*)0x1fc = 0x0;
    *(uint8_t*)0x1fb = 0x0;
    *(uint8_t*)0x1fa = 0x0;
    *(uint8_t*)0x1f9 = 0x0;
    *(uint64_t*)0x1f8 = v11265;

    // 0x1809ed351: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t883;
    *(uint8_t*)0x7fff001fedc6 = t884;
    *(uint8_t*)0x7fff001fedc5 = t885;
    *(uint8_t*)0x7fff001fedc4 = t886;
    *(uint8_t*)0x7fff001fedc3 = t887;
    *(uint8_t*)0x7fff001fedc2 = t888;
    *(uint8_t*)0x7fff001fedc1 = t889;
    *(uint64_t*)0x7fff001fedc0 = v11350;

    // 0x1809ed384: movzx eax, sil
    *(bytes<0>*)<sym> = t890;
    *(bytes<0>*)<sym> = t891;

    // 0x1809ed388: and eax, r13d
    *(bytes<0>*)<sym> = t892;

    // 0x1809ed392: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t893;
    *(uint8_t*)0x7fff001fee26 = t894;
    *(uint8_t*)0x7fff001fee25 = t895;
    *(uint8_t*)0x7fff001fee24 = t896;
    *(uint8_t*)0x7fff001fee23 = t897;
    *(uint8_t*)0x7fff001fee22 = t898;
    *(uint8_t*)0x7fff001fee21 = t899;
    *(uint64_t*)0x7fff001fee20 = v11441;

    // 0x1809ed399: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t900;
    *(uint8_t*)0x7fff001fee0e = t901;
    *(uint8_t*)0x7fff001fee0d = t902;
    *(uint8_t*)0x7fff001fee0c = t903;
    *(uint8_t*)0x7fff001fee0b = t904;
    *(uint8_t*)0x7fff001fee0a = t905;
    *(uint8_t*)0x7fff001fee09 = t906;
    *(uint64_t*)0x7fff001fee08 = v11465;

    // 0x1809ed3a9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11496;

    // 0x1809ed3e2: movzx ecx, r13b
    *(bytes<0>*)<sym> = t907;
    *(bytes<0>*)<sym> = t908;

    // 0x1809ed3e6: and r11d, ecx
    *(bytes<0>*)<sym> = t909;

    // 0x1809ed3f2: or r11d, ecx
    *(bytes<0>*)<sym> = t910;

    // 0x1809ed416: movzx ecx, cl
    *(bytes<0>*)<sym> = t911;
    *(bytes<0>*)<sym> = t912;

    // 0x1809ed432: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t900;
    *(uint8_t*)0x7fff001fee46 = t901;
    *(uint8_t*)0x7fff001fee45 = t902;
    *(uint8_t*)0x7fff001fee44 = t903;
    *(uint8_t*)0x7fff001fee43 = t904;
    *(uint8_t*)0x7fff001fee42 = t905;
    *(uint8_t*)0x7fff001fee41 = t906;
    *(uint64_t*)0x7fff001fee40 = v11465;

    // 0x1809ed436: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t913;
    *(uint8_t*)0x7fff001fee4e = t914;
    *(uint8_t*)0x7fff001fee4d = t915;
    *(uint8_t*)0x7fff001fee4c = t916;
    *(uint8_t*)0x7fff001fee4b = t917;
    *(uint8_t*)0x7fff001fee4a = t918;
    *(uint8_t*)0x7fff001fee49 = t919;
    *(uint64_t*)0x7fff001fee48 = v11543;

    // 0x1809ed43b: mov qword ptr [r12 + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = t920;
    *(uint8_t*)0x7fff001fee5e = t921;
    *(uint8_t*)0x7fff001fee5d = t922;
    *(uint8_t*)0x7fff001fee5c = t923;
    *(uint8_t*)0x7fff001fee5b = t924;
    *(uint8_t*)0x7fff001fee5a = t925;
    *(uint8_t*)0x7fff001fee59 = t926;
    *(uint64_t*)0x7fff001fee58 = v11694;

    // 0x1809ed440: mov qword ptr [r12 + 0x20], rdx
    *(uint8_t*)0x7fff001fee67 = t927;
    *(uint8_t*)0x7fff001fee66 = t928;
    *(uint8_t*)0x7fff001fee65 = t929;
    *(uint8_t*)0x7fff001fee64 = t930;
    *(uint8_t*)0x7fff001fee63 = t931;
    *(uint8_t*)0x7fff001fee62 = t932;
    *(uint8_t*)0x7fff001fee61 = t933;
    *(uint64_t*)0x7fff001fee60 = v11702;

    // 0x1809ed473: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t934;
    *(uint8_t*)0x7fff001feebe = t935;
    *(uint8_t*)0x7fff001feebd = t936;
    *(uint8_t*)0x7fff001feebc = t937;
    *(uint8_t*)0x7fff001feebb = t938;
    *(uint8_t*)0x7fff001feeba = t939;
    *(uint8_t*)0x7fff001feeb9 = t940;
    *(uint64_t*)0x7fff001feeb8 = v11796;

    // 0x1809ed4ad: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t941;
    *(uint8_t*)0x7fff001feec6 = t942;
    *(uint8_t*)0x7fff001feec5 = t943;
    *(uint8_t*)0x7fff001feec4 = t944;
    *(uint8_t*)0x7fff001feec3 = t945;
    *(uint8_t*)0x7fff001feec2 = t946;
    *(uint8_t*)0x7fff001feec1 = t947;
    *(uint64_t*)0x7fff001feec0 = v11858;

    // 0x1809ed4d1: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t948;
    *(uint8_t*)0x7fff001fef36 = t949;
    *(uint8_t*)0x7fff001fef35 = t950;
    *(uint8_t*)0x7fff001fef34 = t951;
    *(uint8_t*)0x7fff001fef33 = t952;
    *(uint8_t*)0x7fff001fef32 = t953;
    *(uint8_t*)0x7fff001fef31 = t954;
    *(uint64_t*)0x7fff001fef30 = v11889;

    // 0x1809ed529: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11924;

    // 0x1809ed55e: mov qword ptr [r12 + 0x180], rcx
    *(uint8_t*)0x7fff001fefc7 = t955;
    *(uint8_t*)0x7fff001fefc6 = t956;
    *(uint8_t*)0x7fff001fefc5 = t957;
    *(uint8_t*)0x7fff001fefc4 = t958;
    *(uint8_t*)0x7fff001fefc3 = t959;
    *(uint8_t*)0x7fff001fefc2 = t960;
    *(uint8_t*)0x7fff001fefc1 = t961;
    *(uint64_t*)0x7fff001fefc0 = v12028;

    // 0x1809ed566: mov qword ptr [r12 + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = t962;
    *(uint8_t*)0x7fff001fefce = t963;
    *(uint8_t*)0x7fff001fefcd = t964;
    *(uint8_t*)0x7fff001fefcc = t965;
    *(uint8_t*)0x7fff001fefcb = t966;
    *(uint8_t*)0x7fff001fefca = t967;
    *(uint8_t*)0x7fff001fefc9 = t968;
    *(uint64_t*)0x7fff001fefc8 = v12038;

    // 0x1809ed5eb: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t969;
    *(uint8_t*)0x7fff001fefde = t970;
    *(uint8_t*)0x7fff001fefdd = t971;
    *(uint8_t*)0x7fff001fefdc = t972;
    *(uint8_t*)0x7fff001fefdb = t973;
    *(uint8_t*)0x7fff001fefda = t974;
    *(uint8_t*)0x7fff001fefd9 = t975;
    *(uint64_t*)0x7fff001fefd8 = v12185;

    // 0x1809ed637: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t976;
    *(uint8_t*)0x7fff001fefe6 = t977;
    *(uint8_t*)0x7fff001fefe5 = t978;
    *(uint8_t*)0x7fff001fefe4 = t979;
    *(uint8_t*)0x7fff001fefe3 = t980;
    *(uint8_t*)0x7fff001fefe2 = t981;
    *(uint8_t*)0x7fff001fefe1 = t982;
    *(uint64_t*)0x7fff001fefe0 = v12256;

    // 0x1809ed68e: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t983;
    *(uint8_t*)0x7fff001fefee = t984;
    *(uint8_t*)0x7fff001fefed = t985;
    *(uint8_t*)0x7fff001fefec = t986;
    *(uint8_t*)0x7fff001fefeb = t987;
    *(uint8_t*)0x7fff001fefea = t988;
    *(uint8_t*)0x7fff001fefe9 = t989;
    *(uint64_t*)0x7fff001fefe8 = v12377;

    // 0x1809ed710: mov qword ptr [r12 + 0x1b8], rax
    *(uint8_t*)0x7fff001fefff = t990;
    *(uint8_t*)0x7fff001feffe = t991;
    *(uint8_t*)0x7fff001feffd = t992;
    *(uint8_t*)0x7fff001feffc = t993;
    *(uint8_t*)0x7fff001feffb = t994;
    *(uint8_t*)0x7fff001feffa = t995;
    *(uint8_t*)0x7fff001feff9 = t996;
    *(uint64_t*)0x7fff001feff8 = v12509;

    // 0x1803daad0: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xaa;
    *(uint64_t*)0x7fff001fee38 = 0x1803daad5;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    *(bytes<0>*)<sym> = t997;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t998;

    // 0x1803daadd: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xaa;
    *(uint64_t*)0x7fff001feff8 = 0x1803daae2;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t999;
    *(uint8_t*)0x7fff001feff6 = t1000;
    *(uint8_t*)0x7fff001feff5 = t1001;
    *(uint8_t*)0x7fff001feff4 = t1002;
    *(uint8_t*)0x7fff001feff3 = t1003;
    *(uint8_t*)0x7fff001feff2 = t1004;
    *(uint8_t*)0x7fff001feff1 = t1005;
    *(uint64_t*)0x7fff001feff0 = v12779;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t1006;
    *(uint8_t*)0x7fff001fefee = t1007;
    *(uint8_t*)0x7fff001fefed = t1008;
    *(uint8_t*)0x7fff001fefec = t1009;
    *(uint8_t*)0x7fff001fefeb = t1010;
    *(uint8_t*)0x7fff001fefea = t1011;
    *(uint8_t*)0x7fff001fefe9 = t1012;
    *(uint64_t*)0x7fff001fefe8 = v12783;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v12793;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t1013;
    *(uint8_t*)0x7fff001fefde = t1014;
    *(uint8_t*)0x7fff001fefdd = t1015;
    *(uint8_t*)0x7fff001fefdc = t1016;
    *(uint8_t*)0x7fff001fefdb = t1017;
    *(uint8_t*)0x7fff001fefda = t1018;
    *(uint8_t*)0x7fff001fefd9 = t1019;
    *(uint64_t*)0x7fff001fefd8 = v12799;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t1020;
    *(uint8_t*)0x7fff001fefd6 = t1021;
    *(uint8_t*)0x7fff001fefd5 = t1022;
    *(uint8_t*)0x7fff001fefd4 = t1023;
    *(uint8_t*)0x7fff001fefd3 = t1024;
    *(uint8_t*)0x7fff001fefd2 = t1025;
    *(uint8_t*)0x7fff001fefd1 = t1026;
    *(uint64_t*)0x7fff001fefd0 = v12756;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t1027;
    *(uint8_t*)0x7fff001fefce = t1028;
    *(uint8_t*)0x7fff001fefcd = t1029;
    *(uint8_t*)0x7fff001fefcc = t1030;
    *(uint8_t*)0x7fff001fefcb = t1031;
    *(uint8_t*)0x7fff001fefca = t1032;
    *(uint8_t*)0x7fff001fefc9 = t1033;
    *(uint64_t*)0x7fff001fefc8 = v12791;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;
```
