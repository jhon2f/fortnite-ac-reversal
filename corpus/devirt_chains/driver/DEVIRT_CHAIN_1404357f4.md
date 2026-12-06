# Devirtualized pseudocode — chain driver_1404357f4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404357f4` |
| seed | `0xd7bcdfb21732b307` |
| insns_emulated | `4000` |
| expected_insns | `2518` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1408d08e0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3463 |
| raw mem_writes | 4070 |
| stmts after lifting | 7505 |
| constant-only writes before fold | 4095 |
| constant-only writes after fold  | 4095 |
| byte-stores coalesced | 389 |
| stmts killed by DCE | 3271 |
| CSE duplicate RHS avoided | 150 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4b2
   rdx = 0x73725598
   r12 = 0x0
   r13 = 0xfffff
   rsp = 0x7fff001feb80
   rip = 0x1408d08e3
```

## CSE common sub-expressions

```
    t1 = (v2822 & v2820)
    t2 = (0x8 + v2818)
    t3 = (v2831 & v2820)
    t4 = (v2840 >> 0x24)
    t5 = zext<?>(v2881)
    t6 = zext<?>(v2884)
    t7 = (v2885 << 0x24)
    t8 = (v2895 | v2833)
    t9 = (v2953 - v2902)
   t10 = (v3112 + v3149)
   t11 = (v2842 - v3187)
   t12 = (v3187 - v3049)
   t13 = -(v3939)
   t14 = (v3941 & v3779)
   t15 = -(v3937)
   t16 = zext<?>(v3981)
   t17 = zext<?>(v3990)
   t18 = (v3958 & v3779)
   t19 = zext<?>(v4014)
   t20 = (v4015 << 0x24)
   t21 = (v4023 | v3999)
   t22 = (v4039 ^ v4037)
   t23 = (v4041 * v4037)
   t24 = (v4052 >> 0x3c)
   t25 = (v4061 >> 0x6)
   t26 = zext<?>(v4074)
   t27 = (v4067 >> (zext<64>(extract<7:0>(v4054)) & 0x3f))
   t28 = (v4077 ^ v4048)
   t29 = (v4084 * v4037)
   t30 = (v4097 ^ v4095)
   t31 = (v4099 * v4095)
   t32 = (v4110 >> 0x3c)
   t33 = (v4119 >> 0x6)
   t34 = zext<?>(v4130)
   t35 = (v4123 >> (zext<64>(extract<7:0>(v4112)) & 0x3f))
   t36 = (v4133 ^ v4106)
   t37 = (v4140 * v4095)
   t38 = (v4147 ^ v4091)
   t39 = concat(0x0, ((v4182 == 1) ? 0x1 : 0x0))
   t40 = concat(0x0, ((v4182 == 0) ? 0x1 : 0x0))
   t41 = (v4210 ^ v4208)
   t42 = (v4223 * v4208)
   t43 = (v4234 >> 0x3c)
   t44 = (v4243 >> 0x6)
   t45 = zext<?>(v4254)
   t46 = (v4247 >> (zext<64>(extract<7:0>(v4236)) & 0x3f))
   t47 = (v4257 ^ v4230)
   t48 = (v4264 * v4208)
   t49 = (v4275 | v4195)
   t50 = (v4271 ^ v4158)
   t51 = concat(0x0, ((v4324 == 1) ? 0x1 : 0x0))
   t52 = concat(0x0, ((v4324 == 0) ? 0x1 : 0x0))
   t53 = (v4352 ^ v4350)
   t54 = (v4354 * v4350)
   t55 = (v4365 >> 0x3c)
   t56 = (v4374 >> 0x6)
   t57 = zext<?>(v4385)
   t58 = (v4378 >> (zext<64>(extract<7:0>(v4367)) & 0x3f))
   t59 = (v4388 ^ v4361)
   t60 = (v4395 * v4350)
   t61 = (v4402 ^ v4158)
   t62 = concat(0x0, ((v4428 == 1) ? 0x1 : 0x0))
   t63 = concat(0x0, ((v4428 == 0) ? 0x1 : 0x0))
   t64 = (v4454 | v4441)
   t65 = (v4456 | v4277)
   t66 = (v3902 + v4470)
   t67 = (v4472 * v4463)
   t68 = (v4478 - v4480)
   t69 = (v3902 + v4482)
   t70 = (v4490 - v4474)
   t71 = (v4525 + v4480)
   t72 = (v4527 + v3874)
   t73 = (v4474 + v4535)
   t74 = (v4566 * v4463)
   t75 = (v3811 + v4574)
   t76 = (v4578 - v4574)
   t77 = (v4602 + v4594)
   t78 = (v4623 - v4480)
   t79 = (v4625 + v4616)
   t80 = (v4633 - v3874)
   t81 = (v4649 + v4641)
   t82 = (v4659 + v4535)
   t83 = (v4695 - v4688)
   t84 = (v4699 + v4707)
   t85 = (v4730 - v4688)
   t86 = (v4732 + v4707)
   t87 = (v4759 + v4480)
   t88 = (v4761 + v4688)
   t89 = (v4463 * v4717)
   t90 = (v4792 - v4788)
   t91 = (v4788 + v4769)
   t92 = (v4943 - v4934)
   t93 = (v4947 + v4955)
   t94 = (v5259 - v4934)
   t95 = (v5261 + v4955)
   t96 = (v5290 + v3049)
   t97 = (v5292 + v4934)
   t98 = (v5328 | v4335)
   t99 = (v5330 | v5337)
  t100 = (v5339 | v5321)
  t101 = (v5346 * v4957)
  t102 = (v5357 - v5353)
  t103 = (v5353 + v5300)
  t104 = (v4945 + v5392)
  t105 = (v5392 + v4482)
  t106 = (v5383 + v3049)
  t107 = (v5834 | v4193)
  t108 = (v5841 | v4335)
  t109 = (v5848 | v5337)
  t110 = (v5869 * v5862)
  t111 = (v5818 - v5871)
  t112 = (v5826 + v5871)
  t113 = (v5894 + v5904)
  t114 = (v5927 + 0x10)
  t115 = (v5929 & v5937)
  t116 = zext<?>(v5956)
  t117 = (v5957 << 0x24)
  t118 = (v5965 | v5939)
  t119 = (v5990 - v5972)
  t120 = (v5992 * v5862)
  t121 = (v6004 - v5972)
  t122 = (v6006 - v6000)
  t123 = concat(extract<63:8>(v5904), 0x1)
  t124 = (v7081 + v6000)
  t125 = (v7467 * v5862)
  t126 = (v7481 - v7475)
  t127 = (v8212 * v8214)
  t128 = (v8220 - v8216)
  t129 = (v8216 + v5300)
  t130 = (v8352 * v4709)
  t131 = (v8358 - v8354)
  t132 = (v8354 + v4769)
  t133 = (v8452 ^ v8448)
  t134 = (v8454 * v8448)
  t135 = (v8465 >> 0x3c)
  t136 = (v8474 >> 0x6)
  t137 = zext<?>(v8485)
  t138 = (v8478 >> (zext<64>(extract<7:0>(v8467)) & 0x3f))
  t139 = (v8504 ^ v8502)
  t140 = (v8508 * v8502)
  t141 = (v8519 >> 0x3c)
  t142 = (v8528 >> 0x6)
  t143 = zext<?>(v8539)
  t144 = (v8532 >> (zext<64>(extract<7:0>(v8521)) & 0x3f))
  t145 = (v8488 ^ v8461)
  t146 = (v8549 * v8448)
  t147 = (v8542 ^ v8515)
  t148 = (v8560 * v8502)
  t149 = (v8567 ^ v8556)
  t150 = (v8580 ^ v8578)
  t151 = (v8582 * v8578)
  t152 = (v8593 >> 0x3c)
  t153 = (v8602 >> 0x6)
  t154 = zext<?>(v8613)
  t155 = (v8606 >> (zext<64>(extract<7:0>(v8595)) & 0x3f))
  t156 = (v8623 ^ v8571)
  t157 = (v8616 ^ v8589)
  t158 = (v8632 * v8578)
  t159 = (v8639 ^ v8556)
  t160 = (v8650 ^ v8643)
  t161 = (v8652 | v8625)
  t162 = (v8668 ^ v8666)
  t163 = (v8670 * v8666)
  t164 = (v8681 >> 0x3c)
  t165 = (v8690 >> 0x6)
  t166 = zext<?>(v8701)
  t167 = (v8694 >> (zext<64>(extract<7:0>(v8683)) & 0x3f))
  t168 = (v8704 ^ v8677)
  t169 = (v8711 * v8666)
  t170 = (v8718 ^ v8556)
  t171 = (v8729 ^ v8722)
  t172 = (v8731 | v8659)
  t173 = concat(0x0, ((v8764 == 0) ? 0x1 : 0x0))
  t174 = zext<?>(v8768)
  t175 = concat(extract<63:8>(v8769), (((v4182 == 1) ? 0x1 : 0x0) & v4332))
  t176 = (v8793 ^ v8791)
  t177 = (v8795 * v8791)
  t178 = (v8806 >> 0x3c)
  t179 = (v8815 >> 0x6)
  t180 = zext<?>(v8828)
  t181 = (v8821 >> (zext<64>(extract<7:0>(v8808)) & 0x3f))
  t182 = zext<?>(v8839)
  t183 = (v8831 ^ v8817)
  t184 = (v8860 * v8791)
  t185 = (v8867 ^ v4158)
  t186 = (v8871 + v8915)
  t187 = (v9015 + v8967)
  t188 = (v9123 + v9071)
  t189 = zext<?>(v9224)
  t190 = zext<?>(v9553)
  t191 = zext<?>(v9563)
  t192 = (v9721 + v9693)
  t193 = (v9735 + v9727)
  t194 = (v9721 + v9843)
  t195 = (v9900 + v9881)
  t196 = (v9944 ^ v9940)
  t197 = (v9946 * v9940)
  t198 = (v9957 >> 0x3c)
  t199 = (v9985 >> 0x20)
  t200 = zext<?>(v9996)
  t201 = (v9989 >> (zext<64>(extract<7:0>(v9959)) & 0x3f))
  t202 = (v10018 ^ v10016)
  t203 = (v10020 * v10016)
  t204 = (v10031 >> 0x3c)
  t205 = (v10040 >> 0x20)
  t206 = zext<?>(v10051)
  t207 = (v10044 >> (zext<64>(extract<7:0>(v10033)) & 0x3f))
  t208 = (v9999 ^ v9953)
  t209 = (v10061 * v10068)
  t210 = (v10054 ^ v10027)
  t211 = (v10074 * v10016)
  t212 = (v10070 ^ v10081)
  t213 = (v9942 ^ v10092)
  t214 = (v10096 * v10092)
  t215 = (v10107 >> 0x3c)
  t216 = (v10116 >> 0x20)
  t217 = zext<?>(v10127)
  t218 = (v10120 >> (zext<64>(extract<7:0>(v10109)) & 0x3f))
  t219 = (v10137 ^ v10085)
  t220 = (v10130 ^ v10103)
  t221 = (v10146 * v10092)
  t222 = (v10153 ^ v10081)
  t223 = (v10164 ^ v10157)
  t224 = (v10166 | v10139)
  t225 = concat(extract<63:8>(v10201), ((v10206 == 1) ? 0x1 : 0x0))
  t226 = (v10212 ^ v10210)
  t227 = (v10214 * v10210)
  t228 = (v10225 >> 0x3c)
  t229 = (v10234 >> 0x20)
  t230 = zext<?>(v10245)
  t231 = (v10238 >> (zext<64>(extract<7:0>(v10227)) & 0x3f))
  t232 = concat(extract<63:8>(v10201), (((v10206 == 1) ? 0x1 : 0x0) & 0x1))
  t233 = (v10248 ^ v10221)
  t234 = (v10262 * v10210)
  t235 = (v10269 ^ v10081)
  t236 = concat(0x0, ((v10288 == 1) ? 0x1 : 0x0))
  t237 = zext<?>(v10295)
  t238 = zext<?>(v10298)
  t239 = (v10094 ^ v10308)
  t240 = (v10310 * v10308)
  t241 = (v10321 >> 0x3c)
  t242 = (v10330 >> 0x20)
  t243 = zext<?>(v10341)
  t244 = (v10334 >> (zext<64>(extract<7:0>(v10323)) & 0x3f))
  t245 = (v10344 ^ v10317)
  t246 = (v10351 * v10308)
  t247 = (v10358 ^ v10081)
  t248 = (v10398 - v10197)
  t249 = (v10414 + v10406)
  t250 = (v10416 * v10306)
  t251 = (v10466 + v10474)
  t252 = (v10513 + v10537)
  t253 = (v10629 - v10649)
  t254 = (v10637 + v10649)
  t255 = (v10669 + v10661)
  t256 = (v10653 * v10306)
  t257 = (v10671 + v10690)
  t258 = -(v10721)
  t259 = -(v10737)
  t260 = (v10306 | v10647)
  t261 = (v10864 | v10871)
  t262 = (v10873 | v10880)
  t263 = (v10882 | v10889)
  t264 = (v10898 | v9298)
  t265 = (v10905 | v10855)
  t266 = (v10946 | v10871)
  t267 = (v10948 | v10880)
  t268 = (v10955 | v10889)
  t269 = (v10962 | v10939)
  t270 = (v10969 & v10919)
  t271 = (v10976 | v10815)
  t272 = (v11003 * v11001)
  t273 = (v11009 + v11005)
  t274 = (v11011 * v10537)
  t275 = (v11036 - v11038)
  t276 = (v11058 - v11038)
  t277 = (v11054 * v11038)
  t278 = (v15363 - v15361)
  t279 = (v15384 * v15365)
  t280 = (v15391 + v15361)
  t281 = (v15428 + v8871)
  t282 = (v15444 + v15436)
  t283 = (v15470 + v15468)
  t284 = (v15522 + v10362)
  t285 = (v15564 + v15562)
  t286 = (v15566 * v15382)
  t287 = (v15610 + v15618)
  t288 = (v15693 + v15486)
  t289 = (v15695 + v15667)
  t290 = (v15713 + v15711)
  t291 = (v15822 * v15382)
  t292 = (v15858 + v15830)
  t293 = (v15874 + v15866)
  t294 = (v15876 + v10478)
  t295 = (v16068 * v16066)
  t296 = (v16074 >> 0x20)
  t297 = (v16083 >> 0x3c)
  t298 = (v16092 >> (zext<64>(extract<7:0>(v16085)) & 0x3f))
  t299 = (v16974 - v16906)
  t300 = (v16984 - v16912)
  t301 = (v16996 + v16988)
  t302 = (v16912 + v16906)
  t303 = (v17023 + v17019)
  t304 = zext<?>(v17145)
  t305 = (v17179 - v17161)
  t306 = (v17189 + v17181)
  t307 = (v17161 + v16906)
  t308 = (v17214 + v17210)
  t309 = (v17245 - v17238)
  t310 = (v17255 + v17247)
  t311 = (v17238 + v16906)
  t312 = (v17269 + v17265)
  t313 = zext<?>(v17449)
  t314 = zext<?>(v17943)
  t315 = zext<?>(v18291)
  t316 = zext<?>(v18299)
  t317 = zext<?>(v18322)
  t318 = zext<?>(v18331)
  t319 = zext<?>(v18369)
  t320 = zext<?>(v18377)
  t321 = zext<?>(v18387)
  t322 = zext<?>(v18397)
  t323 = zext<?>(v18409)
  t324 = zext<?>(v18417)
  t325 = zext<?>(v18436)
  t326 = zext<?>(v18457)
  t327 = zext<?>(v18472)
  t328 = zext<?>(v18482)
  t329 = concat(0x0, (((~(v18500) & ~(v18504)) == 1) ? 0x1 : 0x0))
  t330 = zext<?>(v18519)
  t331 = concat(0x0, (((~(v18537) & ~(v18541)) == 1) ? 0x1 : 0x0))
  t332 = zext<?>(v18552)
  t333 = zext<?>(v18570)
  t334 = zext<?>(v18578)
  t335 = zext<?>(v18581)
  t336 = zext<?>(v18600)
  t337 = zext<?>(v18608)
  t338 = zext<?>(v18617)
  t339 = zext<?>(v18626)
  t340 = zext<?>(v18635)
  t341 = zext<?>(v18659)
  t342 = concat(0x0, (((~(v18687) & ~(v18691)) == 1) ? 0x1 : 0x0))
  t343 = zext<?>(v18695)
  t344 = zext<?>(v18711)
  t345 = concat(extract<63:16>(v18553), (extract<15:0>(v18552) + zext<?>(v18705)))
  t346 = zext<?>(v18729)
  t347 = zext<?>(v18738)
  t348 = zext<?>(v18875)
  t349 = zext<?>(v19028)
  t350 = zext<?>(v19036)
  t351 = zext<?>(v19045)
  t352 = zext<?>(v19069)
  t353 = zext<?>(v19123)
  t354 = zext<?>(v19133)
  t355 = zext<?>(v19141)
  t356 = zext<?>(v19150)
  t357 = zext<?>(v19159)
  t358 = zext<?>(v19168)
  t359 = zext<?>(v19188)
  t360 = zext<?>(v19195)
  t361 = zext<?>(v19203)
  t362 = zext<?>(v19226)
  t363 = concat(extract<63:16>(v19227), (extract<15:0>(v19226) + zext<?>(v19247)))
  t364 = concat(extract<63:16>(v19227), ((extract<15:0>(v19226) + zext<?>(v19247)) - zext<?>(v19263)))
  t365 = zext<?>(v19434)
  t366 = zext<?>(v19467)
  t367 = zext<?>(v19477)
  t368 = zext<?>(v19488)
  t369 = zext<?>(v19496)
  t370 = zext<?>(v19499)
  t371 = zext<?>(v19502)
  t372 = zext<?>(v19514)
  t373 = concat(extract<63:16>(v19503), (extract<15:0>(v19502) + zext<?>(v19535)))
  t374 = zext<?>(v19561)
  t375 = zext<?>(v19568)
  t376 = concat(extract<63:16>(v19478), ((extract<15:0>(v19477) + ((extract<15:0>(v19226) + zext<?>(v19247)) - zext<?>(v19263))) + zext<?>(v19551)))
  t377 = zext<?>(v19579)
  t378 = zext<?>(v19588)
  t379 = zext<?>(v19784)
  t380 = zext<?>(v19792)
  t381 = zext<?>(v19801)
  t382 = zext<?>(v19806)
  t383 = zext<?>(v19857)
  t384 = zext<?>(v19874)
  t385 = zext<?>(v19888)
  t386 = zext<?>(v19896)
  t387 = zext<?>(v19905)
  t388 = zext<?>(v19914)
  t389 = zext<?>(v19923)
  t390 = zext<?>(v19926)
  t391 = zext<?>(v19935)
  t392 = zext<?>(v19943)
  t393 = zext<?>(v19964)
  t394 = zext<?>(v19981)
  t395 = zext<?>(v20000)
  t396 = zext<?>(v20017)
  t397 = zext<?>(v20032)
  t398 = concat(extract<63:16>(v20033), (extract<15:0>(v20032) + zext<?>(v20042)))
  t399 = concat(extract<63:16>(v20064), ((extract<15:0>(v19981) + extract<15:0>(v19964)) + zext<?>(v20058)))
  t400 = zext<?>(v20074)
  t401 = zext<?>(v20085)
  t402 = zext<?>(v20093)
  t403 = concat(0x0, (((~(v20121) & ~(v20125)) == 1) ? 0x1 : 0x0))
  t404 = zext<?>(v20141)
  t405 = zext<?>(v20144)
  t406 = concat(extract<63:16>(v20075), (extract<15:0>(v20074) + zext<?>(v20131)))
  t407 = zext<?>(v20155)
  t408 = zext<?>(v20164)
  t409 = (v20349 >> 0x2)
  t410 = zext<?>(v20377)
  t411 = zext<?>(v20384)
  t412 = zext<?>(v20392)
  t413 = zext<?>(v20401)
  t414 = zext<?>(v20408)
  t415 = zext<?>(v20419)
  t416 = zext<?>(v20442)
  t417 = zext<?>(v20463)
  t418 = zext<?>(v20480)
  t419 = zext<?>(v20495)
  t420 = zext<?>(v20503)
  t421 = zext<?>(v20506)
  t422 = zext<?>(v20544)
  t423 = zext<?>(v20561)
  t424 = zext<?>(v20569)
  t425 = zext<?>(v20583)
  t426 = zext<?>(v20591)
  t427 = zext<?>(v20602)
  t428 = zext<?>(v20610)
  t429 = zext<?>(v20619)
  t430 = zext<?>(v20627)
  t431 = concat(extract<63:16>(v20507), (extract<15:0>(v20506) + zext<?>(v20638)))
  t432 = zext<?>(v20652)
  t433 = zext<?>(v20655)
  t434 = concat(extract<63:16>(v20507), ((extract<15:0>(v20506) + zext<?>(v20638)) - zext<?>(v20666)))
  t435 = zext<?>(v20680)
  t436 = zext<?>(v20683)
  t437 = zext<?>(v20691)
  t438 = concat(0x0, (((~(v20719) & ~(v20723)) == 1) ? 0x1 : 0x0))
  t439 = zext<?>(v20735)
  t440 = concat(extract<63:16>(v20507), (((extract<15:0>(v20506) + zext<?>(v20638)) - zext<?>(v20666)) + zext<?>(v20729)))
  t441 = zext<?>(v20746)
  t442 = zext<?>(v20755)
  t443 = zext<?>(v21423)
  t444 = zext<?>(v21431)
  t445 = zext<?>(v21440)
  t446 = zext<?>(v21456)
  t447 = zext<?>(v21467)
  t448 = zext<?>(v21474)
  t449 = zext<?>(v21485)
  t450 = zext<?>(v21494)
  t451 = zext<?>(v21505)
  t452 = zext<?>(v21508)
  t453 = zext<?>(v21517)
  t454 = zext<?>(v21528)
  t455 = zext<?>(v21533)
  t456 = zext<?>(v21555)
  t457 = zext<?>(v21563)
  t458 = zext<?>(v21579)
  t459 = zext<?>(v21590)
  t460 = zext<?>(v21598)
  t461 = zext<?>(v21607)
  t462 = zext<?>(v21616)
  t463 = zext<?>(v21632)
  t464 = zext<?>(v21654)
  t465 = zext<?>(v21664)
  t466 = zext<?>(v21673)
  t467 = zext<?>(v21682)
  t468 = zext<?>(v21691)
  t469 = zext<?>(v21707)
  t470 = zext<?>(v21729)
  t471 = zext<?>(v21739)
  t472 = zext<?>(v21748)
  t473 = zext<?>(v21757)
  t474 = zext<?>(v21766)
  t475 = zext<?>(v21775)
  t476 = zext<?>(v21784)
  t477 = zext<?>(v21793)
  t478 = zext<?>(v21796)
  t479 = zext<?>(v21812)
  t480 = zext<?>(v21834)
  t481 = zext<?>(v21842)
  t482 = zext<?>(v21858)
  t483 = zext<?>(v21878)
  t484 = zext<?>(v21888)
  t485 = zext<?>(v21896)
  t486 = zext<?>(v21906)
  t487 = zext<?>(v21914)
  t488 = zext<?>(v21917)
  t489 = concat(extract<63:8>(v21918), (extract<7:0>((v21879 + v21897)) + extract<7:0>((v21907 + v21889))))
  t490 = zext<?>(v21930)
  t491 = concat(extract<63:8>(v21931), (0x2 * extract<7:0>(v21930)))
  t492 = concat(extract<63:8>(v21915), (extract<7:0>((v21907 + v21889)) - (0x2 * extract<7:0>(v21930))))
  t493 = concat(extract<63:8>(v21915), ((extract<7:0>((v21907 + v21889)) - (0x2 * extract<7:0>(v21930))) & extract<7:0>(v21896)))
  t494 = concat(extract<63:8>(v21915), (0x2 * ((extract<7:0>((v21907 + v21889)) - (0x2 * extract<7:0>(v21930))) & extract<7:0>(v21896))))
  t495 = concat(extract<63:8>(v21915), ((0x2 * ((extract<7:0>((v21907 + v21889)) - (0x2 * extract<7:0>(v21930))) & extract<7:0>(v21896))) + (0x2 * extract<7:0>(v21930))))
  t496 = concat(extract<63:8>(v21897), (extract<7:0>(v21896) + extract<7:0>(v21906)))
  t497 = concat(extract<63:8>(v21889), (extract<7:0>(v21888) - ((0x2 * ((extract<7:0>((v21907 + v21889)) - (0x2 * extract<7:0>(v21930))) & extract<7:0>(v21896))) + (0x2 * extract<7:0>(v21930)))))
  t498 = concat(extract<63:8>(v21897), ((extract<7:0>(v21896) + extract<7:0>(v21906)) + (extract<7:0>(v21888) - ((0x2 * ((extract<7:0>((v21907 + v21889)) - (0x2 * extract<7:0>(v21930))) & extract<7:0>(v21896))) + (0x2 * extract<7:0>(v21930))))))
  t499 = concat(extract<63:8>(v21897), (((extract<7:0>(v21896) + extract<7:0>(v21906)) + (extract<7:0>(v21888) - ((0x2 * ((extract<7:0>((v21907 + v21889)) - (0x2 * extract<7:0>(v21930))) & extract<7:0>(v21896))) + (0x2 * extract<7:0>(v21930))))) & extract<7:0>(v21878)))
  t500 = zext<?>(v22012)
  t501 = zext<?>(v22022)
  t502 = zext<?>(v22030)
  t503 = concat(extract<63:8>(v22031), (extract<7:0>((v22013 + v22023)) + (extract<7:0>((v21879 + v21897)) + extract<7:0>((v21907 + v21889)))))
  t504 = concat(extract<63:8>(v21897), (0x2 * (((extract<7:0>(v21896) + extract<7:0>(v21906)) + (extract<7:0>(v21888) - ((0x2 * ((extract<7:0>((v21907 + v21889)) - (0x2 * extract<7:0>(v21930))) & extract<7:0>(v21896))) + (0x2 * extract<7:0>(v21930))))) & extract<7:0>(v21878))))
  t505 = concat(extract<63:8>(v21918), ((extract<7:0>((v21879 + v21897)) + extract<7:0>((v21907 + v21889))) - ((0x2 * ((extract<7:0>((v21907 + v21889)) - (0x2 * extract<7:0>(v21930))) & extract<7:0>(v21896))) + (0x2 * extract<7:0>(v21930)))))
  t506 = zext<?>(v22067)
  t507 = concat(0x1bff, (0x3 + (extract<7:0>((v22013 + v22023)) + (extract<7:0>((v21879 + v21897)) + extract<7:0>((v21907 + v21889))))))
  t508 = concat(extract<63:8>(v22031), ((extract<7:0>((v22013 + v22023)) + (extract<7:0>((v21879 + v21897)) + extract<7:0>((v21907 + v21889)))) - ((0x2 * ((extract<7:0>((v21907 + v21889)) - (0x2 * extract<7:0>(v21930))) & extract<7:0>(v21896))) + (0x2 * extract<7:0>(v21930)))))
  t509 = zext<?>(v22162)
  t510 = zext<?>(v22188)
  t511 = concat(extract<63:8>(v22189), (extract<7:0>(v22188) - ((0x2 * ((extract<7:0>((v21907 + v21889)) - (0x2 * extract<7:0>(v21930))) & extract<7:0>(v21896))) + (0x2 * extract<7:0>(v21930)))))
  t512 = concat(0x1bff, ((0x3 + (extract<7:0>((v22013 + v22023)) + (extract<7:0>((v21879 + v21897)) + extract<7:0>((v21907 + v21889))))) + (extract<7:0>(v22188) - ((0x2 * ((extract<7:0>((v21907 + v21889)) - (0x2 * extract<7:0>(v21930))) & extract<7:0>(v21896))) + (0x2 * extract<7:0>(v21930))))))
  t513 = zext<?>(v22283)
  t514 = zext<?>(v22338)
  t515 = zext<?>(v22348)
  t516 = zext<?>(v22369)
  t517 = zext<?>(v22377)
  t518 = zext<?>(v22398)
  t519 = zext<?>(v22408)
  t520 = zext<?>(v22418)
  t521 = zext<?>(v22435)
  t522 = zext<?>(v22480)
  t523 = zext<?>(v22503)
  t524 = zext<?>(v22520)
  t525 = concat(extract<63:8>(v22521), (extract<7:0>((0x8 + v22301)) & 0x1f))
  t526 = concat(extract<63:8>(v22504), ((v22551 == 0) ? 0x1 : 0x0))
  t527 = concat(extract<63:8>(v22504), (((v22551 == 0) ? 0x1 : 0x0) - zext<?>(v22557)))
  t528 = concat(extract<63:8>(v22504), ((((v22551 == 0) ? 0x1 : 0x0) - zext<?>(v22557)) << 0x5))
  t529 = concat(extract<63:8>(v22504), (((((v22551 == 0) ? 0x1 : 0x0) - zext<?>(v22557)) << 0x5) | (extract<7:0>((0x8 + v22301)) & 0x1f)))
  t530 = zext<?>(v22595)
  t531 = zext<?>(v22603)
  t532 = zext<?>(v22614)
  t533 = zext<?>(v22619)
  t534 = zext<?>(v22641)
  t535 = zext<?>(v22652)
  t536 = zext<?>(v22661)
  t537 = zext<?>(v22678)
  t538 = zext<?>(v22687)
  t539 = zext<?>(v22696)
  t540 = concat(0x0, (((~(v22738) & ~(v22742)) == 1) ? 0x1 : 0x0))
  t541 = concat(0x0, (((~(v22755) & ~(v22759)) == 1) ? 0x1 : 0x0))
  t542 = zext<?>(v22765)
  t543 = concat(0x0, (((~(v22779) & ~(v22783)) == 1) ? 0x1 : 0x0))
  t544 = zext<?>(v22789)
  t545 = concat(0x0, (((~(v22808) & ~(v22812)) == 1) ? 0x1 : 0x0))
  t546 = concat(0x0, (((~(v22836) & ~(v22840)) == 1) ? 0x1 : 0x0))
  t547 = zext<?>(v22844)
  t548 = zext<?>(v22847)
  t549 = zext<?>(v22856)
  t550 = zext<?>(v22864)
  t551 = zext<?>(v22873)
  t552 = zext<?>(v22876)
  t553 = zext<?>(v22887)
  t554 = zext<?>(v22896)
  t555 = zext<?>(v22905)
  t556 = zext<?>(v22908)
  t557 = concat(0x0, (((~(v22927) & ~(v22931)) == 1) ? 0x1 : 0x0))
  t558 = concat(0x0, (((~(v22951) & ~(v22955)) == 1) ? 0x1 : 0x0))
  t559 = zext<?>(v22961)
  t560 = zext<?>(v22970)
  t561 = zext<?>(v22985)
  t562 = zext<?>(v22994)
  t563 = zext<?>(v23003)
  t564 = zext<?>(v23028)
  t565 = zext<?>(v23037)
  t566 = zext<?>(v23048)
  t567 = zext<?>(v23051)
  t568 = zext<?>(v23075)
  t569 = concat(0x0, (((~(v23080) & ~(v23084)) == 1) ? 0x1 : 0x0))
  t570 = concat(0x0, (((~(v23106) & ~(v23110)) == 1) ? 0x1 : 0x0))
  t571 = zext<?>(v23121)
  t572 = zext<?>(v23131)
  t573 = zext<?>(v23140)
  t574 = zext<?>(v23149)
  t575 = zext<?>(v23158)
  t576 = zext<?>(v23167)
  t577 = zext<?>(v23178)
  t578 = zext<?>(v23187)
  t579 = zext<?>(v23196)
  t580 = zext<?>(v23214)
  t581 = zext<?>(v23223)
  t582 = zext<?>(v23232)
  t583 = zext<?>(v23235)
  t584 = concat(0x0, (((~(v23261) & ~(v23265)) == 1) ? 0x1 : 0x0))
  t585 = zext<?>(v23276)
  t586 = zext<?>(v23295)
  t587 = zext<?>(v23304)
  t588 = zext<?>(v23313)
  t589 = zext<?>(v23316)
  t590 = zext<?>(v23319)
  t591 = zext<?>(v23328)
  t592 = zext<?>(v23331)
  t593 = zext<?>(v23340)
  t594 = zext<?>(v23349)
  t595 = zext<?>(v23360)
  t596 = zext<?>(v23371)
  t597 = zext<?>(v23376)
  t598 = zext<?>(v23385)
  t599 = zext<?>(v23394)
  t600 = zext<?>(v23397)
  t601 = zext<?>(v23406)
  t602 = zext<?>(v23417)
  t603 = zext<?>(v23426)
  t604 = zext<?>(v23429)
  t605 = zext<?>(v23438)
  t606 = zext<?>(v23449)
  t607 = zext<?>(v23452)
  t608 = zext<?>(v23460)
  t609 = zext<?>(v23469)
  t610 = zext<?>(v23478)
  t611 = zext<?>(v23487)
  t612 = zext<?>(v23496)
  t613 = zext<?>(v23505)
  t614 = zext<?>(v23516)
  t615 = zext<?>(v23525)
  t616 = zext<?>(v23536)
  t617 = zext<?>(v23545)
  t618 = zext<?>(v23548)
  t619 = zext<?>(v23559)
  t620 = zext<?>(v23568)
  t621 = zext<?>(v23571)
  t622 = zext<?>(v23580)
  t623 = zext<?>(v23591)
  t624 = zext<?>(v23600)
  t625 = concat(extract<63:16>(v23592), (extract<15:0>(v23591) + zext<?>(v23607)))
  t626 = zext<?>(v23623)
  t627 = zext<?>(v23632)
  t628 = zext<?>(v23641)
  t629 = zext<?>(v23650)
  t630 = zext<?>(v23659)
  t631 = zext<?>(v23668)
  t632 = zext<?>(v23677)
  t633 = zext<?>(v23686)
  t634 = zext<?>(v23695)
  t635 = zext<?>(v23704)
  t636 = zext<?>(v23713)
  t637 = zext<?>(v23716)
  t638 = zext<?>(v23725)
  t639 = zext<?>(v23736)
  t640 = zext<?>(v23744)
  t641 = zext<?>(v23753)
  t642 = zext<?>(v23756)
  t643 = zext<?>(v23768)
  t644 = concat(extract<63:16>(v23717), (extract<15:0>(v23716) - (extract<15:0>(v23452) + zext<?>(v23778))))
  t645 = zext<?>(v23794)
  t646 = zext<?>(v23803)
  t647 = zext<?>(v23815)
  t648 = zext<?>(v23827)
  t649 = concat(extract<63:16>(v23816), (extract<15:0>(v23815) + zext<?>(v23839)))
  t650 = concat(extract<63:16>(v23863), (extract<15:0>(v23794) + zext<?>(v23857)))
  t651 = zext<?>(v23873)
  t652 = zext<?>(v23882)
  t653 = zext<?>(v23890)
  t654 = zext<?>(v23893)
  t655 = concat(extract<63:8>(v23883), (((((v22551 == 0) ? 0x1 : 0x0) - zext<?>(v22557)) << 0x5) | (extract<7:0>((0x8 + v22301)) & 0x1f)))
  t656 = zext<?>(v23904)
  t657 = zext<?>(v23914)
  t658 = zext<?>(v23917)
  t659 = zext<?>(v23925)
  t660 = zext<?>(v23936)
  t661 = zext<?>(v23947)
  t662 = zext<?>(v23955)
  t663 = zext<?>(v23964)
  t664 = zext<?>(v23973)
  t665 = zext<?>(v23976)
  t666 = zext<?>(v23987)
  t667 = zext<?>(v23997)
  t668 = zext<?>(v24005)
  t669 = zext<?>(v24012)
  t670 = zext<?>(v24022)
  t671 = zext<?>(v24037)
  t672 = zext<?>(v24044)
  t673 = zext<?>(v24052)
  t674 = zext<?>(v24057)
  t675 = zext<?>(v24068)
  t676 = zext<?>(v24081)
  t677 = zext<?>(v24089)
  t678 = zext<?>(v24099)
  t679 = zext<?>(v24108)
  t680 = zext<?>(v24116)
  t681 = zext<?>(v24135)
  t682 = zext<?>(v24145)
  t683 = zext<?>(v24162)
  t684 = zext<?>(v24178)
  t685 = zext<?>(v24195)
  t686 = zext<?>(v24203)
  t687 = zext<?>(v24218)
  t688 = concat(0x0, (((~(v24235) & ~(v24239)) == 1) ? 0x1 : 0x0))
  t689 = zext<?>(v24245)
  t690 = zext<?>(v24253)
  t691 = zext<?>(v24262)
  t692 = zext<?>(v24270)
  t693 = zext<?>(v24278)
  t694 = concat(extract<63:16>(v24279), (extract<15:0>(v24278) + zext<?>(v24289)))
  t695 = zext<?>(v24305)
  t696 = concat(extract<63:16>(v24279), ((extract<15:0>(v24278) + zext<?>(v24289)) - zext<?>(v24315)))
  t697 = zext<?>(v24329)
  t698 = zext<?>(v24334)
  t699 = concat(extract<63:16>(v24335), (extract<15:0>(v24334) + zext<?>(v24346)))
  t700 = concat(extract<63:16>(v24279), (((extract<15:0>(v24278) + zext<?>(v24289)) - zext<?>(v24315)) + zext<?>(v24362)))
  t701 = zext<?>(v24376)
  t702 = zext<?>(v24385)
  t703 = zext<?>(v24390)
  t704 = zext<?>(v24395)
  t705 = zext<?>(v24404)
  t706 = zext<?>(v24413)
  t707 = zext<?>(v24422)
  t708 = zext<?>(v24435)
  t709 = zext<?>(v24443)
  t710 = zext<?>(v24451)
  t711 = zext<?>(v24459)
  t712 = zext<?>(v24464)
  t713 = zext<?>(v24479)
  t714 = zext<?>(v24488)
  t715 = zext<?>(v24497)
  t716 = concat(extract<63:16>(v24498), (extract<15:0>(v24497) + zext<?>(v24510)))
  t717 = zext<?>(v24526)
  t718 = zext<?>(v24531)
  t719 = zext<?>(v24539)
  t720 = zext<?>(v24548)
  t721 = zext<?>(v24556)
  t722 = zext<?>(v24566)
  t723 = zext<?>(v24575)
  t724 = zext<?>(v24584)
  t725 = zext<?>(v24595)
  t726 = zext<?>(v24606)
  t727 = zext<?>(v24614)
  t728 = zext<?>(v24624)
  t729 = zext<?>(v24632)
  t730 = zext<?>(v24642)
  t731 = zext<?>(v24650)
  t732 = zext<?>(v24661)
  t733 = zext<?>(v24671)
  t734 = zext<?>(v24682)
  t735 = zext<?>(v24691)
  t736 = zext<?>(v24701)
  t737 = zext<?>(v24713)
  t738 = zext<?>(v24721)
  t739 = zext<?>(v24724)
  t740 = zext<?>(v24733)
  t741 = zext<?>(v24743)
  t742 = extract<63:56>(v2048)
  t743 = extract<55:48>(v2048)
  t744 = extract<47:40>(v2048)
  t745 = extract<39:32>(v2048)
  t746 = extract<31:24>(v2048)
  t747 = extract<23:16>(v2048)
  t748 = extract<15:8>(v2048)
  t749 = extract<63:56>(v2050)
  t750 = extract<55:48>(v2050)
  t751 = extract<47:40>(v2050)
  t752 = extract<39:32>(v2050)
  t753 = extract<31:24>(v2050)
  t754 = extract<23:16>(v2050)
  t755 = extract<15:8>(v2050)
  t756 = extract<63:56>(v2054)
  t757 = extract<55:48>(v2054)
  t758 = extract<47:40>(v2054)
  t759 = extract<39:32>(v2054)
  t760 = extract<31:24>(v2054)
  t761 = extract<23:16>(v2054)
  t762 = extract<15:8>(v2054)
  t763 = extract<63:56>(v2058)
  t764 = extract<55:48>(v2058)
  t765 = extract<47:40>(v2058)
  t766 = extract<39:32>(v2058)
  t767 = extract<31:24>(v2058)
  t768 = extract<23:16>(v2058)
  t769 = extract<15:8>(v2058)
  t770 = extract<63:56>(v2056)
  t771 = extract<55:48>(v2056)
  t772 = extract<47:40>(v2056)
  t773 = extract<39:32>(v2056)
  t774 = extract<31:24>(v2056)
  t775 = extract<23:16>(v2056)
  t776 = extract<15:8>(v2056)
  t777 = extract<63:56>(v2051)
  t778 = extract<55:48>(v2051)
  t779 = extract<47:40>(v2051)
  t780 = extract<39:32>(v2051)
  t781 = extract<31:24>(v2051)
  t782 = extract<23:16>(v2051)
  t783 = extract<15:8>(v2051)
  t784 = extract<63:56>(v2053)
  t785 = extract<55:48>(v2053)
  t786 = extract<47:40>(v2053)
  t787 = extract<39:32>(v2053)
  t788 = extract<31:24>(v2053)
  t789 = extract<23:16>(v2053)
  t790 = extract<15:8>(v2053)
  t791 = extract<63:56>(v2055)
  t792 = extract<55:48>(v2055)
  t793 = extract<47:40>(v2055)
  t794 = extract<39:32>(v2055)
  t795 = extract<31:24>(v2055)
  t796 = extract<23:16>(v2055)
  t797 = extract<15:8>(v2055)
  t798 = extract<63:56>(v2057)
  t799 = extract<55:48>(v2057)
  t800 = extract<47:40>(v2057)
  t801 = extract<39:32>(v2057)
  t802 = extract<31:24>(v2057)
  t803 = extract<23:16>(v2057)
  t804 = extract<15:8>(v2057)
  t805 = extract<63:56>(v2403)
  t806 = extract<55:48>(v2403)
  t807 = extract<47:40>(v2403)
  t808 = extract<39:32>(v2403)
  t809 = extract<31:24>(v2403)
  t810 = extract<23:16>(v2403)
  t811 = extract<15:8>(v2403)
  t812 = extract<63:56>(v2059)
  t813 = extract<55:48>(v2059)
  t814 = extract<47:40>(v2059)
  t815 = extract<39:32>(v2059)
  t816 = extract<31:24>(v2059)
  t817 = extract<23:16>(v2059)
  t818 = extract<15:8>(v2059)
  t819 = extract<63:56>(v2049)
  t820 = extract<55:48>(v2049)
  t821 = extract<47:40>(v2049)
  t822 = extract<39:32>(v2049)
  t823 = extract<31:24>(v2049)
  t824 = extract<23:16>(v2049)
  t825 = extract<15:8>(v2049)
  t826 = extract<63:56>(v2805)
  t827 = extract<55:48>(v2805)
  t828 = extract<47:40>(v2805)
  t829 = extract<39:32>(v2805)
  t830 = extract<31:24>(v2805)
  t831 = extract<23:16>(v2805)
  t832 = extract<15:8>(v2805)
  t833 = extract<63:56>(v2818)
  t834 = extract<55:48>(v2818)
  t835 = extract<47:40>(v2818)
  t836 = extract<39:32>(v2818)
  t837 = extract<31:24>(v2818)
  t838 = extract<23:16>(v2818)
  t839 = extract<15:8>(v2818)
  t840 = extract<63:56>(v2855)
  t841 = extract<55:48>(v2855)
  t842 = extract<47:40>(v2855)
  t843 = extract<39:32>(v2855)
  t844 = extract<31:24>(v2855)
  t845 = extract<23:16>(v2855)
  t846 = extract<15:8>(v2855)
  t847 = (v2833 - v2824)
  t848 = extract<31:0>(v2855)
  t849 = (v2881 + zext<?>(v2875))
  t850 = extract<63:56>(v2984)
  t851 = extract<55:48>(v2984)
  t852 = extract<47:40>(v2984)
  t853 = extract<39:32>(v2984)
  t854 = extract<31:24>(v2984)
  t855 = extract<23:16>(v2984)
  t856 = extract<15:8>(v2984)
  t857 = extract<63:56>(v3010)
  t858 = extract<55:48>(v3010)
  t859 = extract<47:40>(v3010)
  t860 = extract<39:32>(v3010)
  t861 = extract<31:24>(v3010)
  t862 = extract<23:16>(v3010)
  t863 = extract<15:8>(v3010)
  t864 = extract<63:56>(v3049)
  t865 = extract<55:48>(v3049)
  t866 = extract<47:40>(v3049)
  t867 = extract<39:32>(v3049)
  t868 = extract<31:24>(v3049)
  t869 = extract<23:16>(v3049)
  t870 = extract<15:8>(v3049)
  t871 = extract<63:56>(v3075)
  t872 = extract<55:48>(v3075)
  t873 = extract<47:40>(v3075)
  t874 = extract<39:32>(v3075)
  t875 = extract<31:24>(v3075)
  t876 = extract<23:16>(v3075)
  t877 = extract<15:8>(v3075)
  t878 = extract<63:56>(v3088)
  t879 = extract<55:48>(v3088)
  t880 = extract<47:40>(v3088)
  t881 = extract<39:32>(v3088)
  t882 = extract<31:24>(v3088)
  t883 = extract<23:16>(v3088)
  t884 = extract<15:8>(v3088)
  t885 = extract<63:56>(v3168)
  t886 = extract<55:48>(v3168)
  t887 = extract<47:40>(v3168)
  t888 = extract<39:32>(v3168)
  t889 = extract<31:24>(v3168)
  t890 = extract<23:16>(v3168)
  t891 = extract<15:8>(v3168)
  t892 = extract<63:56>(v3881)
  t893 = extract<55:48>(v3881)
  t894 = extract<47:40>(v3881)
  t895 = extract<39:32>(v3881)
  t896 = extract<31:24>(v3881)
  t897 = extract<23:16>(v3881)
  t898 = extract<15:8>(v3881)
  t899 = (v3949 - 0x1)
  t900 = (0xffffffff + zext<?>(v3975))
  t901 = (v3981 - extract<31:0>(v2855))
  t902 = (v3990 + zext<?>(v4008))
  t903 = extract<31:0>(v4054)
  t904 = extract<31:0>(v4112)
  t905 = (v4151 - v4160)
  t906 = extract<31:0>(v4184)
  t907 = extract<63:56>(v4030)
  t908 = extract<55:48>(v4030)
  t909 = extract<47:40>(v4030)
  t910 = extract<39:32>(v4030)
  t911 = extract<31:24>(v4030)
  t912 = extract<23:16>(v4030)
  t913 = extract<15:8>(v4030)
  t914 = extract<31:0>(v4236)
  t915 = extract<63:56>(v4158)
  t916 = extract<55:48>(v4158)
  t917 = extract<47:40>(v4158)
  t918 = extract<39:32>(v4158)
  t919 = extract<31:24>(v4158)
  t920 = extract<23:16>(v4158)
  t921 = extract<15:8>(v4158)
  t922 = (v4284 - v4302)
  t923 = extract<31:0>(v4326)
  t924 = extract<31:0>(v4367)
  t925 = (v4406 - v4413)
  t926 = extract<31:0>(v4430)
  t927 = extract<63:56>(v4482)
  t928 = extract<55:48>(v4482)
  t929 = extract<47:40>(v4482)
  t930 = extract<39:32>(v4482)
  t931 = extract<31:24>(v4482)
  t932 = extract<23:16>(v4482)
  t933 = extract<15:8>(v4482)
  t934 = extract<63:56>(v4663)
  t935 = extract<55:48>(v4663)
  t936 = extract<47:40>(v4663)
  t937 = extract<39:32>(v4663)
  t938 = extract<31:24>(v4663)
  t939 = extract<23:16>(v4663)
  t940 = extract<15:8>(v4663)
  t941 = extract<63:56>(v4709)
  t942 = extract<55:48>(v4709)
  t943 = extract<47:40>(v4709)
  t944 = extract<39:32>(v4709)
  t945 = extract<31:24>(v4709)
  t946 = extract<23:16>(v4709)
  t947 = extract<15:8>(v4709)
  t948 = extract<63:56>(v4740)
  t949 = extract<55:48>(v4740)
  t950 = extract<47:40>(v4740)
  t951 = extract<39:32>(v4740)
  t952 = extract<31:24>(v4740)
  t953 = extract<23:16>(v4740)
  t954 = extract<15:8>(v4740)
  t955 = extract<63:56>(v4769)
  t956 = extract<55:48>(v4769)
  t957 = extract<47:40>(v4769)
  t958 = extract<39:32>(v4769)
  t959 = extract<31:24>(v4769)
  t960 = extract<23:16>(v4769)
  t961 = extract<15:8>(v4769)
  t962 = extract<63:56>(v4957)
  t963 = extract<55:48>(v4957)
  t964 = extract<47:40>(v4957)
  t965 = extract<39:32>(v4957)
  t966 = extract<31:24>(v4957)
  t967 = extract<23:16>(v4957)
  t968 = extract<15:8>(v4957)
  t969 = extract<63:56>(v5269)
  t970 = extract<55:48>(v5269)
  t971 = extract<47:40>(v5269)
  t972 = extract<39:32>(v5269)
  t973 = extract<31:24>(v5269)
  t974 = extract<23:16>(v5269)
  t975 = extract<15:8>(v5269)
  t976 = extract<63:56>(v5300)
  t977 = extract<55:48>(v5300)
  t978 = extract<47:40>(v5300)
  t979 = extract<39:32>(v5300)
  t980 = extract<31:24>(v5300)
  t981 = extract<23:16>(v5300)
  t982 = extract<15:8>(v5300)
  t983 = extract<63:56>(v5400)
  t984 = extract<55:48>(v5400)
  t985 = extract<47:40>(v5400)
  t986 = extract<39:32>(v5400)
  t987 = extract<31:24>(v5400)
  t988 = extract<23:16>(v5400)
  t989 = extract<15:8>(v5400)
  t990 = extract<63:56>(v5862)
  t991 = extract<55:48>(v5862)
  t992 = extract<47:40>(v5862)
  t993 = extract<39:32>(v5862)
  t994 = extract<31:24>(v5862)
  t995 = extract<23:16>(v5862)
  t996 = extract<15:8>(v5862)
  t997 = extract<63:56>(v5908)
  t998 = extract<55:48>(v5908)
  t999 = extract<47:40>(v5908)
  t1000 = extract<39:32>(v5908)
  t1001 = extract<31:24>(v5908)
  t1002 = extract<23:16>(v5908)
  t1003 = extract<15:8>(v5908)
  t1004 = (v5939 - 0x10)
  t1005 = (extract<31:0>(v5954) + zext<?>(v5948))
  t1006 = extract<63:56>(v5972)
  t1007 = extract<55:48>(v5972)
  t1008 = extract<47:40>(v5972)
  t1009 = extract<39:32>(v5972)
  t1010 = extract<31:24>(v5972)
  t1011 = extract<23:16>(v5972)
  t1012 = extract<15:8>(v5972)
  t1013 = extract<63:56>(v6022)
  t1014 = extract<55:48>(v6022)
  t1015 = extract<47:40>(v6022)
  t1016 = extract<39:32>(v6022)
  t1017 = extract<31:24>(v6022)
  t1018 = extract<23:16>(v6022)
  t1019 = extract<15:8>(v6022)
  t1020 = extract<63:56>(v7499)
  t1021 = extract<55:48>(v7499)
  t1022 = extract<47:40>(v7499)
  t1023 = extract<39:32>(v7499)
  t1024 = extract<31:24>(v7499)
  t1025 = extract<23:16>(v7499)
  t1026 = extract<15:8>(v7499)
  t1027 = extract<63:56>(v7615)
  t1028 = extract<55:48>(v7615)
  t1029 = extract<47:40>(v7615)
  t1030 = extract<39:32>(v7615)
  t1031 = extract<31:24>(v7615)
  t1032 = extract<23:16>(v7615)
  t1033 = extract<15:8>(v7615)
  t1034 = extract<63:56>(v8368)
  t1035 = extract<55:48>(v8368)
  t1036 = extract<47:40>(v8368)
  t1037 = extract<39:32>(v8368)
  t1038 = extract<31:24>(v8368)
  t1039 = extract<23:16>(v8368)
  t1040 = extract<15:8>(v8368)
  t1041 = extract<31:0>(v8467)
  t1042 = extract<31:0>(v8521)
  t1043 = extract<31:0>(v8595)
  t1044 = extract<31:0>(v8683)
  t1045 = extract<31:0>(v8808)
  t1046 = (((v4182 == 1) ? 0x1 : 0x0) & v4332)
  t1047 = zext<?>(v8838)
  t1048 = extract<63:56>(v8871)
  t1049 = extract<55:48>(v8871)
  t1050 = extract<47:40>(v8871)
  t1051 = extract<39:32>(v8871)
  t1052 = extract<31:24>(v8871)
  t1053 = extract<23:16>(v8871)
  t1054 = extract<15:8>(v8871)
  t1055 = extract<63:56>(v8954)
  t1056 = extract<55:48>(v8954)
  t1057 = extract<47:40>(v8954)
  t1058 = extract<39:32>(v8954)
  t1059 = extract<31:24>(v8954)
  t1060 = extract<23:16>(v8954)
  t1061 = extract<15:8>(v8954)
  t1062 = extract<63:56>(v9678)
  t1063 = extract<55:48>(v9678)
  t1064 = extract<47:40>(v9678)
  t1065 = extract<39:32>(v9678)
  t1066 = extract<31:24>(v9678)
  t1067 = extract<23:16>(v9678)
  t1068 = extract<15:8>(v9678)
  t1069 = extract<31:0>(v9959)
  t1070 = extract<31:0>(v10033)
  t1071 = extract<31:0>(v10109)
  t1072 = extract<31:0>(v10227)
  t1073 = (v10273 - v10280)
  t1074 = (((v10206 == 1) ? 0x1 : 0x0) & 0x1)
  t1075 = zext<?>(v10294)
  t1076 = (extract<31:0>(v10292) & v10295)
  t1077 = extract<31:0>(v10323)
  t1078 = extract<63:56>(v10362)
  t1079 = extract<55:48>(v10362)
  t1080 = extract<47:40>(v10362)
  t1081 = extract<39:32>(v10362)
  t1082 = extract<31:24>(v10362)
  t1083 = extract<23:16>(v10362)
  t1084 = extract<15:8>(v10362)
  t1085 = extract<63:56>(v10478)
  t1086 = extract<55:48>(v10478)
  t1087 = extract<47:40>(v10478)
  t1088 = extract<39:32>(v10478)
  t1089 = extract<31:24>(v10478)
  t1090 = extract<23:16>(v10478)
  t1091 = extract<15:8>(v10478)
  t1092 = extract<63:56>(v10306)
  t1093 = extract<55:48>(v10306)
  t1094 = extract<47:40>(v10306)
  t1095 = extract<39:32>(v10306)
  t1096 = extract<31:24>(v10298)
  t1097 = extract<23:16>(v10298)
  t1098 = extract<15:8>(v10298)
  t1099 = extract<63:56>(v10694)
  t1100 = extract<55:48>(v10694)
  t1101 = extract<47:40>(v10694)
  t1102 = extract<39:32>(v10694)
  t1103 = extract<31:24>(v10694)
  t1104 = extract<23:16>(v10694)
  t1105 = extract<15:8>(v10694)
  t1106 = extract<63:56>(v10834)
  t1107 = extract<55:48>(v10834)
  t1108 = extract<47:40>(v10834)
  t1109 = extract<39:32>(v10834)
  t1110 = extract<31:24>(v10834)
  t1111 = extract<23:16>(v10834)
  t1112 = extract<15:8>(v10834)
  t1113 = extract<63:56>(v10815)
  t1114 = extract<55:48>(v10815)
  t1115 = extract<47:40>(v10815)
  t1116 = extract<39:32>(v10815)
  t1117 = extract<31:24>(v10815)
  t1118 = extract<23:16>(v10815)
  t1119 = extract<15:8>(v10815)
  t1120 = extract<63:56>(v11019)
  t1121 = extract<55:48>(v11019)
  t1122 = extract<47:40>(v11019)
  t1123 = extract<39:32>(v11019)
  t1124 = extract<31:24>(v11019)
  t1125 = extract<23:16>(v11019)
  t1126 = extract<15:8>(v11019)
  t1127 = extract<63:56>(v11152)
  t1128 = extract<55:48>(v11152)
  t1129 = extract<47:40>(v11152)
  t1130 = extract<39:32>(v11152)
  t1131 = extract<31:24>(v11152)
  t1132 = extract<23:16>(v11152)
  t1133 = extract<15:8>(v11152)
  t1134 = extract<63:56>(v14543)
  t1135 = extract<55:48>(v14543)
  t1136 = extract<47:40>(v14543)
  t1137 = extract<39:32>(v14543)
  t1138 = extract<31:24>(v14543)
  t1139 = extract<23:16>(v14543)
  t1140 = extract<15:8>(v14543)
  t1141 = extract<63:56>(v14556)
  t1142 = extract<55:48>(v14556)
  t1143 = extract<47:40>(v14556)
  t1144 = extract<39:32>(v14556)
  t1145 = extract<31:24>(v14556)
  t1146 = extract<23:16>(v14556)
  t1147 = extract<15:8>(v14556)
  t1148 = extract<63:56>(v14569)
  t1149 = extract<55:48>(v14569)
  t1150 = extract<47:40>(v14569)
  t1151 = extract<39:32>(v14569)
  t1152 = extract<31:24>(v14569)
  t1153 = extract<23:16>(v14569)
  t1154 = extract<15:8>(v14569)
  t1155 = extract<63:56>(v14582)
  t1156 = extract<55:48>(v14582)
  t1157 = extract<47:40>(v14582)
  t1158 = extract<39:32>(v14582)
  t1159 = extract<31:24>(v14582)
  t1160 = extract<23:16>(v14582)
  t1161 = extract<15:8>(v14582)
  t1162 = extract<63:56>(v14603)
  t1163 = extract<55:48>(v14603)
  t1164 = extract<47:40>(v14603)
  t1165 = extract<39:32>(v14603)
  t1166 = extract<31:24>(v14603)
  t1167 = extract<23:16>(v14603)
  t1168 = extract<15:8>(v14603)
  t1169 = extract<63:56>(v15395)
  t1170 = extract<55:48>(v15395)
  t1171 = extract<47:40>(v15395)
  t1172 = extract<39:32>(v15395)
  t1173 = extract<31:24>(v15395)
  t1174 = extract<23:16>(v15395)
  t1175 = extract<15:8>(v15395)
  t1176 = extract<63:56>(v15622)
  t1177 = extract<55:48>(v15622)
  t1178 = extract<47:40>(v15622)
  t1179 = extract<39:32>(v15622)
  t1180 = extract<31:24>(v15622)
  t1181 = extract<23:16>(v15622)
  t1182 = extract<15:8>(v15622)
  t1183 = extract<63:56>(v15723)
  t1184 = extract<55:48>(v15723)
  t1185 = extract<47:40>(v15723)
  t1186 = extract<39:32>(v15723)
  t1187 = extract<31:24>(v15723)
  t1188 = extract<23:16>(v15723)
  t1189 = extract<15:8>(v15723)
  t1190 = extract<63:56>(v15954)
  t1191 = extract<55:48>(v15954)
  t1192 = extract<47:40>(v15954)
  t1193 = extract<39:32>(v15954)
  t1194 = extract<31:24>(v15954)
  t1195 = extract<23:16>(v15954)
  t1196 = extract<15:8>(v15954)
  t1197 = extract<63:56>(v15930)
  t1198 = extract<55:48>(v15930)
  t1199 = extract<47:40>(v15930)
  t1200 = extract<39:32>(v15930)
  t1201 = extract<31:24>(v15930)
  t1202 = extract<23:16>(v15930)
  t1203 = extract<15:8>(v15930)
  t1204 = extract<63:56>(v15938)
  t1205 = extract<55:48>(v15938)
  t1206 = extract<47:40>(v15938)
  t1207 = extract<39:32>(v15938)
  t1208 = extract<31:24>(v15938)
  t1209 = extract<23:16>(v15938)
  t1210 = extract<15:8>(v15938)
  t1211 = extract<63:56>(v15970)
  t1212 = extract<55:48>(v15970)
  t1213 = extract<47:40>(v15970)
  t1214 = extract<39:32>(v15970)
  t1215 = extract<31:24>(v15970)
  t1216 = extract<23:16>(v15970)
  t1217 = extract<15:8>(v15970)
  t1218 = extract<63:56>(v15968)
  t1219 = extract<55:48>(v15968)
  t1220 = extract<47:40>(v15968)
  t1221 = extract<39:32>(v15968)
  t1222 = extract<31:24>(v15968)
  t1223 = extract<23:16>(v15968)
  t1224 = extract<15:8>(v15968)
  t1225 = extract<63:56>(v16085)
  t1226 = extract<55:48>(v16085)
  t1227 = extract<47:40>(v16085)
  t1228 = extract<39:32>(v16085)
  t1229 = extract<31:24>(v16085)
  t1230 = extract<23:16>(v16085)
  t1231 = extract<15:8>(v16085)
  t1232 = extract<63:56>(v16070)
  t1233 = extract<55:48>(v16070)
  t1234 = extract<47:40>(v16070)
  t1235 = extract<39:32>(v16070)
  t1236 = extract<31:24>(v16070)
  t1237 = extract<23:16>(v16070)
  t1238 = extract<15:8>(v16070)
  t1239 = extract<63:56>(v16127)
  t1240 = extract<55:48>(v16127)
  t1241 = extract<47:40>(v16127)
  t1242 = extract<39:32>(v16127)
  t1243 = extract<31:24>(v16127)
  t1244 = extract<23:16>(v16127)
  t1245 = extract<15:8>(v16127)
  t1246 = extract<63:56>(v16124)
  t1247 = extract<55:48>(v16124)
  t1248 = extract<47:40>(v16124)
  t1249 = extract<39:32>(v16124)
  t1250 = extract<31:24>(v16124)
  t1251 = extract<23:16>(v16124)
  t1252 = extract<15:8>(v16124)
  t1253 = extract<63:56>(v16118)
  t1254 = extract<55:48>(v16118)
  t1255 = extract<47:40>(v16118)
  t1256 = extract<39:32>(v16118)
  t1257 = extract<31:24>(v16118)
  t1258 = extract<23:16>(v16118)
  t1259 = extract<15:8>(v16118)
  t1260 = extract<63:56>(v15948)
  t1261 = extract<55:48>(v15948)
  t1262 = extract<47:40>(v15948)
  t1263 = extract<39:32>(v15948)
  t1264 = extract<31:24>(v15948)
  t1265 = extract<23:16>(v15948)
  t1266 = extract<15:8>(v15948)
  t1267 = extract<63:56>(v15952)
  t1268 = extract<55:48>(v15952)
  t1269 = extract<47:40>(v15952)
  t1270 = extract<39:32>(v15952)
  t1271 = extract<31:24>(v15952)
  t1272 = extract<23:16>(v15952)
  t1273 = extract<15:8>(v15952)
  t1274 = extract<63:56>(v16130)
  t1275 = extract<55:48>(v16130)
  t1276 = extract<47:40>(v16130)
  t1277 = extract<39:32>(v16130)
  t1278 = extract<31:24>(v16130)
  t1279 = extract<23:16>(v16130)
  t1280 = extract<15:8>(v16130)
  t1281 = extract<63:56>(v15960)
  t1282 = extract<55:48>(v15960)
  t1283 = extract<47:40>(v15960)
  t1284 = extract<39:32>(v15960)
  t1285 = extract<31:24>(v15960)
  t1286 = extract<23:16>(v15960)
  t1287 = extract<15:8>(v15960)
  t1288 = extract<63:56>(v16478)
  t1289 = extract<55:48>(v16478)
  t1290 = extract<47:40>(v16478)
  t1291 = extract<39:32>(v16478)
  t1292 = extract<31:24>(v16478)
  t1293 = extract<23:16>(v16478)
  t1294 = extract<15:8>(v16478)
  t1295 = extract<63:56>(v16121)
  t1296 = extract<55:48>(v16121)
  t1297 = extract<47:40>(v16121)
  t1298 = extract<39:32>(v16121)
  t1299 = extract<31:24>(v16121)
  t1300 = extract<23:16>(v16121)
  t1301 = extract<15:8>(v16121)
  t1302 = extract<63:56>(v15974)
  t1303 = extract<55:48>(v15974)
  t1304 = extract<47:40>(v15974)
  t1305 = extract<39:32>(v15974)
  t1306 = extract<31:24>(v15974)
  t1307 = extract<23:16>(v15974)
  t1308 = extract<15:8>(v15974)
  t1309 = extract<63:56>(v16880)
  t1310 = extract<55:48>(v16880)
  t1311 = extract<47:40>(v16880)
  t1312 = extract<39:32>(v16880)
  t1313 = extract<31:24>(v16880)
  t1314 = extract<23:16>(v16880)
  t1315 = extract<15:8>(v16880)
  t1316 = extract<63:56>(v16893)
  t1317 = extract<55:48>(v16893)
  t1318 = extract<47:40>(v16893)
  t1319 = extract<39:32>(v16893)
  t1320 = extract<31:24>(v16893)
  t1321 = extract<23:16>(v16893)
  t1322 = extract<15:8>(v16893)
  t1323 = extract<63:56>(v16906)
  t1324 = extract<55:48>(v16906)
  t1325 = extract<47:40>(v16906)
  t1326 = extract<39:32>(v16906)
  t1327 = extract<31:24>(v16906)
  t1328 = extract<23:16>(v16906)
  t1329 = extract<15:8>(v16906)
  t1330 = extract<63:56>(v17074)
  t1331 = extract<55:48>(v17074)
  t1332 = extract<47:40>(v17074)
  t1333 = extract<39:32>(v17074)
  t1334 = extract<31:24>(v17074)
  t1335 = extract<23:16>(v17074)
  t1336 = extract<15:8>(v17074)
  t1337 = extract<63:56>(v17102)
  t1338 = extract<55:48>(v17102)
  t1339 = extract<47:40>(v17102)
  t1340 = extract<39:32>(v17102)
  t1341 = extract<31:24>(v17102)
  t1342 = extract<23:16>(v17102)
  t1343 = extract<15:8>(v17102)
  t1344 = extract<63:56>(v17115)
  t1345 = extract<55:48>(v17115)
  t1346 = extract<47:40>(v17115)
  t1347 = extract<39:32>(v17115)
  t1348 = extract<31:24>(v17115)
  t1349 = extract<23:16>(v17115)
  t1350 = extract<15:8>(v17115)
  t1351 = extract<63:56>(v17128)
  t1352 = extract<55:48>(v17128)
  t1353 = extract<47:40>(v17128)
  t1354 = extract<39:32>(v17128)
  t1355 = extract<31:24>(v17128)
  t1356 = extract<23:16>(v17128)
  t1357 = extract<15:8>(v17128)
  t1358 = zext<?>(v11168)
  t1359 = extract<63:56>(v17146)
  t1360 = extract<55:48>(v17146)
  t1361 = extract<47:40>(v17146)
  t1362 = extract<39:32>(v17146)
  t1363 = extract<31:24>(v17145)
  t1364 = extract<23:16>(v17145)
  t1365 = extract<15:8>(v17145)
  t1366 = extract<63:56>(v16986)
  t1367 = extract<55:48>(v16986)
  t1368 = extract<47:40>(v16986)
  t1369 = extract<39:32>(v16986)
  t1370 = extract<31:24>(v16986)
  t1371 = extract<23:16>(v16986)
  t1372 = extract<15:8>(v16986)
  t1373 = extract<63:56>(v17415)
  t1374 = extract<55:48>(v17415)
  t1375 = extract<47:40>(v17415)
  t1376 = extract<39:32>(v17415)
  t1377 = extract<31:24>(v17415)
  t1378 = extract<23:16>(v17415)
  t1379 = extract<15:8>(v17415)
  t1380 = extract<31:0>(v11152)
  t1381 = extract<63:56>(v17450)
  t1382 = extract<55:48>(v17450)
  t1383 = extract<47:40>(v17450)
  t1384 = extract<39:32>(v17450)
  t1385 = extract<63:56>(v17944)
  t1386 = extract<55:48>(v17944)
  t1387 = extract<47:40>(v17944)
  t1388 = extract<39:32>(v17944)
  t1389 = (v17943 & v17449)
  t1390 = extract<31:0>((v18285 + v18289))
  t1391 = extract<63:56>(v18292)
  t1392 = extract<55:48>(v18292)
  t1393 = extract<47:40>(v18292)
  t1394 = extract<39:32>(v18292)
  t1395 = extract<31:24>(v18291)
  t1396 = extract<23:16>(v18291)
  t1397 = extract<15:8>(v18291)
  t1398 = extract<31:24>((v18285 + v18289))
  t1399 = extract<23:16>((v18285 + v18289))
  t1400 = extract<15:8>((v18285 + v18289))
  t1401 = extract<7:0>((v18285 + v18289))
  t1402 = (v18299 - v18291)
  t1403 = (v18322 - v18291)
  t1404 = (v17449 & 0xfffff)
  t1405 = (v18299 & 0xfffff)
  t1406 = (v18331 & 0xfffff)
  t1407 = extract<31:0>((v18332 + v18395))
  t1408 = extract<31:24>((v18332 + v18395))
  t1409 = extract<23:16>((v18332 + v18395))
  t1410 = extract<15:8>((v18332 + v18395))
  t1411 = extract<7:0>((v18332 + v18395))
  t1412 = (v18397 & 0xfffff)
  t1413 = (v17943 >> 0x14)
  t1414 = extract<63:56>(v18418)
  t1415 = extract<55:48>(v18418)
  t1416 = extract<47:40>(v18418)
  t1417 = extract<39:32>(v18418)
  t1418 = extract<31:24>(v18417)
  t1419 = extract<23:16>(v18417)
  t1420 = extract<15:8>(v18417)
  t1421 = (v17449 >> 0x14)
  t1422 = extract<63:56>(v18437)
  t1423 = extract<55:48>(v18437)
  t1424 = extract<47:40>(v18437)
  t1425 = extract<39:32>(v18437)
  t1426 = extract<31:24>(v18436)
  t1427 = extract<23:16>(v18436)
  t1428 = extract<15:8>(v18436)
  t1429 = (v18291 >> 0x13)
  t1430 = extract<31:24>(v18457)
  t1431 = extract<23:16>(v18457)
  t1432 = extract<15:8>(v18457)
  t1433 = extract<7:0>(v18457)
  t1434 = extract<31:0>((v18418 + v18437))
  t1435 = extract<31:24>((v18418 + v18437))
  t1436 = extract<23:16>((v18418 + v18437))
  t1437 = extract<15:8>((v18418 + v18437))
  t1438 = (v18472 - v18457)
  t1439 = (v18369 - v18377)
  t1440 = (v18482 + extract<31:0>(v18506))
  t1441 = (v18387 - v18377)
  t1442 = extract<31:0>(v18543)
  t1443 = (v18519 - extract<31:0>(v18543))
  t1444 = extract<31:24>(v18387)
  t1445 = extract<23:16>(v18387)
  t1446 = extract<15:8>(v18387)
  t1447 = extract<7:0>(v18387)
  t1448 = (v18387 >> 0x13)
  t1449 = extract<31:0>((v18553 + v18553))
  t1450 = (v18578 & 0xab4)
  t1451 = extract<63:56>(v18400)
  t1452 = extract<55:48>(v18400)
  t1453 = extract<47:40>(v18400)
  t1454 = extract<39:32>(v18400)
  t1455 = extract<31:24>(v18331)
  t1456 = extract<23:16>(v18331)
  t1457 = extract<15:8>(v18331)
  t1458 = (0x79c44 & v18331)
  t1459 = (v18600 + v18600)
  t1460 = -(v18608)
  t1461 = (v18617 + v18331)
  t1462 = (v18626 + 0x79c44)
  t1463 = extract<63:56>(v18636)
  t1464 = extract<55:48>(v18636)
  t1465 = extract<47:40>(v18636)
  t1466 = extract<39:32>(v18636)
  t1467 = extract<31:24>(v18635)
  t1468 = extract<23:16>(v18635)
  t1469 = extract<15:8>(v18635)
  t1470 = (v18635 & 0xfffff)
  t1471 = extract<63:56>(v18660)
  t1472 = extract<55:48>(v18660)
  t1473 = extract<47:40>(v18660)
  t1474 = extract<39:32>(v18660)
  t1475 = extract<31:24>(v18659)
  t1476 = extract<23:16>(v18659)
  t1477 = extract<15:8>(v18659)
  t1478 = (v18659 - v18409)
  t1479 = (extract<31:0>(v18693) | v18581)
  t1480 = (v18409 - v18387)
  t1481 = extract<31:0>((v18571 + (v18553 * 0x2)))
  t1482 = extract<31:24>((v18571 + (v18553 * 0x2)))
  t1483 = extract<23:16>((v18571 + (v18553 * 0x2)))
  t1484 = extract<15:8>((v18571 + (v18553 * 0x2)))
  t1485 = (extract<31:0>(v18721) - v18695)
  t1486 = (v18729 << 0x14)
  t1487 = extract<63:56>(v18739)
  t1488 = extract<55:48>(v18739)
  t1489 = extract<47:40>(v18739)
  t1490 = extract<39:32>(v18739)
  t1491 = extract<31:24>(v18738)
  t1492 = extract<23:16>(v18738)
  t1493 = extract<15:8>(v18738)
  t1494 = (v18875 & 0x2f398165)
  t1495 = (v19028 + v19028)
  t1496 = (0x2f398165 + v18875)
  t1497 = (v19045 - v19036)
  t1498 = (v19045 & 0xfffff)
  t1499 = (v19069 & 0x266bd)
  t1500 = (v19133 + v19133)
  t1501 = -(v19141)
  t1502 = (v19150 + v19069)
  t1503 = (v19159 + 0xa66bd)
  t1504 = extract<63:56>(v19169)
  t1505 = extract<55:48>(v19169)
  t1506 = extract<47:40>(v19169)
  t1507 = extract<39:32>(v19169)
  t1508 = extract<31:24>(v19168)
  t1509 = extract<23:16>(v19168)
  t1510 = extract<15:8>(v19168)
  t1511 = extract<31:0>((0xa66bd + v19070))
  t1512 = (v19069 & 0xfffff)
  t1513 = (v19188 & 0xfffff)
  t1514 = extract<63:56>(v19022)
  t1515 = extract<55:48>(v19022)
  t1516 = extract<47:40>(v19022)
  t1517 = extract<39:32>(v19022)
  t1518 = (v18875 >> 0x14)
  t1519 = extract<63:56>(v19227)
  t1520 = extract<55:48>(v19227)
  t1521 = extract<47:40>(v19227)
  t1522 = extract<39:32>(v19227)
  t1523 = extract<31:24>(v19226)
  t1524 = extract<23:16>(v19226)
  t1525 = extract<15:8>(v19226)
  t1526 = (v19123 - 0x98165)
  t1527 = (v19123 - v19195)
  t1528 = (v18875 >> 0x13)
  t1529 = extract<31:24>(v19434)
  t1530 = extract<23:16>(v19434)
  t1531 = extract<15:8>(v19434)
  t1532 = (0x6ffc2e37 & v19434)
  t1533 = (0x37fe171b - v19467)
  t1534 = (v19195 >> 0x13)
  t1535 = extract<31:0>((v19478 + v19269))
  t1536 = extract<31:0>((v19489 + (v19497 * 0x2)))
  t1537 = (v19499 & 0x237)
  t1538 = (v19168 & 0xfffff)
  t1539 = extract<63:56>(v19515)
  t1540 = extract<55:48>(v19515)
  t1541 = extract<47:40>(v19515)
  t1542 = extract<39:32>(v19515)
  t1543 = extract<31:24>(v19514)
  t1544 = extract<23:16>(v19514)
  t1545 = extract<15:8>(v19514)
  t1546 = (v19203 - v19514)
  t1547 = (v19203 - v19195)
  t1548 = (extract<31:0>(v19571) - extract<31:0>(v19541))
  t1549 = (v19579 << 0x14)
  t1550 = extract<63:56>(v19589)
  t1551 = extract<55:48>(v19589)
  t1552 = extract<47:40>(v19589)
  t1553 = extract<39:32>(v19589)
  t1554 = extract<31:24>(v19588)
  t1555 = extract<23:16>(v19588)
  t1556 = extract<15:8>(v19588)
  t1557 = (v19568 & v19561)
  t1558 = (v19784 + v19784)
  t1559 = extract<31:0>((v19569 + v19562))
  t1560 = (v19801 - v19792)
  t1561 = extract<63:56>(v19569)
  t1562 = extract<55:48>(v19569)
  t1563 = extract<47:40>(v19569)
  t1564 = extract<39:32>(v19569)
  t1565 = (v19568 & 0xfffff)
  t1566 = extract<31:24>(v19857)
  t1567 = extract<23:16>(v19857)
  t1568 = extract<15:8>(v19857)
  t1569 = extract<7:0>(v19857)
  t1570 = (v19801 & 0xfffff)
  t1571 = (v19806 & 0x2af5f)
  t1572 = (v19888 + v19888)
  t1573 = (0x2af5f + v19806)
  t1574 = -(v19896)
  t1575 = extract<31:0>((v19807 + v19915))
  t1576 = (v19923 + 0x2af5f)
  t1577 = (v19806 & 0xfffff)
  t1578 = (v19905 & 0xfffff)
  t1579 = extract<63:56>(v19562)
  t1580 = extract<55:48>(v19562)
  t1581 = extract<47:40>(v19562)
  t1582 = extract<39:32>(v19562)
  t1583 = (v19561 >> 0x14)
  t1584 = extract<31:24>(v19964)
  t1585 = extract<23:16>(v19964)
  t1586 = extract<15:8>(v19964)
  t1587 = extract<7:0>(v19964)
  t1588 = (v19568 >> 0x14)
  t1589 = extract<31:24>(v19981)
  t1590 = extract<23:16>(v19981)
  t1591 = extract<15:8>(v19981)
  t1592 = (v19568 >> 0x13)
  t1593 = extract<31:24>(v20000)
  t1594 = extract<23:16>(v20000)
  t1595 = extract<15:8>(v20000)
  t1596 = extract<7:0>(v20000)
  t1597 = (v19561 >> 0x13)
  t1598 = extract<31:24>(v20017)
  t1599 = extract<23:16>(v20017)
  t1600 = extract<15:8>(v20017)
  t1601 = (v20000 & v20017)
  t1602 = (v19874 - v19935)
  t1603 = (v19874 - v19857)
  t1604 = (extract<31:0>(v20066) - extract<31:0>(v20048))
  t1605 = (v20074 & 0x332)
  t1606 = (v19926 & 0xfffff)
  t1607 = extract<63:56>(v20094)
  t1608 = extract<55:48>(v20094)
  t1609 = extract<47:40>(v20094)
  t1610 = extract<39:32>(v20094)
  t1611 = extract<31:24>(v20093)
  t1612 = extract<23:16>(v20093)
  t1613 = extract<15:8>(v20093)
  t1614 = (v20093 - v19943)
  t1615 = (v19943 - v19935)
  t1616 = extract<31:0>((v20127 + (v20086 * 0x2)))
  t1617 = (extract<31:0>(v20147) - v20144)
  t1618 = (v20155 << 0x14)
  t1619 = extract<63:56>(v20165)
  t1620 = extract<55:48>(v20165)
  t1621 = extract<47:40>(v20165)
  t1622 = extract<39:32>(v20165)
  t1623 = extract<31:24>(v20164)
  t1624 = extract<23:16>(v20164)
  t1625 = extract<15:8>(v20164)
  t1626 = (extract<31:0>(v20351) * 0x1e40e311)
  t1627 = (v20141 & v20377)
  t1628 = (v20384 + v20384)
  t1629 = extract<31:0>((v20142 + v20378))
  t1630 = (v20401 - v20392)
  t1631 = (v20141 >> 0x14)
  t1632 = extract<63:56>(v20420)
  t1633 = extract<55:48>(v20420)
  t1634 = extract<47:40>(v20420)
  t1635 = extract<39:32>(v20420)
  t1636 = extract<31:24>(v20419)
  t1637 = extract<23:16>(v20419)
  t1638 = extract<15:8>(v20419)
  t1639 = (v20377 >> 0x14)
  t1640 = extract<63:56>(v20404)
  t1641 = extract<55:48>(v20404)
  t1642 = extract<47:40>(v20404)
  t1643 = extract<39:32>(v20404)
  t1644 = (v20141 >> 0x13)
  t1645 = extract<31:24>(v20463)
  t1646 = extract<23:16>(v20463)
  t1647 = extract<15:8>(v20463)
  t1648 = (v20377 >> 0x13)
  t1649 = extract<31:24>(v20480)
  t1650 = extract<23:16>(v20480)
  t1651 = extract<15:8>(v20480)
  t1652 = (v20463 & v20480)
  t1653 = extract<31:0>((v20427 + v20443))
  t1654 = (v20503 - v20495)
  t1655 = (v20141 & 0xfffff)
  t1656 = extract<31:24>(v20544)
  t1657 = extract<23:16>(v20544)
  t1658 = extract<15:8>(v20544)
  t1659 = extract<7:0>(v20544)
  t1660 = (v20377 & 0xfffff)
  t1661 = (v20401 & 0xfffff)
  t1662 = (v20408 & 0x74ece)
  t1663 = (0x74ece + v20408)
  t1664 = (v20408 & 0xfffff)
  t1665 = (v20583 + v20583)
  t1666 = (v20591 & 0xfffff)
  t1667 = -(v20610)
  t1668 = (v20569 - v20561)
  t1669 = extract<31:0>((v20409 + v20628))
  t1670 = (v20652 + 0x74ece)
  t1671 = (v20569 - v20602)
  t1672 = extract<31:0>(v20672)
  t1673 = (v20680 & 0x1e3)
  t1674 = (v20655 & 0xfffff)
  t1675 = extract<63:56>(v20692)
  t1676 = extract<55:48>(v20692)
  t1677 = extract<47:40>(v20692)
  t1678 = extract<39:32>(v20692)
  t1679 = extract<31:24>(v20691)
  t1680 = extract<23:16>(v20691)
  t1681 = extract<15:8>(v20691)
  t1682 = (v20691 - v20619)
  t1683 = (v20619 - v20602)
  t1684 = extract<31:0>((v20725 + (v20684 * 0x2)))
  t1685 = (extract<31:0>(v20738) - v20735)
  t1686 = (v20746 << 0x14)
  t1687 = extract<63:56>(v20756)
  t1688 = extract<55:48>(v20756)
  t1689 = extract<47:40>(v20756)
  t1690 = extract<39:32>(v20756)
  t1691 = extract<31:24>(v20755)
  t1692 = extract<23:16>(v20755)
  t1693 = extract<15:8>(v20755)
  t1694 = (v18331 & v19561)
  t1695 = (v21423 + v21423)
  t1696 = (v18331 + v19561)
  t1697 = extract<31:24>(v21440)
  t1698 = extract<23:16>(v21440)
  t1699 = extract<15:8>(v21440)
  t1700 = (v21440 - v21431)
  t1701 = extract<31:0>((v21432 + (v21465 * 0x2)))
  t1702 = (v18299 - v21467)
  t1703 = (v21474 + v19561)
  t1704 = (v21485 + v20141)
  t1705 = extract<31:0>((v21503 + v21421))
  t1706 = (v21505 + v18299)
  t1707 = (v21508 + v20141)
  t1708 = extract<31:0>((v21518 + v21526))
  t1709 = (0x29b3e165 + v21528)
  t1710 = extract<63:56>(v21542)
  t1711 = extract<55:48>(v21542)
  t1712 = extract<47:40>(v21542)
  t1713 = extract<39:32>(v21542)
  t1714 = extract<31:24>(v21456)
  t1715 = extract<23:16>(v21456)
  t1716 = extract<15:8>(v21456)
  t1717 = (v21456 & v20141)
  t1718 = (v21555 + v21555)
  t1719 = extract<31:24>(v21494)
  t1720 = extract<23:16>(v21494)
  t1721 = extract<15:8>(v21494)
  t1722 = (v21494 - v21563)
  t1723 = (v21579 & v18875)
  t1724 = (v21590 + v21590)
  t1725 = (v21517 - v21467)
  t1726 = (v21607 - v21563)
  t1727 = extract<31:24>(v21616)
  t1728 = extract<23:16>(v21616)
  t1729 = extract<15:8>(v21616)
  t1730 = extract<7:0>(v21616)
  t1731 = (v21616 - v21598)
  t1732 = extract<63:56>(v21641)
  t1733 = extract<55:48>(v21641)
  t1734 = extract<47:40>(v21641)
  t1735 = extract<39:32>(v21641)
  t1736 = extract<31:24>(v21632)
  t1737 = extract<23:16>(v21632)
  t1738 = extract<15:8>(v21632)
  t1739 = (v21632 & v19568)
  t1740 = (v21654 + v21654)
  t1741 = (v21528 - v21467)
  t1742 = (v21673 - v21563)
  t1743 = (v21682 - v21598)
  t1744 = extract<31:24>(v21691)
  t1745 = extract<23:16>(v21691)
  t1746 = extract<15:8>(v21691)
  t1747 = (v21691 - v21664)
  t1748 = extract<63:56>(v21716)
  t1749 = extract<55:48>(v21716)
  t1750 = extract<47:40>(v21716)
  t1751 = extract<39:32>(v21716)
  t1752 = extract<31:24>(v21707)
  t1753 = extract<23:16>(v21707)
  t1754 = extract<15:8>(v21707)
  t1755 = (v21707 & 0x2f398165)
  t1756 = (0x585a000 - v21467)
  t1757 = (v21739 + v21533)
  t1758 = (v21748 - v21563)
  t1759 = (v21757 - v21598)
  t1760 = (v21766 - v21664)
  t1761 = (v21729 + v21729)
  t1762 = extract<31:0>((v21776 + v20378))
  t1763 = (v21793 - v21784)
  t1764 = extract<31:24>(v21775)
  t1765 = extract<23:16>(v21775)
  t1766 = extract<15:8>(v21775)
  t1767 = (v21775 - v21784)
  t1768 = extract<63:56>(v21821)
  t1769 = extract<55:48>(v21821)
  t1770 = extract<47:40>(v21821)
  t1771 = extract<39:32>(v21821)
  t1772 = extract<31:24>(v21812)
  t1773 = extract<23:16>(v21812)
  t1774 = extract<15:8>(v21812)
  t1775 = (v21812 & v20377)
  t1776 = (v21834 + v21834)
  t1777 = extract<31:24>(v21796)
  t1778 = extract<23:16>(v21796)
  t1779 = extract<15:8>(v21796)
  t1780 = (v21796 - v21842)
  t1781 = extract<63:56>(v21859)
  t1782 = extract<55:48>(v21859)
  t1783 = extract<47:40>(v21859)
  t1784 = extract<39:32>(v21859)
  t1785 = extract<31:24>(v21858)
  t1786 = extract<23:16>(v21858)
  t1787 = extract<15:8>(v21858)
  t1788 = (v18875 >> 0x1d)
  t1789 = (v17449 >> 0x1d)
  t1790 = (v19568 >> 0x1d)
  t1791 = (v17943 >> 0x1d)
  t1792 = extract<31:0>((v21907 + v21889))
  t1793 = extract<31:0>((v21879 + v21897))
  t1794 = (v21906 & v21888)
  t1795 = (v19561 >> 0x1d)
  t1796 = (v20141 >> 0x1d)
  t1797 = extract<31:0>((v22013 + v22023))
  t1798 = extract<31:0>(v22059)
  t1799 = extract<31:0>((v22085 + v22138))
  t1800 = (v20377 >> 0x1d)
  t1801 = extract<31:0>(v22275)
  t1802 = (v21440 & 0xfffff)
  t1803 = (v21456 & 0xfffff)
  t1804 = extract<63:56>(v22349)
  t1805 = extract<55:48>(v22349)
  t1806 = extract<47:40>(v22349)
  t1807 = extract<39:32>(v22349)
  t1808 = extract<31:24>(v22348)
  t1809 = extract<23:16>(v22348)
  t1810 = extract<15:8>(v22348)
  t1811 = (v21494 & 0xfffff)
  t1812 = (v21579 & 0xfffff)
  t1813 = extract<63:56>(v22378)
  t1814 = extract<55:48>(v22378)
  t1815 = extract<47:40>(v22378)
  t1816 = extract<39:32>(v22378)
  t1817 = extract<31:24>(v22377)
  t1818 = extract<23:16>(v22377)
  t1819 = extract<15:8>(v22377)
  t1820 = (v21616 & 0xfffff)
  t1821 = (v21632 & 0xfffff)
  t1822 = (v21691 & 0xfffff)
  t1823 = extract<31:24>(v22418)
  t1824 = extract<23:16>(v22418)
  t1825 = extract<15:8>(v22418)
  t1826 = (v21707 & 0xfffff)
  t1827 = extract<63:56>(v22436)
  t1828 = extract<55:48>(v22436)
  t1829 = extract<47:40>(v22436)
  t1830 = extract<39:32>(v22436)
  t1831 = extract<31:24>(v22435)
  t1832 = extract<23:16>(v22435)
  t1833 = extract<15:8>(v22435)
  t1834 = extract<31:24>((v21796 & 0xfffff))
  t1835 = extract<23:16>((v21796 & 0xfffff))
  t1836 = extract<15:8>((v21796 & 0xfffff))
  t1837 = (v21796 & 0xfffff)
  t1838 = extract<31:24>((v21775 & 0xfffff))
  t1839 = extract<23:16>((v21775 & 0xfffff))
  t1840 = extract<15:8>((v21775 & 0xfffff))
  t1841 = (v21775 & 0xfffff)
  t1842 = (v21812 & 0xfffff)
  t1843 = extract<63:56>(v22481)
  t1844 = extract<55:48>(v22481)
  t1845 = extract<47:40>(v22481)
  t1846 = extract<39:32>(v22481)
  t1847 = extract<31:24>(v22480)
  t1848 = extract<23:16>(v22480)
  t1849 = extract<15:8>(v22480)
  t1850 = (v21858 & 0xfffff)
  t1851 = extract<31:24>(v22503)
  t1852 = extract<23:16>(v22503)
  t1853 = extract<15:8>(v22503)
  t1854 = extract<31:0>((0x8 + v22301))
  t1855 = (v21858 & 0x55497)
  t1856 = (v22595 + v22595)
  t1857 = extract<31:0>((v22499 + v22612))
  t1858 = (v22614 - v22603)
  t1859 = extract<63:56>(v22620)
  t1860 = extract<55:48>(v22620)
  t1861 = extract<47:40>(v22620)
  t1862 = extract<39:32>(v22620)
  t1863 = extract<31:24>(v22619)
  t1864 = extract<23:16>(v22619)
  t1865 = extract<15:8>(v22619)
  t1866 = (v19964 + v18472)
  t1867 = (extract<31:0>(v22650) - v18457)
  t1868 = (v22614 & 0xfffff)
  t1869 = extract<31:24>(v22661)
  t1870 = extract<23:16>(v22661)
  t1871 = extract<15:8>(v22661)
  t1872 = (v19226 + v20419)
  t1873 = (v22678 + v22641)
  t1874 = (v22687 + v22652)
  t1875 = extract<63:56>(v22697)
  t1876 = extract<55:48>(v22697)
  t1877 = extract<47:40>(v22697)
  t1878 = extract<39:32>(v22697)
  t1879 = extract<31:24>(v22696)
  t1880 = extract<23:16>(v22696)
  t1881 = extract<15:8>(v22696)
  t1882 = extract<31:24>((v19981 + v22696))
  t1883 = extract<23:16>((v19981 + v22696))
  t1884 = extract<15:8>((v19981 + v22696))
  t1885 = (v19981 + v22696)
  t1886 = (v18387 - v22338)
  t1887 = (v20544 - v22369)
  t1888 = extract<31:0>(v22763)
  t1889 = (v22348 - v22338)
  t1890 = (v20017 & v18711)
  t1891 = (v22377 - v22398)
  t1892 = (v22377 - v22369)
  t1893 = extract<31:0>(v22842)
  t1894 = (v22652 + v22641)
  t1895 = (v22348 >> 0x13)
  t1896 = (v22847 + extract<31:0>(v22744))
  t1897 = (v22864 - v22873)
  t1898 = (v22876 - extract<31:0>(v22785))
  t1899 = (v22887 - v22789)
  t1900 = extract<31:0>((v22857 + (v22897 * 0x2)))
  t1901 = (v22905 & v20463)
  t1902 = (v19857 - v22418)
  t1903 = extract<31:0>(v22933)
  t1904 = (v22408 - v22398)
  t1905 = (v22876 + v20419)
  t1906 = (v22377 >> 0x13)
  t1907 = (((~(v22755) & ~(v22759)) == 1) ? 0x1 : 0x0)
  t1908 = (v22961 + v22765)
  t1909 = (v22985 - extract<31:0>(v22785))
  t1910 = (v22994 - v22789)
  t1911 = extract<31:24>(v22789)
  t1912 = extract<23:16>(v22789)
  t1913 = extract<15:8>(v22789)
  t1914 = (((~(v22836) & ~(v22840)) == 1) ? 0x1 : 0x0)
  t1915 = (v23003 - v22844)
  t1916 = (v23028 - v22908)
  t1917 = extract<31:0>((v22971 + (v23038 * 0x2)))
  t1918 = (v23048 & v19434)
  t1919 = extract<31:24>(v23051)
  t1920 = extract<23:16>(v23051)
  t1921 = extract<15:8>(v23051)
  t1922 = (0x98165 - v23075)
  t1923 = extract<31:0>(v23086)
  t1924 = (v22435 - v22418)
  t1925 = extract<31:0>(v23112)
  t1926 = (v22408 >> 0x13)
  t1927 = (v22696 + extract<31:0>(v22744))
  t1928 = (v23131 - v22873)
  t1929 = (v23140 + v22765)
  t1930 = (v23149 - extract<31:0>(v22785))
  t1931 = (v23158 - v22789)
  t1932 = (v23167 + extract<31:0>(v23176))
  t1933 = (v23178 - v22844)
  t1934 = (v23187 - v22908)
  t1935 = (((~(v22951) & ~(v22955)) == 1) ? 0x1 : 0x0)
  t1936 = extract<31:0>(v22957)
  t1937 = (v23196 - extract<31:0>(v22957))
  t1938 = (v23214 - v23051)
  t1939 = extract<31:0>((v23122 + (v23224 * 0x2)))
  t1940 = (v23232 & v20000)
  t1941 = extract<31:24>(v23235)
  t1942 = extract<23:16>(v23235)
  t1943 = extract<15:8>(v23235)
  t1944 = (v22480 - v23075)
  t1945 = extract<31:0>(v23267)
  t1946 = (v22435 >> 0x13)
  t1947 = extract<63:56>(v23277)
  t1948 = extract<55:48>(v23277)
  t1949 = extract<47:40>(v23277)
  t1950 = extract<39:32>(v23277)
  t1951 = extract<31:24>(v23276)
  t1952 = extract<23:16>(v23276)
  t1953 = extract<15:8>(v23276)
  t1954 = (v20442 + 0x37fe171b)
  t1955 = (v23295 + extract<31:0>(v22744))
  t1956 = extract<31:0>(v22744)
  t1957 = (v23313 - v23316)
  t1958 = (v23319 + v23328)
  t1959 = (v23331 + v22765)
  t1960 = (v23340 - extract<31:0>(v22785))
  t1961 = (v23349 - v22789)
  t1962 = extract<31:0>((v23176 + v23361))
  t1963 = (v23371 - v22844)
  t1964 = (v23376 - v22908)
  t1965 = (v23385 + v23394)
  t1966 = (v23397 - extract<31:0>(v22957))
  t1967 = (v23406 - v23051)
  t1968 = (v23417 - v23426)
  t1969 = (v23429 - v23235)
  t1970 = extract<31:0>((v23447 + (v23439 * 0x2)))
  t1971 = (v23449 & 0x6ffc2e37)
  t1972 = (v23304 - v23316)
  t1973 = (v23460 + v23328)
  t1974 = (v23469 + v22765)
  t1975 = (v23478 - extract<31:0>(v22785))
  t1976 = (v23487 - v22789)
  t1977 = (v23496 + extract<31:0>(v23369))
  t1978 = (v23505 - v22844)
  t1979 = (v23516 - v22908)
  t1980 = (v23525 + v23394)
  t1981 = (v23536 - v23545)
  t1982 = (v23548 - v23051)
  t1983 = (v23559 + v23568)
  t1984 = (v23571 - v23426)
  t1985 = (v23580 - v23235)
  t1986 = (v23600 - v22480)
  t1987 = (0x37fe171b + extract<31:0>(v23369))
  t1988 = (v23623 + v23360)
  t1989 = (v23632 - v22844)
  t1990 = (v23641 - v22908)
  t1991 = (v23650 + v23394)
  t1992 = (v23659 - v23545)
  t1993 = (v23668 - v23051)
  t1994 = (v23677 + v23568)
  t1995 = (v23686 - extract<31:0>(v23112))
  t1996 = (v23695 - v23235)
  t1997 = (extract<31:0>(v23613) - v23713)
  t1998 = (v23704 - v23713)
  t1999 = (v22480 >> 0x13)
  t2000 = (v23725 - v23452)
  t2001 = extract<31:0>((v23737 + (v23745 * 0x2)))
  t2002 = (v23753 & v20480)
  t2003 = (v22503 >> 0x13)
  t2004 = (v23600 - v22503)
  t2005 = (extract<31:0>(v23786) - v23756)
  t2006 = extract<31:0>((v23769 + (v23795 * 0x2)))
  t2007 = extract<31:24>((v23769 + (v23795 * 0x2)))
  t2008 = extract<23:16>((v23769 + (v23795 * 0x2)))
  t2009 = extract<15:8>((v23769 + (v23795 * 0x2)))
  t2010 = (v23803 & 0x461)
  t2011 = (v22619 & 0xfffff)
  t2012 = (v22661 - v23827)
  t2013 = (v22661 - v22503)
  t2014 = (extract<31:0>(v23865) - extract<31:0>(v23847))
  t2015 = (v23873 << 0x14)
  t2016 = extract<31:0>((v23883 + v23845))
  t2017 = (v23890 + 0x23000000)
  t2018 = (v23893 >> (zext<32>((((((v22551 == 0) ? 0x1 : 0x0) - zext<?>(v22557)) << 0x5) | (extract<7:0>((0x8 + v22301)) & 0x1f))) & 0x1f))
  t2019 = extract<31:0>((v23905 + v23912))
  t2020 = (v21858 & v23904)
  t2021 = (v23917 + v23917)
  t2022 = (v23914 - v23925)
  t2023 = (0x55497 & v23936)
  t2024 = (v23947 + v23947)
  t2025 = -(v23955)
  t2026 = extract<31:0>((v23937 + v23965))
  t2027 = (v23973 + 0xd5497)
  t2028 = (v23976 & 0xfffff)
  t2029 = (v23976 & 0x3ff)
  t2030 = (v23997 * 0x1db)
  t2031 = (v24005 << 0xa)
  t2032 = (v23987 >> 0xa)
  t2033 = extract<31:24>(v24022)
  t2034 = extract<23:16>(v24022)
  t2035 = extract<15:8>(v24022)
  t2036 = (v24022 * 0x239)
  t2037 = (v24037 << 0xa)
  t2038 = (v23997 * 0x239)
  t2039 = (v24044 + v24052)
  t2040 = (v24057 + v24012)
  t2041 = (v23904 & 0xfffff)
  t2042 = (v23914 & 0xfffff)
  t2043 = (0xd5497 + v23936)
  t2044 = (v23936 & 0xfffff)
  t2045 = (v24099 & 0xfffff)
  t2046 = extract<63:56>(v24117)
  t2047 = extract<55:48>(v24117)
  t2048 = extract<47:40>(v24117)
  t2049 = extract<39:32>(v24117)
  t2050 = extract<31:24>(v24116)
  t2051 = extract<23:16>(v24116)
  t2052 = extract<15:8>(v24116)
  t2053 = (v24057 & 0xfffff)
  t2054 = (v24068 & 0xfffff)
  t2055 = extract<31:24>(v24145)
  t2056 = extract<23:16>(v24145)
  t2057 = extract<15:8>(v24145)
  t2058 = (0xbb4c5 + v24068)
  t2059 = extract<31:24>(v24162)
  t2060 = extract<23:16>(v24162)
  t2061 = extract<15:8>(v24162)
  t2062 = (v24162 & 0xfffff)
  t2063 = extract<31:24>(v24178)
  t2064 = extract<23:16>(v24178)
  t2065 = extract<15:8>(v24178)
  t2066 = (v24178 >> 0x7)
  t2067 = (v24037 >> 0xa)
  t2068 = extract<31:24>(v24203)
  t2069 = extract<23:16>(v24203)
  t2070 = extract<15:8>(v24203)
  t2071 = (v24005 >> 0xa)
  t2072 = (v24052 - v24135)
  t2073 = (v23904 >> 0x14)
  t2074 = (v24245 + v23794)
  t2075 = (v23904 >> 0x13)
  t2076 = (v24262 & v23803)
  t2077 = (v24253 - v24270)
  t2078 = (v24089 - v24081)
  t2079 = (v24108 >> 0x13)
  t2080 = (v24089 - v24108)
  t2081 = extract<31:0>((v24306 + (v24321 * 0x2)))
  t2082 = (v24329 & 0x461)
  t2083 = (v24116 - v23987)
  t2084 = (v24116 - v24108)
  t2085 = (extract<31:0>(v24368) - extract<31:0>(v24352))
  t2086 = (v24022 * 0xc99db)
  t2087 = (v23997 * 0xfff26)
  t2088 = (v24390 + v24385)
  t2089 = (v24395 + v24203)
  t2090 = (v24404 + v24218)
  t2091 = (v24376 + 0x230)
  t2092 = (v24422 & 0x3ff)
  t2093 = (v24422 >> 0xa)
  t2094 = (v24443 & 0x3)
  t2095 = (v24451 * 0x8e400)
  t2096 = (v24435 * 0x76e39)
  t2097 = (v24145 - v24135)
  t2098 = ((v24413 + extract<31:0>(v24241)) + zext<?>(v24473))
  t2099 = (v24464 + v24459)
  t2100 = (v24488 + v24479)
  t2101 = (v24178 - v24145)
  t2102 = extract<31:0>((v24516 + v24524))
  t2103 = (v24526 << 0xd)
  t2104 = (v24068 + v24195)
  t2105 = (v24195 | v24531)
  t2106 = (v24548 & v24162)
  t2107 = (v24539 + 0xbb4c5)
  t2108 = (v24566 + v24531)
  t2109 = (v24556 + v24556)
  t2110 = (v24575 - v24584)
  t2111 = (v24595 & 0x3ff)
  t2112 = (v24606 << 0x9)
  t2113 = (v24595 << 0x9)
  t2114 = (v24624 & 0x80000)
  t2115 = (v24614 & v24595)
  t2116 = (v24642 + v24642)
  t2117 = extract<31:0>((v24633 + v24615))
  t2118 = extract<31:24>((v24633 + v24615))
  t2119 = extract<23:16>((v24633 + v24615))
  t2120 = extract<15:8>((v24633 + v24615))
  t2121 = (v24595 + v24661)
  t2122 = (v24671 - v24650)
  t2123 = (v24526 & 0xfff)
  t2124 = (v24691 >> 0x6)
  t2125 = (v24178 >> 0x13)
  t2126 = extract<31:0>((v24714 + (v24516 * 0x2)))
  t2127 = (v24721 + 0x1786)
  t2128 = (v24724 & v24701)
  t2129 = (v24595 & 0xfffff)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142692541: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ce1c9c: mov rbp, rsp
    rbp = v2770;

    // 0x140ce1ca6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140ce1cb1: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140ce1cbd: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140ce1ccf: mov rax, rdx
    rax = v2818;

    // 0x140ce1cd2: and rax, r11
    rax = t1;

    // 0x140ce1cd5: lea rcx, [rdx + 8]
    rcx = t2;

    // 0x140ce1cd9: and rcx, r11
    rcx = t3;

    // 0x140ce1cdc: mov rsi, rdx
    rsi = v2818;

    // 0x140ce1cdf: mov r8, rdx
    r8 = v2818;

    // 0x140ce1ce9: shr rsi, 0x24
    rsi = t4;

    // 0x140ce1cf4: mov eax, esi
    rax = t5;

    // 0x140ce1cf6: adc eax, 0
    rax = t6;

    // 0x140ce1cf9: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x140ce1d01: shl rax, 0x24
    rax = t7;

    // 0x140ce1d05: or rax, rcx
    rax = t8;

    // 0x140ce1d37: sub rcx, rax
    rcx = t9;

    // 0x140ce1d3a: imul rcx, rsi
    rcx = v2955;

    // 0x140ce1d53: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140ce1d62: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140ce1d71: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x140ce1d80: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x140ce1d9e: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140ce1db9: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x140ce1dc8: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x140ce1dde: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x140ce1e13: add rsi, rdx
    rsi = t10;

    // 0x140ce1e24: sub r8, r14
    r8 = t11;

    // 0x140ce1e27: mov rcx, rax
    rcx = v3114;

    // 0x140ce1e4d: mov rsi, r9
    rsi = v3208;

    // 0x140ce1e5d: or rsi, rdx
    rsi = v3225;

    // 0x140ce1e6a: mov r10, rsi
    r10 = v3271;

    // 0x140ce1e6d: xor r10, r9
    r10 = v3278;

    // 0x140ce1e74: mov rdx, r10
    rdx = v3289;

    // 0x140ce1e89: mov rax, r10
    rax = v3289;

    // 0x140ce1ea7: mov r10, rsi
    r10 = v3271;

    // 0x140ce1eaa: mov r11, rsi
    r11 = v3271;

    // 0x140ce1ead: xor r10, r9
    r10 = v3350;

    // 0x140ce1eb4: mov rdx, r10
    rdx = v3363;

    // 0x140ce1ebb: mov rsi, r10
    rsi = v3363;

    // 0x140ce1ed2: mov rdi, rsi
    rdi = v3403;

    // 0x140ce1f00: mov r9, r11
    r9 = v3354;

    // 0x140ce1f0a: xor r9, rax
    r9 = v3453;

    // 0x140ce1f11: mov rdx, r9
    rdx = v3475;

    // 0x140ce1f18: mov r10, r9
    r10 = v3475;

    // 0x140ce1f62: mov r10, r11
    r10 = v3354;

    // 0x140ce1f65: xor r10, r9
    r10 = v3579;

    // 0x140ce1f6c: mov rdx, r10
    rdx = v3590;

    // 0x140ce1f73: mov r11, r10
    r11 = v3590;

    // 0x140ce1fbf: mov rax, r9
    rax = v3691;

    // 0x140ce1fd3: mov rdx, rcx
    rdx = v3717;

    // 0x140ce1fd6: sub rdx, r8
    rdx = v3725;

    // 0x140ce1fd9: add r8, r14
    r8 = v3187;

    // 0x140ce1fdc: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2940;

    // 0x140ce1fe0: imul rdx, rdi
    rdx = v3727;

    // 0x140ce1fec: mov r9, rdx
    r9 = v3749;

    // 0x140ce2010: or r9, rdx
    r9 = v3781;

    // 0x140ce2013: mov rdx, r9
    rdx = v3811;

    // 0x140ce201d: sub rcx, rdx
    rcx = v3717;

    // 0x140ce2020: add rdx, r14
    rdx = v3187;

    // 0x140ce2023: imul rcx, rdi
    rcx = v3832;

    // 0x140ce202b: or r15, r12
    r15 = v3440;

    // 0x140ce2043: sub r14, qword ptr [rbp - 0x10]
    r14 = t12;

    // 0x140ce2062: mov rax, r8
    rax = v3852;

    // 0x140ce2068: mov rbx, qword ptr [rbp - 0x1c0]
    rbx = v2818;

    // 0x140ce206f: mov rcx, rbx
    rcx = v3937;

    // 0x140ce2072: neg rcx
    rcx = t13;

    // 0x140ce2075: and rcx, r10
    rcx = t14;

    // 0x140ce2078: mov rdx, r8
    rdx = v3852;

    // 0x140ce207b: sub rdx, rbx
    rdx = t15;

    // 0x140ce2086: adc r8d, -1
    r8 = t16;

    // 0x140ce208a: sub r8d, dword ptr [rbp - 0x38]
    r8 = t17;

    // 0x140ce208e: and rdx, r10
    rdx = t18;

    // 0x140ce2094: adc r8d, 0
    r8 = t19;

    // 0x140ce2098: shl r8, 0x24
    r8 = t20;

    // 0x140ce209c: or r8, rdx
    r8 = t21;

    // 0x140ce20a9: mov rbx, r8
    rbx = v4030;

    // 0x140ce20ac: xor rbx, rax
    rbx = t22;

    // 0x140ce20af: imul rbx, rax
    rbx = t23;

    // 0x140ce20b3: mov rdx, rbx
    rdx = v4048;

    // 0x140ce20b6: shr rdx, 0x3c
    rdx = t24;

    // 0x140ce20ba: mov rsi, rbx
    rsi = v4048;

    // 0x140ce20c4: shr rsi, cl
    rsi = t25;

    // 0x140ce20c7: mov ecx, edx
    rcx = t26;

    // 0x140ce20c9: shr rsi, cl
    rsi = t27;

    // 0x140ce20cc: xor rsi, rbx
    rsi = t28;

    // 0x140ce20cf: imul rsi, rax
    rsi = t29;

    // 0x140ce20dd: mov rbx, r8
    rbx = v4030;

    // 0x140ce20e0: xor rbx, rax
    rbx = t30;

    // 0x140ce20e3: imul rbx, rax
    rbx = t31;

    // 0x140ce20e7: mov rdx, rbx
    rdx = v4106;

    // 0x140ce20ea: shr rdx, 0x3c
    rdx = t32;

    // 0x140ce20ee: mov r14, rbx
    r14 = v4106;

    // 0x140ce20f4: shr r14, cl
    r14 = t33;

    // 0x140ce20f7: mov ecx, edx
    rcx = t34;

    // 0x140ce20f9: shr r14, cl
    r14 = t35;

    // 0x140ce20fc: xor r14, rbx
    r14 = t36;

    // 0x140ce20ff: imul r14, rax
    r14 = t37;

    // 0x140ce2103: xor r14, rsi
    r14 = t38;

    // 0x140ce2106: mov rdi, rsi
    rdi = v4091;

    // 0x140ce211a: sete dl
    rdx = t39;

    // 0x140ce2123: setne cl
    rcx = t40;

    // 0x140ce2126: mov rsi, rcx
    rsi = v4193;

    // 0x140ce2137: mov rbx, r8
    rbx = v4030;

    // 0x140ce2141: xor rbx, rax
    rbx = t41;

    // 0x140ce2144: imul rbx, rax
    rbx = t42;

    // 0x140ce2148: mov rdx, rbx
    rdx = v4230;

    // 0x140ce214b: shr rdx, 0x3c
    rdx = t43;

    // 0x140ce214f: mov r14, rbx
    r14 = v4230;

    // 0x140ce2155: shr r14, cl
    r14 = t44;

    // 0x140ce2158: mov ecx, edx
    rcx = t45;

    // 0x140ce215a: shr r14, cl
    r14 = t46;

    // 0x140ce215d: xor r14, rbx
    r14 = t47;

    // 0x140ce2160: imul r14, rax
    r14 = t48;

    // 0x140ce2164: mov rbx, r15
    rbx = v3910;

    // 0x140ce2167: or rbx, rsi
    rbx = t49;

    // 0x140ce216a: xor r14, rdi
    r14 = t50;

    // 0x140ce2182: sete dl
    rdx = t51;

    // 0x140ce218b: setne cl
    rcx = t52;

    // 0x140ce218e: mov rsi, rcx
    rsi = v4335;

    // 0x140ce219f: mov r14, r8
    r14 = v4030;

    // 0x140ce21a2: xor r14, rax
    r14 = t53;

    // 0x140ce21a5: imul r14, rax
    r14 = t54;

    // 0x140ce21a9: mov rdx, r14
    rdx = v4361;

    // 0x140ce21ac: shr rdx, 0x3c
    rdx = t55;

    // 0x140ce21b0: mov r15, r14
    r15 = v4361;

    // 0x140ce21b6: shr r15, cl
    r15 = t56;

    // 0x140ce21b9: mov ecx, edx
    rcx = t57;

    // 0x140ce21bb: shr r15, cl
    r15 = t58;

    // 0x140ce21be: xor r15, r14
    r15 = t59;

    // 0x140ce21c1: imul r15, rax
    r15 = t60;

    // 0x140ce21c5: xor r15, rdi
    r15 = t61;

    // 0x140ce21d7: sete cl
    rcx = t62;

    // 0x140ce21e2: setne cl
    rcx = t63;

    // 0x140ce21ec: mov rax, rsi
    rax = v4337;

    // 0x140ce21ef: or rax, rcx
    rax = t64;

    // 0x140ce21f2: or rax, rbx
    rax = t65;

    // 0x140ce21f5: mov r8, qword ptr [rbp - 0x28]
    r8 = v3881;

    // 0x140ce21f9: lea rdx, [r11 + r8]
    rdx = t66;

    // 0x140ce21fd: imul rdx, rax
    rdx = t67;

    // 0x140ce2208: mov r15, qword ptr [rbp - 0x10]
    r15 = v3049;

    // 0x140ce220c: sub rcx, r15
    rcx = t68;

    // 0x140ce220f: add r11, rcx
    r11 = t69;

    // 0x140ce2212: mov r14, rcx
    r14 = v4482;

    // 0x140ce2219: sub r11, rdx
    r11 = t70;

    // 0x140ce221c: mov r10, qword ptr [rbp - 0x20]
    r10 = v2940;

    // 0x140ce2220: imul r11, r10
    r11 = v4511;

    // 0x140ce222e: add rcx, r15
    rcx = t71;

    // 0x140ce2231: add rcx, r12
    rcx = t72;

    // 0x140ce2234: add rdx, rcx
    rdx = t73;

    // 0x140ce2237: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3749;

    // 0x140ce2249: imul rdx, rax
    rdx = t74;

    // 0x140ce2250: add r9, rdx
    r9 = t75;

    // 0x140ce2253: sub r13, rdx
    r13 = t76;

    // 0x140ce2260: add rdx, r13
    rdx = t77;

    // 0x140ce226d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2893;

    // 0x140ce2274: mov r11, qword ptr [rbp - 0x1e0]
    r11 = v2997;

    // 0x140ce227b: sub r11, r15
    r11 = t78;

    // 0x140ce227e: add r11, rsi
    r11 = t79;

    // 0x140ce2281: sub r11, r12
    r11 = t80;

    // 0x140ce228e: add rsi, r11
    rsi = t81;

    // 0x140ce2291: imul rsi, r10
    rsi = v4651;

    // 0x140ce2295: add rsi, rcx
    rsi = t82;

    // 0x140ce2298: imul rdx, r10
    rdx = v4604;

    // 0x140ce22ad: mov rsi, r8
    rsi = v4470;

    // 0x140ce22b0: mov r11, r8
    r11 = v4470;

    // 0x140ce22b3: sub rsi, rcx
    rsi = t83;

    // 0x140ce22c0: add rsi, rdx
    rsi = t84;

    // 0x140ce22c3: mov r9, rsi
    r9 = v4709;

    // 0x140ce22cd: mov rsi, r14
    rsi = v4498;

    // 0x140ce22d0: sub rsi, rcx
    rsi = t85;

    // 0x140ce22d3: add rsi, rdx
    rsi = t86;

    // 0x140ce22e7: add rdx, r15
    rdx = t87;

    // 0x140ce22ea: add rdx, rcx
    rdx = t88;

    // 0x140ce22f4: imul rax, r9
    rax = t89;

    // 0x140ce22f8: mov rcx, rsi
    rcx = v4740;

    // 0x140ce22fb: sub rcx, rax
    rcx = t90;

    // 0x140ce22fe: imul rcx, r10
    rcx = v4794;

    // 0x140ce2302: add rax, rdx
    rax = t91;

    // 0x140ce2305: mov rcx, qword ptr [rcx + rax]
    rcx = v4551;

    // 0x140ce2313: mov rsi, rcx
    rsi = v4814;

    // 0x140ce2316: mov r8, rcx
    r8 = v4814;

    // 0x140ce2319: xor rsi, rax
    rsi = v4816;

    // 0x140ce2320: mov rdx, rsi
    rdx = v4829;

    // 0x140ce2327: mov r9, rsi
    r9 = v4829;

    // 0x140ce234a: mov rsi, r8
    rsi = v4820;

    // 0x140ce234d: mov rbx, r8
    rbx = v4820;

    // 0x140ce2350: xor rsi, rax
    rsi = v4875;

    // 0x140ce2357: mov rdx, rsi
    rdx = v4888;

    // 0x140ce235e: mov r10, rsi
    r10 = v4888;

    // 0x140ce2380: mov r8, rdi
    r8 = v4614;

    // 0x140ce2383: mov rdi, r11
    rdi = v4697;

    // 0x140ce2386: mov rsi, r11
    rsi = v4697;

    // 0x140ce2389: sub rdi, rax
    rdi = t92;

    // 0x140ce2396: add rdi, r12
    rdi = t93;

    // 0x140ce23a3: mov r14, r10
    r14 = v4928;

    // 0x140ce23c9: mov r11, rbx
    r11 = v4879;

    // 0x140ce23cc: mov r15, rbx
    r15 = v4879;

    // 0x140ce23d6: xor r11, r9
    r11 = v5014;

    // 0x140ce23dd: mov rdx, r11
    rdx = v5038;

    // 0x140ce23e4: mov rbx, r11
    rbx = v5038;

    // 0x140ce242e: mov r10, r15
    r10 = v5018;

    // 0x140ce2431: xor r10, r9
    r10 = v5145;

    // 0x140ce2438: mov rdx, r10
    rdx = v5156;

    // 0x140ce243f: mov r11, r10
    r11 = v5156;

    // 0x140ce244a: shr r11, cl
    r11 = v5173;

    // 0x140ce2481: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4482;

    // 0x140ce2485: sub rdx, rax
    rdx = t94;

    // 0x140ce2488: add rdx, r12
    rdx = t95;

    // 0x140ce248b: mov r9, rdx
    r9 = v5269;

    // 0x140ce249f: add rdx, qword ptr [rbp - 0x10]
    rdx = t96;

    // 0x140ce24a3: add rdx, rax
    rdx = t97;

    // 0x140ce24ad: mov r12, rcx
    r12 = v5241;

    // 0x140ce24b0: or r12, qword ptr [rbp - 0xc8]
    r12 = v3910;

    // 0x140ce24b7: mov rax, qword ptr [rbp - 0x30]
    rax = v4193;

    // 0x140ce24bb: or rax, qword ptr [rbp - 0x48]
    rax = t98;

    // 0x140ce24bf: mov r15, qword ptr [rbp - 0xb8]
    r15 = v4441;

    // 0x140ce24c6: or rax, r15
    rax = t99;

    // 0x140ce24c9: or rax, r12
    rax = t100;

    // 0x140ce24cc: imul rax, rdi
    rax = t101;

    // 0x140ce24d0: mov rcx, r9
    rcx = v5277;

    // 0x140ce24d3: sub rcx, rax
    rcx = t102;

    // 0x140ce24d6: imul rcx, qword ptr [rbp - 0x20]
    rcx = v5359;

    // 0x140ce24db: add rax, rdx
    rax = t103;

    // 0x140ce24fb: add rsi, rbx
    rsi = t104;

    // 0x140ce2507: sub rax, rdx
    rax = v5419;

    // 0x140ce2521: mov rdi, rax
    rdi = v5451;

    // 0x140ce252e: mov r9, rdx
    r9 = v5379;

    // 0x140ce2531: mov r8, rdx
    r8 = v5379;

    // 0x140ce2534: xor r9, rax
    r9 = v5461;

    // 0x140ce253b: mov rdx, r9
    rdx = v5474;

    // 0x140ce2542: mov rsi, r9
    rsi = v5474;

    // 0x140ce2561: mov r10, r8
    r10 = v5465;

    // 0x140ce2564: xor r10, r9
    r10 = v5518;

    // 0x140ce256b: mov rdx, r10
    rdx = v5529;

    // 0x140ce2572: mov rax, r10
    rax = v5529;

    // 0x140ce25a1: mov r10, r8
    r10 = v5465;

    // 0x140ce25a8: xor r10, rsi
    r10 = v5589;

    // 0x140ce25af: mov rdx, r10
    rdx = v5611;

    // 0x140ce25b6: mov r11, r10
    r11 = v5611;

    // 0x140ce25ff: xor r8, r9
    r8 = v5716;

    // 0x140ce2606: mov rdx, r8
    rdx = v5725;

    // 0x140ce260d: mov r11, r8
    r11 = v5725;

    // 0x140ce264a: add rbx, qword ptr [rbp - 0x40]
    rbx = t105;

    // 0x140ce264e: add r14, qword ptr [rbp - 0x10]
    r14 = t106;

    // 0x140ce2652: or r12, rdi
    r12 = v5321;

    // 0x140ce2655: or r12, qword ptr [rbp - 0x30]
    r12 = t107;

    // 0x140ce2659: or r12, qword ptr [rbp - 0x48]
    r12 = t108;

    // 0x140ce265d: or r12, r15
    r12 = t109;

    // 0x140ce2660: or r12, rax
    r12 = v5855;

    // 0x140ce2663: mov rax, qword ptr [rbp - 0x28]
    rax = v5400;

    // 0x140ce2667: imul rax, r12
    rax = t110;

    // 0x140ce266f: sub rbx, rax
    rbx = t111;

    // 0x140ce2672: add r14, rax
    r14 = t112;

    // 0x140ce2675: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2940;

    // 0x140ce2679: imul rbx, rdx
    rbx = v5886;

    // 0x140ce267d: add r14, rbx
    r14 = t113;

    // 0x140ce2684: mov rax, qword ptr [rbp - 0x1c0]
    rax = v2818;

    // 0x140ce268b: add rax, 0x10
    rax = t114;

    // 0x140ce2699: and rax, rcx
    rax = t115;

    // 0x140ce26a0: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2855;

    // 0x140ce26a4: adc ecx, 0
    rcx = t116;

    // 0x140ce26a7: shl rcx, 0x24
    rcx = t117;

    // 0x140ce26ab: or rcx, rax
    rcx = t118;

    // 0x140ce26b9: sub r13, rcx
    r13 = t119;

    // 0x140ce26bc: imul r13, r12
    r13 = t120;

    // 0x140ce26c7: sub rax, rcx
    rax = t121;

    // 0x140ce26ca: sub rax, r13
    rax = t122;

    // 0x140ce26cd: imul rax, rdx
    rax = v6014;

    // 0x140ce2722: seta bl
    rbx = t123;

    // 0x140ce27f0: add rcx, rdx
    rcx = v6471;

    // 0x140ce2809: mov r8, rcx
    r8 = v6490;

    // 0x140ce2930: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5972;

    // 0x140ce2934: lea rbx, [rdi + r13]
    rbx = t124;

    // 0x140ce2961: mov rcx, rdx
    rcx = v7133;

    // 0x140ce29f7: mov r10, r8
    r10 = v7383;

    // 0x140ce29fa: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5465;

    // 0x140ce29fe: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4879;

    // 0x140ce2a24: or rdx, rax
    rdx = v7400;

    // 0x140ce2a39: sub r8, rdx
    r8 = v7465;

    // 0x140ce2a3c: imul r8, qword ptr [rbp - 0x10]
    r8 = t125;

    // 0x140ce2a48: sub rax, rdx
    rax = v7479;

    // 0x140ce2a4b: sub rax, r8
    rax = t126;

    // 0x140ce2a4e: mov r9, r8
    r9 = v7475;

    // 0x140ce2a51: imul rax, qword ptr [rbp - 0x20]
    rax = v7489;

    // 0x140ce2a71: mov r8, qword ptr [rbp - 0x40]
    r8 = v6022;

    // 0x140ce2a87: mov rax, qword ptr [rbp - 0x28]
    rax = v5908;

    // 0x140ce2a9c: lea rax, [r9 + rdx]
    rax = v7497;

    // 0x140ce2aa7: mov rdi, r8
    rdi = v7558;

    // 0x140ce2ac2: mov r13, r8
    r13 = v7558;

    // 0x140ce2ad9: mov r15, rdx
    r15 = v7679;

    // 0x140ce2aee: mov r14, r10
    r14 = v7608;

    // 0x140ce2b32: mov rax, r14
    rax = v7738;

    // 0x140ce2ba2: mov rax, qword ptr [rbp - 0x38]
    rax = v7499;

    // 0x140ce2ba6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7615;

    // 0x140ce2bb8: mov r9, qword ptr [rbp - 0x28]
    r9 = v5908;

    // 0x140ce2c0d: mov rax, qword ptr [rbp - 0xf0]
    rax = v4957;

    // 0x140ce2c14: mov r12, qword ptr [rbp - 0x10]
    r12 = v5862;

    // 0x140ce2c18: imul rax, r12
    rax = t127;

    // 0x140ce2c1c: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5269;

    // 0x140ce2c23: sub rcx, rax
    rcx = t128;

    // 0x140ce2c26: add rax, qword ptr [rbp - 0x100]
    rax = t129;

    // 0x140ce2c2d: mov r14, qword ptr [rbp - 0x20]
    r14 = v2940;

    // 0x140ce2c31: imul rcx, r14
    rcx = v8222;

    // 0x140ce2c38: mov r8, rcx
    r8 = v8240;

    // 0x140ce2c42: mov rsi, rax
    rsi = v8230;

    // 0x140ce2c7a: mov rax, r12
    rax = v8214;

    // 0x140ce2c7d: imul rax, qword ptr [rbp - 0x110]
    rax = t130;

    // 0x140ce2c85: mov r10, qword ptr [rbp - 0x168]
    r10 = v4740;

    // 0x140ce2c8c: sub r10, rax
    r10 = t131;

    // 0x140ce2c8f: add rax, qword ptr [rbp - 0x170]
    rax = t132;

    // 0x140ce2ca4: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3354;

    // 0x140ce2cab: xor rcx, rax
    rcx = v8387;

    // 0x140ce2cb2: mov rdx, rcx
    rdx = v8398;

    // 0x140ce2cb9: mov rsi, rcx
    rsi = v8398;

    // 0x140ce2cbc: mov rdi, rcx
    rdi = v8398;

    // 0x140ce2cd5: mov rbx, rsi
    rbx = v8442;

    // 0x140ce2ce2: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2984;

    // 0x140ce2ce9: mov rdi, r8
    rdi = v8450;

    // 0x140ce2cec: xor rdi, rax
    rdi = t133;

    // 0x140ce2cef: imul rdi, rax
    rdi = t134;

    // 0x140ce2cf3: mov rdx, rdi
    rdx = v8461;

    // 0x140ce2cf6: shr rdx, 0x3c
    rdx = t135;

    // 0x140ce2cfa: mov rsi, rdi
    rsi = v8461;

    // 0x140ce2d00: shr rsi, cl
    rsi = t136;

    // 0x140ce2d03: mov ecx, edx
    rcx = t137;

    // 0x140ce2d05: shr rsi, cl
    rsi = t138;

    // 0x140ce2d19: mov r11, r8
    r11 = v8450;

    // 0x140ce2d1c: mov r15, r8
    r15 = v8450;

    // 0x140ce2d1f: xor r11, r9
    r11 = t139;

    // 0x140ce2d22: imul r11, r9
    r11 = t140;

    // 0x140ce2d26: mov rdx, r11
    rdx = v8515;

    // 0x140ce2d29: shr rdx, 0x3c
    rdx = t141;

    // 0x140ce2d2d: mov r8, r11
    r8 = v8515;

    // 0x140ce2d33: shr r8, cl
    r8 = t142;

    // 0x140ce2d36: mov ecx, edx
    rcx = t143;

    // 0x140ce2d38: shr r8, cl
    r8 = t144;

    // 0x140ce2d3b: xor rsi, rdi
    rsi = t145;

    // 0x140ce2d3e: imul rsi, rax
    rsi = t146;

    // 0x140ce2d42: xor r8, r11
    r8 = t147;

    // 0x140ce2d45: imul r8, r9
    r8 = t148;

    // 0x140ce2d49: xor r8, rsi
    r8 = t149;

    // 0x140ce2d56: mov rdi, r15
    rdi = v8506;

    // 0x140ce2d59: xor rdi, rax
    rdi = t150;

    // 0x140ce2d5c: imul rdi, rax
    rdi = t151;

    // 0x140ce2d60: mov rdx, rdi
    rdx = v8589;

    // 0x140ce2d63: shr rdx, 0x3c
    rdx = t152;

    // 0x140ce2d67: mov r9, rdi
    r9 = v8589;

    // 0x140ce2d6d: shr r9, cl
    r9 = t153;

    // 0x140ce2d70: mov ecx, edx
    rcx = t154;

    // 0x140ce2d72: shr r9, cl
    r9 = t155;

    // 0x140ce2d7f: xor rcx, r8
    rcx = t156;

    // 0x140ce2d82: xor r9, rdi
    r9 = t157;

    // 0x140ce2d85: imul r9, rax
    r9 = t158;

    // 0x140ce2d89: xor r9, rsi
    r9 = t159;

    // 0x140ce2d96: xor rax, r9
    rax = t160;

    // 0x140ce2d99: or rax, rcx
    rax = t161;

    // 0x140ce2da6: mov r8, r15
    r8 = v8506;

    // 0x140ce2da9: xor r8, rdi
    r8 = t162;

    // 0x140ce2dac: imul r8, rdi
    r8 = t163;

    // 0x140ce2db0: mov rdx, r8
    rdx = v8677;

    // 0x140ce2db3: shr rdx, 0x3c
    rdx = t164;

    // 0x140ce2db7: mov r9, r8
    r9 = v8677;

    // 0x140ce2dbd: shr r9, cl
    r9 = t165;

    // 0x140ce2dc0: mov ecx, edx
    rcx = t166;

    // 0x140ce2dc2: shr r9, cl
    r9 = t167;

    // 0x140ce2dc5: xor r9, r8
    r9 = t168;

    // 0x140ce2dc8: imul r9, rdi
    r9 = t169;

    // 0x140ce2dcc: xor r9, rsi
    r9 = t170;

    // 0x140ce2dd9: xor rcx, r9
    rcx = t171;

    // 0x140ce2ddc: imul r10, r14
    r10 = v8360;

    // 0x140ce2df0: or rcx, rax
    rcx = t172;

    // 0x140ce2df3: setne r15b
    r15 = t173;

    // 0x140ce2df7: mov eax, dword ptr [rbp - 0x90]
    rax = t174;

    // 0x140ce2dfd: and al, byte ptr [rbp - 0x88]
    rax = t175;

    // 0x140ce2e03: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3691;

    // 0x140ce2e10: mov rdi, rcx
    rdi = v8782;

    // 0x140ce2e1d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4030;

    // 0x140ce2e24: xor rcx, rsi
    rcx = t176;

    // 0x140ce2e27: imul rcx, rsi
    rcx = t177;

    // 0x140ce2e2b: mov rdx, rcx
    rdx = v8802;

    // 0x140ce2e2e: shr rdx, 0x3c
    rdx = t178;

    // 0x140ce2e32: mov r9, rcx
    r9 = v8802;

    // 0x140ce2e35: mov r14, rcx
    r14 = v8802;

    // 0x140ce2e3b: shr r9, cl
    r9 = t179;

    // 0x140ce2e3e: mov ecx, edx
    rcx = t180;

    // 0x140ce2e40: shr r9, cl
    r9 = t181;

    // 0x140ce2e43: movzx eax, al
    rax = t182;

    // 0x140ce2e4f: xor r9, r14
    r9 = t183;

    // 0x140ce2e52: imul r9, rsi
    r9 = t184;

    // 0x140ce2e56: xor r9, qword ptr [rbp - 0x78]
    r9 = t185;

    // 0x140ce2e61: mov rax, qword ptr [rbp - 0x60]
    rax = v2893;

    // 0x140ce2e8a: mov rcx, r8
    rcx = v8744;

    // 0x140ce2e91: lea r8, [r9 + rbx]
    r8 = t186;

    // 0x140ce2e99: sub r8, rcx
    r8 = v8954;

    // 0x140ce2e9c: mov rax, qword ptr [rbp - 0x1e8]
    rax = v2792;

    // 0x140ce2ea3: add rax, rcx
    rax = v8975;

    // 0x140ce2ec1: add r15, r8
    r15 = t187;

    // 0x140ce2ec8: mov rax, qword ptr [rbp - 0xb0]
    rax = v5671;

    // 0x140ce2ed7: mov rax, qword ptr [rbp - 0xe8]
    rax = v5778;

    // 0x140ce2ee5: mov rax, qword ptr [rbp - 0x10]
    rax = v8368;

    // 0x140ce2ef6: sub r8, r15
    r8 = v8967;

    // 0x140ce2f03: mov r9, r10
    r9 = v9058;

    // 0x140ce2f0d: mov rsi, r9
    rsi = v9090;

    // 0x140ce2f14: mov r14, r9
    r14 = v9090;

    // 0x140ce2f2c: add rdx, r8
    rdx = t188;

    // 0x140ce2f40: mov r8, r10
    r8 = v9058;

    // 0x140ce2f4a: mov rsi, r8
    rsi = v9155;

    // 0x140ce2f51: mov r9, r8
    r9 = v9155;

    // 0x140ce2f7c: mov ebx, dword ptr [rbp - 0x58]
    rbx = t189;

    // 0x140ce2fbd: mov rdi, r10
    rdi = v9058;

    // 0x140ce2fc7: mov rsi, rdi
    rsi = v9324;

    // 0x140ce2fce: mov r14, rdi
    r14 = v9324;

    // 0x140ce3010: mov rdi, r10
    rdi = v9058;

    // 0x140ce3021: mov rsi, rdi
    rsi = v9436;

    // 0x140ce3028: mov r14, rdi
    r14 = v9436;

    // 0x140ce307b: mov edx, dword ptr [rbp - 0x88]
    rdx = t190;

    // 0x140ce3083: mov r14d, dword ptr [rbp - 0x90]
    r14 = t191;

    // 0x140ce30a6: mov rsi, r10
    rsi = v9603;

    // 0x140ce30ad: mov r8, r10
    r8 = v9603;

    // 0x140ce30d4: mov r10, qword ptr [rbp - 0x38]
    r10 = v8954;

    // 0x140ce30e9: mov r11, qword ptr [rbp - 0xd0]
    r11 = v8996;

    // 0x140ce30f0: sub r11, r15
    r11 = v9711;

    // 0x140ce30f3: lea rsi, [r11 + r10]
    rsi = v9678;

    // 0x140ce30f7: lea rax, [rsi + r8]
    rax = t192;

    // 0x140ce30fb: mov r13, qword ptr [rbp - 0x78]
    r13 = v9252;

    // 0x140ce30ff: sub rax, r13
    rax = v9723;

    // 0x140ce310c: add r9, rax
    r9 = t193;

    // 0x140ce310f: mov rax, qword ptr [rbp - 0xa0]
    rax = v3691;

    // 0x140ce3124: mov r8, rax
    r8 = v9768;

    // 0x140ce3138: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4879;

    // 0x140ce313f: xor rdi, rax
    rdi = v9788;

    // 0x140ce3146: mov rdx, rdi
    rdx = v9799;

    // 0x140ce314d: mov r10, rdi
    r10 = v9799;

    // 0x140ce3173: add rsi, r10
    rsi = t194;

    // 0x140ce3176: sub rsi, r13
    rsi = v9865;

    // 0x140ce3179: sub rsi, r9
    rsi = v9873;

    // 0x140ce318a: add rbx, rsi
    rbx = t195;

    // 0x140ce3191: sub r11, r13
    r11 = v9713;

    // 0x140ce3194: mov r8, r11
    r8 = v9914;

    // 0x140ce3197: sub r8, r9
    r8 = v9922;

    // 0x140ce319a: sub r8, rbx
    r8 = v9924;

    // 0x140ce31a7: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3075;

    // 0x140ce31ae: mov rax, rdi
    rax = v9942;

    // 0x140ce31b1: xor rax, rcx
    rax = t196;

    // 0x140ce31b4: imul rax, rcx
    rax = t197;

    // 0x140ce31b8: mov rsi, rax
    rsi = v9953;

    // 0x140ce31bb: shr rsi, 0x3c
    rsi = t198;

    // 0x140ce31bf: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2893;

    // 0x140ce31cb: mov r14, rax
    r14 = v9953;

    // 0x140ce31d0: shr r14, cl
    r14 = t199;

    // 0x140ce31d3: mov ecx, esi
    rcx = t200;

    // 0x140ce31d5: shr r14, cl
    r14 = t201;

    // 0x140ce31e2: add r13, r8
    r13 = v10006;

    // 0x140ce31ef: mov rsi, rdi
    rsi = v9942;

    // 0x140ce31f2: xor rsi, r12
    rsi = t202;

    // 0x140ce31f5: imul rsi, r12
    rsi = t203;

    // 0x140ce31f9: mov r10, rsi
    r10 = v10027;

    // 0x140ce31fc: shr r10, 0x3c
    r10 = t204;

    // 0x140ce3200: mov r8, rsi
    r8 = v10027;

    // 0x140ce3205: shr r8, cl
    r8 = t205;

    // 0x140ce3208: mov ecx, r10d
    rcx = t206;

    // 0x140ce320b: shr r8, cl
    r8 = t207;

    // 0x140ce320e: xor r14, rax
    r14 = t208;

    // 0x140ce321b: imul r14, rax
    r14 = t209;

    // 0x140ce321f: xor r8, rsi
    r8 = t210;

    // 0x140ce3222: imul r8, r12
    r8 = t211;

    // 0x140ce3226: xor r14, r8
    r14 = t212;

    // 0x140ce3233: mov r12, rdi
    r12 = v9942;

    // 0x140ce3236: xor rdi, rax
    rdi = t213;

    // 0x140ce3239: imul rdi, rax
    rdi = t214;

    // 0x140ce323d: mov rsi, rdi
    rsi = v10103;

    // 0x140ce3240: shr rsi, 0x3c
    rsi = t215;

    // 0x140ce3244: mov r10, rdi
    r10 = v10103;

    // 0x140ce3249: shr r10, cl
    r10 = t216;

    // 0x140ce324c: mov ecx, esi
    rcx = t217;

    // 0x140ce324e: shr r10, cl
    r10 = t218;

    // 0x140ce325b: xor rcx, r14
    rcx = t219;

    // 0x140ce325e: xor r10, rdi
    r10 = t220;

    // 0x140ce3261: imul r10, rax
    r10 = t221;

    // 0x140ce3265: xor r10, r8
    r10 = t222;

    // 0x140ce3272: xor rax, r10
    rax = t223;

    // 0x140ce3275: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2940;

    // 0x140ce328a: imul r13, rsi
    r13 = v10008;

    // 0x140ce328e: or rax, rcx
    rax = t224;

    // 0x140ce3291: sete al
    rax = t225;

    // 0x140ce329e: mov r10, r12
    r10 = v10094;

    // 0x140ce32a1: xor r10, r9
    r10 = t226;

    // 0x140ce32a4: imul r10, r9
    r10 = t227;

    // 0x140ce32a8: mov rsi, r10
    rsi = v10221;

    // 0x140ce32ab: shr rsi, 0x3c
    rsi = t228;

    // 0x140ce32af: mov r14, r10
    r14 = v10221;

    // 0x140ce32b4: shr r14, cl
    r14 = t229;

    // 0x140ce32b7: mov ecx, esi
    rcx = t230;

    // 0x140ce32b9: shr r14, cl
    r14 = t231;

    // 0x140ce32bc: and al, dil
    rax = t232;

    // 0x140ce32bf: xor r14, r10
    r14 = t233;

    // 0x140ce32c2: imul r14, r9
    r14 = t234;

    // 0x140ce32c6: xor r14, r8
    r14 = t235;

    // 0x140ce32db: sete cl
    rcx = t236;

    // 0x140ce32de: movzx eax, al
    rax = t237;

    // 0x140ce32e1: and ecx, eax
    rcx = t238;

    // 0x140ce32e3: mov r10, rcx
    r10 = v10299;

    // 0x140ce32f0: xor r12, rax
    r12 = t239;

    // 0x140ce32f3: imul r12, rax
    r12 = t240;

    // 0x140ce32f7: mov rsi, r12
    rsi = v10317;

    // 0x140ce32fa: shr rsi, 0x3c
    rsi = t241;

    // 0x140ce32fe: mov r14, r12
    r14 = v10317;

    // 0x140ce3303: shr r14, cl
    r14 = t242;

    // 0x140ce3306: mov ecx, esi
    rcx = t243;

    // 0x140ce3308: shr r14, cl
    r14 = t244;

    // 0x140ce330b: xor r14, r12
    r14 = t245;

    // 0x140ce330e: imul r14, rax
    r14 = t246;

    // 0x140ce3312: xor r14, r8
    r14 = t247;

    // 0x140ce331c: add r11, r14
    r11 = v10362;

    // 0x140ce331f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9861;

    // 0x140ce3323: sub r11, rcx
    r11 = v10380;

    // 0x140ce3326: sub r11, rbx
    r11 = v10390;

    // 0x140ce3329: sub r11, r13
    r11 = t248;

    // 0x140ce3336: add rax, r11
    rax = t249;

    // 0x140ce3339: add r15, qword ptr [rbp - 0xd8]
    r15 = v8977;

    // 0x140ce3340: add r15, qword ptr [rbp - 0x78]
    r15 = v10424;

    // 0x140ce3344: add r15, rcx
    r15 = v10432;

    // 0x140ce3347: add r15, rbx
    r15 = v10440;

    // 0x140ce335a: imul rax, r10
    rax = t250;

    // 0x140ce335e: add rcx, rax
    rcx = t251;

    // 0x140ce3365: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v8842;

    // 0x140ce336c: mov rax, rdi
    rax = v10497;

    // 0x140ce336f: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3168;

    // 0x140ce3389: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3149;

    // 0x140ce3393: sub rcx, rax
    rcx = v10515;

    // 0x140ce3396: mov r14, qword ptr [rbp - 0x28]
    r14 = v9234;

    // 0x140ce339e: mov r15, qword ptr [rbp - 0xc0]
    r15 = v2984;

    // 0x140ce33a5: add rsi, r15
    rsi = t252;

    // 0x140ce33a8: sub rsi, rax
    rsi = v10539;

    // 0x140ce33ab: add rax, rcx
    rax = v10533;

    // 0x140ce33ae: sub rsi, rcx
    rsi = v10547;

    // 0x140ce33b1: mov rcx, rdx
    rcx = v10501;

    // 0x140ce33b4: sub rcx, rax
    rcx = v10571;

    // 0x140ce33b7: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3118;

    // 0x140ce33be: add rdx, rax
    rdx = v10581;

    // 0x140ce33c1: mov r9, qword ptr [rbp - 0x10]
    r9 = v9645;

    // 0x140ce33c5: mov r11, r9
    r11 = v10591;

    // 0x140ce33c8: mov r13, qword ptr [rbp - 0xa0]
    r13 = v9768;

    // 0x140ce33cf: or r11, r13
    r11 = v10595;

    // 0x140ce33d2: mov rax, r11
    rax = v10597;

    // 0x140ce33dd: sub rsi, rax
    rsi = v10563;

    // 0x140ce33e0: sub rcx, rax
    rcx = v10573;

    // 0x140ce33e3: add rdx, rax
    rdx = v10583;

    // 0x140ce33e6: mov rax, rsi
    rax = v10621;

    // 0x140ce33e9: mov r12, qword ptr [rbp - 0x90]
    r12 = v10184;

    // 0x140ce33f0: imul rax, r12
    rax = v10645;

    // 0x140ce33f4: sub rcx, rax
    rcx = t253;

    // 0x140ce33f7: add rdx, rax
    rdx = t254;

    // 0x140ce3404: add rax, rdx
    rax = t255;

    // 0x140ce340e: imul rcx, r10
    rcx = t256;

    // 0x140ce3412: add rax, rcx
    rax = t257;

    // 0x140ce3426: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4879;

    // 0x140ce3431: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v2805;

    // 0x140ce3438: sub rax, rdx
    rax = t258;

    // 0x140ce343f: mov rbx, rdi
    rbx = v10497;

    // 0x140ce3442: add rdx, rax
    rdx = v10721;

    // 0x140ce3453: sub rsi, rdx
    rsi = t259;

    // 0x140ce345a: sub rcx, rdx
    rcx = t259;

    // 0x140ce345d: add rdx, rsi
    rdx = v10737;

    // 0x140ce3460: sub rcx, rsi
    rcx = v10763;

    // 0x140ce3463: add rsi, rax
    rsi = v10731;

    // 0x140ce346a: add rdx, rcx
    rdx = v10771;

    // 0x140ce346d: add rsi, rcx
    rsi = v10795;

    // 0x140ce3470: or r10, r12
    r10 = t260;

    // 0x140ce347a: add rsi, rdx
    rsi = v10799;

    // 0x140ce3484: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v9399;

    // 0x140ce3492: mov rax, qword ptr [rbp - 0xc8]
    rax = v3910;

    // 0x140ce3499: or rax, qword ptr [rbp - 0xb0]
    rax = v10862;

    // 0x140ce34a0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4193;

    // 0x140ce34a4: or rax, rdx
    rax = t261;

    // 0x140ce34a7: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4335;

    // 0x140ce34ab: or rax, rsi
    rax = t262;

    // 0x140ce34ae: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4441;

    // 0x140ce34b5: or rax, rdi
    rax = t263;

    // 0x140ce34b8: or rax, qword ptr [rbp - 0x118]
    rax = v10891;

    // 0x140ce34bf: or rax, qword ptr [rbp - 0x108]
    rax = t264;

    // 0x140ce34c6: or rax, rcx
    rax = t265;

    // 0x140ce34c9: mov rcx, rax
    rcx = v10912;

    // 0x140ce34cc: mov rax, qword ptr [rbp - 0x138]
    rax = v5001;

    // 0x140ce34da: mov r8, qword ptr [rbp - 0x128]
    r8 = v5224;

    // 0x140ce34e1: or r8, qword ptr [rbp - 0x178]
    r8 = v10930;

    // 0x140ce34eb: mov rax, qword ptr [rbp - 0x180]
    rax = v3667;

    // 0x140ce34f2: or rax, rdx
    rax = t266;

    // 0x140ce34f5: or rax, rsi
    rax = t267;

    // 0x140ce34f8: or rax, rdi
    rax = t268;

    // 0x140ce34fb: or rax, r8
    rax = t269;

    // 0x140ce34fe: and rax, rcx
    rax = t270;

    // 0x140ce3508: or rax, r10
    rax = t271;

    // 0x140ce350b: mov rcx, rax
    rcx = v10994;

    // 0x140ce3518: imul rax, rcx
    rax = t272;

    // 0x140ce3526: add rcx, rax
    rcx = t273;

    // 0x140ce3529: imul rcx, r15
    rcx = t274;

    // 0x140ce3534: mov r11, qword ptr [rbp - 0x1f8]
    r11 = v9058;

    // 0x140ce353b: mov rcx, r11
    rcx = v11034;

    // 0x140ce353e: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v3010;

    // 0x140ce3545: sub rcx, rdx
    rcx = t275;

    // 0x140ce3548: mov r12, r14
    r12 = v10531;

    // 0x140ce3561: sub rsi, rdx
    rsi = t276;

    // 0x140ce3564: imul rax, rdx
    rax = t277;

    // 0x140ce3568: add rdx, rcx
    rdx = v11038;

    // 0x140ce356b: sub rsi, rcx
    rsi = v11062;

    // 0x140ce3572: add rcx, rsi
    rcx = v11090;

    // 0x140ce3575: add rsi, rdx
    rsi = v11074;

    // 0x140ce3578: sub rax, rcx
    rax = v11070;

    // 0x140ce357b: mov r14, r13
    r14 = v10595;

    // 0x140ce3582: add rcx, rax
    rcx = v11120;

    // 0x140ce3585: add rsi, rax
    rsi = v11102;

    // 0x140ce358f: add rsi, rcx
    rsi = v11132;

    // 0x140ce3599: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v3208;

    // 0x140ce35a0: mov rax, qword ptr [rbp - 0x50]
    rax = v3749;

    // 0x140ce35d1: sub r10, rdi
    r10 = v11171;

    // 0x140ce35d4: add rax, r10
    rax = v11193;

    // 0x140ce35d7: mov r15, rbx
    r15 = v10735;

    // 0x140ce35de: add rdi, rax
    rdi = v11211;

    // 0x140ce35e1: sub r10, rax
    r10 = v11193;

    // 0x140ce35ee: mov r8, r11
    r8 = v11034;

    // 0x140ce35f8: mov rdx, r8
    rdx = v11242;

    // 0x140ce35ff: mov rsi, r8
    rsi = v11242;

    // 0x140ce3620: mov rcx, r11
    rcx = v11034;

    // 0x140ce362a: mov rdx, rcx
    rdx = v11299;

    // 0x140ce3631: mov r13, rcx
    r13 = v11299;

    // 0x140ce3634: mov r8, rcx
    r8 = v11299;

    // 0x140ce3652: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v3023;

    // 0x140ce365d: add rcx, rdi
    rcx = v11215;

    // 0x140ce3660: add r9, r10
    r9 = v11183;

    // 0x140ce3667: add rcx, r9
    rcx = v11369;

    // 0x140ce367d: mov rax, qword ptr [rbp - 0xf0]
    rax = v8244;

    // 0x140ce36bb: mov r11, qword ptr [rbp - 0x50]
    r11 = v3749;

    // 0x140ce36c3: mov rax, r10
    rax = v11223;

    // 0x140ce36c6: sub rax, r9
    rax = v11490;

    // 0x140ce36c9: add rdx, rax
    rdx = v11480;

    // 0x140ce36cc: add r11, rax
    r11 = v11492;

    // 0x140ce36cf: mov r10, r11
    r10 = v11508;

    // 0x140ce36e3: sub rax, rdi
    rax = v11527;

    // 0x140ce36e6: sub rax, r9
    rax = v11531;

    // 0x140ce36ee: add rcx, rdx
    rcx = v11547;

    // 0x140ce36f1: sub r10, rdx
    r10 = v11516;

    // 0x140ce36f4: sub rax, rdx
    rax = v11539;

    // 0x140ce36f7: mov rdx, r10
    rdx = v11559;

    // 0x140ce36fe: add rcx, rdx
    rcx = v11577;

    // 0x140ce3701: sub rax, rdx
    rax = v11567;

    // 0x140ce370c: add rax, rcx
    rax = v11581;

    // 0x140ce3716: mov rax, r15
    rax = v11209;

    // 0x140ce3719: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v3036;

    // 0x140ce3732: mov r8, rcx
    r8 = v11630;

    // 0x140ce3743: mov r9, rcx
    r9 = v11638;

    // 0x140ce3752: mov rcx, qword ptr [rbp - 0x208]
    rcx = v7738;

    // 0x140ce37ae: add r8, rdi
    r8 = v11622;

    // 0x140ce37b1: sub r9, rdi
    r9 = v11642;

    // 0x140ce37b4: add r10, r9
    r10 = v11677;

    // 0x140ce37c3: add r8, r10
    r8 = v11784;

    // 0x140ce37cd: sub r9, r10
    r9 = v11768;

    // 0x140ce38b8: mov rdi, qword ptr [rbp - 0x30]
    rdi = v11681;

    // 0x140ce38cc: mov r14, rdx
    r14 = v12226;

    // 0x140ce38f4: mov rdx, qword ptr [rbp - 0x150]
    rdx = v6065;

    // 0x140ce393b: mov rsi, r14
    rsi = v12234;

    // 0x140ce3951: mov r10, r11
    r10 = v12256;

    // 0x140ce39fd: mov rax, qword ptr [rbp - 0x158]
    rax = v6039;

    // 0x140ce3a65: add r11, rcx
    r11 = v12846;

    // 0x140ce3a6c: add r11, rax
    r11 = v12877;

    // 0x140ce3aca: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2893;

    // 0x140ce3c4e: mov r8, qword ptr [rbp - 0x60]
    r8 = v2893;

    // 0x140ce3cdb: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12226;

    // 0x140ce3d08: mov rax, qword ptr [rbp - 0x178]
    rax = v12310;

    // 0x140ce3df4: mov r12, qword ptr [rbp - 0x20]
    r12 = v14021;

    // 0x140ce3e69: mov r12, qword ptr [rbp - 0x238]
    r12 = v2673;

    // 0x140ce3e70: mov rdi, qword ptr [rbp - 0x58]
    rdi = v10478;

    // 0x140ce3e78: mov rdi, qword ptr [rbp - 0x198]
    rdi = v10694;

    // 0x140ce3e84: mov rdi, qword ptr [rbp - 0x98]
    rdi = v10834;

    // 0x140ce3e90: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v11019;

    // 0x140ce3ea2: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v11152;

    // 0x140ce3ec2: mov r15, qword ptr [rbp - 0x220]
    r15 = v7677;

    // 0x140ce3ef3: mov r13, qword ptr [rbp - 0x228]
    r13 = v7679;

    // 0x140ce3f0d: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v11601;

    // 0x140ce3f4c: mov r9, r13
    r9 = v14728;

    // 0x140ce3fac: add rdx, qword ptr [rbp - 0x1b0]
    rdx = v15026;

    // 0x140ce3fb3: mov rax, qword ptr [rbp - 0x1d8]
    rax = v3036;

    // 0x140ce3fbe: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v11638;

    // 0x140ce3fc5: sub rcx, qword ptr [rbp - 0x1b8]
    rcx = v15044;

    // 0x140ce3fcc: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9645;

    // 0x140ce3fd4: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v11799;

    // 0x140ce3fdb: add rsi, rdx
    rsi = v15056;

    // 0x140ce3fde: sub rcx, rdx
    rcx = v15046;

    // 0x140ce3fe1: add rax, rcx
    rax = v15070;

    // 0x140ce3fe4: mov r11, qword ptr [rbp - 0xa0]
    r11 = v9768;

    // 0x140ce3fef: add rsi, rax
    rsi = v15088;

    // 0x140ce3ff2: sub rcx, rax
    rcx = v15070;

    // 0x140ce3ff5: mov r8, qword ptr [rbp - 0x88]
    r8 = v10815;

    // 0x140ce4000: add rcx, rsi
    rcx = v15092;

    // 0x140ce4003: mov r9, rcx
    r9 = v15114;

    // 0x140ce4006: mov rcx, r15
    rcx = v14649;

    // 0x140ce4009: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8059;

    // 0x140ce400d: add rcx, rsi
    rcx = v15126;

    // 0x140ce4010: mov rdx, rcx
    rdx = v15128;

    // 0x140ce4013: sub rdx, qword ptr [rbp - 0x230]
    rdx = v15136;

    // 0x140ce4041: or rdx, rax
    rdx = v15192;

    // 0x140ce4064: mov rdx, qword ptr [rbp - 0x240]
    rdx = v3062;

    // 0x140ce406b: sub rax, rdx
    rax = v15215;

    // 0x140ce406e: mov r10, qword ptr [rbp - 0x28]
    r10 = v9234;

    // 0x140ce4076: sub rcx, rdx
    rcx = v15223;

    // 0x140ce4079: sub rcx, rax
    rcx = v15243;

    // 0x140ce4084: add rdx, rax
    rdx = v15239;

    // 0x140ce4087: add rax, rcx
    rax = v15259;

    // 0x140ce408a: sub rsi, rax
    rsi = v15263;

    // 0x140ce4091: add rax, rsi
    rax = v15291;

    // 0x140ce409b: add rcx, rdx
    rcx = v15267;

    // 0x140ce409e: add rcx, rsi
    rcx = v15291;

    // 0x140ce40a1: add rcx, rax
    rcx = v15311;

    // 0x140ce40ac: mov rax, qword ptr [rbp - 0x60]
    rax = v2893;

    // 0x140ce40b5: mov rcx, qword ptr [rbp - 0x248]
    rcx = v3088;

    // 0x140ce40bc: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v2818;

    // 0x140ce40c3: sub rdx, rcx
    rdx = t278;

    // 0x140ce40cc: mov r14, qword ptr [rbp - 0x120]
    r14 = v10306;

    // 0x140ce40d3: or rax, r14
    rax = v15382;

    // 0x140ce40d6: imul rax, rdx
    rax = t279;

    // 0x140ce40da: add rax, rcx
    rax = t280;

    // 0x140ce40e5: mov r9, qword ptr [rbp - 0x1e0]
    r9 = v2997;

    // 0x140ce40ec: mov r8, qword ptr [rbp - 0xd0]
    r8 = v8996;

    // 0x140ce40f6: mov rcx, qword ptr [rbp - 0x168]
    rcx = v8915;

    // 0x140ce4100: add rcx, qword ptr [rbp - 0x170]
    rcx = t281;

    // 0x140ce4111: add rax, rcx
    rax = t282;

    // 0x140ce4114: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v8842;

    // 0x140ce411f: sub rcx, rax
    rcx = v15436;

    // 0x140ce4122: mov rdx, rcx
    rdx = v15460;

    // 0x140ce412f: add rcx, rdx
    rcx = t283;

    // 0x140ce4136: mov rdx, r8
    rdx = v15418;

    // 0x140ce4139: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v2792;

    // 0x140ce4143: sub rdx, rax
    rdx = v15488;

    // 0x140ce4146: sub rdx, rcx
    rdx = v15496;

    // 0x140ce4156: mov rdx, r8
    rdx = v15418;

    // 0x140ce4159: add rdx, qword ptr [rbp - 0x160]
    rdx = t284;

    // 0x140ce4160: mov r15, qword ptr [rbp - 0x78]
    r15 = v10597;

    // 0x140ce4168: sub rdx, rax
    rdx = v15524;

    // 0x140ce416b: sub rdx, rcx
    rdx = v15538;

    // 0x140ce416e: sub rdx, rsi
    rdx = v15546;

    // 0x140ce4171: mov r8, rdx
    r8 = v15554;

    // 0x140ce417e: add rdx, r8
    rdx = t285;

    // 0x140ce4181: mov r8, qword ptr [rbp - 0xd8]
    r8 = v8977;

    // 0x140ce418b: add r8, rax
    r8 = v15576;

    // 0x140ce418e: add r8, rcx
    r8 = v15584;

    // 0x140ce4191: add r8, rsi
    r8 = v15592;

    // 0x140ce41a1: imul rdx, r14
    rdx = t286;

    // 0x140ce41a5: add rax, rdx
    rax = t287;

    // 0x140ce41d4: mov rdx, qword ptr [rbp - 0x148]
    rdx = v9693;

    // 0x140ce41db: mov rcx, qword ptr [rbp - 0x140]
    rcx = v9843;

    // 0x140ce41f6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9678;

    // 0x140ce41fa: add rcx, rdi
    rcx = t288;

    // 0x140ce41fd: add rcx, rdx
    rcx = t289;

    // 0x140ce4200: mov rdx, rcx
    rdx = v15703;

    // 0x140ce420d: add rcx, rdx
    rcx = t290;

    // 0x140ce4210: add rcx, rax
    rcx = v15715;

    // 0x140ce4241: add rcx, rdx
    rcx = v15754;

    // 0x140ce4248: sub rdx, rcx
    rdx = v15750;

    // 0x140ce4255: add rsi, rdx
    rsi = v15776;

    // 0x140ce425c: sub rdx, rsi
    rdx = v15768;

    // 0x140ce4269: add rdi, rdx
    rdi = v15798;

    // 0x140ce426c: imul rdi, qword ptr [rbp - 0x90]
    rdi = v15800;

    // 0x140ce4284: imul r8, r14
    r8 = t291;

    // 0x140ce4288: add rax, r9
    rax = v15414;

    // 0x140ce428b: add rax, rcx
    rax = v15834;

    // 0x140ce428e: add rax, rsi
    rax = v15842;

    // 0x140ce4294: add rax, r8
    rax = t292;

    // 0x140ce42a1: add rcx, rax
    rcx = t293;

    // 0x140ce42a4: add rcx, qword ptr [rbp - 0x58]
    rcx = t294;

    // 0x140ce42af: pop rbp
    rbp = v2057;

    // 0x14048b4e9: mov rsp, r12
    rsp = v14541;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14556;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14569;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v14582;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v14603;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14765;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v15122;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v15331;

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
    rdx = v15395;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v15918;

    // 0x1401b0df3: mov r8, rcx
    r8 = v15918;

    // 0x1401b0df6: imul r8, rax
    r8 = t295;

    // 0x1401b0dfa: mov r14, r8
    r14 = v16070;

    // 0x1401b0dfd: shr r14, 0x20
    r14 = t296;

    // 0x1401b0e01: mov rcx, r8
    rcx = v16070;

    // 0x1401b0e04: shr rcx, 0x3c
    rcx = t297;

    // 0x1401b0e08: mov r15, r14
    r15 = v16076;

    // 0x1401b0e0b: shr r15, cl
    r15 = t298;

    // 0x1401b0fb1: pop rbx
    rbx = v15968;

    // 0x1401b0fb2: pop rdi
    rdi = v15970;

    // 0x1401b0fb3: pop rsi
    rsi = v15938;

    // 0x1401b0fb4: pop r14
    r14 = v15930;

    // 0x1401b0fb6: pop r15
    r15 = v15954;

    // 0x14038d0ae: pop rax
    rax = v16066;

    // 0x14038d0c9: pop rax
    rax = v16356;

    // 0x14038d18b: pop rbx
    rbx = v16118;

    // 0x14038d18c: pop rax
    rax = v16403;

    // 0x141148e67: mov rax, qword ptr [r12]
    rax = v16752;

    // 0x1408cf47a: mov rbp, rsp
    rbp = v16845;

    // 0x1408cf47d: sub rsp, 0x2b0
    rsp = 0x7fff001feb80;

    // 0x1408cf484: mov rax, qword ptr [r12]
    rax = v16785;

    // 0x1408cf48f: mov rax, qword ptr [r12 + 8]
    rax = v16085;

    // 0x1408cf49b: mov rax, qword ptr [r12 + 0x30]
    rax = v16070;

    // 0x1408cf4a7: mov r9, qword ptr [r12 + 0x120]
    r9 = v15960;

    // 0x1408cf4af: mov r15, qword ptr [r12 + 0x198]
    r15 = v16806;

    // 0x1408cf4d6: mov rdi, rdx
    rdi = v16936;

    // 0x1408cf4f2: mov r10, rdx
    r10 = v16968;

    // 0x1408cf4fc: mov rdx, r14
    rdx = v16972;

    // 0x1408cf4ff: sub rdx, r9
    rdx = t299;

    // 0x1408cf502: mov rcx, rdx
    rcx = v16976;

    // 0x1408cf505: mov r11, rdx
    r11 = v16976;

    // 0x1408cf508: sub rcx, rax
    rcx = t300;

    // 0x1408cf515: add rdx, rcx
    rdx = t301;

    // 0x1408cf518: mov rcx, qword ptr [r12 + 0x48]
    rcx = v15928;

    // 0x1408cf524: imul rdx, r10
    rdx = v16998;

    // 0x1408cf528: add rax, r9
    rax = t302;

    // 0x1408cf532: add rax, rdx
    rax = t303;

    // 0x1408cf53c: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v16465;

    // 0x1408cf54b: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v15948;

    // 0x1408cf55a: mov r13, qword ptr [r12 + 0xf0]
    r13 = v16481;

    // 0x1408cf562: mov rcx, qword ptr [r12 + 0x128]
    rcx = v15962;

    // 0x1408cf571: mov rcx, qword ptr [r12 + 0x150]
    rcx = v16478;

    // 0x1408cf580: mov rcx, qword ptr [r12 + 0x158]
    rcx = v16121;

    // 0x1408cf58f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v15974;

    // 0x1408cf59e: mov r8, qword ptr [r12 + 0xa8]
    r8 = v16390;

    // 0x1408cf5b0: movzx esi, byte ptr [rcx + rax]
    rsi = t304;

    // 0x1408cf5cf: mov rcx, r11
    rcx = v16986;

    // 0x1408cf5d2: sub rcx, rax
    rcx = t305;

    // 0x1408cf5df: add rdx, rcx
    rdx = t306;

    // 0x1408cf5e9: imul rdx, r10
    rdx = v17191;

    // 0x1408cf5ed: add rax, r9
    rax = t307;

    // 0x1408cf5f0: add rax, rdx
    rax = t308;

    // 0x1408cf60e: mov rcx, r11
    rcx = v16986;

    // 0x1408cf611: sub rcx, rax
    rcx = t309;

    // 0x1408cf61e: add rdx, rcx
    rdx = t310;

    // 0x1408cf621: imul rdx, r10
    rdx = v17257;

    // 0x1408cf625: add rax, r9
    rax = t311;

    // 0x1408cf628: add rax, rdx
    rax = t312;

    // 0x1408cf638: mov rsi, r14
    rsi = v16972;

    // 0x1408cf6a6: mov rax, qword ptr [rsi + rax]
    rax = v11152;

    // 0x1408cf6b1: or rdi, r8
    rdi = v17400;

    // 0x1408cf6b4: imul rdx, rdi
    rdx = v17306;

    // 0x1408cf6c5: mov eax, dword ptr [rax + rdx]
    rax = t313;

    // 0x1408cf6d9: mov rdx, r14
    rdx = v16972;

    // 0x1408cf6ec: imul rcx, rdi
    rcx = v17484;

    // 0x1408cf700: mov rsi, r14
    rsi = v16972;

    // 0x1408cf713: imul rax, rdi
    rax = v17525;

    // 0x1408cf72b: mov rsi, r14
    rsi = v16972;

    // 0x1408cf73e: imul rax, rdi
    rax = v17577;

    // 0x1408cf756: mov rsi, r14
    rsi = v16972;

    // 0x1408cf769: imul rax, rdi
    rax = v17629;

    // 0x1408cf784: mov rsi, r14
    rsi = v16972;

    // 0x1408cf797: imul rax, rdi
    rax = v17681;

    // 0x1408cf7b2: mov r8, r15
    r8 = v16908;

    // 0x1408cf7d0: mov rsi, r14
    rsi = v16972;

    // 0x1408cf7d3: mov r15, r13
    r15 = v17087;

    // 0x1408cf7d9: imul rsi, rdi
    rsi = v17759;

    // 0x1408cf7e4: mov r13, rdi
    r13 = v17428;

    // 0x1408cf7fd: mov rax, r15
    rax = v17757;

    // 0x1408cf810: mov r12, rax
    r12 = v17815;

    // 0x1408cf826: mov rax, r15
    rax = v17757;

    // 0x1408cf83e: mov rdx, rax
    rdx = v17885;

    // 0x1408cf852: mov eax, dword ptr [rdi + rcx]
    rax = t314;

    // 0x1408cf875: mov rax, r15
    rax = v17757;

    // 0x1408cf883: mov rbx, rax
    rbx = v17991;

    // 0x1408cf89f: mov r9, r13
    r9 = v17782;

    // 0x1408cf8a6: imul r14, r13
    r14 = v18047;

    // 0x1408cf8de: mov rdi, rsi
    rdi = v18133;

    // 0x1408cf92d: mov r14, qword ptr [rbp - 0xc8]
    r14 = v17944;

    // 0x1408cf934: mov r8d, r14d
    r8 = t314;

    // 0x1408cf937: mov r10, qword ptr [rbp - 0x68]
    r10 = v17450;

    // 0x1408cf93b: and r8d, r10d
    r8 = t315;

    // 0x1408cf93e: lea edi, [r14 + r10]
    rdi = t316;

    // 0x1408cf94c: mov eax, edi
    rax = t316;

    // 0x1408cf94e: sub eax, r8d
    rax = t317;

    // 0x1408cf951: sub eax, r8d
    rax = t318;

    // 0x1408cf95e: imul rcx, r9
    rcx = v18342;

    // 0x1408cf96f: mov r11, r10
    r11 = v18289;

    // 0x1408cf972: and r10d, r9d
    r10 = t319;

    // 0x1408cf975: and edi, r9d
    rdi = t320;

    // 0x1408cf978: mov r13d, eax
    r13 = t318;

    // 0x1408cf97b: and r13d, r9d
    r13 = t321;

    // 0x1408cf983: lea ecx, [rax + rsi]
    rcx = t322;

    // 0x1408cf986: mov rdx, rax
    rdx = v18332;

    // 0x1408cf98f: and ecx, r9d
    rcx = t323;

    // 0x1408cf992: shr r14d, 0x14
    r14 = t324;

    // 0x1408cf99d: shr r11d, 0x14
    r11 = t325;

    // 0x1408cf9a8: mov eax, r8d
    rax = t315;

    // 0x1408cf9ab: shr eax, 0x13
    rax = t326;

    // 0x1408cf9b1: lea r9d, [r14 + r11]
    r9 = t327;

    // 0x1408cf9b9: sub r9d, eax
    r9 = t328;

    // 0x1408cf9c1: seta al
    rax = t329;

    // 0x1408cf9cb: add r9d, eax
    r9 = t330;

    // 0x1408cf9d4: seta r10b
    r10 = t331;

    // 0x1408cf9df: sub r9d, r10d
    r9 = t332;

    // 0x1408cf9e2: mov edi, r13d
    rdi = t321;

    // 0x1408cf9e9: shr edi, 0x13
    rdi = t333;

    // 0x1408cf9ec: lea r10d, [r9 + r9]
    r10 = t334;

    // 0x1408cf9f0: and r10d, 0xab4
    r10 = t335;

    // 0x1408cf9fe: and esi, edx
    rsi = t336;

    // 0x1408cfa00: add esi, esi
    rsi = t337;

    // 0x1408cfa02: neg esi
    rsi = t338;

    // 0x1408cfa04: add esi, edx
    rsi = t339;

    // 0x1408cfa06: add esi, 0x79c44
    rsi = t340;

    // 0x1408cfa13: mov r11d, esi
    r11 = t340;

    // 0x1408cfa1b: and r11d, eax
    r11 = t341;

    // 0x1408cfa2a: seta sil
    rsi = t342;

    // 0x1408cfa2e: or esi, r10d
    rsi = t343;

    // 0x1408cfa34: lea eax, [rdi + r9*2]
    rax = t344;

    // 0x1408cfa3e: adc r9w, 0
    r9 = t345;

    // 0x1408cfa43: sub r9d, esi
    r9 = t346;

    // 0x1408cfa46: shl r9d, 0x14
    r9 = t347;

    // 0x1408cfa5f: mov rdi, rcx
    rdi = v18761;

    // 0x1408cfa76: mov rcx, qword ptr [rbp - 0x20]
    rcx = v17885;

    // 0x1408cfaa5: mov rax, qword ptr [rbp - 0x60]
    rax = v17537;

    // 0x1408cfaa9: mov r10d, dword ptr [rdx + rax]
    r10 = t348;

    // 0x1408cfabe: mov rsi, rdi
    rsi = v18897;

    // 0x1408cfb0e: mov r14, rdi
    r14 = v18999;

    // 0x1408cfb18: mov rax, r10
    rax = v18876;

    // 0x1408cfb1b: mov ecx, eax
    rcx = t348;

    // 0x1408cfb1d: mov rdi, r11
    rdi = v19007;

    // 0x1408cfb20: and ecx, edi
    rcx = t349;

    // 0x1408cfb22: add ecx, ecx
    rcx = t350;

    // 0x1408cfb24: add r11d, r10d
    r11 = t351;

    // 0x1408cfb27: mov r13, rdi
    r13 = v19026;

    // 0x1408cfb31: mov r10d, r11d
    r10 = t351;

    // 0x1408cfb34: sub r11d, ecx
    r11 = t352;

    // 0x1408cfb41: imul rcx, qword ptr [rbp - 0x48]
    rcx = v19080;

    // 0x1408cfb5c: and r10d, ecx
    r10 = t353;

    // 0x1408cfb5f: mov ecx, r11d
    rcx = t352;

    // 0x1408cfb62: and ecx, 0x266bd
    rcx = t354;

    // 0x1408cfb68: add ecx, ecx
    rcx = t355;

    // 0x1408cfb6a: neg ecx
    rcx = t356;

    // 0x1408cfb6c: add ecx, r11d
    rcx = t357;

    // 0x1408cfb6f: add ecx, 0xa66bd
    rcx = t358;

    // 0x1408cfb79: lea r13d, [r11 + 0xa66bd]
    r13 = t359;

    // 0x1408cfb80: mov ecx, r11d
    rcx = t352;

    // 0x1408cfb89: and ecx, r9d
    rcx = t360;

    // 0x1408cfb8c: and r13d, r9d
    r13 = t361;

    // 0x1408cfb8f: mov r11d, eax
    r11 = t348;

    // 0x1408cfb92: mov r9, rax
    r9 = v19022;

    // 0x1408cfb9c: shr r11d, 0x14
    r11 = t362;

    // 0x1408cfba7: adc r11w, 0
    r11 = t363;

    // 0x1408cfbaf: sbb r11w, 0
    r11 = t364;

    // 0x1408cfbb4: mov r10, r15
    r10 = v17757;

    // 0x1408cfc18: mov edx, r9d
    rdx = t348;

    // 0x1408cfc1b: shr edx, 0x13
    rdx = t365;

    // 0x1408cfc30: and eax, edx
    rax = t366;

    // 0x1408cfc35: sub esi, eax
    rsi = t367;

    // 0x1408cfc37: mov eax, ecx
    rax = t360;

    // 0x1408cfc39: shr eax, 0x13
    rax = t368;

    // 0x1408cfc3c: lea edx, [rsi + r11]
    rdx = t369;

    // 0x1408cfc40: lea eax, [rax + rdx*2]
    rax = t370;

    // 0x1408cfc43: and eax, 0x237
    rax = t371;

    // 0x1408cfc48: mov r9, qword ptr [rbp - 0x60]
    r9 = v19169;

    // 0x1408cfc51: and r9d, edx
    r9 = t372;

    // 0x1408cfc5b: adc ax, 0
    rax = t373;

    // 0x1408cfc6c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v17589;

    // 0x1408cfc70: mov ebx, dword ptr [rcx + rdx]
    rbx = t374;

    // 0x1408cfc7d: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v17641;

    // 0x1408cfc84: mov r8d, dword ptr [rcx + rdi]
    r8 = t375;

    // 0x1408cfc88: adc si, r11w
    rsi = t376;

    // 0x1408cfc8c: sub esi, eax
    rsi = t377;

    // 0x1408cfc8e: shl esi, 0x14
    rsi = t378;

    // 0x1408cfcaf: mov r15, qword ptr [rbp - 0x10]
    r15 = v17848;

    // 0x1408cfcb7: mov rsi, rcx
    rsi = v19648;

    // 0x1408cfccf: mov r13, qword ptr [rbp - 0x20]
    r13 = v17885;

    // 0x1408cfd10: mov eax, r8d
    rax = t375;

    // 0x1408cfd13: and eax, ebx
    rax = t379;

    // 0x1408cfd15: add eax, eax
    rax = t380;

    // 0x1408cfd17: lea esi, [r8 + rbx]
    rsi = t381;

    // 0x1408cfd1b: mov ecx, esi
    rcx = t381;

    // 0x1408cfd1d: sub esi, eax
    rsi = t382;

    // 0x1408cfd29: imul rax, qword ptr [rbp - 0x48]
    rax = v19817;

    // 0x1408cfd35: mov eax, r8d
    rax = t375;

    // 0x1408cfd38: mov r12, r8
    r12 = v19569;

    // 0x1408cfd47: and eax, edx
    rax = t383;

    // 0x1408cfd49: mov r10d, eax
    r10 = t383;

    // 0x1408cfd4f: and ecx, edx
    rcx = t384;

    // 0x1408cfd5c: mov edi, esi
    rdi = t382;

    // 0x1408cfd5e: and edi, eax
    rdi = t385;

    // 0x1408cfd60: add edi, edi
    rdi = t386;

    // 0x1408cfd62: add eax, esi
    rax = t387;

    // 0x1408cfd64: neg edi
    rdi = t388;

    // 0x1408cfd66: lea r8d, [rsi + rdi]
    r8 = t389;

    // 0x1408cfd6a: add r8d, 0x2af5f
    r8 = t390;

    // 0x1408cfd71: and esi, r11d
    rsi = t391;

    // 0x1408cfd74: and eax, r11d
    rax = t392;

    // 0x1408cfd77: mov r9d, ebx
    r9 = t374;

    // 0x1408cfd81: shr r9d, 0x14
    r9 = t393;

    // 0x1408cfd8c: mov edx, r12d
    rdx = t375;

    // 0x1408cfd8f: shr edx, 0x14
    rdx = t394;

    // 0x1408cfd92: mov r14d, edx
    r14 = t394;

    // 0x1408cfd9b: mov edi, r12d
    rdi = t375;

    // 0x1408cfd9e: shr edi, 0x13
    rdi = t395;

    // 0x1408cfda7: mov edx, ebx
    rdx = t374;

    // 0x1408cfda9: shr edx, 0x13
    rdx = t396;

    // 0x1408cfdaf: and edi, edx
    rdi = t397;

    // 0x1408cfdb3: adc di, 0
    rdi = t398;

    // 0x1408cfdba: mov r10d, r14d
    r10 = t394;

    // 0x1408cfdbd: adc r10w, r9w
    r10 = t399;

    // 0x1408cfdc1: sub r10d, edi
    r10 = t400;

    // 0x1408cfdc4: mov ecx, r10d
    rcx = t400;

    // 0x1408cfdc7: and ecx, 0x332
    rcx = t401;

    // 0x1408cfdcd: and r8d, r11d
    r8 = t402;

    // 0x1408cfddc: seta dil
    rdi = t403;

    // 0x1408cfdec: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v17693;

    // 0x1408cfdf3: mov r14d, dword ptr [rax + rdx]
    r14 = t404;

    // 0x1408cfdf7: lea eax, [rdi + rcx*2]
    rax = t405;

    // 0x1408cfdfa: adc r10w, 0
    r10 = t406;

    // 0x1408cfdff: sub r10d, eax
    r10 = t407;

    // 0x1408cfe02: shl r10d, 0x14
    r10 = t408;

    // 0x1408cfe0d: mov r9, qword ptr [rbp - 0x70]
    r9 = v17757;

    // 0x1408cfe28: mov rsi, rcx
    rsi = v20213;

    // 0x1408cfe64: mov rdx, qword ptr [rbp - 8]
    rdx = v17991;

    // 0x1408cfe79: mov r8, rdi
    r8 = v20329;

    // 0x1408cfe83: mov r12, qword ptr [rbp - 0x140]
    r12 = v17115;

    // 0x1408cfe8a: shr r12, 2
    r12 = t409;

    // 0x1408cfe8e: mov rax, qword ptr [rbp - 0xb8]
    rax = v16908;

    // 0x1408cfea3: imul r12d, ecx
    r12 = t410;

    // 0x1408cfea7: mov edi, r14d
    rdi = t404;

    // 0x1408cfeaa: and edi, r12d
    rdi = t411;

    // 0x1408cfead: add edi, edi
    rdi = t412;

    // 0x1408cfeaf: lea esi, [r14 + r12]
    rsi = t413;

    // 0x1408cfeb3: mov r11, r14
    r11 = v20142;

    // 0x1408cfeb6: mov ecx, esi
    rcx = t413;

    // 0x1408cfeb8: sub esi, edi
    rsi = t414;

    // 0x1408cfeba: mov eax, r11d
    rax = t404;

    // 0x1408cfebd: shr eax, 0x14
    rax = t415;

    // 0x1408cfec0: mov r10, rax
    r10 = v20420;

    // 0x1408cfec7: mov r14d, r12d
    r14 = t410;

    // 0x1408cfeca: shr r14d, 0x14
    r14 = t416;

    // 0x1408cfece: mov edi, r11d
    rdi = t404;

    // 0x1408cfed8: shr edi, 0x13
    rdi = t417;

    // 0x1408cfee1: mov eax, r12d
    rax = t410;

    // 0x1408cfee4: shr eax, 0x13
    rax = t418;

    // 0x1408cfeed: and edi, eax
    rdi = t419;

    // 0x1408cfeef: lea r13d, [r10 + r14]
    r13 = t420;

    // 0x1408cfef3: sub r13d, edi
    r13 = t421;

    // 0x1408cff00: imul rdi, qword ptr [rbp - 0x48]
    rdi = v20517;

    // 0x1408cff0c: mov eax, r11d
    rax = t404;

    // 0x1408cff15: and eax, r8d
    rax = t422;

    // 0x1408cff1e: mov edi, r12d
    rdi = t410;

    // 0x1408cff21: and edi, r8d
    rdi = t423;

    // 0x1408cff24: and ecx, r8d
    rcx = t424;

    // 0x1408cff32: mov r10d, esi
    r10 = t414;

    // 0x1408cff35: and r10d, r8d
    r10 = t425;

    // 0x1408cff38: add r8d, esi
    r8 = t426;

    // 0x1408cff3b: mov r11d, esi
    r11 = t414;

    // 0x1408cff3e: and r11d, eax
    r11 = t427;

    // 0x1408cff41: add r10d, r10d
    r10 = t428;

    // 0x1408cff44: and r8d, eax
    r8 = t429;

    // 0x1408cff47: neg r10d
    r10 = t430;

    // 0x1408cff4c: adc r13w, 0
    r13 = t431;

    // 0x1408cff51: lea edi, [rsi + r10]
    rdi = t432;

    // 0x1408cff55: add edi, 0x74ece
    rdi = t433;

    // 0x1408cff5e: sbb r13w, 0
    r13 = t434;

    // 0x1408cff63: mov ecx, r13d
    rcx = t435;

    // 0x1408cff66: and ecx, 0x1e3
    rcx = t436;

    // 0x1408cff6c: and edi, eax
    rdi = t437;

    // 0x1408cff7a: seta sil
    rsi = t438;

    // 0x1408cff81: lea ecx, [rsi + rcx*2]
    rcx = t439;

    // 0x1408cff84: adc r13w, 0
    r13 = t440;

    // 0x1408cff89: sub r13d, ecx
    r13 = t441;

    // 0x1408cff8c: shl r13d, 0x14
    r13 = t442;

    // 0x1408cff9b: mov r15, r9
    r15 = v20183;

    // 0x1408cffaf: mov r11, qword ptr [rbp - 0x10]
    r11 = v17848;

    // 0x1408cffb7: mov rdi, rsi
    rdi = v20806;

    // 0x1408cffcf: mov rbx, qword ptr [rbp - 0x20]
    rbx = v17885;

    // 0x1408d0001: mov rdi, r8
    rdi = v20880;

    // 0x1408d0013: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v17334;

    // 0x1408d0023: mov r8, qword ptr [rbp - 0xb0]
    r8 = v16970;

    // 0x1408d002a: imul rdi, r8
    rdi = v20944;

    // 0x1408d0038: mov rax, qword ptr [rbp - 0xb8]
    rax = v16908;

    // 0x1408d0049: mov r9, qword ptr [rbp - 0x38]
    r9 = v17316;

    // 0x1408d0050: mov r10, rdi
    r10 = v20954;

    // 0x1408d0063: mov r13, qword ptr [rbp - 0xe0]
    r13 = v17400;

    // 0x1408d006a: imul rdi, r13
    rdi = v21002;

    // 0x1408d007e: mov rsi, rax
    rsi = v20960;

    // 0x1408d00a2: imul rcx, r9
    rcx = v21066;

    // 0x1408d00ba: mov rdi, rsi
    rdi = v21033;

    // 0x1408d00cd: mov r9, rdi
    r9 = v21115;

    // 0x1408d00d0: mov r10, qword ptr [rbp - 0x180]
    r10 = v17061;

    // 0x1408d00ea: imul rdi, r8
    rdi = v21155;

    // 0x1408d0121: imul r8, r13
    r8 = v21194;

    // 0x1408d0145: mov rsi, r11
    rsi = v21279;

    // 0x1408d019e: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v18400;

    // 0x1408d01a5: mov esi, ecx
    rsi = t318;

    // 0x1408d01a7: mov r15, qword ptr [rbp - 0x110]
    r15 = v19562;

    // 0x1408d01ae: and esi, r15d
    rsi = t443;

    // 0x1408d01b1: add esi, esi
    rsi = t444;

    // 0x1408d01b3: add ecx, r15d
    rcx = t445;

    // 0x1408d01bc: sub ecx, esi
    rcx = t446;

    // 0x1408d01be: mov rax, qword ptr [rbp - 0x98]
    rax = v18292;

    // 0x1408d01c5: lea r9d, [rsi + rax*2]
    r9 = t447;

    // 0x1408d01c9: mov edi, dword ptr [rbp - 0x4c]
    rdi = t316;

    // 0x1408d01cc: mov r8d, edi
    r8 = t316;

    // 0x1408d01cf: sub r8d, r9d
    r8 = t448;

    // 0x1408d01d2: mov r13, qword ptr [rbp - 0xa8]
    r13 = v20404;

    // 0x1408d01d9: add r8d, r15d
    r8 = t449;

    // 0x1408d01dc: add r8d, r13d
    r8 = t450;

    // 0x1408d01df: mov rdx, qword ptr [rbp - 0x120]
    rdx = v19022;

    // 0x1408d01e6: lea r10d, [rdx + r15]
    r10 = t451;

    // 0x1408d01ea: add r10d, edi
    r10 = t452;

    // 0x1408d01ed: add r10d, r13d
    r10 = t453;

    // 0x1408d01f0: mov rbx, qword ptr [rbp - 0x118]
    rbx = v19569;

    // 0x1408d01f7: lea esi, [r10 + rbx]
    rsi = t454;

    // 0x1408d01fb: mov rdi, qword ptr [rbp - 0x88]
    rdi = v18999;

    // 0x1408d0202: add edi, esi
    rdi = t455;

    // 0x1408d0204: mov r11d, ecx
    r11 = t446;

    // 0x1408d020b: and ecx, r13d
    rcx = t456;

    // 0x1408d020e: add ecx, ecx
    rcx = t457;

    // 0x1408d0217: sub r8d, ecx
    r8 = t458;

    // 0x1408d021a: mov r11d, r8d
    r11 = t458;

    // 0x1408d021d: and r8d, edx
    r8 = t459;

    // 0x1408d0220: add r8d, r8d
    r8 = t460;

    // 0x1408d0223: sub r10d, r9d
    r10 = t461;

    // 0x1408d0226: sub r10d, ecx
    r10 = t462;

    // 0x1408d0230: sub r10d, r8d
    r10 = t463;

    // 0x1408d0233: mov eax, r10d
    rax = t463;

    // 0x1408d023d: and r10d, ebx
    r10 = t464;

    // 0x1408d0240: mov rax, rbx
    rax = v21526;

    // 0x1408d0243: add r10d, r10d
    r10 = t465;

    // 0x1408d0246: sub esi, r9d
    rsi = t466;

    // 0x1408d0249: sub esi, ecx
    rsi = t467;

    // 0x1408d024b: sub esi, r8d
    rsi = t468;

    // 0x1408d0251: sub esi, r10d
    rsi = t469;

    // 0x1408d0254: mov ebx, esi
    rbx = t469;

    // 0x1408d025a: and esi, dword ptr [rbp - 0x90]
    rsi = t470;

    // 0x1408d0260: mov rbx, qword ptr [rbp - 0x138]
    rbx = v18970;

    // 0x1408d0267: sub ebx, r9d
    rbx = t471;

    // 0x1408d026a: add ebx, edi
    rbx = t472;

    // 0x1408d026c: sub ebx, ecx
    rbx = t473;

    // 0x1408d026e: sub ebx, r8d
    rbx = t474;

    // 0x1408d0271: sub ebx, r10d
    rbx = t475;

    // 0x1408d0274: add esi, esi
    rsi = t476;

    // 0x1408d0276: lea ecx, [rbx + r12]
    rcx = t477;

    // 0x1408d027a: sub ecx, esi
    rcx = t478;

    // 0x1408d0282: sub ebx, esi
    rbx = t479;

    // 0x1408d0284: mov esi, ebx
    rsi = t479;

    // 0x1408d028a: and ebx, r12d
    rbx = t480;

    // 0x1408d028d: add ebx, ebx
    rbx = t481;

    // 0x1408d0295: sub ecx, ebx
    rcx = t482;

    // 0x1408d029e: shr edx, 0x1d
    rdx = t483;

    // 0x1408d02a1: mov rdi, qword ptr [rbp - 0x68]
    rdi = v17450;

    // 0x1408d02a5: shr edi, 0x1d
    rdi = t484;

    // 0x1408d02a8: shr eax, 0x1d
    rax = t485;

    // 0x1408d02ab: mov r8, qword ptr [rbp - 0xc8]
    r8 = v17944;

    // 0x1408d02b2: shr r8d, 0x1d
    r8 = t486;

    // 0x1408d02b6: lea ecx, [r8 + rdi]
    rcx = t487;

    // 0x1408d02ba: lea esi, [rdx + rax]
    rsi = t488;

    // 0x1408d02bd: add sil, cl
    rsi = t489;

    // 0x1408d02c0: mov r9d, r8d
    r9 = t486;

    // 0x1408d02c3: and r9d, edi
    r9 = t490;

    // 0x1408d02c6: add r9b, r9b
    r9 = t491;

    // 0x1408d02c9: sub cl, r9b
    rcx = t492;

    // 0x1408d02cc: and cl, al
    rcx = t493;

    // 0x1408d02ce: add cl, cl
    rcx = t494;

    // 0x1408d02d0: add cl, r9b
    rcx = t495;

    // 0x1408d02d3: add al, r8b
    rax = t496;

    // 0x1408d02d6: sub dil, cl
    rdi = t497;

    // 0x1408d02d9: add al, dil
    rax = t498;

    // 0x1408d02dc: and al, dl
    rax = t499;

    // 0x1408d02de: mov rdx, rax
    rdx = v22001;

    // 0x1408d02e1: mov r8, r15
    r8 = v21421;

    // 0x1408d02e4: shr r8d, 0x1d
    r8 = t500;

    // 0x1408d02e8: mov edi, r13d
    rdi = t404;

    // 0x1408d02eb: shr edi, 0x1d
    rdi = t501;

    // 0x1408d02ee: lea r9d, [r8 + rdi]
    r9 = t502;

    // 0x1408d02f2: mov rax, r8
    rax = v22013;

    // 0x1408d02f5: add r9b, sil
    r9 = t503;

    // 0x1408d02f8: add dl, dl
    rdx = t504;

    // 0x1408d02fa: sub sil, cl
    rsi = t505;

    // 0x1408d0300: mov r8d, esi
    r8 = t506;

    // 0x1408d0312: mov rax, qword ptr [rbp - 0x18]
    rax = v19413;

    // 0x1408d0324: add dil, r9b
    rdi = t507;

    // 0x1408d032a: sub r9b, cl
    r9 = t508;

    // 0x1408d0330: lea r15d, [r8 + rsi]
    r15 = t509;

    // 0x1408d033d: shr r12d, 0x1d
    r12 = t510;

    // 0x1408d034a: sub r12b, cl
    r12 = t511;

    // 0x1408d034d: add dil, r12b
    rdi = t512;

    // 0x1408d0362: mov eax, edi
    rax = t513;

    // 0x1408d0379: imul rax, qword ptr [rbp - 0x48]
    rax = v22311;

    // 0x1408d038a: mov r8d, dword ptr [rbp - 0x108]
    r8 = t445;

    // 0x1408d0391: and r8d, eax
    r8 = t514;

    // 0x1408d0394: mov rcx, qword ptr [rbp - 0x10]
    rcx = v21542;

    // 0x1408d0398: and ecx, eax
    rcx = t515;

    // 0x1408d039e: mov r15d, dword ptr [rbp - 0x150]
    r15 = t450;

    // 0x1408d03a5: and r15d, eax
    r15 = t516;

    // 0x1408d03a8: and r11d, eax
    r11 = t517;

    // 0x1408d03b2: mov r12d, dword ptr [rbp - 0x14c]
    r12 = t462;

    // 0x1408d03b9: and r12d, eax
    r12 = t518;

    // 0x1408d03bc: mov r11, qword ptr [rbp - 0x190]
    r11 = v21641;

    // 0x1408d03c3: and r11d, eax
    r11 = t519;

    // 0x1408d03c6: mov r9d, dword ptr [rbp - 0x38]
    r9 = t468;

    // 0x1408d03ca: and r9d, eax
    r9 = t520;

    // 0x1408d03d1: mov rcx, qword ptr [rbp - 8]
    rcx = v21716;

    // 0x1408d03d5: and ecx, eax
    rcx = t521;

    // 0x1408d03e7: mov rcx, qword ptr [rbp - 0x20]
    rcx = v21821;

    // 0x1408d03eb: and ecx, eax
    rcx = t522;

    // 0x1408d03f1: mov rsi, qword ptr [rbp - 0x88]
    rsi = v21859;

    // 0x1408d03f8: mov ecx, esi
    rcx = t482;

    // 0x1408d03fa: and ecx, eax
    rcx = t523;

    // 0x1408d0407: lea eax, [rdi + 8]
    rax = t524;

    // 0x1408d040a: and al, 0x1f
    rax = t525;

    // 0x1408d0418: setne cl
    rcx = t526;

    // 0x1408d041e: sbb cl, 0
    rcx = t527;

    // 0x1408d0421: shl cl, 5
    rcx = t528;

    // 0x1408d0424: or cl, al
    rcx = t529;

    // 0x1408d0431: mov rcx, rsi
    rcx = v22499;

    // 0x1408d0434: mov eax, ecx
    rax = t482;

    // 0x1408d0436: and eax, edx
    rax = t530;

    // 0x1408d0438: add eax, eax
    rax = t531;

    // 0x1408d043f: lea ecx, [rsi + rdx]
    rcx = t532;

    // 0x1408d0442: mov edx, ecx
    rdx = t532;

    // 0x1408d0444: sub ecx, eax
    rcx = t533;

    // 0x1408d044d: mov r10d, dword ptr [rbp - 0x15c]
    r10 = t393;

    // 0x1408d0454: add r10d, dword ptr [rbp - 0x80]
    r10 = t534;

    // 0x1408d0458: mov rsi, qword ptr [rbp - 0x130]
    rsi = v18506;

    // 0x1408d045f: sub esi, dword ptr [rbp - 0x24]
    rsi = t535;

    // 0x1408d0462: and edx, ebx
    rdx = t536;

    // 0x1408d0467: mov rax, qword ptr [rbp - 0x30]
    rax = v19227;

    // 0x1408d046b: add eax, dword ptr [rbp - 0x58]
    rax = t537;

    // 0x1408d046e: add eax, r10d
    rax = t538;

    // 0x1408d0471: add eax, esi
    rax = t539;

    // 0x1408d0483: seta bl
    rbx = t540;

    // 0x1408d048f: mov edx, r15d
    rdx = t516;

    // 0x1408d0492: seta cl
    rcx = t541;

    // 0x1408d0495: mov edi, ecx
    rdi = t542;

    // 0x1408d049a: mov r15, qword ptr [rbp - 0x10]
    r15 = v22349;

    // 0x1408d04a1: seta r13b
    r13 = t543;

    // 0x1408d04a5: mov r8d, dword ptr [rbp - 0x40]
    r8 = t396;

    // 0x1408d04a9: and r8d, dword ptr [rbp - 0x128]
    r8 = t544;

    // 0x1408d04b2: mov rcx, qword ptr [rbp - 0x108]
    rcx = v22378;

    // 0x1408d04bc: seta al
    rax = t545;

    // 0x1408d04ca: seta al
    rax = t546;

    // 0x1408d04cd: mov edx, eax
    rdx = t547;

    // 0x1408d04cf: add esi, r10d
    rsi = t548;

    // 0x1408d04d2: shr r15d, 0x13
    r15 = t549;

    // 0x1408d04d6: add esi, ebx
    rsi = t550;

    // 0x1408d04d8: mov r10d, dword ptr [rbp - 0xd8]
    r10 = t551;

    // 0x1408d04df: sub esi, r10d
    rsi = t552;

    // 0x1408d04e2: mov eax, esi
    rax = t552;

    // 0x1408d04e4: sub eax, r13d
    rax = t553;

    // 0x1408d04e7: sub eax, r8d
    rax = t554;

    // 0x1408d04ea: lea eax, [r15 + rax*2]
    rax = t555;

    // 0x1408d04ee: and eax, dword ptr [rbp - 0x158]
    rax = t556;

    // 0x1408d04f4: mov r15d, eax
    r15 = t556;

    // 0x1408d04fd: seta al
    rax = t557;

    // 0x1408d050c: seta r9b
    r9 = t558;

    // 0x1408d0510: mov rax, rsi
    rax = v22877;

    // 0x1408d0513: add eax, dword ptr [rbp - 0x58]
    rax = t559;

    // 0x1408d0516: shr ecx, 0x13
    rcx = t560;

    // 0x1408d051c: add eax, edi
    rax = t561;

    // 0x1408d051e: sub eax, r13d
    rax = t562;

    // 0x1408d0521: sub eax, r8d
    rax = t563;

    // 0x1408d0528: mov esi, edx
    rsi = t547;

    // 0x1408d052d: sub eax, edx
    rax = t564;

    // 0x1408d052f: sub eax, r15d
    rax = t565;

    // 0x1408d0532: mov r12d, r15d
    r12 = t556;

    // 0x1408d0535: lea eax, [rcx + rax*2]
    rax = t566;

    // 0x1408d0538: and eax, dword ptr [rbp - 0x78]
    rax = t567;

    // 0x1408d053b: mov r15d, eax
    r15 = t567;

    // 0x1408d0543: mov edx, dword ptr [rbp - 0x90]
    rdx = t568;

    // 0x1408d054f: seta al
    rax = t569;

    // 0x1408d0557: mov rcx, qword ptr [rbp - 8]
    rcx = v22436;

    // 0x1408d055e: seta al
    rax = t570;

    // 0x1408d0564: shr r11d, 0x13
    r11 = t571;

    // 0x1408d0568: mov rax, qword ptr [rbp - 0x30]
    rax = v22697;

    // 0x1408d056c: add eax, ebx
    rax = t572;

    // 0x1408d056e: sub eax, r10d
    rax = t573;

    // 0x1408d0571: add eax, edi
    rax = t574;

    // 0x1408d0573: sub eax, r13d
    rax = t575;

    // 0x1408d0576: sub eax, r8d
    rax = t576;

    // 0x1408d0579: mov r10, qword ptr [rbp - 0x128]
    r10 = v22814;

    // 0x1408d0580: add eax, r10d
    rax = t577;

    // 0x1408d0583: sub eax, esi
    rax = t578;

    // 0x1408d0585: sub eax, r12d
    rax = t579;

    // 0x1408d0588: mov r8d, r12d
    r8 = t556;

    // 0x1408d058f: sub eax, r9d
    rax = t580;

    // 0x1408d0592: sub eax, r15d
    rax = t581;

    // 0x1408d0595: lea eax, [r11 + rax*2]
    rax = t582;

    // 0x1408d0599: and eax, dword ptr [rbp - 0x164]
    rax = t583;

    // 0x1408d059f: mov r15d, eax
    r15 = t583;

    // 0x1408d05aa: seta al
    rax = t584;

    // 0x1408d05b0: shr ecx, 0x13
    rcx = t585;

    // 0x1408d05b7: add r14d, dword ptr [rbp - 0x18]
    r14 = t586;

    // 0x1408d05bb: add r14d, ebx
    r14 = t587;

    // 0x1408d05be: mov eax, ebx
    rax = t588;

    // 0x1408d05c0: mov esi, dword ptr [rbp - 0xd8]
    rsi = t589;

    // 0x1408d05c6: sub eax, esi
    rax = t590;

    // 0x1408d05c8: mov edi, dword ptr [rbp - 0xa0]
    rdi = t591;

    // 0x1408d05ce: add eax, edi
    rax = t592;

    // 0x1408d05d0: add eax, dword ptr [rbp - 0x24]
    rax = t593;

    // 0x1408d05d3: sub eax, r13d
    rax = t594;

    // 0x1408d05d6: mov r12d, dword ptr [rbp - 0x40]
    r12 = t544;

    // 0x1408d05da: sub eax, r12d
    rax = t595;

    // 0x1408d05dd: mov r11, r10
    r11 = v23176;

    // 0x1408d05e0: lea edx, [r10 + rax]
    rdx = t596;

    // 0x1408d05e4: mov ebx, dword ptr [rbp - 0x7c]
    rbx = t547;

    // 0x1408d05e7: sub edx, ebx
    rdx = t597;

    // 0x1408d05e9: sub edx, r8d
    rdx = t598;

    // 0x1408d05ec: mov r10d, dword ptr [rbp - 0x130]
    r10 = t599;

    // 0x1408d05f3: add edx, r10d
    rdx = t600;

    // 0x1408d05f6: sub edx, r9d
    rdx = t601;

    // 0x1408d05f9: mov r9d, dword ptr [rbp - 0x78]
    r9 = t567;

    // 0x1408d05fd: sub edx, r9d
    rdx = t602;

    // 0x1408d0600: mov ecx, dword ptr [rbp - 0x10]
    rcx = t603;

    // 0x1408d0603: sub edx, ecx
    rdx = t604;

    // 0x1408d0605: sub edx, r15d
    rdx = t605;

    // 0x1408d0608: mov r15, qword ptr [rbp - 8]
    r15 = v23277;

    // 0x1408d060c: lea r15d, [r15 + rdx*2]
    r15 = t606;

    // 0x1408d0610: and r15d, dword ptr [rbp - 0x16c]
    r15 = t607;

    // 0x1408d0617: sub r14d, esi
    r14 = t608;

    // 0x1408d061a: add r14d, edi
    r14 = t609;

    // 0x1408d061d: add r14d, dword ptr [rbp - 0x24]
    r14 = t610;

    // 0x1408d0621: sub r14d, r13d
    r14 = t611;

    // 0x1408d0624: sub r14d, r12d
    r14 = t612;

    // 0x1408d0627: add r14d, r11d
    r14 = t613;

    // 0x1408d062a: mov esi, ebx
    rsi = t547;

    // 0x1408d062c: sub r14d, ebx
    r14 = t614;

    // 0x1408d062f: sub r14d, r8d
    r14 = t615;

    // 0x1408d0632: mov r13d, r8d
    r13 = t556;

    // 0x1408d0635: add r14d, r10d
    r14 = t616;

    // 0x1408d0638: mov r12d, dword ptr [rbp - 0x74]
    r12 = t617;

    // 0x1408d063c: sub r14d, r12d
    r14 = t618;

    // 0x1408d063f: mov ebx, r9d
    rbx = t567;

    // 0x1408d0642: sub r14d, r9d
    r14 = t619;

    // 0x1408d0645: mov edx, dword ptr [rbp - 0x58]
    rdx = t620;

    // 0x1408d0648: add r14d, edx
    r14 = t621;

    // 0x1408d064b: sub r14d, ecx
    r14 = t622;

    // 0x1408d064e: mov r9d, dword ptr [rbp - 0x38]
    r9 = t583;

    // 0x1408d0652: sub r14d, r9d
    r14 = t623;

    // 0x1408d0655: mov edi, dword ptr [rbp - 0x98]
    rdi = t624;

    // 0x1408d065b: mov r8, qword ptr [rbp - 0x20]
    r8 = v22481;

    // 0x1408d0662: adc r14w, 0
    r14 = t625;

    // 0x1408d0667: mov rcx, qword ptr [rbp - 0x18]
    rcx = v19413;

    // 0x1408d066b: add ecx, r11d
    rcx = t626;

    // 0x1408d066e: add ecx, eax
    rcx = t627;

    // 0x1408d0670: sub ecx, esi
    rcx = t628;

    // 0x1408d0672: sub ecx, r13d
    rcx = t629;

    // 0x1408d0675: add ecx, r10d
    rcx = t630;

    // 0x1408d0678: sub ecx, r12d
    rcx = t631;

    // 0x1408d067b: sub ecx, ebx
    rcx = t632;

    // 0x1408d067d: add ecx, edx
    rcx = t633;

    // 0x1408d067f: sub ecx, dword ptr [rbp - 0x10]
    rcx = t634;

    // 0x1408d0682: sub ecx, r9d
    rcx = t635;

    // 0x1408d0685: mov eax, dword ptr [rbp - 0x30]
    rax = t636;

    // 0x1408d0688: sub r14d, eax
    r14 = t637;

    // 0x1408d068b: sub ecx, eax
    rcx = t638;

    // 0x1408d068d: mov rax, r8
    rax = v23603;

    // 0x1408d0690: shr eax, 0x13
    rax = t639;

    // 0x1408d0693: sub ecx, r15d
    rcx = t640;

    // 0x1408d0696: lea eax, [rax + rcx*2]
    rax = t641;

    // 0x1408d0699: and eax, dword ptr [rbp - 0x160]
    rax = t642;

    // 0x1408d069f: mov esi, dword ptr [rbp - 0x118]
    rsi = t523;

    // 0x1408d06a5: mov ecx, esi
    rcx = t523;

    // 0x1408d06a7: shr ecx, 0x13
    rcx = t643;

    // 0x1408d06ac: mov edi, esi
    rdi = t523;

    // 0x1408d06ae: sbb r14w, r15w
    r14 = t644;

    // 0x1408d06b2: sub r14d, eax
    r14 = t645;

    // 0x1408d06b5: lea eax, [rcx + r14*2]
    rax = t646;

    // 0x1408d06c1: and eax, ecx
    rax = t647;

    // 0x1408d06c8: mov rcx, qword ptr [rbp - 0x110]
    rcx = v22620;

    // 0x1408d06cf: and ecx, esi
    rcx = t648;

    // 0x1408d06d1: mov ebx, dword ptr [rbp - 0x80]
    rbx = t536;

    // 0x1408d06d6: mov rdx, rcx
    rdx = v23828;

    // 0x1408d06d9: adc ax, 0
    rax = t649;

    // 0x1408d06df: mov ecx, r14d
    rcx = t645;

    // 0x1408d06e2: adc cx, 0
    rcx = t650;

    // 0x1408d06e6: sub ecx, eax
    rcx = t651;

    // 0x1408d06e8: shl ecx, 0x14
    rcx = t652;

    // 0x1408d06eb: lea edi, [rcx + rdx]
    rdi = t653;

    // 0x1408d06ee: add edi, 0x23000000
    rdi = t654;

    // 0x1408d06f4: mov cl, byte ptr [rbp - 0x120]
    rcx = t655;

    // 0x1408d06fa: shr edi, cl
    rdi = t656;

    // 0x1408d06fc: mov rdx, qword ptr [rbp - 0x88]
    rdx = v21859;

    // 0x1408d0703: lea ecx, [rdi + rdx]
    rcx = t657;

    // 0x1408d0706: and edx, edi
    rdx = t658;

    // 0x1408d0708: add edx, edx
    rdx = t659;

    // 0x1408d070a: mov r10d, ecx
    r10 = t657;

    // 0x1408d070d: sub ecx, edx
    rcx = t660;

    // 0x1408d0714: and edx, ecx
    rdx = t661;

    // 0x1408d0716: add edx, edx
    rdx = t662;

    // 0x1408d0718: neg edx
    rdx = t663;

    // 0x1408d071a: lea r9d, [rcx + rdx]
    r9 = t664;

    // 0x1408d071e: add r9d, 0xd5497
    r9 = t665;

    // 0x1408d0725: mov r12d, r9d
    r12 = t665;

    // 0x1408d0728: and r12d, esi
    r12 = t666;

    // 0x1408d0730: and r9d, edx
    r9 = t667;

    // 0x1408d0733: imul r8d, r9d, 0x1db
    r8 = t668;

    // 0x1408d073a: mov esi, r8d
    rsi = t668;

    // 0x1408d073d: shl esi, 0xa
    rsi = t669;

    // 0x1408d0740: mov eax, r12d
    rax = t666;

    // 0x1408d0743: shr eax, 0xa
    rax = t670;

    // 0x1408d0749: imul eax, eax, 0x239
    rax = t671;

    // 0x1408d074f: mov edx, eax
    rdx = t671;

    // 0x1408d0751: shl edx, 0xa
    rdx = t672;

    // 0x1408d0754: imul r15d, r9d, 0x239
    r15 = t673;

    // 0x1408d075b: add edx, r15d
    rdx = t674;

    // 0x1408d075e: mov r13d, edx
    r13 = t674;

    // 0x1408d0761: add edx, esi
    rdx = t675;

    // 0x1408d0763: mov esi, edi
    rsi = t656;

    // 0x1408d076a: and esi, ebx
    rsi = t676;

    // 0x1408d076c: and r10d, ebx
    r10 = t677;

    // 0x1408d0775: add r11d, ecx
    r11 = t678;

    // 0x1408d0778: and ecx, ebx
    rcx = t679;

    // 0x1408d077a: and r11d, ebx
    r11 = t680;

    // 0x1408d0781: and r13d, ebx
    r13 = t681;

    // 0x1408d0784: mov r11d, edx
    r11 = t675;

    // 0x1408d0787: and r11d, ebx
    r11 = t682;

    // 0x1408d0794: add r11d, edx
    r11 = t683;

    // 0x1408d079b: and r11d, ebx
    r11 = t684;

    // 0x1408d07a2: mov ebx, r11d
    rbx = t684;

    // 0x1408d07a5: shr ebx, 7
    rbx = t685;

    // 0x1408d07a8: shr eax, 0xa
    rax = t686;

    // 0x1408d07ae: shr r8d, 0xa
    r8 = t687;

    // 0x1408d07b8: seta r11b
    r11 = t688;

    // 0x1408d07bc: mov r15d, edi
    r15 = t656;

    // 0x1408d07bf: shr r15d, 0x14
    r15 = t689;

    // 0x1408d07c3: add r15d, r14d
    r15 = t690;

    // 0x1408d07c6: shr edi, 0x13
    rdi = t691;

    // 0x1408d07c9: and edi, dword ptr [rbp - 8]
    rdi = t692;

    // 0x1408d07cc: sub r15d, edi
    r15 = t693;

    // 0x1408d07d2: adc r15w, 0
    r15 = t694;

    // 0x1408d07d7: mov eax, ecx
    rax = t679;

    // 0x1408d07d9: shr eax, 0x13
    rax = t695;

    // 0x1408d07df: sbb r15w, 0
    r15 = t696;

    // 0x1408d07e4: lea eax, [rax + r15*2]
    rax = t697;

    // 0x1408d07ed: and eax, esi
    rax = t698;

    // 0x1408d07ef: mov rsi, qword ptr [rbp - 0x38]
    rsi = v24117;

    // 0x1408d07f6: adc ax, 0
    rax = t699;

    // 0x1408d07fc: adc r15w, 0
    r15 = t700;

    // 0x1408d0801: sub r15d, eax
    r15 = t701;

    // 0x1408d0804: imul eax, dword ptr [rbp - 0x30], 0xc99db
    rax = t702;

    // 0x1408d080b: imul ecx, r9d, 0xfff26
    rcx = t703;

    // 0x1408d0812: add ecx, eax
    rcx = t704;

    // 0x1408d0814: add ecx, dword ptr [rbp - 0x10]
    rcx = t705;

    // 0x1408d0817: add ecx, r8d
    rcx = t706;

    // 0x1408d081a: add r15d, 0x230
    r15 = t707;

    // 0x1408d0821: mov eax, r15d
    rax = t707;

    // 0x1408d082a: and eax, r14d
    rax = t708;

    // 0x1408d082d: shr r15d, 0xa
    r15 = t709;

    // 0x1408d0831: and r15d, 3
    r15 = t710;

    // 0x1408d0835: imul esi, r15d, 0x8e400
    rsi = t711;

    // 0x1408d083c: imul r9d, eax, 0x76e39
    r9 = t712;

    // 0x1408d0843: mov eax, dword ptr [rbp - 0x40]
    rax = t682;

    // 0x1408d0849: adc ecx, r11d
    rcx = t713;

    // 0x1408d084c: add r9d, esi
    r9 = t714;

    // 0x1408d084f: add r9d, ecx
    r9 = t715;

    // 0x1408d0852: mov r12d, dword ptr [rbp - 0x18]
    r12 = t684;

    // 0x1408d0859: adc r9w, 0
    r9 = t716;

    // 0x1408d085e: mov edi, 0xbc3
    rdi = 0xbc3;

    // 0x1408d0863: lea eax, [r9 + rdi]
    rax = t717;

    // 0x1408d0867: mov r11d, eax
    r11 = t717;

    // 0x1408d086a: shl eax, 0xd
    rax = t718;

    // 0x1408d086d: add edx, ebx
    rdx = t719;

    // 0x1408d086f: or ebx, eax
    rbx = t720;

    // 0x1408d0871: and ebx, dword ptr [rbp - 0x20]
    rbx = t721;

    // 0x1408d0879: add edx, ecx
    rdx = t722;

    // 0x1408d087b: add edx, eax
    rdx = t723;

    // 0x1408d087d: add ebx, ebx
    rbx = t724;

    // 0x1408d087f: mov r8d, edx
    r8 = t723;

    // 0x1408d0882: sub r8d, ebx
    r8 = t725;

    // 0x1408d0885: mov r10d, r8d
    r10 = t725;

    // 0x1408d0888: and r10d, r14d
    r10 = t726;

    // 0x1408d088b: shl r10d, 9
    r10 = t727;

    // 0x1408d088f: mov eax, r8d
    rax = t725;

    // 0x1408d0892: shl eax, 9
    rax = t728;

    // 0x1408d0895: and eax, 0x80000
    rax = t729;

    // 0x1408d089a: mov ecx, r10d
    rcx = t727;

    // 0x1408d089d: and ecx, r8d
    rcx = t730;

    // 0x1408d08a0: add ecx, ecx
    rcx = t731;

    // 0x1408d08a2: mov r14d, r8d
    r14 = t725;

    // 0x1408d08a5: lea esi, [rax + r10]
    rsi = t732;

    // 0x1408d08ac: add r8d, esi
    r8 = t733;

    // 0x1408d08af: mov esi, r8d
    rsi = t733;

    // 0x1408d08b2: sub esi, ecx
    rsi = t734;

    // 0x1408d08b4: and r11d, 0xfff
    r11 = t735;

    // 0x1408d08bb: mov ecx, r11d
    rcx = t735;

    // 0x1408d08be: shr r11d, 6
    r11 = t736;

    // 0x1408d08c2: mov r15d, r12d
    r15 = t684;

    // 0x1408d08c5: mov ebx, r12d
    rbx = t684;

    // 0x1408d08c8: shr r15d, 0x13
    r15 = t737;

    // 0x1408d08cc: lea r12d, [r15 + r9*2]
    r12 = t738;

    // 0x1408d08d0: add r12d, 0x1786
    r12 = t739;

    // 0x1408d08d7: and r12d, r11d
    r12 = t740;

    // 0x1408d08da: mov r13d, 0xfffff
    r13 = 0xfffff;

    // 0x1408d08e0: and r14d, r13d
    r14 = t741;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t742;
    *(uint8_t*)0x7fff001fee4e = t743;
    *(uint8_t*)0x7fff001fee4d = t744;
    *(uint8_t*)0x7fff001fee4c = t745;
    *(uint8_t*)0x7fff001fee4b = t746;
    *(uint8_t*)0x7fff001fee4a = t747;
    *(uint8_t*)0x7fff001fee49 = t748;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t749;
    *(uint8_t*)0x7fff001fee76 = t750;
    *(uint8_t*)0x7fff001fee75 = t751;
    *(uint8_t*)0x7fff001fee74 = t752;
    *(uint8_t*)0x7fff001fee73 = t753;
    *(uint8_t*)0x7fff001fee72 = t754;
    *(uint8_t*)0x7fff001fee71 = t755;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t756;
    *(uint8_t*)0x7fff001fee96 = t757;
    *(uint8_t*)0x7fff001fee95 = t758;
    *(uint8_t*)0x7fff001fee94 = t759;
    *(uint8_t*)0x7fff001fee93 = t760;
    *(uint8_t*)0x7fff001fee92 = t761;
    *(uint8_t*)0x7fff001fee91 = t762;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t763;
    *(uint8_t*)0x7fff001feece = t764;
    *(uint8_t*)0x7fff001feecd = t765;
    *(uint8_t*)0x7fff001feecc = t766;
    *(uint8_t*)0x7fff001feecb = t767;
    *(uint8_t*)0x7fff001feeca = t768;
    *(uint8_t*)0x7fff001feec9 = t769;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t770;
    *(uint8_t*)0x7fff001fee26 = t771;
    *(uint8_t*)0x7fff001fee25 = t772;
    *(uint8_t*)0x7fff001fee24 = t773;
    *(uint8_t*)0x7fff001fee23 = t774;
    *(uint8_t*)0x7fff001fee22 = t775;
    *(uint8_t*)0x7fff001fee21 = t776;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t777;
    *(uint8_t*)0x7fff001fef2e = t778;
    *(uint8_t*)0x7fff001fef2d = t779;
    *(uint8_t*)0x7fff001fef2c = t780;
    *(uint8_t*)0x7fff001fef2b = t781;
    *(uint8_t*)0x7fff001fef2a = t782;
    *(uint8_t*)0x7fff001fef29 = t783;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t784;
    *(uint8_t*)0x7fff001fef3e = t785;
    *(uint8_t*)0x7fff001fef3d = t786;
    *(uint8_t*)0x7fff001fef3c = t787;
    *(uint8_t*)0x7fff001fef3b = t788;
    *(uint8_t*)0x7fff001fef3a = t789;
    *(uint8_t*)0x7fff001fef39 = t790;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t791;
    *(uint8_t*)0x7fff001fef46 = t792;
    *(uint8_t*)0x7fff001fef45 = t793;
    *(uint8_t*)0x7fff001fef44 = t794;
    *(uint8_t*)0x7fff001fef43 = t795;
    *(uint8_t*)0x7fff001fef42 = t796;
    *(uint8_t*)0x7fff001fef41 = t797;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t798;
    *(uint8_t*)0x7fff001fef66 = t799;
    *(uint8_t*)0x7fff001fef65 = t800;
    *(uint8_t*)0x7fff001fef64 = t801;
    *(uint8_t*)0x7fff001fef63 = t802;
    *(uint8_t*)0x7fff001fef62 = t803;
    *(uint8_t*)0x7fff001fef61 = t804;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t805;
    *(uint8_t*)0x7fff001fef96 = t806;
    *(uint8_t*)0x7fff001fef95 = t807;
    *(uint8_t*)0x7fff001fef94 = t808;
    *(uint8_t*)0x7fff001fef93 = t809;
    *(uint8_t*)0x7fff001fef92 = t810;
    *(uint8_t*)0x7fff001fef91 = t811;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t812;
    *(uint8_t*)0x7fff001fef9e = t813;
    *(uint8_t*)0x7fff001fef9d = t814;
    *(uint8_t*)0x7fff001fef9c = t815;
    *(uint8_t*)0x7fff001fef9b = t816;
    *(uint8_t*)0x7fff001fef9a = t817;
    *(uint8_t*)0x7fff001fef99 = t818;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t819;
    *(uint8_t*)0x7fff001fefb6 = t820;
    *(uint8_t*)0x7fff001fefb5 = t821;
    *(uint8_t*)0x7fff001fefb4 = t822;
    *(uint8_t*)0x7fff001fefb3 = t823;
    *(uint8_t*)0x7fff001fefb2 = t824;
    *(uint8_t*)0x7fff001fefb1 = t825;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14043580b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142692552: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142692563: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ce1c9b: push rbp
    *(uint8_t*)0x7fff001fee37 = t798;
    *(uint8_t*)0x7fff001fee36 = t799;
    *(uint8_t*)0x7fff001fee35 = t800;
    *(uint8_t*)0x7fff001fee34 = t801;
    *(uint8_t*)0x7fff001fee33 = t802;
    *(uint8_t*)0x7fff001fee32 = t803;
    *(uint8_t*)0x7fff001fee31 = t804;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ce1caa: mov qword ptr [rbp - 0x1e8], rax
    *(uint64_t*)0x7fff001fec48 = v2792;

    // 0x140ce1cb6: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t826;
    *(uint8_t*)0x7fff001fec96 = t827;
    *(uint8_t*)0x7fff001fec95 = t828;
    *(uint8_t*)0x7fff001fec94 = t829;
    *(uint8_t*)0x7fff001fec93 = t830;
    *(uint8_t*)0x7fff001fec92 = t831;
    *(uint8_t*)0x7fff001fec91 = t832;
    *(uint64_t*)0x7fff001fec90 = v2805;

    // 0x140ce1ce2: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = t833;
    *(uint8_t*)0x7fff001fec76 = t834;
    *(uint8_t*)0x7fff001fec75 = t835;
    *(uint8_t*)0x7fff001fec74 = t836;
    *(uint8_t*)0x7fff001fec73 = t837;
    *(uint8_t*)0x7fff001fec72 = t838;
    *(uint8_t*)0x7fff001fec71 = t839;
    *(uint64_t*)0x7fff001fec70 = v2818;

    // 0x140ce1ced: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t840;
    *(uint8_t*)0x7fff001fedfe = t841;
    *(uint8_t*)0x7fff001fedfd = t842;
    *(uint8_t*)0x7fff001fedfc = t843;
    *(uint8_t*)0x7fff001fedfb = t844;
    *(uint8_t*)0x7fff001fedfa = t845;
    *(uint8_t*)0x7fff001fedf9 = t846;
    *(uint64_t*)0x7fff001fedf8 = v2855;

    // 0x140ce1cf1: cmp rcx, rax
    *(bytes<0>*)<sym> = t847;

    // 0x140ce1cf4: mov eax, esi
    *(bytes<0>*)<sym> = t848;

    // 0x140ce1cf6: adc eax, 0
    *(bytes<0>*)<sym> = t849;

    // 0x140ce1d12: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x17c2fa9989583747;

    // 0x140ce1d25: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x17c2fa9989583748;

    // 0x140ce1d2c: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2940;

    // 0x140ce1d5b: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t850;
    *(uint8_t*)0x7fff001fed76 = t851;
    *(uint8_t*)0x7fff001fed75 = t852;
    *(uint8_t*)0x7fff001fed74 = t853;
    *(uint8_t*)0x7fff001fed73 = t854;
    *(uint8_t*)0x7fff001fed72 = t855;
    *(uint8_t*)0x7fff001fed71 = t856;
    *(uint64_t*)0x7fff001fed70 = v2984;

    // 0x140ce1d6a: mov qword ptr [rbp - 0x1e0], rdx
    *(uint64_t*)0x7fff001fec50 = v2997;

    // 0x140ce1d79: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t857;
    *(uint8_t*)0x7fff001fec8e = t858;
    *(uint8_t*)0x7fff001fec8d = t859;
    *(uint8_t*)0x7fff001fec8c = t860;
    *(uint8_t*)0x7fff001fec8b = t861;
    *(uint8_t*)0x7fff001fec8a = t862;
    *(uint8_t*)0x7fff001fec89 = t863;
    *(uint64_t*)0x7fff001fec88 = v3010;

    // 0x140ce1d88: mov qword ptr [rbp - 0x1b8], r9
    *(uint64_t*)0x7fff001fec78 = v3023;

    // 0x140ce1d97: mov qword ptr [rbp - 0x1d8], rdx
    *(uint64_t*)0x7fff001fec58 = v3036;

    // 0x140ce1da6: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t864;
    *(uint8_t*)0x7fff001fee26 = t865;
    *(uint8_t*)0x7fff001fee25 = t866;
    *(uint8_t*)0x7fff001fee24 = t867;
    *(uint8_t*)0x7fff001fee23 = t868;
    *(uint8_t*)0x7fff001fee22 = t869;
    *(uint8_t*)0x7fff001fee21 = t870;
    *(uint64_t*)0x7fff001fee20 = v3049;

    // 0x140ce1db2: mov qword ptr [rbp - 0x240], rdx
    *(uint64_t*)0x7fff001febf0 = v3062;

    // 0x140ce1dc1: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t871;
    *(uint8_t*)0x7fff001fecd6 = t872;
    *(uint8_t*)0x7fff001fecd5 = t873;
    *(uint8_t*)0x7fff001fecd4 = t874;
    *(uint8_t*)0x7fff001fecd3 = t875;
    *(uint8_t*)0x7fff001fecd2 = t876;
    *(uint8_t*)0x7fff001fecd1 = t877;
    *(uint64_t*)0x7fff001fecd0 = v3075;

    // 0x140ce1dd0: mov qword ptr [rbp - 0x238], r12
    *(uint64_t*)0x7fff001febf8 = v2673;

    // 0x140ce1dd7: mov qword ptr [rbp - 0x248], rdx
    *(uint8_t*)0x7fff001febef = t878;
    *(uint8_t*)0x7fff001febee = t879;
    *(uint8_t*)0x7fff001febed = t880;
    *(uint8_t*)0x7fff001febec = t881;
    *(uint8_t*)0x7fff001febeb = t882;
    *(uint8_t*)0x7fff001febea = t883;
    *(uint8_t*)0x7fff001febe9 = t884;
    *(uint64_t*)0x7fff001febe8 = v3088;

    // 0x140ce1df4: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v2893;

    // 0x140ce1df8: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v3118;

    // 0x140ce1e0c: mov qword ptr [rbp - 0x190], rdx
    *(uint64_t*)0x7fff001feca0 = v3149;

    // 0x140ce1e16: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t885;
    *(uint8_t*)0x7fff001fecae = t886;
    *(uint8_t*)0x7fff001fecad = t887;
    *(uint8_t*)0x7fff001fecac = t888;
    *(uint8_t*)0x7fff001fecab = t889;
    *(uint8_t*)0x7fff001fecaa = t890;
    *(uint8_t*)0x7fff001feca9 = t891;
    *(uint64_t*)0x7fff001feca8 = v3168;

    // 0x140ce1e3b: mov qword ptr [rbp - 0x1b0], r9
    *(uint64_t*)0x7fff001fec80 = v3208;

    // 0x140ce1e54: cmp rdx, rcx
    *(bytes<0>*)<sym> = v3225;

    // 0x140ce1ee4: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xadf86b5f7ebbeea5;

    // 0x140ce1ef0: mov dword ptr [rbp - 0x140], edx
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x140ce1f03: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v3354;

    // 0x140ce1f32: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v3414;

    // 0x140ce1f48: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x398cba71a990c094;

    // 0x140ce1f52: mov dword ptr [rbp - 0x148], eax
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x140ce1f9c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe55e77599b5220a3;

    // 0x140ce1fa3: mov qword ptr [rbp - 0x180], rsi
    *(uint64_t*)0x7fff001fecb0 = v3667;

    // 0x140ce1fb2: mov dword ptr [rbp - 0x120], eax
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x140ce1fc2: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v3691;

    // 0x140ce1fe8: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3749;

    // 0x140ce2004: cmp rdx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce202e: mov qword ptr [rbp - 0x178], r15
    *(uint64_t*)0x7fff001fecb8 = v3854;

    // 0x140ce2047: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t892;
    *(uint8_t*)0x7fff001fee0e = t893;
    *(uint8_t*)0x7fff001fee0d = t894;
    *(uint8_t*)0x7fff001fee0c = t895;
    *(uint8_t*)0x7fff001fee0b = t896;
    *(uint8_t*)0x7fff001fee0a = t897;
    *(uint8_t*)0x7fff001fee09 = t898;
    *(uint64_t*)0x7fff001fee08 = v3881;

    // 0x140ce205b: mov qword ptr [rbp - 0xc8], r15
    *(uint64_t*)0x7fff001fed68 = v3910;

    // 0x140ce2082: cmp rcx, 1
    *(bytes<0>*)<sym> = t899;

    // 0x140ce2086: adc r8d, -1
    *(bytes<0>*)<sym> = t900;

    // 0x140ce208a: sub r8d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t901;

    // 0x140ce2091: cmp rdx, rax
    *(bytes<0>*)<sym> = v3999;

    // 0x140ce2094: adc r8d, 0
    *(bytes<0>*)<sym> = t902;

    // 0x140ce20c7: mov ecx, edx
    *(bytes<0>*)<sym> = t903;

    // 0x140ce20f7: mov ecx, edx
    *(bytes<0>*)<sym> = t904;

    // 0x140ce2117: cmp r14, rax
    *(bytes<0>*)<sym> = t905;

    // 0x140ce211d: mov dword ptr [rbp - 0x90], edx
    *(uint32_t*)0x7fff001feda0 = t906;

    // 0x140ce2129: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4193;

    // 0x140ce213a: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t907;
    *(uint8_t*)0x7fff001fed8e = t908;
    *(uint8_t*)0x7fff001fed8d = t909;
    *(uint8_t*)0x7fff001fed8c = t910;
    *(uint8_t*)0x7fff001fed8b = t911;
    *(uint8_t*)0x7fff001fed8a = t912;
    *(uint8_t*)0x7fff001fed89 = t913;
    *(uint64_t*)0x7fff001fed88 = v4030;

    // 0x140ce2158: mov ecx, edx
    *(bytes<0>*)<sym> = t914;

    // 0x140ce216d: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t915;
    *(uint8_t*)0x7fff001fedbe = t916;
    *(uint8_t*)0x7fff001fedbd = t917;
    *(uint8_t*)0x7fff001fedbc = t918;
    *(uint8_t*)0x7fff001fedbb = t919;
    *(uint8_t*)0x7fff001fedba = t920;
    *(uint8_t*)0x7fff001fedb9 = t921;
    *(uint64_t*)0x7fff001fedb8 = v4158;

    // 0x140ce217f: cmp r14, rax
    *(bytes<0>*)<sym> = t922;

    // 0x140ce2185: mov dword ptr [rbp - 0x88], edx
    *(uint32_t*)0x7fff001feda8 = t923;

    // 0x140ce2191: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4335;

    // 0x140ce21b9: mov ecx, edx
    *(bytes<0>*)<sym> = t924;

    // 0x140ce21d4: cmp r15, rax
    *(bytes<0>*)<sym> = t925;

    // 0x140ce21da: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = t926;

    // 0x140ce21e5: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4441;

    // 0x140ce2215: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t927;
    *(uint8_t*)0x7fff001fedf6 = t928;
    *(uint8_t*)0x7fff001fedf5 = t929;
    *(uint8_t*)0x7fff001fedf4 = t930;
    *(uint8_t*)0x7fff001fedf3 = t931;
    *(uint8_t*)0x7fff001fedf2 = t932;
    *(uint8_t*)0x7fff001fedf1 = t933;
    *(uint64_t*)0x7fff001fedf0 = v4482;

    // 0x140ce223b: mov qword ptr [r11 + rdx], rbx
    *(uint64_t*)0x7fff001fed50 = v4551;

    // 0x140ce229c: mov qword ptr [rdx + r9], rsi
    *(uint8_t*)0x7fff001ff00f = t934;
    *(uint8_t*)0x7fff001ff00e = t935;
    *(uint8_t*)0x7fff001ff00d = t936;
    *(uint8_t*)0x7fff001ff00c = t937;
    *(uint8_t*)0x7fff001ff00b = t938;
    *(uint8_t*)0x7fff001ff00a = t939;
    *(uint8_t*)0x7fff001ff009 = t940;
    *(uint64_t*)0x7fff001ff008 = v4663;

    // 0x140ce22c6: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t941;
    *(uint8_t*)0x7fff001fed26 = t942;
    *(uint8_t*)0x7fff001fed25 = t943;
    *(uint8_t*)0x7fff001fed24 = t944;
    *(uint8_t*)0x7fff001fed23 = t945;
    *(uint8_t*)0x7fff001fed22 = t946;
    *(uint8_t*)0x7fff001fed21 = t947;
    *(uint64_t*)0x7fff001fed20 = v4709;

    // 0x140ce22d6: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t948;
    *(uint8_t*)0x7fff001fecce = t949;
    *(uint8_t*)0x7fff001feccd = t950;
    *(uint8_t*)0x7fff001feccc = t951;
    *(uint8_t*)0x7fff001feccb = t952;
    *(uint8_t*)0x7fff001fecca = t953;
    *(uint8_t*)0x7fff001fecc9 = t954;
    *(uint64_t*)0x7fff001fecc8 = v4740;

    // 0x140ce22ed: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t955;
    *(uint8_t*)0x7fff001fecc6 = t956;
    *(uint8_t*)0x7fff001fecc5 = t957;
    *(uint8_t*)0x7fff001fecc4 = t958;
    *(uint8_t*)0x7fff001fecc3 = t959;
    *(uint8_t*)0x7fff001fecc2 = t960;
    *(uint8_t*)0x7fff001fecc1 = t961;
    *(uint64_t*)0x7fff001fecc0 = v4769;

    // 0x140ce2399: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t962;
    *(uint8_t*)0x7fff001fed46 = t963;
    *(uint8_t*)0x7fff001fed45 = t964;
    *(uint8_t*)0x7fff001fed44 = t965;
    *(uint8_t*)0x7fff001fed43 = t966;
    *(uint8_t*)0x7fff001fed42 = t967;
    *(uint8_t*)0x7fff001fed41 = t968;
    *(uint64_t*)0x7fff001fed40 = v4957;

    // 0x140ce23b8: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v5001;

    // 0x140ce23cf: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v4879;

    // 0x140ce23fc: mov qword ptr [rbp - 0x218], r14
    *(uint64_t*)0x7fff001fec18 = v4983;

    // 0x140ce2415: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v5116;

    // 0x140ce2463: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe8b9667217ded653;

    // 0x140ce2469: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v5224;

    // 0x140ce247a: mov qword ptr [rbp - 0x210], rcx
    *(uint64_t*)0x7fff001fec20 = v5241;

    // 0x140ce248e: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t969;
    *(uint8_t*)0x7fff001fed3e = t970;
    *(uint8_t*)0x7fff001fed3d = t971;
    *(uint8_t*)0x7fff001fed3c = t972;
    *(uint8_t*)0x7fff001fed3b = t973;
    *(uint8_t*)0x7fff001fed3a = t974;
    *(uint8_t*)0x7fff001fed39 = t975;
    *(uint64_t*)0x7fff001fed38 = v5269;

    // 0x140ce24a6: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t976;
    *(uint8_t*)0x7fff001fed36 = t977;
    *(uint8_t*)0x7fff001fed35 = t978;
    *(uint8_t*)0x7fff001fed34 = t979;
    *(uint8_t*)0x7fff001fed33 = t980;
    *(uint8_t*)0x7fff001fed32 = t981;
    *(uint8_t*)0x7fff001fed31 = t982;
    *(uint64_t*)0x7fff001fed30 = v5300;

    // 0x140ce24fe: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t983;
    *(uint8_t*)0x7fff001fee0e = t984;
    *(uint8_t*)0x7fff001fee0d = t985;
    *(uint8_t*)0x7fff001fee0c = t986;
    *(uint8_t*)0x7fff001fee0b = t987;
    *(uint8_t*)0x7fff001fee0a = t988;
    *(uint8_t*)0x7fff001fee09 = t989;
    *(uint64_t*)0x7fff001fee08 = v5400;

    // 0x140ce250f: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce251a: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x140ce25a4: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v5465;

    // 0x140ce25de: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v5671;

    // 0x140ce25ea: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v5696;

    // 0x140ce2632: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v5778;

    // 0x140ce2643: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v5800;

    // 0x140ce266b: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t990;
    *(uint8_t*)0x7fff001fee26 = t991;
    *(uint8_t*)0x7fff001fee25 = t992;
    *(uint8_t*)0x7fff001fee24 = t993;
    *(uint8_t*)0x7fff001fee23 = t994;
    *(uint8_t*)0x7fff001fee22 = t995;
    *(uint8_t*)0x7fff001fee21 = t996;
    *(uint64_t*)0x7fff001fee20 = v5862;

    // 0x140ce2680: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t997;
    *(uint8_t*)0x7fff001fee0e = t998;
    *(uint8_t*)0x7fff001fee0d = t999;
    *(uint8_t*)0x7fff001fee0c = t1000;
    *(uint8_t*)0x7fff001fee0b = t1001;
    *(uint8_t*)0x7fff001fee0a = t1002;
    *(uint8_t*)0x7fff001fee09 = t1003;
    *(uint64_t*)0x7fff001fee08 = v5908;

    // 0x140ce269c: cmp rax, 0x10
    *(bytes<0>*)<sym> = t1004;

    // 0x140ce26a4: adc ecx, 0
    *(bytes<0>*)<sym> = t1005;

    // 0x140ce26ae: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t1006;
    *(uint8_t*)0x7fff001fedfe = t1007;
    *(uint8_t*)0x7fff001fedfd = t1008;
    *(uint8_t*)0x7fff001fedfc = t1009;
    *(uint8_t*)0x7fff001fedfb = t1010;
    *(uint8_t*)0x7fff001fedfa = t1011;
    *(uint8_t*)0x7fff001fedf9 = t1012;
    *(uint64_t*)0x7fff001fedf8 = v5972;

    // 0x140ce26d1: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t1013;
    *(uint8_t*)0x7fff001fedf6 = t1014;
    *(uint8_t*)0x7fff001fedf5 = t1015;
    *(uint8_t*)0x7fff001fedf4 = t1016;
    *(uint8_t*)0x7fff001fedf3 = t1017;
    *(uint8_t*)0x7fff001fedf2 = t1018;
    *(uint8_t*)0x7fff001fedf1 = t1019;
    *(uint64_t*)0x7fff001fedf0 = v6022;

    // 0x140ce26ff: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v6065;

    // 0x140ce2711: cmp cl, 7
    *(bytes<0>*)<sym> = 0xff;

    // 0x140ce2717: cmp al, sil
    *(bytes<0>*)<sym> = 0x7;

    // 0x140ce2720: cmp al, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x140ce273b: cmp dil, 3
    *(bytes<0>*)<sym> = 0x1;

    // 0x140ce2742: test sil, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x140ce274f: cmp bl, 0xfd
    *(bytes<0>*)<sym> = 0x4;

    // 0x140ce2757: cmp r8b, dil
    *(bytes<0>*)<sym> = 0xfc;

    // 0x140ce276c: mov qword ptr [rbp - 0x158], r10
    *(uint64_t*)0x7fff001fecd8 = v6039;

    // 0x140ce27b0: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce27b6: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce2810: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce288a: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x6882;

    // 0x140ce2891: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x7769;

    // 0x140ce28dd: cmp edx, eax
    *(bytes<0>*)<sym> = 0xfffe8000;

    // 0x140ce28e4: cmp edx, r11d
    *(bytes<0>*)<sym> = 0xffff5800;

    // 0x140ce2922: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x12448;

    // 0x140ce2928: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x49bac;

    // 0x140ce2981: cmp eax, esi
    *(bytes<0>*)<sym> = 0xfffffd51;

    // 0x140ce29cc: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce29e9: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xa3;

    // 0x140ce2a1a: cmp rax, rdi
    *(bytes<0>*)<sym> = v7400;

    // 0x140ce2a56: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t1020;
    *(uint8_t*)0x7fff001fedfe = t1021;
    *(uint8_t*)0x7fff001fedfd = t1022;
    *(uint8_t*)0x7fff001fedfc = t1023;
    *(uint8_t*)0x7fff001fedfb = t1024;
    *(uint8_t*)0x7fff001fedfa = t1025;
    *(uint8_t*)0x7fff001fedf9 = t1026;
    *(uint64_t*)0x7fff001fedf8 = v7499;

    // 0x140ce2a6b: cmp al, sil
    *(bytes<0>*)<sym> = 0xfd;

    // 0x140ce2a7a: cmp sil, dil
    *(bytes<0>*)<sym> = 0x3;

    // 0x140ce2aa0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t1027;
    *(uint8_t*)0x7fff001fedf6 = t1028;
    *(uint8_t*)0x7fff001fedf5 = t1029;
    *(uint8_t*)0x7fff001fedf4 = t1030;
    *(uint8_t*)0x7fff001fedf3 = t1031;
    *(uint8_t*)0x7fff001fedf2 = t1032;
    *(uint8_t*)0x7fff001fedf1 = t1033;
    *(uint64_t*)0x7fff001fedf0 = v7615;

    // 0x140ce2adc: mov qword ptr [rbp - 0x228], rdx
    *(uint64_t*)0x7fff001fec08 = v7679;

    // 0x140ce2af7: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce2b01: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce2b35: mov qword ptr [rbp - 0x208], r14
    *(uint64_t*)0x7fff001fec28 = v7738;

    // 0x140ce2b57: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce2b62: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce2b70: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce2b7a: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce2b9b: mov dword ptr [rbp - 0x1d0], r12d
    *(uint32_t*)0x7fff001fec60 = 0xc3ca7a3;

    // 0x140ce2bc0: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v8059;

    // 0x140ce2bcd: mov qword ptr [rbp - 0x220], r13
    *(uint64_t*)0x7fff001fec10 = v7677;

    // 0x140ce2be8: mov qword ptr [rbp - 0x230], rsi
    *(uint64_t*)0x7fff001fec00 = v8116;

    // 0x140ce2bf6: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce2bfe: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce2c3b: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v8244;

    // 0x140ce2c4e: mov dword ptr [rbp - 0xf8], edx
    *(uint32_t*)0x7fff001fed38 = 0x539a3;

    // 0x140ce2c5e: mov dword ptr [rbp - 0x100], ecx
    *(uint32_t*)0x7fff001fed30 = 0xc3c;

    // 0x140ce2c64: cmp eax, edx
    *(bytes<0>*)<sym> = 0x1;

    // 0x140ce2c6f: mov qword ptr [rbp - 0x200], rcx
    *(uint64_t*)0x7fff001fec30 = v8327;

    // 0x140ce2c76: mov dword ptr [r8 + rsi], ecx
    *(uint32_t*)0x7fff001fed50 = 0x61e539a4;

    // 0x140ce2c96: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t1034;
    *(uint8_t*)0x7fff001fee26 = t1035;
    *(uint8_t*)0x7fff001fee25 = t1036;
    *(uint8_t*)0x7fff001fee24 = t1037;
    *(uint8_t*)0x7fff001fee23 = t1038;
    *(uint8_t*)0x7fff001fee22 = t1039;
    *(uint8_t*)0x7fff001fee21 = t1040;
    *(uint64_t*)0x7fff001fee20 = v8368;

    // 0x140ce2d03: mov ecx, edx
    *(bytes<0>*)<sym> = t1041;

    // 0x140ce2d36: mov ecx, edx
    *(bytes<0>*)<sym> = t1042;

    // 0x140ce2d70: mov ecx, edx
    *(bytes<0>*)<sym> = t1043;

    // 0x140ce2dc0: mov ecx, edx
    *(bytes<0>*)<sym> = t1044;

    // 0x140ce2df7: mov eax, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t906;

    // 0x140ce2e3e: mov ecx, edx
    *(bytes<0>*)<sym> = t1045;

    // 0x140ce2e43: movzx eax, al
    *(bytes<0>*)<sym> = t1046;
    *(bytes<0>*)<sym> = t1047;

    // 0x140ce2e48: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v8842;

    // 0x140ce2e5a: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t1048;
    *(uint8_t*)0x7fff001fecc6 = t1049;
    *(uint8_t*)0x7fff001fecc5 = t1050;
    *(uint8_t*)0x7fff001fecc4 = t1051;
    *(uint8_t*)0x7fff001fecc3 = t1052;
    *(uint8_t*)0x7fff001fecc2 = t1053;
    *(uint8_t*)0x7fff001fecc1 = t1054;
    *(uint64_t*)0x7fff001fecc0 = v8871;

    // 0x140ce2e70: mov dword ptr [rbp - 0x1cc], ecx
    *(uint32_t*)0x7fff001fec64 = 0x571ab923;

    // 0x140ce2e79: mov qword ptr [rbp - 0x168], rbx
    *(uint64_t*)0x7fff001fecc8 = v8915;

    // 0x140ce2e83: mov qword ptr [rbp - 0x110], r15
    *(uint64_t*)0x7fff001fed20 = v8930;

    // 0x140ce2e95: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t1055;
    *(uint8_t*)0x7fff001fedfe = t1056;
    *(uint8_t*)0x7fff001fedfd = t1057;
    *(uint8_t*)0x7fff001fedfc = t1058;
    *(uint8_t*)0x7fff001fedfb = t1059;
    *(uint8_t*)0x7fff001fedfa = t1060;
    *(uint8_t*)0x7fff001fedf9 = t1061;
    *(uint64_t*)0x7fff001fedf8 = v8954;

    // 0x140ce2ea6: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xff;
    *(uint8_t*)0x7fff001fed5e = 0xea;
    *(uint8_t*)0x7fff001fed5d = 0x45;
    *(uint8_t*)0x7fff001fed5c = 0x91;
    *(uint64_t*)0x7fff001fed58 = v8977;

    // 0x140ce2eb0: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v8996;

    // 0x140ce2f7c: mov ebx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t926;

    // 0x140ce2f84: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9234;

    // 0x140ce2f8c: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v9252;

    // 0x140ce2fa2: cmp r14, rax
    *(bytes<0>*)<sym> = 0x38e88ed97067edeb;

    // 0x140ce2fa8: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v9298;

    // 0x140ce2ff5: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5b3f06797f357c11;

    // 0x140ce2ffb: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v9399;

    // 0x140ce3013: mov qword ptr [rbp - 0x1f8], r10
    *(uint64_t*)0x7fff001fec38 = v9058;

    // 0x140ce304f: cmp r14, rax
    *(bytes<0>*)<sym> = 0x29896ac19a7ed4c6;

    // 0x140ce3055: mov qword ptr [rbp - 0x1f0], rcx
    *(uint64_t*)0x7fff001fec40 = v9511;

    // 0x140ce307b: mov edx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t923;

    // 0x140ce3083: mov r14d, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t906;

    // 0x140ce30c3: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v9645;

    // 0x140ce30db: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t1062;
    *(uint8_t*)0x7fff001fedfe = t1063;
    *(uint8_t*)0x7fff001fedfd = t1064;
    *(uint8_t*)0x7fff001fedfc = t1065;
    *(uint8_t*)0x7fff001fedfb = t1066;
    *(uint8_t*)0x7fff001fedfa = t1067;
    *(uint8_t*)0x7fff001fedf9 = t1068;
    *(uint64_t*)0x7fff001fedf8 = v9678;

    // 0x140ce30e2: mov qword ptr [rbp - 0x148], r8
    *(uint64_t*)0x7fff001fece8 = v9693;

    // 0x140ce3127: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v9768;

    // 0x140ce3168: mov qword ptr [rbp - 0x140], r10
    *(uint64_t*)0x7fff001fecf0 = v9843;

    // 0x140ce317c: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v9861;

    // 0x140ce31d3: mov ecx, esi
    *(bytes<0>*)<sym> = t1069;

    // 0x140ce3208: mov ecx, r10d
    *(bytes<0>*)<sym> = t1070;

    // 0x140ce324c: mov ecx, esi
    *(bytes<0>*)<sym> = t1071;

    // 0x140ce3283: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v10184;

    // 0x140ce32b7: mov ecx, esi
    *(bytes<0>*)<sym> = t1072;

    // 0x140ce32d3: cmp r14, rcx
    *(bytes<0>*)<sym> = t1073;

    // 0x140ce32de: movzx eax, al
    *(bytes<0>*)<sym> = t1074;
    *(bytes<0>*)<sym> = t1075;

    // 0x140ce32e1: and ecx, eax
    *(bytes<0>*)<sym> = t1076;

    // 0x140ce3306: mov ecx, esi
    *(bytes<0>*)<sym> = t1077;

    // 0x140ce3315: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = t1078;
    *(uint8_t*)0x7fff001fecd6 = t1079;
    *(uint8_t*)0x7fff001fecd5 = t1080;
    *(uint8_t*)0x7fff001fecd4 = t1081;
    *(uint8_t*)0x7fff001fecd3 = t1082;
    *(uint8_t*)0x7fff001fecd2 = t1083;
    *(uint8_t*)0x7fff001fecd1 = t1084;
    *(uint64_t*)0x7fff001fecd0 = v10362;

    // 0x140ce3361: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t1085;
    *(uint8_t*)0x7fff001fedde = t1086;
    *(uint8_t*)0x7fff001feddd = t1087;
    *(uint8_t*)0x7fff001feddc = t1088;
    *(uint8_t*)0x7fff001feddb = t1089;
    *(uint8_t*)0x7fff001fedda = t1090;
    *(uint8_t*)0x7fff001fedd9 = t1091;
    *(uint64_t*)0x7fff001fedd8 = v10478;

    // 0x140ce33d5: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v10597;

    // 0x140ce3407: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t1092;
    *(uint8_t*)0x7fff001fed16 = t1093;
    *(uint8_t*)0x7fff001fed15 = t1094;
    *(uint8_t*)0x7fff001fed14 = t1095;
    *(uint8_t*)0x7fff001fed13 = t1096;
    *(uint8_t*)0x7fff001fed12 = t1097;
    *(uint8_t*)0x7fff001fed11 = t1098;
    *(uint64_t*)0x7fff001fed10 = v10306;

    // 0x140ce3415: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t1099;
    *(uint8_t*)0x7fff001fec9e = t1100;
    *(uint8_t*)0x7fff001fec9d = t1101;
    *(uint8_t*)0x7fff001fec9c = t1102;
    *(uint8_t*)0x7fff001fec9b = t1103;
    *(uint8_t*)0x7fff001fec9a = t1104;
    *(uint8_t*)0x7fff001fec99 = t1105;
    *(uint64_t*)0x7fff001fec98 = v10694;

    // 0x140ce347d: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t1106;
    *(uint8_t*)0x7fff001fed9e = t1107;
    *(uint8_t*)0x7fff001fed9d = t1108;
    *(uint8_t*)0x7fff001fed9c = t1109;
    *(uint8_t*)0x7fff001fed9b = t1110;
    *(uint8_t*)0x7fff001fed9a = t1111;
    *(uint8_t*)0x7fff001fed99 = t1112;
    *(uint64_t*)0x7fff001fed98 = v10834;

    // 0x140ce3501: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t1113;
    *(uint8_t*)0x7fff001fedae = t1114;
    *(uint8_t*)0x7fff001fedad = t1115;
    *(uint8_t*)0x7fff001fedac = t1116;
    *(uint8_t*)0x7fff001fedab = t1117;
    *(uint8_t*)0x7fff001fedaa = t1118;
    *(uint8_t*)0x7fff001feda9 = t1119;
    *(uint64_t*)0x7fff001feda8 = v10815;

    // 0x140ce352d: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t1120;
    *(uint8_t*)0x7fff001fed6e = t1121;
    *(uint8_t*)0x7fff001fed6d = t1122;
    *(uint8_t*)0x7fff001fed6c = t1123;
    *(uint8_t*)0x7fff001fed6b = t1124;
    *(uint8_t*)0x7fff001fed6a = t1125;
    *(uint8_t*)0x7fff001fed69 = t1126;
    *(uint64_t*)0x7fff001fed68 = v11019;

    // 0x140ce3592: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t1127;
    *(uint8_t*)0x7fff001fed76 = t1128;
    *(uint8_t*)0x7fff001fed75 = t1129;
    *(uint8_t*)0x7fff001fed74 = t1130;
    *(uint8_t*)0x7fff001fed73 = t1131;
    *(uint8_t*)0x7fff001fed72 = t1132;
    *(uint8_t*)0x7fff001fed71 = t1133;
    *(uint64_t*)0x7fff001fed70 = v11152;

    // 0x140ce369b: cmp eax, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = 0x2b3e6;

    // 0x140ce370f: mov qword ptr [rbp - 0x1a8], rax
    *(uint64_t*)0x7fff001fec88 = v11601;

    // 0x140ce3746: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v11638;

    // 0x140ce3776: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v11681;

    // 0x140ce37bc: mov qword ptr [rbp - 0x1b8], r10
    *(uint64_t*)0x7fff001fec78 = v11784;

    // 0x140ce37c6: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v11799;

    // 0x140ce37d0: mov qword ptr [rbp - 0x1b0], r9
    *(uint64_t*)0x7fff001fec80 = v11818;

    // 0x140ce380a: cmp dil, bl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x140ce3815: cmp sil, bl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x140ce384a: cmp r14b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce3855: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce3863: cmp r13b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce386f: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce388f: mov dword ptr [rbp - 0x1a0], r11d
    *(uint32_t*)0x7fff001fec90 = 0xeda64000;

    // 0x140ce38a2: mov dword ptr [rbp - 0x190], eax
    *(uint32_t*)0x7fff001feca0 = 0x2f;

    // 0x140ce38cf: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v12226;

    // 0x140ce3916: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbb = 0x89;
    *(uint8_t*)0x7fff001fecba = 0x9c;
    *(uint8_t*)0x7fff001fecb9 = 0xea;
    *(uint64_t*)0x7fff001fecb8 = v12310;

    // 0x140ce3923: mov dword ptr [rbp - 0x180], esi
    *(uint32_t*)0x7fff001fecb0 = 0xc7d28976;

    // 0x140ce3930: mov dword ptr [rbp - 0x188], esi
    *(uint32_t*)0x7fff001feca8 = 0x28976;

    // 0x140ce3941: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v12357;

    // 0x140ce3957: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v12386;

    // 0x140ce396a: cmp dl, r12b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x140ce3971: cmp r9b, r15b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x140ce398e: cmp al, r15b
    *(bytes<0>*)<sym> = 0xfa;

    // 0x140ce39ac: test r14b, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x140ce39b6: cmp byte ptr [rbp - 0x50], r12b
    *(bytes<0>*)<sym> = 0xfa;

    // 0x140ce39c1: test r14b, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x140ce39d5: cmp r10b, r12b
    *(bytes<0>*)<sym> = 0xfa;

    // 0x140ce39dc: test r8b, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x140ce3a2e: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce3a35: cmp edx, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce3a87: mov dword ptr [rbp - 0x6c], esi
    *(uint32_t*)0x7fff001fedc4 = 0x5289e;

    // 0x140ce3a91: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x5289e;

    // 0x140ce3b0f: mov dword ptr [rbp - 0x64], esi
    *(uint32_t*)0x7fff001fedcc = 0x178282;

    // 0x140ce3b63: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x344d258d;

    // 0x140ce3b9f: cmp esi, r12d
    *(bytes<0>*)<sym> = 0xfffca400;

    // 0x140ce3bcd: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x1024;

    // 0x140ce3bd4: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0xd13;

    // 0x140ce3c2d: cmp eax, r12d
    *(bytes<0>*)<sym> = 0xffffac00;

    // 0x140ce3c73: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x24002;

    // 0x140ce3c7a: cmp r9d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0xffff3813;

    // 0x140ce3cc3: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x118;

    // 0x140ce3cc9: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x21d9e;

    // 0x140ce3d2a: cmp edi, dword ptr [rbp - 0x188]
    *(bytes<0>*)<sym> = 0x463ec;

    // 0x140ce3d33: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v14021;

    // 0x140ce3d6a: mov dword ptr [rbp - 0x50], esi
    *(uint8_t*)0x7fff001fede3 = 0xae;
    *(uint8_t*)0x7fff001fede2 = 0xf;
    *(uint8_t*)0x7fff001fede1 = 0x80;
    *(uint32_t*)0x7fff001fede0 = 0xae0f8000;

    // 0x140ce3d97: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x140ce3ddb: mov dword ptr [rbp - 4], r11d
    *(uint32_t*)0x7fff001fee2c = 0x28e80;

    // 0x140ce3dea: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0xfffd0000;

    // 0x140ce3e33: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce3e61: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce3e67: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x70000;

    // 0x140ce3e74: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t1134;
    *(uint8_t*)0x7fff001fee46 = t1135;
    *(uint8_t*)0x7fff001fee45 = t1136;
    *(uint8_t*)0x7fff001fee44 = t1137;
    *(uint8_t*)0x7fff001fee43 = t1138;
    *(uint8_t*)0x7fff001fee42 = t1139;
    *(uint8_t*)0x7fff001fee41 = t1140;
    *(uint64_t*)0x7fff001fee40 = v14543;

    // 0x140ce3e7f: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t1141;
    *(uint8_t*)0x7fff001fee4e = t1142;
    *(uint8_t*)0x7fff001fee4d = t1143;
    *(uint8_t*)0x7fff001fee4c = t1144;
    *(uint8_t*)0x7fff001fee4b = t1145;
    *(uint8_t*)0x7fff001fee4a = t1146;
    *(uint8_t*)0x7fff001fee49 = t1147;
    *(uint64_t*)0x7fff001fee48 = v14556;

    // 0x140ce3e8b: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t1148;
    *(uint8_t*)0x7fff001fee76 = t1149;
    *(uint8_t*)0x7fff001fee75 = t1150;
    *(uint8_t*)0x7fff001fee74 = t1151;
    *(uint8_t*)0x7fff001fee73 = t1152;
    *(uint8_t*)0x7fff001fee72 = t1153;
    *(uint8_t*)0x7fff001fee71 = t1154;
    *(uint64_t*)0x7fff001fee70 = v14569;

    // 0x140ce3e97: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t1155;
    *(uint8_t*)0x7fff001feece = t1156;
    *(uint8_t*)0x7fff001feecd = t1157;
    *(uint8_t*)0x7fff001feecc = t1158;
    *(uint8_t*)0x7fff001feecb = t1159;
    *(uint8_t*)0x7fff001feeca = t1160;
    *(uint8_t*)0x7fff001feec9 = t1161;
    *(uint64_t*)0x7fff001feec8 = v14582;

    // 0x140ce3ea9: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t1162;
    *(uint8_t*)0x7fff001fef2e = t1163;
    *(uint8_t*)0x7fff001fef2d = t1164;
    *(uint8_t*)0x7fff001fef2c = t1165;
    *(uint8_t*)0x7fff001fef2b = t1166;
    *(uint8_t*)0x7fff001fef2a = t1167;
    *(uint8_t*)0x7fff001fef29 = t1168;
    *(uint64_t*)0x7fff001fef28 = v14603;

    // 0x140ce3efd: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce3f07: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce3f14: mov qword ptr [r12 + 0xf0], r10
    *(uint64_t*)0x7fff001fef30 = v14765;

    // 0x140ce3f45: cmp r9b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce3f52: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce3f60: cmp r11b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce3f6b: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce401c: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce4022: mov qword ptr [r12 + 0x108], r9
    *(uint64_t*)0x7fff001fef48 = v15122;

    // 0x140ce402a: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce40a4: mov qword ptr [r12 + 0x128], rcx
    *(uint64_t*)0x7fff001fef68 = v15331;

    // 0x140ce40dd: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1169;
    *(uint8_t*)0x7fff001fefb6 = t1170;
    *(uint8_t*)0x7fff001fefb5 = t1171;
    *(uint8_t*)0x7fff001fefb4 = t1172;
    *(uint8_t*)0x7fff001fefb3 = t1173;
    *(uint8_t*)0x7fff001fefb2 = t1174;
    *(uint8_t*)0x7fff001fefb1 = t1175;
    *(uint64_t*)0x7fff001fefb0 = v15395;

    // 0x140ce41a8: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1176;
    *(uint8_t*)0x7fff001fefde = t1177;
    *(uint8_t*)0x7fff001fefdd = t1178;
    *(uint8_t*)0x7fff001fefdc = t1179;
    *(uint8_t*)0x7fff001fefdb = t1180;
    *(uint8_t*)0x7fff001fefda = t1181;
    *(uint8_t*)0x7fff001fefd9 = t1182;
    *(uint64_t*)0x7fff001fefd8 = v15622;

    // 0x140ce41ba: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v15641;

    // 0x140ce41cc: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v15654;

    // 0x140ce4213: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t1183;
    *(uint8_t*)0x7fff001feff6 = t1184;
    *(uint8_t*)0x7fff001feff5 = t1185;
    *(uint8_t*)0x7fff001feff4 = t1186;
    *(uint8_t*)0x7fff001feff3 = t1187;
    *(uint8_t*)0x7fff001feff2 = t1188;
    *(uint8_t*)0x7fff001feff1 = t1189;
    *(uint64_t*)0x7fff001feff0 = v15723;

    // 0x14048b4f9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xb4;
    *(uint64_t*)0x7fff001feff8 = 0x14048b4fd;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t1190;
    *(uint8_t*)0x7fff001feff6 = t1191;
    *(uint8_t*)0x7fff001feff5 = t1192;
    *(uint8_t*)0x7fff001feff4 = t1193;
    *(uint8_t*)0x7fff001feff3 = t1194;
    *(uint8_t*)0x7fff001feff2 = t1195;
    *(uint8_t*)0x7fff001feff1 = t1196;
    *(uint64_t*)0x7fff001feff0 = v15954;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t1197;
    *(uint8_t*)0x7fff001fefee = t1198;
    *(uint8_t*)0x7fff001fefed = t1199;
    *(uint8_t*)0x7fff001fefec = t1200;
    *(uint8_t*)0x7fff001fefeb = t1201;
    *(uint8_t*)0x7fff001fefea = t1202;
    *(uint8_t*)0x7fff001fefe9 = t1203;
    *(uint64_t*)0x7fff001fefe8 = v15930;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t1204;
    *(uint8_t*)0x7fff001fefe6 = t1205;
    *(uint8_t*)0x7fff001fefe5 = t1206;
    *(uint8_t*)0x7fff001fefe4 = t1207;
    *(uint8_t*)0x7fff001fefe3 = t1208;
    *(uint8_t*)0x7fff001fefe2 = t1209;
    *(uint8_t*)0x7fff001fefe1 = t1210;
    *(uint64_t*)0x7fff001fefe0 = v15938;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t1211;
    *(uint8_t*)0x7fff001fefde = t1212;
    *(uint8_t*)0x7fff001fefdd = t1213;
    *(uint8_t*)0x7fff001fefdc = t1214;
    *(uint8_t*)0x7fff001fefdb = t1215;
    *(uint8_t*)0x7fff001fefda = t1216;
    *(uint8_t*)0x7fff001fefd9 = t1217;
    *(uint64_t*)0x7fff001fefd8 = v15970;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t1218;
    *(uint8_t*)0x7fff001fefd6 = t1219;
    *(uint8_t*)0x7fff001fefd5 = t1220;
    *(uint8_t*)0x7fff001fefd4 = t1221;
    *(uint8_t*)0x7fff001fefd3 = t1222;
    *(uint8_t*)0x7fff001fefd2 = t1223;
    *(uint8_t*)0x7fff001fefd1 = t1224;
    *(uint64_t*)0x7fff001fefd0 = v15968;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v15974;

    // 0x14048b505: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xb5;
    *(uint64_t*)0x7fff001fee38 = 0x14048b50a;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t1225;
    *(uint8_t*)0x7fff001fee4e = t1226;
    *(uint8_t*)0x7fff001fee4d = t1227;
    *(uint8_t*)0x7fff001fee4c = t1228;
    *(uint8_t*)0x7fff001fee4b = t1229;
    *(uint8_t*)0x7fff001fee4a = t1230;
    *(uint8_t*)0x7fff001fee49 = t1231;
    *(uint64_t*)0x7fff001fee48 = v16085;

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
    *(uint8_t*)0x7fff001fee77 = t1232;
    *(uint8_t*)0x7fff001fee76 = t1233;
    *(uint8_t*)0x7fff001fee75 = t1234;
    *(uint8_t*)0x7fff001fee74 = t1235;
    *(uint8_t*)0x7fff001fee73 = t1236;
    *(uint8_t*)0x7fff001fee72 = t1237;
    *(uint8_t*)0x7fff001fee71 = t1238;
    *(uint64_t*)0x7fff001fee70 = v16070;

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
    *(uint64_t*)0x7fff001fee88 = v15928;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t1239;
    *(uint8_t*)0x7fff001fee96 = t1240;
    *(uint8_t*)0x7fff001fee95 = t1241;
    *(uint8_t*)0x7fff001fee94 = t1242;
    *(uint8_t*)0x7fff001fee93 = t1243;
    *(uint8_t*)0x7fff001fee92 = t1244;
    *(uint8_t*)0x7fff001fee91 = t1245;
    *(uint64_t*)0x7fff001fee90 = v16127;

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
    *(uint8_t*)0x7fff001feecf = t1246;
    *(uint8_t*)0x7fff001feece = t1247;
    *(uint8_t*)0x7fff001feecd = t1248;
    *(uint8_t*)0x7fff001feecc = t1249;
    *(uint8_t*)0x7fff001feecb = t1250;
    *(uint8_t*)0x7fff001feeca = t1251;
    *(uint8_t*)0x7fff001feec9 = t1252;
    *(uint64_t*)0x7fff001feec8 = v16124;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v16066;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v16342;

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
    *(uint64_t*)0x7fff001fee30 = v16356;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v16390;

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
    *(uint64_t*)0x7fff001fee28 = v16403;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t1253;
    *(uint8_t*)0x7fff001fee26 = t1254;
    *(uint8_t*)0x7fff001fee25 = t1255;
    *(uint8_t*)0x7fff001fee24 = t1256;
    *(uint8_t*)0x7fff001fee23 = t1257;
    *(uint8_t*)0x7fff001fee22 = t1258;
    *(uint8_t*)0x7fff001fee21 = t1259;
    *(uint64_t*)0x7fff001fee20 = v16118;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v16465;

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
    *(uint8_t*)0x7fff001fef2f = t1260;
    *(uint8_t*)0x7fff001fef2e = t1261;
    *(uint8_t*)0x7fff001fef2d = t1262;
    *(uint8_t*)0x7fff001fef2c = t1263;
    *(uint8_t*)0x7fff001fef2b = t1264;
    *(uint8_t*)0x7fff001fef2a = t1265;
    *(uint8_t*)0x7fff001fef29 = t1266;
    *(uint64_t*)0x7fff001fef28 = v15948;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0xff;
    *(uint8_t*)0x7fff001fef36 = 0x51;
    *(uint8_t*)0x7fff001fef35 = 0xaf;
    *(uint8_t*)0x7fff001fef34 = 0xd7;
    *(uint8_t*)0x7fff001fef33 = 0xed;
    *(uint8_t*)0x7fff001fef32 = 0x55;
    *(uint8_t*)0x7fff001fef31 = 0x8c;
    *(uint64_t*)0x7fff001fef30 = v16481;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t1267;
    *(uint8_t*)0x7fff001fef3e = t1268;
    *(uint8_t*)0x7fff001fef3d = t1269;
    *(uint8_t*)0x7fff001fef3c = t1270;
    *(uint8_t*)0x7fff001fef3b = t1271;
    *(uint8_t*)0x7fff001fef3a = t1272;
    *(uint8_t*)0x7fff001fef39 = t1273;
    *(uint64_t*)0x7fff001fef38 = v15952;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t1274;
    *(uint8_t*)0x7fff001fef46 = t1275;
    *(uint8_t*)0x7fff001fef45 = t1276;
    *(uint8_t*)0x7fff001fef44 = t1277;
    *(uint8_t*)0x7fff001fef43 = t1278;
    *(uint8_t*)0x7fff001fef42 = t1279;
    *(uint8_t*)0x7fff001fef41 = t1280;
    *(uint64_t*)0x7fff001fef40 = v16130;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v15956;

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
    *(uint8_t*)0x7fff001fef67 = t1281;
    *(uint8_t*)0x7fff001fef66 = t1282;
    *(uint8_t*)0x7fff001fef65 = t1283;
    *(uint8_t*)0x7fff001fef64 = t1284;
    *(uint8_t*)0x7fff001fef63 = t1285;
    *(uint8_t*)0x7fff001fef62 = t1286;
    *(uint8_t*)0x7fff001fef61 = t1287;
    *(uint64_t*)0x7fff001fef60 = v15960;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v15962;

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
    *(uint8_t*)0x7fff001fef97 = t1288;
    *(uint8_t*)0x7fff001fef96 = t1289;
    *(uint8_t*)0x7fff001fef95 = t1290;
    *(uint8_t*)0x7fff001fef94 = t1291;
    *(uint8_t*)0x7fff001fef93 = t1292;
    *(uint8_t*)0x7fff001fef92 = t1293;
    *(uint8_t*)0x7fff001fef91 = t1294;
    *(uint64_t*)0x7fff001fef90 = v16478;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t1295;
    *(uint8_t*)0x7fff001fef9e = t1296;
    *(uint8_t*)0x7fff001fef9d = t1297;
    *(uint8_t*)0x7fff001fef9c = t1298;
    *(uint8_t*)0x7fff001fef9b = t1299;
    *(uint8_t*)0x7fff001fef9a = t1300;
    *(uint8_t*)0x7fff001fef99 = t1301;
    *(uint64_t*)0x7fff001fef98 = v16121;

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
    *(uint8_t*)0x7fff001fefb7 = t1302;
    *(uint8_t*)0x7fff001fefb6 = t1303;
    *(uint8_t*)0x7fff001fefb5 = t1304;
    *(uint8_t*)0x7fff001fefb4 = t1305;
    *(uint8_t*)0x7fff001fefb3 = t1306;
    *(uint8_t*)0x7fff001fefb2 = t1307;
    *(uint8_t*)0x7fff001fefb1 = t1308;
    *(uint64_t*)0x7fff001fefb0 = v15974;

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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14048b514: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v16752;

    // 0x141148e78: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x87;
    *(uint8_t*)0x7fff001fee46 = 0xb7;
    *(uint8_t*)0x7fff001fee45 = 0x2e;
    *(uint8_t*)0x7fff001fee44 = 0xf1;
    *(uint8_t*)0x7fff001fee43 = 0x6b;
    *(uint8_t*)0x7fff001fee42 = 0xa4;
    *(uint8_t*)0x7fff001fee41 = 0x29;
    *(uint64_t*)0x7fff001fee40 = v16785;

    // 0x141148e89: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xa7;
    *(uint8_t*)0x7fff001fefde = 0xe2;
    *(uint8_t*)0x7fff001fefdd = 0x5f;
    *(uint8_t*)0x7fff001fefdc = 0xb0;
    *(uint8_t*)0x7fff001fefdb = 0x2a;
    *(uint8_t*)0x7fff001fefda = 0xa1;
    *(uint8_t*)0x7fff001fefd9 = 0x67;
    *(uint64_t*)0x7fff001fefd8 = v16806;

    // 0x1408cf479: push rbp
    *(uint8_t*)0x7fff001fee37 = t1281;
    *(uint8_t*)0x7fff001fee36 = t1282;
    *(uint8_t*)0x7fff001fee35 = t1283;
    *(uint8_t*)0x7fff001fee34 = t1284;
    *(uint8_t*)0x7fff001fee33 = t1285;
    *(uint8_t*)0x7fff001fee32 = t1286;
    *(uint8_t*)0x7fff001fee31 = t1287;
    *(uint64_t*)0x7fff001fee30 = v15960;

    // 0x1408cf488: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x87;
    *(uint8_t*)0x7fff001fecae = 0xb7;
    *(uint8_t*)0x7fff001fecad = 0x2e;
    *(uint8_t*)0x7fff001fecac = 0xf1;
    *(uint8_t*)0x7fff001fecab = 0x6b;
    *(uint8_t*)0x7fff001fecaa = 0xa4;
    *(uint8_t*)0x7fff001feca9 = 0x29;
    *(uint64_t*)0x7fff001feca8 = v16867;

    // 0x1408cf494: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t1309;
    *(uint8_t*)0x7fff001fecee = t1310;
    *(uint8_t*)0x7fff001feced = t1311;
    *(uint8_t*)0x7fff001fecec = t1312;
    *(uint8_t*)0x7fff001feceb = t1313;
    *(uint8_t*)0x7fff001fecea = t1314;
    *(uint8_t*)0x7fff001fece9 = t1315;
    *(uint64_t*)0x7fff001fece8 = v16880;

    // 0x1408cf4a0: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t1316;
    *(uint8_t*)0x7fff001fed36 = t1317;
    *(uint8_t*)0x7fff001fed35 = t1318;
    *(uint8_t*)0x7fff001fed34 = t1319;
    *(uint8_t*)0x7fff001fed33 = t1320;
    *(uint8_t*)0x7fff001fed32 = t1321;
    *(uint8_t*)0x7fff001fed31 = t1322;
    *(uint64_t*)0x7fff001fed30 = v16893;

    // 0x1408cf4d0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8f59cc4a653effc3;

    // 0x1408cf4d9: mov qword ptr [rbp - 0x298], rdx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v16936;

    // 0x1408cf4ec: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8f59cc4a653effc4;

    // 0x1408cf51d: mov qword ptr [rbp - 0x2b0], rcx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x60;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x4;
    *(uint64_t*)0x7fff001feb80 = v17006;

    // 0x1408cf52b: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t1323;
    *(uint8_t*)0x7fff001fed3e = t1324;
    *(uint8_t*)0x7fff001fed3d = t1325;
    *(uint8_t*)0x7fff001fed3c = t1326;
    *(uint8_t*)0x7fff001fed3b = t1327;
    *(uint8_t*)0x7fff001fed3a = t1328;
    *(uint8_t*)0x7fff001fed39 = t1329;
    *(uint64_t*)0x7fff001fed38 = v16906;

    // 0x1408cf535: mov qword ptr [rbp - 0x258], r12
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x7f;
    *(uint8_t*)0x7fff001febdc = 0xff;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x1f;
    *(uint8_t*)0x7fff001febd9 = 0xee;
    *(uint64_t*)0x7fff001febd8 = v16748;

    // 0x1408cf544: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x40;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x3d;
    *(uint64_t*)0x7fff001fecb0 = v17061;

    // 0x1408cf553: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = t1330;
    *(uint8_t*)0x7fff001feba6 = t1331;
    *(uint8_t*)0x7fff001feba5 = t1332;
    *(uint8_t*)0x7fff001feba4 = t1333;
    *(uint8_t*)0x7fff001feba3 = t1334;
    *(uint8_t*)0x7fff001feba2 = t1335;
    *(uint8_t*)0x7fff001feba1 = t1336;
    *(uint64_t*)0x7fff001feba0 = v17074;

    // 0x1408cf56a: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v17089;

    // 0x1408cf579: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = t1337;
    *(uint8_t*)0x7fff001febae = t1338;
    *(uint8_t*)0x7fff001febad = t1339;
    *(uint8_t*)0x7fff001febac = t1340;
    *(uint8_t*)0x7fff001febab = t1341;
    *(uint8_t*)0x7fff001febaa = t1342;
    *(uint8_t*)0x7fff001feba9 = t1343;
    *(uint64_t*)0x7fff001feba8 = v17102;

    // 0x1408cf588: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t1344;
    *(uint8_t*)0x7fff001fecf6 = t1345;
    *(uint8_t*)0x7fff001fecf5 = t1346;
    *(uint8_t*)0x7fff001fecf4 = t1347;
    *(uint8_t*)0x7fff001fecf3 = t1348;
    *(uint8_t*)0x7fff001fecf2 = t1349;
    *(uint8_t*)0x7fff001fecf1 = t1350;
    *(uint64_t*)0x7fff001fecf0 = v17115;

    // 0x1408cf597: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb8f = t1351;
    *(uint8_t*)0x7fff001feb8e = t1352;
    *(uint8_t*)0x7fff001feb8d = t1353;
    *(uint8_t*)0x7fff001feb8c = t1354;
    *(uint8_t*)0x7fff001feb8b = t1355;
    *(uint8_t*)0x7fff001feb8a = t1356;
    *(uint8_t*)0x7fff001feb89 = t1357;
    *(uint64_t*)0x7fff001feb88 = v17128;

    // 0x1408cf5b0: movzx esi, byte ptr [rcx + rax]
    *(bytes<0>*)<sym> = t1358;

    // 0x1408cf5b4: mov qword ptr [rbp - 0x280], rsi
    *(uint8_t*)0x7fff001febb7 = t1359;
    *(uint8_t*)0x7fff001febb6 = t1360;
    *(uint8_t*)0x7fff001febb5 = t1361;
    *(uint8_t*)0x7fff001febb4 = t1362;
    *(uint8_t*)0x7fff001febb3 = t1363;
    *(uint8_t*)0x7fff001febb2 = t1364;
    *(uint8_t*)0x7fff001febb1 = t1365;
    *(uint64_t*)0x7fff001febb0 = v17146;

    // 0x1408cf5c8: mov qword ptr [rbp - 0x230], r11
    *(uint8_t*)0x7fff001fec07 = t1366;
    *(uint8_t*)0x7fff001fec06 = t1367;
    *(uint8_t*)0x7fff001fec05 = t1368;
    *(uint8_t*)0x7fff001fec04 = t1369;
    *(uint8_t*)0x7fff001fec03 = t1370;
    *(uint8_t*)0x7fff001fec02 = t1371;
    *(uint8_t*)0x7fff001fec01 = t1372;
    *(uint64_t*)0x7fff001fec00 = v16986;

    // 0x1408cf5e2: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v16970;

    // 0x1408cf658: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v17316;

    // 0x1408cf65f: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v17334;

    // 0x1408cf673: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x2b100aabb42ac263;

    // 0x1408cf67a: mov qword ptr [rbp - 0x278], r9
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v17370;

    // 0x1408cf68e: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x2b100aabb42ac264;

    // 0x1408cf695: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v17400;

    // 0x1408cf6aa: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = t1373;
    *(uint8_t*)0x7fff001febc6 = t1374;
    *(uint8_t*)0x7fff001febc5 = t1375;
    *(uint8_t*)0x7fff001febc4 = t1376;
    *(uint8_t*)0x7fff001febc3 = t1377;
    *(uint8_t*)0x7fff001febc2 = t1378;
    *(uint8_t*)0x7fff001febc1 = t1379;
    *(uint64_t*)0x7fff001febc0 = v17415;

    // 0x1408cf6c5: mov eax, dword ptr [rax + rdx]
    *(bytes<0>*)<sym> = t1380;

    // 0x1408cf6c8: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t1381;
    *(uint8_t*)0x7fff001fedce = t1382;
    *(uint8_t*)0x7fff001fedcd = t1383;
    *(uint8_t*)0x7fff001fedcc = t1384;
    *(uint8_t*)0x7fff001fedcb = t1131;
    *(uint8_t*)0x7fff001fedca = t1132;
    *(uint8_t*)0x7fff001fedc9 = t1133;
    *(uint64_t*)0x7fff001fedc8 = v17450;

    // 0x1408cf71a: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v17537;

    // 0x1408cf745: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x52;
    *(uint8_t*)0x7fff001fedf6 = 0x8f;
    *(uint8_t*)0x7fff001fedf5 = 0x9f;
    *(uint8_t*)0x7fff001fedf4 = 0x15;
    *(uint64_t*)0x7fff001fedf0 = v17589;

    // 0x1408cf770: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x64;
    *(uint8_t*)0x7fff001fed96 = 0xca;
    *(uint8_t*)0x7fff001fed95 = 0x24;
    *(uint8_t*)0x7fff001fed94 = 0xc0;
    *(uint64_t*)0x7fff001fed90 = v17641;

    // 0x1408cf79e: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v17693;

    // 0x1408cf7b5: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0xa7;
    *(uint8_t*)0x7fff001fed7e = 0xe2;
    *(uint8_t*)0x7fff001fed7d = 0x5f;
    *(uint8_t*)0x7fff001fed7c = 0xb0;
    *(uint8_t*)0x7fff001fed7b = 0x2a;
    *(uint8_t*)0x7fff001fed7a = 0xa1;
    *(uint8_t*)0x7fff001fed79 = 0x67;
    *(uint64_t*)0x7fff001fed78 = v16908;

    // 0x1408cf7c9: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = 0xa7;
    *(uint8_t*)0x7fff001fec2e = 0xf9;
    *(uint8_t*)0x7fff001fec2d = 0x10;
    *(uint8_t*)0x7fff001fec2c = 0xd0;
    *(uint8_t*)0x7fff001fec2b = 0x67;
    *(uint8_t*)0x7fff001fec2a = 0xd8;
    *(uint8_t*)0x7fff001fec29 = 0xb3;
    *(uint64_t*)0x7fff001fec28 = v17736;

    // 0x1408cf7dd: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0xae;
    *(uint8_t*)0x7fff001fec35 = 0xd0;
    *(uint8_t*)0x7fff001fec34 = 0x27;
    *(uint8_t*)0x7fff001fec33 = 0x12;
    *(uint8_t*)0x7fff001fec32 = 0xca;
    *(uint8_t*)0x7fff001fec31 = 0x60;
    *(uint64_t*)0x7fff001fec30 = v17767;

    // 0x1408cf80b: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x1408cf83a: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408cf841: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v17885;

    // 0x1408cf852: mov eax, dword ptr [rdi + rcx]
    *(bytes<0>*)<sym> = t1380;

    // 0x1408cf855: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t1385;
    *(uint8_t*)0x7fff001fed6e = t1386;
    *(uint8_t*)0x7fff001fed6d = t1387;
    *(uint8_t*)0x7fff001fed6c = t1388;
    *(uint8_t*)0x7fff001fed6b = t1131;
    *(uint8_t*)0x7fff001fed6a = t1132;
    *(uint8_t*)0x7fff001fed69 = t1133;
    *(uint64_t*)0x7fff001fed68 = v17944;

    // 0x1408cf87c: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408cf895: mov qword ptr [rbp - 0x1d8], r9
    *(uint8_t*)0x7fff001fec5f = 0xff;
    *(uint8_t*)0x7fff001fec5e = 0x51;
    *(uint8_t*)0x7fff001fec5d = 0xaf;
    *(uint8_t*)0x7fff001fec5c = 0xd7;
    *(uint8_t*)0x7fff001fec5b = 0xed;
    *(uint8_t*)0x7fff001fec5a = 0x55;
    *(uint8_t*)0x7fff001fec59 = 0x8c;
    *(uint64_t*)0x7fff001fec58 = v18029;

    // 0x1408cf8a2: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v17782;

    // 0x1408cf8aa: mov qword ptr [rbp - 0x1d0], r14
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0xae;
    *(uint8_t*)0x7fff001fec65 = 0xd0;
    *(uint8_t*)0x7fff001fec64 = 0x27;
    *(uint8_t*)0x7fff001fec63 = 0x12;
    *(uint8_t*)0x7fff001fec62 = 0xca;
    *(uint8_t*)0x7fff001fec61 = 0x60;
    *(uint64_t*)0x7fff001fec60 = v18068;

    // 0x1408cf8c0: mov dword ptr [rbp - 0x170], ecx
    *(uint8_t*)0x7fff001fecc3 = 0x44;
    *(uint8_t*)0x7fff001fecc2 = 0x5d;
    *(uint8_t*)0x7fff001fecc1 = 0x76;
    *(uint32_t*)0x7fff001fecc0 = 0x445d7664;

    // 0x1408cf8cf: cmp r13d, 0xc
    *(bytes<0>*)<sym> = 0x158ccd;

    // 0x1408cf8da: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v17848;

    // 0x1408cf8ea: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x1ebf6a;

    // 0x1408cf904: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x1fff6b;

    // 0x1408cf913: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v17991;

    // 0x1408cf926: mov qword ptr [rbp - 0x218], r13
    *(uint8_t*)0x7fff001fec1f = 0xff;
    *(uint8_t*)0x7fff001fec1e = 0x51;
    *(uint8_t*)0x7fff001fec1d = 0xaf;
    *(uint8_t*)0x7fff001fec1c = 0xd7;
    *(uint8_t*)0x7fff001fec1b = 0xed;
    *(uint8_t*)0x7fff001fec1a = 0x55;
    *(uint8_t*)0x7fff001fec19 = 0x8c;
    *(uint64_t*)0x7fff001fec18 = v18267;

    // 0x1408cf93b: and r8d, r10d
    *(bytes<0>*)<sym> = t1389;

    // 0x1408cf93e: lea edi, [r14 + r10]
    *(bytes<0>*)<sym> = t1390;

    // 0x1408cf942: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t1391;
    *(uint8_t*)0x7fff001fed9e = t1392;
    *(uint8_t*)0x7fff001fed9d = t1393;
    *(uint8_t*)0x7fff001fed9c = t1394;
    *(uint8_t*)0x7fff001fed9b = t1395;
    *(uint8_t*)0x7fff001fed9a = t1396;
    *(uint8_t*)0x7fff001fed99 = t1397;
    *(uint64_t*)0x7fff001fed98 = v18292;

    // 0x1408cf949: mov dword ptr [rbp - 0x4c], edi
    *(uint8_t*)0x7fff001fede7 = t1398;
    *(uint8_t*)0x7fff001fede6 = t1399;
    *(uint8_t*)0x7fff001fede5 = t1400;
    *(uint8_t*)0x7fff001fede4 = t1401;
    *(uint32_t*)0x7fff001fede4 = v18299;

    // 0x1408cf94e: sub eax, r8d
    *(bytes<0>*)<sym> = t1402;

    // 0x1408cf951: sub eax, r8d
    *(bytes<0>*)<sym> = t1403;

    // 0x1408cf962: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0xae;
    *(uint8_t*)0x7fff001fec25 = 0xd0;
    *(uint8_t*)0x7fff001fec24 = 0x27;
    *(uint8_t*)0x7fff001fec23 = 0x12;
    *(uint8_t*)0x7fff001fec22 = 0xca;
    *(uint8_t*)0x7fff001fec21 = 0x60;
    *(uint64_t*)0x7fff001fec20 = v18350;

    // 0x1408cf972: and r10d, r9d
    *(bytes<0>*)<sym> = t1404;

    // 0x1408cf975: and edi, r9d
    *(bytes<0>*)<sym> = t1405;

    // 0x1408cf97b: and r13d, r9d
    *(bytes<0>*)<sym> = t1406;

    // 0x1408cf983: lea ecx, [rax + rsi]
    *(bytes<0>*)<sym> = t1407;

    // 0x1408cf989: mov dword ptr [rbp - 0x174], ecx
    *(uint8_t*)0x7fff001fecbf = t1408;
    *(uint8_t*)0x7fff001fecbe = t1409;
    *(uint8_t*)0x7fff001fecbd = t1410;
    *(uint8_t*)0x7fff001fecbc = t1411;
    *(uint32_t*)0x7fff001fecbc = v18397;

    // 0x1408cf98f: and ecx, r9d
    *(bytes<0>*)<sym> = t1412;

    // 0x1408cf992: shr r14d, 0x14
    *(bytes<0>*)<sym> = t1413;

    // 0x1408cf996: mov qword ptr [rbp - 0x268], r14
    *(uint8_t*)0x7fff001febcf = t1414;
    *(uint8_t*)0x7fff001febce = t1415;
    *(uint8_t*)0x7fff001febcd = t1416;
    *(uint8_t*)0x7fff001febcc = t1417;
    *(uint8_t*)0x7fff001febcb = t1418;
    *(uint8_t*)0x7fff001febca = t1419;
    *(uint8_t*)0x7fff001febc9 = t1420;
    *(uint64_t*)0x7fff001febc8 = v18418;

    // 0x1408cf99d: shr r11d, 0x14
    *(bytes<0>*)<sym> = t1421;

    // 0x1408cf9a1: mov qword ptr [rbp - 0x260], r11
    *(uint8_t*)0x7fff001febd7 = t1422;
    *(uint8_t*)0x7fff001febd6 = t1423;
    *(uint8_t*)0x7fff001febd5 = t1424;
    *(uint8_t*)0x7fff001febd4 = t1425;
    *(uint8_t*)0x7fff001febd3 = t1426;
    *(uint8_t*)0x7fff001febd2 = t1427;
    *(uint8_t*)0x7fff001febd1 = t1428;
    *(uint64_t*)0x7fff001febd0 = v18437;

    // 0x1408cf9ab: shr eax, 0x13
    *(bytes<0>*)<sym> = t1429;

    // 0x1408cf9ae: mov dword ptr [rbp - 0x24], eax
    *(uint8_t*)0x7fff001fee0f = t1430;
    *(uint8_t*)0x7fff001fee0e = t1431;
    *(uint8_t*)0x7fff001fee0d = t1432;
    *(uint8_t*)0x7fff001fee0c = t1433;
    *(uint32_t*)0x7fff001fee0c = v18457;

    // 0x1408cf9b1: lea r9d, [r14 + r11]
    *(bytes<0>*)<sym> = t1434;

    // 0x1408cf9b5: mov dword ptr [rbp - 0x80], r9d
    *(uint8_t*)0x7fff001fedb3 = t1435;
    *(uint8_t*)0x7fff001fedb2 = t1436;
    *(uint8_t*)0x7fff001fedb1 = t1437;
    *(uint32_t*)0x7fff001fedb0 = v18472;

    // 0x1408cf9b9: sub r9d, eax
    *(bytes<0>*)<sym> = t1438;

    // 0x1408cf9be: cmp r10d, edi
    *(bytes<0>*)<sym> = t1439;

    // 0x1408cf9c4: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v18506;

    // 0x1408cf9cb: add r9d, eax
    *(bytes<0>*)<sym> = t1440;

    // 0x1408cf9d1: cmp r13d, edi
    *(bytes<0>*)<sym> = t1441;

    // 0x1408cf9d8: mov dword ptr [rbp - 0xd8], r10d
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = t1442;

    // 0x1408cf9df: sub r9d, r10d
    *(bytes<0>*)<sym> = t1443;

    // 0x1408cf9e5: mov dword ptr [rbp - 0x7c], r13d
    *(uint8_t*)0x7fff001fedb7 = t1444;
    *(uint8_t*)0x7fff001fedb6 = t1445;
    *(uint8_t*)0x7fff001fedb5 = t1446;
    *(uint8_t*)0x7fff001fedb4 = t1447;
    *(uint32_t*)0x7fff001fedb4 = v18387;

    // 0x1408cf9e9: shr edi, 0x13
    *(bytes<0>*)<sym> = t1448;

    // 0x1408cf9ec: lea r10d, [r9 + r9]
    *(bytes<0>*)<sym> = t1449;

    // 0x1408cf9f0: and r10d, 0xab4
    *(bytes<0>*)<sym> = t1450;

    // 0x1408cf9f7: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t1451;
    *(uint8_t*)0x7fff001fed46 = t1452;
    *(uint8_t*)0x7fff001fed45 = t1453;
    *(uint8_t*)0x7fff001fed44 = t1454;
    *(uint8_t*)0x7fff001fed43 = t1455;
    *(uint8_t*)0x7fff001fed42 = t1456;
    *(uint8_t*)0x7fff001fed41 = t1457;
    *(uint64_t*)0x7fff001fed40 = v18400;

    // 0x1408cf9fe: and esi, edx
    *(bytes<0>*)<sym> = t1458;

    // 0x1408cfa00: add esi, esi
    *(bytes<0>*)<sym> = t1459;

    // 0x1408cfa02: neg esi
    *(bytes<0>*)<sym> = t1460;

    // 0x1408cfa04: add esi, edx
    *(bytes<0>*)<sym> = t1461;

    // 0x1408cfa06: add esi, 0x79c44
    *(bytes<0>*)<sym> = t1462;

    // 0x1408cfa0c: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t1463;
    *(uint8_t*)0x7fff001fed66 = t1464;
    *(uint8_t*)0x7fff001fed65 = t1465;
    *(uint8_t*)0x7fff001fed64 = t1466;
    *(uint8_t*)0x7fff001fed63 = t1467;
    *(uint8_t*)0x7fff001fed62 = t1468;
    *(uint8_t*)0x7fff001fed61 = t1469;
    *(uint64_t*)0x7fff001fed60 = v18636;

    // 0x1408cfa1b: and r11d, eax
    *(bytes<0>*)<sym> = t1470;

    // 0x1408cfa1e: mov qword ptr [rbp - 0x1f0], r11
    *(uint8_t*)0x7fff001fec47 = t1471;
    *(uint8_t*)0x7fff001fec46 = t1472;
    *(uint8_t*)0x7fff001fec45 = t1473;
    *(uint8_t*)0x7fff001fec44 = t1474;
    *(uint8_t*)0x7fff001fec43 = t1475;
    *(uint8_t*)0x7fff001fec42 = t1476;
    *(uint8_t*)0x7fff001fec41 = t1477;
    *(uint64_t*)0x7fff001fec40 = v18660;

    // 0x1408cfa27: cmp r11d, ecx
    *(bytes<0>*)<sym> = t1478;

    // 0x1408cfa2e: or esi, r10d
    *(bytes<0>*)<sym> = t1479;

    // 0x1408cfa31: cmp ecx, r13d
    *(bytes<0>*)<sym> = t1480;

    // 0x1408cfa34: lea eax, [rdi + r9*2]
    *(bytes<0>*)<sym> = t1481;

    // 0x1408cfa38: mov dword ptr [rbp - 0x128], eax
    *(uint8_t*)0x7fff001fed0b = t1482;
    *(uint8_t*)0x7fff001fed0a = t1483;
    *(uint8_t*)0x7fff001fed09 = t1484;
    *(uint32_t*)0x7fff001fed08 = v18711;

    // 0x1408cfa43: sub r9d, esi
    *(bytes<0>*)<sym> = t1485;

    // 0x1408cfa46: shl r9d, 0x14
    *(bytes<0>*)<sym> = t1486;

    // 0x1408cfa4a: mov qword ptr [rbp - 0x1c8], r9
    *(uint8_t*)0x7fff001fec6f = t1487;
    *(uint8_t*)0x7fff001fec6e = t1488;
    *(uint8_t*)0x7fff001fec6d = t1489;
    *(uint8_t*)0x7fff001fec6c = t1490;
    *(uint8_t*)0x7fff001fec6b = t1491;
    *(uint8_t*)0x7fff001fec6a = t1492;
    *(uint8_t*)0x7fff001fec69 = t1493;
    *(uint64_t*)0x7fff001fec68 = v18739;

    // 0x1408cfa5c: cmp ecx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x10;

    // 0x1408cfa73: cmp esi, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408cfa95: cmp dword ptr [rbp - 0x58], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408cfaa9: mov r10d, dword ptr [rdx + rax]
    *(bytes<0>*)<sym> = t1380;

    // 0x1408cfac1: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0xff;
    *(uint8_t*)0x7fff001fec76 = 0x51;
    *(uint8_t*)0x7fff001fec75 = 0xaf;
    *(uint8_t*)0x7fff001fec74 = 0xd7;
    *(uint8_t*)0x7fff001fec73 = 0xed;
    *(uint8_t*)0x7fff001fec72 = 0x55;
    *(uint8_t*)0x7fff001fec71 = 0x8c;
    *(uint64_t*)0x7fff001fec70 = v18897;

    // 0x1408cfaf8: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v18970;

    // 0x1408cfb11: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v18999;

    // 0x1408cfb20: and ecx, edi
    *(bytes<0>*)<sym> = t1494;

    // 0x1408cfb22: add ecx, ecx
    *(bytes<0>*)<sym> = t1495;

    // 0x1408cfb24: add r11d, r10d
    *(bytes<0>*)<sym> = t1496;

    // 0x1408cfb2a: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v19026;

    // 0x1408cfb34: sub r11d, ecx
    *(bytes<0>*)<sym> = t1497;

    // 0x1408cfb46: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0xae;
    *(uint8_t*)0x7fff001fec7d = 0xd0;
    *(uint8_t*)0x7fff001fec7c = 0x27;
    *(uint8_t*)0x7fff001fec7b = 0x12;
    *(uint8_t*)0x7fff001fec7a = 0xca;
    *(uint8_t*)0x7fff001fec79 = 0x60;
    *(uint64_t*)0x7fff001fec78 = v19088;

    // 0x1408cfb5c: and r10d, ecx
    *(bytes<0>*)<sym> = t1498;

    // 0x1408cfb62: and ecx, 0x266bd
    *(bytes<0>*)<sym> = t1499;

    // 0x1408cfb68: add ecx, ecx
    *(bytes<0>*)<sym> = t1500;

    // 0x1408cfb6a: neg ecx
    *(bytes<0>*)<sym> = t1501;

    // 0x1408cfb6c: add ecx, r11d
    *(bytes<0>*)<sym> = t1502;

    // 0x1408cfb6f: add ecx, 0xa66bd
    *(bytes<0>*)<sym> = t1503;

    // 0x1408cfb75: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t1504;
    *(uint8_t*)0x7fff001fedd6 = t1505;
    *(uint8_t*)0x7fff001fedd5 = t1506;
    *(uint8_t*)0x7fff001fedd4 = t1507;
    *(uint8_t*)0x7fff001fedd3 = t1508;
    *(uint8_t*)0x7fff001fedd2 = t1509;
    *(uint8_t*)0x7fff001fedd1 = t1510;
    *(uint64_t*)0x7fff001fedd0 = v19169;

    // 0x1408cfb79: lea r13d, [r11 + 0xa66bd]
    *(bytes<0>*)<sym> = t1511;

    // 0x1408cfb89: and ecx, r9d
    *(bytes<0>*)<sym> = t1512;

    // 0x1408cfb8c: and r13d, r9d
    *(bytes<0>*)<sym> = t1513;

    // 0x1408cfb95: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t1514;
    *(uint8_t*)0x7fff001fed16 = t1515;
    *(uint8_t*)0x7fff001fed15 = t1516;
    *(uint8_t*)0x7fff001fed14 = t1517;
    *(uint8_t*)0x7fff001fed13 = t1131;
    *(uint8_t*)0x7fff001fed12 = t1132;
    *(uint8_t*)0x7fff001fed11 = t1133;
    *(uint64_t*)0x7fff001fed10 = v19022;

    // 0x1408cfb9c: shr r11d, 0x14
    *(bytes<0>*)<sym> = t1518;

    // 0x1408cfba0: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t1519;
    *(uint8_t*)0x7fff001fee06 = t1520;
    *(uint8_t*)0x7fff001fee05 = t1521;
    *(uint8_t*)0x7fff001fee04 = t1522;
    *(uint8_t*)0x7fff001fee03 = t1523;
    *(uint8_t*)0x7fff001fee02 = t1524;
    *(uint8_t*)0x7fff001fee01 = t1525;
    *(uint64_t*)0x7fff001fee00 = v19227;

    // 0x1408cfba4: cmp r10d, esi
    *(bytes<0>*)<sym> = t1526;

    // 0x1408cfbac: cmp r10d, ecx
    *(bytes<0>*)<sym> = t1527;

    // 0x1408cfbe0: cmp dword ptr [rbp - 0x18], edi
    *(bytes<0>*)<sym> = 0xffff6800;

    // 0x1408cfc09: mov dword ptr [rbp - 0x168], esi
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x9;
    *(uint8_t*)0x7fff001fecc9 = 0x81;
    *(uint32_t*)0x7fff001fecc8 = 0x98165;

    // 0x1408cfc0f: cmp esi, edi
    *(bytes<0>*)<sym> = 0x5a000;

    // 0x1408cfc14: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint64_t*)0x7fff001fee18 = v19413;

    // 0x1408cfc1b: shr edx, 0x13
    *(bytes<0>*)<sym> = t1528;

    // 0x1408cfc1e: mov dword ptr [rbp - 0x78], edx
    *(uint8_t*)0x7fff001fedbb = t1529;
    *(uint8_t*)0x7fff001fedba = t1530;
    *(uint8_t*)0x7fff001fedb9 = t1531;
    *(uint32_t*)0x7fff001fedb8 = v19434;

    // 0x1408cfc2a: mov dword ptr [rbp - 0x16c], eax
    *(uint8_t*)0x7fff001fecc7 = 0x6f;
    *(uint8_t*)0x7fff001fecc6 = 0xfc;
    *(uint8_t*)0x7fff001fecc5 = 0x2e;
    *(uint8_t*)0x7fff001fecc4 = 0x37;
    *(uint32_t*)0x7fff001fecc4 = 0x6ffc2e37;

    // 0x1408cfc30: and eax, edx
    *(bytes<0>*)<sym> = t1532;

    // 0x1408cfc35: sub esi, eax
    *(bytes<0>*)<sym> = t1533;

    // 0x1408cfc39: shr eax, 0x13
    *(bytes<0>*)<sym> = t1534;

    // 0x1408cfc3c: lea edx, [rsi + r11]
    *(bytes<0>*)<sym> = t1535;

    // 0x1408cfc40: lea eax, [rax + rdx*2]
    *(bytes<0>*)<sym> = t1536;

    // 0x1408cfc43: and eax, 0x237
    *(bytes<0>*)<sym> = t1537;

    // 0x1408cfc51: and r9d, edx
    *(bytes<0>*)<sym> = t1538;

    // 0x1408cfc54: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t1539;
    *(uint8_t*)0x7fff001fedd6 = t1540;
    *(uint8_t*)0x7fff001fedd5 = t1541;
    *(uint8_t*)0x7fff001fedd4 = t1542;
    *(uint8_t*)0x7fff001fedd3 = t1543;
    *(uint8_t*)0x7fff001fedd2 = t1544;
    *(uint8_t*)0x7fff001fedd1 = t1545;
    *(uint64_t*)0x7fff001fedd0 = v19515;

    // 0x1408cfc58: cmp r13d, r9d
    *(bytes<0>*)<sym> = t1546;

    // 0x1408cfc5f: cmp r13d, ecx
    *(bytes<0>*)<sym> = t1547;

    // 0x1408cfc70: mov ebx, dword ptr [rcx + rdx]
    *(bytes<0>*)<sym> = t1380;

    // 0x1408cfc84: mov r8d, dword ptr [rcx + rdi]
    *(bytes<0>*)<sym> = t1380;

    // 0x1408cfc8c: sub esi, eax
    *(bytes<0>*)<sym> = t1548;

    // 0x1408cfc8e: shl esi, 0x14
    *(bytes<0>*)<sym> = t1549;

    // 0x1408cfc91: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t1550;
    *(uint8_t*)0x7fff001fec9e = t1551;
    *(uint8_t*)0x7fff001fec9d = t1552;
    *(uint8_t*)0x7fff001fec9c = t1553;
    *(uint8_t*)0x7fff001fec9b = t1554;
    *(uint8_t*)0x7fff001fec9a = t1555;
    *(uint8_t*)0x7fff001fec99 = t1556;
    *(uint64_t*)0x7fff001fec98 = v19589;

    // 0x1408cfc98: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0xff;
    *(uint8_t*)0x7fff001fedc6 = 0x51;
    *(uint8_t*)0x7fff001fedc5 = 0xaf;
    *(uint8_t*)0x7fff001fedc4 = 0xd7;
    *(uint8_t*)0x7fff001fedc3 = 0xed;
    *(uint8_t*)0x7fff001fedc2 = 0x55;
    *(uint8_t*)0x7fff001fedc1 = 0x8c;
    *(uint64_t*)0x7fff001fedc0 = v17757;

    // 0x1408cfca9: cmp edi, 0x14
    *(bytes<0>*)<sym> = 0x158ccd;

    // 0x1408cfcc3: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x1ebf6a;

    // 0x1408cfcec: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x1fff6b;

    // 0x1408cfd09: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = 0xff;
    *(uint8_t*)0x7fff001fec4e = 0x51;
    *(uint8_t*)0x7fff001fec4d = 0xaf;
    *(uint8_t*)0x7fff001fec4c = 0xd7;
    *(uint8_t*)0x7fff001fec4b = 0xed;
    *(uint8_t*)0x7fff001fec4a = 0x55;
    *(uint8_t*)0x7fff001fec49 = 0x8c;
    *(uint64_t*)0x7fff001fec48 = v19764;

    // 0x1408cfd13: and eax, ebx
    *(bytes<0>*)<sym> = t1557;

    // 0x1408cfd15: add eax, eax
    *(bytes<0>*)<sym> = t1558;

    // 0x1408cfd17: lea esi, [r8 + rbx]
    *(bytes<0>*)<sym> = t1559;

    // 0x1408cfd1d: sub esi, eax
    *(bytes<0>*)<sym> = t1560;

    // 0x1408cfd2e: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0xae;
    *(uint8_t*)0x7fff001fec55 = 0xd0;
    *(uint8_t*)0x7fff001fec54 = 0x27;
    *(uint8_t*)0x7fff001fec53 = 0x12;
    *(uint8_t*)0x7fff001fec52 = 0xca;
    *(uint8_t*)0x7fff001fec51 = 0x60;
    *(uint64_t*)0x7fff001fec50 = v19825;

    // 0x1408cfd3b: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t1561;
    *(uint8_t*)0x7fff001fed1e = t1562;
    *(uint8_t*)0x7fff001fed1d = t1563;
    *(uint8_t*)0x7fff001fed1c = t1564;
    *(uint8_t*)0x7fff001fed1b = t1131;
    *(uint8_t*)0x7fff001fed1a = t1132;
    *(uint8_t*)0x7fff001fed19 = t1133;
    *(uint64_t*)0x7fff001fed18 = v19569;

    // 0x1408cfd47: and eax, edx
    *(bytes<0>*)<sym> = t1565;

    // 0x1408cfd4c: mov dword ptr [rbp - 0x74], eax
    *(uint8_t*)0x7fff001fedbf = t1566;
    *(uint8_t*)0x7fff001fedbe = t1567;
    *(uint8_t*)0x7fff001fedbd = t1568;
    *(uint8_t*)0x7fff001fedbc = t1569;
    *(uint32_t*)0x7fff001fedbc = v19857;

    // 0x1408cfd4f: and ecx, edx
    *(bytes<0>*)<sym> = t1570;

    // 0x1408cfd5e: and edi, eax
    *(bytes<0>*)<sym> = t1571;

    // 0x1408cfd60: add edi, edi
    *(bytes<0>*)<sym> = t1572;

    // 0x1408cfd62: add eax, esi
    *(bytes<0>*)<sym> = t1573;

    // 0x1408cfd64: neg edi
    *(bytes<0>*)<sym> = t1574;

    // 0x1408cfd66: lea r8d, [rsi + rdi]
    *(bytes<0>*)<sym> = t1575;

    // 0x1408cfd6a: add r8d, 0x2af5f
    *(bytes<0>*)<sym> = t1576;

    // 0x1408cfd71: and esi, r11d
    *(bytes<0>*)<sym> = t1577;

    // 0x1408cfd74: and eax, r11d
    *(bytes<0>*)<sym> = t1578;

    // 0x1408cfd7a: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t1579;
    *(uint8_t*)0x7fff001fed26 = t1580;
    *(uint8_t*)0x7fff001fed25 = t1581;
    *(uint8_t*)0x7fff001fed24 = t1582;
    *(uint8_t*)0x7fff001fed23 = t1131;
    *(uint8_t*)0x7fff001fed22 = t1132;
    *(uint8_t*)0x7fff001fed21 = t1133;
    *(uint64_t*)0x7fff001fed20 = v19562;

    // 0x1408cfd81: shr r9d, 0x14
    *(bytes<0>*)<sym> = t1583;

    // 0x1408cfd85: mov dword ptr [rbp - 0x15c], r9d
    *(uint8_t*)0x7fff001fecd7 = t1584;
    *(uint8_t*)0x7fff001fecd6 = t1585;
    *(uint8_t*)0x7fff001fecd5 = t1586;
    *(uint8_t*)0x7fff001fecd4 = t1587;
    *(uint32_t*)0x7fff001fecd4 = v19964;

    // 0x1408cfd8f: shr edx, 0x14
    *(bytes<0>*)<sym> = t1588;

    // 0x1408cfd95: mov dword ptr [rbp - 0xa0], edx
    *(uint8_t*)0x7fff001fed93 = t1589;
    *(uint8_t*)0x7fff001fed92 = t1590;
    *(uint8_t*)0x7fff001fed91 = t1591;
    *(uint32_t*)0x7fff001fed90 = v19981;

    // 0x1408cfd9e: shr edi, 0x13
    *(bytes<0>*)<sym> = t1592;

    // 0x1408cfda1: mov dword ptr [rbp - 0x164], edi
    *(uint8_t*)0x7fff001feccf = t1593;
    *(uint8_t*)0x7fff001fecce = t1594;
    *(uint8_t*)0x7fff001feccd = t1595;
    *(uint8_t*)0x7fff001feccc = t1596;
    *(uint32_t*)0x7fff001feccc = v20000;

    // 0x1408cfda9: shr edx, 0x13
    *(bytes<0>*)<sym> = t1597;

    // 0x1408cfdac: mov dword ptr [rbp - 0x40], edx
    *(uint8_t*)0x7fff001fedf3 = t1598;
    *(uint8_t*)0x7fff001fedf2 = t1599;
    *(uint8_t*)0x7fff001fedf1 = t1600;
    *(uint32_t*)0x7fff001fedf0 = v20017;

    // 0x1408cfdaf: and edi, edx
    *(bytes<0>*)<sym> = t1601;

    // 0x1408cfdb1: cmp ecx, esi
    *(bytes<0>*)<sym> = t1602;

    // 0x1408cfdb7: cmp ecx, r10d
    *(bytes<0>*)<sym> = t1603;

    // 0x1408cfdc1: sub r10d, edi
    *(bytes<0>*)<sym> = t1604;

    // 0x1408cfdc7: and ecx, 0x332
    *(bytes<0>*)<sym> = t1605;

    // 0x1408cfdcd: and r8d, r11d
    *(bytes<0>*)<sym> = t1606;

    // 0x1408cfdd0: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = t1607;
    *(uint8_t*)0x7fff001fec86 = t1608;
    *(uint8_t*)0x7fff001fec85 = t1609;
    *(uint8_t*)0x7fff001fec84 = t1610;
    *(uint8_t*)0x7fff001fec83 = t1611;
    *(uint8_t*)0x7fff001fec82 = t1612;
    *(uint8_t*)0x7fff001fec81 = t1613;
    *(uint64_t*)0x7fff001fec80 = v20094;

    // 0x1408cfdd9: cmp r8d, eax
    *(bytes<0>*)<sym> = t1614;

    // 0x1408cfde0: cmp eax, esi
    *(bytes<0>*)<sym> = t1615;

    // 0x1408cfdf3: mov r14d, dword ptr [rax + rdx]
    *(bytes<0>*)<sym> = t1380;

    // 0x1408cfdf7: lea eax, [rdi + rcx*2]
    *(bytes<0>*)<sym> = t1616;

    // 0x1408cfdff: sub r10d, eax
    *(bytes<0>*)<sym> = t1617;

    // 0x1408cfe02: shl r10d, 0x14
    *(bytes<0>*)<sym> = t1618;

    // 0x1408cfe06: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = t1619;
    *(uint8_t*)0x7fff001fec8e = t1620;
    *(uint8_t*)0x7fff001fec8d = t1621;
    *(uint8_t*)0x7fff001fec8c = t1622;
    *(uint8_t*)0x7fff001fec8b = t1623;
    *(uint8_t*)0x7fff001fec8a = t1624;
    *(uint8_t*)0x7fff001fec89 = t1625;
    *(uint64_t*)0x7fff001fec88 = v20165;

    // 0x1408cfe1e: cmp edi, 0x18
    *(bytes<0>*)<sym> = 0x158ccd;

    // 0x1408cfe34: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x1ebf6a;

    // 0x1408cfe59: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x1fff6b;

    // 0x1408cfe7c: mov qword ptr [rbp - 0x250], rdi
    *(uint8_t*)0x7fff001febe7 = 0xff;
    *(uint8_t*)0x7fff001febe6 = 0x51;
    *(uint8_t*)0x7fff001febe5 = 0xaf;
    *(uint8_t*)0x7fff001febe4 = 0xd7;
    *(uint8_t*)0x7fff001febe3 = 0xed;
    *(uint8_t*)0x7fff001febe2 = 0x55;
    *(uint8_t*)0x7fff001febe1 = 0x8c;
    *(uint64_t*)0x7fff001febe0 = v20329;

    // 0x1408cfea3: imul r12d, ecx
    *(bytes<0>*)<sym> = t1626;

    // 0x1408cfeaa: and edi, r12d
    *(bytes<0>*)<sym> = t1627;

    // 0x1408cfead: add edi, edi
    *(bytes<0>*)<sym> = t1628;

    // 0x1408cfeaf: lea esi, [r14 + r12]
    *(bytes<0>*)<sym> = t1629;

    // 0x1408cfeb8: sub esi, edi
    *(bytes<0>*)<sym> = t1630;

    // 0x1408cfebd: shr eax, 0x14
    *(bytes<0>*)<sym> = t1631;

    // 0x1408cfec3: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t1632;
    *(uint8_t*)0x7fff001fedde = t1633;
    *(uint8_t*)0x7fff001feddd = t1634;
    *(uint8_t*)0x7fff001feddc = t1635;
    *(uint8_t*)0x7fff001feddb = t1636;
    *(uint8_t*)0x7fff001fedda = t1637;
    *(uint8_t*)0x7fff001fedd9 = t1638;
    *(uint64_t*)0x7fff001fedd8 = v20420;

    // 0x1408cfeca: shr r14d, 0x14
    *(bytes<0>*)<sym> = t1639;

    // 0x1408cfed1: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t1640;
    *(uint8_t*)0x7fff001fed8e = t1641;
    *(uint8_t*)0x7fff001fed8d = t1642;
    *(uint8_t*)0x7fff001fed8c = t1643;
    *(uint8_t*)0x7fff001fed8b = t1131;
    *(uint8_t*)0x7fff001fed8a = t1132;
    *(uint8_t*)0x7fff001fed89 = t1133;
    *(uint64_t*)0x7fff001fed88 = v20404;

    // 0x1408cfed8: shr edi, 0x13
    *(bytes<0>*)<sym> = t1644;

    // 0x1408cfedb: mov dword ptr [rbp - 0x158], edi
    *(uint8_t*)0x7fff001fecdb = t1645;
    *(uint8_t*)0x7fff001fecda = t1646;
    *(uint8_t*)0x7fff001fecd9 = t1647;
    *(uint32_t*)0x7fff001fecd8 = v20463;

    // 0x1408cfee4: shr eax, 0x13
    *(bytes<0>*)<sym> = t1648;

    // 0x1408cfee7: mov dword ptr [rbp - 0x160], eax
    *(uint8_t*)0x7fff001fecd3 = t1649;
    *(uint8_t*)0x7fff001fecd2 = t1650;
    *(uint8_t*)0x7fff001fecd1 = t1651;
    *(uint32_t*)0x7fff001fecd0 = v20480;

    // 0x1408cfeed: and edi, eax
    *(bytes<0>*)<sym> = t1652;

    // 0x1408cfeef: lea r13d, [r10 + r14]
    *(bytes<0>*)<sym> = t1653;

    // 0x1408cfef3: sub r13d, edi
    *(bytes<0>*)<sym> = t1654;

    // 0x1408cff05: mov qword ptr [rbp - 0x248], rdi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0xae;
    *(uint8_t*)0x7fff001febed = 0xd0;
    *(uint8_t*)0x7fff001febec = 0x27;
    *(uint8_t*)0x7fff001febeb = 0x12;
    *(uint8_t*)0x7fff001febea = 0xca;
    *(uint8_t*)0x7fff001febe9 = 0x60;
    *(uint64_t*)0x7fff001febe8 = v20525;

    // 0x1408cff15: and eax, r8d
    *(bytes<0>*)<sym> = t1655;

    // 0x1408cff18: mov dword ptr [rbp - 0x154], eax
    *(uint8_t*)0x7fff001fecdf = t1656;
    *(uint8_t*)0x7fff001fecde = t1657;
    *(uint8_t*)0x7fff001fecdd = t1658;
    *(uint8_t*)0x7fff001fecdc = t1659;
    *(uint32_t*)0x7fff001fecdc = v20544;

    // 0x1408cff21: and edi, r8d
    *(bytes<0>*)<sym> = t1660;

    // 0x1408cff24: and ecx, r8d
    *(bytes<0>*)<sym> = t1661;

    // 0x1408cff35: and r10d, r8d
    *(bytes<0>*)<sym> = t1662;

    // 0x1408cff38: add r8d, esi
    *(bytes<0>*)<sym> = t1663;

    // 0x1408cff3e: and r11d, eax
    *(bytes<0>*)<sym> = t1664;

    // 0x1408cff41: add r10d, r10d
    *(bytes<0>*)<sym> = t1665;

    // 0x1408cff44: and r8d, eax
    *(bytes<0>*)<sym> = t1666;

    // 0x1408cff47: neg r10d
    *(bytes<0>*)<sym> = t1667;

    // 0x1408cff4a: cmp ecx, edi
    *(bytes<0>*)<sym> = t1668;

    // 0x1408cff51: lea edi, [rsi + r10]
    *(bytes<0>*)<sym> = t1669;

    // 0x1408cff55: add edi, 0x74ece
    *(bytes<0>*)<sym> = t1670;

    // 0x1408cff5b: cmp ecx, r11d
    *(bytes<0>*)<sym> = t1671;

    // 0x1408cff63: mov ecx, r13d
    *(bytes<0>*)<sym> = t1672;

    // 0x1408cff66: and ecx, 0x1e3
    *(bytes<0>*)<sym> = t1673;

    // 0x1408cff6c: and edi, eax
    *(bytes<0>*)<sym> = t1674;

    // 0x1408cff6e: mov qword ptr [rbp - 0x240], rdi
    *(uint8_t*)0x7fff001febf7 = t1675;
    *(uint8_t*)0x7fff001febf6 = t1676;
    *(uint8_t*)0x7fff001febf5 = t1677;
    *(uint8_t*)0x7fff001febf4 = t1678;
    *(uint8_t*)0x7fff001febf3 = t1679;
    *(uint8_t*)0x7fff001febf2 = t1680;
    *(uint8_t*)0x7fff001febf1 = t1681;
    *(uint64_t*)0x7fff001febf0 = v20692;

    // 0x1408cff77: cmp edi, r8d
    *(bytes<0>*)<sym> = t1682;

    // 0x1408cff7e: cmp r8d, r11d
    *(bytes<0>*)<sym> = t1683;

    // 0x1408cff81: lea ecx, [rsi + rcx*2]
    *(bytes<0>*)<sym> = t1684;

    // 0x1408cff89: sub r13d, ecx
    *(bytes<0>*)<sym> = t1685;

    // 0x1408cff8c: shl r13d, 0x14
    *(bytes<0>*)<sym> = t1686;

    // 0x1408cff90: mov qword ptr [rbp - 0x238], r13
    *(uint8_t*)0x7fff001febff = t1687;
    *(uint8_t*)0x7fff001febfe = t1688;
    *(uint8_t*)0x7fff001febfd = t1689;
    *(uint8_t*)0x7fff001febfc = t1690;
    *(uint8_t*)0x7fff001febfb = t1691;
    *(uint8_t*)0x7fff001febfa = t1692;
    *(uint8_t*)0x7fff001febf9 = t1693;
    *(uint64_t*)0x7fff001febf8 = v20756;

    // 0x1408cffa8: cmp r8d, 0x1c
    *(bytes<0>*)<sym> = 0x158ccd;

    // 0x1408cffc3: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x1ebf6a;

    // 0x1408cffeb: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x1fff6b;

    // 0x1408d0042: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0xac;
    *(uint8_t*)0x7fff001fec3e = 0x37;
    *(uint8_t*)0x7fff001fec3d = 0xa4;
    *(uint8_t*)0x7fff001fec3c = 0xd6;
    *(uint8_t*)0x7fff001fec3b = 0xe4;
    *(uint8_t*)0x7fff001fec3a = 0xb2;
    *(uint8_t*)0x7fff001fec39 = 0x54;
    *(uint64_t*)0x7fff001fec38 = v20962;

    // 0x1408d007b: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x814fe67e9032584;

    // 0x1408d0085: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v21035;

    // 0x1408d00a9: mov qword ptr [rbp - 0x228], r10
    *(uint8_t*)0x7fff001fec0f = 0x55;
    *(uint8_t*)0x7fff001fec0e = 0xb3;
    *(uint8_t*)0x7fff001fec0d = 0x61;
    *(uint8_t*)0x7fff001fec0c = 0xe0;
    *(uint8_t*)0x7fff001fec0b = 0x5e;
    *(uint8_t*)0x7fff001fec0a = 0xd7;
    *(uint8_t*)0x7fff001fec09 = 0x98;
    *(uint64_t*)0x7fff001fec08 = v21094;

    // 0x1408d0128: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0x30;
    *(uint8_t*)0x7fff001fec16 = 0xe1;
    *(uint8_t*)0x7fff001fec15 = 0x31;
    *(uint8_t*)0x7fff001fec14 = 0xfe;
    *(uint8_t*)0x7fff001fec13 = 0xa3;
    *(uint8_t*)0x7fff001fec12 = 0x61;
    *(uint8_t*)0x7fff001fec11 = 0x8;
    *(uint64_t*)0x7fff001fec10 = v21232;

    // 0x1408d013c: cmp edi, 0x24
    *(bytes<0>*)<sym> = 0x158ccd;

    // 0x1408d0151: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x1ebf6a;

    // 0x1408d0177: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x1fff6b;

    // 0x1408d0197: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0xff;
    *(uint8_t*)0x7fff001fed4e = 0x51;
    *(uint8_t*)0x7fff001fed4d = 0xaf;
    *(uint8_t*)0x7fff001fed4c = 0xd7;
    *(uint8_t*)0x7fff001fed4b = 0xed;
    *(uint8_t*)0x7fff001fed4a = 0x55;
    *(uint8_t*)0x7fff001fed49 = 0x8c;
    *(uint64_t*)0x7fff001fed48 = v21399;

    // 0x1408d01ae: and esi, r15d
    *(bytes<0>*)<sym> = t1694;

    // 0x1408d01b1: add esi, esi
    *(bytes<0>*)<sym> = t1695;

    // 0x1408d01b3: add ecx, r15d
    *(bytes<0>*)<sym> = t1696;

    // 0x1408d01b6: mov dword ptr [rbp - 0x108], ecx
    *(uint8_t*)0x7fff001fed2b = t1697;
    *(uint8_t*)0x7fff001fed2a = t1698;
    *(uint8_t*)0x7fff001fed29 = t1699;
    *(uint32_t*)0x7fff001fed28 = v21440;

    // 0x1408d01bc: sub ecx, esi
    *(bytes<0>*)<sym> = t1700;

    // 0x1408d01c5: lea r9d, [rsi + rax*2]
    *(bytes<0>*)<sym> = t1701;

    // 0x1408d01cf: sub r8d, r9d
    *(bytes<0>*)<sym> = t1702;

    // 0x1408d01d9: add r8d, r15d
    *(bytes<0>*)<sym> = t1703;

    // 0x1408d01dc: add r8d, r13d
    *(bytes<0>*)<sym> = t1704;

    // 0x1408d01e6: lea r10d, [rdx + r15]
    *(bytes<0>*)<sym> = t1705;

    // 0x1408d01ea: add r10d, edi
    *(bytes<0>*)<sym> = t1706;

    // 0x1408d01ed: add r10d, r13d
    *(bytes<0>*)<sym> = t1707;

    // 0x1408d01f7: lea esi, [r10 + rbx]
    *(bytes<0>*)<sym> = t1708;

    // 0x1408d0202: add edi, esi
    *(bytes<0>*)<sym> = t1709;

    // 0x1408d0207: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t1710;
    *(uint8_t*)0x7fff001fee26 = t1711;
    *(uint8_t*)0x7fff001fee25 = t1712;
    *(uint8_t*)0x7fff001fee24 = t1713;
    *(uint8_t*)0x7fff001fee23 = t1714;
    *(uint8_t*)0x7fff001fee22 = t1715;
    *(uint8_t*)0x7fff001fee21 = t1716;
    *(uint64_t*)0x7fff001fee20 = v21542;

    // 0x1408d020b: and ecx, r13d
    *(bytes<0>*)<sym> = t1717;

    // 0x1408d020e: add ecx, ecx
    *(bytes<0>*)<sym> = t1718;

    // 0x1408d0210: mov dword ptr [rbp - 0x150], r8d
    *(uint8_t*)0x7fff001fece3 = t1719;
    *(uint8_t*)0x7fff001fece2 = t1720;
    *(uint8_t*)0x7fff001fece1 = t1721;
    *(uint32_t*)0x7fff001fece0 = v21494;

    // 0x1408d0217: sub r8d, ecx
    *(bytes<0>*)<sym> = t1722;

    // 0x1408d021d: and r8d, edx
    *(bytes<0>*)<sym> = t1723;

    // 0x1408d0220: add r8d, r8d
    *(bytes<0>*)<sym> = t1724;

    // 0x1408d0223: sub r10d, r9d
    *(bytes<0>*)<sym> = t1725;

    // 0x1408d0226: sub r10d, ecx
    *(bytes<0>*)<sym> = t1726;

    // 0x1408d0229: mov dword ptr [rbp - 0x14c], r10d
    *(uint8_t*)0x7fff001fece7 = t1727;
    *(uint8_t*)0x7fff001fece6 = t1728;
    *(uint8_t*)0x7fff001fece5 = t1729;
    *(uint8_t*)0x7fff001fece4 = t1730;
    *(uint32_t*)0x7fff001fece4 = v21616;

    // 0x1408d0230: sub r10d, r8d
    *(bytes<0>*)<sym> = t1731;

    // 0x1408d0236: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t1732;
    *(uint8_t*)0x7fff001feca6 = t1733;
    *(uint8_t*)0x7fff001feca5 = t1734;
    *(uint8_t*)0x7fff001feca4 = t1735;
    *(uint8_t*)0x7fff001feca3 = t1736;
    *(uint8_t*)0x7fff001feca2 = t1737;
    *(uint8_t*)0x7fff001feca1 = t1738;
    *(uint64_t*)0x7fff001feca0 = v21641;

    // 0x1408d023d: and r10d, ebx
    *(bytes<0>*)<sym> = t1739;

    // 0x1408d0243: add r10d, r10d
    *(bytes<0>*)<sym> = t1740;

    // 0x1408d0246: sub esi, r9d
    *(bytes<0>*)<sym> = t1741;

    // 0x1408d0249: sub esi, ecx
    *(bytes<0>*)<sym> = t1742;

    // 0x1408d024b: sub esi, r8d
    *(bytes<0>*)<sym> = t1743;

    // 0x1408d024e: mov dword ptr [rbp - 0x38], esi
    *(uint8_t*)0x7fff001fedfb = t1744;
    *(uint8_t*)0x7fff001fedfa = t1745;
    *(uint8_t*)0x7fff001fedf9 = t1746;
    *(uint32_t*)0x7fff001fedf8 = v21691;

    // 0x1408d0251: sub esi, r10d
    *(bytes<0>*)<sym> = t1747;

    // 0x1408d0256: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t1748;
    *(uint8_t*)0x7fff001fee2e = t1749;
    *(uint8_t*)0x7fff001fee2d = t1750;
    *(uint8_t*)0x7fff001fee2c = t1751;
    *(uint8_t*)0x7fff001fee2b = t1752;
    *(uint8_t*)0x7fff001fee2a = t1753;
    *(uint8_t*)0x7fff001fee29 = t1754;
    *(uint64_t*)0x7fff001fee28 = v21716;

    // 0x1408d025a: and esi, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t1755;

    // 0x1408d0267: sub ebx, r9d
    *(bytes<0>*)<sym> = t1756;

    // 0x1408d026a: add ebx, edi
    *(bytes<0>*)<sym> = t1757;

    // 0x1408d026c: sub ebx, ecx
    *(bytes<0>*)<sym> = t1758;

    // 0x1408d026e: sub ebx, r8d
    *(bytes<0>*)<sym> = t1759;

    // 0x1408d0271: sub ebx, r10d
    *(bytes<0>*)<sym> = t1760;

    // 0x1408d0274: add esi, esi
    *(bytes<0>*)<sym> = t1761;

    // 0x1408d0276: lea ecx, [rbx + r12]
    *(bytes<0>*)<sym> = t1762;

    // 0x1408d027a: sub ecx, esi
    *(bytes<0>*)<sym> = t1763;

    // 0x1408d027c: mov dword ptr [rbp - 0x90], ebx
    *(uint8_t*)0x7fff001feda3 = t1764;
    *(uint8_t*)0x7fff001feda2 = t1765;
    *(uint8_t*)0x7fff001feda1 = t1766;
    *(uint32_t*)0x7fff001feda0 = v21775;

    // 0x1408d0282: sub ebx, esi
    *(bytes<0>*)<sym> = t1767;

    // 0x1408d0286: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t1768;
    *(uint8_t*)0x7fff001fee16 = t1769;
    *(uint8_t*)0x7fff001fee15 = t1770;
    *(uint8_t*)0x7fff001fee14 = t1771;
    *(uint8_t*)0x7fff001fee13 = t1772;
    *(uint8_t*)0x7fff001fee12 = t1773;
    *(uint8_t*)0x7fff001fee11 = t1774;
    *(uint64_t*)0x7fff001fee10 = v21821;

    // 0x1408d028a: and ebx, r12d
    *(bytes<0>*)<sym> = t1775;

    // 0x1408d028d: add ebx, ebx
    *(bytes<0>*)<sym> = t1776;

    // 0x1408d028f: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = t1777;
    *(uint8_t*)0x7fff001fed9a = t1778;
    *(uint8_t*)0x7fff001fed99 = t1779;
    *(uint32_t*)0x7fff001fed98 = v21796;

    // 0x1408d0295: sub ecx, ebx
    *(bytes<0>*)<sym> = t1780;

    // 0x1408d0297: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t1781;
    *(uint8_t*)0x7fff001fedae = t1782;
    *(uint8_t*)0x7fff001fedad = t1783;
    *(uint8_t*)0x7fff001fedac = t1784;
    *(uint8_t*)0x7fff001fedab = t1785;
    *(uint8_t*)0x7fff001fedaa = t1786;
    *(uint8_t*)0x7fff001feda9 = t1787;
    *(uint64_t*)0x7fff001feda8 = v21859;

    // 0x1408d029e: shr edx, 0x1d
    *(bytes<0>*)<sym> = t1788;

    // 0x1408d02a5: shr edi, 0x1d
    *(bytes<0>*)<sym> = t1789;

    // 0x1408d02a8: shr eax, 0x1d
    *(bytes<0>*)<sym> = t1790;

    // 0x1408d02b2: shr r8d, 0x1d
    *(bytes<0>*)<sym> = t1791;

    // 0x1408d02b6: lea ecx, [r8 + rdi]
    *(bytes<0>*)<sym> = t1792;

    // 0x1408d02ba: lea esi, [rdx + rax]
    *(bytes<0>*)<sym> = t1793;

    // 0x1408d02c3: and r9d, edi
    *(bytes<0>*)<sym> = t1794;

    // 0x1408d02e4: shr r8d, 0x1d
    *(bytes<0>*)<sym> = t1795;

    // 0x1408d02eb: shr edi, 0x1d
    *(bytes<0>*)<sym> = t1796;

    // 0x1408d02ee: lea r9d, [r8 + rdi]
    *(bytes<0>*)<sym> = t1797;

    // 0x1408d0300: mov r8d, esi
    *(bytes<0>*)<sym> = t1798;

    // 0x1408d0330: lea r15d, [r8 + rsi]
    *(bytes<0>*)<sym> = t1799;

    // 0x1408d033d: shr r12d, 0x1d
    *(bytes<0>*)<sym> = t1800;

    // 0x1408d0362: mov eax, edi
    *(bytes<0>*)<sym> = t1801;

    // 0x1408d037e: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0xae;
    *(uint8_t*)0x7fff001fecfd = 0xd0;
    *(uint8_t*)0x7fff001fecfc = 0x27;
    *(uint8_t*)0x7fff001fecfb = 0x12;
    *(uint8_t*)0x7fff001fecfa = 0xca;
    *(uint8_t*)0x7fff001fecf9 = 0x60;
    *(uint64_t*)0x7fff001fecf8 = v22319;

    // 0x1408d0391: and r8d, eax
    *(bytes<0>*)<sym> = t1802;

    // 0x1408d0398: and ecx, eax
    *(bytes<0>*)<sym> = t1803;

    // 0x1408d039a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t1804;
    *(uint8_t*)0x7fff001fee26 = t1805;
    *(uint8_t*)0x7fff001fee25 = t1806;
    *(uint8_t*)0x7fff001fee24 = t1807;
    *(uint8_t*)0x7fff001fee23 = t1808;
    *(uint8_t*)0x7fff001fee22 = t1809;
    *(uint8_t*)0x7fff001fee21 = t1810;
    *(uint64_t*)0x7fff001fee20 = v22349;

    // 0x1408d03a5: and r15d, eax
    *(bytes<0>*)<sym> = t1811;

    // 0x1408d03a8: and r11d, eax
    *(bytes<0>*)<sym> = t1812;

    // 0x1408d03ab: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t1813;
    *(uint8_t*)0x7fff001fed2e = t1814;
    *(uint8_t*)0x7fff001fed2d = t1815;
    *(uint8_t*)0x7fff001fed2c = t1816;
    *(uint8_t*)0x7fff001fed2b = t1817;
    *(uint8_t*)0x7fff001fed2a = t1818;
    *(uint8_t*)0x7fff001fed29 = t1819;
    *(uint64_t*)0x7fff001fed28 = v22378;

    // 0x1408d03b9: and r12d, eax
    *(bytes<0>*)<sym> = t1820;

    // 0x1408d03c3: and r11d, eax
    *(bytes<0>*)<sym> = t1821;

    // 0x1408d03ca: and r9d, eax
    *(bytes<0>*)<sym> = t1822;

    // 0x1408d03cd: mov dword ptr [rbp - 0x38], r9d
    *(uint8_t*)0x7fff001fedfb = t1823;
    *(uint8_t*)0x7fff001fedfa = t1824;
    *(uint8_t*)0x7fff001fedf9 = t1825;
    *(uint32_t*)0x7fff001fedf8 = v22418;

    // 0x1408d03d5: and ecx, eax
    *(bytes<0>*)<sym> = t1826;

    // 0x1408d03d7: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t1827;
    *(uint8_t*)0x7fff001fee2e = t1828;
    *(uint8_t*)0x7fff001fee2d = t1829;
    *(uint8_t*)0x7fff001fee2c = t1830;
    *(uint8_t*)0x7fff001fee2b = t1831;
    *(uint8_t*)0x7fff001fee2a = t1832;
    *(uint8_t*)0x7fff001fee29 = t1833;
    *(uint64_t*)0x7fff001fee28 = v22436;

    // 0x1408d03db: and dword ptr [rbp - 0x98], eax
    *(uint8_t*)0x7fff001fed9b = t1834;
    *(uint8_t*)0x7fff001fed9a = t1835;
    *(uint8_t*)0x7fff001fed99 = t1836;
    *(uint32_t*)0x7fff001fed98 = t1837;

    // 0x1408d03e1: and dword ptr [rbp - 0x90], eax
    *(uint8_t*)0x7fff001feda3 = t1838;
    *(uint8_t*)0x7fff001feda2 = t1839;
    *(uint8_t*)0x7fff001feda1 = t1840;
    *(uint32_t*)0x7fff001feda0 = t1841;

    // 0x1408d03eb: and ecx, eax
    *(bytes<0>*)<sym> = t1842;

    // 0x1408d03ed: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t1843;
    *(uint8_t*)0x7fff001fee16 = t1844;
    *(uint8_t*)0x7fff001fee15 = t1845;
    *(uint8_t*)0x7fff001fee14 = t1846;
    *(uint8_t*)0x7fff001fee13 = t1847;
    *(uint8_t*)0x7fff001fee12 = t1848;
    *(uint8_t*)0x7fff001fee11 = t1849;
    *(uint64_t*)0x7fff001fee10 = v22481;

    // 0x1408d03fa: and ecx, eax
    *(bytes<0>*)<sym> = t1850;

    // 0x1408d03fc: mov dword ptr [rbp - 0x118], ecx
    *(uint8_t*)0x7fff001fed1b = t1851;
    *(uint8_t*)0x7fff001fed1a = t1852;
    *(uint8_t*)0x7fff001fed19 = t1853;
    *(uint32_t*)0x7fff001fed18 = v22503;

    // 0x1408d0407: lea eax, [rdi + 8]
    *(bytes<0>*)<sym> = t1854;

    // 0x1408d0436: and eax, edx
    *(bytes<0>*)<sym> = t1855;

    // 0x1408d0438: add eax, eax
    *(bytes<0>*)<sym> = t1856;

    // 0x1408d043f: lea ecx, [rsi + rdx]
    *(bytes<0>*)<sym> = t1857;

    // 0x1408d0444: sub ecx, eax
    *(bytes<0>*)<sym> = t1858;

    // 0x1408d0446: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t1859;
    *(uint8_t*)0x7fff001fed26 = t1860;
    *(uint8_t*)0x7fff001fed25 = t1861;
    *(uint8_t*)0x7fff001fed24 = t1862;
    *(uint8_t*)0x7fff001fed23 = t1863;
    *(uint8_t*)0x7fff001fed22 = t1864;
    *(uint8_t*)0x7fff001fed21 = t1865;
    *(uint64_t*)0x7fff001fed20 = v22620;

    // 0x1408d0454: add r10d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t1866;

    // 0x1408d045f: sub esi, dword ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = t1867;

    // 0x1408d0462: and edx, ebx
    *(bytes<0>*)<sym> = t1868;

    // 0x1408d0464: mov dword ptr [rbp - 0x80], edx
    *(uint8_t*)0x7fff001fedb3 = t1869;
    *(uint8_t*)0x7fff001fedb2 = t1870;
    *(uint8_t*)0x7fff001fedb1 = t1871;
    *(uint32_t*)0x7fff001fedb0 = v22661;

    // 0x1408d046b: add eax, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t1872;

    // 0x1408d046e: add eax, r10d
    *(bytes<0>*)<sym> = t1873;

    // 0x1408d0471: add eax, esi
    *(bytes<0>*)<sym> = t1874;

    // 0x1408d0473: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t1875;
    *(uint8_t*)0x7fff001fee06 = t1876;
    *(uint8_t*)0x7fff001fee05 = t1877;
    *(uint8_t*)0x7fff001fee04 = t1878;
    *(uint8_t*)0x7fff001fee03 = t1879;
    *(uint8_t*)0x7fff001fee02 = t1880;
    *(uint8_t*)0x7fff001fee01 = t1881;
    *(uint64_t*)0x7fff001fee00 = v22697;

    // 0x1408d0477: add dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = t1882;
    *(uint8_t*)0x7fff001fed92 = t1883;
    *(uint8_t*)0x7fff001fed91 = t1884;
    *(uint32_t*)0x7fff001fed90 = t1885;

    // 0x1408d047f: cmp dword ptr [rbp - 0x7c], r8d
    *(bytes<0>*)<sym> = t1886;

    // 0x1408d0488: cmp dword ptr [rbp - 0x154], r15d
    *(bytes<0>*)<sym> = t1887;

    // 0x1408d0495: mov edi, ecx
    *(bytes<0>*)<sym> = t1888;

    // 0x1408d049e: cmp r15d, r8d
    *(bytes<0>*)<sym> = t1889;

    // 0x1408d04a9: and r8d, dword ptr [rbp - 0x128]
    *(bytes<0>*)<sym> = t1890;

    // 0x1408d04b9: cmp ecx, r12d
    *(bytes<0>*)<sym> = t1891;

    // 0x1408d04bf: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v22814;

    // 0x1408d04c8: cmp ecx, edx
    *(bytes<0>*)<sym> = t1892;

    // 0x1408d04cd: mov edx, eax
    *(bytes<0>*)<sym> = t1893;

    // 0x1408d04cf: add esi, r10d
    *(bytes<0>*)<sym> = t1894;

    // 0x1408d04d2: shr r15d, 0x13
    *(bytes<0>*)<sym> = t1895;

    // 0x1408d04d6: add esi, ebx
    *(bytes<0>*)<sym> = t1896;

    // 0x1408d04d8: mov r10d, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t1442;

    // 0x1408d04df: sub esi, r10d
    *(bytes<0>*)<sym> = t1897;

    // 0x1408d04e4: sub eax, r13d
    *(bytes<0>*)<sym> = t1898;

    // 0x1408d04e7: sub eax, r8d
    *(bytes<0>*)<sym> = t1899;

    // 0x1408d04ea: lea eax, [r15 + rax*2]
    *(bytes<0>*)<sym> = t1900;

    // 0x1408d04ee: and eax, dword ptr [rbp - 0x158]
    *(bytes<0>*)<sym> = t1901;

    // 0x1408d04f9: cmp dword ptr [rbp - 0x74], r9d
    *(bytes<0>*)<sym> = t1902;

    // 0x1408d0500: mov dword ptr [rbp - 0x130], eax
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = t1903;

    // 0x1408d0509: cmp r11d, r12d
    *(bytes<0>*)<sym> = t1904;

    // 0x1408d0513: add eax, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t1905;

    // 0x1408d0516: shr ecx, 0x13
    *(bytes<0>*)<sym> = t1906;

    // 0x1408d0519: mov dword ptr [rbp - 0x24], edi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = t1907;
    *(uint32_t*)0x7fff001fee0c = v22765;

    // 0x1408d051c: add eax, edi
    *(bytes<0>*)<sym> = t1908;

    // 0x1408d051e: sub eax, r13d
    *(bytes<0>*)<sym> = t1909;

    // 0x1408d0521: sub eax, r8d
    *(bytes<0>*)<sym> = t1910;

    // 0x1408d0524: mov dword ptr [rbp - 0x40], r8d
    *(uint8_t*)0x7fff001fedf3 = t1911;
    *(uint8_t*)0x7fff001fedf2 = t1912;
    *(uint8_t*)0x7fff001fedf1 = t1913;
    *(uint32_t*)0x7fff001fedf0 = v22789;

    // 0x1408d052a: mov dword ptr [rbp - 0x7c], edx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = t1914;
    *(uint32_t*)0x7fff001fedb4 = v22844;

    // 0x1408d052d: sub eax, edx
    *(bytes<0>*)<sym> = t1915;

    // 0x1408d052f: sub eax, r15d
    *(bytes<0>*)<sym> = t1916;

    // 0x1408d0535: lea eax, [rcx + rax*2]
    *(bytes<0>*)<sym> = t1917;

    // 0x1408d0538: and eax, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t1918;

    // 0x1408d053e: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = t1919;
    *(uint8_t*)0x7fff001fedba = t1920;
    *(uint8_t*)0x7fff001fedb9 = t1921;
    *(uint32_t*)0x7fff001fedb8 = v23051;

    // 0x1408d0543: mov edx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t1841;

    // 0x1408d0549: cmp dword ptr [rbp - 0x168], edx
    *(bytes<0>*)<sym> = t1922;

    // 0x1408d0552: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = t1923;

    // 0x1408d055b: cmp ecx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t1924;

    // 0x1408d0561: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = t1925;

    // 0x1408d0564: shr r11d, 0x13
    *(bytes<0>*)<sym> = t1926;

    // 0x1408d056c: add eax, ebx
    *(bytes<0>*)<sym> = t1927;

    // 0x1408d056e: sub eax, r10d
    *(bytes<0>*)<sym> = t1928;

    // 0x1408d0571: add eax, edi
    *(bytes<0>*)<sym> = t1929;

    // 0x1408d0573: sub eax, r13d
    *(bytes<0>*)<sym> = t1930;

    // 0x1408d0576: sub eax, r8d
    *(bytes<0>*)<sym> = t1931;

    // 0x1408d0580: add eax, r10d
    *(bytes<0>*)<sym> = t1932;

    // 0x1408d0583: sub eax, esi
    *(bytes<0>*)<sym> = t1933;

    // 0x1408d0585: sub eax, r12d
    *(bytes<0>*)<sym> = t1934;

    // 0x1408d058b: mov dword ptr [rbp - 0x74], r9d
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = t1935;
    *(uint32_t*)0x7fff001fedbc = t1936;

    // 0x1408d058f: sub eax, r9d
    *(bytes<0>*)<sym> = t1937;

    // 0x1408d0592: sub eax, r15d
    *(bytes<0>*)<sym> = t1938;

    // 0x1408d0595: lea eax, [r11 + rax*2]
    *(bytes<0>*)<sym> = t1939;

    // 0x1408d0599: and eax, dword ptr [rbp - 0x164]
    *(bytes<0>*)<sym> = t1940;

    // 0x1408d05a2: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fedfb = t1941;
    *(uint8_t*)0x7fff001fedfa = t1942;
    *(uint8_t*)0x7fff001fedf9 = t1943;
    *(uint32_t*)0x7fff001fedf8 = v23235;

    // 0x1408d05a7: cmp dword ptr [rbp - 0x20], edx
    *(bytes<0>*)<sym> = t1944;

    // 0x1408d05ad: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = t1945;

    // 0x1408d05b0: shr ecx, 0x13
    *(bytes<0>*)<sym> = t1946;

    // 0x1408d05b3: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t1947;
    *(uint8_t*)0x7fff001fee2e = t1948;
    *(uint8_t*)0x7fff001fee2d = t1949;
    *(uint8_t*)0x7fff001fee2c = t1950;
    *(uint8_t*)0x7fff001fee2b = t1951;
    *(uint8_t*)0x7fff001fee2a = t1952;
    *(uint8_t*)0x7fff001fee29 = t1953;
    *(uint64_t*)0x7fff001fee28 = v23277;

    // 0x1408d05b7: add r14d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t1954;

    // 0x1408d05bb: add r14d, ebx
    *(bytes<0>*)<sym> = t1955;

    // 0x1408d05be: mov eax, ebx
    *(bytes<0>*)<sym> = t1956;

    // 0x1408d05c0: mov esi, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t1442;

    // 0x1408d05c6: sub eax, esi
    *(bytes<0>*)<sym> = t1957;

    // 0x1408d05c8: mov edi, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t1885;

    // 0x1408d05ce: add eax, edi
    *(bytes<0>*)<sym> = t1958;

    // 0x1408d05d0: add eax, dword ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = t1959;

    // 0x1408d05d3: sub eax, r13d
    *(bytes<0>*)<sym> = t1960;

    // 0x1408d05da: sub eax, r12d
    *(bytes<0>*)<sym> = t1961;

    // 0x1408d05e0: lea edx, [r10 + rax]
    *(bytes<0>*)<sym> = t1962;

    // 0x1408d05e7: sub edx, ebx
    *(bytes<0>*)<sym> = t1963;

    // 0x1408d05e9: sub edx, r8d
    *(bytes<0>*)<sym> = t1964;

    // 0x1408d05ec: mov r10d, dword ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = t1903;

    // 0x1408d05f3: add edx, r10d
    *(bytes<0>*)<sym> = t1965;

    // 0x1408d05f6: sub edx, r9d
    *(bytes<0>*)<sym> = t1966;

    // 0x1408d05fd: sub edx, r9d
    *(bytes<0>*)<sym> = t1967;

    // 0x1408d0600: mov ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t1925;

    // 0x1408d0603: sub edx, ecx
    *(bytes<0>*)<sym> = t1968;

    // 0x1408d0605: sub edx, r15d
    *(bytes<0>*)<sym> = t1969;

    // 0x1408d060c: lea r15d, [r15 + rdx*2]
    *(bytes<0>*)<sym> = t1970;

    // 0x1408d0610: and r15d, dword ptr [rbp - 0x16c]
    *(bytes<0>*)<sym> = t1971;

    // 0x1408d0617: sub r14d, esi
    *(bytes<0>*)<sym> = t1972;

    // 0x1408d061a: add r14d, edi
    *(bytes<0>*)<sym> = t1973;

    // 0x1408d061d: add r14d, dword ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = t1974;

    // 0x1408d0621: sub r14d, r13d
    *(bytes<0>*)<sym> = t1975;

    // 0x1408d0624: sub r14d, r12d
    *(bytes<0>*)<sym> = t1976;

    // 0x1408d0627: add r14d, r11d
    *(bytes<0>*)<sym> = t1977;

    // 0x1408d062c: sub r14d, ebx
    *(bytes<0>*)<sym> = t1978;

    // 0x1408d062f: sub r14d, r8d
    *(bytes<0>*)<sym> = t1979;

    // 0x1408d0635: add r14d, r10d
    *(bytes<0>*)<sym> = t1980;

    // 0x1408d0638: mov r12d, dword ptr [rbp - 0x74]
    *(bytes<0>*)<sym> = t1936;

    // 0x1408d063c: sub r14d, r12d
    *(bytes<0>*)<sym> = t1981;

    // 0x1408d0642: sub r14d, r9d
    *(bytes<0>*)<sym> = t1982;

    // 0x1408d0645: mov edx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t1923;

    // 0x1408d0648: add r14d, edx
    *(bytes<0>*)<sym> = t1983;

    // 0x1408d064b: sub r14d, ecx
    *(bytes<0>*)<sym> = t1984;

    // 0x1408d0652: sub r14d, r9d
    *(bytes<0>*)<sym> = t1985;

    // 0x1408d0655: mov edi, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t1837;

    // 0x1408d065f: cmp edi, r8d
    *(bytes<0>*)<sym> = t1986;

    // 0x1408d066b: add ecx, r11d
    *(bytes<0>*)<sym> = t1987;

    // 0x1408d066e: add ecx, eax
    *(bytes<0>*)<sym> = t1988;

    // 0x1408d0670: sub ecx, esi
    *(bytes<0>*)<sym> = t1989;

    // 0x1408d0672: sub ecx, r13d
    *(bytes<0>*)<sym> = t1990;

    // 0x1408d0675: add ecx, r10d
    *(bytes<0>*)<sym> = t1991;

    // 0x1408d0678: sub ecx, r12d
    *(bytes<0>*)<sym> = t1992;

    // 0x1408d067b: sub ecx, ebx
    *(bytes<0>*)<sym> = t1993;

    // 0x1408d067d: add ecx, edx
    *(bytes<0>*)<sym> = t1994;

    // 0x1408d067f: sub ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t1995;

    // 0x1408d0682: sub ecx, r9d
    *(bytes<0>*)<sym> = t1996;

    // 0x1408d0685: mov eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t1945;

    // 0x1408d0688: sub r14d, eax
    *(bytes<0>*)<sym> = t1997;

    // 0x1408d068b: sub ecx, eax
    *(bytes<0>*)<sym> = t1998;

    // 0x1408d0690: shr eax, 0x13
    *(bytes<0>*)<sym> = t1999;

    // 0x1408d0693: sub ecx, r15d
    *(bytes<0>*)<sym> = t2000;

    // 0x1408d0696: lea eax, [rax + rcx*2]
    *(bytes<0>*)<sym> = t2001;

    // 0x1408d0699: and eax, dword ptr [rbp - 0x160]
    *(bytes<0>*)<sym> = t2002;

    // 0x1408d06a7: shr ecx, 0x13
    *(bytes<0>*)<sym> = t2003;

    // 0x1408d06aa: cmp edi, esi
    *(bytes<0>*)<sym> = t2004;

    // 0x1408d06b2: sub r14d, eax
    *(bytes<0>*)<sym> = t2005;

    // 0x1408d06b5: lea eax, [rcx + r14*2]
    *(bytes<0>*)<sym> = t2006;

    // 0x1408d06b9: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = t2007;
    *(uint8_t*)0x7fff001fee2a = t2008;
    *(uint8_t*)0x7fff001fee29 = t2009;
    *(uint32_t*)0x7fff001fee28 = v23803;

    // 0x1408d06c1: and eax, ecx
    *(bytes<0>*)<sym> = t2010;

    // 0x1408d06cf: and ecx, esi
    *(bytes<0>*)<sym> = t2011;

    // 0x1408d06d4: cmp ebx, ecx
    *(bytes<0>*)<sym> = t2012;

    // 0x1408d06dd: cmp ebx, edi
    *(bytes<0>*)<sym> = t2013;

    // 0x1408d06e6: sub ecx, eax
    *(bytes<0>*)<sym> = t2014;

    // 0x1408d06e8: shl ecx, 0x14
    *(bytes<0>*)<sym> = t2015;

    // 0x1408d06eb: lea edi, [rcx + rdx]
    *(bytes<0>*)<sym> = t2016;

    // 0x1408d06ee: add edi, 0x23000000
    *(bytes<0>*)<sym> = t2017;

    // 0x1408d06fa: shr edi, cl
    *(bytes<0>*)<sym> = t2018;

    // 0x1408d0703: lea ecx, [rdi + rdx]
    *(bytes<0>*)<sym> = t2019;

    // 0x1408d0706: and edx, edi
    *(bytes<0>*)<sym> = t2020;

    // 0x1408d0708: add edx, edx
    *(bytes<0>*)<sym> = t2021;

    // 0x1408d070d: sub ecx, edx
    *(bytes<0>*)<sym> = t2022;

    // 0x1408d0714: and edx, ecx
    *(bytes<0>*)<sym> = t2023;

    // 0x1408d0716: add edx, edx
    *(bytes<0>*)<sym> = t2024;

    // 0x1408d0718: neg edx
    *(bytes<0>*)<sym> = t2025;

    // 0x1408d071a: lea r9d, [rcx + rdx]
    *(bytes<0>*)<sym> = t2026;

    // 0x1408d071e: add r9d, 0xd5497
    *(bytes<0>*)<sym> = t2027;

    // 0x1408d0728: and r12d, esi
    *(bytes<0>*)<sym> = t2028;

    // 0x1408d0730: and r9d, edx
    *(bytes<0>*)<sym> = t2029;

    // 0x1408d0733: imul r8d, r9d, 0x1db
    *(bytes<0>*)<sym> = t2030;

    // 0x1408d073d: shl esi, 0xa
    *(bytes<0>*)<sym> = t2031;

    // 0x1408d0743: shr eax, 0xa
    *(bytes<0>*)<sym> = t2032;

    // 0x1408d0746: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = t2033;
    *(uint8_t*)0x7fff001fee02 = t2034;
    *(uint8_t*)0x7fff001fee01 = t2035;
    *(uint32_t*)0x7fff001fee00 = v24022;

    // 0x1408d0749: imul eax, eax, 0x239
    *(bytes<0>*)<sym> = t2036;

    // 0x1408d0751: shl edx, 0xa
    *(bytes<0>*)<sym> = t2037;

    // 0x1408d0754: imul r15d, r9d, 0x239
    *(bytes<0>*)<sym> = t2038;

    // 0x1408d075b: add edx, r15d
    *(bytes<0>*)<sym> = t2039;

    // 0x1408d0761: add edx, esi
    *(bytes<0>*)<sym> = t2040;

    // 0x1408d076a: and esi, ebx
    *(bytes<0>*)<sym> = t2041;

    // 0x1408d076c: and r10d, ebx
    *(bytes<0>*)<sym> = t2042;

    // 0x1408d0775: add r11d, ecx
    *(bytes<0>*)<sym> = t2043;

    // 0x1408d0778: and ecx, ebx
    *(bytes<0>*)<sym> = t2044;

    // 0x1408d077a: and r11d, ebx
    *(bytes<0>*)<sym> = t2045;

    // 0x1408d077d: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t2046;
    *(uint8_t*)0x7fff001fedfe = t2047;
    *(uint8_t*)0x7fff001fedfd = t2048;
    *(uint8_t*)0x7fff001fedfc = t2049;
    *(uint8_t*)0x7fff001fedfb = t2050;
    *(uint8_t*)0x7fff001fedfa = t2051;
    *(uint8_t*)0x7fff001fedf9 = t2052;
    *(uint64_t*)0x7fff001fedf8 = v24117;

    // 0x1408d0781: and r13d, ebx
    *(bytes<0>*)<sym> = t2053;

    // 0x1408d0787: and r11d, ebx
    *(bytes<0>*)<sym> = t2054;

    // 0x1408d078a: mov dword ptr [rbp - 0x40], r11d
    *(uint8_t*)0x7fff001fedf3 = t2055;
    *(uint8_t*)0x7fff001fedf2 = t2056;
    *(uint8_t*)0x7fff001fedf1 = t2057;
    *(uint32_t*)0x7fff001fedf0 = v24145;

    // 0x1408d0794: add r11d, edx
    *(bytes<0>*)<sym> = t2058;

    // 0x1408d0797: mov dword ptr [rbp - 0x20], r11d
    *(uint8_t*)0x7fff001fee13 = t2059;
    *(uint8_t*)0x7fff001fee12 = t2060;
    *(uint8_t*)0x7fff001fee11 = t2061;
    *(uint32_t*)0x7fff001fee10 = v24162;

    // 0x1408d079b: and r11d, ebx
    *(bytes<0>*)<sym> = t2062;

    // 0x1408d079e: mov dword ptr [rbp - 0x18], r11d
    *(uint8_t*)0x7fff001fee1b = t2063;
    *(uint8_t*)0x7fff001fee1a = t2064;
    *(uint8_t*)0x7fff001fee19 = t2065;
    *(uint32_t*)0x7fff001fee18 = v24178;

    // 0x1408d07a5: shr ebx, 7
    *(bytes<0>*)<sym> = t2066;

    // 0x1408d07a8: shr eax, 0xa
    *(bytes<0>*)<sym> = t2067;

    // 0x1408d07ab: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = t2068;
    *(uint8_t*)0x7fff001fee22 = t2069;
    *(uint8_t*)0x7fff001fee21 = t2070;
    *(uint32_t*)0x7fff001fee20 = v24203;

    // 0x1408d07ae: shr r8d, 0xa
    *(bytes<0>*)<sym> = t2071;

    // 0x1408d07b5: cmp r15d, r13d
    *(bytes<0>*)<sym> = t2072;

    // 0x1408d07bf: shr r15d, 0x14
    *(bytes<0>*)<sym> = t2073;

    // 0x1408d07c3: add r15d, r14d
    *(bytes<0>*)<sym> = t2074;

    // 0x1408d07c6: shr edi, 0x13
    *(bytes<0>*)<sym> = t2075;

    // 0x1408d07c9: and edi, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t2076;

    // 0x1408d07cc: sub r15d, edi
    *(bytes<0>*)<sym> = t2077;

    // 0x1408d07cf: cmp r10d, esi
    *(bytes<0>*)<sym> = t2078;

    // 0x1408d07d9: shr eax, 0x13
    *(bytes<0>*)<sym> = t2079;

    // 0x1408d07dc: cmp r10d, ecx
    *(bytes<0>*)<sym> = t2080;

    // 0x1408d07e4: lea eax, [rax + r15*2]
    *(bytes<0>*)<sym> = t2081;

    // 0x1408d07ed: and eax, esi
    *(bytes<0>*)<sym> = t2082;

    // 0x1408d07f3: cmp esi, r12d
    *(bytes<0>*)<sym> = t2083;

    // 0x1408d07fa: cmp esi, ecx
    *(bytes<0>*)<sym> = t2084;

    // 0x1408d0801: sub r15d, eax
    *(bytes<0>*)<sym> = t2085;

    // 0x1408d0804: imul eax, dword ptr [rbp - 0x30], 0xc99db
    *(bytes<0>*)<sym> = t2086;

    // 0x1408d080b: imul ecx, r9d, 0xfff26
    *(bytes<0>*)<sym> = t2087;

    // 0x1408d0812: add ecx, eax
    *(bytes<0>*)<sym> = t2088;

    // 0x1408d0814: add ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t2089;

    // 0x1408d0817: add ecx, r8d
    *(bytes<0>*)<sym> = t2090;

    // 0x1408d081a: add r15d, 0x230
    *(bytes<0>*)<sym> = t2091;

    // 0x1408d082a: and eax, r14d
    *(bytes<0>*)<sym> = t2092;

    // 0x1408d082d: shr r15d, 0xa
    *(bytes<0>*)<sym> = t2093;

    // 0x1408d0831: and r15d, 3
    *(bytes<0>*)<sym> = t2094;

    // 0x1408d0835: imul esi, r15d, 0x8e400
    *(bytes<0>*)<sym> = t2095;

    // 0x1408d083c: imul r9d, eax, 0x76e39
    *(bytes<0>*)<sym> = t2096;

    // 0x1408d0846: cmp eax, r13d
    *(bytes<0>*)<sym> = t2097;

    // 0x1408d0849: adc ecx, r11d
    *(bytes<0>*)<sym> = t2098;

    // 0x1408d084c: add r9d, esi
    *(bytes<0>*)<sym> = t2099;

    // 0x1408d084f: add r9d, ecx
    *(bytes<0>*)<sym> = t2100;

    // 0x1408d0856: cmp r12d, eax
    *(bytes<0>*)<sym> = t2101;

    // 0x1408d0863: lea eax, [r9 + rdi]
    *(bytes<0>*)<sym> = t2102;

    // 0x1408d086a: shl eax, 0xd
    *(bytes<0>*)<sym> = t2103;

    // 0x1408d086d: add edx, ebx
    *(bytes<0>*)<sym> = t2104;

    // 0x1408d086f: or ebx, eax
    *(bytes<0>*)<sym> = t2105;

    // 0x1408d0871: and ebx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t2106;

    // 0x1408d0879: add edx, ecx
    *(bytes<0>*)<sym> = t2107;

    // 0x1408d087b: add edx, eax
    *(bytes<0>*)<sym> = t2108;

    // 0x1408d087d: add ebx, ebx
    *(bytes<0>*)<sym> = t2109;

    // 0x1408d0882: sub r8d, ebx
    *(bytes<0>*)<sym> = t2110;

    // 0x1408d0888: and r10d, r14d
    *(bytes<0>*)<sym> = t2111;

    // 0x1408d088b: shl r10d, 9
    *(bytes<0>*)<sym> = t2112;

    // 0x1408d0892: shl eax, 9
    *(bytes<0>*)<sym> = t2113;

    // 0x1408d0895: and eax, 0x80000
    *(bytes<0>*)<sym> = t2114;

    // 0x1408d089d: and ecx, r8d
    *(bytes<0>*)<sym> = t2115;

    // 0x1408d08a0: add ecx, ecx
    *(bytes<0>*)<sym> = t2116;

    // 0x1408d08a5: lea esi, [rax + r10]
    *(bytes<0>*)<sym> = t2117;

    // 0x1408d08a9: mov dword ptr [rbp - 8], esi
    *(uint8_t*)0x7fff001fee2b = t2118;
    *(uint8_t*)0x7fff001fee2a = t2119;
    *(uint8_t*)0x7fff001fee29 = t2120;
    *(uint32_t*)0x7fff001fee28 = v24661;

    // 0x1408d08ac: add r8d, esi
    *(bytes<0>*)<sym> = t2121;

    // 0x1408d08b2: sub esi, ecx
    *(bytes<0>*)<sym> = t2122;

    // 0x1408d08b4: and r11d, 0xfff
    *(bytes<0>*)<sym> = t2123;

    // 0x1408d08be: shr r11d, 6
    *(bytes<0>*)<sym> = t2124;

    // 0x1408d08c8: shr r15d, 0x13
    *(bytes<0>*)<sym> = t2125;

    // 0x1408d08cc: lea r12d, [r15 + r9*2]
    *(bytes<0>*)<sym> = t2126;

    // 0x1408d08d0: add r12d, 0x1786
    *(bytes<0>*)<sym> = t2127;

    // 0x1408d08d7: and r12d, r11d
    *(bytes<0>*)<sym> = t2128;

    // 0x1408d08e0: and r14d, r13d
    *(bytes<0>*)<sym> = t2129;
```
