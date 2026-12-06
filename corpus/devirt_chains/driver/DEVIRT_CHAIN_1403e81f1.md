# Devirtualized pseudocode — chain driver_1403e81f1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e81f1` |
| seed | `0x331eb22a415c6b34` |
| insns_emulated | `3962` |
| expected_insns | `1413` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x136e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1325 |
| raw mem_writes | 6495 |
| stmts after lifting | 2926 |
| constant-only writes before fold | 1363 |
| constant-only writes after fold  | 1363 |
| byte-stores coalesced | 151 |
| stmts killed by DCE | 771 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.68 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1370
```

## CSE common sub-expressions

```
    t1 = (v2964 * v2962)
    t2 = (v2966 + v2403)
    t3 = (v3267 - v2880)
    t4 = (v3420 - v3397)
    t5 = (v3373 * v3119)
    t6 = (v3443 & v3294)
    t7 = (v3439 >> 0x22)
    t8 = zext<?>(v3474)
    t9 = (v3475 << 0x22)
   t10 = (v3483 | v3445)
   t11 = (v3499 ^ v3497)
   t12 = (v3501 * v3497)
   t13 = (v3512 >> 0x3c)
   t14 = (v3521 >> 0x20)
   t15 = (v3523 >> (zext<64>(extract<7:0>(v3514)) & 0x3f))
   t16 = (v3530 ^ v3508)
   t17 = (v3546 ^ v3544)
   t18 = (v3550 * v3544)
   t19 = (v3561 >> 0x3c)
   t20 = (v3570 >> 0x20)
   t21 = (v3572 >> (zext<64>(extract<7:0>(v3563)) & 0x3f))
   t22 = (v3537 * v3497)
   t23 = (v3579 ^ v3557)
   t24 = (v3590 * v3544)
   t25 = (v3586 ^ v3597)
   t26 = concat(0x0, ((v3623 == 1) ? 0x1 : 0x0))
   t27 = (v3629 ^ v3627)
   t28 = (v3644 * v3627)
   t29 = (v3655 >> 0x3c)
   t30 = (v3664 >> 0x20)
   t31 = (v3666 >> (zext<64>(extract<7:0>(v3657)) & 0x3f))
   t32 = (v3673 ^ v3651)
   t33 = (v3680 * v3627)
   t34 = (v3687 ^ v3597)
   t35 = concat(0x0, ((v3726 == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v3730)
   t37 = (v3735 ^ v3733)
   t38 = (v3737 * v3733)
   t39 = (v3748 >> 0x3c)
   t40 = (v3757 >> 0x20)
   t41 = (v3759 >> (zext<64>(extract<7:0>(v3750)) & 0x3f))
   t42 = zext<?>(v3773)
   t43 = (v3766 ^ v3744)
   t44 = (v3788 * v3733)
   t45 = (v3795 ^ v3691)
   t46 = concat(0x0, ((v3814 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3833)
   t48 = (v3841 * v3422)
   t49 = (v3845 + v3849)
   t50 = (v3422 + v3900)
   t51 = (v3919 * v3843)
   t52 = (v3927 + v3849)
   t53 = (v3985 - v3987)
   t54 = (v3989 * v3843)
   t55 = (v4032 + v3997)
   t56 = (v4115 & v4100)
   t57 = (v4113 >> 0x1d)
   t58 = (v4124 & v4100)
   t59 = zext<?>(v4278)
   t60 = (v4318 >> 0x18)
   t61 = (v4347 * v4001)
   t62 = (v4355 + v3401)
   t63 = zext<?>(v4384)
   t64 = zext<?>(v4387)
   t65 = zext<?>(v4395)
   t66 = zext<?>(v4403)
   t67 = (v4411 >> 0x19)
   t68 = zext<?>(v4438)
   t69 = zext<?>(v4441)
   t70 = concat(0x0, (((~(v4458) & ~(v4462)) == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v4490)
   t72 = zext<?>(v4501)
   t73 = zext<?>(v4525)
   t74 = (v4517 << 0x19)
   t75 = (v4404 | v4533)
   t76 = (v4261 >> 0x32)
   t77 = concat(0x0, (((~(v4574) & ~(v4578)) == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v4582)
   t79 = concat(0x0, ((v4603 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v4607)
   t81 = zext<?>(v4615)
   t82 = (v4627 >> 0x3a)
   t83 = (v4768 >> 0x31)
   t84 = zext<?>(v4864)
   t85 = zext<?>(v4881)
   t86 = (v4898 & v4540)
   t87 = (v4890 << 0x32)
   t88 = (v4900 | v4907)
   t89 = (v4979 - v4914)
   t90 = (v5016 * v5014)
   t91 = (v5018 + v5022)
   t92 = (v5136 * v5014)
   t93 = (v5148 + v5022)
   t94 = (v5118 * v5014)
   t95 = (v5172 + v5164)
   t96 = (v5226 ^ v5222)
   t97 = (v5228 * v5222)
   t98 = (v5239 >> 0x3c)
   t99 = (v5248 >> 0x20)
  t100 = (v5250 >> (zext<64>(extract<7:0>(v5241)) & 0x3f))
  t101 = (v5257 ^ v5235)
  t102 = (v5273 ^ v5271)
  t103 = (v5275 * v5271)
  t104 = (v5286 >> 0x3c)
  t105 = (v5295 >> 0x20)
  t106 = (v5297 >> (zext<64>(extract<7:0>(v5288)) & 0x3f))
  t107 = (v5264 * v5222)
  t108 = (v5304 ^ v5282)
  t109 = (v5315 * v5271)
  t110 = (v5311 ^ v5322)
  t111 = (v5335 ^ v5333)
  t112 = (v5337 * v5333)
  t113 = (v5348 >> 0x3c)
  t114 = (v5357 >> 0x20)
  t115 = (v5359 >> (zext<64>(extract<7:0>(v5350)) & 0x3f))
  t116 = (v5373 + v5326)
  t117 = (v5366 ^ v5344)
  t118 = (v5383 * v5333)
  t119 = (v5390 ^ v5322)
  t120 = (v5401 ^ v5394)
  t121 = (v5412 ^ v5410)
  t122 = (v5414 * v5410)
  t123 = (v5425 >> 0x3c)
  t124 = (v5434 >> 0x20)
  t125 = (v5436 >> (zext<64>(extract<7:0>(v5427)) & 0x3f))
  t126 = (v5443 ^ v5421)
  t127 = (v5450 * v5410)
  t128 = (v5457 ^ v5322)
  t129 = (v5468 ^ v5461)
  t130 = (v5470 | v5403)
  t131 = concat(0x0, ((v5520 == 1) ? 0x1 : 0x0))
  t132 = (v5539 ^ v5537)
  t133 = (v5541 * v5537)
  t134 = (v5552 >> 0x3c)
  t135 = (v5561 >> 0x20)
  t136 = (v5563 >> (zext<64>(extract<7:0>(v5554)) & 0x3f))
  t137 = (v5570 ^ v5548)
  t138 = (v5592 * v5537)
  t139 = (v5599 ^ v5322)
  t140 = concat(0x0, ((v5625 == 1) ? 0x1 : 0x0))
  t141 = (v5633 ^ v5631)
  t142 = (v5635 * v5631)
  t143 = (v5646 >> 0x3c)
  t144 = (v5655 >> 0x20)
  t145 = (v5657 >> (zext<64>(extract<7:0>(v5648)) & 0x3f))
  t146 = zext<?>(v5671)
  t147 = (v5664 ^ v5642)
  t148 = (v5690 * v5631)
  t149 = (v5703 ^ v5701)
  t150 = (v5705 * v5701)
  t151 = (v5716 >> 0x3c)
  t152 = (v5725 >> 0x20)
  t153 = (v5727 >> (zext<64>(extract<7:0>(v5718)) & 0x3f))
  t154 = (v5734 ^ v5712)
  t155 = (v5741 * v5701)
  t156 = (v5748 ^ v5697)
  t157 = (v5759 ^ v5752)
  t158 = (v5783 ^ v5781)
  t159 = (v5785 * v5781)
  t160 = (v5796 >> 0x3c)
  t161 = (v5805 >> 0x20)
  t162 = (v5807 >> (zext<64>(extract<7:0>(v5798)) & 0x3f))
  t163 = (v5814 ^ v5792)
  t164 = (v5821 * v5781)
  t165 = (v5828 ^ v5697)
  t166 = (v5841 ^ v5839)
  t167 = (v5843 * v5839)
  t168 = (v5854 >> 0x3c)
  t169 = (v5863 >> 0x20)
  t170 = (v5865 >> (zext<64>(extract<7:0>(v5856)) & 0x3f))
  t171 = (v5879 ^ v5832)
  t172 = (v5872 ^ v5850)
  t173 = (v5901 * v5839)
  t174 = (v5908 ^ v5697)
  t175 = (v5919 ^ v5912)
  t176 = (v5375 * v5672)
  t177 = (v5956 - v5941)
  t178 = (v5983 | v5768)
  t179 = (v5985 | v5928)
  t180 = concat(0x0, ((v6004 == 1) ? 0x1 : 0x0))
  t181 = (v5224 ^ v6023)
  t182 = (v6025 * v6023)
  t183 = (v6036 >> 0x3c)
  t184 = (v6045 >> 0x20)
  t185 = (v6047 >> (zext<64>(extract<7:0>(v6038)) & 0x3f))
  t186 = (v6054 ^ v6032)
  t187 = (v6063 * v6023)
  t188 = (v6070 ^ v5697)
  t189 = (v6100 - v6092)
  t190 = (v6112 ^ v6110)
  t191 = (v6114 * v6110)
  t192 = (v6125 >> 0x3c)
  t193 = (v6134 >> 0x20)
  t194 = (v6136 >> (zext<64>(extract<7:0>(v6127)) & 0x3f))
  t195 = (v6150 + v6102)
  t196 = (v6143 ^ v6121)
  t197 = (v6162 * v6110)
  t198 = (v6175 ^ v6173)
  t199 = (v6177 * v6173)
  t200 = (v6188 >> 0x3c)
  t201 = (v6197 >> 0x20)
  t202 = (v6199 >> (zext<64>(extract<7:0>(v6190)) & 0x3f))
  t203 = (v6206 ^ v6184)
  t204 = (v6213 * v6173)
  t205 = (v6220 ^ v6169)
  t206 = (v6231 ^ v6224)
  t207 = (v6255 ^ v6253)
  t208 = (v6257 * v6253)
  t209 = (v6268 >> 0x3c)
  t210 = (v6277 >> 0x20)
  t211 = (v6279 >> (zext<64>(extract<7:0>(v6270)) & 0x3f))
  t212 = (v6286 ^ v6264)
  t213 = (v6293 * v6253)
  t214 = (v6300 ^ v6169)
  t215 = (v6311 ^ v6304)
  t216 = -(v6351)
  t217 = (v6365 | v6313)
  t218 = concat(extract<63:8>(v6240), ((v6372 == 1) ? 0x1 : 0x0))
  t219 = (v6378 ^ v6376)
  t220 = (v6380 * v6376)
  t221 = (v6391 >> 0x3c)
  t222 = (v6400 >> 0x20)
  t223 = (v6402 >> (zext<64>(extract<7:0>(v6393)) & 0x3f))
  t224 = (v6409 ^ v6387)
  t225 = (v6416 * v6376)
  t226 = concat(extract<63:8>(v6240), 0x0)
  t227 = (v6423 ^ v6169)
  t228 = (v6441 ^ v6434)
  t229 = concat(0x0, ((v6455 == 1) ? 0x1 : 0x0))
  t230 = (v6474 ^ v6472)
  t231 = (v6476 * v6472)
  t232 = (v6487 >> 0x3c)
  t233 = (v6496 >> 0x20)
  t234 = (v6498 >> (zext<64>(extract<7:0>(v6489)) & 0x3f))
  t235 = (v6505 ^ v6483)
  t236 = (v6532 * v6472)
  t237 = (v6539 ^ v6169)
  t238 = (v6582 + v6574)
  t239 = (v6584 + v6543)
  t240 = (v6606 ^ v6604)
  t241 = (v6608 * v6604)
  t242 = (v6619 >> 0x3c)
  t243 = (v6628 >> 0x20)
  t244 = (v6630 >> (zext<64>(extract<7:0>(v6621)) & 0x3f))
  t245 = (v6637 ^ v6615)
  t246 = (v6660 * v6604)
  t247 = (v6673 ^ v6671)
  t248 = (v6677 * v6671)
  t249 = (v6688 >> 0x3c)
  t250 = (v6697 >> 0x20)
  t251 = (v6699 >> (zext<64>(extract<7:0>(v6690)) & 0x3f))
  t252 = (v6706 ^ v6684)
  t253 = (v6713 * v6671)
  t254 = (v6735 + v6652)
  t255 = (v6667 ^ v6720)
  t256 = concat(0x0, ((v6784 == 1) ? 0x1 : 0x0))
  t257 = zext<?>(v6788)
  t258 = (v6675 ^ v6798)
  t259 = (v6802 * v6798)
  t260 = (v6813 >> 0x3c)
  t261 = (v6822 >> 0x20)
  t262 = (v6824 >> (zext<64>(extract<7:0>(v6815)) & 0x3f))
  t263 = (v6831 ^ v6809)
  t264 = (v6838 * v6798)
  t265 = (v6845 ^ v6720)
  t266 = concat(0x0, ((v6871 == 1) ? 0x1 : 0x0))
  t267 = zext<?>(v6875)
  t268 = (v6887 ^ v6885)
  t269 = (v6900 * v6885)
  t270 = (v6911 >> 0x3c)
  t271 = (v6920 >> 0x20)
  t272 = (v6922 >> (zext<64>(extract<7:0>(v6913)) & 0x3f))
  t273 = (v6929 ^ v6907)
  t274 = (v6936 * v6885)
  t275 = concat(extract<63:8>(v6947), (((v6784 == 1) ? 0x1 : 0x0) & ((v6871 == 1) ? 0x1 : 0x0)))
  t276 = concat(extract<63:8>(v6947), 0x0)
  t277 = (v6943 ^ v6720)
  t278 = concat(0x0, ((v6987 == 1) ? 0x1 : 0x0))
  t279 = (v6800 ^ v6998)
  t280 = (v7000 * v6998)
  t281 = (v7011 >> 0x3c)
  t282 = (v7020 >> 0x20)
  t283 = (v7022 >> (zext<64>(extract<7:0>(v7013)) & 0x3f))
  t284 = (v7029 ^ v7007)
  t285 = (v7036 * v6998)
  t286 = (v7043 ^ v6720)
  t287 = (v7054 + v7047)
  t288 = (v7078 + v7070)
  t289 = (v7090 ^ v7088)
  t290 = (v7092 * v7088)
  t291 = (v7103 >> 0x3c)
  t292 = (v7112 >> 0x20)
  t293 = (v7114 >> (zext<64>(extract<7:0>(v7105)) & 0x3f))
  t294 = (v7121 ^ v7099)
  t295 = (v7128 * v7088)
  t296 = (v7135 ^ v3597)
  t297 = (v7146 + v7139)
  t298 = (v7196 + v7188)
  t299 = (v6092 + v2989)
  t300 = (v7246 + v7238)
  t301 = (v7301 - v7303)
  t302 = (v7305 * v7342)
  t303 = (v7360 + v7303)
  t304 = (v7376 - v7364)
  t305 = (v7391 + v7383)
  t306 = (v7432 >> 0x20)
  t307 = (v7434 - v7405)
  t308 = zext<?>(v7808)
  t309 = zext<?>(v7811)
  t310 = zext<?>(v7821)
  t311 = (v7926 | v5761)
  t312 = (v7937 * v7939)
  t313 = (v7928 | v5881)
  t314 = concat(0x0, ((v7979 == 0) ? 0x1 : 0x0))
  t315 = concat(0x0, (((v7979 == 0) ? 0x1 : 0x0) | 0x1))
  t316 = concat(0x0, ((((v7979 == 0) ? 0x1 : 0x0) | 0x1) & 0x97))
  t317 = (v7997 | v6233)
  t318 = (v7999 | v6313)
  t319 = concat(0x0, ((v8011 == 0) ? 0x1 : 0x0))
  t320 = concat(0x0, (((v8011 == 0) ? 0x1 : 0x0) | 0x1))
  t321 = zext<?>(v8071)
  t322 = zext<?>(v8075)
  t323 = zext<?>(v8078)
  t324 = (v7939 * v8101)
  t325 = (v8114 * v8108)
  t326 = (v8121 + v7941)
  t327 = (v8108 * v7935)
  t328 = (v8133 + v2970)
  t329 = (v8200 * v8202)
  t330 = (v8101 * v8202)
  t331 = (v8214 * v8208)
  t332 = (v8216 + v8204)
  t333 = (v8202 * v8212)
  t334 = (v8234 | v8236)
  t335 = (v8232 + v8236)
  t336 = (v8245 - v8238)
  t337 = (v8257 - v8259)
  t338 = (v8289 + v8259)
  t339 = (v8314 & v8316)
  t340 = (v8247 & v8316)
  t341 = (v8232 >> 0x22)
  t342 = (v8339 >> 0x22)
  t343 = zext<?>(v8348)
  t344 = zext<?>(v8351)
  t345 = zext<?>(v8367)
  t346 = (v8249 & v8316)
  t347 = zext<?>(v8391)
  t348 = (v8208 * v8400)
  t349 = (v8376 + v8228)
  t350 = (v8392 << 0x22)
  t351 = (v8406 + v8414)
  t352 = (v8421 + v8402)
  t353 = -(v8463)
  t354 = (v8475 ^ v8473)
  t355 = (v8477 * v8473)
  t356 = (v8488 >> 0x3c)
  t357 = (v8497 >> 0x20)
  t358 = (v8499 >> (zext<64>(extract<7:0>(v8490)) & 0x3f))
  t359 = (v8465 * v5672)
  t360 = (v8513 + v8463)
  t361 = (v8506 ^ v8484)
  t362 = (v8525 * v8473)
  t363 = (v8312 ^ v8536)
  t364 = (v8538 * v8536)
  t365 = (v8549 >> 0x3c)
  t366 = (v8558 >> 0x20)
  t367 = (v8560 >> (zext<64>(extract<7:0>(v8551)) & 0x3f))
  t368 = (v8567 ^ v8545)
  t369 = (v8574 * v8536)
  t370 = (v8581 ^ v8532)
  t371 = (v8592 ^ v8585)
  t372 = (v8601 * v8594)
  t373 = -(v8517)
  t374 = (v8603 - v8517)
  t375 = (v8663 + v8655)
  t376 = (v8781 * v8774)
  t377 = (v8787 + v8783)
  t378 = (v8789 * v3106)
  t379 = concat(extract<63:8>(v9242), 0x0)
  t380 = (v9240 - v9246)
  t381 = (v9258 * v9248)
  t382 = (v9265 + v9246)
  t383 = (v9277 - v9269)
  t384 = (v9697 + v6074)
  t385 = (v9729 + v9721)
  t386 = (v9988 + v7282)
  t387 = extract<63:56>(v2048)
  t388 = extract<55:48>(v2048)
  t389 = extract<47:40>(v2048)
  t390 = extract<39:32>(v2048)
  t391 = extract<31:24>(v2048)
  t392 = extract<23:16>(v2048)
  t393 = extract<15:8>(v2048)
  t394 = extract<63:56>(v2050)
  t395 = extract<55:48>(v2050)
  t396 = extract<47:40>(v2050)
  t397 = extract<39:32>(v2050)
  t398 = extract<31:24>(v2050)
  t399 = extract<23:16>(v2050)
  t400 = extract<15:8>(v2050)
  t401 = extract<63:56>(v2054)
  t402 = extract<55:48>(v2054)
  t403 = extract<47:40>(v2054)
  t404 = extract<39:32>(v2054)
  t405 = extract<31:24>(v2054)
  t406 = extract<23:16>(v2054)
  t407 = extract<15:8>(v2054)
  t408 = extract<63:56>(v2058)
  t409 = extract<55:48>(v2058)
  t410 = extract<47:40>(v2058)
  t411 = extract<39:32>(v2058)
  t412 = extract<31:24>(v2058)
  t413 = extract<23:16>(v2058)
  t414 = extract<15:8>(v2058)
  t415 = extract<63:56>(v2056)
  t416 = extract<55:48>(v2056)
  t417 = extract<47:40>(v2056)
  t418 = extract<39:32>(v2056)
  t419 = extract<31:24>(v2056)
  t420 = extract<23:16>(v2056)
  t421 = extract<15:8>(v2056)
  t422 = extract<63:56>(v2051)
  t423 = extract<55:48>(v2051)
  t424 = extract<47:40>(v2051)
  t425 = extract<39:32>(v2051)
  t426 = extract<31:24>(v2051)
  t427 = extract<23:16>(v2051)
  t428 = extract<15:8>(v2051)
  t429 = extract<63:56>(v2053)
  t430 = extract<55:48>(v2053)
  t431 = extract<47:40>(v2053)
  t432 = extract<39:32>(v2053)
  t433 = extract<31:24>(v2053)
  t434 = extract<23:16>(v2053)
  t435 = extract<15:8>(v2053)
  t436 = extract<63:56>(v2055)
  t437 = extract<55:48>(v2055)
  t438 = extract<47:40>(v2055)
  t439 = extract<39:32>(v2055)
  t440 = extract<31:24>(v2055)
  t441 = extract<23:16>(v2055)
  t442 = extract<15:8>(v2055)
  t443 = extract<63:56>(v2057)
  t444 = extract<55:48>(v2057)
  t445 = extract<47:40>(v2057)
  t446 = extract<39:32>(v2057)
  t447 = extract<31:24>(v2057)
  t448 = extract<23:16>(v2057)
  t449 = extract<15:8>(v2057)
  t450 = extract<63:56>(v2403)
  t451 = extract<55:48>(v2403)
  t452 = extract<47:40>(v2403)
  t453 = extract<39:32>(v2403)
  t454 = extract<31:24>(v2403)
  t455 = extract<23:16>(v2403)
  t456 = extract<15:8>(v2403)
  t457 = extract<63:56>(v2059)
  t458 = extract<55:48>(v2059)
  t459 = extract<47:40>(v2059)
  t460 = extract<39:32>(v2059)
  t461 = extract<31:24>(v2059)
  t462 = extract<23:16>(v2059)
  t463 = extract<15:8>(v2059)
  t464 = extract<63:56>(v2049)
  t465 = extract<55:48>(v2049)
  t466 = extract<47:40>(v2049)
  t467 = extract<39:32>(v2049)
  t468 = extract<31:24>(v2049)
  t469 = extract<23:16>(v2049)
  t470 = extract<15:8>(v2049)
  t471 = extract<63:56>(v2792)
  t472 = extract<55:48>(v2792)
  t473 = extract<47:40>(v2792)
  t474 = extract<39:32>(v2792)
  t475 = extract<31:24>(v2792)
  t476 = extract<23:16>(v2792)
  t477 = extract<15:8>(v2792)
  t478 = extract<63:56>(v2970)
  t479 = extract<55:48>(v2970)
  t480 = extract<47:40>(v2970)
  t481 = extract<39:32>(v2970)
  t482 = extract<31:24>(v2970)
  t483 = extract<23:16>(v2970)
  t484 = extract<15:8>(v2970)
  t485 = extract<63:56>(v3002)
  t486 = extract<55:48>(v3002)
  t487 = extract<47:40>(v3002)
  t488 = extract<39:32>(v3002)
  t489 = extract<31:24>(v3002)
  t490 = extract<23:16>(v3002)
  t491 = extract<15:8>(v3002)
  t492 = extract<63:56>(v3054)
  t493 = extract<55:48>(v3054)
  t494 = extract<47:40>(v3054)
  t495 = extract<39:32>(v3054)
  t496 = extract<31:24>(v3054)
  t497 = extract<23:16>(v3054)
  t498 = extract<15:8>(v3054)
  t499 = extract<63:56>(v3080)
  t500 = extract<55:48>(v3080)
  t501 = extract<47:40>(v3080)
  t502 = extract<39:32>(v3080)
  t503 = extract<31:24>(v3080)
  t504 = extract<23:16>(v3080)
  t505 = extract<15:8>(v3080)
  t506 = extract<63:56>(v3106)
  t507 = extract<55:48>(v3106)
  t508 = extract<47:40>(v3106)
  t509 = extract<39:32>(v3106)
  t510 = extract<31:24>(v3106)
  t511 = extract<23:16>(v3106)
  t512 = extract<15:8>(v3106)
  t513 = extract<63:56>(v3121)
  t514 = extract<55:48>(v3121)
  t515 = extract<47:40>(v3121)
  t516 = extract<39:32>(v3121)
  t517 = extract<31:24>(v3121)
  t518 = extract<23:16>(v3121)
  t519 = extract<15:8>(v3121)
  t520 = extract<63:56>(v3134)
  t521 = extract<55:48>(v3134)
  t522 = extract<47:40>(v3134)
  t523 = extract<39:32>(v3134)
  t524 = extract<31:24>(v3134)
  t525 = extract<23:16>(v3134)
  t526 = extract<15:8>(v3134)
  t527 = extract<63:56>(v3173)
  t528 = extract<55:48>(v3173)
  t529 = extract<47:40>(v3173)
  t530 = extract<39:32>(v3173)
  t531 = extract<31:24>(v3173)
  t532 = extract<23:16>(v3173)
  t533 = extract<15:8>(v3173)
  t534 = (extract<31:0>(v3459) + zext<?>(v3468))
  t535 = (v3601 - v3608)
  t536 = extract<63:56>(v3548)
  t537 = extract<55:48>(v3548)
  t538 = extract<47:40>(v3548)
  t539 = extract<39:32>(v3548)
  t540 = extract<31:24>(v3548)
  t541 = extract<23:16>(v3548)
  t542 = extract<15:8>(v3548)
  t543 = extract<63:56>(v3597)
  t544 = extract<55:48>(v3597)
  t545 = extract<47:40>(v3597)
  t546 = extract<39:32>(v3597)
  t547 = extract<31:24>(v3597)
  t548 = extract<23:16>(v3597)
  t549 = extract<15:8>(v3597)
  t550 = (v3704 - v3711)
  t551 = extract<31:0>(v3728)
  t552 = (v3730 & extract<31:0>(v3625))
  t553 = extract<31:24>(v3773)
  t554 = extract<23:16>(v3773)
  t555 = extract<15:8>(v3773)
  t556 = extract<7:0>(v3773)
  t557 = (v3799 - v3806)
  t558 = (v3773 & extract<31:0>(v3818))
  t559 = extract<63:56>(v3119)
  t560 = extract<55:48>(v3119)
  t561 = extract<47:40>(v3119)
  t562 = extract<39:32>(v3119)
  t563 = extract<31:24>(v3119)
  t564 = extract<23:16>(v3119)
  t565 = extract<15:8>(v3119)
  t566 = extract<63:56>(v3843)
  t567 = extract<55:48>(v3843)
  t568 = extract<47:40>(v3843)
  t569 = extract<39:32>(v3843)
  t570 = extract<31:24>(v3833)
  t571 = extract<23:16>(v3833)
  t572 = extract<15:8>(v3833)
  t573 = extract<63:56>(v4117)
  t574 = extract<55:48>(v4117)
  t575 = extract<47:40>(v4117)
  t576 = extract<39:32>(v4117)
  t577 = extract<31:24>(v4117)
  t578 = extract<23:16>(v4117)
  t579 = extract<15:8>(v4117)
  t580 = extract<31:0>(v3119)
  t581 = extract<31:0>(v4261)
  t582 = (v4384 & 0x1ffffff)
  t583 = (v4278 & 0x1ffffff)
  t584 = extract<63:56>(v4261)
  t585 = extract<55:48>(v4261)
  t586 = extract<47:40>(v4261)
  t587 = extract<39:32>(v4261)
  t588 = extract<31:24>(v4261)
  t589 = extract<23:16>(v4261)
  t590 = extract<15:8>(v4261)
  t591 = extract<31:0>(v4424)
  t592 = (extract<31:0>(v4424) & 0x1ffffff)
  t593 = (v4387 - v4395)
  t594 = (v4438 + extract<31:0>(v4464))
  t595 = (v4490 & 0x1ffffff)
  t596 = (0x1ffffff & v4490)
  t597 = extract<63:56>(v4547)
  t598 = extract<55:48>(v4547)
  t599 = extract<47:40>(v4547)
  t600 = extract<39:32>(v4547)
  t601 = extract<31:24>(v4547)
  t602 = extract<23:16>(v4547)
  t603 = extract<15:8>(v4547)
  t604 = (v4441 - v4501)
  t605 = extract<31:0>(v4464)
  t606 = (v4582 & 0x1ffffff)
  t607 = (extract<31:0>(v4605) & extract<31:0>(v4464))
  t608 = (v4607 | extract<31:0>(v4580))
  t609 = extract<31:0>(v4547)
  t610 = (v4864 + v4615)
  t611 = extract<63:56>(v4914)
  t612 = extract<55:48>(v4914)
  t613 = extract<47:40>(v4914)
  t614 = extract<39:32>(v4914)
  t615 = extract<31:24>(v4914)
  t616 = extract<23:16>(v4914)
  t617 = extract<15:8>(v4914)
  t618 = extract<63:56>(v4977)
  t619 = extract<55:48>(v4977)
  t620 = extract<47:40>(v4977)
  t621 = extract<39:32>(v4977)
  t622 = extract<31:24>(v4977)
  t623 = extract<23:16>(v4977)
  t624 = extract<15:8>(v4977)
  t625 = extract<63:56>(v5006)
  t626 = extract<55:48>(v5006)
  t627 = extract<47:40>(v5006)
  t628 = extract<39:32>(v5006)
  t629 = extract<31:24>(v5006)
  t630 = extract<23:16>(v5006)
  t631 = extract<15:8>(v5006)
  t632 = (v5603 - v5610)
  t633 = (extract<31:0>(v5629) & extract<31:0>(v5535))
  t634 = extract<63:56>(v5672)
  t635 = extract<55:48>(v5672)
  t636 = extract<47:40>(v5672)
  t637 = extract<39:32>(v5672)
  t638 = extract<31:24>(v5671)
  t639 = extract<23:16>(v5671)
  t640 = extract<15:8>(v5671)
  t641 = extract<63:56>(v5761)
  t642 = extract<55:48>(v5761)
  t643 = extract<47:40>(v5761)
  t644 = extract<39:32>(v5761)
  t645 = extract<31:24>(v5761)
  t646 = extract<23:16>(v5761)
  t647 = extract<15:8>(v5761)
  t648 = extract<63:56>(v5881)
  t649 = extract<55:48>(v5881)
  t650 = extract<47:40>(v5881)
  t651 = extract<39:32>(v5881)
  t652 = extract<31:24>(v5881)
  t653 = extract<23:16>(v5881)
  t654 = extract<15:8>(v5881)
  t655 = extract<63:56>(v5921)
  t656 = extract<55:48>(v5921)
  t657 = extract<47:40>(v5921)
  t658 = extract<39:32>(v5921)
  t659 = extract<31:24>(v5921)
  t660 = extract<23:16>(v5921)
  t661 = extract<15:8>(v5921)
  t662 = extract<63:56>(v6008)
  t663 = extract<55:48>(v6008)
  t664 = extract<47:40>(v6008)
  t665 = extract<39:32>(v6008)
  t666 = extract<31:24>(v6008)
  t667 = extract<23:16>(v6008)
  t668 = extract<15:8>(v6008)
  t669 = extract<63:56>(v6074)
  t670 = extract<55:48>(v6074)
  t671 = extract<47:40>(v6074)
  t672 = extract<39:32>(v6074)
  t673 = extract<31:24>(v6074)
  t674 = extract<23:16>(v6074)
  t675 = extract<15:8>(v6074)
  t676 = extract<63:56>(v6233)
  t677 = extract<55:48>(v6233)
  t678 = extract<47:40>(v6233)
  t679 = extract<39:32>(v6233)
  t680 = extract<31:24>(v6233)
  t681 = extract<23:16>(v6233)
  t682 = extract<15:8>(v6233)
  t683 = extract<63:56>(v6313)
  t684 = extract<55:48>(v6313)
  t685 = extract<47:40>(v6313)
  t686 = extract<39:32>(v6313)
  t687 = extract<31:24>(v6313)
  t688 = extract<23:16>(v6313)
  t689 = extract<15:8>(v6313)
  t690 = extract<63:56>(v6450)
  t691 = extract<55:48>(v6450)
  t692 = extract<47:40>(v6450)
  t693 = extract<39:32>(v6450)
  t694 = extract<31:24>(v6450)
  t695 = extract<23:16>(v6450)
  t696 = extract<15:8>(v6450)
  t697 = extract<63:56>(v6543)
  t698 = extract<55:48>(v6543)
  t699 = extract<47:40>(v6543)
  t700 = extract<39:32>(v6543)
  t701 = extract<31:24>(v6543)
  t702 = extract<23:16>(v6543)
  t703 = extract<15:8>(v6543)
  t704 = (v6762 - v6769)
  t705 = extract<31:0>(v6786)
  t706 = ((v6784 == 1) ? 0x1 : 0x0)
  t707 = (v6849 - v6856)
  t708 = extract<31:0>(v6873)
  t709 = ((v6871 == 1) ? 0x1 : 0x0)
  t710 = extract<63:56>(v6800)
  t711 = extract<55:48>(v6800)
  t712 = extract<47:40>(v6800)
  t713 = extract<39:32>(v6800)
  t714 = extract<31:24>(v6800)
  t715 = extract<23:16>(v6800)
  t716 = extract<15:8>(v6800)
  t717 = (v6965 - v6972)
  t718 = ((v6987 == 1) ? 0x1 : 0x0)
  t719 = extract<31:0>(v6989)
  t720 = extract<63:56>(v7282)
  t721 = extract<55:48>(v7282)
  t722 = extract<47:40>(v7282)
  t723 = extract<39:32>(v7282)
  t724 = extract<31:24>(v7282)
  t725 = extract<23:16>(v7282)
  t726 = extract<15:8>(v7282)
  t727 = extract<63:56>(v7342)
  t728 = extract<55:48>(v7342)
  t729 = extract<47:40>(v7342)
  t730 = extract<39:32>(v7342)
  t731 = (v7808 & extract<31:0>(v6989))
  t732 = extract<63:56>(v8015)
  t733 = extract<55:48>(v8015)
  t734 = extract<47:40>(v8015)
  t735 = extract<39:32>(v8015)
  t736 = extract<31:24>(v8015)
  t737 = extract<23:16>(v8015)
  t738 = extract<15:8>(v8015)
  t739 = extract<63:56>(v7471)
  t740 = extract<55:48>(v7471)
  t741 = extract<47:40>(v7471)
  t742 = extract<39:32>(v7471)
  t743 = extract<31:24>(v7471)
  t744 = extract<23:16>(v7471)
  t745 = extract<15:8>(v7471)
  t746 = (((v8011 == 0) ? 0x1 : 0x0) | 0x1)
  t747 = zext<?>(v8070)
  t748 = ((((v7979 == 0) ? 0x1 : 0x0) | 0x1) & 0x97)
  t749 = zext<?>(v8074)
  t750 = (v8075 & v8071)
  t751 = extract<63:56>(v8079)
  t752 = extract<55:48>(v8079)
  t753 = extract<47:40>(v8079)
  t754 = extract<39:32>(v8079)
  t755 = extract<31:24>(v8078)
  t756 = extract<23:16>(v8078)
  t757 = extract<15:8>(v8078)
  t758 = extract<63:56>(v8151)
  t759 = extract<55:48>(v8151)
  t760 = extract<47:40>(v8151)
  t761 = extract<39:32>(v8151)
  t762 = extract<31:24>(v8151)
  t763 = extract<23:16>(v8151)
  t764 = extract<15:8>(v8151)
  t765 = extract<63:56>(v8293)
  t766 = extract<55:48>(v8293)
  t767 = extract<47:40>(v8293)
  t768 = extract<39:32>(v8293)
  t769 = extract<31:24>(v8293)
  t770 = extract<23:16>(v8293)
  t771 = extract<15:8>(v8293)
  t772 = extract<31:0>(v8332)
  t773 = (v8348 | extract<31:0>(v8341))
  t774 = (v8325 - v8318)
  t775 = ((extract<31:0>(v8332) + extract<31:0>(v8341)) + zext<?>(v8361))
  t776 = (v8325 - v8376)
  t777 = (v8367 - (v8351 + zext<?>(v8385)))
  t778 = extract<63:56>(v8755)
  t779 = extract<55:48>(v8755)
  t780 = extract<47:40>(v8755)
  t781 = extract<39:32>(v8755)
  t782 = extract<31:24>(v8755)
  t783 = extract<23:16>(v8755)
  t784 = extract<15:8>(v8755)
  t785 = extract<63:56>(v8817)
  t786 = extract<55:48>(v8817)
  t787 = extract<47:40>(v8817)
  t788 = extract<39:32>(v8817)
  t789 = extract<31:24>(v8817)
  t790 = extract<23:16>(v8817)
  t791 = extract<15:8>(v8817)
  t792 = extract<63:56>(v8995)
  t793 = extract<55:48>(v8995)
  t794 = extract<47:40>(v8995)
  t795 = extract<39:32>(v8995)
  t796 = extract<31:24>(v8995)
  t797 = extract<23:16>(v8995)
  t798 = extract<15:8>(v8995)
  t799 = extract<63:56>(v8441)
  t800 = extract<55:48>(v8441)
  t801 = extract<47:40>(v8441)
  t802 = extract<39:32>(v8441)
  t803 = extract<31:24>(v8441)
  t804 = extract<23:16>(v8441)
  t805 = extract<15:8>(v8441)
  t806 = extract<63:56>(v9156)
  t807 = extract<55:48>(v9156)
  t808 = extract<47:40>(v9156)
  t809 = extract<39:32>(v9156)
  t810 = extract<31:24>(v9156)
  t811 = extract<23:16>(v9156)
  t812 = extract<15:8>(v9156)
  t813 = extract<63:56>(v8797)
  t814 = extract<55:48>(v8797)
  t815 = extract<47:40>(v8797)
  t816 = extract<39:32>(v8797)
  t817 = extract<31:24>(v8797)
  t818 = extract<23:16>(v8797)
  t819 = extract<15:8>(v8797)
  t820 = extract<63:56>(v9227)
  t821 = extract<55:48>(v9227)
  t822 = extract<47:40>(v9227)
  t823 = extract<39:32>(v9227)
  t824 = extract<31:24>(v9227)
  t825 = extract<23:16>(v9227)
  t826 = extract<15:8>(v9227)
  t827 = extract<63:56>(v9291)
  t828 = extract<55:48>(v9291)
  t829 = extract<47:40>(v9291)
  t830 = extract<39:32>(v9291)
  t831 = extract<31:24>(v9291)
  t832 = extract<23:16>(v9291)
  t833 = extract<15:8>(v9291)
  t834 = extract<63:56>(v9632)
  t835 = extract<55:48>(v9632)
  t836 = extract<47:40>(v9632)
  t837 = extract<39:32>(v9632)
  t838 = extract<31:24>(v9632)
  t839 = extract<23:16>(v9632)
  t840 = extract<15:8>(v9632)
  t841 = extract<7:0>(v10062)
  t842 = (0x2 * extract<7:0>(v10062))
  t843 = (0x3 * extract<7:0>(v10062))
  t844 = (0x4 * extract<7:0>(v10062))
  t845 = (0x5 * extract<7:0>(v10062))
  t846 = (0x6 * extract<7:0>(v10062))
  t847 = (0x7 * extract<7:0>(v10062))
  t848 = (0x8 * extract<7:0>(v10062))
  t849 = (0x9 * extract<7:0>(v10062))
  t850 = (0xa * extract<7:0>(v10062))
  t851 = (0xb * extract<7:0>(v10062))
  t852 = (0xc * extract<7:0>(v10062))
  t853 = (0xd * extract<7:0>(v10062))
  t854 = (0xe * extract<7:0>(v10062))
  t855 = (0xf * extract<7:0>(v10062))
  t856 = (0x10 * extract<7:0>(v10062))
  t857 = (0x11 * extract<7:0>(v10062))
  t858 = (0x12 * extract<7:0>(v10062))
  t859 = (0x13 * extract<7:0>(v10062))
  t860 = (0x14 * extract<7:0>(v10062))
  t861 = (0x15 * extract<7:0>(v10062))
  t862 = (0x16 * extract<7:0>(v10062))
  t863 = (0x17 * extract<7:0>(v10062))
  t864 = (0x18 * extract<7:0>(v10062))
  t865 = (0x19 * extract<7:0>(v10062))
  t866 = (0x1a * extract<7:0>(v10062))
  t867 = (0x1b * extract<7:0>(v10062))
  t868 = (0x1c * extract<7:0>(v10062))
  t869 = (0x1d * extract<7:0>(v10062))
  t870 = (0x1e * extract<7:0>(v10062))
  t871 = (0x1f * extract<7:0>(v10062))
  t872 = (0x20 * extract<7:0>(v10062))
  t873 = (0x21 * extract<7:0>(v10062))
  t874 = (0x22 * extract<7:0>(v10062))
  t875 = (0x23 * extract<7:0>(v10062))
  t876 = (0x24 * extract<7:0>(v10062))
  t877 = (0x25 * extract<7:0>(v10062))
  t878 = (0x26 * extract<7:0>(v10062))
  t879 = (0x27 * extract<7:0>(v10062))
  t880 = (0x28 * extract<7:0>(v10062))
  t881 = (0x29 * extract<7:0>(v10062))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1413d1cfc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141015ccc: mov rbp, rsp
    rbp = v2770;

    // 0x141015cd6: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x141015ce2: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141015cea: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141015d2c: mov r8, rsi
    r8 = v2865;

    // 0x141015d3a: mov rdx, r9
    rdx = v2880;

    // 0x141015d40: mov rcx, rdx
    rcx = v2884;

    // 0x141015d5e: add rax, rsi
    rax = v2916;

    // 0x141015d7f: mov rcx, rdi
    rcx = v2792;

    // 0x141015d82: imul rcx, rsi
    rcx = t1;

    // 0x141015d86: add rcx, qword ptr [r12 + 0x150]
    rcx = t2;

    // 0x141015d95: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141015da0: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141015dd0: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141015ddc: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141015deb: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141015dfa: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141015e09: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x141015e18: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x141015e20: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141015e2c: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141015e59: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141015ea3: mov rcx, r11
    rcx = v2805;

    // 0x141015eb9: mov r11, r8
    r11 = v2960;

    // 0x141015ec4: mov rax, r10
    rax = v3119;

    // 0x141015ec7: sub rax, r9
    rax = t3;

    // 0x141015ee0: mov rax, rdi
    rax = v3281;

    // 0x141015efb: or rdi, rcx
    rdi = v3307;

    // 0x141015f1c: mov rax, rdi
    rax = v3344;

    // 0x141015f31: mov rax, rdi
    rax = v3397;

    // 0x141015f3b: mov rax, rsi
    rax = v3106;

    // 0x141015f3e: sub rax, rdi
    rax = t4;

    // 0x141015f41: mov rsi, rcx
    rsi = v3395;

    // 0x141015f47: imul r14, r10
    r14 = t5;

    // 0x141015f4b: lea rdi, [rcx + r14]
    rdi = v3439;

    // 0x141015f4f: and rdi, r8
    rdi = t6;

    // 0x141015f56: shr r14, 0x22
    r14 = t7;

    // 0x141015f5d: adc r14d, ecx
    r14 = t8;

    // 0x141015f60: shl r14, 0x22
    r14 = t9;

    // 0x141015f64: or r14, rdi
    r14 = t10;

    // 0x141015f71: mov r8, r14
    r8 = v3490;

    // 0x141015f74: xor r8, rsi
    r8 = t11;

    // 0x141015f77: imul r8, rsi
    r8 = t12;

    // 0x141015f7b: mov rcx, r8
    rcx = v3508;

    // 0x141015f7e: shr rcx, 0x3c
    rcx = t13;

    // 0x141015f82: mov rdi, r8
    rdi = v3508;

    // 0x141015f85: shr rdi, 0x20
    rdi = t14;

    // 0x141015f89: shr rdi, cl
    rdi = t15;

    // 0x141015f8c: xor rdi, r8
    rdi = t16;

    // 0x141015f99: mov r9, r14
    r9 = v3490;

    // 0x141015f9c: mov r15, r14
    r15 = v3490;

    // 0x141015f9f: xor r9, r8
    r9 = t17;

    // 0x141015fa2: imul r9, r8
    r9 = t18;

    // 0x141015fa6: mov rcx, r9
    rcx = v3557;

    // 0x141015fa9: shr rcx, 0x3c
    rcx = t19;

    // 0x141015fad: mov r14, r9
    r14 = v3557;

    // 0x141015fb0: shr r14, 0x20
    r14 = t20;

    // 0x141015fb4: shr r14, cl
    r14 = t21;

    // 0x141015fb7: imul rdi, rsi
    rdi = t22;

    // 0x141015fbb: xor r14, r9
    r14 = t23;

    // 0x141015fbe: imul r14, r8
    r14 = t24;

    // 0x141015fc2: xor rdi, r14
    rdi = t25;

    // 0x141015fd4: sete sil
    rsi = t26;

    // 0x141015fe2: mov r8, r15
    r8 = v3548;

    // 0x141015fe5: mov r13, r15
    r13 = v3548;

    // 0x141015fec: xor r8, rdi
    r8 = t27;

    // 0x141015fef: imul r8, rdi
    r8 = t28;

    // 0x141015ff3: mov rcx, r8
    rcx = v3651;

    // 0x141015ff6: shr rcx, 0x3c
    rcx = t29;

    // 0x141015ffa: mov r9, r8
    r9 = v3651;

    // 0x141015ffd: shr r9, 0x20
    r9 = t30;

    // 0x141016001: shr r9, cl
    r9 = t31;

    // 0x141016004: xor r9, r8
    r9 = t32;

    // 0x141016007: imul r9, rdi
    r9 = t33;

    // 0x14101600b: mov r15, r14
    r15 = v3597;

    // 0x141016012: xor r9, r14
    r9 = t34;

    // 0x141016024: sete dil
    rdi = t35;

    // 0x141016028: mov r14d, edi
    r14 = t36;

    // 0x141016035: mov r8, r13
    r8 = v3631;

    // 0x141016038: xor r8, rdi
    r8 = t37;

    // 0x14101603b: imul r8, rdi
    r8 = t38;

    // 0x14101603f: mov rcx, r8
    rcx = v3744;

    // 0x141016042: shr rcx, 0x3c
    rcx = t39;

    // 0x141016046: mov r9, r8
    r9 = v3744;

    // 0x141016049: shr r9, 0x20
    r9 = t40;

    // 0x14101604d: shr r9, cl
    r9 = t41;

    // 0x141016050: and r14d, esi
    r14 = t42;

    // 0x14101605a: xor r9, r8
    r9 = t43;

    // 0x14101605d: imul r9, rdi
    r9 = t44;

    // 0x141016061: xor r9, r15
    r9 = t45;

    // 0x141016076: sete cl
    rcx = t46;

    // 0x141016080: mov esi, r14d
    rsi = t42;

    // 0x141016083: and esi, ecx
    rsi = t47;

    // 0x141016085: mov rcx, rsi
    rcx = v3834;

    // 0x141016088: mov r9, rsi
    r9 = v3834;

    // 0x14101608b: imul rcx, rax
    rcx = t48;

    // 0x14101608f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3401;

    // 0x141016093: add rcx, rdi
    rcx = t49;

    // 0x1410160a1: mov r8, qword ptr [rbp - 0x40]
    r8 = v3281;

    // 0x1410160ce: add rax, r8
    rax = t50;

    // 0x1410160d1: imul rax, r9
    rax = t51;

    // 0x1410160d5: add rax, rdi
    rax = t52;

    // 0x141016102: mov rcx, r10
    rcx = v3119;

    // 0x14101610c: sub rcx, rsi
    rcx = t53;

    // 0x14101610f: imul rcx, r9
    rcx = t54;

    // 0x141016113: mov rbx, r9
    rbx = v3843;

    // 0x14101611d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2805;

    // 0x141016124: sub rax, rdx
    rax = v4024;

    // 0x141016127: add rax, rcx
    rax = t55;

    // 0x14101612d: add rdi, rdx
    rdi = v4048;

    // 0x141016134: mov r9, r11
    r9 = v3257;

    // 0x14101613b: add rdi, rax
    rdi = v4056;

    // 0x141016147: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3093;

    // 0x14101614e: mov rsi, r8
    rsi = v4102;

    // 0x141016154: mov r11, qword ptr [rbp - 0x18]
    r11 = v3121;

    // 0x141016158: mov rdx, r11
    rdx = v4113;

    // 0x14101615b: and rdx, rax
    rdx = t56;

    // 0x14101615e: shr r11, 0x1d
    r11 = t57;

    // 0x141016162: and r11, rax
    r11 = t58;

    // 0x141016177: mov rcx, rdx
    rcx = v4117;

    // 0x141016189: mov r14, r11
    r14 = v4131;

    // 0x141016190: mov rax, r14
    rax = v4204;

    // 0x141016197: add rax, rcx
    rax = v4187;

    // 0x1410161a1: mov r12, rdx
    r12 = v4117;

    // 0x1410161a8: mov rdx, r12
    rdx = v4238;

    // 0x1410161af: add rdx, rax
    rdx = v4217;

    // 0x1410161b4: mov r8, r10
    r8 = v3119;

    // 0x1410161bc: lea r13d, [rdx + r10]
    r13 = t59;

    // 0x1410161c0: mov r15d, r13d
    r15 = t59;

    // 0x1410161c3: sub r13d, ecx
    r13 = t59;

    // 0x1410161dd: mov rax, r8
    rax = v4261;

    // 0x1410161e0: shr rax, 0x18
    rax = t60;

    // 0x1410161e4: mov rdi, rdx
    rdi = v4251;

    // 0x1410161ed: mov rax, qword ptr [rbp - 0x10]
    rax = v3344;

    // 0x1410161fb: imul rax, rbx
    rax = t61;

    // 0x1410161ff: add rax, qword ptr [rbp - 0x20]
    rax = t62;

    // 0x141016211: mov ebx, r8d
    rbx = t63;

    // 0x141016214: and ebx, r9d
    rbx = t64;

    // 0x141016217: and r15d, r9d
    r15 = t65;

    // 0x14101621a: and r13d, r9d
    r13 = t66;

    // 0x14101621d: mov rsi, r8
    rsi = v4261;

    // 0x141016227: shr rsi, 0x19
    rsi = t67;

    // 0x14101622f: lea eax, [rdi + rsi]
    rax = t68;

    // 0x141016232: and esi, r9d
    rsi = t69;

    // 0x14101623a: seta cl
    rcx = t70;

    // 0x14101624b: add eax, ecx
    rax = t71;

    // 0x14101624d: mov r15d, eax
    r15 = t71;

    // 0x141016250: and r15d, r9d
    r15 = t72;

    // 0x141016253: sub eax, edx
    rax = t71;

    // 0x141016255: sub eax, ebx
    rax = t71;

    // 0x141016257: and r9d, eax
    r9 = t73;

    // 0x14101625a: shl rax, 0x19
    rax = t74;

    // 0x14101625e: or r13, rax
    r13 = t75;

    // 0x141016261: shr r8, 0x32
    r8 = t76;

    // 0x141016271: seta al
    rax = t77;

    // 0x141016274: add edi, ecx
    rdi = t78;

    // 0x14101627e: sete bl
    rbx = t79;

    // 0x141016281: and ebx, ecx
    rbx = t80;

    // 0x141016283: or ebx, eax
    rbx = t81;

    // 0x14101628d: mov rax, qword ptr [rbp - 0x18]
    rax = v3121;

    // 0x141016291: shr rax, 0x3a
    rax = t82;

    // 0x14101629c: mov rdi, rax
    rdi = v4636;

    // 0x14101629f: mov rax, qword ptr [rbp - 0xf0]
    rax = v3093;

    // 0x1410162ae: mov r8, r10
    r8 = v4311;

    // 0x1410162bf: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4293;

    // 0x1410162ea: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4261;

    // 0x1410162f1: shr rcx, 0x31
    rcx = t83;

    // 0x141016320: add r8d, dword ptr [rbp - 0xb8]
    r8 = t84;

    // 0x141016327: add r8d, eax
    r8 = t84;

    // 0x14101632a: add r8d, ebx
    r8 = t85;

    // 0x14101632d: sub r8d, edi
    r8 = t85;

    // 0x14101633a: and rsi, r13
    rsi = t86;

    // 0x14101633d: shl r8, 0x32
    r8 = t87;

    // 0x141016341: or rsi, r8
    rsi = t88;

    // 0x14101634e: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2807;

    // 0x141016355: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3067;

    // 0x14101635c: mov rcx, rdx
    rcx = v4932;

    // 0x141016379: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3041;

    // 0x141016391: mov r12, qword ptr [rbp - 0x118]
    r12 = v3106;

    // 0x141016398: mov rax, r12
    rax = v4977;

    // 0x1410163a2: sub rax, rsi
    rax = t89;

    // 0x1410163a5: mov r8, qword ptr [rbp - 0x80]
    r8 = v3257;

    // 0x1410163ad: add rax, rsi
    rax = v4914;

    // 0x1410163b0: mov r10, qword ptr [rbp - 0x60]
    r10 = v3843;

    // 0x1410163b4: mov rsi, r9
    rsi = v4956;

    // 0x1410163b7: imul rsi, r10
    rsi = t90;

    // 0x1410163bb: mov r9, qword ptr [rbp - 0x20]
    r9 = v3401;

    // 0x1410163bf: add rsi, r9
    rsi = t91;

    // 0x1410163ca: mov rsi, rdi
    rsi = v4964;

    // 0x1410163f3: mov rdi, rbx
    rdi = v4923;

    // 0x141016409: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3900;

    // 0x14101641c: imul rcx, r10
    rcx = t92;

    // 0x141016420: add rcx, r9
    rcx = t93;

    // 0x141016423: mov rbx, rcx
    rbx = v5152;

    // 0x141016426: mov rcx, r9
    rcx = v5022;

    // 0x141016429: sub rcx, r13
    rcx = v5162;

    // 0x14101642c: imul r15, r10
    r15 = t94;

    // 0x141016430: add r15, rcx
    r15 = t95;

    // 0x141016461: mov r14, qword ptr [rbp - 0x48]
    r14 = v3054;

    // 0x141016465: mov rsi, r14
    rsi = v5224;

    // 0x141016468: xor rsi, rdi
    rsi = t96;

    // 0x14101646b: imul rsi, rdi
    rsi = t97;

    // 0x14101646f: mov rcx, rsi
    rcx = v5235;

    // 0x141016472: shr rcx, 0x3c
    rcx = t98;

    // 0x141016476: mov r8, rsi
    r8 = v5235;

    // 0x141016479: shr r8, 0x20
    r8 = t99;

    // 0x14101647d: shr r8, cl
    r8 = t100;

    // 0x141016480: xor r8, rsi
    r8 = t101;

    // 0x14101648d: mov r10, r14
    r10 = v5224;

    // 0x141016490: xor r10, r9
    r10 = t102;

    // 0x141016493: imul r10, r9
    r10 = t103;

    // 0x141016497: mov rcx, r10
    rcx = v5282;

    // 0x14101649a: shr rcx, 0x3c
    rcx = t104;

    // 0x14101649e: mov rsi, r10
    rsi = v5282;

    // 0x1410164a1: shr rsi, 0x20
    rsi = t105;

    // 0x1410164a5: shr rsi, cl
    rsi = t106;

    // 0x1410164a8: imul r8, rdi
    r8 = t107;

    // 0x1410164ac: xor rsi, r10
    rsi = t108;

    // 0x1410164af: imul rsi, r9
    rsi = t109;

    // 0x1410164b3: xor r8, rsi
    r8 = t110;

    // 0x1410164c0: mov r10, r14
    r10 = v5224;

    // 0x1410164c3: xor r10, r9
    r10 = t111;

    // 0x1410164c6: imul r10, r9
    r10 = t112;

    // 0x1410164ca: mov rcx, r10
    rcx = v5344;

    // 0x1410164cd: shr rcx, 0x3c
    rcx = t113;

    // 0x1410164d1: mov r11, r10
    r11 = v5344;

    // 0x1410164d4: shr r11, 0x20
    r11 = t114;

    // 0x1410164d8: shr r11, cl
    r11 = t115;

    // 0x1410164e5: add rdi, r8
    rdi = t116;

    // 0x1410164e8: xor r11, r10
    r11 = t117;

    // 0x1410164eb: imul r11, r9
    r11 = t118;

    // 0x1410164ef: xor r11, rsi
    r11 = t119;

    // 0x1410164fc: xor r8, r11
    r8 = t120;

    // 0x141016509: mov r10, r14
    r10 = v5224;

    // 0x14101650c: xor r10, r9
    r10 = t121;

    // 0x14101650f: imul r10, r9
    r10 = t122;

    // 0x141016513: mov rcx, r10
    rcx = v5421;

    // 0x141016516: shr rcx, 0x3c
    rcx = t123;

    // 0x14101651a: mov r11, r10
    r11 = v5421;

    // 0x14101651d: shr r11, 0x20
    r11 = t124;

    // 0x141016521: shr r11, cl
    r11 = t125;

    // 0x141016524: xor r11, r10
    r11 = t126;

    // 0x141016527: imul r11, r9
    r11 = t127;

    // 0x14101652b: xor r11, rsi
    r11 = t128;

    // 0x141016538: xor rcx, r11
    rcx = t129;

    // 0x141016542: add r13, r11
    r13 = v5477;

    // 0x141016545: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3257;

    // 0x14101655a: or rcx, r8
    rcx = t130;

    // 0x14101655d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4367;

    // 0x141016565: sete bl
    rbx = t131;

    // 0x141016572: mov r9, r14
    r9 = v5224;

    // 0x141016575: xor r9, r8
    r9 = t132;

    // 0x141016578: imul r9, r8
    r9 = t133;

    // 0x14101657c: mov rcx, r9
    rcx = v5548;

    // 0x14101657f: shr rcx, 0x3c
    rcx = t134;

    // 0x141016583: mov r10, r9
    r10 = v5548;

    // 0x141016586: shr r10, 0x20
    r10 = t135;

    // 0x14101658a: shr r10, cl
    r10 = t136;

    // 0x141016597: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4081;

    // 0x14101659f: xor r10, r9
    r10 = t137;

    // 0x1410165a2: imul r10, r8
    r10 = t138;

    // 0x1410165a6: xor r10, rsi
    r10 = t139;

    // 0x1410165b8: sete cl
    rcx = t140;

    // 0x1410165bb: mov rdx, rcx
    rdx = v5627;

    // 0x1410165c8: mov r8, r14
    r8 = v5224;

    // 0x1410165cb: xor r8, rax
    r8 = t141;

    // 0x1410165ce: imul r8, rax
    r8 = t142;

    // 0x1410165d2: mov rcx, r8
    rcx = v5642;

    // 0x1410165d5: shr rcx, 0x3c
    rcx = t143;

    // 0x1410165d9: mov rsi, r8
    rsi = v5642;

    // 0x1410165dc: shr rsi, 0x20
    rsi = t144;

    // 0x1410165e0: shr rsi, cl
    rsi = t145;

    // 0x1410165e3: and edx, ebx
    rdx = t146;

    // 0x1410165e9: xor rsi, r8
    rsi = t147;

    // 0x1410165ec: imul rsi, rax
    rsi = t148;

    // 0x1410165fa: mov r8, r14
    r8 = v5224;

    // 0x1410165fd: xor r8, rax
    r8 = t149;

    // 0x141016600: imul r8, rax
    r8 = t150;

    // 0x141016604: mov rcx, r8
    rcx = v5712;

    // 0x141016607: shr rcx, 0x3c
    rcx = t151;

    // 0x14101660b: mov r9, r8
    r9 = v5712;

    // 0x14101660e: shr r9, 0x20
    r9 = t152;

    // 0x141016612: shr r9, cl
    r9 = t153;

    // 0x141016615: xor r9, r8
    r9 = t154;

    // 0x141016618: imul r9, rax
    r9 = t155;

    // 0x14101661c: xor r9, rsi
    r9 = t156;

    // 0x141016629: xor rax, r9
    rax = t157;

    // 0x14101662c: mov rbx, rax
    rbx = v5761;

    // 0x141016640: mov r9, r14
    r9 = v5224;

    // 0x141016643: xor r9, r8
    r9 = t158;

    // 0x141016646: imul r9, r8
    r9 = t159;

    // 0x14101664a: mov rcx, r9
    rcx = v5792;

    // 0x14101664d: shr rcx, 0x3c
    rcx = t160;

    // 0x141016651: mov rax, r9
    rax = v5792;

    // 0x141016654: shr rax, 0x20
    rax = t161;

    // 0x141016658: shr rax, cl
    rax = t162;

    // 0x14101665b: xor rax, r9
    rax = t163;

    // 0x14101665e: imul rax, r8
    rax = t164;

    // 0x141016662: xor rax, rsi
    rax = t165;

    // 0x14101666f: mov r9, r14
    r9 = v5224;

    // 0x141016672: xor r9, r8
    r9 = t166;

    // 0x141016675: imul r9, r8
    r9 = t167;

    // 0x141016679: mov rcx, r9
    rcx = v5850;

    // 0x14101667c: shr rcx, 0x3c
    rcx = t168;

    // 0x141016680: mov r10, r9
    r10 = v5850;

    // 0x141016683: shr r10, 0x20
    r10 = t169;

    // 0x141016687: shr r10, cl
    r10 = t170;

    // 0x141016694: xor rcx, rax
    rcx = t171;

    // 0x141016697: mov r12, rcx
    r12 = v5881;

    // 0x1410166a1: xor r10, r9
    r10 = t172;

    // 0x1410166a4: imul r10, r8
    r10 = t173;

    // 0x1410166a8: xor r10, rsi
    r10 = t174;

    // 0x1410166b5: xor rax, r10
    rax = t175;

    // 0x1410166b8: mov r8, rax
    r8 = v5921;

    // 0x1410166c2: imul rdi, rdx
    rdi = t176;

    // 0x1410166c6: mov r10, qword ptr [rbp - 0x38]
    r10 = v2865;

    // 0x1410166da: sub rdx, rdi
    rdx = t177;

    // 0x1410166e8: mov rcx, r12
    rcx = v5888;

    // 0x1410166eb: or rcx, rbx
    rcx = t178;

    // 0x1410166f1: or rcx, r8
    rcx = t179;

    // 0x1410166f4: mov rax, qword ptr [rbp - 0x18]
    rax = v5032;

    // 0x1410166f8: mov rax, qword ptr [rax + r11]
    rax = v4977;

    // 0x141016700: sete r12b
    r12 = t180;

    // 0x14101670e: xor r14, rax
    r14 = t181;

    // 0x141016711: imul r14, rax
    r14 = t182;

    // 0x141016715: mov rcx, r14
    rcx = v6032;

    // 0x141016718: shr rcx, 0x3c
    rcx = t183;

    // 0x14101671c: mov r9, r14
    r9 = v6032;

    // 0x14101671f: shr r9, 0x20
    r9 = t184;

    // 0x141016723: shr r9, cl
    r9 = t185;

    // 0x141016726: mov r11, qword ptr [r15 + r13]
    r11 = v4977;

    // 0x14101672a: xor r9, r14
    r9 = t186;

    // 0x14101672d: imul r9, rax
    r9 = t187;

    // 0x141016731: xor r9, rsi
    r9 = t188;

    // 0x14101673b: add rdx, rdi
    rdx = v5941;

    // 0x14101673e: mov rdi, r9
    rdi = v6074;

    // 0x141016741: sub rdi, rdx
    rdi = t189;

    // 0x14101674e: mov r9, r11
    r9 = v6061;

    // 0x141016751: xor r9, r8
    r9 = t190;

    // 0x141016754: imul r9, r8
    r9 = t191;

    // 0x141016758: mov rcx, r9
    rcx = v6121;

    // 0x14101675b: shr rcx, 0x3c
    rcx = t192;

    // 0x14101675f: mov rsi, r9
    rsi = v6121;

    // 0x141016762: shr rsi, 0x20
    rsi = t193;

    // 0x141016766: shr rsi, cl
    rsi = t194;

    // 0x141016773: add rax, rdi
    rax = t195;

    // 0x141016776: mov r14, rax
    r14 = v6152;

    // 0x141016779: xor rsi, r9
    rsi = t196;

    // 0x14101677c: imul rsi, r8
    rsi = t197;

    // 0x14101678a: mov r8, r11
    r8 = v6061;

    // 0x14101678d: xor r8, rdi
    r8 = t198;

    // 0x141016790: imul r8, rdi
    r8 = t199;

    // 0x141016794: mov rcx, r8
    rcx = v6184;

    // 0x141016797: shr rcx, 0x3c
    rcx = t200;

    // 0x14101679b: mov r9, r8
    r9 = v6184;

    // 0x14101679e: shr r9, 0x20
    r9 = t201;

    // 0x1410167a2: shr r9, cl
    r9 = t202;

    // 0x1410167a5: xor r9, r8
    r9 = t203;

    // 0x1410167a8: imul r9, rdi
    r9 = t204;

    // 0x1410167ac: xor r9, rsi
    r9 = t205;

    // 0x1410167b9: xor rax, r9
    rax = t206;

    // 0x1410167bc: mov rbx, rax
    rbx = v6233;

    // 0x1410167d0: mov r8, r11
    r8 = v6061;

    // 0x1410167d3: xor r8, rdi
    r8 = t207;

    // 0x1410167d6: imul r8, rdi
    r8 = t208;

    // 0x1410167da: mov rcx, r8
    rcx = v6264;

    // 0x1410167dd: shr rcx, 0x3c
    rcx = t209;

    // 0x1410167e1: mov r9, r8
    r9 = v6264;

    // 0x1410167e4: shr r9, 0x20
    r9 = t210;

    // 0x1410167e8: shr r9, cl
    r9 = t211;

    // 0x1410167eb: xor r9, r8
    r9 = t212;

    // 0x1410167ee: imul r9, rdi
    r9 = t213;

    // 0x1410167f2: xor r9, rsi
    r9 = t214;

    // 0x1410167ff: xor rdi, r9
    rdi = t215;

    // 0x141016809: mov rax, r10
    rax = v5945;

    // 0x141016813: mov r8, rdx
    r8 = v6092;

    // 0x141016816: neg r8
    r8 = t216;

    // 0x14101681d: mov rcx, rbx
    rcx = v6240;

    // 0x141016820: or rcx, rdi
    rcx = t217;

    // 0x141016823: sete bl
    rbx = t218;

    // 0x141016830: mov r9, r11
    r9 = v6061;

    // 0x141016833: xor r9, rdi
    r9 = t219;

    // 0x141016836: imul r9, rdi
    r9 = t220;

    // 0x14101683a: mov rcx, r9
    rcx = v6387;

    // 0x14101683d: shr rcx, 0x3c
    rcx = t221;

    // 0x141016841: mov r10, r9
    r10 = v6387;

    // 0x141016844: shr r10, 0x20
    r10 = t222;

    // 0x141016848: shr r10, cl
    r10 = t223;

    // 0x14101684b: xor r10, r9
    r10 = t224;

    // 0x14101684e: imul r10, rdi
    r10 = t225;

    // 0x141016852: and bl, al
    rbx = t226;

    // 0x141016854: xor r10, rsi
    r10 = t227;

    // 0x141016863: xor rax, r10
    rax = t228;

    // 0x14101686d: sete cl
    rcx = t229;

    // 0x141016870: mov r10, rcx
    r10 = v6468;

    // 0x14101687d: mov r9, r11
    r9 = v6061;

    // 0x141016880: xor r9, rdi
    r9 = t230;

    // 0x141016883: imul r9, rdi
    r9 = t231;

    // 0x141016887: mov rcx, r9
    rcx = v6483;

    // 0x14101688a: shr rcx, 0x3c
    rcx = t232;

    // 0x14101688e: mov rax, r9
    rax = v6483;

    // 0x141016891: shr rax, 0x20
    rax = t233;

    // 0x141016895: shr rax, cl
    rax = t234;

    // 0x1410168a2: xor rax, r9
    rax = t235;

    // 0x1410168a5: imul rax, rdi
    rax = t236;

    // 0x1410168a9: xor rax, rsi
    rax = t237;

    // 0x1410168b3: mov rsi, r8
    rsi = v6353;

    // 0x1410168bd: sub rsi, r14
    rsi = v6561;

    // 0x1410168ca: add r12, rsi
    r12 = t238;

    // 0x1410168cd: add r12, rax
    r12 = t239;

    // 0x1410168de: mov r10, r11
    r10 = v6061;

    // 0x1410168e1: xor r10, rdi
    r10 = t240;

    // 0x1410168e4: imul r10, rdi
    r10 = t241;

    // 0x1410168e8: mov rcx, r10
    rcx = v6615;

    // 0x1410168eb: shr rcx, 0x3c
    rcx = t242;

    // 0x1410168ef: mov rbx, r10
    rbx = v6615;

    // 0x1410168f2: shr rbx, 0x20
    rbx = t243;

    // 0x1410168f6: shr rbx, cl
    rbx = t244;

    // 0x1410168f9: sub r8, r14
    r8 = v6353;

    // 0x1410168fc: sub r8, r12
    r8 = v6644;

    // 0x1410168ff: xor rbx, r10
    rbx = t245;

    // 0x141016902: imul rbx, rdi
    rbx = t246;

    // 0x141016910: mov r10, r11
    r10 = v6061;

    // 0x141016913: mov r14, r11
    r14 = v6061;

    // 0x141016916: xor r10, rdi
    r10 = t247;

    // 0x141016919: imul r10, rdi
    r10 = t248;

    // 0x14101691d: mov rcx, r10
    rcx = v6684;

    // 0x141016920: shr rcx, 0x3c
    rcx = t249;

    // 0x141016924: mov r11, r10
    r11 = v6684;

    // 0x141016927: shr r11, 0x20
    r11 = t250;

    // 0x14101692b: shr r11, cl
    r11 = t251;

    // 0x14101692e: xor r11, r10
    r11 = t252;

    // 0x141016931: imul r11, rdi
    r11 = t253;

    // 0x141016935: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3257;

    // 0x141016948: add r9, r8
    r9 = t254;

    // 0x141016956: xor rbx, r11
    rbx = t255;

    // 0x141016968: sete al
    rax = t256;

    // 0x14101696b: mov r10d, eax
    r10 = t257;

    // 0x14101697e: mov rax, r14
    rax = v6675;

    // 0x141016981: xor r14, rbx
    r14 = t258;

    // 0x141016984: imul r14, rbx
    r14 = t259;

    // 0x141016988: mov rcx, r14
    rcx = v6809;

    // 0x14101698b: shr rcx, 0x3c
    rcx = t260;

    // 0x14101698f: mov r15, r14
    r15 = v6809;

    // 0x141016992: shr r15, 0x20
    r15 = t261;

    // 0x141016996: shr r15, cl
    r15 = t262;

    // 0x141016999: xor r15, r14
    r15 = t263;

    // 0x14101699c: imul r15, rbx
    r15 = t264;

    // 0x1410169a0: xor r15, r11
    r15 = t265;

    // 0x1410169b2: sete bl
    rbx = t266;

    // 0x1410169b5: mov r14d, ebx
    r14 = t267;

    // 0x1410169c8: mov r13, rax
    r13 = v6800;

    // 0x1410169cf: xor r13, rbx
    r13 = t268;

    // 0x1410169d2: imul r13, rbx
    r13 = t269;

    // 0x1410169d6: mov rcx, r13
    rcx = v6907;

    // 0x1410169d9: shr rcx, 0x3c
    rcx = t270;

    // 0x1410169dd: mov r15, r13
    r15 = v6907;

    // 0x1410169e0: shr r15, 0x20
    r15 = t271;

    // 0x1410169e4: shr r15, cl
    r15 = t272;

    // 0x1410169e7: xor r15, r13
    r15 = t273;

    // 0x1410169ea: imul r15, rbx
    r15 = t274;

    // 0x1410169ee: mov ebx, r10d
    rbx = t257;

    // 0x1410169f1: and bl, r14b
    rbx = t275;

    // 0x1410169f4: and bl, dil
    rbx = t276;

    // 0x1410169f7: mov r10, rdi
    r10 = v6724;

    // 0x1410169fa: xor r15, r11
    r15 = t277;

    // 0x141016a0c: sete dil
    rdi = t278;

    // 0x141016a20: xor rax, r15
    rax = t279;

    // 0x141016a23: imul rax, r15
    rax = t280;

    // 0x141016a27: mov rcx, rax
    rcx = v7007;

    // 0x141016a2a: shr rcx, 0x3c
    rcx = t281;

    // 0x141016a2e: mov r13, rax
    r13 = v7007;

    // 0x141016a31: shr r13, 0x20
    r13 = t282;

    // 0x141016a35: shr r13, cl
    r13 = t283;

    // 0x141016a38: xor r13, rax
    r13 = t284;

    // 0x141016a3b: imul r13, r15
    r13 = t285;

    // 0x141016a3f: xor r13, r11
    r13 = t286;

    // 0x141016a42: sub rsi, r9
    rsi = v6574;

    // 0x141016a45: add rsi, r13
    rsi = t287;

    // 0x141016a48: sub rsi, r12
    rsi = v7062;

    // 0x141016a55: add r11, rsi
    r11 = t288;

    // 0x141016a62: mov r14, qword ptr [rbp - 0x50]
    r14 = v3548;

    // 0x141016a66: xor r14, rax
    r14 = t289;

    // 0x141016a69: imul r14, rax
    r14 = t290;

    // 0x141016a6d: mov rcx, r14
    rcx = v7099;

    // 0x141016a70: shr rcx, 0x3c
    rcx = t291;

    // 0x141016a74: mov rsi, r14
    rsi = v7099;

    // 0x141016a77: shr rsi, 0x20
    rsi = t292;

    // 0x141016a7b: shr rsi, cl
    rsi = t293;

    // 0x141016a7e: xor rsi, r14
    rsi = t294;

    // 0x141016a81: imul rsi, rax
    rsi = t295;

    // 0x141016a85: xor rsi, qword ptr [rbp - 0x78]
    rsi = t296;

    // 0x141016a89: sub r8, r9
    r8 = v6652;

    // 0x141016a8c: add r8, rsi
    r8 = t297;

    // 0x141016a98: mov rbx, rax
    rbx = v7164;

    // 0x141016a9f: sub r8, r11
    r8 = v7154;

    // 0x141016aac: add rax, r8
    rax = t298;

    // 0x141016aaf: add rdx, qword ptr [rbp - 0x130]
    rdx = t299;

    // 0x141016ab6: add rdx, qword ptr [rbp - 0xa0]
    rdx = v7206;

    // 0x141016abd: add rdx, r12
    rdx = v7214;

    // 0x141016ac0: add rdx, r9
    rdx = v7222;

    // 0x141016ac3: add rdx, r11
    rdx = v7230;

    // 0x141016ad0: add rsi, rdx
    rsi = t300;

    // 0x141016ad3: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3843;

    // 0x141016ade: mov rdi, rcx
    rdi = v7258;

    // 0x141016ae5: add rsi, rax
    rsi = v7248;

    // 0x141016aec: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3002;

    // 0x141016af3: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3054;

    // 0x141016af7: sub rcx, rdx
    rcx = t301;

    // 0x141016afa: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6514;

    // 0x141016afe: or rsi, qword ptr [rbp - 0x10]
    rsi = v6333;

    // 0x141016b09: mov rax, qword ptr [rbp - 0x70]
    rax = v5672;

    // 0x141016b0d: or rax, qword ptr [rbp - 0x58]
    rax = v7333;

    // 0x141016b11: or rax, rsi
    rax = v7335;

    // 0x141016b1b: imul rcx, rax
    rcx = t302;

    // 0x141016b1f: add rcx, rdx
    rcx = t303;

    // 0x141016b2c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2807;

    // 0x141016b33: sub rax, rcx
    rax = t304;

    // 0x141016b40: add rdx, rax
    rdx = t305;

    // 0x141016b48: add rdx, rcx
    rdx = v7364;

    // 0x141016b4d: mov r10, rsi
    r10 = v7374;

    // 0x141016b56: mov r14, qword ptr [rbp - 0x68]
    r14 = v6008;

    // 0x141016b5a: shr r14, cl
    r14 = t306;

    // 0x141016b5d: sub r14, rdx
    r14 = t307;

    // 0x141016b60: or rdi, rbx
    rdi = v7175;

    // 0x141016b6b: add r14, rdx
    r14 = v7405;

    // 0x141016b6e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2865;

    // 0x141016b75: mov r11, rcx
    r11 = v7481;

    // 0x141016b7c: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3015;

    // 0x141016b91: mov rax, r11
    rax = v7503;

    // 0x141016b97: mov r9, rax
    r9 = v7511;

    // 0x141016ba8: add rdx, rax
    rdx = v7520;

    // 0x141016bab: mov r8, qword ptr [rbp - 0x160]
    r8 = v3028;

    // 0x141016bba: add rsi, rdx
    rsi = v7524;

    // 0x141016bbd: add r9, rdi
    r9 = v7501;

    // 0x141016bcd: mov rax, rdi
    rax = v7501;

    // 0x141016bd3: mov rbx, rax
    rbx = v7570;

    // 0x141016be4: add rdx, rax
    rdx = v7579;

    // 0x141016beb: add r15, rdx
    r15 = v7583;

    // 0x141016c06: mov rax, r11
    rax = v7503;

    // 0x141016c0c: mov r11, rax
    r11 = v7613;

    // 0x141016c0f: add rdx, r12
    rdx = v7605;

    // 0x141016c16: add rcx, rdx
    rcx = v7620;

    // 0x141016c19: add rbx, rax
    rbx = v7613;

    // 0x141016c1f: mov rax, qword ptr [rbp - 0x10]
    rax = v6333;

    // 0x141016c2b: add r9, rbx
    r9 = v7662;

    // 0x141016c49: mov rax, rdi
    rax = v7501;

    // 0x141016c4f: add rdx, r12
    rdx = v7684;

    // 0x141016c56: add r8, rdx
    r8 = v7697;

    // 0x141016c59: sub r11, rbx
    r11 = v7618;

    // 0x141016c5c: sbb rcx, r15
    rcx = v7632;

    // 0x141016c5f: add rax, r11
    rax = v7717;

    // 0x141016c65: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6514;

    // 0x141016c71: add r9, rax
    r9 = v7755;

    // 0x141016c77: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5203;

    // 0x141016c7e: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5493;

    // 0x141016c90: sub r11, rax
    r11 = v7717;

    // 0x141016c93: sbb rcx, r8
    rcx = v7725;

    // 0x141016c96: mov edi, dword ptr [rbp - 0x108]
    rdi = t308;

    // 0x141016c9c: and edi, dword ptr [rbp - 0x104]
    rdi = t309;

    // 0x141016ca2: mov rax, qword ptr [rbp - 0x80]
    rax = v3257;

    // 0x141016ca6: mov edx, dword ptr [rbp - 0x10c]
    rdx = t310;

    // 0x141016cb7: mov rdi, rax
    rdi = v7819;

    // 0x141016cba: mov rax, qword ptr [rbp - 0x90]
    rax = v3818;

    // 0x141016ccd: mov rdi, rax
    rdi = v7874;

    // 0x141016cde: or rcx, rdx
    rcx = v7895;

    // 0x141016ce1: add rax, r9
    rax = v7759;

    // 0x141016ce7: mov r9, qword ptr [rbp - 0x150]
    r9 = v5921;

    // 0x141016cee: or r9, qword ptr [rbp - 0xa8]
    r9 = t311;

    // 0x141016d03: mov r8, qword ptr [rbp - 0x168]
    r8 = v2792;

    // 0x141016d0a: imul rdi, r8
    rdi = t312;

    // 0x141016d0e: mov rdx, r10
    rdx = v7415;

    // 0x141016d1e: mov r15, qword ptr [rbp - 0xf8]
    r15 = v2835;

    // 0x141016d28: or r9, qword ptr [rbp - 0xb0]
    r9 = t313;

    // 0x141016d2f: setne bl
    rbx = t314;

    // 0x141016d32: or bl, r15b
    rbx = t315;

    // 0x141016d35: and bl, r10b
    rbx = t316;

    // 0x141016d38: mov r9, qword ptr [rbp - 0x138]
    r9 = v6450;

    // 0x141016d3f: or r9, qword ptr [rbp - 0x140]
    r9 = t317;

    // 0x141016d46: or r9, qword ptr [rbp - 0x148]
    r9 = t318;

    // 0x141016d4d: mov r10, qword ptr [rbp - 0xe8]
    r10 = v2673;

    // 0x141016d54: mov r9, qword ptr [rbp - 0x78]
    r9 = v7282;

    // 0x141016d67: setne al
    rax = t319;

    // 0x141016d6a: or al, r15b
    rax = t320;

    // 0x141016d6d: movzx ecx, al
    rcx = t321;

    // 0x141016d70: movzx eax, bl
    rax = t322;

    // 0x141016d73: and eax, ecx
    rax = t323;

    // 0x141016d79: mov rcx, rax
    rcx = v8079;

    // 0x141016d7c: mov rax, qword ptr [rbp - 0x20]
    rax = v6745;

    // 0x141016d80: or rcx, rax
    rcx = v8097;

    // 0x141016d83: imul r8, rcx
    r8 = t324;

    // 0x141016d94: imul r9, r8
    r9 = t325;

    // 0x141016d98: add r9, rdi
    r9 = t326;

    // 0x141016d9b: imul r8, rsi
    r8 = t327;

    // 0x141016d9f: add r8, qword ptr [rbp - 0x170]
    r8 = t328;

    // 0x141016da6: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7449;

    // 0x141016dae: add r8, r9
    r8 = v8125;

    // 0x141016db5: or r15, rdx
    r15 = v7965;

    // 0x141016db8: or r15, rax
    r15 = v8170;

    // 0x141016dbb: or r15, qword ptr [rbp - 0x50]
    r15 = v8177;

    // 0x141016dbf: or r15, qword ptr [rbp - 0xa0]
    r15 = v8184;

    // 0x141016dd4: mov r14, qword ptr [rbp - 0x178]
    r14 = v3080;

    // 0x141016ddb: imul rsi, r14
    rsi = t329;

    // 0x141016ddf: imul rcx, r14
    rcx = t330;

    // 0x141016df1: imul rdx, rcx
    rdx = t331;

    // 0x141016df5: add rdx, rsi
    rdx = t332;

    // 0x141016df8: imul r14, r9
    r14 = t333;

    // 0x141016dfc: mov r11, qword ptr [rbp - 0x68]
    r11 = v6008;

    // 0x141016e00: mov r9, r11
    r9 = v8232;

    // 0x141016e03: mov r12, qword ptr [rbp - 0x180]
    r12 = v3134;

    // 0x141016e0a: or r9, r12
    r9 = t334;

    // 0x141016e0d: lea rsi, [r11 + r12]
    rsi = t335;

    // 0x141016e11: mov r10, rsi
    r10 = v8245;

    // 0x141016e14: sub rsi, r9
    rsi = t336;

    // 0x141016e17: mov rax, qword ptr [rbp - 0x88]
    rax = v3041;

    // 0x141016e1e: mov r9, qword ptr [rbp - 0x18]
    r9 = v6800;

    // 0x141016e22: sub rax, r9
    rax = t337;

    // 0x141016e25: mov r13, qword ptr [rbp - 0x60]
    r13 = v7258;

    // 0x141016e29: or r15, r13
    r15 = v8191;

    // 0x141016e33: imul rax, r15
    rax = v8261;

    // 0x141016e37: add rax, r9
    rax = t338;

    // 0x141016e41: mov r15, r9
    r15 = v8259;

    // 0x141016e44: mov r9, r11
    r9 = v8232;

    // 0x141016e51: and r9, r8
    r9 = t339;

    // 0x141016e54: and r10, r8
    r10 = t340;

    // 0x141016e57: shr r11, 0x22
    r11 = t341;

    // 0x141016e5b: mov rax, r12
    rax = v8236;

    // 0x141016e5e: shr rax, 0x22
    rax = t342;

    // 0x141016e62: mov ebx, r11d
    rbx = t343;

    // 0x141016e65: or ebx, eax
    rbx = t344;

    // 0x141016e6a: adc r11d, eax
    r11 = t345;

    // 0x141016e6d: and rsi, r8
    rsi = t346;

    // 0x141016e73: sbb r11d, ebx
    r11 = t347;

    // 0x141016e80: imul rcx, rax
    rcx = t348;

    // 0x141016e84: add rsi, r14
    rsi = t349;

    // 0x141016e87: shl r11, 0x22
    r11 = t350;

    // 0x141016e8b: add rsi, r11
    rsi = t351;

    // 0x141016e8e: add rsi, rcx
    rsi = t352;

    // 0x141016e95: add rsi, rdx
    rsi = v8220;

    // 0x141016ea2: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3093;

    // 0x141016ebb: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4914;

    // 0x141016ec2: sub r9, r8
    r9 = t353;

    // 0x141016ecf: mov rbx, r15
    rbx = v8312;

    // 0x141016ed2: xor rbx, r11
    rbx = t354;

    // 0x141016ed5: imul rbx, r11
    rbx = t355;

    // 0x141016ed9: mov rcx, rbx
    rcx = v8484;

    // 0x141016edc: shr rcx, 0x3c
    rcx = t356;

    // 0x141016ee0: mov r10, rbx
    r10 = v8484;

    // 0x141016ee3: shr r10, 0x20
    r10 = t357;

    // 0x141016ee7: shr r10, cl
    r10 = t358;

    // 0x141016eea: imul r9, qword ptr [rbp - 0x70]
    r9 = t359;

    // 0x141016eef: add r9, r8
    r9 = t360;

    // 0x141016ef2: xor r10, rbx
    r10 = t361;

    // 0x141016ef5: imul r10, r11
    r10 = t362;

    // 0x141016f03: xor r15, r11
    r15 = t363;

    // 0x141016f06: imul r15, r11
    r15 = t364;

    // 0x141016f0a: mov rcx, r15
    rcx = v8545;

    // 0x141016f0d: shr rcx, 0x3c
    rcx = t365;

    // 0x141016f11: mov r14, r15
    r14 = v8545;

    // 0x141016f14: shr r14, 0x20
    r14 = t366;

    // 0x141016f18: shr r14, cl
    r14 = t367;

    // 0x141016f1b: xor r14, r15
    r14 = t368;

    // 0x141016f1e: imul r14, r11
    r14 = t369;

    // 0x141016f22: xor r14, r10
    r14 = t370;

    // 0x141016f2f: xor rcx, r14
    rcx = t371;

    // 0x141016f3c: imul r10, rcx
    r10 = t372;

    // 0x141016f40: sub rdx, r9
    rdx = t373;

    // 0x141016f48: sub rdi, r9
    rdi = t373;

    // 0x141016f4b: sub rdi, rdx
    rdi = v8619;

    // 0x141016f53: sub r10, r9
    r10 = t374;

    // 0x141016f56: sub r10, rdx
    r10 = v8639;

    // 0x141016f59: sub r10, rdi
    r10 = v8647;

    // 0x141016f66: add rcx, r10
    rcx = t375;

    // 0x141016f69: mov rax, qword ptr [rbp - 0x40]
    rax = v3281;

    // 0x141016f6d: sub rax, r9
    rax = t373;

    // 0x141016f70: add r9, rdx
    r9 = v8517;

    // 0x141016f73: sub rax, rdx
    rax = v8675;

    // 0x141016f76: add r9, rdi
    r9 = v8683;

    // 0x141016f79: sub rax, rdi
    rax = v8691;

    // 0x141016f81: add r9, rcx
    r9 = v8699;

    // 0x141016f84: sub rax, rcx
    rax = v8707;

    // 0x141016f87: mov rcx, r13
    rcx = v8269;

    // 0x141016f8a: or rcx, qword ptr [rbp - 0x20]
    rcx = v6745;

    // 0x141016f8e: or rcx, qword ptr [rbp - 0x50]
    rcx = v7164;

    // 0x141016f96: add rax, r9
    rax = v8719;

    // 0x141016f9d: or rcx, qword ptr [rbp - 0x28]
    rcx = v8079;

    // 0x141016fab: imul rax, rcx
    rax = t376;

    // 0x141016fb9: add r14, rax
    r14 = t377;

    // 0x141016fbc: imul r14, qword ptr [rbp - 0x118]
    r14 = t378;

    // 0x141016fce: imul rax, qword ptr [rbp - 0xf8]
    rax = v8801;

    // 0x141016fe3: imul rcx, r12
    rcx = v8236;

    // 0x141016feb: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7481;

    // 0x141016fef: mov r10, rdi
    r10 = v8832;

    // 0x141016ff2: mov r9, qword ptr [rbp - 0x188]
    r9 = v3147;

    // 0x141017007: mov rax, r10
    rax = v8838;

    // 0x14101700d: mov rcx, rax
    rcx = v8846;

    // 0x14101701e: add rdx, rax
    rdx = v8855;

    // 0x141017021: mov rbx, qword ptr [rbp - 0x128]
    rbx = v3160;

    // 0x141017030: add r15, rdx
    r15 = v8859;

    // 0x141017033: mov rax, r9
    rax = v8836;

    // 0x141017036: add rcx, r9
    rcx = v8836;

    // 0x141017046: mov r8, rax
    r8 = v8885;

    // 0x14101704c: mov r11, rax
    r11 = v8907;

    // 0x14101705d: add rdx, rax
    rdx = v8916;

    // 0x141017064: add r9, rdx
    r9 = v8920;

    // 0x14101707f: mov rax, r10
    rax = v8838;

    // 0x141017085: mov r10, rax
    r10 = v8950;

    // 0x141017088: add rdx, r12
    rdx = v8942;

    // 0x14101708f: add rdi, rdx
    rdi = v8957;

    // 0x141017092: add r11, rax
    r11 = v8950;

    // 0x141017098: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v2673;

    // 0x14101709f: mov rax, qword ptr [rbp - 0x88]
    rax = v8293;

    // 0x1410170aa: mov rax, qword ptr [rbp - 0x10]
    rax = v6333;

    // 0x1410170b6: add rcx, r11
    rcx = v9014;

    // 0x1410170d4: mov rax, r8
    rax = v8905;

    // 0x1410170da: add rdx, r12
    rdx = v9036;

    // 0x1410170dd: mov r12, qword ptr [rbp - 0x128]
    r12 = v3160;

    // 0x1410170e8: add r12, rdx
    r12 = v9049;

    // 0x1410170eb: sub r10, r11
    r10 = v8955;

    // 0x1410170ee: sbb rdi, r9
    rdi = v8969;

    // 0x1410170f1: add rax, r10
    rax = v9071;

    // 0x1410170f7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6514;

    // 0x141017103: add rcx, rax
    rcx = v9109;

    // 0x141017110: sub r10, rax
    r10 = v9071;

    // 0x141017113: sbb rdi, r12
    rdi = v9079;

    // 0x141017116: mov rax, qword ptr [rbp - 0x40]
    rax = v8755;

    // 0x141017121: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7874;

    // 0x141017128: mov rax, rsi
    rax = v9169;

    // 0x141017139: or rdi, rdx
    rdi = v9174;

    // 0x14101713c: add rax, rcx
    rax = v9113;

    // 0x141017146: mov rax, qword ptr [rbp - 0x28]
    rax = v8817;

    // 0x141017151: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3173;

    // 0x141017158: mov rax, rcx
    rax = v9240;

    // 0x14101715e: mov al, dl
    rax = t379;

    // 0x141017160: sub rcx, rax
    rcx = t380;

    // 0x141017163: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7342;

    // 0x14101716a: or rdx, qword ptr [rbp - 0x20]
    rdx = v9256;

    // 0x14101716e: imul rdx, rcx
    rdx = t381;

    // 0x141017172: add rdx, rax
    rdx = t382;

    // 0x141017175: mov rax, qword ptr [rbp - 0x18]
    rax = v6800;

    // 0x141017179: sub rax, rdx
    rax = t383;

    // 0x141017181: add rax, rdx
    rax = v9269;

    // 0x141017188: mov r12, qword ptr [rbp - 0x38]
    r12 = v7481;

    // 0x14101718c: mov r8, r12
    r8 = v9310;

    // 0x14101718f: mov r15, qword ptr [rbp - 0x198]
    r15 = v3186;

    // 0x1410171b2: mov rax, r12
    rax = v9316;

    // 0x1410171b8: mov rcx, rax
    rcx = v9330;

    // 0x1410171bb: add rdx, rsi
    rdx = v9322;

    // 0x1410171be: mov r13, qword ptr [rbp - 0x1a0]
    r13 = v3199;

    // 0x1410171cd: add r11, rdx
    r11 = v9337;

    // 0x1410171d0: add rcx, r15
    rcx = v9314;

    // 0x1410171e0: mov rax, r15
    rax = v9314;

    // 0x1410171e6: mov r10, rax
    r10 = v9383;

    // 0x1410171f7: add rdx, rax
    rdx = v9392;

    // 0x1410171fe: add rbx, rdx
    rbx = v9396;

    // 0x141017219: mov rax, r12
    rax = v9316;

    // 0x14101721f: mov rsi, rax
    rsi = v9426;

    // 0x141017222: add rdx, r14
    rdx = v9418;

    // 0x141017229: add r8, rdx
    r8 = v9433;

    // 0x14101722c: add r10, rax
    r10 = v9426;

    // 0x141017232: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x141017239: mov rax, qword ptr [rbp - 0x40]
    rax = v9200;

    // 0x141017245: mov rax, qword ptr [rbp - 0x10]
    rax = v6333;

    // 0x141017251: add rcx, r10
    rcx = v9490;

    // 0x14101726f: mov rax, r15
    rax = v9314;

    // 0x141017275: add rdx, r9
    rdx = v9512;

    // 0x141017278: mov r9, r13
    r9 = v9345;

    // 0x14101727f: add r9, rdx
    r9 = v9525;

    // 0x141017282: sub rsi, r10
    rsi = v9431;

    // 0x141017285: sbb r8, rbx
    r8 = v9445;

    // 0x141017288: add rax, rsi
    rax = v9547;

    // 0x14101728e: mov r10, qword ptr [rbp - 0x30]
    r10 = v6514;

    // 0x14101729a: add rcx, rax
    rcx = v9585;

    // 0x1410172a8: sub rsi, rax
    rsi = v9547;

    // 0x1410172ab: sbb r8, r9
    r8 = v9555;

    // 0x1410172ae: mov rax, qword ptr [rbp - 0x18]
    rax = v9291;

    // 0x1410172ba: mov rax, qword ptr [rbp - 0x90]
    rax = v7874;

    // 0x1410172c9: add rsi, rcx
    rsi = v9589;

    // 0x1410172e9: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3067;

    // 0x1410172f3: add rcx, qword ptr [rbp - 0xd0]
    rcx = t384;

    // 0x1410172fa: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6333;

    // 0x141017302: mov rax, qword ptr [rbp - 0xc0]
    rax = v6543;

    // 0x141017309: sub rax, rcx
    rax = v9719;

    // 0x141017316: add rdx, rax
    rdx = t385;

    // 0x141017327: mov r9, qword ptr [rbp - 0x58]
    r9 = v5966;

    // 0x14101732f: add rax, rsi
    rax = v9695;

    // 0x141017332: sub rsi, rcx
    rsi = v9695;

    // 0x141017335: sub rsi, rdx
    rsi = v9759;

    // 0x141017345: add rcx, qword ptr [rbp - 0x130]
    rcx = v2989;

    // 0x14101734c: add rcx, rdx
    rcx = v9785;

    // 0x14101735c: mov r11, qword ptr [rbp - 0x20]
    r11 = v6745;

    // 0x141017364: add rdx, rdi
    rdx = v9803;

    // 0x14101738e: lea rdx, [r8 + rcx]
    rdx = v9850;

    // 0x141017396: sub r8, rdx
    r8 = v9846;

    // 0x1410173a3: add rsi, r8
    rsi = v9866;

    // 0x1410173aa: sub r8, rsi
    r8 = v9858;

    // 0x1410173ad: add rcx, r8
    rcx = v9850;

    // 0x1410173b4: sub r8, rcx
    r8 = v9880;

    // 0x1410173c1: add rdi, r8
    rdi = v9908;

    // 0x1410173c9: sub r8, rdi
    r8 = v9900;

    // 0x1410173cc: mov r9, r8
    r9 = v9922;

    // 0x1410173d9: add r8, r9
    r8 = v9932;

    // 0x1410173e1: add rax, rdx
    rax = v9751;

    // 0x1410173e4: add rax, rsi
    rax = v9946;

    // 0x1410173e7: add rax, rcx
    rax = v9954;

    // 0x1410173ea: add rax, rdi
    rax = v9962;

    // 0x1410173ed: add rax, r8
    rax = v9970;

    // 0x1410173fd: add rcx, qword ptr [rbp - 0x78]
    rcx = t386;

    // 0x141017408: pop rbp
    rbp = v2057;

    // 0x14039f8e3: mov rsp, r12
    rsp = v9469;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7471;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8151;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8995;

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
    r9 = v8441;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9156;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8797;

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
    rdi = v9227;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9632;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039f8f3: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t387;
    *(uint8_t*)0x7fff001fee4e = t388;
    *(uint8_t*)0x7fff001fee4d = t389;
    *(uint8_t*)0x7fff001fee4c = t390;
    *(uint8_t*)0x7fff001fee4b = t391;
    *(uint8_t*)0x7fff001fee4a = t392;
    *(uint8_t*)0x7fff001fee49 = t393;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t394;
    *(uint8_t*)0x7fff001fee76 = t395;
    *(uint8_t*)0x7fff001fee75 = t396;
    *(uint8_t*)0x7fff001fee74 = t397;
    *(uint8_t*)0x7fff001fee73 = t398;
    *(uint8_t*)0x7fff001fee72 = t399;
    *(uint8_t*)0x7fff001fee71 = t400;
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
    *(uint8_t*)0x7fff001fee97 = t401;
    *(uint8_t*)0x7fff001fee96 = t402;
    *(uint8_t*)0x7fff001fee95 = t403;
    *(uint8_t*)0x7fff001fee94 = t404;
    *(uint8_t*)0x7fff001fee93 = t405;
    *(uint8_t*)0x7fff001fee92 = t406;
    *(uint8_t*)0x7fff001fee91 = t407;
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
    *(uint8_t*)0x7fff001feecf = t408;
    *(uint8_t*)0x7fff001feece = t409;
    *(uint8_t*)0x7fff001feecd = t410;
    *(uint8_t*)0x7fff001feecc = t411;
    *(uint8_t*)0x7fff001feecb = t412;
    *(uint8_t*)0x7fff001feeca = t413;
    *(uint8_t*)0x7fff001feec9 = t414;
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
    *(uint8_t*)0x7fff001fee27 = t415;
    *(uint8_t*)0x7fff001fee26 = t416;
    *(uint8_t*)0x7fff001fee25 = t417;
    *(uint8_t*)0x7fff001fee24 = t418;
    *(uint8_t*)0x7fff001fee23 = t419;
    *(uint8_t*)0x7fff001fee22 = t420;
    *(uint8_t*)0x7fff001fee21 = t421;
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
    *(uint8_t*)0x7fff001fef2f = t422;
    *(uint8_t*)0x7fff001fef2e = t423;
    *(uint8_t*)0x7fff001fef2d = t424;
    *(uint8_t*)0x7fff001fef2c = t425;
    *(uint8_t*)0x7fff001fef2b = t426;
    *(uint8_t*)0x7fff001fef2a = t427;
    *(uint8_t*)0x7fff001fef29 = t428;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t429;
    *(uint8_t*)0x7fff001fef3e = t430;
    *(uint8_t*)0x7fff001fef3d = t431;
    *(uint8_t*)0x7fff001fef3c = t432;
    *(uint8_t*)0x7fff001fef3b = t433;
    *(uint8_t*)0x7fff001fef3a = t434;
    *(uint8_t*)0x7fff001fef39 = t435;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t436;
    *(uint8_t*)0x7fff001fef46 = t437;
    *(uint8_t*)0x7fff001fef45 = t438;
    *(uint8_t*)0x7fff001fef44 = t439;
    *(uint8_t*)0x7fff001fef43 = t440;
    *(uint8_t*)0x7fff001fef42 = t441;
    *(uint8_t*)0x7fff001fef41 = t442;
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
    *(uint8_t*)0x7fff001fef67 = t443;
    *(uint8_t*)0x7fff001fef66 = t444;
    *(uint8_t*)0x7fff001fef65 = t445;
    *(uint8_t*)0x7fff001fef64 = t446;
    *(uint8_t*)0x7fff001fef63 = t447;
    *(uint8_t*)0x7fff001fef62 = t448;
    *(uint8_t*)0x7fff001fef61 = t449;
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
    *(uint8_t*)0x7fff001fef97 = t450;
    *(uint8_t*)0x7fff001fef96 = t451;
    *(uint8_t*)0x7fff001fef95 = t452;
    *(uint8_t*)0x7fff001fef94 = t453;
    *(uint8_t*)0x7fff001fef93 = t454;
    *(uint8_t*)0x7fff001fef92 = t455;
    *(uint8_t*)0x7fff001fef91 = t456;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t457;
    *(uint8_t*)0x7fff001fef9e = t458;
    *(uint8_t*)0x7fff001fef9d = t459;
    *(uint8_t*)0x7fff001fef9c = t460;
    *(uint8_t*)0x7fff001fef9b = t461;
    *(uint8_t*)0x7fff001fef9a = t462;
    *(uint8_t*)0x7fff001fef99 = t463;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t464;
    *(uint8_t*)0x7fff001fefb6 = t465;
    *(uint8_t*)0x7fff001fefb5 = t466;
    *(uint8_t*)0x7fff001fefb4 = t467;
    *(uint8_t*)0x7fff001fefb3 = t468;
    *(uint8_t*)0x7fff001fefb2 = t469;
    *(uint8_t*)0x7fff001fefb1 = t470;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403e8208: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1413d1d0d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1413d1d1e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141015ccb: push rbp
    *(uint8_t*)0x7fff001fee37 = t443;
    *(uint8_t*)0x7fff001fee36 = t444;
    *(uint8_t*)0x7fff001fee35 = t445;
    *(uint8_t*)0x7fff001fee34 = t446;
    *(uint8_t*)0x7fff001fee33 = t447;
    *(uint8_t*)0x7fff001fee32 = t448;
    *(uint8_t*)0x7fff001fee31 = t449;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141015cdb: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t471;
    *(uint8_t*)0x7fff001fecce = t472;
    *(uint8_t*)0x7fff001feccd = t473;
    *(uint8_t*)0x7fff001feccc = t474;
    *(uint8_t*)0x7fff001feccb = t475;
    *(uint8_t*)0x7fff001fecca = t476;
    *(uint8_t*)0x7fff001fecc9 = t477;
    *(uint64_t*)0x7fff001fecc8 = v2792;

    // 0x141015d0b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfd65200122539405;

    // 0x141015d12: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v2835;

    // 0x141015d25: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfd65200122539406;

    // 0x141015d2f: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2865;

    // 0x141015d5a: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x141015d6e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x60fba14488e87ef4;

    // 0x141015d8e: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t478;
    *(uint8_t*)0x7fff001fecc6 = t479;
    *(uint8_t*)0x7fff001fecc5 = t480;
    *(uint8_t*)0x7fff001fecc4 = t481;
    *(uint8_t*)0x7fff001fecc3 = t482;
    *(uint8_t*)0x7fff001fecc2 = t483;
    *(uint8_t*)0x7fff001fecc1 = t484;
    *(uint64_t*)0x7fff001fecc0 = v2970;

    // 0x141015d99: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x9;
    *(uint8_t*)0x7fff001fed06 = 0x93;
    *(uint8_t*)0x7fff001fed05 = 0x32;
    *(uint8_t*)0x7fff001fed04 = 0x78;
    *(uint8_t*)0x7fff001fed03 = 0xf4;
    *(uint8_t*)0x7fff001fed02 = 0x99;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v2989;

    // 0x141015da5: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t485;
    *(uint8_t*)0x7fff001fed5e = t486;
    *(uint8_t*)0x7fff001fed5d = t487;
    *(uint8_t*)0x7fff001fed5c = t488;
    *(uint8_t*)0x7fff001fed5b = t489;
    *(uint8_t*)0x7fff001fed5a = t490;
    *(uint8_t*)0x7fff001fed59 = t491;
    *(uint64_t*)0x7fff001fed58 = v3002;

    // 0x141015db1: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3015;

    // 0x141015dbd: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3028;

    // 0x141015dc9: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3041;

    // 0x141015dd8: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t492;
    *(uint8_t*)0x7fff001fedee = t493;
    *(uint8_t*)0x7fff001feded = t494;
    *(uint8_t*)0x7fff001fedec = t495;
    *(uint8_t*)0x7fff001fedeb = t496;
    *(uint8_t*)0x7fff001fedea = t497;
    *(uint8_t*)0x7fff001fede9 = t498;
    *(uint64_t*)0x7fff001fede8 = v3054;

    // 0x141015de4: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v3067;

    // 0x141015df3: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t499;
    *(uint8_t*)0x7fff001fecbe = t500;
    *(uint8_t*)0x7fff001fecbd = t501;
    *(uint8_t*)0x7fff001fecbc = t502;
    *(uint8_t*)0x7fff001fecbb = t503;
    *(uint8_t*)0x7fff001fecba = t504;
    *(uint8_t*)0x7fff001fecb9 = t505;
    *(uint64_t*)0x7fff001fecb8 = v3080;

    // 0x141015e02: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3093;

    // 0x141015e11: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t506;
    *(uint8_t*)0x7fff001fed1e = t507;
    *(uint8_t*)0x7fff001fed1d = t508;
    *(uint8_t*)0x7fff001fed1c = t509;
    *(uint8_t*)0x7fff001fed1b = t510;
    *(uint8_t*)0x7fff001fed1a = t511;
    *(uint8_t*)0x7fff001fed19 = t512;
    *(uint64_t*)0x7fff001fed18 = v3106;

    // 0x141015e28: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t513;
    *(uint8_t*)0x7fff001fee1e = t514;
    *(uint8_t*)0x7fff001fee1d = t515;
    *(uint8_t*)0x7fff001fee1c = t516;
    *(uint8_t*)0x7fff001fee1b = t517;
    *(uint8_t*)0x7fff001fee1a = t518;
    *(uint8_t*)0x7fff001fee19 = t519;
    *(uint64_t*)0x7fff001fee18 = v3121;

    // 0x141015e34: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t520;
    *(uint8_t*)0x7fff001fecb6 = t521;
    *(uint8_t*)0x7fff001fecb5 = t522;
    *(uint8_t*)0x7fff001fecb4 = t523;
    *(uint8_t*)0x7fff001fecb3 = t524;
    *(uint8_t*)0x7fff001fecb2 = t525;
    *(uint8_t*)0x7fff001fecb1 = t526;
    *(uint64_t*)0x7fff001fecb0 = v3134;

    // 0x141015e43: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3147;

    // 0x141015e52: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3160;

    // 0x141015e61: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t527;
    *(uint8_t*)0x7fff001feca6 = t528;
    *(uint8_t*)0x7fff001feca5 = t529;
    *(uint8_t*)0x7fff001feca4 = t530;
    *(uint8_t*)0x7fff001feca3 = t531;
    *(uint8_t*)0x7fff001feca2 = t532;
    *(uint8_t*)0x7fff001feca1 = t533;
    *(uint64_t*)0x7fff001feca0 = v3173;

    // 0x141015e70: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3186;

    // 0x141015e7f: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3199;

    // 0x141015e93: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141015ed2: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3281;

    // 0x141015ef1: cmp rcx, rax
    *(bytes<0>*)<sym> = v3307;

    // 0x141015efe: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3344;

    // 0x141015f37: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3401;

    // 0x141015f5a: cmp rdi, rsi
    *(bytes<0>*)<sym> = v3445;

    // 0x141015f5d: adc r14d, ecx
    *(bytes<0>*)<sym> = t534;

    // 0x141015fd1: cmp rdi, rcx
    *(bytes<0>*)<sym> = t535;

    // 0x141015fe8: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t536;
    *(uint8_t*)0x7fff001fede6 = t537;
    *(uint8_t*)0x7fff001fede5 = t538;
    *(uint8_t*)0x7fff001fede4 = t539;
    *(uint8_t*)0x7fff001fede3 = t540;
    *(uint8_t*)0x7fff001fede2 = t541;
    *(uint8_t*)0x7fff001fede1 = t542;
    *(uint64_t*)0x7fff001fede0 = v3548;

    // 0x14101600e: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t543;
    *(uint8_t*)0x7fff001fedbe = t544;
    *(uint8_t*)0x7fff001fedbd = t545;
    *(uint8_t*)0x7fff001fedbc = t546;
    *(uint8_t*)0x7fff001fedbb = t547;
    *(uint8_t*)0x7fff001fedba = t548;
    *(uint8_t*)0x7fff001fedb9 = t549;
    *(uint64_t*)0x7fff001fedb8 = v3597;

    // 0x141016021: cmp r9, rcx
    *(bytes<0>*)<sym> = t550;

    // 0x141016028: mov r14d, edi
    *(bytes<0>*)<sym> = t551;

    // 0x141016050: and r14d, esi
    *(bytes<0>*)<sym> = t552;

    // 0x141016053: mov dword ptr [rbp - 0x110], r14d
    *(uint8_t*)0x7fff001fed23 = t553;
    *(uint8_t*)0x7fff001fed22 = t554;
    *(uint8_t*)0x7fff001fed21 = t555;
    *(uint8_t*)0x7fff001fed20 = t556;
    *(uint32_t*)0x7fff001fed20 = v3773;

    // 0x14101606e: cmp r9, rcx
    *(bytes<0>*)<sym> = t557;

    // 0x141016079: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3818;

    // 0x141016083: and esi, ecx
    *(bytes<0>*)<sym> = t558;

    // 0x1410160a5: mov qword ptr [rcx + rsi], r8
    *(uint64_t*)0x7fff001fed98 = v3865;

    // 0x1410160b3: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2807;

    // 0x1410160c7: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v3900;

    // 0x1410160dc: mov qword ptr [rax + rsi], r10
    *(uint8_t*)0x7fff001fed9f = t559;
    *(uint8_t*)0x7fff001fed9e = t560;
    *(uint8_t*)0x7fff001fed9d = t561;
    *(uint8_t*)0x7fff001fed9c = t562;
    *(uint8_t*)0x7fff001fed9b = t563;
    *(uint8_t*)0x7fff001fed9a = t564;
    *(uint8_t*)0x7fff001fed99 = t565;
    *(uint64_t*)0x7fff001fed98 = v3119;

    // 0x141016116: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t566;
    *(uint8_t*)0x7fff001fedd6 = t567;
    *(uint8_t*)0x7fff001fedd5 = t568;
    *(uint8_t*)0x7fff001fedd4 = t569;
    *(uint8_t*)0x7fff001fedd3 = t570;
    *(uint8_t*)0x7fff001fedd2 = t571;
    *(uint8_t*)0x7fff001fedd1 = t572;
    *(uint64_t*)0x7fff001fedd0 = v3843;

    // 0x141016137: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3257;

    // 0x14101613e: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v4081;

    // 0x14101616c: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v4145;

    // 0x141016173: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t573;
    *(uint8_t*)0x7fff001fedce = t574;
    *(uint8_t*)0x7fff001fedcd = t575;
    *(uint8_t*)0x7fff001fedcc = t576;
    *(uint8_t*)0x7fff001fedcb = t577;
    *(uint8_t*)0x7fff001fedca = t578;
    *(uint8_t*)0x7fff001fedc9 = t579;
    *(uint64_t*)0x7fff001fedc8 = v4117;

    // 0x14101617a: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v4106;

    // 0x141016185: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4187;

    // 0x14101619a: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1410161bc: lea r13d, [rdx + r10]
    *(bytes<0>*)<sym> = t580;

    // 0x1410161d3: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v4293;

    // 0x141016207: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4367;

    // 0x141016211: mov ebx, r8d
    *(bytes<0>*)<sym> = t581;

    // 0x141016214: and ebx, r9d
    *(bytes<0>*)<sym> = t582;

    // 0x141016217: and r15d, r9d
    *(bytes<0>*)<sym> = t583;

    // 0x14101621a: and r13d, r9d
    *(bytes<0>*)<sym> = t583;

    // 0x141016220: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t584;
    *(uint8_t*)0x7fff001fed8e = t585;
    *(uint8_t*)0x7fff001fed8d = t586;
    *(uint8_t*)0x7fff001fed8c = t587;
    *(uint8_t*)0x7fff001fed8b = t588;
    *(uint8_t*)0x7fff001fed8a = t589;
    *(uint8_t*)0x7fff001fed89 = t590;
    *(uint64_t*)0x7fff001fed88 = v4261;

    // 0x14101622f: lea eax, [rdi + rsi]
    *(bytes<0>*)<sym> = t591;

    // 0x141016232: and esi, r9d
    *(bytes<0>*)<sym> = t592;

    // 0x141016237: cmp ebx, r15d
    *(bytes<0>*)<sym> = t593;

    // 0x14101623f: cmp r13d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141016245: mov dword ptr [rbp - 0xb0], ebx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x14101624b: add eax, ecx
    *(bytes<0>*)<sym> = t594;

    // 0x141016250: and r15d, r9d
    *(bytes<0>*)<sym> = t595;

    // 0x141016257: and r9d, eax
    *(bytes<0>*)<sym> = t596;

    // 0x141016265: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t597;
    *(uint8_t*)0x7fff001fed7e = t598;
    *(uint8_t*)0x7fff001fed7d = t599;
    *(uint8_t*)0x7fff001fed7c = t600;
    *(uint8_t*)0x7fff001fed7b = t601;
    *(uint8_t*)0x7fff001fed7a = t602;
    *(uint8_t*)0x7fff001fed79 = t603;
    *(uint64_t*)0x7fff001fed78 = v4547;

    // 0x14101626e: cmp esi, r15d
    *(bytes<0>*)<sym> = t604;

    // 0x141016274: add edi, ecx
    *(bytes<0>*)<sym> = t605;

    // 0x141016278: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t606;

    // 0x141016281: and ebx, ecx
    *(bytes<0>*)<sym> = t607;

    // 0x141016283: or ebx, eax
    *(bytes<0>*)<sym> = t608;

    // 0x1410162c6: cmp qword ptr [rbp - 0x70], rsi
    *(bytes<0>*)<sym> = v4187;

    // 0x1410162d8: cmp r10, rsi
    *(bytes<0>*)<sym> = v4311;

    // 0x1410162fd: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14101630f: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141016320: add r8d, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t609;

    // 0x14101632a: add r8d, ebx
    *(bytes<0>*)<sym> = t610;

    // 0x14101639b: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t611;
    *(uint8_t*)0x7fff001fed6e = t612;
    *(uint8_t*)0x7fff001fed6d = t613;
    *(uint8_t*)0x7fff001fed6c = t614;
    *(uint8_t*)0x7fff001fed6b = t615;
    *(uint8_t*)0x7fff001fed6a = t616;
    *(uint8_t*)0x7fff001fed69 = t617;
    *(uint64_t*)0x7fff001fed68 = v4914;

    // 0x1410163c6: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5032;

    // 0x1410163d1: cmp r13, 0x18
    *(bytes<0>*)<sym> = 0x400;

    // 0x141016450: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0xec;
    *(uint8_t*)0x7fff001fed7e = 0xcb;
    *(uint8_t*)0x7fff001fed7d = 0x3;
    *(uint8_t*)0x7fff001fed7c = 0xaf;
    *(uint8_t*)0x7fff001fed7b = 0xcf;
    *(uint8_t*)0x7fff001fed7a = 0x94;
    *(uint8_t*)0x7fff001fed79 = 0xb4;
    *(uint64_t*)0x7fff001fed78 = v5203;

    // 0x141016551: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5493;

    // 0x141016561: mov qword ptr [rcx + r11], r12
    *(uint8_t*)0x7fff001fed9f = t618;
    *(uint8_t*)0x7fff001fed9e = t619;
    *(uint8_t*)0x7fff001fed9d = t620;
    *(uint8_t*)0x7fff001fed9c = t621;
    *(uint8_t*)0x7fff001fed9b = t622;
    *(uint8_t*)0x7fff001fed9a = t623;
    *(uint8_t*)0x7fff001fed99 = t624;
    *(uint64_t*)0x7fff001fed98 = v4977;

    // 0x14101659b: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001ff00f = t625;
    *(uint8_t*)0x7fff001ff00e = t626;
    *(uint8_t*)0x7fff001ff00d = t627;
    *(uint8_t*)0x7fff001ff00c = t628;
    *(uint8_t*)0x7fff001ff00b = t629;
    *(uint8_t*)0x7fff001ff00a = t630;
    *(uint8_t*)0x7fff001ff009 = t631;
    *(uint64_t*)0x7fff001ff008 = v5006;

    // 0x1410165b5: cmp r10, rax
    *(bytes<0>*)<sym> = t632;

    // 0x1410165e3: and edx, ebx
    *(bytes<0>*)<sym> = t633;

    // 0x1410165e5: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t634;
    *(uint8_t*)0x7fff001fedc6 = t635;
    *(uint8_t*)0x7fff001fedc5 = t636;
    *(uint8_t*)0x7fff001fedc4 = t637;
    *(uint8_t*)0x7fff001fedc3 = t638;
    *(uint8_t*)0x7fff001fedc2 = t639;
    *(uint8_t*)0x7fff001fedc1 = t640;
    *(uint64_t*)0x7fff001fedc0 = v5672;

    // 0x14101662f: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t641;
    *(uint8_t*)0x7fff001fed8e = t642;
    *(uint8_t*)0x7fff001fed8d = t643;
    *(uint8_t*)0x7fff001fed8c = t644;
    *(uint8_t*)0x7fff001fed8b = t645;
    *(uint8_t*)0x7fff001fed8a = t646;
    *(uint8_t*)0x7fff001fed89 = t647;
    *(uint64_t*)0x7fff001fed88 = v5761;

    // 0x14101669a: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t648;
    *(uint8_t*)0x7fff001fed86 = t649;
    *(uint8_t*)0x7fff001fed85 = t650;
    *(uint8_t*)0x7fff001fed84 = t651;
    *(uint8_t*)0x7fff001fed83 = t652;
    *(uint8_t*)0x7fff001fed82 = t653;
    *(uint8_t*)0x7fff001fed81 = t654;
    *(uint64_t*)0x7fff001fed80 = v5881;

    // 0x1410166bb: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t655;
    *(uint8_t*)0x7fff001fece6 = t656;
    *(uint8_t*)0x7fff001fece5 = t657;
    *(uint8_t*)0x7fff001fece4 = t658;
    *(uint8_t*)0x7fff001fece3 = t659;
    *(uint8_t*)0x7fff001fece2 = t660;
    *(uint8_t*)0x7fff001fece1 = t661;
    *(uint64_t*)0x7fff001fece0 = v5921;

    // 0x1410166e0: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5966;

    // 0x1410166fc: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t662;
    *(uint8_t*)0x7fff001fedce = t663;
    *(uint8_t*)0x7fff001fedcd = t664;
    *(uint8_t*)0x7fff001fedcc = t665;
    *(uint8_t*)0x7fff001fedcb = t666;
    *(uint8_t*)0x7fff001fedca = t667;
    *(uint8_t*)0x7fff001fedc9 = t668;
    *(uint64_t*)0x7fff001fedc8 = v6008;

    // 0x141016734: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t669;
    *(uint8_t*)0x7fff001fed66 = t670;
    *(uint8_t*)0x7fff001fed65 = t671;
    *(uint8_t*)0x7fff001fed64 = t672;
    *(uint8_t*)0x7fff001fed63 = t673;
    *(uint8_t*)0x7fff001fed62 = t674;
    *(uint8_t*)0x7fff001fed61 = t675;
    *(uint64_t*)0x7fff001fed60 = v6074;

    // 0x1410167bf: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t676;
    *(uint8_t*)0x7fff001fecf6 = t677;
    *(uint8_t*)0x7fff001fecf5 = t678;
    *(uint8_t*)0x7fff001fecf4 = t679;
    *(uint8_t*)0x7fff001fecf3 = t680;
    *(uint8_t*)0x7fff001fecf2 = t681;
    *(uint8_t*)0x7fff001fecf1 = t682;
    *(uint64_t*)0x7fff001fecf0 = v6233;

    // 0x141016802: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t683;
    *(uint8_t*)0x7fff001fecee = t684;
    *(uint8_t*)0x7fff001feced = t685;
    *(uint8_t*)0x7fff001fecec = t686;
    *(uint8_t*)0x7fff001feceb = t687;
    *(uint8_t*)0x7fff001fecea = t688;
    *(uint8_t*)0x7fff001fece9 = t689;
    *(uint64_t*)0x7fff001fece8 = v6313;

    // 0x14101680f: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6333;

    // 0x141016866: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t690;
    *(uint8_t*)0x7fff001fecfe = t691;
    *(uint8_t*)0x7fff001fecfd = t692;
    *(uint8_t*)0x7fff001fecfc = t693;
    *(uint8_t*)0x7fff001fecfb = t694;
    *(uint8_t*)0x7fff001fecfa = t695;
    *(uint8_t*)0x7fff001fecf9 = t696;
    *(uint64_t*)0x7fff001fecf8 = v6450;

    // 0x14101689e: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6514;

    // 0x1410168ac: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t697;
    *(uint8_t*)0x7fff001fed76 = t698;
    *(uint8_t*)0x7fff001fed75 = t699;
    *(uint8_t*)0x7fff001fed74 = t700;
    *(uint8_t*)0x7fff001fed73 = t701;
    *(uint8_t*)0x7fff001fed72 = t702;
    *(uint8_t*)0x7fff001fed71 = t703;
    *(uint64_t*)0x7fff001fed70 = v6543;

    // 0x1410168b6: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v6361;

    // 0x14101694e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6745;

    // 0x141016965: cmp rbx, rcx
    *(bytes<0>*)<sym> = t704;

    // 0x14101696b: mov r10d, eax
    *(bytes<0>*)<sym> = t705;

    // 0x14101696e: mov dword ptr [rbp - 0x108], eax
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = t706;
    *(uint32_t*)0x7fff001fed28 = t705;

    // 0x1410169af: cmp r15, rcx
    *(bytes<0>*)<sym> = t707;

    // 0x1410169b5: mov r14d, ebx
    *(bytes<0>*)<sym> = t708;

    // 0x1410169b8: mov dword ptr [rbp - 0x10c], ebx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = t709;
    *(uint32_t*)0x7fff001fed24 = t708;

    // 0x1410169cb: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t710;
    *(uint8_t*)0x7fff001fee1e = t711;
    *(uint8_t*)0x7fff001fee1d = t712;
    *(uint8_t*)0x7fff001fee1c = t713;
    *(uint8_t*)0x7fff001fee1b = t714;
    *(uint8_t*)0x7fff001fee1a = t715;
    *(uint8_t*)0x7fff001fee19 = t716;
    *(uint64_t*)0x7fff001fee18 = v6800;

    // 0x141016a09: cmp r15, rcx
    *(bytes<0>*)<sym> = t717;

    // 0x141016a10: mov dword ptr [rbp - 0x104], edi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = t718;
    *(uint32_t*)0x7fff001fed2c = t719;

    // 0x141016a9b: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7164;

    // 0x141016ae1: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7258;

    // 0x141016ae8: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t720;
    *(uint8_t*)0x7fff001fedbe = t721;
    *(uint8_t*)0x7fff001fedbd = t722;
    *(uint8_t*)0x7fff001fedbc = t723;
    *(uint8_t*)0x7fff001fedbb = t724;
    *(uint8_t*)0x7fff001fedba = t725;
    *(uint8_t*)0x7fff001fedb9 = t726;
    *(uint64_t*)0x7fff001fedb8 = v7282;

    // 0x141016b02: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7315;

    // 0x141016b14: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t727;
    *(uint8_t*)0x7fff001fed5e = t728;
    *(uint8_t*)0x7fff001fed5d = t729;
    *(uint8_t*)0x7fff001fed5c = t730;
    *(uint8_t*)0x7fff001fed5b = t638;
    *(uint8_t*)0x7fff001fed5a = t639;
    *(uint8_t*)0x7fff001fed59 = t640;
    *(uint64_t*)0x7fff001fed58 = v7342;

    // 0x141016b63: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7449;

    // 0x141016b78: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7481;

    // 0x141016c8c: mov qword ptr [rdi + rbx], rdx
    *(uint8_t*)0x7fff001fed9f = 0xec;
    *(uint8_t*)0x7fff001fed9e = 0xcb;
    *(uint8_t*)0x7fff001fed9d = 0x3;
    *(uint8_t*)0x7fff001fed9c = 0xaf;
    *(uint8_t*)0x7fff001fed9b = 0xcf;
    *(uint8_t*)0x7fff001fed9a = 0x94;
    *(uint8_t*)0x7fff001fed99 = 0xb4;
    *(uint64_t*)0x7fff001fed98 = v7775;

    // 0x141016c96: mov edi, dword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = t705;

    // 0x141016c9c: and edi, dword ptr [rbp - 0x104]
    *(bytes<0>*)<sym> = t731;

    // 0x141016ca6: mov edx, dword ptr [rbp - 0x10c]
    *(bytes<0>*)<sym> = t708;

    // 0x141016cd0: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7874;

    // 0x141016d58: mov qword ptr [r10], r9
    *(uint8_t*)0x7fff001fee47 = t732;
    *(uint8_t*)0x7fff001fee46 = t733;
    *(uint8_t*)0x7fff001fee45 = t734;
    *(uint8_t*)0x7fff001fee44 = t735;
    *(uint8_t*)0x7fff001fee43 = t736;
    *(uint8_t*)0x7fff001fee42 = t737;
    *(uint8_t*)0x7fff001fee41 = t738;
    *(uint64_t*)0x7fff001fee40 = v8015;

    // 0x141016d5b: mov qword ptr [r10 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t739;
    *(uint8_t*)0x7fff001fee4e = t740;
    *(uint8_t*)0x7fff001fee4d = t741;
    *(uint8_t*)0x7fff001fee4c = t742;
    *(uint8_t*)0x7fff001fee4b = t743;
    *(uint8_t*)0x7fff001fee4a = t744;
    *(uint8_t*)0x7fff001fee49 = t745;
    *(uint64_t*)0x7fff001fee48 = v7471;

    // 0x141016d5f: mov qword ptr [r10 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7910;

    // 0x141016d63: mov qword ptr [r10 + 0x18], rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7918;

    // 0x141016d6d: movzx ecx, al
    *(bytes<0>*)<sym> = t746;
    *(bytes<0>*)<sym> = t747;

    // 0x141016d70: movzx eax, bl
    *(bytes<0>*)<sym> = t748;
    *(bytes<0>*)<sym> = t749;

    // 0x141016d73: and eax, ecx
    *(bytes<0>*)<sym> = t750;

    // 0x141016d75: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t751;
    *(uint8_t*)0x7fff001fee0e = t752;
    *(uint8_t*)0x7fff001fee0d = t753;
    *(uint8_t*)0x7fff001fee0c = t754;
    *(uint8_t*)0x7fff001fee0b = t755;
    *(uint8_t*)0x7fff001fee0a = t756;
    *(uint8_t*)0x7fff001fee09 = t757;
    *(uint64_t*)0x7fff001fee08 = v8079;

    // 0x141016db1: mov qword ptr [r10 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t758;
    *(uint8_t*)0x7fff001fee76 = t759;
    *(uint8_t*)0x7fff001fee75 = t760;
    *(uint8_t*)0x7fff001fee74 = t761;
    *(uint8_t*)0x7fff001fee73 = t762;
    *(uint8_t*)0x7fff001fee72 = t763;
    *(uint8_t*)0x7fff001fee71 = t764;
    *(uint64_t*)0x7fff001fee70 = v8151;

    // 0x141016e2c: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8271;

    // 0x141016e3a: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t765;
    *(uint8_t*)0x7fff001fedae = t766;
    *(uint8_t*)0x7fff001fedad = t767;
    *(uint8_t*)0x7fff001fedac = t768;
    *(uint8_t*)0x7fff001fedab = t769;
    *(uint8_t*)0x7fff001fedaa = t770;
    *(uint8_t*)0x7fff001feda9 = t771;
    *(uint64_t*)0x7fff001feda8 = v8293;

    // 0x141016e62: mov ebx, r11d
    *(bytes<0>*)<sym> = t772;

    // 0x141016e65: or ebx, eax
    *(bytes<0>*)<sym> = t773;

    // 0x141016e67: cmp r10, r9
    *(bytes<0>*)<sym> = t774;

    // 0x141016e6a: adc r11d, eax
    *(bytes<0>*)<sym> = t775;

    // 0x141016e70: cmp r10, rsi
    *(bytes<0>*)<sym> = t776;

    // 0x141016e73: sbb r11d, ebx
    *(bytes<0>*)<sym> = t777;

    // 0x141016f99: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t778;
    *(uint8_t*)0x7fff001fedf6 = t779;
    *(uint8_t*)0x7fff001fedf5 = t780;
    *(uint8_t*)0x7fff001fedf4 = t781;
    *(uint8_t*)0x7fff001fedf3 = t782;
    *(uint8_t*)0x7fff001fedf2 = t783;
    *(uint8_t*)0x7fff001fedf1 = t784;
    *(uint64_t*)0x7fff001fedf0 = v8755;

    // 0x141016fe7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t785;
    *(uint8_t*)0x7fff001fee0e = t786;
    *(uint8_t*)0x7fff001fee0d = t787;
    *(uint8_t*)0x7fff001fee0c = t788;
    *(uint8_t*)0x7fff001fee0b = t789;
    *(uint8_t*)0x7fff001fee0a = t790;
    *(uint8_t*)0x7fff001fee09 = t791;
    *(uint64_t*)0x7fff001fee08 = v8817;

    // 0x1410170a6: mov qword ptr [rbx + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t792;
    *(uint8_t*)0x7fff001fee8e = t793;
    *(uint8_t*)0x7fff001fee8d = t794;
    *(uint8_t*)0x7fff001fee8c = t795;
    *(uint8_t*)0x7fff001fee8b = t796;
    *(uint8_t*)0x7fff001fee8a = t797;
    *(uint8_t*)0x7fff001fee89 = t798;
    *(uint64_t*)0x7fff001fee88 = v8995;

    // 0x141017109: mov qword ptr [rbx + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t799;
    *(uint8_t*)0x7fff001fef2e = t800;
    *(uint8_t*)0x7fff001fef2d = t801;
    *(uint8_t*)0x7fff001fef2c = t802;
    *(uint8_t*)0x7fff001fef2b = t803;
    *(uint8_t*)0x7fff001fef2a = t804;
    *(uint8_t*)0x7fff001fef29 = t805;
    *(uint64_t*)0x7fff001fef28 = v8441;

    // 0x14101711a: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t806;
    *(uint8_t*)0x7fff001fef36 = t807;
    *(uint8_t*)0x7fff001fef35 = t808;
    *(uint8_t*)0x7fff001fef34 = t809;
    *(uint8_t*)0x7fff001fef33 = t810;
    *(uint8_t*)0x7fff001fef32 = t811;
    *(uint8_t*)0x7fff001fef31 = t812;
    *(uint64_t*)0x7fff001fef30 = v9156;

    // 0x14101712e: mov qword ptr [rbx + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = t813;
    *(uint8_t*)0x7fff001fef3e = t814;
    *(uint8_t*)0x7fff001fef3d = t815;
    *(uint8_t*)0x7fff001fef3c = t816;
    *(uint8_t*)0x7fff001fef3b = t817;
    *(uint8_t*)0x7fff001fef3a = t818;
    *(uint8_t*)0x7fff001fef39 = t819;
    *(uint64_t*)0x7fff001fef38 = v8797;

    // 0x14101713f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9200;

    // 0x14101714a: mov qword ptr [rbx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t820;
    *(uint8_t*)0x7fff001fef9e = t821;
    *(uint8_t*)0x7fff001fef9d = t822;
    *(uint8_t*)0x7fff001fef9c = t823;
    *(uint8_t*)0x7fff001fef9b = t824;
    *(uint8_t*)0x7fff001fef9a = t825;
    *(uint8_t*)0x7fff001fef99 = t826;
    *(uint64_t*)0x7fff001fef98 = v9227;

    // 0x141017184: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t827;
    *(uint8_t*)0x7fff001fee1e = t828;
    *(uint8_t*)0x7fff001fee1d = t829;
    *(uint8_t*)0x7fff001fee1c = t830;
    *(uint8_t*)0x7fff001fee1b = t831;
    *(uint8_t*)0x7fff001fee1a = t832;
    *(uint8_t*)0x7fff001fee19 = t833;
    *(uint64_t*)0x7fff001fee18 = v9291;

    // 0x14101723d: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9471;

    // 0x1410172a0: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9219;

    // 0x1410172b2: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t834;
    *(uint8_t*)0x7fff001fefb6 = t835;
    *(uint8_t*)0x7fff001fefb5 = t836;
    *(uint8_t*)0x7fff001fefb4 = t837;
    *(uint8_t*)0x7fff001fefb3 = t838;
    *(uint8_t*)0x7fff001fefb2 = t839;
    *(uint8_t*)0x7fff001fefb1 = t840;
    *(uint64_t*)0x7fff001fefb0 = v9632;

    // 0x1410172cf: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v9655;

    // 0x1410172d7: mov qword ptr [r12 + 0x180], r8
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9663;

    // 0x141017367: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x97;
    *(uint8_t*)0x7fff001fefde = 0x18;
    *(uint8_t*)0x7fff001fefdd = 0xbf;
    *(uint8_t*)0x7fff001fefdc = 0x8f;
    *(uint8_t*)0x7fff001fefdb = 0xae;
    *(uint8_t*)0x7fff001fefda = 0x47;
    *(uint8_t*)0x7fff001fefd9 = 0x41;
    *(uint64_t*)0x7fff001fefd8 = v9817;

    // 0x14039f8e6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xf8;
    *(uint64_t*)0x7fff001fee38 = 0x14039f8eb;

    // 0x14039f8f3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xf8;
    *(uint64_t*)0x7fff001feff8 = 0x14039f8f7;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;
```
