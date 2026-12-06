# Devirtualized pseudocode — chain driver_14042be90

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042be90` |
| seed | `0x3627fb1e5858fe35` |
| insns_emulated | `4000` |
| expected_insns | `7262` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141287c6b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3662 |
| raw mem_writes | 2458 |
| stmts after lifting | 6119 |
| constant-only writes before fold | 3676 |
| constant-only writes after fold  | 3676 |
| byte-stores coalesced | 256 |
| stmts killed by DCE | 2786 |
| CSE duplicate RHS avoided | 36 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x4dee94f498db65a1
   rcx = 0x4dee94f498db65a1
   rdx = 0x4d51c8b1b58dc651
   r12 = 0xb1fe13a8dbadb1e1
   r13 = 0x1e00
   rsp = 0x7fff001feb80
   rip = 0x141287c6e
```

## CSE common sub-expressions

```
    t1 = (v3041 * v2961)
    t2 = (v3049 ^ v3047)
    t3 = (v3051 * v3047)
    t4 = (v3062 >> 0x3c)
    t5 = (v3071 >> 0x20)
    t6 = (v3073 >> (zext<64>(extract<7:0>(v3064)) & 0x3f))
    t7 = (v3089 ^ v3087)
    t8 = (v3091 * v3087)
    t9 = (v3102 >> 0x3c)
   t10 = (v3111 >> 0x20)
   t11 = (v3113 >> (zext<64>(extract<7:0>(v3104)) & 0x3f))
   t12 = (v3080 ^ v3058)
   t13 = (v3127 * v3047)
   t14 = (v3120 ^ v3098)
   t15 = (v3138 * v3087)
   t16 = (v3145 ^ v3134)
   t17 = (v3156 ^ v3149)
   t18 = (v3167 ^ v3165)
   t19 = (v3169 * v3165)
   t20 = (v3180 >> 0x3c)
   t21 = (v3189 >> 0x20)
   t22 = (v3191 >> (zext<64>(extract<7:0>(v3182)) & 0x3f))
   t23 = (v3198 ^ v3176)
   t24 = (v3205 * v3165)
   t25 = (v3212 ^ v3134)
   t26 = (v3234 ^ v3227)
   t27 = (v3236 | v3158)
   t28 = concat(0x0, ((v3255 == 1) ? 0x1 : 0x0))
   t29 = (v3261 ^ v3259)
   t30 = (v3263 * v3259)
   t31 = (v3274 >> 0x3c)
   t32 = (v3283 >> 0x20)
   t33 = (v3285 >> (zext<64>(extract<7:0>(v3276)) & 0x3f))
   t34 = (v3292 ^ v3270)
   t35 = (v3299 * v3259)
   t36 = (v3306 ^ v3134)
   t37 = concat(0x0, ((v3325 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3331)
   t39 = (v3350 * v3332)
   t40 = (v3352 + v2390)
   t41 = zext<?>(v3440)
   t42 = (v3510 & v3497)
   t43 = (v3541 >> 0x24)
   t44 = zext<?>(v3550)
   t45 = concat(0x0, (((~(v3568) & ~(v3572)) == 1) ? 0x1 : 0x0))
   t46 = (v3576 + 0x38)
   t47 = (v3578 & v3497)
   t48 = zext<?>(v3601)
   t49 = (v3602 << 0x24)
   t50 = (v3610 | v3586)
   t51 = (v3624 - v3617)
   t52 = concat(extract<63:8>(v3634), 0x0)
   t53 = (v3829 & v3497)
   t54 = (v3838 + 0x38)
   t55 = (v3840 & v3497)
   t56 = zext<?>(v3864)
   t57 = concat(0x0, (((~(v3882) & ~(v3886)) == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v3898)
   t59 = (v3899 << 0x24)
   t60 = (v3907 | v3848)
   t61 = zext<?>(v3940)
   t62 = concat(extract<63:8>(v3941), 0x0)
   t63 = zext<?>(v3950)
   t64 = zext<?>(v3955)
   t65 = concat(extract<63:8>(v3951), -(extract<7:0>((v3943 + v3943))))
   t66 = (v3968 - v3921)
   t67 = concat(extract<63:8>(v3953), 0x0)
   t68 = concat(extract<63:8>(v3951), (-(extract<7:0>((v3943 + v3943))) & 0x1f))
   t69 = concat(0x0, -(zext<?>(v4068)))
   t70 = concat(0x0, (-(zext<?>(v4068)) << 0x5))
   t71 = concat(0x0, ((-(zext<?>(v4068)) << 0x5) | (-(extract<7:0>((v3943 + v3943))) & 0x1f)))
   t72 = (v5101 ^ v5099)
   t73 = (v5103 * v5099)
   t74 = (v5114 >> 0x3c)
   t75 = (v5123 >> 0x20)
   t76 = (v5125 >> (zext<64>(extract<7:0>(v5116)) & 0x3f))
   t77 = (v5132 ^ v5110)
   t78 = (v5162 * v5099)
   t79 = (v5173 ^ v3134)
   t80 = (v5382 + v5222)
   t81 = (v5384 * v3332)
   t82 = (v5420 - v5392)
   t83 = (v5430 + v5392)
   t84 = (v5602 - v5609)
   t85 = (v5625 + v5617)
   t86 = (v5639 ^ v5635)
   t87 = (v5641 * v5635)
   t88 = (v5652 >> 0x3c)
   t89 = (v5661 >> 0x20)
   t90 = (v5663 >> (zext<64>(extract<7:0>(v5654)) & 0x3f))
   t91 = (v5670 ^ v5648)
   t92 = (v5689 * v5635)
   t93 = (v5702 ^ v5700)
   t94 = (v5704 * v5700)
   t95 = (v5715 >> 0x3c)
   t96 = (v5724 >> 0x20)
   t97 = (v5726 >> (zext<64>(extract<7:0>(v5717)) & 0x3f))
   t98 = (v5733 ^ v5711)
   t99 = (v5740 * v5700)
  t100 = (v5747 ^ v5696)
  t101 = (v5760 ^ v5758)
  t102 = (v5762 * v5758)
  t103 = (v5773 >> 0x3c)
  t104 = (v5782 >> 0x20)
  t105 = (v5784 >> (zext<64>(extract<7:0>(v5775)) & 0x3f))
  t106 = (v5798 ^ v5751)
  t107 = (v5791 ^ v5769)
  t108 = (v5807 * v5758)
  t109 = (v5814 ^ v5696)
  t110 = (v5825 ^ v5818)
  t111 = (v5845 - v5681)
  t112 = (v5827 | v5800)
  t113 = concat(extract<63:8>(v5872), ((v5877 == 1) ? 0x1 : 0x0))
  t114 = concat(extract<63:8>(v5872), 0x0)
  t115 = (v5890 ^ v5888)
  t116 = (v5892 * v5888)
  t117 = (v5903 >> 0x3c)
  t118 = (v5912 >> 0x20)
  t119 = (v5914 >> (zext<64>(extract<7:0>(v5905)) & 0x3f))
  t120 = (v5921 ^ v5899)
  t121 = (v5928 * v5888)
  t122 = (v5935 ^ v5696)
  t123 = concat(0x0, ((v5954 == 1) ? 0x1 : 0x0))
  t124 = (v5982 ^ v5980)
  t125 = (v5984 * v5980)
  t126 = (v5995 >> 0x3c)
  t127 = (v6004 >> 0x20)
  t128 = (v6006 >> (zext<64>(extract<7:0>(v5997)) & 0x3f))
  t129 = (v6013 ^ v5991)
  t130 = (v6020 * v5980)
  t131 = (v6027 ^ v5696)
  t132 = (v6031 - v5681)
  t133 = (v6058 ^ v6054)
  t134 = (v6060 * v6054)
  t135 = (v6071 >> 0x3c)
  t136 = (v6080 >> 0x20)
  t137 = (v6082 >> (zext<64>(extract<7:0>(v6073)) & 0x3f))
  t138 = (v6096 + v6046)
  t139 = (v6089 ^ v6067)
  t140 = (v6106 * v6054)
  t141 = (v6119 ^ v6117)
  t142 = (v6121 * v6117)
  t143 = (v6132 >> 0x3c)
  t144 = (v6141 >> 0x20)
  t145 = (v6143 >> (zext<64>(extract<7:0>(v6134)) & 0x3f))
  t146 = (v6150 ^ v6128)
  t147 = (v6157 * v6117)
  t148 = (v6113 ^ v6164)
  t149 = (v6177 ^ v6175)
  t150 = (v6179 * v6175)
  t151 = (v6190 >> 0x3c)
  t152 = (v6199 >> 0x20)
  t153 = (v6201 >> (zext<64>(extract<7:0>(v6192)) & 0x3f))
  t154 = (v6215 ^ v6168)
  t155 = (v6208 ^ v6186)
  t156 = (v6224 * v6175)
  t157 = (v6231 ^ v6164)
  t158 = (v6242 ^ v6235)
  t159 = (v6276 - v6257)
  t160 = (v6257 + v3375)
  t161 = (v6244 | v6217)
  t162 = concat(0xe3bcec, ((v6324 == 1) ? 0x1 : 0x0))
  t163 = (v6337 ^ v6335)
  t164 = (v6339 * v6335)
  t165 = (v6350 >> 0x3c)
  t166 = (v6359 >> 0x20)
  t167 = (v6361 >> (zext<64>(extract<7:0>(v6352)) & 0x3f))
  t168 = (v6368 ^ v6346)
  t169 = (v6375 * v6335)
  t170 = (v6382 ^ v6164)
  t171 = concat(0x0, ((v6401 == 1) ? 0x1 : 0x0))
  t172 = (v6429 ^ v6427)
  t173 = (v6431 * v6427)
  t174 = (v6442 >> 0x3c)
  t175 = (v6451 >> 0x20)
  t176 = (v6453 >> (zext<64>(extract<7:0>(v6444)) & 0x3f))
  t177 = (v6460 ^ v6438)
  t178 = (v6467 * v6427)
  t179 = (v6474 ^ v6164)
  t180 = (v6485 - v5681)
  t181 = (v6519 + v6511)
  t182 = (v6552 * v6554)
  t183 = (v6560 + v6556)
  t184 = (v6556 - v6572)
  t185 = (v6584 + v6576)
  t186 = (v6619 + v6611)
  t187 = (v6654 + v6646)
  t188 = (v6690 * v6692)
  t189 = (v6694 + v6698)
  t190 = (v6700 * v6554)
  t191 = (v6712 - v6708)
  t192 = (v6708 + v6692)
  t193 = -(v6722)
  t194 = (v6745 - v6739)
  t195 = (v6753 + v6698)
  t196 = (v6782 - v6722)
  t197 = (v6784 + v6773)
  t198 = (v6792 - v6739)
  t199 = (v6822 + v6812)
  t200 = (v6834 - v6722)
  t201 = (v6844 - v6739)
  t202 = (v6876 + v6868)
  t203 = (v6722 + v6739)
  t204 = (v6910 + v6902)
  t205 = -(v7182)
  t206 = (v7233 - v7198)
  t207 = (v7219 + v7235)
  t208 = (v7229 - v7198)
  t209 = (v7271 + v7263)
  t210 = (v7283 + v5215)
  t211 = (v7285 * v7062)
  t212 = (v7297 - v7293)
  t213 = (v6478 - v7293)
  t214 = (v7311 - v7307)
  t215 = (v7327 + v7319)
  t216 = (v7345 + v7337)
  t217 = (v7367 + v7359)
  t218 = (v7438 - v7436)
  t219 = (v7454 - v7436)
  t220 = (v7507 - v7505)
  t221 = (v7517 + v7509)
  t222 = (v7531 - v7505)
  t223 = (v7557 + v7549)
  t224 = (v7293 + v3375)
  t225 = (v7676 + v7307)
  t226 = (v7692 + v7684)
  t227 = (v6572 + v3356)
  t228 = (v7769 + v7761)
  t229 = (v7771 + v6533)
  t230 = (v7841 ^ v7839)
  t231 = concat(0x0, ((v7861 == 1) ? 0x1 : 0x0))
  t232 = concat(0x0, (((~(v7891) & ~(v7895)) == 1) ? 0x1 : 0x0))
  t233 = (v7913 - v7843)
  t234 = (v7917 + v7925)
  t235 = (v7946 * v7899)
  t236 = (v7954 + v7843)
  t237 = (v8208 ^ v7839)
  t238 = (v8219 - v8210)
  t239 = (v8229 + v8221)
  t240 = (v8231 * v7899)
  t241 = (v8210 + v7835)
  t242 = (v8254 + v8250)
  t243 = (v8291 ^ v7839)
  t244 = (v8300 - v8293)
  t245 = (v8323 + v8315)
  t246 = (v8325 * v7899)
  t247 = (v8293 + v7835)
  t248 = (v8337 + v8333)
  t249 = zext<?>(v8355)
  t250 = zext<?>(v8358)
  t251 = zext<?>(v8366)
  t252 = concat(0x0, (((~(v8386) & ~(v8390)) == 1) ? 0x1 : 0x0))
  t253 = (v8401 ^ v8353)
  t254 = (v8403 + v8414)
  t255 = (v8441 + v8422)
  t256 = (v8443 * v8392)
  t257 = (v8457 ^ v8353)
  t258 = (v8459 + v8414)
  t259 = (v8474 + v8466)
  t260 = (v8484 ^ v8353)
  t261 = (v8534 - v8486)
  t262 = (v8536 + v8515)
  t263 = (v8536 + v8302)
  t264 = (v8558 * v7899)
  t265 = (v8578 ^ v8353)
  t266 = (v8580 - v8566)
  t267 = (v8587 - v8574)
  t268 = (v8603 + v8595)
  t269 = (v8566 + v7835)
  t270 = (v8613 + v8574)
  t271 = (v8605 * v8392)
  t272 = (v8621 + v8640)
  t273 = (v8476 * v8392)
  t274 = (v8673 - v7843)
  t275 = (v8677 + v8685)
  t276 = (v9131 * v9147)
  t277 = (v9166 ^ v8353)
  t278 = (v9177 - v9170)
  t279 = (v9179 + v8675)
  t280 = (v9208 | v9210)
  t281 = (v9179 + v8217)
  t282 = (v9227 * v9212)
  t283 = (v9170 + v7835)
  t284 = (v9247 + v9235)
  t285 = (v9290 ^ v9168)
  t286 = (v9301 - v9294)
  t287 = (v9311 + v9303)
  t288 = (v9321 ^ v9292)
  t289 = (v9332 - v9323)
  t290 = (v9334 + v9282)
  t291 = (v9294 - v9323)
  t292 = (v9383 + v9369)
  t293 = (v9391 * v9147)
  t294 = (v9334 + v9403)
  t295 = (v9405 - v9280)
  t296 = (v9413 - v9399)
  t297 = (v9323 + v9280)
  t298 = (v9445 + v9399)
  t299 = (v9429 * v9210)
  t300 = (v9453 + v9461)
  t301 = (v9488 ^ v9330)
  t302 = (v9490 + v8414)
  t303 = (v9505 + v9497)
  t304 = (v9507 * v9210)
  t305 = (v9521 ^ v9330)
  t306 = (v9530 - v9523)
  t307 = (v9553 + v9532)
  t308 = (v9563 ^ v9330)
  t309 = (v9282 - v9565)
  t310 = (v9591 + v9583)
  t311 = (v9565 - v9630)
  t312 = (v9607 + v9643)
  t313 = (v9659 ^ v9330)
  t314 = (v9679 - v9661)
  t315 = (v9689 + v9681)
  t316 = (v9651 * v9147)
  t317 = (v14236 - v9630)
  t318 = (v14238 - v14246)
  t319 = (v14248 + v9661)
  t320 = (v14256 - v14264)
  t321 = (v14274 + v14266)
  t322 = concat(extract<63:8>(v14266), 0x0)
  t323 = (v14361 + v14246)
  t324 = (v14371 + v14264)
  t325 = (v14353 * v8392)
  t326 = (v14379 + v14387)
  t327 = (v14576 ^ v14578)
  t328 = (v14589 - v14580)
  t329 = (v14599 + v14591)
  t330 = (v14609 ^ v14578)
  t331 = (v14618 - v14611)
  t332 = (v14630 + v14622)
  t333 = (v14611 - v14662)
  t334 = (v14648 + v14664)
  t335 = (v14680 ^ v14578)
  t336 = (v14620 - v14682)
  t337 = (v14697 + v14689)
  t338 = (v14682 - v14662)
  t339 = (v14672 * v7899)
  t340 = (v14707 - v14715)
  t341 = (v14727 + v14719)
  t342 = (v14580 + v14749)
  t343 = (v14759 + v14715)
  t344 = (v14741 * v14775)
  t345 = (v14767 + v14777)
  t346 = (v14568 * v14775)
  t347 = (v14823 ^ v14578)
  t348 = (v14832 - v14825)
  t349 = (v14842 ^ v14578)
  t350 = (v14834 + v14851)
  t351 = (v14851 - v14844)
  t352 = (v14865 + v14863)
  t353 = (v14844 - v14825)
  t354 = (v14901 + v14887)
  t355 = (v14834 + v8217)
  t356 = (v14825 + v14749)
  t357 = (v14909 * v14933)
  t358 = (v14917 - v14935)
  t359 = (v14955 + v14935)
  t360 = (v14947 * v14971)
  t361 = (v14963 + v14973)
  t362 = (v14996 ^ v14578)
  t363 = (v15005 ^ v14578)
  t364 = (v15007 - v14998)
  t365 = (v15022 + v15014)
  t366 = (v14998 + v8046)
  t367 = (v15040 + v15032)
  t368 = (v15024 * v14933)
  t369 = (v15042 + v15050)
  t370 = (v15276 * v14971)
  t371 = zext<?>(v15627)
  t372 = concat(extract<63:8>(v15628), 0x0)
  t373 = (v15641 ^ v15637)
  t374 = (v15643 * v15637)
  t375 = (v15654 >> 0x3c)
  t376 = (v15663 >> 0x20)
  t377 = (v15665 >> (zext<64>(extract<7:0>(v15656)) & 0x3f))
  t378 = (v15681 ^ v15679)
  t379 = (v15683 * v15679)
  t380 = (v15694 >> 0x3c)
  t381 = (v15703 >> 0x20)
  t382 = (v15705 >> (zext<64>(extract<7:0>(v15696)) & 0x3f))
  t383 = (v15672 ^ v15650)
  t384 = (v15719 * v15637)
  t385 = (v15712 ^ v15690)
  t386 = (v15730 * v15679)
  t387 = (v15737 ^ v15726)
  t388 = (v15748 ^ v15741)
  t389 = (v15759 ^ v15757)
  t390 = (v15761 * v15757)
  t391 = (v15772 >> 0x3c)
  t392 = (v15781 >> 0x20)
  t393 = (v15783 >> (zext<64>(extract<7:0>(v15774)) & 0x3f))
  t394 = (v15790 ^ v15768)
  t395 = (v15797 * v15757)
  t396 = (v15804 ^ v15726)
  t397 = (v15815 ^ v15808)
  t398 = (v15826 ^ v15824)
  t399 = (v15828 * v15824)
  t400 = (v15839 >> 0x3c)
  t401 = (v15848 >> 0x20)
  t402 = (v15850 >> (zext<64>(extract<7:0>(v15841)) & 0x3f))
  t403 = (v15817 | v15750)
  t404 = (v15857 ^ v15835)
  t405 = (v15871 * v15824)
  t406 = (v15878 ^ v15726)
  t407 = (v15889 ^ v15882)
  t408 = zext<?>(v15935)
  t409 = (v15964 * v15936)
  t410 = -(v15972)
  t411 = (v15986 + v15978)
  t412 = (v15891 | v15864)
  t413 = concat(0x0, ((v16018 == 1) ? 0x1 : 0x0))
  t414 = zext<?>(v16024)
  t415 = (v15639 ^ v16043)
  t416 = (v16045 * v16043)
  t417 = (v16056 >> 0x3c)
  t418 = (v16065 >> 0x20)
  t419 = (v16067 >> (zext<64>(extract<7:0>(v16058)) & 0x3f))
  t420 = (v16074 ^ v16052)
  t421 = (v16081 * v16043)
  t422 = (v16088 ^ v15726)
  t423 = (v16110 - v15972)
  t424 = (v16212 + v16126)
  t425 = zext<?>(v16249)
  t426 = zext<?>(v16252)
  t427 = zext<?>(v16260)
  t428 = (v16214 * v16361)
  t429 = (v16367 - v16363)
  t430 = (v16383 + v16375)
  t431 = (v16385 + v16317)
  t432 = zext<?>(v16418)
  t433 = concat(extract<63:8>(v16419), (extract<7:0>(v16247) & (((~(v8386) & ~(v8390)) == 1) ? 0x1 : 0x0)))
  t434 = (v16393 + v16403)
  t435 = zext<?>(v16441)
  t436 = (v16432 * v16442)
  t437 = (v16375 - v16444)
  t438 = (v16469 + v16461)
  t439 = (v16487 + v15972)
  t440 = (v16503 + v16363)
  t441 = (v16511 + v16444)
  t442 = (v16527 + v16519)
  t443 = zext<?>(v16584)
  t444 = concat(extract<63:8>(v16585), (extract<7:0>(v16421) ^ 0x43))
  t445 = concat(extract<63:8>(v16585), ((extract<7:0>(v16421) ^ 0x43) + 0x2a))
  t446 = (v16604 >> (zext<64>(((extract<7:0>(v16421) ^ 0x43) + 0x2a)) & 0x3f))
  t447 = (v16613 - v16606)
  t448 = zext<?>(v16640)
  t449 = concat(extract<63:8>(v16641), (extract<7:0>(v16421) ^ 0x57))
  t450 = concat(extract<63:8>(v16641), ((extract<7:0>(v16421) ^ 0x57) + 0x44))
  t451 = (v16658 >> (zext<64>(((extract<7:0>(v16421) ^ 0x57) + 0x44)) & 0x3f))
  t452 = (v16660 - v16606)
  t453 = (v16677 * v15936)
  t454 = (v16675 + v16693)
  t455 = (v16685 - v16693)
  t456 = (v16732 | v16448)
  t457 = (v16806 * v16757)
  t458 = (v16808 + v16697)
  t459 = (v18032 ^ v16421)
  t460 = (v18041 + v18034)
  t461 = (0xffffffffffffffff + zext<?>(v18045))
  t462 = (v18043 << 0x20)
  t463 = (v18070 | v18013)
  t464 = (v18084 * v18077)
  t465 = (v18068 * v18090)
  t466 = (v18077 * v18090)
  t467 = extract<127:64>((zext<?>(v18077) * 0x57d73e983936a79d))
  t468 = (v18092 + v18097)
  t469 = (v18101 + v18086)
  t470 = (v18117 - zext<?>(v18125))
  t471 = concat(extract<63:8>(v18133), 0x0)
  t472 = zext<?>(v18207)
  t473 = zext<?>(v18215)
  t474 = (v18141 * v18216)
  t475 = (v18123 * v18216)
  t476 = (v18234 + zext<?>(v18244))
  t477 = zext<?>(v18292)
  t478 = concat(extract<63:8>(v18293), (extract<7:0>(v16421) ^ 0x1))
  t479 = zext<?>(v18305)
  t480 = concat(extract<63:8>(v18306), (v18304 | v7877))
  t481 = zext<?>(v18318)
  t482 = (v18353 * v18335)
  t483 = zext<?>(v18378)
  t484 = zext<?>(v18401)
  t485 = zext<?>(v18404)
  t486 = (v18412 >> 0x1b)
  t487 = zext<?>(v18421)
  t488 = zext<?>(v18426)
  t489 = zext<?>(v18434)
  t490 = zext<?>(v18437)
  t491 = concat(0x0, ((v18458 == 0) ? 0x1 : 0x0))
  t492 = concat(0x0, (((~(v18471) & ~(v18475)) == 1) ? 0x1 : 0x0))
  t493 = zext<?>(v18479)
  t494 = zext<?>(v18488)
  t495 = zext<?>(v18495)
  t496 = zext<?>(v18503)
  t497 = zext<?>(v18512)
  t498 = zext<?>(v18521)
  t499 = (v18513 << 0x1b)
  t500 = zext<?>(v18536)
  t501 = zext<?>(v18539)
  t502 = (v18540 | v18529)
  t503 = concat(0x0, ((v18563 == 1) ? 0x1 : 0x0))
  t504 = concat(0x0, ((v18583 == 1) ? 0x1 : 0x0))
  t505 = zext<?>(v18587)
  t506 = zext<?>(v18595)
  t507 = concat(0x0, (((~(v18612) & ~(v18616)) == 1) ? 0x1 : 0x0))
  t508 = zext<?>(v18620)
  t509 = zext<?>(v18629)
  t510 = concat(0x0, ((v18650 == 1) ? 0x1 : 0x0))
  t511 = zext<?>(v18654)
  t512 = zext<?>(v18662)
  t513 = zext<?>(v18670)
  t514 = (v18679 & v18547)
  t515 = (v18671 << 0x36)
  t516 = (v18681 | v18688)
  t517 = (v18702 >> 0x21)
  t518 = zext<?>(v18713)
  t519 = zext<?>(v18716)
  t520 = zext<?>(v18724)
  t521 = zext<?>(v18733)
  t522 = (v18734 << 0x21)
  t523 = (v18751 & v18749)
  t524 = (v18753 | v18742)
  t525 = (v18767 - v18695)
  t526 = (v18760 - v18695)
  t527 = (v18797 * v18813)
  t528 = (v18789 + v18815)
  t529 = (v18805 - v18815)
  t530 = (v18827 * v16757)
  t531 = (v18835 + v18819)
  t532 = (v18858 ^ v18295)
  t533 = -(v18860)
  t534 = (v18875 + v18883)
  t535 = (v18905 ^ v18295)
  t536 = -(v18897)
  t537 = (v18914 + v18883)
  t538 = (v18907 - v18897)
  t539 = (v18968 + v18947)
  t540 = (v19315 * v18813)
  t541 = (v18914 + v19332)
  t542 = (v19340 - v19317)
  t543 = (v19348 * v16732)
  t544 = (v19332 - v18897)
  t545 = (v19394 - v19317)
  t546 = (v19402 - v19356)
  t547 = (v19418 * v16442)
  t548 = concat(extract<63:8>(v19317), 0x1)
  t549 = extract<63:56>(v2048)
  t550 = extract<55:48>(v2048)
  t551 = extract<47:40>(v2048)
  t552 = extract<39:32>(v2048)
  t553 = extract<31:24>(v2048)
  t554 = extract<23:16>(v2048)
  t555 = extract<15:8>(v2048)
  t556 = extract<63:56>(v2050)
  t557 = extract<55:48>(v2050)
  t558 = extract<47:40>(v2050)
  t559 = extract<39:32>(v2050)
  t560 = extract<31:24>(v2050)
  t561 = extract<23:16>(v2050)
  t562 = extract<15:8>(v2050)
  t563 = extract<63:56>(v2054)
  t564 = extract<55:48>(v2054)
  t565 = extract<47:40>(v2054)
  t566 = extract<39:32>(v2054)
  t567 = extract<31:24>(v2054)
  t568 = extract<23:16>(v2054)
  t569 = extract<15:8>(v2054)
  t570 = extract<63:56>(v2058)
  t571 = extract<55:48>(v2058)
  t572 = extract<47:40>(v2058)
  t573 = extract<39:32>(v2058)
  t574 = extract<31:24>(v2058)
  t575 = extract<23:16>(v2058)
  t576 = extract<15:8>(v2058)
  t577 = extract<63:56>(v2056)
  t578 = extract<55:48>(v2056)
  t579 = extract<47:40>(v2056)
  t580 = extract<39:32>(v2056)
  t581 = extract<31:24>(v2056)
  t582 = extract<23:16>(v2056)
  t583 = extract<15:8>(v2056)
  t584 = extract<63:56>(v2051)
  t585 = extract<55:48>(v2051)
  t586 = extract<47:40>(v2051)
  t587 = extract<39:32>(v2051)
  t588 = extract<31:24>(v2051)
  t589 = extract<23:16>(v2051)
  t590 = extract<15:8>(v2051)
  t591 = extract<63:56>(v2053)
  t592 = extract<55:48>(v2053)
  t593 = extract<47:40>(v2053)
  t594 = extract<39:32>(v2053)
  t595 = extract<31:24>(v2053)
  t596 = extract<23:16>(v2053)
  t597 = extract<15:8>(v2053)
  t598 = extract<63:56>(v2055)
  t599 = extract<55:48>(v2055)
  t600 = extract<47:40>(v2055)
  t601 = extract<39:32>(v2055)
  t602 = extract<31:24>(v2055)
  t603 = extract<23:16>(v2055)
  t604 = extract<15:8>(v2055)
  t605 = extract<63:56>(v2057)
  t606 = extract<55:48>(v2057)
  t607 = extract<47:40>(v2057)
  t608 = extract<39:32>(v2057)
  t609 = extract<31:24>(v2057)
  t610 = extract<23:16>(v2057)
  t611 = extract<15:8>(v2057)
  t612 = extract<63:56>(v2403)
  t613 = extract<55:48>(v2403)
  t614 = extract<47:40>(v2403)
  t615 = extract<39:32>(v2403)
  t616 = extract<31:24>(v2403)
  t617 = extract<23:16>(v2403)
  t618 = extract<15:8>(v2403)
  t619 = extract<63:56>(v2059)
  t620 = extract<55:48>(v2059)
  t621 = extract<47:40>(v2059)
  t622 = extract<39:32>(v2059)
  t623 = extract<31:24>(v2059)
  t624 = extract<23:16>(v2059)
  t625 = extract<15:8>(v2059)
  t626 = extract<63:56>(v2049)
  t627 = extract<55:48>(v2049)
  t628 = extract<47:40>(v2049)
  t629 = extract<39:32>(v2049)
  t630 = extract<31:24>(v2049)
  t631 = extract<23:16>(v2049)
  t632 = extract<15:8>(v2049)
  t633 = extract<63:56>(v2961)
  t634 = extract<55:48>(v2961)
  t635 = extract<47:40>(v2961)
  t636 = extract<39:32>(v2961)
  t637 = extract<31:24>(v2961)
  t638 = extract<23:16>(v2961)
  t639 = extract<15:8>(v2961)
  t640 = extract<63:56>(v3134)
  t641 = extract<55:48>(v3134)
  t642 = extract<47:40>(v3134)
  t643 = extract<39:32>(v3134)
  t644 = extract<31:24>(v3134)
  t645 = extract<23:16>(v3134)
  t646 = extract<15:8>(v3134)
  t647 = (v3310 - v3317)
  t648 = (extract<31:0>(v3329) & extract<31:0>(v3257))
  t649 = extract<63:56>(v3332)
  t650 = extract<55:48>(v3332)
  t651 = extract<47:40>(v3332)
  t652 = extract<39:32>(v3332)
  t653 = extract<31:24>(v3331)
  t654 = extract<23:16>(v3331)
  t655 = extract<15:8>(v3331)
  t656 = extract<63:56>(v3356)
  t657 = extract<55:48>(v3356)
  t658 = extract<47:40>(v3356)
  t659 = extract<39:32>(v3356)
  t660 = extract<31:24>(v3356)
  t661 = extract<23:16>(v3356)
  t662 = extract<15:8>(v3356)
  t663 = extract<63:56>(v3388)
  t664 = extract<55:48>(v3388)
  t665 = extract<47:40>(v3388)
  t666 = extract<39:32>(v3388)
  t667 = extract<31:24>(v3388)
  t668 = extract<23:16>(v3388)
  t669 = extract<15:8>(v3388)
  t670 = extract<63:56>(v3401)
  t671 = extract<55:48>(v3401)
  t672 = extract<47:40>(v3401)
  t673 = extract<39:32>(v3401)
  t674 = extract<31:24>(v3401)
  t675 = extract<23:16>(v3401)
  t676 = extract<15:8>(v3401)
  t677 = extract<63:56>(v3414)
  t678 = extract<55:48>(v3414)
  t679 = extract<47:40>(v3414)
  t680 = extract<39:32>(v3414)
  t681 = extract<31:24>(v3414)
  t682 = extract<23:16>(v3414)
  t683 = extract<15:8>(v3414)
  t684 = extract<31:0>(v2053)
  t685 = extract<63:56>(v3441)
  t686 = extract<55:48>(v3441)
  t687 = extract<47:40>(v3441)
  t688 = extract<39:32>(v3441)
  t689 = extract<63:56>(v3454)
  t690 = extract<55:48>(v3454)
  t691 = extract<47:40>(v3454)
  t692 = extract<39:32>(v3454)
  t693 = extract<31:24>(v3454)
  t694 = extract<23:16>(v3454)
  t695 = extract<15:8>(v3454)
  t696 = extract<63:56>(v3467)
  t697 = extract<55:48>(v3467)
  t698 = extract<47:40>(v3467)
  t699 = extract<39:32>(v3467)
  t700 = extract<31:24>(v3467)
  t701 = extract<23:16>(v3467)
  t702 = extract<15:8>(v3467)
  t703 = extract<63:56>(v3480)
  t704 = extract<55:48>(v3480)
  t705 = extract<47:40>(v3480)
  t706 = extract<39:32>(v3480)
  t707 = extract<31:24>(v3480)
  t708 = extract<23:16>(v3480)
  t709 = extract<15:8>(v3480)
  t710 = extract<31:0>(v3543)
  t711 = -(v3512)
  t712 = (v3586 - 0x38)
  t713 = ((extract<31:0>(v3574) + v3550) + zext<?>(v3595))
  t714 = extract<63:56>(v3508)
  t715 = extract<55:48>(v3508)
  t716 = extract<47:40>(v3508)
  t717 = extract<39:32>(v3508)
  t718 = extract<31:24>(v3508)
  t719 = extract<23:16>(v3508)
  t720 = extract<15:8>(v3508)
  t721 = -(v3831)
  t722 = (v3848 - v3831)
  t723 = ((extract<31:0>(v3888) + v3864) + zext<?>(v3892))
  t724 = extract<63:56>(v3914)
  t725 = extract<55:48>(v3914)
  t726 = extract<47:40>(v3914)
  t727 = extract<39:32>(v3914)
  t728 = extract<31:24>(v3914)
  t729 = extract<23:16>(v3914)
  t730 = extract<15:8>(v3914)
  t731 = extract<31:0>(v3638)
  t732 = extract<31:0>((v3943 + v3943))
  t733 = extract<63:56>(v3978)
  t734 = extract<55:48>(v3978)
  t735 = extract<47:40>(v3978)
  t736 = extract<39:32>(v3978)
  t737 = extract<31:24>(v3978)
  t738 = extract<23:16>(v3978)
  t739 = extract<15:8>(v3978)
  t740 = -((-(extract<7:0>((v3943 + v3943))) & 0x1f))
  t741 = extract<63:56>(v5215)
  t742 = extract<55:48>(v5215)
  t743 = extract<47:40>(v5215)
  t744 = extract<39:32>(v5215)
  t745 = extract<31:24>(v5215)
  t746 = extract<23:16>(v5215)
  t747 = extract<15:8>(v5215)
  t748 = (v5939 - v5946)
  t749 = (v6386 - v6393)
  t750 = extract<63:56>(v6533)
  t751 = extract<55:48>(v6533)
  t752 = extract<47:40>(v6533)
  t753 = extract<39:32>(v6533)
  t754 = extract<31:24>(v6533)
  t755 = extract<23:16>(v6533)
  t756 = extract<15:8>(v6533)
  t757 = extract<63:56>(v7022)
  t758 = extract<55:48>(v7022)
  t759 = extract<47:40>(v7022)
  t760 = extract<39:32>(v7022)
  t761 = extract<31:24>(v7022)
  t762 = extract<23:16>(v7022)
  t763 = extract<15:8>(v7022)
  t764 = extract<63:56>(v6924)
  t765 = extract<55:48>(v6924)
  t766 = extract<47:40>(v6924)
  t767 = extract<39:32>(v6924)
  t768 = extract<31:24>(v6924)
  t769 = extract<23:16>(v6924)
  t770 = extract<15:8>(v6924)
  t771 = extract<63:56>(v7198)
  t772 = extract<55:48>(v7198)
  t773 = extract<47:40>(v7198)
  t774 = extract<39:32>(v7198)
  t775 = extract<31:24>(v7198)
  t776 = extract<23:16>(v7198)
  t777 = extract<15:8>(v7198)
  t778 = extract<63:56>(v7484)
  t779 = extract<55:48>(v7484)
  t780 = extract<47:40>(v7484)
  t781 = extract<39:32>(v7484)
  t782 = extract<31:24>(v7484)
  t783 = extract<23:16>(v7484)
  t784 = extract<15:8>(v7484)
  t785 = extract<63:56>(v7571)
  t786 = extract<55:48>(v7571)
  t787 = extract<47:40>(v7571)
  t788 = extract<39:32>(v7571)
  t789 = extract<31:24>(v7571)
  t790 = extract<23:16>(v7571)
  t791 = extract<15:8>(v7571)
  t792 = extract<63:56>(v7657)
  t793 = extract<55:48>(v7657)
  t794 = extract<47:40>(v7657)
  t795 = extract<39:32>(v7657)
  t796 = extract<31:24>(v7657)
  t797 = extract<23:16>(v7657)
  t798 = extract<15:8>(v7657)
  t799 = extract<63:56>(v7702)
  t800 = extract<55:48>(v7702)
  t801 = extract<47:40>(v7702)
  t802 = extract<39:32>(v7702)
  t803 = extract<31:24>(v7702)
  t804 = extract<23:16>(v7702)
  t805 = extract<15:8>(v7702)
  t806 = extract<63:56>(v7795)
  t807 = extract<55:48>(v7795)
  t808 = extract<47:40>(v7795)
  t809 = extract<39:32>(v7795)
  t810 = extract<31:24>(v7795)
  t811 = extract<23:16>(v7795)
  t812 = extract<15:8>(v7795)
  t813 = extract<63:56>(v7822)
  t814 = extract<55:48>(v7822)
  t815 = extract<47:40>(v7822)
  t816 = extract<39:32>(v7822)
  t817 = extract<31:24>(v7822)
  t818 = extract<23:16>(v7822)
  t819 = extract<15:8>(v7822)
  t820 = (v7839 - v7850)
  t821 = (v7839 - v7880)
  t822 = extract<63:56>(v7927)
  t823 = extract<55:48>(v7927)
  t824 = extract<47:40>(v7927)
  t825 = extract<39:32>(v7927)
  t826 = extract<31:24>(v7927)
  t827 = extract<23:16>(v7927)
  t828 = extract<15:8>(v7927)
  t829 = extract<63:56>(v7962)
  t830 = extract<55:48>(v7962)
  t831 = extract<47:40>(v7962)
  t832 = extract<39:32>(v7962)
  t833 = extract<31:24>(v7962)
  t834 = extract<23:16>(v7962)
  t835 = extract<15:8>(v7962)
  t836 = extract<63:56>(v7981)
  t837 = extract<55:48>(v7981)
  t838 = extract<47:40>(v7981)
  t839 = extract<39:32>(v7981)
  t840 = extract<31:24>(v7981)
  t841 = extract<23:16>(v7981)
  t842 = extract<15:8>(v7981)
  t843 = extract<63:56>(v8020)
  t844 = extract<55:48>(v8020)
  t845 = extract<47:40>(v8020)
  t846 = extract<39:32>(v8020)
  t847 = extract<31:24>(v8020)
  t848 = extract<23:16>(v8020)
  t849 = extract<15:8>(v8020)
  t850 = extract<63:56>(v8033)
  t851 = extract<55:48>(v8033)
  t852 = extract<47:40>(v8033)
  t853 = extract<39:32>(v8033)
  t854 = extract<31:24>(v8033)
  t855 = extract<23:16>(v8033)
  t856 = extract<15:8>(v8033)
  t857 = extract<63:56>(v8059)
  t858 = extract<55:48>(v8059)
  t859 = extract<47:40>(v8059)
  t860 = extract<39:32>(v8059)
  t861 = extract<31:24>(v8059)
  t862 = extract<23:16>(v8059)
  t863 = extract<15:8>(v8059)
  t864 = extract<63:56>(v8085)
  t865 = extract<55:48>(v8085)
  t866 = extract<47:40>(v8085)
  t867 = extract<39:32>(v8085)
  t868 = extract<31:24>(v8085)
  t869 = extract<23:16>(v8085)
  t870 = extract<15:8>(v8085)
  t871 = extract<63:56>(v8098)
  t872 = extract<55:48>(v8098)
  t873 = extract<47:40>(v8098)
  t874 = extract<39:32>(v8098)
  t875 = extract<31:24>(v8098)
  t876 = extract<23:16>(v8098)
  t877 = extract<15:8>(v8098)
  t878 = extract<63:56>(v8111)
  t879 = extract<55:48>(v8111)
  t880 = extract<47:40>(v8111)
  t881 = extract<39:32>(v8111)
  t882 = extract<31:24>(v8111)
  t883 = extract<23:16>(v8111)
  t884 = extract<15:8>(v8111)
  t885 = extract<63:56>(v8150)
  t886 = extract<55:48>(v8150)
  t887 = extract<47:40>(v8150)
  t888 = extract<39:32>(v8150)
  t889 = extract<31:24>(v8150)
  t890 = extract<23:16>(v8150)
  t891 = extract<15:8>(v8150)
  t892 = extract<31:0>(v8353)
  t893 = (v8355 ^ 0x573e)
  t894 = (v8358 + 0xffff9285)
  t895 = (v8353 - v8375)
  t896 = extract<15:8>(v8366)
  t897 = extract<15:0>(v8366)
  t898 = extract<63:56>(v9153)
  t899 = extract<55:48>(v9153)
  t900 = extract<47:40>(v9153)
  t901 = extract<39:32>(v9153)
  t902 = extract<31:24>(v9153)
  t903 = extract<23:16>(v9153)
  t904 = extract<15:8>(v9153)
  t905 = extract<63:56>(v9265)
  t906 = extract<55:48>(v9265)
  t907 = extract<47:40>(v9265)
  t908 = extract<39:32>(v9265)
  t909 = extract<31:24>(v9265)
  t910 = extract<23:16>(v9265)
  t911 = extract<15:8>(v9265)
  t912 = extract<63:56>(v9475)
  t913 = extract<55:48>(v9475)
  t914 = extract<47:40>(v9475)
  t915 = extract<39:32>(v9475)
  t916 = extract<31:24>(v9475)
  t917 = extract<23:16>(v9475)
  t918 = extract<15:8>(v9475)
  t919 = extract<63:56>(v9523)
  t920 = extract<55:48>(v9523)
  t921 = extract<47:40>(v9523)
  t922 = extract<39:32>(v9523)
  t923 = extract<31:24>(v9523)
  t924 = extract<23:16>(v9523)
  t925 = extract<15:8>(v9523)
  t926 = extract<63:56>(v9330)
  t927 = extract<55:48>(v9330)
  t928 = extract<47:40>(v9330)
  t929 = extract<39:32>(v9330)
  t930 = extract<31:24>(v9330)
  t931 = extract<23:16>(v9330)
  t932 = extract<15:8>(v9330)
  t933 = extract<63:56>(v9630)
  t934 = extract<55:48>(v9630)
  t935 = extract<47:40>(v9630)
  t936 = extract<39:32>(v9630)
  t937 = extract<31:24>(v9630)
  t938 = extract<23:16>(v9630)
  t939 = extract<15:8>(v9630)
  t940 = extract<63:56>(v9661)
  t941 = extract<55:48>(v9661)
  t942 = extract<47:40>(v9661)
  t943 = extract<39:32>(v9661)
  t944 = extract<31:24>(v9661)
  t945 = extract<23:16>(v9661)
  t946 = extract<15:8>(v9661)
  t947 = extract<63:56>(v9691)
  t948 = extract<55:48>(v9691)
  t949 = extract<47:40>(v9691)
  t950 = extract<39:32>(v9691)
  t951 = extract<31:24>(v9691)
  t952 = extract<23:16>(v9691)
  t953 = extract<15:8>(v9691)
  t954 = extract<63:56>(v9714)
  t955 = extract<55:48>(v9714)
  t956 = extract<47:40>(v9714)
  t957 = extract<39:32>(v9714)
  t958 = extract<31:24>(v9714)
  t959 = extract<23:16>(v9714)
  t960 = extract<15:8>(v9714)
  t961 = extract<63:56>(v14977)
  t962 = extract<55:48>(v14977)
  t963 = extract<47:40>(v14977)
  t964 = extract<39:32>(v14977)
  t965 = extract<31:24>(v14977)
  t966 = extract<23:16>(v14977)
  t967 = extract<15:8>(v14977)
  t968 = extract<63:56>(v15054)
  t969 = extract<55:48>(v15054)
  t970 = extract<47:40>(v15054)
  t971 = extract<39:32>(v15054)
  t972 = extract<31:24>(v15054)
  t973 = extract<23:16>(v15054)
  t974 = extract<15:8>(v15054)
  t975 = extract<63:56>(v15423)
  t976 = extract<55:48>(v15423)
  t977 = extract<47:40>(v15423)
  t978 = extract<39:32>(v15423)
  t979 = extract<31:24>(v15423)
  t980 = extract<23:16>(v15423)
  t981 = extract<15:8>(v15423)
  t982 = extract<31:0>(v14933)
  t983 = (extract<31:0>(v15931) & extract<31:0>(v15933))
  t984 = extract<63:56>(v15936)
  t985 = extract<55:48>(v15936)
  t986 = extract<47:40>(v15936)
  t987 = extract<39:32>(v15936)
  t988 = extract<31:24>(v15935)
  t989 = extract<23:16>(v15935)
  t990 = extract<15:8>(v15935)
  t991 = (extract<31:0>(v16022) & extract<31:0>(v15933))
  t992 = extract<63:56>(v16025)
  t993 = extract<55:48>(v16025)
  t994 = extract<47:40>(v16025)
  t995 = extract<39:32>(v16025)
  t996 = extract<31:24>(v16024)
  t997 = extract<23:16>(v16024)
  t998 = extract<15:8>(v16024)
  t999 = extract<63:56>(v16092)
  t1000 = extract<55:48>(v16092)
  t1001 = extract<47:40>(v16092)
  t1002 = extract<39:32>(v16092)
  t1003 = extract<31:24>(v16092)
  t1004 = extract<23:16>(v16092)
  t1005 = extract<15:8>(v16092)
  t1006 = extract<31:0>(v16247)
  t1007 = (v16249 ^ 0x7d)
  t1008 = (v16252 + 0xee3ff81b)
  t1009 = (extract<7:0>(v16247) & (((~(v8386) & ~(v8390)) == 1) ? 0x1 : 0x0))
  t1010 = zext<?>(v16440)
  t1011 = extract<63:56>(v16442)
  t1012 = extract<55:48>(v16442)
  t1013 = extract<47:40>(v16442)
  t1014 = extract<39:32>(v16442)
  t1015 = extract<31:24>(v16441)
  t1016 = extract<23:16>(v16441)
  t1017 = extract<15:8>(v16441)
  t1018 = extract<63:56>(v16565)
  t1019 = extract<55:48>(v16565)
  t1020 = extract<47:40>(v16565)
  t1021 = extract<39:32>(v16565)
  t1022 = extract<31:24>(v16565)
  t1023 = extract<23:16>(v16565)
  t1024 = extract<15:8>(v16565)
  t1025 = extract<31:0>(v16421)
  t1026 = extract<63:56>(v16732)
  t1027 = extract<55:48>(v16732)
  t1028 = extract<47:40>(v16732)
  t1029 = extract<39:32>(v16732)
  t1030 = extract<63:56>(v16812)
  t1031 = extract<55:48>(v16812)
  t1032 = extract<47:40>(v16812)
  t1033 = extract<39:32>(v16812)
  t1034 = extract<31:24>(v16812)
  t1035 = extract<23:16>(v16812)
  t1036 = extract<15:8>(v16812)
  t1037 = (v18207 & concat(v8634, v8635, v8636, v8637))
  t1038 = extract<63:56>(v18216)
  t1039 = extract<55:48>(v18216)
  t1040 = extract<47:40>(v18216)
  t1041 = extract<39:32>(v18216)
  t1042 = extract<31:24>(v18215)
  t1043 = extract<23:16>(v18215)
  t1044 = extract<15:8>(v18215)
  t1045 = extract<63:56>(v18242)
  t1046 = extract<55:48>(v18242)
  t1047 = extract<47:40>(v18242)
  t1048 = extract<39:32>(v18242)
  t1049 = extract<31:24>(v18242)
  t1050 = extract<23:16>(v18242)
  t1051 = extract<15:8>(v18242)
  t1052 = extract<63:56>(v18261)
  t1053 = extract<55:48>(v18261)
  t1054 = extract<47:40>(v18261)
  t1055 = extract<39:32>(v18261)
  t1056 = extract<31:24>(v18261)
  t1057 = extract<23:16>(v18261)
  t1058 = extract<15:8>(v18261)
  t1059 = (extract<7:0>(v16421) ^ 0x1)
  t1060 = zext<?>(v18304)
  t1061 = (v18304 | v7877)
  t1062 = zext<?>(v18317)
  t1063 = extract<63:56>(v18335)
  t1064 = extract<55:48>(v18335)
  t1065 = extract<47:40>(v18335)
  t1066 = extract<39:32>(v18335)
  t1067 = extract<31:24>(v18335)
  t1068 = extract<23:16>(v18335)
  t1069 = extract<15:8>(v18335)
  t1070 = extract<63:56>(v18359)
  t1071 = extract<55:48>(v18359)
  t1072 = extract<47:40>(v18359)
  t1073 = extract<39:32>(v18359)
  t1074 = extract<31:24>(v18359)
  t1075 = extract<23:16>(v18359)
  t1076 = extract<15:8>(v18359)
  t1077 = (v18305 & 0x1)
  t1078 = extract<63:56>(v18379)
  t1079 = extract<55:48>(v18379)
  t1080 = extract<47:40>(v18379)
  t1081 = extract<39:32>(v18379)
  t1082 = extract<31:24>(v18378)
  t1083 = extract<23:16>(v18378)
  t1084 = extract<15:8>(v18378)
  t1085 = extract<31:0>(v18399)
  t1086 = (v18401 & 0x7ffffff)
  t1087 = extract<31:0>(v18414)
  t1088 = (v18421 | 0x1fffff)
  t1089 = extract<31:0>((0xffffffffffffffff + v16602))
  t1090 = (v18434 & 0x7ffffff)
  t1091 = (v18437 - 0x7ffffff)
  t1092 = (v18404 - v18437)
  t1093 = (extract<31:0>(v18414) + extract<31:0>(v18460))
  t1094 = extract<31:0>((v18480 + v18424))
  t1095 = (v18488 & 0x7ffffff)
  t1096 = (v18488 - v18426)
  t1097 = (v18503 - extract<31:0>(v18477))
  t1098 = (0x7ffffff & v18512)
  t1099 = (v18536 & 0x7ffffff)
  t1100 = (v18495 - 0x1fffff)
  t1101 = (v18479 & 0x7ffffff)
  t1102 = (extract<31:0>(v18585) & extract<31:0>(v18460))
  t1103 = (v18587 | extract<31:0>(v18569))
  t1104 = (v18521 - v18495)
  t1105 = (v18426 + extract<31:0>(v18477))
  t1106 = -(v18620)
  t1107 = (v18629 & 0x7e00001)
  t1108 = (extract<31:0>(v18652) & extract<31:0>(v18477))
  t1109 = (v18654 | extract<31:0>(v18618))
  t1110 = (v18595 - v18662)
  t1111 = extract<31:0>(v18704)
  t1112 = (v18713 | 0x7fff)
  t1113 = (extract<31:0>(v18704) - v18716)
  t1114 = (v18724 + 0x7fff)
  t1115 = extract<63:56>(v18839)
  t1116 = extract<55:48>(v18839)
  t1117 = extract<47:40>(v18839)
  t1118 = extract<39:32>(v18839)
  t1119 = extract<31:24>(v18839)
  t1120 = extract<23:16>(v18839)
  t1121 = extract<15:8>(v18839)
  t1122 = extract<63:56>(v18897)
  t1123 = extract<55:48>(v18897)
  t1124 = extract<47:40>(v18897)
  t1125 = extract<39:32>(v18897)
  t1126 = extract<31:24>(v18897)
  t1127 = extract<23:16>(v18897)
  t1128 = extract<15:8>(v18897)
  t1129 = extract<63:56>(v19317)
  t1130 = extract<55:48>(v19317)
  t1131 = extract<47:40>(v19317)
  t1132 = extract<39:32>(v19317)
  t1133 = extract<31:24>(v19317)
  t1134 = extract<23:16>(v19317)
  t1135 = extract<15:8>(v19317)
  t1136 = extract<63:56>(v19356)
  t1137 = extract<55:48>(v19356)
  t1138 = extract<47:40>(v19356)
  t1139 = extract<39:32>(v19356)
  t1140 = extract<31:24>(v19356)
  t1141 = extract<23:16>(v19356)
  t1142 = extract<15:8>(v19356)
  t1143 = extract<63:56>(v21480)
  t1144 = extract<55:48>(v21480)
  t1145 = extract<47:40>(v21480)
  t1146 = extract<39:32>(v21480)
  t1147 = extract<31:24>(v21480)
  t1148 = extract<23:16>(v21480)
  t1149 = extract<15:8>(v21480)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414e6eea: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14222ed55: mov rbp, rsp
    rbp = v2770;

    // 0x14222ed5f: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14222ed67: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14222ed8f: mov r14, rdi
    r14 = v2822;

    // 0x14222eda0: mov rsi, rbx
    rsi = v2828;

    // 0x14222edb3: mov rsi, rcx
    rsi = v2859;

    // 0x14222edb6: imul rsi, rdi
    rsi = v2867;

    // 0x14222edce: mov rax, r8
    rax = v2890;

    // 0x14222ee08: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x14222ee1e: sub rcx, r8
    rcx = v2987;

    // 0x14222ee2b: add rdx, r8
    rdx = v3015;

    // 0x14222ee2e: add rdx, rcx
    rdx = v3023;

    // 0x14222ee3f: imul rax, rdi
    rax = t1;

    // 0x14222ee4d: mov rdi, rax
    rdi = v3043;

    // 0x14222ee50: xor rdi, rsi
    rdi = t2;

    // 0x14222ee53: imul rdi, rsi
    rdi = t3;

    // 0x14222ee57: mov rcx, rdi
    rcx = v3058;

    // 0x14222ee5a: shr rcx, 0x3c
    rcx = t4;

    // 0x14222ee5e: mov r15, rdi
    r15 = v3058;

    // 0x14222ee61: shr r15, 0x20
    r15 = t5;

    // 0x14222ee65: shr r15, cl
    r15 = t6;

    // 0x14222ee72: mov r9, rax
    r9 = v3043;

    // 0x14222ee75: xor r9, r8
    r9 = t7;

    // 0x14222ee78: imul r9, r8
    r9 = t8;

    // 0x14222ee7c: mov rcx, r9
    rcx = v3098;

    // 0x14222ee7f: shr rcx, 0x3c
    rcx = t9;

    // 0x14222ee83: mov r10, r9
    r10 = v3098;

    // 0x14222ee86: shr r10, 0x20
    r10 = t10;

    // 0x14222ee8a: shr r10, cl
    r10 = t11;

    // 0x14222ee8d: xor r15, rdi
    r15 = t12;

    // 0x14222ee90: imul r15, rsi
    r15 = t13;

    // 0x14222ee94: xor r10, r9
    r10 = t14;

    // 0x14222ee97: imul r10, r8
    r10 = t15;

    // 0x14222ee9b: xor r10, r15
    r10 = t16;

    // 0x14222eea8: xor rdi, r10
    rdi = t17;

    // 0x14222eeb5: mov r8, rax
    r8 = v3043;

    // 0x14222eeb8: xor r8, rsi
    r8 = t18;

    // 0x14222eebb: imul r8, rsi
    r8 = t19;

    // 0x14222eebf: mov rcx, r8
    rcx = v3176;

    // 0x14222eec2: shr rcx, 0x3c
    rcx = t20;

    // 0x14222eec6: mov r9, r8
    r9 = v3176;

    // 0x14222eec9: shr r9, 0x20
    r9 = t21;

    // 0x14222eecd: shr r9, cl
    r9 = t22;

    // 0x14222eed0: xor r9, r8
    r9 = t23;

    // 0x14222eed3: imul r9, rsi
    r9 = t24;

    // 0x14222eedb: xor r9, r15
    r9 = t25;

    // 0x14222eee8: xor rcx, r9
    rcx = t26;

    // 0x14222eeed: or rcx, rdi
    rcx = t27;

    // 0x14222eef0: sete sil
    rsi = t28;

    // 0x14222eefe: mov r8, rax
    r8 = v3043;

    // 0x14222ef01: xor r8, rdi
    r8 = t29;

    // 0x14222ef04: imul r8, rdi
    r8 = t30;

    // 0x14222ef08: mov rcx, r8
    rcx = v3270;

    // 0x14222ef0b: shr rcx, 0x3c
    rcx = t31;

    // 0x14222ef0f: mov r9, r8
    r9 = v3270;

    // 0x14222ef12: shr r9, 0x20
    r9 = t32;

    // 0x14222ef16: shr r9, cl
    r9 = t33;

    // 0x14222ef19: xor r9, r8
    r9 = t34;

    // 0x14222ef1c: imul r9, rdi
    r9 = t35;

    // 0x14222ef20: xor r9, r15
    r9 = t36;

    // 0x14222ef35: sete dil
    rdi = t37;

    // 0x14222ef39: and edi, esi
    rdi = t38;

    // 0x14222ef49: imul rcx, rdi
    rcx = t39;

    // 0x14222ef4d: add rcx, qword ptr [r12 + 0xc0]
    rcx = t40;

    // 0x14222ef5c: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14222ef67: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14222ef73: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14222ef7f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14222ef8e: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x14222ef9a: mov ecx, dword ptr [r12 + 0xf8]
    rcx = t41;

    // 0x14222efa9: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14222efb5: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14222efc1: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14222efe8: mov rsi, rdx
    rsi = v3495;

    // 0x14222efee: mov r15, rax
    r15 = v3043;

    // 0x14222eff1: lea rdi, [rdx + rax]
    rdi = v3043;

    // 0x14222eff5: and rdi, rcx
    rdi = t42;

    // 0x14222eff8: mov r8, rdx
    r8 = v3495;

    // 0x14222effb: mov r10, rdx
    r10 = v3495;

    // 0x14222f009: mov rdx, rax
    rdx = v3043;

    // 0x14222f00c: shr rdx, 0x24
    rdx = t43;

    // 0x14222f010: add r8d, edx
    r8 = t44;

    // 0x14222f019: seta r9b
    r9 = t45;

    // 0x14222f01d: lea rsi, [r10 + rax]
    rsi = v3043;

    // 0x14222f021: add rsi, 0x38
    rsi = t46;

    // 0x14222f025: and rsi, rcx
    rsi = t47;

    // 0x14222f02c: adc r9d, r8d
    r9 = t48;

    // 0x14222f02f: shl r9, 0x24
    r9 = t49;

    // 0x14222f033: or r9, rsi
    r9 = t50;

    // 0x14222f03d: sub rsi, r9
    rsi = t51;

    // 0x14222f040: imul rsi, r14
    rsi = v3626;

    // 0x14222f044: mov sil, byte ptr [rsi + r9]
    rsi = t52;

    // 0x14222f069: mov rax, r8
    rax = v3670;

    // 0x14222f06c: imul rax, r14
    rax = v3678;

    // 0x14222f070: mov rbx, r14
    rbx = v2824;

    // 0x14222f09a: mov r11, qword ptr [rbp - 0x50]
    r11 = v2792;

    // 0x14222f0a4: mov r14, qword ptr [rbp - 0x18]
    r14 = v2890;

    // 0x14222f0ac: sub r8, r10
    r8 = v3732;

    // 0x14222f0af: add rdi, r10
    rdi = v3750;

    // 0x14222f0b2: mov r10, qword ptr [rbp - 0x10]
    r10 = v2974;

    // 0x14222f0ba: add rdi, r8
    rdi = v3772;

    // 0x14222f0d2: mov rax, r9
    rax = v3796;

    // 0x14222f0df: lea rdi, [r9 + r15]
    rdi = v3508;

    // 0x14222f0e3: and rdi, rcx
    rdi = t53;

    // 0x14222f0e6: lea r8, [r9 + r15]
    r8 = v3508;

    // 0x14222f0ea: add r8, 0x38
    r8 = t54;

    // 0x14222f0ee: and r8, rcx
    r8 = t55;

    // 0x14222f0f1: mov rcx, r9
    rcx = v3796;

    // 0x14222f0f8: add ecx, edx
    rcx = t56;

    // 0x14222f0ff: seta dl
    rdx = t57;

    // 0x14222f105: adc edx, ecx
    rdx = t58;

    // 0x14222f107: shl rdx, 0x24
    rdx = t59;

    // 0x14222f10b: or rdx, r8
    rdx = t60;

    // 0x14222f10e: mov r9, rdx
    r9 = v3914;

    // 0x14222f123: mov ecx, esi
    rcx = t61;

    // 0x14222f125: and cl, r8b
    rcx = t62;

    // 0x14222f128: lea eax, [rsi + r8]
    rax = t63;

    // 0x14222f12c: mov edx, eax
    rdx = t63;

    // 0x14222f12e: lea edi, [rcx + rcx]
    rdi = t64;

    // 0x14222f131: sub al, dil
    rax = t65;

    // 0x14222f13b: mov r15, rdi
    r15 = v3966;

    // 0x14222f13e: sub r15, r9
    r15 = t66;

    // 0x14222f141: imul r15, rbx
    r15 = v3970;

    // 0x14222f156: and dl, 0x1f
    rdx = t67;

    // 0x14222f159: shr sil, 5
    rsi = t52;

    // 0x14222f164: shr cl, 4
    rcx = t62;

    // 0x14222f16c: and al, 0x1f
    rax = t68;

    // 0x14222f170: sbb r9b, cl
    r9 = t69;

    // 0x14222f173: shl r9b, 5
    r9 = t70;

    // 0x14222f177: or r9b, al
    r9 = t71;

    // 0x14222f184: mov r13, qword ptr [rbp - 0x20]
    r13 = v2794;

    // 0x14222f18b: mov rcx, r11
    rcx = v3740;

    // 0x14222f18e: mov rsi, rdi
    rsi = v3966;

    // 0x14222f1b8: add rsi, rdx
    rsi = v4109;

    // 0x14222f1bf: sub rax, rdx
    rax = v4146;

    // 0x14222f1cf: mov r11, rcx
    r11 = v4187;

    // 0x14222f1d7: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3427;

    // 0x14222f1db: mov rdx, rdi
    rdx = v4199;

    // 0x14222f1ef: mov rax, r13
    rax = v4224;

    // 0x14222f1fd: mov rsi, r8
    rsi = v4237;

    // 0x14222f20f: add rsi, rcx
    rsi = v4250;

    // 0x14222f212: mov rcx, rsi
    rcx = v4265;

    // 0x14222f215: add rsi, rax
    rsi = v4230;

    // 0x14222f26c: mov r11, rsi
    r11 = v4275;

    // 0x14222f27c: mov rax, rsi
    rax = v4275;

    // 0x14222f2c4: mov r12, qword ptr [rbp - 0x38]
    r12 = v3427;

    // 0x14222f2c8: mov rcx, r12
    rcx = v4554;

    // 0x14222f2db: mov rdi, r10
    rdi = v4318;

    // 0x14222f2e4: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4300;

    // 0x14222f336: mov rax, qword ptr [rbp - 0x28]
    rax = v3914;

    // 0x14222f33a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3978;

    // 0x14222f352: mov r9, rax
    r9 = v4778;

    // 0x14222f35f: mov r8, r12
    r8 = v4554;

    // 0x14222f362: mov rsi, r12
    rsi = v4554;

    // 0x14222f373: mov rax, rsi
    rax = v4806;

    // 0x14222f379: mov rcx, rax
    rcx = v4817;

    // 0x14222f3a7: add rax, rcx
    rax = v4822;

    // 0x14222f3b6: mov rdi, rax
    rdi = v4869;

    // 0x14222f3bc: add rdi, rdi
    rdi = v4889;

    // 0x14222f3bf: add rcx, rax
    rcx = v4885;

    // 0x14222f3c2: mov rdx, rcx
    rdx = v4904;

    // 0x14222f3c5: sub rcx, rdi
    rcx = v4904;

    // 0x14222f3ce: mov r10, rax
    r10 = v4869;

    // 0x14222f3e2: mov rdi, rax
    rdi = v4869;

    // 0x14222f41a: mov rax, r10
    rax = v5054;

    // 0x14222f428: mov r12, qword ptr [rbp - 0x10]
    r12 = v2974;

    // 0x14222f43a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3508;

    // 0x14222f441: xor rdi, rdx
    rdi = t72;

    // 0x14222f444: imul rdi, rdx
    rdi = t73;

    // 0x14222f448: mov rcx, rdi
    rcx = v5110;

    // 0x14222f44b: shr rcx, 0x3c
    rcx = t74;

    // 0x14222f44f: mov rsi, rdi
    rsi = v5110;

    // 0x14222f452: shr rsi, 0x20
    rsi = t75;

    // 0x14222f456: shr rsi, cl
    rsi = t76;

    // 0x14222f459: add rax, r9
    rax = v4824;

    // 0x14222f45c: mov rcx, qword ptr [rbp - 8]
    rcx = v4158;

    // 0x14222f460: mov r9, qword ptr [rbp - 0x68]
    r9 = v4283;

    // 0x14222f468: xor rsi, rdi
    rsi = t77;

    // 0x14222f46b: imul rsi, rdx
    rsi = t78;

    // 0x14222f46f: mov rdi, rsi
    rdi = v5169;

    // 0x14222f47c: mov rsi, r8
    rsi = v4802;

    // 0x14222f47f: xor rsi, rax
    rsi = v5175;

    // 0x14222f486: mov rcx, rsi
    rcx = v5186;

    // 0x14222f48d: mov rdx, rsi
    rdx = v5186;

    // 0x14222f494: shr rdx, cl
    rdx = v5201;

    // 0x14222f497: xor rdi, qword ptr [rbp - 0x48]
    rdi = t79;

    // 0x14222f49b: mov r9, rdi
    r9 = v5215;

    // 0x14222f4b6: mov rdi, r8
    rdi = v4802;

    // 0x14222f4b9: xor rdi, rsi
    rdi = v5246;

    // 0x14222f4c0: mov rcx, rdi
    rcx = v5257;

    // 0x14222f4c7: mov rax, rdi
    rax = v5257;

    // 0x14222f4f2: mov rsi, r8
    rsi = v4802;

    // 0x14222f4f5: mov r11, r8
    r11 = v4802;

    // 0x14222f4f8: xor rsi, rdx
    rsi = v5313;

    // 0x14222f4ff: mov rcx, rsi
    rcx = v5326;

    // 0x14222f506: mov r8, rsi
    r8 = v5326;

    // 0x14222f531: add rsi, r9
    rsi = t80;

    // 0x14222f534: imul rsi, qword ptr [rbp - 0x30]
    rsi = t81;

    // 0x14222f539: mov r14, qword ptr [rbp - 0x20]
    r14 = v2794;

    // 0x14222f540: mov r15, qword ptr [rbp - 0x78]
    r15 = v2824;

    // 0x14222f555: sub rdx, rsi
    rdx = t82;

    // 0x14222f558: imul rdx, r8
    rdx = v5422;

    // 0x14222f56c: mov r8, r11
    r8 = v5317;

    // 0x14222f56f: xor r8, rdi
    r8 = v5443;

    // 0x14222f576: mov rcx, r8
    rcx = v5454;

    // 0x14222f57d: mov r9, r8
    r9 = v5454;

    // 0x14222f58e: mov r8, r15
    r8 = v5400;

    // 0x14222f5aa: mov rbx, rdi
    rbx = v5527;

    // 0x14222f5bb: mov r9, r11
    r9 = v5317;

    // 0x14222f5be: xor r9, r8
    r9 = v5533;

    // 0x14222f5c5: mov rcx, r9
    rcx = v5544;

    // 0x14222f5cc: mov r11, r9
    r11 = v5544;

    // 0x14222f5e6: add rdx, rsi
    rdx = t83;

    // 0x14222f5e9: sub r11, rdx
    r11 = t84;

    // 0x14222f5f6: add rsi, r11
    rsi = t85;

    // 0x14222f603: mov r15, qword ptr [rbp - 0x80]
    r15 = v3467;

    // 0x14222f607: mov r8, r15
    r8 = v5637;

    // 0x14222f60a: xor r8, rdi
    r8 = t86;

    // 0x14222f60d: imul r8, rdi
    r8 = t87;

    // 0x14222f611: mov rcx, r8
    rcx = v5648;

    // 0x14222f614: shr rcx, 0x3c
    rcx = t88;

    // 0x14222f618: mov rax, r8
    rax = v5648;

    // 0x14222f61b: shr rax, 0x20
    rax = t89;

    // 0x14222f61f: shr rax, cl
    rax = t90;

    // 0x14222f626: add rsi, rdx
    rsi = v5609;

    // 0x14222f629: xor rax, r8
    rax = t91;

    // 0x14222f62c: imul rax, rdi
    rax = t92;

    // 0x14222f63a: mov r8, r15
    r8 = v5637;

    // 0x14222f63d: xor r8, rdi
    r8 = t93;

    // 0x14222f640: imul r8, rdi
    r8 = t94;

    // 0x14222f644: mov rcx, r8
    rcx = v5711;

    // 0x14222f647: shr rcx, 0x3c
    rcx = t95;

    // 0x14222f64b: mov rdx, r8
    rdx = v5711;

    // 0x14222f64e: shr rdx, 0x20
    rdx = t96;

    // 0x14222f652: shr rdx, cl
    rdx = t97;

    // 0x14222f655: xor rdx, r8
    rdx = t98;

    // 0x14222f658: imul rdx, rdi
    rdx = t99;

    // 0x14222f65c: xor rdx, rax
    rdx = t100;

    // 0x14222f669: mov r8, r15
    r8 = v5637;

    // 0x14222f66c: xor r8, rdi
    r8 = t101;

    // 0x14222f66f: imul r8, rdi
    r8 = t102;

    // 0x14222f673: mov rcx, r8
    rcx = v5769;

    // 0x14222f676: shr rcx, 0x3c
    rcx = t103;

    // 0x14222f67a: mov r9, r8
    r9 = v5769;

    // 0x14222f67d: shr r9, 0x20
    r9 = t104;

    // 0x14222f681: shr r9, cl
    r9 = t105;

    // 0x14222f68e: xor rcx, rdx
    rcx = t106;

    // 0x14222f691: xor r9, r8
    r9 = t107;

    // 0x14222f694: imul r9, rdi
    r9 = t108;

    // 0x14222f698: xor r9, rax
    r9 = t109;

    // 0x14222f6a5: xor rdx, r9
    rdx = t110;

    // 0x14222f6a8: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2890;

    // 0x14222f6bb: sub r9, rsi
    r9 = t111;

    // 0x14222f6ca: or rdx, rcx
    rdx = t112;

    // 0x14222f6cd: sete dl
    rdx = t113;

    // 0x14222f6d0: and dl, dil
    rdx = t114;

    // 0x14222f6dd: mov r8, r15
    r8 = v5637;

    // 0x14222f6e0: xor r8, rdi
    r8 = t115;

    // 0x14222f6e3: imul r8, rdi
    r8 = t116;

    // 0x14222f6e7: mov rcx, r8
    rcx = v5899;

    // 0x14222f6ea: shr rcx, 0x3c
    rcx = t117;

    // 0x14222f6ee: mov r11, r8
    r11 = v5899;

    // 0x14222f6f1: shr r11, 0x20
    r11 = t118;

    // 0x14222f6f5: shr r11, cl
    r11 = t119;

    // 0x14222f6f8: xor r11, r8
    r11 = t120;

    // 0x14222f6fb: imul r11, rdi
    r11 = t121;

    // 0x14222f6ff: xor r11, rax
    r11 = t122;

    // 0x14222f715: sete r10b
    r10 = t123;

    // 0x14222f72d: mov r8, r15
    r8 = v5637;

    // 0x14222f730: xor r8, rdi
    r8 = t124;

    // 0x14222f733: imul r8, rdi
    r8 = t125;

    // 0x14222f737: mov rcx, r8
    rcx = v5991;

    // 0x14222f73a: shr rcx, 0x3c
    rcx = t126;

    // 0x14222f73e: mov rdx, r8
    rdx = v5991;

    // 0x14222f741: shr rdx, 0x20
    rdx = t127;

    // 0x14222f745: shr rdx, cl
    rdx = t128;

    // 0x14222f748: xor rdx, r8
    rdx = t129;

    // 0x14222f74b: imul rdx, rdi
    rdx = t130;

    // 0x14222f74f: xor rdx, rax
    rdx = t131;

    // 0x14222f752: sub rdx, rsi
    rdx = t132;

    // 0x14222f755: sub rdx, r9
    rdx = v6038;

    // 0x14222f762: mov r13, qword ptr [rbp - 0x40]
    r13 = v3454;

    // 0x14222f766: mov r11, r13
    r11 = v6056;

    // 0x14222f769: xor r11, r8
    r11 = t133;

    // 0x14222f76c: imul r11, r8
    r11 = t134;

    // 0x14222f770: mov rcx, r11
    rcx = v6067;

    // 0x14222f773: shr rcx, 0x3c
    rcx = t135;

    // 0x14222f777: mov rdi, r11
    rdi = v6067;

    // 0x14222f77a: shr rdi, 0x20
    rdi = t136;

    // 0x14222f77e: shr rdi, cl
    rdi = t137;

    // 0x14222f78b: add rax, rdx
    rax = t138;

    // 0x14222f78e: xor rdi, r11
    rdi = t139;

    // 0x14222f791: imul rdi, r8
    rdi = t140;

    // 0x14222f79f: mov r11, r13
    r11 = v6056;

    // 0x14222f7a2: xor r11, r8
    r11 = t141;

    // 0x14222f7a5: imul r11, r8
    r11 = t142;

    // 0x14222f7a9: mov rcx, r11
    rcx = v6128;

    // 0x14222f7ac: shr rcx, 0x3c
    rcx = t143;

    // 0x14222f7b0: mov rdx, r11
    rdx = v6128;

    // 0x14222f7b3: shr rdx, 0x20
    rdx = t144;

    // 0x14222f7b7: shr rdx, cl
    rdx = t145;

    // 0x14222f7ba: xor rdx, r11
    rdx = t146;

    // 0x14222f7bd: imul rdx, r8
    rdx = t147;

    // 0x14222f7c1: xor rdi, rdx
    rdi = t148;

    // 0x14222f7ce: mov r11, r13
    r11 = v6056;

    // 0x14222f7d1: xor r11, r8
    r11 = t149;

    // 0x14222f7d4: imul r11, r8
    r11 = t150;

    // 0x14222f7d8: mov rcx, r11
    rcx = v6186;

    // 0x14222f7db: shr rcx, 0x3c
    rcx = t151;

    // 0x14222f7df: mov rbx, r11
    rbx = v6186;

    // 0x14222f7e2: shr rbx, 0x20
    rbx = t152;

    // 0x14222f7e6: shr rbx, cl
    rbx = t153;

    // 0x14222f7f3: xor rcx, rdi
    rcx = t154;

    // 0x14222f7f6: xor rbx, r11
    rbx = t155;

    // 0x14222f7f9: imul rbx, r8
    rbx = t156;

    // 0x14222f7fd: xor rbx, rdx
    rbx = t157;

    // 0x14222f80a: xor r11, rbx
    r11 = t158;

    // 0x14222f815: add rdi, rsi
    rdi = v5681;

    // 0x14222f81b: mov r15, r12
    r15 = v5093;

    // 0x14222f82b: sub r8, rdi
    r8 = t159;

    // 0x14222f82e: add rdi, qword ptr [rbp - 0xb8]
    rdi = t160;

    // 0x14222f841: add rdi, r8
    rdi = v6286;

    // 0x14222f844: or r11, rcx
    r11 = t161;

    // 0x14222f847: sete bl
    rbx = t162;

    // 0x14222f857: mov r15, r13
    r15 = v6056;

    // 0x14222f85a: xor r15, r11
    r15 = t163;

    // 0x14222f85d: imul r15, r11
    r15 = t164;

    // 0x14222f861: mov rcx, r15
    rcx = v6346;

    // 0x14222f864: shr rcx, 0x3c
    rcx = t165;

    // 0x14222f868: mov r12, r15
    r12 = v6346;

    // 0x14222f86b: shr r12, 0x20
    r12 = t166;

    // 0x14222f86f: shr r12, cl
    r12 = t167;

    // 0x14222f872: xor r12, r15
    r12 = t168;

    // 0x14222f875: imul r12, r11
    r12 = t169;

    // 0x14222f879: xor r12, rdx
    r12 = t170;

    // 0x14222f88f: sete r10b
    r10 = t171;

    // 0x14222f8a7: mov rbx, r13
    rbx = v6056;

    // 0x14222f8aa: xor rbx, r11
    rbx = t172;

    // 0x14222f8ad: imul rbx, r11
    rbx = t173;

    // 0x14222f8b1: mov rcx, rbx
    rcx = v6438;

    // 0x14222f8b4: shr rcx, 0x3c
    rcx = t174;

    // 0x14222f8b8: mov r13, rbx
    r13 = v6438;

    // 0x14222f8bb: shr r13, 0x20
    r13 = t175;

    // 0x14222f8bf: shr r13, cl
    r13 = t176;

    // 0x14222f8c2: xor r13, rbx
    r13 = t177;

    // 0x14222f8c5: imul r13, r11
    r13 = t178;

    // 0x14222f8c9: xor r13, rdx
    r13 = t179;

    // 0x14222f8cc: mov rcx, r13
    rcx = v6478;

    // 0x14222f8cf: sub rcx, rsi
    rcx = t180;

    // 0x14222f8d2: sub rcx, r9
    rcx = v6487;

    // 0x14222f8d5: sub rcx, rax
    rcx = v6495;

    // 0x14222f8d8: sub rcx, r8
    rcx = v6503;

    // 0x14222f8e5: add rax, rcx
    rax = t181;

    // 0x14222f8ec: add rax, rdi
    rax = v6311;

    // 0x14222f8fd: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3332;

    // 0x14222f901: imul rdx, rsi
    rdx = t182;

    // 0x14222f90f: add r14, rdx
    r14 = t183;

    // 0x14222f912: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5402;

    // 0x14222f916: imul r14, rdi
    r14 = v6562;

    // 0x14222f91a: sub rdx, r14
    rdx = t184;

    // 0x14222f927: add rax, rdx
    rax = t185;

    // 0x14222f92a: mov r8, qword ptr [rbp - 0x78]
    r8 = v5573;

    // 0x14222f936: sub rdx, rax
    rdx = v6576;

    // 0x14222f943: add rcx, rdx
    rcx = t186;

    // 0x14222f946: mov rax, qword ptr [rbp - 8]
    rax = v5855;

    // 0x14222f952: sub rdx, rcx
    rdx = v6611;

    // 0x14222f95f: add r10, rdx
    r10 = t187;

    // 0x14222f962: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5962;

    // 0x14222f96e: mov r10, rcx
    r10 = v6664;

    // 0x14222f971: or r10, rax
    r10 = v6629;

    // 0x14222f97e: mov rax, qword ptr [rbp - 0x98]
    rax = v2961;

    // 0x14222f985: imul rbx, rax
    rbx = t188;

    // 0x14222f993: add rbx, rcx
    rbx = t189;

    // 0x14222f996: imul rbx, rsi
    rbx = t190;

    // 0x14222f99a: mov rsi, rcx
    rsi = v6698;

    // 0x14222f99d: sub rsi, rbx
    rsi = t191;

    // 0x14222f9a0: add rbx, rax
    rbx = t192;

    // 0x14222f9a3: mov rax, r8
    rax = v6594;

    // 0x14222f9a6: or rax, rdi
    rax = v6570;

    // 0x14222f9a9: imul rsi, rax
    rsi = v6714;

    // 0x14222f9ad: mov r8, qword ptr [rbp - 0x90]
    r8 = v3495;

    // 0x14222f9b4: sub r8, rbx
    r8 = t193;

    // 0x14222f9b7: sub r8, rsi
    r8 = t194;

    // 0x14222f9ba: add r8, rcx
    r8 = t195;

    // 0x14222f9c7: mov r12, qword ptr [rbp - 0x20]
    r12 = v2794;

    // 0x14222f9ce: mov r11, qword ptr [rbp - 0x50]
    r11 = v2792;

    // 0x14222f9d2: mov rdi, r11
    rdi = v6780;

    // 0x14222f9d5: sub rdi, rbx
    rdi = t196;

    // 0x14222f9d8: add rdi, rcx
    rdi = t197;

    // 0x14222f9df: sub rdi, rsi
    rdi = t198;

    // 0x14222f9e2: sub rdi, r8
    rdi = v6804;

    // 0x14222f9e5: mov r15, r8
    r15 = v6800;

    // 0x14222f9f2: add rcx, rdi
    rcx = t199;

    // 0x14222fa03: mov r9, qword ptr [rbp - 0x80]
    r9 = v6294;

    // 0x14222fa0b: sub rdi, rbx
    rdi = t200;

    // 0x14222fa0e: sub rdi, rsi
    rdi = t201;

    // 0x14222fa11: sub rdi, r8
    rdi = v6852;

    // 0x14222fa14: sub rdi, rcx
    rdi = v6860;

    // 0x14222fa21: add r8, rdi
    r8 = t202;

    // 0x14222fa24: add rbx, rsi
    rbx = t203;

    // 0x14222fa27: add rbx, r15
    rbx = v6886;

    // 0x14222fa2a: add rbx, rcx
    rbx = v6894;

    // 0x14222fa37: add rsi, rbx
    rsi = t204;

    // 0x14222fa3f: add rsi, r8
    rsi = v6912;

    // 0x14222fa4c: mov rcx, r12
    rcx = v6771;

    // 0x14222fa80: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3936;

    // 0x14222fa91: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2673;

    // 0x14222fa98: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6533;

    // 0x14222fab1: mov rsi, r8
    rsi = v6998;

    // 0x14222fab4: add rsi, rcx
    rsi = v7048;

    // 0x14222fab7: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3332;

    // 0x14222fac6: sub rcx, rsi
    rcx = v7048;

    // 0x14222fac9: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3427;

    // 0x14222facd: add rsi, rcx
    rsi = v7079;

    // 0x14222fad8: sub rcx, rsi
    rcx = v7079;

    // 0x14222fadb: mov rax, qword ptr [rbp - 0x28]
    rax = v4824;

    // 0x14222fadf: add rax, rcx
    rax = v7120;

    // 0x14222faee: sub rcx, rax
    rcx = v7112;

    // 0x14222fafb: mov rax, qword ptr [rbp - 0x70]
    rax = v5054;

    // 0x14222fb03: lea r12, [rcx + rax]
    r12 = v7166;

    // 0x14222fb07: add r8, rcx
    r8 = v7168;

    // 0x14222fb0a: mov rax, qword ptr [rbp - 0xd0]
    rax = v3480;

    // 0x14222fb11: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3796;

    // 0x14222fb18: sub rsi, rax
    rsi = t205;

    // 0x14222fb1f: add rsi, rax
    rsi = v7182;

    // 0x14222fb44: mov rdi, r11
    rdi = v6780;

    // 0x14222fb47: sub rdi, rsi
    rdi = t206;

    // 0x14222fb4a: add rcx, rdi
    rcx = t207;

    // 0x14222fb51: sub rax, rsi
    rax = t208;

    // 0x14222fb54: sub rax, rcx
    rax = v7255;

    // 0x14222fb61: add rsi, rax
    rsi = t209;

    // 0x14222fb64: mov rax, rsi
    rax = v7273;

    // 0x14222fb71: add rdi, qword ptr [rbp - 0x88]
    rdi = t210;

    // 0x14222fb78: imul rdi, rbx
    rdi = t211;

    // 0x14222fb86: sub r11, rdi
    r11 = t212;

    // 0x14222fb89: imul r11, qword ptr [rbp - 0x48]
    r11 = v7299;

    // 0x14222fb8e: sub r13, rdi
    r13 = t213;

    // 0x14222fb91: sub r13, r11
    r13 = t214;

    // 0x14222fb9e: add rbx, r13
    rbx = t215;

    // 0x14222fba1: sub rdx, qword ptr [rbp - 0x40]
    rdx = v6646;

    // 0x14222fbaf: add r13, rdx
    r13 = t216;

    // 0x14222fbb6: sub rdx, r13
    rdx = v7337;

    // 0x14222fbc3: add r15, rdx
    r15 = t217;

    // 0x14222fbce: sub r8, r12
    r8 = v7174;

    // 0x14222fbd1: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6409;

    // 0x14222fbe9: or rsi, r9
    rsi = v6838;

    // 0x14222fbec: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3388;

    // 0x14222fbf3: mov rax, qword ptr [rbp - 0xd8]
    rax = v3441;

    // 0x14222fbfa: sub rax, r10
    rax = t218;

    // 0x14222fbfd: mov r9, qword ptr [rbp - 8]
    r9 = v6683;

    // 0x14222fc05: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3401;

    // 0x14222fc0c: sub rdx, r10
    rdx = t219;

    // 0x14222fc0f: add r10, rax
    r10 = v7436;

    // 0x14222fc12: sub rdx, rax
    rdx = v7456;

    // 0x14222fc19: add rdx, r10
    rdx = v7464;

    // 0x14222fc1c: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x14222fc28: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3414;

    // 0x14222fc2f: mov rax, qword ptr [rbp - 0x90]
    rax = v6936;

    // 0x14222fc36: sub rax, rdx
    rax = t220;

    // 0x14222fc43: add r10, rax
    r10 = t221;

    // 0x14222fc4a: mov rax, qword ptr [rbp - 0x98]
    rax = v6956;

    // 0x14222fc51: sub rax, rdx
    rax = t222;

    // 0x14222fc54: add rdx, r10
    rdx = v7505;

    // 0x14222fc57: sub rax, r10
    rax = v7533;

    // 0x14222fc64: add r10, rax
    r10 = t223;

    // 0x14222fc6b: add r10, rdx
    r10 = v7541;

    // 0x14222fc85: add rdx, qword ptr [rbp - 0xa0]
    rdx = v7064;

    // 0x14222fc8c: add rdx, qword ptr [rbp - 0x38]
    rdx = v7097;

    // 0x14222fc90: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7141;

    // 0x14222fc94: add rsi, rdx
    rsi = v7604;

    // 0x14222fc97: add rsi, qword ptr [rbp - 0x50]
    rsi = v7377;

    // 0x14222fc9b: add rsi, r8
    rsi = v7402;

    // 0x14222fca6: add rcx, qword ptr [rbp - 0xa8]
    rcx = v7198;

    // 0x14222fcad: add rcx, qword ptr [rbp - 0x30]
    rcx = v7649;

    // 0x14222fcb9: add rdi, qword ptr [rbp - 0xb8]
    rdi = t224;

    // 0x14222fcc0: add rdi, r11
    rdi = t225;

    // 0x14222fccd: add rcx, rdi
    rcx = t226;

    // 0x14222fcd0: add rcx, rbx
    rcx = v7694;

    // 0x14222fcdb: add r14, qword ptr [rbp - 0xf8]
    r14 = t227;

    // 0x14222fce2: add r14, qword ptr [rbp - 0x60]
    r14 = v7721;

    // 0x14222fce6: add r14, qword ptr [rbp - 0x58]
    r14 = v7729;

    // 0x14222fcea: add r14, qword ptr [rbp - 0x40]
    r14 = v7737;

    // 0x14222fcee: add r14, r13
    r14 = v7745;

    // 0x14222fcf1: add r14, r15
    r14 = v7753;

    // 0x14222fcfe: add rax, r14
    rax = t228;

    // 0x14222fd01: add rax, qword ptr [rbp - 0x18]
    rax = t229;

    // 0x14222fd0c: pop rbp
    rbp = v2057;

    // 0x141284c53: mov rbp, rsp
    rbp = v7800;

    // 0x141284c56: sub rsp, 0x2b0
    rsp = 0x7fff001feb80;

    // 0x141284c5d: mov rax, qword ptr [r12]
    rax = v7022;

    // 0x141284c68: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141284c79: mov rcx, qword ptr [r12 + 0x198]
    rcx = v7702;

    // 0x141284c8b: xor r8, rcx
    r8 = t230;

    // 0x141284c9d: setb dl
    rdx = t231;

    // 0x141284cb6: seta dl
    rdx = t232;

    // 0x141284cb9: mov rbx, rdx
    rbx = v7897;

    // 0x141284cc3: mov rax, r11
    rax = v7901;

    // 0x141284cc9: mov rdx, rax
    rdx = v7905;

    // 0x141284ccc: mov r10, rax
    r10 = v7905;

    // 0x141284ccf: sub rdx, r8
    rdx = t233;

    // 0x141284cdc: add rdx, rax
    rdx = t234;

    // 0x141284ce3: mov rax, rdx
    rax = v7927;

    // 0x141284ce6: imul rax, rbx
    rax = t235;

    // 0x141284cf7: add rsi, r8
    rsi = t236;

    // 0x141284cfe: mov rdi, qword ptr [r12 + 8]
    rdi = v6924;

    // 0x141284d22: mov rdi, qword ptr [r12 + 0x30]
    rdi = v7484;

    // 0x141284d2e: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x141284d3d: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141284d4c: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v7571;

    // 0x141284d5b: mov r14, qword ptr [r12 + 0xf0]
    r14 = v7630;

    // 0x141284d6a: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x141284d79: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x141284d85: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x141284db2: mov r9, qword ptr [r12 + 0x170]
    r9 = v7657;

    // 0x141284ded: xor rax, rcx
    rax = t237;

    // 0x141284df0: mov rdi, r10
    rdi = v7915;

    // 0x141284df3: mov r9, r10
    r9 = v7915;

    // 0x141284df6: sub r9, rax
    r9 = t238;

    // 0x141284e03: add r10, r9
    r10 = t239;

    // 0x141284e0a: imul r10, rbx
    r10 = t240;

    // 0x141284e0e: add rax, r15
    rax = t241;

    // 0x141284e11: add rax, r10
    rax = t242;

    // 0x141284e2d: xor rax, rcx
    rax = t243;

    // 0x141284e30: mov r9, rdi
    r9 = v8217;

    // 0x141284e33: mov r13, rdi
    r13 = v8217;

    // 0x141284e3a: sub r9, rax
    r9 = t244;

    // 0x141284e47: add r10, r9
    r10 = t245;

    // 0x141284e4a: imul r10, rbx
    r10 = t246;

    // 0x141284e4e: add rax, r15
    rax = t247;

    // 0x141284e51: add rax, r10
    rax = t248;

    // 0x141284e54: mov rsi, rcx
    rsi = v7839;

    // 0x141284e57: mov ebx, esi
    rbx = t249;

    // 0x141284e59: xor ebx, 0x573e
    rbx = t250;

    // 0x141284e5f: add ebx, 0xffff9285
    rbx = t251;

    // 0x141284e74: seta cl
    rcx = t252;

    // 0x141284e90: xor r9, rsi
    r9 = t253;

    // 0x141284e93: mov rax, r15
    rax = v7835;

    // 0x141284e96: mov rdi, r11
    rdi = v7901;

    // 0x141284e9c: add r9, rax
    r9 = t254;

    // 0x141284ead: add r10, r9
    r10 = t255;

    // 0x141284eb0: imul r10, rcx
    r10 = t256;

    // 0x141284eb4: movdqu xmm0, xmmword ptr [r10 + r11]
    zmm0 = 0x0;

    // 0x141284ec4: xor r10, rsi
    r10 = t257;

    // 0x141284ec7: add r10, rax
    r10 = t258;

    // 0x141284ed4: add r9, r10
    r9 = t259;

    // 0x141284ee1: xor rbx, rsi
    rbx = t260;

    // 0x141284f06: sub r11, rbx
    r11 = t261;

    // 0x141284f09: lea r10, [r11 + rdx]
    r10 = t262;

    // 0x141284f11: add r11, r13
    r11 = t263;

    // 0x141284f14: sub r11, r10
    r11 = v8550;

    // 0x141284f17: add r10, rbx
    r10 = v8486;

    // 0x141284f1a: imul r11, qword ptr [rbp - 0x20]
    r11 = t264;

    // 0x141284f29: xor rbx, rsi
    rbx = t265;

    // 0x141284f2c: sub rbx, r10
    rbx = t266;

    // 0x141284f2f: sub rbx, r11
    rbx = t267;

    // 0x141284f3c: add r14, rbx
    r14 = t268;

    // 0x141284f3f: add r10, r15
    r10 = t269;

    // 0x141284f42: add r10, r11
    r10 = t270;

    // 0x141284f49: imul r14, rcx
    r14 = t271;

    // 0x141284f4d: add r10, r14
    r10 = t272;

    // 0x141284f50: imul r9, rcx
    r9 = t273;

    // 0x141284f6d: mov r9, rdx
    r9 = v8515;

    // 0x141284f70: mov rax, rdx
    rax = v8515;

    // 0x141284f73: sub r9, r8
    r9 = t274;

    // 0x141284f80: add r9, rcx
    r9 = t275;

    // 0x141284f93: mov r14, r11
    r14 = v8671;

    // 0x141284fca: mov r15, r14
    r15 = v8708;

    // 0x141284fcd: mov r13, r14
    r13 = v8708;

    // 0x141284fd0: xor r15, r11
    r15 = v8781;

    // 0x141284fd7: mov rcx, r15
    rcx = v8794;

    // 0x141284fde: mov r14, r15
    r14 = v8794;

    // 0x141284ffc: mov r15, r13
    r15 = v8785;

    // 0x141284fff: xor r15, r11
    r15 = v8841;

    // 0x141285006: mov rcx, r15
    rcx = v8852;

    // 0x14128500d: mov r10, r15
    r10 = v8852;

    // 0x14128503f: mov r12, r13
    r12 = v8785;

    // 0x141285046: xor r12, r15
    r12 = v8908;

    // 0x14128504d: mov rcx, r12
    rcx = v8941;

    // 0x141285054: mov r14, r12
    r14 = v8941;

    // 0x141285072: mov r12, r13
    r12 = v8785;

    // 0x141285075: xor r12, r15
    r12 = v8988;

    // 0x14128507c: mov rcx, r12
    rcx = v8999;

    // 0x141285083: mov r13, r12
    r13 = v8999;

    // 0x1412850cc: mov rdi, qword ptr [rbp - 0x78]
    rdi = v8495;

    // 0x1412850db: mov r10, rcx
    r10 = v9121;

    // 0x1412850de: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7927;

    // 0x1412850e2: sub rdx, r9
    rdx = v9129;

    // 0x1412850e5: add r9, qword ptr [rbp - 0x68]
    r9 = v7962;

    // 0x1412850e9: mov r11, qword ptr [rbp - 0x20]
    r11 = v7899;

    // 0x1412850ed: imul rdx, r11
    rdx = t276;

    // 0x1412850f1: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8098;

    // 0x141285103: mov r8, rsi
    r8 = v8353;

    // 0x141285106: xor rcx, rsi
    rcx = t277;

    // 0x141285113: sub rdx, rcx
    rdx = t278;

    // 0x141285116: mov r14, rax
    r14 = v8675;

    // 0x14128511d: lea rsi, [rdx + rax]
    rsi = t279;

    // 0x141285125: mov rbx, rdi
    rbx = v9112;

    // 0x141285128: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7867;

    // 0x14128512f: mov r13, qword ptr [rbp - 0x10]
    r13 = v8392;

    // 0x141285133: or rdi, r13
    rdi = t280;

    // 0x141285136: add rdx, qword ptr [rbp - 0x80]
    rdx = t281;

    // 0x14128513a: sub rdx, rsi
    rdx = v9219;

    // 0x14128513d: imul rdx, rdi
    rdx = t282;

    // 0x141285141: add rcx, qword ptr [rbp - 0x40]
    rcx = t283;

    // 0x141285145: add rcx, rsi
    rcx = v9239;

    // 0x141285148: add rcx, rdx
    rcx = t284;

    // 0x141285155: mov rcx, qword ptr [rdx + rcx]
    rcx = v9153;

    // 0x141285167: mov rax, qword ptr [rbp - 0xb8]
    rax = v8046;

    // 0x14128517b: mov rsi, r8
    rsi = v9168;

    // 0x14128517e: xor rdi, r8
    rdi = t285;

    // 0x141285181: mov rdx, rcx
    rdx = v9282;

    // 0x141285184: sub rdx, rdi
    rdx = t286;

    // 0x141285191: add r8, rdx
    r8 = t287;

    // 0x14128519e: xor rdx, rsi
    rdx = t288;

    // 0x1412851a1: mov r12, rsi
    r12 = v9292;

    // 0x1412851ae: sub rsi, rdx
    rsi = t289;

    // 0x1412851b1: lea r9, [rsi + rcx]
    r9 = t290;

    // 0x1412851b9: mov r15, r10
    r15 = v9127;

    // 0x1412851c3: sub rdi, rdx
    rdi = t291;

    // 0x1412851c6: sub rdi, r9
    rdi = v9361;

    // 0x1412851d7: add r10, r8
    r10 = v9381;

    // 0x1412851da: add r10, rdi
    r10 = t292;

    // 0x1412851dd: imul r10, r11
    r10 = t293;

    // 0x1412851e8: add rsi, r8
    rsi = t294;

    // 0x1412851eb: sub rsi, rax
    rsi = t295;

    // 0x1412851ee: sub rsi, r10
    rsi = t296;

    // 0x1412851f1: sub rsi, r9
    rsi = v9421;

    // 0x1412851f4: add rdx, rax
    rdx = t297;

    // 0x1412851f7: add rdx, r9
    rdx = v9437;

    // 0x1412851fa: add rdx, r10
    rdx = t298;

    // 0x1412851fd: imul rsi, r13
    rsi = t299;

    // 0x141285201: add rdx, rsi
    rdx = t300;

    // 0x14128520e: mov rdx, qword ptr [rsi + rdx]
    rdx = v9153;

    // 0x141285223: xor rdx, r12
    rdx = t301;

    // 0x141285226: add rdx, qword ptr [rbp - 0x38]
    rdx = t302;

    // 0x141285234: add rax, rdx
    rax = t303;

    // 0x141285237: imul rax, r13
    rax = t304;

    // 0x14128523b: movdqu xmm1, xmmword ptr [rax + r8]
    zmm1 = 0x0;

    // 0x14128524b: xor rdx, r12
    rdx = t305;

    // 0x14128524e: mov rax, rcx
    rax = v9282;

    // 0x141285251: sub rax, rdx
    rax = t306;

    // 0x141285254: mov rdi, rdx
    rdi = v9523;

    // 0x141285265: add rsi, rax
    rsi = t307;

    // 0x141285272: xor rax, r12
    rax = t308;

    // 0x14128527c: sub rcx, rax
    rcx = t309;

    // 0x141285289: add rdx, rcx
    rdx = t310;

    // 0x14128529a: add rcx, rdx
    rcx = v9605;

    // 0x1412852a5: lea rdx, [rdi + rsi]
    rdx = v9540;

    // 0x1412852b0: sub rax, rdx
    rax = t311;

    // 0x1412852b3: add rcx, rax
    rcx = t312;

    // 0x1412852c0: xor rdx, r12
    rdx = t313;

    // 0x1412852ca: mov rax, r14
    rax = v9187;

    // 0x1412852cd: sub rax, rdx
    rax = t314;

    // 0x1412852da: add rdx, rax
    rdx = t315;

    // 0x1412852e4: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x1412852e9: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x1412852ee: imul rcx, r11
    rcx = t316;

    // 0x141285300: mov r9, rax
    r9 = v9729;

    // 0x141285370: mov rax, r9
    rax = v9733;

    // 0x141285377: mov rdx, r12
    rdx = v9751;

    // 0x1412853ab: mov rcx, r15
    rcx = v10047;

    // 0x1412853b7: mov rax, rdx
    rax = v10058;

    // 0x1412853ba: mov r14, rdx
    r14 = v10058;

    // 0x1412853d8: mov rcx, r12
    rcx = v9751;

    // 0x1412853e6: mov rcx, r9
    rcx = v9733;

    // 0x1412853f8: mov rcx, r12
    rcx = v9751;

    // 0x141285403: mov rcx, r15
    rcx = v10047;

    // 0x14128540a: mov rdx, r9
    rdx = v9733;

    // 0x14128540d: mov r11, r9
    r11 = v9733;

    // 0x14128541b: mov rdx, r14
    rdx = v10062;

    // 0x141285450: mov r9, qword ptr [rbp - 0x18]
    r9 = v8785;

    // 0x14128545a: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v8656;

    // 0x14128546d: mov rsi, rdx
    rsi = v10339;

    // 0x1412854b9: mov rcx, r8
    rcx = v10372;

    // 0x1412854ca: mov rdx, rcx
    rdx = v10492;

    // 0x1412854cd: mov r9, rcx
    r9 = v10492;

    // 0x1412854d0: xor rdx, rax
    rdx = v10499;

    // 0x1412854d7: mov rcx, rdx
    rcx = v10512;

    // 0x1412854de: mov r8, rdx
    r8 = v10512;

    // 0x1412854f2: mov rdi, r9
    rdi = v10503;

    // 0x1412854f5: xor rdi, rsi
    rdi = v10541;

    // 0x1412854fc: mov rcx, rdi
    rcx = v10552;

    // 0x141285503: mov r10, rdi
    r10 = v10552;

    // 0x141285545: mov rdx, r9
    rdx = v10503;

    // 0x141285548: xor rdx, rax
    rdx = v10626;

    // 0x14128554f: mov rcx, rdx
    rcx = v10648;

    // 0x141285556: mov rsi, rdx
    rsi = v10648;

    // 0x141285593: mov rdx, r9
    rdx = v10503;

    // 0x141285596: xor rdx, rax
    rdx = v10722;

    // 0x14128559d: mov rcx, rdx
    rcx = v10733;

    // 0x1412855a4: mov rsi, rdx
    rsi = v10733;

    // 0x1412855d5: mov rax, r11
    rax = v10194;

    // 0x1412855e3: mov rdi, r14
    rdi = v10062;

    // 0x1412855e6: mov rcx, r14
    rcx = v10062;

    // 0x1412855f2: mov rax, r12
    rax = v9751;

    // 0x141285600: mov rsi, r15
    rsi = v10047;

    // 0x141285611: mov rax, r11
    rax = v10194;

    // 0x141285614: mov r14, r11
    r14 = v10194;

    // 0x141285622: mov rax, rdi
    rax = v10834;

    // 0x141285625: mov r8, rdi
    r8 = v10834;

    // 0x14128562c: mov rdi, r12
    rdi = v9751;

    // 0x14128563a: mov rdi, r15
    rdi = v10047;

    // 0x141285672: mov r10, r8
    r10 = v10930;

    // 0x1412856e5: mov r11, qword ptr [rbp - 0xc0]
    r11 = v8656;

    // 0x1412856f2: mov r10, qword ptr [rbp - 0x18]
    r10 = v8785;

    // 0x141285759: mov rax, r14
    rax = v10908;

    // 0x141285760: mov rdx, r12
    rdx = v9751;

    // 0x141285788: mov rbx, r12
    rbx = v9751;

    // 0x1412857c9: mov rax, rcx
    rax = v11665;

    // 0x1412857cc: mov rsi, rcx
    rsi = v11665;

    // 0x1412857da: or rdi, rax
    rdi = v11682;

    // 0x141285822: or rdi, rax
    rdi = v11797;

    // 0x141285825: mov rax, r15
    rax = v10047;

    // 0x14128582c: mov r14, qword ptr [rbp - 0x100]
    r14 = v10930;

    // 0x141285833: mov rcx, r14
    rcx = v11829;

    // 0x14128583f: mov rax, rsi
    rax = v11848;

    // 0x141285853: or rdi, rax
    rdi = v11852;

    // 0x14128585b: mov rax, r15
    rax = v10047;

    // 0x141285862: mov rdx, r14
    rdx = v11829;

    // 0x14128589b: or rdi, rax
    rdi = v11979;

    // 0x1412858af: mov rax, rsi
    rax = v12028;

    // 0x1412858c3: or rdi, rax
    rdi = v12032;

    // 0x1412858cb: mov rax, r15
    rax = v10047;

    // 0x1412858d2: mov rdx, r14
    rdx = v11829;

    // 0x14128590b: or rdi, rax
    rdi = v12159;

    // 0x141285915: mov rax, rdx
    rax = v12190;

    // 0x141285929: or rdi, rax
    rdi = v12194;

    // 0x14128596c: or rdi, rax
    rdi = v12303;

    // 0x141285979: mov rdx, rdi
    rdx = v12319;

    // 0x14128597c: xor rdx, rax
    rdx = v12326;

    // 0x141285983: mov rcx, rdx
    rcx = v12337;

    // 0x14128598a: mov r9, rdx
    r9 = v12337;

    // 0x14128599e: mov r8, rdi
    r8 = v12319;

    // 0x1412859a1: xor r8, rsi
    r8 = v12366;

    // 0x1412859a8: mov rcx, r8
    rcx = v12377;

    // 0x1412859af: mov r10, r8
    r10 = v12377;

    // 0x1412859eb: mov rax, rdi
    rax = v12319;

    // 0x1412859ee: xor rax, rsi
    rax = v12462;

    // 0x1412859f5: mov rcx, rax
    rcx = v12473;

    // 0x1412859fc: mov rdx, rax
    rdx = v12473;

    // 0x141285a2d: mov r13, qword ptr [rbp - 0x110]
    r13 = v10908;

    // 0x141285a63: mov rsi, qword ptr [rbp - 0x180]
    rsi = v10130;

    // 0x141285a6f: mov rdx, qword ptr [rbp - 0x188]
    rdx = v10110;

    // 0x141285a7e: mov r8, rdx
    r8 = v12689;

    // 0x141285a9a: mov rax, qword ptr [rbp - 0x198]
    rax = v10196;

    // 0x141285ac8: mov r9, qword ptr [rbp - 0x18]
    r9 = v8785;

    // 0x141285ad2: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8656;

    // 0x141285b8e: mov rax, qword ptr [rbp - 0x170]
    rax = v10816;

    // 0x141285b95: mov rdx, qword ptr [rbp - 0x160]
    rdx = v10856;

    // 0x141285ba1: mov rax, rcx
    rax = v13172;

    // 0x141285ba8: or rsi, rax
    rsi = v13176;

    // 0x141285bab: mov rax, rdx
    rax = v13162;

    // 0x141285bb4: mov rdx, qword ptr [rbp - 0x158]
    rdx = v10910;

    // 0x141285bee: or rsi, rax
    rsi = v13289;

    // 0x141285c05: mov rcx, r8
    rcx = v13331;

    // 0x141285c08: mov r9, r8
    r9 = v13331;

    // 0x141285c23: or rsi, rcx
    rsi = v13348;

    // 0x141285c6a: or rsi, rax
    rsi = v13486;

    // 0x141285c6d: mov rcx, r12
    rcx = v9751;

    // 0x141285c74: mov rax, r13
    rax = v12552;

    // 0x141285c83: mov rcx, r9
    rcx = v13528;

    // 0x141285c97: or rsi, rcx
    rsi = v13532;

    // 0x141285ca1: mov rcx, r12
    rcx = v9751;

    // 0x141285ca8: mov r8, r13
    r8 = v12552;

    // 0x141285ce3: or rsi, rax
    rsi = v13675;

    // 0x141285ce6: mov rdx, r15
    rdx = v10047;

    // 0x141285ced: mov rax, r14
    rax = v11829;

    // 0x141285cfc: mov rdx, r9
    rdx = v13717;

    // 0x141285d10: or rsi, rdx
    rsi = v13721;

    // 0x141285d5d: or rsi, rax
    rsi = v13864;

    // 0x141285d6a: mov rdx, rsi
    rdx = v13871;

    // 0x141285d6d: xor rdx, rax
    rdx = v13878;

    // 0x141285d74: mov rcx, rdx
    rcx = v13889;

    // 0x141285d7b: mov r11, rdx
    r11 = v13889;

    // 0x141285d8f: mov r9, rsi
    r9 = v13871;

    // 0x141285d92: xor r9, r8
    r9 = v13918;

    // 0x141285d99: mov rcx, r9
    rcx = v13929;

    // 0x141285da0: mov r10, r9
    r10 = v13929;

    // 0x141285dd8: mov rax, rsi
    rax = v13871;

    // 0x141285ddb: xor rax, r8
    rax = v14003;

    // 0x141285de2: mov rcx, rax
    rcx = v14014;

    // 0x141285de9: mov rdx, rax
    rdx = v14014;

    // 0x141285e23: mov rdx, rsi
    rdx = v13871;

    // 0x141285e26: xor rdx, rax
    rdx = v14088;

    // 0x141285e2d: mov rcx, rdx
    rcx = v14099;

    // 0x141285e34: mov r8, rdx
    r8 = v14099;

    // 0x141285e67: mov rdx, rdi
    rdx = v12319;

    // 0x141285e6a: xor rdx, rax
    rdx = v14162;

    // 0x141285e71: mov rcx, rdx
    rcx = v14173;

    // 0x141285e78: mov r8, rdx
    r8 = v14173;

    // 0x141285ea0: mov rax, qword ptr [rbp - 0x40]
    rax = v7835;

    // 0x141285ea4: sub rax, qword ptr [rbp - 0xe8]
    rax = t317;

    // 0x141285eab: mov r8, qword ptr [rbp - 0xb8]
    r8 = v8046;

    // 0x141285eb2: sub rax, r8
    rax = t318;

    // 0x141285eb5: add rax, qword ptr [rbp - 0xd8]
    rax = t319;

    // 0x141285ebc: mov r11, qword ptr [rbp - 0xd0]
    r11 = v9714;

    // 0x141285ec3: sub rax, r11
    rax = t320;

    // 0x141285ed0: add rdx, rax
    rdx = t321;

    // 0x141285ed3: mov al, byte ptr [rbp - 0xa8]
    rax = t322;

    // 0x141285ed9: or al, cl
    rax = t322;

    // 0x141285edb: or al, byte ptr [rbp - 0x38]
    rax = t322;

    // 0x141285ef7: mov rax, qword ptr [rbp - 0x128]
    rax = v9691;

    // 0x141285f02: mov r10, rcx
    r10 = v14338;

    // 0x141285f05: add rdx, rax
    rdx = v14276;

    // 0x141285f08: mov rax, qword ptr [rbp - 0x50]
    rax = v9523;

    // 0x141285f0c: add rax, r8
    rax = t323;

    // 0x141285f0f: add rax, qword ptr [rbp - 0x58]
    rax = v14363;

    // 0x141285f13: add rax, r11
    rax = t324;

    // 0x141285f16: imul rdx, qword ptr [rbp - 0x10]
    rdx = t325;

    // 0x141285f1b: add rax, rdx
    rax = t326;

    // 0x141285f1e: mov rcx, rax
    rcx = v14391;

    // 0x141285f3a: mov rdx, r8
    rdx = v14403;

    // 0x141285f3d: mov r9, r8
    r9 = v14403;

    // 0x141285f52: mov r8, rdx
    r8 = v14455;

    // 0x141285f59: or rax, r8
    rax = v14409;

    // 0x141285f5c: mov r8, r9
    r8 = v14418;

    // 0x141285f87: or rax, r9
    rax = v14528;

    // 0x141285fa2: mov r11, r10
    r11 = v14351;

    // 0x141285fa5: add rdx, rax
    rdx = v14554;

    // 0x141285fb2: mov r10, qword ptr [rbp - 0x88]
    r10 = v9330;

    // 0x141285fb9: xor rbx, r10
    rbx = t327;

    // 0x141285fbc: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8675;

    // 0x141285fc0: mov rax, rcx
    rax = v14587;

    // 0x141285fc3: sub rax, rbx
    rax = t328;

    // 0x141285fd0: add r14, rax
    r14 = t329;

    // 0x141285fdd: xor r8, r10
    r8 = t330;

    // 0x141285fe0: mov rax, rcx
    rax = v14587;

    // 0x141285fe3: mov r15, rcx
    r15 = v14587;

    // 0x141285fe6: sub rax, r8
    rax = t331;

    // 0x141285ff3: add r9, rax
    r9 = t332;

    // 0x141285ff6: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8495;

    // 0x141286008: add rax, r9
    rax = v14646;

    // 0x14128600b: mov r13, qword ptr [rbp - 0xa0]
    r13 = v9127;

    // 0x141286016: lea r9, [rbx + r14]
    r9 = v14580;

    // 0x14128601a: sub r8, r9
    r8 = t333;

    // 0x14128601d: add rax, r8
    rax = t334;

    // 0x14128602a: xor r8, r10
    r8 = t335;

    // 0x14128602d: sub r15, r8
    r15 = t336;

    // 0x14128603a: add r12, r15
    r12 = t337;

    // 0x14128603d: sub r8, r9
    r8 = t338;

    // 0x141286040: imul rax, qword ptr [rbp - 0x20]
    rax = t339;

    // 0x141286045: sub r8, rax
    r8 = t340;

    // 0x141286052: add r9, r8
    r9 = t341;

    // 0x141286059: add r9, r12
    r9 = v14729;

    // 0x14128605c: mov r12, qword ptr [rbp - 0x40]
    r12 = v7835;

    // 0x141286060: add rbx, r12
    rbx = t342;

    // 0x141286063: add rbx, r14
    rbx = v14751;

    // 0x141286066: add rbx, rax
    rbx = t343;

    // 0x141286069: mov rax, qword ptr [rbp - 0x10]
    rax = v8392;

    // 0x14128606d: imul r9, rax
    r9 = t344;

    // 0x141286071: add rbx, r9
    rbx = t345;

    // 0x141286074: imul rdx, rax
    rdx = t346;

    // 0x1412860a3: xor r15, r10
    r15 = t347;

    // 0x1412860b0: sub rdx, r15
    rdx = t348;

    // 0x1412860bd: xor r8, r10
    r8 = t349;

    // 0x1412860c0: mov r9, qword ptr [rbp - 0x30]
    r9 = v8675;

    // 0x1412860c4: lea rax, [rdx + r9]
    rax = t350;

    // 0x1412860c8: sub r9, r8
    r9 = t351;

    // 0x1412860cb: mov rbx, r9
    rbx = v14855;

    // 0x1412860d8: add r9, rbx
    r9 = t352;

    // 0x1412860df: sub r8, r15
    r8 = t353;

    // 0x1412860e2: sub r8, rax
    r8 = v14879;

    // 0x1412860f3: add rbx, r9
    rbx = v14899;

    // 0x1412860f6: add rbx, r8
    rbx = t354;

    // 0x1412860f9: add rdx, qword ptr [rbp - 0x80]
    rdx = t355;

    // 0x1412860fd: add r15, r12
    r15 = t356;

    // 0x141286100: mov r14, qword ptr [rbp - 0x20]
    r14 = v7899;

    // 0x141286104: imul rbx, r14
    rbx = t357;

    // 0x141286108: sub rdx, rbx
    rdx = t358;

    // 0x14128610b: sub rdx, rax
    rdx = v14939;

    // 0x14128610e: add r15, rax
    r15 = v14925;

    // 0x141286111: add r15, rbx
    r15 = t359;

    // 0x141286114: mov r12, qword ptr [rbp - 0x10]
    r12 = v8392;

    // 0x141286118: imul rdx, r12
    rdx = t360;

    // 0x14128611c: add r15, rdx
    r15 = t361;

    // 0x141286130: xor rax, r10
    rax = t362;

    // 0x14128613d: xor rdx, r10
    rdx = t363;

    // 0x141286140: sub rdx, rax
    rdx = t364;

    // 0x14128614d: add r8, rdx
    r8 = t365;

    // 0x141286150: add rax, qword ptr [rbp - 0xb8]
    rax = t366;

    // 0x141286161: add rdx, rax
    rdx = t367;

    // 0x141286164: imul r8, r14
    r8 = t368;

    // 0x141286168: add rdx, r8
    rdx = t369;

    // 0x141286172: mov rcx, qword ptr [rbp - 0x50]
    rcx = v14810;

    // 0x141286187: mov r8, rcx
    r8 = v15073;

    // 0x1412861a1: or rdx, r8
    rdx = v15088;

    // 0x1412861a4: mov rax, rcx
    rax = v15073;

    // 0x1412861c6: or rdx, rax
    rdx = v15177;

    // 0x1412861d7: mov r10, rax
    r10 = v15210;

    // 0x1412861ee: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8785;

    // 0x1412861f2: mov r9, rbx
    r9 = v15228;

    // 0x1412861f5: xor r9, r8
    r9 = v15226;

    // 0x1412861fc: mov rcx, r9
    rcx = v15239;

    // 0x141286203: mov rax, r9
    rax = v15239;

    // 0x14128620d: add r10, rdx
    r10 = v15218;

    // 0x141286210: mov r11, r10
    r11 = v15268;

    // 0x141286224: mov r9, rbx
    r9 = v15228;

    // 0x141286227: xor r9, r8
    r9 = v15289;

    // 0x14128622e: mov rcx, r9
    rcx = v15300;

    // 0x141286235: mov rdx, r9
    rdx = v15300;

    // 0x141286260: mov r9, rbx
    r9 = v15228;

    // 0x141286263: xor r9, rax
    r9 = v15356;

    // 0x14128626a: mov rcx, r9
    rcx = v15367;

    // 0x141286271: mov r10, r9
    r10 = v15367;

    // 0x141286292: imul r11, r12
    r11 = t370;

    // 0x1412862a7: mov r10, r13
    r10 = v14656;

    // 0x1412862c0: mov r8, rbx
    r8 = v15228;

    // 0x1412862c3: xor r8, r11
    r8 = v15462;

    // 0x1412862ca: mov rcx, r8
    rcx = v15473;

    // 0x1412862d1: mov r9, r8
    r9 = v15473;

    // 0x1412862f9: mov r11, r8
    r11 = v15537;

    // 0x141286306: mov r9, rbx
    r9 = v15228;

    // 0x141286309: xor r9, r8
    r9 = v15541;

    // 0x141286310: mov rcx, r9
    rcx = v15552;

    // 0x141286313: mov rbx, r9
    rbx = v15552;

    // 0x14128633f: mov ebx, r14d
    rbx = t371;

    // 0x141286342: and bl, byte ptr [rbp - 0x78]
    rbx = t372;

    // 0x14128634f: mov r11, qword ptr [rbp - 0x178]
    r11 = v8033;

    // 0x141286356: mov rdx, r11
    rdx = v15639;

    // 0x141286359: xor rdx, rax
    rdx = t373;

    // 0x14128635c: imul rdx, rax
    rdx = t374;

    // 0x141286360: mov rcx, rdx
    rcx = v15650;

    // 0x141286363: shr rcx, 0x3c
    rcx = t375;

    // 0x141286367: mov r13, rdx
    r13 = v15650;

    // 0x14128636a: shr r13, 0x20
    r13 = t376;

    // 0x14128636e: shr r13, cl
    r13 = t377;

    // 0x14128637b: mov r9, r11
    r9 = v15639;

    // 0x14128637e: xor r9, r8
    r9 = t378;

    // 0x141286381: imul r9, r8
    r9 = t379;

    // 0x141286385: mov rcx, r9
    rcx = v15690;

    // 0x141286388: shr rcx, 0x3c
    rcx = t380;

    // 0x14128638c: mov r14, r9
    r14 = v15690;

    // 0x14128638f: shr r14, 0x20
    r14 = t381;

    // 0x141286393: shr r14, cl
    r14 = t382;

    // 0x141286396: xor r13, rdx
    r13 = t383;

    // 0x141286399: imul r13, rax
    r13 = t384;

    // 0x14128639d: xor r14, r9
    r14 = t385;

    // 0x1412863a0: imul r14, r8
    r14 = t386;

    // 0x1412863a4: xor r14, r13
    r14 = t387;

    // 0x1412863b1: xor rdx, r14
    rdx = t388;

    // 0x1412863be: mov r8, r11
    r8 = v15639;

    // 0x1412863c1: xor r8, rax
    r8 = t389;

    // 0x1412863c4: imul r8, rax
    r8 = t390;

    // 0x1412863c8: mov rcx, r8
    rcx = v15768;

    // 0x1412863cb: shr rcx, 0x3c
    rcx = t391;

    // 0x1412863cf: mov r9, r8
    r9 = v15768;

    // 0x1412863d2: shr r9, 0x20
    r9 = t392;

    // 0x1412863d6: shr r9, cl
    r9 = t393;

    // 0x1412863d9: xor r9, r8
    r9 = t394;

    // 0x1412863dc: imul r9, rax
    r9 = t395;

    // 0x1412863e0: xor r9, r13
    r9 = t396;

    // 0x1412863ed: xor rax, r9
    rax = t397;

    // 0x1412863fa: mov r9, r11
    r9 = v15639;

    // 0x1412863fd: xor r9, r8
    r9 = t398;

    // 0x141286400: imul r9, r8
    r9 = t399;

    // 0x141286404: mov rcx, r9
    rcx = v15835;

    // 0x141286407: shr rcx, 0x3c
    rcx = t400;

    // 0x14128640b: mov r14, r9
    r14 = v15835;

    // 0x14128640e: shr r14, 0x20
    r14 = t401;

    // 0x141286412: shr r14, cl
    r14 = t402;

    // 0x141286415: or rax, rdx
    rax = t403;

    // 0x141286418: xor r14, r9
    r14 = t404;

    // 0x14128641b: imul r14, r8
    r14 = t405;

    // 0x14128641f: xor r14, r13
    r14 = t406;

    // 0x14128642c: xor rcx, r14
    rcx = t407;

    // 0x14128644b: add r15, r12
    r15 = v15619;

    // 0x141286457: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9330;

    // 0x14128645e: mov r9, qword ptr [rbp - 0x20]
    r9 = v7899;

    // 0x141286462: and edx, r9d
    rdx = t408;

    // 0x141286469: sub r12, r15
    r12 = v15904;

    // 0x141286476: add r14, r12
    r14 = v15962;

    // 0x141286479: imul r14, rdx
    r14 = t409;

    // 0x14128647d: mov rdx, r12
    rdx = v15954;

    // 0x141286480: sub rdx, r14
    rdx = t410;

    // 0x14128648d: add r15, rdx
    r15 = t411;

    // 0x14128649c: or rcx, rax
    rcx = t412;

    // 0x1412864a4: sete al
    rax = t413;

    // 0x1412864a7: and eax, r9d
    rax = t414;

    // 0x1412864b8: xor r11, rax
    r11 = t415;

    // 0x1412864bb: imul r11, rax
    r11 = t416;

    // 0x1412864bf: mov rcx, r11
    rcx = v16052;

    // 0x1412864c2: shr rcx, 0x3c
    rcx = t417;

    // 0x1412864c6: mov r8, r11
    r8 = v16052;

    // 0x1412864c9: shr r8, 0x20
    r8 = t418;

    // 0x1412864cd: shr r8, cl
    r8 = t419;

    // 0x1412864d0: xor r8, r11
    r8 = t420;

    // 0x1412864d3: imul r8, rax
    r8 = t421;

    // 0x1412864d7: xor r8, r13
    r8 = t422;

    // 0x1412864e1: add r12, r8
    r12 = v16092;

    // 0x1412864e4: sub r12, r14
    r12 = t423;

    // 0x1412864e7: sub r12, r15
    r12 = v16118;

    // 0x1412864f4: xor rsi, r13
    rsi = v16134;

    // 0x1412864fb: mov rcx, rsi
    rcx = v16143;

    // 0x141286502: mov r9, rsi
    r9 = v16143;

    // 0x141286516: mov r11, qword ptr [rbp - 0x148]
    r11 = v10503;

    // 0x14128651d: xor r11, rax
    r11 = v16172;

    // 0x141286524: mov rcx, r11
    rcx = v16183;

    // 0x14128652b: mov r8, r11
    r8 = v16183;

    // 0x14128653f: add rbx, r12
    rbx = t424;

    // 0x141286553: mov r11, qword ptr [rbp - 0x88]
    r11 = v9330;

    // 0x14128655a: mov eax, r11d
    rax = t425;

    // 0x14128655d: xor eax, 0x7d
    rax = t426;

    // 0x141286560: add eax, 0xee3ff81b
    rax = t427;

    // 0x141286565: mov ecx, eax
    rcx = t427;

    // 0x141286578: xor rdi, rsi
    rdi = v16279;

    // 0x14128657f: mov rcx, rdi
    rcx = v16288;

    // 0x141286586: mov r12, rdi
    r12 = v16288;

    // 0x1412865ac: mov r8, qword ptr [rbp - 0x80]
    r8 = v16025;

    // 0x1412865b0: imul rbx, r8
    rbx = t428;

    // 0x1412865b4: sub rdx, r15
    rdx = v15978;

    // 0x1412865b7: sub rdx, rbx
    rdx = t429;

    // 0x1412865c4: add rsi, rdx
    rsi = t430;

    // 0x1412865c7: add rsi, r9
    rsi = t431;

    // 0x1412865ca: mov ecx, eax
    rcx = t427;

    // 0x1412865d6: mov eax, r11d
    rax = t432;

    // 0x1412865d9: mov r9, r11
    r9 = v16247;

    // 0x1412865dc: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8392;

    // 0x1412865e0: and al, dil
    rax = t433;

    // 0x1412865e3: add rsi, r12
    rsi = t434;

    // 0x1412865e6: movzx eax, al
    rax = t435;

    // 0x1412865e9: imul rsi, rax
    rsi = t436;

    // 0x1412865ed: mov r13, rax
    r13 = v16442;

    // 0x1412865f4: sub rdx, rsi
    rdx = t437;

    // 0x141286601: add rax, rdx
    rax = t438;

    // 0x141286604: add r10, qword ptr [rbp - 0x1f8]
    r10 = v7822;

    // 0x14128660b: add r10, qword ptr [rbp - 0x30]
    r10 = v16479;

    // 0x14128660f: add r10, r14
    r10 = t439;

    // 0x141286612: add r10, r15
    r10 = v16495;

    // 0x141286615: add r10, rbx
    r10 = t440;

    // 0x141286618: add r10, rsi
    r10 = t441;

    // 0x141286625: add rcx, r10
    rcx = t442;

    // 0x141286628: mov rdx, qword ptr [rbp - 0x200]
    rdx = v14323;

    // 0x141286639: mov r11, rdx
    r11 = v16546;

    // 0x141286640: add rcx, rax
    rcx = v16529;

    // 0x14128664a: mov ecx, r9d
    rcx = t443;

    // 0x14128664d: xor cl, 0x43
    rcx = t444;

    // 0x141286650: add cl, 0x2a
    rcx = t445;

    // 0x141286653: mov r15, qword ptr [rbp - 0x218]
    r15 = v9475;

    // 0x14128665a: mov rax, r15
    rax = v16602;

    // 0x14128665d: shr rax, cl
    rax = t446;

    // 0x141286660: mov rbx, qword ptr [rbp - 0x1a8]
    rbx = v7981;

    // 0x141286667: sub rbx, rax
    rbx = t447;

    // 0x14128666a: mov r12, qword ptr [rbp - 0xa0]
    r12 = v9127;

    // 0x141286671: mov rcx, qword ptr [rbp - 0x18]
    rcx = v15581;

    // 0x141286675: or r12, rcx
    r12 = v16625;

    // 0x141286678: mov rsi, r12
    rsi = v16627;

    // 0x14128667f: mov ecx, r9d
    rcx = t448;

    // 0x141286682: xor cl, 0x57
    rcx = t449;

    // 0x141286685: add cl, 0x44
    rcx = t450;

    // 0x141286688: mov rdi, r15
    rdi = v16602;

    // 0x14128668b: shr rdi, cl
    rdi = t451;

    // 0x14128668e: sub rdi, rax
    rdi = t452;

    // 0x141286691: lea rdx, [rsi + rax]
    rdx = v16606;

    // 0x141286695: sub rdi, rsi
    rdi = v16667;

    // 0x141286698: sub rbx, rsi
    rbx = v16615;

    // 0x14128669b: imul rdi, qword ptr [rbp - 0x40]
    rdi = t453;

    // 0x1412866a0: add rdx, rdi
    rdx = t454;

    // 0x1412866a3: sub rbx, rdi
    rbx = t455;

    // 0x1412866a6: mov rax, qword ptr [rbp - 0xb0]
    rax = v11784;

    // 0x1412866b6: mov r10, r8
    r10 = v16361;

    // 0x1412866b9: or r10, qword ptr [rbp - 0x78]
    r10 = v16730;

    // 0x1412866c1: or r10, r13
    r10 = t456;

    // 0x1412866c4: or r10, r11
    r10 = v16750;

    // 0x1412866d4: mov r8, rax
    r8 = v16764;

    // 0x1412866d7: xor r8, rdi
    r8 = v16766;

    // 0x1412866de: mov rcx, r8
    rcx = v16777;

    // 0x1412866e5: mov rsi, r8
    rsi = v16777;

    // 0x1412866ef: mov rcx, rbx
    rcx = v16705;

    // 0x1412866f2: imul rcx, r10
    rcx = t457;

    // 0x1412866f6: add rcx, rdx
    rcx = t458;

    // 0x141286711: mov r8, rax
    r8 = v16764;

    // 0x141286714: xor r8, rdi
    r8 = v16842;

    // 0x14128671b: mov rcx, r8
    rcx = v16853;

    // 0x141286722: mov rdx, r8
    rdx = v16853;

    // 0x141286740: mov r11, rax
    r11 = v16764;

    // 0x141286743: xor r11, r8
    r11 = v16900;

    // 0x14128674a: mov rcx, r11
    rcx = v16911;

    // 0x141286751: mov rdi, r11
    rdi = v16911;

    // 0x14128677c: xor rax, rsi
    rax = v16967;

    // 0x141286783: mov rcx, rax
    rcx = v16976;

    // 0x14128678a: mov r8, rax
    r8 = v16976;

    // 0x1412867a1: or rcx, rbx
    rcx = v16942;

    // 0x1412867bb: or rax, rcx
    rax = v17014;

    // 0x1412867dd: mov r8, rcx
    r8 = v17074;

    // 0x1412867e0: mov rdi, rcx
    rdi = v17074;

    // 0x1412867e3: xor r8, rsi
    r8 = v17076;

    // 0x1412867ea: mov rcx, r8
    rcx = v17089;

    // 0x1412867f1: mov rdx, r8
    rdx = v17089;

    // 0x14128680c: mov r11, rdi
    r11 = v17080;

    // 0x14128680f: xor r11, r8
    r11 = v17129;

    // 0x141286816: mov rcx, r11
    rcx = v17140;

    // 0x14128681d: mov rsi, r11
    rsi = v17140;

    // 0x14128683b: mov r11, rdi
    r11 = v17080;

    // 0x141286845: xor r11, r8
    r11 = v17187;

    // 0x14128684c: mov rcx, r11
    rcx = v17209;

    // 0x141286853: mov rbx, r11
    rbx = v17209;

    // 0x141286881: or rsi, rcx
    rsi = v17240;

    // 0x14128688e: mov r11, rdi
    r11 = v17080;

    // 0x141286891: xor r11, r8
    r11 = v17281;

    // 0x141286898: mov rcx, r11
    rcx = v17292;

    // 0x14128689f: mov rbx, r11
    rbx = v17292;

    // 0x1412868c4: or rcx, rsi
    rcx = v17274;

    // 0x1412868eb: mov rdx, rax
    rdx = v17406;

    // 0x1412868ee: xor rdx, r8
    rdx = v17408;

    // 0x1412868f5: mov rcx, rdx
    rcx = v17419;

    // 0x1412868fc: mov rsi, rdx
    rsi = v17419;

    // 0x141286913: mov rbx, rax
    rbx = v17406;

    // 0x141286916: xor rbx, r11
    rbx = v17455;

    // 0x14128691d: mov rcx, rbx
    rcx = v17466;

    // 0x141286924: mov rdx, rbx
    rdx = v17466;

    // 0x141286946: mov r11, rax
    r11 = v17406;

    // 0x141286949: xor r11, r8
    r11 = v17517;

    // 0x141286950: mov rcx, r11
    rcx = v17528;

    // 0x141286957: mov rbx, r11
    rbx = v17528;

    // 0x14128695e: shr rbx, cl
    rbx = v17543;

    // 0x141286985: or r8, rcx
    r8 = v17559;

    // 0x141286992: xor rax, rsi
    rax = v17600;

    // 0x141286999: mov rcx, rax
    rcx = v17609;

    // 0x1412869a0: mov r11, rax
    r11 = v17609;

    // 0x1412869c3: or rax, r8
    rax = v17593;

    // 0x1412869e7: mov r11, rax
    r11 = v17707;

    // 0x1412869ea: xor r11, r8
    r11 = v17709;

    // 0x1412869f1: mov rcx, r11
    rcx = v17720;

    // 0x1412869f8: mov rdx, r11
    rdx = v17720;

    // 0x141286a18: mov r11, rax
    r11 = v17707;

    // 0x141286a1b: xor r11, rsi
    r11 = v17775;

    // 0x141286a22: mov rcx, r11
    rcx = v17786;

    // 0x141286a29: mov r8, r11
    r8 = v17786;

    // 0x141286a30: shr r8, cl
    r8 = v17801;

    // 0x141286a47: mov rbx, rax
    rbx = v17707;

    // 0x141286a4a: xor rbx, r11
    rbx = v17833;

    // 0x141286a51: mov rcx, rbx
    rcx = v17844;

    // 0x141286a58: mov rsi, rbx
    rsi = v17844;

    // 0x141286a83: xor rax, r8
    rax = v17900;

    // 0x141286a8a: mov rcx, rax
    rcx = v17909;

    // 0x141286a91: mov r11, rax
    r11 = v17909;

    // 0x141286aa8: or rcx, r14
    rcx = v17875;

    // 0x141286ac4: or rax, rcx
    rax = v17947;

    // 0x141286ae7: xor rcx, r9
    rcx = t459;

    // 0x141286af4: add rax, rcx
    rax = t460;

    // 0x141286afc: adc rcx, -1
    rcx = t461;

    // 0x141286b05: mov rsi, rcx
    rsi = v18061;

    // 0x141286b08: shl rax, 0x20
    rax = t462;

    // 0x141286b0c: or rax, rdi
    rax = t463;

    // 0x141286b19: imul rcx, rax
    rcx = t464;

    // 0x141286b27: imul rsi, rdx
    rsi = t465;

    // 0x141286b2b: mul rdx
    rax = t466;
    rdx = t467;

    // 0x141286b2e: add rsi, rdx
    rsi = t468;

    // 0x141286b31: add rsi, rcx
    rsi = t469;

    // 0x141286b34: mov rdx, rsi
    rdx = v18109;

    // 0x141286b37: mov rcx, qword ptr [rbp - 0x118]
    rcx = v8007;

    // 0x141286b3e: mov rsi, rax
    rsi = v18096;

    // 0x141286b41: sub rsi, rcx
    rsi = v18121;

    // 0x141286b44: mov rax, qword ptr [rbp - 0x120]
    rax = v7994;

    // 0x141286b4b: sbb rdx, rax
    rdx = t470;

    // 0x141286b4e: mov rdi, rdx
    rdi = v18133;

    // 0x141286b51: mov dl, byte ptr [rbp - 7]
    rdx = t471;

    // 0x141286b54: or dl, byte ptr [rbp - 0xf0]
    rdx = t471;

    // 0x141286b5a: or dl, byte ptr [rbp - 0x108]
    rdx = t471;

    // 0x141286b60: or dl, byte ptr [rbp - 0xa8]
    rdx = t471;

    // 0x141286b6e: mov dl, byte ptr [rbp - 1]
    rdx = t471;

    // 0x141286b71: or dl, byte ptr [rbp - 3]
    rdx = t471;

    // 0x141286b74: or dl, byte ptr [rbp - 4]
    rdx = t471;

    // 0x141286b77: or dl, bl
    rdx = t471;

    // 0x141286b7c: or edx, r9d
    rdx = t472;

    // 0x141286b7f: and edx, dword ptr [rbp - 0x10]
    rdx = t473;

    // 0x141286b89: imul rdi, rdx
    rdi = t474;

    // 0x141286b8d: imul rsi, rdx
    rsi = t475;

    // 0x141286b91: add rsi, rcx
    rsi = v18238;

    // 0x141286b9b: adc rdi, rax
    rdi = t476;

    // 0x141286ba5: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v8020;

    // 0x141286bac: mov rdi, qword ptr [rbp - 0x50]
    rdi = v14810;

    // 0x141286bb0: sub rcx, rdi
    rcx = v18280;

    // 0x141286bb3: mov eax, r9d
    rax = t477;

    // 0x141286bb6: mov r13, r9
    r13 = v16421;

    // 0x141286bb9: xor al, 1
    rax = t478;

    // 0x141286bbb: movzx eax, al
    rax = t479;

    // 0x141286bbe: mov esi, eax
    rsi = t479;

    // 0x141286bc0: or al, byte ptr [rbp - 0x98]
    rax = t480;

    // 0x141286bc6: movzx edx, al
    rdx = t481;

    // 0x141286bcf: or rdx, r10
    rdx = v16757;

    // 0x141286bd9: mov rax, rcx
    rax = v18284;

    // 0x141286bdc: imul rax, rdx
    rax = t482;

    // 0x141286be0: add rax, rdi
    rax = v18355;

    // 0x141286bea: and esi, 1
    rsi = t483;

    // 0x141286bf6: mov rdi, r15
    rdi = v16602;

    // 0x141286bf9: mov r8d, edi
    r8 = t484;

    // 0x141286bfc: and r8d, ecx
    r8 = t485;

    // 0x141286bff: mov rsi, r15
    rsi = v16602;

    // 0x141286c02: shr rsi, 0x1b
    rsi = t486;

    // 0x141286c06: mov eax, esi
    rax = t487;

    // 0x141286c0e: or eax, r14d
    rax = t488;

    // 0x141286c11: lea r11d, [r15 - 1]
    r11 = t489;

    // 0x141286c15: and r11d, ecx
    r11 = t490;

    // 0x141286c1d: setne bl
    rbx = t491;

    // 0x141286c25: seta dl
    rdx = t492;

    // 0x141286c28: add esi, ebx
    rsi = t493;

    // 0x141286c2a: lea r11d, [rsi + r14]
    r11 = t494;

    // 0x141286c34: mov r14d, r11d
    r14 = t494;

    // 0x141286c37: and r14d, ecx
    r14 = t495;

    // 0x141286c3a: sub r11d, eax
    r11 = t496;

    // 0x141286c3d: sub r11d, edx
    r11 = t497;

    // 0x141286c40: and ecx, r11d
    rcx = t498;

    // 0x141286c43: shl r11, 0x1b
    r11 = t499;

    // 0x141286c47: mov r8d, edi
    r8 = t500;

    // 0x141286c4a: and r8d, 0x7ffffff
    r8 = t501;

    // 0x141286c51: or r8, r11
    r8 = t502;

    // 0x141286c5a: setb r15b
    r15 = t503;

    // 0x141286c67: sete r11b
    r11 = t504;

    // 0x141286c6b: and r11d, ebx
    r11 = t505;

    // 0x141286c6e: or r11d, r15d
    r11 = t506;

    // 0x141286c76: seta sil
    rsi = t507;

    // 0x141286c7a: add eax, edx
    rax = t508;

    // 0x141286c7c: neg eax
    rax = t509;

    // 0x141286c85: sete cl
    rcx = t510;

    // 0x141286c88: and ecx, edx
    rcx = t511;

    // 0x141286c8a: or ecx, esi
    rcx = t512;

    // 0x141286c8c: sub r11d, ecx
    r11 = t513;

    // 0x141286c99: and rax, r8
    rax = t514;

    // 0x141286c9c: shl r11, 0x36
    r11 = t515;

    // 0x141286ca0: or rax, r11
    rax = t516;

    // 0x141286ca3: mov rcx, rdi
    rcx = v18399;

    // 0x141286ca6: shr rcx, 0x21
    rcx = t517;

    // 0x141286caf: mov esi, ecx
    rsi = t518;

    // 0x141286cb1: or esi, edx
    rsi = t519;

    // 0x141286cb3: sub ecx, esi
    rcx = t520;

    // 0x141286cb5: add ecx, edx
    rcx = t521;

    // 0x141286cb7: shl rcx, 0x21
    rcx = t522;

    // 0x141286cc5: mov rdx, rdi
    rdx = v18399;

    // 0x141286cc8: and rdx, rsi
    rdx = t523;

    // 0x141286ccb: or rdx, rcx
    rdx = t524;

    // 0x141286cce: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v8059;

    // 0x141286cd5: sub rcx, rax
    rcx = t525;

    // 0x141286cdc: sub rdx, rax
    rdx = t526;

    // 0x141286cdf: add rax, r12
    rax = v18695;

    // 0x141286ce2: sub rdx, r12
    rdx = v18781;

    // 0x141286ce5: sub rcx, r12
    rcx = v18769;

    // 0x141286ce8: mov rdi, qword ptr [rbp - 0x40]
    rdi = v15936;

    // 0x141286cec: imul rdx, rdi
    rdx = t527;

    // 0x141286cf0: add rax, rdx
    rax = t528;

    // 0x141286cf3: sub rcx, rdx
    rcx = t529;

    // 0x141286cf6: imul rcx, r10
    rcx = t530;

    // 0x141286cfa: add rcx, rax
    rcx = t531;

    // 0x141286d0e: xor rax, r13
    rax = t532;

    // 0x141286d1b: mov r14, qword ptr [rbp - 0x90]
    r14 = v8072;

    // 0x141286d26: sub rbx, rax
    rbx = t533;

    // 0x141286d33: add rbx, r15
    rbx = t534;

    // 0x141286d3e: add rbx, rax
    rbx = v18860;

    // 0x141286d4b: xor rax, r13
    rax = t535;

    // 0x141286d4e: sub r14, rbx
    r14 = t536;

    // 0x141286d51: lea rcx, [r14 + r15]
    rcx = t537;

    // 0x141286d5a: sub rax, rbx
    rax = t538;

    // 0x141286d64: sub rax, rcx
    rax = v18928;

    // 0x141286d67: mov r10, rcx
    r10 = v18924;

    // 0x141286d78: add r12, rax
    r12 = t539;

    // 0x141286d8a: mov r11, qword ptr [rbp - 0xf8]
    r11 = v11665;

    // 0x141286da2: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v11784;

    // 0x141286dca: mov rax, r11
    rax = v19051;

    // 0x141286dcd: xor rax, rsi
    rax = v19058;

    // 0x141286dd4: mov rcx, rax
    rcx = v19069;

    // 0x141286ddb: mov rdx, rax
    rdx = v19069;

    // 0x141286df2: mov r9, r11
    r9 = v19051;

    // 0x141286df5: xor r9, r8
    r9 = v19105;

    // 0x141286dfc: mov rcx, r9
    rcx = v19116;

    // 0x141286e03: mov rax, r9
    rax = v19116;

    // 0x141286e25: mov r8, r11
    r8 = v19051;

    // 0x141286e28: xor r8, rsi
    r8 = v19167;

    // 0x141286e2f: mov rcx, r8
    rcx = v19178;

    // 0x141286e36: mov r9, r8
    r9 = v19178;

    // 0x141286e64: or rdx, rcx
    rdx = v19209;

    // 0x141286e71: xor r11, rsi
    r11 = v19250;

    // 0x141286e78: mov rcx, r11
    rcx = v19259;

    // 0x141286e7f: mov r8, r11
    r8 = v19259;

    // 0x141286ea0: mov rsi, r12
    rsi = v18970;

    // 0x141286ea3: imul rsi, rdi
    rsi = t540;

    // 0x141286eae: sub r15, r10
    r15 = v18883;

    // 0x141286eb1: add r14, r15
    r14 = t541;

    // 0x141286eb4: sub r14, rsi
    r14 = t542;

    // 0x141286eb7: imul r14, qword ptr [rbp - 0x30]
    r14 = t543;

    // 0x141286ec3: mov r12, qword ptr [rbp - 0x38]
    r12 = v14403;

    // 0x141286ece: add r12, qword ptr [rbp - 0x58]
    r12 = v14795;

    // 0x141286ee0: sub r15, rbx
    r15 = t544;

    // 0x141286ee3: sub r15, rsi
    r15 = t545;

    // 0x141286ee6: sub r15, r14
    r15 = t546;

    // 0x141286ee9: add r12, r15
    r12 = v19410;

    // 0x141286eec: mov r14, r15
    r14 = v19410;

    // 0x141286eef: imul r12, qword ptr [rbp - 0x20]
    r12 = t547;

    // 0x141286ef4: or rax, rdx
    rax = v19243;

    // 0x141286ef7: sete sil
    rsi = t548;

    // 0x141286efb: mov rcx, qword ptr [rbp - 0x210]
    rcx = v13331;

    // 0x141286f0b: mov rax, qword ptr [rbp - 0x70]
    rax = v13473;

    // 0x141286f2a: mov r8, rcx
    r8 = v19483;

    // 0x141286f2d: mov rbx, rcx
    rbx = v19483;

    // 0x141286f30: xor r8, rdi
    r8 = v19490;

    // 0x141286f37: mov rcx, r8
    rcx = v19503;

    // 0x141286f3e: mov rdx, r8
    rdx = v19503;

    // 0x141286f52: mov r10, rbx
    r10 = v19494;

    // 0x141286f55: xor r10, r9
    r10 = v19532;

    // 0x141286f5c: mov rcx, r10
    rcx = v19543;

    // 0x141286f63: mov rax, r10
    rax = v19543;

    // 0x141286f95: mov r8, rbx
    r8 = v19494;

    // 0x141286f98: xor r8, rdx
    r8 = v19610;

    // 0x141286f9f: mov rcx, r8
    rcx = v19621;

    // 0x141286fa6: mov r9, r8
    r9 = v19621;

    // 0x141286fc7: or rdx, rdi
    rdx = v19603;

    // 0x141286fd4: xor rbx, rdi
    rbx = v19684;

    // 0x141286fdb: mov rcx, rbx
    rcx = v19693;

    // 0x141286fe2: mov r8, rbx
    r8 = v19693;

    // 0x141286fe9: shr r8, cl
    r8 = v19708;

    // 0x141287003: or rax, rdx
    rax = v19677;

    // 0x141287018: mov rbx, qword ptr [rbp - 0x248]
    rbx = v10339;

    // 0x141287046: mov r8, rbx
    r8 = v19827;

    // 0x141287049: xor r8, rdi
    r8 = v19834;

    // 0x141287050: mov rcx, r8
    rcx = v19845;

    // 0x141287057: mov rax, r8
    rax = v19845;

    // 0x14128705e: shr rax, cl
    rax = v19860;

    // 0x141287072: mov r8, rbx
    r8 = v19827;

    // 0x141287075: xor r8, rdi
    r8 = v19885;

    // 0x14128707c: mov rcx, r8
    rcx = v19896;

    // 0x141287083: mov r9, r8
    r9 = v19896;

    // 0x14128708a: shr r9, cl
    r9 = v19911;

    // 0x1412870ae: mov r9, rbx
    r9 = v19827;

    // 0x1412870b1: xor r9, r8
    r9 = v19952;

    // 0x1412870b8: mov rcx, r9
    rcx = v19963;

    // 0x1412870bf: mov r10, r9
    r10 = v19963;

    // 0x1412870ea: xor rbx, r9
    rbx = v20019;

    // 0x1412870f1: mov rcx, rbx
    rcx = v20028;

    // 0x1412870f8: mov r10, rbx
    r10 = v20028;

    // 0x141287102: or r8, rdi
    r8 = v19945;

    // 0x141287121: or rax, r8
    rax = v20057;

    // 0x141287127: mov rax, qword ptr [rbp - 0x220]
    rax = v12146;

    // 0x141287137: mov r10, qword ptr [rbp - 0x240]
    r10 = v11304;

    // 0x141287165: mov rax, r10
    rax = v20184;

    // 0x141287168: xor rax, rdi
    rax = v20191;

    // 0x14128716f: mov rcx, rax
    rcx = v20202;

    // 0x141287176: mov rsi, rax
    rsi = v20202;

    // 0x14128718d: mov r9, r10
    r9 = v20184;

    // 0x141287190: xor r9, r8
    r9 = v20238;

    // 0x141287197: mov rcx, r9
    rcx = v20249;

    // 0x14128719e: mov rax, r9
    rax = v20249;

    // 0x1412871c0: mov r8, r10
    r8 = v20184;

    // 0x1412871c3: xor r8, rdi
    r8 = v20300;

    // 0x1412871ca: mov rcx, r8
    rcx = v20311;

    // 0x1412871d1: mov r9, r8
    r9 = v20311;

    // 0x1412871ff: or rsi, rcx
    rsi = v20342;

    // 0x14128720c: xor r10, rdi
    r10 = v20383;

    // 0x141287213: mov rcx, r10
    rcx = v20392;

    // 0x14128721a: mov r8, r10
    r8 = v20392;

    // 0x141287240: or rax, rsi
    rax = v20376;

    // 0x141287246: mov rax, qword ptr [rbp - 0x230]
    rax = v11966;

    // 0x141287263: mov rsi, rax
    rsi = v20488;

    // 0x141287266: xor rsi, r8
    rsi = v20490;

    // 0x14128726d: mov rcx, rsi
    rcx = v20501;

    // 0x141287274: mov rdi, rsi
    rdi = v20501;

    // 0x14128728b: mov r10, rax
    r10 = v20488;

    // 0x14128728e: xor r10, r9
    r10 = v20537;

    // 0x141287295: mov rcx, r10
    rcx = v20548;

    // 0x14128729c: mov rsi, r10
    rsi = v20548;

    // 0x1412872be: mov r9, rax
    r9 = v20488;

    // 0x1412872c1: xor r9, r8
    r9 = v20599;

    // 0x1412872c8: mov rcx, r9
    rcx = v20610;

    // 0x1412872cf: mov r10, r9
    r10 = v20610;

    // 0x1412872fd: or rdi, rcx
    rdi = v20641;

    // 0x14128730a: xor rax, r8
    rax = v20682;

    // 0x141287311: mov rcx, rax
    rcx = v20691;

    // 0x141287318: mov r9, rax
    r9 = v20691;

    // 0x141287340: or rax, rdi
    rax = v20675;

    // 0x141287346: mov r11, rcx
    r11 = v20775;

    // 0x141287369: mov rdi, rax
    rdi = v20807;

    // 0x14128736c: xor rdi, rsi
    rdi = v20809;

    // 0x141287373: mov rcx, rdi
    rcx = v20820;

    // 0x14128737a: mov r8, rdi
    r8 = v20820;

    // 0x141287395: mov r9, rax
    r9 = v20807;

    // 0x141287398: xor r9, rdi
    r9 = v20860;

    // 0x14128739f: mov rcx, r9
    rcx = v20871;

    // 0x1412873a6: mov rsi, r9
    rsi = v20871;

    // 0x1412873d1: mov r9, rax
    r9 = v20807;

    // 0x1412873d4: xor r9, r8
    r9 = v20927;

    // 0x1412873db: mov rcx, r9
    rcx = v20938;

    // 0x1412873e2: mov r10, r9
    r10 = v20938;

    // 0x14128740d: xor rax, r9
    rax = v20994;

    // 0x141287414: mov rcx, rax
    rcx = v21003;

    // 0x14128741b: mov r10, rax
    r10 = v21003;

    // 0x141287425: or r8, rdi
    r8 = v20920;

    // 0x141287449: or rax, r8
    rax = v21032;

    // 0x14128744f: mov r10, rcx
    r10 = v21096;

    // 0x141287463: mov r9, qword ptr [rbp - 0x130]
    r9 = v11123;

    // 0x14128746a: mov rsi, r9
    rsi = v21113;

    // 0x14128746d: xor rsi, rdx
    rsi = v21111;

    // 0x141287474: mov rcx, rsi
    rcx = v21124;

    // 0x14128747b: mov rax, rsi
    rax = v21124;

    // 0x141287496: mov rsi, r9
    rsi = v21113;

    // 0x141287499: xor rsi, rdx
    rsi = v21164;

    // 0x1412874a0: mov rcx, rsi
    rcx = v21175;

    // 0x1412874a7: mov rdi, rsi
    rdi = v21175;

    // 0x1412874d2: mov rdi, r9
    rdi = v21113;

    // 0x1412874d5: xor rdi, rsi
    rdi = v21231;

    // 0x1412874dc: mov rcx, rdi
    rcx = v21242;

    // 0x1412874e3: mov r8, rdi
    r8 = v21242;

    // 0x14128750e: mov r8, r9
    r8 = v21113;

    // 0x141287511: xor r8, rdi
    r8 = v21298;

    // 0x141287518: mov rcx, r8
    rcx = v21309;

    // 0x14128751b: mov r9, r8
    r9 = v21309;

    // 0x141287529: or rsi, rdx
    rsi = v21224;

    // 0x14128754d: or rax, rsi
    rax = v21338;

    // 0x141287553: mov r11, rcx
    r11 = v21402;

    // 0x14128755d: mov rax, qword ptr [rbp - 0x100]
    rax = v13851;

    // 0x14128757a: mov r8, rax
    r8 = v21434;

    // 0x14128757d: xor r8, rdi
    r8 = v21436;

    // 0x141287584: mov rcx, r8
    rcx = v21447;

    // 0x14128758b: mov rsi, r8
    rsi = v21447;

    // 0x14128759f: mov r9, qword ptr [rbp - 0xe8]
    r9 = v14977;

    // 0x1412875a6: mov r10, qword ptr [rbp - 0xd8]
    r10 = v15054;

    // 0x1412875b1: mov rcx, qword ptr [rbp - 0x58]
    rcx = v14795;

    // 0x1412875bc: mov r10, qword ptr [rbp - 0xd0]
    r10 = v15423;

    // 0x1412875d8: mov r9, rax
    r9 = v21434;

    // 0x1412875db: xor r9, rdi
    r9 = v21514;

    // 0x1412875e2: mov rcx, r9
    rcx = v21525;

    // 0x1412875e9: mov r8, r9
    r8 = v21525;

    // 0x141287607: mov r10, rax
    r10 = v21434;

    // 0x14128760a: xor r10, r9
    r10 = v21572;

    // 0x141287611: mov rcx, r10
    rcx = v21583;

    // 0x141287618: mov rdi, r10
    rdi = v21583;

    // 0x141287643: xor rax, r8
    rax = v21639;

    // 0x14128764a: mov rcx, rax
    rcx = v21648;

    // 0x141287651: mov r9, rax
    r9 = v21648;

    // 0x141287668: or rcx, rbx
    rcx = v21614;

    // 0x14128768a: or rax, rcx
    rax = v21686;

    // 0x141287691: mov r13, rsi
    r13 = v21743;

    // 0x1412876a2: mov r11, qword ptr [rbp - 0x250]
    r11 = v12709;

    // 0x1412876a9: mov r8, r11
    r8 = v21760;

    // 0x1412876ac: xor r8, rdi
    r8 = v21758;

    // 0x1412876b3: mov rcx, r8
    rcx = v21771;

    // 0x1412876ba: mov rsi, r8
    rsi = v21771;

    // 0x1412876ce: mov r10, r11
    r10 = v21760;

    // 0x1412876d1: xor r10, r9
    r10 = v21800;

    // 0x1412876d8: mov rcx, r10
    rcx = v21811;

    // 0x1412876df: mov rax, r10
    rax = v21811;

    // 0x141287711: mov r8, r11
    r8 = v21760;

    // 0x141287714: xor r8, rsi
    r8 = v21878;

    // 0x14128771b: mov rcx, r8
    rcx = v21889;

    // 0x141287722: mov r9, r8
    r9 = v21889;

    // 0x141287743: or rsi, rdi
    rsi = v21871;

    // 0x141287750: mov r9, r11
    r9 = v21760;

    // 0x141287753: xor r9, rdi
    r9 = v21952;

    // 0x14128775a: mov rcx, r9
    rcx = v21963;

    // 0x141287761: mov r8, r9
    r8 = v21963;

    // 0x14128778c: or rax, rsi
    rax = v21945;

    // 0x1412877a4: or r15d, eax
    r15 = 0x1ff;

    // 0x1412877b1: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v9923;

    // 0x1412877b8: mov rsi, r10
    rsi = v22078;

    // 0x1412877bb: xor rsi, rdx
    rsi = v22076;

    // 0x1412877c2: mov rcx, rsi
    rcx = v22089;

    // 0x1412877c9: mov rax, rsi
    rax = v22089;

    // 0x1412877dd: mov r8, r10
    r8 = v22078;

    // 0x1412877e0: xor r8, rdi
    r8 = v22118;

    // 0x1412877e7: mov rcx, r8
    rcx = v22129;

    // 0x1412877ee: mov r9, r8
    r9 = v22129;

    // 0x141287820: mov rdi, r10
    rdi = v22078;

    // 0x141287823: xor rdi, rdx
    rdi = v22196;

    // 0x14128782a: mov rcx, rdi
    rcx = v22207;

    // 0x141287831: mov r8, rdi
    r8 = v22207;

    // 0x141287852: or rdx, rsi
    rdx = v22189;

    // 0x14128785f: mov r8, r10
    r8 = v22078;

    // 0x141287862: xor r8, rsi
    r8 = v22270;

    // 0x141287869: mov rcx, r8
    rcx = v22281;

    // 0x141287870: mov rdi, r8
    rdi = v22281;

    // 0x141287894: or rax, rdx
    rax = v22263;

    // 0x141287897: sete r11b
    r11 = 0x1;

    // 0x14128789b: mov rax, qword ptr [rbp - 0x258]
    rax = v12290;

    // 0x1412878b8: mov rdi, rax
    rdi = v22370;

    // 0x1412878bb: xor rdi, rdx
    rdi = v22372;

    // 0x1412878c2: mov rcx, rdi
    rcx = v22383;

    // 0x1412878c9: mov rsi, rdi
    rsi = v22383;

    // 0x1412878d0: shr rsi, cl
    rsi = v22398;

    // 0x1412878da: mov rdx, rax
    rdx = v22370;

    // 0x1412878dd: movabs r8, 0x74cad1636d7136cf
    r8 = 0x74cad1636d7136cf;

    // 0x1412878e7: xor rdx, r8
    rdx = v22425;

    // 0x1412878ee: mov rcx, rdx
    rcx = v22434;

    // 0x1412878f5: mov rdi, rdx
    rdi = v22434;

    // 0x141287913: mov r10, rax
    r10 = v22370;

    // 0x141287916: xor r10, r9
    r10 = v22481;

    // 0x14128791d: mov rcx, r10
    rcx = v22492;

    // 0x141287924: mov rdx, r10
    rdx = v22492;

    // 0x14128794f: xor rax, rdi
    rax = v22548;

    // 0x141287956: mov rcx, rax
    rcx = v22557;

    // 0x14128795d: mov r9, rax
    r9 = v22557;

    // 0x141287974: or rcx, rbx
    rcx = v22523;

    // 0x141287996: or rax, rcx
    rax = v22595;

    // 0x1412879bb: mov r10, rax
    r10 = v22680;

    // 0x1412879be: xor r10, r9
    r10 = v22682;

    // 0x1412879c5: mov rcx, r10
    rcx = v22693;

    // 0x1412879cc: mov rsi, r10
    rsi = v22693;

    // 0x1412879d3: shr rsi, cl
    rsi = v22708;

    // 0x1412879ec: mov r10, rax
    r10 = v22680;

    // 0x1412879ef: xor r10, rdx
    r10 = v22747;

    // 0x1412879f6: mov rcx, r10
    rcx = v22758;

    // 0x1412879fd: mov r9, r10
    r9 = v22758;

    // 0x141287a1b: mov rbx, rax
    rbx = v22680;

    // 0x141287a1e: xor rbx, r10
    rbx = v22805;

    // 0x141287a25: mov rcx, rbx
    rcx = v22816;

    // 0x141287a2c: mov rdx, rbx
    rdx = v22816;

    // 0x141287a57: xor rax, r9
    rax = v22872;

    // 0x141287a5e: mov rcx, rax
    rcx = v22881;

    // 0x141287a65: mov r10, rax
    r10 = v22881;

    // 0x141287a7c: or rcx, r13
    rcx = v22847;

    // 0x141287a96: or rax, rcx
    rax = v22919;

    // 0x141287ac6: mov r9, rax
    r9 = v23002;

    // 0x141287ac9: xor r9, rdx
    r9 = v23004;

    // 0x141287ad0: mov rcx, r9
    rcx = v23015;

    // 0x141287ad7: mov rdi, r9
    rdi = v23015;

    // 0x141287aeb: mov rbx, rax
    rbx = v23002;

    // 0x141287aee: xor rbx, r10
    rbx = v23044;

    // 0x141287af5: mov rcx, rbx
    rcx = v23055;

    // 0x141287afc: mov r13, rbx
    r13 = v23055;

    // 0x141287b2e: mov r10, rax
    r10 = v23002;

    // 0x141287b31: xor r10, rdx
    r10 = v23122;

    // 0x141287b38: mov rcx, r10
    rcx = v23133;

    // 0x141287b3f: mov rbx, r10
    rbx = v23133;

    // 0x141287b60: or rdx, r9
    rdx = v23115;

    // 0x141287b6d: xor rax, r9
    rax = v23196;

    // 0x141287b74: mov rcx, rax
    rcx = v23205;

    // 0x141287b7b: mov r10, rax
    r10 = v23205;

    // 0x141287b9f: or rax, rdx
    rax = v23189;

    // 0x141287bc6: mov r10, rax
    r10 = v23301;

    // 0x141287bc9: xor r10, r9
    r10 = v23303;

    // 0x141287bd0: mov rcx, r10
    rcx = v23314;

    // 0x141287bd7: mov rdx, r10
    rdx = v23314;

    // 0x141287be5: or r13d, esi
    r13 = 0x1e00;

    // 0x141287bf9: mov r10, rax
    r10 = v23301;

    // 0x141287bfc: xor r10, r9
    r10 = v23368;

    // 0x141287c03: mov rcx, r10
    rcx = v23379;

    // 0x141287c0a: mov rsi, r10
    rsi = v23379;

    // 0x141287c17: imul rsi, r9
    rsi = 0xa8041d3314a9fd82;

    // 0x141287c1e: movabs r10, 0x9b8959aa5a2591a7
    r10 = 0x9b8959aa5a2591a7;

    // 0x141287c28: mov rbx, rax
    rbx = v23301;

    // 0x141287c2b: xor rbx, r10
    rbx = v23426;

    // 0x141287c2e: imul rbx, r10
    rbx = 0x17a7ffb8d9249af1;

    // 0x141287c32: mov rcx, rbx
    rcx = v23437;

    // 0x141287c39: mov r9, rbx
    r9 = v23437;

    // 0x141287c4d: xor rdi, rdx
    rdi = 0x0;

    // 0x141287c57: xor r9, rsi
    r9 = 0xacdfd076259b80d9;

    // 0x141287c5a: movabs rdx, 0x4d51c8b1b58dc651
    rdx = 0x4d51c8b1b58dc651;

    // 0x141287c64: xor rax, rdx
    rax = v23493;

    // 0x141287c67: imul rax, rdx
    rax = 0x4dee94f498db65a1;

    // 0x141287c6b: mov rcx, rax
    rcx = v23502;

    // 0x14042be98: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xbe;
    *(uint64_t*)0x7fff001fee38 = 0x14042be9d;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t549;
    *(uint8_t*)0x7fff001fee4e = t550;
    *(uint8_t*)0x7fff001fee4d = t551;
    *(uint8_t*)0x7fff001fee4c = t552;
    *(uint8_t*)0x7fff001fee4b = t553;
    *(uint8_t*)0x7fff001fee4a = t554;
    *(uint8_t*)0x7fff001fee49 = t555;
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
    *(uint8_t*)0x7fff001fee77 = t556;
    *(uint8_t*)0x7fff001fee76 = t557;
    *(uint8_t*)0x7fff001fee75 = t558;
    *(uint8_t*)0x7fff001fee74 = t559;
    *(uint8_t*)0x7fff001fee73 = t560;
    *(uint8_t*)0x7fff001fee72 = t561;
    *(uint8_t*)0x7fff001fee71 = t562;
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
    *(uint8_t*)0x7fff001fee97 = t563;
    *(uint8_t*)0x7fff001fee96 = t564;
    *(uint8_t*)0x7fff001fee95 = t565;
    *(uint8_t*)0x7fff001fee94 = t566;
    *(uint8_t*)0x7fff001fee93 = t567;
    *(uint8_t*)0x7fff001fee92 = t568;
    *(uint8_t*)0x7fff001fee91 = t569;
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
    *(uint8_t*)0x7fff001feecf = t570;
    *(uint8_t*)0x7fff001feece = t571;
    *(uint8_t*)0x7fff001feecd = t572;
    *(uint8_t*)0x7fff001feecc = t573;
    *(uint8_t*)0x7fff001feecb = t574;
    *(uint8_t*)0x7fff001feeca = t575;
    *(uint8_t*)0x7fff001feec9 = t576;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t577;
    *(uint8_t*)0x7fff001fee26 = t578;
    *(uint8_t*)0x7fff001fee25 = t579;
    *(uint8_t*)0x7fff001fee24 = t580;
    *(uint8_t*)0x7fff001fee23 = t581;
    *(uint8_t*)0x7fff001fee22 = t582;
    *(uint8_t*)0x7fff001fee21 = t583;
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
    *(uint8_t*)0x7fff001fef2f = t584;
    *(uint8_t*)0x7fff001fef2e = t585;
    *(uint8_t*)0x7fff001fef2d = t586;
    *(uint8_t*)0x7fff001fef2c = t587;
    *(uint8_t*)0x7fff001fef2b = t588;
    *(uint8_t*)0x7fff001fef2a = t589;
    *(uint8_t*)0x7fff001fef29 = t590;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t591;
    *(uint8_t*)0x7fff001fef3e = t592;
    *(uint8_t*)0x7fff001fef3d = t593;
    *(uint8_t*)0x7fff001fef3c = t594;
    *(uint8_t*)0x7fff001fef3b = t595;
    *(uint8_t*)0x7fff001fef3a = t596;
    *(uint8_t*)0x7fff001fef39 = t597;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t598;
    *(uint8_t*)0x7fff001fef46 = t599;
    *(uint8_t*)0x7fff001fef45 = t600;
    *(uint8_t*)0x7fff001fef44 = t601;
    *(uint8_t*)0x7fff001fef43 = t602;
    *(uint8_t*)0x7fff001fef42 = t603;
    *(uint8_t*)0x7fff001fef41 = t604;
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
    *(uint8_t*)0x7fff001fef67 = t605;
    *(uint8_t*)0x7fff001fef66 = t606;
    *(uint8_t*)0x7fff001fef65 = t607;
    *(uint8_t*)0x7fff001fef64 = t608;
    *(uint8_t*)0x7fff001fef63 = t609;
    *(uint8_t*)0x7fff001fef62 = t610;
    *(uint8_t*)0x7fff001fef61 = t611;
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
    *(uint8_t*)0x7fff001fef97 = t612;
    *(uint8_t*)0x7fff001fef96 = t613;
    *(uint8_t*)0x7fff001fef95 = t614;
    *(uint8_t*)0x7fff001fef94 = t615;
    *(uint8_t*)0x7fff001fef93 = t616;
    *(uint8_t*)0x7fff001fef92 = t617;
    *(uint8_t*)0x7fff001fef91 = t618;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t619;
    *(uint8_t*)0x7fff001fef9e = t620;
    *(uint8_t*)0x7fff001fef9d = t621;
    *(uint8_t*)0x7fff001fef9c = t622;
    *(uint8_t*)0x7fff001fef9b = t623;
    *(uint8_t*)0x7fff001fef9a = t624;
    *(uint8_t*)0x7fff001fef99 = t625;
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
    *(uint8_t*)0x7fff001fefb7 = t626;
    *(uint8_t*)0x7fff001fefb6 = t627;
    *(uint8_t*)0x7fff001fefb5 = t628;
    *(uint8_t*)0x7fff001fefb4 = t629;
    *(uint8_t*)0x7fff001fefb3 = t630;
    *(uint8_t*)0x7fff001fefb2 = t631;
    *(uint8_t*)0x7fff001fefb1 = t632;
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

    // 0x14042bea7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414e6efb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414e6f0c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14222ed54: push rbp
    *(uint8_t*)0x7fff001fee37 = t605;
    *(uint8_t*)0x7fff001fee36 = t606;
    *(uint8_t*)0x7fff001fee35 = t607;
    *(uint8_t*)0x7fff001fee34 = t608;
    *(uint8_t*)0x7fff001fee33 = t609;
    *(uint8_t*)0x7fff001fee32 = t610;
    *(uint8_t*)0x7fff001fee31 = t611;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14222ed88: cmp r11, rax
    *(bytes<0>*)<sym> = 0x404f9fe5efcc8788;

    // 0x14222ed9c: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x14222edc7: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xcb91373982c66544;

    // 0x14222edd1: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2890;

    // 0x14222ee05: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xabe5fbc36a4d9f22;

    // 0x14222ee0d: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t633;
    *(uint8_t*)0x7fff001fed9e = t634;
    *(uint8_t*)0x7fff001fed9d = t635;
    *(uint8_t*)0x7fff001fed9c = t636;
    *(uint8_t*)0x7fff001fed9b = t637;
    *(uint8_t*)0x7fff001fed9a = t638;
    *(uint8_t*)0x7fff001fed99 = t639;
    *(uint64_t*)0x7fff001fed98 = v2961;

    // 0x14222ee17: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2974;

    // 0x14222eed7: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t640;
    *(uint8_t*)0x7fff001fedee = t641;
    *(uint8_t*)0x7fff001feded = t642;
    *(uint8_t*)0x7fff001fedec = t643;
    *(uint8_t*)0x7fff001fedeb = t644;
    *(uint8_t*)0x7fff001fedea = t645;
    *(uint8_t*)0x7fff001fede9 = t646;
    *(uint64_t*)0x7fff001fede8 = v3134;

    // 0x14222ef2d: cmp r9, rcx
    *(bytes<0>*)<sym> = t647;

    // 0x14222ef39: and edi, esi
    *(bytes<0>*)<sym> = t648;

    // 0x14222ef3b: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t649;
    *(uint8_t*)0x7fff001fee06 = t650;
    *(uint8_t*)0x7fff001fee05 = t651;
    *(uint8_t*)0x7fff001fee04 = t652;
    *(uint8_t*)0x7fff001fee03 = t653;
    *(uint8_t*)0x7fff001fee02 = t654;
    *(uint8_t*)0x7fff001fee01 = t655;
    *(uint64_t*)0x7fff001fee00 = v3332;

    // 0x14222ef55: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t656;
    *(uint8_t*)0x7fff001fed3e = t657;
    *(uint8_t*)0x7fff001fed3d = t658;
    *(uint8_t*)0x7fff001fed3c = t659;
    *(uint8_t*)0x7fff001fed3b = t660;
    *(uint8_t*)0x7fff001fed3a = t661;
    *(uint8_t*)0x7fff001fed39 = t662;
    *(uint64_t*)0x7fff001fed38 = v3356;

    // 0x14222ef60: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3375;

    // 0x14222ef6c: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t663;
    *(uint8_t*)0x7fff001fed56 = t664;
    *(uint8_t*)0x7fff001fed55 = t665;
    *(uint8_t*)0x7fff001fed54 = t666;
    *(uint8_t*)0x7fff001fed53 = t667;
    *(uint8_t*)0x7fff001fed52 = t668;
    *(uint8_t*)0x7fff001fed51 = t669;
    *(uint64_t*)0x7fff001fed50 = v3388;

    // 0x14222ef78: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t670;
    *(uint8_t*)0x7fff001fed4e = t671;
    *(uint8_t*)0x7fff001fed4d = t672;
    *(uint8_t*)0x7fff001fed4c = t673;
    *(uint8_t*)0x7fff001fed4b = t674;
    *(uint8_t*)0x7fff001fed4a = t675;
    *(uint8_t*)0x7fff001fed49 = t676;
    *(uint64_t*)0x7fff001fed48 = v3401;

    // 0x14222ef87: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t677;
    *(uint8_t*)0x7fff001fed46 = t678;
    *(uint8_t*)0x7fff001fed45 = t679;
    *(uint8_t*)0x7fff001fed44 = t680;
    *(uint8_t*)0x7fff001fed43 = t681;
    *(uint8_t*)0x7fff001fed42 = t682;
    *(uint8_t*)0x7fff001fed41 = t683;
    *(uint64_t*)0x7fff001fed40 = v3414;

    // 0x14222ef96: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3427;

    // 0x14222ef9a: mov ecx, dword ptr [r12 + 0xf8]
    *(bytes<0>*)<sym> = t684;

    // 0x14222efa2: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t685;
    *(uint8_t*)0x7fff001fed5e = t686;
    *(uint8_t*)0x7fff001fed5d = t687;
    *(uint8_t*)0x7fff001fed5c = t688;
    *(uint8_t*)0x7fff001fed5b = t595;
    *(uint8_t*)0x7fff001fed5a = t596;
    *(uint8_t*)0x7fff001fed59 = t597;
    *(uint64_t*)0x7fff001fed58 = v3441;

    // 0x14222efb1: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t689;
    *(uint8_t*)0x7fff001fedf6 = t690;
    *(uint8_t*)0x7fff001fedf5 = t691;
    *(uint8_t*)0x7fff001fedf4 = t692;
    *(uint8_t*)0x7fff001fedf3 = t693;
    *(uint8_t*)0x7fff001fedf2 = t694;
    *(uint8_t*)0x7fff001fedf1 = t695;
    *(uint64_t*)0x7fff001fedf0 = v3454;

    // 0x14222efbd: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t696;
    *(uint8_t*)0x7fff001fedb6 = t697;
    *(uint8_t*)0x7fff001fedb5 = t698;
    *(uint8_t*)0x7fff001fedb4 = t699;
    *(uint8_t*)0x7fff001fedb3 = t700;
    *(uint8_t*)0x7fff001fedb2 = t701;
    *(uint8_t*)0x7fff001fedb1 = t702;
    *(uint64_t*)0x7fff001fedb0 = v3467;

    // 0x14222efc9: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t703;
    *(uint8_t*)0x7fff001fed66 = t704;
    *(uint8_t*)0x7fff001fed65 = t705;
    *(uint8_t*)0x7fff001fed64 = t706;
    *(uint8_t*)0x7fff001fed63 = t707;
    *(uint8_t*)0x7fff001fed62 = t708;
    *(uint8_t*)0x7fff001fed61 = t709;
    *(uint64_t*)0x7fff001fed60 = v3480;

    // 0x14222effe: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3495;

    // 0x14222f010: add r8d, edx
    *(bytes<0>*)<sym> = t710;

    // 0x14222f016: cmp rsi, rdi
    *(bytes<0>*)<sym> = t711;

    // 0x14222f028: cmp rsi, 0x38
    *(bytes<0>*)<sym> = t712;

    // 0x14222f02c: adc r9d, r8d
    *(bytes<0>*)<sym> = t713;

    // 0x14222f052: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x14222f073: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v2824;

    // 0x14222f0cb: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v3796;

    // 0x14222f0d8: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t714;
    *(uint8_t*)0x7fff001fedae = t715;
    *(uint8_t*)0x7fff001fedad = t716;
    *(uint8_t*)0x7fff001fedac = t717;
    *(uint8_t*)0x7fff001fedab = t718;
    *(uint8_t*)0x7fff001fedaa = t719;
    *(uint8_t*)0x7fff001feda9 = t720;
    *(uint64_t*)0x7fff001feda8 = v3508;

    // 0x14222f0f8: add ecx, edx
    *(bytes<0>*)<sym> = t710;

    // 0x14222f0fc: cmp rax, rdi
    *(bytes<0>*)<sym> = t721;

    // 0x14222f102: cmp r8, rdi
    *(bytes<0>*)<sym> = t722;

    // 0x14222f105: adc edx, ecx
    *(bytes<0>*)<sym> = t723;

    // 0x14222f111: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t724;
    *(uint8_t*)0x7fff001fee0e = t725;
    *(uint8_t*)0x7fff001fee0d = t726;
    *(uint8_t*)0x7fff001fee0c = t727;
    *(uint8_t*)0x7fff001fee0b = t728;
    *(uint8_t*)0x7fff001fee0a = t729;
    *(uint8_t*)0x7fff001fee09 = t730;
    *(uint64_t*)0x7fff001fee08 = v3914;

    // 0x14222f123: mov ecx, esi
    *(bytes<0>*)<sym> = t731;

    // 0x14222f128: lea eax, [rsi + r8]
    *(bytes<0>*)<sym> = t731;

    // 0x14222f12e: lea edi, [rcx + rcx]
    *(bytes<0>*)<sym> = t732;

    // 0x14222f145: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t733;
    *(uint8_t*)0x7fff001fedc6 = t734;
    *(uint8_t*)0x7fff001fedc5 = t735;
    *(uint8_t*)0x7fff001fedc4 = t736;
    *(uint8_t*)0x7fff001fedc3 = t737;
    *(uint8_t*)0x7fff001fedc2 = t738;
    *(uint8_t*)0x7fff001fedc1 = t739;
    *(uint64_t*)0x7fff001fedc0 = v3978;

    // 0x14222f149: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v3936;

    // 0x14222f167: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222f16e: cmp dl, al
    *(bytes<0>*)<sym> = t740;

    // 0x14222f1bb: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v4158;

    // 0x14222f20b: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4250;

    // 0x14222f21c: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v4283;

    // 0x14222f22d: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4300;

    // 0x14222f237: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x14222f28a: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222f290: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x19f3b5e;

    // 0x14222f2eb: cmp qword ptr [rbp - 0x58], r8
    *(bytes<0>*)<sym> = v4250;

    // 0x14222f2f6: cmp r8, r10
    *(bytes<0>*)<sym> = v4601;

    // 0x14222f30d: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222f31a: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222f32e: cmp r11d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x577a1f;

    // 0x14222f3f9: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222f402: cmp rdx, rdi
    *(bytes<0>*)<sym> = v4963;

    // 0x14222f41d: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v5054;

    // 0x14222f421: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v4824;

    // 0x14222f464: mov qword ptr [r9 + rcx], rax
    *(uint64_t*)0x7fff001fed70 = v5139;

    // 0x14222f49e: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t741;
    *(uint8_t*)0x7fff001fedae = t742;
    *(uint8_t*)0x7fff001fedad = t743;
    *(uint8_t*)0x7fff001fedac = t744;
    *(uint8_t*)0x7fff001fedab = t745;
    *(uint8_t*)0x7fff001fedaa = t746;
    *(uint8_t*)0x7fff001feda9 = t747;
    *(uint64_t*)0x7fff001feda8 = v5215;

    // 0x14222f547: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v5402;

    // 0x14222f5a3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8ab16eaad3a803a3;

    // 0x14222f5d8: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v5573;

    // 0x14222f6c2: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v5855;

    // 0x14222f70c: cmp r11, rcx
    *(bytes<0>*)<sym> = t748;

    // 0x14222f71f: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v5962;

    // 0x14222f839: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v6294;

    // 0x14222f886: cmp r12, rcx
    *(bytes<0>*)<sym> = t749;

    // 0x14222f899: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v6409;

    // 0x14222f8ef: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t750;
    *(uint8_t*)0x7fff001fee1e = t751;
    *(uint8_t*)0x7fff001fee1d = t752;
    *(uint8_t*)0x7fff001fee1c = t753;
    *(uint8_t*)0x7fff001fee1b = t754;
    *(uint8_t*)0x7fff001fee1a = t755;
    *(uint8_t*)0x7fff001fee19 = t756;
    *(uint64_t*)0x7fff001fee18 = v6533;

    // 0x14222f932: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v6596;

    // 0x14222f94e: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6631;

    // 0x14222f96a: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v6666;

    // 0x14222fa52: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v6936;

    // 0x14222fa66: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v6956;

    // 0x14222fa8d: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v7002;

    // 0x14222fa9c: mov qword ptr [rcx], rbx
    *(uint8_t*)0x7fff001fee47 = t757;
    *(uint8_t*)0x7fff001fee46 = t758;
    *(uint8_t*)0x7fff001fee45 = t759;
    *(uint8_t*)0x7fff001fee44 = t760;
    *(uint8_t*)0x7fff001fee43 = t761;
    *(uint8_t*)0x7fff001fee42 = t762;
    *(uint8_t*)0x7fff001fee41 = t763;
    *(uint64_t*)0x7fff001fee40 = v7022;

    // 0x14222fa9f: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t764;
    *(uint8_t*)0x7fff001fee4e = t765;
    *(uint8_t*)0x7fff001fee4d = t766;
    *(uint8_t*)0x7fff001fee4c = t767;
    *(uint8_t*)0x7fff001fee4b = t768;
    *(uint8_t*)0x7fff001fee4a = t769;
    *(uint8_t*)0x7fff001fee49 = t770;
    *(uint64_t*)0x7fff001fee48 = v6924;

    // 0x14222fabf: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v7064;

    // 0x14222fad4: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v7097;

    // 0x14222fae2: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v6683;

    // 0x14222faea: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7141;

    // 0x14222fb22: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t771;
    *(uint8_t*)0x7fff001fed8e = t772;
    *(uint8_t*)0x7fff001fed8d = t773;
    *(uint8_t*)0x7fff001fed8c = t774;
    *(uint8_t*)0x7fff001fed8b = t775;
    *(uint8_t*)0x7fff001fed8a = t776;
    *(uint8_t*)0x7fff001fed89 = t777;
    *(uint64_t*)0x7fff001fed88 = v7198;

    // 0x14222fbca: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v7377;

    // 0x14222fbdd: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7406;

    // 0x14222fc23: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t778;
    *(uint8_t*)0x7fff001fee76 = t779;
    *(uint8_t*)0x7fff001fee75 = t780;
    *(uint8_t*)0x7fff001fee74 = t781;
    *(uint8_t*)0x7fff001fee73 = t782;
    *(uint8_t*)0x7fff001fee72 = t783;
    *(uint8_t*)0x7fff001fee71 = t784;
    *(uint64_t*)0x7fff001fee70 = v7484;

    // 0x14222fc6e: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t785;
    *(uint8_t*)0x7fff001fef2e = t786;
    *(uint8_t*)0x7fff001fef2d = t787;
    *(uint8_t*)0x7fff001fef2c = t788;
    *(uint8_t*)0x7fff001fef2b = t789;
    *(uint8_t*)0x7fff001fef2a = t790;
    *(uint8_t*)0x7fff001fef29 = t791;
    *(uint64_t*)0x7fff001fef28 = v7571;

    // 0x14222fc9e: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7630;

    // 0x14222fcb1: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t792;
    *(uint8_t*)0x7fff001fefb6 = t793;
    *(uint8_t*)0x7fff001fefb5 = t794;
    *(uint8_t*)0x7fff001fefb4 = t795;
    *(uint8_t*)0x7fff001fefb3 = t796;
    *(uint8_t*)0x7fff001fefb2 = t797;
    *(uint8_t*)0x7fff001fefb1 = t798;
    *(uint64_t*)0x7fff001fefb0 = v7657;

    // 0x14222fcd3: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t799;
    *(uint8_t*)0x7fff001fefde = t800;
    *(uint8_t*)0x7fff001fefdd = t801;
    *(uint8_t*)0x7fff001fefdc = t802;
    *(uint8_t*)0x7fff001fefdb = t803;
    *(uint8_t*)0x7fff001fefda = t804;
    *(uint8_t*)0x7fff001fefd9 = t805;
    *(uint64_t*)0x7fff001fefd8 = v7702;

    // 0x141284c52: push rbp
    *(uint8_t*)0x7fff001fee37 = t806;
    *(uint8_t*)0x7fff001fee36 = t807;
    *(uint8_t*)0x7fff001fee35 = t808;
    *(uint8_t*)0x7fff001fee34 = t809;
    *(uint8_t*)0x7fff001fee33 = t810;
    *(uint8_t*)0x7fff001fee32 = t811;
    *(uint8_t*)0x7fff001fee31 = t812;
    *(uint64_t*)0x7fff001fee30 = v7795;

    // 0x141284c61: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = t813;
    *(uint8_t*)0x7fff001fec3e = t814;
    *(uint8_t*)0x7fff001fec3d = t815;
    *(uint8_t*)0x7fff001fec3c = t816;
    *(uint8_t*)0x7fff001fec3b = t817;
    *(uint8_t*)0x7fff001fec3a = t818;
    *(uint8_t*)0x7fff001fec39 = t819;
    *(uint64_t*)0x7fff001fec38 = v7822;

    // 0x141284c9a: cmp rcx, rax
    *(bytes<0>*)<sym> = t820;

    // 0x141284ca0: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7867;

    // 0x141284cb3: cmp rcx, rax
    *(bytes<0>*)<sym> = t821;

    // 0x141284cdf: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t822;
    *(uint8_t*)0x7fff001fedd6 = t823;
    *(uint8_t*)0x7fff001fedd5 = t824;
    *(uint8_t*)0x7fff001fedd4 = t825;
    *(uint8_t*)0x7fff001fedd3 = t826;
    *(uint8_t*)0x7fff001fedd2 = t827;
    *(uint8_t*)0x7fff001fedd1 = t828;
    *(uint64_t*)0x7fff001fedd0 = v7927;

    // 0x141284cfa: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t829;
    *(uint8_t*)0x7fff001fedce = t830;
    *(uint8_t*)0x7fff001fedcd = t831;
    *(uint8_t*)0x7fff001fedcc = t832;
    *(uint8_t*)0x7fff001fedcb = t833;
    *(uint8_t*)0x7fff001fedca = t834;
    *(uint8_t*)0x7fff001fedc9 = t835;
    *(uint64_t*)0x7fff001fedc8 = v7962;

    // 0x141284d03: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = t836;
    *(uint8_t*)0x7fff001fec8e = t837;
    *(uint8_t*)0x7fff001fec8d = t838;
    *(uint8_t*)0x7fff001fec8c = t839;
    *(uint8_t*)0x7fff001fec8b = t840;
    *(uint8_t*)0x7fff001fec8a = t841;
    *(uint8_t*)0x7fff001fec89 = t842;
    *(uint64_t*)0x7fff001fec88 = v7981;

    // 0x141284d0f: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v7994;

    // 0x141284d1b: mov qword ptr [rbp - 0x118], rdi
    *(uint64_t*)0x7fff001fed18 = v8007;

    // 0x141284d27: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = t843;
    *(uint8_t*)0x7fff001fec86 = t844;
    *(uint8_t*)0x7fff001fec85 = t845;
    *(uint8_t*)0x7fff001fec84 = t846;
    *(uint8_t*)0x7fff001fec83 = t847;
    *(uint8_t*)0x7fff001fec82 = t848;
    *(uint8_t*)0x7fff001fec81 = t849;
    *(uint64_t*)0x7fff001fec80 = v8020;

    // 0x141284d36: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t850;
    *(uint8_t*)0x7fff001fecbe = t851;
    *(uint8_t*)0x7fff001fecbd = t852;
    *(uint8_t*)0x7fff001fecbc = t853;
    *(uint8_t*)0x7fff001fecbb = t854;
    *(uint8_t*)0x7fff001fecba = t855;
    *(uint8_t*)0x7fff001fecb9 = t856;
    *(uint64_t*)0x7fff001fecb8 = v8033;

    // 0x141284d45: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v8046;

    // 0x141284d54: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = t857;
    *(uint8_t*)0x7fff001fec7e = t858;
    *(uint8_t*)0x7fff001fec7d = t859;
    *(uint8_t*)0x7fff001fec7c = t860;
    *(uint8_t*)0x7fff001fec7b = t861;
    *(uint8_t*)0x7fff001fec7a = t862;
    *(uint8_t*)0x7fff001fec79 = t863;
    *(uint64_t*)0x7fff001fec78 = v8059;

    // 0x141284d63: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v8072;

    // 0x141284d72: mov qword ptr [rbp - 0x270], rdi
    *(uint8_t*)0x7fff001febc7 = t864;
    *(uint8_t*)0x7fff001febc6 = t865;
    *(uint8_t*)0x7fff001febc5 = t866;
    *(uint8_t*)0x7fff001febc4 = t867;
    *(uint8_t*)0x7fff001febc3 = t868;
    *(uint8_t*)0x7fff001febc2 = t869;
    *(uint8_t*)0x7fff001febc1 = t870;
    *(uint64_t*)0x7fff001febc0 = v8085;

    // 0x141284d81: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t871;
    *(uint8_t*)0x7fff001fedc6 = t872;
    *(uint8_t*)0x7fff001fedc5 = t873;
    *(uint8_t*)0x7fff001fedc4 = t874;
    *(uint8_t*)0x7fff001fedc3 = t875;
    *(uint8_t*)0x7fff001fedc2 = t876;
    *(uint8_t*)0x7fff001fedc1 = t877;
    *(uint64_t*)0x7fff001fedc0 = v8098;

    // 0x141284d8d: mov qword ptr [rbp - 0x278], r9
    *(uint8_t*)0x7fff001febbf = t878;
    *(uint8_t*)0x7fff001febbe = t879;
    *(uint8_t*)0x7fff001febbd = t880;
    *(uint8_t*)0x7fff001febbc = t881;
    *(uint8_t*)0x7fff001febbb = t882;
    *(uint8_t*)0x7fff001febba = t883;
    *(uint8_t*)0x7fff001febb9 = t884;
    *(uint64_t*)0x7fff001febb8 = v8111;

    // 0x141284d9c: mov qword ptr [rbp - 0x290], r9
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v8124;

    // 0x141284dab: mov qword ptr [rbp - 0x288], r9
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v8137;

    // 0x141284dba: mov qword ptr [rbp - 0x298], r9
    *(uint8_t*)0x7fff001feb9f = t885;
    *(uint8_t*)0x7fff001feb9e = t886;
    *(uint8_t*)0x7fff001feb9d = t887;
    *(uint8_t*)0x7fff001feb9c = t888;
    *(uint8_t*)0x7fff001feb9b = t889;
    *(uint8_t*)0x7fff001feb9a = t890;
    *(uint8_t*)0x7fff001feb99 = t891;
    *(uint64_t*)0x7fff001feb98 = v8150;

    // 0x141284dc9: mov qword ptr [rbp - 0x2a8], r9
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v8163;

    // 0x141284dd8: mov qword ptr [rbp - 0x2a0], r9
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v8176;

    // 0x141284e06: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v7899;

    // 0x141284e1e: movups xmmword ptr [r9 + rax], xmm0
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint128_t*)0x7fff001fec40 = 0x0;

    // 0x141284e36: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v8217;

    // 0x141284e57: mov ebx, esi
    *(bytes<0>*)<sym> = t892;

    // 0x141284e59: xor ebx, 0x573e
    *(bytes<0>*)<sym> = t893;

    // 0x141284e5f: add ebx, 0xffff9285
    *(bytes<0>*)<sym> = t894;

    // 0x141284e71: cmp rsi, r9
    *(bytes<0>*)<sym> = t895;

    // 0x141284e81: mov word ptr [r9 + rax], bx
    *(uint8_t*)0x7fff001fec41 = t896;
    *(uint16_t*)0x7fff001fec40 = t897;

    // 0x141284e9f: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8414;

    // 0x141284eea: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v8495;

    // 0x141284ef8: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v7835;

    // 0x141284f45: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8392;

    // 0x141284f58: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8656;

    // 0x141284f9f: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285038: mov qword ptr [rbp - 0x280], r12
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x7f;
    *(uint8_t*)0x7fff001febb4 = 0xff;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x1f;
    *(uint8_t*)0x7fff001febb1 = 0xee;
    *(uint64_t*)0x7fff001febb0 = v7492;

    // 0x141285042: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v8785;

    // 0x1412850f5: mov qword ptr [rdx + r9], rcx
    *(uint8_t*)0x7fff001fec47 = t898;
    *(uint8_t*)0x7fff001fec46 = t899;
    *(uint8_t*)0x7fff001fec45 = t900;
    *(uint8_t*)0x7fff001fec44 = t901;
    *(uint8_t*)0x7fff001fec43 = t902;
    *(uint8_t*)0x7fff001fec42 = t903;
    *(uint8_t*)0x7fff001fec41 = t904;
    *(uint64_t*)0x7fff001fec40 = v9153;

    // 0x141285119: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8675;

    // 0x141285159: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = t905;
    *(uint8_t*)0x7fff001febce = t906;
    *(uint8_t*)0x7fff001febcd = t907;
    *(uint8_t*)0x7fff001febcc = t908;
    *(uint8_t*)0x7fff001febcb = t909;
    *(uint8_t*)0x7fff001febca = t910;
    *(uint8_t*)0x7fff001febc9 = t911;
    *(uint64_t*)0x7fff001febc8 = v9265;

    // 0x1412851bc: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9127;

    // 0x141285212: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = t912;
    *(uint8_t*)0x7fff001fec1e = t913;
    *(uint8_t*)0x7fff001fec1d = t914;
    *(uint8_t*)0x7fff001fec1c = t915;
    *(uint8_t*)0x7fff001fec1b = t916;
    *(uint8_t*)0x7fff001fec1a = t917;
    *(uint8_t*)0x7fff001fec19 = t918;
    *(uint64_t*)0x7fff001fec18 = v9475;

    // 0x141285257: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t919;
    *(uint8_t*)0x7fff001fede6 = t920;
    *(uint8_t*)0x7fff001fede5 = t921;
    *(uint8_t*)0x7fff001fede4 = t922;
    *(uint8_t*)0x7fff001fede3 = t923;
    *(uint8_t*)0x7fff001fede2 = t924;
    *(uint8_t*)0x7fff001fede1 = t925;
    *(uint64_t*)0x7fff001fede0 = v9523;

    // 0x141285275: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t926;
    *(uint8_t*)0x7fff001fedae = t927;
    *(uint8_t*)0x7fff001fedad = t928;
    *(uint8_t*)0x7fff001fedac = t929;
    *(uint8_t*)0x7fff001fedab = t930;
    *(uint8_t*)0x7fff001fedaa = t931;
    *(uint8_t*)0x7fff001feda9 = t932;
    *(uint64_t*)0x7fff001feda8 = v9330;

    // 0x1412852a1: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v9615;

    // 0x1412852a9: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t933;
    *(uint8_t*)0x7fff001fed4e = t934;
    *(uint8_t*)0x7fff001fed4d = t935;
    *(uint8_t*)0x7fff001fed4c = t936;
    *(uint8_t*)0x7fff001fed4b = t937;
    *(uint8_t*)0x7fff001fed4a = t938;
    *(uint8_t*)0x7fff001fed49 = t939;
    *(uint64_t*)0x7fff001fed48 = v9630;

    // 0x1412852c3: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t940;
    *(uint8_t*)0x7fff001fed5e = t941;
    *(uint8_t*)0x7fff001fed5d = t942;
    *(uint8_t*)0x7fff001fed5c = t943;
    *(uint8_t*)0x7fff001fed5b = t944;
    *(uint8_t*)0x7fff001fed5a = t945;
    *(uint8_t*)0x7fff001fed59 = t946;
    *(uint64_t*)0x7fff001fed58 = v9661;

    // 0x1412852dd: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t947;
    *(uint8_t*)0x7fff001fed0e = t948;
    *(uint8_t*)0x7fff001fed0d = t949;
    *(uint8_t*)0x7fff001fed0c = t950;
    *(uint8_t*)0x7fff001fed0b = t951;
    *(uint8_t*)0x7fff001fed0a = t952;
    *(uint8_t*)0x7fff001fed09 = t953;
    *(uint64_t*)0x7fff001fed08 = v9691;

    // 0x1412852f2: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t954;
    *(uint8_t*)0x7fff001fed66 = t955;
    *(uint8_t*)0x7fff001fed65 = t956;
    *(uint8_t*)0x7fff001fed64 = t957;
    *(uint8_t*)0x7fff001fed63 = t958;
    *(uint8_t*)0x7fff001fed62 = t959;
    *(uint8_t*)0x7fff001fed61 = t960;
    *(uint64_t*)0x7fff001fed60 = v9714;

    // 0x141285329: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141285335: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285366: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v9923;

    // 0x14128537e: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14128538d: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412853df: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint64_t*)0x7fff001feca8 = v10110;

    // 0x1412853ed: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v10130;

    // 0x1412853ff: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v10165;

    // 0x141285414: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v10196;

    // 0x141285426: mov dword ptr [rbp - 0x140], esi
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x14128542c: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285432: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14128543c: mov dword ptr [rbp - 0x138], eax
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x141285470: mov qword ptr [rbp - 0x248], rdx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v10339;

    // 0x14128549f: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412854a4: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1412854ae: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x141285528: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14128553e: mov qword ptr [rbp - 0x148], r9
    *(uint64_t*)0x7fff001fece8 = v10503;

    // 0x141285567: mov qword ptr [rbp - 0x150], r8
    *(uint64_t*)0x7fff001fece0 = v10588;

    // 0x14128557b: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412855c5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412855cb: mov byte ptr [rbp - 7], al
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x1412855dc: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v10816;

    // 0x1412855f9: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v10856;

    // 0x14128561b: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v10910;

    // 0x141285633: mov qword ptr [rbp - 0x168], rdi
    *(uint64_t*)0x7fff001fecc8 = v10941;

    // 0x141285641: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14128564d: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285675: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v10930;

    // 0x141285695: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v11123;

    // 0x1412856a4: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1412856be: mov dword ptr [rbp - 0x1d8], esi
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x1412856c4: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412856c9: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1412856d3: mov dword ptr [rbp - 0x1d4], eax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x141285705: mov qword ptr [rbp - 0x240], rsi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v11304;

    // 0x141285730: mov byte ptr [rbp - 6], sil
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x141285734: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285739: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141285743: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x141285752: mov qword ptr [rbp - 0x110], r14
    *(uint64_t*)0x7fff001fed20 = v10908;

    // 0x14128578f: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14128579d: mov dword ptr [rbp - 0x190], esi
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca0 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x1412857a3: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412857ae: mov dword ptr [rbp - 0x1dc], eax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint32_t*)0x7fff001fec54 = 0x0;

    // 0x1412857cf: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v11665;

    // 0x1412857fb: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285800: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14128580a: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v11784;

    // 0x14128586d: mov qword ptr [rbp - 0x238], rsi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v11908;

    // 0x141285874: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285879: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141285883: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v11966;

    // 0x1412858dd: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v12088;

    // 0x1412858e4: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412858e9: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1412858f3: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v12146;

    // 0x141285933: cmp r9b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141285942: mov qword ptr [rbp - 0x260], rdx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v12256;

    // 0x141285949: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285954: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v12290;

    // 0x1412859ca: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v12413;

    // 0x1412859d8: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412859de: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x141285a1d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285a52: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285a56: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141285a8d: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v12709;

    // 0x141285a96: cmp r8b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141285aa9: mov dword ptr [rbp - 0x188], edx
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x141285aaf: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285ab6: mov dword ptr [rbp - 0x180], eax
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x141285b04: mov dword ptr [rbp - 0x1c8], r8d
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x141285b0b: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285b11: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141285b1b: mov dword ptr [rbp - 0x1c4], eax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint32_t*)0x7fff001fec6c = 0x0;

    // 0x141285b64: mov dword ptr [rbp - 0x1d0], r8d
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x141285b6b: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285b71: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141285b83: mov dword ptr [rbp - 0x1cc], eax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint32_t*)0x7fff001fec64 = 0x0;

    // 0x141285bb2: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141285bc7: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v13233;

    // 0x141285bce: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285be3: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v13276;

    // 0x141285c0b: mov qword ptr [rbp - 0x210], r8
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v13331;

    // 0x141285c39: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141285c4d: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285c62: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v13473;

    // 0x141285cb3: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v13595;

    // 0x141285cba: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285cc0: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141285cd8: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v13662;

    // 0x141285d2e: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v13784;

    // 0x141285d35: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285d3b: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141285d52: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v13851;

    // 0x141285dc5: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285dcb: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x141285dfa: mov qword ptr [rbp - 0x208], r11
    *(uint8_t*)0x7fff001fec2f = 0xc0;
    *(uint8_t*)0x7fff001fec2e = 0xfb;
    *(uint8_t*)0x7fff001fec2d = 0x7c;
    *(uint8_t*)0x7fff001fec2c = 0x52;
    *(uint8_t*)0x7fff001fec2b = 0x94;
    *(uint8_t*)0x7fff001fec2a = 0xad;
    *(uint8_t*)0x7fff001fec29 = 0x8a;
    *(uint64_t*)0x7fff001fec28 = v13965;

    // 0x141285e0e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285e15: mov byte ptr [rbp - 3], r9b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141285e52: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285e59: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141285e97: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285e9d: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141285eeb: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v14323;

    // 0x141285f40: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v14403;

    // 0x141285f4a: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141285f66: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141286083: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v14795;

    // 0x141286095: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v14810;

    // 0x14128611f: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t961;
    *(uint8_t*)0x7fff001fed4e = t962;
    *(uint8_t*)0x7fff001fed4d = t963;
    *(uint8_t*)0x7fff001fed4c = t964;
    *(uint8_t*)0x7fff001fed4b = t965;
    *(uint8_t*)0x7fff001fed4a = t966;
    *(uint8_t*)0x7fff001fed49 = t967;
    *(uint64_t*)0x7fff001fed48 = v14977;

    // 0x14128616b: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t968;
    *(uint8_t*)0x7fff001fed5e = t969;
    *(uint8_t*)0x7fff001fed5d = t970;
    *(uint8_t*)0x7fff001fed5c = t971;
    *(uint8_t*)0x7fff001fed5b = t972;
    *(uint8_t*)0x7fff001fed5a = t973;
    *(uint8_t*)0x7fff001fed59 = t974;
    *(uint64_t*)0x7fff001fed58 = v15054;

    // 0x141286194: cmp edx, eax
    *(bytes<0>*)<sym> = 0x13;

    // 0x1412861ab: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141286296: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t975;
    *(uint8_t*)0x7fff001fed66 = t976;
    *(uint8_t*)0x7fff001fed65 = t977;
    *(uint8_t*)0x7fff001fed64 = t978;
    *(uint8_t*)0x7fff001fed63 = t979;
    *(uint8_t*)0x7fff001fed62 = t980;
    *(uint8_t*)0x7fff001fed61 = t981;
    *(uint64_t*)0x7fff001fed60 = v15423;

    // 0x1412862f2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4ce77a7ec7e61771;

    // 0x141286324: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v15581;

    // 0x14128633f: mov ebx, r14d
    *(bytes<0>*)<sym> = t982;

    // 0x141286453: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v15916;

    // 0x141286462: and edx, r9d
    *(bytes<0>*)<sym> = t983;

    // 0x141286465: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t984;
    *(uint8_t*)0x7fff001fedf6 = t985;
    *(uint8_t*)0x7fff001fedf5 = t986;
    *(uint8_t*)0x7fff001fedf4 = t987;
    *(uint8_t*)0x7fff001fedf3 = t988;
    *(uint8_t*)0x7fff001fedf2 = t989;
    *(uint8_t*)0x7fff001fedf1 = t990;
    *(uint64_t*)0x7fff001fedf0 = v15936;

    // 0x141286494: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v15996;

    // 0x1412864a7: and eax, r9d
    *(bytes<0>*)<sym> = t991;

    // 0x1412864aa: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t992;
    *(uint8_t*)0x7fff001fedb6 = t993;
    *(uint8_t*)0x7fff001fedb5 = t994;
    *(uint8_t*)0x7fff001fedb4 = t995;
    *(uint8_t*)0x7fff001fedb3 = t996;
    *(uint8_t*)0x7fff001fedb2 = t997;
    *(uint8_t*)0x7fff001fedb1 = t998;
    *(uint64_t*)0x7fff001fedb0 = v16025;

    // 0x1412864da: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = t999;
    *(uint8_t*)0x7fff001fecbe = t1000;
    *(uint8_t*)0x7fff001fecbd = t1001;
    *(uint8_t*)0x7fff001fecbc = t1002;
    *(uint8_t*)0x7fff001fecbb = t1003;
    *(uint8_t*)0x7fff001fecba = t1004;
    *(uint8_t*)0x7fff001fecb9 = t1005;
    *(uint64_t*)0x7fff001fecb8 = v16092;

    // 0x14128655a: mov eax, r11d
    *(bytes<0>*)<sym> = t1006;

    // 0x14128655d: xor eax, 0x7d
    *(bytes<0>*)<sym> = t1007;

    // 0x141286560: add eax, 0xee3ff81b
    *(bytes<0>*)<sym> = t1008;

    // 0x141286597: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0xd7;
    *(uint8_t*)0x7fff001fece6 = 0xe3;
    *(uint8_t*)0x7fff001fece5 = 0x42;
    *(uint8_t*)0x7fff001fece4 = 0xd7;
    *(uint8_t*)0x7fff001fece3 = 0x63;
    *(uint8_t*)0x7fff001fece2 = 0xff;
    *(uint8_t*)0x7fff001fece1 = 0xd6;
    *(uint64_t*)0x7fff001fece0 = v16317;

    // 0x1412865cf: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x4e;
    *(uint8_t*)0x7fff001fecee = 0x16;
    *(uint8_t*)0x7fff001feced = 0x63;
    *(uint8_t*)0x7fff001fecec = 0x96;
    *(uint8_t*)0x7fff001feceb = 0xc8;
    *(uint8_t*)0x7fff001fecea = 0x4;
    *(uint8_t*)0x7fff001fece9 = 0xb1;
    *(uint64_t*)0x7fff001fece8 = v16403;

    // 0x1412865d6: mov eax, r11d
    *(bytes<0>*)<sym> = t1006;

    // 0x1412865e6: movzx eax, al
    *(bytes<0>*)<sym> = t1009;
    *(bytes<0>*)<sym> = t1010;

    // 0x1412865f0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t1011;
    *(uint8_t*)0x7fff001fee16 = t1012;
    *(uint8_t*)0x7fff001fee15 = t1013;
    *(uint8_t*)0x7fff001fee14 = t1014;
    *(uint8_t*)0x7fff001fee13 = t1015;
    *(uint8_t*)0x7fff001fee12 = t1016;
    *(uint8_t*)0x7fff001fee11 = t1017;
    *(uint64_t*)0x7fff001fee10 = v16442;

    // 0x14128663c: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v16546;

    // 0x141286643: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t1018;
    *(uint8_t*)0x7fff001fed0e = t1019;
    *(uint8_t*)0x7fff001fed0d = t1020;
    *(uint8_t*)0x7fff001fed0c = t1021;
    *(uint8_t*)0x7fff001fed0b = t1022;
    *(uint8_t*)0x7fff001fed0a = t1023;
    *(uint8_t*)0x7fff001fed09 = t1024;
    *(uint64_t*)0x7fff001fed08 = v16565;

    // 0x14128664a: mov ecx, r9d
    *(bytes<0>*)<sym> = t1025;

    // 0x14128667f: mov ecx, r9d
    *(bytes<0>*)<sym> = t1025;

    // 0x1412866bd: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t1026;
    *(uint8_t*)0x7fff001fee06 = t1027;
    *(uint8_t*)0x7fff001fee05 = t1028;
    *(uint8_t*)0x7fff001fee04 = t1029;
    *(uint8_t*)0x7fff001fee03 = t996;
    *(uint8_t*)0x7fff001fee02 = t997;
    *(uint8_t*)0x7fff001fee01 = t998;
    *(uint64_t*)0x7fff001fee00 = v16732;

    // 0x1412866f9: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t1030;
    *(uint8_t*)0x7fff001fec8e = t1031;
    *(uint8_t*)0x7fff001fec8d = t1032;
    *(uint8_t*)0x7fff001fec8c = t1033;
    *(uint8_t*)0x7fff001fec8b = t1034;
    *(uint8_t*)0x7fff001fec8a = t1035;
    *(uint8_t*)0x7fff001fec89 = t1036;
    *(uint64_t*)0x7fff001fec88 = v16812;

    // 0x14128683e: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v17080;

    // 0x141286ad6: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0xff;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v18013;

    // 0x141286b7c: or edx, r9d
    *(bytes<0>*)<sym> = t1025;

    // 0x141286b7f: and edx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t1037;

    // 0x141286b82: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t1038;
    *(uint8_t*)0x7fff001fed8e = t1039;
    *(uint8_t*)0x7fff001fed8d = t1040;
    *(uint8_t*)0x7fff001fed8c = t1041;
    *(uint8_t*)0x7fff001fed8b = t1042;
    *(uint8_t*)0x7fff001fed8a = t1043;
    *(uint8_t*)0x7fff001fed89 = t1044;
    *(uint64_t*)0x7fff001fed88 = v18216;

    // 0x141286b94: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t1045;
    *(uint8_t*)0x7fff001fed1e = t1046;
    *(uint8_t*)0x7fff001fed1d = t1047;
    *(uint8_t*)0x7fff001fed1c = t1048;
    *(uint8_t*)0x7fff001fed1b = t1049;
    *(uint8_t*)0x7fff001fed1a = t1050;
    *(uint8_t*)0x7fff001fed19 = t1051;
    *(uint64_t*)0x7fff001fed18 = v18242;

    // 0x141286b9e: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t1052;
    *(uint8_t*)0x7fff001fed2e = t1053;
    *(uint8_t*)0x7fff001fed2d = t1054;
    *(uint8_t*)0x7fff001fed2c = t1055;
    *(uint8_t*)0x7fff001fed2b = t1056;
    *(uint8_t*)0x7fff001fed2a = t1057;
    *(uint8_t*)0x7fff001fed29 = t1058;
    *(uint64_t*)0x7fff001fed28 = v18261;

    // 0x141286bb3: mov eax, r9d
    *(bytes<0>*)<sym> = t1025;

    // 0x141286bbb: movzx eax, al
    *(bytes<0>*)<sym> = t1059;
    *(bytes<0>*)<sym> = t1060;

    // 0x141286bc6: movzx edx, al
    *(bytes<0>*)<sym> = t1061;
    *(bytes<0>*)<sym> = t1062;

    // 0x141286bd2: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t1063;
    *(uint8_t*)0x7fff001fed16 = t1064;
    *(uint8_t*)0x7fff001fed15 = t1065;
    *(uint8_t*)0x7fff001fed14 = t1066;
    *(uint8_t*)0x7fff001fed13 = t1067;
    *(uint8_t*)0x7fff001fed12 = t1068;
    *(uint8_t*)0x7fff001fed11 = t1069;
    *(uint64_t*)0x7fff001fed10 = v18335;

    // 0x141286be3: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t1070;
    *(uint8_t*)0x7fff001fec86 = t1071;
    *(uint8_t*)0x7fff001fec85 = t1072;
    *(uint8_t*)0x7fff001fec84 = t1073;
    *(uint8_t*)0x7fff001fec83 = t1074;
    *(uint8_t*)0x7fff001fec82 = t1075;
    *(uint8_t*)0x7fff001fec81 = t1076;
    *(uint64_t*)0x7fff001fec80 = v18359;

    // 0x141286bea: and esi, 1
    *(bytes<0>*)<sym> = t1077;

    // 0x141286bed: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t1078;
    *(uint8_t*)0x7fff001fee26 = t1079;
    *(uint8_t*)0x7fff001fee25 = t1080;
    *(uint8_t*)0x7fff001fee24 = t1081;
    *(uint8_t*)0x7fff001fee23 = t1082;
    *(uint8_t*)0x7fff001fee22 = t1083;
    *(uint8_t*)0x7fff001fee21 = t1084;
    *(uint64_t*)0x7fff001fee20 = v18379;

    // 0x141286bf9: mov r8d, edi
    *(bytes<0>*)<sym> = t1085;

    // 0x141286bfc: and r8d, ecx
    *(bytes<0>*)<sym> = t1086;

    // 0x141286c06: mov eax, esi
    *(bytes<0>*)<sym> = t1087;

    // 0x141286c0e: or eax, r14d
    *(bytes<0>*)<sym> = t1088;

    // 0x141286c11: lea r11d, [r15 - 1]
    *(bytes<0>*)<sym> = t1089;

    // 0x141286c15: and r11d, ecx
    *(bytes<0>*)<sym> = t1090;

    // 0x141286c1a: cmp r11d, ecx
    *(bytes<0>*)<sym> = t1091;

    // 0x141286c22: cmp r8d, r11d
    *(bytes<0>*)<sym> = t1092;

    // 0x141286c28: add esi, ebx
    *(bytes<0>*)<sym> = t1093;

    // 0x141286c2a: lea r11d, [rsi + r14]
    *(bytes<0>*)<sym> = t1094;

    // 0x141286c37: and r14d, ecx
    *(bytes<0>*)<sym> = t1095;

    // 0x141286c3a: sub r11d, eax
    *(bytes<0>*)<sym> = t1096;

    // 0x141286c3d: sub r11d, edx
    *(bytes<0>*)<sym> = t1097;

    // 0x141286c40: and ecx, r11d
    *(bytes<0>*)<sym> = t1098;

    // 0x141286c47: mov r8d, edi
    *(bytes<0>*)<sym> = t1085;

    // 0x141286c4a: and r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t1099;

    // 0x141286c57: cmp r14d, r9d
    *(bytes<0>*)<sym> = t1100;

    // 0x141286c61: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = t1101;

    // 0x141286c6b: and r11d, ebx
    *(bytes<0>*)<sym> = t1102;

    // 0x141286c6e: or r11d, r15d
    *(bytes<0>*)<sym> = t1103;

    // 0x141286c73: cmp ecx, r14d
    *(bytes<0>*)<sym> = t1104;

    // 0x141286c7a: add eax, edx
    *(bytes<0>*)<sym> = t1105;

    // 0x141286c7c: neg eax
    *(bytes<0>*)<sym> = t1106;

    // 0x141286c80: test eax, 0x7e00001
    *(bytes<0>*)<sym> = t1107;

    // 0x141286c88: and ecx, edx
    *(bytes<0>*)<sym> = t1108;

    // 0x141286c8a: or ecx, esi
    *(bytes<0>*)<sym> = t1109;

    // 0x141286c8c: sub r11d, ecx
    *(bytes<0>*)<sym> = t1110;

    // 0x141286caf: mov esi, ecx
    *(bytes<0>*)<sym> = t1111;

    // 0x141286cb1: or esi, edx
    *(bytes<0>*)<sym> = t1112;

    // 0x141286cb3: sub ecx, esi
    *(bytes<0>*)<sym> = t1113;

    // 0x141286cb5: add ecx, edx
    *(bytes<0>*)<sym> = t1114;

    // 0x141286cfd: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t1115;
    *(uint8_t*)0x7fff001fec7e = t1116;
    *(uint8_t*)0x7fff001fec7d = t1117;
    *(uint8_t*)0x7fff001fec7c = t1118;
    *(uint8_t*)0x7fff001fec7b = t1119;
    *(uint8_t*)0x7fff001fec7a = t1120;
    *(uint8_t*)0x7fff001fec79 = t1121;
    *(uint64_t*)0x7fff001fec78 = v18839;

    // 0x141286d5d: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t1122;
    *(uint8_t*)0x7fff001fed46 = t1123;
    *(uint8_t*)0x7fff001fed45 = t1124;
    *(uint8_t*)0x7fff001fed44 = t1125;
    *(uint8_t*)0x7fff001fed43 = t1126;
    *(uint8_t*)0x7fff001fed42 = t1127;
    *(uint8_t*)0x7fff001fed41 = t1128;
    *(uint64_t*)0x7fff001fed40 = v18897;

    // 0x141286d6a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v18924;

    // 0x141286d98: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v19004;

    // 0x141286ea7: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t1129;
    *(uint8_t*)0x7fff001fed3e = t1130;
    *(uint8_t*)0x7fff001fed3d = t1131;
    *(uint8_t*)0x7fff001fed3c = t1132;
    *(uint8_t*)0x7fff001fed3b = t1133;
    *(uint8_t*)0x7fff001fed3a = t1134;
    *(uint8_t*)0x7fff001fed39 = t1135;
    *(uint64_t*)0x7fff001fed38 = v19317;

    // 0x141286ebc: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t1136;
    *(uint8_t*)0x7fff001feda6 = t1137;
    *(uint8_t*)0x7fff001feda5 = t1138;
    *(uint8_t*)0x7fff001feda4 = t1139;
    *(uint8_t*)0x7fff001feda3 = t1140;
    *(uint8_t*)0x7fff001feda2 = t1141;
    *(uint8_t*)0x7fff001feda1 = t1142;
    *(uint64_t*)0x7fff001feda0 = v19356;

    // 0x141287025: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v19784;

    // 0x141287145: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v20141;

    // 0x141287349: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v20775;

    // 0x141287452: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v21096;

    // 0x141287556: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v21402;

    // 0x1412875ad: mov qword ptr [rcx + r9], r10
    *(uint8_t*)0x7fff001fec47 = t1143;
    *(uint8_t*)0x7fff001fec46 = t1144;
    *(uint8_t*)0x7fff001fec45 = t1145;
    *(uint8_t*)0x7fff001fec44 = t1146;
    *(uint8_t*)0x7fff001fec43 = t1147;
    *(uint8_t*)0x7fff001fec42 = t1148;
    *(uint8_t*)0x7fff001fec41 = t1149;
    *(uint64_t*)0x7fff001fec40 = v21480;

    // 0x1412875c3: mov byte ptr [r10 + r9], cl
    *(uint8_t*)0x13 = 0x0;

    // 0x141287694: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v21743;

    // 0x141287797: mov dword ptr [rbp - 0x130], eax
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x1;

    // 0x14128799f: mov dword ptr [rbp - 0x1a0], esi
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x1;

    // 0x141287aa2: mov dword ptr [rbp - 0x48], esi
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x141287ba6: mov dword ptr [rbp - 0x44], r13d
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint32_t*)0x7fff001fedec = 0x1;
```
